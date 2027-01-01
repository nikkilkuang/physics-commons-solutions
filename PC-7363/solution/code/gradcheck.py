"""Gradients of alpha_d and Sigma_d with respect to the weight (formula G2) at a stored weight, p=200.
usage: gradcheck.py name spec a0 Qc [U] -> runs/grad_<name>.npz ; prints |grad| on the support (constant removed, weighted by f) and the angle between the two gradients"""
import sys
from optlib import *
from qrun import weight
name, spec, a0, Qc = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); U = int(sys.argv[5]) if len(sys.argv) > 5 else 1 << 16
f = weight(spec, 200); F = Farm(nw=14, U=U); Qs = [Qc+.03, Qc+.02, Qc+.01, Qc, Qc-.01, Qc-.02, Qc-.03]; r = F.fold(f, Qs, burn=20, meas=60, a0=a0, reset=True); F.close()
ga, gS = np.array(r['ga']), np.array(r['gS']); al = f > 0; w = f[al]/f[al].sum(); c = lambda g: g[al]-np.sum(w*g[al]); A, S = c(ga), c(gS); n = lambda g: np.sqrt(np.sum(w*g*g)); T = -r['alpha_d']*(np.array(r['G'])[al]-r['e'])
# coarse version: average over groups of bins to beat the noise in the bulk
grp = [(10, 10), (11, 11), (12, 12), (13, 14), (15, 17), (18, 21), (22, 27), (28, 36), (37, 50), (51, 70), (71, 100)]
full = lambda v: (lambda z: (z.__setitem__(np.where(al)[0], v), z)[1])(np.zeros(200)); fa, fS_, fT = full(A), full(S), full(T)
print(name, "alpha_d %.3f Q_d %.3f Sigma_d %.4f e %.5f" % (r['alpha_d'], r['Q_d'], r['Sigma_d'], r['e'])); print(" bins       :", "  ".join("%3d-%-3d" % g for g in grp))
for lab, v in (("p dalpha/df ", fa), ("p dSigma/df ", fS_), ("-e p dalpha ", -r['e']*fa), ("p dSig|alpha", fT)): print(" %s:" % lab, "  ".join("%7.3f" % np.mean(v[a:b+1]) for a, b in grp))
print(" |grad alpha_d| %.3f  |grad Sigma_d| %.4f  cos(angle) %.3f   e|grad alpha_d| %.4f" % (n(A), n(S), np.sum(w*A*S)/n(A)/n(S), r['e']*n(A)))
np.savez("../runs/grad_%s.npz" % name, f=f, **{k: v for k, v in r.items()})
