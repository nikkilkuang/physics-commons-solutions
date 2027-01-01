"""Independent check of the explicit dyonic family against the full 5D field equations.
Uses only the 5D metric and field strength (no reduced ODE).  High precision numerical jets (mpmath Taylor) in x at random points.
ds5^2 = G(-r^2 dv^2 + 2 dv dr) + G dx^2/(x y) + lam_ij dphi^i dphi^j,  y=1-x
F5 = (sqrt3/2) [ e dr^dv + d(a_i) ^ dphi^i ]
lam11 = 4 y P1/G^2, lam22 = 4 x P2/G^2, lam12 = 12 x y (g2-E^2)(Gp x^2+Gm y^2-E x y)/G^2, g2=Gp Gm, E=e^2
a1 = 2 s y(2 Gp x - E y)/(e G), a2 = 2 s x (2 Gm y - E x)/(e G), s=sqrt(g2-E^2)
"""
import sympy as sp, mpmath as mp, random, sys
from itertools import permutations
from sympy.combinatorics.permutations import Permutation
mp.mp.dps=60
def fmax(v):                                # maximum; stops at nan and inf (Python's max ignores nan)
    v=list(v)
    if not v or not all(mp.isfinite(t) for t in v): raise SystemExit('FAILED: non-finite value')
    return max(v)
v,r,x,f1,f2=sp.symbols('v r x f1 f2'); X=[v,r,x,f1,f2]
Gp,Gm,e=sp.symbols('Gp Gm e',positive=True); E=e**2; y=1-x; g2=Gp*Gm
G=Gp*x**2+Gm*y**2+(4*g2/E-2*E)*x*y
P1=Gp**3*x**3+3*E*Gp**2*x**2*y+3*Gp*(3*g2-2*E**2)*x*y**2+E**3*y**3
P2=Gm**3*y**3+3*E*Gm**2*y**2*x+3*Gm*(3*g2-2*E**2)*y*x**2+E**3*x**3
l11=4*y*P1/G**2; l22=4*x*P2/G**2; l12=12*x*y*(g2-E**2)*(Gp*x**2+Gm*y**2-E*x*y)/G**2
s=sp.sqrt(g2-E**2)
a1=2*s*y*(2*Gp*x-E*y)/(e*G); a2=2*s*x*(2*Gm*y-E*x)/(e*G)
if len(sys.argv)>1 and sys.argv[1]=='perturb': l12=l12*(1+x/50)   # negative control
def tay(expr,x0,sub):
    f=sp.lambdify(x,expr.subs(sub),'mpmath'); c=mp.taylor(f,x0,2); return [c[0],c[1],2*c[2]]
sym=['G','l11','l12','l22','a1','a2']
def check(sub,x0,r0):
    J={k:tay(ex,x0,sub) for k,ex in zip(sym,[G,l11,l12,l22,a1,a2])}
    # represent each function by its 2-jet polynomial and differentiate exactly
    dx=x-x0
    fn={k:sp.Float(str(J[k][0]),60)+sp.Float(str(J[k][1]),60)*dx+sp.Float(str(J[k][2]),60)*dx**2/2 for k in sym}
    ev=float(e.subs(sub)); ev=sp.Float(str(mp.mpf(str(e.subs(sub).evalf(60)))),60)
    g=sp.zeros(5)
    g[0,0]=-r**2*fn['G']; g[0,1]=g[1,0]=fn['G']; g[2,2]=fn['G']/(x*(1-x))
    g[3,3]=fn['l11'];g[3,4]=g[4,3]=fn['l12'];g[4,4]=fn['l22']
    k=sp.sqrt(3)/2
    F=sp.zeros(5); F[1,0]=k*ev;F[0,1]=-k*ev
    for i,nm in ((3,'a1'),(4,'a2')): F[2,i]=k*sp.diff(fn[nm],x); F[i,2]=-F[2,i]
    pt={x:sp.Float(str(x0),60),r:sp.Float(str(r0),60)}
    N=lambda ex: mp.mpf(str(sp.N(ex.subs(pt),55))) if hasattr(ex,'subs') else mp.mpf(ex)
    g0=mp.matrix(5,5);dg=[[[mp.mpf(0)]*5 for _ in range(5)] for _ in range(5)]
    d2=[[[[mp.mpf(0)]*5 for _ in range(5)] for _ in range(5)] for _ in range(5)]
    for a in range(5):
        for b in range(5):
            g0[a,b]=N(g[a,b])
            if g[a,b]==0: continue
            for c in (1,2):
                dg[a][b][c]=N(sp.diff(g[a,b],X[c]))
                for d in (1,2): d2[a][b][c][d]=N(sp.diff(g[a,b],X[c],X[d]))
    gi=g0**-1
    R5=range(5)
    # Christoffel lower and derivatives
    Gl=[[[ (dg[a][b][c]+dg[a][c][b]-dg[b][c][a])/2 for c in R5] for b in R5] for a in R5]
    dGl=[[[[ (d2[a][b][c][d]+d2[a][c][b][d]-d2[b][c][a][d])/2 for d in R5] for c in R5] for b in R5] for a in R5]
    Gu=[[[ mp.fsum(gi[a,m]*Gl[m][b][c] for m in R5) for c in R5] for b in R5] for a in R5]
    # Riemann_{abcd} = d_c G_{a,bd}... use R_{abcd}=d_c Gl[a][b][d]-d_d Gl[a][b][c] + Gl[m][a][d]... 
    def Riem(a,b,c,d):
        t=dGl[a][b][d][c]-dGl[a][b][c][d]
        t+=mp.fsum(Gl[m][a][d]*Gu[m][b][c]-Gl[m][a][c]*Gu[m][b][d] for m in R5)
        return t
    Ric=mp.matrix(5,5)
    for b in R5:
        for d in R5:
            Ric[b,d]=mp.fsum(gi[a,c]*Riem(a,b,c,d) for a in R5 for c in R5)
    F0=mp.matrix(5,5)
    dF=[[[mp.mpf(0)]*5 for _ in R5] for _ in R5]
    for a in R5:
        for b in R5:
            if F[a,b]!=0:
                F0[a,b]=N(F[a,b])
                for c in (1,2): dF[a][b][c]=N(sp.diff(F[a,b],X[c]))
    FF=F0*gi*F0.T; F2=mp.fsum(gi[a,c]*gi[b,d]*F0[a,b]*F0[c,d] for a in R5 for b in R5 for c in R5 for d in R5)
    Emax=fmax(abs(Ric[a,b]-2*(FF[a,b]-g0[a,b]*F2/6)) for a in R5 for b in R5)
    scale=fmax(abs(Ric[a,b]) for a in R5 for b in R5)
    # Maxwell nabla^m F_{mn}
    def covF(m,n,c): return dF[m][n][c]-mp.fsum(Gu[q][c][m]*F0[q,n]+Gu[q][c][n]*F0[m,q] for q in R5)
    div=[mp.fsum(gi[c,m]*covF(m,n,c) for m in R5 for c in R5) for n in R5]
    divu=[mp.fsum(gi[n,q]*div[q] for q in R5) for n in R5]
    sq=mp.sqrt(abs(mp.det(g0)))
    res=[]
    for sg in (1,-1):
        mm=0
        for n in R5:
            t=mp.mpf(0)
            for p in permutations([i for i in R5 if i!=n]):
                t+=Permutation([n]+list(p)).signature()*F0[p[0],p[1]]*F0[p[2],p[3]]
            mm=fmax([mm,abs(divu[n]+sg*t/(2*mp.sqrt(3)*sq))])
        res.append(mm)
    return Emax,scale,res
rnd=random.Random(5); V_=[]
for case in range(3):
    gp=sp.Rational(rnd.randint(5,40),10); gm=sp.Rational(rnd.randint(5,40),10)
    e2=sp.sqrt(gp*gm)*sp.Rational(rnd.randint(10,95),100)
    sub={Gp:gp,Gm:gm,e:sp.sqrt(e2)}
    for x0 in (mp.mpf('0.13'),mp.mpf('0.71')):
        Em,sc,mx=check(sub,x0,mp.mpf('0.7')); V_.append(bool(Em<1e-45 and sc>.1 and mx[1]<1e-45 and mx[0]>.01))
        print('Gp,Gm,E/g=',gp,gm,mp.nstr(mp.mpf(str(sp.N(e2/sp.sqrt(gp*gm)))),4),'x=',x0,'| Einstein resid',mp.nstr(Em,3),'(Ricci scale',mp.nstr(sc,3)+') | Maxwell resid (two orientations)',[mp.nstr(q,3) for q in mx])
print('ALL OK (6 points; the opposite orientation fails, as it must)' if len(V_)==6 and all(V_) else 'FAILED'); raise SystemExit(0 if len(V_)==6 and all(V_) else 1)
