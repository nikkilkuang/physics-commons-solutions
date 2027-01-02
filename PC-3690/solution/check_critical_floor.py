"""Join the four-gap certificate and an endpoint/chord replay of the stationary heat tests."""
import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as Q
from functools import lru_cache
import gzip
import json
from pathlib import Path

from flint import arb, arb_poly, ctx

from ambient import bounds
from certify import PI
from check_axis_functional import Radial
from check_polar_survey import gamma_value
from check_section_functional import Section
from flat_support import DATA

HEAT = DATA / 'critical_systoles'
DIAGONAL = DATA / 'diagonal_cusp_03125'


def diagonal_join():
    replays = [json.loads((DIAGONAL / f'check_{name}_0.json').read_text()) for name in ('direct', 'alternate')]
    a, b = replays
    assert a['alternate'] is False and b['alternate'] is True
    assert a['sample'] == b['sample'] == 0 and a['counts'] == b['counts']
    frequency = DATA / 'frequency_cover' / '0.09375'
    base = json.loads((frequency / 'replay.json').read_text())
    records = Counter()
    coarse = set()
    for f in frequency.glob('*.json.gz'):
        with gzip.open(f, 'rt') as h:
            z = json.load(h)
        assert not z['unresolved'] and z['prefix'] not in coarse
        coarse.add(z['prefix'])
        for path, k, *args in z['complete']:
            if k != -1:
                continue
            with gzip.open(DIAGONAL / f"{z['prefix']}_{path}.json.gz", 'rt') as h:
                row = json.load(h)
            assert row['threshold'] == 5/16 and row['roots'] == [z['prefix'] + path]
            for _, name, mask, *_ in row['records']:
                records[name + '_' + str(mask)] += 1
    assert len(coarse) == 64 and all(len(p) == 6 and set(p) <= {'0','1'} for p in coarse)
    assert dict(records) == a['counts']
    assert sum(records.values()) == a['records'] == b['records']
    assert min(a['minima'].values()) > 0 and min(b['minima'].values()) > 0
    return dict(parents=a['interior_parents'], primary_records=a['records'],
                exits={key:sum(n for t,n in records.items() if t.startswith(key+'_')) for key in ('diagonal','frequency','inside')},
                direct_min=min(a['minima'].values()), alternate_min=min(b['minima'].values()))


def selection():
    records = json.loads((HEAT / 'replay.json').read_text())
    out = []
    for obj in ('E3', 'Wilson'):
        for side in (0, 1):
            for i in range(10, 28):
                l, h = Q(i,32), Q(i+1,32)
                covers = [r for r in records if r['objective'] == obj and r['orientation'] == side
                          and Q(r['lo']) <= l <= h <= Q(r['hi']) and Q(r['other']) <= l]
                assert covers, (obj, side, l, h)
                r = covers[0]
                out.append((r['file'], float(l), float(h), obj, side))
    return out


def chord(f, l, h):
    x, y = arb(l), arb(h)
    e0, e1 = f.p(x), f.p(y)
    second = f.p.derivative().derivative()(arb_poly([(x+y)/2, (y-x)/2]))
    M = sum(map(abs, second), arb(0))
    for j, c in f.k.items():
        gl, gh = gamma_value(j,l), gamma_value(j,h)
        e0 += c*gl
        e1 += c*gh
        M += abs(c)*(gamma_value(j+2,l) - 2*gamma_value(j+1,l) + gl)
    return min(e0.lower(),e1.lower()) - M*(y-x)**2/8


def angles(s,l,h,q,r,N):
    p=1+(s>=3)
    v,w = arb(l)/(p*PI),arb(h)/(p*PI)
    aa,ab = arb(3).sqrt()*q.lower()/2,arb(3).sqrt()*r/2
    if s == 0 and w < (N+1)**2*q.lower():
        return 0., min(1.,max(0.,bounds(min(w/(4*q.lower()),1-aa**2/(q.upper()*w)))[1]))
    if s == 1:return 0.,0.
    if s == 2:
        k = (w*q.upper()).sqrt().upper().floor().unique_fmpz()
        return max(0., bounds(1/(q.upper()*w))[0]), min(1.,bounds(arb(k)**2/(q.lower()*v))[1])
    if s == 3 and w < 2*aa:
        return 0., min(1.,max(0.,bounds(1-ab**2/(q.upper()*w*w))[1]))
    if s == 4:return 1.,1.
    if s == 5 and q.upper()*w*w < r:return 0.,0.
    return 0.,1.


def plane_upper(P,q,l,h):
    # Split the closed interval of z and evaluate e^-z P(z) with interval arithmetic.
    if len(P) == 0:return arb(0)
    x=arb(l).union(arb(h));z=x*x/(4*PI*q)
    vals=[];a=z.lower();length=z.upper()-a
    derivative=P.derivative()
    curvature=derivative.derivative()-2*derivative+P
    for j in range(8):
        left=a+length*j/8;right=a+length*(j+1)/8
        t=left.union(right)
        end=max((P(w)*(-w).exp()).upper() for w in (left,right))
        vals.append((end+(right-left)**2*abs(curvature(t))*(-left).exp()/8).upper())
    return (x*x.exp()*max(vals)/(2*PI)).upper()


def audit(args):
    file, l, h, obj, o = args
    ctx.prec = 176
    src=json.loads((HEAT/file).read_text());z=src['spec']
    assert z['exclude'] and z['objective']==obj and z['orientation']==o
    assert not any(Q(str(c)) for c in z['coefficients'][-3:]) and z['fiber_degree']==-1
    assert Q(src['other'])<=Q(l) and Q(src['lo'])<=Q(l)<Q(h)<=Q(src['hi'])
    # Use smaller q intervals for the projected Gaussian in the single witness using it.
    slices=8 if z['section_degree']>=0 else 1
    counts=0;least=1.e80;marked=1.e80
    for n in range(slices):
        lo=l+(h-l)*n/slices;hi=l+(h-l)*(n+1)/slices
        pr=Section(z,lo,hi,l);q=arb(lo).union(arb(hi));r=arb(l)
        def residual(s,m,qt):
            assert not len(pr.co[s][2].p) and not pr.co[s][2].k
            res=pr.co[s][0].plus(pr.co[s][1].scale(arb(m)))
            if s==1 and len(pr.pd):res=res.plus(Radial(list(pr.pd*qt)))
            return res
        aa=arb(3).sqrt()*lo/2;ab=arb(3).sqrt()*r/2
        starts=[PI*lo, PI*r, PI*max(r,1/arb(hi)),
                2*PI*max(aa,min(2*aa,ab/arb(hi).sqrt())),2*PI*aa,2*PI*ab]
        for s in range(6):
            qt=[q.sqrt().lower(),q.sqrt().upper()] if s==1 and len(pr.pd) else [arb(0)]
            def worst_tail(T):
                extra=arb(0)
                if s==4 and len(pr.pp):
                    low=arb(T)**2/(4*PI*hi);up=arb(T)**2/(4*PI*lo)
                    assert 2*low>T+1+2*pr.pp.degree()
                    extra=T*(T-low).exp()*sum((abs(c)*up**j for j,c in enumerate(pr.pp)),arb(0))/(2*PI)
                for m in ([0] if s==1 else [1] if s==4 else [0,1]):
                    for v in qt:
                        f=residual(s,m,v);shift=f.p(arb_poly([T,1]))
                        if any(not c>=0 for c in list(shift)[1:]):return False
                        a=shift[0]-extra
                        for j,c in f.k.items():a+=min(arb(0),c.lower())*gamma_value(j,T)
                        if not a>0:return False
                return True
            T=next(t for t in (53,71,97,149,239,467,853,1297) if worst_tail(t))
            start=bounds(starts[s])[0];steps=int((T-start)/.63)+1
            xx=[start+(T-start)*j/steps for j in range(steps)]+[float(T)]
            todo=[(a,b,0) for a,b in zip(xx,xx[1:])]
            while todo:
                a,b,depth=todo.pop();m0,m1=angles(s,a,b,q,r,pr.kn)
                if m0>m1:continue
                extra=plane_upper(pr.pp,q,a,b) if s==4 else arb(0)
                m=min((chord(residual(s,t,v),a,b)-extra).lower() for t in {m0,m1} for v in qt)
                if m>0:counts+=1;least=min(least,bounds(m)[0]);continue
                if depth>=34:raise ArithmeticError((file,s,lo,hi,a,b,m0,m1,str(m)))
                mid=(a+b)/2;todo.extend([(a,mid,depth+1),(mid,b,depth+1)])
        f=residual(0,1,arb(0));todo=[(lo,hi,0)]
        while todo:
            a,b,dep=todo.pop();v=arb(a).union(arb(b));lower=pr.base0+pr.basesq*v.sqrt()
            for k in range(1,pr.kn+1):
                x=PI*k*k*v;x0,x1=bounds(x)
                lower+=(-x).exp()*chord(f,x0,x1)
            if lower>0:marked=min(marked,bounds(lower)[0]);continue
            if dep>=34:raise ArithmeticError(('mark',args,a,b))
            m=(a+b)/2;todo.extend([(a,m,dep+1),(m,b,dep+1)])
    return dict(file=file,lo=l,hi=h,objective=obj,orientation=o,radial=counts,margin=least,marked=marked)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--jobs',type=int,default=2);p.add_argument('--limit',type=int,default=0)
    a=p.parse_args();data=diagonal_join();choices=selection()
    if a.limit:choices=choices[:a.limit]
    with ProcessPoolExecutor(a.jobs) as pool:rows=list(pool.map(audit,choices))
    data.update(selection=rows,scalar_leaves=sum(v['radial'] for v in rows),least_marked=min(v['marked'] for v in rows),least_residual=min(v['margin'] for v in rows))
    if not a.limit:(HEAT/'stationary_join.json').write_text(json.dumps(data,indent=1)+'\n')
    print({k:v for k,v in data.items() if k!='selection'},len(rows))
