# A numerical modulus of moderate topological equivalence for an open set of 12-parameter local families of planar vector fields

*(solution to PC-014983; status of the claim: see `status.json` and `README.md`)*

## 0. Result

Notation. "Smooth" means C^∞. A *local family* is the germ at (0,O) of a smooth family V=(v_α), α∈(R^k,0), of vector fields near a point O∈R², with v_0(O)=0.
Moderate equivalence is the relation of the problem statement, i.e. [GI, Def. "def-moderate-local"] with Z_1={O}, Z_2={Õ}. From it we shall use **only** the following:

(E1) h is a homeomorphism of the parameter germs, h(0)=0;
(E2) there is an open neighbourhood U of O, not depending on α, such that for every small α the map H_α is a homeomorphism of U onto H_α(U), carrying oriented orbits of v_α|_U to oriented orbits of ṽ_{h(α)}|_{H_α(U)} (joint continuity at (0,O) presupposes that **H** is defined near (0,O), so U can be taken independent of α);
(E3) for every neighbourhood 𝒱 of (0,O) (of (0,Õ)) the set **H**(𝒱) (**H**^{-1}(𝒱)) contains a neighbourhood of (0,Õ) (of (0,O)), where **H**(α,x)=(h(α),H_α(x)).

(E3) is condition 4 of the cited definition. It also follows from the formulation in the problem statement, where every H_α is a homeomorphism between neighbourhoods of the two equilibria and **H**, **H**^{-1} are continuous at (0,O), (0,Õ). First, H_0(O)=Õ: this is item 3 of the cited definition. (It is automatic if the representative of the germ V is defined on a neighbourhood of O in which O is the only singular point of v_0, which exists by Lemma 2 for α=0: H_0 maps singular points to singular points, and its image contains Õ.) So continuity of **H** at (0,O) gives the statement on **H**^{-1}(𝒱). Let U be open and 𝒰_α=H_α(U); 𝒰_α is open by invariance of domain, and Õ∈𝒰_α for small α, because H_α^{-1}(Õ)→O. Suppose that points (α̃_n,x̃_n)→(0,Õ) are outside **H**(𝒱), and let α_n=h^{-1}(α̃_n). By the continuity of **H**^{-1} at (0,Õ), x̃_n∉𝒰_{α_n} for large n. When a point runs along the segment from Õ to x̃_n towards the first point outside 𝒰_{α_n}, its image under H_{α_n}^{-1} leaves every compact subset of U. So there are y_n∈𝒰_{α_n} on these segments such that H_{α_n}^{-1}(y_n) is outside a fixed neighbourhood of O; but y_n→Õ, which contradicts the continuity of **H**^{-1} at (0,Õ). No other continuity of H_α in α is used; for α≠0 none is available. The homeomorphisms H_α may preserve or reverse the orientation of the plane.

**The class.** Give x the weight 1 and y the weight 2; the monomial fields x^a y^b ∂_x and x^a y^b ∂_y have *degree* a+2b−1 and a+2b−2. There are 15 monomial fields of degree ≤2 (six with ∂_x, nine with ∂_y). For c_1<c_2<c_3 and l=(l_1,l_2,l_3), l_i>0, put f_i=y−c_i x² and let v*=v*[c,l] be the field of degree 3

  P* = Σ_i l_i Π_{j≠i} f_j,  Q* = 2x Σ_i c_i l_i Π_{j≠i} f_j.   (0.1)

It has the first integral Π|f_i|^{l_i}, and the parabolas f_i=0 are invariant. Let

  Λ = { l∈R³_{>0} : l_3²>l_1l_2, l_1²>l_2l_3 }  (open, nonempty, e.g. (3,1,4)∈Λ).

For l∈Λ we have l_2<l_1 and l_2<l_3, because l_1⁴>l_2²l_3²>l_2³l_1 and l_3⁴>l_1²l_2²>l_2³l_3.

𝔉 denotes the set of local 12-parameter families such that

(A) in suitable linear coordinates centred at O, v_0=v*[c,l]+(terms of degree ≥4) with c_1<c_2<c_3, l∈Λ;
(B) (transversality) in these coordinates the linear map R^{12}×R³→R^{15}, (α̇;a,b,a') ↦ j(∂_αv|_{α=0}·α̇ + [a∂_x+bx∂_y+a'∂_y , v_0]), is an isomorphism, where j(u)∈R^{15} is the vector of the Taylor coefficients at O of the monomial fields of degree ≤2.

Condition (B) does not depend on the choice of the coordinates in (A), and the numbers l_1:l_2:l_3 are determined by v_0 up to the order reversal (l_1,l_2,l_3)→(l_3,l_2,l_1) (and a common factor); see 1.1. Put

  A_1=ln( l_3²/(l_1l_2) )>0,  A_2=ln( l_1²/(l_2l_3) )>0,  **m(V) = | ln(A_1/A_2) |**.   (0.2)

> **Theorem.** (i) 𝔉 is open in the following sense: if a family V_0 on B×B' (B⊂R^{12}, B'⊂R² closed balls with centres 0 and O) has a germ in 𝔉 at (0,O), then every family C^6-close to V_0 on B×B' has exactly one point (α_*,O_*) near (0,O) at which its germ is in 𝔉, and (α_*,O_*) and m depend continuously on the family. 𝔉 is not empty.
> (ii) m is not constant on any nonempty open subset of 𝔉. On 𝔉 it takes every value in [0,∞), and it is a real-analytic function of the principal part off the set A_1=A_2.
> (iii) If V,Ṽ∈𝔉 are moderately equivalent, then m(V)=m(Ṽ).

So m is a numerical modulus of moderate topological equivalence of local families, with k=12, on an open set of families: the answer to the question is **yes**. As only (E1)–(E3) are used, m is an invariant already of the weaker relation "weak equivalence localised at the equilibria".

**Idea.** In the unfolding of v_0 there is a unique curve 𝐓 of parameters for which the field has two six-sector saddles p,q joined by three connections (a "double eye"). Uniqueness comes from an explicit contact argument. For α∈𝐓 close to 0 the two quadratic parts at p and q have residues close to l_1:l_2:l_3. For parameters near 𝐓 the points p and q split into triangles of three saddles; when all nine possible connections are present, the triangles are nearly straight, so the exponents of all six saddles are close to the ratios l_i/l_j. Near the set 𝐓' of these parameters there are fields having two polycycles γ,γ' with a common edge S_2→S_1, one attracting with ln λ(γ)≈A_1 (or A_2), the other repelling with |ln λ(γ')|≈A_2 (or A_1), and each with a separatrix winding onto it from inside. When the common edge breaks, two sequences of sparkling connections appear on the same side; their relative density is ln λ(γ)/|ln λ(γ')| (this is the mechanism of [IKS]). All sets used are defined by topological properties of single fields v_α, hence are respected by h. Letting the parameters tend to a point of 𝐓', then to a point of 𝐓, then to 0 gives (iii).

![Schematic pictures of the three configurations](figures/geometry.png)

*Figure 1 (schematic, drawn by `code/make_figures.py`).* (a) A field u_α, α∈𝐓. (b) A field with α∈𝐓' of type X near 𝐓. (c) A field with α∈Σ near 𝐓'; the distances of E,E_2,E_3 from I,I' are exaggerated (they are exponentially small in the proof).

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

**Index of notation.** v*[c,l], degree, Λ, 𝔉, A_1, A_2, m: this section. — G, H, F, L=l_1+l_2+l_3, g_1, g_2: 1.1. — G₃, u_α (normal form of the family), α_j, N_j: 1.2. — w_j, N(x,y), ρ(α): 1.3. — U_0, C_0, K_α, 𝒜, *connection*: 1.4. — saddle, antisaddle (index −1, +1), exponent λ(v): 1.5. — 𝐓, six-saddles p,q, connections κ_1,κ_2,κ_3, faces Φ_12,Φ_23 with antisaddles Ω_12,Ω_23, curve α_T(d), residues l^p,l^q: beginning of 2 and Prop. 1. — z=x(x−d), S(c), box 𝔅: 2.1; Π_i, h_i, E_i, separatrices R_j,L_j of p and R_j^q,L_j^q of q: 2.2; Z=X(X−1), e_i, Δ_i: 2.4. — 𝐓', graph 𝒢 with vertices M,S_1,I,I',S_2,M', triangles f_1,f_12,f_23,f_2, curves Γ_f, discs Φ_f, antisaddles Ω_f: 3.2. — affine functions ℒ_i, lines ℒ_i=0: Lemma 8. — types X, X*: Prop. 2. — a_v=ln λ(v): (3.3). — gaps b_{vw}, coordinates (d,ε_p,ε_q,ŵ^p,ŵ^q,e): 3.5. — corners, Dulac maps D_v: beginning of 4. — Σ, E, E_1,…,E_4, γ, γ', φ: 4.1. — levels, error terms 𝓔: 4.2. — 𝐃, 𝐁, 𝐁', 𝐂, ν, ν': 4.3. A tilde refers to the second family.
