"""Exact grouped charge tensors for the independent shortest-section replay."""
from functools import lru_cache
from itertools import combinations
from math import gcd, isqrt

from flint import arb, fmpq, fmpq_mat
import numpy as np

from area_affine import packet
from certify import PI, X2, X4, X5, CFP, XI2DER
from check_higher_comparisons import tangent
from ewald import compound

UNIT = 1 << 55
EDGES = list(combinations(range(5), 2))


@lru_cache(41000)
def knot(slot, index):
    ab = []
    q = arb(index)/256
    for c, d in tangent(slot, index):
        assert d < 0
        intercept = c if slot < 2 else c-q*d
        slope = -d if slot < 2 else -d*q.sqrt()
        a = int((intercept*UNIT).lower().floor().unique_fmpz())
        b = int((slope*UNIT).upper().ceil().unique_fmpz())
        assert a >= 0 and b > 0 and max(a,b) < 2**63
        ab.append([a,b])
    return ab


def root_ceiling(a, q):
    v = int(a)**2
    q = int(q)
    m = isqrt(v//q)
    return m + int(m*m*q < v)


class Metric:
    def floating_metric(self, H, d):
        return np.linalg.inv(H) if d else H


def tensor(rows, weight):
    # For every output entry the bound also covers each partial integer sum.
    bound = sum(int(w)*int(v)**2 for w,v in zip(weight,np.abs(rows).max(1)))
    if bound >= 2**62:
        rows = rows.astype(object)
        weight = weight.astype(object)
    return (rows.T @ (rows*weight[:,None])).astype(object)


@lru_cache(1)
def blades():
    A = np.zeros((10,5,5), dtype=object)
    for j,(a,b) in enumerate(EDGES):
        A[j,a,b] = 1
        A[j,b,a] = -1
    return A


def scalar_data(raw, weight, K, degree, slot):
    E = K if degree == 1 else compound(K.astype(object))
    m = raw.shape[1]
    largest = int(abs(E).max())
    assert m*m*largest*int(abs(raw).max())**2 < 2**50
    q = ((raw@np.asarray(E,dtype=np.int64))*raw).sum(axis=1)
    assert q.min() > 0
    first = raw[np.arange(len(raw)),np.argmax(raw != 0,axis=1)]
    assert np.all(first > 0) and len(np.unique(raw,axis=0)) == len(raw)
    if degree == 1:
        assert np.all(weight == 1)
    else:
        divisor = np.gcd.reduce(np.abs(raw),axis=1)
        for n in np.unique(divisor):
            assert np.all(weight[divisor==n] == sum(i for i in range(1,n+1) if n%i==0))
        edge_id = {v:j for j,v in enumerate(EDGES)}
        for a,b,c,d in combinations(range(5),4):
            s = lambda i,j: raw[:,edge_id[i,j]]
            assert (s(a,b)*s(c,d)-s(a,c)*s(b,d)+s(a,d)*s(b,c)==0).all()
    index = np.maximum(256 if degree==1 else 128, np.rint(q*(256/64**(2*degree))).astype(np.int64))
    keep = index <= 36*256
    index,q,raw,weight = index[keep],q[keep],raw[keep],weight[keep]
    unique, inv = np.unique(index, return_inverse=True)
    coef = np.array([knot(slot,int(n)) for n in unique], dtype=np.int64)[inv]
    for j in range(2):
        alpha,beta = coef[:,j,:].T
        if degree == 2:
            beta = np.fromiter((root_ceiling(b,w) for b,w in zip(beta,q)),dtype=np.int64,count=len(q))
        assert int(beta.max())*int(weight.max()) < 2**63
        intercept = sum(int(a)*int(w) for a,w in zip(alpha,weight))
        C = tensor(raw,beta*weight)
        if degree == 2:
            A = blades()
            # Entry i,j is the contraction of the two skew rows with C and K.
            T = np.empty((5,5), dtype=object)
            for i in range(5):
                for j0 in range(i,5):
                    value = np.sum((A[:,i,:].T@C@A[:,j0,:])*K)
                    T[i,j0] = T[j0,i] = value
            C = T
        yield intercept,fmpq_mat(C.tolist())/UNIT


def support(v,d):
    H = np.array(v)
    H = H/np.linalg.det(H)**.2
    if d:
        H = np.linalg.inv(H)
    rows = packet(Metric(),H,8.,3.65)
    c1 = (-arb(1)/5-CFP)/X5
    c3 = (-arb(5)/8-X2*(arb(1)/5+CFP)-XI2DER)/(X4*X5)
    cs = [c3,arb(5).zeta()*(c1+PI*c3/15)]
    matrices = [[fmpq_mat(5,5),fmpq_mat(5,5)] for _ in range(2)]
    for du in range(2):
        M = np.linalg.inv(H) if du else H
        R = np.rint(64*np.linalg.cholesky(M).T).astype(np.int64)
        assert R.diagonal().min()>0 and int(abs(R).max())<2**14
        K = R.T@R
        for degree in (1,2):
            for o,(c,T) in enumerate(scalar_data(*rows[2*du+degree-1],K,degree,2*(degree-1)+du)):
                cs[o] += arb(fmpq(c,UNIT))
                matrices[o][du^d] += T
    return [(cs[o],*matrices[o]) for o in range(2)]
