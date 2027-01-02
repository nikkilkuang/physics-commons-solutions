> **Header note (added for the submission).** This is the report of an auditor of the fourth proof of the run: a
> subagent of the run, of the same model as the author (Claude Opus 5.6), with a fresh context and a brief written by
> the run; it is not an independent review. The report is unchanged below the line, except that the container path of
> the run folder is removed (`../EDITS.md`). Line numbers and versions in it refer to the files as they were when it was
> written; what it asked for was done by the run afterwards, as `../log.md` records. Its working folder
> (`reviews/scratch_*/`) is not included; its session record is in `../trace/subagents/` (see `README.md` in this
> folder). Folders and files of the run that it names (for instance `archive/`, `sources/`, `next_rev/`, the top-level
> `independent/`, `reviews/scratch_*/` and `solution/novelty.md`) are not included (`../EDITS.md`, section 6).

---

# Audit of `numpy_audit/code/numpy_only/theorem4_numpy.py` (Theorem 4 with Python and numpy only)

Auditor: an independent agent with a fresh context, 1 January 2027, work from 22:18 UTC (`date -u`), final version 23:05 UTC. Scripts and outputs: `archive/numpy_audit/work/` (outputs in `work/run/`). The audited files were not changed.

Question: does a run that ends with "PROVED for all D in [0, 1] and p in [0, 1/4]" prove (E), (T), (O), (I), (A) of `solution.md` for every parameter and every point?

## Verdict

**Yes.** Given the mathematics of `solution.md` and IEEE double arithmetic in numpy, a run that ends with PROVED proves Theorem 4. (a) No error that invalidates the proof. (b) No place where the program accepts something without a justification. (c) Eleven remarks on comments, robustness and the test, none of which affects the result.

I read all 810 lines and compared every formula with the text; I tried to break the program where the task pointed and in the places the author's test cannot see (next-to-last section). One qualification on (b): the proof rests on reading for the lines that *decide* (sign of f, inclusion in `orbit`, (T), the bounds of (E), A > 0, last-level rules): the author's test does not notice when these conditions are removed (finding c8), so "the test passes" is no evidence for them. I checked each of these lines by hand.

## What I read

`theorem4_numpy.py` and `test_theorem4_numpy.py` completely; `solution.md` §§0–9, 12, 13 and §10 partly; `code/num/scan1.py`, `rtbp.py`. I did not read other reports. `../arb/theorem4.py`, to which docstrings refer, is not in the directory I was given, so statements about it are not checked.

A complete run with 3 processes (`work/run/full_run.log`): PROVED after 4 min 41 s; (O) 3,083,982 boxes; (E), (T), (I), (A) 488 boxes accepted + 108 without admissible energy; largest values 23.989 (needed < 24), 0.02643 (< 0.03), 0.08106 (< 0.1).

## Every function: checked how, result

| lines | function | checked how | result |
|---|---|---|---|
| 36–79 | class `I` | read; exact fractions: 28,224 pairs of special values (0, −0, denormals, neighbours of powers of 2, 2^±1000, the largest double) for each of +, −, ·, 19,152 for /; 60,000 points in 20,000 wide intervals per operation; operands with nan and ±inf | correct; a/b gives nan unless b.lo > 0; all exact divisors in the program are positive (I listed every division) |
| 82–87 | `out` | proof: the new end is at least one spacing away, the rounding error at most half a spacing; +inf as lower end becomes nan, −inf stays; the tests above | correct, also for 0, tiny, huge, inf, nan |
| 90–105 | `exact`, `meet`, `hull`, `size` | read; fractions; nan operands | correct; `meet` ignores a nan end, which leaves the other valid bound |
| 108–150 | class `V` | product, quotient and chain rules by hand; central differences against the enclosures (below) | correct; a V is never combined with an I that depends on a variable |
| 153–170 | `val`, `sq`, `root` | read, fractions | correct |
| 173–180 | `cube_root` | read: r³ is compared with a by interval arithmetic, nan if it fails | correct, does not depend on the quality of `np.cbrt` |
| 183–194 | `cut`, `at_least` | read; for each of the 7 uses (lines 318, 320, 329, 405, 700): is the bound valid at every point where the result is used? | correct (see "Mean value form") |
| 203–245 | `series`, `cos_sin`, `cos_pi`, `cosine`, `sine` | remainder bracket in [0, 1] for 0 ≤ z ≤ 2; ranges of all calls (z < 0.62, \|y\| ≤ 3.15, \|x\| ≤ 2); mpmath: 4,144 z, all k/4096 in [−2, 2], 55,612 intervals | correct |
| 249–291 | tables, `GMAX` | all 32,767 parts, 6 points each, all 14 functions and their derivatives against closed forms (80-bit, derivatives by sympy); all midpoints; index ranges | no violation; level 0 (D ∈ [0, 1]) is nan for 5 functions, which is conservative |
| 294–306 | `at`, `on`, `level_of` | read; all h | correct |
| 310–332 | `tide_a`, `tide` | against (5.9), (1.2), (1.6) by hand | correct; `inside` is True only where r ≤ 1−D holds at all points used |
| 339–362 | `neck_table`, `neck_bound` | read; 160,000 random entries of all levels against the minimum of g_φ over 60 points; minima over halves and index shifts compared for all coarse entries | no violation (median entry 0.94 of the sampled minimum) |
| 366–369 | `Outer`, `SPLIT` | 16·SPLIT²·κ = 0.8789 at most | correct |
| 372–396 | `outer_box` | sympy: identical with (5.1)–(5.3) | correct |
| 399–406 | `direct` | read; `region=True` is used only for the values, never for the mean value form | correct |
| 409–422 | `neck` | sympy: identical with (6.1)/y, (6.2)/y for q = ϑy; (6.1), (6.2) themselves and Lemma 5 numerically at 239,645 points of L | correct |
| 425–432 | `mean_value` | by hand; lower bounds against values at all kinds of points of the boxes, also outside L | correct |
| 435–488 | `examine` | line by line (next section) and the box tests below | correct |
| 491–519 | `outer` | read; the whole run repeated with a record: 48,000 random points of the region (many at ends of parts, at φ = 0, π, near L_1, near R_L) in 1,543,015 finished boxes | every point lies in a finished box that is not marked "empty" |
| 523–533 | `level` | (5.4) by hand, start [0, 16] from Lemma 1(c), nan unless Im û < 1; enclosures of ρ against Newton solutions | correct |
| 536–548 | `tide_rest` | sympy: Legendre recursion for n ≤ 8, tails r^7/(1−r), r^7(9−8r)/(1−r)² | correct |
| 551–566 | `field` | sympy: identical with (7.1) − g_0; b′ against my own integration at 13,320 points (tolerance 1e-9) | correct |
| 572–579 | `integral` | by hand | correct |
| 582–616 | `Equation` | sympy: b_0 solves b_0′ = iνb_0 + Pg_0; closing condition (7.2) by hand | correct |
| 619–649 | `orbit` | argument by hand (below); b, b′ at 81,252 points each and (7.3) for 244 boxes around 40 parameter points; f(α) and I′(s) of 324 own integrations with α in the three rows | no violation |
| 653–660 | `grid`, `GRIDS` | both cover [0, 3/4] without gaps, all ends exact | correct |
| 664–711 | `ray` | sympy: L, com, gcom identical with the text; derivatives (5.8), (5.5)–(5.7) with sharp enclosures at 6,480 points to 1e-6…1e-8; rows of real size: 144,384 tests per quantity, among them all four quotients, the cost and the acceptance rules | no violation |
| 714–738 | `rays` | read; complete run with a record of all proved rows: for 488 accepted boxes × 32 parts of s the intervals of χ tile the circle exactly (integers) | correct |
| 741–776 | `inner` | read; the 596 finished boxes of the complete run cover each cell of the finest level exactly once | correct |
| 780–810 | `job`, `main` | read; exit paths | every failure gives an exception or "NOT PROVED" (remark c5) |

## The critical points, one by one

1. **Arithmetic.** Raw numpy operations occur only where they are exact (dyadic numbers), where the result is verified afterwards (`cbrt`, the sets in `orbit`), or where nothing depends on it (reference points, choice of the side). Non-dyadic literals: 0.8 (line 348; the double is above 4/5, so the comparison is safe), 0.05, 0.7, 0.004, 0.05 (lines 463, 633, 636; only choices). A complete run of a copy with a 4096 times larger widening (EPS = 2⁻⁴⁰, TINY = 2⁻⁹⁰⁰) and other batch sizes (1000, 777, 7) also ends with PROVED, with exactly the same numbers of boxes (`work/run/wide.log`); so nothing depends on the last bits, on the processor's treatment of tiny numbers or on the batches.
2. **nan.** `minimum`, `maximum`, `min`, `max` propagate nan; `fmax`, `fmin` drop it only in favour of another valid bound. Every acceptance and every exclusion is a comparison that is False for nan. The one negated comparison of interval ends, `~(u2.hi < 1)` (line 526), is on the safe side. No acceptance by nan is possible.
3. **Mean value form.** For p ≥ 15/64, R = z²R_L ≤ R_L in the whole box, so (1.6) holds everywhere. For p ≤ 15/64, R may exceed R_L, and there the program uses (1.2), which needs only r < 1 (the SPLIT check). The bound valid only for |u| ≥ t_1k (`tmax`, `Umin`) enters only the plain values, which are used only for points of the region. If a derivative enclosure is finite, its denominators (Δ, 1+(1−rC)√Δ, |U|², xp) are bounded away from 0 in the box, so the function is smooth there. At D = 0, r = 1, φ = π the derivatives become nan and the plain value is used.
4. **Exclusion, Y, accounting.** The five `empty` rules are strict and correct. Y is cut to [Y_lo, Y_hi] ∋ Y(point) for all points of L in the box; the children inherit this interval and share the point `middle`. `finished` proves that the tree is complete (not that the children are geometrically right; that I checked by reading and by the coverage test).
5. **Neck.** `l` is rounded down from a lower bound of R/R_L; the entry is the minimum over z ∈ [l/32, 1] and over the whole part (coarse) or its ancestor (fine). A > 0 is tested with the enclosure on the whole box. ϑ is constant on the box, so the mean value form applies to the right side of (12.1) with fixed ϑ; where A > 0, q/y > ϑ makes it a lower bound, and y = 0 is covered by q > 0.
6. **orbit.** Let S be the functions I with I(0) = 0 and I′ ∈ E. S is convex, the Picard map sends S into S (the check), and on S the right side is smooth in b with bounded derivative, since a finite enclosure implies Im û < 1. So the iteration converges to the solution, which lies in S. Row 3 gives this for all α ∈ [α_−, α_+], so f is continuous there; rows 1 and 2 give f(α_−) < 0 < f(α_+). After the loop, `good`, `g`, `result` belong to the same call of `image`; rows that are not good are never used, so the later change of E1, E2 is harmless.
7. **ray, rays.** (12.4) is used correctly (the hull contains M(t) for all t in the cell); in the first cell the quotient is the derivative, t = 0 included, and the annulus formulas are nan there but not needed because |û| < t_1. Outside `inner` cells both F_g, G_g > 0 and all four inequalities with the cost are required. A row counts as proved only after all cells up to one with |û| > t_2. All 32 parts of s and the whole circle are required for each box. The symmetry covers φ ∈ [−π, 0] and [0, π].
8. **inner, main.** `weight` counts finished boxes with their area; because the boxes form a binary tree, equality with 2^28 means that the square is covered.

## Own numerical checks (all with my own code)

Reference values: F, G from the Hamiltonian (1.1) with 50 to 90 digits (numerical differentiation), and F_W, G_W, F_g, G_g, Re(Xu/ku) from (3.2)–(3.5) in 80-bit arithmetic for the mass tests; the two agree to 2·10⁻¹⁶ (F_W, G_W, 400 points) and 1·10⁻¹⁷ (all five and ρ, 240 points with |û| ≤ 0.65). u_B by my own shooting in s with (3.2).

| script | what | result |
|---|---|---|
| `check_arith.py` | 641,000 comparisons with exact fractions / 60 digits | 0 violations |
| `check_tables.py` | all table entries, `NECK` | 0 violations |
| `check_outer.py` (3 seeds) | 25 slabs of the real run and 12,000 artificial boxes per seed, 40–48 points per box, 1,047,774 points of the region: bounds for F, G, neck F, neck G, Y; mean value forms and values at all points (also outside L); all partial derivatives | 0 violations |
| `check_extreme.py` | 1,503 points with p down to 10⁻⁸/k_L, D within 10⁻¹² of 0 and 1, distance 10⁻¹² from the critical energy, φ = 0, π, |u| ≈ 0.3k; 90 digits; 6,012 boxes | 0 violations |
| `check_cover.py`, `check_tiling.py` | complete runs with records (see table above) | nothing lost, exact tilings |
| `check_orbit.py`, `check_sign.py`, `check_ray.py` | see table above | 0 violations |
| `check_accepted.py` | every accepted (D, p) box of the real run: 2 admissible parameters in it (often at corners), own orbit, 48 rows with both grids | 896 orbits (for 80 of 976 draws no admissible parameter was found in the box: boxes at the critical energy); b, b′ at 208,768 points each, (7.3), (E), (T), and 2,021,932 tests for each of F_g, G_g, F_W, G_W, Re, ρ, cost and the rules (I), (A): 0 violations |
| `check_control.py` (negative control) | `rays` with a threshold in place of 0, 10 small boxes: threshold = sampled minimum over the box + 0.002 / minimum − 0.08 (F), − 0.12 (G) | always refused / always proved |
| `mutants.py` | 15 removed or weakened conditions, author's test with 300 points | 2 noticed, 13 not (c8) |

## Findings

**(a) Errors that make the proof invalid:** none found.

**(b) Places where something is accepted without complete justification:** none found.

**(c) Harmless inaccuracies, wrong comments, robustness:**

- c1, line 249: "no side is halved more than J times" is not true for Y; its divisions are limited only by the length 400 of `finished` (an IndexError, never PROVED).
- c2, line 367: SPLIT is used in `outer` and in the check after it, not in `outer_box`. Lines 742–743: the docstring of `inner` does not mention the fourth result (`weight`) and the result None.
- c3, lines 525 and 624: "exists and is unique", "for all parameters of the box f has a zero" hold for the parameters with Γ > Γ_L only. This is all that is needed, but the comments should say it.
- c4, lines 633–636: α_± are only 0.004 (plus a multiple of the width) from the guess, but the sets E are wider by 0.05. So for small D and p ≥ 0.22 the sign check fails for *small* boxes and even for points (e.g. D = 0.02, p = 0.2272: levels (4,7) and (4,5) succeed, (5,8), (6,8), (8,9), (14,14) fail). Halving therefore does not always help; the effect can only be "NOT PROVED".
- c5, lines 789–794: for (O) the program does not check that its 32 × 64 parts fill the (D, p) rectangle, as it does in line 798 for the other items. The list is complete (I checked it), but a later change would not be noticed.
- c6, line 73 (used also by line 141): division by a negative exact number would silently interchange the ends (multiplication, line 64, treats negative numbers correctly). It does not occur: every exact divisor in the program is positive.
- c7, line 13: "Numbers such as 0.5, 1.5 or 64 in the formulas are exact" is true for the formulas; 0.8 in line 348 is not exact (it is rounded to the safe side).
- c8, test: with 300 points (the number its own mode `mutate` uses) it does not notice if the sign of f, the inclusion in `orbit`, (T), |u_B| < 0.03k, |u_B′| < 0.1k, Im û < 1, the verification of the cube root, the last-level rules of `outer` and `rays`, or the test A > 0 on the whole box is removed, if `inside=True` is used everywhere, if `l` is rounded up, or if a nan is accepted in line 477. It should contain checks of these decisions. `main` is not tested at all.
- c9, test, lines 375–376: the tolerance 1e-7+1e-2·P for (7.1) is large (1.6e-4 at P = 1/64); with my reference orbit the enclosures hold with 1e-9.
- c10: `Pool.map` waits for ever if a worker is killed by the system (no output, never PROVED).
- c11, lines 83–84: the bound 2^-1022 for the case "very small results are replaced by 0" does not cover processors that also replace denormal *operands* by 0 (then a product with a large second factor can be wrong by more). `out` produces no denormal ends in practice, and the run with TINY = 2⁻⁹⁰⁰ gave the same result; nothing changes.

## What the author's test cannot detect, and how I looked for it

Conditions and accounting (read line by line; `check_sign.py`, `check_tiling.py`, `check_cover.py`, `check_accepted.py`); bounds that hold only on L (the test compares the program with itself for derivatives; I compared with separately typed formulas also outside L, but violations there would be rare, so for this point I rely on the proof in item 3); roundings of 1 ulp (exact fractions; run with larger widening); batches (run with other batch sizes).

## Not checked

The mathematics of §§2–4, 9 and 11 beyond what is used here; the compiled code of numpy and the processor (only that their results lie in the enclosures); other versions of numpy; the comparison with `arb/theorem4.py`. There was no step that I could not follow.
