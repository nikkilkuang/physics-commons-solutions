"""Exact A1 resonances of this work against the published ones (Henseler, Wirzba, Guhr, arXiv:chao-dyn/9701018, figure 8, read from the vector file).
usage: cmp_henseler.py computed.npz"""
import sys, json, numpy as np
from scipy.optimize import linear_sum_assignment
J=json.load(open('../data/henseler_A1_digitized.json')); P=np.array([complex(*a) for a in J['z']]); q=np.load(sys.argv[1]); z=q['z']; C=float(q['C']); rx,ry=J['resolution']
P=P[P.imag>-C+0.01]; D=np.abs(P[:,None]-z[None]); i,j=linear_sum_assignment(np.sqrt(np.minimum(D,0.5))); e=z[j]-P[i]
print(f"published A1 poles with Im k>-{C-0.01:.2f}: {len(P)}; computed with Im k>-{C:.2f}: {len(z)}; one plot unit is {rx:.4f} in Re k, {ry:.5f} in Im k")
for b in ((-0.75,0),(-1.0,-0.75),(-C,-1.0)):
    m=(P[i].imag>b[0])&(P[i].imag<=b[1]); 
    if m.sum(): print(f"   Im k in ({b[0]:.2f},{b[1]:.2f}]: {m.sum()} published, within 1 unit in both coordinates {int(((abs(e.real)<=rx)&(abs(e.imag)<=ry))[m].sum())}, within 3 units {int(((abs(e.real)<=3*rx)&(abs(e.imag)<=3*ry))[m].sum())}; largest differences Re {abs(e.real[m]).max():.4f}, Im {abs(e.imag[m]).max():.4f}")
o=np.argsort(-np.abs(e))[:6]
for a in o: print('   largest: published %.4f %+.4fi  computed %.5f %+.5fi'%(P[i[a]].real,P[i[a]].imag,z[j[a]].real,z[j[a]].imag))
rest=np.array([x for n,x in enumerate(z) if n not in set(j)]); print('computed but not in the figure:',len(rest),np.round(rest[np.argsort(-rest.imag)][:10],3))
