# Repairing the clock-exponent gate

The defect (audit flag G22 family): Appendix M fits **two** log–log slopes to **one** eigenvalue.
`lam = abs(w[0])` and `ds = sqrt(abs(w[0]))` are computed from the same number, so the second slope is
exactly half the first — $1.9868/2 = 0.99340$ against a printed $0.9934$, $1.0308/2=0.51540$ against
$0.5154$, differences exactly zero — and `'2, 1'` / `'1, 1/2'` are literals in a print statement with no
comparison anywhere in the routine. The gate has one degree of freedom and cannot fail.

## The repair, and what it measures

Replace the second column with **the integrated arc length from a point at distance $d$ to the null set**,

$$L(d)=\int_{t_\ast-d}^{t_\ast}\sqrt{\lambda_{\min}\bigl(g(k_0+tu)\bigr)}\;dt,$$

where $t_\ast$ is the root of $\det g$ along the path and $\lambda_{\min}$ is the smaller eigenvalue of the
full $2\times2$ metric — **not** the $uu$ component. If the soft eigenvalue vanishes as $|t|^n$, then
$L\sim d^{1+n/2}$, so the predicted exponent of $L$ is $1+n/2$ — which is precisely the relation Result 16
states ("the integrated distance to the null set carrying $1+n/2$") and which no gate had ever measured.

## Measurement (this audit, `independent_exponent.py`)

| case | null point | soft-eigenvalue exponent | integrated-distance exponent | predicted $1+n/2$ | agreement |
|---|---|---|---|---|---|
| Hermitian (touching) | $t_\ast=+1.243606582$ | **1.9868** | **1.9956** | 1.9934 | $0.0022$ |
| non-Hermitian (crossing) | $t_\ast=-0.109345006$ | **1.0308** | **1.5093** | 1.5154 | $0.0061$ |

The soft-eigenvalue exponents reproduce the corpus's printed $1.9868$ and $1.0308$ **exactly**, so the model
and the script are right. The new column is a different functional, and it lands on the value predicted from
the independently measured order.

**What this restores.** A check that can fail. The integrated quantity is not the square root of the
pointwise one; it is an integral of it, and its exponent is fixed by $n$ through a relation that would break
if the integration, the root-finding, or the model were wrong. A tolerance can now be stated (say $1\%$),
and the gate becomes a test rather than a tautology.

**What it does not restore.** Independence of $n$. Both columns still derive from the order of the zero of
$\lambda_{\min}$, so this is a consistency check of the *line element* given the eigenvalue order — not a
second, independent determination of that order. A genuinely independent determination would have to measure
$n$ from something other than the metric's degeneracy: the order of the zero of the spectral gap computed
from the generator's own eigenvalues, or the growth rate of the eigenvector condition number. That is the
next step and it is a real research question, not an edit.

## An unplanned finding: the kernel is not along the path

In the first version of this script I integrated $\sqrt{|g_{tt}|}$ with $g_{tt}=u^{\mathsf T}g\,u$ — the metric
component *along the approach direction*. Its exponent is $\approx0$ in both cases ($-0.0153$ and $+0.0111$):
**$g_{tt}$ does not vanish at the null point.** The metric's kernel at the wall is not aligned with the path
used to approach it. Whatever the null direction is, it is not $u$; the along-path length to the wall is
finite while the metric distance vanishes.

That is exactly the configuration D3's open problem 5 describes: *"On the geometric wall the kernel of $g$ is
tangent while the projector continues to move along it — a configuration forbidden under self-adjointness,
where $g(t,t)=\|\partial_t\Pi\|^2$ forces a zero-length direction to freeze the projector."* So the corpus's
Carrollian-kernel question is not hypothetical: it occurs in the very model the clock gate uses, and the
gate's own path crosses the kernel rather than following it.

**Recommended addition to the gate:** report $g_{tt}$'s exponent alongside $\lambda_{\min}$'s. Three numbers
instead of two, and the third is the one that shows whether the path is aligned with the kernel.

---

## Re-run record (this pass) — the script had drifted, and it now gates

**The committed `independent_exponent.py` did not reproduce the table above.** It had been left as the *earlier*
variant, which measures the along-path component $g_{tt}=u^{\mathsf T}g\,u$ rather than $\lambda_{\min}$ of the full
metric, so running it printed soft-eigenvalue exponents of $-0.0153$ and $+0.0111$ and arc-length exponents of
$0.9962$ and $1.0027$ — i.e. it reproduced the *diagnostic* column and not the repair. The old file is kept as
`independent_exponent-gtt-variant.py.bak`.

**Corrected, re-run, and now self-checking.** `independent_exponent.py` measures $\lambda_{\min}$ for the gate and
keeps $g_{tt}$ as a third, diagnostic column; it states the tolerance **1%**, prints the deviation, and exits
non-zero on failure. Reproduced output (`independent_exponent.out`, exit 0):

| case | null set | $n$ | $L(d)$ exponent | predicted $1+n/2$ | deviation | verdict |
|---|---|---|---:|---:|---:|---|
| Hermitian (touching) | $t^\ast=+1.243606582$ | 1.9868 | 1.9956 | 1.9934 | 0.110% | **PASS** |
| non-Hermitian (crossing) | $t^\ast=-0.109345006$ | 1.0308 | 1.5093 | 1.5154 | 0.401% | **PASS** |

and the corpus's own second column reproduces exactly as the halving: $0.9934$ and $0.5154$.

**The honest limit is unchanged and is now printed by the script**: $n$ is still read off the same metric's
degeneracy, so this gates the line element *given* the eigenvalue order. A genuinely independent determination of
$n$ — from the order of the zero of the spectral gap, or the growth of the eigenvector condition number — is not
done here.

---

## Where the repair stood in the corpus all along (added after reading v20 pp. 10–19)

The corpus **named the missing quantity**. v20, p. 19 (`gravity_v20.txt`), states:

> *"The quantity tracked below is the line element itself, $ds/d\lambda$ — the rate at which distinguishability
> accumulates along a direction, which is what a lapse is — and **not the integrated distance to the null set, which
> carries an exponent one higher**."*

So the distinction this folder is built on was written down in August: the line element carries $n/2$, the integrated
distance carries $1+n/2$. What Appendix M then did was compute the line element and its own square root, and never
compute the integrated distance the text had just described. **The repair is therefore a completion of a stated
programme, not a change of claim** — the second quantity was specified and simply not measured. That is a stronger
and more honest framing than "we replaced a circular gate", and it is the one the thesis should use.

The same page also shows where the $0.148$ claim comes from: $ds/d\lambda\propto|\kappa-\kappa^\ast|^{0.4841}$ with
"$ds/\sqrt{|\kappa-\kappa^\ast|}$ flat at 0.148 over three decades", where the printed ratio actually runs
0.12901 → 0.14834 monotonically.
