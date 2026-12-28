# Review 10: Theorem 7 and Corollary 3 (final form), subsection 3.8

Started: Sun Dec 27 12:02:12 UTC 2026 (`date -u`). Reviewer: AI agent, fresh context, alone, no network.
Version read: /workspace/solution/solution.md, sha256 8a45f56456206f124fa1656e5ea80815f8d0fb6c654df83a0d0eba811aaf9449
(snapshot: /workspace/reviews/work11/solution_snapshot.md; line numbers below refer to it). The live file changed at 12:03:09, after my snapshot, to sha256 64bd2354...;
lines 1-107 and 415-677 (Section 1 and Section 3) are identical in both. Scripts: /workspace/reviews/work11/.
**A second version, sha256 c73f88aaca89889323d9e3d5d6b33248caf738cee596b419ce37549c846ac922, in which the repairs are applied, is reviewed at the end of this file. For it the verdict is: correct, no required change left.**

## Verdict (first version, 8a45f564...)

**Correct after repairs.** The main line holds: the new Step 2, Step 8 (i), the logic of "End of the proof", the proof of Corollary 3, the last proof of 3.8 and the volume identity can be followed from the text and the quoted facts, and I found no error in them.
Two steps in Step 8 (ii) are not done as written (**Q1**, **Q2**); both conclusions are true and the repairs are a few lines each.
The definition of blow-up and blow-down in Section 1 allows an empty reading, under which (B) and Corollary 3 say almost nothing (**Q3**); the proof gives the strong reading, so only the definition has to change.
No repair changes the wording of Theorem 7; Q3 makes a term in it precise. Everything rests on Theorem 3, Theorem 5 and the quoted theorems (F1)-(F3); I checked how they are used, not their proofs. [HPW, Theorem 7.9] can be replaced by a short direct proof for the case that is needed (W1).

Relation to review 9: that file changed while I was working and now has a part "Second version". Its points T1 and T2 are the same two gaps as Q1 and Q2. I had found both before I read that part (my first draft of this file, 12:07 UTC, said "Step 8 (ii) skips three reasons", without listing them), so they were found twice, independently. Q3, W1, W2, W3 and W7 are not in review 9.

## Step by step

| Item | Verdict | What I checked |
|---|---|---|
| Volume identity, hypothesis Vol ≥ v | correct | (1.1) with λ=4, μ=1: div(u∇u) = 1−4u², so Vol = 4∫u² and Vol(X) = 4π∫u² = π Vol. Sine-cone: all three numbers are 2π²/3 (step7_8.py (III)). v enters only through Vol B(p,r) ≥ c(v)r⁵. |
| Lemma 4 as used | correct | (3.15) recomputed by hand; λ=4 gives \|du\| ≤ 1, u ≤ 1. |
| Class ℒ (repair R1) | correct | Uses: tangent cone at (1,y₀) in Step 3 (b), over S; tangent cones at p ∈ S and at infinity with r_i → 0 in Step 4, vertex fixed by SO(3), hence over S; Step 5 with r_i = 1, u_i ≤ 1; Step 6 with u_i(x_i)/r_i = 1; in Step 6 the base point moves to p (W3). All are covered by the two rules. |
| Step 1 | correct | Volume of B(x,s) ≥ cs³, injectivity radius, bootstrapping. |
| Step 2 (new) | correct, complete | p_i is the centre of Φ(B_s(0)) by the definition of harmonic radius in [CN, 2.2]; the bound \|g_ij−δ_ij\| ≤ 10⁻³ there gives B(p_i,s/2) ⊂ Φ(B_s(0)). This bound is used but not stated in (F3) (W2). Fibre null-homotopic against pr₂ = identity on it: right. Density: singular set of dimension ≤ 1 in a space where all balls have positive 5-dimensional measure. |
| Step 3 | correct | (a), (b), (c) read again; (3.17), the first integral, v₁v₂ = 1/3 and the ratio 2/3 recomputed by hand; check_link.py: ALL ZERO. |
| Step 4 | correct | S discrete, N⁺ connected, one end, S finite, ratio 2/3. It proves more than "every limit is the cone": every sequence of scales has a subsequence that converges to the cone (needed for Q3). |
| Steps 5, 6 | correct | The cases r_∞ > 0; r_∞ = 0, S ≠ ∅; r_∞ = 0, S = ∅ are exhaustive. "Not the bowl" comes from Theorem 3 only. |
| Step 7 | correct | ∂_ση = τHess t(e,e)/\|dt\|² − 1 is an identity for the displayed metric (step7_8.py (I)). The dα dτ/τ coefficient vanishes at both poles. T has fixed points, so 3.5, part 4, applies. |
| [HPW, Theorem 7.9], Prop. 2.8 | say what is used | m > 1; harmonic Weyl tensor and W(∇w,·,·,∇w) = 0 near p; O = {dw ≠ 0, σ₁ ≠ σ₂}, σ_i the eigenvalues of the Schouten tensor (equivalently of Ric). Remark 7.2 there: for n = 3 harmonic Weyl tensor is LCF, and W = 0. Prop. 2.8 is local. One mismatch of hypotheses, harmless: W1. |
| Step 8 (i) | correct | Local form (1.2) near p: yes (W4). (p,q,Λ) → (β,β,0): yes, from smooth convergence of all blow-ups. Eigenvalues at P for m = 2: 2/√3, −√3/2 ± i√5/2 (sys26.py), so an orbit that tends to P for s → −∞ lies on the unstable curve; stable directions are impossible for s → −∞. P itself is excluded by Λ > 0. A shift of s changes nothing, because b = √Λ/2 with λ = 4 fixed and t → 0 at p. Geodesics cannot reach S before t = π. F proper, local isometry, N⁺ connected: covering; the domain is simply connected, so deck transformations are transitive on fibres and the slice t = π/2 would give an embedded RP². List of deck transformations complete. |
| Step 8 (ii), t₀ finite | **not done as written: Q1** | b → 0 at t₀ is impossible (N_∞ complete, u_∞ > 0). Two reasons are missing: why a → 0, and why F is injective. |
| Step 8 (ii), t₀ = −∞ | **not done as written: Q2** | The number: (b/a)² = −m(m−1)/2 = −1 for m = 2, confirmed. Quotients and non-simply connected N_∞ are covered by the covering argument. |
| End of the proof | correct, not circular | N not LCF: (A). N LCF: 8 (i), 6, 8 (ii) give (B). Circle case: 7 excludes the sine-cone, 8 (i) turns this into (A). Step 7 uses 4, 6 and Theorem 5; Step 8 uses 1, 4, 5, 6 and only the completion remark of 7. |
| Corollary 3 | correct | with Q3; under the empty reading its hypothesis is far too strong. |
| Sequences converging to the sine-cone | correct | The limit map is a local isometry, hence an open map; a limit in C¹ of injective maps with this property is injective (W5). Closed image, N⁺ connected, contradiction with (A). |
| Text after Corollary 3, "What these statements do not say" | correct with Q3 | Consistent with Theorem 5, Proposition 4 (Step 6 with S ≠ ∅ gives the cone, k = 1) and, only after Q3, with the example after Theorem 2. |

## Required changes

**Q1 (line 669, Step 8 (ii), t₀ finite).** "then b(t) has a positive limit for t → t₀ and a(t) → 0; as in 3.6, Step 5, N_∞ is a rotationally symmetric solution on R³ that is regular at the pole, the bowl."
In 3.6 the interval is defined by a > 0 *and b' > 0*, and Ω ≅ (t₀,∞)×S² is an open subset of the manifold. Here the interval is defined by a > 0, b > 0, and F is only a local isometry, so 3.6 does not apply as it stands. The reason for a → 0 is not given either.
That something has to be said is visible from the equation: 48 solutions of (2.1) with λ = 0 that start near the cone at infinity and run inwards all end at a finite t₀ in a singularity, 26 with a → 0 and b unbounded, 22 with b → 0 and a unbounded (backward.py; floating point; the exponents fitted for four of them in kasner.py are (1±√3)/4). Only the smoothness of N_∞ at the end point of the lines singles out the bowl, so the text must say how it is used.
Repair, exact wording:
"Let t₀ be finite. The lines t ↦ F(t,ω) exist beyond t₀, so b = u_∞∘F and a² = |dF(e)|², e a γ-unit vector, are analytic near t₀, and b(t₀) > 0. If a(t₀) > 0, the solution (a,b) could be continued; so a(t₀) = 0, and all F(t₀,ω) are one point x. Near x the curvature (1−a'²)/a² of the planes tangent to the slices and the value a'b'/a of Hess u_∞ on unit vectors tangent to the slices are bounded, so a'(t₀) = 1 and b'(t₀) = 0.
So (a,b) is the regular solution with value b(t₀) at the pole, that is the bowl up to scaling (uniqueness in 3.6, Step 5), and b' > 0 for t > t₀ (2.6). Therefore F is injective: F(t,ω) = F(t',ω') gives b(t) = b(t'), t = t', and both lines have the direction of ∇u_∞ there, so they coincide, and ω = ω' because F is injective on the end. The image Ω of F has x as its only boundary point (u_∞ → ∞ for t → ∞), and as in the third item of 3.6, Step 5, N_∞ = Ω ∪ {x}. This is the bowl."

**Q2 (line 669, Step 8 (ii), t₀ = −∞).** "It preserves b, and b(t) → ∞ for t → ∞, so it maps t to c − t for some c". The case that the deck transformation preserves t (for example the antipodal map of the slices) is not excluded, and it is not said why slices go to slices.
Repair, exact wording:
"It is an isometry of dt² + a²γ that preserves the function b(t), which is analytic and not constant, so it maps slices to slices, and t to t + c or to c − t. If it preserves t, it is trivial as in (i), because F is injective on the end. t ↦ t + c with c ≠ 0 would make b periodic, but b(t) → ∞ for t → ∞. So it maps t to c − t and the slice t isometrically to the slice c − t; hence a and b are symmetric about c/2, and a' = b' = 0 there."

**Q3 (line 98, definition of blow-up and blow-down).** "*Blow-up at p*: a limit of (s_j^{−2}g, s_j^{−1}u) about p for s_j → 0, smooth away from the vertex; *blow-down*: the same for s_j → ∞." With this definition "every blow-up is the cone" and "all blow-downs are the cone" are true whenever no such limit exists. Consequences:
 - The example after Theorem 2 (Schwarzschild × line: complete, λ = 0, μ = 1, one end, not LCF; schw.py) has no 3-dimensional blow-down at all, because the θ-circle has bounded length. So it satisfies the first sentence of (B) literally, and (B) without its last sentence would be a known fact. The paragraph "What these statements do not say" uses the other meaning: it counts this example as one "that has other blow-downs".
 - A smooth closed non-LCF solution with an arbitrary marked point p has u/s_j → ∞ at p, so no blow-up. It would be a space N as in (A), and the hypothesis of Corollary 3 would then contain that no closed non-LCF solution with circle symmetry exists; the corollary would be empty.
Repair, exact wording: "(*Every blow-up at p is the cone* means: every sequence s_j → 0 has a subsequence for which (s_j^{−2}g, s_j^{−1}u), seen from p, converges to the cone with its vertex, in the Gromov–Hausdorff sense and smoothly on compact sets away from the vertex. *All blow-downs are the cone* means the same for every sequence s_j → ∞; if this fails, we say that the solution has other blow-downs.)" This is what Step 4 proves (Gromov's compactness theorem, Step 3, Step 1), and it is what Steps 6-8 use. Nothing else has to be changed.

## Recommended changes (none is needed for the correctness)

**W1 (Step 8 (i), [HPW, Theorem 7.9]).** In [HPW] a (λ,n+m)-Einstein manifold is *complete* by definition (first lines of their Section 1); N⁺ is not complete. The theorem is nevertheless local: their Remark 1.6 says so ("If one removes the complete and simply connected assumption, we still get a characterization ... see Theorem 7.9"), and its proof uses only pointwise and local arguments. Write "a local statement (completeness is not used, see [HPW, Remark 1.6])".
Or replace the quotation by a direct proof, which needs neither completeness nor two different eigenvalues of Ric. For n = 3, m = 2, on an open set where g is LCF and du ≠ 0:
"Let A = Ric − λg, so uA = 2Hess u. In dimension 3 LCF means that Ric − (R/4)g is a Codazzi tensor. Antisymmetrising ∇(uA) = 2∇Hess u gives

    X(u)A(Y,Z) − Y(u)A(X,Z) + (u/4)[X(R)g(Y,Z) − Y(R)g(X,Z)] = 2⟨R(X,Y)∇u,Z⟩ .

By (1.1), the trace of (E_2) and d|du|² = uA(∇u,·), dR + (2/u)A(∇u,·) is a multiple of du. So Z = ∇u gives (3/2)[X(u)A(Y,∇u) − Y(u)A(X,∇u)] = 0: ∇u is an eigenvector of Ric. For X = ∇u and orthonormal Y, Z ⊥ ∇u the right side is −2|du|²Ric(Y,Z), so 3|du|²Ric(Y,Z) = 0: Ric, and so Hess u, is a multiple of g on ∇u^⊥.
Hence d|du|² is a multiple of du and |du| is locally a function of u; so are Hess u(∇u,∇u), Δu and R by (1.1) and the trace, and the factor of Hess u on ∇u^⊥. So the level surfaces are umbilic with constant principal curvature, g = dt² + a(t)²γ', u = b(t), and by the Gauss equation γ' has constant curvature."
(Derived by hand for all λ. With the Cotton tensor kept as a remainder, the two identities were tested exactly in local_lcf.py on a non-LCF solution with λ = 0 for which ∇u is not an eigenvector of Ric: g = dr²/F + F dτ² + r²dχ², F = 1 − M/r², u = r sin χ.)

**W2 ((F3)).** Add what the harmonic radius is, because Step 2 uses it: "(the largest r for which there are harmonic coordinates on a Euclidean ball of radius r about the point with |g_ij − δ_ij| + r|∂g_ij| ≤ 10⁻³)".

**W3 (Step 6, S ≠ ∅).** Step 3 is applied to X_∞ with base point p instead of p_∞. Add "(X_∞ with base point p is its own tangent cone at p, so it belongs to ℒ)".

**W4 (Step 8 (i), from "near every point near p" to (0,t₀)×S²).** Add: "|∇u_∞| and a'/a are locally constant on the level surfaces, which are connected, so t, a, b are defined on the whole punctured neighbourhood, and γ' is a metric of constant curvature on S², hence round".

**W5 (last proof of 3.8).** "injective, as a limit of injective local diffeomorphisms" deserves its reason: "if the limit f had f(x) = f(y), x ≠ y, then for large i the images of small disjoint balls about x and y would both contain a fixed ball about f(x)". Say also that the images of the embeddings lie in {u_i ≥ c}, which Step 1 compares with a compact part of N⁺.

**W6 (wording, also in review 9, T3).** Line 102: "a complete non-LCF solution ... (with circle symmetry it is the bowl ...)": a non-LCF solution is not the bowl; write "(with circle symmetry there is none, ...)". (A): "the regular part of N is not LCF". Section 4, R9: "by Theorem 7, with circle symmetry, a non-LCF body" needs "if the volume stays bounded below".

**W7 (free addition, proof sketch only).** In the circle-symmetric case N⁺ satisfies the hypotheses of Theorem 2, part 4, so by part 2 it has a circle off the axis on which du_∞ = 0. Sketch: S is finite and the circle is connected, so it fixes every p ∈ S; it acts on the small level spheres of u_∞ about p, so it has fixed points in N⁺; the computation of Step 7 with t = √3u_∞ → 0 in place of t → ∞ uses only |dt| → 1, Hess(t²/2) − g_∞ → 0 and K(γ_τ) → 3 in the scale invariant sense, which hold near p by Step 4, and gives the equivariant C²-asymptotics at p; there are no ends, because N is compact. This would tell the reader what the "new piece" must look like. It needs its own check before it is stated.

**W8 (statement of Theorem 7).** "converges to a compact metric space N" and "is a limit of rescalings": say in which sense. Steps 1 and 5 give Gromov–Hausdorff convergence, and C^∞ convergence of (g_i,u_i) on compact subsets of the regular part after composition with diffeomorphisms.

## What I ran

check_link.py (copy, `python3 -I`): ALL ZERO. Own scripts: sys26.py ((2.1) from (E_m) and (1.1), (2.6) from (2.1), fixed point, characteristic polynomial, sine-cone as an orbit, the value −m(m−1)/2: all residuals 0), step7_8.py (identity of Step 7, expansion at the pole for Q1, volume identity for rotationally symmetric g), backward.py and kasner.py (48 inward integrations from the cone end with λ = 0, see Q1; none has t₀ = −∞, in agreement with 8 (ii)), schw.py (the example after Theorem 2; determinant (k−1)(k+1)(k+2)² of 3.6, Step 5, used in Q1), local_lcf.py (W1).

## What I did not check

- The proofs of Theorem 3 and Theorem 5, and of the theorems of [CN] and [CJN] (I read their statements and the definition of the harmonic radius). I read the proof of [HPW, Theorem 7.9] except for its quotation of Besse, 16.11; W1 makes it unnecessary.
- Standard facts used without a source: equivariant Gromov-Hausdorff convergence, C^∞ convergence under curvature and injectivity radius bounds, no projective plane in S³.
- Section 2 except 2.6, and Section 4 except the sentence in R9.

## Second look: the repaired version

At 12:17:00 UTC, before I had finished, Sections 1 and 3 were changed. Version: sha256 c73f88aaca89889323d9e3d5d6b33248caf738cee596b419ce37549c846ac922, snapshot /workspace/reviews/work11/solution_snapshot_2.md.
`diff` against my first snapshot shows changes only in Theorem 7 and the text after Corollary 3, in (F3), Steps 2, 4, 6, 7, 8, "End of the proof" and the last proof of 3.8, and in R5 and R9 of Section 4. I read all changed passages of Sections 1 and 3.

| Change | Verdict | What I checked |
|---|---|---|
| Q1, t₀ finite (another proof than mine) | repaired, correct | a² = \|dF(e)\|² ≥ 0 is analytic across t₀, so a²(t₀+r) = a'(t₀)²r² + ..., and \|dw(e)\| = \|a'(t₀)\|. If it is 0, F(t₀+r,·) is constant, against dF being injective. w: S² → S² is an immersion, so a covering, so a diffeomorphism, and the area gives \|a'(t₀)\| = 1. A linear function that is constant on the unit sphere is 0, so b'(t₀) = 0. F extends to a local isometry of the complete bowl, so a covering; b is strictly increasing on the bowl, so deck transformations fix the pole. Complete. |
| Q2, t₀ = −∞ | repaired, correct | t ↦ t + c and t ↦ t are now excluded with the right reasons. |
| Q3, definition of blow-ups and blow-downs | repaired, correct | The strong reading, stated also in Step 4. The sentence on the example after Theorem 2 (no 3-dimensional blow-down, θ-circles of bounded length) is right. |
| W1 (remark), W2, W3, W4, W5, W6 | done | |
| **New claim in Theorem 7:** in the circle case the regular part of N contains a circle off the axis on which du = 0 | **proved** (end of Step 7) | T preserves u_∞, so it permutes the finite set S = {u_∞ = 0} and fixes each point, being connected. It acts effectively on the small level spheres, so it has fixed points in N⁺, and 3.5, part 4, gives the integrable planes (its argument holds for every λ). The formulas of Step 7 are scale invariant and use only what Step 4 gives near p. The hypotheses of Theorem 2, part 4, hold for N⁺: connected, λ = 4, action preserves g and u, fixed point, completion N adds the finite set S, no ends because N is compact, equivariant C²-asymptotics at S. N⁺ is not LCF by (A), so part 2 gives the circle. (This rests on Theorem 2, part 4, whose proof I read, 3.3-3.5, but did not check line by line.) |
| "End of the proof" | correct, not circular | The new sentence uses Step 7 and (A) only. |

Verdict for this version: **correct**, given Theorems 2 (part 4), 3 and 5 and the quoted theorems. No required change is left. Still open, optional: W8 (say "in the Gromov–Hausdorff sense" in Theorem 7), and the direct proof in W1 as a replacement for [HPW, Theorem 7.9].

Finished: Sun Dec 27 12:19:19 UTC 2026.
