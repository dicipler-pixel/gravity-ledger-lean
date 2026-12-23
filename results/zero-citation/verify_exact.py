#!/usr/bin/env python3
"""Exact symbolic checks for B1. No floating-point arithmetic."""
import hashlib
import sympy as sp
I = sp.I
Z = sp.zeros

def q(D):
    return sp.simplify(sp.re(sp.trace(D * D)) / 2)

def b(D, E):
    return sp.simplify(sp.re(sp.trace(D * E)) / 2)

def gram(ds):
    return sp.Matrix([[b(a, c) for c in ds] for a in ds])

def assert_tangent(P, D):
    assert sp.simplify(P * D + D * P - D) == Z(P.rows, P.cols)

def diag_inertia(G):
    assert G == sp.diag(*[G[i, i] for i in range(G.rows)]), G
    vals = [sp.sign(G[i, i]) for i in range(G.rows)]
    return (vals.count(1), vals.count(-1), vals.count(0))

P2 = sp.diag(1, 0)
def D2(x, y):
    return sp.Matrix([[0, x], [y, 0]])

D1, D2v, D3, D4 = D2(1, 1), D2(I, -I), D2(1, -1), D2(I, I)
full2 = [D1, D2v, D3, D4]
G2 = gram(full2)
assert G2 == sp.diag(1, 1, -1, -1)
assert diag_inertia(G2) == (2, 2, 0)
for D in full2:
    assert_tangent(P2, D)
    x, y = D[0, 1], D[1, 0]
    A = sp.Matrix([[0, -x], [y, 0]])
    assert sp.simplify(A * P2 - P2 * A - D) == Z(2, 2)
print("2x2 full basis Gram:", G2)
print("2x2 full inertia:", diag_inertia(G2))
print("restricted (D1,D2), (D3,D4), (D1,D2,D3):",
      diag_inertia(gram([D1, D2v])), diag_inertia(gram([D3, D4])),
      diag_inertia(gram([D1, D2v, D3])))
D0, Dplus = D2(I, 0), D2(2, 1)
assert q(D3) == -1 and q(D0) == 0 and q(Dplus) == 2
assert D0 != Z(2, 2) and P2 == P2.H and D3 != D3.H and Dplus != Dplus.H
assert_tangent(P2, D0)
assert_tangent(P2, Dplus)
print("negative at Hermitian base: P=", P2.tolist(), "D=", D3.tolist(), "q=", q(D3))
print("nonzero null tangent D0=", D0.tolist(), "q=", q(D0))
print("off-Hermitian-slice positive D+=", Dplus.tolist(), "q=", q(Dplus))

P3 = sp.diag(1, 0, 0)
def D3at(j, x, y):
    D = Z(3, 3)
    D[0, j] = x
    D[j, 0] = y
    return D

full3 = [D3at(1, 1, 1), D3at(1, I, -I),
         D3at(2, 1, 1), D3at(2, I, -I),
         D3at(1, 1, -1), D3at(1, I, I),
         D3at(2, 1, -1), D3at(2, I, I)]
G3 = gram(full3)
assert G3 == sp.diag(1, 1, 1, 1, -1, -1, -1, -1)
assert diag_inertia(G3) == (4, 4, 0)
for D in full3:
    assert_tangent(P3, D)
print("3x3 rank-one full Gram diagonal:", G3.diagonal().tolist())
print("3x3 rank-one full inertia:", diag_inertia(G3))
restricted3 = [full3[0], full3[2], full3[4]]
assert gram(restricted3) == sp.diag(1, 1, -1)
print("3x3 restricted inertia:", diag_inertia(gram(restricted3)))

S = sp.Matrix([[1, 0, 0], [2, 1, 0], [0, 0, 1]])
Sinv = S.inv()
Pob = sp.simplify(S * P3 * Sinv)
assert Pob == sp.Matrix([[1, 0, 0], [2, 0, 0], [0, 0, 0]])
assert Pob * Pob == Pob and Pob != Pob.H
obasis = [sp.simplify(S * D * Sinv) for D in full3]
assert gram(obasis) == G3
for D0m, D in zip(full3, obasis):
    assert_tangent(Pob, D)
    X = D0m[0, 1:]
    Y = D0m[1:, 0]
    A0 = Z(3, 3)
    A0[0, 1:] = -X
    A0[1:, 0] = Y
    A = sp.simplify(S * A0 * Sinv)
    assert sp.simplify(A * Pob - Pob * A - D) == Z(3, 3)
print("oblique P=", Pob.tolist())
print("oblique full inertia:", diag_inertia(gram(obasis)))
print("all tangent and commutator realization checks passed")
with open(__file__, "rb") as f:
    print("verify_exact.py sha256:", hashlib.sha256(f.read()).hexdigest())
print("ALL EXACT CHECKS PASSED")
