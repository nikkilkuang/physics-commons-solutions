## H. Zero dipole charge: for λ=0 and for all but countably many |λ|<1, all but countably many of the horizons of Theorem B belong to no smooth ring in global AdS5

Part G needs one member of a family for which all odd modes of integer order are gauge modes. For the zero-dipole horizons of part B no such member is known, and at the starting point of the branch of Theorem B, the throat of the extreme Kerr string (Λ=0, no Maxwell field), *all* exponents are integers. But there the linearised equations can be solved in closed form with Legendre polynomials, and one can compute how the exponents move when the electric charge is
switched on (ε>0). We show for λ=0 that every odd mode leaves the integers, except for the tilt, which is a gauge mode. By analyticity in λ this carries over to all λ∈(−1,1) outside a countable set.

### H.1 Statement

As in part B we take ∂₁=k=v; so ∂₁ is the generator that vanishes at the poles, as in F.1. Let N_{ε,λ} be the near-horizon geometry of Theorem B with C²=1, k¹=1, x±=±1, F(0)=¼ (that is g=1 in B.2) and Φ(0)=ε; Λ=−l(ε,λ). (Other values of g follow by scaling, so every Λ<0 occurs.) With ω(0)=a₂(0)=0 the functions ω, a₂ are odd in x, while Γ,F,Q,Φ are even. So

    𝓡: (x,φ¹,φ²) ↦ (−x,φ¹,−φ²)

is a reflection of N_{ε,λ} (F.1) with 𝗌=+1, for every λ; it preserves the orientation. The tilt 𝖦(φ²) is *odd* under 𝓡.

**Theorem H.** *There are a positive continuous function ε₀ on (−1,1), a countable set 𝒮⊂(−1,1) with 0∉𝒮, and for every λ∈(−1,1)∖𝒮 a countable set Z_λ⊂(0,ε₀(λ)) with the following property: for λ∈(−1,1)∖𝒮 and ε∈(0,ε₀(λ))∖Z_λ all odd modes of N_{ε,λ}, of all orders n≥1, are gauge modes. Such a geometry N_{ε,λ} is not the near-horizon geometry of a regular extremal ring (F.1), in particular not of a smooth extremal black ring in global AdS5 (F.6).
For λ∈(−1,1)∖𝒮, in particular for λ=0, there is moreover for every n an ε_n(λ)>0 such that for 0<ε<ε_n(λ) all odd modes of order n of N_{ε,λ} are gauge modes.*

So in pure Einstein–Maxwell theory, and for all other |λ|<1 outside a countable set, the following holds for each fixed Λ<0: for all but countably many values of the parameter ε∈(0,ε₀(λ)) (and any period and twist of φ²) the smooth near-horizon geometry with sections S¹×S² and zero dipole charge that Theorem B provides is not realised by a smooth ring in global AdS5. For fixed λ∉𝒮 the same holds along every real-analytic continuation of the curve ε↦N_{ε,λ} to larger ε, as long as Λ<0 (Step 3 below uses only that the parameter runs through an interval).

*Not covered:* (a) The exceptional values of ε and λ. For λ=0 exceptional values of ε exist and are dense in (0,ε₀(0)), and ε_n(0)→0 for n→∞ (H.9). So with the odd modes of 𝓡 alone no interval of ε can be excluded completely. (For λ=0 there is a second reflection; whether it helps is known only numerically, see the end of H.9.) At an exceptional ε a smooth ring is not constructed; Theorem F only says that it would have to carry an odd mode of integer order. (b) |λ|=1: for the horizons of Theorem B2 we know of no limit in which the exponents are known exactly; they are treated in part M by a different method (with computer assistance). (c) Asymptotically *locally* AdS5 ends: Theorem F, part 2, needs the even modes, too, and in the zero-dipole examples of F.5 there is an even mode of order 1 that is not a gauge mode (numerical).

*Relation to the literature.* That the stationary axisymmetric deformations of the extreme Kerr throat have integer exponents and are given by Legendre polynomials, and that these exponents become non-integer when the throat is deformed, was found by Horowitz, Kolanowski, Remmen and Santos (arXiv:2303.07358) for four-dimensional Kerr with higher-derivative corrections (first-order shifts for given ℓ). Here the throat is that of the Kerr *string* and the deformation is an electric charge together with Λ<0 in the two-derivative theory; the leading shifts are of second to fourth order in ε, they are needed for all n at once, and the conclusion concerns rings in global AdS5.

*Checks:* `code/thmH_zero_dipole.py red`, `cas`, `sign` (exact computer algebra; "red", "cas", "sign" below), `code/thmH_numerics.py` (H.8, H.9).

### H.2 Reduction to λ=0 and fixed order

*Step 1 (two parameters).* The map 𝓕 of B.2 is polynomial in μ, and D_X𝓕(X₀,0) does not depend on μ. So the analytic implicit function theorem gives an open set U={(ε,λ): |λ|<1, |ε|<ε₀(λ)} and a real-analytic map (ε,λ)↦(l,ζ,η,φ) on U, which for each λ is the curve of B.2; the positive continuous function ε₀ is chosen so small that Γ,F,θ>0 and, for ε≠0, l>0 (by (B0)). Every step of the smoothness argument in B.2 is composed of bounded linear operators, products, exponentials and inverses in the
Banach algebras C^m([−1,1]); so this map is real-analytic with values in C^m, for every m, on the same U. As in G.3, Step 1, put x=cosϑ and φ¹=κϕ with κ:=Γ√F/θ at x=±1 (ϕ has the period 2π), and let 𝗉=(1−x²)θ/(ΓF). With the affine coordinate r of F.1

    γ = (Γ/θ)g_{S²}+ς((1−x²)dϕ)²+2κω𝗉 dϕdφ²+(F+𝗉ω²)(dφ²)²,          ς:=(κ²θ/(ΓF)−Γ/θ)/(1−x²),
    h = −dlnΓ+(𝗉/Γ)(κdϕ+ωdφ²),       𝖥=(𝗉−Γ)/Γ²,       (field strength) = d(rΦ/Γ dv)+κΦ'dx∧dϕ+a₂'dx∧dφ²,

and all frame components are real-analytic maps from U into C^m(S²), for every m.

*Step 2 (multiplicities).* Steps 1–3 and 5 of G.2 remain valid if the parameter s is replaced by (ε,λ)∈U and Λ, λ depend on the parameters: the coefficients of 𝖣₁ are polynomials in Λ and λ, too, and k∦v is used only in Step 4. So near every point of U the number m_n^−(N_{ε,λ}) is the dimension of the kernel of a matrix that depends real-analytically on (ε,λ). As U is connected, there is an integer m_n^{gen} with m_n^−≥m_n^{gen} on U such that

    E_n := {(ε,λ)∈U: m_n^−(N_{ε,λ})>m_n^{gen}}

is closed and locally the set of common zeros of finitely many real-analytic functions which do not all vanish identically. For fixed λ, m_n^−(N_{ε,λ}) is constant except for a discrete set of values ε∈(−ε₀(λ),ε₀(λ)). In H.3–H.7 we prove:

    for λ=0 and every n≥1 there is ε_n>0 with   m_n^−(N_{ε,0})=0 (n≥2),   m_1^−(N_{ε,0})≤1      for 0<|ε|<ε_n .                                              (H1)

*Step 3 ((H1) implies Theorem H).* By (H1) m_n^{gen}=0 for n≥2 and m_1^{gen}≤1. Moreover m_1^{gen}=1: for every λ∈(−1,1) the class of the tilt 𝖦(φ²) in 𝒦₁^−/{𝖦(f₀)∈𝒦₁^−} is not zero for small |ε| (this is shown at the end of this step; the geometry at ε=0 does not depend on λ). So m_1^−≥1 on a non-empty open subset of U, while E₁ has no interior points. Let 𝒮_n be the set of all λ∈(−1,1) with (ε,λ)∈E_n for all |ε|<ε₀(λ). By (H1) 0∉𝒮_n. *𝒮_n has no accumulation point in (−1,1):* let λ_j→λ_*∈(−1,1) with λ_j∈𝒮_n∖{λ_*}, and let f be one of the functions that define E_n near (0,λ_*), not identically zero there. For every small ε the function f(ε,·) vanishes at λ_j for all large j, so it vanishes identically near λ_*; hence f=0 near (0,λ_*), a contradiction.
So 𝒮:=⋃_n𝒮_n is countable. Let λ∉𝒮. For every n the values ε with (ε,λ)∈E_n form a discrete closed subset of (−ε₀(λ),ε₀(λ)): m_n^−(N_{ε,λ}) is constant outside such a set, and if this constant were larger than m_n^{gen}, the whole line would lie in the closed set E_n, i.e. λ∈𝒮_n. For all other ε we have 𝒦_n^−(N_{ε,λ})=0 if n≥2, and for n=1 the space 𝒦₁^−/{𝖦(f₀)∈𝒦₁^−} has dimension ≤1. It is spanned by the class of the tilt 𝖦(φ²), unless this class is zero. If 𝖦(φ²)=𝖦(f₀), then S₁[𝖦(φ²−f₀)]=0; as k^{φ²}=0, this says (Qf₀')'=0 (see (G6)), so Qf₀'=0 and f₀ is constant, hence 𝖦(φ²)=0.
But 𝖦(φ²) depends analytically on ε, and for ε=0 its component −2∇_x∇_{φ²}φ²+h_x=(ln(F/Γ))'=−2x/(1+x²) does not vanish. So, for every λ∈(−1,1), the class of 𝖦(φ²) is zero only for a discrete closed set of ε, which does not contain 0. Outside the union Z_λ of these countably many sets all odd modes are gauge modes. The second statement of the theorem is Theorem F, part 1 (b), with Corollary F8. The last one holds because for each n only two of these sets matter, and they have no accumulation point at ε=0. ∎

*Step 4 (curves of modes).* From now on λ=0; so ω=a₂=0 and l=ε⁴/9+O(ε⁶). Write N_ε:=N_{ε,0}, |ε|<ε₀. There are further symmetries: P_x: x↦−x and P₂: φ²↦−φ² leave metric and field invariant (they reverse the orientation, which is allowed for λ=0). As in G.2, Step 5, all spaces and the operators split into the four sectors (p_x,p₂)=(±,±) (here and below the inner products in 𝖧 are chosen invariant under P_x, P₂ and under (g₁,A₁)↦(g₁,−A₁)), and since 𝓡=P_xP₂,

    m_n^− = m_n^{(+,−)}+m_n^{(−,+)} .                                                                                                                          (H2)

Moreover P_F: (g₁,A₁)↦(g₁,−A₁) maps ker𝖣₁(N_ε) onto ker𝖣₁(N_{−ε}), because Φ is odd and Γ,F,Q,l are even in ε (B.3). Let σ be one of the two sectors in (H2), and suppose that m_n^σ(N_ε)>0 for a sequence of values ε≠0 that tends to 0. With the notation of G.2, Step 3 (s_*=0), the matrix (1−𝖯R_ε)|_{im𝖯} is singular for these ε, so its determinant vanishes identically. Hence there is a convergent power series c(ε) with values in im𝖯, (1−𝖯R_ε)c(ε)=0, c(0)≠0
(solve the linear system over the field of convergent Laurent series and multiply by a power of ε). Then X(ε):=R_εc(ε) satisfies

    𝖣₁(N_ε)X(ε)=0,      X(ε)=X₀+εX₁+ε²X₂+… ,      X₀=c(0)∈ker𝖧(N₀)∖{0},   so X₀∉im𝖣₀(N₀) .                                                                 (H3)

(R_ε is analytic in ε near 0 with values in the bounded operators H^s→H^{s+4}, for every s; so the X_j are smooth and the series converges in C^m(S²), for every m, if |ε| is small.) At least one of the curves X(ε)±P_FX(−ε) has the same properties (their values at ε=0 lie in ker𝖧(N₀), and not both are zero). So we may assume P_FX(−ε)=ϵX(ε), ϵ=±1: for ϵ=1 the metric part of X contains only even powers of ε and the potential only odd ones, for ϵ=−1 it is the other way round. To prove (H1) we show

 * for σ=(+,−), n≥2, and for σ=(−,+), n≥1, there is no curve (H3);
 * m_1^{(+,−)}(N₀)≤1, which implies m_1^{(+,−)}(N_ε)≤1 for small ε.

### H.3 The background

Let r now be the coordinate of (D1), and t:=v+1/r, φ:=φ¹+ln r. Then

    g_N = Γ(−r²dt²+dr²/r²+dx²/Q)+𝗉(dφ+r dt)²+F(dφ²)²,        A_N = Φ(dφ+r dt),        𝗉=Q/(ΓF).                                                              (H4)

Since ∂_t=∂_v, ∂_φ=∂₁ and r∂_r|_{t,φ}=r∂_r|_{v,φ¹}+r^{-1}∂_v−∂₁, the frames (r^{-1}∂_v,r∂_r,∂₂,TS²) of the two coordinate systems differ only by r∂_r↦r∂_r+r^{-1}∂_v−∂₁, where ∂₁ is a smooth vector field on S²; the passage from r to the affine coordinate Γr adds the smooth multiple −(Γ'/Γ)r∂_r to ∂_x. These changes do not depend on r. So 𝒱¹ of G.2 is the space of fields whose components in the frame (r^{-1}∂_t,r∂_r,∂₂,TS²) are rⁿ×(smooth functions on S²). An invariant smooth function on S² is a smooth function of x∈[−1,1], an invariant smooth
one-form on S² is f₁(x)dx+(1−x²)f₂(x)dφ with smooth f₁, f₂. Another symmetry of (H4) for λ=0 is τ̂: (t,φ,A)↦(−t,−φ,−A).

For λ=0 the equations (B1)–(B4) are Q''=−2+6lΓ, (QF'/F)'=2lΓ−(4/3)Φ²/Γ+(4/3)ΓFΦ'², (QΓ'/Γ)'=−2+2lΓ+Q/(Γ²F)+(8/3)Φ²/Γ+(4/3)ΓFΦ'², (ΓFΦ')'=−Φ/Γ. Put w:=1−x², G:=1+x². The solution of Theorem B is (cas, 1)

    Φ=ε(φ₁+ε²φ₃)+O(ε⁵),   φ₁=w/G,   φ₃=2x²(9−x²)/(9G²);          l=ε⁴/9+O(ε⁶);          Q=w(1−ε⁴(7+x²)/18)+O(ε⁶);
    Γ=G exp(ε²η₂+ε⁴η₄+O(ε⁶)),   η₂=(1−3x²)/(6G)+1/3;          F=¼exp(ε²ζ₂+ε⁴ζ₄+O(ε⁶)),   ζ₂=2/(3G)−2/3 .                                                      (H5)

η₄, ζ₄ are smooth even functions on [−1,1]; we need only their equations

    (wζ₄')'=s₄,        (wη₄')'+8wη₄/G²+4wζ₄/G²=s̃₄,
    s₄=2(3x¹⁰+15x⁸+19x⁶+241x⁴−186x²+12)/(27G⁴),      s̃₄=−(3x¹⁰+15x⁸+52x⁶+52x⁴+57x²−3)/(27G⁴) .                                                              (H6)

*Notation.* J:=n(n+1), P:=P_n(x) (Legendre polynomial), R:=wP_n'(x); so P'=R/w, R'=−JP. 𝖰 is the Legendre function of the second kind of degree n on (−1,1); it has the parity (−1)^{n+1}, is logarithmically divergent at x=±1, and w𝖰' has non-zero limits there. [ε^k] denotes the coefficient of ε^k. (In the codes J is called N and G is called g.)

### H.4 First sector: even under P_x, odd under P₂

*Fields.* The components are

    g_{2φ}=F rⁿu,     g_{2t}=F r^{n+1}b,     A₂=rⁿa,     g_{2r}=F r^{n−1}H_r,     g_{2x}=F rⁿH_x ,

with functions of x that are smooth on [−1,1], u=O(w). By τ̂ the last two do not couple to the first three. The 2x-component of the Einstein equation is −½(n+1)rⁿ(F/Γ)(nH_x−H_r')=0 (red); so H_x=H_r'/n, and the last two components are 𝓛_Vg_N with V=n^{-1}rⁿH_r∂₂, an element of im𝖣₀. The first three are not changed by im𝖣₀, since only fields V∝∂₂ have the right parity. Put W:=−(FQ/(nΓ))(b'−u'). Then E_{2t}−rE_{2φ}=−(n/2)r^{n+1}{(F/Γ)[(n+1)b−nu+4aΦ/F]−W'} for the components of the
Einstein equation (red), so

    (FQ/Γ)(b'−u') = −nW,          (F/Γ)[(n+1)b−nu+4aΦ/F] = W' .                                                                                              (H7)

W is smooth and O(w), and (u,W,a) determines b. The remaining equations are the compatibility of the two relations (H7), E_{2φ}=0 and the Maxwell equation; they are (red)

    JΓW/(FQ)+(ΓW'/F)'−4(aΦ/F)'−u' = 0,          JΓF²u/Q+(ΓF²u')'+4(ΓFΦ'a)'+W' = 0,
    (Qa'/F)'+Ja/F+ΦW'/F−4aΦ²/(ΓF)−ΓFΦ'u' = 0 .                                                                                                               (H8)

Let 𝖤_W, 𝖤_u, 𝖤_a be the left sides, the third one multiplied by 4. For X=(u,W,a), Y=(ũ,W̃,ã) with u,W,ũ,W̃=O(w) put

    𝖡_ε[X,Y] = ∫_{−1}^1{ −(Γ/F)W'W̃'+(JΓ/(FQ))WW̃−ΓF²u'ũ'+(JΓF²/Q)uũ−Wũ'−W̃u'+(4Φ/F)(aW̃'+ãW')−4ΓFΦ'(aũ'+ãu')−(4Q/F)a'ã'+4(J/F−4Φ²/(ΓF))aã }dx .           (H9)

Integrating by parts, 𝖡_ε[X,Y]=∫(ũ𝖤_u[X]+W̃𝖤_W[X]+ã𝖤_a[X])dx; there are no boundary terms, because Q,u,W,ũ,W̃ vanish at x=±1. 𝖡_ε is symmetric. So 𝖡_ε[X,Y]=0 for all such Y if X solves (H8).

*Modes for ε=0.* For Γ=G, F=¼, Q=w, Φ=0 the function 𝖴:=u+8iW satisfies (G𝖴')'−2i𝖴'+JG𝖴/w=0, and (wa')'+Ja=0. The solutions are 𝖴=w(c₁P'+c₂𝖰')/(1−ix), c₁,c₂∈ℂ; 𝖴(±1)=0 implies c₂=0, and a smooth a is a multiple of P. In our sector u and a are even in x and W is odd. This leaves

    n odd:   K1₀=(R/G, xR/(8G), 0);          n even:   Ki₀=(−xR/G, R/(8G), 0)   and   AX₀=(0,0,P).

So, modulo im𝖣₀, ker𝖣₁(N₀) has in this sector dimension ≤1 for odd n and ≤2 for even n. In particular m_1^{(+,−)}(N₀)=1: the class of the tilt lies in this sector and is not zero (H.2, Step 3); it is represented by K1₀.

*Approximate solutions.* The fields

    K̂1:  u=R/G+ε²(3x²−1)R/(2G²),   W=xR/(8G),   a=εR/(16G);          K̂i:  u=−xR/G−ε²x(3x²−1)R/(2G²),   W=R/(8G),   a=−εxR/(16G);
    ÂX:  u=−16εwP/G,   W=0,   a=P                                                                                                                            (H10)

satisfy (H8) up to O(ε³), O(ε³), O(ε²), respectively, for every n (cas, 4). Put

    𝗐_K:=[ε⁴]𝖡_ε[K̂1,K̂1],     𝗐_AA:=[ε²]𝖡_ε[ÂX,ÂX],     𝗐_AK:=[ε³]𝖡_ε[ÂX,K̂i],     𝗐_KK:=[ε⁴]𝖡_ε[K̂i,K̂i] .                                                    (H11)

*Exclusion.* Let X(ε) be a curve (H3) in this sector, written as (u,W,a), and let n≥2. X₀ is a non-zero combination of the modes for ε=0, and (u,W) and a contain only powers of ε of different parity. Recall that 𝖡_ε[X(ε),Y(ε)]=0 for every regular Y, and that 𝖡_ε[X,Y]=∫(u𝖤_u[Y]+W𝖤_W[Y]+a𝖤_a[Y])dx.
 * *n odd.* We may take X₀=K1₀. In X₁ only a is not zero; it satisfies the same inhomogeneous equation as the a of K̂1 at this order, and the difference is an even smooth solution of (wa')'+Ja=0, so it is zero. So X₁ is the coefficient of ε in K̂1. As 𝖤[K̂1]=O(ε³), only X₀ and X₁ contribute to [ε⁴]𝖡_ε[X,K̂1]; so 0=[ε⁴]𝖡_ε[X,K̂1]=𝗐_K.
 * *n even.* By the parity in ε, X₀ is a multiple of AX₀ or of Ki₀. If X₀=AX₀, then 0=[ε²]𝖡_ε[X,ÂX]=𝗐_AA, since 𝖤[ÂX]=O(ε²). If X₀=Ki₀, then, as before, X₁=(coefficient of ε in K̂i)+κAX₀ with a constant κ. So 0=[ε³]𝖡_ε[X,ÂX]=𝗐_AK+κ𝗐_AA and 0=[ε⁴]𝖡_ε[X,K̂i]=𝗐_KK+κ𝗐_AK. Hence 𝗐_AA𝗐_KK=𝗐_AK².

So there is no curve (H3) in this sector if

    𝗐_K≠0   (n≥3 odd),          𝗐_AA≠0   and   𝗐_AA𝗐_KK≠𝗐_AK²   (n even).                                                                                      (H12)

### H.5 Second sector: odd under P_x, even under P₂

*Fields.* X∈𝒱¹ in this sector is the sum X=X^e+X^o of a τ̂-even part with the components g_{ij}, g₂₂, g_{AB}, A_i and a τ̂-odd part with the components g_{iA}, A_A (i,j∈{t,φ}; A,B∈{r,x}). τ̂ commutes with 𝖣₁; so for a curve (H3) both X^e(ε) and X^o(ε) are annihilated by 𝖣₁(N_ε). (For n=1 𝒱¹ is, in G.2, the subspace 𝒱¹₀ of the fields without an rr-component. It is not invariant under τ̂, so X^e and X^o need not lie in it. This does no harm: the following arguments take place in the space of all fields with components rⁿ×(smooth functions), and all fields V that occur are in 𝒱⁰.)

*X^o for ε=0.* Write g_{iA}=g_{N,ij}V^j_A with V^t_r=r^{n−2}f_r, V^t_x=r^{n−1}f_x, V^φ_r=r^{n−1}f̂_r, V^φ_x=rⁿf̂_x and A_r=r^{n−1}a_r, A_x=rⁿa_x; these are smooth functions of x, because g_{φA}=O(w). For Φ=0 the φx-, tx- and Maxwell-x-components of the field equations are linear combinations, with coefficients that do not vanish for |x|<1, of 𝖿^t+𝖿^φ, of 𝗉(𝖿^t+𝖿^φ)−Γ𝖿^t and of na_x−a_r', where 𝖿^t:=(n−1)f_x−f_r', 𝖿^φ:=nf̂_x−f̂_r' (red). So 𝖿^t=𝖿^φ=0, na_x=a_r' (at x=±1 by continuity), and X^o=𝖣₀(V,χ) with χ=rⁿa_r/n, V=V^t∂_t+n^{-1}rⁿf̂_r∂_φ,
V^t=r^{n−1}f_r/(n−1) for n≥2. For n=1 f_r is constant; it is odd in x, so it is zero, and V^t=∫₀^xf_x. Hence X^o₀∈im𝖣₀(N₀).

*Parametrisation of X^e.* Let p,s,ψ,η,τ₁,τ₂,α,v̂,z be the functions of x with

    δg_φφ=𝗉rⁿ(p−s),    δg_tφ=𝗉r^{n+1}(p−s+v̂),    δg_tt=𝗉r^{n+2}(p−s+2v̂)−Γr^{n+2}(2ψ−p−s),    δg₂₂=2F rⁿs,
    δg_rr=Γr^{n−2}(2η+τ₁−p−s),    δg_xx=(Γ/Q)rⁿ(2η−τ₁−p−s),    δg_rx=Γr^{n−1}τ₂,    δA_φ=rⁿα,    δA_t=r^{n+1}z .                                              (H13)

They are smooth on [−1,1] and α=O(w), because δg_φφ, δg_tφ, δA_φ are O(w) and Qδg_xx is smooth. (Origin: for ds²=S²(dφ²)²+S^{-1}[𝖷(dφ+ϖdt)²+𝖷^{-1}(−ρ²dt²+h_{AB}dy^Ady^B)] and A=A_tdt+a dφ the functions p,s,ψ,v̂ are the relative variations of 𝖷,S,ρ,ϖ, and η,τ₁,τ₂ describe the variation of h=dx²+Qdr²/r².) Put

    y:=−(Q²/(nΓ²F))(v̂'−τ₂),       β:=(Q/(nΓ))(z'−α'−v̂Φ'−Φτ₂),       𝒟y:=y'−4Φ'β−4Φα/Γ .                                                                     (H14)

So y=O(w²) and β=O(w), with smooth quotients. The equation E_{tφ}−rE_{φφ}=0 and the t-component of the Maxwell equation read (red)

    (n+1)v̂=(Γ²F/Q)𝒟y−2p+ψ+τ₁,       (n+1)z=nα−Γβ'−Φ(p+s−ψ−τ₁) .                                                                                                (H15)

So X^e is determined by the nine *reduced fields* (p,y,α,β,s;ψ,η,τ₁,τ₂), and it is zero if they vanish. (y and β are the variations of the twist potential and of the potential dual to A_t, except that 2(aδb−bδa) has been added to the former.)

*Reduced equations.* For two sets X, Y=(p̃,…) of reduced fields, X of weight n, Y of weight m=−1−n with ψ̃=τ̃₁=τ̃₂=0, let

    L₂[X,Y] = Jpp̃−Qp'p̃'+3(Jss̃−Qs's̃')+(Γ²F/Q²)(Jyỹ−Q𝒟y𝒟ỹ)−(2Q/(Γ²F))pp̃+2(p𝒟ỹ+p̃𝒟y)−2(αβ̃'−βα̃'+α̃β'−β̃α')
       +4(ΓF/Q)(Jαα̃−Qα'α̃')+4(Γ/Q)(Jββ̃−Qβ'β̃')−4ΓFΦ'[(s−p)α̃'+(s̃−p̃)α']−4Φ[(s+p)β̃'+(s̃+p̃)β']
       −2ΓFΦ'²(s−p)(s̃−p̃)−(2Φ²/Γ)(s+p)(s̃+p̃)+3lΓ(2η−p−s)(2η̃−p̃−s̃)+ψ𝖤_ψ[Y]+τ₁𝖤_{τ₁}[Y]+τ₂𝖤_{τ₂}[Y] ,                                                        (H16)

    𝖤_{τ₂}[Y] = −m{(η̃−p̃)Q'+Q(Γ'/Γ+F'/(2F))p̃−(3QF'/(2F))s̃−ỹ+4Φβ̃−4ΓFΦ'α̃}−2Qη̃',
    𝖤_{τ₁}[Y] = Q'(η̃'−p̃')+Q(Γ'/Γ+F'/(2F))p̃'−(3QF'/(2F))s̃'−2mη̃+Qp̃/(Γ²F)−𝒟ỹ+4Φβ̃'−4ΓFΦ'α̃'+2ΓFΦ'²(p̃−s̃)+(2Φ²/Γ)(p̃+s̃),
    𝖤_ψ[Y] = 𝖤_{τ₁}[Y]−2(Qη̃')'−2m(m−1)η̃+3lΓ(2η̃−p̃−s̃) .                                                                                                    (H17)

(L₂ is, up to total derivatives, the second variation of the two-dimensional action ∫√h{ρR_h−½ρ[𝖷^{-2}(|d𝖷|²+|Θ|²)+4𝖷^{-1}(S|da|²+S^{-1}|db|²)+3|dlnS|²]+3lρ/(𝖷S)}, Θ=d𝖸+2(adb−bda), with the powers of r removed; it comes from the reduction of the five-dimensional theory on the orbits of ∂_t,∂_φ,∂₂.) For j=p,y,α,β,s,η let 𝖤_j[X] be the Euler–Lagrange expression of L₂[X,Y] with respect to Y_j. *With (H15), the remaining field equations for X^e imply 𝖤_j[X]=0 for these six j; precisely* (red; background functions, X and n symbolic)

    E_φφ=rⁿ(𝗉/Γ)(−½𝖤_p+𝖤_s/6),     E₂₂=−rⁿ(F/Γ)𝖤_s/3,     E_tt−2rE_tφ+r²E_φφ=−r^{n+2}(½𝖤_p+𝖤_s/6+½𝖤_η),     (Maxwell)_φ=¼rⁿ𝖤_α ,                         (H18)

*with (Maxwell)_φ the variation of ∂_i(√−g F^{iφ}), and the compatibility of (H14) with (H15) is 𝖤_y=0 for v̂ and 𝖤_β=0 for z. If ψ=τ₁=τ₂=0, then also QE_xx−r²E_rr=rⁿ𝖤_{τ₁}[X], E_rx=−r^{n−1}𝖤_{τ₂}[X]/(2Q), where 𝖤_{τ₁}, 𝖤_{τ₂} are the expressions (H17) with m=n.*

*Pairing.* For Y as above let 𝖤_j[Y], j=p,y,α,β,s,η, be the Euler–Lagrange expression of L₂[X,Y] with respect to X_j; e.g. 𝖤_η[Y]=6lΓ(2η̃−p̃−s̃). If X solves 𝖤_j[X]=0, integration of L₂[X,Y] by parts in two ways gives, for regular fields (all functions smooth, α,β,α̃,β̃=O(w), y,ỹ=O(w²)),

    ∫_{−1}^1{ Σ_jX_j𝖤_j[Y]+ψ𝖤_ψ[Y]+τ₁𝖤_{τ₁}[Y]+τ₂𝖤_{τ₂}[Y] }dx = [(ψ+τ₁)Q'(η̃−p̃)]_{−1}^{1},          𝖤_{τ₂}[Y]=(n+1)Q'(η̃−p̃) at x=±1                              (H19)

(red: all other boundary terms vanish).

*Gauge.* For V=r^{n+1}ξ∂_r+rⁿζ∂_x, ξ smooth, ζ=O(w), the field 𝖣₀(V,0) is τ̂-even, and for its reduced fields ψ=ξ+ζQ'/(2Q), τ₁=nξ−ζ'+ζQ'/(2Q), τ₂=ξ'+nζ/Q (red).

*Modes for ε=0.* Let X be regular reduced fields of weight n in this sector (p,s,ψ,η,τ₁,τ₂ smooth; α,β=O(w), y=O(w²)) that satisfy the six equations 𝖤_j=0 for ε=0, i.e. for Γ=G, F=¼, Q=w, Φ=0, l=0. 𝖤_η=0 says that ρ is harmonic with respect to h to first order. So the variation of ⋆dρ is closed, dz_h=⋆_hdρ with z_h=xr+δz, δz=r^{n+1}z₁, z₁=[x(ψ+τ₁)−w(ψ'−τ₂)]/(n+1). Let V=r^{n+1}(wψ+xz₁)∂_r+rⁿw(z₁−xψ)∂_x. This is a smooth field, and V(√w r), V(xr) are the variations of ρ and z_h. After subtraction of 𝖣₀(V,0) these variations are zero, and h, which is proportional to dρ²+dz_h², changes only by a factor; so ψ=τ₁=τ₂=0 (red). Then
the other five equations are (red)

    (wp')'+Jp−8wp/G²+2y'=0,      (G²y'/(4w))'+JG²y/(4w²)−2p'=0,      (ws')'+Js=0,      (G𝖴')'+JG𝖴/w+2i𝖴'=0,   𝖴:=α+2iβ .                                      (H20)

In our sector p,s,α are odd and y,β are even in x. s is a multiple of P (n odd). 𝖴=w(c₁P'+c₂𝖰')/(1+ix), and 𝖴(±1)=0 gives c₂=0; so (α,β) is a multiple of (R/G,−xR/(2G)) for n even and of (−xR/G,−R/(2G)) for n odd. For every solution 𝒫 of Legendre's equation and ℛ:=w𝒫' two solutions of the first two equations are

    𝖳₁[𝒫]:  p=−4x𝒫/G,  y=4w²𝒫/G²;          𝖳₂[𝒫]:  p=(2Jw𝒫−4xℛ)/G,  y=(8Jxw𝒫−16x²ℛ)/G² .                                                                   (H21)

The values of (p,p',y,y') at x=0 show that 𝖳₁[P],𝖳₁[𝖰],𝖳₂[P],𝖳₂[𝖰] are linearly independent, i.e. a basis of the solutions, if J(J−2)≠0 (red). In our sector there remain for even n 𝖳₁[P] and 𝖳₂[𝖰], for odd n 𝖳₂[P] and 𝖳₁[𝖰]. For 𝖳₂[𝖰] y does not vanish at x=±1, for 𝖳₁[𝖰] p is not bounded; so the smooth solutions with y=O(w²) are the multiples of 𝖳₁[P] (n even) and of 𝖳₂[P] (n odd, n≥3). For n=1 𝖳₂[P]=0; the solutions with the parity of our sector are combinations of 𝖳₁[𝖰] and of p=x(6−2x²)/G, y=8x²(3−x²)/G², where y(±1)=4 (red), and none of them except zero is regular.
So up to a gauge field 𝖣₀(V,0) the fields p,y,α,β,s of X are linear combinations of those of

    n even:  T1₀, M1₀;          n odd:  T2₀ (n≥3), D₀, Mi₀ ,

the values at ε=0 of the fields (H22) below. If X belongs to an element of ker𝖣₁(N₀), then η, too, is a linear combination of the values η₀ given there, because after the subtraction of the gauge field 𝖤_{τ₁}=𝖤_{τ₂}=0, and these two equations determine η: their determinant with respect to (η,η') is n(Q'²+4Q)=4n.

*Approximate solutions* (weight m∈{n,−1−n}; fields that are not listed are zero; η₀ is the value of η at ε=0):

    T̂1:  p=−4xP/G+2ε²x(x²+3)P/G²,   y=4w²P/G²−8ε²w²P/G³,   α=−4εxwP/G²,   β=−εw²P/G²,   s=−(2/3)ε²xwP/G²;          η₀=−2xP−(2/m)R
    M̂1:  α=R/G+ε²(11x²−9)R/(6G²),   β=−xR/(2G)+(4/3)ε²xR/G²,   p=−εR/G,   y=−2εxwR/G²,   s=εR/(3G);          η₀=0
    T̂2:  p=(2JwP−4xR)/G+ε²[2x(3x²+5)R−Jw²P]/G²,   y=(8JxwP−16x²R)/G²−8ε²(Jxw²P+2wR)/G³,
         α=2ε[Jw²P−2x(x²+3)R]/G²,   β=−2ε(JxwP+2R)/G²,   s=−(2/3)ε²[2Jx²P+x(3x²+5)R]/G²;          η₀=0
    D̂:   s=P−ε²P/(3G),   p=ε²wP/(2G),   α=−εwP/G;          η₀=0
    M̂i:  α=−xR/G+ε²[3Jw²P+4x(x²+8)R]/(12G²),   β=−R/(2G)+ε²[10R−3JxwP]/(12G²),   p=ε(JwP+2xR)/(4G),   y=ε(JxwP−2R)/G²,   s=−εxR/(3G);          η₀=0            (H22)

With an η=η₀+εη₁+ε²η₂ that is computed algebraically from 𝖤_{τ₁}, 𝖤_{τ₂}, each of these fields satisfies 𝖤_p,𝖤_y,𝖤_α,𝖤_β,𝖤_s,𝖤_ψ,𝖤_{τ₁},𝖤_{τ₂}=O(ε³), for symbolic weight m with J=m(m+1) (cas, 5); and 𝖤_η=O(ε⁴), since l=O(ε⁴). All fields are regular in the sense of (H19).

*Exclusion.* For two of these fields let 𝗐(Z,Z'):=∫_{−1}^1L₂[Ẑ,Ẑ']dx, where Ẑ has weight n and Ẑ' weight −1−n, and 𝗐_k:=[ε^k]𝗐. By integration by parts 𝗐(Z,Z')=∫Σ_jẐ_j𝖤_j[Ẑ']dx=O(ε³) (ψ=τ₁=τ₂=0 for Ẑ, so there are no boundary terms). Now let X(ε) be a curve (H3) in this sector.

(i) X₀^o∈im𝖣₀(N₀), so X₀^e∉im𝖣₀(N₀), and by the previous paragraph X₀^e=Σc_jZ_{j,0}+𝖣₀(N₀)(V₀,0) (all nine reduced fields agree, η included), where not all c_j vanish. Replace X^e(ε) by X^e(ε)−𝖣₀(N_ε)(V₀,0); it is still annihilated by 𝖣₁(N_ε), and now X₀^e=Σc_jZ_{j,0}. The coefficients of ε¹ of the reduced fields of X^e(ε) and of Σc_jẐ_j satisfy the same inhomogeneous equations 𝖤_j=0 at this order; so their difference satisfies 𝖤_j=0 for ε=0, and its fields p,y,α,β,s are those of Σd_jZ_{j,0} plus those of 𝖣₀(N₀)(V₁,0). After subtraction of ε𝖣₀(N_ε)(V₁,0) we have

    (p,y,α,β,s)=Σ_j(c_j+εd_j)Ẑ_j+O(ε²),       η=Σc_jη₀[Z_j]+O(ε),       ψ,τ₁,τ₂=O(ε²) .                                                                      (H23)

(ii) Insert this X and Y=Ẑ' in (H19). The terms with ψ,τ₁,τ₂ are O(ε⁵), and so is the boundary term, because η̃−p̃=O(ε³) at x=±1 by the second formula in (H19). In the other terms 𝖤_j[Ẑ']=O(ε³) (O(ε⁴) for j=η), so up to O(ε⁵) only the terms shown in (H23) contribute. Hence for every Z' in the list

    Σ_jc_j𝗐₃(Z_j,Z')=0,          Σ_j(c_j𝗐₄(Z_j,Z')+d_j𝗐₃(Z_j,Z'))=0 .                                                                                        (H24)

(iii) (H5), (H16) and (H22) are invariant under ε→−ε together with a change of sign of the potentials α,β; T1,T2,D are even under this operation, M1,Mi are odd. So 𝗐₃(Z,Z')=0 if Z, Z' have the same parity, and 𝗐₄(Z,Z')=0 if they have different ones; and by the choice of X(ε) in H.2 the Z_j with c_j≠0 have one parity, those with d_j≠0 the other one. (The metric part of 𝖣₀(N_ε)(V,0) is even in ε, its potential odd. So for ϵ=1 one can take V₁=0, for ϵ=−1 one has V₀=0, and the subtractions in (i) preserve the parity.) By (cas, 5)

    𝗐₃(M1,T1)=𝗐₃(T1,M1)=0,       𝗐₃(Mi,T2)=𝗐₃(T2,Mi)=0 .

Let 𝗐_D:=𝗐₃(D,Mi)=𝗐₃(Mi,D), 𝗐_{T1}:=𝗐₄(T1,T1), 𝗐_M:=𝗐₄(M1,M1), 𝗐_{T2}:=𝗐₄(T2,T2). *n even:* up to a factor X₀^e=T1₀ or X₀^e=M1₀; the second equation (H24) with Z'=T1, resp. Z'=M1, gives 𝗐_{T1}=0, resp. 𝗐_M=0. *n odd:* if X₀^e=Mi₀, the first equation (H24) with Z'=D gives 𝗐_D=0. If X₀^e=c₁T2₀+c₂D₀, the first equation with Z'=Mi gives c₂𝗐_D=0; so if 𝗐_D≠0, then c₂=0, n≥3, and the second equation with Z'=T2 gives c₁𝗐_{T2}=0. So there is no curve (H3) in this sector if

    𝗐_{T1}≠0, 𝗐_M≠0   (n even),          𝗐_D≠0   (n odd),          𝗐_{T2}≠0   (n≥3 odd).                                                                              (H25)

### H.6 The coefficients

Let I_k:=∫_{−1}^1P_n²G^{−k}dx, I₀=2/(2n+1). Then (cas, 4 and 5; n symbolic)

    𝗐_AA = −(128/3)(I₁−8I₂+8I₃),        𝗐_AK = −(8/9)[(5J−2)I₁−4(3J−4)I₂+8(J−2)I₃],
    144𝗐_KK = 3J²(5J−3)/(4J−3)·I₀−(19J²−15J+6)I₁+2(19J²−18J+24)I₂−8(2J²−3J+6)I₃,
    144𝗐_K = 15J²(J−1)/(4J−3)·I₀−J(11J−7)I₁+2J(J−28)I₂+8J(2J+7)I₃,
    𝗐_D = (8/9)[I₁−2(J+4)I₂+8I₃],        𝗐_{T1} = (20/3)·J(J−2)/(4J−3)·I₀,        𝗐_{T2} = J(J−2)𝗐_{T1},
    27𝗐_M = 3J²(15J−13)/(4J−3)·I₀+(3J²+23J−15)I₁−2(2J²−13J−60)I₂−8(7J+15)I₃ .                                                                                 (H26)

*How they are computed.* After insertion of (H5) and (H10), resp. (H22), each coefficient is an integral ∫(𝒜P²+ℬPR+𝒞R²)dx, where 𝒜,ℬ,𝒞 are rational functions of x with powers of G and w in the denominator, polynomial in J (for 𝗐_{T1} there is also a term with 1/J, from the product of the two terms −(2/m)R in η₀), plus terms that are linear in η₄ and ζ₄. (i) *η₄ and ζ₄ are eliminated:* if the terms are η₄𝖧+ζ₄𝖹, the program finds elements y_H,y_Z of the same module, smooth on [−1,1], with (wy_H')'+8wy_H/G²=𝖧 and (wy_Z')'=𝖹−4wy_H/G²; by (H6) and integration by parts ∫(η₄𝖧+ζ₄𝖹)dx=∫(y_Hs̃₄+y_Zs₄)dx.
For example for 𝗐_{T1}: y_H=−4w²P²/G², y_Z=½y_H; for 𝗐_K and 𝗐_KK: y_H=(2Jx²P²+2xPR−R²)/(32G). (ii) *Reduction to I_k:* the program finds a certificate, i.e. rational functions 𝒴=𝒴₁P²+𝒴₂PR+𝒴₃R² with 𝒴(±1)=0 such that the integrand is (c₀+c₁/G+c₂/G²+c₃/G³)P²+d𝒴/dx, and verifies it. The powers x²P² are treated in the same way, e.g. ∫x²P²dx=(2J−1)/(4J−3)·I₀; this is the origin of the denominators 4J−3. J is a symbol in these computations; the only denominators that depend on J, in the certificates 𝒴 and in y_H, y_Z, are 4J−3 and J, so the results hold for every integer n≥1.

### H.7 Signs; end of the proof

Let t:=1/G∈[½,1] and ⟨f⟩:=I₀^{-1}∫_{−1}^1fP_n²dx; so I_k=I₀⟨t^k⟩. The following is also checked exactly in (sign).

*𝗐_D<0 for n≥1:* (9/8)𝗐_D/I₀=⟨t(1−2(J+4)t+8t²)⟩, and for J≥2, t∈[½,1] 1−2(J+4)t+8t²≤1−12t+8t²≤−3.

*𝗐_{T1}, 𝗐_{T2}>0 for n≥2:* clear from (H26), since J≥6.

*𝗐_M>0 for n≥2:* for J≥6 one has 3J²(15J−13)/(4J−3)≥11J², and on [½,1] 23t+26t²−56t³≥−7, 120t²−120t³≥0. So the integrand of 27𝗐_M/I₀ is ≥11J²+3J²t−4J²t²+J(23t+26t²−56t³)−15t+120t²−120t³≥10J²−7J−15>0, since 11+3t−4t²≥10 on [½,1].

*𝗐_K>0 for n≥3:* 144𝗐_K/I₀=J⟨15J(J−1)/(4J−3)−(11J−7)t+2(J−28)t²+8(2J+7)t³⟩. For J≥12 the first term is ≥(11/3)J; the function −11t+2t²+16t³ is increasing on [½,1] with the value −3 at t=½, and 7t−56t²+56t³≥−4 there. So the bracket is ≥(2/3)J−4>0.

*n even: 𝗐_AA>0 and 𝗐_AA𝗐_KK<𝗐_AK².* For every f∈C³([−1,1])

    ∫_{−1}^1{ ½(w(wf')')'+J(2wf'−2xf) }P_n²dx = 0,                                                                                                            (H27)

because the integrand is the derivative of (Jwf+½w(wf')')P²−wf'PR+fR². With f=x/G and f=x/G² this gives

    J⟨8t²−6t⟩=⟨96t⁴−144t³+56t²−4t⟩,          J⟨16t³−18t²+4t⟩=⟨384t⁵−720t⁴+424t³−84t²+3t⟩ .

If one uses these identities to remove the terms with the highest power of J, (H26) becomes, with i₁:=⟨t⟩ and c₀:=J²(5J−3)/(48(4J−3)),

    𝗐_AA/I₀=(32/3)i₁+⟨A₁⟩/J,       −𝗐_AK/I₀=(2/3)J i₁+⟨B₁⟩,       𝗐_KK/I₀=c₀+J⟨C₁⟩+⟨C₀⟩ ,                                                                      (H28)

    A₁=−(128/3)(192t⁵−348t⁴+194t³−35t²+t),       B₁=(8/9)(192t⁵−396t⁴+250t³−47t²+t),       C₁=−(384t⁵−960t⁴+760t³−188t²−2t)/144,       C₀=−(6t−48t²+48t³)/144 ,

and on [½,1] −171≤A₁≤82, |B₁|≤5/4, C₁≤1/24, C₀≤1/40. Moreover (4J−3)/(6J−4)≤i₁≤1, by Jensen's inequality: i₁≥1/(1+⟨x²⟩), ⟨x²⟩=(2J−1)/(4J−3) ((H27) with f=x). So 𝗐_AA/I₀≥(32/3)(4J−3)/(6J−4)−171/J, which is positive for J≥42 (n≥6); and, since then 𝗐_AA>0,

    (𝗐_AK²−𝗐_AA𝗐_KK)/I₀² ≥ ((2/3)J i₁−5/4)²−((32/3)i₁+82/J)(c₀+J/24+1/40) > 0        for J≥420 (n≥20):

the right side is a convex function of i₁, and it and its first derivative are positive at i₁=(4J−3)/(6J−4) (rational functions of J; after J=420+M all coefficients are non-negative). (For J→∞ it is J²i₁(4i₁/9−5/18)+O(J)≥(J²i₁/54)+O(J).) For n=2,4,…,18 the I_k are numbers in ℚ+ℚπ, because P_n² is a polynomial in G, and ∫G^{-1}dx=π/2, ∫G^{-2}dx=½+π/4, ∫G^{-3}dx=½+3π/16; interval arithmetic with 80 digits gives 𝗐_AA>0 and 𝗐_AA𝗐_KK<𝗐_AK² (values rounded)

| n | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 | 18 |
|---|---|---|---|---|---|---|---|---|---|
| 𝗐_AA | 1.1330 | 1.5886 | 1.1609 | 0.8894 | 0.7195 | 0.6041 | 0.5206 | 0.4574 | 0.4079 |
| 𝗐_AK | −1.3215 | −2.1944 | −3.0990 | −4.0315 | −4.9695 | −5.9091 | −6.8496 | −7.7907 | −8.7321 |
| 𝗐_KK−𝗐_AK²/𝗐_AA | −1.1225 | −0.6616 | −1.1255 | −2.2878 | −4.1841 | −6.9470 | −10.7368 | −15.7172 | −22.0524 |

So (H12) and (H25) hold for all n in question. In the sector (+,−) there is no curve (H3) for n≥2, and m_1^{(+,−)}(N_ε)≤m_1^{(+,−)}(N₀)=1 for small ε; in the sector (−,+) there is none for n≥1. Hence m_n^σ(N_ε)=0 for small ε≠0 in all these cases, and (H2) gives (H1). ∎

### H.8 Numerical check of the coefficients

The same expansions, with n replaced by n+δ in the forms (H9), (H16), give the leading terms of the exponents n+δ next to n: δ=−(8𝗐_K/J)ε⁴ for K1; the two values for AX, Ki have the sum −(𝗐_AA/32)ε² and the product (𝗐_AA𝗐_KK−𝗐_AK²)ε⁶/(4J); δ=−(5/3)J(J−2)ε⁴/((2n−1)(2n+1)(2n+3)) for T1 and T2, δ=−(𝗐_M/(2J))ε⁴ for M1, and δ=±|𝗐_D|ε³/√(12J)+O(ε⁴) for the pair D, Mi. This is not needed for the proof, but it allows a test of the reductions and of (H26) by a program that uses neither:
`code/thmH_numerics.py` solves (B1)–(B4) numerically (residual of the 5D equations 3·10⁻¹⁰) and computes the exponents from the full linearised 5D equations (`thmF_modes.py`) in each sector for ε=0.20, 0.23, 0.26; δ, divided by the power of ε, is extrapolated to ε=0. (Printed: extrapolated value / value from (H26).)

| n | pair D, Mi, ½(δ₊−δ₋)/ε³ | T2, δ/ε⁴ | K1, δ/ε⁴ | n | T1, δ/ε⁴ | M1, δ/ε⁴ | AX, Ki: (δ₁+δ₂)/ε² | AX, Ki: δ₁δ₂/ε⁶ |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.25851 / 0.25852 | – | 0 (tilt) | 2 | −0.38093 / −0.38095 | −0.52848 / −0.52847 | −0.03545 / −0.03541 | −0.05296 / −0.05299 |
| 3 | 0.26941 / 0.26941 | −0.63492 / −0.63492 | −0.64091 / −0.64091 | 4 | −0.86579 / −0.86580 | −0.94755 / −0.94755 | −0.04970 / −0.04964 | −0.01308 / −0.01314 |
| 5 | 0.27155 / 0.27155 | −1.08780 / −1.08780 | −1.10663 / −1.10664 | 6 | −1.30533 / −1.30536 | −1.36143 / −1.36141 | −0.03635 / −0.03628 | −0.00767 / −0.00778 |
| 7 | 0.27187 / 0.27187 | −1.52034 / −1.52036 | −1.53561 / −1.53562 | 8 | −1.73366 / −1.73375 | −1.77643 / −1.77635 | −0.02788 / −0.02779 | −0.00689 / −0.00707 |

(For smaller ε the pair at n=1 cannot be separated numerically from the gauge modes at n=1.) With ε=0.06, 0.08, 0.10, 0.12 the program does not resolve the pairs at n=1 and T1, M1 (it merges values that are closer than about 2·10⁻⁵), but the last two columns agree to all digits given. So the sign of 𝗐_AA𝗐_KK−𝗐_AK², which decides the case of even n, is confirmed as well.

### H.9 Exceptional values exist (λ=0)

*For λ=0 every open interval I⊂(0,ε₀(0)) contains values of ε for which N_{ε,0} has an odd mode of integer order that is not a gauge mode; more precisely, I contains such values for every sufficiently large order n.* So ε_n(0)→0, and "for all but countably many ε" in Theorem H cannot be replaced by "for all ε in an interval" as long as only the odd modes of 𝓡 are used.

*Proof.* In the sector (+,−) write (H9) as 𝖡_ε=J𝖬_ε−𝖪_ε, for real J. 𝖬_ε[X,X]=∫{(Γ/(FQ))W²+(ΓF²/Q)u²+(4/F)a²}dx is positive, and 𝖪_ε differs from 𝖪_ε⁰[X,X]=∫{(Γ/F)W'²+ΓF²u'²+(4Q/F)a'²}dx by terms that are bounded by δ𝖪_ε⁰+C_δ𝖬_ε for every δ>0 (they contain at most one derivative of u or W and none of a). So (H8) is the eigenvalue equation of a self-adjoint operator with discrete spectrum J₁(ε)≤J₂(ε)≤…→∞, and by the min-max principle each J_k is continuous in ε.
𝖪⁰_ε is the sum of three Sturm–Liouville forms, −(cf')'=J(c/Q)f for u and W and −(cQf')'=Jcf for a, with smooth functions c>0. In the variable s=∫_{−1}^xQ^{−1/2}dx∈(0,L(ε)) they become −(ĉf_s)_s=Jĉf, ĉ=cQ^{∓1/2}, with singularities of Bessel type (order 1, resp. 0) at the end points. So by Weyl's law each of them has (√J/(2π))(L(ε)+o(1)) eigenvalues ≤J with eigenfunctions of the required parity, J→∞, and by the min-max principle

    #{k: J_k(ε)≤J} = (3√J/(2π))(L(ε)+o(1)),          L(ε)=∫_{−1}^1Q^{−1/2}dx=π(1+5ε⁴/24+O(ε⁶)) .

L is real-analytic in ε and not constant, so there are ε₁,ε₂∈I with L(ε₁)≠L(ε₂). For every sufficiently large n the numbers of k with J_k≤n(n+1) at ε₁ and at ε₂ are different; hence some J_k(ε) takes the value n(n+1) between ε₁ and ε₂. The eigenfunction (u,W,a) is smooth on [−1,1], since x=±1 are regular singular points and u,W=O(w); with b from (H7) it is an odd mode of order n of N_{ε,0}, and for n≥2 there are no gauge modes. ∎

For λ=0 P_x is also a reflection in the sense of F.1, so by Theorem F, part 1 (b), a smooth ring with the throat N_{ε,0} needs an odd mode, not a gauge mode, for each of the two reflections. Whether exceptional values remain in every interval if both reflections are used is not proved. Numerically some remain along the continuation of the branch (`code/thmH_numerics.py exc 40`, full linearised 5D equations): in the sector (−,+), which is odd under both reflections, an exponent passes through n=4 at ε=0.93984. In the sector (+,−) one passes through n=3 at ε=0.99409.
