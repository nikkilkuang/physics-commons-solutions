"""Tests on the outputs of verify/run.sh (PC-7992).  Usage: python3 check.py OUTDIR

Every program must exit with status 0. The standard output of each of the run's programs must be byte-identical to
the output the run recorded (solution/*-check.txt); those programs make their own exact or modular assertions. The
tests below check, in addition, that the printed values are the ones stated in proof.md. All of them are exact
(integers and ranks over prime fields), except the characteristic roots of (449), which only need an imaginary
part far from zero (the smallest printed |Im| is 0.44, the threshold is 0.1).
Written for this submission; it tests outputs and adds no mathematics.
"""
import re
import sys
from pathlib import Path

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("out"))
results = []


def text(name):
    return (OUT / f"{name}.txt").read_text()


def test(name, desc, ok):
    results.append((bool(ok), name, desc))


def has(name, s, desc=None, count=1):
    test(name, desc or f"prints '{s[:80]}'" + (f" {count} times" if count > 1 else ""), text(name).count(s) == count)


def guarded(name, desc, f):
    try:
        test(name, desc, f())
    except Exception as e:  # a missing file or line counts as a failure
        test(name, f"{desc} [{type(e).__name__}: {e}]", False)


# --- every program exits 0; the run's programs reproduce their recorded output byte for byte ---------------
for ex in sorted(OUT.glob("*.exit")):
    test(ex.stem, "exit status 0", ex.read_text().strip() == "0")
for cm in sorted(OUT.glob("*.cmp")):
    test(cm.stem, "standard output identical to the run's recorded output", cm.read_text().startswith("identical"))

# --- R1: equation (448) holds on all vacuum perturbations ---------------------------------------------------
n = "weyl_fifth_equation"
has(n, "Two rows of F and the first row of J give z=4(4c/x-k)/3 and G=nu-3k/x+12c/x^2 identically.")
for p in (1009, 1013):
    has(n, f"Independent five-component ODE, prime {p}: 60 radial germs satisfy the scalar identity and its first "
           "three derivatives.")
for n, rows in [("review_448_pt1_K9", 30), ("review_448_pt2", 5), ("review_448_pt3", 5), ("review_448_zero_labels", 5),
                ("review_448_extremal", 5), ("review_448_pt4_K8", 15)]:
    has(n, "Omega values at p: rank gain over Ricci 5 (expect 5)")
    has(n, "gauge invariance of Omega and Ricci verified on a random gauge jet")
    guarded(n, f"(448): {rows} rows, rank gain 0 over the Ricci span, zero on gauge, nonzero as functionals", lambda: (
        re.search(rf"\(448\) rows: {rows} \(orders<= \d\); rank gain over Ricci span = 0 ", text(n))
        and "(448) rows on gauge jet zero: True" in text(n)
        and f"(448) rows nonzero as functionals: {rows}" in text(n)))
for n in ("review_448_control_G11", "review_448_control_d33alt"):
    has(n, "rank gain over Ricci span = 5 ", "the deliberately wrong variant fails (rank gain 5)")

# --- R2: Theorem 102, the free 4-jet ---------------------------------------------------------------------
has("weyl_plane_jets", "Cartesian dyads, prime 1013, total <= 4, time <= 4: rank 630/630.")
has("weyl_mode_jets", "Separated ODEs, (S,c,mu)=(5, 2, 12), prime 1009, total <= 4, time <= 4: rank 630/630.")
has("weyl_spacetime_jets", "order 4 Ricci 1610 of 1890 Weyl jet 630 of 630 missing 0")

# --- R3: the principal symbol (449) has nonreal characteristic roots ------------------------------------------
n = "review_449_symbol"
for point in ("(3, 1, 20, 5, 2)", "(2, 1, 12, 4, 3/2)"):
    for cov in ("latitude dy", "mixed dy+dP/3+dr/2"):
        def nonreal():
            block = text(n).split(f"a,b,mu,r,y = {point}")[1].split("a,b,mu,r,y")[0]
            line = next(l for l in block.splitlines() if l.strip().startswith(cov))
            rts = [complex(z.replace("i", "j")) for z in re.findall(r"'([^']+)'", line)]
            return len(rts) == 5 and sum(abs(z.imag) > 0.1 for z in rts) == 4
        guarded(n, f"{point}, covector {cov} + tau dt: five roots tau, four with |Im| > 0.1", nonreal)

# --- R4: Theorem 104, the inverse of order <= 8 -------------------------------------------------------------
n = "extreme_reconstruction"
has(n, "The second differentiated divisor is 24c/x^4.", "prints the divisor 24c/x^4")
has(n, "its two-coordinate products span dimension 25.", "prints span 25")
for p in (1009, 1013):
    has(n, f"Prime {p}: five radial slots and four derivatives recovered on 36 generic, 36 double-zero G, and 36 "
           "zero-frequency germs.")
for k in range(5):
    n = f"review_104_m{k}"
    has(n, "rank gain over Ricci+2-jets = 0 (0 = order two on vacuum); zero on gauge: True", "all five slots", 5)
    has(n, "struct: RB0[+3][--]==0 True  RB1[+3][-3]==0 True  RB1[33][--]==0 True")
    has(n, "orbit rank (translations + rotations) 10")
    has(n, "T rows zero on gauge: True")
n = "review_104_combine"
has(n, "orbit rank 10 | T-values span (mod orbit): 25 | graph rank (T,SW): 25 | SW-values span: 25")
has(n, "SW is a function of T across labels: True | C invertible (rank 25): True")

has("separated_helicities", "The ++ cyclic determinant is -216 bplus^10.")  # Theorem 9.2

# --- R5: the kernel (450), Theorem 8.4 and its inputs -------------------------------------------------------
n = "review_450_labels"
for j in (2, 3, 4, 5):
    guarded(n, f"projection to {j}-jets: excess of ker W over gauge 0", lambda: re.search(
        rf"proj to {j}-jets: dim gauge=(\d+), dim kerW=\1, excess of kerW over gauge=0,", text(n)))
n = "review_450_zero_labels"
has(n, "excess of kerW over gauge=12, over gauge+params=9 (params add 3)",
    "zero labels, 2- to 5-jets: excess 12 over gauge and 9 over gauge+parameters", 4)
for j in (2, 3, 4, 5):
    has(n, f"proj {j}: excess of kerW over gauge(+params+linear-cyclic gauges if labels 0) = 0")
has("local_rigidity", "S=5, mass=12: full metric four-jet rank 630 on 1890 columns, homogeneous rank 420; every row "
    "kills all three parameter jets.")
has("curvature_closure", "gauge jets 627, with parameters 630 of 840", count=2)
has("cartesian_axis", "gauge rank 627, with parameter jets 630", count=2)
has("square_bianchi", "These minors give rank at least 45 of 50 at every real t>0.")
has("curvature_gauge_orbits", "D=5, prime 1009: frame orbit 8, transverse rank 2, curvature quotient 25, Killing jet "
    "kernels 5 and 3.")
has("kernel", "D=5: transverse combined rank 10, aligned rank 5, aligned kernel 5")

# --- report -------------------------------------------------------------------------------------------------
bad = [r for r in results if not r[0]]
for ok, name, desc in results:
    print(("PASS " if ok else "FAIL ") + f"{name}: {desc}")
print(f"\n{len(results) - len(bad)}/{len(results)} tests passed")
sys.exit(1 if bad else 0)
