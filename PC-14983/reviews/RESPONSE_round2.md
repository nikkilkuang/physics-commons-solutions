# Response to the second-round reports R4 (complete text v2), R5 (repairs, conditions, use of the equivalence) and R7 (changes v3→v4)

Section numbers refer to `solution/solution.md`. Texts: v2 = text read by R4, R5; v3 = text read by R6 (contains the answers to the interim lists of R4, R5; differences in `v3/diff_v2_v3.txt`); later changes: `v4/diff_v3_v4.txt`.

## R5: 0 FATAL, 0 GAP, 9 MINOR. All first-round repairs judged correct; nothing beyond (E1)–(E3) is used; no hypothesis is missing in 6.1.
| issue | change | in |
|---|---|---|
| N1 "triangle of diameter 1" is only a Lipschitz normalisation in (3.5) | 3.5 (2): the sum of the squares of the sides is 1 (smooth) | v3 |
| N2 existence of the combination ξ_1P+ξ_2Q in 3.5 (1) | 3.5 (1): the first component P itself is used; its quadratic part at p, q is nondegenerate because G_p, G_q have two different real roots (2.2) | v3 |
| N3 6.3, points of 𝐓' from three parabolas need an alternation condition | condition stated (the roots of g_1−g_2 and g_2−g_3 interlace), type X/X* specified; exact check `solution/code/check_three_parabolas.py` | v3 |
| N4 double use of symbols | Lemma 7: s_1,…,s_4; Prop. 5: C_l, C_{α'}; antisaddles Ω_12, Ω_23, Ω_f (N_1,…,N_12 are the monomial fields) | v3 |
| N4 maps Φ, Φ_0 in 2.1 against components Φ_12, Φ_f | the maps are called Ψ, Ψ_0 (it is the map Ψ of 1.2) | v4 |
| N5 where l∈Λ is used | 6.6: Prop. 5 and, through (3.4), Prop. 4 and 6 | v3 |
| N6 derivation of (E3) from the problem statement: H_α(U) is open and contains Õ | section 0: the line is added (invariance of domain; H_α^{-1}(Õ)→O) | v4 |
| N7 standard facts not listed | list at the end of the text completed (implicit function theorem, separatrices of hyperbolic saddles, Nakayama, Sard, rotation of the tangent, invariance of domain) | v3, v4 |
| N8 second table of 6.1 not a complete list of nondegeneracy facts | table completed, following section 5.2 of the report | v3, v4 |
| N9 forward reference to the index formula in 2.5; coordinates in which Δ^ε is measured; misplaced sentence in 6.4 | reference added; coordinates specified in 3.5 (3); sentence moved | v4 |
| table R1, M12: α denotes the old and the new parameter in Lemma 1 | "again denoted by α" | v4 |
| final message, point 3: x˙≠0 along the invariant directions is used silently in Lemma 11 | reason added (the roots of n_p are not roots of G_p, 2.2) | v4 |
| "NOT VERIFIED": proof of (4.1) in [IKS] | a direct proof of (4.1) is now included in section 4 (test: `code/check_dulac.py`) | v4 |

## R4: 0 FATAL, 0 GAP, 9 MINOR. Every numbered statement and Theorem (i), (ii), (iii): VERIFIED.
| issue | change | in |
|---|---|---|
| 1. 3.5 (2): "the triangle has diameter 1" is not obviously a smooth normalisation | replaced by: the sum of the squares of the sides is 1 (same point as N1 of R5) | v3 |
| 2. Lemma 9 (1): the *local* multiplicity at η=0 is needed | argument written out: four simple zeros tend to η=0, so its multiplicity is ≥4, hence 4, and it is the only zero | v5 |
| 3. Prop. 5 (1): hypothesis of Brouwer's theorem | b^{−1}∘F_η is a continuous self-map of a small closed ball | v5 |
| 4. 6.3: three parabolas meeting pairwise in six points need not give 𝒢 | condition stated (the roots of g_1−g_2 and g_2−g_3 interlace), exact check `solution/code/check_three_parabolas.py` (same point as N3 of R5) | v3 |
| 5. section 0: H_0(O)=Õ | referred to item 3 of the definition; reason given when it is automatic | v5 |
| 6. Lemma 7: t_1, t_2 used twice | the coordinates on τ are called s_1,…,s_4 (same point as N4 of R5) | v3 |
| 7. 3.5 (2): "fixed complements" | they are complements for α=α_T(d) and hence for all α near α_T(d) | v5 |
| 8. (S2), (S3) presuppose that i, i' have four hyperbolic sectors | added to (S1) (a topological property, so (5.1) is not affected) | v5 |
| 9. notation: N, F, S, D used twice; T, T' in the idea paragraph | antisaddles are called Ω_…; the set F in the proof of Lemma 3 is called 𝒵; S in Lemma 2 removed; idea paragraph uses 𝐓, 𝐓' | v3, v5 |

## R7 (changes v3→v4): 0 FATAL, 0 GAP, 7 MINOR. All changes judged correct; the direct proofs of "no elliptic sectors" and of (4.1) were re-derived completely.
| issue | change | in |
|---|---|---|
| M1 (4.1): the proof does not mention the inverse maps, which Prop. 6 (1) uses | last sentence of the proof: the inverse is the map of the same corner for the reversed field, exponent λ^{−1} | v5 |
| M2 1.5: "no orbit in a small neighbourhood" could be read as including orbits that leave and return; reason for "at most one crossing" | "no orbit ≠z that stays in it …"; reason added (directions of crossing for m=2, m=3); same wording in Lemma 9 (3) | v5 |
| M3 (E3): O is the only singular point of v_0 near O for the families of 𝔉, not for every local family | said so (Lemma 3; only germs matter) | v5 |
| M4 Bézout's theorem is not in the list of standard facts | added | v5 |
| M5 2.1: reason why the omitted monomials are complementary also for v* | added in 2.1 (block triangular matrix with the same diagonal blocks) | v5 |
| M6 6.1: order of the rows; no row for the nondegeneracy of p(α), q(α) | row for 3.4 moved, new row for Prop. 3 (1); "roughly in the order of the text" | v5 |
| M7 Ũ_α in section 0 against Ũ_0 in section 5 | the set in section 0 is called 𝒰_α | v5 |

## R6 (complete text v3, unanchored; report file of 18:46 UTC): 0 FATAL, 0 GAP, 16 MINOR. Every numbered statement and Theorem (i), (ii), (iii): VERIFIED.
| issue | change | in |
|---|---|---|
| 1. (E3): Õ∈H_α(U) for small α | stated (H_α^{-1}(Õ)→O); it was already there in v3 for the original U, now for 𝒰_α=H_α(U) | v5 |
| 2. Lemma 3: zeros of infinite multiplicity | Nakayama's lemma: dim E_z/((P,Q)+𝔪_z^r) grows strictly until 𝔪_z^r⊂(P,Q) | v6 |
| 3. Lemma 7: letters O and D used twice | orbit called σ, compact set called 𝒴 (also in 3.4) | v6 |
| 4. 6.1: "G changes sign at c_1,c_2,c_3" | G(c_1)>0>G(c_2), G(c_3)>0 | v6 |
| 5. 6.4: sentence after item 5 belongs to item 4 | moved | v4 |
| 6. header refers to internal files | header now says who wrote and who reviewed the text | v6 |
| 7. Lemma 9 (1): why η=0 is the only zero | local multiplicity argument (also R4) | v5 |
| 8. index formula: finite sectorial decomposition | hypothesis "finitely many sectors, none of them elliptic" | v6 |
| 9. Prop. 5 quoted alone says more than is proved | "for every α' as at the beginning of this section" | v6 |
| 10. 6.4: fields of the numerical examples not given | R_1, R_2, the three parabolas and the nine monomials written out; final coefficients in hp_*.json | v6 |
| 11. 2.5: N≥C_0ρ refers to other coordinates | said so (element of G_3 with coefficients O(d),O(d),O(d²)) | v6 |
| 12. (F2): the disc ℛ_0 for α≠α_0 | ℛ_0(α), bounded by the corresponding arc of the separatrix w_2 of u_α | v6 |
| 13. (S2), (S3) presuppose that i, i' are topological saddles | "exactly four sectors, all hyperbolic" is part of (S1) (also R4) | v5 |
| 14. "connection": a singular point would be one | "nonconstant orbit" | v6 |
| 15. after (2.11): "polynomial in c with smooth coefficients" | "smooth functions of (X,c,d,e)" | v6 |
| 16. 6.1: δ_0 missing in the order of choices | δ_0(l) first; d small also in terms of δ_0 | v6 |

## R8 (changes v4→v5): 0 FATAL, 0 GAP, 4 MINOR. All mathematical changes judged correct; Lemma 9 (1), Prop. 5 (1) (Brouwer), 2.1 (block triangular matrix), 1.5, inverse maps in (4.1) re-derived.
| issue | change | in |
|---|---|---|
| Figure 2 (a): L_1, L_1^q drawn partly above Π_1 | separatrices drawn as arcs of the parabolas y=c x(x−1) with their tangent direction, larger E_1; the program asserts the side along the whole arc; caption says so | v6 |
| Figure 3: arc w³ farther from E than x_1 | moved closer to E | v6 |
| Prop. 5 (1): the condition "four hyperbolic sectors" of (S1) not mentioned | clause added (I, I' are hyperbolic saddles) | v6 |
| section 0: H_0(O)=Õ is automatic only if the representative of the germ is chosen small before **H** is given | said so (representative on a neighbourhood in which O is the only singular point of v_0, Lemma 2 for α=0) | v6 |
| optional: Lemma 9 (4) "no orbit tends to it in both time directions"; wording of the last remark in 6.6 | "no orbit that stays near it"; remark reworded | v6 |

## Changes made on the author's own initiative after v2 was frozen
- Prop. 5 (4): reversed-time levels written out, reason why replacing the reference levels η, η/2 by η+𝓔, η/2+𝓔 is harmless (Lipschitz dependence). (v3)
- 6.1: order of the smallness choices. 6.4: Lemma 10 is checked symbolically for all l_i>0. 6.5: attribution of the "hidden connections" corrected; citation check. Title and wording of the idea paragraph. (v3)
- 1.5: direct proof that the zeros occurring in Lemma 9 have no elliptic sectors (replaces the citation of Andreev's classification). Section 4: direct proof of (4.1). 6.3: at the points of 𝐓' with three invariant parabolas the exponents are exactly the ratios in (3.2) (exact check). New check `code/check_graph.py` (cyclic orders, corners, faces, closed walks, time reversal). (v4)

## R10 (reproduction of the computations, citations; report 19:17 UTC)

Result: every command of the README runs with the stored output; every number of section 6 reproduced, both tables of 6.4 also with programs of the referee; no wrong formula, number or citation in solution.md; 37 single deliberate errors, 29 noticed by the programs. 1 wrong number (README), 3 misleading statements, 13 MINOR.

| no. | point | answer |
|---|---|---|
| 1 | README: PDF has 30 pages, not 29 | corrected (already at 18:4x UTC, after the copy for R10 was made) |
| 2 | the character check of build_typst.py is weaker than the README says and cannot fail | program made strict: frequency of every character, number of hats, tildes, bars, dots, and the order of all decimal numbers; any difference gives exit code 1. The ten exponents typed with a hyphen now have a minus sign; the check passes without differences. The two deliberate errors of R10 (tilde set as hat, two table values exchanged) are now noticed (tested). README reworded |
| 3 | check_algebra.py does not cover "all displayed formulas" | the missing ones added: invariance criterion n_p, n_q in (2.6), (2.7) for all c; Ξ'=−(Σl_j)/l_i in Lemma 11; level formulas (a)–(c) of Prop. 5 (2); also the change of coordinates in the proof of (4.1). In 6.4 the covered formulas are now listed explicitly |
| 4 | rank statement of Lemma 1 only for the example | now symbolically for all l_i>0 (minor 4L(p_1²−4Lp_2) and p_1²−4Lp_2=(2Lc_2+p_1)²−4L·G(c_2)>0), with arbitrary degree 2 terms in the third vector |
| 5 | check_triangles.py for d=0.1, 0.02 | README completed |
| 6 | exchange of data through /tmp | removed; check_triangles.py computes the double eye itself |
| 7 | l_3=1.7 as binary number | decimals are now taken exactly (hidden_pair.py); runs with 17/10 repeated |
| 8 | exit code 0 without convergence | assertions on residuals and on the statements of the tables in check_double_eye.py, check_triangles.py, run_hidden_pair.py; the last one also prints the predicted values |
| 9 | cyclic order at q | asserted for two explicit examples in make_figures2.py; the enumeration itself uses only neighbours (remark in check_T_combos.py) |
| 10 | antisaddles in check_example.py, check_three_parabolas.py | asserted: multiplicity 4 at p, q, two simple antisaddles, one in each face; one antisaddle in each of the four discs in all ten examples |
| 11 | sign of the determinant | text: ±2774, the sign depends on the order of rows and columns; absolute value asserted |
| 12 | "exact" | reworded in 6.4, README and the programs: identities exact, signs with 30–40 digits |
| 13 | line "finished" | log regenerated |
| 14 | commands overwrite the stored logs | note in the README |
| 15 | "prints PASS/FAIL" | README corrected |
| 16 | docstrings | corrected; orientations are now checked in check_graph.py |
| 17 | assertions that cannot fail | removed |
| – | [I] only comparable with my transcript | original page of the publisher saved in sources/fi2025_springer (19:25 UTC); same abstract, vol. 30 (2025), no. 4, 618–627 |

## R9 (complete reading of v6; report 19:35 UTC): 0 FATAL, 0 GAP, 5 MINOR. Theorem (i), (ii), (iii): correct, proofs complete.

Every point was checked by the author before the text was changed; all five are justified.

| no. | point | answer |
|---|---|---|
| 1 | 3.2: no reason for "the index inside Γ_f is +1" | added: index formula of 3.3; the vertices are hyperbolic saddles and h_v=1, because no orbit in Φ_f tends to a vertex |
| 2 | (F2): ℛ_0(α)⊂int 𝒦 used without reason | added: at α_0 orbits crossing 𝒦 tend to γ, but ω(w_2)≠γ, so w_2 and Ω (or ζ) are in int 𝒦; the inclusion persists |
| 3 | Lemma 2 for α=0 at the point O | "a point ≠O" |
| 4 | Idea: winding onto γ' | "(onto γ' in negative time)" |
| 5 | letters with two meanings | contact numbers E_i → ξ_i (text, Figure 2, programs), saddles A_i of Lemmas 8, 9 → V_i, spaces of 1-jets 𝔅_p → 𝔍_p; index of notation completed |
| report, section 6 | sentence that the base point moves with the family | paragraph "In the words of the question" after the Theorem |
| report, section 8 | ten suggestions for readability | followed: purpose of (2.4); meaning of c at p and q; table for Lemma 4; where "no elliptic sectors" is used; plan of Lemma 9 (4), (5); count of the parameters in 3.5; K_k is the cofactor and j_k a Melnikov integral in Lemma 10; levels of w, w_2, w', w'_2 for l=(3,1,4) in Prop. 5 (recomputed exactly, now also in check_algebra.py); meaning of the sign of ε in 4.3; order of the choices at the end of section 5 |
| report, section 10 | quotations and bibliographic data not verifiable for R9 | checked by R10 and by the author against the saved sources |

## R11 (changes v6→v7 and new item 5 of 6.4; final report 21:11 UTC): 0 FATAL, 0 GAP, 7 MINOR; the revised item 5 (after the answers below; `v7/item5.md`) was checked, too: CORRECT (afterwards only ε_5 was added to the list of the values confirmed by the second program). All 36 changes CORRECT (two of them after the repairs M1, M2); Theorem unchanged.

| no. | point | answer |
|---|---|---|
| M1 | Prop. 5 (4), example in reversed time: w', w'_2 used before their definition | defined there ("the incoming separatrix w' of I' along S_2→I'", "the other one, w'_2 along S_1→I'"); w, w_2, w', w'_2 added to the index of notation |
| M2 | 6.4 item 1: only the first symmetry of Lemma 4 was in check_algebra.py | exact asserts added: (n_p,n_q)→(−n_q,−n_p) for (x,t)→(d−x,−t); (n_p(c),n_q(c))→(−n_p(−c),−n_q(−c)) for y→−y; change of the sign of h˙_i under both; log regenerated, ALL CHECKS PASSED |
| M3 | old names A_i in a message of check_algebra.py | V_3,V_2,V_1 |
| M4 | item 5: φ(α_0) in (b) is 1.9863, not 1.9862 | the preliminary text was made from rounded logarithms; the final one uses the full-precision data of sp_b.json |
| M5 | item 5: ε is neglected, too, in the approximation | added: "and if ε is neglected against the distances from E at the earlier turns" |
| M6 | item 5: α_0∈Σ needs also w_2, w'_2, which the program does not follow | first sentence reworded; test added to the second program (`verify_sparkling.py <tag> sigma`): w_2, w'_2 are trapped in f_23, f_12 in both examples |
| M7 | item 5: number of bits, "exponents", the nine parameters of (b), names of the logs | "at most 620 and 800 bits"; "ln λ(γ), ln λ(γ')"; nine orthonormal directions named; logs and data named, log of the second program stored as `code/verify_sparkling.log` |
| not verified there | value for n=8 in (b), not yet known | predicted by R11: 371.90 (up to 0.01); result of the run: 371.900040 |
| not verified there | completeness of the list of changes | the list was produced mechanically (scripts/freeze_v7.sh, word diff of the two frozen files) and checked with a second diff algorithm (difflib): all 231 changed word blocks between v6 and v7 occur in it |
| not verified there | item numbers of the definition in [GI] | compared with the saved source by R5, R6 and the author |

## R12 (final audit of the deliverables with v8; report 21:42 UTC): 0 FATAL, 0 GAP, 22 MINOR. No issue concerns the Theorem, a lemma, a proposition or a proof.

Every point was compared with the files by the author; all 22 are justified. The repaired text is v9.

| no. | point | answer |
|---|---|---|
| M1 | "computations reproduced from a clean copy by R10" is true only for the state of 18:37 UTC | README, SUMMARY, status.json: state of 18:37 UTC; what R12 repeated and what not; item 5 checked by R11 with own programs. The long runs (local_model.py, run_sparkling.py) were repeated by the author once in a clean copy (result in SUMMARY) |
| M2 | README lists proved statements under "numerical illustration only" | "Proved, and in addition tested numerically in examples (the tests are not used in the proof)" |
| M3 | "no referee found a false statement" | README, SUMMARY, RESPONSE_round1: no error that affects the proof; the two literally wrong statements are named (Lemma 11 of v1, Lemma 2 of v6) |
| M4 | headline of status.json: l_i>0 and the meaning of "open" missing | both added |
| M5 | the version of item 5 seen by R11 did not contain ε_5 | said in SUMMARY and in the title of the section R11 above |
| M6 | log of the second program: two runs added, two command lines changed | the text names ε_2, ε'_2 of (b) too; the log now shows the command lines that were really used |
| M7 | 37 deliberate errors, not 36 | corrected |
| M8 | list of the instructions of the referees incomplete, those of R1–R3 missing | `v1/BRIEF_R1_R2_R3.md` added (copied word for word from the record of the session); list completed; the two things R11 read in addition are named |
| M9 | "v6 = final text up to wording", "three entries", "only … numerical illustration" | reworded in SUMMARY and status.json; one entry |
| M10 | column R5 of the table | "Theorem (ii), Lemma 1", "Lemma 3, repairs", "Lemma 6" |
| M11 | times of R5 and R6 | 17:43, 18:46 |
| M12 | what build_typst.py compares | README: a second setting without contents, page numbers and hyphenation; the delivered PDF of v8 was compared by R12 directly |
| M13–M15 | OVERVIEW: continuity at α=0; "contracting on the whole gate"; w' not defined | reworded as proposed |
| M16 | 6.4, item 4: "gate", bound η/l_2 | "bound η/l_2"; the condition is written out: w passes between E and I iff the number is larger (η_b>η in the proof of Proposition 5) |
| M17 | labels of TeX sources as references | [GI, Definition 2.11], [IKS, Lemma 5]; the numbers were found in the PDF files of these arXiv versions (`sources/gi2018_pdf`, `sources/iks2018_pdf`); the references say so |
| L1, L2 | figures between a text and its formula | figures and captions are set between two lines, the captions in smaller type |
| L3 | letters in the figures too small | all three figures redrawn for the width of the page (letters about 8.6 pt, indices 6 pt) |
| L4 | labels in Figures 1 and 3 | E_1,…,E_4 marked in Figure 1 (c); the arcs of w are called w (1), w (2), w (3) and explained in the caption; the captions now explain colours, dots, squares and arrows |
| L5 | table header after a page break; indentation after tables | header repeated; tables and paragraphs that belong to an item are indented (in solution.md, too) |
| point 5 of the report | ten places that will be misunderstood | 1: M17. 2: principal part and explicit family in the README. 3: γ, γ', λ, A_1, A_2 and the quotient of the numbers of connections explained in the README. 4: M2. 5–7: M13–M15. 8: meaning of condition (B) in words; "a, b, a' are real numbers". 9: residues, exponents, relative density explained in "Idea". 10: 6.6 reworded |

## R13 (complete reading of v9 by an audit of hypotheses, quantifiers and dependencies; report 22:48 UTC): 0 FATAL, 0 GAP, 8 MINOR. Theorem (i), (ii), (iii) and every numbered statement: correct, proofs complete; the question of task.md is answered affirmatively with k=12.

Every point was compared with the text by the author; all eight are justified. None changes a statement. The repaired text is v10 (`v10/diff_v9_v10.txt` shows every changed word).

| no. | point | answer |
|---|---|---|
| M1 | Lemma 2, α=0: "the same analysis" gives at least one separatrix in each arc, not exactly one | reason added: η_1, η_2 are N times smooth functions of (θ,N), so dθ/d ln N is strictly decreasing in θ on each arc; two orbits in one arc would move apart exponentially for N→0; all other orbits leave U_0. (Only the index −2 of v_0 is used later.) |
| M2 | 2.5: the bound \|e\|≤C_3d is supposed before it is known for e_T(d) | "Consider (d,e) small"; the bound N≥C_0ρ at \|X\|=X_0 now follows from ρ(α)=O(d), which holds for all small (d,e) by Lemma 5; 𝐓 is described by the zeros of Δ near (0,0) |
| M3 | Prop. 2: total multiplicity ≤4 near p and near q for the nearby fields is not contained in Prop. 1 | "the multiplicity is semicontinuous; proof as in Lemma 3 with 4 in place of 10" |
| M4 | Theorem (ii): meaning of "open subset of 𝔉" | said in (ii): families on B×B', C^6-topology, m taken at (α_*,O_*); the perturbation in the proof is written in the coordinates of (A) at O_* |
| M5 | 6.6: "m is not a complete invariant" is not proved | "It is not claimed that m is a complete invariant" |
| M6 | "Idea", README: not all parameters near 𝐓 split p and q into triangles | "for suitable parameters" in both places |
| M7 | README, line 5: the first round did find missing arguments | reworded: no error that affects the proof; seven arguments missing in v1 were added in v2; no gap found since then |
| M8 | "Idea", README: which number is divided by which | said in both places: the number for γ' divided by the number for γ |
| part B, item 25 | Lemma 7: why no part of Sk is attached to the limit curve from outside (true, short form in the text) | reason added in brackets |
| part D | `solution.md` differs from the frozen source in some bytes | intended: `solution.md` is the source with backslashes before _ and * and with blank lines, so that Markdown viewers show it correctly; the README says so now |

Not verified by R13 because the files were not named in its instructions: the numbers of 6.4 against the logs (compared by R10, R11 and R12), quotations and numbering of [IKS] and the literature (R10, R12: compared with the saved sources; the search for newer work was made by the author only).

## R14 (changes v9→v10, short statements, PDF at the changed places; report 23:04 UTC): 0 FATAL, 0 GAP, 6 MINOR. All changed mathematical passages correct, reasons sufficient, no circular use of (2.9); all eight points of R13 answered.

Every point was compared with the files by the author; all six are justified. None changes a statement. The repaired text is v11 (`v11/diff_v10_v11.txt` shows every changed word).

| no. | point | answer |
|---|---|---|
| 1 | Lemma 2, α=0: "strictly decreasing in θ" is less than the next sentence uses | "the derivative of dθ/d ln N with respect to θ is less than a fixed negative constant for small N" (it tends to (b/a)', which is negative on the closed arcs) |
| 2 | 6.5: "these authors" is ambiguous, and the publications were judged by their titles only | "of the six authors named above that are listed in Semantic Scholar"; "no title points to this question" |
| 3 | SUMMARY: "two of these only the README" | "one of these only the README" (M7; M8 concerned the text, too) |
| 4 | SUMMARY: "the changes of the text after v6" | "from v6 to v9" |
| 5 | README: "they saw only the written files named in their instructions" is stronger than SUMMARY, which names an exception | reworded, with a reference to SUMMARY; SUMMARY names the two small exceptions (R11, R14) |
| 6 | README, SUMMARY, status.json: description of v10 incomplete (reason in Lemma 7, sentence on the literature search, check of the changes, addendum of R13) | all four are named now |
| section 8 | is the old wording of M6 and M8 left in `OVERVIEW.md`? | no: it speaks of the small triangles only for points of 𝐓', and it gives the ratio of the numbers of sheets of 𝐁' and 𝐁 (in this order) as φ=ln λ(γ)/\|ln λ(γ')\| |

Not verified by R14 (no network): the added sentences on literature and the reference arXiv:2410.11465v2; the author opened this paper (TeX source in `sources/sing2024/`).

## R15 (complete text v11, adversarial reading with own derivations; report 31 December, 05:20 UTC): 0 FATAL, 0 GAP, 4 MINOR. All steps correct, five attacks without success.

Every point was compared with the text by the author; all four are justified. None changes a statement. The repaired text is v12 (`v12/diff_v11_v12.txt` shows every changed word).

| no. | point | answer |
|---|---|---|
| 1 | 2.2: why does each of the six half-lines carry exactly one separatrix? | reason added (the short one of R15): the angular and the radial rate have opposite signs, because n_p'G_p=G_p²·(ψ+dc)'>0 at the roots of n_p, and n_q'G_q<0 at q; so each half-line is a hyperbolic saddle in polar coordinates (identities checked with sympy, signs also with 2000 random examples) |
| 2 | 3.2: Φ_f∩Γ_{f'}=∅ gives only "disjoint or equal" | added: equal discs would have the same boundary, but the triangles have different vertices |
| 3 | 4.3 (2): the third estimate in (4.5) needs that the regular maps fix 0 for all α∈𝐃 | added, with the reason (E_1, E_2 are connections, t=0 is the separatrix of S_2) |
| 4 | 3.5 (5): Lemma 9 gives convergence only along a subsequence | "every subsequence has a further subsequence …; so, for the whole sequence, …" |

