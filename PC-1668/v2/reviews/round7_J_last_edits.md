# Round 7, referee J: the last edits (made after round 6)

`l.` = line of `solution/solution.md` (identical to `reviews/solution_as_reviewed_round7.md`), `R l.` = `solution/verify/evidence_kerr_solver/README.md`, `M l.` = main `README.md`, `V l.` = `reviews/README.md`.
My script and its output: `reviews/scratch_j/compare_table.py`, `compare_table.txt`. I only read and compared; no run of the solver.

## Verdict

**FATAL: none. MAJOR: none. No finding touches the proof.** Every number in the changed passages agrees with the outputs. Eight small findings: three MINOR (J1, J2, J5), three TYPO (J3, J4, J6), two of wording (J7, J8).

| Task | Verdict |
|---|---|
| 1. Text | The three listed changes are all the changes (diff against the round-6 text); parts and HTML contain them. Changes 1 and 2 are true. Change 3: all numbers are right, but the range of the confirmation is incomplete (J1) and one negative result is left out (J2) |
| 2. Main README | True. One condition is not said to hold (J7) |
| 3. README of the test | The 48 numbers of the table, the corrections, factors and charges agree with the outputs. The three commands with XBEND fit the first line and the number of iterations of their outputs. Two summary sentences do not fit the table exactly (J3) |
| 4. Section on round 6 | True, except one phrase in the item I1 (J1), one sentence without its condition (J4) and one phrase in the table row (J6) |

**Does the Corollary justify "negative in its stricter version"? Yes.** A J as in issue #6270 depends only on the fields on S and has the Kerr–Newman value on *every* horizon cross-section. So the Corollary applies to it, and J(S) = 3/5. By Theorem A the data are vacuum and S has the properties that the problem asks for (θ₋ = 0 counts as future); the branch condition holds strictly, and (1.1) fails. Whoever excludes the bifurcation sphere or wants θ₋ < 0 can use Corollary 10.1.

**Do the two programs confirm what the text says? Yes for 5 < r < 10, where both maxima lie:** both find 2.79e-4 and 1.47e-9. For the rest of Ω see J1.

## Findings (effect on the proof: none, for all of them)

**J1, MINOR, l.885 and V l.123. The two values are called the largest "on Ω", but the text does not say that near the ends of Ω the third one (1.5e-9) is not confirmed.** The author's program computes Ψ only for 1.95 < r < 21.8. The rounding errors of reviewer H's program reach 3e-8 for r < 1.9 and 7e-7 for r > 21.9 (H, Section 4). Also, the common bound 2e-8 hides that H's program is sharper: at most 1.0e-9 in the rest of 1.9 < r < 21.8, against 1.5e-8 for the author's. On the finer mesh the author's program gives 2.8e-8 for 21.4 < r < 21.8.
*Repair*, for the text from "Two other programs" to "my program only.": "Two other programs, one of mine and one of another AI reviewer, confirm the first and the third of these values from $g$ and $K$ at the nodes alone, with their own formulas for the constraints; both maxima lie in $5<r<10$. For $1.95<r<5$ and $10<r<21.8$ the reviewer's program finds at most $1.0\cdot10^{-9}$ and mine at most $2\cdot10^{-8}$, the size of their rounding errors. Closer to the ends of $\Omega$ the third value is not confirmed: mine does not compute $\Psi$ there, and the rounding errors of the other one reach $7\cdot10^{-7}$. The value on the finer mesh was confirmed by my program only (rounding errors up to $3\cdot10^{-8}$)." In V l.123 replace "outside 5 < r < 10" by "for 1.95 < r < 5 and 10 < r < 21.8".

**J2, MINOR, uncertain (the sentence is true as written), l.888.** The new numbers are for an x(r) *close to* the one of Section 3. Reviewer H also ran a function that satisfies Section 3 exactly (the distance up to 1/4, then a smooth bend to 0.45). There (4.1) was not resolved, even at h = 0.05 with degree 2 in z. R l.94–95 says so, the text does not, and a reader can take the new run for a test of the x(r) of the text. *Repair:* after "(median at most $5.7\cdot10^{-5}$)" add ". With an $x(r)$ that equals the distance near the boundary exactly, as in Section 3, a reviewer's runs did not resolve (4.1)".

**J3, TYPO, R l.92–94.** "The error is still larger than with the default x(r)" holds for the largest error (1.4e-3 against 2.1e-4), but in the rows 1.95 to 2 and 5 to 10 it is smaller (1.3e-4 against 2.1e-4; 2.0e-5 against 1.2e-4). "The third correction and some of the medians are larger than for h = 0.2" leaves out the largest value for 5 < r < 10 (2.0e-5 against 2.9e-6). *Repair:* "… and the largest error is still larger than with the default x(r) (2.1e-4). On the finest mesh the third correction, three of the medians and the largest value for 5 < r < 10 are larger than for h = 0.2, probably because of rounding errors."

**J4, TYPO, V l.132. "The old and the new script give the same output" has no condition.** Reviewer I ran both scripts in one case. (H's re-runs of the first version agree with the stored outputs as well, but in case V the new script prints more lines.) *Repair:* "in the case that was run with both scripts (J, mesh 0.06, 0.7) the old and the new one give the same output."

**J5, MINOR, V l.3–4 (just above the table). "Each … was told not to read … other reviews" is false since round 6.** Reviewer I was given the report of H, and reviewer J the reports of H and I (`briefs.md`). *Repair:* add "(Exception: reviewers I and J, who checked only the changes after rounds 5 and 6, were given the reports that led to these changes.)"

**J6, TYPO, V l.19. "The repairs of F1–F9 are made".** Reviewer I adds that the repair of F7 was still incomplete (I4). *Repair:* "the repairs of F1–F9 are made, that of F7 only in part (I4)".

**J7, wording, M l.25.** The inequality is stated "for A ≥ 4π√(q⁴ + 4J²)", but M does not say that the data satisfy this condition. They do (l.66–70). *Repair:* "Here q = 0, the condition on A holds strictly (72π/5 > 24π/5), and the right side is 9/10 + 1/10 = 1, while …".

**J8, wording, uncertain, l.644 and M l.29.** Neither text says what "the first question" is; the problem consists of one question and one request. *Repair:* after "the first question of the problem" add "(can one define a $J$ that has the Kerr–Newman value in the stationary case and makes (1.1) a sharp bound?)"; in M write "the inequality" for "(1.1)".

## What I verified, and what I did not check

* *Verified by comparing files:* the `.diff` is the exact difference to the README of round 6. The old and the new XBEND outputs differ only in the first line and the timings (I9). Decay (I8): for x ≥ 0.08 the values for h = 0.7, 0.6, 0.5 agree up to 10 %; at x = 0.06 they differ by a factor of up to 10.5 (3.8 between h = 0.6 and 0.5); the mesh (0.06, 0.7) is good for x ≥ 0.15 and wrong by a factor of 100 at x = 0.10. R l.111: eight runs, three later ones, 23 errors, 5 not detected, as in H's report. The run times "2 minutes" and "4 minutes" in R l.26–27 belong to the older runs (now 70 s and 180 s).
* *Not checked:* `tools/` (the scripts and the patch named in V l.121); which sentences of M are new (there is no list, I read the passages as they stand); the explanations "dominated by the numerical error" and "probably because of rounding errors" (R l.80, l.94); issue #6270 itself (I know only the quotation in my brief); Theorem A and Corollary 10.1, which I took as given; everything outside the changes.
* *Seen in passing:* `status.json` (M2) still says that the changes after round 5 "were not reviewed again"; reviewer I reviewed them. After this round M l.7 ("six rounds") and V (table, "Changes after round 6") need an update.
