> **Header note (added for this submission).** This is the run's plan (checklist, routes, obstruction notes) in its final
> state, unchanged below this note. It describes the state
> of the run on 2026-12-31 at 11:01Z; the edits made for this submission are listed in `EDITS.md`.

# plan.md — PC-014983 (kept current; last rewrite see log.md)

## Exact target
A finite k, a nonempty open set of smooth k-parameter families, each containing a central field v_0 with an isolated
equilibrium O, and a continuous nonconstant m with m(V)=m(V~) whenever the local families (V,v_0,O), (V~,v~_0,O~) are
moderately equivalent (arXiv:1804.04596v3, Def. "def-moderate-local" with Z_i = the equilibria).
KEY POINT: for alpha != 0 only weak equivalence is available; continuity at O localises everything at O.
So the invariant must be forced by topological properties of the nearby fields.

## Current candidate (since Dec 30 13:37 UTC): k = 12, "double eye"
Class: weights (1,2), principal part v*[c,l] of degree 3 with three invariant parabolas y=c_i x^2 and residues l_i>0,
l in Lambda = {l3^2>l1 l2, l1^2>l2 l3} (this implies l2<l1, l2<l3); transversal unfoldings (15-3 = 12 parameters).
Modulus m = | ln( ln(l3^2/(l1 l2)) / ln(l1^2/(l2 l3)) ) |.

## Checklist
1. [done] Class, normal form, openness, m nonconstant                         -> solution.md sec. 1
2. [done] Localisation (all recurrent objects in N <= R0 rho)                  -> Lemma 2
3. [done] Rigid stratum T ("double eye") is one curve alpha_T(d)               -> sec. 2, Prop. 1
   Routes considered: (a) contact functions of the three parabolas + finite case check (used);
   (b) resultant/Bezout count of invariant curves; (c) polynomial case first, then perturbation. Time box 2 h; route (a) worked.
4. [done] T' near T: rigidity and exponents, existence, transversality         -> sec. 3, Prop. 2, 3
   Routes: (a) convexity + Euler-Jacobi for quadratic fields, compactness (used); (b) classification of quadratic fields with
   three saddles; (c) direct Melnikov at the limit. Time box 3 h; (a) worked for rigidity, (c) for transversality.
5. [done] Hidden IKS pair near T' with one winding separatrix each             -> sec. 4, Prop. 4, 5
   Routes: (a) logarithmic levels of Dulac maps + Brouwer (used); (b) successive perturbation of single connections;
   (c) near-Hamiltonian Abelian integrals (only for the old k=16 candidate). Time box 3 h.
6. [done] Relative density of the two sequences of sparkling connections is preserved by h, limits  -> Prop. 6, Lemma 12, sec. 5
   Routes: (a) layer counting along paths (used); (b) closure theorem of GK (arXiv:2003.01269); (c) cluster sets.
7. [done 16:45 UTC] First fresh-context reviews of 1-3, 4, 5-6 (three referees on reviews/v1/solution_v1.md): reviews/R1, R2, R3.
   No FATAL; 7 GAPs, all with repairs, all repaired in the text by 16:52 UTC (v2).
8. [done 16:00 UTC] Exact computer-algebra check of all formulas (solution/code/check_algebra.py, all PASS); numerical support for Lemma 6,
   Prop. 1-3 with terms of higher degree (check_melnikov.py, check_double_eye.py, check_triangles.py) and Prop. 5 (run_hidden_pair.py).
   Added 17:37 UTC: check_graph.py (exact check of all combinatorial data of 3.2, 3.4, 4).
   Added 18:52 UTC: run_sparkling.py (illustration of Prop. 6 in a real polynomial field: parameters of the sparkling connections of w and w'); time box 1 h;
   Added 19:08 UTC: end-to-end test in a genuine local family with terms of higher degree (local_model.py: point of T' at d=0.05, triangles 0.1; then a point of Sigma near it and the winding
   of w, w' with run_sparkling.py); checks the chain T -> T' -> Sigma -> B, B' outside the three-parabola fields; illustration only; time box 1.5 h (until 20:40 UTC). [done 20:59 UTC, 20 min over the box:
   run b with 800 bits; exponents, itineraries and both sequences as predicted; confirmed by an independent program (verify_sparkling.py) and by R11 -> 6.4, item 5]
9. [done, first version 16:15 UTC] Section 6 (list of genericity conditions and how each is verified; numerics; relation to literature), README, figure.
10. [done; claim passed 21:13 UTC, additional checks i.-l. passed] Second round of fresh-context reviews. Claim "full solution" only if every sub-item is passed -> passed, claim upgraded 21:13 UTC.
   a. [done] R4, complete text v2, unanchored: final 17:47 UTC, 0 FATAL, 0 GAP, 9 MINOR, every statement VERIFIED -> M2 reached.
   b. [done] R5, repairs of round 1, completeness of the list of conditions, use of the equivalence (v2): final 17:43 UTC, 0 FATAL, 0 GAP, 9 MINOR.
   c. [done] R6, complete text v3 (frozen 17:27 UTC), focus on quantifiers, uniformity, topology, hidden assumptions, statement against question: final 18:46 UTC, 0 FATAL, 0 GAP,
      16 MINOR, every numbered statement VERIFIED. All 16 points are repaired in v6 (five of them already in v4/v5).
   d. [done] R7, changes v3->v4 (frozen 17:45 UTC): final 18:01 UTC, 0 FATAL, 0 GAP, 7 MINOR; direct proofs of "no elliptic sectors" (1.5) and of (4.1)
      re-derived completely, every row of the table in 6.1 confirmed. The 7 points are worked into v5.
   e. [done] R8, changes v4->v5 (minor points of R4 and R7; Figures 2, 3; v5 frozen 18:12:44 UTC): final 18:33 UTC, 0 FATAL, 0 GAP, 4 MINOR (two in the drawings). Worked into v6.
   f. [done 19:35 UTC: 0 FATAL, 0 GAP, 5 MINOR; Theorem (i)-(iii) correct, proofs complete; question answered affirmatively; all points and readability suggestions worked in by 19:45 UTC] v6 frozen 18:41:04 UTC (reviews/v6/);
      R9 = complete reading of v6 by a new fresh-context referee (own derivation of Prop. 2, 5, 6 first; changes v5->v6; readability list), so that the version that carries the claim has itself been read completely.
   h. [done 21:11 UTC: 0 FATAL, 0 GAP, 7 MINOR (three in the changes, four in item 5 of 6.4), all repaired; all 36 changes CORRECT, Theorem unchanged; final version of item 5 CORRECT] R11 = short fresh-context check of all changes v6->v7 (v7 frozen 19:53:07 UTC, reviews/v7/): clarifications after R9, section 6 after R10; item 5 of 6.4 (illustration of Prop. 6) is handed
      over as reviews/v7/item5.md when the production run is finished (about 20:30 UTC). Time box 1.5 h. If R11 finds a gap: repair, re-check of that passage; the claim is upgraded only afterwards.
   g. [done 19:17 UTC: no wrong number, formula or citation in solution.md; 1 wrong number in the README, 3 statements about programs too strong, 13 MINOR; all worked in 19:20-19:40 UTC] R10 = reproduction of all computations from a clean copy, numbers of section 6 against outputs, programs tested with deliberate errors, citations against saved sources.
   i. [done 21:42 UTC: 0 FATAL, 0 GAP, 22 MINOR, none about a statement or a proof; all repaired 21:45-22:00 UTC -> v9] R12 = final audit of README, status, OVERVIEW, SUMMARY, PDF layout, changes v7->v8, and of the last steps of the proof
      (section 5, 6.2) against the question (brief: reviews/v8/BRIEF_R12_deliverables.md).
   j. [done 22:00 UTC: no gap found; one remark in 6.6 reworded; repeated on v9 after a context reset, 22:06-22:17 UTC: no gap, no error, no change] Own critical re-reading of the complete text from the beginning, every formula re-derived by hand.
   k. [done 22:48 UTC: 0 FATAL, 0 GAP, 8 MINOR (three missing half-sentences in the proof, five points of wording), Theorem (i)-(iii) and every numbered statement correct with complete proofs; all repaired 22:49 UTC -> v10] R13 = complete reading of v9 (frozen 22:01:11 UTC, reviews/v9/) by a new fresh-context referee, method: audit of hypotheses, quantifiers and dependencies of every lemma at every place of use; changes v8->v9, new figures,
      short statements in README/status/SUMMARY (brief: reviews/v9/BRIEF_R13_complete.md). Time box 1.5 h. If it finds a gap: downgrade at once, repair, re-check.
   l. [done 23:04 UTC: 0 FATAL, 0 GAP, 6 MINOR (one phrase in Lemma 2, one sentence on the literature search, four in README/SUMMARY/status), all repaired -> v11] R14 = short fresh-context check of all changes v9->v10 and of the short statements in README/SUMMARY/status (brief: reviews/v10/BRIEF_R14_changes.md). Time box 30 min.
   Answers to all points: reviews/RESPONSE_round1.md, RESPONSE_round2.md; overview: reviews/SUMMARY.md.
   If a step fails: (a) repair and re-review that step; (b) weaken the statement (smaller Lambda, or an extra explicit genericity condition);
   (c) fall back to "construction with one clearly stated remaining hypothesis". Time box 3 h per failed step.
11. [done] Proofreading in typeset form (17:14 UTC), references and spelling (17:53 UTC), GitHub rendering (17:56 UTC), reproduction from a clean copy
   (17:57 UTC), citation check in Semantic Scholar (17:09 UTC; papers citing the definition paper [GI]: 18:31 UTC): done; typeset PDF (18:29 UTC): done; last arXiv check 20:47 UTC: nothing new (once more after the announcement of 31 December, ~01:00 UTC, if the run is still active). README/status/log at the claim: done 21:13 UTC.
   Final build v8 21:13 UTC: all text checks passed; quick programs from a clean copy: 7 of 7 with identical logs.
12. [done except the check R16 in h. (left to the user)]
   a. [done, all 16 confirmed: 15 at 03:00 UTC on 31 December, the last one, eps'_8 of (b), at 10:55 UTC: see e.] second program (verify_sparkling.py) for the 16 values of the table of 6.4, item 5, not checked before (jobs and logs in /tmp/vs2). If a value fails: say so in item 5, find the reason; time box 2 h.
   b. [done 01:12 UTC on 31 December: 330 + 201 titles, nothing new] last arXiv listing of math.DS and math.CA, submissions since 17 December, complete, by title (scripts/arxiv_list_save.py); then adapt the date in 6.5 and in status.json.
   c. [done 23:16 UTC] sentences on literature that no referee could check: compared again with the saved sources; author search repeated for N. Goncharuk and Yu. Kudryashov (it had found only persons of the same name).
   d. [done 03:39 UTC with 26 of the 27 values] final build v11: item 5, date; text checks, PDF check, quick programs from a clean copy, README/SUMMARY/status/log.
   e. [done 10:55 UTC on 31 December: PASS, all 27 values confirmed] eps'_8 of (b) with a faster form of the same check (verify_adaptive.py: working precision adapted to the distances, both sides at the same time; tested before on three known values): -ln eps'_8 = 371.900040, distances +2.654e-168 / -2.654e-168. The old run of verify_sparkling.py had given the same number for the first side (28,429 s) and was stopped during the second side. Program and log added to solution/code; item 5, README and SUMMARY now say "all 27 values"; built, checked, v12 frozen again (10:58 UTC, md5 3b8c39053888bb24e8a5012d2018e2b6).
   f. [done 04:23 UTC: 371 + 221 titles since 17 December, newest of 30 December, nothing on the question] one more arXiv listing (math.DS, math.CA) after the announcement of 30 December had reached the API; sentence in 6.5 and status adapted.
   g. [done 05:23 UTC: 0 FATAL, 0 GAP, 4 MINOR (missing half-sentences), every step CORRECT] R15 = one more complete reading, of the final text v11, adversarial, with own derivation of every load-bearing step and five attacks (brief: reviews/v11/BRIEF_R15_complete.md). It was meant to be done by a different model, but the choice of the model was not applied here: R15 is an instance of the same model as the author and all other referees (see log).
   h. [text done 05:25 UTC, item 5 of 6.4 completed 10:58 UTC; R16 not done] version 12 = v11 + the four half-sentences of R15 (2.2, 3.2, 3.5 (5), 4.3 (2)) + "all 27 values" in 6.4, item 5; frozen in reviews/v12/. The short fresh-context check R16 (brief: reviews/v12/BRIEF_R16_changes.md) was stopped by a safeguard of the AI service before it had written anything; it is not repeated in this run (decision of the user needed: new session or another model). README, SUMMARY and status say that these four additions were checked by the author only and that v11 is the last completely reviewed version.

## Obstruction notes (routes that failed)
- Zero 1-jet, k=4 (quadratic principal part): polynomial link has no loop with a saddle inside => no infinite sparkling
  sequences => no modulus found.
- Triangle of 3 saddles (quadratic): lambda-product is identically 1 in the limit and there is no interior saddle.
- 4 lines (n=3, k=13), conic+2 lines, 2 conics: no two adjacent faces each with an interior gate (checked by hand), except via the
  exterior for 2 conics.
- Lienard/nilpotent (A_mu): the principal part has no moduli.
- 5 lines with two triple points (rigid): the two gates coincide; no pair of polycycles with a common edge.
- k=16 (Hamiltonian principal part, product of three parabolas, J_10): the 13 conditions defining the stratum are dependent
  (2-dimensional kernel = Darboux deformations prod F_i^{l_i}); replaced by the non-Hamiltonian class above, where the
  residues l_i sit already in the principal part.
- Earlier belief "a hidden pair is impossible because limit cycles separate the winding separatrix from the polycycle" was a sign/scale
  mistake: it assumed that the other missed saddles are opened much wider than the gate. With all offsets on the same logarithmic
  level no cycle is forced (Prop. 5).
