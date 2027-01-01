## F. Rings with an inner disc, in particular rings in global AdS5: what a smooth horizon forces (all λ)

Theorem C fixes the Taylor expansion at the horizon only for homogeneous near-horizon geometries and non-exceptional parameters. For a ring in global AdS5 one can use more: the two poles of the S² are the end points of two very
different axes. The inner one closes off at the centre of the ring, the outer one runs to infinity. A smooth horizon with a reflection-symmetric near-horizon geometry can see this difference only through a transverse mode that is *odd* under the reflection and has an *integer* exponent.
This gives a nonexistence statement for smooth rings in global AdS5, for every λ, that does not assume analyticity.

Theory, Λ<0, λ∈ℝ, l=|Λ| as in part D.

### F.1 Definitions and statement

Let 𝒢=ℝ×U(1)² act by isometries that preserve F; ξ generates ℝ, ∂₁ and ∂₂ are 2π-periodic generators of U(1)², and 𝔞:=span(ξ,∂₁,∂₂). Let (M,g,F) be a solution of the field equations, M connected, with boundary ℋ.

 (R1) ℋ is a degenerate Killing horizon of ξ with sections S¹×S²; g and F are C^∞ up to and including ℋ. The generator that vanishes at the two poles of the S² is called ∂₁; ∂₂ has no zeros on ℋ.
 (R2) At every point of M∖ℋ the algebra 𝔞 contains a timelike vector.
 (R3) Let 𝒜₋, 𝒜₊ be the components of the zero set of ∂₁ in M that start at the two poles. (They are 3-dimensional, totally geodesic, and carry the action of ξ and ∂₂.) Let c_± be the geodesic in 𝒜_± that starts at a point of 𝒜_±∖ℋ close to ℋ, orthogonally to the orbit through this point, and leads away from ℋ (it stays orthogonal to ξ and ∂₂, see F.3).
      After a *finite* proper distance c₋ reaches a point where ∂₂ vanishes (the centre of the disc inside the ring). c₊ has infinite length, and ξ, ∂₂ are linearly independent along it (the outer axis).

**Definition.** A *regular extremal ring* is a solution with (R1) and (R3).

(R3) describes a ring in a space of topology ℝ⁴∖(S¹×B³), e.g. a ring in global AdS5: ∂₁ rotates a plane 𝔼₁⊂ℝ⁴=𝔼₁×𝔼₂, ∂₂ rotates 𝔼₂, the ring is a tube around a circle in 𝔼₂, and the zero set of ∂₁ is 𝔼₂ minus this tube: a disc and an exterior. No assumption on the asymptotics is made beyond (R3).
For such a space (R3) follows if the orbits of span(ξ,∂₂) on the two axes are timelike outside ℋ, in particular from (R2), and if infinity is at infinite distance: then the orbit space of 𝒜₊ is a line on which both ends, ℋ and infinity, are at infinite distance, the orbit space of 𝒜₋ is a half-line that ends at the centre, and c_± runs through them (details: Lemma F7).
(R2) holds in the domain of outer communication of asymptotically flat (or Kaluza–Klein asymptotically flat) black holes under regularity conditions and the orthogonal integrability condition for the Killing fields (Chruściel, arXiv:0812.3424: "Span{K₍₀₎,…,K₍ₛ₎} is timelike throughout the domain of outer communications"). For AdS asymptotics we know of no reference. In F.6 we prove (R2) for every domain of outer communication
with the usual causal and topological properties ((T1)–(T3) there), and we prove that *every smooth extremal black ring in global AdS5 (definition in F.6) satisfies (R1), (R2) and (R3)*. For other asymptotics (R3) is an assumption.

**Near-horizon modes.** Let N be the near-horizon geometry; by D.1 it has the form (D1). Let H̃=ℝ×S² be the covering of H=S¹×S² on which φ²∈ℝ is unwrapped. (All fields are invariant under ∂₁,∂₂, so one can work on H̃; the way in which φ¹,φ² are identified plays no role.) In Gaussian null coordinates
g_N=2dv(dr+r h_adx^a+½r²𝖥dv)+γ_{ab}dx^adx^b. For n≥1 let 𝒦_n(N) be the space of all pairs (g^{[n]},A^{[n]}) of the form (C6), with coefficients that are smooth on H̃ and invariant under ∂₁,∂₂, which solve the field equations linearised about N. The *gauge modes* are the elements 𝖦(f)∈𝒦₁(N), f=f₀+cφ², f₀∈C^∞(S²) invariant under ∂₁, c∈ℝ: the
first-order change of the data if the cross-section {v=0} is replaced by {v=f}. (A term proportional to φ¹ is not smooth at the poles. For n≥2 there are no gauge modes: once the section is fixed, Gaussian null coordinates and A_r=0 leave no freedom.)

**Reflections.** A *reflection* of N is an involution 𝓡 of H̃ that exchanges the two poles, acts linearly on (φ¹,φ²), and for which R̂=id_{(v,r)}×𝓡 satisfies R̂*g_N=g_N, R̂*F_N=𝗌F_N. Here 𝗌=±1 is a sign for which (g,F)↦(R̂*g,𝗌R̂*F) maps solutions to solutions: 𝗌=+1 if 𝓡 preserves the orientation, 𝗌=−1 if it reverses it; for λ=0 both signs are allowed.
(Reason: d⋆F=const·λ F∧F, and R̂*⋆=±⋆R̂*.) As 𝓡 exchanges the zeros of ∂₁, 𝓡_*∂₁=±∂₁, hence φ²∘𝓡=±φ² (no φ¹-term). 𝓡 acts on 𝒦_n(N) as an involution, X↦(R̂*g^{[n]},𝗌R̂*A^{[n]}), and 𝖦(f)↦𝖦(f∘𝓡); let 𝒦_n^−(N) be the odd part.

**Theorem F.** Let Λ<0, λ∈ℝ.

 1. *Let (M,g,F) be a regular extremal ring with near-horizon geometry N. (a) For some n≥1 there is a mode in 𝒦_n(N) that is not a gauge mode. (b) If 𝓡 is a reflection of N, then for some n≥1 there is an odd mode in 𝒦_n^−(N) that is not a gauge mode.* (If N has several reflections, (b) holds for each of them.)
 2. *Let (M,g,F) satisfy (R1) and (R2). If for all n≥1 all elements of 𝒦_n(N) are gauge modes, then (M,g,F) has no asymptotically locally AdS5 end (whatever the conformal boundary; the conformal metric ϱ²g is assumed to be of class C³ up to the boundary).*

**Corollary F1 (homogeneous horizons).** Let N be one of the homogeneous near-horizon geometries of C.1.

 (I) *Type I (BTZ×S², any λ). If N belongs to a regular extremal ring, then at least one of the following is true: (a) (P1), (P2) or (P3) holds for some n≥1 and some **odd** ℓ; (b) (CS) holds for some n≥1 and some **odd** ℓ, and at the same value of h also [(CS) for some n′≥1 and some **even** ℓ′≥2, or (CS0) for some n′≥1].*
 (II) *Type II (λ²<3/4). If N belongs to a regular extremal ring, then for some n≥1 and some **odd** ℓ one of the conditions (C4) holds (λ=0), resp. χ_{n,ℓ}(w;μ)=0 with the polynomials of Lemma F5 (λ≠0).*
 (III) *Let N be of type I (any λ), or of type II with λ≠0. If N belongs to a solution with (R1), (R2) and an asymptotically locally AdS5 end, then h∈𝓗_λ, i.e. one of the conditions (C3), (CS0) of C.2 holds (type I), resp. χ_{n,ℓ}(w;μ)=0 for some n≥1, ℓ≥1 (type II).*

*Hence for every λ and for all but countably many values of 𝓑²/|Λ|, a homogeneous near-horizon geometry does not occur in any regular extremal ring, in particular not in any smooth extremal black ring in global AdS5 (definition and proof in F.6). Minimal gauged supergravity (|λ|=1) is included; there only type I exists.*

The exceptional values are countable; for type I, and for type II with λ=0, they are dense (already (P1), resp. (D1) of (C4), with odd ℓ gives a dense set). In a family of extremal rings in global AdS5 with the near-horizon geometry BTZ×S² a C^∞ horizon is possible only for countably many values of 𝓑²/|Λ|. The alternative (b) in (I) is a double coincidence: for λ²=1 and λ²=1/4 it does not occur for n,n′,ℓ,ℓ′≤1500; for λ=0 it occurs for
infinitely many values of H (K.7), but with n,n′,ℓ,ℓ′≤40 only at H=2 and H=3/2 (`code/thmF_double_cs.py`). For λ=0, type II, statement (III) is false: Theorem A. For Λ=0 the argument gives nothing, as it must, because smooth extremal rings exist there: at Λ=0 (P1) reads n(n−1)=ℓ(ℓ+1), which holds for n=ℓ+1.

### F.2 Uniqueness at a degenerate horizon (no analyticity)

**Proposition F2.** Let (g₁,F₁), (g₂,F₂) be two solutions (same Λ, λ and orientation) on {0≤r<r₀}×ℝ_v×H̃, both in Gaussian null form in the *same* coordinates, C^∞ up to r=0, invariant under ∂_v,∂₁,∂₂, with the same near-horizon geometry (D1). If all r-derivatives of (g₁,F₁) and (g₂,F₂) at r=0 agree, then (g₁,F₁)=(g₂,F₂) for 0≤r<r₁ with some r₁>0.

In (D1) one has C²>0. Indeed for every constant k the vρ-component of the Einstein equation reads (QΓ'/Γ)'=−2C²+2lΓ+|k|²/Γ+(8/3)Φ²/Γ+(4/3)Qγ^{ij}a_i'a_j' (cf. (D6), (D9)); all terms are smooth on S², and integration over [x₋,x₊] gives 2C²(x₊−x₋)=2l∫Γ+(non-negative terms)>0.

*Step 0: frame.* Use e₀=r^{-1}∂_v, e₁=r∂_r, e₂=∂₂ and vector fields tangent to S² in H̃=ℝ×S². The only non-zero bracket that involves e₀,e₁,e₂ is [e₀,e₁]=e₀. In this frame the components of g_i are 𝗀₀₁=1, 𝗀₀₀=𝖥, 𝗀₀ₐ=h_a, 𝗀_{ab}=γ_{ab}, 𝗀₁₁=𝗀₁ₐ=0: smooth functions on [0,r₀)×S². The same holds for the components of F_i
(F(e₀,e₁)=−∂_r(A_v), F(e₀,e_a)=−r^{-1}∂_aA_v, A_v=O(r)), for 𝗀^{-1}, for the connection coefficients (which are algebraic in 𝗀^{-1},𝗀,D𝗀,X𝗀, with D:=r∂_r and X a derivative along S²), hence for the curvature and for all covariant derivatives. At r=0 all these functions are those of N, for which they do not depend on r. Using TS²⊂S²×ℝ³ (equivariantly) we regard an invariant tensor field as a function on
(0,r₀)×S² with values in a fixed finite-dimensional complex space V with a U(1)-invariant inner product, taking values in the subbundle E⊂S²×V of tensors tangent to S²; it is equivariant under the rotations generated by ∂₁, which act linearly on V. Lower-order operators on E are extended to V-valued functions with the orthogonal projection V→E.
"Smooth", "bounded", "O(·)" refer to such functions; ∂ stands for D and X. C denotes constants that depend only on the two solutions.

*Step 1: a closed system.* Put U:=(F,∇F,Riem). From dF=0, the Maxwell equation, the Bianchi identities, Ric=Λg+2(F·F−gF²/6) and commuting derivatives,

    □F = Riem∗F + λε∗F∗∇F ,      □∇F = ∇Riem∗F + Riem∗∇F + λε∗(F∗∇∇F+∇F∗∇F) ,
    □Riem = Riem∗Riem + ∇∇Ric-terms = Riem∗Riem + Λ Riem + F∗F∗Riem + F∗∇∇F + ∇F∗∇F .                                                              (F1)

So □U=𝒬(U,∇U), where 𝒬 is a polynomial (with coefficients built from g, g^{-1}, ε) that is of first degree in ∇U.

*Step 2: the difference.* Let W:=U₁−U₂ and y:=𝗀₁−𝗀₂ (components in the common frame). By assumption both vanish at r=0 together with all derivatives ("flat"). Subtracting the two systems (F1),

    □_{g₁}W = 𝖫(W,∂W) + O(|y|+|∂y|+|∂²y|),                                                                                                      (F2)

where 𝖫 is linear in (W,∂W) with coefficients that are smooth on [0,r₀)×S²; at r=0 these are computed from N. (∂²y enters through (□_{g₁}−□_{g₂})U₂, which contains derivatives of the connection.)

*Step 3: coordinates in which the principal part does not depend on r.* On functions that are invariant under ξ,∂₂ the principal part of □_{g₁} is given by a smooth symmetric tensor q₃^{-1} on (0,r₀)×S² (the restriction of g₁^{-1}). It need not be definite: if k has a ∂₁-component there can be an ergoregion near the horizon. On functions that are also invariant
under ∂₁, g₁^{-1} defines for small r a Riemannian metric q (because C²>0) on the strip (0,r₀)×(x₋,x₊), which extends smoothly to the doubled strip obtained by reflection at each axis. For N, by (D1),

    q_N = Γ( dρ²/(C²ρ²) + dx²/Q ) = (Γ/b²)( ds_N²+dθ_N² ),    ρ=r/Γ(x),   s_N=(b/C) ln ρ,   θ_N=b∫_{x₋}^x Q^{-1/2},   b:=π/∫_{x₋}^{x₊}Q^{-1/2},            (F3)

(ρ is the coordinate called r in (D1); r is affine.) So N gives the strip 𝕊=ℝ×(0,π) with a conformally flat metric. For g₁, the metric b²q/Γ differs from ds_N²+dθ_N² by O(r)=O(e^{εs_N}), ε=C/b, with all derivatives. *Claim:* near s_N=−∞ there are isothermal coordinates (s,θ) for q, smooth on the doubled strip (s even, θ odd at θ_N=0, and similarly at π), with θ=0,π on the two axes and
(s,θ)=(s_N,θ_N)+O(e^{ε₁s_N}) with all derivatives, for some ε₁>0. *Proof:* cut off the perturbation for s_N>s₀, s₀≪0, so that it is small on the whole strip 𝕊, and solve the Laplace equation for θ=θ_N+η, η=0 on ∂𝕊. This is div(𝖺∇η)=div 𝖿 with 𝖺=1+O(e^{εs_N}) a small perturbation of 1, 𝖿=O(e^{εs_N}) supported in s_N<s₀. For 0<ε₁<min(ε,1) the
form of the operator conjugated with e^{ε₁s_N} is coercive on H¹₀(𝕊), since ∫|∂_θη|²≥∫|η|². So there is a solution with e^{−ε₁s_N}η∈H¹₀(𝕊), and elliptic estimates on squares of size 1 up to the boundary give the bounds on all derivatives. s is minus the conjugate harmonic function (plus a constant); reflection gives the smoothness at the axes. ∎

Take (s,θ,φ¹) as coordinates on the half cylinder 𝒞=(−∞,s₁)×S², with the unit round metric on S², and q=e^{2ω}(ds²+dθ²). The symmetric tensor Σ:=e^{2ω}q₃^{-1}−(∂_s²+g_{S²}^{-1}) is smooth on 𝒞, bounded with all derivatives, and Σ(ds,ds)=Σ(ds,dθ)=Σ(dθ,dθ)=0. Hence Σ vanishes at the poles and Σ=∂_{φ¹}⊙Z with a bounded vector field Z. On an equivariant function W, ∂_{φ¹}W is a constant matrix times W; so Σ^{ij}∂_i∂_jW is an expression of
first order in W with bounded coefficients. (So U(1)-equivariance is used here to get an elliptic operator, and once more in Lemma F3.) Moreover Σ−Σ_N=O(e^{ε₁s}) with all derivatives, it vanishes at the poles, so Z−Z_N=O(e^{ε₁s}); the same error O(e^{ε₁s}) results in the other first-order coefficients when they are replaced by those of N and θ_N by θ in their arguments. Together with (F2) this gives

    P₀W = O(e^{ε₁s})(|W|+|∂W|) + O(1)(|y|+|∂y|+|∂²y|),        P₀ := ∂_s²+Δ_{S²}+B₁∂_s+𝒟,                                                       (F4)

where B₁ is a bounded matrix function on S² and 𝒟 an operator of first order on S² with bounded coefficients; both are computed from N, do not depend on s, and commute with the action of U(1).

*Step 4: y is controlled by W.* For g=2dvdr+g_{ij}dz^idz^j (z^i=(v,x^a), all g_{ij} depending on r) the vector ∂_r is geodesic and g(∂_r,·)=dv is closed; this gives the exact identity (`code/thmF_riccati.py`)

    ∂_r²g_{ij} = ½ ∂_rg_{ik} g^{kl} ∂_rg_{lj} − 2R(∂_i,∂_r,∂_j,∂_r),        (g^{kl}): the ij-block of the inverse of the full 5-metric (g^{vv}=g^{va}=0, g^{ab}=γ^{ab}).      (F5)

In the frame, with weights w=2,1,0 for the components 00, 0a, ab: (D+w)(D+w−1)y = −2W + O(|y|+|Dy|), where on the right side the corresponding components of W are meant. Let ‖·‖_τ be the norm of L²({r<r₂}, e^{−2τs}ds dω). Since ∂s/∂ln r≥c₀>0 at fixed x, integration by parts along the lines x=const gives for flat functions u

    τ c₀‖u‖_τ ≤ 2‖Du‖_τ        (τ large; the boundary term at r₂ has the good sign),                                                              (F6)

so ‖Dy‖_τ≤(C/τ)‖W‖_τ, ‖y‖_τ≤(C/τ²)‖W‖_τ. Differentiating the equation for y along S² (which commutes with D) once and twice we get

    Σ_{k≤2}‖∂^ky‖_τ ≤ C‖W‖_τ + (C/τ)‖∂W‖_τ + (C/τ²)‖∂²W‖_τ.                                                                                    (F7)

*Step 5: resolvent estimate.* Let 𝓗 be the space of U(1)-equivariant functions in L²(S²;V) and P(n):=n²+Δ_{S²}+nB₁+𝒟 on 𝓗, n∈ℂ.

**Lemma F3.** There are constants C, j₀ and numbers τ_j∈[j,j+1], j=j₀,j₀+1,…, such that for Re n=τ_j and u∈𝓗∩H²

    |n|‖u‖+‖∇u‖ ≤ C‖P(n)u‖,         |n|²‖u‖+|n|‖∇u‖+‖∇²u‖ ≤ Cτ_j‖P(n)u‖ .                                                                               (F8)

*Proof.* Let b₀ bound the coefficients: ‖(nB₁+𝒟)u‖≤b₀(|n|‖u‖+‖∇u‖+‖u‖). Let Y=(−Δ_{S²}+¼)^{1/2}, with eigenvalues ℓ+½. On 𝓗 each eigenvalue has multiplicity ≤dim V. For n=τ+iη, τ≥1, and κ=ℓ+½: |n²−κ²|=|n−κ||n+κ| and |n+κ|≥½(|n|+κ), so

    (|n|+κ)|n²−κ²|^{-1} ≤ 2/max(|η|,|τ−κ|).                                                                                                      (F9)

The constants are chosen in the order: b₀; η₀; R:=2η₀+1; Y₀; then M, c, m₁, δ; finally j₀≥4R+Y₀+1. None of them depends on j.
(i) *|η|≥η₀, η₀ large:* by (F9) the terms nB₁+𝒟+¼ are a small perturbation of n²−Y², so P(n) is invertible and |n|‖u‖+‖∇u‖≤(C/|η|)‖P(n)u‖. Then |n|²‖u‖≤C(τ+|η|)|η|^{-1}‖P(n)u‖≤Cτ‖P(n)u‖, ‖∇²u‖ is bounded by the equation, and |n|‖∇u‖≤|n|²‖u‖+‖Δu‖.
(ii) *|η|≤η₀.* Fix j, put n₀:=j+½+iη₀ and consider |n−n₀|≤4R. Let 𝓗₁ be the span of the harmonics with |κ−j|≤Y₀ and 𝓗₂ its complement; dim𝓗₁≤(2Y₀+1)dim V. If Y₀ is large enough (depending on η₀,b₀ only), then by (F9) the block P₂₂(n) is invertible with |n|‖P₂₂^{-1}g‖+‖∇P₂₂^{-1}g‖≤C‖g‖, and P₂₁, P₁₂P₂₂^{-1} are bounded by Cj and C. So P(n) is
invertible if and only if the finite matrix 𝖤(n):=P₁₁−P₁₂P₂₂^{-1}P₂₁ is, and 𝖤(n)^{-1} is the 11-block of P(n)^{-1}. The function 𝖿(n):=det(𝖤(n)/j) is holomorphic, |𝖿|≤M for |n−n₀|≤4R, and |𝖿(n₀)|≥c>0 because ‖P(n₀)^{-1}‖≤C/j by (i). By Jensen's formula 𝖿 has at most m₁=log₂(M/c) zeros z_i, counted with multiplicity, in |n−n₀|≤2R; let m be their number. 𝖿̃:=𝖿/∏(n−z_i) has no zeros there,
|𝖿̃|≤M(2R)^{-m} in |n−n₀|≤4R (maximum principle) and |𝖿̃(n₀)|≥c(2R)^{-m}, so Harnack's inequality for log(M(2R)^{-m}/|𝖿̃|)≥0 gives |𝖿̃|≥M(2R)^{-m}(c/M)³ for |n−n₀|≤R. So |𝖿(n)|≥c(δ)>0 at all points with |n−n₀|≤R whose distance from all z_i is ≥δ. With δ=1/(4m₁+4) the real parts of these
excluded discs do not cover [j,j+1]; choose τ_j outside. On the segment Re n=τ_j, |η|≤η₀, the lower bound for |det(𝖤/j)| and the upper bound for the entries of 𝖤/j give ‖𝖤(n)^{-1}‖≤C/j (adjugate matrix), and the block formula for P(n)^{-1} gives |n|‖u‖+‖∇u‖≤C‖P(n)u‖. The second estimate follows as in (i). ∎

*Step 6: conclusion.* Let w be a smooth equivariant function on 𝒞, flat at s=−∞ and zero near s=s₁. The Laplace transform ŵ(n)=∫e^{−ns}w ds, Re n=τ_j, satisfies (P₀w)^=P(n)ŵ. With Plancherel's theorem Lemma F3 gives

    τ_j‖e^{−τ_js}w‖+‖e^{−τ_js}∂w‖ ≤ C‖e^{−τ_js}P₀w‖,       ‖e^{−τ_js}∂²w‖ ≤ Cτ_j‖e^{−τ_js}P₀w‖      (norms of L²(𝒞)).                            (F10)

Let χ=χ(r) be a cut-off, χ=1 for r<r₂/2, χ=0 for r>r₂, and w=χW. The constants C in (F4), (F7), (F10) do not depend on τ and not on r₂∈(0,r₂⁰]. Let s_*:=min{s: r≥r₂/2}. All terms that come from r₂/2<r<r₂ are bounded by C_We^{−τs_*}, where C_W may depend on W, y and r₂ but not on τ. Put 𝒳:=‖e^{−τs}P₀(χW)‖, τ=τ_j. By (F4), (F7), (F10)

    𝒳 ≤ C sup_{r<r₂}e^{ε₁s}·𝒳 + C( 1/τ + (1/τ)·1 + (1/τ²)·τ )𝒳 + C_We^{−τs_*} .

(The three terms in the bracket are the contributions of ‖W‖, (1/τ)‖∂W‖ and (1/τ²)‖∂²W‖ in (F7); the loss of one power of τ in the second line of (F10) is compensated by the gain of two powers in (F7).) Choose r₂ small and then j large: 𝒳≤2C_We^{−τs_*}, hence τ‖e^{−τs}χW‖≤Ce^{−τs_*}. For j→∞ this gives W=0 for s<s_*, then y=0 there by (F7), i.e. g₁=g₂ and F₁=F₂. ∎

**Consequence for part C.** *In Theorem C the word "analytic" in the last sentence can be replaced by "C^∞": for non-exceptional parameters a neighbourhood of the horizon is isometric to one of the exact solutions listed there.* (Apply Proposition F2 to the given solution and the exact one, for r≥0, and if the solution is given on both sides of the horizon also for r≤0, through (v,r)→(−v,−r).)
With Lemma F4 below, Corollaries C2 and C4 hold for solutions that satisfy (R1) and (R2), without assuming analyticity.

### F.3 Proof of Theorem F

**Lemma F4 (analyticity in the exterior).** Let p∈M∖ℋ be a point at which 𝔞 contains a timelike vector. Then a neighbourhood of p (the set of all such points) has a real-analytic atlas in which g, F and the Killing fields in 𝔞 are analytic.
*Proof.* This is the theorem of Müller zum Hagen (vacuum; Proc. Camb. Phil. Soc. 68 (1970) 199, as quoted by Tod) and Tod (arXiv:0704.2508, Einstein–Maxwell) in four dimensions; the proof carries over. Let K∈𝔞 be timelike at p. On K-invariant functions the wave operator is elliptic, so near p there are K-invariant harmonic functions y¹,…,y⁴ and a harmonic function t with K(t)=1 that form a chart. There is a potential
A=a dt+B with K-invariant components (da=−ι_KF; F−da∧dt is closed and annihilated by K), and by adding dχ, χ=χ(y), ∇·A=0. Then the field equations are a second-order system for (g_{ab},A_a)(y) that is analytic in all arguments; its principal part is g^{ij}(y)∂_i∂_j on each component, (g^{ij}) positive definite, so it is elliptic. By Morrey's theorem (quoted in arXiv:0704.2508 as Theorem 1.1)
the solution is analytic. Killing fields of an analytic metric are analytic. If K′∈𝔞 is another field that is timelike at p (or the same field with other harmonic functions), its harmonic functions f with K′f=const solve □f+βK′K′f=0, which is elliptic near p for β large enough, so the charts are analytically compatible. ∎

*Proof of part 1 (b).*

(i) *Parity of the Taylor coefficients.* As in part C choose a U(1)²-invariant section, lift everything to H̃, and let X^{(n)}=(g^{[n]},A^{[n]}), n≥1, be the Taylor coefficients (C6). R̂ maps the solution to another solution (R̂*g,𝗌R̂*F) in Gaussian null form with the same near-horizon geometry; its coefficients are 𝓡X^{(n)}. Put D^{(n)}:=X^{(n)}−𝓡X^{(n)}, so 𝓡D^{(n)}=−D^{(n)}. Suppose, contrary to the claim, that
𝒦_n^−(N) contains only gauge modes for every n. By (C7) D^{(1)}∈𝒦₁^−(N), so D^{(1)}=𝖦(f), and since D^{(1)}=½(D^{(1)}−𝓡D^{(1)}) we may take f odd, f∘𝓡=−f. Replace the section by {v=−½f}. If f contains a term cφ², this section is only defined on the covering, and the Killing fields tangent to it are ∂₁ and ∂₂′:=∂₂−½cξ instead of ∂₁ and ∂₂; this
does no harm, because all fields are invariant under 𝔞. The near-horizon data do not change. In the new Gaussian null coordinates (v′,r′,x,φ) the first-order coefficients are X^{(1)}−½𝖦(f), so the new D^{(1)} is 𝖦(f)−½𝖦(f)+½𝖦(f∘𝓡)=0. If now D^{(k)}=0 for all k<n, n≥2, then (C7) for X and for 𝓡X have the same right-hand side, so D^{(n)}∈𝒦_n^−(N), and there are no gauge modes for n≥2: D^{(n)}=0. By induction all Taylor coefficients are even.

(ii) *A local isometry.* By Proposition F2, applied to (g,F) and (R̂*g,𝗌R̂*F) in the coordinates of (i), the two solutions coincide for 0≤r′<δ. So ρ̂:(v′,r′,x,φ)↦(v′,r′,𝓡(x,φ)) is an isometry of (the covering of) a neighbourhood of ℋ. It exchanges the two poles, i.e. it maps the part of 𝒜₋ near ℋ to the part of 𝒜₊ near ℋ, and ρ̂_*ξ=ξ, ρ̂_*∂₂′=±∂₂′+(multiple of ∂₁).
Hence there is a constant b such that on 𝒜₊, where ∂₁=0, ρ̂_*∂₂=±∂₂+bξ=:∂̃₂.

(iii) *The curves c_±.* 𝒜_± is totally geodesic and closed (fixed points of the isometries generated by ∂₁), so c_± is a geodesic of M and stays in 𝒜_±. Near ℋ the orbits in the 3-dimensional manifold 𝒜_± are timelike surfaces, because C²>0; so ċ_± is spacelike.
Along a geodesic g(ċ,K) is constant for every Killing field K, and at the starting point it is zero for K=ξ,∂₂. So all along c_± the fields ξ and ∂₂ lie in the orthogonal complement of ċ_± in T𝒜_±, which is a 2-plane of signature (−,+). Let G₋ be the symmetric 2×2 matrix of the scalar products of (ξ,∂₂) along c₋ and G₊ that of (ξ,∂̃₂) along c₊, and 𝒩_±:=−det G_± (𝒩₊ does not change if ∂̃₂ is replaced by ∂₂). Then

    𝒩_±>0 where ξ, ∂₂ are linearly independent, and 𝒩_±=0 where they are linearly dependent.                                                      (F11)

(iv) *Contradiction.* Parametrise c_± by proper distance σ, which grows away from ℋ and →−∞ at ℋ (the horizon is degenerate). As ρ̂ maps orbits to orbits and geodesics to geodesics, it maps c₋ to c₊ (up to the choice of the starting point, which plays no role), and after a shift of σ G₊=G₋ near σ=−∞. By (R3) and (F11) 𝒩₊>0 for all σ∈ℝ, and there is a smallest σ₋<∞ with 𝒩₋(σ₋)=0.
Where 𝒩_±>0 the plane span(ξ,∂₂) contains a timelike vector, so by Lemma F4 G₊ is real-analytic on ℝ and G₋ on (−∞,σ₋). So G₊=G₋ on (−∞,σ₋), and by continuity 𝒩₊(σ₋)=𝒩₋(σ₋)=0: a contradiction. ∎

*Proof of part 1 (a).* (Only (R1) and the statement about c₋ in (R3) are used.) Suppose that all elements of all 𝒦_n(N) are gauge modes. By step (i) of the proof of part 2 below, which uses only (R1), (the covering of) a neighbourhood of ℋ is isometric to a neighbourhood of r=0 in N, and ξ, ∂₁, ∂₂+cξ correspond to ∂_v, ∂₁, ∂₂ of N. By (D1) the metric on the axis x=x₋ of N is Γ(−C²r²dv²+2dvdr)+γ₂₂(dφ²+k²r dv)² with
constants Γ, γ₂₂>0. So on a curve orthogonal to the orbits, with proper distance σ=(√Γ/C)ln r, −det Gram(∂_v,∂₂)=ΓC²γ₂₂r²=const·e^{2Cσ/√Γ}. Hence 𝒩₋(σ), defined in (iii), is equal to such an exponential function near σ=−∞. As in (iv), 𝒩₋ is real-analytic on (−∞,σ₋); so 𝒩₋=const·e^{2Cσ/√Γ} with const>0 on this interval, and 𝒩₋(σ₋)>0 by continuity: a contradiction to (R3). ∎

*Proof of part 2.* (i) By (C7), X^{(1)}∈𝒦₁(N), so X^{(1)}=𝖦(f). Take the section {v=−f}: now X^{(1)}=0, and by induction X^{(n)}∈𝒦_n(N), hence X^{(n)}=0, for all n. By Proposition F2 (the covering of) a neighbourhood of ℋ is isometric to a neighbourhood of r=0 in N; let ζ₁,ζ₂∈𝔞 correspond to ∂₁,∂₂ of N (ζ₁=∂₁, ζ₂=∂₂+cξ up to the sign of c).
(ii) *G_{ij}:=g(ζ_i,ζ_j) is bounded on M∖ℋ.* By (R2) and Lemma F4 M∖ℋ is analytic. A field ζ∈𝔞∖{0} that vanishes at some point q∈M∖ℋ lies in span(∂₁,∂₂): its flow φ_t fixes q and, as it commutes with 𝔞, a timelike vector at q, so dφ_t|_q runs in a compact group and φ_{t_j}→id for some t_j→∞, first at q and then on all of M; but if ζ had a ξ-component, φ_t would shift v near ℋ by an amount proportional to t. So the set M° of points of M∖ℋ with
3-dimensional orbits has a complement of codimension ≥2 and is connected, and there the orbits are timelike by (R2). The metric q orthogonal to the orbits, the Gram matrix of (ξ,ζ₁,ζ₂) and 𝒲:=−det Gram(ξ,ζ₁,ζ₂)>0 are analytic on M°. In N one has q_N=Γ(dρ²/(C²ρ²)+dx²/Q), G_{ij}=γ_{ij}(x), 𝒲=C²ρ²Q(x). Join a given point of M° to one near ℋ by a curve c:[0,1]→M°
and let t_* be the supremum of the t for which the local isometry ψ of the orbit spaces that respects the Gram matrices can be continued along c|_{[0,t]}. The curve ψ∘c has finite length on [0,t_*), so ρ stays in a compact subset of (0,∞), because Γ≥Γ_min>0. As 𝒲 is bounded below on c([0,1]), Q(x) is bounded below. So ψ∘c stays in a compact subset of the orbit space of N, has a limit for t→t_*, and ψ extends across t_* (analytic local isometries of Riemannian metrics
extend by the exponential map to balls of uniform radius; the Gram matrices agree by analyticity; near c(t) the orbit space is a manifold, because the orbits near c([0,1]) can be represented by local transversal surfaces). So ψ extends along all of c, and |G_{ij}|≤max_x|γ_{ij}(x)| on M°, hence on M∖ℋ.
(iii) *Contradiction at ℐ.* Suppose there is an asymptotically locally AdS5 end: ĝ=ϱ²g extends to ℐ={ϱ=0} as a Lorentzian metric (class C³). The ζ_i extend to conformal Killing fields of (ℐ,ĝ), and ĝ(ζ_i,ζ_j)=ϱ²G_{ij}→0. So at every point of ℐ ζ₁ and ζ₂ are null and orthogonal, hence linearly dependent. If ζ₂ vanishes on an open subset of ℐ it vanishes identically by the footnote in C.5: a contradiction. Otherwise ζ₁=κζ₂ on an open set of ℐ, and
𝓛_{ζ₁}ĝ=κ𝓛_{ζ₂}ĝ+dκ⊗ζ₂^♭+ζ₂^♭⊗dκ shows that dκ⊗ζ₂^♭+ζ₂^♭⊗dκ is a multiple of ĝ|_ℐ. Its rank is ≤2, that of ĝ|_ℐ is 4, so it is 0 and dκ=0. So ζ₁−κζ₂ vanishes on an open subset of ℐ, hence identically: a contradiction, since ∂₁ and ∂₂+cξ are linearly independent. ∎

### F.4 Proof of Corollary F1

Type I and type II are of the form (D1) (they are homogeneous on S¹×S²). We use the coordinates of (C1), x=cosθ.

*First reflection.* Let 𝓡₁ be the rotation of the S² by the angle π about a horizontal axis, (x,φ,z)↦(−x,−φ,z). It exchanges the poles, preserves the orientation, and R̂₁*g₀=g₀, R̂₁*F=F because everything in (C1) is SO(3)-invariant; so 𝗌=+1, for every λ. (A twisted identification of (z,φ) plays no role on H̃.)
All axisymmetric scalar, vector and tensor harmonics of Step 2 in C.4 are obtained from Y=P_ℓ(cosθ) with SO(3)-covariant operations (D_A, W_{AB}, ε_{AB}), and 𝓡₁ is a proper rotation; so 𝓡₁ acts on all 14 amplitudes of given ℓ by the same factor P_ℓ(−x)/P_ℓ(x)=(−1)^ℓ. Hence 𝒦_n^−(N) is the part of 𝒦_n(N) with odd ℓ.

*Second reflection of type I.* Let 𝓡₂: (x,φ,z)↦(−x,φ,z). It reverses the orientation, R̂₂*g₀=g₀ and, since 𝓔=0, R̂₂*F=−F; so 𝗌=−1, again for every λ. A harmonic of even type (Y; D_AY; YW_{AB}, D_AD_BY+½LYW_{AB}) gets the factor (−1)^ℓ, one that contains ε_{AB} the factor −(−1)^ℓ, and the amplitudes of A an additional −1.
For type I the linear system of C.4 splits into the sectors {X₀,X₁,X₂,X₄,X₅,X₇,X₈,X₁₃} (metric amplitudes without ε_{AB} and the ε-part of A) and {X₃,X₆,X₉,X₁₀,X₁₁,X₁₂}; 𝓡₂ acts as (−1)^ℓ on the first and as −(−1)^ℓ on the second. The characteristic polynomial of the first sector is that of (P1), (P2), (P3), that of the second one is that of (CS), resp. (CS0) for ℓ=0
(`deform_spectrum.py btz gen gen -v` prints the sectors; see the table in C.4).

*Type I, proof of (I).* By the table in C.4 (exact computer algebra) the kernel for given (n,ℓ) is zero for n≥2 and consists of the gauge mode for n=1, unless the characteristic polynomial of one of the two sectors vanishes. (As in Step 4 of C.4, a smooth element of 𝒦₁^− that is a gauge mode for each ℓ is 𝖦(f) with a smooth f; for ℓ=0, n=1 the kernel is spanned by the tilt f=z, which is even under 𝓡₁ and 𝓡₂, unless (CS0) holds.)
Theorem F, part 1, for 𝓡₁ gives a non-gauge mode with odd ℓ: one of (P1), (P2), (P3), (CS) holds with an odd ℓ. For 𝓡₂ it gives a non-gauge mode that is odd under 𝓡₂: (P1), (P2) or (P3) with an odd ℓ, or (CS) with an even ℓ≥2, or (CS0). If (P1)–(P3) do not hold for any odd ℓ, both second alternatives must occur. ∎

*Type II.* For λ=0 the table in C.4 gives (II) in the same way (𝓡₁ is enough). For λ≠0 we need:

**Lemma F5.** *Let 0<λ²<3/4 and let N be of type II; units 𝓑=1, so h=2μ, 0<μ²<1, w=𝓔²>max(0,1−3μ²), 1/a²=2(1−μ²), F₀=−2w, l=(2/3)(w−1+3μ²).*
 1. *For ℓ=0 the kernel of 𝖬(n,0) is zero for n≥2 and spanned by the tilt mode 𝖦(z) for n=1.*
 2. *For n≥1, ℓ≥1 there is a polynomial χ_{n,ℓ}(w;μ), not identically zero in w for any fixed (n,ℓ,μ), such that for χ_{n,ℓ}(w;μ)≠0 the kernel of 𝖬(n,ℓ) is zero (n≥2) or spanned by the gauge mode (n=1).*

*So for given λ the set 𝓦_λ of the w with χ_{n,ℓ}(w;μ)=0 for some n≥1, ℓ≥1 is countable, and for w∉𝓦_λ all elements of all 𝒦_n(N), n≥1, are gauge modes.*
*Proof.* Exact elimination (`code/deform_typeII.py`, polynomials over ℚ in n, L, μ, 𝓔), in which only entries that cannot vanish in the given range are used as pivots: products of n, n±1 (n−1 only for n≥2), n+2, 2n+1, L, L−2 (ℓ≥2), μ, 𝓔, 1±μ, w+μ², w+2μ². The rows are the same as in C.4 (`deform_lin.py`), with the values above inserted; the background equations and the gauge mode, resp. the tilt mode
(X₀=hF₀, X₁=F₀+½h², X₄=2h, X₁₀=½h𝓔, X₁₁=𝓔), are verified to solve all rows. After the gauge mode has been removed for n=1, some maximal minor is a non-vanishing factor times a polynomial χ in w with the leading coefficient

| ℓ | n | χ: degree in w and leading coefficient |
|---|---|---|
| ≥2 | ≥2 | 8 ,  −n⁵(n−1)³(n+1)⁵(n+2)³/1024 |
| ≥2 | 1 | 6 ,  −28μ²/3 |
| 1 | ≥2 | 6 ,  −n³(n−1)³(n+1)³(n+2)³/64 |
| 1 | 1 | 4 ,  −μ²/36 |

None of these vanishes. For ℓ=0 the minor is a non-zero constant (−48 for n≥2, −48/μ² for n=1) times (n(n+1)h₀)²−Σn(n+1)h₀+Π in the notation of part E, which is positive for all n≥1, because n(n+1)h₀≥2h₀ lies to the right of both of its roots (E.5). For w∉𝓦_λ a mode of order n≥2 vanishes for every ℓ, and one of order 1 is a gauge mode for every ℓ, so it is 𝖦(f₀+cz), with a smooth f₀ as in Step 4 of C.4. ∎
*Check:* `code/deform_typeII_check.py` compares the real roots n of χ with the exponents found by a numerical linearisation of the full 5D equations (λ=1/2, w=5/3): all exponents in (0.3, 2.6) agree to 10⁻¹¹, separately for even and odd ℓ.

*Proof of (II) for λ≠0, and of (III).* (II): as for type I, with 𝓡₁ and Lemma F5 instead of the table in C.4; the tilt is even under 𝓡₁. (III): by the table in C.4 (type I; for ℓ=0, n=1 the kernel is spanned by the first-order part of (C5), which is the tilt mode) and by Lemma F5 all modes are gauge modes if none of the conditions holds, i.e. neither (C3) nor (CS0), resp. χ_{n,ℓ}≠0 for all n, ℓ. So by step (i) of the proof of part 2 a neighbourhood of ℋ is locally isometric to N, which by (C1) is locally a product g₃⊕a²dΩ². Hence 1/a² is an eigenvalue of the curvature operator R^{ab}{}_{cd} on 2-forms there. By (R2) and Lemma F4 M∖ℋ is analytic, and it is connected; so det(R−a^{−2}·1)=0 on all of M∖ℋ. But at an asymptotically locally AdS5 end (A.0)
all eigenvalues of R tend to −1/L²<0: a contradiction. (With this argument the assumption of Theorem F, part 2, that ϱ²g is of class C³ is not needed.) (If (CS0) holds, there is one more mode with ℓ=0, which is not a gauge mode, and nothing is proved by this argument.)
*Countability:* Lemma C1 and Lemma F5; 𝓑²/|Λ| is an injective function of |h|, resp. w. ∎

### F.5 Inhomogeneous horizons (numerical)

The zero-dipole horizons of part B and the inhomogeneous horizons with dipole charge described below are reflection symmetric, so Theorem F, part 1 (b), applies to them, but their exponents are known only numerically (what can be proved about all but countably many members of such families is in parts G, H and M). `code/thmF_modes.py` linearises the full 5D equations about a given near-horizon geometry (Gauss–Legendre collocation in x, 20N equations for 14N unknowns) and locates the values of n at which there is a
null vector, separately for even and odd modes (eigenvalues of two random square compressions, each moved to the nearest minimum of the smallest singular value of the full system, at two resolutions). *Tests:* for type I (`thmF_modes.py test 0.6 2.3`, a scan in n) 26 of the 29 roots of (C3) in this range are found with a deviation ≤2·10⁻⁸; the other three (0.646348, 0.710010, 1.098249) lie closer to another root than the scan step and are
not resolved. The eigenvalue routine used for the table is tested in `deform_typeII_check.py` (all exponents agree to 10⁻¹¹) and with `thmF_modes.py exact` on four backgrounds of type I (λ=0, ½, 1, 1.3): at N=28, 36 and 44 it returns all 193 exactly known exponents with 0.45<n<3.05, |n−1|>0.002 (deviation <10⁻⁸) and nothing else.
(An earlier version returned in addition about 1 % spurious values, displaced copies of true exponents; a referee found this, `reviews/review_final_1.md`, issue 10. In the table only last digits changed.)

| horizon | parity | exponents next to n = 1, 2, 3, 4, 5 |
|---|---|---|
| zero dipole (B.4), λ=1, Γ(0)=0.30 | odd | 0.9980, 2.0260, 3.0551, 3.8913, 5.0418 |
| zero dipole (B.4), λ=1, Γ(0)=0.33 | odd | 0.9503, 1.9677, 3.0631, 3.9795, 5.0567 |
| zero dipole (B.4), λ=1, Γ(0)=0.35 | odd | 0.9681, 2.0301, 2.9837, 4.0816, 4.9986 |
| with dipole, λ=1, T=−0.4 | odd | 1.0286, 1.9390, 2.9131, 4.1009, 5.0127 |
| with dipole, λ=1, T=−0.4 | even | 1.1306, 1.9889, 2.9910, 3.9783, 5.0274 |
| with dipole, λ=1/2, T=+0.4 | odd | 1.0737, 1.8948, 2.9915, 4.0660, 4.9976 |
| with dipole, λ=1/2, T=+0.4 | even | 1.0873, 1.9352, 3.0119, 3.9194, 4.9794 |

(`thmF_modes.py near …`; the number of exponents in (0.4, 5.6) is the same at both resolutions. A referee recomputed all rows except that of Γ(0)=0.33 with an independent discretisation, `reviews/review_F_2.md`; one wrong entry of an earlier version was found and corrected in this way. A second one confirmed all rows at higher resolution to about 10⁻⁴, `reviews/review_F_3.md`, and a third one all rows and the orders up to 12.6 below with an independent program, `reviews/review_rest_1.md`.
The same script also tests the integers directly: at n=2,…,5 the smallest singular value is not small compared with its values nearby; the smallest ratio, 0.02, occurs for Γ(0)=0.35, n=5, where an exponent is at 4.9986.)
In addition n=1 itself occurs. A change of section changes the mean curvature S₁=½γ^{ab}∂_rγ_{ab}|_{r=0} (r as in (D1)) by S₁[𝖦(f)] = −∇^a(Γ∇_af₀)+c k^{φ²}, so the condition Γ^{1/2}S₁=const fixes f₀ up to a constant, and every element of 𝒦₁(N) can be brought to this form by a 𝖦(f₀) (−∇^a(Γ∇_af₀)=κΓ^{−1/2}−S₁ is solvable for one constant κ). The kernel at n=1 with this condition is (`thmF_modes.py n1 …`): for the zero-dipole horizons one odd mode, the tilt v→v+cφ² (gauge), and one even mode with non-zero mean of S₁
(not gauge, because for k∥v, i.e. k^{φ²}=0, all gauge modes have mean zero); for the horizons with dipole charge one even mode, the tilt, and no odd one.

For the zero-dipole horizons the computation was extended to higher orders (`thmF_modes.py near zd … -1 12`): for Γ(0)=0.30, 0.33, 0.35 there are, besides n=1, 113, 108, 105 odd exponents in (0.4, 12.6), the same at both resolutions (N=56, 64) to 10⁻⁵, and none of the integers 2,…,12 is one of them (smallest distance 0.0014, at n=5 for Γ(0)=0.35).

So in these examples there is no odd mode of integer order n≤5 (zero dipole: n≤12) other than gauge modes. By Theorem F, part 1 (b), such horizons cannot belong to a regular extremal ring, in particular not to one in global AdS5, unless odd modes of higher integer order exist. For the examples with dipole charge there is no non-gauge mode of integer order n≤5 at all, which points to the situation of part 2 (no locally AdS5 end). The exponents move continuously along each family and cross integers at isolated parameter
values (compare Γ(0)=0.35), as in the homogeneous case. *This is numerical evidence for sample values and a finite range of n, not a proof.* Rigorous statements are proved in part G for certain families of inhomogeneous horizons with dipole charge, in part H for the zero-dipole horizons of Theorem B (λ=0 and all other |λ|<1 outside a countable set), and in part M for a curve of zero-dipole horizons at |λ|=1 (0.277<|Λ|Γ(0)<0.354; the first three rows of the table belong to it). They are about all but countably many members of a family. For single members only finitely many orders are excluded by a proof: those with ε<ε_n(λ) in Theorem H, and n≤59 for the four horizons of Theorem B2 (Theorem M (c)).

*Inhomogeneous horizons with dipole charge.* These show that "k∦v" does not imply homogeneity. For Φ=β=0 (purely magnetic field, F∧F=0, hence for every λ) the equations of D.2 reduce, with C²=1, Γ=e^U, |k|²=Γe^{−W}, to

    Q''=−2+6lΓ,    (QU')'=−2+2lΓ+e^{−W}+(4/3)c²e^{W}/Γ²,    (QW')'=2(e^{−W}−1).

W=0 is BTZ×S²; there Q=((4−H)/(2H))(1−x²) and the linearised third equation is ((1−x²)W')'+(4H/(4−H))W=0, which has a regular solution W=P_L(x) if H=4L(L+1)/(4+L(L+1)); L=1 gives H=4/3, i.e. Λ=0, and L=2,3,… the range Λ<0. For L=2 we followed the branch numerically (T in the table is the coefficient of P₂ in W; `squashed` in `thmF_modes.py`; the residual of the 5D equations is ≤2·10⁻⁹). For λ≠0 the exponents depend on the sign of c. In the orientation of D.1 the rows of the table have c<0; for c>0 and the same λ they are different (values in `reviews/review_G2_1.md`, issue 4; again no integer n≤5 occurs besides the gauge modes at n=1).
There are also horizons without any reflection symmetry: `code/thmF_noreflection.py` computes one for λ=1/2 (Λ=−1, Γ(0)=0.0782, Φ≠0, dipole charge ≠0; Γ(−1)=0.0876, Γ(1)=0.0656; equal periods of ∂₁ at the two poles; residual of the 5D equations ≤4·10⁻¹⁰). For this horizon Theorem F, part 1 (a), applies. Its exponents in (0.4, 5.6), without separation by parity, are the same 46 numbers (n=1 included) for N=28 and N=32; those next to 1, 2, 3, 4, 5 are 1.0169, 1.9816, 3.1088, 3.9939, 4.8752, and the kernel at n=1 with Γ^{1/2}S₁=const is one-dimensional, so it consists of the
tilt (`thmF_noreflection.py modes`). So it belongs to no regular extremal ring, unless it has non-gauge modes of integer order n≥6 (numerical).

### F.6 Rings in global AdS5: the assumptions (R2) and (R3) are satisfied

For asymptotically flat black holes (R2) is a theorem of Chruściel and Costa (arXiv:0806.0016, four dimensions; Theorem 5.6 away from the axis, Theorem 5.24 on the axis) and Chruściel (arXiv:0812.3424, higher dimensions). We show that (R2) follows, for every asymptotics, from the usual causal and topological properties of a domain of outer communication, and that for rings in global AdS5 it implies (R3). So Theorem F,
part 1, holds for them without further assumptions. The proof adapts the one of Chruściel and Costa. From them are the orthogonal integrability (F12) (their Proposition 5.3, for vacuum with Λ; Step 1 adds the Maxwell field and the Chern–Simons term), the closed curve that crosses null hypersurfaces in one direction only (end of the proof of their Theorem 5.4), and the lamination by null orbits with a transverse orientation, to which the argument of Poincaré and Bendixson applies (proof of their Theorem 5.6). Asymptotic flatness is replaced by the condition (T3) below.
*In this section M is the exterior without its boundary ℋ (that is, M∖ℋ of F.1), Γ is a curve and Δ a disc.*

**Assumptions (T).**
 (T1) M is a connected, time-oriented C^∞ spacetime, (g,F) solves the field equations (Λ, λ arbitrary), and 𝒢=ℝ×U(1)² acts effectively and properly on M by isometries that preserve F. The isotropy groups are connected: trivial, a circle in U(1)², or U(1)².
 (T2) The orbit space M/𝒢 is simply connected, ∂₁ has a zero in M, and F(ξ,∂₂)=0 at some point of M or of its boundary ℋ.
 (T3) From every point p∈M a future-directed timelike curve in M leads to a point of the orbit 𝒢p.

*When does (T3) hold?* It holds if M=I⁺(ℐ)∩I⁻(ℐ) for a connected timelike conformal boundary ℐ, 𝒢 acts on M∪ℐ with an invariant conformal factor, and some T∈𝔞 is timelike on ℐ. Let T be future-directed on ℐ, with flow Φ_t. For p∈M there are future-directed timelike curves from p to some a∈ℐ and from some b∈ℐ to p. Let y:[0,1]→ℐ be a curve from a to b.
For large c the curve s↦Φ_{cs}(y(s)) is timelike and future-directed, because its tangent vector is the image of cT+y'(s) under the isometry Φ_{cs} of (ℐ,ϱ²g). It leads from a to Φ_c(b), and Φ_c maps the curve from b to p to one from Φ_c(b) to Φ_c(p). The composition, a curve from p to Φ_c(p), stays timelike if it is pushed slightly off ℐ into the interior with fixed end points.
For a point x of the new curve x∈I⁺(p), p∈I⁺(ℐ) and x∈I⁻(Φ_c(p)), Φ_c(p)∈I⁻(ℐ); so x∈M. ∎

*When does (T2) hold?* If (R1) holds, the second and the third condition are satisfied: ∂₁ vanishes on 𝒜_±, and on the Killing horizon ℋ 0=R(ξ,ξ)=2|ι_ξF|², so ι_ξF is a multiple of ξ^♭ there and F(ξ,∂₂)=0. The first condition holds if in addition M=I⁺(ℐ)∩I⁻(ℐ) for a connected timelike conformal boundary ℐ as above, M∪ℐ is globally hyperbolic, ℐ has a compact spacelike section and ℐ/𝒢 is an interval (as for ℐ≅ℝ×S³, ℝ×S¹×S²,
ℝ×lens space). Indeed, by topological censorship (Galloway, Schleich, Witt, Woolgar, arXiv:gr-qc/9902061, Theorem 2.2 and Proposition 3.1; neither the statements nor the proofs use the dimension, and the energy condition needed there holds because R(K,K)=2|ι_KF|²≥0 for null K) π₁(ℐ)→π₁(M) is surjective. So is π₁(M)→π₁(M/𝒢), because paths in the orbit space can be lifted and orbits are connected; and the composition
factors through π₁(ℐ/𝒢)=0.

**Lemma F6.** *Under (T1)–(T3) the space 𝔞_p:={X_p: X∈𝔞}⊂T_pM is non-degenerate and contains a timelike vector, for every p∈M. So (R2) holds.*

*Proof.* *Step 1 (orthogonal integrability).* For X,Y∈𝔞 the function F(X,Y) is constant, because the fields commute and preserve F: d(ι_Yι_XF)=ι_Yι_XdF=0. It vanishes, by (T2) and because ∂₁ has a zero. Put ι:=ι_{∂₂}ι_{∂₁}ι_ξ. Then d(ι⋆F)=−ι d⋆F=const·λ·ι(F∧F)=0, since every term of ι(F∧F) contains a factor F(X,Y); so the function ι⋆F is constant, and
it is 0 at the zeros of ∂₁. For X∈𝔞 we have d(ι⋆dX^♭)=−ι d⋆dX^♭=±2ι⋆(Ric(X)^♭), and Ric(X)_a=(Λ−F²/3)X_a+2F_{aρ}F_b{}^ρX^b. Here ι⋆X^♭=±⋆(X^♭∧ξ^♭∧∂₁^♭∧∂₂^♭)=0. The vector Y:=(ι_XF)^♯ is orthogonal to 𝔞, F_{aρ}F_b{}^ρX^b=±(ι_YF)_a, and ι⋆(ι_YF)=±ι(Y^♭∧⋆F)=±(ι⋆F)Y^♭=0. So the function ι⋆dX^♭ is constant and,
because of the zeros of ∂₁, equal to 0:

    dX^♭∧ξ^♭∧∂₁^♭∧∂₂^♭ = 0        for all X∈𝔞                                                                                       (F12)

(the algebra is tested in `code/thmF_orthogonal.py`). By Frobenius' theorem the distribution 𝔞^⊥ is integrable on the open set M'⊂M on which ξ, ∂₁, ∂₂ are linearly independent.

*Step 2 (axes).* If X∈𝔞∖{0} vanishes at p, the closure of its one-parameter group lies in the isotropy group of p, a compact subgroup of 𝒢, hence contained in U(1)². So M' consists of the points with trivial isotropy group. The other points are *axis points*, whose isotropy group is a circle generated by some η∈span(∂₁,∂₂), and *corners* with isotropy group U(1)².
At an axis point the circle fixes the 2-dimensional space 𝔞_p, so it rotates exactly one plane 𝖯_p⊂T_pM. An invariant quadratic form on a rotated plane is definite or zero, and 𝖯_p is orthogonal to the fixed vectors; so 𝖯_p is spacelike, and the axis points form 3-dimensional totally geodesic submanifolds 𝒜 with normal planes 𝖯_p. At a corner T_pM is the orthogonal
sum of two rotated planes and the line 𝔞_p=ℝξ_p; so ξ_p is timelike, and 𝔞_q contains a timelike vector and is non-degenerate for all q near a corner. M∖M' is closed and consists of submanifolds of codimension ≥2; so M' is connected.

Remove the corners and introduce polar coordinates at the axes: a point near 𝒜 is exp_p(ue) with p∈𝒜, e∈𝖯_p, |e|=1, u≥0. The result is a manifold M̃ with boundary {u=0} and interior M', on which 𝒢 acts properly and freely. Let π:M̃→𝖡̃:=M̃/𝒢 be the projection. 𝖡̃ is a surface with boundary; its interior 𝖡':=M'/𝒢 is homotopy equivalent to M/𝒢, hence simply connected,
and it is not compact because M/𝒢 has a boundary. So 𝖡'≅ℝ².

In these coordinates η=∂_φ with the polar angle φ in 𝖯, |η|²=u²a with a smooth function a>0, g(η,∂_u)=0, and g(η,∂_{y^A})=O(u²) for coordinates y^A on 𝒜. So |η|^{-2}η^♭=dφ+b_Ady^A is smooth up to u=0. Hence

    𝔇:=𝔞^⊥ on M',        𝔇:=ker X₁^♭ ∩ ker X₂^♭ ∩ ker(|η|^{-2}η^♭) near ∂M̃        (𝔞=span(X₁,X₂,η))

defines a smooth 𝒢-invariant distribution of 2-planes on M̃, which by continuity is integrable up to the boundary. It contains ∂_u: for X∈𝔞 the product g(∂_u,X) is constant along the radial geodesics and vanishes at u=0. So the leaves of 𝔇 are surfaces that meet ∂M̃ transversally.

*Step 3 (null orbits form curves in 𝖡̃).* Regard the elements of 𝔞 as vector fields on M̃. Call q∈M̃ *null* if K_q∈𝔇_q for some K∈𝔞∖{0}. If q∈M', this means that 𝔞_q is degenerate, and K_q spans its radical 𝔞_q∩𝔞_q^⊥, a null line. If q∈∂M̃ lies over p∈𝒜, it means that 𝔞_p is degenerate: K_p spans the radical of 𝔞_p, and the multiple of η that may be added to K is fixed by
(|η|^{-2}η^♭)(K)=0 (this also excludes K∈ℝη). In both cases K is unique up to a factor. *If q is null, then all points of the leaf D_q of 𝔇 through q are null, with the same K.* Indeed, since 𝒢 is abelian and 𝔇 is invariant, K_{q'}∈𝔇_{q'} for all q'∈𝒢q; so the K-orbit of q lies in D_q. The flow of K maps leaves to leaves, so it maps D_q to itself, and K is tangent to D_q at each
of its points.

Let 𝒵⊂𝖡̃ be the set of null orbits. It is closed, because the unit sphere of 𝔞 is compact, and it is a disjoint union of connected curves π(D_q), called leaves: smooth, injectively immersed, without end points in 𝖡', transversal to ∂𝖡̃. Every point z∈𝒵∩𝖡' has a neighbourhood in which the leaves through all points of 𝒵 are graphs over a common interval of the tangent line at z; two of
them are disjoint or equal. *Reason:* let X be a continuous timelike vector field along a local section of π. For q over 𝒵 the line 𝔇_q∩X_q^⊥ is spacelike and depends continuously on q. A geodesic whose initial vector lies in this line stays orthogonal to 𝔞, so it stays in D_q, and it is nowhere tangent to 𝔞, because 𝔇∩𝔞=ℝK is null; so its projection is an immersed curve in the leaf.

*Step 4 (one-way crossing).* Let z∈𝒵∩𝖡' lie on the leaf s, let q lie over z, and choose K_q future-directed. Then π^{-1}(s)∩M' has the tangent space 𝔞_q+𝔞_q^⊥=K_q^⊥; it is a null hypersurface. −g(K_q,·) is positive on all future-directed timelike vectors X∈T_qM and vanishes on K_q^⊥. So the vectors π_*X all point to the same side ν of s, which does not depend on the choice of q,
because 𝒢 is connected. *ν is continuous on 𝒵∩𝖡', also from leaf to leaf:* for a continuous future-directed timelike vector field X along a local section of π, the continuous vector field π_*X is transversal to all leaves and points to the side ν.

Suppose 𝒵≠∅. Then 𝒵∩𝖡'≠∅, because leaves are transversal to ∂𝖡̃. Let z₀∈𝒵∩𝖡', and let γ be a curve as in (T3) that starts over z₀. After a small deformation with fixed end points γ avoids M∖M', which has codimension ≥2. As 𝖡' is contractible, M'≅𝖡'×𝒢 and γ=(Γ,h), where Γ=π∘γ is a closed curve through z₀. For a C¹-small change of Γ with fixed end points (Γ,h) is still timelike.
So we may assume that Γ is an immersed curve with finitely many double points, all transversal, and that z₀ is not one of them. (F13) follows from the above for every timelike γ (Γ'≠0 on 𝒵, because 𝔞_q contains no timelike vector for q over 𝒵):

    whenever Γ meets a leaf, it crosses the leaf in the direction ν.                                                                      (F13)

*Step 5 (planar topology).* (a) *No leaf in 𝖡' is a closed curve.* Such a leaf s₀ has an interior and an exterior by Jordan's theorem, and ν points into the same one of them along s₀. By Step 4 there is a closed curve with (F13) through a point of s₀. It would cross s₀ always in the same sense, which is impossible for a closed curve.
(b) Let Γ be as in (F13). Cut at its double points, it decomposes into finitely many simple closed curves that also satisfy (F13) (at a corner that lies on a leaf, the incoming and the outgoing velocity both point strictly to the side ν). Let Γ₁ be the one through z₀ and Δ⊂𝖡' the closed disc bounded by it. At z₀ the incoming and the outgoing arc of Γ₁ lie on different sides of the leaf s
through z₀, so exactly one of the halves of s, s⁺, starts at z₀ into the interior of Δ. Suppose that s⁺ meets Γ₁ again, for the first time at z₁; z₁≠z₀ by (a). The arc of s from z₀ to z₁ divides Δ into two parts, and along the whole arc ν points into the same part Δ₊. By (F13) Γ₁ enters ∂Δ₊ at z₀ and follows it until z₁, where it crosses s from Δ₊ into the other part, against ν: a contradiction.
So s⁺ stays in the compact set Δ⊂𝖡'.
(c) *Then Δ contains a closed leaf* (Poincaré–Bendixson, for a lamination). Orient the leaves by ν and the orientation of the plane; by Step 4 this orientation is continuous on 𝒵∩𝖡'. By Step 3 s⁺ has infinite length, so its limit set ω(s⁺)⊂𝒵∩Δ is non-empty, and it is closed and consists of whole leaves. Let w∈ω(s⁺), and let Σ be a small arc through w that is transversal to
all leaves it meets. All leaves cross Σ in the same direction. By Jordan's theorem, applied to the arc of s⁺ between two consecutive points of s⁺∩Σ and the piece of Σ between them, the successive points of s⁺∩Σ form a monotone sequence on Σ; so ω(s⁺)∩Σ={w}. Now let s' be a leaf in ω(s⁺), choose w in the limit set of one of its halves, which is contained in ω(s⁺), and Σ as before. s' crosses Σ
infinitely often, but only at the point w. So s' is closed. This contradicts (a). (That time orientation provides a *continuous* orientation of the leaves is essential: compact planar laminations without closed leaves exist.) So 𝒵=∅, and 𝔞_p is non-degenerate for every p∈M.

*Step 6 (signature).* By Step 5 the signature of 𝔞_p is constant on the connected set M'. Suppose that 𝔞_p is spacelike there. Then the metric orthogonal to the orbits is a Lorentzian metric on 𝖡'≅ℝ², and for future-directed timelike X the vectors π_*X are timelike and lie in one half of its light cone. So one of its two null line fields defines a foliation of 𝖡' with a continuous transverse
orientation ν to which all π_*X point. The curves Γ of Step 4 satisfy (F13) for this foliation, and Step 5, applied to it instead of 𝒵, gives a contradiction. (Near a horizon as in (R1) with Λ<0 one sees directly that 𝔞_p contains timelike vectors, because C²>0.) So 𝔞_p contains a timelike vector for p∈M'. At an axis point the determinant of the Gram matrix of (X₁,X₂,η) is
|η|²(det Gram(X₁,X₂)+O(u²)); so det Gram(X₁,X₂)≤0, and it is ≠0 because 𝔞_p is non-degenerate. Hence 𝔞_p contains a timelike vector. For corners see Step 2. ∎

**Definition.** Let U(1)² act on ℂ²∋(z₁,z₂) by rotations of z₁ (generator ∂₁) and of z₂ (generator ∂₂). Let 𝔹:={|z|≤2} and 𝒯:={|z₁|²+(|z₂|−1)²<¼}, an open tube around the circle z₁=0, |z₂|=1. A *smooth extremal black ring in global AdS5* is a time-oriented solution (M,g,F) with (R1) and the following properties.
 (i) M∪ℋ∪ℐ is 𝒢-equivariantly diffeomorphic to ℝ×(𝔹∖𝒯), where ξ acts by translations of ℝ, ℋ≅ℝ×∂𝒯 and ℐ≅ℝ×∂𝔹=ℝ×S³. (ii) ℐ is a conformal boundary: for a 𝒢-invariant function ϱ with ϱ=0, dϱ≠0 on ℐ, ϱ²g extends to M∪ℐ as a continuously differentiable Lorentzian metric for which ℐ is timelike. (iii) Some T∈𝔞 is timelike on ℐ, and M=I⁺(ℐ)∩I⁻(ℐ).

So M is the domain of outer communication of one ring, with the topology known from flat space: there are no further horizons in M and no further 2-cycles ("bubbles"). ξ need not be timelike on ℐ, and the metric on ℐ is arbitrary.

**Lemma F7.** *Every smooth extremal black ring in global AdS5 satisfies (R1), (R2) and (R3); so it is a regular extremal ring in the sense of F.1.*

*Proof.* (T1) is clear. M/𝒢 is the quarter disc {(|z₁|,|z₂|)} without a half disc, so it is simply connected; ∂₁ and ∂₂ have zeros in M; and (T3) was shown above. So Lemma F6 gives (R2). The zero set of ∂₁ in M has the two components 𝒜₋={z₁=0, |z₂|<½} and 𝒜₊={z₁=0, 3/2<|z₂|<2} (times ℝ). On 𝒜_±, except for the centre z=0, the orbits of 𝔞 are 2-dimensional and
timelike by (R2). So the orbit space of 𝒜₋∖{z=0}, resp. 𝒜₊, is an interval with a Riemannian metric dσ², and c_± projects to it isometrically, because a geodesic that starts orthogonally to the orbits stays orthogonal to them. c_± runs through all orbits: an orbit 𝒪 is homogeneous, so for some δ>0 the geodesics orthogonal to 𝒪 exist for the length δ on both sides, and if c_±
comes closer than δ to 𝒪, it is one of them and passes through 𝒪. The centre is a regular point of 𝒜₋, it lies at finite distance, and ∂₂=0 there. On 𝒜₊ the fields ξ, ∂₂ are linearly independent, and c₊ approaches ℐ. As ϱ is 𝒢-invariant, its gradient is tangent to 𝒜₊ and orthogonal to 𝔞, so it is parallel to ċ₊, and |dϱ/dσ|=|dϱ|_g=ϱ|dϱ|_{ϱ²g}≤Cϱ with a constant C, because
{z₁=0}∩ℐ is a single orbit. So the length of c₊ is ≥C^{-1}∫dϱ/ϱ=∞. ∎

With Theorem F and Corollary F1 this gives, without any further assumption:

**Corollary F8 (rings in global AdS5).** *Let Λ<0, λ∈ℝ, and let (M,g,F) be a smooth extremal black ring in global AdS5 with near-horizon geometry N. Then 𝒦_n(N) contains for some n≥1 a mode that is not a gauge mode, and if N has a reflection, for some n≥1 an odd one. If N is homogeneous, then (I), resp. (II), of Corollary F1 holds; so 𝓑²/|Λ| lies in a countable set that depends only on λ (and on the type).*

*Families.* A continuous function on a connected set that takes only countably many values is constant. So in every connected family of such rings with homogeneous near-horizon geometries (λ fixed) in which 𝓑²/|Λ| depends continuously on the parameters, this ratio is constant. In particular, for Λ→0 such a family cannot tend to an extremal ring of the theory with Λ=0 whose near-horizon geometry is AdS3×S², not even away from the horizon: the flux 4π𝓑a² through a sphere around the ring would have to converge, but for a constant value of 𝓑²/|Λ| it grows like |Λ|^{−1/2}, because 𝓑a²=1/(𝓑(4/3−|Λ|/𝓑²)) for type I and 1/(2(1−μ²)𝓑) for type II.

**Corollary F9 (finite order, small horizons).** *Let λ∈ℝ.*

 1. *Let n₀≥1. For every δ>0 there are only finitely many H=h²/𝓑²∈(4/3,4−δ] for which one of the conditions (C3), (CS0) holds with some n≤n₀ (and some ℓ≥1; either sign of h). Hence there is ε=ε(λ,n₀)>0 with the following property. If a solution with Λ<0 satisfies (R1), its near-horizon geometry N is of type I, and |Λ|<ε𝓑², then in suitable Gaussian null coordinates its Taylor
    coefficients at the horizon agree, up to and including the order n₀, with those of extremal BTZ×S², (C5), for some c∈ℝ. This is true whether or not the value of 𝓑²/|Λ| is exceptional.*
 2. *If a solution with Λ<0 satisfies (R1) and its near-horizon geometry is of type I, then the function ψ:=∂_r(F²)|_{r=0} on S¹×S² has mean zero over the S², whether or not the value of 𝓑²/|Λ| is exceptional. (ψ does not depend on the choice of the cross-section, because F² is constant on ℋ.)*
 3. *Let Λ_j<0, Λ_j→0, and let (M_j,g_j,F_j) be solutions with (R1), as in F.1, for the same λ, with near-horizon geometries of type I and 𝓑_j→𝓑≠0. Suppose that in Gaussian null coordinates on {0≤r<r₀}×H̃ (r₀ independent of j, components independent of v, φ¹, φ², data at r=0 of the form (C1)) they converge, with all derivatives up to r=0, to a solution (g,F)
    of the theory with Λ=0. Then (g,F) is locally isometric to AdS3×S² near the horizon.*

*Proof of 1.* Units 𝓑=1. Let H≤4−δ, n≤n₀. Then s=Hn(n+1) and y=hn, y=−h(n+1) are bounded, and K=(2−H/2)ℓ(ℓ+1)≥(δ/2)ℓ(ℓ+1). (P1), (P2) are linear in K, and the left sides of (P3) and (CS) are polynomials in K with the leading term K² and bounded coefficients; so none of the conditions holds if ℓ is large. For each of the remaining finitely many pairs (n,ℓ), (C3) is a polynomial equation for H or h that is not an identity (Lemma C1), and (CS0) has finitely many
solutions. As H=4/3+2|Λ|/𝓑² for type I, the first statement gives an ε such that no condition holds with n≤n₀ if 0<|Λ|<ε𝓑². The Steps 4 and 5 of C.4 for the orders n≤n₀ use only the conditions with n≤n₀. ∎

*Proof of 2.* F²=2𝓑² on ℋ, so d(F²)=ψξ^♭ there, which shows that ψ does not depend on the section. By (C7) the first-order coefficients (C6) solve the linearised field equations about (C1). The first-order change of F² is a scalar that depends linearly on them, so its ℓ-th harmonic comes from the coefficients of the same ℓ, and only ℓ=0 contributes to the mean of ψ. For ℓ=0 the form F_{AB}=𝓑a²ε_{AB} does not change and the metric on the S² changes from a² to a²+rX₇, so the mean of ψ is
−4𝓑²X₇/a². The equation for X₇: if g=g₃+e^{2D}dΩ² with g₃, D independent of the S², and F_{θφ}=p sinθ, then the S² components of the Einstein equations read □D+2|∇D|²=e^{−2D}+|Λ|−(4/3)p²e^{−4D}−(2/3)𝓔², where −2𝓔² is the part of F² that does not come from F_{θφ}. Here p=𝓑a², e^{−2D}=1/a²=(4/3)𝓑²−|Λ| and 𝓔=0 at r=0, and
2|Λ|/𝓑²=H−4/3. So a first-order change D₁=X₇r/(2a²) satisfies □D₁=𝓑²(H+4/3)D₁, and □rⁿ=h²n(n+1)rⁿ in the metric 2dvdr+2hr dvdz+dz²; for n=1 this is (3H−4)X₇=0. (`code/thmF_first_order.py` checks this, and also obtains the equation from the general linearised system of C.4 by exact elimination.) As H>4/3 for Λ<0, X₇=0. ∎
(This mode, a change of the radius of the S² along the transverse direction, has the exponent n with n(n+1)=1+4/(3H), see the table in C.4. So n=1 for Λ=0, and n<1 for Λ<0.)

*Proof of 3.* For given n₀ and large j the Taylor coefficients of order ≤n₀ of (g_j,F_j) are by part 1 those of (C5) with a constant c_j, after the cross-section has been changed by a function f_j∈C^∞(S²) (C.4, Step 4). c_j and D_Af_j are given by the first-order coefficients, X_{zz}=2c_j and X_{zA}=h_jD_Af_j; so they do not depend on n₀. As h_j²=(4/3)𝓑_j²+2|Λ_j|→(4/3)𝓑²>0, c_j converges, and f_j, normalised by ∫f_j=0, converges with all derivatives.
So after a change of the section by f=lim f_j all Taylor coefficients of (g,F) are those of (C5) with Λ=0 and c=lim c_j. Proposition F2 applies to these two solutions, because its proof uses Λ<0 only to show that C²>0, and here C²=h²>0. ∎

For |λ|=1 one can take ε=0.3265, 0.2396, 0.1891, 0.1560 for n₀=1, 2, 3, 4, and for λ=0 ε=0.1333, 0.0944, 0.0731, 0.0597 (from the roots of the exact polynomials, evaluated with 50 digits and rounded down; `code/thmF_finite_order.py`). ε is not continuous in λ: for |λ|=0.99 and n₀=1 it is only 0.0007, because roots that lie at Λ=0 for |λ|=1 move to Λ<0.

*Small rings.* By (P1) there are exceptional values of 𝓑²/|Λ| for arbitrarily small |Λ|/𝓑², too, and Corollary F9 does not exclude them; but only modes of high order are left there. If the throat is BTZ×S² and the horizon is C^∞, the solution agrees with extremal BTZ×S² at the horizon up to an order that tends to infinity for |Λ|/𝓑²→0 and fixed λ; for example, F²=2𝓑²+O(r^{n₀+1}). (|Λ|/𝓑² is small if and only if the S² is small compared with the AdS radius;
this is the regime of the ring candidates of arXiv:2611.26287.) So such rings, exceptional or not, cannot converge to an asymptotically flat ring with all derivatives up to the horizon. Precisely: let (g,F) in part 3 be the neighbourhood of the horizon in a connected solution (M,g,F) of the theory with Λ=0 in which (R2) holds. Then F²=2𝓑²≠0 on all of M∖ℋ by Lemma F4, whose proof does not use the sign of Λ; so (M,g,F) is not asymptotically flat, because there F²→0.
((R2) holds for asymptotically flat rings under the usual assumptions: arXiv:0812.3424, or (T1)–(T3) and Lemma F6, which is proved for every Λ.) If only the first-order data converge, part 2 still gives a restriction: the mean of ψ is zero for the limit. The strings from which the candidates of arXiv:2611.26287 are built violate it (Corollary J5).

In the same way (R2) can be replaced by (T1)–(T3) in Theorem F, part 2, and in Corollary F1 (III). For the topology M≅ℝ×S¹×(ℝ³∖B³) of Theorem A the orbit space is a half-plane without a half disc, so it is simply connected although M is not.

### F.7 Scope

 * *Covered:* smooth (C^∞) horizons; all λ; rings in global AdS5 (F.6), and rings with an inner disc and an outer axis (R3) for any other asymptotics; every homogeneous near-horizon geometry, except for a countable set of values of 𝓑²/|Λ|; with Theorem J (part J) also every near-horizon geometry that is close to BTZ×S², up to the same countable set and neighbourhoods of a discrete set. The proof of part 1 (b) uses only that a combination of ∂₂ and ξ vanishes at a finite distance σ₋ on one axis, and that the other axis extends beyond this distance without such a zero. So it also covers rings in spaces with a bubble if one of the two axes is infinite
   (if 𝒜₋ ends at a corner with an axis of p∂₁+q∂₂, smoothness requires q=±1, so ∂₂=0 there), and rings around a central non-extremal black hole.
 * *Not covered:* (a) the exceptional parameters; there Theorem F says that the ring must carry an odd mode of integer order, but does not exclude it. (For type I this order is large if |Λ|/𝓑² is small, Corollary F9, part 1, and under the assumptions (𝖠1), (𝖠2) of K.1, a second condition must hold at the same value of 𝓑²/|Λ|, Corollary K5; for |λ|≤1 outside a countable set of λ it never does, Corollary K6.) At the values (P1) with odd ℓ, which are dense for type I, too, smooth solutions with this throat and an odd mode do exist near the horizon (remark at the end of C.5; they are not rings); so an argument at the horizon alone cannot remove these exceptions. (b) Near-horizon geometries without a reflection (example in F.5): for them there is only the weaker statement (a) of part 1. For zero dipole charge at |λ|=1 there is an example for which (a) gives no obstruction either, because there is a non-gauge mode of order n=1 (N.6, numerical). (c) Inhomogeneous near-horizon geometries (by Theorem J they are not close to BTZ×S², except near a discrete set of parameters), except for all but countably many members of the families to which Theorems G, H and M apply (for locally AdS5 ends: only the families of part 2 of Theorem G): the hypothesis on the modes is checked numerically only. (Theorems K and L exclude rings in global AdS5 with F∧F=0, static rings, rings without rotation along the S² and, for λ≠0, rings without rotation along the S¹, under the assumptions made there and whatever the near-horizon geometry; for solutions with F∧F=0 and a locally AdS5 end see Corollary K7.) (d) By part 1 (b): configurations in which both axes are infinite, or
   both finite; then the proof gives only that they have the same length and the same Gram matrices. One such case is covered nevertheless: if c₋ runs into another degenerate horizon and c₊ approaches a conformal boundary as in F.6, the conclusion of (b) holds, because the proof gives G₊=G₋ for all σ∈ℝ, but 𝒩₋→0 for σ→∞, while 𝒩₊→∞, since ξ and ∂₂ span a timelike plane at ℐ. If c₊ runs into another degenerate horizon, (R3) holds as it stands. Part 1 (a) uses only c₋: its proof works whenever 𝒩₋ vanishes at a finite distance or tends to 0 for σ→∞ (another degenerate horizon), whatever c₊ does. (e) Horizons that are only finitely differentiable: such rings are excluded only if they satisfy (R1′) and the hypotheses of Theorem K (F∧F=0) or of one of the parts of Theorem L; and low differentiability is probably the generic situation: for BTZ×S² the mode (P2) with ℓ=2 has 0<n<1 for all H<12/5, so a generic ring with this throat is not even C¹ at the horizon. Moreover the mode (P2) with ℓ=1 has −1<n<0 for every H∈(4/3,4), and so has the one with ℓ=2 for H>12/5, the one with ℓ=3 for H>3, and so on: they grow towards the horizon, so a ring has the throat BTZ×S² only if the amplitudes of these modes vanish (K.8).
 * *Assumptions.* For rings in global AdS5 only the properties in the definition in F.6 are assumed: topology of a single ring, conformal boundary ℝ×S³ on which some Killing field in 𝔞 is timelike, M=I⁺(ℐ)∩I⁻(ℐ). For locally AdS5 ends (part 2, Corollary F1 (III)): (R2), or the properties (T1)–(T3) that imply it. For rings with other asymptotics: (R3).

*Relation to the literature.* The mechanism behind Theorems C and F, non-integer scaling dimensions of the perturbations of an extremal throat with Λ<0, is known in four dimensions: Horowitz, Kolanowski and Santos (arXiv:2210.02473) show that generic extremal black holes in AdS4 have singular horizons. In five dimensions D'Hoker and Kraus (arXiv:0911.4518) found it for homogeneous perturbations of planar throats (see E.1). Theorem F uses it in the opposite direction, to exclude smooth solutions, and needs the uniqueness result F2.
