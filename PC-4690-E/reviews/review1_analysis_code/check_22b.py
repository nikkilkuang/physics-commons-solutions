"""Lemma 2.2 with certified counting (Arb): w = sum of real/imaginary parts of c e^{l t}, l = -g0 e^{-l}; w'(t) = -g0 w(t-1).
Zeros at 0, -1, ..., -m are imposed, so the zero at t1-1 = -1 has order m and that at t1 = 0 has order m+1.
Sign changes in (t-1, t) are counted by certified isolation: on every subinterval either w has no zero or w' has no zero; near the multiple zeros the
Taylor factorisation w = (t-t0)^k v(t) with v nonvanishing on |t-t0| <= h is certified."""
import random, sys
from flint import arb, acb, ctx, arb_mat
ctx.prec = 160
def roots(g0, n): return [acb(-g0).lambertw(k) for k in range(n)]
class W:
    def __init__(s, ls, co): s.ls, s.co = ls, co           # co: list of acb;  w(t) = sum Re(co_j e^{l_j t})
    def d(s, t, k=0): return sum((c*l**k*(l*t).exp()).real for l, c in zip(s.ls, s.co))
def count(w, lo, hi, special):
    """number of sign changes in (lo, hi); `special` = list of (t0, order, h) with certified factorisation"""
    tot = 0; pts = [(lo, hi)]; cuts = []
    for t0, k, h in special:
        if lo < t0 < hi: cuts.append((t0-h, t0+h, k))
    cuts.sort(key=lambda q: float(q[0])); segs = []; a = lo
    for l, r, k in cuts:
        if l > a: segs.append((a, l))
        tot += k % 2; a = r
    segs.append((a, hi))
    for a, b in segs:
        stack = [(a, b, 0)]
        while stack:
            x, y, dep = stack.pop(); I = x.union(y); mid = arb(I.mid()); v = w.d(mid)+w.d(I, 1)*(I-mid)
            if not v.contains(0): continue
            if not (w.d(mid, 1)+w.d(I, 2)*(I-mid)).contains(0):
                fa, fb = w.d(x), w.d(y)
                if fa.contains(0) or fb.contains(0): raise ValueError('endpoint undecided')
                tot += int((fa > 0) != (fb > 0)); continue
            if dep > 60: raise ValueError('not isolated')
            m = arb(((x+y)/2).mid()); stack += [(x, m, dep+1), (m, y, dep+1)]
    return tot
def certify_factor(w, t0, k, h):
    """w has a zero of order exactly k at t0 (imposed) and no other zero in |t-t0| <= h: the k-th derivative has a sign there"""
    return not w.d(arb(t0).union(arb(t0)+h).union(arb(t0)-h), k).contains(0)
V = lambda N: N if N % 2 else N+1
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 3); bad = 0; total = 0
for g0 in [arb(1), arb(5), arb(9)]:
    ls = roots(g0, 5); real0 = g0*arb(1).exp() <= 1
    for m in range(1, 6):
        for trial in range(3):
            basis = []
            for j, l in enumerate(ls): basis += [(j, acb(1)), (j, acb(0, 1))]
            f = lambda q, t: (basis[q][1]*(ls[basis[q][0]]*t).exp()).real
            n = len(basis); free = n-(m+1); c = [arb(random.uniform(-1, 1)) for _ in range(free)]
            A = arb_mat(m+1, m+1, [f(j, arb(-i)) for i in range(m+1) for j in range(m+1)]); b = arb_mat(m+1, 1, [-sum(c[j]*f(m+1+j, arb(-i)) for j in range(free)) for i in range(m+1)])
            x = A.solve(b); co = [acb(0)]*len(ls)
            for q, v in enumerate([x[i, 0] for i in range(m+1)]+c): co[basis[q][0]] += basis[q][1]*v
            w = W(ls, co); h = arb(1)/2; spec = [(arb(-i), m+1-i) for i in range(0, m+1)]          # zero at -i has order m+1-i
            while not all(certify_factor(w, t0, k, h) for t0, k in spec) or not all(abs(w.d(arb(-m-1).union(arb(-m-1)+h).union(arb(-m-1)-h))) > 0 for _ in [0]): h = h/2
            if h < arb(2)**-60: print('skip'); continue
            sp = [(t0, k, h) for t0, k in spec]; e = h*arb('0.9'); cnt = {}
            try:
                for name, t in [('-1-', -1-e), ('-1+', -1+e), ('0-', -e), ('0+', e)]:
                    # window (t-1, t): ends lie inside certified neighbourhoods; count whole neighbourhoods by whether the zero is inside
                    lo, hi = t-1, t; N = 0; inner = []
                    for t0, k, hh in sp:
                        if lo < t0 < hi: N += k % 2
                    # outside all neighbourhoods: count simple sign changes
                    ed = sorted([(t0-h, t0+h) for t0, k, hh in sp], key=lambda q: float(q[0])); a = lo; segs = []
                    for l, r in ed:
                        if r < lo or l > hi: continue
                        if l > a: segs.append((a, l))
                        a = r
                    if a < hi: segs.append((a, hi))
                    N += sum(count(w, p, q, []) for p, q in segs); cnt[name] = (N, V(N))
            except ValueError as er: print('undecided', er); continue
            d1, d0 = cnt['-1-'][1]-cnt['-1+'][1], cnt['0-'][1]-cnt['0+'][1]; mono = cnt['-1-'][1] >= cnt['-1+'][1] >= cnt['0-'][1] >= cnt['0+'][1]
            # exact statement of the proof: Case 1 at t1: drop 2 if m odd, 0 if m even; at t1-1 (order m there, m-1 at t1-2): drop 2 if m-1 odd, 0 if m-1 even
            good = mono and d0 == (2 if m % 2 else 0) and d1 == (0 if m % 2 else 2); total += 1; bad += not good
            if not good or trial == 0: print('g0=%s m=%d h=%.1e (N,V)=%s drop at t1-1: %d at t1: %d %s' % (g0.str(3), m, float(h), cnt, d1, d0, 'as in the proof' if good else '*** DIFFERENT'))
print('cases', total, 'different', bad)
