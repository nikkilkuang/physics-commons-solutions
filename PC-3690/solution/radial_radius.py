"""Validated bounds on the D-center radial derivative using higher Taylor polynomials."""
import argparse,json
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations_with_replacement
from math import comb,factorial,prod
import numpy as np
from flint import arb,arb_mat
from ambient import bounds
from certify import PI,X4,X5,ceil_upper
from d_balls import kernels
from radial_polynomials import COORD,PERMS,MASK
from flat_support import DATA


def multinomial(a):
    return factorial(len(a))//prod(factorial(t) for t in Counter(a).values())


def grouped(n):
    d=defaultdict(list)
    for t in combinations_with_replacement(range(15),n):
        sign=np.bitwise_xor.reduce(MASK[list(t)])
        d[int(sign)].append(t)
    return d


def floor_eig(center,rad,symmetric):
    if symmetric:
        m=center; err=rad
    else:
        n,h=center.shape
        m=np.block([[np.zeros((n,n)),center],[center.T,np.zeros((h,h))]])
        err=np.block([[np.zeros((n,n)),rad],[rad.T,np.zeros((h,h))]])
    size=len(m)
    assert np.array_equal(m,m.T)
    val=np.linalg.eigvalsh(m)[0]
    a=float(np.floor(val)-.25)
    L=arb_mat(np.linalg.cholesky(m-a*np.eye(size)).tolist())
    gap=arb_mat(m.tolist())-L*L.transpose()
    rr=arb(0)
    for i in range(size):
        gap[i,i]-=arb(a)
        rr=max(rr,sum(abs(gap[i,j])+arb(err[i,j]) for j in range(size)).upper())
    return bounds(arb(a)-rr)[0]


def flattening(n):
    record=json.loads((DATA/f'radial_polynomial_{n}.json').read_text())
    mat={}
    for row in record['orbits']:
        k=row['key']
        off=sum(COORD[i][0]!=COORD[i][1] for i in k)
        f=arb(2).sqrt()**off*multinomial(k)
        keyed=[arb(a).union(arb(b))/f for a,b in row['coeff']]
        for t in np.sort(PERMS[:,k],axis=1).tolist():mat[tuple(t)]=keyed
    a=n//2;b=n-a
    left=grouped(a);right=grouped(b)
    glob=np.full(4,1.e60)
    blocks=np.full((4,a+1,b+1),1.e60)
    for mask in left.keys() & right.keys():
        ls,rs=left[mask],right[mask];l,h=len(ls),len(rs)
        c=np.zeros((4,l,h));r=np.zeros_like(c)
        ld=np.array([sum(COORD[i][0]==COORD[i][1] for i in t) for t in ls])
        rd=np.array([sum(COORD[i][0]==COORD[i][1] for i in t) for t in rs])
        for i,t in enumerate(ls):
            for j,u in enumerate(rs):
                co=mat[tuple(sorted(t+u))]
                w=arb(multinomial(t)*multinomial(u)).sqrt()
                for ob,v in enumerate(co):
                    box=w*v
                    c[ob,i,j]=float(box.mid())
                    r[ob,i,j]=bounds(abs(box-arb(c[ob,i,j])))[1]
        for ob in range(4):
            glob[ob]=min(glob[ob],floor_eig(c[ob],r[ob],a==b))
            for i in set(ld):
                for j in set(rd):
                    sel=np.ix_(ld==i,rd==j)
                    blocks[ob,i,j]=min(blocks[ob,i,j],floor_eig(c[ob][sel],r[ob][sel],a==b and i==j))
    blocks[blocks>1.e50]=0.
    return dict(degree=n,cutoffs=record['cutoffs'],global_min=glob.tolist(),blocks=blocks.tolist())


@lru_cache(None)
def lower_real(rad,p):
    s=arb(rad)*(arb(p*(5-p))/5).sqrt()
    # A disk contains the product of the complex parameter with every
    # eigenvalue of the unit tangent on the p-th exterior power.
    if s<=1:return (-s).exp().lower()
    lower=arb(1)
    for k in range(512):
        ang=PI*arb(k).union(arb(k+1))/512
        val=(s*ang.cos()).exp()*(s*ang.sin()).cos()
        lower=min(lower,val.lower())
    assert lower>0
    return lower


def supmass(rad,cutoffs):
    shells=json.loads((DATA/'radial_mass.json').read_text())
    allmass=[arb(0) for _ in range(4)]
    outmass=allmass.copy()
    for name,raw in shells.items():
        sc=1/arb(raw['det']).root(5)
        ell=(min(i for i,n in raw['table'][0])*sc).sqrt()
        for k,tab in enumerate(raw['table']):
            p=k+1;c=lower_real(rad,p)
            scale=sc**p
            small=ceil_upper(arb(cutoffs[k])**p/scale)
            cap=arb(30 if p==1 else 14)
            if p==1:
                z=PI*c
                assert z*cap-3>1
                count=(1+2*(cap+1).sqrt()/ell)**5
                growth=((cap+2)/(cap+1))**arb('2.5')
            else:
                z=2*PI*c.sqrt()
                assert (z*cap-3)*c.sqrt()*cap>2
                count=(1+4*(cap+1).sqrt()/ell)**5*(1+2*(cap+1)/ell**2+2*(cap+1).sqrt()/ell)**5
                growth=((cap+2)/(cap+1))**arb('7.5')
            ratio=growth*(-z).exp()
            assert ratio<1
            tail=count*(-cap*z).exp()/(1-ratio)
            for center in (0,1):
                du=int((name=='D5dual')!=bool(center))
                ks=[(4 if du else -1,0,1)] if p==2 else [
                    (0 if du else 2.5,1,0),(1,0,-.25 if du else 1),(1.5,0,1 if du else -.25)]
                for kind,w1,w3 in ks:
                    n=tail;o=tail
                    for key,wt in tab:
                        phi=kernels(scale*key*c,kind,p,0)[0]*wt
                        n+=phi
                        if key>small:o+=phi
                    w=arb(w3)/(X4*X5)
                    for b,weight in enumerate([abs(w),abs(arb(5).zeta()*(arb(w1)/X5+PI*w/15))]):
                        allmass[2*center+b]+=weight*n;outmass[2*center+b]+=weight*o
    return ([bounds(v)[1] for v in allmass],[bounds(v)[1] for v in outmass])


def derivative_bounds(n,data):
    nbin=128
    envelopes=[[] for _ in range(4)]
    hen=json.loads((DATA/'certificates.json').read_text())['forms']
    cu=json.loads((DATA/'d_balls.json').read_text())['results']
    for ob in range(4):
        h=[arb(x) for x in hen[['D5','D5dual'][ob//2]][['E3','Wilson'][ob%2]][1:]]
        a,b,c=[abs(arb(x)) for x in cu[ob//2]['cubics'][ob%2]]
        for j in range(nbin):
            u=(arb(j).union(arb(j+1)))/nbin
            d=(arb(j)/nbin).sqrt().union((arb(j+1)/nbin).sqrt())
            o=(1-arb(j+1)/nbin).sqrt().union((1-arb(j)/nbin).sqrt())
            first=h[1]+(h[0]-h[1])*u
            third=-3/arb(20).sqrt()*(a*d**3+c*o**3)-(arb(3)/10).sqrt()*b*d*o**2
            jet=[bounds(first)[0],bounds(third)[0]]
            for k in range(4,n+1):
                l=k//2;r=k-l
                terms=data[k]['blocks'][ob]
                z=arb(0)
                for s in range(l+1):
                    for t in range(r+1):
                        v=arb(terms[s][t])
                        power=(d**(s+t))*(o**(k-s-t))
                        z+=v*arb(comb(l,s)*comb(r,t)).sqrt()*power
                jet.append(max(data[k]['global_min'][ob],bounds(z)[0]))
            envelopes[ob].append(jet)
    return envelopes


def evaluate(n):
    boundsfile=DATA/f'radial_tensor_{n}.json'
    data={}
    for k in range(4,n+1):
        cache=DATA/f'radial_flatten_{k}.json'
        if cache.exists():data[k]=json.loads(cache.read_text())
        else:
            data[k]=flattening(k);cache.write_text(json.dumps(data[k])+'\n')
        print(k,data[k]['global_min'],flush=True)
    cut=data[n]['cutoffs'];assert all(x['cutoffs']==cut for x in data.values())
    env=derivative_bounds(n,data)
    outer={v:supmass(v,cut) for v in [.875,1.,1.0625,1.125,1.1875,1.25]}
    inner={v:supmass(v,cut) for v in [.25,.3125,.375,.4375,.5,.5625,.625]}
    best=[None]*4
    for j in range(1,100):
        r=arb(j)/256
        progress=False
        for ob in range(4):
            def big(R,vals):
                t=r/R
                return arb(vals[0][ob])/R**2*t**(n-1)*((n+1)-n*t)/(1-t)**2
            def little(R,vals):
                return arb(vals[1][ob])/R**2*sum(k*(r/R)**(k-2) for k in range(4,n+1))
            cost=min(big(v,w).upper() for v,w in outer.items())+min(little(v,w).upper() for v,w in inner.items())
            # Dropping positive higher coefficients makes the lower polynomial
            # monotone in radius and therefore valid throughout [0,r].
            worst=min((arb(jet[0])+sum(min(0.,jet[k-2])*r**(k-2)/factorial(k-1)
                                         for k in range(3,n+1))).lower() for jet in env[ob])
            val=bounds(worst-cost)[0]
            if val>0:
                best[ob]=dict(numerator=j,radius=j/256,margin=val,tail=bounds(cost)[1]);progress=True
        if not progress:break
    assert all(best)
    out=dict(degree=n,cutoffs=cut,best=best,outer_mass=outer,omitted_mass=inner)
    boundsfile.write_text(json.dumps(out,separators=(',',':'))+'\n')
    print(best,flush=True)


if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('degree',type=int,default=6,nargs='?');evaluate(a.parse_args().degree)
