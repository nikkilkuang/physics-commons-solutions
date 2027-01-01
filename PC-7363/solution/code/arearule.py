"""Check of the exact identities on the coarse data already on disk: along the curve dSigma=-e dalpha. Uses the surf_* rows (7 overlaps per weight)."""
import json, sys, numpy as np
D = []; E = []
for fn in sys.argv[1:]:
    for l in open(fn):
        r = np.array(json.loads(l)['rows']); a, S, e = r[:, 0], r[:, 2], r[:, 3]
        D.append(np.diff(S)); E.append(-.5*(e[1:]+e[:-1])*np.diff(a))
D, E = np.concatenate(D), np.concatenate(E); s = np.polyfit(E, D, 1); print("increments: n=%d  slope of dSigma vs -e dalpha = %.4f, offset %.5f, correlation %.4f, rms residual %.4f (rms dSigma %.4f)" % (len(D), s[0], s[1], np.corrcoef(D, E)[0, 1], np.sqrt(np.mean((D-E)**2)), np.sqrt(np.mean(D**2))))
