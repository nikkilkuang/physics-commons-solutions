# Round 11, reviewer V: is map.md complete?

Reviewer: Claude Opus 5.6, fresh context. Claim under test: "map.md lists every place in Sections 11-14 where A1-A7 are used".

## PART 1. Blind list

Files opened before this list was saved: /workspace/scratch/prompts/r11_V.txt and /workspace/prior/package/proof.md (Appendix A lines 223-487; Sections 2-6, 7, 9.2, 10; lines 1249-1709). No other file under /workspace was opened.

Line = line of /workspace/prior/package/proof.md. "E" = explicit reference in the text, "s" = silent.
A1r = A1, half on rho_bar. A1z = A1, half on z_bar.

### Section 11.1
| no. | line | repair | why |
|---|---|---|---|
| 1 | 1253 | A4(i) | (11.1) is written in the frame of 2.1, e_1 = grad f/abs(grad f); where grad f = 0 it needs C_S = 1 and any frame (s) |
| 2 | 1257 | A1r | statement of Lemma 11.1(ii), rho_bar <= 4R on B_R, <= rho+4R outside (E) |
| 3 | 1259 | A3 | statement of Lemma 11.1(iii): d rho_bar != 0 on Gamma, also at the points Gamma cap dB_R; order of a zero defined with a conformal coordinate w, also for x_i on dB_R (s) |
| 4 | 1263 | A3 | statement of Lemma 11.1(iv): Z_bar conformal and bijective on {rho_bar > Lambda}, a set that crosses r = R (s) |
| 5 | 1265 | A6 step 2 / A5 step 0 | rho_bar constructed "as in 5.1" by the weak form (energy space); zero conormal derivative in the weak sense (E for 5.1) |
| 6 | 1267 | A1r | "the proof of the first part of Lemma 2.2(ii)" (E) |
| 7 | 1269 | A3 | "as in the proof of Lemma 2.3 (dB_R) w is smooth up to dB_R from both sides and dw != 0" at Gamma cap dB_R (E) |
| 8 | 1269 | A4(ii) (Y1) | regularity of rho_bar on Gamma and at the poles for the Hopf lemma (s) |
| 9 | 1271 | A3 | "Z_bar is a local coordinate, also at dB_R, where q_bar jumps"; the curves z_bar = const cross dB_R (E) |
| 10 | 1271 | A1z (single-valuedness only, not the bound) | conjugate function z_bar on {rho_bar > Lambda}, z_bar = z + O(1/r) (s) |

### Section 11.2
| no. | line | repair | why |
|---|---|---|---|
| 11 | 1274 | A4(ii) (Y1) | Y = rho_bar/b, U = log Y "as before": quotient of two functions that vanish on Gamma (s) |
| 12 | 1276 | A4(i) | "(2.7) holds unchanged": frame where grad f = 0 (E for (2.7)) |
| 13 | 1276 | A4(ii) (Y1), A3 at Gamma cap dB_R | alpha = 0 on Gamma "as in Section 2": alpha = O(rho_bar) needs rho_bar regular up to the axis, also where the axis meets dB_R (s) |
| 14 | 1278 | A2, A3 | statement of Lemma 11.2, the mass formula (2.8) (E) |
| 15 | 1281 | A2 | "including the fluxes at infinity" (E) |
| 16 | 1281 | A3 | "including the fluxes ... at dB_R": the curve dB_R is smooth in the Z_bar plane only if d Z_bar != 0 (E) |
| 17 | 1281 | A4(ii) (Y1) | fluxes at the axis and at the poles; C^1 regularity of rho_bar and U there (E "at the axis", "at the poles") |
| 18 | 1281 | A2 | integrability and (2.9), E finite: the paragraph "Convergence" needs a finite flux at infinity (s) |
| 19 | 1283 | A3 | critical points on dB_R: "as in the proof of Lemma 2.3 (dB_R)", w smooth from both sides, dw != 0; boundedness of the dB_R term (E) |

### Section 11.3
| no. | line | repair | why |
|---|---|---|---|
| 20 | 1288 | A4(i) | Proposition 3.1 "the computation is pointwise": points with grad f = 0 (E) |
| 21 | 1288 | A4(ii) | Proposition 3.1: divergence theorem for 2 div(e^Xi(P(xi)+kappa f xi)) near all components of the axis and all poles (E) |
| 22 | 1288 | A1r | err_R in step (d) of Proposition 3.1 uses Lemma 2.2(ii), rho_bar <= 4R on dB_R (s) |
| 23 | 1289 | A2, A3, A4 | (11.5) itself, through Lemma 11.2 and Proposition 3.1 (E) |
| 24 | 1290 | A1r | "the definition of the coupling uses only rho_bar <= 4R on B_R": Y <= Y_max, (N1)-(N5), for solutions and (for the clamp c(Y)) for every fixed point (E) |
| 25 | 1290 | A5 | fixed-point map: C^{1,alpha}(D_a) bounds for inputs, f not constant on sigma; "regularity at Sigma" with local conformal coordinates of q (E for Section 5) |
| 26 | 1290 | A6 | continuity and compactness of T; "with the continuity in the energy norm given in 5.1" (E) |
| 27 | 1290 | A7 | gradient Hoelder bound up to Sigma and dB_R in {b < e^{-2j_a}} cup {r > R/4}; now with several boundary spheres and closed axis circles (E for 5.5) |
| 28 | 1290 | A5, A6 | the same at the exceptional orbits (slices, 9.2(a)) (s) |
| 29 | 1291 | A1r | Lemma 6.2, (6.4), Lemma 6.3: "they use ... rho_bar <= 4R"; boundary term <= CTMR (E) |
| 30 | 1291 | A4(ii) | proof of Lemma 6.2: (3.6) is multiplied by zeta^2 f Y N and integrated; divergence theorem with Y near the axis and the poles, needs (Y1), (Y2) (s) |
| 31 | 1291 | A4(i) | (3.6), n_1, U_1, zeta_1 in the frame e_1; at grad f = 0 the factor S/W is 0 (s) |
| 32 | 1293 | A1r, A5, A6, A7 | "(f, rho_bar) is a solution of (S1)-(S3)": existence (s) |
| 33 | 1293-1294 | A2, A3, A4, A1r | (11.6) from (11.5) "as in 6.1"; E is subtracted, so E finite is needed (A2) (E) |

### Section 11.4
| no. | line | repair | why |
|---|---|---|---|
| 34 | 1297-1299 | A1z replaced | the proof of Lemma 6.1 uses abs(z_bar) <= 8R; here gradient lines and m(Gamma') <= CR stand in its place, so A1z is not needed (E for Lemma 6.1) |
| 35 | 1299 | A1r | Omega_a in B_{R/4} by (N4), which needs Y <= Y_max (s) |
| 36 | 1299 | A3 | gradient lines cross dB_R: Z_bar must be a local coordinate there (s) |
| 37 | 1299 | A4(ii) (Y1) / A3 | the lines end on Gamma transversally, d m = abs(grad rho_bar) dl on Gamma: C^1 regularity of rho_bar on Gamma, also at Gamma cap dB_R and at the poles (s) |
| 38 | 1301 | A4(ii) | "divergence theorem" for rho_bar on B_{R'}: axis, poles, and the jump of q_bar at dB_R (E) |
| 39 | 1301 | A1r | rho_bar <= 8R for r <= 4R, used in Caccioppoli (E) |

### Section 11.5
| no. | line | repair | why |
|---|---|---|---|
| 40 | 1307 | A1r, A5-A7 | Proposition 11.4 is about solutions, and uses Lemma 6.3 (s) |
| 41 | 1312-1313 | A4(i) | (11.7) "as in the proof of Lemma 6.4": (2.7), f_1 = S/N, coarea (s) |
| 42 | 1316 | A3 | {rho_bar > Lambda} = {rho > Lambda} by Lemma 11.1(iv) (E) |
| 43 | 1318-1319 | A5 step 0 / A4(ii) | weak form of the rho_bar equation tested with zeta~^2 theta_0 rho_bar up to sigma, at the poles and across dB_R (s) |
| 44 | 1328-1329 | A4(i), A4(ii) | (3.6) on O with e_1; divergence theorem with F_1 theta_j/b; rho_bar C^1 up to sigma (s) |
| 45 | 1332-1338 | A4(i) | indices 1, 2 at grad f = 0; "(S = 0 almost everywhere on {f = T} minus Sigma)" (s) |
| 46 | 1337-1340 | A2 | E and A_ax finite, energy bounds 2 pi int rho_bar U_1^2/C_S <= E (s) |
| 47 | 1346 | A5-A7 | X_j finite "for the given solution": S bounded on B_R (s) |
| 48 | 1348-1350 | A4(ii) | Stokes' theorem with Theta = (rho_bar - delta'')^+ up to sigma; Theta = 0 at the poles (E "Stokes' theorem") |
| 49 | 1352-1353 | A4(i) | f_1^2/C_S in the frame (s) |

### Section 11.6
| no. | line | repair | why |
|---|---|---|---|
| 50 | 1363 | A1r, A5, A6, A7 | "the solutions of (S1)-(S3)": existence for the chosen parameters (E) |
| 51 | 1376-1380 | A1r, A4(ii) | (11.13): Lemma 6.2(i); R'' in (4R,5R) "as in the proof of Lemma 11.3", which needs rho_bar <= rho + 4R <= CR out to 6R (E) |
| 52 | 1380 | A4(ii) / A5 step 0 | test function min(rho_bar, 2L') on B_{R''}: integration by parts at the axis, sigma, poles and across dB_R (s) |
| 53 | 1382 | A1r | err_R <= CR^{3-2 theta} (step (d) of Proposition 3.1), and the factor in (6.4), both from rho_bar <= 4R (s) |
| 54 | 1384 | A1r | crude bound max_sigma rho_bar <= CR; err_{eps_1} via Lemma 6.2(ii); gamma_0 depends on Y_max (E) |
| 55 | 1384, 1386-1388 | A2 | absorption of C h E and E/2 on the right needs E finite, (2.9) (s) |
| 56 | 1386 | A1r, A2, A3, A4 | (11.6) and (6.4) used (E) |
| 57 | 1390 | A2, A3, A4 | (b) "follows from (11.5)" (E) |
| 58 | 1390 | A1r, A4(ii) | (c) through (11.13) and Lemma 6.2(i) (E) |
| 59 | 1367 | A1r | a_n in [1/2,1] uses (N1)-(N5), i.e. Y <= Y_max (s) |

### Section 12
| no. | line | repair | why |
|---|---|---|---|
| 60 | 1397 | A1r, A5-A7 | "for a fixed solution" (s) |
| 61 | 1399 | A5 step 0; A3 | rho_bar is harmonic on the double "since its conormal derivative on sigma vanishes" (weak form, even reflection); conformal structure of q_bar at the poles and at dB_R (s) |
| 62 | 1402 | A2 / F3 | normalization K_e/(rho_bar o pi) -> 1 at the ends: expansion of rho_bar at infinity (s) |
| 63 | 1429 | A3 | critical points of rho_bar, including those on dB_R and the absence of zeros on Gamma, with the order k_x of Lemma 11.1(iii) (s) |
| 64 | 1420 | A2 | Proposition 12.2(b) is applied to U with finite E, i.e. (2.9) (s) |
| 65 | 1472-1481 | A2 | Psi' in W: grad U' in L^2 and in L^6, needs E finite (s) |
| 66 | 1479-1481 | A4(ii) (Y1) | U regular enough at the axis; axis values of chi', psi', v' along Gamma, also at Gamma cap dB_R (s) |

### Section 13
No use of A1-A7: maps on R^3 only (line 1485); the integrations by parts at the axis (lines 1431 is Section 12; 1588, 1634) are done in the text.

### Section 14
| no. | line | repair | why |
|---|---|---|---|
| 67 | 1670 | A1r, A5-A7 | "consider the solutions of Proposition 11.5" (E) |
| 68 | 1670-1671 | A2, A3, A4 | (14.1) from Proposition 11.5(b), hence from (11.5) (E) |
| 69 | 1672-1673 | A2 | (14.2): energies bounded, L^6 bounds from Propositions 11.5(a), 12.4(c) (E) |
| 70 | 1691-1693 | A1r | Proposition 11.5(c), hence (11.13) (E) |
| 71 | 1697 | A1r | "By (N5)": property of the coupling that needs Y <= Y_max; lambda_ax, lambda_r (E) |

Number of entries: 71.

Time of saving (date -u): Tue Dec 29 12:04:27 UTC 2026. The list above is not changed after this time.

## PART 2. Comparison with /workspace/section11/map.md and carryover.md

Method. Every entry of Part 1 was looked up in map.md. For every missing one I read the matching section of carryover.md (B0-B8 read once completely, B.R (a), (b) read quickly). Independently, a script extracted all 106 lines of 1249-1709 with an explicit reference to Sections 1-7 or their formulas, to 4R/8R, to dB_R, to a divergence theorem, test function, conormal derivative, frame or solution, and compared them with the lines named in map.md (/tmp/refV_round11/refs.txt).

### (a) Places of my list that are missing in map.md

**GAP: none.** For every missing place carryover.md contains the argument.

**MINOR (3): real uses that neither map.md nor a "Used in" paragraph of carryover.md names. Each is covered.**

| | line (my no.) | repair | what is used | where carryover.md covers it |
|---|---|---|---|---|
| M1 | 1311-1313, (11.7), "as in the proof of Lemma 6.4" (41) | A4(i); A4(ii) (Y1) | (2.7) and f_1 = S/N at points with grad f = 0; the function u is Lipschitz on M only if U = log Y is, up to Gamma and across dB_R. map.md takes "a function that is Lipschitz on M" (row for l. 1316) as given | B4(i): (2.7) as identity of densities, any frame where C_S = 1; Lemma B.7 (Y smooth and positive on the closed B_R, same from outside at r = R) and "The other uses" |
| M2 | 1318-1322, second half of (11.8) (43) | A5, Step 0 (weak form with test functions that are free on sigma; in Part I it comes from (F1)) | the equation of rho_bar tested with zeta~^2 theta_0(rho_bar) rho_bar, up to sigma, at the poles, at the e_l and across dB_R | (B0.3), which is the definition of rho_bar and allows every such test function; rho_bar = bY is Lipschitz (B4) |
| M3 | 1380, "with the test function min(rho_bar, 2L') on B_{R''}" (52) | A5, Step 0 / A4(ii) | integration by parts over B_{R''}, which contains sigma, all poles, Gamma and dB_R. map.md names l. 1380 three times, but for the bound 4R, for zeta_1 and for the cut-off, not for this identity | (B0.3) with chi(r) min(rho_bar, 2L') and chi -> 1 on B_{R''}; the same limit is carried out in B2, "A second proof of Lemma 11.1(ii)", for chi rho_bar |

(For fairness: B8, "The boundary term", says in general that Proposition 11.4 uses "the frame, Stokes' theorem and the regularity of rho_bar up to sigma". This includes M1 and M2 in substance, without naming (11.7) or (11.8). B8 also mentions Caccioppoli's inequality for (11.13), but not the identity in M3.)

**COSMETIC (10): named in carryover.md or a mere consequence, but no line in map.md.**

| | line (my no.) | repair | remark |
|---|---|---|---|
| C1 | 1253, (11.1); 1276, "(2.7) holds unchanged" (1, 12) | A4(i) | both are named in B4(i), not in map.md |
| C2 | 1265, "as in 5.1", and rho_bar > 0 by the strong maximum principle (5) | A5 Step 0, A6 Step 2, remark on A1 | B0 (B0.3), Lemma B.2, end of B6 (completeness of H) |
| C3 | 1269, regularity at the poles for the Hopf lemma; 1274, definition of Y and U (8, 11) | A4(ii) (Y1) | 1269 is named only in Table 2 of map.md ("regularity at the poles"), without a row in Table 1; Lemmas B.3(a), B.7 |
| C4 | 1346, X_j finite "for the given solution" (47) | A5-A7 through Theorem 4.1 | named in B8, last sentence on 11.5 |
| C5 | 1352-1353, f_1^2/C_S in the bound of D (49) | A4(i) | map.md names the lines only for N <= 3M; covered by the sentence on (11.1) in B4(i) |
| C6 | 1382, err_R and the factor in (6.4) when R_1, R_3 are chosen (53) | A1, first half | named in the first table of B8 |
| C7 | 1384, first absorption (E/2 in the crude bound E <= C(1+R)) (55) | A2, (2.9) | map.md gives only l. 1386-1390 for the absorption in 11.6; B2 also names only "absorption of C h E". The argument (E finite) is the same |
| C8 | 1399, "harmonic on O_d, since its conormal derivative vanishes" (61) | A5 Step 0 | map.md names the line only for A3; Lemma B.1 (h real on sigma) and B3, item 6 |
| C9 | 1293, 1363, 1397, 1670, existence of the solutions (32, 50, 60, 67) | A1, A5-A7 through Theorem 4.1 | consequence of l. 1290. map.md lists consequences ("cons.") for A1 and A2 but not for A5-A7 |
| C11 | 1311-1312, "u = 0 near infinity"; 1481, U' tends to 0 at infinity (not in my list either; found in Part 2) | A2, the step "(A2.1) holds" | U -> 0 uniformly up to the axis needs rho_bar = rho h with h -> 1; it is in B0 (rho_bar - rho = O(rho/r^2)) and B2 (h - 1 = O(r^-2)). An ingredient of A2, not its statement |

Entries of my list that are named in map.md, directly or as the statement that belongs to a named proof line: 2-4, 6, 7, 9, 13-17, 19-31, 33-40, 42, 44-46, 48, 51, 54, 56-58, 63-66; 68-70 through the last row of Table 2. Entry 18 (l. 1281) is the place where (2.9) is proved, not a use of it; it is treated at the end of B2.

### (b) Places of map.md that are missing in my list, and entries of mine that are wrong

In all these cases map.md is right.

* l. 1271, "for large s' the level set is contained in {r > R}": boundedness of rho_bar on B_R. I missed it.
* l. 1332-1333, 1352-1353, 1380: N <= 3M, i.e. A1 first half. I had only the general entry "Lemma 6.3" (40).
* l. 1252: (N2), (N4) for the conditions of 2.3 on N. Missed.
* l. 1290, (S3): E' <= E finite, (4.5). Missed; "harmless" is right, because zeta_a has compact support in D_a.
* l. 1290, "Y is smooth and positive" at the zeros of d rho_bar: A4(ii). Missed.
* l. 1299: U absolutely continuous on almost every gradient line. I had only the regularity of rho_bar (36, 37).
* l. 1599: (F5), whose proof (l. 1086) uses the flux argument of Lemma 2.3. My sentence "Section 13: no use of A1-A7" overlooked this reference. No general orbit surface occurs there, so "harmless" is right.
* My entries 59 (a_n in [1/2,1]) and 71 ((N5) in 14.2) are wrong. (N3), (N5), N >= delta and "Y > delta where w > 0" follow from (4.3) for every Y > 0, as map.md says. I derived this again and tested it with 3000 random samples, Y up to 10^6, without a bound Y_max: no violation (/tmp/refV_round11/check_coupling_v.py). (A first version of this test reported a violation; the cause was its own numerical integration, wrong interval for M < Y < 2M and too coarse otherwise.)
* My entries 10 (z_bar single-valued on {rho_bar > Lambda}) and 62 (l. 1402) are not uses of A1 or A2: no bound of z_bar is used, and only rho_bar - rho -> 0 from Lemma 11.1(i).

### (c) Line numbers and repairs in map.md

All line numbers named in Table 1 were compared with proof.md: no wrong number. ((11.5) and (11.6) are displayed in l. 1289 and 1294; map.md gives the lines of the sentences, 1288 and 1293.) No wrong repair.

**COSMETIC (1):** C10. Row "(2.9)": "used in 11.4" has no line number, and Lemma 11.3 does not need E finite (for E = infinity its statement is trivial). The place in question is l. 1384, see C7.

### Counts

GAP 0, MINOR 3 (M1-M3), COSMETIC 11 (C1-C11).

### What I did not check

* The proofs in carryover.md. I read B0-B8 once, only to decide whether an argument for a missing place is there; I did not verify them, and I did not check Propositions B.6 and B.6'.
* The scripts in section11/checks; I did not run them.
* Sections 13.2-13.8 were read for references to Sections 2-7 only, not for correctness.
* Whether the verdicts in the last column of map.md ("verbatim", "with changes") are right, except where (b) says so.
* Uses of A8 and A9, and the statements of map.md on Part I (for the bound of z_bar only a text search for 8R and abs(z_bar): apart from Lemma 2.2 it occurs in l. 915-917 only).
* Part 1 was made in one pass between 12:02:25 and 12:04:27 UTC. My own misses in (b), and C11, show that this blind list is not complete either. So a place that both lists overlook is possible.

### Verdict

Claim: "map.md lists every place in Sections 11-14 where A1-A7 are used".

**NOT REFUTED BUT INCOMPLETE.** Three real uses (M1-M3) and some consequences are not named, but every one of them is covered by an argument in carryover.md. I found no place that needs an argument which carryover.md does not contain.

END OF REPORT
