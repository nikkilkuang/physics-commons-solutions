"""Check the two-column supports, the projected flag, and basic arithmetic constants."""
from itertools import combinations
from math import factorial
from fractions import Fraction
import json

from flint import arb, ctx
import numpy as np
import sympy as sp

from pivot_chart import OUT


def binary_support():
    a, b, c, l, t = sp.symbols('a b c l t', positive=True)
    Q = sp.Matrix([[a, b], [b, c]])
    U = sp.Matrix([[sp.sqrt(l), 0], [t*sp.sqrt(l), 1/sp.sqrt(l)]])
    R = (U.T*Q*U).applyfunc(sp.expand)
    assert sp.simplify(R.det()-Q.det()) == 0
    assert sp.factor(R.trace()**2-4*R.det()-(R[0, 0]-R[1, 1])**2-4*R[0, 1]**2) == 0
    assert sp.factor(R.trace() - l*(a+2*t*b+t*t*c)-c/l) == 0
    return 3


def precision():
    u = arb(2)**-53
    rho = arb(51)/149
    const = dict(
        entry=2*((1+u)**10030-1),
        matrix_slack=arb(2)**-33-4*u-5*arb(2)**-38,
        log_tail=2*rho**43/(43*(1-rho**2)),
        exp_tail=arb('.8').exp()*arb('.8')**23/factorial(23),
    )
    assert const['entry'] < arb(2)**-38 and const['matrix_slack'] > 0
    assert const['log_tail'] < arb('1e-19') and const['exp_tail'] < arb('1e-23')
    return {k: str(v) for k,v in const.items()}


def arithmetic_margins():
    u=arb(2)**-53
    r=arb(51)/149
    # Smallest simple absolute majorants used in the marked-domain audit.
    err={
        'log':(9*u+2*((1+u)**86-1))*r/(1-r*r)+2*r**43/(43*(1-r*r)),
        'outer_cost':5*arb(16)/9*649*arb('4e-12')+100*u*5*arb(16)/9*325**2+4*u,
        'tangent':150*u*70000*arb('1.000000000001')
                    +5*56**2*arb(16)/9*arb('4e-14')+arb('3e-10'),
        'quota_norm':229*(5*arb('2.38')**2/(arb(9)/16)+100*arb('2.38')*arb('2.3')),
        'quota_sum':arb('1.2')*((1+u)**1272-1)*145000,
        'trace':3000*((1+u)**240-1)+arb('1e-14')*1000,
        'mixture':5*((1+u)**281-1)/((1-u)**12600),
        'reflection':4*(arb(3)/10/arb(2).sqrt()).cosh()-arb('4.09033749999'),
    }
    assert err['log']<arb('1e-14') and err['outer_cost']<arb(2)**-18
    assert err['tangent']<arb('1e-8') and err['quota_norm']<145000
    assert err['quota_sum']<arb('2.5e-8') and err['trace']<arb('1.1e-10')
    assert err['mixture']<arb(2)**-37 and err['reflection']>0
    return {k:str(v) for k,v in err.items()}


def complement():
    # In dimensions two, three and four, an inverse vector has the squared
    # covolume of the corresponding complementary exterior vector, divided by det.
    rng = np.random.default_rng(369056)
    total = 0
    for n in [2, 3, 4]:
        for _ in range(16):
            A = sp.Matrix(rng.integers(-4, 5, (n, n)).tolist())
            K = A.T*A + sp.eye(n)
            v = sp.Matrix(rng.integers(-3, 4, n).tolist())
            sets = [tuple(j for j in range(n) if j != i) for i in range(n)]
            for i,j in combinations(range(n),2):
                assert (-1)**(i+j)*K.extract(sets[i],sets[j]).det() == K.adjugate()[i,j]
            w = sum((-1)**(i+j)*v[i]*v[j]*K.extract(sets[i], sets[j]).det()
                    for i in range(n) for j in range(n))
            assert (v.T*K.inv()*v)[0]*K.det() == w
            total += 1
    return total


def parity_spaces():
    # Independent subspace construction by reduced row echelon forms over F_2.
    masks_by_rank = []
    for rank in range(5):
        masks = set()
        for pivots in combinations(range(5), rank):
            free = [(i,j) for i,p in enumerate(pivots) for j in range(p+1,5) if j not in pivots]
            for data in range(1<<len(free)):
                rows = [1<<p for p in pivots]
                for k,(i,j) in enumerate(free):
                    rows[i] |= (data>>k & 1) << j
                span = {0}
                for r in rows:
                    span |= {a^r for a in span}
                mask = sum(1 << a for a in span)
                assert len(span) == 2**rank and mask not in masks
                masks.add(mask)
        masks_by_rank.append(masks)
    expected = [1,31,155,155,31]
    assert list(map(len,masks_by_rank)) == expected
    return expected


def outer_vector_count():
    half=Fraction(1,2)
    floor=Fraction(9,16)
    cap=Fraction(16,9)+Fraction(1,2**18)
    results=[]
    for reciprocal in (False,True):
        count=0
        maximum=0
        component=0
        def walk(coords, magnitudes, cost):
            nonlocal count,maximum,component
            if len(coords)==5:
                count+=1;maximum=max(maximum,max(map(abs,coords)))
                component=max(component,max(magnitudes))
                return
            r=half*sum(magnitudes if reciprocal else map(abs,coords))
            for z in range(-int(r+2),int(r+2)+1):
                a=max(0,abs(z)-r)
                c=cost+floor*a*a
                if c<=cap:
                    walk(coords+[z],magnitudes+[abs(z)+r],c)
        walk([],[],0)
        results.append(dict(count=count,abs_coordinate=maximum,component=str(component)))
    assert [r['count'] for r in results]==[915,2543]
    return results


if __name__ == '__main__':
    ctx.prec=180
    result = dict(support=binary_support(), constants=precision(), roundoff=arithmetic_margins(), flag_minor_examples=complement(),
                  parity_subspaces=parity_spaces(),outer_vectors=outer_vector_count())
    (OUT/'14_0_0_least/marked_algebra.json').write_text(json.dumps(result,indent=2)+'\n')
    print(result)
