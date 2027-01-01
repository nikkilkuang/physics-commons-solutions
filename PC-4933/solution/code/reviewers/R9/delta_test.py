"""R9: W_1 = W_1^perp directly from (6.1) and (8.2), without Phi.  For every a: g_ab = power of a basis element of T_b that lies in T_a<t>, gamma_a = prod_b (1-g_ab) acts on S_a and Q_a
as s_a(t) = prod_b (1-t^k_ab); gamma_a x is in S_a; with t^N-1 = c_a(t) s_a(t) mod n the planon p = c_a(t) gamma_a x has pi_a(p) = (t^N-1) pi_a(x), so
delta_a(x,x') = sum_k <t^(kN) c_a gamma_a x, x'>_a.  The loops of gamma_a x are computed from the stabilizers.  D'_a = S/radical of delta_a, W'_1 = image of S in the sum of the D'_a.
Test: sum_a delta_a = 0 on S x S (W_1 in W_1^perp) and |W'_1|^2 = |D'|.  Control: one sign reversed."""
import sys, itertools, math, time, random
import numpy as np
import phi_test as T
def polydiv(N, s, n):                                      # (t^N-1)/s in Z_n[t] or None; s: list of coefficients, unit leading coefficient
    r = [n-1] + [0]*(N-1) + [1]; q = [0]*max(1, N-len(s)+2); iu = pow(s[-1], -1, n)
    for i in range(len(r)-len(s), -1, -1):
        c = r[i+len(s)-1]*iu % n; q[i] = c
        for j, u in enumerate(s): r[i+j] = (r[i+j] - c*u) % n
    return None if any(r) else q
def delta(c, E, name, known=None):
    n, p, k, t = c.n, c.p, c.k, c.t; s = len(E); t0 = time.time(); data = []
    for a, (u, v) in enumerate(c.planes):
        fac = []; ks = []
        for b, (u2, v2) in enumerate(c.planes):
            if b == a: continue
            g = u2 if T.det(u, v, u2) != 0 else v2; assert T.det(u, v, g) != 0
            for m in range(1, 200):
                gm = tuple(m*z for z in g); D = T.det(u, v, gm); d = T.det(u, v, t)
                if D % d == 0 and T.inplane([gm[i]-(D//d)*t[i] for i in range(3)], u, v, t): break
            else: raise RuntimeError
            fac.append(T.one_minus(gm, n)); ks.append(D//d)
        ga = T.prod(fac, n); data.append((ga, ks))
    N = 1
    def sp(ks):                                              # prod (1-t^k) up to a unit, as list
        q = [1]
        for kk in ks:
            r = [0]*(len(q)+abs(kk))
            for i, x in enumerate(q): r[i] = (r[i]+x) % n; r[i+abs(kk)] = (r[i+abs(kk)]-x) % n
            q = r
        return q
    while True:
        cs = [polydiv(N, sp(ks), n) for _, ks in data]
        if all(z is not None for z in cs): break
        N += 1
    Mats = []; H = c.h(); d1 = sum(h[0][0] for h in H); d2 = sum(h[1][0] for h in H); B = [(j, a, b) for j in range(s) for a in range(d1) for b in range(d2)]
    e1, e2 = c.e1, c.e2; tr = lambda a, b, z: tuple(a*e1[i]+b*e2[i]+z*t[i] for i in range(3))
    for a, (u, v) in enumerate(c.planes):
        ga, ks = data[a]; P = [T.vmul(ga, x, n) for x in E]; _, _, l = T.loops(c, P, u, v)
        # gamma_a acts as prod(1-t^k) with possibly negative k:  1-t^k = -t^k (1-t^-k); so t^N-1 = unit * c * gamma
        unit = 1; sh = 0
        for kk in ks:
            if kk < 0: unit = -unit; sh += kk
        cf = [(m-sh, x*unit % n) for m, x in enumerate(cs[a]) if x]                            # c_a(t) = sum x t^(m-sh)
        val = {}
        for i in range(s):
            for j in range(s):
                f = c.ev(E[j], l[i]); D = T.det(u, v, t)
                for g, x in f.items():                                                        # <h g gamma x_i, x_j> = coefficient of f; classes of T/<T_a, t^N>
                    val.setdefault((i, j), []).append((g, x))
        memo = {}
        def dl(i, j, g):                                                                      # delta_a(g x_i, x_j) = sum_{k,m} c_m f(g t^(m+kN) T_a)
            key = (i, j, g)
            if key not in memo:
                r = 0
                for g1, x in val.get((i, j), []):
                    w = [g1[z]-g[z] for z in range(3)]; Dw = T.det(u, v, w)
                    if Dw % T.det(u, v, t): continue
                    e = Dw//T.det(u, v, t)
                    if not T.inplane([w[z]-e*t[z] for z in range(3)], u, v, t): continue
                    r += x*sum(y for m, y in cf if (m-e) % N == 0)
                memo[key] = r % n
            return memo[key]
        M = np.zeros((len(B)*N, len(B)*N), dtype=np.int64)
        for r, (i, a1, b1) in enumerate(B):
            for q, (j, a2, b2) in enumerate(B):
                z = [dl(i, j, tr(a1-a2, b1-b2, kk)) for kk in range(N)]
                for x in range(N):
                    for y in range(N): M[r*N+x, q*N+y] = z[(x-y) % N]
        Mats.append(M)
    tot = sum(Mats) % n; alt = all(((M+M.T) % n == 0).all() and (np.diag(M) == 0).all() for M in Mats); iso = not tot.any()
    oD = [T.order_rows(M, p, k) for M in Mats]; oW = T.order_rows(np.concatenate(Mats, axis=1), p, k); lg = lambda z: round(math.log(z, p))
    ctrl = [not ((tot - 2*M) % n).any() for M in Mats]
    print(f"{name}: n={n}, N={N}; delta_a alternating {alt}; |D'_a| = {[f'{p}^{lg(z)}' for z in oD]}; |W_1| = {p}^{lg(oW)}" + (f" (table: {p}^{known})" if known is not None else '') +
          f"; W_1 isotropic {iso}; |W_1|^2 = |D'| {oW**2 == math.prod(oD)}; control, one sign reversed: isotropic {ctrl}   [{time.time()-t0:.1f} s]", flush=True)
    return alt and iso and oW**2 == math.prod(oD) and (known is None or lg(oW) == known)
if __name__ == '__main__':
    X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1); w = sys.argv[1]; res = []
    if w == 'small':
        for p, k in ((3, 1), (2, 2)):
            c, _ = T.xcube(p, k, (1, 1, 1), X, Y); E = [[T.ONE if i == j else {} for i in range(3)] for j in range(3)]; res.append(delta(c, E, 'X-cube', 3*k))
            c, _ = T.xcube(p, k, (1, 2, -1), (0, -1, 0), (-1, 0, 0)) if False else (c, None)
        W = (1, 1, -1); pl0 = [(a, b) for a in (X, Y) for b in (Z, W)]; t, e1, e2 = T.basis_for(pl0)
        for p, k in ((3, 1), (2, 2)): c, _ = T.onegen(p, k, [X, Y], [Z, W], t, e1, e2, ''); res.append(delta(c, [[T.ONE]], 'one generator', 4*k))
    else:
        import phi_exp_lib as L
        c, E = L.load(w); res.append(delta(c, E, w.split('/')[-1], int(sys.argv[2]) if len(sys.argv) > 2 else None))
    print(all(res))
