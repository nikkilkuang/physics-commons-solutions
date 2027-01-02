"""Mixed-vector systole exclusions on compact rational scaling families."""
from functools import lru_cache
from itertools import product
import numpy as np
from flint import arb

from ambient import bounds
from ewald import lattice_vectors
from optimize import integer_reduce


def pool(f,box):
    result=[]
    for du,(mats,scale,_,_) in enumerate(f.raw):
        found=set()
        for z in product(*(np.linspace(a,b,3) for a,b in zip(*box))):
            logs=list(z)+[-np.dot(f.ranks[:-1],z)/f.ranks[-1]]
            M=sum(np.asarray(m,float)*np.exp((1-2*du)*v) for m,v in zip(mats,logs))*float(scale.mid())
            R,u=integer_reduce(M)
            for v in lattice_vectors(np.linalg.cholesky(R).T,np.sqrt(2.5)):
                x=u@v
                if x[np.flatnonzero(x)[0]]<0:x=-x
                found.add(tuple(map(int,x)))
        raw=np.array(sorted(found),object).reshape(-1,5)
        labels=np.column_stack([((raw@np.asarray(m,object))*raw).sum(axis=1) for m in mats])
        assert not len(raw) or (min(labels.flat)>=0 and max(labels.flat)<2**49)
        labels,ix=np.unique(labels.astype(np.int64),axis=0,return_index=True)
        upper=np.nextafter(labels*bounds(scale)[1],np.inf)
        result.append((raw[ix].astype(int),upper))
    return result


@lru_cache(65536)
def vertex(ranks,du,z):
    ranks=list(ranks);w=list(map(arb,z))
    w.append(-sum((a*t for a,t in zip(ranks,w)),arb(0))/ranks[-1])
    return np.array([bounds(((1-2*du)*v).exp())[1] for v in w])


def test(f,marked,lo,hi,tau):
    for du,(raw,up) in enumerate(marked):
        if not len(raw):continue
        E=np.stack([vertex(tuple(f.ranks),du,v) for v in product(*zip(lo,hi))],axis=1)
        bound=np.nextafter((up@E).max(axis=1)*(1+2.**-45)+2.**-800,np.inf)
        j=np.argmin(bound)
        if bound[j]<=tau:return du,raw[j].tolist(),float(bound[j])
    return None
