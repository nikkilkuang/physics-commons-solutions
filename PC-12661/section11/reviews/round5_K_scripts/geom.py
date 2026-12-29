# own look at the geometry: Euler characteristic, orientation and gluing of the surfaces that setup() produces, computed from the element connectivity (ids)
import sys, os
os.environ['OPENBLAS_NUM_THREADS']='1'
sys.path.insert(0,'/tmp/refK_round5/section11/checks')
import numpy as np
from collections import defaultdict
import check_random_surfaces as C
from orbit_hp import OrbitHP
def analyse(seed, p=2):
    (Nx,Nt,holes,handles),A,kind,par = C.setup(seed,0.5)
    o = OrbitHP(C.r0,C.R,Nx,Nt,holes,handles,p,nmax=4)
    q=p+1
    ids=o.ids.reshape(-1,q,q)           # [x index, theta index]
    c=np.stack([ids[:,0,0],ids[:,-1,0],ids[:,-1,-1],ids[:,0,-1]],-1)   # corners, counter-clockwise in (x,theta)
    edges=defaultdict(list)
    full={ (0,1):ids[:,:,0], (1,2):ids[:,-1,:], (2,3):ids[:,::-1,-1], (3,0):ids[:,0,::-1] }
    for (a,b),nodes in full.items():
        for e in range(len(c)):
            n=nodes[e]; key=tuple(n) if n[1]<=10**12 and n[p//2]>=0 else None
            mid=n[p//2]                  # interior node of the edge identifies the edge
            edges[mid].append((e,n[0],n[-1]))
    nb=0; bad=0; mult=0; bnd=[]
    for m,l in edges.items():
        if len(l)==1: nb+=1; bnd.append((l[0][1],l[0][2],m))
        elif len(l)==2:
            if not (l[0][1]==l[1][2] and l[0][2]==l[1][1]): bad+=1     # same orientation -> not oriented
        else: mult+=1
    V=len(np.unique(c)); E=len(edges); F=len(c); chi=V-E+F
    # boundary circles
    nxt={}
    for a,b,m in bnd:
        assert a not in nxt; nxt[a]=(b,m)
    seen=set(); circles=[]
    dirn=np.zeros(o.o.ndof,bool); dirn[o.o.nid[o.o.dir]]=True
    for a in nxt:
        if a in seen: continue
        path=[]; x=a
        while x not in seen: seen.add(x); path.append(nxt[x][1]); x=nxt[x][0]
        circles.append((len(path), int(dirn[path].sum())))
    # connectedness of the interior (elements joined through edges)
    par_=list(range(F))
    def f(x):
        while par_[x]!=x: par_[x]=par_[par_[x]]; x=par_[x]
        return x
    for l in edges.values():
        if len(l)==2: par_[f(l[0][0])]=f(l[1][0])
    comp=len({f(i) for i in range(F)})
    nh=len(handles); nc=sum(h[4]=='D' for h in holes)
    exp=1-2*nh-nc
    return dict(seed=seed,chi=chi,expected=exp,bad=bad,mult=mult,circles=circles,comp=comp,nh=nh,nc=nc,ns=1+sum(h[4]=='N' for h in holes),handles=[h[5] for h in handles])
if __name__=='__main__':
    tot=0
    for s in map(int,sys.argv[1:]):
        d=analyse(s); ok = d['chi']==d['expected'] and d['bad']==0 and d['mult']==0 and d['comp']==1 and len(d['circles'])==1+d['nc']
        tot+=ok; print('OK ' if ok else 'BAD', d)
    print(tot,'of',len(sys.argv)-1)
