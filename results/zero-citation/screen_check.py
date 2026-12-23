#!/usr/bin/env python3
"""Independent numerical checks for the conditional spectral-screen equations."""
import hashlib
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

PI = np.pi
K = PI**2 / 6.0       # f0(t) ~ K*t; a_D = K*a_0
C = 1.0 / K           # t = C*A when A=a/a_0

def h(u):
    return 1.0 if u == 0.0 else u*np.exp(-u)/(-np.expm1(-u))

def f0(t):
    integral, _ = quad(h, 0.0, 1.0/t, epsabs=2e-13, epsrel=2e-13, limit=200)
    return t * integral

def screen_root(X):
    def F(A):
        return A*f0(C*A)-X
    lo = max(1e-300, X*1e-12)
    hi = max(1.0, X+1.0)
    while F(hi) < 0.0:
        hi *= 2.0
    return brentq(F, lo, hi, xtol=2e-14, rtol=2e-14)

print('constants: K=pi^2/6=%.15g, C=6/pi^2=%.15g' % (K,C))
print('table: X=a_N/a0, A=a/a0, RAR/a0, log10(A/RAR)')
for X in [1e-4,1e-2,0.1,1.0,10.0,100.0]:
    A=screen_root(X)
    R=X/(-np.expm1(-np.sqrt(X)))
    print('%.8g %.10g %.10g %+.10g' % (X,A,R,np.log10(A/R)))

Xs=np.geomspace(1e-4,1e4,801)
res=[]
for X in Xs:
    A=screen_root(float(X))
    R=X/(-np.expm1(-np.sqrt(X)))
    res.append(np.log10(A/R))
res=np.array(res)
i=np.argmax(np.abs(res))
print('grid max |residual|: index=%d X=%.10g residual=%.10g dex ratio=%.10g' %
      (i,Xs[i],res[i],10**res[i]))
print('grid residual min/max: %.10g %.10g' % (res.min(),res.max()))

def fm(m,t):
    u=(np.arange(1,m+1)-0.5)/(m*t)
    return np.mean(u*np.exp(-u)/(-np.expm1(-u)))
for m,t in [(10,0.01),(100,0.01),(100,0.001)]:
    print('finite ratio m=%d t=%g: fm/f0=%.10g, mt=%g' % (m,t,fm(m,t)/f0(t),m*t))

# Exact constants and scale conversions, using SI defining constants.
hbar=1.054571817e-34
c=299792458.0
kB=1.380649e-23
a0=1.2e-10
aD=K*a0
offset=aD/4
TD=hbar*aD/(2*np.pi*c*kB)
print('a0=1.2e-10: aD=%.12g offset=%.12g T_D=%.12g K' % (aD,offset,TD))
# High-t expansion checked at several t by comparison with its two displayed terms.
for t in [10.0,100.0,1000.0]:
    approx=1-1/(4*t)+1/(36*t**2)
    print('high-t t=%g f0=%.15g expansion=%.15g difference=%.3g' %
          (t,f0(t),approx,f0(t)-approx))

with open(__file__,'rb') as fh:
    print('script sha256:',hashlib.sha256(fh.read()).hexdigest())
