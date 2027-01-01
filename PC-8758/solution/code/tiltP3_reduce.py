#!/usr/bin/env python3
"""block means (32 records, 8 L^z) of the mode powers of the tilted runs at d=3 (or another d; data/tilt/PP_*.bin, not in the package) -> data/tilt/PPred_d{D}m{m}_L{L}.npz: cols, one array B_U1_U2_U3 [blocks x replicas, modes] per slope. usage: tiltP3_reduce.py L [D]"""
import sys,glob,re,numpy as np; sys.path.insert(0,'./src'); from rd import read
W='./data/tilt/'; L=int(sys.argv[1]); D=int(sys.argv[2]) if len(sys.argv)>2 else 3
for m in ('1','0'):
    o={}
    for x in sorted(glob.glob(W+f'PP_d{D}m{m}_L{L}_*.bin')):
        U=re.search(rf'_L{L}_([\d_]+)\.bin',x).group(1); d,c,a=read(x); i=[j for j,q in enumerate(c) if q[0]=='P']; b=32; k=a.shape[0]//b; o['B_'+U]=a[:k*b].reshape(k,b,a.shape[1],-1).mean(1).reshape(-1,a.shape[2])[:,i].astype(np.float32); cols=np.array([c[j][1:] for j in i])
    np.savez_compressed(W+f'PPred_d{D}m{m}_L{L}.npz',cols=cols,**o); print(m,len(o),'slopes',{k:v.shape for k,v in list(o.items())[:1]})
