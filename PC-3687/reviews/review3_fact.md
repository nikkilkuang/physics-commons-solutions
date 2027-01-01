> **Header note (added for the submission).** This is the report of a reviewing subagent of the run: the same model as
> the author (Claude Opus 5.6), with a fresh context, given only a copy of the text (a `review_pack*/` folder of the
> run, not included) and a brief written by the run; it is not an independent review. It checked Theorem 3 and its use,
> Section 4 (Steps 3, 4, Remark 4.1), Section 5 (Step 3), the statements about [GJ], in the version of 18:28 UTC of the
> text; line and section numbers refer to that version. The report is unchanged below the line, except that the
> container path of the run folder is removed (paths are now relative to the run folder) or replaced by "the run folder"
> (4 places; `../EDITS.md`). The reviewer's own scripts are in `scripts3_fact/` (same path edits). Its session record is
> `../trace/subagents/review3_fact-a3eb93df3534ba2d1/`. See `README.md` in this folder.

---

# Review 3: Theorem 3 and its use, Section 4 (Steps 3, 4, Remark 4.1), Section 5 (Step 3), statements about [GJ]

Text: `review_pack3/solution.md` ("line n" = line of that file). Source: `gj/S-Matrix_AG.tex` ("tex n").
Taken as given, as allowed: (2.1)-(2.10), Lemmas 1-3, (E3), Step 2 of 2.5, (5.1)-(5.5). Everything else in the scope was re-derived by hand.
Own scripts and outputs: `reviews/scripts3_fact/` and `scripts3_fact/out/`. The author's code was not imported.
Notation: tau = t + 1/2; "EC" = enhanced crossing symmetry; (A1_O) = (A_O) without its last clause ("finite order").

## 1. Verdict

| Item | Verdict |
|---|---|
| **Theorem 3** (6.1 and 6.2) | **Correct.** Both directions hold as written. The clause "finite order" in (A_O) is redundant, so the theorem is stronger than stated (F1). |
| 6.3(i) | Main statement correct. The parenthesis on accumulating poles is **wrong** (harmless), the paraphrase of (A1_D) is inexact (F1). |
| 6.3(ii) | Correct and fair to [GJ]; the normalisation of A must be fixed before one can speak of EC on O x O (F5). |
| 6.3(iii) | Correct. |
| 6.3(iv) | Theorem and proof correct, for A_n ~ a_n tau^alpha_n. The heading and the summary in Section 0 say more than this (F3). |
| 6.3(v), (PF) | Correct; confirmed at 22 values of t (worst relative error 1.8e-11). The words "on a cut plane" need three more lines (F8). |
| **Theorem 2(b) as now written** | **Correct.** Step 3 (3a, 3b, statement and proof of (B)), Step 4 and "Singularities over D'" re-derived, no gap. |
| Remark 4.1 | Real branch point in (1,2): proved. "M_II needs the version of PIE with the exception": **not proved** by the argument given; two-line repair in F2. Bound with log\|t\|: correct. |
| Section 5, Step 3 | Correct. |
| **Summary in Section 0** | **Correct in substance, not in every sentence.** One clause is false (F1), one sentence is too strong (F3), one heading is unconditional although the statement is conditional (F4), two sentences need a qualifier (F7, F8). |
| Statements about [GJ] | Fair. The quotations I compared with the tex are verbatim. |
| Limitations (Section 9) | Honest, not quite complete (F6). |

No finding affects Theorem 1, 2 or 3.

**Does the text answer the question of task.md?**

* *Assumption 1:* refuted by M_I, for both readings of PIE, with the usual meaning of "isolated singularity".
* *Assumption 2:* refuted by M_II for PIE as defined in task.md. **Open** for the literal text of [GJ, Def. 5] (no exception for branch points).
* *Factorization:* over a simply connected O the single-valued form is equivalent to (A1_O). It holds on D for both examples and fails for both if -1/2 is in O. The formula as printed holds for M_I on a cut plane; for M_II it has no uniform extension to t = -1/2 with the A_n of [GJ].
* *Open:* (A1_D), hence the single-valued factorization on D and [GJ, Theorem 4], for a general PIE S-matrix; both assumptions for PIE S-matrices with accumulating poles; Assumption 1 if only points of divergence count as singularities. The text says this except for the points in F6.

## 2. Findings, by severity

### Moderate: a sentence is false, unproved or too strong

**F1. "Finite order ... there it has to be assumed" is false; Assumption 2 is not an independent hypothesis in Theorem 3.**
*Places:* line 46 ("Finite order is then automatic, except at points of D where a zero tends to an accumulation point ...; there it has to be assumed"), line 447 (parenthesis "If the poles accumulate, this argument fails only ... there finite order has to be assumed"), last clause of (A_O).
*Why:* (A1_O) alone gives finite order, for every positive S-matrix, with or without PIE and accumulating poles. Let sigma be a singular point and E the set of germs near sigma that do not extend to sigma; E is finite. A germ that extends to sigma is single-valued around sigma. So one turn around sigma permutes all germs, fixes those outside E, and therefore permutes E. Hence every g in E is restored after q <= |E| turns, and h(x) = g(sigma + x^q) is single-valued in 0 < |x| < eps. If h had an essential singularity, it would take some value s_0 in S infinitely often near 0 (Picard). Then N(s_0, .), which is holomorphic at sigma because O is contained in S, would have zeros accumulating at sigma, so N(s_0, .) = 0 identically: a constant zero, which is excluded. So h is meromorphic. This is [GJ, Remark 17]; the case h -> m_inf^2 is included.
*Consequence:* (A_O) <=> (A1_O) <=> (C_O). "For a PIE S-matrix even less is enough" should read "for every positive S-matrix".
*Second point:* line 447 ("the singular points of different zeros, or of different branches ..., must not accumulate in D. This is (A1_D)") and line 550 ("i.e. whether branch points of infinitely many different zeros can accumulate inside D") speak about points, (A1_D) counts germs. Infinitely many germs, with s -> infinity, could be singular at one and the same point. Use the wording of line 46 in all three places.
*Repair:* delete the exception, add the argument above to 6.3(i).

**F2. "M_II is not PIE in the literal sense" is stated as proved, but the proof is incomplete.**
*Places:* line 365 (first sentence of Remark 4.1), line 484 (table, "no"), line 548; also line 63 and 548 ("f_0 itself runs into one at t* = 1.56" as a fact).
*Why:* the count of real zeros (3 -> 1) is correct and proves a real branch point t* in (1,2). It does not prove that f' is unbounded there: at a cusp (s-s*)^2 = c (t*-t)^3 two real zeros also meet and leave the axis, with bounded f'. One needs N_t(s*,t*) != 0. This is true (T4: N_t = -0.2122, N_ss = -2.8825) but only numerically, and so is the identification of f_0. The text says "numerically" in lines 367 and 484 but not in 63, 365, 548.
*Repair (rigorous, uses only Step 3):* let k be even and large, t real, and put s = k - 1/log t - t, i.e. omega = -1. By (4.6), 4G = -(4/pi) Gamma(1-s) t^s sin(pi/log t) (1+o(1)). At s = 0 this tends to 0 while E >= 0.06, so 4G + E > 0. At s = 1/4 it tends to -infinity, so 4G + E < 0. By the intermediate value theorem there are real zeros (s_k, t_k) with omega_k = -1 exactly, so case (c) applies. By reality and uniqueness omega_k* and t_k* are real. So t_k* lies in a segment [m_i^2, m_{i+1}^2], and f' = 1/T_k' - 1 -> infinity there (T_k is the function "theta = T_j(omega)" of case (c)). Hence M_II is not PIE in the literal sense on any D. (Checked for k = 100, 1000, 10000, T7b; the sign change is absent for k = 4, 6, 10, 20, so "large k" is needed.)

**F3. "A failure of Assumption 2 can destroy the global formula (6.7)" is too strong.**
*Places:* line 51; heading of 6.3(iv), line 453; line 550.
*Why:* 6.3(iv) shows exactly this: with A_n ~ a_n tau^alpha_n the product does not converge to N_II uniformly up to t = -1/2. Two facts are missing.
(a) *On the slit disc O = {0 < |tau| < rho} minus (-rho, 0) formula (6.7) holds for M_II, by Theorem 3.* For small rho all zero germs are holomorphic on O: the lattice zeros in |s - (2/pi) sqrt(s) - k| < 1/8 (Rouche argument of (iv), valid for complex tau), the functions -zeta(log tau + 2 pi i j)^2, and finitely many bounded zeros, which can branch only at tau = 0. So (A_O) holds with Sigma empty, and 6.1 gives (6.7) on O with A_n = 1 and entire zero-free B_n. Only the uniformity up to the point -1/2 is lost. (Zero families confirmed in T10. This concerns a neighbourhood of -1/2; the text does not examine M_II in the rest of the plane outside D', line 487.)
(b) *The obstruction is the prescribed form of A_n.* Take s_0 with N_II(s_0,-1/2) != 0, A_n = 1/(s_0 - f_n), B_n = exp(-y_n), y_n = (s-s_0)/(s_0-f_n), and the extra first factor N_II(s_0,t) exp(b(t)(s-s_0)). This is the Hadamard product. Its tails are bounded by C [sum_{k>K} k^-2 + sum_{|j|>J} (log^2 tau + 4 pi^2 j^2)^-2], so it converges uniformly on (-1/2, -1/2+rho). (T6d: same error for tau = 1e-2, ..., 1e-40.)
*Repair, line 51:* "So where Assumption 2 fails, (6.7) with the algebraic factors A_n of [GJ] may have no uniform extension to the branch point; on a slit neighbourhood of it the formula still holds." In line 47 write "does not converge to N_II uniformly"; this is what is proved.

**F4. The heading "On D it holds." (line 46) is unconditional.**
The statement needs (A1_D), which is open for a general PIE S-matrix (line 550). A reader who looks only at the headings gets a theorem that is not proved.
*Repair (together with F1):* "On D it holds under one condition. For every positive S-matrix (C_O) is equivalent to (A1_O): over every compact subset of O only finitely many zero germs are singular, at finitely many points. Finite order is then automatic (6.3(i)). M_I and M_II satisfy (A1_D)."

### Minor: omissions and qualifiers

**F5. Enhanced crossing symmetry of M_I is "not examined" (line 493), but (PF) decides it.**
With the B_n of 6.3(v), prod_{n<=N} B_n(s,t)/B_n(t,s) = (3/4)^(t-s) for every N >= 0. So M_I is **not** EC in the convention of [GJ] (A_n a product of powers). Equivalently prod A_n(t)(s-f_n(t)) / [A_n(s)(t-f_n(s))] = (3/4)^(s-t), confirmed in T2a. M_I is therefore a counterexample to their conjecture "Any S-matrix is EC" (tex 1096-1101), with literal PIE, NR and equidistant poles. (The text mentions #5044 for another one; I did not check #5044.)
If (3/4)^t is moved into A_0, M_I becomes EC. So EC depends on the normalisation of the A_n, and in 6.3(ii) "EC on O x O" has a meaning only after A is fixed (A = 1 if no zero diverges in O). It should also be said that this is a modified hypothesis: [GJ, Def. 6] presupposes the canonical form in the whole plane.

**F6. Limitations that should be added to Section 9.**
* *Accumulating poles* (line 551). [GJ] need the assumptions only for Theorem 4, i.e. for accumulating poles, and neither example is in that class. The text says that the examples have no accumulating poles, but not the consequence: whether the assumptions can fail for a PIE S-matrix *with* accumulating poles is not decided.
* [GJ, Theorem 4] is not proved or disproved by this text; it stays conditional on (A1_D).
* NR of M_II is not proved for finitely many pairs (i,j). This is said only in Section 7 (line 495).
* Optional: line 449 quotes [GJ] that Assumption 1 "has a bearing only on the proof of theorem 4". By Theorem 3 the single-valued form in the whole plane needs (A1_C) for IE S-matrices with branch points, too, and bounded f' does not give it by the arguments of the text. The sentence of the text is restricted to "PIE but not IE" and is correct.

**F7. "Assumption 1 fails for an S-matrix that is PIE in every reading of the definition" (line 53).** Correct for readings of *PIE*. It also uses a reading of *isolated singularity* (finite-order branch points count). This is explained only in Section 1, Remark 2.2 and Section 9. Add "with the usual meaning of isolated singularity, see Section 9".

**F8. "(6.7) holds for M_I in the whole plane" with "f_n values on a cut plane" (lines 48, 461, 490).**
* 6.3(v) proves (PF) for each t with *some* numbering. That the f_n can be taken as holomorphic functions on one cut plane is not shown. *Repair:* the singular points of the zeros form a closed discrete set Z in C \ {-1/2}, disjoint from (-1/2, infinity). Cut along (-infinity, -1/2] and, for z in Z, along the arc of |t+1/2| = |z+1/2| from z to the negative axis that does not cross (-1/2, infinity). The complement Omega is simply connected (it contracts to (-1/2, infinity)). The functions of Lemma 2 continue to Omega, and f_k = k - t + O(1/k) persists along compact paths; so (PF) holds on Omega with these f_n.
* At t = -1/2 the formula is a limit; the text proves it for t -> -1/2 from the right only. Numerically it holds from all directions (T2b, T7c).
* For s+t in N, (PF) is 0/0 and must be read after cancellation.

**F9. Setting of Section 6, accumulating case (line 410).** A zero germ can take the value m_inf^2, which is not in S, at isolated t. Say that such germs belong to the family, by continuation. Otherwise the family at t_0 can be incomplete. The proofs are not affected.

**F10. Line 447, "each single zero function ... satisfies both assumptions".** Needs the bound on |f'| along all branches met on the path. This is so if "zero function" includes all continuations (convention of Section 1); one word would help, because in [GJ] different sheets are different f_i.

**F11. Line 46, "(C_O) contains (6.7) over O (with A_1 = A and A_n = 1)".** In [GJ] every single factor A_n(s-f_n) is non-singular. If a zero diverges at a point of O, A must be distributed over the A_n accordingly. Irrelevant for A = 1.

**F12. Small points.**
* (4.9), line 361, says "zero functions", (A1_D) says "zero germs"; the proof gives germs.
* 6.3(v), "|G| <= 1": needs ||C^(-1/2) g||^2 = (4/3)<g, Lg> = 4/3. With the cruder bound used in (E3) one gets 3. Immaterial, but the reader stops here.
* 6.3(v), "Uniformity": Rouche needs (2.4) for complex s near the positive axis, not only for real s. It works, because |tau(s+1/2)+1| >= 1 for Re s >= 0.
* Section 8: there is a branch point at t* = 8.032541 + 0.250210 i, outside D_II by only 2.1e-4. The list in the table is right; a remark would prevent doubts.

## 3. Step-by-step table

### (A) Section 6

| Step | Result |
|---|---|
| Setting, numerator, S, division by constant zeros | correct; precision F9 |
| Formal (A_O), (C_O), meaning of "single-valued near K" | correct; last clause of (A_O) redundant (F1) |
| 6.1, finite family | correct (all of N/(A Q) goes into B_1) |
| 6.1 (1) generators c_sigma, E_nu finite, G \ E_nu = germs holomorphic on W_nu, E_nu increasing | correct |
| 6.1 (2) the other zeros escape | correct; uses N(.,t) not identically 0, which is available |
| 6.1 (3) F_nu, n_nu, nu(k) -> infinity; coefficients of Q_k have at most poles; P(sigma) independent of nu and k; A by Weierstrass; A Q_k(.,t) not identically 0 | correct, for an arbitrary enumeration |
| 6.1 (4) N/(A Q_k) zero-free near S_nu x K_nu (comparison of divisors, including the lines t = sigma); winding number p_k; Laurent + Runge; telescoping; convergence | correct |
| 6.2, f_1..f_{k_0} algebraic over meromorphic functions; f_n = e_1^(n) - e_1^(n-1) for n > k_0; number of poles <= order of zeros of A | correct |
| 6.2, Hurwitz; a germ agrees with one f_n on an uncountable set; Sigma closed and discrete | correct |
| 6.3(i) (A_O) => (C_O) on O in D; single zero functions; (A1_D) => (A_O) under PIE | correct; F1, F10 |
| 6.3(ii) use of (6.7) in the proof of [GJ, Thm. 4] | correct: only S x {m_i^2} and EC at (m_j^2, m_i^2) are used; F5 |
| 6.3(iii) | correct; follows from Theorem 1(d), 2(c) |
| 6.3(iv), first step: Re zeta <= 1 gives one zero in each region; Re zeta > 1 gives (5.4) with constant j | correct; the two groups cannot mix, since zeros of the first have Im sqrt(s) -> 0 |
| 6.3(iv), P_K = c tau^a (log^2 tau)^q (1+o(1)), q >= 1, conclusion | correct; F3 |
| 6.3(v) large zeros | correct; F12 |
| 6.3(v) identity: order <= 1, Hadamard, s -> -infinity gives b = 0, J = K+1, e^a = -(t+1/2)(3/4)^t | correct |
| 6.3(v) uniformity for t -> -1/2 from the right; tau (s - f_0) -> 1 | correct; F12 |
| Identification of A_0, B_0, B_k; "-1/2 is the only point at which M_I violates the assumptions"; (PF) does not contradict (iii) | correct; F8 |

### (C) Sections 4 and 5

| Step | Result |
|---|---|
| Lemma 4, Steps 1 and 2 of Section 4 | correct (re-derived because Step 4 uses them) |
| 3a: 0.5031 <= 0.504, 0.186 > 0.18, 0.0662, one zero, \|f_c'\| <= 6 | correct |
| 3b: \|r\| <= 0.7547 + 0.1765 + o(1) < 0.94, (4.3), (4.4) | correct |
| chi = infinity, chi not real, chi > 1, 0 < chi < 1 | correct |
| chi = 1 (v = -m + xi, \|xi\| <= C/log(T/(1+m)), G -> 0) | correct |
| chi = 0: (4.5), (a), (b) incl. T B(a, T+1-a) <= T B(2, T-1), (4.6), formula for f' in omega | correct |
| chi = 0 (c): (4.7), limit 1+omega+log(-omega), simple critical point, q_j univalent, (4.8) | correct |
| Statement (B), case t_j = t_j* and case t_j != t_j* | correct; t_j = t_j* <=> omega_j = omega_j*, since q_j is univalent |
| Step 4: bounded multiplicity, four cases | correct; the contradiction in case (B) uses r_j <= \|t_j - t_j*\|, which (B) provides |
| Singularities over D', (4.9) | correct; wording F12 |
| Remark 4.1: number of real zeros 3 -> 1 on (1,2), real branch point | correct |
| Remark 4.1: consequence for literal PIE | not proved as written; repair F2 |
| Remark 4.1: k even; distance 2 pi/log T; about log T/(4 pi) per unit length | correct (heuristic from (4.6), (4.7), confirmed in T5) |
| Remark 4.1: \|f'\| <= C(1 + (r log\|t\|)^(-1/2)), discs of radius c/log\|t\| | correct: repeat Step 4 with the first inequality in (4.8) |
| Section 5, Step 3: contraction, one solution zeta(lambda), injectivity, identification with f_0, isolated, infinite order, universal covering | correct |

There is no step in (A) or (C) that I could not follow.

## 4. Sentences for (B) and (D)

| Line | Sentence (short) | Status |
|---|---|---|
| 46 | "On D it holds." | heading unconditional, F4 |
| 46 | "(C_O) contains (6.7) ... with A_1 = A" | needs redistribution of A, F11 |
| 46 | "For a PIE S-matrix even less is enough" | true for every positive S-matrix, F1 |
| 46, 447 | "there it has to be assumed" | false, F1 |
| 47 | "does not converge uniformly" | say "to N_II", F3 |
| 48, 461, 490 | "(6.7) holds for M_I in the whole plane", "cut plane" | needs F8 |
| 51 | "can destroy the global formula" | too strong, F3 |
| 53 | "All statements above are proved" | not true for the clause in F1; F8 has a small gap |
| 53 | "in every reading of the definition" | qualifier, F7 |
| 63, 548 | f_0 runs into a branch point at 1.56 | numerical only, F2 |
| 365, 484, 548 | M_II is not PIE in the literal sense | true, proof incomplete, F2 |
| 447, 550 | paraphrases of (A1_D) | inexact, F1 |
| 449 | "EC on O x O" | fix A; modified hypothesis, F5 |
| 493 | EC "not examined" | decided by (PF) for M_I, F5 |
| 551 | accumulating poles | consequence missing, F6 |

I have no objection to the other sentences of the parts in scope, and I found no further contradiction between parts of the text.

**[GJ].** Compared with the tex: Defs. 3-6, Lemma 3, Theorems 4 and 5, Remarks 16 and 17, Secs. 2.3, 3.1, 3.2, 4.2, 6.1, 6.2, 7. The statements in Sections 0, 1, 2 (Remark 2.2), 6.3, 7 and 9 are fair.
* The reading of PIE with the exception clause is an inference, and is presented as one. It is supported by the sentence below Def. 5, by Lemma 3 with the definition of NIR, and by "also NR" in Theorem 5.
* [GJ] do use "singularity" for divergence in places (tex 923-930), as the text says.
* Their example in Sec. 7.2 behaves as Remark 2.2 claims (T6c).
* The collisions of M_II in D_II involve "excess" zeros and not the zeros of S~_i, so NIR/NR is not in conflict with them.

## 5. Numerical tests

Own evaluation of N_I (series) and N_II (digamma for beta, 1F1 for f) in ball arithmetic; zeros by the argument principle plus Newton. `run_all.sh` repeats everything.

| Script | Test | Result |
|---|---|---|
| T0 `t0_validate.py` | own functions against the integral definitions and R_n, n <= 4 | 7.9e-17 or better; 6.7e-27; both resultants and the zeros 0.2588, -0.5088, -0.2846 confirmed |
| T1 `t1_pf.py` | (PF) at 22 values of t, among them -0.45, -0.48, -0.53, -0.55, -0.5922, -0.5995, -0.5+0.05i, -0.54+0.03i, -1, -2.7, -3.6+0.8i, -1.5-2.5i | exactly K+1 zeros in the box each time; relative error at three s: worst 1.8e-11, 18 of 22 below 1e-14 |
| T2a `t2_ec_uniform.py` | EC product of M_I at four (s,t) | equals (3/4)^(s-t), e.g. 1.5396007178390 at (0.8, 2.3): not 1 |
| T2b, T7c | (PF) for tau = 0.03, 0.01, -0.0101, -0.0222, -0.0303, -0.0311, 0.02i, 0.01i, -0.012+0.012i | error 3e-8 to 1.3e-7 with K = 12, at most 2.5e-14 with K = 24, from all these directions |
| T3 `t3_dichotomy.py` | zeros of N_II in \|s\| < 72.3 for tau = 0 and 1e-3, ..., 1e-12 | total = 67 (finite limit) + solutions of (5.4): 5,5,5,3,3,1,0,0. Finite ones move by about 16.8 tau. 4\|f_0\|/log^2 tau = 0.514, 0.625, 0.700, 0.753, 0.791, 0.820 for 1e-3..1e-8 (slowly to 1). One zero per region, k = 5..66; deviation below 1/8 from k = 30 on |
| T4 `t4_collision.py` | collision between t = 1 and 2 | 3 real zeros up to t = 1.559, 1 from 1.5599 on. t* = 1.559505904661512, s* = -0.385165245872786, N_t = -0.2122, N_ss = -2.8825: square root. \|f'\|(t*-t)^(1/2) -> 0.19187. f_0 is one of the two; the other starts at 0.2588 for t = 1 |
| T5 `t5_largeT.py` | Step 3, Remark 4.1, T up to 4e4 | sup \|r\| <= 0.556 on the sample; one zero in \|s+1/2\| <= 3/8. Branch points real for even k (999.79251, 9999.82289), complex for odd k. \|N_t/N_ss\| log\|t\| -> 1 (0.948). sup \|f'\|/(1+(r log\|t\|)^(-1/2)) = 0.52-0.69, no growth |
| T6 `t6_misc.py` | (a) quoted branch points, (b) own search in D_II for Re t < 6.3, (c) [GJ, 7.2], (d) F3(b) | (a) confirmed; (b) exactly those of the text; (c) \|t*-1/2\| sqrt\|s*\| = 0.2745, ..., 0.2821 (limit 1/(2 sqrt pi)); (d) error about 0.09, 0.05, 0.025 for \|f_n\| < 18, 36, 72, practically the same for all tau = 1e-2, ..., 1e-40 |
| T7a `t7_monodromy_repair.py` | f_0 of M_I on circles | inside the k-th short interval one turn leads to the k-th lattice zero (k = 7..10), two turns restore (k = 7, 9); for r = 0.095, 0.0885 one turn restores. Supports (iii), Remark 2.3 |
| T7b | repair in F2 | sign change on [0, 1/4] for k = 100, 1000, 10000, none for k <= 20 |
| T8 `t8_inputs_pie.py` | error terms of Lemma 3, (5.2); own PIE scan | normalised errors <= 5.3; 1148 zeros at 100 random t in D_II, Re t < 9, all counts agree; max \|f'\| r^(1/2) = 1.23 |
| T9 `t9_edge.py` | branch point next to the edge of D_II | 8.03254133 + 0.25021010 i, outside |
| T10 `t10_slit.py` | zeros of M_II on the slit disc, \|tau\| = 1e-3, 1e-5, seven arguments | total = 46 + members of the j-family; one turn shifts j by one |

*Remarks on these runs.*
* In T2b the value for tau = -0.0303 (error 5e-3) is my own mislabelling: Newton went to a lattice zero instead of f_0. T7c repeats it correctly (1.2e-7 and 2.5e-14).
* Numerical agreement is evidence, not proof; F2 and F3 are repaired by the arguments given there, not by the numbers.
* All runs in `out/` took at most 62 s with at most 6 processes. During development one run was stopped after 200 s and one took 80 s, longer than the limit I was given.

## 6. Not checked

* Proofs of (2.1)-(2.10), Lemmas 1, 2, 3, (E1), (E2), (E3); Lemma 3 and (5.2) only at sample points.
* Theorem 1(c), Steps 1, 3, 4 and 2.6 (read, not re-derived); Remark 2.3 only numerically.
* Section 3: positivity of the residues, bound for kappa_n. Section 5: Steps 1, 2, 4.
* The constants R_1, R_2, T_1 (existence only); the finitely many open cases of NR for M_II; Regge growth.
* Section 8: only the values named above. Figure 1, the author's scripts as such, the Physics Commons issues and the DLMF references were not checked.
* Equation numbers of the PDF: only by counting in the tex.
* F3(a) and F8 (cut plane) are my own additions; they should be checked by the author before they are used.
* I opened no file in reviews except my own. I saw the file names there and in the run folder in a directory listing.
