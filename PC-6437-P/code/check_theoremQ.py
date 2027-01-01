# Checks of algebraic identities used in Part C (Theorem Q). Runs in a few seconds.
#  (1) L(k) = d_i d_j k_ij - Lap tr k is the linearised scalar curvature at delta: R(delta + e k) = e L(k) + O(e^2)
#  (2) L(Lie derivative of delta) = 0;   (3) s = S - tr(S)/2 delta:  L(s) = div div S
#  (4) l L(k) is a divergence for affine l, so int l L(k) = 0 for compactly supported k
#  (5) conformal change: R(phi^4 g) = phi^-5 ( -8 Lap_g phi + R_g phi )
#  (6) (f + B/|x|)^4 delta is (1 + B f/|x'|)^4 delta' in the coordinates x' = f^2 x; its mass is 2 B f
import sympy as sp
x=sp.symbols('x1:4'); e=sp.symbols('e')
def scal_at(g,pt):
    """scalar curvature at a point, from the exact 2-jet of the metric"""
    n=3; r=range(n)
    G=g.subs(pt); D=[sp.diff(g,x[c]).subs(pt) for c in r]; DD=[[sp.diff(g,x[c],x[d]).subs(pt) for d in r] for c in r]
    I=G.inv(); I=I.applyfunc(sp.cancel); dI=[-I*D[c]*I for c in r]
    low=lambda i,j,k:(D[k][i,j]+D[j][i,k]-D[i][j,k])/2
    dlow=lambda c,i,j,k:(DD[c][k][i,j]+DD[c][j][i,k]-DD[c][i][j,k])/2
    Ga=[[[sum(I[i,l]*low(l,j,k) for l in r) for k in r] for j in r] for i in r]
    dGa=lambda c,i,j,k: sum(dI[c][i,l]*low(l,j,k)+I[i,l]*dlow(c,l,j,k) for l in r)
    R=0
    for j in r:
        for k in r:
            R+=I[j,k]*sum(dGa(i,i,j,k)-dGa(k,i,j,i)+sum(Ga[i][i][l]*Ga[l][j][k]-Ga[i][k][l]*Ga[l][j][i] for l in r) for i in r)
    return sp.cancel(sp.together(R))
def L(k): return sum(sp.diff(k[i,j],x[i],x[j]) for i in range(3) for j in range(3))-sum(sp.diff(sp.trace(k),x[i],2) for i in range(3))
p=[x[0]**2*x[1]+x[2]**3, x[0]*x[1]*x[2]-x[1]**3, x[2]**2*x[0]+x[1]**2, x[0]**3-x[1]*x[2]**2, x[0]**2*x[2]+x[1], x[2]**3*x[1]-x[0]**2]
k=sp.Matrix([[p[0],p[1],p[2]],[p[1],p[3],p[4]],[p[2],p[4],p[5]]])
pt={x[0]:sp.Rational(1,3),x[1]:sp.Rational(-2,5),x[2]:sp.Rational(1,7)}
res=[]
def report(name,ok): res.append(bool(ok)); print(name,'ok' if ok else 'FAILED',flush=True)
R=scal_at(sp.eye(3)+e*k,pt)
report('(1)',R.subs(e,0)==0 and sp.simplify(sp.diff(R,e).subs(e,0)-L(k).subs(pt))==0)
X=[x[0]**2*x[1]*x[2],x[1]**3+x[0]*x[2],x[2]**2*x[1]-x[0]**3]
LX=sp.Matrix(3,3,lambda i,j: sp.diff(X[i],x[j])+sp.diff(X[j],x[i]))
report('(2)',sp.expand(L(LX))==0)
s=k-sp.trace(k)/2*sp.eye(3)
report('(3)',sp.expand(L(s)-sum(sp.diff(k[i,j],x[i],x[j]) for i in range(3) for j in range(3)))==0)
c=sp.symbols('c0:4'); l=c[0]+sum(c[i+1]*x[i] for i in range(3)); tr=sp.trace(k)
W=[sum(l*sp.diff(k[i,j],x[j])-k[i,j]*sp.diff(l,x[j]) for j in range(3))-l*sp.diff(tr,x[i])+tr*sp.diff(l,x[i]) for i in range(3)]
report('(4)',sp.expand(l*L(k)-sum(sp.diff(W[i],x[i]) for i in range(3)))==0)
g=sp.Matrix([[1+x[0]**2,x[1]/4,0],[x[1]/4,1+x[1]*x[2]/3,x[0]/6],[0,x[0]/6,1+x[0]*x[1]/5]]); ph=1+x[0]*x[1]/7+x[2]**2/9
# Lap_g phi = g^ij (phi_ij - Gamma^k_ij phi_k) at the point
def lap_at(g,f,pt):
    r=range(3); I=g.subs(pt).inv(); D=[sp.diff(g,x[c]).subs(pt) for c in r]; df=[sp.diff(f,x[c]).subs(pt) for c in r]
    Ga=lambda i,j,k: sum(I[i,l]*(D[k][l,j]+D[j][l,k]-D[l][j,k])/2 for l in r)
    return sum(I[i,j]*(sp.diff(f,x[i],x[j]).subs(pt)-sum(Ga(m,i,j)*df[m] for m in r)) for i in r for j in r)
q=ph.subs(pt)
report('(5)',sp.simplify(scal_at(ph**4*g,pt)-(-8*lap_at(g,ph,pt)+scal_at(g,pt)*q)/q**5)==0)
t,f,B=sp.symbols('t f B',positive=True)
report('(6)',sp.simplify((f+B/t)/f-(1+B*f/(f**2*t)))==0)
print('ALL OK' if all(res) else 'SOME FAILED',len(res))
