# Round 6, reviewer M: the passages changed after the last complete review

Fresh context. Work done on 2026-12-29 from 08:53 UTC; first version of this report 09:12, this corrected version 09:20 (`date -u`). Scratch: `/tmp/refM_round6`.
Versions judged (md5): carryover.md 15c26e3c, short_version.md fd91ae5c, README.md 5cd40f0a, map.md 98afc4d3 (the same at 08:53 and at 09:09). All findings and line numbers refer to these versions. At 09:14 the first three files and the headers of seven scripts were changed in reply to the first version of this report; see "After the first version" below.
"[A] l. n" = line n of `prior/package/proof.md`; "c. l. n" = line n of `carryover.md`; "R. l. n" = line n of `README.md`.

**Corrections to the first version of this report** (found when I compared it with my records and with the files; no class and no verdict changes):
- (f) said that H is the only letter taken from [A] that has two meanings there. This was wrong: D, h, w and m also have several.
- (g) said "all 24 line numbers". There are 18 different ones.
- Finding 1 named only l. 9 of [A]. l. 11 is of the same kind.
- The end of the working time (09:14) was not taken from `date -u`. Two items under "Remarks on the rules" and "Not checked" were missing.

## Result

**FATAL 0, GAP 0, MINOR 1, COSMETIC 5.** No verdict is refuted. Every changed mathematical statement is true, proved in the text, and consistent with the other files.

| No. | Class | Place | Finding | State of the files at 09:18 |
|---|---|---|---|---|
| 1 | MINOR | R. l. 32 | [A] l. 9 and l. 11 are not named; l. 9 becomes false when Appendix B is added | l. 9 is named; **l. 11 is still missing** |
| 2 | COSMETIC | header, c. l. 3 | two of the three examples of letters "not defined in [A]" are defined in [A] | corrected |
| 3 | COSMETIC | c. l. 215 | "a program of a third reviewer": the second one was deleted | corrected |
| 4 | COSMETIC | R. l. 38 | "numpy starts one thread per core of the host": here it is 64, or 127 with scipy, on 96 cores | corrected |
| 5 | COSMETIC | R. l. 51, 53 | number of processes is missing for `cross_interface.py`; old times in the headers of scripts | corrected |
| 6 | COSMETIC | R. l. 10, short version l. 19 | "for every large R" without the choice of the coordinates that B.6(a) makes | corrected |

## What was changed (word diff old/new) and what I found

carryover.md: header (c. l. 3); proof of (B0.1) (l. 35); B1b, "not a disc" (l. 109); B2, removal of a path (l. 141); Proposition B.6(a) (l. 184); end of Step 1 (l. 192); *Checks*, one sentence deleted (l. 215); B.6', part (b) (l. 229).
short_version.md: paragraph A3 (l. 19). README.md: row A3 (l. 10), last sentence of l. 32, l. 38, times and two remarks in the table of commands. Nothing else differs. No old version of map.md was supplied; I took it as unchanged and read it only for consistency.

## (a) Proposition B.6(a): "for every sufficiently large R there is f"

Order of the choices, as I find it in Steps 1-5:

| Object | Chosen in | Depends on | On R? |
|---|---|---|---|
| data, Z_old, rho_bar_0 (belongs to f = 0, i.e. to q), x_1 | hypothesis | data | no. rho_bar_0 is the same function for the new coordinates, because Re Z - Re Z_old -> 0 |
| Omega | Step 1 | O, x_1, sigma, e_l, Gamma | no |
| a, b, Z = rho + iz (Riemann map of the double of Omega) | Step 1 | Omega, Z_old | no |
| R_0 in (a, \|Z(x_1)\|) | Step 1 | a, Z(x_1) | no |
| R > max(4R_0, \|Z\| at the critical points of rho_bar_0 in Omega) | Step 1 | R_0, rho_bar_0; the maximum is over a finite set, Lemma B.3(a) | - |
| p, s | Step 2 | R_0, R | yes, chosen after R |
| f_n, q_bar_n, rho_bar_n | Step 2 | p, s, n | yes |
| Upsilon_n, c_n, k_n; limits for n -> infinity | Step 3 | a, q_bar_n | yes; R is fixed during the limit |
| a' in (a, R_0) | Step 4 | a, R_0 | no |
| "n large", Theta_n, x_(n) | Step 4 | everything above | yes; n is chosen after R |
| t in (0,1), f = t f_n, T = t | Step 5 | n, R | yes |

- Nothing that is fixed before R depends on R. The bounds that contain R (\|k_n\| <= 4R, area <= pi R^2, c_n <= 4R/a, the bound of d_s f_n, no zeros for \|Z\| > sqrt5 R) are uniform in n and in t. Uniformity in R is not needed and not claimed.
- I derived again: (B3.2) with (A_n^{-1})_ss = (q_bar_n)_ss / sqrt(det q_bar_n); the integral over the angle is O(log n / n) for fixed r; the gluing, F = (R/R_0) Z and c = R/R_0; Upsilon_n -> (R_0/R) Z outside; (ii). All of it holds for every R > R_0.
- Step 5: t = 1 needs no separate treatment. If there were no zero on \|Z\| = R for t < 1, the zero of D_1 in the open set {\|Z\| > R} and Hurwitz' theorem would give one for t near 1, against the constant number 0. So t in (0,1) is right.
- f = t f_n satisfies all of (2.5); N = 1 satisfies [A §2.3]; R > 4R_0 is the only condition on R in [A §11.1].
- Consistency. Proposition B.6': it needs N = delta for r >= R/4 and a solution of (3.5); here N = 1 and f oscillates, so there is no conflict. "Where the argument of A3 breaks": f = 0 for r >= R' with R' < R/sqrt5 would exclude the critical point on r = R; f_n is not 0 for r < R, so there is no conflict. The bounds r <= sqrt5 R and r <= sqrt2 R: no conflict. README and short version agree with (a) up to finding 6.
- Numerical test of the new quantifier (mine, with the functions of `check_b6_direct.py`). With coefficients averaged over one oscillation and T = 1, the critical point is outside r = R for R/R_0 = 4.1, 10, 40: at 1.0813R, 1.0745R, 1.0481R for n = 10^4 and at 1.0912R in all three cases for n = 10^8 (limit by Steps 3 and 4: 1.0931R). With the true f_n, R = 8R_0, n = 640: none outside for T = 1 (zero at 0.9765R), one for T = 2 (at 1.0187R).

No finding, except number 6.

## (b) Proposition B.6', part (b), against arXiv:1111.5888

I opened the abstract page and the TeX source. Theorem 1.1 assumes (phi = 0, on \|M\|, \|p\|, \|z\| < delta):

| Hypothesis | In the proof |
|---|---|
| H1 F(M+N) >= F(M) for N >= 0 | F is linear in M with the matrix g^ij - p^i p^j/(c+\|p\|^2); for g = delta its eigenvalues are 1, 1, c/(c+\|p\|^2) > 0, for all p |
| H2 uniform ellipticity | c/(c+\|p\|^2) >= 1/2 for \|p\| <= 1, since c >= 1; \|g_R - delta\| = o(1) |
| H3 0 is a solution | every term without D^2u contains u, or K_R(Du,Du), or d Gamma Du |
| H4 F in C^1 with bounded gradient in all variables (M,p,z,x,t) | this is the new wording "C^1 ... bounded together with their first derivatives"; the old word "Lipschitz" did not give it literally. d_zeta needs d^2 g_R and dK_R: (1.1) gives both (l >= 5). The coefficient of u is d^2 kappa R^2/delta <= 1/delta; it depends on delta, as R_5 may |
| H5 modulus of continuity of D_M F in M | D_M F does not depend on M |

"Solution" means viscosity solution of F[u] - u_t = 0 in B_1 x (-1,0]; a smooth u that does not depend on t is one. Conclusion: \|u\|_{C^2} <= delta on the half cylinder if sup\|u\| <= mu_0(n, lambda, Lambda, K, delta, omega, alpha). This is what the text uses with delta' in place of delta. I also checked: (3.5) times delta R gives F_R; the factors d and d^2; 0 <= u <= 20 eps d in both cases ((8/3)·5 < 20, and 1/20); 4mu + delta'. The attribution of the elliptic case to Savin agrees with the paper. No finding.

## (c) (B0.1), (B0.2)

Derived again by hand and with sympy from the general rotation invariant tensor. Pole: h_tt = a + b t^2, h_tphi = c t^3, h_phiphi = a t^2, Q = a + b t^2 - c^2 t^4/a, Q = beta~^2 at t = 0. Axis: the Gauss lemma removes g_ts and g_tphi; g_sphi and g_phiphi are t^2 times smooth functions of (t^2,s); G = gamma_ss - t^2 gamma_sphi^2/gamma_phiphi, b^2 = t^2 gamma_phiphi, gamma_phiphi(0,s) = 1. The new letters do not collide with gamma, gamma_0, gamma', gamma_n. No finding.

## (d) B1b, "If O-hat is not a disc"

[A §10.3] says that sigma_i is a closed arc whose end points are the poles of Sigma_i, and that Gamma is the fixed point set. Poles are fixed points (tori are excluded by 10.2). So a boundary circle that meets sigma contains a point of Gamma, and otherwise it lies in Gamma u {infinity}. Z_bar is continuous up to Gamma with values in iR, and it tends to infinity at infinity; so each component of the complement contains a point of the connected set iR u {infinity}, which is disjoint from the image. One component, one boundary circle, planar: a disc. The reason is correct and complete, and the reference is right. No finding.

## (e) B2, second proof, last clause

7/5 + (log(49/24))^(1/2) = 2.2448 < 2.25. On {r > R, rho > 0}, rho_bar - rho is harmonic, 0 on the axis, -> 0 at infinity and <= 2.25R on r = R. So rho_bar <= rho + 2.25R. With this clause the second proof covers both inequalities of Lemma 11.1(ii). I also derived the energy identity and both inequalities of (B2.3) again. (B2.1) without (B2.2) is all that is used, so nothing is circular; "nothing else depends on it" is true. No finding.

## (f) Header

I listed every sans serif letter of carryover.md and of [A] with all its lines. The second half of the sentence is true: no auxiliary letter is used beyond its proof and the remarks on it (p, s and c = 1/2 in the *Checks* of B.6 are such remarks). The first half is finding 2. H, P, D, h, w, r and m(Gamma') have their meaning from [A]. Several of them have more than one meaning there: H (Hilbert space in 11.1, half plane in 12.1), D ((11.12); l. 1633; l. 1665), h (small number in 6.6 and 11.4-11.6; flat metric in l. 312; function in l. 1623), w (factor in (4.4); function in l. 1523), m (maximum of rho_bar over B_R in l. 269 and 667; measure in 11.4). In the appendix the cited place or the context shows which one is meant (c. l. 41, 84, 85, 105, 127, 131, 320, 349). I see no letter that can really mislead a reader. "B1a, Remark (1), states it": correct, compared with `prior/maintainer_reply.md`.

## (g) README

- *Commands.* I ran 14 commands in a copy with OPENBLAS_NUM_THREADS=4. Seconds measured, README in brackets: check_constants 17 (17), check_b2_bound 2 (2), check_local 2 (2), check_crossing_value 3 (2), check_f5_flux 3 (3), check_b6_exterior 4 (3), check_large_R 10 (9), check_coupling 14 (14), check_mass_formula_annulus 15 (15), check_b6_direct 58 (1 min), check_b6_harmonics 70 (1 min), check_interface_flux 100 (95), cross_interface B 8 23 (32), --report 1 (1). All results agree with the saved outputs up to run times and last digits. 12 cases of check_disc_case with 3 processes took 48 s, which gives 2.4 min for all cases with 8 processes (2-3 min). Two cases of the list `small.csv` were computed again: identical rows.
- *Thread limit.* 96 visible cores and a limit of 16 are right. I did not repeat the 11 minutes without the limit. See finding 4.
- *Line numbers.* All 18 different line numbers and ranges (l. 114 in R. l. 32; l. 1267 ... 1472 in R. l. 34) point to the sentence that is described, and the four quotations are exact.
- *Random surfaces.* Recomputed from the script and the csv files: 402 different surfaces, 19 seeds with the surface without handle, circle and second component, max\|f\|/factor from 2.49 to 10.43, max\|f\| up to 7.5, 22.8 and 209, 516 of 560 resolved, 3 positive excesses, every entry of the table. All correct. Also 77 different surfaces in the disc test.

## (h) Table "Outcome" and the paragraph after it

Every sentence is still exact. In particular: kappa R^2 <= 1 is the same as eps_1 <= 2T/R^2, since kappa = eps_1/2T ([A §4.1]); the row A3 agrees with the new B.6(a), which is stronger than what the row says; "there are counterexamples" is proved by B.6(a) and (b).

## Findings in detail

1. **MINOR.** R. l. 32 now names [A] l. 114 as a place outside Appendix A that has to change if the text is added to `proof.md`. Two more lines are of the same kind and are not named. [A] l. 9: Part I "adds no mathematics, with one exception: Appendix A at the end of Part I"; this sentence becomes false. [A] l. 11 defines the label "proved": "a written proof is given in Part II (since revision 1, together with the repairs in Appendix A)"; for Section 11 it would have to name Appendix B too. *Fix:* name l. 9 and l. 11. The `README.md` of the package has the same item as l. 114 in its l. 49.
2. **COSMETIC.** c. l. 3: "Sans serif letters that are not defined in [A], for example a, b, c". In [A], sans serif a is defined in Propositions 11.5(b), 12.2(b) and 12.4(b) (l. 1367, 1420, 1474), and b in 8.2 and 13.5 (l. 1105, 1611). q, p, s, t and G also occur in [A] with other meanings. *Fix:* "Sans serif letters are auxiliary and keep their meaning only within one proof and the remarks on it, except H [A §11.1], P (11.4), D (11.12), h [A §11.6], w (4.4), m(Gamma') [A §11.4] and r [A §8.1], which are those of [A]."
3. **COSMETIC.** c. l. 215: after the deletion, "a program of a third reviewer" has no second one before it. *Fix:* "a program of another reviewer".
4. **COSMETIC.** R. l. 38: measured here without the limit: 64 threads after `import numpy`, 127 after numpy and scipy, on 96 visible cores. The advice is right. *Fix:* "numpy and scipy each start up to 64 threads in every process".
5. **COSMETIC.** R. l. 51 and 53: `cross_interface.py` uses 2 processes for A and 4 for B; the other rows say how many. The old row said "16 threads", and this information was lost. The headers of some scripts still have older times (check_disc_case "about 5 min", check_mass_formula_annulus "about 40 s", cross_interface A "seconds").
6. **COSMETIC.** R. l. 10 and short version l. 19 say "for every large R". B.6(a) proves this after a suitable choice of the coordinates in the end and of R_0. *Fix:* add "(in suitable coordinates of the end)". The short form is not false. Sketch: for given coordinates Z_1, let f_n oscillate in the ring between {\|Z\| = R_0} and the curve {\|Z_1\| = R}, with an angular variable that on this curve is the one of the conformal map of the two exteriors. Steps 3-5 then work in the same way. (I checked this only as a sketch.)

## After the first version

I compared the files as they were at 09:18:40 with the versions judged above (carryover.md d94fe2a2, short_version.md 6482940b, README.md f191d621; map.md unchanged).

- c. l. 3, the new sentence on sans serif letters: correct, compared with all occurrences in carryover.md and in [A]. (D_t in Step 5 of B.6(a) and m without argument, the maximum of rho_bar over B_R, are auxiliary; they are defined where they are used.)
- c. l. 215, R. l. 10, short version l. 19: as proposed; correct and consistent with B.6(a).
- R. l. 32: the quotation of [A] l. 9 is exact, and l. 49 of the package's `README.md` is the item that is meant. But "two more lines of `proof.md` would have to change" is one too few, because of l. 11 (finding 1). *Fix:* "three more lines", and add "l. 11 ('together with the repairs in Appendix A')".
- R. l. 38, 51, 53: agree with my measurements and with the scripts.
- Scripts: in check_b6_direct, check_b6_harmonics, check_coupling, check_disc_case, check_mass_formula_annulus, check_wormhole and cross_interface only the header text differs; the code of all scripts is the same as before (compared as syntax trees). The new times agree with the README.
- R. l. 61, a new paragraph "Further examples by a reviewer" (added at 09:18:28): NOT reviewed. It describes scripts in `reviews/`, which I may not read.

## Not checked

The unchanged parts of carryover.md, except where a changed passage uses them (Lemmas B.1-B.3, (B2.1), (B2.2), B.6(b), Steps 1-5, B.6'(a)); the proof of [Wa, Theorem 1.1]; the papers [Ki], Alessandrini-Nesi and Savin, which I did not open; the statement on 11 minutes, and that all commands were run again at 08:23-08:37; the computation of the lists of random surfaces, except two cases; cross_interface A, B and B 16, check_wormhole and the full check_disc_case; statements of the README that refer to `reviews/` and `scratch/`.

Remarks on the rules:
- My first `find` for the file names under /workspace also printed names of files in other directories of `/workspace/scratch/`. I opened none of them.
- Two commands took longer than one minute (check_b6_harmonics 70 s, check_interface_flux 100 s). They ran in the background. At no time were there more than 4 computing processes.
- Network: only arxiv.org (abstract page, PDF and source of 1111.5888).

## Verdicts

- (a) Proposition B.6(a) and Step 1, new form: NOT REFUTED.
- (b) Proposition B.6', part (b), new wording: NOT REFUTED.
- (c) (B0.1), (B0.2): NOT REFUTED.
- (d) B1b, new reason: NOT REFUTED.
- (e) B2, second proof, last clause: NOT REFUTED.
- (f) Header: NOT REFUTED (examples badly chosen, finding 2).
- (g) README: NOT REFUTED BUT INCOMPLETE (finding 1); times, line numbers and the description of the random surfaces are correct.
- (h) Outcome and the paragraph after it: NOT REFUTED.
- Verdicts of the write-up that the changed passages touch (A1 second half, A2, A3): NOT REFUTED.

END OF REPORT
