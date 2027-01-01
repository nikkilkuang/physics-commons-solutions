#!/usr/bin/env python3
"""correlation of the time series of low-mode powers between different runs of one set, grouped by the difference of their seeds. usage: crosscorr.py D m L [pattern]"""
import sys,glob,re,numpy as np
sys.path.insert(0,'./src'); from rd import read
D=int(sys.argv[1]); m=sys.argv[2]; L=int(sys.argv[3]); pat=sys.argv[4] if len(sys.argv)>4 else 'b*'
F=sorted(glob.glob(f'./data/d{D}/d{D}m{m}_L{L}_{pat}.bin'),key=lambda f:int(re.search(r'_[a-z]+(\d+)\.bin',f).group(1))); X=[];S=[]
for f in F: d,c,a=read(f); X.append(a); S.append(int(d['seed']))
n=min(x.shape[0] for x in X); cols=[i for i,x in enumerate(c) if x[0]=='P' and sum(int(v)**2 for v in x[1:].split('.'))<=8]; Y=[]
for x in X: y=x[:n,:,:][:,:,cols]; y=y-y.mean(0); y/=y.std(0); Y.append(y)
R={}
for i in range(len(Y)):
    for j in range(i+1,len(Y)):
        ds=S[j]-S[i]; r=[(Y[i][:,a,:]*Y[j][:,b,:]).mean() for a in range(Y[i].shape[1]) for b in range(Y[j].shape[1])]; R.setdefault(ds,[]).append((np.max(r),np.mean(r)))
print(f'd={D} m={m} L={L} runs {len(F)} seeds {S[0]}..{S[-1]} records {n} modes {len(cols)} replicas/run {Y[0].shape[1]}; expected noise of one correlation ~ {1/np.sqrt(n*len(cols)/3):.3f}')
for ds in sorted(R): v=np.array(R[ds]); print(f'   seed difference {ds:3d}: mean correlation {v[:,1].mean():+.4f}, largest over replica pairs {v[:,0].max():+.3f} ({len(v)} run pairs)')
