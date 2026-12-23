from pathlib import Path
import re
import numpy as np
import sympy as sp

rng = np.random.default_rng(8122026)
max_cut_error = 0.0
for _ in range(100):
    n = 6
    H = rng.normal(size=(n,n)) + 1j*rng.normal(size=(n,n))
    H = H + H.conj().T
    u = rng.normal(size=n) + 1j*rng.normal(size=n)
    u = u/np.linalg.norm(u)
    P = np.outer(u,u.conj())
    Q = np.eye(n)-P
    B = Q@H@P
    C = H@P-P@H
    w = Q@H@u
    vals = [
        np.sum(np.abs(P@H@Q)**2),
        np.vdot(w,w).real,
        np.sum(np.abs(C)**2)/2,
        np.trace(B@B.conj().T).real,
        -np.trace(C@C).real/2,
        np.trace((-1j*C)@(-1j*C)).real/2,
        (np.vdot(u,H@H@u)-np.vdot(u,H@u)**2).real,
    ]
    max_cut_error = max(max_cut_error, max(abs(x-vals[0]) for x in vals))
assert max_cut_error < 1e-10

x = sp.symbols('x', real=True)
e0 = sp.Integer(1)
e1 = sp.sqrt(3)*x
e2 = sp.sqrt(5)*(3*x**2-1)/2
ip = lambda f,g: sp.simplify(sp.integrate(sp.expand(f*g),(x,-1,1))/2)
for f in (e0,e1,e2):
    assert ip(f,f) == 1
for f,g in ((e0,e1),(e0,e2),(e1,e2)):
    assert ip(f,g) == 0
assert sp.simplify(x*e0-e1/sp.sqrt(3)) == 0
assert sp.simplify(x*e1-e0/sp.sqrt(3)-2*e2/sp.sqrt(15)) == 0
assert sp.simplify(ip(e1,x*e0)**2-sp.Rational(1,3)) == 0
assert sp.simplify(ip(e2,x*e1)**2-sp.Rational(4,15)) == 0

max_link_error = 0.0
for n in range(2,9):
    for _ in range(20):
        a = rng.normal(size=n-1)
        D = rng.normal(size=n)
        A = np.zeros((n,n),complex)
        for ell in range(n-1):
            A[ell,ell+1] = -1j*a[ell]
            A[ell+1,ell] = -1j*a[ell]
        A += 1j*np.diag(rng.normal(size=n))
        L = A+np.diag(D)
        comm = L@L.conj().T-L.conj().T@L
        lhs = np.sum(np.abs(comm)**2)/8
        rhs = np.sum(a*a*np.diff(D)**2)
        max_link_error = max(max_link_error,abs(lhs-rhs))
assert max_link_error < 1e-10

k,k1,k2 = sp.symbols('k kappa1 kappa2', real=True)
one_rate = sp.simplify(k**2*sp.Rational(1,3)*k1**2)
two_rate = sp.simplify(k**2*sp.Rational(1,3)*k1**2+k**2*sp.Rational(4,15)*(k2-k1)**2)
assert one_rate == k**2*k1**2/3
assert sp.simplify(two_rate-(k**2*k1**2/3+4*k**2*(k2-k1)**2/15)) == 0

w,t = sp.symbols('omega t', real=True)
A = sp.cos(w*t)**2
Adot = sp.diff(A,t)
assert sp.simplify(Adot**2-4*w**2*A*(1-A)) == 0

P = sp.diag(1,0)
Q = sp.diag(0,1)
Gamma = sp.Matrix([[2,1],[1,1]])
v0 = sp.Matrix([1,1])/sp.sqrt(2)
assert Gamma*Q*v0 == v0
assert list(Gamma.eigenvals()) == [sp.Rational(3,2)-sp.sqrt(5)/2,sp.Rational(3,2)+sp.sqrt(5)/2]
Hnh = sp.Matrix([[1,2],[0,3]])
Cnh = Hnh*P-P*Hnh
Bnh = Q*Hnh*P
q = lambda X: sp.re(sp.trace(X*X))/2
vals_nh = [sum(sp.Abs(v)**2 for v in (P*Hnh*Q)), sp.Integer(0), sum(sp.Abs(v)**2 for v in Cnh)/2, sp.trace(Bnh*Bnh.T), -q(Cnh), q(-sp.I*Cnh), sp.Integer(0)]
assert vals_nh == [4,0,2,0,0,0,0]
M = sp.Matrix([[0,-sp.I],[-sp.I,1]])
assert sp.simplify((M-sp.eye(2)/2)**2+sp.Rational(3,4)*sp.eye(2)) == sp.zeros(2)

text = Path('D8-neutrino-cut-paper_part.md').read_text()
assert not re.search(r'\\[A-Za-z]*cite[A-Za-z]*\b|\\bib(?:item|liography)\b|\\begin\{thebibliography\}|\[[0-9]+\]|https?://|et al\.',text,re.I)
assert not re.search(r'\b(TODO|TBD|FIXME|sorry)\b',text,re.I)
assert text.count('$$') % 2 == 0
assert '\\dot A(t)^2\\leq4E_BA(t)(1-A(t))' in text
assert '\\frac{4k^2}{15}(\\kappa_2-\\kappa_1)^2' in text
assert 'All seven expressions below' not in text
assert 'Direct sums scale both records' not in text
assert 'For full-spectrum records, or when a direct-sum contour and logarithm branch select precisely the union of compatibly selected summand clusters, both records are additive under direct sums:' in text
assert 'Adjoining a unit-eigenvalue block changes the count but leaves the trace-log unchanged' in text
assert 'Both records are additive under direct sums; adjoining a unit-eigenvalue block' not in text
print(f'maximum cut-identity discrepancy: {max_cut_error:.3e}')
print(f'maximum link-sum discrepancy: {max_link_error:.3e}')
print('angular coefficients: c0^2 = 1/3, c1^2 = 4/15 (exact)')
print('one-rate and two-rate substitutions: exact')
print('saturation identity and counterexample arithmetic: exact')
print(f'citation/placeholder/display-delimiter scan: passed ({len(text)} characters)')
print('ALL CHECKS PASSED')
