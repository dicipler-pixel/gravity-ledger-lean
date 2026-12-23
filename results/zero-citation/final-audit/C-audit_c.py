#!/usr/bin/env python3
"""Independent deterministic checks for the offset and neutrino-cut audit."""
import numpy as np
import sympy as sp

rng = np.random.default_rng(20261221)

def close(a, b, tol=2e-11):
    return np.max(np.abs(np.asarray(a) - np.asarray(b))) <= tol

def norm2(a):
    return float(np.vdot(a, a).real)

# Offset: general noncommuting Hermitian generator and rectangular accessible space.
n, m = 6, 3
X = rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n))
H = (X + X.conj().T)/2
P0 = np.diag([1., 1., 1., 0., 0., 0.]).astype(complex)
U0 = np.linalg.qr(rng.normal(size=(n,n)) + 1j*rng.normal(size=(n,n)))[0]
P = U0 @ P0 @ U0.conj().T
dP = -1j*(H@P-P@H)
E = np.zeros((n,m), complex)
for j in range(m):
    E[j,j] = 1
C = E.conj().T@P@E
dC = E.conj().T@dP@E
assert np.linalg.eigvalsh(C).min() > 0 and np.linalg.eigvalsh(C).max() < 1
S = float(np.trace(np.linalg.inv(C@(np.eye(m)-C))).real)
W = -np.linalg.inv(C@(np.eye(m)-C))
F = E@W@E.conj().T
T = P@F + F@P - 2*P@F@P
dtau = np.trace(W@dC).real
g = norm2(dP)/2
assert close(norm2(T), 2*S)
assert dtau**2 <= 4*g*S + 1e-10
assert close(dtau, np.trace(F@dP).real)
lam = -0.37
Hl = 1j*lam*(T@P-P@T)
assert close(Hl, Hl.conj().T)
assert close(-1j*(Hl@P-P@Hl), lam*T)
print(f"PASS offset norm/generator: |norm2(T)-2S|={abs(norm2(T)-2*S):.3e}; slack={4*g*S-dtau**2:.3e}")

# One accessible mode: exact defect with a nonzero phase derivative.
c, dc, phi, dphi = .3, .2, .7, -.41
r = c*(1-c)
b = np.sqrt(r)*np.exp(1j*phi)
db = ((1-2*c)*dc/(2*r) + 1j*dphi)*b
g1 = dc**2 + abs(db)**2
dtau1 = -dc/r
J = np.imag(np.conj(b)*db)
defect = 4*g1/r-dtau1**2
assert abs(defect-4*J**2/r**2) < 1e-12
# The same tangent with zero phase derivative is an equality tangent.
db0 = ((1-2*c)*dc/(2*r))*b
g0 = dc**2 + abs(db0)**2
assert abs(4*g0/r-dtau1**2) < 1e-12
print(f"PASS one-mode defect/equality: |defect-formula|={abs(defect-4*J**2/r**2):.3e}")

# Exact saturation construction, evaluated by independent matrix operations.
m, Omega, sigma, t = 2, .7, -1, .2
Jm = np.block([[np.zeros((m,m)),np.eye(m)],[np.eye(m),np.zeros((m,m))]])
Hm = Omega*Jm
P00 = .5*np.block([[np.eye(m),1j*sigma*np.eye(m)],[-1j*sigma*np.eye(m),np.eye(m)]])
Ut = np.cos(Omega*t)*np.eye(2*m)-1j*np.sin(Omega*t)*Jm
Pt = Ut@P00@Ut.conj().T
dPt = -1j*(Hm@Pt-Pt@Hm)
Em = np.vstack([np.eye(m),np.zeros((m,m))])
Cm = Em.conj().T@Pt@Em
dCm = Em.conj().T@dPt@Em
Sm = np.trace(np.linalg.inv(Cm@(np.eye(m)-Cm))).real
dtaum = np.trace((-np.linalg.inv(Cm@(np.eye(m)-Cm)))@dCm).real
gm = norm2(dPt)/2
assert close(Cm, .5*(1-sigma*np.sin(2*Omega*t))*np.eye(m))
assert abs(dtaum**2-4*gm*Sm)<1e-10
assert abs(gm-m*Omega**2)<1e-12
print(f"PASS saturation trajectory: |dot(tau)^2-4gS|={abs(dtaum**2-4*gm*Sm):.3e}")

# Entropy examples, differentiated symbolically.
y = sp.symbols('y')
p1 = (20+y)/(70+3*y); p2 = (50+2*y)/(70+3*y)
Ddiff = p1*sp.log(2*p1)+p2*sp.log(2*p2)
assert sp.simplify(sp.diff(Ddiff,y).subs(y,0)-sp.log(sp.Rational(2,5))/490) == 0
q1=p1.subs(y,0); q2=p2.subs(y,0)
f = p1*sp.log(p1/q1)+p2*sp.log(p2/q2)
assert sp.diff(f,y,2).subs(y,0) == sp.Rational(1,49000)
print("PASS entropy derivatives: different-reference coefficient and same-reference f''(0) exact")

# Cut orientation and all finite-rank identities on a self-adjoint matrix.
Z = rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
Hc = (Z+Z.conj().T)/2
u = np.zeros(4,complex); u[0]=1
Pc = np.outer(u,u.conj()); Qc=np.eye(4)-Pc
Bc=Qc@Hc@Pc; Cc=Hc@Pc-Pc@Hc
w=Qc@Hc@u
EB=norm2(Pc@Hc@Qc)
assert close(Bc,np.outer(w,u.conj()))
assert close(Pc@Hc@Qc,Bc.conj().T)
assert close(Cc,Bc-Bc.conj().T)
assert abs(EB-norm2(w))<1e-11
assert abs(norm2(Cc)-2*EB)<1e-11
assert abs(np.trace(Cc@Cc).real+2*EB)<1e-11
assert abs((np.vdot(u,Hc@Hc@u)-np.vdot(u,Hc@u)**2).real-EB)<1e-11
assert close(Pc@Cc@Qc,-Bc.conj().T) and close(Qc@Cc@Pc,Bc)
print(f"PASS cut identities/orientation: E_B={EB:.6f}")

# Link sum with nonzero imaginary diagonal, which must not contribute.
N=6
a=rng.normal(size=N-1); d=rng.normal(size=N)
A=np.zeros((N,N),complex)
for ell in range(N-1):
    A[ell,ell+1]=-1j*a[ell]; A[ell+1,ell]=-1j*a[ell]
A += np.diag(1j*rng.normal(size=N))
D=np.diag(d); L=A+D
lhs=norm2(L@L.conj().T-L.conj().T@L)/8
rhs=float(np.sum(a*a*np.diff(d)**2))
assert abs(lhs-rhs)<1e-11 and close(A+A.conj().T,0)
print(f"PASS link sum: |lhs-rhs|={abs(lhs-rhs):.3e}")

# Scalar-damping saturation and the operator-rate counterexample.
omega=.83; t=.31
Hs=np.array([[0,omega],[omega,0]],complex)
vs=np.array([np.cos(omega*t),-1j*np.sin(omega*t)])
dvs=-1j*Hs@vs
As=abs(vs[0])**2; dAs=2*np.real(np.conj(vs[0])*dvs[0])
assert abs(dAs**2-4*omega**2*As*(1-As))<1e-12
print(f"PASS population saturation: |lhs-rhs|={abs(dAs**2-4*omega**2*As*(1-As)):.3e}")
Gamma=np.array([[2,1],[1,1]],complex); Q=np.diag([0,1]); v0=np.ones(2,complex)/np.sqrt(2)
dv=-(Gamma@Q)@v0
assert close(dv,-v0)
dA0=2*np.real(np.conj(v0[0])*dv[0])
assert abs(dA0+1)<1e-12
print("PASS operator-rate counterexample: E_B=0, dot(A)=-1, so proposed 1<=0 fails")
# Negative-rate example at the displayed time, using its closed form independently.
tt=2*np.pi/np.sqrt(3)
expected=-np.exp(np.pi/np.sqrt(3))*np.array([1,0],complex)
M=np.array([[0,-1j],[-1j,1]],complex)
Mt=(M-.5*np.eye(2))
vt=np.exp(tt/2)*(np.cos(np.sqrt(3)*tt/2)*np.eye(2)+2/np.sqrt(3)*np.sin(np.sqrt(3)*tt/2)*Mt)@np.array([1,0],complex)
assert close(vt,expected)
print("PASS negative-rate counterexample closed form")
print("ALL DETERMINISTIC CHECKS PASSED")
