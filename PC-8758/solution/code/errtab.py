#!/usr/bin/env python3
"""relative statistical errors (percent) of low-mode powers for all reduced sets of dimension D: errtab.py D [orbits]"""
import sys,glob,re,numpy as np
D=sys.argv[1]; orb=(sys.argv[2].split(',') if len(sys.argv)>2 else None)
F=sorted(glob.glob(f'./data/red/d{D}m*_L*.npz'),key=lambda f:(re.search(r'm([0-9a-z]+)_L',f).group(1),int(re.search(r'_L(\d+)',f).group(1))))
for f in F:
    z=np.load(f,allow_pickle=False); c=list(z['cols']); B,W=z['B'],z['W']; w=W/W.sum(); m=(w[:,None]*B).sum(0); n=len(B); e=np.sqrt((w[:,None]**2*(B-m)**2).sum(0)*n/max(n-1,1))
    P=[(x,abs(e[i]/m[i])*100) for i,x in enumerate(c) if x[0]=='P']
    if orb: P=[p for p in P if p[0][1:].strip() in orb]
    print(re.search(r'red/(.*)\.npz',f).group(1).ljust(14),f'blocks {n:4d} records {int(W.sum()):10d}  '+' '.join(f'{a.split()[-1] if " " in a else a}:{b:.3f}' for a,b in P[:9]))
