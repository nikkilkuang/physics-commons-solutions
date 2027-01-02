"""describe the coils of designs: show.py ARCHIVE.npz n [class] [Fmax]  (best design per funnel)"""
import os
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_k] = '4'
import sys, json, numpy as np
sys.path.insert(0, '/workspace/code'); import gen
t = np.arange(720) * 2 * np.pi / 720; k = np.arange(1, 17); S = np.sin(t[:, None] * k); C = np.cos(t[:, None] * k)
def pts(c): return c[:, 0] + S @ c[:, 1::2].T + C @ c[:, 2::2].T
AX = gen.AXC
def describe(x):
    c = x[:396].reshape(4, 3, 33); cur = np.r_[1, x[396:]]; lk = np.round(gen.linking(np.swapaxes(c @ gen.Q0.T, 1, 2), gen.AXC)).astype(int); L = gen.lengths(x[None])[0]; out = []
    for i in np.argsort(-L):
        P = pts(c[i]); ph = np.arctan2(P[:, 1], P[:, 0]); w = np.angle(np.exp(1j * (np.roll(ph, -1) - ph))).sum() / (2 * np.pi); R = np.hypot(P[:, 0], P[:, 1]); A = 0.5 * np.cross(P, np.roll(P, -1, 0) - P).sum(0)
        th = np.arctan2(P[:, 2], R - 1.0); tw = np.angle(np.exp(1j * (np.roll(th, -1) - th))); phu = np.degrees(np.ptp(np.unwrap(ph)))
        out.append('   L %5.2f I %.2f link %+d turns about z %+.0f  R %.2f..%.2f z %5.2f..%5.2f  phi range %3.0f  poloidal motion %+.1f (total %.1f) turns  |vector area| %.2f' % (L[i], cur[i], lk[i], w, R.min(), R.max(), P[:, 2].min(), P[:, 2].max(), phu, tw.sum() / 2 / np.pi, np.abs(tw).sum() / 2 / np.pi, np.linalg.norm(A)))
    return '\n'.join(out)
if __name__ == '__main__':
    z = np.load(sys.argv[1]); M = json.loads(str(z['meta'])); n = int(sys.argv[2]); cl = sys.argv[3] if len(sys.argv) > 3 else ''; seen = []; F = np.array([m['F'] for m in M]); D = None
    for i in np.argsort(F):
        if cl and M[i]['niche'].split('|')[0] != cl: continue
        d = gen.desc(z['x'][i])
        if seen and gen.ddist(d[0], np.array(seen)).min() < 0.3: continue
        seen.append(d[0]); print('F %.3f %s fid %s' % (F[i], M[i]['niche'], M[i].get('fid'))); print(describe(z['x'][i]))
        if len(seen) >= n: break
