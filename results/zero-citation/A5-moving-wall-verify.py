import sympy as s
z,w=s.symbols('z w')
y=s.symbols('y', real=True)
a=1+z*w
P=s.Matrix([[1,w],[z,z*w]])/a
assert s.simplify(P*P-P)==s.zeros(2)
assert s.simplify(s.trace(P))==1
Pz=s.simplify(P.diff(z)); Pw=s.simplify(P.diff(w))
assert s.simplify(s.trace(Pz*Pz))==0
assert s.simplify(s.trace(Pw*Pw))==0
assert s.simplify(s.trace(Pz*Pw)-1/a**2)==0
subs0={z:s.I*y,w:s.I*y**2}
Pz0=s.simplify(Pz.subs(subs0)); Pw0=s.simplify(Pw.subs(subs0))
Px=s.simplify(Pz0+Pw0)
Py=s.simplify(s.I*Pz0+2*s.I*y*Pw0)
a0=1-y**3
gxx=s.simplify(s.re(s.trace(Px*Px))/2)
gxy=s.simplify(s.re(s.trace(Px*Py))/2)
gyy=s.simplify(s.re(s.trace(Py*Py))/2)
assert s.simplify(gxx-1/a0**2)==0
assert s.simplify(gxy)==0
assert s.simplify(gyy+2*y/a0**2)==0
assert Py.subs(y,0)==s.Matrix([[0,0],[s.I,0]])
print('PASS: P^2=P and Tr(P)=1')
print('PASS: Tr(P_z^2)=Tr(P_w^2)=0 and Tr(P_zP_w)=(1+zw)^(-2)')
print('PASS: gxx=(1-y^3)^(-2), gxy=0, gyy=-2y(1-y^3)^(-2)')
print('PASS: P_y(0,0)=i E_21 != 0')
