> **Header note (added for the submission).** This is the report of the run's referee "computer": a subagent of the run,
> of the same model as the author (Claude Opus 5.6), with a fresh context and a brief written by the run; it is not an
> independent review. The report is unchanged below the line, except that the container path of the run folder is
> removed (`../EDITS.md`). It read a copy of `solution/` frozen at 21:15 UTC. The programs and outputs that it names are in
> `review1_computer_code/`, copied there by the run from the referee's working folder `scratch/review_v1/B/work/` (not
> included), to which their paths still refer. See `README.md` in this folder.

---

# Review 1, computer-assisted part (Section 4 and its programs; Section 6, Step 1)

## (a) Data of this review

* Time (`date -u`): started Thu Dec 31 21:16 UTC 2026, finished 21:45 UTC the same day.
* Read: `solution/solution.md` (all of it once; Sections 1.1, 2 up to Lemma 2.3, 4 and 6 line by line), `code/certify_curve.py`, `code/fourier.py`,
  `code/propose_centers.py`, `code/check_tail.py`, `data/*`, the first 50 lines of `notes/novelty_check.md`. Nothing else under the run folder.
* sha256 `solution.md`: `b1cc27b94ed0130aefd9e26a616107de8cee4a3fd46fcb7c24bc03324437d6b4`
* sha256 `code/certify_curve.py`: `612c4cd94824004303d601ffd98a1b2751d05d4779b6f9f2c19c976b6958ada8`
* My scripts and their outputs: `scratch/review_v1/B/work/`

## (b) Verdict

**Are Propositions 4.5 and 4.6 proved by the text together with the program? YES.** No repair is needed.
I found no FATAL, no GAP and no MINOR item in my scope. Section 6, Step 1, uses exactly what the two propositions state.

This is not only a reading of the authors' program. I re-verified (4.7), (4.8), the sign test and the statement at the Hopf point on **all 348 cells** with my own
program (own arithmetic without Arb, partly different bounds), and Proposition 4.6 with a separate proof at 260 bits.

## (c) Entry for every statement

**Equations (4.1), (4.2), scaling, normalisation.** Correct. Derived with sympy from the delay equation, not from the text (`symb_check.py`): `tau y' = -y(theta-omega)(1+y)`
with `tau = omega/alpha`; the k-th coefficient divided by `sqrt(s)` (odd k) or `s` (even k) is (4.2), with `c = 1` for two odd indices and `c = s` otherwise, for all `0 < |k| <= 8`
(truncation at 4). Phase and amplitude are fixed by `z_{+-1} = 1`, `Y_1 = sqrt(s) > 0`. The equation for `k = 0` is dropped; Lemma 4.1 recovers it. At `s = 0` (4.2) is a polynomial system
without singularity.

**Lemma 4.1.** Correct. The argument for `c = 0` (all zeros of `v` crossed in the same direction; then division by `v` and integration) is complete. It uses only `H = 0`, `tau > 0`, `s > 0`,
`0 < omega < pi`, so it applies to the exact zero in the ball, not only to the centre. `Y_1 != 0` gives the least period `2 pi/omega > 2`, and Lemma 2.3(b),(c) then gives `k = 0` and phases `> 1`. I re-derived
Lemmas 2.2 and 2.3 because this step needs them; they are correct.

**(4.4), (4.5), Lemma 4.2.** Correct. (4.4) and (4.5) checked with sympy for all entries, truncation 4. `H` is a composition of bounded multilinear maps and of `(z,omega) -> V_omega z`, which is C^1 from the
weighted space to `l^1` because the weight `|k|` pays for one derivative in omega.

**(4.6), Hopf point.** Correct (sympy). Tangent there: `tau' = 3`, `s' = -5`, so `alpha'(pi/2) = 1 - 3 pi/2 = -3.7124`; the program's enclosure on the last cell is `[-3.961, -3.443]`.

**Operator A, norms.** Correct. The norm on the weighted `l^1` space is the supremum over the columns. `A` commutes exactly with the mirror map (checked in the program), so it maps the real space onto the real space.

**Lemma 4.3.** Correct: bijectivity of `A` from `||I-B|| < 1` and the block structure, contraction on the closed ball, continuity in omega, C^1 by the implicit function theorem at every point including `omega = pi/2`.
*Neighbouring cells:* the norm does not depend on the cell and the balls at the common node have the same centre, so they are nested and contain the same zero.

**Lemma 4.4.** Correct.

**(4.9).** Correct, including `|c_jl(s)| <= 1` from the check `S + E/8 <= 1` (largest value 0.866).

**(i) Y0.** True upper bound (interpolation kernel of mass `t(1-t)/2 <= 1/8`; all modes `|k| <= 2n`, those above N with the tail of A). Sampled/claimed `<= 0.980`.

**(ii) Columns tau, s, 2 <= |j| <= J.** True upper bound. The columns `N < |j| <= J`, whose entries fall partly into `|k| <= N` and partly into `|k| > N`, are treated correctly by `times_A`. Sampled/claimed for `Z_0` `<= 0.994`.

**(iii) Columns |j| > J.** True upper bound for all infinitely many columns: only rows `|k| >= N+1` occur, the factor `|k|` cancels, the diagonal defect is
`(tau_m - taubar(t))/tau_m - e^{-ij omega}/(ij tau_m)`. Brute force with 40 further columns: sampled/claimed `<= 0.664`.

**(iv) Nonlinear term.** True upper bound; I re-derived all three kinds of columns, including the cubic part `hat s u_l`. Test with random points and with the extreme points of the ball
(tau, s and every pair `u_{+-k}`, also `k > N`, two phases each): sampled/claimed `<= 0.616`; for the final `Z` in (4.7) `<= 0.964`.

**(4.7), choice of E.** `E = (5/4) Y0/(1-Z0)` is only a proposal; `Z < 1` and `Y0 + Z E < E` are checked afterwards. Smallest value of `1 - Y0/E - Z`: 0.099 (cell 346).

**(v) Signs.** Correct; affine in t, both ends checked, `tau > 0` also on the last cell.

**(vi), (4.8), (4.10), (4.11).** Correct. `[d_omega H + D_xH vbar](xbar(t)) = h'(t)/d` is the chain rule. `R` contains all terms (I expanded the difference to third order). Sampled/claimed: `R` `<= 0.476`, (4.8) `<= 0.516`.
The sign test is affine in t and is made at both ends, so `omega tau' > tau` on the closed cell; hence `alpha' < 0` on all of `[omega_0, pi/2]`. Smallest relative margin of (4.11): 29 % (cell 86).

**(vii) Last cell.** Correct. (4.6) lies in the ball, so `x(pi/2) = x*` exactly. `s = cos(omega)/(-Re Q)` is right, and the program's `Q` is the one that belongs to its own `H_1` (checked).
Second argument of my own: `s(pi/2) = 0` and `s'(omega) <= -4.78` on the last cell, so `s > 0` for `omega < pi/2`.

**Proposition 4.5.** Proved.

**Proposition 4.6.** Proved. The zero at `omega_0` is the same in the small ball (radius 2.16e-10) and in the ball of cell 0 (same centre). `y(lo) < 0 < y(hi)` on an interval shorter than a period encloses the unique upward zero.

**Program against text (`certify_curve.py`).** It computes exactly the quantities of the text. In 14 cells I recomputed its internal numbers from the formulas with explicit derivatives and 200 bits (`internals.py`):
`Ah(0), Ah(1), Ah'(1/2)`, all column defects, `zeta_0, zeta_1, V_0, V_1, S, M, Z_0, Y_0, E, Z, R, rho` agree with relative differences below 1e-6 (mostly below 1e-8).
* *Input:* hexadecimal doubles become exact balls; `z_1 = 1` is checked; the negative modes are exact conjugates; `pi/2` is a ball.
* *Conversions to float:* the proposal for `A_N` (then an exact dyadic matrix), the proposal for the upward zero (then checked with balls), and printed or stored results. No decision depends on them.
* *Comparisons:* all go through `need(ok is True)`. python-flint comparisons are true only if they hold for all points; NaN and infinite balls propagate through `largest`, `up`, `total` and make `need` fail (tested).
* *Series:* all power series keep the orders 0, 1, 2; in 5 cells the balls for `h''` and `D'` contain my values entry by entry (14320 entries).
* *Maxima* are over all columns of `A_N` and all columns `tau, s, 2..J`; the columns `-j` follow by symmetry.
* *Mesh:* a cell always lies between two consecutive nodes, so no gap is possible; increasing order and both end points are checked.
* *Data:* no number in `centers.json` is trusted.
* *Numbers in the text:* `Z < 0.341`, `E < 1.86e-3`, `M < 87`, `n <= 54`, `N <= 114`, `-4.30 < alpha' < -0.86`, `Re Q in -0.20 +- 0.01`, `E < 2.3e-10`, `a_*`, `0.04941` all come from the program.

**`fourier.py`, `propose_centers.py`.** Proposals only. `propose_centers.py` reproduces `centers.json` byte for byte.

**`check_tail.py`.** Every line agrees with the table in 5.1 and with (5.3), (5.15), (5.16) as printed, with roundings in the right direction. (Whether these are the inequalities that the proof needs is for the other referee.)

**Section 6, Step 1.** Correct, and it uses exactly Propositions 4.5 and 4.6. Domain: `omega_0 <= omega < pi/2` for the SOPS, `omega = pi/2` only for the limits. `alpha' < 0` on the closed interval gives the C^1 inverse on `(pi/2, a_*]`.
`L > 4` and `L' > 0` give `P' > 4`. The topology of X controls `sum |k||z_k|`, so `y` is C^1 in omega with values in C^1 (needs `s > 0`), and `y` in C^2 from the equation gives the derivative of the shifted profile. The normalisation
`X(0) = 0 < X'(0)` and `X(-1) < -a_* + 0.0495` are what Step 2 needs (`kappa = 0.06`, `a_* > 3`).

**Runs of the authors' programs.** `certify_curve.py` with 6 processes: 40 s, output and certificate byte-identical to the stored files. `check_tail.py`: output identical.

## (d) Problems

FATAL: none. GAP: none. MINOR: none. WORDING: none that affects the meaning.

**Damage tests** (`mutants.py`, `mutants2.py`, `misc_checks.py`; 42 damaged programs, each run on 5 to 8 cells and the junction; 25 damaged data files, run on the affected cells). Noticed: wrong signs or phases in `H`, wrong `D_xH`, wrong parity,
wrong tail or mirrored columns of `A`, radius too small, shifted frequencies or cell ends, perturbed `z_2`, `tau`, `s`, `omega`, exchanged or removed nodes, `z_1 = 1 + 2^-52`, `N < n`, a mesh that ends at `double(pi/2)`, NaN, wrong shift, wrong zero or wrong scaling in the junction.

Not noticed, and why it does not matter for the submitted version:
* *Terms deleted from the bounds* (`|Ah''|/8`, the drift in (ii), the tail (iii), `M` replaced by `1/tau_m`, the factor 2 of the second derivative, `D(1/2)` taken at the wrong node). No run can reveal this. The submitted formulas are complete (section (c)), and my program uses bounds derived separately (only the tail estimate (iii) has the same form).
* *Weight 1 instead of `|k|` in `w`.* The constants in (iii), (iv), (vi) are written for the weights 16, 8, `|k|`, and nothing in the program ties them to `w`. The submitted weights are the right ones.
* *`e^{+ij omega}` in `Q`* in (vii). The submitted sign is right (compared with `H_1`).
* *Errors in `D_xH` with the self-test switched off* pass all 8 tested cells and the junction. So the remark "Tests of the program" in 4.4 is accurate, and with the self-test they are all noticed.
* *Small changes that leave the conditions true* (`z_2 + 1e-4`, `z_2 + 1e-6`, `N[0] = 56`, `rho` doubled, `E` doubled in (v)). Passing is correct; for the three data files my program confirms it.

## (e) Independent recomputation

**1. `ind_midrad.py`: (4.7), (4.8), (4.11), signs, Hopf point.** Own midpoint-radius arithmetic on doubles with a-priori rounding bounds, exponentials from mpmath, no Arb. Same mesh, centres and norm; own inverse, not symmetrised (uniqueness in the complex
ball plus symmetry). t is subdivided; derivatives are explicit; the bilinear part of the nonlinearity is bounded by a maximum over pairs of coordinates, the linear part of (vi) by the norm of `A D'(t)`; `s > 0` on the last cell from `s' < 0`.

Result: **348 of 348 cells verified.** Max Z 0.3344 (cell 10), max radius 1.48e-3 (346), max M 86.91, max rho 2.36 (346), smallest relative margin of (4.11) 0.297 (cell 1). Sample (margin = relative margin of (4.11)):

| cell | why | Z authors / mine | radius authors / mine | rho authors / mine | margin authors / mine |
|---|---|---|---|---|---|
| 0 | end cell at omega_0 | 0.3343 / 0.3329 | 2.43e-5 / 1.61e-5 | 0.435 / 0.770 | 0.464 / 0.401 |
| 6 | random | 0.3383 / 0.3329 | 8.81e-5 / 4.94e-5 | 1.170 / 1.335 | 0.328 / 0.297 |
| 10 | largest Z | 0.3401 / 0.3344 | 9.19e-5 / 5.13e-5 | 1.198 / 1.347 | 0.325 / 0.297 |
| 32 | random | 0.3328 / 0.3263 | 1.14e-4 / 6.17e-5 | 1.306 / 1.372 | 0.315 / 0.303 |
| 65 | random | 0.3244 / 0.3162 | 1.58e-4 / 8.24e-5 | 1.484 / 1.396 | 0.302 / 0.318 |
| 69 | random | 0.3301 / 0.3150 | 1.67e-4 / 8.53e-5 | 1.528 / 1.397 | 0.296 / 0.320 |
| 86 | smallest margin | 0.3259 / 0.3108 | 1.98e-4 / 9.95e-5 | 1.613 / 1.400 | 0.294 / 0.333 |
| 100 | random | 0.3185 / 0.3082 | 2.28e-4 / 1.13e-4 | 1.669 / 1.397 | 0.296 / 0.345 |
| 136 | random | 0.3157 / 0.2935 | 3.28e-4 / 1.57e-4 | 1.795 / 1.342 | 0.315 / 0.394 |
| 140 | random | 0.3078 / 0.2953 | 3.38e-4 / 1.64e-4 | 1.774 / 1.339 | 0.324 / 0.400 |
| 141 | random | 0.3066 / 0.2941 | 3.40e-4 / 1.65e-4 | 1.773 / 1.335 | 0.326 / 0.402 |
| 159 | random | 0.2977 / 0.2845 | 4.01e-4 / 1.94e-4 | 1.790 / 1.280 | 0.352 / 0.439 |
| 232 | random | 0.2570 / 0.2431 | 7.54e-4 / 3.88e-4 | 1.713 / 0.939 | 0.604 / 0.723 |
| 300 | random | 0.2238 / 0.2166 | 5.45e-4 / 3.91e-4 | 1.039 / 0.643 | 1.532 / 1.582 |
| 343 | random | 0.2742 / 0.2431 | 1.57e-3 / 1.25e-3 | 4.348 / 1.941 | 2.966 / 3.209 |
| 346 | largest rho and E | 0.3209 / 0.2827 | 1.85e-3 / 1.48e-3 | 5.693 / 2.359 | 3.050 / 3.380 |
| 347 | Hopf point | 0.2269 / 0.2134 | 6.77e-4 / 5.45e-4 | 2.330 / 1.302 | 3.449 / 3.550 |

These 17 cells also pass with the cutoffs N+6 and N+20 (`other_cutoff.py`). My arithmetic passed an inclusion test against exact rational numbers, and my program can fail: it rejects 14 of the 20 damaged data files of `mutants.py` (`selftests.py`); in the others the conditions still hold with my bounds.

**2. `ind_junction.py`: Proposition 4.6.** Own proof at `omega_0` with 150 modes, 260 bits, radius 9.3e-33; the ball lies inside the authors' balls, so it is the same zero.
`a_* = 3.007631340421102865020020 +- 3e-25`, `X(-1) + a_* = 0.049406492409124 +- 6e-16 < 0.0495`, `theta_0 = 5.549305394771732`.

**3. `dde_solver.py`: direct time integration of the delay equation** (method of steps, Chebyshev collocation, Newton for periodicity; no Fourier series, no formula of the text).
* At `omega_0` it differs from the numbers in 2 by less than 1e-15.
* `compare_enclosures.py`: five frequencies in every cell, 1740 points. All values of `alpha` and `alpha'` lie inside the stored enclosures; the smallest distance to an end point is 18 % of the width for `alpha` and 47 % for `alpha'`. The true range of `alpha'` is about `[-3.712, -1.732]`.
* The solutions are slowly oscillating with both phases `> 1` (10 frequencies between 0.885 and 1.5707).

**4. `full_norm.py`: own Fourier-Newton solution** at the same 1740 points: `||x(omega) - xbar(t)|| <= 0.62 E` and `||dx/domega - vbar|| <= 0.37 rho` in the full norm. It agrees with the time integration to 5e-15 (`alpha`) and 5e-13 (`alpha'`).

**5. `sample_bounds.py`:** the brute-force quotients quoted in (c); 16 cells with random points, 6 cells with the extreme points described in (c)(iv).

## (f) Not checked

* Sections 3, 5, 7, 8 and Lemma 2.4 (other referee); the comparison with the literature and with #148 and #11278 in Sections 0 and 9; the searches in `notes/`.
* The source code of Arb and python-flint. The result does not rest on them alone: item 1 of (e) does not use them.
* My program 1 uses the authors' mesh, centres and norm (these are data, not claims). It assumes IEEE double arithmetic, the conventional matrix product in OpenBLAS, and correct exponentials from mpmath.
* The running time on 16 cores.
