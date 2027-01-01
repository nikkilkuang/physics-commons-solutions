#!/usr/bin/env python3
"""Direct measurement of the aliasing bias of the block DFT: naive-size lattice L=32 (d=5, m=1), same configurations analysed with M=32 (exact, one site per block) and M=16 (2 sites per block).
Two runs with the same seed and options differ only in M, so the configurations are identical and the ratio of the averaged powers is nearly noise-free."""
import subprocess,sys,numpy as np
sys.path.insert(0,'./src'); from rd import read
W='./'; L,spl,Ms,n=int(sys.argv[1]),sys.argv[2],[int(x) for x in sys.argv[3].split(',')],int(sys.argv[4]); P=[]; ns=int(sys.argv[5])
for sd in range(1,ns+1):
    for M in Ms: P.append(subprocess.Popen(f'{W}bin3/t_d5m1 -L {L} -s {spl} -T 1 -M {M} -K {Ms[0]//4} -n2 16 -burn {5*int(L**1.775)//2} -n {n} -every {int(0.4*L**1.775)} -seed {100+sd} -o {W}data/test2/al_{L}_{M}_{sd}.bin'.split(),stderr=subprocess.DEVNULL))
for p in P: p.wait()
R={}
for M in Ms: R[M]=np.concatenate([read(f'{W}data/test2/al_{L}_{M}_{sd}.bin')[2].reshape(-1,len(read(f'{W}data/test2/al_{L}_{M}_{sd}.bin')[1])) for sd in range(1,ns+1)]); 
c={M:read(f'{W}data/test2/al_{L}_{M}_1.bin')[1] for M in Ms}; ref=max(Ms)
for M in Ms:
    if M==ref: continue
    for k in c[M]:
        if k.startswith('P'):
            a=R[M][:,c[M].index(k)]; b=R[ref][:,c[ref].index(k)]; d=a.mean()/b.mean()-1; n_=len(a); e=np.std(a-b,ddof=1)/np.sqrt(n_)/b.mean(); o=[int(x) for x in k[1:].split('.')]
            if max(o)>=2: print(f'L={L} M={M} {k}: bias {100*d:+.3f}% +- {100*e:.3f}%')
