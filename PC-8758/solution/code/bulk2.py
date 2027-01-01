#!/usr/bin/env python3
"""spectrum-constrained fit with a slow term (first look): s_n = S0 - (d+2 alpha) ln|n| + finite-size part that decays with |n|. usage: bulk2.py D models kmax Lmin 'terms1;terms2;...' [x-list] [nfree] [y]"""
import sys,numpy as np
sys.path.insert(0,'./src'); from gls import Data,Fit; from bulkfit import fit,PT
D=int(sys.argv[1]); ms=sys.argv[2].split(','); km=float(sys.argv[3]); Lm=int(sys.argv[4]); T=sys.argv[5].split(';'); xs=[float(v) for v in sys.argv[6].split(',')] if len(sys.argv)>6 else [1.2,1.8,2.5]; nf=float(sys.argv[7]) if len(sys.argv)>7 else 2.0; y=float(sys.argv[8]) if len(sys.argv)>8 else 2.0
X=Data(D,ms,[8,12,16,24,32,48,64,96,128,192,256]); R=X.select(kmax=km,Lmin=Lm)
for t in T:
    tt=PT+[v for v in t.split(',') if v]; O=[fit(X,R,x=x,terms=tt,nfree=nf,y=y,sds=(.005,.01,.02,.03,.05)) for x in xs]; r=np.array([o['reml'] for o in O]); i=int(r.argmin()); o=O[i]
    sl=' '.join(f'{n}={v:+.3f}({e:.3f})' for n,v,e in zip(o['nm'],o['p'],o['e']) if n.split('[')[0].split('~')[0] in ('iw','i2','a1','a2') or n[0]=='M' or n.startswith('i0') or n.startswith('i1'))
    print(f"D={D} k<={km} L>={Lm} +{t:10s} x={xs[i]} alpha={o['alpha']:.4f}({o['err']:.4f}) chi2={o['c2']:.0f}/{o['nd']} tau={o['tau']} sd={o['sd']} REML={o['reml']:.1f} | {sl}",flush=True)
