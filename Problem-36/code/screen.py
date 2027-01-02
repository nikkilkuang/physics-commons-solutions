"""Pre-screening of new coils for the jump moves.
For a design with some coils removed, every candidate coil k is scored by the smallest mean squared relative normal field that the remaining coils plus k
can reach by adjusting the currents only (linear least squares; |B| is taken as the 1/R field of the linked current):
   J_lin = min_I  I'G I / (l'I)^2,   G_ij = sum_p W_p b_ip b_jp,   l_j = linking number with the plasma axis,
with b_j the normal field of coil j and its three images for unit current.  Currents are then clipped to the admissible ratio of 3 and J_lin re-evaluated."""
import os, numpy as np, jax, jax.numpy as jnp, numba as nb
import coilbase as cb, gen

NQ = 64
X, NRM, WT = cb.surface(12, 24, 0.25); R2 = X[:, 0] ** 2 + X[:, 1] ** 2; W = WT / WT.sum() * R2 / 0.08 ** 2
_b = cb.basis(NQ); F0, F1 = _b[0], _b[1] * (2 * np.pi / NQ) * 1e-2


@jax.jit
def _bn(C):
    def one(c):
        g = c @ F0.T; v = c @ F1.T                                          # [3,NQ]
        s = 0.0
        for G in range(4):
            t = jnp.asarray(cb.T_GROUP[G]); h = (g.T * t)[None]; u = (v.T * t * cb.S_GROUP[G])[None]; d = X[:, None] - h; r2 = jnp.sum(d * d, -1) + 1e-4
            s = s + jnp.sum(jnp.sum(jnp.cross(u, d) * NRM[:, None], -1) * r2 ** -1.5, 1)
        return s
    return jax.lax.map(one, C, batch_size=64)


def bn_gpu(C): return np.asarray(_bn(jnp.asarray(C)))


@nb.njit(cache=True, fastmath=True)
def _bnn(g, v, T, S, X, N, out):
    for i in range(len(g)):
        for G in range(4):
            for q in range(g.shape[1]):
                hx, hy, hz = g[i, q, 0] * T[G, 0], g[i, q, 1] * T[G, 1], g[i, q, 2] * T[G, 2]; ux, uy, uz = v[i, q, 0] * T[G, 0] * S[G], v[i, q, 1] * T[G, 1] * S[G], v[i, q, 2] * T[G, 2] * S[G]
                for p in range(X.shape[1]):
                    dx, dy, dz = X[0, p] - hx, X[1, p] - hy, X[2, p] - hz; r2 = dx * dx + dy * dy + dz * dz + 1e-4
                    out[i, p] += (ux * (dy * N[2, p] - dz * N[1, p]) + uy * (dz * N[0, p] - dx * N[2, p]) + uz * (dx * N[1, p] - dy * N[0, p])) / (r2 * np.sqrt(r2))


_XT, _NT = np.ascontiguousarray(X.T), np.ascontiguousarray(NRM.T)


def bn_cpu(C):
    """normal field of every coil with its images on the coarse surface grid (one thread, 0.5 ms per design)"""
    C = np.asarray(C, float); out = np.zeros((len(C), len(X))); _bnn(np.ascontiguousarray(np.swapaxes(C @ F0.T, 1, 2)), np.ascontiguousarray(np.swapaxes(C @ F1.T, 1, 2)), cb.T_GROUP, cb.S_GROUP, _XT, _NT, out); return out


def bn_cpu_old(C):
    out = np.zeros((len(C), len(X)))
    for i, c in enumerate(C):
        g = (c @ F0.T).T; v = (c @ F1.T).T
        for G in range(4):
            h = g * cb.T_GROUP[G]; u = v * cb.T_GROUP[G] * cb.S_GROUP[G]; d = X[:, None] - h[None]; r2 = (d * d).sum(-1) + 1e-4
            # (u x d).n = u.(d x n)
            q = np.cross(d, NRM[:, None]); out[i] += ((q * u[None]).sum(-1) * r2 ** -1.5).sum(1)
    return out


@jax.jit
def _stretch(a, B, La):
    """a [A,n,3] points of some coils, B [M,4,m,3] points of all coils and images -> [A,M,4] length of coil a closer than DMIN to image g of coil b (FP32)"""
    d = jnp.min(jnp.sum((a[:, :, None, None, None] - B[None, None]) ** 2, -1), -1)                       # [A,n,M,4]
    return jnp.mean(jnp.maximum(1 - jnp.sqrt(d) / DMIN, 0.0) > 0, 1) * La[:, None, None]


DMIN = 0.08
SUB = float(os.environ.get('SUB', '1'))


def overlap(C, n=40, m=56, A=4):
    """[M,M] length (m) over which two coils (including the images of the second one) run closer than DMIN; diagonal: a coil with its own images"""
    M = len(C); ta, tb = np.arange(n) * 2 * np.pi / n, np.arange(m) * 2 * np.pi / m; k = np.arange(1, 17)
    pt = lambda t: np.swapaxes(np.einsum('iak,qk->iaq', C, np.concatenate([np.ones((len(t), 1)), np.stack([np.sin(t[:, None] * k), np.cos(t[:, None] * k)], 2).reshape(len(t), 32)], 1)), 1, 2).astype(np.float32)
    a, b = pt(ta), pt(tb); B = jnp.asarray(b[:, None] * cb.T_GROUP[None, :, None].astype(np.float32)); L = gen.desc(np.concatenate([np.repeat(C.reshape(M, 1, -1), 4, 1).reshape(M, -1), np.ones((M, 3))], 1))[:, 0, 0].astype(np.float32); out = np.zeros((M, M), np.float32)
    for i in range(0, M, A):
        q = a[i:i + A]; l = L[i:i + A]; z = len(q)
        if z < A: q = np.concatenate([q, np.repeat(q[-1:], A - z, 0)]); l = np.r_[l, np.repeat(l[-1:], A - z)]
        S = np.asarray(_stretch(jnp.asarray(q), B, jnp.asarray(l)))[:z].copy()
        for r in range(z): S[r, i + r, 0] = 0.0                              # a coil does not collide with itself
        out[i:i + z] = S.sum(-1)
    return 0.5 * (out + out.T)


def links(C): return np.round(gen.linking(np.swapaxes(C @ gen.Q0.T, 1, 2), gen.AXC))


class Candidates:
    """pool of candidate coils, renewed from time to time"""
    def __init__(self, C, b=None):
        self.K = None; self.C = C; self.b = bn_gpu(C) if b is None else b; self.l = links(C); self.wb = self.b * W; self.kk = (self.wb * self.b).sum(1)
        g = np.swapaxes(C @ F0[::2].T, 1, 2); d = np.sqrt(((g[:, :, None] - X[None, None, ::3]) ** 2).sum(-1)).min((1, 2)); self.ok = d > 0.22; self.D = gen.desc(np.concatenate([np.repeat(C.reshape(len(C), 1, -1), 4, 1).reshape(len(C), -1), np.ones((len(C), 3))], 1))[:, 0]

    def score(self, bS, lS, ratio=3.0):
        """bS [m,P], lS [m]: fields and links of the remaining coils -> J_lin [M], currents [M,m+1] (sign of the last one: orientation of the new coil)"""
        m = len(bS); M = len(self.kk); G = np.zeros((M, m + 1, m + 1))
        if m: G[:, :m, :m] = (bS * W) @ bS.T; c = self.wb @ bS.T; G[:, :m, m] = c; G[:, m, :m] = c
        G[:, m, m] = self.kk; l = np.zeros((M, m + 1)); l[:, :m] = lS; l[:, m] = self.l
        tr = np.trace(G, axis1=1, axis2=2)[:, None, None]; I = np.linalg.solve(G + 1e-9 * tr * np.eye(m + 1), l[:, :, None])[:, :, 0]
        I *= np.sign((l * I).sum(1))[:, None]; a = np.abs(I); s = np.where(I < 0, -1.0, 1.0); s[:, :m] = 1.0; a = np.maximum(a, a.max(1, keepdims=True) / ratio); I = a * s
        t = (l * I).sum(1); J = np.einsum('ki,kij,kj->k', I, G, I) / np.maximum(t, 1e-9) ** 2; bad = (t <= 0) | (a.max(1) > 1.49 * np.abs(t)); return np.where(bad, 1e9, J), I

    def choose(self, rng, bS, lS, T=0.7, avoid=None):
        if SUB < 1:                                                            # every second (third ...) coil of the library is enough: different answers, less time
            h = int(round(1 / SUB)); m = slice(int(rng.integers(h)), None, h); full = (self.wb, self.kk, self.l); self.wb, self.kk, self.l = self.wb[m], self.kk[m], self.l[m]; j, i = self.score(bS, lS); self.wb, self.kk, self.l = full; J, I = np.full(len(self.C), 1e9), np.ones((len(self.C), i.shape[1])); J[m], I[m] = j, i
        else: J, I = self.score(bS, lS)
        J = np.where(self.ok, J, 1e9)
        if avoid is not None: J = np.where(np.abs(self.D[:, None] - avoid[None]).max(-1).min(1) < 0.3, 1e9, J)
        f = np.log(J); w = np.exp(-(f - f.min()) / T); k = rng.choice(len(J), p=w / w.sum()); c = self.C[k].copy()
        if I[k, -1] < 0: c[:, 1::2] *= -1
        return c, np.abs(I[k]), float(J[k]), k


    def beam(self, rng, bS, lS, n, width=50, T=0.7, avoid=None, ncheck=400, LS=0.0, al=1.0, Lmax=24.1):
        """n new coils chosen together: beam search over sets of candidates.  For a set S with P = G_S^-1 and u = P l_S the residual after adding coil k is
        1 / (l_S'u + (l_k - c_k'u)^2 / (G_kk - c_k'P c_k)); the best sets are re-evaluated with the admissible ratio of the currents.  LS: length of the coils that
        are kept; a total length above Lmax costs al per metre in log J."""
        M = len(self.C); ok = self.ok.copy(); m0 = len(bS)
        if avoid is not None: ok &= np.abs(self.D[:, None] - avoid[None]).max(-1).min(1) >= 0.3
        ok &= rng.random(M) < 0.7                                              # a random part of the pool: different answers for the same question
        if self.K is None: self.K = self.wb @ self.b.T
        cS = bS @ self.wb.T if m0 else np.zeros((0, M)); sets = [()]
        for step in range(n):
            sc, who = [], []
            for q in sets:
                c = np.concatenate([cS, self.K[list(q)]]) if q else cS; m = m0 + len(q)
                if m:
                    G = np.zeros((m, m)); G[:m0, :m0] = (bS * W) @ bS.T
                    if q: G[:m0, m0:] = cS[:, list(q)]; G[m0:, :m0] = G[:m0, m0:].T; G[m0:, m0:] = self.K[np.ix_(q, q)]
                    P = np.linalg.inv(G + 1e-6 * np.trace(G) / m * np.eye(m)); l = np.r_[lS, self.l[list(q)]]; u = P @ l; v = l @ u; d = self.kk * (1 + 1e-6) - (c * (P @ c)).sum(0); g = v + (self.l - c.T @ u) ** 2 / np.maximum(d, 1e-9 * self.kk)
                else: g = self.l ** 2 / self.kk
                f = np.where(ok & (g > 0), -np.log(np.maximum(g, 1e-300)) + al * np.maximum(LS + self.D[list(q), 0].sum() + self.D[:, 0] + 2.72 * (n - 1 - step) - Lmax, 0), 50.0)
                if q: f[list(q)] = 50.0
                k = np.argpartition(f, min(4 * width, M - 1))[:4 * width]; sc.append(f[k]); who += [q + (int(j),) for j in k]
            sc = np.concatenate(sc); keep = {}; g = sc + (rng.gumbel(size=len(sc)) * -T if step < n - 1 else 0.0)            # stochastic beam: sets are drawn with weight exp(-log J / T)
            for j in np.argsort(g):
                key = tuple(sorted(who[j]))
                if key not in keep: keep[key] = sc[j]
                if len(keep) >= (width if step < n - 1 else ncheck): break
            sets = list(keep)
        best = []
        for q in sets:                                                          # admissible currents
            q = list(q); m = m0 + n; G = np.zeros((m, m)); G[:m0, :m0] = (bS * W) @ bS.T if m0 else 0; G[:m0, m0:] = cS[:, q]; G[m0:, :m0] = G[:m0, m0:].T; G[m0:, m0:] = self.K[np.ix_(q, q)]; l = np.r_[lS, self.l[q]]
            I = np.linalg.solve(G + 1e-9 * np.trace(G) * np.eye(m), l); I = I * np.sign(l @ I); a = np.abs(I); s = np.where(I < 0, -1.0, 1.0); s[:m0] = 1.0; a = np.maximum(a, a.max() / 3); I = a * s; t = l @ I; best.append((I @ G @ I / t ** 2 * np.exp(al * max(LS + self.D[q, 0].sum() - Lmax, 0)) if t > 0 and a.max() < 1.49 * t else 1e9, I))
        f = np.log([b[0] for b in best]); w = np.exp(-(f - f.min()) / T); r = rng.choice(len(f), p=w / w.sum()); q = sets[r]; I = best[r][1]; C = self.C[list(q)].copy(); sg = np.where(I[m0:] < 0, -1.0, 1.0)
        C[sg < 0, :, 1::2] *= -1
        return C, np.abs(I), float(np.exp(f[r])), list(q), sg


if __name__ == '__main__':                                                 # self test against check.py's formula (engine J) for complete designs
    import sys, json, time, lm_engine3 as le
    z = np.load(sys.argv[1]); X4 = z['x'][:40]; C = X4[:, :396].reshape(-1, 3, 33); t = time.time(); b = bn_gpu(C); print('gpu/cpu normal field: max rel. difference %.1e' % (np.abs(bn_cpu(C[:6]) - b[:6]).max() / np.abs(b).max()), 'time', round(time.time() - t, 2)); l = links(C)
    R = cb.Resolution(False); rng = np.random.default_rng(0)
    for k in range(3):
        c = C[4 * k:4 * k + 4].copy(); cur = np.r_[1.0, X4[k][396:]]; c = c + 0.05 * rng.normal(size=c.shape) * np.r_[1.0, np.zeros(32)]; I = cur * np.r_[1, 1, 1, 1]; bb = bn_cpu(c); JL = (W * (I @ bb) ** 2).sum() / (I @ links(c)) ** 2; print('J_lin %.4e  J (checker formula) %.4e' % (JL, float(R.J(jnp.asarray(c), jnp.asarray(cur)))))
    import starts, jump                                                       # one coil after the other against beam search: residual after the linear fit
    p = starts.draw_params(rng); lib = z['x'][:, :396].reshape(-1, 3, 33)[rng.permutation(4 * len(z['x']))[:900]]; Q = Candidates(np.concatenate([lib, np.array([gen.coil_random(rng, 'SSWWMPED'[i % 8], dict(p, big=0.5)) for i in range(500)])]))
    for n in (2, 3, 4):
        a, b2, ta, tb = [], [], 0, 0
        for r in range(25):
            x = z['x'][rng.integers(200)]; c = x[:396].reshape(4, 3, 33); b = bn_cpu(c); l = links(c); S = list(range(4 - n)); t = time.time(); bb, ll = b[S], l[S]
            for _ in range(n): ci, I, J, k = Q.choose(rng, bb, ll, 0.7 if len(bb) else 2.0); sg = 1.0 if np.array_equal(ci, Q.C[k]) else -1.0; bb = np.vstack([bb, sg * Q.b[k]]); ll = np.r_[ll, sg * Q.l[k]]
            ta += time.time() - t; a.append(np.log(J)); t = time.time(); b2.append(np.log(Q.beam(rng, b[S], l[S], n)[2])); tb += time.time() - t
        print('new coils %d: log J_lin one by one: median %.2f best %.2f (%.0f ms); beam: median %.2f best %.2f (%.0f ms)' % (n, np.median(a), min(a), ta / 25e-3, np.median(b2), min(b2), tb / 25e-3))
