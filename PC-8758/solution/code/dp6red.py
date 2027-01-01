#!/usr/bin/env python3
"""plan step D1 for d = 6: widths of the zero-temperature polymer (src/dp.c, runs in data/dp6, commands in src/rsq_jobs.sh) -> data/red/d6mdp0_L<L>.npz (columns w2, w3, w4 only, so no fit of mode powers can pick them up) for src/w2fit.py.
 time blocks of BL L^z (z = 2 - 1/6), BL = 20, 10, 5, 2.5, 1.25, 1: the first one that gives at least 24 blocks in all runs together (1 for the single run at L = 32). prints the means, the errors for other block lengths and the first against the second half of the runs.
 usage: dp6red.py"""
import sys,glob,numpy as np
sys.path.insert(0,'./src'); from ana import read
M={}
for L in (8,12,16,24,32):
    S=[]; 
    for f in sorted(glob.glob(f'./data/dp6/d6mdp0_L{L}_b*.bin')):
        try: d,c,a=read(f)
        except KeyError: print(f'{f}: no data yet, skipped'); continue
        c=list(c); t=a[:,:,c.index('t')].mean(1); S.append((t,a[:,:,[c.index(x) for x in ('w2','w3','w4')]].mean(1)))
    if not S: continue
    Lz=L**(2-1/6); dt=np.median(np.diff(S[0][0])); E={}
    for BL in (20,10,5,2.5,1.25,1.):
        n=max(1,int(np.ceil(BL*Lz/dt))); B=[];W=[]
        for t,x in S:
            k=len(x)//n
            for j in range(k): B.append(x[j*n:(j+1)*n if j<k-1 else len(x)].mean(0)); W.append((j+1)*n-j*n if j<k-1 else len(x)-j*n)
        B=np.array(B);W=np.array(W,float); nb=len(B)
        if nb<4: continue
        m=(B*W[:,None]).sum(0)/W.sum(); e=np.sqrt(((W[:,None]*(B-m))**2).sum(0)*nb/(nb-1))/W.sum(); E[BL]=(B,W,m,e)
    use=next((b for b in E if len(E[b][0])>=24),min(E)); B,W,m,e=E[use]; tot=sum(len(x) for _,x in S)*dt/Lz
    h=[np.concatenate([x[:len(x)//2,0] for _,x in S]).mean(),np.concatenate([x[len(x)//2:,0] for _,x in S]).mean()]
    print(f'L={L}: {len(S)} runs, {tot:.0f} L^z, w2 = {m[0]:.5f}({e[0]:.5f}), {len(B)} blocks of {use} L^z; errors for blocks of '+', '.join(f'{b:g}: {v[3][0]:.4f}' for b,v in E.items())+f'; first and second half {h[0]:.4f}, {h[1]:.4f}')
    M[L]=(m[0],e[0])
    np.savez_compressed(f'./data/red/d6mdp0_L{L}.npz',cols=np.array(['w2','w3','w4']),B=B,W=W,blen=use,nfiles=len(S))
print(f'growth from L = 8 to 24: {M[24][0]-M[8][0]:.3f}({1e3*np.hypot(M[24][1],M[8][1]):.0f})')
