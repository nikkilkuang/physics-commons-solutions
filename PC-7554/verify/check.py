"""Tests on the outputs of verify/run.sh (PC-7554).  Usage: python3 check.py OUTDIR

Every program must exit with status 0. The run's interval programs make their own decisive tests (a box is accepted
only if every Arb enclosure is finite and certainly positive) and stop with an error otherwise; their exit status is the
primary test. The tests below check, in addition, that the printed values and the regenerated tables are the ones
stated in proof.md. Ball enclosures and decimals are compared as exact fractions of the printed strings; the review's
cross-checks are compared with tolerances far above the rounding of their printed digits (they are computed at 34-50
digits). Written for this submission; it tests outputs and adds no mathematics.
"""
import csv
import re
import sys
from fractions import Fraction as F
from pathlib import Path

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("out"))
HERE = Path(__file__).resolve().parent
results = []


def text(name):
    return (OUT / f"{name}.txt").read_text()


def test(name, desc, ok):
    results.append((bool(ok), name, desc))


def guarded(name, desc, f):
    try:
        test(name, desc, f())
    except Exception as e:  # a missing line or file counts as a failure
        test(name, f"{desc} [{type(e).__name__}: {e}]", False)


def has(name, s):
    guarded(name, f"prints '{s[:90]}'", lambda: s in text(name))


def ball(s):
    """'[m +/- r]' -> (m - r, m + r) as exact fractions."""
    m = re.fullmatch(r"\[\s*([-+0-9.eE]+)\s*\+/-\s*([0-9.eE+-]+)\s*\]", s.strip())
    c, r = F(m.group(1)), F(m.group(2))
    return c - r, c + r


def rows(table):
    with open(HERE / table, newline="") as f:
        return list(csv.DictReader(f))


def colsum(table, *cols):
    return sum(int(r[c]) for r in rows(table) for c in cols)


# --- every program exits 0, and every regenerated table is byte-identical to the run's --------------------------
for ex in sorted(OUT.glob("*.exit")):
    test(ex.stem, "exit status 0", ex.read_text().strip() == "0")
guarded("csv_sha256", "all 14 tables OK", lambda: text("csv_sha256").count(": OK") == 14 and "FAILED" not in text("csv_sha256"))

# --- C1: first law of the unbalanced seeds (symbolic, the run) -----------------------------------------------------
has("first_law_symbolic", "ADM minus outer Komar orientation and all off-balance differential components: [3/2, 3/2, 0, 3/2, 3/2, 0]")
has("pole_chart_and_faces", "Both original pole squares, both areas, both periods, the coordinate Jacobian, and both disappearing-ring identities verified.")

# --- C4: the index certificates -----------------------------------------------------------------------------------
has("three_directions", "Thin and intermediate fixed-spin Hessians certified: 29189")
guarded("three_directions", "table: 29189 boxes, 1156 face-derivative boxes",
        lambda: colsum("isorotating_diring_three_directions.csv", "boxes") == 29189
        and colsum("isorotating_diring_three_directions.csv", "derivative_boxes") == 1156)
has("four_directions", "Fat fixed-spin Hessians certified: 8660")
guarded("four_directions", "table: 8660 accepted, 304 exterior, 222 face-derivative boxes",
        lambda: colsum("isorotating_diring_inertia.csv", "accepted_boxes") == 8660
        and colsum("isorotating_diring_inertia.csv", "outside_boxes") == 304
        and colsum("isorotating_diring_inertia.csv", "fourth_minor_derivative_boxes") == 222)
has("sharp_threshold", "Sharp strip 1062 boxes.")
guarded("sharp_threshold", "table: 1062 rectangles (direct + face + corner)",
        lambda: colsum("isorotating_diring_sharp_index.csv", "direct_boxes", "edge_boxes", "corner_boxes") == 1062)


def sharp_root():
    lo, hi = F("3.180049098411043"), F("3.180049098411044")
    p = lambda s: 3 * s ** 3 - 6 * s ** 2 - 10 * s - 4
    ok = p(lo) < 0 < p(hi)                       # exact rational signs: s_* lies in (lo, hi)
    for r in rows("isorotating_diring_index_corners.csv"):
        a, b = ball(r["sharp_ratio"])
        ok = ok and lo < a and b < hi            # the enclosure used by the certificate lies in the same interval
    return ok


guarded("sharp_threshold", "3.180049098411043 < s_* < 3.180049098411044, s_* the positive root of 3s^3-6s^2-10s-4", sharp_root)


def slopes():
    got = sorted(ball(r["crossing_slope_magnitude"]) for r in rows("isorotating_diring_index_corners.csv"))
    want = [(F("4.15369799597034"), F("4.15369799597035")), (F("5.37005437749014"), F("5.37005437749015"))]
    return all(w[0] < g[0] and g[1] < w[1] for g, w in zip(got, want))


guarded("sharp_threshold", "corner slope magnitudes 4.15369799597034... and 5.37005437749014... "
        "(rounded in proof.md to 4.15369799597034 and 5.37005437749015)", slopes)
has("index_phase", "Full index phase 11426 boxes.")
guarded("index_phase", "table: 11426 boxes (direct + face)",
        lambda: colsum("isorotating_diring_index_phase.csv", "direct_boxes", "edge_boxes") == 11426)


def minimum():
    m = re.search(r"Least threshold (\[[^\]]+\]) unique minimizing fraction (\[[^\]]+\]) shape boxes (\d+)", text("index_minimum"))
    (a, b), (c, d) = ball(m.group(1)), ball(m.group(2))
    return (F("2.57236479282975110852") < a and b < F("2.57236479282975110854")
            and F("0.54009674874421899765") < c and d < F("0.54009674874421899767") and m.group(3) == "28")


guarded("index_minimum", "2.57236479282975110852 < min s_c < 2.57236479282975110854 at "
        "0.54009674874421899765 < f_min < 0.54009674874421899767, 28 boxes", minimum)
has("direct_extreme_fractions", "All finite extreme-fraction cells certified: 23630")
guarded("direct_extreme_fractions", "table: 23630 boxes",
        lambda: colsum("isorotating_diring_asymmetric.csv", "certified_boxes") == 23630)

# --- causality of the stationary slices (the run) -------------------------------------------------------------------
has("causality", "Kernel determinant lemma, soliton angles and both product cancellations verified.")
has("causality", "24 original BZ inversions.")
has("causality", "'9.6755955578055136'")

# --- the run's second implementations (same agent) ----------------------------------------------------------------
n = "same_agent_original_spacings"
has(n, "Compared all six source rows and both physical axis velocities at 16 shapes.")
guarded(n, "largest scaled Jacobian difference < 1.17e-126",
        lambda: F(re.search(r"Largest scaled original Jacobian difference: (\S+)", text(n)).group(1)) < F("1.17e-126"))


def masses():
    rel = [F(ln.split()[-2]) for ln in text(n).splitlines() if ln.startswith("Independent nonlinear mass:")]
    return len(rel) == 6 and max(rel) < F("1.14e-6")


guarded(n, "six nonlinear fixed-charge mass Hessians agree to relative error < 1.14e-6", masses)


def thin_row():
    r = [r for r in rows("isorotating_diring_original_minors.csv") if r["horizons_over_gap"] == "1e-8"][0]
    got = [F(r["minor_1"]), F(r["minor_2"]), F(r["restricted_minor_3"])]
    print(f"  [thin limit] original-spacing minors at s = 1e-8, f = 1e-14: "
          + ", ".join(f"{float(x):.6f}" for x in got) + " (thin-chart limits at u = 0: 5/3, 25/9, 35/9)")
    return all(abs(x - w) / w < F("2e-4") for x, w in zip(got, [F(5, 3), F(25, 9), F(35, 9)]))


guarded(n, "at s = 1e-8 the original-spacing minors are within 2e-4 (relative) of the u = 0 limits 5/3, 25/9, 35/9", thin_row)
n = "same_agent_crossings"
has(n, "Original-charge roots: 15")
has(n, "Equal-rod crossing 2.574549850562571091423574")
has(n, "endpoint secants 4.153697995970323784810517 5.370054377490117694271118")
n = "same_agent_phase"
has(n, "Original thin complements 12")
has(n, "Independent least transition 2.57236479282975110852714313640509206444858 0.540096748744218997658887098946635266686728 -0.107354324044501201465605812721965231803814")

# --- the review's independent recomputation from Iguchi-Mishima Appendix B ---------------------------------------
n = "review_first_law_and_komar_sign"


def komar():
    lines = [ln.split() for ln in text(n).splitlines() if "J-sum" in ln]
    printed = [ln for ln in lines if ln[2] == "1"]      # J_R as printed in Iguchi-Mishima App. B
    fixed = [ln for ln in lines if ln[2] == "-1"]       # J_R with the opposite sign
    val = lambda ln, key: F(ln[ln.index(key) + 1])
    ok = len(printed) == 12 and len(fixed) == 12
    ok = ok and all(abs(val(ln, "J-sum")) > 1 and val(ln, "resid") > 1 for ln in printed)
    ok = ok and all(abs(val(ln, "J-sum")) < F("1e-40") and val(ln, "resid") < F("1e-25")
                    and val(ln, "g/2)=") == 1 and val(ln, "d/2)=") == 1 for ln in fixed)
    worst = max(val(ln, "resid") for ln in fixed)
    print(f"  [review first law] 12 cases (4 random seeds x 3 orientations): as printed, |J_ADM-J_L-J_R| >= "
          f"{float(min(abs(val(ln, 'J-sum')) for ln in printed)):.3g}; with the sign reversed, |J_ADM-J_L-J_R| <= "
          f"{float(max(abs(val(ln, 'J-sum')) for ln in fixed)):.3g} and first-law residual <= {float(worst):.3g}")
    return ok


guarded(n, "J_R as printed violates J_ADM = J_L + J_R and the first law in 12 cases (4 random seeds x 3 orientations); "
        "with the sign reversed both hold", komar)


def agreement(name, tol, thin):
    t = text(name).splitlines()
    pairs = []
    for i, ln in enumerate(t):
        if ("mine(thin-normalized)" in ln) == thin and " mine" in ln:
            mine = [F(x) for x in (re.findall(r"'([-0-9.e+]+)'", ln) if not thin else ln.split()[3:6])]
            ag = [F(x) for x in re.findall(r"\[\s*([-+0-9.eE]+)\s*\+/-", t[i + 1])]
            pairs += list(zip(mine, ag))
    worst = max(abs(a - b) / abs(b) for a, b in pairs)
    print(f"  [{name}] {len(pairs) // 3} shapes, {len(pairs)} values, largest relative difference {float(worst):.2g}"
          f" (the review prints {13 if thin else 15} significant digits)")
    return len(pairs) == (12 if thin else 15) and worst < tol


guarded("review_chart_minors", "the run's finite-chart minors agree with the review's at 5 shapes (rel. diff. < 1e-12)",
        lambda: agreement("review_chart_minors", F("1e-12"), False))
guarded("review_thin_chart_minors", "the run's thin-chart minors agree with the review's at 4 shapes (rel. diff. < 1e-11)",
        lambda: agreement("review_thin_chart_minors", F("1e-11"), True))

# --- summary ----------------------------------------------------------------------------------------------------
print()
fails = [r for r in results if not r[0]]
for ok, name, desc in results:
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {desc}")
print(f"\n{len(results) - len(fails)} of {len(results)} tests passed.")
sys.exit(1 if fails else 0)
