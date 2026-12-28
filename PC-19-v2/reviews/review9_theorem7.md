# Review 9: Theorem 7 and Corollary 3 (subsection 3.8), with the two later changes in 3.7 and after Proposition 6

Started: Sun Dec 27 11:46:39 UTC 2026, finished: Sun Dec 27 12:05:25 UTC 2026 (`date -u`). Reviewer: AI agent, fresh context, alone, no network.
Version read: /workspace/solution/solution.md, sha256 23d10845ccf362f753eb72ad0ba683e74d43fa9b66917e5987acbf6bbfa50fbe
(snapshot: /workspace/reviews/work10/solution_snapshot.md). Scripts: /workspace/reviews/work10/.
**The file was changed while I worked** (Sections 1 and 3 included, at about 12:01), using my unfinished draft: R1-R4, S1-S4, S6 and S7 are worked in, Theorem 7 is now stated in the stronger form of S7, and there is a new Step 8. The table and the lists R and S below refer to the first version. The section "Second version" is my check of the changed file. For the new Step 2 (S1) and Step 8 (S7) I am not an independent reviewer, because the ideas are mine.

## Verdict

**First version: correct after repairs of wording.** I looked for a gap in the main line (Steps 1-7) and found none; every step can be followed from the text and the quoted facts. Four sentences must be changed:
one auxiliary sentence in the set-up of 3.8 is false as written (R1, harmless where it is used), the "In particular" sentence after Corollary 3 does not follow from Theorem 7 as it stands (R2),
the word "isometric" is missing in Corollary 3 (R3), and one sentence of "What these statements do not say" calls "not excluded" what 3.8 excludes when ∫u² is bounded below (R4). No repair touches the statement of Theorem 7.

**Changed file (stronger Theorem 7, new Step 2, new Step 8): correct after two short additions in Step 8 (ii)** (T1, T2 in "Second version"). R1-R4 are done there. Steps 2 and 8 should be read once by someone other than me.

The result stands on Theorem 3, Theorem 5 and the quoted theorems (F1)-(F3) (and, in the changed file, [HPW, Theorem 7.9]); I checked how these are used, not their proofs.

## Step by step

| Step | Verdict | What I checked |
|---|---|---|
| (F1) | stated in the sources | [CN] 2.1: every tangent cone of a noncollapsed limit is a metric cone C(Z), Z compact. [CJN] "Almost volume cones are almost metric cones": convergence is measured GH with Hausdorff measure; for κ = 0 a constant ratio gives a ball in a metric cone; Theorem `t:cross_tangent_cone` (2) is Vol(Z) = lim n Vol B/rⁿ. The two statements at infinity follow as written. |
| (F2) | stated in the source, same definition | [CN] 2.1: "regular if every tangent cone is isometric to Rⁿ and otherwise singular"; main theorem: dim S ≤ n−4 for \|Ric\| ≤ n−1, Vol B₁ > v. |
| (F3) | follows from the source | [CN] Theorem `t:standard_epsilon_regularity`, applied to a small ball about a regular point and rescaled. |
| Hypotheses of (F1)-(F3) | hold everywhere | n = 5, κ_i = 4r_i² ≤ 4 = n−1 because r_i ≤ 1; Vol B(p,1) ≥ c(v) at every base point. All applications are to members of ℒ. |
| Set-up | one false sentence (**R1**) | Ric_G = 4G, Myers, Bishop-Gromov, equicontinuity of the actions (displacement at p over x is at most π u_i(x)/r_i, locally bounded), quotient convergence: correct. Vol(X) = 4π∫u². |
| Step 1 | correct | Rm bound, the volume estimate c s⁵ ≤ C s² Vol B(x,s), elliptic bootstrapping. |
| Step 2 | correct | Point picking: 10a(1+½+¼+…) = 20a. The harmonic radius after the second rescaling is ≥ s/b_i → ∞. The representation argument is right; the fixed point (0,z) lies at distance 1 < 10. So a non-singular point of the limit with u = 0 is really impossible. An independent three-line proof is in S1 below. |
| Step 3 (a) | correct | Uses only that o is fixed. |
| Step 3 (b) | correct | R×W ∈ ℒ because (1,y₀) lies over S; W is a cone with the vertex on the fixed line; u independent of z and of degree 1 because translations and dilations commute with SO(3); the arc has an end point because J is compact; half plane of dimension 2 against ≤ 1. |
| Step 3 (c) | correct | (3.17), first integral and v₁v₂ = 1/3 derived again by hand and with my own script. The orientability argument is needed (a projective plane would only give the ratio 1/3, which the volume bound does not exclude) and it is right. One component by volume: 2·(2/3) > 1. |
| Step 4 | correct, two terse places (S4) | Discreteness, N⁺ connected, one end, S finite, ratio 2/3 (for r → 0 at p ∈ S, for r → ∞ at any base point). |
| Step 5 | correct | u_i(x_i)/r_i ≤ 1. |
| Step 6 | correct | The definition of δ-close is met: r_i = u_i(x_i) exactly, u_∞(x_∞) = 1, G_N is complete on all three models, so the ball is relatively compact; μ = m−1 = 1. The cases r_∞ > 0, S ≠ ∅ and S = ∅ are exhaustive. |
| Step 7 | correct | ∂_ση = τHess t(e,e)/\|dt\|² − 1 is an identity for the displayed metric (my_checks.py (I)). The coefficient of dτ/τ after σ = αℓ_τ/π is αη(τ,ℓ_τ)/π − η(τ,αℓ_τ/π); it is odd at both poles and tends to 0. Only η enters, never ∫η dτ/τ, so nothing accumulates along the end. The result is literally the definition after Theorem 2. |
| Action on S³ without fixed points | covered | 3.1 uses no fixed point for the invariance of u; integrability is used only for T on N_∞, and T has fixed points because it rotates the spheres Σ_τ. |
| Circle action on N | correct, one reason missing (S4) | Flow lines stay in {u_∞ = c}, which is compact in N⁺. |
| Theorem 7, statement | says what is proved | No missing hypothesis found. |
| Corollary 3 | **R3** | Proof correct. |
| Sentences after Corollary 3 | **R2**, **R4**, S2, S3 | |
| Lemma 4, last two sentences | correct | \|Rm\|² = 4\|Ric\|² − R² in dimension 3 (my_checks.py (VIII)). I also recomputed (3.15) and (3.16) by hand. |
| Paragraph after Proposition 6 | correct | See the last section. |

## Required changes

**R1 (set-up of 3.8, false as written).** "By a diagonal argument ℒ contains the tangent cones of its members, and their tangent cones at infinity if r_i → 0."
At a point q over N⁺ this is false: the new scales are s_j r_i, and u_i/(s_j r_i) → ∞ near q, against the condition "u_i(x_i)/r_i is bounded" in the definition of ℒ (the SO(3) actions do not converge there, and there is no function u_∞ on the limit). In fact the tangent cone at q is R⁵, and Step 2 shows that R⁵ is never in ℒ (it would have regular points over S). The proof uses the claim only at points over S (Step 3 (b) at (1,y₀), Step 4 at p ∈ S), where it is true.
Repair, exact wording: "By a diagonal argument ℒ contains the tangent cones of its members at points over S (there u_∞ = 0, so u_i/(s_jr_i) stays bounded, even tends to 0, if i = i(j) is large), and their tangent cones at infinity if r_i → 0 (i(j) is chosen with s_jr_i ≤ 1/j)."

**R2 (Section 1, after Corollary 3, not proved as stated).** "In particular, a sequence of circle-symmetric solutions with λ = 4, μ = 1 that converges to the sine-cone is LCF from some index on."
The sense of convergence is not given, and the two hypotheses of Theorem 7 (∫u_i² ≥ v, min u_i → 0) are not among the assumptions. The sentence is true; one of the following is enough.
 - *Smooth version.* Write "... that converges to the sine-cone in C² on compact subsets of (0,π)×S² (after embeddings into S³) ..." and add at the end of 3.8: "Then ∫u_i² is bounded below and min u_i → 0. If infinitely many (g_i,u_i) were not LCF, take N from Theorem 7 for these. The embeddings converge to an isometric embedding of the sine-cone onto an open subset of N⁺ that preserves u. This subset is closed in N⁺, because u → 0 at both ends of the sine-cone and u_∞ > 0 on N⁺. N⁺ is connected, so N is the sine-cone, against (A)."
 - *Gromov-Hausdorff version.* Write "... such that (S³,d_{g_i}) converges to the sine-cone ..." and add: "At a maximum of u_i we have 1 − 4u_i² = u_iΔu_i ≤ 0, so u_i ≥ 1/2 there and, by |du_i| ≤ 1 and Lemma 4, |Rm| ≤ 16C₀ on the ball of radius 1/4. If the volume of this ball tended to 0, the balls would collapse with bounded curvature to a space of dimension ≤ 2; but the sine-cone has dimension 3. So Vol(g_i), hence ∫u_i² = Vol(g_i)/4 (see S2), is bounded below. If min u_i did not tend to 0, the curvature would be bounded for a subsequence and the limit would be a C^{1,α} Riemannian manifold, which the sine-cone is not at its tips."

**R3 (Corollary 3, a word is missing).** "every non-LCF solution on S³ with a nontrivial circle action" and "no space N ... with a nontrivial circle action". S³ always has nontrivial circle actions; the proof needs *isometric* ones. Write "nontrivial isometric circle action" in both places, and in the last sentence of Theorem 7 "and N has a nontrivial isometric circle action too, which preserves u" (this is what Step 7 proves).

**R4 (Section 1, "What these statements do not say", out of date after Theorem 7).** "A gluing construction with a further piece is not excluded either; such a piece could be ... or a complete solution with λ = 0 that is asymptotic to the cone and is not the bowl, if it has no circle symmetry, or a complete solution with λ = 0 whose ends are not conical, or only in a weaker sense than in Theorem 5".
Take a sequence with λ = 4, μ = 1, ∫u_i² ≥ v (by the text itself this covers "every construction in which the tips shrink and a body stays"). Steps 4 and 6 show that each limit of rescalings with r_i → 0 is the cone or a complete solution with one end, all of whose blow-downs are the cone. So a piece with a non-conical end *is* excluded there. With circle symmetry the "weaker sense" is excluded too: Step 7 derives the hypothesis of Theorem 5 from "all blow-downs are the cone" (it does not use there that N is the sine-cone).
Repair, exact wording for the last two alternatives: "or a complete solution with λ = 0 that is not the bowl and all of whose blow-downs are the cone, if it has no circle symmetry (with circle symmetry it is the bowl, by 3.8, Step 7, and Theorem 5), or a complete solution with λ = 0 that has other blow-downs (a non-LCF example is given after Theorem 2); by 3.8, Step 4, the last kind can occur only if ∫u_i² → 0 in the normalisation of Theorem 7."

## Recommended changes

**S1 (Step 2, a much shorter proof).** The point picking, the second rescaling and the representation theory can be replaced by: "Suppose that p_∞ is not singular and u_∞ = 0 there. By (F3) p_i is the centre of a harmonic coordinate ball Φ_i(B_s(0)) ⊂ X_i of fixed size s, which contains the metric ball of radius s/2. The fibre {x_i}×S² through p_i has diameter ≤ πu_i(x_i)/r_i → 0, so for large i it lies in this contractible set. But the projection S³×S² → S² restricts to a homeomorphism of the fibre, so the fibre is not contractible in X_i: a contradiction." I checked this argument; it needs only (F3). The present proof is also correct.

**S2 (meaning of the hypothesis on ∫u²).** By (1.1) with λ = 4, μ = 1, div(u∇u) = 1 − 4u². So ∫u² dvol = Vol(S³,g)/4 for *every* solution, and the hypothesis is Vol(S³,g_i) ≥ 4v. I suggest saying this after Theorem 7; it makes "excludes a collapse" exact. (Tested on five closed Böhm-type solutions, bohm_test.py: ratio 0.2500000000.)

**S3 ("every sequence").** "Theorem 7 turns the remark after Theorem 5 into a statement about every sequence of solutions with deeper and deeper tips": write "every sequence ... whose volume does not tend to 0". The restriction on ∫u² is mentioned only later in the paragraph.

**S4 (three reasons to add, one line each).**
 - Step 4, "so N⁺ is connected": "(N_∞ is a length space, S is discrete, and each p ∈ S has arbitrarily small punctured neighbourhoods diffeomorphic to (0,ε)×S², which are connected)".
 - Step 4, "N_∞ has one end": "(for large R the annuli R/2 < d(p_∞,·) < 2R are, up to scale, close to those of the cone, so they are connected, and consecutive ones overlap)".
 - Step 7, "extends to isometries of the compact space N": "(a curve in N through a point of S can be replaced by one around it on a small level sphere of u_∞ with an arbitrarily small increase of length, so N is the completion of (N⁺,g_∞) with its Riemannian distance)".

**S5 (a free addition).** If the circle action on S³ has *no* fixed point, then min u ≥ c(v) for all solutions with ∫u² ≥ v, LCF or not: otherwise by Step 4 (which does not use non-LCF) u_i has, for large i, a level surface near p ∈ S that is a 2-sphere; the connected group preserves it, and a circle action on S² has a fixed point. So Corollary 3 concerns only actions with fixed points, that is the class of Theorem 2.

**S6 ("[CN] (Section 5)" after Proposition 6)** can be read as Section 5 of [CN]. Write "[CN] (see Section 5 below)".

**S7 (optional, makes (A) and (B) sharper: the new piece is never LCF).** As stated, (A) only says "not the sine-cone", and a reader may ask whether N could be another LCF space. It cannot. Sketch, not needed for Theorem 7:
 - (A): let N⁺ be LCF and p ∈ S. Near p the two Ricci eigenvalues differ (as on the cone), so [HPW, Theorem 7.9], which is a local statement, and Step 4 give g = dt² + a(t)²γ, u = b(t), γ the round unit metric. All blow-ups at p are the cone, so the trajectory of (2.6) tends to P = (β,β,0) for s → −∞. For m = 2 the eigenvalues at P are 2/√3 and −√3/2 ± i√5/2 (unstable.py), so the unstable manifold is the curve of 2.6 and (g,u) is the sine-cone near p. Continuing along the normal geodesics gives a covering (0,π)×S² → N⁺ that preserves u. A nontrivial deck transformation would give an embedded projective plane in N⁺, hence in S³ by Step 1, which is impossible.
 - (B): the same argument from the end inwards gives the bowl, or a complete solution with a > 0 for all t; the latter has two ends, or is a quotient by the antipodal map of the slices (excluded as before) or by a reflection with a' = b' = 0 at some t, which (2.6) excludes, since p = q = Λ = 0 would give (b/a)² = −1.

## Second version (changed file, sha256 64bd2354807659e6afb8f905c4fba330630281ffc38cc0bbd3f1e2d379c2a174, snapshot work10/solution_snapshot_C.md)

Compared by `diff` with the first version: Section 2 and 3.1-3.7 are unchanged; the end of Section 1 (from the parenthesis after Proposition 6 on), 3.8, R5 and R9 in Section 4, and Section 5 changed. Checked again:

- *R1-R4:* repaired as proposed. The hypothesis is now Vol(S³,g_i) ≥ v; Vol(S³,g) = 4∫u² and Vol(X) = π Vol(S³,g) are right, and v is used consistently in ℒ, Step 5 and Corollary 3.
- *New Step 2:* correct and complete; nothing in Steps 3-8 uses the removed text (stabilisers, representations).
- *Theorem 7, new (A) and (B) ("not LCF"), "End of the proof":* the logic is right: N not LCF gives (A); N LCF gives the sine-cone by 8 (i), then Step 6 and 8 (ii) give (B); with circle symmetry Step 7 excludes the sine-cone, so 8 (i) gives (A).
- *Step 8 (i):* correct. [HPW, Theorem 7.9] is stated there as a local result, for points with dw ≠ 0 and two different eigenvalues of the Schouten tensor (that is, of Ric), under harmonic Weyl tensor and W(∇w,·,·,∇w) = 0; in dimension 3 this is LCF. The other points (unstable curve, continuation of the geodesics, F proper, deck transformations, projective plane) hold.
- *Step 8 (ii):* correct in substance, two reasons are missing (**T1**, **T2**).
- *Proof of the statement on sequences that converge to the sine-cone:* correct. (A limit of injective local diffeomorphisms is injective here because the limit is itself a local diffeomorphism.)

**T1 (required, Step 8 (ii), t₀ finite).** "then b(t) has a positive limit for t → t₀ and a(t) → 0; as in 3.6, Step 5, N_∞ is a rotationally symmetric solution on R³". In 3.6 the set Ω ≅ (t₀,∞)×S² is an open *subset* of the manifold; here F is only a local isometry, injective on the end, so 3.6 does not apply literally, and the reason for a → 0 is not given.
Repair: "The geodesics exist beyond t₀, so b = u_∞∘F and a² = |dF(e)|² (e a γ-unit vector) are analytic near t₀, and b(t₀) > 0. If a(t₀) > 0, the solution (a,b) would extend; so a(t₀) = 0, and all F(t₀,ω) are one point x. Then F(t₀+r,ω) = exp_x(r v(ω)) with a homothetic immersion v of S² into the unit sphere of T_xN_∞; it is a covering, so a diffeomorphism, and by its area |a'(t₀)| = 1. So (a,b) is the regular solution, the bowl (last item of 3.6, Step 5), and F extends to a local isometry of the bowl into N_∞, which is a covering. A deck transformation preserves b, which is strictly increasing on the bowl (2.6), so it fixes the pole and is trivial."

**T2 (required, Step 8 (ii), t₀ = −∞).** "It preserves b, and b(t) → ∞ for t → ∞, so it maps t to c − t for some c". The case t ↦ t is not excluded, and it is not said why slices go to slices.
Repair: "It is an isometry that preserves the nonconstant analytic function b(t), so it maps slices to slices and t to t + c or c − t. A translation with c ≠ 0 would make b periodic, but b(t) → ∞ for t → ∞; c = 0 is excluded as in (i), because F is injective on the end. So it maps t to c − t, ..."

**T3 (recommended, wording).**
 - "What these statements do not say": "a complete non-LCF solution with λ = 0 all of whose blow-downs are the cone, if it has no circle symmetry (with circle symmetry it is the bowl, ...)". A non-LCF solution is not the bowl; write "(with circle symmetry there is none, by 3.8, Step 7, and Theorem 5)".
 - R9: "by Theorem 7, with circle symmetry, a non-LCF body with λ > 0 and conical points" needs "if the volume stays bounded below (λ = 4, μ = 1)".
 - (A) "N is not LCF": say "the regular part of N". Step 8 (i): add after "are spheres": "|∇u_∞| and the curvature of the level surfaces are locally constant on them, so they are round".

## Paragraph after Proposition 6 and Lemma 4 (point 9 of the task)

- *Lemma 4.* "So Ric_{g̃_i} → 0 at the centre. But |Rm|² = 4|Ric|² − R² in dimension 3, and |Rm_{g̃_i}| = 1 at the centre: a contradiction." Correct: |Rm|² = |W|² + 4|Ric|²/(n−2) − 2R²/((n−1)(n−2)) with n = 3, W = 0. Ric → 0 at the centre follows from Ric = ε_i g̃_i + 2 Hess w_i/w_i and w_i → 1 in C^{2,α}. The form of the lemma used in 3.8 (λ = 4: |du| ≤ 1, u ≤ 1, |Rm| ≤ C₀/u²) is what it states.
- *"Proposition 6 also follows from the codimension 4 theorem".* Correct. With μ = μ_i = 1, |du_i| ≤ 1 gives u_i → u₀ uniformly on S³, so the total spaces converge to S³×S² with the warped product distance, without collapse. At each point of {x}×S² the tangent cone is R×C(ϑ)×R² ≠ R⁵, so the singular set has dimension ≥ 2, but [CN] allows only 5 − 4 = 1. The parenthesis states this without the argument, which is fine for a remark that is not used. (Wording: S6.)

## Attempts to break the statement

- *Böhm-type solutions* (LCF, min u from 0.12 to 0.0002; bohm_test.py): consistent with Steps 1-5, which do not use "not LCF": max u → 1/√3, the limit is the sine-cone, and the rescaled volume of the tube about the tip tends to 2/3 of the Euclidean value on the neck.
- *Schwarzschild × line* (λ = 0, u = r, complete, not LCF): its total space has volume growth r⁴, not r⁵, so it is not in ℒ. No contradiction, but see R4.
- *Half spaces* (R³×R² with u = |y|, that is, a limit with regular points where u = 0): excluded by Step 2, and independently by S1.
- *Projective plane as a link:* solves (3.17) and passes the volume bound (ratio 1/3); it is excluded only by orientability, which the text proves.
- *Links with v = 0 at the boundary* (hemisphere, v = cos r; this is R⁵): excluded by (b).
- *Circle action without fixed points:* the hypotheses cannot hold (S5), so there is nothing to check.

## What I ran

/workspace/solution/code/check_link.py: ALL ZERO; its items (1)-(5) are the statements they are quoted for. Own scripts: my_checks.py (identities of Step 7, algebra of Step 3 (c), generic stabiliser of the irreducible representation, volume ratio, |Rm|² formula), check_vi.py (Ric = 4G for the sine-cone total space, numerically at one point with 20 digits; in my_checks.py (VI) sympy does not reduce the symbolic expression to 0 and prints False; the numerical value is 0 to more than 100 digits), unstable.py, bohm_test.py, link_and_neck.py (for v₁ from 0.05 to 0.95 the solution of the link equation closes up at r = ℓ with cone angle 2π|f''(ℓ)/f''(0)| ≠ 2π, from 0.10·2π at v₁ = 0.05 to 5.8·2π at v₁ = 0.95, and it passes 2π only at v₁ = 1/√3; for the regular solution with λ = 4 and u = 10⁻⁷ at the pole, the volume of the tube of radius r about the tip, divided by 8π²r⁵/15, is 0.6959, 0.6695, 0.6670 at r = 10⁻⁵, 10⁻⁴, 10⁻³).

## What I did not check

- The proofs of Theorem 3 and Theorem 5 (I read the statements, the definitions and 3.1, 3.5, 3.6 far enough to compare hypotheses), and of the theorems in [CN], [CJN].
- The standard facts used without a source: convergence of isometric actions under pointed Gromov-Hausdorff limits, C^∞ convergence under curvature and injectivity radius bounds, dimension drop under collapse with bounded curvature (only in my repair of R2, second version).
- S7 is a sketch. Section 4 (except the changed sentence in R9) and the novelty claims were not reviewed.
