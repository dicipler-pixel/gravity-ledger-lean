#!/usr/bin/env python3
"""Independent symbolic and direct-quadrature check of the moving-wall chart."""
import sympy as sp
import numpy as np

x, y, zeta = sp.symbols("x y zeta", real=True)
# zeta is only a placeholder name here; the contour variable below is complex.
z = x + sp.I*y
w = x + sp.I*y**2
a = 1 + z*w
P = sp.Matrix([[1, w], [z, z*w]])/a
I2 = sp.eye(2)
lam = 2 + y/sp.Integer(10)
mu = 5 + y/sp.Integer(5)
H = lam*P + mu*(I2-P)

def zero(M):
    return sp.simplify(M) == sp.zeros(M.rows, M.cols)

def cz(M):
    return sp.simplify(M) == 0

assert zero(sp.simplify(P*P-P))
assert cz(sp.trace(P)-1)
assert zero(sp.simplify(H*P-lam*P))
assert zero(sp.simplify(H*(I2-P)-mu*(I2-P)))
Dx = sp.simplify(sp.diff(P, x))
Dy = sp.simplify(sp.diff(P, y))
g = sp.Matrix(2, 2, lambda i, j: sp.simplify(
    sp.re(sp.trace((Dx, Dy)[i]*(Dx, Dy)[j]))/2))
gline = sp.simplify(g.subs(x, 0))
expected = sp.diag(1, -2*y)/(1-y**3)**2
assert zero(sp.simplify(gline-expected))
detg = sp.simplify(sp.factor(gline.det()) - (-2*y)/(1-y**3)**4)
assert cz(detg)
assert zero(sp.simplify(sp.diff(P, y).subs({x: 0, y: 0})
                      - sp.Matrix([[0, 0], [sp.I, 0]])))
# Spectral resolvent decomposition, proved without matrix inversion.
s = sp.symbols("s")
R = P/(s-lam) + (I2-P)/(s-mu)
assert zero(sp.simplify((s*I2-H)*R-I2))

print("SYMBOLIC CHECKS: all assertions passed")
print("P_y(0,0) =", sp.diff(P, y).subs({x: 0, y: 0}))
print("g(0,y) =", gline)
print("det g(0,y) =", sp.factor(gline.det()))
print("H(0,0) =", sp.simplify(H.subs({x: 0, y: 0})))
print("exact separation =", sp.simplify(mu-lam))
print("Z'(y) =", sp.simplify(sp.diff(sp.log(lam), y)))

# Direct numerical contour integration.  No formula for the integrated answer
# is used: each quadrature node gets a freshly solved 2x2 resolvent system.
def chart(yv):
    zv = 1j*yv
    wv = 1j*yv*yv
    av = 1+zv*wv
    Pv = np.array([[1, wv], [zv, zv*wv]], dtype=complex)/av
    lv = 2+yv/10
    muv = 5+yv/5
    Hv = lv*Pv + muv*(np.eye(2)-Pv)
    return Pv, Hv, lv, muv

def contour(yv, nodes=2048):
    Pv, Hv, lv, muv = chart(yv)
    theta = (np.arange(nodes)+0.5)*(2*np.pi/nodes)
    zz = 2+0.4*np.exp(1j*theta)
    dz = 1j*(zz-2)*(2*np.pi/nodes)
    pint = np.zeros((2, 2), complex)
    nint = 0j
    zint = 0j
    for znode, dnode in zip(zz, dz):
        res = np.linalg.solve(znode*np.eye(2)-Hv, np.eye(2))
        weight = dnode/(2j*np.pi)
        pint += weight*res
        nint += weight*np.trace(res)
        zint += weight*np.log(znode)*np.trace(res)
    detgv = -2*yv/(1-yv**3)**4
    return Pv, Hv, lv, muv, pint, nint, zint, detgv

P0 = chart(0.0)[0]
for side, yv in [("negative", -0.2), ("wall", 0.0), ("positive", 0.2)]:
    Pv, Hv, lv, muv, pint, nint, zint, detgv = contour(yv)
    exactz = np.log(lv)
    print(f"\n{side}: y={yv:+.1f}")
    print("det_g_exact =", detgv)
    print("eigenvalues_exact =", (lv, muv), "separation =", muv-lv)
    print("P_contour_error =", np.max(np.abs(pint-Pv)))
    print("N_contour =", nint, "error =", abs(nint-1))
    print("Z_contour =", zint, "Z_exact =", exactz,
          "error =", abs(zint-exactz))
    print("||P(y)-P(0)||_max =", np.max(np.abs(Pv-P0)))
print("\nDIRECT CONTOUR CHECKS: 2048-node midpoint quadrature completed")
