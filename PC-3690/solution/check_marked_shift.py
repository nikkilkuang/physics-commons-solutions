"""Check transvection distances, Taylor penalties and transported energy tensors."""
from itertools import combinations, product
import json
import subprocess

from flint import arb, arb_mat, ctx
import numpy as np
import sympy as sp

from ambient import chol, symm
from check_marked_forest import DOMAIN
from pivot_chart import OUT


def matrices(stream):
    return [arb_mat(np.fromstring(next(stream), sep=' ').reshape(5,5).tolist()) for _ in range(2)]


def corner_norms(box, u, v):
    axes = list(combinations(range(5), 2))
    low, high = [[arb(float(z)) for z in x] for x in box]
    max_primal = max_dual = arb(0)
    for bits in product((0, 1), repeat=10):
        shear = {(i,j):(high if bit else low)[5+k] for k, ((i,j),bit) in enumerate(zip(axes,bits))}
        a = [arb(x) for x in u]
        b = [arb(x) for x in v]
        for i in range(5):
            a[i] += sum(shear[i,j]*u[j] for j in range(i+1,5))
            b[i] -= sum(shear[j,i]*b[j] for j in range(i))
        q = sum(a[i]**2*high[i] for i in range(5))
        g = sum(b[i]**2/low[i] for i in range(5))
        max_primal = max(max_primal,q.upper());max_dual = max(max_dual,g.upper())
    return max_primal, max_dual


def run():
    ctx.prec=168
    h,b=sp.symbols('h b',real=True)
    w=sp.Matrix([[1,h*b],[0,1]])
    assert w.det()==1 and sp.expand((w.T*w).trace()-2-h**2*b**2)==0
    r=arb(1)/4
    assert arb(39)/32*(-r/arb(2).sqrt()).exp()>1
    assert arb(151)/128*(-r/(2*arb(2).sqrt())).exp()>1
    for m,third,fourth in ((10,133,200),(30,394,531)):
        assert 3*m/r+fourth*r/4 < third
    samples=np.loadtxt(DOMAIN/'pool_12_331.boxes')
    chosen=np.linspace(0,len(samples)-1,18,dtype=int)
    coords=samples[chosen,1:31].reshape(-1,2,15)
    lines=[' '.join(map(str,[i,*a.ravel()])) for i,a in enumerate(coords)]
    exe=OUT.parents[2]/'.build/pivot/marked_shift_witness'
    output=subprocess.check_output([exe,DOMAIN,OUT/'tangent_table.txt'],input='\n'.join(lines)+'\n',text=True)
    stream=iter(output.splitlines());eye=arb_mat(np.eye(5,dtype=int).tolist());rec=[]
    calls=0;cache={}
    for i,box in enumerate(coords):
        for rev,o in product(range(2),repeat=2):
            ii,j,k,ok=map(int,next(stream).split());assert (ii,j,k)==(i,rev,o)
            calls+=1
            if not ok:continue
            u,v=[list(map(int,next(stream).split())) for _ in range(2)]
            assert sum(x*y for x,y in zip(u,v))==0
            step,scale,cost,base,threshold=[arb(float(z)) for z in next(stream).split()]
            key=(i,tuple(u),tuple(v))
            if key not in cache:cache[key]=corner_norms(box,u,v)
            a,b=cache[key]
            assert scale>=(2*a*b).sqrt() and scale*abs(step)<=r
            # The trace of the relative metric on the moving two-space is 2+t^2.
            distance=2*arb(2).sqrt()*(abs(step)*(a*b).sqrt()/2).asinh()
            m,cubic,quartic=(10,133,200) if o else (30,394,531)
            penalty=m*distance**2/2+cubic*distance**3/6+quartic*distance**4/24
            assert cost>=penalty and threshold<=base-cost
            w=eye+step*arb_mat([[x] for x in u])*arb_mat([v]);dual=w.inv().transpose()
            assert w.det().contains(1)
            before=matrices(stream);after=matrices(stream);piv=[]
            for T,B,U in zip(before,after,(w,dual)):
                c=chol(symm(B-U*T*U.transpose()))
                piv.extend(float((c[q,q]**2).lower()) for q in range(5))
            rec.append(dict(box=i,orientation=rev,objective=o,radius_upper=float(distance.upper()),
                            min_pivot=min(piv),threshold_slack=float((base-cost-threshold).lower())))
    assert next(stream,None) is None and len(rec)>=40
    result=dict(queries=calls,exported=len(rec),distinct_corner_checks=1024*len(cache),
                least_pivot=min(z['min_pivot'] for z in rec),records=rec)
    (DOMAIN/'shift_audit.json').write_text(json.dumps(result,indent=2)+'\n')
    print(calls,len(rec),len(cache)*1024,result['least_pivot'],flush=True)


if __name__=='__main__':
    run()
