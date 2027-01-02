"""Separate arithmetic census for the stationary sublevel about either D center."""
from fractions import Fraction as Q
from itertools import combinations, product
import json
from math import prod

import mpmath as mp
import numpy as np
import sympy as sp
from flint import arb, ctx
from scipy.optimize import brentq

from ambient import bounds
from check_equal_frame import check_scalar
from check_matrix_physical import spectrum_test
from flat_support import DATA
from matrix_verify import TARGET
from verify_spectral import A


BANDS=[('.039','.14'),('.14','.28'),('.28','.44'),('.44','.56'),('.56','.65'),
       ('.65','.70'),('.70','.74'),('.74','.76')]


def check_rates(lo,hi):
    from conditional_rates import conditioned,rectangles
    supports=conditioned(float(lo),float(hi))
    hulltests=0
    for p in (1,2):
        # Every line used by either outer envelope is checked against all
        # corners by exact integer arithmetic, using independently aligned scales.
        boxes=rectangles(p,float(lo),float(hi))
        pts=[(x,y) for l,h,a,b in boxes for x in (l,h) for y in (a,b)]
        denominator=2**32
        def integer(v,d):
            q=v*d
            assert q.denominator==1
            return int(q)
        xx=np.array([integer(x,denominator) for x,y in pts],np.int64)
        yy=np.array([integer(y,denominator) for x,y in pts],np.int64)
        for sg,lines in zip([1,-1],supports[2*(p-1)].lines):
            for m,b in lines:
                v=integer(m,1024)
                c=integer(b,1024*denominator)
                assert 1024*max(map(abs,map(int,yy)))+abs(v)*max(map(abs,map(int,xx)))+abs(c)<2**61
                assert (sg*(1024*yy-v*xx-c)).min()>=0
                hulltests+=len(xx)
    # Independently generate extremal signed traces at fixed marked sum,
    # marked pair difference and total shape. Their remaining eigenlogs
    # have at most two values by the elementary multiplier equation.
    extra=0
    for s in np.linspace(float(lo),float(hi),3):
        for p in (1,2):
            n=5-p;sp0=supports[2*(p-1)]
            def base(x):return 2*(p*np.cosh(x/p)+n*np.cosh(x/n)-5)
            xmax=brentq(lambda x:base(x)-s,0,2)
            for x in np.linspace(-xmax,xmax,53):
                mu=-x/n
                for frac in (np.linspace(0,1,9) if p==2 else [0.]):
                    slack=max(0.,s-base(x))
                    delta=np.arccosh(1+frac*slack/(4*np.cosh(x/p))) if p==2 else 0.
                    for k in range(1,n):
                        f=lambda t:2*(k*np.cosh(mu-(n-k)*t)+(n-k)*np.cosh(mu+k*t)-n*np.cosh(mu))
                        target=slack*(1-frac)
                        t=brentq(lambda t:f(t)-target,0,2.) if target>1.e-12 else 0.
                        selected=([x] if p==1 else [.5*x-delta,.5*x+delta])
                        v=np.array(selected+[mu-(n-k)*t]*k+[mu+k*t]*(n-k))
                        assert abs(v.sum())<5.e-13 and abs(2*np.sum(np.cosh(v)-1)-s)<2.e-10
                        lam=np.exp(v);y=np.prod(lam[:p])
                        speed=lam-1/lam;dy=y*(speed[:p].sum()-p*speed.mean())
                        l,h=sp0.bounds(np.array([y]));assert float(l[0])-2.e-11<=dy<=float(h[0])+2.e-11
                        extra+=1
    return hulltests,extra


def check_sizes(z,upper):
    from matrix_relax import ChartMoments
    from moment_sizes import bounds_for
    if not hasattr(check_sizes,'model'):check_sizes.model=ChartMoments('D5')
    model=check_sizes.model
    r=bounds_for(model,float(upper));S=A(upper)
    T=(4*S/5).sqrt().exp()
    cap=[T-1,(T-1/T)/2]
    ss=[(T*S/5).sqrt(),(T*S/20).sqrt()]
    for key,b in zip(model.keys,r):
        if len(key)<2:
            assert b==(Q(1) if not key else upper/5);continue
        kinds=[int(model.coord[k%15][0]!=model.coord[k%15][1]) for k in key]
        a=[prod([cap[j] for j in kinds],start=arb(1))]
        for i,j in combinations(range(len(kinds)),2):
            a.append(ss[kinds[i]]*ss[kinds[j]]*prod([cap[h] for k,h in enumerate(kinds) if k not in (i,j)],start=arb(1)))
        assert any(A(b)>v or A(b).overlaps(v) for v in a)
    return len(r)


def geometry():
    from check_center_matrix import audit_geometry
    from center_matrix import center_gates
    from geodesic_tensors import action
    from matrix_relax import matrix_of_forms
    from types import SimpleNamespace
    T=sp.symbols('t',positive=True);x=sp.symbols('x',real=True)
    for p in (1,2):
        n=5-p
        assert sp.simplify(sp.diff(sp.sinh(x),x,2)/sp.diff(sp.cosh(x),x,2)-sp.tanh(x))==0
        if p==2:
            d=sp.symbols('d',real=True)
            assert sp.simplify(sp.expand_trig(sp.sinh(x+d)+sp.sinh(x-d)-2*sp.sinh(x)*sp.cosh(d)))==0
    m=SimpleNamespace(chart='D5',X=matrix_of_forms(5,0),Y=matrix_of_forms(5,1),coord=action(5)[0])
    assert center_gates(m,'just_d')==center_gates(m,'nearest')[:2]
    assert Q(39,1000)<Q(51,256)**2 and Q('1.0039')<Q(513,512)**2 and Q('1.00195')<Q(513,512)
    return audit_geometry()


def audit(count):
    ctx.prec=180;mp.mp.dps=55
    folder=DATA/'center_matrix';cert=folder/'certified'
    geo=geometry();out=[];corners=extremes=0
    for lo,hi in BANDS[:count]:
        hull,tests=check_rates(lo,hi);corners+=hull;extremes+=tests
        for obj,rev in product(TARGET,range(2)):
            f=next(folder.glob(f'just_d_{obj}_{rev}_{float(lo):g}_{float(hi):g}_*_tight_conditioned_mesh_area1.00195_dual.json'))
            z=json.loads(f.read_text());key=f.stem
            assert (z['chart'],z['center_mode'],z['objective'],z['reverse'])==('D5','just_d',obj,rev)
            assert z['physical_sector']=='conditioned_mesh' and z['sector'] is None and not z.get('frame') and z['tight_moments']
            assert list(map(lambda v:Q(str(v)),z['shape']))==[Q(lo),Q(hi)]
            assert list(map(lambda v:Q(str(v)),z['floors']))==[Q('1.0039')]*2 and Q(str(z['area_floor']))==Q('1.00195')
            get=lambda s:json.loads((cert/(key+'_'+s+'.json')).read_text())
            C,M,R=get('all'),get('moment'),get('scalar')
            S=next(t for w in cert.glob(key+'_spectrum_*.json')
                   if not (t:=json.loads(w.read_text()))['open'] and Q(t['lower'])==Q(C['spectral_lower']))
            assert S['nodes']==2*(S['outside']+S['positive'])-1 and S['depth']<=39
            assert Q(M['lower'])==Q(M['constant'])-Q(M['loss'])
            assert len(R['tails'])==4 and all(len(t)==2 and all(len(v)==2 and v[1]>0 for v in t) for t in R['tails'])
            assert Q(R['lower'])<=sum(Q(e['lower']) for e in R['shells'])
            V=Q(R['base'][0])+Q(R['lower'])+Q(M['lower'])+Q(S['lower'])
            assert Q(C['lower'])==V and V>TARGET[obj]
            out.append(dict(objective=obj,orientation=rev,band=[lo,hi],witness=f.name,nodes=S['nodes'],lower=bounds(A(V))[0],
                            gamma_tests=check_scalar(z),spectral_terms=spectrum_test(z),
                            moments=check_sizes(z,Q(hi))))
    s=A(Q(BANDS[count-1][1]));r=arb(5).sqrt()/2*(1+2*s/5).acosh()
    return dict(geometry=geo,records=out,lines_at_rectangle_corners=corners,two_value_spectral_tests=extremes,
                log_radius=str(r),spectral_nodes=sum(z['nodes'] for z in out),
                direct_gamma=sum(z['gamma_tests'] for z in out))


if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--bands',type=int,default=len(BANDS));a=p.parse_args()
    z=audit(a.bands)
    (DATA/f'stationary_center_census_{a.bands}.json').write_text(json.dumps(z,indent=2)+'\n')
    print({k:v for k,v in z.items() if k not in ('records','geometry')},len(z['records']),flush=True)
