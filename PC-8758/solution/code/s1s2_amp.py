#!/usr/bin/env python3
"""amplitudes of the fast terms that the two explanations of src/s1s2.py need (d = 3 and 4, w = 1.2 and 1.4, prior .1 on the k^w amplitude and none), and the cost of the prior. usage: s1s2_amp.py"""
import sys,numpy as np
src=open('./src/s1s2.py').read().split('\np=P(X)\n')[0]
for D,Lm,ref,er,q in (('3','24','.3135','.0015','0.63'),('4','24','.2537','.0008','0.5')):
    for iw in ('0.1','free'):
        sys.argv=['s1s2.py',D,'1,0',Lm,'0.8',ref,er,f'q={q}',f'iw={iw}','lo=.03','hi=.03','na=40']; g={}; exec(compile(src,'s1s2','exec'),g); g['SD']=(.0035,.005,.007,.0085,.01,.0125,.017,.025,.04); g['W']=np.array([1.15,1.2,1.25,1.35,1.4,1.45,1.5,1.55]); p=g['P'](g['X'])
        for w in (1.2,1.4):
            r=p.test(w,2)
            for nme,al,b in (('S2',r['a2'],0),('S1',r['a1'],2)):
                m=p.mean(al,b,w); d=dict(zip(m['nm'],m['p'])); print(f"d={D} iw {iw} w={w} {nme}: alpha {al:.4f} "+' '.join(f'{k}={d[k]:+.3f}' for k in d if k[:2] in ('iw','i2','cw','i0','Mi'))+f" T {r['T']:+.1f} penalty iw {sum((d[k]/.1)**2 for k in d if k[:2]=='iw') if iw!='free' else 0:.1f}")
