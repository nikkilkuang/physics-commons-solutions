#!/usr/bin/env python3
"""Slow isotropic term calibrated with relaxation times (Step K5).
 Data: ln P_n and ln tau_n (C(tau)=x) of the low modes, pure models and the same models with weak evaporation (rsos_dyn.c, rsos_evdyn.c).
 ln P = 2 alpha l + A_m + s_n + ..., ln tau = (2-alpha) l + A'_m + s'_n + ... (alpha + z = 2 exact), l = ln(L/16); correction terms per model and observable:
   k^p (slow, free), k^2 (free), k^4 (prior .05), k^w (prior PW, default .1), K4 k^w (free), K4 k^4 (.3), with -qh also K4^2 k^2w, K6 k^4 (.3); d_n (16/L)^w random, width by REML.
 G = ln tau + ln P/2 - 2 l: slow amplitude bG = bT + bP/2. One slow operator: bG_m = r bP_m with the same r in all models.
 Output: bP, bG for each model with alpha free; differences evaporation - pure and r; then alpha, r with the constraint bG = r bP.
 usage: calib.py D models Lmin kmax p [x] [-qh] [-pw=.1] [-Lmax=..] [-ref=alpha]    models e.g. 0,1,0e5,1e5"""
import sys,numpy as np
from scipy.optimize import minimize
sys.path.insert(0,'./src'); from dynfit import Dyn,A0
ar=[a for a in sys.argv[1:] if a[0]!='-']; op={a.split('=')[0]:(a.split('=')+[''])[1] for a in sys.argv[1:] if a[0]=='-'}
D=int(ar[0]); ms=ar[1].split(','); Lmin=int(ar[2]); km=float(ar[3]); p=float(ar[4]); x=float(ar[5]) if len(ar)>5 else .5; Lmax=int(op.get('-Lmax',999)); PW=float(op.get('-pw',.1)); ref=float(op.get('-ref',{2:.3869,3:.3135,4:.2537,5:.232,6:.197}[D]))
X=Dyn(D,ms,[L for L in (8,12,16,24,32,48,64,96,128,192) if Lmin<=L<=Lmax],x); no=X.no
for f in [v for v in op.get('-fake','').split(',') if v]: # forecast: model:L:factor, errors of L=64 times a factor
    m,l,g=f.split(':'); X.S[m,int(l)]=X.S[m,64]; X.y[m,int(l)]=X.y[m,64].copy(); X.e[m,int(l)]=X.e[m,64]*float(g)
SDS=tuple(float(v) for v in op['-sd'].split(',')) if '-sd' in op else (0,.0025,.005,.01,.02,.03,.05)
def build(al,p,km=km,use=None):
    rows=[(q,i) for q in sorted(X.S,key=lambda q:(ms.index(q[0]),q[1])) for i in range(no) if (use is None or q[0] in use) and 2*np.pi*np.sqrt(X.n2[i])/q[1]<=km+1e-9 and np.isfinite(X.y[q][i]) and np.isfinite(X.y[q][no+i]) and X.e[q][no+i]<.05]
    n=len(rows); io=np.array([r[1] for r in rows]); L=np.array([r[0][1] for r in rows],float); mi=np.array([ms.index(r[0][0]) for r in rows]); k=2*np.pi*np.sqrt(X.n2[io])/L; K4=X.K4[io]; K6=X.K6[io]; l=np.log(L/16); w=2-2*al
    y=np.concatenate([[X.y[q][i] for q,i in rows],[X.y[q][no+i] for q,i in rows]]); e=np.concatenate([[X.e[q][i] for q,i in rows],[X.e[q][no+i] for q,i in rows]]); I=np.concatenate([io,no+io]); same=np.array([[a[0]==b[0] for b in rows] for a in rows]); C=X.rho[np.ix_(I,I)]*np.outer(e,e)*np.tile(same,(2,2))+np.diag((.05*e)**2)
    T=[('bs',k**p,0),('i2',k**2,0),('i4',k**4,.05),('iw',k**w,PW),('cw',K4*k**w,0),('c4',K4*k**4,.3)]+([('q',K4**2*k**(2*w),.3),('h',K6*k**4,.3)] if '-qh' in op else [])
    if p==0: T=T[1:]
    cols=[np.concatenate([2*l,-l])]; nm=['alpha']; pr=[0]; y=y-np.concatenate([0*l,2*l]); z0=np.zeros(n)
    for j,o in enumerate('PT'):
        put=lambda v:np.concatenate([v,z0] if j==0 else [z0,v])
        for u in sorted(set(io)): cols.append(put(1.*(io==u))); nm.append(f's{o}{u}'); pr.append(0)
        for m in sorted(set(mi))[1:]: cols.append(put(1.*(mi==m))); nm.append(f'A{o}{ms[m]}'); pr.append(0)
        for t,f,s in T:
            for m in sorted(set(mi)): cols.append(put(f*(mi==m))); nm.append(f'{t}{o}[{ms[m]}]'); pr.append(s)
    f=(16/L)**w; Dn=np.kron(np.eye(2),np.equal.outer(io,io)*np.outer(f,f)); return y,C,np.array(cols).T,np.array(pr,float),nm,Dn
def solve(al,p,km=km,use=None,sds=SDS,fix=None):
    y,C,Q,pr,nm,Dn=build(al,p,km,use); g=np.where(pr>0,1/np.maximum(pr,1e-9)**2,0); 
    if fix is not None: y=y-Q[:,0]*fix; Q=Q[:,1:]; g=g[1:]; pr=pr[1:]; nm=nm[1:]
    b=None
    for sd in sds:
        V=C+sd**2*Dn; Vi=np.linalg.inv(V); F=Q.T@Vi@Q+np.diag(g); Fi=np.linalg.inv(F); q=Fi@(Q.T@Vi@y); r=y-Q@q; c2=r@Vi@r+(q**2*g).sum(); re=c2+np.linalg.slogdet(V)[1]+np.linalg.slogdet(F)[1]
        if b is None or re<b[0]: b=(re,c2,q,Fi,sd)
    return dict(c2=b[1],p=b[2],C=b[3],sd=b[4],nm=nm,n=len(y),nd=len(y)-int((pr==0).sum()))
def free(p,**k):
    al=A0[D]
    for _ in range(5): o=solve(al,p,**k); a=float(np.clip(o['p'][0],.05,.45)); d=abs(a-al); al=a; 
    return o
if __name__=='__main__':
    print(f"d={D} models {ms} L={sorted({q[1] for q in X.S})} (>= {Lmin}), k <= {km}, slow exponent {p}, C = {x}, prior of k^w {PW}{', higher cubic terms' if '-qh' in op else ''}")
    print('units per model and size: '+'; '.join(f"{q[0]} L={q[1]} {X.S[q]['units']:.0f}" for q in sorted(X.S,key=lambda q:(ms.index(q[0]),q[1]))))
    o0=free(0); print(f"without slow term: alpha = {o0['p'][0]:.4f}({np.sqrt(o0['C'][0,0]):.4f}), chi2 {o0['c2']:.1f}/{o0['nd']}, sd {o0['sd']}")
    o=free(p); nm=o['nm']; P=o['p']; C=o['C']; ix={a:i for i,a in enumerate(nm)}
    print(f"slow term free in P and tau: alpha = {P[0]:.4f}({np.sqrt(C[0,0]):.4f}), chi2 {o['c2']:.1f}/{o['nd']}, sd {o['sd']}")
    M=[m for m in ms if f'bsP[{m}]' in ix]; J=np.zeros((1+2*len(M),len(P))); J[0,0]=1
    for j,m in enumerate(M): J[1+j,ix[f'bsP[{m}]']]=1; J[1+len(M)+j,ix[f'bsT[{m}]']]=1; J[1+len(M)+j,ix[f'bsP[{m}]']]=.5
    v=J@P; V=J@C@J.T; e=np.sqrt(np.diag(V)); nM=len(M)
    print('| model | bP | bG |\n|---|---|---|'); [print(f'| {m} | {v[1+j]:+.3f}({e[1+j]:.3f}) | {v[1+nM+j]:+.3f}({e[1+nM+j]:.3f}) |') for j,m in enumerate(M)]
    pure=[m for m in M if 'e' not in m]; R=[]
    for m in M:
        if 'e' in m and m.split('e')[0] in M:
            a=M.index(m); b=M.index(m.split('e')[0]); H=np.zeros((2,len(v))); H[0,1+a]=1; H[0,1+b]=-1; H[1,1+nM+a]=1; H[1,1+nM+b]=-1; d=H@v; W=H@V@H.T; r=d[1]/d[0]; er=abs(r)*np.sqrt(W[1,1]/d[1]**2+W[0,0]/d[0]**2-2*W[0,1]/d[0]/d[1]); R.append((r,er)); print(f"evaporation {m} - {m.split('e')[0]}: dbP {d[0]:+.3f}({np.sqrt(W[0,0]):.3f}), dbG {d[1]:+.3f}({np.sqrt(W[1,1]):.3f}), r = {r:+.3f}({er:.3f})")
    if len(pure)>1:
        H=np.zeros((len(pure),len(v))); 
        for j,m in enumerate(pure): H[j,1+nM+M.index(m)]=1
        d=H@v; W=np.linalg.inv(H@V@H.T); s=W.sum(); print(f"mean bG of the pure models {(W@d).sum()/s:+.3f}({1/np.sqrt(s):.3f})")
    if len(M)>len(pure): # constraint bG = r bP
        Vi=np.linalg.inv(V)
        def prof(r,al=None):
            B=np.zeros((len(v),1+nM)); B[0,0]=1
            for j in range(nM): B[1+j,1+j]=1; B[1+nM+j,1+j]=r
            y=v.copy()
            if al is not None: y=y-B[:,0]*al; B=B[:,1:]
            F=B.T@Vi@B; q=np.linalg.solve(F,B.T@Vi@y); u=y-B@q; return u@Vi@u,q,np.linalg.inv(F)
        gr=np.concatenate([np.linspace(-6,6,2401)]); c=np.array([prof(r)[0] for r in gr]); i=c.argmin(); rb=gr[i]; ok=gr[c<c[i]+1]; q=prof(rb)[1]
        # alpha with r profiled: scan
        A=np.linspace(q[0]-.06,q[0]+.06,241); cA=np.array([min(prof(r,a)[0] for r in gr[::8]) for a in A]); oa=A[cA<cA.min()+1]
        print(f"one operator (bG = r bP, same r): r = {rb:+.3f} [{ok.min():+.2f}, {ok.max():+.2f}], alpha = {A[cA.argmin()]:.4f} [{oa.min():.4f}, {oa.max():.4f}], extra chi2 {c[i]:.1f} for {nM-1} constraints; bP: "+', '.join(f'{m} {q[1+j]:+.3f}({np.sqrt(prof(rb)[2][1+j,1+j]):.3f})' for j,m in enumerate(M)))
        print(f"  alpha = {ref} (published): chi2 increase {np.interp(ref,A,cA)-cA.min():.1f}"+(' (outside the scan)' if not A[0]<=ref<=A[-1] else ''))
