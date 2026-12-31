import ind_midrad as m
from concurrent.futures import ProcessPoolExecutor
nodes, N = m.load('scratch/review_v1/B/solution/data/centers.json'); C = [0, 6, 10, 32, 65, 69, 86, 100, 136, 140, 141, 159, 232, 300, 343, 346, 347]
def f(a): i, dn = a; r = m.verify(nodes[i], nodes[i+1], N[i]+dn, i == 347, 40, 12); return i, dn, r['okC'] and r['okD'] and r['okS'], round(r['Z'], 4), r['r'], round(r['rho'], 3), round(r['rel_margin'], 3)
if __name__ == '__main__':
    with ProcessPoolExecutor(6) as ex: R = list(ex.map(f, [(i, dn) for dn in (6, 20) for i in C]))
    for dn in (6, 20): S = [r for r in R if r[1] == dn]; print('N + %d: verified %d of %d; max Z %.4f, min margin %.3f' % (dn, sum(r[2] for r in S), len(S), max(r[3] for r in S), min(r[6] for r in S)))
