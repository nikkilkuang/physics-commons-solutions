# Review D: Section 8, "Explicit error control: a direct proof with rates"

Reviewed file: `drafts/section8_draft.md`, sha256 `000149fd7ef5f393` (first 16 digits; same value at the start and at the end of the review).
Background: `solution/solution.md`, sha256 `2cc5f6636eb5a949` at 17:31 UTC. This file got a new time stamp (17:12) after my first reading (about 17:00). I had not recorded its hash before. The 38 passages I rely on were compared with my first reading and are unchanged.
Start 2026-12-31 16:59:31 UTC. Report finished 17:33 UTC (`date -u`).
Before writing this I did not open `reviews/`, `log.md`, `plan.md`, `status.json`, `README.md` or `scratch_rev*/`.

## (i) Verdict

Proposition 8.1 is proved as stated. Corollary 8.2 (a), (b) and (c) are proved. The second proof gives parts (a) and (b) of the Theorem for every touching pair. I found no gap and no wrong power of δ in the proofs.
One thing must be corrected: the numerical remark at the end of the section, which is not part of any proof, says things that are false for some of the listed cases. All other objections are minor.

## (ii) Objections

**1. Must fix (outside the proofs). Line 186, "Numerical check of the dual identity".** Three parts of the remark do not hold.

- *Wrong power for α = 1/6, θ = (1,1) and (1,2).* The remark says the defect tends to 0 "roughly like δ^(2α)" in all nine cases. The stored local exponents (`num/out_duality_defect.txt`) are +0.81, +0.40, −0.18, +0.08, +0.17, +0.09 for θ = (1,1) and +0.48, +0.54, +0.81, +0.24, −0.14, +0.43 for θ = (1,2), with a change of sign in both cases, instead of 0.33.
  Reason: both test graphs have slope −s₁ at the centre, s₁ = 0.3δ^(1/4). For i ≠ k this enters D_ik at first order (D_21 = 1 − s₁(X−X') + …), so the defect contains c·s₁. I computed c = 0.0298 for (1,1) and 0.0435 for (1,2). The quotient (defect with slope − defect without slope)/(c s₁) is 1.12, 1.08, 1.05, 1.03, 1.01, 1.005 for δ = 1e-3, …, 1e-8, θ = (1,1). For α = 1/6 the term δ^(1/4) dominates δ^(1/3), so the asymptotic rate of this test is δ^(1/4). The script's own control "fixed slope .02" shows the same effect: it tends to +0.0008, and c·0.02 = 0.0009.
  With central slope 0 the exponents for θ = (1,1) are 0.39, 0.37, 0.36, 0.35, 0.33, and similar for (1,2). (`scratch_revD/slope_rate.py`)
- *The controls say nothing for θ = (1,−1).* There 𝒜 is symmetric and λ₂^∞ = 0, so "wrong sign of λ₂^∞" and "𝒜 instead of 𝒜^T" are the original test. I ran them: all three variants give +1.476e-3, +3.373e-4, +7.570e-5 at δ = 1e-4, 1e-6, 1e-8. The stored controls were run only for α = 1/6, θ = (1,2). (For θ = (1,1) I get constant defects −0.22 and −0.056, as claimed.) (`scratch_revD/controls.py`)
- *The values at δ = 1e-9 are rounding noise for α = 0.05 and 0.1.* For α = 0.05, θ = (1,2), changing the inner quadrature from 14 to 16 to 20 nodes gives −2.5e-3, −9e-4, +3.4e-3. At 1e-7 the values are stable to about 1 %, at 1e-8 to about 25 %. (`scratch_revD/noise.py`)

  It should also be said that the script uses P without the cut-off χ_R, and the velocity of the two arcs only (u^{ext} = 0).

  *Repair.* Either rerun with central slope 0, or write for example: "`num/duality_defect.py` evaluates dP/dτ (without the cut-off χ_R) for two explicit arcs with bumps on both, from the undifferentiated velocity of these arcs. For α = 0.05 and 0.1, and for α = 1/6 with θ = (1,−1), the defect decreases roughly like δ^(2α) down to δ = 1e-8. For α = 1/6 and θ = (1,1), (1,2) it falls below 1e-4 without a clean rate, because the central slope 0.3δ^(1/4) of the test graphs contributes a term of order δ^(1/4). For α = 1/6, θ = (1,2) it stays at −0.33 if λ₂^∞ has the wrong sign and at −0.08 if 𝒜 is used instead of 𝒜^T."

  The underlying claim is right. I evaluated the right side of (8.7) independently and without cancellation (`scratch_revD/defect_clean.py`): with central slope 0 the exponents at δ = 1e-9 to 1e-11 are 0.100, 0.200–0.201, 0.335–0.343 for α = 0.05, 0.1, 1/6 and all three θ.

**2. Minor. Line 7, "but not (3.13)".** This is not accurate. Step C(2) takes the value of λ₂^∞ from (3.13b); C(1), C(2), C(3) use the estimate (3.14), and C(3) follows the proof of (3.13c). All of these are in Step 5. What is not used are the *limits* (3.13a–c).
*Repair:* "from Step 5 only the notation K₀, K₁, K_ik, a, λ_i^∞, the value of λ₂^∞ and the elementary bound (3.14), with |X| in place of C(R₀); none of the limits (3.13), no compactness, no inductive Claim." In line 9 the symbols K₀, K₁, K_ik and a should be credited to Step 5, not Step 6.

**3. Minor. Step B, conditions that are used but not mentioned.** All of them hold for small δ, but a reader has to find them.
- (B1): (F3) is stated for T ≤ 1.
- (B3): the formula of part (iv) needs UT + 2δ^(1/2) ≤ r/2 and T^(2/3) ≤ r/2.
- (B4), second claim of (8.5): it is a statement about *every* x with |x−c(t)| ≤ ½δ^(2/3). One must say that a solution x(·) on [0,t] ending at this x exists (solve backwards, Peano; it stays in |x| < r), as in Lemma 3.5.
- (Q2), (Q3) make sense only if δ^(2/3) ≤ r₀.
- Lemmas 3.2, 3.3 and (3.4)–(3.6) enter through the proofs of Lemmas 3.5 and 3.6 but are not named. One sentence is enough: they hold for each single solution as soon as Lemma 3.1 holds, and contain no limit in j.

**4. Minor. Line 26, "then Λ is a power of n".** Proved is a lower bound: if ω ≤ Cδ^κ, then Λ ≥ c n^{min(α²/10, κ/4)}. It would be fair to add how weak this is numerically: α²/10 ≤ 1/360, so even Λ = 10 needs n ≥ 10^(10/α²) ≥ 10^360. The result is an asymptotic statement, and the word "explicit" could otherwise suggest more.

**5. Minor. Line 3, "the errors vanish as δ → 0, by compactness".** In Section 3 the errors (3.13) vanish because of (3.11), without a rate. Compactness is used afterwards, to pass to the limit in W. *Repair:* "Section 3 shows that the errors vanish, without a rate, and then passes to a limit by compactness."

**6. Minor. Corollary 8.2.** C_* is not introduced there. Say that it is the constant of Proposition 8.1; by Step A it depends only on α, θ, φ. In the proof of (a), "(Q0) was checked in 4.1" is true for (H0) only; the bounds by A₀ and f₁(0) = 0 are obvious but were not stated in 4.1.

**7. Minor, when merging into `solution.md`.** Section 4.2 (last paragraph: "The thresholds ξ_n come from a compactness argument and are not explicit") and Section 7 ("The thresholds in (b) are not explicit") need a pointer to Section 8, since Corollary 8.2(c) gives an explicit sequence. Section 6 should list the two new scripts, and the copies in `solution/code/` are missing.

**8. Minor. Notation.** In (B4)(iii) x' is an integration variable, while a few lines earlier x' = u₁(…) is a time derivative. T is both the final time and the transpose. In line 53 the Kronecker symbol δ_ik stands next to the gap δ.

**Optional improvement (no objection).** The datum in (c) depends on α through L. With x_k = 2^(−(k+3)²) one gets b_kΛ_k ≥ ½ε₂ 2^{α²(k+3)²/5 − k} → ∞ for every α > 0. The sequence is admissible: x₁ = 2^(−16) ≤ r₀/8, x_{k+1} ≤ x_k/4, and x_k ≤ 2^(−9) gives (4.2) as in the text (checked in multiprecision arithmetic for k ≤ 59, `scratch_revD/optional.py`). So one datum works for all α ∈ (0,1/6] and all θ₁θ₂ > 0.

## (iii) Re-derived and confirmed

**Step A**
- 𝒜_ik = −σ_kθ_kK̂_ik + λ_i^∞δ_ik, and hence (8.2), including both signs.
- exp(iξ𝒜^Tτ') and exp(−iξ𝒜^Tτ₁); (N^T)₂₂ = −n₀; the two minus signs in (8.4) (from φ'' and from Ψ̂₂) cancel, and the n₀ term is purely imaginary, so it drops out.
- (8.1) is solvable for |b| ≤ 1 and large M; τ₁ ≤ C log M; e^{ρ₁τ₁} ≤ CM^(5/2), where |b| ≥ 1/M is used.
- (8.3), including K_ik∗ψ_i' (K̂_ik is smooth near ±B) and the factor (1+τ₁)³.
- Numerically, with matrix exponentials and a φ that is not even: (8.4) to 5e-15 for 4 parameter sets and τ₁ ≤ 60; the ratio in (8.3) stays bounded. (`check_stepA.py`)

**Step B**
- (B1): the bound U does not depend on M; ℓ_* ≤ CM².
- (B2): I went through the proof of Lemma 3.1 with M → ∞. The slope bound is A₀δ^(1/4) + 1/64 ≤ 1/32 on [−r₁,r₁]. The only condition involving M or T is 2UT ≤ ε₀ℓ₀/4, that is TM² ≤ 1/C. The topological part (iii) has no constant depending on M. So r depends only on r₀, A₀.
- (B3): powers and window.
- (B4)(i)–(iv): the constant C₀ = 4+4A₀, the split at |x−x'| = δ^(1/2) (it gives δ^(−α)G), the bootstrap for G. The slope constant is 2.1 + 2.83M ≤ 8M.
- (B5): |c+δX| ≤ UT + δ^(1/2) for |X| ≤ R₂, which lies inside the window of S. D_21 → 1 and D_12 → −1, with an error that is first order in the slopes.

**Step C**
- (8.7) by hand from the first formula for dI_i/dt. It is an exact identity, and I tested it as such at finite δ: the undifferentiated velocity against the assembled right side (W·E, Q, e_i), 5 parameter sets including two negative strengths and opposite signs. Agreement to 1e-10 or better. (`check_87.py`)
- P ∈ C¹: from the first formula for dI_i/dt, Lemma 3.2 and the smoothness of ψ in τ.
- The gap is ≥ δ/4 on c + δ supp ψ̃_i, because 2Rδ ≤ ½δ^(2/3). This is all that (3.6) needs; no information on the gap at far X' is used.
- (1): the decomposition; (8.9) (second order in S for i = k, first order for i ≠ k); Young's inequality with R₂^(1−2α); the far part |X'| > R₂, including X' outside J, where k̃_ik = 0 but K_ik∗ψ̃_i' is not.
- (2): the formula for λ_i^∞ at every X, near and far part, R₂^(−2α) = δ^(α²/2).
- (3): near and far part. This is the only place in Steps B–D where α ≤ 1/6 is used beyond α < 1/4.
- (4): both parts of e_i, M³δ^(2α).
- All comparisons of powers of δ in Steps B–D, for 600 values of α in (0,1/6]: no violation. (`exponents.py`)

**Step D**
- From 2c₂M ≤ C(Mδ^(α²/2)+ω)M³ to 2c₂ ≤ C(δ^(α²/5)+ω^(1/2)). This is false for small δ, ω, uniformly in b: b enters only through 1/M ≤ |b| ≤ 1 in the choice of τ₁, and its sign plays no role.

**Dependence of constants.** Every quantity in Section 3 that depends on M, b, τ₁ or on a limit has an explicit replacement:

| Section 3 | Section 8 |
|---|---|
| j₀ in Lemma 3.1 | TM² ≤ 1/C (B2) |
| (3.2) | (B3) |
| ρ_ε, j_ε in Lemma 3.4 | ε ≤ Cδ^(α/2) in (B4)(iii) |
| "ε depending on τ₁" after (3.9) | εT ≤ Cδ^(2α)δ^(α/2) log(1/δ) in (B4)(iv) |
| (3.8), (3.11) | (8.5), (8.6) |
| C(ψ,r,ℓ_*,M) in (3.12) | CM³δ^(2α)𝒩 |
| (3.13a–c) and compactness | (8.8); no limit is taken |

**Corollary 8.2**
- (a): (Q0)–(Q3) for z^δ; A₀ is uniform in δ; δ ≤ 1/Λ(δ). Theorem 1.6 applies because the curves have positive distance (for θ₁θ₂ > 0 the other patch is not in Σ_λ). Both cases for T_δ, the second one by (1.8). The case of bounded curvature (3/32 > 1/360).
- (b): the box constants (13/128 + 1/181 = 0.107 ≤ 1/8), (Q1) through ε₁x_k² ≤ δ_k, (Q2), (Q3); the window meets no other bump; A₀ is independent of k; the final contradiction for every T > 0.
- (c): in multiprecision arithmetic for α = 1/6 and 0.1: normal form with r₀ = 1/34, x² ≤ g ≤ 2x², admissibility, (Q1), (Q2), Λ_k = δ_k^(−α²/10) and its lower bound, b_kΛ_k → ∞. The datum does not involve θ; only the index from which Proposition 8.1 applies does. (`check_c.py`)

**Second proof**
- (a): choose δ_n with Λ(δ_n) ≥ n and C_*δ_n^(2α) log Λ(δ_n) ≤ 1/n.
- (b): the order of choices is right. ε₁, ε₂ are fixed first, and the closeness is uniform over admissible sequences. Then x_k is chosen depending only on x_{k−1}, k, z⁰ and the fixed ε₁, ε₂, φ. Λ_k depends only on x_k. I also re-derived that all small x satisfy (4.2).

**End-to-end check along a nonlinear flow** (`nonlinear_pairing.py`): two discs at distance δ with a bump, α = 1/6, b = 0.1, τ₁ = 6, dual function of Step A. P(0) = b·(8.4) to 2e-4. At δ = 1e-6, P(τ)/P(0) stays in [1.000, 1.017] for θ = (1,1) and in [0.999, 1.024] for θ = (1,2). At δ = 1e-5 it stays in [0.96, 1.03] for (1,1) but drops to 0.11 at the final time for (1,2); at δ = 1e-4 conservation is lost before τ₁ in both cases. This supports the signs, the frame c(t) and 𝒜^T. It does not test the exponents: φ has support (−6,6), and the cut-off is R = 140 instead of δ^(−α/16).

## (iv) Not checked

- The proof of Theorem 1.6 and of (1.8) in [JZ]. I only compared their statements, Definition 1.5 and (1.4) with the use made of them.
- Sections 1–4 as a whole. I re-derived what Section 8 uses: (F1), (F3), Lemma 3.1 with its quantifiers, (3.6), Lemma 3.5, (3.12), (3.14), the algebra of Step 6, and (4.2).
- The size of C_* and ε_*, and whether the exponents can be improved.
- The numerical scripts in `num/` other than `duality_defect.py` (partly rerun, reproducible) and `dual_function.py` (read, not rerun; my `check_stepA.py` covers the same identities).
- Novelty and references.
