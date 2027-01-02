"""Field lines of the submitted coils inside the target boundary (CPU, numba): is the boundary really a flux surface of the coil field?
usage: fieldlines.py coils.json OUT_PREFIX [THREADS]   -> OUT_PREFIX.json (rotational transform and distance to the boundary per line), OUT_PREFIX.png (Poincare sections)
Every line starts at the toroidal angle 0 on the straight line from the magnetic axis to the boundary and is followed with RK4 in the toroidal angle for NT turns around the machine axis."""
import os, sys, json, time, hashlib
T = sys.argv[3] if len(sys.argv) > 3 else '6'
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'NUMBA_NUM_THREADS'): os.environ[_k] = T
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, numba as nb, coilbase as cb, draw


@nb.njit(fastmath=True)
def field(x, y, z, G, D):
    bx = by = bz = 0.0
    for k in range(G.shape[0]):
        rx, ry, rz = x - G[k, 0], y - G[k, 1], z - G[k, 2]; r2 = rx * rx + ry * ry + rz * rz; w = 1.0 / (r2 * np.sqrt(r2)); dx, dy, dz = D[k, 0], D[k, 1], D[k, 2]
        bx += w * (dy * rz - dz * ry); by += w * (dz * rx - dx * rz); bz += w * (dx * ry - dy * rx)
    return bx, by, bz


@nb.njit(fastmath=True)
def rhs(R, Z, p, G, D):
    c, s = np.cos(p), np.sin(p); bx, by, bz = field(R * c, R * s, Z, G, D); br = bx * c + by * s; bp = -bx * s + by * c; return R * br / bp, R * bz / bp


@nb.njit(parallel=True, fastmath=True)
def trace(R0, Z0, n_turn, n_step, n_out, G, D):
    """n_step RK4 steps per turn; output n_out times per turn"""
    m = len(R0); out = np.zeros((m, n_turn * n_out + 1, 2)); h = 2 * np.pi / n_step; q = n_step // n_out
    for i in nb.prange(m):
        R, Z = R0[i], Z0[i]; out[i, 0] = np.array([R, Z])
        for s in range(n_turn * n_step):
            p = (s % n_step) * h; a, b = rhs(R, Z, p, G, D); c, d = rhs(R + h / 2 * a, Z + h / 2 * b, p + h / 2, G, D); e, f = rhs(R + h / 2 * c, Z + h / 2 * d, p + h / 2, G, D); g, k = rhs(R + h * e, Z + h * f, p + h, G, D)
            R += h / 6 * (a + 2 * c + 2 * e + g); Z += h / 6 * (b + 2 * d + 2 * f + k)
            if (s + 1) % q == 0: out[i, (s + 1) // q, 0] = R; out[i, (s + 1) // q, 1] = Z
    return out


def coil_nodes(c, cur, n):
    B = cb.basis(n); G, D = [], []
    for i in range(4):
        g, v = (c[i] @ B[0].T).T, (c[i] @ B[1].T).T
        for k in range(4): s = cb.S_GROUP[k]; G.append(g * cb.T_GROUP[k]); D.append(v * cb.T_GROUP[k] * s * cur[i] * 2 * np.pi / n)
    return np.concatenate(G), np.concatenate(D)


def axis(G, D, n_step):
    """fixed point of the map over one field period (half a turn), Newton iteration"""
    r, z = draw.plasma(0.0); x = np.array([r.mean(), 0.0]); f = lambda x: trace(np.array([x[0]]), np.array([x[1]]), 1, n_step, 2, G, D)[0, 1] - x
    for _ in range(12):
        F = f(x); e = 1e-6; J = np.array([(f(x + e * u) - f(x - e * u)) / (2 * e) for u in np.eye(2)]).T; d = np.linalg.solve(J, -F); x = x + d
        if np.abs(d).max() < 1e-13: break
    return x, F


if __name__ == '__main__':
    c, cur = cb.load_coils(sys.argv[1]); c, cur = np.asarray(c), np.asarray(cur); nn, ns, NT, NO = 384, 360, 300, 8; G, D = coil_nodes(c, cur, nn); t0 = time.time(); ax, F = axis(G, D, ns); print('axis at phi = 0: R %.6f Z %.1e, residual %.1e' % (ax[0], ax[1], np.abs(F).max()))
    rb, zb = draw.plasma(0.0, 4000); i = np.argmin(np.where(rb > ax[0], np.abs(zb), 9)); s = np.array([0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 1.0]); R0, Z0 = ax[0] + s * (rb[i] - ax[0]), ax[1] + s * (zb[i] - ax[1])
    P = trace(R0, Z0, NT, ns, NO, G, D); A = trace(np.array([ax[0]]), np.array([ax[1]]), 1, ns, NO, G, D)[0]; Q = trace(R0[-3:], Z0[-3:], 30, 2 * ns, NO, G, D); err = np.abs(Q - P[-3:, :30 * NO + 1]).max(); res = []
    th = np.unwrap(np.arctan2(P[..., 1] - np.tile(A[:-1, 1], NT + 1)[None, :NT * NO + 1], P[..., 0] - np.tile(A[:-1, 0], NT + 1)[None, :NT * NO + 1]), axis=1); it = (th[:, -1] - th[:, 0]) / (2 * np.pi * NT)
    bd = {k: np.stack(draw.plasma(2 * np.pi * k / NO, 4000), 1) for k in range(NO)}
    def seg(p, b):
        a, e = b, np.roll(b, -1, 0) - b; t = np.clip(((p[:, None] - a) * e).sum(2) / (e * e).sum(1), 0, 1); return np.sqrt(((p[:, None] - a - t[..., None] * e) ** 2).sum(2)).min(1)
    dist = [np.concatenate([seg(P[-1, k:NT * NO:NO], bd[k]) for k in range(NO)])]; mx = float(dist[0].max())
    for a, b in zip(s, it): print('start %.2f of the way to the boundary: rotational transform %.5f' % (a, b))
    print('line started on the boundary: largest distance to the target boundary in %d turns %.3e m (rms %.2e); difference to half the step size %.1e m; %.0f s' % (NT, mx, np.sqrt((dist[0] ** 2).mean()), err, time.time() - t0))
    json.dump(dict(file=sys.argv[1], sha256=hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest(), turns=NT, steps_per_turn=ns, nodes_per_coil=nn, axis_R=float(ax[0]), start=s.tolist(), iota=it.tolist(), boundary_line_max_distance_m=mx, boundary_line_rms_distance_m=float(np.sqrt((dist[0] ** 2).mean())), step_error_m=float(err)), open(sys.argv[2] + '.json', 'w'), indent=1); im = []
    e = np.concatenate([bd[k] for k in (0, NO // 8, NO // 4)]); r0, r1, h = e[:, 0].min() - 0.03, e[:, 0].max() + 0.03, np.abs(e[:, 1]).max() + 0.03; W = 600
    for k in (0, NO // 8, NO // 4):                                           # toroidal angles 0, 45 and 90 degrees, same scale
        a = draw.Ax(W, r0, r1, -h, h, int(W * 2 * h / (r1 - r0))); r, z = draw.plasma(2 * np.pi * k / NO, 1200); a.line(r, z, [200, 30, 40], 1.0)
        for j in range(len(s)): a.dots(P[j, k::NO, 0], P[j, k::NO, 1], [31, 80, 180], 0.7)
        im += [a.im, np.zeros((a.m, 2, 3))]
    draw.png(sys.argv[2] + '.png', np.concatenate(im[:-1], 1))
