"""Host-side generators and descriptors of the search, version 5 (NumPy only).
Fixes a defect of evo..evo4: centroid_canon there moved a coil to a stellarator-symmetric image without reversing it, which
flips the sign of its field; every child of a parent with a coil centroid outside 0 < phi < 90 deg was destroyed."""
import itertools
import numpy as np
import coilbase as cb, starts

N = 128
_B = cb.basis(N); F0, F1 = _B[0], _B[1]
Q0 = F0[::4]
T4 = np.asarray(cb.T_GROUP, float); S4 = np.asarray(cb.S_GROUP, float)
AXC = np.array([starts._axis(p) for p in np.linspace(0, 2 * np.pi, 36, endpoint=False)])
PERMS = np.array(list(itertools.permutations(range(4))))
GHEL = 1                                                                   # sense of rotation of the helical giants that fits the target (found in own designs: linking number and winding about z of the same sign)


# ------------------------------------------------------------------ topology
def _cr(u, v):
    return np.stack([u[..., 1] * v[..., 2] - u[..., 2] * v[..., 1], u[..., 2] * v[..., 0] - u[..., 0] * v[..., 2], u[..., 0] * v[..., 1] - u[..., 1] * v[..., 0]], -1)


def linking(g, h):
    """linking numbers of closed polygons g[m,n,3] with the closed polygon h[k,3] (sum of signed solid angles)"""
    a = g[:, :, None, :]; b = np.roll(g, -1, 1)[:, :, None, :]; c = h[None, None]; d = np.roll(h, -1, 0)[None, None]
    p, q, r, s = c - a, d - a, d - b, c - b
    P, Q, R, S = (np.sqrt((z * z).sum(-1)) for z in (p, q, r, s))
    pr = (p * r).sum(-1); c1 = _cr(p, r)
    t1 = np.arctan2(-(q * c1).sum(-1), P * Q * R + (p * q).sum(-1) * R + pr * Q + (q * r).sum(-1) * P)
    t2 = np.arctan2((s * c1).sum(-1), P * R * S + pr * S + (p * s).sum(-1) * R + (r * s).sum(-1) * P)
    return (t1 + t2).sum((1, 2)) / (2 * np.pi)


def lengths(X):
    c = np.asarray(X)[..., :396].reshape(-1, 4, 3, 33); v = np.matmul(c, F1[::2].T)
    return np.sqrt((v * v).sum(2)).mean(-1) * 2 * np.pi


def desc(X):
    """[m,4,5]: length, |arc-length centroid components|, radius of gyration of every coil: invariant under the symmetry group
    and under re-parametrisation of the curves"""
    X = np.atleast_2d(X); c = X[:, :396].reshape(-1, 4, 3, 33); g = np.matmul(c, F0[::2].T); v = np.matmul(c, F1[::2].T)
    sp = np.sqrt((v * v).sum(2)); m = sp.mean(-1); cen = (g * sp[:, :, None]).mean(-1) / m[..., None]
    rg = np.sqrt(np.maximum(((g * g).sum(2) * sp).mean(-1) / m - (cen ** 2).sum(-1), 0))
    return np.concatenate([(m * 2 * np.pi)[..., None], np.abs(cen), rg[..., None]], -1)


def ddist(D, E):
    """D [4,k], E [n,4,k]: max-norm distance minimised over coil permutations -> [n]"""
    return np.abs(E[:, PERMS] - D).max((-1, -2)).min(1)


def canon(x):
    """reverse all coils when the total current linked with the plasma axis is negative (J unchanged, flux positive) and give
    the topology signature: sorted linking numbers of the four coils with the plasma axis"""
    x = np.array(x, float); c = x[:396].reshape(4, 3, 33)
    g = np.swapaxes(c @ Q0.T, 1, 2); cur = np.concatenate([[1.0], x[396:]])
    lk = np.round(linking(g, AXC)).astype(int)
    if lk @ cur < 0: c[:, :, 1::2] *= -1; lk = -lk
    return x, ','.join(str(int(v)) for v in sorted(lk.tolist(), reverse=True))


def image(ci, g):
    """symmetry image g of a coil, written so that it carries the same (positive) current and produces the same total field"""
    d = ci * T4[g][:, None]
    if S4[g] < 0: d[:, 1::2] *= -1
    return d


def centroid_canon(c):
    """replace every coil by the image whose centroid lies in 0 <= phi <= 90 deg (keeps J)"""
    c = c.copy()
    for i in range(4):
        for g in range(4):
            if T4[g][0] * c[i, 0, 0] >= 0 and T4[g][1] * c[i, 1, 0] >= 0: c[i] = image(c[i], g); break
    return c


# ------------------------------------------------------------------ contacts and crossing flips
def contacts(c, dmax=0.125):
    g = np.swapaxes(c @ F0.T, 1, 2); v = np.swapaxes(c @ F1.T, 1, 2); out = []          # [4,N,3]
    n2 = (g * g).sum(-1); gf = g.reshape(-1, 3)
    for G in range(4):
        D = (n2.reshape(-1)[:, None] + n2.reshape(-1)[None] - 2 * gf @ (gf * T4[G]).T).reshape(4, N, 4, N)
        for i in range(4):
            for j in range(i + (G == 0), 4):
                d2 = D[i, :, j]
                if d2.min() > dmax * dmax: continue
                P, Q = np.where(d2 < dmax * dmax); val = d2[P, Q]; ok = np.ones(len(P), bool)
                for s in (-1, 0, 1):
                    for r in (-1, 0, 1):
                        if s or r: ok &= val <= d2[(P + s) % N, (Q + r) % N]
                T = T4[G]
                for p, q in zip(P[ok], Q[ok]):
                    if i == j and G > 0 and p > q: continue
                    e = g[i, p] - g[j, q] * T; d = np.sqrt(e @ e); t1 = v[i, p]; t2 = v[j, q] * T
                    cs = abs(t1 @ t2) / np.sqrt((t1 @ t1) * (t2 @ t2))
                    out.append(dict(i=i, j=j, G=G, p=int(p), q=int(q), d=float(d), e=e / max(d, 1e-9), ang=float(np.degrees(np.arccos(min(cs, 1.0))))))
    return out


def fit(gam):
    n = len(gam); f = np.fft.rfft(gam, axis=0) / n
    c = np.zeros((3, 33)); c[:, 0] = f[0].real
    c[:, 1::2] = -2 * f[1:17].imag.T; c[:, 2::2] = 2 * f[1:17].real.T
    return c


def flip(c, k, w=0.25, gap=0.1, share=0.5):
    """push the two curves of contact k through each other"""
    c = c.copy(); i, j, G = k['i'], k['j'], k['G']; T = T4[G]; s = k['d'] + gap; t = np.arange(N) * 2 * np.pi / N
    bump = lambda t0: np.exp((np.cos(t - t0) - 1) / w ** 2)[:, None]
    same = i == j and min(abs(k['p'] - k['q']), N - abs(k['p'] - k['q'])) < 6
    if same: share = 0.5
    c[i] = c[i] + fit(-share * s * k['e'][None] * bump(2 * np.pi * k['p'] / N))
    if not same: c[j] = c[j] + fit((1 - share) * s * (T * k['e'])[None] * bump(2 * np.pi * k['q'] / N))
    return c


# ------------------------------------------------------------------ random coils
def frame(phi):
    return np.array([np.cos(phi), np.sin(phi), 0.0]), np.array([0, 0, 1.0]), np.array([-np.sin(phi), np.cos(phi), 0])


# (turns around the plasma, turns around the machine axis, largest length, handedness)
TURNS = dict(V=(1, 2, 15.5, 1), U=(1, 3, 15.9, 1), K=(2, 3, 15.9, 1), B=(0, 3, 13.0, 1), X=(2, 2, 15.9, 1), Y=(2, 1, 14.0, 1), Z=(0, 2, 11.0, 1), N=(3, 1, 15.5, 1), O=(3, 2, 15.9, 1), I=(4, 1, 15.9, 1), J=(1, 1, 7.6, 1), g=(1, 1, 10.5, -1), v=(1, 2, 15.5, -1), y=(2, 1, 14.0, -1))


def coil_random(rng, ch, p, phi=None):
    t = np.arange(256) * 2 * np.pi / 256
    if phi is None: phi = rng.uniform(0, np.pi / 2)
    er, ez, ep = frame(phi)
    if ch in 'MR':
        r = rng.uniform(p['rmin'], p['rmax']); a = r * (1 + p['ell'] * rng.uniform(-1, 1)); b = r * (1 + p['ell'] * rng.uniform(-1, 1))
        Q = starts.rot_about(er, p['tilt'] * rng.normal()) @ starts.rot_about(ez, p['tilt'] * rng.normal())
        c = np.zeros((3, 33)); R0 = rng.uniform(p['R0a'], p['R0b'])
        if p.get('big', 0) and rng.random() < p['big']:      # long coil reaching from the machine axis to R ~ 2-2.7
            Ri, Ro = rng.uniform(-0.45, 0.45), rng.uniform(1.8, 2.7); R0 = 0.5 * (Ri + Ro); a = 0.5 * (Ro - Ri); b = rng.uniform(0.8, 1.4)
        c[:, 0] = R0 * er + 0.05 * rng.normal() * ez
        c[:, 2] = a * (Q @ er); c[:, 1] = (1 if ch == 'M' else -1) * b * (Q @ ez)
    elif ch in 'SE':   # saddle loop (E: figure eight)
        th = rng.uniform(0, 2 * np.pi); nrm = np.cos(th) * er + np.sin(th) * ez; tp = -np.sin(th) * er + np.cos(th) * ez
        r = rng.uniform(p['srmin'], p['srmax']); dist = rng.uniform(0.35, 0.9)
        Q = starts.rot_about(ep, 0.3 * rng.normal()) @ starts.rot_about(tp, 0.3 * rng.normal()); sg = rng.choice([-1.0, 1.0])
        a = r * (1 + 0.4 * rng.uniform(-1, 1)); b = r * (1 + 0.4 * rng.uniform(-1, 1))
        c = np.zeros((3, 33)); c[:, 0] = starts._axis(phi) + dist * nrm
        if ch == 'S': c[:, 2] = a * (Q @ ep); c[:, 1] = sg * b * (Q @ tp)
        else: c[:, 2] = 1.5 * a * (Q @ ep); c[:, 3] = sg * 0.8 * b * (Q @ tp); c[:, 1] = 0.12 * (Q @ nrm)
    elif ch == 'D':    # double poloidal loop
        r = rng.uniform(0.5, 0.8); d = rng.uniform(0.05, 0.3) * rng.choice([-1, 1]); e = rng.uniform(0, 0.15)
        ph = phi + d * np.cos(t + rng.uniform(0, 2 * np.pi)); R0 = rng.uniform(0.95, 1.1); rr = r * (1 + e * np.cos(t + rng.uniform(0, 2 * np.pi)))
        R = R0 + rr * np.cos(2 * t); c = fit(np.stack([R * np.cos(ph), R * np.sin(ph), rr * np.sin(2 * t)], 1))
    elif ch == 'H':    # helical: one toroidal turn, m poloidal turns
        m = int(rng.choice([1, 3, -1, -3])); a = rng.uniform(0.45, 0.75); th = m * t + rng.uniform(0, 2 * np.pi)
        R = 1.0 + a * np.cos(th); c = fit(np.stack([R * np.cos(t), R * np.sin(t), a * np.sin(th)], 1)[::int(rng.choice([-1, 1]))])
    elif ch == 'G':    # giant helical coil: once around the plasma, once around the machine axis (torus knot 1,1), mostly with the handedness of the target
        for _ in range(20):
            R0 = rng.uniform(0.8, 1.45); a = rng.uniform(0.5, min(1.2, R0 + 0.1)); b_ = rng.uniform(0.6, 1.3); h = GHEL if rng.random() < 0.9 else -GHEL; t0 = rng.uniform(0, 2 * np.pi)
            th = h * (t + t0) + rng.uniform(0, 0.7) * np.sin(t + rng.uniform(0, 2 * np.pi)); ph = t + rng.uniform(0, 0.7) * np.sin(t + rng.uniform(0, 2 * np.pi)); R = R0 + a * np.cos(th)
            q = np.stack([R * np.cos(ph), R * np.sin(ph), rng.uniform(-0.2, 0.2) + b_ * np.sin(th)], 1)
            if np.linalg.norm(np.roll(q, -1, 0) - q, axis=1).sum() < 10.5: break                 # the total length of four coils is limited to 24.1 m
        c = fit(q)
    elif ch in TURNS:  # closed helical coils with several turns; lower case: handedness opposite to the target
        pq, tq, lmax, h = TURNS[ch]; h = h * GHEL if (h < 0 or rng.random() < 0.9) else -GHEL
        for _ in range(60):
            R0 = rng.uniform(0.75, 1.35); a = rng.uniform(0.5, min(1.1, R0 + 0.1)); b_ = rng.uniform(0.5, 1.2); u = rng.uniform(0, 2 * np.pi, 8); m = rng.uniform(0, 1, 6)
            th = h * (pq * t + rng.uniform(0, 2 * np.pi)) + 1.2 * m[0] * np.sin(t + u[0]) + 0.5 * m[1] * np.sin(2 * t + u[1]) + (np.pi if pq == 0 else 0.0); ph = tq * t + 0.6 * m[2] * np.sin(t + u[2]) + 0.4 * m[3] * np.sin(2 * t + u[3])
            f = 1 + 0.45 * m[4] * np.sin(t + u[4]); R = R0 + a * f * np.cos(th); q = np.stack([R * np.cos(ph), R * np.sin(ph), rng.uniform(-0.2, 0.2) + b_ * f * np.sin(th) + 0.3 * m[5] * np.sin(t + u[5])], 1)
            if np.linalg.norm(np.roll(q, -1, 0) - q, axis=1).sum() < lmax: break
        c = fit(q)
    elif ch in 'Aa':   # arbitrary smooth closed curve through random points outside the plasma (A: 6-15.5 m, a: 2.7-6 m); any linking, any winding
        lo, hi = (6.0, 15.5) if ch == 'A' else (2.7, 6.0)
        for _ in range(200):
            n = int(rng.integers(3, 9 if ch == 'A' else 6)); w = rng.uniform(0.6, 1.4) if ch == 'A' else rng.uniform(0.25, 0.7); cen = np.zeros(3) if ch == 'A' else np.r_[rng.uniform(-2.3, 2.3, 2), rng.uniform(-1.2, 1.2)]
            q = cen + rng.normal(size=(n, 3)) * w * np.array([1.5, 1.5, 1.0]) if ch == 'A' else cen + rng.normal(size=(n, 3)) * w
            i = np.arange(n); u = np.arange(256) * n / 256; d = np.abs(u[:, None] - i[None]); d = np.minimum(d, n - d); K = np.exp(-(d / 0.75) ** 2); g = (K / K.sum(1)[:, None]) @ q; g *= rng.uniform(1.0, 1.35)
            ph = np.arctan2(g[:, 1], g[:, 0]); ax = np.stack([np.cos(ph), np.sin(ph), 0 * ph], 1); r = g - ax; e = np.linalg.norm(r, axis=1); f = np.maximum(e, 0.42 + 0.25 * np.exp(-e / 0.3)); g = ax + r * (f / np.maximum(e, 1e-6))[:, None]; g = np.stack([sum(np.roll(g[:, k], j) for j in range(-6, 7)) / 13 for k in range(3)], 1)
            L = np.linalg.norm(np.roll(g, -1, 0) - g, axis=1).sum()
            if lo < L < hi and np.hypot(g[:, 0], g[:, 1]).max() < 3.0 and np.abs(g[:, 2]).max() < 1.9: break
        c = fit(g)
    elif ch == 'w':    # small loop with random centre and orientation, also far outside
        while True:
            cen = np.array([rng.uniform(0, 2.8), rng.uniform(0, 2.8), rng.uniform(-1.6, 1.6)]); R = np.hypot(cen[0], cen[1])
            if R < 2.9 and np.hypot(R - 1.0, cen[2]) > 0.35: break
        u = rng.normal(size=3); u /= np.linalg.norm(u); w = np.cross(u, rng.normal(size=3)); w /= np.linalg.norm(w); r = rng.uniform(0.4, 0.8)
        c = np.zeros((3, 33)); c[:, 0] = cen; c[:, 2] = r * u; c[:, 1] = r * rng.uniform(0.7, 1.4) * w
    elif ch == 'Q':    # tilted loop around the machine axis inside / above / below the torus
        R = rng.uniform(0.35, 1.1); z0 = rng.uniform(0.2, 1.1) * rng.choice([-1, 1]); tl = 0.5 * rng.normal(size=2); x = R * np.cos(t); y = R * rng.uniform(0.6, 1.0) * np.sin(t); q0 = rng.uniform(0, np.pi); x, y = x * np.cos(q0) - y * np.sin(q0), x * np.sin(q0) + y * np.cos(q0)
        c = fit(np.stack([x + 0.15 * rng.normal(), y + 0.15 * rng.normal(), z0 + tl[0] * x + tl[1] * y], 1)[::int(rng.choice([-1, 1]))])
    elif ch == 'P':    # large loop above / below / outside, inclined, not linking the plasma
        R = rng.uniform(0.6, 1.9); z0 = rng.uniform(0.5, 1.1); tl = 0.25 * rng.normal(size=2); x = R * np.cos(t); y = R * np.sin(t)
        c = fit(np.stack([x + 0.2 * rng.normal(), y + 0.2 * rng.normal(), z0 + tl[0] * x + tl[1] * y], 1)[::int(rng.choice([-1, 1]))])
    elif ch == 'W':    # window-pane loop with random centre outside the plasma and random orientation (may surround the machine axis)
        while True:
            cen = np.array([rng.uniform(0, 1.8), rng.uniform(0, 1.8), rng.uniform(-1.0, 1.0)])
            if np.hypot(cen[0], cen[1]) < 2.0: break
        u = rng.normal(size=3); u /= np.linalg.norm(u); w = np.cross(u, rng.normal(size=3)); w /= np.linalg.norm(w)
        c = np.zeros((3, 33)); c[:, 0] = cen; c[:, 2] = rng.uniform(0.3, 1.1) * u; c[:, 1] = rng.uniform(0.3, 1.1) * w
    for k in range(1, 7):
        s = p['noise'] / k ** 1.5
        c[:, 2 * k - 1] += s * rng.normal(size=3); c[:, 2 * k] += s * rng.normal(size=3)
    return c


def finish(rng, c, cur, perm=True):
    o = rng.permutation(4) if perm else np.arange(4)
    c = c[o]; cur = cur[o]; cur = np.clip(cur / cur[0], 0.505, 1.495); cur[0] = 1.0
    return c, cur


BIG = dict(M=0.15, R=0.07, G=0.15, V=0.12, Y=0.05, X=0.03, U=0.03, J=0.05, g=0.06, v=0.03, H=0.04, D=0.02, Z=0.03, A=0.17); SMALL = dict(S=0.3, w=0.2, W=0.12, Q=0.1, P=0.05, E=0.04, a=0.12, M=0.04, R=0.03)
_LEN = dict(M=4, R=4, G=8.5, V=12.5, Y=12, X=15, U=14, J=7, g=8.5, v=12.5, H=8, D=7, Z=8, A=9.5)


def generic_family(rng):
    """random mixture of all coil types: 1-3 large coils and small ones (T: twin of a small coil)"""
    while True:
        nb = int(rng.choice([1, 2, 3], p=[0.52, 0.42, 0.06])); b = [str(s) for s in rng.choice(list(BIG), nb, p=np.array(list(BIG.values())) / sum(BIG.values()))]; f = list(b)
        while len(f) < 4: f.append('T' if f[-1] in 'SWw' and rng.random() < 0.45 else str(rng.choice(list(SMALL), p=np.array(list(SMALL.values())) / sum(SMALL.values()))))
        if sum(_LEN[k] for k in b) + 3.0 * (4 - nb) < 27.5 and any(k not in 'Z' for k in b): return ''.join(f)


def big_key(fam):
    g = ''.join(sorted({'M': 'm', 'R': 'm', 'D': 'm', 'G': 'h', 'J': 'h', 'g': 'h', 'H': 'h', 'V': 'v', 'v': 'v', 'U': 'v', 'X': 'y', 'Y': 'y', 'Z': 'z', 'A': 'a'}[k] for k in fam if k in _LEN)); return g[:2]


def random_start(rng, fam, p):
    nm = sum(ch in 'MRD' for ch in fam)
    slots = (np.arange(nm) + 0.5 + p['jit'] * rng.uniform(-1, 1, nm) + p['off'] * rng.uniform(-1, 1)) * (np.pi / 2) / max(nm, 1)
    im = 0; c = np.zeros((4, 3, 33)); cur = np.zeros(4)
    for i, ch in enumerate(fam):
        ph = None
        if ch in 'MRD': ph = slots[im]; im += 1
        if ch == 'T':                                                        # twin: runs beside the previous coil with the opposite sense
            c[i] = rigid(rng, c[i - 1], 0.12, 0.15); c[i, :, 1:] *= rng.uniform(0.75, 1.2); c[i, :, 1::2] *= -1; cur[i] = rng.uniform(0.4, 1.2); continue
        c[i] = coil_random(rng, ch, p, ph); cur[i] = 1 + p['dcur'] * rng.normal() if ch in 'MR' else rng.uniform(0.4, 1.2)
    return finish(rng, c, cur)


# ------------------------------------------------------------------ mutation operators
def rigid(rng, ci, st, sr):
    cc = ci[:, 0].copy(); Q = starts.rot_about(rng.normal(size=3), sr * rng.normal())
    d = Q @ ci; d[:, 0] = cc + st * rng.normal(size=3)
    return d


def noise(rng, ci, amp, kmax=9, pw=1.0):
    d = ci.copy(); d[:, 0] += amp * rng.normal(size=3)
    for k in range(1, kmax):
        s = amp / k ** pw; d[:, 2 * k - 1] += s * rng.normal(size=3); d[:, 2 * k] += s * rng.normal(size=3)
    return d


_k = np.arange(1, 17)


def shift(ci, t0):
    """c(t) -> c(t + t0)"""
    d = ci.copy(); cs, sn = np.cos(_k * t0), np.sin(_k * t0); s, c = ci[:, 1::2], ci[:, 2::2]
    d[:, 1::2] = s * cs - c * sn; d[:, 2::2] = s * sn + c * cs
    return d


def align(c, cur, d, cd):
    """relabel, symmetry-map and re-phase the coils of design (d,cd) to match (c,cur) as closely as possible"""
    g = np.swapaxes(c @ Q0.T, 1, 2); best = np.full((4, 4), 1e9); arg = np.zeros((4, 4, 2)); n = len(Q0)
    fg = np.conj(np.fft.fft(g, axis=1)); ng = (g ** 2).sum((1, 2)); im = [[image(d[j], G) for G in range(4)] for j in range(4)]
    for j in range(4):
        for G in range(4):
            h = (im[j][G] @ Q0.T).T; cc = np.fft.ifft((fg * np.fft.fft(h, axis=0)[None]).sum(-1), axis=1).real     # sum_q g(q) h(q+s)
            s = cc.argmax(1); r = np.arange(4); y0, y1, y2 = cc[r, s - 1], cc[r, s], cc[r, (s + 1) % n]        # parabolic peak interpolation
            q = 0.5 * (y0 - y2) / np.minimum(y0 - 2 * y1 + y2, -1e-12); s = s + q; e = np.maximum(ng + (h ** 2).sum() - 2 * (y1 - 0.25 * (y0 - y2) * q), 0) / n
            for i in range(4):
                if e[i] < best[i, j]: best[i, j] = e[i]; arg[i, j] = G, s[i]
    k = int(np.argmin(best[np.arange(4), PERMS].sum(1))); pm = PERMS[k]
    out = np.stack([shift(im[pm[i]][int(arg[i, pm[i], 0])], 2 * np.pi * arg[i, pm[i], 1] / n) for i in range(4)])
    return out, cd[pm], float(np.sqrt(best[np.arange(4), pm].max()))


OPS = ['noise', 'rigid', 'replace', 'cross', 'flip', 'swap', 'reflect', 'blend', 'current', 'tiny']


def mutate(rng, op, xa, xd, p):
    """child of parent xa (and donor xd for cross / blend)"""
    c = centroid_canon(np.array(xa[:396]).reshape(4, 3, 33)); cur = np.concatenate([[1.0], xa[396:]]); half = rng.random() < 0.5
    if op == 'tiny':
        for i in range(4): c[i] = noise(rng, c[i], float(rng.choice([0.002, 0.005, 0.01])), 6, 1.5)
        return finish(rng, c, cur, False)
    if op == 'noise':
        amp = float(rng.choice([0.01, 0.03, 0.06, 0.12])); sub = rng.random(4) < rng.choice([0.3, 1.0]); sub[rng.integers(4)] = True
        for i in np.where(sub)[0]: c[i] = noise(rng, c[i], amp)
        return finish(rng, c, cur * (1 + 0.1 * rng.normal(size=4)), half)
    if op == 'rigid':
        for i in rng.permutation(4)[:rng.integers(1, 3)]:
            c[i] = rigid(rng, c[i], rng.choice([0.03, 0.1, 0.2]), rng.choice([0.05, 0.2, 0.5])); c[i, :, 1:] *= 1 + 0.15 * rng.normal()
        return finish(rng, c, cur * (1 + 0.1 * rng.normal(size=4)), half)
    if op == 'replace':
        i = rng.integers(4); ch = str(rng.choice(list('MMSSSEDRWWP')))
        c[i] = coil_random(rng, ch, p); cur[i] = rng.uniform(0.5, 1.0) * cur.max() if ch not in 'MR' else cur[i]
        return finish(rng, c, cur)
    if op == 'cross':
        d = centroid_canon(np.array(xd[:396]).reshape(4, 3, 33)); cd = np.concatenate([[1.0], xd[396:]])
        for i in rng.permutation(4)[:rng.integers(1, 3)]:
            j = int(np.argmin(np.linalg.norm(d[:, :, 0] - c[i, :, 0], axis=1))) if rng.random() < 0.5 else int(rng.integers(4))
            c[i] = d[j]; cur[i] = cd[j]
        return finish(rng, c, cur)
    if op == 'blend':
        d, cd, _ = align(c, cur, np.array(xd[:396]).reshape(4, 3, 33), np.concatenate([[1.0], xd[396:]]))
        b = float(rng.choice([-0.6, -0.3, 0.3, 0.5, 0.7, 1.3])); each = rng.random() < 0.3
        bb = np.array([rng.choice([0.0, 1.0, b]) for _ in range(4)]) if each else np.full(4, b)
        return finish(rng, c + bb[:, None, None] * (d - c), np.maximum(cur + bb * (cd - cur), 0.2), half)
    if op == 'flip':
        for _ in range(int(rng.choice([1, 1, 2]))):
            ks = contacts(c, 0.16); ks = [k for k in ks if k['ang'] > 15] or ks
            if not ks: break
            c = flip(c, ks[rng.integers(len(ks))], float(rng.choice([0.1, 0.18, 0.3, 0.6])), share=float(rng.choice([0.0, 0.5, 1.0])))
        return finish(rng, c, cur, False)
    if op == 'roll':                                                         # two coils that run side by side change their relative position along the whole contact
        import roll; d = roll.random_roll(rng, c)
        if d is None: return finish(rng, np.array([noise(rng, ci, 0.03) for ci in c]), cur, half)
        if rng.random() < 0.3: e = roll.random_roll(rng, d); d = d if e is None else e
        return finish(rng, d, cur, False)
    if op == 'swap':
        i, j = rng.permutation(4)[:2]; cur[i], cur[j] = cur[j], cur[i]
        if half: c[i] = rigid(rng, c[i], 0.05, 0.1); c[j] = rigid(rng, c[j], 0.05, 0.1)
        return finish(rng, c, cur)
    if op == 'current': return finish(rng, c, cur * np.exp(0.3 * rng.normal(size=4)))
    if op == 'reflect':
        i = rng.integers(4); c[i] = rigid(rng, c[i], 0.35, 0.3); cur[i] *= np.exp(0.2 * rng.normal())
        return finish(rng, c, cur)
    raise ValueError(op)


if __name__ == '__main__':     # self test against the older reference implementations and the reference objective
    import json, sys, time, os
    os.environ['JAX_PLATFORMS'] = 'cpu'
    import evo3, flip as fl, jax.numpy as jnp
    A = json.load(open(sys.argv[1])); rng = np.random.default_rng(0); t1 = t2 = 0; bad = 0; idx = rng.permutation(len(A))[:200]
    for k in idx:
        x = np.array(A[k]['x'])
        if rng.random() < 0.5: x[:396].reshape(4, 3, 33)[:, :, 1::2] *= -1
        t = time.time(); xa, ka = evo3.canon(x); t1 += time.time() - t; t = time.time(); xb, kb = canon(x); t2 += time.time() - t
        bad += (ka != kb) or np.abs(xa - xb).max() > 0
    print('canon: disagreements %d of %d; ms %.2f -> %.2f' % (bad, len(idx), t1 / len(idx) * 1e3, t2 / len(idx) * 1e3))
    bad = 0; t1 = t2 = 0; key = lambda z: (z['i'], z['j'], z['G'], z['p'], z['q'])
    for k in idx[:40]:
        c = np.array(A[k]['x'][:396]).reshape(4, 3, 33)
        t = time.time(); a = fl.contacts(c, 0.16); t1 += time.time() - t; t = time.time(); b = contacts(c, 0.16); t2 += time.time() - t
        bad += list(map(key, a)) != list(map(key, b))
    print('contacts: disagreements %d of 40; ms %.2f -> %.2f' % (bad, t1 / 40e-3, t2 / 40e-3))
    R = cb.Resolution(False); J = lambda c, cur: float(R.J(jnp.asarray(c), jnp.asarray(cur))); w = wa = 0; dm = 0
    for k in idx[:10]:
        x = np.array(A[k]['x']); c = x[:396].reshape(4, 3, 33); cur = np.r_[1.0, x[396:]]; J0 = J(c, cur)
        d = np.stack([shift(image(c[i], rng.integers(4)), rng.uniform(0, 6.28)) for i in range(4)]); o = rng.permutation(4)     # same design, scrambled
        w = max(w, abs(J(centroid_canon(d), cur) / J0 - 1)); e, ce, dist = align(c, cur, d[o], cur[o]); wa = max(wa, abs(J(e, ce) / J0 - 1)); dm = max(dm, dist)
    print('centroid_canon max rel. change of J %.1e; align %.1e, max rms distance after alignment %.3f' % (w, wa, dm))
    p = starts.draw_params(rng); p['big'] = 0.5; X = np.array([A[k]['x'] for k in idx[:20]])
    for op in OPS:
        t = time.time()
        for r in range(40): mutate(rng, op, X[r % 20], X[(r * 7 + 3) % 20], p)
        print('  op %-8s %.2f ms' % (op, (time.time() - t) / 40e-3))
    t = time.time(); D = desc(X); print('  desc of 20: %.2f ms' % ((time.time() - t) * 1e3)); E = np.repeat(D, 8, 0); t = time.time(); ddist(D[0], E); print('  ddist to 160: %.2f ms' % ((time.time() - t) * 1e3))
