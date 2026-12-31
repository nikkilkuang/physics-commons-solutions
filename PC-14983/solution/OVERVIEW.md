# Guide through the proof (two pages; not part of the proof)

The complete statement and proof are in `solution.md` / `solution.pdf`. Figure 1 there shows the three configurations (𝐓, 𝐓', Σ), Figure 2 the separatrix positions used in Lemma 4, Figure 3 the passages near I and I' used in Proposition 5. This page says what each step achieves, how the parameters are counted, and where an error would do most damage. Notation as in the solution.

## The difficulty
For α≠0 moderate equivalence gives only this: h is a homeomorphism of the parameter germs, and the *single* fields v_α and ṽ_{h(α)} are orbitally equivalent in a fixed neighbourhood of the equilibria. Joint continuity of **H**(α,x)=(h(α),H_α(x)) is available only at α=0, and the proof uses it only at the equilibrium. So an invariant of the local family must be obtained from topological properties of the nearby single fields and from the way in which the sets of parameters with such properties accumulate at 0. The known mechanism (two sequences of sparkling saddle connections, Ilyashenko–Kudryashov–Schurov) produces a ratio of logarithms of saddle exponents. In a local family these exponents are functions of α and in general have no limit for α→0. The point of the construction is a central field for which topologically distinguished parameters exist along which they do have a limit, given by the principal part.

## The central field
v_0=v*+(higher order), with the first integral Π|y−c_ix²|^{l_i} of v*. The residues l_1:l_2:l_3 are the data that survive. Transversality to this class costs 15−3=12 parameters (15 coefficients of weighted degree ≤2, three directions of the group G₃).

## The chain of distinguished parameters

| set | what the field has there | conditions | dimension in R^12 | what is known there |
|---|---|---|---|---|
| 𝐓 (section 2) | two six-sector saddles p,q joined by three connections | 2·4 (two zero 1-jets, up to position) + 3 connections = 11 | 1 | it is *one* curve α_T(d); the residues of the quadratic parts at p and q tend to l for d→0 |
| 𝐓' (section 3) | six saddles with nine connections (graph 𝒢, four triangles) | 9 connections | 3 (coordinates d, ε_p, ε_q) | near 𝐓 the two small triangles are almost straight, so the six exponents are close to l_i/l_j; the nine gaps are independent |
| Σ (4.1, 4.2) | two polycycles γ=(S_2,S_1,M), γ'=(S_2,S_1,M') with the common edge E: S_2→S_1, and a separatrix winding onto each from inside (onto γ' in negative time) | 5 connections | 7 | λ(γ)≈l_3²/(l_1l_2)>1, λ(γ')≈l_2l_3/l_1²<1; Σ accumulates at the points of 𝐓' (this is where l∈Λ is used) |
| 𝐃⊃𝐁,𝐁' (4.3) | the four other connections persist, E is broken by ε; 𝐁, 𝐁': additional sparkling connection | 4 (and one more on 𝐁, 𝐁') | 8 (and 7) | for ε>0 sheets of 𝐁 and 𝐁' accumulate at Σ |

## Key formulas
1. *Uniqueness of 𝐓.* Along the parabola y=c_i x(x−d) through p and q the field crosses with the speed x²(x−d)²(ξ_i+O(ρ²)). If |ξ_i| is larger than the error term, all crossings go in one direction, and a finite case check (Lemma 4) shows that three connections are impossible. So all ξ_i are O(ρ²), and after rescaling by d the implicit function theorem gives one curve (Lemmas 5, 6).
2. *Straight triangles.* A quadratic field with six hyperbolic sectors at infinity and a triangle of saddle connections has three invariant lines (Lemma 8: convexity and a sign argument). For such a field the exponent of the vertex between ℒ_i=0 (incoming) and ℒ_j=0 (outgoing) is l_i/l_j.
3. *Hidden pair.* If a point at distance t from a reference orbit on a line with number i gets the "level" l_i ln(1/t), then passing a saddle along its separatrices does not change the level (up to small errors), and passing it on the side of a reference orbit that misses the separatrix changes it by an explicit piecewise linear map. The first return map near γ increases the level, up to small error terms, by at least ½(l_3/l_2−1)η+(l_3²/(l_1l_2)−1)(level−η) (formula (4.4)); both coefficients are positive for l∈Λ. So R(t)<t for the return map R of all orbits that pass between E and I; they all wind onto γ, and the outgoing separatrix w of the saddle I hidden inside γ is one of them.
4. *Densities.* On 𝐃 the separatrix w hits the incoming separatrix of S_1 at parameters ε_n with ln ln(1/ε_n)=n ln λ(γ)+O(1), and the incoming separatrix w' of I' (which winds onto γ' in negative time) meets the outgoing separatrix of S_2 at parameters ε'_n with ln ln(1/ε'_n)=n |ln λ(γ')|+O(1), for the same sign of ε. So the numbers of sheets of 𝐁' and 𝐁 with a gap larger than ε have in the limit ε→0 the ratio φ=ln λ(γ)/|ln λ(γ')|.
5. *Transfer.* h maps each of the sets to the corresponding set of the second family; the number of sheets met by a path is preserved, so φ̃∘h=φ on Σ. The limits Σ→𝐓'→𝐓→0 give A_1/A_2 or A_2/A_1 (the two cases are mirror images) with A_1=ln(l_3²/(l_1l_2)), A_2=ln(l_1²/(l_2l_3)). Hence m=|ln(A_1/A_2)| is invariant.

## Where to look first for an error
- Lemma 4 (case check) and the use of the last condition in the definition of 𝐓.
- Lemma 9 (the limit of small triangles; why saddles and the antisaddle cannot merge in the limit).
- Proposition 3: the coordinates (3.5) up to ε_p=ε_q=0 and Lemma 11, because they give the independence of the nine gaps at *every* point of 𝐓' near 𝐓.
- Proposition 5: sides and signs of the passages near I and I', and that δ_0 depends only on l.
- Proposition 6 (1): that on 𝐃 only the intended connections are possible, and that both sparkling sequences lie on the same side ε>0.
- Beginning of section 5: that all sets are defined by topological properties of single fields in a fixed neighbourhood.

`reviews/SUMMARY.md` lists which statement was checked by which referee and by which program.
