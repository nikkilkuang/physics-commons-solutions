"""Concavity test of f -> Sigma(alpha;f) along segments f_t=(1-t) f* + t f' (p=200): equilibrium Sigma from the planted start.
usage: concav.py other t alpha U burn meas seed out ;  other: c=<A> | w=<..> | opt | wild:<k> | rand:<k> (starts of fixa.py)"""
import sys, json
from pdlib import *
from qrun import weight
def start(s, p=200):
    d = p//20; half = p//2
    if s.startswith("wild"):
        kd = int(s.split(":")[1]); r = np.random.default_rng(1000+kd); a = np.arange(half+1); h = np.ones(half+1); t = kd % 3
        if t == 0:
            per = r.uniform(1.0, 2.2)*d
            for m in range(1, 12): h += r.uniform(1, 3)*np.exp(-.5*((a-m*per)/1.5)**2)
        elif t == 1:
            for _ in range(8): h += r.uniform(-.9, 3)*np.exp(-.5*((a-r.uniform(d, half))/r.uniform(1, 6))**2)
        else: h = np.exp(np.convolve(r.normal(size=half+1+10), np.ones(3)/3**.5, 'same')[5:half+6]*0.7)
        h = np.maximum(h, .05); h[d] = r.uniform(1.5, 6)*h[d+1:].mean(); h[:d] = 0; f = np.r_[h, h[1:half][::-1]]; return f*p/f.sum()
    return weight(s, p)
if __name__ == "__main__":
    other, t, alpha, U, burn, meas, seed, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7]), sys.argv[8]
    fs = np.load("../runs/Mstar_200_38.6.npy"); fs = fs*200/fs.sum(); f = (1-t)*fs+t*start(other); P = Pop(f, U=U, seed=seed); [P.step(alpha) for _ in range(burn)]; rec = []
    for _ in range(meas): s = P.step(alpha, gs=4); rec.append((alpha*P.eG-s['lz'], s['q'], P.eG))
    rec = np.array(rec); b = np.array([x.mean(0) for x in np.array_split(rec, 5)]); m = rec.mean(0); er = b.std(0, ddof=1)/5**.5
    open(out, 'a').write(json.dumps(dict(other=other, t=t, alpha=alpha, Sigma=float(m[0]), err=float(er[0]), q=float(m[1]), e=float(m[2]), U=P.U, seed=seed, KS=ks(f)[0]))+"\n")
