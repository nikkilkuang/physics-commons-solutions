# Release check R4: changes after review R3, numbers, sources, claims

- **Checker:** an AI agent with a fresh context. This is not a new review of the proof.
- **Date (`date -u`):** Wed Dec 30 2026; files frozen at 09:58:13 UTC, report written at 10:17 UTC, theorem numbers checked against McCormick's PDF at 10:21 UTC.
- **File checked:** `solution/solution.md` (477 lines), sha256
  `ce919959b6fa7e4685fcfb74c17a788582347a76bfd5555e0dd6f3c20258528e`. It is identical to `reviews/solution_v3.md`.
- **Compared with:** `reviews/solution_v2_reviewed.md`, sha256 `2b9709940558b9b9c91e4e7f77fa4c1d7e3394bf42fce0eefd7ec674aedda222`.
- **Other files, sha256 (first 8 digits):** README.md `fccaa8a3`, status.json `09b04c72`, solution/novelty.md `a4dffe64`, plan.md `9ccc173b`.
  All hashes were the same at the end of the check.
- **My scripts and outputs:** `reviews/scratch_R4/`. I changed no other file except this report.

## 1. Verdict

| Task | Verdict |
|---|---|
| 1. Differences v2 -> final | **Passed.** All 7 items of R3 are repaired correctly. No change breaks the proof. Theorem 1.2 is unchanged, and so is every other statement; Lemma 4.5 only has its exponent renamed. |
| 2. Numbers | **Passed for `solution.md`.** Every number in the finite-element part and in the table of Section 11 agrees with the output files. `run_all.sh`: ALL CHECKS PASSED (98 s). `check_document.py`: OK. One number in README.md and status.json is misleading (MAJOR 2). |
| 3. Sources | **Quotations literal, statements about the cited papers accurate**, with one small exception (MINOR 3). **No local paper contains the theorem or contradicts it.** The list of what is taken from McCormick is incomplete (MAJOR 1). |
| 4. Claims | **Scope stated correctly** (existence question answered, classification open). Proved and numerical parts are clearly separated. One statement about the reviews is false (MAJOR 3), and a few sentences are slightly too strong. |

**FATAL 0, MAJOR 3, MINOR 15, TYPO 1.** All three MAJOR items are in the text around the proof. Each can be repaired with one or two sentences.

I use the severity scale of the assignment: MAJOR includes a false or misleading statement, even if the repair is trivial.

## 2. Issues

### MAJOR

**1. `solution/solution.md`, line 449 (also line 447 and Appendix A, lines 464–477): the list of what comes from McCormick is incomplete.**

The text says that "the lift, the operator (3.1), Lemmas 3.1–3.4, the weighted spaces, the blow-up scheme of Section 6 and the use of a pairing with the translation mode come from that paper", and then lists what is "new or different". Line 5 does credit the strategy as a whole to McCormick, but a reader of line 449 will take its first sentence as the complete list and everything else as the author's own. The following parts have a direct counterpart in arXiv:2612.13691, with essentially the same proof in his symmetry class:

| `solution.md` | McCormick (number as in the PDF; line of `main.tex`) |
|---|---|
| Lemma 4.1 | Lemma A.5(b), L1048 |
| Proposition 4.2 | Lemma 5.9, L704, with Lemma A.5(a) |
| Proposition 4.3, except the step for Killing fields | Proposition 4.1, L376 |
| Lemma 4.4 | Proposition 5.10(a), L719 |
| Lemma 4.5 | Lemmas A.6 and A.8, L1061 and L1088, and the end of the proof of Proposition 5.10(b), including the auxiliary exponent 3/4 |
| even part of (4.3) and (4.5) | L395 and L414, same letters A, B, I, J, G |
| even modes in Step 2 of Proposition 4.6 | Lemma 4.4, Propositions 4.5–4.7, L424–L470, and Proposition 5.10(b) |
| **even part of (4.6) and Appendix A** | **Appendix C, L1135ff** |
| (5.5), (5.6), the constant c_* | L752–L770 |
| Lemma 7.1, Proposition 7.2 | Lemma 5.12, L809; Proposition 5.13, L819, including the use of fixed surface gravities for continuity |
| Lemma 8.1 | Lemma 5.14, L836 |
| Proposition 8.2, structure of the proof | Proposition 5.15, L867, and Appendix B: c_* lambda_a = -16 pi gamma_a + O(m^{2/5}) |

The five even-parity equations of Appendix A are identical with his Appendix C, term by term and in the same order (`scratch_R4/compare_modes.py`: identical after normalising the notation). Line 447 describes these equations only as an own computation. An expert who knows the paper will notice this at once.

*What is new remains new:* finite symmetry group, odd modes, no exclusion of Killing fields by symmetry, explicit approximate solution, no Killing field.

*Repair:* extend the first sentence of line 449 by the table above in words, and add to line 447 and Appendix A: "The even-parity equations are those of McCormick's Appendix C; the odd-parity ones are added here." All theorem numbers in the table agree with the text of the PDF (`scratch_R4/pdf/mccormick.txt`), and I compared the passages side by side there. The severity is by the letter of the scale (misleading by omission); the proof is not affected.

**2. `README.md`, lines 45–46, and `status.json`, line 5: "reproduces the balancing formula … (deviation about 0.05, 0.012, 0.003 …)".**

These are deviations from the refined expression -gamma/(A D), which occurs only inside the proof of Proposition 8.2 (column "difference" of `fem/out/table_square_p4.txt`). Neither file says so, and Section 11 does not mention it either. The balancing formula as stated in Proposition 8.2 and shown in the table of Section 11 is s - s^{-2}. Against that the deviations are about twice as large:

| m | from s - s^{-2}: range (mean) | from -gamma/(A D): range (mean) |
|---|---|---|
| 1e-3 | 0.068–0.178 (0.104) | 0.040–0.062 (0.050) |
| 1e-4 | 0.014–0.045 (0.025) | 0.012–0.013 (0.012) |
| 1e-5 | 0.003–0.010 (0.006) | 0.0027–0.0035 (0.003) |

*Repair:* give the first set of numbers, or name the expression that is used.

**3. `README.md`, line 40: "Three reviews by AI agents with a fresh context, who saw only the written text".**

This is true only for R3 (`R3_whole_proof.md`, line 6). R1 says "I read the author's kernel scripts only after finishing the algebra checks" (`R1_linear_theory.md`, line 107). R2 "also reran" six of the author's scripts (`R2_nonlinear_balancing.md`, lines 184–185).

*Repair:* "R1 and R2 worked from the written text with their own checks, and also read or ran some of the author's scripts; R3 saw only the written text."

### MINOR

1. **`README.md` 22–23.** "It covers every finite orbit P of a finite group G in O(3) whose point stabilisers fix only a line" omits the hypothesis |P| >= 3. Two opposite points with G = D_3 satisfy the sentence, but not Theorem 1.2. Add "with at least three points".
2. **`README.md` 42.** The quotation from R3 omits its qualifier "up to the textbook facts the file names". The two typos R3 found are not mentioned.
3. **`README.md` 97.** "That polygons should work was expected in the literature (McCormick's remark; Dias et al.)": Dias et al. speak of central configurations with N > 2 in general, not of polygons.
4. **`solution.md` 447 and `README.md`.** `solution.md` speaks of "internal reviews" without saying that AI agents wrote them, and the reports R1–R3 do not say it either (README 40 and `status.json` 5 do). No file says who wrote the proof. If it was written by an AI agent, say so in README.
5. **`status.json` 3.** `"claim": "full solution"` is too strong if the field is read alone. The headline next to it is correct. Better: "full solution of the named existence question; classification open".
6. **`status.json` 5.** "Computer algebra for the mode equations and all identities" is too broad: Lemma 3.3 and (4.1), for example, are in no script of the author.
7. **`solution.md` 422.** "Relative error of the horizon area 1.7e-4" is the error for the black-hole horizon. For the cosmological horizon the same output gives 3.2e-4 (`fem/out/test_sds_m0.05_p3.txt`).
8. **`solution.md` 422.** The test with the known solution used the full Newton method with five matrices, not the iteration with one operator described just before it.
9. **`solution.md` 422 and `fem/README.txt` 6–8.** Two more departures from the text are not stated in Section 11: the cut-off chi_0 is centred at |x| = 0.7 (stated nowhere outside the code), and the cut-off in Theta is wider (stated only in `fem/README.txt`).
10. **`solution.md` 433.** "It is limited only by how well the elements resolve the translation tensors" is an interpretation, not a result. Write "we attribute this to".
11. **`solution.md` 420.** `sigma_table.py` covers polygons with n = 3, …, 7 only. Say so.
12. **`novelty.md` 3–6 and 14–15.** The stated gap of the search is too small.
    - The arXiv queries cover only submissions from 2026-11-20 on. Older papers were found only through citations and a few INSPIRE title and abstract queries.
    - The four `abstract …` queries of `inspire_citations.py` returned 0 hits, although the abstracts of 2612.13691, 2612.29932, 2611.31019 and 2610.34555, all with INSPIRE records, contain both terms of the first query. So these queries did not work.
    - The third arXiv pass (`arxiv_final.py`, 7 queries, one new and unrelated paper) is not mentioned.
13. **`novelty.md` 47–48.** "Checked numerically for polygons and Platonic solids": there is no script for this in `solution/code`. The identity has a one-line proof, p_a·(p_a - p_b) = |p_a - p_b|^2/2; give that instead.
14. **`plan.md` 16.** "Isom(M,h) is finite, so there is no Killing field" is the inference that note O1 in the same file calls wrong.
15. **`code/run_all.sh` 34.** `grep -v sigma` hides a failure of `sigma_table.py`, and the script returns exit code 0 even if a check fails. I read the output of `sigma_table.py` by eye; it is correct.

### TYPO

1. **`log.md` 9.** McCormick's remark on polygons is Remark 5.18 (PDF and LaTeX), not 4.18.

## 3. Task 1: all differences between v2 and the final text

Word-level comparison (`scratch_R4/worddiff.py`, full list in `scratch_R4/diff_v2_v3.txt`): 31 groups. Lines refer to the final text. "M" and "T" are the MINOR and TYPO items of R3.

| Id | Line | Change | Answers | Judgement |
|---|---|---|---|---|
| D1 | 5 | "self-contained up to the textbook facts, and one computation done by computer algebra, that are listed in Section 12" | M5 | correct |
| D2 | 36 | "after decreasing m_0 if necessary" added | M4 | correct; the Nariai values sqrt 3 and 3 are right |
| D3, D4 | 117 | Hölder estimate "for regular C^{2,alpha} tensors"; L^2 estimate "for u in H^2_G" instead of "for regular tensors" | M2 | correct; this is what closedness of the range needs |
| D5–D8 | 150, 152 | growth exponent beta -> 1-epsilon, beta in (0,1) -> epsilon in (0,1); P_fl xi = O(abs(y)^{-2-epsilon}) | T2 | correct, same statement |
| D9–D11 | 154 | Claim: beta' < 1 -> 1-epsilon' with epsilon' > 0 | T2 | correct, same statement |
| D12–D15 | 156 | the two applications of the Claim rewritten | T2 | correct, see below |
| D16 | 206 | R + beta D <= 1/4 (was 1/2) | M1 | correct; stronger than the referee's proposal R + 2 beta D <= 1/2 |
| D17 | 207 | balls lie in abs(x) <= 1/4; abs(x) <= R + 2 beta D <= 1/2 where rho_a <= 2 beta D | M1 | correct, because beta D <= 1/4 |
| D18–D20 | 254 | Lemma 5.2(c): "the centres have distance at least 1/4 from x"; "in every C^j" for E as well | **not asked by R3** | correct; follows from R <= 1/4 |
| D21, D22 | 280 | inclusions stated for 2B(x) instead of B(x) | M3 | correct |
| D23 | 280 | interior Schauder estimate on B(x) in 2B(x), w comparable with w(x) | M3 | correct |
| D24, D25 | 317–319 | kappa_s -> c_s | T2 | correct; all three places changed, letter not used elsewhere |
| D26, D27 | 406 | wording on run times | – | correct; slowest script about 80 s (`pairing_numeric.py ico`), all together 98 s here |
| D28 | 422–434 | new paragraphs and table on the finite-element test | – | outside the proof; numbers correct, wording see MINOR 7–10 |
| D29 | 444 | new textbook item 4; old item 4 is now 5 | M5 | correct |
| D30 | 447 | remark that the mode equations are a computation done by computer algebra | M5 | correct as mathematics; see MAJOR 1 |
| D31 | 456–458 | pointer to `novelty.md` reworded; new paragraph "What is proved and what is numerical" | T1; second part not asked | correct |

**Points named in the assignment**

- **Lemma 4.5.**
  - First application of the Claim: epsilon' = delta = epsilon in (0,1). Its hypothesis is P_fl xi = O(abs(y)^{-1} abs(y)^{1-epsilon-2}) = O(abs(y)^{-2-epsilon}), which holds.
  - Second application, to eta = O(abs(y)^{-epsilon}): here epsilon' = 1 + epsilon, which is allowed because the Claim needs only epsilon' > 0, and delta = 3/4, since abs(y)^{-3-epsilon} <= abs(y)^{-2-3/4}.
  - The boundary term is rho^{2-3/4-7/4} = rho^{-1/2} -> 0.
  - Step 3 of Proposition 4.6 uses the lemma with 1 - epsilon = 1 + delta in (0,1), that is epsilon = -delta. This fits.
- **R + beta D <= 1/4.**
  - Lemma 5.1(a) uses (5.3), which needs chi_0 = 1, that is abs(x) <= 1/2. This now holds on the whole range abs(z) <= 2 beta D.
  - Lemma 5.2(c) needs the centres away from abs(x) >= 1/2. This now holds with distance 1/4.
  - The condition only makes m_0 smaller. At the largest m allowed by 4 r_1 <= beta D and s = 2, R + beta D is 0.0037 (triangle), 0.0041 (square) and 0.0071 (octahedron), so in these cases the new condition is automatic.
- **Balls 2B(x), radius at most w/8.** Starting from rho_a >= 6 mu one stays above 5.1 mu; from rho_a <= 8 mu one stays below 9.2 mu <= 16 mu <= r_1; from abs(x) >= 5/4 one stays above 1; from abs(x) <= 3/2 one does not reach 2.
- **c_s in Section 7.** Correct. kappa now occurs only as surface gravity.

**Statements.** Lines 28–34 (Theorem 1.2) are identical in both versions. Of the 26 statement blocks two differ: Lemma 4.5 by the renaming, and the block of Theorem 1.2 only by the comment in line 36 after the theorem (D2). All 18 equation tags in the comparison are equal. Of 57 displayed equations two differ: the smallness condition and the formula for F_s (`scratch_R4/statements.py`).

**Not asked by the referee:** D18–D20 and the choice of 1/4 instead of the referee's condition. Both come from the author's own remark in `log.md` (09:49 UTC). Both are correct and only restrict m further.

## 4. Task 2: numbers

| Item | Source | Result |
|---|---|---|
| Table of c_* lambda/(16 pi D), 15 entries, and the row s - s^{-2} | `fem/out/square_*_p4_h1.0.txt` | all rounded correctly |
| "differ by at most 0.0008" | same | 0.000803 |
| "decreases roughly like m^{2/3}" | same | exponents 0.60–0.69 per decade |
| Zeros s = 0.969 and 0.960 | `zero_square_m1e-3_p3.txt`, `zero_octa_m1e-3_p3.txt` | 0.969401, 0.960268 |
| Identity defects 1.7e-4 and 5e-5 | same | 1.737e-4, 5.40e-5 (relative) |
| Uniform estimate, square, nu = -1/2 | `uniform_square_p2_nu-0.5_*.txt` | 4.601, 6.652, 8.205, 9.142, 9.671; 10.149 at 1e-8 |
| Uniform estimate, square, nu = -1/10 | `uniform_square_p2_nu-0.1.txt` | 5.371, 8.445, 11.531, 14.164, 16.295; 19.417 at 1e-8 |
| Uniform estimate, octahedron, nu = -1/2 | `uniform_octa_p2_nu-0.5.txt` | 5.775, 8.092, 9.956, 11.071, 11.691 |
| Cubic elements | `uniform_square_p3_nu-0.1.txt` | 5.415, 11.594 |
| Without lambda | all of these | 98–153 (quadratic), 1271 and 1147 (cubic) |
| Known solution, m = 0.05, 316 cubic elements | `test_sds_m0.05_p3.txt` | -1.7e-4 (black hole), -3.2e-4 (cosmological) |
| `pairing_numeric.py`: 4.0e-3 and 5.2e-5 | `balance/out_*.txt` | icosahedron, s = 0.5 and s = 0.8: agree |
| `outer_error.py`: 10^{-18}, ratios bounded | same | 6e-19; ratios 134–142 |
| Other rows of the table in Section 11 | `out_*.txt` | agree |
| README: 0.05, 0.012, 0.003 | `table_square_p4.txt` | see MAJOR 2 |

- **`run_all.sh`**, run once (8 processes): "ALL CHECKS PASSED", 1 min 38 s. The output is byte-identical to the stored `out_run_all.txt`.
- **`check_document.py`:** "tags 23 … result: OK".
- **`solution.html`** has the same prose and the same 1832 formulas as `solution.md`, and loads nothing from the network.

## 5. Task 3: statements about sources

All local copies that the assignment names exist. "L" is a line of the LaTeX file in `sources/x_<id>/`.

| Statement (file, line) | Found in | Accurate? |
|---|---|---|
| McCormick 2612.13691 treats black holes on a line with O(2)-symmetry (solution 5, README 33, novelty 22) | abstract; L258 | yes |
| Quotation "placing small black holes of equal mass at the vertices of a regular polygon … However, we do not pursue this further here." (novelty 23–26) | L927, last remark of "The balancing formula" | literal |
| Dated 8 Dec 2026 (novelty 22) | `sources_meta.xml` | yes |
| "McCormick's Appendix A uses the same facts for the same operator" (solution 441) | L993: interior Schauder and L^2 estimates of Agmon–Douglis–Nirenberg and Morrey; distributional regularity; "symbol … invertible but not positive definite" | yes |
| Operator (3.1) and Lemmas 3.1–3.4 come from that paper (solution 449) | L280, L286, L302, L326, L350, L997 | yes |
| Brouwer's theorem there, intermediate value theorem here (solution 451) | L930 | yes |
| He uses a Green tensor and a parity argument (solution 453) | L580; L878 | yes |
| He excludes Killing fields of the background by symmetry (solution 452) | L338, L350 | yes |
| What is new or different (solution 451–454, README 34–36) | whole paper | the items are right; the list of what is taken over is incomplete (MAJOR 1) |
| Dias–Gibbons–Santos–Way 2303.07361: equation x_a/l^2 = sum …, "central configurations" (solution 456, novelty 43) | L109–L112 | yes, literal |
| Same: "We could also consider central configurations containing N>2 static black holes in the static patch of de Sitter" (novelty 44) | L216 | literal |
| Same: for N >= 13 minimal energy configurations are not on a regular polyhedron (novelty 45) | L216 | yes |
| Same: numerical, two equal static holes, axisymmetric (solution 456, novelty 41) | L88, L145 | yes |
| For equal masses the equation is R^3 = sigma m (solution 456) | recomputed | yes |
| "Expected in the literature (…; Dias et al.)" for polygons (README 97) | L216 | too specific, MINOR 3 |
| LeFloch–Rozoy 2610.34555: two holes, d^3 = 2m (solution 456, README 74) | L442; general form L1064 | yes; sigma = 1/4 and (2R)^3 = 2m are right |
| LeFloch–Rozoy 2611.31019: two more holes in Schwarzschild–de Sitter, axisymmetric (novelty 29) | abstract L44ff; L105 | yes |
| Tian 2612.29932 lists the known multi-horizon solutions; all are axisymmetric (novelty 34) | `v4.tex` L117–L123 | yes |
| Ozuch 2610.08052: static, axisymmetric, equal surface gravities (novelty 31) | abstract L57; L2207 | yes |
| Li–Sun 2610.10425, Broder–Lafuente 2610.18219, Chu–Stern 2610.29882: torus symmetry (novelty 32) | abstracts | yes |
| Liu–Tan–Yan 2612.46732 and Liu–Tan–Yan–Zhang 2612.45148: identity component of the isometry group is S^1; Kerr with a = ±1/sqrt 3 in the first (novelty 36–38) | 46732: L209, L411, L549; 45148: L220 | yes |
| Li–Sun 2612.45232 and the two papers above say nothing about static metrics, and their circle action is a rotating one (novelty 38–40) | text search: "static", "Wick", "Lorentz" do not occur in the three papers. 45232: L459, the action fixes only the two poles of the Kerr bolt; 46732: L549–L569 | yes. For a static triple the action would fix every point of the bolt |
| Lucietti, Gen. Relativ. Gravit. 58, 79 (2026): "even the classification of static black holes in de Sitter is incomplete", with reference to the numerical binaries (novelty 49–51, README 79) | `doi_10714/page.html`; published 7 July 2026 | literal; yes |
| Huang–Li–Li–Zhu 2612.44998: asymptotically flat, Lambda = 0 (solution 456, novelty 56) | L178ff; L252, L257 | yes |
| Alexakis 2612.32747: all horizons rotating, T not identically 0 on the bifurcation sphere; only a sketch for Lambda != 0 (solution 456, novelty 58) | L409–L411, L540, L556; L4643ff, L4758, L4878 | yes. A static triple has T = 0 there, so the theorem does not apply |
| Dias–Santos–Way 2406.10333: numerical, axisymmetric, rotating (novelty 52) | L54, L126, L128 | yes |
| Katona–Lucietti 2309.04238 (README 78) | abstract; extremal horizons only | yes, no conflict |
| INSPIRE: who cites whom; 16 records; Ozuch has no record (novelty 9–13) | `inspire/citations.tsv`, `citations.log` | yes |
| arXiv: 34 queries in two passes, one replaced after HTTP 429 (novelty 3–6) | scripts, `retry.log`, `log.md` 17 | yes; see MINOR 12 |

**Does a local paper already contain the theorem, or contradict it?** I found none. I searched all local papers for polygon, dihedral, non-axisymmetric and similar terms, and read the 79 titles in the three arXiv result files and the 13 most relevant abstracts. The closest item not listed in `novelty.md` is 2612.05196: three black holes in an external magnetic field, exact Einstein–Maxwell solutions. It is not relevant here. McCormick (L107) mentions Hintz's spacetimes with several black holes and Lambda > 0 and says that they are not static.

## 6. Task 4: claims

- **Scope:** correct in README 3–6 and 93–94, `status.json` 4 and 22–23, and `solution.md` 3 and 460. The quotation from the problem statement in README 3–4 is literal.
- **Proved or numerical:** clear in README 45–47 and 96, `solution.md` 422 and 458, `status.json` 5 and `fem/README.txt`.
- **AI reviews:** clear in README 40 and `status.json` 5, not in `solution.md` 447 or in the reports themselves (MINOR 4). README 43 says that no human expert has read the proof yet.
- **Sentences that are too strong:** MAJOR 2 and 3; MINOR 1, 3, 5, 6, 10 and 12.
- **For the experts:** Lemma 10.1 and its proof were proposed by reviewer R2 (Issue 1, Repair B). Its independent review is therefore R3. I also read the proof again and found no error.

## 7. What I could not check

- The finite-element programs were not run again, as instructed. I read their scripts except `fe3d.py` (mesh and elements), so the numbers are checked against the stored outputs only.
- There was no internet access. The literature searches could not be repeated, and I cannot exclude a paper that they missed.
- I read McCormick's paper in full. The other papers were searched and read only at the relevant places.
- Only McCormick's PDF was compared with the LaTeX source, and only for the theorem numbers and the passages used here. The other PDFs were not opened.
- Statements about the author's own work, such as "read in full" or "titles of all hits were read", cannot be verified.
- The unchanged parts of the proof and the textbook facts were not reviewed again.
