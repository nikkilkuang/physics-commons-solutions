> **Header note (added for the submission).** This is the run's raw work log (append-only, times from `date -u`),
> unchanged below the line, as of 22:18:06 UTC, when the files of this folder were taken from the run; the run then
> continued on another, optional question (the entry of 22:13 UTC). It records intermediate states and claims that were
> later changed, among them the first text with isolas left open (20:51 UTC) and the claim "none yet" until 21:46 UTC.
> One hand-typed header time is corrected in the log itself (21:12Z; correct: 21:05:27Z). `prior/` is the folder with the
> output of an earlier run of ours on this problem and a short note from us, `scratch/` the run's working folder; neither
> is included.

---

# Work log (append only, UTC times from `date -u`)

## 2026-12-31 20:21:07Z  Start
- Read task.md, prior/COORDINATOR_NOTE.md, prior/solution/solution.md (all), the programs in prior/solution/code, prior/reviews/README.md, review_section10.md, review_section10b.md.
- Target: Theorem H (no folds on the component from every Hopf point, without Jaquette's uniqueness theorem, without #148 and #11278).

## 2026-12-31 20:30:53Z  Re-run of the prior programs, novelty re-check, plan
- Container limits: cpu.max = 16 CPUs, memory.max = 48 GiB (nproc shows 96, that is the host). python-flint 0.9.0 installed with pip --user.
- Clean copy in scratch/rerun. certify_compact.py: all 152 cells (max Z 0.4888). certify_derivative.py: all 608 parts, alpha' in [-3.8560,-0.2712]. check_junction.py: h(-a*) = 0.049406 +- 9.3e-7 < 0.0495. check_tail_constants.py: all inequalities. compact_certificate.json and derivative_certificate.json are byte-identical with the prior files. Wall time 82 s in parallel.
- Novelty re-check 20:23-20:25 UTC (details: solution/notes/novelty_check.md): no Commons issue on PC-4690; only #148 and #11278 on this equation, no new comments since 2026-12-13 / 2026-12-28; arXiv: nothing on this question after 2026-12-28.
- Re-derived by hand prior Sections 2 and 5 (all formulas), no error found.
- Design decision: rewrite the compact part in the space with weight |k| on z_k (equations not divided by ik). Then the map is C^1 in (x, omega) and the curve is C^1 by the implicit function theorem; the moment argument of prior Section 9(d) is not needed. Rewrite the tail for "good orbits" (no return map, no Schauder).

## 2026-12-31 20:31:52Z  M1 done
- plan.md (exact statement of Theorem H, gap list S0-S10, routes R1-R4), solution/notes/novelty_check.md, status.json written.

## 2026-12-31 20:41:06Z  New certificate for the compact part (S1, S2)
- solution/code/fourier.py: own floating-point solver (unscaled equations), agrees with prior tables (alpha(0.885) = 3.0076313404, P' = 20.10716627).
- First version of certify_curve.py with weights W_TAU = W_S = 2, beta = 3/4: contraction fine, derivative test failed on 421 of 599 cells (rho 0.92 against 2 x margin 0.32). Cause: the term |tau - taubar| * |k vbar_k| with weight 1/W_TAU.
- W_TAU = 16, W_S = 8, no weight beta: test passes with room; all estimates simplify because |c_jl(s)| <= 1 for |s| <= 1.
- Meshes tried: factor 0.6/0.8/1.0 fail near the Hopf point and in a few narrow cells; final width law min(0.0032, 0.0032((omega-0.75)/0.45)^1.5).
- Final: 348 cells, all verified in 15 s on 15 processes: max Z 0.3401, max E 1.85e-3, max |A| 86.9, alpha'(omega) in [-4.290,-0.869]. Junction: alpha(0.885) = 3.007631340 +- 5.6e-10, x(-a)+a = 0.04941 +- 4.9e-6 < 0.0495.
- Files: solution/data/centers.json, solution/data/curve_certificate.json.

## 2026-12-31 20:46:23Z  Tail program, sources, cross-check
- solution/code/check_tail.py: chain of rounded decimals at eps = 0.0498 and, without monotonicity, unrounded bounds on 2000 subintervals of (0, e^-3]; all pass (smallest lower bound 0.3416 > 0.33).
- certify_curve.py: tests alpha > pi/2 and Im Q > -Re Q removed (alpha' < 0 and alpha(pi/2) = pi/2 imply alpha > pi/2). Rerun: 348 cells verified, same numbers.
- Sources opened in this run (scratch/sources): 1801.09806, 1704.00029, 1705.02432, 0909.4107, 2506.07660, 1801.04325, BalazsRost2020.pdf; #148 period-curvature.md and README, #11278 RETURN.md, ASYMPTOTICS.md, README, main.tex. Both Commons results use [J, Theorem 1.1] to identify their orbits; #148 also to identify the period on overlapping charts.
- scratch/compare_certificates.py: enclosures of alpha and alpha' of the prior certificate (608 parts, other norm and equations) and of the new one overlap on all pairs of overlapping cells.

## 2026-12-31 21:12Z (see `date -u` below)  Sources re-read, new idea for the open part (isolas)
- First full text of solution/solution.md written (20:51Z). Own check of the text against certify_curve.py: formulas agree; numbering of equations in Section 4 out of order, three rounded table values in Section 5 to be corrected.
- Citations checked in the extracted texts: [BJ] Thm 2.2, 4.6, 4.7, Cor 4.8, Thm 4.10; [JLM] Lemma 3.2, Thm 4.1, Thm 1.3; [J] Thm 1.2, Fig. 1, Section 7; [BR] Thm 14; [Le] Thm 1.4, Conj. 1.3; quotes of #148 and #11278.
- [LN] = arXiv:2506.07660 read completely. Its Theorem 2.2 (every component of periodic orbits is an annulus with time and amplitude as global coordinates) and Theorem 2.5 (delay-independent nesting of the planar projections) must be compared with Theorem 1. Its Lemma 5.2 uses Cooke's rescaling to bring two orbits to the same delay.
- Idea: with P(alpha) = alpha L(alpha) strictly increasing (proved in Sections 4, 5) this trick plus the classical nesting at equal delay shows that EVERY slow orbit lies on the curve. Then there are no isolas, and Lemma 3.3, the openness argument and the local analysis at the Hopf point of the first text are not needed.
Thu Dec 31 21:05:27 UTC 2026
- Correction: the header time of the entry above was typed by hand; the correct time is the `date -u` line below it (21:05:27Z).

## 2026-12-31 21:15:03Z  New text (Theorem 1: no folds AND no isolas), own checks
- solution/solution.md rewritten: Section 7 proves, without [J, Theorem 1.1], that every slowly oscillating periodic orbit lies on the constructed
  curve (nesting at equal mu + Cooke rescaling + P strictly increasing). The statement is now stronger than Theorem H: the components of the set of
  all periodic orbits are exactly the C^1 curves from the Hopf points; no folds, no isolas. The first text (Theorem H proved with the implicit
  function theorem and a local analysis at the Hopf points, isolas left open) is kept in scratch/text/old_theoremH.md as a fallback.
- Hand check of every step of Sections 2-8 and of all formulas of Section 4.4 against certify_curve.py: no mathematical error found. Fixed: numbering of
  equations in Section 4; three rounded table values in Section 5; [LN] is now credited (annulus, nesting, idea of its Lemma 5.2).
- certify_curve.py, full run, 8 processes, 32 s: junction verified (alpha(omega_0) = 3.007631340 +- 5.6e-10, x(-a)+a = 0.04941 +- 4.9e-6 < 0.0495); all 348
  cells verified, max Z 0.3401, max E 1.85e-3, max |A| 86.9, max rho 5.693, alpha'(omega) in [-4.290,-0.869].
- check_tail.py: all inequalities pass; the tightest is 0.941 e^3/3 = 6.30016 > 6.3; smallest lower bound of eps*Pi_1 on 2000 intervals 0.3416 > 0.33.
- Planted errors (scratch/planted/run_planted.py, 22 s): 15 damaged copies of program or data all rejected, undamaged control accepted.
- Nesting, floating point (scratch/nesting/test_nesting.py): ten curves Gamma_alpha between alpha = 1.6102 and 3.0076 strictly nested; matched pair
  m = 3, n = 4 (alpha = 2.763846, 2.451817, mu = 53.802543): V = 7 for all t and 12 phases, min |(w(t), w(t-1))| = 0.1313.
- Direct time integration of the delay equation without Fourier series (scratch/tools/time_integration.py): P agrees with the Fourier solver to 8 decimals at
  alpha = 2.2694, 2.6260, 2.8891, 3.0076; for a = 3.0076, 3.2, 3.5, 4, 4.5, 5 all bounds of Section 5 hold (eps*P' between 0.9935 and 0.9999, proved: >= 0.33).
- Next: README, plan, status; then the fresh-context review.

## 2026-12-31 21:24:36Z  Reviews started, second novelty pass, survey read
- 21:16: two referees with a fresh context started on frozen copies (scratch/review_v1/A, B; checksums in scratch/review_v1/snapshot.sha256; solution.md b1cc27b9...).
  Referee 1: Sections 1-3, 5-8 and the claims on earlier work. Referee 2: Section 4, the programs, the data, own independent program.
- plan.md rewritten (state of S0-S10, checklist), status.json updated (claim still "none yet"), README.md created.
- 21:18-21:22 second novelty pass for the stronger statement (no isolas, uniqueness, nesting), arXiv and Commons: nothing new; notes/novelty_check.md extended.
- Survey [KS] = arXiv:1512.09174 opened (scratch/sources/1512.09174), Section 2 read: the planar curves (x(t), x(t-1)) go back to Kaplan and Yorke; Nussbaum and Cao used them
  for uniqueness under concavity conditions. Credit added to solution.md Section 9.
- Figure 1 added (solution/figures/nested_curves.png, code/make_figure.py, floating point, illustration). matplotlib 3.11.2 installed with pip --user.
- These edits were made in solution/ after the frozen copies were taken; no mathematical statement or proof was changed.

## 2026-12-31 21:44:46Z  Review of the computer-assisted part: passed
- reviews/review1_computer.md (written 21:43): "Are Propositions 4.5 and 4.6 proved by the text together with the program? YES. No repair is needed." No FATAL, GAP or MINOR item.
- The referee wrote an own program (midpoint-radius arithmetic on doubles with rounding bounds, exponentials from mpmath, no Arb, other splitting of the estimates): all 348 cells verified,
  max Z 0.3344, max rho 2.359, smallest relative margin of the sign test 0.297; an own proof of Proposition 4.6 with radius 9.3e-33: a_* = 3.007631340421102865..., X(-1)+a_* = 0.049406492409124.
  Own time integration of the delay equation at 1740 points: all alpha, alpha' inside the stored enclosures. 42 damaged programs and 25 damaged data files tested.
- The referee's scripts and outputs are kept unchanged in reviews/review1_computer_code/.
- The report on the other sections (analysis, topology) is still to come.

## 2026-12-31 21:46:07Z  M2 done: both reviews passed, claim upgraded to "full solution"
- reviews/review1_analysis.md: "Does the text, together with the statements of Section 4, prove Theorem 1? YES." No FATAL, no GAP; 2 MINOR, 5 WORDING.
- reviews/review1_computer.md: "Are Propositions 4.5 and 4.6 proved by the text together with the program? YES." No repair needed.
- All seven remarks checked against the sources ([J, Section 7, Conjecture 7.1], [LN, (1.5)-(1.7), Section 2], [BJ, Corollary 4.8]) and repaired in solution.md and notes/novelty_check.md.
  Only wording, attribution and the list of external theorems changed; no mathematical statement and no proof step.
- README.md, status.json, plan.md updated. Next: plan the stretch target.

## 2026-12-31 22:13:31Z  Stretch target: exploration (floating point only, nothing claimed)
- Scripts in scratch/stretch/: ff.py (Fourier solver), norms.py and norms_om.py (operator norms), tail.py (time integration for alpha >= 3).
- Candidate class: f_c(x) = (e^{px}-1)/(1+c e^{px}), p = 1+c, 0 <= c <= 1 (c = 0 Wright, c = 1 tanh, c > 1 by x -> -x). These are, up to a scaling of x and f, the increasing
  f with f(0) = 0 and constant negative Schwarzian derivative; y = f_c(x) solves the food-limited equation y' = -mu (1+y)(1-c y) y(t-1).
- Floating point: P'(alpha) >= 4 at all sampled points (c = 0, .01, .03, .1, .3, .6, 1; alpha 1.6 to 3), equality for c = 1 (L = 4). Hopf bifurcation supercritical for all c in [0,1].
- Norms for a two-parameter certificate at alpha <= 3: frequency as parameter |A D_om| <= 230, |A D_c| <= 110 for c <= 0.3; alpha as parameter |A D_alpha| <= 25, |A D_c| <= 150 for c >= 0.3.
- Tail quantities for a in [3,7], c in [0,1] measured (tail.py): the interaction term S/K <= 0.102 at a = 3 for all c, about 0.034 at a = 4.
