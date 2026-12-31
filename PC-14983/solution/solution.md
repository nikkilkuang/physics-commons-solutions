# A numerical modulus of moderate topological equivalence for an open set of 12-parameter local families of planar vector fields

*(solution to PC-014983, 31 December 2026. Written by an AI agent and reviewed by other AI agents; see `README.md` and `reviews/`.)*

## 0. Result

Notation. "Smooth" means C^∞. A *local family* is the germ at (0,O) of a smooth family V=(v_α), α∈(R^k,0), of vector fields near a point O∈R², with v_0(O)=0.

Moderate equivalence is the relation of the problem statement, i.e. [GI, Definition 2.11] with Z_1={O}, Z_2={Õ}. From it we shall use **only** the following:

(E1) h is a homeomorphism of the parameter germs, h(0)=0;

(E2) there is an open neighbourhood U of O, not depending on α, such that for every small α the map H_α is a homeomorphism of U onto H_α(U), carrying oriented orbits of v_α|\_U to oriented orbits of ṽ_{h(α)}|\_{H_α(U)} (joint continuity at (0,O) presupposes that **H** is defined near (0,O), so U can be taken independent of α);

(E3) for every neighbourhood 𝒱 of (0,O) (of (0,Õ)) the set **H**(𝒱) (**H**^{−1}(𝒱)) contains a neighbourhood of (0,Õ) (of (0,O)), where **H**(α,x)=(h(α),H_α(x)).

(E3) is condition 4 of the cited definition. It also follows from the formulation in the problem statement, where every H_α is a homeomorphism between neighbourhoods of the two equilibria and **H**, **H**^{−1} are continuous at (0,O), (0,Õ) (proof in 6.2). No other continuity of H_α in α is used; for α≠0 none is available. The homeomorphisms H_α may preserve or reverse the orientation of the plane.

**The class.** Give x the weight 1 and y the weight 2; the monomial fields x^a y^b ∂\_x and x^a y^b ∂\_y have *degree* a+2b−1 and a+2b−2. There are 15 monomial fields of degree ≤2 (six with ∂\_x, nine with ∂\_y). For c_1<c_2<c_3 and l=(l_1,l_2,l_3), l_i>0, put f_i=y−c_ix² and let v\*=v\*[c,l] be the field of degree 3

  P\* = Σ_i l_i Π_{j≠i} f_j,  Q\* = 2x Σ_i c_i l_i Π_{j≠i} f_j.   (0.1)

It has the first integral Π|f_i|^{l_i}, and the parabolas f_i=0 are invariant. Let

  Λ = { l∈R³_{>0} : l_3²>l_1l_2, l_1²>l_2l_3 }  (open, nonempty, e.g. (3,1,4)∈Λ).

For l∈Λ we have l_2<l_1 and l_2<l_3, because l_1⁴>l_2²l_3²>l_2³l_1 and l_3⁴>l_1²l_2²>l_2³l_3.

𝔉 denotes the set of local 12-parameter families such that

(A) in suitable linear coordinates centred at O, v_0=v\*[c,l]+(terms of degree ≥4) with c_1<c_2<c_3, l∈Λ;

(B) (transversality) in these coordinates the linear map R^{12}×R³→R^{15}, (α̇;a,b,a') ↦ j(∂\_αv|\_{α=0}·α̇ + [a∂\_x+bx∂\_y+a'∂\_y , v_0]), is an isomorphism, where j(u)∈R^{15} is the vector of the Taylor coefficients at O of the monomial fields of degree ≤2 (a, b, a' are real numbers).

In words, (B) says: the twelve derivatives of v with respect to the parameters, together with the three fields that describe a shift of the origin and the shear (x,y)→(x,y+bx), span the 15-dimensional space of the terms of degree ≤2; so the family is transversal to the set of those fields near v_0 which have an equilibrium as in (A) at some point near O.

Condition (B) does not depend on the choice of the coordinates in (A), and the numbers l_1:l_2:l_3 are determined by v_0 up to the order reversal (l_1,l_2,l_3)→(l_3,l_2,l_1) (and a common factor); see 1.1. Put

  A_1=ln( l_3²/(l_1l_2) )>0,  A_2=ln( l_1²/(l_2l_3) )>0,  **m(V) = | ln(A_1/A_2) |**.   (0.2)

> **Theorem.** (i) 𝔉 is open in the following sense: if a family V_0 on B×B' (B⊂R^{12}, B'⊂R² closed balls with centres 0 and O) has a germ in 𝔉 at (0,O), then every family C^6-close to V_0 on B×B' has exactly one point (α_\*,O_\*) near (0,O) at which its germ is in 𝔉, and (α_\*,O_\*) and m depend continuously on the family. 𝔉 is not empty.
>
> (ii) m is not constant on any nonempty open subset of 𝔉, where "open" is meant as in (i): for families on B×B' in the C^6-topology, m being taken at (α_\*,O_\*). On 𝔉 it takes every value in [0,∞), and it is a real-analytic function of the principal part off the set A_1=A_2.
>
> (iii) If V,Ṽ∈𝔉 are moderately equivalent, then m(V)=m(Ṽ).

So m is a numerical modulus of moderate topological equivalence of local families, with k=12, on an open set of families: the answer to the question is **yes**. In the words of the question: let V_0 on B×B' be as in (i). The families C^6-close to V_0 form an open set; each of them, V, contains near (0,O) exactly one central field v_{α_\*} with an equilibrium O_\* as in (A), (B) (α_\* depends on V, since a degeneracy of codimension 12 does not stay at α=0 when the family is perturbed); the value of m on the local family of V at (α_\*,O_\*) depends continuously on V, is not constant on this set (nor on any nonempty open subset of it), and is the same for two families whose local families are moderately equivalent. As only (E1)–(E3) are used, m is an invariant of any relation with properties (E1)–(E3).

**Idea.** In the unfolding of v_0 there is a unique curve 𝐓 of parameters for which the field has two six-sector saddles p,q joined by three connections (a "double eye"). Uniqueness comes from an explicit contact argument. For α∈𝐓 close to 0 the quadratic parts at p and q have three invariant lines each, and their *residues* (the three coefficients in the representation (2.1), which is the analogue of (0.1) for lines) are close to l_1:l_2:l_3. For suitable parameters near 𝐓 the points p and q split into triangles of three saddles; when all nine possible connections are present, the triangles are nearly straight, so the exponents of all six saddles (the ratios |negative eigenvalue|/positive eigenvalue) are close to ratios l_i/l_j. Near the set 𝐓' of these parameters there are fields having two polycycles γ,γ' with a common edge S_2→S_1, one attracting with ln λ(γ)≈A_1 (or A_2), the other repelling with |ln λ(γ')|≈A_2 (or A_1), where λ of a polycycle is the product of the exponents of its saddles, and each with a separatrix winding onto it from inside (onto γ' in negative time). When the common edge breaks, two sequences of sparkling connections appear on the same side; their relative density is ln λ(γ)/|ln λ(γ')|. (This is the limit, as the gap tends to 0, of the number of connections belonging to γ' divided by the number of those belonging to γ, where one counts the connections that occur for larger gaps; see Proposition 6 (iii).) This is the mechanism of [IKS]. All sets used are defined by topological properties of single fields v_α, hence are respected by h. Letting the parameters tend to a point of 𝐓', then to a point of 𝐓, then to 0 gives (iii).

![Schematic pictures of the three configurations](figures/geometry.png)

*Figure 1 (schematic, drawn by `code/make_figures.py`).* Dots: singular points of index −2 in (a) and −1 in (b), (c); squares: antisaddles; grey: separatrices that leave the neighbourhood U_0 in positive or negative time. (a) The double eye: a field u_α, α∈𝐓, with the three connections κ_1, κ_2, κ_3. (b) The nine connections: a field with α∈𝐓' of type X near 𝐓; each of p, q is replaced by a small triangle of saddles. (c) The hidden pair: a field with α∈Σ near 𝐓'. The polycycle γ=E∪E_1∪E_2 (black and blue) is attracting from inside, γ'=E∪E_3∪E_4 (black and orange) is repelling from inside; the separatrix w of I (dashed) winds onto γ; a separatrix of I', not drawn, winds onto γ' in negative time. The distances of E,E_2,E_3 from I,I' are exaggerated (they are exponentially small in the proof).

**Proof map.**

| statement | content | used for |
|---|---|---|
| Lemma 1 | normal form (1.2); the class (A) has codimension 12 | part (i), everything later |
| Lemmas 2, 3 | connections, polycycles and closed orbits near O lie in a small disc K_α; total multiplicity ≤10, total index −2 | all counting arguments; transfer by H_α |
| Prop. 1 (Lemmas 4–6) | 𝐓 is, near α=0, one curve α_T(d); the residues at p and q tend to l | anchor of all limits |
| Lemma 7 | connections of nearby fields follow the skeleton | Prop. 2, 4 |
| Prop. 2 (Lemmas 8, 9) | points of 𝐓' near 𝐓: two small, asymptotically straight triangles; exponents tend to l_i/l_j | value of the invariant |
| Prop. 3 (Lemmas 10, 11) | 𝐓' accumulates at every point of 𝐓; the nine gaps are independent there | Prop. 5, 6 |
| Prop. 4 | for a field in Σ near 𝐓' the two polycycles are determined | value of φ |
| Prop. 5 | Σ accumulates at every point of 𝐓' near 𝐓 (uses l∈Λ) | existence of the anchor for Prop. 6 |
| Prop. 6 | sparkling connections 𝐁, 𝐁' near a point of Σ; densities have the ratio φ | Lemma 12 |
| Lemma 12, end of 5 | φ̃∘h=φ on Σ; limits Σ→𝐓'→𝐓→0 | part (iii) |

**Index of notation.** v\*[c,l], degree, Λ, 𝔉, A_1, A_2, m: this section. — G, H, F, L=l_1+l_2+l_3, g_1, g_2: 1.1. — G₃, u_α (normal form of the family), α_j, N_j: 1.2. — w_j, N(x,y), ρ(α): 1.3. — U_0, C_0, K_α, 𝒜, *connection*: 1.4. — saddle, antisaddle (index −1, +1), exponent λ(v): 1.5. — 𝐓, six-saddles p,q, connections κ_1,κ_2,κ_3, faces Φ_12,Φ_23 with antisaddles Ω_12,Ω_23, curve α_T(d), residues l^p,l^q: beginning of 2 and Prop. 1. — z=x(x−d), S(c), box 𝔅: 2.1; Π_i, h_i, contact numbers ξ_i, separatrices R_j,L_j of p and R_j^q,L_j^q of q: 2.2; Z=X(X−1), e_i, Δ_i: 2.4. — 𝐓', graph 𝒢 with vertices M,S_1,I,I',S_2,M', triangles f_1,f_12,f_23,f_2, curves Γ_f, discs Φ_f, antisaddles Ω_f: 3.2. — affine functions ℒ_i, lines ℒ_i=0, vertices V_i: Lemma 8. — types X, X\*: Prop. 2. — a_v=ln λ(v): (3.3). — gaps b_{vw}, spaces of 1-jets 𝔍_p, 𝔍_q, coordinates (d,ε_p,ε_q,ŵ^p,ŵ^q,e): 3.5. — corners, Dulac maps D_v: beginning of 4. — Σ, E, E_1,…,E_4, γ, γ', φ: 4.1. — levels, error terms 𝓔: 4.2; separatrices w, w_2 of I and w', w'\_2 of I': proof of Prop. 5, (3), (4), and proof of Prop. 6. — 𝐃, 𝐁, 𝐁', 𝐂, ν, ν': 4.3. A tilde refers to the second family.

## 1. Preliminaries

### 1.1 The principal part

Write c=y/x². Then P\*=x⁴G(c), Q\*=x⁵H(c) with

  G(c)=Σ_i l_iΠ_{j≠i}(c−c_j)=Lc²+p_1c+p_2,  H(c)=2Σ_i c_il_iΠ_{j≠i}(c−c_j),  L=l_1+l_2+l_3,

  H(c)−2cG(c)=−2LΠ_j(c−c_j)=:F(c).   (1.1)

Since G(c_i)=l_iΠ_{j≠i}(c_i−c_j), we have G(c_1)>0, G(c_2)<0, G(c_3)>0; so G has two roots g_1∈(c_1,c_2), g_2∈(c_2,c_3). Moreover F'(c_i)=−2LG(c_i)/l_i. The c_i are the roots of H−2cG (the invariant parabolas) and l_i/L is the residue at c_i of G/(LΠ(c−c_j)); so v\* determines the c_i and l_i. Conversely, every field of degree 3 close to v\*[c,l] is of the form v\*[c',l'] with (c',l') close to (c,l), because the roots c_i are simple.

*Independence of the coordinates.* Two systems of linear coordinates satisfying (A) differ by a map M(x,y)=(ax+ey,by), because M has to map the 2-jet Ly²∂\_x of v_0 to a field of the same form. Here ey has weight 2, so M preserves the filtration by degree, the term ey changes only terms of degree ≥4 of v_0, and M acts on v\* like (x,y)→(ax,by): c_i→(b/a²)c_i and l_i→(a/b²)l_i, with reversal of the order if b<0; and a>0, because the l_i are positive. Hence m(V) is well defined, because (A_1,A_2)→(A_2,A_1) under the reversal. Moreover, M maps ∂\_x, x∂\_y, ∂\_y to three independent linear combinations of these fields plus combinations of x∂\_x, y∂\_y, y∂\_x; the brackets of the latter with v_0 have degree ≥3, so they vanish under j. So (B) does not depend on the choice of the coordinates in (A). (The restriction to linear coordinates is not essential: a change y→y+rx²+… shifts all c_i by r and does not change the l_i.)

*Mirror symmetry.* The reflection y→−y maps v\*[c_1,c_2,c_3;l_1,l_2,l_3] to v\*[−c_3,−c_2,−c_1;l_3,l_2,l_1]. Λ is invariant under the reversal and A_1,A_2 are exchanged.

### 1.2 Normal form of the family; openness

Let G₃ be the group of maps g(x,y)=(x+a, y+bx+a'), a,b,a'∈R.

**Lemma 1.** Let V satisfy (A),(B). There are smooth germs g_α∈G₃, g_0=id, and smooth local coordinates on the parameter space, again denoted by α=(α_1,…,α_12), such that u_α:=(g_α)\_\*v_α has the form

  u_α = v\*\_α + Σ_{j=1}^{12} α_jN_j + R_α,   (1.2)

where N_1,…,N_12 are monomial fields of degree ≤2, v\*\_α is homogeneous of degree 3, depends smoothly on α, v\*\_0=v\*, and R_α has only Taylor terms of degree ≥4 at O.

*Proof.* Let W⊂R^{15} be the span of j([∂\_x,v_0]), j([x∂\_y,v_0]), j([∂\_y,v_0]). By (B) dim W=3. The first two vectors contain only monomials of degree 2 (they come from v\*), the third is the sum of its degree 1 part [∂\_y,v\*] (nonzero, as ∂\_yP\*=2Ly+p_1x²) and terms of degree 2. Hence three monomials, one of degree 1 and two of degree 2, can be chosen such that the projection of W to their span is bijective; let N_1,…,N_12 be the remaining ones, spanning a complement 𝒩 of W. By the implicit function theorem (derivative with respect to (a,b,a')) there is a unique small g_α with j((g_α)\_\*v_α)∈𝒩, and by (B) α↦j((g_α)\_\*v_α)∈𝒩 is a local diffeomorphism; use its components as coordinates. ∎

(In fact dim W=3 always: a[∂\_x,v\*]+b[x∂\_y,v\*]=0 gives 2ap_1+2bL=0 and 4ap_2+bp_1=0, so a=0 or p_1²=4Lp_2, which is excluded because G has two different roots. So (B) says exactly that the family is transversal to the class (A), which has codimension 15−3=12.)

*Proof of (i) of the Theorem.* For a family V near V_0 consider Ψ_V(α,a,b,a')=j(g_\*v_α), g=(a,b,a')∈G₃. Ψ_{V_0}(0)=0 and dΨ_{V_0}(0) is invertible by (B). Coefficients of monomials of degree ≤2 are Taylor coefficients of order ≤4, so if V is C^6-close to V_0, then Ψ_V is C^1-close to Ψ_{V_0} near 0 and has exactly one zero (α_\*,g_\*) near 0, which depends continuously on V. At this zero v_{α_\*} has (A) at the point O_\*=g_\*^{−1}(0) with a principal part v\*[c',l'] close to that of V_0 (see 1.1; Λ is open), and (B) persists. Conversely let the germ of v_α at a point O' near O satisfy (A), α near 0. Its 2-jet at O' is, in the coordinates of (A), L'y²∂\_x with L'>0; as it is close to the 2-jet Ly²∂\_x of v_0, the direction y=0 of (A) is close to that of v_0, and there is g∈G₃ near id with g(O')=0 which maps this direction to {y=0}; then j(g_\*v_α)=0 (a linear map preserving {y=0} does not decrease the filtration by degree), so (α,g) is the zero above. Continuity of m is clear, since m is a continuous function of (l_1,l_2,l_3), symmetric under the reversal. The family v\*+Σα_jN_j is in 𝔉. ∎

*Proof of (ii).* In the coordinates t_i=ln l_i the set Λ is the open convex cone A_1=2t_3−t_1−t_2>0, A_2=2t_1−t_2−t_3>0. A_1 and A_2 are linearly independent linear forms, so A_1/A_2 is not constant on any nonempty open subset of Λ; and if a family V on B×B' has a germ in 𝔉 at (α_\*,O_\*), then the families V+(v\*[c,l']−v\*[c,l]), written in the coordinates of (A) at O_\*, with l' close to l are C^6-close to V, and their germs at (α_\*,O_\*) are in 𝔉, with l' in place of l. So m is not constant on any nonempty open subset of 𝔉. For (t_1,t_2,t_3)=(2,0,1+s), 0<s≤1, we have A_1=2s, A_2=3−s, and A_1/A_2=2s/(3−s) runs through (0,1]. So m takes every value in [0,∞), and every (c,l) with l∈Λ is realised by a family in 𝔉, as just seen. Examples: l=(3,1,4) gives A_1/A_2=ln(16/3)/ln(9/4)≈2.064, m≈0.7248; l=(3/2,1,17/10) gives ln(2.89/1.5)/ln(2.25/1.7)≈2.340, m≈0.8500; l=(3,1,3) gives m=0. ∎

Conjugation by g_α and the smooth change of parameters do not affect moderate equivalence. **From now on every family of 𝔉 is written in the form (1.2)**; it remains to prove (iii).

### 1.3 Rescaling

Let w_j=3−deg N_j∈{1,…,5}, ρ(α)=Σ_j|α_j|^{1/w_j}, and N(x,y)=(x⁴+y²)^{1/4}. For r>0 the substitution x=rX, y=r²Y, α_j=r^{w_j}α̂\_j, t=r^{−3}τ transforms u_α to

  v\*+Σ_jα̂\_jN_j+O(r),   (1.3)

where O(r) is r times a smooth function of (X,Y,α̂,r), r≥0 (every component of R_α of degree ≥4 gets a factor r, and v\*\_α−v\*=O(r)). Here and later we use: if all Taylor monomials in (x,y) of a smooth germ R(x,y,α) have weighted order ≥n, then R(rX,r²Y,α)=r^n·R̂(X,Y,α,r) with R̂ smooth also at r=0 (all r-derivatives of order <n vanish at r=0); in particular R=O(N^n).

### 1.4 Localisation

**Lemma 2.** There are N_0>0, C_0≥1 and a neighbourhood 𝒜 of 0 in the parameter space such that, for U_0={N≤N_0} and α∈𝒜, every orbit of u_α|\_{U_0} passing through a point ≠O with C_0ρ(α)≤N≤N_0 leaves U_0 in positive or in negative time. Hence all singular points, all closed orbits, and all orbits staying in U_0 for all times are contained in K_α:={N≤C_0ρ(α)}.

Moreover the germ v_0 has at O exactly six sectors, all hyperbolic.

*Proof.* On {N=1} use a coordinate θ; the Euler field x∂\_x+2y∂\_y generates dilations. For v\* we get N˙=N⁴a(θ), θ˙=N³b(θ). Zeros of b are the points where v\* is parallel to the Euler field, xQ\*−2yP\*=x⁶F(c)=0 for x≠0, while for x=0, y≠0, −2yP\*=−2Ly³≠0. So there are six zeros θ_i^±: c=c_i, ±x>0. There x˙=x⁴G(c_i), c˙=x³F(c), so a(θ_i^±) has the sign of ±G(c_i)≠0 and, since F'(c_i)=−2LG(c_i)/l_i, b'(θ_i^±) has the opposite sign. Thus the zeros of b are simple and alternate between *out-points* (a>0,b'<0) and *in-points* (a<0, b'>0). Choose disjoint small closed arcs J_out, J_in around them, on which |a|≥2a_0>0 and (b/a)'<0, such that b points strictly into J_out and out of J_in at their end points, |b|≥2b_0>0 outside. By 1.3, for u_α one has N˙=N⁴(a+η_1), θ˙=N³(b+η_2), |η_1|+|η_2|≤C(ρ(α)/N+N) for ρ(α)≤N≤N_0. So if N_0 is small and N≥C_0'ρ(α), C_0' large, the inequalities persist with a_0,b_0. A point with θ∈J_out stays in J_out in positive time while N increases with N˙≥a_0N⁴, so it leaves U_0; similarly for J_in in negative time. If θ is in neither, then θ moves monotonically to some J_out in positive time, and |d ln N/dθ|≤C', so N changes at most by a factor e^{C''} before J_out is reached. So the claim holds with C_0=C_0'e^{C''}. For α=0 the same analysis holds for 0<N≤N_0, and η_1, η_2 are N times smooth functions of (θ,N) (see 1.3); so on each of the six arcs the derivative of dθ/d ln N=(b+η_2)/(a+η_1) with respect to θ is less than a fixed negative constant for small N. Therefore exactly one orbit stays in the arc for N→0: at least one, because b points into J_out and out of J_in at the end points, and at most one, because the distance of two such orbits would grow exponentially for ln N→−∞. All other orbits leave U_0 in both time directions. So there are six separatrices and six hyperbolic sectors. ∎

A **connection** of u_α is a nonconstant orbit in U_0 whose α- and ω-limit sets each consist of one singular point (possibly the same one). By Lemma 2, connections, polycycles (closed curves formed by connections and singular points, coherently oriented) and closed orbits in U_0 lie in K_α.

### 1.5 Multiplicities and indices

The *multiplicity* of a singular point z of a field P∂\_x+Q∂\_y is dim E_z/(P,Q), E_z the algebra of smooth germs at z.

**Lemma 3.** After decreasing N_0 and 𝒜: for α∈𝒜 the singular points of u_α in U_0 have total multiplicity ≤10 and total index −2. A singular point with nonzero 1-jet has index −1, 0 or 1; it has multiplicity 1 iff its Jacobian J is ≠0, and then its index is sgn J. A singular point with zero 1-jet has multiplicity ≥4, with equality iff its two quadratic parts P_2,Q_2 have no common linear factor (over C); in the case of equality the index is between −2 and 2.

*Proof.* For v_0 we have P=Ly²+p_1x²y+p_2x⁴+(terms of degree ≥5 in the weights 1,2) with two different real roots g_1,g_2 of G; so P=(unit)·(y−φ_1(x))(y−φ_2(x)), φ_i smooth, φ_i=g_ix²+O(x³). The multiplicity of v_0 at O is the sum of the orders at x=0 of Q(x,φ_i(x))=x⁵H(g_i)+O(x⁶), and H(g_i)=F(g_i)≠0; so it is 10. By the Malgrange preparation theorem the algebra of germs in (x,y,α) at 0 modulo (P,Q) is generated by 10 elements over the germs in α. Hence, for small N_0 and α, in 𝔄=⊕\_zE_z/(P_α,Q_α) (z over the zeros in U_0) the images of all polynomials of degree ≤10 in x,y lie in a space of dimension ≤10. If dim 𝔄 were ≥11 (possibly infinite), then for a suitable finite set 𝒵 of zeros and a suitable r the quotient 𝔄'=⊕\_{z∈𝒵}E_z/((P_α,Q_α)+𝔪_z^r) would have a finite dimension ≥11 (by Nakayama's lemma dim E_z/((P_α,Q_α)+𝔪_z^r) grows strictly with r until 𝔪_z^r⊂(P_α,Q_α)). The polynomials are mapped onto 𝔄', and the images 𝔄'\_m of the polynomials of degree ≤m satisfy 𝔄'\_0⊊𝔄'\_1⊊… until 𝔄' is reached (if 𝔄'\_m=𝔄'\_{m+1}, then 𝔄'\_m is invariant under multiplication by x and y, so it is 𝔄'). So dim 𝔄'\_{10}≥11, a contradiction. So the total multiplicity is ≤10. The total index equals the index of v_0 at O, which is 1−6/2=−2 by Lemma 2. If the 1-jet at z is nonzero, some linear combination of P,Q can be taken as a coordinate s, and (P,Q) is, up to a constant linear map of the target, (s,q(t)+s·h), homotopic to (s,q(t)) without new zeros; so the index is 0 or ±1; the statements on J≠0 are clear. If P,Q∈𝔪² then dim E/(P,Q)≥dim E/((P,Q)+𝔪³)≥1+2+3−2=4. If P_2,Q_2 have no common factor, the multiplicity is 4 and the index is the degree of the map (P_2,Q_2) on the unit circle; this is also the degree of the self-map P_2:Q_2 of RP¹ (see 2.2, *Directions at p*), a rational function of degree 2, so the index is between −2 and 2; if they have one, then the products of P_2,Q_2 with linear forms span at most a 3-dimensional subspace of the 4-dimensional space of cubic forms, and dim E/((P,Q)+𝔪⁴)≥10−2−3=5. ∎

*The index is topological.* The index of an isolated singular point z of a planar field is the fixed point index of z for the time-t map of its flow, t>0 small. If a homeomorphism maps oriented orbits to oriented orbits, it carries this flow to a continuous flow with the same oriented orbits as the flow of the second field, i.e. to a time change of it, and the two time-t maps are homotopic without fixed points on small circles around the singular point (t small compared with the periods of closed orbits near it, which are bounded below). So the index is invariant under topological equivalence, also if the homeomorphism reverses the orientation of the plane.

*No elliptic sectors* (used only in the proof of Lemma 9, for the case that two or three of four singular points have the same limit). Let z be a hyperbolic saddle, or a singular point with nonzero 1-jet which has multiplicity 2 and index 0, or multiplicity 3 and index −1. *Then z has a neighbourhood such that no orbit ≠z that stays in it tends to z both for t→+∞ and for t→−∞; in particular z has no elliptic sector.* (A direct proof follows.) For a hyperbolic saddle this is clear. If exactly one eigenvalue is 0, we may assume that the other one is negative (reverse time). In coordinates in which a centre manifold is {y=0} we have y˙=−y·(positive function) near z; so an orbit tending to z for t→−∞ lies in {y=0}, where it is monotone and does not return to z. Let the 1-jet be nilpotent. In coordinates with x˙=y the field is y∂\_x+(f(x)+yg(x)+y²h(x,y))∂\_y with g(0)=0 and f(x)=ax^m+O(x^{m+1}), a≠0, where m is the multiplicity; the index is 0 for m=2 and −sgn a for m=3, so a>0 for m=3. Near z the axis {y=0} is crossed in the direction given by the sign of f, and x increases for y>0 and decreases for y<0; hence an orbit that stays near z crosses the axis at most once (for m=2 all crossings have the same direction; for m=3 the half-axis {x>0} is crossed only upwards, {x<0} only downwards, and |x| increases after the crossing). Therefore an orbit that tends to z for t→−∞ starts in {x>0,y>0} or in {x<0,y<0}, and one that tends to z for t→+∞ ends in {x<0,y>0} or in {x>0,y<0}. If an orbit does both, it crosses the positive half-axis downwards or the negative one upwards, so f(x)<0 for some x>0 or f(x)>0 for some x<0. This is impossible for m=3. For m=2 we may assume a<0 (otherwise replace (x,y) by (−x,−y)); then the orbit starts in {x>0,y>0} as a graph y=φ(x)>0 with φ(0+)=0, and φ'=f/φ+g+φh≤C(x+φ). So φ≤C'x², hence f/φ≤−c<0 and φ'<0 for small x: a contradiction. ∎

In the sequel *saddle* means singular point of index −1 and *antisaddle* singular point of index +1. A singular point with J<0 is a hyperbolic saddle with eigenvalues −μ_−<0<μ_+; its **exponent** is λ=μ_−/μ_+. If an orbit enters near the stable separatrix at distance x and leaves near an unstable separatrix, its exit distance is between two positive constants times x^λ (see (4.1)).

## 2. The double eye

**Definition.** A *six-saddle* is a singular point having exactly six sectors, all hyperbolic (index −2). Let 𝐓 be the set of α∈𝒜, α≠0, for which u_α has in U_0 two six-saddles p,q and three connections κ_1,κ_2,κ_3, each joining p and q (in one of the two directions), such that no orbit in the two bounded components of the complement of Θ=p∪q∪κ_1∪κ_2∪κ_3 tends to p or q in positive or negative time.

For a homogeneous quadratic field with three different real invariant lines ℓ_i=0 (ℓ_i linear forms) one has a unique representation

  Q̄=Σ_i l_i(Π_{j≠i}ℓ_j)·J∇ℓ_i, J∇ℓ=(ℓ_y,−ℓ_x)   (2.1)

(partial fractions; xQ̄\_2−yQ̄\_1=−(Σl_i)Πℓ_j), and we call l_1:l_2:l_3 its *residues* (rescaling ℓ_i does not change l_i up to a common factor). It has first integral Π|ℓ_i|^{l_i}. In polar coordinates the invariant direction ℓ_i=0 is a hyperbolic point with ratio (angular eigenvalue)/(radial eigenvalue)=−(Σl_j)/l_i, so all six sectors are hyperbolic iff the l_i have the same sign.

**Proposition 1.** There are d_0>0 and a continuous injective curve d↦α_T(d)∈𝐓, 0<d<d_0, with α_T(d)→0 as d→0, such that 𝐓∩𝒜'⊂α_T((0,d_0)) for some neighbourhood 𝒜'⊂𝒜 of 0; and if α_T(d_n)→0 then d_n→0. For α=α_T(d):

(a) u_α has in U_0 exactly four singular points: p,q (multiplicity 4) and one simple antisaddle Ω_12, Ω_23 in each bounded component Φ_12, Φ_23 of the complement of Θ;

(b) there are coordinates (X,Y), depending smoothly on d, x=dX, y=d²Y up to an element of G₃, in which p=(0,0), q=(1,0), and κ_i is O(d)-close to the arc Y=c_iX(X−1), 0<X<1; κ_1,κ_3 go from p to q, κ_2 from q to p; Φ_12 lies between κ_1 (above) and κ_2, Φ_23 between κ_2 and κ_3 (below); the six other separatrices of p and q leave U_0 (in the other time direction);

(c) the quadratic parts of u_α at p and q have residues l^p(d), l^q(d), numbered so that ℓ_i=0 is the tangent of κ_i; l^p(d)→l and l^q(d)→l (as ratios) when d→0.

The proof occupies the rest of this section. Constants C, K,… do not depend on α∈𝒜. They are chosen in this order: the family determines N_0, C_0', C_0 (Lemmas 2 and 3, and ∂\_y²P≥L in 2.1); then come C_1 and the constants in (2.3), (2.4); then K (2.2); then 𝒜 is made small, which gives C_2, C_3 in (2.9); then d_1 (Lemma 5), X_0 (2.5), d_0 and finally 𝒜'.

### 2.1 Two points with zero 1-jet

Let α∈𝐓 (or, more generally, let u_α have in U_0 two singular points p,q of index −2). By Lemma 3 both have zero 1-jet and multiplicity ≥4; the remaining singular points have total multiplicity ≤2 and total index +2, so they are two simple antisaddles, and p,q have multiplicity exactly 4: their quadratic parts have no common factor.

On U_0 we have ∂\_y²P≥L (for small N_0, 𝒜). A function of y with this property cannot have double zeros at two points; so x_p≠x_q, and we let x_p<x_q, d:=x_q−x_p≤2C_0ρ, ρ=ρ(α). Let ς=(y_q−y_p)/d. The function τ↦P(p+τd(1,ς)) has double zeros at τ=0,1, so P_xx+2ςP_xy+ς²P_yy=0 at some point of the segment [p,q]⊂{|x|≤Cρ,|y|≤Cρ²}. There P_xx=O(ρ²), P_xy=O(ρ), P_yy≥L, whence |ς|≤Cρ. Let g∈G₃ be the map with g(p)=(0,0), g(q)=(d,0); its coefficients a,b,a' are O(ρ),O(ρ),O(ρ²). Write ũ=g_\*u_α=P̃∂\_x+Q̃∂\_y. K_α is mapped into the box 𝔅={|x|≤C_1ρ, |y|≤C_1ρ²}. Put z=x(x−d).

P̃(·,0) and Q̃(·,0) have double zeros at 0 and d, ∂\_yP̃(·,0), ∂\_yQ̃(·,0) vanish at 0 and d. By Hadamard's lemma

  P̃=z²a_1(x)+zy b_1(x)+y²B_1(x,y), Q̃=z²a_2(x)+zy b_2(x)+y²B_2(x,y),   (2.2)

with functions bounded in C^r uniformly in α. Set S(c)=s_2+s_1c+s_0c² with s_2=a_2(0), s_1=b_2(0), s_0=B_2(0,0), and |s|=max|s_i|. The degree 3 part of ũ is v\*+O(ρ); comparing Taylor coefficients at 0 we get on 𝔅

  a_1=p_2+O(ρ), b_1=p_1+O(ρ), B_1=L+O(ρ);

  a_2+b_2c+B_2c²=S(c)+xH(c)+O(ρ²)(1+c²) for bounded c.   (2.3)

(For instance the coefficient of x⁵ in Q̃ is a_2'(0)+O(d).) A priori d could be much smaller than ρ(α). To exclude this we estimate (α,g) by the Taylor coefficients of ũ, which are controlled by d and S; together with Lemma 4 this will give ρ(α)≤C_2d in (2.9). The coefficients of the monomials of degree ≤2 of ũ are, by (2.2), polynomials in d with coefficients such that the coefficient of a monomial of degree 3−w is O((d+|s|)^w) (e.g. −2da_1(0)+d²a_1'(0) for x³ in P̃, w=1, and d²s_2 for x² in Q̃, w=3). On the other hand, let Ψ(α,g)=j(g_\*u_α)∈R^{15} (as in the proof of part (i) in 1.2), and let δ_r be the natural dilations of R^{12}×G₃ (weights w_j; 1,1,2 for a,b,a') and of R^{15} (weight 3−deg). By 1.3, δ_r^{−1}∘Ψ∘δ_r→Ψ_0 in C¹ on compact sets for r→0, where Ψ_0(α,g)=j(g_\*(v\*+Σα_jN_j)). Ψ_0 commutes with the dilations, and its derivative at 0 is invertible, because the three monomials omitted in N_1,…,N_12 (degrees 1,2,2) are complementary also for v\* in place of v_0. (Of the three vectors in the proof of Lemma 1 only the third one changes, and only in its components of degree 2; so the 3×3 matrix which has to be invertible stays block triangular with respect to the degree, with the same diagonal blocks.) So Ψ_0 is a global diffeomorphism, and in the quasi-homogeneous norm |·|\_w=Σ|·|^{1/weight} we have |Ψ_0|\_w≥c>0 on the set |(α,g)|\_w=1. Hence |(α,g)|\_w≤C|Ψ(α,g)|\_w near 0. Therefore

  ρ(α) ≤ C(d+|s|),  and conversely d+|s|≤Cρ(α).   (2.4)

(|s|≤Cρ since s_0,s_1,s_2 are, up to O(d), coefficients of the monomials y²,x²y,x⁴ in Q̃, which have degree 2.)

### 2.2 The contact functions

On the parabola Π_i={y=c_iz} we have, exactly, P̃=z²(a_1+b_1c_i+B_1c_i²), Q̃=z²(a_2+b_2c_i+B_2c_i²). Since H(c_i)=2c_iG(c_i), (2.3) gives for the derivative of h_i:=y−c_iz along the flow, at points of Π_i∩𝔅,

  h˙\_i=Q̃−c_i(2x−d)P̃=z²( ξ_i+O(ρ²) ), ξ_i:=S(c_i)+d c_iG(c_i).   (2.5)

Let K be such that the O(ρ²) in (2.5), and the similar terms in (2.6), (2.7) below, are <Kρ². So if |ξ_i|≥Kρ², the flow crosses Π_i∩𝔅∖{p,q} in one direction only: upwards (from h_i<0 to h_i>0) if ξ_i>0, downwards if ξ_i<0.

In the next two paragraphs c stands for y/z: since z≈−dx near p and z≈dx', x'=x−d, near q, this means c=−y/(dx) at p and c=y/(dx') at q; so Π_i has the direction c=c_i at both points.

**Directions at p.** In terms of c=−y/(dx) the quadratic part at p=0 is (d²x²G_p(c), d²x²S(c)), G_p=G+O(ρ). A line c=const is invariant for it iff

  n_p(c):=S(c)+dc G_p(c)=0,  n_p(c_i)=ξ_i+O(ρ²).   (2.6)

The leading coefficient of n_p is positive. Consider the rational function ψ=S/G_p; it has degree 2, since S and G_p have no common root. It gives the slope of the quadratic part as a function of the direction c=−(slope of the direction)/d. The quadratic part is even, so the self-map of RP¹ (direction)↦(direction of the field) has the same degree as the field on the circle, i.e. the index −2. Since a value of ψ has at most two preimages, each value has exactly two, ψ has no critical points, and ψ is strictly monotone on its intervals of continuity; as the degree is negative and c is a decreasing function of the slope of the direction, ψ is *increasing* in c. So G_p has two real roots g_1^p<g_2^p, close to g_1,g_2, and ψ+dc increases from −∞ to +∞ on each of (−∞,g_1^p), (g_1^p,g_2^p), (g_2^p,∞). Hence n_p=G_p·(ψ+dc) has exactly three roots, and

  ϱ_1<g_1^p<ϱ_2<g_2^p<ϱ_3; n_p<0 on (−∞,ϱ_1), >0 on (ϱ_1,ϱ_2), <0 on (ϱ_2,ϱ_3), >0 on (ϱ_3,∞).

Since c_1<g_1^p<c_2<g_2^p<c_3, for |ξ_i|≥Kρ² we get: ξ_1>0⇔ϱ_1<c_1; ξ_2>0⇔ϱ_2>c_2; ξ_3>0⇔ϱ_3<c_3, and ϱ_j<c_i for j<i, ϱ_j>c_i for j>i.

**Directions at q.** With x=d+x', c=y/(dx') the quadratic part at q is d²x'²(G_q(c),S_q(c)), G_q=G+O(ρ), S_q=S+dH+O(ρ²), and the invariant lines are the roots of

  n_q(c):=S_q(c)−dcG_q(c), n_q(c_i)=ξ_i+O(ρ²)   (2.7)

(again by H(c_i)=2c_iG(c_i)), with negative leading coefficient. As c=y/(dx') is an increasing function of the slope of the direction, index −2 means now that S_q/G_q is decreasing, so S_q/G_q−dc decreases from +∞ to −∞ on the three intervals, and there are three roots σ_1<g_1^q<σ_2<g_2^q<σ_3, n_q>0 on (−∞,σ_1),(σ_2,σ_3) and <0 on the other two intervals; for |ξ_i|≥Kρ²: ξ_1>0⇔σ_1>c_1; ξ_2>0⇔σ_2<c_2; ξ_3>0⇔σ_3>c_3.

**Separatrices.** p is a six-saddle whose quadratic part has no common factor and has exactly three (simple) invariant lines; so p has one separatrix tangent to each of the six half-lines. (To lowest order c˙=−d x n_p(c), x˙=d²x²G_p(c), and n_p'G_p=G_p²·(ψ+dc)'>0 at the roots ϱ_j; so the angular and the radial rate have opposite signs, and in polar coordinates each half-line is a hyperbolic saddle. At q: c˙=d x' n_q(c), x˙=d²x'²G_q(c), and n_q'G_q<0 at the roots σ_j.) Call R_j,L_j (R_j^q,L_j^q) the separatrices of p (of q) tangent to c=ϱ_j (c=σ_j) on the right/left side of the point. As x˙ has the sign of G_p(ϱ_j), i.e. +,−,+ for j=1,2,3 (same at q):

  outgoing at p: R_1,R_3,L_2; incoming at p: R_2,L_1,L_3; incoming at q: L_1^q,L_3^q,R_2^q; outgoing at q: L_2^q,R_1^q,R_3^q.   (2.8)

Position with respect to Π_i ("above": h_i>0). Near p, h_i≈−d(ϱ_j−c_i)x: R_j is above iff ϱ_j<c_i, L_j is above iff ϱ_j>c_i. Near q, h_i≈d(σ_j−c_i)x': R_j^q is above iff σ_j>c_i, L_j^q is above iff σ_j<c_i. The counterclockwise order is R_3,R_2,R_1,L_3,L_2,L_1 at p, and R_1^q,R_2^q,R_3^q,L_1^q,L_2^q,L_3^q at q.

![Separatrices of p and q relative to the parabolas](figures/lemma4.png)

*Figure 2.* The separatrices of p and q and the contact curve Π_i, (a) for ξ_1>0, (b) for ξ_2>0. Blue: separatrices lying above Π_i near p or q; orange: below Π_i. The arrow heads on them show whether they are outgoing or incoming, as in (2.8). Short vertical arrows: the flow crosses Π_i only upwards. (Drawn by `code/make_figures2.py` from an explicit pair S, G; near p and q each separatrix is represented by an arc of the parabola through p and q that has the same tangent; the program checks in/out against (2.8) and above/below against the table in the proof of Lemma 4.)

### 2.3 Exclusion

**Lemma 4.** If α∈𝐓, then |ξ_i|<Kρ² for i=1,2,3.

*Proof.* Suppose |ξ_i|≥Kρ². The three connections lie in K_α, mapped into 𝔅, and do not pass through p,q; so along a connection the sign of h_i changes at most once, and only from − to + if ξ_i>0. Θ is a plane graph with two vertices and three edges; each of its two bounded faces has one corner at p and one at q, and by the last condition in the definition of 𝐓 no separatrix lies in these corners. So the three connections are consecutive in the cyclic order of the six separatrices at p and at q, the middle one, at p and at q, being the common boundary of the two bounded faces; and their directions alternate. The table contains the directions (2.8) and the positions with respect to Π_i found in 2.2; (a) means above, (b) below.

| | R_1 | R_2 | R_3 | L_1 | L_2 | L_3 | R_1^q | R_2^q | R_3^q | L_1^q | L_2^q | L_3^q |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (2.8) | out | in | out | in | out | in | out | in | out | in | out | in |
| ξ_1>0 | (a) | (b) | (b) | (b) | (a) | (a) | (a) | (a) | (a) | (b) | (b) | (b) |
| ξ_2>0 | (a) | (b) | (b) | (b) | (a) | (a) | (b) | (b) | (a) | (a) | (a) | (b) |

If ξ_i>0, a connection starting above Π_i ends above Π_i.

*Case ξ_1>0.* R_1 and L_2 can only be connected to R_2^q; and R_1^q,R_3^q can only be connected to L_3.

- Two connections p→q, the middle one q→p. The two outgoing separatrices at p are neighbours of the middle one: {R_3,R_1} (middle R_2), {R_1,L_2} (middle L_3) or {L_2,R_3} (middle L_1). {R_1,L_2} is impossible (both would end in R_2^q). In the other two cases one of the connections ends in R_2^q, so the middle one starts at a neighbour of R_2^q, i.e. at R_1^q or R_3^q (a); it ends in R_2(b) or L_1(b): impossible.
- Two connections q→p, the middle one p→q. If the middle one starts at R_1 or L_2, it ends in R_2^q, and the other two start at its neighbours R_1^q and R_3^q; both would end in L_3: impossible. If it starts at R_3, the other two end in the neighbours L_1(b),R_2(b), so both start below; but only L_2^q is outgoing and below: impossible.

*Case ξ_2>0.* R_1 and L_2 can only be connected to L_1^q, and L_2^q,R_3^q only to L_3.

- Two connections p→q: {R_1,L_2} is impossible. For {R_3,R_1} and {L_2,R_3} the middle one ends in R_2(b), resp. L_1(b), so it starts at R_1^q, the only outgoing separatrix of q below; but one of the other connections ends in L_1^q, which is not a neighbour of R_1^q: impossible.
- Two connections q→p: if the middle one starts at R_1 or L_2 it ends in L_1^q, whose neighbours R_3^q,L_2^q are both above, so both would end in L_3: impossible. If it starts at R_3, the other two end in L_1(b),R_2(b), so both start below, but only R_1^q does: impossible.

*Other cases.* The argument uses only the sign of h˙\_i on Π_i∩𝔅∖{p,q} and the signs of n_p(c_i) and n_q(c_i), which are all equal to the sign of ξ_i. The transformation (x,t)→(d−x,−t) preserves z, the c_i and (up to O(ρ)) G, exchanges p and q, changes the sign of h˙\_i and replaces (n_p,n_q) by (−n_q,−n_p); so the cases ξ_1<0, ξ_2<0 follow. The reflection y→−y replaces c_i by −c_{4−i} and n_p(c), n_q(c) by −n_p(−c), −n_q(−c), changes the sign of h˙\_i and preserves the pattern of (2.8); it exchanges the indices 1 and 3, so the cases ξ_3≠0 follow. ∎

(The case analysis was also checked by the program `code/check_T_combos.py`: 108 combinations, none survives.)

Now S is the quadratic polynomial with S(c_i)=ξ_i−dc_iG(c_i), so Lemma 4 gives |s|≤C(d+ρ²), and by (2.4) we have ρ≤C(d+ρ²), i.e. ρ≤C_2d for small 𝒜. Hence on 𝐓

  C^{−1}d≤ρ(α)≤C_2d, |ξ_i|≤C_3d², i=1,2,3.   (2.9)

### 2.4 The blown-up strip

Rescale by x=dX, y=d²Y, z=d²Z, Z=X(X−1), and put e_i=ξ_i/d. Let e(c) be the quadratic polynomial with e(c_i)=e_i. For d=0 and arbitrary e∈R³ consider the polynomial field v̂[e]=P̂∂\_X+Q̂∂\_Y with

  P̂=Z²G(Y/Z), Q̂=Z²( XH(Y/Z)+S_e(Y/Z) ), S_e=e−cG−F/2   (2.10)

(S_e is quadratic: the coefficient of c³ in −cG−F/2 is −L+L=0). These are exactly the polynomial fields with principal part v\* and all other terms of degree ≤2 which have zero 1-jets at (0,0) and (1,0). Indeed, the 12 linear conditions are solvable and independent on the 15-dimensional space: the part a(X)+Yb(X), deg a≤3, deg b≤1, of P̂ is determined by the values of P̂,P̂\_X,P̂\_Y at the two points (Hermite interpolation), and the part a(X)+Yb(X)+s_0Y², deg a≤4, deg b≤2, of Q̂ is determined up to three parameters.

**Lemma 5.** There are d_1>0 and a smooth map (d,e)↦α̂(d,e), d∈[0,d_1), |e|≤1, such that, for α=(d^{w_j}α̂\_j(d,e)), d>0, u_α has two singular points p,q with zero 1-jet, x_q−x_p=d, and invariants e_i; and every α∈𝒜 (𝒜 small) for which u_α has two such points with (2.9) is of this form for a unique (d,e), |e|≤C_3d. The rescaled field û=û_{d,e} (principal coordinates X,Y, p=(0,0), q=(1,0)) depends smoothly on (d,e), and û_{0,e}=v̂[e].

*Proof.* Unknowns: (α̂,ĝ)∈R^{12}×G₃; equations: the rescaled field ĝ_\*(rescaled u_α) has zero 1-jets at (0,0),(1,0) (12 equations) and given e (3 equations; e is an affine function of the coefficients s_i of S, and these are, up to constant factors, the second derivatives of the second component at (0,0), so e is defined and smooth for all fields considered). For d=0 the field ĝ_\*(v\*+Σα̂\_jN_j) runs through all polynomial fields with principal part v\* exactly once (quasi-homogeneous global diffeomorphism, see 2.1), and the 15 equations are affine and independent on this space, as just seen. So for d=0 there is a unique nondegenerate solution, and the implicit function theorem applies, uniformly for |e|≤1. For the points in 𝒜 with (2.9), α̂ and ĝ are bounded, so by compactness they are the solution given by the implicit function theorem if d is small. ∎

Write û in the coordinates (X,c), Y=cZ, on the strip 0<X<1, and divide it by Z (which is negative; the direction of time is then reversed):

  X'=Z Ĝ(X,c), c'=N̂(X,c), Ĝ=G+O(d), N̂=(X−½)F(c)+e(c)+O(d),   (2.11)

smooth in (X,c,d,e) also for X=0,1 and d=0 (by (2.2), P̂/Z² and Q̂/Z² are smooth functions of (X,c,d,e); c'=Q̂/Z²−c(2X−1)P̂/Z²). On X=0 and X=1 the zeros of N̂ are the directions ϱ_j and σ_j. For d=0,e=0 they are c_1,c_2,c_3, the linearisation at (0,c_i) has eigenvalues −G(c_i) (X-direction) and −½F'(c_i)=LG(c_i)/l_i (c-direction), at (1,c_i) the eigenvalues G(c_i) and −LG(c_i)/l_i: hyperbolic saddles, and the lines c=c_i are connections between them. For small (d,e) let R_i (L_i^q) be the unique separatrix of the saddle near (0,c_i) (near (1,c_i)) entering 0<X<1; it depends smoothly on (d,e). Let Δ_i(d,e) be the difference of the c-coordinates of the intersections of R_i and L_i^q with {X=½}.

**Lemma 6.** Δ(0,0)=0 and ∂Δ/∂e(0,0) is invertible; more precisely ∂Δ_i/∂e_j(0,0)=δ_{ij}·k_i, k_i≠0.

*Proof.* For d=0 the deviation δ=c−c_i of a separatrix satisfies to first order dδ/dX=[(X−½)F'(c_i)δ+e_i]/(ZG(c_i)). As F'(c_i)/G(c_i)=−2L/l_i and (X−½)/Z=½(1/X+1/(X−1)), |Z|^{L/l_i}δ has derivative −e_i|Z|^{L/l_i−1}/G(c_i). The separatrix R_i corresponds to the solution bounded at X=0, L_i^q to the one bounded at X=1. So the difference at X=½ is −(e_i/G(c_i))·4^{L/l_i}∫\_0^1|Z|^{L/l_i−1}dX, a convergent integral (L/l_i>1). ∎

### 2.5 End of the proof of Proposition 1

Consider (d,e) small. For d=0,e=0 the separatrices L_i of p and R_i^q of q are the half parabolas Y=c_iZ, X<0, X>1. For small (d,e) they follow them up to |X|=X_0 with X_0 large. There, in the coordinates of u_α (which differ from dX, d²Y by an element of G₃ with coefficients O(d),O(d),O(d²)), N≥C_0ρ, because ρ(α)=O(d) (the α̂\_j(d,e) of Lemma 5 are bounded), and the direction is in one of the arcs J_out or J_in of Lemma 2; so they leave U_0.

*If Δ(d,e)=0,* then κ_i=R_i=L_i^q are three connections close to Y=c_iZ; p and q have zero 1-jets and quadratic parts close to those of v̂[0], so they are six-saddles. The bounded faces contain no other separatrices of p,q, so α∈𝐓.

*Conversely let α∈𝐓.* By 2.1, (2.9) and Lemma 5 it corresponds to some (d,e). The three connections use only separatrices that do not leave U_0: three at p, R_1,R_2,R_3, and three at q. By (2.8), one of them, κ_2, is L_2^q=R_2, from q to p, and it is the middle one at both points. The other two are R_1 and R_3; as three disjoint arcs joining p and q have opposite cyclic orders at p and q, R_1=L_1^q=:κ_1 and R_3=L_3^q=:κ_3. We claim that κ_i intersects {X=½} near c=c_i exactly once; then Δ_i=0. Let σ be a short transversal segment on {X=½} around c=c_i. The first intersection of κ_i (following R_i from p) and the last one (following L_i^q backwards from q) with {X=½} lie on σ (for i=2, where the motion starts at q, the roles of R_2 and L_2^q are exchanged). If they are different, let A,A'∈σ be two consecutive intersections of κ_i with σ, A' later than A. The closed curve J=κ_i[A,A']∪[A',A]\_σ is a Jordan curve; all orbits cross [A,A']\_σ in the same direction, so the past of κ_i before A and its future after A' are in different components of R²∖J, and so p and q are in different components, say 𝒟_p,𝒟_q (the past belongs to 𝒟_p for i=1,3 and to 𝒟_q for i=2). Some κ_j, j≠i, goes in the opposite direction, from q to p if i=1,3 and from p to q if i=2. It must cross J, hence the segment, and in the direction opposite to that of κ_i: a contradiction. So Δ_i=0 for i=1,2,3.

Hence, near α=0, 𝐓 corresponds to the zeros (d,e), d>0, of Δ near (0,0). By Lemma 6 and the implicit function theorem these are the points e=e_T(d), 0<d<d_0, with e_T smooth on [0,d_0), e_T(0)=0. Put α_T(d)=(d^{w_j}α̂\_j(d,e_T(d))). It is injective, since d=x_q−x_p, and by (2.9), d is small if α_T(d) is. (a),(b) follow from 2.1 and the above; each bounded face contains exactly one of the two antisaddles, because its boundary is a coherently oriented closed curve with hyperbolic corners, so the total index inside is 1 (index formula of 3.3). (c): for d→0 the rescaled field tends to v̂[0]=Σ_il_iΠ_{j≠i}(Y−c_jZ)·J∇(Y−c_iZ) (this field has the three invariant parabolas and principal part v\*, so it is (2.10) with e=0); since Y−c_iZ vanishes at p and q, its quadratic parts there are (2.1) with ℓ_i=Y+c_iX, resp. ℓ_i=Y−c_i(X−1), and residues exactly l_i. By continuity l^p(d),l^q(d)→l. ∎

## 3. Splitting the two six-saddles into triangles

### 3.1 Connections near a skeleton

Let α_0∈𝒜 and let Sk⊂U_0 be a compact connected union of finitely many singular points and connections of u_{α_0} such that

(Sk1) every bounded component Φ of R²∖Sk contains exactly one singular point; it is a simple antisaddle; ∂Φ is a coherently oriented polycycle, and each of its corners is, inside Φ, one hyperbolic sector;

(Sk2) the unbounded component contains no singular points of u_{α_0} in U_0, and its boundary is not a coherently oriented closed curve;

(Sk3) all orbits of u_{α_0} which are not in Sk and tend to a singular point of Sk and are not in a bounded component leave U_0 in the other time direction.

**Lemma 7.** Let 𝒲 be a neighbourhood of Sk whose closure does not contain the antisaddles in the bounded components. For α close to α_0, every connection of u_α joining singular points in 𝒲 is contained in 𝒲. (The singular points of u_α in 𝒲 are close to those of Sk.)

*Proof.* Let 𝒴 be a compact subset of a bounded component Φ. Take a short segment τ⊂Φ∪∂Φ transversal to u_{α_0}, with coordinate t≥0, t=0 on a connection in ∂Φ. By (Sk1) the first return map 𝒫 and its inverse are defined, continuous and positive for small t>0, and tend to 0 as t→0. The arcs of orbits from t to 𝒫(t), 0<t≤t_0, fill, together with ∂Φ, a neighbourhood 𝒞(t_0) of ∂Φ in Φ∪∂Φ. Choose t_0 with 𝒞(t_0)∩𝒴=∅ and then t_0>t_1>t_2>t_3=:t'>0 such that 𝒫(t)<t_i and 𝒫^{−1}(t)<t_i for 0<t≤t_{i+1}, i=0,1,2. For α close to α_0 the return map of u_α on τ is close to 𝒫 on the compact set of t that are not in 𝒞(t'). So, if an arc of an orbit of u_α goes, forwards or backwards in time, from 𝒴 to 𝒞(t'), then, followed back from its first point in 𝒞(t'), it meets τ at coordinates <t_2, <t_1, <t_0 before it can leave 𝒞(t_0); thus it intersects τ at least twice between 𝒴 and 𝒞(t'), and the coordinate t decreases while the arc is moving away from 𝒴 (the intersections with τ are monotone, and if t increased, the arc followed back would never leave 𝒞(t_0)). If an orbit through a point z of 𝒴 reaches 𝒞(t') in both time directions, then, ordered by time, it has intersections with τ at coordinates s_2<s_1 and then, after z, at coordinates s_3>s_4. This is impossible, since successive intersections of an orbit with a transversal segment are monotone. So for α close to α_0 every orbit meeting 𝒴 has a half-orbit staying in Φ∖𝒞(t'), and it does not join two singular points close to Sk.

Let 𝒴 be a compact subset of U_0 in the unbounded component, and let σ be an orbit of u_{α_0} through a point of 𝒴 which stays in U_0 for t≥0. Its ω-limit set is not a closed orbit (this would surround Sk, hence all singular points, of total index −2, or no singular point). So it contains a singular point of Sk. If it is not a single point, it is, by the Poincaré–Bendixson theorem, a coherently oriented closed curve formed by singular points and connections, to which σ spirals. By (Sk3) these connections belong to Sk. σ is in the unbounded component, hence outside this curve, and as σ spirals to it, no part of the connected set Sk is attached to it from outside (such a part, being disjoint from σ, would cross a short transversal segment between consecutive points of σ at every turn, but Sk meets this segment only finitely often); so it is the boundary of the unbounded component, contradicting (Sk2). So σ tends to a point of Sk for t→+∞, and by (Sk3) it leaves U_0 for t<0. So every orbit through 𝒴 leaves U_0 in some time direction; by compactness this remains true for α close to α_0, uniformly on 𝒴. ∎

Lemma 7 applies to Sk=Θ, α_0=α_T(d) (Proposition 1: the outer boundary κ_1∪κ_3 is not coherently oriented).

### 3.2 The set 𝐓'

Let 𝒢 be the directed graph with six vertices M,S_1,I,I',S_2,M' and nine arrows, forming four directed triangles:

  f_1: I→S_1→M→I; f_12: I'→I→S_1→I'; f_23: I→S_2→I'→I; f_2: I'→M'→S_2→I'.

(f_1,f_12 have the common arrow I→S_1; f_12,f_23: I'→I; f_23,f_2: S_2→I'. The remaining six arrows S_1→M, M→I, S_1→I', I→S_2, I'→M', M'→S_2 belong to one triangle each. The only two triangles without common vertex are f_1 and f_2. A picture: a strip of four triangles with vertices in the order M,S_1,I,I',S_2,M'.)

**Definition.** 𝐓' is the set of α∈𝒜 such that u_α has in U_0 six singular points of index −1 and nine connections between them realising 𝒢, such that for each of the four triangles f the open disc Φ_f bounded by the closed curve Γ_f of the three connections contains exactly one singular point, and no orbit in Φ_f tends to a vertex of Γ_f.

For α∈𝐓' the remaining singular points have total multiplicity ≤4 and total index +4 (Lemma 3). A singular point with nonzero 1-jet has index ≤1, one with zero 1-jet has multiplicity ≥4 and, if the multiplicity is 4, index ≤2 (Lemma 3). So there are exactly four of them, simple antisaddles, and the six points of index −1 are simple, i.e. hyperbolic saddles. The index inside Γ_f is +1 by the index formula of 3.3 (the vertices of Γ_f are hyperbolic saddles, and h_v=1 because no orbit in Φ_f tends to a vertex); so each Φ_f contains one antisaddle Ω_f and no saddle. A connection between saddles which meets Φ_f would be contained in Φ_f and tend to vertices of Γ_f; so Φ_f∩Γ_{f'}=∅ for all f,f', and the four discs are pairwise disjoint (two of them are disjoint or equal, and equal discs would have the same boundary, but the triangles have different vertices). The set Sk(α):=union of the nine connections and six saddles is a connected plane graph with 6 vertices and 9 edges, so it has 9−6+2=5 faces (Euler); four of them are the Φ_f, so there are no other bounded faces.

### 3.3 Quadratic fields with a triangle of saddles

We use the following index formula. Let C be a coherently oriented polycycle (Jordan curve) and suppose that each of its vertices v has finitely many sectors, none of them elliptic. Let h_v be the number of hyperbolic sectors of v in the interior corner; h_v is odd. Then the total index of the singular points inside C is 1+½Σ_v(h_v−1). In particular it is ≥1. (C may have a single vertex.)

(*Proof.* The corner starts with an incoming and ends with an outgoing separatrix; a hyperbolic sector changes the type, a parabolic one does not; so h_v is odd. Let the flow run counterclockwise along C (otherwise reverse time), let θ_v be the interior angle at v, and move C slightly inwards. Along the edges the field has the direction of the tangent of C, whose total rotation along the edges is 2π−Σ_v(π−θ_v). At v the moved curve runs clockwise through the interior corner. As in the proof of Bendixson's formula, when a curve runs counterclockwise around v through a sector with angle θ, the field turns by θ−π if the sector is hyperbolic and by θ if it is parabolic. So at v the field turns by −θ_v+πh_v, and altogether 2π·index=2π+πΣ_v(h_v−1).)

**Lemma 8.** Let q̂ be a quadratic vector field whose quadratic part Q̄ is (2.1) with l_i>0. Suppose q̂ has three saddles V_1,V_2,V_3 and one antisaddle Ω, all simple, and connections V_1→V_2→V_3→V_1 forming a Jordan curve C. Then the three lines V_iV_j are invariant, C is the boundary of the triangle V_1V_2V_3, and

  q̂=Σ_i l_i(Π_{j≠i}ℒ_j)J∇ℒ_i with affine functions ℒ_i=ℓ_i+h_i.   (3.1)

If the connection arriving at a vertex lies on ℒ_i=0 and the one leaving it on ℒ_j=0, the exponent of this saddle is l_i/l_j.

*Proof.* Q̄ has no common factor, so P and Q have no common component, q̂ has no further singular points, and the V_i are not collinear (a quadratic polynomial with three zeros on a line vanishes on it). The index inside C is ≥1; so Ω is inside, no V_i is, and h_v=1 for all vertices: no orbit in the interior D of C tends to a vertex.

*Ω lies in the open triangle V_1V_2V_3.* Let u_1,u_2,u_3 be barycentric coordinates. The components of q̂ are P=p_{12}u_1u_2+p_{13}u_1u_3+p_{23}u_2u_3 and Q=q_{12}u_1u_2+…, since they vanish at the vertices. Ω is not on a side line u_i=0 (on it P,Q would be multiples of one product u_ju_k, vanishing only at vertices, or the whole line would consist of zeros). Dividing by u_1u_2u_3 we get that (1/u_3,1/u_2,1/u_1)(Ω) is proportional to the vector product of (p_{12},p_{13},p_{23}) and (q_{12},q_{13},q_{23}), whose components are, up to one common factor, the Jacobians of q̂ at V_3,V_2,V_1. These are all negative, so u_1,u_2,u_3 have the same sign at Ω; their sum is 1, so they are positive.

*D is convex.* Let ℓ be a line without singular points on it and transversal to C at all points of ℓ∩C. C is coherently oriented and is the boundary of D, so at consecutive points of ℓ∩C the field crosses ℓ in opposite directions; hence the normal component of q̂ along ℓ, a polynomial of degree ≤2 which is not identically zero if ℓ∩C≠∅, has a zero between consecutive points. So ℓ∩C has at most 2 points (its number is even). As this holds for almost all lines, D̄ is convex.

*The sides are straight.* Let u be an affine function vanishing on the line V_1V_2. Along this line q̂·∇u is a quadratic polynomial vanishing at V_1 and V_2, so it is either identically 0, or of constant sign ≠0 between V_1 and V_2. Suppose the latter. The open segment (V_1V_2) lies in D̄ by convexity, and it does not meet C: at a point of C on it, C would cross the segment transversally and the segment would leave D̄. So it divides D into two parts; let K be the part bounded by the connection V_1→V_2 and the segment. The field crosses the segment in one direction, so K is positively or negatively invariant; reversing time assume positively. The ω-limit set of an orbit entering K lies in K̄. It is not a vertex, as no orbit in D tends to a vertex; it is not a closed orbit or polycycle unless K contains a singular point (a polycycle in K̄ would contain a connection inside D tending to a vertex). So K contains a singular point, which must be Ω. But the triangle V_1V_2V_3 lies in D̄ (convexity) on the other side of the segment; so Ω is not in the open triangle, a contradiction. Hence the line V_1V_2 is invariant; the segment is then a connection between V_1 and V_2 in D̄, so it lies on C. The same holds for the other pairs.

*Formula.* The directions of the three invariant lines are invariant for Q̄, so they are parallel to ℓ_i=0; let ℒ_i=ℓ_i+h_i vanish on them. The quadratic fields for which three given lines in general position are invariant vanish at the three vertices and are determined by three further numbers (in barycentric coordinates u_k˙=0 on u_k=0 leaves for each pair i<j one free coefficient, as u_1˙+u_2˙+u_3˙=0). The fields (3.1) with arbitrary l_i form such a 3-dimensional space. Comparing quadratic parts gives (3.1). Near ℒ_i=ℒ_j=0 there is the first integral |ℒ_i|^{l_i}|ℒ_j|^{l_j}·(nonzero smooth function), so an orbit entering at distance x from {ℒ_i=0} leaves at a distance between two constant multiples of x^{l_i/l_j} from {ℒ_j=0}. ∎

**Lemma 9.** Let w_k be smooth fields, depending smoothly on finitely many parameters converging to a limit value, on a disc 𝒩 around 0 whose size is small in terms of w_∞; let the limit field w_∞ have at 0 a zero 1-jet with quadratic part Q̄ as in (2.1), l_i>0. Suppose that w_k has in 𝒩 exactly four singular points, three saddles V_1^k,V_2^k,V_3^k and an antisaddle Ω^k, all simple and converging to 0, and connections V_1^k→V_2^k→V_3^k→V_1^k in 𝒩 forming a Jordan curve C_k. Let ε_k be the diameter of the set of the four points. Then, along a subsequence, the fields ε_k^{−2}w_k(V_1^k+ε_kζ) converge, smoothly on compact sets, to a field q̂ as in Lemma 8, the points ε_k^{−1}(V_i^k−V_1^k) converge to its vertices V_i, and the rescaled connections converge to the sides V_i→V_{i+1}.

*Proof.* (1) Write w_k(V_1^k+z)=B_kz+Q̄\_k(z)+O(|z|³), Q̄\_k→Q̄, B_k→0, and w̃\_k(ζ)=ε_k^{−2}w_k(V_1^k+ε_kζ)=ε_k^{−1}B_kζ+Q̄\_k(ζ)+O(ε_k|ζ|³). If β_k:=|ε_k^{−1}B_k|→∞ along a subsequence, then β_k^{−2}w̃\_k(β_kη)=B̂\_kη+Q̄\_k(η)+O(|B_k||η|³), |B̂\_k|=1, and all four singular points tend to η=0. The limit field B̂η+Q̄(η) has total index −2 and total multiplicity 4 (Q̄ dominates for large |η| and has no common factor). Four simple zeros of the fields converging to it tend to η=0, so its multiplicity at η=0 is ≥4 (by the preparation theorem, as in the proof of Lemma 3), hence equal to 4. So η=0 is its only zero, of index −2, and B̂=0 by Lemma 3; a contradiction. So we may assume w̃\_k→q̂=B̂ζ+Q̄(ζ).

(2) As in Lemma 2 (Q̄ has six hyperbolic sectors; 𝒩 is small) there is R such that orbits through points with |ζ|≥R leave 𝒩 in one time direction. So the rescaled curves C_k are in {|ζ|≤R}.

(3) q̂ has total multiplicity 4 and total index −2. The four rescaled points converge to zeros of q̂; a zero to which m of them converge has multiplicity m and index equal to the sum of their indices. There are at least two different zeros, so m≤3, all zeros of q̂ have nonzero 1-jet, and their index is in {−1,0,1}. So the only possibilities are: (α) four simple zeros; (β) V_i^k and Ω^k have a common limit (index 0), the other two saddles have simple limits; (γ) V_i^k,V_j^k,Ω^k have a common limit (index −1, multiplicity 3), the third saddle has a simple limit. In all cases the zeros other than simple antisaddles are hyperbolic saddles, or have nonzero 1-jet and either multiplicity 2 and index 0 or multiplicity 3 and index −1. By 1.5 no orbit that stays near such a zero tends to it in both time directions, and it has no elliptic sectors.

*Plan of (4), (5):* the curves C_k converge to a closed path of connections of q̂. It contains a polycycle, inside which the total index is ≥1; this excludes (β) and (γ). In the case (α) every polycycle has Ω=lim Ω^k inside; so there is only one, and C_k follows it exactly once.

(4) *The limit path.* First we note:

(∗) *A segment transversal to w̃\_k has at most one point in common with C_k.* Indeed C_k is the coherently oriented boundary of int C_k; so at two points of C_k that are consecutive on the segment it would cross the segment in opposite directions.

Follow the closed curve C_k periodically, starting at V_1^k, and let z_0=lim V_1^k. For small δ the only invariant set of q̂ in the closed δ-neighbourhood of a zero which is not an antisaddle, consisting of full orbits, is the zero itself (by the Poincaré–Bendixson theorem, because by (3) no orbit that stays near it tends to it in both time directions and, the index being ≤0, there are no closed orbits around it). C_k leaves the δ-neighbourhood of z_0 at a point which (for a subsequence) converges to a point e_0; the backward orbit of e_0 stays in this neighbourhood, so e_0 is on an orbit σ_0 of q̂ with α-limit set z_0. The motion along C_k from the exit point to the next vertex takes an infinite time; so every point of the positive half-orbit of e_0 is a limit of points of C_k. Hence σ_0⊂{|ζ|≤R}, and by (∗) σ_0 has at most one point in common with each segment transversal to q̂. So ω(σ_0) contains no regular point, i.e. it is a zero z_1 of q̂. z_1 is not an antisaddle: a focus or a center-focus is excluded by (∗), and if it were a node, C_k would enter a small disc around it that is positively invariant for w̃\_k and contains no saddle. So C_k enters the δ-neighbourhood of z_1, spends there an infinite time (if it passes through a saddle V_i^k in it) or a time tending to ∞ with k, and leaves it, since the saddles V_i^k have at least two different limits [in case (α) three, in case (β) three, in case (γ) two]. As before the exit points converge to a point of an orbit σ_1 with α-limit set z_1, and so on. We get an infinite path z_0→z_1→z_2→… of connections of q̂, none of the z_i being an antisaddle.

(5) As q̂ has finitely many zeros, this path contains a simple closed path, i.e. a coherently oriented polycycle C'. By the index formula the zeros inside C' have total index ≥1. In the cases (β),(γ) all zeros of q̂ have index ≤0, a contradiction. So we are in case (α), and there are finitely many connections between the three saddles V_i:=lim V_i^k. Every polycycle C' of q̂ has Ω=lim Ω^k inside; no saddle is inside (otherwise the total index would be ≤0); so the total index is 1 and h_v=1 for all vertices, i.e. no orbit in int C' tends to a vertex. Therefore two polycycles C',C'' coincide: no vertex of C'' is in int C', no connection of C'' is in int C' (it would tend to vertices of C'), so C''∩int C'=∅, and conversely; since both interiors contain Ω, they are equal.

By (∗), applied to segments transversal to the connections, C_k passes along each connection of q̂ at most once during one turn. So, for a subsequence, one turn of C_k corresponds to a closed path of length ≤6 in the directed graph of the connections of q̂, passing through V_1,V_2,V_3. A closed path is composed of simple closed paths; the only one is C'; so the path is C', passed once. Hence C' has the vertices V_1,V_2,V_3, passed in this order, and its connections V_1→V_2→V_3→V_1 are the limits of those of C_k. Now Lemma 8 applies to q̂ and C'. ∎

### 3.4 Rigidity of 𝐓' near 𝐓

**Proposition 2.** Let 0<d<d_0 and α_k∈𝐓', α_k→α_T(d). Then for large k the saddles M,S_1,I and Ω_{f_1} are close to p, the saddles I',S_2,M' and Ω_{f_2} are close to q, and (after passing to a subsequence) either

(X) S_1→I' passes along κ_1, I'→I along κ_2, I→S_2 along κ_3, and the exponents converge as follows:

  λ(I)→l_2^p/l_3^p, λ(S_1)→l_3^p/l_1^p, λ(M)→l_1^p/l_2^p, λ(I')→l_1^q/l_2^q, λ(S_2)→l_3^q/l_1^q, λ(M')→l_2^q/l_3^q;   (3.2)

or (X\*) the same with the indices 1 and 3 exchanged.

*Proof.* By Proposition 1, u_{α_k} has near Ω_12, Ω_23 one simple antisaddle each, and near p and near q points of total index −2 and total multiplicity ≤4 (the multiplicity is semicontinuous; proof as in Lemma 3 with 4 in place of 10). As there are six saddles and four antisaddles, all simple, there are three saddles and one antisaddle near p, and the same near q. By Lemma 7 all nine connections are in a thin neighbourhood 𝒲 of Θ, consisting of discs 𝒩_p,𝒩_q and strips along κ_1,κ_2,κ_3, in which the orbits follow the κ_i. For a closed curve Γ_f let n_i be the number of its passages along κ_i. Ω_12 can be joined to infinity by an arc crossing 𝒲 only in the strip of κ_1, Ω_23 by an arc crossing only the strip of κ_3, and Ω_12 to Ω_23 by an arc crossing only the strip of κ_2. By the directions of κ_i the winding numbers of Γ_f around Ω_12 and Ω_23 are −n_1 and n_3 (κ_1 is above, κ_3 below, both directed to the right), and n_2=n_1+n_3. By 3.2 the four discs Φ_f contain one antisaddle each. If Φ_f contains the antisaddle near p, then Ω_12,Ω_23 are not in Φ_f, so n_1=n_3=n_2=0 and Γ_f is contained in 𝒩_p. Similarly for q. These two triangles have no common vertex, so they are f_1 and f_2. The other two, f_12 and f_23, contain Ω_12 and Ω_23 in some order; so one of them has (n_1,n_2,n_3)=(1,1,0), the other (0,1,1).

Suppose f_1 is near q and f_2 near p. Then the common arrow I'→I of f_12 and f_23 goes from 𝒩_p to 𝒩_q, along κ_1 or κ_3, and the other arrows S_1→I', I→S_2 joining the two groups go from 𝒩_q to 𝒩_p. So the passage along κ_1 (for the triangle containing Ω_12) and that along κ_3 (for the other one) would both belong to the arrow I'→I, and I'→I would occur with n_3=0 in one triangle and n_3=1 in the other: a contradiction. So f_1 is near p, f_2 near q, I'→I passes along κ_2, S_1→I' along κ_1 or κ_3 according to whether f_12 contains Ω_12 or Ω_23, and I→S_2 along the other one.

Consider the first case. By Lemma 9 the triangle Γ_{f_1}, rescaled, converges to a triangle (3.1) with Q̄ the quadratic part of u_{α_T(d)} at p. In the limit field the separatrices of the saddles lie on the lines ℒ_i=0. The connection S_1→I' leaves 𝒩_p along κ_1; so in the limit it is a separatrix of S_1 going to infinity in the direction of R_1 (by (2) in the proof of Lemma 9 the direction in which an orbit leaves is decided at |ζ|≥R), and it lies on ℒ_1=0. In the same way I→S_2 leaves I on ℒ_3=0, and I'→I arrives at I on ℒ_2=0. So I=ℒ_2∩ℒ_3. The connection I→S_1 leaves I, hence is on ℒ_3=0 (ℒ_2 is incoming at I), and S_1=ℒ_1∩ℒ_3; M=ℒ_1∩ℒ_2, S_1→M is on ℒ_1, M→I on ℒ_2. Lemma 8 gives the exponents at p. Similarly at q: S_1→I' arrives at I' on ℒ_1, I'→I leaves on ℒ_2, so I'=ℒ_1∩ℒ_2; I→S_2 arrives on ℒ_3; S_2→I' arrives at I' on ℒ_1, so S_2=ℒ_1∩ℒ_3 and M'=ℒ_2∩ℒ_3. This gives (3.2). The second case is its mirror image. ∎

For d→0 the right hand sides of (3.2) tend to the same expressions in l_1,l_2,l_3. So for d small and α∈𝐓' close to α_T(d), of type X, the numbers

  a_v:=ln λ(v), v∈{M,S_1,I,I',S_2,M'}   (3.3)

are as close as we like to ln(l_1/l_2), ln(l_3/l_1), ln(l_2/l_3), ln(l_1/l_2), ln(l_3/l_1), ln(l_2/l_3). In particular

  a_{S_2}+a_{S_1}+a_M≈A_1>0, a_{S_2}+a_{S_1}+a_{M'}≈−A_2<0 (type X); ≈A_2>0, ≈−A_1<0 (type X\*).   (3.4)

*Free separatrices.* Of the 24 separatrices of the six saddles, 18 belong to the nine connections. The other six are: in case (X), near p, on the rays of the rescaled triangle going to infinity in the directions L_1 (incoming, of M), L_2 (outgoing, of M), L_3 (incoming, of S_1); near q in the directions R_1^q (outgoing, of S_2), R_2^q (incoming, of M'), R_3^q (outgoing, of M'). *For α∈𝐓' close to α_T(d) they leave U_0.* Indeed, by Lemma 9 the free separatrices of the triangle near p pass, in the rescaled variable, through |ζ|=R close to the directions L_1,L_2,L_3, and by step (2) of its proof they stay in small sectors around these directions until they leave 𝒩_p. The set 𝒴 of the points of ∂𝒩_p in these closed sectors is a compact subset of the unbounded component of R²∖Θ, because near p the faces Φ_12,Φ_23 lie between κ_1 and κ_3, on the side of R_1,R_2,R_3. By the second part of the proof of Lemma 7 (with Sk=Θ, α_0=α_T(d)) every orbit of u_α meeting 𝒴 leaves U_0 in one of the two time directions. In the other direction a free separatrix tends to a saddle; so it leaves U_0. The same holds at q. Consequently Sk(α) satisfies (Sk1)–(Sk3): its outer boundary consists of the paths S_1→M→I→S_2 and S_1→I'→M'→S_2 and is not coherently oriented.

### 3.5 Existence and transversality

For α near a point α'∈𝐓' and each of the nine arrows v→w choose a short transversal segment across the connection, with a coordinate, and let the **gap** b_{vw}(α) be the coordinate of the separatrix of v minus that of w. These are smooth functions of α, b_{vw}(α')=0, and for another choice of the segments and coordinates the differentials db_{vw}(α') change only by nonzero factors.

**Proposition 3.** For every d∈(0,d_0) (d_0 small) and every neighbourhood 𝒱 of α_T(d) there is α∈𝐓'∩𝒱 of type X. Moreover 𝒱 can be chosen so small that at every α∈𝐓'∩𝒱 the nine differentials db_{vw}(α) are linearly independent.

*Proof.* (1) *Coordinates near α_T(d).* The quadratic part of the first component P of u_α at p is nondegenerate, because G_p has two different real roots (2.2). Let p(α) be the critical point of P near p. The 1-jet of u_α at p(α) is given by β^p(α)=(A,b)∈𝔍_p, the 4-dimensional space of pairs in which the first row of the matrix A is 0. In the same way define q(α), β^q(α)∈𝔍_q. For α in the set β^p=β^q=0 we have the coordinates (d,e) of Lemma 5; extend d and e smoothly (d=x_{q(α)}−x_{p(α)}). We claim that (d,β^p,β^q,e)∈R^{1+4+4+3} are local coordinates at α_T(d). In the scale d the field is close to v̂[0]. Let α̂˙ be a tangent vector of the space {v\*+Σα̂\_jN_j} at the point corresponding to v̂[0], along which β^p,β^q,e and x_q−x_p do not change to first order. Composing with an infinitesimal motion in G₃ we may assume that p and q do not move. Then the 1-jets at (0,0),(1,0) and e do not change, and the deformation in the 15-dimensional space of Lemma 5 is zero; so α̂˙=0. By continuity the claim holds for small d.

(2) *Scaling at p.* w_α(z)=u_α(p(α)+z)=b+Az+Q̄\_α(z)+O(|z|³). For A=εÂ, b=ε²b̂ the field ε^{−2}w_α(εζ)=b̂+Âζ+Q̄\_α(ζ)+O(ε) depends smoothly on (ζ;Â,b̂,ε) and the other parameters, ε≥0. Every quadratic field with quadratic part Q̄\_α is, by a unique translation, equivalent to one of b̂+Âζ+Q̄\_α, (Â,b̂)∈𝔍_p. Among them the fields (3.1) form a curve, homogeneous under ε, with two branches ε>0, ε<0 (two triangles, symmetric with respect to a point). On one of them the separatrix coming from infinity in the direction R_2 meets the vertex ℒ_2∩ℒ_3 first; choose this branch at p. At q choose the branch on which the separatrix coming from infinity in the direction L_1^q meets ℒ_1∩ℒ_2 first. (The orientation of the triangles is then as in (X). Indeed, the field (3.1) restricted to a line ℒ_i=0 has the same direction at both ends and the opposite direction between the two vertices on this line; so the first vertex on the way of an orbit coming from infinity is attracting along the line and the other one is repelling. Hence at p: ℒ_2 is incoming at I:=ℒ_2∩ℒ_3; so ℒ_3 is outgoing there, I is the right one of the two vertices on ℒ_3 and S_1:=ℒ_1∩ℒ_3 is attracting along ℒ_3; so S_1 is repelling along ℒ_1, it is the right vertex on ℒ_1, and M:=ℒ_1∩ℒ_2 is the left one. The connections are I→S_1→M→I, and the separatrices I→∞ in the direction R_3, S_1→∞ in the direction R_1 and ∞→I from the direction R_2 are as required in (X). At q the argument is the same, starting from I':=ℒ_1∩ℒ_2.) Let β̂\_p(α) be the point of this branch for which the sum of the squares of the sides of the triangle is 1 (it depends smoothly on α, through Q̄\_α), and put δ_ε(A,b)=(εA,ε²b); so the branch is {δ_ε(β̂\_p(α)): ε>0}. Let ŵ^p, ŵ^q be small vectors in fixed 3-dimensional subspaces that are complements of the tangents of the two branches at β̂\_p, β̂\_q for α=α_T(d), and hence for all α near α_T(d), and consider the equations

  β^p(α)=δ_{ε_p}(β̂\_p(α)+ŵ^p), β^q(α)=δ_{ε_q}(β̂\_q(α)+ŵ^q), d(α)=d, e(α)=e.   (3.5)

By (1) the left hand sides are coordinates, and the α-derivatives of the right hand sides are O(|ε_p|+|ε_q|). So (3.5) defines α as a smooth function of (d,ε_p,ε_q,ŵ^p,ŵ^q,e), also at ε_p=0 or ε_q=0, and

  ∂α/∂ŵ^p=O(ε_p), ∂α/∂ŵ^q=O(ε_q).   (3.6)

For fixed α the map (ε,ŵ)↦δ_ε(β̂\_p(α)+ŵ), ε>0, is a diffeomorphism onto an open cone around the branch. So on the open set of those α near α_T(d) for which β^p(α), β^q(α) are in these cones, (d,ε_p,ε_q,ŵ^p,ŵ^q,e), ε_p,ε_q>0, are smooth coordinates (12=1+1+1+3+3+3). The points of 𝐓' will be parametrised by d,ε_p,ε_q; ŵ^p and ŵ^q control the sides of the two triangles, e the connections along κ_1,κ_2,κ_3. Let g^p∈R³ (g^q∈R³) be the three gaps for the sides of the triangle at p (at q) in the rescaled variable ζ; they are smooth functions of these coordinates also at ε_p=0 (ε_q=0).

**Lemma 10.** For ε_p=0 the differential ∂g^p/∂ŵ^p at ŵ^p=0 is invertible.

*Proof.* Let q̂ be (3.1) and q̂+ηq̇ a perturbation by an affine field q̇ (6-dimensional space). Let ℒ_k^η=ℒ_k+ηm_k+O(η²) be the affine function vanishing at the two saddles of the perturbed field near the vertices on ℒ_k=0. On ℒ_k^η=0 the function (q̂+ηq̇)·∇ℒ_k^η is a quadratic polynomial vanishing at the two saddles, so it is ηω_k(q̇)S_k+O(η²), where S_k>0 is the product of the distances to the two vertices on the open side. The deviation s=ℒ_k^η of a separatrix satisfies s˙=K_ks+ηω_kS_k+O(η²) along the side, K_k=(q̂·∇ℒ_k)/ℒ_k (the cofactor of the invariant line). Hence the gap is ηω_kj_k+O(η²) with the Melnikov integral j_k=±∫\_{−∞}^{∞}S_k exp(−∫\_0^tK_k)dt≠0; the integral converges, because at the final saddle S_k∼e^{−μ_−t}, K_k→μ_+, and at the initial saddle S_k∼e^{μ_+t}, K_k→−μ_−. It remains to show that ω=(ω_1,ω_2,ω_3) has rank 3, i.e. that ker ω has dimension 3. Let ω(q̇)=0. Then on ℒ_k=0: q̇·∇ℒ_k=K_km_k−q̂·∇m_k. The left side is affine. Let μ be the derivative of m_k along the line; the coefficient of the square of the coordinate along the line on the right side is μ(r_1−r_2), where r_1,r_2 are the leading coefficients (along the line) of K_k and of the tangential component of q̂; r_1≠r_2 because the direction of ℒ_k is a simple invariant direction of Q̄. So μ=0, and as ℒ_k^η is determined only up to a factor 1+O(η), we may add to m_k a multiple of ℒ_k and take m_k constant, k=1,2,3 (the relation is not affected: on ℒ_k=0 both K_kℒ_k and q̂·∇ℒ_k vanish). The derivative q̇\_1 of (3.1) in the direction h˙\_i=m_i satisfies the same relations, so q̇−q̇\_1 is an affine field with (q̇−q̇\_1)·∇ℒ_k=0 on ℒ_k=0 for all k; it vanishes at the three vertices, hence identically. So ker ω={derivatives of (3.1) with respect to h}, of dimension 3. It contains the two translations and the tangent of the curve of the fields (3.1). ∎

(3) *Gaps along κ_i.* Let Δ^ε_1, Δ^ε_2, Δ^ε_3 be the gaps for S_1→I', I'→I, I→S_2 along κ_1,κ_2,κ_3, measured on {X=½} by the coordinate c (coordinates (X,c) as in 2.4, with p(α), q(α) of step (1) in the place of p, q) and always taken as (separatrix of the saddle near p) minus (separatrix of the saddle near q), like Δ_1,Δ_2,Δ_3 in 2.4.

**Lemma 11.** For (ε_p,ε_q)→0 the functions (ŵ^p,ŵ^q,e)↦Δ^ε(d,ŵ^p,ŵ^q,e) converge, together with their first derivatives, uniformly near (0,0,e_T(d)), to Δ(d,e).

*Proof.* Consider the outgoing separatrix along R_1 at p; the others are similar (incoming ones after time reversal). Let x>0 be the horizontal distance to p(α), ϑ the slope (y−y_{p(α)})/x. For x≥K_0ε_p, ϑ near the slope ϑ_1 of ℒ_1 (there x˙≠0, because the roots ϱ_j of n_p are not roots of G_p, see 2.2), the field gives

  dϑ/d ln x = Ξ(ϑ)+a(ϑ,ε_p/x,x;ŵ^p), Ξ(ϑ_1)=0, Ξ'(ϑ_1)=−χ, χ=(Σl_j^p)/l_1^p>1,

where Ξ, ϑ_1, χ and a depend smoothly also on α, a is smooth, a(ϑ,0,0;·)=0, and ŵ^p enters explicitly only through (Â,b̂), so ∂a/∂ŵ^p=O(ε_p/x). At x=K_0ε_p the separatrix of the rescaled field has ϑ−ϑ_1 small (K_0 large, ŵ^p small) and bounded derivatives with respect to all parameters. The derivative v of ϑ with respect to one of the parameters ŵ^p,ŵ^q,e satisfies dv/d ln x=(−χ+small)v+φ. Here, by (3.6), φ=O(ε_p/x)+O(ε_p) for the parameters ŵ^p and φ=O(ε_q) for ŵ^q; for the parameters e, φ=φ_0+O(ε_p/x+ε_p+ε_q), φ_0 the term for ε_p=ε_q=0. With 1<χ'<χ: the initial value contributes O((ε_p/x)^{χ'}), a term O(ε_p/x) of φ contributes O(∫(x'/x)^{χ'}(ε_p/x')d ln x')=O(ε_p/x), and a term O(ε_p+ε_q) contributes O(ε_p+ε_q). In the same way ϑ itself differs by O(ε_p/x+ε_p+ε_q) from the separatrix R_1 of the field with ε_p=ε_q=0. So at a fixed x=x_0>0, v=O(ε_p+ε_q) for ŵ^p and ŵ^q, and for e it differs by O(ε_p+ε_q) from the derivative of that separatrix. From x_0 to X=½ everything is smooth. ∎

(4) At a point of 𝐓' the nine gaps b_{vw} may be replaced by (g^p,g^q,Δ^ε), see the beginning of 3.5. For ε_p,ε_q→0 the matrix of derivatives of (g^p,g^q,Δ^ε) with respect to (ŵ^p,ŵ^q,e) at (0,0,e_T(d)) tends to the block diagonal matrix with blocks ∂g^p/∂ŵ^p, ∂g^q/∂ŵ^q (Lemma 10), ∂Δ/∂e (Lemma 6, small d); indeed for ε_p=0 the rescaled field at p is b̂+Âζ+Q̄\_α(ζ) with (Â,b̂)=β̂\_p(α)+ŵ^p, so g^p depends only on Q̄\_α and ŵ^p and vanishes identically for ŵ^p=0 (here it is used that the base point β̂\_p(α) moves with Q̄\_α), so ∂g^p/∂e→0 and ∂g^p/∂ŵ^q→0. The values at (0,0,e_T(d)) tend to 0. All this is uniform in a neighbourhood. Hence for all small ε_p,ε_q>0 there is a solution (ŵ^p,ŵ^q,e) of g^p=0,g^q=0,Δ^ε=0, tending to (0,0,e_T(d)), and it is nondegenerate. For it all nine arrows of 𝒢 are realised as in (X), the four discs Φ_f are the two triangles and the two regions between κ_1,κ_2 and between κ_2,κ_3, each with one antisaddle and without free separatrices. So α∈𝐓' is of type X, and α→α_T(d) for ε_p,ε_q→0.

(5) Let α_k∈𝐓', α_k→α_T(d), of type X. By Lemma 9 every subsequence has a further subsequence for which the rescaled fields at p and q converge to fields (3.1), on the chosen branches (the position of I=ℒ_2∩ℒ_3 and I'=ℒ_1∩ℒ_2 was determined in the proof of Proposition 2); so, for the whole sequence, α_k has coordinates with ε_p,ε_q→0, ŵ^p,ŵ^q→0, and e→e_T(d) by continuity. By (4) the derivative of the nine gaps with respect to (ŵ^p,ŵ^q,e) is invertible at α_k for large k. Type X\* follows by the mirror symmetry. ∎

By the mirror symmetry (section 1.1) it is enough in the next section to consider points of type X, for families with arbitrary l∈Λ (Λ is symmetric under the reversal).

## 4. The hidden pair of polycycles near 𝐓'

In this section α'∈𝐓' is a fixed point of type X, close to α_T(d), d small, as in Propositions 2, 3; so the exponents satisfy (3.4), Sk(α') satisfies (Sk1)–(Sk3), the six free separatrices leave U_0 for α near α', and the nine gaps b_{vw} are independent at α'.

*Corners.* The separatrices alternate (incoming/outgoing) around each saddle. Their cyclic orders (each up to orientation) are

- S_1: from I, to M, free (in), to I';  S_2: from I, to I', from M', free (out);  M: from S_1, to I, free (in), free (out);  M': from I', to S_2, free (in), free (out);
- I: from I', to S_1, from M, to S_2;  I': from S_2, to I, from S_1, to M'.

The corners at S_1 are f_1 (from I, to M), f_12 (to I', from I) and two outer ones, (to M, free) and (free, to I'); at S_2: f_23 (from I, to I'), f_2 (to I', from M') and two outer ones, (from M', free) and (free, from I); at M: f_1 (from S_1, to I) and three outer ones; at M': f_2 (from I', to S_2) and three outer ones. The corners at I are, in this order: f_12 (from I', to S_1), f_1 (to S_1, from M), outer (from M, to S_2), f_23 (to S_2, from I'). At I': f_23 (from S_2, to I), f_12 (to I, from S_1), outer (from S_1, to M'), f_2 (to M', from S_2).

*Dulac maps.* For a saddle v and a corner between an incoming and an outgoing separatrix, let D_v(x;α) be the distance to the outgoing separatrix of the exit point of the orbit entering at distance x from the incoming one. By [IKS, Lemma 5], uniformly in α and with λ=λ(v,α):

  D_v(x)=Θ(x^λ), ∂\_xD_v(x)=Θ(x^{λ−1}), ∂\_αD_v(x)=O(x^λ|ln x|)   (4.1)

(Θ: between two positive constants times). The same holds for the inverse maps, with λ^{−1}. The constants depend on α' and on the choice of the sections, not on α near α'.

*Proof of (4.1)* (included so that the text does not depend on the reference). Choose coordinates (x,y), smooth in α, in which the saddle is 0, the outgoing separatrix lies on y=0, the incoming one on x=0, and the corner is {x>0,y>0}. After division by a positive function the field is x˙=x, y˙=−y(λ+g(x,y,α)), g(0,0,α)=0. Put X=xe^{B(y,α)}, Y=ye^{A(x,α)}, where A,B vanish at 0, xA'(x)=g(x,0,α) and yB'(y)=−g(0,y,α)/(λ(λ+g(0,y,α))). Then λ+d ln Y/d ln X=(xA'−g−λyB'·(λ+g))/(1−yB'·(λ+g)) vanishes for x=0 and for y=0. So in the coordinates X,Y, after another division by a positive function, the field is X˙=X, Y˙=−Y(λ+XYk(X,Y,α)) with a smooth function k. By scaling X and Y we may assume that k, ∂\_Yk, ∂\_αk are small on [0,3]² and that the sections are {Y=1} and {X=1}; another choice of the sections and of the coordinates on them changes D_v by composition with diffeomorphisms depending smoothly on α and fixing 0, which does not affect (4.1). The orbit through (x,1), 0<x<1, is X=xe^t, Y=e^{u(t)−λt}, 0≤t≤t_1:=ln(1/x), with u(0)=0, u˙=−XYk. As long as |u|≤1 we have XY≤e^{1−λt}, because X≤1; so |u|≤e·max|k|/λ<1 for all t≤t_1, and ∫\_0^{t_1}(1+t)XY dt≤C. Hence D_v(x)=x^λe^{u(t_1)}=Θ(x^λ). The divergence of the field is 1−λ+O(XY); so ∂\_xD_v(x)=(λ+xk(x,1,α))·exp(∫\_0^{t_1}div dt)=Θ(x^{λ−1}). The derivative of u with respect to a parameter satisfies |(∂\_αu)˙|≤C·XY·(|∂\_αu|+t+1), so it is bounded, and ∂\_α ln D_v(x)=−t_1∂\_αλ+∂\_αu(t_1)=O(|ln x|). The inverse of D_v is the map of the same corner for the reversed field, which has the exponent λ^{−1}; so the estimates hold for it as well. ∎

### 4.1 Definition of Σ

**Definition.** Σ is the set of α∈𝒜 with the following properties, all singular points, connections and limit sets being those of u_α in U_0.

(S0) There are four different singular points s_1,s_2,m,m' of index −1 and connections E: s_2→s_1, E_1: s_1→m, E_2: m→s_2, E_3: s_1→m', E_4: m'→s_2. Let γ=E∪E_1∪E_2 and γ'=E∪E_3∪E_4 (with the vertices).

(S1) int γ contains exactly one singular point i of index −1, and int γ' exactly one, i'; both have exactly four sectors, all hyperbolic (so each has two outgoing and two incoming separatrices).

(S2) One of the two outgoing separatrices of i has the ω-limit set γ. The ω-limit set of the other one is an antisaddle or a closed orbit that does not surround i.

(S3) One of the two incoming separatrices of i' has the α-limit set γ'. The α-limit set of the other one is an antisaddle or a closed orbit that does not surround i'.

For α∈Σ with hyperbolic s_1,s_2,m,m' let λ(γ), λ(γ') be the products of the exponents of the vertices, and φ(α):=ln λ(γ)/|ln λ(γ')|.

**Proposition 4.** Let α∈Σ be sufficiently close to α'. Then s_1=S_1, s_2=S_2, m=M, m'=M', i=I, i'=I'. In particular λ(γ)>1>λ(γ') and φ(α)=(a_{S_1}+a_{S_2}+a_M)/|a_{S_1}+a_{S_2}+a_{M'}|, evaluated at α.

*Proof.* For α near α' the ten simple singular points of u_{α'} persist, and by Lemma 3 there are no others in U_0. So the points of index −1 are the six hyperbolic saddles, and there are four antisaddles, one near each Ω_f, denoted again by Ω_f. By Lemma 7 all connections between saddles are in a thin neighbourhood 𝒲 of Sk(α') and follow directed walks in 𝒢. Let Γ be a polycycle of u_α (a Jordan curve formed by such connections), n_a≥0 the number of its passages along the arrow a, and o_f=±1 the orientation of Γ_f. If a belongs to the triangle f only, Ω_f can be joined to infinity crossing 𝒲 only at a, so the winding number of Γ around Ω_f is o_fχ_f with χ_f:=n_a≥0. Two triangles with a common arrow have opposite orientations, so o_{f_1}=o_{f_23}=−o_{f_12}=−o_{f_2}, and for the common arrow a of f and f' we have n_a=χ_f+χ_{f'}. As Γ is a Jordan curve, all nonzero winding numbers are equal to 1 or all to −1. So χ_f∈{0,1}, and {f: χ_f=1} is contained in {f_1,f_23} or in {f_12,f_2}.

By (S1) and the index formula of 3.3 int γ contains at least two antisaddles; these are points Ω_f with χ_f=1. So {f:χ_f=1} is {f_1,f_23} or {f_12,f_2} for Γ=γ; the same for γ'.

Suppose that it is {f_1,f_23} for Γ. Then Γ passes once along each of the arrows of f_1 and f_23, and not along the other three. So it follows the closed walk

  I→S_1→M→I→S_2→I'→I.   (4.2)

None of S_1,M,S_2,I' is inside Γ: near such a vertex v, Γ passes exactly once, either through v or in the corner of f∈{f_1,f_23} at v; in the second case an arc from v through this corner to Ω_f crosses Γ once, so the winding number around v is 0. M' is not inside either, since Γ does not pass near M', which is on the boundary of the unbounded component. So the only saddle that can be inside Γ is I. In the same way, if the set is {f_12,f_2}, Γ follows

  I'→I→S_1→I'→M'→S_2→I',   (4.3)

and only I' can be inside Γ.

γ and γ' cannot both follow (4.2): then i=i'=I is not on them, s_1 is one of S_1,M,S_2,I', and both curves leave s_1 near the same arrow, i.e. along the same separatrix, whereas E_1≠E_3. Similarly for (4.3). So one of them follows (4.2), the other (4.3); s_1,s_2 are on both, hence different from I and I', and so {s_1,s_2}={S_1,S_2}. The connection E: s_2→s_1 follows both walks; from S_1 to S_2 the walks are different (via M,I and via I',M'), from S_2 to S_1 they coincide: S_2→I'→I→S_1. So s_2=S_2, s_1=S_1. The rest of the curve following (4.2) is near S_1→M→I→S_2 and has one vertex, different from I: it is M. The rest of the other one is near S_1→I'→M'→S_2, with vertex M'.

Finally, by (3.4), the polycycle with vertices S_2,S_1,M' has λ<1, so its first return map from inside is ≥Ct^λ>t for small t, and no orbit inside has it as ω-limit set. So by (S2) γ is the one with vertices S_2,S_1,M. ∎

### 4.2 Points of Σ near α'

**Proposition 5.** There is δ_0>0, depending only on l, such that the following holds for every α' as at the beginning of this section: if |λ(v)−l_i/l_j|<δ_0 for the six exponents at α' and their limit values in (3.2) (with l in place of l^p,l^q), then α' is a limit of points of Σ.

*Proof.* (1) *Choice of the parameters.* E has to pass near I' in the corner f_23 and near I in the corner f_12; E_2 near I in the outer corner; E_3 near I' in the outer corner. For large η put

  x_1=e^{−η/l_1}, x_2=e^{−η/l_2}, y_1=e^{−η/(2l_2)}, z_1=e^{−η/(2l_1)}.

We look for α near α' (on a 9-dimensional slice through α' on which the gaps are coordinates) such that, on the sections across the arrows,

- S_2→I': the separatrix of S_2 is at distance x_1 from that of I', on the side of f_23;
- I'→I: the point at distance D_{I'}(x_1) from the separatrix of I' on the side of f_23 is at distance x_2 from the separatrix of I on the side of f_12;
- I→S_1: the point at distance D_I(x_2) from the separatrix of I on the side of f_12 is on the separatrix of S_1;
- S_1→M: the gap is 0;
- M→I: the separatrix of M is at distance y_1 from that of I on the outer side;
- I→S_2: the point at distance D_I(y_1) from the separatrix of I on the outer side is on the separatrix of S_2;
- S_1→I': the separatrix of S_1 is at distance z_1 from that of I' on the outer side;
- I'→M': the point at distance D_{I'}(z_1) from the separatrix of I' on the outer side is on the separatrix of M';
- M'→S_2: the gap is 0.

(D_I, D_{I'} denote the Dulac maps of the respective corners.) These conditions prescribe the nine gaps as continuous functions of α, which tend to 0 uniformly for η→∞. Let b be the vector of the nine gaps, as a function on the slice, and F_η(α) the vector of the prescribed values. For every small closed ball around α' and all large η the map b^{−1}∘F_η is a continuous map of this ball into itself; by Brouwer's fixed point theorem there is a solution α_η, and α_η→α'. For α_η we have (S0) with s_1=S_1,s_2=S_2,m=M,m'=M'; γ follows (4.2), γ' follows (4.3). I is inside γ: E and E_2 pass I in the corners f_12 and outer, so I can be joined to Ω_{f_23}∈int γ through the corner f_23 without crossing γ. In the same way I' is inside γ', since it can be joined to Ω_{f_12} through the corner f_12. As seen in the proof of Proposition 4, no other saddle can be inside γ or γ'; and I, I' are hyperbolic saddles, so each has exactly four sectors, all hyperbolic. So (S1) holds.

![Passages near I and I'](figures/prop5.png)

*Figure 3 (schematic, drawn by `code/make_figures2.py`).* The passages of E, E_2, E_3 and of the outgoing separatrices w, w_2 of I near I and I'. Grey: separatrices of I and I'. w (1), w (2), w (3) are the first three arcs of the same separatrix w (dashed blue), which winds onto γ. In the terms of the steps (2) and (3) below, x_1, x_2 have the level η and y_1, z_1 the level η/2; the other separatrix w_2 (dashed grey) comes back into the region ℛ around the antisaddle of f_23 (square) and stays there. The orbits leaving the picture at the top left come back at the left side after passing S_1 and M; those leaving it at the bottom left come back at the bottom right after passing S_2.

(2) *Levels.* Associate to the arrows the numbers of the lines on which they lie for the limit triangles:

- 1: S_1→M, S_1→I', S_2→I'; 2: M→I, I'→I, I'→M'; 3: I→S_1, I→S_2, M'→S_2.

For α near α', at each vertex a corner with incoming arrow on line i and outgoing arrow on line j has λ=(l_i/l_j)(1+θ), |θ|≤δ_0·max_{i,j}l_i/l_j. For a point at distance t from a reference orbit on a section across an arrow on line i call l_i ln(1/t) its *level*. By (4.1), with O(1) depending on α' but not on η:

(a) if the reference orbit is a separatrix ending in v and continued by the separatrix starting in v, a passage near v changes the level η_in to (1+θ)η_in+O(1);

(b) if the reference orbit passes v at distance x_0 from the incoming separatrix, of level η_0, and the orbit considered passes in the same corner on the side *away* from v, the distance t becomes T=D_v(x_0+t)−D_v(x_0); T=Θ(x_0^{λ−1}t) for t≤x_0, T=Θ(t^λ) for t≥x_0; so

  η_out=(l_j/l_i)(η_in−η_0)+(1+θ)η_0+O(1) if η_in≥η_0, η_out=(1+θ)η_in+O(1) if η_in≤η_0;

(c) if it passes in the same corner *between* the reference orbit and v, i.e. 0<t<x_0, then T=D_v(x_0)−D_v(x_0−t), T=Θ(x_0^{λ−1}t) for t≤x_0/2 and Θ(x_0^λ) for t≥x_0/2; so η_out=(l_j/l_i)(η_in−η_0)+(1+θ)η_0+O(1), and η_in≥η_0.

(3) *The return map inside γ.* Let t>0 be the distance from E on the section S_2→I', measured into int γ, i.e. away from I'; let η_a be its level (line 1). Passing I' (reference E, case (b) with η_0=η), then I (case (c), η_0=η; the orbit stays near E iff it passes between E and I, i.e. its level η_b on I'→I is >η), then S_1 and M (case (a)), I in the outer corner between E_2 and I (case (c), η_0=η/2, possible iff the level η_d is >η/2), S_2 (case (a)), we get back to the section with the level η_g. Write 𝓔 for terms of absolute value ≤C_lδ_0(η_a+η)+C_{α'}, where C_l depends *only on l* and C_{α'} depends on α', but not on η: in (a)–(c) and in their compositions the terms containing some θ are multiplied only by ratios l_i/l_j, and C_{α'} collects the O(1). (C_l, C_{α'} may change from line to line.) If the orbit passes between E and I, then η_a≥η−𝓔 (because η<η_b=(1+θ)η_a+O(1) if η_a≤η), and

  η_b≥η+(l_2/l_1)(η_a−η)−𝓔, η_c≥η+(l_3/l_1)(η_a−η)−𝓔 (after I), η_d≥η+(l_3/l_1)(η_a−η)−𝓔 (after S_1,M),

so η_d>η/2, and after I and S_2

  η_g ≥ η/2+(l_3/l_2)[η/2+(l_3/l_1)(η_a−η)]−𝓔,

  η_g−η_a ≥ ½(l_3/l_2−1)η+(l_3²/(l_1l_2)−1)(η_a−η)−𝓔.   (4.4)

Both coefficients are positive because l∈Λ. Now choose δ_0 so small that C_lδ_0 is small in comparison with these two coefficients (and with those in (4) below); this choice depends only on l. Then, for the given α', let η be large in terms of C_{α'}. It follows that η_g−η_a≥c_0η>0, c_0=c_0(l), for all t in the domain (0,t_max) of the return map, t_max being given by the incoming separatrix of I. So the return map is defined on (0,t_max) and satisfies R(t)<t; all orbits entering this region tend to γ.

*Separatrices of I.* The outgoing separatrix w of I along I→S_1 has on this section the distance D_I(x_2) from E, i.e. level η+𝓔 (now with η_a replaced by η in the bound for 𝓔), on the side of int γ; after S_1 and M it has level η+𝓔>η/2, so it passes I in the outer corner between E_2 and I, and after I and S_2 its level is ≥η+½(l_3/l_2−1)η−𝓔 on S_2→I'. Then η_b>η, so it is in the domain of R, and ω(w)=γ. The other outgoing separatrix w_2, along I→S_2, has distance D_I(y_1) from E_2, level η/2+𝓔; after S_2 it has level η/2+𝓔<η, after I' level η/2+𝓔<η (case (b), second line). So on the section I'→I it arrives at a distance from E larger than x_2, i.e. on the side of f_23 of the incoming separatrix of I. The arc of w_2 from I to this point, the segment of the section up to the incoming separatrix of I, and the arc of the latter to I form a closed curve bounding a disc ℛ close to Φ_{f_23}, containing Ω_{f_23} and no other singular point. The orbits cross the segment into ℛ; so ℛ is positively invariant and w_2 stays in ℛ after this point. Inside ℛ there is near I only a part of the corner f_23, a hyperbolic sector, so no orbit in the interior of ℛ tends to I for t→+∞; hence I∉ω(w_2) (if I∈ω(w_2)≠{I}, then ω(w_2) would contain an orbit tending to I and an orbit starting in I, both in ℛ; the latter would be w_2 or w, but w_2 is not recurrent and w⊄ℛ). By the Poincaré–Bendixson theorem ω(w_2) is Ω_{f_23} or a closed orbit in ℛ, which does not surround I. So (S2) holds.

*Example.* For l=(3,1,4) the levels of w are, up to 𝓔: η on I→S_1, S_1→M, M→I (this is >η/2), then 5η/2 on I→S_2, S_2→I', then 3η/2 on I'→I (this is >η), and 3η at the second passage of I→S_1; w_2 has the level η/2 on I→S_2, S_2→I' and I'→I (this is <η).

(4) *(S3) by time reversal.* The bijection I↔I', S_1↔S_2, M↔M' maps 𝒢 to 𝒢 with all arrows reversed. It exchanges the lines 1 and 3, the walks (4.2) and (4.3), and the corners f_1↔f_2, f_12↔f_23, outer↔outer. After time reversal the exponents are λ^{−1}, i.e. again (l_i/l_j)(1+θ) with the new incoming line i and outgoing line j. In reversed time E passes first I at the level η+𝓔 (distance D_I(x_2) on I→S_1, line 3), then I' at the level η+𝓔 (distance D_{I'}(x_1) on I'→I, line 2), and E_3 passes I' at the level η/2+𝓔 (distance D_{I'}(z_1) on I'→M', line 2). In (b) and (c) η_out is, up to O(1), a Lipschitz function of (η_in,η_0) with a constant depending only on l; so replacing the reference levels η, η/2 by η+𝓔, η/2+𝓔 changes the results only by terms 𝓔 (with a larger C_l). So all estimates of (3) hold with l_1 and l_3 exchanged: an orbit at the level η_a from E on I→S_1, on the side of int γ', has in reversed time the levels η+(l_2/l_3)(η_a−η) after I, η+(l_1/l_3)(η_a−η) after I', S_2 and M', and η/2+(l_1/l_2)[η/2+(l_1/l_3)(η_a−η)] after the second passage near I' and after S_1, all up to 𝓔; the coefficients ½(l_1/l_2−1) and l_1²/(l_2l_3)−1 are positive as l∈Λ. (Example l=(3,1,4), reversed time, up to 𝓔: the incoming separatrix w' of I' along S_2→I' has the levels η on S_2→I', M'→S_2, I'→M' (>η/2), 2η on S_1→I', I→S_1, 5η/4 on I'→I (>η), 7η/4 at the second passage of S_2→I'; the other one, w'\_2 along S_1→I', has the level η/2 on S_1→I', I→S_1, I'→I (<η).) ∎

### 4.3 Sparkling connections near a point of Σ

Let 𝐃 be the set of α∈𝒜 such that u_α has in U_0 four different points s_1,s_2,m,m' of index −1 with connections s_1→m→s_2, s_1→m'→s_2. Let 𝐁⊂𝐃 (𝐁'⊂𝐃, 𝐂⊂𝐃) be the subset of those α for which such a quadruple can be chosen so that there is in addition, in U_0, a connection from a further point of index −1 to s_1 (from s_2 to a further point of index −1; from s_2 to s_1); "further" means different from s_1,s_2,m,m'. (Near the points considered below the quadruple is unique up to the exchange of m and m'.)

**Proposition 6.** Let α_0∈Σ be sufficiently close to α'. There are arbitrarily small neighbourhoods 𝒩_0 of α_0 with the following properties.

(i) 𝐃∩𝒩_0 is a smooth submanifold of codimension 4 with coordinates (β,ε)∈R^7×R, |β|<r_1, |ε|<r, α_0=(0,0); and 𝐂∩𝒩_0={ε=0}.

(ii) There are continuous functions r>ε_1(β)>ε_2(β)>…>0 and r>ε'\_1(β)>ε'\_2(β)>…>0, tending to 0 uniformly in β, such that 𝐁∩𝒩_0=∪\_n{ε=ε_n(β)}, 𝐁'∩𝒩_0=∪\_n{ε=ε'\_n(β)}.

(iii) For α=(β,ε), ε>0, let ν(α)=#{n: ε_n(β)>ε}, ν'(α)=#{n: ε'\_n(β)>ε}. Then ν(α)→∞ and ν'(α)/ν(α)→φ(α_0) for α→α_0, α∈𝐃, ε(α)>0.

*Proof.* As in Proposition 4, u_α has near α_0 exactly six points of index −1, the hyperbolic saddles S_1,S_2,M,M',I,I'. In this proof *connection* means a connection between two of them. By Proposition 4 we have the notation S_1,S_2,M,M',I,I', γ (attracting), γ' (repelling). Let w (w_2) be the outgoing separatrix of I with ω(w)=γ (the other one), and w' (w'\_2) the incoming separatrix of I' with α(w')=γ' (the other one).

(1) *Which connections are possible for α near α_0.*

(F1) γ is attracting from inside; so there is a closed curve 𝒦⊂int γ near γ, transversal to u_{α_0}, crossed outwards (towards γ), with I inside. It persists for α near α_0. Inside 𝒦 the only saddle is I, and orbits cannot enter int 𝒦 from outside. So a connection ending in I starts in I.

(F2) At α_0, w_2 tends to an antisaddle Ω or to a closed orbit not surrounding I. In both cases, for α=α_0 and for all α near α_0, w_2 enters a positively invariant closed disc ℛ_0(α)⊂int 𝒦 not containing I: in the case of a closed orbit ζ of u_{α_0}, w_2 spirals to ζ from outside, and ℛ_0(α) is bounded by the arc of the separatrix w_2 of u_α between two consecutive intersections with a fixed transversal segment and by the piece of the segment between them; similarly if Ω is a focus or has purely imaginary eigenvalues; if Ω is a node, ℛ_0(α) is a fixed small disc with transversal boundary. (ℛ_0(α)⊂int 𝒦, because at α_0 every orbit crossing 𝒦 tends to γ, while ω(w_2)≠γ; so w_2 and Ω, resp. ζ, lie in int 𝒦, and hence ℛ_0(α) does for α near α_0.) So for α near α_0 a connection from I to another saddle can only be w.

(F3) By time reversal: a connection starting in I' ends in I'; a connection from another saddle to I' can only be w'.

(F4) The six free separatrices leave U_0. So for connections there remain: outgoing separatrices of S_1: two; of S_2,M,M': one each; incoming ones of S_2: two; of S_1,M,M': one each.

Let α∈𝐃 be near α_0. s_1 has connections to two different points other than s_1. By (F2)–(F4) s_1=S_1. s_2 has connections from two different points other than s_2, so s_2=S_2 by (F1),(F3),(F4). m and m' receive a connection from S_1, so they are not I; they have a connection to S_2, so they are not I'. Hence {m,m'}={M,M'}.

Consider small sections across E_1,…,E_4 and E at α_0, and let g_1,…,g_4,ε be the gaps between the corresponding separatrices of the end points (outgoing separatrix of the initial point minus incoming separatrix of the final point). We claim: for α∈𝐃 near α_0, g_1=g_2=g_3=g_4=0. Suppose g_1≠0. If the outgoing separatrix u of S_1 passes M on the side of int γ, then on the section the incoming separatrix of M lies on the outer side of u; followed backwards it passes S_1 in the corner (to M, free (in)), so it leaves U_0 with the free incoming separatrix of S_1, and M has no incoming connection: impossible. If u passes M on the outer side, in the corner (from S_1, free (out)), it leaves U_0, and S_1 has only one outgoing connection left: impossible. The same argument applies to E_3 (corners (free (in), to I') at S_1 and (from I', free (out)) at M'). Suppose g_2≠0. If the outgoing separatrix of M passes S_2 on the outer side (corner (free (out), from I)), it leaves U_0, and M has no outgoing connection: impossible. If it passes on the inner side, the incoming separatrix of S_2 followed backwards passes M in the corner (to I, free (in)) and leaves U_0, so S_2 has only one incoming connection: impossible. Similarly for E_4 (corners (from M', free (out)) at S_2, (to S_2, free (in)) at M'). This proves the claim; conversely g_1=…=g_4=0 implies α∈𝐃.

*The differentials of g_1,g_2,g_3,g_4,ε at α_0 are independent if α_0 is close to α'.* The connections E,E_2,E_3 at α_0 pass near I', I. Up to nonvanishing factors, measuring the gap of E on the section I'→I, that of E_2 on I→S_2 and that of E_3 on I'→M', we have, with signs ± and the distances x_1,x_2',y_1,z_1 at which they pass (all tending to 0 for α_0→α'),

  g_1=b_{S_1M}, g_4=b_{M'S_2}, ε=b_{I'I}±D_{I'}(|b_{S_2I'}|;α)±D_I^{−1}(|b_{IS_1}|;α), g_2=b_{IS_2}±D_I(|b_{MI}|;α), g_3=b_{I'M'}±D_{I'}(|b_{S_1I'}|;α).

By (4.1) the derivatives of the D-terms with respect to the five variables b_{S_1M}, b_{M'S_2}, b_{I'I}, b_{IS_2}, b_{I'M'} tend to 0 for α_0→α' (these variables do not occur in the arguments of the respective D, only as parameters). So the matrix of derivatives of (g_1,g_4,ε,g_2,g_3) with respect to them tends to the unit matrix.

So 𝐃 is near α_0 a submanifold of codimension 4, on which ε is a coordinate. Choose the section τ across E with coordinate t, t=0 on the outgoing separatrix of S_2, t>0 on the side of int γ, and normalise ε to be the coordinate t of the incoming separatrix of S_1 (this may change the sign and size of ε by a nonvanishing factor). So for ε>0 the incoming separatrix of S_1 is on the int γ side of the outgoing one of S_2: orbits near γ can pass to γ' in positive time, and orbits near γ' to γ in negative time; this is the reason why both sequences in (ii) belong to ε>0. Take 𝒩_0 such that 𝐃∩𝒩_0 is a box in coordinates (β,ε). All neighbourhoods and constants in (2)–(5) are chosen after α_0; in particular they are small compared with the distances at which E, E_2, E_3 pass I and I'.

(2) *Return maps on 𝐃.* Let α∈𝐃∩𝒩_0. An orbit through t>ε (t small) passes S_1 on the side of M and, since E_1,E_2 are connections, comes back to τ at the point 𝒫(t−ε;α)>0, where 𝒫 is the composition of the Dulac maps of S_1,M,S_2 and of regular maps (including the passages at positive distances from I' and I). The regular maps fix 0 for every α∈𝐃∩𝒩_0, because E_1,E_2 are connections and t=0 is the separatrix of S_2. So

  𝒫(s)=Θ(s^λ), ∂\_s𝒫=Θ(s^{λ−1}), ∂\_α𝒫=O(s^λ|ln s|), λ=λ(S_1)λ(S_2)λ(M)>1.   (4.5)

An orbit through t<ε passes S_1 on the side of M' and comes back at a point t<0. If ε<0, then the orbit of the outgoing separatrix of S_2 (t=0>ε) has on τ only points t≥0>ε, as long as it stays near γ, and it does stay there or near the attractor between γ and 𝒦; if ε>0, it (t=0<ε) comes back with t<0, again and again, or leaves the neighbourhood of γ' inwards through the curve corresponding to 𝒦 by time reversal, which it cannot recross. In both cases it does not meet the incoming separatrix of S_1 (t=ε). So 𝐂∩𝒩_0={ε=0}, and (i) is proved.

(3) *𝐁.* By (1) a further point with a connection to S_1 is I, and the connection is w. For α near α_0 the separatrix w crosses 𝒦 and then τ. Choose t_0>0 so small that 𝒫(s)≤s/2, ∂\_s𝒫(s)≤1/16, |∂\_α𝒫|≤1/16 for 0<s≤t_0, and let x_0(α)∈(0,t_0) be one of the first intersections of w with τ. Define x_{j+1}=𝒫(x_j−ε;α) as long as x_j>ε. We have |∂\_εx_{j+1}|≤(1/16)(|∂\_εx_j|+1)+1/16; so, replacing x_0 by a later intersection x_k, k fixed, and 𝒩_0 by a smaller neighbourhood, we may assume |∂\_εx_j|≤1/4 for all j≥0. If x_j<ε, then w passes S_1 on the other side and has afterwards only intersections t<0 with τ near E. So α∈𝐁 iff x_n(α)=ε for some n (n≥1 if 𝒩_0 is small); for ε≤0 this does not happen, as x_n>0.

Fix β. On the set J_n of ε∈(0,r) with x_j>ε for all j<n the function x_n−ε is defined, and its derivative is ≤−3/4. J_1=(0,r) for small r. If x_n−ε has a zero ε^{(n)} in J_n, it is unique and J_{n+1}=(0,ε^{(n)}); otherwise J_{n+1}=J_n. Near ε=0 we have x_n−ε>0. If ε^{(n)} exists, then x_{n+1}=𝒫(x_n−ε)→0 for ε→ε^{(n)}, so x_{n+1}−ε has a zero in J_{n+1}. As x_{j+1}≤x_j/2, the zeros exist from some n on, and they tend to 0. By the implicit function theorem they are continuous in β. The zeros for β=0, and those for 𝐁' in (5) below, form discrete subsets of (0,r); replace r by a smaller value which is not in these two sets, and then decrease r_1. Then the zeros with ε<r are graphs over the whole ball |β|<r_1 (the first one, and with it all the following ones, exists for all these β). Numbering them gives (ii) for 𝐁, and in the same way for 𝐁'.

(4) *Asymptotics.* Let α=(β,ε), ε>0 and let n be the number with x_j>ε for j≤n, x_{n+1}≤ε. Then n−ν(α) is bounded. For j≤n−1 we have x_j−ε≥x_j−x_{j+1}≥x_j/2, so ln(1/x_{j+1})=λ ln(1/x_j)+O(1), and if t_0 is small, ln(1/x_n)=λ^nΘ(1). From ε<x_n we get ln(1/ε)≥cλ^n. If x_n≥2ε, then ε≥x_{n+1}=𝒫(x_n−ε)≥cx_n^λ; so in any case ln(1/ε)≤Cλ^{n+1}. Hence

  ln ln(1/ε)=ν(α)·ln λ(α)+O(1), λ(α)=λ(γ)(α)→λ(γ)(α_0).   (4.6)

(5) *𝐁'.* Reverse time. γ' is attracting from inside for the reversed flow (λ(γ')^{−1}>1), the coordinate y=ε−t on τ is positive on the side of int γ', the incoming separatrix of S_1 is at y=0, and the outgoing one of S_2 at y=ε. So the situation is the same, with the same sign of ε, I' instead of I and w' instead of w; the result is (ii) for 𝐁' and

  ln ln(1/ε)=ν'(α)·|ln λ(γ')(α)|+O(1).   (4.7)

(4.6),(4.7) give (iii). ∎

## 5. Proof of part (iii) of the Theorem

Let V,Ṽ∈𝔉 be moderately equivalent, in the form (1.2); objects belonging to Ṽ carry a tilde. By (E3) there are closed discs 𝔻={N≤N_\*}⊂U∩U_0 (N_\*>0 small) and 𝔻̃⊂Ũ_0 around O, Õ such that for small α: H_α(𝔻)⊂Ũ_0, H_α^{−1}(𝔻̃)⊂U_0 (defined there), K_α⊂int 𝔻, K̃\_{h(α)}⊂int 𝔻̃. H_α(U) is open, and an orbit of u_α which stays in 𝔻 for all times is mapped to an orbit staying in the compact set H_α(𝔻)⊂H_α(U), hence to a complete orbit of ũ_{h(α)} in Ũ_0; the same holds for half-orbits, and for H_α^{−1}. By Lemma 2 all singular points, connections, polycycles, closed orbits of u_α in U_0, and the bounded domains surrounded by them, are in K_α; so H_α maps them to objects of the same kind of ũ_{h(α)} in Ũ_0, and conversely H_α^{−1} maps those of ũ_{h(α)} to those of u_α. H_α also preserves the number and type of sectors of singular points, their index (see 1.5), the ω- and α-limit sets of half-orbits in 𝔻, and the interiors of Jordan curves in 𝔻. The sets 𝐓,𝐓',Σ,𝐃,𝐁,𝐁',𝐂 are defined in these terms (the half-orbits in (S2), (S3) lie in the interiors of γ, γ'). Therefore, near α=0,

  h(𝐓)=𝐓̃, h(𝐓')=𝐓̃', h(Σ)=Σ̃, h(𝐃)=𝐃̃, h(𝐁)=𝐁̃, h(𝐁')=𝐁̃', h(𝐂)=𝐂̃.   (5.1)

**Lemma 12.** Let d be small, let α'∈𝐓' be sufficiently close to α_T(d) and α_0∈Σ sufficiently close to α', so that Propositions 2, 4 and 6 apply to α',α_0 for the family V and, by the continuity of h, to h(α'),h(α_0) for Ṽ. Then φ̃(h(α_0))=φ(α_0).

*Proof.* Let α̃\_0=h(α_0). (If α' or h(α') is of type X\*, we use the mirror images of the propositions.) Choose a box 𝒩̃ for α̃\_0 as in Proposition 6, and a box 𝒩 for α_0 with h(𝐃∩𝒩)⊂𝐃̃∩𝒩̃. Let 𝒩^+=𝐃∩𝒩∩{ε>0}, similarly 𝒩̃^+. 𝒩^+ is connected and does not meet 𝐂; so ε̃∘h has constant sign on it, and since 𝐁∩𝒩^+≠∅ and 𝐁̃∩𝒩̃⊂{ε̃>0}, h(𝒩^+)⊂𝒩̃^+. Fix α_\*∈𝒩^+. Every α∈𝒩^+ can be joined to α_\* in 𝒩^+ by a path that meets 𝐁 at most |ν(α)−ν(α_\*)|+2 times (the hypersurfaces ε=ε_n(β) are disjoint graphs, and the regions between consecutive graphs are connected). Its image in 𝒩̃^+ meets 𝐁̃ equally often, and ν̃ changes by at most 1 (counting a point of 𝐁̃ itself) at each meeting; so ν̃(h(α))≤ν(α)+C. Applying this to h^{−1} and a box 𝒩̃\_1⊂𝒩̃ for α̃\_0 with h^{−1}(𝐃̃∩𝒩̃\_1)⊂𝐃∩𝒩 we get ν(α)≤ν̃(h(α))+C for α∈𝒩^+ close to α_0 (replacing a box by a smaller one changes the counting function near α̃\_0 by a bounded amount). So ν̃∘h−ν is bounded near α_0, likewise ν̃'∘h−ν', and since ν,ν'→∞, Proposition 6 (iii) gives φ(α_0)=limν'/ν=limν̃'∘h/ν̃∘h=φ̃(α̃\_0). ∎

*End of the proof.* For small d let α_T(d)∈𝐓 be the point of Proposition 1. By (5.1) and Proposition 1, h(α_T(d))=α̃\_T(d̃) with d̃=d̃(d)→0 for d→0. By Proposition 3 there are α_j∈𝐓' of type X with α_j→α_T(d), j→∞. Then h(α_j)∈𝐓̃', h(α_j)→α̃\_T(d̃), and after passing to a subsequence all h(α_j) are of type X, or all of type X\*. By Proposition 5 (its hypothesis holds for small d and j≥j(d), because δ_0 depends only on l) there are α_{jk}∈Σ, α_{jk}→α_j for k→∞; then h(α_{jk})∈Σ̃ converges to h(α_j), and by Lemma 12, φ(α_{jk})=φ̃(h(α_{jk})) for k≥k(j). (The order of the choices is: d, and neighbourhoods of α_T(d) and α̃\_T(d̃) in which Propositions 2–5 apply; then j≥j(d), so that α_j and h(α_j) lie in them; then k≥k(j), so that Propositions 4 and 6 apply at α_{jk} and h(α_{jk}).) By Proposition 4 and continuity of the exponents, for k→∞ the left side tends to (a_{S_1}+a_{S_2}+a_M)/|a_{S_1}+a_{S_2}+a_{M'}| at α_j, and the right side to the same expression for ũ at h(α_j). Now let j→∞ and then d→0. By (3.2) the left side tends to A_1/A_2, and the right side to Ã_1/Ã_2 in the case of type X and to Ã_2/Ã_1 in the case of type X\* (for a sequence d→0 one of the cases occurs infinitely often). So A_1/A_2∈{Ã_1/Ã_2, Ã_2/Ã_1}, i.e. m(V)=m(Ṽ). ∎

## 6. Conditions, checks, relation to the literature

### 6.1 All openness and genericity conditions, and how each is verified

*Assumptions on the family* (they define 𝔉; there are no others):

| condition | type | verification |
|---|---|---|
| c_1<c_2<c_3 (three different invariant parabolas of the principal part), l_i>0 | open condition on the principal part of v_0 | read off from v_0; for the example below c=(0,1,3), l=(3,1,4) |
| l∈Λ: l_3²>l_1l_2, l_1²>l_2l_3 | two strict inequalities (they imply l_2<l_1, l_2<l_3) | for l=(3,1,4): 16>3, 9>4 (integers) |
| (B): transversality of the family to the class (A) | a 15×15 determinant ≠0 | for the example: determinant ±2774, computed exactly; the sign depends on the order of rows and columns (`code/check_algebra.py`) |

*Transversality and nondegeneracy statements used in the proof*, roughly in the order of the text. They are proved for every family in 𝔉; none of them is an additional hypothesis and none is verified numerically:

| statement | where proved |
|---|---|
| the group directions ∂\_x, x∂\_y, ∂\_y act with rank 3 modulo degree ≥3 (so the codimension is 12) | 1.2: equivalent to p_1²≠4Lp_2, true because G(c_1)>0>G(c_2) and G(c_3)>0 |
| the three monomials omitted in N_1,…,N_12 (degrees 1,2,2) can be chosen complementary, for v_0 and also for v\* | Lemma 1; 2.1 (triangular form with respect to the degree) |
| G has two different real roots g_1,g_2, and H(g_i)≠0 (so the multiplicity of v_0 at O is 10) | 1.1: G(c_1)>0>G(c_2) and G(c_3)>0; H(g_i)=F(g_i)≠0, because g_i is none of the c_j (Lemma 3) |
| zeros of the angular equation are simple, radial and angular rates have opposite signs; the direction x=0 is not characteristic | Lemma 2: F'(c_i)=−2LG(c_i)/l_i; −2yP\*=−2Ly³ on x=0 |
| ∂\_y²P≥L on U_0 (so the two points p,q have different abscissae) | 2.1: L>0, N_0 and 𝒜 small |
| Ψ_0 is a global diffeomorphism | 2.1: derivative at 0 invertible, compatible with dilations |
| the quadratic parts at p and q have no common factor, three simple invariant lines and six hyperbolic sectors | 2.1 (multiplicity exactly 4), 2.2 (ψ has no critical points because the index is −2; three simple roots of n_p, n_q, which alternate with those of G_p, G_q), Prop. 1 (c): residues close to l_i>0 |
| the 15 interpolation conditions at (0,0), (1,0) are independent | 2.4, Lemma 5 |
| the zeros (0,c_i), (1,c_i) of the strip system (2.11) are hyperbolic saddles | 2.4: G(c_i)≠0, F'(c_i)≠0 |
| the three gaps Δ_i of the double eye have independent derivatives | Lemma 6: k_i=−4^{L/l_i}∫\_0^1\|Z\|^{L/l_i−1}dX/G(c_i)≠0, convergent because L/l_i>1 |
| (Sk1)–(Sk3) hold for Θ and for Sk(α), α∈𝐓' near 𝐓 | Prop. 1; 3.2 and 3.4 |
| the saddles are hyperbolic, the antisaddles simple | index and multiplicity count (Lemma 3, 2.1, 3.2) |
| the vertices of a limit triangle are not collinear and the antisaddle lies in the open triangle | Lemma 8 |
| the zeros of the limit fields that are not antisaddles have no elliptic sectors | 1.5 (*No elliptic sectors*), Lemma 9 (3): nonzero 1-jet, multiplicity ≤3 and index ≤0 |
| in the limit of small triangles the sides are straight, the saddles are hyperbolic with exponents l_i/l_j | Lemmas 8, 9 |
| the six free separatrices of points of 𝐓' near 𝐓 leave U_0 | 3.4, from Lemmas 7 and 9 |
| the critical points p(α), q(α) of the first component of u_α, α near α_T(d), are nondegenerate | Prop. 3 (1), from 2.2: G_p and G_q have two different real roots |
| (d,β^p,β^q,e) are coordinates near α_T(d); (d,ε_p,ε_q,ŵ^p,ŵ^q,e) are coordinates near points of 𝐓' close to α_T(d) | Prop. 3 (1): 15 independent interpolation conditions; Prop. 3 (2): implicit function theorem for (3.5) |
| r_1≠r_2 and j_k≠0 in Lemma 10, χ>1 in Lemma 11 | there: simple invariant directions, integrand of constant sign, l_i>0 |
| the nine gaps at points of 𝐓' near 𝐓 are independent | Lemmas 10, 11, Prop. 3 (4),(5) |
| the six exponents differ from l_i/l_j by less than δ_0(l) | Prop. 2 and Prop. 1 (c), for small d and α'∈𝐓' close to α_T(d) |
| λ(γ)>1>λ(γ') and one winding separatrix for each of γ,γ' | (3.4) and Prop. 5, from l∈Λ |
| the five gaps g_1,…,g_4,ε at points of Σ near 𝐓' are independent | Prop. 6 (1) |

The antisaddles may be nodes, foci or of centre type, and the closed orbits in (S2), (S3) may be non-hyperbolic; no condition is needed for them.

Since the only numerical conditions are the ones of the first table, no interval arithmetic is needed.

*Smallness conditions.* The words "small", "close" and "large" are used in this order of choices: l determines δ_0 (Proposition 5), the family determines N_0, C_0, 𝒜, d_0 (section 2); then d<d_0, small also in terms of δ_0; then α'∈𝐓' close to α_T(d); then η large, which gives points of Σ close to α'; then α_0∈Σ close to α'; then the box 𝒩_0 at α_0 (with r outside two discrete sets, Prop. 6 (3)). Each choice depends on the previous ones. No uniformity with respect to d, α' or α_0 is needed, because the limits at the end of section 5 are iterated (first α_0→α', then α'→α_T(d), then d→0). The only constant that must not depend on d and α' is δ_0 in Proposition 5; it depends only on l.

### 6.2 What is used of the equivalence

Only (E1)–(E3), i.e. items 2 and 4 of [GI, Definition 2.11]. The joint continuity of **H** on separatrices, cycles and on the boundary of the limit sets (item 5) is not needed, and no continuity of H_α with respect to α at α≠0 is used: at the points α_T(d), α', α_0 ≠0 only the topological structure of the single fields and the continuity of h enter. So the invariant is forced already by the weaker relation.

*Proof of (E3) from the formulation in the problem statement*, where every H_α is a homeomorphism between neighbourhoods of the two equilibria and **H**, **H**^{−1} are continuous at (0,O), (0,Õ). First, H_0(O)=Õ: this is item 3 of the cited definition. (It is automatic if the representative of the germ V is defined on a neighbourhood of O in which O is the only singular point of v_0, which exists by Lemma 2 for α=0: H_0 maps singular points to singular points, and its image contains Õ.) So continuity of **H** at (0,O) gives the statement on **H**^{−1}(𝒱). Shrinking U we may assume that U is open; let 𝒰_α=H_α(U). 𝒰_α is open by invariance of domain, and Õ∈𝒰_α for small α, because H_α^{−1}(Õ), which is defined by assumption, tends to O. Suppose that points (α̃\_n,x̃\_n)→(0,Õ) are outside **H**(𝒱), and let α_n=h^{−1}(α̃\_n). For large n we have x̃\_n∉𝒰_{α_n}, since otherwise H_{α_n}^{−1}(x̃\_n)→O by the continuity of **H**^{−1} at (0,Õ), and (α̃\_n,x̃\_n)∈**H**(𝒱). When a point runs along the segment from Õ to x̃\_n towards the first point outside 𝒰_{α_n}, its image under H_{α_n}^{−1} leaves every compact subset of U. So there are y_n∈𝒰_{α_n} on these segments such that H_{α_n}^{−1}(y_n) is outside a fixed neighbourhood of O; but y_n→Õ, which contradicts the continuity of **H**^{−1} at (0,Õ).

### 6.3 An explicit family

c=(0,1,3), l=(3,1,4):

  x˙ = 8y²−19x²y+9x⁴ + α_1+α_2x+α_3y,

  y˙ = 26xy²−30x³y + α_4+α_5x+α_6x²+α_7x³+α_8x⁴+α_9y+α_10xy+α_11x²y+α_12y².

The local family at (0,O) belongs to 𝔉 (check of (B): determinant ±2774); m=|ln( ln(16/3)/ln(9/4) )|=0.724775…. For this family the curve 𝐓 of Proposition 1 is explicit (`code/check_example.py`, exact): for δ=(d/2)²>0

  α_1=−657δ²/361, α_3=73δ/19, α_5=−1836δ²/361, α_7=540δ/19, α_10=−366δ/19, all other α_j=0;

the field then has the invariant parabolas y=18δ/19+c_i(x²−δ), i=1,2,3, which meet in the two points p,q=(∓√δ, 18δ/19) with zero 1-jet and with residues exactly 3:1:4, and the two simple antisaddles (0, (−73±19√73)δ/304), one in each bounded face (multiplicities 4+4+1+1=10). Points of 𝐓' are obtained, e.g., from the fields Σ_il_iΠ_{j≠i}(y−g_j(x))·(1,g_i'(x)) with three invariant parabolas y=g_i(x), g_i''=2c_i, for which g_1−g_2 and g_2−g_3 have two real roots each and these interlace. The parabolas then meet pairwise in six points; these are the six saddles, and the nine arcs between neighbouring ones on the parabolas are the connections (type X if the smallest of the four roots belongs to g_1−g_2, otherwise type X\*; these fields have the first integral Π|y−g_i(x)|^{l_i}, so the exponents of the six saddles are exactly the right hand sides of (3.2), for type X\* with 1 and 3 exchanged, with l in place of l^p,l^q; check for ten examples, including the position of the four antisaddles: `code/check_three_parabolas.py`). By part (i) of the Theorem every family C^6-close to it has exactly one nearby point of the same class; m varies continuously and is not constant: e.g. replacing l by (3,1,3) gives m=0 and l=(3/2,1,17/10) gives m=0.849975….

### 6.4 Computations

1. `code/check_example.py` (exact, sympy): the closed form of 𝐓 for the example in 6.3, residues, multiplicities and antisaddles; `code/check_three_parabolas.py` (identities exact, signs of algebraic numbers decided with 30 to 40 digits): the remark on points of 𝐓' in 6.3. `code/check_graph.py` (signs and orders decided with 30 digits): the combinatorial data of 3.2, 3.4 and 4 (cyclic orders of the separatrices, corners, faces and their orientations, free separatrices, computed from explicit fields; the closed walks (4.2), (4.3) as the only ones with the given winding numbers; the corners used in Proposition 6 (1); the time-reversal symmetry used in Proposition 5 (4)). `code/check_algebra.py` (exact, sympy, about 10 s): the algebraic identities (1.1), (2.1), (2.5)–(2.7), (2.10), (2.11), (3.1)–(3.4), (4.4) and those in the proofs of Lemmas 4, 6, 8, 10, 11, of (4.1) and of the level formulas (a)–(c) in Proposition 5; the levels in the example l=(3,1,4) there; the rank statements of Lemma 1, Lemma 5 and Lemma 10 (symbolically, for all l_i>0); condition (B) and the multiplicity 10 in Lemma 3 for the example; the table (3.2) from the graph 𝒢.
2. `code/check_T_combos.py`: the case analysis of Lemma 4 by enumeration (108 combinations, none survives).
3. *Numerical illustration of Propositions 1–3 with terms of higher degree (not part of the proof).* `code/check_double_eye.py` and `code/check_triangles.py` use the rescaled field u_d=v\*+Σβ_kN_k+dR_1+d²R_2 (c=(−1,0.3,1.4), l=(3,1,4), d playing the role of the scale in (1.3); here N_k runs through all 15 monomial fields of degree ≤2, because p=(0,0), q=(1,0) are fixed instead of using the group G₃; R_1=(0.7x⁵−1.1x³y+0.9xy²)∂\_x+(−0.8x⁶+0.6x⁴y+1.2x²y²−0.7y³)∂\_y of degree 4, R_2=(−0.5x⁶+0.4x²y²+0.8y³)∂\_x+(0.9x⁷+0.5x³y²−0.6xy³)∂\_y of degree 5). First the double eye is computed (12 affine conditions and Δ=0; max|Δ_i|<10^{−13}, |e|/d between 0.88 and 1.06); then, near it, points of 𝐓' with triangles of size ∼ε (all nine gaps <3·10^{−12}). The exponents at 𝐓' differ from the limits (3.2) by O(ε); the ratio (a_{S_1}+a_{S_2}+a_M)/|a_{S_1}+a_{S_2}+a_{M'}| behaves as the proof says:

   | d | residues at p (l_2=1) | residues at q (l_2=1) | ratio at 𝐓', ε=0.04 / 0.02 / 0.01 | limit ε→0 from (3.2) |
   |---|---|---|---|---|
   | 0.10 | 3.284, 4.372 | 3.397, 4.492 | 1.8741 / 1.8737 / 1.8735 | 1.8732 |
   | 0.05 | 3.147, 4.194 | 3.210, 4.264 | 1.9543 / 1.9542 / 1.9541 | 1.9541 |
   | 0.02 | 3.060, 4.079 | 3.086, 4.109 | 2.0162 / 2.0162 / 2.0162 | 2.0162 |
   | 0 | 3, 4 | 3, 4 | — | A_1/A_2=2.0643 |

   `code/check_melnikov.py` compares the formula of Lemma 6 for ∂Δ_i/∂e_j with difference quotients (all nine entries agree within 4·10^{−9}); `code/check_dulac.py` tests the normal form and the estimates in the proof of (4.1) in an example.

4. *Numerical illustration of Proposition 5 (not part of the proof).* `code/run_hidden_pair.py` integrates, with 200-bit Taylor arithmetic, the field Σ_il_iΠ_{j≠i}(y−g_j(x))·(1,g_i'(x)) with g_1=0, g_2=x²−3x, g_3=2x²−10x+10 (a point of 𝐓', see 6.3), to whose second component a combination of the nine monomials 1,x,x²,x³,x⁴,y,xy,x²y,y² is added; its coefficients (final values in `code/hp_a.json`, `hp_b.json`, `hp_c.json`) are found by a Newton–Broyden iteration such that the nine gaps have the values prescribed in the proof of Proposition 5. Then the separatrices of I and I' are followed. The table gives −ln(distance to E) on the sections S_2→I' and I'→I for the winding separatrix w after its first turn, and the prediction of the level formulas (which neglects bounded terms); the number on I'→I has to be larger than the bound η/l_2, for then w passes between E and I, as it must (condition η_b>η in the proof of Proposition 5; l_2=1 in the table).

   | l | η | residual of the nine gaps | w on S_2→I' (predicted) | w on I'→I (predicted) | bound η/l_2 | other separatrix |
   |---|---|---|---|---|---|---|
   | (3,1,4) | 40 | 10^{−45.9} | 41.2 (33.3) | 67.8 (60) | 40 | trapped |
   | (4,1,3) | 40 | 10^{−44.0} | 23.3 (20) | 52.8 (50) | 40 | trapped |
   | (3/2,1,17/10) | 80 | 10^{−44.4} | 73.6 (72) | 100.2 (98.7) | 80 | trapped |

   In all three cases of the table the same holds for the incoming separatrices of I' in reversed time (logs `code/hp_a.log`, `hp_b.log`, `hp_c.log`).

5. *Numerical illustration of Propositions 5 and 6 (not part of the proof).* `code/run_sparkling.py` computes, as in item 4, a point α_0 at which the nine gaps have the values prescribed in the proof of Proposition 5, and follows w and w'. Then it keeps E_1,…,E_4, breaks E by a gap ε on the section I→S_1 (sign as in Proposition 6) and computes the values ε_n and ε'\_n for which w, resp. w', is a connection after n turns along γ, resp. γ'. Examples, both with l=(3/2,1,17/10): (a) the field of item 4, η=30; (b) the family of item 3 with its c, R_1, R_2, hence with terms of higher degree, for d=0.05, near a point of 𝐓' with triangles of size 0.1 (found by `code/local_model.py`), η=60; here the nine parameters are coordinates along nine orthonormal directions in the space of the 15 coefficients β_k. The computation uses at most 620 and 800 bits; the residuals of the nine gaps are 10^{−179} and 10^{−231}. In both cases w follows the walk of γ and, in reversed time, w' the one of γ' for all computed turns. For each value found, w (w') passes S_1 (S_2) on different sides for ε_n(1±10^{−6}) (for ε'\_n(1±10^{−6})); for ε=−ε_1 both separatrices keep their walks during the first four turns, as they should. In the approximation ln(1/𝒫(s))=λ ln(1/s)+const, and if ε is neglected against the distances from E at the earlier turns, the differences of successive values ln(1/ε_n) form a geometric progression with ratio λ(γ), those of ln(1/ε'\_n) one with ratio λ(γ')^{−1}; this is what one sees:

   | example | sequence | values for n=1,2,… | ratios of successive differences | λ(γ), resp. λ(γ')^{−1}, at α_0 |
   |---|---|---|---|---|
   | (a) | ln(1/ε_n) | 26.51, 44.07, 77.91, 143.11, 268.73 | 1.9267, 1.9267, 1.9267 | 1.9267 |
   |  | ln(1/ε'\_n) | 22.89, 29.47, 38.18, 49.70, 64.96, 85.15, 111.88, 147.25, 194.07, 256.04 | 1.3236, 1.3238, 1.3236, 1.3236, 1.3236, 1.3236, 1.3236, 1.3236 | 1.3236 |
   | (b) | ln(1/ε_n) | 49.10, 83.38, 152.30, 290.87 | 2.0106, 2.0106 | 2.0106 |
   |  | ln(1/ε'\_n) | 48.79, 61.49, 79.54, 105.20, 141.66, 193.50, 267.18, 371.90 | 1.4214, 1.4214, 1.4214, 1.4214, 1.4214, 1.4214 | 1.4214 |

   The exponents at α_0 give φ(α_0)=2.3395 in (a), where A_1/A_2=2.3396, and 1.9863 in (b), where the limit from (3.2) for this d is 1.9865 (it tends to A_1/A_2 only for d→0). (The numbers ν, ν' themselves have the ratio φ only in the limit ln ln(1/ε)→∞, which is approached very slowly.) A second, independent program (`code/verify_sparkling.py`: other arithmetic, own integrator, own treatment of the saddles and separatrices) confirmed in both examples the nine gaps at α_0 and the numbers ln λ(γ), ln λ(γ'); it also shows that w_2 and w'\_2 are trapped in f_23 and f_12, so that α_0∈Σ; and it confirmed the change of side at all 27 values of the table (for the last one, ε'\_8 of (b), the faster form `code/verify_adaptive.py` was used, in which the working precision follows the distances from the separatrices). (Logs and data: `sp_a.log`, `sp_b.log`, `sp_a.json`, `sp_b.json`, `verify_sparkling.log`, `verify_adaptive.log` in `code/`.)

6. `code/make_figures.py` draws Figure 1, `code/make_figures2.py` Figures 2 and 3.

### 6.5 Relation to the literature

The question is the last "Problem" of [IKS, subsection "Numeric and functional invariants in local and semilocal bifurcations"]: "may numeric or functional invariants occur in the moderate topological classification of families of vector fields in a neighborhood of a singular point?" The authors expect "hidden" sparkling saddle connections to appear in unfoldings of complex singular points. The theorem confirms this for numerical invariants, with 12 parameters. (For *strong* equivalence, where **H** has to be a homeomorphism in (α,x), it is known that already "families with very simple bifurcations may have numerical … and functional … invariants", see the remark after the definition of moderate equivalence in [GI] and the references there; the question concerns the weaker moderate equivalence.)

Taken from the literature: the invariance mechanism — a broken connection common to an attracting and a repelling polycycle, each with a winding separatrix, produces two sequences of sparkling connections whose relative density is a ratio of logarithms of characteristic numbers — and the estimates (4.1) are from [IKS] (a short proof of (4.1) is included in section 4). That such connections may be "hidden", i.e. appear between saddles born from the degenerate object itself, is an expectation stated in [IKS] after the Problem quoted above. For semilocal families it has been confirmed: according to the abstract of [I], Dukov and Ilyashenko [DI] constructed a hyperbolic polycycle with five vertices whose bifurcations in an arbitrarily narrow neighbourhood have a numeric invariant, and [I] constructs one with nine edges having a functional invariant in an open set of nine-parameter families. (I could read only the abstracts and the reference lists of [I] and [DI]; I do not know how close their polycycles are to the pair γ,γ' used here.)

New here, as far as I know: the treatment of the difficulty specific to local families, where the characteristic numbers of the saddles are functions of the parameters and have a limit only along suitable strata. This comprises the class 𝔉, the rigid stratum 𝐓 on which the vertices are determined by the principal part, the rigidity and transversality of 𝐓', and the hidden pair near it.

*Search for newer work* (30 and 31 December 2026): the complete arXiv lists of the submissions to math.DS (371) and math.CA (221) since 17 December 2026, as available on 31 December at 04:23 UTC (the newest are of 30 December), looked through by title, and author/phrase searches (Ilyashenko, Goncharuk, Kudryashov, Minkov, Shilin, Dukov; "local families", "moderate equivalence", "numeric invariants", "sparkling"). The lists of the 19 papers citing [IKS] and of the 12 papers citing [GI] in Semantic Scholar were also looked through by title; no paper citing [I] is listed there. The recent papers found, arXiv:2511.03062, arXiv:2603.05753, arXiv:2605.12636, arXiv:2510.07036, concern global or semilocal families; none treats moduli of local families at an equilibrium. The recent publications of the six authors named above that are listed in Semantic Scholar, among them journal articles without an arXiv version, were looked through by title as well; no title points to this question. The singular points that occur in generic two-parameter families are described in arXiv:2410.11465; invariants of local families are not discussed there. The survey [GI2] compares the definitions of equivalence by many examples; only its abstract and reference list were accessible to me, and they do not mention local families.

### 6.6 Limitations

- k=12 is what this construction needs; nothing is claimed about the smallest possible k.
- One numerical modulus is obtained; functional invariants are not discussed. (By Proposition 3 and the mirror symmetry there are points of 𝐓' of both types, X and X\*, arbitrarily close to α_T(d). For fixed small d let r(d), resp. s(d), be the limit of φ which one gets as at the end of section 5 by passing through points of type X, resp. X\*. The argument given there suggests that h respects the pair {r(d),s(d)} up to a change of the parameter d; whether the plane curve d↦(r(d),s(d)) gives a functional invariant is not investigated here.)
- The condition l∈Λ is used in Proposition 5 and, through (3.4), in Propositions 4 and 6; for all inequalities reversed the same method should work, but this is not claimed.
- It is not claimed that m=|ln(A_1/A_2)| is a complete invariant; only the unordered pair {A_1/A_2, A_2/A_1} is shown to be invariant.

## References

[GI] N. Goncharuk, Yu. Ilyashenko, *Large bifurcation supports*, arXiv:1804.04596v3, <https://arxiv.org/abs/1804.04596> (Definition 2.11: moderate equivalence in neighbourhoods of closed sets).

[IKS] Yu. Ilyashenko, Yu. Kudryashov, I. Schurov, *Global bifurcations in the two-sphere: a new perspective*, arXiv:1506.06797v2, <https://arxiv.org/abs/1506.06797>; Invent. Math. 213 (2018), 461–506 (the question; Lemma 5; the mechanism of the common broken edge). The numbers of definitions and lemmas refer to these arXiv versions.

[I] Yu. Ilyashenko, *Functional invariants in semilocal bifurcations*, Regul. Chaotic Dyn. 30 (2025), 618–627, <https://doi.org/10.1134/S1560354725040112> (abstract and reference list only).

[DI] A. Dukov, Yu. Ilyashenko, *Numeric invariants in semilocal bifurcations*, J. Fixed Point Theory Appl. 23 (2021), article 3, <https://doi.org/10.1007/s11784-020-00837-x> (abstract and reference list only).

[GI2] N. B. Goncharuk, Yu. S. Ilyashenko, *Various equivalence relations in global bifurcation theory*, Proc. Steklov Inst. Math. 310 (2020), 78–97, <https://doi.org/10.1134/S0081543820050065> (abstract and reference list only).

Also opened (context, not used in the proof): D. A. Filimonov, Yu. S. Ilyashenko, *Singular points in generic two-parameter families of vector fields on 2-manifold*, arXiv:2410.11465v2; N. Goncharuk, Yu. Kudryashov, N. Solodovnikov, *New structurally unstable families of planar vector fields*, arXiv:1908.02693v1; N. Goncharuk, Yu. Kudryashov, *Families of vector fields with many numerical invariants*, arXiv:2003.01269v2; the same authors, *Bifurcations of the polycycle "tears of the heart": multiple numerical invariants*, arXiv:1808.07459v3; Yu. Ilyashenko, S. Minkov, I. Shilin, *New numerical invariants of an unfolding of a polycycle "Tears of the Heart"*, arXiv:2511.03062v2; the same authors, *Diophantine "Tears of the Heart"*, arXiv:2603.05753v1; A. Dorovskiy, *Bifurcations and structural stability of generic PC-HC families*, arXiv:2605.12636v1; T. Bakiev, Yu. Ilyashenko, *Disconnected large bifurcation supports and Cartesian products of bifurcations*, arXiv:2510.07036v1.

Standard facts. For the following ones the statement used here was compared with the Wikipedia article (opened 30 December 2026): Malgrange's preparation theorem, algebraic version (<https://en.wikipedia.org/wiki/Malgrange_preparation_theorem>); Hadamard's lemma (<https://en.wikipedia.org/wiki/Hadamard%27s_lemma>); the Poincaré–Bendixson theorem (<https://en.wikipedia.org/wiki/Poincar%C3%A9%E2%80%93Bendixson_theorem>); Brouwer's fixed point theorem (<https://en.wikipedia.org/wiki/Brouwer_fixed-point_theorem>); invariance of domain (<https://en.wikipedia.org/wiki/Invariance_of_domain>); the definition of the fixed point index (<https://en.wikipedia.org/wiki/Fixed-point_index>); Bézout's theorem in the affine form with multiplicities, for two quadratic polynomials without common factor (<https://en.wikipedia.org/wiki/B%C3%A9zout%27s_theorem>); the implicit function theorem (<https://en.wikipedia.org/wiki/Implicit_function_theorem>); Nakayama's lemma, used in Lemma 3 together with the preparation theorem (<https://en.wikipedia.org/wiki/Nakayama%27s_lemma>); Sard's theorem, used in the form that almost every line is transversal to a given smooth curve (<https://en.wikipedia.org/wiki/Sard%27s_theorem>); existence of a C^r centre manifold (<https://en.wikipedia.org/wiki/Center_manifold>); Euler's formula for plane graphs (<https://en.wikipedia.org/wiki/Planar_graph>); Liouville's formula and Grönwall's inequality, used in the proof of (4.1) (<https://en.wikipedia.org/wiki/Liouville%27s_formula>, <https://en.wikipedia.org/wiki/Gr%C3%B6nwall%27s_inequality>).

The decomposition of a neighbourhood of a singular point that is neither a centre nor a focus into finitely many sectors (needed for the quadratic fields in Lemma 9) is [GI, Theorem 2.3]; the theorem is formulated there, with references to textbooks, for smooth fields satisfying the Łojasiewicz inequality at their singular points. A polynomial field P∂\_x+Q∂\_y with isolated singular points satisfies it, by the inequality for the analytic function P²+Q² (<https://en.wikipedia.org/wiki/%C5%81ojasiewicz_inequality>, opened 30 December 2026).

Used as textbook facts without a source that was opened: smooth dependence of hyperbolic saddles and of their separatrices on parameters; the monotonicity of successive intersections of an orbit with a transversal; Bendixson's index formula 1+(e−h)/2 and the rotation of a field in a hyperbolic or parabolic sector used in its proof; the rotation 2π of the tangent of a simple closed curve; invariance of the fixed point index under homotopies and conjugation.
