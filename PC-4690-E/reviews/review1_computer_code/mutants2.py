import json, sys
from concurrent.futures import ProcessPoolExecutor
import mutants as mu
mu.code.clear()
mu.code.update({
 'original': [],
 'junction: y(theta_0+omega) instead of y(theta_0-omega)': [("y(arb(lo).union(arb(hi))-om)", "y(arb(lo).union(arb(hi))+om)")],
 'junction: downward zero proposed instead of the upward one': [("if f[i] < 0 <= f[i+1]][0]", "if f[i] >= 0 > f[i+1]][0]")],
 'junction: even modes scaled with sqrt(s)': [("+s_box*part(0)", "+s_box.sqrt()*part(0)")],
 'junction: a = om*tau': [("a, s_box = om/box(tau, E/W_TAU)", "a, s_box = om*box(tau, E/W_TAU)")],
 'junction: enclosure of the zero shifted by 1e-3': [("lo, hi = lo-2.0**-28, hi+2.0**-28", "lo, hi = lo+1e-3, hi+1e-3+2.0**-28")],
 '(vii): exact z_2 with the wrong sign of the imaginary part': [("exact = {2: acb(2, -1)/5, -2: acb(2, 1)/5}", "exact = {2: acb(2, 1)/5, -2: acb(2, -1)/5}")],
 '(vii): Q with e^{+ij omega}': [("sum((e(om, j)*z[j]*z[1-j]", "sum((e(om, -j)*z[j]*z[1-j]")],
 '(vii): sign test Q.real > 0': [("need(Q.real < 0, 'Re Q < 0')", "need(Q.real > 0, 'Re Q < 0')")],
 '(4.11): slope with the wrong sign': [("slope = dtau/d", "slope = -dtau/d")],
 '(4.11): slope reduced by a quarter': [("slope = dtau/d", "slope = dtau/d*3/4")],
 '(4.11): rho doubled': [("rho = up((", "rho = up(2*((").__class__((("rho = up(((first+second/2)/d+M*R)/(1-Z))", "rho = up(2*((first+second/2)/d+M*R)/(1-Z))")))],
 '(4.11): rho five times': [("rho = up(((first+second/2)/d+M*R)/(1-Z))", "rho = up(5*((first+second/2)/d+M*R)/(1-Z))")],
 'E twice as large in the sign tests (v)': [("e_tau, e_s = E/W_TAU, E/W_S", "e_tau, e_s = 2*E/W_TAU, 2*E/W_S")],
 'D_mid from the left node instead of the midpoint (A slightly worse)': [("D_mid = DH(centre(half), omega(half), cols); test_DH(D_mid, centre(half), omega(half)", "D_mid = DH(centre(arb(0)), omega(arb(0)), cols); test_DH(D_mid, centre(arb(0)), omega(arb(0))")],
})
mu.CELLS[:] = [0, 86, 200, 346, 347]
if __name__ == '__main__':
    jobs, names = [], []
    for name, subs in mu.code.items():
        s = mu.SRC
        for a, b in subs: assert s.count(a) >= 1, (name, a); s = s.replace(a, b)
        p = mu.W+'n_%02d.py' % list(mu.code).index(name); open(p, 'w').write(s)
        for i in ['J']+mu.CELLS: jobs.append((p, mu.DATA, i)); names.append(name)
    with ProcessPoolExecutor(6) as ex: res = list(ex.map(mu.run, jobs, chunksize=1))
    T = {}
    for n, r in zip(names, res): T.setdefault(n, []).append(r)
    for n, rs in T.items(): print('%-72s' % n, 'all pass' if all(r == 'ok' for i, r in rs) else 'fail: '+'; '.join('%s: %s' % (i, r.replace('NOT VERIFIED: ', '')) for i, r in rs if r != 'ok'))
