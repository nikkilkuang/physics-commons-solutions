"""The last sentence of rule (R3) in an interacting CFT: the critical three-state Potts chain (c = 4/5, velocity v = 3 sqrt(3)/2), with the matrix-product code of check_potts.py.

Two open chains of n = 72 sites are in their ground states and are joined at time 0, (a) by a slit, that is, by exp(-eps' H) with the Hamiltonian H of the joined chain, eps = v eps', or (b) by a coupling
that grows smoothly from 0 to 1 during the time D/v, centred at time 0.  At the time t with v t = 30 sites the joined chain is cut at the distance x from the link; S_m of one part.
The rule says that (a) and (b), with D = 2 eps or 4 eps, differ by a number of order c (1+1/m), for every m > 0.  For (a) the CFT gives the entropies without a free constant:
   S_m = (c/12)(1+1/m) log[(w(z)+w(z'))/(w'(z)w'(z'))^(1/2)] + K_m,  z = x - v t, z' = x + v t,  w = q + (q^2+eps^2)^(1/2),  q = (2n/pi) tan(pi z/2n)
(q takes the strips over the two chains to the two half-planes, w the half-planes with the slit to one).   K_m: from the ground state of 2n sites, where the bracket is (4n/pi) sin(pi d/2n) for a cut at the distance d from its end.
For m = 1/4 and 1/3 the Schmidt values that are cut off matter; for m >= 1/2 they do not.

Usage: python3 check_rule_potts.py slit EPS | smooth D | ground      EPS, D in sites; writes ../data/potts_rule_slit<EPS>.json, potts_rule_smooth<D>.json, potts_rule_ground.json      (5 to 25 min each)
       python3 check_rule_potts.py show                              prints the comparison and writes ../data/potts_rule_all.json
"""
import json, math, os, sys, time
import numpy as np
import check_potts as P
V, N, VT, CHI, CUT, MS = P.V, 72, 30., 260, 2e-11, (1/4, 1/3, 1/2, 1, 2, 3); FILE = '../data/potts_rule_{}.json'
def S(lam): p = np.concatenate(list(lam.values()))**2; p = p[p > 0]/p.sum(); return [float(-(p*np.log(p)).sum()) if m == 1 else float(np.log((p**m).sum())/(1 - m)) for m in MS]
def run(kind, size=0.):
    t0 = time.time(); bonds = (16, 32, 48, 64, 80, 80); name = kind + (f'{size:g}' if size else '')
    if kind == 'ground': psi, _ = P.ground(2*N, bonds)
    else:
        half, _ = P.ground(N, bonds); psi = P.join(half, half); P.cast(psi, np.complex128)
        if kind == 'slit': P.imaginary(psi, size/V, .02, CHI, 1e-13); P.evolve(psi, VT/V, CHI, CUT)
        else: P.TSW = size/V; P.evolve(psi, VT/V + P.TSW/2, CHI, CUT, [N - 1])
    out = dict(kind=kind, size=size, n=N, vt=VT, m=list(MS), x=list(range(1 - N, N)), S=[S(psi.lam[i]) for i in range(1, 2*N)], discarded=float(psi.err), bond=max(map(P.size, psi.lam)))
    json.dump(out, open(FILE.format(name), 'w')); print(f'{name}: S_m at the link {", ".join(f"{y:.4f}" for y in out["S"][N - 1])}; discarded weight {psi.err:.1e}, bond dimension {out["bond"]}; {time.time() - t0:.0f} s')
def show():
    read = lambda name: np.array(json.load(open(FILE.format(name)))['S']); w = 1 + 1/np.array(MS); f = P.CC/12*w; x = np.array([0, 5, 10, 15, 20]); at = N - 1 + x; txt = lambda a: ', '.join(f'{y:+.3f}' for y in a)
    g = read('ground'); d = np.arange(N//2, 3*N//2 + 1); K = np.mean([g[i - 1] - f*math.log(4*N/math.pi*math.sin(math.pi*i/2/N)) for i in d], axis=0); rows = []; print('m = 1/4, 1/3, 1/2, 1, 2, 3.  K_m: ' + txt(K))
    for eps in (1, 2, 4):
        q = lambda z: 2*N/math.pi*math.tan(math.pi*z/2/N); F = lambda z: q(z) + math.hypot(q(z), eps) if z > 0 else eps*eps/(math.hypot(q(z), eps) - q(z)); dF = lambda z: F(z)/math.hypot(q(z), eps)/math.cos(math.pi*z/2/N)**2
        s = read(f'slit{eps}')[at]; dev = s - np.array([f*math.log((F(y - VT) + F(y + VT))/math.sqrt(dF(y - VT)*dF(y + VT))) + K for y in x]); r = [(read(f'smooth{k*eps}')[at] - s)/w for k in (2, 4)]
        rows.append(dict(eps=eps, slit=s.tolist(), minus_formula=dev.tolist(), smooth=[v.tolist() for v in r]))
        print(f'eps = {eps}, cuts at x = 0, 5, 10, 15, 20: slit minus formula from {txt(dev.min(0))} to {txt(dev.max(0))}; (smooth minus slit)/(1+1/m), D = 2 eps: from {txt(r[0].min(0))} to {txt(r[0].max(0))}; D = 4 eps: from {txt(r[1].min(0))} to {txt(r[1].max(0))}')
    a, b = np.array([r['smooth'] for r in rows]), abs(np.array([r['minus_formula'] for r in rows])); out = dict(m=list(MS), x=x.tolist(), K=K.tolist(), rows=rows, difference=[a[..., 2:].min(), a[..., 2:].max()], formula=b[..., 2:].max(), difference_all=[a.min(), a.max()], formula_all=b.max())
    print(f'm >= 1/2: smooth minus slit between {out["difference"][0]:.3f} and {out["difference"][1]:.3f} times (1+1/m), slit against the formula within {out["formula"]:.3f}; all m: {a.min():.3f} to {a.max():.3f}, {b.max():.3f}'); json.dump(out, open(FILE.format('all'), 'w'), indent=0)
if __name__ == '__main__': show() if sys.argv[1] == 'show' else run(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 0.)
