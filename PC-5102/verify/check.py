#!/usr/bin/env python3
"""Pass criteria for the outputs of run.sh (out/<name>.txt), one block per claim.

  python3 check.py            (from the folder verify/)

Written for this submission; it is not part of the run. The run's scripts print numbers, most of them without
assertions. Each criterion below tests what the write-up states, with a margin far above round-off, so that other
machines and library versions pass while a wrong result fails. Exit status 0 iff every criterion holds.
"""
import os, re, sys

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out')
F = r'[-+]?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?'
results = []


def text(name):
    p = os.path.join(OUT, name + '.txt')
    return open(p).read() if os.path.exists(p) else ''


def rec(ok, what):
    results.append(bool(ok))
    print(('PASS ' if ok else 'FAIL ') + what)


def nums(pattern, s):
    return [float(x) for x in re.findall(pattern, s)]


def safe(f, what):
    try:
        ok, detail = f()
    except Exception as e:  # a missing or garbled output fails the criterion
        ok, detail = False, f'output not parsed ({type(e).__name__}: {e})'
    rec(ok, what + ': ' + detail)


# 1. Exact computer algebra C1-C10 (Secs. 1, 4.5, 6.2, 8.1)
def c_closed():
    s = text('closed_forms')
    n = len(re.findall(r'^PASS ', s, re.M))
    return ('ALL PASS' in s and not re.search(r'^FAIL', s, re.M) and n >= 30), f'{n} PASS lines, no FAIL, "ALL PASS"'


safe(c_closed, 'closed forms C1-C10 (check_closed_forms.py)')


# 2. Identities in 40-digit arithmetic (Props. 1-3 and others, Sec. 8.1)
def c_ident():
    s = text('identities')
    lines = [l for l in s.splitlines() if l.startswith('M=')]
    res = nums(r'(\d(?:\.\d+)?e-\d+)', s)
    return (len(lines) == 5 and len(res) >= 60 and max(res) < 1e-20), \
        f'{len(lines)} points, {len(res)} residuals, largest {max(res):.1e} (criterion < 1e-20)'


safe(c_ident, 'structural identities in 40-digit arithmetic (check_identities.py)')


# 3. Sign of c (Theorem 6(a), Lemma 12)
def c_sign():
    s = text('growth_sign')
    d = nums(r'c/2mu - Omega L = (' + F + ')', s)
    t = re.findall(r'c = (' + F + r'), table (' + F + ')', s)
    big = re.search(r'(\d+) random bound retrograde orbits.*c > 0 for all', s)
    ok = len(d) == 2 and max(map(abs, d)) < 1e-8 and len(t) == 3 and all(abs(float(x) - float(y)) < 1e-9 for x, y in t) \
        and big and int(big.group(1)) >= 200000
    return ok, (f'circular orbits |c/2mu - Omega L| <= {max(map(abs, d)):.0e}; 3 generic orbits match the table; '
                f'c > 0 on {big.group(1) if big else 0} random orbits')


safe(c_sign, 'rate c of the m=0 growth (growth_sign.py)')


# 4. Stationary m=0 Lorenz-gauge problem: rate and kappa_0 against the closed forms (Theorems 6(a), 7)
def c_static():
    worst, n = 0.0, 0
    for q in ('a0.0_r8', 'a0.6_r8', 'a-0.6_r8', 'a0.8_r8', 'a-0.8_r8', 'a0.6_r6', 'a0.6_r10'):
        s = text('lorenz_static_' + q)
        b = re.search(r'growth rate b_H=(' + F + r')\s+closed form 2\(E-1/u\^t\)=(' + F + ')', s)
        k = re.search(r'kappa=(' + F + r')\s+closed form \(E-1/u\^t\)/M=(' + F + ')', s)
        bk = re.search(r'b_k=(' + F + r')\s+closed form -2M', s)
        if not (b and k and bk):
            return False, f'{q}: lines missing'
        worst = max(worst, abs(float(b.group(1)) - float(b.group(2))), abs(float(k.group(1)) - float(k.group(2))),
                    abs(float(bk.group(1)) + 2))
        n += 1
    return n == 7 and worst < 1e-7, f'{n} orbits; largest deviation from the closed forms {worst:.1e} (criterion < 1e-7)'


safe(c_static, 'm=0 rate c and kappa_0 from the stationary problem (lorenz_static.py)')


# 5. Closed-form final state of m=1 (Theorem 3; table in Sec. 8.4)
def c_final():
    out = []
    for q in ('a0.0_r8', 'a0.6_r8', 'a0.6_r12', 'a-0.8_r8_J24'):
        r = nums(r'minus closed form: ' + F + r' \(relative (' + F + r')\)', text('final_state_' + q))
        if len(r) != 6 or not (max(r[3:]) < 1e-5 and r[-1] < r[0] / 10):
            return False, f'{q}: relative remainders {r}'
        out.append(f'{r[-1]:.1e}')
    return True, 'relative remainder at the last time ' + ', '.join(out) + ' (criterion < 1e-5 over the second half, and 10 times below the first value)'


safe(c_final, 'm=1 final state against the closed form, nothing fitted (test_final_state.py)')


# 6. Cures (i) against the plain switch-on (Sec. 8.4)
def c_cures():
    s = text('cures')
    rows = {}
    for l in s.splitlines():
        m = re.match(r'a=0\.6 r0=8\.0 (HCG|LG)\s+(erf|free)\s', l)
        if m:
            rows[m.groups()] = (nums(r'\|u-u_per\|=(' + F + ')', l), float(re.search(r'\|u_per\|=(' + F + ')', l).group(1)))
    if len(rows) != 4:
        return False, f'{len(rows)} rows'
    det = []
    for g in ('HCG', 'LG'):
        e, ue = rows[(g, 'erf')]
        f, uf = rows[(g, 'free')]
        if not (len(e) == 4 and len(f) == 4 and e[-1] > 30 * ue and e[-1] > 3 * e[0] and max(f[1:]) < 1e-5 * uf):
            return False, f'{g}: plain {e}, momentum-free {f}'
        det.append(f'{g}: plain switch-on {e[-1]:.1e}, momentum-free {max(f[1:]):.1e} (|h_per| {uf:.1f})')
    return True, '; '.join(det) + ' at t <= 4000M (criteria: plain > 30 |h_per| and growing; momentum-free < 1e-5 |h_per| after 1000M)'


safe(c_cures, 'cure (i), momentum-free switch-on (cures_m1.py)')


# 7. Cure (iii), one projection (Sec. 8.4)
def c_proj():
    s = text('projection')
    raw = re.findall(r'raw\s+: (.*)\(\|u_per\|=(' + F + r')\)', s)
    pro = re.findall(r'projected at t=400: (.*)\(\|u_per\|=(' + F + r')\)', s)
    amp = nums(r'separate field solve: relative difference (' + F + ')', s)
    beta = re.search(r'-beta\^-=(' + F + r')(' + F + r')i\s+closed form: ' + F + F + r'i\s+(' + F + ')(' + F + ')i', s)
    if len(raw) != 4 or len(pro) != 4 or len(amp) != 4 or not beta:
        return False, f'{len(raw)} raw, {len(pro)} projected, {len(amp)} amplitude lines'
    P = [(nums(r'\|u-u_per\|=(' + F + ')', p[0]), float(p[1])) for p in pro]  # values at t = 500, 1000, 2000, 4000
    R = [(nums(r'\|u-u_per\|=(' + F + ')', r[0]), float(r[1])) for r in raw]
    worst = max(v[-1] / u for v, u in P)
    nogrow = max(v[-1] / v[1] for v, _ in P)
    growth = min(v[-1] / u for v, u in R)
    lin = min(v[-1] / v[1] for v, _ in R)
    b = [float(x) for x in beta.groups()]
    db = abs(complex(b[0], b[1]) - complex(b[2], b[3])) / abs(complex(b[2], b[3]))
    ok = worst < 5e-2 and nogrow < 1.2 and growth > 30 and lin > 3 and max(amp) < 1e-5 and db < 1e-4
    return ok, (f'without projection |h-h_per| at 4000M >= {growth:.0f} |h_per| and >= {lin:.1f} times its value at 1000M; '
                f'with projection <= {worst:.1e} |h_per| at 4000M and at most {nogrow:.2f} times its value at 1000M '
                f'(HCG and LG, with and without random data); particle share of the amplitudes {max(amp):.1e}; '
                f'beta^- vs closed form {db:.1e} (criteria > 30, > 3, < 5e-2, < 1.2, < 1e-5, < 1e-4)')


safe(c_proj, 'cure (iii), one projection with the dual zero modes (projection.py)')


# 8. Lorenz-gauge recovery, Theorem 5(a) (Sec. 8.5)
def c_lg():
    r0 = nums(r'\|HCG\+L_xi g - LG\|/\|LG\|: (' + F + ')', text('run_lg_m0_J14'))
    r1 = nums(r'\|HCG\+L_xi g - LG\|/\|LG\|: (' + F + ')', text('run_lg_m1_J14'))
    ok = len(r0) == 25 and len(r1) == 25 and r0[-1] < 1e-8 and r1[-1] < 1e-5
    return ok, f'J=14, at 1000M: m=0 {r0[-1]:.1e}, m=1 {r1[-1]:.1e} (criteria < 1e-8, < 1e-5; the run: 1.7e-10, 1.7e-7)'


safe(c_lg, 'h + L_xi g against a direct LGc evolution (run_lg.py)')


# 9. Redshift from the periodic solutions against the published values (Table 3)
def c_freq():
    det, ok = [], True
    for q in ('a0.0_r8.0', 'a0.6_r8.0', 'a-0.6_r8.0', 'a0.8_r8.0', 'a-0.8_r8.0', 'a0.6_r6.0', 'a0.9_r8.0'):
        m = re.search(r'rel\.diff ((?:\s*' + F + '){6})', text('freq_' + q))
        if not m:
            return False, f'{q}: no fits'
        d = [float(x) for x in m.group(1).split()]
        ok = ok and max(abs(d[1]), abs(d[2])) < 5e-7 and max(map(abs, d)) < 1e-5
        det.append(f'{q}: {max(abs(d[1]), abs(d[2])):.1e} / {max(map(abs, d)):.1e}')
    return ok, ('relative difference to the published Delta z, 4- and 5-term fits from l=8 / all six fits: ' + '; '.join(det)
                + ' (criteria < 5e-7 / < 1e-5)')


safe(c_freq, 'Delta z for the seven orbits of Table 3 (freq.py)')


# 10. Evolved production modes against the periodic solutions of the same discrete equations (Sec. 8.7)
def c_td():
    s = text('assemble_td_a0.6_r8.0')
    d = dict((int(m), float(v)) for m, v in re.findall(r'(\d+):(' + F + ')', s.split('max_l |H_td - H_fd|:')[1].splitlines()[0]))
    T = [re.search(r'T=(\d+)', text('td_m' + str(m))).group(1) for m in (1, 2, 12)]
    ok = sorted(d) == [1, 2, 12] and d[1] < 1e-8 and d[2] < 1e-11 and d[12] < 1e-11
    return ok, (f'max_l |H_td - H_fd|: m=1 {d[1]:.1e}, m=2 {d[2]:.1e}, m=12 {d[12]:.1e} (criteria < 1e-8, < 1e-11, < 1e-11); '
                f'run lengths {T[0]}M, {T[1]}M, {T[2]}M')


safe(c_td, 'three production modes, a=0.6M, r0=8M, J=30 (production.py, assemble_td.py)')


# 11. Lorenz-gauge F^r against arXiv:2611.03888 (table in Sec. 8.7)
def c_force():
    det, ok = [], True
    for q in ('a0.0_r8.0', 'a0.6_r8.0', 'a-0.6_r8.0', 'a0.6_r6.0', 'a0.9_r8.0'):
        s = text('lorenz_force_' + q)
        fits = re.findall(r'tail fit l=(\d+)\.\.\d+, (\d) terms:.*F\^r\(Lorenz\)=(' + F + r')\s+rel\. diff\. (' + F + r')\s+\((' + F + r') of the published error\)', s)
        dm = re.search(r'dM=(' + F + r')\s+closed form -Om L\s+=(' + F + ')', s)
        if len(fits) != 4 or not dm:
            return False, f'{q}: {len(fits)} fits'
        five = [f for f in fits if f[0] == '8' and f[1] == '5'][0]
        spread = max(abs(float(f[3])) for f in fits)
        ok = ok and abs(float(five[4])) <= 1.0 and spread < 2e-6 and abs(float(dm.group(1)) - float(dm.group(2))) < 1e-8
        det.append(f'{q}: {float(five[4]):+.2f} / {spread:.1e}')
    return ok, ('5-term fit in units of the published error / largest relative difference of the four fits: ' + '; '.join(det)
                + ' (criteria |.| <= 1 / < 2e-6; m=0 mass shift equal to -Omega L to 1e-8)')


safe(c_force, 'F^r from the periodic solutions (lorenz_force.py fd)')



# 12. Discrete stability at a=0.6M, m=2 (Sec. 7.2; supplement Sec. S18): the semi-discrete generator has growing grid
# modes, and the implicit step removes them only for steps that are not too small
def c_step():
    g = [re.search(r'largest: \((' + F + '),(' + F + r')\)', text('step_generator_J' + J)) for J in '34']
    r = dict((float(h), float(v)) for h, v in re.findall(r'h=(' + F + r'): largest net growth rate of the scheme (' + F + ')', text('step_small')))
    if not all(g) or sorted(r) != [0.005, 0.01, 0.02, 0.05, 0.1, 0.5] or \
            not all('no form with this gamma' in text('step_generator_J' + J) for J in '34'):
        return False, 'output incomplete'
    re_, im_ = [float(x.group(1)) for x in g], [abs(float(x.group(2))) for x in g]
    ok = all(0.05 < x < 0.3 for x in re_) and all(200 < y < 280 for y in im_) \
        and all(r[h] > 0.03 for h in (0.005, 0.01, 0.02, 0.05)) and all(abs(r[h]) < 1e-8 for h in (0.1, 0.5))
    return ok, (f'largest growth rate of the semi-discrete generator {re_[0]:.3f}/M (J<=3), {re_[1]:.3f}/M (J<=4) at |Im| '
                f'{im_[0]:.0f}/M, {im_[1]:.0f}/M; net growth of the scheme for steps 0.005M-0.05M: '
                + ', '.join(f'{r[h]:.3f}' for h in (0.005, 0.01, 0.02, 0.05)) + f'/M; for 0.1M and 0.5M: {r[0.1]:.0e}, {r[0.5]:.0e}/M '
                '(criteria: generator 0.05-0.3/M at |Im| 200-280/M, so that no dissipative form exists; scheme > 0.03/M for the small '
                'steps, |.| < 1e-8/M for the large ones)')


safe(c_step, 'semi-discrete grid modes and the step threshold, a=0.6M, m=2 (step_generator.py, step_small.py)')

print(f'{sum(results)} of {len(results)} criteria hold')
sys.exit(0 if all(results) and len(results) == 12 else 1)
