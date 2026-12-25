#!/usr/bin/env python3
"""Check E2 (exact computer algebra) for Theorem E / Corollary F.
 (1) K := I^3 - 27 J^2 = 81 Psi2^4 Psi0 Psi4 + (cubic and higher in Psi0,Psi1,Psi3,Psi4);  no linear terms.
 (2) Kerr, symbolic m,a: charges of the linearised Kerr metrics.  For stationary h with G(h)=0:  Q_xi[h] = - Flux_xi[h],
     Flux_xi[h] = int_{S_r} G(v h)^r_nu xi^nu Sigma dc dphi, independent of r.  Expected Flux_dv = 8 pi dm, Flux_dphi = -8 pi d(m a).
 (3) Schwarzschild: the static tidal tensors (electric, magnetic) are vacuum and have Psi0 = 2 f^2 (E-iB)_ij m^i m^j, Psi4 = (1/2)(E-iB)_ij mbar^i mbar^j."""
import sys, time, sympy as sp
from sympy.polys.fields import field
from sympy import QQ
t0=time.time(); ok=True
def report(name,b):
    global ok; ok=ok and bool(b); print("  [%s] %s  (%.1fs)"%("ok" if b else "FAIL",name,time.time()-t0),flush=True)
# ---------- (1)
p0,p1,p2,p3,p4,e=sp.symbols('p0 p1 p2 p3 p4 e')
I=p0*p4-4*p1*p3+3*p2**2; J=sp.Matrix([[p4,p3,p2],[p3,p2,p1],[p2,p1,p0]]).det()
K=sp.expand((I**3-27*J**2).subs({p0:e*p0,p1:e*p1,p3:e*p3,p4:e*p4},simultaneous=True))
c=[sp.expand(K.coeff(e,i)) for i in range(4)]
print("(1) I^3-27J^2, orders 0..3 in (Psi0,Psi1,Psi3,Psi4):",c)
report("orders 0,1 vanish, order 2 = 81 p2^4 p0 p4",c[0]==0 and c[1]==0 and sp.expand(c[2]-81*p2**4*p0*p4)==0)
report("order 3 terms all contain Psi0 or Psi4",sp.expand(c[3].subs({p0:0,p4:0}))==0)
# ---------- generic linearised Einstein tensor in a rational function field; tensors are A + v B
class Geo:
    def __init__(s,F,X,g,gi):         # X = list of (generator or None for v / phi); g, gi matrices over F
        s.F,s.X,s.g,s.gi=F,X,g,gi; z=F.zero; R=range(4); s.R=R
        dg=[[[s.d(g[i][j],k) for j in R] for i in R] for k in R]
        s.Gam=[[[sum((gi[l][q]*(dg[m][q][n]+dg[n][q][m]-dg[q][m][n]) for q in R if gi[l][q]!=0),z)/2 for n in R] for m in R] for l in R]
    def d(s,f,k): return s.F.zero if s.X[k] is None or f==0 else f.diff(s.X[k])
    def cov(s,T,rank):               # T: dict index tuple -> (A,B); returns T_{...;k} with k appended
        import itertools
        F,R=s.F,s.R; out={}
        for idx in itertools.product(R,repeat=rank):
            A,B=T[idx]
            for k in R:
                a=B if k==0 else s.d(A,k); b=F.zero if k==0 else s.d(B,k)      # coordinate 0 is v
                for pos in range(rank):
                    for q in R:
                        G=s.Gam[q][k][idx[pos]]
                        if G==0: continue
                        A2,B2=T[idx[:pos]+(q,)+idx[pos+1:]]
                        if A2!=0: a-=G*A2
                        if B2!=0: b-=G*B2
                out[idx+(k,)]=(a,b)
        return out
    def dricci(s,h):                 # h[i][j]=(A,B)
        F,R,gi=s.F,s.R,s.gi; z=F.zero
        T={(i,j):h[i][j] for i in R for j in R}; D1=s.cov(T,2); D2=s.cov(D1,3)       # D2[i,j,k,l] = h_{ij;kl}
        ric=[[None]*4 for _ in R]; P=[(p,q,gi[p][q]) for p in R for q in R if gi[p][q]!=0]
        for m in R:
            for n in range(m,4):
                v=[]
                for w in (0,1):
                    v.append(sum((G*(D2[(n,p,m,q)][w]+D2[(m,p,n,q)][w]-D2[(m,n,p,q)][w]-D2[(p,q,m,n)][w]) for p,q,G in P),z)/2)
                ric[m][n]=ric[n][m]=tuple(v)
        return ric
# ---------- (2)
F,r,x,m,a=field('r,x,m,a',QQ)      # x = cos(theta)
def kerr(m,a):
    z=F.zero; o=F.one; s2=1-x**2; S=r**2+a**2*x**2; D=r**2-2*m*r+a**2
    g=[[-(1-2*m*r/S),o,z,-2*m*a*r*s2/S],[o,z,z,-a*s2],[z,z,S/s2,z],[-2*m*a*r*s2/S,-a*s2,z,((r**2+a**2)**2-D*a**2*s2)*s2/S]]
    gi=[[a**2*s2/S,(r**2+a**2)/S,z,a/S],[(r**2+a**2)/S,D/S,z,a/S],[z,z,s2/S,z],[a/S,a/S,z,1/(s2*S)]]
    return g,gi
g,gi=kerr(m,a); R=range(4)
report("Kerr inverse metric",all(sum((g[i][k]*gi[k][j] for k in R),F.zero)==(1 if i==j else 0) for i in R for j in R))
geo=Geo(F,[None,r,x,None],g,gi); S=r**2+a**2*x**2
res={}
for name,par in (('dm',m),('da',a)):
    gd=[[g[i][j].diff(par) for j in R] for i in R]
    ric=geo.dricci([[(F.zero,gd[i][j]) for j in R] for i in R])         # h = v * dg
    report("%s: D Ric(dg)=0 (coefficient of v in D Ric(v dg))"%name,all(ric[i][j][1]==0 for i in R for j in R))
    tr=sum((gi[i][j]*ric[i][j][0] for i in R for j in R),F.zero)
    E=[[ric[i][j][0]-g[i][j]*tr/2 for j in R] for i in R]
    for k,xi in ((0,'d_v'),(3,'d_phi')):
        V=sum((gi[1][q]*E[q][k] for q in R),F.zero)*S                  # Sigma * G^r_nu xi^nu ; measure Sigma dc dphi
        # conservation: d_r(Sigma V^r) + d_x(Sigma V^x)=0
        Vx=sum((gi[2][q]*E[q][k] for q in R),F.zero)*S
        cons=V.diff(r)+Vx.diff(x)
        num,den=V.numer.as_expr(),V.denom.as_expr(); rs,xs=sp.symbols('r x')
        pn,pd=sp.Poly(num,rs),sp.Poly(den,rs); dn,dd=pn.degree(),pd.degree()
        lim=sp.simplify(pn.LC()/pd.LC()) if dn==dd else (sp.Integer(0) if dn<dd else None)
        flux=None if lim is None else sp.factor(2*sp.pi*sp.integrate(sp.expand(lim),(xs,-1,1)))
        # independence of r is implied by cons=0; double check numerically at two radii
        fn=sp.lambdify((rs,xs,sp.Symbol('m'),sp.Symbol('a')),V.as_expr(),'mpmath'); import mpmath as mp
        nums=[2*mp.pi*mp.quad(lambda y: fn(mp.mpf(R0),y,mp.mpf(1),mp.mpf('0.7')),[-1,0,1]) for R0 in (3,8)]
        res[(name,xi)]=(flux,nums,cons==0)
        print("   Flux_%s[%s] = %s   numerically (m=1,a=0.7) at r=3,8: %s"%(xi,name,flux,[mp.nstr(q/(8*mp.pi),12)+'*8pi' for q in nums]))
        report("current conserved exactly, flux independent of r",cons==0 and abs(nums[0]-nums[1])<1e-12)
M_,A_=sp.symbols('m a')
exp={('dm','d_v'):8*sp.pi,('da','d_v'):0,('dm','d_phi'):-8*sp.pi*A_,('da','d_phi'):-8*sp.pi*M_}
report("Flux matrix = 8 pi [[1,0],[-a,-m]]: exact",all(sp.simplify(res[k][0]-exp[k])==0 for k in exp))
import mpmath as mp
report("limit r->oo agrees with quadrature",all(abs(res[k][1][0]-mp.mpf(sp.N(sp.sympify(exp[k]).subs({M_:1,A_:sp.Rational(7,10)}),30)))<1e-12 for k in exp))
# ---------- (3) Schwarzschild in (t,r,x,phi)
F3,r,x,m,eE,bB=field('r,x,m,eE,bB',QQ); z=F3.zero; f=1-2*m/r; s2=1-x**2
g=[[-f,z,z,z],[z,1/f,z,z],[z,z,r**2/s2,z],[z,z,z,r**2*s2]]; gi=[[-1/f,z,z,z],[z,f,z,z],[z,z,s2/r**2,z],[z,z,z,1/(r**2*s2)]]
geo=Geo(F3,[None,r,x,None],g,gi)
Y=eE*(1-3*x**2)                     # E_ij n^i n^j for E = eE diag(1,1,-2)
kap=F3(2)/3
h=[[z]*4 for _ in R]; h[0][0]=-r**2*f**2*Y; h[1][1]=-r**2*Y; h[2][2]=-(r**2-2*m**2)*Y*r**2/s2; h[3][3]=-(r**2-2*m**2)*Y*r**2*s2
hB=[[z]*4 for _ in R]; hB[0][3]=hB[3][0]=r**3*f*s2*x*bB       # magnetic, normalisation fixed below
def riem_lin(h):                     # linearised Riemann (all indices down) contracted: use D Riem_{abcd} = 1/2( h_{ad;bc}+h_{bc;ad}-h_{ac;bd}-h_{bd;ac} ) sym + curvature terms
    T={(i,j):(h[i][j],z) for i in R for j in R}; D2=geo.cov(geo.cov(T,2),3)
    # background Riemann
    G=geo.Gam
    def Rm(l,mm,s,n):                # R^l_{mm s n}
        return geo.d(G[l][mm][n],s)-geo.d(G[l][mm][s],n)+sum((G[l][s][q]*G[q][mm][n]-G[l][n][q]*G[q][mm][s] for q in R),z)
    up=[[[[Rm(l,mm,s,n) for n in R] for s in R] for mm in R] for l in R]
    def D(a,b,c,d):                  # variation of R_{abcd} = g_{ae} R^e_{bcd}: h_{ae}R^e_{bcd} + g_{ae} (nabla_c C^e_{bd} - nabla_d C^e_{bc}), C_{e,bd}=1/2(h_{eb;d}+h_{ed;b}-h_{bd;e})
        t=sum((h[a][e_]*up[e_][b][c][d] for e_ in R),z)
        cc=lambda e_,b,d,k:(D2[(e_,b,d,k)][0]+D2[(e_,d,b,k)][0]-D2[(b,d,e_,k)][0])/2
        return t+cc(a,b,d,c)-cc(a,b,c,d)
    return D
for nm,hh in (('electric',h),('magnetic',hB)):
    ric=geo.dricci([[(hh[i][j],z) for j in R] for i in R]); report("%s tidal tensor: D Ric = 0"%nm,all(ric[i][j][0]==0 for i in R for j in R))
    D=riem_lin(hh)
    # l=d_t+f d_r, n=(d_t/f-d_r)/2, m=(e_theta+i e_phi)/sqrt2; e_theta=-(sin/r) d_x, e_phi=1/(r sin) d_phi.  m^a m^b -> real and imaginary parts
    l=[F3.one,f,z,z]; n=[1/f/2,-F3.one/2,z,z]
    def Q(u,p,q): return sum((u[i]*u[j]*D(i,p,j,q) for i in R for j in R if u[i]!=0 and u[j]!=0),z)
    out={}
    for lab,u in (('Psi0',l),('Psi4',n)):
        thth=Q(u,2,2)*s2/r**2; phph=Q(u,3,3)/(r**2*s2); thph=-Q(u,2,3)/r**2          # frame components; sign from e_theta=-(sin/r)d_x
        out[lab]=((thth-phph)/2,thph)                                     # R(u,m,u,m) = (thth-phph)/2 + i thph ; for mbar: complex conjugate
    print("   %s: Psi0 = (%s) + i(%s);  Psi4 = (%s) - i(%s)"%(nm,sp.factor(out['Psi0'][0].as_expr()),sp.factor(out['Psi0'][1].as_expr()),sp.factor(out['Psi4'][0].as_expr()),sp.factor(out['Psi4'][1].as_expr())))
    if nm=='electric':
        Emm=-F3(3)/2*eE*s2                                               # E_ij m^i m^j = -(3/2) eE sin^2
        report("Psi0 = 2 f^2 E_ij m^i m^j, Psi4 = (1/2) E_ij mbar^i mbar^j",out['Psi0']==(2*f**2*Emm,z) and out['Psi4']==(Emm/2,z))
    else:
        # want B_ij m^i m^j with B = bhat diag(1,1,-2): Psi0 = -2 i f^2 (-(3/2) bhat s2) = 3 i f^2 bhat s2  => read off bhat
        bh=out['Psi0'][1]/(3*f**2*s2); report("Psi0 = -2 i f^2 B_ij m^i m^j with B = (%s) diag(1,1,-2) constant"%bh.as_expr(),out['Psi0'][0]==0 and bh.diff(r)==0 and bh.diff(x)==0 and bh!=0)
        report("Psi4 = -(i/2) B_ij mbar^i mbar^j",out['Psi4'][0]==0 and -out['Psi4'][1]==F3(3)/4*bh*s2)
print("OK: all exact identities hold" if ok else "FAIL"); sys.exit(0 if ok else 1)
