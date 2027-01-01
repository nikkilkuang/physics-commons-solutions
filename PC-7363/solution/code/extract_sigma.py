"""Reads the published complexity curves Sigma(alpha) of the flat and optimized weights off the vector figure sigmas_optimize_new.pdf of arXiv:2109.13645 (LaTeX source).
usage: python3 -I extract_sigma.py <pdf> <out.json>"""
import sys, os, glob, json
sys.path += glob.glob(os.path.expanduser("~/.local/lib/python3*/site-packages"))
import pymupdf
pg = pymupdf.open(sys.argv[1])[0]; D = pg.get_drawings(); cen = lambda r: ((r.x0+r.x1)/2, (r.y0+r.y1)/2)
xt = sorted(k['rect'].x0 for k in D if k['type'] == 'fs' and k['rect'].width < .1 and abs(k['rect'].height-3.5) < .2); yt = sorted((k['rect'].y0 for k in D if k['type'] == 'fs' and k['rect'].height < .1 and abs(k['rect'].width-3.5) < .2), reverse=True)
xl = [35, 36, 37, 38, 39]; yl = [-.05, 0, .05, .10, .15, .20, .25, .30]; print("ticks", len(xt), len(yt)); assert len(xt) == 5 and len(yt) == 8
ax = (xl[-1]-xl[0])/(xt[-1]-xt[0]); ay = (yl[-1]-yl[0])/(yt[-1]-yt[0]); X = lambda x: xl[0]+ax*(x-xt[0]); Y = lambda y: yl[0]+ay*(y-yt[0])
print("tick residuals", [round(X(x)-v, 4) for x, v in zip(xt, xl)], [round(Y(y)-v, 5) for y, v in zip(yt, yl)])
out = {}
for name, col in (("flat", (.12, .47, .71)), ("opt", (.84, .15, .16))):
    P = [cen(k['rect']) for k in D if k['type'] == 'fs' and abs(k['rect'].width-6) < .3 and abs(k['rect'].height-6) < .3 and all(abs(a-b) < .02 for a, b in zip(k['fill'], col))]
    P = sorted((X(x), Y(y)) for x, y in P); out[name] = [[round(a, 4), round(b, 5)] for a, b in P]; print(name, out[name])
json.dump(out, open(sys.argv[2], "w"), indent=1)
