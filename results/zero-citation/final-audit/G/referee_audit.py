#!/usr/bin/env python3
"""Direction-G referee checks. Writes only beneath the supplied work directory."""
from pathlib import Path
import hashlib, json, os, re, shutil, subprocess, sys

ROOT = Path(sys.argv[1]).resolve()
WORK = Path(sys.argv[2]).resolve()
ZC = ROOT / "results/zero-citation"
WORK.mkdir(parents=True, exist_ok=True)
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
run = lambda *a, **kw: subprocess.run(*a, text=True, capture_output=True, **kw)

print("== Manifest and independent citation scan ==")
manifest = json.loads((ZC / "single-paper-manifest.json").read_text())
paper = ZC / "single-paper.md"
assert manifest["sha256"] == sha(paper)
assert manifest["bytes"] == len(paper.read_bytes())
assert manifest["lines"] == paper.read_text().count("\n")
for name, expected in manifest["sources"].items():
    assert sha(ZC / name) == expected, name
print(f"manifest: PASS ({len(manifest['sources'])} source hashes; {manifest['bytes']} bytes; {manifest['lines']} lines)")
supplement = ZC / "integration-supplements.md"
if "integration_supplements" in manifest:
    assert sha(supplement) == manifest["integration_supplements"]
tracked = [paper, ZC / "build_single_paper.py", ZC / "single-paper-manifest.json", ZC / "D8-neutrino-cut-checks.py"] + ([supplement] if supplement.exists() else [])
start_hashes = {str(p): sha(p) for p in tracked}
text = paper.read_text()
patterns = {
    "citation_commands": r"\\[A-Za-z]*cite[A-Za-z]*\b|\\bib(?:item|liography)\b|\\begin\{thebibliography\}",
    "urls_or_identifiers": r"https?://|\b(?:doi|arxiv|isbn|issn)\b",
    "numeric_brackets": r"\[\s*\d+(?:\s*[,;\-–—]\s*\d+)*\s*\]",
    "author_year": r"\b[A-Z][A-Za-z'-]+(?:\s+et\s+al\.)?\s+\((?:19|20)\d{2}[a-z]?\)",
    "et_al": r"\bet\s+al\.",
    "reference_heading": r"(?im)^\s{0,3}#{1,6}\s+(?:references|bibliography|works cited)\s*$",
    "markdown_link_or_footnote": r"\[[^\]\n]+\]\([^\)\n]+\)|\[\^[^\]\n]+\]",
}
for name, pattern in patterns.items():
    hits = [(text.count("\n", 0, m.start()) + 1, m.group(0)) for m in re.finditer(pattern, text, re.I)]
    print(f"{name}: {len(hits)} hit(s)" + (f" {hits[:12]}" if hits else ""))
    if name != "numeric_brackets":
        assert not hits, (name, hits[:12])
for residue in ("Edition 8", "DRIVE:**"):
    assert residue not in text
assert not re.search(r"(?m)^\.ultramath/", text)
print("independent zero-citation/editorial-residue scan: PASS")

print("\n== Second S8 run and all stored-output comparisons ==")
out2 = WORK / "s8-run2"
env = dict(os.environ)
proc = run(["bash", str(ZC / "S8-verify-all.sh"), str(ROOT), str(out2)], cwd=ROOT, env=env)
(WORK / "S8-run2.log").write_text(proc.stdout + proc.stderr)
print("S8 second exit:", proc.returncode)
assert proc.returncode == 0, proc.stdout + proc.stderr
stored = ["A4-reciprocity-verify.out", "A5-moving-wall-verification.txt", "B4-source_check.out", "B8-verify.out", "B9-verify.out", "audit.out", "check_b7.out", "checks.out", "independent_audit.out", "screen_check.out", "verify_b5.out", "exact_output.txt", "verify_overlap.out", "wall_check.out"]
for name in stored:
    assert (out2 / name).read_bytes() == (ZC / name).read_bytes(), name
print("all 14 generated outputs compare byte-for-byte with stored outputs: PASS")
out1 = WORK.parent / "repro-run1"
if out1.is_dir():
    assert sorted(p.name for p in out1.iterdir()) == sorted(p.name for p in out2.iterdir())
    for p in out1.iterdir():
        assert p.read_bytes() == (out2 / p.name).read_bytes(), p.name
    print("two independent S8 output directories: IDENTICAL")

print("\n== Current D8 and package versions ==")
import numpy, sympy, scipy, mpmath
print("Python", sys.version.split()[0], "NumPy", numpy.__version__, "SymPy", sympy.__version__, "SciPy", scipy.__version__, "mpmath", mpmath.__version__)
d8work = WORK / "d8-work"
d8work.mkdir(exist_ok=True)
(d8work / "D8-neutrino-cut-paper_part.md").symlink_to(ZC / "D8-neutrino-cut-paper_part.md")
proc = run([sys.executable, str(ZC / "D8-neutrino-cut-checks.py")], cwd=d8work)
(WORK / "D8-current.out").write_text(proc.stdout + proc.stderr)
print("D8 current exit:", proc.returncode)
assert proc.returncode == 0, proc.stdout + proc.stderr
assert proc.stdout.encode() == (ZC / "D8-neutrino-cut-checks.out").read_bytes()
print("D8 stored-output comparison: PASS")
print(proc.stdout, end="")

print("\n== Patched citation-scan negative controls ==")
sandbox = WORK / "patched-build"
(sandbox / "results/zero-citation").mkdir(parents=True)
for name in ["build_single_paper.py", *manifest["sources"], *(["integration-supplements.md"] if supplement.exists() else [])]:
    shutil.copy2(ZC / name, sandbox / "results/zero-citation" / name)
gen = sandbox / "results/zero-citation/build_single_paper.py"
s = gen.read_text()
old = 'r"https?://", r"\\\\cite\\b", r"\\\\bibliography\\b", r"\\barxiv\\b", r"\\bdoi\\b",'
new = 'r"https?://", r"\\\\[A-Za-z]*cite[A-Za-z]*\\b", r"\\\\bib(?:item|liography)\\b",\n    r"\\\\begin\\{thebibliography\\}", r"\\barxiv\\b", r"\\bdoi\\b", r"\\bet al\\.",'
if s.count(old) == 1:
    gen.write_text(s.replace(old, new))
else:
    # Current frozen generator already contains the hardened expression.
    assert new in s, "unrecognized generator citation-scanner shape"
proc = run([sys.executable, str(gen)], cwd=WORK)
print("patched generator on accepted sources exit:", proc.returncode)
assert proc.returncode == 0, proc.stdout + proc.stderr
assert (sandbox / "results/zero-citation/single-paper.md").read_bytes() == paper.read_bytes()
print("patched generator leaves accepted manuscript byte-identical: PASS")
negative = WORK / "patched-build-negative"
shutil.copytree(sandbox, negative)
with (negative / "results/zero-citation/D2-operators-tangent-paper_part.md").open("a") as f:
    f.write("\nInjected negative control: \\citep{negative-control}.\n")
proc = run([sys.executable, str(negative / "results/zero-citation/build_single_paper.py")], cwd=WORK)
print("patched generator with injected \\citep exit:", proc.returncode)
assert proc.returncode != 0
assert "AssertionError" in proc.stderr
print("patched generator rejects injected \\citep: PASS")

old_gen = r"\\cite\b"
old_d8 = r"\\\\cite"
new_rx = r"\\[A-Za-z]*cite[A-Za-z]*\b"
for bad in [r"\cite{x}", r"\citep{x}", r"\citet{x}", r"\parencite{x}", r"\citeauthor{x}"]:
    print(repr(bad), "old_generator=", bool(re.search(old_gen, bad, re.I)), "old_D8=", bool(re.search(old_d8, bad, re.I)), "patched=", bool(re.search(new_rx, bad, re.I)))
    assert re.search(new_rx, bad, re.I)
end_hashes = {str(p): sha(p) for p in tracked}
assert end_hashes == start_hashes, ("inputs changed during referee run", start_hashes, end_hashes)
print("input files remained unchanged during this referee run: PASS")
print("ALL REFEREE CHECKS COMPLETED")
