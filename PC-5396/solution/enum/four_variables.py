"""Orbits with a trivial variable versus the four-variable Shannon cone.
Enumerates the extreme rays of Gamma_4 (Normaliz, exact), embeds them in five variables with a trivial fifth variable, and compares
with the orbits of the classification that have a variable of entropy 0.   usage: python3 four_variables.py"""
import json,os,sys
from itertools import permutations
from math import gcd
from functools import reduce
from PyNormaliz import Cone
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,'..')); sys.path.insert(0,H)
from verify import SUBSETS,INDEX,orbit
from shannon import elementals
rows=[]
for _,d in elementals(4): rows.append([d.get(m,0) for m in range(1,16)])
R=[tuple(int(x) for x in r) for r in Cone(inequalities=rows).ExtremeRays()]
R=[tuple(x//reduce(gcd,r) for x in r) for r in R]
def mask(S): return sum(1<<(i-1) for i in S)
P4=[tuple(sum(1<<p[i] for i in range(4) if m>>i&1) for m in range(16)) for p in permutations(range(4))]
def ing(r,a,b,c,d):
    h=lambda *s: ((0,)+r)[sum(1<<i for i in set(s))]
    I=lambda x,y,z=(): h(x,*z)+h(y,*z)-h(x,y,*z)-h(*z)
    return I(a,b,(c,))+I(a,b,(d,))+I(c,d)-I(a,b)
classes={max(tuple(((0,)+r)[t[m]] for m in range(16)) for t in P4) for r in R}
neg=[r for r in R if min(ing(r,*p) for p in permutations(range(4)))<0]
print('extreme rays of Gamma_4:',len(R),' classes under S4:',len(classes),' rays with a negative Ingleton expression:',len(neg))
cls=json.load(open(os.path.join(H,'../data/classification.json'))); idx={}
for e in cls:
    for v in orbit(e['h']): idx[v]=e['id']
def embed(r): return tuple(((0,)+r)[mask(S-{5})] for S in SUBSETS)
hit={idx[embed(r)] for r in R}
triv={e['id'] for e in cls if any(e['h'][INDEX[frozenset([i])]]==0 for i in range(1,6))}
print('orbits with a trivial variable:',len(triv),'(',sum(e['size'] for e in cls if e['id'] in triv),'rays ); equal to the embedded orbits:',hit==triv)
print('not almost entropic among them (id, type, rays):',[(e['id'],e['bbs'],e['size']) for e in cls if e['id'] in triv and e['status']!='entropic'],
      '; orbits of the embedded rays with a negative Ingleton expression:',sorted({idx[embed(r)] for r in neg}))
assert (len(R),len(classes),len(neg),len(triv),sum(e['size'] for e in cls if e['id'] in triv))==(41,11,6,11,150) and hit==triv
assert [(e['bbs'],e['size']) for e in cls if e['id'] in triv and e['status']!='entropic']==[(1034,30)] and {cls[idx[embed(r)]]['bbs'] for r in neg}=={1034}; print('the numbers quoted in solution.md are confirmed')
