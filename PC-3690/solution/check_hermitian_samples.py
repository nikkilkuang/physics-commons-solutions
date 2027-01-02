"""Compare four-coordinate jets to a physical Gram and its four matrix derivatives."""
import argparse
from itertools import product
import json
from math import comb

from flint import arb, arb_mat, ctx
from numba import njit
import numpy as np
import sympy as sp

from ambient import bounds, wedge
from box_charges import enumerate_box
from certify import X4, X5
from check_hermitian_local import save, saved
from check_three_directions import kernels_at
from critical_three_cover import read
from four_charts import am
from hermitian_interpolation import interpolant
from hermitian_local_cover import OUT, charts, name
from hermitian_local_space import model
from hermitian_packets import LocalPackets
from kernel_table import FILE, phi, down, up, mul
from tail_bounds import split_upper
from three_directional import quadratic


def physical(c, point):
    """Build H and dH in the original coordinates. Obtain reciprocal jets by inversion."""
    logs = list(point[:c.n])
    logs.append(-sum(int(r) * t for r, t in zip(c.ranks[:-1], logs)))
    blocks = [am(sp.diag(*[b if i == j else sp.zeros(b.rows) for j, b in enumerate(c.blocks)]))
              for i in range(len(logs))]
    D = sum((c.scale * q.exp() * b for q, b in zip(logs, blocks)), arb_mat(5, 5))
    N = am(sp.eye(5))
    generators = []
    r = int(c.ranks[0])
    for t, u in zip(point[c.n:], c.units):
        s = sp.zeros(5)
        s[:r, r:2*r] = u
        v = am(s)
        N += t * v
        generators.append(v)
    B = am(c.b)
    W = N * B
    H = W.transpose() * D * W
    dH = []
    for j, rank in enumerate(c.ranks[:-1]):
        d = c.scale * (logs[j].exp()*blocks[j] - int(rank)*logs[-1].exp()*blocks[-1])
        dH.append(W.transpose() * d * W)
    for v in generators:
        t = (v * B).transpose() * D * W
        dH.append(t + t.transpose())
    assert len(dH) == 4 and H.det().contains(1)
    G = H.inv()
    return [(H, dH), (G, [-G*t*G for t in dH])]


@njit(cache=True)
def scalar(table, kind, lo, hi):
    low = np.empty(len(lo))
    high = np.empty(len(lo))
    for i in range(len(lo)):
        low[i] = phi(table, kind, 1, hi[i], False)
        high[i] = phi(table, kind, 1, lo[i], True)
    return low, high


@njit(cache=True)
def signed_sum(qd, fl, fh, weights):
    lo = 0.
    hi = 0.
    for i, w in enumerate(weights):
        l, h = mul(qd[0][i], qd[1][i], fl[i], fh[i])
        lo = down(lo + down(w*l))
        hi = up(hi + up(w*h))
    return lo, hi


def energy_gradient(metrics, vc=15., rc=6.5):
    table = np.load(FILE, mmap_mode='r')
    total = [arb(0) for _ in range(4)]
    masses = [arb(0), arb(0)]
    counts = []
    assert all(len(row) == 4 for _, row in metrics)
    for side, (g, ds) in enumerate(metrics):
        u, charges = enumerate_box(g, vc, rc)
        A = am(sp.Matrix(u))
        G = A.transpose()*g*A
        deriv = [A.transpose()*d*A for d in ds]
        for p, (z, wt) in enumerate(charges, 1):
            m = G if p == 1 else wedge(G)
            mats = deriv if p == 1 else [(wedge(G+t)-wedge(G-t))/2 for t in deriv]
            lo, hi = quadratic(m, z)
            assert lo.min() > 0 and int(wt.max())*len(wt) < 2**50
            powers = np.frexp(lo)[1] - 1
            masses[p-1] += sum(int(wt[powers == k].sum())*arb(2)**(-3*int(k)) for k in np.unique(powers))
            counts.append(int(wt.sum()))
            # The other calculation uses direct incomplete gamma values, secants and unsummed kernels.
            terms = [(1, 0, -.25 if side else 1.), (2, 1, 1. if side else -.25)] if p == 1 else [(4+side, 2+side, 1.)]
            qds = [quadratic(t, z) for t in mats]
            for kind, other, weight in terms:
                fl, fh = scalar(table, kind, lo, hi)
                idx = np.unique(np.linspace(0, len(z)-1, min(50,len(z)), dtype=int))
                c, _ = kernels_at(other, hi[idx])
                _, d = kernels_at(other, lo[idx])
                assert np.all(fl[idx] <= d[:,0]) and np.all(fh[idx] >= c[:,0])
                for j, qd in enumerate(qds):
                    a, b = signed_sum(qd, fl, fh, wt)
                    total[j] -= arb(weight)*arb(a).union(arb(b))/(X4*X5)
    v, p = split_upper(*masses, vc, rc)
    G = metrics[1][0]
    errors = []
    for j, d in enumerate(metrics[0][1]):
        T = G*d
        norm = sum((T*T)[i,i] for i in range(5)).sqrt()
        e = max(arb(1), norm.upper())*(arb(15)*v/2+6*p)/(X4*X5)
        total[j] += arb(0, e.upper())
        errors.append(bounds(e)[1])
    return total, counts, errors


def polynomial(B, err, xyz, bernstein):
    weights = []
    for n, t in zip(B.shape[:4], xyz):
        if bernstein:
            weights.append([comb(n-1,j)*(1-t)**(n-1-j)*t**j for j in range(n)])
        else:
            s = 2*t-1
            w = [arb(1),s]
            while len(w)<n:
                w.append(2*s*w[-1]-w[-2])
            weights.append(w)
    # Arb evaluation at the exact relative position; the certificate errors are supremum bounds.
    values = [arb(0) for _ in range(4)]
    for ix in np.ndindex(B.shape[:4]):
        w = arb(1)
        for r, k in enumerate(ix):w *= weights[r][k]
        for j in range(4):values[j] += w*arb(float(B[ix+(j,)]))
    return [v + arb(0,float(e)) for v, e in zip(values,err)]


def check(i, j):
    ctx.prec = 156
    spec = saved(OUT/'domain_audit'/(name(i,j)+'.json'))
    m = read(OUT/(name(i,j)+'.json.gz'))
    patches = [(k,np.asarray(l),np.asarray(h)) for k,kind,*v in m['rows'] if kind=='patch' for l,h in [v]]
    assert {k for k,_,_ in patches} == set(spec['patches'])
    if not patches:return dict(family=i,chart=j,samples=[])
    c = model(i,j)
    c.charge_manager = LocalPackets(c,False)
    chosen = sorted(set([len(patches)//4,3*len(patches)//4]))
    results = []
    for it in chosen:
        k,l,h = patches[it]
        # Non-nodal test at a dyadic subbox, including at least one interior shear.
        center = (l+h)*.5
        delta = np.minimum((h-l)*.25, .013)
        a = np.floor((center-delta)*2**20)/2**20
        b = np.ceil((center+delta)*2**20)/2**20
        assert np.all(a<b)
        fractions = [arb(n)/8 for n in (3,5,1,7)]
        point = [arb(x)+f*(arb(y)-arb(x)) for x,y,f in zip(a,b,fractions)]
        mid = np.array([float(v.mid()) for v in point])
        assert all(q==arb(x) for q,x in zip(point,mid))
        g, counts, tail = energy_gradient(physical(c,point))
        jet = c.jet(c.region_packet(mid,mid,14.,6.),mid,mid,1)
        assert all(z.overlaps(arb(q[0]).union(arb(q[1]))) for z,q in zip(g,jet))
        variants = []
        for bern in (False,True):
            B,E,_ = interpolant(c,a,b,(7,)*4,(12.,5.5),(8.,4.),not bern)
            v = polynomial(B,E,fractions,bern)
            assert all(z.overlaps(t) for z,t in zip(g,v)), (i,j,k,bern,g,v)
            variants.append(dict(basis='bernstein' if bern else 'chebyshev',
                                 ranges=[list(map(float,bounds(t))) for t in v]))
        results.append(dict(key=k,point=mid.tolist(),lo=a.tolist(),hi=b.tolist(),counts=counts,tail=tail,
              direct=[list(map(float,bounds(z))) for z in g],jet=jet.tolist(),models=variants))
    return dict(family=i,chart=j,samples=results)


if __name__ == '__main__':
    p=argparse.ArgumentParser()
    p.add_argument('families',type=int,nargs='+')
    p.add_argument('--jobs',type=int,default=1)
    args=p.parse_args()
    from concurrent.futures import ProcessPoolExecutor, as_completed
    with ProcessPoolExecutor(args.jobs) as ex:
        futures={ex.submit(check,i,j):(i,j) for i,j in charts(args.families)}
        for f in as_completed(futures):
            i,j=futures[f];r=f.result()
            save(OUT/'physical_audit'/(name(i,j)+'.json'),r)
            print(i,j,len(r['samples']),flush=True)
