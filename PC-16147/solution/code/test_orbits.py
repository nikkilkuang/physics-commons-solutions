"""Periodic orbits from po.py against Table 1 of arXiv:nlin/0209032 (d/R=6, 14 orbits with up to three symbols; data/orbits_nlin0209032.json holds the printed digits):
length, both stability eigenvalues and symmetry class must agree in every printed digit. usage: test_orbits.py"""
import json
from po import orbits
import tetra
T={r['p']:r for r in json.load(open('../data/orbits_nlin0209032.json'))['rows']}; R=orbits(6.0,3); ok=0
def cls(g):
    """conjugacy class of a permutation of the four spheres"""
    seen=set(); c=[]
    for i in range(4):
        n=0
        while i not in seen: seen.add(i); i=g[i]; n+=1
        if n: c.append(n)
    return {(1,1,1,1):'E',(1,1,2):'sigma_d',(2,2):'C_2',(1,3):'C_3',(4,):'S_4'}[tuple(sorted(c))]
def same(x,s): e=len(s.split('.')[1]) if '.' in s else 0; return abs(x-float(s))<=0.5001*10**-e
for n in (1,2,3):
    r=R[n]
    for i in range(len(r['L'])):
        p=''.join(map(str,r['W'][i])); t=T[p]; lam=[complex(*map(float,t[q])) for q in ('lam1','lam2')]; a,b=[complex(x) for x in r['lam'][i]]
        if abs(a-lam[0])>abs(b-lam[0]): a,b=b,a
        good=same(r['L'][i],t['L']) and all(same(x,s) for z,q in ((a,'lam1'),(b,'lam2')) for x,s in zip((z.real,z.imag),t[q])) and cls(tetra.PERMS[r['h'][i]])==t['sym']; ok+=good
        if not good: print("differs:",p,r['L'][i],a,b,cls(tetra.PERMS[r['h'][i]]),t)
print(f"{ok} of {len(T)} orbits agree with the printed table in every digit (length, eigenvalues, symmetry class)")
