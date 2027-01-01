#!/usr/bin/env python3
"""widths w2, w3, w4 of two models fitted together with a common chi and common (universal) ratios R3 = A3/A2^1.5, R4 = A4/A2^2.
 forms: 'published' wn = An L^(n chi)(1 + Bn L^-omega), omega common and free; 'short-scale' as in pubfit4.py: independent short-scale part of the height with cumulants C, c3, c4 per model, sn = An L^(n chi)(1 + Bn L^-(2-2chi)).
 usage: pubjoint.py D m1,m2 Lmin1,.. ; REDDIR as in pubfit4.py; output: markdown table"""
import sys,os,numpy as np
from scipy.optimize import least_squares
D=int(sys.argv[1]); ms=sys.argv[2].split(','); LM=[int(x) for x in sys.argv[3].split(',')]; RED=os.environ.get('REDDIR','./data/red'); T={}
for m in ms:
    for L in (6,8,10,12,16,24,32,48,64,96,128,192,256):
        p=f'{RED}/d{D}m{m}_L{L}.npz'
        if not os.path.exists(p): continue
        z=np.load(p); c=[str(x) for x in z['cols']]; B=z['B'][:,[c.index(x) for x in ('w2','w3','w4')]]; W=z['W']; mu=(B*W[:,None]).sum(0)/W.sum(); n=len(W); Y=(B-mu)*W[:,None]; T[(m,L)]=(mu,Y.T@Y*n/(n-1)/W.sum()**2)
def sn(L,x,A2,R3,R4,B2,B3,B4,o): u=L**-o; return A2*L**(2*x)*(1+B2*u),R3*A2**1.5*L**(3*x)*(1+B3*u),R4*A2**2*L**(4*x)*(1+B4*u)
def model(form,p,i,L):
    x,R3,R4,o=p[:4]; q=p[4+7*i:11+7*i]
    if form=='published': return np.array(sn(L,x,q[0],R3,R4,q[1],q[2],q[3],o))
    s2,s3,s4=sn(L,x,q[0],R3,R4,q[1],q[2],q[3],2-2*x); C,c3,c4=q[4:7]; return np.array([s2+C,s3+c3,s4+6*C*s2+3*C*C+c4])
print('| d | models | sizes | form of w_n(L), common alpha and amplitude ratios | alpha | chi2/ndf | omega | C, m = '+'; '.join(ms)+' |'); print('|---|---|---|---|---|---|---|---|')
for a in LM:
    K=[k for k in T if k[1]>=a]; y=[T[k][0] for k in K]; S=[np.linalg.cholesky(np.linalg.inv(T[k][1]+np.diag((2e-5*T[k][0])**2))).T for k in K]
    for form in ('published','short-scale'):
        free=np.ones(4+7*len(ms),bool)
        if form=='published': free[[8+7*i+j for i in range(len(ms)) for j in range(3)]]=False
        else: free[3]=False
        best=None
        for x0 in {2:(.37,.385,.40),3:(.295,.305,.315,.325),4:(.23,.24,.25,.26),5:(.19,.21,.23),6:(.16,.18,.2)}[D]:
            for o0 in (.5,.8,1.2):
                p0=np.zeros(len(free)); p0[:4]=[x0,.45,3.5,o0]
                for i,m in enumerate(ms): L0=max(k[1] for k in K if k[0]==m); w=T[(m,L0)][0]; p0[4+7*i]=(w[0]-(.1 if form!='published' else 0))/L0**(2*x0); p0[1]=w[1]/w[0]**1.5; p0[2]=w[2]/w[0]**2; p0[5+7*i:8+7*i]=.1; p0[8+7*i]=.1 if form!='published' else 0
                def res(v): p=p0.copy(); p[free]=v; return np.concatenate([s@(b-model(form,p,ms.index(k[0]),k[1])) for s,b,k in zip(S,y,K)])
                try: r=least_squares(res,p0[free],x_scale='jac',max_nfev=6000)
                except Exception: continue
                if best is None or r.cost<best[0].cost: best=(r,p0)
        r,p0=best; p=p0.copy(); p[free]=r.x; V=np.zeros((len(p),)*2); V[np.ix_(free,free)]=np.linalg.pinv(r.jac.T@r.jac); e=np.sqrt(np.diag(V)); n=3*len(K)-free.sum()
        print(f"| {D} | {', '.join(ms)} | {a}-{max(k[1] for k in K)} | {'published, no constant' if form=='published' else 'with short-scale part'} | {p[0]:.4f}({e[0]:.4f}) | {2*r.cost:.1f}/{n} | "+(f'{p[3]:.2f}({e[3]:.2f}) | - |' if form=='published' else '2-2 alpha | '+'; '.join(f'{p[8+7*i]:.3f}({e[8+7*i]:.3f})' for i in range(len(ms)))+' |'),flush=True)
