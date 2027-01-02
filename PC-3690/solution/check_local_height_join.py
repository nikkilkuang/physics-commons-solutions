"""Join the directed local-height exclusions on the two sides of the marked line."""
from fractions import Fraction
from itertools import product
import json
from pathlib import Path

from flint import arb, ctx
import numpy as np

from audit_local_section_counts import centered, UNITS
from local_section_counts import centered_table, GRID
from quotient_heat import OUT

BASE = OUT / 'local_height'


def file(folder, suffix):
    path = folder / ('10_5_6_7_2_0.07_0.1_4.0_68.3_' + suffix + '.json')
    return path, json.loads(path.read_text())


def bounds_record(i, denominator, side, reduced):
    folder = BASE / f'section_{side}_{i}_{denominator}'
    path, witness = file(folder, 'witness')
    spec = witness['parameters']
    l, h = Fraction(i, denominator), Fraction(i+1, denominator)
    assert (Fraction(spec['lo']), Fraction(spec['hi']), Fraction(spec['other'])) == (l,h,l)
    assert spec['orientation']==side and spec['objective']=='E3' and spec['local_ceiling']
    assert spec['fibres'] is False
    if reduced:
        patha, primary = file(folder,'counts')
        pathb, replay = file(folder,'count_audit_13_1.2e-05' if denominator==64 else 'count_audit')
        assert primary['witness']==replay['witness']==path.name
        a,b=primary['primary']['lower'],replay['lower']
    else:
        patha, entry=file(folder,'result')
        assert entry['source']==path.name and entry['closed']
        pathb=patha
        a,b=entry['primary']['lower'],entry['independent']['lower']
    assert all(-arb(t)<arb('68.3100654568') for t in (a,b))
    return dict(side=side,lo=str(l),hi=str(h),witness=str(path.relative_to(BASE)),
                first_file=str(patha.relative_to(BASE)),second_file=str(pathb.relative_to(BASE)),
                first_upper=-a,second_upper=-b)


def sample_counts():
    # Exact triangular costs are represented in units 1/(256*16**2).
    # The last coordinate in each row has coefficient 16. Check every prefix
    # recursively, so no rectangular cutoff on the integer vectors is assumed.
    rng=np.random.default_rng(369063)
    checked=0
    for dim in (4,5):
        for _ in range(8):
            shift=np.triu(rng.integers(-8,9,size=(dim,dim)),1)
            budget=4*256*16**2
            norms=[]
            def visit(i,tail,used):
                if i<0:
                    norms.append(used);return
                c=sum(int(a)*b for a,b in zip(shift[i,i+1:],tail))
                factor=3**i*4**(4-i)
                from math import isqrt
                radius=isqrt((budget-used)//factor)
                for n in range((-radius-c+15)//16,(radius-c)//16+1):
                    visit(i-1,[n]+tail,used+factor*(16*n+c)**2)
            visit(dim-1,[],0)
            for j in range(4,17):
                raw=sum(4*t<=j*256*16**2 for t in norms)
                assert raw%2 and (raw-1)//2<=centered(dim,j*UNITS//4)
                assert raw<=int(centered_table(dim)[j*GRID//4])
                checked+=1
    return checked


def run():
    ctx.prec=176
    first=[bounds_record(72,64,s,s==0) for s in (0,1)]
    halves=[bounds_record(144,128,0,False),bounds_record(145,128,0,True)]
    start=Fraction(9,8);stop=Fraction(73,64)
    assert all(Fraction(x['lo'])==start and Fraction(x['hi'])==stop for x in first)
    assert Fraction(halves[0]['lo'])==start and halves[0]['hi']==halves[1]['lo']
    assert Fraction(halves[1]['hi'])==stop
    out=dict(interval=[str(start),str(stop)],whole=first,primal_halves=halves,
             triangular_examples=sample_counts())
    (BASE/'join_73.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,separators=(',',':')))
    

if __name__=='__main__':run()
