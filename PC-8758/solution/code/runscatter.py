#!/usr/bin/env python3
"""do parallel runs agree within the errors that come from the blocks inside the runs? One-way analysis of variance for every set of raw runs used in the main fits (modes with k <= 0.8, |n|^2 <= 16).
F = (scatter of the run means)/(expected from the block scatter inside the runs), averaged over the modes of a set; p from 2000 random exchanges of the blocks between the runs. F = 1: errors right; F > 1: errors from blocks too small.
usage: runscatter.py D m  (raw files data/d<D>/, writes data/an/runscatter_d<D>m<m>.txt)   runscatter.py (table of all)"""
import sys,glob,re,os,types,numpy as np
sys.path.insert(0,'./src'); A='./data/an/runscatter_'
if len(sys.argv)>2:
    import ana; from rd import read
    D,m=int(sys.argv[1]),sys.argv[2]; LM={4:24,5:16,6:12}[D]; out=[]; rg=np.random.default_rng(1); SH={}
    S={}
    for f in sorted(glob.glob(f'./data/d{D}/d{D}m{m}_L*_*.bin')): S.setdefault(int(re.search(r'_L(\d+)_',f)[1]),[]).append(f)
    S={L:([f for f in F if re.search(r'_b\d+\.bin$',f)] or F) for L,F in S.items()} # as in reduce.py
    for L,F in sorted(S.items()):
        if L<LM: continue
        z=np.load(f'./data/red/d{D}m{m}_L{L}.npz'); bl=float(z['blen']) if 'blen' in z.files else 20.0; sd=[int(read(f)[0]['seed']) for f in F]; lab=ana.clusters(sd); R=[]
        for l in sorted(set(lab)):
            fs=[f for f,q in zip(F,lab) if q==l]; ana.glob=types.SimpleNamespace(glob=lambda p,fs=fs:fs); l_,c,B,W,info=ana.load('x',blen=bl)
            if len(B): R.append((c,B,W))
        if len(R)<2: out.append(f'{D} {m} {L} {len(R)} {sum(len(r[2]) for r in R)} 0 nan nan nan nan'); continue
        cols=[c for c in R[0][0] if c[0]=='P' and all(c in r[0] for r in R) and sum(int(x)**2 for x in c[1:].split('.'))<=16 and 2*np.pi/L*sum(int(x)**2 for x in c[1:].split('.'))**.5<=.8]
        B=np.concatenate([r[1][:,[r[0].index(c) for c in cols]] for r in R]); W=np.concatenate([r[2] for r in R]); g=np.concatenate([[i]*len(r[2]) for i,r in enumerate(R)]); n=len(W); k=len(R); B=B/((B*W[:,None]).sum(0)/W.sum())
        def stat(g):
            G=np.eye(k)[g]; w=G.T@W; M=(G.T@(B*W[:,None]))/w[:,None]; tot=(M*w[:,None]).sum(0)/W.sum(); bet=(w[:,None]*(M-tot)**2).sum(0)/(k-1); wi=(W[:,None]*(B-M[g])**2).sum(0)/(n-k); return bet/wi
        f=stat(g); T=f.mean(); Q=np.array([stat(rg.permutation(g)) for _ in range(2000)]); P=Q.mean(1); js=[cols.index(c) if c in cols else -1 for c in ('P'+'.'.join(['1']*q+['0']*(D-q)) for q in (1,2,3))]; SH[f'L{L}']=np.array([[k-1]*3]+[[f[j] if j>=0 else np.nan for j in js]]+[[q[j] if j>=0 else np.nan for j in js] for q in Q]); i1=cols.index('P'+'.'.join(['1']+['0']*(D-1))) if 'P'+'.'.join(['1']+['0']*(D-1)) in cols else None
        out.append(f'{D} {m} {L} {k} {n} {len(cols)} {T:.3f} {(P>=T).mean():.4f} {f[i1] if i1 is not None else float("nan"):.3f} {P.std():.3f}'); print(out[-1],flush=True)
    open(A+f'd{D}m{m}.txt','w').write('\n'.join(out)+'\n'); np.savez_compressed(A+f'd{D}m{m}.npz',**{a:b.astype(np.float32) for a,b in SH.items()}); sys.exit()
from scipy.stats import norm
X=[l.split() for D in (4,5,6) for m in '10' if os.path.exists(A+f'd{D}m{m}.txt') for l in open(A+f'd{D}m{m}.txt')]
print('| d | model | L | independent runs | blocks | modes | F, mean over the modes | p (one-sided) | F of the mode (1,0,...) |\n|---|---|---|---|---|---|---|---|---|'); 
for D in '456':
    Y=[x for x in X if x[0]==D and x[6]!='nan']
    for x in Y: print(f'| {x[0]} | m = {x[1]} | {x[2]} | {x[3]} | {x[4]} | {x[5]} | {float(x[6]):.2f} +- {float(x[9]):.2f} | {float(x[7]):.3f} | {float(x[8]):.2f} |')
for D in '456':
    Y=[x for x in X if x[0]==D and x[6]!='nan']
    if Y: f=np.array([float(x[6]) for x in Y]); s=np.array([float(x[9]) for x in Y]); w=1/s**2; m=(w*f).sum()/w.sum(); print(f'\nd = {D}: weighted mean of F over {len(Y)} sets: {m:.2f} +- {w.sum()**-.5:.2f}; smallest p {min(float(x[7]) for x in Y):.3f}, largest {max(float(x[7]) for x in Y):.3f}; sets with a single run (not testable): '+(', '.join(f'm = {x[1]}, L = {x[2]}' for x in X if x[0]==D and x[6]=='nan') or 'none'))
print('\nThe lowest modes alone, pooled over the sets of both models (weights: number of runs minus 1; p from the same exchanges of blocks):\n\n| d | n^2 | degrees of freedom | F | expected scatter of F | p (one-sided) |\n|---|---|---|---|---|---|')
for D in '456':
    Z=[z[k] for m in '10' for z in [np.load(A+f'd{D}m{m}.npz')] for k in z.files]
    for j in range(3):
        Y=[z[:,j].astype(float) for z in Z if np.isfinite(z[1,j])]; w=np.array([y[0] for y in Y]); F=sum(y[0]*y[1:] for y in Y)/w.sum(); print(f'| {D} | {j+1} | {w.sum():.0f} | {F[0]:.2f} | {F[1:].std():.2f} | {(F[1:]>=F[0]).mean():.3f} |')
