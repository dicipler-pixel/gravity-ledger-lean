import sympy as s
t = s.symbols('t', real=True)
E = s.diag(1, 0)

def rank_one(a, b, c):
    return s.Matrix([[a, b], [c, 1-a]])

families = {
    'negative': rank_one(1+t**2, t, -t-t**3),
    'null_cubic': rank_one(1+t**3, t, -t**2-t**5),
    'null_quartic': rank_one(1+t**4, t, -t**3-t**7),
    'null_equality': s.Matrix([[1, t], [0, 0]]),
    'positive_local_not_global': rank_one(1-t**2+t**4, t, t-2*t**3+2*t**5-t**7),
}
for name, P in families.items():
    assert P.applyfunc(s.expand) == P
    assert s.expand(s.trace(P)) == 1
    assert s.expand(P.det()) == 0
    assert P.multiply(P).applyfunc(s.expand) == P
    assert P.subs(t, 0) == E
    D = s.diff(P, t).subs(t, 0)
    q = s.simplify(s.trace(D*D)/2)
    overlap = s.expand(s.trace(E*P))
    print(f'{name}: idempotent=yes; D={D.tolist()}; D^2={(D*D).tolist()}; q={q}; overlap={overlap}')
assert s.trace(E*families['negative']) == 1+t**2
assert s.trace(E*families['null_cubic']) == 1+t**3
assert s.trace(E*families['null_quartic']) == 1+t**4
assert s.trace(E*families['null_equality']) == 1
assert s.trace(E*families['positive_local_not_global']) == 1-t**2+t**4
r = s.sqrt(2)
M = families['positive_local_not_global'].subs(t, r)
assert M == s.Matrix([[3, r], [-3*r, -2]])
assert M*M == M
assert s.trace(E*M) == 3
print('finite exact matrix at t=sqrt(2):', M.tolist(), '; idempotent=yes; base overlap=3; cap excess=2')
print('positive-family excess = t^2*(t^2-1): cap exactly for |t|<=1, fails exactly for |t|>1')
print('ALL EXACT CHECKS PASSED')
