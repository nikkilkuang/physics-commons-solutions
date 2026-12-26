"""Tests the numbers printed by the checks of run.sh against stated tolerances (PC-7553, proof.md).

usage: python3 check.py OUTDIR      (OUTDIR holds <job>.txt and <job>.exit, as written by run.sh)

Each test prints: name | value | requirement | PASS or FAIL.  Exit code 1 if a job failed or is missing, or if a test fails.
The tolerances are far from the limit of double precision: every agreement bound is at least 6 times the printed
residual (most are several orders of magnitude larger), and a control (a deliberately wrong variant) must miss by a
stated amount, which it exceeds by a factor of 1.4 or more.  Where a residual is a discretisation error, the test asks
that it decreases with the resolution.
This script was written while the submission was prepared. The checks themselves are the run's scripts, unchanged, and
for the second claim also the audit agent's scripts indep_gb_balance*.py, sym_bending.py and sym_7770.py.
The exact (sympy) checks print residuals of exact expressions evaluated to 30 digits; they are tested against 1e-20 or 0.
"""
import os, re, sys

OUT = sys.argv[1]
FL = r"([-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?)"
results = []


def text(job):
    p = os.path.join(OUT, job + ".txt")
    return open(p).read() if os.path.exists(p) else ""


def val(job, pattern, k=1, n=0):
    """Group k of the n-th match of pattern (FL marks the numbers) in the output of job, as a float."""
    ms = list(re.finditer(pattern.replace("FL", FL), text(job)))
    if len(ms) <= n:
        raise LookupError("%s: no match for %r" % (job, pattern))
    return float(ms[n].group(k))


def test(name, f, req, ok):
    try:
        v = f()
        good = bool(ok(v))
        shown = ", ".join("%.3g" % x for x in v) if isinstance(v, tuple) else "%.4g" % v
    except Exception as e:  # missing output or unexpected format
        good, shown = False, "error: %s" % e
    results.append(good)
    print("%-74s | %-34s | %-26s | %s" % (name, shown, req, "PASS" if good else "FAIL"))


small = lambda b: (lambda v: abs(v) < b)
big = lambda b: (lambda v: abs(v) > b)
decreasing = lambda v: all(abs(a) > abs(b) for a, b in zip(v, v[1:]))

jobs = [l.split("|")[0] for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "run.sh")).read()
        .split('JOBLIST="')[1].split('"')[0].splitlines()] + ["slope_from_limit"]
for j in jobs:
    p = os.path.join(OUT, j + ".exit")
    code = open(p).read().strip() if os.path.exists(p) else "missing"
    results.append(code == "0")
    if code != "0":
        print("job %s: exit code %s | FAIL" % (j, code))
print("%d jobs, %d with exit code 0" % (len(jobs), sum(results)))
print()
print("%-74s | %-34s | %-26s | %s" % ("test", "value", "requirement", "result"))

# ---- deformation formulas (5.1), (5.2) and the section formula (6.1), off shell
J = "check_variation"
test("(5.1) d theta_k along l: residual", lambda: val(J, r"d theta_k along l FL"), "< 1e-10", small(1e-10))
test("(5.2) d theta_l along k: residual", lambda: val(J, r"d theta_l along k FL"), "< 1e-10", small(1e-10))
test("(5.1),(5.2) controls: without G_kl, without theta_k theta_l",
     lambda: (val(J, r"without G_kl FL"), val(J, r"without theta_k theta_l FL")), "both > 1e-2", lambda v: min(v) > 1e-2)
J = "check_graph_formula"
for D in (4, 5):
    test("(6.1) D=%d: max|formula - direct|" % D, lambda: val(J, r"D=%d: max\|formula - direct\| = FL" % D), "< 1e-10", small(1e-10))
    test("(6.1) D=%d: controls (one term changed or dropped)" % D,
         lambda: (val(J, r"D=%d:.*?instead of 2: FL" % D), val(J, r"D=%d:.*?thb/2: FL" % D)), "both > 1e-3", lambda v: min(v) > 1e-3)

# ---- the main theorem as a whole: D=4, quadratic Lagrangians, random Killing horizon, random ungauged perturbation
S_LINE = r"S\[g;C\].*?dS/de = FL\s+minus RHS: h=4e-3 FL, h=2e-3 FL"
ON_LINE = r"S_on .*?dS/de = FL\s+minus RHS: h=4e-3 FL, h=2e-3 FL"
CONTROLS = [r"clock 1\.1 V", r"L in place of L\^dagger", r"no clock term"]
for J in ("check_main_theorem_1", "check_main_theorem_2", "check_main_theorem_3"):
    test(J + ": Lemma 3, max|V - psi| on the equilibrium cut", lambda: val(J, r"Lemma 3: max\|V-psi\| FL"), "< 1e-6", small(1e-6))
    test(J + ": Lemma 3 control (L instead of L^dagger)", lambda: val(J, r"control \(L instead of L\^dagger\): max\|V-psi\| FL"), "> 1e-1", big(1e-1))
    test(J + ": equilibrium, max|S - Wald entropy|", lambda: val(J, r"below FL"), "< 1e-9", small(1e-9))
    test(J + ": dS/de of S[g;C] minus (3.1), h=2e-3", lambda: val(J, S_LINE, 3), "< 1e-8", small(1e-8))
    test(J + ": dS/de of S_on minus (3.1), h=2e-3", lambda: val(J, ON_LINE, 3), "< 1e-8", small(1e-8))
    for c in CONTROLS:
        test(J + ": control '%s' minus (3.1)" % c.replace("\\", ""), lambda: val(J, r"control: " + c + r".*?h=2e-3 FL"), "> 5e-3", big(5e-3))

seven = ["check_main_theorem_seed7_N19", "check_main_theorem_seed7_N27", "check_main_theorem_seed7_N35"]
test("seed 7, N = 19, 27, 35: dS/de of S[g;C] minus (3.1) decreases",
     lambda: tuple(val(J, S_LINE, 3) for J in seven), "decreasing in |.|", decreasing)
test("seed 7, N = 35: dS/de of S[g;C] minus (3.1)", lambda: val(seven[2], S_LINE, 3), "< 1e-7", small(1e-7))
test("seed 7: dS/de of S[g;C], N = 35 minus N = 27", lambda: val(seven[2], S_LINE, 1) - val(seven[1], S_LINE, 1), "< 1e-6", small(1e-6))
test("seed 7, N = 19, 27, 35: equilibrium max|S - Wald entropy| decreases",
     lambda: tuple(val(J, r"below FL") for J in seven), "decreasing in |.|", decreasing)
test("seed 7, N = 19, 27, 35: Lemma 3 max|V - psi| decreases",
     lambda: tuple(val(J, r"Lemma 3: max\|V-psi\| FL") for J in seven), "decreasing in |.|", decreasing)
J = "check_main_theorem_seed11_N27"
test("seed 11, N = 27: dS/de of S[g;C] minus (3.1), h=2e-3", lambda: val(J, S_LINE, 3), "< 1e-8", small(1e-8))
test("seed 11, N = 27: dS/de of S_on minus (3.1), h=2e-3", lambda: val(J, ON_LINE, 3), "< 1e-8", small(1e-8))
for J in seven + ["check_main_theorem_seed11_N27"]:
    test(J + ": smallest |control minus (3.1)|",
         lambda: min(abs(val(J, r"control: " + c + r".*?h=2e-3 FL")) for c in CONTROLS), "> 5e-3", big(5e-3))

J = "check_main_theorem_form24"
test("form24: (5.1) at finite departure, max error (finite differences)", lambda: val(J, r"\(5\.1\) max error FL"), "< 1e-5", small(1e-5))
test("form24: (5.2) at finite departure, max error (finite differences)", lambda: val(J, r"\(5\.2\) max error FL"), "< 1e-5", small(1e-5))
test("form24: dS/de with the form (2.4) minus that with (2.3) (main_theorem_3)",
     lambda: val(J, r"\(2\.4\): S\(0\) = FL, dS/de = FL", 2) - val("check_main_theorem_3", S_LINE, 1), "< 1e-8", small(1e-8))
test("form24: S(0) with (2.4) minus the Wald entropy (main_theorem_3)",
     lambda: val(J, r"\(2\.4\): S\(0\) = FL") - val("check_main_theorem_3", r"2pi int Q = FL"), "< 1e-8", small(1e-8))
J = "check_main_theorem_clock"
test("clock: normalisation a(x) not constant, change of dS/de", lambda: val(J, r"a\(x\) not constant.*?minus first line FL"), "< 1e-7", small(1e-7))
test("clock: controls (d_v omega coefficient halved, s^A dropped)",
     lambda: (val(J, r"halved.*?minus first line FL"), val(J, r"s\^A dropped.*?minus first line FL")), "both > 1e-2",
     lambda v: min(abs(x) for x in v) > 1e-2)
J = "check_main_theorem_balance"
test("balance (6.4) in GR at eps=0.15: difference of the two sides", lambda: val(J, r"difference FL"), "< 1e-8", small(1e-8))
test("balance: controls (1.1 V, L instead of L^dagger)",
     lambda: (val(J, r"controls: 1\.1V FL"), val(J, r"L instead of L\^dagger FL")), "both > 1e-3", lambda v: min(abs(x) for x in v) > 1e-3)

# ---- Kerr, cubic Lagrangian (Kerr is not a solution)
J = "check_kerr_equilibrium_local"
test("Kerr: max|L^dag V - theta_l| with V k = xi/kappa", lambda: val(J, r"max\|L\^dag V - theta_l\|\s+= FL"), "< 1e-10", small(1e-10))
test("Kerr: control L instead of L^dag", lambda: val(J, r"control \(L instead of L\^dag\): FL"), "> 1e-1", big(1e-1))
test("Kerr: max|L b - d(theta_k)/de|", lambda: val(J, r"max\|L b - d\(theta_k\)/de\|\s+= FL"), "< 1e-10", small(1e-10))
J = "check_kerr_equilibrium_critical"
test("Kerr: F[C] minus Wald entropy", lambda: val(J, r"F-Wald=FL"), "< 1e-9", small(1e-9))
test("Kerr: dF/de when the surface moves off H (Killing generator)", lambda: val(J, r"dF/de at Killing generator=FL"), "< 1e-7", small(1e-7))
test("Kerr: control (other generator)", lambda: val(J, r"control \(wrong V'\)=FL"), "> 1", big(1))
J = "check_kerr_equilibrium_hwz"
test("Kerr: dF/de for a random ungauged perturbation minus (3.1)", lambda: val(J, r"diff=FL"), "< 1e-9", small(1e-9))
test("Kerr: control without xi.theta", lambda: val(J, r"omit xi\.theta -> diff FL"), "> 1", big(1))
test("Kerr: control other generator, dF/de minus (3.1)",
     lambda: val(J, r"wrong generator V' -> dF/de=FL") - val(J, r"hwz: dF/de=FL"), "> 1", big(1))

# ---- two unrelated entropy forms; derivatives of the curvature (exact)
for J in ("check_two_forms_n10", "check_two_forms_n14"):
    test(J + ": value of (2.3) minus value of (2.4)", lambda: val(J, r"differences FL"), "< 1e-10", small(1e-10))
    test(J + ": controls (without th thb, without s^A)",
         lambda: (val(J, r"without th thb.*?off by FL"), val(J, r"without s\^A.*?off by FL")), "both > 1e-1",
         lambda v: min(abs(x) for x in v) > 1e-1)
test("two forms: first variations of (2.3) and (2.4) differ by, n = 10, 14",
     lambda: tuple(val(J, r"differences FL\s+FL", 2) for J in ("check_two_forms_n10", "check_two_forms_n14")), "decreasing in |.|", decreasing)
test("two forms: n = 14, first variations of (2.3) minus (2.4)", lambda: val("check_two_forms_n14", r"differences FL\s+FL", 2), "< 1e-7", small(1e-7))
J = "check_grad_curvature"
test("(nabla R)^2, exact: dF/de minus (3.1)", lambda: val(J, r"(?m)^difference = FL"), "= 0 (< 1e-12)", small(1e-12))
test("(nabla R)^2: F0 minus 2 pi Q0", lambda: val(J, r"F0 = FL") - val(J, r"2 pi Q0 = FL"), "< 1e-12", small(1e-12))
test("(nabla R)^2: controls (without xi.theta, other generator)",
     lambda: (val(J, r"without xi\.theta, difference = FL"), val(J, r"at e=0: difference = FL")), "both > 1",
     lambda v: min(abs(x) for x in v) > 1)

# ---- the generator is an output: Kerr, cuts off the horizon; the flow (6.2)
cones = ["check_cone_kerr_l6", "check_cone_kerr_l10", "check_cone_kerr_l14"]
test("cone Kerr: max|kappa V k - xi| at lmax = 6, 10, 14 decreases",
     lambda: tuple(val(J, r"max\|kappa V k - xi\| = FL") for J in cones), "decreasing in |.|", decreasing)
test("cone Kerr, lmax = 14: max|kappa V k - xi|", lambda: val(cones[2], r"max\|kappa V k - xi\| = FL"), "< 1e-8", small(1e-8))
test("cone Kerr, lmax = 14: max|r_T - r_+|", lambda: val(cones[2], r"max\|r_T - r_\+\| = FL"), "< 1e-9", small(1e-9))
test("cone Kerr, lmax = 14: area of T / area of horizon - 1", lambda: val(cones[2], r"area/A_H - 1 = FL"), "< 1e-10", small(1e-10))
J = "check_flow"
test("flow: largest difference of the three limits", lambda: val(J, r"largest difference of the three limits: FL"), "< 1e-4", small(1e-4))
test("flow: max|r - r_+| at the end, three starting sections",
     lambda: tuple(val(J, r"max\|r - r_\+\| at the end FL", 1, i) for i in range(3)), "all < 1e-4", lambda v: max(v) < 1e-4)
test("flow: rates of approach minus the rate from lambda_1",
     lambda: tuple(val(J, r"rate of approach FL", 1, i) - val(J, r"ln\(1 \+ dt lambda_1\)/dt = FL") for i in range(3)),
     "all |.| < 1e-3", lambda v: max(abs(x) for x in v) < 1e-3)

# ---- the HWZ limit at finite amplitude (S of (6.3), and S_on of Proposition 2)
J = "check_limit"
test("limit: S at eps=0 minus 2 pi int Q", lambda: val(J, r"eps=0\.000\s+S=FL") - val(J, r"2pi int Q\[xi/kappa\] = FL"), "< 1e-9", small(1e-9))
J = "slope_from_limit"
test("limit: slope from S alone minus HWZ, 3 to 6 points", lambda: tuple(val(J, r"slope-HWZ FL", 1, i) for i in range(4)),
     "decreasing in |.|", decreasing)
test("limit: slope from S alone (6 points) minus HWZ", lambda: val(J, r"points 6 .*?slope-HWZ FL"), "< 2e-5", small(2e-5))
hwz = lambda: val("check_limit", r"HWZ first variation = FL")
for J in ("check_oncut_l5", "check_oncut_l7"):
    test(J + ": S_on at eps=0 minus 2 pi int Q (check_limit)", lambda: val(J, r"eps=0\.0000 S_on=FL") - val("check_limit", r"2pi int Q\[xi/kappa\] = FL"),
         "< 1e-6", small(1e-6))
test("on cut: slope from 6 values of S_on minus HWZ, lmax = 5, 7",
     lambda: tuple(val(J, r"from 6 values of S_on: FL") - hwz() for J in ("check_oncut_l5", "check_oncut_l7")), "decreasing in |.|", decreasing)
test("on cut, lmax = 7: slope from 6 values of S_on minus HWZ", lambda: val("check_oncut_l7", r"from 6 values of S_on: FL") - hwz(), "< 1e-5", small(1e-5))
test("on cut: change of S_on under a change of frame, lmax = 5, 7",
     lambda: tuple(val(J, r"different frame, difference FL") for J in ("check_oncut_l5", "check_oncut_l7")), "decreasing in |.|", decreasing)

# ==== second claim: Gauss-Bonnet gravity (Theorem 9(b), 9(d), Proposition 6)
# ---- the run's checks
for D in (5, 6, 7):
    J = "check_gb_symbol_D%d" % D
    test("GB D=%d: principal part of L_GB minus (q/4 - lam G)" % D, lambda: val(J, r"GB: max\|symbol - \(q/4 - lam G\)\| = FL"), "< 1e-10", small(1e-10))
    test("GB D=%d: control, the same for Theta_JM" % D, lambda: val(J, r"JM: max\|symbol - \(q/4 - lam G\)\| = FL"), "> 1e-2", big(1e-2))
for D in (4, 5):
    J = "check_gb_identity_D%d" % D
    test("GB D=%d: (B.7), generic surface, both parts (not used in a proof)" % D,
         lambda: tuple(val(J, r"(?s)first part, residual FL.*?second part, residual FL", k) for k in (1, 2)), "both < 1e-10",
         lambda v: max(abs(x) for x in v) < 1e-10)
test("GB D=5: (B.7) control without the cubic terms", lambda: val("check_gb_identity_D5", r"control without the cubic terms FL"),
     "> 1e-4", big(1e-4))
J = "check_gb_identity_kerr"
test("GB: (B.3) on a non-round Kerr cut, residual", lambda: val(J, r"\(B\.3\) residual FL"), "< 1e-10", small(1e-10))
test("GB: (B.3) control without Z", lambda: val(J, r"control without Z FL"), "> 1e-1", big(1e-1))
GBL = r"n=\s*%d lhs FL rhs FL diff FL"
for J, ns, b in (("check_gb_balance_D5_2", (10, 14), 1e-9), ("check_gb_balance_D6_2", (10, 14), 1e-7)):
    test(J + ": (9.2) lhs minus rhs, n = %d, %d" % ns, lambda: tuple(val(J, GBL % n, 3) for n in ns), "decreasing in |.|", decreasing)
    test(J + ": (9.2) lhs minus rhs, n = %d" % ns[-1], lambda: val(J, GBL % ns[-1], 3), "< %g" % b, small(b))
test("check_gb_balance_D5_2: the two p=3 identities (vanish in D=5)",
     lambda: tuple(val("check_gb_balance_D5_2", r"n=14 .*?\(should vanish in D=5\): FL FL", k) for k in (1, 2)), "both < 1e-12",
     lambda v: max(abs(x) for x in v) < 1e-12)
d3 = (("check_gb_balance_D5_3a", 6), ("check_gb_balance_D5_3a", 8), ("check_gb_balance_D5_3b", 10), ("check_gb_balance_D5_3c", 12))
test("check_gb_balance D=5, 3 directions: lhs minus rhs, n = 6, 8, 10, 12", lambda: tuple(val(J, GBL % n, 3) for J, n in d3),
     "decreasing in |.|", decreasing)
test("check_gb_balance D=5, 3 directions, n = 12: lhs minus rhs", lambda: val("check_gb_balance_D5_3c", GBL % 12, 3), "< 1e-5", small(1e-5))
J = "check_bending"
BL = r"G\.n\.n measured: HWZ FL JM FL GB FL \| formula: HWZ FL JM FL GB FL"
test("bending, lam=0.2: max|JM coefficient measured - (10.11)|, 6 directions",
     lambda: max(abs(val(J, BL, 2, i) - val(J, BL, 5, i)) for i in range(6, 12)), "< 1e-5", small(1e-5))
test("bending, lam=0.2: max|(10.11)| over the 6 directions (JM bends)", lambda: max(abs(val(J, BL, 5, i)) for i in range(6, 12)),
     "> 1e-2", big(1e-2))
test("bending, lam=0.2: max|GB coefficient measured|, 6 directions", lambda: max(abs(val(J, BL, 3, i)) for i in range(6, 12)),
     "< 1e-5", small(1e-5))
test("bending, lam=0.2: second-order rate of F_GB minus prediction",
     lambda: val(J, r"lam=0\.2 .*?= FL FL FL\s+predicted for GB FL", 3) - val(J, r"lam=0\.2 .*?= FL FL FL\s+predicted for GB FL", 4),
     "< 1e-5", small(1e-5))
# ---- the audit agent's own checks (separate code, same model family)
J = "indep_gb_bd"
test("audit: Boulware-Deser, max|G_ab + lam H_ab| at two radii", lambda: tuple(val(J, r"max\|G_ab \+ lam H_ab\| = FL", 1, i) for i in range(2)),
     "both < 1e-12", lambda v: max(abs(x) for x in v) < 1e-12)
test("audit: Boulware-Deser control (sign of H flipped)", lambda: min(val(J, r"with -lam H: FL", 1, i) for i in range(2)), "> 1e-2", big(1e-2))
J = "indep_gb_killing"
test("audit: (B.3) on a bent cut of a random Killing horizon", lambda: val(J, r"max\|Kb - DcDc psi \+ Z psi\| = FL"), "< 1e-12", small(1e-12))
test("audit: (B.3) control (+Z)", lambda: val(J, r"control with \+Z: FL"), "> 1e-1", big(1e-1))
IB = r"N=\s*%d\s+dF/ds = FL\s+rhs = FL\s+diff = FL"
IC = r"(?s)N=\s*%d\s+dF/ds.*?controls: diff if Z dropped FL ; if 2W\.Z used FL ; if omega sign flipped in DcDc FL ; if W\.Kb/V term dropped FL"
for J, ns, b, cb in (("indep_gb_balance_seed9", (16, 24, 32), 1e-9, 1e-4), ("indep_gb_balance_seed3_amp035", (16, 24, 32), 1e-8, 1e-3)):
    test("audit D=5 %s: dF/ds minus rhs, N = %s" % (J[17:], ", ".join(map(str, ns))),
         lambda: tuple(val(J, IB % n, 3) for n in ns), "decreasing in |.|", decreasing)
    test("audit D=5 %s: dF/ds minus rhs, N = %d" % (J[17:], ns[-1]), lambda: val(J, IB % ns[-1], 3), "< %g" % b, small(b))
    test("audit D=5 %s: smallest control at N = %d" % (J[17:], ns[-1]),
         lambda: min(abs(val(J, IC % ns[-1], k)) for k in (1, 2, 3, 4)), "> %g" % cb, big(cb))
D6 = (("indep_gb_balance_D6_N16", 16), ("indep_gb_balance_D6_N20", 20), ("indep_gb_balance_D6_N24", 24))
test("audit D=6: dF/ds minus rhs, N = 16, 20, 24", lambda: tuple(val(J, IB % n, 3) for J, n in D6), "decreasing in |.|", decreasing)
# D=6: the residual is a discretisation error that falls by a factor of about 15 per step in N (4e-5, 3e-6, 2e-7 at
# N = 16, 20, 24); the bound at N = 24 is about 10 times the residual there.
test("audit D=6, N = 24: dF/ds minus rhs", lambda: val("indep_gb_balance_D6_N24", IB % 24, 3), "< 2e-6", small(2e-6))
test("audit D=6, N = 24: control without the 4-index term", lambda: val("indep_gb_balance_D6_N24", r"control: diff without it FL"), "> 1", big(1))
test("audit D=6, N = 24: smallest other control", lambda: min(abs(val("indep_gb_balance_D6_N24", IC % 24, k)) for k in (1, 2, 3, 4)),
     "> 1e-2", big(1e-2))
J = "sym_bending"
test("audit, exact: E_vv at orders 0 and 1", lambda: tuple(val(J, r"E_vv orders 0,1 \(should vanish\): FL FL", k) for k in (1, 2)),
     "both = 0", lambda v: v == (0.0, 0.0))
test("audit, exact: max|EL[F_GB] - psi(E_vv/4 + (1/4 - lam Z0)|K|^2)|", lambda: val(J, r"over random jets: FL"), "< 1e-20", small(1e-20))
test("audit, exact: smallest |EL[F_JM] - the same| (JM differs)",
     lambda: min(abs(val(J, r"EL\[F_JM\] - prediction = FL\)", 1, i)) for i in range(6)), "> 1e-3", big(1e-3))
test("audit, exact: EL depends on 3rd/4th jets (JM, GB)",
     lambda: 0.0 if re.search(r"depends on 3rd/4th jets: False ; EL\[F_GB\]: False", text(J)) else 1.0, "False, False", small(0.5))
test("audit, exact: coefficient of psi_CD in EL[F_JM] minus (10.11), 3 trials",
     lambda: max(abs(val(J, r"G\^CD of \(10\.11\)\| at d psi = 0, trial %d: FL" % i)) for i in range(3)), "< 1e-20", small(1e-20))
J = "sym_7770"
for lab, pat in (("c of (9.3) minus c from the quadratic form of B.4(c)", r"c\(9\.3\) - c\(B\.4c quadratic form\) = (\S+)"),
                 ("kappa R of Boulware-Deser minus the formula used", r"kappa R from BD minus formula used: (\S+)"),
                 ("D=5, #7770 units: E-MOTS rate - Thm 9(d) rate - d/dv[4lam/(1+4lam) v^2 h0'^2]", r"minus d/dv\[4 lam/\(1\+4 lam\) v\^2 h0'\^2\] = (\S+)"),
                 ("d/dv(S_GB - S_E-MOTS) + (rate_E - rate_GB)", r"\(rate_E - rate_GB\) =\s+(\S+)")):
    test("audit, sympy: " + lab, lambda: float(re.search(pat, text(J)).group(1)), "= 0", lambda v: v == 0)
test("audit, sympy: D=5 value of c is 1/(4(1+4 lambda))", lambda: 0.0 if "D=5: c = 1/(4*(4*lambda + 1))" in text(J) else 1.0, "found", small(0.5))

print()
n_fail = results.count(False)
print("%d tests and job checks, %d failed" % (len(results), n_fail))
print("ALL PASSED" if n_fail == 0 else "SOME FAILED")
sys.exit(1 if n_fail else 0)
