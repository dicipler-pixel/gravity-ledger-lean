#!/usr/bin/env python3
"""Read-only notation/reference audit for the integrated zero-citation paper."""
from pathlib import Path
import collections, re
ROOT = Path('/workspace/nucleus/work/projects/p-c1e505a297654d9388d6156053fc0ec1/repo')
p = ROOT / 'results/zero-citation/single-paper.md'
lines = p.read_text().splitlines()
kinds = r'(?:Definition|Lemma|Theorem|Corollary|Proposition|Example|Counterexample|Remark|Premise|Standing hypotheses)'
decls = []
tags = collections.defaultdict(list)
for i, line in enumerate(lines, 1):
    m = re.match(r'\*\*(' + kinds + r') ([A-Za-z0-9.]+)', line)
    if m:
        decls.append((m.group(1), m.group(2), i))
    for tag in re.findall(r'\\tag\{([^}]+)\}', line):
        tags[tag].append(i)
known = {n for _, n, _ in decls} | set(tags)
missing = []
for i, line in enumerate(lines, 1):
    for kind, number in re.findall(r'\b(' + kinds + r')\s+((?:R|G0|G1)\.\d+)', line):
        if number not in known:
            missing.append((i, kind, number))
duplicates = collections.defaultdict(list)
for kind, number, i in decls:
    duplicates[(kind, number)].append(i)
residue = re.compile(r'Edition 8|https?://|\\cite\b|\\bibliography\b|\barxiv\b|\bdoi\b|\bTODO\b|\bFIXME\b|\bsorry\b|^\.ultramath/', re.I | re.M)
stale = re.compile(r'Section 9|Section 10|Part II|S\^\{\\mathrm\{off\}\}|g\^\{\\mathrm\{off\}\}|S_\{\\mathrm\{cov\}\}|B_\{\\mathrm\{cut\}\}|\\gamma\(t\)|after the indicated sections')
dup_tag_text = ', '.join(f'{k}:{v}' for k, v in tags.items() if len(v) > 1)
out = [
    f'file={p}', f'bytes={p.stat().st_size} lines={len(lines)}',
    f'declarations={len(decls)} tags={sum(map(len, tags.values()))} unique_tags={len(tags)}',
    f'duplicate_tags={dup_tag_text}',
    f'missing_prefixed_named_targets={missing}',
    'duplicate_declarations=' + repr({k:v for k,v in duplicates.items() if len(v)>1}),
    f'citation_or_source_residue={[(i,l) for i,l in enumerate(lines,1) if residue.search(l)]}',
    'targeted_stale_notation_and_references:',
]
out += [f'{i}: {l}' for i,l in enumerate(lines,1) if stale.search(l)]
Path('audit_E.out').write_text('\n'.join(out) + '\n')
print('\n'.join(out))
