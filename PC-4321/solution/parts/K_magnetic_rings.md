## K. Rings with F∧F=0: none in global AdS5, for any λ and without exceptional parameters

Theorem F excludes near-horizon geometries one by one, outside a countable set of parameters. Here a different argument, which is global from the start, excludes a whole class of rings: those with F∧F=0, i.e. those whose field solves the equations for every value of the Chern–Simons coupling. Such rings turn out to be *purely magnetic*: F=dA₁∧dφ¹, they have a dipole charge but no electric field, and they rotate along the S¹ only (Lemma K0). The extremal dipole ring of Emparan (arXiv:hep-th/0402149), the standard example of a smooth extremal ring for Λ=0, is of this type; we show that it has no counterpart with F∧F=0 in global AdS5 (Theorem K; assumptions (𝖠1), (𝖠2)). The horizon need not be smooth for this: it is enough that the ring has a near-horizon geometry which it approaches like a power of r (condition (R1′)). Section K.9 applies the same argument to solutions with a locally AdS5 end.
There are three ingredients: |ξ|²/g(ξ,∂₂) satisfies a linear elliptic equation without zeroth-order term, so its nodal domains extend from the horizon to infinity or to the axis of ∂₂, where the signs are known; an integral identity for the near-horizon geometry, which says something for Λ≠0 only; and the exponents of BTZ×S².

### K.1 Statement

Let (M,g,F) be a smooth extremal black ring in global AdS5, as defined in F.6. As there, M is the exterior without its boundary ℋ. By Lemmas F6 and F7 it satisfies (R1), (R2), (R3). F.6 allows any metric on ℐ=ℝ×S³. In this part we assume in addition

 (𝖠1) there is a smooth diffeomorphism ℝ×S³→ℐ that maps the conformal class of −dt²+dΩ₃² to that of ϱ²g|_ℐ (the usual meaning of "globally AdS5");
 (𝖠2) M contains no closed timelike curves.

*Regularity of the horizon.* The definition in F.6 contains (R1): g and F are C^∞ up to ℋ. For Theorem K much less is enough:

 (R1′) A neighbourhood of ℋ in M∪ℋ is 𝒢-equivariantly homeomorphic to ℝ×[0,r₀)×S¹×S²∋(v,r,φ²,·), with ℋ={r=0}; for r>0 v, r, φ² and the coordinates of S² are smooth coordinates of M, in which ξ=∂_v, ∂₂=∂_{φ²} and ∂₁ is the rotation of the S²; and there is a near-horizon geometry (g_N,F_N) with sections S¹×S², i.e. a solution of the field equations that has the form (D1) in these coordinates, such that the components of g−g_N with respect to r^{-1}∂_v, r∂_r, ∂₂ and smooth vector fields on S², together with their first and second derivatives along r∂_r and along S², are O(r^ε) for some ε>0, while the components of F−F_N are o(1).

In words: the ring has a near-horizon geometry and approaches it like a power of r. (R1) implies (R1′) with ε=1 (Step 0 in the proof of Proposition F2), and so does g∈C⁵, F∈C² up to ℋ in Gaussian null coordinates. But (R1′) also allows, for example, a term r^{1/10} in g(∂₂,∂₂), and then the metric is not even C¹ at ℋ. (The rate and the two derivatives are used in K.6 only, i.e. for the throat BTZ×S²; up to K.5 it is enough that the components of g−g_N are o(1).) We speak of a *ring with a near-horizon geometry in global AdS5* if (M,g,F) is as in F.6 with (R1′) instead of (R1); in (i) of the definition M∪ℋ∪ℐ need only be homeomorphic to ℝ×(𝔹∖𝒯), while M∪ℐ is diffeomorphic to ℝ×(𝔹∖𝒯̄).
(R2) holds for these rings, too: Lemma F6 is a statement about M, and ℋ enters its assumptions only in the third condition of (T2), which is satisfied here because ∂₂ has zeros in M.

(M,g,F) is called **purely magnetic** if on M

    g(∂₁,ξ)=0,   g(∂₁,∂₂)=0,   ι_ξF=0,   ι_{∂₂}F=0 ,                                                                                             (K1)

that is A=A₁dφ¹ and no rotation in φ¹. (These are the solutions that are invariant under σ: φ¹→−φ¹, A→−A, which is a symmetry of the field equations for every λ.) ∂₁ is the generator that vanishes at the poles of the S², so A₁dφ¹ carries the flux through the S², the dipole charge. The ring rotates along its S¹.

**Lemma K0 (F∧F=0 implies "purely magnetic").**
 1. *Let (M,g,F) satisfy (T1)–(T3) of F.6, let ∂₁ vanish at some point of M at which ∂₂≠0, and let ι_ξF=0 and ι_XF=0 for X=∂₂+c₁∂₁ with a constant c₁. If F≢0, then g(∂₁,ξ)=g(∂₁,X)=0 on M.*
 2. *Let Λ<0, and let (M,g,F) be a ring with a near-horizon geometry in global AdS5. If F∧F=0, then it is purely magnetic.*

F∧F=0 holds for example if F is purely electric or purely magnetic. Then the Chern–Simons term drops out of the field equations, and the solution solves them for every λ. In part 2 it is a consequence, not an assumption, that there is no electric field and no rotation along the S².

*Proof of 1.* By Lemma F6 (R2) holds, so by Lemma F4 g, F and the fields in 𝔞 are real-analytic on M. Let M' be the set of points with trivial isotropy group, and let θ^a be the 1-forms on M' that vanish on 𝔞^⊥ and are dual to the basis (ξ_a)=(ξ,X,∂₁) of 𝔞, a∈{v,X,1}. They are closed by (F12), and G^{ab}:=⟨θ^a,θ^b⟩ is the inverse of the Gram matrix of (ξ_a). By Step 1 of the proof of Lemma F6 (ι⋆F=0) F has no component along the planes 𝔞^⊥, so F=dA₁∧θ¹ with dA₁=−ι_{∂₁}F. Hence F∧F=0 and ∇_μF^{μν}=0. As θ^a is closed, ∇_μ(F^{μν}θ^a_ν)=0, and F^{μν}θ^a_ν=G^{a1}∇^μA₁; so

    ∇_μ( G^{a1}∇^μA₁ ) = 0        for a=v, X, 1 .                                                                                                 (K1′)

Let p∈M be a point with ∂₁=0, ∂₂≠0; it exists by assumption. Then 𝔞_p=span(ξ,X) is non-degenerate (Lemma F6). So near p the Gram matrix Ĝ of (ξ,X) is invertible, G^{11}>0 off the axis {∂₁=0}, and h^m:=G^{m1}/G^{11}=−Σ_n Ĝ^{mn}g(ξ_n,∂₁), m,n∈{v,X}, is an analytic function near p that vanishes on the axis. (K1′) gives G^{11}⟨∇h^m,∇A₁⟩=0, so ⟨∇h^m,∇A₁⟩=0 near p.
In the quotient of a neighbourhood of p by the flows of ξ and X, a Riemannian 3-manifold, let ϱ₁ be the distance from the axis and s the arc length along it. Invariant analytic functions are power series in ϱ₁² whose coefficients are analytic functions of s. A₁ is constant on the axis, because dA₁=−ι_{∂₁}F=0 there. If neither A₁ nor h^m is constant near p, then A₁=const+ϱ₁^{2j}(e(s)+O(ϱ₁²)) and h^m=ϱ₁^{2i}(f(s)+O(ϱ₁²)) with i,j≥1 and e,f≢0, and ⟨∇h^m,∇A₁⟩=4ijϱ₁^{2i+2j−2}(ef+O(ϱ₁²))≢0: a contradiction.
If A₁ is constant near p, then F=0 near p, hence F≡0. So h^v=h^X=0 near p. This means g(∂₁,ξ)=g(∂₁,X)=0 near p, and by analyticity on M. ∎

*Proof of 2.* (i) *The near-horizon geometry.* F_N≠0, because there is no vacuum near-horizon geometry with sections S¹×S² and Λ<0 (arXiv:1808.02727). By (R1′) F_N∧F_N=0. With F_N=Φdr∧dv+rΦ'dx∧dv+a_i'dx∧dφ^i from (D1) this says Φa_i'=0, i=1,2. Where Φ≠0 we have a_i'=0, hence Φ'=k^ia_i'=0; so if Φ does not vanish identically, it is a constant ≠0 and a_1'=a_2'=0 on [x₋,x₊]. Such a purely electric field is excluded by the remark in D.1. So Φ≡0.
If k=0, then e=Φ=0, and (D7) gives Z=T=0 (notation of D.3; both vanish at the poles); so the integral of (D8) is 0=2l∫Γ+(4/3)∫Qa₁'²/p>0, a contradiction. If k≠0 is parallel to ∂₁, then in the frame ∂₁=k a₁=Φ−e is constant, and Γp(a₂'−ωa₁')=c with p=|∂₁|², which vanishes at the poles; so c=0 and F_N=0, a contradiction.
So k∦∂₁. In the frame of D.2 (first vector k, second dual form dφ²) F_N=a₂'dx∧dφ² with (ΓPa₂')'=0 (line A7 of `code/thmK_equations.py`), so ΓPa₂' is a constant c≠0. In the original basis let X:=∂₂+c₁∂₁ be the multiple of k in which ∂₂ has the coefficient 1. Then F_N=a'(x)dx∧(dφ¹−c₁dφ²) with a'≠0 on (x₋,x₊).
(ii) *ι_ξF=0 and ι_XF=0.* Put dA_a:=−ι_{ξ_a}F for the basis (ξ_a)=(ξ,∂₁,∂₂), a∈{v,1,2}, with the dual forms θ^a as in the proof of part 1. As ι⋆F=0, F=Σ_adA_a∧θ^a on M', and F∧F=0 means dA_a∧dA_b=0 for all a,b. By (R1′) ∂_xA_v→0, ∂_xA₁→a'(x) and ∂_xA₂→−c₁a'(x) for r→0, locally uniformly on (x₋,x₊), and A₁(r,x)→a(x), if the constant in a is chosen such that a(x₋) is the value of A₁ on the inner axis. So near ℋ and away from the poles ∂_xA₁≠0, and A_v=𝗁_v(A₁), A₂=𝗁(A₁) with C¹ functions 𝗁_v, 𝗁. Every value α strictly between a(x₋) and a(x₊) is attained by A₁(r,·) for each small r, at a point that stays away from the poles; there 𝗁_v'(α)=∂_xA_v/∂_xA₁→0 and 𝗁'(α)=∂_xA₂/∂_xA₁→−c₁ for r→0. So 𝗁_v'≡0 and 𝗁'≡−c₁: on an open set A_v and A₂+c₁A₁ are constant, i.e. ι_ξF=0 and ι_XF=0, and by analyticity this holds on M.
(iii) *c₁=0.* On the outer axis ∂₁=0 and ∂₂≠0. So by part 1 g(∂₁,ξ)=g(∂₁,X)=0 on M. At a point p≠{z=0} with ∂₂=0 we have X=c₁∂₁, so c₁|∂₁|²=0. But 𝔞_p=span(ξ,∂₁) is non-degenerate (Lemma F6), so |∂₁|²≠0. Hence c₁=0. ∎

**Theorem K.** *Let Λ<0, λ∈ℝ. There is no smooth extremal black ring in global AdS5 with (𝖠1), (𝖠2) and F∧F=0. More generally, there is no ring with a near-horizon geometry (R1′) in global AdS5 with (𝖠1), (𝖠2) and F∧F=0.*

In other words, an extremal ring in global AdS5 with (R1′), (𝖠1), (𝖠2), for example a smooth one with (𝖠1), (𝖠2), must have F∧F≠0 somewhere. There are no exceptional parameters, and minimal gauged supergravity is included. By Lemma K0 it is enough to exclude purely magnetic rings; from K.2 on (M,g,F) is a purely magnetic ring with (R1′), (𝖠1), (𝖠2).

*Remark.* If φ¹→−φ¹ is an isometry of the ring that maps F to −F, then (K1) holds, and Theorem K applies. If it maps F to F, then ι_{∂₁}F=0, so the dipole charge and the ∂₁-component of k vanish, which contradicts Theorem D already for the near-horizon geometry. Both statements hold for every λ. By part L it is enough that the metric has this symmetry.

### K.2 Two divergence identities

*Notation.* l=|Λ|; P:=g(ξ,ξ), Y:=g(ξ,∂₂), Z:=g(∂₂,∂₂), D:=Y²−PZ; R:={∂₂=0}⊂M, which is {z₂=0} in the notation of F.6 and contains the centre z=0. The orbit space 𝖡̂:=(M∪ℋ∪ℐ)/𝒢 is a closed disc: the quarter disc |z₁|,|z₂|≥0, |z|≤2, without the open half disc 𝒯. Its boundary consists of the following arcs, in cyclic order:

    ℋ̂ (from the inner pole x₋ to the outer pole x₊),   ĉ₊ (outer axis, ∂₁=0),   ℐ̂ (from |z₂|=2 to |z₁|=2),   R̂ (∂₂=0; ends at the centre z=0),   ĉ₋ (inner axis, ∂₁=0).      (K2)

*Signs.* Let M' be the set of points with trivial isotropy group; it is connected and dense (F.6). By Lemma F6 𝔞_p is non-degenerate and contains a timelike vector for all p∈M. On M' its Gram determinant is −|∂₁|²D<0, because of (K1); so |∂₁|² and D have the same sign there, and this sign is constant. It is positive, because |∂₁|²>0 near the axes of ∂₁ (F.6, Step 2). At the axis points of ∂₁ outside R 𝔞_p=span(ξ,∂₂), so D>0, too. At a point of R other than the centre 𝔞_p=span(ξ,∂₁) with g(ξ,∂₁)=0; |∂₁|²≥0 by continuity and |∂₁|²≠0, because 𝔞_p is non-degenerate; so |∂₁|²>0 and P<0. At the centre 𝔞_p=ℝξ_p, so P<0. Hence

    D>0 on M∖R;      |∂₁|²>0 where ∂₁≠0;      P<0 and Y=Z=0 on R.                                                                                (K3)

*Curvature.* By Step 1 of the proof of Lemma F6 (ι⋆F=0) F has no component along the planes 𝔞^⊥. With (K1) this gives F=α∧∂₁^♭ on M', with α orthogonal to 𝔞. So F∧F=0 (λ drops out of the field equations), F²=2|α|²|∂₁|²≥0, and

    Ric(ξ)=−κξ,    Ric(∂₂)=−κ∂₂,    κ:=l+F²/3 > 0.                                                                                              (K4)

*Divergence identities.* On M' the planes 𝔞^⊥ are integrable by (F12). So locally g=G_{ab}dξ^adξ^b+|∂₁|²(dφ¹)²+q with (ξ^a)=(v,φ²), G=((P,Y),(Y,Z)) and a Riemannian metric q on the orbit space, and one has R^a{}_b=−½∇_μ(G^{ac}∇^μG_{cb}) (`code/thmK_equations.py`, line A1). The two off-diagonal components of G^{-1}∇G are D^{-1}(Y∇P−P∇Y) and −D^{-1}(Z∇Y−Y∇Z); by (K4) R^a{}_b=−κδ^a_b, so their divergences vanish:

    ∇_μ( D^{-1}(Y∇^μP−P∇^μY) ) = 0,         ∇_μ( D^{-1}(Z∇^μY−Y∇^μZ) ) = 0        on M∖R                                                          (K5)

(on M' by the formula, on the axes of ∂₁ by continuity). In the first equation Y∇P−P∇Y=−Y²∇u, u:=−P/Y, wherever Y≠0. For the second one write (Y,Z)=w(sinβ,cosβ) with w=(Y²+Z²)^{1/2}, which is positive on M∖R because D>0; as (M∖R)/𝒢 is contractible, β is a smooth function on M∖R, unique up to a multiple of 2π. So

    ∇_μ( (Y²/D)∇^μu ) = 0   where Y≠0,          ∇_μ( (w²/D)∇^μβ ) = 0   on M∖R.                                                                  (K6)

The group ℝ×U(1) generated by ξ and ∂₂ acts freely and properly on M∖R, and its orbits are timelike surfaces. So Σ:=(M∖R)/(ℝ×U(1)) is a connected 3-manifold with a Riemannian metric h, in which the axes of ∂₁ are interior curves, and for invariant functions ∇_μ(c∇^μf)=D^{-1/2}div_h(D^{1/2}c∇f). So (K6) are linear elliptic equations on Σ of the form div_h(𝗐∇f)=0 with 𝗐>0. All functions below are also invariant under ∂₁, i.e. they are functions on 𝖡̂∖(ℋ̂∪ℐ̂∪R̂)=(M∖R)/𝒢=Σ/U(1).

### K.3 Boundary values

*Horizon.* r is the coordinate of (D1) and (R1′); for a smooth horizon r_aff=Γ(x)r with the affine parameter r_aff of Gaussian null coordinates. (K1) passes to the near-horizon geometry; so γ₁₂=0 and the ∂₁-component of the vector (k^i) vanishes in (D1); from now on k denotes its ∂₂-component, and Z(x):=γ₂₂(x)>0. By (R1′)

    P=r²( −C²Γ+k²Z(x)+O(r^ε) ),      Y=r( kZ(x)+O(r^ε) ),      Z=Z(x)+O(r^ε)          (uniformly in x∈[x₋,x₊]; ε=1 for a smooth horizon).        (K7)

*Infinity.* By (𝖠1) 𝒢 acts on ℝ×S³ by conformal maps of −dt²+dΩ₃². The conformal group of ℝ×S³ has the Lie algebra so(4,2), and the maximal compact subgroup of its identity component is SO(4), acting on S³. Every compact subgroup of a connected Lie group is conjugate to a subgroup of a given maximal compact one (theorem of Cartan, Iwasawa and Mal'cev; a standard fact, quoted here without a checked textbook or primary source); so after composing the diffeomorphism in (𝖠1) with a conformal map U(1)² is the maximal torus of SO(4). Its elements with zeros on S³⊂ℂ² are the multiples of the rotations of the coordinates ζ₁ and ζ₂; since ∂₁ and ∂₂ are primitive and have zeros, we may take them as these two rotations.
ξ commutes with them. The centraliser of this torus in so(4,2) is so(2)³, spanned by ∂_t, ∂₁, ∂₂ (ℝ^{4,2} is the sum of the three inequivalent representations ℝ², ℝ², ℝ^{0,2}); so ξ=α∂_t+Ω₁∂₁+Ω∂₂ on ℐ. α≠0, because some element of 𝔞 is timelike on ℐ, and Ω₁=0 because of g(∂₁,ξ)=0. With s:=|ζ₂|², which decreases on ℐ̂ from 1 at the end on ĉ₊ to 0 at the end on R̂, we get for ĝ=ϱ²g

    ĝ(ξ,ξ)=c·(−α²+Ω²s),    ĝ(ξ,∂₂)=c·Ωs,    ĝ(∂₂,∂₂)=c·s        on ℐ, with a function c>0.                                                       (K8)

*β is continuous on 𝖡̂.* At ℋ Y=0, Z>0: β→0, if the free multiple of 2π is chosen suitably. On ℐ outside R β=arctanΩ+2πm with an integer m. Near R and near ℐ∩{z₂=0} ∂₂ generates the rotations of the coordinate z₂. (At ℐ∩{z₂=0} we use the coordinates (t,ϱ,arg z₁,z₂) of the manifold with boundary M∪ℐ, where t is the coordinate of the factor ℝ; there the z₂-discs lie in the surfaces ϱ=const.) By invariance ĝ is at z₂=0 a multiple a·|dz₂|² of the flat metric on the z₂-plane; a>0, since the plane is spacelike. The 1-form ĝ(ξ,·) is invariant, too; so its restriction to the z₂-plane vanishes at z₂=0, and its first derivatives there form a 2×2 matrix that commutes with rotations. Since ĝ is C¹ up to ℐ, it follows that

    ϱ²Z=|z₂|²(a+o(1)),     ϱ²Y=|z₂|²(b+o(1))      for z₂→0, with continuous functions a>0, b on R∪(ℐ∩{z₂=0}).                                       (K9)

So Y/Z, and hence β, extends continuously to R̂, including its two ends. (In the interior a, b and Y/Z are smooth, as Y and Z are smooth functions of |z₂|².)

**Lemma K1.** *After a change of the sign of φ², if necessary, 0<β<π/2 on M∖R. So Y>0 and Z>0 there. Moreover Ω>0 and k>0.*

*Proof.* (i) min(0,β_∞)≤β≤max(0,β_∞), where β_∞=arctanΩ+2πm is the value on ℐ. Suppose maxβ>b₀:=max(0,β_∞), choose 0<ε<maxβ−b₀ and put η:=(β−b₀−ε)₊. By continuity on the compact disc 𝖡̂ η vanishes near ℋ̂∪ℐ̂; it need not vanish at R̂. Multiply the second equation (K6) with ηχ_δ, where χ_δ=χ(|z₂|/δ) is a cut-off function that vanishes near R, and integrate over M/𝒢. The support of η does not meet ℐ. On it, near R, w²/D=O(|z₂|²) by (K3) and (K9), |∇β| is bounded because Y/Z is smooth at R, the volume element is O(|z₂|)d|z₂|, and |∇χ_δ|=O(δ^{-1}).
So the term with ∇χ_δ is O(δ²·δ^{-1}·δ²)=O(δ³), and δ→0 gives ∫(w²/D)|∇η|²=0. So η is constant on the connected set M∖R, hence 0: a contradiction. The lower bound follows in the same way.
(ii) The orbits of ∂₂ are closed, so Z≥0 by (𝖠2), i.e. cosβ≥0. As M∖R is connected and β→0 at ℋ, |β|≤π/2. Hence m=0 and |β|≤arctan|Ω|<π/2.
(iii) k≠0: by the second equation (K11) below, (QZ'/Z)'=2κΓ−k²Z/Γ, whose integral over [x₋,x₊] is 0=2∫κΓdx−k²∫(Z/Γ)dx, and κ>0. If Ω=0, then β≡0 by (i), so Y≡0 and k=0 by (K7): a contradiction. So Ω≠0. Replacing φ² by −φ² we get Ω>0. (This reverses the orientation, which plays no role because F∧F=0.) Then 0≤β≤arctanΩ, β is not constant, and the strong maximum principle on Σ gives 0<β<arctanΩ. Finally k≥0 by (K7), so k>0. ∎

*The function u.* By Lemma K1 u=−P/Y is a smooth function on M∖R. By (K7)

    u=rU(x)+O(r^{1+ε})  uniformly in x,    U:=(C²Γ−k²Z)/(kZ).                                                                                     (K10)

At R̂, including both ends, −ϱ²P has a positive limit (by (K3), and on ℐ by (K8) at s=0) and ϱ²Y→0⁺: u→+∞. On ℐ̂ outside R̂ u=(α²−Ω²s)/(Ωs), which decreases strictly in s. So u is a continuous function from the closed disc 𝖡̂ to (−∞,+∞] with u=0 on ℋ̂, and

    𝖯₋:={p∈ℐ̂: u(p)<0}   is empty or an arc of ℐ̂ that begins at the end on ĉ₊;        𝖯₊:=R̂∪{p∈ℐ̂: u(p)>0}   is one arc;
    the cyclic order on ∂𝖡̂ is   ℋ̂ (x₋→x₊), ĉ₊, 𝖯₋, 𝖯₊, ĉ₋ .

### K.4 The signs of |ξ|² at the horizon

**Lemma K2.** *There are no x₁<x₂ in (x₋,x₊) such that u(r,x₁)<0<u(r,x₂) for all small r>0.*

In words: along the S² of the horizon, from the pole of the inner axis to the pole of the outer axis, |ξ|²=−uY can change its sign only from − to +.

*Proof.* Suppose there are such x₁<x₂. Let V₁ be the connected component of {u<0} in 𝖡₀:=(M∖R)/𝒢=𝖡̂∖(ℋ̂∪ℐ̂∪R̂) that contains the points (r,x₁) with small r, and V₂ the component of {u>0} that contains the points (r,x₂). (𝖡₀ is a surface with boundary ĉ₋∪ĉ₊; V₁, V₂ are relatively open and arcwise connected.)

(i) *The closure of V₁ in 𝖡̂ meets 𝖯₋, that of V₂ meets 𝖯₊.* Suppose the closure of V₂ does not meet 𝖯₊. For ε>0 let η:=(u−ε)₊ on V₂ and η:=0 elsewhere. η is locally Lipschitz on Σ, because u=0 on ∂V₂∩𝖡₀. If a point p of 𝖡̂ is a limit of points of V₂ with u≥ε, then u(p)≥ε by continuity; so p∉ℋ̂, and p∈ℐ̂∪R̂ would mean p∈𝖯₊. So p∈𝖡₀, and the support of η is compact in 𝖡₀. Multiply the first equation (K6) with η and integrate:
∫(Y²/D)|∇η|²=0. So η is constant on Σ; as it vanishes near ℋ, η=0 for every ε>0, i.e. u≤0 on V₂: a contradiction. For V₁ use −u in the same way (at R̂ u=+∞, so the limit points on ℐ̂∪R̂ with −u≥ε lie in 𝖯₋).

(ii) Let p∈𝖯₊ be a point of the closure of V₂. By continuity u>0 in a neighbourhood W of p in 𝖡̂, which we choose such that W∖(ℐ̂∪R̂) is connected (a half disc or a quarter disc); it meets V₂, so it is contained in V₂. So there is a path γ₂ from x₂∈ℋ̂ to p∈𝖯₊ which, except for its end points, runs in V₂. In the same way there is a path γ₁ from x₁∈ℋ̂ to a point of 𝖯₋, which runs in V₁. V₁ and V₂ are disjoint, and so are the end points; so γ₁ and γ₂ do not meet.
But their end points lie on the boundary circle of 𝖡̂ in the cyclic order x₁, x₂, 𝖯₋, 𝖯₊ : the end points of γ₁ separate those of γ₂, so γ₁ and γ₂ must meet (Jordan's theorem; the paths may touch ĉ₋ and ĉ₊, which are parts of the boundary circle, so one first glues a collar to the disc and prolongs the paths through it). This is a contradiction. ∎

The orbit space 𝖡̂ and the signs of u on its boundary:

      |z₁|
       |
       *.._                               order on the boundary circle, starting at x₋:
       |    `-.   𝖯₊ (u>0)                x₋ , x₁ , x₂ , x₊ | ĉ₊ | 𝖯₋ | 𝖯₊ (rest of ℐ̂, then R̂) | centre | ĉ₋ | x₋
    R̂  |        `.
    u= |          `.                      u(x₁)<0<u(x₂):  the paths x₁–𝖯₋ and x₂–𝖯₊ would cross   (excluded)
    +∞ |            \                     u(x₁)>0>u(x₂):  the paths x₁–𝖯₊ and x₂–𝖯₋ are nested   (allowed)
       |    ..--..   \  𝖯₋ (u<0)
       |   /  ℋ̂   \   |
       *--x₋      x₊--*---> |z₂|
    centre  ĉ₋     ĉ₊

### K.5 An identity on the horizon

**Lemma K3.** *Let N be a near-horizon geometry (D1) with sections S¹×S², Λ<0, and with (K1), and let y:=Q(ln(Γ/Z))'. Then k≠0, y=0 at x₋ and x₊, y'=−2C²+2k²Z/Γ=−(2kZ/Γ)U, and*

    ∫_{x₋}^{x₊} Γ y dx = 0 .

*Proof.* With γ₁₂=0, k¹=0 one has γ₁₁=Q/(ΓZ), F=a₁'dx∧dφ¹, F²=2a₁'²Z, and the field equations contain (`thmK_equations.py`, lines B1–B4; κ=l+F²/3)

    (QΓ'/Γ)' = 2κΓ−2C²+k²Z/Γ,        (QZ'/Z)' = 2κΓ−k²Z/Γ,        Q'' = 6lΓ−2C²,        (ΓZa₁')'=0.                                             (K11)

The integral of the second equation gives k≠0, as in the proof of Lemma K1. The difference of the first two equations is y'=−2C²+2k²Z/Γ. (This is also the leading order of the first equation (K6), with u=rU: line B7.) For τ:=ln(Γ/Z) this reads (Qτ')'=−2C²+2k²e^{−τ}. Differentiating once more, y''=−2k²τ'e^{−τ}=−τ'(y'+2C²), so Qy''=−y(y'+2C²) and

    ( Qy'−Q'y+½y² )' = Qy''−Q''y+yy' = −(2C²+Q'')y = −6lΓy .                                                                                    (K12)

Γ, Z are smooth and positive on S², so Q, y=QΓ'/Γ−QZ'/Z vanish at x±, while y', Q' are bounded. Integration gives the claim, since l≠0. ∎

For Λ=0 (K12) only says that Qy'−Q'y+½y²=0.

*Consequence.* In a purely magnetic ring y≡0. Indeed, if y≢0, then y takes positive values by Lemma K3, say y(x_*)>0. As y(x₋)=y(x₊)=0, there are x₁∈(x₋,x_*) with y'(x₁)>0 and x₂∈(x_*,x₊) with y'(x₂)<0. As k>0, U(x₁)<0<U(x₂), so u(r,x₁)<0<u(r,x₂) for small r by (K10): this contradicts Lemma K2.

**Lemma K4.** *If y≡0 in Lemma K3, then N is of type I (BTZ×S²).*

*Proof.* y≡0 means that Γ=TZ with a constant T>0, and y'=0 gives C²=k²/T. From (ΓZa₁')'=0 we get a₁'=c/(TZ²) with a constant c, so F²=2c²/(T²Z³), and the second equation (K11) becomes

    Y₁' = 2lTZ+(4c²/(3T))Z^{−2}−C²,        Y₁:=QZ'/Z.                                                                                          (K13)

With Q''=6lTZ−2C² one finds (QY₁'−Q'Y₁+Y₁²)'=0 (line C2 of the code), and since Q=Y₁=0 at the poles, QY₁'−Q'Y₁+Y₁²=0. Where Z'≠0 this says (Q/Y₁)'=1, i.e. (Z/Z')'=1; so Z''=0 there. Hence on every interval on which Z'≠0, Z' is constant, and by continuity such an interval is all of (x₋,x₊): either Z is constant, or Z'=c₁≠0 is constant.
*Suppose Z'=c₁≠0.* After a reflection x→−x, if necessary, and a translation, Z=c₁X with c₁>0 and X=x−x₀>0 on [x₋,x₊]. Now Y₁=Q/X, and (K13) can be integrated: Q=lTc₁X³−C²X²+C₃X−4c²/(3Tc₁²), a cubic polynomial with a positive leading coefficient. Q>0 between the two consecutive simple zeros X₁<X₂ that correspond to the poles, so Q=lTc₁(X−X₁)(X−X₂)(X−X₃) with 0<X₁<X₂<X₃.
Both poles are zeros of ∂₁, whose orbits have the period 2π; so |∂₁|²=Q/(ΓZ) and the length element (Γ/Q)^{1/2}dx give the regularity condition |Q'|=2ΓZ^{1/2} at both poles. With Γ=TZ, Z=c₁X it reads |Q'(X_i)|=2T(c₁X_i)^{3/2}, i=1,2. Inserting Q' and dividing by lTc₁(X₂−X₁) we see that (X₃−X₁)X₁^{−3/2}=(X₃−X₂)X₂^{−3/2}. But X₃−X₁>X₃−X₂>0 and X₁^{−3/2}>X₂^{−3/2}: a contradiction.
*So Z is constant.* Then Γ and F² are constant, Q is a quadratic polynomial, (Γ/Q)dx²+(Q/(ΓZ))(dφ¹)² is a round metric on S², and F is a constant multiple of its area form. So N is invariant under U(1)×SO(3) and has the form (C1) with 𝓔=0. ∎

### K.6 The throat BTZ×S², and the end of the proof

So the near-horizon geometry of a purely magnetic ring is BTZ×S², and U≡0. We use units with 𝓑=1 and the coordinates of (C1), in which r is affine (Γ is constant here); H=h²∈(4/3,4), a^{-2}=(4−H)/2. As g(∂₁,∂₂)=0, ∂₂=c₂∂_z with a constant c₂, and c₂h>0. By (R1′)

    P=O(r^{2+ε}),     Y=c₂hr(1+O(r^ε)),     D=(c₂hr)²(1+O(r^ε)),     hence     u=O(r^{1+ε}),     Y²/D=1+O(r^ε),                              (K14)

and these estimates also hold for the first and second derivatives along r∂_r and S².

*Step 1: the equation for u on a cylinder.* Let q be the metric orthogonal to the orbits, as a metric on the strip of the (r,θ). For (C1) it is dr²/(Hr²)+a²dθ²=a²(ds_N²+dθ²), where s_N:=b₁^{-1}ln r and b₁:=(2H/(4−H))^{1/2}. By (R1′) q differs from this metric by O(r^ε), with two derivatives. Step 3 in the proof of Proposition F2 then gives isothermal coordinates (s,θ) for q near s=−∞, smooth up to the axes θ=0,π, which differ from (s_N,θ_N) of (C1) by O(e^{ε₁s}) with two derivatives, for some ε₁>0. (That step is written for a C^∞ metric. Only this is used: the coefficients 𝖺−1 and 𝖿 are O(e^{εs}) together with one derivative and its Hölder norm, which follows from two derivatives of q on the doubled strip; Schauder estimates on squares of size 1 then give θ−θ_N, s−s_N=O(e^{ε₁s}) with two derivatives. For r>0 q is C^∞, so (s,θ) are smooth.)
For functions of (s,θ) the first equation (K6) is ∂_s(𝖶∂_su)+∂_θ(𝖶∂_θu)=0 with 𝖶=(Y²/D)D^{1/2}|∂₁|. For (C1) 𝖶=𝖶₀(s,θ):=c₂ha·e^{b₁s}sinθ, and ω̂:=ln(𝖶/𝖶₀) is a function on 𝒞=(−∞,s₁)×S² with |ω̂|+|∇ω̂|=O(e^{ε₁s}) (ε₁ small enough). This follows from (K14); near a pole one uses Cartesian coordinates (x¹,x²) of the S², in which ∂₁=x¹∂_{x²}−x²∂_{x¹}: on the ray x²=0 |∂₁|²/(x¹)² is the component g(∂_{x²},∂_{x²}), to which (R1′) applies; and θ−θ_N is odd at the axes and controlled with two derivatives, so sinθ/sinθ_N=1+O(e^{ε₁s}) with one derivative, and it is even at the axes, hence C¹ on the S². So

    P₀u=−∇ω̂·∇u=O(e^{ε₁s}|∇u|),          P₀:=∂_s²+b₁∂_s+Δ_{S²} .                                                                               (K15)

By interior elliptic estimates on the pieces (s−1,s+1)×S², u=O(e^{as}) implies ∇u=O(e^{as}). On e^{ns}P_ℓ(cosθ) P₀ acts as multiplication with 𝗉_ℓ(n):=n²+b₁n−ℓ(ℓ+1)=(n−ν_ℓ)(n+b₁+ν_ℓ), where ν_ℓ≥0 is the larger root. With ν_ℓ=b₁m_ℓ (line D3 of the code)

    m_ℓ(m_ℓ+1)=ℓ(ℓ+1)(4−H)/(2H),          e^{ν_ℓs}=r^{m_ℓ}(1+o(1)) .                                                                             (K16)

*Step 2: the leading term.* We claim: *either u=O(e^{as}) for every a>0, or there are ℓ≥2 and c≠0 such that u=e^{ν_ℓs}(cP_ℓ(cosθ)+o(1)) for s→−∞, uniformly on S².* Let a_* be the supremum of the a with u=O(e^{as}). By (K14) a_*≥(1+ε)b₁. Suppose that a_*<∞. Choose a<a_*<a′<a+ε₁ such that no ν_ℓ except possibly a_* itself lies in [a,a′] (the ν_ℓ are discrete). Let χ(s) be a cut-off function, χ=1 near −∞ and χ=0 for s>s₁−1, and w:=χu, f:=P₀w. By (K15) f=O(e^{(a+ε₁)s}) for s→−∞, and f=0 for s>s₁−1.
Let w_ℓ, f_ℓ be the coefficients with respect to the P_ℓ. The Laplace transform ŵ_ℓ(n)=∫e^{−ns}w_ℓds is holomorphic for Re n<a, f̂_ℓ for Re n<a+ε₁, and 𝗉_ℓŵ_ℓ=f̂_ℓ. So ŵ_ℓ continues to Re n<a+ε₁ with at most a simple pole at n=ν_ℓ, and if the line of integration in the inversion formula is moved from Re n<a to Re n=a′, only the pole at a_* can contribute, if a_*=ν_ℓ for some ℓ:

    w=c e^{a_*s}P_ℓ(cosθ)+w′,          ‖e^{−a′s}w′‖ ≤ sup_{ℓ, Re n=a′}|𝗉_ℓ(n)|^{-1}·‖e^{−a′s}f‖ < ∞      (norms of L²(𝒞), Plancherel),

with c=0 if a_* is none of the ν_ℓ. As P₀w′=f, elliptic estimates on the pieces (s−1,s+1)×S² give w′=O(e^{a′s}). If c were 0, we would have u=O(e^{a′s}) with a′>a_*, against the definition of a_*. So c≠0 and ν_ℓ=a_*>b₁, i.e. m_ℓ>1. But m₀=0, and m₁(m₁+1)=(4−H)/H<2 because H>4/3, so m₁<1. Hence ℓ≥2.

*Step 3: ℓ≥2 is impossible.* For ℓ≥2 P_ℓ has at least two simple zeros in (−1,1), so there are at least three intervals on which it has alternating signs. So for either sign of c there are x₁<x₂ with u(r,x₁)<0<u(r,x₂) for all small r. This contradicts Lemma K2.

*Step 4: u=O(e^{as}) for every a is impossible.* As ν_{ℓ+1}−ν_ℓ→1 for ℓ→∞, there are numbers τ_j→∞ with |τ_j−ν_ℓ|≥¼ for all ℓ and j. Then |𝗉_ℓ(n)|≥(|n|+ℓ)/C for Re n=τ_j, with C independent of ℓ and j. For w:=χu, where now χ=1 for s<s₂−1 and χ=0 for s>s₂, Plancherel's theorem gives

    τ_j‖e^{−τ_js}w‖+‖e^{−τ_js}∇w‖ ≤ C‖e^{−τ_js}P₀w‖ ≤ C′e^{ε₁s₂}‖e^{−τ_js}∇w‖+C_u e^{−τ_j(s₂−1)} ,

where C, C′ do not depend on j and s₂, and C_u does not depend on j (its term comes from s₂−1<s<s₂). Choose s₂ with C′e^{ε₁s₂}≤½ and let j→∞: u=0 for s<s₂−1. So P=−uY=0 near ℋ. By (R2) and Lemma F4 P is a real-analytic function on the connected manifold M; so P≡0. But P<0 on R by (K3): a contradiction. ∎ (Theorem K)

*Remark.* For a smooth horizon the exponents m_ℓ that can occur are integers m=n+1 with n≥1, and (K16) is condition (P2) of (C3). The solutions (C5), (C8) have P≡0 and are regular at the horizon; so Step 4 needs the global information P<0 on R.

### K.7 Rings with the throat BTZ×S² and arbitrary fields

**Corollary K5.** *Let Λ<0, λ∈ℝ, and let (M,g,F) be a smooth extremal black ring in global AdS5 with (𝖠1), (𝖠2) whose near-horizon geometry is BTZ×S² (type I of C.1). Nothing else is assumed about g and F. Then (CS) holds for some n≥1, ℓ≥1, or (CS0) for some n≥1.*

*Proof.* Suppose that neither holds. We use the notation of F.3, F.4. The map σ:(x,φ,z)↦(x,−φ,z) of H̃ reverses the orientation, and σ̂:=id_{(v,r)}×σ satisfies σ̂*g₀=g₀, σ̂*F=−F for (C1). So (g,F)↦(σ̂*g,−σ̂*F) maps solutions to solutions with the same λ (F.1). As σ=𝓡₁𝓡₂ with the reflections of F.4, σ acts as +1 on the sector {X₀,X₁,X₂,X₄,X₅,X₇,X₈,X₁₃} of the linearised equations and as −1 on the sector {X₃,X₆,X₉,X₁₀,X₁₁,X₁₂}, for every ℓ. The characteristic polynomial of the second sector is q(hn)q(−h(n+1)) for ℓ≥1 and (hn+2μ)(h(n+1)−2μ) for ℓ=0, up to factors that have no zeros for 4/3<H<4 (table in C.4; `deform_spectrum.py btz … -v` prints it for each sector, also for n=1). So for every n≥1 the only element of 𝒦_n(N) that is odd under σ is 0. (The gauge modes 𝖦(f), f=f₀(x)+cz, are even.)
Let X^{(n)} be the Taylor coefficients (C6) of the solution and D^{(n)}:=X^{(n)}−σX^{(n)}, which is odd. If D^{(k)}=0 for all k<n, then (C7) for X and σX has the same right-hand side, so D^{(n)}∈𝒦_n(N) and D^{(n)}=0. By induction D^{(n)}=0 for all n≥1, and by Proposition F2 (g,F)=(σ̂*g,−σ̂*F) near ℋ. Hence g_{vφ}=g_{zφ}=0 there, and the components F_{vr},F_{vθ},F_{vz},F_{zr},F_{zθ} vanish. F(∂_φ,∂_v) and F(∂_φ,∂_z) are zero everywhere (F.6, Step 1). So near ℋ

    g(∂₁,ξ)=0,    g(∂₁,X)=0,    ι_ξF=0,    ι_XF=0         with X:=∂_z=c₂∂₂+c₁∂₁,  c₁, c₂ constant, c₂≠0.

(The section is invariant under U(1)², so ∂_z belongs to span(∂₁,∂₂); c₁≠0 is possible for a twisted identification.) By Lemma F4 and (R2) these equations hold on all of M, because M is connected. At a point p of R other than the centre X=c₁∂₁, so 0=g(∂₁,X)=c₁|∂₁|²; and |∂₁|²≠0 there, because 𝔞_p=span(ξ,∂₁) is non-degenerate (Lemma F6) and g(ξ,∂₁)=0. So c₁=0, and (M,g,F) is purely magnetic. This contradicts Theorem K. ∎

*Remark.* The same proof gives: if a smooth extremal black ring in global AdS5 with (𝖠1), (𝖠2) and arbitrary fields has a near-horizon geometry N that is itself purely magnetic, homogeneous or not, then for some n≥1 𝒦_n(N) contains a mode that is odd under σ. (Gauge modes are even.)

Corollary F1 (I) and Corollary K5 together say that two conditions must hold for the same h. Let 𝒟_λ be the set of all h/𝓑∈±(2/√3,2) for which at least one of the following is true:

 (a) (P1), (P2) or (P3) holds for some n≥1 and some odd ℓ, *and* (CS) holds for some n′≥1, ℓ′≥1 or (CS0) for some n′≥1;
 (b) (CS) holds for some n≥1 and some odd ℓ, *and* (CS) holds for some n′≥1 and some even ℓ′ or (CS0) for some n′≥1.

**Corollary K6.** *Let (M,g,F) be as in Corollary K5.*
 1. *h/𝓑∈𝒟_λ.*
 2. *There is a countable set 𝒮_K⊂ℝ such that for λ∉𝒮_K the set 𝒟_λ is empty, if |λ|≤1 or |λ|≥√3, and equal to {−2λ/√3}, if 1<|λ|<√3. So for all λ∈[−1,1] outside a countable set the near-horizon geometry of a smooth extremal black ring in global AdS5 with (𝖠1), (𝖠2) is never BTZ×S², whatever the value of 𝓑²/|Λ|.*

*Proof.* 1 is clear. 2: Units 𝓑=1. *Pairs with (P1)–(P3).* These conditions do not contain μ=2λ/√3. For fixed (n,ℓ) they hold for finitely many h (Lemma C1). (CS) is linear in μ: q(y)=q₀+μq₁ with q₁=2y(y²−H−K), and if q₁=0, then K=y²−H and q₀=−4K≠0. So for given h≠0 and given (n′,ℓ′) (CS) holds for at most two values of μ (one for each of its two alternatives), and so does (CS0). This gives countably many λ.
*Pairs (CS), (CS) with ℓ≠ℓ′.* With y=νh, ν∈{n,−(n+1)}, and L=ℓ(ℓ+1), (CS) is equivalent to μ=m_{ν,L}(h):=−q₀/q₁, a rational function of h, and

    h·m_{ν,L}(h) = ν^{-1}[ (L−2) − h²(L+2)(L+2ν²−2)/(4L) + O(h⁴) ] ,        m_{ν,2}(h) = −νh((ν²+1)h²−8)/(2(ν²h²−4)) .

If two of these functions with L≠L′ are different, they agree for finitely many h only, and this gives finitely many μ. Suppose they are equal. If L=2, one of them is regular at h=0, while the other one has a pole. If L,L′>2, then (L−2)/ν=(L′−2)/ν′=:ρ, so ν and ν′ have the same sign, and the coefficients of h² are equal if and only if (L−L′)(LL′+4−ρ²)=0. But ρ²=(L−2)(L′−2)/(νν′)<LL′, because νν′≥1. So L=L′, a contradiction.
*Pairs (CS) with odd ℓ, (CS0).* (CS0) is μ=−ν₀h/2, ν₀∈{n′,−(n′+1)}. If this agrees with m_{ν,L}(h) for all h, then L=2 (no pole at h=0) and ν(ν²+1)=ν₀ν², 8ν=4ν₀, so ν₀=2ν and ν²=1. ν=−1 does not occur, because ν=n≥1 or ν=−(n+1)≤−2; so ν=1, ν₀=2: these are (CS) for n=ℓ=1, which is q(h)=2h(h²−4)(h+μ)=0, and (CS0) for n′=2. Both hold for h=−μ, and H=μ²=4λ²/3 lies in (4/3,4) if and only if 1<λ²<3. All other pairs agree for finitely many h. (All formulas: `thmK_equations.py`, lines E1–E5.) ∎

*Particular values of λ.* λ=0, ±½, ±1 belong to 𝒮_K. (CS0) has no solution with 4/3<H<4 for these λ. The following values were found by a search:

| λ | values of h/𝓑 found in 𝒟_λ | 𝓑²/\|Λ\| |
|---|---|---|
| 1 (minimal gauged supergravity) | −√3 [(P1) n=2, ℓ=3; (P2) n=13, ℓ=35; … with (CS) n′=1, ℓ′=2];  8√3/7 [(P2) n=5, ℓ=63; (P1) n=7, ℓ=63 with (CS) n′=1, ℓ′=17] | 6/5;  147/190 |
| ½ | ±8√3/7 [(P2) n=5, ℓ=63; … with (CS) n′=15 or 14, ℓ′=153] | 147/190 |
| 0 | H=h²/𝓑²=180/133, 84/61, 28/19, 3/2, 8/5, 2, 52/25, 42/19, 22/9, 180/67, 14/5, 20/7, 7/2, 40/11, 308/79, 90/23, 1980/497 | 2/(H−4/3) |

(for λ<0: h→−h). *Range of the search.* All pairs (a) with n≤150, odd ℓ≤151, n′≤2000 and any ℓ′ (`code/thmK_coincidences.py`), and all pairs (b) with n,n′,ℓ,ℓ′≤40 (`thmF_double_cs.py`; for λ=0 they give H=2 and 3/2, which are in the table).
For |λ|=1 and |λ|=½ one can go further. In units 𝓑=1 let g:=h/√3, so H=3g² and μh=2λg. The part of (CS) that is odd in h is 2μνh(H(ν²−1)−K), and for K=H(ν²−1) the even part is −4K≠0. So if λ≠0 and H are rational, as in the case of (P1) and (P2), then g is rational. For |λ|=1 and g=p/q the equation (CS) for K has rational solutions only if

    (16pqν+4q²+3p²)² − 3(3p−2q)(3p+2q)(2q−p)(2q+p)   is a square;

so all orders ν follow from the divisors of a fixed integer, and for given g the search is complete in n′ and ℓ′. `code/thmK_rational_search.py` gives:

 * (P1) and (P2) with n≤31000, odd ℓ≤31600, and (P3) with n≤1500, odd ℓ≤3001, hold for 57 rational values of |g|. For |λ|=1 exactly two values of h among them satisfy (CS) for some (n′,ℓ′), those of the table; for |λ|=½ and n′≤10⁵ also only those of the table. ((P3) can also hold for irrational H; then g would have to lie in the field ℚ(H), which does not happen in this range.)
 * For |λ|=1 and all rational |g| with denominators up to 1500 (333898 values) (CS) has solutions for three values of h only: h/𝓑=−√3 [n′=1, ℓ′=2], 8√3/7 [n′=1, ℓ′=17] and −38√3/33 [n′=1, ℓ′=17]. For the third value (P1) reads (19(2n−1))²−(2ℓ+1)²=360, (P2) the same with 2n+3 in place of 2n−1. If 360 is a difference of two squares, the larger root is 19, 21, 23, 33, 47 or 91; so only 19 is possible, i.e. n=1, ℓ=0 in (P1), and ℓ≥1 is required. (P3) reads (209(2n+1))²−(ℓ(ℓ+1)−361n(n+1)−1)²=43680, which has no solution with n≥1 either. So within these denominators the two values of the table are the only ones for which one of (P1)–(P3) holds together with (CS), for all orders.
 * There are no pairs (b) for |λ|=1 and |λ|=½ with n,n′,ℓ,ℓ′≤1500 (roots g of (CS) with a 64-bit mantissa, nearly equal ones with 50 digits; the pairs that are closer than 10⁻¹², 350 for |λ|=1 and 79 for |λ|=½, are tested exactly). Two referees confirmed this without numerical roots, by factorising all these polynomials modulo a prime (`reviews/review_final_3.md`) and over ℚ (`reviews/review_rest_1.md`).

Whether 𝒟_λ contains further values for |λ|=1 and |λ|=½ is not known. 𝒟_0 is infinite and contains values with 𝓑²/|Λ|→∞ (found by a referee, `reviews/review_rest_1.md`, (b) 3): for λ=0 and ℓ=n+1 (CS) reads n(n−1)ρ²−2n(n+2)ρ+(n+2)(n+3)=0 with ρ=H/(2−H/2). The roots are ρ=3m(m±1)/((N−1)(N−2)) if N=n+1≥3 solves N²−3m²=1 (for n=1 the equation is linear, with the root ρ=2); two consecutive solutions (N,m), (2N+3m,N+2m) have a root in common, and their N=ℓ have different parity. So (b) holds at H=2, 3/2, 84/61, 308/229, … →4/3, with n=1, 6, 25, 96, 361, … (`thmK_equations.py`, line E6). Compared with Corollary F1, where (P1) with odd ℓ alone gives a dense set of exceptional values, very little is left.

### K.8 The case Λ=0, tests, scope

*Λ=0.* The proof must fail for Λ=0, because of the extremal dipole ring. What fails is Lemma K3: for l=0 the right-hand side of (K12) vanishes, and nothing forces y to change its sign. All other steps carry over to asymptotically flat rings, with these changes. (i) At infinity ξ=∂_t+Ω∂₂ and u→(1−Ω²ρ₂²)/(Ωρ₂²) with ρ₂=|z₂|, which decreases from +∞ to −Ω; the arc 0≤ρ₂≤∞ takes the place of ℐ̂, and the cyclic order is the same. (ii) κ=F²/3≥0, and κ≡0 is impossible, because then the integrals of the first two equations (K11) give k=0 and C=0, and Q''=0; so again k≠0.
(iii) In Lemma K4, case Z'≠0, Q is a quadratic polynomial, so |Q'(X₁)|=|Q'(X₂)|, and the regularity condition gives X₁=X₂, a contradiction. (iv) In K.6 H=4/3 and m_ℓ=ℓ, so again ℓ≥2. The result for Λ=0 is therefore: y≢0, and y≤0 by Lemma K2. By (K12) (Q/y)'=½ where y≠0, so y=2Q/(x−x₀) with x₀>x₊, and Γ/Z=const·(x−x₀)². This is what one finds for the extremal dipole ring of arXiv:hep-th/0402149 (N=3, ν=0, balanced), a purely magnetic smooth ring (its horizon is analytic, arXiv:1011.5618):
for μ=1/2, λ=13/14 in the notation of that paper Γ/Z is proportional to (13x+14)², where the coordinate x of that paper runs from 1 at the inner axis to −1 at the outer axis and is an affine function of the x in (D1). `thmK_tests.py flat` checks this, the field equations, the first equation (K6), and the behaviour of |ξ|²: it changes its sign exactly once along the horizon (at x=−0.677), from − on the side of the inner axis to + on the side of the outer axis, in agreement with Lemma K2, and exactly once on each of 61 curves around the ring. So Lemma K2 is sharp.

*Λ<0, near-horizon geometries.* Purely magnetic inhomogeneous near-horizon geometries S¹×S² do exist (Theorem G, F.5); they branch off from BTZ×S² at H=4L(L+1)/(4+L(L+1)), L=2,3,…. `thmK_tests.py ads` computes such horizons on the branches L=2, 3, 5, those with L=3, 5 without reflection symmetry: |∫Γy|≤10⁻¹³ while ∫Γ|y| is up to 1.9, and C²Γ−k²Z has exactly L zeros. So they violate Lemma K2 (at least two changes of sign), in agreement with the theorem.

*Further tests by a referee* (`reviews/review_K_1.md`, section 4, with independent programs): (K5) for dipole rings that are not extremal and for Kerr–AdS5 with one rotation; Lemmas K1, K2 for the extremal dipole ring with five values of μ, and (K12) for μ=½; Lemma K2 on 600 random model problems (no violation, while violations do occur if the signs on ℐ̂ are changed). By a second one (`reviews/review_K_2.md`): (K6) for four extremal dipole rings and for Kerr–AdS5 with one rotation, Γ/Z∝(x−x₀)² for μ=1/10, 1/3, 3/4, 9/10; Lemma K2 on 150 further model problems; the kernels used in Corollary K5 from the 5D equations for ℓ=0, 1, 2, 4, 5, 7.

*What is used of (𝖠1) and (𝖠2).* (𝖠1) enters only through (K8), and of (K8) only the following is needed: (a) on ℐ outside {z₂=0} g(∂₂,∂₂)>0, and g(ξ,∂₂) has no zero there or vanishes identically on ℐ; (b) along ℐ̂, from ĉ₊ to R̂, no point with |ξ|²<0 comes before a point with |ξ|²>0 [signs of ϱ²g]. So Theorem K holds for every conformal boundary metric with (a) and (b). The changes in the proof are these. In Lemma K1 (i) β_∞ is replaced by the values of β on ℐ̂: min(0,min_ℐ̂β)≤β≤max(0,max_ℐ̂β). If g(ξ,∂₂)>0 on ℐ outside {z₂=0} (after a change of the sign of φ²), the values of β on ℐ̂ lie in a compact subset of [2πm,2πm+π/2), because by (K9) Y/Z has a finite limit at the end on R̂; and (𝖠2) gives m=0. If g(ξ,∂₂)≡0 on ℐ, then β≡0, which is excluded as in (iii).
At ℐ∩{z₂=0} u→+∞ as before, because there the timelike T of F.6 (iii) is a combination of ξ and ∂₁ with g(ξ,∂₁)=0, so ϱ²|ξ|²<0. In Lemma K2 only the order of 𝖯₋ and 𝖯₊ on ℐ̂ matters; |ξ|² may vanish on intervals. (𝖠2) can be replaced by g(∂₂,∂₂)>0 on the outer axis: then β, followed along ĉ₊ from ℋ to ℐ, stays in (−π/2,π/2), so m=0.

*Differentiability of the horizon.* (R1′) excludes the mode ℓ=1 of (K16), the only one with a single change of sign. It has m₁<1 for every Λ<0. If it were present, |ξ|²/r² would grow like r^{m₁−1} for r→0, so the throat would not be BTZ×S²; and D=Y(Y+uZ) would be negative on the half of the S² where u<0, against (K3). In the language of part C it is the mode (P2) with ℓ=1, −1<n<0, a deformation of BTZ×S² that grows towards the horizon. For Λ=0 it is marginal (m₁=1, n=0) and leads from BTZ×S² to the throats of the dipole rings. So one should expect that extremal limits of magnetic dipole rings in AdS5, if they exist, have no near-horizon geometry of the form (D1) at all (heuristic remark, not used).

*An application.* arXiv:2611.26287 constructs, at leading order in the ratio of the thickness of the ring to its radius and to the AdS radius, extremal rings in global AdS5 for minimal gauged supergravity and finds "three candidate branches for a regular extremal completion". One of them, the "magnetic null wave" (Q=0; the second string in (J12) with Q=0), is purely magnetic. By Theorem K this branch has no completion with F∧F=0, like the leading-order solution, that satisfies (𝖠1), (𝖠2) and has a near-horizon geometry in the sense of (R1′), whatever the differentiability of its horizon. (The other two branches have an electric charge and F∧F≠0; see L.6 for them.)

*Not covered:* rings with F∧F≠0, unless their throat is BTZ×S² with h/𝓑∉𝒟_λ (or another near-horizon geometry excluded in parts F, G, H, M), or they satisfy one of the conditions excluded in part L (static; no rotation along the S²; for λ≠0 no rotation along the S¹); in their equations the right-hand sides of (K5) do not vanish. Rings without a near-horizon geometry in the sense of (R1′) are not covered either. The degenerate black rings of arXiv:2106.12632 *(added for the submission to Physics Commons)* are an example of such objects: extremal solutions of minimal gauged supergravity with two equal angular momenta, asymptotic to global AdS5, whose near-horizon geometry is locally AdS3×S², with the circle of the ring collapsing at the horizon; its authors state that these solutions are not regular (a curvature singularity that can be reached, or an orbifold singularity on the horizon). So they are not counterexamples either.

### K.9 Solutions with F∧F=0 and a locally AdS5 end

A large part of the argument does not need a ring in global AdS5. In this section let (M,g,F) be as in the definition in F.6, with (R1′) instead of (R1), but with the topology of Theorem A: M∪ℋ∪ℐ is 𝒢-equivariantly homeomorphic to ℝ×S¹×{x∈ℝ³: 1≤|x|≤2}, and M∪ℐ is diffeomorphic to the corresponding set, where ξ acts by translations of ℝ, ∂₂ rotates the S¹, ∂₁ rotates ℝ³ about an axis, ℋ={|x|=1} and ℐ={|x|=2}. So ∂₂ has no zeros, both axes of ∂₁ run from ℋ to ℐ, and ℐ≅ℝ×S¹×S².

*The field.* Let Λ<0 and F∧F=0. The steps (i), (ii) in the proof of Lemma K0, part 2, and part 1 of this lemma use the topology only through (T1)–(T3) and the existence of a point with ∂₁=0, ∂₂≠0. All this holds here: M/𝒢 is a half annulus, so it is simply connected; ∂₁ has zeros in M, and ∂₂ has none; F(ξ,∂₂) is constant on M and by (R1′) equal to r·F(r^{-1}ξ,∂₂)=O(r), so it is 0; and (T3) was shown in F.6. So for some constant c₁

    g(∂₁,ξ)=g(∂₁,X)=0,     ι_ξF=ι_XF=0,        X:=∂₂+c₁∂₁ ,                                                                                       (K17)

i.e. (K1) with X in place of ∂₂. Here c₁≠0 is possible, because ∂₂ has no zeros. We work on the covering of M on which φ² is unwrapped, and X takes the place of ∂₂ in everything that follows: Y=g(ξ,X), Z=g(X,X). Instead of (𝖠1) we assume

 (𝖠3) on ℐ g(ξ,X) has no zero or vanishes identically, and g(ξ,ξ) does not take both signs (signs of ϱ²g).

*(𝖠3) holds if ϱ²g|_ℐ is conformal to −dt²+dz²+a₀²dΩ² with periodic z, as in Theorem A* (a twist (z,φ)~(z+L_z,φ+α) is allowed). This metric has |Weyl|²=4/(3a₀⁴), a constant ≠0, which a conformal map multiplies with the power −4 of its conformal factor; so conformal maps are isometries. The Killing fields are contained in span(∂_t,∂_z)⊕so(3). ∂₁ has zeros, so it lies in so(3); ξ and X commute with ∂₁ and are orthogonal to it, so they lie in span(∂_t,∂_z), and their scalar products are constant up to the conformal factor.

**Corollary K7.** *Let Λ<0, λ∈ℝ, and let (M,g,F) be a solution, as just described, with F∧F=0, (𝖠2) and (𝖠3). Then its near-horizon geometry is BTZ×S², and g(ξ,ξ)=0 on all of M. If moreover the horizon is C^∞ and the end is asymptotically locally AdS5 in the sense of A.0, then (P1), (P2) or (P3) holds for some n≥1, ℓ≥1.*

So a smooth solution of this kind can exist only for countably many values of 𝓑²/|Λ|, which do not depend on λ, and never with an inhomogeneous near-horizon geometry like those of Theorem G, part 1.

*Proof.* Lemma F6 applies, and K.2 holds with R=∅ (and X in place of ∂₂): D>0 and (K6) on all of M; 𝖡̂ is a closed disc with the boundary arcs ℋ̂, ĉ₊, ℐ̂, ĉ₋. On ℐ ξ and X are linearly independent; the timelike T=aξ+bX+c∂₁ of F.6 (iii) has a timelike part aξ+bX, because ∂₁ is orthogonal to it and ϱ²|∂₁|²≥0. So ϱ⁴D>0 on ℐ, and (ϱ²Y,ϱ²Z)≠0 there. Hence β is continuous on 𝖡̂, with β=0 on ℋ̂ by (K7). By (𝖠2) g(X,X)≥0 on M, because X is a limit of fields ∂₂+c∂₁ with rational c, whose orbits are closed.

(i) *Signs of Y and Z.* As in the proof of Lemma K1, but without a cut-off function at R, min(0,min_ℐ̂β)≤β≤max(0,max_ℐ̂β), and |β|≤π/2 because Z≥0. If Y vanished on ℐ, we would have β=0 on ℐ̂, hence β≡0, Y≡0 and k=0, which contradicts the second equation (K11) (step (iii) in the proof of Lemma K1). So, after a change of the sign of X (and φ²) if necessary, Y>0 on ℐ, i.e. 0<β≤π/2 on ℐ̂. As β=0 on ℋ̂, β is not constant, and the strong maximum principle gives 0<β<π/2 on M. So Y>0 and Z>0 on M, and k>0.

(ii) *The throat.* u=−P/Y is smooth on M and continuous on 𝖡̂, with u=0 on ℋ̂. By (𝖠3) u≥0 on ℐ̂ or u≤0 on ℐ̂. Test functions (∓u−ε)₊, which have compact support in M/𝒢, in the first equation (K6) show that u≥0 on M, resp. u≤0 on M. So U in (K10) does not change its sign on [x₋,x₊], and neither does y'=−(2kZ/Γ)U (Lemma K3). As y vanishes at both poles, y≡0 and U≡0. By Lemma K4 the near-horizon geometry is BTZ×S².

(iii) *ξ is null.* The Steps 1 and 2 of K.6 concern a neighbourhood of ℋ only. A leading term e^{ν_ℓs}cP_ℓ with ℓ≥2, c≠0 would change its sign on the S², in contradiction to (ii). So u=O(e^{as}) for every a, and Step 4 gives P=0 near ℋ, hence P≡0 on M by (R2) and Lemma F4.

(iv) *Smooth horizon.* Let σ̂ be the reflection φ→−φ as in the proof of Corollary K5, where φ is the angle of ∂₁ and z that of X. *(g,F)=(σ̂*g,−σ̂*F) near ℋ:* take Gaussian null coordinates in which g_{θφ}=0 at r=0. By (K17) g_{vφ}=g_{zφ}=0, and g_{rφ}=0. The form θ^1=∂₁^♭/|∂₁|²=dφ+(g_{θφ}/|∂₁|²)dθ is closed by (F12); so g_{θφ}/|∂₁|² does not depend on r, hence g_{θφ}=0 and θ^1=dφ, and by (K17) F=dA₁∧dφ. So all Taylor coefficients (C6) of the solution are even.
Suppose that none of (P1)–(P3) holds. In the even sector the characteristic polynomials are the left sides minus the right sides of (P1)–(P3) for ℓ≥1, and 3H(n²+n−1)−4≠0 for ℓ=0 (table in C.4; for ℓ=0, n=1 the first-order part of (C5) remains, which is a gauge mode: F.4, proof of (III)). So all the coefficients are gauge modes, and as in F.4, proof of (III), a neighbourhood of ℋ is locally isometric to BTZ×S², which contradicts the asymptotically locally AdS5 end. ∎

*Remarks.* 1. For horizons that are not smooth there is no such restriction. The extremal magnetic strings with S² sections of arXiv:0708.2402 (constructed numerically there) have the form e^{2V}(−dt²+dz²)+ds²+e^{2D}dΩ², F=const·dvol(S²), with V, D depending on s, and the throat AdS3×S². For periodic z the S¹ has length zero at their horizon. But one can add a null wave: the metric plus W(dt−dz)² with W=c·e^{2V}∫_s^∞e^{−2V−2D}ds', c>0, solves the same equations with the same F (line A8 of `thmK_equations.py`; section 4 of that paper has such waves on supersymmetric strings). W tends to a positive constant at the horizon, and the conformal boundary does not change. So these solutions have horizon sections S¹×S² and the throat BTZ×S²; they approach it like r^n with the non-integer solution n of n(n+1)=1+4/(3H) (ℓ=0 in the table of C.4), and ξ is null there. 2. The solution of Theorem A has F∧F≠0, so it is not covered, as it must be. 3. Whether smooth solutions with F∧F=0 exist at the remaining values is not known.
