"""Lower envelopes of the target residuals for two binary flag sections."""
from itertools import product
from math import gcd
from pathlib import Path
import json

import numpy as np
from flint import arb

from ambient import bounds
from flat_support import DATA, STABLE
from kernel_table import down
from verify_spectral import Functional, PI

RES=1024
MAX=6
SDEN=128
TDEN=128
TMIN=-1.25
TMAX=.296875
SMAX=1.5


def sigma(n):
    return sum(d for d in range(1,n+1) if n%d==0)


def individual(fun):
    """Unweighted lower for the full Gaussian residual per vector or sublattice."""
    arr=np.zeros((4,MAX*RES+1))
    for k in range(4):
        for j in range(RES,MAX*RES):
            l=arb(j)/RES;h=arb(j+1)/RES
            x=(1+(k>=2))*PI
            a,b=bounds(l*x)[0],bounds(h*x)[1]
            c=fun.residual_lower(k,a,b)
            if c is not None and c>0:
                v=c*(-arb(b)).exp()/(h if k>=2 else 1)
                arr[k,j]=max(0.,bounds(v)[0])
        # A competitor is strictly stable, so arguments below one can be ignored.
        arr[k,:RES]=arr[k,RES]
    return np.minimum.accumulate(arr,axis=1)


def lookup(table,radius):
    # The adverse high endpoint of every underlying grid cell is included.
    idx=np.clip(np.floor(radius*RES).astype(int),0,MAX*RES)
    return table[idx]


def sections(fun):
    singles=individual(fun)
    nS=int(SMAX*SDEN)+1
    nT=round((TMAX-TMIN)*TDEN)+1
    ss=np.array([bounds((arb(j)/SDEN).exp())[1] for j in range(nS)])
    ts=[arb(round(TMIN*TDEN)+j)/TDEN for j in range(nT)]
    et=np.array([bounds((-t).exp())[1] for t in ts])
    minx=np.array([bounds((1-(-t).exp()).sqrt())[0] if t>0 else 0. for t in ts])
    binary=np.zeros((2,nS,nT))
    plane=np.zeros((2,nS))
    for du in (0,1):
        for j,s in enumerate(ss):
            area=bounds((arb(j)/(2*SDEN)).exp())[1]
            for m in range(1,6):
                term=sigma(m)*lookup(singles[2+du],np.nextafter(m*area,np.inf))
                plane[du,j]=np.nextafter(plane[du,j]+np.nextafter(term,-np.inf),-np.inf)
        out=np.full((nS,nT),np.inf)
        for j in range(32):
            a,b=j/64,(j+1)/64
            eligible=minx<=b
            if not np.any(eligible):continue
            # Volumes only use log boxes which allow x in [0,1/2].
            # The signed enumeration counts n=0,m>0 and n>0,m any.
            vals=np.zeros((nS,len(ts)))
            for m in (1,2,3):
                radius=np.nextafter(ss*m*m,np.inf)
                vals=np.nextafter(vals+lookup(singles[du],radius)[:,None],-np.inf)
            for n in range(1,4):
                for m in range(-5,6):
                    # Exact dyadic endpoint arithmetic at these small integers.
                    w=max(abs(m+n*a),abs(m+n*b))**2
                    z=np.nextafter(np.nextafter(n*n*et,np.inf)+w,np.inf)
                    radius=np.nextafter(ss[:,None]*z,np.inf)
                    vals=np.nextafter(vals+lookup(singles[du],radius),-np.inf)
            out[:,eligible]=np.minimum(out[:,eligible],vals[:,eligible])
        # Give infeasible tau values the value of their nearest lower grid row.
        for j in range(1,nT):
            if not np.isfinite(out[0,j]):out[:,j]=out[:,j-1]
        assert np.isfinite(out).all()
        # Restore monotonicity conservatively against any binary64 ulp irregularity.
        binary[du]=np.minimum.accumulate(np.minimum.accumulate(out,axis=0)[:,::-1],axis=1)[:,::-1]
        plane[du]=np.minimum.accumulate(plane[du])
    return binary,plane,singles


def make():
    records=[]
    for obj in ('E3','Wilson'):
        paths=[DATA/('lower_E3_compact_19.json' if obj=='E3' else 'lower_Wilson_19.json'),
               DATA/'stable_functionals'/(obj+'.json')]
        for i,path in enumerate(paths):
            f=Functional(path)
            b,p,s=sections(f)
            targ=DATA/f'flag_envelope_{obj}_{i}.npz'
            np.savez(targ,binary=b,plane=p,singles=s,base=bounds(f.lower)[0])
            print(targ.name,bounds(f.lower)[0],b[0,5,160],p[0,5],flush=True)
            records.append(dict(objective=obj,source=str(path.relative_to(DATA)),file=targ.name))
    (DATA/'flag_envelopes.json').write_text(json.dumps(records,indent=2)+'\n')


if __name__=='__main__':
    make()
