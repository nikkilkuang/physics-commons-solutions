#!/usr/bin/env python3
"""T = -2 ln L(S1) + 2 ln L(S2) of src/s1s2.py with the same fixed exponent w of the fast terms in both explanations (width of d_n: best for each), prior .1 on the k^w amplitude and without prior. usage: s1s2_fixw.py D Lmin kmax ref err q"""
import sys,numpy as np
D,Lm,km,ref,er,q=sys.argv[1:7]; src=open('./src/s1s2.py').read().split('\np=P(X)\n')[0]; W=(1.1,1.2,1.3,1.4,1.5,1.6,1.7)
for iw in ('0.1','free'):
    sys.argv=['s1s2.py',D,'1,0',Lm,km,ref,er,f'q={q}',f'iw={iw}','lo=.066' if D in '56' else 'lo=.04','hi=.04','na=60']; g={}; exec(compile(src,'s1s2','exec'),g); g['SD']=(.0035,.005,.007,.0085,.01,.0125,.017,.025,.04); o=[]
    for w in W: g['W']=np.array([w-.025,w,w+.025]); p=g['P'](g['X']); r=p.test(w,2); o.append(f"w={w}: T {r['T']:+.1f} (a2 {r['a2']:.4f}, b1 {r['b1'][0]:+.2f}, L2 {r['L2']:.1f})")
    print(f'd={D} L>={Lm} k<={km} prior of the k^w amplitude {iw}: '+'; '.join(o),flush=True)
