import json, math, random
c = json.load(open('scratch/review_v1/B/work/cert.json')); o = json.load(open('scratch/review_v1/B/work/ind_all.json')); d = json.load(open('scratch/review_v1/B/solution/data/centers.json'))
f = float.fromhex; nd = [(math.pi/2 if x['omega'] == 'pi/2' else f(x['omega']), f(x['tau']), f(x['s'])) for x in d['nodes']]
mar = []
for i, r in enumerate(c):
    (oa, ta, sa), (ob, tb, sb) = nd[i], nd[i+1]; sl = (tb-ta)/(ob-oa)
    mar.append((min((oa*(sl-r['rho']/16))/(ta+r['E']/16)-1, (ob*(sl-r['rho']/16))/(tb+r['E']/16)-1), i))
print('authors: smallest relative margin of (4.11):', sorted(mar)[:3], ' largest', max(mar)); lo = min(mar)[1]
om = [r['margin'] for r in o]; print('mine: smallest relative margin', min((r['rel_margin'], r['cell']) for r in o), 'largest Z', max((r['Z'], r['cell']) for r in o), 'largest rho', max((r['rho'], r['cell']) for r in o), 'largest r', max((r['r'], r['cell']) for r in o))
print('margin of criterion (4.7) [1 - Y0/E - Z], authors, smallest:', min((1-r['Y0']/r['E']-r['Z'], i) for i, r in enumerate(c)))
print('|s| bound: max(s_a, s_b)+E/8 largest', max((max(nd[i][2], nd[i+1][2])+c[i]['E']/8, i) for i in range(348)), '; smallest s-E/8 on cells 0..346:', min((min(nd[i][2], nd[i+1][2])-c[i]['E']/8, i) for i in range(347)), '; smallest tau-E/16', min((min(nd[i][1], nd[i+1][1])-c[i]['E']/16, i) for i in range(348)))
random.seed(20261231); rnd = sorted(random.sample([i for i in range(348) if i not in (0, 10, 346, 347, lo)], 12)); print('random cells', rnd)
print('cell   omega_a     | authors:  Y0        Z0      Z       E         M      rho    margin | mine:  Y0        Z0      Z       r         M      rho    margin  ok')
for i in sorted({0, 10, lo, 346, 347, *rnd}):
    a, b = c[i], o[i]; print('%4d  %.8f | %.3e  %.4f  %.4f  %.3e  %6.2f  %.3f  %.3f | %.3e  %.4f  %.4f  %.3e  %6.2f  %.3f  %.3f  %s' % (i, nd[i][0], a['Y0'], a['Z0'], a['Z'], a['E'], a['M'], a['rho'], dict((j, m) for m, j in mar)[i], b['Y0'], b['Z0'], b['Z'], b['r'], b['M'], b['rho'], b['rel_margin'], b['okC'] and b['okD'] and b['okS']))
