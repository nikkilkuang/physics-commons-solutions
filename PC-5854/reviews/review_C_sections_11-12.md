# Review C: Section 11 (Theorem B(b)) and Section 12 (Theorem B(c))

Time stamp (`date -u`): Wed Dec 30 10:24:18 UTC 2026 (begun), Wed Dec 30 10:31:29 UTC 2026 (last edit)

Text under review: `/workspace/solution/solution.md`, 774 lines, modified 09:46:55 UTC, md5 `93a863a727d0890bc2710a994f645de4`.
Sections 1–9 and the inputs from PC-980 are taken as given. I read them, and I checked them only where Sections 11 and 12 use them.
My scripts and logs are in `/workspace/scratch/revC/`. Line numbers without a file name refer to `solution.md`.

**Result.** Theorem B(b): proved. Theorem B(c): the decay bound, the conservation law and the limit are proved. The existence of data
with 𝒬 ≠ 0 is true, but the reason given in line 756 is not valid. One sentence, or the explicit form given in Section 2, repairs it.

---

## 1. Verdict for each item

### Section 11

| item | lines | verdict |
|---|---|---|
| 11.1 trial-function bound for μ² | 660–661 | correct |
| 11.1 sign of ⟨cosθ⟩ for spin −1 | 661 | correct: ⟨cosθ⟩ = +1/(m+1) for the operator A₀ of the text |
| 11.1 the case m = 1, where the bound is exactly 0 | 661 | correct: the inequality is strict since ⟨sin²θ⟩ = 3/5 < 1; the trial value is −1/10 |
| 11.1 reduction to m > 0 | 658 | correct; one sentence is missing for the fields (remark C2) |
| 11.2 normalisation of H_L against 𝒫_H, formula (11.1) | 666–669 | correct |
| 11.2 quotation of Lemmas B2, B4(c) and of \|B_LB_R/(A_LA_R)\|e^{2πν} < 1; spin sign | 666, 675 | correct |
| 11.2 limit of the Wronskian, W₀ periodic, \|W₀\| ≥ c > 0 | 675 | correct |
| 11.2 projection of S_* to the other levels | 675–676 | correct |
| 11.2 supports (finite speed, cut-off χ), formulas (11.2), (11.3) | 663–664, 671–678 | correct |
| 11.3 Fourier identity and conventions | 682–684 | correct |
| 11.3 limit x → 0 on both sides | 686 | correct |
| 11.3 choice of ĥ and δ₁, final contradiction | 688–691 | correct |
| 11.3 relation between a(τ) and the norm of rᾱ | 691–692 | correct |
| 11.4 self-dual form, dictionary υ = ϰ²φ̂₁, α^{[−1]} = 2ϰ²φ̂₂, residuals J₁, J₃ | 694–703 | correct |
| 11.4 identity (11.4) | 705 | correct |
| 11.4 integration by parts, (11.5), the one-form A_V | 707–711 | correct |
| 11.4 dA_V∧𝓕′ = 0 | 713 | correct |
| 11.4 Stokes | 713–715 | correct; the sign is −, with Σ₀ oriented by dr∧dθ∧dφ |
| 11.4 choice 𝓕\|_{Σ₀} = dη | 717–718 | correct |
| 11.4 anti-self-dual with vanishing pull-back to a spacelike slice ⇒ zero | 718 | correct |
| 11.4 formula for dA_V(𝔫,𝔪) | 720–722 | correct |
| 11.4 determinant −{(λ_*−¼)²+4ω_*(m−ω_*)}, sign at ω_* = m/2 | 722–723 | correct: at ω_* = m/2 it is −{(λ_*−¼)²+m²} < 0 |

### Section 12

| item | lines | verdict |
|---|---|---|
| quotation of (R16)–(R17), and (I3) on the longer interval for m = 0 | 134–148 | correct |
| Prop. 12.1, every integral and commutator term | 735–740 | correct |
| source class (β_H,β_I) = (0,½), closure of the induction of Prop. 6.4 with the exponent −1/6 | 740–741 | correct |
| (12.1) and the rate 5/6 | 743–747 | correct |
| horizon equation | 749–751 | correct |
| conserved charge, T𝒬 = 0 | 753 | correct |
| limit −(√2/4)𝒬 of the e₃-derivative, all factors | 753–754 | correct (one wrong equation number, remark C1) |
| data with 𝒬 ≠ 0: existence of 𝓕 near the sphere | 756 | **correct after a small repair; as written there is a gap**: Prop. 3.11 of [BT] does not give it (Section 2) |
| data with 𝒬 ≠ 0: relations at the sphere, Tυ = TA₊ = Tφ = 0, value 32π/3 | 756–760 | correct |
| data with 𝒬 ≠ 0: exactness, axisymmetric η, cut-off, regularity | 760–761 | correct |

---

## 2. Problems

### P1. The existence of the local field is not a consequence of Prop. 3.11 of [BT] (line 756)

*Seriousness: small. Only the last claim of Theorem B(c) depends on it (existence of data with 𝒬 ≠ 0). Repairable in one sentence.*

**What the text uses.** Seeds are α = 0, Ψ₋ = x sinθ near H⁺ and υ = 0 on the sphere x = 0. "By Prop. 3.11 of [BT] they determine a smooth
axisymmetric closed self-dual 𝓕."

**Why this is not justified.** The proof of Prop. 3.11 (`numbered.txt`, lines 1037–1039) says that a linear combination of (3.40)–(3.43)
free of T-derivatives is a first-order *ODE* for υ along Σ₀, transversal to the spheres. This is false for a ≠ 0. The combination
is unique up to a factor, and on t̃* = v − r + const (a = M = 1) it is

  (r²+1) ∂_xυ + i sinθ ∂_θυ + Zυ = (terms in Δα^{[+1]}, Δ^{−1}α^{[−1]} and their derivatives along Σ₀).   (*)

On any slice t+h(r) = const, with azimuthal coordinate φ+p(r), the operator is (r²+1)∂_r + i sinθ∂_θ + ((r²+1)p′−h′)Z (`r14`), so no choice of Σ₀ of this kind avoids the problem.
The vector field is complex. The reason is geometric: it is real only if the normal of the slice lies in span(e₃,e₄), but
(e₁+ie₂)t̃* = i sinθ/ϰ̄ ≠ 0. I obtained (*) in three ways: by elimination from (3.40)–(3.43) (`r5b`), from closedness of the
pull-back of 𝓕 to the slice (`r6`), and from the combination printed in [BT] (`r13`). As printed, that combination does not remove the T-derivatives on
the slices t = const. With the coefficients √2i sinθ Δϰ̄/(r²+1)², √2i sinθ Δϰ/(r²+1)², Δ/(r²+1), −2Σ/(r²+1) it does, and it then contains the same operator (r²+1)∂_r+i sinθ∂_θ.

For axisymmetric fields put ξ = arctan r − π/4 and ζ = ln tan(θ/2). Then (*) is (∂_ξ+i∂_ζ)υ = source, an inhomogeneous Cauchy–Riemann equation.
Prescribing υ on the horizon sphere is an ill-posed Cauchy problem, and it has no solution for general smooth seeds. *Counterexample:* let α = ᾱ = 0 on Σ₀ for
0 ≤ x < x₀, and let υ = g(θ) on x = 0, with g smooth, not identically 0, and 0 on an interval. A smooth solution υ would be holomorphic in
ξ+iζ for small ξ > 0 and would vanish on a boundary interval. Hence υ ≡ 0 and g ≡ 0, a contradiction.

[BT] restrict the proposition to "suitable" seeds (their footnote 11). So this is a hypothesis that has to be verified for the seeds of line 756, and the manuscript does not do so.

**The claim itself is true.** Two repairs; either is enough.

1. *Cauchy–Kovalevskaya.* The seeds of line 756 are real-analytic near {x = 0}×S², (*) is linear with analytic coefficients (sinθ∂_θ is an analytic vector field on S²),
   and the coefficient of ∂_xυ is at least 2. So there is an analytic solution υ for |x| < x₀. Since (*) is exactly the closedness
   of the pull-back of 𝓕 to Σ₀, this gives the local field. The rest of lines 756–761 then applies without change.
2. *Explicit data, without Prop. 3.11 and without the exactness argument.* With a cut-off χ̃(x) equal to 1 near x = 0, let 𝓕|_{Σ₀} = d(χ̃η),

     η = (x²/√2) { ½ sinθ(1+i cosθ) dθ + i sin²θ/(1−i cosθ) dφ̃* }.

   η is smooth on the sphere, axisymmetric and compactly supported in x. Near x = 0 one finds υ = O(x²), A₊ = O(x²), φ = x sinθ+O(x²). The computation of
   lines 756–760 uses only this, so Tυ = TA₊ = Tφ = 0 on the sphere and 𝒬 = 32π/3 (numerically 33.51032164, `r6`).

**The same misquotation outside my sections.** Lines 51–54 ("υ^{[0]} has been obtained on Σ₀ from the transport equation in the proof of
Proposition 3.11") and line 772 ("Prop. 3.11 of [BT] (existence for seed data)"). It is still true that υ, and hence TΨ on Σ₀, is *determined* by the seeds, because a solution of the homogeneous
equation (*) that vanishes at x = 0 is 0. It does not depend on the seeds through an ODE, nor continuously in Sobolev norms.
Theorem A is stated for given solutions with a finite norm (1.2), and (1.2) contains T-derivatives, so Theorem A is not affected. The two passages should be reworded.

### Remarks (cosmetic; no gap)

- **C1** (line 753): ∇̸₃ is given by (9.5), not by (9.6). (9.6) concerns 𝔗 and 𝔗̲.
- **C2** (line 658): the symmetry is stated only for 𝔏_ω, but I₀ and Section 11.4 concern Maxwell fields. For m < 0 it is enough to say: apply the result to the complex conjugate field F̄,
  which has azimuthal number −m > 0 and the same norm ‖rᾱ‖.
- **C3** (lines 663, 673, 723): I₀ is defined with a cut-off χ that depends on the support of the data through ϵ₁. The formula 2πI₀ = −∫_{Σ₀}A_V∧𝓕 shows that it does not depend on
  χ. This should be said, since Theorem B(b) speaks of one functional on the whole data space.
- **C4** (line 154): (3.27) as printed in [BT] has Σ^{−2} in the lower-order terms. It must be Σ^{−1}, otherwise it does not follow from (3.40)–(3.43). The manuscript uses the correct version, but
  says so only in a comment in `code/alg_common.py`.

---

## 3. What I verified independently, and how

By hand: the steps marked "correct" in Section 1, except (11.4) and the determinant of Section 11.4, which I checked only by computer. In addition the following
computations (own scripts, written without the author's code).

**Section 11**
- `r3_angular.py`: ⟨cosθ⟩ = 1/(m+1) for m = 1,…,8 with the operator A₀ of the text; μ² = −0.147392, −1.785138, −4.831343 for m = 1, 2, 3 (as quoted in line 661), negative also for m = 4,…,8.
- PC-980 `proof.md`: Lemma B2 (line 584), Lemma B4(c) (line 618 ff.), the ratio (lines 979 and 1901). I recomputed the ratio from the Γ-functions: ratio·e^{2πν} = 0.0914686, 2.295·10⁻⁴, 1.0114·10⁻⁶
  for m = 1, 2, 3, equal to cosh π(m−ν)/cosh π(m+ν). The spin convention is the same (exponent −½−es with e = −1 at H gives s−½).
- `r4_wronskian.py`: direct integration of the radial equation for d = 10⁻¹,…,10⁻⁶. At d = 10⁻⁶, |Wr/W₀−1| ≤ 1.6·10⁻⁵, and ψ_{ℓ₀}(ω,0)d^{3/2}/(I₀𝔮(log d)) differs from 1 by at most 2.4·10⁻⁵, for m = 1, 2, 3; min|W₀| = 2.0.
- `r1_forms.py` (random functions, 50 digits): the three basis forms have the same Hodge eigenvalue; d𝓕 = 0 is equivalent to all four equations (3.40)–(3.43); (11.4) holds with residual 8·10⁻⁴⁹; the ratio
  of A_V∧d𝓕 to the integrand of (11.5) is 1.
- `r2_onshell.py`: dA_V∧(self-dual form) ≤ 4·10⁻⁴⁶ on shell, while the products with anti-self-dual forms are of size 1; the formula for dA_V(𝔫,𝔪); the determinant, symbolically.
- `r12_stokes.py`: the whole chain (11.2) → (11.5) → Stokes with actual Maxwell data dη, m = 1. 2πI₀ from (11.2) = 1.0630225176−3.0690254525i, ∫A_V∧dη = −1.0630225176+3.0690254524i, ratio −1 up to 6·10⁻¹³.
  This also shows directly that I₀ ≠ 0 for a Maxwell field.
- `evolve.py` (mine, not the file of the same name in `solution/code`), `r8`, `r10b_m.py`: own time evolution of the Teukolsky equation on hyperboloidal slices, s = −1, data vanishing to eighth order at H⁺ and at infinity.
  |a(τ)|/τ^{1/2} = 0.351, 0.344, 0.336, 0.335, 0.336 (m = 1) and 0.241, 0.245, 0.247, 0.248, 0.248 (m = 2) at τ = 100, 300, 1000, 3000, 4000.
  The identity of line 684 at x = 0, time side against the frequency side computed from (11.1): relative deviation (complex values) 2.1%, 0.13%, 0.15%, 1.1% for m = 1, ϵ = 0.3, 0.1, 0.05, 0.02,
  and 0.31%, 0.13%, 0.98% for m = 2, ϵ = 0.1, 0.05, 0.02. The two larger values are understood (`r15_deviation.py`, `r15b_deviation.py`): at ϵ = 0.3 the deviation falls to 0.03% when the next angular level
  is added to the frequency side; at ϵ = 0.02 it comes from stopping at τ = 4000 (for ϵ = 0.05 and the same ϵτ_max it is also 1.0%).

**Section 12**
- `r11_prop121.py` (m = 0, s = −1, ℓ = 1, 2, 3, |ω| = 10⁻³,…,10⁻⁷): the ratio of the two sides of (I3) on the longer interval is bounded uniformly in ω (2.3·10⁻², 2.4·10⁻³, 5.5·10⁻⁴).
  For the extremal source of the class (0,½), the maximum of |ψ_ℓ|q^{1/6} is 0.981, 0.175, 0.082, and it does not grow as ω → 0.
- `r7a_horizon_eq.py`: the gauge form (3.1) for s = −1 agrees with (3.27) for m = 0, 1, −2 (relative error below 10⁻⁶⁰); the equation of line 751 holds with residual 6·10⁻⁶¹.
- `r9b_m0.py` (time evolution, m = 0, up to τ = 4096, two resolutions): 𝒬 = −128.4606−11.9042i is constant up to a relative error of 7·10⁻⁶, while ∫4∂_xφ sinθdσ goes from −174.12−13.06i to −128.52−11.91i.
  The local exponents of ‖φ‖ and ‖Tφ‖ on H⁺ are −0.995 and −1.991. So the bound τ^{−5/6} is consistent and probably not sharp; the manuscript does not claim that it is.
- `r5b_constraint_num.py`, `r6_data.py`, `r13_paper_combination.py`, `r14_general_slice.py`: equation (*), its form on general slices, and the explicit data of repair 2.

**The author's scripts**, run from a private copy: `check_D`, `check_F`, `check_G` all pass; `test_scaling` gives the exponents quoted in line 680 (between −1.401 and −1.558 for m = 1, −1.50 for m = 2).

---

## 4. Overall verdicts (given Sections 1–9 and the PC-980 inputs)

- **Is Theorem B(b) proved? Yes.** I found no gap in Section 11.
- **Is Theorem B(c) proved? Yes, after one small repair.** Decay with τ^{−5/6}, conservation of 𝒬 and the limit −(√2/4)𝒬 are proved as written.
  The existence of smooth data with 𝒬 ≠ 0 needs the repair of P1.

## 5. Not checked

- (I1), (I2), and the proofs in PC-980 beyond the quoted statements and the Γ-function identity; the mode stability theorem behind them.
- Sections 3–9 as such. I used Lemma 4.1, Props. 5.2, 6.4, 7.3, 8.2, Lemma 8.1 and (9.3), (9.5) as stated, and tested only (3.1) for s = −1. Section 10 was only read.
- The powers N^C and Λ^p, the numbers of derivatives K, and the summation over ℓ were followed by reading, not recomputed.
- The numerical tests cover m = 0, 1, 2 (time evolution) and m = 1, 2, 3 (Wronskian). For other m the verdicts rest on the proofs.
- Prop. 3.11 and (3.27) were read only in `numbered.txt`, not in the PDF.
- Scripts that appeared in `/workspace/solution/code` during the review and are not cited in the text (for example `check_H_growth.py`, `test_growth_constant.py`, `test_charge.py`, `test_forbidden.py`). I read these four but did not run or review them.

*Process.* No existing file was changed. Some of my computations took longer than the suggested minute (up to about two minutes), and for a short time five single-threaded processes ran at once.
