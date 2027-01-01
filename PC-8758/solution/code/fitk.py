#!/usr/bin/env python3
"""Global fit with corrections that depend on the wave number only:
 ln P_mn(L) = 2a ln L + A_m + s_n + sum_t c_{m,t} f_t(k,n),  k = 2 pi |n|/L, s_n free for every orbit (universal for the box shape), A_m, c_{m,t} per model (suffix ':c' = common).
terms: i<p> = k^p, iw = k^w, c<p> = K4 k^p, cw = K4 k^w, q = K4^2 k^(2w), h = K6 k^4 (p any number)
usage: fitk.py D models -L 12,16,24,32 -kmax 0.8 1.0 -t i2,cw [-w auto|x] [-nb 400] [-v] [-prior iw=.04,...] [-emax .03]"""
import sys,argparse,numpy as np
sys.path.insert(0,'./src'); import reduce as red_; from ana import orbit
SZ=[8,12,16,20,24,28,32,40,48,56,64,80,96,128,192,256]
def basis(t,k,K4,K6,w):
    if t=='iw': return k**w
    if t=='cw': return K4*k**w
    if t=='q': return K4*K4*k**(2*w)
    if t=='h': return K6*k**4
    if t[0]=='i': return k**float(t[1:])
    if t[0]=='c': return K4*k**float(t[1:])
    raise ValueError(t)
class Data:
    def __init__(s,D,models,Ls):
        s.D=D; s.ms=models; s.d={}
        for m in models:
            for L in Ls:
                r=red_.get(D,m,L)
                if r is None: continue
                c,B,W=r; i=[k for k,x in enumerate(c) if str(x).startswith('P')]; s.d[(m,L)]=([orbit(str(c[k])) for k in i],B[:,i],W)
        s.sum={}
        for q,(o,B,W) in s.d.items():
            mu=(B*W[:,None]).sum(0)/W.sum(); n=len(W); e=np.sqrt(((W[:,None]*(B-mu))**2).sum(0)*n/(n-1))/W.sum(); s.sum[q]=(np.log(mu),e/mu,mu)
    def rows(s,kmax,kmin=0,emax=0.05,nmin=0,floor=0.0):
        R=[]
        for (m,L),(o,B,W) in s.d.items():
            y,e,_=s.sum[(m,L)]
            for j,x in enumerate(o):
                n2=sum(v*v for v in x); k=2*np.pi*np.sqrt(n2)/L
                if kmin<=k<=kmax+1e-9 and e[j]<emax and n2>=nmin**2: R.append((m,L,x,k,sum(v**4 for v in x)/n2**2-3/(s.D+2),sum(v**6 for v in x)/n2**3-15/((s.D+2)*(s.D+4)),y[j],np.hypot(e[j],floor),j))
        c={}
        for r in R: c.setdefault(r[2],set()).add(r[1])
        return [r for r in R if len(c[r[2]])>1]
def design(R,ms,terms,w):
    ob={o:i for i,o in enumerate(sorted({r[2] for r in R}))}; G=np.array([ob[r[2]] for r in R]); mi=np.array([ms.index(r[0]) for r in R]); lnL=np.array([np.log(r[1]) for r in R]); k=np.array([r[3] for r in R]); K4=np.array([r[4] for r in R]); K6=np.array([r[5] for r in R]); y=np.array([r[6] for r in R]); e=np.array([r[7] for r in R])
    X=[2*lnL]; nm=['alpha']
    for q in range(1,len(ms)): X.append(1.0*(mi==q)); nm.append(f'A[{ms[q]}]')
    for t in terms:
        t_,c=(t.split(':')+[''])[:2]; b=basis(t_,k,K4,K6,w)
        if c=='c' or len(ms)==1: X.append(b); nm.append(t_)
        else:
            for q in range(len(ms)): X.append(b*(mi==q)); nm.append(f'{t_}[{ms[q]}]')
    X=np.array(X).T; W=1/e**2; sw=np.bincount(G,W); Xc=X-np.array([(np.bincount(G,W*X[:,c])/sw)[G] for c in range(X.shape[1])]).T
    return X,Xc,y,W,G,sw,nm
def solve(R,ms,terms,w,prior={}):
    X,Xc,y,W,G,sw,nm=design(R,ms,terms,w); F=(Xc*W[:,None]).T@Xc
    for i,n in enumerate(nm):
        t=n.split('[')[0]
        if t in prior: F[i,i]+=1/prior[t]**2
    C=np.linalg.inv(F); g=C@(Xc*W[:,None]).T; p=g@y; r=y-X@p; r=r-(np.bincount(G,W*r)/sw)[G]; c2=float((r*r*W).sum()); nd=len(y)-len(sw)-len(p); return p,np.sqrt(np.diag(C)),c2,nd,nm,g,r*np.sqrt(W)
def fit(D_,R,terms,w='auto',prior={},nb=0,rng=None):
    ms=[m for m in D_.ms if any(r[0]==m for r in R)]; al=0.95/D_.D
    if w=='auto':
        for _ in range(4): p,*z=solve(R,ms,terms,2-2*al,prior); al=min(.4,max(.05,p[0]))
        ww=2-2*al
    else: ww=float(w)
    p,e,c2,nd,nm,g,res=solve(R,ms,terms,ww,prior); out=dict(p=p,e=e,c2=c2,nd=nd,nm=nm,w=ww,res=res,R=R)
    if nb:
        rng=rng or np.random.default_rng(1); q={}
        for i,r in enumerate(R): q.setdefault((r[0],r[1]),[]).append(i)
        Y=np.zeros((nb,len(R)))
        for key,idx in q.items():
            o,B,W=D_.d[key]; j=[R[i][8] for i in idx]; b=B[:,j]; n=len(W); I=rng.integers(0,n,(nb,n)); wt=W[I]; Y[:,idx]=np.log((b[I]*wt[:,:,None]).sum(1)/wt.sum(1)[:,None])
        P=Y@g.T; out['be']=P.std(0)*np.sqrt(1.0); out['bs']=P
    return out
if __name__=='__main__':
    a=argparse.ArgumentParser(); a.add_argument('D',type=int); a.add_argument('m'); a.add_argument('-L',default=''); a.add_argument('-kmax',type=float,nargs='+',default=[0.8]); a.add_argument('-kmin',type=float,default=0); a.add_argument('-t',nargs='+',default=['i2,cw']); a.add_argument('-w',default='auto'); a.add_argument('-nb',type=int,default=300); a.add_argument('-v',action='store_true'); a.add_argument('-prior',default=''); a.add_argument('-emax',type=float,default=.05); a.add_argument('-nmin',type=float,default=0); a.add_argument('-floor',type=float,default=0); x=a.parse_args()
    Ls=[int(v) for v in x.L.split(',')] if x.L else SZ; D_=Data(x.D,x.m.split(','),Ls); pr={k:float(v) for k,v in (z.split('=') for z in x.prior.split(',') if z)}
    print('data',{f'{k[0]}:{k[1]}':len(v[2]) for k,v in D_.d.items()})
    for T in x.t:
        for km in x.kmax:
            R=D_.rows(km,x.kmin,x.emax,x.nmin,x.floor); f=fit(D_,R,T.split(','),x.w,pr,x.nb); be=f.get('be',f['e'])
            print(f"d={x.D} m={x.m} L={x.L} k<={km} [{T}] w={f['w']:.3f}: alpha={f['p'][0]:.4f}({be[0]:.4f}) chi2/ndf={f['c2']:.1f}/{f['nd']} | "+' '.join(f'{n}={v:.3f}({q:.3f})' for n,v,q in list(zip(f['nm'],f['p'],be))[1:]))
            if x.v:
                for r,z in sorted(zip(R,f['res']),key=lambda v:-abs(v[1]))[:15]: print('     ',r[0],r[1],''.join(map(str,r[2])),f'k={r[3]:.3f} K4={r[4]:+.3f} e={r[7]:.4f} res={z:+.2f}')
