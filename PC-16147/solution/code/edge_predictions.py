"""To which zeros belong the predictions of test_complete_k1000.py that lie next to an edge of the region and have no stored pole? Reads the outputs of its twelve runs (../data/out/s4_k1000_complete_*). From
each such prediction Newton steps lead to a zero of the semiclassical determinant, operator (4,1,4). The first correction (first_correction.shift) then gives the exact pole up to about 1e-6. Printed: how far
this pole lies outside of the region a < Re k <= b, Im k > -C of the stored list.
usage: edge_predictions.py     (after the twelve runs)"""
import re, os, glob, numpy as np
from first_correction import SemiOp1, shift
H=os.path.dirname(os.path.abspath(__file__)); S={}; R=[]; F=sorted(glob.glob(os.path.join(H,'..','data','out','s4_k1000_complete_*.txt')),key=lambda f:(int(re.search(r'_d(\d+)_',f)[1]),f))
assert len(F)==12,'first run the twelve commands s4_k1000_complete_* (run_all_checks.py --only s4_k1000_complete)'
for f in F:
    d,irr=re.search(r'_d(\d+)_(\w+)\.txt',f).groups(); d=int(d); C={6:.7,8:.56,10:.47}[d]; t=open(f).read(); q=np.load(os.path.join(H,'..','data','k1000',f'exact_d{d}_{irr}_1000.npz')); a,b=float(q['k0']),float(q['k1'])
    for p in [complex(x) for m in re.findall(r'next to an edge \(within 0\.03\) \[(.*?)\]; largest',t) for x in re.findall(r'\(([^()]*j)\)',m)]:
        if d not in S: S[d]=SemiOp1(float(d),4,1,4)
        k,dk=shift(S[d],p,irr); e=k+dk; x=max(a-e.real,e.real-b,0.); y=max(-C-e.imag,0.); near=abs(q['z']-e).min(); R.append((np.hypot(x,y),abs(p-e),x>0,y>0,near))
        print(f"d/R={d} {irr} prediction {p:.3f}: semiclassical zero {k:.4f}, with the first correction {e:.4f}, distance {abs(p-e):.4f}; outside of {a:g} < Re k <= {b:g}, Im k > {-C:g} by {np.hypot(x,y):.4f} ({' and '.join(n for n,o in (('Re k',x>0),('Im k',y>0)) if o) or 'INSIDE'}); nearest stored pole at {near:.3f}",flush=True)
R=np.array(R); print(f"RESULT {len(R)} predictions, {int((R[:,0]==0).sum())} belong to a pole inside; smallest distance from the region {R[:,0].min():.4f}, largest distance of prediction and pole {R[:,1].max():.4f}; beyond the ends in Re k only {int(((R[:,2]>0)&(R[:,3]==0)).sum())}, below the strip {int((R[:,3]>0).sum())}")
