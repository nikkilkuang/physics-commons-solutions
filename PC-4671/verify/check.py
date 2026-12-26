"""Tests on the outputs of verify/run.sh (PC-4671).  Usage: python3 check.py OUTDIR

Written for this submission. It tests printed outputs and adds no mathematics.

1. Every program must exit with status 0. The run's programs and the review's scripts make their own exact
   assertions (sympy identities, exact resultants, exact rational root brackets); their exit status is the primary
   test.
2. The tests below check, in addition, that the printed statements and values are the ones that proof.md states.
   Exact statements are compared as strings. The only floating-point values tested are illustrations (the grid
   margin of (91) and float renderings of exactly bracketed roots); they are tested with margins far above
   double-precision round-off (the smallest relative margin is above 1e-3).
3. The last section lists every number that README.md, the issue and proof.md Part I quote, with the program
   output line that contains it.

Some printed lines of energy_check.py and lens_horizon_flux.py, which are run unchanged, concern results that are not
claimed (the two-sphere bound k_D, the q=2 charge point, the support caps and the unequal-parameter q=2 caps). They
are not tested here.
"""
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


def line(name, start):
    for ln in text(name).splitlines():
        if ln.strip().startswith(start):
            return ln.strip()
    raise KeyError(f"{name}: no line starting with {start!r}")


def guarded(name, desc, f):
    try:
        test(name, desc, f())
    except Exception as e:  # a missing line counts as a failure
        test(name, f"{desc} [{type(e).__name__}: {e}]", False)


def floats(s):
    return [float(x) for x in re.findall(r"(?<![\w.])-?\d+\.\d+(?:e[-+]?\d+)?", s)]


# --- 1. exit status --------------------------------------------------------------------------------------
exits = sorted(OUT.glob("*.exit"))
test("all", "18 programs were run", len(exits) == 18)
for ex in exits:
    test(ex.stem, "exit status 0", ex.read_text().strip() == "0")

# --- 2. statements ---------------------------------------------------------------------------------------
# Step 1: toric master equation (2), against a direct Riemannian computation (review)
n = "review_s1"
has(n, "R_geo - R_run jet zero: True")
has(n, "contravariant moment Ricci == B U at point: True")
has(n, "Ric.Ric == 2 tr(B^2) at point: True")
has(n, "MATCH")
guarded(n, "E_run and E_geo are the same exact rational", lambda: line(n, "E_run =").split("=")[1].strip()
        == line(n, "E_geo =").split("=")[1].strip())

# Step 2: the radial family (3) solves (2)
has("review_s2a", "(a) E(U_s) for general a0,d,s simplifies to: 0")
has("indicial", "General comparison Hessian and nonlinear reference flux verified.")

# Step 3: unequal parameters, (5) and the low degrees
has("indicial", "Unequal parameters: leading coefficients and degree-two radial kernel verified.")
n = "review_s2c"
guarded(n, "13 'match True' lines and no False", lambda: text(n).count("match True") == 13 and "False" not in text(n))

# Step 4: the equal-parameter eigenvalues (6)
has("indicial", "Equal parameters: Legendre eigenvalue identity verified.")
n = "review_s2b"
guarded(n, "(6) confirmed in all 63 cases 2 <= m <= 10, 0 <= l <= m, no False",
        lambda: text(n).count("matches (6): True") == 63 and "False" not in text(n))

# Step 5: the nonlinear degree condition (7)-(8)
n = "resonance"
has(n, "Top-degree resultant, normalized quotient: degree 20")
has(n, "Residues for m=0,...,6 modulo 7: [5, 1, 3, 1, 3, 3, 3]")
n = "review_s3"
has(n, "e1 == E_{m,m}(k) from (6): True")
for m in (2, 3, 4, 5):
    guarded(n, f"m={m}: truncated e1, e2 agree with the untruncated operator",
            lambda m=m: f"m={m}: full eps-term deg {m}, z^m coeff matches e1: True;" in text(n)
            and f"z^2m coeff matches e2: True" in line(n, f"m={m}:"))
has(n, "integers m in [2,60] with a common root k in (0,1): []")
n = "review_s3b"
has(n, "constant: 13824")
has(n, "factor degree 1 mult 2 : m + 1")
has(n, "factor degree 20 mult 1 : (irreducible over Q, degree 20)")
has(n, "P(0..6) mod 7: [5, 1, 3, 1, 3, 3, 3]")
guarded(n, "P20 has six real roots, near -1.04, -0.98, -0.84, -0.61, 1.874, 1.890 (none an integer)",
        lambda: [round(x, 3) for x in floats(line(n, "real roots"))]
        == [-1.038, -0.981, -0.843, -0.613, 1.874, 1.890])

# Steps 6-7: the odd resonances and k_o
n = "resonance"
has(n, "Resonance (4,3) in (2/7,3/10); polynomial: -75*k**3 + 213*k**2 - 135*k + 23")
has(n, "k in (287854226376/10^12, 287854226377/10^12) by exact rational bisection.")
n = "review_s4"
guarded(n, "least odd resonance (m,l)=(4,3) near 0.28785422638, next (3,1) near 0.31307",
        lambda: re.search(r"\[\(0\.28785422637\d*, 4, 3\), \(0\.31306822\d*, 3, 1\)", text(n)) is not None)
has(n, "(4,3) cubic sign change on [lo,hi]: True True  value at 2/7: 23/343")
has(n, "(3,1) factor 4k^2-30k+9 > 0 on (0, 0.31]: [True, True]")
has(n, "b_max = 1/k_o - 1 < 2.473980606745663 < 5/2: True")

# Step 10: charges (14)-(15)
n = "global_charges"
has(n, "CCLP: all divergent star flux coefficients vanish; outer electric and both Komar densities verified.")
has(n, "GR: direct finite-radius electric and Komar fluxes satisfy both signed-area identities for every r,k.")
has(n, "Direct magnetic polygons agree at lens orders 2,5 and double orders (1,1),(2,3).")
n = "review_s4"
has(n, "(14) at alpha=beta=k reproduces L_R: True")
has(n, "Q' == G/q - 2q: True")
has(n, "L2' == 2G/(3q) - 4q/9: True")
has(n, "L1' == -4q^2/9 - D0/q: True")
has(n, "J/E (run, eq.14+energy) == J/E (Gutowski-Reall with R0^2=(1-k)/(3k)): True")
has(n, "sphere area (run) == GR area 2 pi^2 R0^3 sqrt(1+3R0^2/4): True")
has(n, "b = 1/k - 1 == 3 R0^2/ell^2: True")
has("lens_horizon_flux", "The actual horizon-section Hodge duals and all three magnetic boundary integrals give "
    "the stated Q and both L_i for symbolic k,q.")

# Step 11: the BPS relation (18) and its normalization
has("energy_check", "GR: independent vacuum-subtracted boundary stress gives 16 pi G M + 2 L_R = 2 sqrt(3) Q_R at ell=1.")
has("review_s4", "reference: 16piG E + 2 L_R == 2 sqrt3 Q_R: True")
has("energy_check", "Round Lorentzian boundary: all Weyl components vanish; flat-frame charged-twistor commutators "
    "have rank 22/22 for a real gauge field")

# Step 12: the energy input for q >= 3, (19)/(56) and (20)
n = "energy_check"
has(n, "Temporal-slice proof: null-frame Hessian identity and Maxwell timelike Ricci signs verified.")
has(n, "Two orthogonal boosts mix the time charge and one axial rotation with weights cosh^2 and +/-sinh^2.")
has(n, "Spin-independent lens bound g(k) >= 8 q^2/3; spin bound g(k) >= 14 q^2/3.")
has(n, "For smooth affine lens data these exclude q>=3 and leave only the first odd root for q=2.")
n = "charged_bound_core"
has(n, "Arbitrary electric and magnetic data give M=M'=0 and the stated Dirac formal adjoint in dimension five.")
has(n, "Four boundary eigenvalues give the charged sum and difference angular inequalities.")
n = "review_s4"
has(n, "2Q'-L2' = -4*(-3*b**2 - 18*b + 8*q**2)/(9*q)  => G >= 8q^2/3")
has(n, "G(5/2) = 85/4 < 8*9/3 = 24: True")

# Step 13: q = 2, the scaled spinor inequality (91)-(93) and (91a)
n = "mixed_energy_core"
has(n, "Intrinsic Clifford expansion for arbitrary symmetric K, electric E and magnetic B passed.")
has(n, "Extrinsic and Maxwell cross terms, gauge cancellation, Gauss and spatial Bianchi derivatives, and the "
    "electric boundary coefficient passed.")
has(n, "The uncontracted extrinsic boundary term, scaled formal adjoint, and all four end charge eigenvalues passed.")
has(n, "The sharp pointwise stress/Pfaffian bound reduces identically to a square and a nonnegative term.")
guarded(n, "point-jet check: 27 nonzero Pfaffians, largest matrix error below 1e-12 (the script asserts 2e-12)",
        lambda: "27 nonzero Pfaffians" in text(n) and floats(line(n, "Full electric-only point jets"))[0] < 1e-12)
has("lens_horizon_flux", "Continuous q=2 test gives the factor (b-4)(4b^2+25b+46)/90 at t=4/5.")
n = "review_s4"
has(n, "90 F_{4/5} = (b - 4)*(4*b**2 + 25*b + 46)")
has(n, "dF_t/dt = -(L2'-L1') = -2*(b + 1)**2*(b + 4)/9  (negative for b>0)")
guarded(n, "numerical illustration: (91) defect at most -2.86 on b in (0, 5/2]",
        lambda: -2.88 < floats(line(n, "max over b in (0,5/2]"))[0] < -2.86)
guarded(n, "numerical illustration: with c = 1/2 the (91) threshold is b near 5.858",
        lambda: 5.85 < floats(line(n, "strongest (91) exclusion threshold"))[-1] < 5.86)
guarded("lens_horizon_flux", "equal-parameter q=2 endpoint 0.145850032654... < 0.145850032655 (solution.md L30)",
        lambda: F("0.145850032654") < F(re.search(r"endpoint for k is (0\.\d+)", text("lens_horizon_flux")).group(1))
        < F("0.145850032655"))

# Step 9: the C-infinity extension, exact checks of (24)-(27)
n = "corner_check"
has(n, "Equal cone: shifted high-angular multiplier has exactly fourth order and the two advertised quadratic factors.")
has(n, "Entire unequal-cone pencil: all eight ordered coefficients agree identically for arbitrary cubic G, cost <=4")
has(n, "Unequal cone u=4/9, d=1/27, z=0: the unabridged operator cancels powers L^8 through L^5")
has(n, "Angular matrix: all 11 bands have the predicted continuous Fourier multiplier")
has(n, "Eight real frequency roots: four disjoint rational brackets and their negatives at k=1/4 for every j>=4096.")
for w in ("cubic odd", "dipole", "quadrupole"):
    has(n, f"Zero weight shift at {w}: both pairs of limiting real roots stay at least 1/50 of an angular spacing")
n = "characteristic_jet"
has(n, "Mixed Hessian 1, eikonal jet: nonzero powers among 4..8 = [4]")
has(n, "Mixed Hessian 3, eikonal jet: nonzero powers among 4..8 = [4]")
has(n, "point-null linear phase: nonzero powers among 4..8 = [4, 5, 6]; leading coefficient (Re, Im) = "
    "(Fraction(-499928, 1323), Fraction(20320, 147))")
has("review_s5", "TABLE MATCHES INDEPENDENT LINEARIZATION: True")
n = "review_s6"
has(n, "coefficient of l^4: k**2*(4*b**2 - 6*k - 3)*(12*b**2 - 2*k - 1)")
has(n, "match: True")

# --- 3. numbers quoted in README.md, issue.md and proof.md Part I ------------------------------------------
NUMBERS = [
    ("k_o, least odd resonance: 0.287854226376 < k_o < 0.287854226377 (so k >= 0.28785)", "resonance",
     "k in (287854226376/10^12, 287854226377/10^12)"),
    ("next odd resonance 0.31307, mode (m,l)=(3,1)", "review_s4", "smallest odd resonances (k, m, l) with m<=60"),
    ("odd resonance polynomial of (4,3): 23 - 135k + 213k^2 - 75k^3, value 23/343 at k=2/7", "review_s4",
     "value at 2/7: 23/343"),
    ("b = 1/k - 1 < 2.474 < 5/2", "review_s4", "b_max = 1/k_o - 1 < 2.473980606745663 < 5/2: True"),
    ("G = b(b+6) < G(5/2) = 85/4 < 24", "review_s4", "G(5/2) = 85/4 < 8*9/3 = 24: True"),
    ("G >= 8q^2/3, from 2Q' - L'_2 = (4/(9q))(3b^2 + 18b - 8q^2) >= 0", "review_s4",
     "2Q'-L2' = -4*(-3*b**2 - 18*b + 8*q**2)/(9*q)  => G >= 8q^2/3"),
    ("Q' = G/q - 2q", "review_s4", "Q' == G/q - 2q: True"),
    ("L'_2 = 2G/(3q) - 4q/9", "review_s4", "L2' == 2G/(3q) - 4q/9: True"),
    ("L'_1 = -4q^2/9 - d/q with d = 2b^2 + 4b^3/9", "review_s4", "L1' == -4q^2/9 - D0/q: True"),
    ("reference relation 16 pi G E + 2 L_R = 2 sqrt3 Q_R", "energy_check", "16 pi G M + 2 L_R = 2 sqrt(3) Q_R"),
    ("90 F_{4/5} = (b - 4)(4b^2 + 25b + 46)", "review_s4", "90 F_{4/5} = (b - 4)*(4*b**2 + 25*b + 46)"),
    ("dF_t/dt = -2(b+1)^2(b+4)/9 < 0", "review_s4", "-2*(b + 1)**2*(b + 4)/9"),
    ("(91) defect at most -2.86 on b in (0, 5/2] (grid illustration)", "review_s4",
     "max over b in (0,5/2] of [M' - |Q'| - (sqrt3/2)(|L1'|+|L2'|)] ="),
    ("c = 1/2 threshold b >= 5.858 (grid illustration)", "review_s4", "strongest (91) exclusion threshold over c grid"),
    ("k < 0.145850032655 for an equal-parameter q=2 horizon (solution.md L30)", "lens_horizon_flux",
     "stronger upper endpoint for k is 0.1458500326547"),
    ("Res_k = 13824 (m+1)^2 P20(m)", "review_s3b", "constant: 13824"),
    ("  the factor (m+1)^2", "review_s3b", "factor degree 1 mult 2 : m + 1"),
    ("  P20 irreducible over Q, degree 20", "review_s3b", "factor degree 20 mult 1 : (irreducible over Q, degree 20)"),
    ("P20(0..6) mod 7 = (5,1,3,1,3,3,3)", "review_s3b", "P(0..6) mod 7: [5, 1, 3, 1, 3, 3, 3]"),
    ("real roots of P20 about -1.04, -0.98, -0.84, -0.61, 1.874, 1.890", "review_s3b", "real roots (floats):"),
    ("no common root k in (0,1) for 2 <= m <= 60", "review_s3", "integers m in [2,60] with a common root k in (0,1): []"),
    ("(6) checked in 63 cases, 2 <= m <= 10", "review_s2b", "(b) m=10 l=10:"),
    ("b = 3 R0^2/l^2 with R0^2 = (1-k)/(3k) (Gutowski-Reall comparison)", "review_s4", "b = 1/k - 1 == 3 R0^2/ell^2: True"),
    ("27 nonzero Pfaffians in the point-jet check of (92)", "mixed_energy_core", "27 nonzero Pfaffians"),
    ("C-infinity: roots at least 1/50 of a spacing from every integer at the cubic, dipole and quadrupole values",
     "corner_check", "at least 1/50 of an angular spacing"),
    ("C-infinity: k = 1/4 brackets for every j >= 4096", "corner_check", "at k=1/4 for every j>=4096"),
]
for desc, name, s in NUMBERS:
    test(name, f"number quoted in the package: {desc}", s in text(name))

# --- report ----------------------------------------------------------------------------------------------
w = max(len(n) for _, n, _ in results)
for ok, name, desc in results:
    print(f"{'PASS' if ok else 'FAIL'}  {name:<{w}}  {desc}")
print()
print("Numbers quoted in README.md, the issue and proof.md Part I, with the output line that contains each:")
for desc, name, s in NUMBERS:
    ln = next((l.strip() for l in text(name).splitlines() if s in l), "(not found)")
    print(f"  - {desc}\n      [{name}] {ln[:200]}")
fails = sum(not ok for ok, _, _ in results)
print()
print(f"{len(results) - fails} of {len(results)} tests passed" + ("" if not fails else f"; {fails} FAILED"))
sys.exit(1 if fails else 0)
