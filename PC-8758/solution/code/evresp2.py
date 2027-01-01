#!/usr/bin/env python3
"""slow term in the response to weak evaporation, static and dynamic (Step K5): R_P = ln P(ev)/P(pure), R_G = G(ev)-G(pure), G = ln tau + ln P/2; free of alpha and s_n.
 R = A + b k^q + i2 k^2 + e k^1.3 (prior SE) + i4 k^4 (prior S4) + K4 (c k^w + c4 k^4) + c' |n|-dependent random term d_n (16/L)^q (width by REML, separately for P and G)
 output: scan over q of chi2 (R_P, R_G, both), b_P, b_G, r = b_G/b_P.
 usage: evresp2.py D ev:pure kmax Lmin [x] [-se=.3] [-s4=.5] [-Lmax=] [-q=0.61,...]"""
import sys,numpy as np
sys.path.insert(0,'./src'); from dynfit import Dyn,A0
ar=[a for a in sys.argv[1:] if a[0]!='-']; op={a.split('=')[0]:a.split('=')[1] for a in sys.argv[1:] if a[0]=='-'}
D=int(ar[0]); ev,pu=ar[1].split(':'); km=float(ar[2]); Lmin=int(ar[3]); x=float(ar[4]) if len(ar)>4 else .5; SE=float(op.get('-se',.3)); S4=float(op.get('-s4',.5)); Lmax=int(op.get('-Lmax',999)); QS=[float(v) for v in op.get('-q','0.3,0.4,0.5,0.61,0.7,0.8,1.0,1.2,1.4,1.7').split(',')]
X=Dyn(D,[ev,pu],[L for L in (8,12,16,24,32,48,64,96,128,192) if Lmin<=L<=Lmax],x); no=X.no; W=2-2*A0[D]
for f in [v for v in op.get('-fake','').split(',') if v]: # forecast: size L with the errors of L=64 times a factor, for one model: model:L:factor
    m,l,g=f.split(':'); X.S[m,int(l)]=X.S[m,64]; X.y[m,int(l)]=X.y[m,64].copy(); X.e[m,int(l)]=X.e[m,64]*float(g)
SDS=tuple(float(v) for v in op['-sd'].split(',')) if '-sd' in op else (0,.001,.002,.004,.006,.009,.013,.02)
Ls=sorted({q[1] for q in X.S if (ev,q[1]) in X.S and (pu,q[1]) in X.S}); rows=[(L,i) for L in Ls for i in range(no) if 2*np.pi*np.sqrt(X.n2[i])/L<=km+1e-9 and all(np.isfinite(X.y[m,L][i]) and np.isfinite(X.y[m,L][no+i]) for m in (ev,pu))]
n=len(rows); io=np.array([r[1] for r in rows]); L=np.array([r[0] for r in rows],float); k=2*np.pi*np.sqrt(X.n2[io])/L; K4=X.K4[io]; I=np.concatenate([io,no+io]); same=np.tile(np.equal.outer(L,L),(2,2)); y=0; C=0
for m,s in ((ev,1),(pu,-1)):
    Y=np.concatenate([[X.y[m,l][i] for l,i in rows],[X.y[m,l][no+i] for l,i in rows]]); e=np.concatenate([[X.e[m,l][i] for l,i in rows],[X.e[m,l][no+i] for l,i in rows]]); y=y+s*Y; C=C+X.rho[np.ix_(I,I)]*np.outer(e,e)*same+np.diag((.05*e)**2)
T=np.block([[np.eye(n),np.zeros((n,n))],[.5*np.eye(n),np.eye(n)]]); y=T@y; C=T@C@T.T # P rows, G rows
def go(q,obs,sds=SDS):
    f=[(np.ones(n),0)]+([(k**q,0)] if q else [])+[(k**2,0),(k**1.3,SE),(k**4,S4),(K4*k**W,0),(K4*k**4,.5)]; F=np.array([a for a,_ in f]).T; pr=np.array([p for _,p in f]); J=[0,1] if obs=='PG' else [0] if obs=='P' else [1]; ix=np.concatenate([np.arange(n)+n*j for j in J]); Q=np.kron(np.eye(len(J)),F); p=np.tile(pr,len(J)); g=np.where(p>0,1/np.maximum(p,1e-9)**2,0); yy=y[ix]; CC=C[np.ix_(ix,ix)]; h=(16/L)**(q or 1.); Dn=np.equal.outer(io,io)*np.outer(h,h); b=None
    for sP in (sds if 'P' in obs else (0,)):
        for sG in (sds if 'G' in obs else (0,)):
            s=[v for v,o in ((sP,'P'),(sG,'G')) if o in obs]; V=CC+np.kron(np.diag(np.square(s)),Dn); Vi=np.linalg.inv(V); M=Q.T@Vi@Q+np.diag(g); Mi=np.linalg.inv(M); c=Mi@(Q.T@Vi@yy); r=yy-Q@c; c2=r@Vi@r+(c**2*g).sum(); re=c2+np.linalg.slogdet(V)[1]+np.linalg.slogdet(M)[1]
            if b is None or re<b[0]: b=(re,c2,c,Mi,s)
    return b[0],b[1],b[2],b[3],b[4],len(yy)-int((p==0).sum()),len(f)
print(f'd={D} {ev} against {pu}, k <= {km}, L = {Ls}, C = {x}, {n} points each; priors: k^1.3 {SE}, k^4 {S4}')
z={o:go(0,o) for o in ('P','G')}; print('without slow term: '+', '.join(f'{o}: chi2 {v[1]:.1f}/{v[5]}, -2lnREML {v[0]:.1f}, sd {v[4]}' for o,v in z.items()))
print('| q | R_P: chi2, -2lnREML | b_P | R_G: chi2, -2lnREML | b_G | both: chi2, -2lnREML | b_P | b_G | r = b_G/b_P |\n|---|---|---|---|---|---|---|---|---|')
for q in QS:
    a=go(q,'P'); b=go(q,'G'); c=go(q,'PG'); nf=c[6]; bp,bg=c[2][1],c[2][1+nf]; vp,vg,cv=c[3][1,1],c[3][1+nf,1+nf],c[3][1,1+nf]; r=bg/bp; er=abs(r)*np.sqrt(max(0,vp/bp**2+vg/bg**2-2*cv/bp/bg)); f=lambda u,i=1: f'{u[2][i]:+.3f}({np.sqrt(u[3][i,i]):.3f})'
    print(f'| {q} | {a[1]:.1f}/{a[5]}, {a[0]:.1f} | {f(a)} | {b[1]:.1f}/{b[5]}, {b[0]:.1f} | {f(b)} | {c[1]:.1f}/{c[5]}, {c[0]:.1f} | {f(c)} | {f(c,1+nf)} | {r:+.2f}({er:.2f}) |',flush=True)
