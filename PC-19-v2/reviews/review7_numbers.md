# Review 7: numbers, tables and commands of the numerical part

Started Sun Dec 27 11:14:34 UTC 2026, written Sun Dec 27 11:44:38 UTC 2026 (`date -u`). Reviewer: AI agent, working alone, no network. Scripts and outputs: /workspace/reviews/work8/.

**Version audited.** The files were edited while I worked. All statements below were compared again with the versions of 11:33 UTC (md5: solution.md e0808b59, README.md d8db5e01, plan.md 0d5ff77c, status.json 96753d5b; copies in work8/*_snapshot4*). Text that was changed later is not covered.
**Files changed by me outside reviews/:** only solution/data/logs/check_*.txt, by run_checks.sh. One of them differs from the old copy: check_minprinciple.txt has one more line, (2b), because the script was newer than its log.

## 1. Result

- The tables in Section 4 agree with the stored data except for the points in section 3. No error changes a conclusion: I found no state at M = 4 (or K = 1) that is not LCF, and none that the text hides.
- My own code (section 2) confirms the LCF family, K or M of 9 stored states, and the absence of rotationally symmetric solutions with unequal tips.
- Must be corrected: the starting values of the two unequal branches in R3 (points 1, 2), the sentence on the three-tip map in R4b (3), the sentence "every number is reproduced by a command in README" (4), four sentences in the numerical part of README (section 4, a to d), and the wording on R15 (e).
- The third branch in R3 was added during the audit. The table agrees with the data, and my own test confirms K − 1 at three depth differences. But the stored iterations were stopped too early, and the text leaves out rejected states (point 5).

## 2. Independent checks with own code

| check | result |
|---|---|
| LCF family by own ODE shooting (own_ode.py): M at depths −0.1795, −0.4322, −0.8822, −1.4457 | 6.2514100, 5.0922349, 4.3147472, 3.9999919; agrees with the reference values used in 4.2 |
| Depths of Böhm's solutions at M = 4 | −1.44567, −3.05459, −4.67635, −6.29864, −7.92096; agrees with R3 |
| Rotationally symmetric solutions at M = 4 with unequal tips, depths −9 to 0.6 | none; agrees |
| R2: u(0) = 0.0235710380 | agrees |
| K or M from an integral identity (own_KM.py: Gauss–Bonnet on the half wedge and the field equation), not from the residual of the solver | equal tips −1.00: 0.9035908 (stored 0.9035905); −2.70: 1.0083713 (1.0083714); −4.30: 0.9992247 (0.9992243); unequal (−3.353,−2.353): 1.0094157 (1.0094160); one tip −2.0: 2.0656163 (2.0656154); necklaces q = 3, 4, 5, 6: M differs by 7e-9, 4e-7, 2e-5, 3e-4 |
| Ricci tensor of the same states by own finite differences | median relative residual 4e-7 to 1.3e-5 |
| Second unequal branch computed again with the README command | K − 1 = 0.0077093, 0.0079394, 0.0085440, 0.0094158, 0.0107912; largest difference from the stored values 4e-7 |
| R11 test, m = 1.5 and 3 | M = 4.00000000 both times (res 3e-7, 4e-7) |
| Third unequal branch at depth differences 0.70, 1.00, 1.20 (coarser grid, other starting point) | K − 1 = −0.000730, −0.000808, −0.000869; within 1 % of the stored values (point 5) |
| Factor −e^{−3π/√15} = −0.0877 and shift 1.6223 | agree |

The identity uses the stored fields, so it tests the solution and not the search. For q = 6 the difference 3e-4 is probably my quadrature.

## 3. Mismatches and corrections

**Needed**

1. **R3, first unequal branch, start** (solution.md table; plan.md, note on R3): "K = 0.904" must be **0.905**. The first states have K = 0.90462, 0.90406 (depth differences 0.1, 0.2), and extrapolation to equal tips gives 0.9048. The zero of the indicator gives 0.9049 at depth −1.005. plan.md contradicts itself here ("leaves at 0.904, stays ≤ 0.905" is possible only if it first rises, but it falls).
   The minimum 0.8487 is the smallest computed value; interpolation gives 0.8485 near T = −3.11. README and plan.md "between 0.849 and 0.905" should be **"between 0.848 and 0.905"**.
2. **R3, second unequal branch, start** (solution.md table and the two sentences below it; plan.md; README): "near depth −2.73 with K = 1.008" must be **"near depth −2.72 with K = 1.0076"**. The indicator vanishes at −2.724, where K = 1.0076; the states with depth difference 0.2 to 0.55 extrapolate to 1.0076 at −2.723. "K − 1 is never below 0.0077" becomes **0.0076**; the range is **1.0076 to 1.0129**; the ratio at the start is −0.080 (text: −0.081).
   The first two stored states (differences 0.05 and 0.10, K − 1 = 0.00814 and 0.00786) lie above this law and are not accurate to the digits given; say so or drop them.
3. **R4b, map with three tips:** "124 converged, ... all on the three curves just described" is not supported. Three of the 124 (T = −1.6, P = −2.87, −3.00, −3.08; M = 5.021, 5.016, 5.013) have residual 2·10⁻² and lie 0.24 in depth away from the nearest computed branch. I repeated the one at −3.00 on the same grids (same state, residual stays at 1.8·10⁻²) and tried finer grids (no convergence). Also, the table has five branches, not three curves.
   Proposed: "121 of them on the branches just described; the other three (T = −1.6, M between 5.01 and 5.02) have residual 2·10⁻² and were not resolved."
4. **Section 4, first paragraph:** "Every number is reproduced by a command listed in README.md" is not true. README has no command for: the later maxima of M in R4 and the ends for q = 4, 5, 6 in R9 (dd_branch.py, necklace_q*_beyond.txt); the tetrahedron and simplex values in R7 (tips3d.py); the seven grids in R3; most of the test values in 4.2 (ddwedge.py, wedge_fast.py, mt.py, near3d.py, tips3d.py); the q = 2 row of R4.
   Proposed: "The commands for the main tables are listed in README.md; the remaining numbers are in the logs in solution/data."
5. **R3, third branch (added during the audit).** All table entries, the predictions and the ranges agree with branch3.json. The values of K − 1 are confirmed by my own test (third_test.py; coarser grid, started from the equal-tip state, more iterations):

   | depth difference, shift of the mean depth | K − 1, own | K − 1, stored | residual, own | residual, stored |
   |---|---|---|---|---|
   | 0.70, −0.08 | −0.000559 | −0.000557 | 8.1·10⁻⁵ | 8.3·10⁻⁵ |
   | 0.70, 0 | −0.000730 | −0.000730 | 6.2·10⁻⁵ | 7.6·10⁻⁵ |
   | 0.70, +0.08 | −0.000917 | −0.000916 | 8.0·10⁻⁵ | 8.6·10⁻⁵ |
   | 1.00, 0 | −0.000808 | −0.000812 | 6.1·10⁻⁵ | 11.0·10⁻⁵ |
   | 1.20, −0.08 | −0.000728 | −0.000732 | 9.7·10⁻⁵ | 15.0·10⁻⁵ |
   | 1.20, 0 | −0.000869 | −0.000874 | 6.2·10⁻⁵ | 14.2·10⁻⁵ |
   | 1.20, +0.08 | −0.001010 | −0.001014 | 8.7·10⁻⁵ | 14.3·10⁻⁵ |

   The minimum of my residuals is at +0.002 (difference 0.70, K − 1 = −0.000735) and +0.007 (difference 1.20, K − 1 = −0.000882); scaling predicts −0.000750 and −0.000886.
   Two things must be added to the text.
   (a) *The stored residuals are not fully minimised.* The solver stops when one step changes the fields by less than 10⁻⁴ and lowers the residual by less than 10 %; in this flat region that is too early. With more iterations the residual on the coarser grid is 6·10⁻⁵ at all three differences, and it grows by 29 to 57 % when both tips are moved by 0.08. The stored one on the same grid grows with the difference up to 2.8·10⁻⁴, and changes only by 10 to 14 % (difference 0.7) and 1 to 6 % (1.2) when the tips are moved. The growth on the finer grid (4·10⁻⁵ to 1.6·10⁻⁴) probably has the same cause; I did not test it. So the sentences "the minimum is shallow", "4·10⁻⁵ to 1.6·10⁻⁴" and "only by 5 to 50 %" describe unfinished iterations. K − 1 at fixed depths changes by less than 1 %, so the conclusion stays.
   Best: run the third branch again with a stricter stopping rule. Otherwise write: "The iterations were stopped before the residual was fully minimised; at fixed depths this changes K − 1 by less than 1 % (tested on the coarser grid at differences 0.7, 1.0, 1.2)."
   (b) *Rejected states.* On the finer grid the state with difference 0.55 was rejected, on the coarser grid those with 0.55, 1.4, 1.6, 1.8 and 2.6, because the residual was not smallest in the middle. The text only says that differences above 2.3 were not resolved. The finer grid was used up to 1.8 only.

**Small**

6. 4.2, wedge_fast.py: "to 10⁻⁶" should be 2·10⁻⁶ (largest difference 1.9·10⁻⁶).
7. 4.2, mt.py: "4.8387707" is not in the data (mt_sym3.pkl: 4.8387709; log.md: 4.8387708). Write 4.838771 for both codes.
8. R3: "the residuals are below 1.5·10⁻⁴": the largest is 1.5005·10⁻⁴, on the first branch. Write "at most 1.5·10⁻⁴" (second branch: below 10⁻⁴).
9. R4, row q = 2: the minimum 3.9327 is at depth −1.99, not −2.00.
10. R7, tetrahedron: "4·10⁻² at the end" is 4.5 to 4.8·10⁻²; 4.4 has 5·10⁻². Use 5·10⁻².
11. R2: "N_max ≈ 0.665 √(k−1) for k → 1": the last computed ratio is 0.6639 at k = 1.019 and it still rises (limit perhaps 0.668). Write "N_max/√(k−1) = 0.664 at k = 1.019, still rising slowly". The run also changes twice to another member of the sequence of solutions (between k = 1.27 and 1.21, and between 1.135 and 1.075); the text does not say so.
12. R4b, branch B with P deeper: deep_table.py also prints a second minimum M = 5.0325 near (−2.16,−2.30), res 3·10⁻⁴, on the coarse grid. It is at the level of the grid error (0.007 there). Mention it or remove it from the output.
13. plan.md item 8: the repair that review 5 required was the behaviour of P near the axis of the cone (F1). The lemma on degenerate critical points (F2) was an optional sharpening.
14. README, Sources: Prop. 2.8 of He–Petersen–Wylie is missing; Section 5 says it is used. Otherwise the two lists agree (20 arXiv numbers in both).
15. Stale: status.json ("updated" 11:11:32, third branch "is being computed", no Proposition 6); README "Review 8 ... running" and plan.md R14 "review 8 running" (review8_prop6.md is dated 11:33:04).

## 4. Overclaims and missing caveats, with proposed wording

**README, "What is only numerical evidence"**

a. "unequal tips do not go lower". This was tested for three tips (depths to about −4) and for four tips (starting depths to −1.6). For five tips it was not tested; for six only in the search with K = 3.
   Proposed: "for three and four tips, unequal depths did not give lower values".
b. "the same holds for every fibre dimension tested (1.05 ≤ m ≤ 6)". For m ≠ 2 only equal tips with q = 3 and 4 were computed.
   Proposed: "for three and four equal tips the minimum of M hardly changes at the other fibre dimensions tested (12 and 8 values of m between 1.05 and 6)".
c. "need M ≥ 4.839". The minimum is 4.83877. Proposed: "need M ≥ about 4.8388, 5.4690, 5.8845, 6.1654".
d. "At M = 4 at most 2.066 equal tips fit on a circle" (also Section 4, "In words"). Proposed: add "on the family that was followed".

**R15 and λ > 0**

e. README, Limitations, and plan.md R15: "the same argument gives nothing where λu² > μ". Review 6 (R3) called this too strong. Proposed: "the argument can fail where λu² > μ".

**Proposition 6** (not in my task; from review 8, point P1)

f. README item 5, last sentence ("are not a starting point"), and plan.md R14 ("cannot be removed by a small change near the circle") have the same problem as the paragraph after Proposition 6 in solution.md. Proposed: "are not limits of smooth solutions in this sense".

**Section 4**

g. R11: "for every m between 1.05 and 6" should be "for every value of m tested".
h. R9: "M settles near". At the last states M still changes, for example 5.083, 5.069, 5.060 on the run with equal depths, whose two depths have already separated. Proposed: "at the last states M is 6.07, 4.94, ..., still changing in the second decimal".
i. R1: only ℓ = 2 was computed, at depths −4.0 to 1.2; larger ℓ follow because f'/f increases with ℓ (script header). The margin is small at M = 7.5 (0.031). R10: only ℓ = 2 and 3 were computed; the sentence "no zero mode" needs the same argument for ℓ ≥ 4.
j. R5: the number of starts is not given, and the logs do not contain it for the unfinished seeds. The README command prints non-LCF states with M down to 4.761 from the first pass; after refinement these are 4.868 to 4.991. Without a warning a reader will take them for states below 4.8388. plan.md "every converged circle-symmetric state with M < 4.8 is LCF" is true only after refinement.
k. R13: the runs at M = 7 are left out (97 starts: 25 homogeneous, 59 LCF, 12 not converged, 1 unclear with res 2.5·10⁻²), and one unclear state at M = 7.6 (res 2.8·10⁻²). The 13 hits at M = 7.6 have residual 7·10⁻³ to 1.3·10⁻². In the refinement M moved from 5.72 to 5.40 and from 6.24 to 5.77; the second stopped at res 2.9·10⁻³.
l. 4.2, verify_full.py: only medians are given. The largest relative residuals at the four minima are 3·10⁻⁵, 2·10⁻⁴, 1.5·10⁻³, 2.7·10⁻³.
m. R4: φ_ring is given for q = 3, 4, 5 only. For q = 6 the branch point was not located; say so.
n. Section 1, "What these statements do not say": "Section 4 gives floating-point evidence about the first kind". This evidence (R9) covers only circle symmetry with the tips on the axis. Add that.

**Status and history**

o. status.json: "all followed families miss the physical coupling" should be "all followed non-LCF families". Headline (4) should name the hypotheses: pieces with conical points and conical ends, correction small at every scale.
p. README, "The accepted package proves the LCF classification and existence for n ≥ 4". The package itself calls the existence part "argued" (unrefereed analytic matching and degree argument) and the classification "computer-assisted". Use its words.
q. README, Review status: the repairs after review 6 were read again by review 8. I found no later reading of the repairs after review 4 (Theorem 3, Corollary 2, Proposition 4). Say so.

I found no place where floating-point evidence is called a proof. The limits of the searches (M = 4 fixed, deep tips with K = 1) are stated honestly.

## 5. Table: item / source / agrees or not

| item | source | agrees |
|---|---|---|
| 4.2 ddwedge.py, piece2d.py, near3d.py, tips3d.py, s3solve.py tests, verify_full.py medians | logs, stored states, reruns | yes |
| 4.2 wedge_fast.py, mt.py tests | logs | small differences (6, 7) |
| R1: 19 values of M, 69 depths, no kernel | modes_M.py, log | yes; caveat i |
| R2: 0.0194062, 0.0235710 | join_ode.py, own ODE | yes |
| R2: 0.665 | ring_ode.py | no (11) |
| R3: one tip per wedge, all values, K_max 2.0663 | wedge_table_lev0/1.json | yes |
| R3: two equal tips, all values | equal_deep.json, own_KM.py | yes |
| R3: first unequal branch, values along the branch | branch1.json | yes; start and minimum no (1) |
| R3: second unequal branch, values along the branch | branch2.json, rerun | yes; start no (2) |
| R3: seven grids, 0.00940 to 0.00942 | convergence.txt | yes |
| R3: third branch, table and ranges | branch3.json, branch3_lev1.json, own test | yes; omissions (5) |
| R3: LCF depths, scaling factor, ratios | lcf_unequal.py, own ODE | yes (ratio at the start −0.080) |
| R4: minima, depths, residuals, defects, later maxima, φ_ring | necklace_q*.json, *_beyond.txt, own_KM.py | yes; q = 2 depth (9) |
| R4b: table | deep_table.py, logs | yes; one line omitted (12) |
| R4b: maps, 162/124/0/4.8390 and 252/244/5/239/5.474 | mt_map3.json, mt_map4.json | counts yes; "all on the three curves" no (3) |
| R5: all counts and ranges, 2 failed refinements, 13 of 471 | search_table.py, refine_search.py | yes; caveat j |
| R7: all counts, 37 = 31 + 4 + 2, deviation 0.023, tetrahedron, simplex | logs | yes; residual (10) |
| R9: ends of the branches; 5.78, 6.20, 6.53 | deep_table.py, *_beyond.txt | yes; caveat h |
| R10: 24 values of M | bowl_modes.py | yes; caveat i |
| R11: both rows, residuals, test | fibre_q*.json, rerun of the test | yes; wording g |
| R12: all counts, refined residuals | direct_counts.py, refined_*.txt | yes |
| R13: 727 = 656+1+50+20; 245; 13 of 54; 1340/847; 12+3 | direct_counts.py, refined_r13.txt | yes; omissions k |
| README, plan, status: results of reviews 1 to 6 | reviews/ | yes; plan item 8 no (13) |
| README summaries of Theorems 1, 2, 3, 5, Corollaries 1, 2, Proposition 4 | Section 1 | yes |
| README: prior K maximum 2.0670 | prior log | yes (2.06698) |
| README and Section 5: sources | both lists | yes; Prop. 2.8 (14) |
| Scripts and data files named in README, Section 4, plan, status | directory listing | all exist |

## 6. README commands

The machine was heavily loaded (load 50 to 110) and I used one core per command, so times are upper bounds.

| command | result |
|---|---|
| run_checks.sh | exit 0, 12 scripts, all residuals 0; 96 s on 2 cores |
| num_minprinciple.py, check_uniform_num.py, check_ring_num.py, join_ode.py, bowl_modes.py, piece2d.py test | exit 0, output as in the logs |
| modes_M.py scan; ring_ode.py 2 | stopped at my limits (200 s, 170 s); the output up to there equals the logs (modes_M: M = 3 to 7.75) |
| wedge_unequal_table.py, wedge_third.py table, deep_table.py, mt_map.py summary (3 and 4), search_table.py, refine_search.py summary, direct_counts.py | exit 0, a few seconds |
| wedge_fast.py unequal | exit 0, 87 s, reproduces branch2.json |
| lcf_unequal.py 4 | exit 0, 80 s, five pairs, all equal |
| verify_full.py, q = 3 | exit 0, median 3.5·10⁻⁷, maximum 3.7·10⁻⁵ |
| fibre_necklace.py test | m = 1.5 and 3 run separately (147 s, 159 s): M = 4.00000000; m = 2 not run |
| wedge_table.py, necklace_table.py, runs of mt_branch.py, mt_map.py, wedge_third.py | not run (too long) |

Two warnings for README. (1) necklace_table.py and wedge_table.py write their states to fixed names in /workspace/solution/data, also when OUT.json is somewhere else, so these commands overwrite the stored states. (2) run_checks.sh: from reading the script, a check that crashes prints FAILED, but the exit code of the whole run stays 0; check_minprinciple.py has no exit code for a nonzero residual (the search for NONZERO in its output still finds it).

## 7. Not checked

- The proofs (Sections 2 and 3), including Proposition 6.
- The online sources; only the two lists were compared.
- The long runs: wedge_table.py, necklace_table.py, mt_branch.py deep, the maps, the random searches, tips3d.py, near3d.py, the fibre scan, wedge_third.py. For these I compared the text with the logs and stored states only.
- States on the three-tip branches in R4b and all states without circle symmetry (R7) were not tested with my own code.
- The third branch: only the table, the equal-tip state at −4.30 and the tests in point 5 (coarser grid, differences 0.7, 1.0, 1.2). The finer grid and larger differences were not tested.
- Changes made to the files after 11:33 UTC.
