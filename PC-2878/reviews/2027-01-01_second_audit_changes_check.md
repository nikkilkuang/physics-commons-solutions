> **Header note (added for the submission).** This is the report of a checker of the changes after the second-proof
> audit of the run: a subagent of the run, of the same model as the author (Claude Opus 5.6), with a fresh context and a
> brief written by the run; it is not an independent review. The report is unchanged below the line, except that the
> container path of the run folder is removed (`../EDITS.md`). Line numbers and versions in it refer to the files as
> they were when it was written; what it asked for was done by the run afterwards, as `../log.md` records. Its working
> folder (`reviews/scratch_*/`) is not included; its session record is in `../trace/subagents/` (see `README.md` in this
> folder). Folders and files of the run that it names (for instance `archive/`, `sources/`, `next_rev/`, the top-level
> `independent/`, `reviews/scratch_*/` and `solution/novelty.md`) are not included (`../EDITS.md`, section 6).

---

# Check of the changes made after the second-proof audit and the referee report (item 29)

Checker: AI agent with a fresh context. Scope: only the differences between `solution/` and the draft `next_rev/`, `README.md` and `README_draft.md`, the new folder `archive/second_safeguards/` and the additions in `archive/ubcheck/`. Not in scope: the proof itself, the unchanged files, the paragraph "All commands of this section" of the README.

- Start: 2027-01-01 18:48:09 UTC. End: 2027-01-01 19:27:11 UTC.
- SHA-256 at the start (18:49 UTC) and again at the end (19:26 UTC; the same):

```
a0e29ae91c9d0693304b1c3da745346cb61c350f564d2880ae78332c9e701a59  next_rev/independent/orbit.hpp
6690874d637009b242f1ab539ca13382979518ed057bc6fa97456d5fb9da92c0  next_rev/independent/inner.hpp
23f9b165ef18a6c96073cec8a7f6aa340fbdd2a32a81042c141755f0c31d73f3  next_rev/independent/outer.hpp
b8952d4de64c74f5bcbbe399032d27303c4532edcabf9a9e3c3e90343c4685c6  next_rev/independent/outer.cpp
60dc85e505da25dfff2a26ab91ba6fe55a179ebc77d765dd8306969f0794dfb1  next_rev/independent/inner.cpp
191786775af5ae351bbe7292080d521ee30ce2d0a7134c7d881c5ed76db34d9a  next_rev/independent/controls.sh
f806687e4c061fa5b11e1b6197fbe259fb12260aa2dc3fd6db2e6046ae1ec182  next_rev/solution.md
66519c789dc451905e6afb3a8690aca383609f571f7147c3d03a178ee329fa6b  next_rev/novelty.md
b7cf58345c0042b3f84572c86c9b970fff4a5dc14b95a50ba01fb9d74fcb7930  README_draft.md
```

## Verdict

**The changed programs are sound: no change lets them accept a box that the old ones refused, and the three commands prove the same as before, job line by job line; the recorded runs are complete.** One of the new tests is weaker than the text says: the volume tolerance of `outer` is so coarse that a single lost small box still gives PROVED (finding 1; the recorded runs are not affected, a tested correction is below).
**The new text is right in its main points.** The false sentence of §0 is gone. A few shortened or new sentences say slightly more than their sources (findings 2 to 8), and three things outside the text have to be put in place at the release (findings 9 to 11). Nothing touches the theorem.

| no. | place | level |
|---|---|---|
| 1 | `outer.cpp` l. 2, 42, 43; `solution.md` l. 301; `second_safeguards/README.txt` | INEXACT (test weaker than described) |
| 2 | `solution.md` l. 25 (short forms l. 367, `novelty.md` l. 9, 49, README l. 7, 96) | INEXACT |
| 3 | `solution.md` l. 301, "With 24 of them …" | INEXACT |
| 4 | `solution.md` l. 306, "no error" | INEXACT |
| 5 | `solution.md` l. 311, ranges of the random tests | INEXACT |
| 6 | `solution.md` l. 313, "What they asked for is carried out" | INEXACT |
| 7 | `solution.md` l. 336, "The final reviewer" | INEXACT |
| 8 | README l. 40, "found the same orbits as our table" | INEXACT |
| 9 | `next_rev/data/SHA256SUMS` | ERROR if released as it is |
| 10 | `archive/ubcheck/second.sh`, `gcc.sh` | INEXACT |
| 11 | `archive/second_safeguards/README.txt` l. 2, `archive/README.md` | INEXACT until the release step is done |
| 12 | several | STYLE |

## Findings

### 1. INEXACT. `outer.cpp` l. 42: the tolerance 1e-9 lets a lost box pass

> l. 2: "The last line begins with PROVED […] only if every job was finished without an open box and the accepted and discarded boxes fill the whole domain."
> l. 42: `bool ok=nb==0&&tot.fail==0&&done==N&&std::fabs(vr)<1e-9;`
> `solution.md` l. 301: "the last line says PROVED only if every job was finished and the boxes fill the domain"

The subdivision goes down to depth 16 (18 with the other subdivisions). In the second command 458 of the 54,811 final boxes have a relative volume below 1e-9 (smallest 4.1e-11, counted with the psi intervals that were open in them), and 5205 accepted pieces box x psi interval (smallest 2.2e-11). If one of them is lost, the last line still says PROVED, "the boxes fill the whole domain", status 0. Tried and not noticed: all boxes of depth 16 lost (volume 1-1.5e-10), one box of depth 16 lost (1-7.6e-11), one of depth 14 (1-3.5e-10), one open psi interval at depth >= 12 forgotten (1-9.0e-10), the second half of one bisection of D not examined (1-9.7e-10), one psi piece lost (1-2.2e-11).

*The recorded runs are complete.* All volumes agree with 1 up to at most 3.1e-13, whatever the number of threads is. And every job is a binary tree, so 2*(accepted + discarded + failed) = nodes + jobs must hold; it does exactly in all six outer runs of `results/summary.txt`.

*Proposed code* (this count finds every lost box, whatever its size; the volume finds lost psi intervals, the smallest piece in all recorded subdivisions is 2.5e-12):

```cpp
  double vr=tot.vol/((D1-D0)*(P1-P0)*(mode==1?4.0:1.0)*PIU*TPI)-1; // every job is a binary tree with one leaf more than bisections: a lost box changes this count, a lost psi interval the volume
  bool full=std::fabs(vr)<1e-12&&2*(tot.acc+tot.disc+tot.fail)==tot.nodes+N; bool ok=nb==0&&tot.fail==0&&done==N&&full;
```

and in l. 43 `full?"fill the whole domain":"do NOT fill the whole domain"`. The changed file is `reviews/scratch_changes29/fix/outer.cpp`. Tested: a complete `run_all.sh 6` and `controls.sh 6` with the corrected programs (19:18–19:26 UTC) ended with status 0, with the same 94,054 job lines and the same last lines PROVED / NOT PROVED as the draft. All the errors named above are noticed with it (NOT PROVED, status 3). If the correction is adopted, the stored outputs should be made once more from the final sources, also those of `second.sh`, `gcc.sh` and of the build without AVX-512; their content should not change except for dates and times. For `plant_final_line.py` I propose two more errors: `int dep){ st.nodes++;` replaced by `int dep){ static std::atomic<int> once(0); if(dep>=14&&once++==0) return true; st.nodes++;`, and `if(left.empty()){ st.acc++; return true; }` preceded by `static std::atomic<int> once(0); if(dep>=12&&left.size()>1&&once++==0) left.pop_back();` (second command).

*If the program is to stay as it is,* change the words: in l. 301 "… only if every job was finished and the volumes of the boxes add up to that of the domain (for (O) up to a relative difference of $10^{-9}$; that no box is missing in the recorded runs follows from the number of boxes and bisections, `../reviews/2027-01-01_second_audit_changes_check.md`)", and the same in `outer.cpp` l. 2 and in `second_safeguards/README.txt`.

*Limits that remain (no change asked for):* a sum of volumes cannot show a gap that is compensated by an overlap of the same size (I replaced the upper half of every bisection of p by the lower half: PROVED, with and without the correction) or a wrong range that is also used for the total (phi up to 3.0, audit). Only reading the source excludes these; I read the bisections again, they are right. `inner` is not affected: its parameter boxes are large (1/3200 of the domain, at most 5 halvings) compared with the tolerance 1e-12, and the test "coverage" inside a box (1e-9) is far below its smallest piece (2.7e-5).

### 2. INEXACT. `solution.md` l. 25: "without self-crossings" is not quite the condition of the cited theorem

> "U. Kandel proved that in the bounded component exactly one periodic orbit without collision and without self-crossings goes once around the primary against the rotation of the frame (arXiv:2612.30195, Theorem 4.1)."

The theorem is about orbits whose curve is *embedded*, and the paper defines this (after Theorem A, `main.tex` l. 76): "*Embedded* means that the velocity never vanishes and that the curve does not meet itself." The sentence of the draft would also cover a curve with a cusp (velocity zero at a point of the zero-velocity curve) and without crossings; the paper does not claim this. The step of its proof on embedded curves uses that the velocity does not vanish.

*Proposed wording:*

> There is only one orbit of this kind: U. Kandel proved that in the bounded component exactly one periodic orbit without collision goes once around the primary against the rotation of the frame and is embedded, that is, has no self-crossings and a velocity that never vanishes (arXiv:2612.30195, Theorem 4.1; the orbit in Theorem 1 is embedded, because its polar angle decreases strictly, §4). The orbits that Birkhoff constructed are embedded too (see there, §4.1), so $B$ is the lift of Birkhoff's orbit. […] Without the condition that the orbit is embedded there can be more orbits: …

Short forms: `solution.md` l. 367 "uniqueness of the retrograde orbit among the embedded orbits (no self-crossings, velocity never zero; Theorem 4.1)"; `novelty.md` l. 9 "(among the embedded orbits)", l. 49 "among the embedded orbits (no self-crossings, velocity never zero)"; README l. 7 "without collision and with an embedded curve (no self-crossings, no cusps)", l. 96 "among embedded orbits". Theorem 1 (l. 16) and §4 (l. 149) can stay: the property stated there is true and proved in l. 149 (polar angle $-2s$ strictly monotone, total change $-2\pi$, $R>0$).

Everything else in the passage is right: §4.1 of the paper says that Birkhoff's curve is simple, that its velocity never vanishes and that it winds once, clockwise; it gives the example $\mu=0.7$, $C=3.925$, with self-intersections; the last sentence follows from Theorem 1(a), because the lift of such an orbit is a closed orbit other than $B$ and its covers.

### 3. INEXACT. `solution.md` l. 301: why 24 planted errors were not seen by the runs

> "With 24 of them the programs still proved their inequalities, because the margins are large"

In the table of the audit 10 of these 24 left out a part of the domain (admissible boxes discarded, 2; half of a bisection, range of x, range of phi, last job of `outer`; boxes with $|\hat u|>0.5$, range of t, range of chi, last job of `inner`). There the reason is not the margins but that nothing tested completeness. The margins explain the others (8 wrong formulas, 5 error terms; one omitted condition). The sentence also hides that lost parts of the domain are what the new last line is for. And l. 297 promises "the tests named at the end of this item", but the smaller corrections by the author are not named.

*Proposed wording:*

> With 24 of them the programs still reported success: 10 of these left out a part of the domain, and in the others a formula, an error term or a condition was wrong or missing, which the large margins hide. So a successful run alone says little about the formulas, and comparisons of this kind are an essential part of the check for all three proofs. As it asked, the bound […] is now a condition in the program (the largest value is $0.0605$), and the last line says PROVED only if every job was finished and the boxes fill the domain; a few smaller corrections are listed in `../archive/second_safeguards/README.txt`. The changes were checked by another agent (`../reviews/2027-01-01_second_audit_changes_check.md`); the runs gave the same numbers of boxes.

### 4. INEXACT. `solution.md` l. 306: "no error"

> "This correction, some smaller ones and §12 were checked by two more agents (`…arb_changes_check.md`, `…last_check.md`): no error."

The first of these reports has a section "Errors (none of them in the proof or in the program)": $a_0$ was displayed wrongly in the PDF and in the HTML file, the number 2,327,448 was described wrongly, and the README claimed more than was done. The old text said it correctly. *Proposed wording:* "… no error in the mathematics or in the program; three errors in the description and in the PDF are corrected."

### 5. INEXACT. `solution.md` l. 311: the extreme ranges belong to a small part of one reading

> "(the second at 35.6 million, the third at 31.2 million points; mass ratios from $10^{-12}$ to $1-10^{-12}$, and $k$ down to the relative distance $10^{-15}$ from its critical value)"

Only 0.55 million points of the second reading have these ranges (220 bits). Its other points have $\mu$ from $10^{-9}$ to $1-10^{-9}$ and $k/k_c-1$ from $10^{-9}$; the third reading has $\mu$ from $10^{-12}$ to $1-10^{-7}$ and $k/k_c-1$ from $10^{-10}$. *Proposed wording:* "(the second at 35.6 million, the third at 31.2 million points; 550,000 points of the second lie next to the limits, with mass ratios down to $10^{-12}$ and up to $1-10^{-12}$ and $k$ down to the relative distance $10^{-15}$ from its critical value)".

### 6. INEXACT. `solution.md` l. 313: "What they asked for is carried out in this version"

The findings 6 to 8 of the referee, all marked STYLE, are not carried out (the instruction to a person in §11, a sentence on the quotient, unused equation numbers). *Proposed wording:* "What they asked for is carried out in this version, apart from a few suggestions of style: …".

### 7. INEXACT. `solution.md` l. 336: "The final reviewer also found closed orbits that are not symmetric"

Nobody is called so any more in §10. *Proposed wording:* "The first of the three readers (`../reviews/2026-12-31_final_review.md`) also found closed orbits that are not symmetric …".

### 8. INEXACT. README_draft l. 40: the search found more than the table

> "An independent search for closed orbits at the 84 parameter points of the action map (`2027-01-01_actionmap_check.md`) found the same orbits as our table and none with action <= lk(gamma,B)*action(B)."

It found the same orbits at 82 points; at the other two the table lacked 14 orbits, which were added because of this report (the old README said so). *Proposed wording:* "An independent search for closed orbits at the 84 parameter points of the action map (`2027-01-01_actionmap_check.md`) found none with action <= lk(gamma,B)*action(B). It also found 14 orbits that our table lacked; since they were added, the two agree orbit by orbit."

### 9. ERROR if released as it is. `next_rev/data/SHA256SUMS`

The list still has the sums of the old version: `sha256sum -c data/SHA256SUMS` in `next_rev/` reports FAILED for exactly the 13 changed files (19:16 UTC). Make it again as the last step, after the corrections above.

### 10. INEXACT. `archive/ubcheck/second.sh` and `gcc.sh` are not the scripts that produced the new output

> `second_proof.txt` l. 44: "./second.sh 14 (the script now asks for the last line PROVED of each command)."

The stored `second.sh` (l. 15, 16) and `gcc.sh` (l. 18, 19) are the old ones: they search for "0 NOT proved" and cannot print the lines "PROVED: …" that are in both outputs. The scripts that were used are in `tmp_tree/archive/ubcheck/` (two changed lines each; copies in `reviews/scratch_changes29/evidence/`). Copy them to `archive/ubcheck/`, and say in `gcc_run.txt` l. 50 too that the script was changed. The outputs themselves agree with my runs.

### 11. INEXACT until the release step is done. `archive/second_safeguards/README.txt` l. 2, `archive/README.md`

> "the old programs are in archive/solution_before_second_audit/independent/"

This folder does not exist yet (19:16 UTC). `archive/README.md` has no entry for it, none for `second_safeguards/`, and its entry for `ubcheck/` does not mention the runs of 1 January. Add these at the release.

### 12. STYLE

- `outer.cpp` l. 34, `inner.cpp` l. 36: a negative required margin is accepted, and then PROVED is printed although nothing useful was shown (`… 40 8 2 -1e9 -1e9`). Add `||!(MF>=0&&MG>=0)` to the two conditions (tested, in `fix/`; also refuses "nan"). No script uses negative margins.
- `outer.cpp` l. 33, `inner.cpp` l. 35: the log file is opened before the arguments are tested, so a mistyped call empties an old log (as before the change).
- README_draft l. 39: "No report contains an error that affects the theorem" can be misread as a statement about the reports; better "No report found an error that affects the theorem".
- README_draft l. 28–37: after the release add this report, for instance in the line of the second-proof audit: "(… both are conditions in the programs now; changes checked in `2027-01-01_second_audit_changes_check.md`)".

## Answers to the questions

**1. Changed lines.** I read every changed line of the six files. Each does what its comment and the audit say, apart from finding 1. The changes can only add refusals: the bounds of $|b_B|$ and of $Q_2$ lead to rejection if they are not numbers, $|u_B'|<0.1k$ and $|m|<1000$ are new conditions (also false for values that are not numbers), and the constant 1.5149 of the gluing cost is rounded up. None can lose a job or lead to a deadlock: `done` is raised once per job, under the lock, after `rec` or `go` has returned, and no lock is held during the recursion. D cannot be chosen for a bisection when its interval is at most 1e-9. `dj<0.1` is on the safe side: `dj` is an upper bound of $|u_B'|/k$, and the largest double that passes is below the decimal number 0.1 (largest value in the run, unrounded: 0.060507). PROVED although something is missing: only in the cases described in finding 1. The argument check agrees with every call in `run_all.sh` and `controls.sh`; both scripts ended with status 0. The new pattern in `controls.sh` is necessary, because the new last line begins with P.

**2. Cells of unequal length.** The comment at the end of `orbit()` is right. With weights $w_j$ (cell length divided by $\frac\pi2$) instead of $\frac1{64}$, the error is at most $\max|m|\sum|w_j-\frac1{64}|+\max|a_3|\max_j|\mathrm{mean}\,\varepsilon|$, where $\varepsilon$ is the noise variable of the cell. In exact rational arithmetic the sum is 2.2617e-15 (2.3348e-15 if the last cell is not cut at $\frac\pi2$), below 3e-15, and the largest mean is 9.0469e-15 (cell 41), below 1e-14. With $|m|<1000$, which also bounds the coefficient, this gives at most 1.3e-11 < 1e-9. The double 1.5149000000000002 is the successor of the double 1.5149; it is above the decimal number by 1.354e-16, the old one was below it by 8.67e-17.

**3. Runs** (6 threads; old and new programs built in copies):

| command | old and new | last line (new) |
|---|---|---|
| `outer 1 0 1 32 0 0.2 16` | 512 cells, 0 NOT proved; accepted 15,111, discarded 2261, depth 8, volume 1+1.0e-13 | PROVED: 8192 of 8192 |
| `outer 2 0 1 32 0.2 0.25 20` | 640 cells, 0 NOT proved; 46,984, 7827, depth 16, 1+1.8e-13 | PROVED: 10240 of 10240 |
| `inner 0 1 64 0 0.25 50` | 2830 proved, 370 without admissible parameters, NOT proved 0; 5,029,886 evaluations | PROVED: 3200 of 3200 |

The job lines of old and new logs are identical apart from the times (8192, 10,240 and 3200 lines). A complete `run_all.sh 6` with the draft (19:01–19:05 UTC, status 0) gave nine logs whose 94,054 job lines are identical with those of 31 December in `independent/results/`; `controls.sh 6` (19:05–19:09, status 0) gave the same output as `results/controls.txt` apart from dates and times. The build without AVX-512 (`PORTABLE=1`), made and run by me: PROVED in all three commands, the job lines of both `outer` commands are the same as with AVX-512, and in `inner` the decisions and the numbers of leaves are the same and three margins have other last digits (smallest 4.838e-08), as `portable.txt` says.

*Planted errors of my own, noticed* (NOT PROVED, status 3): one job in the middle skipped (`outer`, both commands, and `inner`); a thread takes a job and stops; one of the 16 psi intervals of one job lost (volume 1-7.6e-6); the second half of short psi intervals lost; open psi intervals forgotten at depth >= 12 (1-6.8e-7); a box at the depth limit reported as proved; one parameter box not reported; a bound of $|b_B|$, of $|u_B'|$, of the integrand of (T) or of $Q_2$ that is not a number. With two of the last kind the old programs accepted boxes (10 of 40 for $|b_B|$; 0 NOT proved for $Q_2$), so these changes were useful. The same holds for the bisection of D: with the limit 0.05 in place of 1e-9 the old program printed "0 NOT proved" with volume 1-4.0e-6, the new one (depth limit 24) reports 50 open cells. *Not noticed:* those of finding 1.
*Arguments:* 29 wrong calls (0 or negative threads, domain outside, reversed or "nan" limits, log or dump file that cannot be opened, …) are refused with status 2.

**4. Output files.** `summary.txt`, `controls.txt`, `tiling.txt` agree with my runs apart from times and from the two audits with random samples (other samples, also 0 violations). `portable.txt` and the additions in `ubcheck/` show the same numbers of boxes as my runs. Exception: finding 10.

**5.** Findings 2 and 12. **6.** Findings 3 to 7; the other shortened items agree with the old text and with the reports: 16 + 13 = 29 planted errors, 57 to 70 digits, 15, 12 and 35 + 220 parameter points for closed orbits, index at 9 and 50 points, 903,680 + 261,068 and 1475 + 231 boxes; the log with 100 bits and the one with FLINT 3.3.1 agree with `data/arb.log`. **7.** Findings 2, 8 and 12; the other changed passages are right (17:08 UTC: nine searches, the same 158 entries as at noon, none on PC-2878). **8.** No contradiction apart from findings 4 and 8. All files named in the changed passages exist, except the folder of finding 11. The new sentences are also in `solution.html` and `solution.pdf` (compared by runs of six words; the formulas of these passages are displayed correctly in the text layer).

## What I did not check

- The unchanged parts of the programs and of the proof, and whether the reports themselves are right; I compared the text with what they say.
- The builds with GCC, with the checks for undefined behaviour and for ARM64 were not repeated; I read their outputs only.
- The numerical example $\mu=0.7$, $C=3.925$ was compared with the paper, not computed again.
- The PDF was compared as extracted text, not as pages; the HTML file was not opened in a browser.
- No new search of the literature. Sources other than arXiv:2612.30195 were not opened.
- The list of checksums, the archive folders and the paragraph on the package test will change at the release; I saw them only as they are now.

My programs and outputs are in `reviews/scratch_changes29/` (`plant_my.py`, `plant_fix*.py` with their outputs, `args.txt`, `calc/`, `inst/`, `fix/`, `fix_all.txt`, `run_all.out`, `controls.out`, `fullfix_run_all.out`, `fullfix_controls.out`, `port.txt`, `evidence/`). I changed no file outside this folder except this report.
