"""The literal left side of (C1) (with the author's bound sqrt(17 S^2+4 B^2) of |Riem|_+) at sample points.
S, B are built from the definitions in 5.2: Frobenius norms, in a constant orthonormal frame, of first and second
coordinate derivatives (coordinates alpha,beta,phi,psi; x=cos alpha, j=sin^2 beta) of the spatial metric and of K.
Constant rescalings of the coordinates and of the metric only multiply the inequality by d_0^2/R_0^2, so they are
omitted.  Also tests (5.5): |Riem|_+^2 <= 17 S^2+4 B^2.   Sampling, not a proof."""
import sys, random
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from multiprocessing import Pool
from rig import *
from data import *
from tay import Ring, Jet
from psmetric import raw_metric, params
from adm_point import point_quantities

def SB(x, j, t):
    p = params(t, lambda f: f.sqrt())
    R = Ring(2, 2)
    a = 1-x*x; s = a.sqrt(); b = 1-j
    z = arb(0)
    # jets in (alpha,beta): order (0,0),(1,0),(0,1),(2,0),(1,1),(0,2)
    X = Jet(R, [x, -s, z, -x/2, z, z])
    J = Jet(R, [j, z, 2*(j*b).sqrt(), z, z, 1-2*j])
    G, gxx, gyy = raw_metric(X, -1-J*p['c'], p['la'], p['nu'], p['sqnu'], p['k'], p['C'])
    gaa = gxx*(1-X*X); gbb = gyy*(J*(1-J))*(4*p['c']**2)
    f = [[G[1][1], G[1][2]], [G[1][2], G[2][2]]]
    det = f[0][0]*f[1][1]-f[0][1]*f[0][1]
    idet = det.inv()
    fi = [[f[1][1]*idet, -(f[0][1]*idet)], [-(f[0][1]*idet), f[0][0]*idet]]
    om = [-(fi[A][0]*G[0][1]+fi[A][1]*G[0][2]) for A in (0, 1)]
    L2 = -(G[0][0]-(f[0][0]*om[0]*om[0]+f[0][1]*om[0]*om[1]*2+f[1][1]*om[1]*om[1]))
    L = L2.sqrt()
    # spatial metric as 4x4 block; inverse at the point
    gu = [1/gaa.c[0], 1/gbb.c[0]]
    F = [[fi[A][B].c[0] for B in (0, 1)] for A in (0, 1)]
    def nf(M):      # |M_AB|^2 with f^{-1}
        return sum((F[A][C]*F[B][D]*M[A][B]*M[C][D] for A in (0, 1) for B in (0, 1) for C in (0, 1) for D in (0, 1)), arb(0))
    D1 = D2 = arb(0)
    for i in (0, 1):
        D1 = D1+gu[i]*(sq(gaa.diff(i).c[0]*gu[0])+sq(gbb.diff(i).c[0]*gu[1])+nf([[f[A][B].diff(i).c[0] for B in (0, 1)] for A in (0, 1)]))
        for k in (0, 1):
            dd = lambda q: q.diff(i).diff(k).c[0]
            D2 = D2+gu[i]*gu[k]*(sq(dd(gaa)*gu[0])+sq(dd(gbb)*gu[1])+nf([[dd(f[A][B]) for B in (0, 1)] for A in (0, 1)]))
    iL = (L.trunc(1)).inv()
    K = [[(f[A][0].trunc(1)*om[0].diff(i)+f[A][1].trunc(1)*om[1].diff(i))*iL*arb(0.5) for A in (0, 1)] for i in (0, 1)]
    nv = lambda v: sum((F[A][B]*v[A]*v[B] for A in (0, 1) for B in (0, 1)), arb(0))
    KK = 2*sum((gu[i]*nv([K[i][A].c[0] for A in (0, 1)]) for i in (0, 1)), arb(0))
    K1 = 2*sum((gu[i]*gu[k]*nv([K[i][A].diff(k).c[0] for A in (0, 1)]) for i in (0, 1) for k in (0, 1)), arb(0))
    D1, D2, Kn, K1 = D1.sqrt(), D2.sqrt(), KK.sqrt(), K1.sqrt()
    Gn = arb(1.5)*D1
    S = 2*D2+2*Gn*Gn+2*KK
    B = 2*(K1+2*Gn*Kn)
    return S, B, KK/2

def job(args):
    x, j, sg = args
    ctx.dps = 60
    t = (tstar()-arb(sg)/N).mid()
    x, j = arb(x), arb(j)
    S, B, K0 = SB(x, j, t)
    P, r2, K2, R2, _ = point_quantities(x, j, t)
    bound = (17*S*S+4*B*B).sqrt()
    lhs = 4*r2.sqrt()+(12*K2+2*bound)/N
    lhs0 = 4*r2.sqrt()+(12*K2+2*R2.sqrt())/N
    return float(x), float(j), sg, float(lhs/(N*P)), float(lhs0/(N*P)), float(R2.sqrt()/bound), float(abs(K0/K2-1))
if __name__ == '__main__':
    random.seed(4)
    pts = []
    l1, l2 = .18*F33, .30*F44
    for _ in range(6000): pts.append((random.uniform(-1, 1), random.uniform(0, 1), random.uniform(0, .57)))
    for _ in range(3000):   # near D
        pts.append((XC+random.uniform(-2, 2)*l1, JC+random.uniform(-2, 2)*l2, random.uniform(0, .57)))
    for _ in range(2000):   # on the boundary of D
        u, v = random.uniform(-1, 1), random.choice((-1, 1))
        x, j = (u, v) if random.random() < .5 else (v, u)
        pts.append((XC+x*l1, JC+j*l2, random.choice((0., .57))))
    for _ in range(3000):   # near the edges
        e = 10**random.uniform(-6, -1); k = random.randrange(4)
        x, j = random.uniform(-1, 1), random.uniform(0, 1)
        if k == 0: x = -1+e
        elif k == 1: x = 1-e
        elif k == 2: j = e
        else: j = 1-e
        if random.random() < .4:
            e = 10**random.uniform(-6, -1)
            if k < 2: j = random.choice((e, 1-e))
            else: x = random.choice((-1+e, 1-e))
        pts.append((x, j, random.uniform(0, .57)))
    pts = [p for p in pts if -1 < p[0] < 1 and 0 < p[1] < 1 and max(abs(p[0]-XC)/l1, abs(p[1]-JC)/l2) >= .999999]
    with Pool(8) as pool: out = pool.map(job, pts, chunksize=32)
    a = max(out, key=lambda z: z[3]); b = max(out, key=lambda z: z[4]); c = max(out, key=lambda z: z[5]); d = max(z[6] for z in out)
    print('%d points with s_D>=0.999999' % len(out))
    print('largest literal (C1) quotient LHS/(N P_t): %.5f at x=%.5f j=%.5f sigma=%.3f   (must be < 0.5)' % (a[3], *a[:3]))
    print('largest quotient with the true |Riem|_+ : %.5f at x=%.5f j=%.5f sigma=%.3f' % (b[4], *b[:3]))
    print('largest |Riem|_+/sqrt(17S^2+4B^2): %.5f at x=%.6f j=%.6f (must be <= 1);  K_0^2 by (5.2) against brute force: relative deviation <= %.1e' % (c[5], c[0], c[1], d))
    assert a[3] < .5 and c[5] <= 1 and d < 1e-6
