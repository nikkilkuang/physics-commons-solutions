"""Recheck a fixed marked-line functional on a new closed squared-systole interval."""
from argparse import ArgumentParser
from fractions import Fraction
from hashlib import file_digest
from pathlib import Path
import json

from flint import arb,ctx
from audit_local_section_counts import CountReplay
from local_section_counts import ReducedPacking
from quotient_heat import OUT


def check(lo,hi,source,goal,depth):
    data=json.loads(source.read_text())
    lo,hi=Fraction(lo),Fraction(hi)
    assert Fraction(73,64)<=lo<hi<=Fraction(91,64)
    assert data['parameters']['local_ceiling'] and data['parameters']['objective']=='E3'
    assert not data['parameters']['fibres'] and data['parameters'].get('local_energy',-1)==-1
    spec=data['parameters'].copy()
    spec.update(lo=str(lo.numerator/lo.denominator),hi=str(hi.numerator/hi.denominator),
                other=str(lo.numerator/lo.denominator))
    assert (Fraction(spec['lo']),Fraction(spec['hi']))==(lo,hi)
    doc=dict(data,parameters=spec)
    # The constructors consume binary64 scale endpoints; both prescribed endpoints are dyadic.
    doc['parameters'].update(lo=float(lo),hi=float(hi),other=float(lo))
    with source.open('rb') as f:signature=file_digest(f,'sha256').hexdigest()
    result=dict(source=str(source.relative_to(OUT.parent)),source_sha256=signature,
                intervals=[str(lo),str(hi)],side=spec['orientation'],goal=goal,plane_floor='17/16')
    dest=OUT/'local_height'/'extended'
    dest.mkdir(exist_ok=True)
    for label,method,tol,lev in [('primary',ReducedPacking,.000030,depth),('second',CountReplay,.000018,depth+1)]:
        proof=method(doc)
        polar=proof if label=='primary' else proof.b
        polar.ar=[max(z,arb(17)/16) for z in polar.ar]
        try:
            r=(proof.run_losses(-goal,tol,lev) if label=='primary' else proof.run(-goal,tol,lev,False))
            result[label]=r
            print(label,spec['orientation'],lo,hi,-r['lower'],flush=True)
        except (AssertionError,ArithmeticError) as e:
            result[label]={'obstruction':repr(e)}
            print(label,spec['orientation'],lo,hi,repr(e),flush=True)
    tag=f"{spec['orientation']}_{lo.numerator}_{lo.denominator}_{hi.numerator}_{hi.denominator}_{signature[:8]}_{goal}_{depth}"
    (dest/(tag+'.json')).write_text(json.dumps(result,separators=(',',':'))+'\n')


if __name__=='__main__':
    p=ArgumentParser()
    p.add_argument('lo');p.add_argument('hi');p.add_argument('source',type=Path)
    p.add_argument('--goal',type=float,default=68.82);p.add_argument('--depth',type=int,default=12)
    a=p.parse_args();ctx.prec=176
    check(a.lo,a.hi,a.source.resolve(),a.goal,a.depth)
