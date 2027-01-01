> **Header added for the submission.** AI reviews by fresh-context subagents of the same model (Claude Opus 5.6) during the run; not independent, not human. This file is a review written by one of them, the run's file. It is unchanged. It refers to the text as it was at the time of the report (section, line and equation numbers may have changed since), and it may name files of the run folder that are not in these materials (`plan.md`, `log.md`, `status.json`, `scratch/`, `sources/`). The session of the subagent is in `trace/subagents/` (see `reviews/README.md`).

---

# Review of Remark 6 (Section 4.6) and of the new parenthesis in Section 4.1

Date: Fri Jan  1 05:45:52 UTC 2027 (started Fri Jan 1 05:34 UTC 2027). Fresh-context review; the file reviewed is `solution/solution.md` as of 05:33 UTC (Remark 6 = lines 828–854, parenthesis = line 430).

## Verdict

**Correct after minor changes.** I found no gap and no error in the bold statement, in the construction (i)–(iii), or in the consequences drawn from it. I re-derived every step by hand before comparing with the text, and tested the computational steps with my own scripts.
The required changes are one sentence in Remark 4 that now contradicts Remark 6, one clause in Remark 5, and two inaccurate wordings in the new passages. None of them touches the proof.

## Answers

**(a) Statement and quantifiers: correct.** The construction proves: there is r_6 = r_6(ε; (g,K) near p) such that for all r < r_6 and all A_* > 0 there is X'. I collected every condition on r that is used:
Theorem 2.1 (existence, strict DEC, H_{S_s} > |tr K̃|); cap area ≤ 4ρ² (relative error O(r²), uniform in ρ and s_0); mean curvature of the level surfaces of φ > 2/5 (they lie in the fixed compact set 1 ≤ s ≤ 2, |y'| ≤ 1/4, where g̃ = δ+O(r²)); Cr < 2/5 with C from K̃ = O(r) on s ≤ 2.
None involves A_*, ρ, h, τ, η, ϰ or n. This uniformity is essential, because the consequence takes A_* = C_εr⁴, which depends on r. The text never says it explicitly (optional change 1).

**(b) Step (i): correct.** With K = ½∂_tg (the document's convention: K = Hess f for the slice t = f) I get
G_tt = ½(R+(tr K)²−|K|²) = 8πμ, G_ti = ±(div K − d tr K)_i = ±8πJ_i, and
G_ij = Ric_ij + ½g̈_ij + (tr K)K_ij − 2K_ikK^k_j − ½g_ij(tr g̈ + R + (tr K)² − 3|K|²), so the g̈-part is ½(g̈−(tr g̈)g), invertible in dimension 3 (factor −2 on the trace).
For v = ∂_t+e, |e| ≤ 1: w(v) ≥ μ̃−|J̃| > 0 and −G(v,·)^♯ = (8π/μ̃)w(v)(μ̃∂_t ∓ J̃^♯), which is future timelike also for null v. So the DEC is strict, and the normalized causal vectors over the compact Ω̄ form a compact set. Hence the condition persists for |t| ≤ τ.
Because null v are included, one τ serves all slopes |df| < 1, in particular |df| → 1. So τ may be fixed before η and n, as the text does. For the unit normal n of a slice this gives G(n,n) ≥ |G(n,·)^T|, that is, μ ≥ |J|.
The strict DEC holds on the closed shell: Step 3 of Section 2 states it for 1 ≤ s ≤ 2, including s = 1.
*Numerical check c1:* on 12 random points of folded graphs (|df| up to 0.995) in the development of a generic curved data set, μ' and J' computed only from the 3-dimensional constraints of (g',K') agree with G(n,n)/8π and |G(n,·)|/8π to 10⁻¹⁶ and 10⁻¹², and μ' > |J'|.

**(c) Step (ii): correct.**
* U is a disc in one stereographic chart, so the squares exist. |dℓ_j|_γ ∈ [(1+η)^{-3},(1+η)^{-1}]. dβ_j = 0 where β_j = 1, so the lower bound (1+η)^{-3} is exact on the good set.
* The bad set is {uncovered} ∪ {β_j ≠ 1} ∪ {|T'(nℓ_j)| ≠ 1}. Its area is ≤ (2+|U|)η+o(1), the last part by equidistribution of nℓ_j mod 1. So C_1 is independent of η.
* T exists: T' must have mean 0, which a smoothed triangle wave satisfies.
* Order of choices: r, ρ (so h, Ω, τ), s_0, η, squares and β_j and T, ϰ, n. This is consistent, because supp u_n ⊂ ∪supp β_j does not depend on n. That set is compact in S_{s_0}∖Z̄, so for small ϰ the tube over it misses Z̄ and stays in Ω.
* |df|_{g_t} ≤ (1+C/n)[C/(ϰn) + (1+Cϰ)((1+η)^{-1}+C/n)] < 1 for ϰ small, then n large.
* det(γ_f−df⊗df) = det γ_f·(1−|df|²), and f = u_n on S_{s_0} because β(0) = 1. The error sum is right; √(1−(1+η)^{-6}) ≤ √(6η).
* Cap: 2πρ²/(1+√(1−ρ²/s_0²)) ≤ 3.193ρ² for ρ ≤ 1/4.
*Check c2:* the whole construction on a curved S_{s_0} minus the cap, including the tube, for (ρ,η) = (0.25,0.1), (0.1,0.02), (0.05,0.002), two seeds. All claimed inequalities hold.

**(d) X' ∈ 𝒳_r: yes.** f vanishes near S_1 and near {s ≥ 1+h}, so the four data, completeness, decay, μ,J ∈ L¹, E and P are unchanged. g' = g_f−df⊗df is positive definite. The DEC over Ω is (i), elsewhere it is that of X_{r,ε}. S' is a smooth embedded sphere, as (B) requires.

**(e) Step (iii): complete.**
* Only one point of Σ is used, and H² = (tr_ΣK)² is invariant under ν → −ν. So components, genus and choice of normals are irrelevant. Only compactness, C² regularity and separation enter.
* max_Σ s < 1+h: if it were ≥ 1+h, the data near the maximum are (g̃,K̃), because supp f is a compact subset of the open shell; Step 4 of Section 2 then applies.
* Σ' is compact: Σ ⊂ {s > 1} gives y_3² > 1−ρ² ≥ 15/16, so y_3 > 0 is a closed condition on it.
* (1−ρ²/8)²−((1+h)²−ρ²) = ρ²/4−3ρ⁴/64 > 0. So φ < 1 on |y'| = ρ, while φ > 1 on the half-line, and the maximum z lies in the open set Z, where f = 0.
* Sign: at z, 0 ≥ Δ_Σφ = tr_ΣHess φ − H_Σ∂_νφ with H = div ν, ν = ∇φ/|∇φ|. So H_Σ(z) ≥ H_{level}(z). This is the same situation as a surface touching a sphere from inside.
* H_level = ½W^{-1}−(q/64)W^{-3}, q = |y'|², W² = 1+q/16. It decreases in q and equals 0.49806 at |y'| = ¼. So 0.49 and 2/5 are right.
*Check c3:* the identities symbolically, and 2×400 random unions of sheets. (The random surfaces are far from equality, so this tests the sign, not sharpness.)

**(f) Consequences: correct.**
* In 4.4 and 4.5 the assumption m(X) < (1−ε)m_*r² is used only to quote Theorem 3.1. Everything after that uses A_0 ≤ C_εr⁴, the boundary data, (h3) or (4.13), and Lemma 4.3(a). S' gives A_0 ≤ |S'| < C_εr⁴. So both non-membership claims hold.
* (α) needs a diagonal argument, and it works: choose n(k) increasing with r_n < r_1(ε,k) for n ≥ n(k), and c_n := max{k ≤ n : n(k) ≤ n} → ∞. Then X'_n ∉ 𝒜_{r_n}(c_n) gives x_n with dist < r_n³/c_n and R_gr_n⁶ < −c_n². The DEC gives |tr K|r_n³ > c_n.
* (β) is, for each fixed Λ, literally X'_n ∉ ℬ_{r_n}(Λ,C(ε,Λ)r_n⁵) for n ≥ n(Λ). No diagonal argument is needed.
* Direct check c4 (values of f and its first and second derivatives typical for Minkowski folds whose parameters are chosen for an enclosing area ≤ r⁴; not a complete fold): min R_g·r⁴ ≈ −7·10⁸, −5·10¹¹, …, −5·10²³ for r = 0.3, 0.1, …, 0.001 (rescaled units), at distance ≤ 3·10⁻³r² and decreasing.
* Mass: E_ε²−|P_ε|² = (V+c_ε)²(a²−|b|²)+16πε(V+c_ε)a+64π²ε² > V²(a²−|b|²). Correct.
* Cross-check with Prop. 4.6: here area/collar width ≈ 4π, and 2π in the limit of flat barriers. This agrees with the earlier numerical finding "contact for A_0 ≈ 2πh_0".
* Jang sentence: right in substance, inaccurate in notation (required change 4).

**(g) Conflicts and wording.** No conflict with Theorem 2.1, Theorem 4.1, Corollary 4.2 or Remark 1. "We neither exclude such sequences nor know an example" stays true, since "such sequences" have small mass and X' does not. X' also obeys rule (b) read for connected surfaces only. Problems:
* Remark 4 says "The small mass enters only through Theorem 3.1(B)". Remark 6 concludes the opposite. If (B) alone made a neck T̂ plausible, the argument of Remark 4 would apply to X', which obeys rule (b).
* Remark 5 ends "For rule (b) it remains to exclude this situation". The exteriors X' lead to exactly this situation: the gluing there does not use the mass, and Theorem 4.1(ii) needs only the small surface. So it cannot be excluded without the bound on the mass.
* (α), (β) are properties of sequences r_n → 0; the parenthesis in 4.1 attributes them to single exteriors.

## Required changes

1. **Section 4.6, Remark 4 (line 815).** Replace "The small mass enters only through Theorem 3.1(B), which makes the existence of a neck T̂ plausible if the mass is below the bound of Theorem 4.1." by:
   > The mass enters only through the assumption that such a neck T̂ exists, which is plausible if the mass is below the bound of Theorem 4.1. Theorem 3.1(B) alone does not make it plausible: the exteriors of Remark 6 satisfy (B) and obey rule (b), so by the argument above they have no development of this kind.
2. **Section 4.6, Remark 5, last sentence (line 826).** Replace "For rule (b) it remains to exclude this situation." by:
   > For rule (b) it remains to exclude this situation for exteriors of such a small mass.
3. **Section 4.1, new parenthesis (line 430).** Replace it by:
   > (Remark 6 in Section 4.6: if a > |b|, then for every sequence r_n → 0 there are exteriors X'_n ∈ 𝒳_{r_n}, n large, that obey rule (b), satisfy alternative (B) of Theorem 3.1 and have the properties (α), (β), but whose masses are > V√(a²−|b|²)r_n³. So rule (b) and (B) alone cannot settle this case; the small mass has to be used in another way as well.)
4. **Section 4.6, Remark 6, Jang sentence (line 833).** The metric in Step 4 is ḡ = g_*+df⊗df, where g_* is the lift of the metric g'' of the modified, filled-in data, not g. And f is the fold function in the rest of Remark 6, whose metric is g_f **−** df⊗df. Replace the parenthesis by:
   > (In Step 4 of the proof of Theorem 3.1 the small area is first found for a larger metric, ḡ = g_*+dF_J⊗dF_J, where F_J solves Jang's equation for the modified and filled-in data and g_* is the lift of their metric; (B) keeps only the area for g_X. We do not know how to use this.)

## Optional suggestions

1. State the uniformity in r, e.g. at the start of the construction: "All conditions on r below depend only on ε and on (g,K) near p, not on ρ, η, n or A_*; this is why A_* = C_εr⁴ is allowed."
2. Longer version of required change 2: add "(Without the bound on the mass it does occur: the exteriors of Remark 6 with A_* = ½C_{ε/4}r⁴ lead to it, by the same argument with the surface S' instead of Theorem 3.1.)" I checked this: S' has area < ½C_{ε/4}r⁶ ≤ C_{ε/4}(r−δ)⁶ in the original units; take t < dist(S',∂X').
3. Section 4, introduction (line 390): "it remains to exclude alternative (B)" → "it is enough to exclude alternative (B) (rule (b) alone does not do this, see Remark 6 in 4.6)".
4. After the cap bound add "so it is ≤ 4ρ² for g̃ if r is small, uniformly in ρ and s_0".
5. After "both properties (α), (β) of 4.1" add "(for (α) let c → ∞ slowly with n)".
6. Remark 2 says that the area-minimizing enclosure "may really touch S_r" (heuristic). For X' this is a fact: otherwise Lemma 4.3(a) would contradict rule (b). One could say so.
7. X' obeys rule (b) and violates rule (a) as strongly as one likes (enclosing area → 0). This is relevant to the question how the two rules compare, and could be said in one sentence.

## Scripts

Author's script `solution/checks/check_folded_slice.py`, seeds 0 and 7: 16 of 16 PASS, 16 s each (`author_seed0.txt`, `author_seed7.txt`). It tests what the text says it tests. It does not test G_ti = ±8πJ, the lower bound (1+η)^{-3}, the tube function f of the text, or the cap and the folds together in a curved metric; c1 and c2 do.

Mine, in `reviews/remark6_checks/`:

| script | tests | result |
|---|---|---|
| `c1_dec_on_graph.py 1` | (i) end to end: DEC of folded graphs from the 3-dimensional constraints, 80 digits | agreement ≤ 7.5·10⁻¹⁷ (μ), 1.5·10⁻¹² (J); μ' > \|J'\| at 12 of 12 points |
| `c2_fold.py 3`, `8` | (ii) on S_{s_0} minus cap, with tube | all inequalities hold |
| `c3_barrier.py 5`, `11` | (iii) identities, sign, random surfaces | 0 failures of 800 |
| `c4_alpha_mass.py` | (α) on sampled 2-jets of Minkowski folds, mass inequality, Gauss formula against direct curvature | as stated in (f) |

Two of my own runs failed first, for numerical reasons in my scripts. (1) In `c2` the bad-area test failed for η = 0.002 (0.2151 > 0.0543), because n ≈ 6·10¹⁷ made the phase nℓ_j mod 1 accurate only to 1/64. With n small enough for double precision the area is 0.0204 (the first output is kept in `c2_first_run_phase_rounding.txt`). (2) The first version of `c4` divided by zero at r = 0.01, because 1−a² underflows; it now uses 50 digits.

Limits: the metrics in c1 and c2 are generic test metrics, not X_{r,ε} itself. The scripts support the hand derivation; they do not replace it. I did not re-check the proofs of Theorem 3.1, Prop. 4.4 or Prop. 4.6, only how their hypotheses and the small mass enter.
