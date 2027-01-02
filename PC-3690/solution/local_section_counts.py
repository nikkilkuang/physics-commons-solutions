"""Directed finite radial counts for the arbitrary-height third-weight minimum test."""
import argparse
from functools import lru_cache
from math import isqrt
import json
from pathlib import Path

from flint import arb, ctx
import numpy as np

from audit_quotient_heat import Replay
from quotient_heat_loss import PackingProof


LIMIT=14
GRID=128
PHASES=12


def count_step(prior, axis, grid, phases, centered):
    limit=len(prior)-1
    best=np.zeros_like(prior)
    p,q=3**axis,4**axis
    den=q*phases**2
    extent=isqrt(limit*den//(p*grid))//phases+3
    intervals=[(0,0)] if centered else [(k,k+1) for k in range(phases//2)]
    for a,b in intervals:
        result=np.zeros_like(prior)
        for n in range(-extent,extent+1):
            lo,hi=n*phases+a,n*phases+b
            dist=max(lo,-hi,0)
            cost=(grid*p*dist**2)//den
            if cost<=limit:
                result[cost:]+=prior[:limit+1-cost]
        best=np.maximum(best,result)
    # In the current radius limit each coefficient has at most 57 possibilities.
    assert int(best[-1])<100**(axis+1)
    assert np.all(best[1:]>=best[:-1])
    return best


@lru_cache(None)
def centered_table(d,grid=GRID,phases=PHASES):
    assert 1<=d<=5 and phases%2==0 and LIMIT<=14
    prior=np.ones(LIMIT**2*grid+1,dtype=np.int64)
    for i in range(d):
        prior=count_step(prior,i,grid,phases,i==d-1)
    return prior


def reduced_lines(squared,d):
    if squared<1:
        return arb(0)
    b=int((squared*GRID).upper().ceil().unique_fmpz())
    if b>LIMIT**2*GRID:
        return (((1+2*squared.sqrt())**d-1)/2).upper()
    n=int(centered_table(d)[b])
    return arb((n-1)//2)


class ReducedPacking(PackingProof):
    def count(self,s,hi,special=False):
        old=super().count(s,hi,special)
        p=1+s//2
        t=arb(hi)/(p*arb.pi())
        if p==1:
            return min(old,reduced_lines(t/self.flo[s],4 if special else 5)).upper()
        a=self.ar[s%2]
        if special:
            cap=int((t/a).upper().floor().unique_fmpz())
            value=sum((sum(k for k in range(1,j+1) if j%k==0)*
                       reduced_lines((t/(j*a))**2,4) for j in range(1,cap+1)),arb(0))
        else:
            d2=2*t/(arb(3).sqrt()*self.flo[s%2])
            cap=int(d2.sqrt().upper().floor().unique_fmpz())
            value=sum((j*reduced_lines(d2/j**2,5)*reduced_lines((t/(j*a))**2,4)
                       for j in range(1,cap+1)),arb(0))
        return min(old,value).upper()


def check(path,goal):
    ctx.prec=184
    witness=json.loads(path.read_text())
    assert witness['parameters']['local_ceiling']
    dest=path.with_name(path.name.replace('_witness.json','_counts.json'))
    z=dict(witness=path.name,goal=goal)
    for name in ('primary','independent'):
        try:
            if name=='primary':
                a=ReducedPacking(witness).run_losses(-goal,.000055,11)
            else:
                a=Replay(witness).run(-goal,.000035,12,False)
            z[name]=dict(lower=a['lower'],loss=a['loss'],parts=a.get('parts',a.get('marked_cells')),
                         rows=a.get('slots',a.get('rows')))
        except (ArithmeticError,AssertionError) as exc:
            z[name]=dict(obstruction=repr(exc))
        print(name,path.parent.name,z[name].get('lower'),z[name].get('obstruction'),flush=True)
    z['closed']=all('lower' in z[k] for k in ('primary','independent'))
    dest.write_text(json.dumps(z,separators=(',',':'))+'\n')
    return z


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('witness',nargs='+',type=Path)
    p.add_argument('--goal',type=float,default=68.30)
    a=p.parse_args()
    for path in a.witness:
        if 'error' not in json.loads(path.read_text()):
            check(path,a.goal)
