.ultramath/smxxaustm/m8/edits.md
# Exact edit list — Direction G

## 1. REQUIRED rigour/reproducibility fix — generator citation scan

**File:** `results/zero-citation/build_single_paper.py`  
**Location in audited generator `c6423a41…`:** line 200, under `# Refuse citation-shaped or editorial residue in the assembled paper.`

Replace exactly:

```python
    r"https?://", r"\\cite\b", r"\\bibliography\b", r"\barxiv\b", r"\bdoi\b",
```

with:

```python
    r"https?://", r"\\[A-Za-z]*cite[A-Za-z]*\b", r"\\bib(?:item|liography)\b",
    r"\\begin\{thebibliography\}", r"\barxiv\b", r"\bdoi\b", r"\bet al\.",
```

Keep the existing numeric-bracket rule unchanged. Do **not** broaden it to comma-separated numbers: the independent scan found `[0,1]` at manuscript line 104, a mathematical interval, so such a broadening would create a false positive.

**Demonstration:** unpatched final generator exit 0 and emitted injected `\citep`; patched clean build was byte-identical and patched injected build exit 1 (`fix_validation.out`).

## 2. REQUIRED rigour/reproducibility fix — D8 citation scan

**File:** `results/zero-citation/D8-neutrino-cut-checks.py`  
**Location in audited checker `a9e14417…`:** line 89.

Replace exactly:

```python
assert not re.search(r'\\cite|\\bibliography|\[[0-9]+\]|https?://|et al\.',text,re.I)
```

with:

```python
assert not re.search(r'\\[A-Za-z]*cite[A-Za-z]*\b|\\bib(?:item|liography)\b|\\begin\{thebibliography\}|\[[0-9]+\]|https?://|et al\.',text,re.I)
```

This changes two literal-backslash matching to one, covers citation-command variants, and adds bibliography environments/items. The patched D8 script exited 0 and its stdout compared byte-for-byte with `D8-neutrino-cut-checks.out`.

## 3. REQUIRED release protocol — no manuscript text edit

Freeze the integrated inputs, apply edits 1–2, rebuild, rerun S8 and D8, and record the resulting paper hash. The audited final snapshot hash is `4029096ac121894ddc6c376537d1e0c22ba1ed5e5a7232ff161b9820103b6874`. Earlier successful runs on the 199,490-byte version do not certify a later version. This protocol requirement results only from the externally changing inputs observed during the audit.

## FATAL edits

None. No paper-body edit is required by Direction G. After edits 1–3, the integrated draft is acceptable from the reproducibility/zero-citation-checker standpoint, subject to the independent mathematical audits.
