"""Recognize the full-dimensional high-systole region from the D root inequalities."""
import argparse,json
from itertools import combinations
import sympy as sp
from flint import arb
from ambient import bounds
from flat_support import DATA
from lines import ball


def vertices():
    out=[]
    for k in range(5):
        if not k:d=[sp.Rational(0)]*5
        else:
            v=sp.Rational(-8,3) if k==1 else sp.Rational(-1)
            d=[v]*k+[-v*k/(5-k)]*(5-k)
        assert min(x+y for x,y in combinations(d,2))>=-2 and sum(d)==0
        out.append(sum(x*x for x in d)+2*sum((1+(x+y)/2)**2 for x,y in combinations(d,2)))
    assert max(out)==70
    return list(map(str,out))


def criterion(q,r0):
    gamma=arb(8).root(5);t=gamma/q
    if min((-arb('.5')).exp()+4*(arb(1)/8).exp(),arb('.5').exp()+4*(-arb(1)/8).exp())<=5*t:return None
    c=3/arb(20).sqrt();b=(arb(4)/5).sqrt()
    R=(10*arb('.5').exp()*(t-1)).sqrt().upper()
    for _ in range(4):
        coef=arb(1)/2-c*R/6
        if not coef>0:return None
        R=min(R,(5*(t-1)/coef).sqrt().upper())
    if not c*R<4:return None
    def cap(r):
        return gamma*(1+((b*r).exp()-1-b*r)/(5*b**2)-r*(-c*r/2).exp()/arb(70).sqrt())
    if not R<r0 and not max(cap(R).upper(),cap(r0).upper())<q:return None
    return dict(log_norm_initial_upper=bounds(R)[1],end_upper=[bounds(cap(r))[1] for r in (r0,R)])


def run(n):
    rows=json.loads((DATA/'perfect_shells.json').read_text())
    for name,z in rows.items():
        g=1/ball(sp.Rational(z['det'])).root(5)
        if name!='D5':assert g<arb('1.45')
    data=json.loads((DATA/f'radial_tensor_{n}.json').read_text())
    result=[]
    for j in range(4):
        r=data['best'][j]['radius']
        for tick in range(14501,15157):
            q=arb(tick)/10000
            cert=criterion(q,arb(r))
            if cert:break
        else:raise ArithmeticError('density bound')
        result.append(dict(radius=r,numerator=tick,denominator=10000,**cert))
    out=dict(degree=n,root_polytope_squared_norms=vertices(),thresholds=result)
    (DATA/f'high_systole_{n}.json').write_text(json.dumps(out,indent=2)+'\n')
    print(result,flush=True)


if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('degree',type=int,default=8,nargs='?');run(a.parse_args().degree)
