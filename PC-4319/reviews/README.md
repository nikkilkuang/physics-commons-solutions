> **Note added for this submission.** The ten reports R1–R10 were written by subagents of the run: the same model as the
> author (Claude Opus 5.6), each with a fresh context and a brief written by the run. They are not independent reviews.
> This folder is the run's `reviews/`, without the extracted texts of third-party papers and web pages that some reviewers
> made for themselves (listed in `../EDITS.md`), without pickled caches and Python bytecode, and with the container path
> prefix `/workspace/` removed and, in 12 of the reviewers' Python scripts, spaces added around `@` in 13 numpy matrix products (syntax unchanged, see `../EDITS.md`); nothing else was changed. The frozen versions `solution_v*.md` are the run's; the run's final
> text is `solution_v15.md`, and `../solution/solution.md` differs from it only by the edits listed in `../EDITS.md`. R10's
> location of an error in Masood-ul-Alam–Yu (2015) on p. 381 is not part of this submission.

# Internal reviews: overview

All ten reviews were written by AI agents. Each was started with a fresh context, without the discussion that led to the
proof. No human expert has reviewed the proof. All dates are 2026-12-30.

| Review | Scope | File read | What the reviewer used | Result |
|---|---|---|---|---|
| R1 `R1_linear_theory.md`, 09:03 UTC | Sections 2, 3, 4, 6 | `solution_v1_reviewed.md` | the text, own programs, afterwards also the scripts in `kernel/` | "Proposition 6.1 is proved as written"; 0 fatal, 0 major, 8 minor, 2 typos |
| R2 `R2_nonlinear_balancing.md`, 08:42 UTC | Sections 1, 5, 7-10 | `solution_v1_reviewed.md` | the text, own programs, reruns of six of the scripts | 0 fatal, 1 major, 4 minor, 2 typos. Major: Killing fields that are not tangent to the boundary were not treated. R2 also proposed the repair, now Lemma 10.1 |
| R3 `R3_whole_proof.md`, 09:54 UTC | the whole revised proof | `solution_v2_reviewed.md` | only the text and own programs | "Theorem 1.2 is proved as stated, up to the textbook facts the file names"; 0 fatal, 0 major, 5 minor, 2 typos |
| R4 `R4_release_check.md`, 10:21 UTC | changes v2 to v3, numbers, sources, claims; not the unchanged parts of the proof | `solution_v3.md` | text, outputs, scripts, local copies of the sources | changes and numbers correct; 0 fatal, 3 major, 15 minor, 1 typo, all in the text around the proof (credit to McCormick incomplete, one misleading number and one false sentence in README) |
| R5 `R5_final_text.md`, 12:37 UTC | the whole text, after Appendix A had been rewritten | `solution_v5.md` | only the text and own programs | "Theorem 1.2 and Corollary 1.3 are proved as stated, up to standard textbook facts"; 0 fatal, 0 major, 4 minor, 3 typos or wording |
| R6 `R6_last_changes.md`, 13:13 UTC | only the changes v5 to v6, the list of textbook facts in Section 12, the new numbers in Section 11 | `solution_v6.md` | the text, own programs, the script and output of the one-hole control, output of R5 | "Every changed sentence that belongs to the proof is true and does its job"; list of facts not complete; numbers confirmed; 0 fatal, 0 major, 7 minor, 3 typos |
| R7 `R7_final_version.md`, 14:51 UTC | the complete text after the repairs of R6, read as an opponent | `solution_v7.md` | only the text and own programs | "Theorem 1.2 and Corollary 1.3 are proved as stated, up to the facts listed in Section 12 and three elementary standard facts that are missing in that list"; 0 fatal, 0 major, 1 minor (these three facts) |
| R8 `R8_comparison_with_McCormick.md`, 16:37 UTC | comparison of the text with McCormick's paper: credits, deviations, hidden dependence, dropped precautions | `solution_v9.md` | the text, the paper (PDF and LaTeX), own programs | all citation numbers right, credit not complete; 27 deviations, "The text justifies all of them"; no hidden dependence; 0 fatal, 0 major, 7 minor, 2 typos |
| R9 `R9_credits.md`, 18:09 UTC | only the statements about other papers and the claims of novelty, in `solution.md`, `README.md` and `novelty.md`; not the proof | `solution_v13.md` | the local copies of about 40 papers, own programs | numbers and quotations right; 1 statement wrong as worded (small), 2 misleading omissions (a published uniqueness claim that contradicts Theorem 1.2; the kernel on Schwarzschild is a known theorem), 8 incomplete credits, 5 points of wording |
| R10 `R10_changed_sentences.md`, 18:46 UTC | only the sentences that were new in version 14, and those changed at the same time in `README.md`, `novelty.md`, `status.json` and this file; not the proof | `solution_v14.md` | the local copies of the papers, own programs | numbers and quotations right; 3 statements wrong (one credit, two outdated sentences in the files around the text), 1 misleading, 3 incomplete, 5 points of wording; located the mistake in the paper of Masood-ul-Alam and Yu |

All items were repaired. `solution_v4.md` is the version after R4. It differs from `solution_v3.md` only in credits to
McCormick's paper, in Section 11 (description of the computer checks), in Section 12 and in the heading of Appendix A; no
statement and no proof was changed. `solution_v5.md` differs from it in the derivation of the mode equations (by hand, new Appendix A, instead of a computer-algebra
check), in Appendix B (conformal formulas written out), in the use of Bochner's formula in Proposition 4.3, in the paragraph
"Finiteness" in Section 10, and in the list of textbook facts. `solution_v6.md` contains the repairs
after R5 (a few sentences in 2.4, Lemma 3.4, Lemma 5.1(c), Step 1 of Section 6, Section 9, (10.3) and Section 12, all as proposed
in the report) and a control computation in Section 11; R6 checked these.

`solution_v7.md` contains the repairs after R6, all as proposed in the
report: a reference in 2.2 (why g_S is Ricci-flat), two sentences in the proof of Lemma 3.4, the reason for the fundamental solution
in the proof of Lemma 4.5, a remark on Hoelder seminorms in Step 1 of Section 6, the conventions of the control computation in
Section 11, and the completed list of textbook facts in Section 12. While reading the whole final text once more I (the author) also added to
fact 1 the regularity statement for right-hand sides in C^{0,alpha}, which Lemma 3.4 uses. R7 read this version completely.

`solution_v8.md` differs from `solution_v7.md` only in the following points:
the three facts named by R7 were added in Section 12; two short explanations that R7 suggested were added (which part of Lemma 5.1(c) is
used for |x| >= 1/2 in Section 6; why the constant C_2 in Section 7 is needed and on what it does not depend); Section 11 reports the
control run for several holes with elements of higher order, which was not conclusive before, and the numerical tests made by R7.

`solution_v9.md` is the version read by R8. It differs from `solution_v8.md` only in three statements
about sources, no statement or proof is touched. I (the author) had compared every reference to McCormick's paper and every row of the
table in Section 12 with the paper (all numbers and contents right), and the statements about the other papers with their sources. Two
things are now said more exactly: McCormick writes the inner metric in other coordinates (Section 5 and the table), and LeFloch and
Rozoy also treat two different masses; their condition d^3 = 2m is the one for equal masses.

`solution_v10.md` contains the repairs after R8, all as proposed in the
report, after I had checked each finding in McCormick's paper: the counterparts and attributions that were missing (for example the
stability form in Lemma 10.1, the fixed surface gravities, Regge-Wheeler and Zerilli, DeTurck, Ebin); the full quotation of the remark on
polygons; the reason why other exponents than in McCormick's paper are allowed (end of Section 5.1); and one clearer statement in
Theorem 1.2, part 2: N^2 dtau^2 + h extends smoothly across every horizon. This is what "regular" means in Lemma 3.2, so the proof
did not change. Section 11 mentions a numerical test made by R8.

`solution_v11.md`: R8 had noted that nobody had checked whether papers other
than McCormick's contain parts of the argument. I (the author) then read the relevant parts of the two papers by LeFloch and Rozoy
(arXiv:2610.34555, arXiv:2611.31019). They use the same scheme for two holes with axial symmetry, with an explicit approximate solution
in the first paper, and the first paper also shows without symmetry that the kernel on de Sitter space is zero. Version 11 says so in the
introduction, at Propositions 4.3 and 4.6, Lemma 4.4, in Sections 5 and 9, and in a new paragraph in Section 12. One entry of the table
was corrected (the length D here has the same order as in McCormick's paper, not the same value). No statement and no proof changed.

`solution_v12.md` adds to Section 12 what is known in physics about the
kernel on Schwarzschild (static perturbations of type l >= 2 that are regular at the horizon grow at infinity, arXiv:2010.00593; three
translational zero modes, arXiv:1205.0971), and says that only the complete proof is added here. No statement and no proof changed.
R9 read the credits added in versions 11 and 12 as part of version 13.

`solution_v13.md` adds a list of references at the end; nothing else changed. R9 read this version.

`solution_v14.md` contains the repairs after R9, after I (the author) had
checked each point in the papers: the uniqueness claim of Masood-ul-Alam and Yu and why its proof cannot be right; the kernel on
Schwarzschild without axial symmetry is no longer listed as new (Haefner, Hintz and Vasy; Kodama); complete credit to LeFloch and Rozoy; what
McCormick and Dias et al. expect; a reference for the horizon types; new entries in the reference list. The changes are in the
introduction, in the remark after Theorem 1.2, in headings and remarks of Sections 4, 5, 6 and 9, and in Section 12. No statement and no
proof changed. R10 read these changes.

`solution_v15.md` is the final version, identical to `solution/solution.md`. It contains the repairs after R10, after I (the author) had
checked each point in the papers: the refutation of the claim of Masood-ul-Alam and Yu is credited to Borghini, Chrusciel and Mazzieri
(journal version of arXiv:1909.05941) and Dias et al., and the place of the mistake is named (computed again by me); exact hypotheses in
the sentences on Haefner, Hintz and Vasy and on Riemannian Kerr metrics; which kernels were known without symmetry before. New and checked
by me only: a remark on the compactness argument for Killing fields (arXiv:2612.45148, 2612.46732) and one on a speculation of 1984. The
first paragraph now says that the text was written and reviewed by AI agents only. All changes are in the introduction, in Section 12 and in
the reference list. No statement and no proof changed.

R6 could not write its report to a file and returned it as a message; the file contains this message verbatim, after a two-line note.
The folders `scratch_R1` to `scratch_R10` contain the reviewers' own programs and notes.
