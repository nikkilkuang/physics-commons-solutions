"""Exclude additional ambient minima near the non-D outputs of the gradient search."""
from argparse import ArgumentParser
from concurrent.futures import ProcessPoolExecutor,as_completed
from pathlib import Path
import json
import numpy as np
from flint import arb,arb_mat,ctx
from numba import njit

from ambient import am,bounds,chol,wedge
from box_charges import enumerate_box,proposal
from certify import PI,X4,X5
from kernel_table import FILE,down,phi,up
from optimize import FRAME
from stationary_basin_search import OUT,full_jet
from tail_bounds import split_upper
from validated_value import norm_values

MAX_RADIUS=1/32
RADII=[2.**(-i) for i in range(5,16)]+[0.]


def ball_metric(raw):
    h=arb_mat([[arb(x) for x in row] for row in raw])
    h=(h+h.transpose())/2
    return h/h.det().root(5)


def norm_boxes(rows,matrix):
    mid,err=proposal(matrix,np.max(np.abs(rows),axis=0),0)
    q=norm_values(rows,mid)
    return np.nextafter(q-err,-np.inf),np.nextafter(q+err,np.inf)


def mass_floor(floor,weight):
    # Nearest lower power of two; integer sums up to the scalar inversion.
    bins=np.frexp(floor)[1]-1
    return sum(int(weight[bins==b].sum())*arb(2)**(-3*int(b)) for b in np.unique(bins))


@njit(cache=True)
def curvature_sum(table,kind,weight,qlo,qhi,alo,ahi,blo,bhi,scale_lo,scale_hi,da,db):
    lower,upper=0.,0.
    for i in range(len(qlo)):
        q0=down(qlo[i]*scale_lo)
        q1=up(qhi[i]*scale_hi)
        a=down(alo[i]-up(qhi[i]*da))
        b=up(ahi[i]+up(qhi[i]*da))
        aa=0. if a<=0.<=b else down(min(a*a,b*b))
        ab=up(max(a*a,b*b))
        c=max(0., down(blo[i]-up(qhi[i]*db)))
        d=up(bhi[i]+up(qhi[i]*db))
        assert q0>0 and d>=c
        low=down(down(phi(table,kind,2,q1,False)*aa)-up(phi(table,kind,1,q0,True)*d))
        high=up(up(phi(table,kind,2,q0,True)*ab)-down(phi(table,kind,1,q1,False)*c))
        lower=down(lower+down(weight[i]*low));upper=up(upper+up(weight[i]*high))
    return lower,upper


def one(path):
    ctx.prec=150
    rec=json.loads(path.read_text())
    metric=np.asarray(rec['stationary_H'])
    _,g,hess=full_jet(metric,5.65,15.)
    eig,vec=np.linalg.eigh(hess)
    dest=OUT/'neighborhoods'/path.name
    if eig[0]>0:
        return rec['index'],'positive',float(eig[0])
    if dest.exists():
        stored=json.loads(dest.read_text())
        assert stored['index']==rec['index'] and stored['metric']==rec['stationary_H']
        assert stored['denominator']==2**20
        raw=np.asarray(stored['S_numerator'],dtype=np.int64)
        assert np.array_equal(raw,raw.T)
    else:
        raw=np.rint((2**20)*np.einsum('i,ijk->jk',vec[:,0],FRAME)).astype(np.int64)
        raw[-1,-1]=-np.trace(raw[:4,:4])
    S=am(raw)/2**20
    norm=sum(S[i,j]**2 for i in range(5) for j in range(5))
    assert sum(S[i,i] for i in range(5))==0 and 0<norm<arb('1.001')
    eye=am(np.eye(5,dtype=np.int64))
    generators=(S,(wedge(eye+S)-wedge(eye-S))/2)
    h=ball_metric(metric.tolist())
    root=chol(h);ir=root.inv().transpose()
    vc,rc=13,5.75
    dil=arb(MAX_RADIUS).exp()
    wide_v,wide_p=bounds(vc*dil)[1],bounds(rc*dil)[1]
    parts=[]
    for side,(m,t) in enumerate(((h,root),(h.inv(),ir))):
        u,lists=enumerate_box(m,wide_v,wide_p)
        t=t*am(u)
        for rank,(z,w) in enumerate(lists,1):
            R=t if rank==1 else wedge(t)
            L=generators[rank-1]
            assert int(w.max())*len(w)<2**50
            qlo,qhi=norm_boxes(z,R.transpose()*R)
            alo,ahi=norm_boxes(z,R.transpose()*L*R)
            blo,bhi=norm_boxes(z,(L*R).transpose()*(L*R))
            assert np.all(qlo>0)
            mass=mass_floor(qlo,w)
            kinds=([2,1] if side else [1,2]) if rank==1 else [4+side]
            parts.append((rank,kinds,w,(qlo,qhi,alo,ahi,blo,bhi),mass))
    table=np.load(FILE,mmap_mode='r')
    enclosures=[]
    for radius in RADII:
        summed=arb(0);mv=arb(0);mp=arb(0)
        for rank,kinds,w,boxes,mass in parts:
            kappa=(rank*norm).sqrt()
            delta=(arb(rank)*radius).exp()
            hs=(bounds(1/delta)[0],bounds(delta)[1],
                bounds(kappa*(delta-1))[1],bounds(kappa**2*(delta-1))[1])
            v=[]
            for kind in kinds:
                lo,hi=curvature_sum(table,kind,w,*boxes,*hs)
                v.append(arb(lo).union(arb(hi)))
            if rank==1:
                summed+=v[0]-v[1]/4
                mv+=mass*delta**3
            else:
                summed+=v[0]
                mp+=mass*delta**3
        tv,tp=split_upper(mv,mp,vc,rc)
        tail=norm*(arb(5)/4*2*(PI*(vc+1)+1)*tv+50*tp)
        output=(summed+arb(0,tail.upper()))/(X5*X4)
        enclosures.append([radius,*bounds(output)])
        if output<0:
            break
    assert enclosures[-1][2]<0
    witness=dict(index=rec['index'],metric=rec['stationary_H'],S_numerator=raw.tolist(),
                 denominator=2**20,vector=vc,area=rc,wide=[wide_v,wide_p],
                 counts=[int(v[2].sum()) for v in parts],
                 enclosures=enclosures,radius=enclosures[-1][0],upper=enclosures[-1][2],
                 sampled_gradient_norm=float(np.linalg.norm(g)),numerical_smallest=float(eig[0]))
    dest.parent.mkdir(exist_ok=True)
    tmp=dest.with_suffix('.partial')
    tmp.write_text(json.dumps(witness,separators=(',',':'))+'\n')
    tmp.replace(dest)
    return rec['index'],witness['radius'],witness['upper']


if __name__=='__main__':
    p=ArgumentParser()
    p.add_argument('indices',nargs='*',type=int)
    p.add_argument('--jobs',type=int,default=1)
    p.add_argument('--force',action='store_true')
    a=p.parse_args()
    files=[OUT/f'start_{i:04d}.json' for i in a.indices] if a.indices else sorted(OUT.glob('start_*.json'))
    with ProcessPoolExecutor(a.jobs) as pool:
        for f in as_completed([pool.submit(one,q) for q in files if a.force or not (OUT/'neighborhoods'/q.name).exists()]):
            print(*f.result(),flush=True)
