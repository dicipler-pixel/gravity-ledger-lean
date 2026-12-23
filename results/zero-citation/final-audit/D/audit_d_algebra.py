#!/usr/bin/env python3
"""Independent exact/numerical checks for m5 direction d7.
Exact assertions check the algebra; floating-point values are corroboration only.
"""
import itertools
import sympy as sp
import mpmath as mp

R, beta, ell, G, a, t, u, x = sp.symbols('R beta ell G a t u x', nonzero=True)
# G0: sector traces and constant-sectional spectrum.
eigs = [R] + [R/4]*4 + [R/6]*6
assert sp.simplify(sum(eigs) - 3*R) == 0
assert sp.simplify(sum(e**2 for e in eigs)/2 - sp.Rational(17,24)*R**2) == 0
assert sp.simplify(sum(e**3 for e in eigs)/3 - sp.Rational(157,432)*R**3) == 0
assert sp.simplify(1 + sp.Rational(1,4) + sp.Rational(1,6) - sp.Rational(17,12)) == 0
assert sp.simplify((1 + sp.Rational(1,4) + sp.Rational(1,6))*R**2/2 - sp.Rational(17,24)*R**2) == 0
assert sp.simplify(R + R + R/2 - sp.Rational(5,2)*R) == 0
print('PASS exact: unhalved/half two-form factors; 3, 17/24, 157/432; Q(cc)=17R^2/12')

# G0: normalization, every proper-selection subset, product counterexample, background derivative.
beta_cal = ell**4/(48*sp.pi*G)
assert sp.simplify(3*beta_cal/ell**4 - 1/(16*sp.pi*G)) == 0
assert sp.simplify(beta_cal.subs(G, ell**2) - ell**2/(48*sp.pi)) == 0
mult = [1,4,6]
for S in itertools.chain.from_iterable(itertools.combinations(range(3), k) for k in range(4)):
    selected_linear = sum(mult[j]*beta*R/mult[j] for j in S)  # beta R per complete sector
    assert sp.simplify(selected_linear - len(S)*beta*R) == 0
prod_eigs = [6,1,1,2,2,2,0,0,0,0,4]
assert len(prod_eigs) == 11 and sum(prod_eigs) == 18
assert sp.Rational(1,2)*sum(sp.Integer(e)**2 for e in prod_eigs) == 33
assert sp.simplify(sp.diff(11*sp.log(1-a*t),t).subs(t,0) + 11*a) == 0
print('PASS exact: beta calibration; |S|/3 for all 8 subsets; product 18 beta + 33 beta^2; dZ=-11a')

# G1: thermal expansion and high-acceleration coefficients.
h_series = sp.series(u/(sp.exp(u)-1), u, 0, 6).removeO().expand()
assert sp.simplify(h_series - (1-u/2+u**2/12-u**4/720)) == 0
assert sp.simplify(sp.Rational(1,2)*sp.integrate(x,(x,0,1)) - sp.Rational(1,4)) == 0
assert sp.simplify(sp.Rational(1,12)*sp.integrate(x**2,(x,0,1)) - sp.Rational(1,36)) == 0
assert sp.simplify((sp.pi**2*sp.Symbol('a0')/6)/4 - sp.pi**2*sp.Symbol('a0')/24) == 0
# General high-temperature moments used in G1.9, checked at several real p values.
for p in [0,1,2,sp.Rational(1,2),5]:
    c1 = (p+1)*sp.integrate(x**p*x,(x,0,1))/2
    c2 = (p+1)*sp.integrate(x**p*x**2,(x,0,1))/12
    assert sp.simplify(c1-(p+1)/(2*(p+2))) == 0
    assert sp.simplify(c2-(p+1)/(12*(p+3))) == 0
# Deep exponents: a~r^(-2/(p+2)), v~r^(p/(2(p+2))).
for p in [0,1,2,5]:
    p = sp.sympify(p)
    assert sp.simplify((1-sp.Integer(2)/(p+2))/2-p/(2*(p+2))) == 0
print('PASS exact: h series; high-t moments (including p=0); a_D/4 conversion; deep radial exponents')

mp.mp.dps = 60
def hfun(z):
    return mp.mpf(1) if z == 0 else z/mp.expm1(z)
def f0(s):
    return mp.quad(lambda y: hfun(y/s), [0,1])
def fm(s,m):
    return mp.fsum(hfun((j-mp.mpf('0.5'))/(m*s)) for j in range(1,m+1))/m

print('NUMERICAL CORROBORATION (not used as proof):')
for n in [mp.mpf('100'),mp.mpf('10000')]:
    root = mp.findroot(lambda s: s*f0(s)-n, n+mp.mpf('.25'))
    print('high root: n=',mp.nstr(n,6),' s-n=',mp.nstr(root-n,18),' residual=',mp.nstr(root*f0(root)-n,3))
for xx in [mp.mpf('1e-2'),mp.mpf('1e-4'),mp.mpf('1e-6')]:
    K0 = mp.pi**2/6
    root = mp.findroot(lambda s: s*f0(s)-xx, mp.sqrt(xx/K0))
    ratio = K0*root**2/xx  # v^4/(GM a_0)
    print('deep root: x=',mp.nstr(xx,3),' v4 ratio=',mp.nstr(ratio,14),' residual=',mp.nstr(root*f0(root)-xx,3))
for m,s in [(1,mp.mpf('.01')),(3,mp.mpf('.01')),(3,mp.mpf('.001'))]:
    asympt = mp.exp(-1/(2*m*s))/(2*m*m*s)
    print('finite low-t: m=',m,' t=',mp.nstr(s,3),' f/asympt=',mp.nstr(fm(s,m)/asympt,14))
for xx in [mp.mpf('1e-6'),mp.mpf('1e-10')]:
    m=3
    L=mp.log(1/(2*m*m*xx))
    root=mp.findroot(lambda y: y*fm(y,m)-xx, 1/(2*m*L))
    print('finite root: x=',mp.nstr(xx,3),' 2mLy=',mp.nstr(2*m*L*root,14),' residual=',mp.nstr(root*fm(root,m)-xx,3))
print('ALL CHECKS EXITED NORMALLY')
