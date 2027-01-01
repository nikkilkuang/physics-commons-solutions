#!/usr/bin/env python3
"""alpha(D) with the isotropic correction taken from dimensions where alpha is known.
 Step 1, reference dimension D0 (alpha known): real errors, multiplied by sqrt(chi2/ndf) if above 1; alpha fixed (prior width = its error); isotropic part of model m: I_m(k) = sum of k^p, p in PR (k^2 free, others with wide priors). Result: coefficients with covariance.
 Step 2, dimension D: isotropic part = I_m(k; D0) (with its covariance) + differences c1_m k^p1 + c2_m k^2 (prior width s for both) + c4_m k^4 (prior .05); cubic terms, d_n, window as in the protocol; alpha(D) free. Table over s, average over s with its restricted likelihood.
 Two reference dimensions: I(k; D) = I(k; Da) + (D-Da)/(Db-Da) [I(k; Db) - I(k; Da)] (linear in d).
 usage: transfer2.py D models Lmin Lmax p1 D0:Lmin0:alpha0:err0 [D0':Lmin0':alpha0':err0'] [kmax]"""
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
print(f'd={D}, models {ms}, L = {sorted({int(l) for l in F.L})}, k <= {km}, {len(F.y)} points; differences: k^{p1}, k^2 (width s), k^4 (.05)'); print(f'| s | alpha({D}) | 95 % limit | chi^2/ndf | sd | -2 ln REML | difference k^{p1}: '+'; '.join(f'm = {m}' for m in F.ms)+' | difference k^2 |\n|---|---|---|---|---|---|---|---|'); out=[]; pub={4:(.2537,.0008),5:(.232,.007),6:(.197,.008)}.get(D)
for s in (.005,.01,.02,.03,.05,.07,.1,.15,.2,.3):
    al=1/D
    for _ in range(6):
        w=2-2*al; P=np.zeros((len(ms)*(1+len(T)),)*2); i=len(ms)+np.arange(n0); P[np.ix_(i,i)]=np.linalg.inv(S0+1e-10*np.eye(n0)); j=len(ms)+n0
        for sg in (s,s,.05,0.,.3):
            for _m in ms: P[j,j]=1/sg**2 if sg>0 else 0.; j+=1
        o=post(F,T,w,P,y,SD)
        if abs(o['p'][0]-al)<2e-5: break
        al=o['p'][0]
    e=np.sqrt(np.diag(o['C'])); q=len(ms)+n0; d1=o['p'][q:q+len(ms)]; d2=o['p'][q+len(ms):q+2*len(ms)]; out.append((s,o['p'][0],e[0],o['reml'])); f=lambda v,u: '; '.join(f'{x:+.3f}({z:.3f})' for x,z in zip(v,u)); print(f"| {s} | {o['p'][0]:.4f}({e[0]:.4f}) | {o['p'][0]+1.645*e[0]:.4f} | {o['c2']:.0f}/{o['nd']} | {o['sd']} | {o['reml']-out[0][3]:+.1f} | {f(d1,e[q:q+len(ms)])} | {f(d2,e[q+len(ms):q+2*len(ms)])} |",flush=True)
O=np.array(out); w=np.exp(-(O[:,3]-O[:,3].min())/2)*np.gradient(np.log(O[:,0])); w/=w.sum(); m=(w*O[:,1]).sum(); v=np.sqrt((w*(O[:,2]**2+(O[:,1]-m)**2)).sum()); print(f'| average over s (flat in ln s, .005 to .3), mean s {np.exp((w*np.log(O[:,0])).sum()):.3f} | {m:.4f}({v:.4f}) | {m+1.645*v:.4f} |'+(f' published value higher by {(pub[0]-m)/np.hypot(v,pub[1]):.1f} errors |' if pub else ' |'))
