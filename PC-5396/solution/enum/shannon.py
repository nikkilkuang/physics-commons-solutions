"""Common definitions for the five-variable Shannon cone.
Subsets of {1,..,5} are bitmasks 1..31 (bit i-1 <-> variable i); vectors are indexed by mask, h[0]=0.
Elemental inequalities of Gamma_n:
   ('m', i)      : h(N) - h(N\\i) >= 0
   ('s', i,j,K)  : I(i;j|K) = h(iK)+h(jK)-h(ijK)-h(K) >= 0 , i<j, K subset of N\\{i,j}
"""
from itertools import combinations, permutations
if not __debug__: raise SystemExit('run Python without -O: the checks use assert')
def elementals(n):
    full=(1<<n)-1; rows=[]
    for i in range(n): rows.append((('m',i),{full:1,full&~(1<<i):-1}))
    for i,j in combinations(range(n),2):
        rest=[k for k in range(n) if k not in (i,j)]
        for m in range(1<<(n-2)):
            K=sum(1<<rest[b] for b in range(n-2) if m>>b&1)
            d={}
            for S,c in ((K|1<<i,1),(K|1<<j,1),(K|1<<i|1<<j,-1),(K,-1)):
                if S: d[S]=d.get(S,0)+c
            rows.append((('s',i,j,K),d))
    return rows
CARDLEX=sorted(range(1,32),key=lambda m:(bin(m).count('1'),[i for i in range(5) if m>>i&1]))  # catalogue order
PERMS=[]
for p in permutations(range(5)):
    PERMS.append((p,[sum(1<<p[i] for i in range(5) if m>>i&1) for m in range(32)]))
def canon(h):
    """lexicographically largest image of h (tuple indexed by mask 0..31) in CARDLEX order"""
    best=None
    for p,t in PERMS:
        v=tuple(h[t[m]] for m in CARDLEX)
        if best is None or v>best: best=v
    return best
def orbit_size(h):
    return len({tuple(h[t[m]] for m in CARDLEX) for p,t in PERMS})
