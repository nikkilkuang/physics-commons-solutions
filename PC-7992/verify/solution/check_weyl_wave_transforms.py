"""First-derivative multiples of the squared wave tested in two Weyl jet models."""
from math import factorial

import numpy as np
import sympy as sp
from flint import nmod_mat

from check_jets import multiindices
from weyl_mode_jets import samples
from weyl_plane_jets import jet_matrix


def wave_polynomial(S,c,mass):
    r,y = sp.Integer(4),sp.Rational(3,2)
    t,R,j,P,w = coordinates = sp.symbols('t R j P w')
    X=r*r+S+c*c/r**2-mass
    Y=S-y*y-c*c/y**2
    metric=(X*R**2-(r*r*t+P+c*w/r**2)**2/X+Y*j**2+
            (y*y*t-P+c*w/y**2)**2/Y)/(r*r+y*y)+w*w/(r*r*y*y)
    return [sp.Poly(metric**2*z,*coordinates) for z in coordinates]


def ordinary_plane_rows(order,prime,count=1600):
    # Invert the directional simplex at each homogeneous spatial order.
    data=jet_matrix(order,order,prime,count)
    rows=iter(data.reshape(-1,5,data.shape[1]))
    groups={}
    for level in range(order+1):
        for dy in range(level+1):
            for dp in range(level-dy+1):
                dw=level-dy-dp
                for j in range(level,order+1):
                    for i in range(order-j+1):
                        groups.setdefault((j,i),[]).append(((1,dy,dp,dw),next(rows)))
    assert next(rows,None) is None
    result={}
    for (j,i),entries in groups.items():
        ix=list(multiindices(4,j))
        tri=[[factorial(j)*np.prod([int(x)**b for x,b in zip(direction,m)])
              //np.prod([factorial(b) for b in m]) % prime
              for m in ix] for direction,_ in entries]
        inv=np.array(nmod_mat(np.array(tri,dtype=np.int64).tolist(),prime).inv().tolist(),dtype=np.int64)
        block=np.array([v for _,v in entries])
        recovered=(inv@block.reshape(len(entries),-1)%prime).reshape(block.shape)
        result.update({(i,*m):r for m,r in zip(ix,recovered)})
    return result


def check(jets,polynomials,prime):
    lower=np.vstack([v for e,v in jets.items() if sum(e)<5])
    added=[]
    for p in polynomials:
        row=sum((int(f.p)*pow(int(f.q),-1,prime)%prime)*jets[k].astype(np.int64)
                for k,f in p.terms())
        added.append(row%prime)
    raw=nmod_mat(lower.tolist(),prime).rank()
    total=nmod_mat(np.vstack([lower,*added]).tolist(),prime).rank()
    assert raw==630 and total==655
    return raw,total


def main():
    prime=1013
    ranks=check(ordinary_plane_rows(5,prime),wave_polynomial(0,0,0),prime)
    print(f'Flat Cartesian waves, prime {prime}: order <=4 rank {ranks[0]}, with q^2 times each covector component rank {ranks[1]}.')
    prime=1009
    for S,c,mass in [(0,0,0),(5,2,12)]:
        matrix,indices=samples(5,prime,S,c,mass,4,3*pow(2,-1,prime)%prime,650)
        jets=dict(zip(map(tuple,indices),matrix.reshape(len(indices),5,-1)))
        ranks=check(jets,wave_polynomial(S,c,mass),prime)
        print(f'Separated waves, (S,c,mu)={(S,c,mass)}, prime {prime}: ranks {ranks[0]} and {ranks[1]}.')


if __name__=='__main__':
    main()
