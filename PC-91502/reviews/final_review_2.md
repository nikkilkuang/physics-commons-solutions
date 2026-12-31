# Final review 2 (Sections 1.2–1.3, 4, 5.3, 8, 9, 10)

**The reviewer is an AI agent (separate context, had not seen the work before). This is not a review by a human expert.**

Object of the review: `reviews/solution_reviewed_v1.md` (frozen copy, md5 343468cc4c44...), `README.md`, `code/`, `data/`.
My scripts and their stored outputs: `reviews/scratch_final2/`. I changed no other file.
"Working file" below means `solution/solution.md` with md5 c9214d641b2d... (06:05 UTC). I compared it with v1 only to say which findings are still open there. Its new material (Proposition 6.1, Section 0.4, new check scripts) was **not** reviewed.

## Overall verdict: PASS WITH FIXES

I found no error in the proof of Theorem 4.1, in the certificate for Proposition 5.1, or in the proof of infinite codimension in Theorem D. Two written proofs have a gap that is easy to close (findings 1 and 2). One sentence of Theorem D claims more than v1 proves (finding 1). The explanation of the numerical illustration in Section 10 is wrong (finding 3). The other findings concern scope statements, wording and the README.

---

## Findings, most serious first

### 1. Theorem D, last sentence, and Section 9: "exactly one real number for every angular order" is not proved as stated
*Place.* 0.2, Theorem D, last sentence; 8.2, last sentence of the proof of Theorem D; Section 9, third bullet ("misses exactly one real number for each angular order (Theorem D)").
*Problem.* The sentence rests on Proposition 8.1, which assumes in addition G_n(r_j) ≠ 0 for all n and j. This is known only for r_3 < z_16 (Proposition 5.1). Also, 8.1 gives one functional only for orders m ≥ n_0+1, only for axisymmetric shapes, and only for non-resonant radii. The statement of Theorem D has none of these restrictions.
*Effect.* The last sentence of Theorem D is unproved in v1. Infinite codimension, also after adding finitely many parameters, is proved correctly. Theorems A, B, C are not affected.
*Fix.* By (1.4) there is n_1 with G_n(r_j) ≠ 0 for n ≥ n_1; take n_0 ≥ n_1+1. Write "up to finitely many numbers" and "at three concentric balls with *non-resonant* radii".
*Working file.* Mostly fixed. Still open: "non-resonant" is missing in Theorem D, and the third bullet of Section 9 still says "exactly one real number for each angular order".

### 2. Formula (1.3) is cited for all harmonics, but the cited lemma treats axisymmetric displacements only
*Place.* 1.2 ("[WY, Lemma 4.1]"); used for general displacements in 3.3 (3.4), Lemma 3.4, 4.5 (derivatives of 𝒩), 4.6.
*Problem.* [WY, Lemma 4.1] is stated for axisymmetric shapes. Theorem 4.1 and Lemma 3.3 are about arbitrary C^{2,α} domains, so the non-zonal case needs its own proof. For it v1 refers only to a numerical check (3.3, `reviews/scratch_T2/d_nonaxi.py`).
*Effect.* A gap in the written proofs of Theorem 4.1 (hence of Theorem A(b) for λ ∈ Λ_3) and of Lemma 3.4 (used for Theorem A(a)). The formula itself is true: I derived it for all harmonics (item 1 below) and tested it for d=3, m=1,2 (deviation 1.2e-14).
*Fix.* Add the half-page derivation: jump conditions, then div_ω(h∇_ω cos θ) on 𝓗_{n∓1} with factors −(n+p) and n.
*Working file.* Fixed (derivation in 1.2).

### 3. Section 10, numerical illustration: the explanation of the N-dependence is wrong, and the comparison with a Wu–Yang pair is not like for like
*Place.* The two sentences after the table: "It decreases with N because high-order shape coefficients become large, which is the growing solution of the recursion in Step 3 of the proof. For a Wu–Yang pair the same discretization gives residuals of 10^-12 to 10^-13." Also the remark at the end of 4.7 ("proportional to ϖ and not smaller").

*(a) The decrease with N is a nonlinear effect at finite ε.* I solved the linearized least-squares problem with the static multipliers (`d2_linear_floor.py`). Its residual is the same for all N from 14 to 100: 12.02ϖ (d=3) and 0.1653ϖ·κ(ε)/κ_* (d=2), where κ(ε) is the exact order-2 coefficient P_2^(1)/ϖ at finite ε. So the growing solution of the linear recursion does not lower it. The author's exact solver gives this value for every N once ε is small:

| outer pair (r_2,r_3) | N | ε | exact solver, rms/ϖ | linear prediction |
|---|---|---|---|---|
| d=3 | 14 / 20 | 1e-5 | 12.06 / 12.01 | 12.02 |
| d=2 | 14 / 20 / 26 | 1e-6 | 0.1989 / 0.1986 / 0.1986 | 0.1984 |

At the ε of the table (2e-3) the residual falls below the linear value as N grows: d=3, N=20, 26, 32: 3.8, 1.4, 0.54; d=2: 0.136, 0.065, 0.033. The minimizer then has D_2-coefficients of orders 5–8 of size up to about 45√ϖ (d=3) and 5√ϖ (d=2), so quadratic terms of size ϖ compensate the forcing (`d3_floor_compare_output.txt`). Such ripples cost almost nothing for the *pair*, because the outer sphere sees order n only with the factor (r_2/r_3)^n (`d4_nearkernel.py`). At N=20 the residual is therefore not proportional to ϖ in this range (d=3: 3.8, 5.2, 6.0, 6.8 for ε = 2e-3, 1e-3, 5e-4, 2.5e-4; the last three runs used the maximum of 80 steps, `p23_d3_N20_small_eps.txt`).

*(b) The Wu–Yang comparison.* The values 1e-12 to 1e-13 are from N=40 and 48, undamped Newton, maximum norm; the stored d=2, N=40 file shows 1e-9 and 2e-11. With equal N, solver and measure (rms/ϖ, ε=2e-3, N=14, 20, 26, 32), the Wu–Yang pair gives 0.028, 2.6e-4, 3.8e-6, 1.8e-8 (d=3) and 0.10, 0.011, 3.8e-4, 2.0e-5 (d=2). For d=2, N=14 the difference from the outer pair (0.25) is only a factor 2.5.

*Effect.* None on a theorem; the section is declared as illustration.
*Fix.* Replace the table by small-ε values together with the linear prediction, or better, show the *triple*, which is what Theorem 4.1 is about. There the exact solver gives 3.074ϖ (d=2, N=20, ε=1e-6; linear prediction 3.072) and 38.15ϖ, 38.14ϖ (d=3, N=14, 20, ε=1e-5; prediction 38.01, 38.00) (`d6_triple_output.txt`; one further run, d=2, N=14, ε=1e-6, stalled after 6 steps at 5.06). This is a quantitative check of κ_*, of D_2(r_2)−D_2(r_3) and of the multipliers. State N in the Wu–Yang sentence.
*Working file.* Text open. The new file `data/pair_lm.txt` (`code/run_pair_lm.py`) already contains the equal-N comparison for N=14, 20 and agrees with my values; part (a) is not addressed yet.

### 4. "Λ_3 is not empty" depends on a second computer calculation that is not listed
*Place.* 0.2 (after Theorem A: "and it is not empty"); 2.4, Remark (1); against 0.3 (status table), Section 10 ("the only computation used in a proof") and README ("the only one used in a proof").
*Problem.* Existence of a matched triple is shown only by `reviews/scratch_M2b/v10_certify_triple.py` (interval arithmetic), which sits in a scratch directory of a review.
*Effect.* No theorem depends on it, but the statement about computer assistance is not correct. I ran the script; it returns True for both d.
*Fix.* Move the script to `code/`, store its output, list it in 0.3, Section 10 and the README ("used for: Λ_3 is not empty, sharpness of Theorem C").
*Working file.* Text open. A new program `code/cert_existence.py` (06:22 UTC) now does this. I read it and ran it: the Krawczyk test is set up correctly, and the output equals the stored one. The text and the README do not mention it yet.

### 5. Uniformity in k is used in 4.5–4.7 but not stated
*Place.* 4.5 (radius c of the domain of 𝒩, c_0, σ, norm of the inverse of ∂_h𝒩), Lemmas 4.2 and 4.3, 4.6. λ_k and the reference radii r_j(λ_k) change with k, so 𝒩, 𝒮 and all constants depend on k.
*Effect.* A missing sentence in the proof of Theorem 4.1. The claim is true: d_n, μ_n, G_n are continuous in (λ,s), the limits (1.4) are locally uniform, and (N1)–(N5) hold at λ_*.
*Fix.* One sentence, as now in the working file. *Working file:* fixed.

### 6. The lists of what is not proved omit non-resonant radii that are not regular
*Place.* 0.3, third row; Section 9 "Not settled"; README, Limitations. Only item 1 at the end of Section 6 mentions them.
*Problem.* For λ in the countable set Λ_1 of Lemma 3.4 there can be non-resonant radii violating (I_s). Theorem A(b) does not cover them, for any radius bound.
*Effect.* Scope only.
*Fix.* Add "for λ ∈ Λ_1, near non-resonant radii that violate (I_s)" to the three lists. *Working file:* open.

### 7. Subtitle, introduction and README claim more than is proved
*Place.* Subtitle ("... with regular radii do not share a far field"), introduction ("We prove that this mechanism cannot give a third domain") and the same sentence in the README version of the time.
*Problem.* For λ ∈ Λ_3 radii above 51 are excluded, the radii must stay in a compact set, and Theorem B needs (H) for d=3, λ>1.
*Fix.* Add the exceptions. *Working file and current README:* fixed.

### 8. Section 8.3, row 2, and Section 9 use Theorem D outside its range
*Place.* 8.3, row "a second static resonance"; Section 9, "By Theorem D, one more free real function, or a structural reason ...".
*Problem.* L_s is defined only at non-resonant radii, so Theorem D says nothing about row 2. It is a count of unknowns like the last row, but only the last row is marked as such. Theorem D concerns the linearization at three concentric balls. It does not prove that *every* construction of three domains needs another free function.
*Fix.* "Rows 2 and 4 are counts, not theorems"; in Section 9 "For a construction by perturbation of three concentric balls, Theorem D indicates that ...". *Working file:* open.

### 9. (4.4), second statement, is not exact
*Place.* 4.4: limsup_{n→∞} sup_k |δV_n/δU_n| ≤ g^{-2}.
*Problem.* For fixed k the limit is g(λ_k)^{-2}, which can be larger than g(λ_*)^{-2}.
*Effect.* None: the proof uses only that the ratio is ≤ γ for some γ < t_3^{-2}, and t_3 < g.
*Fix.* "For every γ > g^{-2} there are n_γ, k_γ with |δV_n/δU_n| ≤ γ for n ≥ n_γ, k ≥ k_γ." *Working file:* open.

### 10. README
(a) The summary of Theorem A(c) omits the hypothesis that every other radius with the same static parameters is non-resonant.
(b) The reproduction block writes `d2_$i.txt`, `d3_$i.txt`, which `cert_summary.py` cannot read (it needs PREFIX_d2_*.txt), and then summarizes the *stored* run. A reader's own run is never summarized. *Fix:* write `> my_d2_$i.txt`, `> my_d3_$i.txt` and add `python3 code/cert_summary.py my`.
*Current README (06:04 UTC):* both open.

### 11. Section 5.3, wording, and small points in the program
(a) "Floating point numbers are used only as centres of balls and as guesses": they are also used for the ends of the parameter range (LMIN, lmax, Cm) with safety factors 0.95 and 1.0001. This is sound, but should be said.
(b) For d=3, LMIN omits the factor (1−λ)^{1/2} of Lemma 5.2(ii). The 5% margin covers it, because λ < 0.007 there gives (1−λ)^{1/2} > 0.996. Say so in the text or in a comment.
(c) Nothing in the program prevents M > 16, where C > 0.3 is not proved. An `assert M<=16` would be safer than the warning in Section 10.
(d) Comment in line 28 ("Z[1..7]", "Z[7]") is out of date; comment in line 96 is incomplete; `check_lemma52.py` prints "(5.1)" for what the text calls (5.3).
*Effect.* None. *Working file:* open.

### 12. Remark after Proposition 8.1 on azimuthal indices
*Place.* "since for each azimuthal index the matrices are the same up to non-zero factors of the columns".
*Problem.* For azimuthal index m ≠ 0 and the lowest order n=|m| the factor c_n^- is 0, so there the system is 3×2.
*Effect.* None: this shifts one condition from order |m| to order |m|+1.
*Fix.* Add "for n > |m|". *Working file:* open.

---

## The eight items

**1. Multipliers (1.2, 1.3). Correct.** I derived the first-order problem myself. With e (outside) and w (inside), on ρ=s: e−w = −(η/λ)h ∂_ρE^+ and ∂_ρe−λ∂_ρw = −η div_t(h∇_tE)−λhE. This gives exactly G_n, K_n^-, K_n^+, D_n, then A'=∓G_0, C'=K_1^-, (1.2), the bound for u_n and all limits in (1.4). Numerical tests: finite differences of an independent nonlinear static solver (zonal, d=2,3; deviation 4e-5 and 5e-4 at step 1e-4, falling by 100 for step 1e-5) and an exact linear test for d=3, m=1,2 (1.2e-14). `a1_multipliers.py`.

**2. Choice of the origin (4.2). Correct for d=2 and d=3.** The data of the translated static fields are as stated (for d=2 the constant b_1 in E_1(·+b) is part of the response, not of the data). The order-1 coefficient is b+o(1), resp. −Ab+o(1), continuous and uniform in |b| ≤ β_0; A≠0 is needed for d=3 and holds. Brouwer applies. The same vector is used for all three domains, and C^{2,α} convergence survives the translation.

**3. Sizes of the data (4.3). Correct.** I recomputed i_n, γ_n, (3.1)–(3.3), (4.2), (4.3). Exact ball computations with 60 digits give P_2^(1)/ϖ = A/3 for d=3. For d=2 they give −0.524, −0.449, −0.419, −0.405 at ε=1e-4, 1e-8, 1e-16, 1e-32, i.e. slow logarithmic convergence to −π/8. Non-zonal parts of order 1 are O(ε^4) (d=3) and O(ε^2) (d=2), as claimed; this uses Q_1^(0)=0. `a2_step1_constants.py`.

**4. Section 4.5, Lemmas 4.2, 4.3. Correct** (findings 2 and 5 apply).
- *Isomorphism.* ∂_h𝒩(E_0^0,0) = λF − η(Y_0/s)Λ_s is C^{2,α}→C^{1,α} with no loss: Λ_s is first-order elliptic, ηY_0≠0, the Robin problem has the Fredholm property with Schauder estimates, and no multiplier vanishes by (N2).
- *(4.5).* Signs and the splitting of the remainder are right.
- *Lemma 4.2.* The extension in t is holomorphic with values in 𝒵 (𝒰 is invariant under real rotations). The averaged operator commutes with rotations. The traces are (2n+1)^{-1}Σe^{2mτ'} and cosh 2nτ', both ≥ e^{2nτ'}/(2n+1).
- *Lemma 4.3.* gz/ρ = e^{iML}u with M ≤ τ+o_σ(1) is right, and the field is given there by the convergent series.
- *Nonlinear test.* For d=2, non-even data, s=r_2, r_3: the difference between 𝒩(E_1,𝒮(E_0)) and the linear formula in (4.6) is quadratic (ratio to δ²: 47.7, 45.9, 45.0 and 4.98, 4.98, 4.97 for δ = 2e-3, 1e-3, 5e-4), and its order-n part decays like (t/s)^n up to a power of n. `a4b_step2_nonlinear.py`.

**5. Sections 4.6, 4.7. Correct.** I re-derived (4.6), (4.7), the bounds on a_n and their products (no violation in a numerical test), the summation, the interpolation (exponents 1/2 and 3/2) and the final contradiction.
- *Order n=2.* U_2(r_1)=U_2(r_2)=U_2(r_3) holds identically (checked to 1e-37), so n=2 must be excluded from (N3). The proof uses it only with x_1^(0)=0, which Step 0 provides.
- *Use of hypotheses.* (N1): Lemma 3.1 for D_1 and the Dirichlet problems for r_2, r_3. (N2): isomorphism and divisions. (N3), n=1: reference radii and x_0; n≥3: recursion. (N4): last step. (N5): choice of t_3.
- *Other facts used.* C>0, λ_*≠1, A≠0 (d=3), Y_0≠0. All follow from the statement or from Theorem C. I found no silent hypothesis.
- *Direct test.* For small ε the exact three-domain solver has a residual that is proportional to ϖ and agrees with the linear defect to better than 1% (finding 3). I found no counterexample.

**6. Certificate (5.3). It proves Proposition 5.1 as stated,** given Lemma 5.2, whose parts (i)–(iii) I also re-derived.
- *Reading.* I read `cert_triples.py` line by line twice and re-derived every formula: zeros of b_1, branch enclosure (continuation argument with ∂_sJ<0), gradients, exclusion, covering of the a priori set, conditions for n ≤ N_0, tail with ν=1/n, D_2, g². The semantics of Arb comparisons, including NaN, were tested (`c1_flint.py`).
- *Numbers.* `cert_summary.py` on the stored files gives 560 of 560 for both d, 1,830,162 and 8,523,410 boxes, clusters of at most 19 boxes, and every entry of the table. The md5 of the program equals the stored one.
- *Re-run.* M=7: 35 of 35 for d=2 and d=3, no failure, gaps within 2% of the 16-branch run. Ten selected index triples of the 16-branch run, including the extreme cases for all gaps and for g/r_1: output lines identical to the stored ones apart from the time.
- *Independent check.* My own mpmath solver at 20 triples: all conditions hold, and the true gaps are not smaller than the certified ones up to rounding of the printed values (e.g. 3.55e-4 against 3.23e-4, 4.02e-4 against 3.67e-4). Closest approach to resonance: |μ_4|/5 = 1.6e-5 at d=2, (4,8,10).

**7. Section 8.** The counting argument is correct, also with finitely many added parameters. Proposition 8.1 (i)–(iii) is correct under its hypotheses; I re-derived the limit of det M_n, the kernel, A_n, B_n and the independence of the Λ_m. Numerically, at four triples with 60 digits, the finite sections of ℒ of order N=6, 10, 14 have codimension 4, 8, 12, i.e. one more per order, and det M_2=0 (`f1_section8.py`). Overstatements: findings 1, 8, 12.

**8. Consistency.** The numbering of [WY] quoted in the text is right, and the quoted question is in version 2 (`e1_texnum.py`, read as data only). Titles and authors agree with the stored abstract pages. I reproduced the stored outputs of check_T1, check_T1_shape, check_T3, check_H, check_H_example, check_lemma52, check_lemma53, of run_pair23 (N=14, both d), run_match (d=3) and find_triples (d=2). Cross-references and constants (0.4435, 0.5618, z_16, N=612 and 621) are right. Exceptions: findings 3, 4, 10, 11.

---

## Not checked

- Proofs of Sections 2, 3, 6, 7 and of Lemma 5.3 (assigned to the other referee). I used Lemmas 3.1–3.4 as black boxes and only checked that they are applied correctly in Section 4.
- The full 16-branch run: I re-ran 10 of its 1120 index triples and the complete 7-branch version.
- The correctness of Arb and python-flint.
- The nonlinear test of (4.5) for d=3. For d=3 I tested the multipliers, and the axisymmetric two- and three-domain problems with the exact solver.
- `find_triples.py` for d=3.
- The background papers beyond titles and authors, except [WY], of which I read the introduction, Section 2, 3.1, Section 4 and the conclusion. Facts from the proof of [WY, Theorem 4.6] used in Section 7 were not checked.
- The completeness of the novelty search.
- Everything added to the working file after v1 was frozen (Proposition 6.1, Section 0.4, the new check scripts).
