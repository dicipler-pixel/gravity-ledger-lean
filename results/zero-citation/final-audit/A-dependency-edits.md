.ultramath/smxxaustm/m1/edits.md
# Exact edits — Direction A

Target file for all edits: `results/zero-citation/single-paper.md` (and the corresponding accepted source/integration input on regeneration, rather than editing only a generated artifact).

## 1. REQUIRED rigour fix — Theorem 5 proof, lines 2572--2580

**Reason:** differentiability is conditional in Theorem 4 and is not repeated in Theorem 5. The explicit nonsmooth example in `REPORT.md` demonstrates the uncovered case. Replace the entire existing proof with:

> *Proof.* Definition 4 gives
> $$
> \Delta Z(0)=0,\qquad(\Delta Z)'(0)=\frac1{20},\qquad
> \Delta Z(y)=\frac y{20}+O(y^2).
> $$
> Suppose (20) holds on a two-sided neighborhood of $0$. If $c=0$, choose a nonzero $y$ in that neighborhood with $|y|<20$; then $\Delta Z(y)\ne0$ while $cf(y)=0$, a contradiction. If $c\ne0$, the identity gives $f=\Delta Z/c$, so $f$ is differentiable at $0$. Theorem 4 therefore gives $f'(0)=0$. Differentiating (20) at $0$ now yields
> $$
> \frac1{20}=c f'(0)=0,
> $$
> a contradiction. Thus no such real $c$ and neighborhood exist. $\square$

This proves the existing statement without adding a smoothness hypothesis.

## 2. OPTIONAL simplification — Lemma 4.2, line 502

**Reason:** the current proof invokes the range--kernel argument through Theorem 1.5, whose displayed statement concerns a Riesz projector, although Part 0 has already proved the general idempotent rank/trace fact directly. Replace

> The range-kernel decomposition in Theorem 1.5 applies to every idempotent and shows $\operatorname{Tr}P(t)=\operatorname{rank}P(t)\in\mathbb Z$.

with

> Lemma 0.1, proved directly from the range--kernel decomposition of an arbitrary idempotent, gives $\operatorname{Tr}P(t)=\operatorname{rank}P(t)\in\mathbb Z$.

This is only a cleaner backward reference; the existing argument is mathematically valid.

## 3. OPTIONAL simplification — Lemma R.27, after line 1358

**Reason:** make the reality assertion in the lemma explicit at its first use. Immediately after “Put $\mu=u^\dagger Ku$.” insert:

> Hermiticity gives $\overline\mu=(u^\dagger Ku)^\dagger=u^\dagger K^\dagger u=u^\dagger Ku=\mu$, so $\mu$ is real. The same argument applies at every induction step.

The existing proof already implies this; the insertion only makes the derivation explicit.

## Acceptance after edits

Edit 1 closes the only demonstrated rigour gap found in Direction A. After it is applied, **the integrated draft is acceptable from the forward/backward dependency perspective**. Edits 2--3 may be applied independently for clarity and do not change any result.
