# Review 3: Theorem 3 (Section 2.7), Lemma 2 (d) and Section 2.6 of solution.md

Independent referee report. Read: solution.md (Section 1, 2.1-2.7), check_uniform.py, check_cone.py, check_R1.py, check_uniform_num.py.
Not read: log, plan, earlier reviews, scratch. My own scripts are in /workspace/reviews/work4.

## 1. Overall verdict

**Theorem 3 stands after repairs, and every repair is one or two lines.** I found no serious gap, no kernel element, no sequence that contradicts it and no hidden non-uniform constant.

One sentence of the proof is wrong as printed: an inequality in Step 3 has the wrong direction. The correct inequality is already available from Step 1 (2). The last sentence of Step 4 needs a short argument that is not written. Everything else below is a clarification.

(B) Lemma 2 (d) is correct. (C) Section 2.6 is correct.

## 2. Verdict per step

| Part | Verdict |
|---|---|
| Statement of Theorem 3, scaling, constant u₀ | OK (see R6 for the informal remark after it) |
| Step 1 (1), (2), (3) | OK |
| Step 1 (4), Claim A | OK (R5, one detail) |
| Claim B (i), (ii) | OK |
| Claim B (iii) | OK (R4, placement of one sentence) |
| Claim C | OK |
| Step 3, formulas (2.12), (2.13) | OK (R3, E should be written out) |
| Step 3, operator 𝒮 near the poles | **gap, fixable** (R1, wrong inequality) |
| Step 3, fixed point | OK |
| Step 4, linear part | OK |
| Step 4, last sentence | **gap, fixable** (R2, missing argument) |
| (B) Lemma 2 (d) | OK |
| (C) Section 2.6 | OK |

## 3. Gaps and repairs

**R1. Step 3, wrong inequality (fixable).** Sentence: "|w|/a ≤ CWr² as in 2.3 (c), because the second Taylor polynomial of a degree-1 axial tensor is purely quadratic, and a ≤ Cbr. So |f'| ≤ CWr/b".
From |f'| = |w|/a² ≤ CWr²/a one needs a *lower* bound for a. The printed "a ≤ Cbr" is true but gives nothing here.
Repair: write "and a ≥ cbr". By Step 1 (2), d(a/b)/ds ≥ 1/2 where a/b < ρ_*, so a ≥ br/2 near the pole, and a/b ≥ ρ_* further out. With this the bounds on f and Z hold, uniformly.

**R2. Step 4, last sentence (fixable).** Sentence: "They form a compact group isomorphic to SO(3) that acts smoothly on S³ with orbits φ({t}×S²) and preserves u. So (g,u) is rotationally symmetric."
The definition (1.2) needs a smooth normal form. The sentence at the end of 2.5 covers the *standard* action, but here the action is conjugate to the standard one only through φ, which is C^{3,α}.
Repair: p = φ(pole) is fixed. The isotropy representation on T_pS³ is faithful, because an isometry that fixes p with identity differential is the identity. So it is the standard representation of SO(3) on R³, and exp_p is equivariant. Geodesics from p are orthogonal to the orbits, since ⟨γ',K⟩ is constant along γ and K(p) = 0 for each Killing field K of the action. All orbits other than the two fixed points are 2-spheres, so polar coordinates at p cover S³ minus the other fixed point, and g = dr² + a(r)²γ, u = b(r).

**R3. Step 3, the term E is asserted but not given (clarification).** Sentence: "with E bilinear and ‖E(Ω,S)‖_{C^{1,α}} ≤ C‖bΩ‖_{C^{1,α}}‖u₀^{−2}S‖_{C^{2,α}}".
The formula is E(Ω,S) = R_Ω(S_tt) dt + L_{R_Ω}(S_{t·}), with L taken slicewise. The estimate should be stated for Ω that vanishes near the poles. Without this, bΩ need not be C^{1,α} on S³ at a pole (a function of s with nonzero derivative there is not C¹). In the proof Ω does vanish near the poles, so nothing breaks.

**R4. Claim B (iii), polar ℓ ≥ 2 (clarification).** "With χ = 0, Ψ is constant and the trace equation gives Ψ = 0" stands inside the bowl paragraph. It is also needed for the cone and the sine-cone, where the text stops at χ = 0. The same argument applies; move the sentence out.

**R5. Claim A, case (I) (clarification).** "It is not constant: by 2.4 and 2.5 every solution near (g₀,const) has constant u." To quote 2.5 one needs C^{2,α} convergence on S³. Say that [0,T_i] is reparametrised to [0,T_∞] by a map that is a translation near the poles.

**R6. Remark after Theorem 3 (wording).** "this is a much weaker condition than closeness in a fixed C^{2,α}(g₀)-norm with ε depending on (g₀,u₀)". The u-part of d is a *relative* condition, |u − u₀| < εu₀. At the tips this is stronger than |u − u₀| < const. So Theorem 3 does not give a uniform ε in the C^{2,α}(g₀)-norm.
What follows, with λ = m+2: d < ε holds if ‖g−g₀‖_{C^{2,α}(g₀)} < cε and ‖u−u₀‖_{C^{2,α}(g₀)} < cε·min u₀, with c depending on m, α only. I suggest saying this instead.

**R7. Small points.**
- The definition of 𝔹 should say explicitly that X₁ is of type 𝒫₁, that f = 0 at s-distance ≥ 2 from the poles, and that Ω = 0 at s-distance ≤ 1.
- Continuity of the fixed-point map also uses Claim C with α' in place of α (for one fixed background). Say so.
- For Z the right side in "Poles" is C^{2,α}, not smooth, so the conclusion is Z ∈ C^{3,α}, as used.
- Symbols are reused: N, P, p, W, S, 𝒮 each have two or more meanings in 2.3-2.7.
- The docstring of check_cone.py refers to a remark that no longer exists.

## 4. Reasons for the "OK" verdicts

**Statement.** d, μ and G₀ are invariant under (g,u,λ) → (c²g, cu, c^{−2}λ), so λ = m+2 is no restriction. For constant u₀ there is one solution up to isometry, so Theorem 1 gives one more ε.

**Step 1.** (2.7), (2.8), (2.9), the characteristic polynomial and the monotone quantity W are correct. The maximum principle for F also works at a pole. The limit list (I)-(IV) is complete. If b → 0 at one pole, the trajectory follows the bowl, passes the cone point P, follows the sine-cone and comes close to −P. Then (2) forces it into the other pole, so b → 0 there too, and the same description from the other end covers the rest. A limit with constant u is excluded because the constant solution is isolated.

**Claim B.**
- (i) The bracket aa''−a'²+1 equals m/(m+1) on the cone and the sine-cone.
- (ii) The boundary term is bounded, so the energy is finite, so X and L_Xg tend to 0 at the conical ends. There is no circularity.
- (iii) I checked the three limits separately. The boundary terms at conical ends vanish: O(t^{m+1+2s₊}) on the sine-cone as t → 0, and O(R^{m+1+2s₋}) on the bowl with s₋ < −(m+1). For ℓ = 1, b' → ±β ≠ 0 makes ξ bounded. For ℓ ≥ 2 the axial equation is algebraic, so those modes are pure gauge as well.

**Claim C.** The contradiction argument is complete. The norm in C^{2,α} (or C^{3,α}) stays bounded after normalising the sup norm, and type 𝒫₁ survives in the limit because O(3) acts with bounded orbits.

**Step 3.**
- (2.13) is what Step 4 needs. (2.11) applies to 𝒫₁k only if 𝔅(𝒫₁k) = 0, and x = x₀ + x₁ needs the rotation part to be 0.
- At a fixed point both conditions of (2.13) hold: f'+Ω = −w/a² cancels the rotation part of S, and the X₁-equation is the second condition.
- Self-map: the new norms are ≤ C₁(ε + K²ε²). Take K = 2C₁ and ε ≤ K^{−2}. C₁ depends on m, α only.
- No derivative is lost. X ∈ C^{3,α} gives S ∈ C^{2,α}, then w ∈ C^{2,α}, f ∈ C^{3,α}, bΩ ∈ C^{2,α}, E ∈ C^{1,α}, X̂₁ ∈ C^{3,α}. Ω̂ involves no derivative of Ω.
- The total angle of A may be large, but only bΩ enters the estimates.

**Step 4.** Φ(x₀) has degree 0 by equivariance, and the remainder is quadratic with uniform constants. The absorption is correct.

**(B) Lemma 2 (d).** For all ℓ the halved angular trace equation is

    m(m+1)a²b'χ' + (m/b)[ m(m+3)a²b'² − (m−1)a² − 2(m−1)aa'bb' + 2b²(1−a'²) ]χ − (ℓ−1)(ℓ+2)bΨ = 0 .

For ℓ = 1 the Ψ-term drops out, and χ₁ = b'/b^{m+1} solves both this and χ''+pχ'+rχ = 0. Zeros of b' do no harm, because uniqueness is taken from the second-order equation. So degree-1 polar modes are pure gauge on every background (2.1), which means b not constant. At the poles ξ₀ is bounded and ξ₁ = O(1/t), so ξ is bounded and the paragraph "Poles" applies.

**(C) Section 2.6.** (2.6), the exponents s₊, s₋ and the radial exponents are correct. The radial exponents agree with the eigenvalues at P.

## 5. Attempts to break the theorem

1. *Bounded kernel on the cone.* I took the full gauge-fixed system (𝓛,𝔅), without the reduction of 2.3, and computed all exponents t^z for m = 1.5, 2, 3 and ℓ = 1, 2, 3. For ℓ ≥ 2 (polar) they are exactly those of 𝒬 together with s₊, s₋. For ℓ = 1, and in the axial part, they are only those of 𝒬, as 2.3 (b) and (d) predict. None has real part 0. The smallest |Re z| is 2.02 (polar) and 3.16 (axial).
2. *Constants along long necks.* I followed all mirror-symmetric solutions with b(0) ≥ 10⁻⁴. The constants converge as b(0) → 0:

| m | lowest eigenvalue of 𝒬, polar ℓ=1 | same, axial ℓ=2 | sup-norm of 𝒬⁻¹, polar ℓ=1 | least value of (‖𝓛‖²+‖𝔅‖²)/‖(k,w)‖², polar ℓ=1 / ℓ=2 |
|---|---|---|---|---|
| 1.5 | 0.0114 | 1.71 | 164 | 0.0020 / 0.80 |
| 2 | 0.0368 | 3.54 | 51.3 | 0.0090 / 2.10 |
| 3 | 0.1385 | 7.47 | 13.8 | 0.0470 / 4.60 |

3. *The rotation part does degenerate*, like (π/length)² in the eigenvalue. So no uniform linear estimate holds for this part, and the text is right to treat it separately with the twist.
4. *Non-symmetric elements of 𝓕.* A search for m = 1.2, 1.5, 2, 2.5, 3 found none.
5. *Edges of the range.* Nothing degenerates at m = 3 or up to m = 6. Towards m = 1 the constants decrease (lowest eigenvalue of 𝒬 in polar degree 1: 0.0042 at m = 1.25, 0.0014 at m = 1.1), which agrees with "ε depends on m".

Remark on check_uniform_num.py: it tests only the scalar equation (2.3), whose gap is large. The smallest constant in the proof is that of (2.10) in polar degree 1, which that script does not see. I suggest adding it to the numerical paragraph.

## 6. What I checked by independent computation

| Item | How | Script |
|---|---|---|
| (2.2)-(2.4), axial equation, trace equation, gauge invariance | symbolic, Y abstract with ℓ(ℓ+1) a symbol, so all ℓ at once; residuals 0 | lin_general.py, linA.py |
| (2.6)-(2.9), characteristic polynomial, W', ξ², bracket in (i) | symbolic; residuals 0 | step1.py |
| Identity in Lemma 1 | symbolic; residual 0 | misc.py |
| (2.12) and the commutation rule with E | explicit non-commuting rotation path and a tensor without symmetry; 30 digits; residuals 10⁻³¹ and 10⁻²³ | twist.py |
| Exponents on the cone, full system | symbolic matrices, minors | modes_ops.py, indicial.py |
| Injective symbol of (𝓛,∇𝔅) | smallest singular value ≥ 0.39 for 1 < m ≤ 3 (sampled) | misc.py |
| Constants of Claim C | finite elements (floating point); mesh and cut-off varied for m = 2 | uniform_test.py, supnorm.py, edges.py |
| Bound for 𝒮 near the poles | numerical, uniform in b(0) | pole_S.py |
| Eigenvalues 1.717, 3.637, 8.094 quoted in the text | own discretisation; agree | scalar.py |

I also ran the authors' scripts: check_uniform.py, check_cone.py, check_uniform_num.py, and check_R1.py for ℓ = 1, 2. All pass and reproduce the quoted numbers.

The boundary terms, the self-map, the regularity count and Claim A were checked by hand.

## 7. What I did not check

- [HPW] Prop. 2.1 and Theorem 1.5, and Sections 2.4-2.5 beyond reading them (used as already refereed).
- Standard theorems used as quoted: Hartman-Grobman, Levinson, Schauder estimates in bounded geometry, Schauder's fixed point theorem, Myers-Steenrod.
- The fixed-point map of Step 3 was not run numerically. Only its exact identities and the linear bounds were tested.
- The numerical tests cover ℓ ≤ 3, mirror-symmetric solutions and sampled m. They support the uniformity but do not prove it; the proof is the compactness argument.
- The search for non-symmetric elements matches the two halves only at the first zero of a' and stops at b(0) = 3·10⁻⁴. The proof does not depend on it.
- check_R1.py for ℓ = 3, 4 was not rerun (my derivation covers all ℓ).
- Novelty with respect to the literature.
