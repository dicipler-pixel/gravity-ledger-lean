import sympy as s
import numpy as np

# C1: self-adjoint base, negative complex-idempotent tangent.
t = s.symbols('t', real=True)
P = s.Matrix([[1, -2*t], [t, -2*t**2]]) / (1-2*t**2)
D = s.diff(P, t).subs(t, 0)
assert s.simplify(P*P-P) == s.zeros(2)
assert s.simplify(s.trace(P)-1) == 0 and D*D == -2*s.eye(2)
print('C1 D =', D.tolist(), '; q(D) =', s.Rational(1,2)*s.trace(D*D))

# C2: exact oblique response.
K = s.Matrix([[2, 9], [0, 5]])
PC = s.Matrix([[1, -3], [0, 0]])
b = s.Matrix([1, 1])
A = s.simplify(PC*K.inv())
assert K.eigenvals() == {2: 1, 5: 1}
assert (b.T*A*b)[0] == -1
print('C2 PC K^-1 =', A.tolist(), '; response =', (b.T*A*b)[0])

# C3: block convention.
H = s.Matrix([[0, s.I], [-s.I, 0]])
P0 = s.diag(1, 0)
C = s.simplify(H*P0-P0*H)
assert H == H.H and C == s.Matrix([[0, -s.I], [-s.I, 0]])
Bcut = (s.eye(2)-P0)*H*P0
Bupper = H[0, 1]
wrong = s.Matrix([[0, -Bupper.conjugate()], [Bupper, 0]])
right = s.Matrix([[0, -s.conjugate(Bcut[1,0])], [Bcut[1,0], 0]])
assert wrong == -C and right == C
print('C3 [H,P] =', C.tolist(), '; upper-B formula =', wrong.tolist(), '; cut-B formula =', right.tolist())

# Moving-wall exact finite-step rational excess.
y, h = s.symbols('y h', real=True)
def wall(x, yy):
    z = x+s.I*yy
    w = x+s.I*yy**2
    return s.Matrix([[1, w], [z, z*w]])/(1+z*w)
y0, h0 = s.Rational(-1,10), s.Rational(1,4)
excess = s.simplify(s.re(s.trace(wall(0,y0)*wall(0,y0+h0)))-1)
expected = s.Rational(25000,7980973)
assert excess == expected
print('wall finite-step excess =', excess, '=', s.N(excess, 15))

# Constant-curvature coefficient.
beta, R = s.symbols('beta R')
expr = -s.log(1-beta*R)-4*s.log(1-beta*R/4)-6*s.log(1-beta*R/6)
series = s.series(expr, beta, 0, 3).removeO().expand()
assert series == 3*beta*R+s.Rational(17,24)*beta**2*R**2
print('constant-curvature expansion through beta^2 =', series)

# Fresh speed-limit random check, including damping.
rng = np.random.default_rng(20261221)
worst = 0.0
for _ in range(200):
    X = rng.normal(size=(6,6))+1j*rng.normal(size=(6,6))
    Hn = X+X.conj().T
    u = np.zeros(6, complex); u[0] = 1
    v = rng.normal(size=6)+1j*rng.normal(size=6)
    v /= np.linalg.norm(v)
    Pn = np.outer(u,u.conj()); Qn = np.eye(6)-Pn
    EB = np.linalg.norm(Pn@Hn@Qn,'fro')**2
    An = abs(np.vdot(u,v))**2
    Nn = np.linalg.norm(v)**2
    # Analytic derivative at Gamma=0; scale v to exercise N<1 as well.
    for scale in (1.0, 0.7):
        w = scale*v
        AA = abs(np.vdot(u,w))**2
        alpha = np.vdot(u,w)
        dotA = 2*np.imag(np.conjugate(alpha)*np.vdot(u,Hn@w))
        ratio = dotA*dotA/(4*EB*AA*(1-AA)) if 0 < AA < 1 else 0.0
        worst = max(worst, ratio)
        assert ratio <= 1+1e-12
print('speed-limit worst sampled ratio =', format(worst,'.12f'), '(200 generators, two norms)')
print('ALL EXACT AND NUMERICAL CHECKS PASSED')
