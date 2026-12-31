
## 6. Conditions, checks, relation to the literature

### 6.1 All openness and genericity conditions, and how each is verified
*Assumptions on the family* (they define 𝔉; there are no others):

| condition | type | verification |
|---|---|---|
| c_1<c_2<c_3 (three different invariant parabolas of the principal part), l_i>0 | open condition on the principal part of v_0 | read off from v_0; for the example below c=(0,1,3), l=(3,1,4) |
| l∈Λ: l_3²>l_1l_2, l_1²>l_2l_3 | two strict inequalities (they imply l_2<l_1, l_2<l_3) | for l=(3,1,4): 16>3, 9>4 (integers) |
| (B): transversality of the family to the class (A) | a 15×15 determinant ≠0 | for the example: exact rational determinant −2774 (`code/check_algebra.py`) |

*Transversality and nondegeneracy statements used in the proof*, roughly in the order of the text. They are proved for every family in 𝔉; none of them is an additional hypothesis and none is verified numerically:

| statement | where proved |
|---|---|
| the group directions ∂_x, x∂_y, ∂_y act with rank 3 modulo degree ≥3 (so the codimension is 12) | 1.2: equivalent to p_1²≠4Lp_2, true because G changes sign at c_1,c_2,c_3 |
| the three monomials omitted in N_1,…,N_12 (degrees 1,2,2) can be chosen complementary, for v_0 and also for v* | Lemma 1; 2.1 (triangular form with respect to the degree) |
| G has two different real roots g_1,g_2, and H(g_i)≠0 (so the multiplicity of v_0 at O is 10) | 1.1: G changes sign at c_1,c_2,c_3; H(g_i)=F(g_i)≠0, because g_i is none of the c_j (Lemma 3) |
| zeros of the angular equation are simple, radial and angular rates have opposite signs; the direction x=0 is not characteristic | Lemma 2: F'(c_i)=−2LG(c_i)/l_i; −2yP*=−2Ly³ on x=0 |
| ∂_y²P≥L on U_0 (so the two points p,q have different abscissae) | 2.1: L>0, N_0 and 𝒜 small |
| Ψ_0 is a global diffeomorphism | 2.1: derivative at 0 invertible, compatible with dilations |
| the quadratic parts at p and q have no common factor, three simple invariant lines and six hyperbolic sectors | 2.1 (multiplicity exactly 4), 2.2 (ψ has no critical points because the index is −2; three simple roots of n_p, n_q, which alternate with those of G_p, G_q), Prop. 1 (c): residues close to l_i>0 |
| the 15 interpolation conditions at (0,0), (1,0) are independent | 2.4, Lemma 5 |
| the zeros (0,c_i), (1,c_i) of the strip system (2.11) are hyperbolic saddles | 2.4: G(c_i)≠0, F'(c_i)≠0 |
| the three gaps Δ_i of the double eye have independent derivatives | Lemma 6: k_i=−4^{L/l_i}∫_0^1\|Z\|^{L/l_i−1}dX/G(c_i)≠0, convergent because L/l_i>1 |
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
*Smallness conditions.* The words "small", "close" and "large" are used in this order of choices: the family determines N_0, C_0, 𝒜, d_0 (section 2); then d<d_0; then α'∈𝐓' close to α_T(d); then η large, which gives points of Σ close to α'; then α_0∈Σ close to α'; then the box 𝒩_0 at α_0 (with r outside two discrete sets, Prop. 6 (3)). Each choice depends on the previous ones. No uniformity with respect to d, α' or α_0 is needed, because the limits at the end of section 5 are iterated (first α_0→α', then α'→α_T(d), then d→0). The only constant that must not depend on d and α' is δ_0 in Proposition 5; it depends only on l.

### 6.2 What is used of the equivalence
Only (E1)–(E3), i.e. items 2 and 4 of [GI, Def. "def-moderate-local"]. The joint continuity of **H** on separatrices, cycles and on the boundary of the limit sets (item 5) is not needed, and no continuity of H_α with respect to α at α≠0 is used: at the points α_T(d), α', α_0 ≠0 only the topological structure of the single fields and the continuity of h enter. So the invariant is forced already by the weaker relation.

### 6.3 An explicit family
c=(0,1,3), l=(3,1,4):

  x˙ = 8y²−19x²y+9x⁴ + α_1+α_2x+α_3y,
  y˙ = 26xy²−30x³y + α_4+α_5x+α_6x²+α_7x³+α_8x⁴+α_9y+α_10xy+α_11x²y+α_12y².

The local family at (0,O) belongs to 𝔉 (check of (B): determinant −2774); m=|ln( ln(16/3)/ln(9/4) )|=0.724775…. For this family the curve 𝐓 of Proposition 1 is explicit (`code/check_example.py`, exact): for δ=(d/2)²>0

  α_1=−657δ²/361, α_3=73δ/19, α_5=−1836δ²/361, α_7=540δ/19, α_10=−366δ/19, all other α_j=0;

the field then has the invariant parabolas y=18δ/19+c_i(x²−δ), i=1,2,3, which meet in the two points p,q=(∓√δ, 18δ/19) with zero 1-jet and with residues exactly 3:1:4, and two simple antisaddles on x=0 (multiplicities 4+4+1+1=10). Points of 𝐓' are obtained, e.g., from the fields Σ_il_iΠ_{j≠i}(y−g_j(x))·(1,g_i'(x)) with three invariant parabolas y=g_i(x), g_i''=2c_i, for which g_1−g_2 and g_2−g_3 have two real roots each and these interlace. The parabolas then meet pairwise in six points; these are the six saddles, and the nine arcs between neighbouring ones on the parabolas are the connections (type X if the smallest of the four roots belongs to g_1−g_2, otherwise type X*; these fields have the first integral Π|y−g_i(x)|^{l_i}, so the exponents of the six saddles are exactly the right hand sides of (3.2), for type X* with 1 and 3 exchanged, with l in place of l^p,l^q; exact check for ten examples: `code/check_three_parabolas.py`). By part (i) of the Theorem every family C^6-close to it has exactly one nearby point of the same class; m varies continuously and is not constant: e.g. replacing l by (3,1,3) gives m=0 and l=(3/2,1,17/10) gives m=0.849975….

### 6.4 Computations
1. `code/check_example.py` (exact, sympy): the closed form of 𝐓 for the example in 6.3; `code/check_three_parabolas.py` (exact): the remark on points of 𝐓' in 6.3. `code/check_graph.py` (exact): the combinatorial data of 3.2, 3.4 and 4 (cyclic orders of the separatrices, corners, faces, free separatrices, computed from explicit fields; the closed walks (4.2), (4.3) as the only ones with the given winding numbers; the corners used in Proposition 6 (1); the time-reversal symmetry used in Proposition 5 (4)). `code/check_algebra.py` (exact, sympy, about 10 s): all displayed formulas of sections 1–4 that are identities, the rank statements of Lemma 1, Lemma 5 and Lemma 10 (symbolically, for all l_i>0), condition (B) for the example, the table (3.2) from the graph 𝒢.
2. `code/check_T_combos.py`: the case analysis of Lemma 4 by enumeration (108 combinations, none survives).
3. *Numerical illustration of Propositions 1–3 with terms of higher degree (not part of the proof).* `code/check_double_eye.py` and `code/check_triangles.py` use the rescaled field u_d=v*+Σβ_kN_k+dR_1+d²R_2 (c=(−1,0.3,1.4), l=(3,1,4), R_1,R_2 fixed fields of degree 4 and 5, d playing the role of the scale in (1.3)). First the double eye is computed (12 affine conditions and Δ=0; max|Δ_i|<10^{−13}, |e|/d between 0.88 and 1.06); then, near it, points of 𝐓' with triangles of size ∼ε (all nine gaps <3·10^{−12}). The exponents at 𝐓' differ from the limits (3.2) by O(ε); the ratio (a_{S_1}+a_{S_2}+a_M)/|a_{S_1}+a_{S_2}+a_{M'}| behaves as the proof says:

| d | residues at p (l_2=1) | residues at q (l_2=1) | ratio at 𝐓', ε=0.04 / 0.02 / 0.01 | limit ε→0 from (3.2) |
|---|---|---|---|---|
| 0.10 | 3.284, 4.372 | 3.397, 4.492 | 1.8741 / 1.8737 / 1.8735 | 1.8732 |
| 0.05 | 3.147, 4.194 | 3.210, 4.264 | 1.9543 / 1.9542 / 1.9541 | 1.9541 |
| 0.02 | 3.060, 4.079 | 3.086, 4.109 | 2.0162 / 2.0162 / 2.0162 | 2.0162 |
| 0 | 3, 4 | 3, 4 | — | A_1/A_2=2.0643 |

`code/check_melnikov.py` compares the formula of Lemma 6 for ∂Δ_i/∂e_j with difference quotients (all nine entries agree within 4·10^{−9}); `code/check_dulac.py` tests the normal form and the estimates in the proof of (4.1) in an example.
4. *Numerical illustration of Proposition 5 (not part of the proof).* `code/run_hidden_pair.py` integrates, with 200-bit Taylor arithmetic, a polynomial field obtained by perturbing three parabolas forming a point of 𝐓'; the perturbation (9 monomials) is found by a Newton–Broyden iteration such that the nine gaps have the values prescribed in the proof of Proposition 5. Then the separatrices of I and I' are followed. The table gives −ln(distance to E) on the sections S_2→I' and I'→I for the winding separatrix w after its first turn, and the prediction of the level formulas (which neglects bounded terms); on I'→I it has to exceed η for w to stay in the gate.

| l | η | residual of the nine gaps | w on S_2→I' (predicted) | w on I'→I (predicted) | gate η/l_2 | other separatrix |
|---|---|---|---|---|---|---|
| (3,1,4) | 40 | 10^{−45.9} | 41.2 (33.3) | 67.8 (60) | 40 | trapped |
| (4,1,3) | 40 | 10^{−44.0} | 23.3 (20) | 52.8 (50) | 40 | trapped |
| (3/2,1,17/10) | 80 | 10^{−44.7} | 73.6 (72) | 100.2 (98.7) | 80 | trapped |

In all three cases of the table the same holds for the incoming separatrices of I' in reversed time (logs `code/hp_a.log`, `hp_b.log`, `hp_c.log`).

5. `code/make_figures.py` draws Figure 1, `code/make_figures2.py` Figures 2 and 3.

### 6.5 Relation to the literature
The question is the last "Problem" of [IKS, subsection "Numeric and functional invariants in local and semilocal bifurcations"]: "may numeric or functional invariants occur in the moderate topological classification of families of vector fields in a neighborhood of a singular point?" The authors expect "hidden" sparkling saddle connections to appear in unfoldings of complex singular points. The theorem confirms this for numerical invariants, with 12 parameters. (For *strong* equivalence, where **H** has to be a homeomorphism in (α,x), it is known that already "families with very simple bifurcations may have numerical … and functional … invariants", see the remark after the definition of moderate equivalence in [GI] and the references there; the question concerns the weaker moderate equivalence.)
Taken from the literature: the invariance mechanism — a broken connection common to an attracting and a repelling polycycle, each with a winding separatrix, produces two sequences of sparkling connections whose relative density is a ratio of logarithms of characteristic numbers — and the estimates (4.1) are from [IKS] (a short proof of (4.1) is included in section 4). That such connections may be "hidden", i.e. appear between saddles born from the degenerate object itself, is an expectation stated in [IKS] after the Problem quoted above. For semilocal families it has been confirmed: according to the abstract of [I], Dukov and Ilyashenko [DI] constructed a hyperbolic polycycle with five vertices whose bifurcations in an arbitrarily narrow neighbourhood have a numeric invariant, and [I] constructs one with nine edges having a functional invariant in an open set of nine-parameter families. (I could read only the abstracts and the reference lists of [I] and [DI]; I do not know how close their polycycles are to the pair γ,γ' used here.)
New here, as far as I know: the treatment of the difficulty specific to local families, where the characteristic numbers of the saddles are functions of the parameters and have a limit only along suitable strata. This comprises the class 𝔉, the rigid stratum 𝐓 on which the vertices are determined by the principal part, the rigidity and transversality of 𝐓', and the hidden pair near it.
*Search for newer work* (30 December 2026): arXiv listings of math.DS (the 300 most recent entries) and math.CA (the 200 most recent) filtered by keywords, and author/phrase searches (Ilyashenko, Goncharuk, Kudryashov, Minkov, Shilin, Dukov; "local families", "moderate equivalence", "numeric invariants", "sparkling"). The lists of the 19 papers citing [IKS] and of the 12 papers citing [GI] in Semantic Scholar were also looked through by title; no paper citing [I] is listed there. The recent papers found, arXiv:2511.03062, arXiv:2603.05753, arXiv:2605.12636, arXiv:2510.07036, concern global or semilocal families; none treats moduli of local families at an equilibrium. The survey [GI2] compares the definitions of equivalence by many examples; only its abstract and reference list were accessible to me, and they do not mention local families.

### 6.6 Limitations
- k=12 is what this construction needs; nothing is claimed about the smallest possible k.
- One numerical modulus is obtained; functional invariants are not discussed. (Before the last limit d→0, the end of section 5 compares limits of φ at α_T(d) for single small d. With points of both types X and X* for V one gets a pair of numbers for every small d; whether the plane curve parametrised by d that arises in this way gives a functional invariant is not investigated here.)
- The condition l∈Λ is used in Proposition 5 and, through (3.4), in Propositions 4 and 6; for all inequalities reversed the same method should work, but this is not claimed.
- m=|ln(A_1/A_2)| is not a complete invariant, and only the unordered pair {A_1/A_2, A_2/A_1} is shown to be invariant.

## References
[GI] N. Goncharuk, Yu. Ilyashenko, *Large bifurcation supports*, arXiv:1804.04596v3, https://arxiv.org/abs/1804.04596 (definition of moderate equivalence in neighbourhoods of closed sets).
[IKS] Yu. Ilyashenko, Yu. Kudryashov, I. Schurov, *Global bifurcations in the two-sphere: a new perspective*, arXiv:1506.06797v2, https://arxiv.org/abs/1506.06797; Invent. Math. 213 (2018), 461–506 (the question; Lemma "lem:corr-map"; the mechanism of the common broken edge).
[I] Yu. Ilyashenko, *Functional invariants in semilocal bifurcations*, Regul. Chaotic Dyn. 30 (2025), 618–627, https://doi.org/10.1134/S1560354725040112 (abstract and reference list only).

[DI] A. Dukov, Yu. Ilyashenko, *Numeric invariants in semilocal bifurcations*, J. Fixed Point Theory Appl. 23 (2021), article 3, https://doi.org/10.1007/s11784-020-00837-x (abstract and reference list only).

[GI2] N. B. Goncharuk, Yu. S. Ilyashenko, *Various equivalence relations in global bifurcation theory*, Proc. Steklov Inst. Math. 310 (2020), 78–97, https://doi.org/10.1134/S0081543820050065 (abstract and reference list only).
Also opened (context, not used in the proof): N. Goncharuk, Yu. Kudryashov, N. Solodovnikov, *New structurally unstable families of planar vector fields*, arXiv:1908.02693v1; N. Goncharuk, Yu. Kudryashov, *Families of vector fields with many numerical invariants*, arXiv:2003.01269v2; the same authors, *Bifurcations of the polycycle "tears of the heart": multiple numerical invariants*, arXiv:1808.07459v3; Yu. Ilyashenko, S. Minkov, I. Shilin, *New numerical invariants of an unfolding of a polycycle "Tears of the Heart"*, arXiv:2511.03062v2; the same authors, *Diophantine "Tears of the Heart"*, arXiv:2603.05753v1; A. Dorovskiy, *Bifurcations and structural stability of generic PC-HC families*, arXiv:2605.12636v1; T. Bakiev, Yu. Ilyashenko, *Disconnected large bifurcation supports and Cartesian products of bifurcations*, arXiv:2510.07036v1.
Standard facts. For the following ones the statement used here was compared with the Wikipedia article (opened 30 December 2026): Malgrange's preparation theorem, algebraic version (https://en.wikipedia.org/wiki/Malgrange_preparation_theorem); Hadamard's lemma (https://en.wikipedia.org/wiki/Hadamard%27s_lemma); the Poincaré–Bendixson theorem (https://en.wikipedia.org/wiki/Poincar%C3%A9%E2%80%93Bendixson_theorem); Brouwer's fixed point theorem (https://en.wikipedia.org/wiki/Brouwer_fixed-point_theorem); invariance of domain (https://en.wikipedia.org/wiki/Invariance_of_domain); the definition of the fixed point index (https://en.wikipedia.org/wiki/Fixed-point_index); Bézout's theorem in the affine form with multiplicities, for two quadratic polynomials without common factor (https://en.wikipedia.org/wiki/B%C3%A9zout%27s_theorem); the implicit function theorem (https://en.wikipedia.org/wiki/Implicit_function_theorem); Nakayama's lemma, used in Lemma 3 together with the preparation theorem (https://en.wikipedia.org/wiki/Nakayama%27s_lemma); Sard's theorem, used in the form that almost every line is transversal to a given smooth curve (https://en.wikipedia.org/wiki/Sard%27s_theorem); existence of a C^r centre manifold (https://en.wikipedia.org/wiki/Center_manifold); Euler's formula for plane graphs (https://en.wikipedia.org/wiki/Planar_graph); Liouville's formula and Grönwall's inequality, used in the proof of (4.1) (https://en.wikipedia.org/wiki/Liouville%27s_formula, https://en.wikipedia.org/wiki/Gr%C3%B6nwall%27s_inequality).
Used as textbook facts without a source that was opened: smooth dependence of hyperbolic saddles and of their separatrices on parameters; the monotonicity of successive intersections of an orbit with a transversal; the decomposition of a neighbourhood of an isolated singular point of a polynomial field, to which some orbit tends with a definite direction, into finitely many sectors (needed for the quadratic fields in Lemma 9); Bendixson's index formula 1+(e−h)/2 and the rotation of a field in a hyperbolic or parabolic sector used in its proof; the rotation 2π of the tangent of a simple closed curve; invariance of the fixed point index under homotopies and conjugation.
