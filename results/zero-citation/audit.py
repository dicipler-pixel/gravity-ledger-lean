"""Fresh finite-matrix and analytic-projector audit; no imported project code."""
import numpy as np
import sympy as sp
from scipy.optimize import brentq, minimize_scalar
from scipy.integrate import quad

np.set_printoptions(precision=8, suppress=True)

def q(D):
    return float((sp.trace(D*D)/2).as_real_imag()[0]) if isinstance(D, sp.Matrix) else float(np.real(np.trace(D@D))/2)

def gram(basis):
    return np.array([[np.real(np.trace(a@b))/2 for b in basis] for a in basis], float)

def inertia(M):
    w=np.linalg.eigvalsh((M+M.T)/2)
    return (int(np.sum(w>1e-9)),int(np.sum(w<-1e-9)),int(np.sum(np.abs(w)<=1e-9))),w

print('=== 1. positivity outside the self-adjoint tangent slice ===')
P0=sp.diag(1,0)
D=sp.Matrix([[0,1],[-1,0]])
t=sp.symbols('t', real=True)
Pt=sp.Matrix([[1,t],[-t,-t**2]])/(1-t**2)
print('D ='); sp.pprint(D)
print('P(t) ='); sp.pprint(Pt)
print('P D + D P - D =',sp.simplify(P0*D+D*P0-D))
print('q(D) =',q(D),'; P(t)^2-P(t) =',sp.simplify(Pt*Pt-Pt))
for val in (sp.Rational(-1,2),sp.Rational(1,2)):
    X=sp.simplify(Pt.subs(t,val))
    print('t =',val,': P =',X.tolist(),'; Tr(P(0)P(t)) =',sp.trace(P0*X),'; idempotent error =',sp.simplify(X*X-X)==sp.zeros(2))
print('exact overlap excess =',sp.factor(sp.trace(P0*Pt)-1))
assert q(D)==-1 and sp.simplify(Pt*Pt-Pt)==sp.zeros(2)

print('\n=== 2. full neutral inertia and non-half restrictions ===')
Ex=sp.Matrix([[0,1],[0,0]]); Eix=sp.Matrix([[0,sp.I],[0,0]])
Ey=sp.Matrix([[0,0],[1,0]]); Eiy=sp.Matrix([[0,0],[sp.I,0]])
full=[np.array(x,dtype=complex) for x in (Ex,Eix,Ey,Eiy)]
inc,w=inertia(gram(full))
print('ordered coordinates (Re X, Im X, Re Y, Im Y): Gram =\n',gram(full))
print('full eigenvalues =',w,'; inertia (positive,negative,zero) =',inc)
Dh1=np.array([[0,1],[1,0]],complex); Dh2=np.array([[0,1j],[-1j,0]],complex)
print('Hermitian restricted inertia =',inertia(gram([Dh1,Dh2]))[:2][0])
print('nilpotent restricted inertia =',inertia(gram(full[:2]))[:2][0])
print('one negative restricted direction: D =',np.array(D).astype(int).tolist(),', q =',q(np.array(D,dtype=float)))
assert inc==(2,2,0)

print('\n=== 3. no general oblique cap or nesting of cap-respecting regions ===')
s=sp.symbols('s', real=True)
Ps=sp.Matrix([[1+s,1+s],[-s,-s]])
R=sp.diag(1,0)
print('P_s ='); sp.pprint(Ps)
print('P_s^2-P_s =',sp.simplify(Ps*Ps-Ps),'; Tr(R P_s)-1 =',sp.trace(R*Ps)-1)
for val in (sp.Rational(-1,2),sp.Rational(1,2)):
    X=Ps.subs(s,val)
    print('s =',val,': P_s =',X.tolist(),'; overlap =',sp.trace(R*X))
assert sp.simplify(Ps*Ps-Ps)==sp.zeros(2)

print('\n=== 4. source Hessian is not a radial force ===')
r,ss,tt=sp.symbols('r s t', positive=True)
K=sp.Matrix([[1+ss,-1/r],[-1/r,1+tt]])
G=sp.Matrix([[1,-1/r],[-1/r,1]]).inv()
Z=sp.log(K.det())
h=sp.simplify(sp.diff(Z,ss,tt).subs({ss:0,tt:0}))
print('K(r) = [[1,-1/r],[-1/r,1]], r>1')
print('G ='); sp.pprint(sp.simplify(G))
print('mixed source Hessian =',h)
print('radial derivative of Hessian =',sp.factor(sp.diff(h,r)))
print('energy-kernel cross term V/(q1*q2) =',-sp.simplify(G[0,1]))
print('dV/(q1*q2 dr) =',sp.factor(sp.diff(-G[0,1],r)))
print('at r=2: Hessian =',h.subs(r,2),'; -d(Hessian)/dr =',(-sp.diff(h,r)).subs(r,2))
assert sp.simplify(h+r**2/(r**2-1)**2)==0

print('\n=== 5. kept-population bound: exact saturation and random check ===')
H=sp.Matrix([[0,1],[1,0]]); P=sp.diag(1,0); Q=sp.diag(0,1)
v=sp.Matrix([1,sp.I])/sp.sqrt(2); dv=-(sp.I*H+Q)*v
EB=sp.simplify((P*H*Q).norm()**2)
A=sp.simplify(sp.Abs(v[0])**2)
dA=sp.simplify(2*sp.re((P*v).dot(dv,hermitian=True)))
# SymPy's hermitian dot conventions are checked by direct component formula too.
dA_direct=sp.simplify(2*sp.re(sp.conjugate(v[0])*dv[0]))
EB=sp.simplify(sp.trace((P*H*Q).H*(P*H*Q)))
print('H =',H.tolist(),'; P =',P.tolist(),'; v(0) =',v.tolist(),'; Gamma = 1')
print('E_B =',EB,'; A =',A,'; dot A =',dA_direct,'; RHS squared =',sp.simplify(4*EB*A*(1-A)))
assert sp.simplify(dA_direct**2-4*EB*A*(1-A))==0
rng=np.random.default_rng(20261221)
worst=0.0
for _ in range(200):
    n=4; Zr=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); Hn=Zr+Zr.conj().T
    Pn=np.zeros((n,n),complex); Pn[0,0]=1; Qn=np.eye(n)-Pn
    vn=rng.normal(size=n)+1j*rng.normal(size=n); vn/=np.linalg.norm(vn)
    gam=float(rng.uniform(0,3)); dvn=-(1j*Hn+gam*Qn)@vn
    An=abs(vn[0])**2; dAn=2*np.real(np.vdot(Pn@vn,dvn))
    EBn=np.linalg.norm(Pn@Hn@Qn,'fro')**2
    ratio=dAn**2/(4*EBn*An*(1-An)) if EBn*An*(1-An)>1e-14 else 0
    worst=max(worst,float(ratio))
    assert dAn**2 <= 4*EBn*An*(1-An)+1e-9
print('200 deterministic Hermitian trials: maximum dotA^2/[4 E_B A(1-A)] =',worst)

print('\n=== 6. exponent table via analytic spectral projector ===')
DS=np.array([3e-2,1e-2,3e-3,1e-3])

def hp(k,m,gam):
    x,y=k; a=np.sin(x); b=np.sin(y); d=m+np.cos(x)+np.cos(y)+1j*gam
    H=np.array([[d,a-1j*b],[a+1j*b,-d]],complex)
    Hx=np.array([[-np.sin(x),np.cos(x)],[np.cos(x),np.sin(x)]],complex)
    Hy=np.array([[-np.sin(y),-1j*np.cos(y)],[1j*np.cos(y),np.sin(y)]],complex)
    F=a*a+b*b+d*d
    Fx=2*(a*np.cos(x)+d*(-np.sin(x)))
    Fy=2*(b*np.cos(y)+d*(-np.sin(y)))
    return H,Hx,Hy,F,Fx,Fy

def metric(k,m,gam):
    H,Hx,Hy,F,Fx,Fy=hp(k,m,gam); lam=np.sqrt(F)
    P=(np.eye(2)+H/lam)/2
    Px=(Hx/lam-H*(Fx/(2*lam))/lam**2)/2
    Py=(Hy/lam-H*(Fy/(2*lam))/lam**2)/2
    ds=(Px,Py); G=np.empty((2,2))
    for i in range(2):
        for j in range(2): G[i,j]=np.real(np.trace(P@ds[i]@ds[j]))
    return (G+G.T)/2

def soft(t,k0,u,m,gam): return float(min(np.linalg.eigvalsh(metric(k0+t*u,m,gam))))
def along(t,k0,u,m,gam): return float(u@metric(k0+t*u,m,gam)@u)
def detg(t,k0,u,m,gam): return float(np.linalg.det(metric(k0+t*u,m,gam)))

def null_root(k0,u,m,gam):
    grid=np.linspace(-.6,.6,61); vals=[detg(x,k0,u,m,gam) for x in grid]
    for a,b,fa,fb in zip(grid[:-1],grid[1:],vals[:-1],vals[1:]):
        if fa*fb<0: return brentq(lambda z:detg(z,k0,u,m,gam),a,b,xtol=1e-14),'crossing'
    fit=minimize_scalar(lambda z:abs(detg(z,k0,u,m,gam)),bounds=(-1.5,1.5),method='bounded',options={'xatol':1e-13})
    return float(fit.x),'touching'

def exponent_case(label,k0,u,gam):
    m=1.0; root,kind=null_root(k0,u,m,gam)
    sv=np.array([abs(soft(root-d,k0,u,m,gam)) for d in DS])
    av=np.array([abs(along(root-d,k0,u,m,gam)) for d in DS])
    lengths=[]
    for d in DS:
        val=quad(lambda z:np.sqrt(abs(soft(z,k0,u,m,gam))),root-d,root,epsabs=2e-13,epsrel=2e-11,limit=300)[0]
        lengths.append(val)
    n=np.polyfit(np.log(DS),np.log(sv),1)[0]
    eL=np.polyfit(np.log(DS),np.log(lengths),1)[0]
    eg=np.polyfit(np.log(DS),np.log(av),1)[0]
    pred=1+n/2; dev=abs(eL-pred)/pred
    print(f'{label}: {kind}, root={root:+.12f}')
    print(f'  n={n:.10f}; L exponent={eL:.10f}; 1+n/2={pred:.10f}; deviation={100*dev:.6f}%')
    print(f'  along-path exponent={eg:.10f}; sqrt-soft exponent={n/2:.10f}; L values={lengths}')
    assert dev<.01
    return n,eL,eg

u1=np.array([1.,1.])/np.sqrt(2)
r1=exponent_case('Hermitian touching',np.array([1.2,-1.2]),u1,0.)
u2=np.array([1.,.4]); u2/=np.linalg.norm(u2)
r2=exponent_case('non-Hermitian crossing',np.array([-2.042,-.785]),u2,.6)
print('rounded repaired table:',tuple(round(x,4) for x in r1),tuple(round(x,4) for x in r2))
print('ALL AUDIT CHECKS PASSED')
