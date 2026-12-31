## Part D. Changes v8→v9, figures, short statements

**Changes (diff_v8_v9.txt).** All correct.

| change | check |
|---|---|
| sentence after (B) (L31) | correct: (B) = transversality to the set of fields with an equilibrium as in (A) near O (12 derivatives + shift + shear span the 15-dimensional space) |
| additions in "Idea" (L43) | correct, except the wording M6, M8 (M6 is older than v9) |
| captions of Figures 1–3 | correct, see below |
| [GI, Definition 2.11] | correct (own count of the numbered environments in `largeSupports.tex`) |
| [IKS, Lemma 5] | NOT VERIFIED (source not among my files) |
| "bound η/l_2" (L602, L604) | correct: the level η_b=l_2 ln(1/t) has to be >η, i.e. ln(1/t)>η/l_2 |
| 6.4, item 5: list of confirmed values | NOT VERIFIED (log not among my files) |
| 6.6, second item (L633) | correct and careful ("suggests", "not investigated") |

**Figures.** Compared with the text on the source images and in the PDF.

- *Figure 1.* (a) κ_1 above, κ_3 below, both to the right, κ_2 to the left; two antisaddles; free separatrices at p in the order L_3 (in), L_2 (out), L_1 (in), at q R_3^q (out), R_2^q (in), R_1^q (out). (b) graph 𝒢, type X, all nine directions, six free separatrices as in 3.4. (c) E from S_2 to S_1, γ below/left, γ' above/right, I in int γ, I' in int γ', two antisaddles in each interior, w winding onto γ from inside. All correct.
- *Figure 2.* Positions and arrows equal (2.8) and both rows of the table of Lemma 4; counterclockwise orders as in L191. Correct.
- *Figure 3.* Compared with steps (1)–(3) of Proposition 5: E passes I' in the corner f_23 (from S_2, to I) at distance x_1, then I in the corner f_12 at distance x_2 from the incoming separatrix; E_2 passes I in the outer corner (from M, to S_2) at distance y_1; E_3 passes I' in the outer corner (from S_1, to M') at distance z_1. w(1) on I→S_1 is on the f_1 side of E; w(2) between I and E_2; w(3) on the f_23 side of E and, on I'→I, between E and I; w_2 comes back on the f_23 side of the incoming separatrix of I and stays in ℛ. Order on the section S_2→I' from I' to the left: E, w(3), w_2, as η<5η/2 and η/2<η require. All correct.

**PDF.** 32 pages; no cut, overlapping or missing text seen on any page. The word sequence and all decimal numbers of the PDF agree with v9 (own comparison; differences only from sub- and superscripts, contents, repeated table heads, position of the figures). `solution.md` differs from v9 in some bytes (first at l. 8); I did not open it, the PDF shows no difference in words there.

**README.** "Claim": true. "Result in a few lines": every sentence follows from the Theorem and is not stronger; formulas and the example recomputed (m=0.724775…, det (B)=±2774). "Method": true apart from M6, M8. "Proved, …": true; "Conjectured: nothing", "Not investigated: …": true (and better than L635, see M5). "Known before", "Not known, as far as I found": NOT VERIFIED. Line 5: M7.

**status.json.** "headline": true, not stronger than the Theorem (positivity of the residues, sense of "open", transversality are mentioned). "verified": no statement about the mathematics is stronger than the text; the numbers FATAL/GAP/MINOR of R4–R9, R11, R12 agree with the result paragraphs of the reports; "no change of a statement or a proof" in v9 agrees with the diff. "novelty": NOT VERIFIED.

**SUMMARY.** The numbers for R4–R12 and "7 missing arguments" (R2: 6, R3: 1) agree with the reports. "No referee found an error that affects the proof": agrees (R2, R3: no false statement, missing arguments only). The single ticks of the table were not compared.
The entries on R13 ("in progress") have to be brought up to date.

## What I could not verify

- The numbers of 6.4 (items 3–5) as output of the programs of the author; I only checked that the tables are consistent with the formulas (predicted levels, ratios of differences, limits from the residues). They are not part of the proof.
- Quotations from [IKS], the numbering "Lemma 5", the abstracts of [I], [DI], [GI2], the literature search and every sentence on novelty.
- The programs, logs and the section "Reproduce" of README; the byte differences between `solution.md` and v9; `solution.html`.
- The standard theorems listed at the end of the text were used as known.

## Own checks (scripts in `reviews/scratch_L/`)

| script | what | result |
|---|---|---|
| t1_algebra.py, t1b.py | (0.1), (1.1), first integral, brackets, (2.4)–(2.7), (2.10), (2.11) with sympy | correct |
| t2_lemma4.py | 4000 random pairs (S,G) with index −2 at p and q: order and table of Lemma 4; own enumeration, 6 sign cases × 72 theta graphs | always as in the text; none survives |
| t3_graph.py | explicit field with three invariant parabolas: 𝒢, type X, lines, cyclic orders, corners; automorphisms of 𝒢 | as in the text; one anti-automorphism, no automorphism ≠id |
| t4_model.py | map model with random constants and exponents, four l∈Λ: E, E_1–E_4, w, w_2, w', w'_2 | walks (4.2), (4.3), traps as claimed |
| t5b.py | sparkling connections in this model, both signs of ε | both sequences for one sign only; spacing in ln ln(1/ε) as in (4.6), (4.7) |
| t6_example.py | example 6.3, exact | correct |
| t7_ranks.py | Lemma 6 against integration, rank in Lemma 10, coordinates in Prop. 3 (1) | correct |
| t8_exponents.py | (3.2), (3.4) in the explicit field | correct |
| t9_split.py | splitting of a six-saddle for A=0, b≠0 | two saddles only (M6) |
| pdf_vs_source.py, pdf_vs_source_numbers.py | PDF against v9 | no difference in words and decimals |

(t5_sparkling_model.py was stopped by its time limit and is replaced by t5b.py.)
