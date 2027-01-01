"""Log law on the mean-field A3 path r = 0: slope B = |d<g>/dl| at <g> = 0 and the interval of l in which the slope stays within 20 % of it, compared
with the noise-free equation g' = -sqrt(max(0, g^3 - h)).   usage: log_window.py file.npz ..."""
import sys, numpy as np
from scipy.ndimage import uniform_filter1d
fine = np.arange(0.5, 60, 0.005)
def mean_field(h, r=0.0, li=0.02):
    g, l, out = 4/li**2, li, [[li, 4/li**2]]
    while l < 60:
        f = lambda x: np.sqrt(max(0.0, x**3+r*x-h)); d = min(0.002*max(l, 0.5), 0.02); k1 = f(g); k2 = f(g-d*k1/2); k3 = f(g-d*k2/2); k4 = f(g-d*k3); g -= d*(k1+2*k2+2*k3+k4)/6; l += d; out.append([l, g])
        if k1 < 1e-9: break
    o = np.array(out); return np.interp(fine, o[:, 0], o[:, 1])
def window(g, w):
    """slope where <g> crosses the plateau value 0, and the interval around it in which the slope stays within a factor 1 +- w"""
    s = uniform_filter1d(-np.gradient(g, fine), 21); c = np.where(g < 0)[0]
    if len(c) == 0: return (np.nan,)*5
    i = j = c[0]; B = s[c[0]]
    while i > 0 and abs(s[i]/B-1) < w: i -= 1
    while j < len(s)-1 and abs(s[j]/B-1) < w: j += 1
    return B, fine[c[0]], fine[j]-fine[i], g[i]-g[j], fine[np.where(s > 1e-3)[0][-1]]
if __name__ == '__main__':
    W = 0.2
    print('   L    a      r       h      |   B    B/sqrt|h|  l(g=0)  width20  range20   l_end | noise-free: sqrt|h|  l(g=0) width20 range20  l_end | width ratio | <g>_end +- err')
    for fn in sys.argv[1:]:
        z = np.load(fn)
        for i, r in enumerate(z['rs']):
            for j, h in enumerate(z['hs']):
                D = z['D'][i, j]
                if not np.any(D): continue
                a = window(np.interp(fine, z['grid'], D[:, 0].mean(0)), W); b = window(mean_field(h, r), W) if h < 0 else (np.nan,)*5; me = D[:, 0, -1]
                if z['anti']: me = 0.5*(me[::2]+me[1::2])
                print(f"{int(z['L']):4d} {float(z['a']):.2f} {r:6.2f} {h:8.4f} | {a[0]:.4f} {a[0]/abs(h)**.5 if h else np.nan:7.3f} {a[1]:8.2f} {a[2]:8.2f} {a[3]:8.3f} {a[4]:8.2f} | {b[0]:.4f} {b[1]:9.2f} {b[2]:8.2f} {b[3]:7.3f} {b[4]:7.2f} | {a[2]/b[2]:6.3f}   | {me.mean():+.4f} {me.std()/max(1,len(me)-1)**.5:.4f}")
