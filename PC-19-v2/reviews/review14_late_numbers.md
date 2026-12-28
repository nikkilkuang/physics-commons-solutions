# Review 14: numbers written after review 7 (R3 third branch, R9 last paragraph, R16)

Start 13:27:30 UTC, end: last line. File read: solution/solution.md = reviews/work15/solution_snapshot.md,
sha256 4c80a33cc994e32838faf983ed94649ff25f5a256437a417c911bfc161112387 (unchanged at 13:33:17).
Own scripts in work15/ (they read the JSON files directly): sheets_check.py, branch_check.py, random_check.py, extra_check.py, fine_check.py; own ODE: ode_check.py, ode_scan.py. Outputs: same names, .txt. The author's table command was run too (author_table.txt).

**Verdict.** The conclusions stand: on the 11 tabulated curves of R16 no point has M = 4 and K an integer, and K − 1 has no zero on the computed part of the third branch. To correct: seven items with wrong digits, counts or facts (1a, 1b, 3a–3e), one wrong inference (L1), one sentence that hides data (L2), an acceptance rule that is not disclosed (L3), and several scopes.

## (1) R3, third branch
Correct: the table row (six values of K − 1 and all depths), 11 differences, residual 1.8e-5 to 2.3e-5, factors 1.82 to 4.11, minimum within 0.012, deviation at most 1.21 % (0.34 % from d = 1.2 on), 33 states between −0.001227 and −0.000488.
- **1a.** "A parabola through the three values": the script fits the SQUARES of the residuals. Through the residuals themselves one gets 0.008, 1.6 % and 0.9 % instead of 0.012, 1.3 % and 0.4 %. Write: "A parabola through the squares of the three residuals".
- **1b.** "(A first run ... with residuals up to 1.9·10⁻⁴; its values of K − 1 at the middle states differ by less than 1 % from these.)" Wrong. The first run on the same grid (scratch/old_data/branch3_lev2.log, the only one I found on this grid) has residuals up to 2.0·10⁻⁴, and its middle values differ by 0.1 to 2.5 % (1.2 % at d = 1.2, 2.5 % at d = 2.0) and by 8 % at d = 0.55, where it had not converged. (The first run on the coarser grid, branch3_lev1.json, does not fit either: up to 6·10⁻⁴, 1.4 %, and 9 % at d = 0.55.) The same error is in plan.md, item 14 ("K - 1 changed by less than 1 %").
  Write: "... with residuals up to 2.0·10⁻⁴; its values of K − 1 at the middle states differ by up to 2.5 % from these, and by 8 % at the difference 0.55, where it had not converged."
- Scope: "for differences up to 2.3" → "for differences from 0.4 to 2.3".

## (2) R9, last paragraph
Correct: depths, K = 0.8515 and 1.0128, changes 6.6·10⁻⁴ and 0.9·10⁻⁴. No overclaim. No correction.

## (3) R16: numbers
Correct: all other table entries; the ODE column (own ODE in other variables, starts moved by 0.004 and 0.01: same values); agreement with R3 (≤ 6·10⁻⁵ on five curves of sheet 1, 3.1 and 4.0·10⁻⁴ on two, ≤ 5·10⁻⁶ on sheet 2); 8·10⁻⁵ and 2·10⁻⁴ against the ODE (7.6·10⁻⁵, 1.4·10⁻⁴) for the 11 curves; defects 0.0038 and 0.0012 (defect/|K−1| is nearly constant close to K = 1 on every curve); 546 / 40 / 10 / 24 / 145.
- **3a.** Double rounding. Row −1.4: (−0.72) → (−0.71) [−0.7146]. Row −1.6: (−0.63) → (−0.62) [−0.6247]. Row −2.7: M where K = 2: 6.47 → 6.46 [6.46497].
- **3b.** Finer grid: "M where K = 1 by at most 7·10⁻⁵" → 8·10⁻⁵ [7.5·10⁻⁵ at −2.1; the fine value 4.49799 is 1.3·10⁻⁴ from the ODE].
- **3c.** "for the 16 of them with depth −0.15" → 17 (M increases with the number of tips for all 17).
- **3d.** "4 to tip-and-ring states (M > 8.7) ... and 2 with residuals above 10⁻² were not resolved": three states have residuals above 10⁻² (M = 3.38, 7.89, 8.79), and the third is counted among the four. → "3 to tip-and-ring states (M > 11) ... and 3 with residuals above 10⁻² (M = 3.38, 7.89, 8.79) were not resolved". Also "found only known families" → "all resolved states belong to known families".
- **3e.** "over the maximum of φ(T2)" is false for φ(T1) = −4.8: φ(T2) still rises at the last point (−1.821 at K = 1.67). Add "(not reached for −4.8)".
- **3f (scope).** "At K = 2 M is at least 5.65": only 8 of the 11 curves reach K = 2 (the other three end at K = 1.83, 1.36, 1.67). Write "On the eight curves that reach K = 2".

## (3) R16: logic and overclaims
- **L1, wrong inference.** "On each of these curves M increases with K from one computed point to the next. So M = 4 is met once". The first sentence is true only as ΔM/ΔK > 0 (smallest 0.58). K itself goes back 2, 3 and 4 times on the curves −2.7, −4.0, −4.8, so the second does not follow. Counterexample in the data: on φ(T1) = −2.9 also ΔM/ΔK ≥ 1.08 at every step, and M = 4 is met three times. The claim itself is true by direct count.
  Write: "On each of these 11 curves M − 4 changes sign exactly once between computed points, and so does K − 1; M and K always change in the same direction. At M = 4 K is not an integer, and at K = 1 M is not 4."
- **L2, hidden data.** "(Two more curves, φ(T1) = −1.0 and −2.9 ... show nothing else.)" On −2.9 the table command finds M = 4 at K = 1.0027, 1.0029 and 1.0080, and K = 1 at M = 3.994, 3.991 and 3.982. So the smallest |K − 1| at M = 4 is 0.0027, a third of the smallest value in the table (0.0088). The three points with φ(T2) ≤ −2.75 used all 14 steps. The first two crossings are next to the equal-tip state (K − 1 = 0.00285 at depth −2.90, equal_deep.json). A short test with up to 80 steps (more_iterations.py, mi_-2.9.txt) gives K = 0.972, M = 3.917 at φ(T2) = −2.72 (residual 4.6·10⁻⁵, still not converged), while the stored point at φ(T2) = −2.756 has K = 0.995, M = 3.977. So the stored points there seem to be wrong by 0.02 or more in K, and the first two crossings are very likely artefacts of the acceptance rule (L3). On −1.0, M at K = 1 is 4·10⁻³ off the ODE and K at M = 4 is 2·10⁻³ off R3.
  The command in README, run on all files, prints 4.2e-03 and 7.6e-02 as largest differences to the ODE, not 8·10⁻⁵ and 2·10⁻⁴.
  Write: "Two more curves, φ(T1) = −1.0 and −2.9, run close to the states with equal tips, where the sheets branch off, and are not in the table. On −1.0 the errors are 2·10⁻³ in K and 4·10⁻³ in M. On −2.9 the three points with φ(T2) ≤ −2.75 did not converge; there M = 4 is met three times, at K = 1.0027 and 1.0029 (next to the equal-tip state, K = 1.0029) and at K = 1.0080. K is not an integer at any of them. The table command includes these two curves in its last lines."
- **L3, acceptance rule.** `go` accepts a state if it converged with residual < 2·10⁻³, OR if it did NOT converge and the residual is < 3·10⁻⁴. The flag is not stored. At least 46 of the 247 points of the 11 curves used all 14 steps. All of them have K < 0.90 and M < 3.75, and none is next to a crossing of M = 4, K = 1 or K = 2, so the table is not affected. But K wanders there by about 0.01 to 0.02 (−4.8: 0.682, 0.665, 0.685), much more than the residual suggests, and on −2.9 (L2) the rule let in points that seem to be wrong by 0.02 or more in K. Two other such points, computed again with 40 more steps (more_iterations2.py), hardly moved: −3.2, K = 0.89817 (unchanged to 10⁻⁵); −3.6, K = 0.8145 → 0.8153. The text says only "until the residual reached 2·10⁻³".
  Add: "States for which the iteration did not converge were accepted if the residual was below 3·10⁻⁴; this concerns at least 46 of 247 points, all with K < 0.90 and M < 3.75, where K is uncertain by up to about 0.02 close to φ(T2) = φ(T1)."
- **L4, scope.** "on the computed part of these two sheets there is no point with M = 4 and K an integer": the computed part is 11 curves, not a region.
  Write: "So on these 11 curves there is no point with M = 4 and K an integer. Between the curves this is an interpolation, supported by the 18 and 17 states of R3 along M = 4." Add to "it does not cover": "K above 2.2 (above 1.83, 1.36 and 1.67 on three curves), depths φ(T1) outside [−4.8, −1.2]".
  Optional, from my own ODE (ode_scan.txt): the LCF solutions with unequal tips have M from 4.248 to 4.556 for −8 ≤ φ(T1) ≤ −1.0 on the first curve and from 3.971 to 3.983 for −8 ≤ φ(T1) ≤ −2.75 on the second. This closes the gap between the curves for K = 1.
- **L5, "another way to see".** Needs that K = 1 consists of LCF solutions everywhere on the sheets; this was seen at one point per curve. R3 covers depths between −9 and 0.6 only. Write: "If K = 1 consists of LCF solutions everywhere on these sheets, as on the 11 curves, this also follows from R3 (depths between −9 and 0.6)."
- **Is the ODE a real check?** Yes, for K = 1: shooting for the rotationally symmetric ODE, no common code with the wedge solver; `lcf` takes from it only φ(T1) and the start values. It does not test K at M = 4 or M at K = 2. The agreement with R3 at M = 4 is not independent (same solver, wedge_fast.py). Say so in one clause.
- "in agreement with R4b" → "not in conflict with R4b" (R4b lists no four-tip states with alternating depths; its smallest four-tip M is 5.474).

## README.md, plan.md
- README line 36: "the solutions with K = 1 are the LCF ones ... on the computed part" → "on the 11 curves computed, the solutions with K = 1 are the LCF ones ...; so M = 4 and K = 1 do not occur together on these curves". Numbers correct.
- plan.md row R16: "M increases with K" as L1; "K = 2 only at M >= 5.65" → "(8 of 11 curves reach K = 2)". Item 17: "only known families" → "3 of 40 not resolved"; "No point ..." → "No point ... on the 11 curves".
- plan.md note R16: "the curves K = 1 consist of the LCF solutions" → "at the 11 points computed"; "This is the reason why the first two unequal branches of R3 miss K = 1" → "This fits with the fact that ...".

## Not checked
The solver wedge_fast.py and the runs themselves (only four single states were computed again, for L2 and L3); the error of K at M = 4 and of M at K = 2 by another method; the family names of the 40 random states beyond M, depths and residual; the remark on the third sheet (no data stored); the rest of R3 and Section 4.

End: Sun Dec 27 13:36:20 UTC 2026
