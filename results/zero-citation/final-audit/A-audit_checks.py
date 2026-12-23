#!/usr/bin/env python3
"""Exact check for the differentiability gap in single-paper.md lines 2567--2580."""
import sympy as sp

# For |y|<4, put delta=sqrt(|y|)/4. This is a continuous path of
# full-rank density matrices with rho(0)=diag(1/2,1/2).
delta = sp.symbols("delta", positive=True)
p = sp.Rational(1, 2) + delta
q = sp.Rational(1, 2) - delta
f = p*sp.log(2*p) + q*sp.log(2*q)
print("f(delta) =", f)
print("Taylor expansion:", sp.series(f, delta, 0, 4))
print("delta^2 = |y|/16, hence f(y) = |y|/8 + O(y^2).")
print("Therefore (f(y)-f(0))/y tends to +1/8 from the right and -1/8 from the left.")
assert sp.simplify(sp.limit(f/delta**2, delta, 0, dir="+")) == 2
print("PASS: the standing 'full-rank density-matrix path' wording alone does not imply f is differentiable.")
