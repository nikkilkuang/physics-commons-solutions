> **Header note (added for the submission).** This is the report of an auditor of the programs of the run: a subagent of
> the run, of the same model as the author (Claude Opus 5.6), with a fresh context and a brief written by the run; it is
> not an independent review. The report is unchanged below the line, except that the container path of the run folder is
> removed (`../EDITS.md`). Line numbers and versions in it refer to the files as they were when it was written; what it
> asked for was done by the run afterwards, as `../log.md` records. Its working folder (`reviews/scratch_*/`) is not
> included; its session record is in `../trace/subagents/` (see `README.md` in this folder). Folders and files of the
> run that it names (for instance `archive/`, `sources/`, `next_rev/`, the top-level `independent/`,
> `reviews/scratch_*/` and `solution/novelty.md`) are not included (`../EDITS.md`, section 6).

---

# Code audit of the verifiers in solution/code (2026-12-31)

Question: can `outer` / `inner` print PROVED although a stated inequality of solution.md section 4 is false somewhere, or although part of the domain was never checked?

**Answer: no such possibility was found.** No unsound step. Three weaknesses exist that would be unsound in situations which the scripts never reach (issues 1-3).
What is still missing is not in the code but in the record: the complete logs that exist belong to an older source version (issue 4).

Audited files (sha256, first 12 digits): iv.hpp 57af4b81108d, model.hpp 518b8402d161, orbit.hpp 382a966eca7f, outer.cpp 6ad892e365fe, inner.cpp cf850cd374f9, build.sh 5811edbb3ddd,
run_outer.sh 14d1268266a5, run_inner.sh d340bb261d04. They did not change during the audit. All tests are in `reviews/scratch_code/` (`ivtest`, `lib`, `cover`, `mut`, `nan`, `optcmp`).

**How the "true values" were obtained.** `lib/truth.py` evaluates F_W, G_W, F_g, G_g, Re(Xu/ku), T_B only from the Hamiltonian (1.1), the form lambda, S=Re(conj(Z)w) and the definitions (2.1), in long double;
B comes from integrating the flow of X (DOP853) with symmetric shooting. No formula of sections 3, 5, 6, 7 is used (one exception: for p<0.03 the orbit test integrates (3.2) in scaled form, because long double cannot resolve alpha otherwise; both agree at larger p). The vector field was compared with 40-digit numerical derivatives of Khat (difference 4e-16).
`lib/auditlib.cpp` calls the unmodified headers; its bounds agree bit for bit with those of the programs on 806 289 outer and 44 207 inner boxes, so tests of the library are tests of the programs.
The checkers were themselves tested: replacing 24 by 24.05 or beta k^2=2 by 2.001 in the truth gives > 160 000 violations; removing one box, or moving one face by 1 ulp, is reported by the tiling check.

---

## 1. iv.hpp - correct

Argument
* `dn/up` (iv.hpp:14-15): the subtracted number is >= ulp(x) also after rounding, x-ulp(x) is a double, so `dn(x)<=x-ulp(x)`; the exact result lies within ulp/2 of x. The term 2^-1070 covers subnormals.
* `+ - * /` (24-36): end-point formulas; 0*inf and inf/inf give NaN in `hull4` and then the whole line; a divisor that contains 0 (or a NaN) gives the whole line. `sqr`, `isqrt`, `cube` are end-point formulas with the right rounding directions (37-49); `cbrt` is verified by cubing, otherwise `abort()` (51-63).
* `sincos_pt` (73-84): degree 21/20 at |y|<=1, remainders 1/23! and 1/22!=8.9e-22<1e-21; doubling formulas exact. `isincos` (93-107): critical points m pi/2, |m|<=5, tested against outward rounded bounds; enough for |x|<=8 (largest argument used: 2 pi).
* NaN: `dn(+inf)` and `up(-inf)` are NaN, and `sqr`, `hull`, `mag` and `std::min/max` can lose a NaN (issue 1). It cannot happen in a box with an admissible point: there every interval contains a finite true value, so no lower bound is +inf and no upper bound is -inf. Boxes without admissible points may be accepted for any reason.
* Flags (build.sh:4-5): zig passes `-O2 -ffp-contract=off -fno-fast-math` to clang; FLT_EVAL_METHOD=0, subnormals are kept, no FMA contraction. Builds with `-O0` for baseline x86-64 and with `-fsanitize=undefined` gave the same box counts and bounds (2 outer slabs, 1 inner range).

Tests (0 violations in all of them)
* exact rational arithmetic, 60 000 random/adversarial intervals per operation (powers of two +-3 ulp, subnormals, zeros, full exponent range) for dn/up, + - * /, sqr, cube, sqrt, cbrt;
* sin/cos against python-flint (200-2600 bits): 150 000 points and 150 000 intervals, many with end points within 4 ulp of m pi/2;
* infinite end points: 4.4 million sampled points in results of all pairs from 134 extreme intervals.
* instrumented interval type: not a single NaN or empty interval in the evaluation of all 806 289 finished outer boxes of three slabs and of all inner boxes of two slabs.

## 2. Coverage - complete

* Scripts: the unmodified `run_outer.sh`, `run_inner.sh` were run with stubs that list the job boxes. The 10 240 outer jobs tile [0,1]x[0,1/4]x[0,4]x[0,3.1415926535897936]x[0,6.2831853071795872] exactly, the 20 000 inner jobs tile [0,1]x[0,1/4] exactly (multiplicity 1, end points compared as doubles). The two rounded constants are > pi and > 2 pi (arb).
* Subdivision: outer.cpp:64-70, inner.cpp:130-135 and 185-190 use the same midpoint for both halves; a box leaves the stack only with code != 0. All finished boxes of outer slabs [0,.025], [.25,.275], [.5,.525], [.975,1] (3.6 million) and inner slabs [0,.01], [.57,.58], [.99,1] were dumped and the tiling was verified exactly, for inner on both levels (parameter boxes; for each of them s-cells x [0,.7] x [0,2 pi]). 0 defects.
* Code 2 in `outer_box`: Gamma<=Gamma_L (model.hpp:26-28, 85), R>=R_L (87), Y^2<0 (92), |U|^2<t1^2x^2 (95-96) are each tested with bounds rounded so that the statement holds in the whole box. 570 000 random code-2 boxes, 6 points each, and all dumped ones: no admissible outer point.
* Code 2 in `evalbox` (inner.cpp:28): |uh|^2>up(t2^2); t<=0.7 suffices because |uh_B|<0.03 is tested before (169). Discarded parameter boxes (166): no admissible point found.
* Caps and flags: cap reached -> `inner` returns false -> the parameter box is halved (114, 169, 185-190); depth limit -> `fail` (outer.cpp:41-48, inner.cpp:177-183); jobs are skipped only if `fail` is set, and `fail` is read after the join. An `abort()` or a crash leaves a line without PROVED. Mutants that fail print FAILED and return 1.
* Lemma 1(c) (k>4, x<4) was rechecked by hand; so the box contains every point of the region.

## 3. Formulas and a-priori bounds - agree with solution.md and with the truth

* Every coded formula was compared with the text term by term: (1.5) model.hpp:13-24; (5.9) 44-52; (5.10) 53-67; (5.1) 91; (5.2) 100-101; (5.3) 102-103; (6.1), (6.2) and Lemma 5 110-124; (5.4) orbit.hpp:43-49; E2 51-53; (7.1) 63-67; (7.2) 125-126; (7.3) 115-116; L and (5.8) inner.cpp:44-51; com, gcom 66-69; (5.5), (5.6) 70-72; (5.7) 79-82; cost 83-85. No discrepancy. `algebra.py` runs through (ALL OK).
* I rederived by hand (7.1) from (3.2), (7.2), (7.3), rho-4, (1.4)-(1.6), the factor 32P of the cost for G, and the inequality 0.3211<0.35.
* The cuts hold for every D in [0,1] and 0<=R<=R_L(D), whatever the energy: 1-r>=D, c/Delta<=gD, c/sqrt(Delta)<=gD^2, c Delta^(-3/2)<=g, Legendre bounds, -0.35g for r>=0.8 (used only if `r.lo>=0.8`, model.hpp:65). In T2 (line 112) they are used on [R,R_L], which is allowed. rho<16 and R<R_L (orbit.hpp:29) hold for the point of L over any u with Im u<k. In mixed boxes the enclosures are right at the admissible points, and only these matter; an empty intersection leads to rejection (orbit.hpp:46).

Tests: random boxes of all sizes (also far larger than the accepted ones), many at relative distance down to 1e-9 from the critical energy, near L1, near |u|=0.3k, near y=0, D down to 1e-6 (tide: 1e-9) or up to 1-1e-6; comparison at the base point, corners and random points. 0 violations in
* `params` 200 000 boxes; `tide` 8 million comparisons, all branches hit > 260 000 times; `solve_rho` 3.6 million;
* `outer_box`: 25 million comparisons of the four bounds; 2 933 points with p from 1e-9 to 3e-3 in 70 digits;
* `evalbox`: 5.7 million comparisons (180 parameter boxes, 675 orbits); with a very fine orbit enclosure (width of F_W 5e-3) 126 000 points, true values up to 1e-4 of the width from the ends;
* Lemma 5: min of q/(theta y) over 95 418 points near L1 is 1.0007, so the constant 1/2 is right (and sharp);
* final inequality (0.1), end to end with an explicit cut-off psi and finite differences along the flow: 180 000 points, 61 453 in the annulus.

## 4. orbit.hpp - correct

* Picard step (94-109): k1,k2 enclose the right side on Y x (s-interval of the step); J+[0,h.hi]*k inside Y with outward rounding implies existence and I(s) in Y on the step (also J in Y). The accepted Y, k1, k2, q are the ones used afterwards (110-119). `h.hi`>= true step; the advance uses the interval h. Tab (15-24) and nu*s (142) cover the closed step.
* Sign change (165-166): f(am)<0<f(ap) for all parameters and a successful integration for alpha in [am,ap] give, for each admissible parameter, a zero alpha in between by continuity; the last integration contains this orbit. Uniqueness is not needed. 1-eta^2/6<=sin(eta)/eta<=1 (125) covers P=0; the undirected division by 6 is absorbed by `dn`.
* Cells (111-114): hull over all steps of a cell; b'=i nu b+P G. dT (116, 127) is the mean of enclosures over equal steps, which is (7.3).
* Tests, 0 violations: 310 random parameter boxes with 887 orbits (45 million comparisons of b_B, b_B', alpha, and T_B computed from the Hamiltonian); 205 boxes of the actual grid with p<=0.0275 (615 orbits); with 128 000 steps the enclosures are tight (T_B to 1e-5 relative or better) and contain the truth at 9 parameter points.

## 5. Logic - every condition is tested, in the right direction

| condition | where | remark |
|---|---|---|
| (E) existence, period pi, symmetry | orbit.hpp:165-167, inner.cpp:169 `O.ok` | reversibility argument of section 7 |
| (E) \|u_B\|<0.03k | inner.cpp:168-169 | upper bound over all cells; \|u_B'\|<0.1k also tested (section 9) |
| (T) | inner.cpp:169 `O.dT.hi<=CT` | upper bound; the same CT is in F (delta=CT P^2) |
| (O) | model.hpp:107, 124 | both F and G, each direct or neck; y=0 covered since q>0 |
| (I) | inner.cpp:76 | only if \|uh\|^2<dn(t1^2) in the whole box |
| (A) | inner.cpp:78-91 | F_W, Re, cost evaluated for \|uh\|>=t1; min of the lower bounds minus upper bound of the cost; factor 32P for G |

Cut-offs: the double 0.3 is slightly below 0.3, `outer` keeps all |U|^2>=dn(dn(T1^2)x^2), so |u|=0.3k is included. `inner` treats every box that can contain |uh|>=t1 by (A), and since cost>=0 this also gives F_g,G_g>0 for its points with |uh|<=t1. up(T2CUT^2)>=0.36, so |uh|=0.6 is included. 1.05/ln2=1.51483<1.5149.

Truth at random points and corners of the accepted boxes of the dumped slabs (2.8 million outer boxes, which gave 1.03 million admissible outer points; 1.09 million inner points): F, G (and the slack of (A)) always positive and never below the certified bound. Smallest true values met: F_g/(8p^2) 0.266, 4G_g/k 0.750, (A) 0.197 and 0.637.

## 6. Mutation tests - PROVED never appeared for a false statement

"True" = verdict of a numerical search with `truth.py`.

| mutant | slab | statement | program |
|---|---|---|---|
| beta=0 | outer, 3 slabs | false (F/(8p^2) down to -0.06) | FAILED (3 of 3) |
| beta k^2=1 | outer, 3 slabs | true | PROVED |
| beta k^2=2 through the mutated code path | outer 3, inner 2 | original | PROVED, identical counts |
| beta k^2=3 | outer, [0,.025], [.25,.275] | true | PROVED (third slab stopped after 60 s) |
| beta k^2=4 | outer, [0,.025] | false (-0.05) | FAILED |
| t1=0.05, 0.15, 0.17, 0.175 | outer [.975,1], p<=.21 | false (-0.005 at 0.175) | FAILED |
| t1=0.18, 0.2, 0.3 | same | true (+0.011 at 0.18) | PROVED |
| t1=0.02 | inner, 2 ranges | (A) false (-5.0 and -3.5) | FAILED |
| F_W/(8p^2)>0.2212 / >0.2205 (true min 0.22107) | outer [.975,1], p<=.21 | false / true | FAILED / PROVED |
| F_W/(8p^2)>0.3751 / >0.3745 (true min 0.3750) | outer [.25,.275], p<=.21 | false / true | FAILED / PROVED |
| 4G_W/k>0.6881 / >0.6875 (true min 0.6880) | same | false / true | FAILED / PROVED |
| CT=15.5 (true sup of (kT_B/8pi-1)/p^6 is 15.56 there), i.e. omega>2pi/T_B | inner [.99,1], p in [.15,.155] | false | FAILED |
| \|u_B\|<0.0122k (true 0.01229k) | inner [.99,1], p in [.205,.21] | false | FAILED |
| F_g/(8p^2)>0.2828 / >0.24 (true min 0.28265) | inner [.985,.99], p in [.205,.21] | false / true | FAILED / PROVED |
| 4G_g/k>0.795 / >0.77 (true min 0.7948) | same | false / true | FAILED / PROVED |
| (A) with F-cost>0.2215, G-cost>0.7041 (true min 0.2213, 0.7039) | same | false | FAILED |
| cost x5 | same | not evaluated | FAILED |
| wrong sign of the tide | outer [0,.025], [.975,1] | true but tiny (2e-4) / false (-0.09) | FAILED / FAILED |
| wrong sign of the tide | outer [.25,.275] | true (min 0.37) | PROVED |

The thresholds show that the regions containing the minima are really visited. (True statements with a small margin can fail, e.g. CT=15.6 for p in [.15,.155] or 4G_W/k>0.4806 with true minimum 0.4811; this is over-estimation and harmless.)

One apparent exception, resolved: my first version of the two threshold mutants for F_g, G_g printed PROVED for 0.2828 and 0.795. The mistake was in the mutant, not in the program: I had put the threshold only into the branch
`a2.hi<dn(t1^2)` (inner.cpp:76), not into the boxes that straddle |uh|=t1. The points below the threshold lie only in the shell 0.2987<|uh|<=0.3 (`mut/check_shell.py`), which those boxes cover. With the threshold in both branches the mutants fail, as in the table.
In the original program the second branch implies F_g,G_g>0, so nothing is missed there. A few mutant runs were stopped by my time limit and are not counted as either verdict.

---

## Issues

1. **Potential unsoundness that does not occur: a NaN can be lost.** The comment iv.hpp:27 is not right: `dn(+inf)`=`up(-inf)`=NaN. A NaN in the second place is dropped by `hull` (iv.hpp:67), `mag` (68), `sqr` (38-39), `ubound` (orbit.hpp:76), `std::max(0.0,E.hi)` (model.hpp:123) and by the acceptance tests `std::min(Fi.lo,Gi.lo)`, `std::min(Fi.lo,Fo.lo)`, `std::min(s1,s2)` (inner.cpp:76, 89, 90): with Gi.lo=NaN and Fi.lo>0 a box would be accepted. Impossible for boxes with an admissible point (section 1).
   Fix: let `dn` return -INF and `up` return +INF if the result is NaN, or accept with `Fi.lo>0 && Gi.lo>0 && ...`.
2. **Potential unsoundness that does not occur: no range check in `isincos`** (iv.hpp:71-107). For |x|>8 the result is wrong (e.g. sin([10,12]) is returned as [-0.544,-0.537], but -1 is attained). All arguments in the programs are in [0, 2pi+1ulp]. Fix: return [-1,1] or abort outside [-8,8].
3. **Potential unsoundness that does not occur: vacuous PROVED.** With nthreads=0, ND=0 or NP=0 both programs print PROVED and return 0 without checking anything (outer.cpp:76-101, inner.cpp:145-202). The scripts pass 1. The programs also do not print the domain they used; the log contains only the shell strings for D and nothing about p.
   Fix: reject such arguments, count finished jobs and compare with jobs.size(), print D0 D1 p0 p1 with %.17g.
4. **Clarity / record: no complete run of the audited sources exists.** `data/outer_v2.log` and `inner_v2.log` were produced by `code/v2`, whose sources differ. The binaries `outer` and `inner` in solution/code are older than model.hpp. The result table in solution.md section 8 is empty. A fresh build of the audited sources reproduced the v2 lines exactly on 15 of 40 outer and 17 of 100 inner slabs, so no surprise is expected.
   Fix: rebuild, run both scripts completely, store the logs together with the sha256 of the sources, run `summarize.py`.
5. **Clarity:** "phase boxes" and "min slack" of `inner` also count boxes of parameter boxes that were given up and halved (inner.cpp:113; slab [.99,1]: 495 796 printed, 269 994 in the final subdivision).
6. **Clarity:** the run scripts always end with status 0 and only count lines containing PROVED; the gap test is in `summarize.py`. Mention it in section 8 or call it from the scripts.
7. **Clarity:** iv.hpp should refuse unsafe builds: `#if defined(__FAST_MATH__) || FLT_EVAL_METHOD != 0` -> `#error`.
8. **Clarity:** solution.md section 8 "roots by verified bracketing" is true for cube roots; square roots are IEEE roots widened by one ulp. Say also that t1, t2 are the doubles nearest to 0.3, 0.6 (harmless, see point 5).
9. **Clarity:** O.r is printed uninitialised in the FAIL line if `orbit` fails early (orbit.hpp:133-134, inner.cpp:181). Only cosmetic.

## Limits of this audit

I ran test slabs only (instruction), not the full domain. The mathematics outside sections 1.4 and 4-8 was used only as far as needed for the points above.

## Final verdict

**The programs are sound: if a fresh build of the audited sources prints PROVED for all 40 + 100 slabs, then (E), (T), (O), (I), (A) hold for all 0<mu<1 and C>C_L1.** No unsound step; issues 1-3 are cheap to harden; issue 4 (complete run of exactly these sources) must be done before the result is claimed.
