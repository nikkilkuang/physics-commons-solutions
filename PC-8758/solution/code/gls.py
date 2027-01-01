#!/usr/bin/env python3
"""Final fit code: generalised least squares with Gaussian priors and random effects (Henderson's mixed-model equations).
 ln P_mn(L) = 2 alpha ln(L/16) + A_m + s_n + sum_t c_{m,t} f_t(k,n) + d_n (16/L)^w + noise,   k = 2 pi |n| / L, w = 2 - 2 alpha (self-consistent) or fixed
 flat: alpha, A_m, s_n, terms without a prior; Gaussian priors: terms written t~sigma; d_n ~ N(0, sd^2) independent for every orbit n, common to all models.
 M<term>: one coefficient common to all models. terms: i<p>: k^p, iw: k^w, c<p>: K4 k^p, cw: K4 k^w, q: K4^2 k^(2w), h: K6 k^4 ; K4 = sum n_i^4/|n|^4 - 3/(d+2), K6 = sum n_i^6/|n|^6 - 15/((d+2)(d+4))
 Data covariance: block means of the runs; correlation matrix between orbits averaged over all runs and shrunk towards its average over classes of |n|^2 (env RHO=0.2: shrunk by 20 % towards the
 unit matrix, the version used before 2026-12-31 10:02 UTC); scaled to the errors of each run set.
 Input: data/red/d{D}m{m}_L{L}.npz written by reduce.py (columns P n1.n2...; block means B; weights W)."""
import sys,os,numpy as np, scipy.linalg as sl
RED=os.environ.get('REDDIR','./data/red')
def read(D,m,L):
    p=f'{RED}/d{D}m{m}_L{L}.npz'
    if not os.path.exists(p): return None
    z=np.load(p,allow_pickle=False); c=[str(x) for x in z['cols']]; i=[k for k,x in enumerate(c) if x[0]=='P']; return [tuple(int(v) for v in c[k][1:].split('.')) for k in i],z['B'][:,i],z['W']
class Data:
    def __init__(s,D,models,Ls,shrink=os.environ.get('RHO','class'),sets=None,n0=float(os.environ.get('RHON0','150'))): # n0: weight of the class averages in the correlation matrix, in blocks
        s.n0=n0
        shrink=shrink if shrink=='class' else float(shrink)
        s.D=D; s.ms=list(models); s.sets={}; ob={}
        for m in models:
            for L in Ls:
                r=sets.get((m,L)) if sets is not None else read(D,m,L)
                if r is None: continue
                for o in r[0]: ob.setdefault(o,len(ob))
                s.sets[(m,L)]=r
        s.ob=ob; O=list(ob); s.orbs=O; n2=np.array([sum(v*v for v in o) for o in O],float); s.n2=n2; s.K4=np.array([sum(v**4 for v in o) for o in O])/n2**2-3/(D+2); s.K6=np.array([sum(v**6 for v in o) for o in O])/n2**3-15/((D+2)*(D+4))
        no=len(O); S=np.zeros((no,no)); N=np.zeros((no,no)); s.y={}; s.e={}; s.idx={}
        for q,(o,B,W) in s.sets.items():
            ix=np.array([ob[x] for x in o]); mu=(B*W[:,None]).sum(0)/W.sum(); n=len(W); s.e[q]=np.sqrt(((W[:,None]*(B-mu))**2).sum(0)*n/(n-1))/W.sum()/mu; s.y[q]=np.log(mu); s.idx[q]=ix
            Y=(B/mu-1)*np.sqrt(W)[:,None]; C=np.corrcoef(Y.T); S[np.ix_(ix,ix)]+=n*C; N[np.ix_(ix,ix)]+=n
        if shrink!='class': s.rho=np.where(N>0,S/np.maximum(N,1),0.0)*(1-shrink)
        else: # shrink the measured correlations towards their average over classes of |n|^2 (N0 pseudo-blocks): large orbits are measured only in sets with few blocks (L>=48), where the raw matrix is mostly noise
            N0=s.n0; c=np.digitize(n2,[1.5,2.5,4.5,6.5,9.5,16.5,25.5,40.5,64.5,100.5,150.5]); q=c.max()+1; Z=np.eye(q)[c]; off=1-np.eye(no); sS=Z.T@(S*off)@Z; sN=Z.T@(N*off)@Z; cl=np.where(sN>0,sS/np.maximum(sN,1e-9),0.0); s.rho=(S+N0*cl[np.ix_(c,c)])/(N+N0)
        np.fill_diagonal(s.rho,1.0)
    def nlim(s,kmax):
        """largest |n|^2 used in the fits. d=4: only orbits that lie in the window at L=64, |n| <= kmax 64/(2 pi) (|n|^2 <= 66 for k <= 0.8); this is the set that the fits with L <= 96 used. L=96 and 128 have 130-160 blocks and share
        432 orbits with k <= 0.8 at L=96; with so many orbits the estimated correlations make the errors too small (src/covtest.py, 2026-12-31 23:27). env N2MAX: other limit"""
        return float(os.environ['N2MAX']) if 'N2MAX' in os.environ else (kmax*64/(2*np.pi))**2+1e-6 if s.D==4 else 1e9
    def select(s,kmax,kmin=0.0,emax=0.05,nmin=0.0,Lmin=0,Lmax=10**9,models=None,n2max=None):
        n2max=s.nlim(kmax) if n2max is None else n2max; rows=[]
        for q in s.sets:
            if q[1]<Lmin or q[1]>Lmax or (models and q[0] not in models): continue
            for j,i in enumerate(s.idx[q]):
                k=2*np.pi*np.sqrt(s.n2[i])/q[1]
                if kmin-1e-9<=k<=kmax+1e-9 and s.e[q][j]<emax and s.n2[i]>=nmin**2-1e-9 and s.n2[i]<=n2max: rows.append((q,j,i,k))
        c={}
        for r in rows: c.setdefault(r[2],set()).add(r[0][1])
        return [r for r in rows if len(c[r[2]])>1]
class Fit:
    """prepares everything that does not depend on the correction exponents or the priors"""
    def __init__(s,D_,rows,syst=0.0):
        s.D_=D_; s.R=rows; s.ms=[m for m in D_.ms if any(r[0][0]==m for r in rows)]; n=len(rows); s.y=np.array([D_.y[r[0]][r[1]] for r in rows]); s.e=np.array([D_.e[r[0]][r[1]] for r in rows]); s.L=np.array([r[0][1] for r in rows],float); s.k=np.array([r[3] for r in rows]); s.mi=np.array([s.ms.index(r[0][0]) for r in rows]); io=np.array([r[2] for r in rows]); u,s.oi=np.unique(io,return_inverse=True); s.u=u; s.no=len(u); s.K4=D_.K4[io]; s.K6=D_.K6[io]
        s.Q=np.zeros((n,n)); s.ldC=0.0; s.blocks={}
        for i,r in enumerate(rows): s.blocks.setdefault(r[0],[]).append(i)
        for q,ix in s.blocks.items():
            ix=np.array(ix); c=D_.rho[np.ix_(io[ix],io[ix])]; ev,U=np.linalg.eigh(c); c=(U*np.maximum(ev,.05))@U.T; e=s.e[ix]; C=c*np.outer(e,e)+np.eye(len(ix))*syst**2; ch=np.linalg.cholesky(C); s.ldC+=2*np.log(np.diag(ch)).sum(); s.Q[np.ix_(ix,ix)]=sl.solve_triangular(ch,np.eye(len(ix)),lower=True)
        s.yw=s.Q@s.y; G=np.zeros((n,s.no)); G[np.arange(n),s.oi]=1; s.Gw=s.Q@G; s.ds=np.ones(len(s.ms)) # relative size of d_n per model (1 in the two-model fits; coupling() sets it to the relative cubic amplitude)
    def basis(s,t,w):
        k,K4,K6=s.k,s.K4,s.K6
        return {'iw':lambda:k**w,'cw':lambda:K4*k**w,'q':lambda:K4**2*k**(2*w),'h':lambda:K6*k**4}[t]() if t in ('iw','cw','q','h') else (k**float(t[1:]) if t[0]=='i' else K4*k**float(t[1:]))
    def assemble(s,terms,w):
        cols=[2*np.log(s.L/16)]; nm=['alpha']; pr=[0.0]
        for q in range(1,len(s.ms)): cols.append(1.0*(s.mi==q)); nm.append(f'A[{s.ms[q]}]'); pr.append(0.0)
        for t in terms:
            t_,p=(t.split('~')+['0'])[:2]
            if t_[0]=='M': cols.append(s.basis(t_[1:],w)); nm.append(f'{t_}[all]'); pr.append(float(p)); continue
            b=s.basis(t_,w)
            for q in range(len(s.ms)): cols.append(b*(s.mi==q)); nm.append(f'{t_}[{s.ms[q]}]'); pr.append(float(p))
        X=s.Q@np.array(cols).T; dn=s.Q@(np.eye(s.no)[s.oi]*((16/s.L)**w*s.ds[s.mi])[:,None]); Aw=np.hstack([X,s.Gw,dn]); return Aw,nm,np.array(pr)
    def coupling(s,terms=('i2','i4~.05','cw','c4~.3','iw~.1'),it=3,**kw):
        """to first order the response d_n of the low modes is proportional to the coupling of the model: scale it with the measured cubic amplitude cw (mean 1)"""
        for _ in range(it): o=s.run(list(terms),**kw); d=dict(zip(o['nm'],o['p'])); c=np.array([d[f'cw[{m}]'] for m in s.ms]); s.ds=c/c.mean()
        return s.ds
    def solve(s,Aw,F0,b0,yy,pr,sd,sdp=0.0):
        # width of d_n: sd (2/|n|)^sdp, sdp=0 in the protocol fits
        sn=sd*(2/np.sqrt(s.D_.n2[s.u]))**sdp; np_=len(pr); g=np.concatenate([np.array([1/q**2 if q>0 else 0.0 for q in pr]),np.zeros(s.no),1/sn**2 if sd>0 else np.full(s.no,1e30)]); F=F0+np.diag(g); c=sl.cho_factor(F,lower=True); p=sl.cho_solve(c,b0); c2=yy-b0@p; reml=c2+s.ldC+2*np.log(np.diag(c[0])).sum()+2*np.log(pr[pr>0]).sum()+(2*np.log(sn).sum() if sd>0 else -s.no*np.log(1e30)); return p,c,c2,reml
    def run(s,terms,w='auto',sds=(.005,.01,.015,.02,.03,.04,.05,.07,.1,.14),a0=None,nb=0,seed=1,sdp=0.0):
        """profile over sd (REML); self-consistent w; returns dict"""
        al=a0 or 0.95/s.D_.D; best=None
        for it in range(4 if w=='auto' else 1):
            ww=2-2*al if w=='auto' else float(w); Aw,nm,pr=s.assemble(terms,ww); F0=Aw.T@Aw; b0=Aw.T@s.yw; yy=float(s.yw@s.yw); best=None
            for sd in sds:
                p,c,c2,reml=s.solve(Aw,F0,b0,yy,pr,sd,sdp)
                if best is None or reml<best[3]: best=(p,c,c2,reml,sd)
            if abs(best[0][0]-al)<2e-5: break
            al=float(np.clip(best[0][0],.02,.45))
        p,c,c2,reml,sd=best; np_=len(pr); Ci=sl.cho_solve(c,np.eye(len(p))[:,:np_]); e=np.sqrt(np.diag(Ci[:np_,:np_])); nflat=int((pr==0).sum())+s.no
        o=dict(alpha=p[0],err=e[0],p=p[:np_],e=e,nm=nm,c2=c2,nd=len(s.y)-nflat,reml=reml,sd=sd,w=ww,pr=pr,n=len(s.y),res=s.yw-Aw@p,full=p)
        if nb:
            g=(Ci.T@Aw.T)@s.Q; rng=np.random.default_rng(seed); Y=np.zeros((nb,len(s.y)))
            for q,ix in s.blocks.items():
                _,B,W=s.D_.sets[q]; b=B[:,[s.R[i][1] for i in ix]]; n=len(W); I=rng.integers(0,n,(nb,n)); wt=W[I]; Y[:,ix]=np.log(np.einsum('abc,ab->ac',b[I],wt)/wt.sum(1)[:,None])
            P=Y@g.T; o['stat']=P[:,0].std(); o['se']=P.std(0)
        return o
def fmt(o,D):
    b=1/D; return f"alpha={o['alpha']:.4f} +- {o['err']:.4f}"+(f" (stat {o['stat']:.4f})" if 'stat' in o else '')+f" (alpha-1/d)/err={(o['alpha']-b)/o['err']:+.1f} chi2/ndf={o['c2']:.0f}/{o['nd']} sd={o['sd']} w={o['w']:.3f} rows={o['n']}"
def coef(o): return ' '.join(f"{n}={v:.3f}({q:.3f})" for n,v,q in list(zip(o['nm'],o['p'],o['e']))[1:])
