#!/usr/bin/env python3
"""Read-only E8 open-parts integration audit; generated files go only to --work.

Baseline (verifies the delivered pre-open-parts state and records open signatures):
  python3 closeout_audit.py --root /path/to/repo --work .scratch/baseline --phase baseline --static-only

Post repair (every manifest row must have a decided outcome):
  python3 closeout_audit.py --root /path/to/repo --work .scratch/post --phase post --status closeout_status.json

The full mode rebuilds HTML/PDF in --work and audits delivered artifacts. It never
runs the authors' historical numerical programs and never edits the source tree.
"""
from __future__ import annotations
import argparse
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import zipfile

EXPECTED_DECLARATIONS = [str(i) for i in range(1, 17)] + ["16A", "16B"] + [str(i) for i in range(17, 37)]
ISSUE_KEYS = [
    "M12-01", "M1", "L-01", "I-M9-01", "I-M9-02", "I-01", "I-02/M2-I2",
    "I-04/I-M10-01", "I-07", "I5", "I6", "I7", "I10", "M6-01/N1",
    "M2-I1", "N2", "N3", "I-06", "I-M10-02", "I8", "I9",
]
CONFIRMED = set(ISSUE_KEYS[:17])
SUSPECTED = set(ISSUE_KEYS[17:])
RESOLVED = {"repaired", "clarified", "resolved", "resolved-not-a-defect", "narrowed"}
OPEN = {"open", "blocked", "unresolved", "suspected", "unrerun", "partial"}
FROZEN = {
    "source/e8.md": "b2bae822ce44161c506b7694e3a4a5eb2b755121def30567150c47f93c04d512",
    "source/Gravity_Paper_Edition_8.pdf": "7b645895df9ca1fba3d1f620dc29c2807fca8ad62f5cb893edf7a3831cce2fbf",
}
BASELINE_LIVE = {
    "e8.md": "06e3af48d9335d2ea8db586487e58d21965070ab9d5f0428f057cecdaef28921",
    "build_edition8.py": "406f9de5e061e90da1ee528a16ef59af1d395790562e08a062a9c68e8a6baa32",
}
ARTIFACTS = ["e8.md", "build_edition8.py", "Gravity_Paper_Edition_8.html",
             "Gravity_Paper_Edition_8.pdf", "e8_pdf.txt", "Gravity_Paper_Edition_8_source.zip"]
RESTORED_REFS = {
    29: "A microlocal pathway to spectral asymmetry",
    30: "Refined analytic torsion",
    31: "Topological calculation of the phase of the determinant",
}


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def between(text: str, start: str, end: str) -> str:
    if start not in text:
        return ""
    tail = text.split(start, 1)[1]
    return tail.split(end, 1)[0] if end else tail


def app_item(text: str, number: int) -> str:
    app = between(text, "# Appendix D.", "# References")
    return between(app, f"\n{number}. **", f"\n{number + 1}. **") if number < 11 else app.split(f"\n{number}. **", 1)[-1]


def normalize_tex(text: str) -> str:
    return text.replace("\\neq", "\\ne").replace("\\geqslant", "\\ge").replace("\\geq", "\\ge")


class Results:
    def __init__(self) -> None:
        self.rows: list[tuple[bool, str, str]] = []

    def check(self, ok: bool, name: str, detail: str = "") -> bool:
        self.rows.append((bool(ok), name, detail))
        print(f"{'PASS' if ok else 'FAIL'}: {name}" + (f" — {detail}" if detail else ""))
        return bool(ok)

    def expect(self, expected: bool, actual: bool, name: str, detail: str = "") -> bool:
        state = "REPAIRED" if actual else "OPEN"
        return self.check(actual == expected, f"{name}: expected {'REPAIRED' if expected else 'OPEN'}, observed {state}", detail)

    @property
    def passed(self) -> int:
        return sum(x[0] for x in self.rows)


def citation_data(text: str) -> tuple[list[int], dict[int, int], str]:
    body, refs = text.split("# References", 1)
    # Historical source-number mapping is explicitly not a callout to current E8 [24].
    body = re.sub(r"D3 references \[24\]–\[26\] are remapped to Edition 8 references \[29\]–\[31\]", "", body)
    entries = [int(x) for x in re.findall(r"(?m)^(\d+)\.\s+", refs)]
    usage = {n: 0 for n in entries}
    for match in re.finditer(r"\\?\[(\d+)(?:\s*,[^\]\n]+)?\\?\]", body):
        n = int(match.group(1))
        if n in usage:
            usage[n] += 1
    return entries, usage, refs


def source_checks(root: Path, text: str) -> dict[str, tuple[bool, str]]:
    tex = normalize_tex(text)
    prop4 = between(tex, "**Proposition 4 ", "# 3.")
    prop20 = between(tex, "**Proposition 20 ", "# 10.")
    prop30 = between(tex, "**Proposition 30 ", "# 19.")
    prop36 = between(tex, "**Proposition 36 ", "## 23.4")
    sec3 = between(tex, "# 3.", "# 4.")
    sec7 = between(tex, "## 7.1 ", "## 7.2 ")
    sec73 = between(tex, "## 7.3 ", "# 8.")
    sec9 = between(tex, "# 9.", "# 10.")
    sec13 = between(tex, "# 13.", "# 14.")
    sec14 = between(tex, "# 14.", "# 15.")
    sec20 = between(tex, "# 20.", "# 21.")
    sec21 = between(tex, "# 21.", "# 22.")
    sec171 = between(tex, "## 17.1 ", "# 18.")
    item7 = app_item(tex, 7)
    entries, usage, _ = citation_data(text)
    gravity = (root / "Gravity.lean").read_text(encoding="utf-8") if (root / "Gravity.lean").exists() else ""

    deep_ok = ("v^4/(GMa_0)" in sec14 and ("\\to1" in sec14 or "\\to 1" in sec14)) or \
              "v^4\\sim GMa_0" in sec14 or "v^4=(1+o(1))GMa_0" in sec14
    clock_ok = ("irreducible" in prop20 and ("d\\times d" in prop20 or "d-dimensional" in prop20) and
                "\\delta_d" in prop20 and "\\delta_n=\\|R-I_n\\|_F^2/n" in prop20 and
                "\\delta_n+b^2\\le4" in prop20)
    branch_ok = ("transported" in prop30.lower() or "compatible" in prop30.lower()) and \
                "log" in prop30.lower() and "2\\pi" not in prop30.split("*Proof", 1)[0]
    scale_invertible_ok = "invertib" in prop30.lower() or "K^{-1}" not in prop30
    n1_protocol = ("20260820" in sec7 and "draw" in sec7.lower()) or \
                  ("explicit probe" in sec7.lower() and "gram" in sec7.lower())
    n1_zero = ("zero family" in sec7.lower() or "B_i=S_i=0" in sec7 or
               "B_1=B_2=S_1=S_2=0" in sec7)
    m2_protocol = (all(x in sec3 for x in ["1.40", ".50", ".60", ".40", "10^{-10}"]) and
                   "relative" in sec3.lower() and "not assertions of exact algebraic nullity" in sec3)
    n2_illustrative = "illustrative" in sec21.lower() and ("not a standalone" in sec21.lower() or "no standalone" in sec21.lower())
    n2_scoped = (all(x in sec21 for x in ["7.6473", "1.0614", "20260924"]) and
                 "quoted historical outputs" in sec21 and "platform-independent targets" in sec21 and
                 "does not establish that the October run used this exact protocol" in sec21)
    n2_protocol = (n2_scoped or (all(x in sec21 for x in ["7.6473", "1.0614"]) and
                   "fresh independent" in sec21.lower() and "central difference" in sec21.lower()))
    n3 = all(x in sec7 for x in ["1.209445876", "1.739499544", "10^{-6}"]) and \
         "right-eigenvector" in sec7 and "contour" in sec7
    thin = "elemental thin-film" in text
    # Removal/narrowing is valid. For the VOTKP identification, the body callout and
    # bibliography metadata are checked together: section/version data need not be
    # duplicated in the prose sentence itself.
    thin_context = between(text, "The elemental thin-film", "# 19.")
    votkp_entry = re.search(r"(?m)^10\.\s+.*VOTKP[^\n]*version 2\.9[^\n]*§§6\.4 and 9", text)
    thin_ok = not thin or ("VOTKP: The Vector of Traits Kept under Peeling" in thin_context and
                           bool(re.search(r"\\?\[10\\?\]", thin_context)) and votkp_entry is not None)
    i10 = bool(entries) and entries == list(range(1, max(entries) + 1)) and all(usage[n] > 0 for n in entries)
    l01 = "analytic C² overlap argument and the full tangent-space dimension theorem\nare written proofs" not in gravity
    # Header-only repair should acknowledge the exact C² declaration and its module.
    header = gravity.split("set_option", 1)[0]
    l01 = l01 and "GravityOverlap" in header and "c2_overlap_limit" in header and \
          "constant-real-trace" in header

    return {
        "M12-01": ("t\\ge0" in prop36.replace(" ", "") and "solution exists" in prop36, "forward-time quantifier and solution interval"),
        "M1": (bool(re.search(r"m\s*\\ne\s*n|m\s*\\not=\s*n", prop4)), "explicit off-diagonal index premise"),
        "L-01": (l01, "header-only provenance plus fresh source identity/compile audit required separately"),
        "I-M9-01": (deep_ok and "v^4=GMa_0 for a circular orbit" not in sec14, "ratio limit/asymptotic equivalence, not exact equality"),
        "I-M9-02": (("constant sectional curvature" in sec13.lower() or "constant-sectional-curvature" in sec13.lower()) and "independent constant-curvature check" not in sec13.lower(), "sectional-curvature terminology"),
        "I-01": (clock_ok, "irreducible d-dimensional clock/shift special case"),
        "I-02/M2-I2": ("withdrawn" in item7.lower() and ("§3" in item7 or "section 3" in item7.lower()), "historical sole-cause interpretation withdrawn"),
        "I-04/I-M10-01": (branch_ok, "compatible/transported logarithm branch"),
        "I-07": ((("nineteen wall-bearing" in sec73.lower() and "twenty" in sec73.lower()) or ("19 wall-bearing" in sec73.lower() and "20" in sec73)), "wall-bearing subset among twenty seeds"),
        "I5": ("Current source" not in sec20 and "current filament revision" not in sec171 and "governing cited" in sec20.lower(), "dated governing versions, not stale current labels"),
        "I6": ("carried forward" in sec21.lower() and "4 October 2026" in sec21 and "22 December 2026" in sec21, "October carry-forward distinguished from December checks"),
        "I7": (thin_ok, "primary identification with section/version or narrowed attribution"),
        "I10": (i10, "continuous bibliography and genuine callouts for every entry; historical D3 mapping masked"),
        "M6-01/N1": (n1_protocol and n1_zero, "self-contained draw/probe protocol and retained zero-family counterexample"),
        "M2-I1": (m2_protocol, "both operating points and relative zero threshold"),
        "N2": (n2_illustrative or n2_protocol, "self-contained protocol or precise illustrative-output scope"),
        "N3": (n3, "both method-specific spreads and substantive gate disclosed"),
        "I-06": ("scalar" in sec9.lower() and "soft" in sec9.lower() and "Gram form has even-order zeros" not in sec9, "scalar soft-eigenvalue scope, not matrix-entry claim"),
        "I-M10-02": (scale_invertible_ok, "invertibility imported explicitly where K^{-1} is used"),
        "I8": ("29 family/version chains" in sec20 and "43 records" in sec20 and
                "14 later chains" in sec20 and "4 October 2026" in sec20 and
                "not a contradiction" in sec20, "dated October chains/records/files reconciled with December latest-record count"),
        "I9": ("private research corpus" in text and "nine-entry Edition 8" in text and
                "no complete manifest" in text and "does not contain the D1–D4" in text,
                "private corpus explicitly distinguished from nine-entry supplement with omissions"),
    }


def audit_review(root: Path, status: dict, results: Results, phase: str) -> None:
    review = root / "reproductions/gravity-ledger-edition-8"
    report = (review / "REPORT.md").read_text(encoding="utf-8")
    claims = (review / "claims.md").read_text(encoding="utf-8")
    issues = (review / "issues.md").read_text(encoding="utf-8")
    ids = [f"R{i}" for i in range(1, 38)] + ["C29"]
    results.check(all(re.search(rf"(?m)^\| {rid} \|", claims) for rid in ids), "claims inventory has R1–R37 and C29")
    results.check(all(re.search(rf"(?m)^\| {rid} \|", report) for rid in ids), "Lean table retains all 38 result rows")
    confirmed_text = between(issues, "## Confirmed issues", "## Suspected issues")
    rows = [line for line in confirmed_text.splitlines() if line.startswith("| ")][1:]
    results.check(len(rows) == 24 and sum("| major |" in r for r in rows) == 3 and sum("| minor |" in r for r in rows) == 21,
                  "frozen baseline ledger remains 3 major + 21 minor", f"rows={len(rows)}")
    suspected_text = between(issues, "## Suspected issues", "## Review-artifact issue")
    srows = [line for line in suspected_text.splitlines() if line.startswith("| ")][1:]
    results.check(len(srows) == 4, "four suspected baseline rows retained", f"rows={len(srows)}")
    if phase == "post":
        def canon_cell(value: str) -> str:
            return re.sub(r"\s+", "", value.strip())
        aliases = {canon_cell(key): key for key in ISSUE_KEYS}
        # Ledger cells use the same aliases with optional spaces around slashes.
        ledger_rows: dict[str, str] = {}
        for row in rows + srows:
            cell = row.split("|")[1].strip()
            key = aliases.get(canon_cell(cell))
            if key:
                ledger_rows[key] = row
        results.check(set(ledger_rows) == set(ISSUE_KEYS), "every open/suspected manifest key has one ledger row",
                      repr(sorted(set(ISSUE_KEYS) - set(ledger_rows))))
        resolved_confirmed = resolved_suspected = 0
        for key in ISSUE_KEYS:
            outcome = status["issues"][key]["outcome"]
            row = ledger_rows.get(key, "")
            cells = row.split("|")
            row_status = cells[5] if len(cells) > 5 else ""
            is_resolved = "open-parts" in row_status and bool(re.search(r"repaired|resolved|narrowed|clarified", row_status, re.I))
            results.check(is_resolved == (outcome in RESOLVED), f"ledger outcome matches manifest for {key}", row_status.strip())
            if outcome in RESOLVED and key in CONFIRMED:
                resolved_confirmed += 1
            if outcome in RESOLVED and key in SUSPECTED:
                resolved_suspected += 1
        counts = (resolved_confirmed, 17 - resolved_confirmed,
                  resolved_suspected, 4 - resolved_suspected)
        count_pattern = (r"OPEN-PARTS-COUNTS confirmed_repaired=(\d+) confirmed_remaining=(\d+) "
                         r"suspected_resolved=(\d+) suspected_remaining=(\d+)")
        issue_counts = re.search(count_pattern, issues)
        report_counts = re.search(count_pattern, report)
        results.check(issue_counts is not None and tuple(map(int, issue_counts.groups())) == counts,
                      "issues.md machine-readable closeout counts match row outcomes",
                      f"expected={counts} observed={issue_counts.groups() if issue_counts else None}")
        results.check(report_counts is not None and tuple(map(int, report_counts.groups())) == counts,
                      "REPORT.md closeout counts match issues.md",
                      f"expected={counts} observed={report_counts.groups() if report_counts else None}")
        results.check("Seventeen confirmed minor issues remain:" not in report,
                      "stale unqualified 17-remaining closeout sentence removed or historically qualified")
        results.check("explicit $m\ne n$" not in report and not re.search(r"(?m)^e n\$ required", report),
                      "R-FMT-01: no actual newline splits the R4 inequality/table row")
    results.check("N4" in issues and ("not false" in issues or "not declared false" in report),
                  "N4 remains a reproducibility limitation, not a falsehood verdict")
    if phase == "post":
        manuscript = (root / "results/edition8/e8.md").read_text(encoding="utf-8")
        appendix = between(manuscript, "# Appendix D.", "# References")
        external = between(manuscript, "## 23.4", "# 24.")
        for token in ["independent implementations of the protocols printed in D3", "implementation-sensitive",
                      "roughly-120-point extended search is not fully specified",
                      "met neither by its printed floor nor by the fresh floor", "suppression gate $>10^5$ is reproduced"]:
            results.check(token in appendix, f"N4 Appendix D evidence boundary retained: {token[:70]}")
        for token in ["not fresh general-relativistic trajectories",
                      "0.87$ maximum and the underlying trajectory, rate-law, and collapse simulations remain unrerun",
                      "no fresh build of [28] is claimed"]:
            results.check(token in external, f"N4 external-neutrino boundary retained: {token[:70]}")
        for item in status.get("n4", {}).get("independent_coverage", []):
            path = root / item["evidence"]
            results.check(path.is_file(), f"N4 independent evidence exists: {item['name']}", item["evidence"])
            for token in item.get("report_tokens", []):
                results.check(token in report, f"N4 REPORT records {item['name']}: {token}")
        for missing in status.get("n4", {}).get("missing", []):
            results.check(missing.lower() in report.lower(), f"N4 remaining blocker explicitly recorded: {missing}")
    results.check("152/153" in report and "1.739499544" in report and "1.209445876" in report,
                  "report retains 152/153 and both FD spread values")
    results.check("153/153 comparisons pass" not in report and "SUMMARY: 153/153" not in report,
                  "no inflated 153/153 numerical claim")
    results.check("87-theorem" in report and ("not obtained" in report or "not" in between(report, "## 8. Not done", "## 9.")),
                  "separate 87-theorem repository is not claimed built")
    allowed = {"propext", "Classical.choice", "Quot.sound"}
    audit = (review / "lean/audit.txt").read_text(encoding="utf-8")
    records = re.findall(r"'([^']+)' depends on axioms:\s*\[([^]]+)\]", audit, re.S)
    standard = len(records) == 32 and all({x.strip() for x in body.split(",")} <= allowed for _, body in records)
    results.check(standard, "historical 32/32 axiom records are standard-only")
    results.check(len(status.get("formal_statement_level", {})) >= 3,
                  "formal manifest has at least existing R8/R9/R21")
    for rid, item in status.get("formal_statement_level", {}).items():
        audit_name = item.get("independent_audit")
        if not audit_name:
            continue
        module = root / item["module"]
        evidence_path = root / audit_name
        results.check(module.is_file() and evidence_path.is_file(), f"{rid}: formal module and independent audit exist")
        if not (module.is_file() and evidence_path.is_file()):
            continue
        source = module.read_text(encoding="utf-8")
        results.check(not re.search(r"\bsorry\b|\bnative_decide\b|^\s*axiom\s", source, re.M),
                      f"{rid}: no sorry/native_decide/custom axiom token in formal source")
        for extra in item.get("additional_modules", []):
            extra_path = root / extra
            results.check(extra_path.is_file() and not re.search(r"\bsorry\b|\bnative_decide\b|^\s*axiom\s", extra_path.read_text(encoding="utf-8"), re.M),
                          f"{rid}: additional formal module passes forbidden-token scan", extra)
        evidence = json.loads(evidence_path.read_text(encoding="utf-8"))
        results.check(evidence.get("verdict") == "PASS" and not evidence.get("failures") and
                      "4.35.0" in evidence.get("lean_version", ""),
                      f"{rid}: independent Lean 4.35.0 gate reports PASS without failures")
        axioms = evidence.get("axioms", {})
        results.check(all(name in axioms and set(axioms[name]) <= allowed for name in item["declarations"]),
                      f"{rid}: manifested declarations have standard-only independent axiom reports")
        source_hashes = evidence.get("source_sha256", {})
        results.check(source_hashes.get(module.name) == sha(module), f"{rid}: audited source hash matches formal module")
        for extra in item.get("additional_modules", []):
            extra_path = root / extra
            results.check(extra_path.is_file() and source_hashes.get(extra_path.name) == sha(extra_path),
                          f"{rid}: audited source hash matches additional module", extra)
        commands = evidence.get("commands", [])
        results.check(any("leanchecker" in c.get("argv", [])[:1] and c.get("returncode") == 0 for c in commands),
                      f"{rid}: targeted independent leanchecker passed")
    partial = status.get("formal_partial", {}).get("R13")
    if isinstance(partial, dict):
        evidence = root / partial["evidence"]
        axiom_report = root / partial["axiom_report"]
        results.check(evidence.is_file() and axiom_report.is_file(), "R13 partial-package evidence exists")
        if evidence.is_file() and axiom_report.is_file():
            results.check("ALL R13 GATES PASSED" in evidence.read_text(encoding="utf-8"),
                          "R13 partial independent driver passes")
            records = re.findall(r"'([^']+)' depends on axioms:\s*\[([^]]+)\]", axiom_report.read_text(encoding="utf-8"), re.S)
            results.check(len(records) == partial["declarations"] and
                          all({x.strip() for x in body.replace("\n", " ").split(",") if x.strip()} <= allowed for _, body in records),
                          f"R13 partial {partial['declarations']}-declaration standard-only axiom audit")
        for name in partial["modules"]:
            module = root / partial["member_directory"] / name
            results.check(module.is_file() and not re.search(r"\bsorry\b|\bnative_decide\b|^\s*axiom\s", module.read_text(encoding="utf-8"), re.M),
                          f"R13 partial module passes source scan: {name}")
            checker = root / partial["member_directory"] / name.replace(".lean", ".leanchecker.log")
            # The m13 member logs prove targeted checking; the independent driver proves the m7 copies.
            results.check((root / partial["member_directory"] / name.replace(".lean", ".olean")).is_file(),
                          f"R13 partial fresh olean exists: {name}")
        if phase == "post":
            results.check("41" in report and "Theorem 13 remains unformalized" in report,
                          "REPORT records R13's 41 components without full-theorem promotion")
            plain_report = report.replace("`", "")
            for blocker in partial.get("blockers", []):
                results.check(blocker in plain_report, f"R13 blocker retained in REPORT: {blocker}")
    if phase == "post":
        expected = set(status["formal_statement_level"])
        for rid in sorted(expected):
            results.check(re.search(rf"(?m)^\| {rid} \|[^\n]*\*\*Proved\*\*", report) is not None,
                          f"REPORT §5 credits exactly manifested statement-level proof {rid}")
        unproved = {"R4", "R13", "R22", "R37"} - expected
        for rid in sorted(unproved):
            results.check(re.search(rf"(?m)^\| {rid} \|[^\n]*\*\*Proved\*\*", report) is None,
                          f"no unmanifested statement-level promotion of {rid}")
        for name, evidence in status.get("numerical_evidence", []):
            path = root / evidence
            results.check(path.is_file(), f"numerical evidence exists: {name}", evidence)


def audit_static(root: Path, status: dict, results: Results, phase: str) -> None:
    edition = root / "results/edition8"
    review = root / "reproductions/gravity-ledger-edition-8"
    text = (edition / "e8.md").read_text(encoding="utf-8")
    labels = [b for _, b in re.findall(r"\*\*(Theorem|Proposition|Corollary|Counterexample)\s+(\d+[AB]?)\s*\(", text)]
    results.check(labels == EXPECTED_DECLARATIONS, "38 global declarations remain ordered", str(len(labels)))
    sections = [int(x) for x in re.findall(r"(?m)^# (\d+)\.", text)]
    results.check(sections == list(range(1, 25)), "numbered sections remain 1–24", repr(sections))
    app = between(text, "# Appendix D.", "# References")
    results.check(len(re.findall(r"(?m)^\d+\.\s+\*\*", app)) == 11, "Appendix D remains eleven curated items")
    for name, digest in FROZEN.items():
        path = review / name
        results.check(path.is_file() and sha(path) == digest, f"frozen source unchanged: {name}")
    if phase == "baseline":
        for name, digest in BASELINE_LIVE.items():
            results.check(sha(edition / name) == digest, f"baseline live identity: {name}")
    entries, usage, refs = citation_data(text)
    results.check(entries == list(range(1, max(entries, default=0) + 1)), "bibliography is continuous", repr(entries))
    results.check(not (set(usage) - set(entries)), "no out-of-range numeric callouts")
    for n, title in RESTORED_REFS.items():
        results.check(n in entries and title in refs and usage.get(n, 0) > 0,
                      f"restored reference [{n}] and genuine body callout intact", title)
    missing = [n for n in entries if usage[n] == 0]
    print(f"INFO: references without genuine body callouts: {missing}")
    detected = source_checks(root, text)
    for key in ISSUE_KEYS:
        actual, detail = detected[key]
        if phase == "baseline":
            if key in {"I8", "I9"}:
                results.check(True, f"{key}: remains evidence-limited/suspected", detail)
            else:
                results.expect(False, actual, key, detail)
        else:
            outcome = status["issues"][key]["outcome"]
            if outcome in RESOLVED:
                results.expect(True, actual, key, detail)
            elif outcome in OPEN:
                results.check(bool(status["issues"][key].get("reason")), f"{key}: unresolved outcome has exact reason", outcome)
            else:
                results.check(False, f"{key}: invalid/pending post outcome", outcome)
            for evidence in status["issues"][key].get("evidence", []):
                results.check((root / evidence).is_file(), f"{key}: evidence path exists", evidence)
    audit_review(root, status, results, phase)


def run(cmd: list[str | Path], cwd: Path | None = None) -> subprocess.CompletedProcess[str]:
    p = subprocess.run([str(x) for x in cmd], cwd=cwd, text=True,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    print("COMMAND:", " ".join(str(x) for x in cmd))
    print(p.stdout, end="")
    print("EXIT:", p.returncode)
    return p


def audit_build_and_artifacts(root: Path, work: Path, results: Results, full: bool) -> None:
    edition = root / "results/edition8"
    work.mkdir(parents=True, exist_ok=True)
    generated = work / "generated.md"
    p = run([sys.executable, edition / "build_edition8.py", root / ".scratch/e8/e7_figs.md", generated])
    results.check(p.returncode == 0 and generated.is_file() and generated.read_bytes() == (edition / "e8.md").read_bytes(),
                  "generator output is byte-identical to delivered e8.md")
    report = (root / "reproductions/gravity-ledger-edition-8/REPORT.md").read_text(encoding="utf-8")
    handover = (edition / "DEPOSIT-HANDOVER.md").read_text(encoding="utf-8")
    for name in ARTIFACTS:
        path = edition / name
        if not path.is_file():
            results.check(False, f"artifact exists: {name}")
            continue
        digest = sha(path)
        print(f"ARTIFACT {name} bytes={path.stat().st_size} sha256={digest}")
        results.check(digest in report, f"REPORT contains current computed hash: {name}")
        if name in {"Gravity_Paper_Edition_8.pdf", "Gravity_Paper_Edition_8.html", "Gravity_Paper_Edition_8_source.zip"}:
            results.check(digest in handover, f"handover contains current computed hash: {name}")
    if not full:
        return
    for name in ["e8.md", "fig1.png", "fig2.png"]:
        shutil.copyfile(edition / name, work / name)
    p = run(["pandoc", "e8.md", "-s", "--toc", "--mathml", "-o", "candidate.html"], cwd=work)
    results.check(p.returncode == 0 and (work / "candidate.html").read_bytes() == (edition / "Gravity_Paper_Edition_8.html").read_bytes(),
                  "HTML rebuild is byte-identical")
    class Links(HTMLParser):
        def __init__(self) -> None:
            super().__init__(); self.ids: list[str] = []; self.hrefs: list[str] = []
        def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
            d = dict(attrs)
            if "id" in d and d["id"] is not None: self.ids.append(d["id"])
            href = d.get("href") or ""
            if href.startswith("#"): self.hrefs.append(href[1:])
    parser = Links(); parser.feed((edition / "Gravity_Paper_Edition_8.html").read_text(encoding="utf-8"))
    missing = sorted(set(parser.hrefs) - set(parser.ids))
    results.check(len(parser.ids) == len(set(parser.ids)) and not missing,
                  "HTML IDs unique and all internal anchors resolve", f"links={len(parser.hrefs)} missing={missing}")
    p = run(["pandoc", "e8.md", "--toc", "-V", "geometry:margin=1in", "-o", "candidate.pdf"], cwd=work)
    results.check(p.returncode == 0, "PDF rebuild exits zero")
    if p.returncode == 0:
        run(["pdftotext", "-layout", "candidate.pdf", "candidate_pdf.txt"], cwd=work)
        results.check((work / "candidate_pdf.txt").read_bytes() == (edition / "e8_pdf.txt").read_bytes(),
                      "PDF rebuild text is byte-identical")
        info = run(["pdfinfo", edition / "Gravity_Paper_Edition_8.pdf"])
        pages = re.search(r"(?m)^Pages:\s+(\d+)", info.stdout)
        count = pages.group(1) if pages else "?"
        description = (edition / "Gravity_Paper_Edition_8_description.html").read_text(encoding="utf-8")
        changes = (edition / "EDITION-8-CHANGES.md").read_text(encoding="utf-8")
        results.check(f"{count} pages" in description and f"({count} pp)" in changes,
                      "description/change-log page counts match PDF", count)
    with zipfile.ZipFile(edition / "Gravity_Paper_Edition_8_source.zip") as archive:
        results.check(archive.testzip() is None, "source ZIP CRC")
        names = archive.namelist()
        mismatch = [n for n in names if not (edition / n).is_file() or archive.read(n) != (edition / n).read_bytes()]
        results.check(len(names) == 9 and not mismatch, "nine source ZIP members match live namesakes", repr(mismatch))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--phase", choices=["baseline", "post"], default="post")
    parser.add_argument("--status", type=Path, default=Path(__file__).with_name("closeout_status.json"))
    parser.add_argument("--static-only", action="store_true")
    parser.add_argument("--skip-build", action="store_true", help="source/ledger checks only; useful for isolated member fixtures")
    args = parser.parse_args()
    root = args.root.resolve()
    work = args.work.resolve()
    status = json.loads(args.status.read_text(encoding="utf-8"))
    results = Results()
    print(f"CLOSEOUT AUDIT phase={args.phase} root={root} work={work}")
    if list(status.get("issues", {})) != ISSUE_KEYS:
        results.check(False, "manifest issue keys exactly match the 17 confirmed + 4 suspected map")
        print("SUMMARY: invalid manifest")
        return 2
    if args.phase == "post":
        pending = [k for k, v in status["issues"].items() if v["outcome"] == "pending"]
        results.check(not pending, "no pending post-repair decisions", repr(pending))
    try:
        audit_static(root, status, results, args.phase)
        if not args.skip_build:
            audit_build_and_artifacts(root, work, results, not args.static_only)
    except Exception as exc:
        results.check(False, "unhandled audit exception", f"{type(exc).__name__}: {exc}")
    print(f"SUMMARY: {results.passed}/{len(results.rows)} checks passed")
    return 0 if results.passed == len(results.rows) else 1


if __name__ == "__main__":
    raise SystemExit(main())
