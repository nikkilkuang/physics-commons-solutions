"""Independent evaluation of the table in 6.4 (4).
Input: only the authors' coefficients (json: p, l, eta; l is taken as the binary double used there, 17/10 is rounded).  Everything else is my own code: field built from the
parabolas y=0, y=x^2-3x, y=2x^2-10x+10 with residues l; Taylor integration with python-flint (260 bits), re-centred at every
step; separatrices started at distance 1e-34 from the saddle on the eigenvector (error 1e-68).
Checked: (1) the five connections E, E1..E4 close up, along the routes (4.2), (4.3);
         (2) distances of the separatrices of I and I' from E at the sections S2->I' and I'->I.
usage: python3 e6_hidden_pair.py file.json"""
import sys, json, time
from flint import arb, arb_series, ctx
PREC, N = 260, 60
ctx.prec = PREC; ctx.cap = N+1
t0 = time.time()
D = json.load(open(sys.argv[1]))
p = [arb(a).mid() for a in D['p']]; l = [arb(float(a)) for a in D['l']]; eta = D['eta']
g = [[arb(0)]*3, [arb(0), arb(-3), arb(1)], [arb(10), arb(-10), arb(2)]]            # parabolas y=g_i(x), coefficients of 1,x,x^2

def pm(A, B):
    R = [arb(0)]*(len(A)+len(B)-1)
    for i, a in enumerate(A):
        for j, b in enumerate(B): R[i+j] = R[i+j]+a*b
    return R
def pa(A, B):
    n = max(len(A), len(B))
    return [(A[i] if i < len(A) else arb(0))+(B[i] if i < len(B) else arb(0)) for i in range(n)]
def sc(f, A): return [f*a for a in A]

# P = sum_i l_i prod_{j!=i}(y-g_j), Q = sum_i l_i g_i' prod_{j!=i}(y-g_j) + perturbation; stored as [coefficient of y^0, y^1, y^2]
P = [[arb(0)] for _ in range(3)]; Q = [[arb(0)] for _ in range(3)]
for i in range(3):
    j, k = [m for m in range(3) if m != i]
    part = [pm(g[j], g[k]), sc(arb(-1), pa(g[j], g[k])), [arb(1)]]
    for b in range(3):
        P[b] = pa(P[b], sc(l[i], part[b])); Q[b] = pa(Q[b], sc(l[i], pm(part[b], [g[i][1], 2*g[i][2]])))
Q[0] = pa(Q[0], p[0:5]); Q[1] = pa(Q[1], p[5:8]); Q[2] = pa(Q[2], [p[8]])            # 1,x,..,x^4 | y,xy,x^2y | y^2

def shift(A, x0):
    A = list(A); n = len(A)
    for i in range(n):
        for j in range(n-2, i-1, -1): A[j] = A[j]+x0*A[j+1]
    return A
def local(F, x0, y0):
    f0, f1, f2 = [shift(A, x0) for A in F]
    return [pa(pa(f0, sc(y0, f1)), sc(y0*y0, f2)), pa(f1, sc(2*y0, f2)), f2]
def horner(L, u):
    s = arb_series([L[-1]])
    for a in reversed(L[:-1]): s = s*u+a
    return s
def ev(F, x, y):
    v = arb(0)
    for A in reversed(F):
        s = arb(0)
        for a in reversed(A): s = s*x+a
        v = v*y+s
    return v
TOL = arb(2)**(-PREC+15)
def taylor(x0, y0, sg):
    LP, LQ = local(P, x0, y0), local(Q, x0, y0)
    u = v = arb_series([0])
    for k in range(1, N+1):
        ctx.cap = k
        f = horner(LP[0], u)+(horner(LP[1], u)+horner(LP[2], u)*v)*v
        h = horner(LQ[0], u)+(horner(LQ[1], u)+horner(LQ[2], u)*v)*v
        ctx.cap = k+1
        u, v = (f*sg).integral(), (h*sg).integral()
    ctx.cap = N+1
    U = [u[i].mid() for i in range(N+1)]; V = [v[i].mid() for i in range(N+1)]
    hs = []
    for n in (N, N-1):
        m = max(float(abs(U[n]).log()) if U[n] != 0 else -1e4, float(abs(V[n]).log()) if V[n] != 0 else -1e4)
        hs.append(float(((TOL.log()-m)/n).exp()))
    return U, V, arb(min(hs+[4.0]))
def val(A, t):
    s = arb(0)
    for a in reversed(A): s = (s*t+a).mid()
    return s

s5 = arb(5).sqrt()
X0 = {'M': arb(0), 'S1': (5-s5)/2, 'I': arb(2), "I'": arb(3), 'S2': (5+s5)/2, "M'": arb(5)}
PAR = {'M': 0, 'S1': 0, 'I': 1, "I'": 0, 'S2': 0, "M'": 1}
def jac(x, y):
    e = arb(10)**-3
    LP, LQ = local(P, x, y), local(Q, x, y)
    return LP[0][1], LP[1][0], LQ[0][1], LQ[1][0]
SAD = {}
for v in X0:
    x = X0[v].mid(); gg = g[PAR[v]]; y = (gg[0]+gg[1]*x+gg[2]*x*x).mid()
    for _ in range(40):
        a, b = ev(P, x, y), ev(Q, x, y); A, B, C, E_ = jac(x, y); det = A*E_-B*C
        dx, dy = (E_*a-B*b)/det, (A*b-C*a)/det
        x, y = (x-dx).mid(), (y-dy).mid()
        if float(abs(dx).mid())+float(abs(dy).mid()) < 1e-74: break
    A, B, C, E_ = [w.mid() for w in jac(x, y)]; T = (A+E_)/2; R = (T*T-(A*E_-B*C)).sqrt()
    assert float((A*E_-B*C).mid()) < 0
    SAD[v] = (x, y, A, B, (T-R).mid(), (T+R).mid())
# sections: vertical segments in the middle of the arrows (names: start>end), on the parabola of the arrow
EDGES = {'S1>M': 0, "S1>I'": 0, "S2>I'": 0, 'M>I': 1, "I'>I": 1, "I'>M'": 1, 'I>S1': 2, 'I>S2': 2, "M'>S2": 2}
SEC = {}
for e, i in EDGES.items():
    a, b = e.split('>'); xm = ((X0[a]+X0[b])/2).mid()
    ys = [float((h[0]+h[1]*xm+h[2]*xm*xm).mid()) for h in g]
    w = min(abs(ys[k]-ys[i]) for k in range(3) if k != i)/2
    SEC[e] = (xm, ys[i]-w, ys[i]+w)
def run(x, y, sg, nhits, stop=None, maxsteps=6000):
    """follow the orbit, list its crossings with the sections: (name, y)"""
    out = []; n = 0
    while len(out) < nhits and n < maxsteps:
        U, V, h = taylor(x, y, sg); n += 1
        x1, y1 = (x+val(U, h)).mid(), (y+val(V, h)).mid(); hits = []
        for e, (xs, lo, hi) in SEC.items():
            if (float((x-xs).mid()) < 0) != (float((x1-xs).mid()) < 0):
                a, b = arb(0), h; sa = (x-xs) < 0; t = ((xs-x)/(x1-x)*h).mid()
                dU = [k*U[k] for k in range(1, N+1)]
                for _ in range(300):
                    f = (x+val(U, t)-xs).mid()
                    if (f < 0) == sa: a = t
                    else: b = t
                    q = val(dU, t); tn = (t-f/q).mid() if q != 0 else ((a+b)/2).mid()
                    if not (a <= tn and tn <= b): tn = ((a+b)/2).mid()
                    if abs(float((tn-t).mid())) < 1e-74: t = tn; break
                    t = tn
                yy = (y+val(V, t)).mid()
                if lo < float(yy) < hi: hits.append((float(t), e, yy))
        for _, e, yy in sorted(hits):
            out.append((e, yy))
        x, y = x1, y1
        if abs(float(x)) > 40 or abs(float(y)) > 900: out.append(('exit', y)); break
    return out[:nhits]
def sep(v, kind, xdir, nhits):
    x, y, A, B, m, q = SAD[v]; mu = q if kind == 'u' else m
    s = (mu-A)/B; d = arb(10)**-34*xdir
    return run((x+d).mid(), (y+s*d).mid(), 1 if kind == 'u' else -1, nhits)
ln = lambda a: '0' if a == 0 else '%.1f' % float(-abs(a).log())
def job(t):
    return [(e, yy.str(85, radius=False)) for e, yy in sep(*t)]
if __name__ == '__main__':
    import multiprocessing as mp
    print(sys.argv[1].split('/')[-1], 'l =', D['l'], 'eta =', eta)
    print('  exponents:', '  '.join('%s %.4f' % (v, float(-SAD[v][4]/SAD[v][5])) for v in SAD))
    nh = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    routes = {'E': ('S2', -1, ["S2>I'", "I'>I", 'I>S1'], ('S1', 1)), 'E1': ('S1', -1, ['S1>M'], ('M', 1)),
              'E2': ('M', 1, ['M>I', 'I>S2'], ('S2', -1)), 'E3': ('S1', 1, ["S1>I'", "I'>M'"], ("M'", -1)), 'E4': ("M'", -1, ["M'>S2"], ('S2', 1))}
    follow = (("w    (I, towards S1)      ", ('I', 'u', -1, nh)), ("w_2  (I, towards S2)      ", ('I', 'u', 1, nh)),
              ("w'   (I', backwards to S2)", ("I'", 's', 1, nh)), ("w'_2 (I', backwards to S1)", ("I'", 's', -1, nh)))
    tasks = [f[1] for f in follow]
    for nm, (a, dr, rt, (b, db)) in routes.items(): tasks += [(a, 'u', dr, len(rt)), (b, 's', db, 1)]
    # own target distances: x_1=e^{-eta/l1} on S2>I', x_2=e^{-eta/l2} on I'>I, y_1=e^{-eta/(2 l2)} on M>I, z_1=e^{-eta/(2 l1)} on S1>I'
    tasks += [("I'", 's', 1, 1), ('I', 's', 1, 1), ('I', 's', -1, 1), ("I'", 's', -1, 1)]
    with mp.Pool(4) as pool: res = pool.map(job, tasks, chunksize=1)
    res = [[(e, arb(y).mid()) for e, y in r] for r in res]
    ref = {}; k = 4
    for nm, (a, dr, rt, (b, db)) in routes.items():
        o, i = res[k], res[k+1]; k += 2
        assert [q[0] for q in o] == rt and i[0][0] == rt[-1], (nm, o, i)
        r = abs(o[-1][1]-i[0][1]).mid(); ref[nm] = dict(o)
        print('  %-2s route %s, closes up to 10^%.1f' % (nm, ' '.join(rt), float(r.log())/2.302585093))
    for (nm, e, lv, j) in (('E', "S2>I'", 1, 0), ('E', "I'>I", 1, 1), ('E2', 'M>I', 2, 1), ('E3', "S1>I'", 2, 0)):
        o = res[k]; k += 1; assert o[0][0] == e, (nm, e, o)
        dist = abs(ref[nm][e]-o[0][1]).mid(); want = (-arb(eta)/lv/l[j]).exp().mid()
        print('  %-2s on %-5s distance from the separatrix of the hidden saddle e^-%.4f, prescribed e^-%.4f, difference 10^%.1f' % (
            nm, e, float(-dist.log()), float(-want.log()), float(abs(dist-want).mid().log())/2.302585093))
    for (tag, _), o in zip(follow, res):
        s = []
        for e, yy in o:
            c = min(((float(abs(yy-r[e]).mid()), nm, (yy-r[e]).mid()) for nm, r in ref.items() if e in r), default=None)
            s.append(e+(':'+c[1]+('+' if c[2] > 0 else '-')+'e^-'+ln(c[2]) if c else ''))
        print('  '+tag, ' '.join(s))
    print('  (%.0f s)' % (time.time()-t0))
