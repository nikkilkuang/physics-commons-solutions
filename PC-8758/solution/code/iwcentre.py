#!/usr/bin/env python3
"""alpha in the forms (a) and (b2) when the isotropic k^(2-2alpha) amplitude of both models has a prior with a centre c different from zero (width .1 and .02), and with free amplitude. The term c k^w is subtracted from ln P with the self-consistent w. The values of (b2) with centres -.2, -.1, +.1 (width .1) go to solution/tables/headline_iwc.json (key d<D>: m02, em02 (error), um02 (95 % limit), sm02 (alpha - 1/d in errors), ...; m02a, m02b: centre -.2 for m = 1 only and for m = 0 only). usage: iwcentre.py D Lmin kmax [q (slow exponent, .5)]"""
import sys,numpy as np; sys.path.insert(0,'./src'); from gls import Data,Fit
D=int(sys.argv[1]); Lm=int(sys.argv[2]); km=float(sys.argv[3]); q=sys.argv[4] if len(sys.argv)>4 else '0.5'; X=Data(D,['1','0'],[8,12,16,24,32,48,64,96,128,192,256]); F=Fit(X,X.select(kmax=km,Lmin=Lm)); y0=F.yw.copy(); C=['i2','i4~.05','cw','c4~.3']+(['q~.3','h~.3'] if D in (2,3) else [])
mod=np.array([r[0][0] for r in F.R])
def run(T,c):
    al=.95/D
    if isinstance(c,tuple): c=np.where(mod=='1',c[0],c[1]).astype(float) # different centres for m = 1 and m = 0
    for _ in range(5): w=2-2*al; F.yw=y0-F.Q@(c*F.k**w); o=F.run(T,w=w); al=o['alpha']
    F.yw=y0; return o
import json,os
J='./solution/tables/headline_iwc.json'; K={}
def g(o,t): return '/'.join(f'{v:+.2f}' for n,v in zip(o['nm'],o['p']) if n.startswith(t))
for nm,S in (('(a)',[]),('(b2)',[f'i{q}~.3']),('common b free',[f'Mi{q}'])):
    o=run(C+['iw']+S,0); print(f"d={D} {nm:14s} iw free: alpha {o['alpha']:.4f}({1e4*o['err']:.0f}) iw {g(o,'iw')} b {g(o,'i'+q+'[') or g(o,'Mi')} chi2 {o['c2']:.0f}")
    if nm=='(a)': z=[run(C+['iw~.1'],c)['alpha'] for c in (0,-.2)]; K['fa02']=round(float(z[1]-z[0]),5) # change of form (a) when the centre of the prior is moved from 0 to -.2 in both models
    if nm=='(b2)':
        for c,k in ((-.2,'m02'),(-.1,'m01'),(.1,'p01'),((-.2,0.),'m02a'),((0.,-.2),'m02b')): o=run(C+['iw~.1']+S,c); K[k]=round(float(o['alpha']),5); K['e'+k]=round(float(o['err']),5); K['u'+k]=round(float(o['alpha']+1.645*o['err']),4); K['s'+k]=round(float((o['alpha']-1/D)/o['err']),2)
    for wd in ('.1','.02'): print(f"d={D} {nm:14s} prior width {wd}: "+'; '.join(f"c={c:+.1f}: {o['alpha']:.4f}({1e4*o['err']:.0f}) b {g(o,'i'+q+'[') or g(o,'Mi')} chi2 {o['c2']:.0f}" for c in (-.4,-.3,-.2,-.1,0,.1) for o in [run(C+[f'iw~{wd}']+S,c)]),flush=True)

A=json.load(open(J)) if os.path.exists(J) else {}; A[f'd{D}']=K; json.dump(A,open(J,'w'),indent=1)
