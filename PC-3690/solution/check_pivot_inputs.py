"""Independently verify the geometric inputs and every directed scalar and tensor in a pivot packet."""
import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
from functools import lru_cache
from itertools import combinations, product
from math import gcd
from pathlib import Path
import json

import numpy as np
import sympy as sp
from flint import arb, ctx

from certify import CFP, PI, X2, X4, X5, XI2DER
from check_real_blocks import compare_constraints, halves, verify_family
from contact_integer_support import knot, UNIT
from flat_support import DATA
from lines import ball
from pivot_chart import OUT, base
from real_block_charts import factor_file
from stationary_blocks import dgram

EDGES = list(combinations(range(5),2))
TRI = np.tril_indices(5)
STEP = 1 << 32
PAR = (arb('68.831070127'),arb('26.231529092'))


def check_table():
    path=OUT/'tangent_table.txt'
    with path.open() as inp:
        den,cap,uw,um=map(int,inp.readline().split())
        a=np.loadtxt(inp,dtype=np.int64).reshape(4,den*cap+1,2,2)
    assert (den,cap,uw,um)==(256,36,2**25,2**18)
    count=0
    for s in range(4):
        for k in range(den if s<2 else den//2, cap*den+1):
            for o,(lo,hi) in enumerate(knot(s,k)):
                assert int(a[s,k,o,0])*(UNIT//uw)<=lo
                assert int(a[s,k,o,1])*(UNIT//uw)>=hi
                count+=1
    rec=dict(directed_tangents=count,weight_unit=uw,matrix_unit=um)
    (OUT/'table_audit.json').write_text(json.dumps(rec)+'\n')
    return rec


def index_of(B, chosen):
    r=B.rows-len(chosen)
    rem=B[[i for i in range(5) if i not in chosen],:]
    d=0
    for cols in combinations(range(5),r):
        d=gcd(d,int(rem[:,list(cols)].det()))
    k=abs(int(B.det()))
    assert d and k%d==0
    return k//d


def inside_chart(m, meta, lo, hi):
    compare_constraints(m)
    l,h=m.box.copy()
    for bit in meta['prefix']:
        l,h=halves(m,l,h)[int(bit)]
    assert np.array_equal(lo[5:],l[4:]) and np.array_equal(hi[5:],h[4:])
    low=[arb(float(x)) for x in l[:4]]+[-sum((arb(float(x)) for x in h[:4]),arb(0))]
    top=[arb(float(x)) for x in h[:4]]+[-sum((arb(float(x)) for x in l[:4]),arb(0))]
    for i in range(5):
        bl=low[i].exp();bt=top[i].exp()
        if i==0 and meta['global_min']:
            bl=max(bl,arb(39)/32);bt=min(bt,arb(11313)/8000)
        assert arb(float(lo[i]))<=bl and arb(float(hi[i]))>=bt
    return m.box.tolist()


def center(row, coeff, m):
    U=sp.Matrix(row['basis']);C=sp.Matrix(row['raw']);d=row['dual']
    assert d in (0,1) and abs(U.det())==1 and U.T*C*U==dgram()
    for s,P in enumerate((m.b,m.b.inv().T)):
        V=P*(C.inv() if s==d else C)*P.T
        scale=arb(4).root(5)**(1 if s==d else -1) * m.scale**(1-2*s)
        for i in range(5):
            e=[arb(float(coeff[s,i,j]))-scale*ball(V[i,j]) for j in range(5)]
            assert e[i]>sum((abs(z) for j,z in enumerate(e) if i!=j),arb(0))


def fixed_scale(det, side, den, sq):
    # The exact tenth power avoids agreement between two floating normalizations.
    num=(2**18*STEP)**10
    div=den**20*sq**5
    if side:num*=det**2
    else:div*=det**2
    x,_=sp.integer_nthroot(num//div,10)
    x=int(x)
    assert x**10*div<=num<(x+1)**10*div
    return x


@lru_cache(800000)
def unit(det, side, den, sq):
    return fixed_scale(det,side,den,sq)


def tensor_check(slot, z, wt, compressed, R, det, P, den):
    p=1+slot//2;s=slot%2
    a=z[:,1:6] if p==1 else z[:,1:]
    amax=int(np.max(abs(a)))
    assert np.all(z[:,0]==slot) and np.all(np.any(a!=0,axis=1))
    assert len(np.unique(a,axis=0))==len(a) and np.all(a[np.arange(len(a)),np.argmax(a!=0,axis=1)]>0)
    assert amax<2048 and int(abs(R).max())<2**16
    if p==1:
        assert np.all(z[:,6:]==0) and np.all(wt==1)
        b=a@P.T
        assert int(abs(b).max())**2<2**48
        T=b[:,:,None]*b[:,None,:]
        sq=np.ones(len(a),np.int64)
    else:
        d=np.gcd.reduce(abs(a),axis=1)
        for v in np.unique(d):
            sig=sum(j for j in range(1,int(v)+1) if v%j==0)
            assert np.all(wt[d==v]==sig)
        blade=np.zeros((len(a),5,5),np.int64)
        for k,(i,j) in enumerate(EDGES):
            blade[:,i,j]=a[:,k];blade[:,j,i]=-a[:,k]
        for i,j,k,l in combinations(range(5),4):
            assert np.all(blade[:,i,j]*blade[:,k,l]-blade[:,i,k]*blade[:,j,l]+blade[:,i,l]*blade[:,j,k]==0)
        # The compression tensor is (P Z R^t)(P Z R^t)^t. Independent
        # physical wedge coordinates of R Z R^t give its squared reference area.
        assert 5*(25*int(abs(P).max())*amax*int(abs(R).max()))**2<2**60
        assert 10*(25*int(abs(R).max())**2*amax)**2<2**62
        B=P@blade@R.T
        T=B@B.transpose(0,2,1)
        W=R@blade@R.T
        sq=sum((W[:,i,j]**2 for i,j in EDGES),np.zeros(len(a),np.int64))
        assert sq.min()>0
    ind,ii=np.unique(sq,return_inverse=True)
    scale=np.array([unit(det,s,den,int(x)) for x in ind],np.int64)[ii,None]
    Z=T[:,TRI[0],TRI[1]]
    C=compressed.copy()
    for j,(a,b) in enumerate(zip(*TRI)):
        if a==b:C[:,j]-=3
    # Maximum before either signed multiplication and subtraction.
    if int(abs(C).max())*STEP>=2**61 or int(abs(Z).max())*(int(scale.max())+1)>=2**61:
        C=C.astype(object);Z=Z.astype(object)
    v=C*STEP
    assert np.all(abs(v-Z*scale)<33*STEP//64)
    assert np.all(abs(v-Z*(scale+1))<33*STEP//64)
    # A whole 5 by 5 compression error has norm at most 5 * 33/64 < 3.


def check_charge_packet(folder,m,pp,denomin):
    c1=(-arb(1)/5-CFP)/X5
    c3=(-arb(5)/8-X2*(arb(1)/5+CFP)-XI2DER)/(X4*X5)
    const=[c3,arb(5).zeta()*(c1+PI*c3/15)]
    with np.load(folder/'charges.npz') as data:
        lab=data['rows'];rr=data['R'];start=data['offsets']
    with (folder/'packets.txt').open() as inp:
        n,c,d=inp.readline().split();assert int(n)==len(rr)==len(start)-1 and start[-1]==len(lab)
        assert all(arb(float(x))<v-w for x,v,w in zip((c,d),const,PAR))
        for k,(a,b) in enumerate(zip(start,start[1:])):
            n,*point=inp.readline().split();assert int(n)==b-a and len(point)==5+len(m.axes)
            pre=np.loadtxt(inp,dtype=np.int64,max_rows=int(n),ndmin=2)
            labels=lab[a:b]
            assert np.array_equal(pre[:,0],labels[:,0])
            for slot in range(4):
                s=slot%2;pick=pre[:,0]==slot
                assert sp.Matrix(rr[k,s]).det()!=0
                tensor_check(slot,labels[pick],pre[pick,1],pre[pick,2:],rr[k,s],m.det,pp[s],denomin[s])
        assert not inp.read().strip()
    return len(rr),len(lab)


def audit(folder):
    ctx.prec=128
    if (folder/'empty.json').exists():
        meta=json.loads((folder/'empty.json').read_text())
        m=base(meta['dimension'],meta['family'],meta['chart'])
        compare_constraints(m)
        assert np.any(m.box[0] > m.box[1])
        out=dict(empty=True)
        (folder/'input_audit.json').write_text(json.dumps(out)+'\n')
        return folder.name,out
    meta=json.loads((folder/'domain.json').read_text())
    m=base(meta['dimension'],meta['family'],meta['chart'])
    raw=[m.b,m.b.inv().T]
    denomin=[int(sp.ilcm(1,*[v.q for v in b])) for b in raw]
    pp=[np.array(b*d,np.int64) for b,d in zip(raw,denomin)]
    assert all(np.array_equal(K,sp.eye(1)) for K in m.blocks)
    mark=arb(39)/32 if meta['global_min'] else arb(19)/16
    area2=(arb(151)/128)**2 if meta['global_min'] else 3*mark**2/4
    fs=[arb(1),mark,area2,area2,mark,arb(1)]
    with (folder/'input.txt').open() as inp:
        n,nc,nk,nv,ng,ns=map(int,inp.readline().split());assert ns==0 and n==len(m.axes)
        lo,hi=[np.array(list(map(float,inp.readline().split()))) for _ in range(2)]
        inside_chart(m,meta,lo,hi)
        for i,j in m.axes:assert list(map(int,inp.readline().split()))==[i,j]
        for _ in range(nc):
            ma,b=inp.readline().split();mask=int(ma);ids=[i for i in range(5) if mask>>i&1]
            r=len(ids);assert 0<r<5
            for g in m.groups:assert [i for i in g if i in ids]==list(g[:sum(i in ids for i in g)])
            k=index_of(m.b,ids)
            assert 0<arb(float(b))<fs[r]/(k**2*m.scale**r)
        for _ in range(nk):
            i,*v=map(int,inp.readline().split());grp=next(g for g in m.groups if i in g)
            assert any(v) and all(x==0 or j in grp[grp.index(i):] for j,x in enumerate(v))
        inverses=[(b*d).inv() for b,d in zip(raw,denomin)]
        for _ in range(nv):
            side,threshold,*data=inp.readline().split();s=int(side)
            u=inverses[s]*sp.Matrix(list(map(int,data)))
            assert all(v.is_Integer for v in u) and any(u)
            assert arb(float(threshold))<mark*denomin[s]**2/m.scale**(1-2*s)
        rows=json.loads((folder/'centers.json').read_text());assert len(rows)==ng
        for row in rows:
            center(row,np.fromstring(inp.readline(),sep=' ').reshape(2,5,5),m)
        assert not inp.read().strip()
    ntemplates,nrows=check_charge_packet(folder,m,pp,denomin)
    out=dict(templates=ntemplates,charge_rows=nrows,centers=ng,vector_probes=nv,pivot_tests=nk,shape_cuts=nc)
    (folder/'input_audit.json').write_text(json.dumps(out)+'\n')
    return folder.name,out


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('dirs',nargs='*',type=Path)
    parser.add_argument('--table',action='store_true');parser.add_argument('--jobs',type=int,default=1)
    opts=parser.parse_args();ctx.prec=128
    if opts.table:print(check_table(),flush=True)
    paths=[f for f in opts.dirs if (f/'charges.npz').exists() or (f/'empty.json').exists()]
    with ProcessPoolExecutor(max_workers=opts.jobs) as pool:
        for job in as_completed([pool.submit(audit,f) for f in paths]):print(*job.result(),flush=True)
