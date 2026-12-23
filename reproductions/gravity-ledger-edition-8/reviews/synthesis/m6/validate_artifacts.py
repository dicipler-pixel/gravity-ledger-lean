#!/usr/bin/env python3
"""Read-only identity, manifest and PDF-text checks for the comparative review.

This does not rebuild a paper, inspect rendered pages, or certify mathematics.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
DEFAULT_ROOT = HERE.parents[2]


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def safe_project_path(root: Path, relative: str) -> Path:
    p = PurePosixPath(relative)
    if p.is_absolute() or not p.parts or any(x in ("", ".", "..") for x in p.parts):
        raise ValueError(f"unsafe project-relative path: {relative!r}")
    return root.joinpath(*p.parts)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, default=DEFAULT_ROOT)
    ap.add_argument("--identities", type=Path, default=HERE / "artifact_identities.json")
    args = ap.parse_args()
    root = args.root.resolve()
    spec = json.loads(args.identities.read_text(encoding="utf-8"))
    artifacts = {a["id"]: a for a in spec["artifacts"]}
    if len(artifacts) != len(spec["artifacts"]):
        print("FAIL duplicate artifact id")
        return 2

    total = passed = 0
    failures: list[str] = []

    def check(ok: bool, label: str, detail: str = "") -> None:
        nonlocal total, passed
        total += 1
        if ok:
            passed += 1
            print(f"PASS {label}" + (f" :: {detail}" if detail else ""))
        else:
            failures.append(label)
            print(f"FAIL {label}" + (f" :: {detail}" if detail else ""))

    check(spec.get("review_id") == "smxz9bl8j", "review id", repr(spec.get("review_id")))
    data_by_id: dict[str, bytes] = {}
    for aid, a in artifacts.items():
        try:
            path = safe_project_path(root, a["path"])
            data = path.read_bytes()
            data_by_id[aid] = data
        except (OSError, ValueError, KeyError) as exc:
            check(False, f"{aid} readable", str(exc))
            continue
        actual_hash = sha256(data)
        check(actual_hash == a["sha256"], f"{aid} sha256", actual_hash)
        check(len(data) == a["bytes"], f"{aid} bytes", f"actual={len(data)} expected={a['bytes']}")
        if "lines" in a:
            lines = data.count(b"\n")
            check(lines == a["lines"], f"{aid} LF lines", f"actual={lines} expected={a['lines']}")
        if "pages" in a:
            try:
                cp = subprocess.run(["pdfinfo", str(path)], check=False, capture_output=True)
                text = cp.stdout.decode("utf-8", "replace")
                match = re.search(r"(?m)^Pages:\s+(\d+)\s*$", text)
                pages = int(match.group(1)) if cp.returncode == 0 and match else None
                check(pages == a["pages"], f"{aid} PDF pages", f"actual={pages} expected={a['pages']}; pdfinfo_rc={cp.returncode}")
            except OSError as exc:
                check(False, f"{aid} pdfinfo", str(exc))

    source_maps = []
    for manifest_id, output_id in spec["zero_manifest_pairs"]:
        try:
            m = json.loads(data_by_id[manifest_id].decode("utf-8"))
            out = artifacts[output_id]
            check(m["output"] == out["path"], f"{manifest_id} output path", m["output"])
            check(m["sha256"] == sha256(data_by_id[output_id]), f"{manifest_id} output hash")
            check(m["bytes"] == len(data_by_id[output_id]), f"{manifest_id} output bytes")
            check(m["lines"] == data_by_id[output_id].count(b"\n"), f"{manifest_id} output lines")
            source_maps.append(m["sources"])
            zc = safe_project_path(root, out["path"]).parent
            for name, expected in sorted(m["sources"].items()):
                try:
                    actual = sha256(safe_project_path(root, f"results/zero-citation/{name}").read_bytes())
                    check(actual == expected, f"{manifest_id} source {name}", actual)
                except (OSError, ValueError) as exc:
                    check(False, f"{manifest_id} source {name}", str(exc))
            supplement = zc / "integration-supplements.md"
            actual = sha256(supplement.read_bytes())
            check(actual == m["integration_supplements"], f"{manifest_id} integration supplement", actual)
        except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError) as exc:
            check(False, f"{manifest_id} manifest structure", str(exc))
    if len(source_maps) == 2:
        check(source_maps[0] == source_maps[1], "expanded/simplified source hashes coincide")

    for pdf_id, text_id in spec["pdf_text_pairs"]:
        try:
            pdf = safe_project_path(root, artifacts[pdf_id]["path"])
            cp = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], check=False, capture_output=True)
            check(cp.returncode == 0, f"{pdf_id} pdftotext exit", f"rc={cp.returncode}; stderr={cp.stderr.decode('utf-8', 'replace').strip()}")
            if cp.returncode == 0:
                check(cp.stdout == data_by_id[text_id], f"{pdf_id} fresh layout text identity", f"bytes={len(cp.stdout)}")
        except (OSError, KeyError, ValueError) as exc:
            check(False, f"{pdf_id} fresh text extraction", str(exc))

    synthesis = root / "results/gravity-synthesis/REPORT.md"
    print(f"INFO central synthesis currently {'present' if synthesis.exists() else 'absent'} :: {synthesis.relative_to(root)}")
    print(f"ARTIFACT_SUMMARY checks={total} passed={passed} failed={total-passed}")
    if failures:
        print("FAILED_CHECKS " + ", ".join(failures))
        return 1
    print("ARTIFACT_STATUS PASS (identity/manifest/text checks only; not a build, mathematical or visual certificate)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
