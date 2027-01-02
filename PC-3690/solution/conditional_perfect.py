"""Certify common-mean shell inequalities in the three rank-five perfect charts."""
import argparse
import json
from fractions import Fraction
from itertools import product
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor, as_completed

import numpy as np
from flint import arb,ctx

from ambient import bounds
from flat_support import DATA
from optimize_perfect import marks
from perfect_envelope import eigen_range,representative_data
from verify_spectral import Functional,PI,A


def floors(q):
    return q+[max(arb(513)/512,arb(3).sqrt()*t/2) for t in q]


def verified_functional(path,raw,starts):
    # Multipliers are proposals. Scaling toward the unsigned-kernel baseline
    # sometimes removes small negative lobes between the LP collocation points.
    folder=DATA/'perfect_conditional'
    from repair_spectral import repair
    funpath=folder/(path.stem+'_coeff.json')
    fixed=repair(raw['objective'],raw['degree'],np.array(raw['coefficients'],float),starts,funpath)
    if fixed is not None:
        fun,signs,loss=fixed
        return fun,signs,{'l1_change':loss},funpath
    basefile=DATA/('lower_Wilson_19.json' if raw['objective']=='Wilson' else 'lower_E3_compact_19.json')
    base=Functional(basefile)
    n=raw['degree']+1
    d=len(base.coeff)//2
    degree=max(n,d)
    def extend(x,k):
        return list(x[:k])+[0]*(degree-k)+list(x[k:])+[0]*(degree-k)
    c=extend([Fraction(str(t)) for t in raw['coefficients']],n)
    prior=extend(base.coeff,d)
    for sh in (1,.999,.995,.98,.95,.9,.75,.5,0):
        funpath=folder/(path.stem+'_coeff.json')
        spec=dict(objective=raw['objective'],degree=degree-1,
                  coefficients=[str(b+Fraction(str(sh))*(a-b)) for a,b in zip(c,prior)])
        funpath.write_text(json.dumps(spec,separators=(',',':'))+'\n')
        fun=Functional(funpath)
        try: rec=fun.verify(starts)
        except ArithmeticError: continue
        return fun,rec,sh,funpath
    raise ValueError(f'unable to certify residual signs at {path}')


def physical_table(fun,s,amin,den,stop):
    rank=1+int(s>=2)
    first=int(np.floor(bounds(amin*den)[0]))
    n=den*stop-first
    d=np.arange(first,first+n+1,dtype=np.int64)
    grid=d/den
    # The scalar residual itself is nonnegative on the actual domain. Its
    # interval lower bound may be replaced by zero, even on the first cell.
    c=PI*rank
    L=np.array([max(0.,bounds(c*arb(t))[0]) for t in grid])
    U=np.array([bounds(c*arb(t))[1] for t in grid])
    total=np.zeros(n)
    for j in (1,2,3,4):
        k=j if rank==2 else j*j
        wt=sum(t for t in range(1,j+1) if j%t==0) if rank==2 else 1
        for i in range(n):
            l=bounds(arb(L[i])*k)[0];h=bounds(arb(U[i+1])*k)[1]
            z=fun.residual_lower(s,l,h)
            if z is not None and z>0:
                z=z*(-arb(h)).exp()*wt
                if rank==2:z/=arb(grid[i+1])*k
                total[i]=np.nextafter(total[i]+max(0.,bounds(z)[0]),-np.inf)
    return first,grid,total


def sign_floor(t):
    return np.nextafter(t,-np.inf)


def shell_line(grid,table,l,h,hi,b,rank,N,B):
    # Coefficient of x^rank in a supporting line. Work with normalized
    # physical mean mu/hi across all primitive shells in one slot.
    slope=B/(b*hi)
    L=bounds(l)[0];U=bounds(h)[1]
    begin=max(0,int(np.searchsorted(grid,L,side='right'))-1)
    end=min(len(table)-1,int(np.searchsorted(grid,U,side='right'))-1)
    intercept=arb(0)
    u=bounds(slope)[1]
    if begin<=end:
        lo=grid[begin:end+1]**rank
        upp=grid[begin+1:end+2]**rank
        # Grid values and their squares are exact dyadic doubles.
        subtract=np.nextafter(np.maximum(u*lo,u*upp),np.inf)
        intercept=arb(float(np.min(sign_floor(sign_floor(table[begin:end+1]*N)-subtract))))
    else:
        assert U>=grid[-1]
        intercept=min(-slope*arb(max(L,grid[-1]))**rank,-slope*h**rank).lower()
    if U>=grid[-1]:
        intercept=min(intercept,(-slope*arb(grid[-1])**rank).lower(),(-slope*h**rank).lower())
    return intercept+B


def run(path,den,stop):
    ctx.prec=160;path=Path(path);raw=json.loads(path.read_text())
    q=[arb(v) for v in raw['systoles']];floor=floors(q)
    starts=[bounds(PI*(1+int(s>=2))*r)[0] for s,r in enumerate(floor)]
    fun,signs,scale,coeff=verified_functional(path,raw,starts)
    rows=representative_data();lines={}
    for i,item in enumerate(raw['origins']):
        s,b=item[:2]
        lines[(s,b)]=raw['line_proposals'][2*i+1]
    parts=[];total=fun.lower
    for s in range(4):
        p=1+int(s>=2);o=s%2;flip=raw['reflected'][o]=='1'
        chart=raw['charts'][1-o if flip else o];row=rows[chart]
        other=q[o if flip else 1-o]
        d=A(Fraction(row['det']));rank=5-p if flip else p
        mult=1/d if flip else arb(1);hi=mult/other**rank;lo=mult*d**(arb(rank)/5)
        span=eigen_range(row['det'],raw['systoles'][o if flip else 1-o],rank)
        if span is None:raise ValueError('impossible chart bin')
        first,grid,vals=physical_table(fun,s,floor[s],den,stop)
        intercept=arb(0);slope=arb(0);entries=[]
        for ref,N in marks(row['perfect_shells' if flip else 'inverse_shells'][p-1],p).items():
            b=A(ref)
            L=max(floor[s],(b*mult*arb(span[0])).root(p).lower())
            H=(b*mult*arb(span[1])).root(p).upper()
            if H<L or b*hi<floor[s]**p:raise ValueError('impossible shell bin')
            if (s,float(ref)) not in lines:continue
            B=arb(lines[s,float(ref)])
            I=shell_line(grid,vals,L,H,hi,b,p,N,B)
            intercept+=I;slope+=B
            entries.append([str(ref),N,bounds(I)[0],float(B)])
        phi=min((intercept+slope*(lo/hi-1)).lower(),intercept.lower())
        # An individual primitive shell can carry a negative line minorant.
        # Only the sum over all shells in this slot is clamped to zero.
        v=max(arb(0),phi);total+=v
        parts.append(dict(chart=chart,mirror=flip,primitive_shells=entries,
                          lower=bounds(v)[0],common_mean=[bounds(lo)[0],bounds(hi)[1]]))
    out=dict(source=path.name,objective=raw['objective'],systoles=raw['systoles'],
             charts=raw['charts'],reflected=raw['reflected'],coefficients=coeff.name,
             scale=scale,starts=starts,signs=signs,grid=den,stop=stop,slots=parts,
             base=bounds(fun.lower)[0],lower=bounds(total)[0])
    decoded=DATA/'perfect_conditional'/(path.stem+'.json')
    decoded.write_text(json.dumps(out,separators=(',',':'))+'\n')
    return path.stem,scale,out['base'],out['lower'],len(lines)


if __name__=='__main__':
    arg=argparse.ArgumentParser()
    arg.add_argument('files',nargs='*',type=Path);arg.add_argument('--grid',default=1024,type=int)
    arg.add_argument('--stop',default=8,type=int);arg.add_argument('--jobs',default=1,type=int)
    args=arg.parse_args();assert args.grid>=32 and args.grid&(args.grid-1)==0 and args.stop*args.grid<2**22
    (DATA/'perfect_conditional').mkdir(exist_ok=True)
    files=args.files or sorted((DATA/'perfect_proposals').glob('*.json'))
    with ProcessPoolExecutor(args.jobs) as pool:
        for x in as_completed([pool.submit(run,p,args.grid,args.stop) for p in files]):print(x.result(),flush=True)
