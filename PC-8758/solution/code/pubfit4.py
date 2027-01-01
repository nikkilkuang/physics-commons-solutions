#!/usr/bin/env python3
"""repeats the published analysis of arXiv:1210.2512 (Eq. 4) on our widths: simultaneous fit of w2, w3, w4 with common chi and omega,
   wn = An L^(n chi) (1 + Bn L^-omega);   and the same with an independent short-scale part of the height (variance C, third and fourth cumulants c3, c4):
   w2 = s2 + C, w3 = s3 + c3, w4 = s4 + 6 C s2 + 3 C^2 + c4,  sn = An L^(n chi)(1 + Bn L^-(2-2chi)).
 usage: pubfit4.py D m Lmin1,.. [Lmax]      covariance of w2, w3, w4 at equal L from the block means"""
import sys,os,numpy as np
from scipy.optimize import least_squares
D=int(sys.argv[1]); m=sys.argv[2]; Lm=[int(x) for x in sys.argv[3].split(',')]; LX=int(sys.argv[4]) if len(sys.argv)>4 else 10**6; RED=os.environ.get('REDDIR','./data/red'); T={}
for L in (4,6,8,10,12,16,20,24,32,48,64,96,128,192,256):
    p=f'{RED}/d{D}m{m}_L{L}.npz'
    if not os.path.exists(p): continue
    z=np.load(p); c=[str(x) for x in z['cols']]; B=z['B'][:,[c.index(x) for x in ('w2','w3','w4')]]; W=z['W']; mu=(B*W[:,None]).sum(0)/W.sum(); n=len(W); Y=(B-mu)*W[:,None]; T[L]=(mu,Y.T@Y*n/(n-1)/W.sum()**2,n)
print(f'd={D} m={m} '+' '.join(f'{L}: w2={v[0][0]:.5f}({v[1][0,0]**.5:.5f}) w3={v[0][1]:.5f} w4={v[0][2]:.5f};' for L,v in T.items()))
def go(name,Ls,f,p0,npr):
    y=np.concatenate([T[L][0] for L in Ls]); S=[np.linalg.cholesky(np.linalg.inv(T[L][1]+np.diag((2e-5*T[L][0])**2))).T for L in Ls]
    def res(p): q=[f(L,p) for L in Ls]; return np.concatenate([s@(T[L][0]-a) for s,L,a in zip(S,Ls,q)])
    best=None
    for s in p0:
        try: r=least_squares(res,s,x_scale='jac',max_nfev=4000)
        except Exception: continue
        if best is None or r.cost<best.cost: best=r
    J=best.jac; V=np.linalg.pinv(J.T@J); e=np.sqrt(np.diag(V)); c2=2*best.cost; nd=len(y)-len(best.x); print(f'  {name:34s} L={Ls[0]}-{Ls[-1]} chi={best.x[0]:.4f}({e[0]:.4f}) chi2/ndf={c2:.1f}/{nd} '+' '.join(f'{a}={v:.4f}({b:.4f})' for a,v,b in zip(npr,best.x[1:],e[1:])),flush=True)
def starts(form,Ls,k=4): # grid in (chi, omega) or (chi, C); all other parameters enter linearly; the k best points are starting values (added 16:05: fixed starting values for d=4 ended in local minima at d=3)
    A0={1:.5,2:.388,3:.31,4:.25,5:.21,6:.18}[D]; y=np.concatenate([T[L][0] for L in Ls]); S=[np.linalg.cholesky(np.linalg.inv(T[L][1]+np.diag((2e-5*T[L][0])**2))).T for L in Ls]; o=[]
    for x in np.arange(A0-.05,A0+.0501,.005):
        for h in ((.15,.3,.5,.7,.85,1.,1.2,1.4,1.7,2.) if form=='pub' else np.array([-.6,-.4,-.25,-.15,-.05,0,.05,.1,.15,.2,.25,.3,.4,.6])*T[Ls[0]][0][0]):
            R=[]; Y=[]
            for L,W in zip(Ls,S):
                u=L**-h if form=='pub' else L**-(2-2*x); a,b,c=L**(2*x),L**(3*x),L**(4*x)
                if form=='pub': M=np.array([[a,a*u,0,0,0,0],[0,0,b,b*u,0,0],[0,0,0,0,c,c*u]]); t=T[L][0]
                else: M=np.array([[a,a*u,0,0,0,0,0,0],[0,0,b,b*u,0,0,1,0],[6*h*a,6*h*a*u,0,0,c,c*u,0,1]]); t=T[L][0]-np.array([h,0,3*h*h])
                R.append(W@M); Y.append(W@t)
            R=np.vstack(R); Y=np.concatenate(Y); sc=np.sqrt((R**2).sum(0)); q=np.linalg.lstsq(R/sc,Y,rcond=1e-12)[0]/sc; c2=((Y-R@q)**2).sum()
            v=[q[0],q[1]/q[0],q[2],q[3]/q[2],q[4],q[5]/q[4]]; o.append((c2,[x,h]+v if form=='pub' else [x]+v+[h,q[6],q[7]]))
    o.sort(key=lambda t:t[0]); return [v for _,v in o[:k]]
def pub(L,p): x=p[0]; o=p[1]; return np.array([p[2]*L**(2*x)*(1+p[3]*L**-o),p[4]*L**(3*x)*(1+p[5]*L**-o),p[6]*L**(4*x)*(1+p[7]*L**-o)])
def con(L,p): x=p[0]; o=2-2*x; s2,s3,s4=p[1]*L**(2*x)*(1+p[2]*L**-o),p[3]*L**(3*x)*(1+p[4]*L**-o),p[5]*L**(4*x)*(1+p[6]*L**-o); C=p[7]; return np.array([s2+C,s3+p[8],s4+6*C*s2+3*C*C+p[9]])
for a in Lm:
    Ls=[L for L in T if a<=L<=LX]
    if len(Ls)<3: continue
    go('published form (common omega)',Ls,pub,starts('pub',Ls)+[[.25,1.1,.17,.4,.03,-1,.1,.4],[.25,.7,.17,.4,.03,-1,.1,.4],[.24,1.5,.19,.1,.03,-1,.1,.4]],['omega','A2','B2','A3','B3','A4','B4'])
    if len(Ls)>=4: go('with short-scale part',Ls,con,starts('con',Ls)+[[.245,.19,.1,.03,.1,.12,.1,.03,0,0],[.24,.2,0,.03,0,.12,0,-.03,0,0]],['A2','B2','A3','B3','A4','B4','C','c3','c4'])
