# Leading small-sphere limit of the spacetime Bartnik mass (PC-009560)

**Status: partial result.** (Notation: Sections 0 and 4.1.) *Proved:*
(1) for both admissibility rules, limsup_{r→0} m_B(S_r)/Vol_g(B_r(p)) ≤ √(μ(p)²−|J(p)|²) (Theorem 2.1);
(2) for rule (a), ∂X area outer-minimizing, the limit exists and has this value (Corollary 3.2);
(3) for rule (b), no closed generalized apparent horizon strictly encloses ∂X (the rule of the problem), the limit has this value if one admits only the exteriors in 𝒜_r(c), c > 0 fixed, or only those in ℬ_r(Λ,h(r)), Λ ≥ 3 fixed, h(r) ≤ r/4, h(r)/r⁵ → ∞ (Theorem 4.1, Corollary 4.2).
*Open:* the lower bound for rule (b) without such a restriction, if μ(p) > |J(p)| (Section 4.1, "What is not covered"; Section 4.6, Remarks 1, 2 and 4–6). If μ(p) = |J(p)|, the limit is 0 for both rules.
The lower bounds for μ(p) > |J(p)| use seven modules from the solution of Physics Commons PC-9558 (issue #6081, not refereed; Section 3.3, condensed proofs in Appendix A).
Earlier submissions on this problem, both accepted: Physics Commons #14836 (H.-M. Yu, accepted 2026-12-30) proves (1), the limit 0 if μ(p) = |J(p)|, and (2) conditionally on an unverified preprint proof of a sharp spacetime Penrose inequality; #15207 (T. Chen, accepted 2026-12-31) proves (1) again and, for rule (a), unconditionally liminf ≥ √(16π/𝒞)·√(μ(p)²−|J(p)|²) ≈ 7·10⁻⁹·√(μ(p)²−|J(p)|²), from the spacetime Penrose inequality with a suboptimal constant 𝒞 of Allen–Bryden–Kazaras–Khuri (arXiv:2504.10641); it lists (2), and any lower bound under rule (b) alone, as open. New here are (2) without any Penrose-type inequality (with no rate) and (3). (Added in the preparation of this submission; the run did not see #15207.)
The mass is the one of S. McCormick, arXiv:2401.05128 (definition by the four boundary data of Section 0; the survey writes the mass as E²−|p|², without the root; we use √(E²−|P|²), as in the statement of the problem). The time-symmetric case of the limit is due to D. Wiygul, arXiv:1609.09460 (Commun. Math. Phys. 358 (2018) 269–293; we read the abstract and the account in McCormick's survey); the later paper arXiv:2110.12771 by the same author has m_B(S_r) = R_g(p)r³/12 + O(r⁵) and a new upper bound to fifth order. Further prior work is listed in `README.md` and `solution/novelty.md`.
Files: `checks/` means `solution/checks/`; `reviews/` is the directory next to `solution/`.

## 0. Conventions

* Initial data (M^3,g,K): 16πμ = R_g + (tr K)² − |K|², 8πJ = div(K − (tr K)g). DEC: μ ≥ |J|_g.
* p ∈ M is fixed, the data are smooth near p and satisfy the DEC there. a := μ(p), b := J(p) (a vector of T_pM ≅ R³), V := 4π/3.
* S_r = ∂B_r(p), ν the unit normal pointing away from p. Boundary data: γ_r (induced metric), H_r = div_{S_r} ν,
  P_r = tr_{S_r} K, ω_r = K(ν,·)|_{TS_r}.
* 𝒳_r: all smooth connected complete one-ended asymptotically flat data (X,g_X,K_X), g_X−δ = O_2(|x|^{-q}), K_X = O_1(|x|^{-q-1}),
  q > 1/2, μ, J ∈ L¹ (under the DEC this only says that E is finite: the energy flux has a limit in (−∞,∞], which is finite if and only if μ ∈ L¹, and |J| ≤ μ), with the DEC, ∂X ≅ S_r and the same four data (normal pointing into X). Here O_k(|x|^{-m}) means that the derivatives of order j ≤ k are O(|x|^{-m-j}).
  The ADM energy-momentum is E = (1/16π) lim_{ϱ→∞} ∮_{|x|=ϱ} (∂_jg_ij − ∂_ig_jj)n^i, P_i = (1/8π) lim_{ϱ→∞} ∮_{|x|=ϱ} (K_ij − (tr K)g_ij)n^j, and m(X) := sqrt(max(E² − |P|², 0));
  in fact E ≥ |P| for every X ∈ 𝒳_r when r is small (Section 3), so the maximum is only a convention.
* "Closed surface strictly enclosing ∂X": compact embedded C² surface without boundary in the interior of X (disjoint from ∂X) that
  separates ∂X from infinity. It is not assumed connected (as in Eichmair arXiv:0805.4454, Definition 1.1; see Section 4.1).
* Rule (b) (the rule of the problem): X contains no closed surface S strictly enclosing ∂X with H_S² − (tr_S K)² ≡ 0.
  Rule (a): ∂X is area outer-minimizing in X, that is, every closed surface in X that separates ∂X from infinity (it may touch ∂X) has area ≥ |∂X|.
  m_B^{(a)}(S_r), m_B^{(b)}(S_r) are the infima of m(X).

**Rescaling.** Let x be normal coordinates at p and y = x/r. Put g_r := g_ij(ry)dy^i dy^j and K_r := r K_ij(ry) dy^i dy^j.
(g_r,K_r) is (g,K) with all lengths divided by r; masses are divided by r as well. S_r becomes the unit sphere
S_1 = {|y|=1}. We write s=|y|, n=y/|y|, σ for the round metric of S_1, and all statements below are about the rescaled data.
O(r^k) means: bounded by C r^k in every C^m norm on compact sets of y, with C depending on (g,K) near p and on m only.

## 1. Expansions of the four data and the linear identities

g_r = δ + r² g_2 + O(r³), g_2(y) = −(1/3) R_{ikjl}(p) y^k y^l;  K_r = r K_0 + r² K_1(y) + O(r³), K_0 = K(p), K_1(y) = y^m ∇_m K(p).

On the unit sphere (n = unit vector), in rescaled units:

    γ_r = σ − (r²/3) R(p)(·,n,·,n) + O(r³),
    H_r = 2 − (r²/3) Ric(n,n) − (r³/4)(∇_n Ric)(n,n) + O(r⁴),
    P_r = r (tr K_0 − K_0(n,n)) + r² (tr K_1 − K_1(n,n))(n) + O(r³),
    ω_r = r K_0(n,·)^T + r² K_1(n)(n,·)^T + O(r³).

(The formulas for γ_r, P_r, ω_r are the Taylor expansion of g_r and K_r, because in normal coordinates the unit normal of S_1 is n exactly (Gauss lemma).
The formula for H_r, the Gauss lemma, the fluxes, (1.2), and (1.1) for f = q are checked in `checks/check_expansions.py` with free symbols for Ric, ∇Ric, K, ∇K; the first identity in (1.1) for every f is item (1) of `checks/check_quadratic_form.py`, because L(df⊗df) = −div(Hess f(∇f,·) − Δf df); (1.3), (1.4), (2.1), (2.2)
are checked in `checks/check_upper_linear.py`. An independent end-to-end numerical test of Section 2 is in `reviews/upper_bound_numeric/`.)

For symmetric 2-tensors on flat space put L(h) := ∂_i∂_j h_ij − Δ tr h and D(k)_i := ∂_j k_ij − ∂_i tr k. L is the linearization of
the scalar curvature at δ. Let q(y) := ½ K_0(y,y) and h_2 := g_2 + dq⊗dq. Then, for every function f,

    (1.1)  L(df⊗df) = (Δf)² − |Hess f|²,      D(Hess f) = 0,
    (1.2)  L(h_2) = R_g(p) + (tr K_0)² − |K_0|² = 16πa,      D(K_1) = 8πb,
    (1.3)  ∮_{S_s} [(div h)(n) − ∂_n tr h] = ∮_{S_s} [−2H'_h − ⟨II,h^T⟩],   H'_h := d/dt H_{δ+th}(S_s) at t=0,
    (1.4)  L(u ds⊗ds) = 2 s^{-2} ∂_s(su) − s^{-2} Δ_{S²} u,    H'_{u ds⊗ds} = −u/s.

The constant part K_0 of K is therefore pure gauge at the order that matters: it can be written as Hess q, and its contribution to the
Hamiltonian constraint is compensated by the metric term −dq⊗dq (the slice t = r q(y) of Minkowski space). What is left has energy
density a and momentum density b. This is why √(a²−|b|²) is the candidate limit.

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

## 4. Lower bound for rule (b), for two classes of exteriors

Rule (b) forbids closed generalized apparent horizons that strictly enclose ∂X, connected or not (Section 0). By Theorem 3.1 it is enough to exclude alternative (B): ∂X enclosed by a surface of area ≤ C_ε r⁴ (rescaled units; C_ε r⁶ in the original ones). (Rule (b) alone does not exclude it, see Remark 6 in Section 4.6.)
If the area-minimizing enclosure of ∂X stays away from ∂X, this is
easy: it is a minimal surface, H = 0 ≤ |tr K|, and Eichmair's existence theorem gives a horizon. The problem is an enclosure that touches ∂X. ([B] names exactly this case as unresolved for large spheres.) We exclude it in two situations: if the scalar curvature is not extremely negative near ∂X, or if the metric is controlled in a very thin collar of ∂X.
(V = 4π/3 as before, except in 4.3, where V denotes a component of a wall, and in 4.5, where it denotes a region.)

### 4.1 Result

In this subsection the units are the original ones. For X ∈ 𝒳_r:

* X ∈ 𝒜_r(c), c > 0, if X obeys rule (b) and R_{g_X} ≥ −c²r^{-6} on {x ∈ int X : dist(x,∂X) < r³/c};
* X ∈ ℬ_r(Λ,h), Λ ≥ 3, h > 0, if X obeys rule (b), the normal exponential map of ∂X is a diffeomorphism of ∂X×[0,h) onto a neighbourhood of ∂X, and for 0 ≤ d < h the metric γ_d and the mean curvature H_d (for the normal ∂_d) of the parallel surface at distance d satisfy γ_d ≥ Λ^{-1}γ_r and H_d ≤ Λ/r.

Apart from rule (b) these are conditions on the metric near ∂X only. Nothing is assumed about the topology of X or about the geometry farther out. The classes grow with c and with Λ, and when h decreases.

*The class 𝒜_r(c)* requires no upper bounds for the curvature. Its condition holds if |tr K| ≤ c r^{-3} at distance < r³/c from ∂X, because the DEC gives R ≥ |K|²−(tr K)² ≥ −(2/3)(tr K)². So 𝒜_r(c) contains all maximal exteriors (tr K = 0) that obey rule (b), whatever their topology and their curvature are.
The condition also holds if |Rm| ≤ (c²/6)r^{-6} at distance < r³/c from ∂X, whatever K is. Up to a constant factor r³ is the size of the mass, so these bounds are very weak: for fixed exteriors of a neighbourhood of p the curvatures are O(1).

*The class ℬ_r(Λ,h)* will be used with h = C r⁵, which is much smaller than r³. It contains, for h ≤ r/4 and small r, every X that obeys rule (b) and whose part at distance < h from ∂X is isometric to {r ≤ |x| < r+h} ⊂ (M,g), that is, every exterior that continues the given metric in a collar of width h.
Here K may be arbitrarily large everywhere, and the metric is arbitrary at distance ≥ h from ∂X.

**Theorem 4.1.** Let a > |b| and ε ∈ (0,1/4).
 (i) For every c > 0 there is r_1(ε,c) > 0 such that m(X) ≥ (1−ε)V√(a²−|b|²) r³ for all X ∈ 𝒜_r(c), 0 < r < r_1(ε,c).
 (ii) For every Λ ≥ 3 there are C(ε,Λ) and r_2(ε,Λ) > 0 such that m(X) ≥ (1−ε)V√(a²−|b|²) r³ for all X ∈ ℬ_r(Λ,C(ε,Λ)r⁵), 0 < r < r_2(ε,Λ).

The numbers r_1, r_2 and C(ε,Λ) also depend on (g,K) near p, but not on X. They are far from optimal: r_1(ε,c) is smaller than C_ε^{-1/4}e^{−20ϑ²} with ϑ = max(1,17c²C_ε) (Section 4.4), and C(ε,Λ) = C_*(Λ)C_ε with a large number C_*(Λ) (Section 4.5), where C_ε is the enormous constant of Theorem 3.1. If rule (b) is read for connected surfaces only, add H_1(X;Z_2) = 0 to the definitions of both classes;
by Lemma 4.3(b) the proofs are then the same. The upper bound holds in both readings, because the exteriors of Theorem 2.1 contain no closed immersed surface with H² = (tr K)² at all and are diffeomorphic to {|y| ≥ 1}, so that H_1(X;Z_2) = 0.

**Corollary 4.2.** (1) For every c > 0:  lim_{r→0} inf{m(X) : X ∈ 𝒜_r(c)}/Vol_g(B_r(p)) = √(μ(p)²−|J(p)|²). The same holds with 𝒜_r(c(r)) for every function c(r) > 0 with r^{-3}c(r) → ∞ and c(r) = o((log(1/r))^{1/4}).
 (2) For every Λ ≥ 3 and every function h(r) ≤ r/4 with h(r)/r⁵ → ∞:  lim_{r→0} inf{m(X) : X ∈ ℬ_r(Λ,h(r))}/Vol_g(B_r(p)) = √(μ(p)²−|J(p)|²).
 (3) For rule (b) without restriction: limsup_{r→0} m_B^{(b)}(S_r)/Vol_g(B_r(p)) ≤ √(μ(p)²−|J(p)|²), and the limit exists and is 0 if μ(p) = |J(p)|.

*Proof.* (3) is Theorem 2.1, together with m ≥ 0. In (1) and (2) the lower bound is m ≥ 0 if a = |b|, and Theorem 4.1 if a > |b| (for functions c(r) see the end of Section 4.4; and ℬ_r(Λ,h(r)) ⊂ ℬ_r(Λ,C(ε,Λ)r⁵) for small r). For the upper bound we need that the exteriors X_{r,ε} of Theorem 2.1 lie in these classes for small r. They obey rule (b).
In rescaled units they are, up to corrections O(r³) in every C^k norm, fixed smooth tensors with coefficients that are powers of r: g̃ = δ + O(r²), K̃ = O(r) in C^k on {1 ≤ s ≤ 2} and with decay for s ≥ 3/2. So in the original units |R_g| ≤ C on all of X_{r,ε}, with C independent of r. As c²r^{-6} → ∞ (or c(r)²r^{-6} → ∞), X_{r,ε} lies in 𝒜_r(c) (in 𝒜_r(c(r))) for small r.
In rescaled units the parallel surfaces at distance d ≤ 1/4 have γ_d = (1+d)²σ+O(r²) and H_d = 2/(1+d)+O(r²). So X_{r,ε} ∈ ℬ_r(3,r/4) for small r. ∎

**What is not covered.** Let r_n → 0, and let X_n ∈ 𝒳_{r_n} obey rule (b) and have m(X_n) < (1−ε)V√(a²−|b|²)r_n³ for a fixed ε ∈ (0,1/4). By Theorem 4.1, X_n ∉ 𝒜_{r_n}(c) for n ≥ n(c) and X_n ∉ ℬ_{r_n}(Λ,C(ε,Λ)r_n⁵) for n ≥ n(Λ), for all fixed c > 0 and Λ ≥ 3. In other words, *both* of the following hold:

 (α) there are points x_n ∈ X_n with dist(x_n,∂X_n) = o(r_n³) and R_g(x_n)·r_n⁶ → −∞, and therefore |tr K(x_n)|·r_n³ → ∞;
 (β) the metric is uncontrolled at distance O(r_n⁵) from ∂X_n, in the following sense: for every fixed Λ ≥ 3 and all n ≥ n(Λ), the normal exponential map of ∂X_n is not a diffeomorphism on ∂X_n×[0,C(ε,Λ)r_n⁵), or at some distance d < C(ε,Λ)r_n⁵ one of the inequalities γ_d ≥ Λ^{-1}γ_{r_n}, H_d ≤ Λ/r_n fails.

(By Corollary 4.2(1), c may even grow with n, as long as c = o((log(1/r_n))^{1/4}).) We neither exclude such sequences nor know an example. (Remark 6 in Section 4.6: if a > |b|, then for every sequence r_n → 0 there are exteriors X'_n ∈ 𝒳_{r_n}, n large, that obey rule (b), satisfy alternative (B) of Theorem 3.1 and have the properties (α), (β), but whose masses are > V√(a²−|b|²)r_n³. So rule (b) and (B) alone cannot settle this case; the small mass has to be used in another way as well.) (Remark 5 in Section 4.6: if X_n is extended by the shell B_{r_n}∖B_{r_n−δ_n}, δ_n = 2C(ε/4,3)r_n⁵, and the corner at S_{r_n} is smoothed within the DEC in a sufficiently thin collar (this is possible), then for large n there is a horizon around B_{r_n−δ_n}, and every such horizon meets this collar.) (For a general exterior that obeys rule (b), the only lower bound proved here is E ≥ |P|, Section 3.) If rule (b) is read for connected surfaces only, exteriors with H_1(X;Z_2) ≠ 0 are not covered either, wherever this topology is located.

### 4.2 A consequence of Eichmair's existence theorem

[E1] = M. Eichmair, arXiv:0805.4454, [E2] = M. Eichmair, arXiv:0711.4139. (The differential inequality (6) of [E2], used again as (2) in [E1], lacks a gradient term. This is corrected in Eichmair–Metzger, arXiv:1205.4301, Appendix A, last remark: with the corrected inequality the gradient estimate [E2, Lemma 2.1] and the stability inequality (3) of [E1], for which it is used, remain true.) For a set F ⊂ X of locally finite perimeter, |∂F| is the area of its reduced boundary in int X. Submodularity (used in 4.3): |∂(F∪G)| + |∂(F∩G)| ≤ |∂F| + |∂G|.

**Lemma 4.3.** Let (X,g,K) be smooth, connected, complete, one-ended, asymptotically flat (rates as in Section 0) with compact connected boundary ∂X; the DEC is not needed.
 (a) Let U ⊂ int X be open, U ⊃ {|x| > ϱ} for some ϱ, ∂U = Γ a closed C² surface in int X such that U lies on one side of Γ, and H_Γ ≤ |tr_ΓK| for the normal pointing into U. Then int X contains a closed C^{2,α} surface Σ that separates ∂X from infinity with
 H_Σ = |tr_ΣK|. So X violates rule (b).
 (b) If H_1(X;Z_2) = 0 and a closed surface Σ ⊂ int X separates ∂X from infinity, then a component of Σ does.

*Proof.* For large ϱ the coordinate sphere {|x| = ϱ} has H = 2/ϱ + O(ϱ^{-1-q}) > |tr K| = O(ϱ^{-1-q}). [E1] works in a complete oriented manifold without boundary. Completeness is arranged by attaching to ∂X a half-cylinder ∂X×(−∞,0], with a smooth extension of (g,K) that is a product far out;
only Ω̄ below matters.
(a) First let X be orientable. Apply [E1, Theorem 1.1] to Ω = U∩{|x| < ϱ}, ∂_1Ω = {|x| = ϱ}, ∂_2Ω = Γ. It gives an open Ω' ⊂ Ω with ∂Ω' = ∂_1Ω ⊔ Σ, Σ a closed embedded C^{2,α} surface with H_Σ = |tr_ΣK|. A path from infinity to ∂X has to leave Ω'∪{|x| ≥ ϱ}, whose closure does not meet ∂X; it does so through Σ.
If X is not orientable, let π: X̂ → X be the orientation double cover of the completed manifold and apply [E1, Theorem 5.1] to π^{-1}(Ω). It allows disconnected ∂_iΩ and gives the *outermost* region Ω̂', which is unique, hence invariant under the deck transformation. So Ω' := π(Ω̂') is open, ∂Ω' = ∂_1Ω ⊔ Σ with Σ closed, embedded and two-sided,
H_Σ = |tr_ΣK|, and the conclusion follows as before.
(b) As H_1(X;Z_2) = 0, every closed connected embedded surface Σ' ⊂ int X has zero mod-2 intersection number with every loop. So X∖Σ' has exactly two components, one on each side of Σ'. Let U' be the component of X∖Σ that contains the end.
By the same fact U' lies on exactly one side of each component of ∂U', so a generic path changes its membership in U' at every crossing of ∂U'. A path from ∂X to infinity starts outside U' and ends in U'. So it crosses some component Σ' of ∂U' ⊂ Σ
an odd number of times, and Σ' separates its two ends. ∎

### 4.3 The contact theorem (for part (i))

**Proposition 4.4.** Let (X,g) be a smooth connected complete one-ended asymptotically flat Riemannian 3-manifold with boundary S ≅ S², and let H_S be the mean curvature for the normal pointing into X. Let κ ≥ 0, ϱ_0 > 0, and X(ϱ_0) := {x ∈ X : dist(x,S) < ϱ_0}. Assume

 (h1) 0 < H_S < 3;   (h2) |S| ≥ 12, and min(|D|,|S∖D|) ≤ ℓ(∂D)²/(3.5π) for every D ⊂ S with rectifiable boundary of length ℓ(∂D) ≤ 1;
 (h3) R_g ≥ −κ² on X(ϱ_0);   (h4) κ_*²A_0 ≤ ϑ and A_0 ≤ 10^{-7}e^{−80ϑ²} for some number ϑ ≥ 1, where κ_*² := κ²+16/ϱ_0²,

where A_0 is the least area enclosing S, defined in Step 0 (it has nothing to do with the constant A_0 of Section 3). Then A_0 = |∂E_0| for a compact set E_0 ⊂ X that contains a neighbourhood of S and has connected complement X∖E_0, and T = ∂E_0 is a smooth closed minimal surface in int X (possibly disconnected).

There is no tensor K in this statement, no assumption on the topology of X and no bound on the curvature from above. Condition (h3) concerns only the neighbourhood X(ϱ_0). The scale-invariant number κ_*²A_0 need not be small: it may be any constant, if A_0 is small enough (the size of S is fixed by (h1), (h2)). For K = 0, R_g ≥ 0, S round and H_S ≤ η < 2 the exclusion of contact is contained in the solution of Physics Commons PC-6431 (X. Bai, issue #5950), by
harmonic functions; the proof below is different (capillary surfaces, stability and the Gauss–Bonnet theorem, localized by Lemma 4.5). Stable capillary surfaces with a prescribed variable angle, in manifolds with R ≥ 0 and mean convex boundary, were used with the same second variation formula and the Gauss–Bonnet theorem by
Y. Wu, arXiv:2405.03993, for estimates of the width of fill-ins and bands; there is no statement about hulls or contact in that paper.

*Step 0 (hull).* Attach to X a collar N = S×[−σ_0,0], with a smooth extension of g, and let d be the signed distance to S, d > 0 in X; σ_0 is so small that d is smooth on {|d| ≤ σ_0}. Put X^+ := X∪N.
All sets have finite perimeter; boundaries and areas are taken in the interior of X^+. Let A_0 := inf|∂F| over bounded F ⊃ N. Large coordinate spheres have positive mean curvature, so cutting F along {|x| = ϱ_∞} does not increase |∂F| (ϱ_∞ fixed, large).
Hence the infimum is attained, and every minimizer lies in {|x| ≤ ϱ_∞}. Fix a minimizer E_0 and T := ∂E_0; |T| = A_0.

Let Z be a smooth vector field on X^+ with |Z| ≤ 1, Z = ∇d near S, Z = 0 near d = −σ_0 and for d ≥ σ_0, and C_1 := sup|div Z|. The divergence theorem on N∖F gives |∂N| ≤ |∂(N∩F)| + C_1|N∖F|. With submodularity and |∂E_0| ≤ |∂(N∪F)|,

    (4.1)  |∂E_0| ≤ |∂F| + C_1|N∖F|    for all bounded F that contain {d ≤ −σ_0+ϵ} for some ϵ > 0.

So E_0 is an almost minimizer, and T is a compact embedded C^{1,1/2} surface without singular points (dimension 3 < 8; e.g. [E2, Theorem A.1 and Remark A.3] with the references there). Since E_0 ⊃ N, T lies in {d ≥ 0} and is tangent to S at common points. Near such a point T
is a graph d = u(x) ≥ 0 over S. Pushing T outwards does not decrease the area, and by (4.1) pushing it inwards by a small function φ ≥ 0 decreases the area by at most C_1∫φ to first order. So the weak mean curvature of T satisfies 0 ≤ H_T ≤ C_1, and by elliptic regularity
u ∈ W^{2,p} for all p < ∞. Away from S, T is a smooth minimal surface. As D²u = 0 almost everywhere on {u = 0}:

    (4.2)  T ∈ W^{2,p} for all p < ∞,   H_T = 0 on T∖S,   H_T = H_S > 0 a.e. on T∩S.

*Connectedness.* E_0 and X^+∖E_0 are connected: a component of E_0 that does not contain N could be removed from E_0, and a bounded component of X^+∖E_0 could be added to it, and both would decrease |∂E_0|. (T need not be connected.)

If T∩S = ∅, then E_0∩X and T have all the properties claimed in the Proposition. **From now on we assume that there is a point q ∈ T∩S, and derive a contradiction.**

*Step 1 (making room).* For 0 < σ < σ_0/2 put S_σ := {d = −σ}, N_σ := {d ≤ −σ}, X_σ := {d ≥ −σ} = X^+∖int N_σ, and let A_σ be the least area of ∂F over bounded F ⊃ N_σ. X, E_0 and q are fixed and σ → 0; o(1) is a quantity that tends to 0 with σ, uniformly in the
parameters η, λ, μ, the sets Ω and the functions f below. Let d_σ be the distance to S_σ in X_σ and X_σ(ϱ_0) := {d_σ < ϱ_0}; it is contained in {−σ ≤ d ≤ 0}∪X(ϱ_0). For small σ, S_σ has the property (h1) and (h2) in the form |S_σ| ≥ 11.9, min(|D|,|S_σ∖D|) ≤ ℓ(∂D)²/(3π) if ℓ(∂D) ≤ ½;
and R_g ≥ −κ_σ² on X_σ(ϱ_0) with κ_σ² = κ²+o(1). By (4.1) for a minimizer F of A_σ,

    (4.3)  A_0 − o(1) ≤ A_σ ≤ A_0.

There are smooth closed surfaces T' = T'_σ, converging to T in C¹, with

    (4.4)  T' ⊂ {dist(·,T) ≤ σ/8},   H_{T'} ≥ −σ²,   |T'| ≤ A_0+σ.

Proof: write T as a graph of w ∈ W^{2,p}, p > 4, over a smooth surface T° close to T; H[w] = a^{jk}(x,w,Dw)D_jkw + b(x,w,Dw) with smooth a,b. Let w_ϵ := Σ_iψ_i(w)_{ϵ,i} with a partition of unity (ψ_i) and mollifications (·)_{ϵ,i} in charts. As w ∈ C^{1,1−2/p}, the commutator
(a^{jk}(·,w,Dw)D_jkw)_{ϵ,i} − a^{jk}(·,w_ϵ,Dw_ϵ)(D_jkw)_{ϵ,i} is ≤ Cϵ^{1−2/p}ϵ^{−2/p}‖D²w‖_{L^p} → 0 uniformly, so H[w_ϵ] = Σψ_i(H[w])_{ϵ,i} + o(1) ≥ −o(1), because H[w] = H_T ≥ 0 a.e. by (4.2). Take ϵ small depending on σ.

Let E' ⊃ N_σ be the compact region with boundary T' that is C¹-close to E_0, and Y := E'∩X_σ. Y is compact with smooth boundary S_σ⊔T', and dist(S_σ,T') ≥ σ/2 (so S_σ∩T' = ∅, which is used in (4b)). For Ω ⊂ Y let

    𝒲 := ∂Ω∩int Y,   s = s(Ω) := |∂Ω∩S_σ|,   t = t(Ω) := |∂Ω∩T'|

(traces on ∂Y; |𝒲| is the area). E'∖Ω contains N_σ, up to a null set, and its boundary has area |𝒲| + (|T'|−t) + s. Hence, with δ_σ := |T'|−A_σ ∈ [0,o(1)],

    (4.5)  t(Ω) ≤ s(Ω) + |𝒲| + δ_σ    for all Ω ⊂ Y.

*Step 2 (capillary surfaces: regularity and second variation).* Let G be Y or X_σ and consider functionals 𝓕(Ω) = |𝒲| − cosγ_T·t − cosγ_S·s for Ω ⊂ G, with constants γ_S,γ_T ∈ (0,π) (no t-term if G = X_σ).
𝓕 is lower semicontinuous in L¹. (Let Z be a smooth field with |Z| ≤ 1, supported near one wall and equal to the outward normal of G on it. Then |𝒲| − cosγ·(area of the trace on this wall) = ∫_𝒲(1+cosγ⟨Z,N⟩) − cosγ∫_Ωdiv Z; the first integrand is convex in N, the normal of 𝒲 pointing out of Ω, and ≥ 1−|cosγ| > 0, so Reshetnyak's theorem
applies. The two walls have positive distance and are treated at once.)
Minimizers (when they exist) are regular: the closure of 𝒲 is a compact smooth embedded minimal surface W, ∂W = W∩∂G, W meets S_σ and T' at the angles γ_S, γ_T measured inside Ω, and ∂W is the boundary of
the traces of Ω. References: G. De Philippis, F. Maggi, arXiv:1402.0549, Theorem 1.10 (almost-minimizers of (Φ,σ) in a half-space for regular elliptic integrands Φ, so in charts also for Riemannian metrics: C^{1,1/2} up to the boundary outside a set of ℋ^{1}-measure zero, contact set = boundary of the trace) with Lemma 6.1 (reduction to σ = 0), and
arXiv:1407.4834, Theorem 1.5 (the boundary singular set has ℋ^{0}-measure zero in dimension 3, so it is empty); in the interior the regularity is classical. Smoothness then follows from elliptic theory for the minimal surface equation with an oblique boundary condition.

Let φ be a smooth function on W and Ω_τ, |τ| small, a smooth variation of a minimizer Ω in G with initial normal speed φ (normal N pointing out of Ω). (Such variations exist: W is transversal to ∂G.) Then

    (4.6)  𝓕(Ω_τ) = 𝓕(Ω) + ½Q(φ)τ² + O(|τ|³),   d/dτ s(Ω_τ)|_{τ=0} = (1/sinγ_S)∫_{W∩S_σ}φ,
    (4.7)  Q(φ) = Σ_V J_V(φ) − ½∫_W(R_g+|A|²)φ² + (1/sinγ_S)∫_{W∩S_σ}H_{S_σ}φ² − (1/sinγ_T)∫_{W∩T'}H_{T'}φ²,
           J_V(φ) := ∫_V(|∇φ|²+K_Vφ²) + ∫_{∂V}k_gφ²,

where the sum is over the components V of W, K_V is the Gauss curvature of V, k_g the geodesic curvature of ∂V for the outer conormal n of V (k_g = 1 for the unit disc), H_{S_σ} refers to the normal into G and H_{T'} to the normal out of G. This is the second variation formula for capillary surfaces (Ros–Souam, cited after the following paper; in the form of
C. Li, arXiv:1710.08067, formula for d²F/dt²): Q = ∫(|∇φ|²−(|A|²+Ric(N,N))φ²) − ∮qφ², q = II(ν̄,ν̄)/sinγ + cotγ A(n,n), where n is the outer conormal of W, ν̄ the conormal of the trace of Ω in ∂G pointing out of Ω, A(X,X) = ⟨∇_XN,X⟩ and II(X,X) = ⟨∇_XN̄,X⟩ with N̄ the normal out of G
(in the cited paper N points into the set and A(X,X) = ⟨∇_XX,N⟩; both signs are reversed, so A is the same tensor as here); insert the Gauss equation |A|²+Ric(N,N) = ½(R_g+|A|²) − K_V (W is minimal) and the identity k_g + q = H_{∂G}/sinγ (H_{∂G} for the normal out of G, W minimal).
Q(φ) and the derivative of s are continuous in φ with respect to the H¹(W)-norm. So they make sense for Lipschitz φ, and such φ can be replaced by smooth ones with an arbitrarily small error; below this is done tacitly. For φ = 1 on V the Gauss–Bonnet formula gives J_V(1) = 2πχ(V).
`checks/check_second_variation.py` tests the first formula of (4.6) with (4.7), including the signs, by numerical differentiation for constant and non-constant axisymmetric φ, in flat and in curved axisymmetric metrics (it includes a volume term, so that arbitrary surfaces of revolution can be used as W), and `checks/check_contact.py` does so for φ = 1 on catenoids; the reviewer's independent scripts `reviews/lower_b_checks_i/t1_second_variation_curved.py`
and `t9_nonaxisymmetric.py` do the same for constant φ in other curved metrics and, in flat space, without symmetry, and `reviews/local_checks_lemma/l4_second_variation.py` tests both formulas of (4.6) for non-constant φ on minimal surfaces without symmetry in curved metrics.

The term J_V sees the whole component V, which may leave the region where the curvature is controlled. The next lemma removes the far part of V. It contains no assumption on the curvature of V.

**Lemma 4.5 (cut-off).** Let V be a compact connected surface with a smooth metric and smooth boundary ∂V = ∂_1V ⊔ ∂_2V, both unions of boundary circles, ∂_1V ≠ ∅ (∂_2V = ∅ is allowed). Let f: V → [0,∞) be 1-Lipschitz, f = 0 on ∂_1V, and ϱ_0 > 0 with max_V f ≥ ϱ_0. Then for every δ' > 0 there is a Lipschitz function
φ: V → [0,1] with φ = 0 on {f ≥ ϱ_0}, φ ≥ 1−δ' on ∂_1V, and J_V(φ) ≤ 8|V|/ϱ_0².

*Proof.* (a) *Domain.* Let δ > 0 be small, f̃ ∈ C^∞(V) with |f̃−f| < δ and |∇f̃| ≤ 1+δ (extend f to a slightly larger surface by composition with the nearest point projection, and mollify), and let ϱ' ∈ (ϱ_0−3δ,ϱ_0−2δ) be a regular value of f̃ and of f̃|_{∂V}. Let 𝒟 be the union of the components of {f̃ < ϱ'} that meet ∂_1V (note f̃ < δ on ∂_1V), and Γ := ∂𝒟∩{f̃ = ϱ'}. The closure of every component of 𝒟 meets Γ; otherwise
this component would be open and closed in V, hence V, against max f ≥ ϱ_0. 𝒟̄ is a compact surface with piecewise smooth boundary; its corners are the points of Γ∩∂_2V, with angles in (0,π). Put ϱ_1 := ϱ'−δ and ϱ_2 := ϱ_1−δ ≥ ϱ_0−5δ.

(b) *The function v.* For ε ∈ (0,1] let v = v_ε minimize ∫_𝒟(ε²+|∇v|²)² among the v ∈ W^{1,4}(𝒟) with v = 0 on ∂_1V and v = ϱ_1 on Γ. It exists, is unique, and 0 ≤ v ≤ ϱ_1. The function min((f̃−δ)^+,ϱ_1) is a competitor, so by the Cauchy–Schwarz inequality

    (L1)  ∫_𝒟|∇v|² ≤ |𝒟|^{1/2}(∫_𝒟(ε²+|∇v|²)²)^{1/2} ≤ (ε²+(1+δ)²)|V|.

As 4 > 2 = dim V, v is Hölder continuous on 𝒟̄ with a bound independent of ε. So {v ≤ ϱ_2} is a compact set that does not meet Γ. Near this set v is smooth up to ∂_1V and ∂_2V, by regularity theory for quasilinear equations of p-Laplace type (Dirichlet condition on ∂_1V, natural condition on ∂_2V): C. A. Antonini, arXiv:2601.07140, Theorems 1.1–1.3, which are local (their structure condition holds with t𝑎'/𝑎 = 2t²/(ε²+t²) ∈ [0,2] for 𝑎(t) = ε²+t²), give C^{1,β}, and
linear theory then gives C^∞, because ε > 0. Moreover

    (L2)  div((ε²+|∇v|²)∇v) = 0,   v = 0 on ∂_1V,   ∂_nv = 0 on ∂_2V.

(c) *The function φ.* Let φ_0(z) := cos(πz/(2ϱ_2)) for 0 ≤ z ≤ ϱ_2 and φ_0(z) := 0 for z > ϱ_2, ψ := φ_0², t := |∇v|, ω := t²/(ε²+t²), and φ := φ_0(v)√ω on 𝒟, φ := 0 on V∖𝒟. Then φ is Lipschitz, 0 ≤ φ ≤ 1 and φ = 0 on {f ≥ ϱ_0}. The function ψ is C^{1,1}, and ψ'(0) = 0.
Where ∇v ≠ 0 let ν := ∇v/t, ∇^⊥t the part of ∇t orthogonal to ν, and Z := ∇_νν−ν div ν. For every unit vector field ν on a surface, div Z = K_V. By (L2), t div ν + m∂_νt = 0 with m := 1+2ω, so Δv = −2ω∂_νt, and

    ⟨∇v,Z⟩ = −t div ν = m∂_νt,   ⟨∇t,Z⟩ = (|∇^⊥t|²+m(∂_νt)²)/t.

With ω' := dω/dt = 2ε²t/(ε²+t²)² (so tω' = 2ω(1−ω)) a direct calculation gives

    (L3)  |∇φ|²+K_Vφ² = div(φ²Z) + (3/2)div(ωψ'(v)∇v) + ωt²(φ_0'²−(3/2)ψ'')(v) − (3/2)ψ'(v)ω't∂_νt − ψ(v)(ω'/t)[(∂_νt)²(m−(1−ω)/2)+|∇^⊥t|²(1+ω)/2].

(K_Vφ² = div(φ²Z)−⟨∇φ²,Z⟩, |∇φ|² = φ_0'²ωt²+½ψ'ω't∂_νt+ψω'²|∇t|²/(4ω), and the terms linear in ∂_νt add up to −3ω²ψ'∂_νt = (3/2)ωψ'Δv = (3/2)[div(ωψ'∇v)−ωψ''t²−ψ'ω't∂_νt]. `checks/check_cutoff.py` verifies (L3), div Z = K_V and the boundary identities used below with computer algebra.) As m ≥ 1, the bracket is ≥ ½(∂_νt)², and
|(3/2)ψ'ω't∂_νt| ≤ ½ψ(ω'/t)(∂_νt)²+(9/8)(ψ'²/ψ)ω't³, where ψ'²/ψ = 4φ_0'² and ω't³ = 2ε²ω² ≤ 2ε². Hence

    (L4)  |∇φ|²+K_Vφ² ≤ div(φ²Z) + (3/2)div(ωψ'(v)∇v) + ωt²(φ_0'²−(3/2)ψ'')(v) + 9ε²φ_0'(v)².

Here φ²Z = ψ(v)(½∇|∇v|²−Δv∇v)/(ε²+|∇v|²) extends to a Lipschitz field on 𝒟, also across zeros of ∇v. At almost every zero of ∇v the derivatives of the Lipschitz functions and fields ∇v, φ, φ²Z, ωψ'∇v vanish, so (L4) holds there as well.

Integrate (L4) over 𝒟; all terms vanish near Γ. On ∂_1V, where ∇v ≠ 0, we have ν = −n and ⟨Z,n⟩ = div ν = −k_g; on ∂_2V, ν is tangential and ⟨Z,n⟩ = ⟨∇_νν,n⟩ = −k_g; where ∇v = 0, both φ and the extended field φ²Z vanish. So the flux of φ²Z through ∂V plus ∫_{∂V}k_gφ² is 0. The second field has no flux through ∂V, since ψ'(0) = 0 and ∂_nv = 0 on ∂_2V.
Finally φ_0'²−(3/2)ψ'' = (π²/ϱ_2²)(¾−(5/4)sin²(πz/(2ϱ_2))) ≤ 3π²/(4ϱ_2²) on [0,ϱ_2). With (L1),

    J_V(φ) ≤ (3π²/(4ϱ_2²))(ε²+(1+δ)²)|V| + 9ε²π²|V|/(4ϱ_2²).

As 3π²/4 < 7.41, this is ≤ 8|V|/ϱ_0² if δ and then ε are small.

(d) *φ on ∂_1V.* There φ = t/(ε²+t²)^{1/2} with t = |∂_nv|, so we need a lower bound for |∂_nv_ε| that does not depend on ε. By (L2), a^{ij}∇_i∇_jv = 0 with a = g_V^{-1}+2ων⊗ν, g_V^{-1} ≤ a ≤ 3g_V^{-1}. So v is a nonnegative solution of a linear equation in non-divergence form without a term of order zero, whose ellipticity constants and coefficient bounds do not depend on ε,
and v ≥ ϱ_1/2 in a neighbourhood of Γ that does not depend on ε. Let z be the distance to ∂_1V and τ_0 > 0 small and fixed. Then v ≥ c > 0 on {z = τ_0}∩𝒟 with c independent of ε (small): let 0 ≤ ζ ≤ 1 be a cutoff function that vanishes near ∂_1V∪Γ, and test (L2) with ζ⁴(v+ε)^{-3}. With y := ζ|∇v|/(v+ε) and ε/(v+ε) ≤ 1 this gives
3∫(y⁴+ζ²(ε/(v+ε))²y²) ≤ 4∫|∇ζ|(y³+ζ²(ε/(v+ε))²y), hence ∫ζ⁴|∇log(v+ε)|⁴ ≤ (27/8)∫|∇ζ|⁴+(4/3)∫ζ²|∇ζ|² by 4|∇ζ|y³ ≤ 2y⁴+(27/8)|∇ζ|⁴ and 4|∇ζ|y ≤ 3y²+(4/3)|∇ζ|². As 4 > 2, Morrey's inequality bounds the oscillation of log(v+ε), independently of ε, on every compact connected set
K ⊂ 𝒟̄∖(∂_1V∪Γ) with regular boundary. By (a) the closure of every component of 𝒟 meets Γ, so for each component we can choose K such that it contains the part of {z = τ_0} in this component and a point where v ≥ ϱ_1/2 for all ε. For large α the function b := c(e^{αz}−1)/(e^{ατ_0}−1) satisfies
a^{ij}∇_i∇_jb > 0 on {0 < z < τ_0}. By the maximum principle v ≥ b there, so |∂_nv_ε| ≥ c' > 0 on ∂_1V with c' independent of ε (it depends on 𝒟, which is fixed before ε → 0), and φ ≥ 1−δ' on ∂_1V for small ε. ∎

(The regularity theorem in (b) is quoted, not re-proved. `checks/check_cutoff.py` tests the lemma numerically in simple cases: J_V(φ) for solutions of (L2) without critical points on curved rectangles, and the minimum of J_V over φ with the given boundary values, without the constraint 0 ≤ φ ≤ 1, on those random surfaces
with holes on which J_V is positive definite. The reviewer's independent scripts `reviews/local_checks_lemma/` treat the cases that this leaves out: critical points of v in the interior and on ∂_2V, corners of 𝒟, ε → 0, the constraint 0 ≤ φ ≤ 1 and indefinite forms.)

*Step 3 (walls between S and T').* Let ϑ be the number in (h4), η_1 := 1/(800ϑ), η_0 := 0.7ϑ^{-3/2}√A_0 (so η_0 < η_1 by (h4)), and for 0 ≤ η ≤ η_1, Ω ⊂ Y,

    F_η(Ω) := |𝒲| − ½t + (½−η)s,   that is  cosγ_T = ½,  cosγ_S = −(½−η);   sinγ_T, sinγ_S ≥ √3/2.

(3a) By (4.5), F_η(Ω) ≥ ½|𝒲| − ηs − ½δ_σ. If F_η(Ω) ≤ 0, then also ½t ≥ (½−η)s, so

    (4.8)  |𝒲| ≤ 2ηs+δ_σ,   t ≥ (1−2η)s,   s ≤ |T'|/(1−2η) ≤ 1.003A_0 (σ small).

(3b) As F_η(∅) = 0, minimizers exist (the sets with F_η ≤ 0 have bounded perimeter) and satisfy (4.8). The function G(η) := −min F_η is the supremum of the affine functions η ↦ −|𝒲|+½t−½s+ηs. So G is convex and nondecreasing, G ≥ 0, G(0) ≤ ½δ_σ, and s(Ω) is a subgradient of G at η for every
minimizer Ω of F_η.

(3c) *G(η_0) ≥ c_0 with c_0 > 0 independent of σ.* Near q, T is a graph d = u over S with u(q) = 0, Du(q) = 0, so u ≤ Cϱ^{3/2} on the disc D_ϱ ⊂ S of radius ϱ around q. For small σ, T' is near q the graph d = u'(x) of a function over D_ϱ; let Ω := {(x,d) : x ∈ D_ϱ, −σ ≤ d ≤ u'(x)} ⊂ Y. As σ → 0, s(Ω) → |D_ϱ|, liminf t(Ω) ≥ (1−Cϱ^{3/2})|D_ϱ|,
limsup|𝒲| ≤ Cϱ·ϱ^{3/2}. So limsup_{σ→0} F_{η_0}(Ω) ≤ Cϱ^{5/2} − η_0|D_ϱ|, which is < 0 if ϱ is small. Fix such a ϱ and let −2c_0 be this bound.
Consequently, for η ∈ [η_0,η_1] and every minimizer Ω of F_η, s(Ω) ≥ (G(η)−G(0))/η ≥ (c_0−½δ_σ)/η_1 ≥ s_0 := c_0/(2η_1) > 0 for small σ.

(3d) *Caps and test functions.* Let Ω minimize F_η, η ∈ [η_0,η_1], and let D ⊂ S_σ be its trace, so |D| = s. Call a component V of W a *cap* if V is a disc with ∂V ⊂ S_σ and V ⊂ X_σ(ϱ_0). Let 𝒞 be the union of the caps, W_J the union of the components of W that meet S_σ and are not caps, and ℓ_J := ℓ(W_J∩S_σ). Then ∂D = (𝒞∪W_J)∩S_σ.

For every δ' > 0 and every component V of W_J there is a Lipschitz function φ_V: V → [0,1] with φ_V = 0 on {d_σ ≥ ϱ_0}, φ_V ≥ 1−δ' on V∩S_σ and J_V(φ_V) ≤ 8|V|/ϱ_0². If V ⊄ X_σ(ϱ_0), this is Lemma 4.5 with f = d_σ|_V, ∂_1V = V∩S_σ, ∂_2V = V∩T'. If V ⊂ X_σ(ϱ_0), take φ_V = 1:
V has nonempty boundary and is not a disc (a disc that meets S_σ has its only boundary circle there, so it would be a cap), hence J_V(1) = 2πχ(V) ≤ 0.

(3e) *Many walls are not caps.* Let ε_1 := 1/(4√ϑ). The following claim is proved in Step 4. For small σ,

    (4.9)  ℓ_J ≥ ε_1√s    for all η ∈ [η_0,η_1] and all minimizers Ω of F_η.

(3f) *Growth.* Let η ∈ (η_0,η_1) be a point where G has a second-order expansion (almost every point, G being convex), and Ω a minimizer of F_η, so s = s(Ω) = G'(η). Use (4.6) with φ = φ_V on the components V of W_J and φ = 0 on the other components, and x := ℓ_J/sinγ_S. By (4.9),
x ≥ ℓ_J ≥ ε_1√s ≥ ε_1√s_0. As φ is supported in X_σ(ϱ_0), (4.7), (h1), (h3) and (4.4) give

    Q(φ) ≤ 3x + ½(κ_σ²+16/ϱ_0²)|W_J| + (2/√3)σ²ℓ_T,   ℓ_T := ℓ(W_J∩T').

By (4.8) and (h4) the second term is ≤ κ_*²ηs+o(1) ≤ (ϑ/A_0)ηs+o(1). Third term: let Z_0 be a fixed smooth vector field on X^+ that differs by less than 1/10 from the outward unit normal of T along T, and ζ a cutoff function, ζ = 1 on T', ζ = 0 at distance ≥ σ/4 from T',
|∇ζ| ≤ 8/σ. For small σ, Z_0 is 1/5-close to the outward normal N_{T'} along T'. The outer conormal n of W along T' has ⟨n,N_{T'}⟩ = sinγ_T = √3/2, so ⟨Z_0,n⟩ ≥ ½, and the first variation formula for the minimal surface W_J gives ½ℓ_T ≤ ∫_{W_J}div_W(ζZ_0) ≤ (C/σ)|W_J|. So σ²ℓ_T ≤ Cσ|W_J| = o(1).
Since x ≥ ε_1√s_0 with s_0 independent of σ, all o(1) terms together are ≤ 0.03x for small σ, and Q(φ) ≤ Q_1 := 1.01(3x+(ϑ/A_0)ηs).

By (4.6), s(Ω_τ) grows at the rate x' ∈ [(1−δ')x,x] at τ = 0. For small |h| take τ = hx'/Q_1 in Ω_τ. As F_{η+h} = F_η − hs(·), (4.6) gives G(η+h) ≥ −F_{η+h}(Ω_τ) ≥ G(η) + hs + hτx' − ½Q_1τ² − C|h|³ = G(η) + hG'(η) + x'²h²/(2Q_1) − C|h|³. As δ' > 0 is arbitrary (η and Ω are fixed),
G''(η) ≥ x²/Q_1. For fixed η and s this quotient increases with x, so by (4.9)

    (4.10)  G''(η) ≥ ε_1²s/(1.01(3ε_1√s+(ϑ/A_0)ηs)),  s = G'(η),   for almost every η ∈ (η_0,η_1).

(3g) *Conclusion.* Put y := √G' and y_* := √(1.003A_0). By (4.8), y ≤ y_* on (η_0,η_1). So by (4.10), almost everywhere on (η_0,η_1),

    y' = G''/(2y) ≥ ε_1²/(2.02(3ε_1+(ϑ/A_0)ηy)) ≥ ε_1²/(2.02(3ε_1+(ϑ/A_0)ηy_*)).

As y is nondecreasing, its limit for η → η_1 is at least the integral of the right side over (η_0,η_1), that is

    (ε_1²A_0/(2.02ϑy_*))·log[(3ε_1+ϑη_1y_*/A_0)/(3ε_1+ϑη_0y_*/A_0)].

Here 3ε_1 = 0.75ϑ^{-1/2}, ϑη_0y_*/A_0 ≤ 0.702ϑ^{-1/2} and ϑη_1y_*/A_0 ≥ 1/(800√A_0). So the quotient in the bracket is ≥ √ϑ/(1200√A_0) ≥ e^{40ϑ²} by (h4), its logarithm is ≥ 40ϑ², and with ε_1² = 1/(16ϑ) and A_0 = y_*²/1.003 the limit of y is ≥ (40/(16·2.02·1.003))y_* > 1.2y_*. This contradicts y ≤ y_*.
So T∩S = ∅, once (4.9) is proved.

(The cost of the negative curvature is the term (ϑ/A_0)ηs in Q_1. It is comparable with 3x when η is of the order η_0; for larger η it slows down the growth of √G' to the rate 1/η. This is why η runs over a long interval, and why the size of A_0 enters through log(η_1/η_0).)

*Step 4 (proof of (4.9)).* If (4.9) fails, then D is bounded by caps, up to a small error, and D and the caps form 2-spheres. Because A_σ is the least area, these spheres cannot be replaced by much smaller surfaces; on the other hand most of their area lies in S_σ. We give area in S_σ a price λ < 1. Minimal surfaces for this price have free boundary curves in S_σ, and the Gauss–Bonnet theorem
shows that they leave S_σ quickly when λ increases. This leads to a contradiction. No assumption on the topology of X is needed.

Let η ∈ [η_0,η_1], let Ω be a minimizer of F_η, and suppose that ℓ_J < ε_1√s. "For small σ" is always meant uniformly in η and Ω; as s ≥ s_0 by (3c), we may assume that δ_σ/s is as small as we like. The decay that we get from the second variation in (4f) has a rate proportional to 1/ϑ; therefore all errors below are kept ≤ const/ϑ.

(4a) *Spheres.* W_J∩S_σ is a finite union of disjoint circles of total length ℓ_J < ε_1√s < ½. They divide S_σ into two open sets, each of which has the boundary W_J∩S_σ and lies on one side of it (colour the components of the complement alternately). Let D^# be the one with the smaller area. By (h2) on S_σ, |D^#| ≤ ℓ_J²/(3π) < β_1s with β_1 := ε_1²/(3π) = 1/(48πϑ) < 0.00664/ϑ. Along each curve of W_J∩S_σ both D and D^# change, so D△D^# has no boundary there, except the curve itself; let D^♭ be the interior of its closure. The boundary of D^♭ consists of the circles ∂V, V a cap, and |D^♭| ≤ (1+β_1)s.
Each component of D^♭ is a 2-sphere with holes, and each circle ∂V, V a cap, is a boundary circle of exactly one component of D^♭. So Γ^♭ := D^♭∪𝒞 is a disjoint union of embedded, piecewise smooth 2-spheres, and each of them contains exactly one component of D^♭. (If there are no caps, then D^♭ = ∅, since |D^♭| < |S_σ|; then Γ^♭ = ∅, and (4.11) with f = 0 is already the contradiction.) Embedded 2-spheres are two-sided; let N be the unit normal of Γ^♭ that points into X_σ on D^♭.
Push Γ^♭ a little in the direction of N. This gives a closed piecewise smooth surface Γ_0 ⊂ int X_σ: near a circle ∂V the two sheets of Γ^♭ bound a wedge of X_σ with angle γ_S or π−γ_S, and N points into this wedge on both sheets. Let F_0 be the region between Γ^♭ and Γ_0, and N_0 the unit normal of Γ_0 that points out of F_0. The trace of F_0 on S_σ is 1_{D^♭}.

(4b) *Surfaces with multiplicity and prices.* For 0 < λ,μ ≤ 1 and integer-valued f ∈ BV(X_σ) with bounded support, let

    𝐦_f := N_0ℋ²⌊Γ_0 + Df  (a vector measure on int X_σ),   s^±(f) := ∫_{S_σ}f^±  (traces, f^± := max(±f,0)),
    P_{λ,μ}(f) := |𝐦_f|(int X_σ) + λs^+(f) + μs^-(f),   g(λ,μ) := inf_f P_{λ,μ}(f).

So 𝐦_f is the co-oriented surface Γ_0+∂f with multiplicities. We need two facts, for small σ:

    (4.11)  g(λ,μ) ≤ (λ+0.0092/ϑ)s,   P_{1,1}(f) ≥ (1−0.0117/ϑ)s for all admissible f.

*Upper bound.* For f_0 := 1_{F_0} the two contributions on Γ_0 cancel: 𝐦_{f_0} = Nℋ²⌊𝒞, and f_0 = 1_{D^♭} on S_σ. So g(λ,μ) ≤ |𝒞|+λ|D^♭| ≤ (2η_1+λ(1+β_1))s+δ_σ by (4.8), and 2η_1+β_1 < 0.00914/ϑ.

*Lower bound.* We add surfaces modulo 2: "+" is the symmetric difference up to null sets, for surfaces and for sets, and the boundary of a subset of X_σ includes its trace on S_σ. Let F be the set where f is odd. Df is a jump measure with integer jumps; if j is the jump of f, the density of 𝐦_f is j times a unit normal off Γ_0 and (1+j)N_0 on Γ_0 (jump in the direction N_0). So, up to null sets, this density is odd exactly on Γ_0+∂F,
and the trace of f on S_σ is odd exactly where the trace of F is 1. An odd integer has modulus ≥ 1, hence P_{1,1}(f) ≥ |Γ_0+∂F|. Put Γ^# := (T'∖∂Ω)+(𝒲∖𝒞)+D^#. As ∂Ω = 𝒲+D+(T'∩∂Ω), we have
Γ^♭+Γ^# = T'+∂Ω. With ∂F_0 = Γ^♭+Γ_0 and ∂Y = S_σ+T' this gives

    Γ_0+∂F+Γ^# = Γ^♭+∂F_0+∂F+Γ^# = T'+∂Ω+∂F_0+∂F = S_σ+∂(Y+Ω+F_0+F).

The right side is the boundary of the bounded set N_σ∪(Y+Ω+F_0+F), so its area is ≥ A_σ. By (4.8), P_{1,1}(f) ≥ A_σ−|Γ^#| ≥ A_σ−(|T'|−t)−|𝒲|−|D^#| ≥ (1−4η_1−β_1)s−2δ_σ, and 4η_1+β_1 < 0.01164/ϑ.

(4c) *Minimizers.* Let λ,μ < 1. Then g(λ,μ) is attained: in a minimizing sequence we can cut off the functions f along {|x| = ϱ_∞} (apply the argument of Step 0 to the bounded sets {f ≥ k}, k ≥ 1, and {f < k}, k ≤ 0; Γ_0 lies in {|x| < ϱ_∞} if ϱ_∞ is large). The functions, extended by 0 to X^+, are then bounded in BV(X^+) and supported in
a fixed compact set, so a subsequence converges in L¹ to an integer-valued function. P_{λ,μ} is lower semicontinuous: 𝐦_f converges weakly, and near S_σ the argument of Step 2 applies to f^+ and f^-.

Let f be a minimizer. In a small ball B ⊂ int X_σ put f̂ := f if B∩Γ_0 = ∅; if Γ_0 divides B into two parts, put f̂ := f+1 on the part into which N_0 points and f̂ := f on the other part. Near S_σ put f̂ := f. Then 𝐦_f = Df̂, and |Df̂| = Σ_k|∂{f̂ ≥ k}|. Each set {f̂ ≥ k} has least perimeter in B: if E^* differs from it only in a compact subset of B, then f+1_{E^*}−1_{{f̂≥k}}
is admissible, and its total variation is at most the sum of the perimeters. In the same way, near S_σ each set E = {f ≥ k}, k ≥ 1, minimizes |∂E∩int X_σ|+λ|E∩S_σ|, and each set E = {f < k}, k ≤ 0, minimizes |∂E∩int X_σ|+μ|E∩S_σ| (for k ≥ 1 the competitor is u−v with u := Σ_{j≥1,j≠k}1_{{f≥j}}+1_{E^*}, v := f^-, and (u−v)^+ ≤ u, (u−v)^- ≤ v; for k ≤ 0 likewise). By the references in Step 2, which are local, the boundaries of these sets are smooth minimal surfaces up to S_σ, and they meet S_σ exactly in
their boundary curves, at the angle γ with cosγ = −λ, measured inside {f ≥ k} (k ≥ 1), and at the angle γ_- with cosγ_- = −μ, measured inside {f < k} (k ≤ 0). By the density estimates (arXiv:1402.0549, Lemma 2.8) only finitely many k occur in a compact set. The sets {f̂ ≥ k} are nested. So the strong maximum principle and Hopf's boundary point lemma show that two of these surfaces coincide
near every common point in int X_σ, and near every common point on S_σ if they belong to the same type (k ≥ 1 or k ≤ 0): there the traces are nested and the angles are equal, so the tangent planes agree and both surfaces are graphs over the same half disc in suitable coordinates. Surfaces of different types have no common point on S_σ:
{f ≥ k} and {f < k'} are disjoint for k ≥ 1 > k', and at a common point they would have disjoint tangent wedges with angles γ, γ_- > π/2 in a half-space. Consequently

    𝐦_f = Σ_im_iNℋ²⌊Σ_i

with finitely many disjoint compact connected embedded smooth minimal surfaces Σ_i, ∂Σ_i = Σ_i∩S_σ, integers m_i ≥ 1 and a smooth unit normal N, which points to the larger values of f̂. Let ∂^+Σ_i and ∂^-Σ_i be the unions of the boundary curves of the first and of the second type, ℓ_i^± := ℓ(∂^±Σ_i), sinγ = √(1−λ²) and sinγ_- = √(1−μ²).
(As f̂ is defined only locally, one surface Σ_i can have boundary curves of both types. This is why we use two prices.)

(4d) *Isoperimetric inequality:* 3πs^+(f) ≤ Σ_im_i(ℓ_i^+)² if s^+(f) ≤ 1.5A_0. We have s^+(f) = Σ_{k≥1}|D_k| with D_k := {f ≥ k}∩S_σ, and the boundary curves of all these D_k are the curves of the ∂^+Σ_i, each taken m_i times. If one of these curves is longer than ½, or if for some k the squares of the lengths of the boundary curves of D_k add up to at least 1, the inequality holds because
3π·1.5A_0 < ¼. Otherwise each boundary curve c_j of D_k bounds a disc Δ_j ⊂ S_σ with |Δ_j| ≤ ℓ(c_j)²/(3π), by (h2). Here Σ_j|Δ_j| < 1 < |S_σ|, so no two of the Δ_j cover S_σ, and any two of them are disjoint or nested. Hence S_σ∖⋃Δ_j is connected; it contains no boundary point of D_k and has area > 10 > |D_k|, so it does not meet D_k. Hence |D_k| ≤ Σ_j|Δ_j| ≤ Σ_jℓ(c_j)²/(3π). Sum over k.

(4e) *Second variation.* The function g is an infimum of affine functions of (λ,μ), nondecreasing in both variables. So g is concave, hence continuous, on (0,1)², and by Alexandrov's theorem it has a second-order expansion at almost every (λ,μ). At such a point s^+(f) = ∂_λg and s^-(f) = ∂_μg for every minimizer f, and with q_i := 2π+3ℓ_i^+/sinγ+3ℓ_i^-/sinγ_-+½(κ_σ²+16/ϱ_0²)|Σ_i|,

    (4.12)  −∂_λ²g ≥ Σ_im_i(ℓ_i^+/sinγ)²/q_i,   −∂_μ²g ≥ (ℓ_i^-/sinγ_-)²/q_i for every i.

*Proof.* Let δ' > 0. If ∂Σ_i ≠ ∅, there is a Lipschitz function φ^i: Σ_i → [0,1] with φ^i = 0 on {d_σ ≥ ϱ_0}, φ^i ≥ 1−δ' on ∂Σ_i and J_{Σ_i}(φ^i) ≤ 2π+8|Σ_i|/ϱ_0²: take φ^i = 1 if Σ_i ⊂ X_σ(ϱ_0) (then J = 2πχ(Σ_i) ≤ 2π), and Lemma 4.5 with ∂_1V = ∂Σ_i, ∂_2V = ∅ otherwise. Let a_i be real numbers (a_i = 0 if ∂Σ_i = ∅), and let ψ_τ be the flow of a vector field ξ that is tangential to S_σ along S_σ and has the normal component a_iφ^iN on Σ_i.
Let −h_τ(x) be the number of times t ∈ (0,τ) at which the moving surface ψ_t(Γ_0) passes x, counted with the sign of the normal component of ξ (the normal of ψ_t(Γ_0) is transported from N_0). This is an integer for almost every x, and h_τ = 0 near S_σ; since Γ_0 is closed, Dh_τ is the image of N_0ℋ²⌊Γ_0 under ψ_τ minus N_0ℋ²⌊Γ_0. So f_τ := f∘ψ_τ^{-1}+h_τ is integer-valued, and 𝐦_{f_τ} is the image of 𝐦_f under ψ_τ.
All m_i sheets on Σ_i move together. Where a_iφ^i > 0, the sets {f ≥ k}, k ≥ 1, shrink and the sets {f < k}, k ≤ 0, grow.
The formulas (4.6), (4.7) are sums of a term on W and of one term for each boundary curve; so they hold for each single sheet, with the angle that belongs to each curve. They use only that the sheet is minimal and obeys Young's law, and they do not change if the set is replaced by its complement (γ → π−γ, N → −N, φ → −φ), so curves of both types are allowed. With (h1), (h3) they give

    P_{λ,μ}(f_τ) ≤ P_{λ,μ}(f) + ½τ²Σ_im_ia_i²q_i + O(|τ|³),
    d/dτ s^+(f_τ) = −Σ_im_i(a_i/sinγ)∫_{∂^+Σ_i}φ^i,   d/dτ s^-(f_τ) = Σ_im_i(a_i/sinγ_-)∫_{∂^-Σ_i}φ^i   at τ = 0.

For the first inequality let a_i := ℓ_i^+/(q_isinγ) and x := Σ_im_i(ℓ_i^+/sinγ)²/q_i, and take τ = h > 0: g(λ+h,μ) ≤ P_{λ+h,μ}(f_h) ≤ g(λ,μ)+hs^+(f)−(1−δ')h²x+½h²x+O(h³), so −∂_λ²g ≥ (1−2δ')x, and δ' > 0 is arbitrary. For the second inequality move only Σ_i, with a_i := −ℓ_i^-/(q_isinγ_-), and change μ to μ+h. ∎

(4f) *The choice of μ.* Let λ_1 := 1−0.01/ϑ and μ_1 := 1−0.02/ϑ ≥ 0.98. For minimizers f with μ ≥ μ_1, (4.11) gives s^-(f) ≤ 1.0092s/0.98 ≤ 1.03s. So for every λ, the function ∂_μg(λ,·) on (μ_1,λ_1) is nonincreasing with values in [0,1.03s], and −∂_μ²g has integral ≤ 0.3·1.03s < 0.31s over (0.7,λ_1)×(μ_1,λ_1) (the derivative of a nonincreasing function, which exists almost everywhere, has an integral at most equal to the total decrease). The interval (μ_1,λ_1) has length 0.01/ϑ. Hence the set of all μ ∈ (μ_1,λ_1) with ∫_{0.7}^{λ_1}(−∂_μ²g)dλ ≤ 31ϑs has positive measure. The set of all μ for which (4.12) fails on a set of λ of positive measure is a null set.
So there is a number μ ∈ (μ_1,λ_1), fixed from now on, such that (4.12) holds at (λ,μ) for almost every λ ∈ (0.7,λ_1), and −∂_μ²g(λ,μ) ≤ 3.1·10⁵ϑ³s for all these λ outside a set I_0 of measure |I_0| ≤ 10^{-4}/ϑ². Let s^+(λ) := ∂_λg(λ,μ). We show

    (∗)  −ds^+/dλ ≥ (1.385/ϑ) s^+/(1−λ²)    for almost every λ ∈ (0.7,λ_1)∖I_0.

Let f be a minimizer, u_i := ℓ_i^+/sinγ and y_i := 3ℓ_i^-/sinγ_-. By (4.12), (4.8) and (h4), y_i² ≤ 9·3.1·10⁵ϑ³s·q_i ≤ 0.3ϑ³e^{−80ϑ²}q_i ≤ 10^{-30}q_i, so y_i ≤ 10^{-15}√q_i ≤ 10^{-15}(1+q_i). Also |Σ_i| ≤ g(λ,μ) ≤ 1.0092·1.003A_0, so by (h4) the last term of q_i is ≤ 0.507ϑ for small σ. Hence q_i ≤ 2π+0.507ϑ+3u_i+10^{-15}(1+q_i), and q_i ≤ 6.791ϑ+3.01u_i.
By (4.11) and (4.8), s^+(λ) ≤ g(λ,μ)/λ ≤ (1+0.0092/0.7)s ≤ 1.5A_0, so (4d) applies. If ℓ_i^+ ≤ 5√A_0 for all i, then u_i ≤ 36√(ϑA_0) ≤ 0.002 because 1−λ² ≥ 0.0199/ϑ; so q_i ≤ 6.8ϑ, and (∗) follows from (4.12), (4d) and 3π/6.8 ≥ 1.385. If ℓ_i^+ > 5√A_0 for some i, then u_i > u_0 := 5√A_0/sinγ, and u_0 ≤ 0.002 as before; since u²/(6.791ϑ+3.01u) increases in u > 0, −ds^+/dλ ≥ u_0²/(6.8ϑ) = 25A_0/(6.8ϑ(1−λ²)); and 25A_0 ≥ 3π·1.5A_0 ≥ 3πs^+.

(4g) *Contradiction.* The function s^+ is nonincreasing, and λs^+(λ) ≤ g(λ,μ), so s^+ ≤ (1+0.0132/ϑ)s on (0.7,1) by (4.11). As long as s^+ > 0, the increments of the nonincreasing function log s^+ are at most the integrals of its derivative (jumps have the good sign); after the first zero of s^+ there is nothing to prove. For λ < λ_1 we have (1−λ²)^{-1} ≤ ϑ/0.0199, so the set I_0 costs at most the factor exp((1.385/ϑ)·(10^{-4}/ϑ²)·(ϑ/0.0199)) ≤ e^{0.007/ϑ}, and (∗) gives, with p := 0.6925/ϑ,

    s^+(λ) ≤ (1+0.0132/ϑ)e^{0.007/ϑ}w(λ)^p s   on (0.7,λ_1),   w(λ) := (1.7/0.3)(1−λ)/(1+λ) ≤ (1−λ)/0.3.

On [λ_1,1) we use only s^+ ≤ (1+0.0132/ϑ)s. So ∫_{0.7}^1s^+dλ ≤ (1+0.0132/ϑ)e^{0.007/ϑ}(0.3/(1+p)+0.01/ϑ)s. The functions (1+0.0132v)e^{0.007v} and 0.3/(1+0.6925v) of v = 1/ϑ ∈ (0,1] are convex, so they are at most 1+0.0204v and 0.3−0.1227v (compare the values at v = 0 and v = 1). Hence

    ∫_{0.7}^1s^+dλ ≤ (1+0.0204/ϑ)(0.3−0.1127/ϑ)s ≤ (0.3−0.106/ϑ)s.

On the other hand, let f be a minimizer for (λ,μ), λ > 0.7. By (4.11), (1−0.0117/ϑ)s ≤ P_{1,1}(f) = g(λ,μ)+(1−λ)s^+(f)+(1−μ)s^-(f) ≤ g(λ,μ)+1.02(1−λ)s+(0.0206/ϑ)s. Let λ → 1: lim_{λ→1}g(λ,μ) ≥ (1−0.0323/ϑ)s, and with (4.11) for g(0.7,μ)
∫_{0.7}^1s^+dλ = lim_{λ→1}g(λ,μ)−g(0.7,μ) ≥ (0.3−0.0415/ϑ)s. This is a contradiction, since s > 0. So (4.9) holds, and T∩S = ∅. ∎

The numerical constants of Steps 3 and 4 (and of 4.4) are verified in interval arithmetic in `checks/check_contact.py`. This script checks the numbers only; the inequalities (4.12) were tested separately on explicit surfaces, some of them with boundary curves of both types (`reviews/nosphere_checks_2/`, scripts c2, c3, c6, c7, c10). Step 3 uses only walls that have χ ≤ 0 or leave X(ϱ_0), so that no term 2π enters, and Step 4 shows that there are always enough such walls.

### 4.4 Proof of Theorem 4.1(i)

Rescaled units. Let c > 0, X ∈ 𝒜_r(c), and suppose m(X) < (1−ε)m_*r². Put ϑ := max(1,17c²C_ε), and let r be so small that Theorem 3.1 applies, that (h1), (h2) hold for ∂X (see below), and that C_εr⁴ ≤ 10^{-7}e^{−80ϑ²}; this defines r_1(ε,c). By Theorem 3.1, ∂X is enclosed by a surface of area ≤ C_εr⁴ in int X.
We verify the hypotheses of Proposition 4.4 for (X,g_X), S = ∂X. The metric of S is γ_r = σ+O(r²) in C², and H_S = 2+O(r²); on the round unit sphere ℓ² ≥ A(4π−A) for the smaller area A, so A ≤ ℓ²/(4π−0.2) if ℓ ≤ 1. This gives (h1), (h2) for small r. In rescaled units the definition of 𝒜_r(c) says that (h3) holds
with ϱ_0 := r²/c and κ := cr^{-2}. Finally A_0 ≤ C_εr⁴ ≤ 10^{-7}e^{−80ϑ²} and κ_*²A_0 = (c²+16c²)r^{-4}A_0 ≤ 17c²C_ε ≤ ϑ, which is (h4). Hence there is a smooth closed minimal surface T = ∂E_0 ⊂ int X (possibly disconnected) that separates ∂X from infinity. As H_T = 0 ≤ |tr_TK|, Lemma 4.3(a) with U = X∖E_0 shows that X violates rule (b). ∎

*Functions c(r) (Corollary 4.2(1)).* The thresholds for Theorem 3.1 and for (h1), (h2) do not depend on c. If c(r) = o((log(1/r))^{1/4}), then ϑ(r) := max(1,17c(r)²C_ε) satisfies 80ϑ(r)² ≤ log(1/r) for small r, so 10^{-7}e^{−80ϑ(r)²} ≥ 10^{-7}r ≥ C_εr⁴ for small r, and the proof applies to all X ∈ 𝒜_r(c(r)).

### 4.5 Proof of Theorem 4.1(ii): thin collars

Only the minimizing property of the hull E_0 and the metric in a thin collar of S are used here; K does not occur. (In this subsection the letters J, U, V, s, k, b_j, ρ have meanings of their own, which are given where they appear.) The reason for the width r⁵: a surface that touches S_r from outside and has H ≥ 0 can leave S_r only slowly (in measure), by about ϱ²/r at distance ϱ from the contact point, and the size of the hull is ϱ ~ r³.

**Proposition 4.6.** For every Λ ≥ 1 there is a number C_*(Λ) ≥ 1 with the following property. Let (X,g) be a smooth connected complete one-ended asymptotically flat Riemannian 3-manifold with boundary S ≅ S², and let E_0, T = ∂E_0 and A_0 = |T| be as in Step 0 of Section 4.3 (the hypotheses (h1)–(h4) are used in Step 0 only for the sign in (4.2), which is not needed here). Suppose that around every q ∈ S there are coordinates
x ∈ D_{1/2} ⊂ R² of S, D_s := {|x| < s}, with x(q) = 0 and 0.9δ ≤ γ_0 ≤ 1.1δ, where γ_0 is the metric of S. Suppose that for some h_0 > 0 the normal exponential map (y,d) ↦ exp_y(dν) is a diffeomorphism of S×[0,h_0) onto a neighbourhood of S in X, so that g = dd²+γ_d there, and that

    (4.13)  γ_d ≥ Λ^{-1}γ_0,   H_d ≤ Λ   for 0 ≤ d < h_0,

where H_d is the mean curvature of S×{d} for the normal ∂_d. (The two bounds also imply γ_d ≤ Λe^{2Λd}γ_0, because the area element of γ_d is at most e^{Λd} times that of γ_0.) If C_*(Λ)A_0 ≤ min(h_0,1), then T∩S = ∅.

*Proof.* Suppose that q ∈ T∩S. We use the coordinates x at q, and (x,d) in the collar over D_{1/2}. There γ_d ≥ (2Λ)^{-1}δ. Let J(x,d)dx be the area element of γ_d. Then J ≥ (2Λ)^{-1}, and J ≤ 1.1e^{Λd} ≤ 2Λ for d ≤ 1/(4Λ), because ∂_dJ = H_dJ ≤ ΛJ. |·| is the Lebesgue measure for subsets of the x-plane and of the (x,d)-space, and the area for surfaces. n is the unit normal of T that points out of E_0 (N is the collar of Step 0), and U := X∖E_0.
U is open, T = ∂U, and U lies in {d > 0}, since S ⊂ E_0. C denotes constants that depend only on Λ.

(a) *Comparison.* Let 0 < s ≤ ½, let φ: D_s → [0,h_0) be Lipschitz with φ ≤ 1/(4Λ) and φ = 0 near ∂D_s, and put

    V := {(x,d) : x ∈ D_s, 0 ≤ d < φ(x)},   U^φ := {x ∈ D_s : φ(x) > 0, (x,φ(x)) ∈ U}.

E_0∪V̄ is bounded and contains E_0 ⊃ N, so it is an admissible competitor in X^+; every point of V is an interior point of it (in X^+). So its boundary is contained in the union of T∖V and of the graph of φ over U^φ. As E_0 is a minimizer,

    (4.14)  |T∩V| ≤ ∫_{U^φ}J(x,φ)(1+|dφ|²)^{1/2}dx   (|dφ| measured with γ_φ).

The divergence theorem for the field ∂_d on the set U∩V, which has finite perimeter, gives

    (4.15)  ∫_{T∩V}⟨n,∂_d⟩ ≥ ∫_{U^φ}J(x,φ)dx − ∫_{U∩V}H_d.

Indeed, up to null sets the boundary of U∩V consists of T∩V with the outer normal −n (this includes the points of T∩S with φ > 0), of the graph of φ over U^φ with the upward normal, and of those points of T on the graph of φ at which U and V have the same outer normal; the flux of ∂_d through the last part is ≥ 0. Subtract (4.15) from (4.14), and use (1+t²)^{1/2}−1 ≤ ½t² and H_d ≤ Λ:

    (4.16)  𝓔 := ∫_{T∩V}(1−⟨n,∂_d⟩) ≤ C sup|∂φ|²·|U^φ| + C|U∩V|.

On T we have |∇^Td|² = 1−⟨n,∂_d⟩² ≤ 2(1−⟨n,∂_d⟩). So the coarea formula and the Cauchy–Schwarz inequality give

    (4.17)  ∫_0^{h_0}ℋ¹(T∩V∩{d = σ})dσ = ∫_{T∩V}|∇^Td| ≤ (2|T∩V|𝓔)^{1/2}.

If (x,d) ∈ U∩V, then the segment {x}×[0,d] starts in E_0 and ends in U, so it meets T∩V. The projection to the x-plane increases areas at most by the factor 2Λ. Hence

    (4.18)  |{x ∈ D_s : {x}×[0,φ(x)) meets U}| ≤ 2Λ|T∩V|.

(b) *Iteration.* Let 0 < ρ ≤ 1/(2Λ) and k := Λρ² < h_0; so k ≤ ρ and k ≤ 1/(4Λ). For j = 0,1,2,… put k_j := k(½+2^{-j-1}), ρ_j := ρ(½+2^{-j-1}), and

    b_j := |U∩(D_{ρ_j}×[0,k_j))|,   β_j := b_j/(kρ²).

Let ζ_j: D_{ρ_j} → [0,1] be Lipschitz with ζ_j = 0 on D_{ρ_{j+1}}, ζ_j = 1 near ∂D_{ρ_j} and |∂ζ_j| ≤ 2^{j+3}/ρ. For τ ∈ (k_{j+1},k_j) let φ_τ := (τ−kζ_j)^+. By Fubini's theorem (substitute d = τ−kζ_j(x)), the integral of |U^{φ_τ}| over τ ∈ (k_{j+1},k_j) is at most b_j. So we can choose τ with |U^{φ_τ}| ≤ 2^{j+2}b_j/k. Take φ := φ_τ and s := ρ_j in (a).
As |∂φ| ≤ 2^{j+3}k/ρ ≤ 2^{j+3}, U∩V ⊂ D_{ρ_j}×[0,k_j) and kρ^{-2} = Λ ≥ 1, (4.14) and (4.16) give

    |T∩V| ≤ C4^j|U^φ| ≤ C8^jb_j/k,   𝓔 ≤ C4^j(k/ρ)²|U^φ|+Cb_j ≤ C8^jkρ^{-2}b_j.

On D_{ρ_{j+1}} we have φ = τ > k_{j+1}. For 0 < σ < k_{j+1} let U_σ := {x ∈ D_{ρ_{j+1}} : (x,σ) ∈ U}. This is an open set, and its boundary in D_{ρ_{j+1}} is contained in {x : (x,σ) ∈ T}. So by (4.17) it has finite perimeter for almost every σ, and

    ∫_0^{k_{j+1}}Per(U_σ;D_{ρ_{j+1}})dσ ≤ C(|T∩V|𝓔)^{1/2} ≤ C8^jb_j/ρ.

By (4.18), |U_σ| ≤ C8^jb_j/k = C8^jβ_jρ² for all σ < k_{j+1}. If this bound is at most half the area of D_{ρ_{j+1}}, then |U_σ| ≤ Per(U_σ;D_{ρ_{j+1}})² by the relative isoperimetric inequality, and

    b_{j+1} = ∫_0^{k_{j+1}}|U_σ|dσ ≤ sup_σ|U_σ|^{1/2}·∫_0^{k_{j+1}}|U_σ|^{1/2}dσ ≤ (C8^jb_j/k)^{1/2}·C8^jb_j/ρ,   that is,   β_{j+1} ≤ C_5·8^{3j/2}β_j^{3/2},

where C_5 ≥ 1 depends only on Λ. Let δ_1 ∈ (0,C_5^{-2}8^{-6}] depend only on Λ and be so small that the condition on |U_σ| is satisfied whenever β_j ≤ 8^{-3j}δ_1. If β_0 ≤ δ_1, then β_j ≤ 8^{-3j}δ_1 for all j by induction, because C_5·8^{3j/2}(8^{-3j}δ_1)^{3/2} = C_5δ_1^{1/2}·8^{-3j}δ_1 ≤ 8^{-3(j+1)}δ_1. So b_j → 0, and the open set
U∩(D_{ρ/2}×(0,k/2)) is empty. This is impossible, because q ∈ T = ∂U and U ⊂ {d > 0}. Hence β_0 > δ_1.

(c) *Conclusion.* So the set of all x ∈ D_ρ for which {x}×[0,k) meets U has measure ≥ b_0/k > δ_1ρ². As in (4.18), this set is contained in the projection of T∩(D_ρ×[0,k)). Hence A_0 = |T| ≥ δ_1ρ²/(2Λ), for every ρ ≤ 1/(2Λ) with Λρ² < h_0. Now let C_*(Λ) := 12Λ³/δ_1 and ρ² := 3ΛA_0/δ_1 = C_*(Λ)A_0/(4Λ²).
If C_*(Λ)A_0 ≤ min(h_0,1), then ρ ≤ 1/(2Λ) and Λρ² ≤ h_0/(4Λ) < h_0, and we get A_0 ≥ (3/2)A_0, a contradiction. ∎

*Proof of Theorem 4.1(ii).* Rescaled units. Let C(ε,Λ) := C_*(Λ)C_ε and X ∈ ℬ_r(Λ,C(ε,Λ)r⁵), and suppose m(X) < (1−ε)m_*r². As in Section 4.4, Theorem 3.1 gives A_0 ≤ C_εr⁴ if r is small. The metric of ∂X is γ_r = σ+O(r²), and in normal coordinates of the unit sphere (2 sin ½)²δ ≤ σ ≤ δ for |x| ≤ ½, with (2 sin ½)² > 0.91; so the coordinates
of Proposition 4.6 exist for small r. In rescaled units the definition of ℬ_r(Λ,C(ε,Λ)r⁵) says that (4.13) holds with h_0 = C(ε,Λ)r⁴ ≥ C_*(Λ)A_0, and C_*(Λ)A_0 ≤ 1 for small r. So T∩∂X = ∅, T is a smooth closed minimal surface in int X, and Lemma 4.3(a) with U = X∖E_0 shows that X violates rule (b), as in Section 4.4. ∎

*Checks.* `checks/check_thin_collar.py` tests (4.15), (4.17), (4.18) and the last step of (4.16) numerically on explicit surfaces with and without overhangs in curved collars (these do not touch S and are not minimizers), and (4.14)–(4.17) on true minimizers over the unit sphere that touch S. It evaluates the constants of the iteration in interval arithmetic for Λ = 1, 3, 10 (they are absurdly large, C_*(3) is about 2.4·10^{20}).
The reviewer's scripts (`reviews/thin_collar_checks/`) also test (4.15) with contact and overlap sets of positive area, and search for counterexamples to Proposition 4.6 among computed hulls. They found contact for A_0 ≈ 2πh_0, so a collar width proportional to A_0 is of the right order; only the constant is far from optimal.

### 4.6 Remarks

1. *Rule (a) and rule (b).* The limit for rule (a) is √(μ²−|J|²) without restriction (Corollary 3.2). For rule (b) we have the same value as an upper bound without restriction, and as the limit over the class 𝒜_r(c), for every fixed c, and over the class ℬ_r(Λ,h(r)), for every fixed Λ ≥ 3 and every h(r) ≤ r/4 with h(r)/r⁵ → ∞. So a difference between the two rules in the limit, if there is one,
can come only from the sequences named in 4.1 under "What is not covered": the metric is uncontrolled at distance O(r⁵) from ∂X_r (in the sense of (β)), and at distance o(r³) there are points with R_g·r⁶ → −∞, so that |tr K|r³ is unbounded there.
**This remaining case is open here (for a > |b|).** (In the reading of rule (b) for connected surfaces only, exteriors with H_1(X;Z_2) ≠ 0 are open as well.)

   *Surfaces that touch ∂X.* The open case exists only because rule (b) says nothing about surfaces that touch ∂X. (For surfaces in int X the condition H ≤ |tr K| excludes no more exteriors than H² = (tr K)², by Lemma 4.3(a).) Consider the stronger rule (b⁺): there is no open set U ⊂ int X, U ⊃ {|x| > ϱ} for some ϱ, whose boundary T = ∂U in X is a closed embedded C¹ surface ≠ ∂X (it may touch ∂X and may be disconnected) such that U lies on one side of T, T is C² away from ∂X, and H_T ≤ |tr_TK| on T∖∂X for the normal pointing into U.
   Then (b⁺) implies rule (b): if S violates rule (b), let U be the component of X∖S that contains the end, together with those components of S that have it on both sides; then ∂U ⊂ S violates (b⁺), because |H_S| = |tr_SK|. And (b⁺) implies rule (a): if ∂X is not area outer-minimizing, the hull T = ∂E_0 of Step 0 in Section 4.3 (what is used of Step 0 here does not need (h1)–(h4)) has |T| < |∂X|, so T ≠ ∂X, and H_T = 0 on T∖∂X by (4.2); take U = X∖E_0. The exteriors X_{r,ε} of Theorem 2.1 obey (b⁺): on a surface T ≠ ∂X as above, s_0 := max s > 1. The connected set {s > s_0} does not meet T, so it lies in U, and at a point where s = s_0 the normal into U is ∇s/|∇s|. There H_T > |tr_TK|, as in Step 4 of Section 2.
   So for rule (b⁺) the limit is √(μ(p)²−|J(p)|²) for all data, by Corollary 3.2 and Theorem 2.1. This says nothing new about rule (b), because (b⁺) admits fewer exteriors.

2. *Where the proofs stop.* The second variation in 4.3 needs R_g ≥ −κ² at distance O(r³) from S_r, with κr³ (original units) bounded or growing very slowly (end of Section 4.4), whereas the DEC only gives R_g ≥ |K|²−(tr K)². For large κ this is not only a weakness of the estimates (heuristic, not used): over a flat piece of S_r with R_g = −κ² near it, the linearized equation for a minimal graph d = u over S_r
is Δu = H_S+½κ²u. Its solution (2H_S/κ²)(I_0(κϱ/√2)−1) touches S_r at one point and moves away from S_r only at distances of order κ^{-1}log κ (rescaled units). So for |tr K|r³ of order log(1/r) the area-minimizing enclosure may really touch S_r (between the growth rates of Section 4.4 and log(1/r) nothing is claimed; for the exteriors of Remark 6 it does touch S_r, otherwise Lemma 4.3(a) would contradict rule (b)), and, if the metric near S_r satisfies neither the condition of 𝒜_r nor that of ℬ_r, contact can then only be excluded with the help of K, that is, for surfaces with H = |tr K| instead of H = 0,
and only if the small mass itself is used as well, not just the small enclosing area (Remark 6). If K is replaced by K+ψg in a thin collar of S_r, with ψ so large on S_r that H_r < |tr(K+ψg)| there, then S_r is a barrier, and Eichmair's theorem provides a surface with H = |tr(K+ψg)| that strictly encloses S_r; under rule (b) it meets this collar, which can be as thin as we like.
But this surface minimizes area only with respect to outward variations, and for general K the equation H = |tr_ΣK| is not known to be the Euler equation of a functional; so the walls and prices of 4.3 are not available for it. The argument of 4.5 uses outward variations only, but it needs the bounds in the definition of ℬ_r, above all H_d ≤ Λ/r, and the DEC does not give them if K is large.

3. *Why the contact cannot be excluded by a positive mass theorem with boundary H ≤ |tr K|.* (A side remark: it is not used in any proof and is not part of the claim.) One would like to cut X along the outermost generalized horizon and to use such a theorem. One is stated in M. Khuri, *A note on the nonexistence of generalized apparent horizons in Minkowski space*, Class. Quantum
Grav. 26 (2009) 078001 (arXiv:0910.5042, with a slightly different title), with the strict inequality E > |P| and the consequence that Minkowski space contains no closed surface with H = |tr_SK|. (On 2026-12-30 we found no erratum: arXiv has only version 1 and the INSPIRE record lists none.) The following example appears to contradict that consequence and the strict inequality E > |P|; we have not examined whether other results of that paper are affected.
It has E = |P| = 0, so it says nothing against E ≥ |P|; but it shows that **no positive lower bound for the mass follows from the presence of such a boundary**. The remark is not used in any proof. ([E1] mentions the statement about Minkowski space in its introduction; nothing that we take from [E1] depends on it.)

   *Example.* Take the surface of revolution in Minkowski space with profile (ρ,z,t)(s), where s ∈ [s_−,s_+], u' = 1/ρ and
   z' = −cosh u + ρ' sinh u, t' = sinh u − ρ' cosh u. (4.19)
   Then ρ'²+z'²−t'² = 1, the pair (u,φ) is a conformal coordinate system (|X_u|² = |X_φ|² = ρ²), and, with the frame (e_ρ,e_z,e_t), X_uu + X_φφ = (ρ_uu−ρ)(1, sinh u, −cosh u), so the mean curvature vector is
   h = [ρ''−(1−ρ'²)/ρ]·(1, sinh u, −cosh u), (4.20)
   which is **null for every function ρ**. Moreover (t−z)' = e^{u}(1−ρ') and (t+z)' = −e^{−u}(1+ρ'); so if |ρ'| ≤ 1, then t−z is nondecreasing, t+z is nonincreasing and z' < 0. If ρ' = 1 to infinite order at s_− (the upper end) and ρ' = −1 to infinite order at s_+, then
   the surface can be closed smoothly by two rotationally symmetric caps, the top one in the null plane t−z = const and the bottom one in t+z = const; there h = ρ^{-1}(ρz_ρ)_ρ(e_z ± e_t), which is again null. In every spacelike slice (M,g,K) that contains the surface S we have |H| = |tr_SK|, since |h|² = H²−(tr_SK)²; and H ≥ 0 for the outward normal
   if ρ'' ≤ (1−ρ'²)/ρ on [s_−,s_+], (ρz_ρ)_ρ ≤ 0 on the top cap and (ρz_ρ)_ρ ≥ 0 on the bottom cap. Under these conditions z_ρ ≤ 0 on the top cap and z_ρ ≥ 0 on the bottom cap, so t−z is nondecreasing and t+z is nonincreasing along the whole profile from pole to pole, and |Δt| ≤ |Δz| for any two points of S.
   Equality with Δz ≠ 0 forces the two points to lie in a part of the profile where t−z or t+z is constant; there ρ is strictly monotone, so the points have different ρ. If Δz = 0, then z is constant between the two points, so both lie in one cap, where ρ is strictly monotone as well. Hence |Δt| < |Δx| for any two different points of S, and the closed surface S is embedded and acausal. An explicit choice: let w be an odd, smooth, nonincreasing function on [−u_0,u_0], equal to 1 to infinite order at −u_0; put ρ(u) = exp∫_0^u w (then ρ' = w), and on the caps z_ρ = ∓e^{u_0}(r_1/ρ)χ(ρ/r_1),
   where r_1 = ρ(±u_0) and χ is a smooth nondecreasing function of (ρ/r_1)² with χ(0) = 0 and χ = 1 to infinite order at ρ = r_1. On this surface tr_SK changes sign.

   *Complete slices through S exist.* S is a graph t = f over an embedded surface S̄ ⊂ R³ and, by compactness and because S is spacelike and acausal, |f(x)−f(y)| ≤ L|x−y| on S̄ with some L < 1. Let F_1 := min(max_{S̄}f, min_{y∈S̄}(f(y)+L|x−y|)). It is L-Lipschitz, equals f on S̄ and is constant outside a compact set.
   Mollify F_1 at a small scale δ, and near S̄ pass to f∘(nearest point projection) with a logarithmic cutoff between the distances δ and δ_0. This costs O(δ_0)+O(1/log(δ_0/δ)) in the gradient. The result is a smooth F with F = f on S̄, sup|∇F| < 1 and F constant outside a compact set.
   So S lies in the complete asymptotically flat slice {t = F(x)}, as the theorem in question requires.

   *Checks.* `checks/gah_symbolic.py` (identities for h); `checks/gah_minkowski.py` (a second, numerically constructed example); `checks/gah_slice_check.py` (H = |tr_SK| from (g,K) of an explicit slice alone, 69 points, relative error < 2·10^{-6}). The fresh-context reviewers confirmed (4.19), (4.20) independently
   (`reviews/lower_b_checks_ii/` c7, `reviews/recheck_fixes/` r2), tested the explicit choice above for two parameter sets (r3), and built numerically a complete slice t = F(x), F constant for |x| ≥ 9, that contains a C⁴ surface of the same kind (c3, c5). (These scripts use a former numbering: (4.15), (4.16) and Section 4.6, Remark 4.)

   *Where that paper's proof may fail for the example.* The boundary condition imposed there on the spinor changes discontinuously along {tr_SK = 0}. By the integral inequality (6) of that paper, ∫|∇ψ|² ≤ 4π(E−|P|), a solution ψ with ψ−ψ_∞ ∈ W^{1,2}_{-1} would be parallel in the example, hence zero where the two boundary conditions meet, hence zero everywhere,
   against ψ_∞ ≠ 0. So the spinor does not exist (a hand argument of the reviewer).

4. *What to expect in the open case (evidence, not a proof).* Suppose that X together with some filling of ∂X is a spacelike Cauchy surface of a globally hyperbolic spacetime that satisfies the null energy condition (so the spacetime contains a filling, and not only a development of X), that T̂ = ∂K_in is a closed surface bounding a compact achronal spacelike hypersurface K_in, that both outward null expansions of T̂ are ≤ 0
(for example an extremal surface at a neck), and that ∂X lies in the interior of the domain of dependence of K_in. Put E := X∩(J^+(K_in)∪J^-(K_in)), a bounded set. The boundary of E lies on the null hypersurfaces ∂J^±(K_in), whose generators start at T̂. By Raychaudhuri's equation their expansion stays ≤ 0, and for the outward normal of E in X this says
H + tr K ≤ 0 on ∂E∩∂J^+(K_in) and H − tr K ≤ 0 on ∂E∩∂J^-(K_in) (signs: `checks/check_null_cone_sign.py`). So H ≤ |tr K| on the smooth part of ∂E, the creases have the harmless sign because E is a union, and ∂X lies in the interior of E. After smoothing, Lemma 4.3(a) would give a closed generalized horizon that strictly encloses ∂X,
in *every* such slice X, however large K is. So, once this smoothing is carried out, no exterior that obeys rule (b), whatever its mass, has a development of this kind. The mass enters only through the assumption that such a neck T̂ exists, which is plausible if the mass is below the bound of Theorem 4.1. Theorem 3.1(B) alone does not make it plausible: the exteriors of Remark 6 satisfy (B) and obey rule (b), so by the argument above they have no development of this kind.
This argument, for data with such a development, is the reason why we expect the same limit √(μ²−|J|²) for rule (b) without restriction. We do not claim it: for general data the existence of T̂ is not known (a development may exist only for a very short time, and then it need not contain such a surface), so exteriors that obey rule (b) and have a mass below this value are not excluded.

5. *What holds for every exterior.* Let a > |b|, ε ∈ (0,1/4), and δ := 2C(ε/4,3)r⁵ with the constant of Theorem 4.1(ii). Let X ∈ 𝒳_r be *any* exterior with m(X) < (1−ε)V√(a²−|b|²)r³.
   We glue the ball B̄_r to X without changing X away from ∂X. For small r the DEC is strict on B̄_r, because a > |b|. Let s be the signed distance to S_r, s > 0 in X, and let t ∈ (0,δ/2) be small. We use the construction in the proof of (I1) in A.1; (I1) itself cannot be quoted for X, because it needs H > 0 for the outward normal. Replace ds by N ds in g and in K, where
   N = 1−e_1e^{−1/(s+t)} for −t < s ≤ 0 (in the ball), N = 1−e_2e^{−1/(t−s)} for 0 ≤ s < t (in X), and 0 < e_2 < e_1. (The choices are made in this order: t, depending on X; e_1, depending on t; e_2; at the end the scale of the mollification in (I2), which is applied inside {|s| < t}.)
   This does not change γ, P, ω on S_r, and the mean curvatures of S_r on the two sides become H_± = H_r/N(0±), so H_- > H_+. In the ball the changes are O(e_1), so the DEC stays strict if e_1 is small. In X we have N' > 0 and 1−N = (t−s)²N' ≤ t²N', so by (A.1) 16π(μ−|J|) increases by at least N'(2 min H−Ct²), and this is > 0 for 0 ≤ s < t if t is small (depending on X).
   So the DEC is strict near S_r on both sides, and (I2) gives a smooth data set with the DEC that agrees with (g,K) on B_{r−t} and with X at distance ≥ t from ∂X. Remove B_{r−δ}. The result X^♯ is an exterior of S_{r−δ} (X^♯ ∈ 𝒳_{r−δ}), and m(X^♯) = m(X).
   **For r < r_3(ε), X^♯ contains a closed generalized apparent horizon that strictly encloses S_{r−δ}.** (r_3(ε) depends only on ε and on (g,K) near p; only e_1, e_2, t and the scale of the mollification depend on X.) Otherwise X^♯ would obey rule (b). Its data are (g,K) at distance < δ/2 from S_{r−δ}, so X^♯ ∈ ℬ_{r−δ}(3,δ/2) for small r,
   and Theorem 4.1(ii) would give m(X) = m(X^♯) ≥ (1−ε/4)V√(a²−|b|²)(r−δ)³ ≥ (1−ε/2)V√(a²−|b|²)r³, a contradiction.
   *If X obeys rule (b), then every such horizon Σ meets the collar {|s| ≤ t} of S_r.* Otherwise each component of Σ lies in the shell {r−δ < |x| < r−t} or in X∖{s ≤ t}. The first is impossible: at a point of the component where |x| is maximal we would have H_Σ ≥ H_{S_{|x|}} > |tr_ΣK| (outward normal, r small). So Σ ⊂ X∖{s ≤ t}; there the data are those of X, and Σ separates ∂X from infinity in X, because every curve in X from ∂X to infinity can be continued through the shell to S_{r−δ}. This contradicts rule (b) for X.
   So an exterior that obeys rule (b) and has a mass below (1−ε)V√(a²−|b|²)r³ leads to the following situation: after the shell B_r∖B_{r−δ} has been added and the corner has been smoothed in an arbitrarily thin collar of S_r, there are horizons around B_{r−δ}, and all of them meet this collar. For rule (b) it remains to exclude this situation for exteriors of such a small mass. (Without the bound on the mass it does occur: the exteriors of Remark 6 with A_* = ½C_{ε/4}r⁴ lead to it, by the same argument, with the small surface of Remark 6 in place of Theorem 3.1.)

6. *A small enclosing area alone does not contradict rule (b).* The proofs of Theorem 4.1 use the small mass only once: Theorem 3.1 turns it into a closed surface of area ≤ C_εr⁴ (rescaled units) around ∂X. After that they use only this surface, rule (b) and the condition on the metric near ∂X. Without such a condition this is not enough:

   **Let a > |b| and ε ∈ (0,1/4). For every sufficiently small r and every A_* > 0 there is an exterior X' ∈ 𝒳_r that obeys rule (b), has the same E and P as the exterior X_{r,ε} of Theorem 2.1, and contains in int X' a closed surface of area < A_* (rescaled units) that separates ∂X' from infinity.**

   Take A_* = C_εr⁴. Then X' ∉ 𝒜_r(c) for r < r_1(ε,c) and X' ∉ ℬ_r(Λ,C(ε,Λ)r⁵) for r < r_2(ε,Λ), because in these classes the proof of Theorem 4.1 derives a violation of rule (b) from such a surface alone. So for r_n → 0 these exteriors obey rule (b), satisfy alternative (B) of Theorem 3.1 and have both properties (α), (β) of 4.1 (for (α) let c → ∞ slowly with n). They are not counterexamples to the expected limit, because in the original units m(X') = r³√(E_ε²−|P_ε|²) > V√(a²−|b|²)r³.
   But they show that in the open case the small mass has to be used a second time, not only through (B). (In Step 4 of the proof of Theorem 3.1 the small area is first found for a larger metric, ḡ = g_*+dF_J⊗dF_J, where F_J solves Jang's equation for the modified and filled-in data and g_* is the lift of their metric; (B) keeps only the area for g_X. We do not know how to use this.) They also show how different the two rules are for a single exterior: rule (b) holds, and the area of an enclosing surface, which is ≥ |∂X| under rule (a), is as small as we like.
   (A related mechanism is used in the solution of Physics Commons PC-11052 (Bo Chen, issue #2882): there K = 0, a thin protrusion of a specially shaped boundary sphere reaches beyond a neck, and no minimal sphere separates the boundary from infinity. Here the boundary is S_r itself, the cap S_1∩Z̄ of the boundary plays the role of the protrusion, and the small area comes from the folding.) Exteriors that obey rule (b) and have arbitrarily small enclosing spheres are also given in the accepted submission #15207 on this problem (T. Chen, Theorem 4: smooth graphs in Minkowski space over the round unit sphere). The statement above is for general data with a > |b|, and its proof does not use arXiv:0910.5042. (Added in the preparation of this submission; the run did not see #15207.)

   *Construction.* Rescaled units, y = (y',y_3) with y' ∈ R², s = |y|. Let (g̃,K̃) on 𝔼 = {s ≥ 1} be the data of X_{r,ε}; they have the strict DEC, and g̃ = δ+O(r²), K̃ = O(r) for s ≤ 2. Let 0 < ρ ≤ 1/4, h := ρ²/4, Ω := {1 < s < 1+h} and Z := {y ∈ 𝔼 : y_3 > 0, |y'| < ρ}. X' will be a slice that differs from X_{r,ε} only over a compact subset of Ω∖Z̄, where it is folded in the time direction. All conditions on r below depend only on ε and on (g,K) near p, not on ρ, η, n or A_*; this is why A_* = C_εr⁴ is allowed above.

   (i) *A development of Ω with the DEC.* Let 𝐠 = −dt²+g_t on Ω̄×[−τ,τ], with g_0 = g̃ and ∂_tg_t = 2K̃ at t = 0. Then the slice t = 0 has the data (g̃,K̃), so at t = 0 the Einstein tensor has G_tt = 8πμ̃, G_ti = ±8πJ̃_i (the sign depends on conventions and plays no role) and G_ij = ½(g̈_ij−(tr g̈)g̃_ij)+(terms that depend only on g̃ and K̃). The map k ↦ k−(tr k)g̃ is invertible, so we can choose g̈ such that G_ij = 8πJ̃_iJ̃_j/μ̃ at t = 0.
   Then G = (8π/μ̃)w⊗w at t = 0, with the covector w = μ̃dt±J̃, which is timelike because |J̃| < μ̃. So for every future causal vector v ≠ 0 the vector dual to −G(v,·) is future timelike at t = 0. This is an open condition, and it is enough to consider a compact set of vectors v. Hence 𝐠 satisfies the DEC if τ is small, and every spacelike hypersurface in Ω̄×[−τ,τ] satisfies μ ≥ |J|.

   (ii) *Folding.* Fix s_0 ∈ (1,1+h), let γ_t be the metric that g_t induces on S_{s_0}, γ := γ_0, U := S_{s_0}∖Z̄, and let η ∈ (0,1). Choose finitely many disjoint closed coordinate squares Q_j ⊂ U that cover U up to area η and are so small that (1+η)^{-1}|·|_j ≤ |·|_γ ≤ (1+η)|·|_j for covectors on Q_j, with a norm |·|_j that is constant in the coordinates of Q_j; linear functions ℓ_j of these coordinates with |dℓ_j|_j = (1+η)^{-2};
   functions β_j ∈ C_c^∞(int Q_j;[0,1]) with β_j = 1 on Q_j up to sets of total area ≤ η; and a smooth 1-periodic function T on R with |T'| ≤ 1, and |T'| = 1 outside a set of measure ≤ η in each period. Put u_n := n^{-1}Σ_jβ_jT(nℓ_j).
   Then |u_n| ≤ C/n and |du_n|_γ ≤ (1+η)^{-1}+C/n; and for large n we have |du_n|_γ ≥ (1+η)^{-3} on U outside a set of area ≤ C_1η, where C_1 does not depend on η. Let d be the signed g̃-distance to S_{s_0}, π the nearest point projection to S_{s_0}, β ∈ C_c^∞((−1,1);[0,1]) with β(0) = 1, and f := β(d/ϰ)·(u_n∘π).
   As |d(u_n∘π)| ≤ (1+Cϰ)|du_n|_γ∘π, we can choose first ϰ small and then n large such that supp f is a compact subset of Ω∖Z̄, |f| < τ, and |df|_{g_t} < 1 for |t| ≤ sup|f|. So the graph {t = f(y)} over Ω is spacelike. Let X' be X_{r,ε} with Ω replaced by this graph. X' is smooth, satisfies the DEC by (i), and agrees with X_{r,ε} outside a compact subset of Ω. So X' ∈ 𝒳_r, with the same E and P.
   The closed surface S' := {t = f(y), s = s_0} separates ∂X' from infinity. Its metric is γ_f−df⊗df, so its area element is (1−|df|²)^{1/2} times that of γ_f (norm of γ_f), and for n → ∞

      |S'| ≤ |S_{s_0}∩Z̄| + C_1η + |U|(1−(1+η)^{-6})^{1/2} + o(1) ≤ 4ρ² + C_2√η + o(1).

   (The cap S_{s_0}∩Z̄ has area ≤ 2πρ²/(1+√(1−ρ²)) < 3.3ρ² in flat space, so ≤ 4ρ² for g̃ if r is small, uniformly in ρ and s_0.) So |S'| < A_* if ρ, η are small and n is large.

   (iii) *X' obeys rule (b).* We use y as coordinates on X'. Let Σ ⊂ int X' be a closed surface that separates ∂X' from infinity, with H_Σ² = (tr_ΣK)². At a point of Σ where s is maximal we have s < 1+h: otherwise the data near this point are those of X_{r,ε}, and H_Σ > |tr_ΣK| there by Step 4 in Section 2. So Σ ⊂ Ω. The half-line {y' = 0, y_3 ≥ 1} joins ∂X' to infinity, so it meets Σ, at a point with y_3 > 1.
   Let φ(y) := y_3+|y'|²/8 and Σ' := {y ∈ Σ : y_3 > 0, |y'| ≤ ρ}. Σ' is compact, because y_3² > 1−ρ² on Σ', and max_{Σ'}φ > 1 because Σ meets the half-line. If y ∈ Σ' and |y'| = ρ, then φ(y) < √((1+h)²−ρ²)+ρ²/8 < 1, because (1+h)²−ρ² = 1−ρ²/2+ρ⁴/16 < (1−ρ²/8)². So φ attains its maximum over Σ' at a point z ∈ Z.
   Near z the data of X' are g̃ and K̃, and Σ lies in {φ ≤ φ(z)} and touches the level surface of φ at z. With the normal ∇φ/|∇φ| the level surfaces of φ have mean curvature > 0.49 in flat space for |y'| ≤ 1/4, hence > 2/5 for g̃ if r is small. So H_Σ(z) > 2/5 for this normal, whereas |tr_ΣK̃(z)| ≤ Cr. For small r this contradicts H_Σ² = (tr_ΣK)². ∎

   *Checks.* `checks/check_folded_slice.py`: the formula for G_ij and the DEC in (i) on random jets, |du_n| < 1 and the area in (ii) for a curved metric, explicit folds in Minkowski space (the flat analogue of X'), the numbers in (iii). The reviewer's scripts `reviews/remark6_checks/` test in addition G_ti, the DEC of folded graphs from the constraints themselves, the lower bound (1+η)^{-3}, and the cap and the folds together in a curved metric.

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
