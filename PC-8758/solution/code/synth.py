#!/usr/bin/env python3
"""Test of the estimator on synthetic data with known alpha: same (model, L, orbit) design, same data covariance as the real data, truth drawn from a wider family than the fit:
 random d_n (sd), random i4, c4, iw, a K6 k^4 term, a K4^2 k^(2w) term and a slow term k^1.3 (small). Reports mean pull and coverage of the quoted total error. usage: synth.py D models L-list kmax terms sd ntrial alpha"""
import sys,numpy as np
sys.path.insert(0,'./src'); from fitk import Data,basis; from fitg import corr; from fitr import build,solve
D=int(sys.argv[1]); ms=sys.argv[2].split(','); Ls=[int(x) for x in sys.argv[3].split(',')]; km=float(sys.argv[4]); T=sys.argv[5].split(','); sd=float(sys.argv[6]); nt=int(sys.argv[7]); a0=float(sys.argv[8])
D_=Data(D,ms,Ls); rho=corr(D_); R=D_.rows(km); w=2-2*a0; rng=np.random.default_rng(7)
X,y,C,V,nm,np_,sets,PR=build(D_,R,ms,T,w,rho,.2,sd,0.0); ch=np.linalg.cholesky(C); L=np.array([r[1] for r in R],float); k=np.array([r[3] for r in R]); K4=np.array([r[4] for r in R]); K6=np.array([r[5] for r in R]); mi=np.array([ms.index(r[0]) for r in R]); ob={o:i for i,o in enumerate(sorted({r[2] for r in R}))}; oi=np.array([ob[r[2]] for r in R])
for name,cfg in {'nominal':dict(iw=.03,i4=.03,c4=.15,sdt=.012,h=0,q=0,s=0),'extra shapes':dict(iw=.03,i4=.03,c4=.15,sdt=.012,h=.2,q=.2,s=0),'slow term':dict(iw=.03,i4=.03,c4=.15,sdt=.012,h=0,q=0,s=.02),'larger d_n':dict(iw=.03,i4=.03,c4=.15,sdt=.03,h=.2,q=.2,s=0)}.items():
    pl=[];es=[]
    for _ in range(nt):
        t=2*a0*np.log(L/16); f=rng.normal(size=20)
        for m in range(len(ms)):
            g=rng.normal(size=8); i2=.05+.1*(ms[m]=='0'); t=t+(mi==m)*(i2*k**2+cfg['iw']*(f[0]+.5*g[0])*k**w+cfg['i4']*(f[1]+.5*g[1])*k**4+(.6+.03*g[2])*K4*k**w+cfg['c4']*(f[2]+.3*g[3])*K4*k**4+cfg['h']*(f[3]+.3*g[4])*K6*k**4+cfg['q']*(f[4]+.3*g[5])*K4*K4*k**(2*w)+cfg['s']*(f[5]+g[6])*k**1.3)
        t=t+(rng.normal(size=len(ob))*cfg['sdt'])[oi]*(16/L)**w; yy=t+ch@rng.normal(size=len(t)); p,e,c2,rl,g_,r,Wr=solve(X,yy,C,V); pl.append(p[0]-a0); es.append(e[0])
    pl=np.array(pl); es=np.array(es); print(f'd={D} m={",".join(ms)} L={sys.argv[3]} k<={km} [{sys.argv[5]}] sd={sd} truth: {name:13s} bias={pl.mean():+.4f} scatter={pl.std():.4f} quoted={es.mean():.4f} within 1 sigma {np.mean(abs(pl)<es):.2f}, 2 sigma {np.mean(abs(pl)<2*es):.2f}')
