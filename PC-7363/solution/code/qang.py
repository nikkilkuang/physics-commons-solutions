"""Second angles theta=2 pi/qd (p=qd*d clock states): one constrained-overlap point for the contact family or a stored weight.
usage: qang.py name qd d spec Q a0 U burn meas seed out ; spec: c=<contact factor> | file:<npy>"""
import sys, json, time
from pdlib import *
name, qd, d, spec, Q, a0, U, burn, meas, seed, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], float(sys.argv[5]), float(sys.argv[6]), int(sys.argv[7]), int(sys.argv[8]), int(sys.argv[9]), int(sys.argv[10]), sys.argv[11]
p = qd*d; f = np.load(spec[5:]) if spec.startswith("file:") else flat(p, d, contact=float(spec[2:])); assert len(f) == p and f[:d].max() == 0
t0 = time.time(); P = Pop(f, U=U, W=512 if a0 > 45 else None, seed=seed*1000+int(round(Q*1000))); ab = a0; s = P.step(ab); q = s['q']; n = 0
while q > Q+0.02 and n < 200: s = P.step(ab*(1-min(0.02*n, 0.30))); q = s['q']; n += 1
rec = []; cap = a0*0.08
for it in range(burn+meas):
    e = np.clip((Q-q)/max(s['dqda'], 1e-4), -cap, cap); ab += 0.3*e; al = ab+0.7*e
    s = P.step(al, gs=4 if it >= burn else 0); q = s['q']
    if it >= burn: rec.append((al, q, al*P.eG-s['lz'], P.eG, s['m'], s['fail']))
r = np.array(rec); b = np.array([x.mean(0) for x in np.array_split(r, 5)]); m = r.mean(0); er = b.std(0, ddof=1)/5**.5
open(out, "a").write(json.dumps(dict(name=name, spec="qd%d;%s" % (qd, spec), p=p, Q=Q, U=P.U, seed=seed, meas=meas, alpha=m[0], q=m[1], Sigma=m[2], e=m[3], m=m[4], fail=m[5], alpha_err=er[0], Sigma_err=er[2], KS=ks(f)[0], t=round(time.time()-t0)))+"\n")
