"""Find candidate third-weight minima by following the gradient zeros and their descents."""
from argparse import ArgumentParser
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from time import perf_counter
import json
from math import pi

import numpy as np
from scipy import special

from ewald import CONST2, X4, X5, charges, compound, generic
from optimize import FRAME, integer_reduce, minimize, normal_eval
from reduce_search import match_d, minkowski

DATA = Path(__file__).resolve().parent / 'data'
OUT = DATA / 'stationary_basin_search'
MULT = 1 / (X4 * X5)


def operators():
    eye = np.eye(5)
    plane = np.array([(compound(eye+s)-compound(eye-s))/2 for s in FRAME])
    result = []
    for generators in (FRAME, plane):
        d = generators.shape[-1]
        products = np.einsum('aik,bkj->abij', generators, generators)
        result.append((generators.reshape(14, d*d), products.reshape(196, d*d)))
    return result


OP = operators()


def vector_kernels(q, side):
    x = pi*q
    ex = np.exp(-x)
    one = ex/x
    half = np.sqrt(pi/x)*special.erfc(np.sqrt(x))
    three = (ex+half/2)/x
    result = []
    a, b = 1., 1.5
    for _ in range(3):
        result.append(three-one/4 if side else one-three/4)
        one, three = (ex+a*one)/x, (ex+b*three)/x
        a += 1
        b += 1
    return result[0], -pi*result[1], pi**2*result[2]


def plane_kernels(q, side):
    r = np.sqrt(q)
    y = 2*pi*r
    ex = np.exp(-y)
    order = 4 if side else -1
    j = (ex/y*(1+3/y+6/y**2+6/y**3) if side else special.expn(2, y))
    j1 = (ex+order*j)/y
    j2 = (ex+(order+1)*j1)/y
    return 2*j/r, -(j+y*j1)/(r*q), (3*j+3*y*j1+y*y*j2)/(2*r*q*q)


def full_jet(h, area=3.6, vector=9.5):
    root = np.linalg.cholesky(h).T
    grad = np.zeros(14)
    hess = np.zeros((14,14))
    value = CONST2
    for side, t in enumerate((root, np.linalg.inv(root).T)):
        v, p, weights = charges(t.T@t, area, vector)
        for slot, (labels, transform, weight, kernel) in enumerate((
                (v, t, 1, vector_kernels), (p, compound(t), weights, plane_kernels))):
            w = labels @ transform.T
            q = np.einsum('ni,ni->n', w, w)
            f, df, ddf = kernel(q, side)
            value += np.sum(weight*f)
            first, second = OP[slot]
            wwt = (w[:,:,None]*w[:,None,:]).reshape(len(w), -1)
            dq = wwt @ first.T
            wf = df*weight
            grad += (1-2*side)*(wf@dq)
            hess += dq.T @ ((weight*ddf)[:,None]*dq)
            hess += (second @ (wf@wwt)).reshape(14,14)
    return MULT*value, MULT*grad, MULT*(hess+hess.T)/2


def retract(h, t):
    root = np.linalg.cholesky(h).T
    l, u = np.linalg.eigh(np.einsum('a,aij->ij',t,FRAME))
    b = u.T@root
    return (b.T*np.exp(l))@b


def bounded_step(l, g, radius):
    # Least-squares Newton step, with its Euclidean norm capped by damping.
    cutoff = 1.e-16
    squared = l*l
    def step(mu):
        return -(l*g)/(squared+mu)
    t = step(cutoff)
    if np.linalg.norm(t) <= radius:
        return t
    hi = max(cutoff*2, np.linalg.norm(l*g)/radius)
    lo = cutoff
    for _ in range(34):
        mid = (lo+hi)/2
        if np.linalg.norm(step(mid)) > radius:
            lo = mid
        else:
            hi = mid
    return step(hi)


def critical(h, area, vector, tolerance, limit):
    radius = .28
    accepted = 0
    for it in range(limit):
        value, grad, hess = full_jet(h,area,vector)
        norm = np.linalg.norm(grad)
        if norm <= tolerance:
            return h, dict(stop='gradient', norm=norm, accepted=accepted)
        l, u = np.linalg.eigh(hess)
        d = u @ bounded_step(l, u.T@grad, radius)
        slope = grad@(hess@d)
        if slope >= 0:
            return h, dict(stop='flat merit', norm=norm, accepted=accepted)
        for k in range(7):
            fac = 2.**(-k)
            trial = integer_reduce(retract(h,fac*d))[0]
            root = np.linalg.cholesky(trial).T
            g = normal_eval(np.zeros(14),root,'E3',area,vector)[1]
            if g@g <= norm*norm + .0002*fac*slope:
                h = trial
                radius = min(.41,1.25*radius) if k == 0 else max(.004,.7*radius)
                accepted += 1
                break
        else:
            return h, dict(stop='backtracking', norm=norm, accepted=accepted)
    return h, dict(stop='limit', norm=float(np.linalg.norm(full_jet(h,area,vector)[1])),accepted=accepted)


def endpoint(h):
    h, coarse = minimize(integer_reduce(h)[0], 'E3', 3.6,9.5,100,7.e-5)
    h, fine = minimize(integer_reduce(h)[0], 'E3', 5.1,13.5,75,4.e-7)
    match = None
    for dual in (False, True):
        change, distance = match_d(h,dual)
        if change is not None:
            match = dict(orbit='D5dual' if dual else 'D5', change=change.tolist(), distance=distance)
            break
    return dict(H=h.tolist(), fine=fine,coarse=coarse, match=match, minkowski=minkowski(h).tolist())


def run(row):
    h = integer_reduce(np.asarray(row['H']))[0]
    h, coarse = critical(h,3.6,9.5,3.e-5,35)
    h, fine = critical(h,4.85,12.8,3.e-7,16)
    v,g,m = full_jet(h,5.65,15.)
    l,u = np.linalg.eigh(m)
    # Search the adjacent basins on both sides of the softest unstable mode.
    rng = np.random.default_rng(np.random.SeedSequence([3690,37,row['index']]))
    neg = np.flatnonzero(l < -1.e-5)
    directions = [-1,1] if len(neg) else [0]
    results = []
    for sign in directions:
        start = h.copy()
        if sign:
            noise = rng.normal(size=14)
            perturb = sign*.11*u[:,neg[-1]] + .003*noise/np.linalg.norm(noise)
            start = retract(h,perturb)
        results.append(dict(sign=sign, **endpoint(start)))
    rec = dict(index=row['index'], original_proposal=row['proposal'], stationary_H=h.tolist(),
               radius_mode='weakest_negative',coarse=coarse,fine=fine,value=v,
               fine_gradient_norm=float(np.linalg.norm(g)),eigenvalues=l.tolist(),descents=results)
    path = OUT / f"start_{row['index']:04d}.json"
    temp = path.with_suffix('.partial')
    temp.write_text(json.dumps(rec,separators=(',',':'))+'\n')
    temp.replace(path)
    return row['index'],fine['stop'],v,len(neg),[r['match'] and r['match']['orbit'] for r in results]


def benchmark():
    h = generic()
    root = np.linalg.cholesky(h).T
    eps = 2.e-5
    v,g,m = full_jet(h)
    vb,gb,_ = normal_eval(np.zeros(14),root,'E3',3.6,9.5)
    hfd = []
    for e in np.eye(14):
        a = normal_eval(eps*e,root,'E3',3.6,9.5)[1]
        b = normal_eval(-eps*e,root,'E3',3.6,9.5)[1]
        hfd.append((a-b)/(2*eps))
    times = []
    for _ in range(13):
        start = perf_counter()
        full_jet(h)
        times.append(perf_counter()-start)
    report=dict(median_seconds=float(np.median(times)), times=times, value_error=abs(v-vb),
                gradient_error=float(np.linalg.norm(g-gb)), Hessian_error=float(np.linalg.norm(np.asarray(hfd)-m,2)),
                Hessian_norm=float(np.linalg.norm(m,2)),step=eps,vector=9.5,area=3.6)
    assert report['value_error'] < 1.e-10 and report['gradient_error'] < 1.e-9
    assert report['Hessian_error'] < 3.e-6
    (OUT/'benchmark.json').write_text(json.dumps(report,indent=2)+'\n')
    print(report,flush=True)


if __name__ == '__main__':
    args=ArgumentParser()
    args.add_argument('--benchmark',action='store_true')
    args.add_argument('--count',type=int,default=16)
    args.add_argument('--jobs',type=int,default=1)
    a=args.parse_args()
    OUT.mkdir(exist_ok=True)
    if a.benchmark:
        benchmark()
    else:
        data=json.loads((DATA/'haar_local/seed_1/starts.json').read_text())
        assert 0 < a.count <= data['count']
        ids=np.random.default_rng(3690037).permutation(data['count'])[:a.count]
        todo=[data['rows'][i] for i in ids if not (OUT/f'start_{i:04d}.json').exists()]
        with ProcessPoolExecutor(a.jobs) as ex:
            for f in as_completed([ex.submit(run,row) for row in todo]):
                print(*f.result(),flush=True)
