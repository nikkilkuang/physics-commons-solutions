> **Header note (added for the submission).** This is the run's plan, with its checklist, routes and obstruction notes,
> unchanged below the line. It records intermediate states and names one issue number that the run could not open. The
> submitted claim, its sources and how it was checked are stated in `README.md`.

---

# Plan: PC-5396 (started 2026-12-31 06:39 UTC; this file written 2026-12-31 06:48 UTC)

## Exact target
For each of the 1,320 S5-orbits of extreme rays of the five-variable Shannon cone Gamma_5 (117,983 rays) decide
(E) entropic: some nonzero point of the ray is the entropy vector of 5 finite random variables;
(A) almost entropic (aent): the ray lies in the closure of the entropy region.
Each orbit gets a certificate checked in exact arithmetic. Outcomes: entropic / aent-not-entropic / not aent / undecided, kept separate.

## State of the literature (what is NOT new)
- BBS = Boege-Bolt-Studeny arXiv:2402.14053: 1165 of 1319 tight types not aent (self-adhesivity); 138 linear => entropic; 16 left.
- of the 16: 11 not entropic (CI rule I:2), 5 of those "reliably" not aent; Physics Commons #504: the last five (333,419,612,874,1313) not entropic; a comment there: 874 not aent.
- OPEN before this run: aent status of 333, 419, 612, 1313 (874 settled in a comment on #504; the 6 further types left open by BBS follow from the published inequality [4cI], found 2026-12-31 07:52 UTC).

## Checklist (status 2026-12-31 13:22:47 UTC)
1. [DONE] Enumerate extreme rays, 117,983 / 1,320: own double description, Normaliz, BBS catalogue, 672 classes with duality (arXiv:2410.15502).
2. [DONE] Entropic side: explicit subspaces for 139 orbits (route (a), randomized search; GF(2) 124, GF(3) 13, GF(5) 2). Routes (b), (c) not needed.
3. [DONE] One-copy exclusions: 1,165 orbits with exact certificates (search/one_copy.py, cross-check of BBS) and, in the final table, by route (b): 1,155 by Zhang-Yeung, 10 by other listed inequalities.
4. [DONE] The 11 types violating rule (I:2) and 874: route (c): Matus' inequalities E1(2), E2(2) on groupings (contractions turned out to be redundant); second certificates from F, C, J.
5. [DONE] Hard core 333, 419, 612, 1313: route (a) works. F (two iid copies) excludes 333, 419, 612; C (one copy, then two iid copies) excludes 1313 and also 333, 419, 612. All not almost entropic. Second proof (section 5.5) from Corollary G of arXiv:2512.02767, found through the literature review.
6. [DONE] Independent verifier solution/verify.py, self test with negative controls, full rebuild from scratch (solution/reproduce.sh, 2 min 46 s, same result).
7. [DONE] First round of fresh-context reviews (proofs; data and code; literature claims), 2026-12-31 08:17-08:44 UTC. No error in theorem, proofs, data. One false literature statement (W is available for almost entropic vectors: Corollary G of arXiv:2512.02767), novelty claim too strong, wording. All points processed: reviews/response_to_first_round.md.
8. [DONE] Follow-up reviews of the corrected version: (a) text and mathematics (reviews/review_followup_text.md: "No gap found: the claim 'full solution' is justified", 11 small corrections), (b) verifier, code and data (reviews/review_followup_code.md: "No error found", 13 small points). All points processed: reviews/response_to_followup.md.
9. [DONE] Final claim "full solution" in status.json and README (2026-12-31 09:37:31 UTC).
10. [DONE] Last fresh-context check of the changes made after the follow-up reviews (reviews/review_final_changes.md): the claim still stands; seven small points, all corrected (reviews/response_to_followup.md). Added on this occasion: comparison of F, C and J with the 53 auxiliary inequalities of arXiv:1104.3602 and with the 13-variable inequality of issue #10743 (solution/search/compare_published.py).
11. [DONE] Fresh-context check of the corrections made after item 10 (reviews/review_last_corrections.md): "The corrections are right, and the claim 'full solution' is not affected"; five small points, all corrected (reviews/response_to_followup.md). The comparison with the 13-variable inequality of issue #10743 was confirmed by a second exact program of mine (work/ineq13b) and by the reviewer's own program.
No item is open. What a human still has to do: compare the works that could not be opened (solution/solution.md, section 7) and check the proofs before any submission.

## Routes and time boxes
Texts and time boxes are those of the first version of this file (06:48:49 UTC); a later revision had dropped them, and they were put back from the session transcript. Outcomes and times are from log.md. The first version gave no time boxes for steps 3 and 4, and none are added here afterwards. Step 1 was finished when the plan was written; steps 6 to 10 are checks and reviews and had no alternative routes.

| step | route | time box | outcome |
|---|---|---|---|
| 2 linear representations | (a) randomized/local search over GF(2), GF(3) | 1 h | worked, extended to GF(5): all 139 orbits at 06:58:24 |
| | (b) constraint-guided construction: subspaces inside sums and intersections prescribed by the rank function | 1.5 h | not needed |
| | (c) free expansion to a matroid and a representation of it, or a SAT encoding over GF(2) | 2 h | not needed |
| 3 exact certificates for the 1,165 one-copy orbits | (a) exact solve on the support of the HiGHS dual | none given | worked: multipliers rounded to integers, identity then checked in integers (search/one_copy.py, 07:35:54) |
| | (b) known inequalities (Zhang-Yeung, MMRV, DFZ) on groupings | none given | worked, used for the final table (07:09:34): Zhang-Yeung 1,155 orbits, the other 10 by E1 (4: types 442, 671, 729, 916), E2 (1: type 1122) and J (5: types 346, 492, 973, 981, 1000) |
| | (c) exact rational simplex on the reduced LP | none given | not needed |
| 4 the 12 types 277, 373, 421, 590, 874, 879, 910, 918, 940, 1138, 1185, 1198 | (a) k-fold copy LP (k copies of one variable) | none given | works with k=2 if exchangeability of the copies is used (06:58:24); fails without it, see notes below |
| | (b) two-step copy LPs | none given | not needed |
| | (c) known infinite families (Matus, Csirmaz-Csirmaz) on groupings | none given | worked, used for the final table (07:09:34): Matus' inequalities E1(2), E2(2) |
| 5 types 333, 419, 612, 1313 | (a) approximate double Markov: replace the common-information variable W of #504 by k conditionally independent copies | 3 h | worked: LP at 06:53:47, exact certificates at 06:58:24, short form of C chosen at 07:05:54, proofs by hand written and machine-checked at 07:23:38 |
| | (b) brute-force two- and three-step copy LPs with symmetry reduction | 4 h | only used as a control on 1313 (2,040 two-step copies without exchangeability, none excludes it); three-step copies not tried, not needed |
| | (c) construct approximating distributions | 6 h | not needed, and impossible since the four types are not almost entropic |

## Notes on failures / obstructions
* k copies of one variable WITHOUT using exchangeability of the copies (k <= 4): the LP excludes none of the 16 leftover types. What is missing: h(a|U_j) can then not be written as h(U_{j+1})-h(U_j), so the errors do not telescope.
* The coefficient k(k+1)/2 in front of the two error terms of F_k is not derivable with up to 4 copies; k(k+3)/2 is.
* Single-level copies (one variable over any D, k <= 10, with exchangeability) do not exclude 1313, and 2,040 two-step copies without exchangeability do not either. Reason: 1313 needs two nested common-information variables. One copy of x3 over x2x4x5 followed by two iid copies of x1 suffices; one copy at the second level does not (the bound then reads 2 <= 2).
* First version of the nested-copy LP reported everything infeasible: bug (duplicate key in a dict literal dropped a term); found because a control on linear rays was added; fixed.
* No four-variable inequality can exclude 333, 346, 419, 492, 612, 973, 981, 1000, 1313: all their four-variable groupings/contractions satisfy Ingleton. Five-variable inequalities are necessary.
* Issue #1285 (PC-5402): HTTP 404, could not be read.
