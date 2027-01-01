"""Independent references: (1) brute-force torus partition function, (2) full transfer matrix from explicit row configurations."""
import numpy as np, itertools, sys
from functools import lru_cache
def brute_torus(L,M,xi,W):
    """sum over all monomer-dimer configurations of the L x M torus (L,M>=3), direct plaquette counting."""
    N=L*M; occ=[-1]*N; h=np.zeros((M,L),int); v=np.zeros((M,L),int); tot=0.0
    def wt():
        p=int((h&np.roll(h,-1,0)).sum()+(v&np.roll(v,-1,1)).sum()); return W**p
    def rec(i,mon):
        nonlocal tot
        while i<N and occ[i]>=0: i+=1
        if i==N: tot+=xi**mon*wt(); return
        y,x=divmod(i,L); occ[i]=0
        rec(i+1,mon+1)
        for (dx,dy) in ((1,0),(0,1),(-1,0),(0,-1)):
            xx,yy=(x+dx)%L,(y+dy)%M; k=yy*L+xx
            if occ[k]<0:
                occ[k]=0
                if (dx,dy)==(1,0): A=(h,y,x)
                elif (dx,dy)==(-1,0): A=(h,y,xx)
                elif (dx,dy)==(0,1): A=(v,y,x)
                else: A=(v,yy,x)
                A[0][A[1],A[2]]=1; rec(i+1,mon); A[0][A[1],A[2]]=0; occ[k]=-1
        occ[i]=-1
    rec(0,0); return tot
def full_T(L,xi,W):
    """T(a,b) by enumeration of row configurations: monomer / dimer from below / dimer upwards / horizontal dimers with links."""
    g=np.sqrt(W-1); st={}; ent=[]
    def cyc_match(L):
        out=[]
        for m in range(1<<L):
            if all(not((m>>i&1) and (m>>((i+1)%L)&1)) for i in range(L)): out.append(m)   # bit i: dimer on bond (i,i+1)
        return out
    for H in cyc_match(L):
        cov=set(); bonds=[i for i in range(L) if H>>i&1]
        for i in bonds: cov|={i,(i+1)%L}
        free=[i for i in range(L) if i not in cov]
        for asg in itertools.product('MDU',repeat=len(free)):
            for lb in itertools.product((0,1),repeat=len(bonds)):
                for la in itertools.product((0,1),repeat=len(bonds)):
                    b=['0']*L; a=['0']*L
                    for s,i in zip(asg,free):
                        if s=='D': b[i]='v'
                        if s=='U': a[i]='v'
                    for u,i in zip(lb,bonds):
                        if u: b[i]='L'; b[(i+1)%L]='R'
                    for u,i in zip(la,bonds):
                        if u: a[i]='L'; a[(i+1)%L]='R'
                    w=xi**asg.count('M')*g**(sum(lb)+sum(la)); ent.append((''.join(a),''.join(b),w))
    keys=sorted({e[0] for e in ent}|{e[1] for e in ent}); ix={k:i for i,k in enumerate(keys)}
    T=np.zeros((len(keys),)*2)
    for a,b,w in ent: T[ix[a],ix[b]]+=w
    d=np.array([W**(0.5*sum(k[i]=='v' and k[(i+1)%L]=='v' for i in range(L))) for k in keys])
    return d[:,None]*T*d[None,:],keys
def sector_proj(keys,L,K,P):
    ix={k:i for i,k in enumerate(keys)}; n=len(keys)
    sh=np.zeros((n,n)); rf=np.zeros((n,n)); sw={'0':'0','v':'v','L':'R','R':'L'}
    for k in keys: sh[ix[k[-1]+k[:-1]],ix[k]]=1; rf[ix[''.join(sw[c] for c in k[::-1])],ix[k]]=1
    Pm=np.zeros((n,n)); S=np.eye(n)
    for t in range(L): Pm+=((-1)**(K*t))*S; S=sh@S
    return Pm/L@(np.eye(n)+P*rf)/2
