"""Replay the projective index-two trees with integer determinants and different controls."""
from concurrent.futures import ProcessPoolExecutor,as_completed
from fractions import Fraction as Q
from itertools import combinations,permutations
from pathlib import Path
from time import perf_counter
import argparse,gzip,json

from flint import fmpq_mat
import numpy as np
from numba import njit

from check_frame_domain import reference_vertices
from frame_certificate import FOLDER,root
from frame_projective_cover import game

OUT=FOLDER.parent/'replay'
PAIRS=np.array([(i,j) for i in range(15) for j in range(i)],np.int64)
SCALE=1<<27
TOP=Q(11313,8000)


def inputs():
    I=np.eye(5,dtype=np.int64)
    S=[15*V for V in [4*I,*reference_vertices()]];U=[]
    for v in S:
        z=3600*fmpq_mat(v.tolist()).inv()
        assert all(x.q==1 for x in z.entries())
        U.append(np.array(z.tolist(),dtype=np.int64))
    a=Q(39,32);c=Q(1319507,1000000)
    assert c**5<4<Q(1319508,1000000)**5
    # Slightly stronger thresholds than the producer, proved by the domain audit.
    D=Q(463,16);ext=Q(6725,256)
    assert D<Q('28.93921') and ext<Q(1261,48)
    levels=[D]*41+[ext]*16
    for i,j in combinations(range(5),2):
        for sg in (1,-1):
            v=I[i]+sg*I[j];S.append(60*np.outer(v,v));U.append(12*I);levels.append(a*c)
    ls=np.array([np.nextafter(float(z),-np.inf) for z in levels]);U=np.stack(U).reshape(-1,25);S=np.stack(S).reshape(-1,25)
    # A cofactor is evaluated by its literal 24 signed permutation terms.
    keys=[]
    for i,j in [(i,j) for i in range(5) for j in range(i,5)]:
        row=[k for k in range(5) if k!=j]
        col=[k for k in range(5) if k!=i]
        cc=[]
        for t in permutations(range(4)):
            sg=(-1)**(i+j+sum(t[p]>t[q] for p,q in combinations(range(4),2)))
            cc.append([sg,*[5*row[q]+col[t[q]] for q in range(4)]])
        keys.append(cc)
    floor=Q(15,4)/(4+8/a**5)
    return U,S,ls,np.array(keys,np.int64),np.nextafter(float(floor),-np.inf)


@njit(cache=True)
def features(v,U,S,ls,perms,first):
    # Inputs are exact numerators with denominator 2^52; find the common power.
    mask=0
    for x in v:mask|=abs(x)
    assert mask>0
    lowbit=mask&(-mask)
    den=(1<<52)//lowbit
    # At this height the 24 products and all subsequent integer contractions fit.
    assert den<=1024
    z=v//lowbit
    adj=np.zeros(25,np.int64);k=0
    for i in range(5):
        for j in range(i,5):
            c=0
            for m in range(24):
                p=perms[k,m]
                c+=p[0]*z[p[1]]*z[p[2]]*z[p[3]]*z[p[4]]
            adj[5*i+j]=c;adj[5*j+i]=c;k+=1
    det=0
    for i in range(5):det+=adj[5*i]*z[i]
    assert 0<=det<=den**5 and np.max(np.abs(adj))<=den**4
    # Each principal minor is nonnegative and any mixed one is bounded by
    # the geometric mean of its two principal minors on this semidefinite domain.
    Q0=det/float(den**5)
    L=np.empty(len(ls)+2);eq=z[0]/den
    if det==0:
        g0=0.;g1=0.;factor=0.
    else:
        g=Q0**.2;g0=g-2.**-40;g1=g+2.**-40
        assert g0>0 and g0**5*(1+2.**-44)<Q0 and g1**5*(1-2.**-44)>Q0
        factor=(g1/(5*Q0))*(1+2.**-48)
    for k in range(len(ls)):
        su=0;ss=0
        for j in range(25):
            su+=U[k,j]*z[j];ss+=S[k,j]*adj[j]
        if det:assert ss>0
        b=60.*ls[k]*float(det)/(float(ss)*den) if det else 0.
        y=su/(60.*den)
        L[k]=(b-y)-2.**-42*(1.+abs(b)+abs(y))
    L[-2]=(39/32)*g0/1.319508-eq-2.**-40
    L[-1]=first-eq-2.**-48
    return L,adj.astype(np.float64)/(den**4),factor,den


@njit(cache=True)
def witness(F):
    n,m=F.shape
    ids=np.empty(m,np.int64);q=0
    for j in range(m):
        smallest=F[:,j].min()
        if smallest>0.:return 1
        if F[:,j].max()>0.:ids[q]=j;q+=1
    if q==0:return 0
    rows=np.empty((q,n));ctl=np.empty((q,n),np.int64)
    for h in range(q):
        j=ids[h];largest=np.max(np.abs(F[:,j]))
        # Exact powers of two are unnecessary here: pay for both operations.
        for i in range(n):
            t=F[i,j]/largest
            ctl[h,i]=int(np.floor(SCALE*(t-2.**-48)))
            rows[h,i]=ctl[h,i]/SCALE
    w,_,_=game(rows,n)
    if w.max()<=0:return 0
    coeff=np.rint((w/w.max())*(1<<25)).astype(np.int64)
    assert coeff.min()>=0 and coeff.max()<=1<<25 and len(coeff)<110
    smallest=1<<62
    for i in range(n):
        v=0
        for h in range(q):v+=coeff[h]*ctl[h,i]
        smallest=min(smallest,v)
    return int(np.count_nonzero(coeff)) if smallest>0 else 0


@njit(cache=True)
def walls(pv,jac,mult,lhs,bound):
    # Gram entries and each adjugate here are exact dyadics.
    R=(jac@pv.T).T
    for i in range(len(pv)):
        for j in range(len(pv)):
            if mult[j]==0:bound[i,lhs+j]=0.;continue
            t=(R[i,j]+2.**-38)*mult[j]
            bound[i,lhs+j]=1.319507*pv[i,0]-1.414125*t-2.**-39*(1.+abs(t))


@njit(cache=True)
def check(v,U,S,ls,perms,first,codes):
    n=len(v);nr=len(ls)+2
    W=np.empty((n,nr));J=np.empty((n,25));f=np.empty(n)
    for i in range(n):
        a,b,x,d=features(v[i],U,S,ls,perms,first);W[i]=a;J[i]=b;f[i]=x
    # Stack actions replace one vertex, move the midpoint to the opposite
    # endpoint on the second visit, and restore both on return.
    Z=np.zeros((48,2,25),np.int64);T=np.zeros((48,2,nr+26))
    ids=np.zeros((48,3),np.int64);h=0;nn=0;mi=0;largest=0;total=0
    block=np.empty((n,nr+n));P=v.astype(np.float64)/(1<<52)
    for step in range(len(codes)):
        code=int(codes[step])
        if code:
            i,j=PAIRS[code-1];assert h<47
            ids[h,0]=i;ids[h,1]=j;ids[h,2]=0
            for k in range(2):
                b=i if k==0 else j
                Z[h,k]=v[b];T[h,k,:nr]=W[b];T[h,k,nr:-1]=J[b];T[h,k,-1]=f[b]
            M=(v[i]+v[j])//2;assert np.all(2*M==v[i]+v[j]);v[i]=M;P[i]=M.astype(np.float64)/(1<<52)
            W[i],J[i],f[i],den=features(M,U,S,ls,perms,first)
            h+=1;largest=max(largest,den);continue
        block[:,:nr]=W
        single=False
        for k in range(nr):
            if W[:,k].min()>1.e-14:
                single=True;break
        if single:nw=1
        else:
            walls(P,J,f,nr,block);nw=witness(block)
        if nw==0:return step,nn,mi,largest,total
        nn+=1;mi+=int(nw>1);total+=nw
        while h:
            d=h-1;i,j,s=ids[d]
            if s==0:
                v[j]=v[i];W[j]=W[i];J[j]=J[i];f[j]=f[i];P[j]=P[i]
                b=i;k=0;ids[d,2]=1
            else:b=j;k=1;h-=1
            v[b]=Z[d,k];P[b]=v[b].astype(np.float64)/(1<<52)
            W[b]=T[d,k,:nr];J[b]=T[d,k,nr:-1];f[b]=T[d,k,-1]
            if s==0:break
        if h==0:
            assert step+1==len(codes)
    assert len(codes)==2*nn-1 and h==0
    return -1,nn,mi,largest,total


def one(i):
    dest=OUT/f'{i:03d}.json'
    if dest.exists():return i,'saved'
    start=perf_counter();raw=gzip.decompress((FOLDER/f'{i:03d}.bin.gz').read_bytes());codes=np.frombuffer(raw,np.uint8)
    assert codes.max()<=105
    V=np.rint(root(i)*(1<<52)).astype(np.int64)
    t,n,m,d,w=check(V,*inputs(),codes)
    z=dict(index=i,nodes=len(codes),first_failed=int(t),leaves=int(n),multi=int(m),highest_denominator=int(d),weights=int(w),seconds=perf_counter()-start)
    if t<0:
        OUT.mkdir(exist_ok=True);tmp=dest.with_suffix('.part');tmp.write_text(json.dumps(z)+'\n');tmp.replace(dest)
    return i,z


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--indices',nargs='*',type=int);p.add_argument('--jobs',type=int,default=1)
    a=p.parse_args();ix=a.indices if a.indices is not None else sorted(int(f.stem) for f in FOLDER.glob('*.json'))
    with ProcessPoolExecutor(a.jobs) as pool:
        for t in as_completed([pool.submit(one,i) for i in ix]):print(t.result(),flush=True)
