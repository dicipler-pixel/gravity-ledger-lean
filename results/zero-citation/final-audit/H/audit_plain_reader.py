#!/usr/bin/env python3
"""Reproduce the plain-reader structural and unsupported-numerics scan."""
from pathlib import Path
import collections
import hashlib
import re
import sys

ROOT = Path("/workspace/nucleus/work/projects/p-c1e505a297654d9388d6156053fc0ec1/repo")
path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "results/zero-citation/single-paper.md"
data = path.read_bytes()
text = data.decode()
lines = text.splitlines()
print(f"path={path}")
print(f"bytes={len(data)} lines={len(lines)} sha256={hashlib.sha256(data).hexdigest()}")
paragraphs = []
buf = []
start = 1
for number, line in enumerate(lines + [""], 1):
    if line.strip():
        if not buf:
            start = number
        buf.append(line)
    elif buf:
        value = re.sub(r"\s+", " ", "\n".join(buf).strip())
        if len(value) >= 100 and not value.startswith(("$$", "```")):
            paragraphs.append((start, value))
        buf = []
seen = collections.defaultdict(list)
for number, value in paragraphs:
    seen[value].append(number)
duplicates = [(where, value) for value, where in seen.items() if len(where) > 1]
print(f"exact_duplicate_prose_paragraphs={len(duplicates)}")
for where, value in duplicates:
    print(f"  lines={where}: {value[:240]}")
drive_disclaimer = re.compile(r"(?i)\b(?:operational-drive|driven|driving|drive)\b")
drive_content = re.compile(r"(?i)two[- ]band|conjugate arm|phase match|laboratory realization")
for name, pattern in [("drive_mentions", drive_disclaimer), ("drive_content_markers", drive_content)]:
    hits = [(n, line) for n, line in enumerate(lines, 1) if pattern.search(line)]
    print(f"{name}={len(hits)}")
    for n, line in hits:
        print(f"  {n}: {line}")
residual = []
for n, original in enumerate(lines, 1):
    if original.startswith("#"):
        continue
    line = re.sub(r"\\tag\{[A-Z]*\d+(?:\.\d+)*\}", "", original)
    line = re.sub(r"\b(?:Lemma|Theorem|Definition|Proposition|Corollary|Example|Remark|Counterexample)s?\s+[A-Z]*\d+(?:\.\d+)+", "", line)
    line = re.sub(r"\([A-Z]*\d+\.\d+(?:\.\d+)?\)", "", line)
    if re.search(r"(?<![\w.])\d+\.\d+(?![\w.])", line):
        residual.append((n, original))
print(f"remaining_decimal_lines={len(residual)}")
for n, line in residual:
    print(f"  {n}: {line}")
print("decimal_candidates_require_manual_review=True")
patterns = {
    "scientific_or_percent_data": re.compile(r"(?i)\d\s*(?:%|percent)|\d+(?:\.\d+)?[eE][+-]?\d+|\b(?:about|roughly|approximately|circa)\s+\d"),
    "computational_vocabulary": re.compile(r"(?i)\b(?:numerically|simulation|simulated|random|fitted|fitting|wall scans?|instrument floors?|trajectory maxima|root solving|eigensystems?)\b"),
}
for name, pattern in patterns.items():
    hits = [(n, line) for n, line in enumerate(lines, 1) if pattern.search(line)]
    print(f"{name}={len(hits)}")
    for n, line in hits:
        print(f"  {n}: {line}")
print("targeted_front_matter_locations:")
tokens = [
    "### Lemma 0.1", "### Lemma 0.2", "### Lemma 0.3",
    "### Theorem 0.4", "### A. Proved here",
    "**Lemma 4.1 (orthogonal-projector cap)",
    "**Lemma 4.2 (local trace constancy", "**Theorem 4.5 (count and raw trace-log",
    "**Lemma R.27 (finite Hermitian spectral resolution)",
    "Using the finite Hermitian spectral resolution",
]
for token in tokens:
    hits = [(n, line) for n, line in enumerate(lines, 1) if token in line]
    print(f"  {token}: {hits}")
print("front_label_reference_counts:")
for label in ("Lemma 0.1", "Lemma 0.2", "Lemma 0.3", "Theorem 0.4"):
    hits = [(n, line) for n, line in enumerate(lines, 1) if label in line]
    print(f"  {label}: {len(hits)} at {[n for n, _ in hits]}")
