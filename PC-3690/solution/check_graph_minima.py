"""Second verification of the A5 cone comparison using only six singleton charges."""
import argparse,json
from concurrent.futures import ProcessPoolExecutor,as_completed
from fractions import Fraction as Q
from pathlib import Path
from time import perf_counter
from functools import lru_cache
from math import comb
from flint import arb,arb_poly,ctx
from check_polar_survey import finite_sign,infinite,mark,gamma_value
from polar_proof import Proof
from verify_spectral import A,PI
from ambient import bounds
from flat_support import DATA


def scalar(rad,l,h):
    # Centered polynomial range plus endpoint gamma ratios, using their monotonicity.
    mid=(arb(l)+arb(h))/2;half=(arb(h)-arb(l))/2;p=rad.p(arb_poly([mid,half]))
    error=sum((abs(v) for v in list(p)[1:]),arb(0))
    v=p[0]+arb(0,error.upper())
    for key,c in rad.k.items():v+=c*gamma_value(key,l).union(gamma_value(key,h))
    return v


def singleton(proof,paired,rl,rh,inter,slope,cache):
    q0=proof.opp;top=10/A(rl)-5*q0
    part=[(bounds(q0)[0],bounds(top)[1],0)]
    group=proof.residual[1-proof.o]
    nodes=0
    while part:
        l,h,d=part.pop();nodes+=1
        z=arb(l).union(arb(h));need=inter+slope*z
        if need.upper()<=0:continue
        v=arb(0);ang=(1/(z*A(rl).union(A(rh))) if paired else arb(0))
        for j in (1,2,3):
            key=(l,h,j,paired)
            if key not in cache:
                xl,xh=bounds(PI*j*j*z)
                cache[key]=[scalar(rad,xl,xh) for rad in (group if paired else group[:1])]
            g=arb(0)
            for c in reversed(cache[key]):g=c+ang*g
            v+=max(arb(0),((-(PI*j*j*z)).exp()*g).lower())
            if v>need.upper():break
        if v>need.upper():continue
        if d>=34:raise ArithmeticError(('cut',paired,l,h,str(v),str(need)))
        m=(l+h)/2;part.extend([(l,m,d+1),(m,h,d+1)])
    return nodes


def audit(task):
    f,out=task;ctx.prec=190;t=perf_counter();tab=json.loads(f.read_text());z=tab['spec']
    m=Proof(z);q=Q(str(z['other']));assert q==Q(39,32)
    ss=tuple(map(Q,tab['slopes']));rows=[];sigs=[]
    for s in range(4):
        for T in (71,89,103,147,205,301,513,1025):
            if infinite(m,s,T):break
        else:raise ArithmeticError(('tail',f.name,s))
        sigs.append(dict(T=T,**finite_sign(m,s,T)))
    goal=Q('68.831070127') if m.obj=='E3' else Q('26.231529092')
    at=Q(str(z['lo']))
    for row in tab['parts']:
        l,h=Q(row['l']),Q(row['h']);assert l==at and h>l;at=h
        # An extra outward lowering permits a wholly different interval proof.
        aa=[Q(x)-Q(1,64000) for x in row['ints']]
        known=sum(n*(a+b*q) for n,a,b in zip((2,4),aa,ss))+min(Q(0),*ss)*(10/l-6*q)
        low,nmarks=mark(m,bounds(A(l))[0],bounds(A(h))[1],A(goal-known))
        u={};nodes=[singleton(m,flag,l,h,A(b),A(d),u) for flag,b,d in zip([True,False],aa,ss)]
        rows.append(dict(lo=str(l),hi=str(h),lower=bounds(arb(low)+A(known))[0],mark_cells=nmarks,cut_cells=nodes))
    assert at==Q(str(z['hi']))
    outrow=dict(obj=m.obj,orientation=m.o,lo=z['lo'],hi=z['hi'],signs=sigs,parts=rows,
                lower=min(t['lower'] for t in rows),seconds=perf_counter()-t)
    assert Q(str(outrow['lower']))>goal
    (out/f.name).write_text(json.dumps(outrow,separators=(',',':'))+'\n')
    return f.name,outrow['lower'],outrow['seconds']


def census(path):
    rows={};records=[]
    for f in path.glob('*.json'):
        if f.name=='census.json':continue
        z=json.loads(f.read_text());k=z['obj'],z['orientation']
        rows.setdefault(k,[]).append((Q(str(z['lo'])),Q(str(z['hi'])),z['lower']))
    for obj in ('E3','Wilson'):
        for side in (0,1):
            at=Q(39,32);rr=sorted(rows[obj,side])
            for l,h,v in rr:
                assert l==at and h>l;at=h
            assert at==Q(21,16)
            records.append(dict(obj=obj,side=side,records=len(rr),lower=min(t[2] for t in rr)))
    (path/'census.json').write_text(json.dumps(records,indent=2)+'\n');print(records,flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--jobs',type=int,default=3)
    p.add_argument('--source',type=Path,default=DATA/'graph_six_certificates')
    p.add_argument('--target',type=Path,default=DATA/'graph_six_review');p.add_argument('--replay',action='store_true')
    a=p.parse_args();a.target.mkdir(exist_ok=True)
    if not a.replay:
        tasks=[(f,a.target) for f in a.source.glob('*.json') if f.name!='census.json' and not (a.target/f.name).exists()]
        with ProcessPoolExecutor(a.jobs) as pool:
            for t in as_completed([pool.submit(audit,t) for t in tasks]):
                try:print(t.result(),flush=True)
                except (ArithmeticError,AssertionError) as e:print('open',str(e),flush=True)
    census(a.target)
