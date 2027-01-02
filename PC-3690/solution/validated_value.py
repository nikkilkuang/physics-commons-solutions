"""Interval value at a rational Gram matrix, using directly enumerated Plücker charges."""
import argparse,json,math
from pathlib import Path
from time import perf_counter
import numpy as np
import sympy as sp
from flint import arb,arb_mat
from numba import njit
from ambient import bounds,chol,wedge,symm,am
from box_charges import enumerate_box,proposal
from certify import X5,X4,X2,PI,CFP,XI2DER
from ewald import generic
from interval_value import integer_multiple
from kernel_table import FILE,phi,up,down
from tail_bounds import split_upper

@njit(cache=True)
def norm_values(rows,m):
    a=np.empty(len(rows))
    for k in range(len(rows)):
        q=rows[k];v=0.
        for i in range(len(q)):
            if q[i]:
                t=0.
                for j in range(len(q)):t+=m[i,j]*q[j]
                v+=q[i]*t
        a[k]=v
    return a

@njit(cache=True)
def value_sum(table,qlo,qhi,wt,kinds):
    val=np.zeros((len(kinds),2))
    for k in range(len(wt)):
        for j,kind in enumerate(kinds):
            val[j,0]=down(val[j,0]+down(wt[k]*phi(table,kind,0,qhi[k],False)))
            val[j,1]=up(val[j,1]+up(wt[k]*phi(table,kind,0,qlo[k],True)))
    return val

def input_ball(gram):
    c=sp.Matrix(gram)
    if c.shape!=(5,5) or c!=c.T:raise ValueError('expected symmetric five by five Gram matrix')
    c=integer_multiple(c)
    if not c.is_positive_definite:raise ValueError('Gram matrix must be positive definite')
    return am(c)/arb(int(c.det())).root(5)

def evaluate_ball(h,vc=13,rc=5.5,log_radius=0):
    """Enclose all determinant-one metrics between exp(±log_radius) times h."""
    chol(h)
    radius=arb(log_radius)
    if not radius>=0:
        raise ValueError('the comparison radius must be nonnegative')
    dil=radius.exp()
    wide_v,wide_p=(bounds(dil*vc)[1],bounds(dil*rc)[1]) if log_radius else (vc,rc)
    table=np.load(FILE,mmap_mode='r')
    v1=-arb(1)/5-CFP
    v3=-arb(5)/8-X2*(arb(1)/5+CFP)-XI2DER
    buckets=[arb(0),arb(0)];counts=[]
    for du,m in enumerate([h,symm(h.inv())]):
        u,charges=enumerate_box(m,wide_v,wide_p)
        ub=am(u);m=symm(ub.transpose()*m*ub)
        for j,(q,wt) in enumerate(charges):
            mat=m if j==0 else wedge(m)
            ma,err=proposal(mat,np.max(np.abs(q),axis=0),0)
            values=norm_values(q,ma)
            lo=np.nextafter(values-err,-np.inf);hi=np.nextafter(values+err,np.inf)
            if log_radius:
                lo=np.nextafter(lo*bounds(dil**(-j-1))[0],-np.inf)
                hi=np.nextafter(hi*bounds(dil**(j+1))[1],np.inf)
            assert lo.min()>0 and int(wt.max())*len(wt)<2**52
            kinds=np.array([1,2,0 if du else 3]) if j==0 else np.array([5 if du else 4])
            v=[arb(a).union(arb(b)) for a,b in value_sum(table,lo,hi,wt,kinds)]
            if j:v3+=v[0]
            else:
                v1+=v[2]
                v3+=(v[1]-v[0]/4) if du else (v[0]-v[1]/4)
            level=np.frexp(lo)[1]-1
            buckets[j]+=sum(int(wt[level==k].sum())*arb(2)**(-3*int(k)) for k in np.unique(level))
            counts.append([len(q),int(wt.sum())])
    vv,pp=split_upper(*buckets,vc,rc)
    v1=(v1+arb(0,vv))/X5
    v3=(v3+arb(0,arb(5)/4*vv+pp))/(X5*X4)
    return [v1,v3,arb(5).zeta()*(v1+PI*v3/15)],counts

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--gram',type=Path)
    ap.add_argument('--vector',type=int,default=13);ap.add_argument('--area',type=float,default=5.5)
    ap.add_argument('--runs',type=int,default=1);ap.add_argument('--out',type=Path,required=True)
    a=ap.parse_args()
    if a.gram:
        gr=json.loads(a.gram.read_text())
        if isinstance(gr,dict):gr=gr['gram']
        c=sp.Matrix([[sp.Rational(str(x)) for x in row] for row in gr])
    else:
        f=generic()
        c=sp.Matrix([[sp.Rational(float(f[i,j]))+sp.Rational(float(f[j,i])) for j in range(5)] for i in range(5)])
    times=[]
    for i in range(a.runs+1):
        t=perf_counter();v,ct=evaluate_ball(input_ball(c),a.vector,a.area);times.append(perf_counter()-t)
    out=dict(gram=[[str(t) for t in r] for r in c.tolist()],vector=a.vector,area=a.area,
             values=list(map(str,v)),counts=ct,cold=times[0],warm=times[1:],median=np.median(times[1:]))
    a.out.write_text(json.dumps(out,indent=2)+'\n')
    print(out['values'],out['median'],ct)
