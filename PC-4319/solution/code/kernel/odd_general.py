"""Odd-parity modes for symbolic l: h = 2 P dr.(*dY) + r^2 Q Lie_{*dY} Omega, *dY = sin(theta) Y'(theta) dphi (axisymmetric representative)."""
from modes_lib import *
L=sp.symbols('L'); P,Q,p=[sp.Function(n)(r) for n in ('P','Q','p')]; Y=sp.Function('Y')(th); dY=sp.diff(Y,th)
def reduceY(e):
    Y2=-sp.cos(th)/sp.sin(th)*dY-L*Y; Y3=sp.diff(Y2,th).subs(sp.diff(Y,th,2),Y2); Y4=sp.diff(Y3,th).subs(sp.diff(Y,th,2),Y2)
    return sp.simplify(sp.expand(e.subs(sp.diff(Y,th,4),Y4).subs(sp.diff(Y,th,3),Y3).subs(sp.diff(Y,th,2),Y2)))
S=sp.sin(th)*dY; W=sp.diff(S,th)-2*sp.cos(th)/sp.sin(th)*S     # (Lie_{*dY} Omega)_{theta phi}
h=sp.zeros(4,4); h[1,3]=h[3,1]=P*S; h[2,3]=h[3,2]=r**2*Q*W
E=dEin_plus(h); fp=sp.diff(f,r); Ph=P-r**2*sp.diff(Q,r)
Erp=(L-2)/(2*r**2)*Ph; Etp=(f*sp.diff(Ph,r)+fp*Ph)/2
T=sp.zeros(4,4); T[1,3]=T[3,1]=Erp*S; T[2,3]=T[3,2]=Etp*W
bad=[(i,j,reduceY(E[i,j]-T[i,j])) for i in R4 for j in range(i,4) if reduceY(E[i,j]-T[i,j])!=0]
print('odd-parity equations: E_r* = (L-2)/(2r^2) Phat, E_tf = (f Phat)\'/2, Phat = P - r^2 Q\' :', 'OK' if not bad else ('FAILED',bad))
K=lie([0,0,0,r**2*p*S]); G=sp.zeros(4,4); G[1,3]=G[3,1]=r**2*sp.diff(p,r)*S; G[2,3]=G[3,2]=r**2*p*W
print('odd gauge action P->P+r^2 p\', Q->Q+p :','OK' if all(reduceY(K[i,j]-G[i,j])==0 for i in R4 for j in R4) else 'FAILED')
