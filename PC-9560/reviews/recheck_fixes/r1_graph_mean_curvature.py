"""r1: the exact formula printed before (4.14) in Section 4.5,
      W H[v] = -Lap_{g_d} v + H_d + W^{-2} [A_d(Dv,Dv) + Hess_{g_d} v(Dv,Dv)],   W^2 = 1+|dv|^2 ,  metric dd^2 + g_d, graph d = v(x), upward normal.
H[v] is computed here in a way that does not use a divergence:  H = |DPhi|^{-1} (g^{ij} - n^i n^j) (Hess_g Phi)_{ij},  Phi = d - v(x)  (trace of the second fundamental form),
with the Christoffel symbols of the 3-metric; random polynomial metrics, exact rational arithmetic, also at points of translated graphs (d different from v(x)).
Second part: sign of the dependence on H_d: change A_d at the point by s*g_d/2 (so H_d changes by s) and read off d(W H)/ds; it must be 1 + |Dv|^2/(2 W^2) > 0.
"""
import sympy as sp, random, sys
from sympy import Rational as Q
random.seed(20261230)
x,y,d=sp.symbols('x y d'); X=[x,y,d]
def rnd(deg,scale,vars_=(x,y,d)):
    e=0
    from itertools import product
    for p in product(range(deg+1),repeat=len(vars_)):
        if sum(p)<=deg:
            m=1
            for a,b in zip(vars_,p): m*=a**b
            e+=Q(random.randint(-9,9),scale)*m
    return e
ok=True
def lhs_rhs(g11,g12,g22,v,pt):
    G=sp.Matrix([[g11,g12,0],[g12,g22,0],[0,0,1]]); ev=lambda e: sp.Rational(sp.sympify(e).subs(pt))
    Gv=G.applyfunc(ev); Gi=Gv.inv(); dG=[[[ev(sp.diff(G[i,j],X[k])) for k in range(3)] for j in range(3)] for i in range(3)]
    Gam=[[[sum(Gi[k,l]*(dG[l][i][j]+dG[l][j][i]-dG[i][j][l]) for l in range(3))/2 for j in range(3)] for i in range(3)] for k in range(3)]
    Phi=d-v; dP=[ev(sp.diff(Phi,a)) for a in X]; H2=sp.Matrix(3,3,lambda i,j: ev(sp.diff(Phi,X[i],X[j]))-sum(Gam[k][i][j]*dP[k] for k in range(3)))
    up=[sum(Gi[i,j]*dP[j] for j in range(3)) for i in range(3)]; N2=sum(up[i]*dP[i] for i in range(3))
    # W*H = |DPhi| * H = (g^{ij} - up^i up^j/N2) Hess_ij
    WH=sum((Gi[i,j]-up[i]*up[j]/N2)*H2[i,j] for i in range(3) for j in range(3))
    # right side: 2d objects at height d
    gi=Gi[:2,:2]; A=sp.Matrix(2,2,lambda a,b: dG[a][b][2]/2); Hd=(gi*A).trace()
    dv=[ev(sp.diff(v,a)) for a in (x,y)]; Dv=[sum(gi[a,b]*dv[b] for b in range(2)) for a in range(2)]; W2=1+sum(Dv[a]*dv[a] for a in range(2))
    gam2=[[[sum(gi[k,l]*(dG[l][i][j]+dG[l][j][i]-dG[i][j][l]) for l in range(2))/2 for j in range(2)] for i in range(2)] for k in range(2)]
    hv=sp.Matrix(2,2,lambda a,b: ev(sp.diff(v,X[a],X[b]))-sum(gam2[c][a][b]*dv[c] for c in range(2)))
    q=lambda T: sum(T[a,b]*Dv[a]*Dv[b] for a in range(2) for b in range(2))
    return WH, -(gi*hv).trace()+Hd+(q(A)+q(hv))/W2, W2
for trial in range(6):
    g11,g22,g12=1+rnd(3,40),1+rnd(3,40),rnd(3,40); v=rnd(3,15,(x,y))
    pt={x:Q(random.randint(-5,5),10),y:Q(random.randint(-5,5),10),d:Q(random.randint(0,5),10)}
    if trial%2==0: pt[d]=v.subs(pt)          # a point of the graph itself
    a,b,W2=lhs_rhs(g11,g12,g22,v,pt); good=(a==b); ok&=good
    # sign: add s*(d-d0)*g_d(d0)... changes A_d by s g/2 at the point only
    s=Q(1,7); d0=pt[d]; f=1+s*(d-d0); a2,_,_=lhs_rhs(g11*f,g12*f,g22*f,v,pt); slope=(a2-a)/s; pred=1+(W2-1)/(2*W2); g2=(slope==pred and slope>0); ok&=g2
    print(f'trial {trial}: residual {a-b}   d(WH)/dH_d = {float(slope):.6f} (= 1+|Dv|^2/(2W^2))  {"ok" if good and g2 else "FAIL"}')
print('ALL PASS' if ok else 'FAILURE'); sys.exit(0 if ok else 1)
