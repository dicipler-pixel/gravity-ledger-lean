#!/usr/bin/env python3
"""Independent numerical checks for the B8 fragment; no project code is imported."""
import hashlib
import numpy as np
import sympy as sp

rng = np.random.default_rng(20261221)

def rand_projector_and_tangent(n=5, m=2, r=3):
    z = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    u, _ = np.linalg.qr(z)
    p = u[:, :r] @ u[:, :r].conj().T
    a = rng.normal(size=(r, n-r)) + 1j * rng.normal(size=(r, n-r))
    block = np.zeros((n, n), dtype=complex)
    block[:r, r:] = a
    block[r:, :r] = a.conj().T
    return p, u @ block @ u.conj().T

def quantities(p, v, m=2):
    n = p.shape[0]
    q = np.eye(n) - p
    c = p[:m, :m]
    cw = c @ (np.eye(m) - c)
    eig = np.linalg.eigvalsh(c)
    assert np.all(eig > 0) and np.all(eig < 1)
    w = -np.linalg.inv(cw)
    f = np.zeros_like(p)
    f[:m, :m] = w
    t = p @ f @ q + q @ f @ p
    s = np.trace(np.linalg.inv(cw)).real
    g = np.vdot(v, v).real / 2
    taudot = np.trace(f @ v).real
    return c, f, t, s, g, taudot

worst_ratio = 0.0
worst_tnorm = 0.0
worst_eq = 0.0
worst_generator = 0.0
worst_fd = 0.0
for _ in range(60):
    p, v = rand_projector_and_tangent()
    c, f, t, s, g, taudot = quantities(p, v)
    worst_ratio = max(worst_ratio, taudot**2 / (4*g*s))
    worst_tnorm = max(worst_tnorm, abs(np.vdot(t, t).real - 2*s))
    lam = -0.73
    _, _, _, s1, g1, td1 = quantities(p, lam*t)
    worst_eq = max(worst_eq, abs(td1**2/(4*g1*s1) - 1))
    hmat = 1j*lam*(t @ p - p @ t)
    vgen = -1j*(hmat @ p - p @ hmat)
    worst_generator = max(worst_generator, np.linalg.norm(vgen-lam*t))
    he, hu = np.linalg.eigh(hmat)
    def tau_at(x):
        ut = (hu * np.exp(-1j*x*he)) @ hu.conj().T
        pt = ut @ p @ ut.conj().T
        ce = np.linalg.eigvalsh(pt[:2, :2])
        return float(np.sum(np.log1p(-ce)-np.log(ce)))
    h = 1e-5/(1+np.linalg.norm(hmat))
    fd = (tau_at(h)-tau_at(-h))/(2*h)
    worst_fd = max(worst_fd, abs(fd-td1))
print("OFFSET GENERAL (60 random complex 5x5 cases)")
print(f"  max tau_dot^2/(4gS)             = {worst_ratio:.16e}")
print(f"  max | ||T||_F^2 - 2S |         = {worst_tnorm:.16e}")
print(f"  max equality-ratio error       = {worst_eq:.16e}")
print(f"  max generated-tangent error    = {worst_generator:.16e}")
print(f"  max central-difference error   = {worst_fd:.16e}")
assert worst_ratio < 1 + 1e-12
assert worst_tnorm < 1e-8 and worst_eq < 1e-10
assert worst_generator < 1e-10 and worst_fd < 5e-4

worst_defect = 0.0
minimum_defect = float("inf")
for _ in range(100):
    c = rng.uniform(0.03, 0.97)
    b = np.sqrt(c*(1-c))*np.exp(1j*rng.uniform(-np.pi, np.pi))
    cd = rng.normal()
    alpha = cd*(1-2*c)/(2*c*(1-c))
    beta = rng.normal()
    bd = (alpha+1j*beta)*b
    s = 1/(c*(1-c))
    g = cd**2 + abs(bd)**2
    taudot = -cd/(c*(1-c))
    direct = 4*g*s-taudot**2
    closed = 4*(np.imag(np.conj(b)*bd)**2)/(c*(1-c))**2
    worst_defect = max(worst_defect, abs(direct-closed))
    minimum_defect = min(minimum_defect, direct)
print("ONE-MODE EXACT DEFECT (100 random cases)")
print(f"  max |direct - closed formula|  = {worst_defect:.16e}")
print(f"  minimum direct defect          = {minimum_defect:.16e}")
assert worst_defect < 1e-9 and minimum_defect >= -1e-12

omega = 1.37
worst_saturation = 0.0
for m in (1, 2, 3):
    for sigma in (-1, 1):
        for theta in np.linspace(-0.4, 0.4, 81):
            sn = sigma*np.sin(2*omega*theta)
            cs = np.cos(2*omega*theta)
            taudot = 4*sigma*m*omega/cs
            g = m*omega**2
            s = 4*m/cs**2
            worst_saturation = max(worst_saturation, abs(taudot**2/(4*g*s)-1))
print("SATURATING FAMILY (m=1,2,3; sigma=+-1; 486 points)")
print(f"  max |tau_dot^2/(4gS)-1|        = {worst_saturation:.16e}")
assert worst_saturation < 1e-12

y = sp.symbols('y')
p1 = (20+y)/(70+3*y)
p2 = (50+2*y)/(70+3*y)
d = p1*sp.log(p1/sp.Rational(2,7)) + p2*sp.log(p2/sp.Rational(5,7))
z = sp.log(2+y/10)-sp.log(2)
dser = sp.series(d, y, 0, 4).removeO().expand()
zser = sp.series(z, y, 0, 3).removeO().expand()
second = sp.simplify(sp.diff(d, y, 2).subs(y, 0))
alt_first = sp.simplify((sp.Rational(1,490)*sp.log(sp.Rational(2,7)/sp.Rational(1,2))
                         -sp.Rational(1,490)*sp.log(sp.Rational(5,7)/sp.Rational(1,2))))
print("RELATIVE ENTROPY EXACT SERIES")
print(f"  D(rho(y)||rho(0)) through y^3 = {dser} + O(y^4)")
print(f"  D''(0)                         = {second}")
print(f"  Z(y)-Z(0) through y^2         = {zser} + O(y^3)")
print(f"  different-reference D'(0)      = {alt_first}")
assert second == sp.Rational(1,49000)
assert sp.diff(z, y).subs(y, 0) == sp.Rational(1,20)
assert sp.simplify(alt_first-sp.log(sp.Rational(2,5))/490) == 0

with open(__file__, 'rb') as fh:
    print("SCRIPT SHA256", hashlib.sha256(fh.read()).hexdigest())
print("ALL ASSERTIONS PASSED")
