# Round 2, referee E: full report

Text reviewed: `/workspace/reviews/solution_as_reviewed_round2.md` (865 lines, sha256 `2b71b558...8b57d578`). Line numbers refer to this file.

## 1. Verdict

| Statement | Verdict |
|---|---|
| Theorem A, items 1-5 | **PASS AFTER MINOR FIXES** |
| Corollary (Section 1) | **PASS AFTER MINOR FIXES** |
| Corollary 10.1 (optional) | **PASS AFTER MINOR FIXES** |

I was asked to assume a gap and to find it. I did not find one. For Theorem A I found no wrong step and no missing step: the mathematics passes. The verdict is not a plain PASS only because the question
includes "from this text plus the textbook facts listed in Section 11", and that list is incomplete (finding 1); one term in the statement also has no definition at its place (finding 3). The Corollary refers to an inequality and a
"branch condition" that the document never writes down (finding 2). Corollary 10.1 uses definitions that are given only for the original slice (finding 4). Finding 5 concerns only the first of two proofs of Proposition 4.2.
No finding is FATAL or MAJOR. None changes a statement of the theorem.

This is the judgement of an AI referee. It rests on a hand check of every step and on numerical tests of the critical formulas. The numerical tests support the formulas; they do not prove them.

## 2. What was checked

"cN" is a script of mine, see part 4. "Hand" means that I redid the derivation.

| Location | What I did | Result |
|---|---|---|
| Statement 36-47, terms 49-56 | compared word by word with 566-585 and 596-597 | "outermost", "enclosure", "future" are defined, and Section 7 proves exactly these definitions. "Same signed angular momentum" is defined only at 138-139 (finding 3). No part of the statement is left unproved |
| (2.1)-(2.3) | hand | right, including `J_j = -2 M_j/sqrt g` |
| (2.4)-(2.6), sign of K | hand; c1(b): data induced by the Kerr 4-metric with K = grad n, n future | right, 2e-29 |
| 98-105, axis and S | hand; c9 | right; K_{z phi}/s and K_{s phi} have finite limits at s = 0 |
| (2.7)-(2.9) | hand; c1(a): random non-vacuum background, random (N,Y), (h,p) | right, 4e-29 |
| 121-125, evolution equations, (2.10) | c1(c): hypersurfaces t = tau F(x) with random F; c1(b) with two wrong candidates as controls | right; k_1, k_2 are KIDs, the controls are not |
| Lemma 2.1; j = -ma | hand; c3b at r = 1.801, 2.5, 30 | right |
| Lemma 2.2 | hand, (i)-(iii), axis included; c7 for (2.12); c8 counts Killing 1-jets at two generic points, also for the parameters of the light end | exactly two KIDs; kernel dimensions 10, 4, 2 |
| Appendix B | hand, all components of grad_n h and the gluing of local extensions | right |
| Section 3 | hand; c4 | T_1 in [1.80264, 1.80464], T_2 in [20.2073, 20.2093], cut-off zone [5, 10], all in C = [1.8015, 21]. r_+(eps) decreases from 1.8 (slope -2.7), sub-extremal for eps < 0.2254, so the outer data are smooth on the shell |
| 4.1-4.3, quotations | compared with the pages of the source (Theorem 5.9, Prop. 5.10, Cor. 5.11, Prop. 3.3, Theorems 3.6, 3.9, Lemma 3.18, Prop. G.1, pp. 14-15, 18, 26, 37, 57) | quotations and page numbers agree; the reading psi = e^{-1/x} is right |
| Lemma 4.1 | hand | right |
| Prop. 4.2, first proof | hand | right, one sentence is missing (finding 5) |
| Prop. 4.2, second proof (App. A) | hand: (A.1)-(A.15), coercivity, absorption, compactness, orders of the commutators, four regularity steps, contraction, exponents of the bootstrap, multiplication rule; c7: (A.2), (A.3); c9: homogeneity and (A.11) | complete in my view |
| Is Prop. 4.2 strong enough? | listed every later use: size and support in (6.4), continuity at 519, uniform C^m bounds with fixed delta in 535-536, (4.1) in Lemma 4.3, flatness at the boundary in 531-532 | yes, for each use |
| Lemma 4.3 | hand | right and exact: two non-negative terms add up to 0. No closeness of metrics is needed |
| R1, R2 (5.3)-(5.5) | hand; c2 from the nonlinear map only | right |
| Lemma 5.2 | hand (24 x 24 system, injectivity by (5.9), transposition); c6; c10 | right |
| R3-R6, formula (1) | hand; c2; c10; a separate derivation from the Isaacson stress tensor | sign and constant are right |
| (5.17)-(5.19) | hand; c4 exact fractions; c10b at an actual n | right; `kappa_1 + kappa_2 = -81379095/816291593 = -0.09969` |
| Lemma 6.1 | hand; c3, c3b by volume integration without any flux formula | (-1, 0) |
| (6.3), (2) | hand, all cross terms | right; each neglected term is O(eps^{3/2}) before division by eps |
| 6.3 | hand: matrix, Brouwer, degree, gluing, item 5 | right; eps_0 does not depend on k |
| 6.4 | hand: smoothness in tau, (6.7), (6.8), block structure | a complete second proof |
| 7.1 | hand; c7 | right. The minimum of H(S_r) over the closed shell is about 0.021, positive |
| 7.2, 7.3 | hand | right for sets that cross S, for disconnected sets, for sets that contain all or part of M_-, and for unbounded sets |
| Section 8, Lemma 8.1 | hand | right |
| Section 9 | hand; c4 | arithmetic right; the class of data is well defined and contains the examples (wording: finding 2) |
| Section 10 | hand; c5 with exact cuts in coordinates regular at S | right (wording: finding 4) |
| Section 11 | compared the list with every use in the text | incomplete (finding 1); otherwise honest |
| Sections 12, 13 | compared with the opened sources and with abstracts | no overclaim found |
| Author's scripts | read all; re-ran all eleven processes from a private copy | all exit 0, 53 "True", 0 "False"; the numbers in the table at 810-822 agree |

**Order of the choices.** Tubes, then b_i, then n, then V_1, V_2, then c, then eps. Nothing later is used earlier. The constants in O(sqrt eps) depend on V_1, V_2, which are fixed by then. In my test n = 1.6 * 10^6 is large enough for both tubes, so this proof gives at best an extremely small eps_0; the text says that eps_0 is not quantified (861).

**Consistency with known theorems.** No contradiction.
* Positive mass: m = 1 - eps > 0. Penrose: m^2 >= A/16pi = 9/10 for eps <= 0.051. Area-angular momentum: A = 14.4 pi > 8 pi J = 4.8 pi.
* Axisymmetric mass-angular momentum results need axisymmetry; the two waves are not axisymmetric.
* First law: per unit c eps, wave 1 has kappa_1 + Omega_H = -0.1468 + 0.1667 = +0.0199 > 0, so absorbing it would increase the horizon area. The negative total needs two waves with opposite angular momenta; axisymmetric waves carry none.

**Places where I expected a gap and found none.** Is the residual only small, or zero (Lemma 4.3 is exact)? Do the waves solve the constraints only approximately (Lemma 5.2 is exact)? Is the projected solution continuous in the base data (proved twice, and 6.4 does not need it)?
Does it matter for the solver that the Killing field d/dt is spacelike in the ergoregion (no, only the Riemannian metric and K enter)? Does the outermost argument fail for sets that cross S (no, the supremum of r is attained in the open side M_+)?

## 3. Findings

**1. MINOR. Lines 824-838 (and 781). The list "What the proof rests on" is incomplete.** Line 838 says "With these inputs, everything ... is proved". These facts are used but not listed:
* 117: the first variation of `sqrt g R`; 357-358: the Gauss equation for a foliation with lapse;
* 42 and 533: E = m, P = 0 for the Boyer-Lindquist slice;
* 98 and 250: that the Kerr slice is vacuum is supported there only by check 1, which is floating point, while lines 11 and 836 say that nothing rests on floating point. The exact statement is check 11, or the item "maximal Kerr extension" if it is meant to include it;
* 591 and 616: a spacelike hypersurface of a vacuum spacetime has vacuum data;
* 152, 159: a Killing field annihilates scalar and pseudo-scalar curvature invariants; removing the axis does not disconnect U;
* 796-801: the identity for `div h - (1/2) grad tr h`, the linearized Ricci operator, and the variation of the second fundamental form under a change of the ambient metric;
* 628: the isometry (t, phi) -> (-t, -phi) extends smoothly across S;
* 694-695: a covering with bounded overlap (only sketched); 722 and 766: commutators of difference quotients with smooth coefficients, and bounds in H^{-1}, H^{-2} by duality.

*Why it matters:* the document invites the reader to rely on this list. *Effect on the theorem:* none; all are standard facts, and I verified the formulas among them by hand or numerically. *Repair:* add these items to the list and to A.6; at lines 98 and 250 cite check 11.

**2. MINOR. Lines 58-62 and 604. The Corollary is not self-contained.** "The proposed inequality" (62) and "the branch condition" (604) are never stated. The reader must guess them from the displayed formula. Also, S is the bifurcation sphere, so "cross-sections of Kerr-Newman horizons" must include it;
a reader who wants a cut strictly inside the future horizon needs Corollary 10.1. *Effect:* the arithmetic and the conclusion are right for the inequality that I infer. *Repair:* write it out before the Corollary, for example "m^2 >= A/(16 pi) + q^2/2 + pi (q^4 + 4 J^2)/A whenever A >= 4 pi sqrt(q^4 + 4 J^2)"
(please compare with the source of the problem; I did not read it), and say that the bifurcation sphere counts as a cross-section.

**3. MINOR. Line 42. "The same signed angular momentum" is used in the theorem without a definition or a pointer.** It is defined at 137-139, with a sign opposite to the usual one. *Effect:* none. *Repair:* add "(Section 2.3; that is, the same value of ma)".

**4. MINOR. Lines 616-617 and 634-635. Corollary 10.1 uses terms that are defined only for S in the original slice.** "Outermost", "enclosure", M_- and {r <= r_a} (49-55) refer to S and to the coordinate r of the slice t = 0. S_eta lies in another hypersurface, and it is not a level set of r.
*Effect:* none; with the obvious definitions the proofs of 7.2 and 7.3 carry over, which I checked. *Repair:* define M_-^eta as the component of the complement of S_eta that contains the other end, and use the leaf parameter of the foliation in place of r.

**5. MINOR. Line 312, first proof of Proposition 4.2 only.** The text says that CD Proposition G.1 "also gives" the bound for y(b) in H^5 x H^6. In the source (p. 14) that proposition is applied with V_x the space of (delta K, delta g), so it gives the bound for the correction, not for y = (Y, N).
*Effect:* none on the theorem, because the second proof (Appendix A) is independent. *Repair:* one sentence. The Picard iterates in that proposition are h_i = psi^2 Phi^2 P* y_i with |y_i| <= C_1 |D f(0) h_i|, and these norms are summable with the stated bound, so y(b), the sum of the y_i, satisfies it too. Or refer to the second proof here.

**6. TYPO. Line 179.** "Ring values (5.7)" means Section 5.7, but (5.7) is also an equation (395). The letters s, n, b, h, c also have several meanings and are only partly listed.

**7. TYPO. Lines 621-628.** The operator B depends on f near S, not only on v. This is harmless, because the symmetry argument holds for every axisymmetric f. Say "f = v near S, independent of s".

**8. TYPO. Lines 9 and 842.** "This is the table asked for" and "issue #8757" refer to a correspondence that the reader does not have.

## 4. My own computations

All in `/workspace/reviews/scratch_e/`. `fdlib.py` is my own library (nonlinear constraint map, central differences at 70-90 digits); c10 uses numpy and sympy. No code of the author is used.

* **c1, (2.4)-(2.10).** (2.7)-(2.9) with random data: left side -0.5968, residual 4.1e-29. Kerr slice against the 4-metric: 2.1e-29 (r = 1.8036), 1.0e-30 (r = 4.7). k_1: max|A| = 3.3e-23, max|D| < 1e-73; k_2: 0. Controls (N, 0) and (N, -beta d_phi) at r = 1.8036: 0.2 to 1.9.
  Evolution with arbitrary lapse and shift: 5e-30 for g, 1e-24 for P.
* **c2, (5.4), (5.5), (5.15).** Differences of the nonlinear map for n = 4, 16, 64 and both signs agree with (5.4), (5.5). Charge of the raw wave by quadrature, tube at r = 1.85, s = +1: (-2.3329048e-5, 2.6811272e-4) at n = 20 and -2.3297449e-5 at n = 80; formula (1): (-2.3295342e-5, 2.6811272e-4). The error falls as n^{-2}.
* **c3, c3b, Lemma 6.1.** Volume integral of the linearized constraints of chi u': (-1.0000000001, -1e-18) for the cut-off 5 to 10, (-1.0000003, 1e-15) for 2 to 4. Nonlinear version (1/eps) P(Phi(I_eps)): -0.99912 at eps = 0.01, -0.99991 at eps = 0.001. j = -0.6 at three radii.
* **c4, exact fractions.** kappa_1 = -2475/16861, kappa_2 = 2280/48413; the worst case allowed by 472-476 is -0.0775 < 0. The variation of N/X + s beta on T_1 is 0.0031 for l = 10^{-3}, below the allowed 0.01.
* **c5, Section 10.** Kerr in coordinates regular at S, exact cuts of the future horizon: theta_+ about 1e-32, area density unchanged, theta_- < 0, H/(eta h) - 1 = 1.05e-6, 1.05e-10, 1.05e-14 for cut parameter 1e-2, 1e-4, 1e-6. h = 0.4346, 0.4311, 0.4216 at z = 0, 0.5, 1. In two examples of Sigma_eta all leaves have H > 0, and theta_+ > 0 outside the cut.
* **c6, Lemma 5.2** at a point of T_1 with n = 7: |L_n R_n S - S| <= 4e-26.
* **c7.** (7.1): 5e-32. (2.12): 1e-28. (A.2), (A.3): 5e-30.
* **c8.** Killing 1-jets at two generic points, masses 1 and 0.97: dimensions 10, 4, 2.
* **c9.** Identities at 98-105 and 138: below 1e-53. Homogeneity of Psi: 6e-33. (A.11): 2e-32.
* **c10, c10b, the exact wave V_n at finite n.** I built V_n from (5.8)-(5.12) and computed q(V_n) from the nonlinear map. b was a product of powers of cosines (class C^9). In every run |D Phi V_n| <= 8e-11 |S_n|.
  In the two tubes of Section 5.7 with l = 10^{-3} and the common value n = 1.6 * 10^6, the normalized charges are q_1 = (-0.146799, +1) and q_2 = (0.047139, -1). Their sum is (-0.099661, 0), and c = 10.034. This supports (1), (5.18), (5.19) for actual exact waves, in floating point. Relative deviation of the first entry from (1): 4e-7 in T_1, 9e-4 in T_2.
  For small n the deviation is large (for n = 1000 in T_1 the correction dominates), as expected: (1) is a statement for large n.

## 5. Facts used in the proof but not listed in Section 11 or A.6

They are the bullets of finding 1. In short: first variation of `sqrt g R`; Gauss equation with lapse; ADM energy and momentum of the Boyer-Lindquist slice; Kerr is vacuum (exact reference missing at lines 98 and 250); hypersurfaces of vacuum spacetimes have vacuum data; invariance of curvature invariants under Killing flows; connectedness after removing the axis;
divergence identity and linearized Ricci operator in Appendix B; variation of the second fundamental form under a change of the ambient metric; smooth extension of (t, phi) -> (-t, -phi) across S; covering with bounded overlap; commutators of difference quotients and duality bounds in negative Sobolev spaces.

## 6. What I did not check

* I did not solve the full nonlinear problem numerically, and I have no value for eps_0.
* The internal proofs of Chrusciel-Delay: I compared statements, hypotheses and quotations only. Appendix A does not need them.
* The full texts of the related work in Section 12: abstracts only.
* The source of the "proposed inequality": I inferred it from the displayed formula.
* c10 used functions b of class C^9, not C^infinity.
* c2 used about 6 minutes of CPU time, more than the one-minute guideline. At most two of my jobs ran at the same time. I changed nothing outside `/workspace/reviews/scratch_e/` except this report.
