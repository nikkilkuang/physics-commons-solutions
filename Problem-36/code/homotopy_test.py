"""test of the slowly closing coil-coil limit (1 Jan 2027, 02:26 UTC): all 16 combinations of passing sides of the four crossings and six positions of the twin of one ghost minimum.
usage: homotopy_test.py ramp|direct K   (K: design of analysis/ghost_of_best.npz = the 16 best designs of runs/deep_d continued with the limit off)   -> analysis/homotopy_<mode>_<K>.npz"""
import os, sys, time, json, itertools
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import numpy as np, jax, jax.numpy as jnp, deep, gen, roll, deepgen as dg
N=np.asarray; z=np.load('/workspace/analysis/ghost_of_best.npz'); mode=sys.argv[1]; q=int(sys.argv[2]); x=z['x'][q]; c=x[:396].reshape(4,3,33); L=gen.lengths(x[None])[0]; ks=[k for k in gen.contacts(c,0.11) if k['ang']>20]; ks.sort(key=lambda k:k['d']); print('crossings',[(k['i'],k['j'],k['G'],round(k['d'],3),round(k['ang'])) for k in ks])
S_=roll.stretches(c,0.13,0.8); print('stretches',[(round(s[0],2),)+s[1:] for s in S_]); J=[]
for t in (None,180,60,-60,120,-120):
    d0=c if t is None else roll.roll(c,S_[0][1],S_[0][2],S_[0][3],np.pi*t/180,0.1,relative=True)
    for r in range(len(ks)+1):
        for s in itertools.combinations(range(len(ks)),r):
            d=d0.copy()
            for i in s: d=gen.flip(d,ks[i],0.18,share=0.5)
            J.append((t,s,np.r_[d.ravel(),x[396:]]))
J=J[:128]; X=np.array([j[2] for j in J]+[J[0][2]]*(128-len(J))); D=deep.Deep(); S=D.init(X,0.02,0.075/200) if mode=='ramp' else D.init(X); print(len(J),'starts',mode,flush=True)
for k in range(16):
    S,H=D.run(S,50); J1=N(H['J'][-1]); v=N(H['viol'][-1]); o=np.argsort(N(H['phi'][-1])); print(50*(k+1),'cc %.4f'%float(H['cc'][-1].max()),' '.join('%.3f(%s%s)'%(1e10*J1[b],J[b][0] if b<len(J) else '-',''.join(map(str,J[b][1])) if b<len(J) else '') for b in o[:12]),'viol %.0e'%v[o[0]],flush=True)
np.savez('/workspace/analysis/homotopy_%s_%d.npz'%(mode,q),x=N(S['x']),J=J1,phi=N(H['phi'][-1]),v=v,tag=np.array([str(j[:2]) for j in J]+['']*(128-len(J))))
