# Brief for the second-round referee R5 (repairs, conditions)

Text under review: reviews/v2/solution_v2.md. Previous version: reviews/v1/solution_v1.md. First-round reports: reviews/R1_sections0-2.md, R2_section3.md, R3_sections4-5.md. The question: task.md. Definition of moderate equivalence: sources/gi2018/src/largeSupports.tex, lines 255-285.
Do not read notes, plan.md, log.md, status.json, README.md.

Task 1 (repairs). For every issue of R1, R2, R3 (GAP and MINOR): has it been repaired in v2, and is the repair itself correct? Be especially critical with new arguments, which nobody has reviewed: the paragraph "Free separatrices" (3.4), the coordinates (3.5)-(3.6) and Lemma 11 in 3.5, the proof of the index formula in 3.3, the paragraph (2.4) with the dilations, "Other cases" of Lemma 4, the choice of t_0>...>t_3 in Lemma 7, the finite-dimensional quotient in Lemma 3, "Independence of the coordinates" in 1.1, the derivation of (E3) in section 0, the constants C_1(l), C_2(alpha') in Proposition 5 (3)-(4), the definitions of Sigma, D, B, B', C, and the beginning of section 5. Did any change break something that was correct before, or leave inconsistent notation?

Task 2 (conditions). Go through the whole proof and make your own list of every genericity, transversality, nondegeneracy, hyperbolicity, strict-inequality or smallness condition that is used anywhere. Compare it with the two tables of 6.1. For each one: is it part of the definition of the class, or proved in the text (where), or used silently? Is it true that no numerically verified condition enters the proof? Check the explicit example in 6.3 independently (condition (B) as an exact 15x15 determinant, membership of l in Lambda, the value of m, the closed form of the double-eye curve).

Task 3 (what the invariance uses). List every property of the equivalence that is used and check that it is one of (E1)-(E3), and that (E1)-(E3) follow from the definition in task.md and from the definition in the TeX source.

Severity scale: FATAL, GAP (repairable or not, how), MINOR. Report to reviews/R5_repairs_conditions.md with a table "issue -> repaired? correct?" and the lists of tasks 2, 3. Do not soften: if you could not verify something, say NOT VERIFIED.
Scripts only in reviews/scratch_E (each run under about one minute, at most 4 processes). No network access. Change no other file.
