# Review 5: Theorem 2, parts 3 and 4 (solution.md, Sections 1 and 3)

Independent referee, 27 Dec 2026. I read only Section 1, Section 2.1/2.2 (for (1.1) and Lemma 1), Section 3 and the four scripts named in the task.

## 1. Overall verdict

| Item | Verdict |
|---|---|
| (A) Part 3: \|dN\|² + λN²/4 ≤ 1 and the bound for κ at critical points | Correct. No gap found. |
| (B) Part 4: pieces with conical points and conical ends; λ = 0 | Correct after one small repair (F1: P near the axis of the cone). No serious gap. |
| (C) The sentence "tips on one axis do not suffice ..." | Justified, if "piece" keeps all hypotheses of part 4 (F3). It can be made stronger: the "degenerate critical ring" never occurs (F2, with proof). |

I found no counterexample. I noticed no error in parts 0, 1, 2.

## 2. Verdict per step

### (A) Part 3

- **(3.5): right.** My derivation: let Δ'f = Δ_h f + 2⟨d log u, df⟩. The θθ-part of (E_2) is Δ'N = −λN. The D-part gives K h − 2 Hess u/u = Hess N/N + λh. So the Bakry-Emery-Ricci tensor of Δ' is Hess N/N + λh + 2 d log u ⊗ d log u.
  Bochner then gives Δ'P − ⟨d log N,dP⟩ = 2|Hess N|² + 4⟨d log u,dN⟩² − λ²N²/2. Expanding the right side of (3.5) and using Δ'N = −λN gives the same.
- **Strong maximum principle: used correctly.** The operator is Δ_h plus a drift with smooth coefficients on {N > 0}. The drift blows up at N = 0, but only the value P = 1 is used there. There is no zeroth-order term, and {P = s} is closed and open in the connected set int D.
- **P is continuous and P = 1 on Γ: right.** h and N are smooth up to Γ (3.1), and |∇N|_h = 1 there because the action is effective and g is smooth.
- **Third equation of (3.1), also for λ = 0: right.** I rederived it from the trace, the θθ-part and (1.1). There is no division by λ or μ.
- **(3.7): signs and norms right.** At dL = 0: dF = −d log N, and |d log N|² for ĥ = h/N² is N²|d log N|²_h = |∇N|²_h. Inserting (3.6) gives −3λ/2 + λ/4 = −5λ/4.
- **u(p)² > 4μ/(5λ) when inf κ < −1: right**, for the point p where the infimum is attained.

### (B) Part 4

- **No ends for λ > 0: right.** With C²-closeness, |Ric_g| and |Hess_g u|/u are O(t⁻²) on an end, but |λg| = √3 λ.
- **μ = 1 for λ = 0: right.** On the cone uΔu + |∇u|² = 2/3 + 1/3, and the assumed decay makes the error o(1). μ > 0 is really used (κ(p) > −1 and ΔL > 0), and it is justified.
- **3.1 for pieces (wu² constant, ξ^⊥ integrable): right.** Invariance of u is assumed, so the ground-state argument is not needed. The computation is local, {ξ ≠ 0} is connected (Γ has codimension 2), and wu² = 0 at a fixed point in 𝒩. See F5 for orientation.
- **Finite isotropy: harmless.** There ξ ≠ 0, so N, κ, P are smooth on a transverse surface, and the maximum principle works on {ξ ≠ 0} ⊂ 𝒩, not on the orbit space. See F4.
- **Several axes, circles or lines: harmless.** The normal bundle of the fixed set is rotated, so every component is a curve. The action is effective, so the rotation number is ±1 on each component, and κ = −1, P = 1 on all of them. Elements of the circle that act as reflections on a slice (non-orientable 𝒩) have ξ ≠ 0 there and change nothing.
- **Formulas for κ and P in terms of ξ: right.** ∇_ξξ = −N∇N and |∇ξ|² = 2|∇N|².
- **Values on the cone: right.** κ = −1, P = 1 − (2/3)sin²φ.
- **Limits at added points and ends: true, but the reason given for P is incomplete (F1).**
- **Maxima and minima are attained: right.** Outside neighbourhoods of the added points and ends the completion is compact, and the values on Γ are −1 and 1.
- **LCF criterion: right.** C = 0 on {ξ ≠ 0} iff dκ = 0. That set is connected, and Γ is not empty, so κ ≡ −1.
- **λ = 0, κ ≥ −1: right.** An infimum < −1 would be attained at an off-axis critical point, where κ > −1.
- **λ = 0, critical ring: right.** det ≥ 0 and trace = μN²/u² > 0 give Hess L ≥ 0 and ≠ 0.

### (C)

Justified by part 4 for circle-symmetric pieces with conical ends. "Or a degenerate critical ring" is needed for the proof as written, because a rank 1 Hessian ≥ 0 does not give a minimum. By F2 this case can be removed.

## 3. Findings

### F1. P near the axis of the cone. Fixable gap (small)

> "κ and |∇_ξξ|²/|ξ|² do not change under scaling and contain at most two derivatives of g, and λ|ξ|² → 0 at an added point; so κ → −1 and lim sup P ≤ 1 at the added points and at the ends."

For κ this is enough: κ is a polynomial in g, g⁻¹, two derivatives of g, and ξ. For P it is not: |∇_ξξ|²/|ξ|² is 0/0 on the axis, and closeness of g does not by itself give uniform closeness of a quotient there. This matters because P_cone = 1 exactly on the axis.

*Repair.* Let A = ∇^g − ∇^cone, a tensor with |A| = o(t⁻¹). Then ∇^g_ξ ξ = ∇^cone_ξ ξ + A(ξ,ξ) and |A(ξ,ξ)| ≤ o(t⁻¹)|ξ|². Dividing by |ξ| ≤ t/√3 leaves an error o(1) that is uniform on S² minus the axis. So P = P_cone + λ|ξ|²/4 + o(1) uniformly.
Only j = 0, 1 of the hypothesis are used. Numerical check: `r3_axis.py` (the error is linear in the perturbation and tends to 0 at the axis).

### F2. The degenerate case never occurs. Clarification (optional sharpening, with proof)

> "u needs a ring of minima, or a degenerate critical ring, off the axis."

This is correct but weaker than what the equations give.

**Lemma.** Let g be not LCF, ξ ≠ 0 and du = 0 at p.
(a) If Hess L(p) has rank 1, then κ has no local extremum at p.
(b) If Hess L(p) = 0, then κ has a strict local minimum at p (on a transverse surface).

*Proof.* Solutions are real analytic in harmonic coordinates (for m = 2, g plus u² times a surface metric of curvature μ is Einstein), so κ − κ(p) has a leading homogeneous part k_m ≠ 0 in normal coordinates of ĥ.

(a) Let L = L(p) + ax²/2 + O(r³), a ≠ 0. By (3.2) and (3.4), m ≥ 3. Multiply (3.3) by q = a²x² + O(r³). The lowest order is

    x Δ₀k_m = 2 ∂_x k_m .

Write k_m = r^m Θ(θ) with x = r cos θ. Then (cos⁻²θ Θ')' + m(m−2) cos⁻²θ Θ = 0. Test this with cos³θ (the solution x³, m = 3) on [−π/2, π/2]:

    (m(m−2) − 3) ∫ Θ cos θ dθ = −3 [Θ(π/2) + Θ(−π/2)] .

If m = 3, k_m is odd, so it changes sign. If m ≥ 4 and Θ ≥ 0, the left side is ≥ 0 and the right side is ≤ 0, so Θ = 0 on this half circle. The other half is the same, so k_m = 0, a contradiction. The case Θ ≤ 0 is the same.

(b) Let ℓ_j be the leading part of L − L(p). u is not constant, since otherwise g is Einstein, hence LCF. Then j ≥ 3 and S = O(r^j), so ℓ_j is harmonic, ℓ_j = c r^j cos(jθ + θ₀). By (3.2), dκ = 3 dq + O(r^{2j−2}), so κ − κ(p) = 3j²c² r^{2j−2} + ... > 0. ∎

*Consequences.*
- Part 2: if sup κ > −1, it is attained where det Hess u(p) > 0, a non-degenerate local maximum or minimum of u. If inf κ < −1, it is attained where det Hess u(p) < 0 or Hess u(p) = 0, a saddle (possibly with j ≥ 3 branches).
- Part 4, λ = 0: the transverse Hessian of u at p is **positive definite**.

*Suggested text for (C):* "A circle-symmetric λ = 0 piece as in part 4 that is not LCF has a ring of strict, non-degenerate local minima of u off the axis. Local minima of u on the axis, whatever their number, sizes and distances, do not suffice."

Checks: `r5_lemma.py` (the angular identity for m = 3 to 10; leading parts of κ on exact local solutions, also without reflection symmetry) and `r4_degenerate.py`.

### F3. The sentence (C) needs its hypotheses. Clarification

> "at λ = 0, tips on one axis, whatever their number, sizes and distances, do not suffice for a non-LCF piece"

- Read alone, this is false. Riemannian Schwarzschild₄ × R without its sphere factor, g = f⁻¹dr² + dz² + 16M²f dθ², f = 1 − 2M/r, u = r, is a complete solution with λ = 0, μ = 1, one axis {r = 2M}, and is not LCF. u has no critical point off the axis, and κ + 1 = 1 − 4x³ + 3x⁴ with x = 2M/r, so sup κ = 0 is not attained.
  It does not contradict part 4, because its end is not conical. *Repair:* write "for a circle-symmetric piece as in part 4 (all ends conical)". This example is worth adding: it shows that the condition on the ends cannot be dropped.
- "Tip" is not defined. It should mean a local minimum of u on the axis. For conical points at λ = 0, Proposition 4 already says more (the piece is the cone), so the new content of part 4 at λ = 0 concerns pieces without conical points. I did not referee Proposition 4.
- "Minima" means local minima of u.

### F4. Exceptional orbits. Clarification

If an orbit has isotropy Z_k acting on the slice by a rotation, then du = 0 on it by symmetry. So for pieces with such orbits (they exist for λ > 0, for example the sine-cone divided by (t,x) → (π−t,−x)) the bare statement "u has a critical point off the axis" has no content. Only the sign of the determinant and the value of κ have content. One sentence in 3.5 is enough. The proof is not affected.

### F5. Orientation in 3.1 for pieces. Clarification

> "so the argument of 3.1 applies: wu² is constant"

w = *(ξ♭∧dξ♭) needs an orientation, and part 4 does not assume that 𝒩 is orientable. *Repair:* wu² is locally constant up to sign, so (wu²)² is constant on {ξ ≠ 0}, and it is 0 at a fixed point.

### F6. "Rotates S² once". Clarification

The theorem allows any nontrivial action, but the definition says "the circle rotates S² once about an axis". This holds only after dividing by the kernel. Say so in the statement, or assume the action is effective.

### F7. Two missing half-sentences. Clarification

- > "So μ = 1 if λ = 0, by the asymptotics on an end."

  "So" does not follow from the sentence before it. The reason is that for λ = 0 at least one end is assumed.
- > "P extends continuously to Γ = {ξ = 0}"

  No reason is given for pieces. The last lines of 3.1 are local and give it: N = r·(smooth positive), and h is smooth up to Γ.

### F8. The numerical paragraph. Clarification (not part of the proof)

- > "the leading term r^K cos(K·) with K < 2, which is of saddle type"

  On a cone of angle 2π/K this function has one positive and one negative sector, so topologically O looks like a regular point. Only the Hessian determinant is negative. Better: "whose Hessian has negative determinant".
- `check_ring_num.py` prints six states and the text quotes three. For the state K = 0.87 it prints max κ+1 = 0.0469. That number is a finite-difference artefact at S ≈ 1: at the same point the steps 2·10⁻³, 10⁻³, 5·10⁻⁴ give +0.047, +0.236, −0.119 (`r7_stateC.py`).
  Away from O the largest stable value is κ+1 = +0.0012, at a point where |dL| = 0.42. I found no off-axis critical point of u away from O on a 201 × 80 grid, and κ+1 = −0.042 at O. For an exact solution the argument of 3.4 does not allow this, so κ is wrong by about 10⁻³ in this state and it cannot serve as a test. The text should say that it is left out, and why.

## 4. Attempts to break the statements

- **Schwarzschild₄ × R or × S¹, λ = 0.** Not LCF, no off-axis critical point. Excluded only by the conical-end hypothesis (F3). κ ≥ −1 and P ≤ 1 hold.
- **5-dimensional Schwarzschild (Tangherlini), u = r sin χ, λ = 0.** Not LCF. The completion adds curves where u = 0, so it is excluded. κ = −3y² + 2y³ with y = (r₀/r)² lies in [−1, 0).
- **5-dimensional Schwarzschild-de Sitter, λ > 0.** Not LCF. Excluded for the same reason. (3.5) and the κ formula hold.
- **Flat space.** u = 1 has μ = 0 and a Euclidean end. u = z lives on a half-space, and the completion adds a plane. Both are LCF.
- **Cone, sine-cone, S² × interval with u = cos, round S³ with constant u.** κ = −1 in all cases, as it must be.
- **Quotients.** Sine-cone/Z₂ (RP³ minus a point, one conical point, one axis, one exceptional orbit) satisfies the hypotheses and is LCF. Links other than S² are excluded by the definition of asymptotics.
- **u without critical points.** Only LCF by part 2; the cone is the example.
- **λ = 0 without ends.** Excluded by hypothesis. Nothing is lost: closed and smooth means flat with u constant.
- **Local solutions at λ = 0 with a ring of minima or a saddle ring off the axis.** These exist as power series with arbitrary data, so parts 2 and 4 are truly global statements. The local sign rules hold in every example.

## 5. Independent computation (all in /workspace/reviews/work6)

- `r1_jets.py`: exact rational power series of non-LCF local solutions (λ = 0 and λ > 0; regular, minimum and saddle points) in the gauge g = dx² + B²dy² + N²dθ². (E_2), μ, κ = N²K + NΔN − |∇N|², the third equation of (3.1), (3.2), (3.3), (3.5) have zero residual to the reliable degree (5 to 7). (3.4) and the equality in (3.7) are exact at the critical points.
- `r2_explicit.py`: the explicit solutions of Section 4, with my own 3-dimensional tensor code. Both formulas for κ and both for P agree. The (3.5) residual is 0 for the Schwarzschild-type and flat solutions. For the others sympy leaves terms with DiracDelta(sin z) from |sin z|, which vanish off the axis.
- `r3_axis.py`: uniformity of P and κ up to the axis of the cone (F1).
- `r4_degenerate.py`, `r5_lemma.py`: the lemma in F2.
- `r6_wedge.py`, `r7_stateC.py`: position of sup κ and inf κ on the stored numerical states (F8).
- The authors' `check_orbit.py`, `check_static.py`, `check_ring.py`: all residuals 0. `check_ring_num.py 2000`: runs, and its numbers agree with the text. It imports other modules and data of the project; I executed these but did not read them.

## 6. Not checked

- Existence of non-LCF pieces at λ = 0. Part 4 could be empty there. I made no global numerical search for a counterexample.
- The cited theorems (HPW) and analyticity of solutions, which F2 uses, were not looked up. Analyticity is standard for Einstein metrics.
- Parts 0 to 2 were read and their formulas tested, but not refereed again line by line. Theorems 1 and 3, the corollaries, Proposition 4 and Section 4 were not refereed.
- Accuracy of the stored numerical states beyond F8.
