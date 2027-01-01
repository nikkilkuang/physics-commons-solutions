import sys, numpy as np; sys.path.insert(0,'solution/code'); sys.dont_write_bytecode=True
from tables6 import *; from check_text_numbers import lead
from r3_23_cache_readonly import readonly; R,l=readonly();   # read-only access to the project's cache
A=[]
for t in R:
    for r in R[t]:
        if r['O2']!=0: continue
        try: A.append(lead(r['delta']+r['J1'],r['J1'])[:2]+(r['ratio'],))
        except ValueError: pass
A=np.array(A); k=A[:,1]<=.1; A=A[k]; print('eps<=0.1: n=%d, R %.4f..%.4f, eps %.4f..%.4f'%(len(A),A[:,0].min(),A[:,0].max(),A[:,1].min(),A[:,1].max()))
print('rings with R<0.2:',[tuple(np.round(a,4)) for a in A[A[:,0]<.2]]); print('five smallest R:',np.round(np.sort(A[:,0])[:5],4))
for a,b in ((0,.2),(.2,.5),(.5,1),(1,2),(2,3),(3,4),(4,6)):
    q=A[(A[:,0]>=a)&(A[:,0]<b)]
    if len(q): e=np.sort(q[:,1]); print('R %.1f-%.1f n=%3d  eps %.4f..%.4f  largest gap in eps %.4f'%(a,b,len(q),e[0],e[-1],np.diff(e).max() if len(e)>1 else 0))
