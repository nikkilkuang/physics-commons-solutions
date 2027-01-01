# writes the tight cone (26-dim) : coordinates are h(S), |S|<=3 (25) and h(N) (1) ; h(N\i)=h(N)
from shannon import *
import sys
from fractions import Fraction
coords=[m for m in range(1,32) if bin(m).count('1')<=3]+[31]
idx={m:k for k,m in enumerate(coords)}
def red(d):
    v=[0]*26
    for m,c in d.items(): v[idx[31] if bin(m).count('1')>=4 else idx[m]]+=c
    return v
rows=[red(d) for (t,d) in elementals(5) if t[0]=='s']
assert len(rows)==80
import random
if len(sys.argv)>2: random.seed(int(sys.argv[2])); random.shuffle(rows)
# pick 26 independent rows greedily, invert
def rank_pick(rows):
    piv=[];pick=[]
    for r,row in enumerate(rows):
        v=[Fraction(x) for x in row]
        for (c,w) in piv:
            if v[c]!=0:
                f=v[c]; v=[a-f*b for a,b in zip(v,w)]
        c=next((k for k,x in enumerate(v) if x!=0),None)
        if c is None: continue
        f=v[c]; v=[x/f for x in v]; piv.append((c,v)); pick.append(r)
        if len(pick)==26: break
    return pick
pick=rank_pick(rows)
A=[rows[r] for r in pick]
n=26
M=[[Fraction(x) for x in A[i]]+[Fraction(int(i==j)) for j in range(n)] for i in range(n)]
for c in range(n):
    p=next(r for r in range(c,n) if M[r][c]!=0); M[c],M[p]=M[p],M[c]
    f=M[c][c]; M[c]=[x/f for x in M[c]]
    for r in range(n):
        if r!=c and M[r][c]!=0:
            f=M[r][c]; M[r]=[a-f*b for a,b in zip(M[r],M[c])]
from math import lcm,gcd
from functools import reduce
rays=[]
for j in range(n):
    v=[M[i][n+j] for i in range(n)]; L=reduce(lcm,[x.denominator for x in v]); w=[int(x*L) for x in v]; g=reduce(gcd,w); rays.append([x//g for x in w])
order=pick+[r for r in range(80) if r not in pick]
with open(sys.argv[1],'w') as f:
    f.write("26 80\n")
    for r in order: f.write(' '.join(map(str,rows[r]))+'\n')
    for r in rays: f.write(' '.join(map(str,r))+'\n')
print('written',sys.argv[1])
