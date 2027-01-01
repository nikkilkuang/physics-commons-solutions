"""Stored windows of all kinds computed again with the present zeros.py and compared with the lists zero by zero.   usage: test_recompute.py [--short]"""
import os; os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import sys, time, glob, numpy as np, zeros
from semiop import SemiOp
J=[('d8_A2_full',150.,(3,1,6)),('d6_A2_full',9000.,(3,1,4)),('d6_E_full',7000.,(3,1,4)),('d6_T2_full',5000.,(3,1,4)),('d6_T2_full',9000.,(3,1,4)),('d8_T1_full',9000.,(3,1,4)),('d10_T1_full',9500.,(3,1,4)),
   ('d6_T1_log',5e4,(4,1,4)),('d6_T1_log',1.05e5,(4,1,4)),('d10_E_log',1.0e5,(3,1,4)),('d6_A2_log',1.0e6,(5,1,4)),('d8_E_log',1.1e6,(4,1,4)),('d10_T2_ext',2.4e6,(5,1,4)),('d6_A2_ext',1.3e6,(6,1,4)),('d6_T2_log',1.1e6,(5,1,4)),('d8_T2_ext',1.1e7,(5,1,4))]
if '--short' in sys.argv: J=J[:12]
tot=0; worst=0; bad=0
for name,k,mqn in J:
    for f in sorted(glob.glob(f'../data/{name}_*.npz')):
        q=np.load(f); runs=q['runs']; h=float(q['half']); C=float(q['C']); i=int(np.argmin(abs((runs[:,0]+runs[:,1])/2-k))) if len(runs)>1 else 0
        if runs[:,0].min()<=k<=runs[:,1].max(): break
    c=runs[i,0]+h*(2*int((min(max(k,runs[i,0]+1e-6),runs[i,1]-1e-6)-runs[i,0])/(2*h))+1); z=q['z'][q['run']==i]; z=z[abs(z.real-c)<=h]          # the window of the list that contains k (or the nearest one)
    t=time.time(); S=SemiOp(float(q['d']),*mqn); info={}; zeros._rk.clear(); y=zeros.window_block(S,str(q['irr']),c-0.5j*C,h,C,info=info)
    D=abs(z[:,None]-y[None]); w=max(D.min(1).max(),D.min(0).max()); tot+=len(z); worst=max(worst,w); bad+=len(z)!=len(y)
    print(f"{os.path.basename(f)} {mqn} k={c:.2f} half width {h}: {len(z)} zeros in the list, {len(y)} now, winding number {info['winding']}, largest distance {w:.1e}; block {info['r']} of {len(S.W)*S.Np*{'A1':1,'A2':1,'E':2,'T1':3,'T2':3}[str(q['irr'])]}, residual {info['res']:.0e}, largest eigenvalue outside {info['out']:.3f}, {time.time()-t:.0f} s",flush=True)
print(f"{len(J)} windows, {tot} zeros, {bad} windows with a different number, largest distance {worst:.1e}"); sys.exit(bad>0)
