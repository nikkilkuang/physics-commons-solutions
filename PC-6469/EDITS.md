# Changes to the run's files

These materials are made from a copy of the run's files taken after the end of the run. Every file from the run is unchanged except for the changes below (made by us, the submitter, with `build_pkg.py`; each replaced passage occurs exactly once in the run's file). Where the removed text is of or about the run's instructions or its tool environment, or names a path of its container, it is described instead of quoted. Added notes in the run's texts begin with "Note added in the preparation of this submission".

## Edits

### 1. `README.md`: credit to #16532
Why: the entropy comparison for thin circular rings at any radius (Prop. 4 with its Corollary) and the seed bound (3.1) are proved in the accepted Physics Commons submission #16532; they are credited to it and not claimed as new.

Before:

````
and for a thin enough circular ring around a fixed hole at fixed radius (Props. 4–6, Secs. 4.1, 4.2).
````

After:

````
and for a thin enough circular ring around a fixed hole at fixed radius (Props. 4–6, Secs. 4.1, 4.2). [Note added in the preparation of this submission: the entropy comparison for thin circular rings of any radius (Prop. 4 with its Corollary) and the seed bound (3.1) that it uses are proved in the accepted Physics Commons submission #16532 (https://github.com/OpenRSI-Foundation/physics-commons/issues/16532), for leading-order thin rings with S² spin and with co-rotating gas allowed; they are not claimed as new here. Prop. 4 is kept as a cross-check, with a wider formal range (thickness up to 1/3) and an explicit rate O(√thickness).]
````

### 2. `README.md`: credit to #16532
Why: the entropy comparison for thin circular rings at any radius (Prop. 4 with its Corollary) and the seed bound (3.1) are proved in the accepted Physics Commons submission #16532; they are credited to it and not claimed as new.

Before:

````
| leading order of the matched expansion (arXiv:0806.1954); algebra proved | → 0 like √thickness |
````

After:

````
| leading order of the matched expansion (arXiv:0806.1954); algebra proved | → 0 like √thickness (this entropy comparison at any radius: Physics Commons #16532, not new here) |
````

### 3. `README.md`: same model; files not included
Why: the run's reviewers are AI agents of the same model as the author, not independent; names files of the run that are not part of these materials.

Before:

````
`reviews/` (fresh-context reviews), `plan.md`, `log.md`.
````

After:

````
`reviews/` (fresh-context reviews by subagents of the same model, Claude Opus 5.6; not independent), `plan.md` [not included], `log.md` [not included].
````

### 4. `README.md`: count of solutions
Why: the number 2359 counts the rings and the Saturns together; the two counts are given.

Before:

````
- Numerical: S < S* for all 2359 fat rings and equilibrium Saturns inside the accuracy cut.
````

After:

````
- Numerical: S < S* for all 2359 solutions inside the accuracy cut (2051 fat rings and 308 equilibrium Saturns).
````

### 5. `README.md`: rerun spread
Why: reruns of the limit-string example differ from the values given in the README by up to about 3·10⁻⁴.

Before:

````
and Se=1.3622, S/S*=0.7457 (stored: 1.3618, 0.7455). 
````

After:

````
and Se=1.3622, S/S*=0.7457 (stored: 1.3618, 0.7455). [Note added in the preparation of this submission: reruns of the limit-string example differ from these values by about 3·10⁻⁴ in Se and 2·10⁻⁴ in S/S*: our deep review's rerun gave Se=1.36191, S/S*=0.74554, our re-run gave Se=1.36191, S/S*=0.74554 (both: first line of the new `TLIM.jsonl`).] 
````

### 6. `README.md`: credit to #16532
Why: the entropy comparison for thin circular rings at any radius (Prop. 4 with its Corollary) and the seed bound (3.1) are proved in the accepted Physics Commons submission #16532; they are credited to it and not claimed as new.

Before:

````
New here, as far as these searches show: the comparison at fixed charges for the sizes in the table and with gas; for thin circular rings the entropy comparison uniform in the radius and the result abs(Ω_ring) > 1 around arbitrary non-extremal Kerr–AdS₅ holes;
````

After:

````
New here, as far as these searches show: the comparison at fixed charges for the sizes in the table and with gas; for thin circular rings the result abs(Ω_ring) > 1 around arbitrary non-extremal Kerr–AdS₅ holes;
````

### 7. `README.md`: credit to #16532
Why: the entropy comparison for thin circular rings at any radius (Prop. 4 with its Corollary) and the seed bound (3.1) are proved in the accepted Physics Commons submission #16532; they are credited to it and not claimed as new.

Before:

````
(Ω₁ > 1 for thin circular rings, also with S² spin, follows already from arXiv:0806.1954.)
````

After:

````
(Ω₁ > 1 for thin circular rings, also with S² spin, follows already from arXiv:0806.1954.) [Note added in the preparation of this submission: not new here are the entropy comparison for thin circular rings uniform in the radius (Prop. 4 with its Corollary) and the seed bound (3.1); both are in the accepted Physics Commons submission #16532 (https://github.com/OpenRSI-Foundation/physics-commons/issues/16532), which compares leading-order thin rings with the Grey Galaxy phases at the same charges.]
````

### 8. `solution/solution.md`: statement of the question
Why: the run's statement of the question followed the wording of its instructions; it is replaced by the question as posed in the public problem statement, quoted.

Before: (not quoted) the run's one-sentence statement of the question, whose wording follows the run's instructions.

After:

````
**Question** (the problem statement of PC-6469, quoted; this sentence was changed in the preparation of this submission). "Hold the scaled energy G₅E and the two scaled angular momenta G₅J₁ and G₅J₂ fixed as Newton’s constant G₅ tends to zero. The candidate spherical-horizon phases are Kerr–AdS₅ and Grey Galaxies, in which a central hole is surrounded by gas carrying angular momentum in one or both rotation planes. Beyond the limit of horizons small compared with the AdS radius, do any equilibrium configurations with a ring horizon, a ring surrounding a spherical hole, or a radiation-dressed version of either have larger leading entropy at the same charges?"
````

### 9. `solution/solution.md`: credit to #16532
Why: the entropy comparison for thin circular rings at any radius (Prop. 4 with its Corollary) and the seed bound (3.1) are proved in the accepted Physics Commons submission #16532; they are credited to it and not claimed as new.

Before:

````
and S_ring/S*_K → 0 when the thickness goes to zero at fixed shape (Secs. 4.1, 4.2).
````

After:

````
and S_ring/S*_K → 0 when the thickness goes to zero at fixed shape (Secs. 4.1, 4.2). [Note added in the preparation of this submission: the comparison of thin circular rings with S*_K at every radius (Prop. 4 with its Corollary) and the seed bound (3.1) are proved in the accepted Physics Commons submission #16532 (https://github.com/OpenRSI-Foundation/physics-commons/issues/16532); they are not claimed as new here (see Sec. 4.2).]
````

### 10. `solution/solution.md`: credit to #16532
Why: the entropy comparison for thin circular rings at any radius (Prop. 4 with its Corollary) and the seed bound (3.1) are proved in the accepted Physics Commons submission #16532; they are credited to it and not claimed as new.

Before:

````
d𝒮/dδ = 1/T with T decreasing in a, so 𝒮 is convex with 𝒮(0)=0 and hence superadditive.
````

After:

````
d𝒮/dδ = 1/T with T decreasing in a, so 𝒮 is convex with 𝒮(0)=0 and hence superadditive. [Note added in the preparation of this submission: this lower bound by the b=0 seed with gas is the same seed bound as in the accepted Physics Commons submission #16532 (https://github.com/OpenRSI-Foundation/physics-commons/issues/16532) (there stated for J₁ ≥ 4D²/π with D = E−J₁−J₂); it is not claimed as new here.]
````

### 11. `solution/solution.md`: credit to #16532
Why: the entropy comparison for thin circular rings at any radius (Prop. 4 with its Corollary) and the seed bound (3.1) are proved in the accepted Physics Commons submission #16532; they are credited to it and not claimed as new.

Before:

````
(the ratio grows with ε at fixed R and χ) [N]. So no "ring Grey Galaxy" wins in the thin regime.
````

After:

````
(the ratio grows with ε at fixed R and χ) [N]. So no "ring Grey Galaxy" wins in the thin regime.
[Note added in the preparation of this submission: Prop. 4 with this Corollary is the thin-ring comparison of the accepted Physics Commons submission #16532 (https://github.com/OpenRSI-Foundation/physics-commons/issues/16532). That submission proves, within the leading Grey Galaxy thermodynamics and for the leading-order thin-ring charges with S² spin, that thin circular rings lie strictly below the Grey Galaxy entropy at every radius when µ < 1/30 and µ/R < 1/200 (µ as in Sec. 4.1, r₀ = 2µ), with co-rotating gas allowed on the ring. Prop. 4 and the Corollary are not claimed as new here; they are kept as a cross-check, with a wider formal range (ε ≤ 1/3) and an explicit rate O(√ε).]
````

### 12. `solution/solution.md`: local residual at the record ring
Why: the table gives medians; the largest value at the record ring is added from the stored output.

Before:

````
only to several per cent of R_ab and more, and not only at single points. 
````

After:

````
only to several per cent of R_ab and more, and not only at single points. [Note added in the preparation of this submission: the table gives medians; at the record ring `data/checks/check_local.txt` also gives the 90th percentile of Δ/4K, 0.051, and its largest value, 0.52.] 
````

### 13. `solution/solution.md`: comparison with a source
Why: a possible reason for the published point that is not reproduced (the calibration range stated in arXiv:1412.5680), and what the agreeing points test.

Before:

````
The published point lies close to the continuation of my curve A_H(J) to κ ≈ 0.50. I cannot explain this difference in κ.
````

After:

````
The published point lies close to the continuation of my curve A_H(J) to κ ≈ 0.50. I cannot explain this difference in κ. [Note added in the preparation of this submission, from our deep review (an AI agent): arXiv:1412.5680 fixed its mass calibration only down to κ̃ = 0.68 ("we were able to fix the mass at Ω̃_H/κ̃ = 1.5 for temperatures down to κ̃ = 0.68", its Sec. 3), while its ten M = 10 solutions span 0.6 ≤ κ̃ ≤ 2.0; so the coldest point may rest on a mass outside the calibrated range (an inference, not shown). The other nine points are compared at fixed (M, J), which does not test the κ labels.]
````

### 14. `solution/solution.md`: credit to #16532
Why: the entropy comparison for thin circular rings at any radius (Prop. 4 with its Corollary) and the seed bound (3.1) are proved in the accepted Physics Commons submission #16532; they are credited to it and not claimed as new.

Before:

````
for thin circular rings the entropy comparison uniform in the radius (Prop. 4), the result |Ω_ring|>1 around arbitrary non-extremal Kerr–AdS₅ holes (Prop. 5)
````

After:

````
for thin circular rings the result |Ω_ring|>1 around arbitrary non-extremal Kerr–AdS₅ holes (Prop. 5)
````

### 15. `solution/solution.md`: credit to #16532
Why: the entropy comparison for thin circular rings at any radius (Prop. 4 with its Corollary) and the seed bound (3.1) are proved in the accepted Physics Commons submission #16532; they are credited to it and not claimed as new.

Before:

````
numerical doubly spinning rings and black Saturns in AdS₅; and the limit Ω₁ → 1 as a string.
````

After:

````
numerical doubly spinning rings and black Saturns in AdS₅; and the limit Ω₁ → 1 as a string. [Note added in the preparation of this submission: not new here are the entropy comparison for thin circular rings uniform in the radius (Prop. 4 with its Corollary) and the seed bound (3.1); both are in the accepted Physics Commons submission #16532 (https://github.com/OpenRSI-Foundation/physics-commons/issues/16532) (see Sec. 4.2).]
````

### 16. `solution/data/README.txt`: folder not included
Why: describes a folder of the run that is not part of these materials.

Before: (not quoted) the line that describes the folder superseded/ (runs that no table uses, marked "DO NOT USE"), which is not included.

After:

````
(removed)
````

### 17. `reviews/review1.md`: label of the instructions
Why: a label of an intermediate step set in the run's instructions (or the word for such a step) is not published.

Before: (not quoted) two labels of intermediate steps set in the run's instructions, in the title line.

After:

````
# Review 1 ([labels removed]): referee report
````

### 18. `reviews/review1.md`: tool environment
Why: a sentence about the run's tool environment is not published.

Before: (not quoted) one sentence saying that a process listing showed the main agent's instructions.

After:

````
[Sentence removed: it describes a process listing of the run's tool environment.]
````

### 19. `reviews/review2.md`: label of the instructions
Why: a label of an intermediate step set in the run's instructions (or the word for such a step) is not published.

Before: (not quoted) a label of an intermediate step set in the run's instructions, in the title line.

After:

````
# Review 2 ([label removed]): referee report
````

### 20. `reviews/review2.md`: label of the instructions
Why: a label of an intermediate step set in the run's instructions (or the word for such a step) is not published.

Before: (not quoted) the word for an intermediate step set in the run's instructions, in the heading of finding F9.

After:

````
### F9 - should fix - the [word removed] statement itself is never written down
````

### 21. `reviews/review2.md`: label of the instructions
Why: a label of an intermediate step set in the run's instructions (or the word for such a step) is not published.

Before: (not quoted) the same word, in the heading of Section 5.

After:

````
## 5. Does the text support the [word removed]?
````

### 22. `reviews/review2.md`: quotation of the instructions
Why: a quotation of the run's instructions is not published.

Before: (not quoted) one line that quotes the run's instructions (the description of an intermediate step).

After:

````
[Quotation of the run's instructions removed.]
````

### 23. `reviews/review3.md`: label of the instructions
Why: a label of an intermediate step set in the run's instructions (or the word for such a step) is not published.

Before: (not quoted) a label of an intermediate step set in the run's instructions, in the title line.

After:

````
# Review 3 ([label removed]): independent referee report
````

### 24. `reviews/review3.md`: label of the instructions
Why: a label of an intermediate step set in the run's instructions (or the word for such a step) is not published.

Before: (not quoted) the same label, in the first sentence of the verdict.

After:

````
**[label removed] passes after the listed fixes.**
````

### 25. `reviews/review3.md`: label of the instructions
Why: a label of an intermediate step set in the run's instructions (or the word for such a step) is not published.

Before: (not quoted) the word for an intermediate step set in the run's instructions, in a table row on finding F9.

After:

````
| F9 [word removed] statement |
````

### 26. `reviews/review5a_final.md`: label of the instructions
Why: a label of an intermediate step set in the run's instructions (or the word for such a step) is not published.

Before: (not quoted) a label of an intermediate step set in the run's instructions, quoted as a tag of two headings.

After:

````
"([label removed])" in the headings of Secs. 4 and 5 is an internal tag.
````

## Renamed files

Three review reports of the run had file names that held labels of intermediate steps set in the run's instructions. They are renamed `reviews/review1.md`, `reviews/review2.md` and `reviews/review3.md` (in the order of the run), and every mention of the old names in the shipped files under `reviews/` is replaced by the new names. Their sha256 (of the run's files, unchanged by the renaming) are in `build_info` of our working folder; the contents are those of the run apart from the edits above and below.

## The review folder

Each of the 15 reports in `reviews/` (apart from `reviews/README.md`, which is ours) starts with the header line

````
> AI review by a fresh-context subagent of the same model as the author (Claude Opus 5.6), written during the run; not independent, not human. (Header added by the submitter; the changes to this file are listed in `EDITS.md`.)
````

In every shipped file under `reviews/` (reports, the referees' scripts and their outputs) every absolute path of the run's container working folder is replaced by the path relative to that folder, which is the root of these materials (where the folder is named alone: "the run folder" in the reports, "." in the scripts); the home folder of the container is written "~" and its temporary folders "<tmp>" (two mentions of a temporary folder in the reports as "a temporary folder"). Number of replaced places per file (paths and the renamed report names together):

- `reviews/review1.md`: 1
- `reviews/review1_scripts/bigholes.py`: 1
- `reviews/review1_scripts/corner.py`: 1
- `reviews/review1_scripts/de_chi.py`: 1
- `reviews/review1_scripts/dig.py`: 2
- `reviews/review1_scripts/fix_report.py`: 2
- `reviews/review1_scripts/fix_report2.py`: 2
- `reviews/review1_scripts/foldcheck.py`: 1
- `reviews/review1_scripts/helical3.py`: 1
- `reviews/review1_scripts/helical_ads.py`: 1
- `reviews/review1_scripts/helical_ads2.py`: 1
- `reviews/review1_scripts/m10.py`: 2
- `reviews/review1_scripts/m10b.py`: 2
- `reviews/review1_scripts/membrane.py`: 1
- `reviews/review1_scripts/phi5.py`: 2
- `reviews/review1_scripts/phi5b.py`: 2
- `reviews/review1_scripts/prox.py`: 1
- `reviews/review1_scripts/radii.py`: 2
- `reviews/review1_scripts/rank4.py`: 1
- `reviews/review1_scripts/saturn_mp.py`: 1
- `reviews/review1_scripts/sstar_check.py`: 1
- `reviews/review2.md`: 3
- `reviews/review2_scripts/t8_largeR.py`: 2
- `reviews/review2_scripts/t9_micro.py`: 1
- `reviews/review3.md`: 7
- `reviews/review3_scripts/code_snapshot/check_folds.py`: 1
- `reviews/review3_scripts/code_snapshot/check_text_numbers.py`: 1
- `reviews/review3_scripts/code_snapshot/digitize_1412.py`: 2
- `reviews/review3_scripts/code_snapshot/first_ring.py`: 1
- `reviews/review3_scripts/code_snapshot/ringgeom.py`: 1
- `reviews/review3_scripts/r3_02_sstar.py`: 1
- `reviews/review3_scripts/r3_03_lemma45.py`: 1
- `reviews/review3_scripts/r3_04_prop4.py`: 1
- `reviews/review3_scripts/r3_06_saturn.py`: 1
- `reviews/review3_scripts/r3_07_lemma5b.py`: 1
- `reviews/review3_scripts/r3_11_helical.py`: 1
- `reviews/review3_scripts/r3_14_data_coverage.py`: 2
- `reviews/review3_scripts/r3_15_helical_entropy.py`: 1
- `reviews/review3_scripts/r3_16_axis.py`: 1
- `reviews/review3_scripts/r3_20_coverage_ranges.py`: 1
- `reviews/review3_scripts/r3_21_helical_asymptotics.py`: 1
- `reviews/review3_scripts/r3_23_cache_readonly.py`: 1
- `reviews/review3_scripts/rerun_check_cold_lemma.log`: 1
- `reviews/review3_scripts/rerun_gg_entropy.log`: 1
- `reviews/review4a_analysis.md`: 8
- `reviews/review4b_numerics.md`: 3
- `reviews/review5a_final.md`: 2
- `reviews/review5a_scripts/c10_saturn_fold.py`: 1
- `reviews/review5a_scripts/c11_cold_two_spin.py`: 1
- `reviews/review5a_scripts/c14_cold_end_gap.py`: 1
- `reviews/review5a_scripts/c15_limit_vs_finite.py`: 2
- `reviews/review5a_scripts/c16_counts.py`: 1
- `reviews/review5a_scripts/c18_strut_cold.py`: 2
- `reviews/review5a_scripts/c19_strut_two_spin.py`: 2
- `reviews/review5a_scripts/c21_rms.py`: 1
- `reviews/review5a_scripts/c2_strut_data.py`: 1
- `reviews/review5a_scripts/c4_rows.py`: 1
- `reviews/review5a_scripts/c5_saturn_lines.py`: 1
- `reviews/review5a_scripts/c6_margins.py`: 1
- `reviews/review5a_scripts/c7_sup_extrapolation.py`: 1
- `reviews/review5a_scripts/c8_merger_fits.py`: 1
- `reviews/review5a_scripts/c9_monotone_J.py`: 1
- `reviews/review5a_scripts/sstar_own.py`: 1
- `reviews/review5b_final.md`: 2
- `reviews/review5b_scripts/approach.py`: 1
- `reviews/review5b_scripts/axes_own.py`: 1
- `reviews/review5b_scripts/axes_rings.py`: 1
- `reviews/review5b_scripts/check_ratio.py`: 1
- `reviews/review5b_scripts/check_sat.py`: 1
- `reviews/review5b_scripts/check_sol.py`: 1
- `reviews/review5b_scripts/check_sol_rf.py`: 1
- `reviews/review5b_scripts/claims.py`: 2
- `reviews/review5b_scripts/cold.sh`: 2
- `reviews/review5b_scripts/conv.sh`: 1
- `reviews/review5b_scripts/corner.py`: 1
- `reviews/review5b_scripts/firstlaw_own.py`: 1
- `reviews/review5b_scripts/kap_eps.py`: 1
- `reviews/review5b_scripts/last.sh`: 2
- `reviews/review5b_scripts/limit_cut.py`: 1
- `reviews/review5b_scripts/limit_own.py`: 1
- `reviews/review5b_scripts/m10_own.py`: 2
- `reviews/review5b_scripts/maxima.py`: 1
- `reviews/review5b_scripts/merger12.py`: 1
- `reviews/review5b_scripts/out_ratio.txt`: 16
- `reviews/review5b_scripts/out_sol1.txt`: 4
- `reviews/review5b_scripts/refine.sh`: 3
- `reviews/review5b_scripts/s9_theirs.py`: 2
- `reviews/review5b_scripts/sat_conv.py`: 1
- `reviews/review5b_scripts/sat_res.py`: 2
- `reviews/review5b_scripts/sat_theirs.py`: 2
- `reviews/review5b_scripts/satmargin.py`: 1
- `reviews/review5b_scripts/seq.py`: 1
- `reviews/review5b_scripts/tables_check.py`: 1
- `reviews/review5b_scripts/xi_sat.py`: 3
- `reviews/review6a_recheck.md`: 2
- `reviews/review6a_scripts/cmp.py`: 2
- `reviews/review6a_scripts/corner.py`: 3
- `reviews/review6a_scripts/fits.py`: 1
- `reviews/review6a_scripts/m1.py`: 2
- `reviews/review6a_scripts/scan.py`: 1
- `reviews/review6b_recheck.md`: 4
- `reviews/review6b_scripts/closure_new.py`: 1
- `reviews/review6b_scripts/closure_sat.py`: 1
- `reviews/review6b_scripts/counts.py`: 2
- `reviews/review6b_scripts/flatcoef.py`: 3
- `reviews/review6b_scripts/merger_exact.py`: 2
- `reviews/review6b_scripts/merger_own2.py`: 1
- `reviews/review6b_scripts/superseded.py`: 3
- `reviews/review6b_scripts/texttables.py`: 1
- `reviews/review7_fixes.md`: 4
- `reviews/review7_scripts/counts.py`: 1
- `reviews/review7_scripts/coverage.py`: 2
- `reviews/review7_scripts/cycles.py`: 2
- `reviews/review7_scripts/excl.py`: 2
- `reviews/review7_scripts/interp.py`: 2
- `reviews/review7_scripts/loopkind.py`: 1
- `reviews/review7_scripts/loops.py`: 1
- `reviews/review7_scripts/marks.py`: 2
- `reviews/review7_scripts/strings_vs_rings.py`: 2
- `reviews/review8_firstlaw.md`: 5
- `reviews/review8_scripts/details.py`: 1
- `reviews/review8_scripts/diff_overlap.py`: 1
- `reviews/review8_scripts/factor.py`: 1
- `reviews/review8_scripts/graph.py`: 1
- `reviews/review8_scripts/link0.py`: 1
- `reviews/review8_scripts/margin.py`: 2
- `reviews/review8_scripts/margin_own.py`: 1
- `reviews/review8_scripts/offlines.py`: 1
- `reviews/review8_scripts/patch.py`: 1
- `reviews/review8_scripts/patch2.py`: 1
- `reviews/review8_scripts/record.py`: 2
- `reviews/review8_scripts/recount.py`: 1
- `reviews/review8_scripts/sat.py`: 1
- `reviews/review8_scripts/sat2.py`: 1
- `reviews/review8_scripts/sat3.py`: 1
- `reviews/review9a_additions.md`: 2
- `reviews/review9a_scripts/ally.py`: 2
- `reviews/review9a_scripts/count.py`: 1
- `reviews/review9a_scripts/emin.py`: 2
- `reviews/review9a_scripts/fac.py`: 2
- `reviews/review9a_scripts/loops.py`: 1
- `reviews/review9a_scripts/mys.py`: 1
- `reviews/review9a_scripts/owna.py`: 2
- `reviews/review9b_analysis.md`: 1
- `reviews/review9b_scripts/fix.py`: 1
- `reviews/review9b_scripts/fix2.py`: 1
- `reviews/review9b_scripts/fix3.py`: 1
- `reviews/review9b_scripts/fix4.py`: 1
- `reviews/review9b_scripts/last_checks.py`: 1
- `reviews/review9b_scripts/misc_own.py`: 1
- `reviews/review9b_scripts/prop3_own.py`: 1
- `reviews/review9b_scripts/prop4_own.py`: 1
- `reviews/review9b_scripts/prop56_own.py`: 1
- `reviews/review9c_final.md`: 1
- `reviews/review9c_scripts/cold.py`: 2
- `reviews/review9c_scripts/p6.py`: 1
- `reviews/review9c_scripts/p6b.py`: 1
- `reviews/review9c_scripts/p6c.py`: 1
- `reviews/review9d_lastedits.md`: 1
- `reviews/review9d_scripts/fin.py`: 3
- `reviews/review9d_scripts/k.py`: 2
- `reviews/review9d_scripts/lin.py`: 1

## Files left out

- `solution/data/superseded/` (216 files, 1.2 MB): runs that no table uses, marked "DO NOT USE" by the run; no script reads the folder (the seven limit-string states of one of these runs that `data/limit_inner.txt` lists are in `data/states/`).
- `reviews/review5b_scripts/work/` (795 files, 15.0 MB): copies of the run's data made by a referee.
- The run's `log.md`, `plan.md`, `status.json` and `task.md`, its working folders (`scratch/`, the top-level `code/`) and the downloaded sources (`sources/`). What the run wrote to them is in the session record in `trace/`.

## Files added

- `README.md`: our header above the run's README (the run's README, edited as above, follows the line).
- `solution/code/requirements.txt`: pinned versions of the Python packages of our re-run.
- `reviews/README.md`: index of the review reports.
- `check_output.txt`: our re-run; `EDITS.md` (this file); `SHA256SUMS.txt`; `trace/`.
