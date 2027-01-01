## L. Rings in global AdS5 must rotate along the S², and for λ≠0 also along the S¹

Theorem K excludes rings by a condition on the Maxwell field. In this part the conditions concern the metric only, and the field is arbitrary. We show: there is no static extremal ring in global AdS5; there is none without rotation along the S²; and for λ≠0 there is none without rotation along the S¹.
Two things are used. The near-horizon equations are simple if one of the generators of U(1)² is orthogonal to the other Killing fields (Lemma L1). And without rotation along the S² the electric field is parallel to the magnetic field lines, the curves A₁=const of the orbit space; along these lines two quantities are conserved, one of which is known at the horizon and the other one at the axis of ∂₂, i.e. at the set {∂₂=0} in the exterior. This makes the ring purely magnetic (Lemma L2), and Theorem K applies.
(For λ≠0 the proof of Lemma L2 was found by the referee of an earlier version of this part, `reviews/review_L_1.md`, (c1). That version treated λ≠0 with the expansion of L.5, i.e. only for smooth horizons and with exceptions.)

### L.1 Statement

Let (M,g,F) be a ring with a near-horizon geometry in global AdS5: the definition in F.6 with (R1′) of K.1 instead of (R1). This includes every smooth extremal black ring in global AdS5. As in F.6, M is the exterior without ℋ; ∂₁ rotates the S² of the horizon, ∂₂ the S¹. We consider the conditions

 (S0) g(ξ,∂₁)=g(ξ,∂₂)=0 on M  (static);
 (S1) g(∂₁,ξ)=g(∂₁,∂₂)=0 on M  (no rotation along the S²);
 (S2) g(∂₂,ξ)=g(∂₂,∂₁)=0 on M  (no rotation along the S¹).

By (F12) they say that the metric is locally invariant under v→−v, φ¹→−φ¹, φ²→−φ², respectively, where dv, dφ¹, dφ² are the closed 1-forms θ^a of L.3. Nothing is assumed about the field. "The ring rotates along the S²" means in this part only that (S1) does not hold, i.e. that g(∂₁,ξ) and g(∂₁,∂₂) do not both vanish identically in the exterior; it does not say that an angular momentum or an angular velocity is different from zero. The same holds for the S¹ and (S2).

**Theorem L.** *Let Λ<0, λ∈ℝ, and let (M,g,F) be a ring with a near-horizon geometry in global AdS5.*
 1. *It is not static: no Killing field T=ξ+c₁∂₁+c₂∂₂ with constants c₁, c₂ is hypersurface-orthogonal.*
 2. *If λ≠0, then (S2) does not hold.*
 3. *If (𝖠1), (𝖠2) hold, then (S1) does not hold.*

(𝖠1), (𝖠2) are the assumptions of Theorem K: the conformal boundary is that of AdS5, and there are no closed timelike curves. *In words:* under these assumptions an extremal ring in global AdS5 rotates along its S², and for λ≠0, in particular in minimal gauged supergravity, along both circles.

Part 1 concerns the Killing fields in 𝔞=span(ξ,∂₁,∂₂); a combination of ∂₁ and ∂₂ alone vanishes at the centre and is not timelike there. Part 2 is a statement about near-horizon geometries (Lemma L1 (b)); it holds for every extremal solution with horizon S¹×S², whatever the asymptotics. The proofs of the parts 1 and 3 use the axis of ∂₂. They do not apply to locally AdS5 ends with boundary ℝ×S¹×S², where ∂₂ has no zeros, and they must not: the solution of Theorem A is static and does not rotate at all. What remains true there is said in L.5.

### L.2 Near-horizon geometries with γ₁₂=0

**Lemma L1.** *Let N be a near-horizon geometry (D1) with sections S¹×S² and Λ<0; ∂₁ is the generator that vanishes at the poles. Let γ₁₂=0.*
 (a) *If k¹=0, then q≠0, a₂'=0, a₁'≠0 on [x₋,x₊], and N belongs to one of the following classes:*
   (i) *Φ=0, k²≠0, a₁'=c/(Γγ₂₂) with a constant c≠0 (N is purely magnetic);*
   (ii) *λ=0, k=0, Φ=e≠0;*
   (iii) *λ≠0, Φ is a constant ≠0, and N is of type II (C.1).*
 (b) *If k²=0, then λ=0.*

*Proof of (a).* Let k≠0, so k=k²∂₂ is not parallel to ∂₁. In the frame of D.2 with the vectors k and −∂₁/k² (this keeps det γ and the orientation) we have ω=0 and P=(k²)²γ₂₂>0. By (D3) β+4cΦ+(4μ/3)Φ³=0 for all x. This polynomial in Φ is not identically zero: for μ=0 Theorem D gives c≠0. So the continuous function Φ is constant, and so is c̃=c+μΦ². (D4) becomes Φ(P+2μc̃)=0. As Φ=e+k²a₂ in the original basis, a₂'=0; and q≠0 by Theorem D.
*If Φ=0,* then c̃=c, and by (D3) the derivative of a(−∂₁/k²)=−a₁/k² is c/(ΓP). So a₁' is a constant multiple of 1/(Γγ₂₂), and the constant is ≠0 because q≠0. This is (i).
*If Φ≠0,* then P=−2μc̃ is constant, so μ≠0 and c̃≠0, and (D5), multiplied with Γ, reads 2lΓ²=P+(4/3)Φ²−(4/3)c̃²/P. So Γ is constant, a₁'=−k²c̃/(ΓP) is a constant ≠0, and Q''=6lΓ−2C² is constant. As at the end of the proof of Lemma K4, (Γ/Q)dx²+(Q/(Γγ₂₂))(dφ¹)² is a round metric, and N is invariant under U(1)×SO(3), so it has the form (C1), with 𝓔≠0 because of Φ≠0. This is (iii).
Let k=0. By Theorem D λ=0 and q≠0; and Φ=e. In the notation of D.3 (frame ∂₁=v, ω=0) (D7) gives Z'=0, and Z=0 at the poles, so Z=0 and a₂'=0; and then W'=0, so Qa₁'/p=W is constant. q≠0 implies W≠0, and a₁'=W/(Γf)≠0. If e were 0, the integral of (D8) would read 0=2l∫Γ+(4/3)∫Qa₁'²/p>0. So e≠0, and this is (ii).

*Proof of (b).* If k=0, then λ=0 by Theorem D. Let k=k¹∂₁≠0, and suppose λ≠0. In the frame with the vectors k and ∂₂/k¹ the first integrals (D3) and equation (D4) hold on (x₋,x₊), where P=|k|²>0, with ω=0. As μ≠0, β+4cΦ+(4μ/3)Φ³=0 implies that Φ is constant; so a₁'=0, and (D4) gives Φ(P+2μc̃)=0. P is not constant, because it vanishes at the poles. So Φ=0, and (D3) reads ΓP·a(∂₂/k¹)'=c. For x→x_± P→0, while the derivatives of a_i are bounded (D.3). So c=0, a₂'=0, and F_N=0. But there is no vacuum near-horizon geometry with sections S¹×S² and Λ<0 (arXiv:1808.02727). ∎

(The relevant components of the 5D field equations for γ₁₂=0 are verified directly in `code/thmL_equations.py`, lines B1–B5.)

### L.3 Rings without rotation along the S² are purely magnetic

Let (M,g,F) be as in Theorem L. By Lemma F6 (see K.1 for (R1′)) and Lemma F4, (R2) holds and g, F and the Killing fields are real-analytic on M. Let M' be the set of points with trivial isotropy group, and let θ^v, θ^1, θ^2 be the 1-forms on M' that vanish on 𝔞^⊥ and are dual to ξ, ∂₁, ∂₂. They are closed by (F12). The 1-forms dA_v:=−ι_ξF, dA₁:=−ι_{∂₁}F, dA₂:=−ι_{∂₂}F are closed and annihilate 𝔞 (F.6, Step 1); A_v, A₁, A₂ are functions on the orbit space. As ι⋆F=0,

    F=Σ_a dA_a∧θ^a,        F_{aρ}F_b{}^ρ=⟨dA_a,dA_b⟩            (a,b∈{v,1,2}).                                                                       (L1)

*Consequences of (S1).* Let P=g(ξ,ξ), Y=g(ξ,∂₂), Z=g(∂₂,∂₂), D=Y²−PZ and R={∂₂=0} be as in K.2; q denotes here the metric of the planes 𝔞^⊥, not the dipole charge, and ⋆_q its Hodge operator, a rotation by 90° (in the direction that belongs to the orientation of D.1). The derivation of (K3) uses only the first two equations of (K1), so D>0 on M∖R and |∂₁|²>0 where ∂₁≠0. The metric is invariant under φ¹→−φ¹, so R(∂₁,ξ)=R(∂₁,∂₂)=0, and by the field equations and (L1)

    ⟨dA₁,dA_v⟩=0,        ⟨dA₁,dA₂⟩=0 .                                                                                                             (L2)

The planes 𝔞^⊥ are two-dimensional; so dA_v∧dA₂=0 where dA₁≠0. Consider the 1-forms

    ψ:=(|∂₁|/√D)·⋆_q(Z dA_v−Y dA₂),        χ:=(|∂₁|/√D)·⋆_q(Y dA_v−P dA₂)                on M'.                                                       (L3)

Up to a sign they are ι_{∂₂}ι_{∂₁}⋆F and ι_ξι_{∂₁}⋆F; so they are the restrictions of smooth 1-forms on M that annihilate 𝔞, and ψ=0 on R. *Reason:* ι_{Y'}ι_{X'}⋆F=±⋆(F∧X'^♭∧Y'^♭); by (S1) ∂₁^♭=|∂₁|²θ^1, ∂₂^♭=Yθ^v+Zθ^2, ξ^♭=Pθ^v+Yθ^2; so F∧∂₁^♭∧∂₂^♭=|∂₁|²(Z dA_v−Y dA₂)∧θ^v∧θ^1∧θ^2, and in the same way for ξ^♭; and ⋆(α∧θ^v∧θ^1∧θ^2)=±(|∂₁|²D)^{−1/2}⋆_qα for α orthogonal to 𝔞.
By (L2) Z dA_v−Y dA₂ and Y dA_v−P dA₂ are orthogonal to dA₁. So where dA₁≠0

    ψ=𝗀 dA₁,        χ=𝗁 dA₁,        with 𝗀=⟨ψ,dA₁⟩/|dA₁|², 𝗁=⟨χ,dA₁⟩/|dA₁|² .                                                                          (L4)

(dA₁ is spacelike where it does not vanish, because it annihilates a timelike vector.) *Maxwell equations.* Contracted with θ^v, θ^2 and θ^1 they are, with the orientation of D.1 (`thmL_equations.py`, lines A2, A4),

    dψ=2μ dA₂∧dA₁,        dχ=2μ dA_v∧dA₁,        ∇_μ(|∂₁|^{−2}∇^μA₁)=0 .                                                                          (L5)

(The right-hand side of the third one is a multiple of dA₂∧dA_v, which vanishes where dA₁≠0, and hence everywhere if A₁ is not constant.) With (L4) the first two say that (d𝗀−2μ dA₂)∧dA₁=0 and (d𝗁−2μ dA_v)∧dA₁=0: **𝗀−2μA₂ and 𝗁−2μA_v are constant along the curves A₁=const in the orbit space.** These curves are the magnetic field lines; (L4) says that under (S1) the electric field is parallel to them.

**Lemma L2.** *Let Λ<0, λ∈ℝ, and let a ring with a near-horizon geometry in global AdS5 satisfy (S1). Then it is purely magnetic.*

*Proof.* By (S1) and (R1′) γ₁₂=0, and γ_{1j}k^j=0, so k¹=0. By Lemma L1 (a) a₁'≠0 on (x₋,x₊). As ∂_xA₁=−F(∂₁,∂_x)→a₁'(x) for r→0, A₁ is not constant, and by analyticity it is not constant on any open set.

(i) *There is a point p∈R, not the centre, with dA₁≠0.* Suppose dA₁=0 at all points of R. Let p∈R be different from the centre. In the quotient of a neighbourhood of p by the flows of ξ and ∂₁, a Riemannian 3-manifold, the third equation (L5) reads ΔA₁+⟨∇w,∇A₁⟩=0 with an analytic invariant function w. Let ϱ₂ be the distance from the axis, the image of R, and s the arc length along it.
Invariant analytic functions are power series in ϱ₂² whose coefficients are analytic functions of s. So A₁=const+ϱ₂^{2j}(e(s)+O(ϱ₂²)) with j≥1 and e≢0, and ⟨∇w,∇A₁⟩=O(ϱ₂^{2j}). So the leading term of the equation is 4j²ϱ₂^{2j−2}e(s)=0: a contradiction.

(ii) *ψ=2μ𝖻 dA₁ on M, where 𝖻:=A₂−A₂|_R.* (A₂ is constant on R, because dA₂=−ι_{∂₂}F=0 there and R is connected.) Let p be as in (i). ∂₂ rotates the plane normal to R at p, and A₁ is invariant; so dA₁(p) vanishes on this plane, and the derivative of A₁ along R is not zero at p. In the orbit space, which near p is a half disc bounded by a piece of R̂, the curves A₁=const near p are therefore transversal to R̂: they fill a neighbourhood of p, and each of them ends on R̂. On R ψ=0, so 𝗀, which is continuous near p, vanishes on R̂; and 𝖻=0 there. As 𝗀−2μ𝖻 is constant along the curves, 𝗀=2μ𝖻 near p. So ψ=2μ𝖻 dA₁ near p, and by analyticity on M.

(iii) *χ=2μ𝖾 dA₁ on M, where 𝖾:=A_v−A_v|_ℋ.* By (R1′) the components of F and ⋆F with respect to r^{-1}∂_v, r∂_r, ∂₂ and vector fields on S² are bounded for r→0. So ∂_xA_v=−F(ξ,∂_x) and r∂_rA_v are O(r), and A_v tends to a constant A_v|_ℋ. And χ(∂_x)=±⋆F(∂₁,ξ,∂_x)=O(r), while ∂_xA₁→a₁'(x)≠0; both hold locally uniformly on (x₋,x₊). Hence 𝗁→0 for r→0. As in the proof of Lemma K0, part 2 (ii), A₁(r,x)→a₁(x) with a suitable constant in a₁; so every value strictly between a₁(x₋) and a₁(x₊) belongs to a curve A₁=const that runs into ℋ (it is a graph x=x(r), 0<r<r₁, and stays away from the poles). 𝗁−2μ𝖾 is constant along it and tends to 0, so 𝗁=2μ𝖾 on it. These curves fill an open set. So χ=2μ𝖾 dA₁ there, and by analyticity on M.

(iv) *First-order equations.* Let ν:=(√D/|∂₁|)⋆_q dA₁; by the third equation (L5) this 1-form is closed. As ⋆_q²=−1, (ii) and (iii) say that on M'

    Z d𝖾−Y d𝖻 = −2μ𝖻 ν,        Y d𝖾−P d𝖻 = −2μ𝖾 ν,        or        D d𝖻 = 2μ(Y𝖻−Z𝖾) ν,        D d𝖾 = 2μ(P𝖻−Y𝖾) ν .                                (L6)

*If λ=0,* then D d𝖾=D d𝖻=0, so dA_v=dA₂=0 on M, i.e. ι_ξF=ι_{∂₂}F=0. Together with (S1) this is (K1), and the proof is complete.

(v) *If λ≠0, then 𝖾=0 on R.* Near p we use ϱ₂ and s; then q=dϱ₂²+(1+O(ϱ₂²))ds². Invariant functions are functions of ϱ₂² and s:

    P=P₀(s)+O(ϱ₂²),   Y=O(ϱ₂²),   Z=ϱ₂²+O(ϱ₂⁴),   𝖾=α(s)+O(ϱ₂²),   𝖻=ϱ₂²b₁(s)+O(ϱ₂⁴),   ν=(ϱ₂n₀(s)+O(ϱ₂³))dϱ₂+(½ϱ₂²n₀'(s)+O(ϱ₂⁴))ds,

where P₀<0 by (K3) and n₀=±(−P₀)^{1/2}∂_sA₁/|∂₁|≠0 (the ds-component of ν follows from dν=0 and ν(∂_s)=0 on R). The ds-component of the first equation (L6) is ϱ₂²α'=O(ϱ₂⁴); so α is constant. The dϱ₂- and ds-components of the second one give P₀b₁=μαn₀ and P₀b₁'=μαn₀'. Hence P₀'b₁=0. Suppose α≠0. Then b₁≠0, and P₀'=0: g(ξ,ξ) is constant along R near p, and by analyticity on all of R. But R runs into ℐ∩{z₂=0}, and there ϱ²g(ξ,ξ) has a negative limit, where ϱ is the conformal factor of F.6: some field T∈𝔞 is timelike on ℐ (F.6 (iii)); at z₂=0 it is a combination of ξ and ∂₁, where g(ξ,∂₁)=0 and |∂₁|²≥0. So g(ξ,ξ)→−∞ along R: a contradiction. So α=0.

(vi) *Conclusion.* So 𝖾=𝖻=0 for ϱ₂=0 near p. By (L6) and D=ϱ₂²(−P₀+O(ϱ₂²)) we have |∂_{ϱ₂}𝖻|≤Cϱ₂(|𝖾|+|𝖻|) and |∂_{ϱ₂}𝖾|≤C(|𝖻|/ϱ₂+ϱ₂|𝖾|). With m(ϱ₂):=sup_{[0,ϱ₂]}(|𝖾|+|𝖻|) this gives |𝖻|≤Cϱ₂²m and then |𝖾|≤C'ϱ₂²m, so m≤C''ϱ₂²m, and m=0 for small ϱ₂. So 𝖾=𝖻=0 near p, and by analyticity on M. So ι_ξF=ι_{∂₂}F=0, and with (S1) this is (K1). ∎

*Remark.* Step (v) needs that g(ξ,ξ) is not constant along the axis of ∂₂, i.e. some information from infinity. Near an axis along which it is constant (L6) does have regular solutions with α≠0. An exact example for |λ|=1, Λ=0 (found by a referee, `reviews/review_L_2.md`; `thmL_equations.py`, line A9) is

    ds²=−f²(dt+w dφ²)²+f^{−1}(dr₁²+r₁²(dφ¹)²+dr₂²+r₂²(dφ²)²),     A=(√3/2)f(dt+w dφ²)−(c₀/(2√3))(r₁²dφ¹+r₂²dφ²),     f^{−1}=a+(2/9)c₀²r₂²,   w=c₀a r₂²+c₀³r₂⁴/9

with constants a>0, c₀≠0: it satisfies (S1) and F∧F≠0, and g(∂_t,∂_t)=−1/a² on the axis r₂=0 of ∂₂.

### L.4 Proof of Theorem L

*Part 2.* By (S2) and (R1′) γ₁₂=0 and γ₂₂k²=0, so k²=0. By Lemma L1 (b) λ=0. ∎

*Part 3.* Lemma L2 and Theorem K. ∎

*Part 1.* Suppose T=ξ+c₁∂₁+c₂∂₂ satisfies T^♭∧dT^♭=0.

(i) *g(T,∂₁)=g(T,∂₂)=0 on M.* At the centre z=0 ∂₁=∂₂=0, so T=ξ, and ξ is timelike there, because 𝔞_p=ℝξ_p contains a timelike vector (Lemma F6). Let M₀ be the component of {g(T,T)≠0} that contains the centre. T^♭∧dT^♭=0 and dg(T,T)=−ι_TdT^♭ give d(T^♭/g(T,T))=0 on M₀. So the function g(T,∂_i)/g(T,T) is constant on M₀, i=1,2; it vanishes at the centre. So g(T,∂_i)=0 on the open set M₀, and by analyticity on M.

(ii) *T=ξ, k=0, λ=0.* By (R1′) g(ξ,∂_i)→0 and g(∂_j,∂_i)→γ_{ij}(x) for r→0. So c_jγ_{ij}(x)=0 for x∈(x₋,x₊), where (γ_{ij}) is positive definite; hence c₁=c₂=0. So g(ξ,∂_i)=0 on M, and r^{-1}g(ξ,∂_i)→γ_{ij}k^j gives k=0. By Theorem D λ=0 and q≠0. (For λ≠0 the proof ends here.)

(iii) *The near-horizon geometry.* We use D.3 with μ=0; Z and T are in this step the functions defined there. As Z and T vanish at the poles, (D7) gives Z=0, then T=0, and W=const. So ω=γ₁₂/γ₁₁ is a constant ω₀, a₂'=ω₀a₁', and, as in the proof of Lemma L1 (a), a₁'≠0 on [x₋,x₊] and Φ=e≠0.

(iv) *The field.* The metric is invariant under v→−v, so R(ξ,∂_i)=0 and by (L1) ⟨dA_v,dA₁⟩=⟨dA_v,dA₂⟩=0. A_v is not constant, because F(∂_v,∂_r)→−e≠0 for r→0. The planes 𝔞^⊥ are two-dimensional; so dA₁∧dA₂=0 where dA_v≠0, and by analyticity on M. Near ℋ ∂_xA₁→a₁'≠0 and ∂_xA₂→ω₀a₁'. As in the proof of Lemma K0, part 2 (ii), it follows that A₂−ω₀A₁ is constant, i.e. ι_XF=0 for X:=∂₂−ω₀∂₁.

(v) *ω₀=0, and (S1) holds.* With the forms θ^v, θ^X, θ^1 dual to the basis (ξ,X,∂₁) and G^{ab}=⟨θ^a,θ^b⟩ we have F=dA_v∧θ^v+dA₁∧θ^1. G^{Xv}=G^{1v}=0, because ξ is orthogonal to ∂₁ and ∂₂. So the Maxwell equation, contracted with θ^X and θ^1, is (K1′) for a=X and a=1. The argument that follows (K1′) in the proof of Lemma K0, with h^v=0, gives g(∂₁,X)=0 on M, because A₁ is not constant. At a point p of R other than the centre X=−ω₀∂₁, so ω₀|∂₁|²=0. But |∂₁|²≠0, because 𝔞_p=span(ξ,∂₁) is non-degenerate (Lemma F6) and g(ξ,∂₁)=0. So ω₀=0 and X=∂₂. Together with g(ξ,∂₁)=0 this is (S1).

(vi) By Lemma L2 ι_ξF=0 on M. This contradicts F(∂_v,∂_r)→−e≠0. ∎

### L.5 Smooth solutions with a locally AdS5 end

If ∂₂ has no zeros, there is no counterpart to R in the proof of Lemma L2. For smooth horizons and λ≠0 the Taylor expansion at the horizon gives the following weaker statement.

**Proposition L3.** *Let Λ<0, λ≠0, and let (M,g,F) be a connected solution with a horizon ℋ as in (R1), with sections S¹×S², that satisfies (R2) and (S1). Then N is of type II (C.1; only for λ²<3/4), or N is BTZ×S² and (CS0) holds for some n≥1, or (M,g,F) is purely magnetic, i.e. (K1) holds. For √3/2≤|λ|≤1 only the last case is possible.*

(CS0) means hn=−2μ𝓑 or h(n+1)=2μ𝓑, i.e. |h/𝓑|=4|λ|/(√3n′) with n′=n or n+1. As 2/√3<|h/𝓑|<2, this requires an integer n′ with 2|λ|/√3<n′<2|λ|: there is none for |λ|≤½ and for √3/2≤|λ|≤1.

So for √3/2≤|λ|≤1, in particular in minimal gauged supergravity, Corollary K7 applies to every smooth solution with (S1) that satisfies the other assumptions of K.9 (topology as there, (𝖠2), (𝖠3), an asymptotically locally AdS5 end): it can exist only for countably many values of 𝓑²/|Λ|, and its near-horizon geometry is BTZ×S².
(For λ=0 the Steps 1–4 below give: N belongs to class (ii) of Lemma L1, like the throat of Theorem A, or (K1) holds. Indeed, for μ=0 (L9) implies C²Γnχ₂/Z=0, so χ₂=χ_v=0.)

*Proof.* ∂₁ vanishes at the poles of the sections, so it has zeros in M; so (F12), (L1)–(L5) hold on M (F.6). As in the proof of Lemma L2 N satisfies the hypotheses of Lemma L1 (a). In case (iii) N is of type II. So let N belong to class (i), and write k:=k², Z(x):=γ₂₂; so (K11) holds, and a₁'=c/(ΓZ), c≠0.

*Step 1 (leading orders).* In the coordinates of (D1) A_v and A₂ are smooth functions of (r,x) up to r=0. They are constant on ℋ, because ι_ξF is a multiple of ξ^♭ there and a₂'=0; and ∂_rA_v|_{r=0}=Φ=0. Suppose that not all Taylor coefficients of A_v−A_v|_ℋ and A₂−A₂|_ℋ at r=0 vanish. Then there are an integer n≥1 and functions (χ₂,χ_v)≢(0,0) with

    A₂=A₂|_ℋ+rⁿχ₂(x)+O(r^{n+1}),        A_v=A_v|_ℋ+r^{n+1}χ_v(x)+O(r^{n+2}).                                                                       (L7)

On invariant functions g^{rr}=C²r²/Γ+O(r³), g^{rx}=O(r²), g^{xx}=Q/Γ+O(r). With A₁=a₁(x)+O(r) the leading terms of (L2) are (Q/Γ)a₁'χ₂'rⁿ=0 and (Q/Γ)a₁'χ_v'r^{n+1}=0. So χ₂ and χ_v are constant.

*Step 2 (Maxwell equations).* The first two equations (L5) are

    ∇_μ(G^{vv}∇^μA_v+G^{v2}∇^μA₂)=2μ{A₁,A₂}/√(−g),        ∇_μ(G^{2v}∇^μA_v+G^{22}∇^μA₂)=2μ{A_v,A₁}/√(−g),        {f,g}:=∂_rf∂_xg−∂_xf∂_rg,          (L8)

in coordinates (v,r,x,φ¹,φ²) with the orientation of D.1, and G^{vv}=−Z/D, G^{v2}=Y/D, G^{22}=−P/D with the functions P, Y, Z, D of K.2. By (K7) D=C²ΓZr²(1+O(r)). The terms of order r^{n−1} of the first equation and those of order rⁿ of the second one give (`thmL_equations.py`, lines A2, C1, C2)

    knχ₂−(n+1)χ_v = −2μ(c/Z)χ₂,        k(n+1)χ_v+(C²Γ/Z−k²)nχ₂ = 2μ(c/Z)χ_v .                                                                       (L9)

*Step 3 (BTZ×S²).* If χ₂=0, the first equation gives χ_v=0, a contradiction. So χ₂≠0. Then 2μc/Z is constant by the first equation, and μc≠0; so Z is constant. By the second equation (K11) 2lΓ²=k²Z−(4/3)c²/Z, so Γ is constant, too. As in the proof of Lemma K4, N is BTZ×S²; here C²Γ=k²Z, h=k√Z/Γ and 𝓑=c/(Γ√Z). So (L9) says (hn+2μ𝓑)χ₂=(√Z/Γ)(n+1)χ_v and (h(n+1)−2μ𝓑)χ_v=0 (line C3). Either h(n+1)=2μ𝓑, or χ_v=0 and hn=−2μ𝓑. This is (CS0).

*Step 4 (all other cases).* So if N is not BTZ×S² with (CS0), all Taylor coefficients of A_v−A_v|_ℋ and A₂−A₂|_ℋ vanish. We show that then the Taylor coefficients of (g,F) and of its image (σ̂*g,−σ̂*F) under σ̂: φ¹→−φ¹ agree. Take Gaussian null coordinates in which γ_{xφ^i}=0 at r=0. By (S1) g_{vφ¹}=g_{φ¹φ²}=0, and g_{rφ¹}=0. The closed form θ^1=∂₁^♭/|∂₁|² is dφ¹+(g_{xφ¹}/|∂₁|²)dx; so g_{xφ¹}/|∂₁|² does not depend on r, and g_{xφ¹}=0. So σ̂ is an isometry, and θ^1=dφ¹.
Those components of F that do not contain the index φ¹ are therefore linear combinations of the derivatives of A_v and A₂, with coefficients (the components of θ^v and θ^2) that grow at most like a power of 1/r. So all their Taylor coefficients vanish. N is invariant under σ̂ together with F→−F, and this map takes solutions to solutions. By Proposition F2 (g,F)=(σ̂*g,−σ̂*F) near ℋ; so ι_ξF=ι_{∂₂}F=0 near ℋ, and by analyticity on M. So (K1) holds.

*Step 5 (values of λ).* Type II needs λ²<3/4, and (CS0) an integer in the interval (2|λ|/√3,2|λ|). For √3/2≤|λ|≤1 this interval is contained in [1,2]. ∎

### L.6 Remarks

*Thin rings.* The leading-order candidates for extremal rings in global AdS5 in arXiv:2611.26287 are built from strings with a round S², which satisfy (S1). By Theorem L (S1) cannot hold exactly for a ring with a near-horizon geometry in global AdS5 with (𝖠1), (𝖠2). So a completion of one of these candidates to such a ring, if there is one, rotates along the S²; at leading order this is not visible.

*Boundary conditions for the field.* Neither the definition of a ring in F.6 nor Theorems K and L contain a condition on F at ℐ; so external fields are allowed.

*Not covered.* Rings that rotate along both circles; and, for λ=0, rings that rotate along the S² but not along the S¹ (S2): there are near-horizon geometries with this property, for example the branch of Theorem B with λ=0 (∂₂ suitably chosen), and Theorem H excludes smooth rings for all but countably many of them.
