"""start designs for a systematic scan of one kind of arrangement: make(seed, i) -> (x [399], description); deterministic.
What the best minima of this search have in common (own results of 31 Dec and 1 Jan): two large, almost flat loops around the plasma whose inboard legs lie beyond the machine axis, and small loops on the outboard side.  The generator draws every
discrete choice and every position of such designs at random: one to three large loops (outboard angle 0-90 degrees, distance of the outboard leg 1.5-2.6 m; inboard leg beyond the axis or, for an ordinary modular coil, on the same side; tilt,
height, smooth random deformation), the remaining coils small loops anywhere around the plasma, single or as nested pairs (distance 0.10-0.18 m, usually with opposite sense), all currents between 0.5 and 1.5 times the first one."""
import os, sys
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_k, '1')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, gen
T = np.arange(128) * 2 * np.pi / 128; EZ = np.array([0, 0, 1.0])
er = lambda p: np.array([np.cos(p), np.sin(p), 0.0])


def wobble(rng, amp, kmax=4):
    """smooth random deformation (modes 2 to kmax)"""
    d = np.zeros((128, 3))
    for k in range(2, kmax + 1): d += amp / k * (np.outer(np.cos(k * T), rng.normal(size=3)) + np.outer(np.sin(k * T), rng.normal(size=3)))
    return d


def large(rng, po, far):
    """loop around the plasma: outboard leg at the angle po, inboard leg beyond the axis (far) or on the same side; sense: up at the outboard side"""
    Ro = rng.uniform(1.5, 2.6); pi = po + (np.pi if far else 0.0) + np.radians(25) * rng.normal(); Ri = rng.uniform(0.1, 0.85) if far else rng.uniform(0.15, 0.7)
    zo, zi = rng.normal(0, 0.25), rng.normal(0, 0.25); A, C = Ro * er(po) + zo * EZ, Ri * er(pi) + zi * EZ; a = (A - C) / 2; t = np.cross(EZ, a); t /= np.linalg.norm(t); b = np.radians(20) * rng.normal(); h = rng.uniform(0.75, 1.3)
    return (A + C) / 2 + np.outer(np.cos(T), a) + np.outer(np.sin(T), h * (np.cos(b) * EZ + np.sin(b) * t)) + wobble(rng, rng.choice([0.03, 0.08])), (round(float(Ri), 2), round(float(np.degrees(pi - po))))


def small(rng, q=None):
    """small loop; q: (centre, normal, radius) of a loop that it belongs to (nested pair, nearer to the plasma or farther away)"""
    if q is None:
        p, th = rng.uniform(0, np.pi / 2), np.radians(rng.choice([0, 0, 0, 90, -90, 180]) + 30 * rng.normal()); d = rng.uniform(0.45, 0.95); n = np.cos(th) * er(p) + np.sin(th) * EZ; c = er(p) + d * n; n = n + np.radians(15) * rng.normal(size=3); r = rng.uniform(0.3, 0.75)
    else: c, n, r = q; c = c + rng.choice([-1, 1], p=[0.8, 0.2]) * rng.uniform(0.1, 0.18) * n; r = r * rng.uniform(0.8, 1.05); n = n + np.radians(5) * rng.normal(size=3)
    n = n / np.linalg.norm(n); u = np.cross(n, EZ if abs(n[2]) < 0.9 else er(0.3)); u /= np.linalg.norm(u); v = np.cross(n, u); e = np.exp(0.12 * rng.normal()); return c + np.outer(np.cos(T), r * e * u) + np.outer(np.sin(T), r / e * v) + wobble(rng, 0.03, 3), (c, n, r)


def make(seed, i, two=False):
    """two: more weight on two large loops with their inboard legs beyond the axis (from the results of the first 40,000 designs, seed 601)"""
    rng = np.random.default_rng([seed, i, 92 if two else 91])
    while True:
        nl = int(rng.choice([1, 2, 3], p=[0.04, 0.94, 0.02] if two else [0.12, 0.8, 0.08])); far = rng.random(nl) < (0.9 if two else 0.8); po = rng.uniform(0, np.pi / 2, nl); G, D = [], []
        for p, f in zip(po, far): g, d = large(rng, p, f); G.append(g); D.append('%d:%s' % (round(np.degrees(p)), 'f%.2f' % d[0] if f else 'n'))
        q = None; pair = nl < 3 and rng.random() < 0.65; S = []
        for k in range(4 - nl):
            g, q_ = small(rng, q if pair and k == 1 else None); s = (-1 if pair and k == 1 and rng.random() < 0.85 else 1) * (S[0] if pair and k == 1 else rng.choice([-1, 1])); S.append(s); G.append(g if s > 0 else g[::-1]); D.append(('p' if pair and k == 1 else 's') + '%d' % round(np.degrees(np.arctan2(q_[0][1], q_[0][0])))); q = q_
        G = np.array(G); L = np.linalg.norm(np.roll(G, -1, 1) - G, axis=2).sum(1); f = 24.1 / L.sum()
        if not 0.8 < f < 1.25: continue
        m = G.mean(1, keepdims=True); G = m + f * (G - m); cur = np.exp(rng.uniform(np.log(0.5), np.log(1.5), 4)); c = np.array([gen.fit(g) for g in G]); c, cur = gen.finish(rng, c, cur); x = np.r_[c.ravel(), cur[1:]]
        if np.isfinite(x).all(): return x, 'skeleton%s %d:%d %s' % ('2' if two else '', seed, i, '_'.join(D))


def ring(rng):
    """loop around the machine axis: in the hole of the torus, outside the plasma or above / below it"""
    while True:
        R, z = rng.uniform(0.3, 2.4), rng.normal(0, 0.7)
        if R < 0.55 or R > 1.65 or abs(z) > 0.6: break
    n = EZ + 0.35 * rng.normal(size=3) * np.array([1, 1, 0]); n /= np.linalg.norm(n); u = np.cross(n, er(rng.uniform(0, np.pi))); u /= np.linalg.norm(u); v = np.cross(n, u); e = np.exp(0.12 * rng.normal()); c = np.r_[rng.normal(0, 0.15, 2), z]
    return c + np.outer(np.cos(T), R * e * u) + np.outer(np.sin(T), R / e * v) + wobble(rng, rng.choice([0.03, 0.08])), 'r%.1f' % R


def make4(seed, i):
    """wider mixture: one to three large loops (inboard leg beyond the axis or not), sometimes a coil with two turns around the axis, rings around the axis, small loops"""
    import classgen, starts
    rng = np.random.default_rng([seed, i, 94])
    while True:
        nl = int(rng.choice([1, 2, 3], p=[0.45, 0.42, 0.13])); nr = int(rng.choice([0, 1, 2], p=[0.5, 0.42, 0.08])); G, D = [], []
        if nl + nr > 4 or nl + nr == 4 and rng.random() < 0.5: continue
        for k in range(nl):
            if nl == 1 and rng.random() < 0.25: c = classgen.coil(rng, (1, 2), dict(starts.draw_params(rng), big=0.0)); g = gen.F0[:: len(gen.F0) // 128][:128] @ np.asarray(c).T; D.append('h')
            else: p = rng.uniform(0, np.pi / 2); f = rng.random() < 0.65; g, d = large(rng, p, f); D.append('%d:%s' % (round(np.degrees(p)), 'f%.2f' % d[0] if f else 'n'))
            G.append(g)
        for k in range(nr): g, d = ring(rng); G.append(g if rng.random() < 0.5 else g[::-1]); D.append(d)
        q = None; m = 4 - nl - nr; pair = m >= 2 and rng.random() < 0.6; s0 = 1
        for k in range(m):
            g, q_ = small(rng, q if pair and k == 1 else None); s = (-1 if rng.random() < 0.85 else 1) * s0 if pair and k == 1 else rng.choice([-1, 1]); s0 = s; G.append(g if s > 0 else g[::-1]); D.append(('p' if pair and k == 1 else 's') + '%d' % round(np.degrees(np.arctan2(q_[0][1], q_[0][0])))); q = q_
        G = np.array(G); L = np.linalg.norm(np.roll(G, -1, 1) - G, axis=2).sum(1); f = 24.1 / L.sum()
        if not 0.75 < f < 1.3: continue
        m = G.mean(1, keepdims=True); G = m + f * (G - m); cur = np.exp(rng.uniform(np.log(0.5), np.log(1.5), 4)); c = np.array([gen.fit(g) for g in G]); c, cur = gen.finish(rng, c, cur); x = np.r_[c.ravel(), cur[1:]]
        if np.isfinite(x).all(): return x, 'skeleton4 %d:%d %s' % (seed, i, '_'.join(D))


def hole_ring(rng):
    """ring around the machine axis in the hole of the torus or just above / below it (radius 0.35 to 1.0 m, any tilt up to about 45 degrees)"""
    R, z = rng.uniform(0.35, 1.0), rng.normal(0, 0.55); n = EZ + 0.45 * rng.normal(size=3) * np.array([1, 1, 0]); n /= np.linalg.norm(n); u = np.cross(n, er(rng.uniform(0, np.pi))); u /= np.linalg.norm(u); v = np.cross(n, u); e = np.exp(0.15 * rng.normal()); c = np.r_[rng.normal(0, 0.15, 2), z]
    return c + np.outer(np.cos(T), R * e * u) + np.outer(np.sin(T), R / e * v) + wobble(rng, rng.choice([0.03, 0.1])), 'h%.1f' % R


def make5(seed, i, only=''):
    """arrangements with only one large loop beyond the axis (from the anatomy of the best minima of these classes, 1 Jan, 13:00 UTC): A one large loop, two rings in the hole, one loop; B one large loop, one ring, two small loops; C one large loop, three small ones;
    D one coil with two turns around the axis, three small loops; E one large loop, one ring, one modular coil, one small loop; F one large loop, one modular coil, two small ones"""
    import classgen, starts
    rng = np.random.default_rng([seed, i, 97])
    while True:
        k0 = str(rng.choice(list('ABCDEF'), p=[0.25, 0.27, 0.14, 0.12, 0.08, 0.14])); G, D = [], [k0]
        if only and k0 not in only: continue
        nr = dict(A=2, B=1, E=1).get(k0, 0); ns = dict(A=1, B=2, C=3, D=3, E=1, F=2)[k0]
        if k0 == 'D': c = classgen.coil(rng, (1, 2), dict(starts.draw_params(rng), big=0.0)); G.append(gen.F0[:: len(gen.F0) // 128][:128] @ np.asarray(c).T); D.append('h')
        else:
            p = rng.uniform(0, np.pi / 2); g, d = large(rng, p, True); D.append('%d:f%.2f' % (round(np.degrees(p)), d[0]))
            if rng.random() < 0.6: m = g.mean(0); g = m + (g - m) * np.r_[1, 1, rng.uniform(1.0, 1.5)]                # the single large loops of these classes are taller (10 m)
            G.append(g)
        if k0 in 'EF': p = rng.uniform(0, np.pi / 2); g, d = large(rng, p, rng.random() < 0.25); G.append(g); D.append('%d:n' % round(np.degrees(p)))
        for k in range(nr): g, d = hole_ring(rng); G.append(g if rng.random() < 0.5 else g[::-1]); D.append(d)
        q = None; pair = ns >= 2 and rng.random() < 0.65; s0 = 1
        for k in range(ns):
            g, q_ = small(rng, q if pair and k == 1 else None); s = (-1 if rng.random() < 0.85 else 1) * s0 if pair and k == 1 else rng.choice([-1, 1]); s0 = s
            if k0 == 'A' or k0 in 'BC' and not pair and rng.random() < 0.3: m = g.mean(0); g = m + (g - m) * rng.uniform(1.1, 1.8)
            G.append(g if s > 0 else g[::-1]); D.append(('p' if pair and k == 1 else 's') + '%d' % round(np.degrees(np.arctan2(q_[0][1], q_[0][0])))); q = q_
        G = np.array(G); L = np.linalg.norm(np.roll(G, -1, 1) - G, axis=2).sum(1); f = 24.1 / L.sum()
        if not 0.75 < f < 1.35: continue
        m = G.mean(1, keepdims=True); G = m + f * (G - m); cur = np.exp(rng.uniform(np.log(0.5), np.log(1.5), 4)); c = np.array([gen.fit(g) for g in G]); c, cur = gen.finish(rng, c, cur); x = np.r_[c.ravel(), cur[1:]]
        if np.isfinite(x).all(): return x, 'skeleton5 %d:%d %s' % (seed, i, '_'.join(D))


def make6(seed, i):
    """wider version of the two-loop generator (test of the coverage, 1 Jan, 14:40 UTC): two large loops (rarely one or three) with wider ranges of their legs, heights, tilts and deformations; small loops of any size and place around the plasma, single or as pairs 0.10 to 0.30 m apart, sometimes linked"""
    rng = np.random.default_rng([seed, i, 99])
    while True:
        nl = int(rng.choice([1, 2, 3], p=[0.05, 0.92, 0.03])); G, D = [], []
        for k in range(nl):
            po, far = rng.uniform(0, np.pi / 2), rng.random() < 0.85; Ro = rng.uniform(1.35, 3.1); pi = po + (np.pi if far else 0.0) + np.radians(40) * rng.normal(); Ri = rng.uniform(0.03, 0.95) if far else rng.uniform(0.05, 0.75); zo, zi = rng.normal(0, 0.45), rng.normal(0, 0.35); A, C = Ro * er(po) + zo * EZ, Ri * er(pi) + zi * EZ; a = (A - C) / 2; t = np.cross(EZ, a); t /= np.linalg.norm(t); b = np.radians(32) * rng.normal(); h = rng.uniform(0.6, 1.7)
            G.append((A + C) / 2 + np.outer(np.cos(T), a) + np.outer(np.sin(T), h * (np.cos(b) * EZ + np.sin(b) * t)) + wobble(rng, rng.choice([0.03, 0.08, 0.16]), 5)); D.append('%d:%s' % (round(np.degrees(po)), 'f%.2f' % Ri if far else 'n'))
        q = None; pair = nl < 3 and rng.random() < 0.6; S = []
        for k in range(4 - nl):
            if pair and k == 1:
                c, n, r = q; c = c + rng.choice([-1, 1]) * rng.uniform(0.1, 0.3) * n; n = n + (np.radians(8) if rng.random() < 0.8 else np.radians(45)) * rng.normal(size=3); r = r * rng.uniform(0.7, 1.3)
            else: p, th = rng.uniform(0, np.pi / 2), rng.uniform(0, 2 * np.pi); d = rng.uniform(0.35, 1.3); n = np.cos(th) * er(p) + np.sin(th) * EZ; c = er(p) + d * n; n = n + np.radians(25) * rng.normal(size=3); r = rng.uniform(0.35, 0.95)
            n = n / np.linalg.norm(n); u = np.cross(n, EZ if abs(n[2]) < 0.9 else er(0.3)); u /= np.linalg.norm(u); v = np.cross(n, u); e = np.exp(0.2 * rng.normal()); g = c + np.outer(np.cos(T), r * e * u) + np.outer(np.sin(T), r / e * v) + wobble(rng, rng.choice([0.03, 0.08]), 3); q = (c, n, r)
            s = (-1 if rng.random() < 0.75 else 1) * S[0] if pair and k == 1 else rng.choice([-1, 1]); S.append(s); G.append(g if s > 0 else g[::-1]); D.append(('p' if pair and k == 1 else 's') + '%d' % round(np.degrees(np.arctan2(c[1], c[0]))))
        G = np.array(G); L = np.linalg.norm(np.roll(G, -1, 1) - G, axis=2).sum(1); f = 24.1 / L.sum()
        if not 0.72 < f < 1.35: continue
        m = G.mean(1, keepdims=True); G = m + f * (G - m); cur = np.exp(rng.uniform(np.log(0.5), np.log(1.5), 4)); c = np.array([gen.fit(g) for g in G]); c, cur = gen.finish(rng, c, cur); x = np.r_[c.ravel(), cur[1:]]
        if np.isfinite(x).all(): return x, 'skeleton6 %d:%d %s' % (seed, i, '_'.join(D))


if __name__ == '__main__':
    import time, gather, collections; t = time.time(); X = np.array([make(1, i)[0] for i in range(300)]); print('%.1f ms per design' % (1e3 * (time.time() - t) / 300)); print(collections.Counter(gather.label(X)).most_common(8)); [print(make(1, i)[1], np.round(gen.lengths(X[i:i + 1])[0], 1), np.round(X[i][396:], 2)) for i in range(8)]
