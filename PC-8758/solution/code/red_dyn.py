#!/usr/bin/env python3
"""static observables of the relaxation-time runs (data/dyn/y{D}{model}_L*_c*.bin) -> data/red_dyn/d{D}m{model}_L{L}.npz in the format of data/red (cols, B = block means, W = weights), blocks of about 15 L^z sweeps, replicas and runs are separate series. usage: red_dyn.py D [model ..]"""
import sys,glob,re,os,numpy as np
D=int(sys.argv[1]); os.makedirs('./data/red_dyn',exist_ok=True); G={}
for f in glob.glob(f'./data/dyn/y{D}m*_L*_[cd][0-9]*.bin'):
    q=re.match(rf'y{D}m(\w+?)_L(\d+)_',os.path.basename(f)); 
    if len(sys.argv)<3 or q.group(1) in sys.argv[2:]: G.setdefault((q.group(1),int(q.group(2))),[]).append(f)
for (m,L),fs in sorted(G.items()):
    B=[]; W=[]; cols=None
    for f in sorted(fs):
        b=open(f,'rb').read(); i=b.find(b'\n'); kv=dict(x.split('=',1) for x in b[:i].decode().split()[1:] if '=' in x); c=kv['cols'].split(','); R=int(kv['R']); nc=len(c); a=np.frombuffer(b[i+1:],float); n=len(a)//(R*nc); a=a[:n*R*nc].reshape(n,R,nc)
        if cols is None: cols=c
        if c!=cols: print('  other columns, skipped',f); continue
        step=int(kv['every'])*int(kv['nav']); nb=max(1,round(15*L**(2-1/D)/step)); k=n//nb
        if k<1: continue
        x=a[:k*nb].reshape(k,nb,R,nc).mean(1).reshape(k*R,nc); B.append(x); W.append(np.full(len(x),float(nb*step)))
    if not B: continue
    B=np.vstack(B); W=np.concatenate(W); K=max(1,len(B)//2000) # at most about 2000 blocks: merge over replicas
    if K>1: n=len(B)//K*K; B=B[:n].reshape(-1,K,B.shape[1]).mean(1); W=W[:n].reshape(-1,K).sum(1)
    np.savez_compressed(f'./data/red_dyn/d{D}m{m}_L{L}.npz',cols=np.array(cols),B=B,W=W); j=cols.index('w2'); mu=(B[:,j]*W).sum()/W.sum(); e=np.sqrt((W**2*(B[:,j]-mu)**2).sum())/W.sum(); print(f'd={D} m={m} L={L}: {len(fs)} files, {len(B)} blocks, {W.sum()/L**(2-1/D):.0f} L^z, w2 = {mu:.5f}({e:.5f})')
