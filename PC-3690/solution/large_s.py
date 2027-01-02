"""Independent Pluecker chart sums versus the split sums at s=25/2."""
from itertools import product
from math import gcd, pi
import json

import numpy as np
from numba import njit
from scipy import special

from ewald import PAIRS, X2, charges, compound, generic, xi

@njit(cache=True)
def chart_planes(bound):
    """All primitive signed-quotient Pluecker vectors in the Euclidean ball.

    Reconstruct the complementary three entries using the largest Pluecker
    coordinate (earliest breaks ties) as an affine Grassmannian chart.
    """
    ids = np.zeros((5,5), np.int64)
    for k in range(10):
        i,j=PAIRS[k]
        ids[i,j]=ids[j,i]=k
    result = []
    for pivot in range(10):
        i,j = PAIRS[pivot]
        others = [k for k in range(5) if k!=i and k!=j]
        q = np.zeros(10, np.int64)
        for m in range(1, int(bound)+1):
            q[pivot]=m
            pairs = [(a,b) for a in range(-m,m+1) for b in range(-m,m+1)
                     if a*a+b*b+m*m <=bound*bound]
            for a,b in pairs:
                for c,d in pairs:
                    z=a*d-b*c
                    if z%m or abs(z)>m*m:
                        continue
                    part=m*m+a*a+b*b+c*c+d*d+(z//m)**2
                    if part>bound*bound:
                        continue
                    for e,f in pairs:
                        x=a*f-b*e
                        y=c*f-d*e
                        if x%m or y%m or max(abs(x),abs(y))>m*m:
                            continue
                        if part+e*e+f*f+(x//m)**2+(y//m)**2>bound*bound:
                            continue
                        vals1=(a,c,e)
                        vals2=(b,d,f)
                        for l in range(3):
                            k=others[l]
                            q[ids[i,k]]=vals1[l] if i<k else -vals1[l]
                            q[ids[j,k]]=vals2[l] if j<k else -vals2[l]
                        k0,k1,k2=others
                        q[ids[k0,k1]]=z//m
                        q[ids[k0,k2]]=x//m
                        q[ids[k1,k2]]=y//m
                        good=True
                        div=m
                        for l in range(10):
                            if l<pivot and abs(q[l])==m:
                                good=False
                                break
                            div=gcd(div, abs(q[l]))
                        if good and div==1:
                            result.append(q.copy())
    out=np.empty((len(result),10))
    for k,q in enumerate(result):
        out[k]=q
    return out


def J(p,x):
    if p <= 0 and int(p) == p:
        return special.expn(int(1-p),x)
    return special.gammaincc(p,x)*special.gamma(p)/x**p


def continued(h,s=12.5, area=6.5,vq=16.):
    vp=1/(2*s-5)-1/(2*s)
    f=[-5/6,-5/6]
    pl=X2*vp
    for dual,m in enumerate((h,np.linalg.inv(h))):
        # The target rank-two series uses G=H^{-1}.
        v,q,w=charges(m,area,vq)
        x=pi*np.einsum('ij,ij->i',v@m,v)
        vp+=J(2.5-s if dual else s,x).sum()
        f[dual]+=J(1,x).sum()
        f[1-dual]+=J(1.5,x).sum()
        a=np.sqrt(np.einsum('ij,ij->i',q@compound(m),q))
        pl+=(2*w/a*J(2*(s if dual else 2.5-s)-1,2*pi*a)).sum()
    pl+=f[0]/(2*s-4)-f[1]/(2*s-1)
    return vp/float(xi(2*s)),pl/float(xi(2*s)*xi(2*s-1))


def direct(h,p,s,vs):
    m=h if p==1 else compound(np.linalg.inv(h))
    q=np.einsum('ij,ij->i',vs@m,vs)
    return (q**(-s)).sum()


if __name__=='__main__':
    bound=6
    vect=[r for r in product(range(-bound,bound+1),repeat=5)
          if 0<sum(i*i for i in r)<=bound**2 and gcd(*r)==1
          and next(i for i in r if i)!=abs(next(i for i in r if i))*-1]
    vect=np.array(vect,dtype=float)
    planes=chart_planes(bound)
    d={'s':12.5,'bound':bound,'unoriented_counts':[len(vect),len(planes)],'checks':{}}
    for name,h in [('identity',np.eye(5)),('generic',generic())]:
        apr=continued(h)
        part=[direct(h,p,12.5,a) for p,a in [(1,vect),(2,planes)]]
        bounds=[]
        for a,m in [(5,h),(10,compound(np.linalg.inv(h)))]:
            # Stieltjes bound: N(r)<=(1+2r)^a for Euclidean integer vectors.
            c=np.linalg.eigvalsh(m)[0]
            bounds.append(25/(25-a)*(1+2*bound)**a / (bound*np.sqrt(c))**25)
        d['checks'][name]=dict(continued=apr,partial=part,difference=(np.array(apr)-part).tolist(),
                               direct_tail_upper=bounds)
    print(json.dumps(d,indent=2))
