# Round 11, reviewer U: nine changed passages of carryover.md

2026-12-29, 12:02–12:12 UTC (`date -u`). Fresh context. Read: carryover.md (B0–B4, B6 in part, B8, B9, B.R), proof.md Sections 1, 2.1–2.4, 3, 4, 5.1–5.5, 6, 9.2(a), 10.3, 11, Appendix A0, A1, A8; README.md; short_version.md. Own scripts in /tmp/refU_round11 (`coupling2.py`, `crude.py`). [A] = Part II of proof.md.

**Result: FATAL 0, GAP 0, MINOR 1, COSMETIC 4.** I could not refute any of the nine passages.

## Findings

**U1 (MINOR), passage 1, B1a, Remark (2).** The trivial case m' = 0 is missing, and the claim "needs neither Lemma B.2" is therefore not quite covered by the text. Step 1 asserts more than "the maximum is attained on r = R": it asserts theta_* in (0, pi). This needs m > 0. The proof of Lemma 11.1(ii) says "and it is positive" before Step 1; the only source for that in the text is Lemma B.2 (rho_bar > 0 on O_{>0}), i.e. the lemma that the remark wants to avoid. The remark itself only has m' >= 0. Harmless: if m' = 0, the remark gives rho_bar <= 0 on B_R and there is nothing to prove. *Fix:* after "rho_bar <= m' on B_R" add "If m' = 0, nothing is left to prove; if m' > 0, the maximum is attained at a point of r = R off the axis."

**U2 (COSMETIC), passage 4, B8, "Not listed are the constants whose value no repair changes: …".** Read literally this contradicts the second table, which does list eight rows whose entry is "unchanged" (eps_2^0, A_0, t_*, Phi_0; C_12; T_0, C_13, C_14; R_*; factor in (6.4); C_10; gamma_0; constant in Lemma 6.2(ii)). *Fix:* "Not listed are the following constants, on which the repairs have no influence: …".

**U3 (COSMETIC), passage 5, second table, row eps_2^0 ("Y <= Y_max and gamma >= gamma_0, which give the coupling properties (N1), (N2), (N4)").** Looser than B1a, "Used in". Two of the facts that the proof of Lemma 6.3 takes from (N1) and (N4), N >= delta in (6.6) and Y > delta where w > 0 in the U_1- and lambda_ax-terms before (6.5), follow from (4.3) alone. The bound of rho_bar is needed for N <= 3M in (6.7) and for "w > 0 only if E' < 2E_1". B1a says this correctly; there is no contradiction, because the bound does give all of (N1), (N2), (N4). *Fix (optional):* add "(B1a says which parts need the bound)".

**U4 (COSMETIC), passage 6, second table, crude bound.** The three conditions are the right ones, but they are complete only for solutions whose other parameters satisfy the first table: "small h" stands for err_R <= h and for the bound of the factor in (6.4), and gamma >= gamma_0(M, delta, R, j_a) is used (N <= 3M in Lemma 6.2, (N4) in Lemma 11.3). Absorbing E/2 uses E < infinity (B2). *Fix (optional):* "The bound holds for the solutions with parameters as in the first table, if h is small, …".

**U5 (COSMETIC), passage 9, last sentence.** "So the order … is not affected" is drawn from B2–B4 only. It also needs that B1 gives only pi R and an absolute constant, and that the constants of B5–B7 are not used in 11.4–11.6. Both are in the table. *Fix:* "B2–B7 produce no constant that [A §11.6] uses, except R_5 if one wants it".

## Passage by passage

**1. Remark (2).** *Test function.* phi = (rho_bar − m')^+ on B_R, 0 outside. rho_bar is continuous (Lemma B.1, whose proof does not use B.2), rho_bar <= m' on r = R, so phi is continuous across r = R. rho_bar = chi_c rho + u' has finite Dirichlet integral on B_R, so phi is in W^{1,2} on both sides with equal traces, hence phi is in H (B.R (b6)). On Gamma rho_bar = 0 and m' >= 0, so phi = 0; m' >= 0 holds because r = R contains two points of the axis, not even rho_bar >= 0 is needed. phi is free on sigma, as (B0.3) allows, and its support is bounded. So the extension is admissible, and (B0.3) gives int |d phi|^2 = 0. *Conclusion.* phi is constant on the connected set O ∩ B_R and 0 on r = R, so phi = 0. (B6 does prove the connectedness. One could also use that O is connected, since phi has zero gradient on all of O.) *Positivity of m'* is not needed for the test function; it is needed only for theta_* in (0, pi), see U1. *Step 3.* p lies on r = R off the axis, so it is not on Gamma or sigma and not an e_l; Lemma B.1 gives rho_bar = Re h(w) near p for the measurable structure; a local maximum makes h constant near 0, so rho_bar = m near p; but rho_bar <= Phi < m outside B_R near p. Correct. I recomputed d_r w_2 = −2m/(pi R sin theta) at r = R. *Independence.* Lemma B.2 and the connectedness of O_{>0} are not used (with U1). *Remark (1)* is correct with "The argument given here also needs": all four items are used by the argument through Lemmas B.1 and B.2, and the new wording leaves room for Remark (2).

**2. Outcome, row A3.** Agrees with Proposition B.6(a) ("one can choose the coordinates (rho, z) in the end and R_0 such that for every sufficiently large R there is a function f as in (2.5) for which, with N = 1, …") and with Step 1, where a new Z is constructed on a neighbourhood Omega of infinity that contains x_1. The normalization at infinity fixes a and b; rho/rho_old and dZ/dZ_old are 1 + O(r^-2), so the new coordinates are admissible in [A §1.2, §10.3]. f = t f_n satisfies (2.5) with T = t. The clause does not mention that R_0 is chosen too and that R is large; README and short version say the latter. No conflict.

**3. B4, last bracket.** (11.10): the boundary term on a small circle around e_l is the integral of F_1 theta_j (S/W) <e_1, n> over it, bounded by sqrt(c) times its q-length 2 pi eps/p_l (1 + o(1)). (S/W) e_1 = N grad f/W is smooth on the slice and even vanishes at e_l. The area integrands are bounded: b = |eta| > 0 at an exceptional orbit, and b, f, N, rho_bar are smooth on the slice (Lemma B.7), so b_1/b, rho_bar_1, n_1, S, C_S/W are bounded. (11.12): the boundary term is the integral of F_1 W_sigma dTheta, with |dTheta| <= |d rho_bar|_q bounded on the slice; besides, the collar that carries W_sigma can be chosen without any e_l. Correct.

**4. B8, "Not listed …".** Checked one by one. [A §1.5]: (a), (b), (d) by [A §10.3] ("clear"), c_I by [A §9.2(a)] (proved there for every connected M that is a compact set and one end): data. (3.8), err_eps1: from |mu^eps − mu| + |J^eps − J| <= C eps_1 on supp chi_Sigma: data. |grad lambda_r|: chi_0' <= 2 and |grad log r| <= C/r: data. Lemma 6.2(i): f <= T, N <= 3M, 1/W <= sqrt(c)/C_S, (4.4), and R_3 >= R_* for the lambda_r- and K-terms: C absolute, and B1a enters only through N <= 3M. (11.8): Sobolev on {rho > Lambda} with the reflection rho -> Lambda^2/rho (I recomputed that it at most doubles the integral) and Caccioppoli: absolute. (11.12): C is the integral of H^+ over sigma: data; the constants in the bound of D are in C_14, which is listed. True as stated; wording U2.

**5. Rows eps_2 and eps_2^0.** Correct; see U3. (N2) is used in Lemma 6.3 only through (N4). delta, 3M and 2E_1 contain no R, j_a, gamma. Own test (`coupling2.py`, 7200 evaluations of (4.3) with random delta, M, R, j_a, gamma >= gamma_0): for Y <= 2 Y_max no violation of (N1), (N2), (N4); for larger Y, N <= 3M fails 1152 times and "N = delta for lambda >= lambda_1" 45 times, while N >= delta, Y > delta where w > 0, w in [0, 2], g in (0, 1] and (N5) never fail. This is the division stated in B1a.

**6. Crude bound.** Own derivation. Let c_1 = 4 pi times the integral of H^+ over sigma. (11.6) gives E <= 16 pi m^+ + 5A_ax + 5A_r + 4c_1 R + err_R + err_eps1. By the choice of R_1, R_3: err_R <= h and, from (6.4), A_r <= h(1 + E + A_ax). By Lemma 11.3 (absolute constant c_a), A_ax <= 1 + E/40 if j_a >= max(c_a lambda_1^2 R, (40 c_a)^{1/2} lambda_1); this is a condition j_a >= j_a(R, lambda_1). By Lemma 6.2(ii), err_eps1 <= (1 + E + A_ax)/40 if eps_1 <= eps_1(R, T, M); the constant of (ii) contains no j_a, gamma, eps_1. The coefficient of E on the right is at most 0.151 + 5.13 h <= 1/2 for h <= 0.068. Since E < infinity, E <= 2[16 pi m^+ + 4c_1 R + const] <= C(1 + R), with C depending on the data only. So the row is correct, the three conditions are those of [A §6.6], and the choice of j_a is not circular. (`crude.py` tests this arithmetic on random parameters.) For small h the second condition on eps_1 in the first table implies the first one, since both bound eps_1 times the same constant; this is harmless.

**7. "The hypothesis A_ax <= 1".** Correct. Lemma 6.3 ("Assume A_ax <= 1") and Proposition 11.4 ("if A_ax <= 1 and …") are the two places. Lemma 11.3 uses (N4), rho_bar <= 8R for r <= 4R and Caccioppoli (second proof: Lemma B.4); the crude bound uses the ingredients of item 6; (6.4) rests on Lemma 6.2(i). None of them uses Lemma 6.3 or Proposition 11.4. The other half of the argument, that eps_2^0 and T_0 do not depend on j_a, is in the table and in the paragraph before. A_ax <= h <= n^-3 <= 1.

**8. Row gamma_0.** Correct. [A §4.2]: (4 gamma Y_max/M)^{1/gamma} <= 5/4 and gamma_0 >= 10; Theorem 4.1 writes gamma_0(M, delta, R, j_a). On D_a, b >= e^{−2j_a}/2 and rho_bar <= 4R give Y <= 8R e^{2j_a} = Y_max. Sections 5.1–5.5 put no further condition on gamma (gamma a < 1/2 holds always, (5.1)).

**9. Last sentence.** Correct; see U5. I followed the whole chain: delta, M; eps_2^0(delta, M); h; T_0(delta, M, C_12, h); R_*(T, M, delta, eps_2) and C_10(T, M, n); R_1, R_3, R (and R_5(data, delta, T), if wanted); j_a(R, lambda_1, h, tube); gamma_0(M, delta, R, j_a); eps_1(R, T, M, h) (and 2T/R^2, if wanted). Every entry depends only on earlier ones.

**Contradictions with other text.** None in carryover.md, README.md or short_version.md, apart from the wording U2. In particular: Outcome row A1 and the short version ("by Lemma B.2") describe the main proof, Remark (2) an alternative; README and short version state the same restriction on coordinates in A3 as passage 2; the README line on `check_coupling.py` agrees with passage 5; "No constant that [A §11.6] needs to be uniform changes" (Outcome) agrees with passages 6, 8, 9. The README sentence that Remark (2) is due to a reviewer cannot be checked by me, because I was not to read reviews/.

## Verdict per passage

1. NOT REFUTED BUT INCOMPLETE (only the trivial case m' = 0 is missing, U1)
2. NOT REFUTED
3. NOT REFUTED
4. NOT REFUTED (wording U2)
5. NOT REFUTED (wording U3)
6. NOT REFUTED (wording U4)
7. NOT REFUTED
8. NOT REFUTED
9. NOT REFUTED (wording U5)

## What I did not check

The proofs of Lemmas B.1, B.5, B.7, of Proposition B.6 beyond its statement and Step 1, and of Proposition B.6′; I used Lemmas B.1 and B.7 as given. B5 and B7, and B6 except for the connectedness of O ∩ B_R. The proofs in proof.md beyond what the named constants need; in particular I took (11.9), (11.13) and Lemma 11.3 as printed. The sources in B.R. The scripts in section11/checks (none was run) and section11/map.md. My two scripts test arithmetic only; they prove nothing. I did not read reviews/, log.md, plan.md or scratch/ (except the instruction file); one command printed the number of entries in reviews/ (52), without names.

END OF REPORT
