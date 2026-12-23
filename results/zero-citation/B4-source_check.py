"""Independent exact checks for the source-response fragment."""
import sympy as s
import numpy as np
r=s.sqrt(5)
# SPD selected/full mixed derivative control.
K=s.Matrix([[2,1],[1,3]]); x,t=s.symbols('x t', real=True)
M=K+s.diag(x,t)
D=s.sqrt((M[0,0]-M[1,1])**2+4*M[0,1]**2)
lam=(s.trace(M)-D)/2
logseries=s.series(s.log(lam),x,0,2).removeO().expand()
logseries=s.series(logseries,t,0,2).removeO().expand()
selected=s.radsimp(logseries.coeff(x).coeff(t))
G=K.inv(); full=-G[0,1]*G[1,0]
assert s.simplify(selected-(r-1)/50)==0
assert full==s.Rational(-1,25)
print('SPD K =',K.tolist(),'; K^-1 =',G.tolist())
print('selected lower-cluster d_x d_t log lambda =',selected,'=',s.N(selected,16))
print('full d_x d_t log det =',full,'; sign change =',selected>0 and full<0)
# Independent Rayleigh-Schrodinger cross-check with correctly normalized eigenvectors.
l0=(5-r)/2; mu=(5+r)/2
u=s.Matrix([1,l0-2]); v=s.Matrix([1,mu-2])
assert s.simplify(K*u-l0*u)==s.zeros(2,1)
assert s.simplify(K*v-mu*v)==s.zeros(2,1)
assert s.simplify(u.dot(v))==0
u/=s.sqrt(u.dot(u)); v/=s.sqrt(v.dot(v))
prod=s.simplify(u[0]*u[1]*v[0]*v[1])
l_x=s.simplify(u[0]**2); l_t=s.simplify(u[1]**2)
l_xt=s.simplify(2*prod/(l0-mu))
rs=s.radsimp(l_xt/l0-l_x*l_t/l0**2)
assert s.simplify(rs-selected)==0
print('independent eigenvalue-perturbation check =',rs)
# General oblique rank-one family K=S diag(lambda,mu) S^-1, S=[[1,a],[0,1]].
a,la,mu_s=s.symbols('a lambda mu', nonzero=True)
S=s.Matrix([[1,a],[0,1]]); Ko=s.simplify(S*s.diag(la,mu_s)*S.inv())
Po=s.simplify(S*s.diag(1,0)*S.inv()); Ao=s.simplify(Po*Ko.inv())
assert s.simplify(Ao-Po/la)==s.zeros(2)
X,Y=s.symbols('X Y')
b=s.Matrix([X,Y]); q=s.expand((b.T*Ao*b)[0])
H=s.simplify((Ao+Ao.T)/2)
print('general K =',Ko.tolist(),'; P =',Po.tolist(),'; A=PK^-1 =',Ao.tolist())
print('real-probe q(X,Y) =',q,'; Hermitian-part determinant =',s.factor(H.det()))
# Exact E8 instance, plus a different exact instance a=2,lambda=3,mu=7.
for av,lav,muv in [(3,2,5),(2,3,7)]:
    kk=s.simplify(Ko.subs({a:av,la:lav,mu_s:muv}))
    pp=s.simplify(Po.subs({a:av,la:lav})); aa=s.simplify(Ao.subs({a:av,la:lav}))
    bb=s.Matrix([1,1]); resp=(bb.T*aa*bb)[0]
    rr=s.Matrix([1,0]); ll=s.Matrix([[1,-av]])
    ep=s.simplify((ll*bb*bb.T*rr)[0]/(ll*rr)[0])
    assert resp==ep/lav and resp<0
    print('oblique K,P,A,b =',kk.tolist(),pp.tolist(),aa.tolist(),bb.T.tolist(),
          '; response =',resp,'; selected eigenvalue derivative =',ep)
# Numerical finite differences, not used in the exact proof.
def lower_log(xv,tv):
    w=np.linalg.eigvalsh(np.array([[2+xv,1.],[1.,3+tv]]))
    return np.log(w[0])
h=2e-4
fd=(lower_log(h,h)-lower_log(h,-h)-lower_log(-h,h)+lower_log(-h,-h))/(4*h*h)
print('centred finite difference =',format(fd,'.14f'),'; absolute error =',abs(fd-float(selected)))
