.ultramath/smxxaustm/m2/REPORT.md

# Direction B — independent sign and coefficient audit

## Verdict

**Accept after the single REQUIRED local edit in `edits.md`, subject to the other audit directions.** I found no FATAL error and no error in the Riesz, moving-wall, source-response, proxy, or contour-series formulas. The one remaining defect is the domain phrase introducing (R.15): its displayed parametrization is on $\Gamma$, not “on and inside $\Gamma$”. The edit leaves (R.13)–(R.16) unchanged.

**Correction to the initial submission:** the proposed outside-pole series edit is withdrawn. The manuscript's negative series is correct because $\zeta-b=re^{i\theta}-s$, not $s+re^{i\theta}$. No coefficient edit should be applied.

No manuscript, generator, accepted source, or sibling-member file was modified. No external source or Lean was used.

## Defect demonstrated

### B1 — REQUIRED rigour fix: domain overstatement at (R.15)

At `single-paper.md:1094` (D3 source line 484), “On and inside $\Gamma$” introduces a formula expressed solely in the fixed contour parametrization $\zeta=2+re^{i\theta}$, $r=1/2$. As written, that formula is on $\Gamma$, not at an arbitrary interior point. For example, at the interior point $\zeta=2$ the left side is $\log2$, while the displayed right side still contains a generally nonzero $\theta$-dependent series.

Replace the phrase by “On $\Gamma$”. This is sufficient for every subsequent use in Lemma R.19. Alternatively, an interior formula must replace $(r/2)e^{i\theta}$ by $(\zeta-2)/2$.

## Independent checks with no further defect

- **Riesz/resolvent (Definitions 1.1–1.6):** checked the resolvent identity and the two residue signs in Theorem 1.5; the exterior/interior $B_z$ identities $(zI-H)B_z=P$ and $P-I$; the resulting spectra and $N_\Gamma=\operatorname{Tr}P=\operatorname{rank}P$; and $\partial_iR=R(\partial_iH)R$ in Theorem 1.6.
- **Reciprocity (R.3–R.9):** checked the left-eigenvector pairings, transition algebra, partial-fraction sign $1/\Delta$, and $D_a=u_a(E+F)$. From $(E+F)^2=P_m+P_n$, indeed $\mathcal Q_{ab}=u_au_b$ and $g_{ab}=\operatorname{Re}(u_au_b)$. Direct expansion gives $\det g=-(x_1y_2-y_1x_2)^2=-[\operatorname{Im}(\bar u_1u_2)]^2$. Counterexample R.9 has $u=(1,i)$ and $g=\operatorname{diag}(1,-1)$ as stated.
- **Proxy (R.10–R.12):** independently expanded $\det\widehat Q=ac-b^2-\Omega^2/4$ and checked the Hermitian PSD criterion $a,c\ge0$, $4\det g\ge\Omega^2$, including the $a=0$ case. The strict-nesting examples and the one-partner consequence $\det g=-\eta^2$ are correct.
- **Moving wall (R.13–R.21):** checked $P_z=A/a^2$, $P_w=B/a^2$, $A^2=B^2=0$, $\operatorname{Tr}(AB)=a^2$; the full trace form (R.10), wall signature and transversality; the resolvent (R.12), contour count and trace-log (R.16); and the finite-step excess, exact sample $25000/7980973$, curvature, and proxy determinant in (R.17)–(R.18). For Lemma R.19, direct use of $\zeta-b=re^{i\theta}-s$ confirms the manuscript's printed series $-(ir/s)\sum(r/s)^ne^{i(n+1)\theta}d\theta$; at $b=5,r=1/2,\theta=0$ both sides are $-i/5$. All symbolic assertions passed.
- **Source response (R.22–R.36):** checked the uniform Neumann expansion, $\oint z^{-1}R_z\,dz/(2\pi i)=P_CK^{-1}$, and the integration-by-parts sign yielding $dZ_C[B]=\operatorname{Tr}(P_CK^{-1}B)$ and $q_C(b)=b^\dagger P_CK^{-1}b$. Checked the full-selection determinant derivative, Hermitian polarization signs, oblique-selection argument, negative-response example, and characteristic polynomial/root derivative. Independently differentiated the selected second response and obtained $(\sqrt5-1)/50>0$, versus $-1/25$ for full selection. The conditional static-energy force sign is also correct.

## Reproduction

Run from this member directory:

```bash
python3 audit_b.py
```

Final run: `python3 audit_b.py | tee audit_b.out` exited **0**. The output ends with `ALL ASSERTIONS PASSED` and records the moving-wall/source-response checks and the direct verification of the manuscript's R.19 outside-pole series at $\zeta-b$. Files: `audit_b.py` and `audit_b.out` in `.ultramath/smxxaustm/m2/`.
