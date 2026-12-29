# Review round 2, reviewer F: B3 of carryover.md (repair A3), with B0-B2 as tools

Object: `/workspace/section11/carryover.md`, third draft (2026-12-29 03:09 UTC), section B3. Work: 03:10 to 03:49 UTC.
Read: the two instruction files; `proof.md`: Appendix A, Sections 0-6, 9, 10-12, 13.1, 14, 17; `carryover.md` completely (B4-B9 only as context); `map.md`; in `checks/` the scripts and outputs that B3 cites.
Opened: [Wa] = arXiv:1111.5888v3 (statement and hypotheses read, proof only skimmed); arXiv:1810.03003, Section 2 (it states u = h o chi as B.R says, with the same attribution); arXiv:2004.09365 (see 2.4 (d)).
Not read: `/workspace/reviews/`, `log.md`, `plan.md`, other files in `scratch/`.
Own scripts and logs: `/tmp/refF_round2/scripts/`; re-runs of the author's scripts: `/tmp/refF_round2/rerun/`.

**Result: FATAL 0, GAP 0, MINOR 1, COSMETIC 4. I could not refute any verdict of B3.**

## 1. Findings

**F1 (MINOR). Lemma B.1, fourth bullet (poles), and the first sentences after its proof ("two maps w differ by a holomorphic change of coordinates. So the charts w define a complex structure on O").**
Run along the boundary of O-hat with O on the left. At one pole of sigma_i one comes from Gamma and goes on along sigma, at the other pole it is the other way round.
On the boundary of {Re w >= 0, Im w >= 0} the order is iR, then R. So an orientation preserving chart onto this quarter plane with sigma -> R, Gamma -> iR exists at only one of the two poles.
Example: O = {Re Z >= 0, |Z| >= r_0}. At Z = i r_0 the lemma's chart preserves the orientation; at Z = -i r_0 the chart (P), zeta = t + i d, reverses it, and so does w = F o zeta.
So either "conformal" allows orientation reversal, and then the quoted sentence is wrong at these poles; or it does not, and then the chart of the fourth bullet does not exist there.
*Effect:* none on any verdict. h is the same for w and conj(w), since h(conj w) = conj h(w) for x in sigma. Lemmas B.2, B.3 and B.5 do not use the orientation, and item 6 of B3 needs only that orientation preserving charts exist.
*Fix:* "w preserves the orientation; at a pole the target is {Re w >= 0, Im w >= 0} or {Re w >= 0, Im w <= 0}, depending on the pole."

**F2 (COSMETIC). B3, "Where the argument of A3 breaks".** "For the solutions of (S1)-(S3) with large R there is none either (Proposition B.6')" omits the hypothesis kappa R^2 <= 1. The table, the paragraph after it and the proposition have it.

**F3 (COSMETIC). Proof of B.6', (b).** "the terms with the Christoffel symbols, kappa and K_R have an additional factor d": for kappa the factor is d^2 (the term is d^2 (kappa R^2/delta) u_d). Harmless, since d < 1.

**F4 (COSMETIC, in a script). `checks/check_wormhole.py`, docstring, item 4:** "A larger amplitude T does not help" is not what the script's own function `ring` gives.
For n = 160 the maximum of |Upsilon_n|/R_0 on r = R is 1.373, 1.226, 1.143, 1.100 for T = 0.5, 1, 2, 4. Only the bound (B3.2) does not improve (its integral is 1.33, 1.07, 1.09, 1.51). The write-up itself quotes a case where T = 2 works and T = 1 does not. Delete the remark.

**F5 (COSMETIC). "Checks" after B.6.** The numbers r = 0.975R (T = 1) and r = 1.004R (T = 2), n = 960, are in none of the output files in `checks/`; the text refers to `reviews/round1_B_scripts/`, which I must not read. So I did not check them. Move the script and its output to `checks/`, or drop the sentence.

## 2. What was checked, point by point
"Correct" means: I re-derived the step and found no error.

### 2.1 "Where the argument of A3 breaks"
- (B3.1): chi(double across sigma) = 2 chi - N_Sigma, chi(X) = 4 chi - 2 N_Sigma; two poles of order 2; 4 sum k_i + 2 sum k'_j = 4 - 4 chi + 2 N_Sigma. Correct, also with exceptional orbits (order in the coordinate w^p) and at the poles of Sigma (no zero there, Lemma B.3(a)).
- Disc: every sigma_i has at least one y_j, so equality holds and there is no interior critical point. This agrees with the injectivity proof in B1b, which I re-derived (several sigma_i; e_l; openness). Points of Gamma on the interface: h' != 0 by Lemma B.3(a), dw != 0 by Lemma B.5. So "true as stated if O-hat is a disc" is correct.
- Not a disc: chi <= 0, so the right-hand side is >= N_Sigma + 2. Correct. r <= sqrt 5 R by (B2.2), and the variant with R_0 < R' < R/sqrt 5: correct.

### 2.2 Lemma B.5 and the six consequences
- Properties (1)-(4) are available, also at Gamma on the interface (in the doubled plane f, N, q are smooth functions of (rho^2, z)). Finite order: Taylor expansion up to the boundary and Hoelder continuity of the inverse. k >= 3: opening k pi > 2 pi. k = 2: openings 2 pi - o(1) outside and at least pi - o(1) inside. Correct. No global chart and no simple connectivity is used. No circularity: Lemma B.3 does not use Lemma B.5.
- Items 1-3: correct. For [A 11.5], Step 1: {rho_bar > Lambda} contains no critical point and no point of sigma or Gamma; w is bi-Lipschitz across the interface; near e_l a Lipschitz function on M has finite Dirichlet integral. So the Sobolev inequality with the reflection rho -> Lambda^2/rho applies.
- Item 4: the jump density -2 e^U (H_in - H_out) follows from the formula for H_bar in the proof of Lemma 2.3. Sign and factor correct.
- Item 5: flux out of the disc 2 pi * 2 pi * 2k rho_bar(x_i) = 8 pi^2 k rho_bar(x_i), contribution to the integral of div X minus this. Constant and sign agree with 2P in (11.4). sigma_bar is continuous because f = 0 on the interface. The density of item 4 stays bounded.
- Item 6: I went through 12.1-12.4, 14.1 and 14.2. They use harmonicity of rho_bar in the charts, the orders of the zeros, conformal invariance, and W^{1,2}_loc of the charts. All this holds at a critical point on the interface. grad u_n is supported in r <= R_3 < R.
- I found no use of A3 in Sections 11-14 that "Used in" or `map.md` misses.

### 2.3 Proposition B.6
- (b): R(g) = 0; two asymptotically flat ends, g = psi^4 |dX|^2 with psi harmonic; Sigma has H < 0 for the normal into M; M connected, oriented, one end, compact spherical boundary; K = E = B = 0. All hypotheses of Theorem 3 and all properties in [A 10.3] hold. x_1 exists by symmetry; by (B3.1) (chi = 0, N_Sigma = 1) it is the only interior critical point, of order 1. Correct.
- (a), Step 1: allowed. [A 1.2] and [A 10.3] fix Z only up to such changes: U_g and alpha_g change by O(r^-2), alpha_g = 0 on the axis is kept, rho_bar_0 does not change, and sigma, the e_l and the rest of Gamma lie in r <= R_0.
- Step 2: f_n is smooth on the closed ball (cos 2n theta is a polynomial in z/r, used only for r >= R_0) and satisfies (2.5) with T = t.
- Step 3: area theorem and |k_n| <= 4R, (B3.2), dominated convergence, Dirichlet integrals as areas, traces, gluing, reflection at |Z| = a, c > 0, F = (R/R_0) Z, claims (i) and (ii): correct. The proof needs no bound of the eccentricity that is uniform in n (there is none).
- Step 4: Theta_n is a homeomorphism that commutes with the reflection; the structures differ from q only in a compact part of a < r < R_0 and converge there; factor c_n; Hurwitz: correct.
- Step 5: continuity up to |Z| = R, zeros confined to |Z| <= sqrt 5 R, argument principle: correct. The zero on |Z| = R is not on Gamma (Lemma B.3(a)).

### 2.4 Proposition B.6'
- Scaling of (3.5): correct (factor delta R, kappa term kappa R^2 u/delta, K_R = R K).
- (a) barrier: trace >= 2 - o(1), the K-term is o(1) eps, comparison at an interior positive maximum: correct.
- (b) [Wa, Theorem 1.1]: hypotheses H1)-H5) on U_delta(0) = {|M|,|p|,|z| < delta}: ellipticity; uniform ellipticity; 0 is a solution; F in C^1 in all variables (also x) with bound K; D_M F uniformly continuous in M. All hold: F is linear in M, and its matrix is positive definite for every p. The derivative in x needs g_R in C^2 and K_R in C^1; the write-up says so and changes the chart for this step, which is legitimate. Conclusion used: |D^2 u| <= delta' if sup|u| <= mu, with mu depending only on (n, lambda, Lambda, K, delta', omega, alpha). So mu depends on the delta of the coupling (kappa R^2/delta <= 1/delta), but not on R, c, kappa, y_0. Solutions that do not depend on t are admitted. The numbers 17/32, 5d, 40/3, 1/20 are correct.
- (c): absorption in L^6 and W^{2,6} in C^{1,1/2}: correct.
- (d): conformal class of q_bar_j; |v_j - Re Y| <= C/|Y|; v <= m for 0.3 < |Y| <= 0.4 by Lemma B.2; m <= 0.4 pi; 16/21; lower bound 5/21; convergence of the gradient up to |Y| = 1 from outside: correct.
  B.R quotes the estimate for this last step from memory. It is Theorem 1.2 of H. Dong, *A simple proof of regularity for C^{1,alpha} interface transmission problems*, arXiv:2004.09365 (statement read): coefficients and right-hand side piecewise C^alpha, piecewise C^{1,alpha} bound up to the interface, with a constant that depends only on ellipticity, alpha, the domains and the Hoelder norms of the coefficients. To localize, multiply v_j - v by a cut-off function whose gradient vanishes near |Y| = 1. This reference could be added to B.R (optional).
- R_5 depends on (data, delta, T) only: the argument by contradiction uses only N = delta for r >= R/4, 0 <= f <= T, c in [1, 11/10], kappa R^2 <= 1 and Lemma 11.1(ii).
- Order of the choices in [A 11.6]: R is chosen after delta and T and can be enlarged through R_1; epsilon_1 is chosen last and has only upper bounds. So R >= R_5 and epsilon_1 <= 2T/R^2 are compatible with it.

### 2.5 Tools (B0-B2)
Lemma B.1 (except F1), Lemma B.2, Lemma B.3, B1a, (B2.1), (B2.2) were re-derived as far as B3 uses them: correct. Not checked: Lemma B.4, the second proof of Lemma 11.3, the flux at infinity. B.R lists what B3 quotes.

### 2.6 Numbers under "Checks"
- As quoted: `check_wormhole_out.txt` 4.0813, 2.8517, 1.6684, 1.2260, 1.0766, 1.0931; `cross_interface_B_out.txt` 0, 0, 0, 1 critical points for T = 0, 0.2, 0.35, 0.5, r/R = 1.0104; `check_large_R_out.txt`, `check_b6_exterior_out.txt` as described.
- I re-ran `check_wormhole.py`, `check_b6_exterior.py`, `check_large_R.py`: output identical up to timings.
- T = 0.35 (genus 1) is close to the crossing, so I refined the grid. The zero stays inside: r/R = 0.9957, 0.9979, 0.9985, 0.9988, 0.9985 for 6, 8, 10, 12, 15 nodes per period, and 0.9971, 0.9969 for radial refinement 2, 3 with 8 nodes. So "no critical point in r >= R for T = 0.35" is robust.
- T = 0.5: 1.0085 becomes 1.0074 under radial refinement 2 (8 nodes). So "outside" is robust, the third decimal of 1.010 is not.

## 3. Own numerical test of Proposition B.6
My program computes rho_bar itself (not Upsilon_n) for the data in (b) (mu_0 = 3, c = 1/2, Sigma shrunk to a point), R = 4.1 R_0, f = T f_n with the p, s of `check_wormhole.py`: finite elements in the ring, exact Dirichlet-to-Neumann maps on both sides.
For f = 0 the Laurent coefficients agree with the exact ones to 2e-6. "averaged" = coefficients averaged over one oscillation (limit of fast oscillation).

| n | T | coefficients | zero of dZbar/dZ, r/R | critical points in r > R |
|---|---|---|---|---|
| 40 | 1 | true f_n, 3 grids / averaged | 0.652-0.653 / 0.654 | 0 |
| 160 | 1 | true f_n, 3 grids / averaged | 0.8919-0.8925 / 0.8926 | 0 |
| 640 | 0.5 | true f_n, 1 grid / averaged | 0.9715 / 0.9720 | 0 |
| 640 | 0.745, 0.750 | averaged, 2 grids | 0.9999, 1.0003 | 0, 1 |
| 640 | 0.8 | true f_n, 1 grid | 1.0038 | 1 |
| 640 | 1 | true f_n, 1 grid / averaged | 1.0158 / 1.0159 | 1 |
| 2560, 10240, 10^6 | 1 | averaged | 1.0646, 1.0815, 1.0902 | 1 |

(For r/R < 1 the number is the zero of the analytic continuation of the exterior series.) So for n = 640 the critical point crosses r = R between T = 0.745 and T = 0.750, away from the axis, as Step 5 says. For n -> infinity the values tend to |Z(x_1)|/R_0 = 1.0931, as Steps 3 and 4 predict.
The author's maxima of |Upsilon_n| predict r/R = 1.0931/1.6684 = 0.655, 1.0931/1.2260 = 0.892, 1.0931/1.0766 = 1.015 for n = 40, 160, 640, T = 1. So the two programs agree.

## 4. Not checked
- The other standard results that A.R and B.R quote from memory (smooth transmission problems, W^{2,p} estimate, area theorem, measurable Riemann mapping theorem, Hoelder continuity of the inverse map) were not compared with a source. The proof of [Wa, Theorem 1.1] was not verified.
- B4-B9; Lemma B.4 and the second proof of Lemma 11.3; B2 beyond (B2.1), (B2.2); the map for repairs other than A3.
- `cross_interface.py` was run by me only for T = 0.35 (6-15 nodes) and T = 0.5 (8 nodes); part A and `check_disc_case.py` were not re-run. The two numbers in F5.
- Proposition B.6' was not tested on a numerical solution of (S1)-(S3).

## 5. Verdicts
- A3 "true as stated if the compactified orbit surface is a disc": NOT REFUTED.
- A3 "fails as stated in general, also for data that satisfy all hypotheses of Theorem 3" (Proposition B.6 (a), (b)): NOT REFUTED.
- A3 "holds for the solutions of (S1)-(S3) if R is large and kappa R^2 <= 1" (Proposition B.6'), and compatibility with [A 11.6]: NOT REFUTED.
- A3 "carries over with changes, for local isothermal coordinates w" (Lemma B.5, items 1-6): NOT REFUTED (F1 corrects the wording of a tool).
- (B3.1) and its consequences: NOT REFUTED.
- Numbers under "Checks": agree with the output files; the two numbers in F5 not checked.
- Entries for A3 in `map.md`: no omission found.

END OF REPORT
