> **Header note (added for the submission).** Supplementary material: notes of the first run on the supplement, an
> earlier text whose Theorems 2 and 3 were not reviewed for this submission and are not part of the claim; its Theorem 2
> overlaps the accepted #16152. Revised versions of its Sections 2 and 3 (its Theorems 2 and 3), which were reviewed for
> this submission, are Sections 2 and 3 of `strict_v2.md`; its name "strictly admissible" is "(S)-admissible" there.
> Unchanged below the line except for one sentence on the reviews (`../EDITS.md`). The review numbers are the numbers at
> the start of the folder names in `trace/subagents/`. Files named here that are not included: `sources/` (search
> results), `drafts/` with `code/build_supplement.sh`, `explore/`, and `reviews/` except `review9_theorem2_changes.md`,
> `review24_theorem6_v2.md` and `scratch9/` (so also `reviews/scratch26/h_identities.py`).

---

# Notes on the supplement: sources, scripts, reviews, limitations

These notes belong to `solution/supplement.md` (earlier text with partial results by other methods). They are not needed for `solution/solution.md`. The numbers of theorems, lemmas and sections are those of the supplement.

## Sources opened (https://arxiv.org/abs/<id>)
- Problem: 1903.03822 (Anderson), 1611.08755 (Anderson-Jauregui).
- Theorems used in proofs: math/0301047 (Shi-Tam, Theorem 3.1); 1004.3088 (Brendle-Marques-Neves, Theorem 5); 1402.0549 and 1407.4834 (De Philippis-Maggi, boundary regularity); 2302.07414 (Dong-Song, Theorem 1.3); 1406.0317 (Grigor'yan-Nadirashvili-Sire, Theorem 1.1, index bound in Theorem 5). For Theorem 9: 0902.3572 (Rosenberg-Souam-Toubiana, curvature estimate), 0801.4345 and 1308.6439 (Meeks-Pérez-Ros, limit leaves, removable singularities), 1103.5551 (White, Theorem 4, Remark 7), 1309.6260 (Bernstein-Tinaglia; also quoted for the estimate of Schoen and Simon), 1005.1723 (Coskunuzer; quoted for the theorem of Meeks and Yau). Statements and hypotheses were checked in the sources; their proofs were not refereed.
- Methods and comparison: 1607.05604 (Buzano-Haslhofer-Hershkovits, gluing of tubes with `H > 0`; used only in a remark), 2405.03993 (Wu), 2401.08028 (Chodosh-Edelen-Li), 1710.08067 (Li), math-ph/0212025 and gr-qc/0504081 (Miao), 1806.08348 (Jauregui), 1805.09792 (McCormick), 1104.2258 (McFeron-Székelyhidi), math/0304259 (Bartnik, survey 2002), 2401.05128 (McCormick, survey); for Theorem 9 also math/0509647 (Colding-Minicozzi), math/0208100 (Colding-De Lellis), 2612.16193 (Qiu-Yin).
- Novelty search: 2609.28101 (An-Huang), 2308.01202 (Anderson), 2602.12383, 2007.05452, 1907.02039; result lists in `sources/search_*.txt` (for Theorem 4: `search_theorem4.txt`), for Theorem 9 in `sources/search_emb/` and `sources/review27c/`.
- Standard facts used without opening a source: Sobolev, isoperimetric and elliptic theory, Reshetnyak lower semicontinuity, regularity of area minimisers in dimension 3, Stein's extension theorem, Allard's compactness theorem and the monotonicity formula for varifolds, the criterion of Fischer-Colbrie and Schoen for stability, Omori's maximum principle. Not opened, but quoted from the papers named above: the theorems of Meeks-Yau and Schoen-Simon, and results of Colding-Minicozzi on minimal discs.

## Scripts (Python 3.12, numpy, scipy, sympy, mpmath, numba)

None of the numerical checks replaces a step of a proof, except the interval arithmetic in `closing_curve_enclosure.py`, which proves the inequalities for the closing curve in 3.4.

**All checks at once:** `bash code/run_all_checks.sh [OUTDIR] [JOBS]` runs all rows below except the last but one, and the checks of `solution.md` listed in README.md (independent parts at the same time, by default 12 jobs with one thread each; less than two minutes) and prints a table with the number of PASS and FAIL lines of each part.

| command | time | checks |
|---|---|---|
| `python3 code/check_collar_formula.py [trial]` | 55 s, or 25 s for each of the trials `0`, `1`, `2` | curvature formula (2.2) of the collar, exact: three differences 0 |
| `python3 code/collar_local_test.py` | 2 s | collar curvature by independent jets |
| `python3 code/collar_global_test.py [t]` | 30 s | exact boundary data (errors `< 1e-14`), limit (2.4) |
| `python3 code/collar_rigid_test.py` | 2 s | collar for deformations with a rigid part |
| `python3 code/collar_global_rigid_test.py [t]` | 20 s each | the same on the whole sphere, `t = 1e-2, 2.5e-3, 6e-4` |
| `python3 code/collar_kappa_test.py` | 1 s | case (A): collar with moving shift, tensor near the cavity wall |
| `python3 code/sealed_cavity_example.py` | 10 s | example of a sealed cavity with `H > 0` on its walls (exact arithmetic; the last check, for one value of the thickness, is numerical) |
| `python3 code/capillary_second_variation.py` | 6 s | formulas (3.5), (3.6) against finite differences |
| `python3 code/neck_geometry.py`, `python3 code/neck_profile.py` | 2 s | neck profile, closing surface, constants of 3.4 (floating point) |
| `python3 code/closing_curve_enclosure.py` | 10 s | Section 3.4: rigorous enclosure (interval arithmetic) of the closing curve and of all inequalities used for it |
| `python3 code/negative_H_check.py` | 5 s | Section 4: curvature formulas (exact), an explicit neck, examples for the closing, the barrier and Lemma 4.4. (The script uses the numbers of `solution.md`: Lemmas 2.1, 2.3, 2.4, 3.1, 3.2 there are Lemmas 4.1, 4.3, 4.4, 4.5, 4.6 here.) |
| `python3 code/tube_pocket_check.py` | 45 s, or 35 s if the parts `1`, `1b`, `23`, `4`, `5`, `6` are run at the same time | Theorem 6: curvature of the doubled tube, Lemmas 4.9 and 4.10 (exact), the edge profile, the example with `H > 0` |
| `python3 code/two_ends_check.py` | 35 s | Theorem 6 (b), Section 4.11: slow tubes (Lemma 4.12), the wall of the tube of a round end and formula (4.9), formula (4.10j), the function `f_1` near the gate, the tube of an arm and `f_5`, comparisons (1)-(3), (7). The parts A-E can be run at the same time: `python3 code/two_ends_check.py A`, … |
| `python3 code/neck_check.py` | 2 min, or 20 s if the parts are run at the same time | Theorem 8, Section 4.14: identities for the walls and the leaves (sympy; two of them only at sample points, proved in general in `reviews/scratch26/h_identities.py`), the exit (mean curvature of the wall, leaves, comparisons), Lemma 4.22 on the walls of the exit, the chimney for three lengths. Parts: `A`, `B1`-`B4`, `L`, `C`, `D`, `D4`-`D6`: `python3 code/neck_check.py A`, … |
| `python3 code/handle_check.py` | 13 s | Theorem 6 (c): exact identities for the wall (4.10l) at an elliptic cap, the wall with smoothing in examples, the constant `a_-` of the example |
| `python3 code/bar_pocket_check.py`, `python3 code/curved_handle_check.py` | 6 s, 19 s | earlier versions of Theorem 6 (b) (bars; handles whose cross-sections are nested); not needed for the present text |
| `python3 code/small_overlap_check.py` | 12 s | Theorem 7: Hessian formulas (4.28)-(4.30); equation (4.13), the traces in Lemma 4.14(c) and Lemma 4.19 for the actual collar; Lemma 4.16 on a grid; the smoothing estimate (4.19) in an example (floating point) |
| `python3 code/small_overlap_mu_check.py` | 3 s | Theorem 7: bounds (a), (b), (c), (e) of Lemma 4.14, for the collar of 4.13 (sealed cavities); written by reviewer 20 |
| `python3 code/check_theorem9.py` | 3 s | Theorem 9, Lemma 4.24: conformal formulas for Ricci, scalar and mean curvature (sympy, exact for metrics `dz²+A(x,z)²dx²+B(x,z)²dy²` and functions `v(x,z)`, and at a sample point for a rotationally symmetric metric and general `v`); the profile; a model pocket with constant `H` (`R > 0`, mean convex outer boundary, zeros of `h`); instability of the critical slice in the pocket and of radial solutions of the limit equation |
| `bash code/build_supplement.sh` | 1 s | rebuilds the supplement from its parts in `drafts/` |
| `python3 code/check_references.py solution/supplement.md` | 1 s | cross-references in supplement.md: paths, citation keys, numbers of lemmas, equations and sections. It also lists tokens of the form `n.m` that are not headings; these are numbers in cited papers (such as `3.8`) or decimal numbers (such as `3.06`) |

The test scripts print PASS lines (or differences 0) and no FAIL.

## Checks
All parts were read in fresh-context reviews by other instances of the same AI model (their sessions are in `trace/subagents/`, two of the reports also in `reviews/`); none found a gap that is still open. Each asked for minor corrections, and all were made (log.md).
- Theorem 1: reviews 1, 3. Theorem 2: 2 (first version), 6, 9 (case (B)), 7, 9, 10, 12 (case (A); 12 for its present, weaker hypothesis). Theorem 3: 4. Theorem 4: 8, 10. Theorem 5: 11 (first version, stable spheres only), 13. Theorem 6: 14 (first version, round tubes only), 15 (case (a), and (b) for two round bars), 16 (case (b) for straight handles), 23 (an intermediate version of case (b)), 24 (cases (b) and (c) as they are now: Section 4.11 and the changed passages). Theorem 7: 19 (Section 4.12), 20 (Section 4.13). Theorem 8: 25a (Lemma 4.21 and case (a)), 25b (Lemmas 4.22, 4.23 and case (b)). Theorem 9: 27a (the pocket and Lemma 4.24), 27b (Lemmas 4.25-4.27 and the end of the proof), both: correct after minor corrections, no gap that breaks the proof; 27c (the quoted theorems and novelty, not the proof): the quotations are right in substance, four points had to be changed; **28a (the complete proof after these corrections): correct after minor corrections, no error that breaks the proof; one small gap (the curvature estimate (K1) for closed surfaces of very small diameter) has been closed with the argument given in the review.**
- **Complete readings:** 5 (an earlier text); **17 and 18 (Sections 0-2 and Sections 3-5, at a time when Theorems 7, 8 and 9 were not yet in the text); 21 (the complete proof of Theorem 7, by a reviewer who had not seen reviews 19 and 20). No major issue; every step could be followed.**
- **22 (before Theorem 8): the claims in Section 0, in the README of that time and in status.json against the proofs, the passages changed after reviews 17-20, the comparison with the sources, and the scripts.** Result: "partial result" is the right claim; seven sentences were too strong or incomplete and have been corrected.
- **26: consistency after the insertion of Theorem 8 (Sections 0, 4.7-4.11, 4.14 and 5, README, status.json), and a second complete reading of case (a) of Theorem 8.** Result: consistent after minor corrections; no mathematical error found. The most important point: the short definition of a *bar* in Section 0 and in the README did not say that the curved surface of the bar lies on the boundary of the body; the definition used in the proof was right. All points are corrected.
- **28b: consistency after the insertion of Theorem 9 (Sections 0, 4 and 5, README, status.json, citations, scripts).** Result: consistent after minor corrections; no mathematical contradiction; "partial result" is the right claim (at that time, for that text). The most important points: a sentence in the README could be read as if the statement were proved for every `F`; the description of the embedded variant in the literature was inaccurate; one wrong theorem number; a proof was attributed to White that he quotes from Colding and Minicozzi. All points are corrected.

## Limitations
- `ε_0` in Theorem 3 and `ϵ_∘` in Theorem 7 are not explicit. In Theorem 3 `H = -1/ε < 0` on the wall of the tunnel; it says nothing about data with `H > 0`.
- Theorems 4-9 use the freedom in the no-horizon condition that is described at the top (single spheres, free topology).
- The constant `Λ_*` in Theorem 8(b) is not explicit (the proof gives a number larger than `4000`). A bar has to be exactly straight and round; small perturbations of bars are not treated.
- The exteriors built for Theorem 2 contain no closed minimal surface that encloses the boundary, which is the condition in the target. They are not claimed to be free of other closed minimal surfaces.
- `explore/` contains numerical searches and working notes on ideas that are not proved; nothing there is part of a proof.
