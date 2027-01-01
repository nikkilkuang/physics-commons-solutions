#!/usr/bin/env python3
"""d = 4, form (b2): two changes at once, all modes of the window (measured at two sizes) and a prior for the k^(2 - 2 alpha) amplitude that is centred at -.1 or -.2 in both models (width .1), against each change alone. Exploratory, 2027-01-01 03:10 UTC, after the data had been seen.
 Prints a table and writes solution/tables/headline_cb.json (main150, all150, all1000; c0, c10, c20 = centres 0, -.1, -.2). usage: combo4.py"""
import sys,json,numpy as np; sys.path.insert(0,'./src'); from gls import Data,Fit
C=['i2','i4~.05','cw','c4~.3','iw~.1','i0.5~.3']; SZ=[8,12,16,24,32,48,64,96,128,192,256]; J={}
print('| modes | n0 | number of modes | centre 0 | centre -0.1 | centre -0.2 |\n|'+'---|'*6)
for n0,sel in ((150.,None),(150.,1e9),(1000.,1e9)):
    X=Data(4,['1','0'],SZ,n0=n0); F=Fit(X,X.select(kmax=.8,Lmin=24,n2max=sel)); y0=F.yw.copy(); r=[]
    for c in (0,-.1,-.2):
        al=.95/4
        for _ in range(5): w=2-2*al; F.yw=y0-F.Q@(c*F.k**w); o=F.run(C,w=w); al=o['alpha']
        F.yw=y0; J[f"{'all' if sel else 'main'}{n0:.0f}c{abs(c)*100:.0f}"]=dict(alpha=float(al),err=float(o['err']),dev=float((al-.25)/o['err']),c2=float(o['c2']),nd=int(o['nd'])); r.append(f"{al:.4f}({o['err']*1e4:.0f}); {(al-.25)/o['err']:+.1f}; chi^2 {o['c2']:.0f}/{o['nd']}")
    print(f"| {'all' if sel else 'of the main fits'} | {n0:.0f} | {F.no} | "+' | '.join(r)+' |',flush=True)
json.dump(J,open('./solution/tables/headline_cb.json','w'),indent=1)
