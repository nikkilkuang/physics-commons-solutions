"""Exclude additional ambient local minima of the third-weight function on rational flats."""
import argparse
import gzip
import json
from collections import Counter
from concurrent.futures import ProcessPoolExecutor,as_completed
from functools import lru_cache
from itertools import product,combinations
from time import perf_counter

import numpy as np
import sympy as sp
from flint import arb,arb_mat

from ambient import am,bounds,certificate
from cover_higher_flats import families
from flat_derivatives import Derivatives,exact_logs,ranges,interval,select_packet,transverse
from flat_support import DATA,Flat,STABLE,ball_match,outside_poly
from lines import ball
from optimize import integer_reduce

OUT=DATA/'flat_minima'
SYST=arb(3)/128


@lru_cache(8)
def build(i,systole=3/128):
    f=Flat(families()[i]);g=Derivatives(f)
    syst=arb(systole)
    lower=[bounds((syst/(ball(q)*f.raw[0][1])).log())[0] for q in f.pure[0]]
    upper=[bounds((ball(q)*f.raw[1][1]/syst).log())[1] for q in f.pure[1]]
    box=np.array([np.floor(np.array(lower[:-1])*32)/32,np.ceil(np.array(upper[:-1])*32)/32])
    cand=np.array([v['parameter'] for v in f.dmetrics]).reshape(-1,f.n,2)
    constraints=[]
    for du in (0,1):
        for n in range(1,f.n):
            for ids in combinations(range(f.n),n):
                r=sum(f.ranks[j] for j in ids)
                min_sq=syst if r in (1,4) else 3*syst**2/4
                lam,threshold=f.poly[len(constraints)]
                req=bounds(arb(threshold)+min_sq.log()-2*STABLE.log())[0]
                constraints.append((lam,req))
    f.local_matrix=np.array([r for r,c in constraints])
    f.local_floor=np.array([c for r,c in constraints])
    return f,g,box,lower[-1],upper[-1],cand


def splitbox(f,lo,hi):
    width=(hi-lo)*np.sqrt(np.array(f.ranks[:-1])+np.array(f.ranks[:-1])**2/f.ranks[-1])
    j=width.argmax();mid=(lo[j]+hi[j])/2
    a=hi.copy();a[j]=mid;b=lo.copy();b[j]=mid
    return (lo,a),(b,hi)


def signed(z):
    for i,(l,h) in enumerate(z[:3]):
        if l>0 or h<0:return [i,float(l),float(h)]
    return None


def tighten(lo,hi,grad,jet):
    mid=(lo+hi)/2;hh=arb_mat(3,3);k=3
    for i in range(3):
        for j in range(i,3):hh[i,j]=hh[j,i]=interval(*jet[k]);k+=1
    v=arb_mat([[interval(l,r)-arb(m)] for l,r,m in zip(lo,hi,mid)])
    dg=arb_mat([[interval(*v)] for v in grad[:3]])
    g=dg+hh*v
    for i in range(3):
        a,b=bounds(g[i,0]);jet[i,0]=max(jet[i,0],a);jet[i,1]=min(jet[i,1],b)
        assert jet[i,0]<=jet[i,1]
    hm=np.array([[float(hh[i,j].mid()) for j in range(3)] for i in range(3)])
    eig,Q=np.linalg.eigh(hm)
    rr=arb_mat(Q[:,0,None].tolist())
    q=(rr.transpose()*hh*rr)[0,0]
    if q<0:return signed(jet),float(q.upper()),None
    try:C=arb_mat(np.linalg.inv(hm).tolist())
    except np.linalg.LinAlgError:return signed(jet),None,None
    if not abs(C.det())>0:return signed(jet),None,None
    K=arb_mat(mid[:,None].tolist())-C*dg+(arb_mat(np.eye(3,dtype=int).tolist())-C*hh)*v
    new=np.array([bounds(K[i,0]) for i in range(3)])
    return signed(jet),None,(np.maximum(lo,new[:,0]),np.minimum(hi,new[:,1]))


def negative(f,lo,hi):
    weights=ranges(f,lo,hi);ms,sc,_,_=f.raw[0]
    mid=np.array([(float(a)+float(b))/2 for a,b in weights])
    hm=float(sc.mid())*sum(np.asarray(m,float)*np.exp(v) for m,v in zip(ms,mid))
    u=sp.Matrix(integer_reduce(hm)[1]);assert abs(u.det())==1
    h=sum((am(u.T*m*u)*interval(a,b).exp()*sc for m,(a,b) in zip(ms,weights)),arb_mat(5,5))
    try:return certificate(h,'E3',10,4.75,True,True)
    except (ArithmeticError,ValueError,AssertionError,MemoryError,np.linalg.LinAlgError):return None


def work(i,prefix,cap,stop,systole=3/128,outdir=OUT,fast=False,short=False):
    start=perf_counter();f,g,box,dep0,dep1,cand=build(i,systole);lo,hi=box
    if short:
        from flat_short import pool,test
        if not hasattr(f,'marked_short'):f.marked_short=pool(f,box)
    d_radius=51/256 if short else 5/128
    for b in prefix:lo,hi=splitbox(f,lo,hi)[int(b)]
    leaves=[];hproof=[];negboxes=[];nodes=0;packets=0
    ranks=np.array(f.ranks)
    def visit(lo,hi,code,packet=None,pw=1e8,master=None):
        nonlocal nodes,packets
        nodes+=1
        wid=max(hi-lo)
        a,b=ranges(f,lo,hi)[-1]
        if b<=dep0 or a>=dep1:
            leaves.append([code,'systole']);return
        if fast:
            cut=outside_poly(f.local_matrix,f.local_floor,lo,hi)
            if cut>=0:
                leaves.append([code,'sublattice',int(cut)]);return
        if short:
            ev=test(f,f.marked_short,lo,hi,systole)
            if ev is not None:
                leaves.append([code,'short',*ev]);return
        if packet is None and wid>.38 and not (fast and systole>=1):
            for split,vals in g.parabolic(lo,hi):
                if vals[0]>0:
                    leaves.append([code,'cusp',split,vals[0]]);return
        if wid<(.38 if fast and systole>=1 else .7):
            idx,rad=ball_match(cand,ranks,lo,hi)
            if idx>=0 and rad<d_radius**2:
                leaves.append([code,'D',idx,rad]);return
            if packet is None or (wid<.095 and pw>.22) or (wid<.016 and pw>.06):
                cuts=(8,3.5) if wid>.16 else (11,4.75) if wid>.03 else (14,6)
                if fast and wid<.18:
                    if master is None:master=g.packet(lo,hi,14,6)
                    packet=select_packet(g,master,lo,hi,*cuts)
                else:packet=g.packet(lo,hi,*cuts)
                pw=wid;packets+=1
            jet=g.eval(packet,lo,hi,1 if wid>.11 else 2)[0]
            sg=signed(jet)
            if sg:
                leaves.append([code,'gradient',sg]);return
            if fast:
                ij,tr=transverse(g,packet,lo,hi);k=int(np.argmin(tr))
                if tr[k]<0:
                    leaves.append([code,'transverse_trace',ij[k].tolist(),tr[k]]);return
            if wid<=.11:
                mid=(lo+hi)/2
                center=g.eval(packet,mid,mid,1)[0]
                sg,curv,proposal=tighten(lo,hi,center,jet)
                if sg:
                    leaves.append([code,'mean',sg]);return
                if curv is not None:
                    leaves.append([code,'restricted_negative',curv]);return
                small=proposal if proposal is not None else (lo,hi)
                sl,sh=small
                if (sl>sh).any():
                    leaves.append([code,'Newton_empty']);return
                idx,rad=ball_match(cand,ranks,sl,sh)
                if idx>=0 and rad<d_radius**2:
                    leaves.append([code,'Newton_D',idx,rad]);return
                for j,(l,h) in enumerate(negboxes):
                    if np.all(sl>=l) and np.all(sh<=h):
                        leaves.append([code,'Newton_negative',j]);return
                if max(sh-sl)<.002:
                    pad=max(.000002,max(sh-sl)/4)
                    for width in [max(.00008,pad),0.]:
                        nl=sl-width;nh=sh+width
                        proof=negative(f,nl,nh)
                        if proof and proof['negative_interval'][0]>0:
                            j=len(hproof);hproof.append(dict(lo=nl.tolist(),hi=nh.tolist(),**proof));negboxes.append((nl,nh))
                            leaves.append([code,'Newton_negative',j]);return
        if len(code)>=stop or nodes>=cap:
            leaves.append([code,'open']);return
        l,r=splitbox(f,lo,hi);visit(*l,code+'0',packet,pw,master);visit(*r,code+'1',packet,pw,master)
    visit(lo,hi,prefix)
    out=dict(short=short,ball_radius=d_radius,index=i,id=f.id,prefix=prefix,box=box.tolist(),leaves=leaves,hessians=hproof,
             systole=systole,fast_traces=fast,nodes=nodes,packets=packets,seconds=perf_counter()-start)
    outdir.mkdir(exist_ok=True,parents=True)
    path=outdir/f'flat_{i:02d}_{prefix or "root"}.json.gz'
    with gzip.open(path,'wt') as z:json.dump(out,z,separators=(',',':'))
    return i,prefix,nodes,packets,dict(Counter(t[1] for t in leaves)),out['seconds']


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('indices',nargs='*',type=int)
    ap.add_argument('--prefix',type=int,default=4);ap.add_argument('--codes',nargs='*')
    ap.add_argument('--depth',type=int,default=56);ap.add_argument('--cap',type=int,default=2000000)
    ap.add_argument('--jobs',type=int,default=4)
    ap.add_argument('--systole',type=float,default=3/128);ap.add_argument('--out',type=type(OUT),default=OUT)
    ap.add_argument('--fast-traces',action='store_true');ap.add_argument('--short',action='store_true')
    a=ap.parse_args()
    if a.systole!=3/128 and a.out==OUT:ap.error('choose a distinct output directory for a conditional cutoff')
    codes=a.codes if a.codes else [''.join(t) for t in product('01',repeat=a.prefix)]
    todo=[(i,p) for i in (a.indices or range(8,16)) for p in codes if not (a.out/f'flat_{i:02d}_{p or "root"}.json.gz').exists()]
    with ProcessPoolExecutor(a.jobs) as pool:
        for f in as_completed([pool.submit(work,i,p,a.cap,a.depth,a.systole,a.out,a.fast_traces,a.short) for i,p in todo]):
            print(f.result(),flush=True)
