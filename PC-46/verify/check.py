"""Tests on the outputs of verify/run.sh (PC-46).   Usage: python3 check.py OUTDIR

Written for this submission. It tests outputs and computes a few exact constants; it adds no mathematics.
- Every program must exit with status 0. The run's programs and the review's programs make their own exact,
  symbolic or interval assertions; their exit status is the primary test.
- The tests below check, in addition, that the printed values are the ones stated in proof.md. Exact statements
  (integers, rationals, symbolic factorizations, residual 0) are compared as strings. Floating-point values of the
  numerical tests are compared with tolerances far above round-off (relative 1e-8 or wider), not digit by digit.
- At the end it prints, from exact rational arithmetic, the constants quoted in proof.md Part I, README.md and the
  issue text.
"""
import math
import re
import sys
from fractions import Fraction as F
from pathlib import Path

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("out"))
results = []


def text(name):
    return (OUT / f"{name}.txt").read_text()


def test(name, desc, ok):
    results.append((bool(ok), name, desc))


def has(name, s, desc=None):
    test(name, desc or f"prints '{s[:90]}'", s in text(name))


def guarded(name, desc, f):
    try:
        test(name, desc, f())
    except Exception as e:  # a missing line counts as a failure
        test(name, f"{desc} [{type(e).__name__}: {e}]", False)


def line(name, start):
    for ln in text(name).splitlines():
        if ln.strip().startswith(start):
            return ln.strip()
    raise KeyError(f"{name}: no line starting with {start!r}")


def floats(s):
    return [float(x) for x in re.findall(r"[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?", s)]


def close(x, y, rel):
    return abs(x - y) <= rel * abs(y)


# --- every program exits 0 -------------------------------------------------------------------------------------
for ex in sorted(OUT.glob("*.exit")):
    test(ex.stem, "exit status 0", ex.read_text().strip() == "0")
test("run.sh", "15 programs ran", len(list(OUT.glob("*.exit"))) == 15)

# --- the run's programs ----------------------------------------------------------------------------------------
n = "rigid"   # (28): G > 0 by two exact Bernstein tables; decaying-mode normalization (16/5) M^5 c_1
has(n, "rigid comparison and Buchdahl identities passed; two sets of 16 positive Bernstein coefficients, "
       "minima [536/729, 1058/243]")
has(n, "decaying vacuum normalization passed")

n = "kerr_gauge"   # Kerr comparison data h = K(1+r/M), v = K
has(n, "exact Kerr pullback: radial-polar cross term, angular anisotropy and k0 vanish")
has(n, "h2/a^2 = M(r+M)/r^4,  -(h2+k2)/a^2 = M^2/r^4")
guarded(n, "finite-spin projections: both extrapolated relative errors < 1e-9 at both test points",
        lambda: all(max(floats(ln.split("errors")[1])) < 1e-9
                    for ln in text(n).splitlines() if "extrapolated relative errors" in ln)
        and sum("extrapolated relative errors" in ln for ln in text(n).splitlines()) == 2)

n = "ricci2"
has(n, "direct 4D co-rotating Ricci test: all axial and degree-two isotropy residuals zero")

n = "uniform_gap"   # (30a) and (30c) certificates
has(n, "vacuum continuation, Gauss series and both trial residuals verified symbolically")
has(n, "independent logarithmic Schwarzschild mode agrees at three radii")
has(n, "alpha=2/25: 2306 positive rational boxes, 315 Buchdahl exclusions, maximum depth 26, "
       "lower endpoints [4935613988, 1217380177935509] in units of 2^-48")
has(n, "pressure envelope, compactness <= 7081/17298, and widened comparison cone derived symbolically")
has(n, "alpha=9(1+c)/50: 6057 positive rational boxes, 1670 pressure exclusions, maximum depth 20, "
       "lower endpoints [2846959160, 365392321609, 49417836212174, 711551021741460] in units of 2^-48")

n = "pressure_gap"   # numerical test with three crossings of c = 1/4
guarded(n, "M/R = 0.2631891530 and max m/r = 0.3637344398 (relative 1e-8)",
        lambda: close(floats(line(n, "layered causal TOV").split("M/R=")[1])[0], 0.2631891530, 1e-8)
        and close(floats(line(n, "layered causal TOV").split("max m/r=")[1])[0], 0.3637344398, 1e-8))
guarded(n, "three crossings of c = 1/4 at radii 0.502404617, 1.152492787, 255.271725877 (relative 1e-7)",
        lambda: [close(a, b, 1e-7) for a, b in zip(floats(line(n, "c=1/4 crossing radii").split("radii")[1]),
                                                   [0.502404617, 1.152492787, 255.271725877])] == [True] * 3
        and len(floats(line(n, "c=1/4 crossing radii").split("radii")[1])) == 3)
guarded(n, "-M Q2/J1^2 = 2.788393101 and (30c) bound 1.050124505 on this star (relative 1e-8)",
        lambda: close(floats(line(n, "rigid -M Q2/J1^2=").split("=")[1])[0], 2.788393101, 1e-8)
        and close(floats(line(n, "rigid -M Q2/J1^2=").split("bound")[1])[0], 1.050124505, 1e-8))
guarded(n, "largest relative discrepancy of the independent integrations below 1e-10",
        lambda: floats(line(n, "rigid -M Q2/J1^2=").split("independent checks")[1])[0] < 1e-10)

# --- the review's programs -------------------------------------------------------------------------------------
n = "review_derive"
has(n, "done")
n = "review_reduce"
has(n, "x-dependence check: 0", "G^th_th - G^ph_ph is (1-x^2) times a function of r")
has(n, "x-dependence check rth: 0", "G^r_th is x sqrt(1-x^2) times a function of r")
n = "review_compare25"
has(n, "residual h-equation (25): 0", "residual 0 against the first equation of (25)")
has(n, "residual v-equation (25): 0", "residual 0 against the second equation of (25)")
has(n, "v2p minus (-nu_prime h2 + ...): 0", "Hartle's dv2/dr = -nu' h2 + ... with e^nu = -g_tt")

n = "review_sources"
for s in ("(24) verified from the first-order equation", "(26) verified",
          "vacuum homogeneous pair consistent with A,T ODEs", "(28) and the L numerator verified", "(30e) verified",
          "(30b) residuals (kappa): 0 0", "kappa-hat source residual: 0",
          "Gh affine in eta? True  Fv affine in eta? True"):
    has(n, s)

n = "review_riccati_buchdahl"
has(n, "Riccati supersolution identity: True")
has(n, "lower bound of numerator at Y=3c+z: 8*z")
has(n, "Buchdahl gap identity: True")

n = "review_lhat_endpoints"   # (30e): endpoint values of P_z, P_t for c <= 1/4
has(n, "-12*c**2*(12*c - 5) | 24*c*(6*c - 5)*(16*c - 5) | 5*(24*c**2 - 33*c + 10) | -10*(12*c - 5)")
for s in ("[5/12]", "[5/16, 5/6]", "[11/16 - sqrt(129)/48, sqrt(129)/48 + 11/16]"):
    has(n, s)
test(n, "all real roots of the four endpoint polynomials exceed 1/4 (5/12, 5/16, 5/6, 11/16 -+ sqrt(129)/48)",
     min(F(5, 12), F(5, 16), F(5, 6)) > F(1, 4) and 11 / 16 - math.sqrt(129) / 48 > 0.25)

n = "review_barrier"   # (30d), C_*, eta(C_*), (30a) at 4/9, vacuum A, T
has(n, "coef of t at z=Z: -(2*c - 1)*(448*c**3 + 208*c**2 + 140*c - 75)/25")
has(n, "b*(flow) at t=z=Z: 2048*c**5*(2*c - 1)*(24*c**2 + 26*c + 31)/625")
has(n, "poly decreasing; value at 1/4: 20")
has(n, "H at c=1/4,z=Z: 93*sqrt(2)/56  claimed 93 sqrt2/56 = True")
has(n, "C_* = 7081/17298")
has(n, "eta(C_*) = 29969397248/1471376745225")
has(n, "> 1/50: True")
has(n, "(30a) constant 2(1-2C)^2/(25C) at 4/9: 1/450")
has(n, "discriminant: 4*(2*c - 1)*(4*c - 1)")


def vacuum_lines():
    ok = []
    for ln in text(n).splitlines():
        if ln.startswith("C=") and "ODE residuals" in ln:
            res = floats(ln.split("residuals")[1].split(";")[0])
            hd, a = ln.split("r^3*hD(Q22) = ")[1].split(", A = ")
            ok.append(max(abs(x) for x in res) < 1e-30 and hd.strip() == a.strip())
    return len(ok) == 3 and all(ok)


guarded(n, "A, T solve the vacuum ODEs (residuals < 1e-30) and A = r^3 h_D (Hartle-Thorne Q_2^2 mode) at "
           "C = 0.05, 0.2, 0.4 to 15 digits", vacuum_lines)

n = "review_cert_flint"   # independent arb re-certification of the (30c) sources
guarded(n, "CERTIFIED: 6463 accepted, 1742 excluded boxes, max depth 20; minimum lower bounds F1 >= 5.5e-6, "
           "F2 >= 0.0107",
        lambda: line(n, "CERTIFIED").startswith("CERTIFIED: accepted 6463 excluded 1742 max depth 20")
        and floats(line(n, "CERTIFIED").split("F1,F2 =")[1])[0] >= 5.5e-6
        and floats(line(n, "CERTIFIED").split("F1,F2 =")[1])[1] >= 0.0107)

n = "review_hartle_numeric"   # numerical test of (30c) on 20 stars


def stars():
    rows = [ln for ln in text(n).splitlines() if "Qbar=" in ln]
    q = [floats(ln.split("Qbar=")[1])[0] for ln in rows]
    bd = [floats(ln.split("bound30c=")[1])[0] for ln in rows]
    c = [floats(ln.split(" C=")[1])[0] for ln in rows]
    return rows, q, bd, c


guarded(n, "20 stars, every one OK (Qbar > (30c) bound), no VIOLATION",
        lambda: len(stars()[0]) == 20 and all(r.endswith(" OK") for r in stars()[0])
        and "VIOLATION" not in text(n) and all(a > b for a, b in zip(stars()[1], stars()[2])))
guarded(n, "smallest Qbar 1.1277 at C = 0.3967 (rho = max(p,1), p_c = 5)",
        lambda: close(min(stars()[1]), 1.127704, 1e-5)
        and close(stars()[3][stars()[1].index(min(stars()[1]))], 0.39671, 1e-4))
guarded(n, "smallest (Qbar-1)/(bound-1) is 4.52",
        lambda: close(min((a - 1) / (b - 1) for a, b in zip(stars()[1], stars()[2])), 4.524, 1e-3))

n = "review_crosscheck_layered"   # the review's integrator on the run's layered benchmark
guarded(n, "M/R = 0.2631891530 and Qbar = 2.788393101 (relative 1e-8) at rtol 1e-10 and 1e-11",
        lambda: all(close(floats(ln.split("'M_R': np.float64(")[1])[0], 0.2631891530, 1e-8)
                    and close(floats(ln.split("'Qbar': np.float64(")[1])[0], 2.788393101, 1e-8)
                    for ln in text(n).splitlines() if "'Qbar'" in ln)
        and sum("'Qbar'" in ln for ln in text(n).splitlines()) == 2)

# --- report ----------------------------------------------------------------------------------------------------
print("=== check.py: tests of the printed values")
for ok, name, desc in results:
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {desc}")
npass = sum(ok for ok, _, _ in results)
print(f"{npass} of {len(results)} tests passed")

print()
print("=== constants quoted in proof.md Part I, README.md and the issue (exact rational arithmetic)")
Cs = F(7081, 17298)
eta_c = lambda C: 9 * (1 + C) * (1 - 2 * C) ** 2 / (50 * C)   # excess in (30c)
eta_a = lambda C: 2 * (1 - 2 * C) ** 2 / (25 * C)              # excess in (30a)
H2 = F(93 ** 2 * 2, 56 ** 2)                                     # H_*^2 with H_* = 93 sqrt(2)/56
print(f"C_* = (1 - 1/H_*^2)/2 = {(1 - 1 / H2) / 2} = {float(Cs):.5f} < 4/9 = {float(F(4, 9)):.5f}:",
      (1 - 1 / H2) / 2 == Cs and Cs < F(4, 9))
print(f"(30c) excess at C_*: 9(1+C)(1-2C)^2/(50C) = {eta_c(Cs)} = {float(eta_c(Cs)):.5f} > 1/50: {eta_c(Cs) > F(1, 50)}")
print(f"(30c) bound at C_*: 1 + {eta_c(Cs)} = {float(1 + eta_c(Cs)):.4f} > 51/50 = {float(F(51, 50))}")
print(f"(30c) bound at C = 1/4: {1 + eta_c(F(1, 4))}")
print(f"(30a) excess at C = 4/9: {eta_a(F(4, 9))}, bound 1 + 1/450 = {1 + eta_a(F(4, 9))}")
print(f"(30a) bound at C_*: 1 + 2(1-2C)^2/(25C) = {float(1 + eta_a(Cs)):.4f}")
print("both excesses are positive multiples of (1-2C)^2 and tend to 0 as C -> 1/2; (30c) excess at C = "
      + ", ".join(f"{k / 1000}: {float(eta_c(F(k, 1000))):.2e}" for k in (450, 490, 499)))
print("(30c) minimum lower endpoints, decimal: "
      + ", ".join(f"{v / 2 ** 48:.4g}" for v in (2846959160, 365392321609, 49417836212174, 711551021741460)))
print("(30a) minimum lower endpoints, decimal: " + ", ".join(f"{v / 2 ** 48:.4g}" for v in (4935613988, 1217380177935509)))
print("Kerr: -M Q2/J1^2 = 1")
print()
ok_all = npass == len(results)
print("RESULT:", "PASS" if ok_all else "FAIL")
sys.exit(0 if ok_all else 1)
