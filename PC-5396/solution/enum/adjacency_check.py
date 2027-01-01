"""Completeness of the list of tight extreme rays, by closure under adjacency.
The tight cone Q (26 coordinates, 80 inequalities a_i.x >= 0) is pointed, so the graph formed by its extreme rays and two-dimensional faces is the graph of a
polytope and hence connected (from every vertex an increasing edge path leads to the maximum of a linear function).  A nonempty set of extreme rays that contains all neighbours of its members is therefore the set of ALL extreme rays.
Neighbours of r: with T = {i: a_i.r = 0}, the two-dimensional faces through r correspond to the extreme rays y of the local cone {a_i.y >= 0, i in T} in R^26/<r>;
the other extreme ray of the face is y + s r with s = max over i not in T of -(a_i.y)/(a_i.r).  The local cones are computed by Normaliz.
Checks: (1) every neighbour of every representative is in the list (which is invariant under permutations of the labels);
(2) double counting: #(neighbours of r_a in orbit b)*|a| = #(neighbours of r_b in orbit a)*|b| for all orbits a, b; this detects a missed or invented neighbour inside
the list, but not a missed neighbour outside it;  (3) with --dd BINARY every local cone is computed a second time with the double description program dd.c
(compiled with -DD=25) and the two sets of extreme rays must be equal;  (4) the orbit graph is connected, so deleting any set of orbits from the list would be noticed.
usage: python3 adjacency_check.py [processes] [--dd BINARY]      (about 1 minute on 8 cores)"""
import json,os,subprocess,sys,tempfile,time
from collections import Counter
from fractions import Fraction
from functools import reduce
from math import gcd
from multiprocessing import Pool
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); sys.path.insert(0,os.path.join(H,'..'))
from shannon import elementals
from verify import SUBSETS,orbit
from PyNormaliz import NmzCone,NmzCompute,NmzResult,NmzSetNumberOfNormalizThreads
MASK=[sum(1<<(i-1) for i in S) for S in SUBSETS]; COORD=[m for m in range(1,32) if bin(m).count('1')<=3]+[31]; IX={m:k for k,m in enumerate(COORD)}; POS=[MASK.index(m) for m in COORD]
def reduced(d):
    v=[0]*26
    for m,c in d.items(): v[IX[31] if bin(m).count('1')>=4 else IX[m]]+=c
    return v
A=[reduced(d) for t,d in elementals(5) if t[0]=='s']; dot=lambda a,x:sum(p*q for p,q in zip(a,x) if p)
def dd_rays(rows,binary):
    """extreme rays of the pointed cone {y in R^25: a.y >= 0 for a in rows} with dd.c: 25 independent rows first, then the others, then the dual basis of the first 25"""
    base=[]; red=[]; n=len(rows[0])
    for a in rows:                                                                    # greedy choice of independent rows (exact)
        v=[Fraction(x) for x in a]
        for c,w in red:
            if v[c]: f=v[c]; v=[x-f*y for x,y in zip(v,w)]
        c=next((k for k in range(n) if v[k]),None)
        if c is not None and len(base)<n: f=v[c]; red.append((c,[x/f for x in v])); base.append(a)
    assert len(base)==n; M=[[Fraction(x) for x in a]+[Fraction(i==j) for j in range(n)] for i,a in enumerate(base)]
    for c in range(n):                                                                # Gauss-Jordan
        p=next(i for i in range(c,n) if M[i][c]); M[c],M[p]=M[p],M[c]; f=M[c][c]; M[c]=[x/f for x in M[c]]
        for i in range(n):
            if i!=c and M[i][c]: f=M[i][c]; M[i]=[x-f*y for x,y in zip(M[i],M[c])]
    dual=[]
    for j in range(n): v=[M[i][n+j] for i in range(n)]; q=reduce(lambda a,b:a*b//gcd(a,b),[x.denominator for x in v]); v=[int(x*q) for x in v]; g=reduce(gcd,v); dual.append([x//g for x in v])
    order=base+[a for a in rows if a not in base]
    with tempfile.TemporaryDirectory() as t:
        with open(os.path.join(t,'in'),'w') as f: f.write('%d %d\n'%(n,len(order))+''.join(' '.join(map(str,a))+'\n' for a in order+dual))
        subprocess.run([binary,os.path.join(t,'in'),os.path.join(t,'out'),'1'],check=True,stderr=subprocess.DEVNULL)
        with open(os.path.join(t,'out')) as f: return {tuple(map(int,l.split())) for l in f}
def neighbours(r):
    val=[dot(a,r) for a in A]; T=[i for i in range(80) if val[i]==0]; c=next(k for k in range(26) if r[k]); keep=[k for k in range(26) if k!=c]; out=[]
    L=[[A[i][k] for k in keep] for i in T]; C=NmzCone(inequalities=L); NmzCompute(C,['ExtremeRays']); Y=NmzResult(C,'ExtremeRays')
    if DD: assert dd_rays(L,DD)=={tuple(y) for y in Y},'the two programs differ'
    for y in Y:
        x=[0]*26
        for k,v in zip(keep,y): x[k]=v
        p=None
        for i in range(80):
            if val[i]:
                n=-dot(A[i],x)
                if p is None or n*q>p*val[i]: p,q=n,val[i]
        z=[q*u+p*w for u,w in zip(x,r)]; g=reduce(gcd,z); out.append(tuple(u//g for u in z))
    return len(T),out
def init(binary=None):
    global ORB,DD
    DD=binary; NmzSetNumberOfNormalizThreads(1); ORB={}
    for e in json.load(open(os.path.join(H,'../data/classification.json'))):
        if any(e['h'][25+k]!=e['h'][30] for k in range(5)): continue                 # the modular orbit
        for v in orbit(e['h']): ORB[tuple(v[k] for k in POS)]=e['id']
def job(t):
    i,r=t; m,N=neighbours(r); assert len(set(N))==len(N); return i,m,Counter(ORB.get(x,-1) for x in N)
if __name__=='__main__':
    t0=time.time(); arg=sys.argv[1:]; binary=os.path.abspath(arg.pop(arg.index('--dd')+1)) if '--dd' in arg else None; arg=[a for a in arg if a!='--dd']; init(); cls=json.load(open(os.path.join(H,'../data/classification.json'))); size={e['id']:e['size'] for e in cls if e['id'] in set(ORB.values())}
    R=sorted(((e['id'],tuple(e['h'][k] for k in POS)) for e in cls if e['id'] in size),key=lambda t:-sum(dot(a,t[1])==0 for a in A))
    with Pool(int(arg[0]) if arg else 8,init,(binary,)) as P: L=list(P.imap_unordered(job,R,chunksize=1))
    N={i:c for i,m,c in L}; T=sorted(m for i,m,c in L); print('inequalities tight at a representative: min %d, median %d, max %d (of 80)'%(T[0],T[len(T)//2],T[-1]))
    miss=sum(c[-1] for c in N.values()); tot=sum(sum(c.values()) for c in N.values()); print('tight types %d, rays %d, neighbours of the representatives %d, neighbours not in the list: %d'%(len(N),len(ORB),tot,miss)); assert miss==0
    bad=[(a,b) for a in N for b in N[a] if N[a][b]*size[a]!=N[b][a]*size[b]]; pairs=sum(len(c) for c in N.values()); print('double counting over %d ordered pairs of adjacent orbits: %d violations'%(pairs,len(bad))); assert not bad and (T[0],T[len(T)//2],T[-1],tot,pairs)==(25,30,72,383289,74779)
    seen={next(iter(N))}; todo=list(seen)
    while todo:
        for b in N[todo.pop()]:
            if b not in seen: seen.add(b); todo.append(b)
    print('orbit graph connected:',len(seen)==len(N),'; edges of the graph of all rays:',sum(sum(c.values())*size[a] for a,c in N.items())//2,'; %.0f s'%(time.time()-t0)); assert len(seen)==len(N); print('local cones computed by Normaliz'+(' and by dd.c, same extreme rays in all %d cases'%len(L) if binary else '')); print('LIST COMPLETE')
