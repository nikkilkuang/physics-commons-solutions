## J. Near-horizon geometries close to BTZ×S², and rings with a small S² (all λ)

(The letter I is not used.) The strongest statements of part F on rings in global AdS5, Corollaries F1, F8 and F9, assume that the near-horizon geometry *is* BTZ×S² (F1 and F8 also cover type II). For the known candidates of extremal rings in AdS5 with a small S² (arXiv:2611.26287) this form is found only at leading order.
Here we show that for near-horizon geometries close to BTZ×S² this is not a restriction: a near-horizon geometry with sections S¹×S² that is *close* to BTZ×S² is BTZ×S², except near a discrete set of values of 𝓑²/|Λ|. Unless |λ| is one of the numbers ½, 4, 8, 13, 19, …, the statement is uniform for |Λ|/𝓑²→0; this includes minimal gauged supergravity and λ=0.
As a consequence, the extremal strings (Λ=0) from which the three remaining candidate branches of arXiv:2611.26287 are built are not limits, for Λ→0, of U(1)²-invariant solutions with Λ<0 and a C^∞ horizon S¹×S², if the convergence includes the first order at the horizon (Corollary J5).

### J.1 Statement

Notation of D.2: l=|Λ|, μ=2λ/√3, ∂₁=k; v is the Killing field that vanishes at the poles.

*Normal form.* Let N be a near-horizon geometry (D1) with sections S¹×S², k≠0 and k∦v. By F.2 C²>0. Replacing the coordinate v of (D1) by C²v, which divides Γ, k and Φ by C², and x by an affine function of x (and ∂₂ by a multiple, so that det γ=Q/Γ again) we get C²=1 and x∈[−1,1]. Then the functions Γ, P=|k|² and Φ of x are determined by N, up to x→−x. The rescaling g→t²g, A→tA, Λ→t^{−2}Λ of the
solution changes (Γ,P,Φ) into (t²Γ,t²P,tΦ). For γ₀>0 put

    𝖽_{γ₀}(N) := ‖ln(Γ/γ₀)‖ + ‖ln(P/γ₀)‖ + γ₀^{−1/2}‖Φ‖ ,          ‖·‖ = norm of C¹([−1,1]).                                                              (J4)

BTZ×S² (type I of C.1) with H=h²/𝓑²∈(4/3,4) has Γ=P=γ constant, Φ=0 and |Λ|γ=(3H−4)/(6H) (J.2). So 𝖽_{γ₀}(N) measures the distance of N from BTZ×S² with the value of H given by |Λ|γ₀=(3H−4)/(6H). For H→4/3, i.e. |Λ|/𝓑²→0, this is AdS3×S² with Λ=0. If the data (h_a,𝖥,γ_{ab},F) of N on S¹×S² converge in C² to those of BTZ×S²,
then 𝖽 converges to zero (J.6).

*Exceptional values.* For σ=±1 and J=j(j+1) with an integer j consider the conditions

    (J1)  H=4J/(4+J),  j≥2;          (J2)  4+H+2μσ√H = ½J(4−H),  j≥1;          (J3)  √H=−2μσ.

Let 𝖡_λ be the set of all H∈(4/3,4) for which one of them holds for some σ and j. For fixed j they have finitely many solutions, and those of (J1), (J2) in (4/3,4) tend to 4 for j→∞, since J(4−H) is bounded; so 𝖡_λ∩(4/3,4−ε] is finite for every ε>0. The smallest element is 2 for λ=0 ((J2), j=2) and (428−8√106)/147=2.3512… for |λ|=1 ((J2), j=3).

**Theorem J.** *Let λ∈ℝ, and let 𝖨⊂[4/3,4) be a compact set with 𝖨∩𝖡_λ=∅. If 4/3∈𝖨, suppose in addition that |λ| is not one of the numbers ½ and (J−4)/2, j≥3, i.e. |λ|∉{½, 4, 8, 13, 19, …}. Then there is a δ>0, which depends only on λ and 𝖨, with the following property. Let N be a near-horizon geometry with sections S¹×S² and k∦v for some Λ<0,
and suppose that 𝖽_{γ₀}(N)<δ for a γ₀>0 for which the number H defined by |Λ|γ₀=(3H−4)/(6H) lies in 𝖨. Then N is BTZ×S²*, i.e. on the covering H̃ it is the geometry (C1) of type I.

For example, 𝖨=[4/3, 1.99] is allowed for λ=0 and 𝖨=[4/3, 2.35] for minimal gauged supergravity.

*The excluded values.* For H∈𝖡_λ the statement is false in general: the families of inhomogeneous near-horizon geometries of Theorem G start at such values, those of part 2 at (J2) with j=3 (this is (G11)), that of part 3 at (J1) with j=8, H=72/19; see also (ii) at the end of J.4. The values of |λ| that are excluded for 4/3∈𝖨 cannot be admitted either (shown here for ½ and for (J−4)/2 with 3≤j≤40; not checked for j>40).
For |λ|=½ the horizons of type II have H=4/3 and 𝓔²=(3/2)|Λ| (h=2μ𝓑) and tend to AdS3×S² for Λ→0. For |λ|=(J−4)/2 there are inhomogeneous near-horizon geometries with Λ<0 that tend to AdS3×S² for Λ→0 ((i) at the end of J.4, checked for 3≤j≤40).

### J.2 The equations as a map between Banach spaces

Let X:=C¹([−1,1])³×ℝ³ with the elements z=(U,Π,Φ,c,β,l), and Γ=e^U, P=e^Π, c̃=c+μΦ², β̃=β+4cΦ+(4μ/3)Φ³. Let θ=θ[z] be defined by Q=(1−x²)θ, Q''=−2+6lΓ, Q(±1)=0. For a continuous function R with ∫_{−1}^1R=0 let 𝖵[R]:=(1−x²)^{−1}∫_{−1}^xR, and R^∘:=R−½∫_{−1}^1R in general, as in G.3. The maps R↦𝖵[R^∘] and z↦θ[z] have values in C⁰([−1,1]);
the first is linear and bounded in C⁰, the second depends on lΓ∈C⁰ in an affine and bounded way. Let 𝓡_U, 𝓡_Π, 𝓡_Φ be the right sides of (D6), (D5), (D4) with C²=1. On the open set {θ>0}⊂X we define the real-analytic map

    𝓕(z) := ( ∫𝓡_U ,  U'−θ^{−1}𝖵[𝓡_U^∘] ;  ∫𝓡_Π ,  Π'−θ^{−1}𝖵[𝓡_Π^∘] ;  ∫𝓡_Φ ,  Φ'−Pθ^{−1}𝖵[𝓡_Φ^∘] ;  ∫β̃/(ΓP²) ;  [2U+Π−2lnθ]_{x=−1}^{x=1} )            (J5)

with values in Y:=(ℝ×C⁰)³×ℝ² (all integrals over [−1,1]).

*A near-horizon geometry in normal form gives a zero of 𝓕.* The first six components express (D4)–(D6), integrated from the pole x=−1, together with QU', QΠ', QΦ'/P→0 at both poles. The seventh is the ring condition of D.2: v=∂₂−ω₀∂₁ vanishes at both poles, so ω(1)=ω(−1). The eighth: |v|²=Q/(ΓP)+P(ω−ω₀)², so |d|v||=|Q'|/(2Γ√P)=θ/(Γ√P)
at x=±1. All orbits of the flow of v have the same period T, and smoothness at a pole means |d|v||=2π/T there; so Γ√P/θ has the same value at both poles. Conversely, z determines N on H̃: (D3) gives ω and a₂ up to additive constants, which can be removed by ∂₂→∂₂+const·∂₁ and a gauge transformation.

*BTZ×S².* If U=Π=lnγ is constant and Φ=β=0, then 𝓕(z)=0 is equivalent to c²=¾γ²(1−2lγ), and θ=1−3lγ. For each sign σ of c these zeros form a real-analytic manifold 𝓩=𝓩_σ of dimension 2 (parameters γ, l). Here h=k_♭/Γ, so h²=1/γ, and F=(c/γ²)dx∧dφ², so 𝓑²=c²/γ³. In units with γ=1 put

    b:=c²=¾(1−2l),     θ₀:=1−3l=2b−½,     c=σ√b,     H=1/b .                                                                                             (J6)

So |Λ|γ=½−2/(3H)=(3H−4)/(6H), and 0<l<1/3 corresponds to 4/3<H<4. We allow l=0 (b=¾, θ₀=1, H=4/3): this is AdS3×S² with Λ=0.

**Lemma J1.** *Let 𝓕 be a C¹ map from an open subset of a Banach space X to a Banach space Y, 𝓕(z₀)=0, and let T:=D𝓕(z₀) be a Fredholm operator. Let 𝓩∋z₀ be a submanifold of X with dim𝓩=dim ker T on which 𝓕=0. Then all zeros of 𝓕 in a neighbourhood of z₀ lie in 𝓩.*
*Proof.* Let Pr be a bounded projection of Y onto the closed subspace im T. Pr∘𝓕 is a submersion at z₀, because ker T has a closed complement. So near z₀ its zero set is a manifold of dimension dim ker T. It contains 𝓩, which has the same dimension; so it is equal to 𝓩 near z₀, and it contains the zeros of 𝓕. ∎

**Lemma J2 (kernel).** *Let z₀∈𝓩_σ with γ=1, 0≤l<1/3, and ν:=1+4b+2μσ√b. Then T=D𝓕(z₀) is a Fredholm operator of index 1, and ker T is spanned by T_{z₀}𝓩 and the following vectors:*
 (a) *(û,π̂)=(⅓P_j,−⅔P_j), if θ₀=2/J for J=j(j+1), j≥1;*
 (b) *φ̂=P_j, if ν=Jθ₀ for J=j(j+1), j≥1;*
 (c) *a vector with φ̂=1, β̂=−4σ√b, if 1+2μσ√b=0.*
*(Components that are not mentioned vanish; P_j: Legendre polynomials.)*

For l>0 (a), (b), (c) are the conditions (J1), (J2), (J3): multiply by H and use Hθ₀=(4−H)/2, Hν=4+H+2μσ√H; in (a) j=1 occurs only for l=0.

*Proof.* At z₀ the functions U, Π, Φ are constant and 𝓡_U=𝓡_Π=𝓡_Φ=0. So the derivatives of 𝓡_U, 𝓡_Π, 𝓡_Φ at z₀ do not contain û', π̂', φ̂', and T differs by a compact operator (the embedding C¹→C⁰ is compact) from (û,π̂,φ̂,ĉ,β̂,l̂)↦(0,û';0,π̂';0,φ̂';0;0). The kernel of this operator has dimension 6, its image has codimension 5. So T is Fredholm, of index 1.
By (D4)–(D6) (`code/thmJ_local_rigidity.py lin`) Tẑ=0 means that, with K:=(8/3)σ√b ĉ+2l̂,

    θ₀((1−x²)û')' = 2lû+(π̂−û)−(4/3)b(û+π̂)+K ,        θ₀((1−x²)π̂')' = 2lû−(π̂−û)−(4/3)b(û+π̂)+K ,
    θ₀((1−x²)φ̂')' = −νφ̂−σ√b β̂ ,        ∫(β̂+4σ√b φ̂)dx = 0 ,        [2û+π̂−2θ̂/θ₀]_{−1}^{1} = 0 ,        ((1−x²)θ̂)''=6(lû+l̂) ,                            (J7)

with functions that are C¹ on [−1,1] (so they are regular solutions).
*û, π̂.* ŵ:=û−π̂ satisfies θ₀((1−x²)ŵ')'=−2ŵ. So ŵ=0, or θ₀=2/J and ŵ=sP_j; j≥1 because θ₀≤1. As (4/3)b=1−2l, the first equation becomes θ₀[((1−x²)û')'+2û]=−2lŵ+K. One solution is ⅓ŵ+K/(2θ₀), because θ₀(2−J)/3=(2θ₀−2)/3=−2l if ŵ≠0; the general regular solution is û=⅓ŵ+K/(2θ₀)+αx, α∈ℝ.
Then 2û+π̂=3û−ŵ=3αx+const. Next, θ̂(±1): the term P_j, j≥2, of û does not contribute to θ̂(±1). Indeed ∫_{−1}^xP_j=−(1−x²)P_j'/J, and P_j is orthogonal to 1 and x, so the solution of q''=P_j, q(±1)=0, is q=−J^{−1}∫_{−1}^x(1−t²)P_j'(t)dt; it vanishes at both ends to second order. For j=1 ŵ≠0 only if l=0, and then there is no contribution either.
αx gives θ̂=−lαx (since (−(1−x²)x)''=6x), and constants give a constant. So the last condition in the second line of (J7) reads 2α(3+2l/θ₀)=0, i.e. α=0.
*φ̂.* Integration of the third equation gives 0=−ν∫φ̂−2σ√bβ̂, and the fourth one says ∫φ̂=−β̂/(2σ√b); together β̂(ν−4b)=β̂(1+2μσ√b)=0. If β̂=0, then ∫φ̂=0, and φ̂ is a regular solution of Legendre's equation; so φ̂=0, or ν=Jθ₀ and φ̂∈ℝP_j with j≥1. If β̂≠0, then 1+2μσ√b=0, ν=4b, and (c) is a solution.
What remains are the vectors with û=π̂=K/(2θ₀), φ̂=β̂=0 and arbitrary ĉ, l̂. They form a space of dimension 2, which contains the 2-dimensional space T_{z₀}𝓩; so it is equal to T_{z₀}𝓩. ∎

### J.3 Local uniqueness for H>4/3

*If H=1/b∈(4/3,4)∖𝖡_λ, then z₀ has a neighbourhood in X in which all zeros of 𝓕 lie in 𝓩.* This follows from Lemma J1, because dim ker T=2=dim𝓩 by Lemma J2.

### J.4 Local uniqueness at H=4/3

Let z_*:=(0,0,0,σ√3/2,0,0)∈𝓩_σ (l=0, γ=1). In this section l may have either sign, so that 𝓩_σ is a manifold near z_*. *If |λ|∉{½,4,8,13,19,…}, then z_* has a neighbourhood in X in which all zeros of 𝓕 **with l≠0** lie in 𝓩.*

At z_* b=¾, θ₀=1, 2μσ√b=2λσ, ν=4+2λσ. So by Lemma J2 T_*:=D𝓕(z_*) has a kernel of dimension 2+m: besides T𝓩 there is the vector (a) with j=1, and the vector (b) with φ̂=P_j if 4+2λσ=j(j+1). By the assumption on λ this happens only for j=1, λσ=−1, and for j=2, λσ=1; (c) does not occur. So m=1 for |λ|≠1 and m=2 for |λ|=1.
The additional vectors are tangent to exact solutions for Λ=0:

**Lemma J3.** *There is a submanifold 𝓔 of X of dimension 1+m that contains z_* and consists of zeros of 𝓕 with l=0.*
*Proof.* (`code/thmJ_local_rigidity.py lam0`; exact.) *m=1.* For every λ and ε∈ℝ

    Γ=F₁F₂,  P=F₂/F₁,  F₁=cosh3ε−x sinh3ε,  F₂=coshε+x sinhε,  Φ=β=0,  c=σ√3/2,  l=0  (θ=1)                                                              (J8)

is a zero of 𝓕. (For Φ=β=l=0 (D5), (D6) are two decoupled Liouville equations for ln F₁² and ln F₂². Γ²P=F₁F₂³ has the value 1 at x=±1.) With the rescaling (Γ,P,c)→(tΓ,tP,tc) this is a 2-parameter family with the tangent vectors (û,π̂,ĉ)=(1,1,c) and (û,π̂)=(−2x,4x) at z_*. (With x→−x, (J8) is the near-horizon geometry of the extremal dipole ring of Emparan, hep-th/0402149, as given in arXiv:1104.2260, section 4.2, with λ_there=tanh3ε, q_there=tanhε.
So for Λ=0 the statement of Theorem J is false. A footnote in the introduction of arXiv:2611.26287 points to this effect: finite-radius corrections can change the near-horizon geometry of an extremal ring.)
*m=2.* A change of orientation maps (λ,c,β) to (−λ,−c,−β) and leaves (D4)–(D6) and the ring conditions unchanged; so let λ=1. Put Φ=(√3/2)f, c=(√3/2)C, y=1−x. For real numbers q>0, f₀, C, β there is one formal power series solution (Γ,P,f)(y) of (D4)–(D6) with l=0, Q=1−x² and Γ=1, P=q, f=f₀ at y=0; its coefficients are rational functions of
(q,f₀,C,β) with powers of q as denominators. Let 𝗀, 𝗇, 𝗉 be the Taylor polynomials of Γ, Γf, Γ²P of degree 2, 2, 4. With s:=C+f₀², t:=β+3Cf₀+f₀³ they begin with

    𝗀 = 1+[(s²+2qf₀²+q²−2q)/(2q)]y+… ,      𝗇 = f₀+[(f₀s²−st−2qf₀s−2qf₀+2qf₀³)/(2q)]y+… ,      𝗉 = q+[(t²+3qs²+3q²f₀²+q³−4q²)/(2q)]y+… ;

all coefficients are printed by the command `coef`. Then Γ=𝗀, f=𝗇/𝗀, P=𝗉/𝗀² *solves (D4)–(D6) identically in q, f₀, C, β* (three polynomial identities in five variables, checked exactly). (That Γ is quadratic and the potentials are quotients of quadratic polynomials by Γ is known from the general solution of Kunduri and Lucietti, arXiv:1104.2260, section 4.1.)
For (q,f₀,C,β)=(1,0,σ,0) this is z_*, with 𝗀=𝗉=1, 𝗇=0. So for parameters close to these values 𝗀 and 𝗉 are positive on [−1,1], and the first six components of (J5) vanish. The two ring conditions are analytic functions of (q,f₀,C,β). At (1,0,σ,0) their differentials are 2(1−3/ν)β̂ with ν=4+2σ∈{6,2}, and 2(q̂−3σĈ); they are linearly independent. So the common zeros form a
2-dimensional manifold there. Together with the rescaling (which acts on the value Γ(y=0)=1) we get a 3-dimensional manifold; it is embedded in X because the values of Γ, P, Φ at y=0, c and β are coordinates on it. ∎

*Reduced equation.* Let Pr be a projection of Y onto im T_*. As in Lemma J1, 𝓜:={Pr∘𝓕=0} is near z_* a real-analytic manifold of dimension 2+m with T_{z_*}𝓜=ker T_*, and it contains all zeros of 𝓕 near z_*. T𝓩 contains vectors with l̂≠0. So {l=0}∩𝓜 is a manifold of dimension 1+m; it contains 𝓔, so it coincides with 𝓔 near z_*. On 𝓜 choose real-analytic coordinates
(a,l,s)∈ℝ×ℝ×ℝ^m such that 𝓩={s=0}, and such that s=0, a=0 is the curve l↦z_l of the points of 𝓩 with γ=1. For g:=(1−Pr)∘𝓕|_𝓜 we have g=0 for s=0 and g=0 for l=0. So

    g(a,l,s) = l·𝖶(a,l,s)s                                                                                                                                     (J9)

with a matrix 𝖶 that is real-analytic near 0. *If 𝖶(0,0,0) is injective, then so is 𝖶(a,l,s) near 0; for l≠0 g=0 then implies s=0, i.e. z∈𝓩.* This is the claim.

*𝖶(0,0,0) is injective.* Suppose 𝖶(0,0,0)s̄=0. Let e(l):=Σs̄_i∂_{s_i}∈T_{z_l}𝓜. By (J9) y(l):=D𝓕(z_l)e(l)=l𝖶(0,l,0)s̄=O(l²). For ẑ∈X and y=D𝓕(z_l)ẑ let y_U, y_Π, y_Φ∈C⁰ be the second, fourth and sixth component. By definition (1−x²)θ₀y_U=(1−x²)θ₀û'−∫_{−1}^x(δ𝓡_U)^∘, and similarly for the others. If ψ is a polynomial with ∫ψ=0, then integration by parts gives
∫ψ'(1−x²)θ₀y_U=∫ψ'(1−x²)θ₀û'+∫ψδ𝓡_U. With δ𝓡_U−δ𝓡_Π=−2ŵ, δ𝓡_Φ=−νφ̂−σ√bβ̂ and ψ=x, resp. ψ=P_j, this becomes

    ∫(1−x²)θ₀(y_U−y_Π)dx = 2(θ₀−1)∫xŵ dx = −6l∫xŵ dx ,          ∫P_j'(1−x²)θ₀y_Φ dx = (Jθ₀−ν)∫P_jφ̂ dx .                                                    (J10)

Take ẑ=e(l)=e(0)+O(l). The left sides are O(l²). So ∫xŵ=0 for e(0). If m=2, take the j with ν=J at l=0; by (J6) db/dl=−3/2, dθ₀/dl=−3, so

    d/dl (ν−Jθ₀)|_{l=0} = −6−2λσ+3J = 2(J−1) ≠ 0 ,                                                                                                             (J11)

and also ∫P_jφ̂=0 for e(0). Now e(0)∈ker T_*, so by Lemma J2 it is the sum of a vector in T𝓩 and multiples of the vectors (a) with j=1, ŵ=x, and (b), φ̂=P_j; both multiples are zero, and e(0)∈T𝓩. So s̄=0. ∎

*Remark (the excluded values cannot be admitted).* For all functions U, Π, Φ, Q with Q''=−2+6lΓ one has, with ρ_U:=(QU')'−𝓡_U, ρ_Π:=(QΠ')'−𝓡_Π, ρ_Φ:=(QΦ'/P)'−𝓡_Φ,

    (Q𝒞)' = (2QU'+QΠ'−2Q')ρ_U + (QU'+2QΠ'−Q')ρ_Π + 8QΦ'ρ_Φ ,
    𝒞 := Q(U'²+U'Π'+Π'²) − Q'(2U'+Π') + 4QΦ'²/P + β̃²/(ΓP²) + 4c̃²/(ΓP) + 4Φ²/Γ + P/Γ + 6lΓ − 4                                                                (J13)

(`code/thmJ_local_rigidity.py excl`, exact). Choose Pr such that the range of 1−Pr consists of smooth functions. Then QU', QΠ', QΦ'/P are C¹ on [−1,1] for z∈𝓜, Q vanishes at both poles and 𝒞 is bounded; so the integral of the right side of (J13) is zero. This is one linear relation between the components of g=(1−Pr)∘𝓕|_𝓜. At BTZ×S² its right side is −Q'(2ρ_U+ρ_Π).

(i) *|λ|=(J−4)/2, J=j(j+1), j≥3, σ=sign λ.* Here ker T_* is spanned by T𝓩, the vector (a) with j=1 and the vector (b) with φ̂=P_j, but part m=2 of Lemma J3 is not available. For l=0 one has δ𝓡_U=−2û+K, δ𝓡_Π=−2π̂+K; so the calculation before (J10) shows that ∫(1−x²)y_U=∫(1−x²)y_Π=∫P_j'(1−x²)y_Φ=0 on the image of T_*, and as this has codimension 3, these conditions define it. So we can choose Pr such that g consists of y_U=κ_U, y_Π=κ_Π, y_Φ=κ_ΦP_j' with numbers κ, i.e.
ρ_U=κ_UQ', ρ_Π=κ_ΠQ', ρ_Φ=κ_Φ(QP_j'/P)', and the integral of (J13) reads 2κ_U+κ_Π=o(|κ|) for z→z_*. Hence near z_* κ_U=κ_Φ=0 implies g=0. On 𝓜 put l=ε², U−Π=εS₁x+…, Φ=(√3/2)εS₂P_j+…, where the dots contain no term with x, resp. P_j, and let the mean of U be zero. Then κ_U and κ_Φ have no terms of order ε and ε², and the terms of order ε³ are proportional to

    S₁(α_jS₂²−2) ,     S₂(d_jS₁²−e_jS₂²−2(J−1)) ,          α_j=2(J−2)(J−6)/((2j+1)(4J−3)),   d_j=2(J−2)(J−6)/(9(4J−3)),   e_j>0 .                                (J14)

This is an exact calculation for each j with 3≤j≤40 (`excl`; e_j=560/143, 3168/221, 143584/4199 for j=3, 4, 5). The zero S₂²=2/α_j, S₁²=(2(J−1)+2e_j/α_j)/d_j is nondegenerate. So by the implicit function theorem there is a curve of zeros of 𝓕, i.e. of inhomogeneous near-horizon geometries with Λ=−ε²<0, which tends to AdS3×S² for ε→0.

(ii) *H₀∈𝖡_λ.* Suppose that for one σ exactly one of the conditions (J1)–(J3) holds at H₀, for one j, and that it is (J1) or (J2). Then dim ker T=3, g has two components, and by (J13) g=0 is one real equation s·𝗁(a,l,s)=0. By the calculation (J10) with P_j', ∂_l𝗁≠0 at z₀, because d(Jθ₀−2)/db=2J and, where ν=Jθ₀, d(ν−Jθ₀)/db=2−J−(J+2)/(4b)≠0. So a curve of inhomogeneous near-horizon geometries starts at H₀.

### J.5 Proof of Theorem J

Suppose that the theorem is false. Then there are near-horizon geometries N_i and numbers γ_i with 𝖽_{γ_i}(N_i)→0, H_i∈𝖨, which are not BTZ×S². By rescaling we may assume γ_i=1. After passing to a subsequence H_i→H_∞∈𝖨 and l_i→l_∞=(3H_∞−4)/(6H_∞)∈[0,1/3). The corresponding zeros z_i=(U_i,Π_i,Φ_i,c_i,β_i,l_i) satisfy (U_i,Π_i,Φ_i)→0 in C¹. Integrating
(D6) over [−1,1] we get (4/3)∫c̃_i²/(Γ_iP_i)→2−4l_∞, so c_i²→¾(1−2l_∞)>0; integrating (D5) we get ∫β̃_i²/(Γ_iP_i²)→0, so β_i→0. So a subsequence converges in X to a point of 𝓩_σ with γ=1, l=l_∞, for σ=1 or σ=−1. By J.3 (if l_∞>0) or J.4 (if l_∞=0; l_i>0) z_i∈𝓩 for large i, i.e. N_i is BTZ×S²: a contradiction. ∎

### J.6 Rings in global AdS5

*Dependence of the normal form on the geometry.* Let N_τ be near-horizon geometries on the same S¹×S², with the same action of U(1)², whose data (h_a,𝖥,γ_{ab},F|_{r=0}) in Gaussian null form depend continuously on τ with respect to the norm of C². In the coordinates of (D1) r_{Gauss}=Γr, so h=Γ^{−1}k_♭−dlnΓ, 𝖥=(|k|²−C²Γ)/Γ², F(∂_r,∂_v)|_{r=0}=Φ/Γ (r=r_{Gauss}).
As k is a Killing field of γ, ∇^a(∇_aΓ+Γh_a)=0. The adjoint of the operator Γ↦∇^a(∇_aΓ+Γh_a) is f↦∇²f−h^a∇_af, whose kernel consists of the constants by the maximum principle; the index is zero. So Γ is determined up to a factor and, if it is normalised by ∫Γ=1, depends continuously on τ in C². Then k^a=γ^{ab}(∇_bΓ+Γh_b) is a combination of the generators of U(1)² with constant
coefficients that depend continuously on τ; so do |k|²∈C², C²=(|k|²−Γ²𝖥)/Γ>0 and Φ. A constant factor in Γ (and k) gives C²=1. The function x is given by dx=const·ι_{∂₂}ι_{∂₁}vol_γ and x=±1 at the poles, so it depends continuously on τ, too. Functions on S² that are invariant under rotations and close in C² are close in C¹([−1,1]) as functions of x. *So the functions (lnΓ, lnP, Φ) of the normal form depend continuously on τ in C¹([−1,1]) as long as k∦v.*

**Corollary J4.** *Let λ∈ℝ, Λ<0.*
 1. *Let 𝖨, δ be as in Theorem J, and let (M,g,F) be a smooth extremal black ring in global AdS5 (F.6) with a near-horizon geometry N that satisfies 𝖽_{γ₀}(N)<δ for a γ₀ as in Theorem J. Then N is BTZ×S², (I) of Corollary F1 holds, and 𝓑²/|Λ| lies in a countable set that depends only on λ.*
 2. *Let (M_τ,g_τ,F_τ), τ in an interval, be smooth extremal black rings in global AdS5 with the same Λ and λ whose near-horizon data depend continuously on τ in the sense above. If N_{τ₀} is BTZ×S² with H∉𝖡_λ for one τ₀, then all N_τ are BTZ×S² with the same value of 𝓑²/|Λ|.*
 3. *Let |λ|∉{½,4,8,13,19,…}. There is no such family, τ∈[0,∞), with 𝖽_{γ(τ)}(N_τ)→0 and |Λ|γ(τ)→0 for τ→∞ (for some function γ(τ)>0), i.e. whose near-horizon geometry tends to AdS3×S² with a radius that is small compared with that of AdS5.*

*Proof.* 1. Theorem J and Corollary F8. 2. The set of the τ for which N_τ is BTZ×S² with the given H is closed, because the equations ∇h=0, ∇F=0, 𝓔=0 on S¹×S² and the values of |h|², 𝓑² and of the curvature are preserved in the limit. It is open: if τ₁ belongs to it, then by Theorem J with 𝖨={H} N_τ is BTZ×S² for all τ in an interval around τ₁, and there H(τ) is a continuous function with values in a countable set (part 1), so it is constant. 3. Theorem J with 𝖨=[4/3,4/3+ε] shows that
N_τ is BTZ×S² for τ≥τ₁. By part 1 H(τ) is constant for τ≥τ₁, and H(τ)>4/3. But H(τ)→4/3, because |Λ|γ(τ)→0. ∎

Let |λ|∉{½,4,8,13,19,…} be fixed. Part 1 and Corollary F9 together: if |Λ|γ₀ is small, a smooth ring whose near-horizon geometry is close to AdS3×S² agrees with extremal BTZ×S² at the horizon up to an order that tends to infinity for |Λ|γ₀→0. Theorem J itself uses only the field equations and the form (D1), i.e. the U(1)² symmetry; so it holds for the near-horizon geometry of every
U(1)²-invariant extremal ring whose horizon is regular enough to have one, whatever the asymptotics.

*The candidates of arXiv:2611.26287.* That paper constructs extremal rings in global AdS5 (minimal gauged supergravity) at leading order: an extremal black string of the theory with Λ=0 is bent into a circle, with an S² that is small compared with the ring and with the AdS radius. Three candidate branches "for a regular extremal completion" remain there; the local seed is in each case one of the strings (metrics as given there, up to a boost along z and, for the purely magnetic null wave (Q=0), the reflection z→−z; A is not repeated here)

    supersymmetric:  ds² = −f²(dt+ω̂dz)²+f^{−1}(dz²+dr²+r²dΩ²),   f^{−1}=1+Q/r+q²/(4r²),   ω̂=3q/(2r)+3qQ/(4r²)+q³/(8r³),   Q>q>0,
    null wave:       ds² = V²(dr²+r²dΩ²)+V^{−1}(−dt²+dz²)+W(dt−dz)²,   V=1+q/(2r),   W=𝗐/(2rV)+(3Q²/(2qrV⁴))(1+q/(2r)+q²/(12r²)),   𝗐,q>0 .              (J12)

**Corollary J5.** *Let |λ|=1, and let (g_*,F_*) be one of the strings (J12), |λ|=1, Λ=0. There is no sequence of solutions (g_j,F_j) with (R1) and Λ_j<0, Λ_j→0 for which, in Gaussian null coordinates (v,r,z,θ,φ) near ℋ with components independent of v, z, φ, the data (h_a,𝖥,γ_{ab},F) at r=0 converge in C² and the functions ψ_j=∂_r(F_j²)|_{r=0} converge uniformly to those of (g_*,F_*).*

*Proof.* The horizon r=0 of (g_*,F_*) has an S² of radius q/2, F²=6/q² there and 𝓑=√3/q up to the sign; so 𝓔=0, and the near-horizon geometry is AdS3×S² with Λ=0. By the continuity of the normal form 𝖽_{γ₀}(N_j)→0 for the value γ₀ of Γ that belongs to g_*, and |Λ_j|γ₀→0. By Theorem J with 𝖨=[4/3,4/3+ε] N_j is BTZ×S² for large j, and by part 2 of Corollary F9 the mean of ψ_j over the S² is zero. So the same is true for ψ_*.
But F_*² is a function of r with dF_*²/dr=−48Q/q⁴, resp. −48/q³, at r=0 (`code/thmF_first_order.py`), and r is a regular coordinate there: along null geodesics transversal to the horizon (dr/ds)²→3(Q²−q²)/q², resp. 𝗐/q (s: affine parameter, p_z=0, p_t=−1). So ψ_* is a constant different from zero: a contradiction. ∎

Suppose that extremal rings with U(1)² symmetry exist near one of these branches, and that for |Λ|q²→0 the string describes them up to and including the first order at the horizon. Then their horizons are not C^∞ if |Λ|q² is small enough. (Only first-order data are used; so instead of C^∞ finitely many derivatives suffice in Corollary F9, part 2, and in Corollary J5. We do not count them.)
The reason is simple: in linear perturbation theory about the throat a homogeneous change of the radius of the S² along the transverse direction goes like rⁿ with n(n+1)=1+4/(3H) (ℓ=0; table in C.4); so n=1 for Λ=0, as in (J12), but n<1 for every Λ<0. One should therefore *expect* that such rings, if they exist, have a horizon at which the metric is not C¹ in Gaussian null coordinates, like
generic extremal black holes in AdS4 (arXiv:2210.02473). This expectation is not proved here. In addition the mode (P2) with ℓ=1 has n=0 for Λ=0 and −1<n<0 for every Λ<0; it grows towards the horizon, and unless its amplitude vanishes the throat itself is lost (K.8). By Theorem K a completion of the null wave with Q=0 to a ring in global AdS5 that has F∧F=0 and satisfies (𝖠1), (𝖠2) has no near-horizon geometry in the sense of (R1′) (end of K.8).

### J.7 Checks and relation to the literature

*Exact* (`thmJ_local_rigidity.py lin`, `lam0`, `excl`): the linearisation (J7), the statements about θ̂(±1) for j≤7, (J11), (J8) and its relation to the dipole ring, the identities for |λ|=1, the differentials of the two ring conditions, (J13), and (J14) for 3≤j≤40.
*Independent check of 𝖡_λ:* a perturbation of the near-horizon data is a perturbation (C6) of order n=0. `order0` uses the linearised 5D equations of C.4 (`deform_lin.py`) for n=0. For ℓ=0, 1, …, 5, λ=0, ½, 0.8, 1, 3/2 and both signs of h their kernel consists of diffeomorphisms of S¹×S² and gauge transformations (dimension 2 for ℓ=0, 3 for ℓ=1, 4 for ℓ≥2), except at the values of H given by (J1), (J2) with j=ℓ and, for ℓ=0, by (J3), where it is
larger by the multiplicity (scan 4/3<H<3.9, agreement better than 10⁻⁶). Formally (J1), (J2), (J3) are the conditions (P2), q(−h(n+1))=0 and h(n+1)=2μ of C.2 for n=0 (h=−σ√H, see G.3, Step 2).
*Numerical* (Legendre collocation of the nonlinear equations (D4)–(D6) and the two ring conditions): `num`: the kernel of the linearisation has dimension 2 for H<3.49 except at the values (J1)–(J3), where it is larger by their multiplicity (λ=0, ½, 1, 3/2, both signs of c). `nonlin`: if the amplitude s of ŵ (and for |λ|=1 of φ̂) is kept fixed, the smallest residual is
κls with a constant κ (9.1; 15.5 and 4.1) for l=10⁻⁴,…,10⁻² and s=0.02,…,0.1, as (J9) predicts; and minimisation from random points at a distance of about 0.05 leads back to BTZ×S² in all 144 runs (λ=0, 0.3, 1; H=1.36, 1.48, 1.67). `excl`: the branch (i) of J.4 continued on the full nonlinear equations; for |λ|=4, 8, 13 and l=2.5·10⁻⁷ the coefficient of x in U−Π divided by √l is 11.98497, 10.31767, 9.83626 (limit according to (J14): 11.98491, 10.31764, 9.83624).

*Literature.* The explicit solutions for Λ=0 and |λ|=1 are a parametrisation of a part of the near-horizon geometries found by Kunduri and Lucietti (arXiv:1104.2260), who determine the functional form of all near-horizon geometries of minimal ungauged supergravity with U(1)² symmetry. A local uniqueness theorem of the same kind for vacuum near-horizon geometries, near that of extreme Kerr, was proved by Chruściel, Szybka and Tod (arXiv:1707.01118, abstract).
For Λ<0 no statement of the type of Theorem J is known to us.
