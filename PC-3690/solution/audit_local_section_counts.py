"""Alternative reduced-basis count and unscaled evaluation of local-height witnesses."""
from functools import lru_cache
from math import isqrt
from pathlib import Path
import argparse
import json

from flint import arb, ctx

from audit_quotient_heat import Replay


UNITS=64
PHASE=16
CUTOFF=14


@lru_cache(200000)
def translated_prefix(length, remaining):
    if remaining<0:
        return 0
    if length==0:
        return 1
    i=length-1
    # Work in the half phase interval [0,1/2]. For n>=0 the smaller
    # endpoint is adverse, for the site -n-1 the larger endpoint is adverse.
    best=0;den=4**i * PHASE**2;num=3**i * UNITS
    for index in range(PHASE//2):
        answer=0
        for first in (index,PHASE-index-1):
            step=first
            while (weight:=num*step*step//den)<=remaining:
                answer+=translated_prefix(i,remaining-weight)
                step+=PHASE
        best=max(best,answer)
    return best


@lru_cache(40000)
def centered(d, remaining):
    i=d-1
    # The final triangular coordinate has zero shift for the lattice itself.
    total=translated_prefix(i,remaining)
    for n in range(1,isqrt((remaining+1)*4**i//(UNITS*3**i))+1):
        w=UNITS*3**i*n*n//4**i
        if w<=remaining:
            total+=2*translated_prefix(i,remaining-w)
    return (total-1)//2


def sites(d, r):
    if r<1:
        return arb(0)
    bound=int((UNITS*r*r).upper().ceil().unique_fmpz())
    if bound>CUTOFF**2*UNITS:
        return ((1+2*r)**d-1)/2
    return arb(centered(d,bound))


class CountReplay(Replay):
    def population(self,s,radius,section):
        original=super().population(s,radius,section)
        x=radius/(arb.pi()*(1+s//2));side=s%2
        syst=self.b.flo[side];area=self.b.ar[side]
        if s<2:
            improved=sites(4 if section else 5,(x/syst).sqrt())
        elif section:
            R=x/area
            cap=int(R.upper().floor().unique_fmpz())
            improved=arb(0)
            for j in range(1,cap+1):
                improved+=sites(4,R/j)*sum(t for t in range(1,j+1) if j%t==0)
        else:
            R=(2*x/(arb(3).sqrt()*syst)).sqrt()
            cap=int(R.upper().floor().unique_fmpz())
            improved=sum((sites(5,R/j)*sites(4,x/(j*area))*j for j in range(1,cap+1)),arb(0))
        return min(original,improved).upper()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('files',type=Path,nargs='+')
    p.add_argument('--goal',type=float,default=68.30)
    p.add_argument('--depth',type=int,default=10);p.add_argument('--tolerance',type=float,default=.000045)
    a=p.parse_args();ctx.prec=192
    for path in a.files:
        w=json.loads(path.read_text())
        if 'error' in w:continue
        assert w['parameters']['local_ceiling']
        try:
            z=CountReplay(w).run(-a.goal,a.tolerance,a.depth,False)
        except (AssertionError,ArithmeticError) as exc:
            z=dict(obstruction=repr(exc))
        z.update(witness=path.name,goal=a.goal,tolerance=a.tolerance,depth=a.depth)
        output=path.with_name(path.name.replace('_witness.json',f'_count_audit_{a.depth}_{a.tolerance:g}.json'))
        output.write_text(json.dumps(z,separators=(',',':'))+'\n')
        print(path.parent.name,path.name,z.get('lower'),z.get('obstruction'),flush=True)
