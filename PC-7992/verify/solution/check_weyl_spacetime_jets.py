"""Differential rows of the five Weyl components on arbitrary metric jets."""
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import comb, factorial
import numpy as np
from flint import nmod_mat

import check_metric as metric
import check_curvature_space as jets
from check_scalar_wave import lower_christoffel, coordinate_curvature
from check_jets import multiindices

D=5
dims=range(D)
slots=jets.metric_slots
pairs=jets.pairs
riem_slots=jets.slots
P=1009

def symbols(order,branch,r0=4,y0=metric.QQ(3,2)):
    metric.N=order+3
    r,y=r0+metric.dr,y0+metric.dy
    X,Y,S,g,inv,H,G=metric.carter_geometry(r,y,branch)
    # Only used with order <=4. Lowered connection differentiated at most 4 times.
    lo=lower_christoffel(g,False)
    def quadratic(a,b,c,d):
        return sum((lo[a][b][e]*G[e][c][d] for e in dims),metric.RING.zero)
    R=coordinate_curvature(g,False,quadratic,order)
    powers2=[(n-b,b) for n in range(order+1) for b in range(n+1)]
    ix2={a:i for i,a in enumerate(powers2)}
    def residue(v):
        return int(v.numerator)*pow(int(v.denominator),-1,P)%P
    @lru_cache(None)
    def series_scalar_constant(v):
        out=np.zeros(len(powers2),dtype=np.int64)
        out[0]=v%P
        return out
    def series(v):
        if isinstance(v,int):
            return series_scalar_constant(v)
        return np.array([residue(v.get(k,metric.QQ.zero)) for k in powers2],dtype=np.int64)
    def mul(left,right):
        return np.array([sum(left[ix2[j,k]]*right[ix2[a-j,b-k]]
                             for j in range(a+1) for k in range(b+1))%P
                         for a,b in powers2],dtype=np.int64)
    I=np.array([[series(v) for v in row] for row in inv])
    gamma=np.array([[[series(v) for v in row] for row in M] for M in G])
    Rarr={key:series(R(*key)) for key in product(dims,repeat=4)}
    top=[a for n in range(3) for a in multiindices(D,n)]
    ti={a:i for i,a in enumerate(top)}
    units=np.eye(D,dtype=np.int64)
    raw=np.zeros((len(powers2),len(riem_slots),len(top),15),dtype=np.int64)
    half=pow(2,-1,P)
    for n,((a,b),(c,d)) in enumerate(riem_slots):
        def add(i,j,alpha,v):
            raw[:,n,ti[tuple(alpha)],jets.hi[tuple(sorted((i,j)))]]+=v
        for i,j,k,l,sign in [(a,d,b,c,1),(b,c,a,d,1),(a,c,b,d,-1),(b,d,a,c,-1)]:
            add(i,j,units[k]+units[l],sign*series(half))
        for i,j,k,l,sign in [(a,d,b,c,1),(a,c,b,d,-1)]:
            for u,v,w,x in [(i,j,k,l),(k,l,i,j)]:
                for e in dims:
                    coeff=sign*half*gamma[e,w,x]
                    add(v,e,units[u],coeff)
                    add(u,e,units[v],coeff)
                    add(u,v,units[e],-coeff)
            for e,f in product(dims,repeat=2):
                add(e,f,top[0],-sign*mul(gamma[e,i,j],gamma[f,k,l]))
        indices=(a,b,c,d)
        for j,i in enumerate(indices):
            for e,f in product(dims,repeat=2):
                changed=indices[:j]+(f,)+indices[j+1:]
                add(i,e,top[0],-half*mul(I[e,f],Rarr[changed]))
    raw%=P
    contractions=np.zeros((len(powers2),20,55),dtype=np.int64)
    for row,(b,d) in enumerate(slots):
        for a,c in product(dims,repeat=2):
            sign,n=jets.index(a,b,c,d)
            contractions[:,row,n]+=sign*I[a,c]
    invert=metric.inverse_series
    L=[r*r*invert(X),-1,0,invert(X),2*invert(r*r*X)]
    screen=[[-y*y,0,0,1,-2*invert(y*y)],[0,0,1,0,0],[0,0,0,0,1]]
    l=np.array([series(v) for v in L])
    biv=np.array([[mul(l[a],series(m[b]))-mul(l[b],series(m[a]))
                   for a,b in pairs] for m in screen])
    for row,(i,j) in enumerate(list(combinations_with_replacement(range(3),2))[:-1],15):
        for s,ab in enumerate(pairs):
            for t,cd in enumerate(pairs):
                contractions[:,row,jets.wi[tuple(sorted((ab,cd)))]]+=mul(biv[i,s],biv[j,t])
    contractions%=P
    coefficients=[]
    for a,b in powers2:
        matrix=sum(contractions[ix2[j,k]]@raw[ix2[a-j,b-k]].reshape(55,-1)
                   for j in range(a+1) for k in range(b+1))%P
        coefficients.append(matrix.reshape(20,len(top),15))
    return np.array(coefficients),top,powers2,l[:,0],I[:,:,0]

def matrices(order,branch):
    coefficients,top,powers2,l,ginv=symbols(order,branch)
    beta=[a for n in range(order+3) for a in multiindices(D,n)]
    all_index={a:i for i,a in enumerate(beta)}
    out_mon=[a for n in range(order+1) for a in multiindices(D,n)]
    rows={}
    for alpha in out_mon:
        arr=np.zeros((20,len(beta),15),dtype=np.int64)
        for i,(j,k) in enumerate(powers2):
            if j>alpha[1] or k>alpha[2]:
                continue
            fac=comb(alpha[1],j)*comb(alpha[2],k)*factorial(j)*factorial(k)
            observed=np.array(alpha)
            observed[1]-=j
            observed[2]-=k
            indices=[all_index[tuple(observed+a)] for a in top]
            arr[:,indices]+=fac*coefficients[i]
        rows[alpha]=arr.reshape(20,-1)%P
    return rows,l,ginv

def rank(A):
    # Keep one array in the prime field. Entries are ordinary Python ints on conversion.
    return nmod_mat(A.tolist(),P).rank()

def test(order,branch):
    rows,l,g=matrices(order,branch)
    e=np.vstack([r[:15] for r in rows.values()])
    w=np.vstack([r[15:] for r in rows.values()])
    base=rank(e)
    allrank=rank(np.vstack((e,w)))
    print('order',order,'Ricci',base,'of',len(e),'Weyl jet',allrank-base,'of',len(w),'missing',base+len(w)-allrank,flush=True)
    expected={3:(735,280),4:(1610,630)}
    assert (base,allrank-base)==expected[order]
    if order==3:
        old=np.vstack((e,*[r[15:] for a,r in rows.items() if sum(a)<=2]))
        along=np.zeros_like(w[:5]); units=np.eye(5,dtype=np.int64)
        for i,j,k in product(dims,repeat=3):
            along+=l[i]*g[j,k]*rows[tuple(units[i]+units[j]+units[k])][15:]%P
        print('Lower + Ricci',rank(old),'after L wave',rank(np.vstack((old,along%P))),flush=True)

if __name__=='__main__':
    for jet_order in (3,4):
        test(jet_order,metric.ordinary)
