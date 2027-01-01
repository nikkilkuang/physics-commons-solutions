#!/usr/bin/env python3
"""Global fits of low-mode powers P_n(L) = <|h_n|^2> (k = 2 pi n/L):
 ln P_n(L) = 2a ln L + ln s_n + c0 x^w0 + c4 K4(n) x^w4 ,  x = |n|/L ,  K4 = sum n_i^4/|n|^4 - 3/(d+2)
s_n free for every orbit; window Lmin<=L and k<=kmax; w0,w4 fixed or scanned; errors from a block bootstrap.
usage: fitpn.py D m1[,m2..] [-Lmin a] [-Lmax b] [-kmax k] [-w0 x|scan] [-w4 x] [-aniso 0/1] [-nb 200] [-dir data/d5] [-terms ...]"""
import sys,os,argparse,numpy as np
sys.path.insert(0,'./src'); from ana import load,orbit
CACHE={}
def getdata(D,m,Ls,pat='./data/d{D}/d{D}m{m}_L{L}_*.bin'):
    out={}
    for L in Ls:
        key=(D,m,L,pat)
        if key not in CACHE:
            l,c,B,W,info=load(pat.format(D=D,m=m,L=L))
            if len(B)==0: CACHE[key]=None
            else:
                idx=[i for i,x in enumerate(c) if x.startswith('P')]; CACHE[key]=([orbit(c[i]) for i in idx],B[:,idx],W)
        if CACHE[key] is not None: out[L]=CACHE[key]
    return out
def table(data,D,Lmin,Lmax,kmax,rng=None,n2max=99):
    rows=[]
    for (m,L),(orb,B,W) in data.items():
        if L<Lmin or L>Lmax: continue
        n=len(W); i=np.arange(n) if rng is None else rng.integers(0,n,n)
        w=W[i]; b=B[i]; mu=(b*w[:,None]).sum(0)/w.sum(); mu0=(B*W[:,None]).sum(0)/W.sum()
        er=np.sqrt(((W[:,None]*(B-mu0))**2).sum(0)*n/(n-1))/W.sum()
        for j,o in enumerate(orb):
            v=np.array(o); nn=np.sqrt((v**2).sum()); k=2*np.pi*nn/L
            if k<=kmax and nn*nn<=n2max+1e-9: rows.append((m,L,o,nn,(v**4).sum()/nn**4-3/(D+2),np.log(mu[j]),er[j]/mu0[j]))
    return rows
def linfit(rows,w0,w4,aniso=True,share_s=False,extra=()):
    ms=sorted({r[0] for r in rows}); keep=[]
    cnt={}
    for r in rows: cnt.setdefault((r[2] if share_s else (r[0],r[2])),set()).add((r[0],r[1]))
    rows=[r for r in rows if len(cnt[r[2] if share_s else (r[0],r[2])])>=2]
    ob=sorted({(r[2] if share_s else (r[0],r[2])) for r in rows}); oi={o:i for i,o in enumerate(ob)}
    np_=1+len(ob)+(len(ms)-1 if share_s else 0)+len(ms)*((w0 is not None)+(1 if aniso else 0)+len(extra))
    A=np.zeros((len(rows),np_)); y=np.zeros(len(rows)); e=np.zeros(len(rows))
    for i,(m,L,o,nn,k4,lp,er) in enumerate(rows):
        c=0; A[i,c]=np.log(L); c+=1; A[i,c+oi[o if share_s else (m,o)]]=1; c+=len(ob); im=ms.index(m)
        if share_s:
            if im>0: A[i,c+im-1]=1
            c+=len(ms)-1
        x=nn/L
        if w0 is not None: A[i,c+im]=x**w0; c+=len(ms)
        if aniso: A[i,c+im]=k4*x**w4; c+=len(ms)
        for ex in extra: A[i,c+im]=ex(D_,nn,k4,L); c+=len(ms)
        y[i]=lp; e[i]=er
    Aw=A/e[:,None]; yw=y/e; p,_,rk,_=np.linalg.lstsq(Aw,yw,rcond=1e-12); r=yw-Aw@p; cov=np.linalg.pinv(Aw.T@Aw); return p,np.sqrt(np.abs(np.diag(cov))),(r**2).sum(),len(rows)-rk,rows
D_=5
def best(rows,w0s,w4s,**kw):
    b=None
    for w0 in w0s:
        for w4 in w4s:
            p,e,c2,nd,_=linfit(rows,w0,w4,**kw)
            if b is None or c2<b[2]: b=(p,e,c2,nd,w0,w4)
    return b
if __name__=='__main__':
    a=argparse.ArgumentParser(); a.add_argument('D',type=int); a.add_argument('m'); a.add_argument('-Lmin',type=int,default=16); a.add_argument('-Lmax',type=int,default=999); a.add_argument('-kmax',type=float,default=0.9)
    a.add_argument('-w0',default='scan'); a.add_argument('-w4',default='scan'); a.add_argument('-aniso',type=int,default=1); a.add_argument('-nb',type=int,default=100); a.add_argument('-share',type=int,default=0); a.add_argument('-n2',type=int,default=99); x=a.parse_args(); D_=x.D
    sizes=[8,12,16,20,24,32,40,48,64,80,96,128,160,192,256]; data={}
    for m in x.m.split(','):
        for L,v in getdata(x.D,m,sizes).items(): data[(m,L)]=v
    g0=np.arange(0.3,3.51,0.1) if x.w0=='scan' else ([None] if x.w0=='none' else [float(x.w0)]); g4=np.arange(0.6,3.01,0.2) if x.w4=='scan' else [float(x.w4)]
    rows=table(data,x.D,x.Lmin,x.Lmax,x.kmax,None,x.n2); b=best(rows,g0,g4,aniso=bool(x.aniso),share_s=bool(x.share)); rng=np.random.default_rng(1); bs=[]
    for _ in range(x.nb):
        r=table(data,x.D,x.Lmin,x.Lmax,x.kmax,rng,x.n2); q=best(r,g0 if len(g0)<8 else g0[::2],g4 if len(g4)<8 else g4[::2],aniso=bool(x.aniso),share_s=bool(x.share)); bs.append((q[0][0],q[4] or 0,q[5]))
    bs=np.array(bs); q=np.percentile(bs[:,0],[2.5,16,50,84,97.5]) if len(bs) else [0]*5
    print(f'd={x.D} m={x.m} L>={x.Lmin} k<={x.kmax:.2f} share={x.share}: 2alpha={b[0][0]:.4f} alpha={b[0][0]/2:.4f} boot sd(alpha)={bs[:,0].std()/2:.4f} 95%=[{q[0]/2:.4f},{q[4]/2:.4f}] chi2/ndf={b[2]:.1f}/{b[3]} w0={b[4]} w4={b[5]:.2f} corr={np.round(b[0][-(2 if x.aniso else 1)*len(x.m.split(",")):],2)}')
