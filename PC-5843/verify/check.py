"""Test the outputs of verify/run.sh against the values stated in README.md and proof.md (Part I).

Usage: python3 check.py OUTDIR   (run.sh calls it at the end). Exit status 0 if every test passes, 1 otherwise.
Added during preparation of this submission. It reads the saved outputs and recomputes nothing except the elementary
comparisons written below (rational arithmetic with fractions.Fraction, and float comparisons of printed values).
The last block checks the arithmetic stated in proof.md, Part I (e_crit, T_h, T at the e = 27 example).
"""
import re
import sys
from fractions import Fraction as F
from pathlib import Path

OUT = Path(sys.argv[1])
JOBS = ["horizon_casimir", "synchronized_jets", "angular_window", "mixed_resolvent", "torus_frequencies", "hopf_stu",
        "charged_modes", "conformal_end", "null_locus", "null_sheet", "neutral_charges", "quadratic_exchange",
        "positive_size_roots", "fixed_moduli_strength", "point_horizon", "measured_rotations", "fixed_electric_cubic",
        "toric_separation", "one_point_laplacian", "horizon_periods", "peak_area_bound", "rotation_electric_inverse",
        "homogeneous_sizes", "linearized_base", "review_e27"]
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


def floats(pattern, name):
    found = re.findall(pattern, text(name))
    return [float(x) for m in found for x in (m if isinstance(m, tuple) else (m,))]


print("Exit status of every program")
for j in JOBS:
    code = (OUT / f"{j}.exit").read_text().strip()
    test(j, code == "0", f"exit status {code}")
    test(j, "Traceback" not in text(j), "no Python traceback in the output")

print("\nClaim A0: the shift identity (470)-(471), SD §82")
has("horizon_casimir", "All constrained Einstein and Maxwell principal rows and the special-conformal difference and "
    "adjoint identities hold exactly.", "The known unequal-spin one-rotation example gives the exact slope -1/12.")
e = floats(r"relative shift, adjoint and imaginary-part errors: (\d+(?:\.\d+)?(?:e[-+]?\d+)?) (\d+(?:\.\d+)?(?:e[-+]?\d+)?) (\d+(?:\.\d+)?(?:e[-+]?\d+)?)", "horizon_casimir")
test("horizon_casimir", len(e) == 3 and max(e) < 1e-9,
     f"illustrative quadrature: relative shift, adjoint and imaginary-part errors below 1e-9 ({e})")
e = floats(r"imaginary-part discrepancy (\d+(?:\.\d+)?(?:e[-+]?\d+)?), shift discrepancy (\d+(?:\.\d+)?(?:e[-+]?\d+)?)", "horizon_casimir")
test("horizon_casimir", len(e) == 2 and max(e) < 1e-9, f"illustrative order-one sector discrepancies below 1e-9 ({e})")

print("\nClaim A1: Theorem 21 and (103)-(104), SD §§21-22 (floating-point parts illustrative)")
has("synchronized_jets", "agree as symbolic identities.", "The higher-order Gaussian-null residual is zero.",
    "The varying-inner-product frequency formula used in (98) holds identically in the two-mode stress test.")
has("angular_window", "84 angular thresholds: two finite-element counts and Jacobi agree.", "max |N-I/pi|=0.493506")
m = floats(r"max \|N-I/pi\|=(\d+(?:\.\d+)?)", "angular_window")
test("angular_window", len(m) == 1 and m[0] < 0.5, f"window count deviation max |N-I/pi| = {m} < 1/2")
p = floats(r"distance\^3 times norm=(\d+(?:\.\d+)?)", "angular_window")
test("angular_window", len(p) == 3 and all(abs(x - 0.125) < 1e-6 for x in p),
     f"Schur inverse norm times distance^3 within 1e-6 of 1/8 at three poles ({p})")
has("mixed_resolvent", "Across both truncations the large-frequency weighted second-order and transport ratios stay "
    "bounded, including exact cancellation of the transport phase.")
r = floats(r"full=(\d+(?:\.\d+)?)", "mixed_resolvent") + floats(r"transport=(\d+(?:\.\d+)?)", "mixed_resolvent")
test("mixed_resolvent", len(r) == 16 and max(r) < 3, f"16 illustrative weighted ratios, largest {max(r) if r else None} < 3")

print("\nClaim A: k is nonzero, (226) and (385), SD §§44, 66")
has("torus_frequencies", "Sharp-end spin Jacobian -839808/823543 and STU drift (5/36, 1/36)")
has("hopf_stu", "All 456 coefficients in six independent variables agree for the two determinants.",
    "At j=m the complementary characteristic polynomial is exactly (v-q)^3 (v-3q+1).")
has("charged_modes", "Quartic symmetry, four exact interlacing values, the highest-weight quadratic and a zero squared "
    "root all pass identically.")

print("\nClaim A2 and B: the conformal end, null locus and null sheet, SD §§26, 28, 80")
has("conformal_end", "All 16 tangential Einstein coefficients give the radial indicial expression for symbolic degree m",
    "The forward and reversed optical lifts are future-null.")
has("null_locus", "All 30 components of the three five-dimensional dual spinor forms agree, including at f=0.")
has("null_sheet", "Exact integrated scalar identity.",
    "The removable-subbundle projector equation holds for a nonmetric, curved connection whose rank-two restriction is flat.")

print("\nClaim B: toric angular system and continuation, SD §§45-46, 164, 168-171, 84")
has("neutral_charges", "Exact species identities and two noncommuting Schur checks passed.")
has("quadratic_exchange", "Eleven exact positive-coefficient tests passed for every N^2 >= 196.",
    "Exact explicit resolvent, charge, Fourier and quadratic-mean margins passed.")
has("positive_size_roots", "92 exact Sturm root distributions agree with both inertia endpoints")
has("fixed_moduli_strength", "All 18 isolated roots pass exact rational signs.")
has("point_horizon", "Curvature, two-species magnetism and the electric two-jet invert the same two coefficients identically.")
has("measured_rotations", "Both generators of the cubic-root permutation group and both quadratic-factor exceptions agree exactly.")
has("fixed_electric_cubic", "Smallest sampled relative ellipticity margin 0.0095938588")
pm = floats(r"path margin (\d+(?:\.\d+)?)", "fixed_electric_cubic")
test("fixed_electric_cubic", len(pm) == 3 and min(pm) == 0.0095938588 and min(pm) > 0,
     f"three sampled path margins, all positive, smallest 0.0095938588 ({pm})")
has("toric_separation", "restriction to zero Hopf momentum gives (245).")
has("one_point_laplacian", "Flat metric and Maxwell factorizations, the real parameter curve, and both limiting short "
    "roots verified exactly.")
has("horizon_periods", "Axis Gram matrix, both polar normalizations, affine-null conversion and both primitive drift "
    "components agree symbolically.")

print("\nClaim B: the model count, SOL §§193, 198 and the e = 27 example")
has("peak_area_bound", "Two-reference sign certificate at e=27 and scaled area 3 sqrt(3): [-1, 215/2304, -133/80]",
    "Sturm counts of strict physical roots across the homogeneous area, including the exact critical endpoint: "
    "[[2, 1, 1], [2, 1], [2, 1]]")
R = floats(r"measured R = (-?\d+(?:\.\d+)?)", "peak_area_bound")
test("peak_area_bound", len(R) == 2 and round(R[0], 3) == -154.909 and round(R[1], 3) == -104.528,
     f"the two exteriors at e = 27, scaled area 3 sqrt(3) have directions -154.909 and -104.528 ({R})")
has("rotation_electric_inverse", "Primitive rotation and shape equations, all seven derivative coefficients, "
    "convexity, and the signed three-branch certificate are exact.")
has("homogeneous_sizes", "The curvature linearization gives the shifted quartic, its exact discriminant, exceptional "
    "shift and limiting conjugate roots.")
has("linearized_base", "Both endpoint polynomials, the obstruction at infinity and the physical dipole response and "
    "pure gauge mode agree exactly.")
t = text("review_e27")
counts = {F(a): int(b) for a, b in re.findall(r"T= (\S+)\s+roots S>sqrt\(sigma\): (\d+)", t)}
one = [F(1, 100), F(1, 50), F(1, 37), F(1, 36)]
two = [F(1, 35), F(1, 20), F(1), F(10), F(1000)]
test("review_e27", len(counts) == 9 and all(counts.get(x) == 1 for x in one),
     "one root of (1078) at T = 1/100, 1/50, 1/37, 1/36")
test("review_e27", all(counts.get(x) == 2 for x in two), "two roots of (1078) at T = 1/35, 1/20, 1, 10, 1000")
has("review_e27", "T_h=16/(e+h^2-4u)^2 = 1/36")

print("\nArithmetic stated in proof.md, Part I (minimal theory, h = u = 3)")
h = u = 3
s_h = 2
test("part1", s_h ** 3 - h * s_h - 2 == 0, "s_h = 2 solves s^3 - h s - 2 = 0 (the positive root, since s^3-3s-2 = (s-2)(s+1)^2)")
e_crit = 4 * u + 8 * s_h - F(4, s_h ** 2)
test("part1", e_crit == 27, f"e_crit = 4u + 8 s_h - 4/s_h^2 = 12 + 16 - 1 = {e_crit} (1077)")
e = 27
test("part1", e > 4 * u - h * h, "e = 27 satisfies e > 4u - h^2 = 3")
T_h = F(16, (e + h * h - 4 * u) ** 2)
test("part1", T_h == F(1, 36), f"T_h = 16/(e + h^2 - 4u)^2 = 16/24^2 = {T_h}")
test("part1", F(27, 1) / e == 1, "scaled area V = 3 sqrt(3) at e = 27 gives T^2 = V^2/e = 27/27 = 1, so T = 1")

print()
print(f"{len(failed)} failed" if failed else "all tests passed")
sys.exit(1 if failed else 0)
