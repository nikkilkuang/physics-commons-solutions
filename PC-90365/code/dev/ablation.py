"""Paired differences of the ablations on suite v3 (J_LOGO; 1e-5 = mean over 0.5, 1, 2e-5; and 1e-4) against the matching reference network(s)."""
import cmp2,sys
P=((0.5e-5,1e-5,2e-5),(1e-4,))
def d(a,b,alpha):
    A,B=cmp2.load(a),cmp2.load(b);o=[]
    for fp in P: x,y=cmp2.logo(*A,alpha,'class',fp),cmp2.logo(*B,alpha,'class',fp);o.append((x['J'],y['J'],x['J']-y['J'],(x['J_boot']-y['J_boot']).std()))
    return o
import os
T=[l.split('|') for l in sys.stdin.read().strip().split('\n')]
for n,a,b,al in T:
    if not all(os.path.exists(f'/workspace/runs/{r}/logr.npz') for r in (a+'+'+b).split('+')): print(n,'missing');continue
    o=d(a,b,float(al));print(f'{n}: '+'; '.join(f'{x:.3f} vs {y:.3f} = {z:+.3f} +- {s:.3f}' for x,y,z,s in o),flush=True)
