"""Coverage of the [N] claim of 4.3 (S_ring<S*_K for eps<=0.1, 0.2<=R<=5.9) and the inputs of (3.4) on the stored rings of Sec. 6 (data not reviewed here). Reads solution/data through the project's tables6.py."""
import sys, numpy as np; sys.path.insert(0,'solution/code'); sys.dont_write_bytecode=True
from tables6 import *; from check_text_numbers import lead
from r3_23_cache_readonly import readonly; R,l=readonly();   # read-only access to the project's cache
A=[]; B=[]
for t in R:
    for r in R[t]:
        a=(-(3+8*r['delta']/pi)+np.sqrt((3+8*r['delta']/pi)**2+32*r['delta']/pi))/2; Jh=pi*a*a/(4*(1-a)**2)
        B.append((r['J1']/Jh,r['Phi'],r['O1'],r['O2'],r['ratio'],r['kap']))
        if r['O2']!=0: continue
        try: A.append(lead(r['delta']+r['J1'],r['J1'])[:2]+(r['ratio'],))
        except ValueError: pass
A=np.array(A); B=np.array(B); print('rings: %d, singly spinning with leading-order inverse: %d'%(len(B),len(A)))
print('min J1/Jhat %.3f  min Phi %.3g  min Omega1 %.4f  max S/S* %.3f'%(B[:,0].min(),B[:,1].min(),B[:,2].min(),B[:,4].max()))
edges=[0,.03,.05,.055,.06,.07,.08,.09,.1]; Rb=[.2,.5,1,2,3,4,5,6]
print('number of stored rings per (R,eps) cell; columns eps bins',edges)
for a,b in zip(Rb,Rb[1:]): print('R %.1f-%.1f '%(a,b),[int(((A[:,0]>=a)&(A[:,0]<b)&(A[:,1]>=c)&(A[:,1]<d)).sum()) for c,d in zip(edges,edges[1:])])
k=A[:,0]>4.1; print('R>4.1: eps range %.4f..%.4f, n=%d;  smallest eps of all: %.4f; R<0.2: n=%d'%(A[k,1].min(),A[k,1].max(),k.sum(),A[:,1].min(),(A[:,0]<.2).sum()))
