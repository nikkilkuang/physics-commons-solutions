## 2. Upper bound (both rules)

**Theorem 2.1.** For both rules, limsup_{r→0} m_B(S_r)/Vol_g(B_r(p)) ≤ √(μ(p)² − |J(p)|²). In particular, for both rules admissible
exteriors exist for all small r, and the limit is 0 if μ(p) = |J(p)|.

More precisely, for each ε ∈ (0,1/4) there is r_ε > 0 such that for 0<r<r_ε the rescaled sphere has an exterior X_{r,ε} ∈ 𝒳_r, with the
strict DEC, ADM energy r²E_ε and momentum r²P_ε,

    E_ε = (V + c_ε) a + 8πε,   P_ε = (V + c_ε) b,   0 ≤ c_ε ≤ 4π∫_1^{1+ε} s² ds,

which contains no closed immersed surface on which H² = (tr K)² identically, and in which S_1 is strictly area outer-minimizing.

*Proof.* Fix smooth cutoffs ζ, ζ_ε: [1,∞) → [0,1], equal to 1 near s=1, ζ = 0 for s ≥ 3/2, ζ_ε = 0 for s ≥ 1+ε. Let 𝔼 = {|y| ≥ 1},
c_ε := 4π∫_1^∞ ζ_ε s² ds and η_ε(s) := a ζ_ε(s) + ε s^{-7/2}.

**Step 1 (metric part).** There is a smooth symmetric tensor h̃ on 𝔼 with

 (i) h̃^T = h_2^T and H'_{h̃} = H'_{h_2} on S_1;  (ii) L(h̃) = 16π η_ε;  (iii) h̃ = u ds⊗ds for s ≥ 3/2, with u = 2E_ε/s + O_k(s^{-3/2}) for all k
 (O_k(s^{-m}): the j-th derivatives are O(s^{-m-j}) for j ≤ k).

Let h_2^T denote the tangential part of h_2 (no ds components) and put h̃ := ζ h_2^T + u ds⊗ds. By (1.4), (i) and (ii) hold iff w := su solves

    2 ∂_s w = s^{-1} Δ_{S²} w + s² (16πη_ε − L(ζ h_2^T)),   w(1,·) = u_1 := H'_{h_2^T} − H'_{h_2} ∈ C^∞(S²).

In the variable τ = ½ log s this is the heat equation on S² with a smooth source and smooth initial value on a closed manifold, so there
is a unique solution, smooth on [1,∞)×S². For s ≥ 3/2 the source is the radial function 16πε s^{-3/2}; the mean value satisfies
w̄' = 8πε s^{-3/2}, so w̄ = w̄_∞ − 16πε s^{-1/2}, and w − w̄ solves the homogeneous heat equation, so it is O(e^{-2τ}) = O(s^{-1}) with
all derivatives ∂_τ, ∂_{S²}. This gives (iii) with some constant E_ε := w̄_∞/2. For s ≥ 3/2 the flux density (div h̃)(n) − ∂_n tr h̃
equals 2u/s, so its integral over S_s tends to 16πE_ε. By (i), (1.3) and the divergence theorem on 𝔼 and on B_1,

    16πE_ε = ∫_𝔼 L(h̃) + ∮_{S_1}[(div h_2)(n) − ∂_n tr h_2] = 16π∫_𝔼 η_ε + ∫_{B_1} L(h_2) = 16π(a c_ε + 8πε + V a).

**Step 2 (momentum part).** There is a smooth symmetric tensor k̃ on 𝔼 with

 (i) tr_{S_1} k̃ = tr_{S_1} K_1 and k̃(n,·)^T = K_1(n,·)^T on S_1;  (ii) D(k̃) = 8π ζ_ε(s) b;
 (iii) for s ≥ 3/2, k̃ is the Bowen–York tensor k_P = (3/2s²)[P⊗n + n⊗P − (P·n)(δ − n⊗n)] with P = P_ε.

For a symmetric tensor k write p = tr_{S_s} k, κ = k(n,n), ω = k(n,·)^T, k̂ = trace-free tangential part. In flat space

    (2.1)  D(k)_n = div_{S_s} ω + 2κ/s − p/s − ∂_s p,
    (2.2)  D(k)_A = ∂_s ω_A + (2/s) ω_A + D^B k̂_{AB} − D_A(κ + ½p).

Let p_1, ω_1 be the data of K_1 on S_1, α := (3/4π)∮p_1 n, β := (3/8π)∮ω_1 ∈ R³, and split p_1 = α·n + p_1', ω_1 = β^T + ω_1'
(β^T = tangential part). By D(K_1) = 8πb, with π_1 = K_1 − (tr K_1)δ and π_1(n) = −p_1 n + ω_1,

    (2.3)  8πVb = ∮π_1(n) = −(4π/3)α + (8π/3)β,     ∮ n×ω_1 = ∮ y×π_1(n) = ∫_{B_1} y×8πb = 0.

Hence p_1' is L²-orthogonal to the first spherical harmonics and ω_1' is L²-orthogonal to all conformal Killing fields of S²
(the fields (c)^T = ∇(c·n) and c×n).

*Part without first harmonics.* Put p' = ζ p_1', ω'_A = ζ (ω_1')_A (components in s-independent coordinates of S²), define κ' by
D(k')_n = 0 in (2.1), and k̂' by D(k')_A = 0 in (2.2). The last equation has the form D^B k̂'_{AB} = V_A, where V is a combination of ω' and of
gradients of p' and κ'; V is orthogonal to the conformal Killing fields. On S² the operator k̂ ↦ D^B k̂_{AB} on trace-free symmetric tensors is
elliptic, injective (no TT tensors on S²), and its range is exactly this orthogonal complement. So k̂' exists, is unique and smooth, and k' is
supported in s ≤ 3/2, D(k')=0, with data p_1', ω_1' on S_1.

*First harmonics.* For s ≥ 1 put Φ(s) := 8πb (V + 4π∫_1^s ζ_ε t² dt), P_ε := Φ(∞)/8π, and define R³-valued functions
A := ζα − (1−ζ)3P_ε/s², B := ½(A + 3Φ/(4πs²)), C := 4πsζ_ε b + B + ½A + ½sA', and

    k'' := (C·n) n⊗n + (B^T⊗n + n⊗B^T) + ½(A·n)(δ − n⊗n).

Then D(k'') = 8πζ_ε b (this uses Φ' = 4πs²·8πζ_ε b; `checks/check_upper_linear.py`, item (4)). At s=1 we have A = α, and B = β by (2.3). For s ≥ 3/2,
A = −3P_ε/s², B = 3P_ε/(2s²), C = 3P_ε/s², which is k_{P_ε}. So k̃ := k' + k'' has the properties (i)–(iii).

**Step 3 (nonlinear data).** Let f := ζ(s) q(y) and

    g^♯ := δ + r²(h̃ − df⊗df),    K^♯ := r Hess f + r² k̃     on 𝔼.

*Boundary data.* Near S_1 we have f = q. By Step 1(i) and h_2 = g_2 + dq⊗dq, the tangential part of g^♯ on S_1 and its mean curvature agree with γ_r and H_r
up to O(r³) (γ^♯ := tangential part of g^♯ on S_1). The normals of S_1 for g_r and g^♯ differ by O(r²), hence by Step 2(i) tr_{S_1}K^♯ = P_r + O(r³) and K^♯(ν,·)^T = ω_r + O(r³). To match
exactly, set

    g̃ := g^♯ + ζ(s)[ (γ_r − γ^♯) + (s−1) β_r σ ],     K̃ := K^♯ + ζ(s)[ ½ λ_r γ_r + θ_r⊗ds + ds⊗θ_r ],

where tensors and one-forms on S² are extended to 𝔼 without ds component and independent of s. If g̃ = N²ds² + g_AB(dθ^A+X^A ds)(dθ^B+X^B ds), then at s=1
the induced metric is γ_r, N and X do not depend on β_r, and H = (2N)^{-1} g^{AB}(∂_s g_AB − (𝓛_X g)_AB) is an affine function of β_r with slope (2N)^{-1}tr_{γ_r}σ ≈ 1. So the
function β_r is determined by H = H_r and is O(r³). Then λ_r := P_r − tr_{γ_r}K^♯ and θ_r := N(ω_r − K^♯(ν̃,·)^T) + ½λ_r γ_r(X,·), both O(r³), give the exact P_r and ω_r. All
corrections are O(r³).

*Strict DEC for 1 ≤ s ≤ 2.* Here g̃ = δ + r²(h̃ − df⊗df) + O(r³), K̃ = r Hess f + r²k̃ + O(r³). By (1.1),

    16πμ̃ = r²[L(h̃) − L(df⊗df) + (Δf)² − |Hess f|²] + O(r³) = 16π r² η_ε + O(r³),    8πJ̃ = r² D(k̃) + O(r³) = 8πr² ζ_ε b + O(r³),

so μ̃ − |J̃| ≥ r²[ζ_ε(a−|b|) + εs^{-7/2}] − Cr³ > 0 for small r.

*Strict DEC for s ≥ 3/2.* Here f = 0 and exactly g̃ = δ + r²u ds⊗ds, K̃ = r²k_{P_ε}. The linear terms give 16πr²εs^{-7/2} and 0. All other terms in the constraints are
at least quadratic, that is bounded by C r⁴(|u||∂²u| + |∂u|² + |k_P|² + |∂u||k_P| + |u||∂k_P|) ≤ C r⁴ s^{-4}, with C depending on ε and on the data. So μ̃ − |J̃| ≥ r²εs^{-7/2} − Cr⁴s^{-4} > 0 for small r.

*Asymptotics.* g̃ − δ = O_2(s^{-1}), K̃ = O_1(s^{-2}), μ̃ and J̃ are integrable. The ADM energy is the limit of the linear flux, which is r²E_ε, and the momentum is r²P_ε,
because (1/8π)∮k_P(n) = P. Finally E_ε − |P_ε| = (V+c_ε)(a−|b|) + 8πε > 0.

**Step 4 (admissibility).** The spheres S_s, s ≥ 1, foliate 𝔼. For small r their mean curvatures satisfy H_{S_s} > |tr_{S_s}K̃|: for s ≤ 2 the two sides are 2/s + O(r²) and O(r);
for s ≥ 3/2 they are (2/s)(1+r²u)^{-1/2} and ≤ Cr²s^{-2}.

*No generalized horizon.* Let S ⊂ 𝔼 be a closed immersed C² surface and let z ∈ S be a point where s|_S is maximal, s(z) = s_0 (possibly s_0 = 1). Near z, S lies in {s ≤ s_0} and is tangent
to S_{s_0}. With the normal ∇s/|∇s|, H_S(z) ≥ H_{S_{s_0}}(z) > |tr_{S_{s_0}}K̃|(z) = |tr_S K̃|(z), since the tangent planes agree. So H_S² − (tr_S K̃)² does not vanish at z.

*Outer-minimizing.* Let ν be the unit normal field of the foliation; div ν = H_{S_s} > 0. Let F ⊂ 𝔼 be a bounded set of finite perimeter and let Σ be the reduced boundary of
(F ∪ {|y| ≤ 1}), so that Σ encloses S_1 and may touch it. The divergence theorem on F gives |Σ∖S_1| ≥ ∫_{Σ∖S_1}⟨ν,ν_Σ⟩ = |S_1∖Σ| + ∫_F div ν. Adding |Σ∩S_1| we get
|Σ| ≥ |S_1| + ∫_F div ν ≥ |S_1|, with equality only if F has measure zero. So S_1 is strictly outer-minimizing.

Hence X_{r,ε} is admissible for both rules, and scaling back gives m_B(S_r) ≤ r³ √(E_ε² − |P_ε|²). Since Vol_g(B_r(p)) = V r³(1+O(r²)), letting r → 0 and then ε → 0 gives the theorem. ∎

