## 3. Lower bound for rule (a) (no Penrose-type inequality is assumed)

Rescaled units throughout (∂X = S_1, masses ~ r²), δ = Euclidean metric. If a > |b| put v := b/a, γ := (1−|v|²)^{-1/2} and

    m_* := V √(a² − |b|²) = V a/γ.

**Theorem 3.1 (dichotomy).** Let a > |b| and ε ∈ (0,1/4). There are r_ε > 0 and C_ε < ∞, depending only on (g,K) near p and on ε, such that for
0 < r < r_ε every X ∈ 𝒳_r (one-ended by definition; otherwise any topology, orientable or not, any decay rate q > 1/2) satisfies E ≥ |P| and at least one of

 (A) m(X) ≥ (1−ε) m_* r²;
 (B) int X contains a smooth closed connected embedded surface of area ≤ C_ε r⁴ that separates ∂X from infinity.

**Corollary 3.2.** For every (g,K) as in Section 0, lim_{r→0} m_B^{(a)}(S_r)/Vol_g(B_r(p)) = √(μ(p)² − |J(p)|²).

*Proof of the corollary.* Let a > |b|. If ∂X is outer-minimizing, every surface as in (B) has area ≥ |S_1|_{γ_r} = 4π + O(r²). This is larger than C_ε r⁴ for small r, so
(A) holds, i.e. m ≥ (1−ε)V√(a²−|b|²) r³ in the original units. As Vol_g(B_r(p)) = Vr³(1+O(r²)), the liminf is ≥ (1−ε)√(a²−|b|²) for every ε. Theorem 2.1
gives the limsup. If a = |b|, the limit is 0 by Theorem 2.1 and m(X) ≥ 0. ∎

(*Variants of rule (a).* The limit is the same if "separates ∂X from infinity" is replaced by "is homologous to ∂X", because the surface constructed in Step 5(iv) of Section 3.4 bounds, together with ∂X, a compact domain; and also if ∂X is required to be strictly outer-minimizing, because this class is smaller and contains the exteriors of Theorem 2.1.)

The plan follows the large-sphere solution of Physics Commons PC-9558 (Xinyi Bai, issue #6081, cited below as [B]; accepted there "with the status AI-checked", that is, not refereed by a person as far as I know): fill S_1 by a DEC ball that contains almost all of its
mass as a dust ball at rest; then a mass inequality with matter term (Jang graph plus harmonic functions) either sees the dust, which gives (A), or the dust is hidden behind a surface of
area O(m²), which gives (B). New here are the fill-in for small spheres (3.1), a short device that makes the DEC strict (Lemma 3.5), and the bookkeeping of
constants in the present situation (3.4). The modules of [B] that are used are stated, in the present normalization and slightly shortened, as (I1)–(I7) in 3.3 with their lemma numbers in [B]; condensed proofs are given in Appendix A.
No Penrose-type inequality and no other open statement is assumed; what is imported without proof are the published theorems listed at the end of 3.3. The result is purely asymptotic: the thresholds r_ε that come out of the proof are extremely small.

Notation: γ alone is the Lorentz factor; only in the triples "(γ,P,ω)" of (I1), (I2), Step 1 it is the induced metric. D is the region in (F3); the operator of Section 1 is always written D(k).
Some letters have a second meaning in one place, where it is explained: κ (a parameter in 3.1, K(n,n) in Section 2, the tangential part of K in A.1, a slope in A.4), C (a constant, and a vector function in the proof of Prop. 3.3), R (the radius 1/ℓ in 3.4, and the scalar curvature),
ρ_0 and η_0 (3.1 and A.2), a and b (μ(p), J(p), and coefficients in A.2). The constant c_ε occurs in Section 2 only.

### 3.1 The fill-in

L_v is the symmetric linear map of R³ equal to γ on Rv and to 1 on v^⊥ (so |y| ≤ |L_v y| ≤ γ|y| and det L_v = γ). Fix a radial σ_0 ∈ C_c^∞(B_{1/2}), σ_0 ≥ 0, ∫σ_0 = 1,
C_0 := sup σ_0, and a smooth nondecreasing step θ_0: R → [0,1], θ_0 = 0 on (−∞,0], θ_0 = 1 on [1,∞), θ_0' ≤ 2. Put ρ_0 := ½ e^{−4/(1−|v|)}.

**Proposition 3.3.** Let a > |b|, ε ∈ (0,1/4). For all small r there is a smooth data set (g_-,K_-) on the closed unit ball with

 (F1) μ > |J| everywhere; on S_1 (outward normal) it induces exactly (γ_r, H_r, P_r, ω_r);
 (F2) ¾(1−|v|)δ ≤ g_- ≤ 2γ²δ, and (9/10)δ ≤ g_- ≤ (11/10)δ for |y| ≥ 0.55;
 (F3) on D := {y : |L_v y| ≤ ρ_0/2} ⊂ B_{1/4} we have K_- = 0 and, with X = L_v y,  R_{g_-} dV_{g_-} ≥ 16π(1−ε/8) m_* r² · ρ_0^{-3} σ_0(X/ρ_0) dX.

*Proof.* **Parameters.** Let χ be a smooth radial cutoff, χ = 0 for s ≤ 0.59, χ = 1 for s ≥ 0.66, V_χ := ∫_{|y|≤0.7} χ dy. For λ ∈ (0,1/10), κ ∈ (0,1) put
χ_1(s) := κ + (1−κ)θ_0(2(s−1+λ)/λ), so χ_1 = κ for s ≤ 1−λ and χ_1 = 1 for s ≥ 1−λ/2, and M(s) := 4π∫_s^1 (1−χ_1) t² dt. Define

    (3.1)  m_1 := γ^{-1} { a [V − 4π∫_{0.7}^1 χ_1 s² ds − κV_χ] − γ²κ [(0.7)³V − V_χ] }.

For λ,κ → 0 we have m_1 → Va/γ = m_*. Fix λ,κ (depending on a,|v|,ε only) with m_1 ≥ (1−ε/8)m_*. All tensors below are then fixed; only powers of r vary, and C does not depend on r.
Let ρ(X) := m_1 ρ_0^{-3}σ_0(X/ρ_0) + κη_0(|X|), with a cutoff η_0 ≥ 0, η_0 = 1 on [0,γ], η_0 = 0 on [2γ,∞), and let U(X) := ∫ρ(X')|X−X'|^{-1}dX'. U is smooth, radial, positive, −ΔU = 4πρ.

**Outer zone 0.7 ≤ s ≤ 1.** Write g_r = δ + r²g_2 + r³g_3, K_r = rK_0 + r²K_1 + r³K_2 with g_3, K_2 smooth in (y,r). Let ζ be a cutoff, ζ = 1 for s ≥ 0.9, ζ = 0 for s ≤ 0.7, f := ζq, and

    u := 2aM/s,   B := 3Mb/s²,   C := 4πs(χ_1−1)b + B,   k'' := (C·n)n⊗n + B^T⊗n + n⊗B^T,
    g_- := δ + r²(h_2 − df⊗df + u ds⊗ds) + r³ζg_3,    K_- := r Hess f + r²(K_1 + k'') + r³ζK_2.

For s ≥ 1−λ/2 this is (g_r,K_r), because M = 0 and ζ = 1 there; so the data on S_1 are the required ones. By (1.4), L(u ds⊗ds) = 2s^{-2}(su)' = 16π(χ_1−1)a, and D(k'') = 8π(χ_1−1)b
(this is the family k'' of Section 2 with A = 0, Φ = 8πbM). With (1.1) and (1.2),

    (3.2)  μ = r²χ_1 a + O(r³),   J = r²χ_1 b + O(r³),   so  μ − |J| ≥ r²κ(a−|b|) − Cr³.

**Inner zone |y| ≤ 0.7.** On R×B_{2γ} consider the static metric 𝐠 := −(1−2r²U)dT² + (1+½r²U)⁴|dX|² and the slice T = τ(X) := β(|X|) v·X,
β(t) := θ_0(log(t/ρ_0)/log(1/(2ρ_0))). So τ = 0 for |X| ≤ ρ_0 and τ = v·X for |X| ≥ ½. Since tβ'(t) ≤ 2/log(1/(2ρ_0)) = (1−|v|)/2,

    |∇τ| ≤ |v|(β + |X|β') ≤ (1+|v|)/2,    1 − |∇τ|² ≥ ¾(1−|v|).

Let (g_S,K_S) be the data induced on the slice (K = 𝐠(𝐃n,·), n the future normal), pulled back to {|y| ≤ 0.7} by X = L_v y. The Einstein tensor of 𝐠 is 8πr²ρ dT⊗dT + O(r⁴), and
n(T) = (1−|∇τ|²)^{-1/2} + O(r²), so the Gauss and Codazzi equations 16πμ = 2G(n,n), 8πJ = G(n,·) give

    (3.3)  μ = r²ρ/(1−|∇τ|²) + O(r⁴),  |J| = |∇τ|μ + O(r⁴),  so  μ − |J| = r²ρ/(1+|∇τ|) + O(r⁴) ≥ ½r²κ − Cr⁴,

because ρ ≥ κ on |X| ≤ γ. For |y| ≥ ½ the slice is T = v·X. Under the Lorentz map T = γ(t+v·y), X = L_v y + γvt it is {t=0}. Hence there g_S = δ + r²h_3 + O(r⁴), K_S = r²k_3 + O(r⁴), where
(h_3)_ij = 𝔥_ij and (k_3)_ij = ½(∂_t𝔥_ij − ∂_i𝔥_0j − ∂_j𝔥_0i) at t = 0, 𝔥 := 2U(X)(dT²+|dX|²). These formulas define smooth tensors on the whole ball |y| ≤ 0.7, and there

    (3.4)  L(h_3) = 16πγ²ρ(L_v y),    D(k_3) = 8πγ²ρ(L_v y) v.

**Gluing zone 0.55 ≤ s ≤ 0.7.** Here χ_1 = κ. Put h_out := h_2 + u ds⊗ds, k_out := K_1 + k'', h_0 := χh_out + (1−χ)h_3, k_0 := χk_out + (1−χ)k_3, and
e(y) := χκa + (1−χ)γ²ρ(L_v y). Since b = av, L(h_0) = 16πe + F_0 and D(k_0) = 8πe v + F_1 with F_0, F_1 smooth and supported in {0.59 ≤ s ≤ 0.66} (terms with derivatives of χ).

*All ten moments vanish.* h_out and h_3 are even in y, k_out and k_3 are odd (U is radial, K_1 is linear in y). So F_0 and F_1 are even, and ∫y_iF_0 = 0, ∫y×F_1 = 0. Next, extend h_0 by h_3 to B_{0.7} and
use the divergence theorem. The flux of h_2 through S_{0.7} is 16πa(0.7)³V, that of u ds⊗ds is 4πs²·2u/s = 16πaM(0.7). Their sum is 16πa[V − 4π∫_{0.7}^1χ_1s²ds]. On the other hand
∫_{B_{0.7}} e = κaV_χ + γm_1 + γ²κ[(0.7)³V − V_χ], since 1−χ = 1 on the support of the dust term and det L_v = γ. By (3.1) the two agree, so ∫F_0 = 0. The momentum fluxes are the same
with a replaced by b (for k'': (8π/3)s²B = 8πMb), so ∫F_1 = ½v∫F_0 = 0.

By Lemma 3.4 there are smooth symmetric h', k' with compact support in {0.55 < s < 0.7}, L(h') = −F_0, D(k') = −F_1. On the gluing zone put

    g_- := δ + r²(h_0+h') + (1−χ)(g_S − δ − r²h_3),    K_- := r²(k_0+k') + (1−χ)(K_S − r²k_3),

and (g_-,K_-) := (g_S,K_S) for s ≤ 0.55. The pieces fit smoothly, and in the gluing zone

    (3.5)  μ = r²e + O(r⁴),  J = r²e v + O(r⁴),  so  μ − |J| ≥ r²(1−|v|)κ min(a,γ²) − Cr⁴.

(F1) follows from (3.2), (3.3), (3.5) for small r. For (F2): if s ≥ 0.55, g_- = δ + O(r²); otherwise g_S = L_v^*[(1+½r²U)⁴|dX|² − (1−2r²U)dτ²] lies between
(1−|∇τ|²)|dX|² ≥ ¾(1−|v|)|dy|² and (1+½r²U)⁴|dX|² ≤ 2γ²|dy|². For (F3): on |X| ≤ ρ_0 we have K_S = 0 and g_S = ψ⁴|dX|², ψ = 1+½r²U ≥ 1, so R dV = −8ψΔψ dX = 16πr²ρψ dX ≥ 16πr²m_1ρ_0^{-3}σ_0(X/ρ_0)dX. ∎

(`checks/check_fillin.py` verifies (3.4), the sources and fluxes of the depletion tensors, (3.2) and (3.3) with the exact nonlinear constraints, and the ten moments for random data. It does not construct (h',k'); the
reviewer's independent script `reviews/lower_a_checks/c4_fillin_end_to_end.py` does, and tests (3.5) and the whole fill-in with the exact constraints.)

**Lemma 3.4 (compactly supported solver; [B, Lemma 3.1]).** Let 𝒜 = {0.55 < |y| < 0.7}, F_0 ∈ C_c^∞(𝒜), F_1 ∈ C_c^∞(𝒜;R³) with ∫F_0 = ∫y_iF_0 = 0, ∫F_1 = ∫y×F_1 = 0. Then L(h) = F_0 and D(k) = F_1 have
solutions h,k ∈ C_c^∞(𝒜; Sym²).

*Proof.* On a ball B ⊂ 𝒜 let 𝓑: C_c^∞(B) → C_c^∞(B;R³) be Bogovskii's operator, div 𝓑φ = φ if ∫φ = 0. Given F_1 ∈ C_c^∞(B;R³) with zero moments put T_ij := (𝓑F_{1,i})_j, a_k := ½ε_kij T_ij. Then ∂_jT_ij = F_{1,i} and
2∫a_k = ∫(y×F_1)_k = 0, so M_kl := (𝓑a_k)_l satisfies ∂_lM_kl = a_k. With W_lk := −2M_kl + (tr M)δ_kl and C_ij := ε_jlm∂_lW_im we have ∂_jC_ij = 0 and ½ε_kijC_ij = a_k (`checks/check_fillin.py`, item (9)). So π := T − C is symmetric with
∂_jπ_ij = F_{1,i}, and k := π − ½(tr π)δ solves D(k) = F_1. Given F_0, put w_0 := 𝓑F_0; then ∫w_0 = −∫yF_0 = 0. Subtract curl(cϕ), with ϕ ∈ C_c^∞(B), ∫ϕ = 1 and a suitable vector c, to get div w = F_0, ∫w = 0, ∫y×w = 0. Solve
∂_jh̃_ij = w_i with h̃ symmetric as before; h := h̃ − ½(tr h̃)δ has L(h) = ∂_i∂_jh̃_ij = F_0. For 𝒜: cover the supports by finitely many balls in 𝒜 with connected union, split F_i by a partition of unity, and move the moments of the
pieces along a spanning tree of overlapping balls by functions supported in the overlaps. This is possible because 1,y_1,y_2,y_3, and also the six Killing fields of R³, are linearly independent on every open set. ∎

### 3.2 Exteriors: strict DEC and E ≥ |P|

*Conformal change* ([B, Lemma 3.2]; `checks/check_fillin.py`, item (7)). For g̃ = u⁴g, K̃ = u²K, u > 0: 16πμ̃ = 16πu^{-4}μ − 8u^{-5}Δ_gu, 8πJ̃ = 8πu^{-2}J + 4u^{-3}K(∇u,·), hence

    (3.6)  16π(μ̃ − |J̃|_{g̃}) ≥ 16πu^{-4}(μ − |J|_g) + 8u^{-5}(−Δ_gu − |K|_g|∇u|_g).

If u = 1 on a surface, then γ, P, ω do not change there and H̃ = H + 4∂_νu.

**Lemma 3.5.** Let (N,g,K) be smooth, connected, complete, one-ended, asymptotically flat (rate q > ½), ∂N compact and connected or empty. There is a bounded smooth w > 0 on N with −Δ_gw > |K|_g|∇w|_g, w = O_2(|y|^{-3/4}),
Δ_gw and |K||∇w| ∈ L¹, and, if ∂N ≠ ∅, w constant on ∂N with ∂_νw < 0 (ν pointing into N).

*Proof.* Let q_1 := min(q,¾) and let ρ_2 > 0 be smooth with ρ_2 = |y|^{-2−2q_1} near infinity. As |K|² = O(|y|^{-2−2q}), Θ := 1 + sup|K|²/ρ_2 is finite. Let w_2 solve −Δw_2 = ρ_2, w_2 = 0 on ∂N, w_2 → 0 at infinity. It is the limit of
the solutions w_L on the complement of {|y| ≥ L} with zero boundary values, which increase with L by the maximum principle: for |y| ≥ ϱ (ϱ large) −Δ_g|y|^{-3/4} ≥ ⅛|y|^{-11/4} ≥ ⅛ρ_2, so w_L ≤ (ϱ^{3/4}max w_L + 8)|y|^{-3/4} there. If max w_L → ∞, then w_L/max w_L would converge along a sequence to a harmonic function with
values in [0,1], zero on ∂N and at infinity, that attains the value 1; this contradicts the maximum principle. So w_L is bounded and the limit exists. If ∂N ≠ ∅ let c be harmonic, c = 1 on ∂N, c → 0. Scaled Schauder
estimates give O_2(|y|^{-3/4}) for both. By the Hopf lemma ∂_νc < 0, so ∂_νw_1 < 0 on ∂N for w_1 := w_2 + N_0c with a large constant N_0 (w_1 := w_2 if ∂N = ∅). Put w := Θ^{-1}(1 − e^{−Θw_1}). Then

    −Δw − |K||∇w| = e^{−Θw_1}(ρ_2 + Θ|∇w_1|² − |K||∇w_1|) ≥ e^{−Θw_1}(ρ_2 − |K|²/(4Θ)) > 0.

Δw = O(ρ_2 + |y|^{-7/2}) and |K||∇w| = O(|y|^{-q−11/4}) are integrable. ∎

For X ∈ 𝒳_r, w from Lemma 3.5 on X and η > 0 put u_η := (1+ηw)/(1+ηw|_{∂X}) and X_η := (X, u_η⁴g_X, u_η²K_X). By (3.6) and Lemma 3.5:

    (3.7)  X_η has strict DEC; its data on ∂X are (γ_r, H_η, P_r, ω_r) with H_η < H_r; it is AF with rate q_1, μ,J ∈ L¹;
           (E_η,P_η) = (1+ηw|_{∂X})^{-2}(E + ηc_w/2π, P) in the rescaled end chart (1+ηw|_{∂X})^{-2}y (note u_η → (1+ηw|_{∂X})^{-1} at infinity),  c_w := lim ∮_{S_ϱ}(−∂_νw) (finite, since Δw ∈ L¹);   g_{X_η}/g_X → 1 uniformly as η → 0.

**Proposition 3.6.** For all small r (depending on (g,K) near p only; here a ≥ |b| is arbitrary) every X ∈ 𝒳_r satisfies E ≥ |P|. Also E_η ≥ |P_η| for all η > 0.

*Proof.* Let r be so small that H_r > 0 and the DEC holds on B_r(p). The ball (B̄_1,g_r,K_r) has the DEC and the same four data as X. By (I1) it can be changed near S_1 to DEC data that are strict near S_1 and induce (γ_r,(1−c)H_r,P_r,ω_r), with
c > 0 so small that (1−c)H_r > H_η (c depends on η and X; this is harmless, since the threshold for r only uses H_r > 0 and the DEC on B_r(p)). By (I2) it can be glued to X_η: we get a smooth complete one-ended asymptotically flat DEC data set with energy-momentum (E_η,P_η). The spacetime positive mass theorem [HKK, Theorem 1.1] gives E_η ≥ |P_η|, that is
E + ηc_w/2π ≥ |P|. Let η → 0. ∎

### 3.3 Imported modules

All from [B] = Xinyi Bai, solution of Physics Commons PC-9558, https://github.com/OpenRSI-Foundation/physics-commons/issues/6081, text at https://github.com/wwwbxy123/physics-commons-solutions/tree/38639f5d5bebcfd1addcda90af5788a62f5844fe/pc-9558
(accepted there with the status AI-checked; not refereed by a journal), with its numbering. In [B] μ and J carry the
factor 8π; the statements below use our normalization. Proofs: Appendix A. The hypotheses are verified where the modules are applied: (I1) in Prop. 3.6, (I2) in Prop. 3.6, in Step 1 and in Remark 5 of Section 4.6, (I3) in Steps 2 and 3, (I4) in Step 2, (I5) and (I6) in Steps 3 and 4,
(I7) in Steps 4 and 5(iii).

* **(I1)** [B, Lemma 5.1(2)]. Smooth DEC data on N with compact boundary Σ, H > 0 for the outward normal, U ⊃ Σ open, c_0 > 0. Then there are smooth DEC data, unchanged off a compact subset of U, strict near Σ, inducing (γ,(1−c)H,P,ω) for a constant c ∈ (0,c_0).
 (In normal coordinates replace ds by N(s)ds in g and in K, with N' > 0 near Σ: R gains 2N^{-3}N'H, all errors are O(N−1) ≪ N'.)
* **(I2)** [B, Lemma 5.2]. Two smooth DEC data sets M_± with common compact boundary Σ, strict DEC near Σ on both sides, equal (γ,P,ω) and H_- > H_+ (normal from M_- to M_+). For every neighbourhood of Σ, M_-∪_ΣM_+ carries smooth DEC data ĝ,K̂ which agree with
 the given data off a compact subset of it, with (9/10)g_± ≤ ĝ ≤ (11/10)g_±. (Mollify at scale σ in the normal direction: 16πμ gains 2(H_-−H_+)φ_σ; the quadratic errors carry θ(1−θ) ≤ σφ_σ.)
* **(I3)** [B, Prop. 3.3, Mode B]. Two smooth DEC data sets (g_i,K_i) on R³∖B_{r_0}, g_i−δ = O_2(|x|^{-q}), K_i = O_1(|x|^{-q−1}), q ∈ (½,1), μ_i,J_i ∈ L¹, E_2−E_1 > |P_2−P_1|. For every large Λ there are smooth DEC data on {2Λ/5 ≤ |x| ≤ Λ}, equal to (g_1,K_1) for
 |x| ≤ 9Λ/20 and to (g_2,K_2) for |x| ≥ 9Λ/10, strict for 9Λ/20 < |x| < 9Λ/10, with (9/10)δ ≤ g ≤ (11/10)δ; for |x| ≥ 7Λ/10 they are (u_3⁴g_2,u_3²K_2), u_3 radial, ½ ≤ u_3 ≤ 1, u_3' ≥ 0. (Conformal cushions of size 1/Λ, cutoff, Lemma 3.4; quadratic errors O(Λ^{-2q}) ≪ Λ^{-1}.)
* **(I4)** [B, Lemma 4.1]. The slice T = v'·X, |v'| < 1, of isotropic Schwarzschild of mass m_0, in the coordinates X = L_{v'}x, is vacuum on {|X| ≥ 10m_0}, AF with rate 1, and has (E,P) = γ'm_0(1,v'). If s_1 ≥ 10m_0 and s_2 ≥ e^{4/(1−|v'|)}s_1, there is a slice, vacuum on {|X| ≥ 10m_0}, that
 coincides with it for |X| ≤ s_1 and with T = 0 for |X| ≥ s_2; its metric is ≥ ¾(1−|v'|)|dX|² on {|X| ≥ 10m_0}. (The same logarithmic bend as above.)
* **(I5)** [B, Prop. 6.1]. Let (M̃,g'',K'') be smooth, connected, complete, without boundary, one-ended, with strict DEC. In an end chart Y let, for some m_3 > 0 and R_3 ≥ 20m_3+10, K'' = 0 for |Y| ≥ 7R_3/10, the spheres |Y| = ϱ have H > 0 for ϱ ≥ 4R_3/5, and
 g'' = ψ⁴δ, ψ = 1 + m_3/(2√(|Y|²+1)), for |Y| ≥ 9R_3/10. Let η_m > 0. Then there are
 – a smooth connected orientable one-ended M_* with compact boundary and a smooth proper map π: M_* → M̃, a finite-to-one local isometry on int M_* for g_* := π^*g'' and an isometry over {|Y| > R_3};
 – a continuous ρ_* > 0 on M_* with ∫|ρ_* − 16π(μ''−|J''|)∘π| dV_{g_*} < η_m;
 – an open connected U_0 ⊂ int M_*, U_0 ⊃ {|Y| > R_3}, and f ∈ C^∞(U_0), |f| → ∞ at ∂U_0, f = O_2(|Y|^{-1/2}) at infinity, with ḡ := g_* + df⊗df complete on U_0 (so ḡ_ij = ψ⁴δ_ij + O(|Y|^{-3}) at infinity);
 – ḡ-harmonic functions u^1,u^2,u^3 on U_0, u^i = Y^i + O_2(1) at infinity, |∇̄u^i| → 0 as |f| → ∞, with

        16πm_3 ≥ ¼∫|∇̄²u^i|²/|∇̄u^i| dV_ḡ + ∫ρ_*|∇̄u^i| dV_ḡ    (i = 1,2,3).

 (Pass to a cover/exterior region with H_2(M_*,∂M_*) = 0 by [HKK, Prop. 2.1]. The map π is not in the statement of that proposition but comes from its proof, which consists of finitely many cuts along closed MOTS and MITS (for a chosen normal, a closed surface Σ is a MOTS if H + tr_ΣK = 0 and a MITS if H − tr_ΣK = 0), passages to
 two-fold covers, and restrictions to the component of the chosen end; under strict DEC no approximating data are needed. Hence π is proper, a finite-to-one local isometry on the interior, an isometry over the chosen end, and ∂M_* consists of
 spheres that are MOTS or MITS up to a small change of K near them, with the good sign (Section A.4 of the appendix). On M_* solve Jang's equation; ḡ satisfies the Schoen–Yau identity R_ḡ ≥ ρ_* + 2|q|² − 2div q; insert this in 16πm_3 ≥ ∫(|∇̄²u|²/|∇̄u| + R_ḡ|∇̄u|) [HKK, Theorem 1.2 with k = 0, cylindrical ends capped], and absorb
 the divergence by 2|q||∇̄|∇̄u|| ≤ 2|q|²|∇̄u| + ½|∇̄²u|²/|∇̄u|.)
* **(I6)** [B, Prop. 7.1], after Dong–Song. In (I5) let G^{ij} = ḡ(∇̄u^i,∇̄u^j), F = Σ(G^{ij}−δ^{ij})². For t ∈ (0,1/80] there is a regular value τ_0 ∈ (0,5t) of F with Area_ḡ(F^{-1}(τ_0)) ≤ 2·10¹² t^{-2}m_3².
 (∫_{F<5t}|∇̄F|² ≤ C t m_3 by the Hessian term; on {F < 5t} the map (u^1,u^2,u^3) is almost a local isometry to R³, so Vol^{2/3} ≤ Area holds for regions between levels; then the coarea formula.)
* **(I7)** [B, Lemma 8.1]. N a complete Riemannian 3-manifold, Z ⊂ N compact, B > 0, Vol{dist(·,∂Z) < t} ≤ (5/2)tB for all small t. Then every neighbourhood of Z contains a compact smooth domain Z' with Z ⊂ int Z', Area(∂Z') ≤ 6B. (Coarea formula for a mollified 1−dist(·,Z)/t.)

Published theorems behind these modules: [HKK] Hirsch–Kazaras–Khuri, J. Differential Geom. 122 (2022), arXiv:2002.01534 (Theorems 1.1, 1.2, Prop. 2.1 and its proof); Eichmair arXiv:0711.4139 (Perron's method, almost minimizing boundaries; its Appendix A is also used in Section 4.3) and arXiv:1206.2553, Eichmair–Metzger arXiv:1205.4301, Appendix A
(Jang's equation); Costabel–McIntosh arXiv:0808.2614 (Bogovskii's operator). The proof of [HKK, Prop. 2.1] uses in addition: the existence of a closed MOTS between an outer trapped and an outer untrapped boundary, Eichmair–Galloway–Pollack arXiv:1204.0278, Theorem 4.2,
for inner barriers that are not strict Andersson–Metzger arXiv:0708.4252, Theorem 5.1 (outermost: Theorem 7.3 with Remark 7.4 there) and Eichmair arXiv:0805.4454, Remark 4.1 (outer barriers have to be strict in these theorems; this is arranged in A.4); and the topology of data sets whose boundary consists of outermost MOTS and MITS, Andersson–Dahl–Galloway–Pollack arXiv:1508.01896 (the argument in the proof of Theorem 1.2, as reorganized in [HKK]). The statements used were checked in the sources. The idea of (I6) is due to Dong–Song arXiv:2302.07414: for nonnegative scalar curvature they bound the area of a level set of F by C(m/t²)² (statement seen in the source). The density theorem used in [B] to make the DEC strict is not needed here (Lemma 3.5).

### 3.4 Proof of Theorem 3.1

**Units and constants.** From now on lengths are divided by ℓ := m_*r² (*mass units*); masses are divided by ℓ too. S_1 becomes S = ∂B_R in R³_x, R = 1/ℓ = 1/(m_*r²), and Prop. 3.3 gives a fill-in of B̄_R with (F1), (F2), and on D = {|L_vx| ≤ ρ_0R/2} ⊂ B_{R/4}, with ξ := L_vx (this coordinate was called X in 3.1; in this subsection X is the exterior):
K_- = 0, R_{g_-}dV_{g_-} ≥ 16π(1−ε/8)σ_R(ξ)dξ, σ_R(ξ) := (ρ_0R)^{-3}σ_0(ξ/(ρ_0R)). Put

    t_0 := (ε/8)²/5,   A_0 := 2·10¹² t_0^{-2},   c_1 := 12/(1−|v|),   V_0 := (C_iso c_1A_0)^{3/2},

where C_iso is the constant of the relative isoperimetric inequality min(|Z|,|B∖Z|)^{2/3} ≤ C_iso Per(Z;B) in Euclidean balls B (scale invariant). These depend only on |v| and ε. Let r_ε be so small that for r < r_ε Prop. 3.3 and Prop. 3.6 apply and

    (3.8)  R ≥ 4V_0,    C_0γV_0(ρ_0R)^{-3} ≤ ε/16.

Let r < r_ε and X ∈ 𝒳_r. E ≥ |P| is Prop. 3.6. Assume that (A) fails: m_X := √(E²−|P|²) < 1−ε in mass units. We prove (B).

**Step 1 (corner).** By (3.7) and Prop. 3.6 choose η > 0 with m_η := √(E_η²−|P_η|²) < m_X + ε/8 and (9/10)g_X ≤ g_{X_η} ≤ (11/10)g_X. The fill-in and X_η have strict DEC, the same (γ,P,ω) on S, and H_- = H_r > H_η. By (I2) we get smooth DEC data (ĝ,K̂) on
M̂ := B̄_R∪_SX, equal to (g_-,K_-) for |x| ≤ 0.9R and to X_η off a thin collar of S, with (9/10)g_± ≤ ĝ ≤ (11/10)g_±.

**Step 2 (outer end at rest).** Let m_2 := m_η + ε/8, E_2 := √(m_2²+|P_η|²) > E_η, v_2 := P_η/E_2, γ_2 := (1−|v_2|²)^{-1/2} = E_2/m_2, A_2 := 12A_0/(1−|v_2|). In the (rescaled) end chart y of X_η from (3.7) glue M̂ by (I3), at radius Λ, to the boosted Schwarzschild data of mass m_2 and velocity v_2, whose energy-momentum is (E_2,P_η); the hypothesis of (I3) holds, because E_2−E_η > 0 and the momenta are equal (the rate used in (I3) is q_1 ∈ (½,¾] from (3.7); the Schwarzschild data have rate 1). Then
replace these for |y| ≥ 0.9Λ by the bent slice of (I4), with Y = L_{v_2}y and s_1 = 2γ_2Λ (for |y| ≤ Λ we have |Y| < s_1). Choose Λ so large that also: Λ ≥ (40/3)A_2^{3/2} (then also 0.9Λ ≥ 10m_2, because m_2 < 1, so that (I4) applies); the collar of S lies in the complement of {|y| ≥ Λ/5}; (9/10)|dy|² ≤ ĝ ≤ (11/10)|dy|² for |y| ≥ Λ/5.
The result (M̃,g̃,K̃) has the DEC, K̃ has compact support, and near infinity it is the static slice of mass m_2: energy m_2, momentum 0.

**Step 3 (strict DEC, exact end).** Apply Lemma 3.5 to (M̃,g̃,K̃), with w̃. For small η' > 0 the data g' := (1+η'w̃)⁴g̃, K' := (1+η'w̃)²K̃ have strict DEC by (3.6), K' = 0 near infinity, momentum 0, energy < m_3 := m_2 + ε/8, and g̃ ≤ g' ≤ (11/10)g̃. By (I3), now with the rate ¾, glue them in the
chart Y, at a very large radius R_3 ≥ 20m_3+10, to (ψ⁴|dY|²,0), ψ = 1+m_3/(2√(|Y|²+1)), which has strict DEC and energy m_3. The result (M̃,g'',K'') satisfies the hypotheses of (I5): strictness is clear, and for |Y| ≥ 7R_3/10, g'' = (u_3ψ)⁴|dY|² with
H = 2(u_3ψ)^{-3}ϱ^{-1}(u_3ψ+2ϱ(u_3ψ)') ≥ 2(u_3ψ)^{-3}ϱ^{-1}u_3(ψ−m_3/ϱ) > 0. Moreover:

 (a) m_3 = m_η + ε/4 < m_X + 3ε/8 < 1 − 5ε/8;
 (b) g'' ≥ ½g_X on X∩{|y| ≤ 9Λ/20}; g'' ≥ ½(1−|v|)|dx|² on B̄_R and g'' ≤ 2|dx|² for 0.9R ≤ |x| ≤ R; g'' ≥ ½(1−|v_2|)|dy|² for |y| ≥ Λ/5 and g'' ≤ 2|dy|² for Λ/5 ≤ |y| ≤ 2Λ/5;
 (c) on D: K'' = 0 and R_{g''}dV_{g''} = (u²R_{g_-} − 8uΔ_{g_-}u)dV_{g_-} ≥ R_{g_-}dV_{g_-} ≥ 16π(1−ε/8)σ_R(ξ)dξ, with u = 1+η'w̃ ≥ 1, −Δu ≥ 0.

(In (b), {|y| ≤ c} means the complement of {|y| > c}; the factors are products of at most three factors 9/10 or 11/10 with those of (F2), (I4).)

**Step 4 (Jang graph).** Apply (I5) with η_m := πε/2 and (I6) with t = t_0 ≤ 1/80. We get τ_0 < 5t_0 with Area_ḡ(F^{-1}(τ_0)) ≤ 2·10¹²t_0^{-2}m_3² ≤ A_0. Let W := {F < τ_0} ⊂ U_0 and Z := M̃∖π(W).
F → 0 at infinity, and F → 3 where |f| → ∞. So W contains {|Y| > S_0} for some S_0, the closure of W lies in U_0, and ∂W = F^{-1}(τ_0) is a compact smooth surface with Area_{g_*}(∂W) ≤ Area_ḡ(∂W) ≤ A_0. π(W) is open, so Z is compact.
If z ∈ ∂Z, then z = lim π(w_k), w_k ∈ W; as π is proper, w_k → w ∈ W̄ along a subsequence, and π(w) = z ∉ π(W) gives w ∈ ∂W. So ∂Z ⊂ π(∂W). ∂W is a compact subset of U_0 ⊂ int M_*, so for t < dist_{g_*}(∂W,∂M_*) a g''-geodesic of length < t starting at π(w), w ∈ ∂W, lifts to one starting at w. (If ∂W = ∅, then W is open and closed in the connected M_*, so W = M_* and ∂M_* = ∅; as π is open and proper, it is onto. So Z = ∅, and Case 1 below applies.) Hence
{dist(·,∂Z) < t} ⊂ π{dist(·,∂W) < t} has volume ≤ 2tA_0 + O(t²) ≤ (5/2)tA_0. By (I7) there is a compact smooth domain Z_0 ⊃ Z with Area_{g''}(∂Z_0) ≤ 6A_0.

On W, |∇̄u^1|² = G^{11} ≥ 1−√F ≥ 1−√(5t_0) = 1−ε/8, so |∇̄u^1| ≥ 1−ε/8. Since dV_ḡ ≥ dV_{g_*} and π: W → π(W) is a surjective local isometry, (I5) gives

    (3.9)  16πm_3 ≥ (1−ε/8)∫_W ρ_* dV_{g_*} ≥ (1−ε/8)[ ∫_{π(W)} 16π(μ''−|J''|)dV_{g''} − πε/2 ].

**Step 5 (two cases).** If g'' ≥ c|dx|² on a region, then g''-areas of surfaces are ≥ c times Euclidean areas. By (b) the Euclidean area of ∂Z_0∩B_R is ≤ 2·6A_0/(1−|v|) = c_1A_0, so min(|Z_0∩B_R|,|B_R∖Z_0|) ≤ V_0 (Euclidean volumes).

*Case 1: |Z_0∩B_R| ≤ V_0.* Then D∖Z ⊂ π(W), and Z∩D has volume ≤ γV_0 in the coordinate ξ. By (c) and (3.8) the integral in (3.9) is ≥ 16π(1−ε/8)(1−C_0(ρ_0R)^{-3}γV_0) ≥ 16π(1−ε/8)(1−ε/16). Therefore
m_3 ≥ (1−ε/8)[(1−ε/8)(1−ε/16) − ε/32] > 1−5ε/8 (`checks/check_fillin.py`, item (8)), which contradicts (a). So Case 1 does not occur.

*Case 2: |B_R∖Z_0| ≤ V_0.* We build the surface in (B). Euclidean areas are denoted by ℋ².

(i) *Cut at a large sphere.* By Sard pick ϱ_1 ∈ (Λ/5,Λ/4) with S_{ϱ_1} = {|y| = ϱ_1} transverse to ∂Z_0, and Z^+ := Z_0∩{|y| > ϱ_1}. By (b), ℋ²(∂Z_0∩{|y| > ϱ_1}) ≤ A_2. As div(y/|y|) > 0, ℋ²(Z_0∩S_{ϱ_1}) ≤ A_2. So Z^+ ⊂ R³ has perimeter ≤ 2A_2 and volume ≤ A_2^{3/2} (isoperimetric
inequality, |Z^+|^{2/3} ≤ ½Per). By Fubini there is ϱ_2 ∈ (Λ/4,2Λ/5), S_{ϱ_2} transverse to ∂Z_0, with ℋ²(Z_0∩S_{ϱ_2}) ≤ (20/3)A_2^{3/2}/Λ ≤ ½, that is g''-area ≤ 1.

(ii) *Cross S.* Let [−2t_1,2t_1]×S be a g''-normal collar of S, ∂_s pointing into X, so thin that it lies in {|x| ≥ 0.9R}∪(X∖{|y| ≥ Λ/5}) and ∫|div ∂_s|dV_{g''} ≤ 1. Pick R' ∈ (0.9R,R) with {R' ≤ |x| ≤ R} ⊂ (−t_1,0]×S, and s_* ∈ (t_1,2t_1), such that S_{R'} and
Σ := {s_*}×S are transverse to ∂Z_0. The divergence theorem for x/R' on B_{R'}∖Z_0 gives ℋ²(S_{R'}∖Z_0) ≤ (3/R')V_0 + c_1A_0 ≤ 1 + c_1A_0 by (3.8), so the g''-area is ≤ 2(1+c_1A_0). The divergence theorem for ∂_s on the region between S_{R'} and Σ, outside Z_0, gives
Area_{g''}(Σ∖Z_0) ≤ 2(1+c_1A_0) + 6A_0 + 1.

(iii) *Smooth.* Let Z_1 := (Z_0∪B̄_R∪[0,s_*]×S)∖{|y| > ϱ_2}. It is compact, contains B̄_R∪[0,s_*]×S, and ∂Z_1 lies in the union of ∂Z_0, Σ∖int Z_0 and Z_0∩S_{ϱ_2}, compact surfaces with smooth boundary curves and total g''-area ≤ B_1 := (2c_1+12)A_0 + 4. So
Vol_{g''}{dist(·,∂Z_1) < t} ≤ (5/2)tB_1 for small t. By (I7) there is a compact smooth domain Z_2 with Z_1 ⊂ int Z_2, Z_2 ⊂ M̃∖{|y| ≥ 9Λ/20}, Area_{g''}(∂Z_2) ≤ 6B_1. Then ∂Z_2 ⊂ int X, and by (b) its g_X-area is ≤ 12B_1.

(iv) *Separate and connect.* Let E_∞ be the unbounded component of X∖Z_2 and N_1 the component of X∖E_∞ that contains ∂X. N_1 is a compact smooth domain, ∂N_1 = ∂X ⊔ S' with ∅ ≠ S' ⊂ ∂Z_2, and S' separates ∂X from infinity. X∖N_1 is connected because X is. If S' is not connected, join its components by thin tubes around
disjoint embedded arcs in X∖N_1, with additional area ≤ 1. The result is a smooth closed connected embedded surface in int X that separates ∂X from infinity and has g_X-area ≤ 12B_1+1 in mass units.

In the rescaled units of Section 0 this is (B) with C_ε := (12(2c_1+12)A_0+49) m_*². ∎

**Remarks.** 1. C_ε is enormous and r_ε is extremely small, but both are independent of X, and C_ε is independent of r; this is all that is used. 2. For rule (a) alternative (B) is impossible because its area is below |∂X|. For rule (b) it is the remaining problem: the surface in (B) need not have H ≤ |tr K|, and an area-minimizing enclosure may touch ∂X (rule (b) alone does not prevent this, see Remark 6 in Section 4.6). Section 4 excludes this for small r and for two classes of exteriors: those with R_g ≥ −c²r^{-6} at distance < r³/c from ∂X (original units), for every fixed c, and those whose metric is controlled in a collar of ∂X of width C r⁵.
3. A conditional version of Corollary 3.2 (under a spacetime Penrose inequality from a preprint) is in the public submission #14836 (accepted 2026-12-30), with a rate O(r⁴); the proof above does not use any Penrose inequality, and it gives no rate. The accepted submission #15207 proves for rule (a) the unconditional lower bound with the factor √(16π/𝒞) ≈ 7·10⁻⁹, from the spacetime Penrose inequality with a suboptimal constant of Allen–Bryden–Kazaras–Khuri (arXiv:2504.10641), and lists Corollary 3.2 as open. (Added in the preparation of this submission; the run did not see #15207.)

