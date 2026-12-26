"""CHECK (computer algebra): spherically symmetric Einstein-scalar equations Ric=2 dphi x dphi (4 pi G=1) in Bondi coordinates
   ds^2=-e^{2nu}du^2-2e^{nu+lam}du dr+r^2 dOmega^2,  g=e^{nu+lam}, gb=e^{nu-lam}
are equivalent (regular centre) to  (rr) (ln g)_r=r phi_r^2,  (thth) (r gb)_r=g,  (wave) 2(r phi)_{ur}-(gb (r phi)_r)_r+gb_r phi=0,
and the wave equation becomes Christodoulou's equation for h=(r phi)_r."""
import sympy as sp
u,r,th,ph=sp.symbols('u r theta varphi',positive=True); nu,la,f=[sp.Function(n)(u,r) for n in('nu','lam','phi')]; X=[u,r,th,ph]
G=sp.Matrix([[-sp.exp(2*nu),-sp.exp(nu+la),0,0],[-sp.exp(nu+la),0,0,0],[0,0,r**2,0],[0,0,0,r**2*sp.sin(th)**2]]); Gi=G.inv().applyfunc(sp.simplify)
Ga=[[[sp.simplify(sum(Gi[a,d]*(sp.diff(G[d,b],X[c])+sp.diff(G[d,c],X[b])-sp.diff(G[b,c],X[d])) for d in range(4))/2) for c in range(4)] for b in range(4)] for a in range(4)]
def ric(b,c): return sp.simplify(sum(sp.diff(Ga[a][b][c],X[a])-sp.diff(Ga[a][b][a],X[c])+sum(Ga[a][a][d]*Ga[d][b][c]-Ga[a][c][d]*Ga[d][b][a] for d in range(4)) for a in range(4)))
E={(b,c):sp.simplify(ric(b,c)-2*sp.diff(f,X[b])*sp.diff(f,X[c])) for b,c in((0,0),(0,1),(1,1),(2,2))}
g,gb=sp.exp(nu+la),sp.exp(nu-la); C1=sp.diff(nu+la,r)-r*sp.diff(f,r)**2; C2=sp.diff(r*gb,r)-g
print('E_rr - (2/r)C1 =',sp.simplify(E[1,1]-2/r*C1)); print('E_thth + C2/g =',sp.simplify(E[2,2]+C2/g))
sq=sp.exp(nu+la)*r**2; wave=sp.expand(sum(sp.diff(sq*Gi[a,b]*sp.diff(f,X[b]),X[a]) for a in(0,1) for b in(0,1)))
W=2*sp.diff(r*f,u,r)-sp.diff(gb*sp.diff(r*f,r),r)+sp.diff(gb,r)*f; print('sqrt(-g) box phi + r W =',sp.simplify(wave+r*W))
hb=f; h=sp.diff(r*f,r); Ch=sp.diff(h,u)-gb/2*sp.diff(h,r)-(g-gb)*(h-hb)/(2*r); print('2*Christodoulou - W - (h-hb)/r*C2 =',sp.simplify(2*Ch-W-(h-hb)/r*C2))
# remaining equations: with C1=C2=W=0 the ur-equation holds identically and r^2-weighted uu-equation is constant in r (regular centre => 0)
def reduce(e):
    """eliminate lam_r (C1), nu_r (C2) and phi_ur (W) and their derivatives"""
    s1=sp.solve([sp.Eq(C1,0),sp.Eq(sp.expand(C2/gb),0)],[sp.diff(nu,r),sp.diff(la,r)],dict=True)[0]; nr,lr=s1[sp.diff(nu,r)],s1[sp.diff(la,r)]
    fur=sp.solve(W,sp.diff(f,u,r))[0]
    for _ in range(4):
        rep={}
        for d in e.atoms(sp.Derivative):
            v=list(d.variables); b=d.expr
            if b in(nu,la) and r in v: v.remove(r); rep[d]=sp.diff(nr if b==nu else lr,*v) if v else (nr if b==nu else lr)
            elif b==f and r in v and u in v: v.remove(r); v.remove(u); rep[d]=sp.diff(fur,*v) if v else fur
        if not rep: break
        e=sp.simplify(e.subs(rep,simultaneous=True).doit())
    return sp.simplify(e)
print('E_ur modulo (C1,C2,W) =',reduce(E[0,1])); Euu=E[0,0]; 
print('d/dr( r^2 E_uu ) modulo constraints =',reduce(sp.diff(r**2*Euu,r)),'  (contracted Bianchi identity; r^2 E_uu constant in r, hence 0 by regularity at r=0)')
