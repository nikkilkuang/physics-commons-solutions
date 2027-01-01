# Review 12: the verification without Arb (folder `main_without_arb`)

Referee with a fresh context, 2027-01-01, 19:44 to 19:58 UTC, no network. Own scripts: `scratch/review12/`.
Files read (first 16 digits of sha256): `junction_without_arb.py` 71e2bc6b736aae0a, `run_all.sh` 8a93b93e0cc84c19, `ind_midrad.py` a9666df73c74a545, `check_numbers.py` 243bb5b61c40c5c3, `solution.md` 54a9c42d8eea9da5, `centers.json` bec5d328c66f5374.

**Two versions of `run_all.sh`.** I reviewed the version 8a93b93e0cc84c19 (19:43 UTC). While I was working (19:52 UTC) the file was replaced by the version dcfddde2d0994b65, which contains repairs of findings 1, 2 and 3. I read and tested the new version in a copy; the findings below say what is still open. I changed nothing in the folder. Of the damaged copies that `README.txt` mentions I tested only the moved last node with the new script.

## Verdicts

**Question 1.** Yes: `junction_without_arb.py` is a valid proof of `a_* > 3` and `0 < X(-1)+a_* < 0.0495` for the orbit of Proposition 4.6; I found no gap in it, and two separate calculations of mine confirm it.

**Question 2.** Yes for the current version of `run_all.sh`. The first version had two small omissions, which did not affect the truth of anything: it did not check that the last node is exactly pi/2, and it did not check `0.33 e^3 > 4` (Section 6, Step 2; elementary); both are now in the script. Everything else is covered or elementary. No part loads python-flint when it is started through `run_all.sh`.

## Findings

Nothing FATAL, no GAP in the mathematics. All items are MINOR or WORDING.

1. **MINOR, repaired at 19:52, `ind_midrad.py` line 207-210, `run_all.sh` line 15: a failed cell does not stop the run.** The program prints "failed: ..." but ends with exit status 0, so `set -e` does not notice it. Tested with a damaged node: "4 of 6 verified", exit status 0. Whoever runs `run_all.sh` must read the line "348 of 348". For the stored output the line is right, and in `curve_cells.json` all 348 entries have okC, okD, okS true. *New version:* lines 15 to 23 delete the old JSON file and then assert that it has the records 0..347 with all three tests true. Right.
2. **MINOR, repaired at 19:52, `ind_midrad.py` line 188-191: the last frequency is not checked.** On the last cell the program tests only that the exact solution (4.6) lies in the ball about the last centre. This gives x(pi/2) = x* only if the last node is pi/2. Tested: with the last node moved to 1.5707963 the program still reports "3 of 3 verified". In the stored file the last node is the string `pi/2`, which `load` turns into pi/2 (150 bits; the error is far below the radii used), so the proof is not affected. *New version:* line 20 asserts 349 nodes, the first one 0.885, increasing order and the last one `pi/2`. Tested with the moved end node: the script now stops with exit status 1. The left end is also checked (part 2, line 19: `oa == mpf(0.885)`).
3. **MINOR, repaired at 19:52, part 3: `0.33 e^3 > 4` was missing** (Section 6, Step 2: `P' >= 0.33 e^3 > 6.6 > 4`). Only `> 4` is needed: e > 2.7 gives 0.33 e^3 > 6.49. The printed 6.6 is also right (0.33 e^3 = 6.628...). The program `check_tail.py` has this line, `check_numbers.py` has not. The trivial comparisons 0.0495 < 0.06 and 0.054 < 0.06 were missing too. *New version:* lines 28 to 31 check all three. Right.
4. **WORDING (open), python-flint and sympy.** sympy 1.14 loads python-flint by itself if it is installed and `SYMPY_GROUND_TYPES` is not set (tested). So `check_numbers.py` called *directly* does load it, for the symbolic formulas at its end only; the numbers come from mpmath. Inside `run_all.sh` the variable is set and the import is blocked, so the claim "never loaded" is right there. For part 1 the script (both versions) tests only the *import* of `ind_midrad`, not the run, so the sentence of `README.txt` (19:54 UTC) "run_all.sh blocks python-flint" is a little too strong for part 1, which is not blocked but only tested at the import. The fact is right: I ran all 348 cells with the import blocked in every worker process: 348 of 348 pass.
5. **MINOR (documentation, now stated in `README.txt` of 19:54): part 1 does not evaluate the estimates of Section 4.4.** It uses other ones (pieces in t, a maximum over pairs of coordinates, `M r^2/32`, another remainder for (4.8), `s' < 0` instead of Re Q < 0). They are only sketched in the docstring. I derived them again and they are right, see below. A text that says "verified without Arb" should say that the estimates are in that file and not in Section 4.4.
6. **MINOR (robustness, open): Python's `max(x, nan)` returns x.** In `ind_midrad.py` lines 145 and 166 a NaN in one piece of the t-interval would be lost silently. I ran all 348 cells and the short cell with versions of `max`, `min`, `umax`, `usum` that stop at NaN or infinity: none occurs, and the radii are the stored ones.
7. **WORDING (now stated in `README.txt` of 19:54), `junction_without_arb.py` line 48-50: the printed intervals are rounded to nearest, not outwards.** The true enclosure of tau is [0.29425148886526..., 0.29425148894722...], printed as [0.294251488865, 0.294251488947]; the same happens for s, theta_0 and the lower end of X(-1)+a_*. The assertions in line 51 use the unrounded end points, so the last line is proved.
8. **WORDING (open):** the checks are `assert` statements; `python3 -O` would remove them. `run_all.sh` does not use it.

## Question 1, what I checked and how

* **The short cell.** `verify` bounds `||A H(xbar(t);omega(t))||` and `||I-A D_xH||` for *all* t in [0,1]: pieces with the midpoints (2i+1)/(2q) and half width 1/(2q), so t = 0 is included (first piece [0, 1/48] for the residual, [0, 1/16] for D_xH). At t = 0 the centre is exactly the centre of node 0 and the frequency is exactly omega_0 (omega_0+2^-30 is exact with 150 bits). The right centre may be any point; its choice only keeps Y0 small (I also tried 2^-20, 2^-40 and a constant centre; all pass, radii 4.7e-10 to 1.8e-4). `okC` is Z < 1, Y0+Zr < r and S+r/8 <= 1 with rounding margins. This is (4.7) in the complex ball, so there is exactly one zero in the ball of radius r at t = 0. It is symmetric, because the mirror map preserves the equation, the norm and the centre; so the non-symmetrised A does no harm.
* **The terms of Z.** With x = xbar+xh: D_xH(x)-D_xH(xbar) = D^2H(xbar)[xh,.] + (1/2)D^3H[xh,xh,.]. Pairs (tau,j): M/16. Pairs (s,j): 2 sum |z_l| |A e_{j+l}|/(8|j|), l not odd if j is odd. Pairs (i,j): 2c|A e_{i+j}|/|ij|, and M/(J+1) if |i| > J. Cubic part: 2|s^||u|_1|e_j|_1 gives r^2/64, |u|_1^2/8 gives r^2/32. All as in lines 171-181.
* **The same zero.** Line 21 verifies the first cell of the mesh with the arguments of part 1 (default qH, qD), so its ball at t = 0 is the one that defines the curve of Proposition 4.5. Same centre, same norm, r = 6.557e-10 < 1.606e-5 (asserted in line 25): the small ball lies in the large one, which contains only one zero. So it is x(omega_0).
* **Error terms.** 16|tau^|+8|s^|+sum|k||u_k| <= r gives r/16, r/8 and sum|u_k| <= r/2. For the *true* s in (0,1) (asserted), y differs from the sum with the centre's z by at most max(sqrt s, s) r/2 <= r/2, and the influence of s is contained because the whole interval of s is inserted in sqrt(s) and s. Right.
* **Upward zero.** y(left) < 0 < y(right) is asserted with the upper and the lower end point of the enclosures, on an interval of length 2.6e-9. By Lemma 4.1 y belongs to a SOPS, by Lemma 2.3(a) it has one upward zero per period, so this is theta_0. The midpoints (`v.mid`) are used only to find the candidate. Then y(theta-omega_0) is evaluated on the whole interval, and X(-1)+a_* = a_*+log(1+y(theta_0-omega_0)) is the formula of the text. X(-1) in the time of Section 5 is x(-a_*).
* **Conversions.** All floats enter `iv.mpf` with directed rounding at 136 bits, so doubles are exact; `mpf` arguments keep all their bits (read in the source of mpmath). `left`, `rightpt` are rounded once and then used as exact points. No bound is replaced by a midpoint.
* **Own calculation 1** (`mesh_and_numbers.py`; formula (4.1), stored centre, error propagation by hand for the radius 6.557e-10): a_* = 3.0076313404211 +- 4.2e-10, X(-1)+a_* = 0.0494064924 +- 1.4e-7. Own Newton iteration at omega_0 with 70 modes: a_* = 3.007631340421102865, theta_0 = 5.549305394771732, X(-1)+a_* = 0.0494064924091244. The distance of this zero from the centre in the norm (4.3) is 1.154e-10, inside the ball.
* **Own calculation 2** (`ball_exact.py`; a second proof of the ball): criterion (4.7) at the single frequency omega_0 (d = 0) with the bounds (iii), (iv) of Section 4.4, in integer fixed-point arithmetic with 240 bits, without Arb, without `ind_midrad.py` and without an interval library: Y0 = 1.1544e-10, Z0 = 0.33210, M = 86.954, Z = 0.33210, exactly one zero in the ball of radius 2.1604e-10. This agrees with the text (E < 2.3e-10).

## Question 2, where numbers enter the proof of Theorem 1

| place in `solution.md` | input | covered by |
|---|---|---|
| Sections 2, 3 | none (only k < 1/T < k+1/2, L > 2) | elementary |
| (4.6) Hopf point | H(x*;pi/2) = 0 | elementary |
| 4.2 mesh | begins at double(0.885) | part 2, line 19 |
| 4.2 mesh | no hole, increasing, N >= n | part 1: cell i always joins node i and node i+1, `assert d_mp > 0`, `assert N >= n`, all i = 0..347 |
| 4.2 mesh | 349 nodes, 348 cells, last node pi/2 | first version: **not checked (finding 2)**, true in the file; current version: line 20 of `run_all.sh` |
| (4.7), all cells, S+E/8 <= 1 | Y0, Z, radius | part 1, okC |
| (v) signs of tau and s | | part 1, okS |
| (4.8), (4.10), (4.11) | rho; omega tau' > tau at both ends | part 1, okD (smallest relative margin 0.297) |
| (vii) x(pi/2) = x* | distance 4.9e-14 < r = 5.5e-4 | part 1, okS of cell 347 |
| (vii) s > 0 for omega < pi/2 | s(pi/2) = 0 and s' <= -4.78 on the last cell, instead of Re Q < 0 | part 1, okS of cell 347 |
| Prop. 4.6 | a_* > 3, X(-1)+a_* < 0.0495 | part 2 |
| Section 5, junction | x(-a) <= -a+kappa, x(0) = 0 < x'(0), phases > a | part 2 (0.0495 < 0.06), Lemma 4.1 |
| 5, constants | eps, c, c_1, lambda, eta_2 | part 3 |
| 5.1, table no. 1 to 8 | values at a = 3, derivatives for no. 2 and 3 | part 3; the monotonicity in no. 4 to 8 is elementary |
| (5.2), 6.3a; F(3a) <= e^{-3.3a}; P-4a > 2.3a > z | follow from no. 5, 6 | part 3 and elementary |
| (5.3) | c_1 eps < 0.054 < kappa | part 3; 0.054 < 0.06 trivial |
| (5.14), (5.15) | J_0, J_1, J_2, 0.3868, 3.34, 2.15, 2.0559, 6.92, 4.43, 0.45, 0.2501, 0.079, 0.48 | part 3, all |
| (5.16) | gamma, 0.8493, 10^-4, 21, 0.476, 0.038, 0.33 | part 3, all; 0.8493-0.0001 > 0.849 and 0.0498+0.079 = 0.1288 trivial |
| closed formulas (J_i, first integral, its derivative in eps) | | part 3 (sympy) |
| 5.3, 5.4, 5.5 | only kappa, delta_1, M >= 6.3a | no new number |
| 6, Step 1 | L = 2 pi/omega > 4 | elementary |
| 6, Step 2 | 0.0495 < kappa; 0.33 e^3 > 4 | first version: **missing (finding 3)**, elementary; current version: lines 28-31 of `run_all.sh` |
| 7 | L > 2, P increasing | no new number |
| 8 | P > 2 pi, 4k+1 | follow from Section 6 |

The ranges of alpha', Re Q, Z, E, M printed in Section 4.4 are information, not inputs.

*Checked besides:* (a) a second run of `run_all.sh` in a copy gives the same output and a byte-identical `curve_cells.json`. (b) The mesh: 349 nodes, 348 cells, first node double(0.885), strictly increasing, `pi/2` only at the end, z_1 = 1 everywhere, N >= n. (c) I read `ind_midrad.py` line by line: residual and its derivatives, columns of D and D', the columns N < |j| <= J, the tails for |j| > J, the remainder in (4.8) (r^2/2 from d_omega H, r^2/32 times (zeta_0+zeta_1/2+r/2+V_0), |v_s| r^2/4), the sign tests; all are right, and the rounding constants in the class MR are large enough for the conventional matrix product. (d) All numbers of Section 5 once more with exact rational numbers and my own Taylor enclosure of exp (`sec5_own.py`), with 0.33 e^3 > 6.6: all right. (e) The current version of `run_all.sh` in a copy: exit status 0, same cells, "ALL THREE PARTS VERIFIED". (f) Sampling test of the numbers stored by part 1 (`sample_cells.py`, own formulas and own inverse in floating point; 20 cells, 9 values of t, 8 points on the boundary of each ball): the sampled values are at most 0.997 Y0, 0.99997 Z0, 0.989 Z and 0.881 (1-Z) rho, so no bound is violated. (g) python-flint: none of the three programs names it except in the blocking code and the assertions; mpmath (version 1.3.0) runs on Python integers.

## Not checked

* The proofs of Sections 2, 3, 5, 6, 7, 8 as mathematics (I read them only to collect the numbers), and the programs that use Arb.
* (4.7), (4.8), (4.11) on the 348 cells with a *proof* of my own: I re-ran and read the referee's program and sampled 20 cells; my own proof covers only the ball at omega_0.
* Whether `ind_midrad.py` and `check_numbers.py` are unchanged since the first review (`README.txt` says so): I reviewed them as they are now.
* numpy, OpenBLAS, mpmath and sympy themselves. Parts 1 and 2 both rest on IEEE double arithmetic in numpy/OpenBLAS; my `ball_exact.py` avoids this for the ball at omega_0.
