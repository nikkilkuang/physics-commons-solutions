> **Header added for the submission.** AI reviews by fresh-context subagents of the same model (Claude Opus 5.6) during the run; not independent, not human. This file is a review written by one of them, the run's file. The container path of the run folder was removed in 5 place(s), so that the paths are relative to the run folder, which is this materials folder; nothing else was changed. It refers to the text as it was at the time of the report (section, line and equation numbers may have changed since), and it may name files of the run folder that are not in these materials (`plan.md`, `log.md`, `status.json`, `scratch/`, `sources/`). The session of the subagent is in `trace/subagents/` (see `reviews/README.md`).

---

# Re-check of the changed passages of Section 4

* Referee with a fresh context. Narrow task: only passages that were changed or added after `review_lower_b_i.md` and `review_lower_b_ii.md`.
* Started Wed Dec 30 16:42:55 UTC 2026, report written Wed Dec 30 17:15:47 UTC 2026 (both from `date -u`).
* Text: `solution/parts/04_lower_b.md`, 283 lines, sha256 `3e3675f2ed83ccdcf600be00e95c17b56a452f535e2597c35e1a19bc50bf4377`. "L52" means line 52 of this file.
  The same text stands verbatim in `solution/solution.md` (sha256 `ba2390f0509f5becc5024e7634716d4715f0c1a607baa310b3073d4618164e4c`), so every fix is needed in both files.
* Old version: `scratch/04_before_fixes.md` (sha256 `001d325b73eda69bba41538a85954fecf58842aa3908e118d2961bcae6a71e44`). The changes were taken from `diff`.
* Theorem 3.1 was taken as given.

## 1. Verdicts

**Nothing I found breaks a result.** One changed proof has a gap that a few sentences close (F1). One scope sentence is inaccurate; it claims too little, not too much (F2).
The example in Minkowski space is genuine, but its description needs small corrections (F3).

| Item | Subject | Verdict |
|---|---|---|
| 1 | Lemma 4.3 | orientable case correct; non-orientable case **correct after a stated minor fix** (F1) |
| 2 | Step 2: semicontinuity, cited theorems | **correct** (wording: F4a) |
| 3 | Step 4b, (h2) on S_σ with ℓ ≤ ½ | **correct** |
| 4 | formula before (4.14), use of the sign of H_d | **correct** |
| 5 | Remark 1 | **correct** |
| 5 | Remark 3 | **correct** |
| 5 | Remark 4 | **correct after stated minor fixes** (F3, F4d-f); the statement about what the example contradicts is right |
| 6 | contradictions with Section 0 or 4 | none that is serious; L36 is **inaccurate** and needs the rewording in F2 |

There was no step that I could not follow. Section 6 lists what I did not check.

## 2. Findings by severity

### Breaks a result
None.

### A proof step is missing (short fix)

**F1. Lemma 4.3(b) for non-orientable X (L52, L55-56).** Two things are used there without a reason.

*Gap A, outer-minimizing property.* L56: "for bounded F ⊃ E we get 2|∂E| = |∂π^{-1}(E)| ≤ |∂π^{-1}(F)| = 2|∂F|."
The calibration argument of L53-54 is made for the region that [E1, Theorem 1.1] produces as a limit of regularized regions. The region here comes from [E1, Theorem 5.1]; it is the interior of an intersection of a decreasing sequence of regions, not such a limit.
Theorem 5.1 itself says only that Σ' "minimizes area with respect to variations in Ω̄'", which is the very phrase that L53 finds necessary to explain.

*Gap B, T ⊂ int X.* The paragraph never says why T does not meet ∂X, although (b) claims T ⊂ int X. The sentence "By the theorem a component of T that meets ∂X would coincide with ∂X, which is impossible since H_{∂X} ≠ |tr K|." (L52)
does not carry over: [E1, Theorems 1.1 and 4.1] contain the statement on coinciding components, Theorem 5.1 does not.

*Replacement for that sentence in L52 (valid in both cases):*
> T does not meet ∂X. Let d be the signed distance to ∂X, d > 0 in X. Near a common point T is a graph {d = u}, u ≥ 0, and Ω' is one of its two sides, because ∂Ω' = ∂_1Ω ⊔ T; it is {d > u}, because Ω' contains no point with d < 0. So the normals of T and ∂X agree at the
> point, D²u ≥ 0 there, and H_T ≤ H_{∂X} < |tr K| = H_T, a contradiction.

*Replacement for the end of the paragraph, from "H_T = |tr_TK|, and for bounded F ⊃ E" on (L56):*
> H_T = |tr_TK|; in case (b), T does not meet ∂X by the comparison argument above. Apply [E1, Theorem 1.1] once more, to Ω̂' itself with ∂_2Ω̂' = π^{-1}(T) (a C² boundary is enough, and H = |tr K| is allowed). It gives a region that is contained in Ω̂' and, by the outermost property,
> contains Ω̂'; so it is Ω̂'. Hence Ω̂' is a limit of regularized regions, the calibration argument above applies to π^{-1}(E), and for bounded F ⊃ E we get 2|∂E| = |∂π^{-1}(E)| ≤ |∂π^{-1}(F)| = 2|∂F|.

*What depends on it:* Theorem 4.1(ii), Corollary 4.2(1) and Remark 3 of Section 4.6, for non-orientable exteriors only. In part (i) H_1(X;Z_2) = 0, so X is orientable.

### Inaccurate or incomplete statements

**F2. Scope sentence, L36.** "For them only m ≥ 0 is proved here (Section 4.6)."
This contradicts Theorem 4.1(i) and Remark 3. Take a sequence with (α), H_1(X_r;Z_2) = 0 and r³ sup|tr K| = c_{1/5}. Then (β) holds, so the sequence is "not covered", but Theorem 4.1(i) gives m ≥ (4/5)V√(a²−|b|²)r³.
Also, sequences that leave the classes ℬ_r(Λ) more slowly than the function Λ(r) of Remark 3 satisfy (α) and are covered by that remark. Finally, m ≥ 0 holds by the definition in Section 0; what Section 3 proves is E ≥ |P|. *Replacement:*
> For them the sharp lower bound is not proved here. (Theorem 4.1(i) still gives the factor 1−ε if H_1(X_r;Z_2) = 0 and r³ sup|tr K| ≤ c_ε for some ε < 1/4, and Remark 3 of Section 4.6 covers sequences that leave the classes ℬ_r(Λ) slowly enough. In general we only know E ≥ |P|, Section 3.)

**F3. Remark 4, description of the example (L274-280).**

(a) *Order of the ends.* L274: "If ρ' = 1 to infinite order at one end and ρ' = −1 to infinite order at the other end, then the surface can be closed smoothly". This is true for one order only. With |ρ'| ≤ 1 we have z' < 0, so s_− is the upper end. A cap that is a disc needs ρ increasing
from its rim into the middle part, that is ρ'(s_−) = 1 and ρ'(s_+) = −1. With the opposite order no disc in these null planes closes the surface smoothly. The explicit choice (w = 1 at −u_0) has the right order. *Replacement:*
> If ρ' = 1 to infinite order at s_− (the upper end, since z' < 0) and ρ' = −1 to infinite order at s_+, then the surface can be closed smoothly by two rotationally symmetric caps, the top one in the null plane t−z = const and the bottom one in t+z = const;

(b) *The closed surface.* L274: "so if |ρ'| ≤ 1, then |t(s_1)−t(s_2)| ≤ |z(s_1)−z(s_2)| for all s_1, s_2, and the surface is embedded and acausal." At this place only the middle part is defined, and the case of equality is not discussed. *Add after the sign conditions in L276:*
> Under these conditions z_ρ ≤ 0 on the top cap and z_ρ ≥ 0 on the bottom cap. So t−z is nondecreasing and t+z is nonincreasing along the whole profile from pole to pole, and |Δt| ≤ |Δz| for any two points of S. Equality with Δz ≠ 0 forces the two points to lie in a part of the profile where t−z or t+z is constant;
> there ρ is strictly monotone, so the points have different ρ. Hence |Δt| < |Δx| for any two different points of S, and the closed surface S is embedded and acausal.

(c) *Existence of a slice.* The contradiction with the theorem in [Khuri] needs a complete asymptotically flat slice through S. L280 cites one ("built a complete asymptotically flat slice t = F(x), F constant for |x| ≥ 9, sup|∇F| < 1, that contains such a surface"), but it belongs to a different surface, which is only C⁴
(script c3), and sup|∇F| = 0.9951 was found partly by a bound and partly on grids (script c5). For the smooth surface printed in the text no slice is given. A short proof covers all cases. *Add:*
> Complete slices through S exist: S is a graph t = f over an embedded surface S̄ ⊂ R³ and, by (b), compactness and because S is spacelike, |f(x)−f(y)| ≤ L|x−y| on S̄ with some L < 1. Let F_1 := min(max_S̄ f, min_{y∈S̄}(f(y)+L|x−y|)). It is L-Lipschitz, equals f on S̄ and is constant outside a compact set. Mollify F_1 at a
> small scale δ, and near S̄ pass to f∘(nearest point projection) with a logarithmic cutoff between the distances δ and δ_0. This costs O(δ_0)+O(1/log(δ_0/δ)) in the gradient. The result is a smooth F with F = f on S̄, sup|∇F| < 1 and F constant outside a compact set.

### Wording

**F4.**
* (a) L114, "the first integrand is convex in the normal N": N is not defined. Write "N the normal of 𝒲 pointing out of Ω". (With the other normal the identity is false; I tested both signs.)
* (b) L21, "r(ε,Λ) comes from a compactness argument and is not effective." Section 4.5 argues by contradiction along a sequence. Write "comes from an argument by contradiction and is not computed".
* (c) L128, "do the same in curved metrics and without symmetry." These are two separate tests: t1 is curved and axisymmetric, t9 has no symmetry but is flat. Write "do the same in curved axisymmetric metrics and, in flat space, without symmetry".
* (d) L282, "By the integral identity (6) of that paper": (6) is an inequality. Write "By the integral inequality (6) of that paper, ∫|∇ψ|² ≤ 4π(E−|P|),".
* (e) L266, title. The journal title is "A note on the nonexistence of generalized apparent horizons in Minkowski space" according to the bibliographies of arXiv:0805.4454 and arXiv:0911.0883. The arXiv version is called "Nonexistence of Generalized Apparent Horizons in Minkowski Space".
* (f) L267, "The following example contradicts that consequence." True, but it also contradicts the strict inequality itself. Suggested: "contradicts that consequence and the strict inequality E > |P|".

## 3. The six items

**Item 1, Lemma 4.3.** Compared with the LaTeX source of [E1].
* *Half-cylinder.* [E1] asks for a complete oriented manifold, g at least C³, K in C^{1,γ}. The attached half-cylinder with a product metric far out gives this, and only Ω̄ enters. Correct.
* *Hypotheses.* Theorem 1.1 needs a bounded open Ω with embedded C² boundary, H > |tr K| on ∂_1Ω (normal out of Ω) and H ≤ |tr K| on ∂_2Ω (normal into Ω). Both applications satisfy this with the right normals.
* *Calibration.* In the proof of [E1, Theorem 3.1] the function u solves H(u) = |tr K|_ε(u) on Ω'_ε, is 0 and Lipschitz at ∂_1Ω, and tends to −∞ at Σ_ε, where its graph is asymptotic to Σ_ε×R. So ∇u/√(1+|∇u|²) has length < 1 and divergence ≥ ε > 0, and it tends to the normal pointing out of E_ε.
  The divergence theorem on F∖E_ε, with an exhaustion near Σ_ε, gives |∂E_ε| ≤ |∂F| for all F of finite perimeter with E_ε ⊂ F ⊂ {|x| ≤ ϱ}. Then |∂(E_ε∪F)|+|∂(E_ε∩F)| ≤ |∂E_ε|+|∂F| gives |∂(E_ε∩F)| ≤ |∂F|. In the proof of [E1, Theorem 4.1] Σ is a limit of the Σ_ε, so E_ε∩F → E in L¹ and semicontinuity applies.
  The cut along {|x| = ϱ} is fine. So the claim "for all competitors of finite perimeter" is proved in the orientable case.
* *Theorem 5.1.* It assumes no connectedness of Ω, ∂_1Ω or ∂_2Ω. Its conclusion is: if Ω'' ⊂ Ω has boundary ∂_1Ω ⊔ Σ'' with H_{Σ''} ≤ |tr K|, then Ω' ⊂ Ω''. So Ω̂' is unique. The deck transformation is an isometry that preserves K, and neither "H for the normal into the region" nor |tr K| depends on the orientation; so Ω̂' is invariant.
  T is embedded because π^{-1}(T) = Σ̂' is, and it is two-sided because Ω' lies on one side.
* *Gaps:* F1. For part (a) in the non-orientable case nothing is missing, because there Ω̄ ⊂ int X.

**Item 2, Step 2 of Proposition 4.4.**
* *Semicontinuity.* ∫_Ω div Z = ∫_𝒲⟨Z,N⟩ + (area of the trace), N pointing out of Ω, so the identity in L114 is right. The integrand |N|+cosγ⟨Z,N⟩ is convex and 1-homogeneous in N, continuous in x and ≥ (1−|cosγ|)|N|. So perimeters stay bounded along a sequence with bounded 𝓕, and Reshetnyak's theorem applies.
* *arXiv:1402.0549, Theorem 1.10.* The number is right. It treats (Λ,r_0)-minimizers of (Φ,σ) in a half-space, Φ a regular elliptic integrand, σ Lipschitz with −Φ(x,−ν_H) < σ(x) < Φ(x,ν_H). In a chart that flattens the wall, σ(x) = −cosγ·Φ(x,ν_H), and the strict inequality is |cosγ| < 1. Conclusion: C^{1,1/2} up to the boundary outside a closed set
  with ℋ^{n−2} = 0 (n = 3: ℋ¹), and M∩∂H is the boundary of the trace. The authors state that charts, hence Riemannian metrics, are allowed.
* *Lemma 6.1 there* removes σ and yields another regular elliptic integrand, anisotropic in general. *arXiv:1407.4834, Theorem 1.5* is stated for σ = 0 and general regular elliptic integrands and gives ℋ^{n−3} = 0 (n = 3: ℋ⁰, so the set is empty). So the combination in L117-118 is needed and correct.
* The old citation (Theorem 1.2 with Corollary 1.4) was for a problem with volume constraint; the new one is the right one.

**Item 3, Step 4b and (h2).**
* The maps S → S_σ have bi-Lipschitz constant 1+O(σ). A boundary of length ≤ ½ on S_σ has length ≤ 1 on S, so (h2) applies there, and (1+x)⁴/3.5 ≤ 1/3 for x ≤ 0.03. This gives L94.
* (3e): ℓ_J < ½√s ≤ ½√(2·10^{-9}) < ½. Correct.
* (4b): ℓ_i is the sum of the L_j of the curves on Σ^i, so Σℓ_i² ≥ ΣL_j². If some L_j > ½, then ΣL_j² > ¼ > 3π·1.036·10^{-9}. Otherwise Σ|Δ_j| < 1/(3π). Two discs with disjoint boundary curves are disjoint, nested, or cover S_σ; the last is excluded by the areas. So S_σ∖⋃Δ_j is connected, has area > 10 and does not meet ∂D;
  it cannot lie in D because |D| < 10. Hence D ⊂ ⋃Δ_j up to a null set, and (4.11) follows.

**Item 4, formula before (4.14).** The formula is exact: residual 0 in exact rational arithmetic for 6 random metrics dd²+γ_d and random v, also for translated graphs. The coefficient of H_d, including the trace part of A_d, is 1+|∇v|²/(2W²) > 0, so the one-sided bound H_d ≤ o(1)+Cd in (4.13) suffices; for the term W^{-2}A_d(∇v,∇v)
the bound |A_d| ≤ C from (4.13) is used. The step to (4.14) and its use for the graphs of v+const in Claim 1 are correct.

**Item 5, Section 4.6.**
* *Remark 1.* If the lower limit for rule (b) is smaller than √(μ²−|J|²), there are r_n → 0 and X_n with rule (b) and m(X_n) ≤ (1−ε)V√(a²−|b|²)r_n³ for a fixed ε < 1/4. By Theorem 4.1(ii), for each fixed Λ only finitely many of them lie in ℬ_{r_n}(Λ), which is (α). By (i) only finitely many lie in 𝒜_{r_n}(c_ε), which gives (β). Correct.
* *Remark 3.* Correct. For k ≤ 4 the choice 1/k is not in (0,1/4), but ε = 1/5 does it, since 1−1/k ≤ 3/4. The upper bound holds because ℬ_r(Λ) grows with Λ. The case a = |b| is trivial.
* *Remark 4.* (4.15), (4.16), the conformal coordinates and the formulas for (t∓z)' hold for every function ρ. The vector (1, sinh u, −cosh u) is null and normal to the surface. From (g,K) of random spacelike slices alone, H² = (tr_SK)² holds exactly on the middle part and on both caps. The three sign conditions for H ≥ 0 are right.
  Where H > 0, tr_SK has one sign on the middle part and the other on both caps, so it changes sign. The rim slopes ∓e^{u_0}r_1/ρ are right, and the explicit choice of ρ and χ gives a smooth closed surface. For two parameter sets I found max|Δt|/|Δx| = 0.911 and 0.878 over all pairs of points of a fine grid on the closed profile (at equal angle, where the distance is smallest).
* *What the example contradicts.* The theorem in arXiv:0910.5042 assumes asymptotic flatness, the DEC and a nonempty boundary of finitely many compact components with H ≤ |tr K|, and concludes E > |P|. The exterior of S in a slice as in F3(c) satisfies all of this and has E = |P| = 0. So the strict inequality and the consequence for Minkowski space
  are both contradicted, and E ≥ |P| is not. The text says this correctly, also the sentence "no positive lower bound for the mass follows from the presence of such a boundary".
* *Why the proof there fails (L282-283).* I followed the argument by hand and agree. For ψ in W^{1,2} the two chiral parts of the boundary trace lie in H^{1/2} and are supported on the two sides of {tr_SK = 0} (two circles if w and χ are strictly monotone). By density of functions supported in the open sides, their boundary pairing vanishes, so there is no extra term at the jump.
  Then ∇ψ = 0, both parts vanish where the condition changes, so ψ ≡ 0, against ψ_∞ ≠ 0.

**Item 6, contradictions.** F2 is the only one. Checked and consistent: the definition of a closed surface in Section 0, L3 and [E1, Definition 1.1] (connectedness is not assumed in any of them); the connected reading in L21-22 with Lemma 4.3(c); "no closed immersed surface" in L22 with Theorem 2.1; C_εr⁴ and C_εr⁶ with Theorem 3.1 and with the units
of Section 4.5; "about 10^{-13}/m_*" in L21 (value 1.19·10^{-13}/m_*); L29 with Step 3 of Section 2 (corrections O(r³)); (α), (β) in L33-35 with Remark 1; the two meanings of A_0; A, Scal and R in Section 4.5; ϵ_0 ≤ d_0 and ϱ_1 ≤ d_0/2 in Claims 1, 2 and the conclusion.

## 4. All changed places

| Lines | Change | Status |
|---|---|---|
| L3-4 | rule (b) for disconnected surfaces, units of C_ε | correct |
| L21-22 | size of the constants, connected reading | correct; wording F4b |
| L29 | corrections O(r³) for the exteriors of Theorem 2.1 | correct |
| L33-36 | what is not covered | L33-35 correct; L36: F2 |
| L49-56 | proof of Lemma 4.3 | F1 |
| L69, L206, L217 | notation | correct |
| L94 | (h2) on S_σ | correct |
| L114-118 | Step 2 | correct; wording F4a |
| L127-128 | description of the tests | wording F4c |
| L152, L168, L182 | thresholds ½, choice of η_* | correct |
| L194 | "interval arithmetic" | correct, Part 2 of `check_contact.py` uses mpmath.iv |
| L220-226 | formula for the graph, (4.14) | correct |
| L232, L236, L240, L245, L253 | ranges of the constants in Claims 1, 2 and the conclusion | correct |
| L257-259, L264 | Remarks 1 and 3 | correct |
| L266-283 | Remark 4 | F3, F4d-f |

## 5. What was run

Scripts in `reviews/recheck_fixes/`, `python3 -I`, one core each, output next to each script as `.out`.

| Script | Content | Result |
|---|---|---|
| `r1_graph_mean_curvature.py` | formula before (4.14), coefficient of H_d | all pass, 2 s |
| `r2_example_symbolic.py` | (4.15), (4.16), H² = (tr_SK)² from (g,K), signs, rim slopes | all pass, 5 s |
| `r3_smooth_example.py` | the explicit smooth choice of the text, two parameter sets | all pass, 3 s |
| `r4_lsc_and_constants.py` | semicontinuity identity with both signs, thresholds, size of c_ε | all pass, < 1 s |
| `authors_copy/` | copies of check_contact, gah_symbolic, gah_minkowski, gah_slice_check | all exit 0 |
| `reviewer_copy/` | copies of c3, c5, c7 of the earlier reviewer | all pass (48 s, 32 s, 1 s) |

`pdftext.py` (same folder) was used to confirm the printed theorem numbers in the PDFs.

## 6. What was not checked

* The sentence in L267 that no erratum to arXiv:0910.5042 exists. I had no internet access; `log.md` records the search.
* The proofs inside [E1] and in the papers of De Philippis and Maggi (Perron method, compactness, regularity). I compared statements and hypotheses and read the proofs in [E1] only as far as the calibration and the limit ε → 0 need it.
* Unchanged passages, except where a changed passage uses them.
* The slice construction proposed in F3(c) and the argument on the spinor are hand proofs without a numerical test.
