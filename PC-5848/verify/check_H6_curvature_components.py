#!/usr/bin/env python3
"""Check H6 (Lemma 11.6, Step 3): the flat Bianchi equations along l = d_t + d_r for the trace-free part of a curvature-like tensor with small traces.
Let k be an arbitrary symmetric tensor on Minkowski space (NOT a solution of any equation), W = DRiem(k), tau_bd = eta^ac W_abcd, and let
W0 be the trace-free part of W.  Then d_[e W_ab]cd = 0, and with the components Psi_i of W0 in the flat tetrad l=d_t+d_r, n=(d_t-d_r)/2, m
   res_1 = D Psi_1 + (4/r) Psi_1 - (dbar - 4 alpha) Psi_0 ,   res_2 = D Psi_2 + (3/r) Psi_2 - (dbar - 2 alpha) Psi_1 ,
   res_3 = D Psi_3 + (2/r) Psi_3 -  dbar Psi_2 ,              res_4 = D Psi_4 + (1/r) Psi_4 - (dbar + 2 alpha) Psi_3 ,      alpha = -cot(theta)/(2 sqrt2 r)
(this is (11.15) before multiplication by r^(5-i)).  Claim: res_i is a combination of FIRST derivatives of the traces only, namely
   res_1 = J(l;l,m),  res_2 = J(mb;l,m),  res_3 = J(l;mb,n),  res_4 = -J(mb;n,mb)   (mb = complex conjugate of m), where
   J_bcd = d^a W0_abcd = (d_c tau_bd - d_d tau_bc)/2 - (eta_bd d_c tau - eta_bc d_d tau)/12 .
In particular the equations hold without source if tau=0.  Polynomials with integer coefficients are used for k; evaluation with 40 digits.
As a control the same residuals are formed with W instead of W0 (then they do not reduce to J), and for a vacuum field (tau=0)."""
import sys, random, sympy as sp, mpmath as mp
from jets import J, sqrt
mp.mp.dps=40; random.seed(7); R4=range(4); ok=True
X=sp.symbols('t x y z'); eta=[-1,1,1,1]
def rpoly(deg):
    return sum(random.randint(-4,4)*X[0]**a*X[1]**b*X[2]**c*X[3]**d for a in range(deg+1) for b in range(deg+1-a) for c in range(deg+1-a-b) for d in range(deg+1-a-b-c) if a+b+c+d>=2 and random.random()<.6)
def driem(h):
    d2=[[[[sp.diff(h[a][b],X[c],X[d]) for d in R4] for c in R4] for b in R4] for a in R4]
    return lambda a,b,c,d: (d2[a][d][b][c]+d2[b][c][a][d]-d2[b][d][a][c]-d2[a][c][b][d])/2
def polyJ(e,V):          # evaluate a polynomial at J-variables
    p=sp.Poly(e,*X); out=J(mp.mpf(0))
    pw=[[J(mp.mpf(1))] for _ in R4]
    for i in R4:
        for _ in range(8): pw[i].append(pw[i][-1]*V[i])
    for mon,c in p.terms(): out=out+pw[0][mon[0]]*pw[1][mon[1]]*pw[2][mon[2]]*pw[3][mon[3]]*mp.mpf(int(c))/1
    return out
def run(h,label,expect_vac=False):
    global ok
    Wf=driem(h); comp={}
    pt=[mp.mpf(random.randint(5,20))/7,mp.mpf(random.randint(3,20))/11,-mp.mpf(random.randint(3,20))/13,mp.mpf(random.randint(3,20))/9]
    V=[J.var(pt[i],i) for i in R4]
    W=[[[[None]*4 for _ in R4] for _ in R4] for _ in R4]; cache={}
    for a in R4:
        for b in R4:
            for c in R4:
                for d in R4:
                    e=sp.expand(2*Wf(a,b,c,d))                       # integer coefficients
                    if e not in cache: cache[e]=polyJ(e,V)*mp.mpf('0.5')
                    W[a][b][c][d]=cache[e]
    zero=J(mp.mpf(0)); S=lambda it: sum(it,zero)
    tau=[[S(W[a][b][a][d]*eta[a] for a in R4) for d in R4] for b in R4]; tr=S(tau[a][a]*eta[a] for a in R4)
    g=lambda a,b: eta[a] if a==b else 0
    C=[[[[W[a][b][c][d]-(tau[b][d]*g(a,c)-tau[b][c]*g(a,d)-tau[a][d]*g(b,c)+tau[a][c]*g(b,d))*mp.mpf('0.5')+tr*((g(a,c)*g(b,d)-g(a,d)*g(b,c))*mp.mpf(1)/6) for d in R4] for c in R4] for b in R4] for a in R4]
    tf=max(abs(S(C[a][b][a][d]*eta[a] for a in R4).v) for b in R4 for d in R4); size=max(abs(C[a][b][c][d].v) for a in R4 for b in R4 for c in R4 for d in R4)
    # tetrad
    x,y,z=V[1:]; rho=sqrt(x*x+y*y); r=sqrt(x*x+y*y+z*z); one=J(mp.mpf(1)); ct,st,cp,spn=z/r,rho/r,x/rho,y/rho
    er=[zero,st*cp,st*spn,ct]; eth=[zero,ct*cp,ct*spn,-st]; eph=[zero,-spn,cp,zero]; et=[one,zero,zero,zero]; rt=1/mp.sqrt(2)
    l=[et[i]+er[i] for i in R4]; n=[(et[i]-er[i])*mp.mpf('0.5') for i in R4]; m=[eth[i]*rt+eph[i]*mp.mpc(0,rt) for i in R4]; mb=[q.conj() for q in m]
    def psi(T):
        ctr=lambda A,B,Cc,Dd: S(T[a][b][c][d]*A[a]*B[b]*Cc[c]*Dd[d] for a in R4 for b in R4 for c in R4 for d in R4)
        return [ctr(l,m,l,m),ctr(l,n,l,m),ctr(l,m,mb,n),ctr(l,n,mb,n),ctr(n,mb,n,mb)]
    dirder=lambda v,f: mp.fsum([v[a].v*f.g[a] for a in R4]); R0=r.v; al=-(ct.v/st.v)/(2*mp.sqrt(2)*R0)
    def res(P): return [dirder(l,P[i])+(5-i)/R0*P[i].v-dirder(mb,P[i-1])+2*(3-i)*al*P[i-1].v for i in (1,2,3,4)]
    J3=lambda b,c,d: (tau[b][d].g[c]-tau[b][c].g[d])/2-(g(b,d)*tr.g[c]-g(b,c)*tr.g[d])/mp.mpf(12)
    con=lambda A,B,Cc: mp.fsum([J3(b,c,d)*A[b].v*B[c].v*Cc[d].v for b in R4 for c in R4 for d in R4])
    Js=[con(l,l,m),con(mb,l,m),con(l,mb,n),-con(mb,n,mb)]
    P=psi(C); rs=res(P); div=max(abs(mp.fsum([eta[a]*C[a][b][c][d].g[a] for a in R4])-J3(b,c,d)) for b in R4 for c in R4 for d in R4)
    err=[abs(rs[i]-Js[i]) for i in range(4)]; scale=max(max(abs(q) for q in rs),max(abs(p.v) for p in P)/R0)
    rw=res(psi(W)); ctrl=max(abs(rw[i]-Js[i]) for i in range(4))
    good=max(err)<scale*mp.mpf(10)**-30 and tf<size*mp.mpf(10)**-30 and div<scale*mp.mpf(10)**-30
    if expect_vac: good&=max(abs(q) for q in rs)<scale*mp.mpf(10)**-30
    else: good&=ctrl>scale*mp.mpf(10)**-6 and max(abs(q) for q in rs)>scale*mp.mpf(10)**-6
    ok&=bool(good)
    print("  %s: |res_i|="%label,[mp.nstr(abs(q),4) for q in rs],"; |res_i - J_i|<=%s ; trace of W0 %s ; d^a W0_abcd - J %s"%(mp.nstr(max(err),2),mp.nstr(tf,2),mp.nstr(div,2))+("" if expect_vac else " ; control with W: %s"%mp.nstr(ctrl,3)),"" if good else "FAIL")
print("residuals of the four equations along l for the trace-free part of DRiem(k):")
for q in range(3):
    h=[[None]*4 for _ in R4]
    for a in R4:
        for b in range(a,4): h[a][b]=h[b][a]=rpoly(4)
    run(h,"random k no. %d"%(q+1))
# vacuum: h_ij = d_i d_j f with harmonic, t-dependent f plus a TT plane-wave polynomial (tau=0)
u=X[0]-X[3]; v=X[0]-X[1]; h=[[sp.Integer(0)]*4 for _ in R4]
h[1][1]=u**4+3*u**3; h[2][2]=-h[1][1]; h[1][2]=h[2][1]=2*u**4-u**2; h[2][2]=h[2][2]+v**4; h[3][3]=-v**4; h[2][3]=h[3][2]=5*v**3
run(h,"vacuum field (two plane waves)",expect_vac=True)
print("ALL OK" if ok else "FAILED"); sys.exit(0 if ok else 1)
