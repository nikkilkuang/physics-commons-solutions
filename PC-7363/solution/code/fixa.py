"""M(alpha)=max_f Sigma(alpha;f) at fixed alpha on the stable (planted) branch, by mirror ascent with the exact gradient p*dSigma/df_a=-alpha(G_a-e).
usage: fixa.py alpha start out U iters eta seed p ;  start: flatA (contact A) | opt | rand:<seed> | file.npy
Stationarity (KKT): G_a=e on supp f, G_a>=e elsewhere in the allowed region. gap = alpha*max_a(e-G_a) bounds M-Sigma if Sigma(alpha;.) is concave."""
import sys, json, time
from pdlib import *
alpha, start, out, U, iters, eta, seed, p = float(sys.argv[1]), sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), float(sys.argv[6]), int(sys.argv[7]), int(sys.argv[8])
KER = np.array([1, 6, 1])/8 if len(sys.argv) > 9 and sys.argv[9] == 'weak' else np.array([1, 4, 6, 4, 1])/16      # weak kernel: transfer (3+cos k)/4>=1/2, also relaxes Nyquist modes
QD = int(sys.argv[10]) if len(sys.argv) > 10 else 20; d = p//QD; assert d*QD == p; al = np.zeros(p, bool); al[d:p-d+1] = True; half = p//2      # theta=2 pi/QD
if start == "opt": f = np.array(json.load(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"..","data","fopt_p200.json")))["f"])
elif start.startswith("rand"):
    r = np.random.default_rng(int(start.split(":")[1])); x = np.arange(half+1)/half; h = np.ones(half+1)
    for k in range(1, 9): h += 0.12*r.normal()*np.cos(np.pi*k*x)
    h = np.maximum(h, 0.15); h[d] = 2.2+2.3*r.random(); h[:d] = 0; f = np.r_[h, h[1:half][::-1]]
elif start.startswith("wild"):      # strongly structured random starts: comb / random peaks / rough log-normal bulk
    kd = int(start.split(":")[1]); r = np.random.default_rng(1000+kd); a = np.arange(half+1); h = np.ones(half+1); t = kd % 3
    if t == 0:                       # comb at multiples of a random period
        per = r.uniform(1.0, 2.2)*d
        for m in range(1, 12): h += r.uniform(1, 3)*np.exp(-.5*((a-m*per)/1.5)**2)
    elif t == 1:                     # random peaks and holes
        for _ in range(8): h += r.uniform(-.9, 3)*np.exp(-.5*((a-r.uniform(d, half))/r.uniform(1, 6))**2)
    else:                            # rough log-normal field
        h = np.exp(np.convolve(r.normal(size=half+1+10), np.ones(3)/3**.5, 'same')[5:half+6]*0.7)
    h = np.maximum(h, .05); h[d] = r.uniform(1.5, 6)*h[d+1:].mean(); h[:d] = 0; f = np.r_[h, h[1:half][::-1]]
elif start.endswith(".npy"): f = np.load(start)
elif start.startswith("sp"): f = flat(p, d, contact=0.5+float(start[2:])*p/200)      # spike of fixed mass on trapezoidal bulk
else: f = flat(p, d, contact=float(start))
f = f*p/f.sum(); P = Pop(f, U=U, seed=seed); t0 = time.time(); mom = np.zeros(p); Gav = None
for _ in range(25): P.step(alpha)
for it in range(iters):
    P.set_f(f); [P.step(alpha) for _ in range(3)]; G = np.zeros(p); S = []; q = []
    nm = 6 if it < iters*2//3 else 14
    for _ in range(nm): s = P.step(alpha, gs=1); G += P.G/nm; S.append(alpha*P.eG-s['lz']); q.append(s['q'])
    e = np.sum(f*G)/p; g = -(G-e); mom = 0.5*mom+0.5*g if it else g
    a = np.arange(d+5, half-3); sm = np.convolve(mom, KER, 'same')   # binomial kernel: transfer function cos^4>=0 (a box filter would flip the sign of some modes)
    m2 = mom.copy(); m2[d+5:p-d-4] = sm[d+5:p-d-4]     # smooth the bulk part of the direction
    gap = alpha*np.max(np.where(al, m2, -9)); wres = np.sqrt(np.sum(f*m2**2)/p)
    if it % 5 == 0 or it == iters-1:
        rec = dict(alpha=alpha, start=start, seed=seed, p=p, it=it, Sigma=float(np.mean(S)), dS=float(np.std(S)/len(S)**.5), q=float(np.mean(q)), e=float(e), gap=float(gap), res=float(wres), KS=ks(f)[0], t=round(time.time()-t0, 1), f=[round(float(x), 5) for x in f[:half+1]])
        open(out, "a").write(json.dumps(rec)+"\n"); print("a=%.2f %s it %d Sigma %.4f(%.4f) q %.3f e %.4f gap %.3f res %.5f KS %.0f t %.0f f %s" % (alpha, start, it, rec['Sigma'], rec['dS'], rec['q'], e, gap, wres, rec['KS'], rec['t'], " ".join("%.2f" % x for x in f[d:d+14])), flush=True)
    if np.mean(q) < 0.4: print("branch lost: alpha<alpha_d(f)"); break
    f = np.where(al, f*np.exp(np.clip(eta*m2, -.3, .3)), 0); f = (f+np.r_[f[0], f[1:][::-1]])/2; f *= p/f.sum()
