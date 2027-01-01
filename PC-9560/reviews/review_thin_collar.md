> **Header added for the submission.** AI reviews by fresh-context subagents of the same model (Claude Opus 5.6) during the run; not independent, not human. This file is a review written by one of them, the run's file. It is unchanged. It refers to the text as it was at the time of the report (section, line and equation numbers may have changed since), and it may name files of the run folder that are not in these materials (`plan.md`, `log.md`, `status.json`, `scratch/`, `sources/`). The session of the subagent is in `trace/subagents/` (see `reviews/README.md`).

---

# Review: thin collars (Section 4.5, Theorem 4.1(ii), Corollary 4.2(2))

## 1. Times, files, scripts

* Start: Thu Dec 31 07:32:42 UTC 2026. End: Thu Dec 31 07:59:10 UTC 2026.
* Read: `task.md`; `solution/parts/01_setup.md`; `02_upper.md` (for the exteriors X_{r,ε}); `03_lower_a.md` (statement of Theorem 3.1 and its context; the proof was not checked); `04_lower_b.md` (Sections 4.1, 4.2, Step 0 of 4.3, 4.4, 4.5, Remarks 1 and 2 of 4.6 carefully, the rest only for context); `checks/check_thin_collar.py` (read and run: ALL PASS, 3 s).
  `solution.md` is byte-identical to the concatenation of the five parts.
* Not opened: `log.md`, `plan.md`, `scratch/`, older files in `reviews/`; also not `README.md`, `status.json`, `solution/novelty.md`.
* Written, in `reviews/thin_collar_checks/` (output in `results.txt`, all pass):
  c1 (exponents and constants), c2 (divergence theorem with contact and overlap), c3 (exact minimizers that touch S, and one pass of part (b)), c4 (relative isoperimetric constant), c5 (computed hulls, attack on Prop. 4.6), c6 (audit of the project's script), c7 (classes, scaling, wording), c8 (growth of C_*, redundant hypothesis).
  Two temporary files in /tmp were created and deleted. No other file was changed.
* Corrections to my own scripts, for the record: the first version of c5 had too coarse a cut metric and was replaced; the first version of item (5) in c7 used an invalid example and then clipped a logarithmic pole. The versions in the directory are the corrected ones.

## 2. Verdict

**Correct.** I found no gap in Proposition 4.6, in the proof of Theorem 4.1(ii), or in Corollary 4.2(2). Given the inputs (Theorem 3.1, Lemma 4.3(a), Step 0), the steps follow, the constants depend on Λ only, and the hypotheses of the inputs are satisfied where they are used.
The findings below are wording points, one missing sentence, and optional improvements. F1 and F2 should be fixed, because two sentences outside Section 4.5 say slightly more than is proved.

## 3. Findings

| No. | Location | Problem | Severity | Proposed correction |
|---|---|---|---|---|
| F1 | 4.6, Remark 1 ("for every fixed Λ and h(r)/r⁵ → ∞") | The condition h(r) ≤ r/4 of Corollary 4.2(2) is missing (and Λ ≥ 3). Without it the statement is not proved and presumably false: for Λ = 3, h(r) = r the exteriors of Theorem 2.1 are not in the class, since γ_d ≈ (1+d)²γ_0 exceeds 3γ_0 for d > 0.74 (rescaled). | wording (overstatement) | "for every fixed Λ ≥ 3 and every h(r) ≤ r/4 with h(r)/r⁵ → ∞" |
| F2 | 4.1 (β); 4.6, Remark 1 ("uncontrolled at distance O(r⁵)") | (i) ℬ_r and C(ε,Λ) are defined for Λ ≥ 3 only, but (β) says "for every fixed Λ". (ii) The constant in O(r⁵) depends on Λ: C(ε,Λ) = C_*(Λ)C_ε, and the constants of the proof give C_*(Λ) ≈ 1.3·10¹⁵Λ¹¹. The proof gives no single width C r⁵ for all Λ. The precise sentence after the colon in (β) is right. | wording | "for every fixed Λ ≥ 3"; "at distance O_Λ(r_n⁵)". Equivalent form: for every ω_n → ∞ there are Λ_n → ∞ such that for large n the bounds with Λ_n fail at a distance < ω_n r_n⁵. |
| F3 | Prop. 4.6, "as in Step 0 of Section 4.3" | Step 0 stands inside the proof of Prop. 4.4, under (h1)–(h4), which are not assumed in Prop. 4.6. I checked that existence, minimality, (4.1) and the C^{1,1/2} regularity do not use them; only the sign H_S > 0 in (4.2) uses (h1), and (4.2) is not needed in 4.5. | missing justification (one sentence) | Add: "Step 0 uses (h1)–(h4) only for the sign in (4.2), which is not needed here. E_0 is the closed representative." |
| F4 | 4.5, proof | N is the collar S×[−σ_0,0] in Step 0 and the unit normal in 4.5. The competitor must contain the collar, and "interior point" is meant in X^+ (needed at the points (x,0) of V). | wording | "E_0∪V̄ ⊃ E_0 ⊃ S×[−σ_0,0] is an admissible competitor in X^+, and every point of V is an interior point of it in X^+" |
| F5 | 4.5, last paragraph; `check_thin_collar.py` | The text says the script tests (4.15)–(4.18). It tests (4.16) only with the minimality replaced by the exact value of the area difference (the docstring says so, the text does not). No test surface touches S (min d = 0.05 or 0.08) or overlaps graph φ on an open set, so the delicate boundary pieces are not tested. (4.18) is tested only for surfaces of revolution. Part 3 iterates the unstable equality case in double precision; rounding errors grow like (3/2)^j (defect −0.1 to −0.6 at j = 79) and it passes only because their sign is favourable. The statement itself is true (80 digits, c6). | wording / robustness of the script | Say in the text what is not tested, or add such cases (c2 and c3 do); run Part 3 in high precision or start from β_0 = δ_1/2. |
| F6 | 4.5, first paragraph | "a surface that touches S_r from outside and has H ≥ 0 can leave S_r only slowly, by about ϱ²/r" is true in measure, not pointwise. Linearized example: u = ½\|x\|² + a[G(x)−G(0)−∇G(0)·x], G = log(1/\|x−x_0\|), a = \|x_0\|²: u ≥ 0, u(0) = 0, Δu ≤ 2, and u is unbounded at x_0. The sentence is only motivation; part (b) proves the version in measure. | wording | "can leave S_r only slowly (in measure)" |
| F7 | 4.6, Remark 2, last sentence | The argument of 4.5 also needs the lower bound γ_d ≥ Λ^{-1}γ_r and the injectivity of the normal exponential map, not only H_d ≤ Λ/r. | wording | "needs the bounds in the definition of ℬ_r, above all H_d ≤ Λ/r" |
| F8 | (4.13), definition of ℬ_r | The upper bound γ_d ≤ Λγ_0 is superfluous. It is used only for J ≤ 2Λ, and ∂_dJ = H_dJ ≤ ΛJ gives J ≤ 1.1e^{1/4} < 2Λ for d ≤ k ≤ 1/(4Λ). The other three uses (\|dφ\|² in (4.16), lengths in (4.17), the projection in (4.18)) need only the lower bound. S ≅ S² is not used either. | optional improvement | Delete it (in part (a) then assume φ ≤ k). C_*(Λ) does not get worse (c8), ℬ_r becomes larger and (β) stronger. |
| F9 | Corollary 4.2(2) | Since C_*(Λ) ≤ 1.43·10¹⁵Λ¹¹, the same proof allows Λ = Λ(r) → ∞ as long as Λ(r)¹¹ = o(h(r)/r⁵), in analogy to c(r) in part (1). | optional improvement | Add, if wanted. |

## 4. Recomputation

Notation: M := 2Λ, so M^{-1}δ ≤ γ_d ≤ Mδ and M^{-1} ≤ J ≤ M (from 0.9/Λ ≥ 1/(2Λ) and 1.1Λ ≤ 2Λ).

### (a) Comparison

* **Competitor.** max φ < h_0, because φ vanishes near ∂D_s. So V̄ is a compact subset of the collar, and E_0∪V̄ is bounded, of finite perimeter and contains S×[−σ_0,0]. It is admissible.
* **(4.14).** A boundary point of E_0∪V̄ is not in V. If it is on the graph with φ > 0, it lies in U (then x ∈ U^φ) or in E_0, and then in T. If it is a point (x,0) with φ(x) = 0, it is in T∖V or interior. Hence |T| ≤ |T∖V| + |graph over U^φ|.
  The contact set {(x,0) ∈ T, φ(x) > 0} belongs to T∩V and is interior to the union, so it is on the correct (left) side. If T and the graph coincide on a set of positive area, it is counted once, in T∖V. The area element is J(x,φ)(1+|dφ|²_{γ_φ})^{1/2}. Right.
* **(4.15).** Independent proof by columns: for almost every x (area formula and Sard for the C¹ surface T) the column crosses T finitely often and transversally, {d : (x,d) ∈ U∩V} is a finite union of intervals (a_i,b_i), and Σ[J(b_i)−J(a_i)] = ∫H_dJ dd because ∂_dJ = H_dJ. Each a_i is an upward crossing of T, including a_i = 0 at contact points.
  Each b_i < φ(x) is a downward crossing. If b_i = φ(x), then x ∈ U^φ, or (x,φ(x)) ∈ T with equal outer normals of U and V. As ⟨N,∂_d⟩dA = ±J dx, integration over x gives

      ∫_{T∩V}⟨N,∂_d⟩ = ∫_{U^φ}J dx + ∫_{overlap, equal normals}J dx − ∫_{U∩V}H_d.

  This is (4.15), with the dropped term ≥ 0. Vertical parts of T contribute nothing. With opposite normals U∩V has density 0 and there is no flux. c2 confirms the identity to 4·10^{-4} for a set with all these pieces at once (contact area 0.50, overlap 0.31–0.88 with equal and 0.005 with opposite normals), in three metrics.
* **(4.16).** 𝓔 ≤ ∫_{U^φ}J((1+|dφ|²)^{1/2}−1) + ∫_{U∩V}H_d ≤ ½M² sup|∂φ|²|U^φ| + ΛM|U∩V|. Only an upper bound for H_d is used; negative H_d helps. Right.
* **(4.17).** |∇^Td|² = (1−⟨N,∂_d⟩)(1+⟨N,∂_d⟩) ≤ 2(1−⟨N,∂_d⟩), then coarea and Cauchy–Schwarz. Right.
* **(4.18).** The last point of the closed set E_0 on the segment is in T∩V. The Jacobian of T → R² is at most the comass 1/J ≤ M of dx¹∧dx². Right.
* c3 tests (4.14)–(4.17) on true outward minimizers over the unit sphere that touch S (tangent plane; contact cap plus catenoid, calibrated by dilations), with 42 φ without symmetry, 14 of them equal to T on an open set, and (4.14) for a two-sheeted E_0. No violation; smallest ratio in (4.14): 1.005.

### (b) Iteration

* k_j−k_{j+1} = k2^{-j-2} and ρ_j−ρ_{j+1} = ρ2^{-j-2}. The slope 2^{j+3}/ρ leaves room for ζ_j = 1 near ∂D_{ρ_j}. There φ_τ = 0, because τ < k. All φ_τ < k_j ≤ k < h_0, and ρ_j ≤ ½.
* Fubini: ∫|U^{φ_τ}|dτ ≤ b_j over an interval of length k2^{-j-2}, so some τ has |U^{φ_τ}| ≤ 2^{j+2}b_j/k. (4.14)–(4.18) hold for every τ, so no exceptional set matters.
* With k ≤ ρ and kρ^{-2} = Λ, explicit constants:

      |T∩V| ≤ c_a8^jb_j/k,  c_a = 4M(1+32M);      𝓔 ≤ c_e8^jkρ^{-2}b_j,  c_e = 128M²+M;
      ∫Per ≤ (2Mc_ac_e)^{1/2}8^jb_j/ρ;      |U_σ| ≤ Mc_a8^jb_j/k.

* Slices: for a.e. σ the open set U_σ has ℋ¹(∂U_σ∩D_{ρ_{j+1}}) < ∞, hence finite perimeter, and euclidean length ≤ M^{1/2}·length in γ_σ. Relative isoperimetric inequality: |A| ≤ (π/8)Per² for |A| ≤ ½|D| (sharp, attained by the half disc; c4), so the constant 1 in the text is allowed.
* Result: β_{j+1} ≤ C_58^{3j/2}β_j^{3/2} with C_5 = ½Mc_a(πc_e)^{1/2}. All powers of k and ρ cancel (symbolic check in c1), and C_5 does not depend on r, ρ, k, j, h_0, A_0. I get C_5(3) = 1.673·10⁶, δ_1(3) = 1.363·10^{-18}, C_*(3) = 2.377·10^{20}, as stated in the text.
* The induction closes: C_58^{3j/2}(8^{-3j}δ_1)^{3/2} = C_5δ_1^{1/2}8^{-3j}δ_1 ≤ 8^{-3(j+1)}δ_1. c1 also runs the chain without the simplifications 4^j, 8^j, for Λ = 1, 3, 10, 1000, for ρ from 1/(2Λ) down to 10^{-12}/Λ, and j < 120.
* End: D_{ρ/2}×(0,k/2) lies in all D_{ρ_j}×[0,k_j), so its intersection with U has measure 0 and is empty, because U is open. As q ∈ T = ∂U and U∩S = ∅, there are points of U with x → 0, d ↓ 0. This is a contradiction, so β_0 > δ_1.

### (c) Choice of ρ, C_*, scaling, quantifiers

* {x ∈ D_ρ : {x}×[0,k) meets U} has measure ≥ b_0/k > δ_1ρ² and lies in the projection of T∩(D_ρ×[0,k)); so A_0 > δ_1ρ²/(2Λ). With ρ² = 3ΛA_0/δ_1 = C_*A_0/(4Λ²): ρ ≤ 1/(2Λ) if C_*A_0 ≤ 1, and Λρ² = C_*A_0/(4Λ) < h_0 if C_*A_0 ≤ h_0. This gives A_0 > (3/2)A_0. So the smallness condition is enough.
* Both parts of min(h_0,1) are needed. For the "1": let g = dd²+f(d)²σ with f = 1+d near d = 0, f' ≥ 0, f ≤ 3/2 on a very long collar [0,h_0), and a flat end after it. Then (4.13) holds with Λ = 3 for every h_0, but the leaves have H ≥ 0, so T = S and A_0 = 4π. For h_0: see attack 5.
* Scaling: A_0 ≤ C_εr⁴ (rescaled) and h_0 = C(ε,Λ)r⁵/r = C_*(Λ)C_εr⁴ ≥ C_*(Λ)A_0; H_d ≤ Λ/r becomes H_d ≤ Λ. C_*A_0 ≤ 1 for small r. The coordinates exist, since (2 sin ½)² = 0.919.
* A_0 ≤ C_εr⁴ follows from (B) with F := complement of the unbounded component of X∖Σ. Lemma 4.3(a) applies with U = X∖E_0, Γ = T, H_T = 0.
* Quantifiers: r_2(ε,Λ) comes from r_ε, the coordinates, and C_*(Λ)C_εr⁴ ≤ 1. This is uniform in X.
* Corollary 4.2(2): ℬ_r(Λ,h(r)) ⊂ ℬ_r(Λ,C(ε,Λ)r⁵) for small r; X_{r,ε} ∈ ℬ_r(3,r/4) ⊂ ℬ_r(Λ,h(r)) uses h(r) ≤ r/4 and Λ ≥ 3. The O(r²) errors of γ_d and H_d were confirmed on a random metric δ+O(r²) (c7). Right.
* (α) follows by a diagonal argument over c = 1, 2, 3, …, and |tr K| → ∞ from R ≥ −(2/3)(tr K)². (β) is the negation of the metric conditions, since X_n obeys rule (b). Right, up to F2.

### Hypotheses

Used: minimality of E_0 against larger sets only; T a C¹ surface with E_0 closed; ellipticity of γ_d; H_d ≤ Λ; injectivity of the normal exponential map; coordinates on D_{1/2}. Completeness and asymptotic flatness enter only through Step 0. Not used: K, DEC, lower bounds for H_d, bounds for the trace-free second fundamental form or for x-derivatives of γ_d, orientability. No contradictory hypothesis.

### Attack attempts (none succeeded)

1. *Thin tentacles of U down to q:* not outward minimizing (filling a thin tube reduces the area); in the proof b_0 is small and the iteration removes them.
2. *Thin tentacles of E_0 or spikes next to q:* allowed (cf. F6), and harmless: only the measure of U enters, and (4.14) and (4.18) count all sheets of T. Half of the windows in c5 contain such tentacles.
3. *A part of the hull comes back from outside and leaves a thin gap above q:* the gap would be filled; the columns then meet T twice and U^φ may be empty, which (4.14)–(4.18) allow.
4. *Contact at one point, contact on a set of positive area, graph φ equal to T on an open set:* see (4.14), (4.15), c2, c3.
5. *Wildest geometry at d ≥ h_0:* c5 computes hulls by min-cut (rotationally symmetric, S = unit sphere, flat collar), where the outside is free of cost over some rings and forbidden over others. About 240 random windows, about 90 with contact, for h_0 = 0.3 and 0.12: contact never occurred with A_0/h_0 below 7.1. The smallest values came from a single disc; at first contact T is then the tangent plane and A_0 = π(2h_0+h_0²).
   So contact does occur for A_0 ≈ 2πh_0: a width proportional to A_0 is of the right order for Prop. 4.6, and only the constant can be improved. (The discrete values for one disc are about 8 % above the exact ones.)
6. *Many small pieces of T, several minimizers, non-orientable X, H_d very negative, strongly oscillating γ_d:* harmless, see "Hypotheses".

## 5. Not checked

* The proofs of Theorem 3.1, Lemma 4.3 (Eichmair's theorems) and Theorem 2.1, and the regularity theory quoted in Step 0; these were taken as given. I checked the logic of Step 0 and its independence of (h1)–(h4).
* Steps 1–4 of Section 4.3, Lemma 4.5, Section 4.4, Theorem 4.1(i), Corollary 4.2(1) and (3), Remarks 3 and 4, the appendix, novelty and citations.
* The heuristic part of Remark 2: I only verified Δu = H_S+½κ²u, its radial solution, and the resulting order log(1/r).
* The numerical tests are floating-point tests on examples; they support the hand computation above but do not replace it. c5 covers rotationally symmetric sets only.
