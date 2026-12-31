# Referee report R1: sections 0, 1, 2 of `v1/solution_v1.md`

Scope: Theorem (i), (ii), class of families, Lemmas 1-6, Proposition 1, and the way these results are used in sections 3-5.
Scripts: `reviews/scratch_A/` (s1 ... s17, s7d, `flow.py`; each runs in under a minute; s7 needs the arguments `540 1000` and `540 1540`, s9 `a 0.02` and `b 0.04`, and s8 must be run before s9 and s17); all formulas were re-derived by hand first, then tested. The program for Lemma 4 was written before opening the authors' `check_T_combos.py`.

**Outcome.** I worked under the assumption that a step is wrong. I found no wrong statement and no missing argument that I could not supply in a few lines. All issues below are MINOR. No FATAL, no GAP. Section (b) says how I tried to break each step.

---

## (a) Issues

| # | Location | Severity |
|---|---|---|
| M1 | Sec. 0, definition of the class, (B) | MINOR |
| M2 | Sec. 1.1, "Linear changes ... act on v* by (x,y)->(ax,by)" | MINOR |
| M3 | Theorem (ii) | MINOR |
| M4 | Sec. 1.4, definition of *connection* | MINOR |
| M5 | Sec. 1.5, proof of Lemma 3, "until 𝔄 is reached" | MINOR |
| M6 | Sec. 1.5 / 3.2, index of points of multiplicity 4 | MINOR |
| M7 | Sec. 2.1, (2.4), "Therefore" | MINOR |
| M8 | Sec. 2.3, "By the definition of 𝐓 the three connections are consecutive" | MINOR |
| M9 | Sec. 2.3, "changes the sign ... of all E_i" | MINOR (literally true only up to O(ρ²)) |
| M10 | Sec. 2.5, "first ... last intersection" | MINOR |
| M11 | Sec. 2, uniformity, order of the constants | MINOR |
| M12 | Notation; Prop. 1(b) "smoothly on α" | MINOR |

**M1.** (B) uses j, ∂_x, x∂_y, ∂_y "in" the coordinates of (A), but this is not said, and independence of the choice is not stated. With the reading "there are linear coordinates in which (A) and (B) hold" nothing breaks. Independence is true and needs two lines: two coordinate systems satisfying (A) differ by M(x,y)=(ax+ey, by), because the 2-jet Ly²∂_x must go to L'y²∂_x. M preserves the filtration by degree, and M_*∂_x, M_*(x∂_y), M_*∂_y are an invertible (triangular) combination of ∂_x, x∂_y, ∂_y modulo x∂_x, y∂_y, y∂_x. The brackets of the latter with v_0 have degree ≥3 and vanish under j. Test (s2): four random v_0 with random terms of degree 4-6 and random M: det(B) is multiplied by a nonzero constant (ratios 1, 3^14/2^14, 3^14, 3^14/2^28).

**M2.** The general admissible linear change contains the shear x->x+ey. It should be said that it changes only terms of degree ≥4. Optional remark that makes m intrinsic: the smooth change y->y+rx² gives c_i->c_i+r and leaves the l_i fixed (s16), so (A), (B), m do not depend on the restriction to linear coordinates.

**M3.** What the problem needs is that m is not constant on any nonempty open subset of the class. (ii) gives this only together with connectedness of Λ. Add: A_1, A_2 are linearly independent linear forms in (ln l_1, ln l_2, ln l_3), so A_1/A_2 is nonconstant on every open subset of Λ (and Λ is convex in the coordinates ln l_i).

**M4.** "whose α- and ω-limit sets are singular points" should read "each consist of one singular point (possibly the same one)". Homoclinic orbits must be included for "polycycle" and for Lemma 7.

**M5.** The chain 𝔄_0⊊𝔄_1⊊... is argued as if dim 𝔄<∞. A priori infinitely many zeros or a zero of infinite multiplicity must be excluded. Repair: if dim 𝔄≥11 (possibly infinite), replace 𝔄 by a quotient ⊕_{z∈F}E_z/((P,Q)+𝔪_z^r), F finite, of finite dimension ≥11; polynomials map onto it, and the chain argument applies.

**M6.** Section 3.2 uses "zero 1-jet and multiplicity 4 ⇒ index ≤2" and refers to Lemma 3, which does not contain it. It is true (a homogeneous quadratic field with isolated zero has degree in {-2,0,2}; 2955 random samples gave only these values, s17). Add it to Lemma 3.

**M7.** From "local diffeomorphism whose leading part is a global diffeomorphism" the estimate ρ≤C(d+|s|) needs one more sentence: for Φ(α,g)=j(g_*u_α) and the dilations δ_r, δ_{1/r}∘Φ∘δ_r→Φ_0 in C^1 on compact sets (by (1.3)), and |Φ_0|_w≥c>0 on the quasi-sphere |(α,g)|_w=1; hence |(α,g)|_w≤C|Φ(α,g)|_w near 0. Also Φ_0 has invertible derivative because the three dropped monomials have degrees 1,2,2 (block triangular), not just because (B) holds for v_0. (Other triples, of degrees 2,2,2, can be admissible for v_0 but would fail for v*; Lemma 1 correctly excludes them.) Φ_0 is in fact triangular, hence explicitly a global diffeomorphism.

**M8.** This is the step on which Lemma 4 depends most, and it deserves its reason: Θ is a planar theta graph; each bounded face has exactly one corner at p and one at q, these corners contain no separatrix by the last clause of the definition of 𝐓, so the three separatrices are consecutive, and the edge common to the two bounded faces is the middle one at both ends. The clause is indispensable: if "consecutive" is dropped, 20 of the 168 matchings survive the sign rules in each of the six sign cases (s4).

**M9.** Under (x,t)->(d-x,-t) the new S is -S_q=-(S+dH)+O(ρ²), so E_i^new=-E_i+O(ρ²); the hypothesis |E_i|≥Kρ² is not literally preserved. Harmless: the case analysis uses only the signs of ḣ_i, n_p(c_i), n_q(c_i), and these transform exactly (n_p<->-n_q). Say this instead. (My program treats all six sign cases directly, without the symmetries.)

**M10.** For i=2 the orbit starts at q: "first" and "last" have to be exchanged (first along L_2^q, last along R_2). The argument is the same.

**M11.** "Constants do not depend on α" hides the order of the choices, which is what guarantees one uniform neighbourhood. I checked that there is no circularity: (c,l) and the family → N_0, R_1, R_0 (Lemmas 2, 3, ∂_y²P≥L) → C_1 and the constants of (2.3), (2.4) → K → 𝒜 with Cρ<1/2, giving C_2, C_3 → d_1 (compactness on |α̂_j|≤C_2^{w_j}) → X_0 (depends on R_1C_2 and the arcs J) → neighbourhood of (d,e)=(0,0) for Δ and the implicit function theorem, d_0 → 𝒜'={2R_0ρ<d_0}. A sentence with this list would help.

**M12.** Collisions that meet inside one argument: R_0,R_1 (constants of Lemma 2) / R_i (separatrices) / R_α; A_1,A_2 in (0.2) / in (2.2); m (modulus) / m=S/G_p; α (old parameter) / α (coordinates in (1.2)); c (coefficient of g∈G₃) / c (direction). Prop. 1(b): "depending smoothly on α" should be "on d".

---

## (b) What was verified, and how I tried to break it

**Sec. 0, (E1)-(E3).** Compared with [GI] def-moderate-local: (E3) is item 4. Derivation of (E3) from joint continuity: checked; it needs Õ∈Ũ_α, which is assumed in the text.

**(1.1), class, Theorem (i), (ii).**
- s1: all identities symbolic; 15 monomials (6+9). Jacobian of (c,l)->coefficients of v* is -8L³Π_{i<j}(c_i-c_j)²≠0, so the v*[c,l] fill an open set of fields of degree 3 (needed for openness of (A), not said explicitly in the text).
- Independent count of the codimension: 14 conditions on the jet at a point, minus 2 for the position = 12.
- Openness (s3): family v*+Σα_jN_j+(deg 4-6), c=(-1,0,1), l=(3,1,4), perturbed by ε·(random field depending on α). Newton from 6 starting points always gives the same zero of Ψ (spread ≤1e-16); m=0.724775 (ε=0), 0.724871 (1e-4), 0.725735 (1e-3), 0.734611 (1e-2).
- (ii): A_1/A_2=2.0642669, 2.3395890, 1 for the three l in the text.

**Lemma 1.** s13, random family with linear and quadratic dependence on α: derivative of the new coordinates equals the projection along W (difference 9e-9), smallest singular value 0.64; dropped coefficients after g_α ≤1e-17.

**Lemma 2.** Signs of a and b' at the six zeros re-derived and computed (s11): alternate out/in. 40 random α with ρ=1, 48 starting points each on N=0.3, 0.6, 1, 2 (times ρ), with and without higher order terms: every orbit leaves in one time direction (0 failures of 15360).

**Lemma 3.** s10: 60 random α: resultant of degree 10 in all cases, sum of indices of the real zeros -2 in all cases. The inequality ≥4 and the case of a common factor (≥5) re-derived.

**(2.2)-(2.7).** s5: generic field with zero 1-jets at (0,0),(d,0), random terms of degree 4-7 and an O(ρ) perturbation of the principal part, symbolic in d, s_0, s_1, s_2: leading terms are exactly E_i in (2.5), (2.6), (2.7); the 15 low coefficients are weighted homogeneous as claimed. Smooth non-polynomial family (cos, sin, exp, α-dependent principal part), 240 random members, including the dangerous regime d≪ρ (ρ/d from 6 to 583, ρ from 1e-3 to 0.1), s12: sup over Π_i∩𝔅 of |ḣ_i/z²-E_i|/ρ² ≤9.3, |n_p(c_i)-E_i|/ρ² ≤0.07, |n_q(c_i)-E_i|/ρ² ≤0.12, ρ/(d+|s|) between 0.75 and 6.7. (Lemma 4 is really needed in this regime: S≈κG with κ≫d gives index -2 at both points.)

**Monotonicity of S/G_p, order of the roots.** s6, random (c,l,d,S): 1301 samples with index -2 at p, 4508 at q, 549 at both: no violation of monotonicity, of the interlacing, or of the six equivalences with sgn E_i. All eight sign patterns of (E_1,E_2,E_3) occur.

**(2.8) and the above/below table.**
- s14: 1500 random fields v̂[e] with index -2 at p and q: 0 of 54000 positions and 0 of 18000 directions differ from the text; ḣ_i=Z²e_i exactly.
- s7: true saddle connections located by bisection in e (|e| up to about 20): 9578 connections, 0 violations of "starts above ⇒ ends above" (E_i>0) and its mirror image; 55 further changes of the end label were looked at separately: 54 are artefacts (classification of the exit direction, step limit), one is a homoclinic connection L_2^q→L_3^q at q, allowed by the table (s7d). R_1→L_1^q, L_2^q→R_2, R_3→L_3^q occur only at e_1=0, e_2=0, e_3=0 respectively, as the contact argument predicts.

**Lemma 4.** s4, tables generated from the sign pattern of n_p, n_q, G_p: identical with the tables in the text. 36 combinations (18 if opposite cyclic orders are imposed), six sign cases: 0 survivors, with and without the condition on cyclic orders. The authors' program (run on a copy) reports 108=18·6 cases, 0 survivors.

**(2.10), (2.11), Lemma 5.** Symbolic (s16). s8, smooth family with d-dependence through cos, sin, exp: at d=0 the 15 equations have one solution (23 converged Newton runs, spread 2e-15); the 15×15 determinant is -2112 for all tested |e|≤10, so the implicit function theorem is uniform.

**Lemma 6.** ODE and sign re-derived; k_i=-4^{ν}B(ν,ν)/G(c_i), ν=L/l_i.

| c, l | formula | finite differences of Δ |
|---|---|---|
| (-1,0,1), (3,1,4) | -0.37906367, 1.27303807, -0.33333333 | -0.379064, 1.273038, -0.333333, off-diagonal 0 |
| (-0.5,0.7,1.6), (1.5,1,1.7) | -0.58589911, 1.64987837, -0.73811473 | -0.585899, 1.649878, -0.738115, off-diagonal 0 |

**Section 2.5, Proposition 1.**
- Existence in the smooth family for d=0.0025 ... 0.08 (both parameter sets): |E_i|/d²≤0.33, ρ/d between 4.2 and 5.6, residues at p and q converge to l linearly in d (relative deviation ≤0.14·d).
- Uniqueness: Newton for Δ=0 from 30 random e with |e_i|≤1, d=0.02 and 0.05: all converge to the same e_T(d) (spread 2e-9).
- Plane integration (s9): R_i(p) arrives at q in direction σ_i and conversely; the other six separatrices leave U_0 in the stated time direction; for the first parameter set the search for singular points in U_0 found exactly p, q and two points with J>0.
- Jordan curve argument: checked by hand, including that the past of κ_i before A cannot re-enter (it would cross [A,A']_σ in the wrong direction), and that p, q∉J. κ_j must cross J from the q-side to the p-side, which is impossible on both parts of J. Correct.
- Opposite cyclic orders give R_1=L_1^q, R_3=L_3^q: checked with the orders in 2.2.
- Smooth families: the proof uses the family only through Taylor formula, Hadamard's lemma with parameters, Malgrange, and the implicit function theorem; nothing polynomial is used. See M11 for uniformity.

**Later use.** 3.1 (Sk1-Sk3 for Θ), 3.4, 3.5(1),(4), 4 and 5 use from sections 0-2 only what is proved there, except M6. The claim in 3.5(1) that (d,β^p,β^q,e) are local coordinates at α_T(d) follows from Lemma 5; numerically the 12×12 determinant is -0.746, -0.737, -0.700 for d=0.0025, 0.01, 0.04 (s17). Section 5 needs exactly the second half of Proposition 1 (𝐓 near 0 is the curve, and α_T(d_n)→0 ⇒ d_n→0); this is proved.

Limits of the tests: the connection search s7 is for the polynomial fields v̂[e] (d=0); for smooth families the table rests on the estimates (2.5)-(2.7), which were tested directly. Sections 3-5 were not refereed.

---

## (c) Verdicts

| Statement | Verdict |
|---|---|
| Theorem (i) | CORRECT (add M1) |
| Theorem (ii) | CORRECT (add M3) |
| Lemma 1 | CORRECT |
| Lemma 2 | CORRECT |
| Lemma 3 | CORRECT (one sentence missing in the proof, M5; add M6) |
| Lemma 4 | CORRECT (wording M8, M9) |
| Lemma 5 | CORRECT |
| Lemma 6 | CORRECT |
| Proposition 1 | CORRECT, for smooth families, with a uniform neighbourhood of α=0 (M7, M10, M11 are additions to the text, not repairs of the statement) |
