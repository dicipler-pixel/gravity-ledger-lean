#!/usr/bin/env python3
"""Exact, independent checks for B9. No numerical approximations are used."""
import sympy as sp


def comm(K):
    return K * K.H - K.H * K


a, b, c, d, z = sp.symbols("a b c d z")
lam, t = sp.symbols("lambda t", real=True)
K = sp.Matrix([[a, b], [c, d]])
C = comm(K)
shift_residual = sp.expand(comm(K + z * sp.eye(2)) - C)
assert shift_residual == sp.zeros(2), shift_residual
print("scalar-shift residual:")
sp.pprint(shift_residual)

Kl = sp.Matrix([[lam, 1], [0, 0]])
Cl = comm(Kl)
expected_Cl = sp.Matrix([[1, -lam], [-lam, -1]])
assert sp.expand(Cl - expected_Cl) == sp.zeros(2)
norm_expression = sp.expand(sum(abs(x) ** 2 for x in Cl) / 2)
# lambda is a real insertion in the counterexample, so compare directly with the real formula.
Cl_real = Cl.subs(lam, sp.Symbol("x", real=True))
x = sp.Symbol("x", real=True)
norm_real = sp.expand(sum(v * v for v in Cl_real) / 2)
assert norm_real == 1 + x**2
print("non-scalar insertion commutator C(K_lambda):")
sp.pprint(expected_Cl)
print("half squared Frobenius norm for real lambda: 1 + lambda**2")

I = sp.I
A = sp.Matrix([[1, I], [-1, -I]])
Sigma = sp.re(A.H * A).applyfunc(sp.simplify)
T = sp.re(A.T * A).applyfunc(sp.simplify)
assert Sigma == 2 * sp.eye(2)
assert T == sp.diag(2, -2)
assert sp.Matrix([0, 1]).T * T * sp.Matrix([0, 1]) == sp.Matrix([[-2]])
print("paired complex gradients, conjugated Sigma:")
sp.pprint(Sigma)
print("paired complex gradients, unconjugated T:")
sp.pprint(T)
print("T eigenvalues:", sorted(T.eigenvals()))

At = sp.Matrix([[t, t**2], [0, t**2]])
Gt = At.T * At
expected_Gt = sp.Matrix([[t**2, t**3], [t**3, 2 * t**4]])
assert Gt == expected_Gt
assert sp.factor(Gt.det()) == t**6
# Sylvester's conditions for t nonzero show positive semidefiniteness; t=0 is a direct limit.
print("two-sided smooth Gram matrix:")
sp.pprint(Gt)
print("det Sigma(t) =", sp.factor(Gt.det()))
print("orders: Sigma_11 = 2, Sigma_12 = 3, Sigma_22 = 4")

H = sp.diag(2, 3)
Haug = sp.diag(2, 3, 1, 1)
count_H, count_Haug = H.rows, Haug.rows
Z_H = sum(sp.log(v) for v in H.diagonal())
Z_Haug = sum(sp.log(v) for v in Haug.diagonal())
assert count_Haug - count_H == 2
assert sp.simplify(Z_Haug - Z_H) == 0
s = sp.Integer(5)
assert sp.simplify(sum(sp.log(v) for v in (s * H).diagonal()) - Z_H - 2 * sp.log(5)) == 0
print("unit-mode augmentation: count", count_H, "->", count_Haug, "; Z change = 0")
print("scaling H by 5: count unchanged; Z change = 2*log(5)")

H2 = 2 * sp.eye(4)
count_H2 = H2.rows
Z_H2 = sum(sp.log(v) for v in H2.diagonal())
assert count_H2 == 4
assert Z_H2 == 4 * sp.log(2)
print("H_2 matrix:")
sp.pprint(H2)
print("H_2 count =", count_H2, "; trace-log =", Z_H2)

print("ALL EXACT B9 CHECKS PASSED")
