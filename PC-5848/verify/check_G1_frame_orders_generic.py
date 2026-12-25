#!/usr/bin/env python3
# Written by an independent reviewing agent during this run; pass criteria and file names adapted.
"""Check G1: Lemma 5.1 in the generality in which it is STATED: all k_mu nu = O(1/r) with generic (non-vacuum) coefficients depending on (u,theta,phi).
Second run: with a log r factor in every component."""
import mpmath as mp, sys
from jets import *
mp.mp.dps=60
ok=True
def run(withlog):
    global ok
    out=[]
    for R0 in (mp.mpf(10)**7,mp.mpf(10)**11):
        u,r,th,ph=J.var(mp.mpf('0.37'),0),J.var(R0,1),J.var(mp.mpf('1.13'),2),J.var(mp.mpf('0.71'),3)
        L=log(r) if withlog else J(mp.mpf(1))
        def F(i): 
            a,b,c,d=[mp.mpf(x)/7 for x in ((i*3)%5+1,(i*5)%7+2,(i*2)%3+1,(i*11)%6+1)]
            return (a/3+sin(u*b+c*i)*cos(th*c+ph)+cos(u*d)*sin(th*2+ph*(i%3)+a))*L/r*(mp.mpf(1)/2)
        idx=[(0,0),(0,1),(0,2),(0,3),(1,1),(1,2),(1,3),(2,2),(2,3),(3,3)]
        K=[[None]*4 for _ in range(4)]
        for q,(i,j) in enumerate(idx): K[i][j]=K[j][i]=F(q+1)
        # flat coframe th0=2dr+du, th1=du, th2=r dth, th3=r sin th dph
        co=[[J(mp.mpf(1)),J(mp.mpf(2)),J(mp.mpf(0)),J(mp.mpf(0))],[J(mp.mpf(1)),J(mp.mpf(0)),J(mp.mpf(0)),J(mp.mpf(0))],
            [J(mp.mpf(0)),J(mp.mpf(0)),r,J(mp.mpf(0))],[J(mp.mpf(0)),J(mp.mpf(0)),J(mp.mpf(0)),r*sin(th)]]
        eta=[[0,-mp.mpf(1)/2,0,0],[-mp.mpf(1)/2,0,0,0],[0,0,1,0],[0,0,0,1]]
        G=[[sum(((K[a][b]+eta[a][b])*co[a][m]*co[b][n] for a in range(4) for b in range(4)),J(mp.mpf(0))) for n in range(4)] for m in range(4)]
        fr=[[0,mp.mpf(1)/2,0,0],[1,-mp.mpf(1)/2,0,0],[0,0,1/r,0],[0,0,0,1/(r*sin(th))]]
        toc=lambda w:[sum((cx(w[a])*cx(fr[a][m]) for a in range(4)),J(mp.mpf(0))) for m in range(4)]
        l,n,m=[toc(w) for w in adapted(K)]
        Rm,Gu,gi=riemann(G)
        lv,nv,mv=[[x.v for x in w] for w in (l,n,m)]; mb=[mp.conj(x) for x in mv]
        # orthonormality test
        gv=lambda a,b: mp.fsum([G[i][j].v*a[i]*b[j] for i in range(4) for j in range(4)])
        chk=max(abs(gv(lv,lv)),abs(gv(nv,nv)),abs(gv(lv,nv)+1),abs(gv(mv,mb)-1),abs(gv(mv,mv)),abs(gv(lv,mv)),abs(gv(nv,mv)))
        P={'Psi0':contract(Rm,lv,mv,lv,mv),'Psi1':contract(Rm,lv,nv,lv,mv),'Psi2':contract(Rm,lv,mv,mb,nv),'Psi3':contract(Rm,lv,nv,mb,nv),'Psi4':contract(Rm,nv,mb,nv,mb)}
        def cov(X,Y,Z): # g(nabla_Y X, Z)
            s=mp.mpf(0)
            for a in range(4):
                w=mp.fsum([Y[b]*(X[a].g[b]+mp.fsum([Gu[a][b][c]*X[c].v for c in range(4)])) for b in range(4)])
                s+=w*mp.fsum([G[a][d].v*Z[d] for d in range(4)])
            return s
        P['kappa']=cov(l,lv,mv); P['sigma']=cov(l,mv,mv); P['tau']=cov(l,nv,mv); P['nu']=cov(n,nv,mb)
        P['gamma']=(cov(l,nv,nv)-cov(m,nv,mb))/2
        P['tetrad check']=chk; out.append(P)
    print("log factor:",withlog)
    claim=dict(Psi0=2,Psi1=2,Psi2=1,Psi3=1,Psi4=1,kappa=2,sigma=2,tau=1,nu=1,gamma=1)
    for q in claim:
        a=abs(out[0][q]);b=abs(out[1][q])
        ok&=bool(-mp.log(b/a)/mp.log(mp.mpf(10)**4)>claim[q]-(0.17 if withlog else 1e-3))
        ll=(mp.log(mp.log(mp.mpf(10)**11)/mp.log(mp.mpf(10)**7))/mp.log(mp.mpf(10)**4))
        print("  %-6s slope %s   claimed >= %d   (|value| r=1e7: %s)"%(q,mp.nstr(-mp.log(b/a)/mp.log(mp.mpf(10)**4),6),claim[q],mp.nstr(a,4)))
    print("  tetrad check",[mp.nstr(o['tetrad check'],3) for o in out], " one log power shifts slopes by",mp.nstr(-ll,3))
run(False); run(True)
print("ALL OK" if ok else "FAIL"); sys.exit(0 if ok else 1)
