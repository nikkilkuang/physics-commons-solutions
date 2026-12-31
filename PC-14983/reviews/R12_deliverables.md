# Referee R12: final audit of the deliverables (version 8)

Reviewer: an AI agent started with a fresh context, no part in the text or the programs; this is not a report by a human expert. Date: 30 December 2026, start 21:13:41 UTC, end see last line.
Instructions: `v8/BRIEF_R12_deliverables.md`. plan.md, log.md and notes/ were not read.

**State examined** (sha256, first 16 digits): README.md `d15b0a4fb5d42fb1`, status.json `46539e7394b9ce3c`, solution/OVERVIEW.md `bcfd1c876f2f7d4a`, reviews/SUMMARY.md `3ab389c8070e3ac4`,
reviews/RESPONSE_round2.md `f0c218f1cb756324`, solution/solution.pdf `8808001dfb543017`, solution/solution.md `0762fb5006326167`, reviews/v8/solution_v8.md `fe3743d2dc0db999`.
"l. N" is the line N of these files; for the solution, of `v8/solution_v8.md`. None of these files changed before the first complete form of this report (21:40 UTC); one log did, see M6.
At 21:41:10 UTC status.json got a new date and an entry on this audit under "open_issues" (headline and "verified" are the same as before). Changes made after 21:42 UTC are not checked here.

## 1. Result in numbers

| severity | number |
|---|---|
| FATAL | 0 |
| GAP | 0 |
| MINOR | 22 (M1-M12 README, status.json, SUMMARY, RESPONSE; M13-M15 OVERVIEW; M16, M17 section 6 and references; L1-L5 layout) |

- No issue concerns the Theorem, a lemma, a proposition or a proof. The headline in README agrees with the Theorem and does not say more. The one in status.json leaves out that the residues are positive and in which sense the set is open (M4).
- The Theorem answers the question of task.md, with the equivalence meant there. In the last steps (section 5, 6.2) I found no gap.
- All numbers of the new item 5 of 6.4 agree with the logs and data. The diff v7 -> v8 is complete.
- The PDF has no overlapping, cut or missing text and no broken reference.
- README, status.json and SUMMARY say openly that author and referees are AI agents, that no human expert has read the proof, that the numerics are not part of the proof, and what was not accessible in the literature.
- Most of the MINOR points are sentences in the accompanying files that say a little more than what happened. I would repair M1-M5 before a submission, because they are about what has been checked.

## 2. Issues

### Accompanying files

**M1. README l. 6; status.json, "verified"; SUMMARY, R10: "The computations were reproduced from a clean copy by R10", "Reproduction of all computations from a clean copy".**
R10 examined the state of 18:37 UTC, a text between v5 and v6 (`repro/solution/`). `local_model.py`, `run_sparkling.py`, `verify_sparkling.py` and item 5 of 6.4 did not exist then, and ten of the fourteen programs that
existed in `solution/code/` were changed afterwards (comparison with the copy of R10; R10 writes itself "revised files are NOT CHECKED"). The longest computation of the text (run_sparkling.py) has not been rerun by any referee.
*Repair:* "The computations of the state of 18:37 UTC were reproduced from a clean copy by R10. The final programs were rerun in a copy by R12, except the long ones (the iteration in run_hidden_pair.py, run_sparkling.py, all but one run of
verify_sparkling.py). Item 5 of 6.4, added later, was checked by R11 with own programs."

**M2. README, "Proved, numerically supported, open", second bullet: "Numerical illustration only, not used in the proof: the double eye ... (Propositions 1-3), ... (Proposition 5), ... (Proposition 6), the estimates for correspondence maps (4.1)".**
Under this heading it reads as if these statements were only illustrated, and as if (4.1) were not used. All of them are proved, and (4.1) is used in Propositions 5 and 6.
*Repair:* "**Proved, and in addition tested numerically in examples (the tests are not used in the proof):** Propositions 1-3 (double eye, small triangles, with terms of higher degree), 5, 6 and the estimates (4.1)."

**M3. SUMMARY l. 3: "No referee found a false statement among the lemmas, propositions and the Theorem"; README l. 4: "none of whom found an error"; the same in RESPONSE_round1 l. 3.**
Literally not true. R9, MINOR 3, has the title "Lemma 2 ...: false for alpha=0 at the point O" (v6). R2, issue 3, "Sign error": the limit stated in Lemma 11 of v1 had the wrong sign in the middle component. Both are harmless and repaired.
*Repair:* "No referee found an error that affects the proof. Two statements were literally wrong in a trivial point and were corrected: Lemma 11 of v1 (a sign, R2) and Lemma 2 of v6 (the point O had to be excluded for alpha=0, R9)."

**M4. status.json, "headline".** (a) The condition l_i>0 is missing. For l=(3,-1,4) both displayed inequalities hold, but the logarithms do not exist. (b) "form a nonempty open set" stands without the sense in which it is meant.
Under a general perturbation a family loses this degeneracy at alpha=0; what is proved is part (i) of the Theorem, with a moving base point. README says this correctly.
*Repair:* "... with positive residues l1,l2,l3 (...), form a nonempty open set (every C^6-close family has exactly one such point nearby) on which ...".

**M5. SUMMARY, R11: "It then checked the final version of item 5 (21:11 UTC): CORRECT"; the same in the title of the section R11 of RESPONSE_round2.** The version checked by R11 (`v7/item5.md`, 21:09 UTC) does not contain "eps_5" in the list of the values confirmed by the second program.
This was inserted afterwards (word comparison with v8; it is the only difference in the item). It is right: `verify_sparkling.log` has the run "a w 5 540 3", PASS, -ln eps = 268.731186.
*Repair:* add "afterwards only eps_5 was added to the list of confirmed values (checked by R12 against the log)".

**M6. `solution/code/verify_sparkling.log` was changed at 21:32:24 UTC, during this review.** Two runs for (b) were added (w, n=2: 83.382018; w', n=2: 61.490132; both PASS, both agree with the table). The text names only eps_1, eps'_1 of (b), so text and log no longer list the same runs.
In two old blocks the command line was changed from "300 3" to "300 4" (number of processes) while the output, including all times, is the same. The head of the file says "each block: command, output"; so one of the two versions does not show the command that was run.
*Repair:* name eps_2, eps'_2 of (b) in the text (or take the runs out), and write the command lines that were really used.

**M7. RESPONSE_round2, R10: "36 single deliberate errors, 29 noticed".** R10 made 37 (29 noticed, 8 not; the table there adds up to this). *Repair:* 37.

**M8. SUMMARY l. 3: each referee "saw only the written files named in its brief (`v1/`, `v2/BRIEF_*`, `v3/BRIEF_*`)"; README: "their briefs".** `v1/` contains no brief, so the instructions of R1-R3 cannot be inspected. The briefs in `v4/`-`v8/` and `repro/` are not listed.
R11 names two things it read outside its brief (`/tmp/vs/*.log`, one line of solution.md).
*Repair:* complete the list, add the instructions of R1-R3 or say that they were not kept, and mention the exception of R11.

**M9. SUMMARY: "v6 = final text up to wording" (R9), "three entries in the index of notation" (R11); status.json: "Text v7 differs from v6 only by the clarifications asked for there and by section 6 (numerical illustration)".**
Since v6 there are also added reasons (3.2, (F2)), a table and a rearranged proof in Lemma 4, worked examples in Proposition 5, renamed letters, the proof of (E3) moved to 6.2 and rewritten there, and item 5. Section 6 is not only a numerical illustration. The index got one entry (for w, w_2, w', w'_2), not three.
*Repair:* "v6; the later changes are clarifications, added reasons and examples, the proof of (E3) moved to 6.2, and item 5 of 6.4; they were checked by R11"; "one entry".

**M10. SUMMARY, table, column R5, first, second and fourth row: check mark.** The report R5 contains no verdict and no derivation for Theorem (i), Lemma 2 and Lemma 5 (they occur only in its list of conditions, 5.1 and 5.2). For Theorem (ii), Lemma 1, Lemma 3 (repairs) and Lemma 6 the mark is right.
*Repair:* in this column "Theorem (ii), Lemma 1", "Lemma 3 (repairs)", "Lemma 6". (All other entries of the table agree with the reports.)

**M11. SUMMARY and RESPONSE_round2: "R5 (final report 17:28 UTC)", "R6 (... final 18:37 UTC)".** The report R5 uses the logs e7.log (17:37) and e6.log (17:40), and the file is of 17:42:55. The programs of R6 ran until 18:45, and its file is of 18:46:08. The other times agree with the files within four minutes.
*Repair:* 17:43 and 18:46, or no times.

**M12. README, "Files": build_typst.py "compares the finished PDF with the source".** It compares a second setting without contents, page numbers and hyphenation (comment in the program; R10 had already written this). *Repair:* say so.
(The delivered PDF is right: I compared it directly, see section 3, point 1.)

### OVERVIEW.md

**M13. "The difficulty": "Continuity of H_alpha is available only at alpha=0, at the equilibrium."** The definition (item 5) also gives joint continuity at alpha=0 on the separatrices of v_0 and on the boundary of the set where separatrices and cycles accumulate. The equilibrium is what the proof uses.
*Repair:* "Joint continuity of **H** is available only at alpha=0, and the proof uses it only at the equilibrium."

**M14. Key formula 3: "So the return map is contracting on the whole gate".** What is proved is R(t)<t on (0,t_max), not that distances between orbits shrink; "gate" is not defined.
*Repair:* "So R(t)<t for all orbits that pass between E and I; they all wind onto gamma, and the separatrix w of the hidden saddle I is one of them."

**M15. Key formula 4: "w' hits at eps'_n".** w' is not defined on this page, and after "w hits the incoming separatrix of S_1" the reader supplies the wrong separatrix.
*Repair:* "and the incoming separatrix w' of I' (which winds onto gamma' in negative time) meets the outgoing separatrix of S_2 at eps'_n".

### Section 6 and references

**M16. Section 6.4, item 4 (l. 600-606; PDF p. 29): "on I'->I it has to exceed eta for w to stay in the gate", column "gate eta/l_2".** Two different bounds, equal only because l_2=1 in the three rows. "Gate" is not used or defined anywhere else in the text.
*Repair:* "w passes between E and I, as it must, iff this number is larger than eta/l_2 (here l_2=1; condition eta_b>eta in the proof of Proposition 5)"; column "bound eta/l_2".

**M17. Sections 0, 4, 6.2, References (l. 8, 385, 572, 637): [GI, Def. "def-moderate-local"], [IKS, Lemma "lem:corr-map"].** These are labels in the TeX sources; a reader of the PDF or of the journal cannot find them.
*Repair:* [GI, Definition 2.11, items 2-5] (v3) and [IKS, Lemma 5] (arXiv v2). I counted the numbers in the saved TeX sources and then found them in the PDF files of these arXiv versions (saved at 21:41 UTC in `sources/gi2018_pdf`, `sources/iks2018_pdf`).

### Layout of solution.pdf

**L1. p. 8/9.** p. 8 ends with "As x' has the sign of G_p(rho_j), i.e. +,-,+ for j=1,2,3 (same at q):"; then comes Figure 2 with its caption, and only then formula (2.8), which looks like a part of the caption. *Repair:* place the figure after the paragraph "Position with respect to Pi_i".

**L2. p. 20/21.** Figure 3 cuts the formula "m' = | M'" (p. 20 ends with "m' =", the text goes on below the figure). *Repair:* keep the formula together or move the figure by one paragraph.

**L3. Figures 1-3 (p. 2, 9, 21).** The letters are too small on paper: 3.5-4.6 pt in Figure 1, 4.3-5.8 pt in Figure 2, 4.8-6.7 pt in Figure 3 (text 10.5 pt). Readable only by zooming. *Repair:* font sizes x 1.7, or figures of half the width in inches.

**L4. Labels.** Figure 1 (c): the caption speaks of the distances of E, E_2, E_3, but E_1-E_4 are not marked in the drawing. Figure 3: "w with the superscript 2" (second arc of w) stands next to w_2 (the other separatrix); the difference is explained only in the 4.8 pt legend.
*Repair:* mark E_1-E_4; call the arcs "w, 1st arc", "w, 2nd arc", or explain them in the caption.

**L5. p. 26/27 and 28-30.** The second table of 6.1 goes on on p. 27 without its header. In 6.4 the text after the tables of items 3-5 loses the indentation of its item, so that it is not clear to which item it belongs. *Repair:* repeat the header; keep the indentation.

(Not counted: line breaks after relation signs and inside short brackets, as TeX does it too; the end mark without a space in full lines on p. 5, 14, 18.)

## 3. What was checked

### Point 1: README, status.json, OVERVIEW, SUMMARY (and RESPONSE_round2)

- *Reports.* R1-R11 read completely. All numbers of FATAL/GAP/MINOR in README, status.json, SUMMARY and RESPONSE_round2 agree with the reports; one other number is wrong (M7). Table of SUMMARY compared with the verdicts of R1-R6 and R9: right except M10. The seven points of R11 are repaired in v8 and in the programs.
- *Versions.* v8 = concatenation of solution/part*.md; figures in v8 = figures in solution/figures. My own word comparison v6 -> v7 gives 127 changed blocks, all contained in `v7/diff_v6_v7.txt`.
- *Files and commands.* All files named in README, status.json, OVERVIEW, SUMMARY and both RESPONSE files exist. All imported packages are named in README.
- *Programs rerun in a copy.* The seven quick checks, `run_quick.sh`, `check_double_eye.py` (52 s), `check_triangles.py` for d=0.1, 0.05, 0.02 and for d=0.05 with the residues (1.5,1,1.7): outputs identical to the stored ones. `local_model.py`: json identical. `run_sparkling.py table` prints the table of item 5.
  `make_figures.py`, `make_figures2.py`: PNG identical. `build.py`: identical; `build_typst.py`: check passed, text of the PDF identical on all 31 pages. `verify_sparkling.py a sigma 0 160 4`: PASS (15 s).
  `run_hidden_pair.py`: the stored coefficients of the three rows were evaluated again without the iteration: residuals 10^-45.85, 10^-44.01, 10^-44.37, all distances as in the table.
- *PDF against source, directly.* Contents and page numbers removed: every letter, digit and Greek letter occurs equally often in the delivered PDF and in solution.md, and all 346 decimal numbers come in the same order.
- *Proved against numerical.* No condition of the proof is taken from a computation. No numerical result is called proved. The opposite happens once (M2).
- *Literature.* Quotations in 6.5, the place of the question (last problem of [IKS]), the item numbers 2, 3, 4, 5 of the definition in [GI], the abstract and the data of [I] (vol. 30, no. 4, 618-627), and the counts 19, 12, 0 agree with the saved sources.

### Point 2: diff v7 -> v8, item 5 of 6.4

- My own comparison gives exactly the three changes of `diff_v7_v8.txt`: index of notation; example in reversed time in Proposition 5 (4); item 5. The first two are right. The levels in the example were recomputed from the rules (a)-(c).
- Item 5: all 27 values, 19 ratios, 4 limits, phi(alpha_0) (2.339490; 1.986251), A_1/A_2=2.339589, the limit 1.9865, bits (at most 620 and 800), residuals (10^-179.4, 10^-231.2), the signs at eps_n(1+-10^-6) and the test at eps=-eps_1
  were compared with sp_a.log, sp_b.log, sp_a.json, sp_b.json, tri_d0.05_l1.5_1_1.7.log: all right, all roundings right.
- `verify_sparkling.log` contains every run that the text names, all with PASS (see M5, M6).

### Point 3: PDF

All 31 pages looked at as images with 95 dpi, the figures with 200-220 dpi. No overlapping or cut text, no wrong or missing symbol, no table out of the page, no heading separated from its text. A program checked that every formula number, section, lemma, proposition and figure that is cited exists. Issues: L1-L5.

### Point 4: Theorem against question

- *Statement.* k=12 is finite. The families C^6-close to a V_0 form a nonempty open set; each contains exactly one central field of the class near (0,O); m is a real number, continuous in the family, not constant on any nonempty open subset, equal on equivalent local families. This is what task.md asks for ("either a real number or the germ of a function").
  That the base point moves with the family is unavoidable for a degeneracy of positive codimension, and the text says it.
- *Equivalence.* (E1) and (E2) are item 2 of the definition in [GI] ("conjugates" there means: orbits to orbits with the direction of time), (E3) is item 4. All three also follow from the wording of task.md; I went through the proof of (E3) in 6.2 again and it is right. Item 5 is not used.
- *From the sets to m(V)=m(V~).*

| step | justified by |
|---|---|
| discs D, D~ with H_alpha(D) in U~_0 and H_alpha^-1(D~) in U_0 | (E3), (E1) |
| images of complete orbits and half-orbits in D are complete | H_alpha(D) compact in the open set H_alpha(U) (invariance of domain) |
| connections, polycycles, closed orbits and the domains inside them lie in K_alpha, hence in D | Lemma 2 |
| sectors, index, limit sets, interiors are preserved, also if the orientation is reversed | (E2); 1.5 for the index |
| h maps the seven sets to the corresponding ones, (5.1) | their definitions (sections 2, 3.2, 4.1, 4.3) use only these properties; none contains a condition on orbits that leave U_0 |
| the sign of eps~ is constant on h(N+), and positive | N+ is connected and does not meet C; B is not empty in N+; B~ lies in eps~>0 (Proposition 6) |
| the numbers of sheets differ by a bounded amount, in both directions | the sheets are disjoint graphs (Proposition 6 (ii)); h, h^-1 continuous |
| phi~(h(alpha_0)) = phi(alpha_0) | Proposition 6 (iii) for V and V~ |
| h(alpha_T(d)) = alpha~_T(d~), d~ -> 0 | (5.1), Proposition 1 |
| alpha_j -> alpha_T(d) of type X; h(alpha_j) of type X or X* | Propositions 3 and 2 |
| alpha_jk -> alpha_j in Sigma | Proposition 5; delta_0 depends only on l, so d can be chosen after it |
| limits k, then j, then d; value A_1/A_2, resp. A~_1/A~_2 or A~_2/A~_1 | Proposition 4, continuity of the exponents, (3.2), Proposition 1 (c) |
| m(V)=m(V~) | the absolute value removes the exchange of A_1 and A_2 |

  No step uses continuity of H_alpha in alpha for alpha different from 0, smoothness of H_alpha or h, or the exponents as invariants of a single field. **No gap found.** As told in the brief, I took sections 1-4 as proved.

### Point 5: ten places that will be misunderstood, with a better wording

1. **Sections 0, 4, 6.2, References: labels as references.** See M17.
2. **README, "Result": the principal part is not given.** The first integral determines the field only up to a factor. Add: "v_0=v*+(terms of higher weighted degree), v*: x' = sum_i l_i prod_{j!=i}(y-c_j x^2), y' = 2x sum_i c_i l_i prod_{j!=i}(y-c_j x^2)".
3. **README, "Method", 3: gamma, gamma', lambda, A_1, A_2, "relative density" are not defined.** Add: "(gamma attracting, gamma' repelling; lambda = product of the ratios |negative|/positive eigenvalue of the three saddles on the polycycle; relative density = limit of the quotient of the numbers of connections of the two kinds with gap >eps;
   A_1=ln(l_3^2/(l_1 l_2)), A_2=ln(l_1^2/(l_2 l_3)), so m=|ln(A_1/A_2)|)".
4. **README, "Numerical illustration only".** See M2.
5. **OVERVIEW, "The difficulty".** See M13.
6. **OVERVIEW, key formula 3, and 6.4 item 4: "gate", "contracting".** See M14, M16.
7. **OVERVIEW, key formula 4: w'.** See M15.
8. **Section 0, condition (B).** The meaning is not said, and a' looks like a derivative of a. Add: "In words: modulo terms of degree >=3, the twelve derivatives of v with respect to the parameters and the brackets of v_0 with d/dx, x d/dy, d/dy (they describe a shift of the origin and the shear y -> y+bx) span the 15-dimensional space
   of the terms of degree <=2; so the family is transversal to the set of fields that have an equilibrium as in (A) somewhere near O." Another letter than a' would help.
9. **Section 0, "Idea": "residues", "exponents", "relative density" are used before they are defined.** Add in brackets: residues = the coefficients l_i in sum_i l_i (prod_{j!=i} L_j) J grad L_i, where L_j=0 are the invariant lines, see (2.1); exponent of a saddle = |negative|/positive eigenvalue, see 1.5; relative density = lim nu'/nu, see Proposition 6 (iii).
10. **Section 6.6, second point, remark in brackets.** Hard to decode. Better: "For each small d let r(d), r*(d) be the limits of phi at alpha_T(d) along points of T' of type X and of type X*. The argument of section 5 suggests that h respects the pair {r(d), r*(d)} up to a change of the parameter d.
    Whether the curve d -> (r(d), r*(d)) gives a functional invariant is not investigated here."

## 4. Not verified

- The proofs in sections 1-4 (not my task; I read them, but I did not referee them).
- The long computations: the Newton-Broyden iteration of `run_hidden_pair.py`, `run_sparkling.py` (16 and 62 minutes), all runs of `verify_sparkling.py` except the short one for example (a). Only their logs and data were compared.
- The searches in arXiv and Semantic Scholar as such: there is no saved listing of the arXiv searches; only the saved citation lists were counted. No URL and no DOI was opened (no network).
- The instructions of R1-R3 (not in the folder), and at what time the final messages of R5 and R6 were sent.
- Whether "Definition 2.11" and "Lemma 5" have the same numbers in the journal versions.
- The number "231 changed word blocks" in RESPONSE_round2 (it depends on the method of counting; I get 127).
- Whether plan.md, log.md and notes/ agree with the deliverables (I was told not to read them).

## 5. Where I did not follow the instructions exactly

- `run_quick.sh` starts seven processes at once. I ran it once (13 s), restricted to four CPUs. All other runs used at most four processes; in the copies of `local_model.py` and `check_triangles.py` I reduced the pool to 4.
- One command (three evaluations for `run_hidden_pair.py` in one call) took two minutes instead of one.
- By mistake I wrote one temporary file outside my folder, `/tmp/none` (a copy of a json file), and deleted it at once. I did not look first whether a file of this name existed; no program, text or log in the run folder refers to one.

My files are in `reviews/scratch_K/` (page images in `img/`, copies of the programs in `sol/` and `vs/`, untouched state of 21:16 UTC in `orig/`). I changed no other file.

End of the review: 21:42 UTC.
