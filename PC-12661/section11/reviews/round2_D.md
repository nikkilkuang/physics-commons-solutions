# Review round 2, reviewer D: B0, B1a, B1b, B2, B4 and the outcome table of carryover.md

Object: `/workspace/section11/carryover.md`, third draft (83828 bytes, 2026-12-29 03:09:38 UTC; unchanged when I finished).
Accepted proof: `/workspace/prior/package/proof.md` ("[A n]" below). "l." = line of carryover.md unless said otherwise.
Review started 2026-12-29 03:10 UTC, checks finished 03:51 UTC (`date -u`). This is less than the 60 to 90 minutes suggested.
I worked alone, with a fresh context, and read no other review, log or plan.

**Result.** FATAL 0, GAP 0, MINOR 1, COSMETIC 6. I could not refute any verdict of my part.

| Item | Verdict |
|---|---|
| B0 (B0.1-B0.4, Lemmas B.1, B.2, B.3) | NOT REFUTED (one MINOR slip in Lemma B.1, no consequence) |
| B1a (Lemma 11.1(ii) for every measurable structure, constant pi R) | NOT REFUTED |
| B1b (multivalued if not a disc; disc case; Lemma B.4; second proof and printed proof of Lemma 11.3) | NOT REFUTED |
| B2 (flux at infinity, (B2.1), (B2.2), (2.9)) | NOT REFUTED |
| B4(i) (points with grad f = 0) | NOT REFUTED |
| B4(ii) (Lemma B.7, divergence theorem, other uses) | NOT REFUTED |
| Outcome table and the two paragraphs after it | NOT REFUTED (two remarks on wording) |

B2 and B4 use items 1, 4 and 5 of B3 (transmission regularity, flux at the interface). B3 is another reviewer's part. I re-derived the
two facts that are used (finite flux at the interface and at a critical point on it), but I did not review B3 as a whole.

## 1. Findings

### D1 (MINOR). Lemma B.1 at the poles: orientation. l. 50, l. 54 ("for a pole onto a quarter disc (chart (P))"), l. 58; used in l. 167

*What is wrong.* At one of the two poles of every sigma_i there is no orientation preserving conformal w onto a neighbourhood of 0 in
{Re w >= 0, Im w >= 0} that maps sigma to R and Gamma to iR. Go along the boundary with O on the left. At one end point of sigma_i,
Gamma comes before sigma; at the other end point it comes after sigma. In the quarter plane, iR comes before R. Example (Part I,
f = 0, O = {rho >= 0, r >= r_0}): at the lower pole Z = -i r_0, O is locally the sector {Re > 0, Im < 0} with sigma along the positive
real axis and Gamma along the negative imaginary axis. A rotation onto the first quarter plane sends sigma to iR and Gamma to R.
In the same way the chart (P), t + i d, has the wrong orientation at one end point of each sigma_i.
So at that pole the w of the lemma is anticonformal, and the sentence in l. 58, "two maps w differ by a holomorphic change of
coordinates. So the charts w define a complex structure on O", is false for these charts. B3, item 6 (l. 167) quotes it.

*Why no verdict changes.* Continuity of rho_bar, the symmetry relations of h, Lemma B.3(a) at the poles, the zeros of h' with their
orders, and |h'|^2 |dw|^2 are the same for w and its complex conjugate.

*Fix.* In l. 50: "onto a neighbourhood of 0 in {Re w >= 0, Im w >= 0} or in {Re w >= 0, Im w <= 0} (one at each end point of
sigma_i)". In l. 54: "chart (P), composed with complex conjugation where it reverses the orientation". The rest of the proof is unchanged.

### D2 (COSMETIC). l. 21, "Two statements of Appendix A are false on a general orbit surface: the bound of z_bar, ..."

If O-hat is not a disc, z_bar is not a function, so its bound has no meaning. It is not false. The table and B1b say it correctly
("fails as stated", "multivalued"). Suggestion: "Two statements of Appendix A fail as stated".

### D3 (COSMETIC). l. 21, "Sections 12-14 use the repairs only through Propositions 11.5 and 12.4, through (2.9), and through the complex structure"

`map.md` lists one more place: [A 13.4] uses (F5), and the proof of (F5) in [A 8.1] uses "the flux argument of Lemma 2.3", which A2
repairs. It is harmless (an explicit map on R^3, no general orbit surface), but the sentence and the map should agree. I re-read
[A 12] and [A 14] for further uses and found none.

### D4 (COSMETIC). l. 78, "O is the half plane, cut along finitely many horizontal segments and glued in another way"

The edges of the cuts that form sigma are not glued to anything; they stay boundary. (With one sigma and a disc there is no gluing at
all.) Add "except for the edges that form sigma".

### D5 (COSMETIC). l. 242 (Lemma B.7, x on Gamma, not a pole), "which is not 0 by Lemma B.3(a)"

Lemma B.3(a) gives h' != 0. For d_t rho_bar != 0 one also needs that w is a smooth coordinate with dw != 0. This holds because the
reflected q_bar is smooth near x, and B.R (l. 352) lists it for this purpose, but the proof does not say it. The next paragraph says that
Lemma B.3(a) alone is not sufficient at a pole, so a reader will ask why it is sufficient here. Half a sentence is enough.

### D6 (COSMETIC). l. 96, "for inputs, df != 0 on sigma also makes the conormal direction oblique"

The reason is that f need not be constant on sigma. For fixed points df != 0 on sigma as well, but df is normal there and the conormal
direction is not oblique.

### D7 (COSMETIC). l. 122, "d m = |d z_hat| on Gamma"

z_hat is defined only on a subset of O_{>0}. Say "by continuity", or write |d Im h|.

## 2. What I checked, by point of my instructions

I re-derived every argument below by hand from the statements in proof.md.

**1. B0.**
* (B0.1), (B0.2): components of the invariant tensor, G = E - t^2 H^2/P, Q = a + b t^2 - c^2 t^4/a, values at t = 0. Correct.
* (B0.3): bounded support of min(rho_bar, 0). Correct.
* Lemma B.1, map w: existence and uniqueness of F, |lambda| = 1, both reflections together at a pole, F^p at e_l. Correct for merely
  bounded measurable structures, apart from D1. Function h: W^{1,2} extension, averaging of the test functions, conformal invariance, Weyl's lemma,
  symmetry of h, invariance at e_l. Correct. Points with r = R and the two points where the axis meets r = R need no extra argument, because
  the structure is only assumed measurable.
* Lemma B.2: open-closed argument, connectedness of O_{>0}, points of sigma by the even symmetry. Correct.
* Lemma B.3: (a) also at poles and where the axis meets r = R. (b) All ends of gradient lines are accounted for: the metric |dZbar|^2 is
  complete, a line has finite length below each of its points, there are no closed lines, and a line that meets sigma at a non-critical point lies
  in sigma. (c) z_hat is well defined and (rho_bar, z_hat) is injective. The text correctly claims z_hat = zbar^e only where
  rho_bar > max over B_R, not on all of {r > R}.
* (B0.4): N and Gamma are null sets, and the density is |h'|^2 dA_w. Correct.

**2. B1a.** Boundary slope -2m/(pi R sin theta) of w_2, comparison up to the corners, contradiction with Lemma B.2 at a point of r = R.
The lemma is proved for every measurable structure as in B0, inputs included, with the constant pi R. The second claim (rho_bar <= rho + pi R
outside) is also proved.

**3. B1b.**
* Multivalued unless O-hat is a disc: degree argument, injectivity, one boundary circle. Correct for every q_bar. All Sigma_i are
  spheres by [A 10.2], so every boundary circle contains an axis point or infinity.
* Disc case with several sigma_i: the maximum is not on any sigma_i (poles included), and Steps 2, 3 of A1 are unchanged. |zbar| < 8R holds.
* "Used only in Lemma 6.1": confirmed by a search. zbar does not occur in [A 12.3]-[A 14.3].
* Lemma B.4: sign and kernel, integral (2/pi) log((1+t)/(1-t)), constant 2 + 2 log 3 = 4.1972 < 4.2. Correct.
* Second proof of Lemma 11.3: width j_a of Omega_a, (N4), absolute continuity of U on all but finitely many lines, factor 8.4R. Correct,
  with an absolute constant.
* Printed proof in [A 11.4]: checked step by step, correct.

**4. B2.** Parity of gamma_n; (B2.2) by tan and Schwarz-Pick; sqrt 5; 4/(2.7^2-1) = 0.63593 < 2/pi = 0.63662; path length outside a disc. Correct.
Steps 1-4 of A2 use only the end, so the interior is not needed. (2.9): every flux is finite (infinity, arcs and circles of the axis,
poles, sigma, r = R, critical points also on r = R, the e_l), and the bulk term is integrable. Justified. The fall-off for general M is
[A 10.3] with [A 9.2(a)] and [Ch, Theorem 2.7, (2.46)-(2.48)]. I opened arXiv:0710.3680, and it says what is quoted.

**5. B4.** (i) The frame occurs only with the factors S/W and 1-k. Correct. (ii) Lemma B.7 at interior points, e_l, sigma, Gamma, poles,
r = R, and where the axis meets r = R. Correct. Classical divergence theorem, (6.3), Lipschitz cut-off in (11.13) (rho_bar = bY), and all
"other uses". Correct. The order B.1, B.2, B.3(a), B.5, B.7, items 4 and 5 of B3, (2.9) has no circle.

**6. Outcome.** I compared every cell with its section (for A3, A5-A7 only with the statements there). No cell claims more or less than its
section states. kappa R^2 <= 1 is the same as eps_1 <= 2T/R^2. All cross references in the paragraph "Where the delicate points are
treated" are right. For the wording see D2, D3.

Also opened: G. Alessandrini, V. Nesi, arXiv:1810.03003, Section 2; it says what B.R quotes.

## 3. Numerical checks (support only, no proof)

My own code, in `/tmp/refD_round2/scripts/` (not part of the workspace).

1. `network.py`: B_R replaced by 2800 random passive resistor networks, exact exterior, R = 1. Largest values: rho_bar 2.000 (bound pi);
   left side of (B2.2) times (|Z|^2-R^2)/R^2: 0.974 (bound 4); |zbar^e| on r = 2R: 2.4995 (bound 4.197); flux into Gamma 3.971 (bound 8.4).
2. `spectral2.py`: disc, one sigma, f != 0 with a jump of df at r = R. The mass formula balances to 4e-10. Y is positive and converges
   exponentially at both poles and at both points where the axis meets r = R.
3. `annulus3.py`: end-to-end test of the mass formula with (11.4) on a surface that is **not a disc**, with f != 0 and m = 0.3:
   16 pi m = I1 + I2 + 2P with I1 = int e^U Rbar dV_gbar, I2 = 2 int |grad U|^2 dx (the other terms of (2.8) are 0 here).
   Gamma_c = {|Z - 41/40| = 9/40} is a circle of the axis, there is no sigma, R = 8.2, N = 1. With omega = (Z-1)/(Z+1) = exp(S + i phi):
   q = e^{2v}|dZ|^2, v = m (1+r^2)^{-1/2} + (2/5) z (1+r^2)^{-2}; b = e^v rho D/(D + (9/20) rho^2/rho_c), D = |Z-41/40|^2 - 81/1600,
   rho_c = (20/41)(1+r^2); f = T (1 - (1+cos phi)/(1+cos 0.6))_+^5 (1 + (2/5) sin phi)(1 + (3/5) S^2 (S+log 9)^2).

   | T | largest W | modes | I1 + I2 + 2P - 16 pi m (16 pi m = 15.0796) | 2P |
   |---|---|---|---|---|
   | 0.7 | 3.8 | 24x61, 30x81, 36x105 | 8.3e-5, 7.7e-7, 1.1e-6 | 1.77179 |
   | 1.5 | 7.8 | 30x81, 36x105, 42x129 | 4.5e-4, 1.0e-4, 1.3e-5 | 0.3119 |

   There is exactly one critical point, of order 1, as (B3.1) predicts. The two gradient lines that rise from it have values of zbar^e that differ by
   2.9258559 (T = 0.7); the flux of rho_bar into Gamma_c is 2.9258557. This is the picture of Lemma B.3(c).
   *Runs not counted:* my first f had a non-zero normal derivative on the axis, which is not admissible, and the formula was then off by
   O(1), as expected, because alpha != 0 on Gamma. Intermediate choices of f were too steep or closed the neck between axis and circle; they
   converged slowly, or gave a P too small to test. Five of these runs, all with few modes, printed nothing before my time limit (exit code
   confirmed for one of them). At first my search missed the critical point for T = 1.5; the deficit was then 0.312, which is the 2P found later.
   *Not covered:* a jump of df at r = R, a critical point on r = R, a sigma, or an e_l on a surface that is not a disc.
4. Copies of two of the author's scripts, re-run: `check_b2_bound.py` (4 processes instead of 8) gives the same numbers, among them 2.289 for
   "2.29" in l. 114; `check_b6_exterior.py` gives output identical to the saved file. The other scripts I only read; I did not re-run them.

## 4. What I did not check

* B3 (Propositions B.6, B.6', the proof of Lemma B.5) and B5-B8: read, and compared with the table and with what my part uses, but not refereed.
* The standard theorems in B.R (measurable Riemann mapping theorem, regularity for Neumann and transmission problems, and so on): I
  know the statements from memory and did not look them up, except for the two papers named above.
* [A 13.3] was not read. Completeness of `map.md` was only tested for [A 11], [A 12] and [A 14].

END OF REPORT
