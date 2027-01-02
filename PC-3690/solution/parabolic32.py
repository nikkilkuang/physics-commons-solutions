"""Complementary projection for the 2+3 shear torus evaluated at the dual Gram."""
from functools import lru_cache
from math import gcd
from pathlib import Path
from time import perf_counter
import argparse,json
import numpy as np
from scipy.special import kv

from ewald import energy,xi
from parabolic23 import Expansion,gram,nullplane,vector_series,divisors,pi,Z2,Z4,Z5,X2,X3,X4,X5


def dual_constant(B,C):
    D=np.linalg.det(B);t=D**(-1/6)
    A=C/D**(1/3);K=np.linalg.inv(B)*D**.5
    one=t**5*vector_series(A,2.5)+X2/X5*vector_series(K,1.,True)-1.5*np.log(t)/X5
    three=(t**15+t**5*X4/X5*vector_series(np.linalg.inv(A),2.)*vector_series(K,2.)+
           X3*X2/(X5*X4)*vector_series(A,1.5,True)-2*X2/(X5*X4)*np.log(t))
    return np.array([one,three,Z5*(one+pi*three/15)])


def dual_modes(B,C,freq):
    from scipy.special import zeta
    X=freq.reshape(-1,2,3);cr=np.cross(X[:,0],X[:,1]);p1=~cr.any(axis=1);p2=~p1
    D=np.linalg.det(B);Bi=np.linalg.inv(B);Ci=np.linalg.inv(C)
    out=np.zeros((len(X),3))
    @lru_cache(None)
    def section(a):
        P=nullplane(a)
        return vector_series(P@C@P.T,1.5)
    for i in np.where(p1)[0]:
        w=X[i];c=int(np.gcd.reduce(abs(w.ravel())))
        r=next(row for row in w if any(row));a=r//np.gcd.reduce(abs(r))
        p=next(j for j,v in enumerate(a) if v);b=w[:,p]//(c*a[p])
        u=b@Bi@b;v=a@Ci@a;z=2*pi*c*np.sqrt(u*v);sect=section(tuple(a))
        block=16*pi**2/(3*Z5*np.sqrt(D));ds=divisors(c)
        out[i,0]=block*np.sqrt(v/u)*kv(1,z)*sum(c/e**2 for e in ds)
        out[i,1]=(block*(u/v)/(D*u)**2*kv(2,z)*sum((c/e**2)**2 for e in ds)+
                  4*pi**2/(3*Z5*Z4)*np.sqrt(D)*sect*zeta(3)*sum(1/e**2 for e in ds)*z*kv(1,z))
    y=cr[p2];idx=np.gcd.reduce(abs(y),axis=1)
    normal=y//idx[:,None]
    f=np.einsum('vi,ij,vj->v',freq[p2],np.kron(Bi,Ci),freq[p2])
    area=np.sqrt(np.einsum('vi,ij,vj->v',y,C,y))/D
    s=2*pi*np.sqrt(f+2*area);xy=(2*pi)**2*area
    c=np.gcd.reduce(abs(freq[p2]),axis=1)
    @lru_cache(None)
    def weight(c,d):
        return sum(gcd(i,d//j)/(i*j)**3 for i in divisors(c) for j in divisors(d))
    ar=np.array([weight(int(a),int(b//a)) for a,b in zip(c,idx)])
    q=np.einsum('vi,ij,vj->v',normal,C,normal)
    out[p2,1]=4*pi**2/(3*Z5*Z4)*np.sqrt(D)*ar/q**1.5*(s*kv(1,s)+xy*kv(0,s))
    out[:,2]=Z5*(out[:,0]+pi*out[:,1]/15)
    return out


def test(n,cut):
    from flat_support import DATA
    rec=json.loads((DATA/'parabolic23_trial.json').read_text())
    B=np.array(rec['B']);C=np.array(rec['C'])
    F=Expansion(B,C,cut,16);coef=dual_modes(B,C,F.freq);T=dual_constant(B,C)
    g=np.array([1,11,19,62,97,133])
    X=((np.outer(np.arange(n),g)+n//2)%n-n//2)/n
    physical=np.array([energy(np.linalg.inv(gram(B,C,x.reshape(2,3))),4.5,11.) for x in X])
    tr=np.fft.fft(physical,axis=0)/n;model=np.zeros((n,3));model[0]=T
    k=F.freq@g%n;np.add.at(model,k,coef/2);np.add.at(model,(-k)%n,coef/2)
    err=abs(tr-model).max(axis=0)
    assert max(err)<3.e-6
    return dict(order=n,cut=cut,frequencies=len(k),generator=g.tolist(),maxerr=err.tolist(),
                value_at_origin=physical[0].tolist(),constant=T.tolist())


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--order',type=int,default=257);p.add_argument('--cut',type=float,default=31)
    p.add_argument('--out',type=Path);a=p.parse_args()
    t=perf_counter();z=test(a.order,a.cut);z['seconds']=perf_counter()-t
    if a.out:a.out.write_text(json.dumps(z,indent=2)+'\n')
    print(z)
