#!/usr/bin/env python3
"""Validate normalized A-P reports/findings against frozen artifact identities.

Validation establishes schema and cross-reference consistency, not the truth of
mathematical, numerical, Lean, source-fidelity, or visual claims.
"""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
from importlib.metadata import version
import json
from pathlib import Path, PurePosixPath
import sys

import jsonschema

HERE = Path(__file__).resolve().parent
DEFAULT_ROOT = HERE.parents[2]
DIRECTIONS = set("ABCDEFGHIJKLMNOP")


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def project_path(root: Path, value: str) -> Path:
    p = PurePosixPath(value)
    if p.is_absolute() or any(part in ("", ".", "..") for part in p.parts):
        raise ValueError(f"unsafe path {value!r}")
    return root.joinpath(*p.parts)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, default=DEFAULT_ROOT)
    ap.add_argument("--data", type=Path, default=HERE / "findings.json")
    ap.add_argument("--schema", type=Path, default=HERE / "findings.schema.json")
    ap.add_argument("--identities", type=Path, default=HERE / "artifact_identities.json")
    ap.add_argument("--complete", action="store_true", help="require one submitted report entry for every direction A-P")
    ap.add_argument("--accepted", action="store_true", help="also require judge acceptance for every direction A-P")
    args = ap.parse_args()
    root = args.root.resolve()
    data = json.loads(args.data.read_text(encoding="utf-8"))
    schema = json.loads(args.schema.read_text(encoding="utf-8"))
    identity_spec = json.loads(args.identities.read_text(encoding="utf-8"))
    artifacts = {a["id"]: a for a in identity_spec["artifacts"]}
    by_path = {a["path"]: a for a in artifacts.values()}
    errors: list[str] = []

    print(f"INFO jsonschema={version('jsonschema')}")
    validator = jsonschema.Draft202012Validator(schema, format_checker=jsonschema.FormatChecker())
    schema_errors = sorted(validator.iter_errors(data), key=lambda e: list(e.absolute_path))
    for err in schema_errors:
        where = "/".join(str(x) for x in err.absolute_path) or "<document>"
        errors.append(f"schema {where}: {err.message}")

    reports = data.get("reports", []) if isinstance(data, dict) else []
    findings = data.get("findings", []) if isinstance(data, dict) else []
    report_by_direction: dict[str, dict] = {}
    for i, report in enumerate(reports):
        if not isinstance(report, dict):
            continue
        direction = report.get("direction", f"#{i}")
        if direction in report_by_direction:
            errors.append(f"duplicate report direction {direction}")
        report_by_direction[direction] = report
        for key in ("report_path", "checks_path"):
            value = report.get(key)
            if isinstance(value, str) and report.get("status") != "not-submitted":
                try:
                    path = project_path(root, value)
                    if not path.is_file():
                        errors.append(f"report {direction} missing {key}: {value}")
                    else:
                        hash_key = "report_sha256" if key == "report_path" else "checks_sha256"
                        expected_hash = report.get(hash_key)
                        if not expected_hash:
                            if direction == "P" and key == "checks_path":
                                print("INFO P self-log hash deferred to checks.sha256 after run (self-reference)")
                            else:
                                errors.append(f"report {direction} missing {hash_key}")
                        elif digest(path) != expected_hash:
                            errors.append(f"report {direction} stale {hash_key}: {value}")
                except (ValueError, OSError) as exc:
                    errors.append(f"report {direction} {key}: {exc}")
        status = report.get("status")
        uncovered = report.get("uncovered", [])
        if status == "complete" and uncovered:
            errors.append(f"report {direction} marked complete but has uncovered entries")
        if status == "partial" and not uncovered:
            errors.append(f"report {direction} marked partial without an uncovered entry")

    if args.complete or args.accepted:
        missing = sorted(DIRECTIONS - set(report_by_direction))
        extra = sorted(set(report_by_direction) - DIRECTIONS)
        if missing:
            errors.append("missing direction reports: " + ",".join(missing))
        if extra:
            errors.append("unknown direction reports: " + ",".join(extra))
        for direction in sorted(DIRECTIONS & set(report_by_direction)):
            if report_by_direction[direction].get("status") == "not-submitted":
                errors.append(f"direction {direction} is not submitted")
            if args.accepted and report_by_direction[direction].get("review_state") != "accepted":
                errors.append(f"direction {direction} is not judge-accepted: {report_by_direction[direction].get('review_state')}")

    ids: set[str] = set()
    supersession: dict[str, list[str]] = {}
    for i, finding in enumerate(findings):
        if not isinstance(finding, dict):
            continue
        fid = finding.get("id", f"#{i}")
        if fid in ids:
            errors.append(f"duplicate finding id {fid}")
        ids.add(fid)
        supersession[fid] = finding.get("supersedes", [])
        direction = finding.get("direction")
        if isinstance(fid, str) and isinstance(direction, str) and not fid.startswith(direction + "-"):
            errors.append(f"{fid} id prefix does not equal direction {direction}")
        report = report_by_direction.get(direction)
        if report is None:
            errors.append(f"{fid} has no report entry for direction {direction}")
        elif report.get("member") != finding.get("member"):
            errors.append(f"{fid} member does not match its direction report")

        direct_targets = finding.get("targets", [])
        patch_targets = (finding.get("minimal_patch") or {}).get("applies_to", [])
        seen_targets = set()
        for is_direct, targets in ((True, direct_targets), (False, patch_targets)):
            for target in targets:
                if not isinstance(target, dict):
                    continue
                aid = target.get("artifact")
                if is_direct:
                    if aid in seen_targets:
                        errors.append(f"{fid} duplicate target artifact {aid}")
                    seen_targets.add(aid)
                expected = artifacts.get(aid)
                if expected is None:
                    errors.append(f"{fid} unknown target artifact {aid}")
                elif target.get("sha256") != expected["sha256"]:
                    errors.append(f"{fid} stale/wrong hash for {aid}: {target.get('sha256')} != {expected['sha256']}")

        for loc in finding.get("locations", []):
            if not isinstance(loc, dict) or not isinstance(loc.get("path"), str):
                continue
            label = f"{fid} location {loc['path']}"
            try:
                path = project_path(root, loc["path"])
                if not path.is_file():
                    errors.append(label + ": file does not exist")
                    continue
                if "line_end" in loc and "line_start" in loc and loc["line_end"] < loc["line_start"]:
                    errors.append(label + ": line_end precedes line_start")
                if "line_start" in loc:
                    lines = path.read_bytes().count(b"\n")
                    if lines and loc["line_start"] > lines:
                        errors.append(label + f": line_start {loc['line_start']} exceeds {lines}")
                    if "line_end" in loc and loc["line_end"] > lines:
                        errors.append(label + f": line_end {loc['line_end']} exceeds {lines}")
                if "page" in loc and loc["path"] in by_path and "pages" in by_path[loc["path"]]:
                    pages = by_path[loc["path"]]["pages"]
                    if loc["page"] > pages:
                        errors.append(label + f": page {loc['page']} exceeds {pages}")
            except (ValueError, OSError) as exc:
                errors.append(label + f": {exc}")

        records = finding.get("evidence", {}).get("records", []) if isinstance(finding.get("evidence"), dict) else []
        for record in records:
            if not isinstance(record, dict):
                continue
            if "exit_code" in record and "expected_exit_code" in record and record["exit_code"] != record["expected_exit_code"]:
                errors.append(f"{fid} evidence exit code differs from expected exit code")
            if isinstance(record.get("path"), str):
                try:
                    path = project_path(root, record["path"])
                    if not path.is_file():
                        errors.append(f"{fid} missing evidence record {record['path']}")
                    elif "sha256" in record and digest(path) != record["sha256"]:
                        errors.append(f"{fid} evidence hash mismatch {record['path']}")
                except (ValueError, OSError) as exc:
                    errors.append(f"{fid} evidence {record['path']}: {exc}")

        patch = finding.get("minimal_patch")
        if finding.get("status") == "resolved-by-candidate" and patch is None:
            errors.append(f"{fid} claims candidate resolution without a candidate patch")
        if isinstance(patch, dict) and isinstance(patch.get("path"), str):
            contributor = patch.get("contributed_by", finding.get("member"))
            prefix = f".ultramath/smxz9bl8j/{contributor}/"
            if not patch["path"].startswith(prefix):
                errors.append(f"{fid} candidate patch is outside contributing member directory {contributor}")
            try:
                if not project_path(root, patch["path"]).is_file():
                    errors.append(f"{fid} missing candidate patch {patch['path']}")
            except (ValueError, OSError) as exc:
                errors.append(f"{fid} candidate patch: {exc}")

    for fid in sorted(ids):
        for old in supersession.get(fid, []):
            if old not in ids:
                errors.append(f"{fid} supersedes unknown id {old}")
            if old == fid:
                errors.append(f"{fid} supersedes itself")
    finding_by_id = {f.get("id"): f for f in findings if isinstance(f, dict) and f.get("id")}
    for fid in sorted(ids):
        for related in finding_by_id[fid].get("related", []):
            if related not in ids:
                errors.append(f"{fid} relates to unknown id {related}")
            if related == fid:
                errors.append(f"{fid} relates to itself")
    # Detect genuine directed cycles without mistaking a converging DAG for one.
    visit_state: dict[str, int] = {}
    def visit(node: str, trail: list[str]) -> None:
        if visit_state.get(node) == 1:
            errors.append("supersession cycle: " + " -> ".join(trail + [node]))
            return
        if visit_state.get(node) == 2:
            return
        visit_state[node] = 1
        for old in supersession.get(node, []):
            if old in ids:
                visit(old, trail + [node])
        visit_state[node] = 2
    for start in sorted(ids):
        visit(start, [])

    for err in errors:
        print("FAIL " + err)
    severities = Counter(f.get("severity", "invalid") for f in findings if isinstance(f, dict))
    statuses = Counter(f.get("status", "invalid") for f in findings if isinstance(f, dict))
    print("INFO directions=" + ",".join(sorted(report_by_direction)))
    print("INFO severity_counts=" + json.dumps(severities, sort_keys=True))
    print("INFO status_counts=" + json.dumps(statuses, sort_keys=True))
    print(f"FINDINGS_SUMMARY reports={len(reports)} findings={len(findings)} errors={len(errors)} complete_gate={'on' if args.complete or args.accepted else 'off'} accepted_gate={'on' if args.accepted else 'off'}")
    if errors:
        return 1
    print("FINDINGS_STATUS PASS (schema/cross-reference consistency only; claims are not independently proved by this script)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
