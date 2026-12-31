# R15: complete adversarial reading of version 11 (PC-014983)

Referee: Claude Opus 5.6. According to the brief, the author and all earlier referees were instances of one other model; I cannot check this. Work on 2026-12-31, 04:27-05:20 UTC; sections 1 to 6.2 of the text were read twice (both times by me, so the second reading is not an independent check).
Read: `task.md`, `reviews/v11/solution_v11.md` (all), the three figures, pages 8 and 11 of `solution/solution.pdf`, Definition 2.11 of [GI] in `largeSupports.tex`. No other report, README, status, plan, log, note or program of the project was opened. Own scripts: `reviews/scratch_N/`.

## 1. Result

**FATAL 0, GAP 0, MINOR 4.**

I found no error and no missing argument in the chain that proves the Theorem. All steps 2a-2m of the brief are CORRECT in my reading. The four minor points are half-sentences that would help a reader; none of them affects the proof. What I did not verify is listed in section 6.

## 2. Issues

**FATAL:** none. **GAP:** none.

**MINOR 1 (2.2, "Separatrices").** "so p has one separatrix tangent to each of the six half-lines" needs one reason: each half-line gives an elementary point of the blow-up, a node would give a parabolic sector, and p has none; so all six are saddles. The shortest reason uses only what the text has just shown: at the three roots of n_p one has n_p' G_p > 0. To lowest order dc/dt = -d x n_p(c) and dx/dt = d² x² G_p(c), so the angular and the radial rate have opposite signs and all six points of the blow-up are saddles. At q the same follows from n_q' G_q < 0.

**MINOR 2 (3.2, "the four discs are pairwise disjoint").** From Phi_f ∩ Gamma_f' = ∅ for all f, f' one gets first "disjoint or equal". Equality is excluded because the triangles have different vertex sets. Add this.

**MINOR 3 (4.3, (2), formula (4.5)).** The estimate d_alpha P = O(s^lambda |ln s|) holds because, for every alpha in D near alpha_0, all regular maps in the composition fix 0 (E_1, E_2 are connections for all these alpha, and t = 0 is always the separatrix of S_2). With a regular map that moves 0 it would be false. The text says that E_1, E_2 are connections, but not that this is what the third estimate needs.

**MINOR 4 (3.5, (5)).** Lemma 9 gives convergence only along a subsequence, while (5) uses w^p, w^q -> 0 for the whole sequence. Add "every subsequence has a further subsequence with this limit; so it holds for the sequence" (the limit on the chosen branch with the chosen normalisation is unique).

## 3. Statement against question (step 1)

The Theorem answers what is asked, and I found no weakening and no hidden condition.
- Finite k: k = 12. The class is given by (A) (open condition on the principal part) and (B) (transversality). Both are explicit; there is no further genericity assumption in the proofs.
- Open set: "open" means C^6-open in the families on B×B', with the central parameter alpha_* depending on the family. This is the only sensible meaning for a degeneracy of codimension 12, and it is what "each containing such a central field" says.
- Modulus: m is continuous, not constant on any nonempty open subset, and invariant.
- Equivalence: only (E1)-(E3) are used. I compared them with items 2 and 4 of [GI, Def. 2.11] (the numbers 2.11 and 2.3 of the citations are right). The derivation of (E3) from the wording of the problem in 6.2 is correct.
- One reading is needed: the domain of **H** contains a fixed neighbourhood of (0,O). If the domains of H_alpha could shrink arbitrarily, the relation would be almost empty; [GI] has a fixed U. The text says this in (E2).

## 4. Verdicts for the steps 2a-2m, with my own derivation

**2a. Weights, codimension, (B), coordinates: CORRECT.**
Monomials of degree <=2: a+2b<=3 for d_x (6), a+2b<=4 for d_y (9). Independent count of the codimension: zero 2, 1-jet 4, 2-jet in the orbit of y²d_x 6-2 = 4, coefficients of x³d_x, x³d_y, x²y d_y, x⁴d_y 4, minus 2 for the position: 12. v*(f_k) is divisible by f_k and v*(sum l_k ln f_k) = 0. F'(c_i) = -2L G(c_i)/l_i. The 2×2 minor for [d_x,v*], [x d_y,v*] is 2(p_1²-4Lp_2), nonzero because G has two different roots. A linear map between two systems (A) has the form (ax+ey, by), it acts by c_i -> (b/a²)c_i, l_i -> (a/b²)l_i, and a>0. (`a_algebra.py`)

**2b. Lemmas 2 and 3: CORRECT.**
On the six rays the radial rate has the sign of ±G(c_i) and the angular derivative the opposite sign, so in- and out-arcs alternate; the perturbation is O(rho/N+N) because w_j>=1. Index 1-6/2 = -2. Multiplicity: P has two smooth branches y = g_i x²+..., and Q on them has order 5, since H(g_i) = F(g_i) ≠ 0; 5+5 = 10. The dimension argument with polynomials of degree <=10 is correct. I also checked the paragraphs "index is topological" and "no elliptic sectors" line by line (semi-hyperbolic; nilpotent m = 2, m = 3 with a>0).

**2c. (2.3)-(2.7), positions, enumeration: CORRECT.**
h_i' = z²(xi_i + O(rho²)), xi_i = S(c_i)+d c_i G(c_i), checked symbolically with generic terms of higher degree; also n_p(c_i), n_q(c_i) = xi_i+O(rho²). Random test: 4000 pairs (S,G) with index -2 at p and q; interlacing, the six sign equivalences and all in/out directions hold without exception (`c_positions.py`).
Enumeration (`c_enum.py`): middle separatrix at p (6) × compatible middle at q (3) × two matchings = 36 combinations for each i and each sign of xi_i. Without the contact condition all 36 are possible (18 planar). With it: **0 survivors in all six cases**.

**2d. (2.11), Lemma 6, end of 2.5: CORRECT.**
c' = (X-1/2)F+e+O(d), with eigenvalues -G, LG/l_i at (0,c_i). Direct integration gives dDelta_i/de_j diagonal and equal to the formula to 6 digits (`d_lemma6.py`). Jordan curve argument: kappa_i between two consecutive points of sigma and the piece of sigma separate p from q; a connection in the opposite direction exists for each i (kappa_2 for i = 1,3; kappa_1 for i = 2) and would have to cross the piece against the flow. Multiple windings are therefore excluded, not only simple ones.
Test with terms of higher degree by my own method (`d_doubleeye.py`, data of 6.4 item 3): residues (3.284, 4.372; 3.397, 4.492), (3.147, 4.194; 3.210, 4.264), (3.060, 4.079; 3.086, 4.109) for d = 0.1, 0.05, 0.02 and the limits 1.8732, 1.9541, 2.0162. All agree with the table.

**2e. Lemma 7: CORRECT (both parts).**
Bounded face: an orbit through z in Y that enters the thin collar in both time directions has crossings s_2<s_1 before z and s_3>s_4 after z on the transversal; successive crossings are monotone, a contradiction. This also covers return maps close to the identity (faces filled by closed orbits). Unbounded face: a closed orbit is excluded by the index (-2 or 0, not 1); a polycycle as limit set consists of connections in Sk by (Sk3) and would be the whole outer boundary, against (Sk2).

**2f. Index formula and Lemma 8: CORRECT.**
Formula: edges give 2pi-sum(pi-theta_v), each corner gives -theta_v+pi h_v. Test case: a loop of a saddle that contains the other two separatrices has h = 3 and index 2 inside, as it must.
Lemma 8: the cross product argument for Omega, convexity (a quadratic normal component has at most two zeros on a line) and straightness are correct. Numerical search for a counterexample (`f_lemma8b.py`): random l_i>0, random directions, Newton iteration from random affine parts to a closed triangle of connections; 116 starts, of which 98 converged, all with straight sides (deviation <3e-8), Omega inside, exponents l_i/l_j (relative error about 1e-8). The other 18 starts did not converge and say nothing.

**2g. Lemma 9: CORRECT.**
(1) If the linear part dominates, all four points go to one zero of multiplicity 4, index -2, hence zero 1-jet, against |B| = 1. (3) Partitions of {3 saddles, Omega}: two or three saddles alone cannot merge (index <-1 with nonzero 1-jet), so only (alpha), (beta), (gamma) remain. (4),(5) The limit path is infinite in a finite graph, so it contains a polycycle; inside it the index is >=1, but in (beta), (gamma) every zero has index <=0. In (alpha) the polycycle is unique, each connection is used at most once by (∗), and all three V_i are visited; so it is the triangle, once. Indices of the double and triple zeros confirmed numerically (`g_degenerate.py`, 226 random cases of each kind; two of the double zeros needed a smaller circle).

**2h. Proposition 2, (3.2), (3.4): CORRECT.**
Counting 6 saddles and 4 antisaddles with multiplicity <=4 and index -2 at p and at q leaves only 3+1 and 3+1. Winding numbers -n_1 and n_3, n_2 = n_1+n_3. If f_1 were at q, the arrow I'->I would pass along kappa_1 and along kappa_3. All twelve exponents (X and X*) recomputed from explicit fields with three invariant parabolas, together with lines, sides and cyclic orders (`h_graph.py`): they agree with (3.2) and with the list of corners in section 4. Sums: 2ln(l_3/l_1)+ln(l_1/l_2) = A_1, 2ln(l_3/l_1)+ln(l_2/l_3) = -A_2.

**2i. Proposition 3, Lemmas 10, 11: CORRECT.**
Kernel of omega: from qdot·grad L_k = K_k m_k - qhat·grad m_k on L_k = 0 the quadratic coefficient mu(r_1-r_2) must vanish, and r_1 ≠ r_2 because the direction is simple; so the kernel is the 3-dimensional tangent space of the fields (3.1). The Melnikov integrals converge at both ends. In Lemma 11 the contributions (eps/x)^chi', eps/x, eps_p+eps_q are right because chi>1. Numerical test (`i_rank.py`; integrable field, d = 1 only): the determinant of the scaled 9×9 matrix of the gaps is 0.00348, 0.00092, 0.00070, 0.00065, 0.00064 for triangles of size 0.3, 0.15, 0.08, 0.04, 0.02, so it does not tend to 0. Comparing the matrices at sizes 0.3 and 0.02, the coupling between the blocks at p and q and the derivatives of the kappa-gaps with respect to the triangle parameters become small. At three points of T' of non-integrable fields (products of the three exponents over the triangles between 0.992 and 1.008 instead of 1) the nine gaps also have rank 9 (`m_run6.py`; smallest singular value 0.08 to 0.13 when the columns are scaled to maximum 1).

**2j. (4.1) and Proposition 4: CORRECT.**
(4.1): normal form, bound for u, flux formula for the derivative and the parameter derivative rechecked. Walks: n_a = chi_f+chi_f' and one common sign of the winding numbers; own enumeration of all closed walks (`j_walks.py`) gives the four triangles, (4.2) and (4.3), nothing else, and each of (4.2), (4.3) is the only walk with its numbers. The identification of s_1, s_2, m, m', i, i' then follows as in the text.

**2k. Proposition 5: CORRECT.**
(a)-(c) follow from T = integral of D_v'. My recomputation of (4.4) gives the same two coefficients (l_3/l_2-1)/2 and l_3²/(l_1l_2)-1, and after time reversal (l_1/l_2-1)/2 and l_1²/(l_2l_3)-1. Two independent tests:
- model with exact power maps, random constants, exponent errors 0.1 %, eta = 150, 378 random l with l_3² > 1.1 l_1 l_2 and l_1² > 1.1 l_2 l_3, two turns (`k_levels2.py`): w, w_2, w', w'_2 behave as claimed in all cases. 370 cases were settled with 1200 digits. The other eight (one return exponent between 8.7 and 14.8) failed with 1200 digits and are correct with the same data and 45000 digits (`k_levels5.py`). The test is not sharp: three of five l outside Lambda pass it too. So it supports the geometry of the passages; R(t)<t rests on the derivation of (4.4), not on this test.
- real vector fields (`m_ode.py`, `m_run2.py`; own integrator, polynomial fields with random terms of weighted degree 4, so not integrable): point of T' by continuation, then the nine conditions solved for eta = 8, 11, 14, l = (2,1,2.2), residual <2e-14. w passes between E and I and winds towards gamma, w' does the same for gamma' in reversed time, w_2 and w'_2 stay in f_23 and f_12. Levels in units of eta at eta = 14: 0.88, 1.02, 1.02, 1.87, 1.71, 1.36, predicted 1, 1, 1, 1.6, 1.6, 1.3 up to O(1/eta). All this over the two turns that were computed. For l = (3,1,4), eta = 14 and 18, w' keeps its walk for two turns and w for one. For l = (2.4,1,1.9) both keep it for two turns at eta = 10; at eta = 14 w does and w' keeps it for one (`m_run2b.py`). At eta = 14 and 18 the walk is lost directly after a section where the computed distance to E is 3e-15 to 6e-15, i.e. by rounding.

**2l. Proposition 6: CORRECT.**
(F1)-(F4) leave S_1 as the only point with two outgoing and S_2 as the only point with two incoming connections; I and I' are excluded as m, m'. For each g_i ≠ 0 either the outgoing separatrix leaves U_0 or the incoming one does; both sides checked for all four gaps, also for connections that would wind before closing. Same sign of eps: with y = eps-t the reversed situation is identical. Model test (`l_sparkle.py`): for eps = -e^{-60} and -e^{-200} w and w' keep their walks for the five turns computed; for eps>0 both sequences appear, successive differences of ln(1/eps_n), ln(1/eps'_n) in the ratios 5.3333, 2.2500 for l = (3,1,4) and 1.9267, 1.3235 for l = (1.5,1,1.7), i.e. l_3²/(l_1l_2) and l_1²/(l_2l_3). On the real field (l = (2,1,2.2), eta = 14, gap measured on I->S_1; `m_run3.py`, `m_run4.py`, `m_run5.py`): for eps from 1e-3 down to 1e-9 both leave, w after 1 to 2 turns and w' after 1 to 3, the number growing as eps -> 0. For eps = -3e-4, -1e-4, -1e-5, -1e-6 both keep their walks for the four turns computed. At the other three negative values tested they do not both do so, for reasons that do not touch the proposition. For eps = -1e-7 (w') and -1e-9 (w and w') the walk is lost at a decision with a computed distance below 1e-14, i.e. by rounding. For eps = -1e-3 w' changes its walk after one turn, because the gap is too large: the change occurs when |eps| exceeds a bound between 0.15 and 0.25 of the distance at which E passes I (tested for eta = 8, 11, 14), and the text chooses N_0 small compared with exactly this distance (end of (1)).

**2m. Section 5, Lemma 12, limits, 6.2: CORRECT.**
All objects in the definitions of T, T', Sigma, D, B, B', C (singular points with index and sectors, connections, closed orbits, limit sets of half-orbits in the interiors of gamma, gamma') lie in K_alpha ⊂ D; an orbit that stays in the disc is mapped into a compact subset of the open set H_alpha(U), so its image is a complete orbit. Orbits that leave U or U_0 are never used. The labels are topological: the graph G has no nontrivial automorphism. Lemma 12: images of paths meet B~ exactly as often as the paths meet B. Order of the limits: k, then j, then d; each step uses only continuity of h and of the exponents, and delta_0 is needed only for V and depends only on l. The example of 6.3 (determinant -2774, curve T, antisaddles, m) recomputed: correct (`a_example.py`).

## 5. The five attacks

1. **A double eye with d much smaller than rho(alpha)** (S not small; a second component of T). Fails at "along a connection the sign of h_i changes at most once" in Lemma 4: one xi_i with |xi_i| >= K rho² already excludes all 36 combinations, windings included, because only the signs at the two ends count.
2. **A curved triangle or a merged antisaddle in the limit of T'** (Lemmas 8, 9). The numerical search gave only straight triangles. A limit with a double or triple zero fails at "in the cases (beta), (gamma) all zeros of qhat have index <=0"; a path that uses connections repeatedly fails at (∗).
3. **w does not reach gamma** (a closed orbit between w and gamma, or w on the wrong side of I). Fails at "R(t)<t" for all t in (0,t_max), i.e. at (4.4), where both coefficients are positive exactly because l is in Lambda. Near the boundary of Lambda delta_0 tends to 0, but l is fixed before d and alpha', so this does no harm. On real fields confirmed for the one or two turns that double precision allows.
4. **Additional elements of D, B, B' near alpha_0** (homoclinic loops of I, w_2 reaching a saddle, connections that wind, antisaddles of centre type, nonhyperbolic cycles). Fails at (F1)-(F3): w_2 enters a positively invariant disc without saddles in every one of these cases, and a loop of I does not end in s_1.
5. **A bad homeomorphism**: h not differentiable, H_alpha discontinuous in alpha, orientation reversing, exchange of B and B', eps -> -eps. h exchanges nothing, because B is defined by an orbit that ends in s_1 and B' by one that starts in s_2, and oriented orbits are preserved; eps~∘h>0 because B~ lies in {eps~>0}; orientation reversal only exchanges X and X*, which the absolute value in m absorbs. Flat terms in the family enter only through R_alpha = O(N^4), O(N^5) in weighted order and do no harm.

## 6. Not verified

- 6.5 (statements about the literature, the search for newer work) and the quotations from [IKS]: not in my scope. NOT VERIFIED.
- 6.4 items 4 and 5: I did not run the author's programs or reproduce the tables; my own fields show the same behaviour. The predicted values and the values of lambda in these tables are consistent with the formulas.
- [IKS, Lemma 5] was not opened; the proof of (4.1) included in the text is complete, so nothing depends on it. [GI, Theorem 2.3] (finite sector decomposition) and the textbook facts listed at the end of the text were used as known.
- My tests on real fields use double precision, i.e. one to two turns of w and w' for Proposition 5 (three choices of l) and up to four for Proposition 6 (one l). They support the geometry of Propositions 5 and 6, not the asymptotics (4.6), (4.7); those were tested only in the model with power maps, where the ratios come out by construction.
- Checked by derivation only, without any computation of mine: Lemmas 2, 3 and 7, the logic of Lemma 9, the winding numbers in Proposition 2, the proof of (4.1), section 5 with Lemma 12, and 6.2.
- Of the typeset version I looked at two pages (8 and 11); they agree with the source. The other pages were not compared.
- Procedure: two short `python3 -I` commands that searched `largeSupports.tex` were started from inside the download directory instead of from another one. They only read that file and wrote nothing.
