#!/usr/bin/env python3
"""Fresh numerical audit from printed definitions; no project code imported."""
import hashlib
from pathlib import Path
import numpy as np
import sympy as sp
import mpmath as mp
np.set_printoptions(precision=12, suppress=True, linewidth=140)
failures=[]
def check(name, condition):
 print(f"{name}: {'PASS' if condition else 'FAIL'}")
 if not condition: failures.append(name)
def inertia(a,tol=1e-9):
 w=np.linalg.eigvalsh(np.asarray(a,dtype=float))
 return (int(np.sum(w>tol)),int(np.sum(w<-tol)),int(np.sum(np.abs(w)<=tol)))
def chart(x,y):
 z=x+1j*y; w=x+1j*y*y; den=1+z*w
 p=np.array([[1,w],[z,z*w]],complex)/den
 h=(2+y/10)*p+(5+y/5)*(np.eye(2)-p)
 return p,h
def contour_records(h,m):
 theta=2*np.pi*np.arange(m)/m; z=2+0.4*np.exp(1j*theta); dz=0.4j*np.exp(1j*theta)
 pnum=np.zeros((2,2),complex); znum=0j
 for zj,dzj in zip(z,dz):
  r=np.linalg.inv(zj*np.eye(2)-h)
  pnum+=dzj*r; znum+=np.log(zj)*dzj*np.trace(r)
 pnum/=1j*m; znum/=1j*m
 return pnum,np.trace(pnum),znum
print("=== MOVING WALL: EXACT CHART AND FRESH CONTOUR QUADRATURE ===")
for y in [-0.2,-0.1,0.0,0.1,0.2]:
 den=(1-y**3)**2; g=np.diag([1/den,-2*y/den]); det=-2*y/(1-y**3)**4
 p,h=chart(0,y); pn,nnum,znum=contour_records(h,128)
 perr=np.max(np.abs(pn-p)); nerr=abs(nnum-1); zerr=abs(znum-np.log(2+y/10))
 print(f"y={y:+.1f} g={g.diagonal()} det={det:+.12f} inertia={inertia(g)} Perr={perr:.3e} Nerr={nerr:.3e} Zerr={zerr:.3e}")
 check(f"wall chart y={y:+.1f}",max(perr,nerr,zerr)<2e-12)
for m in [32,64,128]:
 worst=[0.0,0.0,0.0]
 for y in [-0.2,-0.1,0.0,0.1,0.2]:
  p,h=chart(0,y); pn,nnum,znum=contour_records(h,m)
  worst=[max(worst[0],np.max(np.abs(pn-p))),max(worst[1],abs(nnum-1)),max(worst[2],abs(znum-np.log(2+y/10)))]
 print(f"m={m:3d} worst errors P,N,Z = {worst[0]:.3e}, {worst[1]:.3e}, {worst[2]:.3e}")
 check(f"contour m={m}",max(worst)<(2e-5 if m==32 else 2e-12))
dy_at_wall=np.array([[0,0],[1j,0]],complex)
check("nonfree null projector direction",np.max(np.abs(dy_at_wall@dy_at_wall))==0 and np.max(np.abs(dy_at_wall))==1)
print("dP/dy(0,0) =\n",dy_at_wall)
y,h=sp.symbols('y h'); formula=h**2*(2*y+h)/((1-y**3)*(1-(y+h)**3)); excess=sp.Rational(25000,7980973)
check("exact finite-step excess",sp.simplify(formula.subs({y:sp.Rational(-1,10),h:sp.Rational(1,4)})-excess)==0)
print("finite-step excess at y=-1/10,h=1/4 =",excess,"=",float(excess))
print(f"fixed-base selected record N=2, Z=log(6)={np.log(6):.15f}")
print("fixed-base kappa wall 0.6271277514757786: NOT REPRODUCED (probe matrices absent)")
print("\n=== INERTIA: EXACT TANGENT EXAMPLES; HISTORICAL SAMPLE STATUS ===")
e12=np.array([[0,1],[0,0]],complex); e21=np.array([[0,0],[1,0]],complex)
basis=[e21,1j*e21,e12,1j*e12]
gram=np.array([[0.5*np.real(np.trace(a@b)) for b in basis] for a in basis])
print("full real rank-one tangent Gram at P=diag(1,0):\n",gram)
print("eigenvalues:",np.linalg.eigvalsh(gram),"inertia:",inertia(gram))
check("full four-real-dimensional tangent neutrality",inertia(gram)==(2,2,0))
Pself=np.diag([1,0]); Dneg=e21-e12
print("self-adjoint base P=[[1,0],[0,0]], tangent D=[[0,-1],[1,0]]")
print("DP+PD-D=\n",Dneg@Pself+Pself@Dneg-Dneg,"D^2=\n",Dneg@Dneg,"q(D)=",0.5*np.real(np.trace(Dneg@Dneg)))
check("negative tangent at a self-adjoint projector",np.max(np.abs(Dneg@Pself+Pself@Dneg-Dneg))==0 and 0.5*np.real(np.trace(Dneg@Dneg))==-1)
line_basis=[e12+e21,1j*e21]
line_gram=np.array([[0.5*np.real(np.trace(a@b)) for b in line_basis] for a in line_basis])
print("restricted wall-line Gram at y=0:\n",line_gram,"inertia:",inertia(line_gram))
check("restricted wall nullity",inertia(line_gram)==(1,0,1))
pneg,_=chart(0,-0.1); yneg=-0.1; gpos=np.diag([1/(1-yneg**3)**2,-2*yneg/(1-yneg**3)**2])
pexact=np.array([[1000/1001,10j/1001],[-100j/1001,1/1001]],complex)
print("non-Hermitian P(0,-1/10)=[[1000/1001,10i/1001],[-100i/1001,1/1001]]")
print("numerical P =\n",pneg); print("restricted g(0,-1/10)=\n",gpos,"inertia:",inertia(gpos))
check("non-Hermitian positive-side counterexample",np.max(np.abs(pneg-pexact))<1e-14 and inertia(gpos)==(2,0,0))
for counts in [(48,0,49),(29,31,0),(58,0,2),(28,32,0),(54,0,6),(96,98,0),(97,97,0),(96,97,1)]:
 print(f"printed inertia {counts}: dimension={sum(counts)}, arithmetic consistent; eigenvalue reproduction unavailable")
print("Hermitised tuple (54,0,6): 54 positive, 0 negative, 6 zero")
check("matrix and tangent dimensions",2*194**2==75272 and 4*2*(194-2)==1536 and 1536//2==768)
print("194x194 complex real dimension=75272; rank-two full tangent=1536; neutral signature=(768,768)")
print("historical restricted inertia counts: NOT REPRODUCED (generators and perturbations absent)")
print("\n=== EINSTEIN SECTOR TRACE AND NORMALIZATION ===")
x=sp.symbols('x'); cc=-sp.log(1-x)-4*sp.log(1-x/4)-6*sp.log(1-x/6)
series=sp.series(cc,x,0,4).removeO().expand(); print("constant-curvature expansion through x^3:",series)
check("Einstein linear/quadratic coefficients",series.coeff(x,1)==3 and series.coeff(x,2)==sp.Rational(17,24))
print("quadratic sector sum R^2+Ric^2+Riem^2 = GB+5 Ric^2")
print("constant curvature: Ric^2=R^2/4, Riem^2=R^2/6, quadratic sum=17R^2/12")
G=sp.symbols('G',positive=True); beta=G/(48*sp.pi); normalized=sp.simplify(3*beta/G**2)
print("ell_P^2=G, beta=G/(48*pi): ell_P^(-4)*(3 beta R) =",normalized,"* R")
check("Einstein-Hilbert normalization",normalized==1/(16*sp.pi*G))
for xv in [1e-2,1e-3,1e-4]:
 exact=float(cc.subs(x,xv)); approx=3*xv+17*xv*xv/24
 print(f"x=beta R={xv:.0e}: exact={exact:.16e}, through-order-two={approx:.16e}, residual={exact-approx:.3e}")
print("\n=== NEUTRINO CUT IDENTITIES AND SPEED LIMIT ===")
k=1.2; nleg=6; c=np.array([(ell+1)/np.sqrt((2*ell+1)*(2*ell+3)) for ell in range(nleg-1)])
H=np.diag(k*c,1)+np.diag(k*c,-1); u=np.zeros(nleg,complex); u[0]=1
P=np.outer(u,u.conj()); Q=np.eye(nleg)-P; C=H@P-P@H
EB=np.linalg.norm(P@H@Q,'fro')**2; qC=0.5*np.real(np.trace(C@C)); qmC=0.5*np.real(np.trace((-1j*C)@(-1j*C)))
variance=np.real(np.vdot(u,H@H@u)-np.vdot(u,H@u)**2)
print(f"c0^2={c[0]**2:.15f}, c1^2={c[1]**2:.15f}")
print(f"E_B={EB:.15f}, k^2/3={k*k/3:.15f}, half commutator norm^2={0.5*np.linalg.norm(C,'fro')**2:.15f}")
print(f"q([H,P])={qC:.15f}, q(-i[H,P])={qmC:.15f}, Var_u(H)={variance:.15f}")
check("neutrino cut identities",max(abs(EB-k*k/3),abs(EB-0.5*np.linalg.norm(C,'fro')**2),abs(qC+EB),abs(qmC-EB),abs(variance-EB))<2e-14)
for rates,label in [([0.0]+[-0.7]*(nleg-1),"single-rate"),([0.0,-0.7]+[-0.3]*(nleg-2),"two-rate")]:
 D=np.diag(np.array(rates,float)); L=-1j*H+D; comm=L@L.conj().T-L.conj().T@L
 link=np.sum((k*c)**2*np.diff(np.array(rates))**2); measured=np.linalg.norm(comm,'fro')**2/8
 print(f"{label} link sum: measured={measured:.15f}, formula={link:.15f}")
 check(f"{label} link identity",abs(measured-link)<2e-13)
 if label=="single-rate": check("single-rate kappa^2 k^2/3",abs(link-0.7**2*k*k/3)<2e-14)
 else: check("two-rate closed formula",abs(link-(k*k*0.7**2/3+4*k*k/15*(0.7-0.3)**2))<2e-14)
rng=np.random.default_rng(20261221); max_ratio=0.0; max_violation=-np.inf
for _ in range(200):
 nr=5; z=rng.normal(size=(nr,nr))+1j*rng.normal(size=(nr,nr)); hr=z+z.conj().T
 ur=np.zeros(nr,complex); ur[0]=1; qr=np.eye(nr)-np.outer(ur,ur.conj())
 vr=rng.normal(size=nr)+1j*rng.normal(size=nr); vr*=np.sqrt(rng.uniform(0.15,1.0))/np.linalg.norm(vr)
 ar=abs(np.vdot(ur,vr))**2; eb=np.linalg.norm(qr@hr@ur)**2; qv=qr@vr
 adot=2*np.imag(np.conj(np.vdot(ur,vr))*np.vdot(qr@hr@ur,qv)); rhs=4*eb*ar*(1-ar)
 ratio=adot*adot/rhs if rhs>1e-28 else 0.0; max_ratio=max(max_ratio,ratio); max_violation=max(max_violation,adot*adot-rhs)
print(f"200 fresh random Hermitian generators: maximum ratio={max_ratio:.6f}, maximum lhs-rhs={max_violation:.3e}")
check("random speed-limit bound",max_violation<2e-11)
print("historical random maximum 0.638720 is seed/generator dependent and does not transfer to this fresh sample")
mp.mp.dps=80
Hm=mp.zeros(nleg)
for ell in range(nleg-1):
 Hm[ell,ell+1]=mp.mpf(str(k*c[ell])); Hm[ell+1,ell]=Hm[ell,ell+1]
Qm=mp.eye(nleg); Qm[0,0]=0; um=mp.zeros(nleg,1); um[0]=1
t=mp.mpf('1e-8'); vm=mp.expm(t*(-1j*Hm-mp.mpf('0.7')*Qm))*um
A0=abs(vm[0])**2; hu=Hm*um; qv=Qm*vm
zprod=mp.conj(vm[0])*sum(mp.conj(hu[i])*qv[i] for i in range(nleg))
adot=2*mp.im(zprod); ratio=adot**2/(4*mp.mpf(str(EB))*A0*(1-A0))
norm=sum(abs(vi)**2 for vi in vm)
print("chain early-time 80-digit evaluation: t=1e-8, N="+mp.nstr(norm,25)+", A="+mp.nstr(A0,25)+", speed ratio="+mp.nstr(ratio,25))
check("chain early-time near saturation",abs(float(ratio)-1)<1e-6)
print("\n=== REPAIRED EXPONENT TABLE: DECIMAL RECOMPUTATION ===")
for name,soft,measured in [("touching",1.9868,1.9956),("crossing",1.0308,1.5093)]:
 predicted=1+soft/2; deviation=abs(measured-predicted)/predicted*100
 print(f"{name}: predicted={predicted:.4f}, measured={measured:.4f}, |deviation|={deviation:.9f}%")
print("crossing table prints 0.401%; displayed four-decimal inputs give 0.402533984%, plausibly hidden precision")
check("literal half-exponents",1.9868/2==0.9934 and abs(1.0308/2-0.5154)<1e-15)
print("raw integrated-distance grids absent, so exponents 1.9956 and 1.5093 are NOT independently regenerated")
print("\n=== SUMMARY ===")
print("counterexample: P(0,-1/10) is non-Hermitian yet its restricted metric is positive definite")
print("not reproducible from statements alone: historical restricted inertia eigenvalues; fixed-probe kappa wall; raw clock-fit exponents")
if failures:
 print("FAILED CHECKS:",failures); raise SystemExit(1)
print("ALL EXECUTED CHECKS PASSED")
print("script sha256:",hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
