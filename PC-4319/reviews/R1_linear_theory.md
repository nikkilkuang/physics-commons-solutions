# Referee report R1: linear theory (Sections 2, 3, 4, 6)

- **Date:** Wed Dec 30 09:03:36 UTC 2026 (work started 08:10 UTC).
- **File reviewed:** `reviews/solution_v1_reviewed.md`, sha256 `0159517a…5bfd1`. The live file `solution/solution.md` had a different hash when I finished; nothing below refers to it.
- **Scope:** Sections 2, 3, 4, 6, and 5.1–5.3 for definitions. From Section 5 only (5.2), Lemma 5.1(c), (5.5), (5.6) enter Section 6. I rederived (5.2), (5.5), (5.6) and tested Lemma 5.1(c) numerically; I did not referee the rest of Section 5 or Sections 7–10.
- **Line numbers** refer to the reviewed file.

## Verdict

**Proposition 6.1 is proved as written**, given textbook interior elliptic theory and Lemma 5.1(c).

| Severity | Count |
|---|---|
| FATAL | 0 |
| MAJOR | 0 |
| MINOR | 8 |
| TYPO | 2 |

There was no step I could not follow. Every MINOR item is a missing sentence or an imprecise phrase, and a repair is given for each.

---

## 1. Issues

**1. MINOR. Section 6, Step 3, Case C (line 283): "to a regular static ũ ≠ 0" is asserted without a reason.**
It is the point where the contradiction is earned, so it should be said.
*Repair:* `t_j/M_{*,j}` is bounded in Case C, so `y_j=(x_j-q_1)/μ_j` stays in a compact subset of X_S (horizon included), and
`|ũ_j|_{g_S}(y_j) = M_*^{-ν}|u_j(x_j)| = (t_j/M_*)^{ν} · t_j^{-ν}|u_j(x_j)| ≥ c (t_j/M_*)^{ν} ≥ c' > 0`,
because ν<0 and `t_j/M_*` is bounded above. C² convergence on compact sets then gives ũ ≠ 0.

**2. MINOR. Section 3, Lemma 3.4, proof (line 110): the averaging argument is not worded correctly for interior charts, and `H²_G` is not defined.**
In an interior chart the τ-line is non-compact and has no preferred period (2π and 8πm at the two kinds of horizon), so "averaging over the τ-rotations" has no meaning there. Averaging over G also moves the support out of the chart, which is harmless but should be said.
*Repair:* define `H²_G` as static G-invariant tensors that are H² in every chart (4-dimensional charts at the horizons), with the L² product taken with dv. In interior charts test with static v (the 3-dimensional system for `(k_ττ,k_ij)`), or replace v by `∫v dτ`. In horizon charts average over the rotation circle and the reflection. The averaged tensor lies in `H²_G`, and the argument goes through.

**3. MINOR. Sections 3 and 12 (lines 92, 110, 394): say explicitly that the system is not strongly elliptic.**
The symbol of (3.2) at |ξ|=1 is symmetric with eigenvalues 1, ½ (eight times), −1. So Gårding/Lax–Milgram arguments are unavailable. The proof of Lemma 3.4 does not need them: it uses only interior estimates for invertible symbols (Agmon–Douglis–Nirenberg/Petrovsky), formal self-adjointness, and regularity of weak solutions. One sentence would prevent a wrong objection.

**4. MINOR. Section 2.4 and Section 6, Step 1 (lines 77, 269): the balls B(x) and the overlap of the two chart types.**
(a) Lemma 5.1(c) is stated for `min ρ_a ≥ 4μ`, but B(x) with centre at `ρ_a = 4μ` leaves that region. (b) For `m ≪ ρ_a` the ball must be taken in M°×ℝ, not in X_S, because the τ-circle of X_S has length about 8πM_* ≪ w(x). The text says this only implicitly.
*Repair:* fix `c_0 ≤ 1/16`; use x-charts for `min ρ_a ≥ 6μ` and X_S for `min ρ_a ≤ 8μ`; state that B(x) is taken in M°×ℝ except near a horizon.

**5. MINOR. Section 6, Step 2 (line 271): the left side `λ B M_* c_*` needs η=1 on `supp Θ ∩ {ρ_a ≤ 8μ}`,** that is `8μ ≤ r_1/2`. This holds for small m since `m/r_1 → 0`. Add the clause.

**6. MINOR. Section 4, Prop. 4.6, Steps 2–3 (lines 157, 183).**
(a) "Projection to type ℓ is an average over SO(3)" is right only for ℓ=0. In general it is `Π_ℓ k = (2ℓ+1)∫ χ_ℓ(g) g^*k dg` with the character χ_ℓ. The conclusion (equations, regularity and decay are preserved) is unchanged.
(b) The last line passes from "every type-ℓ part of k−T^{(v)} vanishes" to `k=T^{(v)}`; this uses completeness of the isotypic decomposition.

**7. MINOR. Section 4, Lemma 4.5, proof (line 147): two omitted details in the second use of the Claim.**
The Claim gives `η = η_∞ + O(|y|^{-3/4})`; one needs `η_∞=0`, which follows from `η=O(|y|^{β-1})→0`. Also `P_fl η = O(|y|^{β-4})` uses `|∇^jη| ≤ C|y|^{β-1-j}`, which comes from the rescaled estimates applied to `P_S η=0`.

**8. MINOR. Definitions and citations.**
(a) "Regular C^{2,α} metric" (line 83) is not defined. It should mean that `g−g̃` is regular and the extension to the S⁴ and X_S charts is positive definite.
(b) Lemma 4.1 (line 120) uses smoothness of L¹_loc *distributional* solutions of elliptic systems with smooth coefficients. That is standard (parametrix), but item 1 of Section 12 lists only Schauder/L² estimates and "elliptic regularity" with ADN and Morrey. Name it.

**9. TYPO. Formula (4.6) (lines 163–170): normalisation of `E_ττ`.**
"In the same basis" would mean `DEin(k)_ττ = 2f·(…)Y`. The printed expression satisfies `DEin(k)_ττ = f·E_ττ·Y`. Harmless, since only zeros of `E_ττ` are used.

**10. TYPO. Clashing letters.**
In the ℓ=0 bullet (line 181) `p` is the pole coefficient of a, while in (4.5) `p(r)` is a gauge function. Also G (group / coefficient), P (point set / coefficient), 𝒬 (finite set / quadratic remainder) versus Q(r).

---

## 2. Answers to the questions in the assignment

### 2.1 Section 2
- **Different τ-periods.** No problem. All tensors are τ-independent, every use of a horizon chart is local, and dv is volume per unit τ. No global 4-manifold is needed anywhere.
- **(2.1).** Correct. `div Z = N^{-1}div_h(NZ)` for static Z, `|Z|` is bounded and N=0 on ∂M. For `k(Z,·)` one uses that static k has no `k_{τi}`.
- **(2.2).** Correct. `N=κζ_1 √g_{22}` on ζ_2=0, `g_11=g_22`, `g_12=0` at H, hence `|dN|=κ`; `dN_0/d|x|=−½` at |x|=2, and `ds/d|y|=4` at |y|=½.

### 2.2 Section 3
- **Lemma 3.1.** Correct (trace: `−tr k+2k(ξ,ξ)=0`; on (ξ,ξ): `k(ξ,ξ)=0`).
- **Lemma 3.2.** Correct. Smoothness is proved first, so (2.1) applies to `(L_W g)(W,·)`.
- **Lemma 3.3.** Correct, including the exact form of Z and the absence of boundary terms at both kinds of horizon.
- **Lemma 3.4.** The argument is valid for this symbol and these tensors. Z is antisymmetric, so `P=L−½Z` is formally self-adjoint; Z has order 0 and smooth coefficients, so it is compact from `C^{2,α}` to `C^{0,α}`. See issues 2 and 3 for wording.

### 2.3 Section 4
- **Lemma 4.1, Props. 4.2, 4.3.** Correct. I rederived (4.1); its trace on divergence-free k is `Δtr k+3tr k`, 3 is not an eigenvalue of −Δ on S⁴, and the rest is `−Δk+2k=0`.
- **Lemma 4.4.** Correct. In the notation (4.3), `T^{(v)}` has `A=1/r², B=2/r², I=2/r, J=−2/r²`.
- **Lemma 4.5.** Correct: fundamental solution, three-region convolution estimate, both applications of the Claim (δ=1−β, then 3/4), boundary term `ϱ^{-1/2}`, and the maximum principle for |η|².
- **Is (4.3) complete?** Yes. Multiplicities for static tensors: ℓ≥2: 5 even + 2 odd; ℓ=1: 4 even + 1 odd; ℓ=0: 3.
- **Regularity and growth of the gauge 1-forms, case by case:**

| Case | ξ | Smooth on [2,∞)? | \|ξ\| = O(r^{1+δ})? |
|---|---|---|---|
| ℓ≥2 odd | r²Q ⋆dY | yes, Q is | yes |
| ℓ=1 odd | r²p ⋆dY, p=−∫_r^∞ Pρ^{-2} | yes | yes; converges because δ<0 |
| ℓ≥2 even | b=½r²G, a=I−b′+2b/r | yes | yes |
| ℓ=1 even | a=2A/f′, b=rfa−½r²J (plus I Y dr) | yes, from these formulas | yes, from b=b_0(C−½∫J), using δ>−1 |
| ℓ=0 | a=rJ/(2f) | yes, once c_1=c_2=0 | yes |

  In the ℓ=1 even case `a=r²A` alone would only give O(r^{2+δ}); the text correctly gets the better bound from the ODE for b.
- **Condition (4.4)** is used exactly where needed: B̄(2)=0 for ℓ≥2, and c_1=c_2 for ℓ=0. It excludes the mass perturbation at fixed τ-period.
- **Are decaying kernel elements missed?** No. See the count in Section 3.

### 2.4 Section 6
- **Regimes.** A (t_j≥c′), B1–B3 (t_j→0, t_j/m_j→∞, compared with D_j) and C (t_j/m_j bounded) are exhaustive after passing to subsequences. The gluing scale r_1 lies in B3, where Lemma 5.1(c) still gives a flat limit.
- **Limit equations.** The scalings are right: `L u = t^ν(D_{t^{-2}g̃}ũ+3t²ũ)` in B, and `L_S ũ_j = M_*^{-ν}(L_j u_j−3u_j)` in C.
- **Orthogonality and (A2).** `g^*T^{(v)}=T^{(g^{-1}v)}` and injectivity give v∈ℝp_1; transitivity makes the n summands equal; the limit is `t c_*=0`.
- **Step 2.** The powers `m r_1^{ν−1}`, `m r_1^{1+ν}`, `m^ν` are right, and so is the conclusion.
- **Step 4.** Index 0−1+1=0 is right (`u↦∫⟨u,Θ⟩` is nonzero, for example at u=Θ).
- **Uniformity in s.** Yes: s_j varies in the contradiction sequence, I is compact, and s enters only through R=sD.

---

## 3. Independent checks

All scripts are mine, in `reviews/scratch_R1`; outputs are in `out_*.txt`. I read the author's kernel scripts only after finishing the algebra checks and the kernel counts; they are consistent with my results.

| Check | Script | Result |
|---|---|---|
| (4.5), (4.6), symbolic ℓ and M | `modes_check.py` | exact |
| Reductions for ℓ≥2, 1, 0 | `deduce_check.py` | exact (`f·E_ττ` is the printed ODE) |
| Reduced operators on non-axisymmetric Y, (ℓ,m)=(1,1),(2,1),(2,2),(3,2),(4,3) | `nonaxi_check.py` | exact at a rational point, all 10 components |
| **Kernel of L_S, ℓ=0..5, both parities** | `radial_op.py`, `kernel_count.py` | one element per ℓ=1 even harmonic, none otherwise |
| Kernel in Lemma 4.5, ℓ=0..4 | `oneform_count.py` | one per ℓ=1 even harmonic for growth below r; control at growth r finds the rotations |
| Fundamental solution; decay of P_S−P_fl | `lemma45_check.py` | unit flux; exponents −1, −2, −4 (claimed −1, −2, −3) |
| (3.2) and Lemma 3.3 on a random non-Einstein metric on T³×ℝ | `adjoint_test.py` | defect 8e-14; without Z it is 0.17 |
| Lemma 3.3 across both horizons, glued metric | `adjoint_horizon.py` | defect tends to 0 at second order; a tensor violating (4.4) leaves a defect of 5e-2 |
| Lemma 5.1(c), triangle, 7-gon, tetrahedron, cube, s=½,1,2 | `lemma51c.py` | constants for j≤3 stabilise as m→0 |
| Symbol eigenvalues; control without 3k | `controls.py` | see issue 3; the estimate fails without 3k |

**Kernel count.** All smooth solutions at r=2 and all decaying solutions at infinity (log terms included) were computed as exact series and matched near r=3. In every sector each space has exactly half the dimension of the solution space. The smallest singular value is 7e-19 for ℓ=1 even and at least 0.025 in every other sector.

**Direct test of the uniform estimate** (`uniform_test_fd.py`, `saturation.py`). For one centred hole the full operator (3.2) on the glued metric (5.4) splits into radial modes. I computed the weighted sup-norm of the inverse for ℓ≤4 and m from 1e-2 to 1e-8:
- For ν=−0.1, −0.5, −0.9 it stays bounded in every sector except ℓ=1 even.
- ℓ=1 even grows like m^{-2} (down to m=1e-6, where double precision runs out). With (Θ,λ) it is bounded (4.80 at ν=−0.1), and `m^{1−ν}|λ|/‖f‖ ≤ 0.73`.
- At ν=−0.1 the ℓ=0 and ℓ=2 even norms rise slowly, and extrapolate to about 32 and 45 (runs down to m=1e-16).
- For ν=0.4 and ν=−1.4 the ℓ=0 and ℓ=2 even norms grow like m^{−0.4} over the whole range tested. This is consistent with (−1,0) being the right window.

**Limits of this evidence.**
- The direct test covers one centred hole, sup norms and ℓ≤4. For several holes the estimate rests on the written proof, which I checked by hand.
- My first version (`uniform_test.py`, global collocation) shows growth like m^{−|ν|} at ν=−0.5 and −0.9. This is a discretisation artefact: `pollution_diag.py` traces it to data alternating at grid scale near the hole, and for resolved data both codes agree to about 1e-4 with bounded ratios. The files `out_uniform_nu*.txt` are therefore superseded by `out_uniform_fd_nu*.txt`.

---

## 4. Steps verified as correct

- 2.1, 2.2, 2.3, (2.1), (2.2).
- Lemmas 3.1, 3.2, 3.3 and the remark after it, and 3.4 (with issue 2).
- Lemma 4.1, Propositions 4.2 and 4.3 with (4.1), Lemma 4.4, Lemma 4.5 (with issue 7).
- Proposition 4.6: Step 1; (4.3)–(4.6); all five cases of Step 2; Step 3.
- (5.2), (5.5), (5.6) as used in Section 6.
- Proposition 6.1: Steps 1, 2, 3 (Cases A, B1, B2, B3, C) and 4.

**Conclusion.** Proposition 6.1 is proved as written. I recommend making repairs 1, 2 and 4 before release, because they are the places where a careful reader would stop.
