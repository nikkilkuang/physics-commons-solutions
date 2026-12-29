# Round 3, reviewer G: header, outcome table, B0, B1a, B1b, B2, B3, B4 of `section11/carryover.md`

Started 2026-12-29 04:19 UTC. Reviewed file: `/workspace/section11/carryover.md`, 376 lines, sha256 `5a94e3bc...a78e8a`.
Scope: lines 1-253 (header, table, the two paragraphs after it, B0-B4). B5-B9 and B.R were read only for cross references.

## 1. Result

I tried to refute every verdict in this part and could not. The two MINOR findings are in a "Checks (not part of the proof)" paragraph and in a "Used in" paragraph.

| Class | Number |
|---|---|
| FATAL | 0 |
| GAP | 0 |
| MINOR | 2 |
| COSMETIC | 4 |

| Item | Verdict of the review |
|---|---|
| Header, outcome table, two paragraphs after it | NOT REFUTED (one wording: finding 6) |
| B0 (charts, Lemmas B.1, B.2, B.3, (B0.4)) | NOT REFUTED |
| A1, first half (B1a): with changes, constant pi R | NOT REFUTED |
| A1, second half (B1b): true for a disc; multivalued otherwise; Lemma B.4; second proof of Lemma 11.3 | NOT REFUTED |
| A2 (B2): with one change; (2.9) | NOT REFUTED |
| A3 (B3): true for a disc; false in general, also for Theorem 3 data (B.6); true for solutions with R large and kappa R^2 <= 1 (B.6'); Lemma B.5 and the flux | NOT REFUTED |
| A4(i) (B4): verbatim | NOT REFUTED |
| A4(ii) (B4): with changes, Lemma B.7 | NOT REFUTED |
| Completeness of the lists "Used in" for A1-A4 | NOT REFUTED |

## 2. Findings

**1. MINOR. B3, "Checks" after Proposition B.6: two numbers of `check_b6_direct.py` are described wrongly.**

(a) "For n=640 the critical point is at r=0.972R for T=0.5." The number 0.9715 is the zero of the *continued exterior series* at |Z|<R. The header of the script says so ("if it is < 1 it belongs to the analytic continuation of the exterior series"). In B_R the structure is not that of q, so this is not the critical point of rhobar. I located it for the averaged coefficients (same script, n=640, T=0.5): the exterior series has its zero at 0.9720R, and rhobar has its critical point at **0.9637R** (two grids: 0.96370, 0.96366). Cross-check: the conformal log-distance from there to r=R is 0.02841, and -log(0.9720)=0.02839. For smaller T the two differ much more (T=0.2: zero of the series 0.874R, critical point 0.704R). Control of my locator at T=0: critical point 0.2666R, exact value 1.0931R/4.1=0.2666R.

(b) "it crosses dB_R between T=0.745 and T=0.75." These two values were computed with averaged coefficients (lines "hom" of the output), not with f_n, as the sentence says. With f_n itself I get for the zero of the exterior series, with 5, 7, 9 nodes per half period:

| T | 5 | 7 | 9 | extrapolated |
|---|---|---|---|---|
| 0.745 | 0.99885 | 0.99944 | 0.99970 | 1.0001 |
| 0.75 | 0.99926 | 0.99985 | 1.00011 | 1.0005 |

So for f_n the crossing is at T of about 0.744-0.745, at the edge of the quoted interval; for averaged coefficients it is at 0.747.

*Fix:* "For n=640 there is no critical point in r>R for T=0.5, one at 1.004R for T=0.8 and one at 1.016R for T=1. With coefficients averaged over one oscillation it crosses dB_R between T=0.745 and T=0.75, and its position for T=1 is ...". That a crossing occurs, and Proposition B.6, are not affected.

**2. MINOR. B2, "Used in":** "by (8.1) U_0=-m_0/r+O(r^-2) and alpha_0=O(r^-2)". (8.1) contains U_0 but nothing about alpha_0, so the reader cannot verify the second statement from it. alpha_0 comes from the orbit metric of the extreme Kerr-Newman slice, q=(Sigma_*/r^2)(dr^2+r^2 dtheta^2); with (8.1) this gives e^{2 alpha_0}=Sigma_*^2/P_* and alpha_0=-a^2 sin^2(theta)/(2r^2)+O(r^-3). The claim is correct (`check_f5_flux.py` uses this formula). *Fix:* add the formula.

**3. COSMETIC. B1a, "Used in":** "(N1)-(N5), which Lemma 6.3 and (11.11) use". These two places use only (N1)-(N4), as B8 says. (N5) is quoted only in [A 5.1] (homotopy), the table of [A 6.6], [A 7.5] and [A 14.2]; it concerns 2 delta<=Y<=M, follows from the definition (4.3) alone and does not need the bound of rhobar. So its use in 14.2 is not a further use of A1. *Fix:* "(N1)-(N4)".

**4. COSMETIC. Proposition B.6(a), Step 4:** r is written for |Z| in the region a<|Z|<R_0 ("for r>=a'", "near r=a", "a<r<a'", "{a<r<R_0}"). There r is by [A 10.3] only some extension with r<=R_0. *Fix:* write |Z|, or say once "on Omega choose r=|Z|".

**5. COSMETIC. B3, "Where the argument of A3 breaks":** for Gamma cap dB_R in the disc case the text refers to Lemma B.3(a) only. That gives h'(0)!=0; dZbar=h'(w)dw!=0 also needs dw!=0. *Fix:* "see Lemmas B.3(a) and B.5".

**6. COSMETIC. First paragraph after the table:** "Two *statements* of Appendix A fail as stated". The facts (F1), (F2) of A0 are also statements of Appendix A, and they are not available either, as row 1 of the table says. *Fix:* "Of the statements that A1-A7 prove, two fail as stated". (In the second paragraph, "the paragraph after the table in B8" should be "after the tables"; B8 has two.)

## 3. What I checked, and how

I read lines 1-253 three times, line by line, and re-derived every step by hand. The third reading, after the numerical tests, gave no further finding. In `proof.md` I read the statements themselves: Appendix A completely, Sections 1-6, 8.1, 9.2, 10-14.

**B0.** Tensor decomposition and Gauss lemma in (Gamma) and (P): G=E-t^2H^2/P, Q=a+bt^2-c^2t^4/a, b^2=at^2, Q=betatilde^2 at t=0. Lemma B.1 at each kind of point (interior, e_l, sigma, Gamma, poles): |lambda|=1, normalisation for one and for both reflections, quarter plane to quarter plane because F preserves orientation, F^p at e_l, averaging of the test functions, symmetry of h. Orientation: with O=half plane outside a disc, the upper pole gives the first quadrant and the lower pole the fourth; in general the order Gamma/sigma along the boundary is opposite at the two poles of sigma_i. Lemma B.2: open/closed argument, evenness at sigma. Lemma B.3: k>=2 on a half disc; k odd and >=3 on a quarter disc; completeness of |dZbar|^2; every line in O° runs from Gamma to infinity; sigma lies in N; definition, local form and injectivity of zhat; (B0.4). No circular dependence: B1a uses only B.1 and B.2.

**B1a.** w_2, Phi, d_r Phi=2 sin(theta)-2m/(pi R sin(theta)), corners, m<=pi R sin^2(theta_*), rhobar<=rho+pi R. Only boundedness and measurability of qbar on B_R are used.

**B1b.** Multivalued unless O-hat is a disc: the map is proper onto {Re>0} without finitely many segments, of degree 1, hence injective, hence O is planar; every boundary circle meets Gamma or infinity (true because all Sigma_i are spheres, [A 10.2]). Disc case: no maximum on sigma_i, m_-<0<m_+, p_+ may lie on Gamma; N_Sigma>=1 because Theorem 3 assumes that Sigma is not empty. Lemma B.4: sign of the conjugate kernel, integral (2/pi)log((1+t)/(1-t)), 2+2log3=4.197. Second proof of Lemma 11.3, with 2 pi * 8.4R * 2j_a+E. The printed proof in [A 11.4] is correct, and m(Gamma')<=8.4R follows from B.4.

**B2.** Parity of gamma_n; (B2.2) via tan(G/4R) and Schwarz-Pick; sqrt(5); 2.7>sqrt(1+2 pi)=2.6987; arc/chord<=pi/2. Steps 1-4 of A2 use only the end. (2.9): each flux and the bulk density. The (F5) remark.

**B3.** (B3.1): chi(X)=4chi(O-hat)-2N_Sigma, 4-chi(X) zeros, multiplicities 4 and 2; all conclusions from it. Lemma B.5 (k>=3, k=2, inner sector, finite order from the Hoelder inverse). Consequences 1-6, in particular the constant and the sign of 8 pi^2 k rhobar(x_i).
- *Proposition B.6(b)*: R(h)=2, Delta_h u=u/4, both ends, sign of theta_+, annulus, symmetry, 2 Sum k+Sum k'=3. The data satisfy each hypothesis of Theorem 3 and the set-up of [A 10.3]: vacuum, tr K=0, one end after the cut, Sigma a sphere with theta_+<0, no exceptional orbit.
- *Proposition B.6(a)*: Step 1 (Riemann map, same fall-off, alpha=0 on the axis in the new coordinates); Step 2 (f_n satisfies (2.5)); Step 3 ((B3.2), area theorem with 0 in the complement, limit F=(R/R_0)Z, (i), (ii)); Step 4 (Theta_n, energy estimate, Hurwitz); Step 5 (zero count; t is in (0,1) also if D_1 vanishes on |Z|=R).
- *Proposition B.6'*: scaling of (3.5) redone by hand; barrier; the balls in (b) (17/32, 40/3<=20, [0.25,0.675]); factors d and d^2; the L^6 step; the limit v; 16/21 and 5/21.

**B4.** (i) Every occurrence of the frame in (6.3), (11.1), (11.10), (11.11). (ii) Lemma B.7 at interior points, e_l, sigma, Gamma, poles, dB_R and Gamma cap dB_R. The remark that B.3(a) alone is not enough at a pole is right (a wedge of angle beta gives rhobar of order pi/(2 beta)). The divergence theorem; (6.3); the Lipschitz cut-off in (11.13); alpha=0 on Gamma; Stokes in 11.5.

**Header, table, two paragraphs.** Each sentence compared with what is proved below. The standard results used in B0-B4 are all in A.R or B.R. **Uses:** I went through Sections 11-14 looking for further uses of A1-A4 and found none that the lists omit.

**Sources opened by me** (statement compared with its use here): [Wa] arXiv:1111.5888, Theorem 1.1; [Ki] arXiv:2206.07884, Theorem 1.8; [Ch] arXiv:0710.3680, Theorem 2.7 and (2.46)-(2.48); Alessandrini-Nesi arXiv:1810.03003, Section 2, (2.1)-(2.7). All are quoted correctly.

## 4. Numerical tests (support only)

*My own code* (`/tmp/refG_round3/scripts/`):
- `interface_flux_theta.py`: flux balance of X (B3, items 4-5) with a theta-dependent jump of qbar at r=R, for critical points exactly on r=R: order 1 on the equator, order 2 on the equator, order 1 off the equator, and a control without critical point; two structures each. The defect equals 8 pi^2 Sum k rhobar(x_i) up to 2.4e-10 in all eight cases (157.91367, 421.10312, 148.53424, 0). This confirms constant, sign and the factor k. The inner metric is a general one of the form qbar+b^2 dphi^2, not of the special form q+N^2 df^2.
- `interface_flux.py`: the same with qbar=q+f'(r)^2 dr^2, critical point on r=R, outside, and inside: nine cases, at most 5.5e-8.
- `surfaces2.py`: 120 random orbit surfaces (1-3 glued pairs of arcs, up to 5 components of sigma; the core has zero thickness). Largest values: rhobar/(pi R) 0.35 (bound 1), (B2.2) 0.89 (bound 4), |zbar^e|/R on r=2R 2.50 (bound 4.197). No zero beyond sqrt(5)R. The number of zeros in r>1.02R never exceeds the one allowed by (B3.1), and reaches it in some cases. These surfaces are not extremal, so sharpness is not tested.
- `pole_and_axis.py`: exact rational power series at a pole, for one random metric dd^2+h and one random f with f=T on d=0. The polar components of h are those used for (B0.2); f_t=0 on d=0; the formal solution that is odd in t and has conormal derivative 0 on d=0 exists; rhobar=t h_1 with h_1 even in t and h_1 not 0 at the pole; e^{2 alpha}-1 has no odd powers of t and vanishes on t=0, so alpha=O(t^2) up to d=0. This supports Lemma B.7 at the poles and "the other uses" in B4.

- `crossing.py` (with `find_surface2.py`, `crossing_T0.py`): Proposition B.6(a) with the true oscillating f, no averaging, by a different method (coupled harmonics m_0+2nk in the ring and Cayley steps in log r; the write-up's programs use finite elements in the ring) and on a different surface. Surface: annulus with two sigma arcs (arcs 15-36 and 92-113 degrees of |Z|=1 glued; axis arcs 0-6, 45-56, 171-180 degrees; the rest sigma), flat q, R_0=1.01, R=4.1R_0, N=1, f=T p[1-s(1-cos 2n theta)/2] with smooth p, s. For f=0 the critical point is at |Z|=1.1983. For n=180:

  | T | 0.95 | 0.97 | 0.98 | 0.99 | 1 | 2 |
  |---|---|---|---|---|---|---|
  | zero of dZbar^e/dZ at r/R | 0.9967 | 0.9984 | 0.9992 | 1.0000 | 1.0007 | 1.0401 |
  | critical points in r>R | 0 | 0 | 0 | 0 | 1 | 1 |

  So the critical point crosses dB_R at T of about 0.99. Its angle is that of x_1, and its radius for T=1 (1.0008R with more harmonics) agrees with (|Z(x_1)|/R_0) exp(-int ds/M) R=1.0009R, as Step 3 predicts. This confirms that A3 fails as stated in general.

*Scripts of the write-up*, run from a copy in `/tmp/refG_round3/rerun/`:
- Same output (up to timings and last digits): `check_f5_flux`, `check_crossing_value`, `check_large_R`, `check_b2_bound`, `check_wormhole`, `check_mass_formula_annulus`, `check_b6_exterior`; `cross_interface` part A, level 1; the averaged cases of `check_b6_direct` for n=640 and n=10^6.
- Reduced resolution or size: `cross_interface` part B with 8 instead of 12 nodes (T=0.35: no critical point; T=0.5: one at 1.0085R, stored value 1.0104R); `check_disc_case` with 8 surfaces (no violation); `check_b6_direct` with f_n as in finding 1.
- The numbers quoted in B1b, B2 and B3 agree with the stored outputs; two of them are described wrongly (finding 1).

## 5. What I did not check

- B5-B9 and B.R (other reviewer), apart from cross references and the four sources above. So "every step of [A 11-14] that rests on one of A1-A7 has a proof" is confirmed here for A1-A4 only.
- Not re-run: the three stored full-resolution cases of `check_b6_direct.py`, `cross_interface.py` part A level 2 and part B with 12 nodes, `check_a1_random.py`, `check_a1_refine.py`, `check_constants.py`, `check_local.py`. The reference to `reviews/round1_B_scripts/` (I was told not to read that directory).
- Proofs of the standard theorems (measurable Riemann mapping theorem, transmission and Neumann regularity, small perturbation theorem, area theorem, L^p estimates). I checked only that their hypotheses hold where they are applied. Of the papers I read the statements, not the proofs.
- The correctness of Sections 11-14 beyond the statements that B0-B4 use.

Last change 2026-12-29 05:23 UTC.

END OF REPORT
