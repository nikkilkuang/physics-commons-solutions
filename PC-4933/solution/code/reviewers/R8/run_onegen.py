import sys, random, time
from onegen_family import *
rnd = random.Random(int(sys.argv[1])); NC = int(sys.argv[2]); t0 = time.time(); st = Counter(); mixed = 0; done = 0; ex = []; tors = 0
while done < NC and time.time() - t0 < 95:
    n = rnd.choice([2,3,4,6,8,9,12]); k, l = rnd.choice([(2,2),(2,2),(1,3),(3,1),(3,3),(2,4)])
    v = lambda: tuple(rnd.randint(-2, 2) for _ in range(3))
    gs = [v() for _ in range(k)]; hs = [v() for _ in range(l-1)]; hs.append(tuple(sum(g[i] for g in gs) - sum(h[i] for h in hs) for i in range(3)))
    if any(not any(x) for x in gs + hs) or any(not any(cross(g, h)) for g in gs for h in hs): continue
    nor = set()
    for g in gs:
        for h in hs: c = cross(g, h); d = math.gcd(*c); c = tuple(x//d for x in c); nor.add(max(c, tuple(-x for x in c)))
    if len(nor) < k*l: continue
    # size estimate
    size = 0
    for i, g in enumerate(gs):
        for j, h in enumerate(hs): size += sum(abs(det3(g, h, o)) for a, o in enumerate(gs) if a != i) + sum(abs(det3(g, h, o)) for b, o in enumerate(hs) if b != j)
    if size > 72: continue
    r = analyse(n, gs, hs, verbose=False); done += 1
    f = analyse(n, gs, hs, verbose=False, flip=rnd.randrange(k*l))
    st[(f'planes={k*l}', *(f'{a}={r[a]}' for a in ('alt','inv','meet','iso','nondeg','eq')), f"C=W1:{r['C'] == r['W']}", f"flipped sign: iso={f['iso']} (n={n if n == 2 else '>2'})")] += 1
    tors += any(quotient_map(g, h)[1] != (1, 1) for g in gs for h in hs); mixed += len(r['C']) > 1
    if not (r['alt'] and r['inv'] and r['meet'] and r['iso'] and r['nondeg'] and r['eq'] and r['C'] == r['W']): ex.append((n, gs, hs, r))
print('codes', done, 'with torsion in T/<g_i,h_j>:', tors, 'time', round(time.time()-t0)); print('EXCEPTIONS', len(ex), ex[:3])
for s, c in sorted(st.items()): print(c, s)
