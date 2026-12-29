# Review round 2, reviewer E: B5, B6, B7, B8, B9, B.R, completeness of map.md, consistency

Work from 2026-12-29 03:10 UTC to 04:06 UTC (`date -u`). Objects: `/workspace/section11/carryover.md` (third draft, 03:09 UTC), `/workspace/section11/map.md`, `/workspace/README.md`. Accepted proof: `/workspace/prior/package/proof.md`; "l." = line of proof.md, "c.l." = line of carryover.md. [A n] = Section n of proof.md, Part II.

## 0. Result

| Class | Number |
|---|---|
| FATAL | 0 |
| GAP | 0 |
| MINOR | 5 |
| COSMETIC | 8 |

| Item | Verdict |
|---|---|
| Completeness of map.md | NOT REFUTED |
| B5 (A5: with changes) | NOT REFUTED |
| B6 (A6: one change) | NOT REFUTED |
| B7 (A7: verbatim) | NOT REFUTED |
| B8 (constants, order of choices) | conclusion NOT REFUTED; the table is INCOMPLETE and two sentences are inaccurate (MINOR 1, 2) |
| B9 | NOT REFUTED |
| B.R | NOT REFUTED BUT INCOMPLETE (one theorem missing, MINOR 3) |
| Consistency README / map / carryover / outputs | the three files state the same verdicts; README needs two corrections about the random test (MINOR 4, 5) |
| Usable as Appendix B | yes, after the small edits in COSMETIC 7 |

I tried to break each verdict in my part and did not succeed.

## 1. Findings

### MINOR 1. "No bound of rho_bar" is false as written (B8, two places)

*Places.* c.l. 313, table row of Lemma 6.3: "The proof uses (3.6), (2.7), 1.5(c),(d) and no bound of rho_bar." c.l. 326, paragraph on Proposition 11.4: "It uses no bound of rho_bar on B_R".

*What is wrong.* Lemma 6.3 uses N <= 3M in (6.7) (l. 954) and E' < 2E_1 where w > 0 (l. 947). Proposition 11.4 uses Lemma 6.3, and N <= 3M again in l. 1332 (S^2/W <= 3M S^2/(NW), hence (11.11)) and in the estimate of D. N <= 3M is (N1), and E' < 2E_1 comes from (N2). [A 4.2] proves (N1) and (N2) only for 0 <= Y <= 2Y_max and gamma >= gamma_0(M, delta, Y_max), and Y <= Y_max = 8R e^{2j_a} on D_a is rho_bar <= 4R, i.e. B1a. [A 5.2] derives it in this way (l. 834: "Lemma 2.2(ii) gives 0 <= rho_bar <= 4R in B_R, so 0 < Y <= Y_max on D_a and delta <= N <= 3M"), and [A 11.3] says the same (l. 1291: "They use (3.6), (2.7), 1.5, and rho_bar <= 4R"). The other properties used, (N3) and Y > delta where w > 0, hold for all Y > 0.

*Effect.* None on the verdict: the bounds delta <= N <= 3M and 0 <= w <= 2 do not depend on R, j_a, gamma.

*Fix.* "uses rho_bar <= 4R only through (N1), (N2) (valid because Y <= Y_max on D_a and gamma >= gamma_0); the bounds delta <= N <= 3M and w <= 2 do not depend on R, j_a, gamma".

### MINOR 2. The table in B8 is not complete

*Place.* c.l. 307: "The table lists the constants used there and those that the repairs produce". Missing, although used in [A 11.6]:

- the lower bound R >= C(data) of Theorem 4.1 and Proposition 3.1 (1.5(b), supp chi_Sigma in B_R, R > 4R_0), and R_3 >= C(data) in Proposition 11.4 (l. 1307, used in l. 1340);
- the second lower bound for j_a, from A_ax <= h: it depends on R, lambda_1, h and comes from the crude bound E <= C(1+R). The table has only the tube condition;
- the condition eps_1 <= eps_1(R, T, M) in that crude step. It is used before j_a is fixed, so the reader should see that it does not involve j_a (it does not: Lemma 6.2(ii) has a constant C(R,T,M));
- n >= n_0 (absorption of C h E).

*Effect.* None. I checked each of them, there is no circular choice (section 4 below). *Fix.* Add three rows, or write "the table lists the constants whose proof uses a repair".

### MINOR 3. B.R does not list Montel's theorem

*Place.* Proof of Proposition B.6(a), Step 3 (c.l. 194): from uniform bounds, "So a subsequence converges, locally uniformly in both regions". This is Montel's theorem. It is neither in A.R nor in B.R, while c.l. 21 says that everything not in A.R is listed in B.R. The same step glues two W^{1,2} functions with equal traces along a circle; B.R lists only the even and odd extension.

*Fix.* Add to the item "Only for Proposition B.6": "Montel's theorem; two W^{1,2} functions on the two sides of a smooth curve with equal traces form a W^{1,2} function".

### MINOR 4. README, refinement run: origin of the seeds, and larger violations that are not mentioned

*Place.* README.md, line 58: "`check_a1_refine.py` repeats the seven worst seeds of the first run", and line 56: violations "up to 12 percent on the finer grid".

*What is wrong.* The seeds are 38, 54, 62, 112, 170, 304, 306. The saved runs contain seeds 0-139 only, so 170, 304 and 306 come from a run that is neither saved nor mentioned. "First run" is also ambiguous: the first row of the table is amplitude 10^0.5, the refinement uses 10^1.5. I computed the three seeds on the grids of the table (grid 2 -> grid 3): 170: 21 -> 14 percent, 304: 43 -> 36 percent, 306: 30 -> 20 percent, all unresolved. So violations of three times the quoted 12 percent were known on these grids, and the README does not say so.

*Fix.* "repeats the four worst seeds of the second row and three seeds (170, 304, 306) of a further run that is not saved; there the excess on grid 3 is 14, 36 and 20 percent".

### MINOR 5. README does not say that the discrete solutions violate the lower bound of B1a

*Place.* README.md, lines 51-58. B1a is 0 <= rho_bar <= pi R. The README discusses the maximum only.

*What the runs show.* The saved outputs give the smallest nodal value for the resolved cases only (-7.0e-02 and -6.0e-02), and for the refinement run. I re-ran both rows of the table and looked at the minimum in all cases. Below, percent means smallest nodal value / largest value on B_R, on grid 3 if nothing else is said.

| Structures | Resolved: cases below -0.1 percent, worst | Unresolved: cases below -0.1 percent, worst |
|---|---|---|
| rough | 0 of 19 | 12 of 51, -0.8 percent |
| q + df^2, 10^0.5 | 5 of 57, -1.7 percent (seed 106) | 11 of 13, -5 percent |
| q + df^2, 10^1.5 | 4 of 33, -1.4 percent (seed 78) | 35 of 37, -31 percent (seed 118) |

- Seed 106 (the worst resolved case): -2.7, -1.7, -1.1, -0.7, -0.3 percent on grids 2, 3, 4, 5, 7. Here the negative values tend to 0, as they must.
- Seed 118: -28, -31, -31, -26 percent on grids 2, 3, 4, 6. This is larger than the 12 percent quoted for the maximum, and no saved output shows it.
- Refinement run: the minimum is negative in all 21 runs, and it does not decrease as the maximum excess does. For seed 170 it is -8, -15, -19 percent on grids 2, 4, 8; for seeds 54, 62, 304, 306 it grows from grid 2 to grid 4 and then decreases.

*Effect.* None on B1a: rho_bar >= 0 follows from testing (B0.3) with min(rho_bar, 0). But "This is the behaviour of a discretization error" is supported by the maximum only, and "resolved" (convergence on r = R) does not mean that the discrete solution is accurate near the core.

*Fix.* Say in "Limits of the random test" that the test looks at the upper bound only, and add these numbers.

### COSMETIC

1. B8, row for j_a (c.l. 321): "d_t b > 0 near Gamma by (B0.1)". At the poles (B0.2) is needed.
2. README line 55: "at most 4e-6"; the output is 4.4e-06 (seed 97, rough).
3. README line 48: "16 threads", the script starts 14 processes. README line 49: "6 GB each", the docstring says "about 5 GB each".
4. c.l. 21 "Sections 12-14 use the repairs only through ..." and "Used in" of B2 omit the row of map.md on [A 13.4] / (F5) (l. 1599, l. 1086: "The flux argument of Lemma 2.3 applies" for the explicit map Psi_0). The map calls it harmless, which is right: from (8.1), U_0 = -m_0/r + O(r^-2) and alpha_0 = O(r^-2), so only 4 grad U_0 contributes, with flux 16 pi m_0 (by hand; `check_f5_flux.py` re-run). One clause is enough.
5. README line 21: "Not known: ... when R is not large". Proposition B.6' also needs kappa R^2 <= 1, so the case "R large, kappa R^2 > 1" is not known either.
6. README line 40 says that `check_disc_case.py` checks that both statements "are true as printed". For the 48 surfaces with a rough structure the script looks at |Z| >= 1.05 R only (its docstring says why).
7. For the insertion into proof.md: "(draft)", the paths `checks/...`, "The maintainer's remark of 2026-12-28" (c.l. 96) and `reviews/round1_B_scripts/` (c.l. 202) do not explain themselves there; [Wa] and Alessandrini-Nesi have to go into the References.
8. c.l. 202: the numbers 0.975R, 1.004R (n = 960) are in no output under `section11/checks/` and in no row of the README table. I could not check them (the directory is closed to me). In the same line, "so for n = 640 the critical point is outside B_R" is an inference from max |Upsilon_n| and claim (i), not a computed critical point. The inference is sound (Upsilon_n differs from Z by 1.4e-4 near the core, the gap 1.0931 - 1.0766 is 100 times larger).

## 2. Completeness of the map

I read l. 1249-1709 and wrote my own list (`/tmp/refE_round2/my_map.txt`, 03:11:59 UTC) before I opened map.md. Later I also extracted by a search all references in l. 1249-1709 to Sections 2-9, to (N1)-(N6), (S1)-(S3), (F1)-(F5), and all phrases "as in", "the same", "do not change", "carry over", and went through them.

- Every place in my list is in map.md: A1 first half (Lemma 11.1(ii), coupling and Theorem 4.1, inputs, err_R, Lemma 6.2(ii), (6.4), Lemma 11.3, crude bound and (11.13)); A1 second half (no use; Lemma 11.3 replaces it); A2 (Lemma 11.2, (2.9) in 11.3-11.6, 12.2(b), 12.4); A3 (Lemma 11.1(iii),(iv), Lemma 11.2 twice, 11.4, 11.5, 12.1, 12.2, 12.4); A4(i); A4(ii) (Proposition 3.1, Lemma 11.2, (6.3), 11.5, (11.13)); A5; A6; A7; A8 and A9 as side remarks.
- One item of my list lies outside Sections 11-14 and is therefore not in map.md: the fall-off of the coordinates (rho, z) in the end of a general M ([A 10.3]), which A2 needs. B2 treats it.
- map.md has rows that my list did not have as separate items: (4.5) in (S3); (F5) in 13.4; zeta_1 = e_1(zeta) at points with grad f = 0; absolute continuity of U on gradient lines; the Sobolev inequality of 11.5, Step 1. All are correct.
- I found no place that is missing in map.md. In particular 12.3, 13.1-13.8 and 14.1-14.3 contain no further use: I read 8.1-8.3 and 13.1-14.3 again completely for uses without a cross-reference. 8 and 13 are about maps on R^3 and on the half-plane {rho > 0}, which is simply connected (this is where alpha in 13.5 is defined); 14.2 uses (N5), which needs Y <= M only and no bound of rho_bar. 14.2 repeats the proofs of 7.2-7.4, which use no bound of z_bar and no regularity at the interface.
- All line numbers in map.md are correct. By a script: every phrase that carryover.md and map.md put in quotation marks is in proof.md (some formulas are abridged or in ASCII), and every equation, lemma and proposition number they refer to exists.
- "Used in" paragraphs of carryover.md against the map: the only difference is COSMETIC 4.
- B9, item 2 ("no other use of Lemma 6.2 in Sections 11-14"): confirmed by search (l. 1291, 1378, 1380, 1384, and (6.4) in l. 1291, 1382, 1386).

## 3. B5, B6, B7, B9: what I re-derived

**B5.**
- *Weak form up to sigma.* For inputs, rho_hat is defined in [A 5.1] and in Lemma 11.1(i) by the weak equation in the space H, whose functions vanish on Gamma only. So test functions are free on sigma for every bounded measurable structure; nothing about f on sigma is used. A test function with compact support in a chart, extended by 0, is in H, since D_a and the charts do not meet Gamma.
- *Steps 1-3 in non-isothermal charts.* A = sqrt(det) qbar^{-1} is symmetric with det A = 1, C^1 for f in C^2 and N in C^1. Step 1 uses A^{11} >= 1/Lambda_0 and tangential difference quotients. Step 2 uses the identity (PAP)(Pa).(Pb) = Aa.b, true for every A, and the jump of the reflected matrix is allowed by Meyers' theorem. Step 3 solves for the second normal derivative. No step uses that the chart is conformal for q or that A^{12} = 0 on sigma.
- *Slices.* Averaging over Z_p is legitimate, the centre has zero capacity, f and N lift to C^2 and C^1 functions on D_l. C^{1,alpha} passes to M, because D_l x S^1 -> M is a local diffeomorphism.
- *Constants.* The atlas depends on data, j_a, R; the constants on K_0 and the parameters, not on the homotopy parameter (which enters only through N, with uniform C^1 bounds).

**B6.**
- The difference of the two weak equations is an identity of bounded functionals on H, and functions with bounded support are dense in H by the angular inequality for r > R_0. So the test function u'_n - u' is allowed.
- (B6.1): B_R is connected, the corners have angle pi/2, the trace on Gamma in B_R is zero, Rellich gives the contradiction. The constant depends on data and R only.
- With this, Y_hat_n, N_hat_n, e_hat_n, f_hat_n converge as in A6; uniqueness for (5.2) and the degree at sigma = 0 do not depend on the topology.

**B7.**
- (a)-(e) of A7 are local in M. The region {b < e^{-2j_a}} is a union of tubes around arcs and circles, {r >= 3R/8} does not meet Sigma, there are 2N_Sigma caps, and no exceptional orbit lies in the region.
- Proposition 5.1 is an argument at one point in all four cases. In Case A the point can be on any Sigma_i; f = T_sigma is the same constant on each.
- Two-dimensional part of [A 5.5]: the W^{2,p} step and Meyers' estimate need only that sigma is straight in the chart; continuity of A^{12} after the even reflection needs q_12 = 0 on sigma. The remark in B7 on this is correct, and Fermi coordinates of q have both properties.

**B9.** Items 1-3 are correct. For item 1: the rectangles K_k with k > L_1+1 meet the shell L_1 < |x| < L_1+1.

## 4. B8: [A 11.6] line by line

| Step in 11.6 | Constant | Depends on | Repaired argument | Circular? |
|---|---|---|---|---|
| eps_2 | eps_2^0, A_0, t_*, Phi_0 | data, delta, M | N <= 3M, independent of R (MINOR 1) | no |
| T | T_0 | data, delta, M, C_12, h; not eps_2, since eps_2 log(R/R_3) <= C | B3, B4 qualitatively | no |
| C_12 | from (11.6), (6.4), oint rho_bar H^+ <= C Lambda | data (for n >= n_0) | Lemma 11.1(iv) | no: does not use Proposition 11.4 |
| R_* | Lemma 6.2 | data, T, M, delta, eps_2 | integration by parts by B4 | no |
| C_10^(n) | (11.13) at E + A_ax = 16 pi m^+ + 4, L' = n e^n | data, T, M, n | rho_bar <= rho + 4R and Caccioppoli in 3R < r < 6R give a term C R in the bound of int zeta_1^2 Y/C_S dV, and R <= R_1^2 <= R'^2 | no: R/R_1 = 4 exp(C_10/h + 1/eps_2) does not depend on R_1, so R <= R_1^2 can be satisfied |
| R_1, R_3 | err_R, factor in (6.4), part (c) | as above | rho_bar <= 4R on the boundary of B_R and on {r <= R_3} | no |
| j_a | tube condition; A_ax <= h | data, R, lambda_1, h | crude bound oint rho_bar H^+ <= C R (B1a); Lemma 11.3 with an absolute constant (B1b) | no: the crude step needs eps_1 <= eps_1(R,T,M), which does not involve j_a |
| gamma | gamma_0 | M, delta, R, j_a | Y <= Y_max by B1a | no |
| eps_1 | err_{eps_1} <= h(1 + E + A_ax) | R, T, M, h | constant of Lemma 6.2(ii) does not depend on eps_1 | no |
| optional | R_5, eps_1 <= 2T/R^2 | data, delta, T; then R, T | Proposition B.6' | no: R after T, eps_1 last |
| conclusion | Lambda <= 1 + P/(2 pi^2) | - | (11.2), (11.4), also if a critical point lies on the interface or at an e_l | - |

The constants of B5, B6, B7 enter only the existence theorem at fixed parameters. The order of the choices is not affected.

## 5. B.R

I listed every standard result that Appendix B uses, subsection by subsection, and compared with A.R and B.R. Missing: MINOR 3. All statements in B.R are correct as written. The three sources that B.R calls "opened" I opened at arXiv; what the text attributes to them is there: [Wa] arXiv:1111.5888, Theorem 1.1 (hypotheses H1-H5 with phi = 0 are satisfied by F_R: elliptic near 0, C^1 in all variables, 0 is a solution); Alessandrini-Nesi arXiv:1810.03003, Section 2, (2.1)-(2.7); [Ch] arXiv:0710.3680, Theorem 2.7 and (2.46).

## 6. Numbers

*Compared with the saved outputs, all agree except COSMETIC 2:* B1b 2.29; B.6: 4.08, 2.85, 1.67, 1.23, 1.077, 1.093; genus-1 surface: no critical point for T = 0, 0.2, 0.35, r = 1.010R for T = 0.5; README: 76, 52, 210, 109, 12 percent, 0.14 to 7.0 percent, factors 3.1 to 4.7. (T = 0.35 is close to the crossing: min |dZbar/dZ| = 0.0073 on r = R. Nothing depends on it.)

*Re-run from a private copy (at most 4 processes; results equal to the saved ones up to rounding):* check_local, check_f5_flux, check_b6_exterior, check_constants, check_large_R, check_wormhole, check_b2_bound, check_crossing_value, check_disc_case (seeds 0-95), check_a1_random (both rows; resolved/unresolved 19/51 rough, 57/13 and 33/37 for q + df^2) and cross_interface A: completely. cross_interface B: with 12 and with 8 nodes per period. check_a1_refine: grids 2 and 4 of all seven seeds. (Three of my commands took 83 to 100 s, more than the limit of about one minute.)

*Not re-run:* check_a1_refine on grid 8; cross_interface B with 16 nodes per period.

*Proved or computed.* Nothing that is only computed is claimed as proved. The verdicts rest on proofs.

## 7. Use as Appendix B

B1a, B1b, B2, B3, B4, B5, B6, B7 each have (a) "Used in", (b) "Verdict", (c) the argument or the located failure (B1b: proof that z_bar is multivalued unless O-hat is a disc; B3: where the argument breaks, and the counterexample). B.R is at the end. The header says who wrote the text and that no human checked it. Remaining edits: COSMETIC 7.

## 8. Outside my part

I also re-derived the following and found no error: Lemmas B.1-B.5, B.7, (B0.4), (B2.2), (B3.1), the second proof of Lemma 11.3, the proof that z_bar is multivalued, the disc case of A1 and A3, Proposition B.6(a),(b), Proposition B.6'. These parts are not in my brief, and I read them faster than B5-B8.

*Not checked by me:* the correctness of the arguments in [A 8.2-8.3], [A 13.2-13.3, 13.5, 13.7-13.8] (I read them only for uses of A1-A7); the standard theorems quoted from memory; anything under `/workspace/reviews/`, `log.md`, `plan.md`, `scratch/` (closed to me, apart from my two instruction files).

END OF REPORT
