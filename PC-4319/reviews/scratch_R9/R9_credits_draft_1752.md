@@TIME@@ (report finished; review started Wed Dec 30 17:15:20 UTC 2026)

# Review R9: statements about other people's papers and claims of novelty

Files under review: `solution/solution.md` (version 13, 646 lines, identical with `reviews/solution_v13.md`), `README.md` (169 lines, file time 17:14:01 UTC), `solution/novelty.md` (111 lines, 17:14:14 UTC). "l. n" is a line of these files. [McC], [LR1], [LR2] are the papers named so in the text, with the page numbers of the PDF files. "Dias et al." is arXiv:2303.07361. "tex l. n" is a line of the LaTeX source in `sources/`. Formulas inside quotations are written in plain text. The proof itself was not reviewed.

## 1. Verdict

What the text says about other papers is accurate. Every cited number of [McC], [LR1], [LR2], Hui et al. and Sen exists and stands for what is attributed to it. All quotations are verbatim. Every sentence of "Relation to LeFloch and Rozoy" is true, including the balance d^3 = (m_+ + m_-)(1+o(1)) and its translation into R^3 = sigma m. No source contains, or announces, a statement that there is no Killing field, and none constructs a static solution with only a finite symmetry group, so the claims of novelty compared with [McC], [LR1] and [LR2] are correct as worded. The weak point is what is not said. Two omissions are serious, because a specialist will notice them at once: (F1) a published uniqueness claim for positive cosmological constant contradicts Theorem 1.2. [McC] and Dias et al. both discuss it and say that it is not correct, but the text never mentions it, and `novelty.md` says "Possible conflicts ... (none)". (F2) The kernel of the linearised equation on Schwarzschild without axial symmetry is presented as known "in physics", with the "complete proof" as the addition. According to its abstract, a paper of 2004 by Kodama proves the result up to gauge; this paper is in the author's own search results. Related rigidity theorems of 2026 are quoted in papers that `novelty.md` cites. One sentence is false as worded (F3). The list of what [LR1] and [LR2] have in common with the proof is not complete (F4 to F7), and Dias et al. and [McC] announce more than the text reports (F8, F9). The other findings are small. All repairs are changes of wording; none concerns the proof or the theorem.

## 2. Findings

Count: 1 wrong as worded (small), 2 misleading, 8 incomplete, 5 wording. The replacement texts T1 to T16 are in Section 3.

| No. | Severity | Location | Finding and main evidence | Replacement |
|---|---|---|---|---|
| F1 | misleading | `novelty.md` l. 93 to 111; `solution.md` l. 519; `README.md` l. 49 to 57 | Masood-ul-Alam and Yu (2015) claim uniqueness for Lambda > 0 in general. This contradicts Theorem 1.2 and is not mentioned. [McC, p. 2]: the claimed proof "is now understood to be incorrect"; [McC, p. 3]: "these results contradict the uniqueness claimed in [36]". Two uniqueness theorems with an extra hypothesis (LeFloch and Rozoy 2010; Borghini, Chruściel and Mazzieri 2023) are not mentioned either. | T1 |
| F2 | misleading | `solution.md` l. 503, 515; `README.md` l. 39 to 41, 46 to 47, 139 to 141; `novelty.md` l. 59 to 65, 71 to 75 | Kernel on Schwarzschild without axial symmetry: Kodama, arXiv:hep-th/0403239, abstract: "it is proved that [...] there exists no stationary perturbation that is regular at the horizon(s) and falls off at infinity [...] except for those corresponding to the stationary rotation of black holes and the variation of the background parameters". Also Andersson and Araneda, arXiv:2601.17206, and propositions in the three December papers that `novelty.md` cites. | T2 |
| F3 | wrong as worded (small) | `solution.md` l. 503; `novelty.md` l. 61 to 63 | "A static perturbation of Schwarzschild of type l >= 2 that is regular at the horizon grows at infinity", "for both parities". False without "up to gauge". And the odd Love numbers of Hui et al. belong to a component that is zero for the static tensors of the text. | in T2 |
| F4 | incomplete | `solution.md` l. 509 to 513, 496; `README.md` l. 45 to 46 | The list that follows "The following parts of the present proof have a counterpart there" omits the linear and nonlinear scheme of [LR1] and [LR2], including the three terms J_1, J_2, J_3. | T4 |
| F5 | incomplete | `solution.md` l. 512, 188, 488 | [LR1, Appendix B.2], pp. 71 to 74, contains the proof for the even modes, with the same radial equation, six weeks before [McC]. | T5 |
| F6 | incomplete | `solution.md` l. 378, 513 | "A reflection leaves one unknown", with a zero found from opposite signs, is also in [LR1], end of the proof of Theorem 6.2, p. 57, for equal masses. The text credits only [LR2]. | T6 |
| F7 | incomplete | `solution.md` l. 513 | The balancing function s - s^(-2) of Proposition 8.2 is in [LR1]: (4.4), p. 28; Lemma 6.1, p. 52; (6.10b), p. 56. | T7 |
| F8 | incomplete | `solution.md` l. 507, 519; `README.md` l. 41, 149 to 150, 167 to 168; `novelty.md` l. 79 to 81 | Dias et al. do not only "mention N > 2": they mention regular polyhedra and "expect the equivalent property within general relativity" (tex l. 216). | T8 |
| F9 | incomplete | `solution.md` l. 5, 507; `README.md` l. 34 to 36, 167; `novelty.md` l. 46 to 49 | The announcement in [McC] is wider than polygons. Remark 5.18, p. 28, begins: "We expect the same ideas to give more general static solutions. For example, placing small black holes [...]". | T9 |
| F10 | incomplete (small) | `solution.md` l. 312, 502 | "Three translations per hole", each an obstruction, reduced by symmetry: this is explained in [McC, Section 2.3], p. 6. | T10 |
| F11 | incomplete (small) | `novelty.md` l. 100 to 105 | Part of the necessary conditions is due to Ambrozio (2017), as Rocha de Farias says (tex l. 100, 190). The same place quotes one more necessary condition, which was not checked. It holds. | T11 |
| F12 | wording | `solution.md` l. 204, 511 | "[LR2] uses a Green tensor": only for the balance. The first approximate solution there, (6.1) and (6.2), p. 28, glues Schwarzschild metrics with rescaled lapse in isotropic coordinates, as (5.4) does. | T12 |
| F13 | wording | `solution.md` l. 511 | "in the same coordinates" is true for de Sitter space, not for the inner metrics: [LR1, p. 17]: "These are reference coordinates, not isotropic coordinates". | T13 |
| F14 | wording | `solution.md` l. 5 | "for two small holes on a line": in [LR2] they are added to Schwarzschild-de Sitter space, which has a third, central hole. | T14 |
| F15 | wording (fairness) | `solution.md` l. 509; `README.md` l. 44 | "used the same scheme before": true, but [McC, p. 3] says that its main results were found "independent of these closely related works". | T15 |
| F16 | wording (optional) | several | Six small points, listed in Section 3. | T16 |

## 3. Evidence and replacement texts

The texts for `solution.md` contain LaTeX, those for `README.md` and `novelty.md` are plain ASCII like these files.

### F1. Uniqueness claims for Lambda > 0

*Evidence.*

- [McC], p. 2: "Under some additional assumptions on the static potential, static uniqueness has been proven for this family of metrics [7, 31], and a proof in the general case has been claimed [36] (however it is now understood to be incorrect)." P. 3: "Note that these results contradict the uniqueness claimed in [36]." Section 5.9 with Proposition 5.20, p. 29, shows for the solutions with a large central hole that the hypotheses of [31] (the level set where V is maximal is a regular surface) and of [7] (this set separates M into two regions with the same virtual mass) fail. The references are [36] A. K. M. Masood-ul-Alam and W. Yu, *Uniqueness of de Sitter and Schwarzschild-de Sitter spacetimes*, Comm. Anal. Geom. 23 (2015) 377-387; [31] P. G. LeFloch and L. Rozoy, *Uniqueness of Kottler spacetime and the Besse conjecture*, C. R. Math. Acad. Sci. Paris 348 (2010) 1129-1132 (arXiv:1009.0936); [7] S. Borghini, P. T. Chruściel and L. Mazzieri, *On the uniqueness of Schwarzschild-de Sitter spacetime*, Arch. Ration. Mech. Anal. 247 (2023), No. 22 (arXiv:1909.05941).
- Dias et al., tex l. 94: these papers "might seem to rule out the existence of static black binaries in de Sitter". Tex l. 204 on Masood-ul-Alam and Yu: "We believe that this work is not correct for a rather technical reason", followed by the reason. Tex l. 210, in the conclusions, which `README.md` l. 148 lists as read, mentions the paper again.
- The claim is not mentioned in `solution.md`, `README.md`, `novelty.md` or `log.md`.
- The author's own search results contain the theorem of LeFloch and Rozoy (`sources/novelty_older_arxiv.tsv` l. 13, `sources/novelty_s2.tsv` l. 10 and 11, `sources/inspire/abstracts.tsv` l. 27; its abstract names the hypothesis "regular maximal level set of the lapse function") and a uniqueness result of Borghini and Mazzieri (`sources/novelty_s2.tsv` l. 33). So `novelty.md` l. 108 to 110, which says of the rigidity theorems found that "they assume nonnegative Ricci or sectional curvature, or a constant norm of the Ricci tensor", is true of the three examples given but not of all theorems in that list.
- The sentence of Lucietti's survey of which `README.md` l. 57 and `novelty.md` l. 86 quote the end begins with the theorem of Borghini, Chruściel and Mazzieri: "a uniqueness theorem for non-extremal Schwarzschild de Sitter black holes has been established under an assumption on the level sets".

*Why there is no conflict with the two theorems (my check).* On the scale D the lapse is N = 1 - D^2 W(y) + o(D^2), y = x/D, with W(y) = (1/sigma) sum_b 1/|y - p_b| + |y|^2/2 (expansion of the outer metric, sympy; the correction u is O(m^(5/6)) there with its scaled derivatives up to order two, and D^2 = (sigma m)^(2/3)). I minimised W numerically (`scratch_R9/max_set.py`). For the regular n-gons with 3 <= n <= 8 the minimum is attained at exactly two points, on the axis of the polygon, for the tetrahedron at 4 points, the octahedron 8, the cube 6, the icosahedron and the dodecahedron 1 (the centre), always with positive definite Hessian. So N is maximal at isolated points only. This set is no surface and does not separate M. As a control, for two holes the minimum is attained on a circle, as Dias et al. found (tex l. 202).

*T1a, `novelty.md` l. 93.* "**Possible conflicts with nonexistence, uniqueness or rigidity theorems (none that stands).**"

*T1b, `novelty.md`, new items before l. 95.*

> - Masood-ul-Alam and Yu, "Uniqueness of de Sitter and Schwarzschild-de Sitter spacetimes", Comm. Anal. Geom. 23 (2015) 377-387, claim uniqueness for Lambda > 0 in general. This would exclude the solutions here, and also those of McCormick, of LeFloch and Rozoy and of Dias et al. McCormick writes that the claim "is now understood to be incorrect" (p. 2) and that their own results contradict it (p. 3); Dias et al. (arXiv:2303.07361) give a reason why it is not correct.
> - Two uniqueness theorems for Schwarzschild-de Sitter space have an extra hypothesis on the set where N is maximal: it is a regular surface (LeFloch and Rozoy, C. R. Math. Acad. Sci. Paris 348 (2010) 1129-1132, arXiv:1009.0936), or it separates M into two regions with the same virtual mass (Borghini, Chrusciel and Mazzieri, Arch. Ration. Mech. Anal. 247 (2023), No. 22, arXiv:1909.05941). McCormick shows in Section 5.9 that their solutions with a large central black hole do not satisfy this. Neither do the solutions here: to leading order N is maximal at isolated points only (two points on the axis for the regular n-gons with 3 <= n <= 8; 4, 8, 6, 1 and 1 points for the tetrahedron, octahedron, cube, icosahedron and dodecahedron; numerical, `reviews/scratch_R9/max_set.py`).
> - These three papers were not opened; they are cited after McCormick and Dias et al.

*T1c, `novelty.md` l. 108 to 110.* Replace "they assume" by "these three assume", and add: "Other theorems in that list assume harmonic curvature or conditions on the Bach or Weyl tensor; for the uniqueness theorems see the first two items."

*T1d, `solution.md` l. 519, after "do not apply to static solutions with $\Lambda>0$."*

> A. K. M. Masood-ul-Alam and W. Yu (*Uniqueness of de Sitter and Schwarzschild–de Sitter spacetimes*, Comm. Anal. Geom. 23 (2015) 377–387) claim uniqueness for $\Lambda>0$ in general. This would exclude the solutions constructed here, and also those of [McC], [LR1] and [LR2]. According to [McC, Section 1] the claim "is now understood to be incorrect", and Dias et al. give a reason. The uniqueness theorems of P. G. LeFloch and L. Rozoy (arXiv:1009.0936) and of S. Borghini, P. T. Chruściel and L. Mazzieri (arXiv:1909.05941) have an extra hypothesis on the set where $N$ is maximal, see [McC, Section 5.9]; `novelty.md` says why it does not hold here.

Add the three papers to the list "Not opened" at the end.

*T1e, `README.md`, new item after l. 56.*

> - Masood-ul-Alam and Yu (Comm. Anal. Geom. 23 (2015) 377-387) claim uniqueness for Lambda > 0 in general, which would contradict the theorem here. The claim "is now understood to be incorrect" (McCormick, p. 2). See `solution/novelty.md`.

### F2 and F3. The kernel on Schwarzschild without axial symmetry

*Evidence for F2.*

- H. Kodama, *Perturbative Uniqueness of Black Holes near the Static Limit in All Dimensions*, arXiv:hep-th/0403239. The abstract is stored in `sources/novelty_older_arxiv.tsv` l. 10 (the title also in `sources/novelty_s2.tsv` l. 7 and 9 and `sources/inspire/abstracts.tsv` l. 14): "For the case in which the horizon has a spatial section with constant curvature, it is proved that irrespective of the value of the cosmological constant, there exists no stationary perturbation that is regular at the horizon(s) and falls off at infinity in the case of negative cosmological constant, except for those corresponding to the stationary rotation of black holes and the variation of the background parameters." No symmetry is assumed. For Schwarzschild in four dimensions this is the content of Proposition 4.6 up to gauge. (The gauge argument, Step 3 of the proof, is what turns "pure gauge" into "T^(v)".)
- arXiv:2612.45148, Section 5, "Infinitesimal rigidity of the Kerr metric", tex l. 1941 to 1962. Proposition 5.1 shows without axial symmetry that the decaying kernel in Bianchi gauge is zero in the class considered: "No invariance under the rotations generated by P = d/dphi is required." It then says: "For integrability and infinitesimal rigidity modulo gauge of Hermitian non-Kähler gravitational instantons with asymptotically locally flat ends, see Andersson and Araneda [Theorem 1.1]", that is L. Andersson and B. Araneda, *Infinitesimal rigidity of Hermitian gravitational instantons*, arXiv:2601.17206. The Euclidean Schwarzschild metric is Hermitian and not Kähler, and it is the member a = 0 of the Riemannian Kerr family, so this theorem should cover it. The author must check the hypotheses in the paper.
- arXiv:2612.45232, Proposition 2.3, tex l. 832 to 846: the kernel on Riemannian Kerr for tensors that are only invariant under the flow of d/dtau is, for zero constant term at infinity, R times 2 nabla^2 t. Remark 2.4 calls this "closely related to the deformation rigidity of Kerr proved by Biquard-Gauduchon-LeBrun and the work of Andersson-Araneda on infinitesimal rigidity".
- arXiv:2612.46732, Proposition 5.1, tex l. 2201 to 2222: the decaying invariant kernel in Bianchi gauge is "one-dimensional and is spanned by" 2 Hess U with U = (R-1) cos(theta) on Kerr (tex l. 2229). This is the function phi_v of (4.2).
- `novelty.md` l. 71 to 75 describes these three papers only as constructions of positive Einstein metrics. The physics references that the text does give (Hui et al., Sen) are correct, but they are not the closest ones.

The literal claims stay true: [McC], [LR1] and [LR2] treat only axially symmetric tensors. But "New here" together with "Proposition 4.6 adds a complete proof" lets the reader think that no proof without symmetry was known.

*Evidence for F3.* (i) Take a 1-form xi of type l >= 2 with compact support outside the horizon. Then Lie_xi g_S is a static perturbation of type l, regular at the horizon, and zero near infinity. So the sentence needs "and is not pure gauge". (ii) Hui et al. define the odd Love numbers "at the level of the field component $h_0$" (tex l. 1799), the component k_{tau phi}; for static fields h_1 is zero because it is proportional to a time derivative (tex l. 875). A static tensor in the sense of Section 2.1 (l. 57) has no such component, and for l >= 2 the odd modes P, Q of the text are pure gauge by (4.7). So the even part of Section 4.3 of Hui et al. is behind Proposition 4.6, the odd part is not.

*T2a (repairs F2 and F3), `solution.md` l. 503. Replace the text from "The odd modes are part of" to "that are needed here." by:*

> The odd modes are part of the classical decomposition named after (4.3). Up to gauge the result is a theorem of H. Kodama (arXiv:hep-th/0403239, abstract): a static black hole whose horizon has constant curvature has no stationary perturbation that is regular at the horizon and falls off at infinity, except rotation and variation of the parameters; no symmetry is assumed, and all dimensions and all values of $\Lambda$ are treated. Infinitesimal rigidity modulo gauge is also a theorem for Hermitian non-Kähler gravitational instantons with asymptotically locally flat ends (L. Andersson and B. Araneda, arXiv:2601.17206, Theorem 1.1, as quoted in arXiv:2612.45148, Section 5). For Riemannian Kerr metrics the decaying kernel in a fixed gauge is determined without axial symmetry in arXiv:2612.45148 (Proposition 5.1), arXiv:2612.45232 (Proposition 2.3) and arXiv:2612.46732 (Proposition 5.1; it is spanned there by $2\nabla^2((R-1)\cos\vartheta)$, the analogue of $T^{(v)}$). An even static perturbation of type $\ell\ge2$ that is regular at the horizon and not pure gauge grows at infinity; this belongs to the statement that the Love numbers of the black hole vanish (L. Hui, A. Joyce, R. Penco, L. Santoni and A. R. Solomon [arXiv:2010.00593, Section 4.3]; four space-time dimensions are a special case there). The Euclidean Schwarzschild metric has three translational zero modes (A. Sen [arXiv:1205.0971, Section 2.4 and Appendix A]). Proposition 4.6 gives an elementary proof by modes for all $\ell$ in the gauge and the function spaces that are needed here.

*T2b, `solution.md` l. 515.* After "the proof of Proposition 4.6 without axial symmetry" insert "(up to gauge the result itself is known, see above)".

*T2c, `README.md` l. 40 to 41.* Replace "the facts behind it are known in physics, see Section 12, the complete proof in the gauge used here is added" by "up to gauge this is a known theorem, see Section 12; an elementary proof in the gauge used here is added". In l. 47 insert "(the result itself is known up to gauge)" after "without axial symmetry".

*T2d, `README.md`, after l. 141.*

> - Kodama, arXiv:hep-th/0403239 (abstract), and Andersson and Araneda, arXiv:2601.17206 (as quoted in arXiv:2612.45148): theorems on the perturbations of Schwarzschild and of gravitational instantons without axial symmetry. Not used in the proof.

*T2e, `novelty.md` l. 61 to 65. Replace the item by:*

> - Kernel on Schwarzschild (Proposition 4.6): up to gauge the result is a known theorem. Kodama, arXiv:hep-th/0403239 (abstract): static black holes whose horizon has constant curvature have no stationary perturbation that is regular at the horizon and falls off at infinity, except rotation and variation of the parameters. Andersson and Araneda, arXiv:2601.17206 (as quoted in arXiv:2612.45148, Section 5): infinitesimal rigidity modulo gauge of Hermitian non-Kaehler gravitational instantons with ALF ends. arXiv:2612.45148 (Proposition 5.1), arXiv:2612.45232 (Proposition 2.3) and arXiv:2612.46732 (Proposition 5.1) determine the decaying kernel on Riemannian Kerr spaces in a fixed gauge without axial symmetry. Hui-Joyce-Penco-Santoni-Solomon, arXiv:2010.00593, Section 4.3: in four dimensions an even static perturbation of type l >= 2 that is regular at the horizon and not pure gauge grows at infinity (vanishing Love numbers; earlier Binnington-Poisson, arXiv:0906.1366, abstract). Sen, arXiv:1205.0971, Section 2.4 and Appendix A: the Euclidean Schwarzschild solution in four dimensions has three normalisable translational zero modes. So only an elementary proof in the gauge and function spaces used here is added, not the fact.

*T2f, `novelty.md` l. 73 to 74.* After "and Chen-Teo spaces." insert "For their statements on the kernel on Riemannian Kerr spaces see above."

Both Kodama's paper and that of Andersson and Araneda should be opened before the text is published; I know them only from the abstract and from the quotation (Section 5).

### F4. The scheme of the linear and the nonlinear problem

`solution.md` l. 509 describes the common scheme in one sentence and continues: "The following parts of the present proof have a counterpart there". The three items that follow (approximate solution, kernels, balance) do not name these counterparts:

| Step here | In [LR1] | In [LR2] |
|---|---|---|
| Source chi T_a and an orthogonality condition for u (5.3, Proposition 6.1) | Theorem 5.6, p. 49 | (4.3), p. 18; Proposition 4.2, p. 22; (6.17), p. 30; (6.18), p. 31 |
| Bound for lambda by pairing with a cut-off of T_a (Section 6) | (5.27) to (5.29), pp. 49 and 50 | Lemma 6.4, p. 32 |
| Uniform estimate by contradiction with the limits de Sitter, Schwarzschild, flat space (Section 6) | (4.27), p. 35; Proposition 4.6, p. 36; Appendix B.1, pp. 70 and 71 (the flat region is treated by a barrier, Proposition 4.5) | Proposition 6.3, p. 32, with the same three cases |
| Index count (Lemma 3.4, Section 6) | Proposition 5.1, p. 40; p. 50 | Lemma 6.2, p. 31; Proposition 6.5, p. 33 |
| Contraction, continuity in the position (Proposition 7.2) | proof of Theorem 6.2, steps 2 and 3, p. 55 | Proposition 7.7, p. 40 |
| Pairing splits into J_1, J_2, J_3 (Proposition 8.2) | - (flux through spheres) | (1.23), p. 7; Lemma 7.9, pp. 42 and 43; (7.46), p. 44 |
| Removal of the gauge term by the Bianchi identity and integration by parts (Lemma 3.2) | Proposition 3.6, p. 26; proof of Theorem 6.2, steps 5 to 7, pp. 56 and 57 | Corollary 8.5, p. 48 |

I found no sign that the text took these steps from [LR1] or [LR2]; all of them are in [McC] too, and the text credits them to [McC]. But [LR1] and [LR2] are earlier.

*T4, `solution.md`, new item after l. 513.*

> - *Linear and nonlinear scheme.* The following steps, adapted here from [McC], occur in [LR1] and [LR2] too: a cut-off of the displacement tensor as additional source, with an orthogonality condition for the correction [LR1, Theorem 5.6; LR2, (6.17), (6.18) and Proposition 6.5]; the bound for its coefficient by pairing with a cut-off of $T^{(v)}$ [LR1, (5.27)–(5.29); LR2, Lemma 6.4]; the uniform estimate by contradiction with the background, Schwarzschild space and flat space as limits [LR2, Proposition 6.3; similarly LR1, Proposition 4.6 and Appendix B.1]; the index count [LR1, Proposition 5.1; LR2, Lemma 6.2]; the contraction and the continuity in the position [LR1, proof of Theorem 6.2; LR2, Proposition 7.7]; the three terms $J_1,J_2,J_3$ of Proposition 8.2 [LR2, (1.23) and Lemma 7.9]; and the removal of the gauge term by the Bianchi identity [LR1, Proposition 3.6; LR2, Corollary 8.5].

In the table row l. 496 add "(the same three terms also in [LR2, Lemma 7.9])" after "same splitting into $J_1,J_2,J_3$".

### F5. The even modes in [LR1, Appendix B.2]

`solution.md` l. 188 and 488 credit the computation for the even modes to [McC] alone, and l. 512 quotes from [LR1] only the statement of Proposition 4.7. Its proof, pp. 71 to 74 (25 October 2026; [McC] is of 8 December), has the same steps: modes, a regular gauge with G = j = 0, for l >= 2 the relation A = -B and the equation (B.5a), for l = 1 the solution A = C(R-2)^(-2), l = 0, and the classification of the remaining gauge fields (B.7a), (B.7b). With sympy I checked that the equation for B in the proof of Proposition 4.6 is (B.5a) multiplied by f/r^2. The end is different: [LR1] excludes decaying solutions by the integral identity (B.5b) and by the explicit regular solution (u^2-1)P_l''(u), u = R-1, given after (B.5c), while [McC, Proposition 4.5] and the text look at an extremum.

*T5a, `solution.md` l. 512, at the end.*

> Its proof [LR1, Appendix B.2] treats the even modes in the same way before [McC]: for $\ell\ge2$ it has the same radial equation [LR1, (B.5a)] and excludes decaying solutions by an integral identity [LR1, (B.5b)] and by the explicit regular solution $(u^2-1)P_\ell''(u)$, $u=r-1$, which grows like $r^\ell$ [LR1, after (B.5c)], where [McC] and Proposition 4.6 use the maximum principle.

*T5b, `solution.md` l. 188 and table row l. 488.* After "proof of Proposition 5.10(b)]" and after "the even cases follow the computation there" insert "(for axially symmetric tensors see also [LR1, Appendix B.2])".

### F6. One unknown by reflection, also in [LR1]

[LR1], p. 57, end of the proof of Theorem 6.2: "For equal masses we restrict every operator and correction to the reflection-invariant class; the same contraction argument and proof of the Einstein equation then use the single obstruction tensor permitted by reflection symmetry and the scalar separation equation." and "the opposite signs at the two ends of the separation interval supply the required separation zero". P. 49, Theorem 5.6: "In the equal-mass reflection-invariant class, the corresponding operator with one obstruction coefficient is bijective with the same bounds." For different masses Lemma 6.1, p. 52, uses two unknowns and a planar degree argument. The statement about [LR2] is right (p. 44).

*T6a, `solution.md` l. 378.* Replace "and [LR2, Proposition 7.10], where a reflection leaves one parameter and the intermediate value theorem is used as here" by "and [LR1, end of the proof of Theorem 6.2] (equal masses) and [LR2, Proposition 7.10], where a reflection leaves one parameter and its zero is found from opposite signs at the ends of an interval, as here".

*T6b, `solution.md` l. 513, last sentence.* "For two equal holes a reflection leaves one unknown in both papers, and its zero is found from opposite signs at the ends of an interval [LR1, end of the proof of Theorem 6.2; LR2, Proposition 7.10], as in Section 9."

### F7. The function s - s^(-2)

[LR1, (4.4)], p. 28: F_0(C, D) = (C, D - D^(-2)), with D = d/(m_+ + m_-)^(1/3) for Lambda = 3 by (4.3), and C the position of the centre of mass; again in Lemma 6.1, p. 52, and (6.10b), p. 56. For two equal holes this D is exactly the s of the text: with sigma = 1/4 and R = s(sigma m)^(1/3) one gets 2R/(2m)^(1/3) = s (sympy). The function B(D) = D/2 - D^(-2) of (2.13), p. 13, is the same up to scaling.

*T7, `solution.md` l. 513, after the sentence with [LR1, Proposition 3.5].* "The combination of the two fluxes that fixes the distance is, up to a constant factor, $D-D^{-2}$ with $D=d/(m_++m_-)^{1/3}$ [LR1, (4.4), (4.5) and (6.10b)]; for two equal holes this is the function $s-s^{-2}$ of Proposition 8.2."

### F8. What Dias et al. say about more than two holes

Tex l. 216, in the conclusions: "We could also consider central configurations containing $N>2$ static black holes in the static patch of de Sitter. These configurations can show interesting properties within the Newton-Hooke approximation. For instance, when $N\geq13$, minimal energy central configurations do not lie on a regular polyhedron. We thus expect the equivalent property within general relativity. The study of these configurations is within the reach of the numerical methods employed in this Letter." (citation mark omitted). So static solutions with more than two holes, and regular polyhedra as their possible shape, are mentioned there as something to be expected. `solution.md` l. 519 says only that they "mention N > 2 as a possible extension", `README.md` l. 41 lists "the Platonic solids" as new without this remark, and `novelty.md` l. 79 to 81 leaves out the sentence with "We thus expect". No solution with N > 2 is constructed there, so the claim itself is right.

*T8a, `solution.md` l. 519.* Replace "and mention $N>2$ as a possible extension" by "and write in the conclusions that central configurations with $N>2$ static black holes could also be considered. They mention regular polyhedra in this connection (for $N\ge13$ the Newtonian configurations of minimal energy do not lie on one) and expect the equivalent property in general relativity, without constructing such solutions".

*T8b, `solution.md` l. 507.* After "it does not speak about the Platonic solids or about Killing fields" insert "(for regular polyhedra see Dias et al. under *Other sources*)".

*T8c, `README.md` l. 41.* "the Platonic solids (Dias et al. mention regular polyhedra in connection with such configurations, without a construction)". L. 167 to 168: "Dias et al. mention central configurations of more than two black holes, also on regular polyhedra".

*T8d, `novelty.md` l. 80.* After "do not lie on a regular polyhedron" insert ", and that they expect the equivalent property in general relativity".

### F9. What [McC] announces

Remark 5.18, p. 28: "We expect the same ideas to give more general static solutions. For example, placing small black holes of equal mass at the vertices of a regular polygon [...]". P. 3: "it appears the ideas considered here can be used to construct much more general static solutions, however we do not pursue this analysis further here (see Remark 5.18)". The text quotes only the example. That the remark names neither Platonic solids nor Killing fields, and gives no proof, is right.

*T9a, `solution.md` l. 507.* Begin with: "[McC, Remark 5.18] expects that the same ideas give more general static solutions, and names polygons as an example:" and continue with the quotation. In l. 5 replace "remarks, without proof, that polygons should work too" by "remarks, without proof, that more general static solutions, for example with polygons, should be possible too".

*T9b, `README.md` l. 34 to 36 and 167; `novelty.md` l. 46.* `README.md` l. 34 to 35: replace "and remarks, without proof, that equal holes at the vertices of a regular polygon of suitable size should work" by "and expects, without proof, that the same ideas give more general static solutions, for example with equal holes at the vertices of a regular polygon of suitable size". L. 167: "McCormick expects more general static solutions and names regular polygons". `novelty.md` l. 46: begin the quotation with the first sentence of the remark, "We expect the same ideas to give more general static solutions. For example, placing small black holes [...]".

### F10. Three translations per hole

[McC, Section 2.3], p. 6: "Without symmetry, each small black hole could be translated in three directions, and each translation gives an obstruction to inverting the linearised equations. Invariance under rotations leaves only the obstruction due to translations along the axis". `solution.md` l. 502 lists the reduction of three translations per hole as new without this reference. New is the reduction by a finite group with (A2), and to one unknown for all holes together.

*T10.* `solution.md` l. 312: after "three translations per hole" insert "(cf. [McC, Section 2.3])". L. 502: after "the intermediate value theorem is enough to find its zero" insert "(that each hole has three translations without symmetry, and that rotations leave one of them, is explained in [McC, Section 2.3])".

### F11. Ambrozio's part in the necessary conditions

Rocha de Farias, tex l. 190: "the uniqueness of the unstable horizon and the topology in Theorem C(iv) are due to [Theorem B] for E = 0" and "For E = 0, the finiteness of pi_1(M) is due to Ambrozio [Theorem B(i)]" (references written out, C in the printed lettering). The solutions here have E = 0. Tex l. 100 quotes a further necessary condition for simply connected static vacuum systems that are neither de Sitter nor Nariai, the inequality sum_i kappa_i (Lambda |S_i| - 4 pi) < 0 [Ambrozio, Theorem C]. With kappa_c = 1, kappa_a = 1/(4m) and the areas of `novelty.md` l. 104 to 105 the left side is 8 pi - pi n/m + 12 pi n m to leading order, so it is negative for small m (sympy, `scratch_R9/check_ambrozio.py`).

*T11, `novelty.md` l. 105, at the end of the paragraph.* "For the vacuum case Rocha de Farias attributes the uniqueness of the unstable horizon, the topology and the finiteness of pi_1(M) to L. Ambrozio, J. Differential Geom. 107 (2017) 1-45, Theorem B, and quotes from the same paper (Theorem C) the inequality sum_i kappa_i (Lambda |S_i| - 4 pi) < 0. It holds here too: the left side is 8 pi - pi n/m + O(m), which is negative for small m."

### F12 to F15. Wording

*T12, `solution.md` l. 511, last sentence.* "[LR2] glues Schwarzschild metrics with rescaled lapse into Schwarzschild–de Sitter space [LR2, (6.1), (6.2)] and adds, for the balance, a Green tensor to the outer metric [LR2, (7.23)]." In l. 204 replace "are as in [McC, Section 5.2], where other coordinates are used" by "are as in [McC, Section 5.2], where other coordinates are used, and in [LR2, (6.1), (6.2)], in isotropic coordinates as here".

*T13, `solution.md` l. 511.* Replace "is explicit too, and in the same coordinates:" by "is explicit too, with the same coordinates on de Sitter space:", and write "(for equal masses)" after the formula for the lapse, because (2.12), p. 13, is the case of equal masses; the general one is (4.6b), p. 28.

*T14, `solution.md` l. 5.* Replace "for two small holes on a line with axial symmetry" by "for two small holes on a line, added to de Sitter space and to Schwarzschild–de Sitter space, with axial symmetry".

*T15, `solution.md` l. 509, after the quotation from [McC].* "[McC] adds that its main results were found independently of these papers (p. 3)." The source: "The main results of this article were found with the help of AI tools in September 2026, independent of these closely related works". In `README.md` l. 44 add "(McCormick's results were found independently of them)".

### F16. Optional small points

1. `solution.md` l. 509: "all tensors there are invariant under the rotations about the axis" and l. 512: [LR1, Lemma 4.4] "needs no symmetry either". Write "all tensors in the gluing argument".
2. `solution.md` l. 472: "(4.5)-(4.7) [...] The even ones are those of [McC, Appendix C]". The even part of (4.5) is [McC, (14)], p. 12, in Section 4.2. Write "[McC, (14) and Appendix C]". (L. 186 has it right.)
3. `README.md` l. 51 to 54, "Known solutions with three or more horizons", lists only the constructions with proof. Add "numerical: Dias et al. (2303.07361; rotating: 2406.10333)", or write "constructed with proof".
4. `novelty.md` l. 71 to 73: arXiv:2612.45148 also constructs metrics on S^n for n >= 10, and only arXiv:2612.46732 uses Chen-Teo spaces.
5. `solution.md` l. 36, "black-hole horizons in the usual sense", has no reference. The terms "horizons of black hole type and of cosmological type" are used in the abstract of S. Borghini and L. Mazzieri, *On the mass of static metrics with positive cosmological constant: II* (arXiv:1711.07024; `sources/novelty_s2.tsv` l. 33). The definition should be looked up there and cited.
6. For information: arXiv:2612.46732 (29 December 2026), proof of the main theorem, paragraph "Killing fields" (tex l. 3940 to 3980), excludes a second Killing field of glued closed Einstein metrics by the compactness argument of (10.4), that is by normalising the first jet at one point and passing to the limit. The argument is a standard one and the results are independent. If the author wants to be complete, `novelty.md` l. 75 is the place to say so.

## 4. Checked and found correct

Numbers from the PDF files unless "tex" is given. One line for each statement.

**`solution.md`, introduction and Sections 1 to 11**

1. L. 3: the question is the one in `task.md`, which itself names the example of polygons.
2. L. 5: [McC] treats holes on a line with O(2)-symmetry (pp. 5 and 6) and remarks on polygons without proof (p. 28); [LR1] and [LR2] are earlier (25 October, 23 November; [McC] 8 December 2026).
3. L. 13: [McC, Definition 2.1], p. 4: nondegenerate means smooth extension with a suitable period of tau.
4. L. 46: [McC]: -1/20 < nu < 0, p. 17.
5. L. 52: [McC, Sections 2.2, 3.1, 3.2, 4.1, 5.2, 5.3], pp. 5, 7, 8, 11, 16, 20.
6. L. 93: [McC, (8)], p. 8; (10), p. 9; DeTurck and Ebin are credited in Section 3.2, p. 8.
7. L. 98, 106, 110: [McC, Lemma 3.2], p. 8; Proposition 3.3 and Lemma 3.4, p. 9.
8. L. 116: [McC, proof of Proposition 5.11], p. 23: self-adjoint at a Ricci-flat metric.
9. L. 118: [McC, Proposition 3.7(b)], p. 10, and Lemma A.1, p. 30.
10. L. 126: [McC] works with O(2)-symmetric tensors and excludes Killing fields by the reflections (p. 6; Lemma 3.5, p. 10); [LR1, Lemma 4.4], p. 33, needs no symmetry; [LR1, Proposition 4.7], p. 37, is for axially symmetric tensors without odd modes.
11. L. 128, 132: [McC, Lemma A.5(b)], p. 32; Lemma 5.9, p. 21.
12. L. 136, 138: [McC, Proposition 4.1], p. 11; [LR1, Lemma 4.4], p. 33; [McC, (11)], p. 9.
13. L. 149: [McC, Proposition 5.10(a)], p. 21; [LR1, (4.35), (4.36)], p. 37: phi = (R-1) cos(theta) harmonic, trace and gauge condition of the tensor.
14. L. 153: [McC, Lemma A.6], p. 32, and Lemma A.8, p. 33.
15. L. 161: [McC, Proposition 5.10(b)], pp. 21 and 22; [LR1, Proposition 4.7], p. 37.
16. L. 169, 171: Regge-Wheeler and Zerilli in [McC, Section 4.2], p. 11; Lemma 4.3, p. 11.
17. L. 186: [McC, (12), (13)], p. 11, (14), p. 12, with the letters A, B, I, J, G; (4.6) is Appendix C, p. 35, for I = G = 0, M = 1, Lambda = 0.
18. L. 188: [McC, Lemma 4.4], p. 12; Propositions 4.5 to 4.7, p. 13; the reflections exclude the odd modes there (p. 6).
19. L. 204: [McC, Section 5.2], from p. 16; Lemma 5.5, p. 17, uses solutions that are singular at a point; "Green tensors" is marked as the author's own word; [LR1, Section 3.2], from p. 16.
20. L. 207, 213, 219: [McC, Sections 5.1 and 5.2], pp. 15 to 20; (22), p. 18, keeps the surface gravities fixed; r_1 = m^(2/5), p. 19.
21. L. 276, 290, 294: [McC, (26), (27), (28)] and Proposition 5.11, p. 23; Lemma A.2, p. 31.
22. L. 320, 325, 345, 350: [McC, Lemma 5.12, Proposition 5.13], p. 24; Lemma 5.14, p. 25; Proposition 5.15, p. 26; Lemma 5.16 and Remark 5.17, p. 27.
23. L. 378: [McC, Section 5.7], p. 28, uses Brouwer's theorem; Corollary 5.2, p. 15; [LR2, Proposition 7.10], p. 44: "The intermediate value theorem and the mean value theorem prove the last assertion."
24. L. 390: [McC, proof of Corollary 5.2], p. 15: Ric(n,n) = 3 - K and the second variation of area with K - 3; (33), p. 29, compares distances of horizons.
25. L. 432, 529: [McC, Appendix C], p. 35. L. 465: Appendix A, from p. 30.

**`solution.md`, Section 12**

26. L. 474: version 1 of 8 December 2026 (p. 1); definition of the O(2)-symmetry (pp. 5 and 6).
27. L. 476 to 498: all numbers in the 21 rows of the table exist and fit. Also Theorem A (p. 2), Theorem 5.1 (p. 15), Lemma 3.1 (p. 7), Lemmas 5.3 (p. 16), 5.4 (p. 17), 5.6 (p. 18), 5.7 (p. 19), Proposition 5.8 (p. 20), Lemmas A.3, A.4 (p. 32), Proposition A.7 (p. 33), Appendix B (p. 34), (24) (p. 19).
28. Same table: error O(m^(2/5)), parity argument and splitting (31) in [McC, Proposition 5.15], p. 26; mass ratios arbitrary; Christoffel symbols in Appendix C.
29. L. 502 to 505: the four points are new compared with [McC] (with the additions F2, F8, F9, F10).
30. L. 503: Hui et al., Section 4.3, "Spin-2: Love numbers"; D = 4 is a special case, all Love numbers vanish there (tex l. 276, 1836, 2054).
31. L. 503: Sen, Section 2.4 (contribution of the zero modes) and Appendix A, "Normalizability of the zero modes": three translational zero modes for Schwarzschild in four dimensions (tex l. 1309, 2318).
32. L. 507: the quotation from [McC, Remark 5.18], p. 28, is verbatim; no proof, no Platonic solids, no Killing fields.
33. L. 509: the quotation from [McC], p. 3, is verbatim apart from the citation marks.
34. L. 509: symmetry class: [LR1], p. 6; [LR2], p. 28; axial Killing field; the common scheme.
35. L. 511: [LR1, (2.12)], p. 13; (3.9) to (3.11), p. 16; (3.12) to (3.14), p. 17; (3.22), p. 21: exact Schwarzschild-de Sitter near the holes, exact de Sitter outside, the quoted lapse with a conformally flat metric between, matched constants.
36. L. 512: [LR1, Lemma 4.4], p. 33, with (4.22): gauge div k = (1/2) d tr k, no symmetry assumed.
37. L. 512: the quotation from [LR1, Proposition 4.7], p. 37, is verbatim (there with a capital "In"); "The reflection phi -> -phi excludes the odd tensor harmonics", p. 71.
38. L. 513: [LR1, (6.5)], p. 54: d = (m l^2)^(1/3)(1 + O(eps^p)) with m the total mass, so d^3 = (m_+ + m_-)(1 + o(1)) for l = 1.
39. L. 513: for equal masses (2R)^3 = 2m, that is R^3 = m/4 = sigma m with sigma = 1/4 (sympy).
40. L. 513: [LR1, Proposition 3.5], p. 24, with (3.8), p. 16: flux of the Einstein tensor through spheres.
41. L. 513: [LR2, Lemma 7.9], pp. 42 and 43, and Proposition 7.10, p. 44: pairing with a cut-off of the displacement tensor; one unknown by reflection (p. 6); intermediate value theorem.
42. L. 515: the three claims compared with [LR1] and [LR2] are true.
43. L. 517: agrees with the reviews R2, R3, R5, R7, R8 and with `log.md`.
44. L. 519: the equation of Dias et al.; "central configurations" (tex l. 112); two equal holes, numerically. For equal masses it gives R^3 = sigma m; I checked this for the n-gons with 3 <= n <= 7 and the five solids.
45. L. 519: arXiv:2612.44998 is asymptotically flat, Lambda = 0; arXiv:2612.32747 assumes rotating horizons.
46. L. 633 to 646: authors, titles and versions of the reference list.

**`README.md`**

47. L. 34 to 42 and 44 to 47: correct, with the additions above.
48. L. 51 to 57: [McC]; [LR1]; [LR2]; Ozuch (static, axisymmetric, equal surface gravities, Proposition 6.4, p. 43); Tian (S^2 x [0,1], axisymmetric, pp. 2 and 3); Katona and Lucietti (extremal horizons); Lucietti (quotation in `novelty.md` verbatim).
49. L. 135 to 158: descriptions of the sources; the balance d^3 = 2m agrees.
50. L. 167 to 169: correct, with F8 and F9.

**`novelty.md`, below "Result"**

51. L. 45 to 60: [McC], [LR1], [LR2]. No polygon, polyhedron, Platonic solid, dihedral or other finite group in [LR1] and [LR2] (own text search in all local sources).
52. L. 66 to 68: Ozuch; arXiv:2610.10425, 2610.18219, 2610.29882: torus symmetry.
53. L. 69 to 70: all known solutions with several horizons in Tian's introduction are axisymmetric.
54. L. 71 to 75: identity component of the isometry group S^1 in the first two; no statement on static metrics in any of the three.
55. L. 76 to 84: Dias et al.: formula, quotation, N >= 13, the computation of the balance.
56. L. 85 to 87: Lucietti: quotation, journal, July 2026. L. 88: arXiv:2406.10333, numerical, rotating, axisymmetric. L. 89 to 91: Ridgway and Weinberg.
57. L. 95 to 96: Huang et al.: asymptotically flat.
58. L. 97 to 99: Alexakis: all horizons rotating, T not identically zero on the bifurcation sphere; only a sketch for Lambda different from 0. For static triples T vanishes there, so the theorem does not apply.
59. L. 100 to 107: Rocha de Farias: in the printed lettering C is "Compact systems with several horizons" and D "Area, mass and charge of horizons"; the conditions are as stated and hold; the quotation "numerically, without a rigorous proof" is verbatim.
60. L. 108 to 111: the three named theorems; Ric(n,n) = 3 - K_S < 0 at the small horizons.

**Questions 3 and 4 of the task.** I read [LR1], [LR2] and [McC] completely and searched all 35 local TeX files and the stored result lists for polygons, polyhedra, finite or dihedral symmetry, solutions without Killing field and announcements of extensions. The only relevant places are [McC, p. 3 and Remark 5.18] and Dias et al., tex l. 216. Ideas of [LR1] and [LR2] that occur in the proof and are not credited are those in F4 to F7; I found no others.

## 5. What I could not check

- No PDF is stored for Hui et al., Sen, Dias et al., Rocha de Farias, Huang et al., Alexakis and the papers of December 2026 on Einstein metrics. Their section and theorem numbers were counted from the LaTeX source.
- Not available locally, known to me only through quotations or abstracts: Kodama 2004; Andersson and Araneda 2026; Masood-ul-Alam and Yu 2015; LeFloch and Rozoy 2010; Borghini, Chruściel and Mazzieri 2023; Borghini and Mazzieri; Ambrozio 2017; Besse; Regge-Wheeler and Zerilli; DeTurck; Ebin. In Kodama's abstract the condition at infinity is stated for negative cosmological constant; that the asymptotically flat case is included follows from its next sentence ("either asymptotically flat, de Sitter or anti-de Sitter"). The exact decay condition must be read in the paper.
- From memory only, to be looked up by the author if wanted: the classification of stationary solutions of the linearised Einstein equation on Schwarzschild without symmetry by D. Häfner, P. Hintz and A. Vasy (linear stability of slowly rotating Kerr black holes), and P. Tod, *Spatial metrics which are static in many ways*, on metrics with more than one static potential, which is related to (10.1) in the proof of Lemma 10.1.
- Whether the literature search is complete. I had no network and could judge only what is stored.
- Statements about what was read when, and that [LR1] and [LR2] were not used in the proof, can be compared only with `log.md`, with which they agree.
- The check of the maximum set in F1 is numerical and concerns the leading order of the lapse.

## 6. Files

My notes and programs are in `reviews/scratch_R9/`: `check_algebra.py`, `check_ambrozio.py`, `max_set.py`, `max_set_body.py` (sympy and scipy checks), `verify_quotes.py`, `verify_report.py` (quotations), `number_pages.py`, `count_numbers.py` (numbers and pages), `uniq_lists.py`, `kernel_lists.py`, `search_tex.py` (searches). No existing file was changed.
