# Review 9 of solution_reviewed_v7.md (final version)

The reviewer is an AI agent with a fresh context, not a human referee.

Reviewed: `reviews/solution_reviewed_v7.md` (821 lines), `reviews/README_reviewed_v7.md`, `code/INDEX.md`. Line numbers refer to `solution_reviewed_v7.md` unless another file is named. Start 09:03 UTC, end 09:32 UTC, 2026-12-31 (times from `date -u`). No earlier report, log, plan or status file was opened. Own programs: `reviews/scratch_final9/`.

## Verdicts

| item | verdict |
|---|---|
| 1. Theorem A(a) with the finite set E(S), and what it rests on | PASS |
| 2. Theorem A(b) with the assumption on R | PASS |
| 3. Proposition 7.7, Lemma 7.6, Remarks (1)-(3) | PASS |
| 4. Scope sentences | PASS WITH FIXES (two sentences say more than is proved, W1 and W2; the rest is optional) |
| 5. First-time reader | PASS WITH FIXES (missing pointers and notation, no logical gap) |

I found no mathematical error in items 1-3. This means: every step listed under "What I re-derived" was checked and holds. It does not cover the parts listed under "Not checked".

## Findings (most serious first)

**W1. Section 9, line 740, first sentence: more than is proved.** "The mechanism of [WY] (small perturbations of concentric balls with non-resonant radii, large contrast) does not produce a third domain." For balls whose radii r all have (lambda, r) in E(S) this is not proved; lines 751-752 list exactly these cases as open. The heading "under the stated hypotheses" does not repair it, because this sentence states no exclusion; the correct version comes only two sentences later.
*Fix:* add "apart from the finitely many excluded pairs (lambda, r) in E(S) for each range of radii".

**W2. Table 0.3, line 57, item (iii): the parenthesis is too wide.** "except for the cases settled in Theorem A(b) (all three radii regular)". Three regular radii close to a matched triple with largest radius > 51 are NOT settled by A(b): its assumption on R excludes them, and line 752 lists them as open. A reader of the table concludes the opposite.
*Fix:* "(all three radii regular and not close to a matched triple with largest radius > 51)".

**W3. Lines 751-752 are correct, but they rest on the proof and not on the statement of Theorem A(a).** Theorem A(a) says nothing at all about a pair (lambda, r) in E(S). Lines 751-752 say more precisely which configurations stay open there (two domains near one sphere that violates (I_s), the third with the same static fields; or a matched triple > 51). This does follow from Section 7.2 (Lemmas 7.1, 7.2, 3.3), but no sentence says so. Table 0.3 (iii) and line 37 describe a larger open set, so the three descriptions look inconsistent.
*Fix:* one sentence at the end of the proof in 7.2: "For (lambda, r) in E(S) the proof shows that only the following configurations remain: ...", and a reference to it in line 751.

**W4. Remark after Lemma 3.5, line 292 (optional; the text is not wrong).** The "27 for d=2" are solutions of (3.7), which is only necessary for a violation of (I_s). For d=3 it is also sufficient (take kappa = Y_NN). For d=2 and N >= 2 a further condition is needed (row N-1: k^+_{N-1} = 0, unless g_{N-2} = 0). Numerically (I_s) is violated for all 27 solutions if d=3, but only for the 7 solutions with N=0 if d=2 (smallest singular value < 1e-12 for these 7, > 0.5 for the other 20; `g_violations.py`). The name `list_exceptional_pairs.py` suggests 27 exceptional pairs for d=2.
*Fix:* add "(for d=2 only the 7 solutions with N=0 violate (I_s))".

**W5. `code/check_exceptional.py`, line 1: outdated comment.** "Remark 3.5: ... only finitely many lambda in a compact subset of (0,oo)". It is now Lemma 3.5, and it holds for all lambda > 0.

**W6. Line 623 (minor).** "for all lambda outside a finite set": add "(depending on S)", as in lines 742 and README line 9.

**First-time reader (item 5):**
- R1. Line 55 uses "matched triples" and z_16 without pointer; they are defined in lines 125 and 406.
- R2. Lines 22-23: only "non-resonant" is defined; "resonant" is used without definition, and its meaning is not explained (the README has a good half-sentence in its Theorem A item; copy it).
- R3. Line 23 describes (I_s) with "the two static exterior fields of B_s". In E(S)(i), line 30, s may be resonant; then the fields meant are those shared with B_r. Section 3.3 also requires b_1(s) != 0, which is proved only in line 564. Add in line 30: "(b_1(s) != 0 holds automatically, Section 7.2)".
- R4. Lines 42-44: tau is not explained in Theorem B. Units: line 20 says that statements about D refer to the scaled domain; Theorem B uses this convention, but Theorem A writes k sqrt(q) D explicitly. Say in Theorem B that scaled units are meant.
- R5. Line 241: the superscript + (trace from outside) is not defined, neither here nor in Section 1.2, where it is first used. Line 244: (kappa, Y) is not defined (L^2(S^{d-1}) inner product).
- R6. Line 571: "are C^{2,alpha}-small graphs over |x|=s" is stated without reason; the reason is in line 491. Add "(as in Section 6)".
- R7. Line 569: P may have lambda=1 for all pairs, but "the uniform version stated after Theorem A" (line 39) requires lambda != 1. Harmless; write the claim for P out in one sentence.
- R8. Section 7.6: C is both a constant and the static parameter in (A,C) (lines 650, 674).

## What I re-derived, and how

**Item 1.**
- *Compatible radii:* c_0, c_1 are determined by (lambda, s) if b_1(s) != 0, for both d; A(r) != 0 for non-resonant r if d=3; hence b_1(s) != 0 for every s compatible with (A(r),C(r)). So (I_s) is used only where it is defined: definition of "regular", E(S)(i), Lemmas 3.3-3.5, Section 6.1 (large q), Section 7.2, Step 6 of 7.6.
- *(3.4):* by hand (including the constants -(n+p) and n), and by quadrature on the sphere for non-zonal harmonics, d=3, also at a radius with mu_2(s)=0 and at one with b_3(s)=0: error below 1e-12 (`a_forms34.py`).
- *Lemma 3.3:* identity (3.5), main term and error, (RN) with interpolation and duality, (3.6), both choices of w, the limit kappa_*. No step divides by mu_n(s) or b_n(s) for the finitely many bad orders. So a resonant limit radius (mu_n(s)=0, n>=2) is covered.
- *The resonant case is not empty:* floating-point search with mu_2(s)=0 or mu_3(s)=0 finds 20 different examples (12 for d=2, 8 for d=3) of a resonant s with the same (A,C) as a non-resonant r. In all of them g_n(s) != 0 for n <= 400 (smallest relative value 3.5e-5), so (I_s) holds there and Lemma 3.3 applies (`i2_resonant_inj.py`).
- *Lemmas 3.4, 3.5:* (3.7)-(3.9), limits of f_N at 0, the case b_N'(s)=0, the three cases for delta. The proof covers all lambda > 0, including lambda -> 0 and lambda -> infinity. Independent enumeration with continued fractions, s in [1/12,12], N <= 60: the same 27 and 27 solutions, largest N = 9 (`b_exceptional.py`). No second radius with the same (A,C) in the range (searched through A instead of C).
- *Theorem C:* every case by hand; random root counts of (2.2), (2.3) with the side conditions of Lemma 2.3 give at most 3 for C>0, lambda<1 and at most 2 otherwise (`c2_theoremC.py`; the earlier `c_theoremC.py` is a discarded, unsuitable test, because A passes through infinity).
- *Lemma 5.3* with Lemma 5.2(i),(ii), the only parts it needs: (5.3), signs in Step 1, compactness, finiteness; the bounds 0.4435 and 0.5618.
- *Lemmas 7.1, 7.2* and the proof in 7.2: E(S) is finite; the statement holds for every lambda > 0 and every compact K as stated; the uniform version is proved (the limit pair lies in P, and lambda_* != 1).
- *Last sentence of (a):* the reduction is correct. Three different limits form a matched triple with largest radius <= 51 < z_16 (51.04353518 and 51.81698249, recomputed), Proposition 5.1 gives (N1)-(N5), and Theorem 4.1 allows lambda_k -> lambda_*. I also went through the proof of Theorem 4.1 by hand: choice of the origin, (4.1), kappa_*, (4.2), (4.3), Lemmas 4.2 and 4.3, recursion, order 2. The analyticity of the maps N and S in Section 4.5 was only read.

**Item 2.** The limit triple has (lambda_*, s_j) in R by compactness, so the assumption gives s_3 <= 51. Both sufficient conditions (s <= 51; lambda not in Lambda_3) are correct. If two limit radii agree, that radius is regular, so pairs of type (i) need no exclusion.

**Item 3.**
- *Lemma 7.6:* all four cases by hand. A separate scan for S=8, orders <= 8 finds the same sign changes as the stored list for d=3 (28) and for d=2, n>=1 (12) (`e_lemma76.py`). The remaining stored value for d=2, n=2, l=0 (lambda=1) is a zero without sign change; it is confirmed by `h_lambda1.py`. The 5 stored values for d=2, n=0 were not recomputed.
- *Steps 1-4:* (7.5)-(7.7) by hand, N_0 <= C eps^{-M}, N_1 >= c eps^{M+2}, orders <= L_S. Balls at exact and tuned resonances behave as claimed (`f2_step5.py`).
- *Step 5 (changed):* correct. If all fields are polynomials, W_0^* is constant, b_1(s_1)=0 and N_0 <= C|ell|. Then |Im(e^{-i alpha} i_l)| >= c_l eps^l / sqrt 2 for l=1 or l=2, and gamma_l N_0 = O(eps^{2l}|ell|) is smaller, so N_1 >= c eps^2. For l>=3, P_l^{(1)} = O(eps^{l-2} + eps^{2l-2}|ell|) -> 0, so the degree is at most 2. Degree 1 would need b_1(s_1) = lambda s_1 b_1'(s_1), impossible since b_1(s_1)=0 != b_1'(s_1). Degree 2 would need (2+lambda d) b_2(s_1)=0, impossible. No lambda has to be excluded here, so Lambda_4(S) is rightly only the set of Lemma 7.6 with L=L_S.
- *Steps 6, 7* fit the new statement (radius s_*, point a_*, common translation). Remark (2) uses only lambda not in Lambda_4(S), as stated.
- *Remark (3):* second zeros of b_1 are 7.01558667 and 7.72525184, so 7.0156 and 7.7253 are correct, and n=2 gives the smallest threshold. Numerically 1 is not in Lambda_4(S) for S=7.0155 (d=2) and S=7.7252 (d=3), so the thresholds are sharp (`h_lambda1.py`).

**Item 4.** I compared with the theorems: lines 3-8, 37-40, tables 0.3 and 0.4, 0.5, Section 6 "What prevents ...", the table in 8.3, Section 9, Section 10, README, INDEX. Apart from W1-W3 and W5-W6 they agree. I found no case listed as open that a theorem settles.

**Statements quoted in the summaries but outside items 1-3.** By hand: Lemma 7.4, the proof of Theorem B (taking the facts from [WY] as given), Theorem A(c) with Lemma 7.3, the estimates in Proposition 6.1(c), Cramer's rule and the functionals in Proposition 8.1. With sympy: (7.3), G_1 = -Y_0 s^p, K_0^+, the determinant in Proposition 8.1(iii), the limits behind (4.1) (`j_identities.py`). No error found.

**Stored outputs.** `cert_summary.py` on the stored certificate gives the numbers of the table in Section 5.3, and `cert_existence.py` runs with "ALL OK". `check_resonant_radii.py 8 8` and `list_exceptional_pairs.py 12 40` reproduce the files in `data/checks/` (the second file also contains three timing lines).

## Not checked
- The certificate for Proposition 5.1 (not rerun, as instructed) and the constants of Lemma 5.2(iii).
- [WY] itself: the facts quoted in Section 7.3 and condition (2.6). No network was used. So Theorem B is checked only relative to these facts.
- Remark 7.5, Proposition 6.1(a),(b) and its paragraph "Large q", the remark on general shapes after Proposition 8.1: read, not re-derived in full.
- The standard facts listed in Section 1.4 (except (RN)) were accepted.
- The illustrations and the novelty search in Section 10.
- My numerical checks are floating point. They support the hand derivations and prove nothing by themselves.
