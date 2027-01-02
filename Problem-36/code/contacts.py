"""active constraints of a polished design: contacts, curvature peaks, multipliers"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, jax.numpy as jnp
import polish as po, coilbase as cb
c, cur = cb.load_coils(sys.argv[1]); x = jnp.asarray(np.concatenate([c.reshape(-1), cur[1:]]))
P = po.Polisher(); J, lag, ex = P.f_eval(x); Jr, g, H0, sel, cc, C = P.lin(x, lag, J); D = P.met(x)
d, z, k, err = P.qp(H0, g, C, cc, D, 100.0); z = np.asarray(z); cc = np.asarray(cc)
print('J', float(J), 'cur', np.round(cur, 4), 'L', np.round(np.asarray(ex['L']), 3), 'msc', np.round(np.asarray(ex['msc']), 3), 'kmax', np.round(np.asarray(ex['kmax']), 3), 'vmax', np.round(np.asarray(ex['vmax']), 2), 'vmin', np.round(np.asarray(ex['vmin']), 2))
g0 = np.einsum('iak,qk->iqa', c, np.asarray(po.G0)); v0 = np.einsum('iak,qk->iqa', c, np.asarray(po.G1))
idx = np.where(z > 1e-3)[0]
for i in idx:
    gr = po.GROUPS[po.GID[i]]
    if gr == 'cc':
        k = i - np.where(po.GID == 3)[0][0]; ip, iq, jq = (int(sel[t][k]) for t in ('ip', 'iq', 'jq')); a, b, G = po.ge.PAIRS[ip]
        p = g0[a, iq]; t1 = v0[a, iq] / np.linalg.norm(v0[a, iq]); t2 = v0[b, jq] * cb.T_GROUP[G]; t2 = t2 / np.linalg.norm(t2)
        print('contact %d-%d.%d lam %.3f  R %.3f phi %.0f z %.3f angle %.0f' % (a, b, G, z[i], np.hypot(p[0], p[1]), np.degrees(np.arctan2(p[1], p[0])), p[2], np.degrees(np.arccos(np.clip(abs(t1 @ t2), 0, 1)))))
    elif gr == 'K':
        k = i - np.where(po.GID == 2)[0][0]; co, q = k // po.KK, int(sel['ik'][k // po.KK, k % po.KK]); p = g0[co, q]
        print('curvature coil %d lam %.4f R %.3f phi %.0f z %.3f speed %.2f' % (co, z[i], np.hypot(p[0], p[1]), np.degrees(np.arctan2(p[1], p[0])), p[2], np.linalg.norm(v0[co, q])))
    else: print(gr, i, 'lam %.4f' % z[i])
