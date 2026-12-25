"""Assembles the running coefficients C_E, C_B from (i) the stored near-zone loop data (../data/F32_*, magF32_*), (ii) the worldline-operator pieces
(checks/operator_piece.py), (iii) the exact outer-region numbers (checks/stationary_engine.py) and the Gauss-Bonnet numbers chat_E=-64/5, chat_B=0.
   C(fixed Killing frequency) = C_near - DC + (alpha chat + A)/4 ,   C(covariant, physical) = C_near - DC + alpha chat/4 + 3A/4 ,   A = T+X
   beta_X = d lambda_X/d ln mu = (C_X/4 pi) hbar r_h^3"""
import json, glob, os, sys, re, sympy as sp, mpmath as mp
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, 'checks')); R = sp.Rational; mp.mp.dps = 40
name = {0: 'scalar', 12: 'Weyl fermion', 1: 'photon', 2: 'graviton', 3: '2-form'}      # 12 stands for spin 1/2
files = {'F32': 'E', 'magF32': 'B'}
near = {}
for pre, tide in files.items():
    for s in name:
        v = {}
        for f in glob.glob(os.path.join(H, '..', 'data', '%s_s%d_*.json' % (pre, s))):
            j = json.load(open(f)); e = sp.Rational(j['eps'])
            if abs(e) > R(1, 10**5): continue
            v.setdefault(e, []).append((mp.mpf(j['F']), os.path.basename(f)))
        for e, l in v.items(): assert max(abs(a-l[0][0]) for a, _ in l) < mp.mpf(10)**-25, ('gauge dependence', l)
        assert len(v) == 2, (pre, s, list(v)); a = sum(l[0][0] for l in v.values())/2; q = sp.nsimplify(sp.Float(str(a), 30), rational=True, tolerance=1e-8); near[tide, s] = sp.Rational(q)
        print('near zone %s %-12s  F(+-eps) = %s   average %s -> %s   (%d gauge choices)' % (tide, name[s], '  '.join(mp.nstr(l[0][0], 16) for _, l in sorted(v.items())), mp.nstr(a, 14), near[tide, s], max(len(l) for l in v.values())))
DC = {('E', 0): R(1, 45), ('B', 0): R(1, 45), ('E', 3): R(181, 45), ('B', 3): -R(89, 45), ('E', 12): R(11, 360), ('B', 12): R(7, 720)}
# checks/operator_piece.py, operator_piece_spinor.py; zero for photon and graviton (solution.md, Sec. 5)
al = {0: R(1, 180), 12: R(7, 720), 1: -R(13, 180), 2: R(53, 45), 3: R(91, 180)}; chat = {'E': -R(64, 5), 'B': R(0)}
import stationary_engine as se, io, contextlib
A = {}
for tide in 'EB':
    b = io.StringIO()
    with contextlib.redirect_stdout(b): o = se.run(tide)
    for s in name: A[tide, s] = (o[name[s]][0]+o[name[s]][1])*(1 if tide == 'E' else -1)       # engine is normalised to the Euclidean invariant, B^2 = -T^2
print('\n%-5s %-13s %-9s %-9s %-9s %-10s | %-14s %-10s = %s' % ('tide', 'field', 'C_near', 'DC', 'alpha', 'A=T+X', 'C(fixed xi)', 'C(phys)', ''))
for tide in 'EB':
    for s in (0, 3, 12, 1, 2):
        c0 = near[tide, s]-DC.get((tide, s), 0); g = al[s]*chat[tide]; cx = c0+(g+A[tide, s])/4; cp = c0+g/4+3*A[tide, s]/4
        print('%-5s %-13s %-9s %-9s %-9s %-10s | %-14s %-10s = %.6f   beta/(hbar r_h^3) = %.6f' % (tide, name[s], near[tide, s], DC.get((tide, s), 0), al[s], A[tide, s], cx, cp, cp, cp/(4*sp.pi)))
