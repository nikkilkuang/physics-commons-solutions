## 4. The hidden pair of polycycles near 𝐓'

In this section α'∈𝐓' is a fixed point of type X, close to α_T(d), d small, as in Propositions 2, 3; so the exponents satisfy (3.4), Sk(α') satisfies (Sk1)–(Sk3), the six free separatrices leave U_0 for α near α', and the nine gaps b_{vw} are independent at α'.

*Corners.* The separatrices alternate (incoming/outgoing) around each saddle. Their cyclic orders (each up to orientation) are
 S_1: from I, to M, free (in), to I';  S_2: from I, to I', from M', free (out);  M: from S_1, to I, free (in), free (out);  M': from I', to S_2, free (in), free (out);
 I: from I', to S_1, from M, to S_2;  I': from S_2, to I, from S_1, to M'.
The corners at S_1 are f_1 (from I, to M), f_12 (to I', from I) and two outer ones, (to M, free) and (free, to I'); at S_2: f_23 (from I, to I'), f_2 (to I', from M') and two outer ones, (from M', free) and (free, from I); at M: f_1 (from S_1, to I) and three outer ones; at M': f_2 (from I', to S_2) and three outer ones. The corners at I are, in this order: f_12 (from I', to S_1), f_1 (to S_1, from M), outer (from M, to S_2), f_23 (to S_2, from I'). At I': f_23 (from S_2, to I), f_12 (to I, from S_1), outer (from S_1, to M'), f_2 (to M', from S_2).

*Dulac maps.* For a saddle v and a corner between an incoming and an outgoing separatrix, let D_v(x;α) be the distance to the outgoing separatrix of the exit point of the orbit entering at distance x from the incoming one. By [IKS, Lemma "lem:corr-map"], uniformly in α and with λ=λ(v,α):

  D_v(x)=Θ(x^λ), ∂_xD_v(x)=Θ(x^{λ−1}), ∂_αD_v(x)=O(x^λ|ln x|)   (4.1)

(Θ: between two positive constants times). The same holds for the inverse maps, with λ^{−1}. The constants depend on α' and on the choice of the sections, not on α near α'.

*Proof of (4.1)* (included so that the text does not depend on the reference). Choose coordinates (x,y), smooth in α, in which the saddle is 0, the outgoing separatrix lies on y=0, the incoming one on x=0, and the corner is {x>0,y>0}. After division by a positive function the field is x˙=x, y˙=−y(λ+g(x,y,α)), g(0,0,α)=0. Put X=xe^{B(y,α)}, Y=ye^{A(x,α)}, where A,B vanish at 0, xA'(x)=g(x,0,α) and yB'(y)=−g(0,y,α)/(λ(λ+g(0,y,α))). Then λ+d ln Y/d ln X=(xA'−g−λyB'·(λ+g))/(1−yB'·(λ+g)) vanishes for x=0 and for y=0. So in the coordinates X,Y, after another division by a positive function, the field is X˙=X, Y˙=−Y(λ+XYk(X,Y,α)) with a smooth function k. By scaling X and Y we may assume that k, ∂_Yk, ∂_αk are small on [0,3]² and that the sections are {Y=1} and {X=1}; another choice of the sections and of the coordinates on them changes D_v by composition with diffeomorphisms depending smoothly on α and fixing 0, which does not affect (4.1). The orbit through (x,1), 0<x<1, is X=xe^t, Y=e^{u(t)−λt}, 0≤t≤t_1:=ln(1/x), with u(0)=0, u˙=−XYk. As long as |u|≤1 we have XY≤e^{1−λt}, because X≤1; so |u|≤e·max|k|/λ<1 for all t≤t_1, and ∫_0^{t_1}(1+t)XY dt≤C. Hence D_v(x)=x^λe^{u(t_1)}=Θ(x^λ). The divergence of the field is 1−λ+O(XY); so ∂_xD_v(x)=(λ+xk(x,1,α))·exp(∫_0^{t_1}div dt)=Θ(x^{λ−1}). The derivative of u with respect to a parameter satisfies |(∂_αu)˙|≤C·XY·(|∂_αu|+t+1), so it is bounded, and ∂_α ln D_v(x)=−t_1∂_αλ+∂_αu(t_1)=O(|ln x|). The inverse of D_v is the map of the same corner for the reversed field, which has the exponent λ^{−1}; so the estimates hold for it as well. ∎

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
 S_2→I': the separatrix of S_2 is at distance x_1 from that of I', on the side of f_23;
 I'→I: the point at distance D_{I'}(x_1) from the separatrix of I' on the side of f_23 is at distance x_2 from the separatrix of I on the side of f_12;
 I→S_1: the point at distance D_I(x_2) from the separatrix of I on the side of f_12 is on the separatrix of S_1;
 S_1→M: the gap is 0;
 M→I: the separatrix of M is at distance y_1 from that of I on the outer side;
 I→S_2: the point at distance D_I(y_1) from the separatrix of I on the outer side is on the separatrix of S_2;
 S_1→I': the separatrix of S_1 is at distance z_1 from that of I' on the outer side;
 I'→M': the point at distance D_{I'}(z_1) from the separatrix of I' on the outer side is on the separatrix of M';
 M'→S_2: the gap is 0.
(D_I, D_{I'} denote the Dulac maps of the respective corners.) These conditions prescribe the nine gaps as continuous functions of α, which tend to 0 uniformly for η→∞. Let b be the vector of the nine gaps, as a function on the slice, and F_η(α) the vector of the prescribed values. For every small closed ball around α' and all large η the map b^{−1}∘F_η is a continuous map of this ball into itself; by Brouwer's fixed point theorem there is a solution α_η, and α_η→α'. For α_η we have (S0) with s_1=S_1,s_2=S_2,m=M,m'=M'; γ follows (4.2), γ' follows (4.3). I is inside γ: E and E_2 pass I in the corners f_12 and outer, so I can be joined to Ω_{f_23}∈int γ through the corner f_23 without crossing γ. In the same way I' is inside γ', since it can be joined to Ω_{f_12} through the corner f_12. As seen in the proof of Proposition 4, no other saddle can be inside γ or γ'; and I, I' are hyperbolic saddles, so each has exactly four sectors, all hyperbolic. So (S1) holds.

![Passages near I and I'](figures/prop5.png)

*Figure 3 (schematic, drawn by `code/make_figures2.py`).* The passages of E, E_2, E_3 and of the outgoing separatrices w, w_2 of I near I and I'. The orbits leaving the picture at the top left come back at the left side after passing S_1 and M; those leaving it at the bottom left come back at the bottom right after passing S_2.

(2) *Levels.* Associate to the arrows the numbers of the lines on which they lie for the limit triangles:
 1: S_1→M, S_1→I', S_2→I'; 2: M→I, I'→I, I'→M'; 3: I→S_1, I→S_2, M'→S_2.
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

(4) *(S3) by time reversal.* The bijection I↔I', S_1↔S_2, M↔M' maps 𝒢 to 𝒢 with all arrows reversed. It exchanges the lines 1 and 3, the walks (4.2) and (4.3), and the corners f_1↔f_2, f_12↔f_23, outer↔outer. After time reversal the exponents are λ^{−1}, i.e. again (l_i/l_j)(1+θ) with the new incoming line i and outgoing line j. In reversed time E passes first I at the level η+𝓔 (distance D_I(x_2) on I→S_1, line 3), then I' at the level η+𝓔 (distance D_{I'}(x_1) on I'→I, line 2), and E_3 passes I' at the level η/2+𝓔 (distance D_{I'}(z_1) on I'→M', line 2). In (b) and (c) η_out is, up to O(1), a Lipschitz function of (η_in,η_0) with a constant depending only on l; so replacing the reference levels η, η/2 by η+𝓔, η/2+𝓔 changes the results only by terms 𝓔 (with a larger C_l). So all estimates of (3) hold with l_1 and l_3 exchanged: an orbit at the level η_a from E on I→S_1, on the side of int γ', has in reversed time the levels η+(l_2/l_3)(η_a−η) after I, η+(l_1/l_3)(η_a−η) after I', S_2 and M', and η/2+(l_1/l_2)[η/2+(l_1/l_3)(η_a−η)] after the second passage near I' and after S_1, all up to 𝓔; the coefficients ½(l_1/l_2−1) and l_1²/(l_2l_3)−1 are positive as l∈Λ. (Example l=(3,1,4), reversed time, up to 𝓔: the incoming separatrix w' of I' along S_2→I' has the levels η on S_2→I', M'→S_2, I'→M' (>η/2), 2η on S_1→I', I→S_1, 5η/4 on I'→I (>η), 7η/4 at the second passage of S_2→I'; the other one, w'_2 along S_1→I', has the level η/2 on S_1→I', I→S_1, I'→I (<η).) ∎

### 4.3 Sparkling connections near a point of Σ
Let 𝐃 be the set of α∈𝒜 such that u_α has in U_0 four different points s_1,s_2,m,m' of index −1 with connections s_1→m→s_2, s_1→m'→s_2. Let 𝐁⊂𝐃 (𝐁'⊂𝐃, 𝐂⊂𝐃) be the subset of those α for which such a quadruple can be chosen so that there is in addition, in U_0, a connection from a further point of index −1 to s_1 (from s_2 to a further point of index −1; from s_2 to s_1); "further" means different from s_1,s_2,m,m'. (Near the points considered below the quadruple is unique up to the exchange of m and m'.)

**Proposition 6.** Let α_0∈Σ be sufficiently close to α'. There are arbitrarily small neighbourhoods 𝒩_0 of α_0 with the following properties.
(i) 𝐃∩𝒩_0 is a smooth submanifold of codimension 4 with coordinates (β,ε)∈R^7×R, |β|<r_1, |ε|<r, α_0=(0,0); and 𝐂∩𝒩_0={ε=0}.
(ii) There are continuous functions r>ε_1(β)>ε_2(β)>…>0 and r>ε'_1(β)>ε'_2(β)>…>0, tending to 0 uniformly in β, such that 𝐁∩𝒩_0=∪_n{ε=ε_n(β)}, 𝐁'∩𝒩_0=∪_n{ε=ε'_n(β)}.
(iii) For α=(β,ε), ε>0, let ν(α)=#{n: ε_n(β)>ε}, ν'(α)=#{n: ε'_n(β)>ε}. Then ν(α)→∞ and ν'(α)/ν(α)→φ(α_0) for α→α_0, α∈𝐃, ε(α)>0.

*Proof.* As in Proposition 4, u_α has near α_0 exactly six points of index −1, the hyperbolic saddles S_1,S_2,M,M',I,I'. In this proof *connection* means a connection between two of them. By Proposition 4 we have the notation S_1,S_2,M,M',I,I', γ (attracting), γ' (repelling). Let w (w_2) be the outgoing separatrix of I with ω(w)=γ (the other one), and w' (w'_2) the incoming separatrix of I' with α(w')=γ' (the other one).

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

(2) *Return maps on 𝐃.* Let α∈𝐃∩𝒩_0. An orbit through t>ε (t small) passes S_1 on the side of M and, since E_1,E_2 are connections, comes back to τ at the point 𝒫(t−ε;α)>0, where 𝒫 is the composition of the Dulac maps of S_1,M,S_2 and of regular maps (including the passages at positive distances from I' and I). So

  𝒫(s)=Θ(s^λ), ∂_s𝒫=Θ(s^{λ−1}), ∂_α𝒫=O(s^λ|ln s|), λ=λ(S_1)λ(S_2)λ(M)>1.   (4.5)

An orbit through t<ε passes S_1 on the side of M' and comes back at a point t<0. If ε<0, then the orbit of the outgoing separatrix of S_2 (t=0>ε) has on τ only points t≥0>ε, as long as it stays near γ, and it does stay there or near the attractor between γ and 𝒦; if ε>0, it (t=0<ε) comes back with t<0, again and again, or leaves the neighbourhood of γ' inwards through the curve corresponding to 𝒦 by time reversal, which it cannot recross. In both cases it does not meet the incoming separatrix of S_1 (t=ε). So 𝐂∩𝒩_0={ε=0}, and (i) is proved.

(3) *𝐁.* By (1) a further point with a connection to S_1 is I, and the connection is w. For α near α_0 the separatrix w crosses 𝒦 and then τ. Choose t_0>0 so small that 𝒫(s)≤s/2, ∂_s𝒫(s)≤1/16, |∂_α𝒫|≤1/16 for 0<s≤t_0, and let x_0(α)∈(0,t_0) be one of the first intersections of w with τ. Define x_{j+1}=𝒫(x_j−ε;α) as long as x_j>ε. We have |∂_εx_{j+1}|≤(1/16)(|∂_εx_j|+1)+1/16; so, replacing x_0 by a later intersection x_k, k fixed, and 𝒩_0 by a smaller neighbourhood, we may assume |∂_εx_j|≤1/4 for all j≥0. If x_j<ε, then w passes S_1 on the other side and has afterwards only intersections t<0 with τ near E. So α∈𝐁 iff x_n(α)=ε for some n (n≥1 if 𝒩_0 is small); for ε≤0 this does not happen, as x_n>0.
Fix β. On the set J_n of ε∈(0,r) with x_j>ε for all j<n the function x_n−ε is defined, and its derivative is ≤−3/4. J_1=(0,r) for small r. If x_n−ε has a zero ε^{(n)} in J_n, it is unique and J_{n+1}=(0,ε^{(n)}); otherwise J_{n+1}=J_n. Near ε=0 we have x_n−ε>0. If ε^{(n)} exists, then x_{n+1}=𝒫(x_n−ε)→0 for ε→ε^{(n)}, so x_{n+1}−ε has a zero in J_{n+1}. As x_{j+1}≤x_j/2, the zeros exist from some n on, and they tend to 0. By the implicit function theorem they are continuous in β. The zeros for β=0, and those for 𝐁' in (5) below, form discrete subsets of (0,r); replace r by a smaller value which is not in these two sets, and then decrease r_1. Then the zeros with ε<r are graphs over the whole ball |β|<r_1 (the first one, and with it all the following ones, exists for all these β). Numbering them gives (ii) for 𝐁, and in the same way for 𝐁'.

(4) *Asymptotics.* Let α=(β,ε), ε>0 and let n be the number with x_j>ε for j≤n, x_{n+1}≤ε. Then n−ν(α) is bounded. For j≤n−1 we have x_j−ε≥x_j−x_{j+1}≥x_j/2, so ln(1/x_{j+1})=λ ln(1/x_j)+O(1), and if t_0 is small, ln(1/x_n)=λ^nΘ(1). From ε<x_n we get ln(1/ε)≥cλ^n. If x_n≥2ε, then ε≥x_{n+1}=𝒫(x_n−ε)≥cx_n^λ; so in any case ln(1/ε)≤Cλ^{n+1}. Hence

  ln ln(1/ε)=ν(α)·ln λ(α)+O(1), λ(α)=λ(γ)(α)→λ(γ)(α_0).   (4.6)

(5) *𝐁'.* Reverse time. γ' is attracting from inside for the reversed flow (λ(γ')^{−1}>1), the coordinate y=ε−t on τ is positive on the side of int γ', the incoming separatrix of S_1 is at y=0, and the outgoing one of S_2 at y=ε. So the situation is the same, with the same sign of ε, I' instead of I and w' instead of w; the result is (ii) for 𝐁' and

  ln ln(1/ε)=ν'(α)·|ln λ(γ')(α)|+O(1).   (4.7)

(4.6),(4.7) give (iii). ∎

## 5. Proof of part (iii) of the Theorem

Let V,Ṽ∈𝔉 be moderately equivalent, in the form (1.2); objects belonging to Ṽ carry a tilde. By (E3) there are closed discs 𝔻={N≤N_*}⊂U∩U_0 (N_*>0 small) and 𝔻̃⊂Ũ_0 around O, Õ such that for small α: H_α(𝔻)⊂Ũ_0, H_α^{−1}(𝔻̃)⊂U_0 (defined there), K_α⊂int 𝔻, K̃_{h(α)}⊂int 𝔻̃. H_α(U) is open, and an orbit of u_α which stays in 𝔻 for all times is mapped to an orbit staying in the compact set H_α(𝔻)⊂H_α(U), hence to a complete orbit of ũ_{h(α)} in Ũ_0; the same holds for half-orbits, and for H_α^{−1}. By Lemma 2 all singular points, connections, polycycles, closed orbits of u_α in U_0, and the bounded domains surrounded by them, are in K_α; so H_α maps them to objects of the same kind of ũ_{h(α)} in Ũ_0, and conversely H_α^{−1} maps those of ũ_{h(α)} to those of u_α. H_α also preserves the number and type of sectors of singular points, their index (see 1.5), the ω- and α-limit sets of half-orbits in 𝔻, and the interiors of Jordan curves in 𝔻. The sets 𝐓,𝐓',Σ,𝐃,𝐁,𝐁',𝐂 are defined in these terms (the half-orbits in (S2), (S3) lie in the interiors of γ, γ'). Therefore, near α=0,

  h(𝐓)=𝐓̃, h(𝐓')=𝐓̃', h(Σ)=Σ̃, h(𝐃)=𝐃̃, h(𝐁)=𝐁̃, h(𝐁')=𝐁̃', h(𝐂)=𝐂̃.   (5.1)

**Lemma 12.** Let d be small, let α'∈𝐓' be sufficiently close to α_T(d) and α_0∈Σ sufficiently close to α', so that Propositions 2, 4 and 6 apply to α',α_0 for the family V and, by the continuity of h, to h(α'),h(α_0) for Ṽ. Then φ̃(h(α_0))=φ(α_0).

*Proof.* Let α̃_0=h(α_0). (If α' or h(α') is of type X*, we use the mirror images of the propositions.) Choose a box 𝒩̃ for α̃_0 as in Proposition 6, and a box 𝒩 for α_0 with h(𝐃∩𝒩)⊂𝐃̃∩𝒩̃. Let 𝒩^+=𝐃∩𝒩∩{ε>0}, similarly 𝒩̃^+. 𝒩^+ is connected and does not meet 𝐂; so ε̃∘h has constant sign on it, and since 𝐁∩𝒩^+≠∅ and 𝐁̃∩𝒩̃⊂{ε̃>0}, h(𝒩^+)⊂𝒩̃^+. Fix α_*∈𝒩^+. Every α∈𝒩^+ can be joined to α_* in 𝒩^+ by a path that meets 𝐁 at most |ν(α)−ν(α_*)|+2 times (the hypersurfaces ε=ε_n(β) are disjoint graphs). Its image in 𝒩̃^+ meets 𝐁̃ equally often, and ν̃ changes by at most 1 (counting a point of 𝐁̃ itself) at each meeting; so ν̃(h(α))≤ν(α)+C. Applying this to h^{−1} and a box 𝒩̃_1⊂𝒩̃ for α̃_0 with h^{−1}(𝐃̃∩𝒩̃_1)⊂𝐃∩𝒩 we get ν(α)≤ν̃(h(α))+C for α∈𝒩^+ close to α_0 (replacing a box by a smaller one changes the counting function near α̃_0 by a bounded amount). So ν̃∘h−ν is bounded near α_0, likewise ν̃'∘h−ν', and since ν,ν'→∞, Proposition 6 (iii) gives φ(α_0)=limν'/ν=limν̃'∘h/ν̃∘h=φ̃(α̃_0). ∎

*End of the proof.* For small d let α_T(d)∈𝐓 be the point of Proposition 1. By (5.1) and Proposition 1, h(α_T(d))=α̃_T(d̃) with d̃=d̃(d)→0 for d→0. By Proposition 3 there are α_j∈𝐓' of type X with α_j→α_T(d), j→∞. Then h(α_j)∈𝐓̃', h(α_j)→α̃_T(d̃), and after passing to a subsequence all h(α_j) are of type X, or all of type X*. By Proposition 5 (its hypothesis holds for small d and j≥j(d), because δ_0 depends only on l) there are α_{jk}∈Σ, α_{jk}→α_j for k→∞; then h(α_{jk})∈Σ̃ converges to h(α_j), and by Lemma 12, φ(α_{jk})=φ̃(h(α_{jk})) for k≥k(j). (The order of the choices is: d, and neighbourhoods of α_T(d) and α̃_T(d̃) in which Propositions 2–5 apply; then j≥j(d), so that α_j and h(α_j) lie in them; then k≥k(j), so that Propositions 4 and 6 apply at α_{jk} and h(α_{jk}).) By Proposition 4 and continuity of the exponents, for k→∞ the left side tends to (a_{S_1}+a_{S_2}+a_M)/|a_{S_1}+a_{S_2}+a_{M'}| at α_j, and the right side to the same expression for ũ at h(α_j). Now let j→∞ and then d→0. By (3.2) the left side tends to A_1/A_2, and the right side to Ã_1/Ã_2 in the case of type X and to Ã_2/Ã_1 in the case of type X* (for a sequence d→0 one of the cases occurs infinitely often). So A_1/A_2∈{Ã_1/Ã_2, Ã_2/Ã_1}, i.e. m(V)=m(Ṽ). ∎
