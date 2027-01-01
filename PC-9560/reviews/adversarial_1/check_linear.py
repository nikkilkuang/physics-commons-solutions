# Independent check of (1.1)-(1.4), (2.1)-(2.2) via k'', (1.2) and the flux identity (1.3).
import sympy as sp, random
random.seed(5)
y=sp.symbols('y1:4',real=True); t=sp.symbols('t')
def L(h): 
    tr=sum(h[i,i] for i in range(3))
    return sp.expand(sum(sp.diff(h[i,j],y[i],y[j]) for i in range(3) for j in range(3))-sum(sp.diff(tr,v,2) for v in y))
def Dop(k):
    tr=sum(k[i,i] for i in range(3))
    return [sp.simplify(sum(sp.diff(k[i,j],y[j]) for j in range(3))-sp.diff(tr,y[i])) for i in range(3)]
rnd=lambda:sp.Rational(random.randint(-5,5),random.randint(1,4))
# (1.1)
f=sum(rnd()*y[0]**a*y[1]**b*y[2]**c for a in range(4) for b in range(4-a) for c in range(4-a-b))
df=sp.Matrix([sp.diff(f,v) for v in y]); H=sp.hessian(f,y)
print("(1.1):",sp.expand(L(df*df.T)-(H.trace()**2-(H*H).trace())), [sp.expand(e) for e in Dop(H)])
# (1.2): curvature of 3D from Ricci; g2=-(1/3)R_{ikjl}y^k y^l ; R_ijkl from Ricci in 3D
Ric=sp.zeros(3)
for i in range(3):
    for j in range(i,3): Ric[i,j]=Ric[j,i]=rnd()
Sc=Ric.trace(); d=sp.eye(3)
def Rm(i,j,k,l): # sectional curvature convention R_{ijij}>0 on sphere
    return (d[i,k]*Ric[j,l]+d[j,l]*Ric[i,k]-d[i,l]*Ric[j,k]-d[j,k]*Ric[i,l]-Sc/2*(d[i,k]*d[j,l]-d[i,l]*d[j,k]))
g2=sp.Matrix(3,3,lambda i,j:-sp.Rational(1,3)*sum(Rm(i,k,j,l)*y[k]*y[l] for k in range(3) for l in range(3)))
print("Ric check:",all(sum(Rm(i,k,j,k) for k in range(3))==Ric[i,j] for i in range(3) for j in range(3)))
print("(1.2) L(g2)-R:",sp.expand(L(g2)-Sc))
# (1.3): mean curvature of spheres in metric delta+t h by the level set formula
s=sp.sqrt(sum(v**2 for v in y)); n=[v/s for v in y]
h=sp.zeros(3)
for i in range(3):
    for j in range(i,3): h[i,j]=h[j,i]=sum(rnd()*y[0]**a*y[1]**b*y[2]**c for a in range(3) for b in range(3-a) for c in range(3-a-b))
# linearised: H'_h = d/dt [ (1/sqrt g) d_i( sqrt g g^{ij} n_j /|n|_g ) ]
trh=h.trace(); hn=[sum(h[i,j]*n[j] for j in range(3)) for i in range(3)]; hnn=sum(hn[i]*n[i] for i in range(3))
divn=sum(sp.diff(n[i],y[i]) for i in range(3))
Hp=sum(sp.diff(trh/2,y[i])*n[i] for i in range(3))+sum(sp.diff(-hn[i]+hnn*n[i]/2,y[i]) for i in range(3))
flux=sum(sum(sp.diff(h[i,j],y[j]) for j in range(3))*n[i] for i in range(3))-sum(sp.diff(trh,y[i])*n[i] for i in range(3))
IIh=(trh-hnn)/s
expr=sp.lambdify(y,flux+2*Hp+IIh,'numpy')
import numpy as np
x,w=np.polynomial.legendre.leggauss(16); ph=np.arange(32)*2*np.pi/32
tot=0;ab=0
for xi,wi in zip(x,w):
    for p in ph:
        st=np.sqrt(1-xi**2); v=expr(1.3*st*np.cos(p),1.3*st*np.sin(p),1.3*xi); tot+=wi*v; ab+=wi*abs(v)
print("(1.3) integral / abs:",tot/ab)
# (1.4)
u=sum(rnd()*y[0]**a*y[1]**b*y[2]**c for a in range(3) for b in range(3-a) for c in range(3-a-b))/s**2
N=sp.Matrix(n)
lhs=L(u*N*N.T)
rad=lambda F:sum(sp.diff(F,y[i])*n[i] for i in range(3))
lapS=s**2*(sum(sp.diff(u,v,2) for v in y)-rad(rad(u))-2*rad(u)/s)
rhs=2*rad(s*u)/s**2-lapS/s**2
pt={y[0]:sp.Rational(3,7),y[1]:sp.Rational(-5,4),y[2]:sp.Rational(2,3)}
print("(1.4):",sp.N((lhs-rhs).subs(pt),20))
# k'' family and its D: generic A(s), Phi' = 4 pi s^2 8 pi z b
S=sp.symbols('S',positive=True)
al=sp.Matrix([rnd() for _ in range(3)]); b=sp.Matrix([rnd() for _ in range(3)])
z=1/(1+S**2); A=al*sp.exp(-S)+b*sp.sin(S)
Phi=8*sp.pi*b*(sp.Rational(7,5)+4*sp.pi*sp.integrate(z*S**2,S))
B=(A+3*Phi/(4*sp.pi*S**2))/2; C=4*sp.pi*S*z*b+B+A/2+S*sp.diff(A,S)/2
As,Bs,Cs=[M.subs(S,s) for M in (A,B,C)]
BT=Bs-(Bs.dot(N))*N
kk=(Cs.dot(N))*N*N.T+BT*N.T+N*BT.T+(As.dot(N))/2*(sp.eye(3)-N*N.T)
tr=kk.trace()
Dk=[sum(sp.diff(kk[i,j],y[j]) for j in range(3))-sp.diff(tr,y[i]) for i in range(3)]
print("D(k'')-8 pi zeta b:",[sp.N((Dk[i]-8*sp.pi*z.subs(S,s)*b[i]).subs(pt),15) for i in range(3)])
# final inequality in Case 1
e=sp.symbols('e',positive=True)
q=sp.expand((1-e/8)*((1-e/8)*(1-e/16)-e/32)-(1-5*e/8))
print("Case 1 margin:",sp.factor(q), "min on (0,1/4]:",min(float(q.subs(e,sp.Rational(k,400))) for k in range(1,101)))
