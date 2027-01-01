"""Fold runs (six overlaps x seeds) for the candidates found by boxfit.py: the fitted maximizers and the best raw designs.
usage: boxjobs.py boxfit.json out seeds            -> job list for qrun.py, family (F), p = 800, U = 65536
       boxjobs.py boxfit.json out seeds p200 dir   -> the same for the family of 5.3, p = 200, U = 131072; the weights are written to dir/c200_<name>.npy"""
import sys, json
J = json.load(open(sys.argv[1])); out, ns = sys.argv[2], int(sys.argv[3]); d = sys.argv[5] if len(sys.argv) > 5 and sys.argv[4] == 'p200' else None; C = []
for w, t in (('alpha', 'a'), ('sigma', 's')): C += [(t+'3', J[w+'_3_1.05']), (t+'4', J[w+'_4_1.05']), (t+'L', J[w+'_local'])]+[(t+'r%d' % (i+1), r) for i, r in enumerate(J['raw_'+w][:3])]
if d: import numpy as np; from surf import fam
for nm, c in C:
    if d: spec, tail = 'file:%s/c200_%s.npy' % (d, nm), (200, 131072, 40, 60); np.save(spec[5:], fam([round(v, 4) for v in c['psi']], 200))
    else: spec, tail = "cont:"+",".join("%.4f" % v for v in c['psi'])+",0.05", (800, 65536, 40, 60)
    for sd in range(1, ns+1):
        for dq in (.045, .027, .009, -.009, -.027, -.045): print(nm, spec, tail[0], round(round(c['Q_d'], 3)+dq, 4), round(c['alpha_d']+.5, 2), *tail[1:], sd, out)
