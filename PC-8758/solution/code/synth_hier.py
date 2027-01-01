#!/usr/bin/env python3
"""test of error (c) (slow term learned from the spread of ten models, headline.py) on synthetic data with the design, errors and correlations of the real d=5 data.
 truth: alpha=0.2, all other parameters from a fit of the real data, d_n random (sd .015), plus a slow term b_m k^p_true with b_m = b0 + N(0,s^2); b0 given or 'r' = drawn from N(0,s^2).
 usage: synth_hier.py nsets p_true p_fit s b0|r seed"""
import sys,numpy as np,time
sys.path.insert(0,'./src'); from gls import Data,Fit
N=int(sys.argv[1]); pt=float(sys.argv[2]); pf=float(sys.argv[3]); s=float(sys.argv[4]); b0=sys.argv[5]; rng=np.random.default_rng(int(sys.argv[6])); D=5; ms='0,1,2,3,0p3,1p1,1p3,1p7,2p3,2p7'.split(',')
X=Data(D,ms,[8,12,16,24,32,48,64]); R=X.select(kmax=.8,Lmin=16); G=Fit(X,R); PT=['i2','i4~.05','cw','c4~.3','iw~.1']; o=G.run(PT); w=1.6; Aw,nm,pr=G.assemble(PT,w); A=np.linalg.solve(G.Q,Aw); p=o['full'].copy(); p[0]=.2
no=G.no; nd=len(p)-no; base=A[:,:nd]@p[:nd]; Li=np.linalg.inv(G.Q); T_=lambda t,tau:[f'{t}~{tau}',f'M{t}~{tau}']; TW=[.05,.1,.2]; TS=[0,.03,.07,.12,.2,.3,.4]; gw=lambda T: np.gradient(np.array(T,float))/np.gradient(np.array(T,float)).sum(); t0=time.time(); res=[]
f=(16/G.L)**w
for it in range(N):
    c=(rng.normal(0,s) if b0=='r' else float(b0)); b=c+rng.normal(0,s,len(G.ms)); dn=rng.normal(0,.015,no); y=base+dn[G.oi]*f+b[G.mi]*G.k**pt+Li@rng.normal(size=len(base)); G.y=y; G.yw=G.Q@y; V=np.zeros((len(TW),len(TS),3))
    for i,tw in enumerate(TW):
        for j,ts in enumerate(TS): q=G.run(['i2','i4~.05','cw','c4~.3']+T_('iw',tw)+(T_(f'i{pf:g}',ts) if ts else []),sds=(.01,.015,.02)); V[i,j]=q['alpha'],q['err'],q['reml']
    W=np.exp(-(V[...,2]-V[...,2].min())/2)*gw(TW)[:,None]*gw(TS)[None]; W/=W.sum(); a=(W*V[...,0]).sum(); e=np.sqrt((W*(V[...,1]**2+(V[...,0]-a)**2)).sum()); q=G.run(PT,sds=(.01,.015,.02)); res.append((a,e,q['alpha'],q['err'],(W.sum(0)*TS).sum()))
r=np.array(res); d=r[:,0]-.2; z=d/r[:,1]; zp=(r[:,2]-.2)/r[:,3]
print(f'truth: slow term k^{pt:g}, common part {b0}, spread {s:g}; fit k^{pf:g}; {N} sets, {time.time()-t0:.0f} s | error (c): bias {d.mean():+.4f}({d.std(ddof=1)/N**.5:.4f}) scatter {d.std(ddof=1):.4f} quoted {r[:,1].mean():.4f} within 1 sigma {np.mean(abs(z)<1)*100:.0f} %, 2 sigma {np.mean(abs(z)<2)*100:.0f} %, mean learned width {r[:,4].mean():.3f} | protocol fit (all models): bias {(r[:,2]-.2).mean():+.4f} scatter {r[:,2].std(ddof=1):.4f} quoted {r[:,3].mean():.4f} within 1 sigma {np.mean(abs(zp)<1)*100:.0f} %, 2 sigma {np.mean(abs(zp)<2)*100:.0f} %')
