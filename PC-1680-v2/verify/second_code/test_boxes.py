"""Test 6 (sampling, not a proof): in every accepted box of the (C1) subdivision take random points and random t,
evaluate P_t, r, K_0^2, |Riem|_+ by brute force from the raw metric (adm_point.py) and compare with the certified bounds."""
import sys, random
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from exterior import *
from adm_point import point_quantities

def accepted(n, i, tol):
    TD = get_TD(n, i); m = 8
    stack = [Box(fmpq(2*a, m)-1, fmpq(2*a+2, m)-1, fmpq(b, m), fmpq(b+1, m)) for a in range(m) for b in range(m)]
    out = []
    while stack:
        B = stack.pop()
        if excluded(B): continue
        try: r = evaluate(TD, B, True)
        except NotFinite: r = None
        if r is not None and r[1] > 0 and r[0] < arb(fmpq(*tol))*N*r[1]:
            out.append((B, r)); continue
        xm, jm = (B.x0+B.x1)/2, (B.j0+B.j1)/2
        if (B.x1-B.x0) >= 2*(B.j1-B.j0): stack += [Box(B.x0, xm, B.j0, B.j1), Box(xm, B.x1, B.j0, B.j1)]
        else: stack += [Box(B.x0, B.x1, B.j0, jm), Box(B.x0, B.x1, jm, B.j1)]
    return out
def job(args):
    bx, vals, seed = args
    random.seed(seed)
    ctx.dps = 160
    x0, x1, j0, j1 = [int(z[0])/int(z[1]) for z in bx]
    res = []
    for k in range(6):
        fx, fj = random.random(), random.random()
        if k == 1: fx = random.choice((1e-9, 1-1e-9))
        if k == 2: fj = random.choice((1e-9, 1-1e-9))
        if k == 3: fx = random.choice((1e-9, 1-1e-9)); fj = random.choice((1e-9, 1-1e-9))
        x, j = x0+fx*(x1-x0), j0+fj*(j1-j0)
        if not (-1 < x < 1 and 0 < j < 1): continue
        t = (tstar()-arb(random.choice((0.0, 0.57, random.uniform(0, .57))))/N).mid()
        P, r2, K2, R2, _ = point_quantities(arb(x), arb(j), t)
        c = params(t, asqrt)['c']
        X, J_ = arb(x), arb(j); a = 1-X*X
        w = J_*a/(J_+a)/(1+X+c*J_)**2
        lhs = w*(4*r2.sqrt()+(12*K2+2*R2.sqrt())/N); Ph = w*P
        rr = w*r2.sqrt(); KK = w*K2; RR = w*R2.sqrt()
        v = [float(z) for z in (lhs, Ph, rr, KK, RR)]
        ok = v[0] <= vals[0]*(1+1e-12) and v[1] >= vals[1]*(1-1e-12) and v[2] <= vals[2]*(1+1e-12) and v[3] <= vals[3]*(1+1e-12) and v[4] <= vals[4]*(1+1e-12)
        res.append((ok, x, j, v[0]/vals[0], vals[1]/v[1], v[2]/vals[2], v[3]/max(vals[3], 1e-300), v[4]/vals[4], v[0]/(N*v[1])))
    return res
if __name__ == '__main__':
    acc = accepted(1, 0, (1, 2))
    jobs = []
    for s, (B, r) in enumerate(acc):
        q = lambda z: (int(z.p), int(z.q))
        d = r[2]
        jobs.append(((q(B.x0), q(B.x1), q(B.j0), q(B.j1)), [float(r[0]), float(r[1]), float(d['r']), float(d['K02']), float(d['Riem'])], s))
    with Pool(8) as p: out = [z for L in p.map(job, jobs, chunksize=4) for z in L]
    print('boxes %d, points %d, violations %d' % (len(acc), len(out), sum(not z[0] for z in out)))
    print('largest quotient  true/bound: lhs %.4f, P %.4f, r %.4f, K0^2 %.4f, Riem %.4f;  largest true ratio loss/(N P) %.5f' % tuple(max(z[k] for z in out) for k in range(3, 9)))
    for z in out:
        if not z[0]: print(z)
    assert all(z[0] for z in out)
