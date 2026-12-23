#!/usr/bin/env python3
"""Fresh exact checks for the form-sector curvature trace identities."""
import sympy as s

beta, rho = s.symbols('beta rho', nonzero=True)
pairs = [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
k = s.symbols('k12 k13 k14 k23 k24 k34')
K = dict(zip(pairs,k))
r = [sum(K[tuple(sorted((a,b)))] for b in range(4) if b != a) for a in range(4)]
R = 2*sum(k)
Ric2 = sum(x*x for x in r)
Riem2 = 4*sum(x*x for x in k)

# Full-contraction curvature operator on Lambda^2: eigenvalues 2*K_ab.
D = s.diag(R, *r, *[2*x for x in k])
Q = s.expand(s.trace(D*D))
assert s.simplify(s.trace(D)-3*R) == 0
assert s.simplify(Q-(R**2+Ric2+Riem2)) == 0
GB = s.expand(R**2-4*Ric2+Riem2)
assert s.simplify(Q-GB-5*Ric2) == 0
print('GENERAL DIAGONAL CURVATURE FAMILY')
print('D = diag(R, Ric_1,...,Ric_4, 2K12,...,2K34)')
print('Tr D - 3R =', s.simplify(s.trace(D)-3*R))
print('Tr D^2 - (R^2+Ric^2+Riem^2) =', s.simplify(Q-(R**2+Ric2+Riem2)))
print('Tr D^2 - GB - 5 Ric^2 =', s.simplify(Q-GB-5*Ric2))

vals = dict(zip(k,[1,2,3,4,5,6]))
Dn = s.simplify(D.subs(vals))
print('\nEXACT NONCONSTANT EXAMPLE (K12,...,K34)=(1,2,3,4,5,6)')
print('D =', Dn)
print('R, Tr D, Tr D^2 =', R.subs(vals), s.trace(Dn), s.trace(Dn*Dn))
print('Ric^2, Riem^2, GB, Q-GB-5Ric^2 =',
      Ric2.subs(vals), Riem2.subs(vals), GB.subs(vals),
      s.simplify((Q-GB-5*Ric2).subs(vals)))

# Constant scalar curvature rho: sectional curvature K=rho/12.
C = s.diag(rho, *([rho/4]*4), *([rho/6]*6))
logexp = -sum(s.log(1-beta*C[i,i]) for i in range(11))
series = s.series(logexp,beta,0,4).removeO().expand()
expected = 3*beta*rho+s.Rational(17,24)*beta**2*rho**2+s.Rational(157,432)*beta**3*rho**3
assert s.simplify(series-expected) == 0
print('\nCONSTANT CURVATURE FULL-CONTRACTION MATRIX')
print('C =', C)
print('-Tr log(I-beta C) through beta^3 =', series)

# If one incorrectly inserts 1/2 in the Lambda^2 contraction, at K=1, R=12:
Cfull = C.subs(rho,12)
Chalf = s.diag(12,3,3,3,3,1,1,1,1,1,1)
alt = -sum(s.log(1-beta*Chalf[i,i]) for i in range(11))
altseries = s.series(alt,beta,0,3).removeO().expand()
fullseries = s.series(logexp.subs(rho,12),beta,0,3).removeO().expand()
assert altseries == 30*beta+93*beta**2
assert fullseries == 36*beta+102*beta**2
print('\nNORMALIZATION CONTROL (NOT A COUNTEREXAMPLE TO THE STATED CONVENTION)')
print('correct C at K=1 =', Cfull)
print('half-contraction C_half =', Chalf)
print('correct expansion through beta^2 =', fullseries, '+ O(beta^3)')
print('half-contraction expansion through beta^2 =', altseries, '+ O(beta^3)')
print('half linear coefficient / R =', s.Rational(30,12), '(not 3)')
print('\nALL EXACT ASSERTIONS PASSED')

# Product of two constant-curvature 2-surfaces: constant scalar, not constant sectional.
# K12=1, K34=2, all other sectional entries zero.  Then R=6.
P = s.diag(6,1,1,2,2,2,0,0,0,0,4)
plog = -sum(s.log(1-beta*P[i,i]) for i in range(11))
pseries = s.series(plog,beta,0,3).removeO().expand()
assert pseries == 18*beta+33*beta**2
assert 3*beta*6+s.Rational(17,24)*beta**2*6**2 == 18*beta+s.Rational(51,2)*beta**2
print('\nCONSTANT SCALAR CURVATURE IS NOT ENOUGH')
print('product-curvature P at R=6 =', P)
print('actual expansion through beta^2 =', pseries, '+ O(beta^3)')
print('constant-sectional formula would give =', 18*beta+s.Rational(51,2)*beta**2, '+ O(beta^3)')
print('constant-sectional-only alternative (17/12)R^2 =', s.Rational(17,12)*36,
      'but actual Q =', s.trace(P*P))
print('\nALL ADDITIONAL EXACT ASSERTIONS PASSED')
