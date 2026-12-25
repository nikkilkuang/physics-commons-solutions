"""Which choices at r = 0 matter for the total?   usage: pwchoices.py E|B [R] [workers]
The system (12), N(W_g) in W and F(W) in W_g, is solved with terms local on the worldline plus the exchange of the position z of the mass (J = 1, parity -).  This script changes the solution in several ways
and evaluates the change of  sum_J (ln det fields - 2 ln det ghosts) + ln det v  at order M^3 T^2, in units of C^Killing, at one radius R (accuracy about exp(-2R)):
 (1) the member of the family whose non-local part at order M is symmetric: it is exactly V V^T, the exchange of one coordinate;
 (2) all free parameters at once, for tide B restricted to the null space of the solvability conditions at higher order (the groups listed in pwbc.SKIP are not free one by one);
 (3) solutions even under time reversal: ln det v = 0 at order M^3 T^2, so the total does not need it;
 (4) other normalisation and other representatives of the solutions in det v;
 (5) arbitrary non-local terms for J = 1, parity -: (12) remains solvable, but the total changes. Locality (a point mass with no degree of freedom except z) is an input in addition to gauge invariance."""
import sys, re, random
from pwtest import *
from pwtest import _sector
import pwbc, pwdetv
class Seq:
    """prescribed coefficients of the free directions in place of random ones"""
    def __init__(self, v): self.v, self.i = [arb(x)*7 for x in v], 0
    def randint(self, a, b): x = self.v[self.i] if self.i < len(self.v) else arb(0); self.i += 1; return x
class BCv(BC):
    """BC that records the signed violation of every linear system (zero if it is solvable) ; even = True: only entries even under time reversal are unknowns"""
    even = False
    def linsolve(self, tag, nr, nc, mr, mc, maskK, maskG, eK0, G0, qK0, P0, RN, RF):
        if self.even:
            a, bb = [int(x) for x in re.match(r'\(M\^(\d),T\^(\d)\)', tag).groups()]; m = re.search(r'J=(\d) par=([+-]\d)(?: -> (\d))?', tag); J, par = int(m.group(1)), int(m.group(2)); j = int(m.group(3)) if m.group(3) else J; pj = par*self.tp if m.group(3) else par
            nt = lambda rank, c: 1 if c[0] == 'ti' or (rank == 1 and c[0] == 't') else 0; ch = lambda rank, x, p: [c for c in basis(rank, x) if parity(c) == p]
            ok = lambda rank, i, q: (a-2*bb-ch(rank, j, pj)[i][1]-ch(rank, J, par)[q][1]-1+nt(rank, ch(rank, j, pj)[i])+nt(rank, ch(rank, J, par)[q])+(bb if self.tide == 'B' else 0)) % 2 == 0
            mK, mG = maskK, maskG; maskK, maskG = (lambda i, q: mK(i, q) and ok(2, i, q)), (lambda i, q: mG(i, q) and ok(1, i, q))
        k, g = super().linsolve(tag, nr, nc, mr, mc, maskK, maskG, eK0, G0, qK0, P0, RN, RF)
        if nr and mc: self.viol += (RN-k*G0+(eK0*g if mr else mz(nr, mc))).entries()
        if mr and nc: self.viol += (RF-g*P0+(qK0*k if nr else mz(mr, nc))).entries() if mc else (RF+qK0*k).entries()
        return k, g
    def fresh(self, coef=None, tags=(), rnd=None):
        """solve again ; coef: coefficients of the free directions of the groups `tags`, all other free parameters 0 ; rnd: random coefficients for these groups"""
        self.k0, self.g0, self.k1, self.g1, self.k2, self.g2 = {}, {}, {}, {}, {}, {}; self.info, self.viol = [], []; self.rnd = random.Random(rnd) if rnd is not None else Seq(coef) if coef is not None else None; self.skip = [t for t in self.groups if t not in tags]; return self.solve_all()
class DetV2(DetV):
    """physical solutions normalised on the channels s2, L = J-2 or J-1"""
    def chan(self, J, par):
        ch, sD, x = super().chan(J, par); return ch, sD, [ch.index(('s2', J-2 if par == (-1)**J else J-1))] if J >= 2 else x
class DetV3(DetV):
    """trace instead of s2, L = J, among the solutions D"""
    def chan(self, J, par):
        ch, sD, x = super().chan(J, par); return ch, [ch.index(('ti', J+1)), ch.index(('tr', J)), ch.index(('s2', J+2))] if J >= 2 and par == (-1)**J else sD, x
def main(tide, R0, nw):
    ctx.prec = 900; t0 = time.time(); tp = 1 if tide == 'E' else -1; fac = 2/3*tp; JM = 5; Rs = [arb(R0)]; f_ = lambda x: float(x.mid()); T_ = lambda: '%.0fs' % (time.time()-t0)
    fn = os.environ.get('PWSECT')                            # optional: file that keeps the radial solutions for repeated runs
    if fn and os.path.exists(fn): E = pickle.load(open(fn, 'rb'))
    else:
        with ProcessPoolExecutor(nw) as ex: E = dict(ex.map(_sector, [(tide, r, J, p, R0, JM) for J in range(JM+2, -1, -1) for r in (2, 1) for p in (1, -1)]))
        if fn: pickle.dump(E, open(fn, 'wb'))
    b = BCv(tide, prec=900, nodes=20, log=False); b.groups = []; b.fresh(); nfree = {x[0]: x[3] for x in b.info if x[3]}; b.groups = list(nfree)
    def total():
        s = arb(0)
        for rank, k, c in ((2, (b.k0, b.k1, b.k2), 1), (1, (b.g0, b.g1, b.g2), -2)):
            D = compose(E, rank, *k, Rs, tp)
            for J in range(JM+1): s = s+c*pwreg.combine(D, J, tide, 1)['32'][0]*arb(R0)
        return s
    ldv = lambda cls=DetV: sum((x[1][3] for x in cls(b).lndet(3).values()), arb(0))
    s0, v0 = total(), ldv(); change = lambda: (f_(total()+ldv()-s0-v0)*fac, f_(ldv()-v0)*fac)
    print('tide %s, R = %d: total %s, ln det v %s ; groups of free parameters: %s   %s' % (tide, R0, (s0*fac).mid().str(16, radius=False), v0.mid().str(5, radius=False), nfree, T_()), flush=True)
    # (1) symmetric member at order M
    tag = '(M^1,T^0) J=1 par=-1'; ch = [c for c in basis(2, 1) if parity(c) == -1]; n = len(ch); wt = lambda k: [[f_(k[i, q])*(2*ch[i][1]+1) for q in range(n)] for i in range(n)]
    K = []
    for c in ([0, 0], [1, 0], [0, 1]): b.fresh(c, [tag]); K.append(wt(b.k0[1, -1][1]))
    eq = [(i, q) for i in range(n) for q in range(i)]; A2 = [[K[s][i][q]-K[0][i][q]-K[s][q][i]+K[0][q][i] for s in (1, 2)] for i, q in eq]; y2 = [-(K[0][i][q]-K[0][q][i]) for i, q in eq]
    sol, null, res = lstsq_exact([[arb(x) for x in r] for r in A2], [arb(x) for x in y2], 2, 1e-9); c = [f_(x) for x in sol]; r = b.fresh(c, [tag]); S = wt(b.k0[1, -1][1]); V = [S[i][0]/S[0][0]**.5 for i in range(n)]
    dev = max(abs(S[i][q]-V[i]*V[q]) for i in range(n) for q in range(n) if ch[i][1]+ch[q][1] > 0)
    print('(1) symmetric (2L+1) kappa at order M: parameters %.6f, %.6f, asymmetry %.0e ; equal to V V^T up to the local entry (h_0i with L = 0), deviation %.0e, V = %s\n    residual of (12) %.0e, change of the total %.1e, of ln det v %.1e   %s' % (*c, res, dev, {'%s,L=%d' % (ch[i][0], ch[i][1]): round(V[i], 6) for i in range(n) if abs(V[i]) > 1e-9}, r, *change(), T_()), flush=True)
    # (2) all free parameters
    sk = [t for t in b.groups if t in SKIP[tide]]; oth = [t for t in b.groups if t not in sk]
    for sd in (1, 2): r = b.fresh(None, oth, sd); print('(2) random parameters in %d groups (%d parameters), seed %d: residual %.0e, change of the total %.1e, of ln det v %.4f   %s' % (len(oth), sum(nfree[t] for t in oth), sd, r, *change(), T_()), flush=True)
    if sk:
        N = sum(nfree[t] for t in sk); col = []; b.fresh(); z = b.viol
        for i in range(N): b.fresh([1 if q == i else 0 for q in range(N)], sk); col.append([x-y for x, y in zip(b.viol, z)])
        rows = [list(r) for r in zip(*col)]; rows = [r for r in rows if max(abs(f_(x)) for x in r) > 1e-50]; _, null, _ = lstsq_exact(rows, [arb(0)]*len(rows), N); print('    groups %s: %d parameters, %d-dimensional null space of the solvability conditions' % (sk, N, len(null)), flush=True); w = [0, 0, 0]
        rng = random.Random(4); test = null+[[sum((v[q]*x for v, x in zip(null, cs)), arb(0)) for q in range(N)] for cs in [[arb(rng.randint(-9, 9))/7 for _ in null] for _ in range(3)]]
        for v in test: r = b.fresh(v, sk); d = change(); w = [max(w[0], r), max(w[1], abs(d[0])), max(w[2], abs(d[1]))]
        print('    all %d null vectors and 3 random combinations: residual %.0e, largest change of the total %.1e, of ln det v %.4f   %s' % (len(null), *w, T_()), flush=True); assert w[0] < 1e-100
    # (3) time reversal
    b.even = True; b.groups = []; b.fresh(); g3 = {x[0]: x[3] for x in b.info if x[3]}; b.groups = list(g3)
    for sd in (1, 2, 3): r = b.fresh(None, [t for t in g3 if t not in SKIP[tide]], sd); print('(3) even under time reversal, random parameters, seed %d: residual %.0e, change of the total %.1e, ln det v %.1e   %s' % (sd, r, change()[0], f_(ldv())*fac, T_()), flush=True)
    b.even = False; b.groups = list(nfree)
    # (4) other representatives in det v
    b.fresh(None, oth, 5); print('(4) seed 5: ln det v %.8f ; physical solutions normalised on other channels %.8f ; trace among the solutions D %.8f' % (f_(ldv())*fac, f_(ldv(DetV2))*fac, f_(ldv(DetV3))*fac), flush=True)
    # (5) no locality for J = 1, parity -
    m0, m1, m2 = pwbc.mask0, pwbc.mask1, pwbc.mask2; one = lambda J, par: (J, par) == (1, -1)
    pwbc.mask0 = lambda J, par, a: (lambda x, y: x+y+1 <= a or one(J, par)); pwbc.mask1 = lambda J, par, j, pj, a: ((lambda x, y: True) if one(J, par) or one(j, pj) else (lambda x, y: x+y+1 <= a-2)); pwbc.mask2 = lambda J, par, a: (lambda x, y: x+y+1 <= a-4 or one(J, par))
    b.groups = []; r = b.fresh(); g5 = {x[0]: x[3] for x in b.info if x[3]}; b.groups = list(g5); d = change(); print('(5) arbitrary non-local terms for J=1, parity -: %d free parameters ; all zero: residual %.0e, change of the total %.1e' % (sum(g5.values()), r, d[0]), flush=True); ns = 0; big = []
    for t in g5:
        for i in range(g5[t]):
            r = b.fresh([0]*i+[1], [t])
            if r < 1e-100:
                d = change()[0]; ns += 1
                if abs(d) > 1e-5: big.append('%s, direction %d: %.4f' % (t, i, d))
    pwbc.mask0, pwbc.mask1, pwbc.mask2 = m0, m1, m2; print('    directions that keep (12) solvable: %d, of these %d change the total: %s   %s' % (ns, len(big), ' ; '.join(big), T_())); print('choices: ok')
if __name__ == '__main__': main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 22, int(sys.argv[3]) if len(sys.argv) > 3 else 4)
