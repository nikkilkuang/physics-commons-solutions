#!/usr/bin/env python3
"""alpha(D) with the isotropic correction taken from dimensions where alpha is known; the change of the correction is split into a part common to both models and a part in which they differ.
 Step 1, reference dimension D0 (alpha known): real errors, multiplied by sqrt(chi2/ndf) if above 1; alpha fixed (prior width = its error); isotropic part of model m: I_m(k) = sum of k^p, p in PR (k^2 free, others with wide priors). Result: coefficients with covariance.
 Step 2, dimension D: isotropic part = I_m(k; D0) (with its covariance) + changes (g + h) for m=0 and (g - h) for m=1, each with terms k^p1 and k^2; prior width sc for the common part g, sh for the half difference h (more than two models: sh is the width of the deviations from the mean); plus c4_m k^4 (prior .05); cubic terms, d_n, window as in the protocol; alpha(D) free.
 sh is averaged with the restricted likelihood (flat in ln sh, .005-.2); sc cannot be measured at dimension D, so the table is given as a function of sc.
 Two reference dimensions: I(k; D) = I(k; Da) + (D-Da)/(Db-Da) [I(k; Db) - I(k; Da)] (linear in d).
 usage: transfer3.py D models Lmin Lmax p1 D0:Lmin0:alpha0:err0 [D0':Lmin0':alpha0':err0'] [kmax]   env SC=list of sc"""
import sys,numpy as np,scipy.linalg as sl
sys.path.insert(0,'./src'); from gls import Data,Fit
a=sys.argv[1:]; D=int(a[0]); ms=a[1].split(','); La,Lb=int(a[2]),int(a[3]); p1=a[4]; refs=[x.split(':') for x in a[5:] if ':' in x]; km=float(a[-1]) if ':' not in a[-1] and len(a)>6 else .8
SZ=[8,12,16,24,32,48,64,96,128,192,256]; SD=(.0005,.001,.002,.005,.01,.015,.02,.03,.04,.05,.07); PR=[('i2',0.),('i4',.2),('i1',.3),('i0.5',.3),('i1.3',.3)]; CUB=[('cw',0.),('c4',.3)]
def post(F,T,w,Pinv,y,sds,a0=None,scale=1.):
    """T: list of term names; Pinv: prior precision of [alpha, A.., terms..] ; returns best sd fit"""
    Aw,nm,_=F.assemble(T,w); Aw=Aw/scale; yw=y/scale; F0=Aw.T@Aw; b0=Aw.T@yw; yy=float(yw@yw); best=None; n=Pinv.shape[0]; ev=np.linalg.eigvalsh(Pinv); ld=-np.log(ev[ev>1e-9]).sum()
    for sd in sds:
        G=F0.copy(); G[:n,:n]+=Pinv; i=np.arange(n+F.no,G.shape[0]); G[i,i]+=1/sd**2; i=np.arange(n,n+F.no); G[i,i]+=1e-10; c=sl.cho_factor(G,lower=True); p=sl.cho_solve(c,b0); c2=yy-b0@p; r=c2+F.ldC+2*np.log(np.diag(c[0])).sum()+ld+2*F.no*np.log(sd)
        if best is None or r<best[0]: best=(r,p,c,c2,sd)
    r,p,c,c2,sd=best; C=sl.cho_solve(c,np.eye(len(p))[:,:n])[:n]; return dict(p=p[:n],C=C,c2=c2,reml=r,sd=sd,nm=nm,nd=len(yw)-F.no-int((np.diag(Pinv)==0).sum()))
def prec(F,T,sig): return np.diag([0.]*len(F.ms)+[1/s**2 if s>0 else 0. for s in sig for _ in F.ms])
def reference(D0,L0,al,e0):
    X=Data(D0,ms,SZ); F=Fit(X,X.select(kmax=.8,Lmin=L0)); T=[t for t,_ in PR+CUB]; P=prec(F,T,[s for _,s in PR+CUB]); P[0,0]=1/e0**2; y=F.yw-F.Q@(2*al*np.log(F.L/16)); w=2-2*al
    o=post(F,T,w,P,y,SD); f=np.sqrt(max(1,o['c2']/o['nd'])); o=post(F,T,w,P,y,SD,scale=f) if f>1 else o; i=[j for j,n in enumerate(o['nm']) if n[0]=='i']; print(f'reference d={D0}, L >= {L0}: alpha = {al}({e0}), chi2/ndf = {o["c2"]*f*f if False else o["c2"]:.0f}/{o["nd"]} after scaling the errors by {f:.2f}'); return o['p'][i],o['C'][np.ix_(i,i)],[o['nm'][j] for j in i]
R=[reference(int(r[0]),int(r[1]),float(r[2]),float(r[3])) for r in refs]
if len(R)==1: c0,S0=R[0][0],R[0][1]
else: t=(D-int(refs[0][0]))/(int(refs[1][0])-int(refs[0][0])); c0=(1-t)*R[0][0]+t*R[1][0]; S0=(1-t)**2*R[0][1]+t**2*R[1][1]
nm0=R[0][2]; kk=np.array([.1,.2,.4,.6,.8]); PP=[float(t[1:]) for t,_ in PR]
def fun(c,m,k): return sum(c[nm0.index(f'{t}[{m}]')]*k**float(t[1:]) for t,_ in PR)
for m in ms: J=np.array([[k**float(n[1:n.index('[')])*(n.endswith(f'[{m}]')) for n in nm0] for k in kk]); print(f'  I_{m}(k) at k = .1,.2,.4,.6,.8: '+' '.join(f'{v:+.4f}({e:.4f})' for v,e in zip(J@c0,np.sqrt(np.diag(J@S0@J.T)))))
X=Data(D,ms,SZ); F=Fit(X,X.select(kmax=km,Lmin=La,Lmax=Lb)); T=[t for t,_ in PR]+[f'i{p1}','i2','i4']+[t for t,_ in CUB]; n0=len(ms)*len(PR); y=F.yw-F.Q@np.array([fun(c0,F.ms[q],k) for q,k in zip(F.mi,F.k)])
print(f'd={D}, models {ms}, L = {sorted({int(l) for l in F.L})}, k <= {km}, {len(F.y)} points; differences: k^{p1}, k^2 (width s), k^4 (.05)')
import os
pub={4:(.2537,.0008),5:(.232,.007),6:(.197,.008)}.get(D); SC=[float(v) for v in os.environ.get('SC','0.001,0.02,0.05,0.1,0.2,0.3').split(',')]; SH=(.005,.01,.02,.03,.05,.07,.1,.15,.2); nM=len(ms)
print(f'| width of the change common to both models | alpha({D}) | 95 % limit | published value higher by | width of the change of the half difference | common change of k^{p1}; k^2 | chi^2/ndf | -2 ln REML |\n|---|---|---|---|---|---|---|---|'); r0=None
for sc in SC:
    O=[]
    for sh in SH:
        al=1/D
        for _ in range(6):
            w=2-2*al; P=np.zeros((nM*(1+len(T)),)*2); i=nM+np.arange(n0); P[np.ix_(i,i)]=np.linalg.inv(S0+1e-10*np.eye(n0)); j=nM+n0
            V=sc**2*np.ones((nM,nM))+sh**2*(nM/(nM-1)*(np.eye(nM)-np.ones((nM,nM))/nM) if nM>1 else np.ones((1,1)))
            for _t in (0,1): P[j:j+nM,j:j+nM]=np.linalg.inv(V); j+=nM
            for sg in (.05,0.,.3):
                for _m in ms: P[j,j]=1/sg**2 if sg>0 else 0.; j+=1
            o=post(F,T,w,P,y,SD)
            if abs(o['p'][0]-al)<2e-5: break
            al=o['p'][0]
        q=nM+n0; J=np.zeros((2,len(o['p']))); J[0,q:q+nM]=1/nM; J[1,q+nM:q+2*nM]=1/nM; O.append((sh,o['p'][0],np.sqrt(o['C'][0,0]),o['reml'],*(J@o['p']),*np.sqrt(np.diag(J@o['C']@J.T)),o['c2'],o['nd']))
    O=np.array(O); W=np.exp(-(O[:,3]-O[:,3].min())/2)*np.gradient(np.log(O[:,0])); W/=W.sum(); m=W@O[:,1]; v=np.sqrt(W@(O[:,2]**2+(O[:,1]-m)**2)); b=O[O[:,3].argmin()]; r=-2*np.log((np.exp(-(O[:,3]-O[:,3].min())/2)*np.gradient(np.log(O[:,0]))).sum())+O[:,3].min(); r0=r if r0 is None else r0
    print(f"| {sc if sc>.0011 else 0} | {m:.4f}({v:.4f}) | {m+1.645*v:.4f} | "+(f"{(pub[0]-m)/np.hypot(v,pub[1]):.1f} errors" if pub else '-')+f" | {np.exp(W@np.log(O[:,0])):.3f} | {W@O[:,4]:+.3f}({W@O[:,6]:.3f}); {W@O[:,5]:+.3f}({W@O[:,7]:.3f}) | {b[8]:.0f}/{b[9]:.0f} | {r-r0:+.1f} |",flush=True)
