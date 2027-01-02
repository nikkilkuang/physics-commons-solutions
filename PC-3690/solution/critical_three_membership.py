"""Re-isolate a chart zero in the final box using pointwise Arb radial derivatives."""
from functools import lru_cache
from pathlib import Path
import numpy as np
from flint import arb

from ambient import bounds
from certify import X4, X5
from critical_three_verify import root_image


@lru_cache(65536)
def first_derivative(slot, objective, qlo, qhi, bits):
    """The signed physical first derivative everywhere in one dyadic interval."""
    q = arb(qlo).union(arb(qhi)) / (1 << bits)
    pi = arb.pi()
    if slot < 2:
        x = pi*q
        ex = (-x).exp()
        j1 = ex/x
        j2 = (ex+j1)/x
        jhalf = (pi/x).sqrt()*x.sqrt().erfc()
        jthree = (ex+jhalf/2)/x
        jfive = (ex+3*jthree/2)/x
        third = -pi*(j2-jfive/4 if slot == 0 else jfive-j2/4)/(X4*X5)
        first = -pi*((ex+5*jfive/2)/x if slot == 0 else j1)/X5
    else:
        x = 2*pi*q.sqrt()
        ex = (-x).exp()
        if slot == 2:
            # J_{-1}(x) + x J_0(x) = exp(-x).
            numerator = ex
        else:
            j = ex/x
            for k in range(1, 4):
                j = (ex+k*j)/x
            numerator = ex+5*j
        third = -numerator/(q*q.sqrt()*X4*X5)
        first = arb(0)
    return third if objective == 0 else arb(5).zeta()*(first+pi*third/15)


def coefficient_products(row, factors):
    low, high = row[:2]
    m = len(low)
    a = np.zeros((m, 4))
    b = np.zeros((m, 4))
    for k, weights in enumerate(factors):
        if not np.any(weights) or not np.any(low[:, k]) and not np.any(high[:, k]):
            continue
        x, y = low[:, k, None], high[:, k, None]
        w, z = weights[:, 0], weights[:, 1]
        products = [x*w, x*z, y*w, y*z]
        a = np.nextafter(a+np.nextafter(np.minimum.reduce(products), -np.inf), -np.inf)
        b = np.nextafter(b+np.nextafter(np.maximum.reduce(products), np.inf), np.inf)
    return a, b


def gradient(space, fast, midpoint, objective, cut, area, bits):
    raw, tail = space.packet(midpoint, midpoint, cut, area)
    answer = [arb(0) for _ in range(3)]
    for slot, row in enumerate(raw):
        pos = row[3] if space.mode == 'binary' else None
        scale = fast.factors(slot, pos, midpoint, midpoint, 1)
        a, b = coefficient_products(row, scale)
        low = np.floor(np.ldexp(a[:, 0], bits)).astype(np.int64)
        high = np.ceil(np.ldexp(b[:, 0], bits)).astype(np.int64)
        assert low.min() > 0 and high.max() < 2**62
        for j, count in enumerate(row[2]):
            f = first_derivative(slot, objective, int(low[j]), int(high[j]), bits)*int(count)
            for k in range(3):
                answer[k] += f*arb(a[j,k+1]).union(arb(b[j,k+1]))
    return np.array([bounds(z+arb(0, tail[objective,0])) for z in answer])


def certify_box(space, fast, box, objective, C):
    l, h = np.asarray(box)
    m = (l+h)/2
    width = max(h-l)
    assert width > 0
    jet = fast.eval(fast.packet(l, h, 12, 5.5), l, h, 2)[objective]
    for cut, area, bits in ((16, 7., 42), (19, 8.5, 46), (22, 9.75, 48)):
        g = gradient(space, fast, m, objective, cut, area, bits)
        image, norm = root_image(g, jet, (l,h), m, C)
        if norm < 1 and np.all(image[0]>l) and np.all(image[1]<h):
            return dict(norm=norm, image=image.tolist(), cutoffs=[cut, area], bits=bits,
                        gradient=g.tolist())
    raise ArithmeticError((space.mode, space.id, objective, 'final root box', l, h, image, norm))


def membership_record(file,force=False):
    from flint import ctx
    from critical_three_cover import OUT, read, setup, write
    from critical_three_jets import Fast
    ctx.prec=164
    z=read(file)
    dest=OUT/'membership'/file.parent.name/file.name
    if dest.exists() and not force:
        data=read(dest)
        if data['box']==z['refined'] and data['C']==z['independent']['C']:
            return data['inclusion']
    space=setup(z['mode'],z['i'],z['j'])
    inc=certify_box(space,Fast(space),z['refined'],z['o'],z['independent']['C'])
    write(dest,dict(box=z['refined'],C=z['independent']['C'],inclusion=inc))
    return inc


if __name__=='__main__':
    import argparse
    from concurrent.futures import ProcessPoolExecutor, as_completed
    from critical_three_cover import OUT
    p=argparse.ArgumentParser()
    p.add_argument('--mode',choices=('flat','binary'))
    p.add_argument('--jobs',type=int,default=2);p.add_argument('--force',action='store_true')
    a=p.parse_args()
    files=sorted((OUT/'roots').glob((a.mode or '*')+'*/*.json.gz'))
    with ProcessPoolExecutor(a.jobs) as pool:
        futures={pool.submit(membership_record,f,a.force):f for f in files}
        for i,ft in enumerate(as_completed(futures),1):
            record=ft.result()
            if i%10==0 or i==len(files):
                print(i,len(files),futures[ft].parent.name,record['cutoffs'],record['norm'],flush=True)
