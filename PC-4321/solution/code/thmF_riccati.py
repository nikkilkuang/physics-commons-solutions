"""CAS check of (F5) in part F: for g = 2dv dr + g_ij(r,x) dy^i dy^j  (y=(v,x1,x2,x3), g(d_r,.)=dv):  d_r^2 g_ij = 1/2 (d_r g g^{-1} d_r g)_ij - 2 R(d_i,d_r,d_j,d_r),
with R_{abcd}=g_ae R^e_{bcd}, Ric_bd=R^a_{bad}.  Random polynomial metric, evaluated exactly at a rational point."""
import sympy as sp, random, itertools
random.seed(5)
v,r,a,b,c=X=sp.symbols('v r a b c'); pt={v:0,r:sp.Rational(1,3),a:sp.Rational(1,2),b:sp.Rational(-1,5),c:sp.Rational(2,7)}
P=lambda: sum(sp.Rational(random.randint(-5,5),7)*m for m in (1,r,a,b,c,r*a,r*b,r*c,r**2,r**2*a,r**3,a*b,a**2,b**2,c**2))
g=sp.zeros(5); g[0,1]=g[1,0]=1; idx=[0,2,3,4]
for i in idx:
    for j in idx:
        if i<=j: g[i,j]=g[j,i]=P()+(6 if i==j and i>0 else 0)
ev=lambda e: sp.Rational(sp.sympify(e).subs(pt))
G=g.applyfunc(ev); d1=[g.diff(x).applyfunc(ev) for x in X]; d2=[[g.diff(x,y).applyfunc(ev) for y in X] for x in X]; gi=G.inv(); R5=range(5)
T=lambda e,f,h:(d1[h][e,f]+d1[f][e,h]-d1[e][f,h])/2                        # Gamma_{e,fh}
dT=lambda e,f,h,k:(d2[k][h][e,f]+d2[k][f][e,h]-d2[k][e][f,h])/2
def Riem(e,f,h,k):                                                          # R_{efhk}
    return dT(e,f,k,h)-dT(e,f,h,k)+sum(gi[m,q]*(T(m,e,k)*T(q,f,h)-T(m,e,h)*T(q,f,k)) for m in R5 for q in R5)
# sanity of the Riemann formula: first Bianchi identity and pair symmetry
assert all(Riem(e,f,h,k)+Riem(e,h,k,f)+Riem(e,k,f,h)==0 and Riem(e,f,h,k)==Riem(h,k,e,f) for e,f,h,k in [(0,2,3,4),(1,2,3,4),(1,2,1,3),(0,1,2,3)])
M=d1[1]*gi*d1[1]/2
print('Riccati identity:',all(d2[1][1][i,j]==M[i,j]-2*Riem(i,1,j,1) for i in idx for j in idx))
