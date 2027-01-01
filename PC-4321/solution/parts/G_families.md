## G. Inhomogeneous horizons: families in which all but countably many members are excluded

For homogeneous near-horizon geometries the exponents are known exactly (Corollary F1); for inhomogeneous ones F.5 gives only numerical values. Here we prove that *one* member with known exponents is enough: if the hypothesis of Theorem F, part 2, holds for one member of a real-analytic family with k∦v, it holds for all but countably many members. For rings, where only the modes matter that are odd under a reflection (Theorem F, part 1 (b)), the same is true with the odd modes alone.
There are families of inhomogeneous near-horizon geometries to which this applies. In minimal gauged supergravity two of them branch off from BTZ×S² at an irrational value of H=h²/𝓑², and none of the conditions (C3), (CS0) for integer exponents holds there. Another family is purely magnetic and solves the field equations for every λ; it branches off at H=72/19, where all solutions
of (P1)–(P3) have an even ℓ. It covers pure Einstein–Maxwell theory (λ=0) and all other rational λ.

### G.1 Statement

Notation as in F.1 and F.2: H̃=ℝ×S², φ²∈ℝ; frame e₀=r^{-1}∂_v, e₁=r∂_r, e₂=∂₂ and vectors tangent to S²; 𝒦_n(N), gauge modes 𝖦(f₀+cφ²). A *real-analytic family* N_s, s∈I (I an open interval), consists of near-horizon geometries (D1) with sections S¹×S² and the same Λ and λ, given on the same H̃ with the same ∂₁, ∂₂, C^∞ for each s, such that the frame
components of g (that is h_a, 𝖥, γ_{ab}) and of F are real-analytic maps from I into C⁴(S²) and C³(S²). k^{φ²} denotes the φ²-component of k; it is non-zero if and only if k∦v (v∝∂₁: the Killing field that vanishes at the poles).

**Theorem G.**

 1. *Let N_s, s∈I, be a real-analytic family.*
    (a) *Suppose that for some s₀∈I (i) k^{φ²}(s₀)≠0, (ii) all elements of 𝒦_n(N_{s₀}) are gauge modes, for all n≥1. Then there is a countable set Z⊂I such that (i) and (ii) hold for all s∈I∖Z. For s∈I∖Z the geometry N_s is not the near-horizon geometry of a regular extremal ring (F.1), in particular not of a smooth extremal black ring in global AdS5 (F.6),
    and not that of a solution with (R1), (R2) and an asymptotically locally AdS5 end as in Theorem F, part 2 (conformal metric ϱ²g of class C³ up to the boundary).*
    (b) *Let 𝓡 be an involution of H̃ that is a reflection of N_s (F.1) for every s∈I, with the same sign 𝗌. Suppose that for some s₀∈I and all n≥1 the odd modes of N_{s₀} are gauge modes of the form 𝖦(f₀), f₀∈C^∞(S²) (so 𝒦_n^−(N_{s₀})=0 for n≥2). Then there is a countable set Z^−⊂I such that this holds for all s∈I∖Z^−. For s∈I∖Z^− the geometry N_s is not the near-horizon geometry of a regular extremal ring,
    in particular not of a smooth extremal black ring in global AdS5.* (The tilt 𝖦(φ²) is even if k∦v: R̂*h=h forces φ²∘𝓡=φ². If k∥v and φ²∘𝓡=−φ², as for the zero-dipole horizons of part B, the tilt is odd, and (b) does not apply as it stands; this case is treated in parts H and M.)
 2. *Let Λ<0, and let |λ|=1 or, more generally, |λ|<4 and λ∉𝒫, where 𝒫 is a countable set with ±1∉𝒫. Then there is a real-analytic family N_s, |s|<s₁, for which (i), (ii) hold at s₀=0, such that N₀ is a BTZ×S² throat and N_s is, for s≠0, an inhomogeneous near-horizon geometry with sections S¹×S² and dipole charge q≠0. For |λ|=1 two such families are constructed; they start at H=(428±8√106)/147.*
 3. *Let Λ<0. There is a real-analytic family N_s, |s|<s₁, of near-horizon geometries with sections S¹×S² that solve the field equations for every λ∈ℝ. Their field is purely magnetic, with dipole charge q≠0. N₀ is the BTZ×S² throat with H=72/19; for s≠0 N_s is inhomogeneous. All N_s have a common reflection 𝓡 with 𝗌=+1. If λ=0 or λ√(96/19)∉ℚ, in particular for every rational λ, the hypothesis of part 1 (b) holds
    for the theory with coupling λ, with s₀=0.* (√(96/19)=4√114/19; so the exceptional λ are the non-zero rational multiples of √114, a countable set that is dense in ℝ.)

So in pure Einstein–Maxwell theory (part 3) and in minimal gauged supergravity (parts 2 and 3) there are curves of *inhomogeneous* near-horizon geometries with dipole charge which, except for countably many of their points, belong to no smooth extremal ring in global AdS5. By part 1 this remains true along every real-analytic continuation of these curves (a reflection of N_s for s near 0 is one for all s, by analyticity). The countable sets Z, Z^− depend on λ. They are not empty in general
(numerical examples in G.5), and we do not know whether they can be dense: the theorem does not provide an open interval of s in which every N_s is excluded. The set 𝒫 is dense in [−4,4], because (P1) alone gives a dense set of values of H (C.2) and |λ| is a continuous, piecewise monotone function of H by (G11). For λ=0 part 2 says nothing: 0∈𝒫 (G.3, Step 5). For the families of part 2 the conclusion is stronger than for that of part 3: it includes the statement on locally AdS5 ends.

### G.2 Proof of part 1

Steps 1–4 prove (a), Step 5 proves (b).

*Step 1 (modes as a cohomology space).* Fix n≥1. Let 𝒱⁰ be the space of pairs (V,χ), V=r^{n−1}α∂_v+r^{n+1}β∂_r+rⁿη^a∂_a, χ=rⁿχ̂, where α,β,χ̂ are smooth functions on S² and η is a smooth ∂₂-invariant vector field on H̃. Let 𝒱¹ be the space of pairs (g₁,A₁) of a symmetric 2-tensor and a one-form, invariant under ∂_v and ∂₂, whose components in the frame (e₀,e₁,e₂,TS²) are rⁿ×(smooth on S²),
and 𝒱² the analogous space for the values of the linearised field equations. Consider

    𝖣₀: 𝒱⁰→𝒱¹,  𝖣₀(V,χ)=(𝓛_Vg_N, ι_VF_N+dχ),          𝖣₁: 𝒱¹→𝒱²,  𝖣₁ = linearisation of (Ric−Λg−2(F·F−gF²/6), ∇·F−CS term) at N.              (G1)

In the frame ∂_v and ∂₂ act trivially and r∂_r acts by integers, so 𝖣₀ and 𝖣₁ are linear differential operators between sections of vector bundles over S²; they commute with the rotations generated by ∂₁. As N solves the field equations, which are covariant, 𝖣₁𝖣₀=0. For g_N=2dv(dr+rh_adx^a+½r²𝖥dv)+γ_{ab}dx^adx^b one finds (`code/thmG_families.py cas`, 1)

    (𝓛_Vg_N)_{rr}=2(n−1)r^{n−2}α,     (𝓛_Vg_N)_{ra}=r^{n−1}[nη_a+∂_aα+(n−1)h_aα],     (𝓛_Vg_N)_{rv}=rⁿ[(n+1)β+(n−1)𝖥α+n h·η],                        (G2)

and the r-component of ι_VF_N+dχ is r^{n−1}(nχ̂+terms in α,η). Let n≥2. By (G2) there is for every element of 𝒱¹ exactly one (V,χ) such that adding 𝖣₀(V,χ) removes all components g_{1,r·} and A_{1,r}, i.e. gives the form (C6): one solves successively for α, η, β, χ̂. So every class in ker𝖣₁/im𝖣₀ has exactly one representative of the form (C6).
Let n=1. Then 𝖣₀ maps into 𝒱¹₀:={g₁(∂_r,∂_r)=0}, and in the same way α remains free: two fields of the form (C6) in the same class of ker(𝖣₁|𝒱¹₀)/im𝖣₀ differ by a 𝖦(f₀), f₀=±α. From now on 𝒱¹ means 𝒱¹₀ if n=1. For the subspaces of fields invariant under ∂₁ we get

    (ker𝖣₁/im𝖣₀)^{U(1)} ≅ 𝒦_n(N)   (n≥2),          (ker𝖣₁/im𝖣₀)^{U(1)} ≅ 𝒦₁(N)/{𝖦(f₀): f₀∈C^∞(S²)^{U(1)}}   (n=1).                                      (G3)

*Step 2 (ellipticity).* Let 0≠ζ∈T*_pS², regarded as a covector of the spacetime that annihilates e₀,e₁,e₂. Then |ζ|²:=g_N^{-1}(ζ,ζ)=γ^{ab}ζ_aζ_b>0. 𝖣₀ has order 1, 𝖣₁ order 2, and the principal symbols, denoted by smb, are up to constant factors

    smb(𝖣₀)(V,χ)=(ζ⊗V^♭+V^♭⊗ζ, χζ),     smb(𝖣₁)(g₁,A₁)=(|ζ|²g₁−ζ⊗ι_ζg₁−ι_ζg₁⊗ζ+(tr g₁)ζ⊗ζ, |ζ|²A₁−⟨ζ,A₁⟩ζ).

(∇g₁ in the Maxwell equation and ∇A₁ in the Einstein equation are of lower order.) If smb(𝖣₁)(g₁,A₁)=0, then g₁=ζ⊗w+w⊗ζ with w=|ζ|^{-2}(ι_ζg₁−½(tr g₁)ζ), and A₁ is a multiple of ζ. So ker smb(𝖣₁)=im smb(𝖣₀); this is also true on 𝒱¹₀ for n=1, because (ζ⊗w+w⊗ζ)(e₁,e₁)=0. Choose on all bundles inner products that are invariant under U(1) and do not depend on s,
and the measure of the round S²; * denotes formal adjoints. The operator

    𝖧 := (𝖣₀𝖣₀*)²+𝖣₁*𝖣₁   on 𝒱¹

is formally self-adjoint, of order 4 and elliptic: if smb(𝖧)y=0, then smb(𝖣₁)y=0 and smb(𝖣₀)*y=0, so y∈im smb(𝖣₀)∩ker smb(𝖣₀)*=0. Hence ker𝖧 is finite-dimensional and consists of smooth fields, and ker𝖧={y: 𝖣₁y=0, 𝖣₀*y=0} because ⟨𝖧y,y⟩=‖𝖣₀𝖣₀*y‖²+‖𝖣₁y‖². *The map ker𝖧→ker𝖣₁/im𝖣₀ is an isomorphism:* if y∈ker𝖧 and y=𝖣₀u, then ‖y‖²=⟨𝖣₀*y,u⟩=0.
If y∈ker𝖣₁, let y₀ be its orthogonal projection on ker𝖧; then y−y₀=𝖧u with a smooth u, 0=𝖣₁(y−y₀)=𝖣₁𝖣₁*𝖣₁u, so 𝖣₁*𝖣₁u=0, and y−y₀=𝖣₀(𝖣₀*𝖣₀𝖣₀*u). All this commutes with U(1). So the numbers

    m_n(N) := dim(ker𝖧)^{U(1)}   are   dim𝒦_n(N) for n≥2,   and   dim(𝒦₁(N)/{𝖦(f₀)}) for n=1.                                                            (G4)

*Step 3 (dependence on s).* The coefficients of 𝖣₀, 𝖣₁ for N_s are polynomials in the frame components of g, g^{-1}, F, ε and their derivatives along S² (up to second order for g, first order for F in 𝖣₁, up to first order for g, none for F in 𝖣₀). In 𝖧_s the coefficients of 𝖣₁ are differentiated at most twice more. The leading coefficients of 𝖣₀ contain g, but no derivatives of g; they are differentiated at most four times, the other coefficients of 𝖣₀ at most three times. So C⁴ for g and C³ for F are enough, and s↦𝖧_s is a real-analytic map from I into the bounded operators from H⁴(S²) to L²(S²)
(sections invariant under U(1) here and below). Let s_*∈I and let 𝖯 be the orthogonal projection on ker𝖧_{s_*}. 𝖧_{s_*}+𝖯 is invertible, so R_s:=(𝖧_s+𝖯)^{-1} exists for s near s_* and is analytic in s. 𝖧_sy=0 is equivalent to y=R_s𝖯y; so y↦𝖯y is an isomorphism from ker𝖧_s onto the kernel of the finite matrix (1−𝖯R_s)|_{im𝖯}, which is analytic in s. The rank of such a matrix is
constant except at isolated points, where it is smaller. As I is connected, there are integers m_n^{gen} with

    m_n(N_s) ≥ m_n^{gen} for all s∈I,     m_n(N_s)=m_n^{gen} for s∉Z_n,      Z_n⊂I discrete and closed.                                                   (G5)

*Step 4 (conclusion).* Let n≥2. There are no gauge modes, so m_n(N_{s₀})=0 by (ii), hence m_n^{gen}=0 and 𝒦_n(N_s)=0 for s∉Z_n. Let n=1. For X∈𝒦₁(N) put 𝓂(X):=∫½Γγ^{ab}X_{ab}dx (dx: the coordinate of (D1); det γ=Q/Γ, so dx dφ¹dφ² is the volume element of γ). By F.5 (S₁[𝖦(f)]=−∇^a(Γ∇_af₀)+ck^{φ²}, with ∇^a(Γ∇_af₀)=(Qf₀')')

    𝓂(𝖦(f₀+cφ²)) = c k^{φ²}(x₊−x₋).                                                                                                                       (G6)

So if k^{φ²}(s)≠0, the class of 𝖦(φ²) in 𝒦₁/{𝖦(f₀)} is not zero, m₁(N_s)≥1, and all elements of 𝒦₁(N_s) are gauge modes if and only if m₁(N_s)=1. By (i), (ii) m₁(N_{s₀})=1, so m₁^{gen}≤1. Finally k^{φ²}/Γ is the φ²-component of the vector h^a, at any point of S²; so k^{φ²}(s)=0 is an analytic condition on s, which does not hold at s₀, and it holds only for s in a discrete set Z′. For s∉Z:=Z′∪⋃_nZ_n
both (i) and (ii) hold, and Z is countable. The last sentence of (a) is Theorem F, parts 1 (a) and 2, and Corollary F8. ∎

*Step 5 (odd modes).* 𝓡 is an involution, linear in (φ¹,φ²), with 𝓡_*∂₁=±∂₁. After adding a multiple of φ² to φ¹ (the same for all s) it acts on H̃=ℝ×S² as (φ²,p)↦(±φ²,𝓡₀p) with an involution 𝓡₀ of S² that maps the orbits of ∂₁ to such orbits. (If φ¹∘𝓡=ε₁φ¹+aφ², φ²∘𝓡=ε₂φ², then 𝓡²=1 gives a=0 for ε₁=ε₂; for ε₁≠ε₂ replace φ¹ by φ¹−(ε₂a/2)φ². This changes ∂₂ and e₂ in the same way for all s; the family stays real-analytic, and the dimensions of 𝒦_n and 𝒦_n^− do not change.) So 𝓡̂: (g₁,A₁)↦(R̂*g₁,𝗌R̂*A₁)
acts on 𝒱¹, and in the same way on 𝒱⁰ ((V,χ)↦(R̂^{-1}_*V,𝗌χ∘R̂)) and 𝒱². It maps U(1)-invariant fields to such fields and commutes with 𝖣₀ and 𝖣₁ for every N_s, because R̂*g_N=g_N, R̂*F_N=𝗌F_N and the field-equation operators are equivariant: under (g,F)↦(R̂*g,𝗌R̂*F) the left side of the Einstein equation is pulled back, and that of the Maxwell equation, with the Chern–Simons term, is pulled back and multiplied by 𝗌 (F.1). R̂ does not act on v and r, so 𝓡̂ preserves the form (C6), and the isomorphisms (G3) commute with 𝓡̂. The rotations and 𝓡₀ generate a compact group; we choose the inner products and the measure in Step 2 invariant under it. Then 𝖧_s commutes with 𝓡̂,
and Steps 1–3 hold with the U(1)-invariant fields replaced by those that are in addition odd, 𝓡̂X=−X. (The odd part of the quotient in (G3) is the quotient of the odd parts, because 𝓡̂ is an involution.) So the dimensions m_n^−(N_s) of the odd parts of (ker𝖧_s)^{U(1)} satisfy (G5), and

    m_n^−(N) = dim𝒦_n^−(N)   (n≥2),          m_1^−(N) = dim( 𝒦₁^−(N)/{𝖦(f₀)∈𝒦₁^−(N): f₀∈C^∞(S²)^{U(1)}} ).

The hypothesis of (b) says that m_n^−(N_{s₀})=0 for all n≥1. Hence for every n m_n^−(N_s)=0 outside a discrete set, and the first statement of (b) follows. The second one is Theorem F, part 1 (b), and Corollary F8. ∎

### G.3 Proof of part 2

(In G.3 the symbols ∂₁, ∂₂, φ¹, φ² are those of D.2, where ∂₁=k; the rotation of the S², called ∂₁ in F.1 and G.1, is ∂_φ here. P_L is a Legendre polynomial, (P3) a condition in (C3).)

*Step 1 (reduced system).* We use D.2 with ∂₁=k, C²=1, l=1 (other Λ<0: scaling), x∈[−1,1], and look for solutions of (D4)–(D6) with

    β=0,    Γ=e^U,  P=|k|²=e^Π,  Q=(1−x²)θ,      U, Π, θ even in x,   Φ odd in x.                                                                            (G7)

Then c̃=c+μΦ² is even and β̃=4cΦ+(4μ/3)Φ³ is odd, so the parities are consistent with the equations. The first-order constraint mentioned in D.1 is 𝒞=0,

    𝒞 := 2C²−3lΓ+Q'(U'+½Π')−½Q(U'²+U'Π'+Π'²)−P/(2Γ)−2Φ²/Γ−2QΦ'²/P−β̃²/(2ΓP²)−2c̃²/(ΓP),                                                                 (G8)

and it is automatic: (Q𝒞)'=0 modulo (D4)–(D6) (`cas`, 3); if the functions are smooth on [−1,1], 𝒞 is bounded and Q𝒞→0 at the poles, so 𝒞≡0.

*From a solution to a near-horizon geometry.* Let U,Π,Φ,θ be smooth on [−1,1] with the parities (G7), θ>0. ω'=−β̃/(ΓP²) is odd, so ω(1)=ω(−1)=:ω₀ (the ring condition of D.2), and ω−ω₀ is even and vanishes at x=±1. Q'(±1)=∓2θ(±1); put κ:=Γ√P/θ at x=±1 (the two values agree) and φ¹=z−ω₀κφ, φ²=κφ, x=cosϑ. Then

    γ = P(dz+ϖ(1−x²)dφ)²+(Γ/θ)g_{S²}+ς((1−x²)dφ)²,      ϖ:=κ(ω−ω₀)/(1−x²),    ς:=(κ²θ/(ΓP)−Γ/θ)/(1−x²),
    h = −dU+Γ^{-1}P(dz+ϖ(1−x²)dφ),     𝖥=(P−Γ)/Γ²,     F = d(rΦ/Γ dv)+Φ'dx∧dz+κ[c̃/(ΓP)+(ω−ω₀)Φ']dx∧dφ .                                               (G9)

Here r is the affine coordinate of the Gaussian null form, r=Γr' with the coordinate r' of (D1). ϖ and ς are smooth on [−1,1] because the numerators vanish at x=±1; dx, (1−x²)dφ and dx∧dφ are smooth on S², and functions that are smooth in x on [−1,1] are smooth on S². So (G9) is a smooth near-horizon geometry on H̃=ℝ_z×S² and, with z identified (possibly with a twist), on S¹×S². Here k=∂_z, so we take φ²:=z in the notation of part 1, and k^{φ²}=1. P>0 means k∦v, so q≠0 by Theorem D.
On the horizon Φ/Γ=F(∂_r,ξ)/g(∂_r,ξ) does not change if ∂_r is replaced by another transversal vector, because ι_ξF is a multiple of ξ^♭ there. So Φ/Γ is a geometric invariant, and if Φ is odd and not zero, N is not homogeneous.

*Step 2 (base point).* For Φ=0 and constant U,Π (D5), (D6) and Q''=−2+6Γ give the BTZ×S² throats: for b∈(1/4,3/4) and σ=±1

    P₀=Γ₀=½−⅔b,     c₀=σ√b Γ₀,     θ₀=1−3Γ₀=2b−½ .                                                                                                         (G10)

In the notation of C.1: z=√Γ₀φ¹ and v→v/Γ₀ give h=Γ₀^{-1/2}, and F=(c₀/Γ₀²)dx∧dφ², so 𝓑²=c₀²/Γ₀³=b/Γ₀ and H=h²/𝓑²=1/b∈(4/3,4). The sign of 𝓑 matters, and it depends on the orientation. (D3)–(D6) hold for ε^{vrxφ¹φ²}<0, (C2) and (C3) for ε^{vrzϑφ}<0 (see C.1, D.1). As x=cosϑ, (v,r,x,φ¹,φ²) and (v,r,z,ϑ,φ) have the same orientation; so both conventions agree, F=−(c₀/Γ₀²)sinϑ dϑ∧dφ², and 𝓑 has the sign of −c₀: *h/𝓑=−σ√H in the conventions of part C.*
Linearising (D4) at (G10) gives (θ₀(1−x²)Φ')'=−νΦ with ν:=4b+1+2μσ√b. We choose b such that Φ=P₃(x) (Legendre polynomial) is a solution, 12θ₀=ν, i.e.

    μσ = (20b−7)/(2√b),       or      7H+2μσ√H=20 .                                                                                                         (G11)

The right side of the first equation increases from −2 to 8/√3 for b from 1/4 to 3/4. So for −2<μσ<8/√3 there is exactly one b. (μ=2λ/√3; so this covers |λ|<4: both signs of σ for |λ|<√3, one sign for √3≤|λ|<4.) For |λ|=1, squaring gives 147H²−856H+1200=0, H=(428±8√106)/147=3.4718…, 2.3512…, one root for each sign of σ.

*Step 3 (the branch).* Write Φ=sΨ, Ψ=P₃+ψ, ∫_{−1}^1ψP₃dx=0. With c̃=c+μs²Ψ², β̂:=4c+(4μ/3)s²Ψ², (D4)–(D6) read (QU')'=𝓡_U, (QΠ')'=𝓡_Π, (QΨ'/P)'=𝓡_Ψ,

    𝓡_U = −2+2Γ+P/Γ+(8/3)s²Ψ²/Γ+(4/3)𝖢,      𝓡_Π = s²Ψ²β̂²/(ΓP²)+2Γ−P/Γ−(4/3)s²Ψ²/Γ−4s²(1−x²)θΨ'²/P+(4/3)𝖢,
    𝓡_Ψ = −Ψ[c̃β̂/(ΓP²)+1/Γ+2μc̃/(ΓP)],        𝖢 := s²(1−x²)θΨ'²/P+c̃²/(ΓP) .

Let p≥6 and let C^p_± be the even and odd functions in C^p([−1,1]). A function G∈C^{i+1}([−1,1]) with G(±1)=0 is (1−x²) times a function in C^i([−1,1]), with bounds. So 𝖵[R]:=(1−x²)^{-1}∫_{−1}^xR is a bounded operator from {R∈C^i: ∫_{−1}^1R=0} to C^i, and θ[U]:=(1−x²)^{-1}∫_x^1∫₀^y(2−6e^{U(t)})dt dy∈C^{p+1}_+ (then Q=(1−x²)θ solves Q''=−2+6Γ, Q(±1)=0) depends analytically on U∈C^p_+.
Put R^∘:=R−½∫_{−1}^1R. The system, together with smoothness at the poles, is equivalent to

    ∫𝓡_U=0,  U−U(0)−∫₀^xθ^{-1}𝖵[𝓡_U^∘]=0;      ∫𝓡_Π=0,  Π−Π(0)−∫₀^xθ^{-1}𝖵[𝓡_Π^∘]=0;      Ψ−∫₀^xPθ^{-1}𝖵[𝓡_Ψ]=0                                         (G12)

for X=(U,Π,ψ,c)∈C^p_+×C^p_+×{ψ∈C^p_−: ∫ψP₃=0}×ℝ. (𝓡_U, 𝓡_Π are even and 𝓡_Ψ is odd in x. So ∫𝓡_Ψ=0, 𝖵[𝓡_Ψ] is defined, and the left sides have the parities stated next.) They define a real-analytic map 𝓕(X,s), defined near X₀=(lnΓ₀,lnΓ₀,0,c₀), s=0, with values in (ℝ×{η∈C^p_+: η(0)=0})²×C^p_−, and 𝓕(X₀,0)=0. (For the last component: 𝖵[P₃]=−P₃'/12.) The derivative D_X𝓕(X₀,0) is a compact perturbation of the isomorphism (u,π,ψ,ĉ)↦(u(0),u−u(0),π(0),π−π(0),ψ+ĉP₃),
because 𝓡_U, 𝓡_Π vanish at X₀ and R↦∫₀^x𝖵[R] gains one derivative (𝓡_U, 𝓡_Π∈C^{p−1} contain Ψ' only with the factor s², so ψ' does not occur in the derivative at s=0). In the last component 𝓡_Ψ≠0 at X₀, so the variations of P and θ^{-1} contribute, too; δP and δθ[u] are multiplied by the smooth function 𝖵[P₃] and integrated, which gains one derivative. So D_X𝓕(X₀,0) is an isomorphism if it is injective.
*Injectivity.* An element (u,π,ψ,ĉ) of the kernel satisfies (`cas`, 4)

    (θ₀(1−x²)u')' = 2Γ₀u+(π−u)−(4/3)b(u+π)+κ₀ĉ,     (θ₀(1−x²)π')' = 2Γ₀u−(π−u)−(4/3)b(u+π)+κ₀ĉ,       κ₀:=(8/3)σ√b/Γ₀ .                             (G13)

The difference w=u−π satisfies θ₀((1−x²)w')'=−2w. An even solution that is bounded at x=±1 is zero unless 2/θ₀=J with J=j(j+1), j≥2 even, i.e. H=4J/(4+J), which is rational. For |λ|=1 H is irrational; so w=0. Then θ₀[((1−x²)u')'+2u]=κ₀ĉ, because 2Γ₀−(8/3)b=−2θ₀; so u−κ₀ĉ/(2θ₀) is an even bounded solution of Legendre's equation of degree 1, hence zero. So u=π is constant, and (u,π,ĉ) is
the tangent vector ḃ∂_b(lnΓ₀,lnΓ₀,c₀) of the curve (G10) with ḃ=ĉ/(dc₀/db), dc₀/db=σ(¼−b)/√b≠0. Along (G10) the function Ψ=P₃ satisfies (QΨ'/P)'−𝓡_Ψ=Γ₀^{-1}(ν−12θ₀)P₃; so the linearisation of the last equation is

    θ₀((1−x²)ψ')'+12θ₀ψ = −ḃ·∂_b(ν−12θ₀)·P₃ ,       ∂_b(ν−12θ₀)=4+μσ/√b−24=−10−7/(2b)≠0      (by (G11)).                                               (G14)

Multiplication by P₃ and integration gives ḃ=0, so ĉ=0, u=π=0, and ψ is an odd bounded solution of Legendre's equation of degree 3, ψ∈ℝP₃; ∫ψP₃=0 gives ψ=0. ∎(injectivity)

By the analytic implicit function theorem there is a real-analytic curve s↦X(s)∈C^p, |s|<s₁, with 𝓕(X(s),s)=0. Each solution is C^∞ on [−1,1]: if U,Π,Ψ∈C^i, then θ∈C^{i+1}, Ψ'=Pθ^{-1}𝖵[𝓡_Ψ]∈C^i, so Ψ∈C^{i+1}, 𝓡_U,𝓡_Π∈C^i and U',Π'∈C^i, so U,Π∈C^{i+1}. By Step 1 we get near-horizon geometries N_s, and by (G9) they form a real-analytic family (p≥6; division by 1−x² costs one derivative).
For s≠0 Φ=s(P₃+ψ)≠0, so N_s is not homogeneous. (N_{−s} is the image of N_s under (x,φ²)→(−x,−φ²).)

*Step 4 (the base point is not exceptional for |λ|=1).* By the table in C.4 all elements of all 𝒦_n(N₀), n≥1, are gauge modes if none of the conditions (C3), (CS0) holds; for n=1, ℓ=0 the kernel is then spanned by the first-order part of (C5), which is the tilt mode. Units 𝓑=1. By (G11) and h=−σ√H (Step 2)

    μh = (7H−20)/2      at every base point,                                                                                                                 (G15)

so all these conditions become polynomial equations for H with rational coefficients. For |λ|=1 H is a root of 147H²−856H+1200, which is irreducible over ℚ (discriminant 64·424). So H is irrational, and for rational numbers c₀,c₁,c₂

    c₂H²+c₁H+c₀=0      ⟺      400c₂=49c₀  and  150c₁=−107c₀ .                                                                                               (G16)

Let n,ℓ≥1; Y:=ℓ(ℓ+1) is an even integer ≥2, and T:=n(n+1)≥2.
 * (P1), (P2), (CS0) read H(n(n−1)+Y/2)=2Y, H((n+1)(n+2)+Y/2)=2Y, and H(n+7)=20 or H(6−n)=20. None of them holds for an irrational H.
 * (P3): c₂=a(a−1), c₁=4Y(1−a)−(4/3)T, c₀=4Y(Y−2) with a:=T+Y/2. So (G16) reads 25T(T+Y−1)=6Y(Y−2) and 25T(3Y+1)=16Y(Y−2). For Y=2 this gives T=0, a contradiction. For Y>2 division gives 8(T+Y−1)=3(3Y+1), i.e. T=(Y+11)/8, and then 53Y²−1106Y−275=0, which is impossible for an even integer Y.
 * (CS) is q(hm)=0 with m=n or m=−(n+1), so m is an integer different from 0 and −1. Here c₂=Y²/4+Y(m²+(7/2)m−½)+m(m²−1)(m+7), c₁=−2Y²−4Y(m²+6m−1)−20m(m²−1), c₀=4Y(Y−2+10m), and (G16) reads

        6Y²−(25m²−35m+12)Y−25m(m²−1)(m+7)=0,       16Y²−(75m²−85m+32)Y−375m(m²−1)=0 .                                                                        (G17)

   Eight times the first minus three times the second equation is 25m(m+1)[Y−(m−1)(8m+11)]=0. So Y=(m−1)(8m+11), and then the second equation is 8(m−1)(53m³+159m²−72m−286)=0. m=1 would give Y=0. The cubic polynomial has no integer root: it is −146 at m=1, 630 at m=2 and increasing for m≥1, 70 at m=−2, −70 at m=−3 and increasing for m≤−3.

(`cas`, 5, checks these formulas. For m=−1, Y=12 all three coefficients c_i in (CS) vanish. This is n=0, ℓ=3: the tangent vector of the branch, which exists at every base point. With the other sign of h it would appear at m=+1, i.e. as a mode with n=1; so the sign of h/𝓑 in Step 2 matters. It is confirmed by the kernel of 𝖬(0,3), `cas`, 6, and by the numerical exponents in G.5.)
So (i) and (ii) hold for N₀. (The same is true if P₃ is replaced by P_L with L=5,7,9. With J=L(L+1) one has ν=Jθ₀ in place of (G11), μσ=(J(2b−½)−4b−1)/(2√b), and at such a point ∂_b(ν−Jθ₀)=2−J−(J+2)/(4b)≠0 replaces (G14); `cas`, 4 and 5.)

*Step 5 (other λ).* By (G15) each of the conditions (C3), (CS0) for given n,ℓ, and each condition H=4J/(4+J), is a polynomial equation for H, which is not satisfied for |λ|=1. So it is not an identity and has finitely many solutions. Hence all solutions together form a countable set of values of H. By (G11) H determines μσ, hence |λ|=(√3/2)|μσ|; let 𝒫 be the countable set of all λ obtained in this way. For λ∉𝒫, |λ|<4, Steps 1–4 apply with the choice of σ for which −2<μσ<8/√3 (both choices if |λ|<√3).
(0∈𝒫: for λ=0 one has H=20/7, and (P1) holds for n=3, ℓ=5.) ∎

### G.4 Proof of part 3

*Step 1 (the branch).* We use the notation of G.3 with σ=1. For Φ=0, β=0 one has c̃=c, β̃=0, ω'=0, and λ drops out of (D3)–(D6). With C²=l=1, Γ=e^U and P=|k|²=Γe^{−W} they read (cf. F.5)

    Q''=−2+6Γ,      (QU')'=𝓡_U:=−2+2Γ+e^{−W}+(4/3)c²e^{W}/Γ²,      (QW')'=2(e^{−W}−1).                                                                     (G18)

Let U, W be smooth and even on [−1,1], Q=(1−x²)θ, θ>0, and c≠0. As in G.3, Step 1, 𝒞=0 holds automatically, and (G9), now with ω=ω₀, ϖ=0, Φ=0, gives a smooth near-horizon geometry with sections S¹×S² for every λ:

    γ=P dz²+(Γ/θ)g_{S²}+ς((1−x²)dφ)²,      h=−dU+Γ^{-1}P dz,      𝖥=(P−Γ)/Γ²=(e^{−W}−1)/Γ,      F=κc/(ΓP) dx∧dφ .

So F∧F=0; P>0, i.e. k∦v; and q∝∫c/(ΓP)dx≠0. If this geometry is homogeneous, then div h=−ΔU (k is a Killing field of γ and k(Γ)=0) and 𝖥 are constant; the integral of ΔU over S¹×S² is 0, so U is constant, and then W is constant.

For W=0 we get the throats (G10), with σ=1. The linearisation of the third equation at such a throat is θ₀((1−x²)W')'=−2W. It has the solution P_L if 2/θ₀=J:=L(L+1), i.e. b=¼+1/J, H=1/b=4J/(4+J). We take L=8: J=72, H=72/19, Γ₀=35/108, θ₀=1/36.

Write W=sΩ, Ω=P₈+ψ, ∫_{−1}^1ψP₈dx=0, and 𝓡_Ω:=2(e^{−sΩ}−1)/s=−2Ω+sΩ²−…, which is analytic in (s,Ω). As in G.3, Step 3, the system together with smoothness at the poles is equivalent to

    ∫𝓡_U=0,  U−U(0)−∫₀^xθ^{-1}𝖵[𝓡_U^∘]=0;      ∫𝓡_Ω=0,  Ω−Ω(0)−∫₀^xθ^{-1}𝖵[𝓡_Ω^∘]=0,          θ=θ[U],                                                   (G19)

for X=(U,ψ,c)∈C^p_+×{ψ∈C^p_+: ∫ψP₈=0}×ℝ. The left sides define a real-analytic map near X₀=(lnΓ₀,0,c₀), s=0, with values in (ℝ×{η∈C^p_+: η(0)=0})², which vanishes at (X₀,0). Its derivative with respect to X at (X₀,0) is a compact perturbation of the isomorphism (u,ψ,ĉ)↦(u(0),u−u(0),ζ(0),ζ−ζ(0)), ζ:=ψ+ĉP₈. (As in G.3; 𝓡_Ω=−2P₈≠0 at X₀, so the variation of θ^{-1} contributes, but δθ[u] gains two derivatives, and the terms with ĉ have finite rank.) It is injective: let (u,ψ,ĉ) be in the kernel. W does not contribute to the first equation, because its
variation sψ vanishes at s=0. So, as in G.3, θ₀[((1−x²)u')'+2u]=κ₀ĉ, u is constant, and (u,ĉ)=ḃ∂_b(lnΓ₀,c₀) with ḃ∈ℝ. As θ₀=2b−½ along (G10), the last two components of (G19) give

    θ₀[((1−x²)ψ')'+72ψ] = −2ḃ((1−x²)P₈')' = 144ḃP₈ .

Multiplication by P₈ and integration gives ḃ=0. So ĉ=0, u=0, and ψ is an even bounded solution of Legendre's equation of degree 8, ψ∈ℝP₈; ∫ψP₈=0 gives ψ=0. By the analytic implicit function theorem there is a real-analytic curve s↦X(s), |s|<s₁. As in G.3 the solutions are C^∞ on [−1,1] and give a real-analytic family N_s. For s≠0 W is not constant, because ∫WP₈=s∫P₈²≠0; so N_s is inhomogeneous.

*Step 2 (odd modes of N₀).* Let 𝓡 be the rotation of the S² by the angle π about a horizontal axis, (x,φ,z)↦(−x,−φ,z). It preserves the orientation, and it preserves g and F of N_s, because U,W,θ,ς are even in x and F is an even function times dx∧dφ. So it is a reflection of all N_s with 𝗌=+1, for every λ. For N₀ it is the reflection 𝓡₁ of F.4, which multiplies the harmonics of degree ℓ by (−1)^ℓ; so 𝒦_n^−(N₀) is the part of 𝒦_n(N₀) with odd ℓ. (There is a second reflection of all N_s, 𝓡₂: (x,φ,z)↦(−x,φ,z) with 𝗌=−1. The hypothesis of part 1 (b) holds for it, too, for the same λ: by F.4 the 𝓡₂-odd modes are those of the first sector with odd ℓ and those of the second one with even ℓ; Step 3 excludes (CS) for all ℓ≥1, and (CS0), Hn=−2μh or H(n+1)=2μh, does not hold if μh=0 or μh∉ℚ. So N_s is excluded unless s lies in both exceptional sets.)
By the table in C.4 the kernel for given n and ℓ≥1 is zero for n≥2 and spanned by the gauge mode 𝖦(Y_ℓ) for n=1, if none of the conditions (P1), (P2), (P3), (CS) holds. (As in Step 4 of C.4, an element of 𝒦₁^− that is a gauge mode for each ℓ is 𝖦(f₀) with a smooth f₀.) So we have to show that these conditions have no solution with n≥1 and an odd ℓ.

*Step 3 (arithmetic, `cas`, 8).* Units 𝓑=1. H=72/19, 4−H=4/19, K=2Y/19 with Y=ℓ(ℓ+1); a:=2ℓ+1≥3, T:=n(n+1), b:=2n+1≥3 (in this step a and b have this meaning).
 * (P1) is Y=36n(n−1), (P2) is Y=36(n+1)(n+2). Both are of the form (6m−a)(6m+a)=35, with m=2n−1 and m=2n+3. As 35=1·35=5·7, (m,a)=(3,17) or (1,1). So (P1) holds only for n=2, ℓ=8, and (P2) never.
 * (P3) is (36T−Y)²=1752T+2Y. Put a=6b+j; j is odd, and u:=(j²+31)/8 is an integer. The equation becomes

        3(3j²−152)b²+12jub+4u²+455=0 .                                                                                                                       (G20)

   For j≥9 the left side is positive. It is also positive for j=−J, J≥13: here b≥(J+3)/6 because of a≥3; at b=(J+3)/6 the left side is (J−3)(J+9)(3J²+18J−713)/48>0, and it increases for larger b, because its minimum is at b=J(J²+31)/(4(3J²−152))<(J+3)/6. For the other values of j it is −15(b∓57)(b±1) (j=±7), −21(b±1)(11b∓31) (j=±5), −15(b±1)(25b∓37) (j=±3), 21(b−1)(13b−59) (j=−9), or a polynomial without rational roots (j=±1, −11). As b≥3, the only solution is j=7, b=57, i.e. n=28, ℓ=174.
 * (CS) is q(hm)=0 with m=n or m=−(n+1). We have q(hm)=A+μh·m·B, where A is the value for μ=0 and B=2H(m²−1)−2K. If B=0, then K=H(m²−1), and A=−4K≠0. So there is no solution if μh is irrational. As (μh)²=96λ²/19, this is the case if λ√(96/19)∉ℚ; and 96/19 is not the square of a rational number, so every rational λ≠0 has this property. For λ=0 the condition is A=0, that is
   (36m²−Y)²=1296m²+2Y, where we may take m≥1. Put a=12m+j; j is odd, and τ:=(j²−1)/8 is an integer. The equation becomes

        9(j²−38)m²+3j(2τ−1)m+τ(τ−1)=0 .                                                                                                                      (G21)

   The left side is positive for j≥7. It is also positive for j=−J, J≥11: here m≥(J+3)/12; at m=(J+3)/12 the left side is (J+3)²(J²+6J−151)/64>0, and it increases for larger m, because its minimum is at m=J(J²−5)/(24(J²−38))<(J+3)/12. For the other values of j the polynomial is −3m(111m±1) (j=±1), −9m(29m∓1) (j=±3), −3(39m²∓25m−2) (j=±5), 3(33m²−77m+10) (j=−7), 9(43m²−57m+10) (j=−9); the last three have the discriminants 937, 4609 and 1529, which are not squares. So there is no solution.

So (P1)–(P3) hold only for even ℓ, and (CS) never. ∎ (The two solutions with even ℓ are the reason why part 1 (a) cannot be applied with s₀=0.)

### G.5 Numerical check and scope

*The families of part 2.* `thmG_families.py num` computes members of the branches for λ=1 by collocation, checks the 5D field equations (residual ≤3·10⁻⁹) and determines the exponents as in F.5 (N=36 and 40):

| λ=1 | s | Γ | even exponents next to n = 1, 2, 3, 4, 5 | odd exponents next to n = 1, 2, 3, 4, 5 |
|---|---|---|---|---|
| σ=+1 (H=2.3513) | 0 (exact) | 0.2165 | 0.86659, 2.03416, 2.97996, 4.11022, 4.99678 | 0.96523, 2.06999, 2.95916, 4.10236, 4.99624 |
| | 0.02 | 0.2129…0.2172 | 0.86729, 2.03800, 2.98444, 4.11735, 5.00376 | 0.96753, 2.07391, 2.96075, 4.10560, 5.00377 |
| | 0.04 | 0.1980…0.2203 | 0.86989, 2.05403, 3.00258, 3.88161, 5.03247 | 0.97625, 2.08963, 2.96743, 4.11930, 5.00406 |
| σ=−1 (H=3.4719) | 0 (exact) | 0.3080 | 0.97205, 1.98077, 3.02463, 3.98067, 5.02106 | 0.94908, 2.01382, 3.10215, 3.95410, 4.99878 |
| | 0.05 | 0.3060…0.3084 | 0.97638, 1.98839, 3.02910, 3.98639, 5.02868 | 0.94953, 2.01609, 3.10634, 3.96469, 5.00887 |
| | 0.08 | 0.3027…0.3090 | 0.98318, 2.00024, 3.03636, 3.99559, 5.04099 | 0.95029, 2.01980, 3.11315, 3.98141, 5.02521 |
| | 0.10 | 0.2995…0.3096 | 0.98950, 2.01107, 2.97048, 4.00439, 5.05280 | 0.95107, 2.02342, 2.89480, 3.99706, 4.98206 |

(even/odd: under the reflection x→−x, A→−A of N_s; the entry next to n=1 does not include n=1 itself. For s=0 the values are the exact roots of (C3), (CS0) with h/𝓑=−σ√H; the numerical values for s≠0 tend to them, which confirms the sign used in Step 4: with the other sign there would be an even exponent 1.00000 with a mode that is not a gauge mode. In (0.4, 5.6) the same exponents are found at both resolutions, 35 to 78 for each parity, with one or two exceptions (values close to another one, found at one resolution only; their number depends on the machine).) At n=1 the kernel with Γ^{1/2}S₁=const
consists of one even mode, the tilt. The exponents move continuously with s. Some of them pass through integers: for σ=−1 an even one passes through n=2 at s≈0.0795, for σ=+1 an even one and an odd one pass through n=5 between s=0 and s=0.02. So the set Z is not empty, and the theorem cannot be improved to all s by this method. (x→−x, A→−A is a reflection of N_s in the sense of F.1. So for *rings* only the odd exponents matter, by Theorem F, part 1 (b); the odd one that passes through n=5 is the relevant example.)

*The family of part 3.* `thmG_families.py mag` does the same for this family (N=48 and 56, 5D residual ≤1·10⁻⁸). Even and odd refer to 𝓡 of G.4, i.e. to the parity of ℓ if s=0. c is positive in the orientation of D.1, so λ=1 and λ=−1 are different cases. For s=0.02 one has Γ∈[0.3232,0.3262], |k|²/Γ∈[0.980,1.008], for s=0.05 Γ∈[0.3218,0.3293], |k|²/Γ∈[0.951,1.021]:

| λ | s | even exponents next to n = 1, 2, 3, 4, 5 | odd exponents next to n = 1, 2, 3, 4, 5 |
|---|---|---|---|
| 0 | 0 (exact) | 1.00913, 2.00000, 2.97735, 3.96376, 5.03878 | 0.99080, 1.92935, 3.09455, 4.07751, 5.06450 |
| | 0.02 | 1.00864, 1.99904, 2.97598, 3.96190, 5.03573 | 0.99021, 1.92777, 3.09263, 4.07575, 5.06227 |
| | 0.05 | 1.00794, 1.99757, 2.97393, 3.95913, 5.03104 | 0.98981, 1.92531, 3.08964, 4.07311, 5.05894 |
| 1 | 0 (exact) | 0.96644, 2.00000, 3.02052, 4.00726, 4.99978 | 0.99080, 1.98138, 2.95473, 4.02321, 5.00944 |
| | 0.02 | 0.96649, 1.99904, 3.01941, 4.00567, 4.99771 | 0.99021, 1.98050, 3.04402, 4.02081, 5.00655 |
| | 0.05 | 0.96657, 1.99757, 3.01781, 4.00334, 4.99465 | 0.98981, 1.97918, 3.04109, 4.01711, 5.00212 |
| −1 | 0 (exact) | 0.96644, 2.00000, 3.00726, 3.99978, 4.99498 | 0.99080, 2.03693, 2.98138, 4.00944, 5.00021 |
| | 0.02 | 0.96649, 1.99904, 3.00639, 3.99845, 4.99318 | 0.99021, 2.03598, 2.97990, 4.00726, 4.99756 |
| | 0.05 | 0.96657, 1.99757, 3.00515, 3.99650, 4.99052 | 0.98981, 2.03453, 3.01885, 4.00391, 4.99349 |

(In (0.4, 5.6) there are 115 to 125 exponents of each parity that are found at both resolutions, and 3 to 11 that are found at the finer one only; 5.03104 for λ=0, s=0.05 is one of the latter. A referee confirmed all 90 entries with an independent discretisation, `reviews/review_G2_1.md`.) The even exponent n=2, ℓ=8 of the throat moves away from 2 at first order in s, by about −0.048s. For λ=−1 an odd exponent passes through n=5 at s≈0.0016; so Z^− is not empty in general. (This member is excluded all the same: the mode is even under the second reflection 𝓡₂ of G.4, and the referee found no 𝓡₂-odd exponent at an integer n≤6 for it. This is numerical.)

*What part G does not cover.* It needs one member of the family with known exponents. (a) For the zero-dipole horizons of part B no such member is known, and k∥v. For |λ|<1 they are treated in part H, where the exponents are followed from a limit in which all of them are integers. For |λ|=1 a curve of them is treated in part M; there a complex value of the parameter takes the place of the member with known exponents. (b) The other branches of the family Φ=β=0. The branch that starts with P_L has H=4J/(4+J), J=L(L+1), and (P1) reads (J/2)n(n−1)=ℓ(ℓ+1) there. It always has the solution n=2, ℓ=L. If J/2 is a square, as for L=8 (J/2=36), it is of the form treated in G.4. If not, it is a Pell equation; e.g. for L=2 it has infinitely many solutions, also with odd ℓ (n=6, ℓ=9), and one would have to follow infinitely many exponents to first order in the amplitude.
(c) The countable sets Z themselves. (d) We do not know whether every near-horizon geometry with k∦v is connected with a homogeneous one by an analytic family.
