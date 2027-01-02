"""small PNG plots of coil sets without any plotting package: draw.py OUT.png coils.json|archive.json[:index] ...
rows: designs; columns: top view (x,y) of all 16 coils; (R,z) view of the four coils; side view (x,z); view along the period (phi, poloidal angle)"""
import os, sys, json, zlib, struct
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS'): os.environ.setdefault(_k, '1')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import gen, starts, coilbase as cb
COL = np.array([[31, 119, 180], [230, 110, 0], [30, 150, 50], [200, 30, 40]], float)


def png(path, im):
    im = np.clip(im, 0, 255).astype(np.uint8); h, w, _ = im.shape; raw = b''.join(b'\0' + im[i].tobytes() for i in range(h))
    ch = lambda t, d: struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d) & 0xffffffff)
    open(path, 'wb').write(b'\x89PNG\r\n\x1a\n' + ch(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0)) + ch(b'IDAT', zlib.compress(raw, 6)) + ch(b'IEND', b''))


class Ax:
    def __init__(self, n, x0, x1, y0, y1, m=None): self.n, self.m = n, m or n; self.im = np.full((self.m, n, 3), 255.0); self.b = (x0, x1, y0, y1)
    def px(self, x, y): x0, x1, y0, y1 = self.b; return (np.asarray(x) - x0) / (x1 - x0) * (self.n - 1), (y1 - np.asarray(y)) / (y1 - y0) * (self.m - 1)
    def dots(self, x, y, col, r=1.5, a=1.0):
        u, v = self.px(x, y); R = int(np.ceil(r + 1)); o = np.arange(-R, R + 1); X, Y = np.meshgrid(o, o); al = np.zeros((self.m, self.n))
        for dx, dy in zip(X.ravel(), Y.ravel()):
            i = np.round(u).astype(int) + dx; j = np.round(v).astype(int) + dy; w = np.clip(r + 0.5 - np.hypot(i - u, j - v), 0, 1); ok = (i >= 0) & (i < self.n) & (j >= 0) & (j < self.m)
            np.maximum.at(al, (j[ok], i[ok]), w[ok])
        self.im += (np.asarray(col) - self.im) * (al * a)[..., None]
    def line(self, x, y, col, r=1.2, a=1.0, closed=True, brk=None):
        x, y = np.asarray(x, float), np.asarray(y, float)
        if closed: x, y = np.r_[x, x[0]], np.r_[y, y[0]]
        u, v = self.px(x, y); L = np.hypot(np.diff(u), np.diff(v)); X, Y = [], []
        for i in range(len(L)):
            if brk is not None and L[i] > brk: continue
            k = max(int(L[i] / 0.6), 1); t = np.arange(k) / k; X.append(x[i] + t * (x[i + 1] - x[i])); Y.append(y[i] + t * (y[i + 1] - y[i]))
        self.dots(np.concatenate(X), np.concatenate(Y), col, r, a)


def plasma(phi, n=200):
    th = np.linspace(0, 2 * np.pi, n, endpoint=False); r = sum(rc * np.cos(m * th - 2 * k * phi) for m, k, rc, zs in cb.MODES); z = sum(zs * np.sin(m * th - 2 * k * phi) for m, k, rc, zs in cb.MODES); return r, z


def panel(c, cur, n=560):
    t = np.arange(400) * 2 * np.pi / 400; k = np.arange(1, 17); g = np.stack([(np.sin(t[:, None] * k) @ ci[:, 1::2].T + np.cos(t[:, None] * k) @ ci[:, 2::2].T) + ci[:, 0] for ci in c]); lim = max(1.7, np.abs(g).max() + 0.05)
    A, B, C, D = Ax(n, -lim, lim, -lim, lim), Ax(n, -0.1, 2 * lim - 0.1, -lim, lim), Ax(n, -lim, lim, -lim, lim), Ax(n, -10, 190, -190, 190)
    ph = np.linspace(0, 2 * np.pi, 360, endpoint=False); ro, ri = np.array([(plasma(p)[0].max(), plasma(p)[0].min()) for p in ph]).T; f = np.linspace(0, 1, 60)
    R = ri[:, None] + (ro - ri)[:, None] * f; A.dots((R * np.cos(ph)[:, None]).ravel(), (R * np.sin(ph)[:, None]).ravel(), [225, 225, 225], 3.0)
    for p in np.arange(8) * np.pi / 16: r, z = plasma(p); B.line(r, z, [190, 190, 190], 0.8)
    for p in ph[::6]: r, z = plasma(p); C.line(r * np.cos(p), z, [225, 225, 225], 1.0)
    A.line([-lim, lim], [0, 0], [120, 120, 120], 0.3, closed=False); A.line([0, 0], [-lim, lim], [120, 120, 120], 0.3, closed=False); B.line([0, 0], [-lim, lim], [120, 120, 120], 0.3, closed=False)
    for G in (3, 2, 1, 0):
        for i in range(4):
            q = g[i] * gen.T4[G]; col = COL[i] if G == 0 else 0.45 * COL[i] + 0.55 * 255; A.line(q[:, 0], q[:, 1], col, 1.6 if G == 0 else 1.0); C.line(q[:, 0], q[:, 2], col, 1.6 if G == 0 else 1.0)
            phi = np.degrees(np.unwrap(np.arctan2(q[:, 1], q[:, 0]))); ax = np.array([starts._axis(p) for p in np.radians(phi)]); th = np.degrees(np.arctan2(q[:, 2] - ax[:, 2], np.hypot(q[:, 0], q[:, 1]) - np.hypot(ax[:, 0], ax[:, 1])))
            for s in (-360, 0, 360): D.line(phi + s, th, col, 1.6 if G == 0 else 1.0, brk=60)
    for i in range(4): q = g[i]; B.line(np.hypot(q[:, 0], q[:, 1]), q[:, 2], COL[i], 1.6)
    for p in (0, 90, 180): D.line([p, p], [-190, 190], [120, 120, 120], 0.3, closed=False)
    D.line([-10, 190], [0, 0], [120, 120, 120], 0.3, closed=False)
    out = np.concatenate([np.concatenate([a.im, np.zeros((n, 2, 3))], 1) for a in (A, B, C, D)], 1); return np.concatenate([out, np.zeros((2, out.shape[1], 3))], 0)


if __name__ == '__main__':
    P = []
    for a in sys.argv[2:]:
        f, _, k = a.partition(':')
        if f.endswith('coils.json'): c, cur = cb.load_coils(f); c, cur = np.asarray(c), np.asarray(cur)
        else:
            if f.endswith('.npz'): z = np.load(f); x = z['x'][int(k or 0)]
            else: x = np.array(json.load(open(f))[int(k or 0)]['x'])
            c, cur = x[:396].reshape(4, 3, 33), np.r_[1, x[396:]]
        print(a, 'L', np.round(gen.lengths(np.r_[c.ravel(), cur[1:]][None])[0], 2), 'I', np.round(cur, 3)); P.append(panel(c, cur))
    png(sys.argv[1], np.concatenate(P, 0))
