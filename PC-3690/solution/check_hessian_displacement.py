"""Check a directional Hessian bound on the full unit tangent sphere."""
import argparse
import json
from fractions import Fraction
from pathlib import Path

from flint import arb, ctx

from ambient import bounds
from hessian_displacement import data
from verify_spectral import A, scaled


def adverse_tail(residual, slot, start):
    """Absolute error on all charges above start, using a unit packing diameter."""
    value = arb(start+1)
    plane = slot >= 2
    radius = value/((1+int(plane))*arb.pi())
    count = ((1+4*radius.sqrt())**5*(1+2*radius+2*radius.sqrt())**5
             if plane else (1+2*radius.sqrt())**5)
    size = sum((abs(a)*value**j for j, a in enumerate(residual.p)), arb(0))
    size += sum((abs(a)*scaled(k, start) for k, a in residual.k.items()), arb(0))
    ratio = (-arb(1)).exp()*(1+1/value)**(8+max(0,len(residual.p)-1))
    assert ratio < 1
    return ((-arb(start)).exp()*count*size/(1-ratio)).upper()


def check(record):
    ctx.prec = 192
    b, labels, positive, rows = data(record['objective'], record['degree'],
                                     record['derivative'], Fraction(record['ref']), record.get('regular',False))
    coefficients = [Fraction(str(c)) for c in record['coeff']]
    assert len(labels) == len(coefficients) and all(coefficients[i] >= 0 for i in positive)
    bound = -sum((A(c)*v for c, v in zip(coefficients, b)), arb(0))
    covers = []
    for s, sector, target, kernels in rows:
        residual = target
        for c, f in zip(coefficients, kernels):
            if c:
                residual = residual.plus(f.scale(-A(c)))
        cut = Fraction(record['q'] if s < 2 else record['area'])
        left = bounds(arb.pi()*(1+s//2)*A(cut))[0]
        error = arb(0)
        for tail in (24, 32, 40, 48, 56, 64, 68, 72):
            if residual.above(tail):
                break
            candidate = adverse_tail(residual, s, tail)
            if candidate < arb(1)/65536:
                error = candidate
                break
        else:
            tail = 72
            error = adverse_tail(residual, s, tail)
        bound += error
        pending = [(left, tail)]
        least = float('inf')
        count = 0
        while pending:
            lo, hi = pending.pop()
            value = residual.range(lo, hi)
            if value > 0:
                least = min(least, bounds(value)[0]); count += 1
                continue
            if hi - lo < 2**-27:
                raise ArithmeticError(('finite', s, sector, lo, hi, str(value)))
            mid = (lo+hi)/2
            pending.extend([(lo, mid), (mid, hi)])
        covers.append(dict(slot=s, sector=sector, left=left, tail=tail, tail_loss=bounds(error)[1],
                           count=count, least=least))
    return dict(objective=record['objective'], upper=bounds(bound)[1], covers=covers)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('input', type=Path)
    parser.add_argument('--out', type=Path)
    args = parser.parse_args()
    result = check(json.loads(args.input.read_text()))
    if args.out:
        args.out.write_text(json.dumps(result, indent=2)+'\n')
    print(result['objective'], result['upper'], sum(r['count'] for r in result['covers']))
