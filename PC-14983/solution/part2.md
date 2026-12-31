## 2. The double eye

**Definition.** A *six-saddle* is a singular point having exactly six sectors, all hyperbolic (index −2). Let 𝐓 be the set of α∈𝒜, α≠0, for which u_α has in U_0 two six-saddles p,q and three connections κ_1,κ_2,κ_3, each joining p and q (in one of the two directions), such that no orbit in the two bounded components of the complement of Θ=p∪q∪κ_1∪κ_2∪κ_3 tends to p or q in positive or negative time.

For a homogeneous quadratic field with three different real invariant lines ℓ_i=0 (ℓ_i linear forms) one has a unique representation

  Q̄=Σ_i l_i(Π_{j≠i}ℓ_j)·J∇ℓ_i, J∇ℓ=(ℓ_y,−ℓ_x)   (2.1)

(partial fractions; xQ̄_2−yQ̄_1=−(Σl_i)Πℓ_j), and we call l_1:l_2:l_3 its *residues* (rescaling ℓ_i does not change l_i up to a common factor). It has first integral Π|ℓ_i|^{l_i}. In polar coordinates the invariant direction ℓ_i=0 is a hyperbolic point with ratio (angular eigenvalue)/(radial eigenvalue)=−(Σl_j)/l_i, so all six sectors are hyperbolic iff the l_i have the same sign.

**Proposition 1.** There are d_0>0 and a continuous injective curve d↦α_T(d)∈𝐓, 0<d<d_0, with α_T(d)→0 as d→0, such that 𝐓∩𝒜'⊂α_T((0,d_0)) for some neighbourhood 𝒜'⊂𝒜 of 0; and if α_T(d_n)→0 then d_n→0. For α=α_T(d):
(a) u_α has in U_0 exactly four singular points: p,q (multiplicity 4) and one simple antisaddle Ω_12, Ω_23 in each bounded component Φ_12, Φ_23 of the complement of Θ;
(b) there are coordinates (X,Y), depending smoothly on d, x=dX, y=d²Y up to an element of G₃, in which p=(0,0), q=(1,0), and κ_i is O(d)-close to the arc Y=c_iX(X−1), 0<X<1; κ_1,κ_3 go from p to q, κ_2 from q to p; Φ_12 lies between κ_1 (above) and κ_2, Φ_23 between κ_2 and κ_3 (below); the six other separatrices of p and q leave U_0 (in the other time direction);
(c) the quadratic parts of u_α at p and q have residues l^p(d), l^q(d), numbered so that ℓ_i=0 is the tangent of κ_i; l^p(d)→l and l^q(d)→l (as ratios) when d→0.

The proof occupies the rest of this section. Constants C, K,… do not depend on α∈𝒜. They are chosen in this order: the family determines N_0, C_0', C_0 (Lemmas 2 and 3, and ∂_y²P≥L in 2.1); then come C_1 and the constants in (2.3), (2.4); then K (2.2); then 𝒜 is made small, which gives C_2, C_3 in (2.9); then d_1 (Lemma 5), X_0 (2.5), d_0 and finally 𝒜'.

### 2.1 Two points with zero 1-jet
Let α∈𝐓 (or, more generally, let u_α have in U_0 two singular points p,q of index −2). By Lemma 3 both have zero 1-jet and multiplicity ≥4; the remaining singular points have total multiplicity ≤2 and total index +2, so they are two simple antisaddles, and p,q have multiplicity exactly 4: their quadratic parts have no common factor.

On U_0 we have ∂_y²P≥L (for small N_0, 𝒜). A function of y with this property cannot have double zeros at two points; so x_p≠x_q, and we let x_p<x_q, d:=x_q−x_p≤2C_0ρ, ρ=ρ(α). Let ς=(y_q−y_p)/d. The function τ↦P(p+τd(1,ς)) has double zeros at τ=0,1, so P_xx+2ςP_xy+ς²P_yy=0 at some point of the segment [p,q]⊂{|x|≤Cρ,|y|≤Cρ²}. There P_xx=O(ρ²), P_xy=O(ρ), P_yy≥L, whence |ς|≤Cρ. Let g∈G₃ be the map with g(p)=(0,0), g(q)=(d,0); its coefficients a,b,a' are O(ρ),O(ρ),O(ρ²). Write ũ=g_*u_α=P̃∂_x+Q̃∂_y. K_α is mapped into the box 𝔅={|x|≤C_1ρ, |y|≤C_1ρ²}. Put z=x(x−d).

P̃(·,0) and Q̃(·,0) have double zeros at 0 and d, ∂_yP̃(·,0), ∂_yQ̃(·,0) vanish at 0 and d. By Hadamard's lemma

  P̃=z²a_1(x)+zy b_1(x)+y²B_1(x,y), Q̃=z²a_2(x)+zy b_2(x)+y²B_2(x,y),   (2.2)

with functions bounded in C^r uniformly in α. Set S(c)=s_2+s_1c+s_0c² with s_2=a_2(0), s_1=b_2(0), s_0=B_2(0,0), and |s|=max|s_i|. The degree 3 part of ũ is v*+O(ρ); comparing Taylor coefficients at 0 we get on 𝔅

  a_1=p_2+O(ρ), b_1=p_1+O(ρ), B_1=L+O(ρ);
  a_2+b_2c+B_2c²=S(c)+xH(c)+O(ρ²)(1+c²) for bounded c.   (2.3)

(For instance the coefficient of x⁵ in Q̃ is a_2'(0)+O(d).) A priori d could be much smaller than ρ(α). To exclude this we estimate (α,g) by the Taylor coefficients of ũ, which are controlled by d and S; together with Lemma 4 this will give ρ(α)≤C_2d in (2.9). The coefficients of the monomials of degree ≤2 of ũ are, by (2.2), polynomials in d with coefficients such that the coefficient of a monomial of degree 3−w is O((d+|s|)^w) (e.g. −2da_1(0)+d²a_1'(0) for x³ in P̃, w=1, and d²s_2 for x² in Q̃, w=3). On the other hand, let Ψ(α,g)=j(g_*u_α)∈R^{15} (as in the proof of part (i) in 1.2), and let δ_r be the natural dilations of R^{12}×G₃ (weights w_j; 1,1,2 for a,b,a') and of R^{15} (weight 3−deg). By 1.3, δ_r^{−1}∘Ψ∘δ_r→Ψ_0 in C¹ on compact sets for r→0, where Ψ_0(α,g)=j(g_*(v*+Σα_jN_j)). Ψ_0 commutes with the dilations, and its derivative at 0 is invertible, because the three monomials omitted in N_1,…,N_12 (degrees 1,2,2) are complementary also for v* in place of v_0. (Of the three vectors in the proof of Lemma 1 only the third one changes, and only in its components of degree 2; so the 3×3 matrix which has to be invertible stays block triangular with respect to the degree, with the same diagonal blocks.) So Ψ_0 is a global diffeomorphism, and in the quasi-homogeneous norm |·|_w=Σ|·|^{1/weight} we have |Ψ_0|_w≥c>0 on the set |(α,g)|_w=1. Hence |(α,g)|_w≤C|Ψ(α,g)|_w near 0. Therefore

  ρ(α) ≤ C(d+|s|),  and conversely d+|s|≤Cρ(α).   (2.4)

(|s|≤Cρ since s_0,s_1,s_2 are, up to O(d), coefficients of the monomials y²,x²y,x⁴ in Q̃, which have degree 2.)

### 2.2 The contact functions
On the parabola Π_i={y=c_iz} we have, exactly, P̃=z²(a_1+b_1c_i+B_1c_i²), Q̃=z²(a_2+b_2c_i+B_2c_i²). Since H(c_i)=2c_iG(c_i), (2.3) gives for the derivative of h_i:=y−c_iz along the flow, at points of Π_i∩𝔅,

  h˙_i=Q̃−c_i(2x−d)P̃=z²( ξ_i+O(ρ²) ), ξ_i:=S(c_i)+d c_iG(c_i).   (2.5)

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
 – Two connections p→q, the middle one q→p. The two outgoing separatrices at p are neighbours of the middle one: {R_3,R_1} (middle R_2), {R_1,L_2} (middle L_3) or {L_2,R_3} (middle L_1). {R_1,L_2} is impossible (both would end in R_2^q). In the other two cases one of the connections ends in R_2^q, so the middle one starts at a neighbour of R_2^q, i.e. at R_1^q or R_3^q (a); it ends in R_2(b) or L_1(b): impossible.
 – Two connections q→p, the middle one p→q. If the middle one starts at R_1 or L_2, it ends in R_2^q, and the other two start at its neighbours R_1^q and R_3^q; both would end in L_3: impossible. If it starts at R_3, the other two end in the neighbours L_1(b),R_2(b), so both start below; but only L_2^q is outgoing and below: impossible.

*Case ξ_2>0.* R_1 and L_2 can only be connected to L_1^q, and L_2^q,R_3^q only to L_3.
 – Two connections p→q: {R_1,L_2} is impossible. For {R_3,R_1} and {L_2,R_3} the middle one ends in R_2(b), resp. L_1(b), so it starts at R_1^q, the only outgoing separatrix of q below; but one of the other connections ends in L_1^q, which is not a neighbour of R_1^q: impossible.
 – Two connections q→p: if the middle one starts at R_1 or L_2 it ends in L_1^q, whose neighbours R_3^q,L_2^q are both above, so both would end in L_3: impossible. If it starts at R_3, the other two end in L_1(b),R_2(b), so both start below, but only R_1^q does: impossible.

*Other cases.* The argument uses only the sign of h˙_i on Π_i∩𝔅∖{p,q} and the signs of n_p(c_i) and n_q(c_i), which are all equal to the sign of ξ_i. The transformation (x,t)→(d−x,−t) preserves z, the c_i and (up to O(ρ)) G, exchanges p and q, changes the sign of h˙_i and replaces (n_p,n_q) by (−n_q,−n_p); so the cases ξ_1<0, ξ_2<0 follow. The reflection y→−y replaces c_i by −c_{4−i} and n_p(c), n_q(c) by −n_p(−c), −n_q(−c), changes the sign of h˙_i and preserves the pattern of (2.8); it exchanges the indices 1 and 3, so the cases ξ_3≠0 follow. ∎

(The case analysis was also checked by the program `code/check_T_combos.py`: 108 combinations, none survives.)

Now S is the quadratic polynomial with S(c_i)=ξ_i−dc_iG(c_i), so Lemma 4 gives |s|≤C(d+ρ²), and by (2.4) we have ρ≤C(d+ρ²), i.e. ρ≤C_2d for small 𝒜. Hence on 𝐓

  C^{−1}d≤ρ(α)≤C_2d, |ξ_i|≤C_3d², i=1,2,3.   (2.9)

### 2.4 The blown-up strip
Rescale by x=dX, y=d²Y, z=d²Z, Z=X(X−1), and put e_i=ξ_i/d. Let e(c) be the quadratic polynomial with e(c_i)=e_i. For d=0 and arbitrary e∈R³ consider the polynomial field v̂[e]=P̂∂_X+Q̂∂_Y with

  P̂=Z²G(Y/Z), Q̂=Z²( XH(Y/Z)+S_e(Y/Z) ), S_e=e−cG−F/2   (2.10)

(S_e is quadratic: the coefficient of c³ in −cG−F/2 is −L+L=0). These are exactly the polynomial fields with principal part v* and all other terms of degree ≤2 which have zero 1-jets at (0,0) and (1,0). Indeed, the 12 linear conditions are solvable and independent on the 15-dimensional space: the part a(X)+Yb(X), deg a≤3, deg b≤1, of P̂ is determined by the values of P̂,P̂_X,P̂_Y at the two points (Hermite interpolation), and the part a(X)+Yb(X)+s_0Y², deg a≤4, deg b≤2, of Q̂ is determined up to three parameters.

**Lemma 5.** There are d_1>0 and a smooth map (d,e)↦α̂(d,e), d∈[0,d_1), |e|≤1, such that, for α=(d^{w_j}α̂_j(d,e)), d>0, u_α has two singular points p,q with zero 1-jet, x_q−x_p=d, and invariants e_i; and every α∈𝒜 (𝒜 small) for which u_α has two such points with (2.9) is of this form for a unique (d,e), |e|≤C_3d. The rescaled field û=û_{d,e} (principal coordinates X,Y, p=(0,0), q=(1,0)) depends smoothly on (d,e), and û_{0,e}=v̂[e].

*Proof.* Unknowns: (α̂,ĝ)∈R^{12}×G₃; equations: the rescaled field ĝ_*(rescaled u_α) has zero 1-jets at (0,0),(1,0) (12 equations) and given e (3 equations; e is an affine function of the coefficients s_i of S, and these are, up to constant factors, the second derivatives of the second component at (0,0), so e is defined and smooth for all fields considered). For d=0 the field ĝ_*(v*+Σα̂_jN_j) runs through all polynomial fields with principal part v* exactly once (quasi-homogeneous global diffeomorphism, see 2.1), and the 15 equations are affine and independent on this space, as just seen. So for d=0 there is a unique nondegenerate solution, and the implicit function theorem applies, uniformly for |e|≤1. For the points in 𝒜 with (2.9), α̂ and ĝ are bounded, so by compactness they are the solution given by the implicit function theorem if d is small. ∎

Write û in the coordinates (X,c), Y=cZ, on the strip 0<X<1, and divide it by Z (which is negative; the direction of time is then reversed):

  X'=Z Ĝ(X,c), c'=N̂(X,c), Ĝ=G+O(d), N̂=(X−½)F(c)+e(c)+O(d),   (2.11)

smooth in (X,c,d,e) also for X=0,1 and d=0 (by (2.2), P̂/Z² and Q̂/Z² are smooth functions of (X,c,d,e); c'=Q̂/Z²−c(2X−1)P̂/Z²). On X=0 and X=1 the zeros of N̂ are the directions ϱ_j and σ_j. For d=0,e=0 they are c_1,c_2,c_3, the linearisation at (0,c_i) has eigenvalues −G(c_i) (X-direction) and −½F'(c_i)=LG(c_i)/l_i (c-direction), at (1,c_i) the eigenvalues G(c_i) and −LG(c_i)/l_i: hyperbolic saddles, and the lines c=c_i are connections between them. For small (d,e) let R_i (L_i^q) be the unique separatrix of the saddle near (0,c_i) (near (1,c_i)) entering 0<X<1; it depends smoothly on (d,e). Let Δ_i(d,e) be the difference of the c-coordinates of the intersections of R_i and L_i^q with {X=½}.

**Lemma 6.** Δ(0,0)=0 and ∂Δ/∂e(0,0) is invertible; more precisely ∂Δ_i/∂e_j(0,0)=δ_{ij}·k_i, k_i≠0.

*Proof.* For d=0 the deviation δ=c−c_i of a separatrix satisfies to first order dδ/dX=[(X−½)F'(c_i)δ+e_i]/(ZG(c_i)). As F'(c_i)/G(c_i)=−2L/l_i and (X−½)/Z=½(1/X+1/(X−1)), |Z|^{L/l_i}δ has derivative −e_i|Z|^{L/l_i−1}/G(c_i). The separatrix R_i corresponds to the solution bounded at X=0, L_i^q to the one bounded at X=1. So the difference at X=½ is −(e_i/G(c_i))·4^{L/l_i}∫_0^1|Z|^{L/l_i−1}dX, a convergent integral (L/l_i>1). ∎

### 2.5 End of the proof of Proposition 1
Consider (d,e) small. For d=0,e=0 the separatrices L_i of p and R_i^q of q are the half parabolas Y=c_iZ, X<0, X>1. For small (d,e) they follow them up to |X|=X_0 with X_0 large. There, in the coordinates of u_α (which differ from dX, d²Y by an element of G₃ with coefficients O(d),O(d),O(d²)), N≥C_0ρ, because ρ(α)=O(d) (the α̂_j(d,e) of Lemma 5 are bounded), and the direction is in one of the arcs J_out or J_in of Lemma 2; so they leave U_0.

*If Δ(d,e)=0,* then κ_i=R_i=L_i^q are three connections close to Y=c_iZ; p and q have zero 1-jets and quadratic parts close to those of v̂[0], so they are six-saddles. The bounded faces contain no other separatrices of p,q, so α∈𝐓.

*Conversely let α∈𝐓.* By 2.1, (2.9) and Lemma 5 it corresponds to some (d,e). The three connections use only separatrices that do not leave U_0: three at p, R_1,R_2,R_3, and three at q. By (2.8), one of them, κ_2, is L_2^q=R_2, from q to p, and it is the middle one at both points. The other two are R_1 and R_3; as three disjoint arcs joining p and q have opposite cyclic orders at p and q, R_1=L_1^q=:κ_1 and R_3=L_3^q=:κ_3. We claim that κ_i intersects {X=½} near c=c_i exactly once; then Δ_i=0. Let σ be a short transversal segment on {X=½} around c=c_i. The first intersection of κ_i (following R_i from p) and the last one (following L_i^q backwards from q) with {X=½} lie on σ (for i=2, where the motion starts at q, the roles of R_2 and L_2^q are exchanged). If they are different, let A,A'∈σ be two consecutive intersections of κ_i with σ, A' later than A. The closed curve J=κ_i[A,A']∪[A',A]_σ is a Jordan curve; all orbits cross [A,A']_σ in the same direction, so the past of κ_i before A and its future after A' are in different components of R²∖J, and so p and q are in different components, say 𝒟_p,𝒟_q (the past belongs to 𝒟_p for i=1,3 and to 𝒟_q for i=2). Some κ_j, j≠i, goes in the opposite direction, from q to p if i=1,3 and from p to q if i=2. It must cross J, hence the segment, and in the direction opposite to that of κ_i: a contradiction. So Δ_i=0 for i=1,2,3.

Hence, near α=0, 𝐓 corresponds to the zeros (d,e), d>0, of Δ near (0,0). By Lemma 6 and the implicit function theorem these are the points e=e_T(d), 0<d<d_0, with e_T smooth on [0,d_0), e_T(0)=0. Put α_T(d)=(d^{w_j}α̂_j(d,e_T(d))). It is injective, since d=x_q−x_p, and by (2.9), d is small if α_T(d) is. (a),(b) follow from 2.1 and the above; each bounded face contains exactly one of the two antisaddles, because its boundary is a coherently oriented closed curve with hyperbolic corners, so the total index inside is 1 (index formula of 3.3). (c): for d→0 the rescaled field tends to v̂[0]=Σ_il_iΠ_{j≠i}(Y−c_jZ)·J∇(Y−c_iZ) (this field has the three invariant parabolas and principal part v*, so it is (2.10) with e=0); since Y−c_iZ vanishes at p and q, its quadratic parts there are (2.1) with ℓ_i=Y+c_iX, resp. ℓ_i=Y−c_i(X−1), and residues exactly l_i. By continuity l^p(d),l^q(d)→l. ∎
