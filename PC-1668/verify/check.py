"""Tests on the outputs of verify/run.sh (PC-1668).  Usage: python3 check.py OUTDIR

Every program must exit with status 0. The run's program solution/check_charge_cone.py makes its own exact-rational
assertions; its exit status is the primary test of the ring certificate. The tests below check, in addition, that the
printed values are the ones stated in proof.md. Every test is exact (strings, rationals, symbolic expressions), except
the two interval sums of the review's re-check, which are compared with margins of about 1e-3 relative.
Written for this submission; it tests printed values and adds no mathematics.
"""
import re
import sys
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("out"))
PROGRAMS = ("kerr_numbers", "ring_certificate", "review_rings", "review_formula1")
RINGS = [("496/275", "+1", F(-2475, 16861)), ("485/24", "-1", F(2280, 48413)), ("567/26", "+1", F(650, 14919))]
results = []


def text(name):
    return (OUT / f"{name}.txt").read_text()


def test(name, desc, ok):
    results.append((bool(ok), name, desc))


def guarded(name, desc, f):
    try:
        test(name, desc, f())
    except Exception as e:  # a missing or malformed line counts as a failure
        test(name, f"{desc} [{type(e).__name__}: {e}]", False)


def has(name, s):
    guarded(name, f"prints '{s}'", lambda: s in text(name))


def line(name, start):
    for ln in text(name).splitlines():
        if ln.strip().startswith(start):
            return ln.strip()
    raise KeyError(f"no line starting with {start!r}")


def rest(name, start):
    return line(name, start)[len(start):].strip()


# --- every program exits 0 ---------------------------------------------------------------------------------
for name in PROGRAMS:
    guarded(name, "exit status 0", lambda name=name: (OUT / f"{name}.exit").read_text().strip() == "0")

# --- the Kerr bifurcation sphere, M = 1, a = 3/5 -------------------------------------------------------------
n = "kerr_numbers"
for s in ("r_+ = 9/5", "A = 72*pi/5", "|J| = M a = 3/5", "branch: A/(4 pi) - 2|J| = 18/5 - 6/5 = 12/5 > 0",
          "right side: A/(16 pi) + 4 pi J^2/A = 9/10 + 1/10 = 1",
          "m^2 - right side = epsilon**2 - 2*epsilon < 0 for 0 < epsilon < 2"):
    has(n, s)

# --- the run's ring certificate (proof.md Part II, L73-L90) ---------------------------------------------------
n = "ring_certificate"
boxes = {}
for r, s, e in RINGS:
    def ring(r=r, s=s, e=e):
        ln = line(n, f"r={r}, s={s}, point energy={e.numerator}/{e.denominator}, certified box [")
        lo, hi = (F(x) for x in re.search(r"certified box \[([-0-9.]+), ([-0-9.]+)\]", ln).groups())
        boxes[r] = (lo, hi)
        return lo < e < hi
    guarded(n, f"ring r={r}, s={s}: exact point value {e} inside the printed certified box", ring)
guarded(n, "printed boxes: first below -1/8, second and third inside (1/32, 1/16)",
        lambda: boxes["496/275"][1] < F(-1, 8)
        and all(F(1, 32) < boxes[r][0] and boxes[r][1] < F(1, 16) for r in ("485/24", "567/26")))
guarded(n, "printed boxes: sup e1 + sup e2 < 0 < inf e2 + inf e3",
        lambda: boxes["496/275"][1] + boxes["485/24"][1] < 0 < boxes["485/24"][0] + boxes["567/26"][0])
has(n, "Three positive amplitudes span all charge directions. With the ergoregion packet removed, "
       "negative mass at zero net spin is infeasible.")

n = "ring values (exact, from the printed fractions)"
e1, e2, e3 = (e for *_, e in RINGS)
w = (e2 + e3, e3 - e1, -e1 - e2)
test(n, "e1 + e2 < 0 < e2 + e3", e1 + e2 < 0 < e2 + e3)
test(n, "weights (e2+e3, e3-e1, -e1-e2) positive and sum w_i (e_i, s_i) = 0 with s = (+1, -1, +1)",
     min(w) > 0 and sum(wi * ei for wi, ei in zip(w, (e1, e2, e3))) == 0 and w[0] - w[1] + w[2] == 0)
test(n, "two-packet controls x1 = x2 = 1/(-e1-e2) > 0", 1 / (-e1 - e2) > 0)

# --- the review's re-check of the rings ---------------------------------------------------------------------
n = "review_rings"
for r, s, e in RINGS:
    has(n, f"r={r}, s={s}: exact={e}, claimed={e}, equal=True")
for r, s, e in RINGS:
    def tube(r=r, s=s, e=e):
        lo, hi = (F(x) for x in re.findall(r"[-0-9.]+", rest(n, f"tube r={r} s={s}: cost in")))
        return lo < e < hi
    guarded(n, f"tube r={r}: the enclosure contains the exact point value {e}", tube)
has(n, "claimed: tube1 < -1/8: True ; tube2 in (1/32,1/16): True ; tube3 in (1/32,1/16): True")
guarded(n, "rigorous sup(e1)+sup(e2) < -0.0993 (printed '< 0: True')",
        lambda: rest(n, "rigorous sup(e1)+sup(e2) =").endswith("< 0: True")
        and F(rest(n, "rigorous sup(e1)+sup(e2) =").split()[0]) < F("-0.0993"))
guarded(n, "rigorous inf(e2)+inf(e3) > 0.0906 (printed '> 0: True')",
        lambda: rest(n, "rigorous inf(e2)+inf(e3) =").endswith("> 0: True")
        and F(rest(n, "rigorous inf(e2)+inf(e3) =").split()[0]) > F("0.0906"))
has(n, "r_+ = [1/5, 9/5]")

# --- the review's symbolic check of formula (1), steps R1-R2 ------------------------------------------------
n = "review_formula1"
r_, z_, s_, n_, S_ = sp.symbols("r z s n S")
NAMES = {"r": r_, "z": z_, "s": s_, "n": n_, "S": S_, **{f: sp.Function(f) for f in ("A1", "A2", "b", "X")}}


def expr(start):
    return sp.parse_expr(rest(n, start), local_dict=NAMES)


has(n, "(a) R_g - [R_gamma - 2 Lap X / X - (d_phi u)^2/(2X^2)] = 0")
for row, powers in (("H", {1 / n_}), ("M_r", {sp.S(1)}), ("M_z", {sp.S(1)}), ("M_phi", set())):
    guarded(n, f"first-order coefficient of {row}: powers of n = {sorted(powers, key=str)}",
            lambda row=row, powers=powers: set(expr(f"(b) e^1 coefficient of {row} : powers of n present =")) == powers)
guarded(n, "second-order H: powers of n = {1, n^-2} (raw-wave error O(n^-2))",
        lambda: set(expr("powers of n in H_2:")) == {sp.S(1), n_**-2})
guarded(n, "second-order M_phi: powers of n = {1}", lambda: set(expr("powers of n in M_phi_2:")) == {sp.S(1)})
guarded(n, "M_phi_2(n^0) equals -s sqrt(g) b^2 sin^2(n phi)/(2X)", lambda: expr("M_phi_2(n^0) - target =") == 0)
guarded(n, "H_2(n^0) equals -sqrt(g) b^2 sin^2(n phi)/X^2 for s = +1 and s = -1",
        lambda: all(sp.simplify(expr("H_2(n^0) - target =").subs(s_, v)) == 0 for v in (1, -1)))

# --- report --------------------------------------------------------------------------------------------------
print("check.py: tests of the printed values")
for ok, name, desc in results:
    print(f"  {'PASS' if ok else 'FAIL'}  {name}: {desc}")
bad = sum(not ok for ok, *_ in results)
print(f"{len(results) - bad} of {len(results)} tests passed" + (f"; {bad} FAILED" if bad else ""))
sys.exit(1 if bad else 0)
