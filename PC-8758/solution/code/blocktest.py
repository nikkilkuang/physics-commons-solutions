#!/usr/bin/env python3
"""errors of ln P_n against the length of the time blocks (in units L^z, z=2-1/D). usage: blocktest.py D m L [blens]"""
import sys,numpy as np
sys.path.insert(0,'./src'); from ana import load,mean_err,orbit
D,m,L=int(sys.argv[1]),sys.argv[2],int(sys.argv[3]); bl=[float(v) for v in sys.argv[4].split(',')] if len(sys.argv)>4 else [40,20,10,5,2.5,1.25]
res=[]
for b in bl:
    l,c,B,W,info=load(f'./data/d{D}/d{D}m{m}_L{L}_b*.bin',blen=b,maxblk=100000); i=[k for k,x in enumerate(c) if x[0]=='P']; o=[orbit(c[k]) for k in i]; mu,e=mean_err(B[:,i],W); n2=np.array([sum(v*v for v in x) for x in o]); r=e/mu; res.append((b,len(B),r,mu)); 
ref=res[bl.index(20.0)] if 20.0 in bl else res[0]
print(f'd={D} m={m} L={L}: ratio of the errors to those with blocks of {ref[0]:g} L^z (rms over orbits in classes of |n|^2)')
cl=[(1,1),(2,2),(3,4),(5,9),(10,16),(17,36),(37,64)]; print('| block length / L^z | blocks | '+' | '.join(f'{a}-{b}' for a,b in cl)+' |')
for b,n,r,mu in res: print(f'| {b:g} | {n} | '+' | '.join(f'{np.sqrt(np.mean(r[(n2>=a)&(n2<=q)]**2)/np.mean(ref[2][(n2>=a)&(n2<=q)]**2)):.3f}' if ((n2>=a)&(n2<=q)).any() else '-' for a,q in cl)+' |')
