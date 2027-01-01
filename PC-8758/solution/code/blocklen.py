#!/usr/bin/env python3
"""Are the blocks too short for the lowest modes? For every set of raw runs: variance of the overall mean from blocks inside the runs, for several block lengths, divided by the one for the blocks used in the fits (modes n^2 = 1, 2, 3; deviations are taken from the mean of each run, so the scatter between runs does not enter).
usage: blocklen.py D m   (prints one line per set and writes data/an/blocklen_d<D>m<m>.txt)   blocklen.py   (pooled over the sets of each dimension)"""
import sys,glob,re,os,numpy as np
sys.path.insert(0,'./src'); A='./data/an/blocklen_'; BL=(1.0,2.5,5.0,10.0,20.0)
if len(sys.argv)>2:
    from rd import read
    D,m=int(sys.argv[1]),sys.argv[2]; LM={4:24,5:16,6:12}[D]; S={}; o=[]
    for f in sorted(glob.glob(f'./data/d{D}/d{D}m{m}_L*_*.bin')): S.setdefault(int(re.search(r'_L(\d+)_',f)[1]),[]).append(f)
    for L,F in sorted(S.items()):
        if L<LM: continue
        F=[f for f in F if re.search(r'_b\d+\.bin$',f)] or F; z=np.load(f'./data/red/d{D}m{m}_L{L}.npz'); used=float(z['blen']) if 'blen' in z.files else 20.0; X=[]
        for f in F:
            d,c,a=read(f); j=[c.index(n) for n in ('P'+'.'.join(['1']*q+['0']*(D-q)) for q in (1,2,3)) if n in c]
            if len(j)==3: X.append((a[:,:,j],int(d['every'])))
        for bl in BL:
            V=np.zeros(3);n=0
            for a,ev in X: # sum over runs and replicas of block length * squared deviation of the block means from the mean of the run
                q=max(1,int(round(bl*L**(2-1/D)/ev))); k=a.shape[0]//q
                if k<2: continue
                y=a[:k*q].reshape(k,q,a.shape[1],3).mean(1); V+=q*((y-y.mean(0))**2).sum((0,1)); n+=(k-1)*a.shape[1]
            if n>=8: o.append(f'{D} {m} {L} {used} {bl} {n} '+' '.join(f'{v:.6g}' for v in V/n))
    open(A+f'd{D}m{m}.txt','w').write('\n'.join(o)+'\n'); print(D,m,len(o),'lines'); sys.exit()
print('| d | n^2 | '+' | '.join(f'blocks of {b} L^z' for b in BL)+' |\n|---|---|'+'---|'*len(BL))
for D in '456':
    R={}
    for m in '10':
        for l in open(A+f'd{D}m{m}.txt'): x=l.split(); R.setdefault((x[1],x[2]),{})[float(x[4])]=(float(x[5]),[float(v) for v in x[6:]])
    for j in range(3):
        o=[]
        for b in BL: # variance per unit time relative to blocks of 5 L^z, weighted with the degrees of freedom of the longer blocks
            r=[(min(v[b][0],v[5.0][0]),v[b][1][j]/v[5.0][1][j]) for v in R.values() if b in v and 5.0 in v]; w=np.array([a for a,_ in r]); y=np.array([c for _,c in r]); o.append(f'{(w*y).sum()/w.sum():.3f} +- {np.sqrt(2/w.sum()):.3f} ({int(w.sum())})' if b!=5.0 else '1')
        print(f'| {D} | {j+1} | '+' | '.join(o)+' |')
