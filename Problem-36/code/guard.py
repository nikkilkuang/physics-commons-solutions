"""how much of the admission limits is used up by the guard terms of check.py?  guard.py coils.json ...   (direct values: 32,768 nodes, no guards)"""
import sys, json, numpy as np
sys.path.insert(0, '/workspace/code')
k = np.arange(1, 17); N = 32768; t = np.arange(N) * 2 * np.pi / N; h = np.pi / N
def der(c, d): ph = t[:, None] * k + d * np.pi / 2; return np.sin(ph) @ (c[:, 1::2] * k ** d).T + np.cos(ph) @ (c[:, 2::2] * k ** d).T
def report(c):
    out = []
    for ci in c:
        v, a, w = der(ci, 1), der(ci, 2), der(ci, 3); sp = np.linalg.norm(v, axis=1); D4 = (np.linalg.norm(ci[:, 1::2], axis=0) + np.linalg.norm(ci[:, 2::2], axis=0)) @ k ** 4.0; W = np.linalg.norm(w, axis=1).max() + D4 * h; A = np.linalg.norm(a, axis=1).max() + W * h; lo, up = sp - A * h, sp + A * h; cr = np.linalg.norm(np.cross(v, a), axis=1); kap = cr / sp ** 3; khi = (cr + up * W * h) / lo ** 3; L = 2 * np.pi * sp.mean(); M = (kap ** 2 * sp).mean() / sp.mean(); err = np.pi ** 2 * A / N; MB = 2 * np.pi * (khi ** 2 * up).mean() / (L - err)
        out.append(dict(L=L, Lerr=err, kmax=kap.max(), kbound=khi.max(), msc=M, mscbound=MB, vmin=sp.min(), vmax=sp.max(), v_at_kmax=sp[kap.argmax()], W=W, D4=D4, A=A))
    return out
if __name__ == '__main__':
    for f in sys.argv[1:]:
        o = json.load(open(f)); R = report(np.array(o['coils'])); print(f); [print('  ' + '  '.join('%s %.4f' % q for q in r.items())) for r in R]; print('  total length %.5f + guard %.5f' % (sum(r['L'] for r in R), sum(r['Lerr'] for r in R)))
