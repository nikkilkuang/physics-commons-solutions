# Referee report 1: Theorem 1 and Corollary 1 (solution.md, Sections 1 and 2)

Reviewed: `solution.md` lines 1-152 (file time 04:28:21, md5 of those lines `72f056dfca39697426e5f52e773d6400`), `code/check_R1.py`, `code/check_bounds.py`.
Nothing else of the solution was read. Sources of arXiv:1010.5488 and arXiv:1105.4648 were opened (two requests).
My scripts and outputs are in `/workspace/reviews/work1/`.

## Overall verdict: proof stands after listed repairs

- **Fatal problems: none.**
- **One technical gap (R1)**, in the slice step of Section 2.5. As written, the argument does not give an ε that is uniform in the C^{2,α} topology.
  The claim itself is true. A complete repair is given below. The path statement of Corollary 1 does not depend on the gap.
- **Seven presentation points (P1-P7)**, none of which affects correctness.

| # | Item | Verdict |
|---|------|---------|
| 1 | Linearised equations, (2.3), (2.4), "all ℓ" | correct |
| 2 | Lemma 1, maximum principle, boundary and poles | correct |
| 3 | Pole behaviour, boundary term in (2.5) | correct |
| 4 | Equality case m = 3; ℓ = 1 polar and axial | correct |
| 5 | Section 2.4 (constant u₀) | correct |
| 6 | Section 2.5 | **gap (R1), repairable**; the rest of 2.5 is correct, including the kernel argument |
| 7 | Corollary 1 | correct (see P6 for what it does not say) |
| 8 | Statement of Theorem 1 = what is proved | correct after R1; without R1 the text proves it for C^{3,α}-closeness |

## R1. The gap: uniformity in the slice step

**Location.** Section 2.5, "Slice": "apply the inverse function theorem to (X,v) ↦ δ_{g₀}(φ_X^*g) + Σv_iω_i".

**Problem.** Theorem 1 needs one ε for all smooth g with ‖g − g₀‖_{C^{2,α}} < ε. In the spaces used (X ∈ C^{3,α}, values in C^{1,α}), the X-derivative of
δ_{g₀}(φ_X^*g) contains second derivatives of g, measured in C^{1,α}. So it is controlled by ‖g − g₀‖_{C^{3,α}}, not by ‖g − g₀‖_{C^{2,α}}.
Example (flat model): k_n = εn^{−2−α}cos(nx)dx² is bounded by Cε in C^{2,α}, but with Y = ∂_x the derivative changes by δ(L_Yk_n) = −k_n''dx, whose C^{1,α} norm is about εn.
So the inverse function theorem, applied metric by metric, gives no lower bound on the neighbourhood that is uniform in n.

`ref_slice.py` (ε = 1, α = 1/2, n = 4 to 1024): ‖k_n‖_{C^{2,α}} goes from 1.79 to 1.16, the derivative term in C^{1,α} from 7.0 to 1187, and the same term in C^{0,α} from 1.63 to 1.16.

The cited proof has the same weakness: [GV, Lemma 2.10] says "It is clear that 𝒩 is a continuously differentiable mapping" in the analogous spaces. The *statement* of that lemma, with the divergence in place of their operator, is what is needed here.

**Repair (complete).** Let k = g − g₀, φ_X = exp_{g₀}X, P = δ_{g₀}L_{(·)}g₀. Write δ_{g₀}(φ_X^*g) = PX + q(X) + B_k(X), with q(X) = δ_{g₀}(φ_X^*g₀) − PX and B_k(X) = δ_{g₀}(φ_X^*k).
1. Work first in C^{2,α} → C^{0,α}. There q is smooth and vanishes to second order at 0.
2. B_k is linear in k, and for X, X' in the unit ball ‖B_k(X) − B_k(X')‖_{C^{0,α}} ≤ C‖k‖_{C^{2,α}}‖X − X'‖_{C^{2,α}},
   because ∂k∘φ_X − ∂k∘φ_{X'} is an integral of (∂²k)∘φ_s contracted with ∂_sφ_s. Also ‖B_k(0)‖_{C^{0,α}} ≤ C‖k‖_{C^{2,α}}.
3. (X,c) ↦ PX + Σc_iω_i is an isomorphism (C^{2,α} ∩ Killing^⊥) × R^κ → C^{0,α}. The contraction principle gives a solution with ‖X‖_{C^{2,α}} ≤ C‖k‖_{C^{2,α}},
   and the size of the ball depends only on (g₀, α). Pairing with ω_j gives c = 0.
4. X solves a quasilinear elliptic system with smooth coefficients, so X is smooth. The Schauder estimate for P from C^{1,α} to C^{3,α}, with ‖q(X)‖_{C^{1,α}} ≤ C‖X‖_{C^{2,α}}‖X‖_{C^{3,α}}
   and ‖B_k(X)‖_{C^{1,α}} ≤ C‖k‖_{C^{2,α}}(1 + ‖X‖_{C^{3,α}}), gives ‖X‖_{C^{3,α}} ≤ C‖k‖_{C^{2,α}} after absorbing.
5. Hence φ_X^*g − g₀ and φ_X^*u − u₀ are small in C^{2,α}, which is what the implicit function theorem step needs.

**Cheaper alternative.** State Theorem 1 with C^{3,α}-closeness. The derivative is then uniformly controlled and the text's argument works as it stands. The path statement of Corollary 1 is unaffected, since its paths are continuous in C^{3,α}; its last sentence (bifurcation, "C^{2,α}-close") would then have to say C^{3,α}.

## Item by item

### 1. Linearised equations: correct
- `check_R1.py 1 2 3 4` reproduces residual 0 everywhere.
- `ref_symbolic_allL.py`: my own derivation, by a different method (first-order expansion of the coordinate formula for Ricci). The harmonic is abstract, Y'' = −cot φ Y' − LY with **symbolic L = ℓ(ℓ+1)**,
  H₀, H₁, K, G, V, w₁, w₂ are all kept, and b is nonconstant. It confirms (2.1), the gauge formulas (2.2), H₀ = −2mχ, Ψ' = m(m+1)χb'/b, p, (2.4), the trace equation −(L−2)bΨ and the axial
  coefficient (L−2)/(2a²)·b·w₁. It also confirms that b'/b^{m+1} solves the χ equation exactly when L = 2, and that the unused trace equation is consistent with the others.
- `ref_nonlinear_jets.py`: no linearisation formula used. The predicted perturbation is inserted in the full nonlinear equation at random points (60 digits, b' ≠ 0) with **non-axisymmetric** harmonics, ℓ = 1, 2, 3, 4, 5, 7.
  The residual scales as ε² in all cases. A 1% error in Q_ℓ, in the Ψ equation or in H₀ = −2mχ gives ε¹.
- "Checked for ℓ = 1..4, hence for all ℓ": the inference is **valid**. In the gauge used every coefficient is affine in L, the coefficient mb of χ'' does not contain L, and two values of ℓ would suffice. The symbolic-L derivation makes the inference unnecessary.

### 2. Lemma 1: correct
- Identity re-derived by hand for any circle-symmetric solution (Bochner with Ric − m Hess log b, plus Δ_bN = −λN), and checked numerically (`ref_misc.py`): residual 1e−41, while the constant 1.1·λ/(m+2) fails.
- Maximum principle: the operator has no zero-order term and smooth coefficients on the connected set N > 0. ∂(Q/~) = {N = 0} contains both poles.
  Since P − 1 = N²(λ/(m+2) − K_θ) with K_θ smooth on S³, P is smooth and equals 1 on the whole boundary, poles included. No boundary-point argument is needed.
- `ref_background.py`: on 18 closed nonconstant solutions (m = 1.2 to 3.5) min K_θ lies between 0.68λ and 0.84λ, well above λ/(m+2).

### 3. Poles and boundary term: correct
- `ref_poles.py`: random polynomial (hence smooth) symmetric 2-tensors, projected exactly in rational arithmetic onto degree ℓ = 1..4. All claimed orders and parities hold: H₀, K, G = t^{ℓ−2}e, H₁ = t^{ℓ−1}e, ξ₀ = t^{ℓ−1}e, div h as stated, and w₁ = O(t³) for ℓ = 1.
- Boundary term: wy² = a⁶b^{−m−2} = O(t⁶) and z = t^{ℓ−2}e, so the term is O(t^{2ℓ+1}) for ℓ ≥ 3 and O(t⁷) for ℓ = 2. All integrals converge. The same holds at T.
- `ref_energy.py`: with χ integrated using my own q (not (2.4)), identity (2.5) on [0,s] holds to a relative error of at most 2.1e−9 on five true backgrounds. z is positive and nondecreasing, and χ is singular at T.
- Removability of the poles: correct. Boundedness of ξ alone already excludes a distribution supported at the point.

### 4. Equality case and ℓ = 1: correct
- m = 3, ℓ = 2: correct. At t*, a''/a would have to be both −4λ/5 and one of 0, −λ/5.
- ℓ = 1 polar: the formulas for ξ₀, ξ₁', the C-shift and the C₁-shift are verified symbolically (`ref_misc.py`). Fixing C at t = 0 is enough: χ ≡ 0 then holds on all of (0,T), so nothing has to be matched at T. There is no division by b'.
  ξ₀ is bounded and ξ₁ = O(1/dist) at both poles, so ξ is bounded there and smooth.
- ℓ = 1 axial: w₁ = O(t³) at both poles makes c smooth and even at both. The free constant in c is a Killing field.

### 5. Section 2.4: correct
- All formulas checked by hand (Bianchi step, the two excluded eigenvalue conditions j(j+2) = 4 and j(j+2) = 2, Δ_L = ∇*∇ + 3λ on TT). Nothing here uses m₀ ≤ 3.
- `ref_kernel_galerkin.py`: exactly one zero singular value at ℓ = 0, the mode (0, const), and none for ℓ = 1, 2, 3.

### 6. Section 2.5: gap R1; everything else correct
- Symbol: injective (by hand, and `ref_misc.py`). Projection Π, surjectivity onto ran 𝓛 ∩ C^{0,α}, implicit function theorem at (0; m₀, λ₀), equivariance: correct (small additions in P4, P5).
- Capture: every nearby solution, once in the slice, is a zero of Φ, hence of ΠΦ, hence equals k + ζ(k,m,λ). No solution is lost. This uses the slice with C^{2,α} smallness, i.e. R1.
- Kernel argument: complete. Degree 0 is invariant by definition, degrees ℓ ≥ 1 are covered by Lemma 2, and the paragraph showing that the isometry algebra is so(3) is correct and is needed for ξu₀ = 0.
- Independent global test of Lemma 2, using neither the paper's gauge nor its pole analysis (`ref_kernel_*.py`): smallest singular values of (E', δ) over globally smooth tensors.
  Polar, 8 nonconstant backgrounds (m = 1.2, 2, 3, 3.5), ℓ = 1..4: all at least 0.377. Axial, 3 backgrounds, ℓ = 1..3: all at least 0.67. The only near-zero value is the scaling mode (0,u₀) at ℓ = 0.
  Controls: without the gauge condition zero modes appear (1e−14), and an artificial operator with known TT kernels is flagged exactly at the predicted ℓ.

### 7. Corollary 1: correct
- Closed: the Cotton tensor is continuous in C³. Open: an LCF solution on S³ is (1.2) with b constant or not, and Theorem 1 covers both, so paths through constant-u solutions are fine. m_s = 3 is allowed.
- [HPW, Thm 1.5 and Prop. 2.1] say what is claimed, for real m > 1, and HPW state that for n = 3 "harmonic Weyl" means LCF. I re-derived the local algebra for n = 3 (`ref_cotton.py`): Cotton = 0 forces
  Ric(∇u,·) ∥ du and equal tangential eigenvalues, with factor m+1 ≠ 0. (1.1) is also confirmed for real m.

### 8. Statement versus proof: correct after R1
- m₀ in (1,3], m allowed slightly above 3, λ variable, u₀ constant or not, S³ only: all as proved. The bound m₀ ≤ 3 enters only through Q_2 ≥ 0. At m = 3.5 I see no ℓ ≥ 1 kernel numerically (two backgrounds only), so 3 may be a limit of the method rather than a real threshold.

## Presentation points (not fatal, not gaps in the result)

- **P1** (2.3, first paragraph). SO(3)-equivariance does not separate polar from axial parts: dY and ⋆dY span isomorphic representations. Use O(3)-equivariance, which the background has.
- **P2** (Lemma 2, statement). The proof treats one ℓ at a time and never sums over ℓ. Harmless, since 2.5 applies it degree by degree to a finite-dimensional kernel. Either state it per degree, or take ξ_ℓ ⊥ Killing fields and use the elliptic estimate for L.
- **P3** (2.3(b)). "ξ is smooth as in (a)" needs a line: |h| bounded gives w₂ bounded, so |ξ| = a|w₂||S| is bounded.
- **P4** (2.5, Conclusion). Say that the neighbourhoods are 𝒢-invariant (use norms built from g₀), and that φ is smooth (step 4 of R1); otherwise the a, b obtained are only C^{2,α}, while (1.2) asks for smooth ones.
- **P5** (2.5). (𝓛*𝓛)⁻¹ must be the Green operator (zero on 𝓚). 0 < α < 1 is never stated. v denotes both the variation of u and the coefficients v_i.
- **P6** (Corollary 1, "In particular"). The result concerns paths in C^{3,α} and C^{2,α}-close bifurcation. ε depends on (g₀,u₀) and is not uniform along Böhm's sequence, so non-LCF solutions approaching LCF ones only in a weaker sense
  (for instance near the conical limit b(0) → 0) are not excluded. The same open-closed proof works for connected sets instead of paths, which is the better form for bifurcation continua.
- **P7** (`check_R1.py`). Without arguments it tests nothing, prints nothing and exits 0. It never asserts. Give the command `check_R1.py 1 2 3 4` in the text or add assertions. The docstring says ℓ = 1..5, the text 1..4.

## Limits of this review
- The global patching argument in HPW Theorem 1.5 was read, not re-proved.
- The kernel tests are floating point, on finitely many backgrounds, and Galerkin values approach the true minimum from above. They are evidence supporting the written proof, not a substitute for it.
- Only backgrounds symmetric about the equator were tested. A scan for asymmetric closed solutions (m = 2, 3, λ = 1, b(0) from 0.004 to 8, `ref_asym.py`) found none. The proof does not use this symmetry.
- One exponent in `ref_energy.out` reads −3.49 instead of −3. `ref_energy_outlier.py` traces it to shooting error of the background near T (−2.997 with the mirrored background).
