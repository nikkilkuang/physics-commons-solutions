"""Tests of the partial-wave calculation of the graviton.   usage: pwtest.py maps E|B [Jmax]  |  bc E|B  |  need  |  invariance E|B [R]  |  tidefree
maps:       Ricci tensor of the background; the maps N (xi -> 2 nabla xi) and F (h -> div h - d tr h/2) take solutions to solutions through order M^3 T^2 (T^2: averaged over the direction)
bc:         prints the systems of equations for the boundary conditions: number of unknowns, of free parameters, residual
need:       (12) has no solution without the recoil (J = 1, parity -) or without the ghost term (J = 0) ; order T^0
invariance: sum_J (ln det fields - 2 ln det ghosts) + ln det v at one radius R does not change when the free parameters of the boundary conditions change (up to exp(-2R))
tidefree:   order M^3 without a tide: fields - 2 ghosts for each J against Regge-Wheeler + Zerilli (checks/tide_free.py) ; uses ../../data/partial_waves/low_E.json"""
import sys, os
from pwlow import *
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(HERE, '..', '..', 'data', 'partial_waves')
def maps(tide, Jm):
    ctx.prec = 600; tp = 1 if tide == 'E' else -1; pm = 18; t0 = time.time(); bg = Background(tide, arb(0), 16); o1, o2 = Ops(bg, 1, 0), Ops(bg, 2); mp_ = Maps(bg, o1, o2); C = {}; worst = 0
    print('Ricci tensor, largest entry per order (a,b) (order T^2: averages): %.1e' % max(bg.ricci_check().values()))
    def tow(rank, J, par):
        if (rank, J, par) not in C: C[rank, J, par] = solve_log(o1 if rank == 1 else o2, J, par, pm+10, tp, True, 2)
        return C[rank, J, par]
    for kind, src, tgt in (('N', 1, 2), ('F', 2, 1)):
        for J in range(Jm+1):
            for par in (1, -1):
                S = tow(src, J, par); G = tow(tgt, J, par)
                if S is None: continue
                pr = range(0, pm); rows, Ls, H0 = mp_.apply(kind, S, 0, None, tp, pr)
                if not rows: continue
                d0 = fdata(H0, Ls, S['s0'], 0); w = [test_image(H0, Ls, S['s0'], 0, [(G, (0, J), 0, d0, 1)], range(0, 9))]; combs2 = [(G, t, 2, d0, 1) for t in G['sol'] if t[0] == 2]
                for j in S['J1s']:
                    Gj = tow(tgt, j, par*tp)
                    if Gj is None: continue
                    rows1, Ls1, H1 = mp_.apply(kind, S, 1, j, tp, pr)
                    if not rows1: continue
                    d1 = fdata(H1, Ls1, S['s0'], 1); w.append(test_image(H1, Ls1, S['s0'], 1, [(Gj, (0, j), 0, d1, 1)]+([(G, (1, j), 1, d0, 1)] if (1, j) in G['sol'] else []), range(0, 9)))
                    if (1, J) in Gj['sol']: combs2.append((Gj, (1, J), 1, d1, w3j2(j, J, 1 if min(j, J) >= 1 else 0)))
                rows2, Ls2, H2 = mp_.apply(kind, S, 2, None, tp, pr); d2 = fdata(H2, Ls2, S['s0'], 2); w.append(test_image(H2, Ls2, S['s0'], 2, combs2+[(G, (0, J), 0, d2, 1)], range(0, 9)))
                m = max(x[0] for x in w); worst = max(worst, m); print('tide %s  %s  J=%d parity %+d : largest deviation %.0e (largest entry %.0e)   %.0fs' % (tide, kind, J, par, m, max(x[1] for x in w), time.time()-t0), flush=True)
    assert worst < 1e-150; print('maps: ok')
def bc(tide):
    b = BC(tide); r = b.solve_all(); print('tide %s: largest residual %.1e' % (tide, r)); assert r < 1e-150
def need():
    import pwbc; b = BC('E', log=False); full, lin = pwbc.mask0, b.linsolve
    def res(J, par): b.info = []; b.solve0(J, par); return max(x[4] for x in b.info)
    pwbc.mask0 = lambda J, par, a: (lambda x, y: x+y+1 <= a); r = [res(1, -1)]; pwbc.mask0 = full; r.append(res(1, -1))
    b.linsolve = lambda tag, nr, nc, mr, mc, mK, mG, *z: lin(tag, nr, nc, mr, mc, mK, (lambda i, j: False), *z); r.append(res(0, 1)); b.linsolve = lin; r.append(res(0, 1)); g = b.g0[0, 1][1]
    print('J=1, parity -: residual without recoil %.1e, with recoil %.1e ;  J=0: without ghost term %.1e, with it %.1e ; ghost term at order M: %s (tt), %s (rr)' % (*r, g[0, 0].mid().str(5, radius=False), g[1, 1].mid().str(5, radius=False)))
    assert min(r[0], r[2]) > 1 and max(r[1], r[3]) < 1e-150; print('need: ok')
def _sector(a):
    tide, rank, J, par, R0, JM = a; ctx.prec = 900; ops = Ops(Background(tide, arb(0), 20), rank, 0); pmax = int(4.3*R0+3*J+30); S = solve_log(ops, J, par, pmax, 1 if tide == 'E' else -1, J <= 3, 2)
    if S is None: return (rank, J, par), None
    ev = evaluate_log(S, [arb(R0)], pmax); return (rank, J, par), dict(ns=S['ns'], La=S['La'], J1s=S['J1s'], withK=J <= 3, ev={k: [pwreg.pack(m) for m in v] for k, v in ev.items()})
def invariance(tide, R0, nw=4):
    ctx.prec = 900; tp = 1 if tide == 'E' else -1; t0 = time.time(); JM = 5; Rs = [arb(R0)]
    with ProcessPoolExecutor(nw) as ex: E = dict(ex.map(_sector, [(tide, r, J, p, R0, JM) for J in range(JM+2, -1, -1) for r in (2, 1) for p in (1, -1)]))
    def total(b):
        s = arb(0)
        for rank, k, c in ((2, (b.k0, b.k1, b.k2), 1), (1, (b.g0, b.g1, b.g2), -2)):
            D = compose(E, rank, *k, Rs, tp)
            for J in range(JM+1): s = s+c*pwreg.combine(D, J, tide, 1)['32'][0]*arb(R0)
        return s, sum((x[1][3] for x in DetV(b).lndet(3).values()), arb(0))
    b = BC(tide, prec=900, nodes=20, log=False); b.solve_all(); s0 = total(b); print('tide %s, R = %d: %s   ln det v = %s   %.0fs' % (tide, R0, s0[0].mid().str(16, radius=False), s0[1].mid().str(6, radius=False), time.time()-t0), flush=True); tags = sorted({x[0] for x in b.info if x[3]}); skip = b.skip; worst = 0
    for t in tags+['all together']:
        if any(t.startswith(x) for x in skip): continue
        b.k0, b.g0, b.k1, b.g1, b.k2, b.g2 = {}, {}, {}, {}, {}, {}; b.info = []; b.rnd = random.Random(3); b.skip = skip if t == 'all together' else [x for x in tags if x != t]; r = b.solve_all(); s = total(b); d = float((s[0]+s[1]-s0[0]-s0[1]).mid()); worst = max(worst, abs(d))
        print('   %-28s residual %.0e  change of ln det: %-14s of ln det v: %-14s sum: %.1e' % (t, r, (s[0]-s0[0]).mid().str(8, radius=False), (s[1]-s0[1]).mid().str(8, radius=False), d), flush=True)
    assert worst < 1e-9; print('invariance: ok  %.0fs' % (time.time()-t0))
def tidefree():
    sys.path.insert(0, os.path.join(HERE, '..', 'checks')); sys.path.insert(0, os.path.join(HERE, '..')); import tide_free as tf; r = json.load(open(os.path.join(DATA, 'low_E.json')))['res']; mp.mp.dps = 40
    with ProcessPoolExecutor(5) as ex: C = {a: mp.mpf(c) for a, c in ex.map(tf.coef, [(k, l) for l in range(2, 7) for k in (-3, 'Z')])}
    for sd in r:
        for J in range(0, 7):
            x = mp.mpf(r[sd]['S']['2,%d' % J][1])-2*mp.mpf(r[sd]['S']['1,%d' % J][1])+(mp.mpf(r[sd]['lndetv'][str(J)][0]) if J <= 3 else 0); p = (2*J+1)*(C[(-3, J)]+C[('Z', J)]) if J >= 2 else mp.mpf(0)
            print('seed %-5s J=%d  fields - 2 ghosts + ln det v: %-24s Regge-Wheeler + Zerilli: %s' % (sd, J, mp.nstr(mp.chop(x, 1e-15), 18), mp.nstr(p, 18))); assert abs(x-p) < 1e-15
    print('tidefree: ok')
if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'maps': maps(a[1], int(a[2]) if len(a) > 2 else 3)
    elif a[0] == 'bc': bc(a[1])
    elif a[0] == 'need': need()
    elif a[0] == 'invariance': invariance(a[1], int(a[2]) if len(a) > 2 else 24)
    else: tidefree()
