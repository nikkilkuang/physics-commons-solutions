"""Heat functional averaged over an integral shortest basis using its ten ternary sections."""
import argparse
from itertools import combinations_with_replacement, product
from math import comb
from time import perf_counter
import json

import numpy as np
from flint import ctx
from scipy.optimize import brentq

from flat_support import DATA
from polar_heat import Polar

FLOOR = 39/32
TOP = 11313/8000
AREA = 151/128


def squared_correlations(q):
    """Extrema of half the squared spectral deviation at fixed trace and determinant."""
    candidates=[]
    for k in range(1,5):
        x=brentq(lambda t:(1-t)**k*(1+k*t/(5-k))**(5-k)-q**-5,0.,1.)
        candidates.append(5*k*x*x/(2*(5-k)))
    return min(candidates),max(candidates)


def spectral_column(m):
    # Keep the stationary and three nonnegative Hessian columns last.
    m.labels=m.labels[:-4]+['squared_correlations']+m.labels[-4:]
    m.rhs_float=np.insert(m.rhs_float,-4,0.)
    for j,(P,ks,K) in enumerate(m.tables):
        m.tables[j]=(np.insert(P,-4,0.,axis=2),ks,np.insert(K,-4,0.,axis=2))


def charges(radius):
    rows = [v for v in product(range(-radius,radius+1),repeat=3)
            if any(v) and next(k for k in v if k)>0]
    z = np.array(rows, dtype=int)
    # First three multiples of every marked shortest vector must be present.
    assert radius >= 3
    max_v = np.max(abs(z), axis=1)
    vectors = z[(max_v<=2) | (np.count_nonzero(z,axis=1)==1)]
    covectors = z[max_v<=2]
    return vectors,covectors


def weight(rows,plane):
    supp = (rows!=0)
    if plane:
        # The three covector coordinates multiply the complementary bivectors.
        supp = supp[:,[1,2,0]] | supp[:,[2,0,1]]
    support_size = supp.sum(1)[:,None] + (~supp)
    return np.array([[2/comb(5-k,3-k) for k in r] for r in support_size])


def divisor(n):
    return sum(j for j in range(1,n+1) if n%j==0)


def triple_shapes(q, subdivisions):
    cap=min(.5,np.sqrt(1-(AREA/q)**2))
    x=np.linspace(0,cap,subdivisions+1)
    corners=[]
    for a,b,c in combinations_with_replacement(x,3):
        for sign in ((1,-1) if c*b*a else (1,)):
            s=np.array([[1,a,b],[a,1,sign*c],[b,sign*c,1]])
            det=np.linalg.det(s)
            if det*q**3<AREA**2-1.e-10:continue
            corners.append(s)
    return np.array(corners)


def test_rows(m,q,subdiv,radius,spectral):
    vs,ws=charges(radius)
    vw,ww=weight(vs,False),weight(ws,True)
    grow = np.gcd.reduce(abs(ws),axis=1)
    ww*=np.array([divisor(int(k)) for k in grow])[:,None]
    out=[];records=[];sides=m.o
    for C in triple_shapes(q,subdiv):
        det=np.linalg.det(C)
        lens=np.einsum('ki,ij,kj->k',vs,C,vs)
        if lens.min()<1-1.e-10:continue
        inv=np.linalg.inv(C)
        cov=np.einsum('ki,ij,kj->k',ws,inv,ws)
        areas=q*np.sqrt(det*cov)
        if areas.min()<AREA-1.e-10:continue
        rhs=m.rhs_float.copy();val=float(m.base.mid())
        for slot,t,proj,mass in [
            (sides,q*lens,(vs@C)**2/lens[:,None],vw),
            (2+sides,areas,1-ws**2/cov[:,None],ww),
            (3-sides,q**1.5*np.sqrt(det)*np.arange(1,4),np.zeros((3,3)),
             np.tile(2*np.array([[1],[3],[4]]),(1,3)))]:
            p=1+slot//2
            take=t<(21 if p==1 else 11)
            if p==1:
                # At all three marked directions retain the first three parallel multiples.
                take|=np.count_nonzero(vs,axis=1)==1
            t,proj,mass=t[take],proj[take],mass[take]
            x=p*np.pi*t;A,f=m.radial(slot,x)
            assert np.min(proj)>-1.e-12 and np.max(proj)<1.+1.e-12
            phase=np.exp(-x)/t**(p-1)
            known=np.stack([np.sum(mass*proj**k,axis=1) for k in range(m.S+1)],axis=1)
            rhs-=np.einsum('k,km,kmj->j',phase,known,A)
            val+=np.dot(phase*known[:,0],f)
        point=[float(C[0,1]),float(C[0,2]),float(C[1,2]),float(q)]
        if spectral:
            statistic=(10/3)*sum(x*x for x in point[:3])
            for y in squared_correlations(q):
                rhs=rhs.copy();rhs[-5]=y-statistic
                out.append((rhs,val));records.append(point+[y])
        else:
            out.append((rhs,val));records.append(point)
    return out,records


def run(a):
    at=perf_counter();m=Polar(a.obj,a.side,a.q,a.q+a.width,a.other,a.degree,a.order,a.mix)
    m.areas=np.maximum(m.areas,AREA)
    if a.spectral:spectral_column(m)
    cons=[];locations=[]
    for q in np.unique(np.linspace(a.q,a.q+a.width,3)):
        v,c=test_rows(m,q,a.subdiv,3,a.spectral)
        cons.extend(v);locations.extend(c)
    ans=m.fit(a.target,step=a.step,sub=a.angular,margin=a.margin,limit=a.limit,conditions=cons)
    if 'coeff' in ans:
        scores=[r@ans['coeff']+v for r,v in cons]
        ans['worst_shape']=locations[int(np.argmin(scores))]
    ans.update(arguments=vars(a),triples=len(cons),seconds=perf_counter()-at)
    folder=DATA/'frame_triangle_heat';folder.mkdir(exist_ok=True)
    name=f'{a.obj}_{a.side}_{a.q:g}_{a.width:g}_{a.other:g}_{a.degree}_{a.subdiv}_{int(a.spectral)}'
    (folder/(name+'.json')).write_text(json.dumps(ans)+'\n')
    print({k:v for k,v in ans.items() if k!='coeff'},flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('obj',choices=('Wilson','E3'));p.add_argument('side',type=int,choices=(0,1))
    p.add_argument('q',type=float);p.add_argument('--width',type=float,default=0.0)
    p.add_argument('--other',type=float,default=FLOOR);p.add_argument('--degree',type=int,default=9)
    p.add_argument('--order',type=int,default=4);p.add_argument('--mix',type=int,default=5)
    p.add_argument('--step',type=float,default=.45);p.add_argument('--angular',type=int,default=3)
    p.add_argument('--subdiv',type=int,default=7);p.add_argument('--limit',type=float,default=1000)
    p.add_argument('--margin',type=float,default=.003);p.add_argument('--target',type=float)
    p.add_argument('--spectral',action='store_true')
    ctx.prec=145;run(p.parse_args())
