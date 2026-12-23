import sympy as s
x1,x2,y1,y2,a,b,c,W=s.symbols('x1 x2 y1 y2 a b c W', real=True)
g=s.Matrix([[x1*x1-y1*y1,x1*x2-y1*y2],[x1*x2-y1*y2,x2*x2-y2*y2]])
assert s.factor(g.det()+(x1*y2-y1*x2)**2)==0
u1=s.Symbol('u1'); u2=s.Symbol('u2')
Q=s.Matrix([[u1*u1,u1*u2],[u1*u2,u2*u2]])
assert Q.det()==0
B=s.eye(2); H=s.diag(1,0)
V1=s.Matrix([[0,1],[1,0]]); V2=s.Matrix([[0,s.I],[s.I,0]])
P=s.diag(1,0); Pn=s.diag(0,1)
for V in (V1,V2):
    assert V.T*B==B*V
D1=P*V1*Pn+Pn*V1*P
D2=P*V2*Pn+Pn*V2*P
Qnum=s.Matrix(2,2,lambda i,j:s.trace(P*(D1,D2)[i]*(D1,D2)[j]))
gnum=s.Matrix(2,2,lambda i,j:s.re(s.trace((D1,D2)[i]*(D1,D2)[j]))/2)
assert Qnum==s.Matrix([[1,s.I],[s.I,-1]])
assert gnum==s.diag(1,-1)
assert Qnum.det()==0 and gnum.det()==-1
q=b+s.I*W/2
Qh=s.Matrix([[a,q],[s.conjugate(q),c]])
assert s.expand(Qh.det()-(a*c-b*b-W*W/4))==0
z1,z2=s.symbols('z1 z2')
z=s.Matrix([z1,z2])
completed=a*s.Abs(z1+q*z2/a)**2+(c-s.Abs(q)**2/a)*s.Abs(z2)**2
for av,bv,cv,wv,z1v,z2v in [(2,3,5,4,1+2j,-2+1j),(1,-2,7,-3,2-1j,3+4j)]:
    qv=bv+1j*wv/2
    zv=[z1v,z2v]
    direct=av*abs(z1v)**2+cv*abs(z2v)**2+qv*z1v.conjugate()*z2v+qv.conjugate()*z2v.conjugate()*z1v
    completed_num=av*abs(z1v+qv*z2v/av)**2+(cv-abs(qv)**2/av)*abs(z2v)**2
    assert abs(direct-completed_num)<1e-12
print('PASS: determinant identities, explicit reciprocal two-level realization, and proxy completion of square')
print('Q =', Qnum, '; g =', gnum, '; det(Q), det(g) =', Qnum.det(), gnum.det())
