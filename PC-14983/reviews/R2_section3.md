# Referee report R2: Section 3 of `reviews/v1/solution_v1.md`

(md5 of the file reviewed: 9d43fc777f16c006ba43a61d89e98386. Scope: Lemmas 7–11, Propositions 2 and 3, the set 𝐓', formulas (3.2)–(3.4), and what section 4 takes from section 3. Sections 0–2 were read and taken as given. "l. N" = line N of the file. All scripts are in `reviews/scratch_B/`.)

## Overall result

I was asked to assume that a step is wrong and to find it. In section 3 I found **no false lemma or proposition and no FATAL error**. I found six missing arguments (GAP). All six can be repaired in a few lines; the repairs are written out below. One of them (issue 1) is needed by section 4 and must be added. The rest are wording.

---

## (a) Issues

### Issue 1. GAP (repairable; needed by section 4). The free separatrices leave U_0
**Location:** 3.4, last paragraph, l. 295: "For α∈𝐓' close to α_T(d) they follow the corresponding separatrices of p,q and leave U_0."

**What is missing.** No reason is given. This sentence is the only source for (Sk3) for Sk(α), hence for the use of Lemma 7 near α' in Propositions 4 and 6, and for (F4) in Proposition 6. Lemma 9 only gives convergence on compact sets of the rescaled variable ζ. Step (2) of its proof only says that such an orbit leaves the disc 𝒩_p inside a fixed arc around one of the six directions. That is not yet "follows the separatrix of p", and it says nothing about what happens outside 𝒩_p.

**Repair.** Near p the two bounded faces of R²∖Θ lie between κ_1 and κ_3. So the arcs of Lemma 2/step (2) around the directions L_1,L_2,L_3 can be chosen so that their intersection D with ∂𝒩_p is a compact subset of the unbounded component of R²∖Θ (same at q with R_j^q). For α∈𝐓' close to α_T(d) a free separatrix is at |ζ|=R in such an arc, by Lemma 9. By step (2) it stays in the sector until it leaves 𝒩_p, so it meets D. The second half of the proof of Lemma 7, applied to α_0=α_T(d), Sk=Θ, says that for α near α_T(d) every orbit through D leaves U_0 in one time direction. In the other direction the free separatrix tends to a saddle. So it leaves U_0.

**Check** (`test_free.py`; non-integrable example, d=0.05). Largest distance at the exit from a large region between a free separatrix and the corresponding separatrix of p or q: 1.3e-2, 1.3e-3, 1.3e-4 for ε_p=ε_q=1e-2, 1e-3, 1e-4. The statement is true.

### Issue 2. GAP (repairable). The parameters (d,ε_p,ε_q,ŵ^p,ŵ^q,e)
**Location:** 3.5 (2), l. 304: "Let β̂_p(α) be the point of this branch of unit size, and write (Â,b̂)=β̂_p(α)+ŵ^p … So near α_T(d) the parameters are (d,ε_p,ε_q,ŵ^p,ŵ^q,e)".

**What is missing.**
- The branch of fields (3.1) depends on Q̄_α, so β̂_p(α) depends on α, which is what is being parametrised. The definition is implicit, and that it gives coordinates has to be proved.
- "Unit size" is not defined (a norm homogeneous under (A,b)→(εA,ε²b) is needed).
- The reader must be told that the moving base point is essential for (4), l. 320, "so ∂g^p/∂e→0". With a base point that does not move with Q̄_α this is false: numerically ∂g^p/∂e then has entries that do not decay as ε→0 (up to 0.53 for c=(−1,0,1), l=(3,1,4); up to 0.30 in the non-integrable example). The limit matrix would be only block triangular (still invertible).

**Repair.** Put δ_ε(A,b)=(εA,ε²b). The system β^p=δ_{ε_p}(β̂_p(α)+ŵ^p), β^q=δ_{ε_q}(β̂_q(α)+ŵ^q), with (d,e) given, has a right-hand side whose α-derivative is O(|ε_p|+|ε_q|). By the implicit function theorem α is a smooth function of (d,ε_p,ε_q,ŵ^p,ŵ^q,e), also at ε_p=0, ε_q=0. For ε_p,ε_q>0 it is a diffeomorphism onto a product of cones, because the branch is one orbit of δ_ε and ŵ^p is transversal to it.

**Check** (`test_blockdiag.py`, moving base point). max|∂(g^p,g^q)/∂e| = 8.2e-3, 2.5e-3, 8.3e-4, 2.5e-4 for ε=1e-2, 3e-3, 1e-3, 3e-4. So (4) is correct as the author defines things.

### Issue 3. GAP (repairable, small). Lemma 11
**Location:** l. 312–318.
- The derivative with respect to ŵ^q (for the half of the gap coming from p) is not treated, although the statement includes it and (4) needs it. Also not mentioned: Q̄_α, the slope of L_1, the cubic terms and p(α) depend on ŵ^p and ŵ^q through β^p,β^q. Repair: these dependences go through β^p=δ_{ε_p}(…), β^q=δ_{ε_q}(…), so they contribute O(ε_p) and O(ε_q) to φ, uniformly in x; the estimate in the text then gives v=O(ε_p+ε_q).
- **Sign error.** By l. 298 a gap is "separatrix of v minus that of w". For I'→I this is (q-side minus p-side), while Δ_2 in 2.4 (l. 198) is R_2 minus L_2^q (p-side minus q-side). So the limit of (Δ^ε_1,Δ^ε_2,Δ^ε_3) is (Δ_1,−Δ_2,Δ_3), not Δ. Harmless for the invertibility.

**Check.** With the sign corrected, max|∂Δ^ε/∂e−∂Δ/∂e| = 3.8e-3, 1.9e-3, 9.1e-4, 3.0e-4 for the same ε; |∂Δ^ε/∂ŵ^p| ≈ 0.74 ε_p, |∂Δ^ε/∂ŵ^q| ≈ 0.69 ε_q (`test_ratio.py`).

### Issue 4. GAP (repairable; not used later). "𝐓' is locally given by the nine equations b_{vw}=0"
**Location:** l. 298. That b=0 implies α∈𝐓' is clear. The converse is not: near α'∈𝐓' a point of 𝐓' could realise 𝒢 by connections that follow longer walks.

**Repair.** Let α∈𝐓' be near α'. By Lemma 7 its nine connections follow walks in 𝒢. With the counting of the proof of Proposition 4 (n_a=ν_f+ν_{f'} or ν_f), the closed curve Γ_f(α), which has exactly one antisaddle inside, has ν = indicator of one triangle g(f). So it passes once along the three arrows of g(f) and along no other arrow. Hence its three saddles are the three vertices of g(f), each connection is one arrow long, and the three gaps vanish. Since f↦g(f) is injective (four discs, four different antisaddles), all nine gaps vanish. Otherwise delete the sentence.

### Issue 5. GAP (trivial). 3.2, l. 238
- "if the multiplicity is 4, index ≤2" is not in Lemma 3. Reason: the index is that of the quadratic part (P_2,Q_2 without common factor); P_2/Q_2 has degree 2 as a map of RP¹, so |index|≤2 (the argument is in 2.2).
- "has the bounded faces Φ_f only": give the reason. Sk(α) is a connected plane graph with 6 vertices and 9 edges, so by Euler's formula it has 5 faces. The Φ_f are four of them, since they do not meet Sk(α).

### Issue 6. GAP (trivial). The index formula of 3.3, l. 241
It is stated without proof, and Lemma 9 (5) uses it for degenerate vertices with parabolic sectors and possibly for polycycles with one vertex. It is correct. Proof to insert: let the flow go counterclockwise along C (otherwise reverse time), interior angle θ_v at v, and move C slightly inwards. Around v the moved curve runs clockwise through the interior corner, and there the field turns by −θ_v+π(h_v−e_v) (a parabolic, hyperbolic, elliptic sector of opening θ contributes θ, θ−π, θ+π for counterclockwise motion). The tangent of C turns by π−θ_v at v. Along the connections field and tangent agree. Hence 2π·index = 2π+πΣ_v(h_v−e_v−1). State that one vertex is allowed.

### Issue 7. MINOR. Lemma 7, l. 223
"If t'≪t_0" should be made precise: choose t_0>t_1>t_2>t_3=t' with P^{±1}(t)<t_i for 0<t≤t_{i+1}. For α near α_0 the return map of u_α is close to P^{±1} on the compact interval that matters, so an arc from D has at least two crossings with τ before it first enters 𝒞(t').

### Issue 8. MINOR. Lemma 9
- "on a small disc 𝒩" (l. 259): say that the size depends only on w_∞ (needed in step (2)).
- l. 263: Andreev's theorem is about nilpotent points; semi-hyperbolic points are a separate classical case. Neither is in the list "Standard facts used without a source that was opened" (l. 472). Add them.

### Issue 9. MINOR. Lemma 10, l. 308
L_k^η is only defined up to a factor, so m_k only modulo multiples of L_k. "m_k is constant" means constant along L_k=0. Say that this constant is the m_k used in the next sentence.

### Issue 10. MINOR. Proposition 3 (4),(5)
The proposition is about the b_{vw}, the proof about (g^p,g^q,Δ^ε). Add: where a gap vanishes, its differential for two choices of section and coordinate differs by a nonzero factor.

### Issue 11. MINOR. Notation
κ_i means a connection, the slope of L_1 (Lemma 11) and a leading coefficient (Lemma 10). 𝒜 is the parameter neighbourhood (l. 79) and a function of κ (Lemma 11). P is a field component and a return map (Lemma 7). D, K, N, ℓ, h also have several meanings.

---

## (b) What was verified, and how I tried to break it

**Lemma 7.** Re-derived line by line. Tried: a return map equal to the identity (integrable case), orbits crossing Sk after perturbation, orbits touching ∂U_0, limit sets that are non-simple closed curves, closed orbits around Sk (excluded: index −2≠1). No gap apart from the quantifier in issue 7. (Sk1)–(Sk3) for Θ: (Sk1) is the definition of 𝐓 plus Prop. 1(a); (Sk2) holds since κ_1,κ_3 both go p→q; (Sk3) is the last clause of Prop. 1(b). For Sk(α), α∈𝐓' near α_T(d): (Sk1) from 3.2; (Sk2) since the outer 6-cycle has the source S_1 and the sink S_2; (Sk3) needs issue 1.

**Definition of 𝐓' and the count.** Six points of index −1 leave multiplicity ≤4 and index +4, which forces four simple antisaddles and six simple saddles. Disjointness: from Φ_f∩Γ_{f'}=∅ for all pairs, two of the Jordan domains are equal or disjoint. Correct.

**Index formula.** Derived as in issue 6. Tested on 43 coherently oriented cycles in Hamiltonian line arrangements with double, triple and quadruple points; corners with h_v=3 occurred at double and at triple points; 18 cycles were also checked by the direct winding number of the field (`test_index.py`). One-vertex cases: saddle-node loop, cusp loop, nilpotent saddle loop, index 1 each (`test_index2.py`).

**Lemma 8.** Every step re-derived: the cross product is (J_3,J_2,J_1) up to one factor, so the barycentric coordinates of N are proportional to 1/J_i; four points on a generic line would need three zeros of a quadratic; K lies on the side of the line A_1A_2 opposite to A_3. Search for a curved triangle (`test_lemma8b.py`): Newton iteration on the three gaps from random quadratic fields with three saddles. 2715 solutions, largest normal component of the field on a side line 7e-10, no curved triangle. Limitation: in all these runs every side starts towards the next vertex; runs started with other separatrix branches dropped out before converging. A separate search over all other branch patterns (`test_lemma8d.py`, about 4·10⁴ random fields with three saddles) had only 42 valid starting points, all with one reversed branch, and gave no triangle. So for reversed branches the numerical evidence is thin; there I rely on the proof.

**Lemma 9.** Every step re-derived; I looked for other collisions in (3) (two saddles: index −2 with multiplicity 2, impossible), for a limit path into the antisaddle or a closed orbit, and for a turn passing a vertex twice. Numerical attack (`test_lemma9.py`): quadratic fields plus random cubic terms of size ε, vertices fixed. ε=0.03: 491 triangles, largest side deviation 2.45ε, median 0.73ε. ε=0.003: 834 triangles, largest 2.62ε, median 0.73ε. No second branch of solutions (same limitation on the separatrix branches as for Lemma 8).

**Proposition 2 and (3.2).** Independent enumeration (`enum_prop2.py`): all 20 splittings of the six vertices into two groups of three, all walks of the nine arrows along κ_1,κ_2,κ_3, with the condition that the four triangles enclose the four different antisaddles. Exactly two assignments survive, (X) and (X*). Matching the exits with the two branches of straight triangles at p and at q gives exactly the table (3.2), and for (X*) the table with 1↔3. (3.4) follows: 2ln(l_3/l_1)+ln(l_1/l_2)=A_1, 2ln(l_3/l_1)+ln(l_2/l_3)=−A_2.

**Proposition 3 (1).** Exact linear algebra in the 15-dimensional space (`test_coords.py`, three choices of c, l, ξ): d(β^p,β^q) has rank 8; its 7-dimensional kernel is spanned by the G₃-directions, the e-directions and the scaling, and only the scaling changes x_q−x_p.

**Lemma 10.** `test_lemma10.py`, three examples: numerical derivative of each gap = ω_k·j_k (relative error at most 2e-4); rank ω = 3; ω vanishes on the derivatives of (3.1) with respect to h; singular values of ω on 𝔅_p (24.1, 17.8, 0.42), (1651, 1183, 9.0), (67.3, 8.2, 1.8), so rank 3.

**Proposition 3, existence, exponents, transversality.** Newton solution of the nine gap equations (`test_prop3.py`, `test_ratio.py`):

| example | (ε_p,ε_q) | max gap | smallest singular value of the 9×9 matrix |
|---|---|---|---|
| c=(−1,0,1), l=(3,1,4), polynomial | 0.02 … 0.0002 | <3e-10 | 0.208–0.209 |
| c=(−1,.3,1.5), l=(1.5,1,1.7), polynomial | 0.05 … 0.002 | <5e-10 | 0.340–0.352 |
| c=(−1,.3,1.5), l=(3,1,4), d=0.05, random terms of degree 4 | 0.01 … 0.0005 | <4e-10 | 0.150–0.152 |
| same, ε_p/ε_q = 100, 1/100, 1/100 | 1e-2 … 1e-5 | <3e-10 | 0.151–0.152 |

Exponents in the third example at (5e-4,1e-3), computed / limit (3.2): I .22332/.22327, S_1 1.37783/1.37786, M 3.25019/3.25055, I' 2.89953/2.89975, S_2 1.34179/1.34182, M' .25706/.25701; the error decreases like ε. In the two polynomial examples the exponents equal l_i/l_j to within 3e-9.
The sums in (3.4) for the perturbed example: d=0.05: 1.7932, −0.7439; d=0.01: 1.6970, −0.7975; d=0.002: 1.6786, −0.8082; limits A_1=1.6740, −A_2=−0.8109 (`test_dlimit.py`).
Topology of a computed point (`test_topology.py`): windings of Γ_{f_1},Γ_{f_12},Γ_{f_23},Γ_{f_2} around their antisaddles +1,−1,+1,−1, one antisaddle in each disc, no saddle inside, the six free separatrices leave along the directions listed in 3.4.
(Incidentally, Lemma 6: ∂Δ/∂e = diag(−0.37906, 1.27304, −0.33333) in the first example, equal to the closed formula.)

These are floating-point computations, not interval arithmetic. They support the proofs but do not replace them.

**"All points of 𝐓' near α_T(d) are transversal".** The argument by sequences in (5) is complete: Lemma 9 puts every such point into the cones with ŵ→0, on the branch fixed by I=L_2∩L_3, I'=L_1∩L_2. I looked for points of 𝐓' with unequal scales inside one triangle (excluded by Lemma 9) and with very different ε_p, ε_q (table: no loss of rank).

**Use of section 3 in section 4.** Used: (3.4); (Sk1)–(Sk3) for Sk(α'); the six free separatrices leave U_0; independence of the nine gaps at α'; the index formula; the lines carrying the arrows; the cyclic orders "Corners". All are what section 3 states (the free separatrices and (Sk3) only after issue 1). The six cyclic orders in section 4 agree with those of the computed point. I did not referee the arguments of section 4 themselves.

---

## (c) Verdicts

| item | verdict |
|---|---|
| Lemma 7 | CORRECT (make t' precise, issue 7) |
| 3.2: 𝐓', multiplicity count, discs, faces | CORRECT (add the two one-line reasons of issue 5) |
| Index formula 1+½Σ(h_v−1) | CORRECT (proof to be added, issue 6) |
| Lemma 8 | CORRECT |
| Lemma 9 | CORRECT |
| Proposition 2, (3.2) | CORRECT |
| (3.3), (3.4) | CORRECT |
| 3.4, free separatrices and (Sk1)–(Sk3) for Sk(α) | CORRECT AFTER REPAIR (issue 1) |
| Lemma 10 | CORRECT |
| Lemma 11 | CORRECT AFTER REPAIR (issue 3) |
| Proposition 3 | CORRECT AFTER REPAIR (issues 2, 3, 10) |
| "𝐓' is locally given by b_{vw}=0" | true, NOT PROVED in the text, not used (issue 4) |
