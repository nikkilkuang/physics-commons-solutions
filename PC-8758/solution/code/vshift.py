#!/usr/bin/env python3
"""growth velocity v(L) of every run set from the recorded mean height: v = [h(t_end)-h(t_0)]/(t_end-t_0) per replica; error from the scatter of block velocities (time blocks; runs that share
 random streams, ana.clusters, are averaged at equal times first). usage: vshift.py D m L1,L2,..  -> prints table, writes data/v/d{D}m{m}.txt"""
import sys,glob,os,numpy as np
sys.path.insert(0,'./src'); from rd import read; from ana import clusters
D=int(sys.argv[1]); m=sys.argv[2]; Ls=[int(x) for x in sys.argv[3].split(',')]; os.makedirs('./data/v',exist_ok=True); out=[]
for L in Ls:
    Lz=L**(2-1/D); U=[] # units: (list of (dh[blocks,replicas], T_block))
    for grp,pats in (('prod',[f'./data/d{D}/d{D}m{m}_L{L}_a*.bin']),('prodb',[f'./data/d{D}/d{D}m{m}_L{L}_b*.bin'])):
        F=[]
        for p in pats:
            for f in sorted(glob.glob(p)):
                d,c,a=read(f)
                if a.shape[0]<9: continue
                t=a[:,:,c.index('t')]; h=a[:,:,c.index('h')]; F.append((int(d['seed']),t[:,0],h))
        if not F: continue
        lab=clusters([f[0] for f in F])
        for l in sorted(set(lab)):
            G=[f for f,q in zip(F,lab) if q==l]; n=min(len(g[1]) for g in G); ev=G[0][1][1]-G[0][1][0]; g=max(1,int(np.ceil(20*Lz/ev))); k=(n-1)//g
            if k<2: g=max(1,(n-1)//2); k=(n-1)//g
            idx=np.arange(k+1)*g; dh=np.array([np.diff(f[2][idx],axis=0)/(g*ev) for f in G])  # runs, blocks, replicas
            nr=dh.shape[0]*dh.shape[2]; x=dh.mean((0,2))[:,None] if len(G)>1 else dh[0]; U.append((x,g*ev*(nr if len(G)>1 else 1)))
    for f in sorted(glob.glob(f'./data/vel/d{D}m{m}_L{L}_v*.txt')): # fast velocity runs: t h_1..h_R (heights of one site per replica); blocks >=200 L^z because of the endpoint noise
        q=[l.split() for l in open(f) if l[0]!='#' and l.strip()]; q=[l for l in q if len(l)==len(q[0])]; x=np.array(q[:-1] if len(q)>1 else q,float) # incomplete last line of a running job is dropped
        if x.shape[0]<30: continue
        t=x[:,0]; h=x[:,1:]; ev=t[1]-t[0]; g=max(1,int(np.ceil(200*Lz/ev))); k=(len(t)-1)//g
        if k<2: continue
        idx=np.arange(k+1)*g; U.append((np.diff(h[idx],axis=0)/(g*ev),g*ev))
    if not U: continue
    w=np.array([x.size*T for x,T in U]); v=sum(x.mean()*q for (x,T),q in zip(U,w))/w.sum(); df=sum(x.size-1 for x,T in U); s2=sum(((x-x.mean())**2).sum()*T for x,T in U)/df; e=np.sqrt(s2/w.sum()); out.append((L,v,e,w.sum()/Lz)); print(f'd={D} m={m} L={L:3d} v={v:.8f} +- {e:.8f} (rel {e/v:.1e})  total {w.sum()/Lz:.0f} L^z, {df+len(U)} blocks',flush=True)
np.savetxt(f'./data/v/d{D}m{m}.txt',np.array(out))
