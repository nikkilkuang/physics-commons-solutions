"""Parabolic derivative bounds using the triangular lattice of Fourier frequencies."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations

from flint import arb

from ambient import bounds
from certify import PI, X2, X4, X5
from uniform_faces import A, Face, extreme


@lru_cache(None)
def supports(n):
    return [idx for p in range(1,n+1) for idx in combinations(range(n),p)]


def mode_sum(radii, theta):
    # On each nonempty support, the tangent functional at its first shell
    # minorizes the Euclidean norm. The subsequent product is geometric.
    scale = 2*PI*theta
    total = arb(0)
    for support in supports(len(radii)):
        sq=[radii[i]**2 for i in support]
        length=sum(sq,arb(0)).sqrt()
        term=(1<<len(sq))*(-scale*length).exp()
        for u in sq:
            term/=1-(-scale*u/length).exp()
        total+=term
    return total


class FrequencyFace(Face):
    def quantities(self, box):
        upper = [sum(c*max(extreme(v,box).upper() for v in vv).exp()
                     for c,vv in group) for group in self.positive]
        lower = [sum(max((c*extreme(vv[0],box,False).exp()).lower(),
                         (u*extreme(v,box,False).exp()).lower())
                     for (c,vv),(u,v) in zip(group,alt))
                 for group,alt in zip(self.target,self.uniform)]
        vector=2*arb(6).zeta()*(upper[0]+upper[1])/PI**3
        plane=48*arb(6).zeta()*arb(5).zeta()*(upper[2]+upper[3])/(2*PI)**5
        return lower,vector,plane

    def frequencies(self,box):
        k=self.k
        base=[sum((arb(box[m][0]) for m in range(i,j)),arb(0)).exp().lower()
              for i in range(k) for j in range(k,5)]
        if k in (1,4):
            return [base]
        return [[r*(arb(w)/16).sqrt() for r,w in zip(base,weights)]
                for z in (8,3,1) for weights in
                [[z if (i==0 if k==2 else j==4) else 16-z
                  for i in range(k) for j in range(k,5)]]]

    def test_frequency(self,box,stop=True):
        lower,vm,pm=self.quantities(box);k=self.k
        alpha=max(abs(F(2*k*p,5)-2*j) for p in (1,2,3,4)
                  for j in range(max(0,p-5+k),min(k,p)+1))
        base=[lower[0]-arb(k)/(5*X5),lower[1]-arb([3,6,4,2][k-1])*X2/(5*X4*X5)]
        factors=[vm/X5,(5*vm/4+pm)/(X4*X5)]
        best=None
        for radii in self.frequencies(box):
            for raw in ('.65','.77','.48','.86','.93','.35'):
                t=arb(raw);b=1-t*t
                coeff=3*A(alpha)*(1+t*t)/b**4
                loss=(coeff*mode_sum(radii,t)).upper()
                if best is None or loss<best:best=loss
                z=[bounds(x-best*y)[0] for x,y in zip(base,factors)]
                if stop and min(z)>0:return z
        return z


if __name__=='__main__':
    import numpy as np
    f=[FrequencyFace(k) for k in range(1,5)]
    for z in [(.807,.575,.167,.476),(.01,1.005,.27,.616),
              (.509,.9,.364,.663),(.662,.543,.749,.402),(.342,.516,.759,.225),
              (.7,)*4,(.5,)*4,(0,0,0,.9),(.9,0,0,0)]:
        box=[(g,g) for g in z]
        r=np.array([a.test_frequency(box,False) for a in f])
        print(z,np.round(r[:,0],2),np.round(r[:,1],2),flush=True)
