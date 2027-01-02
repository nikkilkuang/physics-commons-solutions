"""Independent Gauss charges and complex Cauchy evaluations of all tensor coefficients in chosen directions."""
import argparse,json
from itertools import combinations
from math import factorial,isqrt
import numpy as np
from scipy.special import exp1,erfc
from flint import arb
from certify import all_vectors,lattices,ceil_upper
from d_balls import induced
from ewald import compound,X4,X5,Z5
from flat_support import DATA
from interval_value import integer_planes
from radial_polynomials import COORD,PERMS


def alternate(vc,rc):
    out=[]
    for name,b in ((k,lattices()[k]) for k in ('D5','D5dual')):
        g=b.T*b
        mat=np.array(g,np.int64);phys=np.array(b,np.int64)
        sc=1/arb(int(g.det())).root(5)
        tiny=all_vectors(g,min(int(g[j,j]) for j in range(5)))
        amin=int(((tiny@mat)*tiny).sum(axis=1).min())
        nv=ceil_upper(arb(vc)/sc);nd=ceil_upper((arb(rc)/sc)**2)
        v=all_vectors(g,max(nv,(4*nd+amin*amin)//(4*amin),isqrt(4*nd//3)))
        sub=v[((v@mat)*v).sum(axis=1)<=nv]
        q=integer_planes(v,mat,nd)
        for p,u,w in ((1,sub@phys.T,np.ones(len(sub))),(2,q[:,:10]@compound(phys).T,q[:,10]/6)):
            out.append((name,p,u*float(sc**(arb(p)/2)),w))
    return out


def finite_values(packet,S,r=.5):
    angles=np.exp(2j*np.pi*np.arange(48)/48)
    vals=np.zeros((4,len(angles)),complex)
    for name,p,v,wt in packet:
        T=S if p==1 else (compound(np.eye(5)+S)-compound(np.eye(5)-S))/2
        spec,rot=np.linalg.eigh(T)
        squares=(v@rot)**2
        for center in (0,1):
            du=(name=='D5dual')!=bool(center)
            for i,t in enumerate(angles):
                q=squares@np.exp((1-2*int(du))*r*t*spec)
                if p==1:
                    x=np.pi*q;e=np.exp(-x)
                    j1=e/x;jh=(np.pi/x)**.5*erfc(np.sqrt(x))
                    j15=(e+.5*jh)/x
                    v1=exp1(x) if du else (e+1.5*j15)/x
                    v3=j15-.25*j1 if du else j1-.25*j15
                else:
                    x=2*np.pi*np.sqrt(q);e=np.exp(-x)
                    v1=0.
                    v3=2/np.sqrt(q)*(e*(1+3/x+6/x**2+6/x**3)/x if du else e-x*exp1(x))
                vals[2*center,i]+=np.sum(wt*v3)/(X4*X5)
                vals[2*center+1,i]+=Z5*(np.sum(wt*v1)/X5+np.pi*np.sum(wt*v3)/(15*X4*X5))
    return vals,angles


def main(n):
    rng=np.random.default_rng(3690)
    packets=alternate(12,5.)
    forms=[np.diag([4.,-1.,-1.,-1.,-1.]),np.eye(5,k=1)+np.eye(5,k=-1)]
    for _ in range(3):
        v=rng.normal(size=(5,5));v=(v+v.T)/2;forms.append(v-np.trace(v)*np.eye(5)/5)
    polys={j:json.loads((DATA/(('radial_high_polynomial_' if j>8 else 'radial_polynomial_')+f'{j}.json')).read_text()) for j in range(4,n+1)}
    largest=np.zeros(n+1);gaps=np.zeros(n+1)
    for a in forms:
        s=a/np.linalg.norm(a);coords=np.array([s[i,j] for i,j in COORD])
        v,angles=finite_values(packets,s);radius=.5
        for j,raw in polys.items():
            res=v@(angles**-j)/len(angles)*factorial(j)/radius**j
            low=np.zeros(4);high=np.zeros(4)
            for row in raw['orbits']:
                orbit=np.unique(np.sort(PERMS[:,row['key']],axis=1),axis=0)
                term=np.prod(coords[orbit],axis=1).sum()
                coeff=np.array(row['coeff'])*term
                low+=coeff.min(axis=1);high+=coeff.max(axis=1)
            gap=max(np.max(low-res.real),np.max(res.real-high),max(abs(res.imag)))
            gaps[j]=max(gaps[j],gap)
            largest[j]=max(largest[j],max(abs(res.real-(low+high)/2)))
            assert gap<3.e-4,(j,gap,res,low,high)
    # Test the D frame bound against independent symmetric perturbations.
    roots=[]
    for i,j in combinations(range(5),2):
        for s in (1,-1):
            z=np.zeros(5);z[i]=1;z[j]=s;roots.append(z/np.sqrt(2))
    roots=np.array(roots)
    slack=1.
    for _ in range(1000):
        b=rng.normal(size=(5,5));x=(b+b.T)/2;x-=np.trace(x)/5*np.eye(5)
        q=-min(((roots@x)*roots).sum(axis=1))/np.linalg.norm(x)
        slack=min(slack,q-1/np.sqrt(70))
    assert slack>=0
    out=dict(degree=n,test_directions=len(forms),contour_samples=48,frame_samples=1000,frame_slack=slack,
             max_complex_discrepancy=largest[4:].tolist(),max_disjointness=gaps[4:].tolist())
    (DATA/f'radial_check_{n}.json').write_text(json.dumps(out,indent=2)+'\n');print(out,flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('degree',type=int,nargs='?',default=8);main(p.parse_args().degree)
