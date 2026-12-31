# Review B: statement, construction of the data, remarks (Sections 0, 4, 5, 7)

Reviewed version: `solution/solution.md`, md5 `fe11282bf5798c98cb42588eb7e29bb6` (file time 14:55). The file changed (14:47 -> 14:55) while I was reading. I re-read Sections 0-2 and 4-7 in the new version; Sections 0, 2 and 4 read the same as before, and `log.md` says Sections 0-4 are unchanged. Section 5 is reviewed in its new form.
Proposition 2.1 is taken as given. I read Section 3 only to see whether its proof uses a property of the data beyond (H0)-(H3). I found none, but that is not a verification of the proof.
I did not check the table in Section 6. I have not read review A.

Numbers "(1.x)", "(5.1)", "(6.10)", "Prop. 6.4" etc. refer to the PDF numbering of arXiv:2509.01687 = [JZ].

---

## (i) Verdict

**No gap found.** Given Proposition 2.1, Section 4 proves (a) and (b) as displayed, for every touching pair, and the Theorem answers the question of `task.md` with "yes". Part (b) alone suffices for that.

Two statements *outside the proof* must be reworded, because they say more than is proved (Objection 1) or are wrong for θ₁ = θ₂ (Objection 2). All other objections are minor.

---

## (ii) Objections

### Must fix

**1. Section 0: heading of (a), and "continuous dependence fails at every touching datum". Also missing in Section 7.** Severity: must fix (wording of the claim; the displayed inequality and its proof are correct).

- "The solution map is not continuous at z⁰" has no meaning as written. The target topology is not named, and the map is not defined at z⁰ if z⁰ has no H² patch solution, which by (b) happens on a dense set.
- What is proved: for all T > 0, R < ∞ and every H²-neighbourhood 𝒰 of z⁰ there is a separated exterior pair in 𝒰 whose solution does *not* both exist on [0,T] and satisfy ‖zᵗ‖_Ḣ² ≤ R there. This is failure of local boundedness of H² → L^∞_t Ḣ².
- What is not proved: discontinuity in sup_t d_F, or in the quantity D of [JZ, Prop. 6.4, (6.10)], which is the only stability estimate for (1.7) I found in [JZ]. The bump has height bδ^(3/2), so the inflation may be invisible in d_F. A reader who takes "continuous dependence" in the metric of Definition 1.5 will object.
- I found no statement in [JZ] on continuity in H² for θ₁θ₂ < 0 either. They do prove local boundedness: T₀ in (5.1) and the bound in Lemma 5.1/Prop. 5.2 depend only on α, |θ|, W₀, L(z⁰), and L contains 1/Δ(z₁,z₂) only when 2 ∉ Σ¹. So "not locally bounded" is what separates the two signs, and "not continuous" is not.

*Repair.* Replace the heading by "Norm inflation: the data-to-solution map H² → L^∞_t Ḣ² is not locally bounded at z⁰". Replace the summary sentence by: "for every touching z⁰, either z⁰ has no H² patch solution, or it has one, z, and the solutions zₙ of (a) do not converge to z in L^∞((0,T′);Ḣ²) for any T′ > 0". Add to Section 7, not addressed: "continuity in weaker metrics (d_F, or D of [JZ, (6.10)])". README.md already names the topology; solution.md does not.

**2. Section 5, bullet 3 (and the quantifier in bullet 2).** Severity: must fix (one clause; not used in the proof, but it is a statement about other authors' work).

- Bullet 3: "The instability that does cause ill-posedness sits at … frequency δ^(-1), not δ^(-1/2)". For θ₁ = θ₂ this contradicts the parenthesis in bullet 2. There the growth at frequency n = δ^(-1/2) is ~ t n^(2α), which is unbounded in n at every fixed t > 0. So for equal strengths the regime of [JZ] is itself a source of ill-posedness at the linear level, and their heuristic is effective there.
 - Linear flow, θ = (1,1), t = 1: norm/n^(2α) → 2p(1) (1.439 for α = 0.1, 2.708 for α = 1/6; multiprecision, n up to 10^10).
 - Nonlinear periodic contour dynamics (own code), α = 1/6, amplification of ‖f_i''‖_{L²} at t = 1 for n = 16, 32, 64, 128: 4.3, 5.8, 7.5, 9.7.
 - For θ = (1,2), α = 1/6 the claim of transient growth is confirmed: the maxima over t ≤ 1 (larger of the two curves) are 6.6, 5.6, 5.2, 5.1 (the n = 128 run reached t = 0.62, past its maximum).
- Bullet 2: "bounded uniformly in n and t" holds only for n ≥ n₀(θ₁,θ₂,α). For smaller n the wavenumber 3/n lies in the unstable band. For α = 0.1: n₀ ≈ 9.2, 59, 553 and limiting bound 6.16, 42.0, 402 for θ = (1,2), (1,1.1), (1,1.01). Both blow up as θ₁/θ₂ → 1.

*Repair.* Bullet 3: "The instability used here sits at wavelength ~ gap, i.e. frequency δ^(-1); for θ₁ ≠ θ₂ the regime of [JZ] (frequency δ^(-1/2)) gives no unbounded linear growth, for θ₁ = θ₂ it gives algebraic growth." Bullet 2: insert "for n ≥ n₀(θ₁,θ₂,α)".

### Minor

**3. Section 4.1, z₂^δ is a positive simple closed curve.** The text uses "small perturbations in H² ⊂ C¹", but for fixed b (b = 1/n with n small) Ψ_δ∘z̃₂ is not H²-close to z̃₂: the distance tends to ≈ bℓ^(3/2)‖φ''‖ as δ → 0. C¹-closeness is what is needed and it holds. *Repair:* "‖DΨ_δ − I‖_∞ ≤ C(δ + bδ^(1/2)) → 0, so Ψ_δ is an orientation-preserving diffeomorphism of ℝ² for small δ."

**4. Section 0, topology.** "Suitably rotated constant-speed parametrisations" can be read as a rotation of the plane. Write: "the H²-distance of γ, γ′ is the infimum over shifts s ∈ 𝕋 of ‖γ̃ − γ̃′(·+s)‖_{H²(𝕋)}, with constant-speed parametrisations γ̃, γ̃′".

**5. Statement of (a).** It does not say that z⁰ₙ ∈ PSC(ℝ²)² has *disjoint interiors*. This is proved in 4.1, and it is needed for 2 ∉ Σ¹(z⁰ₙ) and for relevance to exterior contact. Add it.

**6. After Prop. 2.1.** "For separated data with gap δ … the Ḣ² norm must exceed M before time O(δ^(2α)log(M/|b|))" holds only for δ small depending on M, b, φ and the family of data, with no rate. As written it covers M ≳ δ^(-1/2), where the argument says nothing.

**7. d_F versus d_H.** (b) excludes solutions in the sense of Definition 1.5, i.e. with d_F. [JZ] also consider (1.7) with the Hausdorff metric, which is a larger class. They prove equivalence only "in the setting of Theorem 1.6", which excludes same-sign touching data. State that (b) concerns the d_F notion, or add a remark if the proof extends.

**8. Section 7, limitations.** Add:
 - (b) gives non-existence on a dense set, not for every touching datum.
 - Solutions with ‖zᵗ‖_Ḣ² unbounded as t ↓ 0 are not excluded.
 - "Those touching data that do have a solution" presupposes that such data exist, which is not shown. Write "if any".

**9. Section 3, Step 6, comparison with [HSZ].** Correct, but "up to normalisation" hides two changes the reader needs: α_HSZ = 2 − 2α, and the opposite sign of θ (HSZ have (−Δ)^(α/2)u = +∇^⊥θ). Gap 1 is 2h = 1.

**10. Section 4.2, order of choices.** Say explicitly that ε₁, ε₂ are fixed before the x_k and that the bound ‖Σβ_k‖_{H²} ≤ Cε₂ is uniform over all admissible sequences. Say that ξ_n depends on n, x₁,…,x_{n−1} and the fixed z⁰, ε₁, ε₂, φ. "(H0): as above" should be spelled out (|f₂| ≤ r₀/32 + ε₁r₀²/4 + max δ_k ≤ r₀/4; nothing changes outside the arc in Q_{2r₀}).

**11. Section 0, "Idea".** "Near a contact there are places where the boundaries are separated by a gap δ → 0" is false inside a contact segment. The gap is created by the perturbation (δV in (a), ε₁x² in (b)).

**12. Suggested addition (not required).** For the *same* curves z̄⁰ of (b) but strengths of opposite sign, Theorem 1.6 gives a unique H² patch solution, since then 2 ∈ Σ¹. Among pairs with disjoint interiors, (5.1) and Prop. 5.2 then give locally uniform existence times and bounds near every touching pair, because L no longer contains 1/Δ(z₁,z₂). This shows in two lines that the same-sign contact is the cause.

---

## (iii) Steps confirmed

**Notions and Theorem 1.6**

- *Definitions.* PSC, ‖·‖_Ḣ² (maximum over patches of the L² norm of curvature), Definition 1.5 ((1.7) for all t ∈ I, one-sided at end points; Ḣ² bound on compact J ⊆ I) and Σ^λ were compared with the tex source. The manuscript uses them unchanged.
- *Σ.* For Ω₁ ∩ Ω₂ = ∅ and θ₁θ₂ > 0 neither clause of Σ¹ contains 2, so Σ¹ = {1}. Theorem 1.6 then requires exactly Δ(z₁,z₂) > 0 and finite Ḣ² norm. Touching same-sign exterior pairs are exactly the excluded case.
- *Sign of (1.6).* Green's theorem gives ∫_Ω ∇^⊥f = ∮ f dz, so (1.5) = +Σθ∮K dz. The manuscript is right, and only sgn(θ₁θ₂) enters the Theorem and Σ.
- *Application in (a).* Restricting a solution to a subinterval gives a solution. If Tₙ > 1/n, a bound ≤ n on [0,1/n] would contradict Prop. 2.1 on [0,δₙ^(2α)τ₁]. If Tₙ ≤ 1/n < ∞, (1.8) gives sup = ∞. Correct.
- *Separated approximants in (a).* Acceptable. Separated exterior pairs belong to the same phase space (pairs of H² patches with disjoint interiors), z⁰ is their H² limit, and ‖z⁰ₙ‖_Ḣ² stays bounded. At separated data Theorem 1.6 gives a local solution, so the failure sits at the touching pair. A reader who insists on touching approximants gets them from (b), with no solution at all.
- *(b) against Definition 1.5.* [0,T/2] is compact in [0,T), so an H² patch solution has a finite bound M′ there, and n ≥ max(M′,2/T) contradicts the choice of x_n. This covers every T > 0, also closed intervals.
- *Answer to `task.md`.* Class of data, sign condition, range of α and notion of H² curve agree. "Local existence fails" is (b).

**Normal form and H² facts**

- *Normal form.* Non-parallel tangents give two half-planes meeting in an open wedge. Both patches below gives (0,−s) in both. f₁⁰ > f₂⁰ somewhere gives points in both. Only one contact point is used, so contact segments, infinitely many contact points and contact sets of positive measure are covered. I looked for a counterexample and found none.
- *H²-smallness.* (h∘z̃₂,₁)'' = h''(z̃₂,₁)(z̃₂,₁')² + h'(z̃₂,₁)z̃₂,₁'' gives the bound. For the reparametrisation s_n, s_n' = |γ̃_n'|/ℓ_n → 1 uniformly and s_n'' → 0 in L², so s_n^{±1} → id in H², and γ̃_n''∘s_n^{-1} → γ̃'' in L². Correct (qualitative, which is all that is used).

**Section 4.1**

- *V.* On Γ ∩ Q_{2r₀}, V·ν is a convex combination of e₂·ν ≥ 0.998 and Ṽ·ν > 1/2; elsewhere V·ν = Ṽ·ν. Correct.
- *Containment.* In local coordinates at x ∈ Γ the normal component of Ψ_δ(x)−x is ≥ c₀δ/2 and Γ deviates from its tangent by O(δ^(3/2)). Hence Ψ_δ(Γ) ⊂ Ω₂⁰, closure Ω(z₂^δ) ⊂ Ω₂⁰, and Ω₂⁰ (open) is disjoint from closure Ω₁⁰.
- *Numerical test* on a non-convex region, V built as in the text: min V·ν = 0.992, distance = 0.992 δ, and constant-speed H² distance/(bℓ^(3/2)‖φ''‖) = 0.99-1.01 whenever the bump dominates and is resolved (δ from 1e-2 to 3e-4).
- *(H0)-(H3).* Points of Γ outside Q_{r₀} move by O(δ), so they do not enter Q_{r₀/2}, and there f₂ = f₂⁰+δ+bδ^(3/2)φ(x/δ). C¹ distance ≤ δ+Cbδ^(1/2). Gap ≥ δ−bδ^(3/2), and gap(0)/δ → 1. ∫_{−R}^{R}δ|(f_i⁰)''(δX)|²dX = ∫_{|x|<Rδ}|(f_i⁰)''|² → 0, and the bump gives bφ'' exactly. All hold.

**Section 4.2**

- *(4.1).* g^♯(x) ≤ 3^(-1/2)|x|^(3/2)‖(g^♯)''‖_{L²(0,x)}. Correct.
- *(4.2) for all small x.* Re-derived: |h| = 8δ^(2/3) gives |(g^♯)'| ≤ δ^(1/3)(1/8 + 2√2 m), then g^♯(x+h) ≥ δ(7/8 − 4m) ≥ (2/3)δ once m ≤ 5/96. The threshold depends only on g^♯. Tested on gaps with infinitely many contact points and with fat-Cantor contact sets, at seven scales (1e-1 to 1e-24): (4.2) fails at the coarse scales and holds at the small ones, as claimed.
- *Admissible sequences.* 5x_{k+1}/4 ≤ 5x_k/16 < 3x_k/4, so the supports are disjoint and avoid 0. On supp β_k the gap is ≥ (2/3 − 1/4)δ_k. ‖β_k''‖ = b_k‖φ''‖. f₂ ≥ f₁⁰ everywhere, with contact at 0. So the final datum is still touching.
- *Quantifiers.* The negation of the Claim yields x_n^{(j)} → 0 with *some* admissible continuation for each j. Prop. 2.1 is applied to this sequence of data with n, b_n, M = n and x₁,…,x_{n−1} fixed. So ξ_n is uniform over continuations and depends only on earlier choices. The full sequence is an admissible continuation at every stage n. No circularity.
- *(H0)-(H3) in the Claim.* Σ_{k≥n}‖β_k^{(j)}‖_{C¹} ≤ Cε₂ sup_{x≤x_n^{(j)}} g^♯(x)^(1/2) → 0. The window [3x_n/4,5x_n/4] misses all other supports. The gap there is ≥ (2/3)δ − b_nδ^(3/2) ≥ δ/2. The background curvature on (0,2x_j) tends to 0 in L². All hold.
- *Explicit check.* Five scales (x from 1.9e-6 to 1.6e-191, high precision) with contact points accumulating at 0 satisfy all conditions.
- *Curvature of the datum.* δ_k^(1/2) ≤ (x_k/4)^(3/4) ≤ C2^(-3k/2), so b_kδ_k^(-1/2) ≥ c2^(k/2) → ∞. Unbounded, as Section 7 says.

**Section 5 and [HSZ]**

- *Bullet 1.* Own code reproduces n^(-2α) d/dt∫f_i''² of `num/out_heuristic_growth.txt` to the 4 decimals compared (n = 16, 64, 128; three α). The rate is proportional to the *other* strength and is zero to rounding for the half-period offset.
- *Bullet 2.* Limit matrix and eigenvalues 0, θ₁−θ₂ are correct. For n ≥ n₀ the flow is bounded for all t.
- *Cross-term remark.* Correct, and it can be made precise: θ₁|W₁|²+θ₂|W₂|² − (4θ₁θ₂/(θ₁+θ₂))(q/(p−a))Re(W₁W̄₂) is conserved (p ≠ a), and for θ₁, θ₂ > 0 it is positive definite iff s² < 0.
- *Bullet 4.* |θ₁||W₁|²+|θ₂||W₂|² is conserved for θ₁θ₂ < 0. The flow norm is ≤ (max|θ_i|/min|θ_i|)^(1/2) for all ξ and t (checked numerically).
- *[HSZ, (4.3)-(4.4)].* With Θ₊ = θ₂, Θ₋ = −θ₁, α_HSZ = 2−2α, 2h = 1 and θ → −θ, their matrix equals −iξ𝒜 plus a multiple iξ(θ₁+θ₂)a/2 of the identity, and their discriminant equals 4ξ²s². Checked from their formulas (3.7), (3.10), (3.13): matrix to ≤ 6e-12, discriminant to ≤ 4e-10 relative. Their criterion (stable if Θ₊Θ₋ > 0) is bullet 4.
- *Matrix 𝒜.* The Jacobian of my own nonlinear contour-dynamics code at the flat strip agrees with −iξ𝒜 to ≤ 3e-9 after removing the common drift. A nonlinear periodic strip with a bump (α = 1/6, θ = (1,1), δ = b = 0.05) follows the linear prediction to about 4% up to τ = 9. The norm has grown only by a factor 1.1 by then, so this tests the linear approximation, not the inflation.

**Section 7.** "Theorem 1.6 is used only in (a)" is correct. (b) uses Definition 1.5 and Prop. 2.1 only.

---

## Scripts

All in `scratch_revB/`: `hsz_compare.py`, `sec5_linear.py`, `sec5_equal.py`, `edges.py`, `cd_periodic.py` (validated by `test_cd.py`), `sec5_nonlinear.py`, `inst_growth.py`, `strip_bump.py`, `check_41.py`, `check_41_fine.py`, `check_42.py`, `check_b_datum.py`.
My first nonlinear runs broke down numerically for all θ = (1,2) cases and for θ = (1,1), α = 1/6, n = 64 (time step too large for the drift). They were discarded; the numbers above come from the corrected code.
