#!/usr/bin/env python3
"""Independent exact checks for the neutrino-cut fragment; no shared code."""
import sympy as s

I = s.I
P = s.diag(1, 0)
Q = s.diag(0, 1)
u = s.Matrix([1, 0])
F2 = lambda M: s.simplify(s.trace(M.H * M))
q = lambda M: s.simplify(s.re(s.trace(M * M)) / 2)

print("== Hermitian residual example ==")
h, d = 2, -1
c = 1 + 2*I
H = s.Matrix([[h, c], [s.conjugate(c), d]])
B = Q*H*P
C = H*P - P*H
r = Q*H*u
var = s.simplify((u.H*H**2*u)[0] - (u.H*H*u)[0]**2)
vals = {
    "PHQ_Frobenius_squared": F2(P*H*Q),
    "residual_squared": s.simplify((r.H*r)[0]),
    "half_commutator_Frobenius_squared": s.simplify(F2(C)/2),
    "trace_BB_dagger": s.simplify(s.trace(B*B.H)),
    "minus_q_commutator": s.simplify(-q(C)),
    "q_minus_i_commutator": q(-I*C),
    "variance": var,
}
print("H =", H.tolist())
print("[H,P] =", C.tolist())
print("[H,P]^2 =", (C*C).tolist())
for key, value in vals.items():
    print(key, "=", value)
assert len(set(vals.values())) == 1 and next(iter(vals.values())) == 5

print("\n== Direct Legendre-chain entries ==")
mu = s.symbols("mu", real=True)
e0 = 1/s.sqrt(2)
e1 = s.sqrt(s.Rational(3, 2))*mu
e2 = s.sqrt(s.Rational(5, 8))*(3*mu**2 - 1)
integ = lambda f: s.integrate(f, (mu, -1, 1))
for i, ei in enumerate((e0, e1, e2)):
    for j, ej in enumerate((e0, e1, e2)):
        assert s.simplify(integ(ei*ej) - int(i == j)) == 0
c0 = integ(e1*mu*e0)
c1 = integ(e2*mu*e1)
print("c0 =", c0, "; c0^2 =", s.simplify(c0**2))
print("c1 =", c1, "; c1^2 =", s.simplify(c1**2))
assert c0**2 == s.Rational(1, 3) and c1**2 == s.Rational(4, 15)

print("\n== General four-link-capable tridiagonal link identity ==")
a = s.symbols("a0:3", real=True)
dd = s.symbols("d0:4", real=True)
A = s.zeros(4)
for ell in range(3):
    A[ell, ell+1] = -I*a[ell]
    A[ell+1, ell] = -I*a[ell]
D = s.diag(*dd)
L = A + D
energy = s.simplify(F2(L*L.H - L.H*L)/8)
expected = sum(a[ell]**2*(dd[ell+1]-dd[ell])**2 for ell in range(3))
print("energy - sum(a_l^2 (d_(l+1)-d_l)^2) =", s.expand(energy-expected))
assert s.expand(energy-expected) == 0
k, kap1, kap2 = s.symbols("k kappa1 kappa2", positive=True)
print("one-rate energy =", s.expand(k**2*c0**2*kap1**2))
print("two-rate energy =", s.expand(k**2*(c0**2*kap1**2+c1**2*(kap2-kap1)**2)))

print("\n== Unitary equality family ==")
t = s.symbols("t", real=True)
Hk = k*s.Matrix([[0, 1], [1, 0]])
v = s.Matrix([s.cos(k*t), -I*s.sin(k*t)])
z = s.cos(k*t)
Pop = z**2
dPop = s.diff(Pop, t)
EB = k**2
print("A =", Pop, "; dotA =", s.trigsimp(dPop))
print("dotA^2 - 4 E_B A(1-A) =", s.trigsimp(dPop**2-4*EB*Pop*(1-Pop)))
assert s.trigsimp(dPop**2-4*EB*Pop*(1-Pop)) == 0

print("\n== Counterexample if H Hermiticity is dropped ==")
Hbad = s.Matrix([[1, 2], [0, 3]])
Bbad = Q*Hbad*P
Cbad = Hbad*P-P*Hbad
varbad = s.simplify((u.H*Hbad**2*u)[0]-(u.H*Hbad*u)[0]**2)
print("Hbad =", Hbad.tolist(), "; [Hbad,P] =", Cbad.tolist())
print("||PHQ||_F^2 =", F2(P*Hbad*Q))
print("||QHu||^2 =", (Q*Hbad*u).norm()**2)
print("half ||[H,P]||_F^2 =", F2(Cbad)/2)
print("Tr BB^dagger =", s.trace(Bbad*Bbad.H))
print("-q([H,P]) =", -q(Cbad), "; q(-i[H,P]) =", q(-I*Cbad), "; Var =", varbad)

print("\n== Counterexample for arbitrary positive-operator Gamma ==")
Gamma = s.Matrix([[2, 1], [1, 1]])
v0 = s.Matrix([1, 1])/s.sqrt(2)
Hzero = s.zeros(2)
GammaQ = Gamma*Q
vdot0 = -(I*Hzero+GammaQ)*v0
z0 = (u.H*v0)[0]
zdot0 = (u.H*vdot0)[0]
Adot0 = s.simplify(2*s.re(s.conjugate(z0)*zdot0))
Ndot0 = s.simplify(2*s.re((v0.H*vdot0)[0]))
print("Gamma =", Gamma.tolist(), "; eigenvalues =", list(Gamma.eigenvals()))
print("v0 =", v0.tolist(), "; Gamma Q =", GammaQ.tolist())
print("E_B =", F2(P*Hzero*Q), "; dotA(0) =", Adot0, "; dotN(0) =", Ndot0)
assert all(s.simplify(x*(x-3)+1) == 0 for x in Gamma.eigenvals())
assert Adot0 == -1 and Ndot0 == -2

print("\n== Counterexample if nonnegative damping is dropped ==")
M = s.Matrix([[0, -I], [-I, 1]])  # H=sigma_x, Gamma=-1
print("M = -i sigma_x + Q =", M.tolist())
t0 = 2*s.pi/s.sqrt(3)
A0 = s.exp(2*s.pi/s.sqrt(3))
print("at t =", t0, ": v = -exp(pi/sqrt(3)) u, A =", A0)
print("dotA = 0; RHS =", s.expand(4*A0*(1-A0)), "< 0")

print("\n== Counterexample if initial normalization is dropped ==")
print("H=sigma_x, Gamma=0, v(0)=2u: v(pi/4)=sqrt(2)*(u-i e2), A=2, dotA=-4")
print("dotA^2 = 16, while 4 E_B A(1-A) = -8")

print("\nALL EXACT ASSERTIONS PASSED")
