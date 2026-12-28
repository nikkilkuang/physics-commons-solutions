"""Helper for check_master.py (Proposition 3.1(b)): first variation of the Riemann tensor of g_NH.

The perturbation functions a,b,c,h are replaced by jets a(x)=sum a_i (x-x0)^i/i!; w, x0, n are exact rationals.
point(w,x0,n) returns the linear forms S1=dR(l,e1,l,e1)-dR(l,e2,l,e2) and S2=2dR(l,e1,l,e2), times r^(2-n), in the
jet variables, computed from the four-dimensional metric (no use of the conformal-gauge equations)."""
import sympy as sp, sys, time
from sympy import Rational as Q
def point(w,x0,n,verbose=False):
    z=w**2; lam=3*(1-z)/(3+z); d=z*(1-z)/(3+z); E=-(lam-z); j=(3+z)/(3-z); k=2*w/j
    r,e=sp.symbols('r e')      # x=x0+e
    x=x0+e
    J={q:sp.symbols('%s0:4'%q) for q in 'abch'}
    fn={q:sum(J[q][i]*e**i/sp.factorial(i) for i in range(4)) for q in 'abch'}
    a,b,c,h=[fn[q] for q in 'abch']
    B=1+z*x**2; p0=(1-x**2)*(1+d*x**2); X0=j**2*p0/B; Y0x=2*w*j**2*p0/B**2; psi1=b+2*a
    alpha=(j*p0/X0**2)*((a-2*psi1)*Y0x+sp.diff(X0*h,e))/(n+1)
    A0=k*r; G0=E*B*r**2; rn=r**n; A1=alpha*r*rn
    g=sp.zeros(4); g[0,0]=-G0+X0*A0**2; g[0,1]=g[1,0]=-X0*A0; g[1,1]=X0; g[2,2]=B/(E*r**2); g[3,3]=B/p0
    H=sp.zeros(4); H[0,0]=G0*b*rn+X0*psi1*rn*A0**2+2*X0*A0*A1; H[0,1]=H[1,0]=-X0*psi1*rn*A0-X0*A1; H[1,1]=X0*psi1*rn
    H[2,2]=g[2,2]*(b+c)*rn; H[3,3]=g[3,3]*(b+c)*rn
    V=[None,None,r,e]; pt={r:1,e:0}; R4=range(4)
    D1=lambda f,i: sp.Integer(0) if i<2 else sp.diff(f,V[i])
    ev=lambda f: sp.expand(sp.sympify(f).subs(pt))
    g0=g.applyfunc(ev); gi=g0.inv()
    dg=[[[ev(D1(g[u,v],c_)) for c_ in R4] for v in R4] for u in R4]
    ddg=[[[[ev(D1(D1(g[u,v],c_),f)) for f in R4] for c_ in R4] for v in R4] for u in R4]
    H0=H.applyfunc(ev); dH=[[[ev(D1(H[u,v],c_)) for c_ in R4] for v in R4] for u in R4]
    ddH=[[[[ev(D1(D1(H[u,v],c_),f)) for f in R4] for c_ in R4] for v in R4] for u in R4]
    # full lowered Riemann: R_abcd = 1/2(g_ad,bc+g_bc,ad-g_ac,bd-g_bd,ac)+g_ef(G^e_bc G^f_ad - G^e_bd G^f_ac); first variation
    Gl=[[[(dg[q][u][v]+dg[q][v][u]-dg[u][v][q])/2 for v in R4] for u in R4] for q in R4]
    dGl=[[[(dH[q][u][v]+dH[q][v][u]-dH[u][v][q])/2 for v in R4] for u in R4] for q in R4]
    Gu=[[[sum(gi[p,q]*Gl[q][u][v] for q in R4) for v in R4] for u in R4] for p in R4]
    dgi=-gi*H0*gi
    def dR(a_,b_,c_,d_):
        t=(ddH[a_][d_][b_][c_]+ddH[b_][c_][a_][d_]-ddH[a_][c_][b_][d_]-ddH[b_][d_][a_][c_])/2
        for p in R4:
            t+=dGl[p][b_][c_]*Gu[p][a_][d_]+Gu[p][b_][c_]*dGl[p][a_][d_]-dGl[p][b_][d_]*Gu[p][a_][c_]-Gu[p][b_][d_]*dGl[p][a_][c_]
            for q in R4: t+=dgi[p,q]*(Gl[p][b_][c_]*Gl[q][a_][d_]-Gl[p][b_][d_]*Gl[q][a_][c_])
        return t
    l={0:1/E,2:sp.Integer(1),1:k/E}
    comp=lambda m1,m2: sum(l[a_]*l[c_]*dR(a_,m1,c_,m2) for a_ in l for c_ in l)
    B0=1+z*x0**2; p=(1-x0**2)*(1+d*x0**2)
    S1=sp.expand(comp(3,3)*p/B0-comp(1,1)*B0/(j**2*p)); S2=sp.expand(2*comp(3,1)/j)
    allj=[J[q][i] for q in 'abch' for i in range(4)]
    return [S1.coeff(v) for v in allj],[S2.coeff(v) for v in allj]
if __name__=='__main__':
    t0=time.time(); s1,s2=point(Q(9,10),Q(1,3),3); print(s1); print(s2); print(time.time()-t0)
