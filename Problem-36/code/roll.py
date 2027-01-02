"""move 'roll': two coils that run side by side over a longer stretch change their relative position there: coil b is placed at distance s from coil a in the direction alpha
(0: away from the plasma, 180: towards the plasma, +-90: sideways), blended into its old course where the coils separate."""
import numpy as np
import gen, coilbase as cb
N = 128; B0, B1 = cb.basis(N)[:2]; SX = cb.surface(12, 20, 0.25)[0]; SX = np.concatenate([SX * T for T in gen.T4])


def pts(ci): return (ci @ B0.T).T, (ci @ B1.T).T


def stretches(c, d0=0.13, lmin=0.25):
    """pairs (a, b, image g of b) of different coils that run closer than d0 over at least lmin metres: [(length, a, b, g)], longest first"""
    P = np.swapaxes(c @ B0.T, 1, 2); ds = np.sqrt((np.swapaxes(c @ B1.T, 1, 2) ** 2).sum(-1)) * 2 * np.pi / N; f = P.reshape(-1, 3); n2 = (f * f).sum(1); out = []
    for g in range(4):
        D = (n2[:, None] + n2[None] - 2 * f @ (f * gen.T4[g]).T).reshape(4, N, 4, N).min(1)                         # [a, b, node of b]
        for a in range(4):
            for b in range(4):
                if a != b:
                    l = ds[b][D[a, b] < d0 * d0].sum()
                    if l > lmin: out.append((float(l), a, b, g))
    return sorted(out, reverse=True)


def roll(c, a, b, g, alpha, s=0.1, din=0.14, dout=0.32, relative=False, twist=0.0):
    """coil b (its image g) is moved around coil a; relative: alpha is added to the present direction, otherwise it is measured from the direction away from the
    plasma; twist: additional angle that grows linearly along the common stretch"""
    c = c.copy(); A, Ta = pts(c[a]); H, Tb = pts(c[b]); H = H * gen.T4[g]; D2 = (H * H).sum(1)[:, None] + (A * A).sum(1)[None] - 2 * H @ A.T; k = D2.argmin(1); m = np.array([-1, 0, 1]); r = np.arange(N)
    y = D2[r[:, None], (k[:, None] + m) % N]; den = y[:, 0] - 2 * y[:, 1] + y[:, 2]; f = np.where(den > 1e-12, 0.5 * (y[:, 0] - y[:, 2]) / np.maximum(den, 1e-12), 0).clip(-0.5, 0.5)       # nearest point between the nodes
    k1 = (k + np.sign(f).astype(int)) % N; q = np.abs(f)[:, None]; p = A[k] * (1 - q) + A[k1] * q; t = Ta[k] * (1 - q) + Ta[k1] * q; t = t / np.linalg.norm(t, axis=1)[:, None]
    e = H - p; d = np.sqrt((e * e).sum(1)); w = np.clip((dout - d) / (dout - din), 0, 1); w = w * w * (3 - 2 * w); e = e - (e * t).sum(1)[:, None] * t
    if twist:                                                              # position along the common stretch, 0..1, counted from its start
        z = int(np.argmin(w)); o = (r + z) % N; u = np.cumsum((w[o] > 0.5) * np.linalg.norm(Tb[o], axis=1)); al = np.empty(N); al[o] = alpha + twist * (u / max(u[-1], 1e-9) - 0.5)
    else: al = np.full(N, float(alpha))
    ca, sa = np.cos(al)[:, None], np.sin(al)[:, None]
    if relative: le = np.maximum(np.linalg.norm(e, axis=1), 1e-9)[:, None]; u = e / le; new = (ca * u + sa * np.cross(t, u)) * np.maximum(le, s)
    else: v = SX[((p * p).sum(1)[:, None] + (SX * SX).sum(1)[None] - 2 * p @ SX.T).argmin(1)]; n1 = p - v; n1 = n1 - (n1 * t).sum(1)[:, None] * t; n1 /= np.maximum(np.linalg.norm(n1, axis=1), 1e-9)[:, None]; new = s * (ca * n1 + sa * np.cross(t, n1))
    for _ in range(3): new = 0.5 * new + 0.25 * (np.roll(new, 1, 0) + np.roll(new, -1, 0))          # smooth along the coil
    c[b] = c[b] + gen.fit((w[:, None] * (new - e)) * gen.T4[g]); return c


def random_roll(rng, c):
    """one random roll of a long contact (None when there is none)"""
    S = stretches(c, float(rng.choice([0.12, 0.16, 0.22])), 0.2)
    if not S: return None
    w = np.array([z[0] for z in S]); l, a, b, g = S[rng.choice(len(S), p=w / w.sum())]; rel = rng.random() < 0.5; tw = float(rng.choice([0, 0, 0, 1, -1, 2, -2])) * np.pi / 2
    al = float(rng.choice([1, -1]) * rng.choice([20, 40, 60, 90, 135, 180]) * np.pi / 180) if rel else float(rng.uniform(0, 2 * np.pi))
    return roll(c, a, b, g, al, float(rng.choice([0.1, 0.12])), relative=rel, twist=tw)


if __name__ == '__main__':                                                     # roll.py ARCHIVE.npz OUT nfunnels: all long contacts of the best funnels are rolled through 16 angles and re-optimised with the true limits
    import os, sys, json, time
    os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false')
    import evo5, linkgpu
    from evo5 import Pool, make_step, le
    z = np.load(sys.argv[1]); M = json.loads(str(z['meta'])); out = sys.argv[2]; nf = int(sys.argv[3]); dcut = float(sys.argv[4]) if len(sys.argv) > 4 else 3.0; seen = {}; os.makedirs(out, exist_ok=True)
    for i in np.argsort([m['F'] for m in M]):
        if M[i]['fid'] not in seen and len(seen) < nf: seen[M[i]['fid']] = i
    idx = list(seen.values()); jobs = []; F0 = {}
    for r, i in enumerate(idx):
        x = z['x'][i]; c = x[:396].reshape(4, 3, 33); F0[r] = M[i]['F']
        for l, a, b, g in stretches(c)[:4]:
            for k in range(16): jobs.append((r, a, b, g, k, 'abs', np.r_[roll(c, a, b, g, 2 * np.pi * k / 16).ravel(), x[396:]]))
            for k in range(1, 16, 2): jobs.append((r, a, b, g, k, 'rel', np.r_[roll(c, a, b, g, 2 * np.pi * k / 16, relative=True).ravel(), x[396:]]))
    print('funnels', len(idx), 'jobs', len(jobs), flush=True); E = le.Engine(ngk=512, nq=128, nphi=20, nth=48, ng=192, M0=5.345, K0=5.24); step = make_step(E); Ps = [Pool(E, 192) for _ in range(2)]; R = []; nx = 0; t0 = time.time()
    while True:
        for P in Ps:
            free = np.where(~P.busy)[0]; k = min(len(free), len(jobs) - nx); P.load(free[:k], [(jobs[nx + q][-1], dict(tr=[], job=nx + q), 0) for q in range(k)]); nx += k; P.busy.any() and P.dispatch(step)
        for P in Ps:
            if not P.flying: continue
            F = P.collect(); P.flying = False; X = None
            for i in np.where(P.busy)[0]:
                if P.its[i] >= 300 or F[i] > 1e8 or (P.its[i] == 100 and F[i] > F0[jobs[P.meta[i]['job']][0]] + dcut):
                    if P.its[i] >= 300: X = np.asarray(P.s['x']) if X is None else X; R.append((P.meta[i]['job'], float(F[i]), X[i].copy()))
                    P.busy[i] = False
        if nx >= len(jobs) and not any(P.busy.any() for P in Ps): break
    print('finished', len(R), 'of', len(jobs), '%.0f s' % (time.time() - t0)); F = np.array([r[1] for r in R]); q = np.array([jobs[r[0]][0] for r in R]); f0 = np.array([F0[k] for k in q])
    print('better than the parent by > 0.02: %.3f, > 0.1: %.3f, > 0.3: %.3f' % tuple(np.mean(F < f0 - d) for d in (0.02, 0.1, 0.3)))
    for r in range(len(idx)):
        s = np.where(q == r)[0]
        if len(s) and (r < 12 or F[s].min() < F0[r] - 0.1): o = s[np.argsort(F[s])[:3]]; print('funnel %3d F0 %.3f -> best %s' % (r, F0[r], [(round(F[j], 3),) + jobs[R[j][0]][1:6] for j in o]))
    o = np.argsort(F); XR = np.array([R[i][2] for i in o]); T = linkgpu.complexity(XR); C = [gen.canon(x) for x in XR]
    np.savez(out + '/archive.npz', x=np.array([a[0] for a in C]), meta=json.dumps([dict(F=float(F[i]), J=0.0, op='roll', fam='roll', par=[[sys.argv[1], int(idx[q[i]]), round(float(f0[i]), 3)]], src=out, counter=int(R[i][0]), niche='%s|%d' % (C[n][1], T[n])) for n, i in enumerate(o)]))
