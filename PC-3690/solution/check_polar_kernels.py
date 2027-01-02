"""Independent harmonic, metric-differentiation and numerical shell checks for the rank-five marks."""
import json
from fractions import Fraction as F

import mpmath as mp
import numpy as np
import sympy as sp
from flint import ctx

from flat_support import DATA
from polar_heat import Polar,zonal
from ewald import generic,charges,compound,PAIRS


def harmonic():
    a,b=sp.symbols('a b')
    records=[]
    for rank in (1,2):
        for k in range(1,8):
            z=zonal(k,rank)
            H=sum(sp.Rational(c)*a**j*(a+b)**(k-j) for j,c in enumerate(z))
            lap=4*a*H.diff(a,2)+2*rank*H.diff(a)+4*b*H.diff(b,2)+2*(5-rank)*H.diff(b)
            assert lap.expand()==0 and z[-1]==1
            records.append((rank,k))
    return records


def independent_feature(m,s,k,kind,j,x):
    p=1+s//2;du=s%2
    def scaled(b,y):return mp.exp(y)*mp.gammainc(b,y,mp.inf)/y**b
    def seed(y):
        if kind==0:
            if p>1:return mp.mpf(0)
            return (1 if not du else -(-1)**j)*mp.hyp1f1(-j,mp.mpf(5)/2,2*y)
        if p==2:return (1 if not du else -(-1)**j)*mp.hyp1f1(-j,3,2*y)
        b,c=(1,mp.mpf('1.5')) if not du else (mp.mpf('1.5'),1)
        return (scaled(b,y)-(-1)**j*scaled(c,y))/2
    def metric(t):
        d=(1+t)**(mp.mpf(1)/p)
        return mp.exp((1-d)*x)*d**(1-p)*seed(x*d)
    return (1-2*du)**k*mp.diff(metric,mp.mpf(0),k)/(j+k+1)**k


def scalar_checks(m):
    count=0;worst=mp.mpf(0)
    for s in range(4):
        for k in range(8):
            for kind in (0,1):
                j=max(j for kk,t,j in m.tags if kk==k and t==kind)
                row=m.features[s][m.tags.index((k,kind,j))][k]
                for x in map(mp.mpf,['4.125','13.625','37.5']):
                    X=float(x)
                    got=mp.mpf(row.range(X,X).mid().str(41,radius=False))
                    want=independent_feature(m,s,k,kind,j,x)
                    err=abs(got-want)/(1+abs(want))
                    assert err<mp.mpf('3e-35'),(s,k,kind,j,x,got,want,err)
                    worst=max(worst,err);count+=1
    return count,str(worst)


def sums(m,vc,area):
    # Select the strongest mixed radial order at every spherical degree.
    which=[i for i,(k,b,j) in enumerate(m.tags) if
           j==max(n for h,a,n in m.tags if h==k and a==b)]
    total=np.zeros(len(which));B=np.linalg.cholesky(generic()).T
    e=np.array([2.,-1.,3.,0.,1.]);e/=np.linalg.norm(e)
    for du,V in enumerate((B,np.linalg.inv(B).T)):
        Z,P,w=charges(V.T@V,area,vc)
        for p,phys,W in [(1,Z@V.T,np.ones(len(Z))),(2,P@compound(V).T,w)]:
            q=(phys*phys).sum(axis=1);t=q**(1/p);x=p*np.pi*t
            if p==1:u=(phys@e)**2/q
            else:
                C=np.zeros((len(phys),5))
                for idx,(i,j) in enumerate(PAIRS):
                    C[:,i]-=e[j]*phys[:,idx];C[:,j]+=e[i]*phys[:,idx]
                u=(C*C).sum(axis=1)/q
            for ids in np.array_split(np.arange(len(x)),max(1,(len(x)+799)//800)):
                R,_=m.radial(2*(p-1)+du,x[ids]);M=np.vander(u[ids],m.S+1,increasing=True)
                vals=np.einsum('abj,ab->aj',R[:,:,which],M)
                total+=(np.exp(-x[ids])*W[ids]/t[ids]**(p-1))@vals
    delta=total-m.rhs_float[which]
    return [max(abs(delta[i]) for i,j in enumerate(which) if m.tags[j][0]==k) for k in range(8)]


if __name__=='__main__':
    ctx.prec=192;mp.mp.dps=65
    m=Polar('Wilson',0,1.3,1.32,1.3,13,7,8)
    harm=harmonic();n,err=scalar_checks(m)
    print('harmonic/scalar',len(harm),n,err,flush=True)
    low=sums(m,20,8.5);print('8.5/20',low,flush=True)
    high=sums(m,28,10.5);print('10.5/28',high,flush=True)
    out=dict(harmonic=harm,power_checks=n,relative_error=err,cutoffs=[[8.5,20],[10.5,28]],heat_errors=[low,high])
    (DATA/'polar_kernel_check.json').write_text(json.dumps(out,indent=2)+'\n')
