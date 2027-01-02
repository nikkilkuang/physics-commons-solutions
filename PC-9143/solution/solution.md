# Resonances of two-dimensional hyperbolic scattering at widths below half the classical escape rate

Physics Commons problem PC-9143. The question goes back to Conjecture 6 of M. Zworski, *Mathematical study of scattering resonances*
(arXiv:1609.03550, p. 64).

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

**Answer to the question of PC-9143.** The question is whether h^dN_h(γ) → 0 for every operator −h²Δ_g+V "on a two-dimensional scattering manifold at
a regular energy E with an effectively continued outgoing resolvent". The answer depends on the ends which are admitted:

| ends of X, or class of operators | answer | proved in |
|---|---|---|
| Euclidean; more generally, all operators of the class of [NSZ11, §2.1] with n = 2, at the energy 0 in the normalization used there | yes, with a gain h^{ε₀} | Theorem 1 |
| each end is Euclidean, or asymptotically conic and holomorphic in the radial variable in a sector, or asymptotically hyperbolic with an even metric (types (E), (C), (H) as defined in §8.1) | yes, with a gain h^{ε₀} | Theorem 6 |
| each end satisfies the conditions (A1), (A2) of §8.9: it has the form (8.1), as all asymptotically conic ends do (Lemma 8.4), and there is a model operator with the same end (in practice one without trapping) such that for every C and h < h₀(C) its resolvent continues without poles to the disc of radius Ch about the energy, is bounded there between compact sets by a power of 1/h, and is semiclassically outgoing ((A2) can be replaced by a condition (A2') on P with an absorbing potential added in the compact part) | yes, with a gain h^{ε₀} | §8.9 |
| no condition, except that the resonances in a neighbourhood of the counting box are the eigenvalues of Fredholm operators of index 0 | no: for some metrics on ℝ×S¹ whose ends are exponentially close to Euclidean with all derivatives but not analytic at infinity (and not Euclidean outside any compact set), h^dN_h(γ) → ∞ along a sequence h → 0 | Propositions 7 and 8 in §§8.10, 8.11 (for general ends see also Physics Commons issue #2525, §8.10) |
| all other cases, for instance cusps; boundaries; asymptotically hyperbolic ends that are not even and asymptotically conic ends that are not of type (C) (both satisfy (A1)), unless (A2) or (A2') is verified or the operator belongs to the class in the first line; surfaces that combine an end of the general kind of the first line with an end of another kind, unless the third line applies | not treated here, apart from the examples of Propositions 7 and 8 | |

In the technical sense of the word a scattering manifold is a manifold with asymptotically conic ends (§8.1). For these the table says:

* (A2) is our reading of "effectively continued outgoing resolvent". Under (A2), or under its variant (A2'), a condition on P with an absorbing
  potential added in the compact part (§8.9), the answer is yes (third line).
* (A2) is proved here for ends of type (C), that is, for ends which are given in the form (8.1) with f holomorphic in r in a sector around the real
  axis and f/r → 𝖺(θ) there (second line). Analyticity for real r alone is not sufficient for our proof, and a metric which is analytic at infinity
  but not given in the form (8.1) would need an additional argument, which is not carried out here. For all other asymptotically conic ends (A2) is an
  assumption, which is not verified here in any example. (If all ends are asymptotically Euclidean in the analytic sense of [NSZ11, §2.1], neither
  (A2) nor the form (8.1) is needed: this case is contained in the second part of Theorem 1.)
* (A2) cannot simply be dropped: (A1) together with an identification of the resonances with eigenvalues of Fredholm operators for each fixed h does
  not suffice (Proposition 8). If "effectively continued" only means that the resonances in a neighbourhood of the counting box are the eigenvalues of
  Fredholm operators of index 0, the answer is no: in Proposition 8 the surface is ℝ×S¹ with two asymptotically Euclidean ends, V = 0, and near
  infinity the metric is the Euclidean one times a factor 1+b, where b decreases exponentially, at a rate smaller than γ, together with all its
  derivatives. (This metric is not analytic at infinity, so it does not belong to the class in the first line of the table, and its ends are not of
  type (C). In this example the Fredholm property is not uniform in h, and the additional resonances come from parts of the metric which are O(h^∞)
  for the values of h concerned; see the end of §8.11.)

**Structure of the proof.** §2: negative pressure forces K_E to be topologically one-dimensional (Proposition 2), so a Poincaré section exists (Lemma
2.2). §3: dynamics of the return map F (pressure, comparison of orbits, coverings) without transitivity. §4: the effective Hamiltonian of [NSZ11] is,
up to O(h^L) with L arbitrary, (unitary quantization of F)∘Op(b_ζ) with |b_ζ| ≤ exp(−Im ζ·t_ret)+o(1). §5: a counting theorem for such operators; this
part is self-contained and does not use [Vac23]. §6: conclusion. §7: relation to earlier results. §8: other ends, and two examples which show that
some condition on the ends is needed. Appendix A: the statements of the literature to which the problem refers. Appendix B: the construction of
[NSZ11] on manifolds with several ends. Appendix C: a remark on the exponent of [Vac23]. Appendix D: a second proof of the reduction to an open
quantum map, for Theorem 1 and for Theorem 6, in which the theorems of [NSZ11] are not used. What can be skipped: Theorem 1 is proved in §1.2, §§2–6
and Appendix B, and its extension to even asymptotically hyperbolic ends and to conic ends in §§8.1–8.8. (For X = ℝ² with a metric that is Euclidean
near infinity the theorems of [NSZ11] are quoted as they stand. Some remarks of Appendix B on details of their proofs concern this case, too: on
(5.37), under *Flow boxes* in (a); on (3.33), in (b); on the propagation time and the cutoff in (4.39), (4.40), under *Data near K̂_δ* in (c); and on
arguments which are not written out there in the generality needed here, in (d).) §§8.9–8.11 and Appendix C are not used for these theorems;
§§8.9–8.11 only serve to say for which ends the question of PC-9143 has a positive or a negative answer. Appendix D can be read in place of §4 and of
the parts (a), (c), (d) of Appendix B, and D.9 in place of §§8.5–8.8, except for the formulas and arguments there to which Appendix D refers; then the
theorems of [NSZ11] are not needed for Theorems 1 and 6, nor in §8.9.

**Where the hypotheses enter.**

| hypothesis | used in |
|---|---|
| K_E is the set of *all* bounded orbits of p^{−1}(E) | product structure: Proposition 2 (Step 3), (3.1), Lemma 3.3(i); escape function: Lemma 4.1, Appendix B, (a) (in Appendix D instead: Lemmas D.2, D.3) |
| uniform hyperbolicity, dim X = 2 (E^u, E^s are lines; F preserves area) | §§2, 3 |
| 𝒫_E(1) < 0 | Proposition 2, hence the existence of the Poincaré section (Lemma 2.2); s₀ < 1 |
| γ < \|𝒫_E(1)\|/2 | only through Pr_β < 0 for some β > γ, (3.3); this gives the gain e^{nPr_β} in §5.4 |
| the ends | [NSZ11, Theorems 1 and 2] and Appendix B, or D.2 with Appendix B, (b) (Euclidean ends and the class of [NSZ11, §2.1]); Lemma 8.1 (other ends) |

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

## 4. Reduction to an open quantum map

**4.1 The construction of [NSZ11].** n = 2 in [NSZ11]; the flow coordinate there, x_n, is written x₂ here. We use the following objects and
statements; numbers refer to [NSZ11]. (They are written there for X = ℝⁿ, and in §§3.3 and 5.1 for symbols with an expansion in powers of h; for the
general case see Appendix B. A second proof of the result of this section, without the theorems of [NSZ11], is given in Appendix D.)

* (4.1)–(4.5), §4.2.2: microlocally unitary Fourier integral operators (FIOs) U_k with U_k^∗PU_k ≡ hD_{x₂} near Σ_k, quantizing symplectic maps κ̃_k
  with κ̃_k(·,0;·,0) = κ_k, p∘κ̃_k = ξ₂ (on the whole of Σ_k, see *Normal form* in D.5); the microlocal Poisson operators K_k(z)v =
  U_k(e^{ix₂z/h}v(x₁)) (up to a microlocal cutoff), and their extensions K_k^+(z) along the flow up to the next sections, obtained by extending U_k
  along the flow.
* (4.33) and (4.32): the monodromy operators 𝓜_jk(z) = K_j(z̄)^∗[(i/h)P,χ_f^j]K_k^+(z), where χ_f^j passes from 0 to 1 along the flow near Σ_j, over a
  neighbourhood of the part of 𝒱̄∪F(𝒱̄) in Σ_j (𝒱 is defined below), and K_k^+(z)v ≡ K_j(z)𝓜_jk(z)v microlocally near the arrival set A_jk. For real
  z, 𝓜_jk(z) is microlocally unitary (p. 36, consequence of (4.8)). 𝓜(z) = (𝓜_jk(z)).
* Lemma 5.3, (5.10): an escape function G₀ ∈ C_c^∞(T^∗X) with H_pG₀ ≥ 0 on T^∗\_{B(0,3R)}X and H_pG₀ ≥ 1 on T^∗\_{B(0,3R)}X∩p^{−1}([−δ,δ])∖𝒲, 𝒲 =
  V₀∪∪\_jΩ_j'', where V₀ is a neighbourhood of K̂_δ = ∪\_{|z|≤δ}K_z that may be taken as thin as we like (it is called V in [NSZ11], where V₀ has a
  different meaning), and Ω_j'' is a small flow-box neighbourhood of Σ_j.
* (5.12): weights g_j = Mh log(1/h)g_j⁰, where g_j⁰ = G₀∘κ̃_j(·,0;·,0) on Σ̃_j and on the slightly larger projection of κ̃_j^{−1}(Ω_j') to the
  variables (x₁,ξ₁), extended to an element of C_c^∞(T^∗ℝ) which does not depend on M; M > 0 is a free large parameter; H_g = e^{g/h}L² with norm
  ‖e^{−g/h}u‖ (g = (g_j), acting componentwise by Weyl quantization).
* (5.14)–(5.17): open sets S_j' ⋐ S_j containing the reduced trapped set, and Π_h = diag(1_{ℝ_−}(Q_j)), Q_j self-adjoint on H_{g_j} with h-independent
  real leading symbol q_j, q_j < 0 on S_j, q_j > 0 outside S̄_j, liminf_{|ρ|→∞}q_j > 0; Π_h is an orthogonal projector of H_g of rank ≤ Ch^{−1}. By
  Lemma 3.1 there e^{−g/h}Q_je^{g/h} is self-adjoint on L² with the same leading symbol.
* (5.28): ‖(1−Π_h)𝓜(z)Π_h‖\_{H_g→H_g} = O(h^{Mt₀/2}), t₀ > 0 independent of M.
* Theorem 2, (5.29), (5.43), Theorem 1 and (1.8): there is a matrix M_NSZ(z,h) = Π_h𝓜(z)Π_h+O_{𝓗→𝓗}(h^{c'M}) on 𝓗 = Π_hH_g, holomorphic in z, c' > 0
  independent of M, such that the zeros of det(I−M_NSZ(z,h)) are the resonances of P(h) near 0, with multiplicity. (Of the multiplicities we use only
  that the one of a resonance is at most the order of the zero.) The domain of z contains {|z| ≤ Ch} for every C when h is small. There the inverse of
  the Grushin operator is bounded by a power of 1/h, (5.42).

(Two misprints in the arXiv version of [NSZ11] concern signs that matter here. On p. 42 the weight of H_G is printed as Mh log h G₀; it is Mh
log(1/h)G₀, as in (3.17) and (5.12). On p. 47 the symbol of 𝓜_jk(z) is said to contain the factor exp(−izt₊/h); the sign on p. 36, before (4.36), is
the correct one, see Lemma 4.2. The following remarks of Appendix B on details of the proofs in [NSZ11] concern X = ℝ², too: (3.33) is stated there
for operators R_± which do not depend on z; it is extended to R_±(z) in (b). (5.37) needs, besides (5.10), that the neighbourhoods of K̂_δ there be
thin and the flow boxes narrower than the parts of length 2ε cut off from the tubes; with our flow boxes it is proved directly under *Flow boxes* in
(a). The propagation time and the cutoff in (4.39) and (4.40) are corrected under *Data near K̂_δ* in (c). Some arguments near K̂_δ that are not
written out there in the generality needed here, among them the existence of the cutoffs χ_b^j and the bounds (5.7), (5.8) for our function G₀, are
given in (d), and so is another argument for the last step in the proof of Lemma 3.2 there. For |z| ≤ C_Dh with a constant C_D > sup_{ζ∈Ω}|ζ|, the
range used here, the theorems of [NSZ11] are not affected; larger |z| were not examined.)

*Order of the choices.* The sets S_j', S_j can be chosen in any given neighbourhood of 𝒯 (δ is then taken small). Let η₂ be as in Lemma 3.4 and fix
the neighbourhood **𝒱 = B(𝒯,η₂/(4Λ))** of 𝒯, decreasing η₂ so that 𝒱̄ ⊂ D and 𝒱̄, F(𝒱̄) ⊂ ∪Σ̃_j; then 𝒱 and F(𝒱) lie in B(𝒯,η₂/2). Choose S' = ∪S_j' ⋐
S = ∪S_j ⋐ 𝒱. All objects are fixed in the following order, and none of them depends on M: the sections Σ_j; the flow boxes (up to a later decrease of
δ) Ω_j ⋐ Ω_j' ⋐ Ω_j'' ⊂ {|x₂| < 2ε_∗}, Ω_j' ⊂ {|x₂| ≤ 3ε_∗/2} (x₂ = flow time from Σ_j; in [NSZ11, §4.1.1] the return times are ≥ 20ε_∗), which
enlarge Σ_j so little in the transversal directions that every point of K∩Ω̄_j'' lies on an orbit segment {Φ^tρ : |t| ≤ 2ε_∗} with ρ ∈ 𝒯 (possible
since K∩∂Σ_j = ∅); η₂ and 𝒱; S' and S; δ; V₀; G₀. The cutoffs χ_f^j, χ_b^j of [NSZ11] and the neighbourhood V₁ of K̂_δ which is used there, with V₀ ⋐
V₁, are fixed with the flow boxes; V₀ is made thinner after S', S and δ have been chosen, as in [NSZ11] (text before Lemma 5.5). The radius R beyond
which P is scaled and the constant δ₀ in the lower bound H_pG₀ ≥ −δ₀ of [NSZ11, (5.10)] are fixed after V₁ and before G₀, and the scaling angle is θ =
M₁h log(1/h), where M₁/M is a fixed constant (details in Appendix B, (c)). After that M is chosen, and then h is taken small, depending on M.

> **Lemma 4.1.** If η₂ and V₀ are small enough there is t₁ > 0, independent of M, such that g⁰∘F ≥ g⁰ on 𝒱 and g⁰∘F−g⁰ ≥ t₁ on 𝒱∖S'.

*Proof.* g⁰(F(ρ))−g⁰(ρ) = ∫₀^{t_ret(ρ)}(H_pG₀)(Φ^tρ)dt is ≥ 0 and is at least the time which the segment {Φ^tρ}\_{0≤t≤t_ret(ρ)} spends outside 𝒲. For
ρ ∈ 𝒯 the segment {Φ^tρ : 3ε_∗ ≤ t ≤ t_ret(ρ)−3ε_∗} does not meet ∪Ω̄_j'': a point of it in Ω̄_j'' would be within flow time 2ε_∗ of a point of 𝒯,
whereas the orbit of ρ does not meet 𝒯 at times in (0,t_ret(ρ)). By compactness the same holds for ρ ∈ 𝒱̄ if η₂ is small. The set 𝒵 = {Φ^tρ : ρ ∈
𝒱̄∖S', 3ε_∗ ≤ t ≤ t_ret(ρ)−3ε_∗} is compact, lies in p^{−1}(0), and does not meet K, because K is invariant and (𝒱̄∖S')∩K = ∅. Since K̂_δ∩p^{−1}(0) =
K, V₀ can be chosen with V₀∩𝒵 = ∅ (this is compatible with the requirements of [NSZ11], where V₀ may be made thinner after S' and S are chosen). Then
𝒵∩𝒲 = ∅ and t₁ = 14ε_∗ will do. ∎

(The constant t₀ in (5.28) comes from a similar statement, Lemma 5.5 of [NSZ11], in which the condition is imposed on F(ρ) instead of ρ.)

**4.2 The amplitude.** Let H = L²(ℝ)^J and let V_h: H → H be a global realization of 𝓜(0), cut off near 𝒱̄: an h-FIO quantizing F, with V_h^∗V_h ≡ I
microlocally near 𝒱̄, V_hV_h^∗ ≡ I microlocally near F(𝒱̄), ‖V_h‖ ≤ 1+Ch, and compactly microlocalized: V_h = Op(χ₁)V_hOp(χ₂)+O_{𝒮'→𝒮}(h^∞) with χ₁,χ₂
∈ C_c^∞(U). V_h does not depend on M or ζ.

> **Lemma 4.2.** For ζ in a bounded subset of ℂ, 𝓜(hζ) ≡ V_hOp(β_ζ) microlocally near 𝒱̄, where β_ζ ∈ S(1) depends holomorphically on ζ and β_ζ =
> e^{iζt_ret}+O_S(h) near 𝒱̄.

*Proof.* Work near a point of A_jk. Let X_j = U_jx₂U_j^∗ and X_k^+ = U_kx₂U_k^∗, the latter with the extended U_k. Near A_jk these are
pseudodifferential operators, self-adjoint up to O(h^∞), with principal symbols x₂∘κ̃_j^{−1} =: 𝗍_j and x₂∘κ̃_k^{−1} =: 𝗍_k, the flow times counted
from Σ_j and from Σ_k. Since e^{ix₂(hζ)/h} = e^{iζx₂}, we have K_j(hζ) ≡ e^{iζX_j}K_j(0), K_k^+(hζ) ≡ e^{iζX_k^+}K_k^+(0), and K_j(hζ̄)^∗ ≡
K_j(0)^∗e^{−iζX_j}. Hence, using (4.33) and then (4.32) of [NSZ11] at z = 0,

𝓜_jk(hζ) ≡ K_j(0)^∗C_ζK_k^+(0) ≡ [K_j(0)^∗C_ζK_j(0)]𝓜_jk(0),  C_ζ = e^{−iζX_j}[(i/h)P,χ_f^j]e^{iζX_k^+}.

C_ζ is a pseudodifferential operator near A_jk with principal symbol (H_pχ_f^j)e^{iζ(𝗍_k−𝗍_j)}. Let ĉ_ζ(x₁,x₂,ξ₁,ξ₂) be the Weyl symbol of
U_j^∗C_ζU_j near the step of χ_f^j, continued by 0. (Near the step the cutoff in K_j(0) is 1. Where χ_f^j returns to 0 this cutoff vanishes, see the
text after (B.7), so that part of C_ζ does not contribute.) With K_j(0)v = U_j(v⊗1) near the step,

(4.1)  K_j(0)^∗C_ζK_j(0)v = ∫[ĉ_ζ^w(v⊗1)] (·,x₂)dx₂ = Op(∫ĉ_ζ(x₁,x₂,ξ₁,0)dx₂)v,

since for the Weyl quantization in one variable ∫(c^w1)(x₂)dx₂ = (2πh)^{−1}∭e^{irξ/h}c(m,ξ)dr dm dξ = ∫c(m,0)dm. On ξ₂ = 0, the point κ̃_j(x₁,x₂;ξ₁,0)
is Φ^{x₂}(ρ') with ρ' = (x₁,ξ₁) ∈ Σ_j; there 𝗍_j = x₂ and, for ρ' ∈ F(𝒱), 𝗍_k = t_ret(F^{−1}ρ')+x₂. So 𝗍_k−𝗍_j = t_ret(F^{−1}ρ') does not depend on
x₂, and ∫(H_pχ_f^j)(Φ^{x₂}ρ')dx₂ = 1, the integral being taken over the step. Thus K_j(0)^∗C_ζK_j(0) = Op(e^{iζt_ret∘F^{−1}}+O_S(h)) microlocally near
F(𝒱̄), and the lemma follows from Egorov's theorem for 𝓜(0). ∎

(For ζ real this is consistent with unitarity: |β_ζ| = 1+O(h). For Im ζ < 0 the amplitude grows: |β_ζ| = e^{−Im ζ t_ret}+O(h) = e^{|Im ζ|t_ret}+O(h).
This is the amplitude hypothesis of Theorem 3 of [Vac23] (up to a misprint there, see Appendix A), here derived from the construction. The lemma
agrees with the formula 𝓜_jk(z) = 𝓜_jk(0)Op(exp(izt̃_+/h))(1+O(h log(1/h))), t̃_+ an extension of the return time, which [NSZ11] states without proof
on p. 36 before (4.36). We need it for |z| = O(h) only; for larger |z|, as long as |z|² ≤ h, one has to expect a relative error of the order |z|²/h,
because the return time depends on the energy (for still larger |z| the formula fails). [Vac23, §6.2] uses the amplitude in the same form.)

*Global realization.* We multiply β_ζ by a cutoff, so that β_ζ ∈ C_c^∞ is supported in the region where V_h is microlocally unitary and Lemma 4.2
holds near 𝒱̄, and **from now on 𝓜(hζ) denotes the operator V_hOp(β_ζ) on H**. In [NSZ11] the operators 𝓜_jk(z) are defined microlocally and they
enter M_NSZ only through Π_h𝓜(z)Π_h. Two realizations which agree microlocally near 𝒱̄ give the same operators Π_h𝓜(z)Π_h and (1−Π_h)𝓜(z)Π_h up to
O(h^∞) in the norm of H_g; this is proved in §4.3 after (4.3). So (5.28) holds for every realization, and the error in Π_h𝓜(z)Π_h belongs to the
remainder O(h^{c'M}) of M_NSZ.

**4.3 The form of the effective Hamiltonian.** Let Ω ⊂ ℂ be a bounded open set, fixed before M.

> **Proposition 4.3.** There is c_∗ > 0 such that for every sufficiently large M there are C_M and h₀ > 0, depending on M and Ω, with the following
> property. For 0 < h < h₀ there are operators 𝐌(ζ) on H, ζ ∈ Ω, of finite rank ≤ Ch^{−1} with range and corange in a fixed finite-dimensional space,
> holomorphic in ζ, such that  
> (R0) 𝐌(ζ) = e^{−g/h}(I+E_{−+}(hζ))Π_he^{g/h}, where E_{−+}(z) = −I+M_NSZ(z,h) is the effective Hamiltonian of [NSZ11] on 𝓗 = Π_hH_g;  
> (R1) if hζ, ζ ∈ Ω, is a resonance of P(h) of multiplicity m, then ζ is a zero of det(I−𝐌(ζ)) of multiplicity at least m;  
> (R2) 𝐌(ζ) = 𝐀(ζ)+𝐑(ζ), 𝐀(ζ) = V_hOp(b_ζ), and the Hilbert–Schmidt norm of 𝐑(ζ) is ≤ C_Mh^{c_∗M−1};  
> (R3) supp b_ζ is contained in a compact subset of 𝒱 independent of h, ζ, M; b_ζ ∈ S_{0+} with seminorms uniform in ζ (depending on M), and |b_ζ(ρ)|
> ≤ e^{−Im ζ t_ret(ρ)}+C_Mh^{1/2}.

The proof uses the following lemma on the conjugation by the weights. Let g⁰ = (g_j⁰), 𝗀 = Op(g⁰), a bounded self-adjoint operator on H, and **Λ_h = M
log(1/h)**, so that e^{±g/h} = exp(±Λ_h𝗀) and ‖exp(tΛ_h𝗀)‖ ≤ h^{−C_M} for |t| ≤ 1.

> **Lemma 4.4.** Let Z ⊂ T^∗ℝ⊔…⊔T^∗ℝ be a compact subset of the region where V_h is microlocally unitary, and let Γ = g⁰∘F−g⁰ there. Let y ∈ S_{0+}
> with supp y ⊂ Z. For every N there is a symbol y¹ with supp y¹ ⊂ supp y and
> e^{−g/h}V_hOp(y)e^{g/h} = V_hOp(y¹)+O_{H→H}(h^N),  y¹ = h^{MΓ}(y+O_{S_{0+}}(h^{1−})).
> If V_h is replaced by I and Γ by 0, the same holds for every y ∈ S_{0+}, without a condition on supp y. The bounds are uniform for y in bounded
> subsets of S_{0+}; they depend on M and N.

*Proof.* By Egorov's theorem there is g̃ ∈ S(1), g̃ = g⁰∘F+hr near Z with r ∈ S(1), such that 𝗀V_hOp(y') = V_hOp(g̃)Op(y')+O(h^∞) for y' ∈ S_{0+}
supported in Z. For 0 ≤ t ≤ 1 and c ∈ S_{0+}, supp c ⊂ supp y, the composition formula gives, up to O(h^{N'}) for any given N',

(4.2)  g̃#(e^{−tΛ_hΓ}c)−(e^{−tΛ_hΓ}c)#g⁰ = e^{−tΛ_hΓ}(Γc+𝒩_tc),

where 𝒩_t is a differential operator with coefficients of size O(h^{1−}) in S_{0+}, uniformly in t: it contains hr and the terms with h^k, k ≥ 1, of
the expansions; in such a term at most k derivatives fall on e^{−tΛ_hΓ}c, and each derivative of the exponential gives at most a factor Λ_h. (The
remainders of the expansions are O(h^{N''−C_M}) for every N'', since e^{−tΛ_hΓ} and its derivatives are O(h^{−C_M}).) Put c_t^{(0)} = y and
c_t^{(m+1)} = y−Λ_h∫₀^t𝒩_sc_s^{(m)}ds. Then c_t^{(m+1)}−c_t^{(m)} = O_{S_{0+}}(h^{(m+1)−}) and supp c_t^{(m)} ⊂ supp y. So for c_t = c_t^{(m)}, m
large, y_t = e^{−tΛ_hΓ}c_t satisfies

∂\_ty_t = −Λ_h(g̃#y_t−y_t#g⁰)+O(h^{N'}),  y₀ = y,  y₁ = h^{MΓ}(y+O_{S_{0+}}(h^{1−})).

Hence W_t = V_hOp(y_t) satisfies ∂\_tW_t = −Λ_h(𝗀W_t−W_t𝗀)+O_{H→H}(h^{N'−C_M}), that is (d/dt)(e^{tΛ_h𝗀}W_te^{−tΛ_h𝗀}) = O(h^{N'−3C_M}). Integration
over [0,1] gives W₁ = e^{−Λ_h𝗀}W₀e^{Λ_h𝗀}+O(h^{N'−5C_M}); take N' = N+5C_M and y¹ = y₁. The case V_h = I, F = id, g̃ = g⁰ is the same. ∎

*Proof of Proposition 4.3.* The map e^{−g/h}: H_g → H is unitary. Put Π' = e^{−g/h}Π_he^{g/h} = 1_{ℝ_−}(Q'), Q' = e^{−g/h}Qe^{g/h}, and define 𝐌(ζ) =
e^{−g/h}M_NSZ(hζ,h)Π_he^{g/h}, which is (R0). Π' is an orthogonal projector of H of rank ≤ Ch^{−1}, e^{−g/h} maps 𝓗 unitarily onto Π'H, and 𝐌(ζ) =
Π'𝐌(ζ)Π'. So det_H(I−𝐌(ζ)) = det_𝓗(I−M_NSZ(hζ,h)), and (R1) follows from Theorem 1 of [NSZ11]. (For X = ℝⁿ it is stated there with equality; for
several ends the inequality is proved in Appendix B, (b).) No zero is moved by the approximations below, since 𝐑(ζ) is *defined* as 𝐌(ζ)−V_hOp(b_ζ).

*Localization of Π'.* Q' is self-adjoint on H, Q' = Op(q') with q' ∈ S(1) and q' = q+O(h^{1−}), where q = (q_j) is the leading symbol of Q (Lemma 3.1
of [NSZ11] and its proof). For a₁ ∈ C_c^∞(S) and a₂ ∈ C_c^∞(U) with a₂ = 1 near S̄,

(4.3)  Op(a₁)(1−Π') = O(h^∞),  (1−Op(a₂))Π' = O(h^∞),

the second also in Hilbert–Schmidt norm, since Π' has rank ≤ Ch^{−1}. (The first relation is Lemma 5.6 of [NSZ11]. It holds also with Op(b) in place
of Op(a₁) if b ∈ S_{0+} has its support in a fixed compact subset of S: take a₁ = 1 near this set; then Op(b) = Op(b)Op(a₁)+O(h^∞).) To prove (4.3),
let a ∈ S(1), f ∈ C_c^∞(ℝ) and η > 0 be such that |q−t| ≥ 2η on supp a for all t ∈ supp f. Then Op(a)f(Q') = O(h^∞). Indeed, let f̃ ∈ C_c^∞(ℂ) be an
almost analytic extension of f, that is f̃ = f on ℝ and ∂̄f̃ = O(|Im z|^∞), with |q−z| ≥ η on supp a for z ∈ supp f̃. For these z the operator Q'−z is
elliptic on supp a; so, by the composition formula, for every N and small h there are symbols e_z ∈ S(1), holomorphic in z near supp f̃ and bounded
uniformly in z, with Op(e_z)(Q'−z) = Op(a)+O(h^N), and for z ∉ ℝ we get Op(a)(Q'−z)^{−1} = Op(e_z)+O(h^N|Im z|^{−1}). We insert this into the formula
f(Q') = π^{−1}∫∂̄f̃(z)(Q'−z)^{−1}L(dz), L(dz) = Lebesgue measure on ℂ, which holds for bounded self-adjoint operators by the spectral theorem and
Cauchy's formula; the integral of ∂̄f̃(z)e_z vanishes by Stokes' theorem. Now there is c > 0 with q ≤ −4c on supp a₁ and q ≥ 4c on supp(1−a₂). Let C_Q
≥ ‖Q'‖ be independent of h and let f₁,f₂ ∈ C_c^∞(ℝ;[0,1]) satisfy f₁ = 1 on [0,C_Q], supp f₁ ⊂ [−2c,∞), f₂ = 1 on [−C_Q,0], supp f₂ ⊂ (−∞,2c]. Then
1−Π' = f₁(Q')(1−Π') and Π' = f₂(Q')Π', and the relation just proved, with a = a₁, f = f₁ and with a = 1−a₂, f = f₂, gives (4.3).

*Insertion of a cutoff.* Fix a ∈ C_c^∞(S;[0,1]), a = 1 near S̄', and ã ∈ C_c^∞(𝒱;[0,1]), ã = 1 near S̄. By Lemma 4.4 with V_h replaced by I,
e^{−g/h}(1−Op(ã))e^{g/h} = Op(y¹)+O(h^N) with supp y¹ ⊂ supp(1−ã), and this set has positive distance from S̄; so by (4.3), with a₂ supported in the
interior of {ã = 1},

e^{−g/h}(1−Op(ã))e^{g/h}Π' = O(h^∞).

If 𝓜₁, 𝓜₂ are two realizations of 𝓜(z) which agree microlocally near 𝒱̄, then (𝓜₁−𝓜₂)Op(ã) = O(h^∞), and since ‖e^{±g/h}‖ ≤ h^{−C_M},

e^{−g/h}(𝓜₁−𝓜₂)e^{g/h}Π' = e^{−g/h}(𝓜₁−𝓜₂)Op(ã)e^{g/h}Π'+[e^{−g/h}(𝓜₁−𝓜₂)e^{g/h}][e^{−g/h}(1−Op(ã))e^{g/h}Π'] = O(h^∞).

That is, (𝓜₁−𝓜₂)Π_h = O(h^∞) in the norm of H_g, as asserted in §4.2.

Let y_ζ be the symbol of Op(β_ζ)Op(ã) up to O(h^∞): y_ζ = e^{iζt_ret}ã+O_S(h), supp y_ζ ⊂ supp ã. By (5.43), (5.29) and (5.28) of [NSZ11], in operator
norm and with c'' = min(c',t₀/2),

(4.4)  𝐌(ζ) = Π'e^{−g/h}𝓜(hζ)e^{g/h}Π'+O(h^{c'M}) = e^{−g/h}𝓜(hζ)e^{g/h}Π'+O(h^{c''M}) = e^{−g/h}V_hOp(y_ζ)e^{g/h}Π'+O(h^{c''M}).

*The symbol.* Fix N = ⌈c''M⌉. By Lemma 4.4,

(4.5)  e^{−g/h}V_hOp(y_ζ)e^{g/h} = V_hOp(b̃_ζ)+O(h^N),  b̃_ζ = h^{M(g⁰∘F−g⁰)}(e^{iζt_ret}ã+O_{S_{0+}}(h^{1−})),  supp b̃_ζ ⊂ supp ã.

Put b_ζ = ab̃_ζ. By Lemma 4.1, g⁰∘F−g⁰ ≥ 0 on 𝒱 and g⁰∘F−g⁰ ≥ t₁ on supp(1−a)∩𝒱. The first inequality gives h^{M(g⁰∘F−g⁰)} ∈ S_{0+} on 𝒱, with values
in [0,1], hence b_ζ ∈ S_{0+} and (R3), with supp b_ζ ⊂ supp a; the second one gives ‖Op((1−a)b̃_ζ)‖ = O(h^{Mt₁/2}). Since Op(b_ζ)(1−Π') = O(h^∞) by
(4.3), (4.4) and (4.5) give 𝐌(ζ) = V_hOp(b_ζ)+𝐑(ζ) with operator norm ‖𝐑(ζ)‖ = O(h^{c_∗M}), c_∗ = min(c'',t₁/2). Finally 𝐑(ζ)(1−Op(a₂)) = O(h^∞) in
Hilbert–Schmidt norm, by (4.3), by 𝐌(ζ) = 𝐌(ζ)Π' and since supp b_ζ ⊂ S is compact, and ‖𝐑(ζ)Op(a₂)‖\_HS ≤ ‖𝐑(ζ)‖‖Op(a₂)‖\_HS = O(h^{c_∗M−1/2}). ∎

(The operators R_±(z) in the Grushin problem of [NSZ11] depend on the choice of realizations of microlocally defined operators. Another choice changes
R_± by O(h^∞), hence E_{−+} by O(h^∞), because the inverse of the Grushin operator is polynomially bounded in h^{−1}. This change is absorbed in 𝐑, so
(R0)–(R3) hold for every choice.)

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

## 7. Relation to earlier results

* arXiv:1609.03550, Theorem 13 gives N_h(γ) = O(h^{−d_E−ε}) for every γ and ε > 0 (and O(h^{−d}) if V = 0 and the dimension is two), where d_E =
  (dim_M^+K_E−1)/2 is defined with the upper Minkowski dimension. (For the effective Hamiltonians of [NSZ11], with K_E topologically one-dimensional,
  this is Theorem 4 of [NSZ14]; there the determinant is restricted to an h^{1/2}-neighbourhood of 𝒯 by an escape function in an exotic symbol class
  and then estimated with Jensen's inequality.) If 𝒫_E(1) < 0, then d_E = d: dim_M^+K_E ≤ 2s₀+1 by Lemma 3.5(i), and dim_H K_E ≥ 2s₀+1 by Lemma 3.7.
  Conjecture 6 there (p. 64) is, in dimension two, the statement proved here, for the manifolds of (3.20) and the even asymptotically hyperbolic
  manifolds of §3.1 there and, more generally, for the class of [NSZ11, §2.1] and for ends of the types (E), (C), (H) of §8 and their mixtures. It is
  stated there for manifolds "for which we have an effective meromorphic continuation"; by Propositions 7 and 8 below this condition alone would not
  be sufficient, not even for asymptotically Euclidean ends (with a metric that is smooth but not analytic at infinity).
* *Constant curvature.* In the special case of convex co-compact hyperbolic surfaces Conjecture 6 is known: below half the escape rate Naud
  (arXiv:1203.4378, Theorem 1.1) first proved the bound O(T^{1+τ}) with τ < δ for the number of resonances up to height T, and Dyatlov
  (arXiv:1512.00836) gave an explicit exponent for windows of fixed length; see Theorem 14 and pp. 63–64 of arXiv:1609.03550. Later improvements in
  this setting are in arXiv:2301.03023, arXiv:2602.20392 and arXiv:2610.17276.
* *Consistency check in constant curvature.* For a convex co-compact hyperbolic surface, V = 0 and E = 1, the flow of |ξ|²_g has speed 2, so 𝒫_1(s) =
  2(δ−s), δ = dimension of the limit set ((3.31) of arXiv:1609.03550 with E = 1; for general E the factor should be E^{1/2}, not E^{−1/2} as printed
  there), and d = δ. With z = h²(λ²+¼) and h Re λ ≈ 1, Im z ≈ 2h Im λ. So the condition Im z ≥ −γh, γ < |𝒫_1(1)|/2 = 1−δ, of Theorem 6 means Im λ >
  −(1−δ)/2. Theorem 1 of arXiv:1512.00836 (n = 2) bounds the number of resonances with Re λ ∈ [R,R+1], Im λ ≥ −β by CR^{m+ε}, m = min(2δ+2β−1,δ), and
  m < δ exactly when β < (1−δ)/2. The two ranges agree.
* *The threshold cannot be raised in general.* Let (X,g) be the hyperbolic cylinder g = dr²+cosh²r dθ², θ ∈ ℝ/ℓℤ, V = 0, E = 1. Its ends are of type
  (H) of §8; K_1 consists of the two orbits over the closed geodesic r = 0, d = 0 and 𝒫_1(s) = −2s. For m ∈ (2π/ℓ)ℤ, m > 0, and λ = m−i/2 the function
  cosh(r)^{−1/2+iλ}e^{imθ} solves (−Δ_g−¼−λ²)u = 0 and is outgoing at both ends (computer algebra: checks/check_cylinder.py), so λ is a resonance; for
  h = 1/m it gives the resonance z = h²(λ²+¼) = 1−ih of P(h). So h^dN_h(γ) ≥ 1 along a sequence h → 0 if γ ≥ 1 = |𝒫_1(1)|/2, whereas for γ < 1 Theorem
  6 gives N_h(γ) ≤ Ch^{ε₀} < 1, that is N_h(γ) = 0, for small h.
* [Vac23] = arXiv:2301.11077, Theorem 4, states N_h(γ) = O(h^{−d+σ(γ)−ε}) for X = ℝ², V ∈ C_c^∞(ℝ²), *under the assumption that K_E is topologically
  one-dimensional*, with σ(γ) > 0 for γ < |𝒫_E(1)|/2, explicit in (6.5) there; its Theorem 2 is the corresponding result for scattering by several
  strictly convex obstacles in the plane that satisfy Ikawa's no-eclipse condition, about which [Vac23] says (p. 4) that it "gives a positive answer
  to this conjecture in obstacle scattering in dimension 2". Proposition 2 shows that the topological assumption follows from 𝒫_E(1) < 0 (for return
  maps this is contained in arXiv:2201.08259, see the remark in §2), hence is automatic whenever the statement has content. Theorem 4 is deduced from
  the abstract Theorem 3 in Section 6.2 of [Vac23]. Here the amplitude of the operator of [NSZ11] is computed (Lemma 4.2) and the remainder is treated
  in detail (Proposition 4.3, Step 0 and the order of choices in §5.4; Theorem 5 needs a large L, depending on γ and β, which is available because L
  is arbitrary in [NSZ11]). A remark after Theorem 4 of [Vac23] says, without proof, that the theorem could be extended to manifolds with Euclidean
  ends as in Section 2.1 of [NSZ11]. So, if Theorem 4 of [Vac23] is granted, the statement for X = ℝ² with the Euclidean metric and V ∈ C_c^∞(ℝ²)
  follows from it and from Proposition 2, with a better exponent; our proof does not use that theorem. For Euclidean ends in general, and for the
  class of [NSZ11, §2.1] in dimension two, the new points are the removal of the topological assumption, covering estimates that do not use the
  dimension formula of [Vac23, Proposition 3.2] (see below), and a written-out proof for manifolds with Euclidean ends (§4 and Appendix B).
* [Tao24] = arXiv:2403.19550 treats −Δ_g (V = 0) on even asymptotically hyperbolic surfaces of negative curvature. It constructs there a monodromy
  reduction in the manner of [NSZ11], with Vasy's method in place of complex scaling and with an absorbing operator near K in place of weights (an
  idea which we use in Appendix D), for topologically one-dimensional trapped sets, derives the topological assumption from negative curvature, and
  proves a spectral gap. Resonances are not counted in that paper. So for these surfaces a reduction to open quantum maps was known (with a remainder
  that is nilpotent modulo O(h^∞) but not small, so that Theorem 5 does not apply to it as it stands); §8 uses a different argument (gluing), and
  covers potentials, arbitrary curvature in the compact part and mixtures of ends. For ends of type (H) the fractal bound O(h^{−d−ε}) is known for
  every strip width, also in variable curvature (Datchev and Dyatlov, arXiv:1206.2255, Theorem 2, for V = 0; see also Theorem 13 of arXiv:1609.03550).
  That the improved bound of [Vac23] extends to certain asymptotically hyperbolic surfaces is asserted, without details, by Cunningham
  (arXiv:2602.20392, §1.2): "His proof applies more generally to hyperbolic quantum monodromy operators, and the paper [Tao24] shows that this
  includes certain asymptotically hyperbolic surfaces." We have not found a proof of an improvement below half the escape rate for ends of type (H)
  outside constant curvature, nor a statement about potentials or mixed ends.
* Dyatlov and Galkowski (arXiv:1703.06515, Theorem 2) bound the number of resonances in strips on manifolds with Euclidean ends without assuming
  hyperbolicity, with an improvement for widths below half the escape rate. In the hyperbolic case the bound is weaker than the standard fractal one,
  as is explained there (§1.3): in dimension two the power of h^{−1} is at least min((d+1)/2, d+γ/Λ_max), Λ_max = maximal expansion rate of the flow.
  So it does not give h^dN_h(γ) → 0.
* Bony, Fujiié, Ramond and Zerzeri (arXiv:2512.03773) construct operators with far fewer resonances than the fractal upper bound allows: Schrödinger
  operators with an absorbing potential, differential operators of order 4 and matrix-valued Schrödinger operators. The energy is critical there,
  since the trapped set consists of two fixed points of the flow and of orbits which connect them. So that paper concerns the sharpness of the fractal
  bound in a different situation, not the widths below |𝒫_E(1)|/2 for hyperbolic trapped sets at a regular energy.
* The counting theorem of §5 is an independent proof. It uses the same mechanism as [Vac23], logarithmic times ϑ log(1/h) with small ϑ combined with
  localization to an h^{1/2−}-neighbourhood of 𝒯, but the localization is done by conjugation with T(w)^{1/2} for a non-smooth weight (Lemma 5.1)
  instead of an escape function in an exotic calculus. No transitivity is used. [Vac23] states no transitivity assumption either, but quotes
  (Proposition 3.2 there, from a book of Barreira which we have not opened) the formula dim(𝒯∩W^u(ρ)) = s₀ for every ρ ∈ 𝒯. Without transitivity only
  the upper bound holds in general, and the covering estimates of [Vac23] (Proposition 3.3, Lemma 3.6) need only this upper bound. (Example: a linear
  horseshoe with four symbols, expansion rates λ₁ for the symbols 1,2 and λ₂ > λ₁ for 3,4, all transitions allowed except those from {3,4} to {1,2}.
  Then s₀ = log 2/log λ₁, but on an unstable leaf in the rectangle of the symbol 3 only futures in {3,4}^ℕ occur, and the dimension is log 2/log λ₂ <
  s₀; checks/check_nontransitive.py.) The upper bound is proved here directly (Lemma 3.5).
* *Physics Commons.* We looked for accepted results on neighbouring questions (most of them from arXiv:1609.03550) and read the texts of the issues,
  not the proofs to which they link: #4971 (a power saving in unit windows near the critical line for covers of Hecke triangle surfaces; constant
  curvature), #4972 (fractal bound for hyperbolic surfaces with cusps and funnels), #4976 (infinitely many resonances for bounded potentials in the
  dimensions 5, 9, 13, …), #4979 (asymptotics of the counting function for an explicit class of warped normal bundles over closed negatively curved
  manifolds; the trapped set is smooth and the dimension is at least 3; as we read it, the result contains the statement of Conjecture 6 for this
  class), #16139 (spectral gaps for convex co-compact hyperbolic surfaces), #14281 and #16354 (lower bounds for convex co-compact surfaces and for
  obstacles), #2525 (§8.10). None of them bounds the number of resonances from above for a general hyperbolic trapped set in variable curvature or
  with a potential.
* The exponent obtained here is not optimized: ε₀ = ϑ|Pr_β|/2, where γ < β < |𝒫_E(1)|/2, Pr_β is the pressure (3.3) and ϑ is any number allowed by
  item 1 of §5.4, for instance the minimum of 1, 1/(8 log Λ), (1−s₀)/(8(log C₀+3 log Λ)) and (1−s₀)/(4|Pr_β|) (normalized units of §1.2). The gain in
  [Vac23] is explicit too: up to an arbitrary ε > 0 it is σ(γ) = max(0,−Pr_γ/(6λ_max)), see (6.5) there, with λ_max the supremum over 𝒯 of limsup_n
  n^{−1}log J_n; it is larger than ours, since ϑ log Λ ≤ 1/8 (§5.4), λ_max ≤ log Λ and |Pr_β| < |Pr_γ| give ε₀ < |Pr_γ|/(6λ_max). Our gain is very
  small: for the model of a linear open baker map with five strips, three of them kept, t_ret = 1 and β = 0.2, the formula gives ϑ ≈ 0.0071 and ε₀ ≈
  3.9·10⁻⁴, while |Pr_β|/(6 log 5) ≈ 1.1·10⁻² (checks/check_exponents.py).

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

**8.5 The Grushin problem for P₂.** [NSZ11] applies to P₂, see §6 and Appendix B. The discs Σ_j are taken of small diameter, which is possible by
Lemma 2.2, and the number ε_∗ of §4.1 is taken small too. All these discs meet K; as K ⊂ X_{<−1/2}, the sections and their flow boxes Ω_j'' then lie
over X_{<1/4}. Fix M as in §6. With complex scaling beyond a large radius, P₂^θ = P₂ on X_{<b+5}. Theorem 2 of [NSZ11] gives a Hilbert space 𝓗 of
finite dimension ≤ Ch^{−1} and operators R_−(z): 𝓗 → L²(X), R_+(z): L²(X) → 𝓗, holomorphic in z ∈ D, such that

(8.7) ( (i/h)(P₂^θ−z) R_−(z) ; R_+(z) 0 ): H²(X)×𝓗 → L²(X)×𝓗 has the inverse 𝒦(z) = ( E E_+ ; E_− E_{−+} ), ‖𝒦(z)‖ ≤ C_Mh^{−C_M}, E_{−+}(z) =
−I+M_NSZ(z,h).

(The norms of H_G, H_g are equivalent to the L² norms up to factors h^{−C_M}, and M is fixed now. Here E denotes a block of 𝒦, not the energy.) 𝒦(z)
is holomorphic in z. The operators R_±(z) are built from operators microlocalized in the small neighbourhoods Ω_j of the sections Σ_j, hence near K,
and are well defined after the choice of a realization modulo O(h^∞) ([NSZ11, p. 44]). Let ψ̃, ψ ∈ C_c^∞(X_{<1/2}), ψ̃ = 1 near the projections of the
closures of the Ω_j'', ψ = 1 on supp ψ̃. We replace R_−(z) by ψ̃R_−(z) and R_+(z) by R_+(z)ψ̃. This changes the operator in (8.7) by O(h^∞); so (8.7)
remains true, and E_{−+}(z) changes by O(h^∞), which is allowed by the remark after the proof of Proposition 4.3. Now

(8.8)  R_−(z) = ψR_−(z), R_+(z) = R_+(z)ψ.

> **Lemma 8.2.** Let z_h ∈ D, v_h ∈ L²(X) with supp v_h ⊂ X_{<7/2}, v_{+,h} ∈ 𝓗, both of norm ≤ 1, and u_h = E(z_h)v_h+E_+(z_h)v_{+,h}. Then over {4 ≤
> r ≤ 5} every point of WF_h(u_h) satisfies p = 0 and ρ > 0.

*Proof.* ‖u_h‖\_{H²_h} ≤ h^{−C}, and (P₂^θ−z_h)u_h = (h/i)(v_h−R_−(z_h)(E_−v_h+E_{−+}v_{+,h})) is supported in X_{<7/2}, and polynomially bounded. So
over {7/2 < r < b+5} WF_h(u_h) is contained in p₂ = 0 and is invariant under the flow as long as the orbit stays there. Let q be a point with 4 ≤ r(q)
≤ 5, p(q) = 0, ρ(q) ≤ 0. By (8.3)(b), for the metric g₂, the backward orbit of q stays in {r ≥ 4}, and r increases to ∞ along it. Let Φ₂^{−T}(q) =:
q_T be the point on it with r(q_T) = b+3. Let κ be smooth, κ = κ(r) in the end containing q with κ = 0 for r ≤ b+1, κ = 1 for r ≥ b+2, and κ = 0
elsewhere. In the end containing q, κu_h may be regarded as an element of H²(ℝ²), because g₂ is Euclidean for r ≥ b, and there

(P^θ_free−z_h)(κu_h) = [P₂,κ]u_h =: F_h,  supp F_h ⊂ {b+1 ≤ r ≤ b+2},

where P^θ_free is the operator −h²Δ−1 on ℝ² scaled along the same contour. It has no eigenvalue in D: in polar coordinates the component of angular
momentum m of an eigenfunction is a multiple of J_{|m|}(kr_θ), where k = (1+z)^{1/2}/h and r_θ is the scaled radius, because it is regular at the
origin; and this function is not square integrable, since Im(kr_θ) → ∞ as r → ∞ if z ∈ D and h is small. (With the normalization of Appendix B, (b),
there is an additional factor (det dψ_{iω})^{1/2}, which is constant for large r.) By (b) of Appendix B P^θ_free−z is therefore invertible for z ∈ D.
So κu_h = (P^θ_free−z_h)^{−1}F_h, and by (3.13) of [NSZ11] this is equal to R_free(z_h)F_h for r < b+5, R_free being the continued free resolvent. By
(8.6), points of WF_h(u_h) with b+2 < r < b+5 lie on rays starting on supp F_h. By (8.3)(b) the backward ray of q_T stays in {r ≥ b+3}, so q_T ∉
WF_h(u_h). The orbit segment between q_T and q lies in {4 ≤ r ≤ b+3}; by invariance q ∉ WF_h(u_h). ∎

**8.6 The parametrix.** Let χ₂, χ̃₂, χ̃₀ ∈ C^∞(X;[0,1]) be functions of r in the ends, constant elsewhere, with

χ₂ = 1 on X_{<3}, supp χ₂ ⊂ X_{<7/2}; χ₀ = 1−χ₂; χ̃₂ = 1 on X_{<4}, supp χ̃₂ ⊂ X_{<5}, dχ̃₂ supported in {4 ≤ r ≤ 5}; χ̃₀ = 1 on {r ≥ 2}, supp χ̃₀ ⊂
{r ≥ 1}, dχ̃₀ supported in {1 ≤ r ≤ 2}.

Then χ̃_jχ_j = χ_j, χ₂dχ̃₂ = 0, χ₀dχ̃₀ = 0. Consider on X the operator 𝒢(z)(u,u_−) = ((i/h)(P−z)u+R_−(z)u_−, R_+(z)u), u ∈ H²_loc(X), u_− ∈ 𝓗, and for
v ∈ L²_comp(X), v_+ ∈ 𝓗 put

𝓕(z)(v,v_+) = ( χ̃₂(Eχ₂v+E_+v_+)+(h/i)χ̃₀R₀(z)χ₀v,  E_−χ₂v+E_{−+}v_+ ).

By (8.4), (8.5), (8.7), (8.8), and R_+χ̃₂ = R_+, R_+χ̃₀ = 0, χ̃₂R_− = R_−,

(8.9)  𝒢(z)𝓕(z) = I+𝒜₂(z)+𝒜₀(z),  𝒜₂(v,v_+) = ((i/h)[P,χ̃₂] (Eχ₂v+E_+v_+), 0),  𝒜₀(v,v_+) = ([P,χ̃₀]R₀(z)χ₀v, 0).

The values of 𝒜₂ are supported in {4 ≤ r ≤ 5}, those of 𝒜₀ in {1 ≤ r ≤ 2}. So 𝒜₂² = 0 and 𝒜₀² = 0. Let 𝒴 = L²(X_{<6})×𝓗. 𝒜₂, 𝒜₀ map 𝒴 to 𝒴 with norms
≤ h^{−C}, by (8.7) and Lemma 8.1(i).

> **Lemma 8.3.** ‖𝒜₀(z)𝒜₂(z)‖\_{𝒴→𝒴} = O(h^∞), uniformly in z ∈ D.

*Proof.* For every h choose z_h ∈ D and a unit vector (v_h,v_{+,h}) ∈ 𝒴 for which the norm is attained up to a factor 2. Let u_h = Eχ₂v_h+E_+v_{+,h}
and f_h = χ₀(i/h)[P,χ̃₂]u_h = (i/h)[P,χ̃₂]u_h. By Lemma 8.2 WF_h(f_h) ⊂ {4 ≤ r ≤ 5, p = 0, ρ > 0}. Let α ∈ WF_h(R₀(z_h)f_h) with r(α) < 4. Since f_h =
0 for r < 4, Lemma 8.1(ii) gives p₀(α) = 0 and α = Φ₀^t(q) with t ≥ 0, q ∈ WF_h(f_h). By (8.3)(a) for g₀, r(α) ≥ r(q) ≥ 4, a contradiction. So
WF_h(R₀(z_h)f_h) has no point over {r < 4}, and [P,χ̃₀]R₀(z_h)f_h = O(h^∞) in L². ∎

Put 𝒞 = I−𝒜₂−𝒜₀+𝒜₂𝒜₀. Using 𝒜₂² = 𝒜₀² = 0 one finds (I+𝒜₂+𝒜₀)𝒞 = I+𝒮, 𝒮 = −𝒜₀𝒜₂+𝒜₀𝒜₂𝒜₀. 𝒮 maps L²_comp(X)×𝓗 to 𝒴, and its norm on 𝒴 is O(h^∞); so for
h < h₀, with h₀ independent of the supports of the data, I+𝒮 is invertible on L²_comp(X)×𝓗, with inverse w ↦ w−(I+𝒮|\_𝒴)^{−1}𝒮w. Therefore

(8.10)  𝒢(z)𝓕̃(z) = I on L²_comp(X)×𝓗,  𝓕̃ = 𝓕𝒞(I+𝒮)^{−1} =: ( Ẽ  Ẽ_+ ; Ẽ_−  Ẽ_{−+} ),

and 𝓕̃(z) is holomorphic in z ∈ D. Moreover

(8.11)  Ẽ_{−+}(z) = E_{−+}(z)+O_{𝓗→𝓗}(h^∞) = −I+M_NSZ(z,h)+O_{𝓗→𝓗}(h^∞).

Indeed (I+𝒮)^{−1}(0,v_+) = (0,v_+)+(O(h^∞)‖v_+‖,0) because 𝒮 takes values in L²×{0}; and 𝒞(0,v_+) = (−v',v_+) with v' = (i/h)[P,χ̃₂]E_+v_+, since
𝒜₀(0,v_+) = 0; the 𝓗-component of 𝓕(−v',v_+) is −E_−χ₂v'+E_{−+}v_+ = E_{−+}v_+ because χ₂dχ̃₂ = 0. The O(h^∞) term is multiplied by polynomially
bounded operators.

**8.7 Resonances of P and zeros of det Ẽ_{−+}.** (8.10) means

(8.12)  (i/h)(P−z)Ẽ+R_−Ẽ_− = I, R_+Ẽ = 0, (i/h)(P−z)Ẽ_++R_−Ẽ_{−+} = 0, R_+Ẽ_+ = I.

*det Ẽ_{−+} ≢ 0 on D.* Let z ∈ D, Im z > 0, Ẽ_{−+}(z)v_+ = 0. Then u = Ẽ_+(z)v_+ satisfies (P−z)u = 0, and u ∈ L²(X), because all terms of 𝓕̃ have
compact support except those of the form χ̃₀R₀(z)χ₀w with w ∈ L²_comp, and R₀(z): L² → L² for Im z > 0. Since P is self-adjoint u = 0, and v_+ = R_+u
= 0. So Ẽ_{−+}(z), a square matrix, is invertible for Im z > 0.

*Formula for the resolvent.* Where det Ẽ_{−+}(z) ≠ 0, u = Ẽv−Ẽ_+Ẽ_{−+}^{−1}Ẽ_−v satisfies (i/h)(P−z)u = v by (8.12). If Im z > 0 then u ∈ L²(X) as
before, so u = (h/i)R(z)v. By analytic continuation

(8.13)  (h/i)R(z)v = Ẽ(z)v−Ẽ_+(z)Ẽ_{−+}(z)^{−1}Ẽ_−(z)v,  v ∈ L²_comp(X), z ∈ D.

In particular R(z) continues meromorphically to D. *Multiplicities.* Let z₀ ∈ D be a zero of order k of det Ẽ_{−+}. By the local Smith normal form
Ẽ_{−+}(z) = U(z)diag((z−z₀)^{k_i})W(z) with U, W holomorphic and invertible near z₀, k_i ≥ 0, Σk_i = k. So the last term of (8.13) is
−Σ_i(z−z₀)^{−k_i}a_i(z)⊗b_i(z), with a_i(z) = Ẽ_+(z)W(z)^{−1}e_i ∈ L²_loc and b_i(z) = e_i^TU(z)^{−1}Ẽ_−(z) holomorphic. The residue of the i-th term
is a sum of k_i operators of rank ≤ 1. Hence rank ∮\_{z₀}R(z)dz ≤ Σk_i:

(8.14)  the multiplicity of z₀ as a resonance of P is at most the order of z₀ as a zero of det Ẽ_{−+}(z).

(The same bound holds for the rank of ∮\_{z₀}m(z)R(z)dz with any holomorphic m, so it does not matter which spectral parameter is used in the
definition of the multiplicity.)

**8.8 Proof of Theorem 6.** For ζ ∈ Ω we have hζ ∈ D, and we put 𝐌'(ζ) = e^{−g/h}(I+Ẽ_{−+}(hζ))Π_he^{g/h}, which is holomorphic in Ω. As in the proof
of Proposition 4.3, det(I−𝐌'(ζ)) = det(−Ẽ_{−+}(hζ)). By (8.11) and (R0), 𝐌'(ζ) = 𝐌(ζ)+O(h^∞) uniformly in Ω, where 𝐌(ζ) is the operator of Proposition
4.3 for P₂, and the error is holomorphic in ζ, of rank ≤ Ch^{−1}, hence O(h^∞) in Hilbert–Schmidt norm. So 𝐌' satisfies (R2), (R3) with the same b_ζ.
By Theorem 5, det(I−𝐌'(ζ)) has at most C'h^{−s₀+ε₀} zeros in [−R₁,R₁]+i[−γ,0], and by (8.14) and Lemma 3.7 N_h(γ) ≤ C'h^{−s₀+ε₀} ≤ C'h^{−d+ε₀}. ∎

(*Numerical illustration*, not used in the proof: checks/check_neck.py computes the resonances of a surface of revolution with two conic ends of
slopes ½ and 2 and K_1 = two closed orbits, d = 0, |𝒫_1(1)|/2 = 5/4. There are none with |Re z−1| ≤ h, −h ≤ Im z ≤ 0 for h = 0.1, 0.05, 0.025, 0.0125
(angular modes with h|m| ≤ 8; for larger |m| the scaled operator is elliptic at this energy). The first ones, with m = ±1/h, have Im z/h = −1.251,
−1.250, −1.250, −1.250.)

**8.9 More general ends.** The proof uses only the following properties of an end.

(A1) It has the form (8.1).

(A2) There is a complete surface (X₀,g₀), a union of a compact set and one end, such that this end is isometric to the given one for r > 0 (this is
(8.5)), and P₀ = −h²Δ_{g₀} (normalized) satisfies the conclusions of Lemma 8.1 for every C_D: holomorphic continuation of R₀(z) to D for h < h₀(C_D),
and (i), (ii).

So Theorem 6 holds for all operators −h²Δ_g+V, V ∈ C_c^∞(X;ℝ), on complete surfaces whose finitely many ends satisfy (A1) and (A2). For instance,
constant multiples of metrics of type (H) are admitted, by scaling h. (A2) is our reading of the condition "effectively continued outgoing resolvent";
it says in which sense one can "treat infinity as a black box" here, as arXiv:1609.03550, p. 41, says of Vasy's method, in comparison with complex
scaling (see Appendix A). Up to the choice of the region D, and of the places where the bound and the outgoing property are required, it is the
hypothesis on the model operator at infinity in the main theorem of [DV12, §2] (continuation, polynomial bound, semiclassically outgoing), and (A1)
takes the place of the convexity condition there. It asks for more than the identification of the resonances with eigenvalues of a Fredholm family
(see §8.10): for *one operator with the same end* there are no poles in D, the continuation is polynomially bounded, and it has the outgoing property
(ii). In the examples this operator has no trapped orbits. Ends of type (E), (C), (H) have both properties. An asymptotically hyperbolic end which is
not even, g = (dy₁²+𝗄)/y₁² with 𝗄 smooth in y₁ but not in y₁², satisfies (A1) with r = −log y₁ as in §8.2; (A2) is not verified here for such ends.
(For V = 0 and negative curvature arXiv:2609.14914 proves a bound for the cutoff resolvent of surfaces with such ends at real spectral parameters.
This does not give (A2), which requires a continuation to D.) Cusps do not satisfy (A1) and are not treated here; neither are obstacles.

*A variant.* If all ends satisfy (A1), then (A2) can be replaced by the following condition, in which the trapped orbits are absorbed instead of
removed. It is a condition on P with an absorbing potential added in the compact part, not only on the ends. (In [DV12, §2], too, the model operator
at infinity need not be self-adjoint, and P−iW is an admissible choice there.)

(A2') For every C_D there is W ∈ C_c^∞(X;[0,∞)) with supp W ⊂ X_{<1/2} such that the resolvent (P−iW−z)^{−1} on X satisfies the conclusions of Lemma
8.1, with p, Φ in place of p₀, Φ₀.

Then §§8.6–8.8 hold with (P−iW−z)^{−1} in place of R₀(z). Indeed, only the following properties of R₀(z) are used there: P₀ = P on {r ≥ 1}, which
contains supp χ̃₀ (here W = 0 on this set); R₀(z) is bounded on L² for Im z > 0 (here ‖(P−iW−z)u‖ ≥ Im z‖u‖ because W ≥ 0, and the same for the
adjoint); the holomorphic continuation to D for h < h₀(C_D), with h₀(C_D) independent of the supports; (i) and (ii); and (8.3)(a), which holds for g.
(The matrix W(z) in §8.7 has nothing to do with this potential. W may depend on C_D, so it is chosen after C_D. This does no harm, because the objects
that are chosen before C_D, see the end of §8.1, do not depend on the operator that replaces P₀.)

*Asymptotically conic ends satisfy (A1), also without analyticity.* A scattering metric is g = dx²/x⁴+h'/x² near the boundary {x = 0} of a
compactification, where h' is a smooth symmetric 2-tensor whose restriction to the boundary circle is positive definite. With r = 1/x it satisfies the
hypothesis of the following lemma, with τ = 1 and 𝖺² = h'(∂\_θ,∂\_θ) at x = 0. So for scattering manifolds in the technical sense of the word (§8.1)
the only condition which remains is (A2) for the ends, or (A2') for P. It cannot simply be dropped: by Proposition 8, (A1) together with an
identification of the resonances with eigenvalues of Fredholm operators for each fixed h does not suffice. (It is not needed for the class of [NSZ11,
§2.1], to which Theorem 1 applies directly.)

> **Lemma 8.4.** Let an end of a complete surface be (r₀,∞)×S¹ with a smooth metric g = dr²+𝖺(θ)²r²dθ²+e, 𝖺 > 0 smooth, where for some τ > 0 the
> coefficients e_{ij} of e with respect to dr and r dθ satisfy
> |(r∂\_r)^k∂\_θ^le_{ij}| ≤ C_{kl}r^{−τ} for all k, l ≥ 0. Then, outside of a compact set, this end has the form (8.1).

*Proof.* (F, k, s, σ, Γ, ν, R₁ have a local meaning here.) Let g_c = dr²+𝖺²r²dθ². For g_c the curvature is 0 and the Hessian of r²/2 is g_c. In the
coordinates (log r,θ) the coefficients of r^{−2}g and r^{−2}g_c have bounded derivatives, and they differ by O(r^{−τ}) together with all derivatives.
So the curvature 𝖪 of g is O(r^{−2−τ}), and the Hessian of r²/2 for g is g+O(r^{−τ}) (coefficients with respect to dr, r dθ). Let R₁ be large and Γ =
{r = R₁}. Then the Hessian of r²/2 is ≥ g/2 for r ≥ R₁. Let ν be the unit normal of Γ that points to larger r, and k the geodesic curvature of Γ,
taken as the logarithmic derivative of the length element in the direction ν; k = R₁^{−1}(1+O(R₁^{−τ})). Let r(s) be the value of r at the point
exp_q(sν), q ∈ Γ, s ≥ 0. Since (r²/2)' = R₁|∇r| ≥ R₁/2 at s = 0 and (r²/2)'' ≥ ½, we have r' > 0 and r(s) ≥ R₁+s/2. Let σ be the arc length on Γ. In
the coordinates (s,σ) ↦ exp_σ(sν) the metric is ds²+F(s,σ)²dσ² with F = 1, ∂\_sF = k for s = 0 and ∂\_s²F = −𝖪F. As long as 0 ≤ ∂\_sF ≤ 2/R₁, we have
1 ≤ F ≤ 1+2s/R₁ ≤ 4(R₁+s/2)/R₁, hence

|∂\_sF−k| ≤ ∫₀^∞C(R₁+s/2)^{−2−τ}·4(R₁+s/2)R₁^{−1}ds = (8C/τ)R₁^{−1−τ} ≤ 1/(8R₁)

for large R₁. By continuity 1/(2R₁) ≤ ∂\_sF ≤ 3/(2R₁) for all s ≥ 0. So (s,σ) ↦ exp_σ(sν) is a local diffeomorphism from [0,∞)×Γ to {r ≥ R₁}. It is
proper, because r(s) ≥ R₁+s/2, and only the points with s = 0 are mapped to Γ. Hence it is a covering with one sheet, that is, a diffeomorphism. With
s−2 in the role of r and θ = 2πσ/|Γ| this is (8.1); V = 0 there if R₁ is large. ∎ (Checked by computer algebra: the two identities for g_c, and the
orders of the perturbations for τ = 1 and e_{ij} = (function of θ)/r. Checked numerically for one example: the estimates. See
checks/check_conic_form.py.)

**8.10 Some condition on the ends is necessary.** The problem is posed for "every such scattering operator" with "an effectively continued outgoing
resolvent", and in arXiv:1609.03550 a continuation is called effective if the resonances are identified with eigenvalues of non-self-adjoint Fredholm
operators (see Appendix A). If this were the only condition on the ends, the answer would be negative.

> **Proposition 7.** Let X = ℝ_r×S¹_θ, g = dr²+f(r)²dθ², where f ∈ C^∞(ℝ), f > 0, f(r) = e^{r²} for r ≤ ½, f' > 0 for r > 0, and f(r) = r+1 for r ≥ 2.
> Let V = 0, E = 1, P(h) = −h²Δ_g.  
> (a) X is complete, 1 is a regular energy, K_1 consists of the two closed orbits over the closed geodesic {r = 0}; it is compact and uniformly
> hyperbolic, d = 0, and |𝒫_1(1)| = 2√2.  
> (b) There is a neighbourhood of 1, independent of h, to which the resolvent of P(h) continues meromorphically from Im z > 0, and there its poles
> are, with multiplicity, the eigenvalues of a differential operator P^ω(h), obtained by complex scaling in the Euclidean end, for which P^ω(h)−z is
> Fredholm of index 0 (for every h).  
> (c) For every γ > 0 there are c > 0 and h₀ > 0 such that N_h(γ) ≥ ch^{−2} for 0 < h < h₀. In particular h^dN_h(γ) → ∞ for 0 < γ < |𝒫_1(1)|/2.

The additional resonances come from the end r → −∞: the classical flow escapes there, but the Laplacian has compact resolvent in this end. (That the
spectrum is discrete when the curvature tends to −∞ is a theorem of Donnelly and Li, which we quote from arXiv:1001.0853, where it is applied to the
metric dt²+t²e^{2t²}dθ². Here it is visible from the potential q below.) Both ends satisfy (A1); so, by §8.9, (A2) must fail for r → −∞. (This is also
seen directly: a complete surface X₀ which is the union of a compact set and this end has discrete spectrum, and by the functions w_j in step (3)
below P₀ has eigenvalues at distance ≤ h/2 from the energy.)

*Relation to issue #2525.* That waves are confined in an end of unbounded curvature, although every classical orbit which enters this end escapes
through it, is the mechanism of Physics Commons issue #2525, which is accepted there as a partial result and clarification of the statement of
PC-7051, a question about spectral gaps. (We read the text of the issue, not the proof to which it links, and nothing from it is used here.) Its
surface, too, is a surface of revolution with V = 0 and one Euclidean end; the other end has curvature plateaux; the trapped set is uniformly
hyperbolic and consists of one closed geodesic with its two orientations, so d = 0; and the resonances are the eigenvalues of a Fredholm operator of
index 0 obtained by complex scaling. For every E > 0 and h_n = √E/n, n ≥ 2, the issue states that there is a resonance Z_n with |Z_n−E| ≤ 16E/n⁶ and 0
< −Im Z_n/h_n ≤ 16√E/n⁵. For large n it lies in the window of N_h(γ), h = h_n; so h^dN_h(γ) does not tend to 0. Hence the negative answer for general
ends (fourth line of the table in §0) already follows from #2525. Proposition 7 is stronger in the number of resonances: N_h(γ) ≥ ch^{−2} for all
small h. Proposition 8 below is stronger in the class of ends. Issue #2525 also suggests, as a condition which excludes such ends, a polynomial bound
for the cutoff resolvent of an operator on the ends; (A2) contains such a bound and in addition the outgoing property (ii), which the gluing in §8.6
needs. Issue #6067 there proposes to admit "any finite number of ends, each Euclidean or even asymptotically hyperbolic, and obstacles"; without
obstacles and in dimension two this class of ends is contained in that of Theorem 6.

*Proof.* Write u = f^{−1/2}Σ_{m∈ℤ}w_m(r)e^{imθ}. Then −Δ_g acts on w_m as −∂\_r²+m²/f²+q, q = (f^{1/2})''/f^{1/2}, and q = 1+r² for r ≤ ½, q =
−¼(r+1)^{−2} for r ≥ 2. So P(h) is the direct sum of the operators P_m = −h²∂\_r²+W_m, W_m = h²m²/f²+h²q, in L²(ℝ,dr).

*(a)* X is complete, because closed sets on which r is bounded are compact. On p = ρ²+η²/f² = 1, η is constant along the orbits, ṙ = 2ρ and ρ̇ =
2η²f'/f³. The function f has its minimum f(0) = 1 at 0, f' ≠ 0 for r ≠ 0, and f → ∞ for r → ±∞. So |r| → ∞ for t → ±∞ along an orbit with |η| ≠ 1, and
along an orbit with |η| = 1, (r,ρ) ≠ (0,0), |r| → ∞ for t → +∞ or for t → −∞. Hence K_1 = {r = ρ = 0, |η| = 1}. The linearization of the equations for
(r,ρ) there is δṙ = 2δρ, δρ̇ = 2f''(0)δr = 4δr, with the eigenvalues ±2√2. So K_1 is uniformly hyperbolic, dim_H K_1 = 1 and 𝒫_1(s) = −2√2s. The
energy 1 is regular since ξ·∂\_ξp = 2p.

*(b)* Let r₁ ≥ 2. The scaling in the proof of Lemma 8.1, type (C), concerns only the region r > r₁, where g is the Euclidean metric in polar
coordinates; it defines operators P^ω = P^ω(h) with the domain {u ∈ L²(X) : Δ_gu ∈ L²(X)}, which is the domain of the self-adjoint operator P(h). As V =
0, P(h) = h²P(1) and P^ω(h) = h²P^ω(1) for fixed ω and r₁, and Σ_ω := {(1+iω)^{−2}t : t ≥ 0} is a cone; so (b) is a statement about the single
operator −Δ_g on all of ℂ∖Σ_ω, and h is fixed in this part. Parts (a) and (c) of the proof of Lemma 8.1, type (C), apply here with this set Σ_ω (the
energy is not normalized to 0). X does not have bounded geometry, but P_τ−P vanishes for r ≤ r₁, so that in (a) elliptic regularity is needed only in
{r > 0}, where the geometry is bounded. In (c) the estimate (8.6c) has to be supplemented by an estimate near the other end: for v supported in {r ≤
−r₂}, r₂ > 0, we have Re⟨(P^ω−z)v,v⟩ ≥ (h²(1+r₂²)−Re z)‖v‖², and for fixed h and z the factor is positive if r₂ is large. The estimates near the two
ends are joined by cutoff functions, whose commutators with P^ω are operators of first order with compact support, and the domain is compactly
embedded in H¹ over compact sets; the same holds for the adjoint P^{−ω}. So P^ω−z is Fredholm of index 0 for z ∈ ℂ∖Σ_ω, and
1_{r<r₁}(P^ω−z)^{−1}1_{r<r₁} is the meromorphic continuation of 1_{r<r₁}(P−z)^{−1}1_{r<r₁} from Im z > 0. The multiplicities of poles and eigenvalues
agree, because a generalized eigenfunction of P^ω or of its adjoint which vanishes for r < r₁ is 0, by the uniqueness theorem for the ordinary
differential equations satisfied by its Fourier coefficients. For the same reason the rank of the residue of 1_{r<r₁}R(z)1_{r<r₁} at a pole does not
depend on r₁ ≥ 2 (ω can be chosen independent of r₁), and so it is the rank of the residue of R(z): L²_comp(X) → L²_loc(X).

*(c)* (In this part F, U, T, S, k, J, σ(·) have a local meaning.) Let √2 ≤ h|m| ≤ 2, δ₁ = 1/10, δ₂ = 1/5, and z ∈ 𝒵₁ := {|Re z−1| ≤ 1/10, |Im z| ≤ 1}.
Constants do not depend on m, z and h, and h is small. Since f² ≤ e^{2/25} on [−δ₂,δ₂],

(8.15)  W_m−Re z ≥ ½ on [−δ₂,δ₂].

*The left end removed.* Choose r_∗ < δ₁ and a metric g₀ = dr²+f₀(r)²dθ² on ℝ² with polar radius r−r_∗, f₀ = r−r_∗ near r_∗, f₀' > 0, and f₀ = f for r
≥ δ₁. The part "type (C)" of the proof of Lemma 8.1 applies to P₀ = −h²Δ_{g₀}. So its resolvent R₀(z) continues holomorphically to {|z−1| < 3h}, with
polynomial bounds (i) there. P₀ is the direct sum of operators P_{0,m} = −h²∂\_r²+W_{0,m} in L²((r_∗,∞),dr); W_{0,m} = W_m for r ≥ δ₁, W_{0,m} =
h²(m²−¼)(r−r_∗)^{−2} near r_∗, and W_{0,m}−Re z ≥ ½ on (r_∗,δ₂]: on [δ₁,δ₂] this is (8.15), and on (r_∗,δ₁] we have f₀ ≤ f(δ₁) = e^{1/100} and
(f₀^{1/2})''/f₀^{1/2} = ½f₀''/f₀−¼(f₀'/f₀)² ≥ −C/f₀², so that W_{0,m} ≥ (2−Ch²)e^{−1/50} ≥ 1.9.

*Three solutions.* Let P_m^− be the self-adjoint operator P_m on L²((−∞,δ₂)) with Dirichlet condition at δ₂. Its spectrum is discrete, since W_m → ∞
for r → −∞. For z ∉ σ(P_m^−) let U(r,z) be the solution of (P_m−z)U = 0 in L²((−∞,δ₂)) with U(δ₂,z) = 1, and F(z) = hU'(δ₂,z). With a fixed real ψ ∈
C^∞, ψ = 1 near δ₂, ψ = 0 for r ≤ δ₁, we have U = ψ−(P_m^−−z)^{−1}(P_m−z)ψ. So F is meromorphic, and near an eigenvalue λ with the real normalized
eigenfunction v, F(z) = h³v'(δ₂)²/(z−λ)+(holomorphic), by Green's formula; as v'(δ₂) ≠ 0, F has a simple pole at every eigenvalue. Let U₀(r,z), r_∗ <
r ≤ δ₂, be the solution of (P_{0,m}−z)U₀ = 0 which is in L² near r_∗, U₀(δ₂,z) = 1, and F₀(z) = hU₀'(δ₂,z); F₀ is holomorphic in 𝒵₁. Finally let
u_+(r,z), r ≥ δ₁, be the solution of (P_m−z)u_+ = 0 which is equal to (r+1)^{1/2}H^{(1)}\_{|m|}(z^{1/2}(r+1)/h) for r ≥ 2; it is in L² if Im z > 0.
Let k(z) and k₀(z) be the values at r = r' = δ₂ of the integral kernels of the continued resolvents of P_m and P_{0,m}. Then, as meromorphic functions
in 𝒵₁,

(8.16)  1/k = h(F−hu_+'(δ₂)/u_+(δ₂)),  1/k₀ = h(F₀−hu_+'(δ₂)/u_+(δ₂)),  hence k = k₀/T with T := 1+hk₀(F−F₀).

*Estimates.* (1) *|k₀(z)| ≤ h^{−N₁} for |z−1| < 3h.* Let e = (2h)^{−1}ψ₁(r)e^{−|r−δ₂|/h}, ψ₁ ∈ C_c^∞((δ₁,1)), ψ₁ = 1 near δ₂. As
(−h²∂\_r²+1)(2h)^{−1}e^{−|r−δ₂|/h} is the Dirac measure at δ₂, (P_{0,m}−z)e is this Dirac measure minus a function b with ‖b‖\_{L²} ≤ h^{−1}. So the
kernel of the continued resolvent of P_{0,m} at r' = δ₂ is e+R_{0,m}(z)b, and (1) follows from the bound for R₀(z) and Sobolev's inequality.

(2) *|F(z)−F₀(z)| ≤ Ce^{−1/(20h)}(1+dist(z,σ(P_m^−))^{−1}) for z ∈ 𝒵₁.* The function w = U−U₀ satisfies −h²w''+(W_m−z)w = 0 on [δ₁,δ₂] and w(δ₂) = 0.
By Kato's inequality and (8.15) |w|'' ≥ h^{−2}(W_m−Re z)|w| ≥ (2h²)^{−1}|w|. By comparison, |w(r)| ≤ |w(δ₁)|sinh(κ(δ₂−r)/h)/sinh(κ(δ₂−δ₁)/h) with κ =
2^{−1/2}, and therefore h|w'(δ₂)| ≤ κ|w(δ₁)|/sinh(κ/(10h)). In the same way |U₀| is convex on (r_∗,δ₂] and |U| is convex on [−δ₂,δ₂]. Hence |U₀(δ₁)| ≤
1 and |U(δ₁)| ≤ 5∫₀^{δ₂}|U|dr ≤ 3‖U‖ ≤ C(1+dist(z,σ(P_m^−))^{−1}).

(3) *P_m^− has at most h^{−2} eigenvalues in [0,3/2], and at least c₁/h eigenvalues in [1−h/2,1+h/2].* On (−∞,δ₂) we have W_m ≥ h²r², so by the
minimax principle the n-th eigenvalue is at least h²(2n−1), the n-th eigenvalue of −h²∂\_r²+h²r² on ℝ. This gives the first statement. For the second
one fix a real χ ∈ C_c^∞((0,1)) with ‖χ‖\_{L²} = 1 and l ≥ 12‖χ'‖\_{L²}. Let S(r) = ∫₀^r(1−h²(1+t²))^{1/2}dt for |r| ≤ 1/(2h), a_j = log(1/h)+jl,
χ_j(r) = l^{−1/2}χ((r+a_j+l)/l) and w_j = χ_je^{iS/h}, 0 ≤ j ≤ J, where J is the largest integer with a_J+l ≤ 1/(2h). Then supp w_j ⊂ [−a_j−l,−a_j],
the w_j are orthonormal, J+1 ≥ 1/(4lh), and

(P_m−1)w_j = [h²m²e^{−2r²}χ_j−ih(2S'χ_j'+S''χ_j)−h²χ_j'']e^{iS/h}.

Here |S'| ≤ 1, |S''| = h²|r|/S' ≤ h, and h²m²e^{−2r²} ≤ 4e^{−2log²(1/h)}. So ‖(P_m−1)w_j‖ ≤ 2h‖χ'‖/l+Ch² ≤ h/4. As the supports are disjoint,
‖(P_m^−−1)w‖ ≤ (h/4)‖w‖ for all w in the span of the w_j; so the spectral projection of P_m^− for the interval [1−h/2,1+h/2] is injective on this
span, and its rank is at least J+1.

*Counting.* Let γ' = min(γ,1). By the first part of (3) there is a ∈ [h/2,h] such that the distance of 1+a and of 1−a from σ(P_m^−) is ≥ h⁴. Let B =
{|Re z−1| < a, |Im z| < γ'h}. On ∂B the distance to σ(P_m^−) is ≥ h⁴, and so |T−1| < ½ by (1) and (2). Near B̄ the functions k₀ and F₀ are
holomorphic; so the poles of T are simple and belong to σ(P_m^−). Conversely every λ ∈ σ(P_m^−)∩B is a pole of T: k₀(λ) ≠ 0, because u_+(δ₂,λ) ≠ 0,
because the Wronskian of u_+(·,λ) and its complex conjugate is a constant ≠ 0 for λ > 0. By the argument principle the number of zeros of T in B, with
multiplicity, is equal to the number of eigenvalues of P_m^− in B, which is ≥ c₁/h. Let z₀ be a zero of order n. Then F is holomorphic at z₀, and
k₀(z₀) ≠ 0 since otherwise T(z₀) = 1. So k has a pole of order n at z₀, and the continued resolvent R_m(z) of P_m has a pole of some order n' ≥ n. The
rank of its residue A₁ is at least n': let A_j be the coefficient of (z−z₀)^{−j} and choose v ∈ C_c^∞ with A_{n'}v ≠ 0; then A_jv = (P_m−z₀)^{j−1}A₁v =
A₁(P_m−z₀)^{j−1}v for 1 ≤ j ≤ n', and these vectors are linearly independent, as (P_m−z₀)A_{n'} = 0. Since there are no resonances with Im z > 0, each
of the m with √2 ≤ h|m| ≤ 2 contributes at least c₁/h to N_h(γ). There are at least 1/h such m. So N_h(γ) ≥ c₁h^{−2}. ∎

(*Numerical illustration*, not used in the proof: checks/check_badend.py computes the resonances with √2 ≤ h|m| ≤ 2, |Re z−1| < h, −h/100 < Im z ≤ 0
by complex scaling. For h = 0.2, 0.1, 0.05, 0.03 there are 18, 58, 238, 630 of them, as many as eigenvalues of the operators P_m^− in (1−h,1+h), at
distances below 10^{−5}. The products with h² are 0.72, 0.58, 0.595, 0.567; Weyl's law for −h²∂\_r²+h²r² on a half line predicts the limit 2−√2 =
0.586.)

**8.11 Asymptotically Euclidean ends.** The end r → −∞ of Proposition 7 is not asymptotically conic. The next example shows that for scattering
metrics, too, it is not enough that the resonances are the eigenvalues of Fredholm operators; so a condition like (A2) is needed also for
asymptotically conic ends.

> **Proposition 8.** Let A > 0 and 0 < γ < A. There is a complete smooth metric g on X = ℝ_r×S¹_θ such that the following holds for P(h) = −h²Δ_g and
> E = 1.  
> (a) In both ends g = (1+b)(dϱ²+ϱ²dθ²), ϱ > R₀, where ϱ, θ are polar coordinates of ℝ² and b = b(ϱ) is smooth, ∂\_ϱ^nb = O(e^{−cϱ}) for all n and
> every c < 3γ/4 (g depends on γ). So (X,g) is a scattering manifold, its ends are asymptotically Euclidean and satisfy (A1). 1 is a regular energy,
> K_1 consists of the two closed orbits over one closed geodesic; it is compact and uniformly hyperbolic, d = 0, |𝒫_1(1)|/2 = A.  
> (b) For 0 < h < h₀, where h₀ depends only on γ, let U_h = {h²λ² : ½ < h Re λ < 2, Im λ > −5γ/8}; this set contains {|Re z−1| ≤ h, −γh ≤ Im z ≤ 0}.
> There is a Hilbert space ℋ_h, L²_comp(X) ⊂ ℋ_h ⊂ L²_loc(X), such that for z ∈ U_h the operator P(h)−z with the domain {u ∈ ℋ_h : Δ_gu ∈ ℋ_h} is a
> Fredholm operator of index 0 in ℋ_h. The resolvent R(z) of P(h) continues meromorphically from U_h∩{Im z > 0} to U_h, and its poles there are, with
> multiplicity, the eigenvalues of P(h) in ℋ_h.  
> (c) There is a sequence h_j → 0 with N_{h_j}(γ) ≥ h_j^{−1/4}/(5π). So h^dN_h(γ) does not tend to 0, although γ < |𝒫_1(1)|/2.

*Idea.* b is a sum of very small bumps at ϱ = L_j → ∞ which oscillate like cos(2μ_jϱ). For waves with the wave number λ ≈ μ_j the j-th bump acts as a
mirror (Bragg reflection; on Bragg resonators see the introduction of arXiv:1301.3600) with a reflection coefficient of the size μ_je^{−γ₀L_j}; so
waves of the angular mode 0 run to and fro between the two ends, with resonances at Im λ ≈ −γ₀/2. For fixed λ the later bumps do not reflect; they
couple λ only with wave numbers near 2μ_j, and this coupling is so small that the resolvent can be continued to Im λ > −κ₀ for every κ₀ < γ₀. (That
the cutoff resolvent can be continued to a strip when the perturbation decreases exponentially is an old idea of Dolph, McLeod and Thoe, quoted here
from the introduction of arXiv:1912.02091; with exponential weights in ϱ alone one would reach only κ₀ = γ₀/2, which is the place of the new
resonances of the angular mode 0.) The space ℋ_h plays the role of the L² space on the deformed manifold in the method of complex scaling; but the
variable ξ is deformed instead of x. Such distortions in the momentum variables have been used before to define resonances, by Cycon and Sigal for
radial potentials which are dilation analytic, or sufficiently smooth and exponentially decreasing, by Nakamura without radial symmetry, and by
Kameoka and Nakamura for potentials like x^{−1}sin 2x (see the introduction of arXiv:2003.07001, from which we quote this, also for references to
still earlier work; the older papers were not opened).

*Proof.* (The letters b, f, k, s, v, w, ℓ, F, G, J, L, Q, Y, β, δ, λ, μ, τ, φ, χ, ψ, Φ, Ω, 𝒟, 𝒯, 𝒰, α_±, A_±, R_± have a local meaning.) *(1) The
metric.* Put γ₀ = 3γ/4, κ₀ = 5γ/8. Let f₀ ∈ C^∞(ℝ) be even, f₀(0) = 1, f₀''(0) = A², f₀' > 0 for r > 0, and f₀(r) = |r|+c₁ for |r| ≥ r₀; g₀ =
dr²+f₀²dθ². In the two ends {±r > r₀} ≅ {x ∈ ℝ² : |x| > R₀} of (X,g₀) ϱ = |r|+c₁ is the polar radius. Let χ(t) = exp(−1/(1−t²)) for |t| < 1, χ(t) = 0
for |t| ≥ 1, and

(8.17)  β_μ(ϱ) = e^{−γ₀L}χ((ϱ−L)/δ)cos(2μϱ),  L = L(μ) = μ^{1/4},  μ ≥ 1,

where δ ∈ (0,½] depends only on γ and is fixed in (5). Let g = (1+b)g₀, b = Σ_jb_j, b_j = β_{μ_j}(ϱ), b = 0 for |r| ≤ r₀, with a sequence μ_j → ∞ that
is chosen in (6) such that L(μ_1) > R₀+1 and L(μ_{j+1}) ≥ L(μ_j)+2. Since |∂\_ϱ^nβ_μ| ≤ C_nμ^ne^{−γ₀L} and μ = L⁴, we have ∂\_ϱ^nb = O(e^{−cϱ}) for
all n and every c < γ₀. With x₀ = 1/ϱ all derivatives of b vanish at x₀ = 0; so g is a scattering metric. With the arc length ℓ = ∫₀^r(1+b)^{1/2}dr we
have g = dℓ²+f²dθ², f = (1+b)^{1/2}f₀, and in the ends ∂\_ϱf > 0 if μ_1 is large, because ϱ|∂\_ϱb| ≤ C L⁵e^{−γ₀L} on the support of β_μ. So f has only
one critical point, ℓ = 0, f(0) = 1, ∂\_ℓ²f(0) = A², and f → ∞ for ℓ → ±∞. As in step (a) of the proof of Proposition 7, K_1 = {ℓ = 0, dual variable
0, |η| = 1}, the eigenvalues of the linearization are ±2A, and 𝒫_1(1) = −2A. This proves (a).

*(2) A space adapted to a range of wave numbers.* Fix h. Let k ∈ C_c^∞((0,∞)), 0 ≤ k ≤ κ₀, k = κ₀ on [1/(2h),2/h], supp k ⊂ [1/(4h),4/h], |k'| ≤ Ch.
For ξ ∈ ℝ² put v(ξ) = −k(|ξ|)ξ/|ξ|, ξ^♯ = ξ+iv(ξ) ∈ ℂ², 𝗃 = det(∂ξ^♯/∂ξ), and let Y = {v ≠ 0}, a bounded set. For small h the Lipschitz constant of v
is ≤ ½. For u ∈ L²_comp(ℝ²) the function û(ζ) = ∫e^{−ix·ζ}u(x)dx is entire on ℂ²; for w ∈ L²(ℝ²) and such u put

𝒰u(ξ) = û(ξ^♯),  𝒯w(x) = (2π)^{−2}∫e^{ix·ξ^♯}w(ξ)𝗃(ξ)dξ.

Outside Y these are the Fourier transformation and its inverse. As |v| ≤ κ₀, Hilbert–Schmidt norms give for R ≥ 1

(8.18)  ‖1_Y𝒰u‖ ≤ C_hRe^{κ₀R}‖u‖ if supp u ⊂ B(0,R),  ‖𝒯1_Yw‖\_{L²(B(0,R))} ≤ C_hRe^{κ₀R}‖w‖.

(i) 𝒯𝒰u = u for u ∈ L²_comp: for u ∈ C_c^∞ the integrand û(ζ)e^{ix·ζ} is holomorphic, and ℝ² may be deformed into {ξ^♯}, since both coincide outside a
compact set; so this is the inversion formula. (ii) The functions (1+|ξ|²)𝒰u, u ∈ C_c^∞(ℝ²), are dense in L²(ℝ²); so are the functions 𝒰u. For w ∈
C_c^∞(ℝ²) let u_n = e^{−|x|²/(2n)}𝒯w (𝒰 is defined by the same integral for functions that are O(e^{−c|x|²}) with some c > 0); then 𝒰u_n(ξ) =
(n/2π)∫exp(−n(ξ^♯−η^♯)²/2)w(η)𝗃(η)dη with (ζ)² = ζ₁²+ζ₂². This integral is 1 for w = 1 (deform the surface), and Re (ξ^♯−η^♯)² ≥ ¾|ξ−η|²; so
(1+|ξ|²)(𝒰u_n−w) → 0 in L². As u_n and its derivatives are O(e^{κ₀|x|−|x|²/(2n)}), u_n can be approximated by functions in C_c^∞. (iii) 𝒯 is
injective, also on the larger space of functions w with (1+|ξ|²)^{−1}w ∈ L² (outside Y 𝒯 is the inverse Fourier transformation of tempered
distributions). Indeed, if 𝒯w = 0, then 0 = ∫φ𝒯w dx = (2π)^{−2}∫w(ξ)𝗃(ξ)(𝒰φ)(−ξ)dξ for φ ∈ C_c^∞, because (−ξ)^♯ = −ξ^♯; so w𝗃 = 0 by (ii), and 𝗃 ≠ 0.

Let ℋ = 𝒯(L²(ℝ²)), ‖𝒯w‖\_ℋ = ‖w‖. This is a Hilbert space, L²_comp(ℝ²) ⊂ ℋ ⊂ L²_loc(ℝ²) with continuous inclusions, C_c^∞(ℝ²) is dense in ℋ, and
multiplication by φ ∈ C_c^∞(ℝ²) is continuous from ℋ to L²_comp and so from ℋ to ℋ. Since −Δ𝒯w = 𝒯((ξ^♯)²w), (iii) shows that 𝒯w and Δ𝒯w are both in ℋ
if and only if (1+|ξ|²)w ∈ L².

*(3) The bumps are small in ℋ.* We claim that for μ ≥ μ(h)

(8.19)  ‖β_μ(|x|)u‖\_ℋ ≤ C_hLe^{−(γ₀−κ₀)L}‖u‖\_ℋ,  L = μ^{1/4}.

We have to estimate 𝒰β_μ𝒯 in L². As |β_μ| ≤ e^{−γ₀L} and supp β_μ ⊂ B(0,L+1), (8.18) shows that 𝒰β_μ𝒯−1_Y𝒰β_μ𝒯1_Y has at most this norm. The operator
1_Y𝒰β_μ𝒯1_Y has the kernel (2π)^{−2}𝖡_μ(ξ^♯−η^♯)𝗃(η) on Y×Y, where 𝖡_μ(ζ) = ∫e^{−ix·ζ}β_μ(|x|)dx. Here ζ = ξ^♯−η^♯ satisfies |ζ| ≤ C_h, |Im ζ| ≤ 2κ₀,
and

𝖡_μ(ζ) = e^{−γ₀L}∫\_{S¹}∫₀^∞χ((ϱ−L)/δ)e^{−iϱω·ζ}ϱ cos(2μϱ)dϱdω.

Cauchy's estimate in the disc with centre t and radius (1−|t|)/4, where |χ| ≤ e^{−c/(1−|t|)}, gives |χ^{(n)}(t)| ≤ n!(4/(1−|t|))^ne^{−c/(1−|t|)} ≤
C^{n+1}(n!)². So the n-th derivative of the factor in front of the cosine is at most C_h^{n+1}(n!)²Le^{2κ₀(L+1)}. Integrating n ≈ c_hμ^{1/2} times by
parts we get |𝖡_μ(ζ)| ≤ C_hLe^{(2κ₀−γ₀)L}e^{−c_hμ^{1/2}}, which is ≤ e^{−γ₀L} for large μ, since L = μ^{1/4}. This proves (8.19).

*(4) Proof of (b).* Let φ_± ∈ C^∞(X) be supported in {±r > r₀} and equal to 1 for ±r ≥ r₁. Let ℋ_h be the space of all u ∈ L²_loc(X) with φ_±u ∈ ℋ,
where φ_±u is regarded as a function on ℝ², with the norm (‖u‖²\_{L²({|r|<r₁})}+‖φ_+u‖²\_ℋ+‖φ_−u‖²\_ℋ)^{1/2}. Other functions φ_± give an equivalent
norm; L²_comp(X) is dense in ℋ_h. Multiplication by one b_j is bounded in ℋ_h because b_j ∈ C_c^∞(X), and by (8.19) its norm is O(L_je^{−(γ₀−κ₀)L_j})
for large j, L_j = L(μ_j). So multiplication by b is bounded in ℋ_h, and b_{>J} := Σ_{j>J}b_j tends to 0 in the operator norm as J → ∞. Hence
multiplication by (1+b)^{−1} = (1+b−b_{>J})^{−1}(1+b_{>J})^{−1} is bounded, too. P = P(h) = −h²(1+b)^{−1}Δ\_{g₀} has the domain 𝒟 = {u ∈ ℋ_h :
Δ\_{g₀}u ∈ ℋ_h}, and for z = h²λ²

(8.20)  P−z = h²(1+b)^{−1}𝓛(λ),  𝓛(λ) = −Δ\_{g₀}−λ²−λ²b.

Let Ω = {½ < h Re λ < 2, Im λ > −κ₀}. For λ ∈ Ω the function (ξ^♯)²−λ² = (|ξ|−ik(|ξ|))²−λ² has no zeros, and its modulus is ≥ c(λ)(1+|ξ|²), c(λ) > 0
continuous. So −Δ−λ²−λ²b_{>J} has in ℋ a bounded inverse R_J(λ) if J ≥ J(λ). Let ψ_++ψ_−+ψ_c = 1, where ψ_c ∈ C_c^∞(X) and ψ_± is supported in the end
±r > r₀ beyond the first J bumps; let χ_+, χ_−, χ_c be functions with the same support properties, χ_ν = 1 near supp ψ_ν, ν ∈ {+,−,c}. Put R_+ = R_− =
R_J(λ), and let R_c be the inverse of −Δ\_{g₀}+1 with Dirichlet conditions on a bounded part of X which contains supp χ_c in its interior. Then

𝓛(λ)Σ_νχ_νR_νψ_ν = I+Σ_ν[−Δ\_{g₀},χ_ν]R_νψ_ν−χ_c(1+λ²+λ²b)R_cψ_c on ℋ_h,

Σ_νψ_νR_νχ_ν𝓛(λ) = I−Σ_νψ_νR_ν[−Δ\_{g₀},χ_ν]−ψ_cR_c(1+λ²+λ²b)χ_c on 𝒟.

The commutators are differential operators of order 1 with coefficients in C_c^∞. So by Rellich's theorem the terms after I are compact in ℋ_h and in
𝒟, respectively, and 𝓛(λ): 𝒟 → ℋ_h is a Fredholm operator. Let Im λ → +∞ with fixed Re λ. Then |(ξ^♯)²−λ²| ≥ ½(|ξ|²+(Im λ)²) and |λ|² ≤ 2(Im λ)². Fix
J with ‖b_{>J}‖ ≤ 1/8 in ℋ. By the two bounds ‖λ²b_{>J}(−Δ−λ²)^{−1}‖ ≤ ½ in ℋ, so R_J(λ) exists for this J and all large Im λ. Let now R_c be the
inverse of 𝓛(λ) itself with Dirichlet conditions on the same bounded part of X; it exists, because there Re⟨𝓛(λ)u,u⟩ ≥ ‖∇u‖²+¼(Im λ)²‖u‖² for large Im
λ (note that |b| ≤ ½). Then the terms with 1+λ²+λ²b are absent, and the products of R_ν with a derivative, from the left or from the right, are O(1/Im
λ); so are the remaining terms after I, in both lines as operators in ℋ_h. Hence, for large Im λ, 𝓛(λ) is surjective by the first line and injective
by the second one, and the index is 0 for all λ ∈ Ω.

Let F ∈ L²_comp(X), let Im λ be large, and u = (P−z)^{−1}F in ℋ_h. Let φ be a cutoff function supported in one end beyond the first J bumps, φ = 1
near infinity. Then (−Δ−λ²−λ²b_{>J})(φu) = G ∈ L²_comp(ℝ²), hence φu = Σ_nλ^{2n}(R_f(λ)b_{>J})^nR_f(λ)G with R_f(λ) = 𝒯((ξ^♯)²−λ²)^{−1}𝒯^{−1}. On
L²_comp(ℝ²) R_f(λ) is the free resolvent: deform {ξ^♯} back into ℝ²; no zeros of (ζ)²−λ² are met, because Im (ξ+iτv(ξ))² = −2τ|ξ|k(|ξ|) ≤ 0 < Im λ²
for 0 ≤ τ ≤ 1. The function b_{>J}w' is, in ℋ and in L², the limit of the functions Σ_{J<j≤m}b_jw' ∈ L²_comp; so the terms of the series are the same
functions as in L²(ℝ²), and there the series converges, too, if sup|b_{>J}| is small. Therefore φu ∈ L², u ∈ L²(X) and u = R(z)F. By analytic
continuation R(z)F = (P−z)^{−1}F for z ∈ U_h, where the right-hand side is a meromorphic function with values in ℋ_h ⊂ L²_loc(X). Since L²_comp(X) is
dense in ℋ_h, the rank of ∮\_{z₀}R(z)dz is the algebraic multiplicity of the eigenvalue z₀ of P. Finally, |Re z−1| ≤ h and −γh ≤ Im z ≤ 0 imply h Re λ =
1+O(h) and Im λ = Im z/(2h²Re λ) ≥ −(γ/2)(1+O(h)) > −5γ/8. This proves (b).

*(5) One more bump.* Let μ_1, …, μ_{j−1} be given, b° = b_1+…+b_{j−1}, μ = μ_j, h = 1/μ, and let P^{(j)} be the operator P with b°+b_j in place of b.
Everything in (4) is true for P^{(j)}. We claim: *if μ > 1/h₀ is large enough, depending on b°, then P^{(j)}(h) has at least L/(5π) different
eigenvalues in ℋ_h with |Re z−1| < h, −γh < Im z < 0.*

For functions u = f₀^{−1/2}w(r) the equation 𝓛(λ)u = 0 reads −w''+q₀w = λ²(1+b°+b_j)w with q₀ = (f₀^{1/2})''/f₀^{1/2}, q₀ = −1/(4ϱ²) in the ends. Let
λ = μ+s with s ∈ Q := {|Re s| < ½, −κ₀ < Im s < 1}. All estimates are uniform in Q for fixed b°, and all quantities are holomorphic in s. Where b° =
b_j = 0 in the ends, the functions e_±(ϱ) = e^{±iπ/4}(πλϱ/2)^{1/2}H_0^{(1),(2)}(λϱ) = e^{±iλϱ}(1+O(1/(μϱ))) are a basis of solutions with
e_+e_−'−e_+'e_− = −2iλ. Let w₁ be the solution with w₁(0) = 0, w₁'(0) = 1. By Liouville's transformation on the bounded interval containing supp b°,
w₁ = α_+e_++α_−e_− between supp b° and supp b_j (r > 0), with α_± = ±(2iλ)^{−1}e^{±iλτ}(1+O(1/μ)), where the real number τ depends only on f₀, b°. Let
w₂ be the solution which is equal to e_+ for ϱ ≥ L+δ. By variation of constants w₂ = A_+e_++A_−e_− to the left of supp b_j, with

A_− = (iλ/2)∫b_jw₂e_+dϱ,  A_+ = 1+O(μe^{−γ₀L}),  and w₂ = (1+O(μe^{−γ₀L}))e_+ on supp b_j.

Insert cos(2μϱ) = ½(e^{−2iμϱ}+e^{2iμϱ}) and integrate the second term once by parts. With 𝖷(t) = ∫χ(y)e^{2ity}dy this gives

(8.21)  A_− = (iλδ/4)e^{−γ₀L}e^{2isL}(𝖷(δs)+O(1/μ)).

We fix δ so small that |𝖷(δs)| ≥ ½𝖷(0) for s ∈ Q. The functions w₁, w₂ are proportional if and only if α_+A_− = α_−A_+, that is

(8.22)  Φ(s)e^{2isL} = 1,  Φ(s) = −(iλδ/4)e^{−γ₀L}e^{2iλτ}(𝖷(δs)+O(1/μ)).

Φ has no zeros in Q, and for a suitable branch |log Φ(s)−log μ+γ₀L| ≤ C in Q with C independent of μ. So s ∈ Q solves (8.22) if s = 𝖲_n(s) :=
πn/L+(i/(2L))log Φ(s) for some n ∈ ℤ. Let Q' = {|Re s| ≤ ¼, |Im s+γ₀/2| ≤ γ/16} ⊂ Q. On Q' 𝖲_n(s) = πn/L−iγ₀/2+O(L^{−1}log μ), and 𝖲_n' = O(1/L) by
Cauchy's estimate. Hence for |n| ≤ L/(8π) and large μ 𝖲_n is a contraction of Q' and has a fixed point s_n ∈ Q'; s_n ≠ s_m if n ≠ m. There are at
least L/(5π) such n. For λ_n = μ+s_n let w be the odd function that is equal to w₂ for r ≥ 0. It gives a function u on X with 𝓛(λ_n)u = 0 which is a
multiple of H_0^{(1)}(λ_nϱ) near infinity in both ends. Such functions belong to ℋ_h: if φ ∈ C^∞(ℝ²) is 0 near 0 and 1 near infinity, then
φH_0^{(1)}(λ|x|) = R_f(λ)[(−Δ−λ²)(φH_0^{(1)}(λ|x|))] for Im λ > 0, and by analytic continuation for λ ∈ Ω. So z_n = h²λ_n² = (1+hs_n)² is an
eigenvalue of P^{(j)}(h) in ℋ_h. As s_n ∈ Q', |Re z_n−1| ≤ h/2+O(h²) < h, and Im z_n = 2h Im s_n(1+h Re s_n) lies between −(7γ/8)(1+h)h > −γh and 0.
This proves the claim.

*(6) The sequence.* We choose μ_1, μ_2, … one after the other. When μ_j is chosen, put h_j = 1/μ_j and take disjoint closed discs in {|Re z−1| < h_j,
−γh_j < Im z < 0}, at least L(μ_j)/(5π) of them, such that each of them contains an eigenvalue of P^{(j)}(h_j) in its interior and none on its
boundary. There is ε_j > 0 such that P(h_j), too, has an eigenvalue in each of these discs if ‖b_{>j}‖ ≤ ε_j in ℋ_{h_j}. Indeed P =
(1+b_{>j})^{−1}P^{(j)}, because b_{>j} and b_1+…+b_j have disjoint supports; so (P−z)(P^{(j)}−z)^{−1} = I+((1+b_{>j})^{−1}−1)P^{(j)}(P^{(j)}−z)^{−1}
is close to I on the boundaries of the discs, and the spectral projections of P and P^{(j)} have the same rank. By (8.19) for h = h_i, i < j, we can
choose μ_j so large that ‖b_j‖ ≤ 2^{−j}ε_i in ℋ_{h_i} for all i < j, that the conditions in (1) hold, that h_j < h₀, and that the claim in (5) holds.
Then N_{h_j}(γ) ≥ L(μ_j)/(5π) = h_j^{−1/4}/(5π) for all j. ∎

The ends of this example satisfy (A1), and by §8.9 they do not satisfy (A2). In particular they are not of type (C) in any coordinates. This is also
seen directly: in an end of type (C) the curvature −∂\_r²f/f is a real analytic function of r along each radial geodesic; here the curvature
−Δlog(1+b)/(2(1+b)), Δ = ∂\_x²+∂\_y² in the coordinates of ℝ², is 0 between the bumps, but not identically 0 near infinity. Since N_{h_j}(γ) ≥
ch_j^{−1/4} and d = 0, even the bound O(h^{−d−ε}), which holds for the ends of arXiv:1609.03550, Theorem 13, fails here if ε < ¼. (For the lower bound
only the angular mode 0 was used.)

*What the example says, and what it does not say.* (1) The Fredholm property in (b) is not uniform in h. The constants depend on h, and for h = h_j
the bumps b_1, …, b_j, up to ϱ ≈ h_j^{−1/4}, have to be treated as a part of the bounded region. So infinity is not a "black box" as in the remark on
p. 41 of arXiv:1609.03550 (see Appendix A); it contributes resonances, and this is what (A2) excludes.

(2) By (8.22) the new resonances of the angular mode 0 satisfy Im λ = −γ₀/2+(log μ_j+O(1))/(2L_j). So they lie in the strip Im λ > −γ₀/2 which is
reached already by exponential weights in ϱ (numerical tests indicate that this is not true for angular modes that are comparable with μ_j); the space
ℋ_h is needed to reach the whole counting box. The perturbation b decreases at a rate smaller than γ, and the mechanism needs this: heuristically, a
mirror at the distance L, made of a perturbation of the size e^{−cL}, has a reflection coefficient of the size e^{−cL+o(L)} and gives only resonances
with Im z ≤ −(c−o(1))h. So for perturbations which decrease faster than e^{−γϱ} together with all derivatives one expects a positive answer; this is
not proved here.

(3) The negative answer concerns the poles of the resolvent of P(h) itself. For h = h_j the resonances in (c) come from parts of the metric which are
extremely small: b_i and all its derivatives are O(h_j^∞) for i ≥ j. Without these bumps the ends would be Euclidean, and by Theorem 1 N_{h_j}(γ)
would be 0, if μ_j is chosen large enough, depending on μ_1, …, μ_{j−1}. For perturbations which are smooth, but not analytic at infinity, other
approaches have been used, for which such small changes play no role. Martinez, Ramond and Sjöstrand (arXiv:0805.1596) define, under additional
conditions, resonances ρ very close to the real axis up to errors O(|Im ρ|^∞), by approximating the potential by functions which are holomorphic in
narrow sectors. Bony, Michel and Ramond (arXiv:1912.02091) show for smooth decreasing potentials on ℝⁿ that the usual formulas for scattering
quantities in terms of resonances remain true, up to remainders, with the resonances of an operator that is equal to P in a large bounded region and
analytic at infinity. If P is a Schrödinger operator on a surface with asymptotically conic ends, K_E is as in Theorem 6, and the metric is changed
far away into one with ends of type (C) or (E), by a change which does not depend on h and keeps ∂\_rf > 0 in the ends, as in §8.3, so that K_E
remains the same, then Theorem 6 applies to the new operator.

(*Numerical illustration*, not used in the proof: checks/check_bragg.py. For A = 1.25, γ = 1, γ₀ = ¾, δ = ½ and one bump in each end with (μ,L) =
(100,15), (400,25), (1600,40) (L is larger than in (8.17) in order to see the asymptotics) the exact solutions of α_+A_− = α_−A_+ near s = 0 differ
from those of (8.22) without the error term by about 8·10^{−5}, 1.2·10^{−5}, 1.8·10^{−6}, and Im z/h lies between −0.67 and −0.64. For the plane with
one bump, μ = 20, L = 10, κ₀ = 0.6, and the angular modes 0 and 7 the eigenvalues of the discretized operator 𝒰P𝒯 agree with the resonances computed
from the differential equation up to 4·10^{−7}. The two mixed blocks in the proof of (8.19) decay at the predicted rate e^{−(γ₀−κ₀)L}, and the other
two are much smaller.)

## Appendix A. The statements of the literature that the problem refers to

* **Conjecture 6 of arXiv:1609.03550 (p. 64).** "In the notation of (3.57) and for general operators satisfying (3.50)" the implication γ < ½|𝒫_E(1)|
  ⇒ v_E(γ) = 0 holds (displayed formula there). By (3.57) and (3.55) there, v_E(γ) = lim_{h→0}h^{δ_E}N([E−h,E+h]−ih[0,γ]) with δ_E = (dim_H K_E−1)/2;
  so δ_E is our d, and v_E(γ) = 0 is the assertion h^dN_h(γ) → 0 of Theorem 1. Here (3.50): P(h) = −h²Δ_g+V (3.20) has a compact hyperbolic trapped
  set K_E (Definition 4) and M is a manifold for which an effective meromorphic continuation of (P(h)−z)^{−1} is available, with reference to §2.6
  (complex scaling) and §3.1 (even asymptotically hyperbolic manifolds, Vasy's method). The operators (3.20) are introduced there (p. 45) "on
  Riemannian manifolds (M,g) where M is isometric to (ℝⁿ,g₀) outside of a compact set", g₀ Euclidean, with the remark that more general classes can be
  considered, and that asymptotically hyperbolic manifolds are discussed too. For these manifolds Conjecture 6 is not affected by Propositions 7 and 8.
  The word is introduced in §2.6 there (p. 32): one wants "a differential operator whose eigenvalues would be given by resonances" and which has
  "suitable Fredholm properties"; §3.1 (p. 38) repeats it in the form "resonances are identified with eigenvalues of non-self-adjoint Fredholm
  operators". The same page remarks that "complex scaling method is possible in the case of manifolds with cusps"; these are not treated in this text.
  On p. 41 earlier constructions of the continuation, which "relied on analytic Fredholm theory (2.17) and did not provide an effective continuation
  in the sense §2.6", are contrasted with Vasy's method, by which "we can now concentrate on the interaction region where interesting dynamical
  phenomena occur and treat infinity as a black box, almost in the same way as complex scaling allowed us in the Euclidean case". Conditions (A1) and
  (A2) of §8.9 say in which sense infinity is a black box in this text.
* **Theorem 3 of [Vac23] (p. 7).** F is an open hyperbolic map with compact, totally disconnected trapped set 𝒯, M_h(z) are open quantum hyperbolic
  maps associated with F, holomorphic in z ∈ ]−R,R[+i]−R,R[, uniformly bounded, with M_h(z)(1−Op(a)) = O(h^L) for some L > 0 and some a ∈ C_c^∞, a = 1
  near 𝒯. *Amplitude hypothesis*: near 𝒯 the amplitude is exp(−Im z t_ret)+O(h^{1−})\_{S_{0+}} with a smooth positive function t_ret (p. 7 has exp(−i
  Im z t_ret) in the display and exp(−iz t_ret) in the two places after it; the amplitude is nonnegative by definition, and the later sections use
  exp(−Im z t_ret), for instance (6.1)). Conclusion: for ε, γ > 0 and 0 < R' < R the number of zeros of det(1−M_h(z)) in {|Re z| < R', −γ ≤ Im z ≤ 0}
  is ≤ Ch^{−d_H+max(p(γ+ε)−ε,0)}, where 2d_H = dim_H 𝒯 and p(β) = −P(−φ_u+2βt_ret)/(6λ_max), P the topological pressure for F.
* **Theorem 4 of [Vac23] (pp. 7–8).** V ∈ C_c^∞(ℝ²), E₀ > 0, P_h = −h²Δ+V−E₀, dp ≠ 0 on p^{−1}(0), K₀ hyperbolic *and topologically one-dimensional*;
  then the number of resonances of P_h/h in {|Re z| < R, −γ ≤ Im z ≤ 0} is ≤ C h^{−d_H+σ(γ)−ε}, where dim_H K₀ = 2d_H+1, σ(γ) > 0 for γ < γ_cl/2 and
  σ(γ) = 0 for γ ≥ γ_cl/2.
* **[NSZ11].** §2.1: n-dimensional X = X_R⊔⊔\_j(ℝⁿ∖B(0,R)), P(h) elliptic, self-adjoint, of order 2, with coefficients that extend holomorphically to
  a conic complex neighbourhood near infinity (2.2), and P → ξ²−1 there (2.3); the assumptions are written out for X = ℝⁿ, and for manifolds the
  reader is referred to arXiv:0706.3242, §3.2, and arXiv:math/0506307, (1.5)–(1.6) (see Appendix B). Proposition 2.1: under these assumptions and
  hyperbolicity of the flow on K₀, a Poincaré section satisfying (2.7)–(2.11) exists if and only if K₀ is topologically one-dimensional (quoted there
  from Bowen and Walters; the part which we need is proved in Lemma 2.2). Theorem 1: for z ∈ [−δ,δ]+i[−M₀h log(1/h),M₀h log(1/h)] the resonances are
  the zeros, with multiplicity (1.8), of det(I−M(z,h)), where M(z,h) is a holomorphic family of matrices of rank ≍ h^{1−n}, M(z,h) =
  Π_h𝓜(z,h)Π_h+O(h^L), 𝓜 quantizes the Poincaré map, and L is arbitrary. Theorem 2: the precise version, (5.43) E_{−+}(z) = −I+M̃(z)+O(h^{c'M}).

Comparison with the notation of this text: P(·) of [Vac23] is Pr(·); z of [Vac23] is ζ; γ_cl = |𝒫(1)|; the sign conventions agree (Im ζ < 0 gives
growth). (In Theorem 4 of [Vac23] the operator is not divided by E₀, so γ_cl = |𝒫_{E₀}(1)| there. On p. 2 there γ_cl is said to be equal to −P(−φ_u),
P being the pressure for the billiard map; this is true if the return time is cohomologous to 1, but not in general. By (1.1) on the same page γ_cl is
a rate for the flow, and on p. 70 it is the root of s ↦ P(−φ_u+s t_ret); these two descriptions agree with |𝒫(1)|.)

## Appendix B. The construction of [NSZ11] on manifolds with several ends

[NSZ11] states its results for X = X_R⊔⊔\_j(ℝⁿ∖B(0,R)) (§2.1 there), but writes §§3–5 for X = ℝⁿ. The general case is used here in Theorem 1, and
again in §8 for the operator P₂. We went through §§2.3–5.4 of [NSZ11]. The table lists the places where more of X enters than a neighbourhood of K̂_δ
in T^∗X. The source from which [NSZ11] takes most of these steps, arXiv:0706.3242, is written for manifolds with several ends, X =
X₀⊔(ℝⁿ∖B(0,R₀))⊔···⊔(ℝⁿ∖B(0,R₀)) (§3.1 there). Part (c) also makes two steps of [NSZ11] precise which do not depend on the number of ends; the second
one (propagation time and cutoff for data near K̂_δ, at the end of (c)) concerns X = ℝⁿ with a metric that is Euclidean near infinity, too, and so do
the proof of (5.37) of [NSZ11] in part (a), the remark on (3.33) there in part (b), and part (d), which supplies arguments that are not written out
there in the generality needed here. In this appendix n = 2; B_s ⊂ X denotes the union of the compact part and of the sets {|x| < s} in the ends; C_D
is a constant with hζ ∈ D(0,C_Dh) for all ζ ∈ Ω; the letters A, B, C, F, N, R₁, S, T, U, V, W, a, b, c, c₀, c₁, f, m, r, s, t₁, u, v, w, κ have a
local meaning.

| place in [NSZ11] | what is used | on X |
|---|---|---|
| §§3.1, 3.2, 3.5 | pseudodifferential operators on L²(X), the spaces H^k_h, wave front sets, the operators e^{±G^w/h} with G = Mh log(1/h)G₀, G₀ ∈ C_c^∞(T^∗X) | arXiv:0706.3242, §§3.1, 6.1, and arXiv:math/0506307, §3.1. (On X the symbol of an operator is defined modulo O(h) only. This suffices, because the terms of P_G which matter have the size h log(1/h).) |
| §§3.3, 4, 5.1, 5.2 | Fourier integral operators and constructions near K̂_δ; the propagator e^{−itP/h} for bounded times, on states whose wave front set is in a compact set | no change (for some details see (d)), if each section Σ_j lies over one coordinate chart of X; the sections are taken so small (§3.1). Along the flow U_k is extended by e^{−itP/h}U_ke^{it(hD_{x₂})/h}; for the propagator see arXiv:0706.3242, §4.2. (Lemma 5.4 there is written for the exponential of P_θ, by the convention (5.1). It is needed only for orbits which stay over B_R, where P_θ = P; for its use after (5.36) see (c).) |
| §3.4 | complex scaling | in each end separately, arXiv:0706.3242, §3.4; see (b) |
| Lemma 4.1 | orbits far out escape | (B.1) below |
| (3.28), Lemma 5.3 | the escape function G₀ with (5.10) | arXiv:0706.3242, Lemma 6.1, for (3.28); a direct proof is given in (a) |
| §5.3, text after (5.22) | the Grushin operator is Fredholm of index 0 | see (b) |
| §5.3.2, text after (5.33) | P_θ−z−iψ̃ is invertible, where ψ̃ ≥ 0 is a cutoff to small \|p\| | its symbol is elliptic: \|p_θ\| ≥ ⟨ξ⟩²/C outside a neighbourhood of p^{−1}(0), by (2.3) and (2.4) there, in each end |
| (3.30), (3.31), (5.11), (5.34)–(5.36) and the text after (5.36) | states which are microlocalized away from K̂_δ are damped | see (c) |
| §5.4, (5.44) | linear algebra; comparison of the multiplicity of a resonance with the order of the zero of det E_{−+} | see (b) |

**(a) The escape function.** Let δ > 0 be small and let R₀ be so large that K̂_δ ⊂ T^∗B_{R₀} and, in every end, H_p²|x|² ≥ 4 where |x| ≥ R₀ and |p| ≤
2δ. (As |x| → ∞ the left-hand side tends to 8(1+p), uniformly for |p| ≤ 2δ; the proof is the one in the remark after Theorem 1.) Then:

(B.1) if an orbit in {|p| ≤ 2δ} is at the time t₁ at a point with |x| ≥ R₀ and H_p|x|² ≥ 0, then |x| increases for t ≥ t₁ and tends to ∞; the same
holds for t ≤ t₁ and t → −∞ if H_p|x|² ≤ 0 at this point.

> **Lemma B.1.** Let V ⊂ T^∗B_{R₀} be a neighbourhood of K̂_δ, R₁ ≥ R₀ and δ₀ > 0. There is G ∈ C_c^∞(T^∗X;ℝ), G = 0 near K̂_δ, with H_pG ≥ 0 on
> T^∗B_{R₁}, H_pG ≥ 1 on T^∗B_{R₁}∩p^{−1}([−δ,δ])∖V, and H_pG ≥ −δ₀ on T^∗X.

*Proof.* (This is the construction of arXiv:math/0506307, §4.2, for nontrapping flows, adapted to orbits that escape in one direction of time only.)
Let ρ be a point of the compact set 𝒞 = T^∗B̄_{R₁}∩p^{−1}([−δ,δ])∖V, V being open. The orbit of ρ is unbounded, so by (B.1) it tends to infinity for t
→ +∞ or for t → −∞; put σ = 1 in the first case and σ = −1 in the second one. There is T_ρ > 0 such that at the time σT_ρ the orbit is at a point with
|x| > R₁+1, σH_p|x|² > 0; by (B.1) it stays over {|x| > R₁+1} from then on (for the times σt, t ≥ T_ρ). Let N be a small disc of codimension one
through ρ, transversal to H_p. If N and t₀ > 0 are small, the following holds: |x| < R₁+1, |p| ≤ 2δ on N; N̄∩K̂_δ = ∅; for ν ∈ N the points Φ^{σt}(ν),
t ≥ T_ρ, lie over {|x| > R₁+1}; and the map (t,ν) ↦ Φ^{σt}(ν) is injective on (−t₀,∞)×N. For the last property suppose that Φ^{σt}(ν) = Φ^{σt'}(ν'), t >
t'. Then ν' = Φ^{σ(t−t')}(ν). The case t−t' ≥ T_ρ is excluded because |x| < R₁+1 at ν'; the case t−t' < 2t₀ is excluded by transversality; and if it
happened for t−t' ∈ [2t₀,T_ρ] and arbitrarily small N, then ρ would be a periodic point. N, t₀ and T_ρ are fixed now. Let φ ∈ C_c^∞(N;[0,1]), φ = 1
near ρ, let S > 0, and let χ ∈ C_c^∞((−t₀,T_ρ+S);[0,1]) satisfy χ' = 1 near 0, χ' ≥ 0 on (−t₀,T_ρ], χ' ≥ −2/S on [T_ρ,T_ρ+S), where χ does not depend
on S for t ≤ T_ρ. Define G_ρ(Φ^{σt}(ν)) = σφ(ν)χ(t), and G_ρ = 0 elsewhere. Then G_ρ ∈ C_c^∞(T^∗X) and H_pG_ρ = φ(ν)χ'(t) at the point Φ^{σt}(ν). So
H_pG_ρ ≥ 0 on T^∗B_{R₁+1}, H_pG_ρ ≥ −2/S everywhere, and H_pG_ρ = 1 in a neighbourhood 𝒪_ρ of ρ which does not depend on S. As K̂_δ is invariant, supp
G_ρ∩K̂_δ = ∅. Cover 𝒞 by 𝒪_{ρ₁},…,𝒪_{ρ_m}; here m does not depend on S. G = ΣG_{ρ_i} has the required properties if S ≥ 2m/δ₀. ∎

*Flow boxes.* Let G₂ be the function of Lemma B.1 with R₁ = 3R and the neighbourhood V₀ of §4.1 in the role of V; R and δ₀ are chosen in (c). In the
coordinates κ̃_j let Ω_j'' = {(x₁,ξ₁,ξ₂) ∈ 𝒪_j'', |x₂| < 2ε_∗}, let φ_j ∈ C_c^∞(𝒪_j'';[0,1]) be 1 on the transversal projection of Ω_j', and let α ∈
C_c^∞((−2ε_∗,2ε_∗)), α(x₂) = −x₂ for |x₂| ≤ 3ε_∗/2, α' ≥ −1, α(x₂) between −x₂ and 0. Put G₀ = G₂∘𝖳, where 𝖳(x₁,x₂,ξ₁,ξ₂) = (x₁,x₂+φ_jα(x₂),ξ₁,ξ₂) in
Ω_j'' and 𝖳 = id elsewhere. As H_p = ∂\_{x₂} in these coordinates, H_pG₀ = (1+φ_jα')(H_pG₂)∘𝖳 in Ω_j'', with 1+φ_jα' ≥ 0 and = 0 in Ω_j'. So G₀ has
the properties (5.10) of [NSZ11], that is, all properties which are used in §4. Moreover G₀ = 0 near K̂_δ, because G₂ has this property and the
continuous map 𝖳 sends K̂_δ into itself. Also (5.37) of [NSZ11] holds for G₀, with t₃ = 2ε_∗. (Besides (5.10) it needs that the neighbourhoods of K̂_δ
in [NSZ11] be thin and the flow boxes narrower than the parts of length 2ε cut off from the tubes there; with our flow boxes Ω_j'' we prove it
directly.) There ρ ∈ V₁, p(ρ) = z ∈ [−δ,δ], is a point between two successive sections, outside their flow boxes, and ρ₊ is the point where its orbit
meets the second one. For (c) we need more: let ρ be any point of V₁ with p(ρ) = z ∈ [−δ,δ], let t₊ be the first time larger than 2ε_∗ at which its
orbit meets a section, let Σ_j be this section, and suppose that ρ₊ = Φ^{t₊}(ρ) ∈ Σ_j(z)∖κ_{j,z}(S_j'). As 𝖳(ρ₊) = ρ₊, we have G₀(ρ₊)−G₀(ρ) =
G₂(ρ₊)−G₂(𝖳ρ), and 𝖳ρ is a point of the same orbit which lies before ρ₊, by a flow time of more than 2ε_∗. (If 𝖳ρ ≠ ρ, then ρ and 𝖳ρ lie in the flow
box of a section which the orbit meets at a flow distance less than 2ε_∗ from ρ, provided that V₁ is thin; and the return times are at least 20ε_∗.)
If V₀ is thin, the points Φ^{−s}(ρ₊), 0 ≤ s ≤ 2ε_∗, are not in V₀, because K̂_δ is invariant and κ_{j,z}(S_j') is a neighbourhood of K̂_δ∩Σ_j(z) in
Σ_j(z). So H_pG₂ ≥ 1 there, and the difference is at least 2ε_∗. (Lemma 5.3 there contains one more property: in Ω_j' the function G₀∘κ̃_j can be
chosen independent of ξ₂. It is "not strictly necessary", as is said there after the lemma. For |z| ≤ C_Dh it is not needed at all: as G₀∘κ̃_j does
not depend on x₂ in Ω_j', we have G₀∘κ̃_j = g_j⁰+ξ₂r_j there, and ξ₂ acts as the number z = O(h) on K_j(z)v; so (5.5) of [NSZ11] holds up to a factor
1+O(h log(1/h)).)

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

**(c) Damping away from the trapped set.** In §5.3.2 of [NSZ11] the equation (i/h)(P_θ−z)u = ṽ is solved up to a small error for data ṽ which are
microlocalized away from K̂_δ, by means of e^{−it(P_θ−z)/h}, 0 ≤ t ≤ T, T = t_max+5ε_∗; see (5.34)–(5.36) there. (T is defined in (4.39); after (5.35)
t_max+ε is printed.) This exponential is only formal in general: if the metric is not exactly Euclidean near |x| = R, Im p_θ may take positive values
there, which grow like |ξ|², and then −iP_θ/h need not generate a semigroup on L²(X). One has to cut off in energy, as in §6 of arXiv:0706.3242. We
give the argument for all these data at the same time.

*Choices.* The sections, the flow boxes and the neighbourhoods V₁' ⋐ V₁ of K̂_δ of [NSZ11] (text before (5.11) there) are fixed. As K̂_δ is compact
and invariant, V₀ can be taken so thin that Φ^{−s}(V₀) ⊂ V₁' for 0 ≤ s ≤ T. So if |p(ρ)| ≤ δ and ρ ∉ V₁', the segment {Φ^tρ : 0 ≤ t ≤ T} does not meet
V₀. It stays in a flow box Ω_j'' for the time 4ε_∗ at most, and then it needs more than the time ε_∗ to reach a flow box again, if ε_∗ was taken small
enough, because the discs Σ_j are disjoint and transversal to H_p. As T > 5ε_∗, it spends at least the time t₁ = ε_∗ outside 𝒲 = V₀∪∪\_jΩ_j''. Let R ≥
R₀ be so large that (b) and the estimates (3.14)–(3.16) of [NSZ11] apply, that the closures of V₁ and 𝒲 lie over B_{R/2}, and that no orbit in {|p| ≤
δ} moves by more than R/4 in an end during the time T. By these estimates there is a constant 𝖢 ≥ 1, independent of h and M₁, such that for small h,
on {|p| ≤ δ},

Im p_θ = 0 for |x| ≤ R,  Im p_θ ≤ 𝖢θ for R ≤ |x| ≤ 2R,  Im p_θ ≤ −θ/𝖢 for |x| ≥ 2R.

Put δ₀ = 1/(4𝖢²) in (a), M₁ = M/(2𝖢), θ = M₁h log(1/h) and m = M·H_pG₀−Im p_θ/(h log(1/h)). On {|p| ≤ δ} m is bounded together with its derivatives,
uniformly in h, and

(B.3)  m ≥ 0 on {|p| ≤ δ},  m ≥ c₀M on {|p| ≤ δ}∖𝒲,  c₀ = 1/(4𝖢²).

Indeed, by (5.10) of [NSZ11] m = M·H_pG₀ ≥ 0 for |x| ≤ R, and ≥ M outside 𝒲; for R ≤ |x| ≤ 2R we have H_pG₀ ≥ 1, so m ≥ M−𝖢M₁ = M/2; for |x| ≥ 2R we
have H_pG₀ ≥ −δ₀, so m ≥ M₁/𝖢−δ₀M = M/(4𝖢²). (This is (3.30) of [NSZ11] and (6.4) of arXiv:0706.3242 for the function G₀.)

*The propagator.* Let P_{θ,G} = e^{−G^w/h}P_θe^{G^w/h}, G = Mh log(1/h)G₀. Let χ_δ ∈ S(T^∗X;[0,1]), χ_δ = 1 on {|p| ≤ δ/3}, χ_δ = 0 outside {|p| ≤
δ/2}. P̃ = χ_δ^wP_{θ,G}χ_δ^w is a bounded operator on L²(X); let U(t) = e^{−itP̃/h}. By (6.3) of arXiv:0706.3242 the operator (P̃−P̃^∗)/(2i) has the
symbol −h log(1/h)·χ_δ²m+O(h). So by (B.3) and the sharp Gårding inequality it is ≤ Ch, and ‖U(t)‖ ≤ e^{Ct} for t ≥ 0. Moreover Proposition 6.2, i)
there applies; its proof uses only this inequality and the fact that P̃−χ_δ^wPχ_δ^w has a symbol which is O(h log(1/h)) with all derivatives. It is
stated there for one time t; we need it in the uniform form in which it is used in the proof of Lemma 6.4 there:

(B.4) U(t)ψ^w = ψ₁^wU(t)ψ^w+O(h^∞), uniformly for t in an interval I ⊂ [0,T], if ψ, ψ₁ ∈ S(T^∗X) are supported in {|p| ≤ δ/4} and there is r' > 0 such
that ψ₁ = 1 at all points whose distance from ∪\_{t∈I}Φ^t(supp ψ) is at most r'.

*Decay.* Let ψ₀ ∈ S(T^∗X), supp ψ₀ ⊂ {|p| ≤ δ/5}∖V₁'. Then

(B.5)  ‖U(T)ψ₀^w‖ ≤ C_Mh^{c₁M},  c₁ = c₀t₁/2.

By (B.3) ∫₀^Tm(Φ^tρ)dt ≥ c₀t₁M for all ρ with |p(ρ)| ≤ δ, ρ ∉ V₁'; if |x(ρ)| ≥ R, then the segment lies over {|x| ≥ 3R/4}, so outside 𝒲, and m ≥ c₀M
on all of it. Hence we can write ψ₀ as a finite sum of symbols ψ, one of them supported over {|x| ≥ R}, the others with small compact supports, divide
[0,T] into short intervals I, and choose r > 0 such that Σ_I|I|m_I ≥ c₀t₁M/2 for each ψ, where m_I ≥ 0 is the infimum of m on the set of points of
{|p| ≤ δ/4} whose distance from ∪\_{t∈I}Φ^t(supp ψ) is at most r. (m/M is Lipschitz continuous with a constant that depends neither on M nor on h, so
these choices do not depend on M and h.) For v ∈ L²(X) let f(t) = ‖U(t)ψ^wv‖². For t ∈ I we take in (B.4) a symbol ψ₁ supported in this set and obtain
from the sharp Gårding inequality

f'(t) = (2/h)⟨(2i)^{−1}(P̃−P̃^∗)ψ₁^wU(t)ψ^wv,ψ₁^wU(t)ψ^wv⟩+O(h^∞)‖v‖² ≤ (−2m_I log(1/h)+C_M)f(t)+O(h^∞)‖v‖².

By Gronwall's lemma f(T) ≤ C_Mh^{c₀t₁M}‖v‖², which gives (B.5).

*The inhomogeneous problem.* Take the energy cutoff ψ_δ of [NSZ11, §5.3.2] with support in {|p| ≤ δ/6}, ψ_δ = 1 for |p| ≤ δ/12, and ψ_{V₁} ∈
C_c^∞(V₁), ψ_{V₁} = 1 near V̄₁'. Let v ∈ H_G and ṽ = (1−ψ_{V₁}^w)ψ_δ^wv; up to O(h^∞) this is the sum of the two components (1−ψ_R)ψ_δ^wv and
(1−ψ_{V₁}^w)ψ_Rψ_δ^wv there. Let w = e^{−G^w/h}ṽ and

u = e^{G^w/h}∫₀^Te^{itz/h}U(t)w dt,  |z| ≤ C_Dh.

As e^{−G^w/h}(1−ψ_{V₁}^w)ψ_δ^we^{G^w/h} is a bounded pseudodifferential operator whose symbol is O(h^∞) away from supp((1−ψ_{V₁})ψ_δ), we have w =
ψ₀^ww+O(h^∞)‖v‖\_{H_G} with some ψ₀ as in (B.5). Since (i/h)(P̃−z)e^{itz/h}U(t) = −∂\_t(e^{itz/h}U(t)),

(i/h)(P_θ−z)u = ṽ−e^{iTz/h}e^{G^w/h}U(T)w+e^{G^w/h}(i/h)∫₀^Te^{itz/h}(P_{θ,G}−P̃)U(t)w dt.

By (B.5) the norm of the second term in H_G is O(h^{c₁M})‖v‖\_{H_G}. The third term is O(h^∞)‖v‖\_{H_G}, because χ_δ = 1 on {|p| ≤ δ/3} and by (B.4)
U(t)w is microlocalized in {|p| ≤ δ/4} up to an error O(h^∞) in L²(X). (The error is also O(h^∞) in H²_h, by interpolation: w is in the range of an
operator with the cutoff ψ_δ, U(t)w−w is in the range of χ_δ^w, so for every N their norms in H^N_h are bounded by powers of 1/h.) For the same reason
‖u‖ ≤ C‖v‖\_{H_G} in H_G and in the space H²_G of [NSZ11]. This is what is needed in [NSZ11] for these data. The component (1−ψ_δ^w)v is treated there
by ellipticity (the cutoff ψ̃ of the table has to be 1 near p = 0 and supported in {|p| < δ/12}, where ψ_δ = 1). 

*Data near K̂_δ.* For the remaining component ψ_{V₁}^wψ_δ^wv only e^{−itP/h} is needed, because P_θ = P over B_R and the orbits which start in V₁ stay
over B_R during the time 2T. One detail of [NSZ11] has to be corrected here, also for X = ℝⁿ. There u = χ_b^kE(z)ṽ with the same time T = t_max+5ε_∗
for all these data, see (4.39), (4.40), and for data near Σ_k the cutoff χ_b^k is replaced by χ_b^k+Σ_{l∈J_−(k)}χ_b^l, where J_−(k) is the set of all
l for which orbits of K pass from Σ_l directly to Σ_k. But an orbit may come back to the support of the cutoff before the time T, for instance near an
orbit of period 2 of F, and then the formula for (i/h)(P−z)u there is not complete. In the second case the cutoff does not even decrease where the
orbit arrives at the next section Σ_j, if j ∈ J_−(k), because then it contains χ_b^j. (Data at a flow distance between ε_∗ and 2ε_∗ from Σ_k are in
neither of the two cases.)

So the time and the cutoff have to be chosen for each small piece of the data. By a finite partition of unity we may suppose that ṽ is microlocalized
in a small neighbourhood of a point ρ ∈ V₁ with |p(ρ)| ≤ δ/6, because ψ_δ is supported in {|p| ≤ δ/6}. Let t₊ be the first time larger than 2ε_∗ at
which the orbit of ρ meets a section, Σ_j this section, ρ₊ = Φ^{t₊}(ρ), and T₊ = t₊+5ε_∗ < 2T. The orbit of ρ does not return to ρ up to the time T₊.
For if it is periodic, it meets at least two sections in each period, because (2.10) there excludes direct returns to the same section. The last
meeting before t₊ takes place at a time ≤ 2ε_∗, and the next one after t₊ at the time t₊+20ε_∗ or later, because the return times are at least 20ε_∗.
So the period is at least t₊+18ε_∗. Hence there is a function χ ∈ C_c^∞(T^∗X) which on the orbits of the points of this neighbourhood, 0 ≤ t ≤ T₊, is
1 before the flow box of Σ_j, 1−χ_b^j in this flow box, and 0 after it. Put

ũ = ∫₀^{T₊}e^{−it(P−z)/h}ṽ dt,  u₁ = χ^wũ,  w = R_+^j(z)ũ,

where the operators R_±^j(z) are taken without the projectors Π_j. Then

(B.6)  (i/h)(P−z)u₁ = χ^wṽ−χ^we^{−iT₊(P−z)/h}ṽ+[(i/h)P,χ^w]ũ = ṽ−R_−^j(z)w+O(h^∞)‖ṽ‖.

Indeed χ = 1 near ρ and χ = 0 near Φ^{T₊}(ρ), and where ũ is microlocalized the commutator is negligible except in the flow box of Σ_j; there [P,χ^w]
≡ −[P,χ_b^j] and ũ ≡ K_j(z)w. In (B.6) w can be replaced by Π_jw with an error O(h^{cM})‖ṽ‖\_{H_G}, c > 0 independent of M: if ρ₊ ∈ κ_{j,p(ρ)}(S_j'),
then Π_jw = w+O(h^∞)‖ṽ‖ by Lemma 5.6 there; otherwise w and Π_jw are O(h^{cM})‖ṽ‖\_{H_G} by Lemma 5.4 there, because G₀(ρ₊)−G₀(ρ) ≥ 2ε_∗ by (5.37)
there, as proved in (a). Moreover R_+^l(z)u₁ = O(h^∞)‖ṽ‖ for every section Σ_l which the orbit of ρ does not meet at a time in [−2ε_∗,2ε_∗]; for l = j
the reason is that χ = 1−χ_b^j = 0 near supp H_pχ_f^j. If it meets a section Σ_k at such a time (there is at most one), then R_+^k(z)u₁ need not
vanish. It is bounded by C‖ṽ‖\_{H_G}, see (ii) under *The weights along the flow* in (d), and it is removed by Proposition 5.7 there, as in [NSZ11].

**(d) Details near K̂_δ.** The following arguments are left to the reader in [NSZ11], or are given there under assumptions which are not satisfied
here: the evolution equation and the normal form in §3.3 there for symbols with an expansion in powers of h, (4.8) for cutoffs which depend on x_n
only, (5.7) and (5.8) for weights which do not depend on x_n and ξ_n near the sections (Proposition 5.2 there, which uses an expansion of G₀ in powers
of h, (5.2)). The proof of (5.28) there does not consider the boundary of S_k, and the last step in the proof of Lemma 3.2 there is replaced. These
arguments do not depend on the ends, and they are given for |z| ≤ C_Dh. Let J_−(j) be the set of all k for which orbits of K pass from Σ_k to Σ_j
without meeting another section in between. D_jk ⊂ Σ_k and A_jk = F(D_jk) ⊂ Σ_j are the departure and arrival sets for this passage, small
neighbourhoods of {ρ ∈ 𝒯∩Σ_k : F(ρ) ∈ Σ_j} and of its image ([NSZ11, §2.3.1]); D_j = ∪\_lD_{lj}, A_j = ∪\_kA_jk. For the set D of §3.1 we take the
union of all D_jk; so 𝒱̄ ⊂ ∪D_jk and F(𝒱̄) ⊂ ∪A_jk. F, these sets and the functions below depend smoothly on the energy p ∈ [−δ,δ], which is not
indicated. Points near Σ_j are written as Φ^{x₂}(ρ'), ρ' ∈ Σ_j. In this part the numbers (4.x), (5.x) refer to [NSZ11], unless "above" is added.

*Symbols without an expansion in powers of h.* In the second part of Theorem 1 the coefficients of P are only a_α⁰(x)+O(h). As p does not depend on h,
near K̂_δ we have P = Op(p)+hOp(p₁) with p₁ bounded in S(1), uniformly in h. Everything that is used from §3.3 of [NSZ11] holds for such operators,
with the same proofs: the coefficients of the transport equations depend on h, but they are bounded in S(1), and so are the solutions. Egorov's
theorem for e^{−itP/h} [Q4] and the propagation of singularities [Q6] hold as well: their proofs use only that P = Op(p)+hOp(p₁) with p independent of
h and p₁ bounded in the symbol class of p, and the second term enters like Im z = O(h). For the operators scaled by a fixed angle the propagation of
singularities [Q6] (not Egorov's theorem) holds in the same way, with p_ω in place of p: in D.2, because a_α = a_α⁰+O(h) also on the complex set (2.2)
of [NSZ11]; in §8.4 by the formula (8.6a). In particular, let U be a microlocally unitary FIO which quantizes κ̃_k. Then B = U^∗PU ≡ hD_{x₂}+hOp(b), b
∈ S(1), and BA ≡ AhD_{x₂} has an elliptic solution A = Op(a), a ∈ S(1), obtained from the equations −i∂\_{x₂}a+ba = … along x₂. Since B is
self-adjoint, A^∗A commutes with hD_{x₂} up to O(h^∞), and U_k = UA(A^∗A)^{−1/2} is microlocally unitary and satisfies U_k^∗PU_k ≡ hD_{x₂}.

*Cutoffs.* Functions χ_f^j, χ_b^j with the properties (4.12), (4.23)–(4.25) of [NSZ11] exist. For fixed k the compact sets {ρ ∈ 𝒯∩Σ_k : F(ρ) ∈ Σ_j}
are disjoint for different j, and for fixed j their images are disjoint for different k. So, if the D_jk are small, there are d_jk ∈ C_c^∞(Σ_k;[0,1]),
d_jk = 1 near D̄_jk, with supports in small neighbourhoods of D̄_jk, such that F is defined near supp d_jk, the supports of the d_jk with the same k
are disjoint, and so are the sets F(supp d_jk) with the same j. Let 𝒰_j ⋐ Σ_j be a neighbourhood of all the sets supp d_{lj} and F(supp d_jk), hence
of D̄_j∪Ā_j. It can be taken in a small neighbourhood of 𝒯∩Σ_j, so there are a_jk ∈ C_c^∞(Σ_j;[0,1]), k ∈ J_−(j), with supports in small
neighbourhoods of Ā_jk, such that a_jk = 1 near Ā_jk and Σ_ka_jk = 1 on 𝒰_j. Let s_b, s_f ∈ C^∞(ℝ;[0,1]) be 0 on (−∞,−ε_∗/2] and 1 on [ε_∗/2,∞), with
s_b = 1 near supp s_f. For ρ' ∈ 𝒰_j and |x₂| ≤ 2ε_∗ put

(B.7)  χ_f^j = s_f(x₂) (only for |x₂| ≤ 3ε_∗/2),  χ_b^j = s_b(x₂),  χ_b^k = a_jk(ρ')(1−s_b(x₂)) for k ∈ J_−(j).

On the orbit of a point ρ ∈ supp d_jk ⊂ Σ_k let χ_b^k = d_jk(ρ) from the time 3ε_∗ after Σ_k until the time 3ε_∗ before Σ_j. In the remaining
intervals of length ε_∗ take smooth convex combinations: χ_b^k passes from 1 to Σ_jd_jk after Σ_k, and from d_jk∘F^{−1} to a_jk before Σ_j. χ_f^j
is needed for |x₂| ≤ 3ε_∗/2 only, where the cutoff in K_j(z) is supported; between 3ε_∗/2 and 7ε_∗/4 let χ_f^j return to 0. At last multiply by
cutoffs in p and in the transversal directions which are 1 over the sets considered, those of χ_b^j being 1 near the support of that of χ_f^j. Since k
∉ J_−(k), by (2.10) of [NSZ11], no function is defined twice. By (B.7) the sum of all χ_b^k is 1 for ρ' ∈ 𝒰_j, |x₂| ≤ 2ε_∗, also over D_j∖A_j and
A_j∖D_j, and it is 1 along the tubes over the sets D_jk. This gives (4.24) and (4.25); (4.12) and (4.23) are clear. χ_f^j is a full step along the
flow over 𝒰_j, and 𝒰_j contains the part of 𝒱̄∪F(𝒱̄) which lies in Σ_j. (Just before Σ_j the support of χ_b^k also contains points over D_j∖A_j; this
is necessary for (4.25).)

*The identity (4.8).* It holds for each of these cutoffs and for complex z. In the coordinates κ̃_j let χ be a pseudodifferential operator whose
symbol, for |x₂| ≤ 3ε_∗/2, is 0 before and 1 after the step, up to O(h^∞), near the set considered; let 𝖪(z)v = e^{ix₂z/h}v(x₁), so that
(hD_{x₂}−z)𝖪(z)v = 0; and let ϱ ∈ C_c^∞((−3ε_∗/2,3ε_∗/2)) be a function of x₂ with ϱ = 1 near the step. Then

⟨(i/h)[hD_{x₂},χ]𝖪(z)v,ϱ𝖪(z̄)w⟩ = (i/h)⟨χ𝖪(z)v,[hD_{x₂},ϱ]𝖪(z̄)w⟩ = −⟨χ𝖪(z)v,ϱ'𝖪(z̄)w⟩ = −∫\_{x₂>0}ϱ'(x₂)dx₂·⟨v,w⟩+O(h^∞) = ⟨v,w⟩+O(h^∞).

*Other sections.* Let v be microlocalized in D_k. For ρ ∈ 𝒯 the segment {Φ^tρ : 3ε_∗ ≤ t ≤ t_ret(ρ)−3ε_∗} has a positive distance from all closed flow
boxes, see the proof of Lemma 4.1 above. So the same holds for ρ ∈ D̄_jk if the D_jk are small, and the orbits that leave Σ_k in D_jk come close to no
other section before they meet Σ_j. Near supp H_pχ_f^j we have s_b = 1, hence χ_b^k = 0 if k ∈ J_−(j), by (B.7). So R_+^j(z)χ_b^kK_k^+(z)v ≡ 0 for all
j ≠ k. This is needed in (4.35), for the second equation of (4.22).

*Weights.* The extension of g_j⁰ to T^∗ℝ in (5.12) is chosen such that g_j⁰ = G₀∘κ̃_j(·,0;·,0) on the projection of Ω_j' to the variables (x₁,ξ₁), and
the cutoff in K_j(z) is supported in Ω_j'. Let 𝓛 be the set of all operators A: v ↦ BU_j(e^{iζx₂}v), where B is a bounded pseudodifferential operator
with compact support in Ω_j', and let A ∈ 𝓛. By (a) G₀∘κ̃_j = g_j⁰+ξ₂r_j in Ω_j', and hD_{x₂} acts on e^{iζx₂}v as multiplication by hζ = O(h). So
Op(G₀)A−AOp(g_j⁰) ∈ h𝓛, up to O(h^∞). Hence W_s = e^{−sG/h}Ae^{sg_j/h} satisfies ∂\_sW_s = −hΛ_he^{−sG/h}A'e^{sg_j/h}+O(h^∞), Λ_h = M log(1/h), with
A' ∈ 𝓛. All these operators are O(h^{−C_M}), so by iteration W₁ = A+O(h log(1/h)). This replaces (5.5), and it gives (5.7) and (5.8) on all of
H_{g_j}: K_j(z) and R_−^j(z) are in 𝓛, and for R_+^j(z) one applies the same argument to the adjoint, with −M in place of M.

*The weights along the flow.* Let 𝖥 be a unitary Fourier integral operator associated with a symplectic map κ, 𝖠 = 𝖥^{−1}G₀^w𝖥, and 𝖡 = b^w with a
real function b ∈ C_c^∞. By Egorov's theorem 𝖠−𝖡 has the symbol c+O(h), c = G₀∘κ−b. We have e^{−G^w/h}𝖥e^{Λ_h𝖡} = 𝖥𝖶₁, where 𝖶_t = e^{−tΛ_h𝖠}e^{tΛ_h𝖡}
satisfies ∂\_t𝖶_t = −Λ_h𝖣_t𝖶_t, and 𝖣_t = e^{−tΛ_h𝖠}(𝖠−𝖡)e^{tΛ_h𝖠} = 𝖥^{−1}e^{−tG^w/h}𝖥(𝖠−𝖡)𝖥^{−1}e^{tG^w/h}𝖥 has the symbol c+O(h^{1−}), too, by the
calculus of §3.5 there. (i) If b = G₀∘κ, then c = 0 and 𝖶₁ = I+O(h^{1−}). This replaces the last step in the proof of Lemma 3.2 there, where the
Baker–Campbell–Hausdorff formula is applied to exponents whose norm is of the order Λ_h. (A footnote there indicates another way: to compare the
exponential of Λ_h𝖠 with the quantization of the exponential of its symbol.) (ii) Let 𝖥 = e^{−isP/h}, 0 ≤ s ≤ 2T, b = G₀, and let u be microlocalized
in a compact set of points whose orbits stay over B_{3R} for the time s, for instance in V₁ or in the tubes over the sets D_k. In a neighbourhood of
this set c = G₀∘Φ^s−G₀ ≥ 0 by (5.10) of [NSZ11], as B_{3R} is open. 𝖶_tu is microlocalized in the same set, up to O(h^∞)‖u‖, because e^{−tΛ_h𝖠} and
e^{tΛ_h𝖡} are pseudodifferential operators, see (3.20) there. So the sharp Gårding inequality gives ∂\_t‖𝖶_tu‖² = −2Λ_hRe⟨𝖣_t𝖶_tu,𝖶_tu⟩ ≤
O(h^{1−})‖𝖶_tu‖²+O(h^∞)‖u‖², and ‖𝖶₁u‖ ≤ 2‖u‖ for small h. (Lemma 5.4 there is formulated for an increase of G₀.) Hence χ_b^kK_k^+(z): H_{g_k} → H_G
is bounded on states v which are microlocalized in D_k: χ_b^k = 0 for x₂ ≤ −ε_∗/2; for |x₂| ≤ ε_∗ we have K_k^+(z)v = K_k(z)v, and (5.7) applies, see
*Weights*; for ε_∗ ≤ x₂ ≤ t_ret+ε_∗/2 the function K_k^+(z)v is obtained from K_k(z)v by operators e^{−is(P−z)/h}, 0 ≤ s ≤ t_max.

*Projectors.* A state in the range of Π_k is microlocalized in the closure S̄_k, see (4.3) above. So Lemma 5.5 of [NSZ11] is needed for ρ ∈ S̄_k (it
is stated there, without a written proof, for points of S_k). It holds: the points ρ ∈ S̄_k for which F(ρ) is not in the open set ∪S_j' form a compact
set which does not meet K̂_δ; so the segments of their orbits up to the next section have a positive distance from K̂_δ, and V₀ is taken thinner than
that. Outside the flow boxes at their two ends these segments do not meet 𝒲, so t₀ = 14ε_∗ will do. Then (5.28) follows by a finite partition of unity
near S̄_k. In the proof of Proposition 5.7 there the operator R_−^j(z), before it is multiplied by Π_j from the right, is applied to
(1−Π_j)𝓜_jk(z)Π_kv. The result is O(h^{Mt₀/2}) by (5.28), since this operator is bounded on all of H_{g_j}, see *Weights*.

So Proposition 5.8 and Theorem 2 of [NSZ11] hold on X for |z| ≤ C_Dh, with errors O(h^{cM}), where c > 0 does not depend on M.

## Appendix C. A remark on the exponent of [Vac23]

The gain σ(γ) of [Vac23, (6.5)] is larger than the gain ε₀ obtained here (§7). It is expected to hold for Theorem 1 as well, via Theorem 3 of [Vac23]
applied to the operators 𝐌(ζ) of Proposition 4.3, but this is not written out here, and nothing in this text depends on it.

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

**D.10 Remarks.** (1) 𝓜⁰(z) is the operator 𝓜(z)Op(ã) of §4.1, up to O(h^∞): if v is carried by a small set near supp ã_μ, the solution y_μ(z)𝖲_k(z)v
is the Poisson operator K_k^+(z)v between supp ψ and the next section, and near that section K_k^+(z)v ≡ K_i(z)𝓜_{ik}(z)v. So the two proofs lead to
the same open quantum map, and Lemma D.6 is another proof of Lemma 4.2. What [NSZ11] achieves with weights, namely that states away from K are
controlled, is done here by R_W(z), as in [Tao24].

(2) *Numerical illustration*, not used in the proof: checks/check_reduction.py takes the operator P = hD_t+H(t,y,hD_y) on S¹×ℝ, H periodic in t, whose
return map is the Hénon map F(y,η) = (η−y²+6,−y). In place of the scaling there is an absorbing operator at large |(y,η)|. (This is not an operator of
the class considered here, but the construction of D.3–D.8 is the same.) For the eigenvalues hζ of this operator the numbers κ = e^{−2πiζ} are
compared with the eigenvalues of Op(a)F_hOp(ã), where F_h is the quantized map. There are 13, 17, 19, 21, 23 with |κ| > 0.3, the same number in both
sets, for h = 0.2, 0.14, 0.1, 0.07, 0.05, and the largest distance between an element of one set and the other set is 5·10⁻³, 2·10⁻³, 2·10⁻⁴, 3·10⁻⁵,
2·10⁻⁶. With |κ| > 0.1 there are 18, 22, 24, 30, 35 for the operator and 17, 21, 24, 30, 35 for the quantized map, and the distances are 10⁻¹, 2·10⁻²,
6·10⁻³, 10⁻³, 10⁻⁴.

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
