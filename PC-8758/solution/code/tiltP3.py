#!/usr/bin/env python3
"""ln P_n(u) - ln P_n(0) on tilted surfaces at d=3 (runs of q_tiltP3.py), orbit averages, modes with at least two non-zero components. usage: tiltP3.py L [m ...]"""
import sys,glob,re,numpy as np; sys.path.insert(0,'./src'); from rd import read
L=int(sys.argv[1]); Lz=L**1.69
def load(f):
    d,c,a=read(f); i=[j for j,x in enumerate(c) if x[0]=='P' and sum(v!='0' for v in x[1:].split('.'))>1]; n=a.shape[0]; b=max(1,int(round(8*Lz/(Lz/4)))); k=n//b; B=a[:k*b].reshape(k,b,a.shape[1],-1).mean(1).reshape(-1,a.shape[2])[:,i]; return [c[j] for j in i],B
for m in sys.argv[2:] or ['1','0']:
    R={}
    for f in sorted(glob.glob(f'./data/tilt/PP_d3m{m}_L{L}_*.bin')): U=tuple(int(x) for x in re.search(r'_L\d+_([\d_]+)\.bin',f).group(1).split('_')); R[U]=load(f)
    c,B0=R[(0,0,0)]; n2=[sum(int(v)**2 for v in x[1:].split('.')) for x in c]; o=sorted(range(len(c)),key=lambda j:n2[j]); mu0=B0.mean(0); e0=B0.std(0,ddof=1)/np.sqrt(len(B0))/mu0
    print(f'm={m} L={L}, k = '+' '.join(f'{c[j][1:]}:{2*np.pi*np.sqrt(n2[j])/L:.2f}' for j in o)); print(f'zero tilt, relative errors: '+' '.join(f'{100*e0[j]:.2f}%' for j in o))
    for U,(cc,B) in sorted(R.items(),key=lambda x:sum(v*v for v in x[0])):
        if sum(U)==0: continue
        mu=B.mean(0); e=B.std(0,ddof=1)/np.sqrt(len(B))/mu; u2=sum((v/L)**2 for v in U); r=np.log(mu/mu0)/u2; s=np.hypot(e,e0)/u2; print(f'  u={tuple(round(v/L,3) for v in U)} u2={u2:.4f}: d ln P/u^2 = '+' '.join(f'{r[j]:+.2f}({s[j]:.2f})' for j in o))
