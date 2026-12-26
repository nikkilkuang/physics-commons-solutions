#!/usr/bin/env python3
"""Added while preparing this package (not part of the run). Compares the five saddles of (1) with the certified values of the earlier
submission OpenRSI-Foundation/physics-commons#6428 (Theorem 4, check_output.txt lines 21-27) at its benchmark (R2, L, Lambda) = (10, 5, 3), G = hbar = 1:
|u| = R2^2 Lambda/3 = 100, b = R1/R2 = 5, kappa = R2^2/8 = 25/2, K = 1. Its lapse is M = R1 R2 n = 500 n and its exponent is f(M) = kappa F(n).
Its labels: S0 = N-, S1 = N+, S2 = fifth saddle, S3 = Nbar+, S4 = Nbar-. Its Gamma^- / Gamma^+ are the left / right halves C_L / C_R, and its s = -1 is l -> iL.
The saddles are found here with mpmath (50 digits) from the numerator of dF/dn and labelled as in the text: N / Nbar by the sign of Im r_+, +/- by the sign of Re r_+.
At the end it also prints Re kappa F / K = (|u|/8) Re F at N- and N+ for |u| = 3, b = 5, the two values quoted in Section 4 of the run's write-up (proof.md, Part II)."""
import mpmath as mp
mp.mp.dps = 50
I = mp.mpc(0, 1)
mul = lambda A, B: [sum(A[i]*B[k-i] for i in range(len(A)) if 0 <= k-i < len(B)) for k in range(len(A)+len(B)-1)]
der = lambda A: [c*(len(A)-1-i) for i, c in enumerate(A[:-1])]
def saddles(U, b):
    u = mp.mpf(-U)
    P, Q = [(3*u+4)*u*b, -8*I*mp.pi*(u+1), -6*u*b, 8*I*mp.pi, -b], [u*b, -2*I*mp.pi, 0, 0]
    F = lambda n: I*b*mp.polyval(P, n)/mp.polyval(Q, n)
    radius = lambda n: -b*(1+u*n**2)/(2*n*(u*b*n-2*I*mp.pi))*mp.sqrt(U)      # r_+/L, equation (2e)
    num = [x-y for x, y in zip(mul(der(P), Q), mul(P, der(Q)))]                # n^2 (u b n - 2 pi i)^2 dF/dn / (i b), degree 6 with a zero at n=0
    saddle = {}
    for n in mp.polyroots(num[:-1], maxsteps=500, extraprec=400):
        z = radius(n); saddle['fifth' if abs(z.imag) < 1e-30 else ('N' if z.imag > 0 else 'Nbar')+('+' if z.real > 0 else '-')] = n
    return saddle, F
U, b, kappa, R1R2 = 100, 5, mp.mpf(25)/2, 500
saddle, F = saddles(U, b)
# #6428, check_output.txt: midpoint +/- radius of the real and imaginary parts (arb balls), M then f(M); M(S2) is printed there as purely imaginary
ref = {'S0': ('N-', (52.27459566, 3.34e-9), (-2.102357882, 3.59e-10), (0.683590487, 2.38e-10), (-4974.61656, 1.13e-6)),
       'S1': ('N+', (48.23150459, 5.7e-12), (-2.101131245, 4.21e-10), (0.683190695, 2.58e-10), (-4975.25754, 3.12e-6)),
       'S2': ('fifth', (0, 1e-30), (-4.159392359, 2.01e-10), (-2125952.09, 7.16e-4), (0, 9.06e-25))}
ok = True
print('saddle  ours   M = 500 n (ours)                          kappa F (ours)                                inside the balls of #6428')
for s, (ours, *balls) in ref.items():
    n = saddle[ours]; M = R1R2*n; f = kappa*F(n); vals = (M.real, M.imag, f.real, f.imag)
    inside = [abs(mp.mpf(v)-mp.mpf(c)) <= mp.mpf(r) for v, (c, r) in zip(vals, balls)]
    ok &= all(inside)
    print(f'{s:6s}  {ours:6s} {mp.nstr(M, 14):40s}  {mp.nstr(f, 14):44s}  {"yes" if all(inside) else "NO " + str(inside)}')
for s, t, ours in (('S3', 'S1', 'Nbar+'), ('S4', 'S0', 'Nbar-')):         # #6428: M3 = -conj(M1), M4 = -conj(M0), f conjugate
    d = abs(R1R2*saddle[ours]+mp.conj(R1R2*saddle[ref[t][0]])) + abs(kappa*F(saddle[ours])-mp.conj(kappa*F(saddle[ref[t][0]])))
    ok &= d < mp.mpf(10)**-30; print(f'{s:6s}  {ours:6s} = -conj of {t} in M, conj in f: difference {mp.nstr(d, 3)}')
print(f'at this point Re kappa F: N- {mp.nstr(mp.re(kappa*F(saddle["N-"])), 10)} > N+ {mp.nstr(mp.re(kappa*F(saddle["N+"])), 10)} (N- heavier, as stated in #6428 and in Section 4)')
# homology classes certified in #6428, Theorem 4(2), as coefficient vectors on (J_S0, ..., J_S4)
G = {('+', -1): (0, -1, 1, 0, 1), ('-', -1): (1, -1, 1, 0, 0), ('+', 1): (0, 0, 1, -1, 1), ('-', 1): (1, 0, 1, -1, 0)}
for h in '+-':
    d = tuple(x-y for x, y in zip(G[(h, -1)], G[(h, 1)])); ok &= d == (0, -1, 0, 1, 0)
    print(f'#6428 Gamma^{h}(s=-1) - Gamma^{h}(s=+1) = {d} on (J_S0..J_S4): only S1 = N+ and S3 = Nbar+, as in Theorem 1(b) and Theorem 3(c) (C_0: N+, Nbar+)')
s3, F3 = saddles(3, 5); w = [mp.re(F3(s3[k]))*3/8 for k in ('N-', 'N+')]  # kappa/K = |u|/8
ok &= [round(float(x), 3) for x in w] == [0.839, 0.765]
print(f'Section 4 of the write-up, |u|=3, b=5: Re kappa F/K = {mp.nstr(w[0], 6)} at N-, {mp.nstr(w[1], 6)} at N+ (quoted there as 0.839 and 0.765)')
print('SUMMARY compare_6428:', 'PASS' if ok else 'FAIL'); raise SystemExit(0 if ok else 1)
