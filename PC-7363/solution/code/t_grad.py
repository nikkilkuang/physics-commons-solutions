"""d alpha_d/dA and d Sigma_d/dA in the contact family (p = 200, contact bins multiplied by A) from (G2), one seed; prints one JSON line. usage: t_grad.py A a0 seed"""
import sys, json, time
from pdlib import *
A, a0, seed = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]); f = flat(200, 10, contact=A); t0 = time.time()
r = fold_analysis(f, [0.93, 0.90, 0.87, 0.84], U=1 << 15, seed=seed, burn=20, meas=40, alpha0=a0)
c = -2*r['alpha_d']/(179+2*A); da = c*(r['dG'][10]/r['de']-1); dS = c*(r['G'][10]-r['e'])-r['e']*da
print(json.dumps(dict(A=A, seed=seed, alpha_d=round(r['alpha_d'], 4), Q_d=round(r['Q_d'], 4), Sigma_d=round(r['Sigma_d'], 5), e=round(r['e'], 5), de=round(r['de'], 4), Gc=round(r['G'][10], 4), dGc=round(r['dG'][10], 3), dalpha_dA=round(da, 3), dSigma_dA=round(dS, 4), interior=r['interior'], t=round(time.time()-t0))), flush=True)
