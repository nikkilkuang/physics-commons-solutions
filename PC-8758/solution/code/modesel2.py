#!/usr/bin/env python3
"""d=4: how the conclusions depend on the modes used. Rows: window k <= 0.8, 0.6, 0.5; modes of the main fits (|n| <= 64 kmax/2pi, weight n0 = 150 of the class averages in the correlation matrix) or all modes measured at two sizes (n0 = 150, 1000).
 Columns: (a) with free k^w amplitude and its distance from the published value; (b2) and its distance from 1/d in errors, without and with two higher cubic terms; one slow amplitude b for both models without prior, in errors from zero.
 Writes solution/tables/headline_mw.json (only without Lmax). usage: modesel2.py [D models Lmin [Lmax]]"""
import sys,json,numpy as np
sys.path.insert(0,'./src'); from gls import Data,Fit
D=int(sys.argv[1]) if len(sys.argv)>1 else 4; ms=(sys.argv[2] if len(sys.argv)>2 else '1,0').split(','); Lm=int(sys.argv[3]) if len(sys.argv)>3 else 24; PUB=(.2537,.0008); LX=int(sys.argv[4]) if len(sys.argv)>4 else 10**9
c=['i2','i4~.05','cw','c4~.3']; qh=['q~.3','h~.3']; w1=['iw~.1']; SD=(.005,.01,.015,.02,.03,.04,.05,.07,.1,.14); S2=(.0025,.005,.0075)+SD[1:]
FO={'a':c+w1,'afree':c+['iw'],'b2':c+w1+['i0.5~.3'],'b2qh':c+w1+['i0.5~.3']+qh,'bc':c+w1+['Mi0.5'],'bcqh':c+w1+['Mi0.5']+qh}
X={n0:Data(D,ms,[L for L in (8,12,16,24,32,48,64,96,128,192,256) if L<=LX],n0=n0) for n0 in (150.,1000.)}; J={}
print('| window | modes | n0 | number of modes | (a), free amplitude of k^(2 - 2 alpha) | published value is higher by | (b2) | errors above 1/4 | (b2) with two higher cubic terms | errors above 1/4 | one slow amplitude b for both models, no prior | errors from zero | the same with two higher cubic terms | errors from zero |'); print('|'+'---|'*14)
for km,rows in ((.8,(('main',150.),('all',150.),('all',1000.))),(.6,(('main',150.),('all',1000.))),(.5,(('main',150.),('all',1000.)))):
    for sel,n0 in rows:
        F=Fit(X[n0],X[n0].select(kmax=km,Lmin=Lm,n2max=None if sel=='main' else 1e9)); r={}
        for k,T in FO.items():
            o=F.run(T,sds=S2 if k.endswith('qh') else SD); r[k]=e=dict(alpha=float(o['alpha']),err=float(o['err']),c2=float(o['c2']),nd=int(o['nd']),dev=float((o['alpha']-1/D)/o['err']),pub=float((PUB[0]-o['alpha'])/np.hypot(o['err'],PUB[1])))
            i=[j for j,n in enumerate(o['nm']) if n.startswith('Mi')]
            if i: e.update(b=float(o['p'][i[0]]),eb=float(o['e'][i[0]])); e['bz']=e['b']/e['eb']
            J[f'{sel}{n0:.0f}k{km*100:.0f}.{k}']=e
        f=lambda k:f"{r[k]['alpha']:.4f}({r[k]['err']*1e4:.0f})"; g=lambda k:f"{r[k]['b']:+.3f}({r[k]['eb']*1e3:.0f})"
        print(f"| k <= {km} | {'of the main fits' if sel=='main' else 'all'} | {n0:.0f} | {F.no} | {f('afree')} | {r['afree']['pub']:+.1f} | {f('b2')} | {r['b2']['dev']:+.1f} | {f('b2qh')} | {r['b2qh']['dev']:+.1f} | {g('bc')} | {r['bc']['bz']:.1f} | {g('bcqh')} | {r['bcqh']['bz']:.1f} |",flush=True)
if LX>10**8: json.dump(J,open('./solution/tables/headline_mw.json','w'),indent=1)
