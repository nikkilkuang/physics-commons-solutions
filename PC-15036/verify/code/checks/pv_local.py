"""Brute-force test of the last step C = C^Killing + A/2 with a manifestly covariant Pauli-Villars mass regulator.

For a regulator of mass mu the coefficient of (GM)^3 T^2 ln R in Tr log(-Box - Q + mu^2) at fixed Killing frequency xi is L(y)/kappa with kappa^2 = xi^2+mu^2,
y = xi^2/kappa^2.  Covariant regularisation of the massless field (sum of the signs of all fields = 0) requires

        int_0^oo dxi L(y)/kappa = (1/2) int_0^1 dy y^(-1/2) (1-y)^(-1) L(y) = -A/2 ,      and  L(1) = 0 .

L is computed here from the matrix-valued differential operator itself: the exact D=4 vacuum metric (order (GM)^3, second order in the tide) is Taylor expanded about a point
at r=1 in Cartesian coordinates, and the diagonal kernel of sum_n (-1)^(n+1) (Delta V)^n / n is evaluated in momentum space (pv_local.c), n<=5.  All integrals (momentum radius and
direction, direction of the point relative to the tide, y) are done with Gauss rules that are exact for the polynomials that occur.
No heat-kernel coefficient, conformal anomaly or optical metric enters.

usage:  python3 pv_local.py E|B 0|1/2|1|2 [nworkers] [n_radial] [extra]      (spin; 1/2 = Weyl fermion = -(1/2) x 4-component spinor with -Dslash^2,
        spin 1 = covector - 2 scalars, spin 2 = symmetric tensor - 2 covectors)
The kernel pv_local.c is compiled on first use (ckernel.py; a ready-made library can be given in env PV_LIB).
Magnetic numbers are printed per unit of the EUCLIDEAN invariant, which is -B^2; solution.md quotes them per B^2 (opposite sign).
"""
import sys, os, ctypes, time
import numpy as np
from numpy.polynomial.legendre import leggauss
from multiprocessing import Pool

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import ckernel; lib = ctypes.CDLL(ckernel.get('pv_local'))
NM, NQ = 35, 12
_m = (ctypes.c_int * (3 * NM))(); lib.monomials(_m)
EX = [tuple(_m[3 * i:3 * i + 3]) for i in range(NM)]; IX = {e: i for i, e in enumerate(EX)}
TM = np.zeros((NM, NM, NM)); TQ = np.zeros((NQ, NQ, NQ)); DY = np.zeros((3, NM, NM))
for i, a in enumerate(EX):
    for j, b in enumerate(EX):
        c = tuple(x + y for x, y in zip(a, b))
        if c in IX: TM[i, j, IX[c]] = 1
    for j in range(3):
        if a[j]: e = list(a); e[j] -= 1; DY[j, i, IX[tuple(e)]] = a[j]
for p in range(NQ):
    for q in range(NQ):
        if p // 3 + q // 3 <= 3 and p % 3 + q % 3 <= 2: TQ[p, q, 3 * (p // 3 + q // 3) + p % 3 + q % 3] = 1
_pm = [(i, j, k) for i, j, k in zip(*np.nonzero(TM))]; _pq = [(i, j, k) for i, j, k in zip(*np.nonzero(TQ))]

def mul(a, b, sub=None):
    """product of ring elements (last two axes = (M,q) order, y-monomial); sub = einsum prescription for the leading axes"""
    if sub is None: sub = ',->'
    l, r = sub.split('->'); l1, l2 = l.split(',')
    X = np.einsum(a, list(range(100 - 100, a.ndim)), list(range(a.ndim))) if False else a
    t = np.einsum(l1 + 'PI,PQR,IJK->' + l1 + 'QRJK', a, TQ, TM, optimize=True)
    return np.einsum(l1 + 'QRJK,' + l2 + 'QJ->' + r + 'RK', t, b, optimize=True)

def const(c): x = np.zeros((NQ, NM)); x[0, 0] = c; return x
def d(a, j): return np.einsum('...I,IK->...K', a, DY[j]) if j >= 0 else np.zeros_like(a)          # j = -1 : tau

def background(kind, x0):
    Y = [const(x0[j]) for j in range(3)]
    for j in range(3): e = [0, 0, 0]; e[j] = 1; Y[j][0, IX[tuple(e)]] = 1
    r2 = sum(mul(y, y) for y in Y); u = r2 - const(1.0)
    def powr(al):            # (1+u)^al
        s, t, c = const(1.0), const(1.0), 1.0
        for k in range(1, 5): t = mul(t, u); c *= (al - k + 1) / k; s = s + c * t
        return s
    r, ri = powr(0.5), powr(-0.5); M = np.zeros((NQ, NM)); M[3, 0] = 1; q = np.zeros((NQ, NM)); q[1, 0] = 1
    one = const(1.0); Mr = mul(M, ri); f = one - 2 * Mr; fi = one + 2 * Mr + 4 * mul(Mr, Mr) + 8 * mul(Mr, mul(Mr, Mr))
    def P(*fs):
        z = one
        for g in fs: z = mul(z, g)
        return z
    n = [mul(y, ri) for y in Y]; q2 = mul(q, q); M2 = mul(M, M); M3 = mul(M2, M); r3 = mul(r2, r)
    def exp2(A): return one + 2 * A + 2 * mul(A, A)
    g = np.zeros((4, 4, NQ, NM))
    if kind == 'E':
        Y2 = (3 * mul(n[2], n[2]) - one) / np.sqrt(6.0); r2f = r2 - 2 * mul(M, r)
        A = 0.5 * P(q, r2f, Y2) + mul(q2, 8 * mul(M3, r) - 6 * mul(M2, r2) + 3 * mul(M, r3)) / 30
        B = -0.5 * P(q, r2f, Y2) + mul(q2, -8 * mul(M3, r) - 6 * mul(M2, r2) + 5 * mul(M, r3) + mul(r2, r2)) / 30
        C = -0.5 * P(q, r2 - 2 * M2, Y2)
        N2, Gr, Ga = mul(f, exp2(A)), mul(fi, exp2(B)), exp2(C); a = [0 * one] * 3; T2 = 1.0
    else:
        A2 = mul(r3, r - 2 * M) / 20
        N2, Gr, Ga = mul(f, one + 2 * mul(q2, A2)), mul(fi, one + 6 * mul(q2, A2)), one
        a = [-P(q, Y[2], Y[1]), P(q, Y[2], Y[0]), 0 * one]; T2 = 1.5
    g[0, 0] = N2
    for i in range(3):
        g[0, i + 1] = g[i + 1, 0] = mul(N2, a[i])
        for j in range(3): g[i + 1, j + 1] = mul(Gr - Ga, mul(n[i], n[j])) + (Ga if i == j else 0) + mul(N2, mul(a[i], a[j]))
    return g, T2

def geometry(g):
    I4 = np.zeros_like(g)
    for m in range(4): I4[m, m, 0, 0] = 1
    N = g - I4; gi, t = I4.copy(), I4.copy()
    for k in range(5): t = -mul(t, N, 'ab,bc->ac'); gi = gi + t
    dg = np.stack([d(g, j) for j in (-1, 0, 1, 2)])                      # dg[c,a,b]
    low = 0.5 * (np.einsum('msn...->smn...', dg) + np.einsum('nsm...->smn...', dg) - dg)      # Gamma_{s,mn}
    Ga = mul(gi, low, 'ls,smn->lmn')
    dG = np.stack([d(Ga, j) for j in (-1, 0, 1, 2)])                    # dG[c,a,b,d] = d_c Gamma^a_bd
    GG = mul(Ga, Ga, 'ace,ebd->abcd')
    R = np.einsum('cabd...->abcd...', dG) - np.einsum('dabc...->abcd...', dG) + GG - np.einsum('abdc...->abcd...', GG)
    return gi, Ga, R

def bundle(kind, g, gi, Ga, R):
    """connection matrices Gamma_mu (rank n) and Q"""
    if kind == 'scalar': return np.zeros((4, 1, 1, NQ, NM)), np.zeros((1, 1, NQ, NM))
    if kind == 'spinor': return spin_connection(g, Ga), np.zeros((8, 8, NQ, NM))      # -Dslash^2 = -Box + R/4 , R = 0
    G1 = -np.einsum('bma...->mab...', Ga)                                  # (D_m v)_a = d_m v_a + (G1_m)_a^b v_b
    if kind == 'vector': return G1, np.zeros((4, 4, NQ, NM))
    prs = [(a, b) for a in range(4) for b in range(a, 4)]; Gm = np.zeros((4, 10, 10, NQ, NM)); Q = np.zeros((10, 10, NQ, NM))
    Rl = mul(g, R, 'ae,ebcd->abcd'); Rm = mul(mul(Rl, gi, 'acbd,ce->aebd'), gi, 'aebd,df->aebf')        # R_a^e_b^f
    for A, (a, b) in enumerate(prs):
        for c in range(4):
            for e in range(4):
                Bi = prs.index((min(c, e), max(c, e)))
                if b == e: Gm[:, A, Bi] += G1[:, a, c]
                if a == c: Gm[:, A, Bi] += G1[:, b, e]
                Q[A, Bi] += 2 * Rm[a, c, b, e]
    return Gm, Q

def gammas():
    """Euclidean gamma matrices as real 8x8 matrices (complex 4x4 matrix R + iI -> [[R,-I],[I,R]])"""
    sx, sy, sz, one = np.array([[0,1],[1,0]], complex), np.array([[0,-1j],[1j,0]]), np.array([[1,0],[0,-1]], complex), np.eye(2)
    G = [np.kron(sx, one)]+[np.kron(sy, s) for s in (sx, sy, sz)]; return [np.block([[z.real, -z.imag], [z.imag, z.real]]) for z in G]
def spin_connection(g, Ga):
    """(1/4) om_{m,ab} gamma^a gamma^b with the symmetric vierbein e = g^(1/2)"""
    I4 = np.zeros_like(g)
    for m in range(4): I4[m, m, 0, 0] = 1
    N = g-I4; e, ei, t = I4.copy(), I4.copy(), I4.copy(); c = ci = 1.0
    for k in range(1, 6): t = mul(t, N, 'ab,bc->ac'); c *= (0.5-k+1)/k; ci *= (-0.5-k+1)/k; e = e+c*t; ei = ei+ci*t
    de = np.stack([d(e, j) for j in (-1, 0, 1, 2)])                     # de[m,b,n]
    nab = de-mul(Ga, e, 'lmn,bl->mbn'); om = mul(ei, nab, 'an,mbn->mab')      # om_{m,ab} = e_a^n (d_m e_{bn} - Gamma^l_{mn} e_{bl})
    assert np.abs(om+np.swapaxes(om, 1, 2))[..., [i for i in range(NM) if sum(EX[i]) <= 3]].max() < 1e-9
    G = gammas(); out = np.zeros((4, 8, 8, NQ, NM))
    for a in range(4):
        for b in range(4):
            if a != b: out += 0.25*np.einsum('m...,xy->mxy...', om[:, a, b], G[a] @ G[b])
    return out

def operator(gi, Ga, Gm, Q):
    n = Gm.shape[1]; tr = mul(gi, Ga, 'mn,lmn->l'); up = mul(gi, Gm, 'mn,nac->mac'); B = 2 * up
    for l in range(4):
        for a in range(n): B[l, a, a] -= tr[l]
    dGm = np.stack([d(Gm, j) for j in (-1, 0, 1, 2)])
    C = mul(gi, dGm, 'mn,mnac->ac') + mul(up, Gm, 'mae,mec->ac') - mul(tr, Gm, 'l,lac->ac') + Q
    return B, C

def jacobi(N, a, b):
    """Gauss rule for int_0^1 dt t^b (1-t)^a"""
    k = np.arange(N, dtype=float); s = 2 * k + a + b
    with np.errstate(all='ignore'): al = np.where(np.abs(s * (s + 2)) < 1e-14, (b - a) / (a + b + 2), (b * b - a * a) / (s * (s + 2)))
    al[0] = (b - a) / (a + b + 2); k = np.arange(1, N, dtype=float); s = 2 * k + a + b
    be = 4 * k * (k + a) * (k + b) * (k + a + b) / (s * s * (s + 1) * (s - 1))
    if N > 1: be[0] = 4 * (1 + a) * (1 + b) / ((2 + a + b) ** 2 * (3 + a + b))
    w, v = np.linalg.eigh(np.diag(al) + np.diag(np.sqrt(be), 1) + np.diag(np.sqrt(be), -1))
    from math import gamma
    return (1 + w) / 2, v[0] ** 2 * gamma(a + 1) * gamma(b + 1) / gamma(a + b + 2)

def nodes(nr, nth=8, nph=16):
    t, wt = jacobi(nr, -0.5, 0.5); c, wc = leggauss(nth); K, W = [], []          # polar axis = y; reflection k_y -> -k_y and k -> -k used
    for ti, wi in zip(t, wt):
        k = np.sqrt(ti / (1 - ti))
        for ci, wci in zip(c, wc):
            if ci < 0: continue
            for ip in range(nph // 2):
                ph = 2 * np.pi * (ip + 0.3) / nph; s = np.sqrt(1 - ci * ci)
                K.append((k * s * np.cos(ph), k * ci, k * s * np.sin(ph)))
                W.append(0.5 * wi * (1 - ti) ** -2 * 2 * wci * 2 * 2 * np.pi / nph / (2 * np.pi) ** 3)      # d^3k/(2pi)^3 ; k^2 dk = (1/2) t^(1/2)(1-t)^(-5/2) dt
    return np.array(K), np.array(W)

dp = ctypes.POINTER(ctypes.c_double)
def job(a):
    kind, bun, x0, y, nr, part, nparts = a; g, T2 = background(kind, x0); gi, Ga, R = geometry(g); Gm, Q = bundle(bun, g, gi, Ga, R); B, C = operator(gi, Ga, Gm, Q)
    xi = np.sqrt(y); n = Gm.shape[1]; P = np.zeros((10, NQ, NM)); P[0] = (gi[0, 0] - const(1.0)) * xi ** 2; k = 4
    for j in range(3): P[1 + j] = 2 * gi[0, 1 + j] * xi
    for i in range(3):
        for j in range(i, 3): P[k] = gi[i + 1, j + 1] * (1 if i == j else 2) - (const(1.0) if i == j else 0); k += 1
    K, W = nodes(nr); K, W = K[part::nparts], W[part::nparts]; out = np.zeros(2 * NQ); Bs, B0, C = (np.ascontiguousarray(z) for z in (B[1:], B[0], C))
    K, W = np.ascontiguousarray(K), np.ascontiguousarray(W)
    lib.density(n, P.ctypes.data_as(dp), Bs.ctypes.data_as(dp), B0.ctypes.data_as(dp), C.ctypes.data_as(dp), ctypes.c_double(xi), K.ctypes.data_as(dp), W.ctypes.data_as(dp), len(W), out.ctypes.data_as(dp))
    return out[2 * 11] / T2

if __name__ == '__main__':
    os.environ['OMP_NUM_THREADS'] = '1'
    kind, s = sys.argv[1], (0.5 if sys.argv[2] == '1/2' else int(sys.argv[2])); nw = int(sys.argv[3]) if len(sys.argv) > 3 else 6; nr = int(sys.argv[4]) if len(sys.argv) > 4 else 4
    extra = 'extra' in sys.argv; t0 = time.time()
    # background check: Ricci tensor (first order in q: pointwise; second order: angular average)
    c3, w3 = leggauss(3); pts = [((np.sqrt(1 - c * c), 0.0, c), w / 2) for c, w in zip(c3, w3)]
    av = np.zeros((3, NQ)); mx = 0
    for x0, w in pts:
        g, T2 = background(kind, x0); gi, Ga, R = geometry(g); Ric = np.einsum('abad...->bd...', R)[:, :, :, 0]; mx = max(mx, np.abs(Ric[:, :, [k for k in range(NQ) if k % 3 < 2]]).max())
        nn = np.array(x0); av += w * np.stack([Ric[0, 0], np.einsum('i,j,ij...->...', nn, nn, Ric[1:, 1:]), np.einsum('ii...->...', Ric[1:, 1:])])
    print('background: max |Ricci| at order q^0,q^1: %.1e ; angular averages of R_tautau, R_nn, R_ii at order q^2: max %.1e' % (mx, np.abs(av[:, [2, 5, 8, 11]]).max()))
    ty, wy = jacobi(3, 0.0, -0.5); ys = [(t, 0.5 * w / (1 - t)) for t, w in zip(ty, wy)] + [(1.0, 0.0)] + ([(0.3, 0.0)] if extra else [])
    np_ = {'scalar': 1, 'vector': 2, 'tensor': 8, 'spinor': 8}; res = {}
    bl = {0: [('scalar', 1)], 0.5: [('spinor', -0.25)], 1: [('vector', 1), ('scalar', -2)], 2: [('tensor', 1), ('vector', -2)]}[s]
    jobs = [(kind, b, x0, y, nr, p, np_[b]) for b, _ in bl for x0, w in pts if x0[2] >= -1e-12 for y, _w in ys for p in range(np_[b])]
    with Pool(nw) as pool: vals = pool.map(job, jobs, chunksize=1)
    L = {}
    for jb, v in zip(jobs, vals):
        w = sum(w for x0, w in pts if abs(abs(x0[2]) - abs(jb[2][2])) < 1e-12); L[jb[1], jb[3]] = L.get((jb[1], jb[3]), 0) + 4 * np.pi * w * v
    A = {'E': {0: -14 / 225, 0.5: -49 / 450, 1: -28 / 225, 2: -3388 / 225}, 'B': {0: 0.0, 0.5: -1 / 30, 1: 0.0, 2: -32 / 15}}[kind][s]            # per Euclidean T^2 (= E^2 or -B^2)
    tot = sum(c * w * L[b, y] for b, c in bl for y, w in ys)
    print('L(y):', {(b, round(y, 4)): round(float(v), 9) for (b, y), v in L.items()})
    print('%s spin %s%s:  L(1) = %.3e   int dxi L/kappa = %.10f   required -A/2 = %.10f   difference %.1e   [%.0f s]' % (kind, s, ' (per Euclidean tide^2 = -B^2)' if kind == 'B' else '', sum(c * L[b, 1.0] for b, c in bl), tot, -A / 2, tot + A / 2, time.time() - t0))
