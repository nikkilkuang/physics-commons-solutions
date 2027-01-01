"""Check of the contact-percolation argument: Poisson tree, edge offset is exactly +-theta with prob. w, else uniform on the allowed arc. The leaves at depth t are given exactly.
Two leaves below DIFFERENT children of the root share the residue class mod theta only if both are joined to the root by contact paths (prob. 1 in the continuum), and then the root is known up to 2pi/theta=20 values.
P(root located) at depth t from the recursion for contact survival, against direct simulation with residues."""
import numpy as np
from math import exp
rng=np.random.default_rng(3); th=np.pi/10
def exact(c,w,t):   # s_t = prob. that a given child line reaches depth t by contact edges; located: at least 2 surviving children
    s=1.0
    for _ in range(t-1): s=1-exp(-c*w*s)
    m=c*w*s; return 1-exp(-m)*(1+m)
def sim(c,w,t,n):
    hit=0
    for _ in range(n):
        # keep only what matters: residues mod theta of the leaves, per child of the root; non-contact offsets give fresh uniform residues (never equal), so follow contact-connected vertices only
        def leaves(x,depth):
            if depth==t: return [x]
            out=[]
            for _ in range(rng.poisson(c)):
                if rng.random()<w: out+=leaves(x+th*rng.choice([-1,1]),depth+1)
            return out
        x0=rng.uniform(0,2*np.pi); res=[]
        for ch in range(rng.poisson(c)):
            if rng.random()<w: L=leaves(x0+th*rng.choice([-1,1]),1); res+= [ch]*(len(L)>0); assert all(min((y-x0)%th, th-(y-x0)%th)<1e-9 for y in L)
        hit+= len(res)>=2
    return hit/n
for name,w in (("f_1",0.0269),("f_2",0.0489)):
    print(name,"w=%.4f: 1/(2w)=%.1f"%(w,1/(2*w)))
    for al in (0.8/(2*w),1.2/(2*w),34.0):
        c=2*al; print("   alpha=%.1f, 2 alpha w=%.2f: P(root located) at depth 3: %.4f (simulation %.4f), depth 10: %.4f, depth 200: %.4f"%(al,c*w,exact(c,w,3),sim(c,w,3,3000),exact(c,w,10),exact(c,w,200)))
