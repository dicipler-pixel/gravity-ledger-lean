#!/usr/bin/env python3
"""Direction-F citation/named-result scan; read-only on the manuscript."""
from pathlib import Path
import re, sys, hashlib
paper = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('/workspace/nucleus/work/projects/p-c1e505a297654d9388d6156053fc0ec1/repo/results/zero-citation/single-paper.md')
text = paper.read_text(encoding='utf-8')
lines = text.splitlines()
citation_patterns = {
    'latex_cite': r'\\cite[a-zA-Z]*\b', 'latex_bibliography': r'\\bibliography\b|\\bibitem\b',
    'url': r'https?://', 'doi': r'\bdoi\s*:', 'arxiv': r'\barxiv\b',
    'numeric_bracket_citation': r'(?<!\!)\[\s*\d+(?:\s*[-,;]\s*\d+)*\s*\]',
    'footnote_definition': r'^\[\^[^]]+\]:', 'markdown_link': r'\[[^]]+\]\([^)]*\)',
    'et_al': r'\bet\s+al\.?', 'bibliography_heading': r'^#{1,6}\s+(?:references|bibliography)\s*$',
    'author_year_citation': r'\([A-Z][A-Za-z-]+(?:\s+(?:and|&)\s+[A-Z][A-Za-z-]+)?,?\s+(?:19|20)\d\d[a-z]?\)',
}
named_result_patterns = {
    'Fubini': r'\bFubini\b', 'Stokes': r'\bStokes(?:\'s|s\')?\s+theorem\b',
    'Noether': r'\bNoether(?:\'s|s\')?\s+theorem\b',
    'dominated_convergence': r'\bdominated convergence theorem\b',
    'monotone_convergence': r'\bmonotone convergence theorem\b',
    'spectral_theorem': r'\bspectral theorem\b',
    'inverse_function_theorem': r'\binverse function theorem\b',
    'implicit_function_theorem': r'\bimplicit function theorem\b',
}
def hits(patterns):
    ans=[]
    for label, pattern in patterns.items():
        rx=re.compile(pattern,re.I|re.M)
        for n,line in enumerate(lines,1):
            scan = re.sub(r'\$[^$]*\$', '', line)  # numeric citations are text, not math intervals
            if rx.search(scan): ans.append((label,n,line))
    return ans
ch=hits(citation_patterns); nh=hits(named_result_patterns)
print(f'PAPER {paper}')
print(f'LINES {len(lines)} BYTES {paper.stat().st_size}')
print(f'SHA256 {hashlib.sha256(paper.read_bytes()).hexdigest()}')
print(f'EXPLICIT_CITATION_HITS {len(ch)}')
for label,n,line in ch: print(f'{label} {n}: {line}')
print(f'UNREDUCED_NAMED_RESULT_HITS {len(nh)}')
for label,n,line in nh: print(f'{label} {n}: {line}')
print('NOTE Riesz, Jordan, Gauss-Bonnet, Einstein-Hilbert, Ricci, Riemann, Newton, Planck and Boltzmann were reviewed manually as terminology or internally developed/stipulated material, not counted mechanically as citations.')
