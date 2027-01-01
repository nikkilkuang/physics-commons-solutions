"""One overlap value per process (parallel over Q, seeds, weights). usage: qrun.py name spec p Q a0 U burn meas seed out
spec: c=<contact in bins of p, trapezoidal bulk>  |  w=<delta mass per side in units of 2pi/200 bulk density> (continuum family: contact bin = 1/2 + w p/200)
      | opt (published p=200 weight) | file:<npy>"""
import sys, json, time
from pdlib import *
def weight(spec, p):
    d = p//20
    if spec == "opt": assert p == 200; return np.array(json.load(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"..","data","fopt_p200.json")))["f"])
    if spec.startswith("file:"): return np.load(spec[5:])
    if spec.startswith("exp:"):   # exp:B,l,C  continuum weight 1+B exp(-(|x|-theta)/(l theta))+C cos x on |x|>=theta, trapezoidal rule (contact bins 1/2)
        B, l, C = [float(v) for v in spec[4:].split(",")]; a = np.minimum(np.arange(p), p-np.arange(p)); x = 2*np.pi*a/p; th = 2*np.pi*d/p
        f = np.where(a >= d, np.maximum(1+B*np.exp(-(x-th)/(l*th))+C*np.cos(x), 0), 0.0); f[a == d] *= 0.5; return f*p/f.sum()
    if spec.startswith("cont:"):  # cont:B,B1,B2,C,l   bounded continuum family of cfam.py (trapezoidal rule)
        from cfam import cfam; v = [float(z) for z in spec[5:].split(",")]; return cfam(v[:4], p, v[4])
    if spec.startswith("cell:"):  # cell:B,B1,B2,C,l   the same continuum weight, cell averages instead of point values
        from cfam import cfam_cell; v = [float(z) for z in spec[5:].split(",")]; return cfam_cell(v[:4], p, v[4])
    if spec.startswith("abc:"):  # abc:A,B,C  clock weight: contact bins A, bulk 1+B exp(-(a-d)/(d/2))+C cos x (relative units, full contact bin as in the paper)
        A, B, C = [float(v) for v in spec[4:].split(",")]; a = np.minimum(np.arange(p), p-np.arange(p)); x = 2*np.pi*a/p
        f = np.where(a > d, np.maximum(1+B*np.exp(-(a-d)/(d/2))+C*np.cos(x), 0), 0.0); f[a == d] = A; return f*p/f.sum()
    v = float(spec[2:]); return flat(p, d, contact=v if spec[0] == 'c' else 0.5+v*p/200)
if __name__ == "__main__":
    name, spec, p, Q, a0, U, burn, meas, seed, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7]), int(sys.argv[8]), int(sys.argv[9]), sys.argv[10]
    f = weight(spec, p); t0 = time.time(); P = Pop(f, U=U, seed=seed*1000+int(round(Q*1000))); ab = a0; s = P.step(ab); q = s['q']; n = 0
    while q > Q+0.02 and n < 200: s = P.step(ab*(1-min(0.02*n, 0.30))); q = s['q']; n += 1
    rec = []
    for it in range(burn+meas):
        e = np.clip((Q-q)/max(s['dqda'], 1e-4), -3, 3); ab += 0.3*e; al = ab+0.7*e
        s = P.step(al, gs=4 if it >= burn else 0); q = s['q']
        if it >= burn: rec.append((al, q, al*P.eG-s['lz'], P.eG, s['m'], s['fail']))
    r = np.array(rec); b = np.array([x.mean(0) for x in np.array_split(r, 5)]); m = r.mean(0); er = b.std(0, ddof=1)/5**.5
    open(out, "a").write(json.dumps(dict(name=name, spec=spec, p=p, Q=Q, U=P.U, seed=seed, meas=meas, alpha=m[0], q=m[1], Sigma=m[2], e=m[3], m=m[4], fail=m[5], alpha_err=er[0], Sigma_err=er[2], KS=ks(f)[0], t=round(time.time()-t0)))+"\n")
