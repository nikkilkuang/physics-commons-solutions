# Independent brute force for Proposition 4: all simple closed curves carried by the oriented ribbon graph G
import itertools, sys
sys.setrecursionlimit(10000)
# ccw cyclic orders (from the explicit field, darboux.py): list of (kind, other end)
ccw={
 'S1':[('out',"I'"),('in',None),('out','M'),('in','I')],
 'S2':[('in',"M'"),('out',"I'"),('in','I'),('out',None)],
 'M':[('in','S1'),('out',None),('in',None),('out','I')],
 "M'":[('in',None),('out',None),('in',"I'"),('out','S2')],
 'I':[('out','S1'),('in','M'),('out','S2'),('in',"I'")],
 "I'":[('out',"M'"),('in','S1'),('out','I'),('in','S2')],
}
edges=[]
for v in ccw:
    for k,o in ccw[v]:
        if k=='out' and o: edges.append((v,o))
out={v:[e for e in edges if e[0]==v] for v in ccw}
# side of turn : entering v along in-edge a, the out-edge b is adjacent; left turn if b is the *clockwise* neighbour or ccw?
# travelling towards v along a (coming from direction angle phi_a), the left-hand side is the direction phi_a - 90 deg seen from v i.e.
# the next half-edge in CLOCKWISE order from a is on the left?  coming from east (angle 0) heading west: left hand is south = angle 270 = clockwise neighbour.
def nbr(v,a,step):
    L=ccw[v]; i=L.index(a); return L[(i+step)%4]
def left_out(v,u):  # out half-edge on the left when entering v from u
    return nbr(v,('in',u),-1)
def right_out(v,u): return nbr(v,('in',u),+1)
def left_in(v,w):   # leaving v towards w (angle phi): left-hand side is phi+90 : ccw neighbour
    return nbr(v,('out',w),+1)
def right_in(v,w): return nbr(v,('out',w),-1)
def future_order(W,i,j):
    n=len(W)
    for k in range(1,n+1):
        a=W[(i+k)%n]; b=W[(j+k)%n]
        if a!=b:
            v=W[(i+k-1)%n][1]; u=W[(i+k-1)%n][0]
            l=left_out(v,u)
            return +1 if l==('out',a[1]) else -1   # +1: i is left of j
    return 0
def past_order(W,i,j):
    n=len(W)
    for k in range(1,n+1):
        a=W[(i-k)%n]; b=W[(j-k)%n]
        if a!=b:
            e=W[(i-k+1)%n]
            l=left_in(e[0],e[1])
            return +1 if l==('in',a[0]) else -1
    return 0
def simple(W):
    n=len(W)
    for i in range(n):
        for j in range(i+1,n):
            if W[i]==W[j]:
                f=future_order(W,i,j); p=past_order(W,i,j)
                if f==0 or p==0 or f!=p: return False
    return True
def closed_walks(L):
    seen=set()
    for e0 in edges:
        stack=[(e0,)]
        while stack:
            w=stack.pop()
            if len(w)==L:
                if w[-1][1]==w[0][0]:
                    c=min(tuple(w[k:]+w[:k]) for k in range(L))
                    if c not in seen:
                        seen.add(c); yield c
                continue
            for e in out[w[-1][1]]:
                if e>=e0: pass
                stack.append(w+(e,))
Lmax=int(sys.argv[1]) if len(sys.argv)>1 else 15
tot=0
for L in range(3,Lmax+1):
    cnt=0
    for w in closed_walks(L):
        cnt+=1
        if simple(w):
            print('length',L,'simple closed walk:','->'.join(e[0] for e in w)+'->'+w[-1][1])
    tot+=cnt
    print('L=',L,'closed walks (cyclic):',cnt)
