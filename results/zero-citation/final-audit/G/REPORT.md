.ultramath/smxxaustm/m8/REPORT.md
# Direction G — reproducibility referee

## Verdict

**ACCEPT AFTER THE TWO REQUIRED CHECKER EDITS IN `edits.md`.** I found no FATAL mathematical error and no actual literature citation in the final snapshot within this direction. The defects are false negatives in the citation scanners, not a citation in the manuscript. The edits are scan-only: the patched generator produced a byte-identical clean manuscript, and the patched D8 checker produced byte-identical stdout.

The acceptance target changed externally during this audit; I did not modify any accepted file. The original target was 199,490 bytes/4,273 lines, SHA-256 `672f85a5ce52f7f9ae51a2f46d8cf751faf912cb43ee4494f6c5006e955ee60f`. My final stable two-read snapshot is **206,268 bytes/4,381 lines**, SHA-256 **`4029096ac121894ddc6c376537d1e0c22ba1ed5e5a7232ff161b9820103b6874`**, with generator `c6423a4156f0edebba8120111ed2cc5ea1e8f87a5f77deeac684887854d5dd0c`. The verdict is for that exact snapshot; freeze and rehash before release if it changes again.

## What I ran and observed

1. **S8, original run:** exit **0**. All 14 script hashes and output hashes matched; the runner's 13 stored-output comparisons passed. Log: `S8-run1.log`; status: `status-run1.txt`.
2. **Two independent S8 repeats:** each exit **0**. I additionally compared **all 14** outputs, including `A4-reciprocity-verify.out`, with stored outputs: all byte-identical. Each repeat directory was also byte-identical with `repro-run1`. See `referee_audit.out` and `referee_audit_current.out` (the latter audit script later exits nonzero because it detected the external input change, not because S8 failed).
3. **D8, current checker (`a9e14417…`):** exit **0**, and `cmp` with stored output exit **0**. Output includes maximum cut and link discrepancies `1.421e-14` each and `ALL CHECKS PASSED`. See `D8-run3.out`, `status-d8-current.txt`, and `final-referee-current/D8-current.out`. These floating-point tests corroborate, rather than replace, the exact assertions in the same script.
4. **Initial D8 invocation:** exit **1**, not a mathematical failure. The then-current checker (`582e3e56…`) expected `paper_part.md`. During setup it changed externally to `a9e14417…`, which expects `D8-neutrino-cut-paper_part.md`; with that input the current checker passes as above. Logs `D8-run1.out` and `D8-run2.out` preserve the actual tracebacks.
5. **Deterministic builds:** two isolated copies of the original generator reproduced the original 199,490-byte paper and manifest exactly. Two isolated copies of the final snapshot generator likewise both exited **0** and reproduced the final 206,268-byte paper and manifest byte-for-byte. See `build-run1.log`, `build-run2.log`, `status-build.txt`, and `final_snapshot.out`.
6. **Environment:** Python 3.12.14, NumPy 2.5.3, SymPy 1.14.0, SciPy 1.18.1, mpmath 1.3.0, exactly matching Appendix B.
7. **Manifest:** output byte count, line count and hash, all eight section hashes, and the final `integration_supplements` hash verified. The supplement hash in the final snapshot is `3b8ae4a593f2709f4257a91afb82a4216073fd4c185d0a16e08ffb7d9bbfca41`.

## Zero-citation audit

I read the original 4,273-line manuscript end-to-end and scanned the final snapshot independently for LaTeX citation commands (including `cite`, `citep`, `citet`, `parencite`, `citeauthor`), bibliography commands/environments, URLs and persistent identifiers, author-year forms, `et al.`, reference headings, Markdown links/footnotes and numeric-bracket candidates. All categories had **zero hits**, except one numeric candidate: `[0,1]` at final line 104, which is the mathematical unit interval in the orthogonal-overlap proof, not a citation. Ordinary eponyms are terminology, and the arguments are presented internally. No Edition-8, `.ultramath/` provenance line, or `DRIVE:**` residue was found. No web source was used.

## Demonstrated defects

* **Generator false negative:** on the exact final snapshot, I injected `\citep{negative-control}` into an isolated source copy. The unpatched generator exited **0**, printed `PASS`, and emitted the citation (206,294 bytes/4,383 lines). The patched generator exited **1** on the identical injection and exited **0**, with byte-identical paper, on clean sources. See `fix_validation.out`.
* **D8 false negative:** its raw regex `r'\\cite'` requires two literal backslashes and therefore misses ordinary `\cite{x}`; it also misses the other citation commands above. Exact probes are in `regex-probes-exact.out`. The proposed D8 regex passed all seven citation-form probes, and the patched checker exited **0** with stdout byte-identical to the stored output.

## Artifacts and limits

`referee_audit.py` is the runnable audit/negative-control driver; `final_snapshot.out` and `fix_validation.out` are the decisive final-snapshot logs. Earlier logs are retained to make the external version changes auditable. I did not run Lean and did not independently re-prove every mathematical display; those belong to the other audit directions. No unsupported numerical or observational conclusion is inferred from these checks.
