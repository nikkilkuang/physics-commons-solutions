# R10: reproduction of the computations and check of the citations

Reviewer: an AI agent started with a fresh context, no part in the text or the programs. Date: 30 December 2026. Instructions: `repro/BRIEF_R10_reproduction.md`.
The list of discrepancies is in section 5, the verdict in section 7.

**Version examined.** The copy in `reviews/repro/`, sha256: README.md `c019074be778…e5a6`, solution/solution.md `7540da173958…a674`, solution/solution.pdf `2726da2f4269…69d2`.
The live files in `` were being changed by others while I worked; I did not read them, and nothing below refers to them.
After this report was written, a process list showed me part of a running edit of the live `check_algebra.py`. I have not evaluated that edit; revised files are NOT CHECKED.

**Machine.** Python 3.12.16, numpy 2.2.6, scipy 1.15.3, sympy 1.14.0, mpmath 1.3.0, gmpy2 2.3.2, matplotlib 3.11.2, markdown-it-py 4.4.0, typst 0.15.2; limit of 16 CPUs, shared, load 40–70. No network.

**Where I did not follow the instructions literally**

- `check_double_eye.py` writes `/tmp/T_beta_*.npy`, outside the folder I may change. I ran a copy in which only this path is replaced (one line).
- One of my own commands (a second timing of the quick checks, a loop that contained `rm -f`) was refused by the permission system. I did not issue it again in another form. So check_example, check_three_parabolas and check_dulac have no individual run time below.

**My files** are in `repro/scratch/`: programs in `own/`, all logs and times in `runs/`, the untouched originals in `orig/`. The author's logs are in `repro/solution/code/stored/`. Files called "own" below do not import any program of the author.

## 1. Commands

All commands of the section "Reproduce" ran without error (check_double_eye.py from the copy mentioned above).

| command | exit code | time (README) | my output compared with the stored one |
|---|---|---|---|
| `./run_quick.sh` | 0 | 8.8 s (~15 s) | no stored log; "all quick checks passed" |
| the seven quick checks one by one | 0 each | algebra 6 s (~10), graph 7 s (~7), melnikov 4 s, T_combos < 0.1 s; the other three not measured, each < 8.8 s | all seven logs byte-identical |
| `check_double_eye.py` (copy, see above) | 0 | 46 s (~50 s) | identical, except that the stored log has an additional last line `finished`, which no delivered program prints |
| `check_triangles.py 0.05`, no intermediate file present | 0 | 17.6 s (~20 s) | byte-identical |
| `check_triangles.py` 0.1 / 0.05 / 0.02, literal | 0 | 4.5 / 3.0 / 2.2 s | byte-identical. These runs read the author's files `/tmp/T_beta_*.npy`; with my own files the result is the same, and the files themselves are bit-identical |
| `run_hidden_pair.py` a / b / c, literal | 0 | 96 / 88 / 52 s (~1.5 min, –, ~1 min) | json byte-identical; logs differ in 19 of 42, 18 of 40, 8 of 30 lines, only in the times |
| `make_figures.py`, `make_figures2.py` | 0 | 2.4 / 2.1 s | PNG pixel-identical; SVG identical apart from date and internal ids |
| `build.py` | 0 | 0.35 s (~3 s together) | solution.md and solution.html byte-identical |
| `build_typst.py` | 0 | 2.4 s | PDF identical apart from dates and ids, 30 pages |

`run_quick.sh` does report failures: with one check made to fail it printed "SOME CHECK FAILED" and returned 1.
Not even last digits differ. The stored logs were apparently made on this machine (the author's intermediate files are in its /tmp), so this says nothing about other machines.

## 2. Numbers

### 6.1, first table

| number | evidence | result |
|---|---|---|
| 16>3, 9>4 for l=(3,1,4) | check_algebra: "(3,1,4) is in Lambda (integer arithmetic)"; own computation | confirmed |
| 15×15 determinant −2774 | check_algebra: "determinant of the 15x15 matrix of (B) = -2774"; own: +2774 with my order of rows and columns | absolute value confirmed (2774=2·19·73); the sign depends on an order that the text does not give |

### 6.3

| number or statement | evidence | result |
|---|---|---|
| the field v* for c=(0,1,3), l=(3,1,4) | check_algebra: "explicit family: …"; own | confirmed |
| m=0.724775…, 0.849975…, 0 | check_algebra: m=0.724775169212, 0.849975272404, "m=0"; own: 0.72477516921195, 0.84997527240358, 0 | confirmed |
| closed form of the curve T, all five coefficients | check_example: "curve T (delta=(d/2)^2>0): alpha = [-657\*delta\*\*2/361, 0, 73\*delta/19, …]"; own: these values satisfy the 12 jet equations at both points, and the three parabolas are invariant | confirmed |
| three invariant parabolas, residues 3:1:4 at p and q | check_example, two PASS lines; own | confirmed |
| two simple antisaddles on x=0, multiplicities 4+4+1+1 | check_example prints only Res_y=−13824x²(x²−δ)⁴ and "{0: 2}". Own: the points are (0, δ(−73±19√73)/304), with Jacobians δ³(9271∓541√73)/64>0, one in each face; the quadratic parts at p and q have resultant −221184δ³≠0, hence multiplicity 4 each | confirmed by own computation; the program does not show it completely |
| ten examples of points of T' with exact exponents | check_three_parabolas: ten output lines, PASS; own: each of the four discs contains exactly one antisaddle, in all ten examples | confirmed |

### 6.4, text

| number | evidence | result |
|---|---|---|
| about 10 s for check_algebra | measured 6 s | ok |
| 108 combinations, none survives | "checked 108 cases; surviving 0"; own enumeration: 108, 0 | confirmed |
| R_1, R_2 of degree 4 and 5 | own check of the weights | confirmed |
| max\|Δ_i\|<10^{−13} | double_eye: 1.0e-14, 1.7e-15, 3.2e-15, 3.3e-15; own test on another section: zero within 2·10^{−13}, the accuracy of my integration | confirmed |
| \|e\|/d between 0.88 and 1.06 | double_eye: 1.051, 0.990, 0.889; own: the same | confirmed |
| all nine gaps <3·10^{−12} | tri logs: at most 2e-12 | confirmed |
| exponents at T' differ from the limits by O(ε) | tri logs: the differences halve with ε, e.g. 0.0127, 0.0064, 0.0032 for M, d=0.1 | confirmed |
| nine entries of Lemma 6 within 4·10^{−9} | check_melnikov: "max deviation: 3.5e-09"; own quadrature gives the same three constants | confirmed |

### 6.4, first table

Every entry is printed by `check_double_eye.py` (columns "residues") and `check_triangles.py` (columns "ratio" and the line "limits (3.2)").
My own programs `double_eye_own.py` and `own_tprime.py` give the same residues, the same limits 1.8732, 1.9541, 2.0162, and for all nine pairs (d,ε) the same six exponents and the same ratio (63 of 63 values equal in all four printed decimals).
`own_tprime.py` starts from the double eye found by the author's program (tested separately) and follows the same Newton recipe, but uses its own field, separatrices and gaps. The value 2.0643 for d=0 is confirmed from the closed formula.

### 6.4, second table

| column | output line in `hp_a/b/c.log` | own result |
|---|---|---|
| residual 10^{−45.9}, 10^{−44.0}, 10^{−44.7} | last "log10 residual": −45.85, −44.01, −44.72 | not recomputed as such; the nine prescribed conditions hold, see below |
| w on S_2→I': 41.2, 23.3, 73.6 | "u(I)->S1 side", entry S2I' | same |
| w on I'→I: 67.8, 52.8, 100.2 | same line, first entry I'I | same |
| predictions 33.3 / 60, 20 / 50, 72 / 98.7 | not printed by any program | recomputed from the level formulas: 33.33 / 60, 20 / 50, 72 / 98.67 |
| gate 40, 40, 80 | not printed | η/l_2, confirmed |
| other separatrix trapped | "u(I)->S2 side": it repeats I→S_2→I'→I inside f_23 | same |
| reversed time, all three cases | "s(I') from S2 side": 51.2, 63.7, 92.3 on I'→I, above the gate; the other one trapped | same (own predictions 50, 60, 91.8) |

*Independent check.* `own_pair.py` takes over only the nine stored coefficients and integrates with a different method (extrapolated midpoint rule, 230 bits).
It reproduces the entries for the first six passages of the four separatrices in the three cases (72 of 72 equal as printed). The nine conditions listed in the proof of Proposition 5 agree with those in the program (compared by reading).
With my integrator the stored coefficients satisfy them: the four prescribed distances x_1, x_2, y_1, z_1 hold within 10^{−45}, and the five connections close up to 10^{−44} (E_1, E_3, E_4), 10^{−40} (E_2) and 10^{−34} (E).
A run of the author's program with 260 instead of 200 bits for (3,1,4) gives the same values.

*Two remarks, no discrepancies.* E and E_2 close less well than the residual in the table suggests, because the passage near I amplifies it. This does not affect the first turn, which is all the table uses.
The last value e^-132.5 (10^{−57.5}) in hp_a.log lies below this accuracy and has no meaning; the text does not use it.

### README

| number | result |
|---|---|
| solution.pdf has "29 pages" | **wrong: 30 pages**, both the delivered and the rebuilt file; the last page carries the number 30 |
| run times, "seven quick checks", 16 and 9 processes, build ~3 s, typst 0.15, k=12 | ok |
| five vertices, nine edges | agree with the saved transcript of the abstract of [I] |
| numbers of reviewers and versions (R1–R8, v1–v5) | NOT CHECKED (I was told not to read these files) |

## 3. Do the programs check what the text says?

### What is asserted

| program | what it really does | gaps |
|---|---|---|
| check_algebra.py | symbolic identities for general c_i, l_i; (B) and Lemma 3 for the example; Lemma 5 and the 3×3 minor of Lemma 10 for all l_i | see below: some formulas are missing, the rank in Lemma 1 is computed only for the example, the value −2774 is only printed |
| check_example.py | solves for the parameters; asserts uniqueness, zero 1-jets, residues, invariance of the parabolas | multiplicities and antisaddles are not asserted |
| check_three_parabolas.py | asserts the nine arrows, the six exponents, and four further simple points with J>0 | the position of the antisaddles in the four discs is only printed; the signs at the saddles are decided with 30-digit numbers, not exactly |
| check_T_combos.py | enumerates 108 cases and asserts that none survives; same rules as in the text (compared by reading and by my own enumeration) | the result does not depend on the cyclic order at q, so an error there would not be noticed |
| check_graph.py | computes cyclic orders, faces, corners, lines and (type X) free separatrices from 12 explicit fields and compares them with the tables; enumerates the closed walks; checks the corners of Proposition 6 and the time reversal | none that matters. It does what 6.4 says |
| check_melnikov.py | compares Lemma 6 with difference quotients, asserts <10^{−7} | none |
| check_dulac.py | normal form exact for one g; estimates numerical for another example | none |
| check_double_eye.py, check_triangles.py, run_hidden_pair.py | compute and print | no assertion on the result: if Newton's method does not converge they still return 0 |
| make_figures2.py | asserts in/out and above/below for two explicit examples, as the caption of Figure 2 says | none |

**check_algebra.py and "all displayed formulas of sections 1–4 that are identities".** This is not true literally. Not asserted are:

- the invariance criterion in (2.6): the program prints "n_p(c_i)=n_q(c_i)=E_i" but never forms n_p, so a wrong sign in n_p=S+dcG would not be noticed; for q the combination is tested only at the points c_i;
- Ξ'(ϑ_1)=−χ in Lemma 11;
- the level formulas of Proposition 5 (2), which enter the program as input.

I checked all of these myself (`uncovered.py`, `small_checks.py`); they are correct.

**"Rank statements of Lemma 1, Lemma 5 and Lemma 10 (symbolically, for all l_i>0)".** True for Lemmas 5 and 10. For Lemma 1 the program verifies the components of the brackets symbolically, but the rank only for l=(3,1,4).
The statement itself is true for all l_i>0: the relevant minor is 4L(p_1²−4Lp_2), and p_1²−4Lp_2=(2Lc_2+p_1)²−4L·G(c_2)>0 because G(c_2)<0.

**Tests that can never fail.** check_graph.py line 137, second half; the branch `if False` in line 83; check_algebra.py line 132, which follows from line 133. All harmless.

**The PDF check.** The README says that build_typst.py "checks that the finished PDF contains exactly the characters of the source". The program compares only how often each character occurs, ignores order, spaces and accents, works on a second PDF without page numbers, contents and hyphenation, and never fails.
In the delivered state it prints a non-empty difference: `{'−': (289, 299), '-': (116, 106)}` (ten exponents −1 typed with a hyphen, harmless).
My own comparison of the delivered PDF with solution.md found no loss: 152 hats, 115 tildes, 33 bars and 44 dots in both (one dot is set as a raised bullet); all decimal numbers in the same order; differences in the word sequence only from contents, captions, hyphenation and joined subscripts.

### Deliberate errors

I made 37 single changes in scratch copies; 29 stopped the program with an error, 8 did not (logs `runs/mutations*.log`).

| program | noticed | not noticed |
|---|---|---|
| check_algebra | 10: signs or indices in (1.1), (2.5), (2.7), (2.10), (2.11), Lemma 6, Lemma 8, Lemma 10, (3.2), (4.4) | 2: p_1²+4Lp_2 instead of p_1²−4Lp_2 in Lemma 1; another choice of the omitted monomials (the printed determinant is then −58552) |
| check_example | 3 | – |
| check_three_parabolas | 2 | – |
| check_T_combos | 2: sign rules at p and at q | 1: cyclic order at q reversed |
| check_graph | 6: cyclic order, corner, line, walk, corner of Proposition 6, time reversal | – |
| check_melnikov | 2 | – |
| check_dulac | 2 | – |
| make_figures2 | 2 | – |
| build_typst | – | 2: every tilde printed as a hat; the table values 1.8741 and 1.9543 exchanged |
| check_double_eye, check_triangles | – | 2: only one Newton step (max\|Δ\| up to 4.7·10^{−4}; ratios 2.0173–2.0175 instead of 2.0162), exit code 0 |
| run_hidden_pair | – | 1: only three iterations (residual 10^{−6}, w leaves the neighbourhood), exit code 0 |

## 4. Citations

No wrong entry was found.

| entry | result | evidence |
|---|---|---|
| [GI] arXiv:1804.04596v3 | confirmed | `gi2018/src/largeSupports.tex`: title, authors; Definition "def-moderate-local" (line 261) with items 2, 3, 4, 5 used as described in section 0 and 6.2; quotation in 6.5 verbatim (line 251). "v3" does not appear in the file; it is supported by its date (8 January 2019) and by two saved bibliographies that cite v3 |
| [IKS] arXiv:1506.06797v2, Invent. Math. 213 (2018), 461–506 | confirmed | `iks_query.xml` (version, journal data); `iks2018/src/unstable.tex`: subsection title (line 2057), last Problem, quotation verbatim, the expectation on "hidden" connections also for singular points (just after the Problem), Lemma "lem:corr-map" = (4.1), the ratio of logarithms (lines 943, 1070) |
| [I] Regul. Chaotic Dyn. 30 (2025), 618–627 | not checkable from an original page | the only evidence is the author's own transcript `fi2025/abstract.txt`; the saved `doi.html` is a bot-challenge page. The entry and the statements in 6.5 and the README agree with the transcript |
| [DI] J. Fixed Point Theory Appl. 23 (2021), article 3 | confirmed | `di2020/page.txt`: authors, title, journal data, DOI, abstract |
| [GI2] Proc. Steklov Inst. Math. 310 (2020), 78–97 | confirmed | `gi2020/page.txt`; local families are indeed not mentioned there |
| seven papers "also opened" | titles and authors confirmed, version numbers not checkable | title pages of the saved TeX sources. That they concern global or semilocal families: confirmed from abstracts and keyword search only |
| 19, 12 and 0 citing papers | confirmed | `s2/citations_*.json` |
| arXiv searches (300 and 200 entries) | not checkable | no saved listing |
| 14 Wikipedia articles | confirmed | all are saved and contain the fact they are cited for; the URLs could not be opened (no network) |
| README, "Sources" | confirmed | consistent with the list in solution.md, same evidence |

Two further saved articles (stable manifold theorem, total curvature) are not mentioned in the text. They do not contain the statements needed, so the sentence that these facts are used without an opened source is acceptable.

## 5. Discrepancies

**WRONG NUMBER**

1. README, "Files": solution.pdf has 30 pages, not 29.

**MISLEADING STATEMENT** (in all three cases the mathematical or typographical fact behind the sentence is true)

2. README: build_typst.py "checks that the finished PDF contains exactly the characters of the source". It compares character counts, reports a difference in the delivered state, and cannot fail.
3. Section 6.4, item 1: check_algebra.py covers "all displayed formulas of sections 1–4 that are identities". The criterion in (2.6), Ξ'(ϑ_1)=−χ and the level formulas are not covered.
4. Section 6.4, item 1: the rank statement of Lemma 1 is said to be checked "symbolically, for all l_i>0". The rank is computed only for the example.

**MINOR**

5. README gives only `check_triangles.py 0.05`; the first table of 6.4 also needs 0.1 and 0.02.
6. check_double_eye.py and check_triangles.py exchange data through `/tmp/T_beta_*.npy`. This is documented nowhere, and an outdated file is used without a warning. (In my test with changed l it led to wrong residues in the output and then to a crash, not to a silently wrong table.)
7. The second table of 6.4 says l=(3/2,1,17/10). The program uses the binary number 1.7, which is smaller by 4.4·10^{−17}. With exactly 17/10 the stored coefficients do not give the configuration (E passes I on the wrong side). Someone repeating the check with another program has to know this.
8. The three numerical programs return 0 even if the iteration has not converged; the reader has to look at the residuals.
9. check_T_combos.py would not notice a wrong cyclic order at q.
10. check_example.py does not assert the two simple antisaddles, and check_three_parabolas.py only prints the position of the antisaddles, although 6.3 and the definition of T' need them.
11. The sign of the determinant −2774 depends on an order of rows and columns that is not stated, and the value is printed, not asserted.
12. check_three_parabolas.py is called "exact", but the signs at the saddles are decided by 30-digit evaluation and the four further points are found by numerical roots (40 digits). check_graph.py orders slopes in the same way.
13. The stored double_eye.log has a line `finished` that no delivered program prints.
14. The README commands, followed literally, overwrite the stored hp_*.log, hp_*.json, the figures and the built texts without a warning, so a reader has to copy them first in order to compare.
15. The README says that run_quick.sh "prints PASS/FAIL"; it prints exit codes, the last output lines and one summary line.
16. Docstrings: check_double_eye.py announces a "Part 2" that it does not contain; check_algebra.py says "about half a minute" (6 s); check_graph.py lists "orientations" without a check.
17. A few assertions can never fail (section 3).

## 6. Not checked

- The correctness of the proof. I only compared formulas and combinatorial data with the programs.
- `check_double_eye.py` in its literal form, and the individual run times of check_example, check_three_parabolas and check_dulac (reasons at the top).
- Reproducibility on another machine or with other library versions.
- The Newton iteration of run_hidden_pair.py by a second program; only its result was tested independently.
- plan.md, log.md, status.json, notes/, other reports, and every README statement about them. The problem statement was not among the files given to me, so sentences that refer to it are not checked.
- The arXiv searches, the version numbers of the seven context papers, all URLs and DOIs, the journal data of [I] against an original page.
- The full text of the context papers.
- solution.html in a browser. The three PNG figures I looked at; they agree with their captions and with (2.8).

## 7. Verdict

A reader who has only the deliverables can reproduce the computations: every command of the README runs (check_double_eye.py I ran only with another path for its intermediate files), and the outputs equal the stored ones except for run times and one stray line. Every number in section 6 is reproduced, and I confirmed both tables of 6.4, the values of m, the determinant up to its sign, the closed form of T and the multiplicities 4+4+1+1 with programs of my own. One number is wrong, the page count in the README (30, not 29). Three sentences claim more than the programs do: the character check of the PDF, the coverage of "all displayed formulas" by check_algebra.py, and the symbolic rank check for Lemma 1. In these cases the facts themselves are true. I found no wrong formula among those I tested, no wrong number in section 6 and no wrong citation; the entry [I] can be compared only with a transcript made by the author. The remaining points are minor. This verdict concerns computations and citations, not the proof.
