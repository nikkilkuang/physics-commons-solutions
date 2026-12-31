# Referee report R5: repairs, conditions, use of the equivalence

Text under review: `reviews/v2/solution_v2.md` (md5 55f7045ec9ac9d945078d6dcd1bfea21, 588 lines), read completely, together with the complete diff v1 -> v2, the reports R1, R2, R3, the question, and the definition in `sources/gi2018/src/largeSupports.tex`, lines 255-285. The report concerns v2 only; no later version was read.

"Correct" below means: I re-derived the argument by hand, line by line, and where possible also tested it by a computation of my own. A computation is never the only basis for "correct". What I could not check is listed under NOT VERIFIED at the end.

## 1. Result

- Every issue of R1, R2, R3 is repaired in v2 (R2-4 by deleting an unused sentence). All repairs are correct; one of them (R2-2) is correct up to a missing sentence, see N1.
- No FATAL issue and no GAP found. New issues N1-N9, all MINOR.
- The two tables of 6.1 are complete as to *hypotheses*: every condition I found is either in the definition of the class or follows from it. The second table is not a complete list of the nondegeneracy facts used (N8, list in section 5).
- No numerically verified condition enters the proof: true.
- The invariance uses nothing beyond (E1)-(E3).

## 2. Task 1: issue -> repaired? correct?

### R1 (sections 0-2)

| issue | place in v2 | repaired? | correct? |
|---|---|---|---|
| M1 coordinates in which (B) is formulated | section 0, (B); 1.1 "Independence of the coordinates" | yes | yes: M_*d_x=a d_x, M_*d_y=e d_x+b d_y, M_*(x d_y)=(b/a) x d_y + combinations of x d_x, y d_y, y d_x |
| M2 the shear x->x+ey changes only terms of degree >=4 | 1.1 | yes | yes |
| M3 m not constant on any open subset | Theorem (ii), proof in 1.2 | yes | yes (A_1, A_2 are independent linear forms in ln l_i; on t=(2,0,1+s): A_1=2s, A_2=3-s) |
| M4 definition of *connection* | 1.4 | yes | yes |
| M5 finite-dimensional quotient | Lemma 3 | yes | yes; existence of the F there and "generators of the quotient generate" (Nakayama) are implicit |
| M6 \|index\|<=2 at multiplicity 4 | Lemma 3 | yes | yes |
| M7 dilations, (2.4) | 2.1 | yes | yes, see 3.4 below |
| M8 why the three connections are consecutive (theta graph) | Lemma 4, first paragraph | yes | yes |
| M9 symmetry changes the sign of E_i only up to O(rho^2) | Lemma 4, "Other cases" | yes | yes, see 3.5 below |
| M10 i=2: "first" and "last" intersection exchanged | 2.5 | yes | yes |
| M11 order of the constants | after Prop. 1 | yes | yes, no circularity |
| M12 notation; Prop. 1 (b) "smoothly on d" | sections 0-2 | yes, except that alpha still denotes the old and the new parameter in Lemma 1 | harmless |

### R2 (section 3)

| issue | place in v2 | repaired? | correct? |
|---|---|---|---|
| 1 GAP free separatrices leave U_0 | 3.4, "Free separatrices" | yes | yes, see 3.1 |
| 2 GAP coordinates with two scales | (3.5), (3.6), cones | yes | yes, up to one missing sentence (N1), see 3.2 |
| 3 GAP Lemma 11: derivative in w^q, sign of the middle gap | Lemma 11, 3.5 (3) | yes | yes, see 3.2 |
| 4 GAP "T' is locally given by b_vw=0" | sentence deleted | yes (by deletion) | the deleted statement is used nowhere |
| 5 GAP trivial: index <=2; no further bounded faces | Lemma 3; 3.2 (Euler: 9-6+2=5) | yes | yes |
| 6 GAP trivial: index formula without proof | 3.3 | yes | yes, see 3.3 |
| 7 choice of t_0>t_1>t_2>t_3 | Lemma 7 | yes | yes; notation see N4 |
| 8 size of the disc; semi-hyperbolic and nilpotent points | Lemma 9 | yes | yes |
| 9 m_k only modulo multiples of L_k | Lemma 10 | yes | yes |
| 10 b_vw versus (g^p,g^q,Delta^eps) | 3.5, beginning and (4) | yes | yes |
| 11 notation | section 3 | partly (kappa, A, P renamed; D, K, N, l, h still have several meanings) | harmless |

### R3 (sections 4-5)

| issue | place in v2 | repaired? | correct? |
|---|---|---|---|
| 1 GAP delta_0 must not depend on alpha' | Prop. 5 (3)-(4): C_1(l), C_2(alpha'), order l -> delta_0 -> alpha' -> eta | yes | yes, see 3.6 |
| 2 corners: orientation, missing list | section 4, "Corners" | yes | yes (all corners re-derived geometrically with c=(-1,0,1)) |
| 3 exactly ten simple singular points near alpha' | Prop. 4, first lines | yes | yes |
| 4 definitions of Sigma, D, B, B', C | 4.1, 4.3 | yes | yes ("in U_0"; the quadruple can be chosen) |
| 5 half-orbits of (S2), (S3); images are complete orbits | section 5, beginning | yes | yes |
| 6 passages near I' and I; order of the choices | Prop. 6 (1), (2) | yes | yes |
| 7 choice of r, then r_1 | Prop. 6 (3) | yes | yes |
| 8 smallness also for the second family | Lemma 12; end of 5 (k>=k(j), j>=j(d)) | yes | yes |
| 9 (E2), (E3) | section 0 | yes | yes, see N6 |
| 10 Lambda with two inequalities | section 0, 6.1 | yes | yes |
| 11 notation | sections 4-5 | yes | new collisions, N4 |

Did a change break anything that was correct in v1? I found nothing of that kind except the notation collisions of N4.

## 3. The new arguments

**3.1 Free separatrices (3.4).** Lemma 9 puts the free separatrices near rays at |zeta|=R with direction error O(1/R); step (2) of its proof keeps them in small sectors out to the boundary of N_p; there the second half of Lemma 7 applies with Sk=Theta. This needs only (Sk1)-(Sk3) for Theta, which come from Prop. 1, so there is no circularity. In the other time direction they tend to the saddle. Correct.

**3.2 (3.5)-(3.6), Lemmas 10, 11.** The implicit function theorem is applied at eps=0 and holds for both signs of eps; delta_eps preserves the branch, whose orbits under delta_eps are non-recurrent, hence the cone map is injective with smooth inverse. In Lemma 11 I re-derived the ODE for d theta/d ln x, Xi'(theta_1)=-chi, and the estimates for phi; chi>1 is needed and available. The relation in Lemma 10, r_1 != r_2 and the kernel dimension 3 are correct. Own numerical test (`e5_coords.py`: terms of degree 4 and 5, principal part depending on alpha, two parameter sets with five and four pairs (eps_p,eps_q), ratios 1:1, 100:1, 1:100): the block structure and all orders in eps are as claimed; the smallest singular value of the 9x9 matrix stays in 0.132-0.138 (0.297-0.303 for the second set) for all ratios.

**3.3 Index formula (3.3).** Turning -theta_v+pi h_v at the vertices and 2 pi-Sum(pi-theta_v) along the edges; also correct for one vertex. It needs tangent directions of the edges at the vertices, which exist at all vertices to which it is applied. It uses the theorem on the rotation of the tangent (N7).

**3.4 (2.4) and Lemma 1.** The block-triangular argument (degrees 1,2,2) is correct, Phi_0 is a global diffeomorphism, and the coefficient of degree 3-w is O((d+|s|)^w), checked monomial by monomial. Own test (`e4_dilations.py`): of the 480 triples of degrees (1,2,2) complementary for v_0 none fails for v*; all 120 triples of degrees (2,2,2) complementary for v_0 fail for v*. So the choice of the degrees in Lemma 1 is essential, and the text makes it. The quotient |Phi|/|(alpha,g)| in weighted norms stays >=0.94 in the samples for r=0.3...0.001.

**3.5 Lemma 4, "Other cases".** Both symmetries hold exactly for the general field (`e2_lemma4_symmetry.py`): (x,t)->(d-x,-t) gives n_p->-n_q, n_q->-n_p and exchanges G_p, G_q; y->-y gives n_p(c)->-n_p(-c), likewise for q; h-dot changes sign in both. My own enumeration without use of the symmetries (six sign cases, 36 matchings each, 216 in total): no survivor.

**3.6 Prop. 5 (3)-(4).** C_1(l) depends only on l, delta_0 is chosen after it, then alpha', then C_2(alpha'), then eta. No constant is used before it is fixed.

**3.7 Others.** Lemma 7 (choice of the t_i), the quotient in Lemma 3, "Independence of the coordinates", the derivation of (E3), rules (a)-(c), (4.4), (S1), the argument with omega(w_2), the beginning of section 5 (compactness gives complete orbits), Prop. 6, Lemma 12 and the final limits: correct. Also re-derived: the cases E_1>0, E_2>0 of Lemma 4, Lemma 6, 2.5, Lemmas 8, 9, Prop. 2, 4.

## 4. New issues (all MINOR)

- **N1** (3.5 (2), (3.5)). The branch is normalised by "the triangle has diameter 1". The implicit function theorem needs this normalisation to be differentiable in alpha, but the diameter, a maximum of three lengths, is only Lipschitz where the two longest sides are equal. *Why it is true:* x_{S_1} is a strict convex combination of x_M and x_I, so for small d the side on L_2 is strictly the longest one; the other two have the relative lengths (c_3-c_2)/(c_3-c_1), (c_2-c_1)/(c_3-c_1) <1 in the limit; the same at q. *Fix:* one sentence, or normalise |x_I-x_M|=1.
- **N2** (3.5 (1)). That some combination xi_1P+xi_2Q has a nondegenerate quadratic part at p (and at q) is not argued. True with xi=(1,0), because G_p, G_q have two different real roots (2.2).
- **N3** (6.3). "Points of T' are obtained, e.g., from fields ... with three parabolas ... that meet pairwise in six points" is not true for every such triple: the graph is the required one iff the intersections with the first and the third parabola alternate on the middle one. In 4000 random triples meeting in six points this held for 2634 (`e3_parabolas.py`); for even g_i it held in 0 of 1000. The sentence is not used in the proof. *Fix:* add the alternation.
- **N4** (notation, partly caused by the repairs). Proof of Lemma 7: t_1, t_2 are both thresholds and coordinates of intersections. Prop. 5: C_1(l), C_2(alpha') collide with C_1 of 2.1 and C_2, C_3 of (2.9), and the dependence on alpha' contradicts the convention that constants do not depend on alpha. chi is an exponent in Lemma 11 and chi_f a winding indicator in Prop. 4. Older: N_12 is a monomial field and an antisaddle; Phi, Phi_0 are maps in 2.1 and components later.
- **N5** (6.6). "l in Lambda is used in Proposition 5" is incomplete: it is also used in (3.4), hence at the end of Prop. 4 and in Prop. 6 (lambda(gamma)>1>lambda(gamma')), and in the definition of m.
- **N6** (section 0, (E3)). The derivation from the joint continuity is conditional ("if every H_alpha maps U ... onto an open neighbourhood of O~"). For the definition in `task.md` one line is missing: by continuity of the inverse at (0,O~), H_alpha^{-1}(O~)->O, so O~ lies in H_alpha(U) for small alpha, and H_alpha(U) is open by invariance of domain.
- **N7** (list of standard facts). Used but not listed: invariance of domain (section 5), smooth dependence of the separatrices of hyperbolic saddles on parameters, rotation 2 pi of the tangent of a simple closed curve (3.3), Nakayama's lemma (Lemma 3), Sard's theorem (generic lines in Lemma 8).
- **N8** (6.1, second table). Not a complete list of the nondegeneracy facts, see section 5. No hypothesis is missing.
- **N9** (order). 2.5 and 3.2 ("the index inside Gamma_f is +1") use the index formula of 3.3 before it is stated, without reference. Delta^eps is measured in coordinates (X,c) that must first be extended, via p(alpha), q(alpha), to alpha with beta^p, beta^q != 0. In 6.4 the sentence "In all three cases of the table ..." stands after item 5 but belongs to item 4.

## 5. Task 2: conditions

### 5.1 Part of the definition of the class
C^infinity; k=12; the closed condition (A), with c_1<c_2<c_3 and l_i>0; l in Lambda (used in (3.4), end of Prop. 4, (4.4) including l_2<l_1, l_2<l_3, Prop. 6, definition of m); (B) (used in Lemma 1 and Theorem (i)). All open conditions among these are in the first table of 6.1.

### 5.2 Proved in the text

| condition | where proved | in the second table of 6.1? |
|---|---|---|
| L>0; G has two simple real roots; p_1^2>4Lp_2 | 1.1 | yes (in the row on the rank) |
| group directions have rank 3 | 1.2 | yes |
| omitted monomials of degrees 1,2,2 are complementary | Lemma 1 | no |
| G(c_i) != 0, simple angular zeros, opposite signs of the rates, x=0 not characteristic | Lemma 2 | yes (x=0: no) |
| H(g_i)=F(g_i) != 0, multiplicity exactly 10 | Lemma 3 | only "multiplicity count" |
| second y-derivative of P >= L | 2.1 | no |
| multiplicity exactly 4 at p, q; no common factor of the quadratic parts | 2.1 | no |
| Phi_0 a global diffeomorphism | 2.1 | no |
| psi=S/G_p without critical points, interlacing, n_p(c_i) != 0 | 2.2 | no |
| 12+3 independent interpolation conditions | 2.4, Lemma 5, 3.5 (1) | yes |
| hyperbolic corner saddles of (2.11) | 2.4 | no |
| L/l_i>1, k_i != 0 | Lemma 6 | yes (k_i) |
| (Sk1)-(Sk3) for Theta and for Sk(alpha) | Prop. 1; 3.2, 3.4 | no |
| saddles hyperbolic, antisaddles simple | 2.1, 3.2 | yes |
| no elliptic sectors | 3.3, Lemma 9 (3) | no |
| l_i^p, l_i^q >0 for small d | Prop. 1 (c) | no |
| A_i not collinear, Jacobians negative | Lemma 8 | no |
| coordinates near alpha_T(d) and near T' | 3.5 (1), (2) | yes |
| r_1 != r_2, K_k != 0 at the vertices, j_k != 0 | Lemma 10 | only via the row "nine gaps" |
| chi>1 | Lemma 11 | only via the row "nine gaps" |
| 9x9 matrix of the gaps invertible | Prop. 3 (4), (5) | yes |
| \|lambda(v)-l_i/l_j\| < delta_0(l) | Prop. 2, d small, j>=j(d) | no |
| lambda(gamma)>1>lambda(gamma') | (3.4) | yes |
| C_1(l) delta_0 small, eta large against C_2(alpha') | Prop. 5 | no (choice of constants) |
| independence of g_1,...,g_4,eps | Prop. 6 (1) | yes |
| free separatrices leave U_0 | 3.4 | yes |
| contraction bounds of the return map, r outside two discrete sets | Prop. 6 (3) | no (choice of constants) |

The antisaddle N may be a node, a focus or of centre type, and the closed orbit in (F2) may be non-hyperbolic: no condition is needed there. The smallness of N_0, the parameter neighbourhood, d_0 and the later neighbourhoods depends only on the family and on earlier choices.

### 5.3 Used silently, but true
The longest side is unique (N1); xi exists (N2); x-dot != 0 along the invariant directions, so that ln x can be the independent variable in Lemma 11 (follows from G_p != 0 at these directions, (2.2), (2.8)); the standard facts of N7. None of them is an additional hypothesis on the family.

### 5.4 "No numerically verified condition enters the proof"
True. Programs are cited only as additional checks (Lemma 4: "also checked"; 6.4: "not part of the proof"). For the example, (B) is an exact integer determinant; that the class is nonempty also follows without it from the remark after Lemma 1.

### 5.5 The example 6.3 (`e1_example.py`, exact arithmetic, written independently)
- P*, Q* as printed; 15 monomials; det (B) = -2774, unchanged by generic added terms of degree >=4.
- l_3^2-l_1l_2=13>0, l_1^2-l_2l_3=5>0, so l in Lambda.
- A_1/A_2=2.06426693703, m=0.724775169212; for l=(3/2,1,17/10): m=0.849975272404; for l=(3,1,3): m=0. All as printed.
- The three parabolas are invariant, the 1-jets at p, q vanish, the quadratic parts have residues exactly 3:1:4; the resultant is -13824 x^2(x^2-delta)^4; the two antisaddles lie on x=0 at y=delta(-73 +- 19 sqrt 73)/304 with positive Jacobians. As printed.

### 5.6 The tables of 6.4 (not part of the proof)
- 6.4 (3): all entries reproduced (`e7_tables_643.py`, `e7.log`; ten runs of at most 17 s). This is a rerun of the authors' routines, not independent code. max|Delta_i|<=1.0e-14, |e|/d = 0.889, 0.990, 1.051, nine gaps <=2e-12, exponents minus limits proportional to eps: as stated.
- 6.4 (4): all entries reproduced by an integrator of my own (`e6_hidden_pair.py`, `e6.log`; 260 bits), which takes from the authors only the stored coefficients `hp_*.json`. The winding separatrix w: 41.2 / 67.8, 23.3 / 52.8, 73.6 / 100.2; the other separatrix of I is trapped; the time-reversed statement for I' holds in all three cases. The prescribed distances x_1, x_2, y_1, z_1 are met up to 10^-45. The authors' Newton-Broyden iteration itself was not rerun.
- Two remarks for the text. The "residual of the nine gaps" is that of the nine equations of Prop. 5 (1); the connection E, followed from S_2 to S_1, closes only up to 10^-34...10^-35, because D_I amplifies errors by 10^11...10^14 (the observed closing errors are explained exactly by this factor). This is far below all distances in the table. The third row was computed with the binary double nearest to 17/10, not with 17/10.

## 6. Task 3: what is used of the equivalence

| property used | place | source |
|---|---|---|
| h bijective, h(0)=0, small parameters go to small parameters in both directions | Lemma 12, final limits | (E1) |
| h, h^{-1} continuous at 0 and at alpha_T(d), alpha', alpha_0 | Lemma 12, final limits | (E1) |
| one U for all alpha; H_alpha a homeomorphism onto its image; orbits to orbits with orientation (so gamma, gamma' and B, B' are distinguished) | section 5 | (E2) |
| H_alpha(U) open | section 5 | (E2) and invariance of domain |
| sectors, index (1.5), connections, limit sets, interior of Jordan curves, "surrounds" | section 5, for one alpha at a time | (E2) |
| discs D, D~ with the relevant compact sets inside | section 5, beginning | (E3), (E1) |
| passage to the normal form and to new parameters | section 5 | composition with smooth, jointly continuous maps preserves (E1)-(E3) |

Not used: joint continuity on separatrices, cycles and on the boundary of the limit sets (item 5), continuity of H_alpha in alpha at alpha != 0, the time parametrisation, any smooth invariant.

From the TeX definition: (E1) is item 2, (E3) is item 4, (E2) is contained in "conjugates" as defined there, and U may be taken open. From `task.md`: (E1) directly; (E2) with the remark made in section 0 (joint continuity at (0,O) presupposes that **H** is defined near (0,O), so one U serves all alpha); (E3) with the line of N6. Conclusion: nothing beyond (E1)-(E3) is used.

## 7. NOT VERIFIED
- The claims about the literature search in 6.5, and the paper of Dukov and Ilyashenko.
- The proof of (4.1) in [IKS]; I compared only the statement.
- The standard theorems quoted in the text and those of N7.

## 8. Scripts (`reviews/scratch_E/`)
`e1_example.py` (6.3), `e2_lemma4_symmetry.py` (Lemma 4), `e3_parabolas.py` (N3), `e4_dilations.py` (Lemma 1, (2.4)), `e5_coords.py` with logs `e5_*.log` (3.4, 3.5); `e6_hidden_pair.py` with `e6.log` (6.4 (4)), `e7_tables_643.py` with `e7.log` (6.4 (3)); `e5_prof.py`, `e5_prof2.py` only measure running times. `authors_copy/` holds unchanged copies of the authors' programs as they were during this review (30 December, 17:06; `check_algebra.py` and `make_figures.py` have been changed by the authors since); there `check_algebra.py`, `check_example.py`, `check_T_combos.py` pass and `check_melnikov.py` gives a maximal deviation 3.5e-9 (text: 4e-9).
