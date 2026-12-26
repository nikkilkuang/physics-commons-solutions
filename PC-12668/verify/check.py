"""Test the outputs of verify/run.sh against the numbers stated in README.md and proof.md.

Usage: python3 check.py OUTDIR   (run.sh calls it at the end). Exit status 0 if every test passes, 1 otherwise.
Added during preparation of this submission. It reads the saved outputs and recomputes nothing except the elementary
comparisons written below (rational arithmetic with fractions.Fraction, and float comparisons of printed values).
"""
import re
import sys
from fractions import Fraction as F
from pathlib import Path

OUT = Path(sys.argv[1])
JOBS = ["pencil_algebra", "pencil_5d_components", "pencil_axial_physical", "pencil_axial_unreduced",
        "static_electric", "cotton", "axial_rigidity", "axial_lift", "axial_dipole", "axial_turns", "axial_minimum",
        "review_555", "toric_profile", "toric_small_slope", "toric_large_slope", "toric_quartic", "review_toric",
        "lifting", "review_kl_k2", "selection_shooting", "part1_algebra", "family_certificate", "family_covariant",
        "family_tensor", "k2_bound", "k2_galerkin", "index", "bf_enclosures"]
failed = []


def test(name, ok, what):
    print(("PASS " if ok else "FAIL ") + name + ": " + what)
    if not ok:
        failed.append(name)


def text(name):
    return (OUT / f"{name}.txt").read_text()


def has(name, *pieces):
    t = text(name)
    for p in pieces:
        test(name, p in t, f"prints {p!r}")


def nums(s):
    return [float(x) for x in re.findall(r"[-+]?\d+\.\d+(?:e[-+]?\d+)?", s)]


print("Exit status of every program")
for j in JOBS:
    code = (OUT / f"{j}.exit").read_text().strip()
    test(j, code == "0", f"exit status {code}")

print("\nTheorem A: the static mass pencil and its lifts (der. §§6-7, §110)")
has("pencil_algebra", "Angular Hessian, general-dimensional warp condition and zero-mean flux identity verified.",
    "Quartic Legendre transformation and exact round quadrupole trial verified.")
has("pencil_5d_components", "Full Einstein-tensor trace correction of the unrestricted test verified.")
pairs = re.findall(r"relative errors ([\d.e+-]+), ([\d.e+-]+)", text("pencil_5d_components"))
errs = [float(x) for pair in pairs for x in pair]
test("pencil_5d_components", len(errs) == 6 and max(errs) < 1e-12, f"6 off-shell 5D residuals, largest {max(errs):.2e}")
has("pencil_axial_physical", "finite quartic p=.003, basis 8/12, physical masses 2.28479978048e-07",
    "Maxwell mild, basis 12/17, physical masses -0.0597436412367", "Maxwell larger, basis 22/28, physical masses -0.0502176384388")
has("pencil_axial_unreduced", "original five-dimensional mass 2.28479947814e-07", "original five-dimensional mass -0.0597436411765")
a, b = 2.28479947814e-07, 2.28479978048e-07
test("pencil_axial_unreduced", abs(a - b) < 3.1e-14, f"unreduced 5D mass at p=.003 within 3.1e-14 of the 8/12 estimate ({abs(a-b):.2e})")
has("axial_lift", "Exact ADM Hessian, physical warp cross row, both Jacobi identities, weighted potential identity, "
    "and discriminant 7/32 verified.", "stationary trial=-0.896677672", "stationary trial=-11.263926870",
    "stationary trial=-24.544304837")
has("axial_dipole", "dipole mass trial N/K=-0.0413303954", "dipole mass trial N/K=-0.0391407189")

print("\nTheorem A: staticity, symmetry alternatives (§145, der. §58)")
has("static_electric", "Null alignment, cubic response, invariants and radial divergence verified symbolically.")
w = [float(x) for x in re.findall(r"(?:discrepancy|worst error) ([\d.e+-]+)\.", text("static_electric"))]
test("static_electric", len(w) == 2 and max(w) < 1e-12, f"two numerical cross-checks, largest error {max(w):.1e}")
has("cotton", "two intrinsic Cotton components: -864/3125 55296/3125",
    "The physical angular Einstein identity and the logarithmic concavity identity hold for arbitrary leaf curvature.")

print("\nTheorem A: axial (cohomogeneity-one) throats (der. §57, §§150, 153)")
has("axial_rigidity", "Polynomial evolution, weighted identity and pole barrier verified; global bracket lower bound 73/39")
eq = [float(x) for x in re.findall(r"first equator t=([-\d.]+)", text("axial_rigidity"))]
test("axial_rigidity", len(eq) == 7 and max(eq) < 0, f"7 pole shots, t < 0 at the first equator (largest {max(eq)})")
has("axial_turns", "Exact axial dynamics, cosmological current, pole barrier, and integrand sign verified.",
    "s=0.218, pole u=-0.15: smallest sampled t=-0.159194124, equatorial t=0.108160499")
has("axial_minimum", "Rational signed-source margin at least 0.9747989197",
    "form=-2.479688535", "form=-4.473917186", "form=-4.097413919")
has("review_555", "identity (555) residual: 0", "matches claim: True")
eb = float(re.search(r"error bound .* = ([\d.]+)", text("review_555")).group(1))
test("review_555", eb < 0.026, f"error bound {eb} < 0.026 at e = 10^-4 (claim of §153)")

print("\nTheorem A: toric (two-circle) throats and the round throat (§§147-149)")
has("toric_profile", "integrals 17/6, 411/5, mass slope 75/76",
    "Trace-reversed circle equation, full constrained three-field action, axis terms and trial reduction: exact.",
    "Round control at four radii, together with the analytic RN value 8 p d/3.")
up = [float(x) for x in re.findall(r"physical upper mass ([-\d.]+)", text("toric_profile"))]
test("toric_profile", len(up) == 6 and max(up) < 0, f"6 nonround tests, all mass upper bounds negative (largest {max(up)})")
test("toric_profile", -(F(17, 6) - F(10, 171) * F(411, 5)) / 2 == F(75, 76), "-[17/6-(10/171)(411/5)]/2 = 75/76 (§147)")
has("toric_small_slope", "Constrained square factorization, both cap terms, and cap-density comparison: exact.",
    "Rational threshold bracket (0.41549373045,0.41549373059); independent p*=0.415493730515")
test("toric_small_slope", 0.41549373045 < 0.415493730515 < 0.41549373059, "independent p* lies in the rational bracket")
test("toric_small_slope", 1 / (4 * F(9, 22)) == F(11, 18) and F(9, 22) < F("0.41549373045"),
     "p <= 9/22 gives z = 1/(4p) >= 11/18, and the cutoff 9/22 lies below p* (§148)")
has("review_toric", "M(11/18) = 0.2534083217561329409336277743343432284605  > 1/4: True",
    "p* = 0.4154937305132487706020046995308908918321  claimed in (0.41549373045,0.41549373059)",
    "length <= 27/11 ; int q+ <= 4/3 ; product = 36/11")
test("review_toric", text("review_toric").count("residual on-shell: 0") == 6, "six on-shell residuals of §150 are 0")
test("review_toric", F(36, 11) < 4, "nodal product 36/11 < 4")
has("toric_large_slope", "length <= 27/11 and positive integrated potential <= 4/3 at m=2/9",
    "cap sums 11.363750917, 20.146421328, smallest nodal product 9.045390310")
has("toric_quartic", "Exact rationals: low-slope margin 0.0118081939, large-slope nodal product <= 3.6027037202 < 4.")
peaks = [float(x) for x in re.findall(r"max(?:imum)? \|alpha\| ?f\^2=([\d.e+-]+)", text("toric_quartic"))]
test("toric_quartic", len(peaks) == 3 and max(peaks) <= 1e-4, f"the 3 tested backgrounds have max |alpha| f^2 <= 10^-4 ({max(peaks):.2e})")

print("\nTheorem B: lifting potential and selection (der. (1)-(2), §§2-3)")
has("lifting", "1 8*(2*c1*z + 22*c2*z + 62*c3*z + 12*c4*z + 24*c5*z + 24*c6*z + 72*c7*z + 36*c8*z + s)",
    "2 32*z*(c1 + 11*c2 + 45*c3 + 6*c4 + 12*c5 + 6*c6 + 36*c7 + 18*c8)/5")
has("review_kl_k2", "Einstein-Maxwell residuals all zero: True", "Maxwell residual (rho-independent density, x-independent): [0, 0]")
test("review_kl_k2", text("review_kl_k2").count("matches table at t=log k: True") == 6, "all six rows of the der. §2 table at k = 2")
has("part1_algebra", "c0 - 2J = -[(c1+11c2+59c3)/2 + 3c4 + 6c5 + 9(2c7+c8)]: exact",
    "X coefficient = 8 delta, X^2 coefficient = (64/5) z J, delta = s + 4 z c0: exact",
    "delta = 9 eps/19, z J = -5 eps/38 (< 0: CdRT c < 0), X* = 9/8, k = e^t = 2 (t = log 2): exact",
    "round upper exponent -(2/3) delta = -6*epsilon/19", "at k = 2 the ratio is 16: True",
    "c0 > 0 and J < 0 imply 7b < b + 9a < 0, so b < 0",
    "example of §28: b = -s, a = -61 s/171 gives z c0 = 53*s/76 and 4zJ = -80*s/19; X* = 9/8",
    "All Part I algebra checks passed.")
has("selection_shooting", "Liouville equations, constraint, full 5D Ricci equations and projected source verified.",
    "S=1, A=-10/171, limiting t=log(2)")
table = {"0.004": 2.00904480, "0.002": 2.00444720, "0.001": 2.00220530, "0.0005": 2.00109814}   # der. §3 table
for e, v in table.items():
    m = re.search(rf"eps={e} t=[\d.]+ k=([\d.]+) .*independent shooting difference=([\d.e+-]+)", text("selection_shooting"))
    test("selection_shooting", m is not None and abs(float(m.group(1)) - v) < 6e-9 and float(m.group(2)) < 8e-11,
         f"e^t at eps={e} agrees with the der. §3 table value {v}; shooting difference < 8e-11")

print("\nTheorem B: instability of the limit (488) (der. §6 (15), §214)")
has("family_certificate", "Conformal constrained variation and integration by parts verified.",
    "Integral/h is at least 394252/70945875 - 16/51975 > 1/200 for all 0<h<=1.")
test("family_certificate", F(394252, 70945875) - F(16, 51975) > F(1, 200), "394252/70945875 - 16/51975 > 1/200")
has("family_covariant", "k=2: full divergence constraint zero, N(19)=-0.0778214909521, N(20)=-0.0778214909521")
te = [float(x) for x in re.findall(r"(?:lift error|Einstein residual)=([\d.e+-]+)", text("family_tensor"))]
test("family_tensor", len(te) == 16 and max(te) < 1e-10, f"8 lift errors and 8 Einstein residuals, largest {max(te):.2e}")
has("k2_bound", "N/K -1.21959951811589421912402")
nk = float(re.search(r"N/K ([-\d.]+)", text("k2_bound")).group(1))
test("k2_bound", nk < -0.25, f"N/K = {nk} of the exact trial (15) at k = 2 is below -1/4")
has("k2_galerkin", "k=2, n=24, gauge=1: lambda=-1.297338086449", "Symmetric form k=2, n=8: lambda=-1.297338084661")
has("index", "Round scalar eigenvalues ell(ell-2)/4 and (ell+2)(ell+4)/4. Only the latter is present at ell=1.")
bf = {int(m): (float(lo), float(hi)) for m, lo, hi in
      re.findall(r"^m=(\d+), mass in \[([-\d.]+),([-\d.]+)\]", text("bf_enclosures"), re.M)}
test("bf_enclosures", sorted(bf) == list(range(2, 40)), "enclosures for every weight m = 2..39")
below = [m for m, (lo, hi) in bf.items() if hi < -0.25]
test("bf_enclosures", below == list(range(2, 39)),
     f"upper bounds below -1/4 at m = 2..38: {len(below)} weights, two phases each = {2*len(below)} polarizations")
test("bf_enclosures", -0.25 < bf[39][0] and bf[39][1] < 0, "m = 39: -1/4 < lower bound and upper bound < 0 (growing, real exponents)")
test("bf_enclosures", all(hi < 0 for lo, hi in bf.values()), f"all {len(bf)} upper bounds negative: {2*len(bf)} growing polarizations")
test("bf_enclosures", max(hi - lo for lo, hi in bf.values()) < 1e-7, "all interval widths below 1e-7")
test("bf_enclosures", min(bf, key=lambda m: bf[m][1]) == 15, "most negative mass at m = 15")
has("bf_enclosures", "m=20, mass in [-2.9336439026,-2.9336439025]; independent electric mass -2.933643902516",
    "m=39, mass in [-0.1478623489,-0.1478622856]; independent electric mass -0.147862285702",
    "74 oscillatory real polarizations, two with distinct real inward roots; largest -lambda at weight 15. "
    "All exact rational comparisons passed.")

print()
if failed:
    print(f"check.py: {len(failed)} test(s) FAILED in: {', '.join(sorted(set(failed)))}")
    sys.exit(1)
print("check.py: all tests passed.")
