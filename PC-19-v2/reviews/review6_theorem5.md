# Review 6: Theorem 5 (section 3.6) and the parts of Theorem 2 it uses

Started Sun Dec 27 10:50:57 UTC 2026, written 11:08 and corrected 11:09 UTC the same day (`date -u`). Reviewer: AI agent, working alone, no network. Scripts: /workspace/reviews/work7/.

**Version reviewed.** solution.md was edited while I worked. My snapshots are work7/solution_snapshot_A.md (10:56, sha256 de01e6c8...) and _B.md (10:59, sha256 ed5c62f0...; still the current file at 11:06).
A and B differ only in Section 4. I first read Sections 1 and 3 at 10:51, before snapshot A; re-reading the Theorem 5 statements and 3.6 in B I saw no difference, but I have no file of the 10:51 state to compare with.
check_minprinciple.py also changed during the review; the version I ran has sha256 b34e4398...

## Verdict

**Theorem 5 is correct as stated, and I found no gap in its proof.** Identity (3.10) is right, and it is applied only where its hypotheses hold.
One sentence *after* the theorem (Section 1) is false as written and must be changed (R1). The last line of the proof uses a standard uniqueness fact without saying so (R2, one sentence to add). The other remarks are minor.

| Item | Verdict |
|---|---|
| Set-up: μ = 1, Γ not empty, Z continuous on Γ, A → 1/3 and Z → 1/3 at the ends | correct |
| Step 1, (3.9), A ≤ 1 | correct |
| Step 2, claim (3.10) | correct (derived again in two ways) |
| Step 2, minimum principle, Z ≥ 0 | correct |
| Step 3, case dN(p) ≠ 0 | correct |
| Step 3, case dN(p) = 0 | correct |
| Step 4, use of Theorem 2 parts 2 and 4 | correct; the hypotheses hold |
| Step 5, (3.14), umbilicity, maximal interval, closing up | correct |
| Step 5, last line "the bowl, up to scaling" | correct after a stated repair (R2) |
| Remark (λ > 0) | formula correct; two phrases too strong (R3) |
| 3.2: (3.1)-(3.4) | correct |
| 3.4 and Lemma 3, (3.8) | correct |
| 3.5: (3.5)-(3.7), part 4 | correct; one parenthesis wrong but unused (R4) |
| Section 1: Theorem 5, Theorem 2 part 4 | say what is proved |
| Section 1: paragraph after Theorem 5 | **false as written**, repair in R1 |
| Section 1: "What these statements do not say" | true, but the list is easily read as complete (R5) |

## 1. Theorem 5, step by step

**Identity (3.10).** Two derivations, no code shared with the authors' scripts.
 - *From raw tensors* (jet310.py, jet310c.py, last.py): Ricci tensor and Hessian of g = e^{2a}(dx²+dy²) + N²dθ² from Christoffel symbols; (E_2), μ = 1 and all their first derivatives imposed on the jets at a point; then dQ = 0. No Bochner formula.
   Exact rational arithmetic at random points: 300 points (145 with Z < 0) and 150 points with random values of the third-order jets that the equations leave free (81 with Z < 0). Failures: 0.
 - *Along the text* (alg310.py): (3.11), (3.12) → (3.13) → (3.10), symbolically in general position. Residuals of (3.13) and (3.10) are exactly 0. I also checked (3.11)-(3.13) by hand.
 - *On explicit non-LCF solutions* (explicit.py): g = f^α dθ² + f^β dz² + f^{−α−β}dr², u = r f^{(1−α−β)/2}, f = 1−2/r, α²+αβ+β² = 1. At 124 true critical points of Q both sides agree to 10⁻²⁷. All of these have Z > 0; Z < 0 is covered by the exact test only.

(jet310.py was written before I opened the authors' scripts, the others after. An intermediate script, jet310b.py, timed out and was replaced by jet310c.py.)

**Step 2, logic.**
 - *Attained:* Z is continuous on 𝒩 and Z → 1/3 at the finitely many ends, so {Z ≤ 0} is compact. Q ≥ 0 outside it, so inf Q < 0 is attained. Q = 0 on Γ, so the minimum lies in {ξ ≠ 0}, where Q is smooth. If Z < 0 held at a point of Γ, it would hold at nearby points of {ξ ≠ 0} as well.
 - *Hypotheses of the claim there:* dQ = 0, and Z < 0 gives u²|ζ|² = Y − 4Z + 4A ≥ −4Z > 0, so ζ ≠ 0 is automatic.
 - *Signs for Z < 0:* 8Z² > 0, −12Z³ > 0, −9YZ ≥ 0, 12YZ² ≥ 0, −¾Y²Z ≥ 0, and 2(1−A)Y ≥ 0 by Step 1.
 - Orbits with finite isotropy do no harm: everything is local on {ξ ≠ 0}.

**Continuity at the axis and limits at the ends.** At a point of Γ, Hess_g u is a multiple of the metric on the normal plane, and ξ/|ξ| tends to the normal plane, so Z extends. At an end, ξ is exactly the rotation field in the given chart, and the error in Hess_g u(ξ,ξ) is o(t⁻¹)|ξ|², so the quotient converges uniformly up to the axis.
Numerical test (ends.py) with a generic circle-invariant perturbation of relative size t^{−1/2}, cross terms included, evaluated up to 1−|cos φ| = 10⁻¹²: |A−1/3|, |Z−1/3|, |κ+1| and |P−P_cone| all decay like t^{−1/2}, uniformly.

**Step 1.** (3.9) checked by hand and in exact arithmetic (onshell.py). F is smooth on all of 𝒩, so Γ plays no role.

**Step 3.**
 - *dN(p) ≠ 0:* confirmed by hand without (3.10). dQ(p) = 0 gives Hess_h u(∇N,·) = 0, so Hess_h u = u⁻¹ e₂⊗e₂ with e₂ ⊥ ∇N; then Hess_h N(e₂,e₂) = −N/u² and Δ_hZ = −2/u².
 - *dN(p) = 0:* the Hessian relation, Δ_hu = 1/u, and the harmonic cubic part for a = b were checked in exact arithmetic (last.py). The sign argument is right: the two axes give −(a−b)a ≥ 0 and (a−b)b ≥ 0, so a = b = 1/(2u) > 0.
   For the leading part ν of degree d ≥ 3, ⟨dN,du⟩ = a d ν + O(|x|^{d+1}) by Euler's relation, Δ₀ν = 0 because Δ_hN = O(|x|^d), and ν has mean value 0. N is not constant because |ξ|² is analytic and vanishes on Γ, which is not empty.
 - Analyticity does not depend on the citation: g + u²dΩ² is an Einstein 5-metric, so DeTurck-Kazdan applies.

**Step 4.** The hypotheses of part 4 hold: the completion adds no points, there is at least one end, u is invariant by assumption, and the axis on an end gives a fixed point. Only the existence of a critical point in {ξ ≠ 0} is used. That needs (3.3), κ = −1 on Γ, κ → −1 at the ends and connectedness of {ξ ≠ 0}; it does not need Lemma 3 or (3.5)-(3.7).

**Step 5.**
 - (3.14) follows from (E_2) and dκ = 0: 40 exact points, no failure (onshell.py).
 - Umbilicity across Γ: a level surface meets Γ transversally in isolated points, and a disc minus a point is connected, so the principal curvature is constant across.
 - Maximal interval: a curve of finite length starting in Ω keeps t in a bounded interval. This excludes boundary points with t → ±∞ and shows that Ω is closed if t₀ = −∞.
 - Extension for a(t₀), b'(t₀) > 0: ω ↦ x_ω is injective by uniqueness of the gradient flow, and S² is compact, so the form extends by a uniform ε.
 - b'(t₀) = 0 < a(t₀) contradicts Step 3 at every ω off the axis. The rest (a(t₀) = 0, one point x, punctured ball) is right.

## 2. The parts of Theorem 2 that are used

**3.2.** (3.1) (with κ computed as the curvature of ĥ), (3.2), (3.3), (3.4) and (3.5) hold in exact arithmetic at 40 random on-shell points each, with random λ (onshell.py). I also followed the text proof of (3.3) line by line.

**3.4 and Lemma 3.** Correct. (3.3) multiplied by q holds across {dL = 0}, because that set has no interior.
(a) The lowest-order equation, the ODE for Θ and (3.8) checked by hand. For l = 3..14 the solution space is 2-dimensional and, numerically on a fine grid of combinations, every nonzero element changes sign (lemma3.py). Explicit instance: in the family above with α+β > 1 there is a critical line of u off the axis with a Hessian of rank 1; there κ' = κ'' = 0 and κ''' ≠ 0 (misc.py), as the lemma predicts for l = 3.
(b) Checked by hand.

**3.5, part 4.** The twist statement (mixed components of (E_2) proportional to d(wu²)) was computed again (misc.py). On the cone κ = −1, P = 1 − (2/3)sin²φ, A = Z = 1/3, μ = 1 (misc.py). The arguments at the ends and at added points are right; compactness of {κ = s} follows from the limits.

## 3. Attempts to falsify Theorem 5

 - *Schwarzschild × line* (α = 1, β = 0): A = 1−2M/r < 1, Z = M/r > 0, no critical point of u off the axis. Every local step of the proof is consistent with it. It escapes only through the ends (κ does not tend to −1), so the proof does not wrongly exclude it.
 - *The other members of the explicit family* are not complete solutions with u > 0 and a fixed circle: r = 2 is at finite distance, and u has a finite positive limit there only if α+β = 1, i.e. for (1,0) and for (0,1); in the second case N is constant, so there is no fixed circle.
 - *The bowl itself* (last.py): max A = 0.368, min Z = 0.293, both → 1/3. The theorem is not vacuous.
 - *Two or more conical ends*: excluded independently, since g + u²dΩ² would be a complete Ricci-flat 5-manifold containing a line (splitting theorem). Consistent with Step 5.
 - *Other smooth cones*: a cone dt² + t²h, u = tv over S² needs 2 Hess v = v(K−3)h. For nonconstant v, μ = 1 gives v'² = 1 − v² + k/v, and smoothness at both poles forces v₁v₂ = 1/3 and v₁² + v₂² = 2/3 for the extreme values of v, so v₁ = v₂, a contradiction (by hand; the algebra was confirmed with sympy). So "the cone" is the only smooth cone with link S², and nothing is hidden there.
 - From memory (no network) I know of no SO(3)×U(1)-symmetric Ricci-flat 5-metric asymptotic to the cone over S²×S², with S² never collapsing, other than the bowl.

## 4. Required changes

**R1 (Section 1, paragraph after Theorem 5).** "... and at least one piece must have λ > 0 and must not be the sine-cone" is false as written. Böhm's solutions with small min u are circle-symmetric and consist of two bowls, conical necks and a sine-cone, as the text itself says (Section 1, before Theorem 3). The words "for a non-LCF result" are missing. The sentence also silently uses that the correction is small at every scale (Theorem 3), and the precise sense of "conical". Proposed text:

> Together with Theorem 3 and Proposition 4 this says: suppose a gluing construction with circle symmetry, with a correction that is small at every scale, uses only pieces with conical points and conical ends in the sense of Proposition 4 and Theorem 5. Then every piece with λ = 0 is a cone or a bowl, and if the result is not LCF, at least one piece has λ > 0 and is not the sine-cone.

Two facts are used silently here and deserve a line each. (i) A λ = 0 piece has an end: otherwise ∫Δ(u²/2) = 0, but Δ(u²/2) = μ > 0. (ii) A small piece inherits the *circle* action, i.e. it sits on the axis: u is constant on orbits but tends to ∞ along a conical end, so an orbit cannot leave the piece through its end.

**R2 (3.6, last line of Step 5, or 2.6).** "The bowl, up to scaling" needs that the regular solution with given b(0) and μ is unique. This is true, but it is neither stated nor proved; 2.8 uses it implicitly ("solutions that are regular at a pole depend smoothly on the value of b there"). Repair, one sentence: g and u are analytic, and in the recursion for the Taylor coefficients (a_{k+2}, b_{k+1}/b(0)) at the pole the determinant is (k−1)(k+1)(k+2)² for m = 2, nonzero for k ≥ 2; the coefficient for k = 1 is fixed by μ = 1. (Checked in misc.py and, order by order without assuming parity, in bowl_unique.py.)

## 5. Recommended changes (nothing in the proof depends on them)

**R3 (Remark λ > 0).** The formula is right (200 exact points). But "the argument gives nothing where λu² > 1" is too strong: for A = 0 the value is −(2−λu²)(1−λu²), which is positive only for 1 < λu² < 2 and negative again for λu² > 2. Better: "the argument can fail where λu² > 1". And "in every closed solution" should be "in every closed solution with u not constant"; for constant u, λu² ≡ 1.

**R4 (3.5, part 4, last parenthesis).** "On an orbit with nontrivial isotropy du = 0 holds by symmetry" is false if 𝒩 is not orientable and an isotropy group Z₂ acts on the transverse disc by a reflection; the text allows non-orientable 𝒩. Not used. Restrict it to isotropy that acts by rotations.

**R5 ("What these statements do not say").** The list "such a piece could be ..." reads as complete. Add: a λ = 0 piece *with* circle symmetry whose ends are not conical (Schwarzschild × line exists), or are conical only in a weaker sense than equivariantly C².

**R6 (Section 4, R10).** "The question is closed by Theorem 5" follows a sentence about 24 couplings M. Theorem 5 is about (E_2), i.e. M = 4 only; say so.

**R7 (notation).** Step 5 uses (3.2), where F = log f, but Step 1 sets F = A − 1. Z is also the drift field in 3.4, and A the connection form in 3.1. Rename at least F in Step 1. The heading of Section 3 should name Theorem 5.

**R8 (optional).** With Theorem 5 and Proposition 4 the last clause of Theorem 2, part 4 (ring of minima for λ = 0) is vacuous. The text says this only for complete pieces.

## 6. Authors' scripts

Run again as they are: check_minprinciple.py, check_orbit.py, check_static.py, check_ring.py all end with ALL ZERO; num_minprinciple.py: 401 cases, worst relative error 1.5·10⁻⁸, none with Z < 0 (it says so itself). check_minprinciple.py (1) is a genuine test: it solves (E_2) and its derivatives for the jets and does not assume the result.

## 7. Not followed, not checked

 - There is no step of 3.6, 3.4, Lemma 3 or 3.5 (parts 3 and 4) that I could not follow.
 - Not checked: Section 2, in particular the proofs of Theorem 3 and Proposition 4, on which R1's paragraph rests; the global topology in 3.1 (read only, not needed for Theorem 5); the numerical test at the end of 3.5; Section 4 apart from the sentences that cite Theorem 5.
 - The citations from [HPW] were not compared with the source. For Theorem 5 only Prop. 2.8 (analyticity) matters, and that follows independently as noted under Step 3.
 - Claims of novelty were not checked.
