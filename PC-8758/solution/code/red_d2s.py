#!/usr/bin/env python3
"""reduce the static d=2 runs with block cumulants (data/d2s) to data/red_d2s/d2m*_L*.npz in the format of reduce.py; only sets whose runs are all done."""
import sys,re,os,glob,numpy as np; sys.path.insert(0,'./src'); from ana import load
W='./data/'; os.makedirs(W+'red_d2s',exist_ok=True); J=open(W+'jobs.log').read().split('\n'); done={l.split()[3] for l in J if ' DONE ' in l and 'rc=0' in l}; started={l.split()[3] for l in J if ' START ' in l}
want={}
for l in open(W+'jobs.txt'):
    m=re.search(r'\| (d2s_m(\w+)_L(\d+)_b\d+) \|',l)
    if m and l[0]!='#': want.setdefault((m[2],int(m[3])),[]).append(m[1])
only=sys.argv[1:]
for (m,L),T in sorted(want.items(),key=lambda x:(x[0][1],x[0][0])):
    if only and f"{m}_{L}" not in only: continue
    if not all(t in done for t in T): print(f'm={m} L={L}: {sum(t in done for t in T)}/{len(T)} done'); continue
    o=f'{W}red_d2s/d2m{m}_L{L}.npz'; F=glob.glob(f'{W}d2s/d2m{m}_L{L}_b*.bin'); t=max(os.path.getmtime(f) for f in F)
    if os.path.exists(o):
        z0=np.load(o)
        if int(z0['nfiles'])==len(F) and float(z0['mtime'])>=t: continue
    for bl in (20.,14.,10.,7.,5.):
        l,c,B,Wt,info=load(f'{W}d2s/d2m{m}_L{L}_b*.bin',blen=bl,corr=False)
        if len(B)>=120: break
    F=glob.glob(f'{W}d2s/d2m{m}_L{L}_b*.bin'); np.savez_compressed(f'{W}red_d2s/d2m{m}_L{L}.npz',cols=np.array(c),B=B.astype(float),W=Wt,mtime=max(os.path.getmtime(f) for f in F),nfiles=len(F),version=6,blen=bl,files=np.array([i[0] for i in info]),records=np.array([i[1] for i in info]),replicas=np.array([i[2] for i in info])); print(f'm={m} L={L}: blocks {B.shape} length {bl} records {int(Wt.sum())}')
