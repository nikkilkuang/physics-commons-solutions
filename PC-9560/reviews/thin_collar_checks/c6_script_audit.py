"""c6: audit of solution/checks/check_thin_collar.py (read only).
 (1) Part 3 iterates the EQUALITY case beta_{j+1} = C_5 8^(3j/2) beta_j^(3/2), beta_0 = delta_1 = C_5^-2 8^-6, which is an unstable fixed line: rounding errors are multiplied by 3/2 per step.
     Recompute e_j = log beta_j - (log delta_1 - 3 j log 8) in double precision exactly as in the script, and in high precision.
 (2) Part 1: do the test surfaces have contact with S (d = 0), and does graph(phi) overlap T in positive length?"""
import math, numpy as np, mpmath as mp
from mpmath import iv
iv.dps = 30; q = lambda a, b=1: iv.mpf(a)/iv.mpf(b); sq = iv.sqrt
for Lam in (1, 3, 10):
    M = q(2*Lam); s2 = M*64; ca = M*(1+s2/2)*4; ce = M*(s2/2)*4+M; cp = sq(M)*sq(2*ca*ce); C5 = sq(M*ca)*sq(iv.pi/8)*cp; d1 = 1/(C5**2*q(8)**6)
    C = float(C5.b); l0 = math.log(float(d1.a)); lb = l0; e = []
    for j in range(80): e.append(lb-(l0-3*j*math.log(8))); lb = math.log(C)+1.5*j*math.log(8)+1.5*lb
    print(f'Lam = {Lam}: rounding defect e_j at j = 10, 40, 60, 79: '+', '.join(f'{e[i]:.2e}' for i in (10, 40, 60, 79))+f'   one-step defect log C + l0/2 + 3 log 8 = {math.log(C)+l0/2+3*math.log(8):.2e}   (script accepts e_j <= 1e-9(1+j))')
    mp.mp.dps = 80; CC = mp.mpf(str(C5.mid)[1:-1].split(',')[0]) if False else mp.mpf(C); D = 1/(CC**2*mp.mpf(8)**6); b = D; good = True
    for j in range(80): good &= b <= mp.mpf(8)**(-3*j)*D*(1+mp.mpf(10)**-40); b = CC*mp.mpf(8)**(mp.mpf(3*j)/2)*b**mp.mpf(1.5)
    print('        high precision (80 digits), same equality case: beta_j <= 8^(-3j) delta_1 for j < 80:', good)
s = np.linspace(0, 1, 200001)
graph = lambda s: (2*s, 0.05+0.25*(2*s)**2); over = lambda s: (2*s+0.28*np.sin(4*np.pi*s), 0.08+0.44*s+0.03*np.sin(6*s)); eta = lambda r0, r1: (lambda r: np.clip((r1-r)/(r1-r0), 0, 1))
for nm, cu, ph in (('graph', graph, lambda r: .45*eta(.9, 1.6)(r)), ('overhang', over, lambda r: .36*eta(.8, 1.5)(r)), ('overhang, lower phi', over, lambda r: .22*eta(.5, 1.6)(r))):
    r, d = cu(s); f = ph(r)
    print(f'{nm:20s}: min d on T = {d.min():.3f} (contact with S: {bool(d.min() <= 0)}), share of T with |d - phi| < 1e-6: {np.mean(abs(d-f) < 1e-6):.1e}, max multiplicity of vertical lines in V: overhang inside V: {bool(np.any((np.diff(r) < 0) & (d[1:] < f[1:])))}')
