> **Header added for the submission.** AI reviews by fresh-context subagents of the same model (Claude Opus 5.6) during the run; not independent, not human. This file is a review written by one of them, the run's file. The container path of the run folder was removed in 3 place(s), so that the paths are relative to the run folder, which is this materials folder; nothing else was changed. It refers to the text as it was at the time of the report (section, line and equation numbers may have changed since), and it may name files of the run folder that are not in these materials (`plan.md`, `log.md`, `status.json`, `scratch/`, `sources/`). The session of the subagent is in `trace/subagents/` (see `reviews/README.md`).

---

# Referee report on Appendix A, "Proofs of the modules (I1)-(I7)"

Started Wed Dec 30 22:39:11 UTC 2026; final version Wed Dec 30 23:01:25 UTC 2026.

Text reviewed: `solution/parts/05_appendix_modules.md` (sha256 `4f062ec3183c...`), with the statements in `solution/parts/03_lower_a.md`, Section 3.3 (sha256 `0531e335768a...`); both hashes re-checked at the end. "l. n" is a line of the appendix, "S3 l. n" a line of `03_lower_a.md`.
The reviewer is an AI agent. "Checked" means: every formula recomputed by hand, plus the scripts of Section 4. The cited theorems were read in the sources on disk (statements, and proofs where the appendix uses the proof); their proofs were not re-derived.
Independent scripts: `reviews/appendix_checks/`.

## 1. Result in short

* No finding of class (A).
* One finding of class (B): B1, a missing case in A.4 Step 1 (non-orientable M̃). It is closed by the short text given there, with a tool that is already in the cited proof.
* Six findings of class (C). C1-C3 are small but should be corrected, because the text as printed is not literally right there (C1, C2) or the statement of (I5) omits something that is used later (C3).
* All seven modules hold, (I3) and (I5) after the listed fixes. (I5) is relative to the published theorems [HKK], [Ei1], [Ei2], [EM].

## 2. Findings

### B1. l. 93-98, A.4 Step 1: two copies of the end when M̃ is non-orientable

(I5) allows M̃ to be non-orientable, and in Section 3.4 it can be (X is "orientable or not"). The orientation cover then has TWO copies of the end, and after the Jang cut the component of the chosen end may still contain both. The text only isolates one end inside the loop "two-fold cover, cut along an outermost MOTS, keep one copy", and that loop is not entered if b_1 is already 0. In this case the construction as written ends with a two-ended manifold, and then H_2(M_*,∂M_*;Z) ≅ H^1_c(M_*;Z) ≠ 0 (a coordinate sphere of one end is not a boundary modulo ∂M_*).
The case is topologically possible: let M̃ = R³ # (RP²×S¹), and let the Jang graph over the orientation cover blow up at the two spheres that cover two parallel copies of RP². Then the component of the chosen end is (S²×[0,1]) # R³ # R³ (the orientation cover of (RP²×[0,1]) # R³): two ends, b_1 = 0, H_2(·,∂;Z) = Z. I do not claim that it occurs for the data of Section 3.4, but the text has to cover it.
[HKK, Prop. 2.1] itself claims a single end, and its proof says "attention may be restricted to the region outside the outermost MOTS to isolate the isometric copy of M_end"; but the appendix uses the proof, not only the statement, in order to get π.

Add after "takes the metric completion of the component of the chosen end":

> If M̃ is non-orientable, this component may contain both copies of the end. Then cut once more along an outermost MOTS that separates them, and keep the component of the chosen copy: seen from this copy, large coordinate spheres in the other one are outer trapped, because there K'' = 0 and H > 0. By strict DEC the new boundary components are spheres, so the connected-sum structure is preserved and b_1 does not increase (Mayer-Vietoris). From now on there is one copy of the end.

With this, every later double cover has exactly two copies of the end, one on each side of the outermost MOTS, and the loop works as described. π stays a composition of coverings and of natural maps of metric completions, so nothing else changes.

### C1. l. 45, (A.2): order j = 3 is needed

"for j = 0,1,2" must be "for j = 0,1,2,3". In the chain for F_0 one has w ∈ W^{2,6}, T = 𝓑w ∈ W^{3,6}, a ∈ W^{3,6}, M = 𝓑a ∈ W^{4,6} (this is j = 3), and only then C = curl W ∈ W^{3,6} and h̃ ∈ W^{3,6} ⊂ C². [CM] gives all orders, so (A.2) is right. Suggested: "F_0 ∈ W^{1,6} gives w ∈ W^{2,6}, T ∈ W^{3,6}, M ∈ W^{4,6}, h̃ ∈ W^{3,6} ⊂ C²".

### C2. l. 105, A.4 Step 1: "K' = 0 for |Y| ≥ 7R_3/10" is not proved

MOTS and MITS are excluded only from {|Y| ≥ 4R_3/5}, and H > 0 is assumed only for ϱ ≥ 4R_3/5. So a boundary sphere and its collar, where K' = K_* ∓ ηg_*, may lie in {7R_3/10 ≤ |Y| < 4R_3/5}. Replace by

> We take the collars disjoint from {|Y| ≥ 4R_3/5}; then K' = 0 for |Y| ≥ 4R_3/5.

This is harmless: Steps 2, 3 and 5 use K' = 0 only for |Y| ≥ R_3.

### C3. S3 l. 152, statement of (I5): the asymptotics of ḡ are missing

The statement gives only "f → 0 at infinity". But (I6) (l. 168) and Step 4 of Section 3.4 (S3 l. 199) use F → 0 at infinity, and this needs ḡ → δ, that is ∇f → 0. A.4 Step 3 (l. 130) proves more than is needed. Add to (I5):

> f = O_2(|Y|^{-1/2}) at infinity, hence ḡ_ij = ψ⁴δ_ij + O(|Y|^{-3}) in the chart Y.

### C4. l. 113-130, A.4 Step 3: details of the Perron argument with boundary

Every ingredient is there and correct, but three things should be said.
(i) The Perron subsolution is the maximum of −C_J/τ, of the function near ∂_+ and of the function near S_L; the supersolution is the minimum of the mirror functions; and sub ≤ super, because the collars of ∂_+ and ∂_- are disjoint, 2χ_0 ≤ C_J, and near S_L the two functions are ∓(C_J/τ)dist(·,S_L). This is exactly [Ei1, Def. 3.1-3.4, Lemmas 3.1-3.3] with p = −K', C = C_J, χ = χ_0, δ = δ_b, plus the standard two-sided barrier on S_L.
(ii) [Ei2, Prop. 7] is stated for complete manifolds without boundary. The version with one-sided barriers, including the distance of the limit from ∂M_*×R, is in the end of the proof of [Ei1, Theorem 3.1]; cite it there.
(iii) To apply [Ei1] literally, regard Ω_L as a bounded domain in a slight extension of M_* across ∂M_*.

### C5. l. 137, A.4 Step 4: the case ∂U_0 = ∅

The definition M_n := (U_0,ḡ) needs one line:

> If ∂U_0 = ∅, then U_0 = M_* and ∂M_* = ∅, because |f_τ| → ∞ near ∂_±; so H_2(M_n;Z) = H_2(M_*,∂M_*;Z) = 0.

### C6. Small points

* l. 24: say that s_0 is chosen so small that the collars lie in the given neighbourhood of Σ.
* l. 72-77: the claim (9/10)δ ≤ g ≤ (11/10)δ of (I3) is not mentioned in the proof. It holds for large Λ, since all metrics there are CΛ^{-q}-close to δ.
* l. 132: "It is two-sided in the orientable M_*, hence orientable, and Gauss-Bonnet with ∫R > 0 shows that it is a sphere."
* l. 150: state the convention that |∇²u|²/|∇u| is integrated over {∇u ≠ 0} (the complement has measure 0).

## 3. Answers to the three questions, module by module

**(I1).** (1) Exactly the statement; c = 1 − 1/N(0) < c_0 for small η. (2) (A.1) and R_g̃ = R_γ + N^{-2}(R_g−R_γ) + 2N^{-3}N'H are right; N − 1 = (s+s_2)²N' ≤ s_2²N'; 2(2/3)³ = 16/27 ≥ ½; the constant C does not depend on η, s_2 (tested). k is unchanged in the frame dt = N ds, so P and ω on Σ are unchanged. (3) No citation. In Section 3.4 only strictness near S_1 is needed; fine.

**(I2).** (1) Exactly the statement. (2) No normal derivative of a discontinuous quantity (k, κ̊) occurs in (A.1); this is the point of the construction and it is right. The jump term is −γ^{AB}·2(II_+−II_-)_AB φ_σ = 2(H_-−H_+)φ_σ, positive for H_- > H_+. The bilinear identity and λ(1−λ) ≤ φ are correct (numerically the maximum of λ(1−λ)/φ is 0.30). For generic non-symmetric data E_0/(σφ_σ+σ) stays bounded, while E_0/σ grows like 1/σ, so the refined estimate is really needed and really holds. (3) No citation.

**(I3).** (1) All claims, including u_3' ≥ 0, ½ ≤ u_3 ≤ 1 and strictness exactly for 9Λ/20 < |x| < 9Λ/10 (C6 for the 9/10-11/10 bound). (2) Lemma 3.4 algebra, cushions, (A.3), (A.4) recomputed. The scalings Λ^{-1} for energy and momentum are right, and the first moments are Λ^{-2}·o(Λ), by splitting at |x| = √Λ. The cushion constant is c = −8·4π(0.7)²(w_3'−w_1')(0.7) < 0, with 0 ≤ (w_3'−w_1')(0.7) ≤ 0.2626+0.1713 ≤ ½. So a_0Λ ≥ 16πΔE − 8πη_0 and the margin 16πη_0 − 8πη_0 is right. The final step uses 2q > 1. (3) [CM, Theorem 3.2, Cor. 3.3, 3.4] gives order −1 and support in B̄ on all Sobolev scales; see C1. The hypotheses hold in both applications (Steps 2 and 3 of Section 3.4: q = q_1 ∈ (½,¾], μ,J ∈ L¹).

**(I4).** (1) Exactly the statement. (2) The boost is a Lorentz map; (E,P) = γ'm_0(1,v') has the right sign with this convention for K (checked with exact data, to 1e-6); the bend inequality 1−((1+v)/2)² = (1−v)(3+v)/4 ≥ ¾(1−v) and N < 1 < ψ are right. (3) No citation.

**(I5) Step 1.** (1) *Is K'' = 0 only for |Y| ≥ 7R_3/10 enough?* Yes: the maximum principle is used only in {|Y| ≥ 4R_3/5}, where H > 0; see C2 for K'. *Non-orientable M̃?* Allowed; see B1. *Is π proper?* Yes: M_* minus its one end is compact and π is an isometry on the end. (2) Signs: on ∂_+ (H_in + tr K_* = 0), K' = K_* − ηg_* gives H_out − tr K' = 2η, and f → +∞ there; on ∂_-, H_out + tr K' = 2η and f → −∞. This agrees with [Ei2, Prop. 7(c)] and with an explicit example. (3a) [HKK, Prop. 2.1]: under strict DEC the proof really runs without approximating data; it needs decay of tr K only to solve Jang's equation near infinity, and here K'' = 0 there. All maps in the proof are coverings or completions of cut manifolds, so the claims about π are correct. b_1 = 0 gives H_2(M_*,∂M_*;Z) = 0 because M_* has ONE end (this is why B1 matters).
**Step 2.** The formula for 𝖧(b_Λ) and Q'/Q ≥ 3/(20ϱ) are right (numerical minimum of ϱQ'/Q: 0.2477).
**Step 3.** Formula and sign of 𝖧(u) − tr(K')(u) are right (tested to 1e-16); so are δ_0 = χ_0δ_b/(2(χ_0+C_J)), the barriers at S_L and the sliding argument with b_Λ (first contact excluded in all three places). (3b) [Ei1, Section 3] treats bounded domains with exactly such one-sided strictly trapped boundary pieces; only presentation is missing (C4). The limit stays at distance ≥ δ_0 from ∂M_*×R, so ḡ is complete.
**Step 4.** Excision, duality and all Mayer-Vietoris arguments are correct. They need that all Σ_i and all components of ∂M_* are spheres, and this is available. Empty ∂M_* or ∂U_0: C5.
**Step 5.** The |Y|^{-2} terms cancel (the remainder is (m_3²/2)|Y|^{-3}+...). The glued functions Φ_± are superharmonic on every M_n and exist: k_0 fits if A(r_a^{-1/2}−r_b^{-1/2}) > r_a+r_b−m_3, and enlarging A keeps superharmonicity (instances computed). The decay E(s+1) ≤ C(E(s)−E(s+1)) is right.
**Step 6.** (3c) [HKK, Theorem 1.2] needs a complete, orientable, one-ended manifold with q > ½, μ,J ∈ L¹, H_2(M,∂M;Z) = 0 and empty (or MOTS/MITS) boundary; no energy condition, as the authors say explicitly and as the proof confirms. For k = 0 their 2(μ−|J|) is R. M_n satisfies all of this. For the sign and the constant 16π I tested spherically symmetric Jang graphs with a cylindrical end and with R_ḡ < 0 in places: the two sides agree to about 1e-6, as they must there because almost all level sets are discs. The Schoen-Yau identity has the right signs (random jets, 1e-15). The absorption is 2(X−(Y+2Z)/2)²+¼(Y−4Z)² ≥ 0; the constant is C = sup|R|+24. Fatou needs ρ_* ≥ 0; fine.
(1) The proof gives all claims of (I5) and also the decay of ∇f (C3).

**(I6).** (1) Exactly the statement, with a regular value τ_0 ∈ (0,5t); the case 𝖺 = 0, which contains empty level sets, is covered. (2) |∇̄F|² ≤ 20FΣ|∇̄²u^i|²; 100·(5/4)·3·64π = 24000π; det ≥ (3/4)^{3/2} ≥ ½; 4(5/8)³ = 0.977 < 1; t² ≤ 27𝖣𝖵(t)^{-1/3}; 𝖺 ≤ 27^{3/2}𝖣²t^{-4}; 2·27^{3/2}(24000π)² = 1.5951·10¹² ≤ 2·10¹². All correct. (3) Only standard BV facts. The remark in S3 l. 166 about Dong-Song is accurate: their Lemma "small boundary" gives Area ≤ C(m/ε²)² for nonnegative scalar curvature.

**(I7).** (1) Exactly the statement. (2) All steps correct: dist to ∂Z along shortest paths, 5/2 → 3 by mollification, regular value in (¼,¾), Area ≤ 6B. (3) No citation.

**What Section 3.4 needs.** (I5)-(I7) are applied to M̃ with K'' = 0 and H > 0 for |Y| ≥ 7R_3/10; t_0 = (ε/8)²/5 ≤ 1/80; ∂W is compact in U_0 ⊂ int M_*. If ∂W = ∅ then F < τ_0 on U_0, so |f| cannot blow up, U_0 = M_*, ∂M_* = ∅, π is a covering and Z = ∅, as the text says. So the modules, with C3 added, are sufficient.

## 4. Independent checks (single-threaded, each under one minute)

| script | what | result |
|---|---|---|
| `constraints.py` | evaluator of 16πμ, 8πJ from coordinate jets, used below | R(S³) = 6 |
| `s1_corner.py` | (I1), (I2) for generic data without symmetry | E_0/(σφ_σ+σ) ≤ 0.78, E_1/(σφ_σ+σ) ≤ 0.91 for σ = 0.1 ... 0.001; (I1) errors ≤ 1.7(N−1) |
| `s2_gluing.py` | ten moments (A.4), exact boosted ends with shifted centres and pure-gauge tails | ΛM_0 → 17.590 = 16πΔE+η_0c; other errors → 0; ρ_0 − 2\|j_0\| > 0 from Λ = 10³ on (not at 10²: "large Λ" is needed) |
| `s3_boost.py` | (I4), exact slices, plain and bent | constraints 0 to 1e-10; (E,P) to 1e-6; smallest eigenvalue 0.487 ≥ 0.196 |
| `s4_jang_local.py` (with `tps.py`) | sub/supersolution formula, Schoen-Yau identity, b_Λ | 2e-16; 7e-16; 𝖧(b_Λ) < 0 |
| `s5_jang_end_to_end.py`, `s5b_jang_strict_dec.py` | HKK inequality with k = 0 and the inequalities of (I5), (I6) on spherically symmetric blow-up solutions, the second with strict DEC | equality in HKK to about 1e-6; 16πm ≥ ¼∫\|∇²u\|²/\|∇u\| + ∫ρ_*\|∇u\| in all 8 strict-DEC cases, ratio 0.28-0.83 |
| `s6_constants_barrier.py` | constants, Laplacian expansion, instances of Φ_± | all pass |

The author's `check_modules.py` also passes completely (8.5 s). In `s5_jang_end_to_end.py` the data do not satisfy the DEC, so there only the HKK line is informative; its deviations up to 5e-4 come from truncating the cylinder and are gone in `s5b_jang_strict_dec.py`.

## 5. Limits of this review

* The theorems of [HKK], [Ei1], [Ei2], [EM], [CM] are taken as published. For [HKK, Prop. 2.1] the published proof is partly an outline that refers to Andersson-Dahl-Galloway-Pollack; I checked that the use made of it here is legitimate, not that proof itself.
* The scripts are tests on examples, not proofs. The spherically symmetric examples do not test Step 1 or Step 4 (topology); these were checked by hand only.
* Section 3.4 was read only as far as it applies the modules.

## 6. Verdicts

| module | verdict |
|---|---|
| (I1) | correct |
| (I2) | correct |
| (I3) | correct after fix C1 |
| (I4) | correct |
| (I5) | correct after fixes B1, C2, C3, C4, C5, relative to the cited theorems |
| (I6) | correct (its hypothesis F → 0 at infinity needs C3 in the statement of (I5)) |
| (I7) | correct |

No module is "not established".
