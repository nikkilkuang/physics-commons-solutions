"""Least-plane tests at arbitrary-height minima using four orthogonal Hessian traces."""
from argparse import ArgumentParser
from fractions import Fraction
import json
from pathlib import Path

from plane_bernstein_fit import fit


def trial(side, index, den, degree, order, mixed, sign, goal, grid, trace_order, lifts, qfloor):
    lower = Fraction(index, den)
    upper = Fraction(index + 1, den)
    assert lower >= 1 and den & (den-1) == 0
    record = dict(objective='E3', orientation=side, lo=float(lower), hi=float(upper),
                  q=float(qfloor), sign=sign, degree=degree, order=order, mixed=mixed,
                  cutv=4., cutp=2.6, block_trace=True)
    folder = Path(__file__).resolve().parent/'data'/'plane_local_traces'
    folder.mkdir(exist_ok=True)
    suffix = ''
    if trace_order >= 0:
        record['trace_order'] = trace_order
        suffix = f'_heat{trace_order}'
    if lifts:
        record['mixed_lifts']=True
        suffix += '_lifts'
    if qfloor != Fraction(73,64):
        assert qfloor.denominator&(qfloor.denominator-1)==0
        suffix += f'_q{qfloor.numerator}_{qfloor.denominator}'
    name = f'{side}_{index}_{den}_{degree}_{order}_{mixed}_{sign}_{goal}_{grid}{suffix}.json'
    target = folder/name
    if target.exists():
        return
    record.update(fit(record, grid, .34, 2, 72, .025, goal))
    target.write_text(json.dumps(record)+'\n')
    print(name, record.get('proposal'), record.get('worst'), record.get('error'), flush=True)


if __name__ == '__main__':
    ap = ArgumentParser()
    ap.add_argument('--sides', type=int, nargs='+', default=[0, 1])
    ap.add_argument('--bins', type=int, nargs='+', default=[128])
    ap.add_argument('--den', type=int, default=128)
    ap.add_argument('--degrees', type=int, nargs=3, default=[5, 2, 2])
    ap.add_argument('--sign', type=int, choices=[-1,0,1], default=1)
    ap.add_argument('--goal', type=float, default=74.)
    ap.add_argument('--grid', type=int, default=4)
    ap.add_argument('--trace-order', type=int, default=-1)
    ap.add_argument('--lifts',action='store_true')
    ap.add_argument('--qfloor',type=Fraction,default=Fraction(73,64))
    args = ap.parse_args()
    for index in args.bins:
        for side in args.sides:
            trial(side,index,args.den,*args.degrees,args.sign,args.goal,args.grid,
                  args.trace_order,args.lifts,args.qfloor)
