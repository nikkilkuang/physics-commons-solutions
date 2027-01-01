"""Read the 26-dim tight rays, lift to h on 32 masks, add the 5 modular rays r_i, verify each ray is a polymatroid of the claimed kind,
   build permutation orbits, write the list of {id, h (representative, subsets by size then lexicographic), size, bbs}.
   usage: python3 orbits.py rays_dd.txt out.json   (bbs = number of the type in the catalogue of Boege, Bolt and Studeny, from type_numbers.txt;
   map_catalogue.py checks these numbers against the catalogue itself)"""
import numpy as np, json, os, sys
from shannon import *
from math import gcd
from functools import reduce
R=np.loadtxt(sys.argv[1],dtype=np.int64)
coords=[m for m in range(1,32) if bin(m).count('1')<=3]+[31]
H=np.zeros((len(R)+5,32),dtype=np.int64)
for k,m in enumerate(coords): H[:len(R),m]=R[:,k]
for m in range(32):
    if bin(m).count('1')==4: H[:len(R),m]=R[:,25]
for i in range(5):
    for m in range(1,32): H[len(R)+i,m]=1 if m>>i&1 else 0
g=np.gcd.reduce(H,axis=1); assert (g>0).all(); H//=g[:,None]
E=elementals(5); M=np.zeros((85,32),dtype=np.int64)
for r,(t,d) in enumerate(E):
    for S,c in d.items(): M[r,S]+=c
V=H@M.T; assert (V>=0).all(); print('all',len(H),'vectors satisfy the 85 elemental inequalities')
assert len({tuple(h) for h in H})==len(H); print('all vectors distinct')
orb={}
P=np.array([[t[m] for m in CARDLEX] for p,t in PERMS])  # 120 x 31
img=H[:,P]                                             # n x 120 x 31
# canonical = lexicographic max
w=(img.max()+1)
key=np.zeros(img.shape[:2],dtype=object)
import itertools
A=img.astype(np.int16)
b=np.ascontiguousarray(A.byteswap()).view(np.dtype((np.void,62))).reshape(A.shape[:2])   # big endian -> bytes compare = lexicographic
canonb=[max(row.tolist()) for row in b]
from collections import Counter
cnt=Counter(canonb); print('orbits',len(cnt),'rays',sum(cnt.values()))
reps=[]
for kb,c in cnt.items():
    v=np.frombuffer(kb,dtype='>i2').astype(int).tolist(); h=[0]*32
    for m,x in zip(CARDLEX,v): h[m]=x
    assert orbit_size(h)==c, 'orbit incomplete'
    reps.append({'h':v,'size':c})
reps.sort(key=lambda r:(r['h'][-1],r['h'])); print('every orbit is complete (size equals number of distinct permutation images)')
# extremality: rank of tight elementals = 30
from fractions import Fraction
def rank_mod(A,p=2147483629):
    A=[[int(x)%p for x in r] for r in A]; rk=0; n=len(A[0])
    for c in range(n):
        pv=next((r for r in range(rk,len(A)) if A[r][c]),None)
        if pv is None: continue
        A[rk],A[pv]=A[pv],A[rk]; iv=pow(A[rk][c],p-2,p); A[rk]=[x*iv%p for x in A[rk]]
        for r in range(len(A)):
            if r!=rk and A[r][c]:
                f=A[r][c]; A[r]=[(x-f*y)%p for x,y in zip(A[r],A[rk])]
        rk+=1
    return rk
for k,r in enumerate(reps):
    h=np.zeros(32,dtype=np.int64)
    for m,x in zip(CARDLEX,r['h']): h[m]=x
    z=M[(M@h)==0][:,1:]; assert rank_mod(z)==30,(k,'not extreme')
print('all',len(reps),'representatives are extreme (rank of tight elementals = 30, certified mod a prime)')
print('max h(N)',max(r['h'][-1] for r in reps),' orbit-size histogram',sorted(Counter(r['size'] for r in reps).items()))
num=[l.split() for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'type_numbers.txt')) if l[0]!='#']; assert [int(a) for a,b in num]==list(range(len(reps)))
reps=[{'h':r['h'],'size':r['size'],'id':k,'bbs':None if num[k][1]=='-' else int(num[k][1])} for k,r in enumerate(reps)]
json.dump(reps,open(sys.argv[2],'w'))
