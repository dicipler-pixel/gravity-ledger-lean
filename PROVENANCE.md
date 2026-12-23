# Provenance

The inherited `Gravity.lean` and `GravityOverlap.lean` are copies of verified sources in the
private `operator-first` repository, apart from the explicitly recorded L-01 correction to
the `Gravity.lean` module docstring. The separately authored closeout supplements listed
below are not represented as upstream byte copies. `Gravity.lean` retains every declaration and proof byte-for-byte;
its original source SHA-256 was `02fce3de1620be2b72d08bc11aeb7a399fa5713708887fea83c126c261837342`, and its corrected source SHA-256 is
`f2dee1c38c20ac01024bf3580409acc5659c2ce871620b51dd905f6ee7911765`.

| File | Source | Verified at |
| :--- | :--- | :--- |
| `Gravity.lean` | PR #8, "Gravity: verified projector algebra and exact moving-wall example" | commit `2ded71b0e7a7` (Actions run 34035655097); unchanged at PR #9 |
| `GravityOverlap.lean` | PR #9, "Finite projector overlap: close the Taylor bridge under C1 assumptions" | commit `63c11a656ea7` (Actions run 34130027417) |
| `FalseControls/*.lean` | the four controls in PR #8's `scripts/verify_gravity.py`, written out as files | same |

The inherited `Gravity.lean`, before the L-01 header correction, is also the file shipped
in the Edition 6 package `Gravity_Ledger_Edition_6_Complete_Paper_and_Proofs_20260924`
(`lean/Gravity.lean`). The
SHA-256 of every checked file is written to `verification/report.json` on each run.

## Closeout supplements (22 December 2026)

| File | Scope | Source SHA-256 |
| :--- | :--- | :--- |
| `GravityRoundTrip.lean` | Statement-level repaired Proposition 4 with explicit `m ≠ n` | `dcde57c61c88bbca664eb4ad290e3ee0965f3179a94e77530eb073b3c44a8cc8` |
| `R37.lean` | Forward kept-population speed limit and Frobenius bridge | `b54b8f97ddc158a6e4167dae33d3ae1daa174d9263e521fa9acc10040444bb2e` |
| `R37Sharp.lean` | Exact two-level saturation witness | `22b7b32b72118363a8c8b849e4b16df74cbc3719d29d34c0e608bd392c638711` |
| `R37Audit.lean` | Twenty axiom inventories for R37 and its sharpness witness | `b6ba1a9f5498296965ce3c6cd3b19519c19a5c090a67ce27938b2c8e5200d941` |

The six `R13*.lean` component modules are retained separately in the review package and are
not a default production target or a completed Theorem 13. Their scope is partial: finite
idempotent rank/trace continuation, resolvent/contour estimates, selected-record continuity,
selected count and first derivative. The candidate's closed-contour Cauchy idempotence, full
`C^r`/analytic inheritance, finite full-trace equivalence and infinite-dimensional selected
trace remain unformalized.
