Wed Dec 30 18:47:43 UTC 2026 (report finished; review started Wed Dec 30 18:17:39 UTC 2026)

# Review R10: the sentences that are new or changed in version 14

Files under review: `solution/solution.md` (version 14, 665 lines, identical with `reviews/solution_v14.md`), `README.md` (192 lines), `solution/novelty.md` (151 lines), `status.json`, `reviews/README.md` (72 lines), as they were on 2026-12-30 at 18:17 UTC. "l. n" is a line of these files. Pages are the printed page numbers of the PDF files. [McC], [LR1], [LR2] are the papers named so in the text; "Dias et al." is arXiv:2303.07361v2; "MY" is Masood-ul-Alam and Yu, Comm. Anal. Geom. 23 (2015) 377-387; "BCM" is Borghini, Chruściel and Mazzieri. The proof was not reviewed.

## 1. Verdict

The revision changed no statement, no formula and no step of the proof. Every theorem, equation, section and page number in the changed sentences exists and stands for what is attributed to it, and every quotation is verbatim. The paragraph on MY is right in its mathematics: Theorem 2.3 of MY has no hypothesis that the solutions of Theorem 1.2 violate, so it is a genuine contradiction, and the objection is valid.

One thing in that paragraph is wrong, the attribution (F1). The objection is not only due to Dias et al.: BCM published it in the journal version of a paper that the text cites in the arXiv version only, where it does not occur. This repair is necessary; it also makes the paragraph stronger, because the proof in MY has been refuted in a mathematical journal as well.

The other findings are smaller. Two descriptions of other papers omit a hypothesis or a restriction (F2, F4); without the hypothesis in F2 the sentence is false. One sentence claims slightly too much novelty and contradicts other lines of the same text (F3). One numerical statement is made for all solutions but was tested for some (F5). Two sentences in the files around the text are outdated (F6, F7), five are loosely worded (F8 to F12). I could also locate the mistake in MY (F14, optional). No finding concerns Theorem 1.2 or its proof.

## 2. Findings

Count: 3 wrong (one attribution, two outdated sentences), 1 misleading, 3 incomplete, 5 wording; F13 lists what must be updated after this review, F14 is an optional addition. The replacement texts T1 to T14 are in Section 3.

| No. | Severity | Location | Finding and evidence | New text |
|---|---|---|---|---|
| F1 | wrong (attribution) | `solution.md` l. 526; `README.md` l. 57-58; `novelty.md` l. 113, 116-117; `status.json` l. 6; references: `solution.md` l. 657, `README.md` l. 156-157 | "The objection is due to Dias et al." BCM, Arch. Ration. Mech. Anal. 247 (2023), article 22, https://doi.org/10.1007/s00205-023-01860-1, published online 9 March 2023, last paragraph before Section 1.1: "The claims in [45] are based on calculational mistakes, which can be seen as follows: in order to justify their assertion the authors get rid of the boundary by doubling the manifold." Then the same argument: Schwarzschild-de Sitter space, double S^1 x S^2, zero mass, so the doubled manifold would be S^3. [45] is MY. The first arXiv version of Dias et al. is of 13 March 2023, and they thank "Stefano Borghini, Lorenzo Mazzieri and Ryan Unger for valuable discussions and correspondence regarding [48]" (p. 5; [48] is MY). arXiv:1909.05941v1 (2019), the version that was read for the text, does not mention MY. (The author found this passage at the same time, `log.md`, 18:41 UTC. I read it in the local copy `sources/bcm_arma/article.html`.) | T1 |
| F2 | incomplete (false as worded on the exterior region) | `solution.md` l. 508, first sentence; `novelty.md` l. 66-67 | The hypothesis of regularity at the horizon is missing. Häfner, Hintz and Vasy, Theorem 8.1, p. 58: "suppose ġ is an outgoing mode solution"; p. 9: the outgoing condition "in particular entails the smoothness of h across H+". Without it the sentence is false: for every l >= 2 there is an even static solution with H_0 = Q_l^2(r/m - 1) (associated Legendre function of the second kind), which decays like r^(-l-1), is singular at r = 2m and is not pure gauge. | T2 |
| F3 | misleading | `solution.md` l. 506, 509 | "The kernels of Section 4 are computed here without axial symmetry, and this goes beyond [McC], [LR1] and [LR2]". True for Schwarzschild only. For de Sitter space [LR1, Lemma 4.4, p. 33] needs no symmetry, as the text itself says in l. 126 and l. 516; for flat space [McC, Lemma 5.9, p. 21] uses none. "An elementary proof by modes" also fits Schwarzschild only (Proposition 4.3 is an integral argument). l. 509 does not mention [LR1, Lemma 4.4]. | T3 |
| F4 | incomplete | `solution.md` l. 508; `novelty.md` l. 72-73 | "For Riemannian Kerr metrics the decaying kernel in a fixed gauge is determined without axial symmetry in ...". The three papers treat one Kerr metric up to scale and orientation, a = +-m/sqrt 3 (2612.45148, p. 5; 2612.45232, p. 3: "We will use a particular Kerr metric"; 2612.46732, p. 16), and only tensors that are invariant under the Killing field that corresponds to d/dtau: 2612.45148, Proposition 5.1, p. 21: "invariant under the flow of K = ∂Y and under τ" (a discrete symmetry); 2612.45232, (2.18), p. 12: "L_K h = 0"; 2612.46732, Proposition 5.1, p. 28: "K-invariant". The third paper treats a Chen-Teo metric as well. The proposition numbers are right. | T4 |
| F5 | incomplete | `solution.md` l. 528; `novelty.md` l. 121-125 | "Indeed, to leading order N is maximal here at isolated points only (a numerical observation ...)" speaks about all solutions of Theorem 1.2, that is about every admissible P. `max_set.py` tests 3 <= n <= 8 and the five solids. My own program found no exception in a larger test (Section 5, question 4), but it is a test and not a proof. The conclusion before it ("so these do not satisfy the hypotheses") follows from logic alone and does not need the observation. | T5 |
| F6 | wrong (outdated) | `reviews/README.md` l. 60 | "No reviewer has read the credits added in versions 11 and 12." R9 read them in version 13, see l. 16 and l. 62 of the same file. | T6 |
| F7 | wrong (outdated) | `README.md` l. 96-97 | "in credits and remarks on the sources (checked by R8 and R9)": R9 did not see the sentences that are new in version 14. | T7 |
| F8 | wording | `solution.md` l. 508; `novelty.md` l. 74-75 | That a regular even static perturbation grows at infinity "belongs to the vanishing of the Love numbers". It belongs to their computation. In every dimension the regular solution grows like r^(L+1) (Hui et al., (4.71), p. 37); the Love number is the coefficient of the decaying part, and that is what vanishes in four dimensions (p. 39). | T8 |
| F9 | wording | `novelty.md` l. 136-137 | "attributes ... the topology ... to Ambrozio". arXiv:2611.32478, p. 8: "the uniqueness of the unstable horizon and the topology in Theorem C(iv) are due to [3, Theorem B]". Theorem C(iv) is the case of an unstable horizon (a ball minus balls). In `novelty.md` "the topology" reads as "a spherical space form minus balls" two sentences before, which is Theorem C(v) and is not attributed to Ambrozio. | T9 |
| F10 | wording | `solution/code/novelty/max_set.py` l. 5 | "sigma = the constant of (A3)". There is no (A3) in `solution.md`, only (A1) and (A2). | T10 |
| F11 | wording | `solution.md` l. 640; `README.md` l. 53 | The list "Papers opened for this text (arXiv versions of 30 December 2026)" now contains a paper that is not on arXiv (MY). The section "Relation to the sources listed in task.md" now begins with a paper that `task.md` does not list. | T11 |
| F12 | wording | `README.md` l. 93, 126 | l. 93: "All numbers and quotations were right, but ..." leaves out that R9 found one sentence wrong as worded (`reviews/README.md` l. 16 says it). l. 126: "`novelty/` literature queries": the folder also contains the check of the maximum set. | T12 |
| F13 | after this review | see T13 | Numbers of reviews and of the final version. | T13 |
| F14 | optional addition | `solution.md` l. 526; `novelty.md` l. 107-117 | The mistake in MY can be named: one coefficient on p. 381, see Section 4. Also, Theorem 2.3 as stated omits the Nariai solution (two spherical horizons, V > 0 between them), so it fails already for a classical solution. | T14 |

## 3. Replacement texts

**T1.** (a) `solution.md` l. 526, from "The argument given for it cannot be right." to "when I read the paper:":

> The argument given for it cannot be right. This has been published twice, with the same reason: by S. Borghini, P. T. Chruściel and L. Mazzieri in the journal version of [arXiv:1909.05941] (Arch. Ration. Mech. Anal. 247 (2023), article 22, last paragraph before Section 1.1; the arXiv version does not contain it), who write that the claims "are based on calculational mistakes", and by Dias et al. [arXiv:2303.07361, p. 4], who thank Borghini, Mazzieri and R. Unger for correspondence on it. I found it confirmed when I read the paper:

The rest of the paragraph can stay.

(b) `README.md` l. 57-58, the parenthesis: "(published objection of Borghini, Chrusciel and Mazzieri, Arch. Ration. Mech. Anal. 247 (2023), article 22, Section 1, and of Dias et al., 2303.07361, p. 4; checked here)".

(c) `novelty.md` l. 113, last sentence: "This objection is published by Borghini, Chrusciel and Mazzieri (Arch. Ration. Mech. Anal. 247 (2023), article 22, https://doi.org/10.1007/s00205-023-01860-1, last paragraph before Section 1.1: "The claims in [45] are based on calculational mistakes"; not in arXiv:1909.05941v1) and by Dias et al. (arXiv:2303.07361, p. 4; on p. 5 they thank Borghini, Mazzieri and Unger for correspondence on the paper)."

(d) `novelty.md` l. 116-117, last sentence: "The Crossref record of the paper (data of 2025-10-07, `sources/masood/doi_a7.json`) names no erratum."

(e) `status.json` l. 6: "(objection of Borghini-Chrusciel-Mazzieri, Arch. Ration. Mech. Anal. 247 (2023) 22, and of Dias et al., checked; McCormick: 'now understood to be incorrect')".

(f) `solution.md` l. 657 and `README.md` l. 156-157: add "doi:10.1007/s00205-023-01860-1 (the remark on the claim of Masood-ul-Alam and Yu is only in the journal version)".

**T2.** `solution.md` l. 508: "D. Häfner, P. Hintz and A. Vasy prove without any symmetry that a stationary solution of the linearised vacuum equation on Schwarzschild that is smooth across the future horizon and has a decay rate between $r^0$ and $r^{-1}$ at infinity is up to gauge a variation of the mass or a rotation [arXiv:1906.00860, Theorem 8.1]." The same words in `novelty.md` l. 66-67.

**T3.** `solution.md` l. 506: "**The kernels without axial symmetry.** On Schwarzschild the kernel is computed here without axial symmetry, and this goes beyond [McC], [LR1] and [LR2]; on flat space and on de Sitter space [McC, Lemma 5.9] and [LR1, Lemma 4.4] need no symmetry either. But the results are known. For Schwarzschild, what is added is an elementary proof by modes, for static tensors, in the gauge and the function spaces that are needed here." At the end of l. 509: "[LR1, Lemma 4.4] proves the analogue of Proposition 4.3 in the gauge $\mathrm{div}\,k=\frac12d\,\mathrm{tr}\,k$."

**T4.** `solution.md` l. 508: "For one Riemannian Kerr metric ($a=\pm m/\sqrt3$; in the third paper also for a Chen–Teo metric) the decaying kernel in a fixed gauge, on tensors that are invariant under the Killing field corresponding to $\partial_\tau$, is determined without axial symmetry in [arXiv:2612.45148, Proposition 5.1] (there with one more discrete symmetry), [arXiv:2612.45232, Proposition 2.3] and [arXiv:2612.46732, Proposition 5.1]." `novelty.md` l. 72-73: "decaying kernel in a fixed gauge on one Riemannian Kerr space (a = +-m/sqrt 3; the third also on a Chen-Teo space), for tensors invariant under the Killing field that corresponds to d/dtau, without axial symmetry."

**T5.** `solution.md` l. 528: "Indeed, in the examples that were tested $N$ is, to leading order, maximal at isolated points only (numerical, see `novelty.md`)." `novelty.md` l. 125, after "R9's own program": "; R10, own program: the same for n = 9 to 30 and for ten larger n up to 472, two points on the axis with 1 + z^2 = (n/sigma)^(2/3); only the centre for n = 473 to 475, 500, 700, 1000".

**T6.** `reviews/README.md` l. 60: "R9 read the credits added in versions 11 and 12 as part of version 13."

**T7.** `README.md` l. 97: "(checked by R8, R9 and, for the sentences new in version 14, R10)".

**T8.** `solution.md` l. 508: "In physics, the fact that an even static perturbation of type $\ell\ge2$ grows at infinity if it is regular at the horizon and not pure gauge is part of the computation of the Love numbers (L. Hui, A. Joyce, R. Penco, L. Santoni and A. R. Solomon [arXiv:2010.00593, Section 4.3]; in four space-time dimensions these numbers vanish), and ...". `novelty.md` l. 75: "(part of the computation of the Love numbers, which vanish in four dimensions; earlier ...".

**T9.** `novelty.md` l. 136-137: "For the vacuum case the paper attributes the uniqueness of the unstable horizon, the topology if one horizon is unstable (a ball minus balls) and the finiteness of pi_1(M) to Ambrozio (next item)."

**T10.** `max_set.py` l. 5: "p_b = unit vectors (vertices), sigma = sum_{b != a} 1/(2|p_a - p_b|) as defined before Lemma 1.1; by symmetry sum_{b != a} (p_a - p_b)/|p_a - p_b|^3 = sigma p_a."

**T11.** `solution.md` l. 640: "Papers opened for this text (arXiv versions of 30 December 2026; the paper of Masood-ul-Alam and Yu and the remark on it by Borghini, Chruściel and Mazzieri in the journal versions):". `README.md` l. 53: "## Relation to the sources listed in task.md and to a published claim".

**T12.** `README.md` l. 93: "All numbers and quotations were right and one sentence was wrong as worded, but the text did not mention ...". l. 126: "`novelty/` literature queries and the numerical check of the maximum set".

**T13.** To be updated when this review is recorded and version 15 is made: `reviews/README.md` l. 3 ("All nine reviews"), the table after l. 16, l. 64 ("`solution_v14.md` is the final version"), l. 72 ("`scratch_R1` to `scratch_R9`"); `README.md` l. 92-97 (list of reviews, "version 14"); `status.json` l. 5 ("Nine fresh-context reviews", "reviews/solution_v14.md = solution/solution.md"); `solution.md` l. 522 (names R9 as the last review).

**T14.** Optional, `solution.md` l. 526, before the sentence on [McC]: "The mistake is in the comparison of the expansions (9) and (10) there, from which $m=0$ is concluded: in the formula for $\tilde\Pi^{ik}\tilde\Gamma^m_{ik}$ on p. 381 the coefficient of $m^2R^{-4}X^m$ must be $-\frac52$ instead of $-\frac12$. Then the term $-2cm^2ZR^{-6}$ in (9) disappears, and (9) and (10) agree for every $m$." Section 4 has the computation; please redo it before you use it.

## 4. The mistake in MY

MY compute the Euclidean Laplacian of V in the inverted coordinates X = x/r^2 at a point q of the horizon in two ways, (9) on p. 381 and (10) on p. 382. The results differ by one term, -2 c m^2 Z R^(-6) in (9). From this: "Equation (10) contradicts Equation (9) unless m = 0". The terms with m^2 in (9) contain neither curvature nor Lambda, Omega or v. So they can be tested in the simplest case: Pi = psi^4 |dX|^2 with psi = 1 + m/(2R), and V = c z = c Z/R^2.

- Correct contraction: Pi^{ik} Gamma^m_{ik} = -2 psi^(-5) d_m psi = m R^(-3) X^m - (5/2) m^2 R^(-4) X^m + ... . MY print -(1/2) m^2 R^(-4) X^m. This is the result if one contracts with delta^{ik} instead of the inverse metric Pi^{ik}.
- (9) is the sum of three parts. As X^m d_m V = -V, their coefficients of c m^2 Z R^(-6) are: 5 from (delta - Pi^(-1)) d d V, then +5/2 from the contraction (with the printed value +1/2), and -15/2 from (8). The sum is 0; with the printed value it is -2, exactly the spurious term.
- So (9) and (10) agree for every m. This must be so: the computation is local at q, and if u is a solution of (6) that is regular near q with u(q) = 1, then G + kappa u has the same properties near q as G, with m + 2 kappa in place of m. No local computation can give m = 0.

`my2015_error.py` confirms this with sympy: exact Laplacian -2cZ/R^4; sum with the correct contraction -2cZ/R^4; sum with the printed one -2cZ/R^4 - 2cm^2 Z/R^6. MY call the computation "tedious", and their acknowledgment (p. 383) says that an error in an earlier version of (10) had been corrected. BCM write "calculational mistakes" but do not say where.

## 5. Checked and found correct

**Question 2 (MY).** Theorem 2.3, p. 382, read in full together with the hypotheses on p. 378 (compact, V > 0 inside, V = 0 on the boundary, regular 4-geometry) and "In particular, the V = 0 set has only two connected components". The solutions of Theorem 1.2 satisfy all of this. The description of the argument in `solution.md` and `novelty.md` is correct: Green function on the double, pole on the horizon, two expansions, m = 0, positive mass theorem; for several components "As before we show that g is conformally flat". Schwarzschild-de Sitter space satisfies all hypotheses, its double is S^2 x S^1, so the objection applies. The mass is not zero there: own computation, 2A with A = sum_{k>=1} 1/sinh(kL/2) and L the length of the circle factor; 0.0100, 0.0498, 0.0978, 0.1437, 0.1789 for mass parameters 0.01, 0.05, 0.1, 0.15, 0.19 (`sds_mass_check.py`). [McC], p. 2 and p. 3: quotations verbatim. Volume, pages, DOI: right.

**Question 3 (kernels).**
- Häfner, Hintz and Vasy: range of decay, no symmetry, conclusion; gauge div k = (1/2) d tr k; dimension 7 (Proposition 1.3, p. 10; Proposition 9.1, pp. 69-70) and its description; (6.7), p. 42, (7.33), p. 52, (9.3b), p. 70. For m = 1 their potential (r - m)S is phi_v of (4.2), so their tensor is T^(v)/2. T^(v) has trace and divergence zero, so it lies in their gauge.
- Kodama, Theorem 1, p. 2 (all d >= 4 and all Lambda, "regular at and outside the horizon"), and Proposition 1, p. 15.
- Andersson and Araneda, Theorem 1.1, p. 2: the hypotheses are as stated, and the Euclidean Schwarzschild metric is in the class (asymptotically flat, which is a case of ALF there; Hermitian, not Kähler).
- Hui et al., Section 4.3: four dimensions are a special case, and "grows ... if it is regular at the horizon and not pure gauge" is true. Sen, Section 2.4 and Appendix A: three translational zero modes. Besse is cited through [McC, Section 4.1], as stated.

**Question 4 (uniqueness theorems, horizon types, necessary conditions).**
- LeFloch and Rozoy 2010, Theorem 1; BCM, Theorem 1.1 (the same in the arXiv and in the journal version); [McC, Section 5.9]: described correctly.
- Horizon types, l. 36: Definition 2 of arXiv:1711.07024 with sqrt n = sqrt 3; both statements on the Nariai solution; the conclusion from parts 2 and 5 of Theorem 1.2.
- `max_set.py`: a copy gives exactly the content of `max_set.out`. My own program (other method, exact gradient and Hessian): regular n-gons for 3 <= n <= 30 and n = 40, 60, 80, 100, 150, 200, 300, 400, 470, 472: exactly two minimisers of W, on the axis; n = 473, 474, 475, 500, 700, 1000 (here n < sigma): only the centre; solids 4, 8, 6, 1, 1; cuboctahedron and icosidodecahedron (also admissible): the centre. All Hessians are positive definite. (For n = 472 the first program listed 4 points, a tolerance effect; a run with 50 digits gives two.)
- Ambrozio, Theorem C, pp. 5-6: statement and exceptions; the left side is 8 pi - pi n/m + o(1), because the surface gravities are exactly 1 and 1/(4m).
- Borghini and Mazzieri, Theorem 1.4(ii), p. 9: statement; equality for Schwarzschild-de Sitter space; leading order min W <= 5/2 + (3/2) sigma^(-2/3). The mean-value argument is right: the mean of W over the sphere of radius rho about p_a is at most 1/2 + rho^2/2 + 1/(sigma rho) + 2, and rho = sigma^(-1/3) gives the bound. The numbers agree in all examples.

**Question 1, other passages.** All references in "Relation to LeFloch and Rozoy" (l. 513 to 520) to [LR1], [LR2] and [McC], with the relations d^3 = m_+ + m_-, (2R)^3 = 2m and t = s; the quotations of [McC, Remark 5.18, p. 28] in l. 511 and in `novelty.md` l. 49-52; "independent" of [LR1], [LR2]; [McC, (14) and Appendix C]; the passages on Dias et al. in l. 524; the reference list, titles and journal data; `novelty.md` l. 83-96, 131-135, 138-139, 147-151.

**Question 5.** The diff file is the diff of the two versions. Changed lines of `solution.md`: 5, 36, 126, 153, 161, 188, 204, 312, 378, 472, 487-488, 496, 502-528, 646-657. In Sections 1 to 9 only "cf." references, credits and one remark (l. 36) changed. The description in `reviews/README.md` l. 64-69 is right.

**Question 6.** No sentence presents the kernel result as new any more. 31 pages, 26 checks, the version numbers and the numbers in the row of R9 are right. PDF and HTML contain the text of version 14. Besides F3, F6 and F7 I found no contradiction between the files.

## 6. Not checked

- The proofs of the theorems quoted from other papers.
- The PDF pages as images (no renderer here); I used the extracted text and, for p. 381 of MY, also the positions of the characters. The coefficient -1/2 is therefore read from the text layer; the term -2cm^2 Z R^(-6) in (9) confirms it, because it results from this value.
- Whether the comment on MY is already in the first arXiv version of Dias et al. (I read version 2 of 2 August 2023), and whether anyone has published the place of the mistake in MY.
- Sources that are not in `sources/`: Besse; Binnington and Poisson (abstract only, as `novelty.md` says). Statements about when and how something was read.

Programs and outputs: `reviews/scratch_R10/` (`my2015_error.py`, `sds_mass_check.py`, `maxset_check.py`, `maxset_472.py`, `run_maxset/`, `quote_check.py`, `grep_html.py`, `pdfpos.py`). No existing file was changed.
