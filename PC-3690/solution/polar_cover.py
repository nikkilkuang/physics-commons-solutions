"""Construct and replay short-systole bins for an unrestricted lower energy bound."""
import argparse,json
from concurrent.futures import ProcessPoolExecutor,as_completed
from fractions import Fraction as F
from pathlib import Path
from time import perf_counter
import numpy as np
from scipy.optimize import minimize_scalar
from flint import ctx
from flat_support import DATA
from polar_heat import Polar
from polar_proof import Proof


def refine(model,co,step,sub,margin):
    extras={}
    for s in range(4):
        p=1+s//2
        lower=p*np.pi*(model.floors[s] if p==1 else model.areas[s%2])
        stop=4*model.degree+30
        xx=np.r_[np.arange(lower,stop,step),stop]
        def gap(x):
            A,f,i=model.angle_rows(s,np.atleast_1d(x),sub)
            z=np.full(len(np.atleast_1d(x)),np.inf)
            np.minimum.at(z,i,f-A@co)
            return z-margin*.85/(1+np.atleast_1d(x))
        vals=np.concatenate([gap(z) for z in np.array_split(xx,max(1,len(xx)//80))])
        new=[]
        for i in np.flatnonzero((vals[1:-1]<=vals[:-2])&(vals[1:-1]<=vals[2:])&(vals[1:-1]<.1))+1:
            opt=minimize_scalar(lambda t:gap(np.array([t]))[0],bounds=(xx[i-1],xx[i+1]),method='bounded',options=dict(xatol=1.e-8))
            if opt.fun<0:
                new.extend([opt.x,xx[i]])
        extras[s]=new
    return extras


def one(task):
    obj,o,lo,hi,other,goal,out,*options=task;ctx.prec=180;at=perf_counter()
    derivatives=options[0] if options else 2
    path=out/f'{obj}_{o}_{lo:g}_{hi:g}_{other:g}.json'
    if path.exists():return path.name,'exists'
    diff=.002 if obj=='Wilson' else .004
    errors=[]
    if lo<1.27:params=[(7,3,4),(9,4,5),(11,6,7)]
    else:params=[(9,4,5),(11,6,7),(12,6,8),(13,7,8)]
    for n,k,mix in params:
        m=Polar(obj,o,lo,hi,other,n,k,mix);extra={s:[] for s in range(4)}
        for it in range(5):
            sub=5 if k<6 else 7
            margin=.075 if it<3 else .1
            z=m.fit(goal+diff,step=.08 if it<3 else .035,sub=sub,margin=margin,extra=extra,derivatives=derivatives)
            if 'error' in z:
                errors.append([n,k,it,z['error']]);break
            try:
                rec=Proof(z).run(goal)
                path.write_text(json.dumps(dict(spec=z,certificate=rec,goal=goal,seconds=perf_counter()-at),separators=(',',':'))+'\n')
                return path.name,'passed',n,k,rec['lower'],sum(r['radial_cells'] for r in rec['signs']),round(perf_counter()-at,1)
            except ArithmeticError as exc:
                info=exc.args[0];errors.append([n,k,it,str(info)])
                if isinstance(info,tuple) and info[0]=='sign':
                    _,s,l,h,_=info
                    xn=(l+h)/2
                    extra[s].extend(np.linspace(xn-.10,xn+.10,19))
                    available=refine(m,np.asarray(z['coeff']),.035,sub,margin)
                    for s,v in available.items():extra[s].extend(v)
                    continue
                break
    path.with_suffix('.failed').write_text(json.dumps(errors)+'\n')
    return path.name,'unresolved',errors[-1] if errors else None,round(perf_counter()-at,1)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('objective',choices=['Wilson','E3']);p.add_argument('--goal',type=float,required=True)
    p.add_argument('--first',type=int);p.add_argument('--end',type=int,default=91);p.add_argument('--grid',type=int,default=64)
    p.add_argument('--sides',type=int,nargs='+',default=[0,1]);p.add_argument('--jobs',type=int,default=2);p.add_argument('--out',type=Path)
    a=p.parse_args();out=a.out or DATA/f'polar_cover_{a.goal:g}';out.mkdir(exist_ok=True)
    first=a.first if a.first is not None else (75 if a.objective=='Wilson' else 74)*a.grid//64
    tasks=[(a.objective,o,i/a.grid,(i+1)/a.grid,i/a.grid,a.goal,out) for i in range(first,a.end) for o in a.sides]
    with ProcessPoolExecutor(a.jobs) as pool:
        for f in as_completed([pool.submit(one,z) for z in tasks]):print(f.result(),flush=True)
