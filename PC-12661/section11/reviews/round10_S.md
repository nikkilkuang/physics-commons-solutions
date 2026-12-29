# Review round 10, reviewer S: A1 (first half), A1 (second half), A2, A3 on a general orbit surface

Files opened before Part 1 was saved: my two instruction files and /workspace/prior/package/proof.md. Nothing else.
"l. n" is line n of proof.md. Started 11:39:51 UTC (`date -u`).

## PART 1 (blind)

Notation: O = M/S^1, hat O = O + {infinity}; G_c = {r > R, rho > 0}; q_bar-harmonic = weak solution of div(a grad u) = 0,
a = conformal class of q_bar, measurable, uniformly elliptic on B_R, standard for r > R.

### A1, first half (0 <= rho_bar <= pi R < 4R on B_R)
(a) What it proves, what it uses. For every measurable q_bar, uniformly elliptic on B_R and = q outside, max_{B_R} rho_bar <= pi R.
 Step 1 (max on r = R) and the final contradiction in Step 3 use (F1), (F2): the doubled picture C\{0}, the global map Upsilon
 (measurable Riemann mapping theorem in the plane), the inversion iota. So: O simply connected, ONE Sigma, no other axis component, no
 cone points. Step 2 and the formula in Step 3 use only the end r > R: rho_bar harmonic in (rho,z), zero on the axis, rho_bar - rho -> 0.
(b) Needed at: Lemma 11.1(ii) (l. 1257, proof l. 1267, "is the proof of the first part of Lemma 2.2(ii)"); from there l. 1290 (Section 4/Theorem 4.1:
 Y <= Y_max on D_a, for fixed points and, through A5, for inputs of the map T), l. 1289 (err_R, via l. 754), l. 1291 (Lemma 6.2(ii), boundary term <= CTM R; Corollary/(6.4)),
 l. 1301 (rho_bar <= 8R for r <= 4R), l. 1379-1384 ((11.13) and the crude bound max_sigma rho_bar <= CR). Sections 12-14: only indirectly
 (Lambda, P <= C come from Prop. 11.5).
(c) Verdict: STATEMENT TRUE, ARGUMENT CARRIES OVER WITH CHANGES. Changed argument:
 Step 1'. B_R is compact and connected and every component of it meets {r = R} (O is connected). rho_bar is continuous on B_R. Let m' = max_{r=R} rho_bar > 0.
 phi = (rho_bar - m')^+ on B_R, phi = 0 for r > R, is in the energy space (it vanishes on Gamma since m' > 0) and is an admissible test function (no condition on
 sigma, natural boundary condition). So int_{B_R} |grad phi|^2 = 0, phi is constant on B_R and vanishes on r = R, so phi = 0. Hence max_{B_R} rho_bar = m' is attained at p = (R,theta_*), 0 < theta_* < pi.
 This needs no regularity, no strong maximum principle at the Neumann boundary, and nothing about poles, circles of the axis, cone points (a point has capacity 0).
 Step 2 verbatim. Step 3: if d_r Phi(R,theta_*) < 0, then rho_bar < m' at points of G_c near p, and rho_bar <= m' on B_R. p is an interior point of O, not on sigma, not exceptional (all in r <= R_0 < R).
 Near p take a conformal coordinate w of q_bar (local measurable Riemann mapping theorem). rho_bar is harmonic in w with an interior maximum at p, so it is constant near p; contradiction to rho_bar < m' outside.
 So m' <= pi R sin^2 theta_*. The second bound of 11.1(ii): rho_bar - rho <= pi R on r = R, 0 on the axis, -> 0 at infinity: verbatim maximum principle.
 The remark at the end of A1 (l. 292) says the strong maximum principle is needed "also at the Neumann boundary": with the test function above it is not needed there.

### A1, second half (|z_bar| <= 8R on B_R, |a_0| <= 4R)
(a) Uses: z_bar is a single-valued function on O (H^1(O) = 0), z_bar = 0 on Sigma (ONE sigma, one additive constant), (F2), zero conormal derivative on Gamma,
 +-z_bar > 0 on Gamma_+-, and the end.
(b) Needed in Part I: Lemma 6.1 (l. 915-917, integration over |z_bar| <= 8R); |Z_bar| as a cut-off variable in (6.9) (l. 1003). Section 11 replaces both: Lemma 11.3 (l. 1296-1302) uses the
 measure m(Gamma') <= CR of gradient lines, (11.13) uses rho_bar only. z_bar appears otherwise only on {rho_bar > Lambda} (Lemma 11.1(iv)) and locally. I find NO place in Sections 11-14 that uses the bound of z_bar.
(c) Verdict: THE STATEMENT FAILS IN GENERAL (it has no meaning: there is no function z_bar on O), AND IT IS NOT NEEDED.
 Reason: d z_bar = *d rho_bar vanishes on sigma, and on Gamma it is d_n rho_bar dl > 0 (Hopf) with the boundary orientation. So for every boundary circle of hat O that does not contain infinity the period is
 the integral of d_n rho_bar over the axis parts of that circle, which is > 0. In particular a circle of the axis always gives a non-zero period. For genus >= 1 and one boundary circle: if z_bar were single-valued, Z_bar would map
 int O to the right half-plane, the boundary goes once and monotonically along the imaginary axis, plus slits run forth and back, so by the argument principle Z_bar would be injective off the slits, and O would have genus 0. So:
   z_bar is single-valued on O  <=>  hat O is a disc (any number of sigma_i on its one boundary circle, any exceptional orbits).
 If hat O is a disc the bound holds WITH CHANGES: z_bar = c_i on sigma_i with different constants; normalise c_1 = 0. The maximum over B_R is not attained on sigma_i, because the conormal derivative of z_bar on sigma_i is +- the tangential derivative of rho_bar, which has both signs
 (rho_bar = 0 at both poles, > 0 between); by Hopf not on Gamma (Neumann) and not in the interior; so it is attained on r = R and Steps 2, 3 are verbatim: m_+ - a_0 <= 4R, a_0 - m_- <= 4R, and m_- < 0 < m_+ from the two sides near sigma_1. So |z_bar| < 8R with this normalisation, osc <= 8R in any case.
 Substitute in general: m(Gamma') <= CR in Lemma 11.3. I checked its proof: Gamma cap B_{R'} (all arcs and circles) has total measure = flux through r = R'. Correct.

### A2 (the flux at infinity is 16 pi m)
(a) Uses only the end: the chart y with (1.1), the chart x of (rho,z,phi) with the fall-off of 1.2, and Z_bar = Z + i a_0 + sum gamma_n Z^{-n} holomorphic for r > R, commuting with the reflection. In A2 this expansion is taken from (F3) and Lemma 2.2(i), i.e. from the global map Upsilon.
 Steps 1-4 use R in L^1 and the regions between large surfaces; the compact core is irrelevant.
(b) Needed at: Lemma 11.2 (l. 1281 "including the fluxes at infinity"), l. 1289 (11.5), then (11.6), Prop. 11.5(b), (14.1): this is where m enters.
(c) Verdict: STEPS 1-4 VERBATIM; ONE INPUT CHANGES (so: with a small change). Changed input: {r > R} in O is a half annulus, simply connected, so z_bar exists there as a function, unique up to a constant, although not on O. By Lemma 11.1(i) u = rho_bar - rho is harmonic for r > R, 0 on the axis, O(1/r).
 Its odd extension is harmonic on |Z| > R and tends to 0, so u = Re sum_{n>=1} gamma_n Z^{-n} (no log term, no constant, no positive powers), with Re of each term odd: gamma_n real for n odd, imaginary for n even. Hence Z_bar = Z + i a_0 + sum gamma_n Z^{-n}, a_0 real and free (take 0). k-th derivatives of the rest O(r^{-1-k}).
 Then rho_bar = rho h, h even, smooth, h - 1 = O(r^{-2}), and (A2.1) and the rest are verbatim. A (connection form) and phi exist in the end because the bundle over the half annulus is trivial; fall-off by 9.2(a)/10.3.
 X of Lemma 11.2 is built from the globally defined U and alpha = U - log|d rho_bar|, which in the end agree with (2.6). Not affected: handles, several Sigma_i, circles, cone points (all in r <= R_0). Other ends are cut off in 10.4.

### A3 (d Z_bar != 0 on the interface r = R)
(a) Uses the global INJECTIVITY of Z_bar on O (from the global homeomorphism), Hoelder continuity of the inverse (finite order), smoothness from both sides (transmission regularity), reflection at Gamma cap {r = R}.
(b) Needed at: l. 1281 (term at r = R), l. 1283 (critical point on r = R), l. 1269 (Hopf at Gamma cap {r = R}), l. 1271 (Z_bar is a local coordinate on {rho_bar > Lambda}, also at r = R), l. 1277 (alpha = U - log|d rho_bar| continuous across r = R), Section 12.2 (only in conformal coordinates: not affected).
(c) Verdict: AS A STATEMENT ON Z_bar IT FAILS IN GENERAL (a zero x_i of d Z_bar may lie on r = R; injectivity is false on a general O). THE ARGUMENT CARRIES OVER VERBATIM IF Z_bar IS REPLACED BY A LOCAL CONFORMAL COORDINATE w OF q_bar, and gives:
   dw != 0 at r = R from both sides; so for p on r = R: d Z_bar(p) = 0 (from outside <=> from inside, same order k) <=> p is one of the x_i.
 Proof: w is a homeomorphism near p, hence injective; w is smooth from both sides (transmission problem); outside w is holomorphic in Z, inside in an isothermal coordinate w_in; the A3 sentence applies to w. Z_bar = F(w) with F holomorphic near w(p), order of the zero of F' = k. At Gamma cap {r = R}: reflect w across Gamma; there d rho_bar != 0 by Hopf, so there is never a critical point on Gamma cap {r = R}.
 sigma and exceptional orbits are in r <= R_0 < R, so a critical point on r = R is an ordinary interior point.
 What must then be shown in the mass formula, and is (l. 1283): alpha = -k log|w| + alpha', alpha' Lipschitz (one-sided smooth, continuous); cut out |w| < eps on both sides; flux out of the circle 8 pi^2 k rho_bar(x_i) + O(eps |log eps|); the jump term on {r = R} \ {|w| < eps} converges since Y, H_in, H_out are bounded.
 That it can really happen (sketch, not a complete proof): for f = 0 and R > 4R_0 there is no critical point with r >= R (gamma_n are small). Zeros of Z_bar'(Z) in r > R depend continuously on the conformal structure in B_R, cannot come from infinity and cannot reach the axis. If f oscillates fast in theta in R_0 < r < R, the layer becomes conformally thin,
 and in the limit r = R is glued to r = R_0; if a critical point is close to r = R_0 for that surface, it is pushed across r = R. So for some f of the family it is on r = R. I did not work out the estimates; that it cannot be excluded is certain, because nothing in the hypotheses excludes it.

Blind verdicts: A1 first half WITH CHANGES; A1 second half FAILS as a statement (not needed); A2 VERBATIM except for one input (small change); A3 FAILS as a statement for Z_bar, argument carries over for the local coordinate w.

Tue Dec 29 11:43:19 UTC 2026
(Part 1 finished and saved at the time in the line above. Not changed after this.)

## PART 2 (opponent)

(Preliminary, saved early; the final text follows below.) Read: /workspace/section11/carryover.md, sections Outcome, B0, B1a, B1b, B2, B3 (all), B8, B9, B.R.
State after the first reading: no difference of verdict in any of the four items.

### 2.1 Comparison with Part 1

- A1, first half. Same verdict (with changes). The arguments for Step 1 differ: the write-up uses the local form rho_bar = Re h(w) and "no local extremum" (Lemmas B.1, B.2); I use the test function (rho_bar - m')^+ on B_R. I checked both against (B0.3); both are correct. Steps 2, 3 are identical.
- A1, second half. Same verdict (fails as stated unless hat O is a disc; not needed by Section 11). Same criterion (disc) and essentially the same proof by the argument principle. The write-up adds Lemma B.4 (|z_hat| < 4.2R along gradient lines), which I did not have.
- A2. Same verdict (one input changes: Laurent expansion in the end). The write-up is more careful in one point that I had not mentioned: Z_bar^e is a chart only for r > 2.7R, because critical points may lie in R < r <= sqrt5 R. Correct, and harmless since L -> infinity.
- A3. Same verdict (fails for Z_bar, holds for the local isothermal coordinate w). I only had a sketch that a critical point can lie on r = R; Proposition B.6 is a complete proof of this. The disc case (A3 holds as stated) follows from the injectivity that I had also derived in Part 1.
So there is no difference of verdict to decide.

### 2.2 Attempts to refute (what I recomputed)

B0. Charts (Gamma), (P): components of a rotation invariant tensor, Q(0) = beta~(0)^2: ok. Lemma B.1: normalisation of F for one and for two reflections (lambda > 0 on the real axis), F^p at e_l, the averaged test function, the constants of h_F at sigma, Gamma, pole, e_l: ok. Lemma B.2: ok, also on sigma (evenness) and at e_l.
 Lemma B.3(a): half disc k pi > pi, quarter disc: k odd, 3 pi/2 > pi: ok, so no critical point at a pole or at Gamma cap {r = R}. (b): completeness, ends of lines, no line can enter sigma from the interior: ok. (c): the set N is closed in O_{>0} (finitely many lines, each closed), so the rectangle argument is legitimate at every x of O°: ok; injectivity: ok. Circles of Gamma and components of Gamma between two poles are covered, since only "x in Gamma" is used.
B1a. ok (see 2.1). It holds for all inputs (f not constant on sigma), because sigma enters only through (B0.3).
B1b. Disc criterion: 𝖶 connected, degree 1 near infinity, planar domain, all complementary components meet i R + infinity: ok. Disc case: sign change of Im h at the maximum point of rho_bar on sigma_i: ok. Lemma B.4: kernel, sign and L^1 norm recomputed ((2/pi) log((1+t)/(1-t)), t = 1/2; numerically equal to 12 digits; conjugation formula tested for n = 1, 2, 3); 2 + 2 log 3 = 4.1972 < 4.2: ok. Second proof of Lemma 11.3 and m(Gamma') <= 8.4R: ok.
B2. (B2.2) by Schwarz-Pick: |G'| <= 4R(1-|g|^2)/((1-|W|^2)|1+g^2|) <= 4R/(1-|W|^2): ok. sqrt(1+2 pi) = 2.6987 < 2.7: ok. (B2.3): energy identity over B_{R'} (cross terms of n = 1 cancel) and the two Cauchy-Schwarz sums recomputed: ok; 2 + sqrt(log(4/3)) = 2.5364, 1.4 + sqrt(log(1.96/0.96)) = 2.2449: ok. alpha_0 = O(r^-2) for (F5): ok.
B3. (B3.1) recomputed from chi(X) = 4 chi(hat O) - 2 N_Sigma: ok; it gives 1 for one slit and 2 k = 2 for my annulus test. Lemma B.5: the two properties that A3 takes from the global map (homeomorphism, Hoelder inverse) hold for w: ok, also at Gamma cap {r = R} after reflection.
 Item 5 (critical point exactly on r = R): I verified it by an independent route that does not cut out half discs. In the conformal coordinate w write q_bar = e^{2 s}|dw|^2, b = rho_bar e^{-U}. Then
   Y R_bar dV = -4 pi rho_bar (Laplace(s-U) + |grad U|^2) + 8 pi grad rho_bar . grad U (pointwise on each side),   2 oint Y (H_in - H_out) dA = 4 pi oint rho_bar [d_n(s-U)]_{in-out},
 because the kinks at r = R are only in s and U, while rho_bar and h' are smooth in w. So the volume term plus the interface term is the distributional Laplacian of the Lipschitz function s - U, and (2.8) with (11.4) becomes Green's identity for rho_bar and log|h'|: int rho_bar Laplace log|h'| = 2 pi sum k_i rho_bar(x_i).
 The position of x_i relative to the curve r = R does not enter. This gives the coefficient 8 pi^2 k rho_bar(x_i) also for x_i on r = R, with the sign of the text. Not refuted.
 Prop. B.6(b): conformal Laplacian of the summands, reflection mu -> -mu, critical point on mu = mu_0, sign of theta_+, count 2+1 = N_Sigma + 2: ok.
 Prop. B.6(a): Step 1 (free choice of Z on Omega; new alpha_g = 0 on the axis because |grad b| = 1): ok. Step 2 ((2.5), smoothness across the axis: cos 2n theta is an even polynomial in z/r): ok. Step 3: |d_s k|^2 = (A^-1)_ss Jac, area <= pi R^2, |k_n| <= 4R, dominated convergence ((A^-1)_ss <= C uniformly, average over phi of order (log n)/n for fixed r), matching of traces, Liouville argument for log|F/Z|, c > 0: ok. Step 4 (Theta_n, normalisation at infinity: the constant of k_n is imaginary by the symmetry; Hurwitz): ok. Step 5 (argument principle in R <= |Z| <= 3R; no zero on the axis): ok.
 Prop. B.6' (optional): scaling of (3.5), barrier (psi = eps on |y| = 1/2; trace >= 2 - o(1)), the constants 40/3 <= 20, 16/21, the comparison argument, R' = 0.4: ok. The cited small perturbation theorem was not checked by me against a source.

### 2.3 My own numerical and symbolic tests (scripts in /tmp/refS_round10: t1.py, t2np.py, t3.py, fe.py, cross.py)

1. t3.py (sympy). For g_bar = e^{2s}|dw|^2 + b^2 dphi^2, b = rho_bar e^{-U}, rho_bar harmonic (sample cubic, generic s, U): the formula for Y R_bar dV and the one for Y H dA used in 2.2 (item 5) hold; both differences are exactly 0.
2. t2np.py. Half plane minus a disc, rho_bar = 0 on the circle (hat O an annulus, a circle of the axis, no Sigma), rho_bar in closed form. (B3.1) predicts one critical point of order 1: found. Green's identity int_Gamma |Z'| log|Z'| dl = 2 pi k rho_bar(x_1), i.e. the coefficient 8 pi^2 k of (11.4): relative error 3e-7, 1.4e-6 and 1.2e-4 for discs of radius 0.01, 0.1 and 0.5 (absolute error between 8e-7 and 1.3e-5 in all five cases, from the truncated integral along the axis; for the discs of radius 0.9 and 1.9 rho_bar(x_1) is itself below 1e-7, so these two say nothing about the coefficient). The period of z_bar around the circle is non-zero (1.19 to 12.1), so z_bar is multivalued, as in B1b.
   With R = c + a: max rho_bar/R on r = R is 0.24-0.63 (bound pi, resp. 2.25); the two quotients in (B2.3) are at most 0.81 and 0.82 (bound 1); |z_bar^e|/R on r = 2R is at most 2.393 (bounds 4.2 and 2.54).
3. fe.py, cross.py: direct test of Proposition B.6 on another surface than those of the write-up, with my own finite elements: half plane minus {r < 1}, four arcs of r = 1 glued in the pattern a b a^-1 b^-1, the rest of r = 1 is sigma. (Genus 1, one Sigma.) q flat, N = 1, R_0 = 1.02, R = 4.1 R_0, f = T f_n as in Step 2. For f = 0 there are two critical points in O outside r = 1, at |Z|/R_0 = 1.093 and 1.085.
   Zeros of dZ_bar/dZ nearest to r = R (r/R):  n = 160, T = 1: 0.955, 0.947 (two grids agree to 4e-4);  n = 320, T = 1: 0.998, 0.990;  n = 480, T = 0.5: 0.995, 0.988;  n = 480, T = 1: 1.017, 1.009;  n = 720, T = 1: 1.032, 1.024.
   So for n = 480 both critical points cross r = R between T = 0.5 and T = 1, and the values increase towards 1.093 and 1.085, as Steps 3-5 say. Proposition B.6 is confirmed independently. max rho_bar on r = R is at most 1.08 R in all runs (B1a).
4. I compared the numbers quoted in B2 and B3 with the recorded outputs in /workspace/section11/checks (check_b6_direct, check_interface_flux, check_wormhole, check_b6_harmonics, cross_interface part B, check_disc_case, check_b2_bound): they agree. From a copy in /tmp I reran check_local.py (identical output) and check_b2_bound.py (identical except the last line, which needs csv files that I had not copied). check_disc_case.py and check_interface_flux.py did not finish within my limit of 55 s.

### 2.4 Findings

FATAL: none. GAP: none. MINOR: none.
COSMETIC (2):
- C1. B1a, "Verdict" and Remark (1), and the first row of the Outcome table: it is said that a complete argument "also needs" that rho_bar is nowhere locally constant and that O \ Gamma is connected. For the bound this is one way, not a need. Shorter: test (B0.3) with (rho_bar - m')^+ on B_R, m' = max_{r=R} rho_bar (extended by 0; it vanishes near Gamma because m' > 0). This gives Step 1 from the connectedness of B_R alone. In Step 3 a local maximum at p makes Re h constant near p, which already contradicts rho_bar <= Phi < m outside.
  Fix: write "the argument given here uses". (Lemma B.2 is still needed for Lemma B.3.)
- C2. Outcome table, row A3, and the sentence "there are counterexamples": Proposition B.6(a) also uses the freedom to choose the coordinates (rho,z) in the end and R_0 (its Step 1). This is legitimate, since [A 10.3-11.2] allow every such choice, and the proposition says it, but the table does not. Fix: add "for a suitable choice of the coordinates in the end". Whether it can happen for one prescribed choice of (rho,z) is not claimed and not proved.
Suggestion (no finding): the reduction in 2.2, item 5 (Green's identity for rho_bar and log|h'|, with s - U Lipschitz across r = R) proves items 4 and 5 of B3 at the same time and shows at once why the position of x_i relative to r = R is irrelevant.

### 2.5 Verdict per item

| Item | My blind verdict | Verdict of the write-up | Result |
|---|---|---|---|
| A1, first half (B1a) | true; carries over with changes | with changes | NOT REFUTED |
| A1, second half (B1b) | fails as a statement unless hat O is a disc; not needed in Sections 11-14 | fails as stated if hat O is not a disc; with changes in general (Lemma B.4) | NOT REFUTED |
| A2 (B2) | Steps 1-4 verbatim, one input changes | with changes (one) | NOT REFUTED |
| A3 (B3) | fails as a statement on Z_bar; the argument holds for the local coordinate w | fails in general (Prop. B.6), true if hat O is a disc; dw != 0 in general (Lemma B.5) | NOT REFUTED |

(Also read: B0, Lemmas B.1-B.3, NOT REFUTED; Proposition B.6 with proof, NOT REFUTED; Proposition B.6', NOT REFUTED, given the quoted small perturbation theorem.)

**What I did not check.** The sources listed in B.R (I opened none of them), in particular the statements of [Wa, Theorem 1.1] and [Ki, Theorem 1.8] and the fall-off from [Ch] in the end of a general M; the facts from the theory of quasiconformal maps are used as I remember them. B4-B7 (I read parts of B4-B6 only for consistency with B3), B8 only where it concerns A1-A3. The proofs of A1-A3 in Appendix A themselves were read, but not reviewed line by line again, except the formulas that B1-B3 reuse. No numerical test of Proposition B.6' and of the data in Proposition B.6(b). My finite element test in 2.3(3) has no rigorous error bound. The search for places in Sections 12-14 that use A1-A3 was made by reading Sections 12 and 14 and by a text search in Section 13.

Part 2 finished (`date -u`): Tue Dec 29 11:57:32 UTC 2026

END OF REPORT
