> **Header note (added for the submission).** This is the report of an auditor of the second proof of the run: a
> subagent of the run, of the same model as the author (Claude Opus 5.6), with a fresh context and a brief written by
> the run; it is not an independent review. The report is unchanged below the line, except that the container path of
> the run folder is removed (`../EDITS.md`). Line numbers and versions in it refer to the files as they were when it was
> written; what it asked for was done by the run afterwards, as `../log.md` records. Its working folder
> (`reviews/scratch_*/`) is not included; its session record is in `../trace/subagents/` (see `README.md` in this
> folder). Folders and files of the run that it names (for instance `archive/`, `sources/`, `next_rev/`, the top-level
> `independent/`, `reviews/scratch_*/` and `solution/novelty.md`) are not included (`../EDITS.md`, section 6).

---

# Audit of the second proof of Theorem 4 (`solution/independent/`)

Start: 2027-01-01 17:06:05 UTC. End: 2027-01-01 18:10:13 UTC (both from `date -u`). Auditor: an AI agent with a fresh context.
Audited copy: `reviews/scratch_second_proof/orig/`. The eight files below are byte-identical to those in `solution/independent/` (`cmp`). My working files: `reviews/scratch_second_proof/work/`.

| file | sha256 |
|---|---|
| rnd.hpp | 5b0f7da015285ee89740a240da0e642b65ce80a3a61c981b662f5b175bc0d834 |
| model.hpp | a022b91efa15f3481a594f087de011d40604f58fc81ad60a787f7ff874bed810 |
| orbit.hpp | 22f50eeff24bbd2a41896fb6608173cd8ee8bc068d7b6054ecc041f2a49f3ab5 |
| outer.hpp | edf1cbd56ba59c2ad85868bcdd9e7344f0afd83ac22de72c6ce2a531e219f0da |
| outer.cpp | 4b46d5df709e2f7bcaaebeb218264bd8ed80a17100e96c2dc67d0ab4662b4706 |
| inner.hpp | f2e9c2e1b0d1e6aeeb22593aaa5919d196adc20f00608075bea94a04ff6796f5 |
| inner.cpp | c3b5bef87861cbd62ae35aff10b2f05f01fa2b99ba71d48180e0c09303797abb |
| build.sh | 509fdf1e479858cc1cdb20f84e4db7c2b222bce46ce7022716ceb5ccbf820bba |

## Verdict

I found no error that opens a hole. The three proof commands, run as prescribed, prove (T), (O), (I), (A) and (E); for one part of (E), the bound |u_B'| < 0.1k, one has to use a number that the program prints, because no acceptance test contains it (finding 1).
The sentence "0 NOT proved" alone is not enough: it is also printed when nothing was computed (finding 2). The other numbers of the output have to be read with it; in my run they show that every job was done.

## Findings

No finding is marked ERROR.

1. **HARMLESS, `orbit.hpp:116`: part of (E) is not tested.** (E) asks for |u_B| < 0.03k and |u_B'| < 0.1k. The code tests the first, and only |u_B|/k + |u_B'|/(2k) < 1 for the second. So "NOT proved 0" does not contain |u_B'| < 0.1k.
   No effect on the result: the program prints the largest |u_B|/k + |u_B'|/2k = 0.0442, hence |u_B'| <= 2 * 0.04425 k = 0.0885k. I also ran a copy with the missing test added in every box (`work/edash/`): again 2830 proved, 370 without admissible parameters, 0 not proved; the largest upper bound of |u_B'|/k is 0.060507.
   Correction: require `mulu(Pu,hyp(range(k.d1),range(k.d2)))<0.1` there.
2. **HARMLESS for the runs made, `outer.cpp:39-40`, `inner.cpp:45-46`: the final line does not test completeness.** It counts cells for which a job reported failure. A job that never runs is not counted. With 0 threads both programs print "0 NOT proved" / "NOT proved 0" and exit with code 0, with nothing computed (I tried it). A planted lost job or lost half box in `outer` gives the same final line.
   `outer` prints the volume ratio but does not act on it. `inner` tests the volume inside each parameter box (`inner.cpp:31`) but not the number of parameter boxes.
   In my runs the ratios are 1+1.0e-13 and 1+1.8e-13, the logs contain 8192 and 10240 distinct jobs, all "proved", and the 2830+370 parameter boxes of `inner` tile [0,1]x[0,1/4] exactly (rational arithmetic).
   Correction: count the finished jobs, make the volume a condition of success, reject a thread number below 1.
3. **REMARK, `outer.cpp:7,40`: the volume cannot show a wrong angular range.** It is measured against PIU and TPI themselves. With PIU replaced by 3.0 the output still says 1-8.6e-14. The constants as they stand are right (question 4).
4. **HARMLESS, `inner.hpp:32`:** the double 1.5149 is 8.7e-17 smaller than the decimal 1.5149 in (A). What the gluing needs is 1.05/ln 2 = 1.514830, and the smallest certified margin in the run is 4.9e-8. Correction: use the next larger double.
5. **HARMLESS, `rnd.hpp:118,132`:** a multiplication by 0.5 is not directed. It is exact unless the result is subnormal; then the error is at most 2^-1075, against accepted margins of at least 4.9e-8. I did not write out a propagation bound.
6. **HARMLESS, `outer.cpp:24-28`:** for a D-interval of length <= 1e-9 the halves `dl`, `dr` are not initialised, and the fallback could still select D. To get there D alone needs 25 bisections, and the other variables must be comparably short, in total far more than the depth limit 40 allows. The depths reached were 8 and 16. Correction: initialise always, or return false.
7. **REMARK, `outer.hpp:65`, `inner.hpp:7`:** a NaN would be replaced by 0 (`q2<0?...:0.0`; `std::max(0.0,NaN)`). From reading, neither place is reachable with a NaN in an accepted box: in the first, the inputs are finite once `mkOut` has passed line 53; in the second, rho becomes NaN too and the cell is rejected. Explicit tests would be better.
8. **REMARK, `orbit.hpp:120-121`:** the allowance 1e-9 for cells of unequal length is not derived (the comment "see below" leads nowhere). My estimate: on all 2830 boxes the integrand is at most 64.1 and its coefficient in s at most 2.35 in absolute value; the weights differ from 1/64 by 2.3e-15 in total, the mean of the noise variable from 0 by at most 9.1e-15. So the error is below 2e-13, and the allowance is sufficient.
9. **REMARK: a successful run is weak evidence for the formulas.** Of 29 planted errors, 24 still gave "0 NOT proved" in every proof command run for them, among them wrong signs and a missing factor 2. The margins are large, so wrong inequalities are provable too. The value of the run rests on reading the code and on tests such as those below.
10. **REMARK:** the description says an -O1 build of `inner` reproduces the -O3 log line by line. My -O1 build with the undefined-behaviour sanitizer differs in 2 of 3200 lines, in the last printed digit of a margin. I suspect the unverified floating-point preparation (Newton, polynomial fit); I did not trace it. The counts are equal.

## Answers to the six questions

### 1. Arithmetic: correct
Read line by line, and tested (test A).
* Scalars, intervals (`rnd.hpp:13-54`): rounding direction is an operand of the instruction. Products and quotients take all four combinations; a NaN in any of them gives NaN. A denominator interval containing 0 gives NaN (41-45).
* pi and pi/2 (53-54) are neighbouring doubles on both sides. sin, cos (56-69): reduction with interval pi/2, remainder below 7e-24 for |y| < 0.8, allowance 1e-22.
* Affine forms (73-159): in sums and products the coefficient error is the difference of the two roundings. In the product (110-126) the error contains rad(a)rad(b), which includes the products of error terms; the reduction by half the diagonal products is right because eps_i^2 lies in [0,1].
* Taylor forms (130-155), cube root (`model.hpp:6-11`), secant forms (`outer.hpp:22-31`): derivatives and signs checked; the second derivative is taken on the whole range. The secant forms use a known lower bound and hold only for admissible points, which is how they are used.
* NaN in an acceptance comparison makes it false. Exceptions are the two places in finding 7.
* Noise symbols: 1 and 2 are the parameters, 3 is x, xi or s, 4 is phi or t, 5 is psi or chi, 6 is the position on a segment. I found no symbol used for two different quantities within one evaluation. Symbols are dropped only in `meanover` (156), for a mean over a uniformly distributed variable, which is sound; the error term is dropped only in `model.hpp:91`, where the result is a trial function that is verified afterwards.

### 2. Formulas: correct
Checked by hand against the text, and numerically against a reference that starts from (1.1) (tests B, C, D).
* `model.hpp`: (1.5) at 33-39, lower bound of Gamma_L at 47-54, tide without 1/r (the quadrupole form for small r) at 58-69, (5.4) and its derivative at 72-77, com and gcom at 100-104.
* `outer.hpp`: (5.1) at 53, (5.2) at 56 and 73, (5.3) at 57 and 73. Y^2 < 8+4R^3(1-2a)-4R Gamma_L (53) follows from Gamma > Gamma_L.
* Bounds for D near 0 (46): |a| <= c/(1-r), |b|,|e| <= c/(1-r)+c/(1-r)^2, with 1-r >= D; they follow from (1.2) and are sharper than those in the text. For D near 1 the forms without 1/r are regular.
* Neck (59-67, 74-77): (6.1), (6.2) with the signs of sin(psi), cos(psi) kept; Lemma 5 re-derived. The bound of Q_2 near the other primary (36-39) is re-derived: c Delta^(-3/2) <= g tau^(3/2), S^2/Delta <= (1-tau)/r, minimum 0.4 w tau*^(3/2) at tau* = -0.6w/m.
* `inner.hpp`: (5.8) at 12-17, (5.5), (5.6) at 27-28, (5.7) at 30-31, gluing cost at 32-37.
* `orbit.hpp`: (7.1) at 12-16, (7.2) at 97-102, (7.3) at 117-120.

### 3. Orbit: correct
With v = b_sigma - b~ - sigma z~ one gets v' = i nu v + P[Mv - d + sigma(M z~ - e^(i nu s) w')], M a mean of D_b g over a segment in the tube. This gives |v| <= PE, and the tube is not left because PE < Z. Re b~(pi/2) = 0 exactly, so the sign change follows from sigma0 rz > E for P > 0. Reversibility extends the solution to all s.
The code tests each hypothesis before it uses the result: defect finite (95), rz > 0 (102), rho on the level and inside (0,R_L/p^2) at every use (`model.hpp:87-97`), finite Lipschitz constant and linearised defect on the whole tube (105-108), both closing conditions (110), then |u_B| < 0.03k (116, 122) and (T) (123). Missing: |u_B'| < 0.1k (finding 1).

### 4. Cover of the domain: correct
* Parameters: `outer` covers D in [0,1], p in [0,0.2] and [0.2,0.25]; both commands read the same double for 0.2. `inner` covers kappa = mu^(1/3) in [0,1], p in [0,0.25]. k > 4 is Lemma 1(c).
* Outer region: x in [0,4] or R = xi^2 R_L with xi in [0,1]; phi up to 3.1415926535897936 (3.2e-16 above pi); psi up to 6.283185307179587 (6.4e-16 above 2 pi).
* Inner region: s up to 1.5707963267948968 (1.6e-16 above pi/2), chi as psi, t up to 0.63 >= 0.6+0.03.
* Limits: a box leaves (O) only if |U|^2-0.09x^2 < -1e-12. A box counts as core only if |u^|^2 < 0.09, and the double 0.09 is below the decimal. A box counts as outside only if |u^|^2 > 0.3600000001. So |u| = 0.3k and 0.6k are covered on both sides.
* Discarding (`outer.hpp:42,43,53,71`, `inner.cpp:27-28`, `inner.hpp:20`): each rule excludes only inadmissible points.
* The reflection (phi,u) -> (-phi,-conj u) is used correctly; (E) supplies the symmetry of u_B.

### 5. Acceptance: correct for the prescribed commands, but the final line is too weak (findings 2, 3)
* A box is accepted only if lower bounds over the whole box are > 0 (`outer.hpp:73-77`, `inner.cpp:18`). In the neck the factor after q must be positive as well, which covers y = 0.
* The cut-off cost is complete: all four values F_W, F_g, G_W, G_g must exceed it, with |f| <= zeta/sqrt(1-zeta^2), for every box that is not entirely inside |u^| < 0.3.
* Depth limit, evaluation limit and a failed orbit all return "not proved"; both halves of a bisection must succeed. With depth limit 3 `outer` reports 103 NOT proved and exit code 3; `inner` on a coarse grid with no halving reports 30. With an unwritable log path `outer` crashes without a final line.
* With at least one thread I see no way to lose a job: one atomic counter, results added under a lock. An uncaught exception in a thread ends the program.

### 6. The five statements
(E): `inner` (orbit.hpp), except |u_B'| < 0.1k, which follows from the printed number. (T): `inner`, `orbit.hpp:123`. (O): `outer`, both commands together. (I): `inner`, including the limits on B, because boxes with t = 0 are evaluated with derivatives. (A): `inner`.

## Tests

**Proof runs** (5 threads, my own build):

| command | result |
|---|---|
| outer, p in [0,0.2] | 512 cells, 0 NOT proved; 15111 accepted, 2261 discarded, depth 8, volume 1+1.0e-13; 0.5 s |
| outer, p in [0.2,0.25] | 640 cells, 0 NOT proved; 46984 accepted, 7827 discarded, depth 16, volume 1+1.8e-13; 2.0 s |
| inner | 2830 proved, 370 without admissible parameters, 0 NOT proved; 5029886 evaluations; mean in (T) >= -16.029; 18.2 s |

Apart from times and thread numbers these are the numbers in `results/summary.txt`, which I read after my run. Also complete with the same counts: -O1 with undefined-behaviour sanitizer (no report), and the build with `portable/` in place of AVX-512. Complete with other subdivisions: outer 29 x 13 and 37 x 17 cells.

**Tests against my own references** (Python, mpmath; nothing imported from the repository). Affine forms were evaluated at the noise values of the point, which is stricter than testing the range.

| test | size | violations |
|---|---|---|
| A. arithmetic, 60 digits | 102000 results, up to 4 points each | 0 |
| B. outer forms (F, G, Y^2, tide, q, Gamma_L ...) against the raw field (1.1) | 37995 admissible points, 536609 values; D to 1e-6 of 0 and 1, p to 1e-7, near Gamma_L and the neck | 0 (see note) |
| B. m_g of Lemma 5; bound of Q_2 near the other primary | 367 boxes; 20000 points | 0; 0 |
| C. inner leaves and orbit cells against my own shooting orbit | 474 parameter boxes, 22752 orbit values, 174810 leaf values at 49980 points; 90 boxes just below the critical energy, 40 with p <= 0.015 | 0 (see note) |
| C. formulas (5.5)-(5.7) with given u_B | 1500 points | 0; direct quotients agree to 1e-15 |
| C. (5.8) at distance t <= 1e-5 from B | 600 points | 0; agreement 4e-11 |
| D. defect, Lambda, linearised defect, rz, closing conditions | 100 boxes, 1194 points | 0 |
| E. leaves taken from the real runs | outer: 6528 dumped lines (three samples, 18976 admissible points); inner: 432 leaves, 2272 points | 0 |
| F. cover: random physical points must lie in an accepted leaf | 61500 outer, 13500 inner points | 0 not covered |
| G. the 370 discarded parameter boxes, 5 values of kappa at the smallest p | largest Gamma-Gamma_L = -0.013 | 0 |

Note on messages that were not violations. In B, one run first reported 2 deviations of the tide a at x = 1e-6; they came from cancellation in my reference and vanished with 90 digits. In C, the first four runs printed 9 messages for forms that were NaN; such a form claims nothing and its box is not accepted. My script was corrected and later runs skip them.

**Planted errors** (16 in outer, 13 in inner; one change each, in `work/mut/mutate.py`):

| planted error | proof run | noticed by |
|---|---|---|
| sign of b in (5.2) | first command 0 NOT proved, second stopped at 120 s | B |
| factor 2 missing in (5.3); in Gamma_L; factor 1/2 of Lemma 5 missing | 0 NOT proved | B |
| h_phi term dropped in the neck | 0 NOT proved | B, only after I added a direct test of the brackets of (6.1), (6.2) |
| sign of Re h in Im(h conj U) | both stopped at 60 s | B |
| products of deviations lost; Taylor remainder lost | 0 NOT proved | A, B |
| rounding to nearest | refused, "rounding test failed" | program, A |
| a-priori bound of b, e halved | 0 NOT proved | B, 3 values only |
| admissible boxes discarded (small Y^2; energy) | 0 NOT proved | B |
| half of an x-bisection lost; x-range too short | 0 NOT proved | printed volume, F |
| last outer job lost | 0 NOT proved | printed volume only |
| phi-range 3.0 | 0 NOT proved, volume 1 | F |
| sign of the u_B' term; of Q_2; of h_phi; in the orbit equation | NOT proved 0 | C |
| gluing cost 10 times too small; orbit radius 0; boxes with abs(u^) > 0.5 discarded | NOT proved 0 | C |
| wrong approximate orbit | stopped at 150 s without a final line; 63 parameter boxes accepted by then, the log has 46300 refusals with the reason "tube" | program |
| half of a t-bisection lost | stopped at 150 s without a final line; no box accepted, 15599 refusals with the reason "coverage" | program |
| t-range 0.5; chi-range 6.0 | NOT proved 0 | F |
| last inner job lost | 2829+370, NOT proved 0 | printed count only |
| closing conditions of the orbit not tested | NOT proved 0 | D |

## What I did not check
* `portable/`, the other scripts in the folder and the recorded control runs were not audited. I used `portable/` once as a comparison.
* Compiler, processor and the AVX-512 instructions are trusted, apart from the tests above. I did not use a tool that detects uninitialised memory; I only read for it.
* The text outside Theorem 4: Proposition 2, section 9, the quoted literature. Of the reduction I read and re-derived Lemma 1, Lemma 5, (1.5), (4.1) and the formulas named above. The step from (3.3)-(3.5) to com and gcom I tested numerically only.
* The tests use random points. They cannot exclude an error smaller than the error terms, or one confined to a small set that was not sampled.
* The size of the true margins was not computed.
* The other programs for Theorem 4 (`solution/code/`) were not looked at. I read no other report in `reviews/`, and not the log, plan, README or archive.
