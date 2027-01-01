#!/usr/bin/env python3
"""General linear fit of ln P_n^m(L) with selectable correction terms, exponents fixed on the command line (or scanned with 'w0=scan').
ln P = 2a lnL + s_n + A_m + sum_terms coef * basis;  terms (comma list): i2 (x^2), i4 (x^4), iw (x^w0), i2w (x^(2w0)), k2 (K4 x^2), k4 (K4 x^4), kw (K4 x^w4), q4 (K4^2 x^4), h4 (K6 x^4)
suffix ':c' = coefficient common to all models, default = one per model.  usage: fitlin.py D models -Lmin -Lmax -kmax -terms i2,i4,k2,k4 [-w0 v|scan] [-w4 v|scan] [-nb N]"""
import sys,argparse,numpy as np
sys.path.insert(0,'./src'); import fitpn
SZ=[8,12,16,20,24,32,40,48,56,64,80,96,128,192,256]
def basis(t,x,o,D,w0,w4):
    n2=sum(v*v for v in o); K4=sum(v**4 for v in o)/n2**2-3/(D+2); K6=sum(v**6 for v in o)/n2**3-15/((D+2)*(D+4))
    return {'i2':x**2,'i4':x**4,'i3':x**3,'iw':x**w0,'i2w':x**(2*w0),'k2':K4*x**2,'k4':K4*x**4,'kw':K4*x**w4,'q4':K4*K4*x**4,'h4':K6*x**4,'k6':K4*x**6,'i6':x**6}[t]
def design(rows,terms,D,share):
    ms=sorted({r[0] for r in rows}); cnt={}
    for r in rows: cnt.setdefault((r[2] if share else (r[0],r[2])),set()).add((r[0],r[1]) if share else r[1])
    rows=[r for r in rows if len(cnt[r[2] if share else (r[0],r[2])])>=2]; ob=sorted({r[2] if share else (r[0],r[2]) for r in rows}); return ms,rows,{o:i for i,o in enumerate(ob)}
def fit(rows,terms,D,w0,w4,share=True):
    ms,rows,oi=design(rows,terms,D,share); nm=len(ms); cols=[]; names=['2a']+['s']*len(oi)
    n=len(rows); lnL=np.array([np.log(r[1]) for r in rows]); y=np.array([r[5] for r in rows]); e=np.array([r[6] for r in rows]); mi=np.array([ms.index(r[0]) for r in rows]); x=np.array([2*np.pi*r[3]/r[1] for r in rows])
    S=np.zeros((n,len(oi)))
    for i,r in enumerate(rows): S[i,oi[r[2] if share else (r[0],r[2])]]=1
    cols=[2*0+lnL[:,None],S]
    if share and nm>1: cols.append(np.array([[1.0*(mi[i]==q) for q in range(1,nm)] for i in range(n)])); names+=['A']*(nm-1)
    for t in terms:
        t_,c=(t.split(':')+[''])[:2]; b=np.array([basis(t_,x[i],rows[i][2],D,w0,w4) for i in range(n)])
        if c=='c' or nm==1: cols.append(b[:,None]); names.append(t_)
        else:
            cols.append(np.array([[b[i]*(mi[i]==q) for q in range(nm)] for i in range(n)])); names+=[f'{t_}[{m}]' for m in ms]
    X=np.hstack(cols); Xw=X/e[:,None]; yw=y/e; p,_,rk,_=np.linalg.lstsq(Xw,yw,rcond=1e-11); r=yw-Xw@p; C=np.linalg.pinv(Xw.T@Xw,rcond=1e-13); return dict(p=p,e=np.sqrt(np.abs(np.diag(C))),c2=float(r@r),nd=n-rk,names=names,alpha=p[0]/2,ea=np.sqrt(C[0,0])/2,rows=rows,res=r)
def scan(rows,terms,D,g0,g4,share=True):
    b=None
    for w0 in g0:
        for w4 in g4:
            f=fit(rows,terms,D,w0,w4,share)
            if b is None or f['c2']<b['c2']: b=f; b['w0']=w0; b['w4']=w4
    return b
def grid(s,a,b,h): return np.arange(a,b,h) if s=='scan' else [float(s)]
if __name__=='__main__':
    a=argparse.ArgumentParser(); a.add_argument('D',type=int); a.add_argument('m'); a.add_argument('-Lmin',type=int,default=8); a.add_argument('-Lmax',type=int,default=999); a.add_argument('-kmax',type=float,nargs='+',default=[1.0]); a.add_argument('-n2',type=int,default=99)
    a.add_argument('-terms',default='i2,i4,k2,k4'); a.add_argument('-w0',default='1.5'); a.add_argument('-w4',default='2'); a.add_argument('-share',type=int,default=1); a.add_argument('-nb',type=int,default=0); a.add_argument('-v',action='store_true'); x=a.parse_args()
    data={}
    for m in x.m.split(','):
        for L,v in fitpn.getdata(x.D,m,SZ).items(): data[(m,L)]=v
    T=x.terms.split(','); g0=grid(x.w0,0.6,3.01,0.1); g4=grid(x.w4,1.0,3.01,0.2); rng=np.random.default_rng(5)
    for km in x.kmax:
        rows=fitpn.table(data,x.D,x.Lmin,x.Lmax,km,None,x.n2); f=scan(rows,T,x.D,g0,g4,bool(x.share)); s=''
        if x.nb:
            bs=[scan(fitpn.table(data,x.D,x.Lmin,x.Lmax,km,rng,x.n2),T,x.D,g0[::2] if len(g0)>9 else g0,g4,bool(x.share)) for _ in range(x.nb)]; al=np.array([q['alpha'] for q in bs]); s=f' boot {al.std():.4f} [{np.percentile(al,2.5):.4f},{np.percentile(al,97.5):.4f}]'
        print(f"d={x.D} m={x.m} L>={x.Lmin} k<={km} [{x.terms}] w0={f['w0']:.2f} w4={f['w4']:.2f}: alpha={f['alpha']:.4f}({f['ea']:.4f}){s} chi2/ndf={f['c2']:.1f}/{f['nd']} "+' '.join(f'{n}={v:.3f}({q:.3f})' for n,v,q in zip(f['names'],f['p'],f['e']) if n not in ('s','2a','A')))
