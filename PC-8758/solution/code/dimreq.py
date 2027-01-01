#!/usr/bin/env python3
"""how much must the isotropic correction change between d=2 (alpha known) and d=D for a given alpha(D)? dimdiff.py for several assumed values; only the change of the common part and of the half difference of the two models, between k0=0.8 and small k.
 usage: dimreq.py D:Lmin:alpha:label ...   (alpha is fixed with error 0.0004)"""
import sys,re,subprocess
print('| d | assumed alpha(d) | change of the common part at k = 0.1; 0.2; 0.3 | change of the half difference of the models at k = 0.1; 0.2; 0.3 |\n|---|---|---|---|')
for a in sys.argv[1:]:
    D,L,al,lab=a.split(':'); o=subprocess.run([sys.executable,'./src/dimdiff.py','1,0','2:32:0.3869:0.0004',f'{D}:{L}:{al}:0.0004'],capture_output=True,text=True).stdout; r={x.split('|')[1].strip():[v.strip() for v in x.split('|')[2:-1]] for x in o.split('\n') if x.startswith('| 0.')}; K=('0.1','0.2','0.3'); f=lambda j: '; '.join(r[k][j].replace('(0.','(0.') for k in K); print(f'| {D} | {al} ({lab}) | {f(-2)} | {f(-1)} |',flush=True)
