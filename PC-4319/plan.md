> **Note added for this submission.** This is the run's plan with its status marks, unchanged except that the container
> path prefix `/workspace/` was removed. Its claim wording is the run's ("full solution" of the target; a location of an
> error in Masood-ul-Alam–Yu on p. 381); the claim of this submission is a partial result, and the remark on that error is
> not part of it (see `README.md` and `EDITS.md`).

# Plan for PC-004319 (non-axisymmetric static vacuum de Sitter black holes)

Written 2026-12-30, first hour. Status marks: [ ] open, [w] written in solution/solution.md but not yet passed by an
independent reviewer, [r] passed one fresh-context review (R1 or R2) but changed since or conditional on another part,
[x] done, [F] failed (reason given). The whole-proof review R3 of the frozen file reviews/solution_v2_reviewed.md passed; all steps S3-S13 count as done.

## 1. Exact target statement

**Theorem (target).** Let P = {p_1,...,p_n} in S^2 in R^3, n >= 3, be an orbit of a finite group G < O(3) such that the
stabiliser G_p of p in P fixes only the line R p (examples: regular n-gon with G = D_n; vertices of a Platonic solid with
its rotation group). Then for every sufficiently small m > 0 there is a triple (M,h,N) with Lambda = 3:
- M compact connected orientable, closed 3-ball minus n open balls, boundary = n+1 spheres;
- N > 0 inside, N = 0 and |dN| = const > 0 on each boundary component (nondegenerate horizons);
- Hess N = N(Ric - 3h), Delta N = -3N, h and N smooth up to the boundary;
- G acts by isometries, permuting the n small horizons transitively;
- h has no Killing field, tangent to the boundary or not (in particular no axial one), and Isom(M,h) is finite.
  (Reworded after review R4: finiteness alone excludes only Killing fields tangent to the boundary, see note O1.)
Scaling gives every Lambda > 0.

## 2. Checklist

- [x] S1 Novelty check (arXiv after 2026-12-02).                                        (M1)
- [x] S2 Leading-order balance condition for symmetric configurations, checked by CAS.  (M1)
- [x] S3 Function spaces for 4D lift g4 = N^2 dtau^2 + h, tau-invariant, tau-even, G-invariant; regularity at horizons. (M2)
- [x] S4 Gauge-fixed operator; zeros solve Einstein; no G-invariant Killing fields of the background.   (M2)
- [x] S5 Kernel on round S^4 (de Sitter): zero.                                          (M2)
- [x] S6 Kernel on flat space minus finitely many points: zero.                          (M2)
- [x] S7 Kernel on Schwarzschild WITHOUT axial symmetry (all l, m, both parities) = 3 translations; G_p-invariant part = 1. (M2)  NOT ROUTINE
- [x] S8 Uniform inverse modulo one obstruction (blow-up argument), index zero.           (M2)
      (S3-S8: review R1, 2026-12-30 09:03 UTC: Proposition 6.1 proved as written; 8 minor wording items repaired. M2 done.)
- [x] S9 Explicit approximate solution and error estimate. (R2: all formulas and bounds correct)
- [x] S10 Projected nonlinear problem (contraction), continuity in the scale parameter s. (R2: correct; continuity was too terse, rewritten)
- [x] S11 Balancing formula c_* lambda(m,s) = 16 pi D (s - s^-2) + O(m^(1/2)), zero by the intermediate value theorem.  NOT ROUTINE
      (R2: every error term rederived, all at least m^(3/2) against m^(4/3); own numerical test agrees)
- [x] S12 Recovery of a smooth static triple with nondegenerate horizons. (R2: correct)
- [x] S13 No Killing field: finite isometry group.                                       NOT ROUTINE
      (R2: finiteness correct; "no Killing field at all" had a gap, see obstruction note O1; repaired by Lemma 10.1; R3: correct)
- [x] S14 Independent numerical check of the balancing formula with the real approximate metric. (done twice: by me and, with other
      code, by R2)
- [x] S14b Numerical test of the full nonlinear projected problem (code/fem), square and octahedron. Not part of the proof.
      (agrees with the balancing formula; mesh failures for small m fixed with structured layers at the holes)
- [x] S15 Fresh-context reviews: R1 linear theory, R2 nonlinear part, R3 whole revised proof (2026-12-30 09:54 UTC: "Theorem 1.2 is
      proved as stated"); all items repaired; final write-up.
- [x] S16 Last fresh-context check of the changes after R3 and of the deliverables (R4, 2026-12-30 10:21 UTC): changes and numbers
      correct; 3 major faults in the text around the proof (incomplete credit to McCormick, one misleading number and one false
      sentence in README), 15 minor; all repaired, frozen as reviews/solution_v4.md. Sections 1-10 and Appendix A differ from the
      reviewed text only by 25 added credits (checked by script).
- [x] S17 Remove the dependence of S7 on computer algebra: derive (4.5), (4.6) and the radial equations by hand (Gauss, Codazzi and
      Riccati equations for the spheres and the hypersurfaces r = const), new Appendix A. Only the gauge-fixed tensors are needed.
      Written 10:57 UTC (v5); every printed formula is also tested by code/kernel/check_printed.py and appendix_steps.py. Also written
      out: the conformal formulas in Lemma 5.2(c) (Appendix B). No step of the proof rests on a script any more.
- [x] S18 Textbook facts: Bochner's formula instead of the spectrum of S^4 (Prop. 4.3); finiteness of the isometry group from the
      Myers-Steenrod theorem written out (Section 10); multiplicities in (4.3) from Frobenius reciprocity (Section 12); references.
- [x] S19 Fresh-context review R5 of the whole final text (reviews/solution_v5.md), because S17 and S18 change the proof. 12:37 UTC: "Theorem
      1.2 and Corollary 1.3 are proved as stated, up to standard textbook facts"; 0 fatal, 0 major, 4 minor, 3 wording; all repaired
      (reviews/solution_v6.md). Also resolved: the control run without lambda (code/fem/onehole_control.py), inconclusive before.

- [x] S20 Fresh-context check R6, narrow: (a) the sentences added after R5 (v5 to v6), above all the one in Lemma 3.4; (b) is the list
      of textbook facts in Section 12 now complete (every external fact used in the text is listed); (c) the new numbers in Section 11.
      Reason: these sentences belong to the proof and nobody but the author has read them.
      13:13 UTC: (a) all true and sufficient; (b) list not complete, one entry too weak, none false; (c) numbers right, reproduced with
      other code. 0 fatal, 0 major, 7 minor, 3 typos; all repaired as proposed (reviews/solution_v7.md).
- [x] S21 Fresh-context review R7 of the complete final text (reviews/solution_v7.md), adversarial. Reason: no reviewer has read the final
      version as a whole (R5 read v5, R6 only the changes; the additions after R6 are unread), and R5 named the estimate for several
      holes and the quoted textbook facts as the points with the least support. The reviewer first tries each statement alone.
      14:51 UTC: "Theorem 1.2 and Corollary 1.3 are proved as stated, up to the facts listed in Section 12 and three elementary standard
      facts that are missing in that list". 0 fatal, 0 major, 1 minor; repaired (reviews/solution_v8.md).
- [x] S22 Control run of the linear estimate for several holes without the parameters lambda_a (Section 11), not conclusive before:
      resolved with elements of order 4 and 5 (growth like 1/m^2). Not part of the proof.
- [x] S23 Check every reference in the final text (all "cf. [McC, ...]", the table of counterparts in Section 12, the statements about
      other papers) against the local copies of the sources. Reason: these credits were added after review R4, and R7 did not check them.
      15:32 UTC: all 25 references and all rows of the table are right; authors, titles and quotations are right. Two statements made
      more exact (inner metric in other coordinates in [McC]; LeFloch-Rozoy also have different masses): reviews/solution_v9.md, final version.
- [x] S25 Fresh-context review R8: the final text (reviews/solution_v9.md) against McCormick's paper. Are the credits right and complete
      (only the author has checked the ones added after R4), and is every deviation from that proof fully justified? Reviews R3, R5 and R7
      saw only the text, so nobody but the author has compared the two proofs step by step.
      16:37 UTC: 0 fatal, 0 major, 7 minor, 2 typos. 27 deviations, all justified; no hidden dependence on [McC]; credits incomplete. All
      findings checked by me in the paper and repaired (reviews/solution_v10.md, final version; PDF now 27 pages, all viewed).
- [x] S26 Literature search in Semantic Scholar (also journals that are not on arXiv; allowed source), because novelty.md names this limit.
      16:33 UTC: 10 queries, 76 records, no other construction, no conflict (solution/novelty.md, item 6).
- [x] S27 Readable version: solution/solution.pdf (26 pages; 27 in version 10, 28 in version 11), generated from solution.md by solution/code/make_pdf.py (pandoc and typst
      from PyPI). Reason: a human reviewer has to read more than 2000 formulas, and the HTML version was never looked at. All pages
      viewed; no word of the text is missing, all formulas converted. 15:49 UTC.
- [x] S28 Credit to LeFloch and Rozoy. Reason: R8 names as unchecked whether papers other than McCormick's contain parts of the argument,
      and Section 12 mentioned only their balance condition. Read 2610.34555 (introduction, reference metric, kernels, flux, main
      theorem) and 2611.31019 (introduction, operator on Schwarzschild, Green tensor, force); state the overlap; correct "new here".
      16:57 UTC: done (reviews/solution_v11.md; PDF 28 pages, all viewed). No statement and no proof changed.
- [x] S29 Is the kernel on Schwarzschild without axial symmetry (Proposition 4.6) really new, as Section 12 said? 17:03 UTC: the facts are known in
      physics (static perturbations of type l >= 2 regular at the horizon grow at infinity, arXiv:2010.00593; three translational zero
      modes, arXiv:1205.0971); only the complete proof is added. (18:10 UTC: this was still too weak. The kernel is a known theorem, see
      S31.) Section 12, README, novelty.md and status.json say so now
      (reviews/solution_v12.md; PDF 28 pages, changed pages viewed). No statement and no proof changed.
- [x] S30 List of references with titles at the end of the text, for readers of the PDF (17:06 UTC, reviews/solution_v13.md, final version).
- [ ] S24 Repeat the literature search after the arXiv announcement of 31 December (about 01:00 UTC), so that the statement on novelty
      is current at the end of the run. First part done at 17:12 UTC on 30 December: complete listing of gr-qc and math.DG since
      25 October 2026 (4015 papers) instead of keyword queries; nothing new; necessary conditions of arXiv:2611.32478 hold for
      our solutions (novelty.md, item 7). Open: the submissions announced on 31 December.
- [x] S31 Independent check of the credits and of all statements on other papers (added in versions 11 to 13, so far read by nobody
      else): review R9, started 17:15 UTC on 30 December, finished 18:09 UTC. Numbers and quotations right; two misleading omissions: (1) a
      published uniqueness claim for Lambda > 0 (Masood-ul-Alam and Yu 2015) contradicts Theorem 1.2; I read it: its proof cannot be right;
      (2) the kernel on Schwarzschild without axial symmetry is a known theorem (arXiv:1906.00860, hep-th/0403239), so it is no longer
      listed as new. Incomplete credits to [LR1], [LR2], [McC], Dias et al. completed. reviews/solution_v14.md, PDF 31 pages. No
      statement and no proof changed.
- [x] S32 Independent check of the sentences that are new in version 14, README and novelty.md (review R10, only these sentences;
      reviews/R10_changed_sentences.md, 18:46 UTC). No finding on the theorem or the proof. One credit was wrong: the refutation of the claim of
      Masood-ul-Alam and Yu is published by Borghini, Chrusciel and Mazzieri too (journal version of arXiv:1909.05941; I had found this
      at the same time). R10 also located the mistake in that paper (one coefficient on p. 381; I derived it again). All findings repaired:
      version 15 (reviews/solution_v15.md), HTML and PDF rebuilt, README, novelty.md, status.json, reviews/README.md updated.

## 3. Routes for the non-routine steps

**S7 (Schwarzschild kernel, no axial symmetry).** Time box 3 h in total.
 a. Mode decomposition for each l and any Y in H_l (radial equations do not depend on the azimuthal number) plus the
    odd-parity sector, which axisymmetric papers discard by reflection. Check all radial equations by CAS.
 b. TT reduction: tr k and div k vanish by maximum principle/integration by parts, then the Lichnerowicz operator on TT
    tensors, with the known spectrum of Euclidean Schwarzschild.
 c. Static 3D formulation: linearised Bunting-Masood-ul-Alam / Robinson-type divergence identity for the decaying kernel.

**S11 (balancing).** Time box 4 h in total.
 a. Pair the equation with the cut-off translation mode; reduce to a flat integral evaluated exactly (distributional identity).
 b. Boundary (flux) form: Green's identity for the linearised Einstein operator on a sphere around one black hole.
 c. Reduced energy: Einstein-Hilbert action of the approximate family as a function of s, lambda = its derivative.

**S13 (finite isometry group).** Time box 2 h in total.
 a. Blow-up at the scale of the configuration: Killing fields converge to a flat Killing field whose flow preserves the
    distances to >= 3 non-collinear points, hence is zero.
 b. Same argument with the action on the set of small horizons: a circle fixes each horizon; rotation axis would contain all centres.
 c. Outer limit: Killing fields converge to rotations of the hemisphere; combine with the action near one horizon.

## 4. Fallback
Precise reduction to the finite-dimensional balance problem with the cokernel computed, rigorous solution of that
problem, and the remaining analytic step stated exactly.

## 5. Obstruction notes
**O1 (found by reviewer R2, 2026-12-30; resolved).** Route: "Isom(M,h) is finite, hence there is no Killing field". This inference
fails on a manifold with boundary: a Killing field of h need not be tangent to the boundary, and then it generates no isometries.
Counterexamples to the inference: the de Sitter hemisphere (6 Killing fields, only 3 tangent to the horizon) and the Nariai solution
(d/dr is transverse to the horizons). What was missing: a proof that Killing fields are tangent to the boundary for our solutions.
Resolution: Lemma 10.1 (if a horizon has Gauss curvature > 3, then K(N) = 0 for every Killing field K). The small horizons have Gauss
curvature about 1/(4 m^2).
