# Saturns (1.12,1.25): are there solutions between kappa=0.70 and 1.33?  repeat the comparison with (1.12,1) with all z<0.1
import json,numpy as np
D='scratch/review8/solution/data/'; d=json.load(open(D+'rows_saturns.json'))['rows']; zof=lambda r:r['xi2']*min(1.,r['S']**(2/3))
for t in ('TK112b','TK112c','TK112d','TK140a','TK140b','TK200a','TK200b'):
    print(t,' '.join('(%.3f,%.2f,z%.0e)'%(r['kap'],r['O2'],zof(r)) for r in d[t]))
import runpy,io,contextlib
src=open('sat.py').read().split("print('Saturns 1.12')")[0].replace('zc=.01','zc=.1')
buf=io.StringIO()
with contextlib.redirect_stdout(buf): g={}; exec(src,g)
g['test'](1.12,1.,1.25,(.5,1.,1.25),(.777,.82,.9,1.0,1.137,1.25,1.4),2.081); g['test'](2.,0.,1.,(1.,1.8),(2.185,2.5,3.0),4.0); g['test'](1.4,0.,.7,(.7,1.3),(1.546,1.7),2.0)
