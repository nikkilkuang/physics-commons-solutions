
## Appendix A. Proofs of the modules (I1)–(I7)

The statements are in Section 3.3. All ideas of this appendix are due to [B]; the proofs are condensed from there, rewritten in the present normalization and re-derived step by step, so that Section 3 can be checked without that text.
What is used from the literature is quoted where it is used: [HKK] = arXiv:2002.01534 (Theorem 1.2, Proposition 2.1 and its proof), [Ei1] = Eichmair, arXiv:0711.4139 (this is [E2] of Section 4; Section 3: Perron's method for Jang's equation with one-sided barriers), [Ei2] = Eichmair, arXiv:1206.2553
(Propositions 6, 7, 9), [EM] = Eichmair–Metzger, arXiv:1205.4301 (Appendix A, a correction to the gradient estimate in [Ei1]), [CM] = Costabel–McIntosh, arXiv:0808.2614 (Section 3). These statements were checked in the sources; their proofs were not re-derived.
The algebraic identities and the numerical constants of this appendix are checked in `checks/check_modules.py`.

### A.1 Strict DEC near a boundary, and corners: (I1), (I2)

Near a compact two-sided surface Σ write g = ds² + γ_s, K = k ds² + ds⊗ω + ω⊗ds + κ (ω, κ tangential), II = ½∂_sγ_s, H = tr II, P = tr_γ κ, D = connection of γ_s. Then

    (A.1)  R_g = R_γ − 2∂_sH − H² − |II|² = R_γ − γ^{AB}∂_s²γ_AB + 3|II|² − H²,     (tr K)² − |K|² = 2kP + P² − 2|ω|² − |κ|²,
           8πJ_s = D^Aω_A + kH − ⟨II,κ⟩ − ∂_sP,     8πJ_A = ∂_sω_A + Hω_A + D^Bκ_AB − ∂_A(k+P).

**Proof of (I1).** Let ∂_s be the outward normal, s ∈ (−s_1,0], H ≥ H_0 > 0 in this collar ⊂ U. For 0 < s_2 < s_1, η ∈ (0,½) let N(s) := 1 + η e^{−1/(s+s_2)} for s > −s_2, N := 1 for s ≤ −s_2. N is smooth, 1 ≤ N ≤ 3/2 and N − 1 = (s+s_2)²N' ≤ s_2²N'. Put
g̃ := N²ds² + γ_s, K̃ := kN²ds² + N(ds⊗ω+ω⊗ds) + κ, that is, replace ds by dt = N ds. The formulas (A.1) hold with ∂_t = N^{-1}∂_s, so with |J̃| computed in the frame ∂_t, ∂_A

    R_g̃ = R_γ + N^{-2}(R_g − R_γ) + 2N^{-3}N'H,    |J̃ − J| ≤ C(N−1),    K-terms of μ unchanged,

and 16π(μ̃−|J̃|) ≥ 16π(μ−|J|) + (16/27)H_0N' − C(N−1) ≥ N'(½H_0 − Cs_2²), with C independent of η and s_2. This is > 0 for s ∈ (−s_2,0] if s_2 is small. On Σ the data are (γ, H/N(0), P, ω), and N(0) − 1 = ηe^{−1/s_2} is as small as we like. ∎

**Proof of (I2).** Take normal collars [−2s_0,0]×Σ ⊂ M_-, [0,2s_0]×Σ ⊂ M_+ (∂_s from M_- to M_+) in which 16π(μ−|J|) ≥ c_0 > 0, with s_0 so small that they lie in the given neighbourhood of Σ; they define the smooth structure of M_-∪_ΣM_+. Write κ = κ̊ + ½Pγ_s. The families Q ∈ {γ,P,ω,k,κ̊} are smooth on each side up to s = 0, and γ, P, ω are
continuous across s = 0. Let φ(t) = c e^{−1/(1−t²)} on (−1,1), ∫φ = 1, φ_σ(s) = σ^{-1}φ(s/σ), λ(t) := ∫_{−1}^tφ. As φ increases on (−1,0] and decreases on [0,1), λ ≤ φ for t ≤ 0 and 1−λ ≤ φ for t ≥ 0; hence **λ(1−λ) ≤ φ**. Let χ be a cutoff in s, χ = 1 for |s| ≤ s_0/2, χ = 0 for |s| ≥ s_0,
Q^σ := χ(Q∗φ_σ) + (1−χ)Q (convolution in s), and form g^σ, K^σ from γ^σ, k^σ, ω^σ and κ^σ := κ̊^σ − ½(tr_{γ^σ}κ̊^σ)γ^σ + ½P^σγ^σ. These are smooth, equal to the given data for |s| ≥ s_0, and g^σ → g uniformly as σ → 0.

For σ ≤ |s| ≤ s_0 the convolution uses values from one side only, so g^σ → g_± in C², K^σ → K_± in C¹ uniformly there, and the DEC stays strict. Let |s| < σ, θ := λ(s/σ). For all Q, and for their tangential derivatives, Q^σ = (1−θ)Q_- + θQ_+ + O(σ), where Q_± are the one-sided values at s = 0;
for Q ∈ {γ,P,ω} also ∂_sQ^σ = (1−θ)(∂_sQ)_- + θ(∂_sQ)_+ + O(σ); and, because ∂_sγ jumps by 2(II_+−II_-),

    ∂_s²γ^σ = 2(II_+ − II_-)φ_σ(s) + (1−θ)(∂_s²γ)_- + θ(∂_s²γ)_+ + O(σ).

Insert this in (A.1), with the second formula for R_g. The first term contributes −γ_0^{AB}·2(II_+−II_-)_AB φ_σ = 2(H_-−H_+)φ_σ, up to O(σφ_σ). All other terms are linear or bilinear in quantities of the form (1−θ)X_- + θX_+, with coefficients that are continuous across s = 0; for a bilinear B,
B((1−θ)X_-+θX_+,(1−θ)Y_-+θY_+) = (1−θ)B(X_-,Y_-) + θB(X_+,Y_+) − θ(1−θ)B(X_+−X_-,Y_+−Y_-), and θ(1−θ) ≤ φ(s/σ) = σφ_σ(s). Therefore

    16πμ^σ = 2(H_-−H_+)φ_σ + 16π[(1−θ)μ_- + θμ_+] + E_0,    8πJ^σ = 8π[(1−θ)J_- + θJ_+] + E_1,    |E_0| + |E_1| ≤ C(σφ_σ + σ),

and by convexity of the norm 16π(μ^σ−|J^σ|) ≥ (2 min(H_-−H_+) − Cσ)φ_σ + c_0 − Cσ > 0 for small σ. ∎

### A.2 Gluing of ends: (I3)

**Estimates in Lemma 3.4.** If F_0, F_1 have support in a fixed compact subset of 𝒜, the solutions can be chosen with

    (A.2)  ‖h‖_{C²} ≤ C‖F_0‖_{C¹},    ‖k‖_{C¹} ≤ C‖F_1‖_{C¹}.

In fact Bogovskii's operator 𝓑 on a ball B is a pseudodifferential operator of order −1 that preserves supports in B̄ [CM, Theorem 3.2, Corollaries 3.3 and 3.4, Remark 3.5], so ‖𝓑φ‖_{W^{j+1,6}} ≤ C‖φ‖_{W^{j,6}} for j = 0,1,2,3. In the proof of Lemma 3.4, F_1 ∈ W^{1,6} gives T ∈ W^{2,6}, M ∈ W^{3,6},
so k ∈ W^{2,6} ⊂ C¹; and F_0 ∈ W^{1,6} gives w ∈ W^{2,6}, T ∈ W^{3,6}, M ∈ W^{4,6}, h̃ ∈ W^{3,6} ⊂ C². The functions that move the moments from ball to ball are fixed, with coefficients bounded by the moments.

**Proof of (I3).** ΔE := E_2−E_1, ΔP := P_2−P_1, η_0 := ΔE − |ΔP| > 0. We work with y = x/Λ, s = |y| ∈ [2/5,1], and ḡ_i(y) := g_i(Λy), K̄_i(y) := ΛK_i(Λy) (components), so ‖ḡ_i−δ‖_{C²} + ‖K̄_i‖_{C¹} ≤ CΛ^{-q}. Constants C do not depend on Λ.

*Cushions.* Let ψ_1(s) be smooth and nondecreasing, ψ_1 = 0 for s ≤ 9/20, ψ_1 > 0 for s > 9/20, ψ_1 = 1 for s ≥ 0.52; ψ_3 smooth and nonincreasing, ψ_3 = 1 for s ≤ 4/5, ψ_3 > 0 for s < 9/10, ψ_3 = 0 for s ≥ 9/10. Let w_1, w_3 be the radial functions with

    −Δw_1 = ψ_1, w_1 = 0 for s ≤ 9/20;   −Δw_3 = ψ_3, w_3 = 0 for s ≥ 9/10;   so  s²w_1' = −∫_{9/20}^s t²ψ_1 dt,   s²w_3' = ∫_s^{9/10} t²ψ_3 dt.

Then w_1, w_3 ≤ 0, w_3' ≥ 0, and by the monotonicity of ψ_i, |∂w_i| + |∂²w_i| ≤ Cψ_i on [2/5,1]. Put u_i := 1 + (η_0/Λ)w_i ∈ [½,1] (i = 1,3) and (g̃_1,K̃_1) := (u_1⁴ḡ_1,u_1²K̄_1), (g̃_2,K̃_2) := (u_3⁴ḡ_2,u_3²K̄_2). As |Δ_ḡw_i − Δw_i| + |K̄||∇w_i| ≤ CΛ^{-q}ψ_i, (3.6) gives for large Λ

    (A.3)  16π(μ̃_1−|J̃_1|) ≥ 4(η_0/Λ)ψ_1,     16π(μ̃_2−|J̃_2|) ≥ 4(η_0/Λ)ψ_3.

*Cutoff.* Let χ be a radial cutoff, χ = 0 for s ≤ 0.59, χ = 1 for s ≥ 0.66. On 𝒜̄ = {0.55 ≤ s ≤ 0.7}, where ψ_1 = ψ_3 = 1, put h̃_i := g̃_i − δ, h_0 := (1−χ)h̃_1 + χh̃_2, k_0 := (1−χ)K̃_1 + χK̃_2. Then
L(h_0) = (1−χ)L(h̃_1) + χL(h̃_2) + F_0, D(k_0) = (1−χ)D(K̃_1) + χD(K̃_2) + F_1 with F_0 = [L,χ](h̃_2−h̃_1), F_1 = [D,χ](K̃_2−K̃_1) supported in {0.59 ≤ s ≤ 0.66}, ‖F_0‖_{C¹} + ‖F_1‖_{C¹} ≤ CΛ^{-q}. The moments are

    (A.4)  ∫F_0 = (16πΔE + η_0c)/Λ + o(1/Λ), |c| ≤ 8π;   ∫yF_0 = o(1/Λ);   ∫F_1 = 8πΔP/Λ + o(1/Λ);   ∫y×F_1 = o(1/Λ).

*Proof of (A.4).* For affine f, fL(h) = ∂_i[f(∂_jh_ij−∂_ih_jj) − (h_ij∂_jf − h_jj∂_if)]; let Φ_ϱ(f,h) be the flux of the bracket through S_ϱ. Hence ∫_𝒜 f[L,χ]h = Φ_{0.7}(f,h) − ∫_𝒜 fχL(h). Let first h = ḡ_i−δ. In the variable x, L(g_i−δ) = 16πμ_i + O(|x|^{-2q-2}) is integrable, so
∫_𝒜|L(h)|dy = Λ^{-1}∫_{0.55Λ<|x|<0.7Λ}|L(g_i−δ)|dx = o(1/Λ) and Φ_{0.7}(1,h) = Λ^{-1}(16πE_i + o(1)). For f = y_k, Φ_{0.7}(y_k,h) = Λ^{-2}Φ_{0.7Λ}(x_k,g_i−δ), and the last flux is at most C + √Λ∫_{|x|<√Λ}|L(g_i−δ)| + Λ∫_{|x|>√Λ}|L(g_i−δ)| = o(Λ).
Next, h̃_i = ḡ_i − δ + 4(η_0/Λ)wδ + O(Λ^{-1-q}) in C² with w = w_1 or w_3. Since L(wδ) = −2Δw, the cushions add −8(η_0/Λ)[Δ,χ](w_3−w_1) to F_0. This is radial, so it has no first moments, and because Δ(w_3−w_1) = 0 on 𝒜 its integral is (η_0/Λ)c with c = −8·4π(0.7)²(w_3'−w_1')(0.7);
from the formulas above 0 ≤ (w_3'−w_1')(0.7) ≤ ½, so |c| ≤ 8π. For F_1 use Y_iD(k)_i = ∂_j[Y_i(k_ij−(tr k)δ_ij)] for the six Killing fields Y, D(K_i) = 8πJ_i + O(|x|^{-2q-2}) ∈ L¹, and K̃_i = K̄_i + O(Λ^{-1-q}) in C¹ in the same way. ∎(A.4)

*Correction.* Fix a radial φ_0 ∈ C_c^∞({0.59 < s < 0.66}), φ_0 ≥ 0, ∫φ_0 = 1. There are unique a_0 ∈ R and a, b, c' ∈ R³ such that ρ_0 := φ_0(a_0 + a·y), j_0 := φ_0(b + c'×y) have the ten moments of F_0, F_1; by symmetry a_0 = ∫F_0, b = ∫F_1, and a, c' are fixed multiples of ∫yF_0, ∫y×F_1. By (A.4)

    a_0 + a·y − 2|b + c'×y| ≥ (16πη_0 − 8πη_0)/Λ − o(1/Λ) > 0,   so  ρ_0 ≥ 2|j_0|.

By Lemma 3.4 and (A.2) there are h', k' ∈ C_c^∞(𝒜) with L(h') = ρ_0−F_0, D(k') = j_0−F_1 and ‖h'‖_{C²} + ‖k'‖_{C¹} ≤ CΛ^{-q}. Let (ĝ,K̂) := (δ+h_0+h', k_0+k') on 𝒜, (g̃_1,K̃_1) for s ≤ 0.55, (g̃_2,K̃_2) for s ≥ 0.7. These data are smooth. For data that are CΛ^{-q}-close to (δ,0) in C²×C¹,
16πμ = L(g−δ) + O(Λ^{-2q}), 8πJ = D(K) + O(Λ^{-2q}), and |J|_g − |J|_δ = O(Λ^{-2q}). So on 𝒜

    16π(μ̂−|Ĵ|) ≥ (1−χ)16π(μ̃_1−|J̃_1|) + χ16π(μ̃_2−|J̃_2|) + ρ_0 − 2|j_0| − CΛ^{-2q} ≥ 4η_0/Λ − CΛ^{-2q} > 0

for large Λ, because 2q > 1. Outside 𝒜 the DEC and its strictness for 9/20 < s < 9/10 follow from (A.3). For s ≤ 9/20 the data are (ḡ_1,K̄_1), for s ≥ 9/10 they are (ḡ_2,K̄_2), for s ≥ 0.7 they are (u_3⁴ḡ_2,u_3²K̄_2). All these metrics are CΛ^{-q}-close to δ. Scale back. ∎

### A.3 Boosted Schwarzschild data: (I4)

Isotropic Schwarzschild 𝐠 = −N²dT² + ψ⁴|dX|², ψ = 1 + m_0/(2|X|), N = (2−ψ)/ψ, is a vacuum metric for |X| > m_0/2; so the constraints of every spacelike slice vanish (Gauss, Codazzi). A slice T = τ(X) has the metric ψ⁴|dX|² − N²dτ² ≥ (1−|∇τ|²)|dX|², since N < 1 < ψ.

*Boost.* T = γ'(t+v'·x), X = L_{v'}x + γ'v't is a Lorentz map and {t=0} is the slice T = v'·X. As N² = 1 − 2m_0/|X| + O(|X|^{-2}), ψ⁴ = 1 + 2m_0/|X| + O(|X|^{-2}), we have 𝐠 = η + 𝔥 + O(|x|^{-2}), 𝔥 = (2m_0/|X|)(dT²+|dX|²), with the corresponding bounds for derivatives.
So the data on t = 0 are g = δ + h_3 + O_2(|x|^{-2}), K = k_3 + O_1(|x|^{-3}), with h_3, k_3 as before (3.4) for U = m_0/|X|. The remainders do not contribute to the energy-momentum. The fluxes of h_3 and k_3 through large spheres do not change if m_0/|X| is replaced near X = 0 by the potential U = ∫ρ(X')|X−X'|^{-1}dX' of a
radial ρ ∈ C_c^∞, ∫ρ = m_0. By (3.4) and det L_{v'} = γ' they are ∫16πγ'²ρ(L_{v'}y)dy = 16πγ'm_0 and ∫8πγ'²ρ(L_{v'}y)v'dy = 8πγ'm_0v'. Hence (E,P) = γ'm_0(1,v').

*Bend.* Let β(t) := 1 − θ_0(log(t/s_1)/log(s_2/s_1)), τ := β(|X|)v'·X. Then t|β'| ≤ 2/log(s_2/s_1) ≤ (1−|v'|)/2, so |∇τ| ≤ |v'|(β+t|β'|) ≤ (1+|v'|)/2 and 1−|∇τ|² ≥ ¾(1−|v'|). ∎

### A.4 The mass inequality with matter term: (I5)

ψ, m_3, R_3, η_m are as in (I5).

**Step 1 (exterior region).** Apply [HKK, Proposition 2.1] and its proof to (M̃,g'',K''). Under strict DEC no approximating sequence of data is needed, and because K'' = 0 near infinity Jang's equation can be solved there without a deformation of the end. The proof passes to the orientation cover if necessary, solves Jang's equation, cuts along the
finitely many closed spherical MOTS/MITS that bound its domain, takes the metric completion of the component of the chosen end, and then repeats finitely often: pass to a two-fold cover, cut along an outermost MOTS (consisting of spheres), and of the two components that contain a copy of the end keep the one with the smaller first Betti number.

*Two copies of the end.* If M̃ is not orientable, the component of the chosen end may contain both copies of the end in the orientation cover. Then cut once more, before the two-fold covers, along the outermost MOTS that separates the chosen copy from the other one, and keep the component that contains the chosen copy.
This MOTS exists by the theorem that [HKK] quote for the two-fold covers (Eichmair–Galloway–Pollack arXiv:1204.0278, Theorem 4.2; [AM] = Andersson–Metzger arXiv:0708.4252, Theorem 5.1, and Theorem 7.3 with Remark 7.4 there for the outermost one): for the normal towards the chosen end, large coordinate spheres Σ have
H + tr_ΣK'' = H > 0 in the chosen copy and < 0 in the other one, and boundary components that are MOTS (MITS) belong to the inner (outer) boundary; a component with H = tr_ΣK'' = 0 may be put into either of them. (MOTS: H + tr_ΣK = 0, MITS: H − tr_ΣK = 0, for the normal into the region.)

*The outer barrier.* [AM, Theorem 5.1] allows H + tr_ΣK ≤ 0 on the inner boundary (normal into the region), but it requires H + tr_ΣK > 0 on the outer boundary (normal out of the region), and on a MITS component this quantity is 0. (For the two-fold covers [HKK] use a version with weak inequalities on both parts of the boundary; the sources quoted there treat only the inner part.) So before each application of the theorem, here and for the two-fold covers,
we replace the current tensor K by K + ηζg, where ζ is a cutoff function with support in a thin collar of the components that were put into the outer boundary (without the large coordinate spheres); the collar meets neither the other boundary components nor {|Y| ≥ 4R_3/5}, ζ = 1 near these components, and η > 0 is small. This makes H + tr_ΣK ≥ 2η > 0 there. The DEC stays strict, because μ−|J| has a positive minimum on the collar. Such a component, if it remains in the boundary,
satisfies H_in − tr_ΣK ≤ −2η < 0 afterwards, and nothing changes on the other components. The number of these steps is at most 1 plus the first Betti number of the region obtained by the first cut, because every two-fold cover with its cut lowers this number by at least one [HKK]; and a later two-fold cover at most doubles the integral of |μ−|J|−(μ''−|J''|)∘π|. So this integral can be made as small as we like at the end.
By strict DEC and stability the new MOTS consists of spheres, so the connected-sum structure obtained in the first step of the proof of [HKK, Prop. 2.1] (from Andersson–Dahl–Galloway–Pollack arXiv:1508.01896, Theorem 1.2) is preserved and b_1 does not increase (Mayer–Vietoris). From now on there is one copy of the end; each later two-fold cover has two, one on each side of its outermost MOTS.

The result is a smooth connected complete orientable one-ended (M_*,g_*,K_*) with

    H_2(M_*,∂M_*;Z) = 0,   g_* = π^*g'',   ∂M_* = ∂_+ ⊔ ∂_- compact, spheres,   H_in + tr_ΣK_* ≤ 0 on ∂_+,   H_in − tr_ΣK_* ≤ 0 on ∂_-,

with strict DEC, and K_* = π^*K'' outside a compact set of small volume in {|Y| < 4R_3/5} (this means the complement of {|Y| ≥ 4R_3/5}), with ∫|(μ_*−|J_*|) − (μ''−|J''|)∘π| dV_{g_*} as small as we like (H_in for the normal into M_*, tr_Σ the trace over the boundary component; one or both of ∂_± may be empty), where π: M_* → M̃ is the composition of the covering maps and of the natural maps of the metric completions; it is a finite-to-one local isometry on int M_*. No MOTS or MITS used in the construction meets a copy of {|Y| ≥ 4R_3/5}: at a point where |Y| is maximal on
it, its mean curvature for the normal ∂_{|Y|} would be ≥ that of the sphere |Y| = const, hence > 0, while the current tensor K is 0 there. As {|Y| > 4R_3/5} is simply connected, coverings are trivial over it. So π is an isometry from the end of M_* onto {|Y| > R_3}; the rest of M_* is compact, so π is proper.

*Strictly trapped boundary.* Let ζ_± be cutoffs supported in disjoint thin collars of ∂_± that do not meet {|Y| ≥ 4R_3/5}, ζ_± = 1 near ∂_±, and K' := K_* − ηζ_+g_* + ηζ_-g_*, η > 0. On the collars μ_*−|J_*| has a positive minimum. So for small η

    ρ_* := 16π(μ'−|J'|)   (computed from (g_*,K'))   is continuous and > 0 on M_*,   ∫|ρ_* − 16π(μ''−|J''|)∘π| dV_{g_*} < η_m,

and with the normal ν pointing out of M_* and H_out = −H_in: H_out − tr_ΣK' ≥ 2η on ∂_+, H_out + tr_ΣK' ≥ 2η on ∂_-. K' = 0 for |Y| ≥ 4R_3/5.

**Step 2 (a barrier in the end).** For Λ ≥ R_3 let b_Λ(ϱ) := Λ∫_{ϱ/Λ}^∞ (t³−1)^{-1/2}dt, ϱ ≥ Λ. It is positive and continuous, b_Λ' → −∞ as ϱ ↓ Λ, and b_{R_3} ≤ Cϱ^{-1/2}. For a function u put 𝖧(u) := div_{g_*}(∇u/√(1+|∇u|²)), the mean curvature of its graph in (M_*×R, g_*+dt²). In the metric ψ⁴δ, with t = ϱ/Λ > 1,

    𝖧(b_Λ) = −Q'/(ψ⁶ϱ²),  Q = ψ⁴ϱ²D^{-1/2},  D = ψ⁴(t³−1)+1,   Q'/Q = (ψ'/ψ)(2ψ⁴(t³−1)+4)/D + ϱ^{-1}(2 − (3/2)ψ⁴t³/D).

As ϱ ≥ R_3 ≥ 20m_3: 1 < ψ ≤ 41/40, ψ⁴ < 7/6, D ≥ t³, |ψ'| ≤ m_3/(2ϱ²); so Q'/Q ≥ −2m_3/ϱ² + 1/(4ϱ) ≥ 3/(20ϱ) > 0. Hence 𝖧(b_Λ) < 0 for all Λ ≥ R_3.

**Step 3 (Jang's equation).** Put tr(K')(u) := (g_*^{ij} − u^iu^j/(1+|∇u|²))K'_ij and C_J := 1 + 3 sup|K'|. For τ ∈ (0,1) consider 𝖧(f) − tr(K')(f) = τf on Ω_L := int M_* ∖ {|Y| ≥ L}, L = L(τ) := 4R_3 + 10 + 1/τ. Constants ±C_J/τ are super- and subsolutions. Let d be the distance to ∂_+ and choose δ_b, χ_0 > 0 such that H_out − tr_{d=const}K' ≥ 2χ_0
on the surfaces d = const ≤ 2δ_b (there H_out is taken for −∇d) and 2χ_0 ≤ C_J. For u = χ_0/τ − κd, κ := (χ_0+C_J)/(δ_bτ),

    𝖧(u) − tr(K')(u) = κ(1+κ²)^{-1/2}H_out − tr_{d=const}K' − (1+κ²)^{-1}K'(∇d,∇d) ≥ χ_0 ≥ τu    for small τ,

and u = −C_J/τ at d = δ_b. So max(u,−C_J/τ), extended by −C_J/τ, is a subsolution that equals χ_0/τ on ∂_+. In the same way there is a supersolution equal to −χ_0/τ on ∂_-, and near S_L = {|Y| = L} the functions ±(C_J/τ)dist(·,S_L) are super- and subsolutions, since K' = 0 and the spheres have H > 0 there. Let f_τ^- be the maximum of −C_J/τ, of the function near ∂_+ and of −(C_J/τ)dist(·,S_L) near S_L, and f_τ^+ the minimum of the mirror functions. Then f_τ^- ≤ f_τ^+, because the collars of ∂_+ and ∂_- are disjoint and 2χ_0 ≤ C_J.
Regard Ω_L as a bounded domain in a slight extension of M_* across ∂M_*. Perron's method [Ei1, Section 3, with p = −K' and one-sided strictly trapped boundary pieces; EM, Appendix A], with the usual two-sided barrier on S_L, gives a solution f_τ ∈ C^∞(Ω_L), f_τ^- ≤ f_τ ≤ f_τ^+. Consequently, with some δ_0 > 0 independent of τ,

    |τf_τ| ≤ C_J,   f_τ ≥ χ_0/(2τ) at distance ≤ δ_0 from ∂_+,   f_τ ≤ −χ_0/(2τ) at distance ≤ δ_0 from ∂_-,   f_τ = 0 on S_L.

Moreover |f_τ| ≤ b_{R_3}(|Y|) for |Y| ≥ R_3. Indeed f_τ < b_Λ on {Λ ≤ |Y| ≤ L} for Λ close to L; decrease Λ to R_3. A first contact at some Λ > R_3 cannot be on |Y| = L (f_τ = 0 < b_Λ), nor on |Y| = Λ (b_Λ' = −∞), nor in between: there ∇f_τ = ∇b_Λ, ∇²f_τ ≤ ∇²b_Λ, so 0 < τf_τ = 𝖧(f_τ) ≤ 𝖧(b_Λ) < 0. The same holds for −f_τ.

The graphs of f_τ have mean curvature ≤ 2C_J, so they are 2C_J-almost minimizing boundaries, and as τ → 0 a subsequence converges [Ei2, Propositions 6 and 7, for manifolds without boundary; for one-sided barriers, including the distance ≥ δ_0 of the limit from ∂M_*×R, see the end of the proof of Ei1, Theorem 3.1]. The limit contains the graph of a function f ∈ C^∞(U_0), U_0 ⊂ int M_* open and connected, with

  (J1) 𝖧(f) = tr(K')(f), U_0 ⊃ {|Y| ≥ R_3}, |f| ≤ b_{R_3}(|Y|) there, and ḡ := g_* + df⊗df is complete on U_0;
  (J2) ∂U_0 is empty or consists of finitely many closed surfaces Σ_1,…,Σ_l ⊂ int M_*; f → +∞ or f → −∞ uniformly at each of them, from each side on which U_0 lies (by Step 4 there is only one such side), and the graph is C^{3,α}-asymptotic to the cylinder Σ_i×R.

Scaling and interior estimates give f = O_4(|Y|^{-1/2}); so ḡ = ψ⁴δ + O_3(|Y|^{-3}), and (U_0,ḡ) has energy m_3 in its asymptotically flat end.

**Step 4 (topology).** By [Ei2, Proposition 9] and ρ_* > 0, the scalar curvature of the surface Σ_i has a positive integral. Σ_i is two-sided in the orientable M_*, hence orientable, and by Gauss–Bonnet it is a sphere. Cut M_* at |Y| = L_0 > 2R_3, fill this sphere by a ball B_0 and the spheres of ∂M_* by balls; call the closed orientable manifold 𝒬. By excision and the exact sequence of the pair, H_2(𝒬∖B_0;Z) = H_2(M_*,∂M_*;Z) = 0, so
H_2(𝒬;Z) = 0 and b_1(𝒬) = 0. Hence every Σ_i separates 𝒬, and U_0 lies on one side of it. Let 𝒬_0 := (Ū_0∩{|Y| ≤ L_0})∪B_0, a domain in 𝒬 bounded by the Σ_i. Mayer–Vietoris for 𝒬 = 𝒬_0∪(𝒬∖int 𝒬_0) and H_1(S²) = 0 give H_1(𝒬_0;R) = 0. Fill the boundary spheres of 𝒬_0 by balls: the closed manifold 𝒬̂ has b_1 = 0 (Mayer–Vietoris,
each Σ_i bounds its own ball), so H_2(𝒬̂;Z) ≅ H^1(𝒬̂;Z) = 0, and H_2(𝒬̂∖B_0;Z) = 0.

For large n let M_n be the manifold obtained from (U_0,ḡ) as follows: with t_n := T_0+n, where T_0 is so large that {|f| ≥ T_0} is the union of the cylindrical ends in (J2), on these ends replace ḡ for t_n ≤ |f| ≤ t_n+1 by an interpolation to the product metric g_*|_{Σ_i}+dt², cut at |f| = t_n+1 and close by a fixed ball D_i³ whose metric is this product near the boundary. The metric ḡ_n on M_n is smooth, complete, equal to ḡ on {|f| ≤ t_n};
the closing region C_n := M_n∖{|f| ≤ t_n−1} has volume and |R| bounded independently of n. M_n is one-ended, and by the graph description of the ends it is diffeomorphic to 𝒬̂ minus a closed ball; so it is orientable and H_2(M_n;Z) = 0. (If ∂U_0 = ∅, then U_0 = M_* and ∂M_* = ∅, because |f_τ| → ∞ near ∂_±; put M_n := (U_0,ḡ), so H_2(M_n;Z) = H_2(M_*,∂M_*;Z) = 0.)

**Step 5 (harmonic functions).** Ỹ^i := Y^i − (m_3/2)Y^i/|Y| satisfies Δ_ḡỸ^i = O(|Y|^{-3}), because Δ_{ψ⁴δ}h = ψ^{-4}(Δh + 2(ψ'/ψ)∂_ϱh) and the terms of order |Y|^{-2} cancel. Take r_a ≥ 2R_3 with Δ_ḡ|Y|^{-1/2} ≤ −⅛|Y|^{-5/2} for |Y| ≥ r_a, r_b := 2r_a, and A so large that Ỹ^i + A|Y|^{-1/2} is superharmonic for |Y| ≥ r_a and that for a constant k_0

    max_{|Y|=r_b}(±Ỹ^i + A|Y|^{-1/2}) < k_0 < min_{|Y|=r_a}(±Ỹ^i + A|Y|^{-1/2}).

Then Φ_± := k_0 inside |Y| = r_a, min(k_0, ±Ỹ^i+A|Y|^{-1/2}) for r_a ≤ |Y| ≤ r_b, ±Ỹ^i+A|Y|^{-1/2} outside, are superharmonic (as minima of superharmonic functions near each point) on every M_n, and by comparison on {|Y| ≤ L}, L → ∞, there are ḡ_n-harmonic functions u_n^i on M_n with

    |u_n^i| ≤ k_0 inside |Y| = r_b,   |u_n^i − Ỹ^i| ≤ A|Y|^{-1/2} outside,   u_n^i = Y^i + O_3(1),   all uniformly in n.

Integration by parts bounds ∫|∇u_n^i|² over the part inside |Y| = 2r_b, uniformly in n. On a cylindrical end let E(s) be the energy of u_n^i beyond |f| = s (ball included). Test the equation with η_s(u_n^i−c_s), c_s the mean over the slab s ≤ |f| ≤ s+1 and η_s a cutoff in this slab; by the Poincaré inequality in the slabs, whose constant is uniform,
E(s+1) ≤ C(E(s)−E(s+1)). So E(s) decays exponentially, uniformly in n, and ∫_{C_n}|∇u_n^i| ≤ |C_n|^{1/2}E(t_n−1)^{1/2} → 0. A subsequence of u_n^i converges in C²_loc(U_0) to ḡ-harmonic functions u^i with u^i = Y^i + O_2(1) and finite energy on the cylindrical ends; by interior estimates |∇̄u^i| → 0 there.

**Step 6 (mass inequality).** [HKK, Theorem 1.2] with k = 0 needs no sign of the scalar curvature. For (M_n,ḡ_n) and u = u_n^i, which are harmonic coordinates in the end, it says 16πm_3 ≥ ∫_{M_n}(|∇²u|²/|∇u| + R_{ḡ_n}|∇u|) (the first term is integrated over {∇u ≠ 0}, whose complement has measure 0). On U_0 the Schoen–Yau identity (see the proof of [Ei2, Proposition 9]) reads, with w := ∇f/√(1+|∇f|²), h_ij := ∇²_ijf/√(1+|∇f|²) and q the 1-form q_i := (h_ij−K'_ij)w^j,

    R_ḡ = 16πμ' − 16πJ'(w) + |h−K'|²_ḡ + 2|q|²_ḡ − 2div_ḡ q ≥ ρ_* + 2|q|² − 2div_ḡ q,

because |w| < 1. In the asymptotically flat end q = O(|Y|^{-4}). Let χ_n be a cutoff, χ_n = 1 for |f| ≤ t_n−1, χ_n = 0 for |f| ≥ t_n, |∇χ_n| ≤ 2, and φ := (|∇u|²+σ²)^{1/2}, σ > 0. Then |∇φ|²/φ ≤ |∇²u|²/|∇u| where ∇u ≠ 0 and ∇φ = 0 elsewhere. Multiply by χ_n²φ, integrate by parts (the sphere at infinity contributes nothing), and use

    2|⟨q,∇(χ_n²φ)⟩| ≤ 2χ_n²|q||∇φ| + 4χ_n|∇χ_n||q|φ ≤ 2χ_n²|q|²φ + ¾χ_n²|∇φ|²/φ + 6|∇χ_n|²φ

(the difference of the two sides is a sum of two squares, `checks/check_modules.py`, item (5)). With σ → 0 this gives

    16πm_3 ≥ ∫(1−¾χ_n²)|∇²u_n^i|²/|∇u_n^i| + ∫χ_n²ρ_*|∇u_n^i| − C∫_{C_n}|∇u_n^i|.

The last term tends to 0 by Step 5; Fatou's lemma gives the inequality of (I5). ∎

### A.5 Level sets of F: (I6)

Let t ∈ (0,1/80], G = (G^{ij}), F = |G−I|² (Frobenius norm), 𝖴 := (u^1,u^2,u^3): U_0 → R³. All norms and measures are those of ḡ.

*Preparation.* F → 0 in the flat end and F → 3 on the cylindrical ends, so {t_1 ≤ F ≤ t_2} is compact for 0 < t_1 < t_2 < 5t ≤ 1/16. Where F < 5t, |G−I| < ¼, and the eigenvalues of G, hence those of the pulled back flat metric g_𝖴 = 𝖴^*δ with respect to ḡ (the matrices A^TA and AA^T for A = d𝖴 in an orthonormal frame), lie in (¾,5/4).
So 𝖴 is a local isometry from ({F<5t},g_𝖴) to R³, dV_{g_𝖴} ≥ ½dV, dA_{g_𝖴} ≤ (5/4)dA on surfaces, and |∇̄u^i| < 5/4.

*(i) Energy.* ∇̄F = 4Σ_ij(G^{ij}−δ^{ij})∇̄²u^i(∇̄u^j,·); by the Cauchy–Schwarz inequality |∇̄F|² ≤ 16F·(5/4)Σ_i|∇̄²u^i|². With (I5) (where ρ_* > 0), ∫|∇̄²u^i|²/|∇̄u^i| ≤ 64πm_3, so

    𝖣 := ∫_{F<5t}|∇̄F|² ≤ 20·5t·(5/4)·3·64πm_3 = 24000πt m_3.

*(ii) Isoperimetric inequality.* For regular values 0 < t_1 < t_2 < 5t let 𝖪 := {t_1 ≤ F ≤ t_2}, a compact domain with smooth boundary, and N(z) := #(𝖴^{-1}(z)∩𝖪). For Φ ∈ C_c^1(R³;R³), |Φ| ≤ 1, the area formula and the divergence theorem in (𝖪,g_𝖴) give ∫N div Φ dz = ∫_𝖪 div_{g_𝖴}(𝖴^*Φ) ≤ Area_{g_𝖴}(∂𝖪). So N ∈ BV(R³), |DN|(R³) ≤ (5/4)Area(∂𝖪).
As N is integer-valued, N ≤ N^{3/2}, and the inequality ‖N‖_{3/2} ≤ ½|DN|(R³) (Gagliardo; the constant ½ follows from |h| ≤ ½∫|∂_kh|dz_k, k = 1,2,3, and Cauchy–Schwarz) gives ½Vol(𝖪) ≤ ∫N ≤ ((5/8)Area(∂𝖪))^{3/2}. Since (5/8)³·4 < 1,

    (A.5)  Vol(𝖪)^{2/3} ≤ Area(∂𝖪).

*(iii) Conclusion.* Let 𝖺 be the infimum of Area(F^{-1}(θ)) over the regular values θ ∈ (0,5t). If 𝖺 = 0 there is nothing to prove (m_3 > 0). Otherwise choose a regular value θ_0 with Area(F^{-1}(θ_0)) ≤ 2𝖺, and for σ ∈ [0,2t] put θ(σ) := θ_0−σ if θ_0 ≥ 3t, θ(σ) := θ_0+σ if θ_0 < 3t (so θ(σ) ∈ (0,5t)), and let 𝖪(σ) be the
region between the levels θ_0 and θ(σ). Let 𝖵(σ) := Vol(𝖪(σ)∩{∇̄F ≠ 0}), A(σ) := Area(F^{-1}(θ(σ))), e(σ) := ∫_{F^{-1}(θ(σ))}|∇̄F|. By the coarea formula 𝖵 is absolutely continuous with 𝖵' = ∫_{F^{-1}(θ(σ))}|∇̄F|^{-1} > 0, and ∫_0^{2t}e ≤ 𝖣. For almost all σ, by (A.5) and the choice of θ_0,

    𝖵^{2/3} ≤ 2𝖺 + A ≤ 3A,    A² ≤ e𝖵',    so  𝖵^{4/3}/𝖵' ≤ 9e.

Hence t² ≤ ∫_t^{2t}𝖵^{4/3}/𝖵' · ∫_t^{2t}𝖵'/𝖵^{4/3} ≤ 9𝖣·3𝖵(t)^{-1/3}, that is 𝖵(t) ≤ (27𝖣/t²)³. Then t𝖺 ≤ ∫_0^tA = ∫_{𝖪(t)}|∇̄F| ≤ (𝖣𝖵(t))^{1/2} ≤ 27^{3/2}𝖣²t^{-3}, and

    Area(F^{-1}(θ_0)) ≤ 2𝖺 ≤ 2·27^{3/2}(24000π)²t^{-2}m_3² ≤ 2·10¹²t^{-2}m_3².  ∎

### A.6 A smooth enclosure: (I7)

Let O ⊃ Z be the given neighbourhood; choose t > 0 so small that {dist(·,Z) ≤ 2t} ⊂ O is compact (N is complete) and Vol{dist(·,∂Z) < t} ≤ (5/2)tB. The function ζ := max(0,1−dist(·,Z)/t) is Lipschitz with compact support, ζ = 1 on Z, and |∇ζ| ≤ 1/t almost everywhere, ∇ζ = 0 almost everywhere outside {0 < dist(·,Z) < t} ⊂ {dist(·,∂Z) < t}
(a shortest path from a point outside Z to Z ends on ∂Z). So ∫|∇ζ| ≤ (5/2)B. Mollify: there is ζ̃ ∈ C_c^∞(O), |ζ̃−ζ| < ⅛, ∫|∇ζ̃| ≤ 3B. By the coarea formula and Sard's theorem there is a regular value t' ∈ (¼,¾) with Area{ζ̃ = t'} ≤ 6B. Z' := {ζ̃ ≥ t'} has the required properties. ∎
