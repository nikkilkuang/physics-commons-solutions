"""Reconstruct curvature certificates retaining all positive-radius coefficients at zero."""
import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
import json
from pathlib import Path
from time import perf_counter

from flint import arb, ctx

from ambient import bounds
from check_axis_functional import Radial
from flat_support import DATA

OUT = DATA/'interval_filter_audit'
REF = ('Wilson','E3','thick_Wilson','thick_E3')
HESS = ('min_hess_W_tight','min_hess_E_tight','shape_hess_W_low','shape_hess_E_low')


def run(job):
    name, method = job
    counts = Counter(); widest = 0.0
    def inspect(values, group):
        nonlocal widest
        for v in values:
            z = arb(v)
            if not z.is_zero() and z.contains(0):
                counts[group] += 1
                widest = max(widest, bounds(abs(z))[1])
    initial = Radial.__init__
    def tracked(self, poly=None, terms=None):
        initial(self, poly, terms)
        inspect(self.k.values(), 'constructor')
    Radial.__init__ = tracked
    start = perf_counter()
    try:
        if name in REF:
            import check_reflection_quartic as first
            import audit_reflection_quartic as second
            spec = json.loads((DATA/'reflection_quartic'/f'{name}.json').read_text())
            if method=='independent':
                rebuild=second.rebuild
                def wrap(z):
                    c, slots=rebuild(z)
                    for rows in slots:
                        for _, gamma in rows:inspect(gamma.values(),'final_coefficient')
                    return c, slots
                second.rebuild=wrap
                try: result=second.check(spec)
                finally: second.rebuild=rebuild
            else: result=first.certify(spec)
        else:
            import check_hessian_displacement as first
            import audit_hessian_displacement as second
            spec=json.loads((DATA/f'{name}.json').read_text())
            if method=='independent':
                assemble=second.assemble
                def wrap(z):
                    c, rows=assemble(z)
                    for _, _, _, gamma in rows:inspect(gamma.values(),'final_coefficient')
                    return c, rows
                second.assemble=wrap
                try: result=second.check(spec)
                finally: second.assemble=assemble
            else: result=first.check(spec)
        record=dict(name=name,method=method,result=result,overlapping_nonexact=dict(counts),
                    max_absolute_upper=widest,seconds=perf_counter()-start)
        (OUT/f'{name}_{method}.json').write_text(json.dumps(record,indent=2)+'\n')
        return name,method,result['upper'],dict(counts),widest,round(record['seconds'],2)
    finally: Radial.__init__=initial


def check_scaled():
    from verify_spectral import scaled
    ctx.prec=184
    orders={j+k for j in (-1,0,1,1.5,2.5,4) for k in (0,1,2)}
    values=(2.75,4.,8.125,24.,47.5,72.,128.)
    for j in orders:
        for x in values:
            t=arb(x)
            assert scaled(j,x).overlaps(t.exp()*t.gamma_upper(j)/t**j), (j,x)
    plus=Radial(terms={1:arb(0,.5)})
    value=plus.range(3.,4.)
    assert 1 in plus.k and value.contains(arb(1)/8) and value.contains(-arb(1)/8)
    return len(orders)*len(values)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--jobs',type=int,default=2)
    p.add_argument('names',nargs='*');args=p.parse_args()
    OUT.mkdir(exist_ok=True)
    print('scaled gamma checks',check_scaled(),flush=True)
    jobs=[(name,m) for name in (args.names or (REF+HESS)) for m in ('primary','independent')]
    with ProcessPoolExecutor(args.jobs) as pool:
        for f in as_completed([pool.submit(run,j) for j in jobs]):print(f.result(),flush=True)
