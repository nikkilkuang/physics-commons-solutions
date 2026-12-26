"""Tests on the outputs of verify/run.sh (PC-1680).  Usage: python3 check.py OUTDIR

Every program must exit with status 0. The run's programs in verify/solution/ make their own exact or interval
assertions; their exit status is the primary test. The tests below check, in addition, that the printed values
are the ones stated in proof.md. Decimal values are compared as exact fractions of the printed strings. Every
threshold is either an exact statement (integers, rationals, digit strings printed from exact arithmetic) or
has a margin far above double-precision round-off (the smallest relative margin below is about 1e-6).
Written for this submission; it tests outputs and adds no mathematics.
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
    test(name, desc or f"prints '{s[:70]}'", s in text(name))


def nums(s):
    return [F(x) for x in re.findall(r"(?<![\w.])[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?", s)]  # skips digits in names like K0


def line(name, start):
    for ln in text(name).splitlines():
        if ln.strip().startswith(start):
            return ln
    raise KeyError(f"{name}: no line starting with {start!r}")


def after(name, start):
    """Numbers on the line that starts with `start`, after that prefix."""
    return nums(line(name, start).strip()[len(start):])


def guarded(name, desc, f):
    try:
        test(name, desc, f())
    except Exception as e:  # a missing line counts as a failure
        test(name, f"{desc} [{type(e).__name__}: {e}]", False)


# --- every program exits 0 -------------------------------------------------------------------------------
for ex in sorted(OUT.glob("*.exit")):
    test(ex.stem, "exit status 0", ex.read_text().strip() == "0")

# --- Result A: the exact onset --------------------------------------------------------------------------
n = "sign_witnesses"
has(n, "Whole free exterior at t=3/5: Lambda P > 1/20.")
has(n, "At t=104/105, x=0, uy=-3/4: Lambda P = -2775073/40303575, P = -7539873341/34570224960 at unit PS scale.")
n = "sign_witnesses_cross"
has(n, "Independent Sturm lower-bound tests: zero roots on each enclosing interval.")
guarded(n, "CHT 100-digit metric agrees with the exact negative witness to < 1e-60",
        lambda: after(n, "CHT negative-point maximum absolute discrepancy:")[0] < F("1e-60"))
n = "separated_potential"
guarded(n, "five PASS lines", lambda: sum(l.startswith("PASS") for l in text(n).splitlines()) == 5)
n = "frame"
has(n, "PASS  strictly spacelike extremal test point at every 0 < u < 1")
n = "level_polynomials"
has(n, "Every synchronized V_y-c has a cubic numerator after horizon cancellation and a genuine ring-axis pole")
has(n, "Every synchronized angular level has a root outside (-1,1); each global minimum is unique and quadratic")
has(n, "Initial timelike span for all weights: 153 positive Bernstein coefficients, 27 zero")
n = "timelike_region"
has(n, "Timelike-span certificate for 2 sqrt(t) <= 1+u, positive and zero controls 1636 404")
n = "all_ratios"
has(n, "Timelike orbit plane for 1/10 <= k <= 1.")
has(n, "The point X=0, j=2/3 has strictly negative angular square throughout 0 <= k <= 1/20")
has(n, "Strictly negative shape derivative at every critical zero (fixed ratio). Leaves and depth ([17, 13, 2, 6], 7)")
n = "contact_polynomial"
has(n, "Descartes coefficient counts on d=1+h, w=2d+v: 80 1549")
has(n, "At ratio 2 both sqrt(nu) and t have degree 84 over Q")
n = "contact_60_digits"
LO60 = ".945850540797048463206139246797884698619391229235994424790573"
HI60 = ".945850540797048463206139246797884698619391229235994424790575"
has(n, f"d=2: {LO60} < t_* < {HI60}.", "prints the 60-digit bracket of t_*(2)")
n = "contact_ratio_two"
has(n, "First null orbit for (1,2): 0.94585054079704846320 < t* < 0.94585054079704846321")
has(n, "First tensor offset: 0.552766742686 < sigma* < 0.552766742688")
has(n, "First excited tensor offset in (0.31175,0.31176); vector offset in (0.04823,0.04824)")
test(n, "the 20-digit bracket contains the 60-digit bracket",
     F("0.94585054079704846320") < F(LO60) < F(HI60) < F("0.94585054079704846321"))
n = "contact_full_metric"
has(n, "same simple 84-degree factor")
guarded(n, "full-metric solve at d=2 lies in the 20-digit bracket",
        lambda: F("0.94585054079704846320") < after(n, "Five-dimensional metric d, shape, quartic y error: 2.0")[0]
        < F("0.94585054079704846321"))

# --- Result B: zero modes for every N >= 4096 ----------------------------------------------------------
n = "harmonics_4096"


def c4096():
    a, b = after(n, "Contact quadratic coefficients bounded below by")
    inner = after(n, "Inner lifted, phase, higher tensor, covector, and the two drift bounds")
    jl = after(n, "Rank-one and rank-two J intervals")
    ext = after(n, "Exterior certificate: inner leaves, exterior leaves, subdivisions, max depth")
    sq = after(n, "Minimum scaled angular square")
    crop = after(n, "Cropped Gaussian norm upper, core mass lower, four Bernstein lower bounds")
    neg = after(n, "Endpoint -1 lambda interval endpoints, Hermite, Taylor tail, cutoff, defect, overlap, sign margin")
    pos = after(n, "Endpoint 1 lambda interval endpoints, Hermite, Taylor tail, cutoff, defect, overlap, sign margin")
    checks = [
        ("contact surplus > .00012860 X1^2 + .0000026710 X2^2", a > F(".00012860") and b > F(".0000026710")),
        ("interior bounds > .04726, .36118, .26844, .19637",
         all(v > F(t) for v, t in zip(inner, (".04726", ".36118", ".26844", ".19637")))),
        ("J intervals .37234 I < J1 < 1.879 I, .04027 I < J2 < 16.355 I",
         jl[0] > F(".37234") and jl[1] > F(".04027") and jl[2] < F("1.879") and jl[3] < F("16.355")),
        ("overlap loss < .976, K0 < .431, H1 < 1.18, H2 < 1.01",
         jl[4] < F(".976") and jl[5] < F(".431") and jl[6] < F("1.18") and jl[7] < F("1.01")),
        ("171 exterior leaves", ext[1] == 171),
        ("exterior P-hat > 4.26e-5 and relative loss < .966", sq[0] > F("4.26e-5") and sq[1] < F(".966")),
        ("cropped Gaussian loss < .019, inner mass m = .0277016643",
         crop[0] < F(".019") and abs(crop[1] - F(".0277016643")) < F("1e-12")),
        ("joining Bernstein minima > .0074524, .0364195, .0033940, .0039353",
         all(v > F(t) for v, t in zip(crop[2:], (".0074524", ".0364195", ".0033940", ".0039353")))),
        ("sigma=.54: trial value < -.008852 (negative), defect < .001214, overlap > .9796, margin > .00205",
         neg[0] < F("-.008852") and neg[1] < neg[0] and neg[5] < F(".001214") and neg[6] > F(".9796")
         and neg[7] > F(".00205")),
        ("sigma=.57: trial value > .011860 (positive), defect < .001257, overlap > .9796, margin > .00482",
         pos[1] > F(".011860") and pos[0] > pos[1] and pos[5] < F(".001257") and pos[6] > F(".9796")
         and pos[7] > F(".00482")),
        ("sigma=.54: Hermite < .000485, Taylor < .000448, cutoff < .000112",
         neg[2] < F(".000485") and neg[3] < F(".000448") and neg[4] < F(".000112")),
        ("sigma=.57: Hermite < .000473, Taylor < .000447, cutoff < .000111",
         pos[2] < F(".000473") and pos[3] < F(".000447") and pos[4] < F(".000111")),
        # the characteristic identity (lambda + .14 l_c u) d = lambda + .14 l_c G E with |l_c G E| <= |E|/.025
        ("numerator signs: |lambda| - .14*defect/.025 > 0 at both endpoints",
         -neg[0] - F(".14") * neg[5] / F(".025") > F(".002") and pos[1] - F(".14") * pos[5] / F(".025") > F(".0048")),
    ]
    for d, ok in checks:
        test(n, d, ok)
    return True


guarded(n, "parsed all lines of the N >= 4096 certificate", c4096)
# the margins quoted in existence.md, from its rounded bounds (exact rational arithmetic)
m1, m2 = F(".008852") - F(".14") * F(".001214") / F(".025"), F(".011860") - F(".14") * F(".001257") / F(".025")
print(f"Sign margins from the rounded bounds of existence.md: {float(m1):.7f} and {float(m2):.7f}")
test(n, "existence.md margins .0020536 and .0048208 follow from its rounded bounds",
     m1 == F(".0020536") and m2 == F(".0048208"))
n = "harmonics_4096_second"
has(n, "Four exact Sturm tests above .00339 passed")
# seed location at N = 4096 quoted in proof.md (existence.md): t_* - .57/4096 < t < t_* - .54/4096
lo, hi = F("0.94585054079704846320") - F(".57") / 4096, F("0.94585054079704846321") - F(".54") / 4096
print(f"N=4096 seed interval from the t_* bracket: {float(lo):.10f} < t < {float(hi):.10f}")
test("harmonics_4096", "N=4096 seed lies in 0.94571138 < t < 0.94571871", F("0.94571138") < lo and hi < F("0.94571871"))

# --- the review's re-checks (written by a separate review agent; see proof.md, Part I) -----------------
n = "review_metric"
guarded(n, "horizon angular-velocity ratio 2 at t=104/105 (three latitudes, to 1e-15)",
        lambda: all(abs(nums(l.split("ratio=")[1])[0] - 2) < F("1e-15")
                    for l in text(n).splitlines() if "ratio=" in l) and text(n).count("ratio=") == 3)
guarded(n, "axis regularity with the PS factor 2k^2/(1-nu)^2 (to 1e-9)",
        lambda: all(abs(v - 1) < F("1e-9") for v in nums(text(n).splitlines()[-1])))
n = "review_witness"
guarded(n, "raw PS metric reproduces P = -7539873341/34570224960 (difference < 1e-40)",
        lambda: abs(after(n, "diff")[0]) < F("1e-40"))
n = "review_witness2"
guarded(n, "raw PS metric reproduces Lambda P = -2775073/40303575 (to 1e-35)",
        lambda: abs(after(n, "Lambda*P =")[0] - after(n, "claimed  =")[0]) < F("1e-35")
        and abs(after(n, "claimed  =")[0] + F(2775073, 40303575)) < F("1e-35"))
n = "review_separation"
guarded(n, "Lambda P = V_x + V_y at 15 random points (relative error < 1e-25)",
        lambda: after(n, "max relative error of Lambda*P = Vx+Vy over 15 random points:")[0] < F("1e-25"))
n = "review_contact"
T60 = F(LO60)
guarded(n, "independent Newton solve of P = dP = 0 agrees with the 60-digit t_* to 1e-30",
        lambda: abs(after(n, "t_* =")[0] - T60) < F("1e-30") and all(abs(v) < F("1e-30") for v in after(n, "residuals")))
n = "review_oscillator"


def osc():
    w = after(n, "identity: w1^2+w2^2 =")
    s, two_a2 = w[0], w[-1]  # 'w1^2+w2^2 = X  2a^2 = Y': digits 1, 2, 2 of the labels are also parsed
    e = after(n, "e =")
    g = nums(line(n, "e =").split("gamma_* = 4a-e =")[1])[0]
    sig = nums(line(n, "sigma_* = gamma_*/b =").split("=")[2])[0]
    test(n, "vacuum identity w1^2+w2^2 = 2a^2 at the contact (relative 1e-15)", abs(s - two_a2) < F("1e-15") * two_a2)
    test(n, "e = w1+w2 < 2a and gamma_* = 4a-e > 0", e[0] < nums(line(n, "e =").split("2a =")[1])[0] and g > 0)
    test(n, "sigma_* = gamma_*/b inside the run's enclosure (0.552766742686, 0.552766742688)",
         F("0.552766742686") < sig < F("0.552766742688"))
    test(n, "L is a combination of T and Z = d_phi + 2 d_psi (psi/phi = 2)", "psi/phi = 2.0" in text(n))
    return True


guarded(n, "parsed the oscillator output", osc)
n = "review_iv_upper"
guarded(n, "mpmath.iv: P < 0 at a point of the seed t = 0.94585054079704846321 (rigorous upper bound on t_*)",
        lambda: all(v < 0 for v in nums(line(n, "0.94585054079704846321").split("P in")[1])))
guarded(n, "mpmath.iv: P > 0 at the same point for t = 0.94585054079704846320 (consistency only)",
        lambda: all(v > 0 for v in nums(line(n, "0.94585054079704846320").split("P in")[1])))
n = "review_joining"


def joining():
    mins = re.findall(r"min on \[1/2,1\], #roots: \(([-0-9.eE+]+), (\d+)\)", text(n))
    test(n, "8 exact joining minima, all positive, no roots on [1/2,1]",
         len(mins) == 8 and all(F(m) > 0 and r == "0" for m, r in mins))
    test(n, "N=32768 tensor minimum 0.000997211040 (as in physical-finite.md)", F(mins[1][0]) == F("0.000997211040000"))
    test(n, "c_T, c_V, m as stated", "c_T = 0.0315572110400" in text(n) and "c_V = 0.0152046657200" in text(n)
         and "m = 0.0277016643000" in text(n))
    return True


guarded(n, "parsed the joining output", joining)

# --- summary --------------------------------------------------------------------------------------------
failed = [r for r in results if not r[0]]
for ok, name, desc in results:
    print(("PASS " if ok else "FAIL ") + f"[{name}] {desc}")
print(f"\n{len(results) - len(failed)} of {len(results)} tests passed")
sys.exit(1 if failed else 0)
