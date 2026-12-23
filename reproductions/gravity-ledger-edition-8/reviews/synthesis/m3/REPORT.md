# Direction A — source identity, build architecture, inventory, and audit provenance

## Verdict

**All frozen source identities match, and both generator scripts reproduce all three frozen Markdown outputs byte-for-byte. No central file was changed.** I found one minor documentation cross-reference defect and three reproducibility/audit-coverage limits:

1. `reproductions/gravity-ledger-edition-8/README.md:16` points final identities to superseded REPORT §9 instead of §10.
2. The nine-member E8 source ZIP is not generator-self-contained: it omits the Edition 7 export required by its bundled builder.
3. No executable zero-citation PDF recipe or primary-record E8 HTML/PDF recipe was found. Markdown determinism must not be restated as deterministic PDF/HTML reproduction.
4. Most zero-citation A–H reports targeted superseded drafts. Exact repair provenance is recoverable from the retained 206,268-byte snapshot, but the original 199,490-byte draft is absent; Direction D expressly left G0/G1 byte identity unresolved, and the expanded-only Part 0 did not receive a final A–H end-to-end review.

These are source/package/evidence findings, **not a new mathematical refutation**. This direction did not rerun scientific numerical suites, compile Lean, or visually inspect rendered pages.

## 1. Exact frozen identities

Independent SHA-256, byte, newline, `pdfinfo`, and fresh `pdftotext -layout` checks gave:

| Artifact | Bytes / lines / pages | SHA-256 |
|---|---:|---|
| `single-paper-expanded.md` | 237,359 B; 4,855 lines | `a81a9b01b9cacb93a4508702534ec412bcafb20157f5bbc2be4e792f09c98256` |
| `single-paper-expanded.pdf` | 459,565 B; **103 pp** | `8e83e9bc86ce15fe761169eb3cac1e03e4f702c4da8104b63ae48faae27c5908` |
| `single-paper.md` | 205,414 B; 4,368 lines | `8e9ba54a30bd68cd1b2b425cff876fa5406e6732473e635449819cfad6d172ef` |
| `single-paper.pdf` | 407,583 B; **91 pp** | `fac077a1b017d285e493c7e7610fba37158ec67d62a61a8cd8806549dcf64c50` |
| `build_single_paper.py` | 20,757 B | `99cd2f233099a4da3e08d7bd31cc4a249d386ade5eae346232a720628bf53eb9` |
| current `results/edition8/e8.md` | 167,340 B; 1,316 lines | `b210886eb263150458b21c58a41f167e525b335057f0429a5f98973f33fe229c` |
| current `build_edition8.py` | 80,752 B | `1257f9d83b362373c2f37bf90d3741a4b9c2cc5909f0fca69c7c7688aaf6eaf2` |
| current E8 PDF | 779,347 B; **43 pp** | `7b469062da560fd0312ed2ea047459a1f883faaca0bcbb9fb4c8aebb78133e30` |
| current E8 HTML | 636,940 B | `8c4f38e7b0365fa1778fadc918e0ccc650141f1a10742076bb107cdc5b301e39` |
| current E8 source ZIP | 300,660 B | `a2bd8e22a696e04874db4fc5c3f04c00328307d6bc983d4d431e3c14b2a8a3b9` |
| current E8 PDF text | 181,064 B | `0bd7e779937c772772652cf68aae89834b95f463af5a5738bdfb308c7c0890bf` |

All three current PDFs are unencrypted US Letter. Fresh layout extraction was byte-identical to every stored current text extract:

- expanded: `d4709c6a351783299a8f340f0a25582fa7c8c5acb3ba8584def233bb91a096b7`;
- simplified: `995cf9151d825982a2eab9d3618d48d4df0dd4b02406907a09fa28163d757068`;
- E8: `0bd7e779937c772772652cf68aae89834b95f463af5a5738bdfb308c7c0890bf`.

The frozen E8 review baseline also remains exact: Markdown `b2bae822ce44161c506b7694e3a4a5eb2b755121def30567150c47f93c04d512`, PDF `7b645895df9ca1fba3d1f620dc29c2807fca8ad62f5cb893edf7a3831cce2fbf` (36 pp). Both manifests match their output hash/bytes/lines, all eight D-fragment hashes, and the integration-supplement hash.

## 2. Inventory and exact copies

Central inventory (immediate files unless marked recursive):

| Tree | Files | Bytes | Contents by extension |
|---|---:|---:|---|
| `results/zero-citation/` | 127 | 2,920,618 | 83 MD, 16 PY, 15 OUT, 8 TXT, 2 JSON, 2 PDF, 1 SH |
| `results/zero-citation/final-audit/` (recursive) | 63 | 320,960 | 25 OUT, 17 MD, 8 PY, 7 LOG, 6 TXT |
| `results/edition8/` | 22 | 2,568,069 | 9 MD, 3 PY, 3 TXT, 2 HTML, 2 PNG, 1 PDF, 1 OUT, 1 ZIP |
| unified E8 `source/` | 3 | 837,100 | frozen baseline MD/PDF and `SOURCE.md` |

The exact-copy census covered the central tree including `.scratch`, excluding `.git`, `.lake`, `.nucleus`, and current `.ultramath` work directories. Every zero-citation frozen manuscript/PDF, generator, D1–D8 source, and supplement occurred only at its canonical central path. Current E8 Markdown occurred at the canonical path plus four scratch copies; current E8 HTML had two scratch copies, PDF one, and PDF text two. Full paths and hashes are in `source-inventory.tsv`.

The E8 ZIP has exactly the nine documented members. CRC validation passed and every decompressed member is byte-identical to its current central namesake. This validates package membership, not standalone rebuildability.

## 3. Generator architecture and deterministic reruns

### Zero-citation assembly

`build_single_paper.py:17–22` derives a repository root from its own location and writes only the selected Markdown and JSON manifest. Its source-to-part map is:

| Output | Accepted inputs / integration |
|---|---|
| Part 0 | D1 skeleton, mode-dependent outline/disposition/front-proof extraction |
| Part I | D2 + JORDAN supplement + integrated contour/rank-reference repairs |
| Part II | D3 + SCALE and GAUSSIAN_MEMORY supplements + contour/reality repairs |
| Part III | D4 + PHASE supplement |
| Part IV | D5 + SCHUR supplement + entropy/no-go repairs |
| Part V and Appendix A | D8, split at the Appendix-A marker |
| Part VI / VII | D6 / D7, with part labels and sector notation normalized |
| Appendix B | generator's fixed reproducibility/status text |

The assembly checks unique markers, citation/editorial residue, display delimiters, supplements and Part I–VII headings (`build_single_paper.py:364–379`), then writes Markdown atomically and records source hashes (`:381–395`). It does not invoke Pandoc or write a PDF.

I copied only the generator, D1–D8, and supplements into an m3-owned mock repository. Simplified and expanded builds each ran twice. Both Markdown files **and both manifests** were byte-identical across runs and to the frozen central files. Manifest hashes were `24e3776554416d1250c5dc0a07d71efc4dd7ef9f143870f3f801ae703896e378` (simplified) and `9fad7454fd48f0209792cadc4d22c4259d4aefd8cd020300450e32d65c6ba7bb` (expanded). Injecting `\citep` into the isolated D2 copy produced the intended exit 1/assertion and no output.

### Current E8 assembly

`build_edition8.py:5–7` reads `.scratch/e8/e7_figs.md` by default and applies asserted textual transformations to produce Markdown. The base is 119,799 B / 1,100 lines, SHA-256 `df29576637b29b8c413a759deacd6c2864c04fc7955e63920db042684f0b2dd4`. Two independent runs to m3-owned outputs both reproduced current `e8.md` exactly. This generator also contains no HTML/PDF renderer or output manifest.

Fourteen protected central inputs/outputs were hashed before and after all build tests; every hash was unchanged.

## 4. Expanded/simplified structural identity

The exact Git `--no-index` diff is `expanded-vs-simplified.diff`: **516 insertions, 29 deletions, 5 hunks**. Independent top-level hashes show:

- **Parts II–VII and Appendices A–B are byte-identical** between versions.
- Part I differs only in the Lemma 4.2 proof reference: expanded cites its retained Lemma 0.1; simplified uses the direct range–kernel argument.
- The remaining differences are the title and Part 0. Expanded retains the theorem-by-theorem outline, Lemmas 0.1–0.3, Theorem 0.4 heading, assembly dispositions, and explicitly under-specified `DRIVE:**` premise. Simplified uses forward signposts, removes duplicate front proofs/dispositions, and omits the DRIVE premise.

Thus simplified removes no text from the shared Parts II–VII/appendices. This is an identity result, not a substitute for Direction B's downstream dependency/completeness proof audit.

## 5. Old-audit to current map

The full machine-readable map and evidence hashes are in `audit-map.json` and `audit-evidence-hashes.tsv`.

| Audit | Exact target and current transfer |
|---|---|
| A dependencies | Initial shared 199,490-B draft. Required entropy case split and optional spectral-reality/rank-reference anchors are present in both current versions. |
| B operators/response | Initial shared draft. `On and inside $\Gamma$` is gone; contour-only wording is present in both. |
| C offset/cut | Initial-draft line ranges; no C edit. Relative to the retained H snapshot, Part IV has A's accepted no-go repair and Part V is unchanged. |
| D covariant/screen | Report explicitly targets the 199,490-B draft and warns byte identity unestablished. `D/concurrency.out` records `G0_G1_identical=False`. Current G0 has E's sector-notation repair relative to H; G1 is unchanged. Do not relabel D as a final frozen-text acceptance. |
| E tags/navigation | Initial draft, followed by `audit_E-current.out` on current simplified. All required notation/navigation anchors were independently checked in both current versions. |
| F premises | Requested initial draft; `audit_F.out` names retained snapshot `4029096a…`. Direct rectangle/Riemann-slice proof is present and old Fubini invocation absent in both. |
| G reproducibility | Initial `672f85a5…`, later `4029096a…`, generator `c6423a41…`. Current generator is `99cd2f23…`; this direction freshly rebuilt both variants and reran the citation negative control. |
| H plain reader | Initial/intermediate/final snapshots, with the 206,268-B snapshot retained. Its diff to current simplified is exactly **45 insertions, 58 deletions, 11 hunks**, all in recorded A/B/E/F/H repair classes (`audit-snapshot-to-current.diff`). |
| D1 expanded front | Generation/architecture report, not a hash-stamped final expanded review. D1's current source hash matches both manifests, but expanded-only outline/dispositions/DRIVE require the current swarm's dedicated review. |
| E8 unified review | Baseline `b2bae822…`, intermediate repairs, and final §10 identity `b210886e…` are explicitly distinguished. Full baseline-to-current diff is **202 insertions, 60 deletions, 32 hunks** (`e8-baseline-to-current.diff`). |

The original 199,490-B / 4,273-line `672f85a5…` manuscript was not found centrally. Therefore an exact initial-to-final textual transfer cannot be claimed for reports that only name that draft. `FINAL-STATUS.md`'s “8/8 accepted” is a historical audit disposition, not by itself evidence of an end-to-end review of either final frozen variant.

## 6. Defects, limits, and minimal patches

### A-01 — minor navigation defect

`reproductions/gravity-ledger-edition-8/README.md:16` says final repaired identities are in REPORT §9. `REPORT.md:299` calls §9 superseded; §10 (`:381–390`) contains current identities. Minimal patch: **§9 → §10** on that one line.

### A-02 — E8 ZIP lacks its generator input

The ZIP correctly implements the nine-member inventory in E8 §21 (`e8.md:973`), so this is not a contradiction of that inventory. But a clean extraction's default builder exits 1 with `FileNotFoundError: .scratch/e8/e7_figs.md`. Adding the exact base to the isolated extraction and invoking `python3 build_edition8.py e7_figs.md regenerated.md` regenerated current E8 exactly.

Minimal repair: document the external prerequisite and hash in `DEPOSIT-HANDOVER.md` after line 18, while retaining the nine-member package. Making the ZIP self-contained is a larger change because every nine-entry claim and archive hash would need synchronized updates.

### A-03 — rendering recipes not recoverable from primary records

The zero-citation generator writes no PDF, and no executable `pandoc … single-paper` recipe was found. Empty historical Pandoc logs under `.scratch/zero-citation/` do not recover options. E8 primary records likewise contain no actual Pandoc HTML/PDF command, only the `--mathml` deprecation note. Accordingly, this report verifies frozen PDF identities and text extraction, **not deterministic PDF/HTML regeneration**. Minimal repair: add the scope note in `candidate-patches.md`; recover and test the exact historical commands before claiming more.

### A-04 — audit coverage boundary

The absent initial zero-citation draft, D's explicit concurrency warning, and expanded-only D1 material mean old acceptance summaries cannot replace the present frozen-text mathematical/structural reviews. No manuscript patch is implied; the remedy is accurate evidence scoping and the current A–O audits.

Exact unapplied patches for A-01–A-03 are in `candidate-patches.md`. None rewrites a manuscript or promotes an optional artifact.

## 7. Checks actually run

`checks.out` is the consolidated final log. `bash run_all.sh > checks.out 2>&1` runs:

- `audit_identity.py`: **104/104** identity, manifest, PDF, package, inventory and copy checks;
- `rebuild.py`: **41/41** isolated build, negative-control, package-repair and immutability checks;
- `audit_map.py`: **76/76** exact-diff, part-identity, repair-anchor and audit-evidence checks;
- `audit_packaging.py`: **11/11** navigation, recipe-search and environment checks.

**Aggregate: 232/232 assertions passed.** This includes checks whose purpose is to confirm a limitation or expected failure; it is not a theorem count or blanket correctness claim. Expected failures retained in the log are injected `\citep` (exit 1) and ZIP-alone E8 regeneration (exit 1).

Two harness-development failures are also retained: `audit-map-checks.initial-failure.out` (incorrect diff counter and incorrect expanded Theorem-0.4 expectation) and `audit-map-checks.diff-algorithm-failure.out` (Python/Git blank-line alignment counts). Only the harness was corrected; no input was altered. The final suite uses Git consistently for diff generation/counts.

Environment: Python 3.12.14; Poppler 26.01.0; Pandoc 3.12; TeX Live 2025 XeTeX/pdfTeX. Installed Lean is 4.35.0, distinct from the 4.33.0 pin.

Not run here: zero-citation PDF rendering, E8 HTML/PDF rendering, scientific/author numerical scripts, Lean compilation/axiom checks, rendered-page visual inspection, or web searches. Those omissions are explicit; no numerical, Lean, observational, or visual grade is inferred.

## 8. Purpose-specific recommendation

- **Citation-bearing research/provenance use:** current repaired **E8** is the appropriate basis of the three, because it is the citation-bearing Research Edition 8 with the current repair record. This is not a fresh mathematical endorsement by Direction A.
- **Ordinary zero-citation reading:** prefer **simplified** when its shorter navigation is desired; its substantive Parts II–VII and appendices are byte-identical to expanded.
- **Audit of Part-0 assembly history, duplicate proofs, or the under-specified DRIVE premise:** use **expanded**, but require review of its expanded-only front matter rather than inheriting the simplified H verdict.
- **Reproduction/archival:** use frozen PDFs for fixed-identity reading and the generators for Markdown reproduction. Do not describe either PDF set as deterministically rebuilt, and do not treat the E8 ZIP alone as a complete generator checkout.

## 9. Artifacts and rerun

From `.ultramath/smxz9bl8j/m3/`:

```bash
bash run_all.sh > checks.out 2>&1
```

`GRAVITY_PROJECT_ROOT` may override automatic root detection. Scripts write only this member directory. Key data: `identity.json`, `build-results.json`, `audit-map.json`, `packaging.json`, `source-inventory.tsv`, `audit-evidence-hashes.tsv`, three full `*.diff` files, `fresh-extract/`, and `candidate-patches.md`. Build sandboxes and regenerated Markdown are retained for inspection.
