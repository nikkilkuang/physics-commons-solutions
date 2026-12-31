# Final review 1: Sections 0, 1, 2, 3, 5.1, 5.2, 6, 7

**The reviewer is an AI agent (Claude) that started with a fresh context. No human referee took part. This report does not replace a check by a human expert.**

* **Document:** `reviews/solution_reviewed_v1.md` ("v1") and `README.md` (state of 2026-12-31, 06:04).
* **My part:** Theorem A(a), (b), (c), Theorem B, Theorem C, Lemmas 2.1–2.3, 3.1–3.4, 5.2, 5.3, 7.1–7.4, Remark 7.5, and the statements in Section 0 and the README. Theorem 4.1 and Proposition 5.1 are black boxes here; I checked only that they are applied correctly.
* **Versions:** `solution.md` was changed while I worked. It is now identical to `solution_reviewed_v2.md` ("v2"). For every finding I say whether it is still present in v2. I have **not** refereed the text that is new in v2 (in particular Proposition 6.1), except the new derivation of (1.3) in Section 1.2.
* Line numbers are those of v1; v2 line numbers are given where the text is still there.

## Verdict: PASS WITH FIXES

I re-derived every proof in my part and looked for an error. I found no error, and no gap except one derivation that is missing in v1 (finding 4; the relation is true, and v2 contains the derivation).

* Theorem A(a), Theorem A(c), Theorem C and Lemmas 5.2 and 5.3 are proved as stated.
* Theorem A(b) is proved as stated, provided Theorem 4.1 and Proposition 5.1 hold. These two are used only for lambda in Lambda_3.
* Theorem B is proved as stated, given [WY, Theorem 4.6] and its proof.

The other findings concern the description of what is proved and what is open, and small points. No finding affects the truth of a theorem in my part. Finding 2 affects the second sentence of Theorem D as it is stated in v1.

## Findings, most serious first

| no. | subject | severity | affects a theorem? | in v2 / current README |
|---|---|---|---|---|
| 1 | lists of open cases are too short for lambda != 1 | moderate | no (scope) | **still present** |
| 2 | second sentence of Theorem D | moderate | yes, Theorem D in v1 | mostly repaired |
| 3 | headline wording | minor to moderate | no | partly repaired |
| 4 | relation between B_i and (1.3) not derived | minor | no (the relation is true) | repaired, one reference missing |
| 5 | "(H) can fail" is not shown for a pair | minor | no | still present |
| 6 | one hypothesis of Theorem A(c) is redundant | optional | strengthens A(c) | still present |
| 7 | README: "the last question in [WY]" | minor, factual | no | still present |
| 8 | "Lambda_3 is not empty" rests on a script outside `code/` | minor | no | still present |
| 9 | small corrections (a)–(e) | cosmetic | no | still present |

### 1. The lists of what is *not* proved are too short for lambda != 1 (moderate)

**Place.** Section 0.3, third table row (line 52): "for three domains that are all far from spheres". Section 9, "Not settled", first bullet (line 557; v2 line 611): "We do not exclude three domains that are all far from spheres". README, "Limitations", first bullet: "Nothing is proved for three domains that are all far from spheres (for any q)".

**What is wrong.** These sentences say that the open case is the one in which *all three* domains are far from spheres. For lambda != 1 much more is open:
* Theorem A(a) and (b) assume that all three domains are near-spherical. Theorem B(a) excludes only a third *near-spherical* domain.
* So for every lambda != 1, a triple with one or two near-spherical domains and at least one that is not near-spherical is not excluded. In particular, a third realization of the far field of a Wu–Yang pair by a domain that is not near-spherical is not excluded.
* For lambda = 1, Theorem A(c) needs one near-spherical domain and the other two in the class K(S, eta_0).

The table row also omits two cases that the theorems exclude by hypothesis: non-resonant radii that are not regular, and lambda -> 1 with lambda != 1. Non-regular, non-resonant radii do exist for d = 3: at s = 6.62675486..., lambda = 1.50367833... one has G_2(s) = K_3^-(s) = 0, all mu_n(s) != 0 (minimum 0.516), and kappa = Y_{2,±2} is in the kernel of (I_s).

**Effect.** No theorem is affected. A reader of the list would wrongly conclude that a triple with two near-spherical members is excluded for all lambda.

**Fix.**
* 0.3: "absence of three such domains (i) for lambda != 1, as soon as one of the three is not near-spherical; (ii) for lambda = 1, if none is near-spherical or one of the other two is not in K(S, eta_0); (iii) near resonant radii and at non-resonant radii that are not regular; (iv) uniformly as lambda -> 1, lambda != 1; (v) for lambda in Lambda_3 with a radius > 51" (and the bounded-q item of v2).
* Section 9: add "For lambda != 1 we do not exclude that the far field of a Wu–Yang pair has a third realization that is not near-spherical."
* README: "For lambda != 1 nothing is proved as soon as one of the three domains is not close to a sphere; for lambda = 1 nothing is proved if none of them is."

### 2. Theorem D, second sentence, says more than Section 8 proves (moderate in v1)

**Place.** Section 0.2, Theorem D (line 44): "The defect is one real number for every angular order, i.e. one real function on the sphere". Also 0.3, row 1 (line 50, "proved analytically") and Section 9 (line 553, "misses exactly one real number for each angular order").

**What is wrong.**
* (a) The hypothesis "non-resonant radii" is missing. Section 8.1 needs it, because (8.1) is not defined if b_n(r_j) = 0 or mu_n(r_j) = 0.
* (b) The sentence rests on Proposition 8.1. In v1 this assumes G_n(r_j) != 0 for all n and j, which is known only for r_3 < z_16 and only by the computation. So in v1 the sentence is not proved for all matched triples, and it is not purely analytic.
* (c) The functionals Lambda_m exist for m >= n_0 + 1, and finitely many further conditions remain. This is not "one number for *every* order".

**Effect.** The first sentence (infinite codimension, by the count 4N+2 against 3(N+2)) is correct for non-resonant radii. Only the second sentence is affected.

**Status in v2.** (b) and (c) are repaired in Theorem D and Proposition 8.1. Point (a) remains, and Section 9 (v2 line 607) still says "exactly one real number for each angular order".

**Fix.** Theorem D: "At three concentric balls *of non-resonant radii* with common static fields ...". Section 9: "one real number for each angular order, up to finitely many numbers".

### 3. Headline wording (minor to moderate)

**Place and problem.**
* Subtitle (line 3) and introduction (line 8, "We prove that this mechanism cannot give a third domain"): unconditional, while lambda in Lambda_3 with a radius > 51 is not covered. *Repaired in v2.*
* Section 9, first bullet (line 551; v2 line 604): "does not produce a third domain" and "no configuration of three near-spherical domains with non-resonant radii works for large q". The threshold q_0 depends on lambda and on the compact set K, so there is no single "large q" for all non-resonant radii. *Still present.*
* Section 9, last paragraph (line 561; v2 line 615): "What a construction of three domains would need. By Theorem D, one more free real function ...". Theorem D concerns only perturbations of three concentric balls. *Still present.*
* README, Theorem B: "the far field of a Wu–Yang pair comes from exactly the two known near-spherical domains". This can be read as uniqueness among all domains. *Still present.*

**Effect.** None on theorems.

**Fix.** Section 9: add "with radii in a fixed compact set (q_0 depends on this set and on lambda)", and write "What a construction *near three concentric balls* would need". README: "For large q, the two known domains are the only *near-spherical* domains (radius in a fixed range) with the far field of a Wu–Yang pair; for lambda != 1 other domains are not excluded."

### 4. The relation between B_i and the response (1.3) is not derived in v1 (minor)

**Place.** Section 3.3, sentence before (3.4) (line 202): "For Y in H_n, B_i(kappa,Y) is -mu_n s^{-(n+p+1)} times the L^2-product of Y with the first-order response (1.3)". The only support is a reference to two scripts.

**What is not justified.** [WY, Lemma 4.1] treats axisymmetric displacements. The document uses (1.3) and this relation for every kappa in L^2(S^{d-1}) (Lemmas 3.3, 3.4, 7.4).

**Effect.** The relation is true, so no theorem is affected, but the proof of Lemma 3.4 depends on it.

**Status in v2.** Section 1.2 now contains a derivation for all harmonics. I checked it by hand and with sympy (`m1_final_facts.py`): the two jump conditions, the formula for e_n, and the constants c = -(n+p) and c = n are correct.

**Remaining fix.** In Section 3.3 (v2 line 221), refer to this derivation: multiplying the formula for e_n by Y and integrating by parts once gives B_i(kappa,Y) = -(mu_n/s) ∫ Y e_n.

### 5. "(H) can fail at special parameters" is not shown for an admissible pair (minor)

**Place.** Section 7.3, after (H) (line 473; v2 line 525).

**What is wrong.** (H) is a condition on an admissible *pair* (r, R). The example is a single radius, s = 6.62675486..., lambda = 1.50367833.... Every radius with the same (A, C) is a positive root of the polynomial (2.3). Its other positive roots are s = 0.70703 and s = 7.48024 (`f2_partner.py`). Neither is a true compatible radius (C differs by 473.8 and 27.1). So this radius has no partner, and the example does not show that (H) fails for a pair.

**Effect.** None. (H) is a hypothesis, and it holds for all lambda outside a countable set.

**Fix.** "At a single radius the condition can fail, e.g. ...; this radius has no partner. We do not know an admissible pair for which (H) fails."

### 6. One hypothesis of Theorem A(c) can be dropped (optional)

**Place.** Theorem A(c) (line 33): "such that r *and every other radius with the same static parameters* is non-resonant"; used in Section 7.2 ("By the choice of R_1, s is non-resonant").

**Remark.** The words in italics are redundant. If the two equal numbers are s_2 = s_3 = s != r, then B_s is the limit D_2^*, and 1 is not in its Dirichlet spectrum. So b_n(s) != 0 for all n >= 0. For lambda = 1 and n >= 1, mu_n(s) = s b_{n-1}(s)/b_n(s) != 0. Finally mu_0(s) != 0: for d = 2 because b_1(s) != 0; for d = 3 because compatibility with a finite A gives c_0 b_0(s) mu_0(s) = E_0(s) + s E_0'(s) = 1. So s is non-resonant.

**Effect.** With this remark R_1 can be any compact set of non-resonant radii. The README sentence on lambda = 1, which omits the hypothesis, then becomes exact.

### 7. README: "The last question in [WY]" (minor, factual)

**Place.** README, "Which open part it addresses".

**What is wrong.** The question on three domains is the *second* of three questions in [WY, Section 7]. The last one asks whether two linearly independent incident directions determine the domain. The quotation itself is correct.

**Fix.** "The second question in [WY, Section 7]".

### 8. "Lambda_3 is not empty" rests on a script outside `code/` (minor)

**Place.** Section 0.2 (line 36), Remark 2.4(1) (line 154); README, "Files": "`code/cert_triples.py` is the only one used in a proof"; Section 10: "the only computation used in a proof".

**What is wrong.** The claim that matched triples exist is proved by interval arithmetic in `reviews/scratch_M2b/v10_certify_triple.py`. This file is not in `code/` and is missing from the table in Section 10. I read and ran it: it is a correct Krawczyk test in Arb, and it certifies one triple for d = 2 and one for d = 3.

**Effect.** None; no theorem needs the claim.

**Fix.** Copy the script to `code/`, list it in Section 10, and write "the only program used in the proof of a theorem".

### 9. Small corrections (cosmetic)

* (a) **Section 5.1, before (5.2)** (line 344; v2 line 364): "the three values of A agree if and only if (5.2)". For d = 3 the common value H = 0 means A = infinity (mu_0 = 0, E_0 = 1/rho), which is not a matched triple. Lemma 5.3 uses only the direction "matched triple implies (5.2)", and Step 1 shows h > 0. Add one sentence.
* (b) **Remark 7.5** (line 491; v2 line 543): "r ~ N^{7/10}, R ~ N" should be "≍". Cite [WY, Lemma 5.2] for y(r) -> 0, y(R) -> infinity and R^2/y(R) -> 0.
* (c) **Section 1.4** (line 90; v2 line 109): add the compactness of classes of domains with uniform C^{2,alpha} bounds (used in 7.2), and the local bound of the sup norm by the L^2 norm (used before the Schauder estimates in Lemma 3.1).
* (d) **Theorem B(b)** (line 40): S and eta_0 are not quantified. Write "for all S > 1, eta_0 > 0 there are tau_0, eps_0 > 0 ...".
* (e) **Section 0.1**: "regular" is used in the statement of Theorem A(b) but defined only through Section 3.3. A one-line description of (I_s) would make Section 0 self-contained.

## The eight items

Scripts are in `reviews/scratch_final1/`, their outputs in the subdirectory `out/`. Computations are floating point unless "Arb" is stated; they support the hand checks and are not proofs.

**1. Lemma 5.3 — correct.**
*By hand:*
* Step 1: Descartes' rule (with multiplicity) and Rolle give one simple critical point in each gap for d = 2, and h > 0 with exactly three simple roots for d = 3. The signs used follow. The chains of inequalities need only d(sigma_m)/dC > 0 and the monotonicity of psi_C and H_C in s; both hold.
* Step 2: lambda stays away from 0 by Lemma 5.2(ii) (r_3 < z_{m_3}) and away from 1 by 5.2(i), and C is bounded above by 5.2(i). For C -> 0: if r_1 -> 0, then mu_1(r_1) tends to d-1+lambda_*, while (5.3) forces 1-lambda_* (d = 2) or 2(1-lambda_*) (d = 3), which is impossible. Otherwise the three limits are positive, distinct and not zeros of b_1, and the C = 0 function would need two critical points but has one.
* Step 3: Z is compact inside the open region (0,1) x (0,infinity), so the graph through a point with maximal lambda really continues to larger lambda. The contradiction is valid.
* Equivalence with "matched triple": only the direction that holds without exception is used (finding 9a).

*By computer:* my own solver gives exactly one solution for each of the 35 + 35 index triples with m_3 <= 7, and no violation of Step 1 (`b1_triples.py`). 1157 random algebraic cases with three solutions: no violation. Ten index triples per dimension with m_3 up to 120: all bounds of Lemma 5.2(i) hold (`k1_lemma53_extreme.py`). All constants of Lemma 5.2 are certified with Arb (`d1_lemma52_arb.py`).

**2. Theorem A(a) — correct.** Lambda = Lambda_1 ∪ Lambda_3 is countable and does not contain 1. *Lemma 3.4, by hand:*
* G_n(s) != 0 for large n (because Y_0 != 0, because b_1(s) != 0), so the support of kappa is finite. This holds for all kappa in L^2, not only axisymmetric ones.
* The largest index N works, because |x|^2 is a prime element of the ring of real polynomials and divides neither x_1 nor a non-zero harmonic polynomial (for complex Y take real and imaginary parts). So the order-(N+1) part of cos(theta) Y is not zero.
* N = 1 is excluded by G_1 = -Y_0 s^p. The limits of f_N as s -> 0 are correct for N = 0 and N >= 2 (sympy), so f_N is not identically zero and has countably many zeros.

If K is a compact set of non-resonant radii and lambda is not in Lambda, all radii in K are regular, so {lambda} x K satisfies the hypotheses of (b). The step with three different radii is then empty, so no computer result is used.

**3. Lemma 3.3 — correct.** *By hand:*
* Identity (3.5) with its signs, and its right side.
* The main term from both sides (kappa > 0 and kappa < 0), using d_nu E^- d_nu w^+ = d_nu E^+ d_nu w^-.
* The error terms in (3.6).
* The Whitney extension: the 2-jet is compatible, and the second normal derivative is free.
* (DN) by interpolation.
* The case lambda = 1, and the case lambda_* != 1 with the Robin problem, the finite set Z and the compactness of kappa/||kappa||.
* The passage lambda_k -> lambda_*: eta_k -> eta_* is absorbed because |eta| stays away from 0. The mixed case lambda_k -> 1, lambda_k != 1 is correctly excluded.

*By computer* (`h1_identity35.py`, d = 2, kappa with changing sign, i = 0, 1): the two sides of (3.5) agree to a relative error between 4.7e-9 and 6.8e-6. The main term s^{d-1} B_i is correct with an error proportional to the size of kappa.

**4. Lemmas 3.1 and 3.2 — correct.** *By hand:* the DN multipliers and their limits (d = 2, n = 0 separately), the trivial kernel including b_n(s) = 0, gamma_n, the logarithmic normalization for d = 2, (3.1)–(3.3), the convergence of the canonical fields. For Lemma 3.2: the translation argument, a^k - a'^k -> 0, and the non-vanishing far field (A(s) != 0 for d = 3, a_00 != 0 for d = 2).
*By computer:*
* d = 2: my own scattering solver (`e1_direct2d.py`). For disks the error in the first formula of (3.1) is proportional to eps^2. For disks with a small perturbation without symmetry, the canonical fields converge to the static fields on both sides of the boundary, and the response (1.3) is confirmed for cosine and sine parts.
* d = 3: exact solution for balls with 50 digits (`l1_d3.py`). (3.1) and (3.2) are confirmed.

**5. Theorem A(c), Lemmas 7.1–7.3 — correct.** *By hand:* boundedness and limit of the canonical fields, 0 in D^*, the expansion about a shifted centre (all multipoles are non-zero, so mu_n(s) = 0 for all n >= 1, which is impossible), the rotation argument for lambda = 1, the compactness of the class K(S, eta_0), the stability of the Dirichlet spectrum, and the use of Theorem C for lambda = 1. R_1 is used correctly, and part of its definition is redundant (finding 6). The formula mu_n = s b_{n-1}/b_n for lambda = 1 is confirmed numerically (`i1_lambda1.py`).

**6. Theorem B — correct, given [WY].** I compared the facts with the tex file:
* (7.1) and (7.2) are the conditions of [WY, Lemma 4.3], with K_n^± = G_{∓,n}. The definition of "admissible" agrees.
* Facts (i) and (ii) are in the *proof* of [WY, Theorem 4.6], not in its statement, as the document says. Fact (iii) follows from Lemma 3.2.
* Lemma 7.4: all cases for n' are correct, and the azimuthal decomposition is complete. (7.3) is correct (sympy).
* Remark 7.5: both contradictions are correct, and the inputs follow from [WY, Lemma 5.2].

*By computer:* 112 (d = 2) and 111 (d = 3) common zeros of G_n and K_{n+1}^- with s < 30: none has lambda < 1 and mu_1 < 0, in agreement with Lemma 7.4(b) (`f1_H.py`). For 73 (d = 2) and 71 (d = 3) matched pairs with M > R^d, (7.1) and (7.2) are non-zero, and the smallest singular value of (B_0, B_1) is at least 1.79e-2 and 7.7e-3, so all these radii are regular (`g1_wypairs.py`).

**7. Section 2 / Theorem C — correct.** *By hand:* every sign and every count for d = 2, 3, for C < 0, C = 0, C > 0 and lambda < 1, = 1, > 1, and Lemmas 2.1–2.3. *By computer:* the identities (2.1)–(2.5) with sympy (`a1_symbolic.py`). For 6000 random (lambda, C) in each dimension (`c1_counts.py`) the maximal counts are 2 (C < 0), 3 (C > 0, lambda < 1) and 1 (C > 0, lambda >= 1, s >= s_c). Remark 2.4(2) on degenerate fields is also correct (`j1_degenerate.py` and notes, 1.6).

**8. Statements in Section 0 and the README.** Theorems A, B and C state what is proved. The exceptions are findings 1–3, 7 and 8. The README is open about the missing human check, the non-explicit thresholds and the computer-assisted part. The question of PC-91502 is correctly described as open.

**Application of the black boxes (Section 6) — correct.** For three different limit radii the triple is matched, lambda_* is in Lambda_3, s_3 <= 51 < z_16 = 51.0435..., and Proposition 5.1 gives (N1)–(N5) at the limit parameters. After the common translation the domains converge to concentric spheres as Theorem 4.1 requires.

## Not checked

* The proofs of Section 4 and Section 8, and Section 5.3 with the certificate program and its output (assigned to another referee). I used only their statements.
* Text that is new in v2, in particular Proposition 6.1. Exception: the derivation of (1.3).
* The proofs in [WY], apart from the passages quoted in Section 7.3 and Remark 7.5.
* Numerical tests of Lemma 3.1 for non-spherical domains with d = 3 (checked by hand only).
* The run times and stored outputs in Section 10, except the scripts named below.
* The novelty and literature claims.
* `cert_review.md` and `final_review_2.md` (not read). I read parts of the reviews of M2 and T2 and the review of T3, after my own derivations.

## Files

* I wrote only this report and `reviews/scratch_final1/`.
* Scripts of the authors that I ran, all consistent with the text: `check_T1.py`, `check_T1_shape.py` (seed 77, 1200 samples), `check_T3.py`, `check_H.py`, `check_H_example.py`, `check_lemma52.py`, `check_lemma53.py`, `check_response.py`; and `reviews/scratch_M2b/v10_certify_triple.py`.
