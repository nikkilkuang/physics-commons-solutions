# Brief for the referee R16 (short check of the changes v11→v12)

You check four small changes in a mathematical text (a theorem with proof about local families of planar vector fields) and a few statements about its review history. You have not seen the text before. Do not confirm out of politeness, and do not invent problems.

Files: the text `reviews/v12/solution_v12.md` (raw source; `_` subscript, `^` superscript), the changes `reviews/v12/diff_v11_v12.txt`, the previous version `reviews/v11/solution_v11.md`, the typeset version `solution/solution.pdf` (the changes are on pages 9, 13, 19, 25). For part C: `README.md` (sections "Reviews", "Limitations" and the first lines), `reviews/SUMMARY.md` (first paragraph, the
entries R14, v11, R15, v12 and the last line), `status.json` ("verified", "open_issues"), `reviews/RESPONSE_round2.md` (section R15), and the reports `reviews/R14_changes_v10.md`, `reviews/R15_complete_v11.md`. Read the reports only after parts A and B.

A. **The four additions.** For each one: is the added sentence true as it stands, with the definitions used at that place? Is it a sufficient reason for what the text concludes? Does it clash with notation used elsewhere? Derive it yourself first.
   1. 2.2, "Separatrices": the expressions for c˙ and x˙ at p and at q (c=−y/(dx) at p, c=y/(dx') at q; quadratic parts from (2.2), n_p, n_q from (2.6), (2.7)), the sign of n_p'G_p at the roots of n_p and of n_q'G_q at the roots of n_q, and the conclusion that exactly one separatrix is tangent to each of the six half-lines.
   2. 3.2: "two of them are disjoint or equal, and equal discs would have the same boundary, but the triangles have different vertices".
   3. 3.5, step (5): the argument with subsequences. Is the limit really the same for all subsequences, so that ŵ^p, ŵ^q→0 and ε_p, ε_q→0 follow for the whole sequence (compare the normalisation in Lemma 9 with the one in (3.5))?
   4. 4.3, step (2): the regular maps fix 0 for every α∈𝐃∩𝒩_0; does the third estimate in (4.5) follow then from (4.1)?
B. **Nothing else changed.** Compare the two source files yourself (word by word). Are the four changes in the PDF, with formulas set correctly (render the pages 9, 13, 19, 25 and look at the places)?
C. **Statements about the reviews.** Are the sentences in README, SUMMARY, RESPONSE_round2 (section R15) and status.json about R14, R15, v11, v12 true, and not stronger than what the reports say? (That R16 "checked these four changes" is written in advance; it will be corrected if your result is different.)

Severity: FATAL (a statement is false or an argument cannot be repaired easily), GAP (missing argument), MINOR (wording). For each issue: location, concrete reason, repair. Own scripts only in `reviews/scratch_O/` (create it), each command under a minute, at most 3 processes. No network. Change no other file. Time box: 30 minutes.
Report: `reviews/R16_changes_v12.md`: result in numbers, verdict for A1–A4 with your derivation in a few lines, B, C, what is not verified.

Note of the author, 31 December 2026, 10:58 UTC (after the brief was written; the check has not been made): version 12 was frozen again, because one sentence on a numerical check was changed as well: in 6.4, item 5 (page 30 of the PDF), "all 27 values" instead of "26 of the 27 values", with the program `code/verify_adaptive.py` and its log. This fifth change is shown in `diff_v11_v12.txt`; it has nothing to do with the proof. Part B has to be read accordingly.
