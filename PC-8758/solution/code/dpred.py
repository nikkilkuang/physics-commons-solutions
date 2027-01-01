#!/usr/bin/env python3
"""plan step D1: widths of zero-temperature polymers (src/dp.c) from the runs of 1 January -> data/red/d<D>m<model>_L<L>.npz (columns w2, w3, w4 only, so no fit of mode powers can pick them up) for src/dpprof.py and src/w2fit.py.
 models: dp0 = site energies uniform on 0..15 (variance 21.25), dp3 = sum of two such energies (variance 42.5). commands of the runs: src/rsq_jobs.sh.
 time blocks of BL L^z (z = 2 - 1/D), BL = 20, 10, 5, 2.5, 1.25, 1: the first one that gives at least 24 blocks in all runs of a size together.
 usage: dpred.py D:model [...]"""
import sys,glob,numpy as np
sys.path.insert(0,'./src'); from ana import read
VAR={'dp0':21.25,'dp3':42.5}
for a in sys.argv[1:]:
    D,mod=a.split(':'); D=int(D); M={}
    for L in (8,12,16,24,32):
        S=[]
        for f in sorted(glob.glob(f'./data/dp[63]/d{D}m{mod}_L{L}_b*.bin')):
            try: d,c,x=read(f)
            except KeyError: print(f'{f}: no data, skipped'); continue
            c=list(c); S.append((x[:,:,c.index('t')].mean(1),x[:,:,[c.index(q) for q in ('w2','w3','w4')]]))
        if not S: continue
        Lz=L**(2-1/D); dt=np.median(np.diff(S[0][0])); E={}
        for BL in (20,10,5,2.5,1.25,1.):
            n=max(1,int(np.ceil(BL*Lz/dt))); B=[];W=[]
            for t,x in S:
                k=len(x)//n
                for r in range(x.shape[1]):
                    for j in range(k): y=x[j*n:(j+1)*n if j<k-1 else len(x),r]; B.append(y.mean(0)); W.append(len(y))
            B=np.array(B);W=np.array(W,float); nb=len(B)
            if nb<4: continue
            m=(B*W[:,None]).sum(0)/W.sum(); E[BL]=(B,W,m,np.sqrt(((W[:,None]*(B-m))**2).sum(0)*nb/(nb-1))/W.sum())
        use=next((b for b in E if len(E[b][0])>=24),min(E)); B,W,m,e=E[use]; M[L]=(m[0],e[0]); tot=sum(x.shape[0]*x.shape[1] for _,x in S)*dt/Lz
        h=[np.concatenate([x[q,:,0].ravel() for _,x in S for q in [slice(0,len(x)//2) if i==0 else slice(len(x)//2,None)]]).mean() for i in (0,1)]
        print(f'd={D} {mod} L={L}: {tot:5.0f} L^z, w2 = {m[0]:.4f}({e[0]:.4f}), {len(B)} blocks of {use:g} L^z; error with the next shorter blocks {E[min(E,key=lambda b:(b>=use,-b))][3][0]:.4f}; first and second half {h[0]:.3f}, {h[1]:.3f}')
        np.savez_compressed(f'./data/red/d{D}m{mod}_L{L}.npz',cols=np.array(['w2','w3','w4']),B=B,W=W,blen=use,nfiles=len(S))
    l=sorted(M); print(f'd={D} {mod}: variance of the last site energy {VAR[mod]}; growth of w2 from L = {l[0]} to {l[-1]}: {M[l[-1]][0]-M[l[0]][0]:.3f}({1e3*np.hypot(M[l[-1]][1],M[l[0]][1]):.0f})')
