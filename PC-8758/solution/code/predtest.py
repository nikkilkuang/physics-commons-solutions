#!/usr/bin/env python3
"""test of the forecasts with the right covariance: every form is fitted to the sizes <= FITMAX (default: all sizes below LX), and ln P_n(LX) itself is predicted (not the ratio to a smaller size, which would share data with the fit).
 The data at LX are independent of the fit, so the variance of measured - predicted is the sum of the variance of the prediction (statistics, priors, random mode terms) and of the measurement.
 columns: z per model for the K4-free average over the orbits n2min <= |n|^2 <= n2max (weights as in predsave.py), chi^2 of both models together, and for all orbits with k <= kmax at LX: chi^2/number and the logarithm of
 the predictive density relative to form (a) (difference of ln p(new data | old data, form); positive = better forecast than form (a)).
 last row: the published alpha (with its error as prior) and one slow term k^0.5 with a free amplitude common to all models, on top of the terms of form (a).
 The numbers are also written to solution/tables/headline_pt_d{D}L{LX}.json (with FITMAX: ...f{FITMAX}.json).
 usage: predtest.py D models Lmin kmax LX n2min n2max ; env FITMAX"""
import sys,os,json,numpy as np
from math import factorial
sys.path.insert(0,'./src'); from gls import Data,Fit
D=int(sys.argv[1]); ms=sys.argv[2].split(','); Lm=int(sys.argv[3]); km=float(sys.argv[4]); LX,n1,n2=(int(v) for v in sys.argv[5:8])
SZ=[L for L in (8,12,16,24,32,48,64,96,128,192,256) if L<LX and L<=int(os.environ.get('FITMAX',10**6))]; X=Data(D,ms,SZ); R=X.select(kmax=km,Lmin=Lm); F=Fit(X,R); SD=(.005,.01,.015,.02,.03,.04,.05,.07,.1,.14)
def mult(o):
    c={}; [c.__setitem__(v,c.get(v,0)+1) for v in o]; r=factorial(D)
    for v in c.values(): r//=factorial(v)
    return r*2**sum(v>0 for v in o)
FO={'(a) k^2 + k^w (.1)':['i2','i4~.05','cw','c4~.3','iw~.1'],'k^2 + k^w free':['i2','i4~.05','cw','c4~.3','iw'],'(b) = (a) + k^1 (.3)':['i2','i4~.05','cw','c4~.3','iw~.1','i1~.3'],'(b2) = (a) + k^0.5 (.3)':['i2','i4~.05','cw','c4~.3','iw~.1','i0.5~.3'],
    'k^2 only':['i2','cw','c4~.3'],'k^w only':['iw','cw','c4~.3'],'k^1.6 only':['i1.6','cw','c4~.3'],'k^1.07 only':['i1.07','cw','c4~.3']}
Y=Data(D,ms,SZ+[LX]); ms=[m for m in ms if (m,LX) in Y.sets]; iu={int(v):j for j,v in enumerate(F.u)}; ox={o:i for i,o in enumerate(X.orbs)} # correlations between orbits averaged over all sizes, as in the main fits; only the errors come from the set at LX alone
rows=[] # (model, orbit index in X, position in set Y, k)
for m in ms:
    q=(m,LX)
    for j,i in enumerate(Y.idx[q]):
        o=Y.orbs[i]; k=2*np.pi*np.sqrt(Y.n2[i])/LX
        if o in ox and ox[o] in iu and k<=km+1e-9 and Y.e[q][j]<.05: rows.append((m,ox[o],j,k))
N=len(rows); y=np.array([Y.y[(r[0],LX)][r[2]] for r in rows]); C=np.zeros((N,N))
for m in ms:
    I=[i for i,r in enumerate(rows) if r[0]==m]; J=[rows[i][2] for i in I]; q=(m,LX); e=Y.e[q][J]; ii=Y.idx[q][J]; ev,U=np.linalg.eigh(Y.rho[np.ix_(ii,ii)]); C[np.ix_(I,I)]=((U*np.maximum(ev,.05))@U.T)*np.outer(e,e)
Wt=[]
for m in ms:
    I=[i for i,r in enumerate(rows) if r[0]==m and n1<=X.n2[r[1]]<=n2]; w=np.array([mult(X.orbs[rows[i][1]]) for i in I],float); K=X.K4[[rows[i][1] for i in I]]; w=w*(1-K*(w@K)/(w@K**2)); w/=w.sum(); v=np.zeros(N); v[I]=w; Wt.append(v)
Wt=np.array(Wt); print(f'd={D}: fit of L = {', '.join(str(int(v)) for v in sorted(set(F.L)))}, forecast of ln P_n at L={LX}; averages: {int((Wt[0]!=0).sum())} orbits with {n1} <= |n|^2 <= {n2}; all orbits: {N} values, k <= {km}')
print('| form | alpha of the fit | '+' | '.join(f'm={m}: 100 x (measured - predicted), z' for m in ms)+' | chi^2 of these averages | all orbits: chi^2/number | ln of the predictive density, relative to form (a) |'); print('|---|---|'+'---|'*len(ms)+'---|---|---|')
ref=None; KEY=['a','kwf','b','b2','k2','kw','k16','k107','pub']; OUT={}; PUB={4:(.2537,.0008),5:(.232,.007),6:(.197,.008),3:(.3135,.0015),2:(.3869,.0004)}
def pubfit(T,a0,s0): # alpha with a Gaussian prior a0 +- s0
    w=2-2*a0; Aw,nm,pr=F.assemble(T,w); pr[0]=s0; yw=F.Q@(F.y-2*a0*np.log(F.L/16)); F0=Aw.T@Aw; b0=Aw.T@yw; best=None
    for sd in SD:
        p,c,c2,reml=F.solve(Aw,F0,b0,float(yw@yw),pr,sd)
        if best is None or reml<best[1]: best=(p,reml,sd)
    p,_,sd=best; full=p.copy(); full[0]+=a0; j=nm.index('Mi0.5[all]'); return dict(alpha=full[0],err=0.0,w=w,sd=sd,full=full,pr=pr,b=p[j])
FO[f'published alpha {PUB[D][0]} +- {PUB[D][1]} with a common slow term']='pub'
for nm,T in FO.items():
    if T=='pub': T=FO['(a) k^2 + k^w (.1)']+['Mi0.5']; o=pubfit(T,*PUB[D]); nm+=f", b = {o['b']:+.3f}"
    else: o=F.run(T,sds=SD)
    A,names,pr=F.assemble(T,o['w']); pr=o['pr'] if 'b' in o else pr; npr=len(pr); g=np.concatenate([np.where(pr>0,1/np.where(pr>0,pr,1)**2,0),np.zeros(F.no),np.full(F.no,1/o['sd']**2)]); V=np.linalg.inv(A.T@A+np.diag(g)); er='' if 'b' in o else f"({o['err']*1e4:.0f})"
    G=np.zeros((N,len(g))); G[:,0]=2*np.log(LX/16); mo=np.array([r[0] for r in rows]); ix=np.array([r[1] for r in rows]); sv=(F.k,F.K4,F.K6); F.k,F.K4,F.K6=np.array([r[3] for r in rows]),X.K4[ix],X.K6[ix]
    for j,n in enumerate(names):
        if j==0: continue
        t,m=n[:-1].split('['); G[:,j]=F.basis(t[1:],o['w']) if m=='all' else (1.0 if t=='A' else F.basis(t,o['w']))*(mo==m)
    F.k,F.K4,F.K6=sv
    for a,i in enumerate(ix): G[a,npr+iu[i]]=1.0; G[a,npr+F.no+iu[i]]=(16/LX)**o['w']
    d=y-G@o['full']; S=G@V@G.T+C; a=Wt@d; Sa=Wt@S@Wt.T; ch=np.linalg.cholesky(S); u=np.linalg.solve(ch,d); lp=-.5*(u@u)-np.log(np.diag(ch)).sum(); ref=lp if ref is None else ref
    zz=a/np.sqrt(np.diag(Sa)); OUT[KEY[len(OUT)]]=dict(alpha=float(o['alpha']),chi2av=float(a@np.linalg.solve(Sa,a)),chi2=float(u@u),n=N,dlp=float(lp-ref),**{f'z{m}':float(z) for m,z in zip(ms,zz)},**{f'd{m}':float(100*v) for m,v in zip(ms,a)},**({'slow':float(o['b'])} if 'b' in o else {}))
    print(f"| {nm} | {o['alpha']:.4f}{er} | "+' | '.join(f'{100*v:+.2f}({100*np.sqrt(s):.2f}), {v/np.sqrt(s):+.1f}' for v,s in zip(a,np.diag(Sa)))+f' | {a@np.linalg.solve(Sa,a):.1f} for {len(a)} | {u@u:.0f}/{N} | {lp-ref:+.1f} |')
sx=os.environ.get('FITMAX'); json.dump(OUT,open(f"./solution/tables/headline_pt_d{D}L{LX}{'f'+sx if sx else ''}.json",'w'),indent=1)
