"""Extract the published optimized weight f^opt (theta=pi/10, p=200 clock states) from the
vector figure Figures/opt_T0.pdf in the arXiv source of 2109.13645.
Main panel: 90 markers (a=10..99), f^opt-f^flat; inset: 89 markers (a=11..99) with a finer scale."""
import pymupdf, json, sys, numpy as np
src, out = sys.argv[1], sys.argv[2]
pg = pymupdf.open(src)[0]
dr = pg.get_drawings()
main, inset, yticks = [], [], []
for d in dr:
    r = d["rect"]; w, h = r.width, r.height
    cx, cy = (r.x0+r.x1)/2, (r.y0+r.y1)/2
    if d.get("fill") and abs(w-5) < .2 and abs(h-5) < .2 and d["fill"][2] > .5: main.append((cx, cy))
    if d.get("fill") and abs(w-3.5) < .2 and abs(h-3.5) < .2 and d["fill"][2] > .5: inset.append((cx, cy))
    if abs(h) < 1e-3 and abs(w-3.5) < .2: yticks.append((cx, cy))
main.sort(); inset.sort()
tm = sorted([y for x, y in yticks if x < 150], reverse=True)   # 0,0.5,1,1.5,2
ti = sorted([y for x, y in yticks if x > 150], reverse=True)   # -0.05,0,0.05,0.10
cm = np.polyfit(tm, [0, .5, 1, 1.5, 2.0], 1); ci = np.polyfit(ti, [-.05, 0, .05, .10], 1)
print("markers", len(main), len(inset), "calibration residuals",
      np.abs(np.polyval(cm, tm)-np.array([0, .5, 1, 1.5, 2])).max(), np.abs(np.polyval(ci, ti)-np.array([-.05, 0, .05, .1])).max())
p, d_ = 200, 10
flat = p/(p-(2*d_-1))
ym = np.polyval(cm, [y for _, y in main]); yi = np.polyval(ci, [y for _, y in inset])
dx = np.diff([x for x, _ in main]); print("x spacing min/max", dx.min(), dx.max())
diff = np.empty(90); diff[0] = ym[0]; diff[1:] = yi
print("max |main-inset| on a=11..99:", np.abs(ym[1:]-yi).max())
f = np.zeros(p)
for k in range(90):
    a = 10+k; f[a] = f[p-a] = flat+diff[k]
s = f.sum(); f100_norm = p-s
print("sum without a=100:", s, " f_100 from normalization:", f100_norm, " f_99:", f[99], " f_98:", f[98])
f[100] = f[99]; tot = f.sum(); f *= p/tot
lam = np.array([np.sum(f*np.cos(2*np.pi*k*np.arange(p)/p))/p for k in range(1, 101)])
print("contact f_10 =", f[10], "f_11 =", f[11], " alpha_KS =", 1/(2*np.max(lam**2)), "argmax k", 1+np.argmax(lam**2))
flat_f = np.zeros(p); flat_f[10:191] = flat
lamf = np.array([np.sum(flat_f*np.cos(2*np.pi*k*np.arange(p)/p))/p for k in range(1, 101)])
print("flat alpha_KS =", 1/(2*np.max(lamf**2)))
json.dump({"source": "arXiv:2109.13645 Figures/opt_T0.pdf (vector data)", "p": p, "d": d_, "f": f.tolist(), "rescale": p/tot}, open(out, "w"))
