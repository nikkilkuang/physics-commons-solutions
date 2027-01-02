"""Tensor Chebyshev models for restricted gradients in the dimension-three binary charts."""
import argparse
import json
from functools import lru_cache
from itertools import product
from math import frexp, ldexp
from time import perf_counter

import numpy as np
from flint import arb
from numba import njit

from ambient import bounds
from binary_derivatives import BinaryJets, frac
from binary_fast import midrad
from binary_support import Chart
from flat_support import DATA
from kernel_table import FIRST, LAST, PARTS


def node_axis(l, h, n):
    return [(arb(l)+arb(h))/2+(arb(h)-arb(l))/2*
            (arb.pi()*(2*j+1)/(2*n)).cos() for j in range(n)]


def basis_packet(g, sector, pos, axes):
    """At the exact tensor nodes, enclose monomial factors for Q and its gradient."""
    lin=g.lin[sector]
    signed=[tuple(frac(v)*(1-2*(sector%2)) for v in pair) for pair in lin]
    term=[]
    for sec,power in pos:
        u,v=signed[sec];power=int(power)
        ex=[[((s*t).exp()) for t in ax] for s,ax in zip((u,v),axes)]
        xx=[[t**power, power*t**(power-1) if power else arb(0)] for t in axes[2]]
        term.append((ex[0],ex[1],xx,u,v))
    out=np.empty((np.prod([len(v) for v in axes]),len(pos),4,2))
    for i,(a,b,x) in enumerate(product(*(range(len(v)) for v in axes))):
        for j,(p,q,t,u,v) in enumerate(term):
            e=p[a]*q[b];f=e*t[x][0]
            for k,z in enumerate((f,u*f,v*f,e*t[x][1])):
                out[i,j,k]=bounds(z)
    return midrad(out[...,0],out[...,1])


@njit(cache=True)
def cell_at(q):
    m,k=frexp(q);k-=1
    if k<FIRST or k>LAST:raise ValueError('kernel table range')
    j=int(2*m*PARTS)-PARTS
    return (k-FIRST)*PARTS+j,ldexp((PARTS+j)/PARTS,k)


@njit(cache=True)
def first_kernel(table, kind, q, dq):
    # K_1=-K' is completely monotone. Use its degree-five Taylor polynomial
    # and the first omitted absolute term, with outward table entries.
    cell,left=cell_at(q)
    diff=q-left
    row=table[cell,kind]
    nom=row[6,0]/120.
    mag=row[6,1]/120.
    delta=(row[6,1]-row[6,0])/120.
    for j in range(4,-1,-1):
        fact=(1.,1.,2.,6.,24.)[j]
        nom=row[j+1,0]/fact-diff*nom
        mag=row[j+1,1]/fact+diff*mag
        delta=(row[j+1,1]-row[j+1,0])/fact+diff*delta
    rem=diff**6*row[7,1]/720.
    qlow=np.nextafter(q-dq,-np.inf)
    if qlow<=0:raise ValueError('uncertain positive norm')
    cell_lo=cell if qlow>=left else cell_at(qlow)[0]
    err=(delta+rem+mag*2.**-45+dq*table[cell_lo,kind,2,1])*(1+2.**-44)+2.**-850
    return nom,err


@njit(cache=True)
def point_sums(table, kinds, weight, weight_err, a, counts, factors, factor_error):
    values=np.zeros((len(factors),3));errors=np.zeros_like(values)
    for t in range(len(factors)):
        f=factors[t];de=factor_error[t]
        sums=np.zeros(3);abs_sum=np.zeros(3);err_sum=np.zeros(3)
        for i in range(len(a)):
            q=np.zeros(4)
            for h in range(a.shape[1]):
                for j in range(4):q[j]+=a[i,h]*f[h,j]
            k0=0.;ke=0.;kmass=0.
            for j,kind in enumerate(kinds):
                if kind<0:break
                k,e=first_kernel(table,kind,q[0],de[0])
                w=weight[j];we=weight_err[j]
                k0+=w*k;kmass+=abs(w*k)
                ke+=abs(w)*e+we*(abs(k)+e)
            ke=(ke+kmass*2.**-46)*(1+2.**-44)+2.**-850
            for j in range(3):
                v=-counts[i]*k0*q[j+1]
                sums[j]+=v;abs_sum[j]+=abs(v)
                err_sum[j]+=counts[i]*(de[j+1]*abs(k0)+(abs(q[j+1])+de[j+1])*ke)
        eps=(len(a)+8)*2.**-48
        for j in range(3):
            values[t,j]=sums[j]
            errors[t,j]=(err_sum[j]+abs_sum[j]*eps)*(1+eps)+2.**-800
    return values,errors


def samples(g,pack,axes):
    data,tail=pack
    dims=tuple(len(v) for v in axes)
    val=np.zeros((np.prod(dims),3));err=np.zeros_like(val);mass=np.zeros_like(val)
    for s,(low,high,w,pos,floors) in enumerate(data):
        a,ae=midrad(low,high)
        assert a.shape[1]<50 and len(a)<2**24 and max(w)<2**48
        f,fe=basis_packet(g,s,pos,axes)
        amax=np.abs(a).max(axis=0);emax=ae.max(axis=0)
        # An upper bound valid for every charge, and each of the four products.
        de=(amax@(fe+2.**-43*np.abs(f))+emax@(np.abs(f)+fe))*(1+2.**-42)+2.**-800
        wm,we=midrad(g.weights[s,:,0],g.weights[s,:,1])
        v,e=point_sums(g.table,g.kinds[s],wm,we,a,w,f,de)
        val+=v;err+=e;mass+=abs(v)
    err=(err+mass*2.**-45)*(1+2.**-44)+2.**-800
    assert np.isfinite(err).all() and np.isfinite(val).all()
    return val.reshape(*dims,3),err.reshape(*dims,3)


def make(chart,lo,hi,vc,rc):
    g=BinaryJets(chart)
    master=g.make(lo,hi,vc,rc,True)
    return g,g.select(master,lo,hi,vc,rc)


def interpolated(v,coords):
    from numpy.polynomial.chebyshev import chebval3d
    from scipy.fft import dctn
    n=np.array(v.shape[:3])
    cf=dctn(v,axes=(0,1,2),type=2,norm='backward')/np.prod(n)
    cf[0]*=.5;cf[:,0]*=.5;cf[:,:,0]*=.5
    return chebval3d(*coords,cf)


def benchmark(i,j,width,n,vc,rc):
    row=json.loads((DATA/'binary_factors.json').read_text())[i]
    c=Chart(row,j,local_systole=9/8)
    mid=c.box.mean(axis=0);lo=mid-width;hi=mid+width
    start=perf_counter();g,pack=make(c,lo,hi,vc,rc);made=perf_counter()-start
    axes=[node_axis(l,h,n) for l,h in zip(lo,hi)]
    samples(g,pack,[[ax[0]] for ax in axes])
    start=perf_counter();v,e=samples(g,pack,axes);seconds=perf_counter()-start
    gen=np.random.default_rng(36090)
    tests=[]
    for t in [np.zeros(3)]+list(gen.uniform(-1,1,(5,3))):
        p=mid+t*width
        exact=g.eval(pack,p,p,1)
        z=interpolated(v,t);val,err=samples(g,pack,[[arb(a)] for a in p])
        val=val.ravel();err=err.ravel()
        assert np.all(val-err-pack[1][0]<=exact[:,1]) and np.all(val+err+pack[1][0]>=exact[:,0])
        tests.append(dict(t=t.tolist(),poly=z.tolist(),point=val.tolist(),error=err.tolist(),reference=exact.tolist(),
                          difference=float(np.abs(val-z).max())))
    return dict(family=i,chart=j,box=[lo.tolist(),hi.tolist()],n=n,make_seconds=made,sample_seconds=seconds,
                counts=[len(a[0]) for a in pack[0]],tail=pack[1],max_sample_roundoff=e.max(axis=(0,1,2)).tolist(),held_out=tests)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--family',type=int,default=4);ap.add_argument('--chart',type=int,default=0)
    ap.add_argument('--width',type=float,default=.09);ap.add_argument('--n',type=int,default=7)
    ap.add_argument('--vc',type=float,default=10);ap.add_argument('--rc',type=float,default=4.75)
    ap.add_argument('--out')
    args=ap.parse_args()
    rec=benchmark(args.family,args.chart,args.width,args.n,args.vc,args.rc)
    if args.out:
        from pathlib import Path
        Path(args.out).write_text(json.dumps(rec,indent=2)+'\n')
    print(rec['make_seconds'],rec['sample_seconds'],rec['counts'],rec['max_sample_roundoff'],rec['tail'],max(r['difference'] for r in rec['held_out']))
