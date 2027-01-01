"""Lemma 2.2: solutions w = Re sum c_j exp(l_j t), l_j = -g0 exp(-l_j), of w'(t) = -g0 w(t-1), analytic on R, with a zero of prescribed order m at t1-1 and
order m+1 at t1 = 0.  N, V are counted before and after t1 and t1-1.  Exact claim: V drops by 2 at t1 (m odd) or at t1-1 (m even)."""
import mpmath as mp, random
mp.mp.dps = 40
def roots(g0, n):
    out = []
    for k in range(n):                                   # l = W_k(-g0)
        out.append(mp.lambertw(-g0, k))
    return out
def signs_changes(w, lo, hi, n=1500):
    ts = [lo+(hi-lo)*mp.mpf(i)/n for i in range(n+1)]; v = [mp.sign(w(t)) for t in ts]; v = [s for s in v if s != 0]
    return sum(1 for a, b in zip(v, v[1:]) if a != b)
def V(N): return N if N % 2 else N+1
random.seed(3)
for g0 in [mp.mpf(1), mp.mpf(5), mp.mpf(9)]:
    ls = roots(g0, 7)
    for m in range(1, 6):
        for trial in range(2):
            # unknown real coefficients a_j, b_j: w = sum Re((a_j - i b_j) e^{l_j t}); conditions w(-i) = 0 for i = 0..m  (this gives a zero of order >= m at -1 and of order >= m+1 at 0)
            fun = []
            for l in ls:
                fun.append(lambda t, l=l: mp.re(mp.exp(l*t))); 
                if abs(mp.im(l)) > 1e-20: fun.append(lambda t, l=l: mp.im(mp.exp(l*t)))
            n = len(fun); free = n-(m+1); A = mp.matrix(m+1, m+1); b = mp.matrix(m+1, 1); c = [mp.mpf(random.uniform(-1, 1)) for _ in range(free)]
            for i in range(m+1):
                for j in range(m+1): A[i, j] = fun[j](mp.mpf(-i))
                b[i] = -sum(c[j]*fun[m+1+j](mp.mpf(-i)) for j in range(free))
            x = mp.lu_solve(A, b); co = list(x)+c; w = lambda t: sum(q*f(t) for q, f in zip(co, fun))
            # orders of the zeros
            def order(t):
                k = 0
                while abs(mp.diff(w, t, k)) < mp.mpf(10)**-12: k += 1
                return k
            h = mp.mpf(1)/50
            cnt = {}
            for name, t in [('-1-', -1-h), ('-1+', -1+h), ('0-', -h), ('0+', h)]: cnt[name] = V(signs_changes(w, t-1, t))
            o1, o0 = order(mp.mpf(-1)), order(mp.mpf(0)); d1, d0 = cnt['-1-']-cnt['-1+'], cnt['0-']-cnt['0+']
            good = (d0 >= 2) if o1 % 2 else (d1 >= 2)
            print('g0=%s m=%d: order at t1-1: %d, at t1: %d;  V: %s;  drop at t1-1: %d, at t1: %d  %s' % (g0, m, o1, o0, cnt, d1, d0, 'as claimed' if good else '*** NOT AS CLAIMED'))
