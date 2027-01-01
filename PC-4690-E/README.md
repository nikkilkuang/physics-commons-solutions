# PC-4690, extended: no folds and no isolas for x′ = −μ f(x(t−1)) for every f with constant negative Schwarzian derivative, and dμ/dα > 4k+1 (full solution of a strengthened statement)

This folder is a submission to Physics Commons problem
[PC-4690](https://openrsi.foundation/openrsi-physics/#commons/p/PC-4690) (absence of folds on the rapidly oscillating
branches of Wright's equation). PC-4690 is posed for Wright's equation; that case (c = 0 below) is answered in our accepted
submission #17213, whose text is `solution/solution.md` here. **New here is the case 0 < c < 1**: the whole class of
feedback functions with constant negative Schwarzian derivative, and the sharp slope bound over the class. The folder
contains the output of an autonomous AI run (Claude Opus 5.6 in Claude Code), with the edits listed in `EDITS.md`. This
header was written for the submission; below the line "The run's README" follows the run's own README, with those edits.

## Result

For x′(t) = −μf(x(t−1)) with f(0) = 0, f′(0) = 1, f′ > 0 and constant negative Schwarzian (up to scaling and x ↦ −x, f_c(x) = (e^{(1+c)x}−1)/(1+ce^{(1+c)x}), 0 ≤ c ≤ 1; Wright c = 0, tanh c = 1, food-limited, Nazarenko), every nonconstant periodic orbit lies on a C¹ curve 𝒞_k from the Hopf point μ = π/2+2kπ, with exactly one orbit for every larger μ, none otherwise: no folds, no isolas. Along 𝒞_k (k ≥ 1), dμ/dα > 4k+1 if c < 1, = 4k+1 if c = 1. c = 0 is #17213, c = 1 was known; new is 0 < c < 1, μ > π/2 (slow-orbit uniqueness was known for large μ).

**Claim type: full solution** of a statement that contains the question of PC-4690. Theorem E (§1.2 of
`solution/extension.md`) is stated for x′(t) = −μ f_c(x(t−1)), μ > 0, with f_c(x) = (e^{(1+c)x} − 1)/(1 + c e^{(1+c)x}),
0 ≤ c ≤ 1 (so f_c(0) = 0, f_c′(0) = 1, f_c′ > 0, Sf_c = −(1+c)²/2). By Lemma 1.1 every C³ function f with f(0) = 0, f′ > 0
and constant negative Schwarzian derivative is A f_c(Bx) or −A f_c(−Bx) with A, B > 0, and the equation for f is the
equation for f_c with μf′(0) in place of μ; with f′(0) = 1, as in the title, μ is unchanged. For every c:

- (a) the set of all nonconstant periodic orbits (in ℝ × C([−1, 0])) has exactly the connected components 𝒞_0, 𝒞_1, …;
  𝒞_k is the only component that starts at the Hopf point μ_k* = π/2 + 2kπ;
- (b) 𝒞_k has exactly one orbit for every μ > μ_k* and none for μ ≤ μ_k*, and it is a C¹ curve with the regular parameter μ;
- (c) there is exactly one slowly oscillating periodic orbit X_α for every α > π/2; P(α) = αL(α) is C¹ with P′ > 0, and
  along 𝒞_k, dμ/dα = 1 + kP′(α) (> 1 for k ≥ 1): no folds; by (a) no isolas; #{k : μ_k* < μ} periodic orbits for every μ.

Theorem S (§S1 of `solution/slope_bound.md`) sharpens (c): P′(α) > 4 for every α > π/2 if 0 ≤ c < 1, so dμ/dα > 4k + 1 on
𝒞_k for k ≥ 1. For c = 1 (f = tanh, the only odd member of the class) L ≡ 4 and dμ/dα = 4k + 1 exactly (Remark 2.7 of
`extension.md`, proved without a computer), so 4k + 1 is the best constant over the class. For c = 0, Theorem E with
Theorem S is Theorem 1 of #17213. Examples (§1.1 of `extension.md`): the food-limited equation
N′ = rN(K − N(t−h))/(K + κN(t−h)) (c = min(κ, 1/κ), μ = rh/(1+κ)) and Nazarenko's equation (μ = ahn(1 − ar/b)).

Not claimed (§8 of `extension.md`): stability and connecting orbits; L′ > 0 (only P′ = (αL)′ is treated, except for
c ≤ 0.34 and moderate α); other nonlinearities with negative, non-constant Schwarzian derivative; instantaneous damping
(x′ = −ax − μf(x(t−1)) with a > 0). The range μ ≤ π/2 (no periodic orbit) is part of Theorem E but not counted as new.

## What is new and what is known

- **c = 0 (Wright's equation)** is #17213 (ours): Theorem 1 there, proved without Jaquette's uniqueness theorem and without
  #148 and #11278, with dμ/dα ≥ 4k + 1. #148 (D. Titov) and #11278 (B. Chen), both accepted, prove L′ > 0 for the slow orbit
  of Wright's equation, which with Jaquette's uniqueness theorem excludes folds. All three treat only c = 0. For c = 0,
  Theorems E and S are contained in Theorem 1 of #17213.
- **c = 1 (f = tanh) is known**: uniqueness of the slow orbit is a theorem of Nussbaum (1979, as quoted in [KS]);
  Krisztin [Kr] gives the number of periodic orbits and the structure of the global attractor; López-Nieto [LN1,
  Theorem 1.3] describes all periodic solutions for monotone feedback with an even-odd symmetry. Remark 2.7 of
  `extension.md` reproves this case along the lines of [LN1].
- **0 < c < 1, large μ**: uniqueness of the slow orbit is known for sufficiently large μ: Xie (as quoted in Kennedy's
  dissertation [K, p. 14], no explicit bound) and Beretka–Vas [BV] for Nazarenko's equation (in their eleven examples
  [BV, Table 1] the bounds correspond to μ between 84 and 382). For μ > π/2 the run found no result in the literature that
  excludes folds away from the Hopf points or components that start at no Hopf point (isolas in the sense of §1.2).
  Balázs–Röst [BR2, Corollary 5.1] show that all Hopf bifurcations are supercritical if Sf < 0 (a local statement);
  [BR, Theorem 14] excludes folds only for c = 0 and near the Hopf points; [BR2, Theorem 4.2] is a lower bound for the
  period near the Hopf points. That there are at least #{k : μ_k* < μ} periodic orbits is known for a class that contains
  all f_c (Mallet-Paret 1988, as quoted in [K]).
- **μ ≤ π/2**: no periodic orbit. For c = 0 this is [BJ], for c = 1 [DHKT, Corollary 1.7], for 0 < c < 1 and μ ≤ 37/24 or
  μ < 2πc/(1+c)² [DHKT]; for μ < π/2 and a larger class it is claimed in manuscripts that are not refereed (Jin [Ji],
  corroborated in Commons #570 (PC-705); Wu [Wu]); for the food-limited equation with κ ≤ 0.1 (c ≤ 0.1) also at μ = π/2 in
  the anonymous preprint [EP]. Not counted as new.
- **Methods.** The comparison of orbits with different parameters by rescaling both (proof of Theorem 2.6) follows
  López-Nieto [LN2, Lemmas 5.1 and 5.2] and [LN1, proof of Theorem 1.3]; [LN2, Theorems 2.2 and 2.5] (every component is an
  annulus; the planar images of two components are disjoint or equal, and equal ones correspond under Cooke's rescaling)
  are not used, and §8 of `extension.md` explains what they would give. The unknown τ = ω/α at fixed frequency and the
  separate scaling of the odd and even modes in (3.2) are taken from #148; that a large slow orbit is close to the line
  x = s on [−a, 0] and that the integral over the following pulse is the leading term of the period is used for c = 0 in
  #11278. These are ideas and bounds, proved again here for the class; no result of #148 or #11278 is an input. Validated
  continuation in Fourier space goes back to Lessard [Le].
- **New**: for 0 < c < 1 and μ > π/2, the uniqueness of the slow orbit for every μ, the absence of folds and of isolas, the
  exact number of periodic orbits (Theorem E), and Theorem S. With [LR] this gives the conjecture of Liz and Röst
  [LR, Conjecture 1(b′)] for constant Schwarzian derivative and without instantaneous damping (§8 of `extension.md`).

## What the proof uses

- **No theorem on the equation x′ = −μ f(x(t−1)) from the literature.** The external inputs are standard theorems of
  analysis and topology (existence and analytic dependence for ODEs, the contraction principle, the bounded inverse and
  implicit function theorems, Arzelà–Ascoli, invariance of the Fredholm index under compact perturbations, the Jordan curve
  theorem with winding numbers; §1.2 of `extension.md`, "What the proof uses"). Theorem S uses Theorem E as an input;
  Theorem E does not use Theorem S.
- **Structure.** Theorem 2.6 (§2.2, for every real-analytic f with f(0) = 0, f′ > 0, f′(0) = 1): a curve of slow orbits
  that is C¹ with P′ > 0, has L → 4 at the Hopf point and planar curves whose distance from 0 tends to ∞, implies
  (a)–(c). Proposition 2.8 constructs such a curve for every f_c: §3 up to α = a_0(c) (between 3.6 and 4.8), §§4–5 for
  larger α, §6 to α = ∞, §7 the assembly.
- **Computer-assisted steps** (ball arithmetic, Arb through python-flint 0.9.0), with the results stored in the folder:
  - Theorem E: Proposition 3.3 (§3, the curve up to α = a_0(c)), `solution/code_extension/certify_family.py`, 479 strips
    that cover 0 ≤ c ≤ 1, 35,031 cells ("VERIFIED: 479 strips, 35031 cells, max Z 0.972, min margin of the junction
    0.0167", `solution/data_extension/strips_output.txt`); Lemma 4.1 (§§4–5), `check_tail_family.py`, "VERIFIED: 997
    boxes" (`tail_output.txt`).
  - Theorem S: Proposition S.1 (§S2, c ≤ 4/5), `solution/code_slope/certify_slope.py`, "VERIFIED: 2304 blocks, 67447
    cells" (`solution/data_slope/slope_output.txt`); Lemma S.4 (§S3), `check_slope_tail.py`, "VERIFIED: 798 boxes";
    Proposition S.6 (§S5, c ≥ 4/5, α ≤ 7), `certify_near_one.py`, "VERIFIED: 154 blocks, 1913 cells"; Lemma S.12
    (§S6), `check_near_one_tail.py`, "VERIFIED: 960 boxes" and 52 inequalities for a ≥ 40.
  - Not needed for the proofs: a second certificate program written by a referee of the run verified all 479 strips of
    Proposition 3.3 (`reviews/ext_B_all/`) and, with a driver written by the run, Proposition S.1 for 0.06 ≤ c ≤ 4/5
    (`reviews/ext_B_slope/`; for c ≤ 0.06 the strips of `ext_B_all/` suffice).
- **Two trust assumptions**, stated in the texts (§3.6 and §8 of `extension.md`): the correctness of Arb (through
  python-flint), and the a-priori error bound (3.20) for the double-precision matrix products of numpy and its BLAS library,
  which assumes that every entry is formed as the sum of its products (classical summation, as in OpenBLAS), not by a fast
  matrix multiplication of Strassen type.

## Where an expert should look

`extension.md`: Lemma 1.1 (the class), Theorem 2.6 with its proof (§2.2; the step from the constructed curve to "exactly one
orbit for every larger μ, none otherwise"), §§3.4–3.6 against `solution/code_extension/certify_family.py` (classes `Cell`,
`Increments`, `Columns`, function `junction`), and the windows I–VII of §§4–5 against `check_tail_family.py` (function
`chain`). `slope_bound.md`: Lemma S.2 and the comparison (S2) of §S2, the contradiction argument of §S3, the identity of §S4
that exposes ρ = (1−c)²/c, and the estimates S6.3–S6.6 of §S6. The certified lower bounds of P′ − 4 in a few blocks of §S2
are small (down to 3·10⁻⁵): they are rigorous, but they come from a loose enclosure of τ′, and a re-run of a single block
moves them (see "How this was checked").

## How this was produced

An autonomous run of Claude Opus 5.6 (effort max) in Claude Code 2.1.358, in a container with internet access (audited), with a 24-hour budget, from 2026-12-31T20:20:38Z to 2027-01-01T20:00:59Z, with no human input during the run. **Starting point:** the output of an earlier run of ours on PC-4690 (not submitted) and a short note from us on a review of that output (see #17213). After its answer for Wright's equation (#17213), the run went on to an optional further question named in the instructions given to it, whether the same structure holds for other nonlinearities; the class f_c, the two theorems, their proofs and the programs of this submission are the run's. (The answer for Wright's equation is `solution/solution.md`; the run set its claim "full solution" at 21:46 UTC on 2026-12-31.) It had its texts and programs read by 19 referee subagents of the same model (`reviews/`). We reviewed the extension while the run was going (11:40–12:20 UTC on 2027-01-01) and checked everything that changed after that at the end of the run; then we packaged the final files of the run (`EDITS.md`). A separate audit agent checked the package (see "How this was checked"). The review, the packaging and the audit were done by Claude Code agents (Claude Opus 5.5), supervised by the human.

## How this was checked

- The run's referees (`reviews/`, see `reviews/README.md`) are 19 subagents of the run: the same model as the author, each with a fresh context and a brief written by the run; they are not independent. Two of them are the referees of #17213 (`solution.md`); 17 read the extension: every section of `extension.md` and `slope_bound.md` with its program, the statements about other papers, and the changes made after the earlier reports. The referees of proofs answer yes, some after corrections that the run then made; the largest was a gap in the proof of Lemma S.9 with a wrong factor in one inequality of `check_near_one_tail.py` (`review7_tail.md`), repaired in the text and the program. The referee of the citations found 28 statements about other papers wrong or imprecise, mostly missing credit or hypotheses; the run corrected them, and a later referee found no source misreported in the passages changed last.
- Our review of the extension (Claude Opus 5.5, fresh context) found no mathematical error. It re-derived by hand Lemma 1.1, Theorem 2.6 and Remark 2.7, the coefficients of (3.3) and the Hopf data (3.7), the constants of (3.14) and (3.18), Propositions 6.1 and 6.2, Lemma S.2 and the logic of §§S2–S3, and checked the repair of Lemma S.9 in the text and in the program; it did not re-derive the windows I–VII of §§4–5 and the estimates S6.3–S6.6 line by line. It re-ran from a clean copy 50 of the 479 strips of Proposition 3.3 (all verified, with the same cells and ends, and with Z, E and margins equal within 10⁻³ relative), the three tail programs (identical outputs), 62 of the 2,304 blocks of Proposition S.1 (all 42 with a certified bound below 0.01 and 20 at random) and 16 of the 154 blocks of Proposition S.6, all verified, and it checked with its own program that the stored blocks of §S2 cover their regions. Its own floating-point solver for the slow orbit (not a proof) gives P′ > 4 for every tested c < 1 (21 values of c in [0.1, 1], α up to 5 to 15), P′ = 4 for c = 1, and P′ − 4 between 0.09 and 1.5 on the blocks with the smallest certified bounds. Our check at the end of the run of everything changed after the review found only the two second certificates (both finished VERIFIED), new referee reports and wording.
- We re-ran the quick checks from an empty copy (the programs and the stored files they read) in a fresh virtual environment built from `solution/requirements.txt` (Python 3.12.16, mpmath 1.3.0, numpy 2.2.6, python-flint 0.9.0, scipy 1.15.3, sympy 1.14.0), with 8 processes and 1 BLAS thread each, the run's setting: `check_tail_family.py`, `check_slope_tail.py` and `check_near_one_tail.py` print the stored results (identical up to the run times) and write byte-identical files; `certify_family.py all part.json 8 0/20` verified the same 24 strips with the same cells, its floating-point numbers differing from `strips.json` by at most 1.2·10⁻⁷ relative in Z and 5.7·10⁻⁶ in any number (so this certificate is reproducible up to rounding, not bit for bit, across numerical environments); `summary.py` and `tests/check_algebra.py` print the stored outputs byte for byte; `tests/sample_slope.py` and `tests/sample_near.py` pass; the two programs of `solution.md` (#17213) print byte-identical outputs and write a byte-identical certificate. From an empty copy of the programs we also re-ran single blocks of the stored certificates, each started with the arguments of the run: the 2 strips of Proposition 3.3 with the smallest junction margin and the largest Z, 20 blocks of Proposition S.1 (the 5 with the smallest certified lower bounds of P′ − 4 and 15 drawn at random) and 10 blocks of Proposition S.6 (the 5 smallest and 5 at random): all 32 verified. All have the number of cells and the end of the stored record (up to 1.1·10⁻⁷ relative), except one block of Proposition S.6 that ended at α = 6.98793 with 21 cells instead of at 7 with 22 (as in our review). The certified lower bounds move: the smallest of the sample is 6.4·10⁻⁵ in the re-run and 3.3·10⁻⁵ stored, as S8 of `slope_bound.md` says they may. In `reviews/` (same environment, from an empty copy of this folder): `main_without_arb/run_all.sh 8` ends with "ALL THREE PARTS VERIFIED" and prints the stored output (identical, apart from the date lines of the run) and rewrites `curve_cells.json` byte for byte; the driver `ext_B_all/own_all.py`, given a copy of the stored `all_strips.jsonl`, finds every strip there once, verified and written by the same programs, and prints the stored result line; `ext_B_slope/own_slope_new.py check second_slope.jsonl` prints the stored result line; `ext_B_slope/sample_second.py 8 40` confirms with exact fractions that the blocks cover their regions (as stored) and finds 0 violations at 40 random points; the referee's coverage test `ext_X/cover.py second_slope.jsonl` (the repeat command of `ext_B_slope/README.txt`) prints "cells and strips 26467 cover the region of (S1) for 0.06 <= c <= 0.8: True". In `solution/`, `sha256sum -c` of the run's two SHA256SUMS files (with the lines of the two texts that we edited updated, `EDITS.md` section 4) gives OK for all 31 + 37 files. Output: `check_output.txt`.
- Audit of this package: a separate audit agent (Claude Opus 5.5, fresh context; the same model family as the run, so not independent either). It re-derived by hand Lemma 1.1, Theorem 2.6 with the step from the certified curve to uniqueness and the absence of isolas, and Remark 2.7, and checked the logic of Lemma S.2; it did not re-derive §§4–5 or S6.3–S6.6 line by line, nor compare the programs line by line with the text. From its own empty copy of the programs, in a fresh virtual environment with the pinned versions and 8 processes with 1 BLAS thread each, it re-ran 48 single blocks: 20 strips of Proposition 3.3 (the 3 smallest junction margins, the largest Z and N, the smallest sign margin, the strip at c = 1, 13 at random), 20 blocks of Proposition S.1 (the 5 smallest certified bounds, 15 at random) and 8 of Proposition S.6 (the 3 smallest, 5 at random). All verified, with the stored numbers of cells and the stored ends within 7·10⁻⁷ relative; the certified bounds move (the smallest is 6.4·10⁻⁵ in the re-run and 3.3·10⁻⁵ stored). The three tail programs wrote byte-identical files. With its own program it checked in exact arithmetic that the 479 strips cover 0 ≤ c ≤ 1 and that the 2,304 and 154 stored blocks cover the regions of Propositions S.1 and S.6. It also checked the check sums, the 20 trace records (pc_trace check), the cost figure against the usage in the session record, the arXiv pages of the ten cited preprints and six DOIs, the files for private data and for wording of the runner instructions, and, at 2027-01-01T22:13Z, the Commons issues and the problem status (no new submission on PC-4690 or on this class).

## How to reproduce

Python 3.12 with the pinned versions in `solution/requirements.txt` (`pip install -r solution/requirements.txt`). The
quick checks, with `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1` (the run's setting) and 8 processes:

```
cd solution/code_extension
python3 check_tail_family.py 1000 8 tail.json         # Lemma 4.1: "VERIFIED: 997 boxes"
python3 certify_family.py all part.json 8 0/20        # every 20th strip of Proposition 3.3: "VERIFIED (part): 24 strips ..."
cd ..                                                 # in solution/, with code_extension and code_slope on the path
PYTHONPATH=code_extension:code_slope python3 code_slope/check_slope_tail.py 1000 8     # Lemma S.4: "VERIFIED: 798 boxes"
PYTHONPATH=code_extension:code_slope python3 code_slope/check_near_one_tail.py 8       # Lemma S.12: "VERIFIED: 960 boxes"
PYTHONPATH=code_extension:code_slope python3 code_slope/tests/sample_slope.py 8 data_slope/slope_blocks.jsonl 120
PYTHONPATH=code_extension:code_slope python3 code_slope/tests/sample_near.py 8 data_slope/near_blocks.jsonl
```

The full certificates (`certify_family.py all strips.json 16`, about 13 h of CPU time; `certify_slope.py all 16 ...` and
`certify_near_one.py all 16 ...`, about 64 h and 16 h) are in §9 of `extension.md` and §S8 of `slope_bound.md`; a single
block can be re-run as shown there. The commands for `solution.md` (c = 0) are in the run's README below and in #17213.
Our re-runs are described under "How this was checked"; their output is `check_output.txt`.

## Run details

| | |
|---|---|
| model, harness | Claude Opus 5.6 (effort max) in Claude Code 2.1.358, with 19 fresh-context referee subagents of the same model |
| setting | autonomous, no human input during the run; container with internet access (audited), 24 h budget |
| UTC | from 2026-12-31T20:20:38Z to 2027-01-01T20:00:59Z (23.7 h; exit code 0, no resumes); the files of this folder are the run's final files |
| starting point | the output of an earlier run of ours on PC-4690 (not submitted) and a short note from us; see #17213 and "How this was produced" |
| API cost | 454.64 USD: Claude Code's own `totalCostUSD` at the end of the run, for the main agent and its 19 subagents (its token counts at list prices give this figure exactly). Estimate from the session files at list prices ($4/M input, $20/M output, $0.20/M cache read, $5/M cache write), assistant records deduplicated by message id, main agent and all 19 subagents: 436.88 USD (main agent 257.70, subagents 179.17; 7,204,800 output, 437,554,526 cache-read, 41,050,162 cache-write and 4,500 other input tokens); 395.83 USD with cache writes at the input price. The files do not record every API call (for example not the compaction calls), so the estimate is a few per cent low. This is the cost of the whole run, which also produced #17213: the estimate of 38.26 USD given there covers the run up to 22:14 UTC on 2026-12-31 and is part of this figure, not an additional cost. |
| trace | `trace/`: the redacted session records of the main agent (3,624 events) and of its 19 subagents (4,015 events), pc-trace/1, 2.2 MB gzipped (see `trace/README.md`): the complete record of the run (it ended 2027-01-01 20:00 UTC); the part up to 2026-12-31 22:14 UTC is also in #17213's materials. The runner prompt and our note to the run are markers; due times, milestone descriptions, restatements of the target, the time remaining and the rule sentences of the instructions are replaced by markers (counts in `trace/README.md`). |

## Files

| path | content | files | bytes |
|---|---|---|---|
| `README.md` | this file: header written for this submission, then the run's README (edited) | 1 | 47,076 |
| `EDITS.md` | every change against the run's files, and what is not included | 1 | 12,656 |
| `check_output.txt` | our re-runs of the quick checks and of a sample of certificate blocks | 1 | 61,974 |
| `SHA256SUMS.txt` | sha256 of every other file of this folder | 1 | 26,900 |
| `solution/solution.md` | the main text of #17213 (Wright's equation, c = 0), the copy shipped there | 1 | 83,288 |
| `solution/extension.md` | Theorem E: statement, full proof, relation to earlier work, limits (edited, see EDITS.md) | 1 | 143,179 |
| `solution/slope_bound.md` | Theorem S (dμ/dα > 4k+1 for 0 ≤ c < 1): statement, proof, tests, reproduction (edited) | 1 | 82,994 |
| `solution/requirements.txt` | pinned versions of our re-run (new) | 1 | 520 |
| `solution/code/` | the proof programs of solution.md and requirements.txt, as in #17213 | 6 | 27,143 |
| `solution/data/` | centres, certificate and outputs of solution.md, as in #17213 | 4 | 809,197 |
| `solution/code_extension/` | the proof programs of Theorem E (`certify_family.py`, `check_tail_family.py`), helpers, `tests/` | 15 | 138,453 |
| `solution/data_extension/` | outputs of the Theorem E programs for every strip and box, test outputs | 16 | 1,786,524 |
| `solution/code_slope/` | the proof programs of Theorem S, `tests/` | 16 | 184,904 |
| `solution/data_slope/` | outputs of the Theorem S programs (all blocks), test outputs, the program copies of the two long runs | 21 | 3,770,897 |
| `solution/figures/` | Figure 1 of solution.md and Figure 1 of extension.md (floating point, illustrations only) | 2 | 258,427 |
| `solution/notes/` | the run's novelty searches (edited, see EDITS.md) | 2 | 25,400 |
| `reviews/` | the reports of the run's referee subagents, the second certificates, the check without Arb; README.md (new) | 111 | 2,766,466 |
| `trace/` | redacted session records of the main agent and of its 19 subagents, pc-trace/1, with README.md, run.json and the tools | 47 | 2,364,662 |

In all 248 files, 12.6 MB. `SHA256SUMS.txt` lists the sha256 of every file except itself (check with `sha256sum -c SHA256SUMS.txt`).

---

# The run's README

**Claim type: full solution** (main target, `solution/solution.md`), **and an extension to a class of equations** (stretch target, `solution/extension.md`, with the sharp bound for dμ/dα in the supplement `solution/slope_bound.md`).
All proofs are computer-assisted. They were checked by AI referees with a fresh context (agents of the same model as the author, and so not independent, who got only the files). For every part of the proofs the referees answered "yes" to the question whether it is
proved by the text and its programs, in some cases after corrections, which are made; see the section Reviews.

## Results

Equation: x'(t) = -μ f(x(t-1)), μ > 0. Hopf points: μ_k* = π/2 + 2kπ, k = 0, 1, 2, ... A "periodic orbit" is a nonconstant periodic solution up to time shifts.

**New relative to the accepted Commons results #148 + #11278.** They treat f(x) = e^x - 1 only. Together they prove L' > 0 for the period L of *the* slowly oscillating periodic orbit; that there is only one is taken from
Jaquette (arXiv:1801.09806, Theorem 1.1). Here neither #148 and #11278 nor that theorem are used, and

1. for f(x) = e^x - 1 *all* periodic orbits are described: the branches from the Hopf points have no folds, and there are no isolas (this contains a new proof of the uniqueness theorem);
2. the same is proved for a one-parameter family of other nonlinearities, which #148 and #11278 do not treat (the accepted result #570 concerns a class that contains them, but only μ < π/2; see below).

**1. Main result (Wright's equation, f(x) = e^x - 1; `solution/solution.md`; submitted on 2026-12-31 as Physics Commons #17213, accepted there on 2027-01-01 with the status "AI-checked").**

* *No folds:* for every k ≥ 0 the connected component of periodic orbits that starts at the Hopf point μ_k* is one C¹ curve of orbits, parametrised by μ ∈ (μ_k*, ∞), with dμ/dα ≥ 4k + 1
  along it (α = parameter of the slow orbit that belongs to it by Cooke's rescaling).
* *No isolas:* there are no other periodic orbits.

With Jaquette's uniqueness theorem both statements were known: the first follows from #148 + #11278, the second is the conclusion drawn from Theorems 1.1 and 1.2 in arXiv:1801.09806 (p. 3). New is the proof without this theorem.

**2. Extension (Theorem E, `solution/extension.md`).** The same holds for **all** f with f(0) = 0, f' > 0 and constant negative Schwarzian derivative. Up to scaling and x → -x these are

    f_c(x) = (e^{(1+c)x} - 1) / (1 + c e^{(1+c)x}),   0 ≤ c ≤ 1:

c = 0 is Wright's equation; for 0 < c ≤ 1 they are the logistic functions, moved to an arbitrary working point, and c = 1 is x' = -μ tanh x(t-1). The food-limited equation and Nazarenko's equation of population
dynamics are of this kind. For every c the periodic orbits are exactly the C¹ curves from the Hopf points μ_k*, without folds (dμ/dα > 1 for k ≥ 1) and without isolas. So there is exactly one slowly oscillating
periodic orbit for every μ > π/2, none for μ ≤ π/2, and the number of periodic orbits is #{k : μ_k* < μ}.

The supplement `solution/slope_bound.md` (Theorem S) sharpens the bound for the slope to that of the main result: dμ/dα > 4k + 1 for all 0 ≤ c < 1 and k ≥ 1. For c = 1 we have dμ/dα = 4k + 1, so this is the best constant for the class.

* *For 0 < c < 1 and μ > π/2* we found uniqueness of the slow orbit in the literature only for large μ (Xie, quoted in Kennedy's dissertation, without an explicit bound; Beretka and Vas 2020 for Nazarenko's equation, with bounds
  between μ = 84 and μ = 382 in their examples). We found nothing that excludes folds away from the Hopf points, and no statement that there are no isolas; the latter may be accessible from López-Nieto's theorems
  (arXiv:2506.07660), see `extension.md`, Section 8. That there are at least #{k : μ_k* < μ} periodic orbits is known (Mallet-Paret 1988, quoted by Kennedy).
* *For c = 1* the content is known (Krisztin 2000; López-Nieto, arXiv:2002.01313).
* *The range μ ≤ π/2.* We do not count this part of Theorem E as new. That there is no periodic orbit is proved in refereed papers for c = 0 (van den Berg and Jaquette), for c = 1, and for 0 < c < 1 if μ ≤ 37/24 or
  μ < 2πc/(1+c)² (both: Díaz, Hasík, Kopfová, Trofimchuk, arXiv:2502.15965). For all μ < π/2 and a much larger class of f it was claimed in two manuscripts from 2026 that are not refereed (K. Jin, corroborated in Physics
  Commons #570; H.-Y. Wu), and for μ = π/2 and 0 < c ≤ 0.1 in a third one (anonymous). For μ = π/2 and 0.1 < c < 1 we found no earlier claim, but the estimates in Jin's manuscript seem to cover this case. What is new in
  Theorem E concerns μ > π/2, with the exceptions named in the items above.
* Theorem E proves a conjecture of Liz and Röst (arXiv:0807.3452, Conjecture 1(b')) for these f without instantaneous damping.
* The topological half is proved for every real-analytic f with f(0) = 0, f' > 0 (Theorem 2.6): a curve of slow orbits with three properties implies everything. The quantitative half shows that f_c has such a curve for every c.

## Which open part it addresses

The problem PC-4690 asks whether μ = α(1 + kL(α)) is strictly increasing on the whole slow branch for every k ≥ 1. The answer "yes" already follows from #148 + #11278 *with* the uniqueness theorem. The main text
gives a complete and self-contained proof, and describes all components of periodic orbits. The extension answers the same question for the class above.

## Method

1. Every periodic orbit is a rescaled slowly oscillating one (discrete Lyapunov functional, Cooke's rescaling; known, see Jaquette, arXiv:1801.09806, Theorem 1.2).
2. Validated continuation of the slow orbits from the Hopf point in Fourier space (as in the work of Lessard; the unknowns are those of #148) with an enclosure of the tangent: for c = 0 one parameter (348 cells, up to
   α = 3.0076); for the class two parameters, path parameter and c (479 strips, 35031 cells), up to α = a_0(c) between 3.6 and 4.8. Ball arithmetic (Arb).
3. Analytic estimates for larger α (for c = 0 they use ideas of #11278): the linearised problem is invertible, and αL(α) is strictly increasing; continuation to α = ∞. For the class the estimates are uniform in c, although
   αL(α) grows like e^α for c = 0 and like a multiple of α for c > 0.
4. The bound dμ/dα > 4k + 1 for k ≥ 1 (supplement): for c ≤ 4/5 the same cells with a comparison for the derivative of αL(α), and a one-sided estimate for large α. For c near 1 the difference (αL)' - 4 is of the order (1 - c)²; an exact
   identity (the integral of f(x(t)) f(x(t-1)) over a period is 0) shows this factor, and cells in the variables α, (1 - c)²/c and estimates of the even part of the orbit give the sign.
5. The planar curves {(x(t), x(t-1))} of two periodic solutions with the same μ are disjoint or equal. The rescaling keeps these curves and moves μ from α to α + mαL(α). As αL(α) is strictly increasing, every slow orbit can be
   compared with the constructed ones, whose planar curves grow from 0 to ∞. So it is one of them. This step is the same for all real-analytic f with f(0) = 0, f' > 0. The idea to compare orbits with different parameters by
   rescaling both of them is López-Nieto's (arXiv:2506.07660, Lemma 5.2).

## Reading order for a referee

*Main result.* `solution.md` Section 1 (statement), Section 7 (every slow orbit lies on the constructed curve; one page), Section 8 (Theorem 1 from it); Section 6 lists what Section 7 needs from the constructed curve; Section 2 proves the
classical facts on zeros and planar curves; the quantitative part is Section 4 with the program (moderate α) and Section 5 (α ≥ 3, by hand).

*Extension.* `extension.md` is self-contained; its Section 2 proves the topological part again for general f. Section 1 (class, statement, table of the steps that transfer and of those that are new), Section 2 (reduction to the
slow curve), Section 3 with `certify_family.py` (moderate α), Sections 4 and 5 with `check_tail_family.py` (large α), Sections 6 and 7 (continuation to infinity, conclusion), Section 8 (earlier work, limits).

*Supplement.* `slope_bound.md` uses Theorem E and the notation of `extension.md`. Its two halves are c ≤ 4/5 (Sections S2, S3) and c ≥ 4/5 (Sections S4 to S6); from the first one, the second one
uses only Lemma S.2, the remark after Proposition S.3 and the function `numbers` of `check_slope_tail.py`. Of the results above only the constant 4k + 1 in item 2 depends on the supplement.

## Files

| Path | Content |
|---|---|
| `solution/solution.md` | main result: statement, full proof, relation to earlier work, limits |
| `solution/code/`, `solution/data/` | its programs (`certify_curve.py`: part of the proof; `check_tail.py`: the inequalities of Section 5, which can also be checked by hand), centres, certificate, outputs |
| `solution/extension.md` | the extension: statement, full self-contained proof, relation to earlier work, limits |
| `solution/code_extension/` | its programs (`certify_family.py` with `family_fourier.py`, `check_tail_family.py`: part of the proof), table and figure, `tests/` |
| `solution/data_extension/` | logs of the programs for every strip and every box, outputs of the tests |
| `solution/slope_bound.md` | supplement to the extension: dμ/dα > 4k + 1 for 0 ≤ c < 1, k ≥ 1; statement, proof, tests |
| `solution/code_slope/`, `solution/data_slope/` | its programs (`certify_slope.py`, `check_slope_tail.py` for c ≤ 4/5; `certify_near_one.py` with `symmetric_fourier.py`, `check_near_one_tail.py` for c ≥ 4/5: part of the proof), `tests/`, logs |
| `solution/figures/` | `nested_curves.png` (main text), `branches.png` (extension) |
| `solution/notes/` | `novelty_check.md`, `novelty_extension.md`: what was searched for newer work, when, and what was found |
| `reviews/` | reports of the referees and their programs; additional verifications, not part of the proofs: `ext_B_all/` and `ext_B_slope/` (second certificates for Propositions 3.3 and S.1), `main_without_arb/` (inputs of the main result without Arb) |

## Reproduction

```
pip install --user python-flint==0.9.0 numpy
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1

cd solution/code                                     # main result
python3 certify_curve.py ../data/centers.json 16     # Propositions 4.5, 4.6; about 20 s on 16 cores
python3 check_tail.py                                # inequalities of Section 5; 1 s
bash ../../reviews/main_without_arb/run_all.sh 15    # the same inputs once more, without Arb (needs mpmath and sympy; 5 min of CPU time)

cd ../code_extension                                 # extension
python3 certify_family.py all strips.json 16         # Proposition 3.3; 10 to 13 h of CPU time, depending on the load of the machine; about 1 h with 13 processes
python3 certify_family.py all part.json 16 0/20      # every 20th strip, for a quick check
python3 check_tail_family.py 1000 16 tail.json       # Lemma 4.1; about 10 s on 16 cores
```

The commands for the supplement are in `solution/slope_bound.md`, Section S8 (the two certificates take about 64 h and 16 h of CPU time, all other commands at most some minutes).

## Reviews

All reports are in `reviews/`, the programs of the referees in its subfolders. The referees of proofs were asked whether the theorem or proposition is proved by the text together with its programs.

| Report | What was checked | Answer |
|---|---|---|
| `review1_analysis.md` | main result: everything except the computer part | yes |
| `review1_computer.md` | main result: Section 4 and its programs; all 348 cells verified again with an own program | yes |
| `review2_structure.md` | extension: Sections 1, 2, 6 to 8 | yes |
| `review2_tail.md` | extension: Sections 4, 5 and their program | yes |
| `review2_curve.md` | extension: Section 3 and its program; 440 of the 479 strips calculated again, 14 verified with an own program | yes; the program did not test that its centres are exactly symmetric (they are; now it tests this) |
| `review3_final.md` | extension: the rewritten text, with Propositions 3.3, 5.1 and Lemmas 4.1 to 4.5 taken as given; the changed places in Sections 4 and 5 | yes |
| `review3_citations.md` | extension: all statements about other papers | 28 statements wrong or imprecise, mostly missing credit or hypotheses |
| `review4_changes.md` | extension: everything that was changed after these reports | no mathematical error; 16 findings on wording and credit |
| `review5_literature.md` | extension: the passages on μ ≤ π/2, changed last | no source misreported, four misleading places |
| `review5_second_program.md` | extension: a second certificate program for Proposition 3.3, written separately by the referee of `review2_curve.md` | yes, it proves the proposition, after one formal correction. With the corrections recommended there (made by the author, checked in `review9_last_check.md`) it verified all 479 strips (`ext_B_all/`, 21618 cells, finished on 2027-01-01 12:04 UTC); an additional check, not a part of the proof |
| `review6_slope_moderate.md` | supplement: Section S2 and its program | yes, if the run of the program ends with VERIFIED (it did) |
| `review6_slope_large.md` | supplement: Section S3 and its program | yes, after the corrections listed there (none of them changes an estimate) |
| `review7_cells.md` | supplement: Sections S4, S5 and their program | yes, if the run of the program ends with VERIFIED (it did) |
| `review7_tail.md` | supplement: Sections S4.1, S6 and their program | yes, after the corrections listed there: a gap in the proof of Lemma S.9, and a wrong factor in one of the crude inequalities for α ≥ 40 in `check_near_one_tail.py` (function `large`; the correct inequality is true as well) |
| `review8_supplement.md` | supplement: the final version as a whole, with these corrections | yes; nine findings on labels, descriptions, one test, typography and this file |
| `review9_last_check.md` | what was changed after these reports, in all texts; the corrections and the output of the second certificate program; this file, `status.json`, `plan.md`; the commands of the section Reproduction in a clean copy | no error in a statement or a proof; 13 findings on the accompanying files, tests and notes. The corrected files were then compared again (Section 8 of the report): all corrections are made and right |
| `review10_second_slope.md` | supplement: the driver with which the second program verifies Proposition S.1 (P' > 4 for c ≤ 4/5 and α ≤ a₁(c); the estimates for larger α are in Section S3) once more | yes, if the run ends with "VERIFIED BY THE SECOND PROGRAM" (it did: `ext_B_slope/`, 0.06 ≤ c ≤ 4/5, 5662 + 26381 cells, 2027-01-01 19:04 UTC), together with `ext_B_all/` for c ≤ 0.06; no correction. An additional check, not a part of the proof |
| `review11_additions.md` | what was added after `review9_last_check.md`, and the output in `ext_B_slope/` | all numbers, check sums and mathematical statements are right; seven findings on wording (two wrong details, three statements that could mislead), all worked in |
| `review12_without_arb.md` | main result: the three programs in `main_without_arb/` that verify its computer-assisted inputs without Arb: the curve and the numbers of Section 5 with programs of the first two referees, the junction (Proposition 4.6) with a new program of the author | yes to both questions: the new program proves Proposition 4.6 (the referee confirmed this with two calculations of their own), and the three programs cover every computer-assisted input of Theorem 1; eight small findings (tests of the data that were missing in the script, wording), worked in or noted in `main_without_arb/README.txt` |

The corrections are made; in `solution.md` they concern only wording, credit, one name in the list of inputs and Figure 1, and #17213 contains the corrected text "with two small edits" (so the issue says; we did not compare the files). Two remarks without consequence about `certify_slope.py` (nos. 7 and 8 in `review6_slope_moderate.md`) are answered in the text of the supplement, because the program was not changed after its run. After
`review9_last_check.md` only the following was added or changed: the paragraph on the second verification at the end of Section S2 of the supplement (with the new check sum of this file in `solution/data_slope/SHA256SUMS`), the last four rows of this table, two lines on the last searches in `solution/notes/novelty_extension.md`, the second item and the last sentence of the first one under "Limitations", one line in the section Reproduction, the row `reviews/` in the table of files, the words on #17213 in this section, and entries in `status.json`, `plan.md` and `log.md`; in `reviews/` the folders `ext_B_slope/`, `ext_X/`, `material11/` and `main_without_arb/` are new.

## Sources used

- J. Jaquette, *A proof of Jones' conjecture*, https://arxiv.org/abs/1801.09806
- J. B. van den Berg, J. Jaquette, *A proof of Wright's conjecture*, https://arxiv.org/abs/1704.00029 (published in J. Differential Equations 264 (2018), 7412–7462)
- J. Jaquette, J.-P. Lessard, K. Mischaikow, *Stability and uniqueness of slowly oscillating periodic solutions to Wright's equation*, https://arxiv.org/abs/1705.02432
- J.-P. Lessard, *Recent advances about the uniqueness of the slowly oscillating periodic solutions of Wright's equation*, https://arxiv.org/abs/0909.4107
- I. Balázs, G. Röst, *Hopf bifurcation for Wright-type delay differential equations: the simplest formula, period estimates, and the absence of folds*, https://www.math.u-szeged.hu/~balazsi/articles/BalazsRost2020.pdf; earlier preprint without the part on folds: *Hopf bifurcation and period functions for Wright-type delay differential equations*, https://arxiv.org/abs/1801.04325
- A. López-Nieto, *Periodicity in delayed self-regulation is a predator-prey process*, https://arxiv.org/abs/2506.07660
- A. López-Nieto, *Global bifurcation of periodic solutions in delay equations with symmetric monotone feedback*, https://arxiv.org/abs/2002.01313
- T. Krisztin, *Periodic orbits and the global attractor for delayed monotone negative feedback*, Electron. J. Qual. Theory Differ. Equ., Proc. 6th Coll. QTDE (2000), No. 15, https://doi.org/10.14232/ejqtde.1999.5.15
- S. Beretka, G. Vas, *Stable periodic solutions for Nazarenko's equation*, Commun. Pure Appl. Anal. 19 (2020), 3257–3281, https://doi.org/10.3934/cpaa.2020144 (only the publisher's page with the abstract, Table 1 and the references, and the citation contexts on Semantic Scholar)
- Á. Garab, T. Krisztin, *The period function of a delay differential equation and an application*, Period. Math. Hungar. 63 (2011), 173–190, https://doi.org/10.1007/s10998-011-8173-2 (abstract only)
- E. Liz, G. Röst, *Dichotomy results for delay differential equations with negative Schwarzian*, https://arxiv.org/abs/0807.3452
- E. Liz, M. Pinto, G. Robledo, S. Trofimchuk, V. Tkachenko, *Wright type delay differential equations with negative Schwarzian*, https://arxiv.org/abs/math/0111285
- M. Díaz, K. Hasík, J. Kopfová, S. Trofimchuk, *Global stability of Wright-type equations with negative Schwarzian*, https://arxiv.org/abs/2502.15965
- K. Jin, *Global attraction for Wright-type delay equations with negative Schwarzian derivative*, manuscript, not refereed, https://github.com/MColbrook/AIM/pull/218 (read, but the proof was not checked)
- H.-Y. Wu, *The generalized Wright conjecture for equations with negative Schwarzian derivative*, preprint, not refereed, https://doi.org/10.5281/zenodo.25591874 (only the abstract, through Semantic Scholar)
- Anonymous, *Global attractivity at sharp stability thresholds for a band of delayed feedbacks: discrete population models with long delay, Wright-type equations and the food-limited equation*, preprint, not refereed, https://doi.org/10.5281/zenodo.25554608 (only the abstract, through Semantic Scholar)
- B. Kennedy, E. Stumpf, *Multiple slowly oscillating periodic solutions for x'(t) = f(x(t-1)) with negative feedback*, https://arxiv.org/abs/1512.09174
- B. B. Kennedy, *Differential delay equations with several fixed delays*, dissertation, Rutgers 2007, https://doi.org/10.7282/T3348KSS
- Physics Commons #148, https://github.com/OpenRSI-Foundation/physics-commons/issues/148; #570, https://github.com/OpenRSI-Foundation/physics-commons/issues/570; #11278, https://github.com/OpenRSI-Foundation/physics-commons/issues/11278; #17213 (the main result of this run), https://github.com/OpenRSI-Foundation/physics-commons/issues/17213

## Limitations

- The proofs are computer-assisted (python-flint/Arb, Python, for the extension also double-precision matrix products with error bounds).
  The computer-assisted inputs of the main result were verified once more without Arb (`reviews/main_without_arb/`).
- Proposition S.6 of the supplement (4/5 ≤ c < 1, α ≤ 7) rests on one complete certificate, that of `certify_near_one.py`. Its referee evaluated the bounds again with own code and compared 70 cells with orbits computed in another way
  (`review7_cells.md`). For the other three computations with cells (`certify_curve.py`, `certify_family.py`, `certify_slope.py`) there is a second complete certificate with a program written by a referee, see the table above.
- Nothing is said about stability or connecting orbits. That L itself increases is proved only for c ≤ 0.34 and moderate α; otherwise only αL is treated.
- The extension covers one family of functions (constant negative Schwarzian derivative), not all f with negative Schwarzian derivative, and no instantaneous damping.
- Cao's uniqueness theorem (J. Differential Equations 128, 1996) could not be opened. Its central condition is known to us from two quotations (Kennedy 2007; Beretka and Vas 2020, the latter through the citation data of
  Semantic Scholar) and fails for f_c with c < 1. Somebody with access should compare this with the original. Of Beretka and Vas 2020 and Garab and Krisztin 2011 only the publisher's pages could be read, of the two preprints on
  Zenodo only the abstracts.
