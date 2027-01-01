> **Header added for the submission.** AI reviews by fresh-context subagents of the same model (Claude Opus 5.6) during the run; not independent, not human. This file is a review written by one of them, the run's file. The container path of the run folder was removed in 3 place(s), so that the paths are relative to the run folder, which is this materials folder; nothing else was changed. It refers to the text as it was at the time of the report (section, line and equation numbers may have changed since), and it may name files of the run folder that are not in these materials (`plan.md`, `log.md`, `status.json`, `scratch/`, `sources/`). The session of the subagent is in `trace/subagents/` (see `reviews/README.md`).

---

# Adversarial review 1: main chain (Sections 0, 1, 2, 3.1, 3.2, 3.4)

Date: Fri Jan  1 06:39:43 UTC 2027. Reviewer: fresh context. Object: `solution/solution.md`; `task.md`.
Scope: modules (I1)–(I7) of Section 3.3 taken as GIVEN; Appendix A and Section 4 not read for correctness.
Scripts: `reviews/adversarial_1/`. No existing file was edited.

## Verdict

I tried to break the chain and did not succeed. **No A finding. No B finding.** Relative to the modules (I1)–(I7) as stated, Theorem 2.1, Props. 3.3 and 3.6, Lemmas 3.4 and 3.5, Theorem 3.1 and Corollary 3.2 (including μ(p) = |J(p)|) are correct. Theorem 2.1 uses no module at all.
This is not a certificate for the modules: the lower bound stands or falls with (I3), (I5), (I6), which I did not check.
There are four C findings (wording / one missing half-sentence each).

## 1. Doubts formed from the document alone, and their outcome

| # | Doubt | Outcome |
|---|---|---|
| 1 | (I3) asks q ∈ (½,1); boosted Schwarzschild and ψ⁴δ have rate 1, X may have q ≥ 1 | harmless: lower the rate (q = q_1 in Step 2, q = ¾ in Step 3). Not said in the text: C3 |
| 2 | (I3) in Step 2 compares energies in one chart, but u_η does not tend to 1 | settled: (3.7) uses the rescaled chart (1+ηw)^{-2}y, and the factor in (E_η,P_η) is right |
| 3 | (I2) needs strict DEC on both sides and H_- > H_+ pointwise | yes: (F1) and (3.7); in Prop. 3.6 by (I1), with c chosen after η (compactness of S_1) |
| 4 | Prop. 3.6: does the threshold for r depend on X through c or η? | no, it uses only H_r > 0 and the DEC on B_r(p) |
| 5 | [HKK, Thm 1.1] for non-orientable data, same decay class? | yes: read in the source. Decay O_2(−q), O_1(−q−1), q > ½, μ,J ∈ L¹; any number of ends; their Prop. 2.1 passes to the orientable double cover |
| 6 | Circularity: A_0, V_0 use m_3 < 1, but m_3 depends on X, η | no: m_3 < 1−5ε/8 is (a), and A_0, c_1, V_0 contain only ε and abs(v) |
| 7 | A_2 and Λ depend on X (abs(v_2) may be close to 1): does A_2 enter C_ε? | no, A_2 enters only through Λ; the cut costs area ≤ 1 |
| 8 | Lifting geodesics near ∂M_*, and ∂W = ∅ | both treated in Step 4 |
| 9 | Step 5(iii): does ∂Z_1 contain a piece not counted (edges, S_{ϱ_2} outside Z_0)? | no, see Section 3 |
| 10 | Step 5(iv) for non-orientable X: is S' two-sided, can the tubes be attached? | yes: S' is the boundary of a domain; a tube is the boundary of a solid tube D²×I around an arc |
| 11 | Sign of k_3 and of J for the tilted slice; a wrong sign would make ∫F_1 ≠ 0 | sign correct (recomputed from the exact constraints and as a flux) |
| 12 | Definition of admissibility narrower than in the source (one end, L¹, root in the mass)? | one end: same as McCormick, Def. of AF; L¹ and root: C1, C2 |
| 13 | Rule (a) "separates" versus McCormick's "homologous", and the strict variant | the proof covers them all, not said: C4 |

After this I looked at the earlier reports. Doubts 2, 4, 8 and the one-end part of 12 were raised before (`review_lower_a_1.md`, findings 5, 7, 4, 9; `review_final_part1.md`) and the text has been changed accordingly. Doubts 1 and 13 and the root part of 12 are new: a keyword search in `review_upper_bound_1`, `review_lower_a_1`, `review_final_part1`, `review_final_complete`, `review_final_consistency`, `review_last_changes`, `review_appendix_modules` gave nothing on them. μ, J ∈ L¹ is mentioned there only as part of the definition of 𝒳_r, not compared with the source. I read only excerpts of these reports.

## 2. Findings

**A: none. B: none.**

**C1. Section 0, definition of 𝒳_r, "μ, J ∈ L¹".** The survey (arXiv:2401.05128, definitions of AF manifold and AF initial data) asks for one end and the same decay (τ > ½ for n = 3) but not for integrability, and task.md does not mention it. So the class looks smaller than the one of the problem. Nothing is lost: R_g = 16πμ + O(|x|^{-2-2q}) and μ ≥ 0, so the energy flux has a limit in (−∞,∞], finite iff μ ∈ L¹, and then |J| ≤ μ gives J ∈ L¹.
*Add after "μ, J ∈ L¹":* "(under the DEC this only says that E is finite: the energy flux has a limit in (−∞,∞], which is finite if and only if μ ∈ L¹, and |J| ≤ μ)".

**C2. Header, "The mass is the one of S. McCormick".** The survey defines the ADM mass of initial data as E² − |p|², without the root. Task.md and Section 0 have the root, so Section 0 agrees with task.md, and so do its μ and J. E and P have the survey's normalization (1/16π, 1/8π); the survey's (ρ,J) is 16π times (μ,J) here, which gives the same DEC.
*Add:* "(the survey writes E²−|p|² without the root; we use the root, as in the problem statement)".

**C3. Section 3.4, Steps 2 and 3, application of (I3).** (I3) is stated for a common rate q ∈ (½,1). The text never says which q is used, and one of the two data sets has rate 1 each time.
*Add in Step 2:* "(I3) is used with q = q_1 ∈ (½,¾]; Schwarzschild data have rate 1 ≥ q_1"; *in Step 3:* "here q = ¾".

**C4. Corollary 3.2, variants of rule (a).** McCormick's condition is "no surface homologous to ∂M with less area", and the equivalence results in the literature use *strictly* outer-minimizing. Both are covered, but the reader has to find this out.
*Add after the corollary:* "The same limit holds if 'separates ∂X from infinity' is replaced by 'is homologous to ∂X' (the surface constructed in Step 5(iv) bounds, together with ∂X, a compact domain), and for strictly outer-minimizing ∂X (smaller class, which contains the exteriors of Theorem 2.1)."

## 3. Steps checked completely and found correct

**Sections 0, 1.** Expansion of H_r from the Riccati equation, γ_r, P_r, ω_r; (1.1), (1.2) for random Ricci tensor, (1.3) for random h by quadrature, (1.4); scaling of masses.

**Section 2.**
* Step 1: derivation of the heat equation (forward in τ = ½ log s), mean value, decay, flux 2u/s, E_ε = (V+c_ε)a + 8πε.
* Step 2: (2.1), (2.2), (2.3) with the torque identity; orthogonality of p_1', ω_1' and of V_A to all conformal Killing fields; the ODE behind Φ, B, C; k'' at s = 1 (B = β) and for s ≥ 3/2 (Bowen–York); P = (1/8π)∮k_P(n).
* Step 3: *the four data are matched exactly.* N and the shift at s = 1 do not see β_r; H is affine in β_r with slope near 1; λ_r fixes P_r; the formula for θ_r follows from ν̃ = N^{-1}(∂_s − X). DEC strict on all of s ≥ 1: the two regions 1 ≤ s ≤ 2 and s ≥ 3/2 overlap, and εs^{-7/2} beats r²s^{-4}. Rate 1, μ and J integrable.
* Step 4: touching argument, also for s_0 = 1, for immersed and for disconnected S; calibration inequality including contact with S_1. Hence admissible for both rules. The case a = 0 or a = |b| needs no change.

**Prop. 3.3.** Parameters, (3.1), both bend estimates, (3.2)–(3.5), parity and all ten moments, supports of F_0, F_1 in {0.59 ≤ s ≤ 0.66}, matching of the three zones at s = 0.55 and 0.7, (F1)–(F3). The threshold for r depends on (g,K) near p and ε only.

**Lemma 3.4.** Both algebraic reductions, the moment conditions at each use of Bogovskii's operator, passage from balls to the annulus.

**Lemma 3.5, (3.6), (3.7).** Barrier, compactness argument (the maximum stays in a fixed compact set), Hopf lemma, the exponential trick, integrability; conformal formulas; energy ηc_w/2π (cross terms have vanishing flux because q + ¾ > 1) and the scaling factor.

**Prop. 3.6.** Hypotheses of (I1), (I2), [HKK, Thm 1.1].

**Theorem 3.1, hypotheses of the modules.**
* (I2), Step 1: strict DEC on both sides, same (γ,P,ω), H_r > H_η for the normal into X.
* (I3), Step 2: E_2 > E_η, equal momenta, DEC, L¹; Step 3: energy of g' < m_3, both momenta 0, ψ⁴δ has strict DEC.
* (I4): m_2 > 0, |v_2| < 1, s_1 = 2γ_2Λ ≥ 10m_2, and |Y| < s_1 for |y| ≤ Λ, so the bent slice and the glued data agree on 0.9Λ ≤ |y| ≤ Λ.
* (I5): complete, connected, one-ended, no boundary, strict DEC; K'' = 0 for |Y| ≥ 7R_3/10; H > 0 from u_3' ≥ 0 and ψ > m_3/ϱ; ψ-form for |Y| ≥ 9R_3/10.
* (I6): t_0 < 1/80. (I7): both volume hypotheses (path lifting for the first, tubular neighbourhoods of three compact pieces for the second).

**Order of choices.** ε → t_0, A_0, c_1, V_0 → λ, κ, r_ε → r, X → η → collar of (I2) → E_2, v_2, A_2, Λ, s_2 → η' → R_3 → (M_*,f,u^i) with η_m = πε/2 → τ_0, W, Z, Z_0 → ϱ_1, ϱ_2, t_1, R', s_* → Z_1, Z_2. Each item uses earlier ones only. C_ε = (12B_1+1)m_*² contains ε, a, |b| only.

**Units.** R dV scales like a length, so (F3) becomes the formula in 3.4 with total weight 1; R = 1/(m_*r²); areas in (B) are multiplied by ℓ² = m_*²r⁴; original masses are r times rescaled ones. All conversions are right.

**Step 5.** Case 1: volume of Z∩D in the coordinate ξ is ≤ γV_0; the last inequality has margin ε(288+36ε−ε²)/1024 > 0. Case 2: (i) A_2, the two volume estimates and the interval length 3Λ/20; the good radii ϱ_2 have positive measure, so transversality can be added; (ii) both divergence arguments, no sign needed on S_{R'} because |∂_s| = 1; (iii) with Q := B̄_R∪[0,s_*]×S one has ∂Q = Σ, ∂(Z_0∪Q) ⊂ ∂Z_0 ∪ (Σ∖int Z_0), and the cut adds only Z_0∩S_{ϱ_2} because Q is away from S_{ϱ_2}; total 6A_0 + (2c_1A_0+6A_0+3) + 1 = B_1; ∂Z_2 misses a neighbourhood of Q and {|y| ≥ 9Λ/20}, so it lies in int X where g_X ≤ 2g''; (iv) ∂E_∞ is a union of components of ∂Z_2, S' ≠ ∅ because X is connected and not compact, every other component of X∖E_∞ is attached to E_∞, so X∖N_1 is connected. Nothing uses orientability.

**Corollary 3.2.** For a > |b|: (B) is impossible because |S_1|_{γ_r} = 4π+O(r²) > C_εr⁴. For a = |b|: 0 ≤ m and Theorem 2.1 give the limit 0.

## 4. Scripts (own, independent of `solution/checks/`)

* `check_linear.py`: (1.1)–(1.4), D(k'') = 8πζb for a generic A(s), margin in Case 1. All residuals 0 or at rounding level.
* `check_static_fd.py`: exact constraints with 70 digits for a bent slice: μ − r²ρ/(1−|∇τ|²) and |J| − |∇τ|μ divided by r⁴ converge (−0.274, −0.035) for r² = 10^{-2}, 10^{-3}, 10^{-4}; (3.4) with the sign of J; (3.6) with residual below 10^{-28}.
* `check_fill_in_mass.py`: for three random (a,|v|,κ,λ): with m_1 from (3.1) the flux 16πa[V − 4π∫χ_1s²ds] equals 16π∫e, that is ∫F_0 = 0; the fluxes of h_3 and k_3 through |y| = 0.7, computed from the formulas for h_3, k_3, equal 16πγ²∫ρ(L_vy)dy and 8πγ²v∫ρ(L_vy)dy (relative errors ≤ 10^{-10}). For |v| > 0.3 the script uses ρ_0 = 0.2 instead of ½e^{−4/(1−|v|)}, to keep the dust ball resolvable; the identities do not depend on ρ_0. It does not test the first-order moments (these vanish by parity).
* I also ran `check_fillin.py`, `check_upper_linear.py`, `check_expansions.py` of the solution: ALL PASS.

## 5. Not checked

Appendix A and the truth of (I1)–(I7); the text of [B]; Section 4; literature claims other than [HKK, Thm 1.1, Prop. 2.1 (statement)] and McCormick's definitions. I did not rerun the end-to-end numerical tests of the earlier reviewers, and I did not build (h',k') numerically.
