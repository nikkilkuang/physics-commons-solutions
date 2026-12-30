# PC-5854 · Maxwell fields on exactly extremal Kerr: the |a| = M case of Conjecture 5.6 of Benomio–Teixeira da Costa, for each fixed azimuthal mode, using lemmas of #8644

# Part I. Statement, status of each step, scope, related work and checks

This document belongs to a Physics Commons submission on PC-5854. It uses lemmas of our accepted submission #8644 (on PC-980), listed in §I.2. The materials of #8644 are https://github.com/nikkilkuang/physics-commons-solutions/tree/3eda6b307c861807c5951249bed67955c319abc6/PC-980.
- **Part I** was written for this submission.
- **Part II** is the write-up `solution.md` of the run, verbatim except for nine editorial edits, which are listed at its head. It keeps the run's numbering: Sections 1–14 and the run's theorem, lemma and equation numbers.
- `target.md` (top folder) is the run's transcription of the conjecture and its setting, with the equation numbers of [BT], and its map of which estimates of #8644 carry over to the horizon.

In Part I, "§", "Theorem", "Lemma" and equation numbers refer to Part II. [BT] is G. Benomio and R. Teixeira da Costa, *The Maxwell equations on full sub-extremal and extremal Kerr spacetimes*, arXiv:2512.08917 (v1). "PC-980" in Part II means #8644.

**Claim type: full solution** of PC-5854 as posed: the |a| = M case of Conjecture 5.6 of [BT] for each fixed azimuthal number m, in the direction "prove", together with the behaviour of α and ᾱ on the future horizon H⁺ that the problem asks for. The proof uses, as given, the lemmas of #8644 listed in §I.2. #8644 was accepted with the status "AI-checked", and the maintainers announced an expert evaluation of it.

## I.1 The result

**Setting** (Part II §1.1–1.2, `target.md` §1–2). Units M = 1 and a = 1 (the reflection φ → −φ gives a = −1); x = r − 1. The frame is the stationary algebraically special frame (2.10)–(2.13) of [BT], which the problem statement fixes; α and ᾱ are the extreme components, and Ψ₊ = rΔα^{[+1]}, Ψ₋ = rΔ^{−1}α^{[−1]} are the rescaled spin-weighted scalars (1.1). The leaves Σ_τ are those of (2.5), (2.8), (2.9) of [BT], with the constant c_f chosen so that Σ_τ is spacelike (see §I.3). E^J and E_{H⁺} are the degenerate energies of [BT] §4.1, with the reading convention for 𝔗̲ inside E^J[rᾱ] fixed in `target.md` §2. The data norm 𝔻^J of (1.2) is an L² norm on Σ₀ in the compactified radius X = x/(1+x) ∈ [0,1]: it contains up to J derivatives T, x∂_x and angular derivatives, and in addition up to two derivatives ∂_X, where ∂_X ≍ ∂_r near H⁺ and ∂_X ≍ r²∂_r at infinity. It is finite for smooth data that are compactly supported in r (support reaching H⁺ is allowed). The conjecture leaves the data energies open; at null infinity (1.2) is not comparable with the r^p-weighted data energies of Theorem 5.1 of [BT] (end of §1.2).

**The statement** is Theorems A and B of Part II, §1.3, with edits (5) and (6) of Part II applied, repeated here:

L_τ := log(2+τ).

**Theorem A.** Let |a| = M, m ∈ ℤ, J ≥ 0. There are K₁, p ∈ ℕ depending on J (not computed) and C depending on (m,J) such that every smooth
solution of the modified Maxwell system (3.32)–(3.37) that arises from seed data on Σ₀ supported on the azimuthal number m, and has
𝔻^{J+K₁}[U]\(0) < ∞, satisfies for all τ ≥ 0

    E^{J+1}[U](τ) ≤ C (1+τ)^{−2} L_τ^p 𝔻^{J+K₁}[U](0),   U = r²α and U = rᾱ;   (1.3)

    E_{H⁺}[r²α](τ,∞) ≤ C (1+τ)^{−2} L_τ^p 𝔻^{K₁}[r²α](0);   (1.4)

    ∫_{S²_{τ,r₊}}(|∇̸𝔗(r²α)|² + |𝔗(r²α)|²)dΩ ≤ C (1+τ)^{−1}L_τ^p 𝔻^{K₁}[r²α](0),   (1.5)

    ∫_{S²_{τ,r₊}}(|∇̸𝔗̲(rᾱ)|² + |𝔗̲(rᾱ)|²)dΩ ≤ C (1+τ)^{−1}L_τ^p 𝔻^{K₁}[rᾱ](0).   (1.6)

Moreover, for every δ > 0, pointwise on Σ_τ ∩ {r ≥ 1+δ}, uniformly up to null infinity,

    |rᾱ| ≤ C_δ(1+τ)^{−1}L_τ^p (𝔻^{K₁}[rᾱ](0))^{1/2},  |r²α| ≤ C_δ(1+τ)^{−1}min(r,1+τ)^{1/2}L_τ^p (𝔻^{K₁}[r²α](0))^{1/2}.   (1.6′)

Since (1+τ)^{−2}L_τ^p ≤ C_η(1+τ)^{−1+η} (and ≤ C), (1+τ)^{−2}L^p_τ ≤ C_η(1+τ)^{−2+η} and (1+τ)^{−1}L^p_τ ≤ C_η(1+τ)^{−1+η}
for every η ∈ (0,1), Theorem A contains all estimates of Conjecture 5.6 at |a| = M for each fixed m: take J_{min} = 1, J₁ = J+1 with any J ≥ 0, J₂ = J₃ = J+K₁ and
𝔻_{bdd} = 𝔻_{dec} = 𝔻 from (1.2). The energy decay rate in (1.3) is better than
the conjectured one. (For m = 0 the stationary charged solutions need no separate treatment, because their extreme components α, ᾱ vanish.) In the numbering of `target.md`:

| estimate of Conjecture 5.6, \|a\| = M | follows from | proved in |
|---|---|---|
| (T1) boundedness of E^{J₁}[r²α], E^{J₁}[rᾱ] | (1.3) | 9.3 |
| (T2) decay (1+τ)^{−1+η} of the same energies | (1.3) | 9.3 |
| (T3) horizon flux of r²α, (1+τ)^{−2+η} | (1.4) | 9.5 (m = 0), 10 (m ≠ 0) |
| (T4) 𝔗(r²α) on the horizon spheres, (1+τ)^{−1+η} | (1.5) | 9.4 |
| (T5) 𝔗̲(rᾱ) on the horizon spheres, (1+τ)^{−1+η} | (1.6) | 9.4 |
| pointwise decay away from H⁺ | (1.6′) | 9.4 |
| (T6) behaviour of α and ᾱ on H⁺ | Theorem B | 9.4, 10 (α), 11 (ᾱ, m ≠ 0), 12 (ᾱ, m = 0) |

**Theorem B (behaviour on H⁺).** Under the assumptions of Theorem A, with norms in L²(S²_{τ,r₊}) (the upper bounds in (a)–(c) hold in every
H^k(S²_{τ,r₊}) with K₁, p, C depending on k, hence also pointwise):

- (a) α decays: ‖r²α‖ ≤ C(1+τ)^{−3/2}L_τ^p (𝔻^{K₁}[r²α]\(0))^{1/2}, for every m.
- (b) m ≠ 0: ‖rᾱ‖ ≤ C(1+τ)^{1/2}L_τ^p (𝔻^{K₁}[rᾱ]\(0))^{1/2}, and the rate 1/2 is attained. Precisely, let m > 0 (for m < 0 take complex
  conjugates), let S_∗ be the lowest eigenfunction of A(m/2) for s = −1 (Section 2), λ_∗ its eigenvalue and ν := (m²−λ_∗)^{1/2}, which is
  real and positive. There is an explicit continuous function P on ℝ (see (11.6)), P(t+π/ν) = −P(t), |P| ≥ c > 0, and there is a linear functional I₀ of the
  data, |I₀| ≤ C(𝔻^{K₁}[rᾱ]\(0))^{1/2}, such that for every solution as in Theorem A and all τ ≥ 2

      ⟨S_∗, Ψ₋(τ,r₊,·)⟩_{L²(S²)} = e^{−imτ/2} τ^{1/2−im} (I₀ P(log τ) + ℛ(τ)),  |ℛ(τ)| ≤ C τ^{−1/6}L_τ^p (𝔻^{K₁}[rᾱ](0))^{1/2}.   (1.7)

  Formula (1.7) describes only the component of Ψ₋ on H⁺ along S_∗. It gives ‖rᾱ‖ ≥ c|I₀|τ^{1/2} for all τ ≥ τ₀ if I₀ ≠ 0, where τ₀ depends on the data (through the ratio of (𝔻^{K₁}[rᾱ]\(0))^{1/2} to |I₀|). The functional I₀ does not vanish identically, not even on the smooth data that are compactly supported in r > r₊. Hence I₀ ≠ 0 for all data outside a hyperplane that is closed in the topology of 𝔻^{K₁}[rᾱ]\(0) (by the bound for |I₀|).
- (c) m = 0: ‖rᾱ‖ ≤ C(1+τ)^{−1}L_τ^p (𝔻^{K₁}[rᾱ]\(0))^{1/2}, so ᾱ decays. The number 𝒬 = ∫\_{S²}(4∂\_xφ+(6+2i cosθ)φ−(4−sin²θ)Tφ) sinθ dσ
  on S²_{τ,r₊}, φ = Ψ₋/r, does not depend on τ, and
  ∫\_{S²_{τ,r₊}} (ϰ²/Σ) (∇̸₃(rᾱ))(e₁−ie₂) sinθ dσ → −(√2/4)𝒬. So ∇̸₃(rᾱ) does not decay on H⁺ if 𝒬 ≠ 0, and there are
  smooth data, compactly supported in r (with support reaching H⁺), with 𝒬 ≠ 0.

**Status.** Theorems A and B are proved in Part II, using the inputs from #8644 listed in §I.2 as given. No step of the proof is numerical; the numerical tests in `verify/` support the inputs and the rates but are not part of the proof (§13).

**Why the energy decay (1+τ)^{−2}, faster than the conjectured (1+τ)^{−1+η}, does not conflict with the growth of ᾱ on H⁺.** *(An explanation written for this submission. It restates the computation in §9.3 and adds nothing to the proof.)* Near H⁺ (z = x), Lemma 9.1 bounds the integrand of E^{J+1}[rᾱ] by z²|AΨ₋|² + |KA′Ψ₋|² with A, A′ in the operator classes of §9.1: every term without a K-derivative carries the degenerate weight Δ = x². By Proposition 8.2 (applied as in §9.1), these quantities obey ‖AΨ₋‖ ≤ Cd₀L^pτ^{−1}z^{−3/2} for z ≥ 1/τ and ‖AΨ₋‖ ≤ Cd₀(L+log(1/z))^p z^{−1/2} for z ≤ 1/τ (8.3), and ‖KA′Ψ₋‖ ≤ Cd₀L^pτ^{−1}(z+1/τ)^{−1/2} (8.2). The last bound of (8.3), ‖AΨ₋‖ ≤ Cd₀L^pτ^{1/2} for all z, is the growth at z = 0 that Theorem B(b) shows to be attained; by the first bound it is confined to the layer z ≲ 1/τ. The weight z² turns this layer into ∫₀^{1/τ} z²·z^{−1}(L+log(1/z))^{2p} dz ≲ τ^{−2}L^{2p}, and the other terms give τ^{−2} up to logarithms as well (the display in §9.3). So E^J[rᾱ] does not control rᾱ on H⁺ itself, and the growth there does not limit the decay of the energy. The rate (1+τ)^{−2}L^p implies the conjectured (1+τ)^{−1+η}. Theorem A is for fixed m at |a| = M; nothing is claimed uniformly in m or in a. In the numerical test over a space of data (`test_all_data.py`) for s = −1, m = 2, that is for rᾱ, the largest ratio for the majorant of E¹ decays with local exponent −1.72 at τ = 512, while the largest ratio for ‖Ψ₋‖² on H⁺ grows with local exponent +1.00 (`data/all_data_s-1_m2.log` in `check_output.txt`). For s = 1, m = 2 (r²α), followed to τ = 8192, τ² times the largest energy ratio grows by about one logarithm per doubling of τ (§13), as the integral over z in §9.3 suggests.

## I.2 Status of each step, and what comes from #8644

The map of the proof is §1.4 of Part II. The steps, with their status in Part II:

| # | Step | Where | Status |
|---|---|---|---|
| 1 | Separated equation (2.1), the two gauges, normal form at both ends | §3 | proved; computer algebra `check_A`–`check_D` |
| 2 | Solution up to z = 0 at each end, by a contraction (Lemma 4.1) | §4 | proved |
| 3 | Resolvent bound at one frequency, uniform up to both ends (Prop. 5.2) | §5 | proved, using (I1) on the core of the radial interval |
| 4 | Frequency dependence: the scaling field, conormal regularity at ω = 0 and ω = m/2 (Props. 6.4, 6.5) | §6 | proved |
| 5 | The Cauchy solution as inverse Fourier transform (Prop. 7.3) | §7 | proved, using (I2) |
| 6 | Pointwise decay (Lemma 8.1, Prop. 8.2) | §8 | proved |
| 7 | Energies: (1.3), (1.5), (1.6), (1.6′); (1.4) and Theorem B(a) for m = 0 | §9 | proved |
| 8 | α on H⁺ and the horizon flux for m ≠ 0 | §10 | proved, using (I3), which is proved in §2 from (I1) |
| 9 | Growth of ᾱ on H⁺ for m ≠ 0: formula (1.7), the functional I₀ | §11 | proved, using Lemmas B1–B4 of #8644; computer algebra `check_F`, `check_H` |
| 10 | m = 0 on H⁺: decay, the conserved charge 𝒬, explicit data with 𝒬 ≠ 0 | §12 | proved; computer algebra `check_G`, `check_I` |
| 11 | Mode stability in the cases that #8644 uses | §14 | proved; a known theorem (arXiv:1910.02854), proved again by its method so that the chain does not depend on that paper; computer algebra `check_J` |

**Inputs from #8644** (§2 and §13 of Part II). The status column quotes #8644's own status table (its Part I, §I.0) and its decision.

| Input | Used for | Used as | Status in #8644 |
|---|---|---|---|
| (I1) = (R3) per level: Lemma A9 for N ≥ N_∗; Lemmas A7, A8, B5 for N < N_∗; any C₂ ≥ 300 | real-frequency Green bound on the core interval [a₀, b₀] (Prop. 5.2); through (I3), §§10, 12 | per level, as proved; for N < N_∗ the group statement of #8644 is restricted to one level as explained after (I1) in §2 | step (A), with B5 from step (B): "proved with gaps, all routine" by its audit; the gaps are written out in its Appendix A (revision 1), which a separate audit agent checked |
| (I2) = Lemma C3 | the Fourier synthesis is the forward solution, with uniqueness (Prop. 7.3) | for smooth compactly supported sources, extended by approximation (Lemmas 5.3, 7.1) | step (C): "proved with gaps, routine but long"; written out in Appendix C1–C3 |
| Lemma C2(b) | the angular bounds \|λ_ℓ\| ≤ 10N², N²/6 ≤ 𝒜 ≤ 30N² (§2) | as stated | Appendix A |
| Lemmas B1–B4, with the constants and the ratio (11.4) of its Part II §3 | the Whittaker columns near ω = m/2 (§§11.2, 11.3) | as stated | step (B): "proved with gaps, routine"; written out in Appendix B1–B5 |
| (R5) | radiating solutions at the two irregular singular points with their expansions (end of §4, and inside Appendix A of #8644) | for fixed parameters a classical theorem (NIST DLMF §2.7) | its §4: "argued; not audited" |

#8644 itself uses the mode stability theorem of arXiv:1910.02854; §14 proves the cases it uses. (R16) and (R17) of #8644 (its step 9, "argued; not audited") are not used: the version needed, (I3), is proved in §2 from (I1). The later steps of #8644 (its §§4–7) are not used, apart from (R5). #8644 itself is a result on r ≥ M+δ and claims nothing on or near H⁺; what is new here is listed in §I.4.

**Where an expert should start.** The result depends on two kinds of steps:
- **The inputs from #8644.** #8644 names its own points for expert checking (its Part I, "Points for expert checking"): (A) the superradiant closure of (R3) and the angular lower bound in its §2; (B) the Wronskian leading terms and the imaginary-index floor at the thresholds, its §3; (C) the causal identification, its §§3 and 5. All three lie on the path used here: (A) and (B) through (I1) and Lemmas B1–B4, (C) through (I2). If one of them fails, Theorems A and B fall with it.
- **The new steps.** Our deep review re-derived or checked with its own code the steps listed in §I.5. It read Lemma 4.1(iii) (the derivative bounds at an end), Lemma 6.2 (the derivative of the resolvent along the scaling field), Lemma 7.1 (the local energy estimate), Lemma 9.1 (the integrand of the energies) together with the proofs in §9 of (1.3), (1.5), (1.6), (1.6′) and of (1.4) for m = 0, and §14 (mode stability), and found them consistent, but did not re-derive them. We suggest starting there, with Lemma 4.1 and Proposition 6.4, which carry the uniformity up to H⁺.

## I.3 What is not claimed

- **Uniformity in a.** [BT] state Conjecture 5.6 with constants that do not depend on a, |a| ≤ M. PC-5854 asks for |a| = M, and only |a| = M is treated.
- **Uniformity in m.** C depends on (m, J), as in the problem; there is no summation over m.
- **Derivative counts and logarithms.** K₁ and p are not computed, and the logarithms are not claimed sharp.
- **The whole of ᾱ.** The asymptotic formula (1.7) is for the component of Ψ₋ on H⁺ along one angular function, S_∗. The lower bound holds for τ ≥ τ₀, with τ₀ depending on the data, and for data with I₀ ≠ 0, that is, outside a hyperplane that is closed in the topology of 𝔻^{K₁}.
- **Other data norms.** Data for which only the r^p-weighted energies of [BT] are finite, but not (1.2), are not treated.
- **The well-posedness of [BT].** Theorem A concerns given smooth solutions. The examples in §§11 and 12 are built from closed 2-forms on Σ₀; Proposition 3.11 of [BT] is not used.
- **Numerics.** The numerical tests support the inputs and the rates; no proof depends on them. The time-domain exponents they measure at τ ≤ 1024 are pre-asymptotic: about −1.7 to −1.85 for the energies (proved: −2 up to logarithms), −1.41 to −1.46 for α on H⁺ (−3/2), +0.47 to +0.50 for ᾱ on H⁺ with m ≠ 0 (+1/2), and −0.94 for m = 0 (−1).

**Reading conventions for [BT].** Part II uses four readings of [BT], all stated where they are used:
- the constant c_f of the foliation is chosen so that Σ_τ is spacelike, as [BT] state it is. With the printed value c_f = 0 the leaves are not spacelike at |a| = M (`check_E_foliation.py`); our deep review found the same at a = 0, which no script here checks. The constant plays no other role;
- 𝔗̲(ς) = r𝔗̲(r^{−1}ς) inside E^J[rᾱ] (`target.md` §2); on H⁺, where (1.6) is evaluated, this agrees with the literal reading;
- the factor Σ^{−1} in the lower-order terms of (3.27) (`check_A_maxwell.py`);
- υ^{[0]} normalized as one half of −ρ̂+iσ̂ in §11.4 (`check_F_pairing.py`).

## I.4 Prior and related work

**The problem.** Conjecture 1 (p. 2094) of the contribution of R. Teixeira da Costa (joint work with G. Benomio) to Oberwolfach Report 36/2024, restated with energies as Conjecture 5.6 of [BT]. [BT] prove the sub-extremal case |a| < M (their Theorem 5.1), with constants that blow up as |a| → M, and state the conjecture for |a| ≤ M. PC-5854 asks for the case |a| = M. Challenge **#4534** on PC-5854 (upheld on 2026-12-22) showed that the earlier statement left a boost freedom in the frame that could turn growth of ᾱ into decay; the statement now fixes the stationary frame of [BT] and the normalization of advanced time, and Part II uses that frame. Challenge **#7661** (on PC-30, partly upheld) corrected the transcription of the third clause of Conjecture 5.6 there to the operators 𝔗 and 𝔗̲ of (3.38) on the horizon spheres; (1.5) and (1.6) are stated with these operators.

**Our earlier submission #8644** (on PC-980; accepted on 2026-12-27 with the status "AI-checked", expert evaluation announced) proves bounded energy and (1+τ)^{−1} pointwise decay on r ≥ M+δ for all azimuthal modes, with constants that depend on δ, and claims nothing on or near H⁺. The inputs used here are listed in §I.2. New here, from H⁺ out to the region where #8644 applies:
- the contraction at each end up to and including H⁺ (§4);
- conormal regularity of the transform at ω = 0 and ω = m/2, uniformly up to H⁺ (§6);
- the representation of solutions whose data reach H⁺ (§7);
- the energies E^J of [BT], the horizon flux and α on H⁺ (§§9, 10);
- the asymptotics and the lower bound for ᾱ on H⁺ for m ≠ 0 (§11);
- decay for m = 0 with the charge obstruction (§12).
(I3) is proved here from (I1), and the cases of mode stability that #8644 uses are proved in §14. `target.md` §3 lists which estimates of #8644 carry over to the horizon and which fail there.

**Related open submission #12681** (another contributor; filed on PC-980 on 2026-12-29; open, labelled needs-changes). It assumes (R3)/(R17), (R54) and (R15) of #8644 and claims, for all azimuthal modes with constants independent of m, in a 37-derivative weighted norm of the data:
- (1+τ)^{−1} decay of α;
- on H⁺, decay of α like τ^{−3/2} times a logarithm and of its energy flux like τ^{−2} times log²;
- τ^{−1/2} bounds for 𝔗(α) and 𝔗̲(ᾱ) on H⁺, and the upper bound τ^{1/2} for ᾱ on H⁺;
- bounds for (r−M)ᾱ near H⁺ and decay of the charge-subtracted middle components ρ̂, σ̂ up to and on H⁺;
- local energy decay near the horizon, described there as verifying at |a| = M the near-horizon and on-H⁺ estimates of Conjecture 5.6;
- growth rates of transverse derivatives obtained from a formal recurrence at the horizon.

It does not give a lower bound or an asymptotic formula for ᾱ, or a statement about a conserved charge for m = 0. In the maintainers' revision request of 2026-12-29 the horizon rate of α was found not to follow from the argument given (the dyadic sum gives about u^{−4/3}), and the decay of α on M < r ≤ 2M, the near-horizon energy decay and the transverse growth rates were found not yet derived. Compared with it, this submission treats one azimuthal number at a time, with constants depending on m, and proves for it all estimates of Conjecture 5.6 with the energies E^J of [BT] and their commutations, the τ^{−3/2} decay of α on H⁺, the attained τ^{1/2} growth of ᾱ with its asymptotic formula, and the m = 0 picture. The overlap is in the fixed-m upper bounds, should those of #12681 be completed.

**Related work for other spins.** S. Yao, *Linear Stability and Horizon Instability of Extremal Kerr Black Holes: Scalar Fields and Linearized Vacuum Gravity*, manuscript dated 19 December 2026, GitHub repository `yaosh777/Linear-Stability-and-Horizon-Instability-of-Extremal-Kerr-Black-Holes` (commit 0a3a1333; README, abstract and introduction read). It treats massless scalar fields (s = 0) and linearized vacuum gravity (s = ±2) on extremal Kerr, with parts of the scalar results formalized in Lean. Its abstract states decay O(τ^{−1}) on fixed exterior shells and O(τ^{−1/2}) on the horizon and, when the corresponding principal series moments are nonzero, two-sided bounds for the growth on the horizon of the first transverse derivative of the scalar field (τ^{1/2}) and of the negative-spin curvature component (τ^{3/2}). It does not treat Maxwell fields. Its two-sided growth bounds on the horizon, under a nondegeneracy condition on the data, are statements of the same kind as Theorem B(b) for other spins.

**Physics Commons, scalar waves.** #2643 (on PC-5850, accepted): pointwise decay of scalar waves in the exterior of extremal Kerr. #2672 (on PC-4674, accepted): integrated local energy decay, uniform in m, and pointwise decay of scalar waves up to the horizon. Both concern s = 0. #12807 (another contributor, on PC-3467, open) concerns, conditionally on parts of a conjecture of Dafermos, growth of transverse derivatives of the Weyl curvature along extremal Kerr horizons; it concerns gravity, not Maxwell fields.

**Literature on the exponents and the charge.**
- The exponents −3/2 for α and +1/2 for ᾱ on H⁺ are those of the heuristics: Casals–Zimmerman, arXiv:1801.05830, Table 1, whose caption credits the rates at ω = m/2 to Casals–Gralla–Zimmerman (arXiv:1606.08505), Gralla–Zimmerman (arXiv:1711.00855) and Burko–Khanna (arXiv:1709.10155). These are heuristic or numerical. Theorem B proves the rate −3/2 for α (as an upper bound up to logarithms) and shows that the rate +1/2 for ᾱ is attained.
- The conserved charge 𝒬 for m = 0 is, up to normalization, the quantity I₀^{(s)} with s = −1 of Lucietti–Reall, arXiv:1208.1437. They leave decay of the field along H⁺ open. New here for m = 0 are this decay with a rate, the resulting limit of the transverse derivative of ᾱ, and explicit Maxwell data with 𝒬 ≠ 0.
- Mode stability: Teixeira da Costa, arXiv:1910.02854 (extremal case included). §14 is a proof by the same method for the cases used, not a new result.
- For |a| < M: Shlapentokh-Rothman–Teixeira da Costa, arXiv:2302.08916 (physical space analysis; for comparison, not used) and arXiv:2007.07211 (frequency space analysis; abstract only, cited for attribution, as [BT] do).

**Novelty searches.** The run queried the arXiv API on 2026-12-30 (`target.md` §4) and found no proof of Conjecture 5.6 and no estimate for Maxwell or Teukolsky fields with s = ±1 that is uniform up to H⁺ on exactly extremal Kerr. Our deep review searched arXiv, INSPIRE (the four records citing [BT]), Semantic Scholar and GitHub, with the same outcome apart from #12681 and the Yao manuscript. For this package we ran one more arXiv API query on 2026-12-30 (the 15 newest records with "extremal Kerr" and Maxwell, Teukolsky or electromagnetic in the abstract; titles read) and searched the Physics Commons issues with PC-5854 in the title (only #4534); nothing further was found. An arXiv query by identifier shows that [BT] is still at version 1.

## I.5 How this was checked

Who checked what (the agents named here are Claude models):
- **The run's reviews.** The run (Claude Opus 5.6) launched nine reviewer subagents of the same model, each with a fresh context and a brief written by the run, so they are not independent of it. Their reports A–I are in `reviews/`, with the run's index. According to that index, every step of the final text was read by at least one of them, partly in earlier versions; `reviews/README.md` says which version each one read.
- **Our deep review** (Claude Opus 5.5, separate from the run) read Part II in full, §I.0 and Appendix A of #8644, and the relevant parts of [BT], arXiv:1801.05830 and arXiv:1208.1437. It found no mathematical error on the critical path. With its own derivations or its own code it checked:
  - the separated equation (2.1) and the normal forms at both ends, and the frame (9.3);
  - Lemma 4.1(i), the commutator of the scaling field (Lemma 6.1) and the matching of ends and core in Prop. 5.2;
  - the Fourier inversion lemma 8.1;
  - the constant of the forbidden interval in (I3) (min(λ−k²) = 2.2397 > 16/9) and Lemma 10.4;
  - the growth formula (11.1)–(11.6): ν real for every m ≥ 1, with ν = 0.383916, 1.336090, 2.198032 for m = 1, 2, 3 from its own spectral code; ρ_ν = 0.0915, 2.3·10⁻⁴, 1.0·10⁻⁶; Σ_{n≥1}|c_n/c₀| = 0.024 and min|P|/|c₀| = 0.978 for m = 1; the nondegeneracy of I₀ by duality;
  - the m = 0 charge and its identification with the quantity of Lucietti–Reall.

  It read Lemma 4.1(iii), Lemma 6.2, Lemma 7.1, §9 (Lemma 9.1 and the proofs of (1.3), (1.5), (1.6), (1.6′) and of (1.4) for m = 0) and §14 and found them consistent, without re-deriving them. It compared the inputs of §I.2 with their statements in #8644.
- **The inputs from #8644** were not checked again for this submission beyond that comparison and the following reading by the run. The run compared the statements and constants it uses with their proofs in #8644 (§13; under five minutes by its log); in the same minutes it also checked some of the identities used in those proofs by computer algebra (`log.md`, entry 13:50:34Z; the script is not included). Their status is that of #8644 (§I.2).
- **Reproduction.** Our deep review re-ran all 107 commands of the run's `code/run_all.sh` from a clean copy with newer packages (Python 3.12, numpy 2.5.5, scipy 1.18.1, sympy 1.14.0, mpmath 1.3.0, numba 0.68.1): all exited 0, with no line containing FAIL, and all ten computer-algebra scripts printed ALL PASS. 74 of the 107 logs agreed with the run's own logs apart from timings; the other 33 differed only in digits that depend on round-off or resolution. For this package we ran `verify/run.sh` from an empty copy in a pinned Python 3.12.16 environment and in a fresh virtual environment built from `verify/requirements.txt`; both ended as expected (all 107 commands exit 0, no line containing FAIL, all built-in criteria met), in 13 and 14 minutes on 6 cores. 101 of the 107 logs of the pinned run are identical to the run's own logs apart from timings; the other 6, those of `test_representation.py`, differ only at round-off level (in the relative errors that it prints, all below the 2·10⁻⁷ stated in §13, and in one log in the seventh digit of two printed values). The fresh environment agrees with the pinned one in 107 of 107 logs apart from timings.
- **Part II** of this document was checked by script against the run's file: it differs only by the nine listed edits.
- **Audit.** A separate audit agent (Claude Opus 5.5, fresh context) checks this package before submission.

## I.6 Sources

Opened (by the run, by our deep review or for this package), with what they are used for:
- G. Benomio, R. Teixeira da Costa, *The Maxwell equations on full sub-extremal and extremal Kerr spacetimes*, arXiv:2512.08917 (v1): the conjecture (Conjecture 5.6), the frame, the foliation, the energies (§4.1), the Maxwell and Teukolsky equations, https://arxiv.org/abs/2512.08917
- *Mathematical Aspects of General Relativity*, Oberwolfach Reports 21 (2024), no. 3, contribution of R. Teixeira da Costa (joint work with G. Benomio), pp. 2093–2096, Conjecture 1: the origin of the problem, https://doi.org/10.4171/owr/2024/36
- R. Teixeira da Costa, *Mode stability for the Teukolsky equation on extremal and subextremal Kerr spacetimes*, arXiv:1910.02854: mode stability (§14), https://arxiv.org/abs/1910.02854
- Y. Shlapentokh-Rothman, R. Teixeira da Costa, arXiv:2302.08916 (|a| < M; for comparison), https://arxiv.org/abs/2302.08916
- M. Casals, P. Zimmerman, *Perturbations of extremal Kerr spacetime: analytic framework and late-time tails*, arXiv:1801.05830, Table 1: the heuristic rates, https://arxiv.org/abs/1801.05830
- J. Lucietti, H. S. Reall, *Gravitational instability of an extreme Kerr black hole*, arXiv:1208.1437: the conservation law for m = 0, https://arxiv.org/abs/1208.1437
- NIST Digital Library of Mathematical Functions, §2.7: (R5), https://dlmf.nist.gov/2.7
- S. Yao, manuscript in the GitHub repository `yaosh777/Linear-Stability-and-Horizon-Instability-of-Extremal-Kerr-Black-Holes` (README, abstract and introduction): related work for other spins, https://github.com/yaosh777/Linear-Stability-and-Horizon-Instability-of-Extremal-Kerr-Black-Holes
- Physics Commons #8644 (its `proof.md`: the inputs), #12681, #4534, #7661, #2643, #2672, #12807

Queried (abstract or metadata only):
- cited for attribution: arXiv:2007.07211 (Shlapentokh-Rothman–Teixeira da Costa, frequency space analysis); arXiv:1606.08505, 1711.00855, 1709.10155 (the rates credited in the caption of Table 1 of arXiv:1801.05830);
- in the run's novelty search (`target.md` §4; none of them treats Maxwell or Teukolsky fields with s = ±1 on exactly extremal Kerr): arXiv:2606.29956, 2302.06636, 2603.28861, 2603.28874, 2608.23878, 2407.06926, 2005.07294, 2304.06210, 2612.31487, 2611.18922, 2612.45525.

---

# Part II. The run's write-up, verbatim except for nine editorial edits

*This part is the file `solution/solution.md` of the run (105,126 bytes, 1,018 lines), with its own section, theorem, lemma and equation numbers. The text below differs from that file only by nine editorial edits, which follow the deep review. Each replaces one passage that occurs exactly once in the original:*
- *(1) §1.1, foliation: the constant c_f is described as chosen so that Σ_τ is spacelike, as [BT] state, instead of as a correction of [BT];*
- *(2) §1.2: the reading of 𝔗̲ inside E^J[rᾱ] is called a reading convention, with the remark of `target.md` that on H⁺ it agrees with the literal reading;*
- *(3), (4) §1.2, remark in brackets: a side remark on the proof of Proposition 3.11 of [BT], and an unused statement on when υ exists, are removed;*
- *(5) Theorem A: K₁ and p are marked "not computed";*
- *(6) Theorem B(b): the statement now says that (1.7) concerns only the component along S_∗, that the lower bound holds for τ ≥ τ₀ with τ₀ depending on the data, and in which topology the hyperplane {I₀ = 0} is closed;*
- *(7), (8) §3.1 and §11.4: the factor Σ^{−1} in (3.27) and the normalization of υ^{[0]} are stated as the readings used here, instead of as corrections;*
- *(9) §13: "I read their proofs in PC-980 line by line … I recomputed the identities and the constants and found no step that fails" becomes "I compared the statements and constants used here with their proofs in PC-980 … The proofs themselves are those of PC-980." The run's log dates this reading to under five minutes (`log.md`, entry 13:50:34Z).*

*A script checks that this part equals the original with exactly these edits.*

*Paths and names.* Paths in this part are relative to the run's folder `solution/`. In this package, `code/` is `verify/code/` (script names given without `code/` are there too), and `target.md` is `target.md` in the top folder. The logs of the numerical runs (the run's `data/`) are written by `verify/run.sh` into `verify/data/`, and their contents are printed in `check_output.txt`. "PC-980" means Physics Commons #8644, and `prior/PC-980/proof.md` is `PC-980/proof.md` in the #8644 materials, https://github.com/nikkilkuang/physics-commons-solutions/tree/3eda6b307c861807c5951249bed67955c319abc6/PC-980. The run's HTML and PDF renderings of this text and the scripts that made them are not included.

# Maxwell fields of fixed azimuthal number on extremal Kerr: degenerate energies, decay, and the behaviour on the horizon

Problem PC-005854, the case |a| = M of Conjecture 5.6 of Benomio–Teixeira da Costa, arXiv:2512.08917v1 (called [BT] below;
equation numbers (2.x)–(4.x) are those of [BT]). The exact target is copied in `target.md`.

Contents: 1 Statement. 2 What is used from PC-980. 3 Equation, gauges, normal form. 4 One end. 5 One frequency.
6 Dependence on the frequency. 7 From the Cauchy problem to the frequency side. 8 Pointwise decay. 9 Energies; proof of Theorem A
except (1.4) for m ≠ 0. 10 α on the horizon and the horizon flux for m ≠ 0. 11 Growth of ᾱ for m ≠ 0. 12 The case m = 0 on the horizon.
13 Checks, and what is not claimed. 14 Mode stability in the cases used.

---

## 1. Statement

### 1.1 Setting

Units M = 1. The reflection φ → −φ exchanges a = 1 and a = −1 (and m and −m), so let a = 1. Put
x = r − 1, Δ = x², Σ = r² + cos²θ, ϰ = r − i cos θ (κ in [BT]; so Σ = ϰϰ̄), T = ∂_t, Z = ∂_φ, K = T + ½Z (tangent to the generators of H⁺).
e₄, e₃, e₁, e₂ are the frame (2.10)–(2.13), α and ᾱ the extreme components, α^{[±1]} the spin-weighted functions (3.28):

    Δα^{[+1]} = −(Σ/√2)(α(e₁)+iα(e₂)),  Δ^{−1}α^{[−1]} = (ϰ²/(√2Σ))(ᾱ(e₁)−iᾱ(e₂)).

**Foliation.** Σ_τ = {t̃∗ = τ}, t̃∗ = t∗ − f(r) as in (2.5), (2.8), (2.9): t̃∗ = v − r + const for r ≤ 17/8, f = 0 for r ≤ 3, and

    f(r) = r + 2 log r − 3/r − c_f for r ≥ 4.

[BT] state that Σ_τ is spacelike, and the constant c_f is chosen here so that it is. (The value c_f = 0 printed in [BT] does not give spacelike leaves at |a| = M: f would have to rise by 6.02
between r = 3 and r = 4, and a spacelike graph can rise by at most ∫₃⁴(r²+1)/(r−1)²dr = 2.14 there, `code/check_E_foliation.py`.)
A constant suffices, for example c_f = 5. The constant plays no other role: all bounds below are pointwise in r, so leaves that
differ by a bounded smooth change of the time coordinate give the same estimates with other constants.
f is smooth; no other property of f on [3,4] is used.

**Fields.** Ψ₊ = rΔα^{[+1]}, Ψ₋ = rΔ^{−1}α^{[−1]}, so that

    r²(α(e₁)+iα(e₂)) = −√2 (r/Σ) Ψ₊,  r(ᾱ(e₁)−iᾱ(e₂)) = √2 (Σ/ϰ²) Ψ₋.   (1.1)

Ψ₊ and Ψ₋ are smooth up to H⁺ and have limits at null infinity for radiating fields.

A complex one-form with Z-eigenvalue im is the same as two such scalars: Ψ_s built from the form itself (azimuthal number m) and
Ψ_s built from its complex conjugate (azimuthal number −m). *Every estimate below is applied to both*, and norms of forms are the
sums of the two. So it is enough to treat one scalar Ψ_s, s = ±1, with e^{imφ}-dependence, for every m ∈ ℤ.
A real field with azimuthal numbers ±m, m ≠ 0, is F + F̄ with F as here. The components of F and F̄ are orthogonal in L² of the spheres S²_{τ,r}, also after the axisymmetric operators
in the energies have been applied. So the squared norms and the energies of F + F̄ are the sums of those of F and F̄, and the theorems below, including the growth in Theorem B(b), hold for
real fields as well.

### 1.2 Norms

E^{J}[·] = E^J_0[·] and E_{H⁺}[·] are the energies of Section 4.1 of [BT] (copied in `target.md`), with the reading convention
𝔗̲(ς) = r𝔗̲(r^{−1}ς) for 𝔗̲ inside E^J[rᾱ] explained there; on H⁺, where (1.6) is evaluated, it agrees with the literal reading (`target.md`, Section 2).

*Data norm.* X = x/(1+x) ∈ [0,1], D = x∂_x = X(1−X)∂_X at fixed (t̃∗,θ,φ̃∗), ∇̊ = round (spin-weighted) derivatives. For J ≥ 0

    𝔻^J[Ψ](τ) = Σ_{a≤2} Σ_{i+j+l≤J} ∫₀¹∫_{S²} |∂_X^a T^i D^j ∇̊^l Ψ|² dσ dX  on Σ_τ,   (1.2)

and 𝔻^J[r²α], 𝔻^J[rᾱ] are the sums of the two 𝔻^J[Ψ₊], 𝔻^J[Ψ₋] of the form. This depends on the seed data only:
Ψ|\_{Σ₀} is part of the seeds (Definition 3.7), and the T-derivatives on Σ₀ follow from (3.40)–(3.43) and the Teukolsky equation once υ^{[0]} is known on Σ₀ (normalized as in 11.4), which is
determined by the seeds. (So 𝔻^J[r²α]\(0) involves, through T-derivatives, all seeds, as the data energies in Theorem 5.1 of [BT] do.) [*Remark.* The combination of
(3.40)–(3.43) without T-derivatives is (r²+1)∂\_xυ+i sinθ ∂\_θυ+Zυ = (terms in α^{[±1]}) near H⁺ (`check_I_data.py`), and similarly on the rest of Σ₀. This is an equation of
Cauchy–Riemann type. So υ is unique, since a solution of the homogeneous equation that vanishes on S²_{0,r₊} vanishes
(with dξ = dr/(r²+1), ζ = log tan(θ/2) and a factor e^{ima(r)} it becomes (∂\_ξ+i∂\_ζ)w = 0). I do not use Proposition 3.11 of [BT] (well-posedness for "suitable" seed data): Theorem A concerns given solutions, and the examples in
Sections 11 and 12 are constructed from closed 2-forms on Σ₀.] It is finite, for
example, when the Maxwell field on Σ₀ is smooth and compactly supported in r (support reaching H⁺ is allowed). In terms of r the
a-derivatives are ∂\_X ≍ ∂\_r near H⁺ and ∂\_X ≍ r²∂\_r at infinity, dX ≍ r^{−2}dr. The conjecture leaves the choice of
the data energies open. At null infinity (1.2) is not comparable with the r^p-weighted energies Ē_p, p = 2−η, used for the data in Theorem 5.1 of [BT]: (1.2) asks for two derivatives r²∂\_r
of Ψ_±, while Ē_p as printed there is, for p ≥ 1, infinite for general fields that are smooth up to null infinity (terms r^{p+2}|∇̸₄∇̸₃(r²α)|² and r^{p+4}|∇̸₄²(rᾱ)|²). Both are finite for
smooth data that are compactly supported in r.

### 1.3 Results

L_τ := log(2+τ).

**Theorem A.** Let |a| = M, m ∈ ℤ, J ≥ 0. There are K₁, p ∈ ℕ depending on J (not computed) and C depending on (m,J) such that every smooth
solution of the modified Maxwell system (3.32)–(3.37) that arises from seed data on Σ₀ supported on the azimuthal number m, and has
𝔻^{J+K₁}[U]\(0) < ∞, satisfies for all τ ≥ 0

    E^{J+1}[U](τ) ≤ C (1+τ)^{−2} L_τ^p 𝔻^{J+K₁}[U](0),   U = r²α and U = rᾱ;   (1.3)

    E_{H⁺}[r²α](τ,∞) ≤ C (1+τ)^{−2} L_τ^p 𝔻^{K₁}[r²α](0);   (1.4)

    ∫_{S²_{τ,r₊}}(|∇̸𝔗(r²α)|² + |𝔗(r²α)|²)dΩ ≤ C (1+τ)^{−1}L_τ^p 𝔻^{K₁}[r²α](0),   (1.5)

    ∫_{S²_{τ,r₊}}(|∇̸𝔗̲(rᾱ)|² + |𝔗̲(rᾱ)|²)dΩ ≤ C (1+τ)^{−1}L_τ^p 𝔻^{K₁}[rᾱ](0).   (1.6)

Moreover, for every δ > 0, pointwise on Σ_τ ∩ {r ≥ 1+δ}, uniformly up to null infinity,

    |rᾱ| ≤ C_δ(1+τ)^{−1}L_τ^p (𝔻^{K₁}[rᾱ](0))^{1/2},  |r²α| ≤ C_δ(1+τ)^{−1}min(r,1+τ)^{1/2}L_τ^p (𝔻^{K₁}[r²α](0))^{1/2}.   (1.6′)

Since (1+τ)^{−2}L_τ^p ≤ C_η(1+τ)^{−1+η} (and ≤ C), (1+τ)^{−2}L^p_τ ≤ C_η(1+τ)^{−2+η} and (1+τ)^{−1}L^p_τ ≤ C_η(1+τ)^{−1+η}
for every η ∈ (0,1), Theorem A contains all estimates of Conjecture 5.6 at |a| = M for each fixed m: take J_{min} = 1, J₁ = J+1 with any J ≥ 0, J₂ = J₃ = J+K₁ and
𝔻_{bdd} = 𝔻_{dec} = 𝔻 from (1.2). The energy decay rate in (1.3) is better than
the conjectured one. (For m = 0 the stationary charged solutions need no separate treatment, because their extreme components α, ᾱ vanish.) In the numbering of `target.md`:

| estimate of Conjecture 5.6, \|a\| = M | follows from | proved in |
|---|---|---|
| (T1) boundedness of E^{J₁}[r²α], E^{J₁}[rᾱ] | (1.3) | 9.3 |
| (T2) decay (1+τ)^{−1+η} of the same energies | (1.3) | 9.3 |
| (T3) horizon flux of r²α, (1+τ)^{−2+η} | (1.4) | 9.5 (m = 0), 10 (m ≠ 0) |
| (T4) 𝔗(r²α) on the horizon spheres, (1+τ)^{−1+η} | (1.5) | 9.4 |
| (T5) 𝔗̲(rᾱ) on the horizon spheres, (1+τ)^{−1+η} | (1.6) | 9.4 |
| pointwise decay away from H⁺ | (1.6′) | 9.4 |
| (T6) behaviour of α and ᾱ on H⁺ | Theorem B | 9.4, 10 (α), 11 (ᾱ, m ≠ 0), 12 (ᾱ, m = 0) |

**Theorem B (behaviour on H⁺).** Under the assumptions of Theorem A, with norms in L²(S²_{τ,r₊}) (the upper bounds in (a)–(c) hold in every
H^k(S²_{τ,r₊}) with K₁, p, C depending on k, hence also pointwise):

- (a) α decays: ‖r²α‖ ≤ C(1+τ)^{−3/2}L_τ^p (𝔻^{K₁}[r²α]\(0))^{1/2}, for every m.
- (b) m ≠ 0: ‖rᾱ‖ ≤ C(1+τ)^{1/2}L_τ^p (𝔻^{K₁}[rᾱ]\(0))^{1/2}, and the rate 1/2 is attained. Precisely, let m > 0 (for m < 0 take complex
  conjugates), let S_∗ be the lowest eigenfunction of A(m/2) for s = −1 (Section 2), λ_∗ its eigenvalue and ν := (m²−λ_∗)^{1/2}, which is
  real and positive. There is an explicit continuous function P on ℝ (see (11.6)), P(t+π/ν) = −P(t), |P| ≥ c > 0, and there is a linear functional I₀ of the
  data, |I₀| ≤ C(𝔻^{K₁}[rᾱ]\(0))^{1/2}, such that for every solution as in Theorem A and all τ ≥ 2

      ⟨S_∗, Ψ₋(τ,r₊,·)⟩_{L²(S²)} = e^{−imτ/2} τ^{1/2−im} (I₀ P(log τ) + ℛ(τ)),  |ℛ(τ)| ≤ C τ^{−1/6}L_τ^p (𝔻^{K₁}[rᾱ](0))^{1/2}.   (1.7)

  Formula (1.7) describes only the component of Ψ₋ on H⁺ along S_∗. It gives ‖rᾱ‖ ≥ c|I₀|τ^{1/2} for all τ ≥ τ₀ if I₀ ≠ 0, where τ₀ depends on the data (through the ratio of (𝔻^{K₁}[rᾱ]\(0))^{1/2} to |I₀|). The functional I₀ does not vanish identically, not even on the smooth data that are compactly supported in r > r₊. Hence I₀ ≠ 0 for all data outside a hyperplane that is closed in the topology of 𝔻^{K₁}[rᾱ]\(0) (by the bound for |I₀|).
- (c) m = 0: ‖rᾱ‖ ≤ C(1+τ)^{−1}L_τ^p (𝔻^{K₁}[rᾱ]\(0))^{1/2}, so ᾱ decays. The number 𝒬 = ∫\_{S²}(4∂\_xφ+(6+2i cosθ)φ−(4−sin²θ)Tφ) sinθ dσ
  on S²_{τ,r₊}, φ = Ψ₋/r, does not depend on τ, and
  ∫\_{S²_{τ,r₊}} (ϰ²/Σ) (∇̸₃(rᾱ))(e₁−ie₂) sinθ dσ → −(√2/4)𝒬. So ∇̸₃(rᾱ) does not decay on H⁺ if 𝒬 ≠ 0, and there are
  smooth data, compactly supported in r (with support reaching H⁺), with 𝒬 ≠ 0.

### 1.4 Idea

At each end the separated equation, written in the gauge that is regular there, is z²ψ″ + (Bz − 2iκ)ψ′ + cψ = f, with z = x and
κ = 2ω − m at H⁺, and z = 1/x and κ = ω at null infinity; the two ends differ only in the sign of the spin. Three facts give the
theorem. (i) For z ≲ |κ| this equation can be solved up to z = 0 by a contraction that uses one integration by parts. (ii) For z ≳ |κ|
the resolvent bounds of PC-980 apply. (iii) The vector field κ∂_κ + z∂_z commutes with the singular term κ∂_z *exactly*, so the
transform is conormal at the thresholds κ = 0: each κ∂_κ costs nothing, uniformly up to z = 0. Fourier inversion then gives decay.

*Map of the proof* ((I1)–(I3) are the inputs of Section 2):
- one frequency: (I1) and Lemma 4.1 give Prop. 5.2, the bound for the resolvent on the whole interval including both ends;
- frequency dependence: Prop. 5.2 and Lemmas 6.1–6.3 give Props. 6.4 (near the thresholds) and 6.5 (away from them);
- representation: (I2), Prop. 5.2 and Lemmas 5.3, 7.1, 7.2 give Prop. 7.3;
- decay: Props. 6.4, 6.5, 7.3 and Lemma 8.1 give Prop. 8.2; with Lemma 9.1 this gives (1.3), (1.5), (1.6), and (1.4) and Theorem B(a) for m = 0;
- m ≠ 0, α on H⁺: (I3) gives Props. 10.1, 10.3 and Lemma 10.4, hence (1.4) and Theorem B(a);
- m ≠ 0, ᾱ on H⁺: Lemmas B1–B4 of PC-980, Lemma 11.1 and Prop. 6.4 give (11.5), hence (11.6) and, with 11.4, Theorem B(b);
- m = 0, ᾱ on H⁺: (I3) gives Prop. 12.1; with the conserved charge this is Theorem B(c).

---

## 2. What is used from PC-980

PC-980 is the accepted Physics Commons result #8644; I quote its `proof.md` (here `prior/PC-980/proof.md`). The complete list of what is used from it, with the status that PC-980 itself gives to each item, is in Section 13. Notation: y = log x,

    𝔏_ω u := ∂_y²u + (k² + 2is ∂_yk)u − A(ω)u,  k = ωx + 2ω + (2ω−m)/x,   (2.1)

    A(ω) = A₀ + ω² sin²θ + 2sω cosθ − 2mω,

where A₀ is the round operator on spin-s functions of azimuthal number m with eigenvalues (ℓ+½)², ℓ ≥ max(|m|,1). For real ω let
λ_ℓ(ω) and S_ℓ(ω) be the eigenvalues and the real orthonormal eigenfunctions of A(ω), labelled by ℓ in increasing order. Here and below ⟨·,·⟩ and ‖·‖ are
those of L²(S²) with the measure sinθdθdφ; the factor e^{imφ} common to all functions is omitted. Put

    N = 1+ℓ+|ω|,  T_N = C₂N²,  a₀ = log(|2ω−m|/T_N),  b₀ = log(T_N/|ω|),  w(y) = 1 + min(|y|, y−a₀, b₀−y) on [a₀,b₀].

Then |λ_ℓ| ≤ 10N² and 𝒜(ω) := A(ω) + 16(1+ω²) satisfies N²/6 ≤ 𝒜(ω) ≤ 30N² on the level ℓ (PC-980, Lemma C2(b)).

**(I1) Real Green bound** (PC-980 (R3), per level: Lemma A9 for N ≥ N_∗, Lemmas A7, A8 and B5 for N < N_∗). For every C₂ ≥ 300 there
is C, independent of m, such that for all real ω ∉ {0, m/2} and all ℓ the radiating Green function K_ℓ(y,y′) of 𝔏_ω at level ℓ
(ingoing at H⁺, outgoing at infinity, unit jump of ∂_y) exists, and for i,j ∈ {0,1}, y, y′ ∈ [a₀,b₀], y ≠ y′,

    |(T_N^{−1}∂_y)^i (T_N^{−1}∂_{y′})^j K_ℓ(y,y′)| ≤ C N w(y) w(y′).

(For N < N_∗ PC-980 states this for a group of levels with scale B, cN ≤ B ≤ 4C₀N, on the interval defined with C₂′B². The constant C₂′
is free there, so take C₂′c² ≥ C₂; then my interval is contained in theirs, and the two weights differ by a bounded factor because N is
bounded.) The uniformity in m is not needed below: m is fixed, and all constants may depend on it. I tested (I1) independently for C₂ = 300, in the range that follows; no test reaches all N, and beyond this range (I1) rests on the lemmas of PC-980 alone. `code/test_kernel_bound.py`: i+j ≤ 1, m = 0, 1, 2, 5, levels at most 8 above the lowest one, |ω| ≤ 4, distances to the thresholds down to 10^{−10} (664 cases). `code/test_kernel_large.py`: all i, j; first |ω| ≤ 60 and levels up to 150 above the lowest one (m = 0, 1, 2, 5, 20; N ≤ 360), then N ≈ 10³ and N from 1.03·10⁴ to 1.4·10⁴ (m = 0, 1, 2, 5; Lemma A9 is for N ≥ N_∗ with an N_∗ ≥ 10⁴ that PC-980 does not give explicitly), in each range with the levels next to the top of the potential barrier (λ ≈ min k² over x > 0, the trapped frequencies) and with cases λ < N²/800 (Case II of Lemma A9). The left side divided by N w(y)w(y′) was at most 1300 (m = 1, ω slightly below 1/2, small N), and it decreases when N grows: at most 0.71 for N ≈ 10³ and at most 0.062 for N ≥ 10⁴.

**(I2) Forward solutions on the real axis** (PC-980, Lemma C3). Let g(t,y,θ)e^{imφ} be a smooth source with compact support in (t,y,θ).
The solution u of 𝔏_{i∂_t}u = g that vanishes for early t is

    u(t,y) = (1/2π)∫e^{−iωt} ∫K_ω(y,y′) ĝ(ω,y′) dy′ dω,  ĝ(ω,·) = ∫e^{iωt}g(t,·)dt,  K_ω = Σ_ℓ K_ℓ S_ℓ⟨S_ℓ,·⟩.

Solutions that vanish for early t are unique, also when the source is given only for t ≤ t₁ (uniqueness part of the same proof).

**(I3) Decay through the forbidden interval** (a version of PC-980 (R16), (R17), proved here from (I1); used only in Sections 10 and 12). Let 0 < |ω| < 1/1024. If m ≠ 0 let
J_ω = [log 64, log(1/(16|ω|))] and γ = 4/3; if m = 0 let J_ω = [log(64|ω|), log(1/(16|ω|))] and γ = 3/2. Let d_ω(y,y′) be the length of the
part of the interval between y and y′ that lies in J_ω. Then for i,j ∈ {0,1}, y ≠ y′ in [a₀,b₀],

    |(T_N^{−1}∂_y)^i (T_N^{−1}∂_{y′})^j K_ℓ(y,y′)| ≤ C N⁴ w(y)³ w(y′)³ e^{−γd_ω(y,y′)}.

*Proof.* A solution u of the homogeneous equation satisfies ∂\_y²|u| ≥ (λ_ℓ−k²)|u| where λ_ℓ ≥ k², because the term
2is∂\_yk is imaginary. *Claim:* if [y₁,y₂] ⊂ J_ω, L = y₂−y₁ ≥ 2 and |u| ≤ D₀ at y₁ and y₂, then |u| ≤ CD₀e^{−γL/2} on the unit interval around the
midpoint. For m ≠ 0 one has |m| ≤ ℓ, |ω| < 1/1024, and |ω|x ≤ 1/16, x ≥ 64 on J_ω, so
λ_ℓ−k² ≥ (ℓ+½)²−2(ℓ+1)|ω|−(1/16+2|ω|+(ℓ+2|ω|)/64)², which increases with ℓ and is at least 2.23 > (4/3)² for ℓ = 1. Hence |u| lies below the solution of P″ = (16/9)P with end values D₀. For m = 0,
k = ω(x+2+2/x) and λ_ℓ ≥ 9/4−2|ω|, so λ_ℓ−k² ≥ 9/4−ϱ with ϱ := 2|ω|+k² ≤ 1/4 and ∫\_{J_ω}ϱdy ≤ 1 (use k² ≤ 3ω²(x²+4+4x^{−2})). So |u| ≤ P where
P″ = (9/4−ϱ)P, P = D₀ at both ends. Let E(y) = e^{−3(y−y₁)/2}+e^{−3(y₂−y)/2}. The Dirichlet Green function of 9/4−∂\_y² on [y₁,y₂] is between 0 and
⅓e^{−3|y−y′|/2}, and e^{−3|y−y′|/2}E(y′) ≤ E(y). Hence sup(P/E) ≤ D₀+⅓sup(P/E)∫ϱdy, so P ≤ (3/2)D₀E. This proves the claim.
Now let y < y′ and let [y₁,y₂] be the part of [y,y′] in J_ω; if L ≤ 2 use (I1). With G₁(v) = K_ℓ(v,y′) and G₂(v) = K_ℓ(y,v), y < v < y′ (one-sided limits if y₁ = y or y₂ = y′), the product form
K_ℓ = H_L(y_<)H_R(y_>)/Wr gives K_ℓ(y,y′) = G₁G₂′ − G₁′G₂ at every v. At the midpoint |G₁|, |G₂| ≤ CD₀e^{−γL/2} with D₀ the larger end-point value of G₁, G₂
respectively, and |G₁′|, |G₂′| ≤ CN·CD₀e^{−γL/2} by Taylor's formula on the length 1/N (|k²+2is∂\_yk−λ_ℓ| ≤ CN² on J_ω). By (I1) the end-point values are at
most CNw(y′)max(w(y₁),w(y₂)) for G₁ and CNw(y)max(w(y₁),w(y₂)) for G₂; and w(y₁) ≤ C(1+log N)w(y), w(y₂) ≤ C(1+log N)w(y′), since an end of J_ω has distance
log(16T_N), at most log(32T_N), or a constant from the corresponding a₀, b₀ or 0. Together this is at most CN³(1+log N)²w(y)³w(y′)³e^{−γL}, and N³(1+log N)² ≤ CN⁴. The derivatives with respect to y and y′ are treated in the same way,
starting from (T_N^{−1}∂\_y)^iK_ℓ and (T_N^{−1}∂_{y′})^jK_ℓ. ∎

---

## 3. The equation, the gauges and the normal form

**3.1. Separation.** Insert α^{[s]} = x^{−s−1/2}u in (3.27). For the dependence e^{−iωt+imφ} the equation becomes 𝔏_ωu = 0
(`check_B_separation.py`). Here (3.27) is read with the factor Σ^{−1} in its lower-order terms (the exponent printed in [BT] there is −2): this is the form that follows from the Maxwell equations (3.40)–(3.43)
(`check_A_maxwell.py`), and it is Teukolsky's equation. In the time domain 𝔏 = 𝔏_{i∂_t}.

**3.2. The two ends.** Attach to each end e ∈ {H, I} the following data; H is the horizon and I null infinity.

| end | z | D = z∂_z | κ | κ′ | σ |
|---|---|---|---|---|---|
| H | x | ∂_y | κ_H = 2ω−m | ω | s |
| I | 1/x | −∂_y | κ_I = ω | 2ω−m | −s |

Here and below κ with or without index denotes these numbers (the function r − i cosθ, which appears only in Sections 1, 9, 11, 12, is
called ϰ). Put b = ½−σ−2iω and 𝒫_e(ω,x) = z^b e^{iκ/z}. Then (`check_C_normalform.py`, C1 and C2)

    𝒫_e^{−1}𝔏_ω𝒫_eψ = Lψ := D²ψ + 2bDψ − 2iκ∂_zψ + c(z)ψ,  c(z) = c₀+c₁z+c₂z²,   (3.1)

    c₀ = (½−σ)² − 4iω(½−σ) + 2κκ′ − A(ω),  c₁ = 2κ′(2ω+iσ),  c₂ = κ′².

Equivalently Lψ = z²ψ″ + (Bz−2iκ)ψ′ + cψ with B = 1+2b = 2−2σ−4iω. So Re B = 0 if σ = 1 and Re B = 4 if σ = −1. The number

    ε := σ−½ ∈ {½, −3/2}  is called the exponent of the end; |𝒫_e| = z^{−ε}.   (3.2)

The commutator of D with L is (C3, C4)

    (L + D + 2b)Dψ = Df + f − (c+Dc)ψ  if Lψ = f.   (3.3)

**3.3. A global gauge.** Fix smooth real functions T♮, P♮ and a smooth ϖ_s > 0 on (0,∞) with

    T♮ = 2log x − 2/x, P♮ = −1/x, ϖ_s = x^{½−s} for x ≤ 1;  T♮ = −x−2log x, P♮ = 0, ϖ_s = x^{−½−s} for x ≥ 3,

and put 𝒫 = ϖ_s e^{−iωT♮+imP♮}. Then 𝒫 = 𝒫_H for x ≤ 1 and 𝒫 = 𝒫_I for x ≥ 3. Define L(ω) := 𝒫^{−1}𝔏_ω𝒫 on all of (0,∞); it is (3.1)
near the ends, and ∂_y²+β₁∂_y+β₀−A(ω) with β₁, β₀ smooth in x and polynomial in ω on 1 ≤ x ≤ 3. In the time domain put

    τ♮ = t+T♮(x),  φ♮ = φ+P♮(x),  u e^{imφ} = ϖ_s φ_s(τ♮,x,θ)e^{imφ♮}.   (3.4)

Then 𝔏u = 0 is equivalent to 𝔓φ_s = 0, 𝔓 := L(i∂_{τ♮}), and u = (2π)^{−1}∫e^{−iωt}𝒫ψdω is equivalent to φ_s = (2π)^{−1}∫e^{−iωτ♮}ψdω.

*Relation to Section 1.* Ψ_s = rΔ^sα^{[s]} = r x^{s−1/2}u, hence Ψ_s = j(x)φ_s with j = r x^{s−1/2}ϖ_s, that is

    j = 1+z near each end;  t̃∗ = τ♮ + g(x), φ̃∗ = φ♮ + g₂(x),   (3.5)

where g, g₂ are smooth functions of X ∈ [0,1] up to both ends: they are constant for x ≤ 1, and for x ≥ 3 one has g₂ = const and
g = c′ − 2log(1+z) + 3z/(1+z) with a constant c′ (t∗ = t+const for r ≥ 9/4 by (2.5)). So Ψ_s and φ_s are related by a bounded change of the time coordinate and a positive factor, both
smooth on [0,1]; all estimates below hold for one if and only if they hold for the other, with other constants.

**3.4. Norms on the sphere.** |h|\_k := ‖𝒜(ω)^{k/2}h‖\_{L²(S²)} at frequency ω. For fixed m and every k ≥ 0 there is C with
C^{−1}(1+|ω|)^{−2k}‖h‖\_{H^k(S²)} ≤ |h|\_k ≤ C(1+|ω|)^{2k}‖h‖\_{H^k(S²)}, because 𝒜(ω) − A₀ is multiplication by a smooth function of size
C(1+|ω|)². Powers of 1+|ω| will be harmless. Multiplication by a smooth function of θ is bounded in |·|\_k up to such powers.

---

## 4. One end: the solution up to z = 0

In this section z ∈ [0,1], κ ∈ ℝ∖{0}, and L_{B,c}ψ = z²ψ″+(Bz−2iκ)ψ′+c(z)ψ with a scalar function c. For h ∈ W^{1,1}(0,z₃) put
V(h) = sup|h| + ∫₀^{z₃}|h′|dz.

**Lemma 4.1.** Let Re B ≥ 0, |B| ≤ C_bN, |c|+|c′| ≤ C_bN², N ≥ 1, |κ| ≤ 2N+1. There is C₃ = C₃(C_b) ≥ 3 such that with z₃ := |κ|/(C₃N²) ≤ 1:

(i) For every f ∈ W^{1,1}(0,z₃) and a ∈ ℂ there is exactly one ψ ∈ C¹([0,z₃]) ∩ C²((0,z₃]) with L_{B,c}ψ = f and ψ(0) = a. It satisfies

    |κ||ψ′| ≤ 2V(f) + C N²|a|,  |ψ−a| ≤ (z/|κ|)(2V(f) + CN²|a|).   (4.1)

(ii) The solution Φ with f = 0, a = 1 satisfies |Φ−1| ≤ ¼ on [0,z₃].

(iii) If in addition D^jf ∈ W^{1,1}(0,z₃) for j ≤ J, |D^jc|+|∂\_zD^jc| ≤ C_bN² for j ≤ J, and C₃ is large depending on J, then D^jψ ∈ C¹([0,z₃]) for j ≤ J,
(D^jψ)(0) = 0 for 1 ≤ j ≤ J, and |κ||∂\_zD^jψ| + N²|D^jψ| ≤ C(Σ_{i≤j}V(D^if) + N²|a|).

*Proof.* Let E(z) = e^{2iκ/z}, so E′ = −2iκz^{−2}E. With χ = ψ′ and h = f−cψ the equation is z²χ′+(Bz−2iκ)χ = h, that is
(z^BEχ)′ = z^{B−2}Eh = (i/2κ)z^Bh E′. Define

    𝒯_Bh(z) = (i/2κ){ h(z) − z^{−B}E(z)^{−1}[ ∫₀^z ζ^Bh′E dζ + B∫₀^z ζ^{B−1}hE dζ ] }.   (4.2)

The first integral converges absolutely. In the second, ζ^{B−1}E = (i/2κ)ζ^{B+1}E′, so it converges (conditionally if Re B = 0) and

    ∫₀^z ζ^{B−1}hE dζ = (i/2κ){ z^{B+1}hE − ∫₀^z(ζ^{B+1}h)′E dζ }.   (4.3)

Integration by parts shows that χ = 𝒯_Bh solves the first-order equation. Its two terms with integrals tend to 0 as z → 0 [use |ζ^B| ≤ |z^B| for ζ ≤ z
in the first, and (4.3) in the second], so 𝒯_Bh is continuous on [0,z₃] with value (i/2κ)h(0) at 0. It is the only solution that is continuous at 0: the
homogeneous solutions Cz^{−B}E^{−1} have modulus |C|z^{−Re B} and no limit at 0. By (4.3)

    |κ||𝒯_Bh| ≤ ½(sup|h|+∫|h′|) + ½|B|(z/2|κ|)(1+|B+1|)V(h) ≤ ½(1+C/C₃)V(h) ≤ V(h),   (4.4)

for z ≤ z₃ and C₃ large, since |B|(1+|B+1|)z/|κ| ≤ CN²z/|κ| ≤ C/C₃. [In (4.3), |∫₀^z(ζ^{B+1}h)′E| ≤ z^{Re B+1}(∫|h′| + |B+1|sup|h|/(Re B+1)).]

A function ψ ∈ C¹([0,z₃]) solves the problem in (i) if and only if ψ = a+∫₀^z𝒯_B(f−cψ)dζ. On the space W^{1,1}(0,z₃) with the norm ‖ψ‖ = sup|ψ|+∫|ψ′| one has
V(cψ) ≤ CN²‖ψ‖, so by (4.4) the right side is a Lipschitz map with constant 2z₃CN²/|κ| ≤ 2C/C₃ ≤ ½. This gives existence and uniqueness, and
‖ψ‖ ≤ 2|a|+4z₃V(f)/|κ|. Inserting this in |κ||ψ′| ≤ V(f)+CN²‖ψ‖ gives (4.1) for C₃ large. (ii) is (4.1) with f = 0, C/C₃ ≤ ¼.

(iii) Let Df ∈ W^{1,1}. Since f′ = z^{−1}Df is integrable, (Df)(0) = 0. By (4.2), h+2iκχ = z^{−B}E^{−1}∫₀^zζ^{B−1}k E dζ with k = Dh+Bh = k₁+k₂,
k₁ = Df−(Dc)ψ+Bh ∈ W^{1,1}, k₂ = −czχ. Integrating by parts as in (4.3) one sees that the contribution of k₁ to (h+2iκχ)/z is 𝒯_{B+1}k₁, which is bounded; the
contribution of k₂ is bounded because |k₂(ζ)| ≤ Cζ. Hence zχ′ = (h+2iκχ)/z − Bχ is bounded. So zχ ∈ W^{1,∞}, k ∈ W^{1,1}, and now (h+2iκχ)/z = 𝒯_{B+1}k; it is
continuous on [0,z₃] with value (i/2κ)k(0) = (i/2κ)Bh(0) at 0, because (Dh)(0) = 0. Therefore zχ′ → (i/2κ)Bh(0) − B(i/2κ)h(0) = 0 as z → 0. So
Dψ = zχ is in C¹([0,z₃]) and vanishes at 0. By (3.3) (whose derivation does not use the special form of b), Dψ solves

    L_{B+1,c+B−1}Dψ = Df+f−(c+Dc)ψ.

This has the form treated in (i), with a = 0, and the right side is in W^{1,1} with V ≤ V(Df)+V(f)+CN²‖ψ‖ ≤ C(V(Df)+V(f)+N²|a|). Apply (4.1), and
|D ψ| ≤ (z/|κ|)·2V ≤ N^{−2}·2V; then iterate, B → B+1 in each step. ∎

*Remark.* The radiating solution at the end e (ingoing at H⁺, outgoing at infinity) has the form 𝒫_e(1+O(z)) with an expansion that can be differentiated
(PC-980, (R5)), so divided by 𝒫_e it is C¹ up to z = 0. By Lemma 4.1 it is a constant multiple of 𝒫_eΦ. Thus "radiating" is the same as "ψ is C¹ up to z = 0".
For σ = 1 continuity of ψ would not suffice: the other solution behaves like z²e^{−2iκ/z}.

---

## 5. One frequency

Fix s, m and a real ω ∉ {0, m/2}. For each end let κ̂_e = min(1,|κ_e|), U_H = {x ≤ 1}, U_I = {x ≥ 1}, and on U_e

    q = q_e(z) := κ̂_e + z,  Λ := 1+log(1/κ̂_H)+log(1/κ̂_I).

J ≥ 0 is fixed; C₃ is chosen for this J in Lemma 4.1 (applied with c, B of (3.1), λ_ℓ in place of A(ω), and their analogues in the iteration), and
C₂ := max(300, 2C₃). Put z_∗ = z_∗^e := |κ_e|/T_N, so that x = z_∗^H and x = 1/z_∗^I are the end points e^{a₀}, e^{b₀} of the interval in (I1), and
2z_∗ ≤ z₃. As |ω| ≤ N and N ≥ 2, z₃ ≤ 1/6 at infinity, so 𝒫 = 𝒫_e on [0,z₃] at both ends. N^{C} stands for a power of N with an exponent that depends on J only and can change from line to line.

**Lemma 5.1.** Let f be a function on (0,∞) that is in W^{1,1}(0,1) with respect to z_e at each end e, and is continuous. For each ℓ there is exactly one
ψ ∈ C²(0,∞) with 𝒫^{−1}𝔏_ω𝒫ψ = f at the level ℓ (λ_ℓ in place of A(ω)) that is C¹ up to z_e = 0 at both ends. Write ψ = R_ℓ(ω)f. If 𝒫f has compact support
in (0,∞) then 𝒫ψ = ∫K_ℓ(·,y′)(𝒫f)(y′)dy′.

*Proof.* Uniqueness: for f = 0 the function 𝒫ψ is radiating at both ends (Remark after Lemma 4.1), so it vanishes, as the Wronskian of the two radiating
solutions is not zero (I1). Existence: let ψ_e be the solution of Lemma 4.1 at the end e with ψ_e(0) = 0, u_e = 𝒫_eψ_e, and χ_e = χ₀(z_e/z_∗^e), where χ₀ is a
fixed cut-off, 1 on [0,1] and 0 on [2,∞). Put

    u = Σ_eχ_eu_e + ∫K_ℓ(·,y′)g₁(y′)dy′,  g₁ = (1−χ_H−χ_I)𝒫f − Σ_e[∂_y²,χ_e]u_e.   (5.1)

g₁ is supported in [a₀,b₀]. Then 𝔏_ωu = 𝒫f at the level ℓ. Outside supp g₁, on the side of the end e, ∫K_ℓg₁ is a multiple of the radiating solution, i.e. of 𝒫_eΦ_e.
So ψ = 𝒫^{−1}u is C¹ up to both ends. The last statement holds because ∫K_ℓ𝒫f is radiating at both ends. ∎

**Norms of sources.** For functions f(x,θ) of spin s and azimuthal number m, k ≥ 0, and weights β = (β_H,β_I),

    [f]^β_{J,k} := Σ_e Σ_{j≤J} { sup_{U_e} q^{−β_e}|D^jf|_k + κ̂_e^{−β_e}∫₀^{κ̂_e}|∂_zD^jf|_k dz }.   (5.2)

Define R(ω)f := Σ_ℓ (R_ℓ(ω)f_ℓ)S_ℓ(ω), f_ℓ = ⟨S_ℓ(ω),f⟩.

**Proposition 5.2.** There are K₀ ∈ ℕ (depending on J) and C (depending on J, k, β, m) such that, if [f]^β_{J,k+K₀} < ∞, then ψ = R(ω)f satisfies on U_e, for j ≤ J,

    |D^jψ|_k + q|∂_zD^jψ|_k ≤ C (1+|ω|)^{C} Λ³ M_β q^{ε_e}[f]^β_{J,k+K₀},  M_β := max_{e′} κ̂_{e′}^{−(ε_{e′}−β_{e′})₊}.   (5.3)

In particular M_β = 1 if β_e ≥ ε_e at both ends.

*Proof.* *Reduction to one level.* The projection to S_ℓ(ω) does not depend on x, and N^{k′}|h_ℓ| ≤ C|h|\_{k′} for h = Σh_ℓS_ℓ. Let F_ℓ be the number (5.2) formed with
|f_ℓ| in place of |f|\_k. It is enough to prove, for each ℓ,

    |D^jψ_ℓ| + q|∂_zD^jψ_ℓ| ≤ C N^{C}Λ³M_β q^{ε_e}F_ℓ,   (5.4)

because then the square of the left side of (5.3) is at most CΛ⁶M_β²q^{2ε_e}Σ_ℓN^{2k+2C}F_ℓ², and N^{k+C}F_ℓ ≤ CN^{−1}[f]^β_{J,k+K₀} with K₀ ≥ C+1.

*The size of g₁.* Let V_e be the number V of Section 4 for f_ℓ at the end e on [0,z₃]. As z₃ ≤ κ̂_e, V_e ≤ Cκ̂_e^{β_e}F_ℓ. On z_∗ ≤ z ≤ 2z_∗ we have
|κ/z| ≤ T_N, |b| ≤ CN, and by (4.1) |ψ_e| ≤ CV_e/T_N, |Dψ_e| ≤ CV_e/T_N. So |u_e|+|∂\_yu_e| ≤ C|𝒫_e(z_∗)|V_e there, w ≤ 2, and

    ∫w|g₁|dy ≤ ∫_{a₀}^{b₀}w|𝒫||f_ℓ|dy + CΣ_e|𝒫_e(z_∗)|V_e =: 𝔉.   (5.5)

Claim: 𝔉 ≤ CN^{C}Λ²M_βF_ℓ. On U_e, w ≤ 1+|y| ≤ CNΛ. The integral over κ̂_e ≤ z ≤ 1 is at most CNΛF_ℓ∫\_{κ̂}^1z^{β−ε}dz/z ≤ CNΛ·Λκ̂^{−(ε−β)₊}F_ℓ. The integral over
z_∗ ≤ z ≤ κ̂_e is at most CNΛκ̂^βF_ℓ∫\_{z_∗}^{κ̂}z^{−ε}dz/z, and this last integral is at most C(z_∗^{−ε}+κ̂^{−ε}) ≤ CN^{C}κ̂^{−ε}: if ε = ½, z_∗^{−1/2} = (T_N/|κ|)^{1/2} ≤ CNκ̂^{−1/2};
if ε = −3/2, z_∗ ≤ κ̂. The last sum in (5.5) is bounded in the same way by CN^{C}κ̂^{β−ε}F_ℓ. This proves the claim.

*In the core a₀ ≤ y ≤ b₀.* By (I1), |∫K_ℓg₁| ≤ CNw𝔉 and |∂\_y∫K_ℓg₁| ≤ CNT_Nw𝔉. The terms χ_eu_e are smaller than C|𝒫_e(z_∗)|V_e. Hence |u|+|∂_yu| ≤ CN^{C}Λ𝔉, and on U_e

    |ψ_ℓ| + |Dψ_ℓ| ≤ C(1+|b|+|κ/z|)|𝒫|^{−1}(|u|+|∂_yu|) ≤ CN^{C}Λ z^{ε}𝔉 ≤ CN^{C}Λq^{ε}𝔉.

The last step is clear if z ≥ κ̂ or ε = ½; if z_∗ ≤ z ≤ κ̂ and ε = −3/2, then z^{−3/2} ≤ z_∗^{−3/2} = (T_N/|κ|)^{3/2} ≤ CN³κ̂^{−3/2}. Higher D-derivatives follow from the
equation D²ψ = f−2bDψ+2i(κ/z)Dψ−cψ (and its analogue for 1 ≤ x ≤ 3), whose coefficients and their D-derivatives are at most CN^{C} in the core: for 2 ≤ j ≤ J+1,
|D^jψ_ℓ| ≤ CN^{C}(|ψ_ℓ|+|Dψ_ℓ|+Σ_{i≤j−2}|D^if_ℓ|), and |D^if_ℓ| ≤ q^{β}F_ℓ ≤ CM_βq^{ε}F_ℓ. Finally q|∂\_zD^jψ_ℓ| = (q/z)|D^{j+1}ψ_ℓ| and q/z ≤ 1+κ̂/z_∗ ≤ 1+T_N.

*In an arm 0 ≤ z ≤ z_∗.* There ψ_ℓ = ψ_e+aΦ_e with a constant a, and by the bound at z = z_∗ and |Φ_e| ≥ ¾, |a| ≤ CN^{C}Λ|𝒫_e(z_∗)|^{−1}𝔉 = CN^{C}Λz_∗^{ε}𝔉 ≤ CN^{C}Λκ̂^{ε}𝔉
[for ε = ½, z_∗ ≤ κ̂; for ε = −3/2 as before]. By Lemma 4.1(iii), |κ||∂\_zD^jψ_ℓ|+N²|D^jψ_ℓ| ≤ C(Σ_{i≤j}V(D^if_ℓ)+N²|a|) ≤ CN^{C}(κ̂^{β}F_ℓ+Λκ̂^{ε}𝔉), and
κ̂ ≤ q ≤ 2κ̂ ≤ 2|κ| in the arm. This is (5.4). ∎

**Lemma 5.3 (approximation).** Let f be as in Lemma 5.1, and let η_n(x) be smooth with η_n = 0 where z_H ≤ 1/n or z_I ≤ 1/n, η_n = 1 where z_H ≥ 2/n and z_I ≥ 2/n,
η_n = η(nz_e) near the end e. Then R_ℓ(ω)(η_nf)(x) → R_ℓ(ω)f(x) for every x ∈ (0,∞) as n → ∞.

*Proof.* Let f_n = (1−η_n)f. By (5.1) and the proof above it is enough to show that the solutions ψ_{e,n} of Lemma 4.1 with source f_n and value 0 at z = 0 satisfy
ψ_{e,n} → 0 in W^{1,1}(0,z₃) and ψ′\_{e,n} → 0 uniformly on [z_∗,2z_∗]; note (1−χ_H−χ_I)f_n = 0 for large n. Write f = f(0)+f̃ near the end.
The part with f̃ satisfies V((1−η_n)f̃) ≤ C sup_{z≤2/n}|f̃|+∫₀^{2/n}|f̃′|dz → 0, and (4.1) applies. For the constant part let h_n(z) = 1−η(nz). By (4.4), |𝒯_Bh_n| ≤ C_κ for z ≤ 2/n.
For z ≥ 2/n, h_n(z) = 0 and in (4.2) we integrate once more by parts with ζ^{a}E = (i/2κ)ζ^{a+2}E′:

    |∫₀^zζ^Bh_n′E| ≤ (1/2|κ|)∫|(ζ^{B+2}h_n′)′|dζ ≤ C_κn^{−1−Re B},  |∫₀^zζ^{B−1}h_nE| ≤ C_κn^{−1−Re B} by (4.3),

so |𝒯_Bh_n(z)| ≤ C_κz^{−Re B}n^{−1−Re B} ≤ C_κ/n. Thus ∫₀^{z₃}|𝒯_Bh_n|dz → 0. The solution is the fixed point of ψ ↦ ∫₀^z𝒯_B(h_n−cψ), a contraction with constant ½ in
W^{1,1}, so ‖ψ_{e,n}‖\_{W^{1,1}} ≤ 4∫|𝒯_Bh_n| → 0, and ψ′\_{e,n} = 𝒯_Bh_n−𝒯_B(cψ_{e,n}) → 0 uniformly on [z_∗,2z_∗]. ∎

---

## 6. Dependence on the frequency

**6.1. Regimes.** The thresholds are ω_∗ ∈ {0, m/2} (one threshold if m = 0). Write κ_e = κ̇_e(ω−ω_e) with κ̇_H = 2, ω_H = m/2, κ̇_I = 1, ω_I = 0. The end e is *critical* at ω_∗ if
κ_e(ω_∗) = 0. For m ≠ 0 exactly one end is critical at each threshold (H at m/2, I at 0); for m = 0 both ends are critical at 0. Choose δ₀ = δ₀(m) ∈ (0,2^{−12}) so small that the
intervals |ω−ω_∗| ≤ 2δ₀ are disjoint, that |κ_e| ≥ |m|/4 on them at non-critical ends, and that Lemma 6.3 holds. Near ω_∗ put h := ω−ω_∗. Then κ̂_e ≍ |h| at critical
ends and κ̂_e ≍ 1 at non-critical ends.

**6.2. The vector field S.** Let D_e = z_e∂\_{z_e}; let ϖ_H(x) be smooth, 1 for x ≤ ½ and 0 for x ≥ 1, and ϖ_I(x) smooth, 0 for x ≤ 3 and 1 for x ≥ 6. For 0 < |ω−ω_∗| < 2δ₀ put

    S = h∂_ω + Σ_e ϖ_e(x)v_e(ω)D_e,  v_e = h κ̇_e/κ_e(ω).   (6.1)

So v_e = 1 at critical ends, and v_e is smooth and O(|h|) at non-critical ends. For |ω−ω_∗| > δ₀ for all thresholds, use the same formula with h replaced by 1:
S = ∂_ω+Σϖ_ev_eD_e, v_e = κ̇_e/κ_e, which is bounded with all its derivatives.

**Lemma 6.1.** [S,L] = Σ_{i≤2}A_iD^i, where A_i are multiplications by smooth functions of (ω,x,θ), polynomially bounded in ω with all derivatives. Where ϖ_e = 1, A₂ = 0 and

    [S,L] = −4ihD + h∂_ωc(z) + v_eDc(z)   (h = 1 in the second regime).   (6.2)

In particular there is no term with ∂\_z. Near a critical end, near ω_∗: A_i = O(|h|+z), ∂_zA_i = O(1), and the same for all S- and D-derivatives of A_i.

*Proof.* Where ϖ_e = 1: S commutes with D, [S,2bD] = 2h(∂_ωb)D = −4ihD, [S,c] = h∂_ωc+v_eDc, and

    [S,−2iκ_e∂_z] = −2ihκ̇_e∂_z − 2iκ_ev_e[D,∂_z] = −2i(hκ̇_e − κ_ev_e)∂_z = 0.

(∂_ωA(ω) = 2ω sin²θ+2s cosθ−2m is a multiplication.) This is identity C6 of `check_C_normalform.py`. Also Dc = c₁z+2c₂z². In the regions ½ ≤ x ≤ 1, 3 ≤ x ≤ 6, where ϖ_e is not
constant, all coefficients are smooth and x is in a compact set. ∎

**6.3. Source norms.** For f(ω,x,θ) depending on ω in an open set, let

    ‖f‖_{J,k}(ω) := Σ_{i≤3}Σ_{j≤J}{ sup_x|∂_ω^iD^jf|_k + (∫₀¹|∂_X∂_ω^iD^jf|_k²dX)^{1/2} }   (the norms |·|_k at the frequency ω).   (6.3)

All sources below are C³ in ω with values in the space in which (6.3) is finite, for all J, k that occur. Near each end dX ≍ dz. Note that (D^jf)(ω,e) = 0 for j ≥ 1, where F(ω,e) denotes
the value at z_e = 0: both D^{j−1}f and D^jf are continuous up to z_e = 0 and ∂_zD^{j−1}f = z^{−1}D^jf is integrable.

**Lemma 6.2.** Let ψ = R(ω)f. In each regime Sψ exists and Sψ = R(ω)(Sf−[S,L]ψ). The derivative exists in the norm Σ_{j≤J}sup_x(|D^jψ|\_k+|∂_{z_e}D^jψ|\_k), for every J, k (if f is
finite in (6.3) for sufficiently large J′, k′). In particular ψ(ω,x) is differentiable in ω for fixed x ∈ (0,∞).

*Proof.* Fix ω in the regime and let (ω_η,X_η(x)) be the flow of S starting at (ω,x) at η = 0. For a function F put F_η(x) = F(ω_η,X_η(x)), and let L_η be the operator with (LF)\_η = L_ηF_η. Near an end,
where ϖ_e = 1, X_η is z ↦ e^{θ_η}z with e^{θ_η} = κ_e(ω_η)/κ_e(ω), because dlog κ_e(ω_η)/dη = v_e. So κ_e(ω_η)∂_z becomes κ_e(ω)∂_z, and

    L_η = D² + 2b(ω_η)D − 2iκ_e(ω)∂_z + c(ω_η,e^{θ_η}z),

which differs from L = L(ω) by η·(smooth)·(D,1). On the remaining compact x-set L_η−L is a second order operator with smooth coefficients of size O(η). At the fixed ω the numbers κ̂_e are
fixed, so by Prop. 5.2 with β = 0, R(ω) is bounded from [·]^0_{J,k+K₀} to the norm in the lemma, call it |||·|||\_{J,k}, and locally uniformly in ω. Hence |||ψ_η|||\_{J,k} is bounded for small η. From

    L(ψ_η−ψ) = (f_η−f) − (L_η−L)ψ_η

and uniqueness (both ψ_η and ψ are C¹ up to the ends) we get ψ_η → ψ in |||·|||\_{J−2,k}, and then

    η^{−1}(ψ_η−ψ) = R(ω)[η^{−1}(f_η−f) − η^{−1}(L_η−L)ψ_η] → R(ω)[Sf−[S,L]ψ],

because η^{−1}(f_η−f)−Sf = η^{−1}∫₀^η((Sf)\_{η′}−Sf)dη′ → 0 in [·]^0 (dilations act continuously on C and on W^{1,1}), and d/dη L_η at η = 0 is [S,L]. Since J is arbitrary this proves the first part. For fixed x,
h∂_ωψ = Sψ−Σϖ_ev_eD_eψ. ∎

**6.4. Subtraction at critical ends with σ = 1.** There ε_e = ½, while a source f with f(ω,e) ≠ 0 has only β_e = 0. Let

    Γ(ω) := ¼+2iω+2ω(2ω−m)−A(ω),  ψ°_e := Γ(ω)^{−1}f(ω,e),  f₁ := f − L(Σ_eχ^eψ°_e),   (6.4)

where the sum is over the critical ends with σ_e = 1 (there is at most one, since σ_H = −σ_I) and χ^e = χ^e(z_e) is a fixed cut-off, 1 for z_e ≤ 1/8 and 0 for z_e ≥ 1/4. Γ(ω) is c₀ for σ = 1.

**Lemma 6.3.** For 0 < |h| < 2δ₀, δ₀ small, Γ(ω)^{−1} is bounded in every |·|\_k, together with its first three ω-derivatives. For i ≤ 3, j ≤ J, at the end e of (6.4)

    sup_{z≤1}z^{−1/2}|D^jS^if₁|_k + (∫₀¹|∂_zD^jS^if₁|_k²dz)^{1/2} ≤ C‖f‖_{J+3,k+2}(ω),   (6.5)

and at the other end sup|D^jS^if₁|\_k + (∫₀¹|∂_zD^jS^if₁|²_kdz)^{1/2} ≤ C‖f‖\_{J+3,k+2}(ω).

*Proof.* If ω_∗ = 0, then Γ(0) = ¼−A₀ has the eigenvalues −ℓ(ℓ+1) ≤ −2, and Γ(ω)−Γ(0) is bounded by C|ω|. If ω_∗ = m/2 ≠ 0, then the anti-selfadjoint part of Γ(ω) is 2iω, |2ω| ≥ |m|/2. So Γ(ω)^{−1}, a function
of A(ω), is bounded in L², hence in |·|\_k. Its derivative is −Γ^{−1}(∂_ωΓ)Γ^{−1} with a bounded ∂_ωΓ, and so on. By (3.1),

    f₁ = f − χ^ef(ω,e) − (c₁z+c₂z²)χ^eψ°_e − [L,χ^e]ψ°_e.

The last term vanishes near the end and is smooth, and the third is O(z) and smooth. Let g = f−χ^ef(ω,e). As (Df)(ω,e) = 0, (Sf)(ω,e) = h∂_ωf(ω,e), so Sg = Sf−χ^e·(Sf)(ω,e)−ϖ_ev_e(Dχ^e)f(ω,e). By induction S^ig is
S^if−χ^e·(S^if)(ω,e) plus smooth terms supported in 1/8 ≤ z ≤ 1/4. For F with ∂_zF ∈ L², |F(z)−F(0)|\_k ≤ z^{1/2}‖∂_zF‖; and (D^jS^if)(ω,e) = 0 for j ≥ 1. This gives (6.5). ∎

**Proposition 6.4 (near a threshold).** Let 0 < |h| < 2δ₀, ψ = R(ω)f and ψ₁ := ψ−Σ_eχ^eψ°_e. For every J, k there are J′, k′, C such that for i ≤ 3, j ≤ J, on U_e

    |D^j(h∂_ω)^iψ₁|_k + q|∂_zD^j(h∂_ω)^iψ₁|_k ≤ C Λ^{12} ε̂_e(q) ‖f‖_{J′,k′}(ω),   (6.6)

where ε̂_e(q) = q^{ε_e} if e is critical and ε̂_e(q) = 1 if e is not critical. Moreover |∂_ω^iψ°_e|\_k ≤ C‖f‖\_{J′,k′}(ω).

*Proof.* Lψ₁ = f₁ and ψ₁ is C¹ up to both ends, so ψ₁ = R(ω)f₁. Let ψ^{(i)} = S^iψ₁. By Lemma 6.2 and induction, ψ^{(i)} = R(ω)f^{(i)}, f^{(i+1)} = Sf^{(i)}−[S,L]ψ^{(i)}, f^{(0)} = f₁; hence

    f^{(i)} = S^if₁ + Σ_{i′<i}A_{i,i′}ψ^{(i′)},   (6.7)

where A_{i,i′} = Σ_{n≤2}a_nD^n has the properties of [S,L] in Lemma 6.1, because S(h) = h and S(z) = z at a critical end. [The regularity needed to apply Lemma 6.2 to f^{(i)} is provided by the previous step.] Claim: for all J, k

    |D^jψ^{(i)}|_k+q|∂_zD^jψ^{(i)}|_k ≤ CΛ^{3(i+1)}ε̂_e(q)‖f‖_{J′,k′},  j ≤ J.   (6.8)

Take β_e = ½ at a critical end with σ_e = 1, β_e = 0 at a critical end with σ_e = −1 (there ε_e = −3/2 < 0), and β_e = 0 at a non-critical end. By (6.5), [S^if₁]^β_{J,k} ≤ C‖f‖\_{J+3,k+2}: use z^{1/2} ≤ q^{1/2} and
κ̂^{−1/2}∫₀^{κ̂}|∂_z(·)|dz ≤ (∫|∂_z(·)|²)^{1/2} at the first kind, and ∫₀^{κ̂}|∂_z(·)|dz ≤ (∫|∂_z(·)|²)^{1/2} at the others. Here M_β ≤ C: ε_e ≤ β_e at critical ends, and κ̂_e ≥ c at non-critical ends. For the sum in (6.7)
take instead β_e = ε_e at critical ends. If (6.8) holds for i′ < i then at a critical end, since near the end a₂ = 0 and a_n = O(|h|+z) = O(q), ∂_za_n = O(1),

    |D^j(A_{i,i′}ψ^{(i′)})|_k ≤ CqΛ^{3i}q^{ε_e}‖f‖_{J′,k′},  ∫₀^{κ̂}|∂_zD^j(A_{i,i′}ψ^{(i′)})|_kdz ≤ C∫₀^{κ̂}(q·q^{−1}+1)Λ^{3i}q^{ε_e}dz‖f‖_{J′,k′} ≤ CΛ^{3i}κ̂^{ε_e}‖f‖_{J′,k′},

and at the non-critical ends and on the compact part the same terms are bounded by CΛ^{3i}‖f‖\_{J′,k′}. Now (6.8) for i follows from Prop. 5.2, applied to the two parts of (6.7) separately. Finally h∂_ω = S−Σϖ_ev_eD_e, so
D^j(h∂_ω)^iψ₁ is a combination of D^{j′}ψ^{(i′)} with i′ ≤ i, j′ ≤ j+i, with coefficients that are smooth in x ∈ (0,∞), constant in x near the ends, and bounded together with their (h∂_ω)-derivatives. ∎

**Proposition 6.5 (away from the thresholds).** Let |ω−ω_∗| > δ₀ for all thresholds and ψ = R(ω)f. For every J, k there are J′, k′, C with, for i ≤ 3, j ≤ J, on U_e

    |D^j∂_ω^iψ|_k + |∂_{z_e}D^j∂_ω^iψ|_k ≤ C(1+|ω|)^{C}‖f‖_{J′,k′}(ω).

*Proof.* Here κ̂_e ≥ c, so q ≍ 1 and Λ ≤ C, and M_β ≤ C for β = 0. The same induction with S = ∂_ω+Σϖ_ev_eD_e works without subtraction. ∎

---

## 7. From the Cauchy problem to the frequency side

**7.1. Local estimate.** **Lemma 7.1.** For a smooth solution as in Theorem A with finite right side, 𝔻^J[Ψ_s]\(τ) ≤ C 𝔻^{J+2}[Ψ_s]\(0) for 0 ≤ τ ≤ 2, C = C(J,m). The same holds on every bounded τ-interval.

*Proof.* Write the equation in the coordinates (t̃∗,X,θ,φ̃∗) as 𝔔Ψ_s = 0, with the coefficient of (X(1−X)∂_X)² normalized to 1. The principal symbol is G := Σg^{−1}, since Σg^{rr} = Δ. By `check_E_foliation.py`, G extends smoothly to
[0,1]×S², is Lorentzian there, the slices t̃∗ = const are uniformly spacelike, G(dX,dX) = (X(1−X))², and near each end G(dt̃∗,dz) > 0. Hence {X=0} and {X=1} are null for the conformal metric, and future directed timelike vectors at them point out of
{0<X<1}. The lower order coefficients of 𝔔 are smooth on [0,1]×S² as well, by (3.1), (3.5).

*Basic inequality.* For 𝔔v = F let E[v]\(τ) = ∫∫(|Tv|²+|∂_Xv|²+|∇̊v|²+|v|²)dσdX. Then E[v]\(τ) ≤ C(E[v]\(0)+∫₀^τ∫∫|F|²). This is the usual energy inequality with a smooth multiplier that is timelike and future directed for G on [0,1]×S²; the flux through H⁺ has a good sign. At
null infinity no regularity is assumed: integrate over z_I ≥ ζ_ϵ(τ) := ϵ+4ϵ²τ. There G(dz−ζ′dt̃∗,dz−ζ′dt̃∗) = z²−2ζ′(1+O(z))−O(ζ′²) < 0 for small ϵ, so this boundary is spacelike, causal curves cross it only outwards, and the flux has the good sign. Let ϵ → 0.

*Commutation.* Let 𝒵 = {T, D, J₁, J₂, J₃}, D = X(1−X)∂_X, J_i the rotation generators on spin-weighted functions (they commute with A₀ and span the angular derivatives). Every second order term of 𝔔 is D², A₀, or (smooth function)·Z′Z″ or (smooth function)·∂_XZ′ with
Z′, Z″ ∈ {T,∂_φ}. Therefore, with first order operators B with smooth coefficients (in T, ∂_X, J_i),

    [𝔔,Z] = Σ_{Z′∈𝒵}B_{Z′}Z′+B₀ (Z ∈ 𝒵),  [𝔔,∂_X] = B∂_X+Σ_{Z′∈𝒵}B_{Z′}Z′+B₀.

(For example [∂\_X,D] = (1−2X)∂\_X, hence [D²,∂\_X] = −{D∘(1−2X)+(1−2X)D+(1−2X)²}∂\_X, a first order operator applied to ∂\_X; and [q∂\_XT,D] = (q(1−2X)−Dq)∂\_X·T, [q∂\_XT,∂\_X] = −(∂\_Xq)∂\_X·T.) So the functions Z^γΨ_s, |γ| ≤ J+1, and ∂\_XZ^γΨ_s, |γ| ≤ J, satisfy a system 𝔔v_μ = ΣB_{μν}v_ν. The basic
inequality and Grönwall's lemma bound the sum of their energies E at τ by C times the sum at 0. This sum controls 𝔻^J[Ψ_s]\(τ), and is at most C𝔻^{J+2}[Ψ_s]\(0) at τ = 0. ∎

**7.2. The source.** Let χ = χ(t̃∗) be smooth, 0 for t̃∗ ≤ ¼ and 1 for t̃∗ ≥ ¾. With φ = φ_s and 𝔓 from (3.4), put

    G := 𝔓(χφ) = [𝔓,χ]φ,  f(ω,x,θ) := ∫e^{iωτ♮}G(τ♮,x,θ)dτ♮.   (7.1)

By (3.1), G is a sum of terms (smooth on [0,1]×S²)·(χ′ or χ″)·Y φ with Y ∈ {1, T, ∂_X, D}; the term with ∂_X comes from −2iκ∂_z. It vanishes unless ¼ ≤ t̃∗ ≤ ¾, so |τ♮| ≤ C on its support, uniformly in x.

**Lemma 7.2.** For all J, k, M there are K₁, C with ‖f‖\_{J,k}(ω) ≤ C(1+|ω|)^{−M}(𝔻^{K₁}[Ψ_s]\(0))^{1/2} for all ω ∈ ℝ. The function f is smooth in ω.

*Proof.* Factors (−iω)^{M′} and the powers of 1+|ω| in |·|\_k are produced by T-derivatives of G, factors iτ♮ from ∂_ω are bounded. By the Cauchy–Schwarz inequality in time the L²_X-parts of (6.3) are bounded by the L²(dt̃∗dX dσ)-norms on 0 ≤ t̃∗ ≤ 1 of
T^{M″}D^{j}∇̊^{k″}∂_X^aG, a ≤ 1, which contain at most two ∂_X-derivatives of φ; use Lemma 7.1 and (3.5) (D and ∂_X at fixed τ♮ and at fixed t̃∗ differ by smooth multiples of T). The suprema follow from sup_X|F| ≤ ∫₀¹(|F|+|∂_XF|)dX. ∎

**7.3. Representation.** **Proposition 7.3.** With ψ := R(ω)f, for all τ♮ ∈ ℝ and x ∈ (0,∞)

    χφ(τ♮,x,·) = (1/2π)∫_ℝ e^{−iωτ♮}ψ(ω,x,·)dω,   (7.2)

where the integral converges absolutely in every H^k(S²).

*Proof.* Let η_n be as in Lemma 5.3 and G_n = η_n(x)G, f_n = η_nf. G_n is smooth with compact support in (t,x,θ). The source of the equation for u that corresponds to G_n through (3.4) has the transform 𝒫f_n. By (I2) and Lemma 5.1 the forward solution φ_n of
𝔓φ_n = G_n is given by (7.2) with ψ_n := R(ω)f_n. On the support of G, t = t̃∗−g(x)−T♮(x) ≥ −C−T♮(x), which tends to +∞ as x → 0 and as x → ∞. Hence for every t₁ there is n₁ with G_n = G on {t ≤ t₁} for n ≥ n₁. The function χφ (extended by 0 to t̃∗ ≤ ¼) is smooth, vanishes for t < inf_x(¼−g−T♮), which is
finite, and solves 𝔓(χφ) = G. By the uniqueness in (I2), χφ = φ_n on {t ≤ t₁} for n ≥ n₁. So at a fixed point, χφ = φ_n for all large n.

It remains to pass to the limit in the integral, for fixed x. By Prop. 5.2 with β = 0, |ψ_n(ω,x)|\_k ≤ C_x(1+|ω|)^CΛ³κ̂^{−1/2}[f_n]^0_{0,k+K₀}, where κ̂ belongs to the end with σ = 1, and [η_nf]^0_{0,k′} ≤ C[f]^0_{0,k′} uniformly in n, because ∫|η_n′|dz ≤ C at each end. By Lemma 7.2 this is at most
C(1+|ω|)^{−2}Λ³κ̂^{−1/2}, an integrable function of ω. For each ω ∉ {0,m/2}, ψ_n(ω,x) → ψ(ω,x): every level converges by Lemma 5.3, and the tail Σ_{ℓ>ℓ₁} is small uniformly in n by the same bound with k+1. By dominated convergence (7.2) follows. ∎

---

## 8. Pointwise decay

**Lemma 8.1.** Let F be a C² function of h ∈ (−2δ₀,2δ₀)∖{0} with values in a Banach space, F = 0 for |h| near 2δ₀, and |(h∂_h)^iF| ≤ A(|h|+z)^e(1+log(1/|h|))^p for i ≤ 2, where 0 < z ≤ 1 and e ∈ (−1,1) or e = −3/2. Then for τ ≥ 2, with L = log(2+τ), the norm of ∫e^{−ihτ}F(h)dh is at most

    CAL^pτ^{−1}(z+τ^{−1})^e if e > −1;  if e = −3/2: CAL^pτ^{−1}z^{−3/2} for z ≥ τ^{−1}, and CA(L+log(1/z))^pz^{−1/2} for z ≤ τ^{−1}.

*Proof.* The part |h| ≤ 1/τ is estimated by the absolute value: ∫₀^{1/τ}(h+z)^e(1+log(1/h))^pdh is at most CL^pτ^{−1}z^e if z ≥ 1/τ; at most CL^pτ^{−1−e} if z ≤ 1/τ, e > −1; and at most C(L+log(1/z))^pz^{−1/2} if z ≤ 1/τ, e = −3/2 (split at h = z). In |h| ≥ 1/τ integrate by parts twice. The boundary terms at |h| = 1/τ are at most
τ^{−1}|F|+τ^{−2}|F′| ≤ CAL^pτ^{−1}(τ^{−1}+z)^e, and the integral is at most CAL^pτ^{−2}∫_{1/τ}^{1}h^{−2}(h+z)^edh. If z ≥ 1/τ this is ≤ CAL^pτ^{−1}z^e (for e > 0 use (h+z)^e ≤ h^e+z^e, e < 1 and τ^{−e} ≤ z^e). If z ≤ 1/τ it is ≤ CAL^pτ^{−1−e}, which for e = −3/2 is
CAL^pτ^{1/2} ≤ CAL^pz^{−1/2}. ∎

**Proposition 8.2.** For all J, k there are K₁, p, C such that the following holds for τ ≥ 1. Let d₀ = (𝔻^{K₁}[Ψ_s]\(0))^{1/2}, L = log(2+τ), W = T^iD^jφ_s with i+j ≤ J, evaluated at t̃∗ = τ, and ‖·‖ the norm of H^k(S²). Let n_m = 0 if m = 0, n_m = 1 if m ≠ 0. At an end e, 0 ≤ z = z_e ≤ 1 (0 < z ≤ 1 for e = I):

- if σ_e = 1:  ‖W‖ ≤ Cd₀L^pτ^{−1}((z+τ^{−1})^{1/2}+n_m),  ‖∂_zW‖ ≤ Cd₀L^pτ^{−1}(z+τ^{−1})^{−1/2};   (8.1)
- if σ_e = −1, with 𝒦_H = K and 𝒦_I = T:  ‖𝒦_eW‖ ≤ Cd₀L^pτ^{−1}(z+τ^{−1})^{−1/2},   (8.2)
  ‖W‖ ≤ Cd₀L^pτ^{−1}z^{−3/2} for z ≥ τ^{−1},  ‖W‖ ≤ Cd₀(L+log(1/z))^pz^{−1/2} for z ≤ τ^{−1},  ‖W‖ ≤ Cd₀L^pτ^{1/2} for all z.   (8.3)

*Proof.* For bounded τ all bounds follow from Lemma 7.1 and sup_X|F| ≤ ∫(|F|+|∂_XF|)dX. Let τ be large; then χ = 1, and τ♮ = τ−g(x) ≥ τ/2, so we may work with τ♮, and with ∂_z at fixed τ♮ because ∂_z|\_{t̃∗} = ∂_z|\_{τ♮} − g′T. It is enough to consider 0 < z ≤ 1; for e = H the case z = 0 follows by continuity.

Let 1 = ρ₀(ω)+Σ_{ω_∗}ρ_{ω_∗}(ω) with ρ_{ω_∗} ∈ C_c^∞(|ω−ω_∗| < 2δ₀), equal to 1 for |ω−ω_∗| ≤ δ₀. By Prop. 7.3,

    T^iD^jφ = (1/2π)∫e^{−iωτ♮}(−iω)^iD^jψ dω = (1/2π)∫e^{−iωτ♮}(−iω)^i{ρ₀D^jψ + Σ_{ω_∗}ρ_{ω_∗}(D^jψ₁+Σ_eD^jχ^e ψ°_e)}dω;

differentiation under the integral, also with ∂\_z, is allowed for z > 0 by Props. 6.4 and 6.5 with i = 0 and Lemma 7.2. The first term: integrate by parts three times; Prop. 6.5 and Lemma 7.2 give the bound Cd₀τ^{−3}, also for ∂\_z of it. The terms with ψ°\_e: ψ°\_e = Γ^{−1}f(ω,e) is C³ on the whole
interval |ω−ω_∗| < 2δ₀, including ω_∗, so they are O(d₀τ^{−3}), also after ∂_z.

The terms with ψ₁: let e be the end under consideration. If e is not critical at ω_∗, then (6.6) gives the hypotheses of Lemma 8.1 with exponent 0 for F = ρ_{ω_∗}(−iω)^iD^jψ₁ and also for ∂\_zF, with A = Cd₀, p = 12; the contribution is at most Cd₀L^pτ^{−1}. This occurs only if m ≠ 0. If e is critical at ω_∗, then |κ_e| ≍ |h|, q ≍ |h|+z,
and (6.6) gives the hypotheses for F with the exponent ε_e and for ∂_zF with the exponent ε_e−1 (h∂_h commutes with ∂_z). For σ_e = 1 this is ½ and −½, which gives (8.1). For σ_e = −1 it is −3/2 for F, which gives the first two bounds in (8.3). Moreover 𝒦_e acts on e^{−iωτ♮} as −ih [K = T+½Z ↦ −iω+im/2 = −i(ω−m/2); T ↦ −iω], and
hF satisfies the hypotheses with the exponent −½, because |h| ≤ q. This gives (8.2); for the non-critical threshold and for ρ₀, 𝒦_e is a bounded multiplier. Finally, at fixed x, ∂_τ(e^{imτ/2}W) = e^{imτ/2}KW if e = H, and ∂_τW = TW if e = I, so
‖W(τ)‖ ≤ ‖W(1)‖+∫₁^τ‖𝒦_eW‖dτ′ ≤ Cd₀(1+∫₁^τL^pτ′^{−1/2}dτ′), which is the last bound in (8.3). ∎

---

## 9. Energies. Proof of Theorem A except (1.4) for m ≠ 0

In this section and in Sections 11, 12, ϰ := r−i cosθ.

**9.1. An algebra of operators.** Let 𝒜_j be the set of finite sums of products of at most j of the operators T, Z, D, ∇̊ with coefficients that are smooth on [0,1]\_X×S² (and independent of t̃∗, φ̃∗). Near each end D = ±z∂_z. Then

    𝒜_iz ⊂ z𝒜_i,  𝒜_i∂_z ⊂ ∂_z𝒜_i+𝒜_i,  T𝒜_i = 𝒜_iT, K𝒜_i = 𝒜_iK.   (9.1)

(For the second: D∂_z = ∂_zD−∂_z, and q∂_z = ∂_zq−(∂_zq).) For W = AΨ_s with A ∈ 𝒜_J, or with φ_s in place of Ψ_s, the bounds of Prop. 8.2 hold: 𝒜_J is invariant under the change (3.5), its elements are combinations of ∇̊^kT^iD^j with smooth coefficients, and ∂_z of a smooth coefficient is smooth.

**9.2. Frame components.** Let ς be a horizontal tensor and denote its components with respect to m_c = e₁+ie₂ and its conjugate. The connection acts on them as ∇̸_X = X+iw γ(X), w the spin weight, with γ(e₄) = 0, γ(e₃) = 2cosθ/Σ (`check_D_frame.py`), and

    e₁+ie₂ = ϰ̄^{−1}(∂_θ+(i/sinθ)Z+i sinθ T),   so ∇̸_{e₁±ie₂} = r^{−1}·(element of 𝒜₁).   (9.2)

By `check_D_frame.py`, in the coordinates (t̃∗,r,θ,φ̃∗):

    near H⁺ (x ≤ 1):  Σe₄ = 4K+x(4+x)T+xD,  e₃ = T−∂_x;   (9.3)

    near infinity (z = 1/x ≤ 1/3):  Σe₄ = −∂_z+(r²+4r−3)r^{−2}T+Z,  e₃ = q(z)T+z²∂_z+z²Z, q = (2r⁴+r²−4r+3)/(r²(r−1)²) smooth.   (9.4)

Therefore, acting on components:

    near H⁺: ∇̸ ∈ 𝒜₁, ∇̸₄ ∈ 4Σ^{−1}K+x𝒜₁, ∇̸₃ ∈ −∂_x+𝒜₁, (1−1/r)∇̸₃ ∈ 𝒜₁;   (9.5)
    near infinity: ∇̸ ∈ z𝒜₁, ∇̸₄ ∈ z𝒜₁, Σ∇̸₄ ∈ −∂_z+𝒜₁, ∇̸₃ ∈ qT+z𝒜₁.

For the transformed components use trχ = 2rΔ/Σ², (ε̸·χ) = 2Δcosθ/Σ², ω̂ = 2x(r+cos²θ)/Σ² (from (2.19) at a = M = 1), χ̂ = 0. With 𝔗̲(ς) = r𝔗̲(r^{−1}ς), as explained in `target.md`,

    𝔗̲(ς) = ½Σ(∇̸₄−e₄(r)/r+½trχ+½(ε̸·χ)⋆+ω̂)ς,  Σ(½trχ−e₄(r)/r) = −Δcos²θ/(rΣ).

So  near H⁺: 𝔗̲ ∈ 2K+x𝒜₁;  near infinity: 𝔗̲ ∈ −½∂_z+𝒜₁;  near H⁺: 𝔗 = ½Σ(∇̸₃+χ̲^{♯₂}·) ∈ −½Σ∂_x+𝒜₁.   (9.6)

(For commuted tensors of higher rank the contraction with χ may be taken in any slot; this changes only elements of x²𝒜₀ near H⁺ and of 𝒜₀ near infinity.) Finally, by (1.1), near infinity r²α has the components z·(smooth)·Ψ₊, and in all other cases the components of r²α, rᾱ are (smooth)·Ψ_±.

**Lemma 9.1.** Let J ≥ 0. The integrand of E^{J+1}[U], including the volume factor (dr = dx at H⁺, dr = z^{−2}dz at infinity), is bounded on U_e by C times the sum over finitely many A ∈ 𝒜_{J+2}, A′ ∈ 𝒜_{J+1} of

    |AΨ_s|²+|∂_zA′Ψ_s|²  if σ_e = 1 (r²α at H⁺, rᾱ at infinity);   z²|AΨ_s|²+|𝒦_eA′Ψ_s|²  if σ_e = −1 (rᾱ at H⁺, r²α at infinity).

*Proof.* Let ς = ((1−1/r)∇̸₃)^{J₁}∇̸₄^{J₂}∇̸^{J₃}U with J₁+J₂+J₃ ≤ J. We go through the terms of E¹[ς] as listed in `target.md`, using (9.1), (9.5), (9.6). In the region ½ ≤ x ≤ 3 everything is bounded by |𝒜_{J+2}Ψ|². "a ≲ b" means that the components of a are in the set b.

*r²α at H⁺.* ς ≲ 𝒜_JΨ. ∇̸²ς, ∇̸∇̸₄ς, ∇̸₄²ς ≲ 𝒜_{J+2}Ψ. ∇̸₄∇̸₃ς, ∇̸∇̸₃ς ≲ 𝒜₁(−∂\_x+𝒜₁)𝒜_JΨ ≲ ∂\_x𝒜_{J+1}Ψ+𝒜_{J+2}Ψ. √Δ∇̸₃²ς = x∇̸₃²ς ≲ 𝒜₁∇̸₃ς, the same. ∇̸₃ς, ∇̸₄ς, ∇̸ς, ς are covered.

*rᾱ at H⁺.* ς ≲ 𝒜_JΨ. The first line of E¹[rᾱ] has the weight Δ = x² (up to smooth factors) and the terms ∇̸²ς, x∇̸₃∇̸ς, x²∇̸₃²ς ≲ 𝒜_{J+2}Ψ. By (9.6), 𝔗̲ς ≲ K𝒜_JΨ+x𝒜_{J+1}Ψ. Hence ∇̸₄𝔗̲ς, x∇̸₃𝔗̲ς, ∇̸𝔗̲ς, 𝔗̲ς ≲ K𝒜_{J+1}Ψ+x𝒜_{J+2}Ψ. The last line has the terms
x·x∇̸₃ς, x∇̸ς, xς ≲ x𝒜_{J+1}Ψ.

*r²α at infinity.* ς ≲ z𝒜_JΨ. Multiply each term by the weight and by z^{−1} (square root of the volume factor). ∇̸²ς, ∇̸∇̸₄ς, ∇̸₄²ς ≲ z³𝒜_{J+2}Ψ, times z^{−1}: z²𝒜_{J+2}Ψ. ∇̸₃ς ≲ zT𝒜_JΨ+z²𝒜_{J+1}Ψ; so r∇̸₄∇̸₃ς, r∇̸∇̸₃ς, ∇̸₃²ς, ∇̸₃ς ≲ zT𝒜_{J+1}Ψ+z²𝒜_{J+2}Ψ,
times z^{−1}: T𝒜_{J+1}Ψ+z𝒜_{J+2}Ψ. ∇̸₄ς, ∇̸ς, r^{−1}ς ≲ z²𝒜_{J+1}Ψ, times z^{−1}: z𝒜_{J+1}Ψ.

*rᾱ at infinity.* ς ≲ 𝒜_JΨ. ∇̸²ς ≲ z²𝒜_{J+2}Ψ; ∇̸₃∇̸ς ≲ z𝒜_{J+2}Ψ; r^{−1}∇̸₃²ς ≲ z𝒜_{J+2}Ψ [the weight in E¹ is (Δ/r²)r^{−6}(r−1)⁴ ≍ r^{−2}]. 𝔗̲ς ≲ ∂\_z𝒜_JΨ+𝒜_{J+1}Ψ by (9.6) and (9.1), so ∇̸₄𝔗̲ς, r^{−1}∇̸₃𝔗̲ς, ∇̸𝔗̲ς, r^{−1}𝔗̲ς ≲ z(∂\_z𝒜_{J+1}Ψ+𝒜_{J+2}Ψ). The last line: r^{−1}∇̸₃ς, ∇̸ς, r^{−1}ς ≲
z𝒜_{J+1}Ψ [the first weight is r^{−6}(r−1)²Δ ≍ r^{−2}]. Multiplication by z^{−1} gives the claim. ∎

**9.3. Proof of (1.3).** For τ ≤ 2, all quantities in Lemma 9.1 are bounded by 𝔻^{J+3}[Ψ_s]\(τ), so (1.3) follows from Lemma 7.1. Let τ ≥ 2 and δ = 1/τ, d₀² = 𝔻^{K₁}[Ψ_s]\(0) with a suitable K₁. If σ_e = 1, (8.1) gives

    ∫₀¹(‖AΨ‖²+‖∂_zA′Ψ‖²)dz ≤ Cd₀²L^{2p}τ^{−2}∫₀¹(1+(z+δ)^{−1})dz ≤ Cd₀²L^{2p+1}τ^{−2}.

If σ_e = −1, (8.2) and (8.3) give

    ∫₀¹(z²‖AΨ‖²+‖𝒦_eA′Ψ‖²)dz ≤ Cd₀²{τ^{−2}L^{2p}∫_δ¹z²z^{−3}dz + ∫₀^δz²(L+log(1/z))^{2p}z^{−1}dz + τ^{−2}L^{2p}∫₀¹(z+δ)^{−1}dz} ≤ Cd₀²L^{2p+1}τ^{−2}.

The region ½ ≤ x ≤ 3 is contained in both. By Lemma 9.1 this is (1.3), after adding the two scalars of the complex form. ∎

**9.4. Proof of (1.5), (1.6), the pointwise bound, and Theorem B(a).** On H⁺, z = 0. By (9.5), (9.6) the components of 𝔗(r²α) and ∇̸𝔗(r²α) are in ∂_x𝒜₁Ψ₊+𝒜₂Ψ₊, which by (8.1) is at most Cd₀L^pτ^{−1/2} in L²(S²); this is (1.5). The components of 𝔗̲(rᾱ), ∇̸𝔗̲(rᾱ) on H⁺ are in K𝒜₁Ψ₋, which by
(8.2) is at most Cd₀L^pτ^{−1/2}; this is (1.6). For (1.6′) use the Sobolev embedding H²(S²) ⊂ L^∞ and Prop. 8.2 with k = 2; let τ ≥ 1/δ, δ ≤ 1. On U_H∩{z ≥ δ}, (8.1) and (8.3) give C_δd₀L^pτ^{−1} for both components. On U_I, (8.1) gives Cd₀L^pτ^{−1} for Ψ₋ (σ_I = 1).
For Ψ₊ (σ_I = −1), |r²α| ≤ Cz|Ψ₊| by (1.1), and (8.3) gives Cd₀L^pτ^{−1}z^{−1/2} for z ≥ τ^{−1} and Cd₀L^pzτ^{1/2} ≤ Cd₀L^pτ^{−1/2} for z ≤ τ^{−1}; this is (1.6′). Theorem B(a) for m = 0 is (8.1) at z = 0. For bounded τ use Lemma 7.1, as in the first sentence of the proof of Prop. 8.2. ∎

**9.5. Proof of (1.4) for m = 0.** The integrand of E_{H⁺}[r²α] is bounded by ‖𝒜₁Ψ₊‖² at z = 0, by (9.5). For m = 0, (8.1) with n_m = 0 gives ≤ Cd₀²L_τ^{2p}τ^{−3}, and ∫_τ^∞L^{2p}τ′^{−3}dτ′ ≤ CL_τ^{2p}τ^{−2}. For bounded τ use Lemma 7.1. ∎

For m ≠ 0, (8.1) contains the term n_m = 1, and this argument would only give (1.4) with (1+τ)^{−1} and Theorem B(a) with (1+τ)^{−1}. The term comes from the threshold ω = 0, which is not critical at H⁺. Section 10 removes it at z = 0.

---

## 10. α on the horizon and the horizon flux for m ≠ 0

Here m ≠ 0, s = +1. By 9.5 and Prop. 8.2 only the contribution of the threshold ω = 0 to φ at H⁺ has to be improved. Let 0 < |ω| < 2δ₀ (< 1/1024) and X₀ := 1/|ω|. The end H is not critical (κ_H ≍ −m, σ_H = 1), and I is critical with σ_I = −1, ε_I = −3/2,
|𝒫_I| = x^{−3/2}. On U_I = {x ≥ 1}, q = q_I ≍ 1/min(x,X₀).

**Proposition 10.1.** Let β ∈ {0, −7/6} and [f]\_{J,k} := [f]^{(β_H,β_I)}\_{J,k} with β_H = 0, β_I = β. There are K₀, p, C such that ψ = R(ω)f satisfies for j ≤ J

    |D^jψ|_k+q|∂_zD^jψ|_k ≤ CΛ^p q^{min(β,−1/6)}[f]_{J,k+K₀} on U_I,   |D^jψ|_k+|∂_zD^jψ|_k ≤ CΛ^p[f]_{J,k+K₀} on U_H.   (10.1)

*Proof.* As for Prop. 5.2 it suffices to treat one level, with losses N^C. Use u and g₁ from (5.1), and (I3) instead of (I1). Let ρ(x) be the point of [64, X₀/16] closest to x. Then e^{−(4/3)d_ω(y,y′)} = (min(ρ,ρ′)/max(ρ,ρ′))^{4/3}, and w³ ≤ CN^CΛ³. For x ≥ 1, ρ ≍ r₀ := min(x,X₀) ≍ 1/q;
for x ≤ 1, ρ = 64. On U_I, |𝒫||f_ℓ| ≤ CF_ℓx^{−3/2}min(x,X₀)^{−β}. For 1 ≤ x ≤ X₀ the contribution of the sources in x′ ≥ 1, without the commutator term in g₁, is therefore at most CN^CΛ^pF_ℓ times

    x^{−4/3}∫₁^x x′^{−1/6−β}dx′/x′ + x^{4/3}∫_x^{X₀}x′^{−17/6−β}dx′/x′ + x^{4/3}X₀^{−4/3−β}∫_{X₀}^∞x′^{−3/2}dx′/x′ ≤ C(x^{−4/3}+x^{−3/2−β}),

as −17/6−β < 0, and −1/6−β is −1/6 or 1. For x ≥ X₀ the same bound holds with x replaced by X₀. The commutator term at the end I is a source at x′ ≍ T_NX₀ of size C|𝒫_I(z_∗)|V_I ≤ CX₀^{−3/2−β}F_ℓ and contributes at most C(r₀/X₀)^{4/3}X₀^{−3/2−β}F_ℓ ≤ Cr₀^{−3/2−β}F_ℓ. The sources in x′ ≤ 1 have
∫w³|g₁| ≤ CN^CΛ^pF_ℓ, as in the proof of Prop. 5.2 with κ̂_H ≍ 1, and contribute at most Cr₀^{−4/3} times this. For x ≤ 1 one has ρ = 64, so the contributions are those of the display at x = 1, and that of x′ ≤ 1 is at most CN^CΛ^pF_ℓ. Altogether, in the core,

    |u|+|∂_yu| ≤ CN^CΛ^p(r₀^{−4/3}+r₀^{−3/2−β})F_ℓ for x ≥ 1,  |u|+|∂_yu| ≤ CN^CΛ^pF_ℓ for x ≤ 1.

For x ≥ 1, |ψ_ℓ| = x^{3/2}|u|, and x^{3/2} ≤ (T_Nr₀)^{3/2}, so |ψ_ℓ| ≤ CN^CΛ^p(r₀^{1/6}+r₀^{−β})F_ℓ. The derivatives, the arms and the region x ≤ 1 (where |𝒫|^{−1} ≍ x^{1/2} ≤ 1) are treated exactly as in the proof of Prop. 5.2. ∎

**A second vector field.** Let ϖ(t) be smooth, 0 for t ≤ 1 and 1 for t ≥ 2, and on 0 < |ω| < 2δ₀

    𝒮 := ∂_ω + ϖ_H(x)(2/(2ω−m))D_H + ω^{−1}ϖ(|ω|x)D_I.   (10.2)

So 𝒮 = ∂_ω for 1 ≤ x ≤ X₀; the correction at infinity starts only at x = X₀, where it is not larger than ∂_ωL.

**Lemma 10.2.** [𝒮,L] = Σ_{i≤2}A_iD^i, where all D^jA_i and ∂_zD^jA_i are bounded on U_H, and |D^jA_i| ≤ Cq^{−1}, |∂_zD^jA_i| ≤ Cq^{−2} on U_I. Near the ends A₂ = 0.

*Proof.* On U_H this is (6.2) with h = 1, and the A_i are smooth functions of (ω,x,θ) on x ∈ [0,1], because κ_H stays away from 0 (Lemma 6.1). For 1 ≤ x ≤ 3, 𝒮 = ∂_ω and the coefficients of ∂_ωL are bounded. For x ≥ 3, z = 1/x, D = D_I, use ∂_z = z^{−1}D, [D,L] = 2iωz^{−1}D+Dc (C3), and [ϖ,L] = −2(Dϖ)D−D²ϖ−2bDϖ+2iωz^{−1}Dϖ. This gives, with ϖ = ϖ(|ω|x),

    A₂ = −2ω^{−1}Dϖ,  A₁ = −4i−2iz^{−1}(1−ϖ)+2iz^{−1}Dϖ−ω^{−1}(D²ϖ+2bDϖ),  A₀ = ∂_ωc+ω^{−1}ϖDc.

Dϖ is supported in X₀ ≤ x ≤ 2X₀, where q ≍ |ω|; 1−ϖ in x ≤ 2X₀, where z^{−1} ≤ 3/q; and Dc = O(z), z ≤ |ω| on supp ϖ. So |D^jA_i| ≤ Cq^{−1}. For x ≤ 2X₀, ∂_z = z^{−1}D and z^{−1} ≤ 3/q give the bound for ∂_zD^jA_i. For x ≥ 2X₀, A₁ = −4i, A₂ = 0 and |∂_zD^jA₀| ≤ C|ω|^{−1}. ∎

**Proposition 10.3.** Let f be the source (7.1), ψ = R(ω)f, 0 < |ω| < 2δ₀, and d₀ as in Prop. 8.2. For all J, k there are K₁, p, C with, for j ≤ J,

    |D^j∂_ωψ|_k+|∂_zD^j∂_ωψ|_k ≤ CΛ^pd₀ on U_H;  |D^j∂_ωψ|_k ≤ CΛ^px^{7/6}d₀ for 1 ≤ x ≤ X₀.   (10.3)

*Proof.* By Prop. 10.1 with β = 0, |D^jψ|\_k+q|∂_zD^jψ|\_k ≤ CΛ^pq^{−1/6}d₀ on U_I, and ≤ CΛ^pd₀ on U_H (with q = 1). Lemma 6.2 holds for 𝒮 with the same proof, because near each end 𝒮 has the form (6.1) with h = 1. [The cut-off ϖ(|ω|x) depends on ω, which does no harm: Lemma 6.2 is a statement at a fixed ω; where ϖ = 1 the flow is x_η = xω/ω_η,
so |ω|x is constant along it and the region |ω|x ≥ 2 is invariant; and the transition zone 1 ≤ |ω|x ≤ 2 is a compact x-set for ω in a compact set.] So 𝒮ψ = R(ω)(𝒮f−[𝒮,L]ψ). We bound the source in the norm of Prop. 10.1 with β = −7/6.
By Lemma 10.2, on U_I, |D^j[𝒮,L]ψ|\_k ≤ CΛ^pq^{−7/6}d₀ and ∫₀^{|ω|}|∂_zD^j[𝒮,L]ψ|\_kdz ≤ CΛ^p|ω|·|ω|^{−2−1/6}d₀; on U_H everything is bounded by CΛ^pd₀. Next, ∂_ωf is bounded in ‖·‖\_{J,k} by Cd₀. On supp ϖ, z ≤ |ω|, and as (D^{j+1}f)(ω,I) = 0, |D^{j+1}f|\_k ≤ z^{1/2}Cd₀;
so |D^j(ω^{−1}ϖDf)|\_k ≤ C|ω|^{−1/2}d₀, and likewise ∫₀^{|ω|}|∂_zD^j(ω^{−1}ϖDf)|\_kdz ≤ C|ω|^{−1/2}d₀. Hence [𝒮f−[𝒮,L]ψ]\_{J,k} ≤ CΛ^pd₀ with β = −7/6. Prop. 10.1 gives |D^j𝒮ψ|\_k+|∂_zD^j𝒮ψ|\_k ≤ CΛ^{p′}d₀ on U_H and |D^j𝒮ψ|\_k ≤ CΛ^{p′}q^{−7/6}d₀ on U_I. On U_H
subtract ϖ_Hv_HD_Hψ, and on 1 ≤ x ≤ X₀ note 𝒮 = ∂_ω. ∎

**Lemma 10.4 (no jump at ω = 0).** For x ∈ [0,1] the limits of D^jψ(ω,x) as ω → 0+ and ω → 0− exist, uniformly in x, and are equal.

*Proof.* Λ^p is integrable at ω = 0, so by (10.3) the limits ψ_±(x) := lim_{ω→0±}ψ(ω,x) exist, with all D^j, uniformly on [0,1] together with ∂\_zD^jψ, and locally uniformly on (0,∞). They solve L(0)ψ_± = f(0,·), and are C¹ up to x = 0. For x ≥ 1 let ω₁ = ±min(δ₀,1/x). By Prop. 10.1 and (10.3)

    |ψ_±(x)|_k ≤ |ψ(ω₁,x)|_k+∫₀^{|ω₁|}|∂_ωψ|_kdω ≤ C(1+log x)^p(x^{1/6}+x^{7/6}·x^{−1})d₀.

So δ := ψ₊−ψ₋ solves L(0)δ = 0, is C¹ up to x = 0, and |δ(x)|\_k ≤ C(1+log x)^px^{1/6}. At ω = 0, A(0) = A₀. For the level ℓ the equation at H⁺ is, by (3.1) with σ = 1, κ = −m, κ′ = 0,

    x²Φ″+2imΦ′−ℓ(ℓ+1)Φ = 0  (in the gauge 𝒫_H = x^{−1/2}e^{−im/x}).

It has the polynomial solution Φ = Σ_{n=0}^{ℓ+1}a_nx^n, a₀ = 1, 2im(n+1)a_{n+1} = (ℓ(ℓ+1)−n(n−1))a_n; indeed the factor vanishes for n = ℓ+1 and is positive for n ≤ ℓ, so a_{ℓ+1} ≠ 0. By Lemma 4.1, 𝒫δ_ℓ = a𝒫_HΦ with a constant a. For x ≥ 3 the global gauge at ω = 0 has |𝒫| = x^{−3/2}, so
|δ_ℓ| = |a|x|Φ| ≍ |a|x^{ℓ+2} as x → ∞. The bound on δ forces a = 0. ∎

**Proof of (1.4) and of Theorem B(a) for m ≠ 0.** Let i+j ≤ 2, x ∈ (0,1], ρ = ρ_{ω_∗} for ω_∗ = 0, and F(ω) := ρ(ω)(−iω)^iD^jψ(ω,x) ∈ H^k(S²). [ψ needs no subtraction at ω = 0, since the critical end I has σ_I = −1.]
All bounds below are uniform in x. By Prop. 10.3 (for ∂_ωψ), Prop. 10.1 with β = 0 (for ψ itself) and Lemma 10.4, F is absolutely continuous on ℝ and |F′| ≤ CΛ^pd₀. By (6.6) at the non-critical end H,
|(ω∂_ω)³F| ≤ CΛ^pd₀. So the function ω∂_ωF is of size |ω|Λ^pd₀, and its second derivative with respect to log|ω| is of size Λ^pd₀; interpolation on intervals of unit length in log|ω| gives |(ω∂_ω)²F| ≤ C|ω|^{1/2}Λ^pd₀, hence
|F″| ≤ C|ω|^{−3/2}Λ^pd₀. Integrate by parts once on ℝ, which is allowed as F has no jump at ω = 0, and then once more on |ω| ≥ 1/τ: for τ ≥ 2

    |∫e^{−iωτ}F dω| = τ^{−1}|∫e^{−iωτ}F′dω| ≤ τ^{−1}{∫_{|ω|≤1/τ}|F′|dω+Cτ^{−1}sup_{|ω|=1/τ}|F′|+τ^{−1}∫_{|ω|≥1/τ}|F″|dω} ≤ Cd₀L_τ^pτ^{−3/2}.   (10.4)

By the proof of Prop. 8.2 the other contributions to W = T^iD^jφ at the point x are at most Cd₀L^pτ^{−1}(x+τ^{−1})^{1/2} (the threshold m/2, which is critical at H⁺) and Cd₀τ^{−3} (the part away from the thresholds). Let x → 0; W is continuous up to x = 0. So

    ‖T^iD^jφ‖_{H^k(S²)} ≤ Cd₀L_τ^pτ^{−3/2} on S²_{τ,r₊}, for large τ,   (10.5)

where τ♮ = t̃∗+const on H⁺ was used. For bounded τ use Lemma 7.1. With i = j = 0 this is Theorem B(a). The integrand of E_{H⁺}[r²α] is bounded by the squares of such norms (9.5), and ∫\_τ^∞L_{τ′}^{2p}τ′^{−3}dτ′ ≤ CL_τ^{2p}τ^{−2}. This proves (1.4), and with it Theorem A. ∎

---

## 11. Growth of ᾱ on H⁺ for m ≠ 0. Proof of Theorem B(b)

The upper bound is (8.3) at z = 0 with (1.1). For the lower bound let s = −1. It is enough to treat m > 0: for m < 0 apply the result to the complex conjugate field, which has the azimuthal number −m and the same
norm ‖rᾱ‖. So let m > 0. Put d := 2ω−m, ω_∗ = m/2.

**11.1. The principal level.** Let ℓ₀ = m, λ_∗ := λ_{ℓ₀}(ω_∗), S_∗ := S_{ℓ₀}(ω_∗); λ_∗ is the lowest eigenvalue of A(ω_∗) = A₀+(m²/4)sin²θ−m cosθ−m².
Then ν² := m²−λ_∗ satisfies

    1/10 ≤ ν² < m² for m = 1,  (0.59 m)² ≤ ν² < m² for m ≥ 2.   (11.1)

*Proof.* A(ω_∗) ≥ (m+½)²−m−m² = ¼, so ν² < m². Use the lowest spin-weighted harmonic Y (ℓ = m, spin −1; |Y|² is a multiple of
(1−cosθ)^{m−1}(1+cosθ)^{m+1}) as a trial function: ⟨A₀⟩ = (m+½)², ⟨cosθ⟩ = 1/(m+1), so
−ν² ≤ m²+m+¼+(m²/4)(1−⟨cos²θ⟩)−m/(m+1)−2m² = −¾m²+m+¼−m/(m+1)−(m²/4)⟨cos²θ⟩. For m = 1, ⟨cos²θ⟩ = 2/5 and the right side is −1/10. For m ≥ 2 drop the
last term: ν²/m² ≥ ¾−1/(m+1)−1/(4m²) ≥ 0.354. ∎ (Numerically ν = 0.3839, 1.3361, 2.1980 for m = 1, 2, 3.)

**11.2. The transform on H⁺ near synchronism.** Let f be the source (7.1), ψ = R(ω)f, and d₀ as in Prop. 8.2.
Let 0 < |d| ≤ 4δ₀, where δ₀ is decreased, if necessary, so that Lemmas B1–B4 of PC-980 apply (Sections 6 to 8 hold for every smaller δ₀); for d < 0 put arg d = π. Let H_L, H_R be the radiating solutions at H⁺ and at infinity for the level ℓ₀, normalized as in PC-980, Lemma B2:
H_L ~ t^{s−1/2}e^{i(t+2ω log t−ωd/t)} as |t| → ∞, t = d/x (arg t = arg d), and similarly H_R with t = ωx and with −s in place of s. Comparing with 𝒫_H = x^{½−s−2iω}e^{id/x} gives
H_L = d^{s−½+2iω}𝒫_HΦ with Φ from Lemma 4.1, Φ(0) = 1.

λ_{ℓ₀}(ω) is a simple eigenvalue of an analytic family, so λ_{ℓ₀} and S_{ℓ₀}, taken with ⟨S_∗,S_{ℓ₀}(ω)⟩ > 0, are C¹ in ω. Let f_{ℓ₀} = ⟨S_{ℓ₀}(ω),f⟩ and use (5.1) for ψ_{ℓ₀} = R_{ℓ₀}(ω)f_{ℓ₀}.
In (5.1) the cut-off χ_I can be replaced by any smooth function of z = z_I that is 1 near z = 0 and vanishes for z ≥ z₃: the formula still gives the solution that is C¹ up to both ends. I take a
function that does not depend on ω, is 1 for z ≤ z₄/2 and 0 for z ≥ z₄, where z₄ > 0 is fixed and 2z₄ ≤ z₃ for all these ω. Let u_I = 𝒫_Iψ_I and u_H = 𝒫_Hψ_H be as in (5.1), so ψ_I and ψ_H vanish at z = 0, and put

    g := (1−χ_I)𝒫f_{ℓ₀} − [∂_y²,χ_I]u_I.  Then g₁ = (1−χ_H)g − [∂_y²,χ_H]u_H in (5.1).

As κ_I = ω, g(ω,·) is also defined for ω = ω_∗. It vanishes for x ≥ X₁ := 2/z₄ and equals 𝒫_Hf_{ℓ₀} for x ≤ 1. To the left of supp g₁ the last term in (5.1) is H_LWr^{−1}∫H_Rg₁dy′. So for s = −1

    ψ_{ℓ₀}(ω,x=0) = d^{−3/2+2iω}Wr(ω)^{−1}∫H_R(ω,y)g₁(ω,y)dy.   (11.2)

Let

    I₀ := ∫H_R(ω_∗,y)g(ω_∗,y)dy,   W₀(t) := 2iν(A_LA_Re^{iνt}−B_LB_Re^{−iνt}),   𝔟 := B_LB_R/(A_LA_R),   (11.3)

with the constants A_e, B_e, e ∈ {L, R}, of PC-980, Part II §3 (with ζ = m/2, μ = iν): for s = −1, with k_L := im−1 and k_R := im+1,

    A_e = (−2i)^{½+iν−k_e}Γ(−2iν)/Γ(½−iν−k_e),   B_e = (−2i)^{½−iν−k_e}Γ(2iν)/Γ(½+iν−k_e),   H_R(ω_∗,y) = (−2i)^{−k_R}t^{−1/2}W_{k_R,iν}(−2it),   t = (m/2)e^y,

where W_{k,μ} is Whittaker's function and powers are taken with the principal argument. (I₀ does not depend on the cut-offs χ and χ_I, see the end of 11.3.) In PC-980 it is shown that, with ρ_ν := cosh(π(m−ν))/cosh(π(m+ν)) < 1,

    |𝔟|e^{2πν} = ρ_ν,   (11.4)

and Lemma B4(c) says Wr(ω) = W₀(log ω+log d)+O(|d|^{1/2}(1+|log|d||)), for both signs of d (its proof covers the closed upper half-disk). By (11.4), W₀ is
bounded with bounded derivative and |W₀| ≥ c > 0 on the strip 0 ≤ Im t ≤ π. Put

    𝒢(d) := d^{−3/2+im}/W₀(log(m/2)+log d).

**Lemma 11.1.** The integral I₀ converges absolutely, |I₀| ≤ Cd₀, and |∫H_R(ω,y)g₁(ω,y)dy−I₀| ≤ C|d|d₀ for 0 < |d| ≤ 4δ₀.

*Proof.* The level ℓ₀ is fixed, so N and T_N are bounded from above and below. At this level 𝔏_ωu = 0 is ∂\_y²u+𝒱u = 0 with 𝒱 = k²+2is∂\_yk−λ_{ℓ₀}(ω), k = ωx+2ω+d/x. At ω = ω_∗, k = m+mx/2. Hence

    |𝒱(ω,y)−𝒱(ω_∗,y)| ≤ C|d|/x  and  |𝒱(ω,y)−ν²| ≤ C(x+|d|/x)  for |d|/T_N ≤ x ≤ 1.   (11.2a)

If ∂\_y²v+𝒱(ω,·)v = F then E := (|∂\_yv|²+ν²|v|²)^{1/2} satisfies |∂\_yE| ≤ |𝒱−ν²|E/(2ν)+|F|. The integral of |𝒱−ν²|dy over |d|/T_N ≤ x ≤ 1 is bounded by a constant. So by Grönwall's lemma

    E(y) ≤ C(E(0)+∫_y^0|F|dy′)  for |d|/T_N ≤ e^y ≤ 1.   (11.2b)

*The functions H_R.* By Lemma B2(b) of PC-980 the values of H_R(ω,·) and ∂\_yH_R(ω,·) at x = 1/ω differ from those of H_R(ω_∗,·) and ∂\_yH_R(ω_∗,·) at x = 1/ω_∗ by at most C|d|, hence also from the values
of the latter at x = 1/ω. On compact subsets of 0 < x < ∞, 𝒱(ω,·)−𝒱(ω_∗,·) = O(|d|). So w := H_R(ω,·)−H_R(ω_∗,·) satisfies |w|+|∂\_yw| ≤ C|d| for 1 ≤ x ≤ X₁. By (11.2b) with F = 0,
|H_R(ω,·)|+|∂\_yH_R(ω,·)| ≤ C for |d|/T_N ≤ x ≤ X₁, and for ω = ω_∗ (where d = 0) this holds for 0 < x ≤ X₁. As ∂\_y²w+𝒱(ω,·)w = −(𝒱(ω,·)−𝒱(ω_∗,·))H_R(ω_∗,·), (11.2a) and (11.2b) give |w| ≤ C|d|/x for |d|/T_N ≤ x ≤ 1.

*The part x ≤ 1.* By Lemma 7.2, |f_{ℓ₀}| ≤ Cd₀ and |f_{ℓ₀}(ω,·)−f_{ℓ₀}(ω_∗,·)| ≤ C|d|d₀. Here g = 𝒫_Hf_{ℓ₀} with 𝒫_H = x^{3/2−2iω}e^{id/x}. So |g| ≤ Cx^{3/2}d₀ and |g(ω,·)−g(ω_∗,·)| ≤ C|d|x^{1/2}d₀.
This shows that I₀ converges absolutely at x = 0. For |d| ≤ x ≤ 1, H_Rg at ω and at ω_∗ differ by at most C|d|x^{1/2}d₀, and ∫₀¹x^{1/2}dx/x = 2. On x ≤ |d| the integrals of |H_R(ω_∗,·)g(ω_∗,·)| and of
|(1−χ_H)H_R(ω,·)g(ω,·)| are at most C|d|^{3/2}d₀, and χ_H = 0 for x ≥ |d|. The term with u_H has the same bound: it is supported in z_∗ ≤ x ≤ 2z_∗, z_∗ = |d|/T_N, where |u_H|+|∂\_yu_H| ≤ C|𝒫_H(z_∗)|d₀ ≤ C|d|^{3/2}d₀ (proof of Prop. 5.2, before (5.5)).

*The part 1 ≤ x ≤ X₁.* Here |g| ≤ Cd₀ by (4.1) and Lemma 7.2. It remains to show |g(ω,·)−g(ω_∗,·)| ≤ C|d|d₀. For the term with f_{ℓ₀} this is clear. For the term with u_I I use a dilation as in the proof of Lemma 6.2. Let
ϑ = ω/ω_∗ ∈ (½,2) and ψ̃(z) = ψ_I(ω,ϑz), 0 ≤ z ≤ z₄. As κ_I = ω, ψ̃ solves

    z²ψ̃″+(B(ω)z−2iω_∗)ψ̃′+c(ω,ϑz)ψ̃ = f_{ℓ₀}(ω,ϑz),  ψ̃(0) = 0.

So on [0,z₄] v = ψ̃−ψ_I(ω_∗,·) solves the equation of Lemma 4.1 for ω = ω_∗, with v(0) = 0 and the right side f_{ℓ₀}(ω,ϑz)−f_{ℓ₀}(ω_∗,z)−(B(ω)−B(ω_∗))Dψ̃−(c(ω,ϑz)−c(ω_∗,z))ψ̃. The number V(·) of Section 4 for this right side is at most C|d|d₀, by
Lemma 7.2 and Lemma 4.1(iii). By (4.1), |v|+|v′| ≤ C|d|d₀. (Lemma 4.1 holds on every shorter interval, here [0,z₄], because C₃ may be enlarged; C₃ is chosen for J = 2.) Moreover ψ̃(z)−ψ_I(ω,z) = ∫₁^ϑ(Dψ_I)(ω,ϑ′z)dϑ′/ϑ′; by Lemma 4.1(iii) (with J = 2) this function and its D-derivative are at most C|d|d₀. So
|ψ_I(ω,·)−ψ_I(ω_∗,·)|+|D(ψ_I(ω,·)−ψ_I(ω_∗,·))| ≤ C|d|d₀ for z ≤ z₄, and the same holds for u_I = 𝒫_Iψ_I on z₄/2 ≤ z ≤ z₄. ∎

*Claim:* ψ_∗(ω) := ⟨S_∗,ψ(ω,0,·)⟩ satisfies, for i ≤ 2, 0 < |h| < 2δ₀ (h = ω−ω_∗ = d/2),

    ψ_∗ = I₀𝒢(d)+ℰ,  |(h∂_h)^iℰ| ≤ C|h|^{−4/3}Λ^pd₀.   (11.5)

*Proof.* First i = 0, with the better bound C|h|^{−1}Λ^pd₀. In (11.2) replace the integral by I₀ (error O(|d|d₀), Lemma 11.1), d^{2iω} by d^{im} (relative error O(|d|Λ)), and Wr by W₀(log(m/2)+log d) (error O(|d|^{1/2}Λ)).
Moreover ⟨S_∗,S_{ℓ₀}(ω)⟩ = 1+O(d²) and the projection of S_∗ to the
other levels at ω is O(|d|), while |ψ(ω,0)|₀ ≤ C|d|^{−3/2}Λ³d₀ by Prop. 5.2. This proves the bound for i = 0. For i ≤ 3, |(h∂\_h)^iψ_∗| ≤ C|h|^{−3/2}Λ^pd₀ by (6.6) at z = 0
(no subtraction is needed at ω_∗ since σ_H = −1), and |(h∂\_h)^i𝒢| ≤ C|h|^{−3/2}, |I₀| ≤ Cd₀, so |(h∂_h)^3ℰ| ≤ C|h|^{−3/2}Λ^pd₀. Interpolating between i = 0 and i = 3 on intervals of
unit length in the variable log|h| gives |(h∂_h)^iℰ| ≤ C|h|^{−1−i/6}Λ^pd₀ for i ≤ 2. ∎

`code/test_scaling.py` shows the behaviour (11.5) numerically (local exponents −1.40 to −1.56 for m = 1, −1.500 for m = 2, d from 10^{−2} to 10^{−6}; for m = 1 the
log-periodic factor is visible).

**11.3. The asymptotic formula.** Let a(τ) := ⟨S_∗,φ(τ,0,·)⟩, τ = τ♮ large. For z > 0 write e^{imτ/2}K acting on φ(τ,z,·) with the representation in the proof of
Prop. 8.2 and let z → 0; since |hψ| ≤ C|h|^{−1/2}Λ^pd₀ uniformly in z this is allowed, and as there the contributions of the threshold ω = 0 and of ρ₀ are O(τ^{−1}L^pd₀). So

    ∂_τ(e^{imτ/2}a(τ)) = (1/2π)∫e^{−ihτ}(−ih)ρ_{ω_∗}(ω)(I₀𝒢(d)+ℰ)dh+O(τ^{−1}L^pd₀).

*The term ℰ.* F = ρ_{ω_∗}hℰ satisfies |(h∂_h)^iF| ≤ C|h|^{−1/3}Λ^pd₀, i ≤ 2. Lemma 8.1 (whose proof for e > −1 also covers z = 0) with e = −1/3 gives O(τ^{−2/3}L^pd₀).

*The main term.* For 0 ≤ arg d ≤ π, |𝔟d^{−2iν}| ≤ |𝔟|e^{2πν} = ρ_ν < 1. So, with α_n := 3/2−im+iν(2n+1),

    𝒢(d) = Σ_{n≥0}g_nd^{−α_n},  g_n = 𝔟^n(m/2)^{−iν(2n+1)}/(2iνA_LA_R),  |g_nd^{−α_n}| ≤ Cρ_ν^n|d|^{−3/2}.

In the sense of distributions (1/2π)∫e^{−iξτ}(ξ+i0)^{−α}dξ = e^{−iπα/2}τ^{α−1}/Γ(α) for τ > 0. Hence, ∂_τ of the right side being produced by the factor −ih,

    (1/2π)∫e^{−ihτ}(−ih)ρ_{ω_∗}g_n(2h+i0)^{−α_n}dh = ∂_τ(c_nτ^{α_n−1})+O((1+n)³ρ_ν^nτ^{−3}),  c_n := g_n2^{−α_n}e^{−iπα_n/2}/Γ(α_n);

the error comes from the factor 1−ρ_{ω_∗}, which is supported away from h = 0: integrate by parts three times. Summing over n and integrating in τ,

    e^{imτ/2}a(τ) = I₀τ^{1/2−im}P(log τ)+O(τ^{1/3}L^pd₀),  P(t) := Σ_{n≥0}c_ne^{iν(2n+1)t}.   (11.6)

*Lower bound for P.* From |Γ(3/2+iy)|² = (¼+y²)π/cosh(πy), with y_n := ν(2n+1)−m, and |e^{−iπα_n/2}| = e^{πy_n/2},

    |c_n/c₀|² = ρ_ν^{2n}e^{−2πνn}·(¼+y₀²)/(¼+y_n²)·cosh(πy_n)/cosh(πy₀) ≤ ρ_ν^{2n}(1+4(m−ν)²),

because cosh(πy_n) ≤ e^{2πνn}cosh(πy₀). So the series P converges absolutely, and Σ_{n≥1}|c_n/c₀| ≤ (1+4(m−ν)²)^{1/2}ρ_ν/(1−ρ_ν). Both ρ_ν and (1+4(m−ν)²)^{1/2} are decreasing in ν ∈ (0,m). For m = 1, ν² ≥ 1/10
gives the bound 0.28. For m ≥ 2, ρ_ν ≤ 2e^{−2πν} ≤ 2e^{−3.7m} and the bound is at most (1+2m)·2.1e^{−3.7m} < 0.01. Hence |P(t)| ≥ 0.7|c₀| > 0 for all real t.
Clearly P(t+π/ν) = −P(t). As τ♮ = t̃∗+const on H⁺ and j = 1 at x = 0, (11.6) is (1.7) (a constant phase is absorbed in I₀; for bounded τ use Lemma 7.1).

*I₀ does not depend on the cut-offs.* The argument applies, with other constants C, to every cut-off χ(t̃∗) in (7.1) that is 0 for t̃∗ ≤ a′ and 1 for t̃∗ ≥ b′ with some 0 < a′ < b′, and to every χ_I as in 11.2. As |P| ≥ 0.7|c₀|, (11.6) determines I₀ from the solution.

For a complex one-form |ᾱ|² = ½(|ᾱ(e₁)−iᾱ(e₂)|²+|ᾱ(e₁)+iᾱ(e₂)|²), so by (1.1), and as |Σ/ϰ²| = 1 = r on H⁺, ‖rᾱ‖\_{L²(S²_{τ,r₊})} ≥ ‖φ(·,0)‖ ≥ |a|. This proves
Theorem B(b), up to the statement I₀ ≢ 0. (`check_H_growth.py` checks the constants. `test_growth.py` compares (11.6), including the phase τ^{−im} and the factor P, with an independent time evolution for m = 1, 2, 3: the ratio
converges to a constant, with differences of order at most (log τ)/τ. `test_growth_constant.py` checks that this constant is I₀ as defined in (11.3), and Lemma 11.1 and (11.5) for d of both signs down to |d| = 10^{−5}. Both are done for data that reach H⁺ only and data that reach both ends (m = 1, 2, 3), and for data that reach neither end (m = 1). `test_growth_functional.py` tests Lemma 11.1 and (1.7) over a whole space of data that reach both ends: for d → 0 of both signs the norm of the error functional in Lemma 11.1 divided by |d| tends to a constant, and the norm of ℛ(τ) in (1.7), as a functional of the data, decreases up to τ = 1024 with final local exponents −0.84, −1.01, −1.06 for m = 1, 2, 3; for m = 1 the norms are the same for spaces of dimension 54 and 120.)

**11.4. I₀ is not identically zero.** Consider data that are compactly supported in r > r₊. By finite speed in the conformal picture (Lemma 7.1), φ is
supported in a compact subset of 0 < x < ∞ for 0 ≤ t̃∗ ≤ ϵ₁, if ϵ₁ is small. Use in (7.1) a cut-off χ with χ = 0 for t̃∗ ≤ ϵ₁/4, χ = 1 for t̃∗ ≥ ϵ₁/2; this does not change I₀.
Then ĝ := 𝒫f = (time transform of 𝔏(χu)) has compact support in y. Choose z₄ in 11.2 so small that f = 0 for z_I ≤ z₄. Then u_I = 0 there, g = 𝒫f_{ℓ₀}, and (11.3) is I₀ = ∫H_R(ω_∗,y)⟨S_∗,ĝ(ω_∗,y,·)⟩dy.

Let 𝔩 = Σe₄, 𝔫 = Δe₃, 𝔪 = ϰ̄(e₁+ie₂) = ∂_θ+(i/sinθ)Z+i sinθT, 𝔪̄ its conjugate. They commute with each other as far as needed: [𝔫,𝔪] = [𝔫,𝔪̄] = 0. Let l, n, m, m̄ be the one-forms metrically dual (signature +−−−) to
𝔩/Δ, 𝔫/(2Σ), 𝔪/(√2ϰ̄), 𝔪̄/(√2ϰ), and

    𝓕 = φ̂₁(n∧l+m∧m̄)+φ̂₂ l∧m+φ̂₀ m̄∧n.

A complex 2-form of this type is self-dual, and d𝓕 = 0 is equivalent to the Maxwell equations (3.40)–(3.43) with υ^{[0]} = ϰ²φ̂₁, α^{[+1]} = φ̂₀, α^{[−1]} = 2ϰ²φ̂₂ (`check_F_pairing.py`, F1 and F7).
(Normalization: here υ^{[0]} is one half of the combination −ρ̂+iσ̂ of (3.39) of [BT]; with this normalization and (3.28) as printed, (3.40)–(3.43) hold. Only (3.40)–(3.43) are used here.) For arbitrary (φ̂₁,φ̂₂) put B = ϰ^{−1}α^{[−1]} and

    J₁ = 𝔪̄υ−(ϰ²/√2)Δ^{−1}𝔩B,  J₃ = 𝔫υ−(ϰ²/√2)(𝔪+cotθ)B,

the residuals of (3.41) and (3.43). Then (F6), for arbitrary υ and α^{[−1]} = x^{1/2}u,

    𝔏u = √2ϰ^{−1}x^{−1/2}(𝔫J₁−𝔪̄J₃).   (11.7)

Let V := e^{iω_∗t−imφ}H_R(ω_∗,y)S_∗(θ) and w̃ := ϰ^{−1}x^{1/2}V. For the cut-off field χ𝓕 of the solution, (11.3) is I₀ = ∫V𝔏(χu)e^{imφ} dt dy sinθdθdφ. Insert (11.7) and integrate by parts; the transposes are 𝔫ᵗ = −𝔫+2x (measure dr) and 𝔪̄ᵗ = −𝔪̄−cotθ (measure sinθdθ), and (𝔫−2x)(Δ^{−1}w̃) = Δ^{−1}𝔫w̃. This gives

    I₀ = √2∫Δ^{−1}{−J₁𝔫w̃+J₃(𝔪̄+cotθ)w̃} dt dr sinθdθdφ = ±∫A_V∧d(χ𝓕),   (11.8)

    A_V = −2√2iϰ²Δ^{−1}((𝔪̄+cotθ)w̃) n + 2iϰ³(ΣΔ)^{−1}(𝔫w̃) m̄   (F2).

Because V is a separated solution, dA_V has no self-dual part: dA_V∧𝓕′ = 0 for every 𝓕′ of the above type (F3). So A_V∧𝓕 is closed where d𝓕 = 0, and by Stokes' theorem

    I₀ = ±∫_{Σ₀}A_V∧𝓕.

This expresses I₀ by the data on Σ₀, for all data that are compactly supported in r > r₊.

Suppose that this vanishes for all smooth Maxwell data with compact support in Σ₀∩{x>0} and azimuthal number m. The pull-back to the spacelike Σ₀ is a bijection from self-dual 2-forms along Σ₀ to complex 2-forms on Σ₀, and closed ones are Maxwell data. So we may take 𝓕|\_{Σ₀} = dη with any smooth complex one-form η
of azimuthal number m, compactly supported in x > 0. Then ∫_{Σ₀}dA_V∧η = 0 for all such η, so the pull-back of dA_V to Σ₀ vanishes. As dA_V is anti-self-dual and Σ₀ is spacelike, dA_V = 0 along Σ₀. But (F4)

    dA_V(𝔫,𝔪) = −2√2iϰ·𝔫(Δ^{−1}𝔫(ρ₀e^{iω_∗t−imφ}))S_∗(θ),  ρ₀(r) := x^{1/2}H_R(ω_∗,log x).

[Directly: A_V(𝔫) = 0, [𝔫,𝔪] = 0, so dA_V(𝔫,𝔪) = 𝔫(A_V(𝔪)) = −2√2i𝔫(ϰ²Δ^{−1}𝔫(ϰ^{−1}V x^{1/2})), and 𝔫ϰ = −Δ.] So 𝔫(Δ^{−1}𝔫(ρ₀e^{iω_∗t−imφ})) = 0 on r > 1, that is ρ₀ = (a₁+a₂x)e^{iΘ(r)} with Θ′ = (ω_∗(r²+1)−m)/Δ. Inserting this in the radial equation 𝔏_{ω_∗}(x^{−1/2}ρ₀) = 0 (level λ_∗) gives a homogeneous
linear 2×2 system for (a₁,a₂) whose determinant is −{(λ_∗−¼)²+4ω_∗(m−ω_∗)} (F5). For ω_∗ = m/2 the bracket is (λ_∗−¼)²+m² > 0. So ρ₀ = 0, a contradiction. Hence I₀ ≢ 0, already on the data that are compactly supported in r > r₊. By (11.3) and Lemma 11.1, I₀ is linear in the data and |I₀| ≤ Cd₀. ∎

*Remark.* The exponents are those of the heuristics. Table 1 of Casals–Zimmerman, arXiv:1801.05830, gives v^{−s−1/2} (real part of a complex exponent) for the late-time tail on the
horizon that comes from ω = m/2, for the modes with real ν: this is τ^{1/2} for ᾱ and τ^{−3/2} for α, as in Theorem B. Section 7.2 of [BT] quotes both rates. It also quotes, for the field near H⁺ and for data that are compactly supported away from the horizon, (r−M)ᾱ ∼ τ^{−1/2}, (r−M)∇̸ᾱ ∼ τ^{−1/2}, (r−M)^{3/2}∇̸₃ᾱ ∼ 1 and ∇̸₄ᾱ+ω̂ᾱ ∼ τ^{−1/2}.
As upper bounds, and up to powers of log τ, these four rates hold for x ≤ 1 in the situation of Theorem A: by (9.5) the components are in x𝒜₀Ψ₋, x𝒜₁Ψ₋, x^{1/2}𝒜₁Ψ₋ and K𝒜₀Ψ₋+x𝒜₁Ψ₋, and (8.2), (8.3) apply. Other levels with λ_ℓ(m/2) < m² have the same asymptotics with their own ν; I do not sum over them.

---

## 12. The case m = 0 on H⁺. Proof of Theorem B(c)

Let m = 0. For s = −1: σ_H = −1, ε_H = −3/2, σ_I = 1, ε_I = ½, and both ends are critical at ω_∗ = 0.

**Proposition 12.1.** For m = 0, s = −1, estimate (6.6) holds at the end H with ε̂_H(q) = 1 instead of q^{−3/2} (with another power of Λ).

*Proof.* We repeat the induction in the proof of Prop. 6.4, using at H the following bound for one level, with u, g₁ of (5.1). Suppose that the source satisfies the hypotheses of
Prop. 5.2 with β_H = 0, β_I = ½. Let X₀ = 1/|ω| and let ρ(x) be the point of [64|ω|,X₀/16] closest to x; for x ≤ 1, ρ(x) ≍ max(x,|ω|). By (I3) with γ = 3/2, up to losses N^CΛ^p,
|u(x)| for x ≤ 1 in the core is at most F_ℓ times the sum of the following terms, which are written for F_ℓ = 1:

- the contribution of x′ ≥ 1, where |𝒫f_ℓ| ≤ x′^{1/2}q_I^{1/2} ≤ C(1+x′/X₀)^{1/2}: ρ(x)^{3/2}{∫₁^{X₀}x′^{−3/2}dx′/x′+X₀^{−3/2}∫\_{X₀}^{T_NX₀}(x′/X₀)^{1/2}dx′/x′} ≤ CN^Cρ(x)^{3/2};
  the commutator term at I is of the same form with |𝒫_I(z_∗)|V_I ≤ CN;
- the contribution of x′ ≤ 1, where |𝒫f_ℓ| ≤ x′^{3/2}: ∫₀^1(min(ρ,ρ′)/max(ρ,ρ′))^{3/2}x′^{3/2}dx′/x′ ≤ CΛρ(x)^{3/2} [the part x′ ≤ ρ gives at most Cρ^{3/2}, the part x′ ≥ ρ
  gives ρ^{3/2}∫\_ρ^1dx′/x′]; the commutator term at H is a source of size C|𝒫_H(z_∗)|V_H ≤ C|ω|^{3/2} at x′ ≍ z_∗, where ρ′ ≍ |ω|, and contributes less than this.

Hence |u|+|∂\_yu| ≤ CN^CΛ^pmax(x,|ω|)^{3/2}F_ℓ in the core, x ≤ 1, and |ψ_ℓ| = x^{−3/2}|u| ≤ CN^CΛ^pF_ℓ there, since x ≥ |κ_H|/T_N. Derivatives and the arm are treated as in
Prop. 5.2. So the source class (β_H,β_I) = (0,½) is mapped to functions of size 1 at H and q^{1/2} at I (the latter by Prop. 5.2, with M_β = 1). In (6.7) the terms S^if₁ are in this class, and
so are A_{i,i′}ψ^{(i′)}, which are O(qΛ^p) at H with ∫₀^{κ̂}|∂_z(·)|dz ≤ Cκ̂Λ^p. This closes the induction. ∎

By Lemma 8.1 with e = 0 (for W) and e = 5/6 (for TW, since T ↦ −iω and |ω| ≤ q ≤ 2q^{5/6}), the proof of Prop. 8.2 gives for m = 0, s = −1, τ ≥ 1, at the end H

    ‖W‖ ≤ Cd₀L^pτ^{−1},  ‖TW‖ ≤ Cd₀L^pτ^{−1}(z+τ^{−1})^{5/6}.   (12.1)

At z = 0: ‖rᾱ‖\_{L²(S²_{τ,r₊})} ≤ Cd₀L^pτ^{−1}, the first statement of Theorem B(c).

**The conserved charge.** Let φ = Ψ₋/r. For x ≤ 1 this is φ_s of (3.4), with τ♮ = t̃∗+const. It is smooth up to x = 0, so D²φ = Dφ = 0 at x = 0, and 𝔓φ = 0 reduces there, by (3.1) with σ = −1, m = 0, ω → i∂_τ, to (`check_G_charge.py`)

    4T∂_xφ+6Tφ+2i cosθ Tφ−(4−sin²θ)T²φ+(9/4−A₀)φ = 0 on H⁺.

Multiply by sinθ and integrate over S². As A₀ sinθ = (9/4) sinθ (spin −1, m = 0, ℓ = 1) and A₀ is symmetric, the last term drops out: T𝒬 = 0. (This conservation law is due to Lucietti and Reall, arXiv:1208.1437, Section 2: with v = τ♮+x, 𝒬 is up to normalization their quantity I₀^{(s)}, s = −1.) By (12.1), φ and Tφ tend to 0 in L²(S²_{τ,r₊}), so ∫4∂_xφ sinθdσ → 𝒬. By (9.3), (9.5) and (1.1), on H⁺ the component of ∇̸₃(rᾱ) with respect to e₁−ie₂ is
(T−∂_x+smooth)(√2(Σ/ϰ²)rφ) = −√2(Σ/ϰ²)∂_xφ+O(|φ|+|Tφ|). Multiplying by (ϰ²/Σ)sinθ and integrating gives the limit −(√2/4)𝒬.

**Data with 𝒬 ≠ 0.** Let χ̃(x) be a smooth cut-off, 1 for x ≤ ½ and 0 for x ≥ 1, and

    η = (x²/√2){ ½ sinθ (1+i cosθ) dθ + i sin²θ (1−i cosθ)^{−1} dφ̃∗ },   (12.2)

a smooth axisymmetric complex one-form on Σ₀ (sinθdθ = −d cosθ and sin²θdφ̃∗ are smooth on the sphere). As in 11.4, the closed 2-form d(χ̃η) on Σ₀ is the pull-back of exactly one self-dual 𝓕 along Σ₀, and this is the
initial datum of an axisymmetric Maxwell field that is smooth up to H⁺ and compactly supported in r on Σ₀. Near the sphere x = 0 (`check_I_data.py`), with A₊ := Δα^{[+1]},

    υ = O(x²),  A₊ = O(x²),  φ = x sinθ+O(x²).

At x = 0 the equations (3.40), (3.42) give, since A₊ = ∂_xA₊ = 0 and υ = ∂_θυ = 0 there,

    TA₊ = (√2i sinθ/ϰ)Tυ,  4Tυ = (ϰ/√2)(−i sinθ)TA₊,  hence (4−sin²θ)Tυ = 0,

so Tυ = 0 and TA₊ = 0. Then (3.41) at x = 0 reads 𝔪̄υ = (4ϰ/√2)Tφ, so Tφ = 0. Hence 𝒬 = 4∫_{S²}sin²θdσ = 32π/3 ≠ 0. This proves Theorem B(c). ∎

---

## 13. Checks, and what is not claimed

**Computer algebra** (exact, or at random points with 40 digits; all pass; each takes seconds): `check_A_maxwell.py` (frame, Maxwell ⇒ Teukolsky), `check_B_separation.py` (2.1), `check_C_normalform.py` (3.1), (3.3), (6.2), `check_D_frame.py` (9.2)–(9.6), `check_E_foliation.py` (Section 1.1, Lemma 7.1), `check_F_pairing.py`
(Section 11.4), `check_G_charge.py` and `check_I_data.py` (Section 12), `check_H_growth.py` (Section 11.3), `check_J_modestability.py` (Section 14; its parts J8 and J9 are numerical tests in double precision).

**Numerics** (support only; no proof depends on them): `test_kernel_bound.py` and `test_kernel_large.py` for (I1) in the range given in Section 2, `test_forbidden.py` for (I3) with m = 0, ±1, 2, 5, `test_representation.py` for
the representation (7.2), and with it (I2), in absolute normalization (time evolution and inverse Fourier transform agree with relative errors below 2·10^{−7} for s = ±1, m = 0, 1, 2, 10 ≤ τ ≤ 80), `test_scaling.py`, `test_growth.py`, `test_growth_constant.py`, `test_growth_functional.py` for Lemma 11.1, (11.5), (11.6), (1.7), `test_growth_maxwell.py` for
(1.7) and the functional I₀ of 11.4 with actual Maxwell data;
`test_modestability.py` for Lemma 14.1(ii); `test_conormal.py` for Props. 5.2, 6.4, 10.3, 12.1 (s = ±1, m = 0, 1, 2, lowest level, distance to the threshold from 10^{−1} to 10^{−6}); `test_alpha_rate.py` for Theorem B(a) with m ≠ 0; `test_charge.py` for 𝒬 and the limit in Theorem B(c), `test_charge_data.py` for the evolution of the data (12.2); `evolve.py` with `test_rates.py`, `test_energies.py`, `test_profile.py`,
`test_pointwise.py` for all rates of Theorems A and B, the last one for (1.6′), in an independent time evolution.
`test_all_data.py` tests (1.3) with J = 0, the integrand of (1.4), (1.5), (1.6), (1.6′) and the rates on H⁺ over a whole space of data instead of single examples. It computes the largest ratio (left side at time τ, for E¹ the majorant of Lemma 9.1)/𝔻²(0) over all
data that are polynomials of degree ≤ 20 in X times 4 angular levels, with Ψ and TΨ independent. For s = ±1, m = 0, 1, 2 the local exponents of these ratios at τ = 512 are the proved ones up to logarithms, or smaller. For m = 1 the ratios at τ = 512
change by less than 0.2 % when the dimension of the space of data is raised from 66 to 168 and 444. This supports the claim that C does not depend on the data. For s = 1, m = 2 the ratio for E¹ was followed
up to τ = 8192: from τ = 256 on, τ² times this ratio grows by nearly the same amount (1.26·10³ to 1.27·10³) at each doubling of τ, that is, like one logarithm, as in the integral over z in 9.3.

**What the proof relies on.** (a) From PC-980 (accepted result #8644): (I1), that is (R3) per level (Lemmas A7, A8, A9, B5); (I2), that is Lemma C3; Lemma C2(b), the size of 𝒜(ω) in Section 2; Lemmas B1–B4 with the constants and the ratio
(11.4) of its Part II, Section 3, used only in 11.2 and 11.3; and the construction (R5) of the radiating solutions at the two irregular singular points with their differentiable expansions (for fixed parameters a classical theorem: NIST DLMF, https://dlmf.nist.gov/2.7, (2.7.14)–(2.7.16), in the variable 1/z; the expansions hold in open sectors that contain the real half-axis, so they can be differentiated), used in the remark at the end of Section 4 and inside its Appendix A (Lemmas A7, B2, C2; the contraction argument behind (R5) is repeated there in the proof of Lemma B2(b)).
PC-980 uses in turn the mode stability theorem of Teixeira da Costa, arXiv:1910.02854, at bounded frequencies; the cases that it uses are proved in Section 14. (b) Standard local energy estimates. (c) The well-posedness of the Cauchy problem for Maxwell's equations with smooth closed data on Σ₀ (for the examples in Theorem B).

*Status of these items in PC-980.* All of them except (R5) belong to its steps (A)–(C). According to its own status table an audit (by an AI agent) found these steps "proved with gaps", all routine; the gaps are written out in its Appendix A, and a second audit found no step there that fails. The later steps,
marked "argued; not audited" in that table (its §§4–7: frequency derivatives, data that reach the horizon, Fourier inversion, Maxwell reconstruction, radial weights), are not used, except for (R5), which stands in its §4. (R16) and (R17) belong to these later steps; the version needed here is proved in Section 2, (I3).

*Own reading of these items.* The proof here is only as good as these inputs. So I compared the statements and constants used here with their proofs in PC-980: its Appendix A (Lemmas A1–A9, B1–B5, C1–C3) and, from its Part II, (448), (R5), (R53), (R54), (R56) and Proposition 68. The proofs themselves are those of PC-980.
The mode stability theorem (arXiv:1910.02854, Theorems 4.1 and 4.2) is used within its hypotheses (Definition 2.1 there, items 4 and 5): for real ω ∉ {0, m/2} its radial parameter λ may be any real number, and for Im ω > 0 it has to satisfy Im(λω̄) < 0, which PC-980 verifies. Section 14 contains a proof for the cases in which PC-980 uses it: real ω ∉ {0, m/2} with any real radial parameter, and Im ω > 0 with the radial parameters that belong to the eigenvalues of A(ω) or of a compression of A(ω). So the proof here does not depend on that paper.
For fixed m the group construction of PC-980 (its Part II, §1) is not needed: N < N_∗ leaves finitely many levels and a bounded set of ω, so the argument of Lemma A7 (Lemma B5 near the thresholds, compactness and mode stability elsewhere) applies to each level separately. This reading was done by the author of the present text, an AI agent; it is not an independent audit.

**Not claimed.** Uniformity in a: [BT] state Conjecture 5.6 with a constant that does not depend on a, |a| ≤ M; here only |a| = M is treated. Uniformity of C in m (the constants depend on m through δ₀(m) and Lemma 6.3). Sharpness of the logarithms or of the number K₁ of derivatives. An asymptotic formula for the whole of ᾱ on H⁺ (only for its component along S_∗). Data for which only r^p-weighted energies as in [BT] are finite, but not (1.2) (see the end of 1.2).

---

## 14. Mode stability in the cases used

PC-980 uses the mode stability theorem of arXiv:1910.02854 (Theorems 4.1 and 4.2) for |s| = 1 and |a| = M in two cases, (i) and (ii) below: (i) at real frequencies, in its Lemmas A7, C1(f) and C2(b) and in its Part II, Sections 2 and 3; (ii) in its Part II, Section 3, for the causality of the finite-dimensional
approximations, which its Lemmas C2(c) and C3 need. Here is a proof for these cases, so that the chain of proofs does not depend on that paper. The method is that of arXiv:1910.02854: the Teukolsky–Starobinsky identity for the reduction to s = −1 (Sections 2.3 and 4.3 there), an integral transformation of the radial
function (Section 3.1 there), and a current with a sign for the transformed function (Section 4.2 there). The normalization and the treatment of the end q = ∞ are different. The letters Φ, G, V, h, q, ρ, σ, μ, b₁, c₁ have the meaning given here only in this section.

**Lemma 14.1.** Let s = ±1, d = 2ω−m and k = ωx+2ω+d/x as in (2.1). Let u solve

    ∂_y²u + (k² + 2is ∂_yk − λ)u = 0,  y = log x ∈ ℝ,   (14.1)

and radiate at both ends: u/𝒫_H has an asymptotic expansion in powers of x as x → 0, and u/𝒫_I has one in powers of 1/x as x → ∞ (𝒫_H, 𝒫_I as in 3.2; the expansions may be differentiated). Then u = 0 in each of the following cases:

(i) ω is real, ω ∉ {0, m/2}, and λ is real;

(ii) Im ω > 0, and λ is an eigenvalue of A(ω), or of PA(ω)P on the range of P, where P is the orthogonal projection onto a finite-dimensional space of smooth spin-s functions of azimuthal number m.

*Proof.* All identities used below are checked in `check_J_modestability.py`.

*Step 1: reduction to s = −1.* Let s = 1 and v := (λ−¼−2k²−i∂_yk)u + 2ik∂_yu. Then v solves (14.1) with −1 in place of s and the same ω, λ. As x → 0, v is x^{−½−2iω}e^{id/x} times an expansion in powers of x that has finitely many negative powers. The new equation has near x = 0 the
radiating solution and a second one, x^{−½+2iω}e^{−id/x}(1+O(x)). The quotient of the second one by x^{−½−2iω}e^{id/x} is x^{4iω}e^{−2id/x}(1+O(x)); it oscillates without a limit (ω real) or grows faster than every power of 1/x (Im ω > 0). So the second one does not occur in v. The same argument applies as x → ∞, where the second one is x^{−3/2−2iω}e^{−iωx}(1+O(1/x)). So v radiates at both ends. If v = 0, then ∂_yu/u = −ik+i(λ−¼)/(2k)+∂_yk/(2k),
so near x = ∞ u is a multiple of k^{1/2}exp(−i∫(k−(λ−¼)/(2k))dy), which contains e^{−iωx} instead of e^{iωx}; hence u = 0. So it is enough to show v = 0. From now on s = −1 in (14.1), and λ is as in (i), or as in (ii) for s = 1 or for s = −1.

*Step 2: the transform.* Put Φ := x^{½−2iω}e^{id/x−iωx}u. By (14.1) with s = −1,

    ∂_x²(x²Φ) − ∂_x(b₁Φ) + c₁Φ = 0,  b₁ = 2((2−2iω)x−id−iωx²),  c₁ = 9/4−λ−6iω−6iωx.   (14.2)

Φ is x^{2−4iω}e^{2id/x} times an expansion in powers of x as x → 0, and x times an expansion in powers of 1/x as x → ∞. For complex q with Im(ω(1+q)) > 0 let

    G(q) := ∫₀^∞e_qΦ dx,  e_q(x) := e^{2iω(1+q)x},
    𝔐 := q(1+q)∂_q² + ((1−4iω)(1+q)+3q)∂_q + 9/4−λ−6iω+4ωd(1+q).

One has x²∂_x²e_q+b₁∂_xe_q+c₁e_q = 𝔐e_q. Integrate by parts. The boundary terms vanish, because Φ = O(x²) and ∂_xΦ = O(1) as x → 0, and e_q decays exponentially. So (14.2) gives

    𝔐G = 0.   (14.3)

In case (ii) the half-plane Im(ω(1+q)) > 0 contains [0,∞), and G is holomorphic in it and bounded on [0,∞). In case (i) it is the half-plane ω Im q > 0. Then split Φ = χΦ+(1−χ)Φ with a smooth χ that is 1 for x ≤ 1 and 0 for x ≥ 2. In the second part write e_q = (2iω(1+q))^{−1}∂_xe_q and integrate by parts n times,
with n ≥ 2 as large as needed, using ∂_x^nΦ = O(x^{−n−1}). This shows that G extends, with all its derivatives, continuously to ω Im q ≥ 0, q ≠ −1, and that G is bounded for |1+q| ≥ 1. In particular G is smooth on (−1,∞) and satisfies (14.3) there.

*Step 3: the ends q = 0 and q = ∞.* The point q = 0 is a regular singular point of 𝔐 with the indices 0 and 4iω. There is a holomorphic solution with value 1 at q = 0. Every solution that is not a multiple of it contains q^{4iω}, which as q → 0+ oscillates without a limit (ω real, ω ≠ 0) or is unbounded (Im ω > 0). So G, which is continuous at q = 0, is G(0) times the
holomorphic solution, and G(0) = 0 implies G = 0. The point q = ∞ is an irregular singular point, of rank 1 in the variable q^{1/2}, with the two exponential behaviours

    q^{−7/4+2iω} exp(±4i(ωdq)^{1/2}) (1+O(q^{−1/2})).   (14.4)

A solution that decays exponentially on a ray satisfies (14.4) in the variable q^{1/2} in the open sector of opening 3π around the direction of fastest decay (NIST DLMF (2.7.14), (2.7.15)), in particular up to and on the rays where both exponentials have the same size; (14.4) may be differentiated there.

*Step 4: the current.* For q > 0 let ∂_ρ := q(1+q)∂_q, that is ρ = log(q/(1+q)), and h := (1+q)q^{−2iω}G. Then

    ∂_ρ²h + Vh = 0,  V = 4ω²(1+q)² + 4ωd q(1+q)² + (5/4−λ)q(1+q) − q²,   (14.5)

    𝒥 := Im(∂_ρh · ω̄h̄),  ∂_ρ𝒥 = −Im(ω̄V)|h|² − (Im ω)|∂_ρh|².   (14.6)

*Case (i).* V is real, so 𝒥 is constant. As q → 0, |h| → |G(0)| and ∂_ρh+2iωh → 0. So 𝒥 = −2ω²|G(0)|² ≤ 0. Now let q → ∞. If ωd < 0, then one of the solutions (14.4) grows exponentially and the other one decays exponentially; G is bounded, so it is a multiple of the second one, and 𝒥 = 0. If ωd > 0, let σ = ±1 be the sign of ω. On the ray q ∈ iσ(0,∞), which
lies in the half-plane ω Im q > 0, the solution (14.4) with the sign σ decays exponentially and the other one grows exponentially. G is bounded there, so it is a multiple of the decaying one, and by Step 3 (14.4) with the sign σ and a constant factor c holds for G up to the positive real axis: for q → +∞, |h|² = |c|²q^{−3/2}(1+O(q^{−1/2})) and
∂_ρh = 2iσ(ωd)^{1/2}q^{3/2}h(1+O(q^{−1/2})). So 𝒥 = 2|ω|(ωd)^{1/2}|c|² ≥ 0. In both cases 𝒥 = 0, so G(0) = 0 and G = 0.

*Case (ii).* As q → 0, h and ∂_ρh are O(q^{2Im ω}). The number ωd is not in [0,∞): Im(ωd) = (Im ω)(4Re ω−m), and if 4Re ω = m, then ωd = −m²/8−2(Im ω)² < 0. So as q → +∞ one of the solutions (14.4) grows exponentially and the other one decays exponentially. G is bounded, hence h and ∂_ρh tend to 0. So 𝒥 → 0 at both ends, and by (14.6)

    ∫₀^∞(Im(ω̄V)|h|² + (Im ω)|∂_ρh|²) dq/(q(1+q)) = 0.   (14.7)

With μ := λ−5/4−ω²+2mω and μ₁ := −Im(ω̄μ)/Im ω one finds

    V = ω²(1+q)(8q²+11q+4) − 2mωq(1+q)(1+2q) − μq(1+q) − q²,
    Im(ω̄V) = (Im ω)(|ω|²(1+q)(8q²+11q+4) + μ₁q(1+q) + q²).   (14.8)

Let g be a unit eigenvector for λ, so λ = ⟨A(ω)g,g⟩. Then μ = ⟨(A₀−5/4)g,g⟩−ω²‖cosθ g‖²+2sω⟨cosθ g,g⟩ with s = 1 or s = −1, so μ₁ = ⟨(A₀−5/4)g,g⟩+|ω|²‖cosθ g‖² ≥ 1, because A₀ ≥ 9/4 for both spins. So Im(ω̄V) > 0 for q > 0, and (14.7) gives h = 0. Hence G = 0 on (0,∞). (The argument needs μ₁ ≥ 0. The hypothesis in arXiv:1910.02854, Definition 2.1, reads μ₁ > −1 for s = −1.)

*Step 5: conclusion.* G vanishes on (0,∞), so it vanishes in the whole half-plane Im(ω(1+q)) > 0: in case (ii) because it is holomorphic there; in case (i) because it solves (14.3) up to the real axis and has zero data at q = 1. But G(q) is the Laplace transform of Φ at the point −2iω(1+q), and this point runs through the whole right
half-plane. So Φ = 0 and u = 0. ∎

*Numerical tests* (no part of the proof). (a) If Im ω > 0 and u is a solution of (14.1), s = −1, that decays at infinity, but not at H⁺, then the partial integration of Step 2 gives 𝔐G = 2idΦ(0) for every q; this holds with relative errors below 10^{−6} in nine cases (`check_J_modestability.py`). (b) `test_modestability.py` tests case (ii) without
using the proof. By the argument principle, the product of the Wronskians of the two radiating solutions over all eigenvalues of PA(ω)P, with P the projection onto the first n eigenfunctions of A(m/2), has no zero in the box −3 < Re ω < 3.5, 0.05 < Im ω < 3, for s = ±1 and (m,n) = (0,3), (1,3), (2,4). As a control, m = 0 and λ = −6 violate the hypothesis;
the same program then finds five unstable modes in the box, as many as a direct computation of eigenvalues.
