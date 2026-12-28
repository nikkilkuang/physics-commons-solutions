# Review H (final): the changes made after review G

**Verdict: PASSED AFTER MINOR FIXES.** I am a language model, not a human, and I started with a fresh context.

* Work started: Sun Dec 27 09:49:20 UTC 2026. Report finished: Sun Dec 27 10:27:39 UTC 2026.
* Object: the frozen snapshot `/workspace/scratch/stage_H/` (state of 09:48:38 UTC) with `changes_since_G.diff` (19 hunks). Line numbers are those of the files there; `front.md`, `status_line.md` and the part files are in `solution/`.
* My programs and logs: `/workspace/scratch/review_H/`.

**Short answer.** The changed mathematics is right; I found no error and no gap in it. The norms in (5.5) are now defined completely, the inequality holds with exactly this definition, and both programs compute exactly these quantities. `arb/contact_separated.py` starts from the metric of Pomeransky and Sen'kov and proves (S5)(a) as it is stated in Part 0, for the range of t that the theorem uses. The statements that the proof of the Main Theorem quotes fit together. Outside the proofs I found three wrong statements (a journal reference, the last digit of a number, one sentence about what G and F did), eight places that are unclear or leave something out (four of them concern the fairness of the comparison with earlier work), and thirteen cosmetic points. None of them touches the Main Theorem.

Labels H1, H2, … are mine. Labels such as c1, G1, F1 belong to the earlier reports.

---

## 1. Findings

### (A) Errors that break a proof

None.

### (B) Gaps

None.

### (C) Wrong statements outside the proofs (weight: error)

**H1. Journal reference of Katona and Lucietti.** `front.md`, line 123: "arXiv:2206.11782 (Commun. Math. Phys. 405, 34)".
The stored arXiv record (`/workspace/sources/queries/abs_related.xml`) says "Commun.Math.Phys. 399 (2023) 1151-1201", doi 10.1007/s00220-022-04576-7, and the stored INSPIRE record agrees. "405, 34 (2024)" is copied from the source list in `task.md`. Without network I cannot tell whether an item with this number exists (for example a later correction).
*Fix:* "(Commun. Math. Phys. 399 (2023) 1151–1201)", or give the arXiv number only.

**H2. A number rounded in the wrong direction.** `status.json`, line 17 (milestone M2): "loss < .49988 at tolerance .5".
The largest certified ratio is 0.49988041; the program prints "< 0.499881" (`arb/out/exterior.txt`, line 8). So "< .49988" is not true. Part 5 (lines 78 and 230) and `plan.md` have the correct "< 0.49989". It is the same slip as finding 3 of `review_part5_round1.md`. The proof needs only 1/2.
*Fix:* "< .49989".

**H3. What G and F did with the programs.** `README.md`, line 49: "`review_changes_G_round4.md` read these passages and both sets of programs".
G read the second program, `contact_separated.py` and the certificate scripts of `arb/`. About `arb/arbring.py`, `arb/tm.py` and `arb/residual.py` G writes: "I only ran them" (its Section 3). The sentence about F (lines 47–48) gives verdict and counts, but not that F ran the interval programs without checking them line by line. G had asked for this clause (c3). `front.md`, line 52, is correct on both points.
*Fix:* "… read these passages and the second program, and ran both sets of programs"; in the sentence about F add "(the interval programs were run, not checked line by line)".

### (D) Unclear, or something is left out (weight: unclear)

**H4. The list of changes after G is incomplete.** Four places: `front.md`, line 52, from "The fixes are made:" to the end; `status_line.md` ("The corrections after the last review, G, concern conventions, wording, log files and the start of one program from the metric; no further reviewer has read them."); `README.md`, lines 49–50; `status.json`, line 5.
After G also Section G of `front.md` was rewritten, from papers of which only the abstracts had been read before; `README.md` got the section "Relation to the sources named in the task"; and `solution/README.md` is new (`log.md`, entries 09:39:33Z and 09:48:34Z). These statements about other people's work were the largest change that nobody had read, and the reader is not told.
*Fix:* name them. After this review the sentence must be written again anyway. What can be said about my review: H read the changes since G, Section G and the READMEs; checked the changed mathematics with own programs; ran both sets of programs; compared the statements about papers and reviews with the sources; and did not derive the unchanged Parts 1–4 again.

**H5. The findings of G are left out.** `front.md`, line 52: "G found no error and no gap; verdict: *passed after minor fixes*." `README.md`, line 49: "no error and no gap".
G wrote "no error and no gap in the mathematics of the last changes" and listed eight "wrong or untrue statements that do not break a proof" (among them old log files with a false enclosure of t_* and sentences that said more than the review reports), five unclear places and six cosmetic points. For F the text gives such a count, for G it does not.
*Fix:* "G found no error and no gap in the mathematics, eight wrong statements outside the proofs (for example old log files with a false enclosure of t_*), five unclear places and six cosmetic points".

**H6. Only the gaps of review B are named.** `front.md`, line 52: "Review B lists four gaps: …". A reader will think that there were no others. The reports also list
* the first proof of Lemma 3.4: "gap in the written proof" (`review_part34_round1.md`, F1);
* two missing reasons, each counted "as a gap in the text" (`review_B4_round1.md`, M1, for Lemma 0.1; `review_j0_round1.md`, m1);
* in the first version of the Arb program a wrong helper: "As shipped, certificate (C1) is therefore not rigorous" (`review_part5_round1.md`, finding 1), and the "small gap" that the t_* of Part 5 was not shown to be the t_* of (S5) (finding 4);
* the statement that t_* is the *first* such parameter, which was not proved (`review_changes_C_round2.md`, finding 1).

All of them are repaired; I looked at each place. The wrong helper is mentioned in §5.8 only. Review D (finding 2) had already noted that round 1 found gaps.
*Fix:* one sentence that names these points as found and repaired.

**H7. The anti-de Sitter solutions use the same mechanism, and the text does not say so.** `front.md`, line 125 says of the linear result 1001.4527 "The mechanism is the one used here." Line 127 only says: "Black holes with a single Killing field, the generator of the horizon, are known in anti-de Sitter space: …".
Both AdS papers start new solutions at a stationary zero mode and follow them to the nonlinear level: 1505.04793, introduction: "One limit of black resonators corresponds to the onset of the superradiant instability. Black resonators are thus the BHs predicted by [Reall]", and later "At these onsets are zero modes which mark the appearance of a new family of solutions"; 1105.4167 speaks of the "zero-mode" at which the hairy black holes "branch-off the MP-AdS solution". The prior package says it openly ("The mechanism resembles the AdS constructions of …", `/workspace/prior/package/issue.md`, line 29), and so does its review ("They describe the same mechanism in AdS", `/workspace/prior/review.md`, line 99).
*Fix:* add to line 127: "They branch off from more symmetric rotating black holes at a stationary zero mode (the onset of superradiance). This is the mechanism used here; there the nonlinear solutions are found numerically (in 1105.4167 for small black holes also by perturbation theory), and the second paper calls them the black holes predicted by Reall."

**H8. README on helical rings.** `README.md`, lines 15–16: "… construct helical black rings with one spatial U(1) to leading order of the blackfold expansion; back-reaction is discussed there only as an expectation."
It does not say that the authors themselves call this a "constructive proof of the conjecture". Section G quotes the sentence. A reader who opens only the README does not see this earlier claim.
*Fix:* add "(the authors call this a constructive proof of the conjecture)".

**H9. What is new about t_*.** `front.md`, line 126: "New here, as far as we know, are: … and the exact parameter $t_*$ up to which the method works on this curve when only one axial Killing field is kept."
The number t_* and the null orbit are Result A of the prior package. New is Proposition 1.4: the method works for all t < t_* and fails for t ≥ t_*.
*Fix:* "… and the proof that the method works on this curve exactly up to t_* (Proposition 1.4; the number t_* itself is Result A of the prior package)".

**H10. How the search was made.** `front.md`, line 128: "(2026-12-27, INSPIRE-HEP and arXiv; titles and abstracts only)"; `README.md`, line 87, similarly.
The stored answers for the eight papers that cite the conjecture and for the two titles with "black ring" contain titles only (`inspire_cites_reall.json`, `inspire_ring_new.json`), and `log.md`, line 69, lists no abstract of them as read. Abstracts were read only of the two arXiv submissions (2612.14969, 2612.21390). The conclusion "None of them addresses …" is supported by the titles.
*Fix:* "titles; abstracts only of the two arXiv submissions".
(After the snapshot the log reports a wider search. I read the eleven abstracts in `abs_cites.xml`; none describes an asymptotically flat vacuum black hole in D = 5 with one axial Killing field. Sentences that are added to Section G because of that search are not covered by this review.)

**H11. Physics Commons submission #6244.** It appears only in `README.md`, line 110. Section G of the main document does not mention it. `/workspace/prior/review.md`, line 120, says: "It is related prior Commons work and must be cited."
*Fix:* one sentence in the item "Exact, with matter", marked as not opened.

### (E) Cosmetic

* **H12.** `front.md`, line 52: C "confirmed (S5) for all 0 < t < 1 with own programs". C writes: "The contact itself is taken from (i)." Line 41 of the table says so. *Fix:* add "(given the contact from item (i) of §5.8)".
* **H13.** `front.md`, line 54, and `status.json`, line 5: the tests of F and B for j = 0 concern the tensor operator only; Theorem 2.1 also treats covectors. B adds: "For t <= 0.7 the table uses a single resolution." *Fix:* "for tensors", and one clause with B's caveat.
* **H14.** `README.md`, line 40 (null contact), last column: `review_changes_G_round4.md` is missing. G has an own proof with an own interval program.
* **H15.** `front.md`, line 46, `README.md`, line 39, and `status.json`, line 5: the second program was written "from the text, the metric and a list of constants". It also reads two data files. G's c6 asked for one complete sentence everywhere; it is complete in `front.md`, line 52, in §5.8 and in both READMEs of the programs. *Fix:* add "and two data files".
* **H16.** `front.md`, line 124: the survey does not "name the helical rings"; it says "supported by the results in [0912.2352]". `README.md`, line 19: the survey speaks of "5-dimensional black holes", not of the vacuum case. *Fix:* "cite 0912.2352 as support"; "quote the conjecture for D = 5".
* **H17.** `front.md`, line 127: only 1505.04793 is marked as numerical. 1105.4167: "The main goal of this paper is to numerically construct such black holes". *Fix:* mark both (see H7).
* **H18.** `front.md`, line 123: "If the centres are not collinear, the isometry group is $\mathbb R\times U(1)$." §4.3 there treats only Killing fields that commute with the supersymmetric one. The claim of priority of that paper ("To our knowledge, this is the first explicit construction of higher-dimensional black holes with R×U(1) symmetry (that are smooth on and outside the horizon)") is no longer mentioned. The numerical tests are in its Appendix D, which was read but is not cited. *Fix:* three short clauses.
* **H19.** `front.md`, line 29: "item 2 is Proposition 4.1". μ > 0 is part of item 2, but it is not in Proposition 4.1; it is proved in part (a) of the proof of Lemma 4.6 (`part4_geometry.md`, lines 80–81). *Fix:* "Proposition 4.1 and, for μ > 0, part (a) of the proof of Lemma 4.6".
* **H20.** `arb/contact_separated.py`, line 10 ("the function P is a positive multiple of"), and `part5_N4096.md`, line 199 ("a positive function times"): this needs H(x,y) > 0, which is (S1) and is not checked in this program. The program would also accept the metric with H(x,y) and H(y,x) exchanged, because the two enter its checks symmetrically. *Fix:* add "(H(x,y) > 0 by (S1), `verify_seed_positivity.py`)".
* **H21.** `solution/README.md`, line 33: "`certify_4096.py` | runs all of these". It does not run `contact_separated.py`, which stands in the same table; `run_all.py` does. *Fix:* "runs these except `contact_separated.py`".
* **H22.** `front.md`, line 82 (standard facts, not opened): Whitney's theorem on even functions (`part1_B4.md`, line 63) and Gronwall's inequality (`part4_geometry.md`, line 75) are missing. `front.md`, line 126, names Gibbons–Hawking and Kontsevich–Segal without saying that they are known here only through [W]. *Fix:* add both names to the list, and "(through [W], not opened)".
* **H23.** `front.md`, line 122: "If all $n_i$ are non-zero and different from each other, $\sum_an_a\partial_{\phi_a}$ is the only spatial Killing field." The paper assumes n_a ≥ 0 ("without loss of generality"), and this is not said here. For integers of any sign the sentence is false: (n_1,n_2) = (1,−1) is a planar circle. *Fix:* "helices $z_i=R_ie^{in_i\sigma}$, $n_i\ge0$".
* **H24.** `README.md`, line 27: "the only numerical input is the statement (S5)(a)". (S5)(a) is proved, by interval arithmetic; "numerical input" can be read as numerical support. *Fix:* "the only input that is proved by computer arithmetic".

---

## 2. What I checked, and how

"Own" means my own program, typed from the text and from the TeX source of the metric. Task A was finished before I opened any review report.

### Task A. Mathematics of the changed passages

| Item | How | Result |
|---|---|---|
| Part 5, line 73 and (5.5) | by hand | correct with exactly the printed convention: Christoffel symbols ≤ (3/2)D_1; second derivatives 4·½·D_2; 2G² and 2K²; Codazzi 2(K_1+2GK); the trace over four directions gives the factor 2; 1+4+4 positions give 17S²+4B² |
| The same against both programs | own evaluation from the raw metric at 42 random points (also close to the axes, corners, horizon and infinity, and next to the edge of D), random t in [t_*−0.57/4096, t_*]; `A1/own_norms.py`, `A1/compare.py`, log `A1/compare.log` | `arb/exterior.py`: D_1, D_2, K, K_1, S, B, r, K_0², P agree to 2·10⁻¹⁶ (relative). `second_code/`: S, B to 10⁻¹³, \|Riem\|_+, r, K_0² to 2·10⁻²⁰; `literal_c1.py` to 4·10⁻³⁵. The true \|Riem\|_+ is at most 0.11 of the bound at these points. If the derivative index were taken in the coordinates z, the bound would be 22 to 466 times larger, so the sentence was needed and it fixes the right reading |
| (5.6), (5.7): identities in the frame e_a, they do not use the norms D_1, D_2, K_1 | own evaluation at 6 points of D; `A1/check57.py`, `A1/check_sym.py` | (5.7), V^c = 0 and the formula for μ hold to 10⁻⁵⁰; for the coefficients in (5.6) see the next row |
| "sym" in §5.4 | own construction of M, Z_0, C_i at 6 points | the smallest eigenvalues agree with `arb/run_interior.py` to 3·10⁻⁹. sym acts on the amplitudes, as printed. Taken before the change of basis with L it would give −1.21 instead of −0.32, so the clause "acting on the amplitudes" matters |
| List of monotone quantities, Prop. 5.3 | by hand | true and complete. The other quantities in T_i are fixed constants, and a is treated by concavity |
| §5.8, both proofs give the same t_* | by hand | true. The two numbers differ by less than 2·10⁻²⁶, each lies in the range of the other proof, and each proof shows a zero of P_t at its own number and none before it |
| `arb/contact_separated.py`, formulas | G, H, J, F compared term by term with equations (1)–(3) of hep-th/0612005, α, β, γ with §2.1 of 0812.0235; all changes of variables by hand; the program read line by line, twice | correct |
| the same, logic | by hand | (a)–(d) give (S5)(a) for t in [t_*−0.57/4096, t_*]: exactly one zero, at a point of the open rectangle, positive definite Hessian, negative t-derivative, P_t > 0 at all other free points and before t_*. The points with x = ±1 or j = 0 are not free points; j = 1 is included. H(x,y) > 0 comes from (S1), see H20 |
| (5.13), (5.14) | own numerics from the raw metric, `A5/own_sep.py`, `A5/eq514.py` | separation to 6·10⁻⁵⁹, (5.14) to 5·10⁻⁵⁰ |
| deliberately wrong variants | 25 variants in a copy, `A5/variants.py`, log `A5/variants.log` | 22 rejected. Accepted: two enlargements of intervals for which the statement is still true, and the exchange of H(x,y) and H(y,x) (H20). The program refuses to run with `-O` or `PYTHONOPTIMIZE`, and it runs alone in an empty folder |
| Part 1, letter table (α, β); Part 6, last item; §5.8, "A second program" | read, compared with the programs | correct |

Runs in my copies: `run_all.py` in a clean copy without stored files, 23 of 23 passed, 110 s; `certify_4096.py` with 8 processes, 70 s, the same numbers; the second program, all 37 runs as expected (11 certificates in 2 min 49 s, 9 tests, 7 negative controls, 10 further runs). The outputs are equal to the shipped ones up to dates, times, rounding noise of 10⁻³⁶ in one check, and lines about rebuilt files.

### Task B. Statements about the reviews (all reports read completely)

| Place | Result |
|---|---|
| `front.md`, lines 40–50, column "Independent check" | correct; H15 in one row |
| `front.md`, line 52: scope and verdict of A–G and E | correct for A, B, D, E, F. The four gaps of B are closed at the places that are named. C: H12. G: H5 |
| `front.md`, line 52: list of fixes after G | every fix is in the snapshot; the list is incomplete (H4); small remainders of c3 (H3) and c6 (H15) |
| `front.md`, line 54 | all numbers agree with the reports; H13 |
| `front.md`, Sections D–F; §5.8 (credits, "Tests by the reviewer") | correct |
| `status_line.md` | verdicts and counts correct; H4 |
| `README.md` | H3, H4, H5, H14, H15; the rest correct |
| `status.json` | ten reviews, verdicts, 23 programs, 37 = 11+9+7+10 runs: correct; H2, H4, H13, H15 |
| `solution/README.md`, `second_code/README.md` | correct; H21 |

Sentences that say more than a report: H3, H12. Sentences that leave out findings: H5, H6, H13. For the statement "All errors and gaps listed there are repaired" I compared all findings of G and D with the snapshot, and the main findings of round 1, B, C and F; they are repaired, except the remainders named in H2, H3 and H15.

### Task C. Relation to earlier work (named passages read in the TeX sources; quotations also searched by script, `C/quotes.log`)

* All quotations in Section G are in the right paper, with the right section numbers. The quotation from Reall in Section A is exact.
* Helix: true, by hand. A rotation (α,β) of the two planes maps the helix (R_1e^{iσ}, R_2e^{2iσ}) to itself only if β = 2α mod 2π, so only the circle generated by Z does. The shift ψ → ψ+2π/N changes θ by −2π/N and leaves metrics with the characters e^{ijNθ} invariant.
* θ along the generators: true, K(θ) = 2Ω_φ−Ω_ψ = 0.
* The descriptions of 0912.2352 (leading order, stationarity with back-reaction as an expectation, no internal spin, no regular extremal limit), 2206.11782 (what is proved, what is tested numerically, the null stationary Killing field), 1205.6112, 1001.4527, 1105.6347, 0905.1822, 2111.06514 §4.5, 1302.0291 and 2306.09933 (abstract) are correct up to H1, H16, H18 and H23.
* Fairness: the claim of novelty is hedged ("as far as we know") and I know of nothing in these papers that contradicts it. What is missing is in H7, H8, H9 and H11.

### Task D. The chain of the Main Theorem (statements read again as they stand now)

| Used in the proof | What the part files say | Fits |
|---|---|---|
| (H_N) for large N | Prop. 3.1: I = I_N ⊂ (t_0,t_*) with t_0 in [t_*−0.57/4096, t_*), β_0 = 4η | yes |
| (H_N) for N = 4096 | Theorem 5.1: I = [t_*−0.57/N, t_*−0.54/N], β_0 = η = 0.14. Items 1, 2 from Prop. 5.3 with c_M = 0.05; item 3 from (5.12) with d_N(t_2) < 0 < d_N(t_1); (C8): 0.14·0.00125/0.05 = 0.0035 | yes |
| items 1 and 5 | (3.3), Lemma 3.4, Prop. 3.5, (3.4), (1.7), for 0 < \|s\| ≤ s_1, from (H_N) and Theorem 2.1 (valid for all 0 < t < 1) | yes |
| item 2 | Prop. 4.1; μ > 0 is elsewhere | yes, H19 |
| item 3 | Props 4.3 and 4.4: generator T+Ω_tZ, surface gravity 1, S¹×S², analytic near the horizon, domain of outer communications, globally hyperbolic | yes |
| item 4 | Theorem 4.7 and Corollary 4.8 for 0 < \|s\| ≤ s_2, s_2 ≤ s_1 | yes |
| (S5) | only part (a) is used, and both intervals I lie in its range | yes |

I noticed no problem inside a proof on the way.

### Task E. Rules

* The claim ("full solution": existence in D = 5 for N = 4096 and for all large N) is the same in `README.md`, `status.json`, `front.md` and `status_line.md`. That no human expert has read the proof is said in all four.
* What is proved, what is only numerical control and what is quoted is separated clearly (one wording: H24).
* Every arXiv paper that is marked as opened has a folder in `/workspace/sources/`; 2306.09933 is marked "abstract only", Morrey, Maison and #6244 "not opened". Missing marks: H22. Wrong reference: H1.

## 3. What I did not check

* The unchanged mathematics of Parts 1–4 (Theorems 1.3, 1.8, 2.1, 4.7 and so on). I read these parts, but I did not derive them again.
* The certificates line by line: of `arb/` I read `contact_separated.py` completely and `exterior.py` as far as the quantities in (5.5) are concerned; the other programs of `arb/` and `second_code/` I ran, and I compared some of their functions with own values. My own values are floating point, not proofs.
* (S5)(b), Result A and the other claims of the prior package.
* The correctness of FLINT/Arb, python-flint, SymPy and mpmath.
* The papers outside the passages that the task names, and novelty beyond the stored search results (no network).
* Whether agent E really opened no other file; I only have its report.
* The programs of the earlier reviewers; I did not run them again.
* The live folder `/workspace/solution/` and everything written after the snapshot.

## 4. Notes on the rules

* I wrote only into `/workspace/scratch/review_H/` and this file, and I deleted nothing. All runs were made in copies there.
* No run used more than 8 worker processes. While one run with 8 workers was active I used `grep`, `sed` and a few short text scripts beside it. My program `A1/compare.py` is one process, but numpy started threads in it (about 10 cores for 13 s, twice).
* After task A was finished I read two entries of the live `log.md` that are newer than the snapshot (09:50:59Z and 09:54:54Z), because of the literature search. A list of processes showed me the command line of the main run with its task text. I used neither for the mathematics.
