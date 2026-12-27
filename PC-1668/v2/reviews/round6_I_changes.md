# Round 6, referee I: the changes made after round 5

`l.` = line of `solution/solution.md` (equal to `reviews/solution_as_reviewed_round6.md`), `R l.` = line of `solution/verify/evidence_kerr_solver/README.md`, `M l.` = line of the main `README.md`. My scripts and outputs: `reviews/scratch_i/`.
The report of reviewer H was amended at 07:52, while I was working (status notes, new Section 8). F1–F9 themselves are the same. I read the new version, including Section 8, because two of the new sentences describe H's work.

## Verdict

**No finding touches the proof. FATAL: none. MAJOR: none.** The six changes are exactly those of `changes_after_round5.md` (diff against the round-5 text); the part files and `solution.html` contain them too. Every number I compared agrees with the output files. Four sentences are too strong or incomplete as written (I1–I4), one sentence of the test's README misdescribes x(r) of the text (I5), and there are five small points (I6–I10).

| Task | Verdict |
|---|---|
| 1. Repairs of F1–F9 and the suggestion | All made, at every place I could find (text, both READMEs, docstrings, `status.json`), and the new wording is right. The repair of F7 is still incomplete (I4). The suggestion was carried out, but the sentence after it was not adapted (I1) |
| 2. New sentences | True, except I1, I3, I4, I7 (text) and the wording I10. Changes 1, 2, 3 and 6 are true |
| 3. Numbers, commands | All numbers in l.880–888 and in the README agree with the outputs ("up to 0.2 %" is 0.22 %). 16 outputs, 16 commands; each command fits the first line of its output and the number of iterations |
| 4. `selftest.py` (iii), (iv) | They test what the README says and are not true by construction. My run gives the stored output digit for digit |
| 5. `kerr_solver.py` old/new | No change can alter a run without the new options. The cheap case gives the same output with the old script, the new script and the stored file (timings aside) |

## Findings (effect on the proof: none, for all of them)

**I1, MINOR, l.885. "Two other programs … confirm this" claims more than was done.** "This" now covers four values "on Ω": 2.8e-4, 3.6e-8, 1.5e-9 and, on a finer mesh, 6.9e-10. The old sentence had only the first and the third.
* 3.6e-8 (before the mass is adjusted): confirmed by neither program. EXPORT writes only the final data. H's value for it (`exp2.txt`, `exp6.txt`) comes from the solver's own formulas.
* 6.9e-10: confirmed by `check_export.py` only. H did not repeat that run (H, Section 8).
* Range: `check_export.py` covers 1.95 < r < 21.8 without six elements, H's program 1.9 < r < 21.8. Nearer to the ends rounding hides everything below 3e-8, 8e-9 and 7e-7 (H, Section 4).

The number itself is right: I exported the data before the adjustment, and `check_export.py` finds 3.58e-8 (`V_stage0_check_export.txt`). By the solver's formulas the maximum over the whole shell is 3.5555e-8.
*Repair:* "Two other programs, one of mine and one of another AI reviewer, confirm the first and the last of these values for 1.95 < r < 21.8 from the values of g and K at the nodes alone, with their own formulas for the constraints; the value on the finer mesh was confirmed by mine only."

**I2, MINOR, R l.97. "An error in the lower-order terms of P_0^* does not spoil the final data" is false without a condition.** The sign of 2NK (H's P1) is such an error. H found no convergence in case A. I planted it in case V (mesh 0.05, 0.7, 6): the corrections grow (5.4, 9.8, 19) and the "corrected" data have |Ψ| = 2.4e-2, against 2.8e-4 for the base data. *Repair:* begin with "As long as the iteration converges, an error in …".

**I3, MINOR, l.888. "With an x(r) close to the one of Section 3 the iteration contracts in the same way, but a finer mesh is needed" sounds better than the output.** This is the kind of x(r) that the text uses. On the finest mesh used (h = 0.2) the relative error of (4.1) still reaches 1.1e-1 for 1.95 < r < 21.4 and 6.6e-1 for 21.4 < r < 21.8; with the default x(r) it is 2.1e-4 and 1.7e-3 at h = 0.6. The first contraction factor is the same (1.9e-5 against 2.2e-5), the second is not (6e-5 against 4e-6). R l.87 says it correctly. *Repair:* add "on the finest mesh used, h = 0.2, the relative error of (4.1) still reaches 1.1·10⁻¹ (median at most 2.4·10⁻⁴)".

**I4, MINOR, l.888 and R l.110. The list "Not tested" names only sources near the inner edge.** In all runs the source Ψ(b) lies in 5 < r < 10. So sources near tube 2 (r = 20.2), or anywhere else in 𝒞, are not tested either. *Repair:* "sources outside 5 < r < 10, in particular near the inner edge (…)".

**I5, MINOR, R l.75–76. "The x(r) of the text is … constant in the interior" is not what the text says.** Section 3 (l.219) asks only 1/4 ≤ x ≤ 1/2 in between. *Repair:* "and lies between 1/4 and 1/2 in the interior".

**I6, TYPO, R l.103. "Reviewer H repeated the runs".** H repeated the eight commands of the older version and three later ones, but not the two runs with XBEND and not the finest run of case V (H, Section 8). *Repair:* say so.

**I7, TYPO, l.884 and R l.92. ε is missing.** The charges and −0.9999911 belong to ε = 10⁻⁴; for ε = 10⁻² the output has −0.9996552. In the old text ε stood in the same sentence. *Repair:* "For the same ε, …".

**I8, TYPO, R l.51. "Resolved for x ≥ 0.06"** holds for h = 0.6 and 0.5. For h = 0.7 one value rises already at x = 0.06 (outer side, k = 2, n = 2: 6.7e-12, then 1.1e-11), on the mesh (0.06, 0.7, 6) several at x = 0.08. *Repair:* name the meshes.

**I9, TYPO, R l.80.** The two XBEND columns differ also in x_min (0.06, 0.04), in the degree in z (6, 9) and in the spline degree (9, 11), not only in h. Also, the outputs do not show that XBEND was set. *Repair:* complete the header; print XBEND in the first line.

**I10, wording, l.644 and M l.28.** "This is the stricter version" : the Corollary's class is larger (jets at S, no continuity), so "This covers the stricter version" is exact. *Uncertain:* M l.28 says "This answers the stricter version of the problem", while M l.142 says that only half of the second question is addressed. If issue #6270 contains that question, write "answers the first question of". I know only the sentence quoted in my brief.

After this round l.5 and M l.7 ("five rounds") and `reviews/README.md` l.113 ("They were not reviewed again") need an update.

## What I verified by reading

* *Change 2 and M step 4:* by (5.5), ½P^{ik}∂_φg_{ik} integrates to 8πe²q₂ over the tube. So in exactly vacuum data the wave changes 𝗃 (outer minus inner value) by e²q₂, while it enters the second charge with −e²q₂. By (5.2) the wave with s = +1 moves towards −∂_φ. So "minus its angular momentum, with the sign convention of Section 2.3" is right, and so is item 2 of the suggested order.
* *Change 3:* in Section 4 and Appendix A the momentum occurs only at l.297–299 (proof of Lemma 4.1) and l.354 (statement of Lemma 4.3).
* *Changes 4 and 6, M Corollary, M l.138:* the condition on Kerr–Newman horizons is there, and the description of issue #6270 agrees with the quoted sentence.
* *H's table:* 18 errors detected, 5 not, as R l.104 says. *Geometry routines:* the same formulas as in `ts.py`; `check_export.py` has its own.

## What I tested

* *Planted errors in (iii) and (iv)* (`plant_selftest.txt`). Unchanged: at most 2.4e-14 and 7e-16. I changed each of the 14 terms of `Pstar`, by 1 per cent or more: (iii) reacts every time, with about 1e-4 or more for each of its three seeds. The four errors that no output had shown are all seen by (iii); (iv) sees only P3 and P7, because P5 is in both codes and P6 vanishes on Kerr. (iii) also holds on the Kerr background; its residual is the truncation error of the difference formula.
* *Limits of these tests:* (iii) uses the code's own Ψ (checked by (i), (ii) and `check_export.py`). (iv) uses the same quadrature nodes in both codes, so it does not test the quadrature.
* *Case V before the adjustment:* all four components of y are non-zero. *Trial functions* start at r = 1.84462. *Six elements* are left out by `check_export.py` on both meshes. *New x(r):* Taylor coefficients right to 2e-15.
* *Stored outputs:* those of H's re-runs (old and new version) agree with the stored files, apart from timings and the new lines.

## Not checked

* The two XBEND runs, the finest run of case V and its `check_export` output: numbers compared with the README, runs not repeated.
* The author's own planting test and the patches in `tools/`; the remark on an earlier faulty version (R l.73); the problem file; everything outside the changes.
* I took about 25 minutes. One batch (15 planted variants) ran for 9 minutes, longer than the suggested minute.
