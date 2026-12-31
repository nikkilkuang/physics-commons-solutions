# A topological modulus for generic 12-parameter local families of planar vector fields

*(solution to PC-014983; status of the claim: see `status.json` and `README.md`)*

## 0. Result

Notation. "Smooth" means C^∞. A *local family* is the germ at (0,O) of a smooth family V=(v_α), α∈(R^k,0), of vector fields near a point O∈R², with v_0(O)=0.
Moderate equivalence is the relation of the problem statement, i.e. [GI, Def. "def-moderate-local"] with Z_1={O}, Z_2={Õ}. From it we shall use **only** the following:

(E1) h is a homeomorphism of the parameter germs, h(0)=0;
(E2) for every small α the map H_α is a homeomorphism of a neighbourhood U of O onto H_α(U), carrying oriented orbits of v_α|_U to oriented orbits of ṽ_{h(α)}|_{H_α(U)};
(E3) for every neighbourhood 𝒱 of (0,O) (of (0,Õ)) the set **H**(𝒱) (**H**^{-1}(𝒱)) contains a neighbourhood of (0,Õ) (of (0,O)), where **H**(α,x)=(h(α),H_α(x)).

(E3) is condition 4 of the cited definition. It also follows from the joint continuity at the equilibria required in the problem statement, if every H_α maps U homeomorphically onto an open neighbourhood Ũ_α of Õ: continuity of **H** at (0,O) gives the statement on **H**^{-1}(𝒱). If (α̃_n,x̃_n)→(0,Õ) were outside **H**(𝒱), then x̃_n∉Ũ_{α_n} for large n by the continuity of **H**^{-1} at (0,Õ), α_n=h^{-1}(α̃_n); on the segment from Õ to x̃_n there would be points y_n∈Ũ_{α_n} so close to ∂Ũ_{α_n} that H_{α_n}^{-1}(y_n) is near ∂U, although y_n→Õ, a contradiction. No other continuity of H_α in α is used; for α≠0 none is available. The homeomorphisms H_α may preserve or reverse the orientation of the plane.

**The class.** Give x the weight 1 and y the weight 2; the monomial fields x^a y^b ∂_x and x^a y^b ∂_y have *degree* a+2b−1 and a+2b−2. There are 15 monomial fields of degree ≤2 (six with ∂_x, nine with ∂_y). For c_1<c_2<c_3 and l=(l_1,l_2,l_3), l_i>0, put f_i=y−c_i x² and let v*=v*[c,l] be the field of degree 3

  P* = Σ_i l_i Π_{j≠i} f_j,  Q* = 2x Σ_i c_i l_i Π_{j≠i} f_j.   (0.1)

It has the first integral Π|f_i|^{l_i}, and the parabolas f_i=0 are invariant. Let

  Λ = { l∈R³_{>0} : l_2<l_1, l_2<l_3, l_3²>l_1l_2, l_1²>l_2l_3 }  (open, nonempty, e.g. (3,1,4)∈Λ).

𝔉 denotes the set of local 12-parameter families such that

(A) in suitable linear coordinates centred at O, v_0=v*[c,l]+(terms of degree ≥4) with c_1<c_2<c_3, l∈Λ;
(B) (transversality) the linear map R^{12}×R³→R^{15}, (α̇;a,b,c) ↦ j(∂_αv|_{α=0}·α̇ + [a∂_x+bx∂_y+c∂_y , v_0]), is an isomorphism, where j(u)∈R^{15} is the vector of the Taylor coefficients at O of the monomial fields of degree ≤2.

The numbers l_1:l_2:l_3 are determined by v_0 up to the order reversal (l_1,l_2,l_3)→(l_3,l_2,l_1) (and a common factor); see 1.1. Put

  A_1=ln( l_3²/(l_1l_2) )>0,  A_2=ln( l_1²/(l_2l_3) )>0,  **m(V) = | ln(A_1/A_2) |**.   (0.2)

> **Theorem.** (i) 𝔉 is open in the following sense: if a family V_0 on B×D (B⊂R^{12}, D⊂R² closed balls) has a germ in 𝔉 at (0,O), then every family C^6-close to V_0 on B×D has exactly one point (α_*,O_*) near (0,O) at which its germ is in 𝔉, and (α_*,O_*) and m depend continuously on the family. 𝔉 is not empty.
> (ii) m is not constant: it is a nonconstant real-analytic function of the principal part off the set A_1=A_2.
> (iii) If V,Ṽ∈𝔉 are moderately equivalent, then m(V)=m(Ṽ).

So m is a numerical modulus of moderate topological equivalence of local families, with k=12, on an open set of families: the answer to the question is **yes**. As only (E1)–(E3) are used, m is an invariant already of the weaker relation "weak equivalence localised at the equilibria".

**Idea.** In the unfolding of v_0 there is a unique curve T of parameters for which the field has two six-sector saddles p,q joined by three connections (a "double eye"). Uniqueness comes from an explicit contact argument. For α∈T close to 0 the two quadratic parts at p and q have residues close to l_1:l_2:l_3. Near T, p and q split into triangles of three saddles; when all nine possible connections are present, the triangles are nearly straight, so the exponents of all six saddles are close to the ratios l_i/l_j. Near these parameters T' there are fields having two polycycles γ,γ' with a common edge S_2→S_1, one attracting with ln λ(γ)≈A_1 (or A_2), the other repelling with |ln λ(γ')|≈A_2 (or A_1), and each with a separatrix winding onto it from inside. When the common edge breaks, two sequences of sparkling connections appear on the same side; their relative density is ln λ(γ)/|ln λ(γ')| (this is the mechanism of [IKS]). All sets used are defined by topological properties of single fields v_α, hence are respected by h. Letting the parameters tend to T' , then to T, then to 0 gives (iii).
## 1. Preliminaries

### 1.1 The principal part
Write c=y/x². Then P*=x⁴G(c), Q*=x⁵H(c) with

  G(c)=Σ_i l_iΠ_{j≠i}(c−c_j)=Lc²+p_1c+p_2,  H(c)=2Σ_i c_il_iΠ_{j≠i}(c−c_j),  L=l_1+l_2+l_3,
  H(c)−2cG(c)=−2LΠ_j(c−c_j)=:F(c).   (1.1)

Since G(c_i)=l_iΠ_{j≠i}(c_i−c_j), we have G(c_1)>0, G(c_2)<0, G(c_3)>0; so G has two roots g_1∈(c_1,c_2), g_2∈(c_2,c_3). Moreover F'(c_i)=−2L G(c_i)/l_i. The c_i are the roots of H−2cG (the invariant parabolas) and l_i/L is the residue at c_i of G/(LΠ(c−c_j)); so v* determines the c_i and l_i. Linear changes of coordinates preserving the form (A) act on v* by (x,y)→(ax,by), a>0 (a<0 would make the l_i negative), b≠0: c_i→(b/a²)c_i and l_i→(a/b²)l_i, with reversal of the order if b<0. Hence m(V) is well defined, because (A_1,A_2)→(A_2,A_1) under the reversal.

*Mirror symmetry.* The reflection y→−y maps v*[c_1,c_2,c_3;l_1,l_2,l_3] to v*[−c_3,−c_2,−c_1;l_3,l_2,l_1]. Λ is invariant under the reversal and A_1,A_2 are exchanged.

### 1.2 Normal form of the family; openness
Let G₃ be the group of maps g(x,y)=(x+a, y+bx+c), a,b,c∈R.

**Lemma 1.** Let V satisfy (A),(B). There are smooth germs g_α∈G₃, g_0=id, and smooth local coordinates α=(α_1,…,α_12) on the parameter space such that u_α:=(g_α)_*v_α has the form

  u_α = v*_α + Σ_{j=1}^{12} α_jN_j + R_α,   (1.2)

where N_1,…,N_12 are monomial fields of degree ≤2, v*_α is homogeneous of degree 3, depends smoothly on α, v*_0=v*, and R_α has only Taylor terms of degree ≥4 at O.

*Proof.* Let W⊂R^{15} be the span of j([∂_x,v_0]), j([x∂_y,v_0]), j([∂_y,v_0]). By (B) dim W=3. The first two vectors contain only monomials of degree 2 (they come from v*), the third is the sum of its degree 1 part [∂_y,v*] (nonzero, as ∂_yP*=2Ly+p_1x²) and terms of degree 2. Hence three monomials, one of degree 1 and two of degree 2, can be chosen such that the projection of W to their span is bijective; let N_1,…,N_12 be the remaining ones, spanning a complement 𝒩 of W. By the implicit function theorem (derivative with respect to (a,b,c)) there is a unique small g_α with j((g_α)_*v_α)∈𝒩, and by (B) α↦j((g_α)_*v_α)∈𝒩 is a local diffeomorphism; use its components as coordinates. ∎

(In fact dim W=3 always: a[∂_x,v*]+b[x∂_y,v*]=0 gives 2ap_1+2bL=0 and 4ap_2+bp_1=0, so a=0 or p_1²=4Lp_2, which is excluded because G has two different roots. So (B) says exactly that the family is transversal to the class (A), which has codimension 15−3=12.)

*Proof of (i) of the Theorem.* For a family V near V_0 consider Ψ_V(α,a,b,c)=j(g_*v_α), g=(a,b,c)∈G₃. Ψ_{V_0}(0)=0 and dΨ_{V_0}(0) is invertible by (B). Coefficients of monomials of degree ≤2 are Taylor coefficients of order ≤4, so if V is C^6-close to V_0, then Ψ_V is C^1-close to Ψ_{V_0} near 0 and has exactly one zero (α_*,g_*) near 0, which depends continuously on V. At this zero v_{α_*} has (A) at the point O_*=g_*^{-1}(0) with principal part close to that of V_0 (the roots c_i are simple, so c_i,l_i depend continuously on v*, and Λ is open), and (B) persists. Conversely let the germ of v_α at a point O' near O satisfy (A), α near 0. Its 2-jet at O' is, in the coordinates of (A), L'y²∂_x with L'>0; as it is close to the 2-jet Ly²∂_x of v_0, the direction y=0 of (A) is close to that of v_0, and there is g∈G₃ near id with g(O')=0 which maps this direction to {y=0}; then j(g_*v_α)=0 (a linear map preserving {y=0} does not decrease the filtration by degree), so (α,g) is the zero above. Continuity of m is clear, since m is a continuous function of (l_1,l_2,l_3), symmetric under the reversal. The family v*+Σα_jN_j is in 𝔉. ∎

*Proof of (ii).* A_1/A_2 is a nonconstant analytic function on Λ: for l=(3,1,4) it is ln(16/3)/ln(9/4)≈2.064, for l=(1.5,1,1.7) it is ln(2.89/1.5)/ln(2.25/1.7)≈2.340, for l=(3,1,3) it is 1. ∎

Conjugation by g_α and the smooth change of parameters do not affect moderate equivalence. **From now on every family of 𝔉 is written in the form (1.2)**; it remains to prove (iii).

### 1.3 Rescaling
Let w_j=3−deg N_j∈{1,…,5}, ρ(α)=Σ_j|α_j|^{1/w_j}, and N(x,y)=(x⁴+y²)^{1/4}. For r>0 the substitution x=rX, y=r²Y, α_j=r^{w_j}α̂_j, t=r^{−3}τ transforms u_α to

  v*+Σ_jα̂_jN_j+O(r),   (1.3)

where O(r) is r times a smooth function of (X,Y,α̂,r), r≥0 (every component of R_α of degree ≥4 gets a factor r, and v*_α−v*=O(r)). In general, for a smooth germ R(x,y,α) all of whose monomials have weighted order ≥n, R=O(N^n).

### 1.4 Localisation
**Lemma 2.** There are N_0>0, R_0≥1 and a neighbourhood 𝒜 of 0 in the parameter space such that, for U_0={N≤N_0} and α∈𝒜, every orbit of u_α|_{U_0} passing through a point with R_0ρ(α)≤N≤N_0 leaves U_0 in positive or in negative time. Hence all singular points, all closed orbits, and all orbits staying in U_0 for all times are contained in K_α:={N≤R_0ρ(α)}.
Moreover the germ v_0 has at O exactly six sectors, all hyperbolic.

*Proof.* On S={N=1} use a coordinate θ; the Euler field x∂_x+2y∂_y generates dilations. For v* we get N˙=N⁴a(θ), θ˙=N³b(θ). Zeros of b are the points where v* is parallel to the Euler field, xQ*−2yP*=x⁶F(c)=0 for x≠0, while for x=0, y≠0, −2yP*=−2Ly³≠0. So there are six zeros θ_i^±: c=c_i, ±x>0. There x˙=x⁴G(c_i), c˙=x³F(c), so a(θ_i^±) has the sign of ±G(c_i)≠0 and, since F'(c_i)=−2LG(c_i)/l_i, b'(θ_i^±) has the opposite sign. Thus the zeros of b are simple and alternate between *out-points* (a>0,b'<0) and *in-points* (a<0, b'>0). Choose disjoint closed arcs J_out, J_in around them, on which |a|≥2a_0>0, such that b points strictly into J_out and out of J_in at their end points, |b|≥2b_0>0 outside. By 1.3, for u_α one has N˙=N⁴(a+η_1), θ˙=N³(b+η_2), |η_1|+|η_2|≤C(ρ(α)/N+N) for ρ(α)≤N≤N_0. So if N_0 is small and N≥R_1ρ(α), R_1 large, the inequalities persist with a_0,b_0. A point with θ∈J_out stays in J_out in positive time while N increases with N˙≥a_0N⁴, so it leaves U_0; similarly for J_in in negative time. If θ is in neither, then θ moves monotonically to some J_out in positive time, and |d ln N/dθ|≤C', so N changes at most by a factor e^{C''} before J_out is reached. So the claim holds with R_0=R_1e^{C''}. For α=0 the same analysis gives six separatrices and six hyperbolic sectors. ∎

A **connection** of u_α is an orbit in U_0 whose α- and ω-limit sets are singular points. By Lemma 2, connections, polycycles (closed curves formed by connections and singular points, coherently oriented) and closed orbits in U_0 lie in K_α.

### 1.5 Multiplicities and indices
The *multiplicity* of a singular point z of a field P∂_x+Q∂_y is dim E_z/(P,Q), E_z the algebra of smooth germs at z.

**Lemma 3.** After decreasing N_0 and 𝒜: for α∈𝒜 the singular points of u_α in U_0 have total multiplicity ≤10 and total index −2. A singular point with nonzero 1-jet has index −1, 0 or 1; it has multiplicity 1 iff its Jacobian J is ≠0, and then its index is sgn J. A singular point with zero 1-jet has multiplicity ≥4, with equality iff its two quadratic parts P_2,Q_2 have no common linear factor (over C).

*Proof.* For v_0 we have P=Ly²+p_1x²y+p_2x⁴+(terms of degree ≥5 in the weights 1,2) with two different real roots g_1,g_2 of G; so P=(unit)·(y−φ_1(x))(y−φ_2(x)), φ_i smooth, φ_i=g_ix²+O(x³). The multiplicity of v_0 at O is the sum of the orders at x=0 of Q(x,φ_i(x))=x⁵H(g_i)+O(x⁶), and H(g_i)=F(g_i)≠0; so it is 10. By the Malgrange preparation theorem the algebra of germs in (x,y,α) at 0 modulo (P,Q) is generated by 10 elements over the germs in α. Hence, for small N_0 and α, in 𝔄=⊕_zE_z/(P_α,Q_α) (z over the zeros in U_0) the images of all polynomials of degree ≤10 in x,y lie in a space of dimension ≤10. If dim 𝔄 were ≥11, the images 𝔄_m of the polynomials of degree ≤m would satisfy 𝔄_0⊊𝔄_1⊊… until 𝔄 is reached (if 𝔄_m=𝔄_{m+1}, then 𝔄_m is invariant under multiplication by x and y, so it is 𝔄), and dim 𝔄_{10}≥11, a contradiction. So the total multiplicity is ≤10. The total index equals the index of v_0 at O, which is 1−6/2=−2 by Lemma 2. If the 1-jet at z is nonzero, some linear combination of P,Q can be taken as a coordinate s, and (P,Q) is, up to a constant linear map of the target, (s,q(t)+s·h), homotopic to (s,q(t)) without new zeros; so the index is 0 or ±1; the statements on J≠0 are clear. If P,Q∈𝔪² then dim E/(P,Q)≥dim E/((P,Q)+𝔪³)≥1+2+3−2=4. If P_2,Q_2 have no common factor, the multiplicity is 4; if they have one, then the products of P_2,Q_2 with linear forms span at most a 3-dimensional subspace of the 4-dimensional space of cubic forms, and dim E/((P,Q)+𝔪⁴)≥10−2−3=5. ∎

*The index is topological.* The index of an isolated singular point z of a planar field is the fixed point index of z for the time-t map of its flow, t>0 small. If a homeomorphism maps oriented orbits to oriented orbits, it carries this flow to a continuous flow with the same oriented orbits as the flow of the second field, i.e. to a time change of it, and the two time-t maps are homotopic without fixed points on small circles around the singular point (t small compared with the periods of closed orbits near it, which are bounded below). So the index is invariant under topological equivalence, also if the homeomorphism reverses the orientation of the plane.

In the sequel *saddle* means singular point of index −1 and *antisaddle* singular point of index +1. A singular point with J<0 is a hyperbolic saddle with eigenvalues −μ_−<0<μ_+; its **exponent** is λ=μ_−/μ_+. If an orbit enters near the stable separatrix at distance x and leaves near an unstable separatrix, its exit distance is D(x)≍x^λ.
## 2. The double eye

**Definition.** A *six-saddle* is a singular point having exactly six sectors, all hyperbolic (index −2). Let 𝐓 be the set of α∈𝒜, α≠0, for which u_α has in U_0 two six-saddles p,q and three connections κ_1,κ_2,κ_3, each joining p and q (in one of the two directions), such that no orbit in the two bounded components of the complement of Θ=p∪q∪κ_1∪κ_2∪κ_3 tends to p or q in positive or negative time.

For a homogeneous quadratic field with three different real invariant lines ℓ_i=0 (ℓ_i linear forms) one has a unique representation

  Q̄=Σ_i l_i(Π_{j≠i}ℓ_j)·J∇ℓ_i, J∇ℓ=(ℓ_y,−ℓ_x)   (2.1)

(partial fractions; xQ̄_2−yQ̄_1=−(Σl_i)Πℓ_j), and we call l_1:l_2:l_3 its *residues* (rescaling ℓ_i does not change l_i up to a common factor). It has first integral Π|ℓ_i|^{l_i}. In polar coordinates the invariant direction ℓ_i=0 is a hyperbolic point with ratio (angular eigenvalue)/(radial eigenvalue)=−(Σl_j)/l_i, so all six sectors are hyperbolic iff the l_i have the same sign.

**Proposition 1.** There are d_0>0 and a continuous injective curve d↦α_T(d)∈𝐓, 0<d<d_0, with α_T(d)→0 as d→0, such that 𝐓∩𝒜'⊂α_T((0,d_0)) for some neighbourhood 𝒜'⊂𝒜 of 0; and if α_T(d_n)→0 then d_n→0. For α=α_T(d):
(a) u_α has in U_0 exactly four singular points: p,q (multiplicity 4) and one simple antisaddle N_12, N_23 in each bounded component Φ_12, Φ_23 of the complement of Θ;
(b) there are coordinates (X,Y), depending smoothly on α, x=dX, y=d²Y up to an element of G₃, in which p=(0,0), q=(1,0), and κ_i is O(d)-close to the arc Y=c_iX(X−1), 0<X<1; κ_1,κ_3 go from p to q, κ_2 from q to p; Φ_12 lies between κ_1 (above) and κ_2, Φ_23 between κ_2 and κ_3 (below); the six other separatrices of p and q leave U_0 (in the other time direction);
(c) the quadratic parts of u_α at p and q have residues l^p(d), l^q(d), numbered so that ℓ_i=0 is the tangent of κ_i; l^p(d)→l and l^q(d)→l (as ratios) when d→0.

The proof occupies the rest of this section. Constants C, K,… do not depend on α∈𝒜.

### 2.1 Two points with zero 1-jet
Let α∈𝐓 (or, more generally, let u_α have in U_0 two singular points p,q of index −2). By Lemma 3 both have zero 1-jet and multiplicity ≥4; the remaining singular points have total multiplicity ≤2 and total index +2, so they are two simple antisaddles, and p,q have multiplicity exactly 4: their quadratic parts have no common factor.

On U_0 we have ∂_y²P≥L (for small N_0, 𝒜). A function of y with this property cannot have double zeros at two points; so x_p≠x_q, and we let x_p<x_q, d:=x_q−x_p≤2R_0ρ, ρ=ρ(α). Let ς=(y_q−y_p)/d. The function τ↦P(p+τd(1,ς)) has double zeros at τ=0,1, so P_xx+2ςP_xy+ς²P_yy=0 at some point of the segment [p,q]⊂{|x|≤Cρ,|y|≤Cρ²}. There P_xx=O(ρ²), P_xy=O(ρ), P_yy≥L, whence |ς|≤Cρ. Let g∈G₃ be the map with g(p)=(0,0), g(q)=(d,0); its coefficients a,b,c are O(ρ),O(ρ),O(ρ²). Write ũ=g_*u_α=P̃∂_x+Q̃∂_y. K_α is mapped into the box 𝔅={|x|≤C_1ρ, |y|≤C_1ρ²}. Put z=x(x−d).

P̃(·,0) and Q̃(·,0) have double zeros at 0 and d, ∂_yP̃(·,0), ∂_yQ̃(·,0) vanish at 0 and d. By Hadamard's lemma

  P̃=z²a_1(x)+zy b_1(x)+y²A_1(x,y), Q̃=z²a_2(x)+zy b_2(x)+y²A_2(x,y),   (2.2)

with functions bounded in C^r uniformly in α. Set S(c)=s_2+s_1c+s_0c² with s_2=a_2(0), s_1=b_2(0), s_0=A_2(0,0), and |s|=max|s_i|. The degree 3 part of ũ is v*+O(ρ); comparing Taylor coefficients at 0 we get on 𝔅

  a_1=p_2+O(ρ), b_1=p_1+O(ρ), A_1=L+O(ρ);
  a_2+b_2c+A_2c²=S(c)+xH(c)+O(ρ²)(1+c²) for bounded c.   (2.3)

(For instance the coefficient of x⁵ in Q̃ is a_2'(0)+O(d).) The coefficients of the monomials of degree ≤2 of ũ are, by (2.2), polynomials in d with coefficients such that the coefficient of a monomial of degree 3−w is O((d+|s|)^w). On the other hand, the map (α,g)↦j(g_*u_α)∈R^{15} is a local diffeomorphism, and its quasi-homogeneous leading part (α,g)↦j(g_*(v*+Σα_jN_j)) is a quasi-homogeneous local, hence global, diffeomorphism of R^{15}. Therefore

  ρ(α) ≤ C(d+|s|),  and conversely d+|s|≤Cρ(α).   (2.4)

(|s|≤Cρ since s_0,s_1,s_2 are, up to O(d), coefficients of the monomials y²,x²y,x⁴ in Q̃, which have degree 2.)

### 2.2 The contact functions
On the parabola Π_i={y=c_iz} we have, exactly, P̃=z²(a_1+b_1c_i+A_1c_i²), Q̃=z²(a_2+b_2c_i+A_2c_i²). Since H(c_i)=2c_iG(c_i), (2.3) gives for the derivative of h_i:=y−c_iz along the flow, at points of Π_i∩𝔅,

  h˙_i=Q̃−c_i(2x−d)P̃=z²( E_i+O(ρ²) ), E_i:=S(c_i)+d c_iG(c_i).   (2.5)

Let K be such that the O(ρ²) in (2.5), and the similar terms in (2.6), (2.7) below, are <Kρ². So if |E_i|≥Kρ², the flow crosses Π_i∩𝔅∖{p,q} in one direction only: upwards (from h_i<0 to h_i>0) if E_i>0, downwards if E_i<0.

**Directions at p.** In terms of c=−y/(dx) the quadratic part at p=0 is (d²x²G_p(c), d²x²S(c)), G_p=G+O(ρ). A line c=const is invariant for it iff

  n_p(c):=S(c)+dc G_p(c)=0,  n_p(c_i)=E_i+O(ρ²).   (2.6)

The leading coefficient of n_p is positive. Consider the rational function m=S/G_p; it has degree 2, since S and G_p have no common root. It gives the slope of the quadratic part as a function of the direction c=−(slope of the direction)/d. The quadratic part is even, so the self-map of RP¹ (direction)↦(direction of the field) has the same degree as the field on the circle, i.e. the index −2. Since a value of m has at most two preimages, each value has exactly two, m has no critical points, and m is strictly monotone on its intervals of continuity; as the degree is negative and c is a decreasing function of the slope of the direction, m is *increasing* in c. So G_p has two real roots g_1^p<g_2^p, close to g_1,g_2, and m+dc increases from −∞ to +∞ on each of (−∞,g_1^p), (g_1^p,g_2^p), (g_2^p,∞). Hence n_p=G_p·(m+dc) has exactly three roots, and

  ϱ_1<g_1^p<ϱ_2<g_2^p<ϱ_3; n_p<0 on (−∞,ϱ_1), >0 on (ϱ_1,ϱ_2), <0 on (ϱ_2,ϱ_3), >0 on (ϱ_3,∞).

Since c_1<g_1^p<c_2<g_2^p<c_3, for |E_i|≥Kρ² we get: E_1>0⇔ϱ_1<c_1; E_2>0⇔ϱ_2>c_2; E_3>0⇔ϱ_3<c_3, and ϱ_j<c_i for j<i, ϱ_j>c_i for j>i.

**Directions at q.** With x=d+x', c=y/(dx') the quadratic part at q is d²x'²(G_q(c),S_q(c)), G_q=G+O(ρ), S_q=S+dH+O(ρ²), and the invariant lines are the roots of

  n_q(c):=S_q(c)−dcG_q(c), n_q(c_i)=E_i+O(ρ²)   (2.7)

(again by H(c_i)=2c_iG(c_i)), with negative leading coefficient. As c=y/(dx') is an increasing function of the slope of the direction, index −2 means now that S_q/G_q is decreasing, so S_q/G_q−dc decreases from +∞ to −∞ on the three intervals, and there are three roots σ_1<g_1^q<σ_2<g_2^q<σ_3, n_q>0 on (−∞,σ_1),(σ_2,σ_3) and <0 on the other two intervals; for |E_i|≥Kρ²: E_1>0⇔σ_1>c_1; E_2>0⇔σ_2<c_2; E_3>0⇔σ_3>c_3.

**Separatrices.** p is a six-saddle whose quadratic part has no common factor and has exactly three (simple) invariant lines; so p has one separatrix tangent to each of the six half-lines. Call R_j,L_j (R_j^q,L_j^q) the separatrices of p (of q) tangent to c=ϱ_j (c=σ_j) on the right/left side of the point. As x˙ has the sign of G_p(ϱ_j), i.e. +,−,+ for j=1,2,3 (same at q):

  outgoing at p: R_1,R_3,L_2; incoming at p: R_2,L_1,L_3; incoming at q: L_1^q,L_3^q,R_2^q; outgoing at q: L_2^q,R_1^q,R_3^q.   (2.8)

Position with respect to Π_i ("above": h_i>0). Near p, h_i≈−d(ϱ_j−c_i)x: R_j is above iff ϱ_j<c_i, L_j is above iff ϱ_j>c_i. Near q, h_i≈d(σ_j−c_i)x': R_j^q is above iff σ_j>c_i, L_j^q is above iff σ_j<c_i. The counterclockwise order is R_3,R_2,R_1,L_3,L_2,L_1 at p, and R_1^q,R_2^q,R_3^q,L_1^q,L_2^q,L_3^q at q.

### 2.3 Exclusion
**Lemma 4.** If α∈𝐓, then |E_i|<Kρ² for i=1,2,3.

*Proof.* Suppose |E_i|≥Kρ². The three connections lie in K_α, mapped into 𝔅, and do not pass through p,q; so along a connection the sign of h_i changes at most once, and only from − to + if E_i>0. By the definition of 𝐓 the three connections are consecutive in the cyclic order at p and at q, the middle one, at p and at q, being the common boundary of the two bounded faces; and the directions alternate. We write (a)/(b) for above/below.

*Case E_1>0.* p: R_1(a), R_2(b), R_3(b), L_1(b), L_2(a), L_3(a). q: L_j^q all (b), R_j^q all (a). An orbit starting above ends above. So R_1 and L_2 can only be connected to R_2^q; and R_1^q,R_3^q can only be connected to L_3.
 – Two connections p→q, the middle one q→p. The two outgoing separatrices at p are neighbours of the middle one: {R_3,R_1} (middle R_2), {R_1,L_2} (middle L_3) or {L_2,R_3} (middle L_1). {R_1,L_2} is impossible (both would end in R_2^q). In the other two cases one of the connections ends in R_2^q, so the middle one starts at a neighbour of R_2^q, i.e. at R_1^q or R_3^q (a); it ends in R_2(b) or L_1(b): impossible.
 – Two connections q→p, the middle one p→q. If the middle one starts at R_1 or L_2, it ends in R_2^q, and the other two start at its neighbours R_1^q and R_3^q; both would end in L_3: impossible. If it starts at R_3, the other two end in the neighbours L_1(b),R_2(b), so both start below; but only L_2^q is outgoing and below: impossible.

*Case E_2>0.* p: R_1(a), R_2(b), R_3(b), L_1(b), L_2(a), L_3(a). q: L_1^q(a), L_2^q(a), L_3^q(b), R_1^q(b), R_2^q(b), R_3^q(a). So R_1,L_2 can only be connected to L_1^q, and L_2^q,R_3^q only to L_3.
 – Two connections p→q: {R_1,L_2} is impossible. For {R_3,R_1} and {L_2,R_3} the middle one ends in R_2(b), resp. L_1(b), so it starts at R_1^q, the only outgoing separatrix of q below; but one of the other connections ends in L_1^q, which is not a neighbour of R_1^q: impossible.
 – Two connections q→p: if the middle one starts at R_1 or L_2 it ends in L_1^q, whose neighbours R_3^q,L_2^q are both above, so both would end in L_3: impossible. If it starts at R_3, the other two end in L_1(b),R_2(b), so both start below, but only R_1^q does: impossible.

*Other cases.* The transformation (x,t)→(d−x,−t) preserves P̃-type data (z, G, the c_i), changes the sign of all h˙_i, i.e. of all E_i, and exchanges p and q; so the cases E_1<0, E_2<0 follow. The reflection y→−y replaces c_i by −c_{4−i}, preserves the pattern of (2.8) and maps E_3 to −E_1; so the cases E_3≠0 follow. ∎

(The case analysis was also checked by the program `code/check_T_combos.py`: 108 combinations, none survives.)

Now S is the quadratic polynomial with S(c_i)=E_i−dc_iG(c_i), so Lemma 4 gives |s|≤C(d+ρ²), and by (2.4) ρ≤C(d+ρ²), i.e. ρ≤C_2d for small 𝒜. Hence on 𝐓

  C^{−1}d≤ρ(α)≤C_2d, |E_i|≤C_3d², i=1,2,3.   (2.9)

### 2.4 The blown-up strip
Rescale by x=dX, y=d²Y, z=d²Z, Z=X(X−1), and put e_i=E_i/d. Let e(c) be the quadratic polynomial with e(c_i)=e_i. For d=0 and arbitrary e∈R³ consider the polynomial field v̂[e]=P̂∂_X+Q̂∂_Y with

  P̂=Z²G(Y/Z), Q̂=Z²( XH(Y/Z)+S_e(Y/Z) ), S_e=e−cG−F/2   (2.10)

(S_e is quadratic: the coefficient of c³ in −cG−F/2 is −L+L=0). These are exactly the polynomial fields with principal part v* and all other terms of degree ≤2 which have zero 1-jets at (0,0) and (1,0). Indeed, the 12 linear conditions are solvable and independent on the 15-dimensional space: the part a(X)+Yb(X), deg a≤3, deg b≤1, of P̂ is determined by the values of P̂,P̂_X,P̂_Y at the two points (Hermite interpolation), and the part a(X)+Yb(X)+s_0Y², deg a≤4, deg b≤2, of Q̂ is determined up to three parameters.

**Lemma 5.** There are d_1>0 and a smooth map (d,e)↦α̂(d,e), d∈[0,d_1), |e|≤1, such that, for α=(d^{w_j}α̂_j(d,e)), d>0, u_α has two singular points p,q with zero 1-jet, x_q−x_p=d, and invariants e_i; and every α∈𝒜 (𝒜 small) for which u_α has two such points with (2.9) is of this form for a unique (d,e), |e|≤C_3d. The rescaled field û=û_{d,e} (principal coordinates X,Y, p=(0,0), q=(1,0)) depends smoothly on (d,e), and û_{0,e}=v̂[e].

*Proof.* Unknowns: (α̂,ĝ)∈R^{12}×G₃; equations: the rescaled field ĝ_*(rescaled u_α) has zero 1-jets at (0,0),(1,0) (12 equations) and given e (3 equations). For d=0 the field ĝ_*(v*+Σα̂_jN_j) runs through all polynomial fields with principal part v* exactly once (quasi-homogeneous global diffeomorphism, see 2.1), and the 15 equations are affine and independent on this space, as just seen. So for d=0 there is a unique nondegenerate solution, and the implicit function theorem applies, uniformly for |e|≤1. For the points in 𝒜 with (2.9), α̂ and ĝ are bounded, so by compactness they are the solution given by the implicit function theorem if d is small. ∎

Write û in the coordinates (X,c), Y=cZ, on the strip 0<X<1, and divide it by Z (which is negative; the direction of time is then reversed):

  X'=Z Ĝ(X,c), c'=N̂(X,c), Ĝ=G+O(d), N̂=(X−½)F(c)+e(c)+O(d),   (2.11)

smooth in (X,c,d,e) also for X=0,1 and d=0 (by (2.2): P̂/Z² is a polynomial in c with smooth coefficients, etc.; c'=(Q̂/Z²−c(2X−1)P̂/Z²)). On X=0 and X=1 the zeros of N̂ are the directions ϱ_j and σ_j. For d=0,e=0 they are c_1,c_2,c_3, the linearisation at (0,c_i) has eigenvalues −G(c_i) (X-direction) and −½F'(c_i)=LG(c_i)/l_i (c-direction), at (1,c_i) G(c_i) and −LG(c_i)/l_i: hyperbolic saddles, and the lines c=c_i are connections between them. For small (d,e) let R_i (L_i^q) be the unique separatrix of the saddle near (0,c_i) (near (1,c_i)) entering 0<X<1; it depends smoothly on (d,e). Let Δ_i(d,e) be the difference of the c-coordinates of the intersections of R_i and L_i^q with {X=½}.

**Lemma 6.** Δ(0,0)=0 and ∂Δ/∂e(0,0) is invertible; more precisely ∂Δ_i/∂e_j(0,0)=δ_ij·k_i, k_i≠0.

*Proof.* For d=0 the deviation δ=c−c_i of a separatrix satisfies to first order dδ/dX=[(X−½)F'(c_i)δ+e_i]/(ZG(c_i)). As F'(c_i)/G(c_i)=−2L/l_i and (X−½)/Z=½(1/X+1/(X−1)), |Z|^{L/l_i}δ has derivative −e_i|Z|^{L/l_i−1}/G(c_i). The separatrix R_i corresponds to the solution bounded at X=0, L_i^q to the one bounded at X=1. So the difference at X=½ is −(e_i/G(c_i))·4^{L/l_i}∫_0^1|Z|^{L/l_i−1}dX, a convergent integral (L/l_i>1). ∎

### 2.5 End of the proof of Proposition 1
Consider (d,e) small, |e|≤C_3d. For d=0,e=0 the separatrices L_i of p and R_i^q of q are the half parabolas Y=c_iZ, X<0, X>1. For small d they follow them up to |X|=X_0 with X_0 large, i.e. to N≥R_0ρ and directions in the arcs J_out or J_in of Lemma 2; so they leave U_0.

*If Δ(d,e)=0,* then κ_i=R_i=L_i^q are three connections close to Y=c_iZ; p and q have zero 1-jets and quadratic parts close to those of v̂[0], so they are six-saddles. The bounded faces contain no other separatrices of p,q, so α∈𝐓.

*Conversely let α∈𝐓.* By 2.1, (2.9) and Lemma 5 it corresponds to some (d,e). The three connections use only separatrices that do not leave U_0: three at p, R_1,R_2,R_3, and three at q. By (2.8), one of them, κ_2, is L_2^q=R_2, from q to p, and it is the middle one at both points. The other two are R_1 and R_3; as three disjoint arcs joining p and q have opposite cyclic orders at p and q, R_1=L_1^q=:κ_1 and R_3=L_3^q=:κ_3. We claim that κ_i intersects {X=½} near c=c_i exactly once; then Δ_i=0. Let σ be a short transversal segment on {X=½} around c=c_i. The first intersection of κ_i (following R_i from p) and the last one (following L_i^q backwards from q) with {X=½} lie on σ. If they are different, let A,A'∈σ be two consecutive intersections of κ_i with σ, A' later than A. The closed curve J=κ_i[A,A']∪[A',A]_σ is a Jordan curve; all orbits cross [A,A']_σ in the same direction, so the past of κ_i before A and its future after A' are in different components of R²∖J, and so p and q are in different components, say 𝒟_p,𝒟_q (for i=1,3 the past is p). Some κ_j, j≠i, goes in the opposite direction, from q to p if i=1,3 and from p to q if i=2. It must cross J, hence the segment, and in the direction opposite to that of κ_i: a contradiction. So Δ_i=0 for i=1,2,3.

Hence 𝐓 corresponds to the zeros of Δ with d∈(0,d_0), |e|≤C_3d. By Lemma 6 and the implicit function theorem these are the points e=e_T(d), e_T smooth on [0,d_0), e_T(0)=0. Put α_T(d)=(d^{w_j}α̂_j(d,e_T(d))). It is injective, since d=x_q−x_p, and by (2.9) d is small if α_T(d) is. (a),(b) follow from 2.1 and the above; each bounded face contains exactly one of the two antisaddles, because its boundary is a coherently oriented closed curve with hyperbolic corners, so the total index inside is 1. (c): for d→0 the rescaled field tends to v̂[0]=Σ_il_iΠ_{j≠i}(Y−c_jZ)·J∇(Y−c_iZ) (this field has the three invariant parabolas and principal part v*, so it is (2.10) with e=0); since Y−c_iZ vanishes at p and q, its quadratic parts there are (2.1) with ℓ_i=Y+c_iX, resp. ℓ_i=Y−c_i(X−1), and residues exactly l_i. By continuity l^p(d),l^q(d)→l. ∎
## 3. Splitting the two six-saddles into triangles

### 3.1 Connections near a skeleton
Let α_0∈𝒜 and let Sk⊂U_0 be a compact connected union of finitely many singular points and connections of u_{α_0} such that

(Sk1) every bounded component Φ of R²∖Sk contains exactly one singular point; it is a simple antisaddle; ∂Φ is a coherently oriented polycycle, and each of its corners is, inside Φ, one hyperbolic sector;
(Sk2) the unbounded component contains no singular points of u_{α_0} in U_0, and its boundary is not a coherently oriented closed curve;
(Sk3) all orbits of u_{α_0} which are not in Sk and tend to a singular point of Sk and are not in a bounded component leave U_0 in the other time direction.

**Lemma 7.** Let 𝒲 be a neighbourhood of Sk whose closure does not contain the antisaddles in the bounded components. For α close to α_0, every connection of u_α joining singular points in 𝒲 is contained in 𝒲. (The singular points of u_α in 𝒲 are close to those of Sk.)

*Proof.* Let D be a compact subset of a bounded component Φ. Take a short segment τ⊂Φ∪∂Φ transversal to u_{α_0}, with coordinate t≥0, t=0 on a connection in ∂Φ. By (Sk1) the first return map P and its inverse are defined, continuous and positive for small t>0, and tend to 0 as t→0. The arcs of orbits from t to P(t), 0<t≤t_0, fill, together with ∂Φ, a neighbourhood 𝒞(t_0) of ∂Φ in Φ∪∂Φ; choose t_0 with 𝒞(t_0)∩D=∅. If t'≪t_0, then for α close to α_0 every arc of an orbit of u_α going, forwards or backwards in time, from D to 𝒞(t') intersects τ at least twice, at points whose coordinate t decreases while the arc is moving away from D. If an orbit through a point z of D reaches 𝒞(t') in both time directions, then, ordered by time, it has intersections with τ of the form s_2<s_1, then (after z) t_1>t_2. This is impossible, since successive intersections of an orbit with a transversal segment are monotone. So for α close to α_0 every orbit meeting D has a half-orbit staying in Φ∖𝒞(t'), and it does not join two singular points close to Sk.

Let D be a compact subset of U_0 in the unbounded component, and let O be an orbit of u_{α_0} through a point of D which stays in U_0 for t≥0. Its ω-limit set is not a closed orbit (this would surround Sk, hence all singular points, of total index −2, or no singular point). So it contains a singular point of Sk. If it is not a single point, it is, by the Poincaré–Bendixson theorem, a coherently oriented closed curve formed by singular points and connections, to which O spirals. By (Sk3) these connections belong to Sk. O is in the unbounded component, hence outside this curve, and as O spirals to it, no part of the connected set Sk is attached to it from outside; so it is the boundary of the unbounded component, contradicting (Sk2). So O tends to a point of Sk for t→+∞, and by (Sk3) it leaves U_0 for t<0. So every orbit through D leaves U_0 in some time direction; by compactness this remains true for α close to α_0, uniformly on D. ∎

Lemma 7 applies to Sk=Θ, α_0=α_T(d) (Proposition 1: the outer boundary κ_1∪κ_3 is not coherently oriented).

### 3.2 The set 𝐓'
Let 𝒢 be the directed graph with six vertices M,S_1,I,I',S_2,M' and nine arrows, forming four directed triangles:

  f_1: I→S_1→M→I; f_12: I'→I→S_1→I'; f_23: I→S_2→I'→I; f_2: I'→M'→S_2→I'.

(f_1,f_12 have the common arrow I→S_1; f_12,f_23: I'→I; f_23,f_2: S_2→I'. The remaining six arrows S_1→M, M→I, S_1→I', I→S_2, I'→M', M'→S_2 belong to one triangle each. The only two triangles without common vertex are f_1 and f_2. A picture: a strip of four triangles with vertices in the order M,S_1,I,I',S_2,M'.)

**Definition.** 𝐓' is the set of α∈𝒜 such that u_α has in U_0 six singular points of index −1 and nine connections between them realising 𝒢, such that for each of the four triangles f the open disc Φ_f bounded by the closed curve Γ_f of the three connections contains exactly one singular point, and no orbit in Φ_f tends to a vertex of Γ_f.

For α∈𝐓' the remaining singular points have total multiplicity ≤4 and total index +4 (Lemma 3). A singular point with nonzero 1-jet has index ≤1, one with zero 1-jet has multiplicity ≥4 and, if the multiplicity is 4, index ≤2. So there are exactly four of them, simple antisaddles, and the six points of index −1 are simple, i.e. hyperbolic saddles. The index inside Γ_f is +1, so each Φ_f contains one antisaddle N_f and no saddle. A connection between saddles which meets Φ_f would be contained in Φ_f and tend to vertices of Γ_f; so Φ_f∩Γ_{f'}=∅ for all f,f', and the four discs are pairwise disjoint. The set Sk(α):=union of the nine connections and six saddles has the bounded faces Φ_f only.

### 3.3 Quadratic fields with a triangle of saddles
We use the following index formula. Let C be a coherently oriented polycycle (Jordan curve) and suppose that its vertices v have no elliptic sectors. Let h_v be the number of hyperbolic sectors of v in the interior corner; h_v is odd. Then the total index of the singular points inside C is 1+½Σ_v(h_v−1). In particular it is ≥1. (Bendixson; shift C slightly into its interior.)

**Lemma 8.** Let q̂ be a quadratic vector field whose quadratic part Q̄ is (2.1) with l_i>0. Suppose q̂ has three saddles A_1,A_2,A_3 and one antisaddle N, all simple, and connections A_1→A_2→A_3→A_1 forming a Jordan curve C. Then the three lines A_iA_j are invariant, C is the boundary of the triangle A_1A_2A_3, and

  q̂=Σ_i l_i(Π_{j≠i}L_j)J∇L_i with affine functions L_i=ℓ_i+h_i.   (3.1)

If the connection arriving at a vertex lies on L_i=0 and the one leaving it on L_j=0, the exponent of this saddle is l_i/l_j.

*Proof.* Q̄ has no common factor, so P and Q have no common component, q̂ has no further singular points, and the A_i are not collinear (a quadratic polynomial with three zeros on a line vanishes on it). The index inside C is ≥1; so N is inside, no A_i is, and h_v=1 for all vertices: no orbit in the interior D of C tends to a vertex.

*N lies in the open triangle A_1A_2A_3.* Let u_1,u_2,u_3 be barycentric coordinates. The components of q̂ are P=p_{12}u_1u_2+p_{13}u_1u_3+p_{23}u_2u_3 and Q=q_{12}u_1u_2+…, since they vanish at the vertices. N is not on a side line u_i=0 (on it P,Q would be multiples of one product u_ju_k, vanishing only at vertices, or the whole line would consist of zeros). Dividing by u_1u_2u_3 we get that (1/u_3,1/u_2,1/u_1)(N) is proportional to the vector product of (p_{12},p_{13},p_{23}) and (q_{12},q_{13},q_{23}), whose components are, up to one common factor, the Jacobians of q̂ at A_3,A_2,A_1. These are all negative, so u_1,u_2,u_3 have the same sign at N; their sum is 1, so they are positive.

*D is convex.* Let ℓ be a line without singular points on it and transversal to C at all points of ℓ∩C. C is coherently oriented and is the boundary of D, so at consecutive points of ℓ∩C the field crosses ℓ in opposite directions; hence the normal component of q̂ along ℓ, a polynomial of degree ≤2 which is not identically zero if ℓ∩C≠∅, has a zero between consecutive points. So ℓ∩C has at most 2 points (its number is even). As this holds for almost all lines, D̄ is convex.

*The sides are straight.* Let u be an affine function vanishing on the line A_1A_2. Along this line q̂·∇u is a quadratic polynomial vanishing at A_1 and A_2, so it is either identically 0, or of constant sign ≠0 between A_1 and A_2. Suppose the latter. The open segment (A_1A_2) lies in D̄ by convexity, and it does not meet C: at a point of C on it, C would cross the segment transversally and the segment would leave D̄. So it divides D into two parts; let K be the part bounded by the connection A_1→A_2 and the segment. The field crosses the segment in one direction, so K is positively or negatively invariant; reversing time assume positively. The ω-limit set of an orbit entering K lies in K̄. It is not a vertex, as no orbit in D tends to a vertex; it is not a closed orbit or polycycle unless K contains a singular point (a polycycle in K̄ would contain a connection inside D tending to a vertex). So K contains a singular point, which must be N. But the triangle A_1A_2A_3 lies in D̄ (convexity) on the other side of the segment; so N is not in the open triangle, a contradiction. Hence the line A_1A_2 is invariant; the segment is then a connection between A_1 and A_2 in D̄, so it lies on C. The same holds for the other pairs.

*Formula.* The directions of the three invariant lines are invariant for Q̄, so they are parallel to ℓ_i=0; let L_i=ℓ_i+h_i vanish on them. The quadratic fields for which three given lines in general position are invariant vanish at the three vertices and are determined by three further numbers (in barycentric coordinates u_k˙=0 on u_k=0 leaves for each pair i<j one free coefficient, as u_1˙+u_2˙+u_3˙=0). The fields (3.1) with arbitrary l_i form such a 3-dimensional space. Comparing quadratic parts gives (3.1). Near L_i=L_j=0 there is the first integral |L_i|^{l_i}|L_j|^{l_j}·(nonzero smooth function), so an orbit entering at distance x from {L_i=0} leaves at distance ≍x^{l_i/l_j} from {L_j=0}. ∎

**Lemma 9.** Let w_k be smooth fields, depending smoothly on finitely many parameters converging to a limit value, on a small disc 𝒩 around 0; let the limit field w_∞ have at 0 a zero 1-jet with quadratic part Q̄ as in (2.1), l_i>0. Suppose that w_k has in 𝒩 exactly four singular points, three saddles A_1^k,A_2^k,A_3^k and an antisaddle N^k, all simple and converging to 0, and connections A_1^k→A_2^k→A_3^k→A_1^k in 𝒩 forming a Jordan curve C_k. Let ε_k be the diameter of the set of the four points. Then, along a subsequence, the fields ε_k^{−2}w_k(A_1^k+ε_kζ) converge, smoothly on compact sets, to a field q̂ as in Lemma 8, the points ε_k^{−1}(A_i^k−A_1^k) converge to its vertices A_i, and the rescaled connections converge to the sides A_i→A_{i+1}.

*Proof.* (1) Write w_k(A_1^k+z)=B_kz+Q̄_k(z)+O(|z|³), Q̄_k→Q̄, B_k→0, and w̃_k(ζ)=ε_k^{−2}w_k(A_1^k+ε_kζ)=ε_k^{−1}B_kζ+Q̄_k(ζ)+O(ε_k|ζ|³). If β_k:=|ε_k^{−1}B_k|→∞ along a subsequence, then β_k^{−2}w̃_k(β_kη)=B̂_kη+Q̄_k(η)+O(|B_k||η|³), |B̂_k|=1, and all four singular points tend to η=0. The limit B̂η+Q̄(η) has total index −2 and total multiplicity 4; as in Lemma 3 the zeros of the perturbation in a compact set have total multiplicity at most 4 and they lie in a compact set (Q̄ dominates for large |η|), so the limit field has the only zero η=0, of index −2, and B̂=0 by Lemma 3; a contradiction. So we may assume w̃_k→q̂=B̂ζ+Q̄(ζ).
(2) As in Lemma 2 (Q̄ has six hyperbolic sectors; 𝒩 is small) there is R such that orbits through points with |ζ|≥R leave 𝒩 in one time direction. So the rescaled curves C_k are in {|ζ|≤R}.
(3) q̂ has total multiplicity 4 and total index −2. The four rescaled points converge to zeros of q̂; a zero to which m of them converge has multiplicity m and index equal to the sum of their indices. There are at least two different zeros, so m≤3, all zeros of q̂ have nonzero 1-jet, and their index is in {−1,0,1}. So the only possibilities are: (α) four simple zeros; (β) A_i^k and N^k have a common limit (index 0), the other two saddles have simple limits; (γ) A_i^k,A_j^k,N^k have a common limit (index −1, multiplicity 3), the third saddle has a simple limit. In all cases the zeros other than simple antisaddles have nonzero 1-jet and index ≤0; by the classification of semi-hyperbolic and nilpotent singular points (Andreev) they have no elliptic sectors.
(4) *The limit path.* First we note:

(∗) *A segment transversal to w̃_k has at most one point in common with C_k.* Indeed C_k is the coherently oriented boundary of int C_k; so at two points of C_k that are consecutive on the segment it would cross the segment in opposite directions.

Follow the closed curve C_k periodically, starting at A_1^k, and let z_0=lim A_1^k. For small δ the only invariant set of q̂ in the closed δ-neighbourhood of a zero which is not an antisaddle, consisting of full orbits, is the zero itself (there are no elliptic sectors and, the index being ≤0, no closed orbits around it). C_k leaves the δ-neighbourhood of z_0 at a point which (for a subsequence) converges to a point e_0; the backward orbit of e_0 stays in this neighbourhood, so e_0 is on an orbit σ_0 of q̂ with α-limit set z_0. The motion along C_k from the exit point to the next vertex takes an infinite time; so every point of the positive half-orbit of e_0 is a limit of points of C_k. Hence σ_0⊂{|ζ|≤R}, and by (∗) σ_0 has at most one point in common with each segment transversal to q̂. So ω(σ_0) contains no regular point, i.e. it is a zero z_1 of q̂. z_1 is not an antisaddle: a focus or a center-focus is excluded by (∗), and if it were a node, C_k would enter a small disc around it that is positively invariant for w̃_k and contains no saddle. So C_k enters the δ-neighbourhood of z_1, spends there an infinite time (if it passes through a saddle A_i^k in it) or a time tending to ∞ with k, and leaves it, since the saddles A_i^k have at least two different limits [in case (α) three, in case (β) three, in case (γ) two]. As before the exit points converge to a point of an orbit σ_1 with α-limit set z_1, and so on. We get an infinite path z_0→z_1→z_2→… of connections of q̂, none of the z_i being an antisaddle.

(5) As q̂ has finitely many zeros, this path contains a simple closed path, i.e. a coherently oriented polycycle C'. By the index formula the zeros inside C' have total index ≥1. In the cases (β),(γ) all zeros of q̂ have index ≤0, a contradiction. So we are in case (α), and there are finitely many connections between the three saddles A_i:=lim A_i^k. Every polycycle C' of q̂ has N=lim N^k inside; no saddle is inside (otherwise the total index would be ≤0); so the total index is 1 and h_v=1 for all vertices, i.e. no orbit in int C' tends to a vertex. Therefore two polycycles C',C'' coincide: no vertex of C'' is in int C', no connection of C'' is in int C' (it would tend to vertices of C'), so C''∩int C'=∅, and conversely; since both interiors contain N, they are equal.
By (∗), applied to segments transversal to the connections, C_k passes along each connection of q̂ at most once during one turn. So, for a subsequence, one turn of C_k corresponds to a closed path of length ≤6 in the directed graph of the connections of q̂, passing through A_1,A_2,A_3. A closed path is composed of simple closed paths; the only one is C'; so the path is C', passed once. Hence C' has the vertices A_1,A_2,A_3, passed in this order, and its connections A_1→A_2→A_3→A_1 are the limits of those of C_k. Now Lemma 8 applies to q̂ and C'. ∎

### 3.4 Rigidity of 𝐓' near 𝐓
**Proposition 2.** Let 0<d<d_0 and α_k∈𝐓', α_k→α_T(d). Then for large k the saddles M,S_1,I and N_{f_1} are close to p, the saddles I',S_2,M' and N_{f_2} are close to q, and (after passing to a subsequence) either

(X) S_1→I' passes along κ_1, I'→I along κ_2, I→S_2 along κ_3, and the exponents converge as follows:

  λ(I)→l_2^p/l_3^p, λ(S_1)→l_3^p/l_1^p, λ(M)→l_1^p/l_2^p, λ(I')→l_1^q/l_2^q, λ(S_2)→l_3^q/l_1^q, λ(M')→l_2^q/l_3^q;   (3.2)

or (X*) the same with the indices 1 and 3 exchanged.

*Proof.* By Proposition 1, u_{α_k} has near N_12, N_23 one simple antisaddle each, and near p and near q points of total index −2 and total multiplicity ≤4. As there are six saddles and four antisaddles, all simple, there are three saddles and one antisaddle near p, and the same near q. By Lemma 7 all nine connections are in a thin neighbourhood 𝒲 of Θ, consisting of discs 𝒩_p,𝒩_q and strips along κ_1,κ_2,κ_3, in which the orbits follow the κ_i. For a closed curve Γ_f let n_i be the number of its passages along κ_i. N_12 can be joined to infinity by an arc crossing 𝒲 only in the strip of κ_1, N_23 by an arc crossing only the strip of κ_3, and N_12 to N_23 by an arc crossing only the strip of κ_2. By the directions of κ_i the winding numbers of Γ_f around N_12 and N_23 are −n_1 and n_3 (κ_1 is above, κ_3 below, both directed to the right), and n_2=n_1+n_3. By 3.2 the four discs Φ_f contain one antisaddle each. If Φ_f contains the antisaddle near p, then N_12,N_23 are not in Φ_f, so n_1=n_3=n_2=0 and Γ_f is contained in 𝒩_p. Similarly for q. These two triangles have no common vertex, so they are f_1 and f_2. The other two, f_12 and f_23, contain N_12 and N_23 in some order; so one of them has (n_1,n_2,n_3)=(1,1,0), the other (0,1,1).

Suppose f_1 is near q and f_2 near p. Then the common arrow I'→I of f_12 and f_23 goes from 𝒩_p to 𝒩_q, along κ_1 or κ_3, and the other arrows S_1→I', I→S_2 joining the two groups go from 𝒩_q to 𝒩_p. So the passage along κ_1 (for the triangle containing N_12) and that along κ_3 (for the other one) would both belong to the arrow I'→I, and I'→I would occur with n_3=0 in one triangle and n_3=1 in the other: a contradiction. So f_1 is near p, f_2 near q, I'→I passes along κ_2, S_1→I' along κ_1 or κ_3 according to whether f_12 contains N_12 or N_23, and I→S_2 along the other one.

Consider the first case. By Lemma 9 the triangle Γ_{f_1}, rescaled, converges to a triangle (3.1) with Q̄ the quadratic part of u_{α_T(d)} at p. In the limit field the separatrices of the saddles lie on the lines L_i=0. The connection S_1→I' leaves 𝒩_p along κ_1; so in the limit it is a separatrix of S_1 going to infinity in the direction of R_1 (by (2) in the proof of Lemma 9 the direction in which an orbit leaves is decided at |ζ|≥R), and it lies on L_1=0. In the same way I→S_2 leaves I on L_3=0, and I'→I arrives at I on L_2=0. So I=L_2∩L_3. The connection I→S_1 leaves I, hence is on L_3=0 (L_2 is incoming at I), and S_1=L_1∩L_3; M=L_1∩L_2, S_1→M is on L_1, M→I on L_2. Lemma 8 gives the exponents at p. Similarly at q: S_1→I' arrives at I' on L_1, I'→I leaves on L_2, so I'=L_1∩L_2; I→S_2 arrives on L_3; S_2→I' arrives at I' on L_1, so S_2=L_1∩L_3 and M'=L_2∩L_3. This gives (3.2). The second case is its mirror image. ∎

For d→0 the right hand sides of (3.2) tend to the same expressions in l_1,l_2,l_3. So for d small and α∈𝐓' close to α_T(d), of type X, the numbers

  a_v:=ln λ(v), v∈{M,S_1,I,I',S_2,M'}   (3.3)

are as close as we like to ln(l_1/l_2), ln(l_3/l_1), ln(l_2/l_3), ln(l_1/l_2), ln(l_3/l_1), ln(l_2/l_3). In particular

  a_{S_2}+a_{S_1}+a_M≈A_1>0, a_{S_2}+a_{S_1}+a_{M'}≈−A_2<0 (type X); ≈A_2>0, ≈−A_1<0 (type X*).   (3.4)
*Free separatrices.* Of the 24 separatrices of the six saddles, 18 belong to the nine connections. The other six are: in case (X), near p, on the rays of the rescaled triangle going to infinity in the directions L_1 (incoming, of M), L_2 (outgoing, of M), L_3 (incoming, of S_1); near q in the directions R_1^q (outgoing, of S_2), R_2^q (incoming, of M'), R_3^q (outgoing, of M'). For α∈𝐓' close to α_T(d) they follow the corresponding separatrices of p,q and leave U_0. Consequently Sk(α) satisfies (Sk1)–(Sk3): its outer boundary consists of the paths S_1→M→I→S_2 and S_1→I'→M'→S_2 and is not coherently oriented.

### 3.5 Existence and transversality
For α near a point of 𝐓' and each of the nine arrows v→w choose a short transversal segment across the connection, with a coordinate, and let the **gap** b_{vw}(α) be the coordinate of the separatrix of v minus that of w. These are smooth functions; 𝐓' is locally given by the nine equations b_{vw}=0.

**Proposition 3.** For every d∈(0,d_0) (d_0 small) and every neighbourhood 𝒱 of α_T(d) there is α∈𝐓'∩𝒱 of type X. Moreover 𝒱 can be chosen so small that at every α∈𝐓'∩𝒱 the nine differentials db_{vw}(α) are linearly independent.

*Proof.* (1) *Coordinates near α_T(d).* Let f=ξ_1P+ξ_2Q be a combination whose quadratic part at p is nondegenerate, and p(α) its critical point near p. The 1-jet of u_α at p(α) is given by β^p(α)=(A,b)∈𝔅_p, the 4-dimensional space of pairs with ξA=0. In the same way define q(α), β^q(α)∈𝔅_q. For α in the set β^p=β^q=0 we have the coordinates (d,e) of Lemma 5; extend d and e smoothly (d=x_{q(α)}−x_{p(α)}). We claim that (d,β^p,β^q,e)∈R^{1+4+4+3} are local coordinates at α_T(d). In the scale d the field is close to v̂[0]. Let α̂˙ be a tangent vector of the space {v*+Σα̂_jN_j} at the point corresponding to v̂[0], along which β^p,β^q,e and x_q−x_p do not change to first order. Composing with an infinitesimal motion in G₃ we may assume that p and q do not move. Then the 1-jets at (0,0),(1,0) and e do not change, and the deformation in the 15-dimensional space of Lemma 5 is zero; so α̂˙=0. By continuity the claim holds for small d.

(2) *Scaling at p.* w_α(z)=u_α(p(α)+z)=b+Az+Q̄_α(z)+O(|z|³). For A=εÂ, b=ε²b̂ the field ε^{−2}w_α(εζ)=b̂+Âζ+Q̄_α(ζ)+O(ε) depends smoothly on (ζ;Â,b̂,ε) and the other parameters, ε≥0. Every quadratic field with quadratic part Q̄_α is, by a unique translation, equivalent to one of b̂+Âζ+Q̄_α, (Â,b̂)∈𝔅_p. Among them the fields (3.1) form a curve, homogeneous under ε, with two branches ε>0, ε<0 (two triangles, symmetric with respect to a point). On one of them the separatrix coming from infinity in the direction R_2 meets the vertex L_2∩L_3 first; choose this branch at p. At q choose the branch on which the separatrix coming from infinity in the direction L_1^q meets L_1∩L_2 first. (The orientation of the triangles is then as in (X). Indeed, the field (3.1) restricted to a line L_i=0 has the same direction at both ends and the opposite direction between the two vertices on this line; so the first vertex on the way of an orbit coming from infinity is attracting along the line and the other one is repelling. Hence at p: L_2 is incoming at I:=L_2∩L_3; so L_3 is outgoing there, I is the right one of the two vertices on L_3 and S_1:=L_1∩L_3 is attracting along L_3; so S_1 is repelling along L_1, it is the right vertex on L_1, and M:=L_1∩L_2 is the left one. The connections are I→S_1→M→I, and the separatrices I→∞ in the direction R_3, S_1→∞ in the direction R_1 and ∞→I from the direction R_2 are as required in (X). At q the argument is the same, starting from I':=L_1∩L_2.) Let β̂_p(α) be the point of this branch of unit size, and write (Â,b̂)=β̂_p(α)+ŵ^p, ŵ^p in a 3-dimensional complement of the tangent of the curve. So near α_T(d) the parameters are (d,ε_p,ε_q,ŵ^p,ŵ^q,e) for β^p,β^q in cones around the branches. Let g^p∈R³ be the three gaps for the sides of the rescaled triangle.

**Lemma 10.** For ε_p=0 the differential ∂g^p/∂ŵ^p at ŵ^p=0 is invertible.

*Proof.* Let q̂ be (3.1) and q̂+ηq̇ a perturbation by an affine field q̇ (6-dimensional space). Let L_k^η=L_k+ηm_k+O(η²) be the affine function vanishing at the two saddles of the perturbed field near the vertices on L_k=0. On L_k^η=0 the function (q̂+ηq̇)·∇L_k^η is a quadratic polynomial vanishing at the two saddles, so it is ηω_k(q̇)S_k+O(η²), where S_k>0 is the product of the distances to the two vertices on the open side. The deviation s=L_k^η of a separatrix satisfies s˙=K_ks+ηω_kS_k+O(η²) along the side, K_k=(q̂·∇L_k)/L_k. Hence the gap is ηω_kj_k+O(η²) with j_k=±∫_{−∞}^{∞}S_k exp(−∫_0^tK_k)dt≠0; the integral converges, because at the final saddle S_k~e^{−μ_−t}, K_k→μ_+, and at the initial saddle S_k~e^{μ_+t}, K_k→−μ_−. It remains to show that ω=(ω_1,ω_2,ω_3) has rank 3, i.e. that ker ω has dimension 3. Let ω(q̇)=0. Then on L_k=0: q̇·∇L_k=K_km_k−q̂·∇m_k. The left side is affine. Let μ be the derivative of m_k along the line; the coefficient of the square of the coordinate along the line on the right side is μ(κ_1−κ_2), κ_1,κ_2 the leading coefficients of K_k and of the tangential component of q̂; κ_1−κ_2≠0 because the direction of L_k is a simple invariant direction of Q̄. So μ=0 and m_k is constant for k=1,2,3. The derivative q̇_1 of (3.1) in the direction h˙_i=m_i satisfies the same relations, so q̇−q̇_1 is an affine field with (q̇−q̇_1)·∇L_k=0 on L_k=0 for all k; it vanishes at the three vertices, hence identically. So ker ω={derivatives of (3.1) with respect to h}, of dimension 3. It contains the two translations and the tangent of the curve of the fields (3.1). ∎

(3) *Gaps along κ_i.* Let Δ^ε_1, Δ^ε_2, Δ^ε_3 be the gaps, measured on {X=½} by the coordinate c, for S_1→I', I'→I, I→S_2 along κ_1,κ_2,κ_3.

**Lemma 11.** For (ε_p,ε_q)→0 the functions (ŵ^p,ŵ^q,e)↦Δ^ε(d,ŵ^p,ŵ^q,e) converge, together with their first derivatives, uniformly near (0,0,e_T(d)), to Δ(d,e).

*Proof.* Consider the outgoing separatrix along R_1 at p; the others are similar (incoming ones after time reversal). Let x>0 be the horizontal distance to p(α), κ the slope (y−y_{p(α)})/x. For x≥K_0ε_p, κ near the slope κ_1 of L_1, the field gives

  dκ/d ln x = 𝒜(κ)+a(κ,ε_p/x,x;ŵ^p,e), 𝒜(κ_1)=0, 𝒜'(κ_1)=−ν, ν=(Σl_j^p)/l_1^p>1,

with a smooth, a(κ,0,0;·)=0, and ∂a/∂ŵ^p=O(ε_p/x). At x=K_0ε_p the separatrix of the rescaled field has κ−κ_1 small (K_0 large, ŵ^p small) and bounded derivatives with respect to ŵ^p and e. The derivative v of κ with respect to a parameter satisfies dv/d ln x=(−ν+small)v+φ, where φ=O(ε_p/x) for the parameters ŵ^p, and φ=φ_0+O(ε_p/x), φ_0 the term for ε_p=0, for the parameters e. With 1<ν'<ν: the initial value contributes O((ε_p/x)^{ν'}), a term O(ε_p/x) of φ contributes O(∫(x'/x)^{ν'}(ε_p/x')d ln x')=O(ε_p/x). So at a fixed x=x_0>0, v=O(ε_p) for ŵ^p, and for e it differs by O(ε_p) from the derivative of the separatrix R_1 of the field with ε_p=0. In the same way κ itself converges. From x_0 to X=½ everything is smooth. ∎

(4) For ε_p,ε_q→0 the matrix of derivatives of (g^p,g^q,Δ^ε) with respect to (ŵ^p,ŵ^q,e) at (0,0,e_T(d)) tends to the block diagonal matrix with blocks ∂g^p/∂ŵ^p, ∂g^q/∂ŵ^q (Lemma 10), ∂Δ/∂e (Lemma 6, small d); indeed for ε_p=0 the gaps g^p depend only on Q̄_α and ŵ^p and vanish identically for ŵ^p=0, so ∂g^p/∂e→0 and ∂g^p/∂ŵ^q→0. The values at (0,0,e_T(d)) tend to 0. All this is uniform in a neighbourhood. Hence for all small ε_p,ε_q>0 there is a solution (ŵ^p,ŵ^q,e) of g^p=0,g^q=0,Δ^ε=0, tending to (0,0,e_T(d)), and it is nondegenerate. For it all nine arrows of 𝒢 are realised as in (X), the four discs Φ_f are the two triangles and the two regions between κ_1,κ_2 and between κ_2,κ_3, each with one antisaddle and without free separatrices. So α∈𝐓' is of type X, and α→α_T(d) for ε_p,ε_q→0.

(5) Let α_k∈𝐓', α_k→α_T(d), of type X. By Lemma 9 the rescaled fields at p and q converge to fields (3.1), on the chosen branches (the position of I=L_2∩L_3 and I'=L_1∩L_2 was determined in the proof of Proposition 2), so α_k has coordinates with ε_p,ε_q→0, ŵ^p,ŵ^q→0, and e→e_T(d) by continuity. By (4) the derivative of the nine gaps with respect to (ŵ^p,ŵ^q,e) is invertible at α_k for large k. Type X* follows by the mirror symmetry. ∎

By the mirror symmetry (section 1.1) it is enough in the next section to consider points of type X, for families with arbitrary l∈Λ (Λ is symmetric under the reversal).
## 4. The hidden pair of polycycles near 𝐓'

In this section α'∈𝐓' is a fixed point of type X, close to α_T(d), d small, as in Propositions 2, 3; so the exponents satisfy (3.4), Sk(α') satisfies (Sk1)–(Sk3), the six free separatrices leave U_0 for α near α', and the nine gaps b_{vw} are independent at α'.

*Corners.* The separatrices alternate (incoming/outgoing) around each saddle. Their cyclic orders are
 S_1: from I, to M, free (in), to I';  S_2: from I, to I', from M', free (out);  M: from S_1, to I, free (in), free (out);  M': from I', to S_2, free (in), free (out);
 I: from I', to S_1, from M, to S_2;  I': from S_2, to I, from S_1, to M'.
The corners at I are, in this order: f_12 (from I', to S_1), f_1 (to S_1, from M), outer (from M, to S_2), f_23 (to S_2, from I'). At I': f_23 (from S_2, to I), f_12 (to I, from S_1), outer (from S_1, to M'), f_2 (to M', from S_2).

*Dulac maps.* For a saddle v and a corner between an incoming and an outgoing separatrix, let D_v(x;α) be the distance to the outgoing separatrix of the exit point of the orbit entering at distance x from the incoming one. By [IKS, Lemma "lem:corr-map"], uniformly in α and with λ=λ(v,α):

  D_v(x)=Θ(x^λ), ∂_xD_v(x)=Θ(x^{λ−1}), ∂_αD_v(x)=O(x^λ|ln x|)   (4.1)

(Θ: between two positive constants times). The same holds for the inverse maps, with λ^{−1}.

### 4.1 Definition of Σ
**Definition.** Σ is the set of α∈𝒜 with the following properties.
(S0) u_α has four different singular points s_1,s_2,m,m' of index −1 and connections E: s_2→s_1, E_1: s_1→m, E_2: m→s_2, E_3: s_1→m', E_4: m'→s_2. Let γ=E∪E_1∪E_2 and γ'=E∪E_3∪E_4 (with the vertices).
(S1) int γ contains exactly one singular point i of index −1, and int γ' exactly one, i'.
(S2) One of the two outgoing separatrices of i has the ω-limit set γ. The ω-limit set of the other one is an antisaddle or a closed orbit that does not surround i.
(S3) One of the two incoming separatrices of i' has the α-limit set γ'. The α-limit set of the other one is an antisaddle or a closed orbit that does not surround i'.

For α∈Σ with hyperbolic s_1,s_2,m,m' let λ(γ), λ(γ') be the products of the exponents of the vertices, and φ(α):=ln λ(γ)/|ln λ(γ')|.

**Proposition 4.** Let α∈Σ be sufficiently close to α'. Then s_1=S_1, s_2=S_2, m=M, m'=M', i=I, i'=I'. In particular λ(γ)>1>λ(γ') and φ(α)=(a_{S_1}+a_{S_2}+a_M)/|a_{S_1}+a_{S_2}+a_{M'}|, evaluated at α.

*Proof.* By Lemma 7 all connections between saddles are in a thin neighbourhood 𝒲 of Sk(α') and follow directed walks in 𝒢. Let Γ be a polycycle of u_α (a Jordan curve formed by such connections), n_a≥0 the number of its passages along the arrow a, and o_f=±1 the orientation of Γ_f. If a belongs to the triangle f only, N_f can be joined to infinity crossing 𝒲 only at a, so the winding number of Γ around N_f is o_fν_f with ν_f:=n_a≥0. Two triangles with a common arrow have opposite orientations, so o_{f_1}=o_{f_23}=−o_{f_12}=−o_{f_2}, and for the common arrow a of f,f' n_a=ν_f+ν_{f'}. As Γ is a Jordan curve, all nonzero winding numbers are equal to 1 or all to −1. So ν_f∈{0,1}, and {f: ν_f=1} is contained in {f_1,f_23} or in {f_12,f_2}.

By (S1) and the index formula of 3.3 int γ contains at least two antisaddles. So {f:ν_f=1} is {f_1,f_23} or {f_12,f_2} for Γ=γ; the same for γ'.

Suppose that it is {f_1,f_23} for Γ. Then Γ passes once along each of the arrows of f_1 and f_23, and not along the other three. So it follows the closed walk

  I→S_1→M→I→S_2→I'→I.   (4.2)

None of S_1,M,S_2,I' is inside Γ: near such a vertex v, Γ passes exactly once, either through v or in the corner of f∈{f_1,f_23} at v; in the second case an arc from v through this corner to N_f crosses Γ once, so the winding number around v is 0. M' is not inside either, since Γ does not pass near M', which is on the boundary of the unbounded component. So the only saddle that can be inside Γ is I. In the same way, if the set is {f_12,f_2}, Γ follows

  I'→I→S_1→I'→M'→S_2→I',   (4.3)

and only I' can be inside Γ.

γ and γ' cannot both follow (4.2): then i=i'=I is not on them, s_1 is one of S_1,M,S_2,I', and both curves leave s_1 near the same arrow, i.e. along the same separatrix, whereas E_1≠E_3. Similarly for (4.3). So one of them follows (4.2), the other (4.3); s_1,s_2 are on both, hence different from I and I', and so {s_1,s_2}={S_1,S_2}. The connection E: s_2→s_1 follows both walks; from S_1 to S_2 the walks are different (via M,I and via I',M'), from S_2 to S_1 they coincide: S_2→I'→I→S_1. So s_2=S_2, s_1=S_1. The rest of the curve following (4.2) is near S_1→M→I→S_2 and has one vertex, different from I: it is M. The rest of the other one is near S_1→I'→M'→S_2, with vertex M'.

Finally, by (3.4), the polycycle with vertices S_2,S_1,M' has λ<1, so its first return map from inside is ≥Ct^λ>t for small t, and no orbit inside has it as ω-limit set. So by (S2) γ is the one with vertices S_2,S_1,M. ∎

### 4.2 Points of Σ near α'
**Proposition 5.** There is δ_0>0, depending only on l, such that if |λ(v)−l_i/l_j|<δ_0 for the six exponents at α' and their limit values in (3.2) (with l in place of l^p,l^q), then α' is a limit of points of Σ.

*Proof.* (1) *Choice of the parameters.* E has to pass near I' in the corner f_23 and near I in the corner f_12; E_2 near I in the outer corner; E_3 near I' in the outer corner. Fix κ∈(0,1), e.g. κ=½, and for large η put

  x_1=e^{−η/l_1}, x_2=e^{−η/l_2}, y_1=e^{−κη/l_2}, z_1=e^{−κη/l_1}.

We look for α near α' (on a 9-dimensional slice through α' on which the gaps are coordinates) such that, on the sections across the arrows,
 S_2→I': the separatrix of S_2 is at distance x_1 from that of I', on the side of f_23;
 I'→I: the point at distance D_{I'}(x_1) from the separatrix of I' on the side of f_23 is at distance x_2 from the separatrix of I on the side of f_12;
 I→S_1: the point at distance D_I(x_2) from the separatrix of I on the side of f_12 is on the separatrix of S_1;
 S_1→M: the gap is 0;
 M→I: the separatrix of M is at distance y_1 from that of I on the outer side;
 I→S_2: the point at distance D_I(y_1) from the separatrix of I on the outer side is on the separatrix of S_2;
 S_1→I': the separatrix of S_1 is at distance z_1 from that of I' on the outer side;
 I'→M': the point at distance D_{I'}(z_1) from the separatrix of I' on the outer side is on the separatrix of M';
 M'→S_2: the gap is 0.
(D_I, D_{I'} denote the Dulac maps of the respective corners.) These conditions prescribe the nine gaps as continuous functions of α, which tend to 0 uniformly for η→∞. By Brouwer's fixed point theorem there is a solution α_η, and α_η→α'. For α_η we have (S0) with s_1=S_1,s_2=S_2,m=M,m'=M'; γ follows (4.2), γ' follows (4.3), I is inside γ (between E and E_2) and I' inside γ' (between E and E_3), and as int γ, int γ' contain two antisaddles, (S1) holds by the index formula.

(2) *Levels.* Associate to the arrows the numbers of the lines on which they lie for the limit triangles:
 1: S_1→M, S_1→I', S_2→I'; 2: M→I, I'→I, I'→M'; 3: I→S_1, I→S_2, M'→S_2.
At each vertex, a corner with incoming arrow on line i and outgoing arrow on line j has λ=(l_i/l_j)(1+θ), |θ|≤Cδ_0. For a point at distance t from a reference orbit on a section across an arrow on line i call l_i ln(1/t) its *level*. By (4.1), all O(1) being uniform in η:

(a) if the reference orbit is a separatrix ending in v and continued by the separatrix starting in v, a passage near v changes the level η_in to (1+θ)η_in+O(1);
(b) if the reference orbit passes v at distance x_0 from the incoming separatrix, of level η_0, and the orbit considered passes in the same corner on the side *away* from v, the distance t becomes T=D_v(x_0+t)−D_v(x_0); T=Θ(x_0^{λ−1}t) for t≤x_0, T=Θ(t^λ) for t≥x_0; so
  η_out=(l_j/l_i)(η_in−η_0)+(1+θ)η_0+O(1) if η_in≥η_0, η_out=(1+θ)η_in+O(1) if η_in≤η_0;
(c) if it passes in the same corner *between* the reference orbit and v, i.e. 0<t<x_0, then T=D_v(x_0)−D_v(x_0−t), T=Θ(x_0^{λ−1}t) for t≤x_0/2 and Θ(x_0^λ) for t≥x_0/2; so η_out=(l_j/l_i)(η_in−η_0)+(1+θ)η_0+O(1), and η_in≥η_0.

(3) *The return map inside γ.* Let t>0 be the distance from E on the section S_2→I', measured into int γ, i.e. away from I'; let η_a be its level (line 1). Passing I' (reference E, case (b) with η_0=η), then I (case (c), η_0=η; the orbit stays near E iff it passes between E and I, i.e. its level η_b on I'→I is >η), then S_1 and M (case (a)), I in the outer corner between E_2 and I (case (c), η_0=κη, possible iff the level η_d is >κη), S_2 (case (a)), we get back to the section with the level η_g. Write 𝓔 for terms bounded by C(δ_0η_a+δ_0η+1). If the orbit passes between E and I, then η_a≥η−𝓔 (otherwise η_b≤(1+θ)η_a+O(1)<η), and

  η_b≥η+(l_2/l_1)(η_a−η)−𝓔, η_c≥η+(l_3/l_1)(η_a−η)−𝓔 (after I), η_d≥η+(l_3/l_1)(η_a−η)−𝓔 (after S_1,M),

so η_d>κη, and after I and S_2

  η_g ≥ κη+(l_3/l_2)[(1−κ)η+(l_3/l_1)(η_a−η)]−𝓔,
  η_g−η_a ≥ (1−κ)(l_3/l_2−1)η+(l_3²/(l_1l_2)−1)(η_a−η)−𝓔.   (4.4)

Both coefficients are positive because l∈Λ. Hence for small δ_0 (depending on l) and large η, η_g−η_a≥c_0η>0 for all t in the domain t∈(0,t_max) of the return map, t_max being given by the incoming separatrix of I. So the return map is defined on (0,t_max) and satisfies R(t)<t; all orbits entering this region tend to γ.

*Separatrices of I.* The outgoing separatrix w of I along I→S_1 has on this section the distance D_I(x_2) from E, i.e. level η+𝓔; after S_1 and M it has level η+𝓔>κη, so it passes I in the outer corner between E_2 and I, and after I and S_2 its level is ≥η+(1−κ)(l_3/l_2−1)η−𝓔 on S_2→I'. Then η_b>η, so it is in the domain of R, and ω(w)=γ. The other outgoing separatrix w_2, along I→S_2, has distance D_I(y_1) from E_2, level κη+𝓔; after S_2 it has level κη+𝓔<η, after I' level κη+𝓔<η (case (b), second line). So on the section I'→I it arrives at a distance from E larger than x_2, i.e. on the side of f_23 of the incoming separatrix of I. The arc of w_2 from I to this point, the segment of the section up to the incoming separatrix of I, and the arc of the latter to I form a closed curve bounding a disc ℛ close to Φ_{f_23}, containing N_{f_23} and no other singular point. The orbits cross the segment into ℛ; so ℛ is positively invariant, w_2 stays in ℛ, and since w, w_2 are not homoclinic, ω(w_2) is N_{f_23} or a closed orbit in ℛ, which does not surround I. So (S2) holds.

(4) *(S3) by time reversal.* The bijection I↔I', S_1↔S_2, M↔M' maps 𝒢 to 𝒢 with all arrows reversed. It exchanges the lines 1 and 3, the walks (4.2) and (4.3), and the corners f_1↔f_2, f_12↔f_23, outer↔outer. After time reversal the exponents are λ^{−1}, i.e. again (l_i/l_j)(1+θ) with the new incoming line i and outgoing line j. In reversed time E passes first I at the level η+𝓔 (distance D_I(x_2) on I→S_1, line 3), then I' at the level η+𝓔 (distance D_{I'}(x_1) on I'→I, line 2), and E_3 passes I' at the level κη+𝓔 (distance D_{I'}(z_1) on I'→M', line 2). So all estimates of (3) hold with l_1 and l_3 exchanged, up to terms 𝓔; the coefficients (1−κ)(l_1/l_2−1) and l_1²/(l_2l_3)−1 are positive as l∈Λ. ∎

### 4.3 Sparkling connections near a point of Σ
Let 𝐃 be the set of α∈𝒜 such that u_α has four different points s_1,s_2,m,m' of index −1 with connections s_1→m→s_2, s_1→m'→s_2. Let 𝐁⊂𝐃 (𝐁'⊂𝐃) be the subset for which there is in addition a connection from a further point of index −1 to s_1 (from s_2 to a further point of index −1), "further" meaning different from s_1,s_2,m,m'. Let 𝐂⊂𝐃 be the subset for which there is a connection s_2→s_1.

**Proposition 6.** Let α_0∈Σ be sufficiently close to α'. There are arbitrarily small neighbourhoods 𝒩_0 of α_0 with the following properties.
(i) 𝐃∩𝒩_0 is a smooth submanifold of codimension 4 with coordinates (β,ε)∈R^7×R, |β|<r_1, |ε|<r, α_0=(0,0); and 𝐂∩𝒩_0={ε=0}.
(ii) There are continuous functions r>ε_1(β)>ε_2(β)>…>0 and r>ε'_1(β)>ε'_2(β)>…>0, tending to 0 uniformly in β, such that 𝐁∩𝒩_0=∪_n{ε=ε_n(β)}, 𝐁'∩𝒩_0=∪_n{ε=ε'_n(β)}.
(iii) For α=(β,ε), ε>0, let ν(α)=#{n: ε_n(β)>ε}, ν'(α)=#{n: ε'_n(β)>ε}. Then ν(α)→∞ and ν'(α)/ν(α)→φ(α_0) for α→α_0, α∈𝐃, ε(α)>0.

*Proof.* In this proof *connection* means a connection between two of the six points of index −1. By Proposition 4 we have the notation S_1,S_2,M,M',I,I', γ (attracting), γ' (repelling). Let w (w_2) be the outgoing separatrix of I with ω(w)=γ (the other one), and w' (w'_2) the incoming separatrix of I' with α(w')=γ' (the other one).

(1) *Which connections are possible for α near α_0.*
(F1) γ is attracting from inside; so there is a closed curve 𝒦⊂int γ near γ, transversal to u_{α_0}, crossed outwards (towards γ), with I inside. It persists for α near α_0. Inside 𝒦 the only saddle is I, and orbits cannot enter int 𝒦 from outside. So a connection ending in I starts in I.
(F2) At α_0 w_2 tends to an antisaddle N or to a closed orbit not surrounding I. In both cases w_2 enters a closed disc ℛ_0⊂int 𝒦 not containing I, positively invariant, such that this persists for α near α_0: in the case of a closed orbit ζ, w_2 spirals to ζ from outside, and ℛ_0 is bounded by an arc of w_2 between two consecutive intersections with a transversal segment and by the piece of the segment between them; similarly if N is a focus or has purely imaginary eigenvalues; if N is a node, ℛ_0 is a small disc with transversal boundary. So for α near α_0 a connection from I to another saddle can only be w.
(F3) By time reversal: a connection starting in I' ends in I'; a connection from another saddle to I' can only be w'.
(F4) The six free separatrices leave U_0. So for connections there remain: outgoing separatrices of S_1: two; of S_2,M,M': one each; incoming ones of S_2: two; of S_1,M,M': one each.

Let α∈𝐃 be near α_0. s_1 has connections to two different points other than s_1. By (F2)–(F4) s_1=S_1. s_2 has connections from two different points other than s_2, so s_2=S_2 by (F1),(F3),(F4). m and m' receive a connection from S_1, so they are not I; they have a connection to S_2, so they are not I'. Hence {m,m'}={M,M'}.

Consider small sections across E_1,…,E_4 and E at α_0, and let g_1,…,g_4,ε be the gaps between the corresponding separatrices of the end points (outgoing separatrix of the initial point minus incoming separatrix of the final point). We claim: for α∈𝐃 near α_0, g_1=g_2=g_3=g_4=0. Suppose g_1≠0. If the outgoing separatrix u of S_1 passes M on the side of int γ, then on the section the incoming separatrix of M lies on the outer side of u; followed backwards it passes S_1 in the corner (to M, free (in)), so it leaves U_0 with the free incoming separatrix of S_1, and M has no incoming connection: impossible. If u passes M on the outer side, in the corner (from S_1, free (out)), it leaves U_0, and S_1 has only one outgoing connection left: impossible. The same argument applies to E_3 (corners (free (in), to I') at S_1 and (from I', free (out)) at M'). Suppose g_2≠0. If the outgoing separatrix of M passes S_2 on the outer side (corner (free (out), from I)), it leaves U_0, and M has no outgoing connection: impossible. If it passes on the inner side, the incoming separatrix of S_2 followed backwards passes M in the corner (to I, free (in)) and leaves U_0, so S_2 has only one incoming connection: impossible. Similarly for E_4 (corners (from M', free (out)) at S_2, (to S_2, free (in)) at M'). This proves the claim; conversely g_1=…=g_4=0 implies α∈𝐃.

*The differentials of g_1,g_2,g_3,g_4,ε at α_0 are independent if α_0 is close to α'.* The connections E,E_2,E_3 at α_0 pass near I', I. Up to nonvanishing factors, measuring the gap of E on the section I'→I, that of E_2 on I→S_2 and that of E_3 on I'→M', we have, with signs ± and the distances x_1,x_2',y_1,z_1 at which they pass (all tending to 0 for α_0→α'),
  g_1=b_{S_1M}, g_4=b_{M'S_2}, ε=b_{I'I}±D_{I'}(|b_{S_2I'}|;α)±D_I^{−1}(|b_{IS_1}|;α), g_2=b_{IS_2}±D_I(|b_{MI}|;α), g_3=b_{I'M'}±D_{I'}(|b_{S_1I'}|;α).
By (4.1) the derivatives of the D-terms with respect to the five variables b_{S_1M}, b_{M'S_2}, b_{I'I}, b_{IS_2}, b_{I'M'} tend to 0 for α_0→α' (these variables do not occur in the arguments of the respective D, only as parameters). So the matrix of derivatives of (g_1,g_4,ε,g_2,g_3) with respect to them tends to the unit matrix.

So 𝐃 is near α_0 a submanifold of codimension 4, on which ε is a coordinate. Choose the section τ across E with coordinate t, t=0 on the outgoing separatrix of S_2, t>0 on the side of int γ, and normalise ε to be the coordinate t of the incoming separatrix of S_1 (this may change the sign and size of ε by a nonvanishing factor). Take 𝒩_0 such that 𝐃∩𝒩_0 is a box in coordinates (β,ε).

(2) *Return maps on 𝐃.* Let α∈𝐃∩𝒩_0. An orbit through t>ε (t small) passes S_1 on the side of M and, since E_1,E_2 are connections, comes back to τ at the point D(t−ε;α)>0, where D is the composition of the Dulac maps of S_1,M,S_2 and of regular maps (including the passage at a positive distance from I). So

  D(s)=Θ(s^λ), ∂_sD=Θ(s^{λ−1}), ∂_αD=O(s^λ|ln s|), λ=λ(S_1)λ(S_2)λ(M)>1.   (4.5)

An orbit through t<ε passes S_1 on the side of M' and comes back at a point t<0. If ε<0, then the orbit of the outgoing separatrix of S_2 (t=0>ε) has on τ only points t≥0>ε, as long as it stays near γ, and it does stay there or near the attractor between γ and 𝒦; if ε>0, it (t=0<ε) comes back with t<0, again and again, or leaves the neighbourhood of γ' inwards through the curve corresponding to 𝒦 by time reversal, which it cannot recross. In both cases it does not meet the incoming separatrix of S_1 (t=ε). So 𝐂∩𝒩_0={ε=0}, and (i) is proved.

(3) *𝐁.* By (1) a further point with a connection to S_1 is I, and the connection is w. For α near α_0 the separatrix w crosses 𝒦 and then τ. Choose t_0>0 so small that D(s)≤s/2, ∂_sD(s)≤1/16, |∂_αD|≤1/16 for 0<s≤t_0, and let x_0(α)∈(0,t_0) be one of the first intersections of w with τ. Define x_{j+1}=D(x_j−ε;α) as long as x_j>ε. We have |∂_εx_{j+1}|≤(1/16)(|∂_εx_j|+1)+1/16; so, replacing x_0 by a later intersection x_k, k fixed, and 𝒩_0 by a smaller neighbourhood, we may assume |∂_εx_j|≤1/4 for all j≥0. If x_j<ε, then w passes S_1 on the other side and has afterwards only intersections t<0 with τ near E. So α∈𝐁 iff x_n(α)=ε for some n (n≥1 if 𝒩_0 is small); for ε≤0 this does not happen, as x_n>0.
Fix β. On the set J_n of ε∈(0,r) with x_j>ε for all j<n the function x_n−ε is defined, and its derivative is ≤−3/4. J_1=(0,r) for small r. If x_n−ε has a zero ε^{(n)} in J_n, it is unique and J_{n+1}=(0,ε^{(n)}); otherwise J_{n+1}=J_n. Near ε=0 x_n−ε>0. If ε^{(n)} exists, then for ε→ε^{(n)} x_{n+1}=D(x_n−ε)→0, so x_{n+1}−ε has a zero in J_{n+1}. As x_{j+1}≤x_j/2, the zeros exist from some n on, and they tend to 0. By the implicit function theorem they are continuous in β. Now replace r by a value which is between two consecutive zeros for β=0, and then decrease r_1; then the zeros with ε<r are graphs over the whole ball |β|<r_1 (the first one, and with it all the following ones, exists for all these β). Numbering them gives (ii) for 𝐁; in the same way for 𝐁' below (r can be chosen for both).

(4) *Asymptotics.* Let α=(β,ε), ε>0 and let n be the number with x_j>ε for j≤n, x_{n+1}≤ε. Then n−ν(α) is bounded. For j≤n−1 x_j−ε≥x_j−x_{j+1}≥x_j/2, so ln(1/x_{j+1})=λ ln(1/x_j)+O(1), and if t_0 is small, ln(1/x_n)=λ^nΘ(1). From ε<x_n we get ln(1/ε)≥cλ^n. If x_n≥2ε, then ε≥x_{n+1}=D(x_n−ε)≥cx_n^λ; so in any case ln(1/ε)≤Cλ^{n+1}. Hence

  ln ln(1/ε)=ν(α)·ln λ(α)+O(1), λ(α)=λ(γ)(α)→λ(γ)(α_0).   (4.6)

(5) *𝐁'.* Reverse time. γ' is attracting from inside for the reversed flow (λ(γ')^{−1}>1), the coordinate y=ε−t on τ is positive on the side of int γ', the incoming separatrix of S_1 is at y=0, and the outgoing one of S_2 at y=ε. So the situation is the same, with the same sign of ε, I' instead of I and w' instead of w; the result is (ii) for 𝐁' and

  ln ln(1/ε)=ν'(α)·|ln λ(γ')(α)|+O(1).   (4.7)

(4.6),(4.7) give (iii). ∎

## 5. Proof of part (iii) of the Theorem

Let V,Ṽ∈𝔉 be moderately equivalent, in the form (1.2); objects belonging to Ṽ carry a tilde. By (E3) there are discs D={N≤N_1}⊂U∩U_0 and D̃⊂Ũ_0 around O, Õ such that for small α: H_α(D)⊂Ũ_0, H_α^{−1}(D̃)⊂U_0 (defined there), K_α⊂int D, K̃_{h(α)}⊂int D̃. By Lemma 2 all singular points, connections, polycycles, closed orbits of u_α in U_0 are in K_α, and H_α maps them to objects of the same kind of ũ_{h(α)} in Ũ_0; conversely H_α^{−1} maps those of ũ_{h(α)} to those of u_α. H_α also preserves the number and type of sectors of singular points, their index (see 1.5), the ω- and α-limit sets, and the interiors of Jordan curves in D. The sets 𝐓,𝐓',Σ,𝐃,𝐁,𝐁',𝐂 are defined in these terms. Therefore, near α=0,

  h(𝐓)=𝐓̃, h(𝐓')=𝐓̃', h(Σ)=Σ̃, h(𝐃)=𝐃̃, h(𝐁)=𝐁̃, h(𝐁')=𝐁̃', h(𝐂)=𝐂̃.   (5.1)

**Lemma 12.** Let α'∈𝐓' be close to α_T(d) (d small) and α_0∈Σ sufficiently close to α', so that Propositions 2–6 apply to α',α_0 and to h(α'),h(α_0). Then φ̃(h(α_0))=φ(α_0).

*Proof.* Let α̃_0=h(α_0). (If α' or h(α') is of type X*, we use the mirror images of the propositions.) Choose a box 𝒩̃ for α̃_0 as in Proposition 6, and a box 𝒩 for α_0 with h(𝐃∩𝒩)⊂𝐃̃∩𝒩̃. Let 𝒩^+=𝐃∩𝒩∩{ε>0}, similarly 𝒩̃^+. 𝒩^+ is connected and does not meet 𝐂; so ε̃∘h has constant sign on it, and since 𝐁∩𝒩^+≠∅ and 𝐁̃∩𝒩̃⊂{ε̃>0}, h(𝒩^+)⊂𝒩̃^+. Fix α_*∈𝒩^+. Every α∈𝒩^+ can be joined to α_* in 𝒩^+ by a path that meets 𝐁 at most |ν(α)−ν(α_*)|+2 times (the hypersurfaces ε=ε_n(β) are disjoint graphs). Its image in 𝒩̃^+ meets 𝐁̃ equally often, and ν̃ changes by at most 1 (counting a point of 𝐁̃ itself) at each meeting; so ν̃(h(α))≤ν(α)+C. Applying this to h^{−1} and a box 𝒩̃_1⊂𝒩̃ for α̃_0 with h^{−1}(𝐃̃∩𝒩̃_1)⊂𝐃∩𝒩 we get ν(α)≤ν̃(h(α))+C for α∈𝒩^+ close to α_0 (replacing a box by a smaller one changes the counting function near α̃_0 by a bounded amount). So ν̃∘h−ν is bounded near α_0, likewise ν̃'∘h−ν', and since ν,ν'→∞, Proposition 6 (iii) gives φ(α_0)=limν'/ν=limν̃'∘h/ν̃∘h=φ̃(α̃_0). ∎

*End of the proof.* For small d let α_T(d)∈𝐓 be the point of Proposition 1. By (5.1) and Proposition 1 h(α_T(d))=α̃_T(d̃) with d̃=d̃(d)→0 for d→0. By Proposition 3 there are α_j∈𝐓' of type X with α_j→α_T(d), j→∞. Then h(α_j)∈𝐓̃', h(α_j)→α̃_T(d̃), and after passing to a subsequence all h(α_j) are of type X, or all of type X*. By Proposition 5 (for small d and large j its hypothesis holds) there are α_{jk}∈Σ, α_{jk}→α_j for k→∞; then h(α_{jk})∈Σ̃ converges to h(α_j), and by Lemma 12 φ(α_{jk})=φ̃(h(α_{jk})). By Proposition 4 and continuity of the exponents, for k→∞ the left side tends to (a_{S_1}+a_{S_2}+a_M)/|a_{S_1}+a_{S_2}+a_{M'}| at α_j, and the right side to the same expression for ũ at h(α_j). Now let j→∞ and then d→0. By (3.2) the left side tends to A_1/A_2, and the right side to Ã_1/Ã_2 in the case of type X and to Ã_2/Ã_1 in the case of type X* (for a sequence d→0 one of the cases occurs infinitely often). So A_1/A_2∈{Ã_1/Ã_2, Ã_2/Ã_1}, i.e. m(V)=m(Ṽ). ∎

## References
[GI] N. Goncharuk, Yu. Ilyashenko, *Large bifurcation supports*, arXiv:1804.04596v3, https://arxiv.org/abs/1804.04596 (definition of moderate equivalence in neighbourhoods of closed sets).
[IKS] Yu. Ilyashenko, Yu. Kudryashov, I. Schurov, *Global bifurcations in the two-sphere: a new perspective*, arXiv:1506.06797v2, https://arxiv.org/abs/1506.06797; Invent. Math. 213 (2018), 461–506 (the question; Lemma lem:corr-map; the mechanism of the common broken edge).
Standard facts used without a source that was opened: Malgrange's preparation theorem, Poincaré–Bendixson theorem, the index formula 1+(e−h)/2 of Bendixson and its version for polycycles, monotonicity of successive intersections of an orbit with a transversal, Hadamard's lemma, Brouwer's theorem.
