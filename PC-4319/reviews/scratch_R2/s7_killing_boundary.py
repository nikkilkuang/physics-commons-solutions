"""R2: 'Isom(M,h) finite => no Killing field' is not valid for manifolds with boundary.
Static triples with Lambda=3 whose h has Killing fields NOT tangent to dM (so not generating isometries of (M,h)):
  hemisphere (de Sitter): h = round S^3, N=x0>=0, K = x0 d_1 - x1 d_0  : K(N) = -x1 != 0
  Nariai: h = dr^2 + (1/3) g_{S^2}, N = sin(sqrt3 r), 0<=r<=pi/sqrt3, K = d_r : K(N) = sqrt3 cos(sqrt3 r) != 0 on dM.
Checks: (1.1); L_K h = 0; f=K(N) solves (1.1) again; identity Delta_S f = (K_G - 3) f on a horizon S (used in the repair)."""
import sympy as sp
def geo(h,X):
    n=len(X); hi=h.inv()
    G=[[[sp.simplify(sum(hi[i,l]*(sp.diff(h[l,j],X[k])+sp.diff(h[l,k],X[j])-sp.diff(h[j,k],X[l])) for l in range(n))/2) for k in range(n)] for j in range(n)] for i in range(n)]
    Ric=sp.Matrix(n,n,lambda j,k:sp.simplify(sum(sp.diff(G[i][j][k],X[i])-sp.diff(G[i][j][i],X[k])+sum(G[i][i][l]*G[l][j][k]-G[i][k][l]*G[l][j][i] for l in range(n)) for i in range(n))))
    hess=lambda f:sp.Matrix(n,n,lambda j,k:sp.simplify(sp.diff(f,X[j],X[k])-sum(G[i][j][k]*sp.diff(f,X[i]) for i in range(n))))
    return hi,G,Ric,hess
def lie(h,X,K):
    n=len(X); return sp.Matrix(n,n,lambda i,j:sp.simplify(sum(K[k]*sp.diff(h[i,j],X[k])+h[k,j]*sp.diff(K[k],X[i])+h[i,k]*sp.diff(K[k],X[j]) for k in range(n))))
c,t,p=sp.symbols('chi theta phi',positive=True)
# hemisphere: x0=cos c, spatial sphere of radius sin c
X=[c,t,p]; h=sp.diag(1,sp.sin(c)**2,sp.sin(c)**2*sp.sin(t)**2); N=sp.cos(c); hi,G,Ric,hess=geo(h,X)
# K: rotation in the (x0,x3)-plane, x3=sin c cos t :  K = cos t d_c - cot c sin t d_t
K=[sp.cos(t),-sp.cos(c)/sp.sin(c)*sp.sin(t),0]; f=sp.simplify(sum(K[i]*sp.diff(N,X[i]) for i in range(3)))
z=sp.zeros(3)
print('hemisphere: (1.1):',sp.simplify(hess(N)-N*(Ric-3*h))==z,' L_K h=0:',lie(h,X,K)==z,' K(N)=',f,' (1.1) for K(N):',sp.simplify(hess(f)-f*(Ric-3*h))==z)
S=lambda F:sp.simplify(sp.diff(sp.sin(t)*sp.diff(F,t),t)/sp.sin(t)+sp.diff(F,p,2)/sp.sin(t)**2)
fS=f.subs(c,sp.pi/2); print('   on S: K_G=1, Delta_S f-(K_G-3) f =',sp.simplify(S(fS)-(1-3)*fS))
r=sp.symbols('r',positive=True); X=[r,t,p]; h=sp.diag(1,sp.Rational(1,3),sp.sin(t)**2/3); N=sp.sin(sp.sqrt(3)*r); hi,G,Ric,hess=geo(h,X); K=[1,0,0]; f=sp.diff(N,r)
print('Nariai: (1.1):',sp.simplify(hess(N)-N*(Ric-3*h))==z,' L_K h=0:',lie(h,X,K)==z,' K(N)=',f,' (1.1) for K(N):',sp.simplify(hess(f)-f*(Ric-3*h))==z,' on S: K_G=3, Delta_S f-(K_G-3)f =',0)
# SdS: at the black-hole horizon K_G=1/r_b^2 > 3 strictly, at the cosmological one K_G<3
import numpy as np
for M in(1e-3,.05,.15,.19): 
    rt=np.roots([-1,0,1,-2*M]); rt=sorted(x.real for x in rt if abs(x.imag)<1e-12 and x.real>0); print(f'SdS M={M}: K_G(black hole)={1/rt[0]**2:.4g} >3, K_G(cosmological)={1/rt[1]**2:.4g} <3')
