"""Checks after verify/run.sh (written for this package; not part of the run).
1. The new logs in out/ against the run's stored logs in expected/ (information only: identical or not).
2. The run's scripts finished, and their own built-in checks passed.
3. Every number that proof.md Part I, README.md and the issue quote from these computations, recomputed from the
   JSON results in data/ and compared with the quoted value; the tolerance is one unit in the last quoted digit,
   far above round-off (independent quadratures agree to ~1e-10).
Exit status 0 iff all checks of 2 and 3 pass."""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA, OUT, EXP = (os.path.join(HERE, d) for d in ('data', 'out', 'expected'))
bad = 0


def rec(ok, msg):
    global bad
    bad += not ok
    print(('PASS  ' if ok else 'FAIL  ') + msg)


def load(name):
    with open(os.path.join(DATA, name), encoding='utf-8') as f:
        return json.load(f)


def read(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


def quoted(label, x, value, unit):
    rec(abs(x - value) <= unit, f'{label}: computed {x:.7g}, quoted {value:g} (tolerance {unit:g})')


print('1. logs against the run\'s stored logs (information)')
for name in sorted(os.listdir(EXP)):
    exp, got = read(os.path.join(EXP, name)), read(os.path.join(OUT, name))
    if name == 'mc_M20.txt':     # the stored log also holds a second, 'lab'-frame run of the run, not repeated here
        exp = ''.join(exp.splitlines(True)[:3])
    a, b = exp.splitlines(), got.splitlines()
    ndiff = sum(x != y for x, y in zip(a, b)) + abs(len(a) - len(b))
    print(f'INFO  {name}: ' + ('identical to the stored log' if got == exp else f'differs from the stored log in {ndiff} of {len(a)} lines'))

print('2. the run\'s scripts')
for name in sorted(os.listdir(OUT)):
    t = read(os.path.join(OUT, name))
    rec('Traceback' not in t and 'EXIT STATUS' not in t and 'FAIL' not in t, f'{name}: finished without error')
for name in ('barrier_bound.txt', 'barrier_period.txt', 'barrier_infinity.txt'):
    rec('ALL CHECKS PASSED' in read(os.path.join(OUT, name)), f'{name}: the script\'s own checks printed ALL CHECKS PASSED')
for name in sorted(n for n in os.listdir(OUT) if n.startswith('greybody')):
    err = float(read(os.path.join(OUT, name)).split('error')[-1])
    rec(err < 1e-8, f'{name}: flux conservation |A_in|^2 - |A_out|^2 = 1 holds to {err:.1e} (< 1e-8)')

print('3. quoted numbers')
bb, bi, bp = load('barrier_bound.json'), load('barrier_infinity.json'), load('barrier_period.json')
rc, fl, flc, mc = load('recoil.json')['photon+graviton'], load('fluxes.json'), load('fluxes_check.json'), load('mc_recoil_M20.json')
row = [r for r in bb['rows'] if r['tau'] == 0][0]           # empty surroundings (T = 0)
kappa, page, beta = row['kappa'], bb['page'], bb['beta']
quoted('kappa, photons + gravitons (Theorem 9)', kappa, 0.04255, 1e-5)
quoted('kappa, second quadrature', row['second'], 0.04255, 1e-5)
quoted('kappa, long-period limit in barrier_infinity.py', bi['limit'], 0.04255, 1e-5)
quoted('1 + kappa', 1 + kappa, 1.0425, 1e-4)
quoted('kappa/(1 + kappa)', kappa / (1 + kappa), 0.0408, 1e-4)
quoted('beta = S_rad/(S0 - S_BH)', beta, 1.4847, 1e-4)
quoted('S_BH(u_P)/S0 = beta/(1 + beta)', page, 0.5975, 1e-4)
rec(abs(page - beta / (1 + beta)) < 1e-12, f'S_BH(u_P)/S0 equals beta/(1+beta) ({page:.10f})')
quoted('largest deviation kappa S_BH(u_P)/(1 + kappa), in units of S0', row['deviation'], 0.0244, 1e-4)
rec(abs(row['deviation'] - kappa * page / (1 + kappa)) < 1e-12, 'largest deviation equals kappa/(1+kappa) * S_BH(u_P)/S0')
quoted('largest deviation, in % of the maximum S_BH(u_P) of the Page curve', 100 * row['deviation'] / page, 4.1, 0.1)
quoted('fall of S_BH per quantum that comes out', bb['quantum'], 5.92, 0.01)
quoted('largest growth of the deviation per quantum (D per quantum)', bb['per_quantum'], 0.252, 1e-3)
quoted('largest fall of the entropy per quantum, 5.92 + 0.252', bb['quantum'] + bb['per_quantum'], 6.17, 0.01)
quoted('kappa, photons alone', bb['photons'], 0.0441, 1e-4)
quoted('kappa, gravitons alone', bb['gravitons'], 0.0288, 1e-4)
kc = bi['without_c']['1e-05']
quoted('kappa without the modes c where Gamma < 1e-5 (assumption 5 only where Gamma >= 1e-5)', kc, 0.0438, 1e-4)
quoted('  the corresponding largest deviation kc/(1 + kc) * S_BH(u_P)/S0', kc / (1 + kc) * page, 0.025, 1e-3)
quoted('  in % of the maximum', 100 * kc / (1 + kc), 4.2, 0.1)
quoted('kappa without the modes c where Gamma < 1e-6', bi['without_c']['1e-06'], 0.0427, 1e-4)
p60 = [r for r in bp['rows'] if abs(r['period'] - 60) < 1][0]
quoted(f'kappa for a period of {p60["period"]:.2f} r_h, linear field near the hole (barrier_period.py)', p60['kappa'], 0.0427, 1e-4)
r163 = [r for r in bi['runs'][0]['rows'] if abs(r['period'] - 163) < 1][0]
quoted(f'kappa for a period of {r163["period"]:.2f} r_h, fields at null infinity only (barrier_infinity.py)', r163['kappa'], 0.0432, 1e-4)
# r_h ln S0 for a hole of one solar mass, in units of r_h (proof.md Part I, (B)): S0 = 4 pi (M_sun/m_P)^2,
# with the nominal solar mass 1.98847e30 kg (IAU) and the Planck mass 2.176434e-8 kg (CODATA 2018)
quoted('ln S0 for a hole of one solar mass', math.log(4 * math.pi * (1.98847e30 / 2.176434e-8) ** 2), 177, 1)
quoted('without assumption 5: largest deviation (beta - 1)/beta * S_BH(u_P)/S0', (beta - 1) / beta * page, 0.195, 1e-3)
quoted('alpha, photons + gravitons (dM/dt = -alpha/M^2)', rc['alpha'], 3.7475e-5, 1e-9)
quoted('t_ev/M0^3', rc['t_ev_over_M03'], 8895, 1)
quoted('t_P/t_ev', rc['t_page_over_tev'], 0.5381, 1e-4)
quoted('recoil: rms displacement per axis at the Page time, in units r0 sqrt(S0)', rc['C_page'], 56.0, 0.1)
quoted('recoil: rms displacement per axis at the end, in units r0 sqrt(S0)', rc['C_end'], 185.2, 0.1)
quoted('mass spread at the Page time, sqrt((d_E/4a)(1/mu^4 - 1)), Planck masses', math.sqrt(rc['d_E'] / (4 * rc['alpha']) * (1 / page ** 2 - 1)), 0.34, 0.01)
m = mc['mu']['0.773004']
rec(abs(m['sigma'] - rc['sigma_page_M02']) <= 3 * m['err'],
    f'Monte Carlo (M0 = 20, {mc["samples"]} holes): sigma at the Page time {m["sigma"]:.2f} +- {m["err"]:.2f} M0^2 '
    f'against the formula {rc["sigma_page_M02"]:.2f} M0^2 (within 3 standard errors)')
worst = max(abs(fl[f][k] / flc[f][k] - 1) for f in ('photon', 'graviton') for k in ('alpha', 's_rate', 'd_E', 'd_P'))
rec(worst < 1e-6, f'second greybody grid: photon and graviton fluxes agree to {worst:.1e} relative (< 1e-6)')
print('ALL CHECKS PASSED' if not bad else f'{bad} CHECK(S) FAILED')
sys.exit(1 if bad else 0)
