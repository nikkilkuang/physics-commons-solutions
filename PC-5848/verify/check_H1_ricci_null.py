#!/usr/bin/env python3
"""Check H1 (Lemma 11.2): retarded-time derivatives in Ric(e0,.) near scri+.
Coordinates (u,r,theta,phi), u=t_*, gbar=-du^2-2dudr+r^2 dOmega^2, e0=d_r/2, e1=d_u-d_r/2, e_a = r^-1 hat e_a.
Part A (exact, sympy): all ten components k are inserted into the linearised Ricci tensor at gbar.  The d_u-terms are exactly
     Ric(e0,e0) ~ (1/r) d_u k_00 ,     Ric(e0,e_a) ~ (1/2r)[ (r d_r+3) d_u k_0a - 2 hat e_a d_u k_00 ].
Part B (nonlinear, 150 digits): metrics with k_00=O(r^-p0), k_0a=O(r^-p1), all other components O(1/r), generic coefficients depending on
 (u,theta,phi).  After subtraction of these linear terms Ric(e0,e0) has order >= min(3,2p0,p0+2,2p1+1), Ric(e0,e_a) order >= min(3,p0+p1)."""
import sys, sympy as sp, mpmath as mp
from jets import *
ok=True
# ---------- Part A
u_,r_,th_,ph_=X=sp.symbols('u r theta phi',positive=True)
s=sp.sin(th_); g0=sp.Matrix([[-1,-1,0,0],[-1,0,0,0],[0,0,r_**2,0],[0,0,0,r_**2*s**2]]); gi=g0.inv(); R4=range(4)
Gam=[[[sum(gi[l,q]*(sp.diff(g0[q,m],X[n])+sp.diff(g0[q,n],X[m])-sp.diff(g0[m,n],X[q])) for q in R4)/2 for n in R4] for m in R4] for l in R4]
fr=[[0,sp.Rational(1,2),0,0],[1,-sp.Rational(1,2),0,0],[0,0,1/r_,0],[0,0,0,1/(r_*s)]]            # frame vectors
co=[[1,2,0,0],[1,0,0,0],[0,0,r_,0],[0,0,0,r_*s]]                                                   # dual coframe
def ricci_lin(h):
    D=[[[sp.diff(h[a,b],X[c])-sum(Gam[d][c][a]*h[d,b]+Gam[d][c][b]*h[a,d] for d in R4) for c in R4] for b in R4] for a in R4]
    dG=[[[sum(gi[l,q]*(D[q][n][m]+D[q][m][n]-D[m][n][q]) for q in R4)/2 for n in R4] for m in R4] for l in R4]
    cov=lambda l,a,b,c: sp.diff(dG[l][a][b],X[c])+sum(Gam[l][c][d]*dG[d][a][b]-Gam[d][c][a]*dG[l][d][b]-Gam[d][c][b]*dG[l][a][d] for d in R4)
    return lambda m,n: sum(cov(l,m,n,l)-cov(l,l,m,n) for l in R4)
def frame(R,i,j): return sp.expand(sum(fr[i][a]*fr[j][b]*R(a,b) for a in R4 for b in R4 if fr[i][a]!=0 and fr[j][b]!=0))
bad=0
for i in R4:
    for j in range(i,4):
        f=sp.Function('k')(*X); h=sp.zeros(4,4)
        for a in R4:
            for b in R4: h[a,b]=(co[i][a]*co[j][b]+(co[j][a]*co[i][b] if i!=j else 0))*f        # k = f e^i e^j (sym)
        R=ricci_lin(h); fu=sp.diff(f,u_)
        ex00=fu/r_ if (i,j)==(0,0) else 0
        exa={}
        for a in (2,3):
            ea=(sp.diff(fu,th_) if a==2 else sp.diff(fu,ph_)/s)
            exa[a]=(r_*sp.diff(fu,r_)+3*fu)/(2*r_) if (i,j)==(0,a) else (-ea/r_ if (i,j)==(0,0) else 0)
        def upart(e):       # terms containing a u-derivative of f
            e=sp.expand(sp.simplify(e)); return sum((t for t in sp.Add.make_args(e) if any(u_ in d.variables for d in t.atoms(sp.Derivative))),sp.Integer(0))
        for (m,ex) in ((0,ex00),(2,exa[2]),(3,exa[3])):
            d=sp.simplify(upart(frame(R,0,m))-ex); bad+=(d!=0)
            if d!=0: print("mismatch k_%d%d Ric_0%d"%(i,j,m),d)
print("Part A: d_u-terms of the linearised Ric(e0,e0), Ric(e0,e_a) for all 10 components:", "as stated" if bad==0 else "%d mismatches"%bad); ok&=bad==0
# ---------- Part B
mp.mp.dps=150; one=J(mp.mpf(1)); z=J(mp.mpf(0)); half=mp.mpf(1)/2
def run(p0,p1):
    out=[]
    for R0 in (mp.mpf(10)**24,mp.mpf(10)**32):
        u,r,th,ph=J.var(mp.mpf('0.37'),0),J.var(R0,1),J.var(mp.mpf('1.13'),2),J.var(mp.mpf('0.71'),3)
        def F(i,p):
            a,b,c,d=[mp.mpf(x)/7 for x in ((i*3)%5+1,(i*5)%7+2,(i*2)%3+1,(i*11)%6+1)]
            return (sin(u*b+c*i)*cos(th*c+ph)+cos(u*d)*sin(th*2+ph*(i%3)+a)+a/3)*r**(-mp.mpf(p))*half
        idx=[(0,0),(0,1),(0,2),(0,3),(1,1),(1,2),(1,3),(2,2),(2,3),(3,3)]; K=[[None]*4 for _ in R4]
        for q,(i,j) in enumerate(idx): K[i][j]=K[j][i]=F(q+1,p0 if (i,j)==(0,0) else p1 if (i,j) in ((0,2),(0,3)) else 1)
        eta=[[0,-half,0,0],[-half,0,0,0],[0,0,1,0],[0,0,0,1]]; c4=[[one,one*2,z,z],[one,z,z,z],[z,z,r,z],[z,z,z,r*sin(th)]]
        G=[[sum(((K[a][b]+eta[a][b])*c4[a][m]*c4[b][n] for a in R4 for b in R4),z) for n in R4] for m in R4]
        Rm,Gu,gin=riemann(G); f4=[[0,half,0,0],[1,-half,0,0],[0,0,1/R0,0],[0,0,0,1/(R0*mp.sin(th.v))]]
        ric=lambda i,j: mp.fsum([gin[p,q]*Rm[p][b][q][d]*f4[i][b]*f4[j][d] for p in R4 for q in R4 for b in R4 for d in R4])
        res=[ric(0,0)-K[0][0].g[0]/R0]
        for a in (2,3):
            dk=K[0][a]; e=K[0][0].h[0][2] if a==2 else K[0][0].h[0][3]/mp.sin(th.v)
            res.append(ric(0,a)-(R0*dk.h[0][1]+3*dk.g[0]-2*e)/(2*R0))
        out.append(res)
    return [-mp.log(abs(b/a))/mp.log(mp.mpf(10)**8) for a,b in zip(*out)]
for p0,p1 in ((mp.mpf('1.1'),mp.mpf('1.1')),(mp.mpf('1.2'),mp.mpf('1.1')),(mp.mpf('1.4'),mp.mpf('1.3')),(mp.mpf(2),mp.mpf('1.5')),(mp.mpf(2),mp.mpf(2))):
    o=run(p0,p1); c0=min(3,2*p0,p0+2,2*p1+1); c1=min(3,p0+p1)
    good=o[0]>c0-mp.mpf('0.02') and min(o[1:])>c1-mp.mpf('0.02'); ok&=bool(good)
    print("Part B: p0=%s p1=%s : orders of the rest  Ric_00: %s (claimed >= %s)   Ric_0a: %s, %s (claimed >= %s)  %s"%(mp.nstr(p0,3),mp.nstr(p1,3),mp.nstr(o[0],5),mp.nstr(c0,3),mp.nstr(o[1],5),mp.nstr(o[2],5),mp.nstr(c1,3),"ok" if good else "FAIL"))
print("ALL OK" if ok else "FAIL"); sys.exit(0 if ok else 1)
