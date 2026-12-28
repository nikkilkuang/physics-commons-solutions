# Review 11: the last repairs of 3.8 (Theorem 7, Corollary 3)

Started: Sun Dec 27 12:17:20 UTC 2026, finished: Sun Dec 27 12:35:40 UTC 2026 (`date -u`). Reviewer: AI agent, fresh context, alone, no network.
Object: /workspace/reviews/work12/solution_snapshot.md, sha256 c73f88aaca89889323d9e3d5d6b33248caf738cee596b419ce37549c846ac922
(copy of /workspace/solution/solution.md at 12:17:20). The live file was changed while I worked (12:30:03: sha256 c959b028d88591090b3e2579df3a0a154db426247041df154684d16ee4bd0f7b); see "Live file" below.
Own scripts: /workspace/reviews/work12/chk_a.py ... chk_j.py (`python3 -I`, sympy; chk_e.py and chk_f.py are floating point). The provisional verdicts were written at 12:24:30, before I read reviews 9 and 10 in full (I had seen the first lines of review 9, with its verdict).

## Verdicts

| | verdict | |
|---|---|---|
| (a) circle action on N, use of Theorem 2, part 4 | **correct** | all hypotheses hold, the proof in 3.5 covers λ > 0, added points, no ends |
| (b) Step 8 (i) and (ii) | **correct** | both conclusions confirmed by a second route that does not use deck transformations |
| (c) sequences that converge to the sine-cone | **correct** | terse, one line recommended (N5) |
| (d) definition of blow-ups and blow-downs, "not empty", "What these statements do not say" | **correct** | one clause recommended in Corollary 3 (N1), one in "What these statements do not say" (N2) |
| (e) statement = what is proved | **correct** | nothing more is claimed than is proved |

**Required changes: none.** I found no gap. I could follow every step from the written text; at two places the reader has to add one line (N5, N6).

## (a) Hypotheses of Theorem 2, part 4, for 𝒩 = N⁺, one by one

1. *Connected, 3-dimensional, smooth, (E_2), λ = 4 ≥ 0, u > 0:* Steps 1, 4, 5.
2. *Circle action that preserves g and u:* du_∞(ξ) = 0 passes to the limit (3.1 needs no fixed point for this); the flow lines stay in {u_∞ = c}, closed in the compact N, hence compact in N⁺, so the flow is complete. The closure of the flow is a compact connected abelian group of isometries of N⁺ that preserve u_∞, by Myers and Steenrod a Lie group, so a torus. It acts effectively on a small level sphere, so its dimension is 1 and T is all of it.
3. *Fixed point in 𝒩 (not only in S):* yes, the two poles of each small level sphere; S ≠ ∅ because min u_i → 0. This is also what 3.5 needs for the integrability of ξ^⊥ (w u² = 0 at a fixed point). The mixed components of (E_2) are ± d(w u²)/(2Nu²) for every λ (chk_d.py (1)).
4. *Completion adds finitely many points:* distance of N = Riemannian distance of N⁺ on N⁺: a minimal curve can be led around p on a level sphere of diameter → 0; N⁺ is dense. So the completion is N, and it adds S.
5. *Ends:* N is compact, so none; for λ > 0 the statement allows this.
6. *Equivariantly C²-asymptotic at p:* with t = √3u_∞ we have u_∞ = u_cone exactly. The displayed metric satisfies |∇t|² = |dt|², slope of ∇t equal to η, and ∂_ση = τHess t(e,e)/|dt|² − 1 identically (chk_c.py (1)). η(τ,0) = 0 and ℓ_τ is bounded, so η → 0 for τ → 0 in the same way as for τ → ∞. After σ = αℓ_τ/π the coefficient of dα dτ/τ is a multiple of (α/π)η(τ,ℓ_τ) − η(τ,αℓ_τ/π); it vanishes at both poles, and ∫η dτ/τ never enters, so there is no drift. φ has no drift because the planes ξ^⊥ contain ∇t. T is effective, so φ has period 2π and T rotates S² once.

*The proof of part 4 for λ > 0.* I derived again, for general λ and μ: (3.1) (chk_a.py, residual 0), (3.2)-(3.4) by hand (they do not contain λ except through S), (3.5) and (3.7) (chk_g.py, residual 0), κ = R|ξ|²/2 − 2Ric(ξ,ξ) − |∇ξ|²/2, κ = −1 and P = 1 − (2/3)sin²φ on the cone (chk_d.py), and the two formulas in Lemma 3 (a), (b) by hand. At an added point κ → −1 (scale invariant, two derivatives) and lim sup P ≤ 1, where λ|ξ|²/4 → 0; so a supremum of κ above −1, an infimum below −1 and a supremum of P above 1 are attained in {ξ ≠ 0}, which is connected and dense. Part 2 then gives the critical circle. Complete.

*Has the last sentence of Theorem 7 content?* On an exceptional orbit (nontrivial finite isotropy) du = 0 would hold by symmetry and the sentence would be trivial. This does not occur: see N3.

## (b) Step 8

(i) [HPW, Theorem 7.9] is quoted correctly: hypotheses m > 1, harmonic Weyl tensor and W(∇w,·,·,∇w) = 0 near p, dw ≠ 0 and σ₁ ≠ σ₂ at p; for n = 3 this is LCF; Remark 1.6 there says that without completeness this characterisation still holds around certain points, and the proof of 7.9 uses only local arguments (I read it; it quotes Besse, 16.11). Independent check of its core for n = 3: the Cotton tensor of a solution of (E_m) is, up to the factor (m+1)|du|/u, given by Ric(∇u,·)^⊥ and the trace-free part of Ric on ∇u^⊥ (chk_c.py (2)), so C = 0 gives the two eigenvalues; |du|, Hess u(∇u,∇u) and Δu are then functions of u by (1.1). (So "two different eigenvalues" is not even needed.)
 Eigenvalues on the cone 0, 2/t², 2/t²: yes. (2.6) follows from (2.1); its linearisation at P has the characteristic polynomial stated in 2.6; for m = 2 the eigenvalues are 2/√3 and −√3/2 ± i√5/2, so an orbit that tends to P for s → −∞ with Λ > 0 is the one branch, the sine-cone (chk_b.py; numerically the branch runs to −P with p = q, p² + Λ/4 = 1/3 up to 10⁻⁷, chk_f.py). With λ = 4 fixed, b = √Λ/2, and t → 0 at p fixes t.
 A geodesic that stopped at t* < π would have a limit in N with u_∞ = sin t*/√3 > 0, so in N⁺: impossible. F is analytic, proper, a local isometry. A deck transformation preserves sin t, so on {t < π/2} it is t ↦ t or t ↦ π − t. The rest is right.
(ii) All three alternatives at a finite t₀ are treated (b(t₀) > 0 because u_∞ > 0 on the complete N_∞; a² = |dF(e)|² is analytic; a(t₀) > 0 would extend the solution). |dw(e)| = lim a(t₀+r)/r. The regular solution is unique: with the first two equations of (2.1) the determinant at order k is (k+1)(k+2)²(k+3) ≠ 0 (chk_b.py). For t₀ = −∞: D_*∇b = ∇b and |∇b| is preserved, so D_*∂_t = ±∂_t; the three cases are excluded for the reasons given; (b/a)² = −1 at p = q = Λ = 0 confirmed.
*Second route.* For large c the domain {u_∞ ≤ c} ⊂ N_∞ is compact and bounded by one sphere, and it embeds in S³ (Step 1); by Alexander's theorem it is a ball, so N_∞ is diffeomorphic to R³. In the same way N⁺ is S³ without |S| points. Both are simply connected, so the coverings F are diffeomorphisms; for t₀ = −∞ this is impossible, since R×S² is not R³. (t₀ = −∞ is also excluded by the splitting theorem for dt² + a²γ + b²dΩ².) Same results.

## (c)

Let ψ_i be the diffeomorphisms of Step 1. For large i {u_i ≥ c} lies in ψ_i(U), U relatively compact in N⁺, U ⊃ {u_∞ ≥ c/2}; so h_i = ψ_i^{-1}∘f_i are isometries between metrics that converge in C², their second derivatives are bounded, and h_i → f in C¹ for a subsequence. f is a C¹ local isometry, so by the inverse function theorem with uniform constants the images of small balls contain fixed balls: the injectivity argument holds. Image open and closed: yes. Theorem 7 applies to the subsequence (λ, μ, volume, min u_i → 0, circle action), (A) holds for it, and the contradiction is right. That N could contain a further body behind the balls S³∖f_i(K) is excluded by the connectedness of N⁺ (Step 4, one component by the volume bound in Step 3 (c)).

## (d), (e)

*Definition.* Step 4 proves exactly the text in Section 1: Gromov's theorem gives the subsequence for every s_j, Step 3 identifies the limit with its vertex, Step 1 gives smooth convergence of g and u away from it; for s_j → ∞ another base point changes distances by O(1), which is o(s_j).
*Not empty.* (A): a smooth point p with u(p) > 0 has s_j^{-1}u → ∞, so a closed non-LCF solution with marked points is not a space N; the special points must be S. (B): the example after Theorem 2 has (E_2) with λ = 0, μ = 1 and κ + 1 = (r−2M)²(r²+4Mr+12M²)/r⁴, so it is not LCF (chk_c.py (3)), but its blow-downs are half planes, so it does not make (B) trivial. Corollary 3: not empty if "N as in Theorem 7 (A)" means the list of properties; see N1.
*"What these statements do not say", sentence by sentence.* Tips that are not deep: not covered by any statement, right. First kind (λ > 0, conical points): this is (A), right. Second kind: the part of Step 7 on the end uses only the definition of blow-downs (|dt| → 1, Hess(t²/2) − g → 0, spheres, one end), not that the solution is a limit, so with an action that preserves g and u Theorem 5 applies: right (N2). Third kind: if the volumes did not tend to 0, a subsequence would have Vol ≥ v, the piece would be in ℒ with r_i → 0, and Step 4 would give the cone: right. "θ-circles of bounded length", "no three-dimensional blow-down": right.
*Statement against proof.* First sentence: Steps 1, 4, 5. (A)/(B): N⁺ not LCF, or the sine-cone by 8 (i), then Step 6 and 8 (ii); the property "limit of rescalings" and "one end": Steps 6 and 4. Circle action: Step 7 and 8 (i). Corollary 3 and the "In particular" sentence: their proofs. All hypotheses used in 3.8 (not LCF, λ = 4, μ = 1, min u_i → 0, Vol ≥ v, S³) are in the statement. Nothing in the statement is unproved.

## Recommended changes (wording or free additions; the truth of no statement depends on them)

**N1 (Corollary 3).** If a reader takes "N as in Theorem 7 (A)" to mean "a limit of non-LCF solutions with min u_i → 0", the hypothesis is little more than the conclusion. Write: "Suppose that there is no compact metric space N that is, away from a finite nonempty set of points, a connected smooth non-LCF solution with λ = 4, μ = 1, u > 0, for which every blow-up at each of these points is the cone, and that has a nontrivial isometric circle action (N need not be a limit of solutions on S³)."
**N2 ("What these statements do not say").** Write "(with circle symmetry, that is, a nontrivial circle action that preserves g and u, there is none, ...)". If one wants "isometric" only, add: "An isometry ψ preserves u: φ = u∘ψ/u satisfies Δφ + 2⟨d log u,dφ⟩ = 0 by the trace of (E_2) and tends to 1 at the end, so φ ≡ 1."
**N3 (free addition at the end of Step 7 or Step 5; my own argument, to be checked by someone else).** "For small c > 0 the domain {u_∞ ≥ c} is connected and bounded by one sphere for each p ∈ S, and it embeds in S³. By Alexander's theorem each of these spheres bounds a ball on the other side, so N is homeomorphic to S³. As in 3.1, *Topology*, Smith's theorem for the subgroups Z_p of T gives that the fixed set of T in N is one circle, which contains S, and that T is free outside it. So the circle with du_∞ = 0 is not forced by isotropy." In the same way N_∞ in (B) is diffeomorphic to R³.
**N4 (same paragraph of Section 1).** "only for circle symmetry with all tips on the axis": the last words are no restriction, because the circle is connected and fixes each of the finitely many conical points. Write "only for circle symmetry (then all conical points lie on the axis)".
**N5 (last proof of 3.8).** After "a compact subset of N⁺ (diam ≤ π)" add: "Composed with the inverse of the diffeomorphisms of Step 1 they are isometries between metrics that converge in C², so their second derivatives are bounded."
**N6 (Step 8 (i)).** Before "so a deck transformation" add "A deck transformation preserves u_∞∘F, so it preserves t or maps t to π − t." At the end: "(0,π)×S² is simply connected, so F is a diffeomorphism".
**N7 (4.4, third item).** For M = 4 a stronger sentence is available: by Step 4 the set S is finite, so with a volume bounded below u_i cannot tend to 0 along rings whose diameter does not tend to 0 (their limit would be a connected subset of S with more than one point).

## Attempts to break the argument (all failed)

1. *Quotient of the sine-cone by (t,ω) ↦ (π−t,−ω):* orientable, LCF, λ = 4, μ = 1, one conical point, every blow-up the cone, not the sine-cone. It passes every test in Step 8 (i) except the last: it contains a projective plane. So the use of S³ there is necessary, and it is in the text.
2. *One conical end and one smooth pole (LCF):* impossible, since only one orbit with Λ > 0 leaves P.
3. *Drift of the coordinates along the end or towards p (∫η dτ/τ, twist in φ):* does not enter, see (a) 6.
4. *Limit of the circle actions of higher rank, or without fixed points in N⁺:* excluded by the level spheres near S ≠ ∅.
5. *Exceptional orbits, which would make the last sentence of Theorem 7 trivial:* excluded, N3.
6. *Supremum of κ or P "attained" only at an added point:* κ → −1 and lim sup P ≤ 1 there, also for λ > 0.
7. *A complete LCF solution with t₀ = −∞, or a singular end at finite t₀:* 382 inward integrations of (2.6) with λ = 0 and random data near P: all end at finite t in a singularity (183 with b → 0, 199 with b → ∞), none has t → −∞ (chk_e.py). So only the smoothness of N_∞ at x selects the bowl, and the text uses it at the right place (the map w).
8. *A second body hidden behind a tip in (c):* excluded by the connectedness of N⁺.
9. *κ at the tip of a solution that is not LCF:* first-order test with the circle-symmetric mode of degree 2 on the cone, χ = t^σ, σ = (√57 − 3)/2 = 2.27 (chk_j.py; it solves the linearised equation): the first variation of κ is −(3/4)(3+√57) sin⁴φ t^σ, so κ → −1 at the tip and on the axis, as 3.5 says.

## Live file (12:30:03, sha256 c959b028...)

`diff` against my snapshot: in Sections 1 and 3 only (1) Theorem 7 now says "in the Gromov–Hausdorff sense" and "the convergence of (g_i,u_i) is smooth on compact sets": right, Step 1; (2) a direct proof of the local form is added at the end of Step 8. I checked (2) line by line by hand and with chk_h.py: the antisymmetrised identity, dR + (2/u)A(∇u,·) ∈ R du, the factor 3/2 for Z = ∇u, ⟨R(∇u,Y)∇u,Z⟩ = −|du|²Ric(Y,Z) in dimension 3, and the last lines. It is correct and makes [HPW, Theorem 7.9] unnecessary. A copy of the present check_link.py, which it cites as (7), prints ALL ZERO. The verdicts above hold for this version too.

## Dependence on Theorem 5 (not asked, done because the circle case rests on it)

I derived (3.10) again from Bochner's formula and (3.11)-(3.13), all by hand, and compared: residual 0 (chk_i.py). (3.9), the signs in Step 2 of 3.6 and the two cases of Step 3 there I checked by hand: correct.

## What I did not check

Steps 1-6 of 3.8 (read, not refereed); the proofs of Theorem 3 and Proposition 4, and Step 5 of the proof of Theorem 5 except for the uniqueness at the pole; the quoted theorems (F1)-(F3); the standard facts listed in Section 5; the numbers in Section 4.
