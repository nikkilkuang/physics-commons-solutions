# A short version of the proof of Theorem 1

This file is an extract of `solution.md`, made by `tools/make_route.py`; the text is unchanged, and the numbers of sections, statements and formulas are
those of `solution.md`, which remains the authoritative version. Part I is a complete proof of Theorem 1, given the quoted facts of §1.3. Part II contains
what is needed in addition for Theorem 6. Omitted are the second half of §0 (answer to the question, structure of the proof), §4 with Appendix B (a first
proof of the reduction to an open quantum map, by the theorems of [NSZ11]; the four passages of it that are used here are included), §7 (relation to
earlier results), §§8.5–8.8 (the first proof of Theorem 6; two passages are included), §§8.9–8.11 (general ends, counterexamples), D.10 (remarks) and
Appendices A and C. Where the text refers to these parts, the reference is not needed for the proof. In §§5 and 6, (R1)–(R3) mean (1)–(3) of Proposition
D; the parameter M, also in §8.1, belongs to the first proof. In §6 the last paragraph is the proof; of the two paragraphs before it only the reductions are used (the
normalization, 𝒫(1) < 0, the Poincaré section, K₀ compact, R₁ arbitrary), the rest describes the first proof.

*Order of the argument.* Negative pressure makes K_E topologically one-dimensional (§2, Proposition 2), so there is a Poincaré section (Lemma 2.2). §3
studies the return map F: its pressure, coverings of the trapped set with every exponent s > s₀ (Lemma 3.5), and s₀ ≤ d (Lemma 3.7). Proposition D in
Appendix D reduces the problem to this map: after the normalization of §1.2 the resonances hζ, with their multiplicities, are among the zeros of
det(I−𝐌(ζ)), where 𝐌(ζ) = V_hOp(b_ζ)+O(h^∞), V_h quantizes F and |b_ζ| ≤ e^{−Im ζ t_ret}+Ch. Theorem 5 in §5 shows that this determinant has at most
Ch^{−s₀+ε₀} zeros in the box, and §6 puts this together. For other ends (Part II) the resolvent of the operator with absorption is glued from the one for
a surface with Euclidean ends and the resolvent of a nontrapping surface with the given ends (D.9); the rest of the proof is unchanged.


# Part I. Theorem 1

## 0. Result

**Setting.** (X,g) is a smooth surface which is Euclidean outside a compact set (finitely many ends isometric to ℝ²∖B(0,R)), V ∈ C^∞\_c(X;ℝ), P(h) =
−h²Δ_g+V. p(x,ξ) = |ξ|²_g+V(x), Φ^t = exp(tH_p), E > 0 is a regular energy (dp ≠ 0 on p^{−1}(E)), and K_E ⊂ p^{−1}(E) is the set of points whose
Φ-orbit is bounded. (These are exactly the points whose orbit escapes to infinity neither for t → +∞ nor for t → −∞, because |x|² is strictly convex
along the orbits in p^{−1}(E) where |x| is large, see also (8.3) below; for the operators in the second part of Theorem 1 see the remark after it.)
K_E is assumed nonempty, compact and uniformly hyperbolic. Nothing else is assumed: no condition on the topological dimension of K_E, no transitivity.

*The class of [NSZ11].* After the normalization of §1.2 these operators belong to the class of Section 2.1 of [NSZ11], with n = 2. That class is
larger. It consists of the elliptic self-adjoint differential operators P(h) of order 2, terms of order 1 included, whose coefficients have
holomorphic extensions to a conic complex neighbourhood of infinity, (2.2) there, and whose full Weyl symbol P(x,ξ;h) tends to |ξ|²−1 as x → ∞, (2.3)
there; for the precise conditions, which include uniformity in h, we refer to that paper. So V may decrease slowly, and the metric need only be
asymptotically Euclidean in this analytic sense. (In the coordinates of an end −h²Δ_g is brought to L²(dx) by conjugation with (det g)^{1/4}; this
adds a potential O(h²) and changes neither p nor the resonances.) [NSZ11] writes out its assumptions for X = ℝⁿ and states that the results hold on
manifolds whose ends are copies of ℝⁿ∖B(0,R), under the assumptions of arXiv:0706.3242, Section 3.2, and arXiv:math/0506307, (1.5)–(1.6); we use them
in this form. (The proofs in [NSZ11], too, are written for X = ℝⁿ. Appendix B goes through the places where more of X enters than a neighbourhood of
the trapped set, and gives the argument for several ends. For ends that are not exactly Euclidean it also replaces one step of [NSZ11], in which an
exponential of the scaled operator is used that need not exist. Some of its remarks on details of the proofs in [NSZ11] concern X = ℝⁿ, too, see §4.1.
Appendix D gives a second proof of the step for which the theorems of [NSZ11] are used in this text, and it does not use them.)

d = (dim_H K_E − 1)/2; 𝒫_E(s) is the topological pressure of −sφ⁺ for Φ^t on K_E, φ⁺ = infinitesimal unstable log-Jacobian; N_h(γ) is the number of
resonances z of P(h), with multiplicity, in |Re z−E| ≤ h, −γh ≤ Im z ≤ 0. The multiplicity of a resonance z₀ is the rank of ∮\_{z₀}R(z)dz, where R(z):
L²_comp(X) → L²_loc(X) is the continuation of (P(h)−z)^{−1} from Im z > 0.

> **Theorem 1.** For every 0 < γ < |𝒫_E(1)|/2 there are ε₀ > 0, C and h₀ > 0 such that
> N_h(γ) ≤ C h^{−d+ε₀} for 0 < h < h₀. In particular h^d N_h(γ) → 0 as h → 0.
>
> The same holds at the energy 0 for every operator P(h) of the class of [NSZ11, §2.1] with n = 2. Let p = Σ_{|α|≤2}a_α⁰(x)ξ^α be its semiclassical
> principal symbol, (2.5) there, let dp ≠ 0 on p^{−1}(0), and let K₀ be nonempty and uniformly hyperbolic; Φ^t, K₀, 𝒫₀ and d are defined as above with
> this p and E = 0. Then for 0 < γ < |𝒫₀(1)|/2 and every R₁ > 0 there are ε₀ > 0, C and h₀ > 0 such that the number of resonances in |Re z| ≤ R₁h, −γh
> ≤ Im z ≤ 0 is ≤ C h^{−d+ε₀} for 0 < h < h₀.

*Remark on the second part.* §§2–6 and Appendix B use only the properties of P(h) that are listed in [NSZ11, §2.1], the condition dp ≠ 0 on p^{−1}(0),
which is (2.6) there, and the hypotheses on K₀; the normalization of §1.2 is omitted. K₀ is automatically compact ([NSZ11, §2.2], after (2.6)): by
(2.3) there and Cauchy's estimates H_p²|x|² → 8 on p^{−1}(0) as |x| → ∞, so |x|² is strictly convex along an orbit as long as |x| ≥ R₀. Hence no
bounded orbit meets {|x| ≥ R₀}, and an unbounded orbit goes to infinity for t → +∞ or for t → −∞. If P(h) has the limit |ξ|² at infinity instead of
|ξ|²−1, and E > 0 is a regular energy, then (P−E)/E with h̃ = h/√E is in the class, γ and the pressure are divided by √E as in §1.2, and R₁ = E^{−1/2}
gives the box |Re z−E| ≤ h.

𝒫_E(1) ≤ 0 always holds (Lemma 2.1), so |𝒫_E(1)| = −𝒫_E(1). If 𝒫_E(1) = 0 there is no admissible γ and the statement is empty; in the proof we assume
𝒫_E(1) < 0. In the first part of the theorem E > 0 is no restriction: for E < 0, p^{−1}(E) is compact, so K_E = p^{−1}(E) has dimension 3, Proposition
2 below gives 𝒫_E(1) ≥ 0, and the statement is again empty; and E = 0 is never regular, because V = 0 near infinity.

## 1. Conventions and quoted facts

**1.1 Classical objects.** 𝓔 = p^{−1}(E), K = K_E. Hyperbolicity: T_ρ𝓔 = ℝH_p ⊕ E^u_ρ ⊕ E^s_ρ for ρ ∈ K, invariant under
dΦ^t, with ‖dΦ^{−t}|E^u‖, ‖dΦ^t|E^s‖ ≤ Ce^{−λt} for t ≥ 0. The symplectic form ω descends to a nondegenerate invariant form
on the plane T_ρ𝓔/ℝH_p; letting t → ∓∞ it vanishes on E^u×E^u and on E^s×E^s, so dim E^u = dim E^s = 1, and since |ω(e^u,e^s)|
is bounded below on the unit vectors over the compact set K,

(1.1)  C^{−1} ≤ ‖dΦ^t|E^u_ρ‖·‖dΦ^t|E^s_ρ‖ ≤ C for all ρ ∈ K, t ∈ ℝ.

φ⁺(ρ) = (d/dt)log‖dΦ^t|E^u_ρ‖ at t = 0, so ∫₀^T φ⁺(Φ^tρ)dt = log‖dΦ^T|E^u_ρ‖. S ⊂ K is (T,ε)-separated if
max_{0≤t≤T} d(Φ^tρ,Φ^tρ') > ε for distinct ρ,ρ' ∈ S. The pressure is

(1.2)  𝒫_E(s) = lim_{ε→0} limsup_{T→∞} T^{−1} log sup_S Σ_{ρ∈S} exp(−s∫₀^T φ⁺(Φ^tρ)dt), S ⊂ K (T,ε)-separated.

For fixed ε the limsup is ≤ 𝒫_E(s), because the supremum increases when ε decreases. (1.2) is the standard definition ((3.17) of arXiv:0706.3242; the
flow direction, included there in the Jacobian, does not change the pressure); the formula (3.29) of arXiv:1609.03550 through closed orbits is given
there as valid when closed orbits are dense in K_E.

**1.2 Normalization.** Put P̃ = (P−E)/E, h̃ = h/√E. Then P̃ = −h̃²Δ_g+V/E−1 has the form required in [NSZ11], with energy 0. In the variable ξ̃ = ξ/√E
its classical flow is Φ^{t/√E}, so its pressure is 𝒫_E(·)/√E. Write (z−E)/E = h̃ζ, that is z = E+h√E·ζ. Hence |Re z−E| ≤ h, −γh ≤ Im z ≤ 0 becomes |Re
ζ| ≤ E^{−1/2}, −γ̃ ≤ Im ζ ≤ 0 with γ̃ = γ/√E, and γ < |𝒫_E(1)|/2 is equivalent to γ̃ < |𝒫̃(1)|/2. **From now on E = 0, and P, h, γ, 𝒫 denote the
normalized objects; resonances are z = hζ, |Re ζ| ≤ R₁, −γ ≤ Im ζ ≤ 0, where R₁ = E^{−1/2} with the original energy E.** For the second part of
Theorem 1 this step is omitted: P, h and γ are not changed, the energy is 0, and R₁ is the given number.

**1.3 Quoted facts.**
* [Q1] Hyperbolic sets: stable manifold theorem with uniform C² bounds and continuous dependence; Hölder continuity of E^u, E^s on K; adapted norms,
  given by finite sums. (Textbook facts. Proofs are given in the lecture notes [Dya18]: Theorems 4 and 5 there are the stable manifold theorem for
  maps and for flows, with bounds in C^N which are uniform in the base point, §4.7 there treats the weak manifolds, Lemma 4.3 there the Hölder
  continuity (valid also for flows, p. 35), and Lemmas 4.4 and 4.7 there the adapted norms. The maps are used there only near the hyperbolic set. The
  dependence on the base point is continuous in C¹, by compactness: if x_k → x in K, a subsequence of the discs W_s(x_k), which have a uniform size
  and are bounded in C², converges in C¹, and by the contraction (4.6) and part (8) of Theorem 4 there the limit is contained in W_s(x) near x. (For
  flows one uses (4.67) and part (8) of Theorem 5 there; the weak manifolds are unions of translates of the strong ones along the flow.) The facts are
  recalled also in Section 3.3 of arXiv:0706.3242, properties iv), v) on p. 14, and, with C^{1,β} dependence on the base point, in Sections 3.3 and
  3.4.2 of arXiv:2201.08259.)
* [Q2] (Not used as a quotation.) Proposition 2.1 of [NSZ11], after Bowen and Walters: if K₀ is hyperbolic and topologically one-dimensional, a
  Poincaré section with (2.7)–(2.11) of [NSZ11] exists. For our case this is proved in Lemma 2.2.
* [Q3] [NSZ11]: Theorem 1 with (1.8), Theorem 2, and the formulas and lemmas named in §4. For surfaces with several ends see Appendix B, which also
  uses the statements of arXiv:0706.3242 and arXiv:math/0506307 that are named there. (In Appendix D the theorems of [NSZ11] are not used.)
* [Q4] Semiclassical Weyl calculus in the classes S_δ = {|∂^αa| ≤ C_αh^{−δ|α|}}, 0 ≤ δ < 1/2, on ℝ²: composition, L²-bounds, sharp Gårding inequality,
  Egorov theorem. S(1) = S_0, S_{0+} = ∩\_{δ>0}S_δ. Op denotes the Weyl quantization. (These facts are recalled, with references to textbooks which we
  have not opened, in the following papers: composition and L²-bounds in Section 3.1 of arXiv:2201.08259, Theorem 4, Proposition 3.1 and Lemma 3.1;
  Egorov's theorem in Section 3.2 there, Proposition 3.3 and, for operators which are only microlocally unitary, as V_h in Lemma 5.2, Lemma 3.3 (p.
  20), whose error O(h^N‖b‖\_{C^{2N+15}}) is O(h^∞) for b ∈ S_δ, because N is arbitrary; the sharp Gårding inequality in (3.5) of arXiv:0706.3242 for
  δ = 0, and the change of variables ρ = h^δρ̃, which replaces h by h^{1−2δ}, gives it for S_δ with the error O(h^{1−2δ}).) Semiclassical Fourier
  integral operators: the local theory as recalled in Section 3.3 of [NSZ11]; in particular the operators which quantize a given symplectic map κ near
  a point form one class, so that a quantization T of κ is equal, near this point, to a fixed microlocally unitary one V times a pseudodifferential
  operator (p. 18 there). If T is bounded on L² and TOp(q) ≡ Op(q∘κ^{−1}+O_S(h))T for all q ∈ C_c^∞ supported near the point (for instance, if T is
  microlocally unitary), then the symbol of this operator is bounded in S(1): B = V^∗T satisfies BOp(q) ≡ Op(q+O_S(h))B, so the N-fold commutators of
  B with localized linear functions are O(h^N), and Beals' lemma ((3.4) there) gives B ≡ Op(e) near the point, where the bounds of e ∈ S(1) depend
  only on ‖B‖ and on the constants in these relations. Further, the normal form hD_{x₂} of an operator of real principal type (§3.3 and (4.1), (4.3)
  there; for symbols without an expansion in powers of h see Appendix B, (d)). Metaplectic operators Met(κ), κ ∈ SL(2,ℝ): the exact relation
  Met(κ)^∗Op(q)Met(κ) = Op(q∘κ) and the formula for Met(κ)φ₀, φ₀ as in §5.1 (Propositions 2.6 and 2.8 of [Vac23], pp. 16, 18). On the surface X, with
  the spaces H^s_h and wave front sets, the calculus is recalled in Section 3.1 of arXiv:0706.3242. Appendices B and D also use the propagator: if u_h
  is microlocalized in a compact set 𝒜, in the sense that it is carried by 𝒜 (D.1), then e^{−itP/h}u_h is carried by Φ^t(𝒜), uniformly for bounded t.
  For the bounded self-adjoint operator P' = Op(χ)^∗POp(χ), where χ ∈ C_c^∞(T^∗X) is 1 near the orbits concerned, this is Egorov's theorem ((4.22) of
  arXiv:0706.3242, p. 22). As P' maps L² to H^N_h for every N, e^{−itP'/h} is bounded by C_N/h on H^N_h. We may replace u_h by Op(χ')u_h, χ' = 1 near
  𝒜; then v(t) = e^{−itP'/h}u_h is polynomially bounded in H^N_h, and by interpolation it is carried by Φ^t(𝒜) also with respect to the norm of H²_h.
  So (P−P')v(t) = O(h^∞) in L², and Duhamel's formula gives e^{−itP/h}u_h = v(t)+O(h^∞).
* [Q5] Further textbook facts. The textbooks were not opened; [Wik] is the list of encyclopedia articles, at the end of the references, in which the
  statements were checked. (a) Only in Lemma 3.7: the variational principle for the pressure of a continuous map of a compact metric space, with
  ergodic measures (Theorem 1.1 of arXiv:1008.4465 and the remark after it, for the additive sequence S_nψ); Birkhoff's ergodic theorem; Lévy's
  theorem that μ(A|𝒜_k) → μ(A|𝒜_∞) a.e. for increasing σ-algebras 𝒜_k which generate 𝒜_∞; the entropy of μ is attained on generating partitions
  (Sinai) [Wik]. (b) A compact metric space is totally disconnected if and only if it has a base of clopen sets [Wik] (Proposition 2, Lemma 2.2, §3.6,
  Lemma 3.7); for compact metric spaces the covering dimension is equal to the small inductive dimension (Urysohn) [Wik] (last step of
  Proposition 2). (c) Only in Lemma 2.2: the theorems of Sard and of Jordan–Schoenflies, the latter for smooth closed curves in the plane [Wik].
* [Q6] (Mainly for Section 8 and Appendix D; ellipticity, (3.13) and the unique continuation theorem occur in Appendix B, too.) Theorem 4.3 of [Vas13]
  on nontrapping even asymptotically hyperbolic manifolds; formula (3.13) of [NSZ11] for the scaled resolvent; semiclassical ellipticity and
  propagation of singularities for operators of real principal type and, for ends of type (C) and in Appendix D, for operators whose principal symbol
  has a nonpositive imaginary part near the bicharacteristics concerned: if P−iQ has the real symbols p and q ≥ 0, regularity propagates forward along
  the flow of p ([Vas13, §2.5], and §2.8 there for the semiclassical version; [DV12, Lemma 5.1] gives a semiclassical proof for the case that Q is a
  function W ≥ 0, and it applies to an operator Q with q ≥ 0 if W ≥ 0 is replaced by the sharp Gårding inequality, whose error O(h) is absorbed like
  the term Im λ = O(h) there); unique continuation for second-order elliptic operators with smooth coefficients and real principal part (a theorem of
  Aronszajn, Krzywicki and Szarski, for Lipschitz continuous leading coefficients and bounded lower-order terms; stated in the introduction of
  [Dav25], whose Theorem 3 is a quantitative form; the original was not opened; complex-valued functions u and complex lower-order terms are admitted,
  because a Carleman estimate for the real principal part L₀, from which the theorem follows, may be added for Re u and Im u, and the lower-order
  terms enter only through |L₀u| ≤ C(|u|+|∇u|)); essential self-adjointness of −h²Δ_g+V, V bounded and real, on complete manifolds (Theorem 1.1 of
  arXiv:math/0007019).
* A few standard facts of analysis are only named where they are used: Schur's lemma, Weyl's inequality for eigenvalues and singular values,
  Gronwall's lemma, Jensen's formula, Rellich's theorem, the analytic Fredholm theorem, elliptic regularity (in §8.4 also in its uniform form for a
  metric of bounded geometry), Darboux's theorem, the kernel of the free resolvent on ℝ² with the asymptotics of Hankel and Bessel functions, the
  local Smith normal form of a holomorphic matrix, Kato's inequality.

C denotes constants independent of h and ζ; a dependence on the weight parameter M of §4 is indicated (C_M), except in §5, where M enters only through
the bounds of b_ζ and 𝐑. The exponents and the constants ϑ, ε, k, L, C₀, ε₀ of §5 do not depend on M. h^{1−} means h^{1−ε} for every ε > 0, and O_S(h)
stands for h times a family which is bounded in S(1).

**1.4 Notation** (place of definition in the last column).

| symbol | meaning | § |
|---|---|---|
| 𝓔, K, φ⁺, 𝒫(s) | energy surface, trapped set, unstable log-Jacobian, pressure of −sφ⁺ for the flow | 1.1 |
| Σ_j, U, 𝒯, F, t_ret, τ_n | sections, disjoint union of copies of T^∗ℝ, reduced trapped set K∩∪Σ_j, return map, return time, sum of n return times | 2 (Lemma 2.2), 3.1 |
| λ^u, λ^s, φ_u = log λ^u, J_n | one-step expansion and contraction factors of F on 𝒯, product of n factors λ^u | 3.1 |
| θ < 1, Λ | λ^u ≥ 1/θ, λ^s ≤ θ on 𝒯; bound for λ^u, 1/λ^s, ‖dF^{±1}‖ and the local Lipschitz constants near 𝒯. (θ is also the scaling angle in §4.1, §8.5 and Appendix B, and the polar angle in §§0, 7, 8.) | 3.1 |
| Pr(ψ), s₀, Pr_β | pressure for F, zero of s ↦ Pr(−sφ_u), Pr(−φ_u+2βt_ret) | 3.2 |
| Ψ_y, T_−, T_+, d_±, θ₁ | charts at y ∈ 𝒯, local stable and unstable sets of 𝒯, distances to T_±, contraction rate used for pseudo-orbits | 3.3–3.5 |
| 𝒬ⁿ, J_A, 𝒩(Y,r), 𝓔_n(ρ) | atoms of n symbols, inf_AJ_n, covering number, end points of σ-pseudo-orbits starting near ρ | 3.6 |
| 𝒱, S' ⋐ S, g⁰, M, Π_h | neighbourhood of 𝒯, sets in the construction of [NSZ11], weight, its parameter, spectral projector | 4.1 (𝒱: also D.1) |
| H, V_h, β_ζ, b_ζ | L²(ℝ)^J, unitary quantization of F near 𝒯, amplitude before and after conjugation by the weights | 4.2, 4.3 (H, V_h, b_ζ: also D.1) |
| 𝐌 = 𝐀+𝐑, 𝐀 = V_hOp(b_ζ) | effective operator, main part, remainder O(h^{c_∗M−1}), in Appendix D O(h^∞) | 4.3, D.1 |
| T(ρ), T(w), Ξ = T(w)^{1/2} | phase space translation, anti-Wick operator with symbol w, conjugating operator | 5.1 |
| β, ϑ, n, ε, s, σ, r, k, L, C₀, Ω, Y | parameters of the counting argument | 5.4 |
| P₂; P₀, R₀(z); P₀^ω | operator with the ends made Euclidean; nontrapping operator with the given ends and its continued resolvent; its complex scaling (type (C)) | 8.3; 8.4 |

Some letters are used again with another, local meaning. In §8 g, g₀ and g₂ are metrics, while g in H_g and e^{±g/h}, and g⁰, g_j⁰, are the weights of
§4; the constants c₀ of Lemmas 3.5 and 3.6 and δ₀ of §4.1 are not the numbers c₀, δ₀ of §8.4; t₁ in Lemma 4.1 is not the t₁ of Appendix B; t_max
bounds the return times at the energy 0 in §3.1, and those for all energies |p| ≤ δ in Appendix B. Other local meanings are announced where they
occur; Appendix D has its own notation, see D.1.

## 2. Negative pressure implies topological dimension one

> **Proposition 2.** Let K = K_E be nonempty, compact and hyperbolic. If 𝒫_E(1) < 0, then K∩Σ is totally disconnected for
> every disc Σ ⊂ 𝓔 transversal to H_p, and K has topological dimension one.

*Proof.* Step 1: *K contains no nondegenerate C¹ arc tangent to E^u.* Suppose it contains such an arc I₀. Call "u-arc" a C¹
arc contained in K and tangent to E^u at each of its points; Φ^t maps u-arcs to u-arcs. |·| denotes length. Since E^u is
uniformly continuous on K there is r₀ > 0 such that a u-arc of length ≤ r₀ with end points a,b has length ≤ 2d(a,b).
Let I ⊂ I₀ be a subarc with |I| ≤ r₀/2, let 0 < ε < r₀/4, T > 0, and let S ⊂ I be a maximal (T,ε)-separated subset; S is finite.
By maximality I = ∪\_{y∈S} I_y, I_y = {x ∈ I : d(Φ^tx,Φ^ty) ≤ ε for 0 ≤ t ≤ T}. Let x ∈ I_y and let [x,y] be the subarc of I
between x and y. Then

(2.1)  |Φ^t[x,y]| ≤ 2ε for 0 ≤ t ≤ T.

Indeed |[x,y]| ≤ r₀/2, hence |[x,y]| ≤ 2d(x,y) ≤ 2ε. If (2.1) failed, by continuity there would be t ≤ T with
2ε < |Φ^t[x,y]| ≤ r₀, and then |Φ^t[x,y]| ≤ 2d(Φ^tx,Φ^ty) ≤ 2ε, a contradiction. As Φ^{−1} contracts u-arcs,
|Φ^t[x,y]| ≤ C e^{−λ(T−t)}·2ε, so for z ∈ [x,y] the Hölder continuity of φ⁺ (exponent α) gives
|∫₀^T(φ⁺(Φ^tz)−φ⁺(Φ^ty))dt| ≤ C∫₀^T e^{−αλ(T−t)}dt ≤ C₁ with C₁ independent of T, x, y. Therefore
2ε ≥ |Φ^T[x,y]| = ∫\_{[x,y]}‖dΦ^T|E^u‖ ≥ e^{−C₁}|[x,y]|exp(∫₀^Tφ⁺(Φ^ty)dt). So I_y lies in a subarc of length at most
4εe^{C₁}exp(−∫₀^Tφ⁺(Φ^ty)dt), and summing over y

(2.2)  |I| ≤ 4εe^{C₁} Σ_{y∈S} exp(−∫₀^T φ⁺(Φ^ty)dt) for every T > 0.

Hence for each small ε the supremum in (1.2) with s = 1 is bounded below by a positive constant independent of T, and
𝒫_E(1) ≥ 0. This contradicts the hypothesis.

Step 2: *K contains no nondegenerate C¹ arc tangent to E^s.* Apply (2.2) to the flow Ψ^t = Φ^{−t}, whose unstable bundle is
E^s: there are c > 0 and, for every T, a set S ⊂ K which is (T,ε)-separated for Ψ with Σ_{y∈S}‖dΦ^{−T}|E^s_y‖^{−1} ≥ c.
Put S' = Φ^{−T}(S). S' is (T,ε)-separated for Φ, because the orbit segments {Φ^t(Φ^{−T}y)}\_{0≤t≤T} and {Φ^{−t}y}\_{0≤t≤T}
coincide with reversed time. For y' = Φ^{−T}y we have ‖dΦ^{−T}|E^s_y‖^{−1} = ‖dΦ^T|E^s_{y'}‖ ≤ C‖dΦ^T|E^u_{y'}‖^{−1} by (1.1). So
Σ_{y'∈S'}exp(−∫₀^Tφ⁺(Φ^ty')dt) ≥ c/C for every T, and again 𝒫_E(1) ≥ 0.

Step 3: *product structure.* Let Σ ⊂ 𝓔 be an open disc transversal to H_p and let ρ₀ be any point of K∩Σ. All that follows takes place near ρ₀. For ρ
∈ K∩Σ near ρ₀ let W^u_Σ(ρ), W^s_Σ(ρ) be
the intersections of Σ with the local weak unstable and weak stable manifolds of ρ: C¹ curves through ρ, depending continuously on ρ in the C¹
topology, and W^s_Σ(ρ) is transversal to W^u_Σ(ρ'). For ρ,ρ' ∈ K∩Σ close to ρ₀ the curves W^s_Σ(ρ) and W^u_Σ(ρ') meet in exactly one point [ρ,ρ']. Its
forward orbit is asymptotic to the orbit of ρ and its backward orbit is asymptotic to the orbit of ρ', so its orbit is bounded; **as K is the set of
all bounded orbits in 𝓔, [ρ,ρ'] ∈ K.** Put A = K∩W^u_Σ(ρ₀), B = K∩W^s_Σ(ρ₀) (near ρ₀). The map (a,b) ↦ [a,b] is a homeomorphism from a neighbourhood
of (ρ₀,ρ₀) in A×B onto a neighbourhood of ρ₀ in K∩Σ, with inverse ρ ↦ ([ρ,ρ₀],[ρ₀,ρ]). The projection along the flow maps W^u_Σ(ρ₀) diffeomorphically
onto a strong unstable arc through ρ₀ and maps K to K. So, by Step 1, the closed subset A of an arc contains no nondegenerate arc, that is, A is
totally disconnected; likewise B by Step 2. So every point of K∩Σ has a compact totally disconnected neighbourhood N in K∩Σ, and hence arbitrarily
small neighbourhoods V ⊂ N which are clopen in N and lie in the interior of N. Such a set V is open in K∩Σ and compact, hence clopen in K∩Σ. So K∩Σ
has a base of clopen sets; in particular it is totally disconnected. (The same holds for closed discs, because they are contained in slightly larger
open ones and a base of clopen sets restricts to subsets, and for finite unions of disjoint discs, as in §3.) Near ρ₀, K is homeomorphic to
(K∩Σ)×(−ε,ε) by (x,t) ↦ Φ^t(x). The sets A'×(t−δ,t+δ) with A' ⊂ K∩Σ compact and open in K∩Σ form a base there, and the boundary of such a set is
A'×{t−δ,t+δ}, which has a base of clopen sets. So the small inductive dimension of K is ≤ 1. It is not 0, because K is not totally disconnected: it
contains an arc of the orbit of ρ₀, since dp ≠ 0. Hence dim_top K = 1. ∎

*Remark (not used below).* The converse implication, dim_top K_E = 1 ⇒ 𝒫_E(1) < 0, is stated in Section 2.2 of arXiv:2201.08259 (in the form Pr(−φ_u)
< 0 for the return map, which is equivalent), with reference to Bowen and Ruelle: a one-dimensional K_E cannot be an attractor. (We have not opened
that reference.) Together with Proposition 2 this says that, in the present setting, the assumption of [NSZ11] and [Vac23] that K_E is topologically
one-dimensional and the condition 𝒫_E(1) < 0, under which Conjecture 6 is not empty, are equivalent. *The implication of Proposition 2 is not new for
return maps.* It is contained in arXiv:2201.08259: in Section 2.1 there nothing is assumed about the topological dimension of 𝒯 (the assumptions are
that 𝒯 is compact and hyperbolic for F, that the outgoing and incoming tails are closed, and that Pr(−φ_u) < 0); then 𝒯∩W^u(ρ) and 𝒯∩W^s(ρ) have upper
box dimension < 1, uniformly in ρ (Proposition 6.2, p. 77, proved in Appendix A.4, p. 83, with Markov partitions), and a footnote on p. 25 states that
𝒯 is totally disconnected. For Schrödinger operators the topological dimension of K_E is nevertheless an assumption in Section 2.2 of that paper, as
it is in [NSZ11], in [Vac23] and in the review arXiv:1105.2457 (Theorem 6 there, p. 24, on systems of any dimension, with the footnote that the
condition is "probably generic"); [Tao24] derives it from negative curvature, for V = 0. For a flow there is one more point: a section whose boundary
does not meet K, and so a return map with a compact set 𝒯, is available only when one knows already that K∩Σ is totally disconnected. So Proposition 2
works with the flow. Its Steps 1 and 2 also follow from two kinds of known facts, where these apply. (1) Bowen's formula: dim_H K_E = 2s₀+1 with
𝒫_E(s₀) = 0 for two-dimensional systems, (3.30) of arXiv:1609.03550, and dim(𝒯∩W^u(ρ)) = dim(𝒯∩W^s(ρ)) = s₀ for return maps, Proposition 3.2 of
[Vac23], where 𝒯 is assumed to be totally disconnected; for basic sets of conformal flows the Hausdorff dimension is studied by Pesin and Sadovskaya
(Comm. Math. Phys. 216 (2001) 277–312; we have read only the abstract). As 𝒫_E(1) < 0 gives s₀ < 1 and an arc has dimension 1, the formula for
dim(𝒯∩W^u(ρ)) excludes arcs wherever it is known without the assumption on the topological dimension; the estimate (2.2) is the part of it which is
needed here. (2) Facts on basic sets: a one-dimensional basic set of an A-diffeomorphism of a closed surface is an attractor or a repeller (Plykin;
quoted from Section 1 of arXiv:2111.11895, the original was not opened), and for hyperbolic attractors the pressure of −log of the unstable Jacobian
vanishes (Bowen and Ruelle; the original was not opened; the introduction of arXiv:2201.08259 quotes from it the other direction, that 𝒫(1) < 0 if the
trapped set is not an attractor). The proof above is direct, does not use these facts, and needs no transitivity and no decomposition into basic sets.

> **Lemma 2.1** (classical volume lemma). 𝒫_E(1) ≤ 0 for every nonempty compact hyperbolic K = K_E.

*Proof.* Let ε > 0 be small and S ⊂ K (T,ε)-separated; it suffices to consider T ∈ ℕ. Near x ∈ K use the coordinates (u,v,t) ↦ Φ^t(ψ_x(u,v)), where
ψ_x is a C² map into 𝓔, uniformly in x, which sends the u-axis and the v-axis into the strong unstable and the strong stable manifold of x. Φ^1 maps
strong manifolds to strong manifolds and commutes with Φ^t. So in the coordinates at x and at Φ^1(x) it has the form (u,v,t) ↦ (u(±λ^u+O(|u|+|v|)),
v(±λ^s+O(|u|+|v|)), t+O(|uv|)), where λ^u ≥ θ^{−1} > 1 and λ^s ≤ θ for an adapted norm. Let J_i be the product of the first i factors λ^u along the
orbit of x, and let |u₀| ≤ δ/J_T, |v₀|,|t₀| ≤ δ. As long as Σ_{l<i}(|u_l|+|v_l|) ≤ 1, the products of the factors 1+O(|u_l|+|v_l|) are bounded, so
|u_i| ≤ CδJ_i/J_T ≤ Cδθ^{T−i} and |v_i| ≤ Cδθ^i. Then the sum is ≤ C'δ, and for small δ the induction closes for all i ≤ T; also |t_i| ≤ C'δ. So for δ =
cε, c small, all points y of this box satisfy d(Φ^ty,Φ^tx) < ε/2 for 0 ≤ t ≤ T. The boxes of different x ∈ S are disjoint, their volumes are ≥
cδ³/J_T, and they lie in a fixed bounded subset of 𝓔. As J_T ≤ C exp(∫₀^Tφ⁺(Φ^tx)dt), this gives Σ_{x∈S}exp(−∫₀^Tφ⁺(Φ^tx)dt) ≤ C_ε for every T, and
𝒫_E(1) ≤ 0. ∎

> **Lemma 2.2** (Poincaré section). Let 𝒫_E(1) < 0 and τ > 0. There are finitely many pairwise disjoint compact discs Σ₁,…,Σ_J ⊂ 𝓔 with smooth
> boundary, of diameter < τ, transversal to H_p up to the boundary, with Σ_j∩K ≠ ∅ and ∂Σ_j∩K = ∅, such that  
> (a) every orbit in K meets ∪Σ_j in each time interval of length τ, and two consecutive points of intersection lie in different discs;  
> (b) every Σ_j is the image κ_j(Σ̃_j) of a closed disc Σ̃_j ⊂ T^∗ℝ with smooth boundary under a symplectic embedding κ_j of a neighbourhood of Σ̃_j
> into a surface in 𝓔 which is transversal to H_p.  
> So (2.7)–(2.11) of [NSZ11] hold, with t_max = τ.

(This is what we need of Proposition 2.1 of [NSZ11] and of the remark after it, for n = 2. They are quoted there from the paper of Bowen and Walters,
which was not opened in this work. We give a proof, because this is the place where the topological dimension of K enters into the construction of
[NSZ11]. Otherwise it is used in this text only for the partitions of §3.6 and in Lemma 3.7.)

*Proof.* We may assume τ ≤ 1. (i) *Plane sets.* Let A ⊂ ℝ² be compact and totally disconnected and let η > 0. Then there are finitely many pairwise
disjoint closed discs with smooth boundary, of diameter < η, whose interiors cover A and each of which meets A. Indeed A has a base of clopen sets, so
it is the disjoint union of finitely many compact sets A_i of diameter < η/2. Let 0 < r < η/4 be so small that the open r-neighbourhoods of the sets
A_i are pairwise disjoint. Take f ∈ C^∞(ℝ²;[0,1]), f = 0 on A, f = 1 outside the r-neighbourhood of A, and a regular value c ∈ (0,1) of f (Sard). Then
{f ≤ c} is a compact surface with smooth boundary {f = c} and contains A in its interior. Each of its finitely many components lies in the
r-neighbourhood of one A_i, so its diameter is < η/2+2r < η. Exactly one of the boundary curves of a component C bounds a closed disc Δ which contains
C, and Δ is the union of C and of the bounded components of ℝ²∖C. As ∂Δ ⊂ C, the disc Δ has the same diameter as C. The boundary curves of different
components are disjoint, so two of these discs Δ are disjoint or one contains the other. The maximal ones cover A with their interiors; those of them
which meet A have the required properties.

(ii) *Flow boxes.* On 𝓔 the kernel of ω is ℝH_p, and H_p ≠ 0. So ω is nondegenerate on every surface in 𝓔 that is transversal to H_p. By Darboux's
theorem every point of K has a neighbourhood in T^∗X which is the image of a cube {|x₁|,|x₂|,|ξ₁|,|ξ₂| < r} ⊂ T^∗ℝ² under a symplectic diffeomorphism
κ̂ with p∘κ̂ = ξ₂; the cube may be taken arbitrarily small, and for D.5 we take it so small that P has its normal form on it. Then Φ^t(κ̂(x₁,x₂;ξ₁,0)) =
κ̂(x₁,x₂+t;ξ₁,0). As K is compact, there are finitely many such maps κ̂_l, with cubes of size r = r_l, for which the images of the cubes of size r_l/2
cover K. Let 0 < τ₀ < τ and τ₀ ≤ r_l/2 for all l. Then every x ∈ K lies on an open disc D⁰ = {κ̂_l(x₁,c;ξ₁,0) : (x₁,ξ₁) in an open round disc} ⊂ 𝓔,
|c| < r_l/2, of arbitrarily small diameter; D⁰ is transversal to H_p, (x₁,ξ₁) are symplectic coordinates on it, and (t,y) ↦ Φ^t(y) is a diffeomorphism
of (−τ₀,τ₀)×D⁰ onto an open subset of 𝓔. (τ₀ does not depend on the size of D⁰.) We take D⁰ so small that all discs Φ^s(D⁰), |s| ≤ τ, have a diameter
< τ. Put τ₁ = τ₀/8. Let B̄ be the closed round disc of radius ϱ around x in the coordinates of D⁰, for a small ϱ > 0. By Proposition 2 the compact set
A = K∩B̄ is totally disconnected. Let D be the disc given by (i), with this A and η < ϱ, whose interior contains x. Then D ⊂ int B̄, and ∂D∩K = ∅,
because the interiors of the disjoint discs in (i) cover A. Since K is compact, there are finitely many such discs D₁,…,D_m, D_i ⊂ D_i⁰, for which the
open sets {Φ^t(y) : |t| < τ₁, y ∈ int D_i} cover K.

(iii) *Disjoint discs.* We construct finite sets ∅ = 𝒮₀ ⊂ 𝒮₁ ⊂ … ⊂ 𝒮_m of pairwise disjoint closed discs; the elements of 𝒮_i have the form Φ^s(B),
where |s| < τ₁ and B is a closed disc in int D_l, l ≤ i. Let 𝒮_{i−1} be constructed. For y ∈ K∩D_i the orbit segment {Φ^t(y) : |t| < τ₁} meets each
element of 𝒮_{i−1} at most once, by the choice of τ₀. So there is s(y) ∈ (−τ₁,τ₁) for which Φ^{s(y)}(y) lies in no element of 𝒮_{i−1}, and the same is
true for Φ^{s(y)}(y') if y' ∈ D_i is close to y. As K∩D_i is compact, there is η > 0, smaller than the distance between K∩D_i and ∂D_i, such that for
every subset B of D_i which has diameter < η and meets K∩D_i there is s ∈ (−τ₁,τ₁) for which Φ^s(B) meets no element of 𝒮_{i−1}. By (i), with this η,
there are pairwise disjoint closed discs B₁,…,B_q ⊂ int D_i with smooth boundaries, each of which meets K, whose interiors cover K∩D_i, and numbers
s₁,…,s_q ∈ (−τ₁,τ₁) such that Φ^{s_l}(B_l) meets no element of 𝒮_{i−1}. The discs Φ^{s_l}(B_l), 1 ≤ l ≤ q, are pairwise disjoint, because (t,y) ↦
Φ^t(y) is injective on (−τ₀,τ₀)×D_i. Let 𝒮_i consist of them and of the elements of 𝒮_{i−1}.

(iv) *Properties.* Let Σ₁,…,Σ_J be the elements of 𝒮_m. The maps Φ^s preserve ω, H_p and K. So Σ_j = Φ^{s_l}(B_l) is transversal to H_p, and (b)
follows from the coordinates of D_i⁰. Σ_j∩K ≠ ∅, because B_l meets K; and ∂Σ_j∩K = ∅, because K∩D_i is covered by the interiors of the disjoint discs
B_l. Let x ∈ K. Then x = Φ^t(y) with |t| < τ₁ and y ∈ K∩int D_i for some i, and y ∈ B_l for some l; so Φ^{s_l−t}(x) lies on ∪Σ_j, and |s_l−t| < 2τ₁.
Hence every orbit in K meets ∪Σ_j in each open time interval of length 4τ₁ < τ. By the choice of τ₀ an orbit which starts on Σ_j does not meet Σ_j
again within a time < τ₀ = 8τ₁. So the next point of intersection lies in another disc. This proves (a). The times at which an orbit meets ∪Σ_j form a
closed discrete set, so the first intersections before and after a point of K, which occur in (2.9) of [NSZ11], exist. By (ii) the chart is κ_j(x₁,ξ₁) =
κ̂_l(x₁,c_j;ξ₁,0) with one of the maps κ̂_l and |c_j| < r_l/2+τ₁ < ¾r_l. So κ̃_j(x₁,x₂;ξ₁,ξ₂) = κ̂_l(x₁,x₂+c_j;ξ₁,ξ₂) is a symplectic map, defined
near Σ̃_j×{0} in T^∗ℝ², with κ̃_j(x₁,0;ξ₁,0) = κ_j(x₁,ξ₁) and p∘κ̃_j = ξ₂ (see (4.1) there); this is the last condition in (2.11). ∎

## 3. The return map

**3.1 Section.** Assume 𝒫(1) < 0. By Lemma 2.2 there are disjoint compact discs Σ₁,…,Σ_J ⊂ p^{−1}(0), transversal to H_p, Σ_j∩K ≠ ∅, ∂Σ_j∩K = ∅, such
that every orbit in K meets ∪Σ_j within a bounded time, each time in another disc than the time before, and symplectic charts κ_j: Σ̃_j → Σ_j, Σ̃_j ⋐
T^∗ℝ ([NSZ11, (2.7)–(2.11)]). The discs can be chosen of small diameter; we take them so small that each of them lies over one coordinate chart of X.
Let U = ⊔\_{j=1}^J T^∗ℝ, with the Euclidean distance in each copy and distance +∞ between different copies; we identify Σ_j with Σ̃_j ⊂ U. Let 𝒯 =
K∩∪Σ_j, a compact subset of U, t_ret(x) > 0 the first return time of x ∈ 𝒯 to ∪Σ_j, and F(x) = Φ^{t_ret(x)}(x). F: 𝒯 → 𝒯 is a homeomorphism and
extends, together with t_ret, to an open neighbourhood D of 𝒯 in U as a smooth symplectic diffeomorphism F: D → F(D), 0 < t_min ≤ t_ret ≤ t_max
([NSZ11, §2.3.1]). A point whose full F-orbit stays in a compact neighbourhood D₁ ⊂ D of 𝒯 has a bounded Φ-orbit, so

(3.1)  {x : Fⁿ(x) ∈ D₁ for all n ∈ ℤ} = 𝒯.

𝒯 is totally disconnected by Proposition 2. F|\_𝒯 is hyperbolic: T_y U = E^u(y)⊕E^s(y), the projections along H_p of E^u_y, E^s_y
of §1.1. Let τ_n(x) = Σ_{i<n}t_ret(F^ix) and S_nψ = Σ_{i<n}ψ∘F^i. Using an adapted norm on the two line bundles we choose
vectors e^u_y ∈ E^u(y), e^s_y ∈ E^s(y), y ∈ 𝒯, of lengths in [C^{−1},C], continuous up to sign, and θ ∈ (0,1) such that
dF_y e^u_y = ±λ^u(y)e^u_{Fy}, dF_y e^s_y = ±λ^s(y)e^s_{Fy}, λ^u ≥ θ^{−1}, λ^s ≤ θ. Put φ_u = log λ^u (Hölder continuous on 𝒯) and
J_n = exp(S_nφ_u) = Π_{i<n}λ^u∘F^i. Then, uniformly in n ≥ 0 and y ∈ 𝒯,

(3.2)  J_n(y) ≍ ‖dFⁿ_y|E^u‖ ≍ exp(∫₀^{τ_n(y)}φ⁺(Φ^ty)dt),  Π_{i<n}λ^s(F^iy) ≍ J_n(y)^{−1},  J_n ≥ θ^{−n}.

(The last ≍ because F preserves area.) Let Λ ≥ 2 and a > 0 be such that λ^u ≤ Λ, 1/λ^s ≤ Λ on 𝒯, ‖dF^{±1}\_x‖ ≤ Λ for dist(x,𝒯) ≤ a, and
|F^{±1}(x)−F^{±1}(y)| ≤ Λ|x−y| for y ∈ 𝒯, |x−y| ≤ a. (F is only locally Lipschitz, because nearby points of D may be mapped into different copies of
T^∗ℝ.) The small constants η₁, η₂, c₀, c₁,… below are always taken so small that all distances to which these bounds are applied are ≤ a.

**3.2 Pressure of the return map.** For ψ ∈ C(𝒯) let Pr(ψ) = lim_{ε→0}limsup_n n^{−1}log sup_SΣ_{x∈S}e^{S_nψ(x)}, S (n,ε)-separated:
max_{0≤i<n}|F^ix−F^ix'| > ε for distinct points.

> **Lemma 3.1.** If c > 𝒫(1), then Pr(−φ_u−c t_ret) ≤ −t_min(c−𝒫(1)) < 0.

*Proof.* Fix ε > 0. There is ε' > 0, depending only on ε, such that if x,x' ∈ 𝒯, n,k ∈ ℕ, τ_n(x),τ_n(x') ∈ [k,k+1) and d(Φ^tx,Φ^tx') ≤ ε' for 0 ≤ t ≤
k+1, then |F^ix−F^ix'| ≤ ε for 0 ≤ i < n. Indeed K∩∪Σ_j lies in the interior of the discs, which are transversal to the flow; so for small ε' a point
of K which is ε'-close to a point of 𝒯 meets ∪Σ_j at a time of modulus ≤ c₁ε', at a point of 𝒯 at distance ≤ c₁ε'. By induction on i, τ_i(x') and
τ_i(x) differ by at most c₁ε' and F^ix', F^ix are c₁ε'-close: the orbit of x' meets ∪Σ_j at time τ_{i+1}(x)+O(ε'), and it does not meet it at any
other time in between, since the orbit of x would then meet ∪Σ_j at a time which is O(ε')-close to this one and different from τ_i(x), τ_{i+1}(x), or
two crossing times of x' would be O(ε')-close, < t_min. (The two orbits are compared afresh at each crossing time τ_i(x), so the errors do not
accumulate, and ε' does not depend on n, k.) Take c₁ε' ≤ ε. Now let S be (n,ε)-separated and S_k = {x ∈ S : τ_n(x) ∈ [k,k+1)}, nt_min−1 ≤ k ≤ nt_max.
By the above, S_k is (k+1,ε')-separated for the flow. By (3.2) and the boundedness of φ⁺, e^{−S_nφ_u(x)} ≤ C exp(−∫₀^{k+1}φ⁺(Φ^tx)dt) on S_k. For
every ε'' > 0 this gives, with C depending on ε', ε'' but not on n, k, Σ_{x∈S_k}e^{−S_nφ_u(x)−cτ_n(x)} ≤ C e^{−ck}e^{(k+1)(𝒫(1)+ε'')}. If ε'' <
c−𝒫(1), summing over k ≥ nt_min−1 gives Σ_{x∈S}e^{S_n(−φ_u−ct_ret)(x)} ≤ C e^{−nt_min(c−𝒫(1)−ε'')}. Let n → ∞, then ε → 0, ε'' → 0. ∎

Consequences. (i) c = 0: Pr(−φ_u) < 0. We have 0 ≤ Pr(0) ≤ 2 log Λ, because points of an (n,ε)-separated set have mutual distances ≥ min(ε,a)Λ^{−n}.
Since −φ_u ≤ −log(1/θ) < 0, s ↦ Pr(−sφ_u) is finite, continuous and strictly decreasing, and it is ≥ 0 at s = 0. Let **s₀ ∈ [0,1)** be its unique
zero. (ii) c = −2β: for 0 < β < |𝒫(1)|/2,

(3.3)  Pr_β := Pr(−φ_u+2βt_ret) < 0.

**3.3 Charts and comparison of orbits.** By [Q1] there are η₀ > 0 and, for y ∈ 𝒯, C² charts Ψ_y: [−η₀,η₀]² → U, uniformly bounded in C² with uniformly
bounded inverses, depending continuously on y in C¹ (up to the signs of e^u_y, e^s_y), with Ψ_y(0) = y, dΨ_y(0) = (e^u_y,e^s_y), Ψ_y(·,0) ∈
W^u_loc(y), Ψ_y(0,·) ∈ W^s_loc(y): if W^u_loc(y) = {y+ue^u_y+g^u(u)e^s_y}, W^s_loc(y) = {y+g^s(v)e^u_y+ve^s_y}, take Ψ_y(u,v) =
y+(u+g^s(v))e^u_y+(v+g^u(u))e^s_y. We write W^u_loc(y) = Ψ_y([−η₀,η₀]×{0}), W^s_loc(y) = Ψ_y({0}×[−η₀,η₀]). The map F̃_y = Ψ_{Fy}^{−1}∘F∘Ψ_y is
defined on [−η₀',η₀']² with η₀' ∈ (0,η₀) independent of y. By invariance of the local manifolds it preserves both axes near 0, hence, by Taylor's
formula in u (resp. v),

(3.4)  F̃_y(u,v) = ( u(±λ^u(y)+O(|u|+|v|)), v(±λ^s(y)+O(|u|+|v|)) ), uniformly in y.

> **Lemma 3.2.** There are η₁ ∈ (0,η₀'), C₁ and θ₁ ∈ (θ,1) such that the following holds. Let y ∈ 𝒯, y_i = F^iy, n ≥ 0, 0 ≤ σ ≤ 1/(n+1), and let
> x_i = Ψ_{y_i}(u_i,v_i), |u_i|,|v_i| ≤ η₁, 0 ≤ i ≤ n, satisfy |x_{i+1}−F(x_i)| ≤ σ for 0 ≤ i < n. Then  
> (a) |u_i| ≤ C₁(θ₁^{n−i}|u_n|+σ), |v_i| ≤ C₁(θ₁^i|v₀|+σ);  
> (b) |u₀| ≤ C₁(J_n(y)^{−1}|u_n|+σ), |v_n| ≤ C₁(J_n(y)^{−1}|v₀|+σ);  
> (c) |u_n| ≤ C₁J_n(y)(|u₀|+σ), |v₀| ≤ C₁J_n(y)(|v_n|+σ).

*Proof.* Let η_i = |u_i|+|v_i|. By (3.4), u_{i+1} = u_i(±λ^u(y_i)+O(η_i))+O(σ), v_{i+1} = v_i(±λ^s(y_i)+O(η_i))+O(σ). If η₁ is small,
|u_i| ≤ θ₁|u_{i+1}|+Cσ and |v_{i+1}| ≤ θ₁|v_i|+Cσ; iteration gives (a), and then Σ_iη_i ≤ C+Cnσ ≤ C. So all products
Π(1+O(η_i)) are bounded above and below. Iterating |u_i| ≤ λ^u(y_i)^{−1}(1+Cη_i)(|u_{i+1}|+Cσ) gives
|u₀| ≤ CJ_n^{−1}|u_n|+CσΣ_iJ_{i+1}(y)^{−1} ≤ C(J_n^{−1}|u_n|+σ). Iterating |u_{i+1}| ≤ λ^u(y_i)(1+Cη_i)|u_i|+Cσ gives
|u_n| ≤ CJ_n(|u₀|+σΣ_iJ_{i+1}^{−1}) ≤ CJ_n(|u₀|+σ). The estimates for v are the same with time reversed and (3.2). ∎

(3.5) *Bounded distortion.* If x,y ∈ 𝒯 and F^ix ∈ Ψ_{F^iy}([−η₁,η₁]²) for 0 ≤ i ≤ n, then |S_{n+1}φ_u(x)−S_{n+1}φ_u(y)| ≤ C, by (a) with σ = 0 and the
Hölder continuity of φ_u.

**3.4 Bracket and shadowing.**

> **Lemma 3.3.** (i) There are η_b > 0 and C_b such that for y,y' ∈ 𝒯, |y−y'| ≤ η_b, the curves W^s_loc(y) and W^u_loc(y') meet in exactly one
> point [y,y']; [y,y'] ∈ 𝒯 and |[y,y']−y|+|[y,y']−y'| ≤ C_b|y−y'|. (ii) For every η > 0 there is η' > 0 such that if y₀,…,y_n ∈ 𝒯 and
> |F(y_i)−y_{i+1}| ≤ η' for i < n, then there is y ∈ 𝒯 with |F^iy−y_i| ≤ η for 0 ≤ i ≤ n.

*Proof.* (i) Existence, uniqueness and the estimate follow from uniform transversality and continuity of the local manifolds. The forward orbit of
[y,y'] stays close to that of y and the backward orbit stays close to that of y' (if η₀ is small), so it stays in D₁ and [y,y'] ∈ 𝒯 by (3.1). (ii) Let
ω(η') → 0 denote a modulus of continuity of y ↦ Ψ_y in C¹, ω(η') ≥ η'. Define x₀ = y₀, x_{i+1} = [y_{i+1},F(x_i)]. Claim: x_i = Ψ_{y_i}(0,a_i) with
|a_i| ≤ Cω(η') and |x_{i+1}−F(x_i)| ≤ Cω(η'). By (3.4), F(x_i) = Ψ_{Fy_i}(0,a_i') with |a_i'| ≤ θ₁|a_i|. As |F(y_i)−y_{i+1}| ≤ η', F(x_i) =
Ψ_{y_{i+1}}(u,v) with |u| ≤ Cω(η'), |v| ≤ θ₁|a_i|+Cω(η'). In the chart Ψ_{y_{i+1}} the curve W^u_loc(F(x_i)) is a graph over the u-axis with slope ≤
1, so it meets {u = 0} at a point x_{i+1} with |x_{i+1}−F(x_i)| ≤ Cω(η'), |a_{i+1}| ≤ θ₁|a_i|+Cω(η'), which proves the claim by induction (for η'
small all points stay in the domains considered). Put y = F^{−n}(x_n) ∈ 𝒯. For m ≥ i+1, x_m and F(x_{m−1}) lie on the same local unstable manifold
W^u_loc(F(x_{m−1})), so |F^{−(m−i)}x_m−F^{−(m−1−i)}x_{m−1}| ≤ Cθ₁^{m−i}ω(η'). Summing over m = i+1,…,n, |F^iy−x_i| ≤ Cω(η'), and |F^iy−y_i| ≤ C'ω(η')
≤ η for small η'. ∎

**3.5 Distances to the stable and unstable sets.** For small η₃ ∈ (0,η₀) put T_− = ∪\_{y∈𝒯}Ψ_y({0}×[−η₃,η₃]) (stable set), T_+ =
∪\_{y∈𝒯}Ψ_y([−η₃,η₃]×{0}) (unstable set), d_±(ρ) = min(1,dist(ρ,T_±)). These are compact sets containing 𝒯.

> **Lemma 3.4.** For a suitable η₃ there are η₂ > 0, n₀ and C₂ such that: if n ≥ n₀, 0 ≤ σ ≤ min(η₂,1/(n+1)) and ρ₀,…,ρ_n ∈ B(𝒯,η₂) satisfy
> |ρ_{i+1}−F(ρ_i)| ≤ σ, then  
> (a) d_+(ρ_n) ≤ C₂(θ₁ⁿd_+(ρ₀)+σ), (b) d_−(ρ₀) ≤ C₂(θ₁ⁿd_−(ρ_n)+σ).
> Moreover (c) dist(ρ,𝒯) ≤ C₂(d_+(ρ)+d_−(ρ)) for ρ ∈ B(𝒯,η₂).

*Proof.* Choose y_i' ∈ 𝒯 with |ρ_i−y_i'| ≤ η₂. Then |F(y_i')−y_{i+1}'| ≤ (Λ+2)η₂, so by Lemma 3.3(ii) there is y ∈ 𝒯 with |ρ_i−F^iy| ≤ η₄ for 0 ≤ i ≤
n, where η₄ → 0 as η₂ → 0. The constants are fixed in the order η₃, n₀, η₄, η₂; C below does not depend on them.

(b) Let z ∈ T_− be a point nearest to ρ_n: |z−ρ_n| = dist(ρ_n,T_−) ≤ η₂, z ∈ W^s_loc(y''), |z−y''| ≤ Cη₃. Then |y''−Fⁿy| ≤ Cη₃+η₂+η₄ ≤ η_b. Let c =
[y'',Fⁿy] ∈ 𝒯 and y^∗ = F^{−n}c ∈ 𝒯. As c ∈ W^u_loc(Fⁿy), |F^iy^∗−F^iy| ≤ Cθ₁^{n−i}|c−Fⁿy| ≤ Cθ₁^{n−i}(η₃+η₂+η₄). Hence, if η₃, η₄, η₂ are small, ρ_i =
Ψ_{F^iy^∗}(u_i,v_i) with |u_i|,|v_i| ≤ η₁, and Lemma 3.2(a) gives |u₀| ≤ C₁(θ₁ⁿ|u_n|+σ). Both z and c lie on W^s_loc(y''), at distance ≤ C(η₃+η₂+η₄),
so z lies on the local stable manifold of c: z = Ψ_c(0,v_z). Therefore |u_n| ≤ C|ρ_n−z| = C dist(ρ_n,T_−). Finally |v₀| ≤ C|ρ₀−y^∗| ≤
C(η₄+θ₁ⁿ(η₃+η₂+η₄)) ≤ η₃ if n ≥ n₀(η₃) and η₄, η₂ are small compared with η₃. So Ψ_{y^∗}(0,v₀) ∈ T_− and dist(ρ₀,T_−) ≤ C|u₀|, which is (b); no
truncation at 1 occurs since dist(ρ_i,T_±) ≤ η₂ < 1.

(a) Let z ∈ T_+ be nearest to ρ₀, z ∈ W^u_loc(y''), |z−y''| ≤ Cη₃, c = [y,y''] ∈ W^s_loc(y)∩W^u_loc(y''). Then |F^ic−F^iy| ≤ Cθ₁^i(η₃+η₂+η₄), ρ_i =
Ψ_{F^ic}(u_i,v_i) with |u_i|,|v_i| ≤ η₁, |v_n| ≤ C₁(θ₁ⁿ|v₀|+σ), |v₀| ≤ C|ρ₀−z| because z ∈ W^u_loc(c), and |u_n| ≤ C|ρ_n−Fⁿc| ≤ η₃ for n ≥ n₀. So
dist(ρ_n,T_+) ≤ C|v_n|, which is (a).

(c) Let z_± ∈ T_± be nearest to ρ, z_− ∈ W^s_loc(y_−), z_+ ∈ W^u_loc(y_+), c = [y_−,y_+] ∈ 𝒯. In the chart Ψ_c, z_− = (0,v), z_+ = (u,0), so |u|+|v| ≤
C|z_+−z_−| ≤ C(d_+(ρ)+d_−(ρ)) and dist(ρ,𝒯) ≤ |ρ−z_−|+|z_−−c| ≤ C(d_+(ρ)+d_−(ρ)). ∎

**3.6 Coverings.** Since 𝒯 is compact and totally disconnected it has a finite partition 𝒬 into clopen sets of diameter as small as we like. We fix 𝒬
so fine that two points of the same atom satisfy x ∈ Ψ_y([−η₁,η₁]²). Let δ_𝒬 > 0 be the smallest distance between different atoms, 𝒬ⁿ = {nonempty sets
Q₀∩F^{−1}Q₁∩…∩F^{−(n−1)}Q_{n−1}}, 𝒬⁰ = {𝒯}. If one point x_A is chosen in each A ∈ 𝒬ⁿ, the set {x_A} is (n,δ_𝒬/2)-separated. Hence for every ψ ∈ C(𝒯)
and ε > 0

(3.6)  Σ_{A∈𝒬ⁿ} sup_A e^{S_nψ} ≤ C_ε e^{n(Pr(ψ)+ε)}, n ≥ 0.

In particular for **s > s₀**: Z_n(s) := Σ_{A∈𝒬ⁿ}sup_AJ_n^{−s} ≤ C_s e^{−c_sn} with c_s > 0. Let 𝒩(Y,r) be the least number of balls of radius r that
cover Y ⊂ U, and J_A = inf_AJ_n for A ∈ 𝒬ⁿ; by (3.5), J_n ≤ CJ_A on A.

> **Lemma 3.5.** Let s > s₀. There are constants C_s, c₀ > 0 such that for 0 < r ≤ c₀:  
> (i) 𝒩(𝒯,r) ≤ C_s r^{−2s}; and 𝒩(A,r) ≤ C_s r^{−s}(rJ_A)^{−s} for A ∈ 𝒬ⁿ, if J_A ≤ c₀/r;  
> (ii) 𝒩(Y,r) ≤ C_s(ℓ/r)^s for r ≤ ℓ ≤ c₀, y ∈ 𝒯 and Y = 𝒯∩Ψ_y([−ℓ,ℓ]×[−r,r]).

*Proof.* For x ∈ 𝒯 let n(x) and m(x) be the least integers ≥ 0 with J_{n(x)}(x) ≥ 1/r and J_{m(x)}(F^{−m(x)}x) ≥ 1/r; these two values of J are then ≤
Λ/r. For m,n ≥ 0 let B_{m,n}(x) = {x' ∈ 𝒯 : F^ix' and F^ix are in the same atom for −m ≤ i ≤ n}. By Lemma 3.2(b) with σ = 0, applied on [0,n] and on
[−m,0] in the charts at F^ix,

(3.7)  |x'−x| ≤ C(J_n(x)^{−1}+J_m(F^{−m}x)^{−1}) for x' ∈ B_{m,n}(x).

(i) The first statement is the case n = 0 of the second. Let A ∈ 𝒬^q, CJ_A < 1/r, so that n(x) > q for x ∈ A. The sets B_{m(x),n(x)}(x), x ∈ A, cover
A and have diameter ≤ Cr. Such a set is determined by m = m(x), n = n(x), by the word of F^{−m}x in 𝒬^m, and by the word of F^qx in 𝒬^{n−q+1} (the
letters 0,…,q−1 are those of A). The first word belongs to an atom A' of 𝒬^m with sup_{A'}J_m^{−s} ≥ (r/Λ)^s; the number of such atoms is ≤
(Λ/r)^sZ_m(s). For the second word, J_{n−q}(F^qx) = J_n(x)/J_q(x) ≤ Λ/(rJ_A), so the number of possibilities is ≤ #𝒬·(Λ/(rJ_A))^sZ_{n−q}(s). Summing
over m and n gives (i); a set of diameter Cr is covered by a bounded number of balls of radius r.

(ii) Let c₁ > 0 be a small constant, k ≥ 0 the largest integer with J_k(y) ≤ c₁/ℓ and k' ≥ 0 the largest with J_{k'}(F^{−k'}y) ≤ c₁/r (c₀ ≤ c₁).
Claim: if y' ∈ Y, then F^iy' and F^iy are in the same atom for −k' ≤ i ≤ k. We show |F^iy'−F^iy| < δ_𝒬 by induction on |i|. For 0 ≤ i < k, if this
holds up to i, then in the charts at F^jy Lemma 3.2(b),(c) with σ = 0 give |u_i| ≤ C₁J_i(y)ℓ ≤ C₁c₁ and |v_i| ≤ C₁r ≤ C₁c₁, so |F^{i+1}y'−F^{i+1}y| ≤
ΛCc₁ < δ_𝒬 if c₁ is small. For negative i the argument is the same: |v_{−i}| ≤ C₁J_i(F^{−i}y)r ≤ C₁c₁, |u_{−i}| ≤ C₁ℓ. By (3.5), J_k(y') ≍ J_k(y) ≍
c₁/ℓ and J_{k'}(F^{−k'}y') ≍ c₁/r for y' ∈ Y; for c₁ small n(y') > k. By (3.7) the sets B_{k',n(y')}(y'), y' ∈ Y, have diameter ≤ Cr, and they cover
Y. Such a set is determined by n = n(y') and the word of F^ky' in 𝒬^{n−k+1}, for which J_{n−k}(F^ky') = J_n(y')/J_k(y') ≤ Cℓ/r. The number of
possibilities is ≤ Σ_n#𝒬·(Cℓ/r)^sZ_{n−k}(s) ≤ C_s(ℓ/r)^s. ∎

For ρ ∈ U, σ > 0, W ⊂ D and n ≥ 0 let 𝓔_n(ρ) = 𝓔_n(ρ;σ,W) be the set of end points ρ_n of sequences ρ₀,…,ρ_n with |ρ₀−ρ| < σ, ρ_i ∈ W for i < n, and
|ρ_{i+1}−F(ρ_i)| < σ for i < n.

> **Lemma 3.6.** Let s > s₀. There are C_s, c₀ > 0 such that if W ⊂ B(𝒯,η₂), 0 < σ ≤ r, Λⁿr ≤ c₀, n ≥ 1, (n+1)σ ≤ 1, y ∈ 𝒯 and |ρ−y| ≤ r, then
> |B(𝒯,r)∩𝓔_n(ρ)| ≤ C_s r²J_n(y)^s (|·| = area).

*Proof.* Let ρ' = ρ_n ∈ B(𝒯,r)∩𝓔_n(ρ) with a sequence (ρ_i), and y' ∈ 𝒯 with |ρ'−y'| ≤ r. Then |ρ₀−y| ≤ 2r and |ρ_i−F^iy| ≤ Λ^i(2r)+σ(1+Λ+…+Λ^{i−1}) ≤
CΛⁿr ≤ Cc₀. So Lemma 3.2 applies in the charts at F^iy: by (b), (c) ρ_n = Ψ_{Fⁿy}(u_n,v_n) with |u_n| ≤ CJ_n(y)r, |v_n| ≤ C(J_n(y)^{−1}r+σ) ≤ Cr.
Hence y' ∈ 𝒯∩Ψ_{Fⁿy}([−Cℓ,Cℓ]×[−Cr,Cr]), ℓ = J_n(y)r ≤ Λⁿr. By Lemma 3.5(ii) the set of these y' is covered by C_s(ℓ/r)^s = C_sJ_n(y)^s balls of
radius r, and ρ' lies in the union of the concentric balls of radius 2r. ∎

**3.7 Comparison of s₀ with d.**

> **Lemma 3.7.** s₀ ≤ d, that is, dim_H K ≥ 2s₀+1.

*Proof.* If s₀ = 0, the claim is dim_H K ≥ 1, which holds because K contains an orbit, and dp ≠ 0. Let s₀ > 0 and 0 < ε < 1. By the variational
principle and Pr(−s₀φ_u) = 0 there is an ergodic F-invariant probability measure μ on 𝒯 with 𝗵−s₀χ ≥ −ε, where 𝗵 = h_μ(F) and χ = ∫φ_udμ ≥ log(1/θ) > 0.
Choose a finite clopen partition 𝒬 with h_μ(F,𝒬) ≥ 𝗵−ε; the partition of §3.6 has this property, because by (3.7) it is a generator. For y ∈ 𝒯 let
|·|\_y be the norm |ae^u_y+be^s_y|\_y = max(|a|,|b|) on T_yU; then ‖dF_y‖ = λ^u(y) and ‖dF^{−1}\_{Fy}‖ = λ^s(y)^{−1} for these norms. By the ergodic
theorem and (3.2), for μ-a.e. x there is C_x with Π_{i<n}(λ^u(F^ix)+ε_∗) ≤ C_xe^{n(χ+ε)} and Π_{1≤i≤n}(λ^s(F^{−i}x)^{−1}+ε_∗) ≤ C_xe^{n(χ+ε)} for all
n ≥ 0, if ε_∗ > 0 is small. If x' ∈ 𝒯 and |F^jx'−F^jx| is small (depending on ε_∗) for 0 ≤ j < i, then |F^ix'−F^ix| ≤ CΠ_{j<i}(λ^u(F^jx)+ε_∗)|x'−x|.
Hence there is c_x > 0 such that |x'−x| ≤ c_xe^{−n(χ+ε)}, x' ∈ 𝒯, implies |F^ix'−F^ix| < δ_𝒬 for 0 ≤ i ≤ n, and similarly for −n ≤ i ≤ 0. So
B(x,c_xe^{−n(χ+ε)})∩𝒯 is contained in the atom of ∨\_{|i|≤n}F^{−i}𝒬 which contains x, and by the Shannon–McMillan–Breiman theorem, in the two-sided
form proved below, μ(B(x,c_xe^{−n(χ+ε)})) ≤ e^{−2n(𝗵−2ε)} for n ≥ n(x). Therefore liminf_{r→0}log μ(B(x,r))/log r ≥ 2(𝗵−2ε)/(χ+ε) ≥ 2(s₀χ−3ε)/(χ+ε)
for μ-a.e. x, and the right-hand side tends to 2s₀ as ε → 0, uniformly in χ ≥ log(1/θ). In a flow box, K is the image of 𝒯×(−ε',ε') under a smooth
diffeomorphism (x,t) ↦ Φ^t(x), and ν = μ×dt satisfies ν(B((x,t),r)) ≤ 2rμ(B(x,r)). So for every κ < 1+2(s₀χ−3ε)/(χ+ε) there are r₀ > 0 and a set Y =
Y₀×(−ε',ε'), Y₀ ⊂ 𝒯 closed, with ν(Y) > 0 and ν(B(y,r)) ≤ r^κ for y ∈ Y, 0 < r < r₀. If Y is covered by sets U_i, each of which contains a point y_i
of Y and has a diameter < r_i < r₀, then 0 < ν(Y) ≤ Σ_iν(B(y_i,r_i)) ≤ Σ_ir_i^κ. So the κ-dimensional Hausdorff measure of Y is positive, and dim_H K
≥ κ. As κ can be taken arbitrarily close to 1+2s₀, the lemma follows. ∎

*The two-sided form* of the Shannon–McMillan–Breiman theorem. (The proof is that of the one-sided theorem, for which see also Section 4 of
arXiv:1107.1149.) Let A_n(x) be the atom of ∨\_{|i|≤n}F^{−i}𝒬 containing x; the claim is −(2n+1)^{−1}log μ(A_n(x)) → h_μ(F,𝒬) for μ-a.e. x. Since
A_n(x) is the image under Fⁿ of the atom of ∨\_{0≤i≤2n}F^{−i}𝒬 containing F^{−n}x, the chain rule for conditional probabilities gives −log μ(A_n(x)) =
Σ_{|i|≤n}f_{n−i}(F^ix), where f_k = −log μ(A|𝒜_k) on A ∈ 𝒬 and 𝒜_k is the finite algebra generated by ∨\_{1≤i≤k}F^{−i}𝒬. By Lévy's theorem f_k
converges a.e. to a function f: 𝒯 → [0,∞]. Moreover sup_kf_k ∈ L¹(μ). Indeed, let A ∈ 𝒬, λ > 0, and let E_k ∈ 𝒜_k be the set where −log μ(A|𝒜_k) > λ
and −log μ(A|𝒜_j) ≤ λ for j < k. The sets E_k are disjoint, so μ(A∩{sup_kf_k > λ}) = Σ_k∫\_{E_k}μ(A|𝒜_k)dμ ≤ e^{−λ}Σ_kμ(E_k) ≤ e^{−λ}. Hence f_k → f
in L¹, and ∫f dμ = lim_k∫f_kdμ = h_μ(F,𝒬). Put g_k = sup_{m≥k}|f_m−f|, so g_k → 0 a.e. and in L¹. For fixed k the difference between
Σ_{|i|≤n}f_{n−i}(F^ix) and Σ_{|i|≤n}f(F^ix) is at most Σ_{|i|≤n}g_k(F^ix)+Σ_{n−k<i≤n}g₀(F^ix). After division by 2n+1 and n → ∞ the first sum tends to
∫g_kdμ by Birkhoff's theorem for F and F^{−1}, the second one to 0 (as g₀ ∈ L¹), and ∫g_kdμ → 0 as k → ∞.

(Together with Lemma 3.5(i), Lemma 3.7 gives dim_H K = dim_M^+ K = 2s₀+1; only the inequality of the lemma is needed.)

## 5. The counting theorem

In this section F, 𝒯, t_ret, φ_u, s₀, Pr_β are as in §3, H = L²(ℝ)^J, and V_h, 𝒱 are as in §4 or D.1; in particular 𝒱 = B(𝒯,η₂/(4Λ)) with η₂ as in
Lemma 3.4, so that 𝒱 and F(𝒱) lie in B(𝒯,η₂/2). The only information about P(h) that is used is (R2), (R3) and the holomorphy of 𝐌. (In the proof by
Appendix D, (R1)–(R3) are (1)–(3) of Proposition D; there is no M, h₀(M) is h₀, and item 4 of §5.4 is only the choice of L.)

> **Theorem 5.** Let 0 < γ < β < |𝒫(1)|/2, R₁ > 0. There are ε₀ > 0, L > 0 and a bounded open rectangle Ω ⊃ [−R₁,R₁]+i[−γ,0], depending only on F,
> t_ret, 𝒯, β, γ, R₁, such that the following holds. Let 𝐌(ζ) = V_hOp(b_ζ)+𝐑(ζ), ζ ∈ Ω, be operators on H, holomorphic in ζ,
> with range and corange in a finite-dimensional space that does not depend on ζ (but may depend on h), such that, uniformly in ζ ∈ Ω and h, supp b_ζ
> ⊂ W₀ for a fixed compact set W₀ ⊂ 𝒱, b_ζ is bounded in S_{0+}, |b_ζ| ≤ e^{−Im ζ t_ret}+C_bh^{1/2}, and ‖𝐑(ζ)‖\_HS ≤ C_Rh^L. Then there are C' and h₀ >
> 0 such that det(I−𝐌(ζ)) has at most C'h^{−s₀+ε₀} zeros, counted with multiplicity,
> in [−R₁,R₁]+i[−γ,0], for 0 < h < h₀.

C' and h₀ depend on V_h, W₀, C_b, C_R and the bounds of b_ζ in S_{0+}, hence, in the application, on M; but ε₀, L, Ω do not. If s₀ < ε₀, in particular
if s₀ = 0, the theorem says that there are no zeros at all for small h.

*Idea of the proof.* Let n = ϑ log(1/h) with a small ϑ > 0. Zeros of det(I−𝐌(ζ)) are zeros of det(I−𝐌(ζ)^{2n}), and by Jensen's formula their number
is at most a constant times sup_{ζ∈Ω}‖Ξ𝐌(ζ)ⁿΞ^{−1}‖²_HS, Ξ any invertible operator. A suitable positive operator Ξ restricts this norm to phase space
points at distance ≤ h^{1/2−} from 𝒯, a set of area about h^{1−s₀}. A coherent state at such a point is mapped by 𝐀(ζ)ⁿ to a state which is stretched
by the factor J_n and multiplied by at most e^{βS_nt_ret}. Counting the pairs (initial point, end point) with the covering estimates of §3.6 gives
h^{−s₀}Σ_A sup_A e^{S_n(−φ_u+2βt_ret)}, that is h^{−s₀}e^{nPr_β} = h^{−s₀+ϑ|Pr_β|}, up to small losses in the exponent.

**5.1 Coherent states.** For ρ = (x₀,ξ₀) ∈ ℝ², T(ρ) = exp(i(ξ₀x−x₀hD)/h), φ₀(x) = (πh)^{−1/4}e^{−x²/2h}, φ_ρ = T(ρ)φ₀; for ρ ∈ U, φ_ρ ∈ H sits in the
component of ρ. Then (2πh)^{−1}∫\_U|φ_ρ⟩⟨φ_ρ|dρ = I. For a bounded measurable w ≥ 0 put T(w) = (2πh)^{−1}∫\_Uw(ρ)|φ_ρ⟩⟨φ_ρ|dρ, a bounded operator, inf
w ≤ T(w) ≤ sup w. If inf w > 0, it is positive and invertible, and we put Ξ = T(w)^{1/2}.

> **Lemma 5.1.** Let w be measurable, 0 < inf w ≤ sup w < ∞. Then T(w)^{−1} ≤ T(1/w), and for every bounded operator A on H,
> ‖ΞAΞ^{−1}‖²_HS ≤ (2πh)^{−2}∬(w(ρ')/w(ρ))|⟨Aφ_ρ,φ_ρ'⟩|²dρdρ'.

*Proof.* Let v ∈ H, u = T(w)^{−1}v. By the resolution of the identity and the Cauchy–Schwarz inequality, ⟨T(w)^{−1}v,v⟩ = ⟨u,v⟩ =
(2πh)^{−1}∫⟨u,φ_ρ⟩⟨φ_ρ,v⟩dρ ≤ ⟨T(w)u,u⟩^{1/2}⟨T(1/w)v,v⟩^{1/2}, and ⟨T(w)u,u⟩ = ⟨v,T(w)^{−1}v⟩. This is the first claim. Then ‖ΞAΞ^{−1}‖²_HS =
tr(ΞAT(w)^{−1}A^∗Ξ) ≤ tr(ΞAT(1/w)A^∗Ξ) = (2πh)^{−1}∫w(ρ)^{−1}‖ΞAφ_ρ‖²dρ and ‖ΞAφ_ρ‖² = ⟨T(w)Aφ_ρ,Aφ_ρ⟩ = (2πh)^{−1}∫w(ρ')|⟨Aφ_ρ,φ_ρ'⟩|²dρ'. ∎

No regularity of w is needed.

**5.2 Off-diagonal decay.** Let 0 < ε < 1/32, **σ = h^{1/2−ε}**, 𝐀 = 𝐀(ζ) = V_hOp(b_ζ). Let W₀ ⊂ 𝒱 be the compact set that contains all supp b_ζ and W =
B(W₀,σ), contained in 𝒱 for small h. All O(h^∞) below are uniform in ζ ∈ Ω. (𝓔_n(ρ) and {(ρ,ρ') : ρ' ∈ 𝓔_n(ρ)} are open sets, hence measurable.)

> **Lemma 5.2.** (i) For all N, |⟨𝐀φ_ρ,φ_ρ'⟩| ≤ C_Nh^N(1+|ρ|+|ρ'|)^{−N} unless ρ ∈ W and |ρ'−F(ρ)| < σ.  
> (ii) Let 1 ≤ n ≤ C log(1/h). Then |⟨𝐀ⁿφ_ρ,φ_ρ'⟩| ≤ C_Nh^N(1+|ρ|+|ρ'|)^{−N} for all N unless ρ' ∈ 𝓔_n(ρ) = 𝓔_n(ρ;σ,W) (defined before Lemma 3.6).

*Proof.* (i) If ρ ∉ W, the distance from ρ to supp b_ζ is ≥ σ = h^{1/2−ε} and Op(b_ζ)φ_ρ = O(h^∞(1+|ρ|)^{−∞}), since b_ζ ∈ S_{0+} and φ_ρ is
concentrated at scale h^{1/2} near ρ. Let ρ ∈ W. Take χ_ρ ∈ S_{1/2−ε} equal to 1 on B(ρ,cσ) and supported in B(ρ,2cσ), with c small. Then φ_ρ =
Op(χ_ρ)φ_ρ+O(h^∞), and by Egorov's theorem 𝐀Op(χ_ρ) = Op(c_ρ)V_h+O(h^∞) with c_ρ ∈ S_{1/2−ε} supported in F(B(ρ,2cσ)) ⊂ B(F(ρ),σ/2). If |ρ'−F(ρ)| ≥ σ,
then Op(c_ρ)^∗φ_ρ' = O(h^∞(1+|ρ'|)^{−∞}). In both cases the decay in ρ' for |ρ'| → ∞ follows from V_h = Op(χ₁)V_hOp(χ₂)+O_{𝒮'→𝒮}(h^∞).

(ii) For large |ρ| or |ρ'| use 𝐀φ_ρ = O(h^∞(1+|ρ|)^{−∞}), 𝐀^∗φ_ρ' = O(h^∞(1+|ρ'|)^{−∞}) and ‖𝐀‖ ≤ C₀ (see (5.1)). So let ρ,ρ' be bounded. Let u_i =
𝐀^iφ_ρ, let 1_i be the indicator function of 𝓔_i(ρ), and m_i = (2πh)^{−1}∫(1−1_i(ρ'))|⟨u_i,φ_ρ'⟩|²dρ' = ⟨T(1−1_i)u_i,u_i⟩. As 0 ≤ T(1−1_i) ≤ I,
‖T(1−1_i)u_i‖² ≤ m_i. We have u_{i+1} = 𝐀T(1_i)u_i+𝐀T(1−1_i)u_i, and if ρ' ∉ 𝓔_{i+1}(ρ), then ⟨𝐀T(1_i)u_i,φ_ρ'⟩ =
(2πh)^{−1}∫\_{𝓔_i(ρ)}⟨u_i,φ_ϱ⟩⟨𝐀φ_ϱ,φ_ρ'⟩dϱ = O(h^∞)‖u_i‖ by (i), because for ϱ ∈ 𝓔_i(ρ) either ϱ ∉ W or |ρ'−F(ϱ)| ≥ σ. Hence m_{i+1}^{1/2} ≤
C₀m_i^{1/2}+O(h^∞)C₀^i. Since m₀ = O(h^∞) and C₀ⁿ is bounded by a power of h^{−1}, m_i = O(h^∞) for all i ≤ n, and the same decomposition gives
⟨u_n,φ_ρ'⟩ = O(h^∞) pointwise for ρ' ∉ 𝓔_n(ρ). ∎

Since Op(b_ζ)^∗Op(b_ζ) = Op(|b_ζ|²)+O(h^{1−}), the sharp Gårding inequality and (R3) give, for Im ζ > −β and h < h₀(M),

(5.1)  ‖𝐀(ζ)‖ ≤ sup|b_ζ|+o(1) ≤ C₀ := e^{βt_max}+1,  and  ‖𝐀(ζ)‖ ≤ e^{−t_min Im ζ}+o(1) for Im ζ ≥ 0.

**C₀ does not depend on M.**

**5.3 Propagation of squeezed states.** For κ ∈ SL(2,ℝ) let Met(κ) be a metaplectic operator quantizing κ, and ψ_{ρ,κ} = T(ρ)Met(κ)φ₀ (in the
component of ρ). ‖κ‖ denotes the largest singular value.

> **Lemma 5.3.** (i) |⟨ψ_{ρ,κ},φ_ρ'⟩|² ≤ 2/(‖κ‖+‖κ‖^{−1}) ≤ 2/‖κ‖ for all ρ,ρ'.  
> (ii) For ρ ∈ 𝒱 and ‖κ‖ ≤ h^{−1/4} there is a real θ' = θ'(ρ,κ,h) with ‖𝐀(ζ)ψ_{ρ,κ}−b_ζ(ρ)e^{iθ'}ψ_{F(ρ),dF_ρκ}‖ ≤ C_{M,ε}h^{1/2−ε}‖κ‖³.

*Proof.* (i) Write κ = k₁diag(s,s^{−1})k₂ with rotations k₁,k₂ and s = ‖κ‖. Met(k)φ₀ is a multiple of φ₀ for a rotation k, so the left-hand side is
|⟨Met(diag(s,s^{−1}))φ₀,T(X)φ₀⟩|² for some X ∈ ℝ², an explicit Gaussian in X with maximum 2/(s+s^{−1}) at X = 0.

(ii) Let q ∈ S(1), and let all derivatives of q of order < m vanish at 0, where m ≤ 3. Since Met(κ)^∗Op(q)Met(κ) = Op(q∘κ), rescaling by h^{1/2} shows

(5.2)  ‖Op(q)Met(κ)φ₀‖ ≤ C(h^{1/2}‖κ‖)^m if h^{1/2}‖κ‖ ≤ 1:

the symbol X ↦ q(h^{1/2}κX) divided by (h^{1/2}‖κ‖)^m is bounded in the class of symbols with derivatives O((1+|X|)^m), and its quantization with h =
1 is applied to a fixed Schwartz function. In the same way, (Op(b_ζ)−b_ζ(ρ))ψ_{ρ,κ} = O(h^{1/2−ε}‖κ‖), as b_ζ ∈ S_{0+} (b_ζ = 0 outside W₀). It
remains to treat V_h. F_ρ(X) = (dF_ρ)^{−1}(F(ρ+X)−F(ρ)) is symplectic near X = 0 and F_ρ(X) = X+O(|X|²). The maps F_ρ^t(X) = t^{−1}F_ρ(tX), 0 < t ≤ 1,
F_ρ⁰ = id, form a smooth family of symplectic maps, tangent to the identity at 0; so there are Hamiltonians q^t_ρ with ∂\_tF_ρ^t = dF_ρ^t·H_{q^t_ρ}
and q^t_ρ(X) = O(|X|³). Let U^t be the unitary operators generated by Op(χq^t_ρ), χ a cutoff equal to 1 near 0 (U⁰ = I, hD_tU^t+U^tOp(χq^t_ρ) = 0; so
U^t quantizes F_ρ^t near 0). By (5.2), ‖(U¹−I)Met(κ)φ₀‖ ≤ h^{−1}sup_t‖Op(χq_ρ^t)Met(κ)φ₀‖ ≤ Ch^{1/2}‖κ‖³. The operator Met(dF_ρ)^∗T(F(ρ))^∗V_hT(ρ) is
an FIO which quantizes F_ρ near 0 and is microlocally unitary there, as is U¹; so near 0 it equals U¹Op(a_ρ) ([Q4]), where a_ρ is a constant phase
factor times an element of S(1) and |a_ρ| = 1+O(h), and by (5.2) Op(a_ρ)Met(κ)φ₀ = a_ρ(0)Met(κ)φ₀+O(h^{1/2}‖κ‖). Since Met(κ)φ₀ is concentrated in |X|
≤ h^{1/2−ε}‖κ‖ → 0 up to O(h^∞), the microlocal identities near 0 may be applied to it, and V_hψ_{ρ,κ} =
a_ρ(0)T(F(ρ))Met(dF_ρ)Met(κ)φ₀+O(h^{1/2}‖κ‖³). All constructions are uniform for ρ ∈ 𝒱, since V_h is microlocally unitary near 𝒱̄. ∎

**5.4 Choice of the parameters.** β with γ < β < |𝒫(1)|/2 is given, so Pr_β < 0 by (3.3). Fix Y > 0 with e^{−Yt_min} ≤ 1/8 and put **Ω =
(−R₁−1,R₁+1)+i(−β,2Y)**. The other parameters are chosen in the following order.

1. ϑ ∈ (0,1] such that ϑ log Λ ≤ 1/8, 2ϑ(log C₀+3log Λ) ≤ (1−s₀)/4, ϑ|Pr_β| ≤ (1−s₀)/4. Put **n = ⌊ϑ log(1/h)⌋**.
2. ε ∈ (0,1/32) with 13ε ≤ (1−s₀)/4 and 11ε ≤ ϑ|Pr_β|/2. Put s = s₀+ε, σ = h^{1/2−ε}, **r = C₃h^{1/2−2ε}**, where C₃ ≥ 1 comes from Lemma 3.4(c), see
   (5.4).
3. k > 0 with 2kc₂ ≥ 2+2ϑ log C₀, where c₂ = min(ε,ϑ log(1/θ₁)). The weight is **w = [(d_++σ)/(d_−+σ)]^{2k}**, d_± as in §3.5, and Ξ = T(w)^{1/2}.
4. L = k+2+ϑ log(C₀+2), and (when Theorem 5 is applied to P(h)) M so large that c_∗M−1 ≥ L and Proposition 4.3 holds. The constants C₀, ϑ, ε, k do not
   depend on M.
5. h small, depending on all the previous choices, including M; in particular (5.1) is used only for h < h₀(M). From here on the constants C, C_k may
   depend on M (the exponents do not).

Since σ ≤ d_±+σ ≤ 2, we have (σ/2)^{2k} ≤ w ≤ (2/σ)^{2k} and ‖Ξ‖‖Ξ^{−1}‖ ≤ (2/σ)^{2k} ≤ C_kh^{−k}.

For small h the lemmas of §3 can be applied below: n ≥ n₀, (n+1)σ ≤ 1, σ ≤ min(η₂,r), r ≤ c₀, Λⁿr ≤ C₃h^{5/16} ≤ c₀ and J_A ≤ Λⁿ ≤ h^{−1/8} ≤ c₀/r for
A ∈ 𝒬ⁿ.

> **Proposition 5.4.** sup_{ζ∈Ω}‖Ξ𝐌(ζ)ⁿΞ^{−1}‖²_HS ≤ Ch^{−s₀+ϑ|Pr_β|/2}.

*Proof.* **Step 0: removal of 𝐑.** 𝐌ⁿ−𝐀ⁿ = Σ_{j<n}𝐌^j𝐑𝐀^{n−1−j}, ‖𝐌‖ ≤ C₀+1, so ‖Ξ(𝐌ⁿ−𝐀ⁿ)Ξ^{−1}‖\_HS ≤ C_kh^{−k}n(C₀+1)ⁿh^L ≤ Ch. It remains to
estimate 𝐀ⁿ. By Lemmas 5.1 and 5.2(ii),

(5.3)  ‖Ξ𝐀ⁿΞ^{−1}‖²_HS ≤ (2πh)^{−2}∬\_{ρ'∈𝓔_n(ρ)}(w(ρ')/w(ρ))|⟨𝐀ⁿφ_ρ,φ_ρ'⟩|²dρdρ'+O(h^∞).

**Step 1: the weight along pseudo-orbits.** Let ρ' ∈ 𝓔_n(ρ), with the sequence ρ₀,…,ρ_n = ρ'. All ρ_i lie in B(𝒯,η₂), because ρ_i ∈ W ⊂ 𝒱 for i < n
and ρ_n ∈ B(F(𝒱),σ). Lemma 3.4 and |ρ−ρ₀| < σ give

d_+(ρ') ≤ C(θ₁ⁿd_+(ρ)+σ),  d_−(ρ) ≤ C(θ₁ⁿd_−(ρ')+σ),  θ₁ⁿ ≤ Ch^{ϑ log(1/θ₁)}.

w(ρ')/w(ρ) = [(d_+(ρ')+σ)/(d_+(ρ)+σ)]^{2k}[(d_−(ρ)+σ)/(d_−(ρ')+σ)]^{2k}, and both fractions are ≤ C. If d_+(ρ) > σh^{−ε}, the first fraction is ≤
C(θ₁ⁿ+σ/d_+(ρ)) ≤ Ch^{c₂}; if d_−(ρ') > σh^{−ε}, the second one is ≤ Ch^{c₂}. So either

(A) d_+(ρ) ≤ σh^{−ε} and d_−(ρ') ≤ σh^{−ε}, or (B) w(ρ')/w(ρ) ≤ C_kh^{2kc₂}.

In case (A) also d_+(ρ'),d_−(ρ) ≤ Cσh^{−ε}, and Lemma 3.4(c) gives

(5.4)  ρ,ρ' ∈ B(𝒯,r),  w(ρ')/w(ρ) ≤ C_k.

**Step 2: case (B).** ρ ranges over a bounded set. The contribution to (5.3) is at most C_kh^{2kc₂}(2πh)^{−1}∫‖𝐀ⁿφ_ρ‖²dρ ≤ C_kh^{2kc₂−1}C₀^{2n} ≤
C_kh.

**Step 3: case (A), the operator on one coherent state.** Let ρ ∈ B(𝒯,r), y ∈ 𝒯, |ρ−y| ≤ r, ρ_i = F^i(ρ), κ_i = dF^i_ρ, 0 ≤ i ≤ n. Then |ρ_i−F^iy| ≤
Λⁿr ≤ C₃h^{1/2−2ε−1/8} ≤ h^{1/4}, ‖κ_i‖ ≤ Λⁿ ≤ h^{−1/8}; in particular ρ_i ∈ 𝒱. Repeated use of Lemma 5.3(ii) gives

(5.5)  𝐀ⁿφ_ρ = Π_{i<n}b_ζ(ρ_i)·e^{iθ''}ψ_{ρ_n,κ_n}+e_n,  ‖e_n‖ ≤ C_MnC₀ⁿΛ^{3n}h^{1/2−ε} ≤ C_Mh^{1/2−2ε−ϑ(log C₀+3log Λ)}.

For Im ζ > −β, |b_ζ(ρ_i)| ≤ e^{βt_ret(ρ_i)}(1+C_Mh^{1/2}), and |t_ret(ρ_i)−t_ret(F^iy)| ≤ Ch^{1/4}; as nh^{1/4} → 0, Π_{i<n}|b_ζ(ρ_i)| ≤
2exp(βS_nt_ret(y)). Moreover ‖κ_n‖ ≥ cJ_n(y): in the frames (e^u_{F^iy},e^s_{F^iy}) the matrix of dF_{ρ_i} is diag(±λ^u,±λ^s)(F^iy)+O(h^{1/4}), so the
image of e^u_y stays in the cone |b| ≤ |a| and its first component is multiplied at each step by λ^u(F^iy)(1+O(h^{1/4})). With Lemma 5.3(i),

(5.6)  |⟨𝐀ⁿφ_ρ,φ_ρ'⟩|² ≤ C exp(2βS_nt_ret(y))J_n(y)^{−1}+2‖e_n‖² for all ρ'.

**Step 4: case (A), integration.** By Lemma 3.5(i), |B(𝒯,r)| ≤ C_sr^{2−2s}. The term 2‖e_n‖² contributes at most C_kh^{−2}|B(𝒯,r)|²‖e_n‖² ≤
Ch^{−2+(1/2−2ε)(4−4s)+1−4ε−(1−s₀)/4}. As (1/2−2ε)(4−4s) ≥ 2−2s₀−10ε, the exponent is ≥ −s₀+(3/4)(1−s₀)−14ε ≥ −s₀+(1−s₀)/4 ≥ −s₀+ϑ|Pr_β|, where 13ε ≤
(1−s₀)/4 was used.

For the first term in (5.6) cover B(𝒯,r) by the sets B(A,r), A ∈ 𝒬ⁿ, where 𝒬 is the partition of §3.6. For A ∈ 𝒬ⁿ, J_A ≤ Λⁿ ≤ h^{−1/8} is smaller than
c₀/r, so Lemma 3.5(i) gives |B(A,r)| ≤ C_sr²·r^{−s}(rJ_A)^{−s}. For ρ ∈ B(A,r), with y ∈ A, |ρ−y| ≤ r, Lemma 3.6 gives |B(𝒯,r)∩𝓔_n(ρ)| ≤ C_sr²J_A^s.
Hence the contribution is at most

C_kh^{−2}Σ_{A∈𝒬ⁿ}r²r^{−s}(rJ_A)^{−s}·r²J_A^s·sup_A(e^{2βS_nt_ret}J_n^{−1}) = C_kh^{−2}r^{4−2s}Σ_{A∈𝒬ⁿ}sup_Ae^{S_n(−φ_u+2βt_ret)} ≤
Ch^{−2}r^{4−2s}e^{n(Pr_β+ε)},

by (3.6). Since h^{−2}r^{4−2s} ≤ Ch^{−s−8ε} and e^{n(Pr_β+ε)} ≤ Ch^{ϑ(|Pr_β|−ε)}, this is ≤ Ch^{−s₀−10ε+ϑ|Pr_β|} ≤ Ch^{−s₀+ϑ|Pr_β|/2}. ∎

*Numerical test (not used in the proof).* checks/check_weighted_norm.py computes ‖Ξ𝐀ⁿΞ^{−1}‖²_HS for an open baker map with five strips, two of which
are kept, with smooth cutoffs, return times 1 and 2, β = 0.15, 2πh = 1/N, σ = N^{−1/2} and 2k = 2. For N = 500, 1000, 2000, 4000 and n = 2, 3, 4 the
quotient by N^{s₀}e^{nPr_β} lies between 3.8 and 4.7. It still grows slowly with N in this range; for n = 2, 3 the growth agrees up to 5 percent with
that of the classical n-step integral N∫(w(ρ_n)/w(ρ))|amplitude|²dρ, whose quotient by N^{s₀}e^{nPr_β} levels off (3.05, 3.12, 3.14 for n = 4 and N =
10⁴, 10⁵, 10⁶). Without the weight the quotient is proportional to N^{1−s₀}.

**5.5 Proof of Theorem 5.** Let ζ₀ = iY ∈ Ω, Y as in §5.4. Let f(ζ) = det(I−𝐌(ζ)^{2n}), holomorphic in Ω. As det(I−𝐌^{2n}) = Π_{ω^{2n}=1}det(I−ω𝐌) and
ω = 1 occurs, every zero of det(I−𝐌(ζ)) is a zero of f of at least the same multiplicity. With B(ζ) = Ξ𝐌(ζ)ⁿΞ^{−1}, f = det(I−B²), so

log|f(ζ)| ≤ ‖B(ζ)²‖\_tr ≤ ‖B(ζ)‖²_HS for ζ ∈ Ω.

At ζ₀, ‖𝐌(ζ₀)‖ ≤ 1/2 for small h by (5.1). So every eigenvalue μ of B(ζ₀)², that is of 𝐌(ζ₀)^{2n}, satisfies |μ| ≤ 2^{−2n} ≤ 1/2, −log|1−μ| ≤ 2|μ|,
and by Weyl's inequality −log|f(ζ₀)| ≤ 2Σ|μ| ≤ 2‖B(ζ₀)²‖\_tr ≤ 2‖B(ζ₀)‖²_HS. By Jensen's formula (map Ω conformally onto the unit disc, ζ₀ ↦ 0) the
number of zeros of f in the compact set [−R₁,R₁]+i[−γ,0] ⊂ Ω is at most C(sup_Ωlog|f|−log|f(ζ₀)|) ≤ 3C sup_Ω‖B‖²_HS, with C depending only on Ω, ζ₀
and the compact set. Proposition 5.4 gives the claim with ε₀ = ϑ|Pr_β|/2. ∎

## 6. Proof of Theorem 1

[Here the proof is the last paragraph of this section. Of the two paragraphs before it only the reductions are used: the normalization, 𝒫(1) < 0, the Poincaré section, K₀ compact, R₁ arbitrary. The rest describes the first proof.]


After the normalization of §1.2, 0 < γ < |𝒫(1)|/2; in particular 𝒫(1) ≠ 0, and so 𝒫(1) < 0 by Lemma 2.1. By Proposition 2 K is topologically
one-dimensional, as it is assumed in [NSZ11], and by Lemma 2.2 there is a Poincaré section with (2.7)–(2.11) of that paper. So its Theorems 1 and 2
apply (for several ends see Appendix B). Choose β, Ω and L as in Theorem 5, then M with c_∗M−1 ≥ L in Proposition 4.3, and then h₀, which depends on M
and Ω. By (R1) and Theorem 5, N_h(γ) ≤ Ch^{−s₀+ε₀}, and s₀ ≤ d by Lemma 3.7. This proves the first part.

The second part is proved in the same way, without §1.2: P(h) is in the class of [NSZ11, §2.1], dp ≠ 0 on p^{−1}(0), K₀ is compact by the remark after
Theorem 1 and topologically one-dimensional by Proposition 2, and Lemma 2.2 gives a Poincaré section, so [NSZ11] applies (see Appendix B, in
particular (c) there for ends that are not exactly Euclidean); and R₁ > 0 is arbitrary in Theorem 5. ∎

(*Without the theorems of [NSZ11].* Choose β, Ω and L as in Theorem 5 and 𝒱 as in D.1. Proposition D in Appendix D, applied with this Ω, gives for
both parts of Theorem 1 operators 𝐌(ζ), ζ ∈ Ω, with the properties (R1)–(R3), with an error O(h^∞) in (R2) and without a parameter M. So they satisfy
the hypotheses of Theorem 5, and by (R1), Theorem 5 and Lemma 3.7 N_h(γ) ≤ Ch^{−s₀+ε₀} ≤ Ch^{−d+ε₀} for h < h₀, where h₀ depends on Ω.)

## Four passages of §4 and Appendix B that are used in Appendix D

[From §4.2; only the second equality is used, with any symbol c ∈ C_c^∞ in place of ĉ_ζ]


(4.1)  K_j(0)^∗C_ζK_j(0)v = ∫[ĉ_ζ^w(v⊗1)] (·,x₂)dx₂ = Op(∫ĉ_ζ(x₁,x₂,ξ₁,0)dx₂)v,

since for the Weyl quantization in one variable ∫(c^w1)(x₂)dx₂ = (2πh)^{−1}∭e^{irξ/h}c(m,ξ)dr dm dξ = ∫c(m,0)dm.

[From §4.3, the argument for (4.3). Here Q' = Op(q') is self-adjoint, q' ∈ S(1), q' = q+O(h^{1−}). In D.6 it is used with Op(q₀), q₀, χ for Q', q, a and with the function f named there, for which I−Π = f(Op(q₀))(I−Π); so Op(χ)(I−Π) = O(h^∞)]


… let a ∈ S(1), f ∈ C_c^∞(ℝ) and η > 0 be such that |q−t| ≥ 2η on supp a for all t ∈ supp f. Then Op(a)f(Q') = O(h^∞). Indeed, let f̃ ∈ C_c^∞(ℂ) be an
almost analytic extension of f, that is f̃ = f on ℝ and ∂̄f̃ = O(|Im z|^∞), with |q−z| ≥ η on supp a for z ∈ supp f̃. For these z the operator Q'−z is
elliptic on supp a; so, by the composition formula, for every N and small h there are symbols e_z ∈ S(1), holomorphic in z near supp f̃ and bounded
uniformly in z, with Op(e_z)(Q'−z) = Op(a)+O(h^N), and for z ∉ ℝ we get Op(a)(Q'−z)^{−1} = Op(e_z)+O(h^N|Im z|^{−1}). We insert this into the formula
f(Q') = π^{−1}∫∂̄f̃(z)(Q'−z)^{−1}L(dz), L(dz) = Lebesgue measure on ℂ, which holds for bounded self-adjoint operators by the spectral theorem and
Cauchy's formula; the integral of ∂̄f̃(z)e_z vanishes by Stokes' theorem.

[From Appendix B; used in D.2 with P_ω and y_τ for P_θ and ψ_τ. The choice θ = M₁h log(1/h) and the statements on E_{−+}, E_±, R_± and (R1) belong to the first proof]


**(b) The scaled operator.** Let F(x) = χ̂(|x|/R)x in the ends, χ̂ ∈ C^∞(ℝ;[0,1]), χ̂ = 0 on (−∞,1], χ̂ = 1 on [2,∞), and F = 0 on B_R. For small real
τ let ψ_τ(x) = x+τF(x) and U_τu = (det dψ_τ)^{1/2}u∘ψ_τ, a unitary operator on L²(X) (in each end we use the coordinates x and the measure dx). By
(2.2) of [NSZ11] the coefficients of P_τ = U_τPU_τ^{−1} extend holomorphically to |τ| ≤ τ₀, if R is large. Since P is elliptic and self-adjoint,
‖u‖\_{H²_h} ≤ C‖(P∓i)u‖, and by Cauchy's estimates ‖(P_τ−P)u‖ ≤ C|τ|‖u‖\_{H²_h}, with C independent of τ, of h and of the (large) radius R. So for
small τ₀ and z near i or near −i the operator P_τ−z: H² → L² is invertible for |τ| ≤ τ₀, with an inverse which is holomorphic in τ. For real τ we have
χ(P_τ−z)^{−1}χ = χ(P−z)^{−1}χ if supp χ ⊂ B_R, because U_τ^{±1} act as the identity on functions supported in B_R; by holomorphy this holds for |τ| ≤
τ₀.

Let τ = iω, ω = tan θ, and Σ_ω = {(1+iω)^{−2}t−1 : t ≥ 0}. P_{iω} is the operator P_{θ,R} of [NSZ11, §3.4], conjugated with the function (det
dψ_τ)^{1/2}, which is 1 on B_R; we write P_θ for it. In every end all its coefficients converge to those of −(1+iω)^{−2}h²Δ−1 as |x| → ∞, by (2.3) of
[NSZ11]. So, by Fourier transformation, ‖v‖\_{H²} ≤ C‖(P_θ−z)v‖ for z ∉ Σ_ω and all v ∈ H² supported far out in one end, with C locally uniform in z;
the same holds for the adjoint P_{−iω} of P_θ and z̄. By interior elliptic regularity it follows that ‖v‖\_{H²} ≤ C(‖(P_θ−z)v‖+‖χ₁v‖) for all v ∈ H²,
with some χ₁ ∈ C_c^∞(X) and C depending on h, and the same for P_{−iω} and z̄. The adjoint of P_θ with domain H² is P_{−iω} with domain H², because
P_θ−i and P_{−iω}+i map H² onto L² bijectively. So, by Rellich's theorem, P_θ−z: H² → L² is a Fredholm operator for z ∉ Σ_ω. Its index is 0, because
ℂ∖Σ_ω is connected and P_θ−z is invertible for z near i. So (P_θ−z)^{−1} is meromorphic in ℂ∖Σ_ω (analytic Fredholm theorem), and (3.13) of [NSZ11],
χ(P_θ−z)^{−1}χ = χR(z)χ, holds by analytic continuation. Here h is fixed, so ω may depend on h. For θ = M₁h log(1/h) and small h the set ℂ∖Σ_ω
contains D(0,C_Dh). By the formula just proved, for a small circle around z₀ ∈ D(0,C_Dh) and supp χ ⊂ B_R,

(B.2)  rank ∮χR(z)χdz = rank χ(∮(P_θ−z)^{−1}dz)χ ≤ rank ∮(P_θ−z)^{−1}dz,

and the right-hand side is the algebraic multiplicity of the eigenvalue z₀ of P_θ, which by (3.33) of [NSZ11] is the order of z₀ as a zero of det
E_{−+}. (That formula is stated there for operators R_± which do not depend on z. For holomorphic R_±(z) the function tr(E_{−+}^{−1}∂\_zE_{−+})
contains the additional terms −tr(∂\_zR_+·E_+) and −tr(E_−·∂\_zR_−); they are holomorphic and do not contribute to the contour integral.) Let χ = 1 on
a nonempty open subset of every component of X. Then the left-hand side is the multiplicity of the resonance z₀ as defined in §0, that is, the rank of
A = ∮R(z)dz: L²_comp(X) → L²_loc(X). To see this, note that the formula holds with every R' ≥ R in place of R and the same h; so R(z) continues
meromorphically to D(0,C_Dh) as an operator from L²_comp(X) to L²_loc(X). From (P−z)R(z) = I it follows that for every R' there is k with (P−z₀)^kAf =
0 in B_{R'} for all f ∈ L²_comp(X) with supp f ⊂ B_{R'}. So if an element of the range of A vanishes on an open set, it vanishes on the whole
component, by k applications of unique continuation (P is elliptic of order 2 with smooth coefficients and real principal part); hence χA has the same
rank as A, and the same argument for the transposed operator gives rank χAχ = rank A. So **the multiplicity of z₀ as a resonance is at most the order
of z₀ as a zero of det E_{−+}**. This is (R1) of Proposition 4.3. ([NSZ11, (5.44)] states equality; only the inequality is used in this text.)

[From Appendix B, (d); only for the second part of Theorem 1]


*Symbols without an expansion in powers of h.* In the second part of Theorem 1 the coefficients of P are only a_α⁰(x)+O(h). As p does not depend on h,
near K̂_δ we have P = Op(p)+hOp(p₁) with p₁ bounded in S(1), uniformly in h. Everything that is used from §3.3 of [NSZ11] holds for such operators,
with the same proofs: the coefficients of the transport equations depend on h, but they are bounded in S(1), and so are the solutions. Egorov's
theorem for e^{−itP/h} [Q4] and the propagation of singularities [Q6] hold as well: their proofs use only that P = Op(p)+hOp(p₁) with p independent of
h and p₁ bounded in the symbol class of p, and the second term enters like Im z = O(h). For the operators scaled by a fixed angle the propagation of
singularities [Q6] (not Egorov's theorem) holds in the same way, with p_ω in place of p: in D.2, because a_α = a_α⁰+O(h) also on the complex set (2.2)
of [NSZ11]; in §8.4 by the formula (8.6a). In particular, let U be a microlocally unitary FIO which quantizes κ̃_k. Then B = U^∗PU ≡ hD_{x₂}+hOp(b), b
∈ S(1), and BA ≡ AhD_{x₂} has an elliptic solution A = Op(a), a ∈ S(1), obtained from the equations −i∂\_{x₂}a+ba = … along x₂. Since B is
self-adjoint, A^∗A commutes with hD_{x₂} up to O(h^∞), and U_k = UA(A^∗A)^{−1/2} is microlocally unitary and satisfies U_k^∗PU_k ≡ hD_{x₂}.

## Appendix D. A direct proof of the reduction to an open quantum map

Proposition 4.3 rests on the theorems of [NSZ11], whose proofs are extended to several ends in Appendix B. This appendix gives a second proof of the
reduction, for both parts of Theorem 1 and, in D.9, for Theorem 6. These theorems are not used in it, nor are the parts (a), (c) and, except for one
paragraph on the normal form, (d) of Appendix B. There are no weights, no escape function and no parameter M, and the remainder is O(h^∞). The idea is
this. If an absorbing operator −iW is added to P near K and the ends are scaled by a fixed angle, the resolvent is bounded by a power of 1/h and
outgoing. What W absorbs lies near K, and from there it can be followed by explicit solutions along the flow to the next section. So the equation
(P−z)u = f is solved up to sources which sit on the sections. A source on a section can again be moved to the next sections, and the operator which
describes this is the open quantum map.

An absorbing operator near K and propagation estimates in place of weights were used before by Tao ([Tao24, §3], "Quantum monodromy without weights"),
for even asymptotically hyperbolic ends, with Vasy's method and with the microlocal Grushin problem of [NSZ11, §4]. That a source from which no orbit
tends to K is solved, up to O(h^∞), by the resolvent with the absorbing operator is also used there (Proposition 2.6 and Step 2 in the proof of Lemma
3.3), for the error of the microlocal Grushin problem; what the projectors cut off remains, and the remainder is nilpotent modulo O(h^∞), but not
small. Different here are the scaling by a fixed angle for the class of [NSZ11] (Lemma D.1), cutoffs for which everything that leaves the sections is
solved at once by this resolvent (Lemma D.3), so that the remainder is O(h^∞), as Theorem 5 requires, and explicit solutions, from which the amplitude
can be read off (Lemma D.6).

*What is used.* §§2 and 3; four passages of the first proof, namely formula (4.1) (only its second equality, for a symbol in C_c^∞), the argument
given for (4.3), part (b) of Appendix B, with the unique continuation theorem (except for its statements on det E_{−+}, which are not needed here,
this part does not depend on the theorems of [NSZ11]), and, for the second part of Theorem 1, the paragraph *Symbols without an expansion in powers of
h* in part (d); the calculus of pseudodifferential and Fourier integral operators [Q4]; ellipticity and propagation of singularities [Q6]. From
[NSZ11] only definitions and three standard facts are taken: the class of operators in §2.1 there, the normal form of an operator of real principal
type ((4.1) and (4.3) there), the description of the Fourier integral operators which quantize a given map (§3.3 there), and Beals' lemma ((3.4)
there); see [Q4]. D.9 uses also §§8.2–8.4, the choice of the sections in §8.5, the cutoffs of §8.6, and the essential self-adjointness of P [Q6]. So
§§0–3, 5, 6 and D.1–D.8 with the four passages are a complete proof of Theorem 1, in which (R1)–(R3) in §§5 and 6 mean (1)–(3) of Proposition D and M
does not occur. For Theorem 6 one needs in addition §§8.1–8.4, the passages of §§8.5 and 8.6 just named, and D.9.

**D.1 Statement and conventions.** P is as in Theorem 1, first or second part (normalized as in §1.2 in the first part), and 𝒫(1) < 0. The objects
Σ_j, κ_j, Σ̃_j, U, D, F, 𝒯, t_ret are those of §3.1, 𝒱 is an open neighbourhood of 𝒯 with compact closure 𝒱̄ ⊂ D, H = L²(ℝ)^J, and V_h is an operator
on H with the properties listed at the beginning of §4.2: it is a compactly microlocalized h-FIO quantizing F, that is, V_h =
Op(χ₁)V_hOp(χ₂)+O_{𝒮'→𝒮}(h^∞) with χ₁,χ₂ ∈ C_c^∞(U), V_h^∗V_h ≡ I microlocally near 𝒱̄, V_hV_h^∗ ≡ I microlocally near F(𝒱̄), ‖V_h‖ ≤ 1+Ch. (Such an
operator is constructed at the end of D.7.) Let Ω ⊂ ℂ be bounded and open, C_D > sup_{ζ∈Ω}|ζ|, and D_h = {z ∈ ℂ : |z| < C_Dh}. For z ∈ D_h we write ζ =
z/h.

> **Proposition D.** For small h there are an orthogonal projector Π of H of rank ≤ Ch^{−1} and operators 𝐌(ζ) = Π𝐌(ζ)Π on H, holomorphic in ζ ∈ Ω,
> such that  
> (1) if hζ₀, ζ₀ ∈ Ω, is a resonance of P(h) of multiplicity m, then ζ₀ is a zero of det(I−𝐌(ζ)) of multiplicity at least m;  
> (2) 𝐌(ζ) = V_hOp(b_ζ)+𝐑(ζ), and the Hilbert–Schmidt norm of 𝐑(ζ) is O(h^∞), uniformly in ζ ∈ Ω;  
> (3) supp b_ζ is contained in a compact subset of 𝒱 independent of h and ζ, b_ζ is bounded in S(1), and |b_ζ| ≤ e^{−Im ζ t_ret}+Ch.

In Theorem 5 𝒱 is the neighbourhood B(𝒯,η₂/(4Λ)) of 𝒯, η₂ as in Lemma 3.4, where η₂ is decreased so that 𝒱̄ ⊂ D and 𝒱̄, F(𝒱̄) ⊂ ∪Σ̃_j; then 𝒱 and F(𝒱)
lie in B(𝒯,η₂/2). (This is the choice made in §4.1. If V_h is the operator constructed in D.7, η₂ is decreased further so that 𝒱̄ ⊂ int N₀, where N₀
is the set chosen in D.4; N₀ does not depend on 𝒱.) With this 𝒱 the operators 𝐌(ζ) satisfy the hypotheses of Theorem 5 for every L, and Theorem 1
follows as at the end of §6.

*Conventions.* Families u_h ∈ L²(Y), Y = ℝ, ℝ² or X, are always polynomially bounded, ‖u_h‖ ≤ h^{−N} for some N. Let 𝒜 ⊂ T^∗Y be compact. We say that
𝒜 *carries* u_h, or that u_h is carried by 𝒜, if (I−Op(χ))u_h = O(h^∞) in L² for every χ ∈ C_c^∞(T^∗Y) with χ = 1 near 𝒜. Then Op(q)u_h is carried by
𝒜∩supp q, and, if Y = X, e^{−itP/h}u_h is carried by Φ^t(𝒜), uniformly for bounded t [Q4]. u ≡ v means u−v = O(h^∞) in L². WF_h is the semiclassical
wave front set of polynomially bounded families in L²_loc, points at fibre infinity included. Everything is uniform in z ∈ D_h, and z may depend on h.
An estimate O(h^∞) for the norm of an operator is proved by applying the operator to unit vectors for which the norm is attained up to a factor 2; so
it is enough to consider families of functions. As before we identify Σ_j with Σ̃_j. B_s denotes the union of the compact part of X and of the sets
{|x| < s} of all ends. If not stated otherwise, letters have the meaning given here and not that of §§4–8.

**D.2 Complex scaling with a fixed angle.** In an end let p(x,ξ) = ⟨A(x)ξ,ξ⟩+⟨b(x),ξ⟩+c₀(x), A(x) symmetric. If the end is Euclidean, A = I, b = 0
and c₀ = −1 there. In general A, b, c₀ are holomorphic in a conic complex neighbourhood of infinity, and A−I, b and c₀+1 tend to 0 at infinity in
this set ((2.2), (2.3) of [NSZ11]); by Cauchy's estimates their derivatives of order k are o(|x|^{−k}) in a smaller one. Let R be large. Below C
denotes constants and o(1) quantities which tend to 0 as R → ∞, both uniform in |x| ≥ R, in ξ and in the small angle ω. For |x| ≥ R

(D.1)  H_p|x|² = 4⟨A(x)x,ξ⟩+2⟨b(x),x⟩,  H_p²|x|² = 8|ξ|²+o(1)(1+|ξ|²).

Let R₀ be so large that H_p²|x|² > 0 on p^{−1}(0)∩{|x| ≥ R₀} and that K, the sections and all orbit segments and flow boxes near K which are used
below lie over B_{R₀}. So |x|² is strictly convex along every orbit in p^{−1}(0) as long as |x| ≥ R₀. We take R ≥ R₀+1. Let φ ∈ C^∞(ℝ) with φ = 0 on
(−∞,R²], φ' > 0 and φ'' ≥ 0 on (R²,∞), φ' = 1 on [4R²,∞), and |φ^{(k)}| ≤ C_kR^{2−2k} for k ≥ 2. From now on φ' and φ'' are taken at the point |x|².
In the ends put

Z(x) = φ'A(x)x,  c(x) = ½φ'⟨b(x),x⟩,  G(x,ξ) = ⟨Z(x),ξ⟩+c(x) = ¼φ'H_p|x|²,

and Z = 0, c = 0 on B_R. For real τ near 0 let y_τ(x) = x+τZ(x) and U_τu = e^{iτc/h}(det dy_τ)^{1/2}u∘y_τ. This is a unitary operator, and it is the
identity on functions supported in B_R. Part (b) of Appendix B, from its beginning to the comparison of the multiplicities after (B.2), applies to P_τ
= U_τPU_τ^{−1} with y_τ in the role of ψ_τ. Of the vector field used there one needs only that it vanishes on B_R, is O(|x|), has derivatives bounded
independently of R, and that its differential tends to I at infinity. The factor e^{iτc/h} replaces hD by hD−τdc, and dc, ∂²c are bounded and tend to
0 at infinity. So P_τ continues holomorphically to complex τ near 0, and for a small fixed ω > 0 the operator P_ω := P_{iω} satisfies: P_ω = P on B_R;
P_ω−z: H²(X) → L²(X) is a Fredholm operator of index 0 for z ∉ Σ_ω = {(1+iω)^{−2}t−1 : t ≥ 0}; for small h D_h∩Σ_ω = ∅ and

(D.2)  the multiplicity of a resonance z₀ ∈ D_h of P is at most rank ∮\_{z₀}(P_ω−z)^{−1}dz.

Moreover ‖u‖\_{H²_h} ≤ C(‖(P_ω−z)u‖+‖u‖) for u ∈ H², z ∈ D_h. As |x| → ∞ the coefficients of P_ω converge, uniformly in h, to those of
−(1+iω)^{−2}h²Δ−1; so, by Fourier transformation, there are r₂ and C such that for small h

(D.3)  ‖v‖\_{H²_h} ≤ C‖(P_ω−z)v‖ for all z ∈ D_h and all v ∈ H² supported in {|x| ≥ r₂}.

The semiclassical principal symbol of P_ω is p_ω = p_{iω}, where

p_τ(x,ξ) = p(y_τ(x),Ξ_τ),  Ξ_τ = (I+τB)^{−1}(ξ−τdc(x)),  B = dZ(x)^T.

> **Lemma D.1.** Let R be large and ω small. Then p_ω = p over B_R, and |p_ω| ≥ c|ξ|² for large |ξ|. Over {|x| ≥ R} one has Re p_ω ≤ −¼ where |ξ|² ≤
> ½, and Im p_ω ≤ 0 where |ξ|² ≥ ½, with strict inequality if |x| > R. In particular p_ω has no zeros over {|x| > R}.

*Proof.* If the end is Euclidean, then Z = φ'x and c = 0. With the radial component ρ of ξ and the component ξ_⊥ orthogonal to x, p_ω =
ρ²/(1+iω(φ'+2φ''|x|²))²+|ξ_⊥|²/(1+iωφ')²−1, and the assertions can be read off. In general put g = ∂\_xG = Bξ+dc and e = φ''|x||H_p|x|²|+φ'(1+|ξ|).
For |x| ≥ R

g = ½φ''(H_p|x|²)x+¼φ'∂\_x(H_p|x|²) = O(e),  B^T∂\_ξp = φ''(H_p|x|²)A(x)x+φ'd(A(x)x)∂\_ξp = O(e);

in the second formula we used 2⟨x,∂\_ξp⟩ = H_p|x|². We have Ξ_τ = ξ−τ(I+τB)^{−1}g, and p is quadratic in ξ. Hence

p(x,Ξ_τ) = p−τ⟨∂\_ξp,g⟩+τ²(⟨B^T∂\_ξp,(I+τB)^{−1}g⟩+⟨A(I+τB)^{−1}g,(I+τB)^{−1}g⟩) = p−τ⟨∂\_ξp,g⟩+O(|τ|²e²).

Moreover |p(y_τ(x),Ξ_τ)−p(x,Ξ_τ)| = |τ|o(1)φ'(1+|ξ|²), because |Z| ≤ Cφ'|x| and the x-derivatives of the coefficients are o(|x|^{−1}), and for the
same reason ⟨∂\_ξp,g⟩ = ⟨∂\_ξp,∂\_xG⟩ = H_pG+⟨∂\_xp,Z⟩ = H_pG+o(1)φ'(1+|ξ|²). For τ = iω this gives

Im p_ω = −ωH_pG+ωo(1)φ'(1+|ξ|²)+O(ω²e²),  H_pG = ¼φ''(H_p|x|²)²+¼φ'H_p²|x|².

Since φ''|x|² ≤ C and φ' ≤ 1, e² ≤ C(φ''(H_p|x|²)²+φ'(1+|ξ|²)). If |ξ|² ≥ ½ and R is large, H_p²|x|² ≥ 2(1+|ξ|²) by (D.1). So for large R and small ω

Im p_ω ≤ −(ω/8)(φ''(H_p|x|²)²+φ'(1+|ξ|²)) where |ξ|² ≥ ½,

and φ' > 0 for |x| > R. The other assertions over {|x| ≥ R} follow from |p_ω−|ξ|²+1| ≤ (o(1)+Cω)(1+|ξ|²), and over B_R P is elliptic. ∎

(With the radial field φ'x in place of φ'A(x)x the sign of Im p_ω could be wrong near |x| = R, where φ'' is much larger than φ'.)

**D.3 An absorbing operator.** Let w ∈ C_c^∞(T^∗B_R;[0,1]) be equal to 1 near K, and let W be a pseudodifferential operator with principal symbol w
and WF_h(W) ⊂ supp w, whose kernel is supported in a compact subset of B_R×B_R. (In D.6 a special w is chosen.)

> **Lemma D.2.** For small h and all z ∈ D_h the operator P_ω−iW−z: H²(X) → L²(X) is invertible. Its inverse R_W(z) is holomorphic in D_h, and  
> (i) ‖R_W(z)‖\_{L²→H²_h} ≤ h^{−N₁} for some N₁;  
> (ii) if the functions f_h ∈ L²(X) are supported in a fixed compact subset of B_R and α ∈ WF_h(R_W(z)f_h) lies over B_R, then α ∈ WF_h(f_h), or p(α) =
> 0 and Φ^{−t}(α) ∈ WF_h(f_h) for some t ≥ 0. In particular WR_W(z)f_h = O(h^∞) if f_h is carried by a compact set 𝒜 ⊂ p^{−1}(0) and Φ^t(𝒜)∩supp w = ∅
> for all t ≥ 0.

*Proof.* We call α ∈ T^∗X a good point if p_ω(α) ≠ iw(α). Points at fibre infinity are also called good; there P_ω−iW−z is elliptic by Lemma D.1. By
this lemma a point which is not good lies over B̄_R, and p = 0, w = 0 there.

*Claim.* Let α be not good. The backward orbit of α under the flow of Re p_ω contains a good point α', the part of this orbit between α' and α
consists, up to an arbitrarily short piece next to α', of points Φ^{−t}(α) over B̄_R, and Im p_ω−w ≤ 0 in a neighbourhood of this part. Indeed, over
B̄_R the flows of Re p_ω and of p are the same. If Φ^{−t}(α) is over B̄_R for all t ≥ 0, these points stay in a compact set. Their limit points for t
→ ∞ form a nonempty compact invariant subset of p^{−1}(0), hence a subset of K; so w(Φ^{−t}(α)) = 1 for some t ≥ 0, and this point is good. Otherwise
there is a first time t₀ ≥ 0 such that Φ^{−t}(α) leaves B̄_R at t = t₀. There |x| = R and H_p|x|² ≤ 0, and H_p²|x|² > 0. Since Re p_ω−p vanishes to
infinite order on {|x| = R}, the same holds for Re p_ω, and the backward orbit for Re p_ω enters {|x| > R} at once, where all points are good. On the
orbit Re p_ω = 0; so, by Lemma D.1, |ξ|² > ½ at its points over {|x| ≥ R}, and Im p_ω ≤ 0 near the orbit.

(i) The index of P_ω−iW−z is 0, because W: H² → L² is compact. Suppose that (i) (with the invertibility) is false. Then for every N there are h_N <
1/N, z_N ∈ D_{h_N} and u_N ∈ H² with ‖u_N‖ = 1 and ‖(P_ω−iW−z_N)u_N‖ ≤ h_N^N. Consider WF_h of this family, h = h_N → 0. By ellipticity it contains no
good point. The principal symbol of P_ω−iW has the real part Re p_ω and the imaginary part Im p_ω−w, and z_N = O(h_N); so, by the claim, regularity
propagates from α' to α [Q6], and the wave front set is empty. Hence u_N = O(h_N^∞) in H¹_h on compact sets. Let χ ∈ C_c^∞(X), χ = 1 on B_R∪{|x| ≤
r₂}. Then (P_ω−z_N)(1−χ)u_N = (1−χ)(P_ω−iW−z_N)u_N−[P_ω,χ]u_N = O(h_N^∞), and (D.3) gives ‖(1−χ)u_N‖ = O(h_N^∞). This contradicts ‖u_N‖ = 1.

(ii) Let α be a point over B_R, possibly at fibre infinity, with α ∉ WF_h(f_h), and if p(α) = 0 suppose that Φ^{−t}(α) ∉ WF_h(f_h) for all t ≥ 0. If α
is good, then α ∉ WF_h(R_W(z)f_h) by ellipticity. If not, the part of the orbit in the claim does not meet WF_h(f_h), which has no points over {|x| ≥
R}. So α' ∉ WF_h(R_W(z)f_h) by ellipticity, and α ∉ WF_h(R_W(z)f_h) by propagation. The last statement follows, because in this case WF_h(f_h) ⊂ 𝒜 and
WF_h(R_W(z)f_h) does not meet supp w, which is a compact subset of T^∗B_R. ∎

**D.4 The cutoffs.** Let N₀ ⊂ D∩F(D) be a compact neighbourhood of 𝒯 such that N₀ and F(N₀) lie in the interior of ∪Σ_j and (3.1) holds for N₀, that
is, 𝒯 = {x : Fⁿ(x) ∈ N₀ for all n ∈ ℤ}. Fix ε > 0 with 8ε ≤ min_{N₀}t_ret, and so small that the normal form of D.5 is available.

> **Lemma D.3.** There are functions a, ã ∈ C_c^∞(𝒱∩N₀;[0,1]), a = 1 near 𝒯, ã = 1 near supp a, and a neighbourhood 𝒰 of K in T^∗X with the following
> property: if ρ ∈ supp ã, F(ρ) ∈ supp(1−a) and t ≥ −ε, then Φ^t(F(ρ)) ∉ 𝒰.

*Proof.* (a) *Orbit segments with both ends near K.* Let 𝓑 be an open neighbourhood of K in p^{−1}(0). Then there is a neighbourhood 𝓑' ⊂ 𝓑 of K in
p^{−1}(0) such that α ∈ 𝓑', t ≥ 0 and Φ^t(α) ∈ 𝓑' imply Φ^s(α) ∈ 𝓑 for 0 ≤ s ≤ t. Otherwise there are α_n and 0 ≤ s_n ≤ t_n such that the distances of
α_n and Φ^{t_n}(α_n) from K tend to 0 and Φ^{s_n}(α_n) ∉ 𝓑. For large n these end points lie over B_{R₀}. So the whole segment lies over B_{R₀}, since
|x|² cannot have a maximum ≥ R₀² in its interior, by convexity. Passing to a subsequence we have Φ^{s_n}(α_n) → β ∉ 𝓑. Then s_n → ∞: if s_n → s along
a subsequence, and α_n → α ∈ K, then β = Φ^s(α) ∈ K, which is impossible. In the same way t_n−s_n → ∞. So for every t ∈ ℝ the point Φ^t(β) = lim
Φ^{s_n+t}(α_n) lies over B̄_{R₀}. Hence the orbit of β is bounded and β ∈ K, a contradiction.

(b) *The sets.* Let int N₀ be the interior of N₀ in ∪Σ_j. The compact set ∪Σ_j∖int N₀ does not meet K. So there is a neighbourhood 𝓑 as in (a) with
𝓑∩∪Σ_j ⊂ int N₀; let 𝓑' be given by (a). The sets 𝖭_k = {x : Fⁿ(x) ∈ N₀ for |n| ≤ k} are compact and decrease to 𝒯. Let N^{(0)} ⊂ int N₀ be a compact
neighbourhood of 𝒯, and fix k such that 𝖭_k and F(𝖭_k) are contained in int N^{(0)}∩𝒱∩𝓑'. Choose compact sets N^{(1)},…,N^{(k)} ⊂ N₀ with N^{(j−1)} ⊂
int N^{(j)}, 1 ≤ j ≤ k, and put

N = {x : F^{−j}(x) ∈ N^{(j)} and F^j(x) ∈ N₀ for 0 ≤ j ≤ k},  N' = {x ∈ F(N) : F^j(x) ∈ N₀ for 0 ≤ j ≤ 2k}.

These sets are compact, 𝒯 ⊂ N' and N ⊂ 𝖭_k. We show N' ⊂ int N. Let x ∈ N', x = F(y), y ∈ N. Then F^{−j}(x) = F^{−(j−1)}(y) ∈ N^{(j−1)} ⊂ int N^{(j)}
for 1 ≤ j ≤ k, and x ∈ F(𝖭_k) ⊂ int N^{(0)}. So Fⁿ(x) ∈ N₀ for −k ≤ n ≤ 2k, which means that F^i(x) ∈ 𝖭_k ⊂ int N₀ for 0 ≤ i ≤ k. As F and F^{−1} are
homeomorphisms between open sets, all conditions in the definition of N are satisfied in a neighbourhood of x. Now choose a, ã ∈ C_c^∞(int N;[0,1])
with a = 1 near N' and ã = 1 near supp a.

(c) *Conclusion.* Let T_∗ = (2k+2)max_{N₀}t_ret. As K is invariant, the set of all α ∈ 𝓑' with Φ^t(α) ∈ 𝓑 for |t| ≤ T_∗ is a neighbourhood of K in
p^{−1}(0). Let 𝒰 be a neighbourhood of K in T^∗X whose intersection with p^{−1}(0) is contained in it. Let ρ ∈ supp ã and F(ρ) ∈ supp(1−a). Then ρ ∈ N
⊂ 𝓑' and F(ρ) ∈ F(N)∖N'. So there is a smallest j ≥ 1 with F^j(ρ) ∉ N₀, and j ≤ 2k+1. F^j(ρ) = F(F^{j−1}(ρ)) is a point of ∪Σ_i, hence F^j(ρ) ∉ 𝓑. Let
F^j(ρ) = Φ^s(F(ρ)), 0 ≤ s ≤ 2k max_{N₀}t_ret. Suppose that α = Φ^t(F(ρ)) ∈ 𝒰, t ≥ −ε. If t ≥ s, then F^j(ρ) lies on the orbit segment from ρ ∈ 𝓑' to α
∈ 𝓑', and F^j(ρ) ∈ 𝓑 by (a). If t < s, then F^j(ρ) = Φ^{s−t}(α) with 0 < s−t ≤ T_∗, and F^j(ρ) ∈ 𝓑 by the choice of 𝒰. Both are impossible. ∎

(Hyperbolicity is not used in this proof. That ρ and F(ρ) have different roles is essential: the conditions on the backward orbit in the definition of
N become better under F, those on the forward orbit become worse, and only points which fail the latter leave.)

**D.5 Solutions along the flow.** *Normal form.* If ε is small, then for each i the map κ_i extends to a symplectic embedding κ̃_i of 𝖡_i =
{(x₁,x₂;ξ₁,ξ₂) : (x₁,ξ₁) ∈ int Σ̃_i, |x₂| < 4ε, |ξ₂| < 4ε} into T^∗X with κ̃_i(x₁,0;ξ₁,0) = κ_i(x₁,ξ₁) and p∘κ̃_i = ξ₂ (end of the proof of Lemma
2.2); so κ̃_i(x₁,x₂;ξ₁,0) = Φ^{x₂}(κ_i(x₁,ξ₁)). There is a compactly microlocalized h-FIO U_i: L²(ℝ²) → L²(X) quantizing κ̃_i, with values in the
functions supported in B_{R₀}, such that U_i^∗U_i ≡ I and PU_i ≡ U_ihD_{x₂} on families carried by compact subsets of 𝖡_i, and U_iU_i^∗ ≡ I on
families carried by compact subsets of κ̃_i(𝖡_i). (This is the normal form of an operator of real principal type, [NSZ11, §3.3, (4.1) and (4.3)]. Only
the local statement near a point is needed for it. By the choice of the cubes in the proof of Lemma 2.2 there is, for each of the finitely many maps
κ̂_l, an operator Û_l with these properties on its cube; for symbols without an expansion in powers of h see the paragraph with this title in Appendix
B, (d), with κ̂_l, Û_l and the image of the cube in place of κ̃_k, U_k and K̂_δ there. By the end of that proof κ̃_i(x₁,x₂;ξ₁,ξ₂) =
κ̂_l(x₁,x₂+c_i;ξ₁,ξ₂) for some l and c_i. So we may take U_iv = Û_l(v(x₁,x₂−c_i)), because this translation quantizes (x₁,x₂;ξ₁,ξ₂) ↦
(x₁,x₂+c_i;ξ₁,ξ₂) and commutes with hD_{x₂}.)

*Sources.* Let ψ ∈ C_c^∞((−ε/8,ε/8)) be real with ∫ψdx₂ = 1, and ψ̄(x₂) = ∫\_{−∞}^{x₂}ψ. For functions v and m on ℝ let (v⊗m)(x₁,x₂) = v(x₁)m(x₂). For
v = (v_i) ∈ H and z ∈ D_h put

𝖲(z)v = Σ_i𝖲_i(z)v_i,  𝖲_i(z)v_i = (h/i)U_i(v_i⊗ψe^{iζx₂}).

If v_h is carried by a compact set 𝒜 ⊂ int ∪Σ_i, then 𝖲(z)v_h is carried by {Φ^s(ρ) : ρ ∈ 𝒜, s ∈ supp ψ}.

*Solutions.* Let i ∈ {1,…,J}, T ≥ 0, and let 𝒪 ⊂ T^∗X be an open set such that Φ^t(𝒪) lies over B_{R₀} for 0 ≤ t ≤ T and

(D.4)  Φ^T(𝒪) ⊂ κ̃_i({(x₁,x₂;ξ₁,ξ₂) ∈ 𝖡_i : |x₂+2ε| < (9/10)ε}).

Let η ∈ C_c^∞((−3ε,−ε)), η = 1 for |x₂+2ε| ≤ (9/10)ε, and χ_R ∈ C_c^∞(B_R), χ_R = 1 near B̄_{R₀}. For g ∈ L²(X) put ĝ = ηU_i^∗e^{−iT(P−z)/h}g and

ℓ(z)g = (i/h)∫e^{−iζs}ĝ(·,s)ds ∈ L²(ℝ),  û(x₁,x₂) = (i/h)∫\_{−∞}^{x₂}e^{iζ(x₂−s)}ĝ(x₁,s)ds,

y(z)g = χ_R{(i/h)∫₀^Te^{−it(P−z)/h}g dt+U_i((1−ψ̄)û)}.

These operators are holomorphic in z ∈ D_h and bounded by powers of 1/h, and y(z) maps L²(X) to H²(X).

> **Lemma D.4.** Let g_h be carried by a compact subset 𝒜 of 𝒪. Then (P_ω−z)y(z)g_h ≡ g_h−𝖲_i(z)ℓ(z)g_h, and ℓ(z)g_h is carried by the set of all
> (x₁,ξ₁) such that κ̃_i(x₁,x₂;ξ₁,0) ∈ Φ^T(𝒜) for some x₂, |x₂+2ε| < ε.

*Proof.* Let y₁ be the first and y₂ the second term in the braces. Since (i/h)(P−z)e^{−it(P−z)/h} = −∂\_te^{−it(P−z)/h}, we have (P−z)y₁ = g_h−g' with
g' = e^{−iT(P−z)/h}g_h. g' is carried by Φ^T(𝒜); so g' ≡ U_iU_i^∗g' ≡ U_iĝ. The function û satisfies (hD_{x₂}−z)û = ĝ, û = 0 for x₂ ≤ −3ε and û =
ℓ(z)g_h⊗e^{iζx₂} for x₂ ≥ −ε. As (1−ψ̄)ĝ = ĝ,

(hD_{x₂}−z)((1−ψ̄)û) = ĝ−(h/i)ℓ(z)g_h⊗ψe^{iζx₂}.

ĝ is carried by a compact set 𝒜̂ ⊂ 𝖡_i, and û, for x₂ ≤ ε, by 𝒜̂ and the points which are obtained from points of 𝒜̂ with ξ₂ = 0 by increasing x₂.
(Where ξ₂ ≠ 0 the operator hD_{x₂}−z is elliptic; for ξ₂ = 0 look at the formula for û.) This also shows the statement on ℓ(z)g_h. So (1−ψ̄)û is
carried by a compact subset of 𝖡_i, and (P−z)y₂ ≡ U_i(hD_{x₂}−z)((1−ψ̄)û) ≡ g'−𝖲_i(z)ℓ(z)g_h. Altogether (P−z)(y₁+y₂) ≡ g_h−𝖲_i(z)ℓ(z)g_h. Finally
y₁+y₂ and (P−z)(y₁+y₂) are carried by compact sets over B_{R₀}, where χ_R = 1. So both are O(h^∞) in L² near supp dχ_R, by elliptic regularity y₁+y₂
is O(h^∞) there in H²_h, and [P,χ_R] (y₁+y₂) ≡ 0. Since P_ω = P on B_R, it follows that (P_ω−z)χ_R(y₁+y₂) ≡ χ_R(P−z)(y₁+y₂) ≡ (P−z)(y₁+y₂). ∎

**D.6 The equation with sources on the sections.** Let a, ã, 𝒰 be as in Lemma D.3.

*Data near K.* Every orbit in K meets 𝒯 in each time interval of a certain length. So for α ∈ K there are T ≥ 0 and i with Φ^{T+2ε}(α) ∈ 𝒯∩Σ_i. Since
ã = 1 near 𝒯, a small neighbourhood 𝒪 of α satisfies (D.4), even with the condition that (x₁,ξ₁) belongs to a compact subset of the interior of {ã =
1}. Cover K by finitely many such sets 𝒪_ν, with the corresponding operators y_ν(z), ℓ_ν(z). **Now we choose w** with supp w ⊂ 𝒰∩∪\_ν𝒪_ν and w = 1
near K, and functions q_ν ∈ C_c^∞(𝒪_ν;[0,1]) with Σ_νq_ν = 1 near supp w.

*Data on the sections.* Write ã = Σ_μã_μ, a finite sum of functions ã_μ ∈ C_c^∞(int N;[0,1]), N as in the proof of Lemma D.3, with supports so small
that for every μ there are k_μ, i_μ and T_μ > 0 with supp ã_μ ⊂ Σ_{k_μ}, F(supp ã_μ) ⊂ Σ_{i_μ} and |t_ret−T_μ−2ε| < ε/8 on supp ã_μ. For ρ ∈ supp ã_μ

(D.5)  Φ^{T_μ}(Φ^{x₂}(ρ)) = Φ^{x₂'}(F(ρ)),  x₂' = x₂+T_μ−t_ret(ρ),  |x₂'+2ε| < |x₂|+ε/8.

So {Φ^{x₂}(ρ) : ρ ∈ supp ã_μ, |x₂| ≤ ¾ε} has a neighbourhood 𝒪_μ for which (D.4) holds with T_μ and i_μ. Let y_μ(z), ℓ_μ(z) be the corresponding
operators, and

𝓜⁰(z) = Σ_μℓ_μ(z)𝖲(z)Op(ã_μ): H → H.

(ℓ_ν(z) and ℓ_μ(z) take values in the component of H with the number i_ν or i_μ.) By Lemma D.4 and (D.5) 𝓜⁰(z)v_h is carried by F(supp ã).

*A projector.* Let q₀ ∈ C_c^∞(U;[0,2]) be equal to 2 near supp ã∪F(supp ã), let Π be the spectral projector of the self-adjoint operator Op(q₀) on H
for the interval [1,∞), and H₀ = ΠH. Then rank Π ≤ ‖Op(q₀)‖\_tr ≤ Ch^{−1}. If χ ∈ C_c^∞ is supported in the interior of {q₀ = 2}, then Op(χ)(I−Π) =
O(h^∞) and (I−Π)Op(χ) = O(h^∞), by the argument given for (4.3) (take there Op(q₀) for Q' and a function f ∈ C_c^∞(ℝ) supported in (−∞,3/2] which is 1
on the spectrum of Op(q₀) below 1). This holds in Hilbert–Schmidt norm, too, since Op(χ) ≡ Op(χ)Op(χ₁) if χ₁ = 1 near supp χ, and ‖Op(χ₁)‖\_HS ≤
Ch^{−1/2}. In particular Πv_h ≡ v_h if v_h is carried by supp ã∪F(supp ã).

*The operators.* For f ∈ L²(X) put f_W = −iWR_W(z)f and

Y₀(z)f = R_W(z)f+Σ_νy_ν(z)Op(q_ν)f_W,  L₀(z)f = ΠΣ_νℓ_ν(z)Op(q_ν)f_W ∈ H₀;

for v ∈ H₀ put 𝖲'(z)v = 𝖲(z)Op(ã)v, 𝓜(z)v = ΠOp(a)𝓜⁰(z)v ∈ H₀ and

Y₁(z)v = Σ_μy_μ(z)𝖲(z)Op(ã_μ)v+R_W(z)𝖲(z)(I−Op(a))𝓜⁰(z)v.

> **Lemma D.5.** (P_ω−z)Y₀(z) = I−𝖲'(z)L₀(z)+E₁(z) and (P_ω−z)Y₁(z) = 𝖲'(z)(I−𝓜(z))+E₂(z), where E₁(z): L²(X) → L²(X) and E₂(z): H₀ → L²(X) are
> holomorphic in D_h and have norms O(h^∞), uniformly in z ∈ D_h.

*Proof.* We have (P_ω−z)R_W(z)f = f+iWR_W(z)f = f−f_W. f_W is carried by supp w; so Σ_νOp(q_ν)f_W ≡ f_W, and Lemma D.4 gives (P_ω−z)Y₀(z)f ≡
f−𝖲(z)v_W, v_W = Σ_νℓ_ν(z)Op(q_ν)f_W. By the choice of the 𝒪_ν v_W is carried by a compact subset of the interior of {ã = 1}. So 𝖲(z)v_W ≡
𝖲(z)Op(ã)Πv_W = 𝖲'(z)L₀(z)f. This is the first relation. By Lemma D.4

(P_ω−z)Σ_μy_μ(z)𝖲(z)Op(ã_μ)v ≡ 𝖲(z)Op(ã)v−𝖲(z)𝓜⁰(z)v.

The function f' = 𝖲(z)(I−Op(a))𝓜⁰(z)v is carried by the compact set 𝒜 of all points Φ^s(F(ρ)) with ρ ∈ supp ã, F(ρ) ∈ supp(1−a), |s| ≤ ε/8. By Lemma
D.3 Φ^t(𝒜)∩supp w = ∅ for t ≥ 0. So WR_W(z)f' = O(h^∞) by Lemma D.2 (ii), and (P_ω−z)R_W(z)f' ≡ f'. Adding up we obtain (P_ω−z)Y₁(z)v ≡
𝖲(z)Op(ã)v−𝖲(z)Op(a)𝓜⁰(z)v. Since ã = 1 near supp a, the last term is ≡ 𝖲(z)Op(ã)ΠOp(a)𝓜⁰(z)v = 𝖲'(z)𝓜(z)v. E₁ and E₂ are holomorphic because all
other terms are. ∎

**D.7 The open quantum map.**

> **Lemma D.6.** For |ζ| < C_D one has 𝓜⁰(hζ) = V_hOp(b⁰_ζ)+O(h^∞), where supp b⁰_ζ ⊂ supp ã, b⁰_ζ is bounded in S(1), and b⁰_ζ = e^{iζt_ret}ê+O_S(h)
> with a function ê (which may depend on h), |ê| ≤ (1+Ch)ã.

*Proof.* Fix μ, write i, k, T for i_μ, k_μ, T_μ, and let v be carried by a compact set close to supp ã_μ (in the k-th component). Put Θ =
U_i^∗e^{−iTP/h}U_k. On families carried by compact subsets of κ̃_k^{−1}(𝒪_μ), Θ is a microlocally unitary FIO, which quantizes κ = κ̃_i^{−1}∘Φ^T∘κ̃_k,
and hD_{x₂}Θ ≡ ΘhD_{x₂}. By (D.5) κ(x₁,x₂;ξ₁,0) = (x₁',x₂';ξ₁',0) with (x₁',ξ₁') = F(x₁,ξ₁) and x₂' = x₂+T−t_ret(x₁,ξ₁). By definition

(D.6)  ℓ_μ(hζ)𝖲(hζ)v = e^{iζT}∫e^{−iζx₂}[ηΘ(v⊗ψe^{iζx₂})] (·,x₂)dx₂.

*Constant functions of x₂.* Let V_μv = ∫[ηΘ(v⊗ψ)] (·,x₂)dx₂, s₀ = ⅝ε and ψ̂(x₂) = ∫\_{−s₀}^{s₀}ψ(x₂−s)ds, so that ψ̂ = 1 for |x₂| ≤ ε/2 and ψ̂ = 0 for
|x₂| ≥ ¾ε. Since Θ commutes with hD_{x₂} up to O(h^∞), it commutes with the translations in x₂ by s, |s| ≤ s₀, applied to v⊗ψ. So Θ(v⊗ψ̂)(·,x₂) ≡
∫\_{x₂−s₀}^{x₂+s₀}Θ(v⊗ψ)(·,s)ds. By (D.5) Θ(v⊗ψ) is carried by a set where |x₂+2ε| ≤ ε/4. Hence

(D.7)  Θ(v⊗ψ̂) = V_μv⊗1+O(h^∞) in L²(ℝ×{|x₂+2ε| < ε/3}).

*The amplitude.* We have v⊗ψe^{iζx₂} = B_ζ(v⊗ψ̂), where B_ζ is the multiplication by ψ(x₂)e^{iζx₂}. By Egorov's theorem ΘB_ζ ≡ Op(β_ζ)Θ on the
families considered, where β_ζ ∈ C_c^∞ is supported in {|x₂+2ε| < ε/3} and β_ζ(x₁,x₂,ξ₁,0) = (ψe^{iζ·})(x₂−T+t_ret(F^{−1}(x₁,ξ₁)))+O_S(h) for (x₁,ξ₁)
near F(supp ã_μ). We insert this and (D.7) into (D.6) and use (4.1):

ℓ_μ(hζ)𝖲(hζ)v ≡ e^{iζT}∫e^{−iζx₂}[Op(β_ζ)(V_μv⊗1)] (·,x₂)dx₂ = Op(γ_ζ)V_μv,  γ_ζ = e^{iζt_ret∘F^{−1}}+O_S(h) near F(supp ã_μ),

because e^{iζT}e^{−iζx₂}e^{iζ(x₂−T+t_ret∘F^{−1})} = e^{iζt_ret∘F^{−1}} does not depend on x₂ and ∫ψ = 1.

*V_μ.* For q ∈ C_c^∞ supported near supp ã_μ, V_μOp(q)v ≡ Op(q')V_μv with q' = q∘F^{−1}+O_S(h). To see this, apply Θ to Op(q⊗1)(v⊗ψ̂) = Op(q)v⊗ψ̂,
where q⊗1 is q regarded as a function of (x₁,x₂,ξ₁,ξ₂); since ΘOp(q⊗1)Θ^∗ commutes with hD_{x₂} up to O(h^∞), its symbol does not depend on x₂, and on
functions of the form v'⊗1 it acts as Op(q')⊗I; now use (D.7). By this property V_μ is an h-FIO quantizing F near supp ã_μ ([NSZ11, §3.3]). Let χ₃ ∈
C_c^∞(ℝ) be supported in {|x₂+2ε| < ε/8}, ∫χ₃dx₂ = 1. For v, v' as above (D.7), Egorov's theorem and (4.1) give

⟨V_μv,V_μv'⟩ ≡ ⟨χ₃Θ(v⊗ψ̂),Θ(v'⊗ψ̂)⟩ = ⟨Θ^∗χ₃Θ(v⊗ψ̂),v'⊗ψ̂⟩ ≡ ⟨Op(1+O_S(h))v,v'⟩,

since Θ^∗χ₃Θ has the symbol χ₃(x₂+T−t_ret)+O_S(h) at ξ₂ = 0, which is supported in {|x₂| < ε/3}, where ψ̂ = 1, and has the integral 1+O_S(h) over x₂.
So near supp ã_μ V_μ^∗V_μ ≡ Op(1+O_S(h)). As V_h is a microlocally unitary quantization of F there, V_μ ≡ V_hOp(e_μ) with e_μ ∈ S(1) ([Q4], with B =
V_h^∗V_μ), and |e_μ|² = 1+O(h).

*Sum.* 𝓜⁰(hζ) = Σ_μOp(γ_ζ)V_μOp(ã_μ)+O(h^∞), and by Egorov's theorem for V_h this is V_hOp(b⁰_ζ)+O(h^∞) with supp b⁰_ζ ⊂ supp ã and b⁰_ζ =
e^{iζt_ret}Σ_μe_μã_μ+O_S(h). Put ê = Σ_μe_μã_μ; then |ê| ≤ (1+Ch)Σ_μã_μ = (1+Ch)ã. ∎

*Existence of V_h.* In §4.2 V_h is a realization of the operator 𝓜(0) of [NSZ11]. The construction of the last proof gives an operator V_h as in D.1,
too, without reference to [NSZ11]. Let 𝒱̄ ⊂ int N₀; this is no restriction, since 𝒱 can be made smaller in Theorem 5. Near every point of 𝒱̄ there is
an operator V_μ as above, and two of them agree microlocally where both are defined, because changing T amounts to a translation in x₂, which does not
change the integral defining V_μ. Let V_h be ΣV_μOp(χ_μ), with finitely many functions χ_μ ∈ C_c^∞, χ_μ ≥ 0, supported where V_μ is defined, Σχ_μ ≤ 1,
Σχ_μ = 1 near 𝒱̄, multiplied from the right by an operator Op(1+O_S(h)) such that V_h^∗V_h ≡ I microlocally near 𝒱̄. Then V_h^∗V_h ≡ Op(c) with c ≤
1+Ch, so ‖V_h‖ ≤ 1+Ch by the sharp Gårding inequality, and V_hV_h^∗ ≡ I microlocally near F(𝒱̄), because V_h has a microlocal inverse there. V_h is
compactly microlocalized, because the χ_μ have compact supports and the U_i are compactly microlocalized.

**D.8 End of the proof of Proposition D.** For small h I+E₁(z) is invertible. Put Y₀' = Y₀(I+E₁)^{−1}, L₀' = L₀(I+E₁)^{−1}, Y₁' = Y₁−Y₀'E₂ and

𝐌(ζ) = 𝓜(hζ)−L₀'(hζ)E₂(hζ) on H₀,  extended by 0 to the orthogonal complement of H₀.

All these operators are holomorphic in z = hζ ∈ D_h. Lemma D.5 gives the exact identities

(D.8)  (P_ω−z)Y₀' = I−𝖲'L₀',  (P_ω−z)Y₁' = 𝖲'(I−𝓜)+E₂−(I−𝖲'L₀')E₂ = 𝖲'(I−𝐌).

So, where det(I−𝐌) ≠ 0, (P_ω−z)(Y₀'+Y₁'(I−𝐌)^{−1}L₀') = I, and since P_ω−z has index 0,

(D.9)  (P_ω−z)^{−1} = Y₀'(z)+Y₁'(z)(I−𝐌(ζ))^{−1}L₀'(z).

*(2), (3).* By Lemma D.6 and the calculus Op(a)𝓜⁰(hζ) = V_hOp(b_ζ)+O(h^∞) with b_ζ = (a∘F)b⁰_ζ+O_S(h), supp b_ζ ⊂ supp ã; this gives (3). V_hOp(b_ζ)
is microlocalized in F(supp ã) and supp ã; so ΠV_hOp(b_ζ)Π−V_hOp(b_ζ) = O(h^∞) in Hilbert–Schmidt norm. L₀' is bounded by a power of 1/h. So
𝐌(ζ)−ΠV_hOp(b_ζ)Π has operator norm O(h^∞) and rank ≤ Ch^{−1}, hence Hilbert–Schmidt norm O(h^∞), and (2) follows.

*(1).* Let t₀ = min_{supp ã}t_ret and ζ = iY, 0 < Y < C_D. By (2), (3) ‖𝐌(iY)‖ ≤ e^{−Yt₀}+O(h^{1/2}) < 1 for small h. So det(I−𝐌(ζ)) does not vanish
identically in |ζ| < C_D. Let hζ₀ be a resonance and let k be the order of ζ₀ as a zero of det(I−𝐌(ζ)), k ≥ 0. Near ζ₀ one has I−𝐌(ζ) =
A₁(ζ)diag((ζ−ζ₀)^{k_i})A₂(ζ) on H₀, with A₁, A₂ holomorphic and invertible, k_i ≥ 0, Σk_i = k (local Smith normal form in an orthonormal basis (e_i)
of H₀). So by (D.9) (P_ω−z)^{−1} is the sum of the holomorphic operator Y₀'(z) and of the terms (ζ−ζ₀)^{−k_i}a_i(ζ)⊗b_i(ζ) with a_i(ζ) =
Y₁'(hζ)A₂(ζ)^{−1}e_i and the functionals b_i(ζ)f = ⟨A₁(ζ)^{−1}L₀'(hζ)f,e_i⟩, all holomorphic, and the residue of such a term is a sum of k_i operators
of rank ≤ 1. Hence rank ∮(P_ω−z)^{−1}dz ≤ k, the integral being taken over a small circle around hζ₀, and by (D.2) the multiplicity of the resonance
is ≤ k. ∎

# Part II. What is needed in addition for Theorem 6

## 8. Other ends: conic and even asymptotically hyperbolic ends, mixtures

**8.1 Statement.** (X,g) is now a complete smooth surface which is the union of a compact set and finitely many ends, each
of one of the following three types.

* (E) *Euclidean*: isometric to ℝ²∖B(0,R).
* (C) *asymptotically conic, analytic in the radial variable*: isometric to (r₀,∞)×S¹ with a metric dr²+f(r,θ)²dθ², where f extends to a smooth
  function on 𝒮×S¹, 𝒮 = {r ∈ ℂ : |r| > r₀, |arg r| < ω₀}, which is holomorphic in r, and f(r,θ)/r → 𝖺(θ) > 0 as |r| → ∞, uniformly on 𝒮×S¹ together
  with all derivatives in θ. Examples are the cones dr²+𝖺²r²dθ² with a constant 𝖺 > 0; type (E) is the case 𝖺 = 1.
* (H) *even asymptotically hyperbolic*: a neighbourhood of a boundary circle S¹ of a compactification, in which
  g = (dy₁²+𝗄(y₁²))/y₁², where t ↦ 𝗄(t), t ∈ [0,1), is a smooth family of metrics on S¹ up to t = 0 (this is (3.4) of
  arXiv:1609.03550).

V ∈ C_c^∞(X;ℝ), P(h) = −h²Δ_g+V. X is complete, so P(h) is essentially self-adjoint on C_c^∞(X). Resonances are the poles of
the meromorphic continuation of R(z) = (P(h)−z)^{−1}: L²_comp(X) → L²_loc(X) from Im z > 0, and the multiplicity of z₀ is the rank of
∮\_{z₀}R(z)dz. (That the continuation exists in every disc D(E,C_Dh), for h < h₀(C_D), is reproved below.)

> **Theorem 6.** Let E > 0 be a regular energy of such a P(h), and let K_E be nonempty and uniformly hyperbolic. Then the
> conclusion of Theorem 1 holds: for 0 < γ < |𝒫_E(1)|/2 there is ε₀ > 0 with N_h(γ) ≤ Ch^{−d+ε₀}, 0 < h < h₀.

(K_E is automatically compact, by (8.3) below.) If all ends are of type (E) this is contained in Theorem 1. If all ends are of type (H) these are the
manifolds of §3.1 of arXiv:1609.03550. Manifolds with asymptotically conic ends are the scattering manifolds in the technical sense of the word (see
for instance §6 of [DV12]); the analyticity in (C) is what makes complex scaling in the radial variable possible. (Complex scaling for a class of
asymptotically Euclidean manifolds is due to Wunsch and Zworski, as quoted on pp. 41, 45 of arXiv:1609.03550; we have not
opened that paper, and the little that is needed here is proved in §8.4.) At the end of the section Theorem 6 is stated for more general ends, §8.9,
and it is shown that some condition on the ends is necessary, §§8.10, 8.11.

[The next paragraph describes the first proof. In D.9 the same operators P₂, P₀ are used, but what is glued is the resolvent of the operator with absorption, and not a Grushin problem. §§8.5–8.11, to which the text refers, are not part of this file, except for the two passages below, which D.9 uses; the rest is not needed for Theorem 6.]

The idea is to change the ends of types (C) and (H) far away into Euclidean ends, which does not change K_E, to take the Grushin problem of [NSZ11]
for the new operator, and to glue it with the resolvent of a *nontrapping* operator having the old ends. The gluing scheme is the one of Datchev and
Vasy [DV12, §3]; here it is applied to a Grushin problem instead of a resolvent. (For negatively curved surfaces with V = 0 a direct construction of
the Grushin problem with Vasy's method is in [Tao24]; see §7.) Only an *upper* bound for the multiplicities of resonances is needed, and this makes
the argument short. (D.9 is a second proof of Theorem 6, in which the Grushin problem of [NSZ11] is not used.)

We normalize as in §1.2; so the energy is 0, and p = |ξ|²_g+V/E−1 with the original E. As in §6, 𝒫(1) < 0 by Lemma 2.1, and there is a Poincaré
section by Lemma 2.2; the sections Σ_j, the return map F and β ∈ (γ,|𝒫(1)|/2) are chosen as in §§3, 5, and Ω, L are as in Theorem 5. We consider

z ∈ D := D(0,C_Dh),  where the constant C_D satisfies **C_D > sup_{ζ∈Ω}|ζ|**, so that hΩ ⊂ D.

(Ω depends only on γ, β, R₁ and the dynamics near K, and everything below holds for every fixed C_D if h < h₀(C_D). The order of the choices is: Σ_j,
of small diameter as in §8.5; P₂ and P₀; β, Ω and L; M; C_D; h₀.)

**8.2 Coordinates in the ends.** In an end of type (H) put r = −log y₁. Then g = dr²+f(r,θ)²dθ² with f² = e^{2r}𝗄(e^{−2r}), and ∂\_r log f =
1+O(e^{−2r}). For type (E) use polar coordinates; for type (C) ∂\_rf → 𝖺 as r → ∞ by Cauchy's estimate. After a translation in r each end is
(−1,∞)\_r×S¹_θ with

(8.1)  g = dr²+f(r,θ)²dθ²,  ∂\_rf > 0,  V = 0;

type (E) means f = r+c with a constant c > 1. If f is as in (C), so is f(·+c,θ), c ∈ ℝ, with the same 𝖺, a larger r₀ and a smaller ω₀; and by Cauchy's
estimates ∂\_r^k∂\_θ^l(f/r−𝖺) = o(|r|^{−k}) as |r| → ∞ in every smaller sector, for all k, l ≥ 0. For s > −1 let X_{<s} be the complement of the sets
{r ≥ s} of all the ends; it is relatively compact. Let ρ, η be dual to r, θ. On p = 0 we have ρ²+η²/f² = 1 and

(8.2)  ṙ = 2ρ,  ρ̇ = 2η²∂\_rf/f³ ≥ 0,  and ρ̇ > 0 where ρ = 0.

Consequently, for s > −1:

(8.3) (a) an orbit in p^{−1}(0) which at time 0 is at a point with r ≥ s, ρ ≥ 0 stays in {r ≥ s} for t ≥ 0, r is nondecreasing for t ≥ 0, and r → ∞ as
t → +∞; (b) an orbit which at time 0 is at a point with r ≥ s, ρ ≤ 0 stays in {r ≥ s} for t ≤ 0, and r increases to ∞ as t → −∞.

Indeed in (a) ρ stays ≥ 0 as long as r ≥ s, so r never decreases, and ρ ≥ ρ(t₁) > 0 for t ≥ t₁ > 0; (b) is (a) for the reversed flow. In particular no
bounded orbit meets {r > −1}, so K ∩ {r > −1} = ∅ and K is compact.

**8.3 The operator P₂ (Euclidean ends, same trapped set).** In each end of type (C) or (H) replace f by a function f₂ with f₂ = f for r ≤ 6, ∂\_rf₂ >
0, and f₂ = r+c₂ for r ≥ b, where b > 6 and c₂ are constants, b being the same for all ends. (Let μ₁ ∈ C^∞(ℝ;[0,1]), μ₁ = 0 for r ≤ 6, μ₁ = 1 for r ≥ 7.
The function f̂ with f̂ = f for r ≤ 6 and ∂\_rf̂ = (1−μ₁)∂\_rf+μ₁ is increasing in r and equals r+c(θ) for r ≥ 7; put f₂ = f̂+μ₂(r)(c₂−c(θ)) with μ₂ =
0 for r ≤ 7, μ₂ = 1 for r ≥ b, |μ₂'||c₂−c(θ)| ≤ 1/2, which is possible if b is large.) Ends of type (E) are not changed. Let g₂ be the new metric on X
and P₂ = −h²Δ_{g₂}+V (normalized in the same way), p₂ its principal symbol and Φ₂^t the Hamilton flow of p₂. P₂ is in the class of §2.1 of [NSZ11]
with n = 2, and

(8.4)  P₂ = P on X_{<6}.

(8.3) holds for g₂ too. So the trapped set of P₂ in p₂^{−1}(0) is contained in X_{<−1/2}, is equal to K, and the two flows coincide near K; energy 0
is regular for P₂. Hence P₂ satisfies the hypotheses of Theorem 1, with the same d and the same pressure.

**8.4 The operator P₀ (same ends, no trapping).** For every end we choose a complete metric g₀ on ℝ², in polar coordinates g₀ = dr̃²+f₀(r̃,θ)²dθ²,
with f₀ = r̃ near r̃ = 0, ∂\_{r̃}f₀ > 0 for r̃ > 0, which for r̃ ≥ c₀ is the given end {r ≥ 0}, r̃ = r+c₀. For type (E) take the flat metric. For
types (C) and (H) take 0 < δ₀ < min_θf(0,θ), any c₀ > δ₀, f₀ = r̃ for r̃ ≤ δ₀, and any increasing interpolation on [δ₀,c₀]. We write r = r̃−c₀ also on
ℝ². P₀ is −h²Δ_{g₀}, normalized, on the disjoint union X₀ of these planes, p₀ is its principal symbol and Φ₀^t the Hamilton flow of p₀; so

(8.5)  P₀ = P on the part {r > 0} of the ends.

*All orbits of P₀ in p₀^{−1}(0) go to infinity for t → ±∞.* Let an orbit be given which does not go to infinity for t → +∞. By (8.2), which holds for
r̃ > 0, ρ < 0 at all times t ≥ 0 at which r̃ > 0, for otherwise (8.3)(a) applies. If the orbit meets r̃ = 0, where the metric is flat, it has ρ > 0
immediately afterwards, a contradiction. So r̃ decreases to a limit r̃_∞ ≥ 0, and ρ, which is nondecreasing, tends to 0. If r̃_∞ > 0, then η²/f₀² → 1
and liminf ρ̇ ≥ min_θ 2∂\_{r̃}f₀/f₀(r̃_∞,θ) > 0, which is impossible. If r̃_∞ = 0, a straight line of the flat disc would converge to the origin,
which is impossible. The case t → −∞ follows by reversal.

Let R₀(z) = (P₀−z)^{−1}, Im z > 0. WF_h denotes the semiclassical wave front set of polynomially bounded families in L²_loc (points at fibre infinity
included).

> **Lemma 8.1.** For h < h₀(C_D), R₀(z): L²_comp(X₀) → L²_loc(X₀) continues holomorphically from D∩{Im z > 0} to D, and  
> (i) for χ ∈ C_c^∞(X₀) there is N with ‖χR₀(z)χ‖\_{L²→H²_h} ≤ Ch^{−N} for z ∈ D;  
> (ii) if z_h ∈ D and f_h ∈ L²(X₀) are supported in a fixed compact set, ‖f_h‖ ≤ h^{−N'}, and α ∈ WF_h(R₀(z_h)f_h), then either α ∈ WF_h(f_h), or
> p₀(α) = 0 and Φ₀^{−t}(α) ∈ WF_h(f_h) for some t ≥ 0.
>
> The bound h₀(C_D) for the continuation does not depend on any supports; in (i) the numbers N, C and the range of h may depend on χ.

*Proof.* R₀ is a direct sum over the ends. *Type (E).* R₀(z) has the kernel (i/4h²)H₀^{(1)}((1+z)^{1/2}|x−y|/h), holomorphic in z ∈ D, and
|Im(1+z)^{1/2}|/h ≤ C. So the kernel is O(h^{−2}(1+|log(|x−y|/h)|)) for |x−y| ≤ h and O(h^{−3/2}|x−y|^{−1/2}) for h ≤ |x−y| ≤ C. This gives (i) with
L² in place of H²_h by Schur's lemma, and then (i) by elliptic regularity. Away from the diagonal the kernel is h^{−3/2} times a symbol times
e^{i|x−y|/h}. In this proof ∪supp f_h denotes the closure of the union over all h; it is compact. So over the complement of this set

(8.6)  WF_h(R₀(z_h)f_h) ⊂ {(x,ξ) : ξ = (x−y)/|x−y|, y ∈ ∪supp f_h}.

If p₀(α) ≠ 0 and α ∉ WF_h(f_h) then α ∉ WF_h(R₀f_h) by ellipticity. Let p₀(α) = 0 and Φ₀^{−t}(α) ∉ WF_h(f_h) for all t ≥ 0. For T large the point
Φ₀^{−T}(α) and its backward ray lie outside the compact set ∪supp f_h, so Φ₀^{−T}(α) ∉ WF_h(R₀f_h) by (8.6); by propagation of singularities along the
segment {Φ₀^{−t}(α)}\_{0≤t≤T} (Im z_h = O(h)) α ∉ WF_h(R₀f_h). *Type (H).* This is Theorem 4.3 of [Vas13] for the nontrapping even asymptotically
hyperbolic surface (ℝ²,g₀). In the notation there P₀−z = h²(Δ−¼−σ²) (Δ ≥ 0 and dimension 2, after the normalization), σ² = (1+z)/h²−¼, so that Re σ ~
1/h and |Im σ| ≤ C for z ∈ D. The theorem gives the meromorphic continuation in σ; for |Im σ| < C and |Re σ| large it gives the estimate
‖χ𝓡(σ)χ‖\_{H^{s−1}\_h→H^s_h} ≤ Ch, s > ½+C (there with weights x^{iσ+c}, x a boundary defining function, c ∈ ℝ; over supp χ multiplication by x^{±iσ}
is bounded on H^s_h, uniformly in h, because h|σ| and |Im σ| are bounded), so there are no poles in D for small h. We take s ≥ 2; then
‖χR₀(z)χ‖\_{H^{s−1}\_h→H²_h} ≤ Ch^{−1}. It also gives the "semiclassically outgoing" property, which is (ii) for α in the characteristic set and f_h ∈
H^{s−1}\_h. (We read the theorem with the spectral parameter z' = hσ = (1+z−h²/4)^{1/2} = 1+O(h), so that R₀(z) = h^{−2}𝓡(h^{−1}z'). Here z' depends
on h, with Im z' = O(h) and Re z' → 1, which is the situation of the theorem; we use its estimates and its outgoing property uniformly for z ∈ D, as
the semiclassical estimates of §2.8 there are stated for spectral parameters in a compact set that does not contain 0, with imaginary part ≥ −Ch. In
the proof of the theorem the function φ of the conjugation by e^{−iσφ} may be taken constant on a given compact subset of X₀°, see the end of that
proof; over such a set this conjugation is multiplication by a constant, so it changes neither WF_h nor the characteristic set and the
bicharacteristics there, which are p₀^{−1}(0) and the orbits of Φ₀, up to a positive change of parameter, and for Re z' > 0 singularities propagate
forward along them, as is said at the end of that proof. This remark was added when the text was prepared for submission.) (If WF_h^s is read there as
the set where a family is not O(1) in H^s_h, apply the statement to h^{−N}f_h for all N. One neighbourhood of α serves all N: let 𝒪 be the set of all
points which are not in WF_h(f_h) and, if they are characteristic, have no point of WF_h(f_h) on their backward orbit. 𝒪 is open, because WF_h(f_h) is
closed and the backward orbits starting near a characteristic point leave the compact set ∪supp f_h for good within a uniform time. So for a compact
neighbourhood of α in 𝒪 a finite covering, which may depend on N, gives R₀(z_h)f_h = O(h^N) there.) For α outside the characteristic set (ii) is
ellipticity. It remains to pass from H^{s−1}\_h to L². Let A = Op_h(a), a ∈ C_c^∞(T^∗X₀), a = 1 near p₀^{−1}(0)∩T^∗supp χ, realized with compactly
supported kernel. By ellipticity (1−A)χ = (P₀−z)Q(z)+r(z), where Q(z) ∈ Ψ_h^{−2} has compactly supported kernel, r(z) = O(h^∞): L² → C_c^∞, and both
are holomorphic in z ∈ D. Hence for Im z > 0

R₀(z)χ = R₀(z)(Aχ+r(z))+Q(z).

Aχ+r(z) maps L² to H^{s−1}\_h with norm O(1) and with values supported in a fixed compact set. So the right-hand side continues holomorphically to D,
and this defines the continuation of R₀(z) on L²_comp. As A and Q(z) do not enlarge WF_h, (i) and (ii) follow.

*Type (C).* In this part of the proof r denotes the polar coordinate r̃ of ℝ². We use only that g₀ = dr²+f₀(r,θ)²dθ² with f₀ = r near r = 0, ∂\_rf₀ >
0, and f₀ as in (C) for large r; the argument is complex scaling in r.

(a) *Scaling.* Let G₁ ∈ C^∞([0,∞)), G₁ = 0 on [0,1], G₁' > 0 on (1,∞), G₁(t) = t for t ≥ 2, G₁' ≤ 4, and G(r) = r₁G₁(r/r₁) with a large parameter r₁.
For small real τ the map (r,θ) ↦ (r_τ,θ), r_τ = r+τG(r), is a diffeomorphism ψ_τ of ℝ², equal to the identity for r ≤ r₁, and U_τu = j_τ^{1/2}(u∘ψ_τ),
j_τ = r_τ'f₀(r_τ,θ)/f₀(r,θ), is unitary on L²(X₀). Hence

(8.6a)  P_τ := U_τP₀U_τ^{−1} = j_τ^{1/2}( −h²(r_τ'f₀(r_τ,θ))^{−1}[∂\_r(f₀(r_τ,θ)/r_τ')∂\_r+∂\_θ(r_τ'/f₀(r_τ,θ))∂\_θ]−1 )j_τ^{−1/2}.

Since G ≤ 2r and f₀(r,θ) = r(𝖺(θ)+o(1)) in 𝒮, the right-hand side of (8.6a) makes sense for complex τ, |τ| ≤ τ₀, if τ₀ is small and r₁ ≥ r̄₁; it is a
differential operator of order 2 whose coefficients are holomorphic in τ, and P_τ = P₀ for r ≤ r₁. The metric g₀ has bounded geometry, and G/r, G',
r₁G'', r₁²G''' are bounded independently of r₁; so, by elliptic regularity, ‖(P_τ−P₀)u‖ ≤ C|τ|(‖P₀u‖+‖u‖) for u ∈ H² = H²(X₀), with C independent of
τ, of h ≤ 1 and of r₁ ≥ r̄₁. As P₀ ≥ −1, it follows for small τ₀ and real λ ≥ 3 that P_τ+λ: H² → L² is invertible for |τ| ≤ τ₀, with an inverse which
is holomorphic in τ. Let 1_< be the indicator function of {r < r₁}. For real τ the operators U_τ^{±1} act as the identity on functions supported in {r
≤ r₁}, and 1_<U_τ = 1_<; so 1_<(P_τ+λ)^{−1}1_< = 1_<(P₀+λ)^{−1}1_<. By holomorphy this is true for all |τ| ≤ τ₀, and in the same way with −λ replaced
by any z near −λ.

(b) *The symbol.* Fix a small ω ∈ (0,τ₀] and put P₀^ω = P_{iω}. Its semiclassical principal symbol is

p₀^ω = ρ²/(1+iωG')²+η²/f₀(r+iωG,θ)²−1.

Here Im(1+iωG')^{−2} = −2ωG'/(1+ω²G'²)² and Im f₀(r+iωG,θ)^{−2} = −2G∫₀^ωRe[(∂\_rf₀/f₀³)(r+itG,θ)]dt. By Cauchy's estimate ∂\_rf₀/f₀³ =
r^{−3}(𝖺^{−2}+o(1)) as |r| → ∞ in a smaller sector, so the integrand is positive if ω is small and r₁ ≥ r̄₁. As G and G' vanish for r ≤ r₁ and are
positive for r > r₁,

(8.6b)  Im p₀^ω ≤ 0 everywhere, p₀^ω = p₀ for r ≤ r₁, and p₀^ω ≠ 0 at all points with r > r₁,

for if Im p₀^ω = 0 and r > r₁, then ρ = η = 0 and p₀^ω = −1. Also |p₀^ω| ≥ c(ρ²+η²/f₀²) for large (ρ,η/f₀), since both denominators have small
arguments.

(c) *Infinity and continuation.* For r ≥ 2r₁ we have r_{iω} = (1+iω)r. Integration by parts in (8.6a) gives for v ∈ H² supported in {r ≥ r₂}, as r₂ →
∞,

⟨(P₀^ω−z)v,v⟩ = (1+iω)^{−2}‖h∇v‖²−(1+z)‖v‖²+o(1)(‖h∇v‖²+‖v‖²),

uniformly for h ≤ 1 and bounded z, since f₀((1+iω)r,θ)/f₀(r,θ) → 1+iω, j_{iω} → (1+iω)², ∂\_rlog j_{iω} = o(1/r), ∂\_θlog j_{iω} = o(1). Let Σ_ω =
{(1+iω)^{−2}t−1 : t ≥ 0}. If z ∉ Σ_ω, then (1+iω)^{−2} and −(1+z) lie in an open half plane bounded by a line through 0. Hence

(8.6c)  ‖v‖+‖h∇v‖ ≤ C‖(P₀^ω−z)v‖ for all v ∈ H² supported in {r ≥ r₂},

with C and r₂ uniform for z in compact subsets of ℂ∖Σ_ω. The same is true for the adjoint (P₀^ω)^∗ = P_{−iω} with z replaced by z̄ (f₀ is real for
real r, so f₀(r̄,θ) is the complex conjugate of f₀(r,θ)). By these two estimates, interior elliptic regularity and Rellich's theorem P₀^ω−z: H² → L²
is a Fredholm operator for z in the connected set ℂ∖Σ_ω. Its index is 0, because P₀^ω+λ is invertible, and (P₀^ω−z)^{−1} is meromorphic in ℂ∖Σ_ω by
the analytic Fredholm theorem. The half plane {Im z > 0} and −λ lie in the same component of ℂ∖(Σ_ω∪[−1,∞)); so by (a) 1_<R₀(z)1_< =
1_<(P₀^ω−z)^{−1}1_< for Im z > 0, and the right-hand side is the meromorphic continuation of 1_<R₀(z)1_< to ℂ∖Σ_ω, which contains D if h is small,
uniformly in r₁ ≥ r̄₁.

(d) *Bound.* We claim that there are N and h₀ with ‖(P₀^ω−z)^{−1}‖\_{L²→L²} ≤ h^{−N} for z ∈ D, h < h₀; in particular there are no poles in D.
Otherwise, as the index is 0, for every N there are h_N < 1/N, z_N ∈ D(0,C_Dh_N) and u_N ∈ H² with ‖u_N‖ = 1 and ‖(P₀^ω−z_N)u_N‖ ≤ h_N^N. Consider the
wave front set of the family (u_N), h = h_N → 0. By ellipticity and (8.6b) it is contained in {p₀ = 0, r ≤ r₁}. Let α be a point of this set. Since no
orbit of P₀ is trapped, the backward orbit of α leaves {r ≤ r₁} at a time −t₁ ≤ 0, where r = r₁ and ρ ≤ 0. The Hamilton flow of Re p₀^ω is the flow of
p₀ for r ≤ r₁, and Re p₀^ω−p₀ vanishes to infinite order at r = r₁. So, by (8.2), the backward orbit of α under the flow of Re p₀^ω also enters {r >
r₁} at the time −t₁ (if ρ < 0 there, r increases backwards in time; if ρ = 0, then r has a nondegenerate minimum). There the wave front set is empty.
Because Im p₀^ω ≤ 0 (that is, q = −Im p₀^ω ≥ 0) and Im z_N = O(h_N), regularity propagates forward along this flow [Q6], and α is not in the wave
front set. So u_N = O(h_N^∞) in H¹_h on every compact set. Applying (8.6c) to χ_∞u_N, χ_∞ = 1 for r ≥ r₂+1, supp χ_∞ ⊂ {r ≥ r₂}, we obtain ‖u_N‖ =
O(h_N^∞), a contradiction.

(e) *Conclusion.* If supp χ ⊂ {r < r₁}, (i) follows from (c), (d) and elliptic regularity, for h < h₀(C_D,r₁). For the continuation alone h₀ can be
chosen independent of r₁. Let R₀(z) be known to be holomorphic in D as an operator on {r < r₁}, and suppose that for some r₁' > r₁ the continuation
(c) of 1_{r<r₁'}R₀(z)1_{r<r₁'} has a pole z₀ ∈ D, with leading coefficient A. The kernel A(x,y) is symmetric, because P₀ is real, (P₀−z₀)A = 0 in {r <
r₁'}, and A(x,y) = 0 if r(x), r(y) < r₁. By unique continuation A(x,y) = 0 if r(y) < r₁, by symmetry this holds if r(x) < r₁, and again by unique
continuation A = 0, a contradiction. For (ii) let α ∉ WF_h(f_h). Take r₁ larger than r(α) and than r on ∪supp f_h. Then u_h = (P₀^ω−z_h)^{−1}f_h is
polynomially bounded by (d) and equal to R₀(z_h)f_h for r < r₁. If p₀(α) ≠ 0, then α ∉ WF_h(u_h) by ellipticity. If p₀(α) = 0 and the backward orbit
of α does not meet WF_h(f_h), the propagation argument of (d) applies, since f_h = 0 near {r ≥ r₁}, and gives α ∉ WF_h(u_h). ∎

[From §8.5, choice of the sections. Only their position over X_{<1/4} is used; ε_∗ and the flow boxes Ω_j'' belong to the first proof]


The discs Σ_j are taken of small diameter, which is possible by
Lemma 2.2, and the number ε_∗ of §4.1 is taken small too. All these discs meet K; as K ⊂ X_{<−1/2}, the sections and their flow boxes Ω_j'' then lie
over X_{<1/4}.

[From §8.6, the cutoffs]


Let χ₂, χ̃₂, χ̃₀ ∈ C^∞(X;[0,1]) be functions of r in the ends, constant elsewhere, with

χ₂ = 1 on X_{<3}, supp χ₂ ⊂ X_{<7/2}; χ₀ = 1−χ₂; χ̃₂ = 1 on X_{<4}, supp χ̃₂ ⊂ X_{<5}, dχ̃₂ supported in {4 ≤ r ≤ 5}; χ̃₀ = 1 on {r ≥ 2}, supp χ̃₀ ⊂
{r ≥ 1}, dχ̃₀ supported in {1 ≤ r ≤ 2}.

Then χ̃_jχ_j = χ_j, χ₂dχ̃₂ = 0, χ₀dχ̃₀ = 0.

[The conditions (A1), (A2), (A2') which are mentioned in D.9 are those of §8.9 for more general ends. They are not part of this file and not needed for Theorem 6.]

**D.9 The ends of §8.** Let P now be as in Theorem 6, or as in §8.9 with (A1) and (A2), normalized, with 𝒫(1) < 0. *Proposition D holds for P, too.*
So Theorem 6 follows from Theorem 5 and Lemma 3.7 as Theorem 1 does at the end of §6, without Theorem 2 of [NSZ11].

*Proof.* We use §§8.2–8.4 and the functions χ₂, χ̃₂, χ₀, χ̃₀ of §8.6. The ends of P₂ are Euclidean for r ≥ b, P₂ = P on X_{<6}, P₀ = P on {r > 0}, and
K and the flows near K are the same for P and P₂. As in §8.5 the sections are chosen over X_{<1/4}. By (8.3) an orbit segment in p^{−1}(0) whose end
points lie over X_{<1/4} lies over X_{<1/4}. So for small ε and small sets 𝒪_ν, 𝒪_μ all orbit segments and flow boxes near K which are used in D.4–D.7
lie over X_{<1/2}. We apply D.2–D.7 to P₂, with R so large that P₂^ω := (P₂)\_ω = P₂ on X_{<6}, with W and Op(q_ν) having kernels supported in
X_{<1/2}×X_{<1/2}, with U_i taking values in the functions supported in X_{<1/2}, and with a function χ_∗ ∈ C_c^∞(X_{<1}), χ_∗ = 1 on X_{<1/2}, in
place of χ_R. Let R_{W,2}(z) = (P₂^ω−iW−z)^{−1}. All operators defined in D.5 and D.6 except R_W(z), Y₀(z), Y₁(z), L₀(z) are taken over from P₂.

*The operator R_W(z).* For z ∈ D_h put 𝓕_W = χ̃₂R_{W,2}(z)χ₂+χ̃₀R₀(z)χ₀: L²_comp(X) → H²_loc(X). Since χ̃_jχ_j = χ_j, Wχ̃₀ = 0 and Wχ̃₂ = χ̃₂W = W,

(P−iW−z)𝓕_W = I+𝒜₂+𝒜₀,  𝒜₂ = [P,χ̃₂]R_{W,2}(z)χ₂,  𝒜₀ = [P,χ̃₀]R₀(z)χ₀,

and 𝒜₂² = 𝒜₀² = 0, because χ₂dχ̃₂ = 0 and χ₀dχ̃₀ = 0. The values of 𝒜₂ are supported in {4 ≤ r ≤ 5}, those of 𝒜₀ in {1 ≤ r ≤ 2}, and on L²(X_{<6})
both operators are bounded by powers of 1/h (Lemmas D.2 (i) and 8.1 (i)).

The norm of 𝒜₀𝒜₂ on L²(X_{<6}) is O(h^∞), uniformly in z ∈ D_h. To see this, choose for every h a z = z_h ∈ D_h and a unit vector v_h ∈ L²(X_{<6}) for
which the supremum of ‖𝒜₀𝒜₂v‖ is attained up to a factor 2, and let f_h = 𝒜₂v_h; then χ₀f_h = f_h, because χ₀ = 1 for r ≥ 7/2. By Lemma D.2 (ii) a
point of WF_h(R_{W,2}(z)χ₂v_h) over {4 ≤ r ≤ 5} satisfies p = 0 and is of the form Φ₂^t(α) with t ≥ 0 and r(α) ≤ 7/2; so ρ > 0 there by (8.3)(b), and
WF_h(f_h) ⊂ {4 ≤ r ≤ 5, p = 0, ρ > 0}. Let α ∈ WF_h(R₀(z)f_h) with r(α) < 4. Since f_h = 0 for r < 4, Lemma 8.1 (ii) gives p₀(α) = 0 and α = Φ₀^t(q)
with t ≥ 0, q ∈ WF_h(f_h). By (8.3)(a) for g₀, r(α) ≥ r(q) ≥ 4, a contradiction. So WF_h(R₀(z)f_h) has no point over {r < 4}, and 𝒜₀f_h =
[P,χ̃₀]R₀(z)f_h = O(h^∞) in L². (Lemma D.2 (ii) gives here the property which Lemma 8.2 proves for the Grushin problem; the rest is the argument of
Lemma 8.3.)

Put 𝒞 = I−𝒜₂−𝒜₀+𝒜₂𝒜₀ and 𝒮 = −𝒜₀𝒜₂+𝒜₀𝒜₂𝒜₀; then (I+𝒜₂+𝒜₀)𝒞 = I+𝒮. 𝒮 maps L²_comp(X) to L²(X_{<6}), and its norm on L²(X_{<6}) is O(h^∞). So for h <
h₀, with h₀ independent of the supports, I+𝒮 is invertible on L²_comp(X), with inverse w ↦ w−(I+𝒮|\_{L²(X_{<6})})^{−1}𝒮w, and the operator

R_W(z) := 𝓕_W𝒞(I+𝒮)^{−1}: L²_comp(X) → H²_loc(X)

is holomorphic in D_h and satisfies (P−iW−z)R_W(z) = I. On functions supported in a fixed compact
set it is bounded by a power of 1/h, in H²_h on compact sets. For Im z > 0 its values are in L²(X). If f_h is supported in X_{<1}, then 𝒜₀f_h = 0,
𝒮f_h ≡ 0 and χ₂𝒜₂ = 0, so R_W(z)f_h ≡ χ̃₂R_{W,2}(z)f_h−χ̃₀R₀(z)𝒜₂f_h on compact sets. In particular

(D.10)  WR_W(z)f_h ≡ WR_{W,2}(z)f_h if f_h is supported in X_{<1}.

*The equation.* Define Y₀(z), L₀(z), Y₁(z) as in D.6, with this R_W(z). Then Lemma D.5 holds with P in place of P_ω, L²_comp(X) in place of L²(X) as
the domain of Y₀, L₀, E₁, and the norm of E₁(z) on L²(X_{<6}); the proof is the same, since (P−z)R_W(z)f = f+iWR_W(z)f, since P = P₂ on X_{<1}, and
since WR_W(z)f' = O(h^∞) by (D.10) and Lemma D.2 (ii) for P₂. The values of E₁(z) and E₂(z) are supported in X_{<1}. So for h < h₀, h₀ independent of
supports, I+E₁(z) is invertible on L²_comp(X), and D.8 gives

(D.11)  (P−z)Y₀' = I−𝖲'L₀',  (P−z)Y₁' = 𝖲'(I−𝐌)  on L²_comp(X) and on H₀,

with 𝐌(ζ) = 𝓜(hζ)−L₀'(hζ)E₂(hζ), where L₀' and E₂ now belong to P; (2) and (3) are proved as in D.8. Let Im z > 0, det(I−𝐌(ζ)) ≠ 0 and f ∈ L²_comp(X).
Then u = Y₀'f+Y₁'(I−𝐌)^{−1}L₀'f is in L²(X) and (P−z)u = f, so u = R(z)f. Since det(I−𝐌(ζ)) does not vanish identically (as in D.8 it is ≠ 0 at ζ =
iY, 0 < Y < C_D, for small h), analytic continuation gives

R(z)f = Y₀'(z)f+Y₁'(z)(I−𝐌(ζ))^{−1}L₀'(z)f,  f ∈ L²_comp(X), z ∈ D_h,

and (1) follows from this formula as in D.8, for operators from L²_comp(X) to L²_loc(X): the rank of ∮R(z)dz is at most the order of the zero. ∎

(Under the condition (A2') of §8.9 one takes (P−iW'−z)^{−1}, W' the potential in (A2'), in place of R₀(z). As W' = 0 on supp χ̃₀ and (8.3)(a) holds
for g, nothing else changes.)

## References

The papers were opened in their arXiv versions; all numbers of theorems, formulas and pages refer to these versions.

* [NSZ11] S. Nonnenmacher, J. Sjöstrand, M. Zworski, *From open quantum systems to open quantum maps*, Comm. Math. Phys. 304 (2011) 1–48,
  doi:10.1007/s00220-011-1214-0, arXiv:1004.3361 (numbering of the arXiv version).
* [Vac23] L. Vacossin, *Improved fractal Weyl upper bound in obstacle scattering*, arXiv:2301.11077 (version 1 of 26 January 2023, the only
  one that arXiv listed on 1 January 2027; all page and formula numbers refer to it; the author's PDF, which the problem statement names, could not be
  reached).
* [NSZ14] S. Nonnenmacher, J. Sjöstrand, M. Zworski, *Fractal Weyl law for open quantum chaotic maps*, Ann. of Math. 179 (2014) 179–251,
  arXiv:1105.3128.
* M. Zworski, *Mathematical study of scattering resonances*, Bull. Math. Sci. 7 (2017) 1–85, doi:10.1007/s13373-017-0099-4, arXiv:1609.03550.
* S. Nonnenmacher, *Spectral problems in open quantum chaos*, Nonlinearity 24 (2011) R123–R167, arXiv:1105.2457 (cited in the remark of §2).
* S. Nonnenmacher, M. Zworski, *Quantum decay rates in chaotic scattering*, Acta Math. 203 (2009) 149–233, doi:10.1007/s11511-009-0041-z,
  arXiv:0706.3242.
* [Vas13] A. Vasy, *Microlocal analysis of asymptotically hyperbolic and Kerr–de Sitter spaces* (with an appendix by S. Dyatlov), Invent. Math. 194
  (2013) 381–513, doi:10.1007/s00222-012-0446-8, arXiv:1012.4391.
* [DV12] K. Datchev, A. Vasy, *Gluing semiclassical resolvent estimates via propagation of singularities*, Int. Math. Res. Not. 2012, 5409–5443,
  doi:10.1093/imrn/rnr255, arXiv:1008.3964.
* F. Naud, *Density and localization of resonances for convex co-compact hyperbolic surfaces* (title of the arXiv version; *Density and location of
  resonances …* in the bibliography of arXiv:1609.03550), Invent. Math. 195 (2014) 723–750, arXiv:1203.4378.
* [Tao24] Z. Tao, *Spectral gap for surfaces of infinite volume with negative curvature*, arXiv:2403.19550.
* S. Dyatlov, J. Galkowski, *Fractal Weyl laws and wave decay for general trapping*, Nonlinearity 30 (2017) 4301–4343, doi:10.1088/1361-6544/aa8712,
  arXiv:1703.06515.
* J. Sjöstrand, M. Zworski, *Fractal upper bounds on the density of semiclassical resonances*, arXiv:math/0506307 (class of operators on
  manifolds with Euclidean ends; escape function, Appendix B).
* L. Vacossin, *Spectral gap for obstacle scattering in dimension 2*, Anal. PDE 17 (2024), doi:10.2140/apde.2024.17.1019, arXiv:2201.08259
  (cited in §1.3, [Q1] and [Q4], in the remark of §2 and in §7).
* K. Datchev, S. Dyatlov, *Fractal Weyl laws for asymptotically hyperbolic manifolds*, Geom. Funct. Anal. 23 (2013) 1145–1206,
  doi:10.1007/s00039-013-0225-8, arXiv:1206.2255.
* W. Wang, *Resolvent estimate for asymptotically hyperbolic surfaces without evenness assumption*, arXiv:2609.14914 (cited in §8.9).
* T. Cunningham, *Improved fractal Weyl bounds matching improved spectral gaps for hyperbolic surfaces and open quantum maps*, arXiv:2602.20392.
* L. Soares, *Improved fractal Weyl bounds for convex cocompact hyperbolic surfaces and large resonance-free regions*, arXiv:2301.03023; L. Soares,
  *Resonance counting and spectral gaps for hyperbolic surfaces via Fourier decay*, arXiv:2610.17276 (constant curvature).
* G. P. Bessa, J. F. Montenegro, P. Piccione, *Riemannian submersions with discrete spectrum*, arXiv:1001.0853 (cited only for the theorem of
  Donnelly and Li in §8.10).
* V. Grines, D. Mints, *On decomposition of ambient surfaces admitting A-diffeomorphisms with nontrivial attractors and repellers*, arXiv:2111.11895
  (cited only for the fact quoted from Plykin in §2).
* J.-F. Bony, S. Fujiié, T. Ramond, M. Zerzeri, *Counter-examples to the fractal Weyl law for semiclassical resonances*, arXiv:2512.03773
  (cited in §7).
* K. Kameoka, S. Nakamura, *Resonances and viscosity limit for the Wigner–von Neumann type Hamiltonian*, arXiv:2003.07001 (cited in §8.11).
* A. Martinez, T. Ramond, J. Sjöstrand, *Resonances for non-analytic potentials*, arXiv:0805.1596; J.-F. Bony, L. Michel, T. Ramond, *Applications of
  resonance theory without analyticity assumption*, arXiv:1912.02091 (both cited in §8.11).
* B. Osting, M. I. Weinstein, *Long-lived scattering resonances and Bragg structures*, arXiv:1301.3600 (cited in §8.11 for the mechanism).
* S. Dyatlov, *Improved fractal Weyl bounds for hyperbolic manifolds* (with an appendix by D. Borthwick, S. Dyatlov, T. Weich), J. Eur. Math. Soc.,
  doi:10.4171/JEMS/867, arXiv:1512.00836.

Sources for the facts of §1.3 (all opened):
* [Dya18] S. Dyatlov, *Notes on hyperbolic dynamics*, arXiv:1805.11660 (hyperbolic sets, [Q1]).
* W.-C. Cheng, Y. Zhao, Y. Cao, *Pressures for asymptotically sub-additive potentials under a mistake function*, arXiv:1008.4465 (only for the
  variational principle, [Q5]); M. Hoyrup, *The dimension of ergodic random sequences*, arXiv:1107.1149 (named in §3.7).
* M. Shubin, *Essential self-adjointness for semi-bounded magnetic Schrödinger operators on non-compact manifolds*, arXiv:math/0007019 ([Q6]).
* [Dav25] B. Davey, *A frequency function approach to quantitative unique continuation for elliptic equations*, arXiv:2506.19130 ([Q6]).
* [Wik] English Wikipedia, the articles Ergodic theory (revision 1394184525), Doob's martingale convergence theorems (1367332852), Measure-preserving
  dynamical system (1377472682), Zero-dimensional space (1385519607), Inductive dimension (1387721334), Sard's theorem (1343509959) and Schoenflies
    problem (1378642489), at https://en.wikipedia.org/w/index.php?oldid=NUMBER with the number of the revision (only to check the statements [Q5]).
