import sympy as s

y, h, z, w = s.symbols('y h z w', real=True)
i = s.I

def Pzw(zv, wv):
    a = 1 + zv*wv
    return s.Matrix([[1, wv], [zv, zv*wv]])/a

def Py(yv):
    return Pzw(i*yv, i*yv**2)

# R.16: tangent matrices and traces.
P = Pzw(z, w)
a = 1 + z*w
A = s.Matrix([[-w, -w**2], [1, w]])
B = s.Matrix([[-z, 1], [-z**2, z]])
assert all(s.simplify(v) == 0 for v in s.diff(P, z)*a**2 - A)
assert all(s.simplify(v) == 0 for v in s.diff(P, w)*a**2 - B)
assert s.simplify(s.trace(A*B) - a**2) == 0
assert A*A == s.zeros(2) and B*B == s.zeros(2)

# R.17: real trace form and its wall derivative on x=0.
Pz = A/a**2
Pw = B/a**2
Dx = (Pz + Pw).subs({z: i*y, w: i*y**2})
Dy = (i*Pz + 2*i*y*Pw).subs({z: i*y, w: i*y**2})
def halftrace_real(X, Y):
    return s.simplify(s.re(s.trace(X*Y))/2)
g = s.Matrix([[halftrace_real(Dx,Dx), halftrace_real(Dx,Dy)],
              [halftrace_real(Dy,Dx), halftrace_real(Dy,Dy)]])
g = g.applyfunc(s.simplify)
expected_g = s.diag(1, -2*y)/(1-y**3)**2
assert all(s.simplify(v) == 0 for v in g - expected_g), (g, expected_g)
assert s.simplify(g.det() + 2*y/(1-y**3)**4) == 0
assert s.diff(g.det(), y).subs(y, 0) == -2

# R.21: finite-step excess, exact sample, curvature, and proxy determinant.
excess = s.simplify(s.re(s.trace(Py(y)*Py(y+h)) - 1))
expected_excess = h**2*(2*y+h)/((1-y**3)*(1-(y+h)**3))
assert s.simplify(excess - expected_excess) == 0, excess
sample = s.simplify(excess.subs({y: -s.Rational(1,10), h: s.Rational(1,4)}))
assert sample == s.Rational(25000, 7980973), sample
P0 = Py(y)
comm = s.simplify(Dx*Dy - Dy*Dx)
omega = s.simplify(s.re(-i*s.trace(P0*comm)))
expected_omega = (1-2*y)/(1-y**3)**2
assert s.simplify(omega - expected_omega) == 0, omega
proxy_det = s.simplify(g.det() - omega**2/4)
assert s.simplify(proxy_det + (1+2*y)**2/(4*(1-y**3)**4)) == 0

# R.32-R.33: oblique response and characteristic-polynomial check.
lam, mu, aa, t = s.symbols('lambda mu a t', nonzero=True)
S = s.Matrix([[1, aa], [0, 1]])
K = s.simplify(S*s.diag(lam, mu)*S.inv())
PC = s.simplify(S*s.diag(1, 0)*S.inv())
Aob = s.simplify(PC*K.inv())
assert K == s.Matrix([[lam, aa*(mu-lam)], [0, mu]])
assert Aob == PC/lam
x1, x2 = s.symbols('x1 x2', real=True)
probe = s.Matrix([x1, x2])
assert s.expand((probe.T*Aob*probe)[0] - (x1**2-aa*x1*x2)/lam) == 0
K33 = K.subs({aa: 3, lam: 2, mu: 5})
X = s.Symbol('X')
cp = s.expand((X*s.eye(2) - (K33+t*s.ones(2))).det())
assert s.expand(cp - (X**2-(7+2*t)*X+10-2*t)) == 0, cp
root = (7+2*t-s.sqrt(9+36*t+4*t**2))/2
assert s.diff(root,t).subs(t,0) == -2
assert s.diff(s.log(root),t).subs(t,0) == -1

# R.35: selected and full second responses.
ss, tt = s.symbols('s t')
r = s.sqrt(5)
lower = (5+ss+tt-s.sqrt((ss-tt-1)**2+4))/2
ls = s.diff(lower,ss).subs({ss:0,tt:0})
lt = s.diff(lower,tt).subs({ss:0,tt:0})
lst = s.diff(lower,ss,tt).subs({ss:0,tt:0})
assert s.simplify(ls-(r+1)/(2*r)) == 0
assert s.simplify(lt-(r-1)/(2*r)) == 0
assert s.simplify(lst-2/(5*r)) == 0
assert s.simplify(ls*lt-s.Rational(1,5)) == 0
mixed_log = s.simplify(s.diff(s.log(lower),ss,tt).subs({ss:0,tt:0}))
assert s.simplify(mixed_log-(r-1)/50) == 0, mixed_log

# R.19: verify the manuscript's printed outside-pole series directly from
# zeta-b, without hard-coding the quotient.  Here d(zeta)/d(theta)=i*r*exp(i*theta).
theta = s.symbols('theta', real=True)
r0 = s.Rational(1,2)
b0 = s.Integer(5)
s0 = b0-2
zeta_theta = 2+r0*s.exp(i*theta)
actual_theta = i*r0*s.exp(i*theta)/(zeta_theta-b0)
printed_theta = -(i*r0/s0)*s.exp(i*theta)/(1-(r0/s0)*s.exp(i*theta))
assert s.simplify(actual_theta-printed_theta) == 0
actual = s.simplify(actual_theta.subs(theta,0))
printed = s.simplify(printed_theta.subs(theta,0))
assert actual == printed == -i/5

print('PASS: R.16, R.17, R.20/R.21 moving-wall and proxy formulas')
print('R.21 sample =', sample)
print('PASS: R.32-R.33 oblique response, characteristic polynomial, root derivative')
print('R.35 selected mixed log response =', mixed_log)
print('R.19 at b=5, theta=0: actual quotient =', actual, '; printed series =', printed, '(manuscript correct)')
print('ALL ASSERTIONS PASSED')
