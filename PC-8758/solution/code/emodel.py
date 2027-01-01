#!/usr/bin/env python3
"""d=3: isotropic k^w amplitudes of the two models tied to the measured isotropic part of the fourth order of v(u): iw_m = E r_m cw_m, r_m = isotropic/cubic ratio of the tilt coefficients (src/tilt_fit2.py), cw_m the cubic amplitude of ln P, E one universal number (free or with a prior).
 usage: emodel.py D models Lmin kmax q r1,r0 cw1,cw0 [w or auto]"""
import sys,numpy as np
sys.path.insert(0,'./src'); from gls import Data,Fit
D=int(sys.argv[1]); ms=sys.argv[2].split(','); Lm=int(sys.argv[3]); km=float(sys.argv[4]); q=sys.argv[5]; r=np.array([float(x) for x in sys.argv[6].split(',')]); cw=np.array([float(x) for x in sys.argv[7].split(',')]); w=sys.argv[8] if len(sys.argv)>8 else 'auto'
X=Data(D,ms,[8,12,16,24,32,48,64,96,128,192,256]); F=Fit(X,X.select(kmax=km,Lmin=Lm)); wt=r*cw; b0=F.basis
F.basis=lambda t,ww: F.k**ww*wt[F.mi] if t=='iE' else b0(t,ww)
SD=(.0025,.005,.0075,.01,.015,.02,.03,.04)
for nm,T in (('E free, b = 0',['MiE']),('E free, common b free',['MiE',f'Mi{q}']),('E free, b per model (.3)',['MiE',f'i{q}~.3']),('E ~ 0 +- 3, common b free',['MiE~3',f'Mi{q}'])):
    o=F.run(['i2','i4~.05','cw','c4~.3','q~.3','h~.3']+T,w=w if w=='auto' else float(w),sds=SD); d=dict(zip(o['nm'],zip(o['p'],o['e']))); print(f"d={D} r={list(r)} w={o['w']:.2f} {nm}: alpha {o['alpha']:.4f}({1e4*o['err']:.0f}) chi2 {o['c2']:.0f}/{o['nd']} -2lnL {o['reml']:.1f} "+' '.join(f'{n} {v:+.3f}({e:.3f})' for n,(v,e) in d.items() if n[:2] in ('Mi','i0') or n[:3]=='cw['),flush=True)
