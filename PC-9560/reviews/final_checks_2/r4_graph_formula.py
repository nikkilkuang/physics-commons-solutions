"""Independent check of the formula for the mean curvature of a graph d = v(x) in the metric dd^2+gamma_d (Section 4.5, before (4.14)):
  W H[v] = -Lap_{gamma_d} v + H_d + W^{-2}[A_d(grad v,grad v) + Hess_{gamma_d} v(grad v,grad v)],   A_d = (1/2) d_d gamma_d, all at height d = v(x).
H[v] is computed as the divergence of the unit field grad(Phi)/|grad(Phi)|, Phi = d - v(x), directly in 3D with sympy at random rational points."""
import sympy as sp, random
random.seed(11)
x,y,d=sp.symbols('x y d',real=True); X=(x,y,d)
def rp(): return sp.Rational(random.randint(-9,9),random.randint(11,29))
ok=True
for trial in range(3):
    g11=1+rp()*x+rp()*y+rp()*d+rp()*x*d+rp()*d**2; g22=1+rp()*x+rp()*y+rp()*d+rp()*y*d+rp()*d**2; g12=rp()*x+rp()*y+rp()*d+rp()*x*y
    ga=sp.Matrix([[g11,g12],[g12,g22]]); gi=ga.inv(); G=sp.diag(1,1,1); G[0:2,0:2]=ga; Gi=G.inv(); rt=sp.sqrt(ga.det())
    v=rp()*x+rp()*y+rp()*x**2+rp()*x*y+rp()*y**2+rp()*x**3
    Phi=d-v; gr=Gi*sp.Matrix([sp.diff(Phi,q) for q in X]); W2=1+(sp.Matrix([[sp.diff(v,x),sp.diff(v,y)]])*gi*sp.Matrix([sp.diff(v,x),sp.diff(v,y)]))[0]
    n=gr/sp.sqrt(W2); H=sum(sp.diff(rt*n[i],X[i]) for i in range(3))/rt
    A=sp.diff(ga,d)/2; Hd=(gi*A).trace(); dv=sp.Matrix([sp.diff(v,x),sp.diff(v,y)]); up=gi*dv
    Gam=[[[sum(gi[k,l]*(sp.diff(ga[l,i],(x,y)[j])+sp.diff(ga[l,j],(x,y)[i])-sp.diff(ga[i,j],(x,y)[l])) for l in range(2))/2 for j in range(2)] for i in range(2)] for k in range(2)]
    Hs=sp.Matrix(2,2,lambda i,j: sp.diff(v,(x,y)[i],(x,y)[j])-sum(Gam[k][i][j]*dv[k] for k in range(2)))
    lap=(gi*Hs).trace(); rhs=-lap+Hd+((up.T*A*up)[0]+(up.T*Hs*up)[0])/W2
    for _ in range(2):
        pt={x:rp(),y:rp()}; dd=v.subs(pt); s={**pt,d:dd}
        a=sp.N((sp.sqrt(W2)*H).subs(s),30); b=sp.N(rhs.subs(s),30); good=abs(a-b)<1e-22; ok&=bool(good); print(trial,sp.N(a,12),sp.N(b,12),good)
print("ALL OK" if ok else "FAIL"); assert ok
