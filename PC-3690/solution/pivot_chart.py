"""Prepare reduced physical pivot boxes, short charges and comparison forms in rank five."""
import argparse
import gzip
import json
from fractions import Fraction
from itertools import combinations,product
from pathlib import Path
from time import perf_counter

import numpy as np
import sympy as sp
from flint import arb

from ambient import bounds
from area_affine import coefficients,packet
from basis_chamber_trials import Metric
from flat_support import DATA,REF,saturated_basis
from real_block_charts import RealChart,factor_file,find_family
from real_block_cover import CoverChart
from stationary_blocks import dgram

OUT=DATA/'pivot_charts'


def base(dim,fam,chart):
    if dim==14:
        cat=json.loads((DATA/'strata_catalogue.json').read_text())
        row=find_family(next(z for z in cat if z['dim']==14))
    else:
        row=json.loads(factor_file(dim).read_text())[fam]
    return RealChart(row,chart)


def directed(x,upper=False):
    return bounds(x)[int(upper)]


def subgroup_tests(m,global_min):
    a=arb(39)/32 if global_min else arb(19)/16
    area=arb(151)/128 if global_min else arb(3).sqrt()*a/2
    floors=(arb(1),a,area**2,area**2,a,arb(1))
    rows=[]
    for prefs in product(*(range(len(g)+1) for g in m.groups)):
        chosen={k for g,n in zip(m.groups,prefs) for k in g[:n]}
        r=len(chosen)
        if r in (0,5):continue
        other=sp.diag(*[int(i not in chosen) for i in range(5)])
        z=saturated_basis(m.b.T*other*m.b,r)
        ix2=(z.T*m.b.T*m.b*z).det()
        assert ix2.is_Integer and sp.integer_nthroot(int(ix2),2)[1]
        rows.append((sum(1<<i for i in chosen),directed(floors[r]/(m.scale**r*int(ix2)))))
    return rows


def probe_data(m,global_min):
    a=arb(39)/32 if global_min else arb(19)/16
    tests=[]
    for side,M in enumerate((m.b,m.b.inv().T)):
        den=int(sp.ilcm(1,*[c.q for c in M]));imat=np.asarray(M*den,np.int64)
        # These are candidate integral directions; exhaustiveness is not needed.
        z=np.array([v for v in product(range(-3,4),repeat=5) if any(v) and next(t for t in v if t)>0
                    and np.gcd.reduce(np.abs(v))==1],np.int64)
        y=z@imat.T
        ab=np.max(np.abs(y),axis=1)
        keep=(ab<=2*den)&((y*y).sum(axis=1)<=5*den*den)
        z,y=z[keep],y[keep]
        order=np.argsort((y*y).sum(axis=1),kind='stable')
        tests.extend((side,directed(a*den**2/m.scale**(1-2*side)),list(map(int,y[j]))) for j in order)
    return tests


def kz_tests(m):
    tests=[]
    for group in m.groups:
        for ix,i in enumerate(group[:-1]):
            d=len(group)-ix
            for v in product((-1,0,1),repeat=d):
                if not any(v) or next(t for t in v if t)<0 or not any(v[1:]):continue
                y=[0]*5
                for j,t in zip(group[ix:],v):y[j]=t
                tests.append((i,y))
    return tests


def start_box(m,prefix,global_min):
    lo,hi=m.box.copy()
    for ch in prefix:
        lo,hi=CoverChart.split(m,lo,hi)[int(ch)]
    low=list(lo[:4])+[-sum(hi[:4])]
    high=list(hi[:4])+[-sum(lo[:4])]
    d=2**26
    low=np.array([np.floor(d*directed(arb(z).exp()))/d for z in low])
    high=np.array([np.ceil(d*directed(arb(z).exp(),True))/d for z in high])
    if global_min and len(m.axes)==10:
        low[0]=max(low[0],39/32)
        high[0]=min(high[0],directed(arb(11313)/8000,True))
    return np.r_[low,lo[4:]],np.r_[high,hi[4:]]


def projected_arrays(m,points):
    raws=[]
    for z in points:
        H=m.floating_metric(z,0)
        c,T=coefficients(Metric(),packet(Metric(),H,8.,3.65),H)
        raws.append((z,c-REF,T))
    return raws


def sample_points(m,lo,hi,n,seed):
    from scipy.stats import qmc
    rng=qmc.Sobol(d=len(lo)-1,scramble=True,seed=seed)
    pick=[];a=np.log(lo[:5]);b=np.log(hi[:5]);elo=np.r_[a[:4],lo[5:]];ehi=np.r_[b[:4],hi[5:]]
    count=0
    while len(pick)<n and count<400:
        zz=elo+(ehi-elo)*rng.random(64);count+=1
        for z in zz:
            L=np.r_[z[:4],-sum(z[:4])]
            if L[4] <a[-1] or L[4]>b[-1] or (m.pm@z[:4]<m.pb-1.e-9).any():continue
            ok=True
            for k,(i,j) in enumerate(m.axes):
                if j==i+1 and np.exp(L[j]-L[i])+z[4+k]**2<1:
                    ok=False;break
            if ok:pick.append(z.copy())
            if len(pick)==n:break
    if not pick:pick=[(elo+ehi)/2]
    return np.stack(pick)


def metric_proxy(m,x):
    return m.floating_metric(np.r_[np.log(x[:4]),x[5:]],0)


def read_centers(dim,fam,j):
    out={}
    if dim<14:
        for name in ('covers','stationary','length','repaired'):
            for f in (DATA/f'real_{name}_{dim}').glob(f'chart_{fam:02d}_{j:02d}_*.json.gz'):
                with gzip.open(f,'rb') as inp:
                    tail=b''
                    for z in iter(lambda:inp.read(1<<20),b''):
                        tail=(tail+z)[-(1<<18):]
                try:
                    pos=tail.index(b'"centers":')+10
                    rows=json.JSONDecoder().raw_decode(tail[pos:].decode())[0]
                except (ValueError,UnicodeDecodeError):continue
                for row in rows:
                    raw=np.array(row['raw'],int);key=(int(row['dual']),tuple(raw.flat))
                    if key not in out:out[key]=row
    return out


def add_centers(out,H,thorough):
    from distance_search import nearby
    from reduce_search import match_d
    if thorough:
        choices=[(int(r['dual']),np.array(r['gram'],np.int64)) for r in nearby(H,.86)[0]]
    else:
        choices=[]
        for d,M in enumerate((H,np.linalg.inv(H))):
            G=np.rint(4.**.2*M).astype(np.int64);np.fill_diagonal(G,2*np.rint(4.**.2*np.diag(M)/2))
            if round(np.linalg.det(G))==4 and np.linalg.eigvalsh(G)[0]>0:choices.append((d,G))
    for d,G in choices:
        key=(d,tuple(G.flat))
        if key in out:continue
        tr,_=match_d(4.**(-.2)*G,False)
        if tr is None:continue
        g=sp.Matrix(G);u=sp.Matrix(tr)
        assert abs(u.det())==1 and u.T*g*u==dgram()
        out[key]=dict(dual=d,raw=G.tolist(),basis=tr.tolist())


def real_coeff(m,raw):
    T=np.zeros((2,5,5))
    d=int(raw['dual'])
    G=np.array(raw['raw'],float)
    s=4.**.2
    for side in (0,1):
        V=m.factors[side]
        Q=np.linalg.inv(G)*s if side==d else G/s
        T[side]=float((m.scale**(1-2*side)).mid())*(V@Q@V.T)
    return T


def export(dim,fam,j,code,n,additional,global_min,thorough,tag):
    out=OUT/f'{dim}_{fam}_{j}_{code or "all"}_{tag}'
    out.mkdir(parents=True,exist_ok=True);m=base(dim,fam,j)
    lo,hi=start_box(m,code,global_min)
    points=sample_points(m,lo,hi,n,369050+131*j+203*dim) if n else np.empty((0,dim))
    if additional:
        zz=np.loadtxt(additional,ndmin=2)
        assert zz.shape[1]==5+len(m.axes)
        points=np.vstack((points,np.column_stack((np.log(zz[:,:4]),zz[:,5:]))))
    centers=read_centers(dim,fam,j)
    for i,z in enumerate(points):
        add_centers(centers,m.floating_metric(z,0),thorough and i>=n)
    rows=list(centers.values())
    T0=np.array([real_coeff(m,row) for row in rows]).reshape(-1,2,5,5)
    tt=projected_arrays(m,points);sg=[];off=[]
    for point,c,T in tt:
        L=T.copy()
        for d in (0,1):
            P=m.factors[d]
            L[:,d]=(P@T[:,d]@P.T)*float((m.scale**(1-2*d)).mid())
        off.append(c);sg.append(L)
    T1=np.array(sg).reshape(-1,2,2,5,5)
    # A compact text input lets the C++ traversal be reproduced on its own.
    inp=out/'input.txt'
    kz=kz_tests(m);probes=probe_data(m,global_min);cuts=subgroup_tests(m,global_min)
    def line(f,values):
        f.write(' '.join(format(float(x),'.17g') if isinstance(x,(float,np.floating)) else str(int(x)) for x in values)+'\n')
    with inp.open('w') as f:
        line(f,[len(m.axes),len(cuts),len(kz),len(probes),len(rows),len(tt)])
        line(f,lo);line(f,hi)
        for pair in m.axes:line(f,pair)
        for row in cuts:line(f,row)
        for i,y in kz:line(f,[i,*y])
        for s,a,y in probes:line(f,[s,a,*y])
        for T in T0:line(f,T.ravel())
        for c,T in zip(off,T1):line(f,[*c,*T.ravel()])
    np.save(out/'support_points.npy',points)
    (out/'centers.json').write_text(json.dumps(rows)+'\n')
    meta=dict(dimension=dim,family=fam,chart=j,prefix=code,global_min=global_min,probes=len(probes),
              support_count=len(tt),centers=len(rows),shape_tests=cuts,pivot_bounds=[lo.tolist(),hi.tolist()],file=str(inp))
    (out/'domain.json').write_text(json.dumps(meta)+'\n')
    print(meta,flush=True)
    return out


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('dim',type=int);p.add_argument('fam',type=int);p.add_argument('chart',type=int)
    p.add_argument('--prefix',default='');p.add_argument('--supports',type=int,default=96);p.add_argument('--additional',type=Path)
    p.add_argument('--global-min',action='store_true');p.add_argument('--thorough',action='store_true');p.add_argument('--tag',default='first')
    a=p.parse_args();export(a.dim,a.fam,a.chart,a.prefix,a.supports,a.additional,a.global_min,a.thorough,a.tag)
