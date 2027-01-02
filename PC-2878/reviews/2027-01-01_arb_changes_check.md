> **Header note (added for the submission).** This is the report of a checker of the changes after that audit of the
> run: a subagent of the run, of the same model as the author (Claude Opus 5.6), with a fresh context and a brief
> written by the run; it is not an independent review. The report is unchanged below the line, except that the container
> path of the run folder is removed (`../EDITS.md`). Line numbers and versions in it refer to the files as they were
> when it was written; what it asked for was done by the run afterwards, as `../log.md` records. Its working folder
> (`reviews/scratch_*/`) is not included; its session record is in `../trace/subagents/` (see `README.md` in this
> folder). Folders and files of the run that it names (for instance `archive/`, `sources/`, `next_rev/`, the top-level
> `independent/`, `reviews/scratch_*/` and `solution/novelty.md`) are not included (`../EDITS.md`, section 6).

---

# Check of the changes after the audit: final theorem4.py, section 12, the numbers, the README draft

Reviewer: agent with a fresh context. Start 2027-01-01 08:55:27 UTC, end 2027-01-01 09:40:23 UTC. My scripts and outputs: `reviews/scratch_arb2/` (`check/`, `run/out/`, `neg/`, `doc/`). The reviewed files did not change in this time (copies in `snapshot/`).

| file | SHA-256 |
|---|---|
| `next_rev/solution.md` | `0756104f117870c611fac344032f096958a616d7efe7c14e63ad361f35e50d3d` |
| `next_rev/solution.html` (made 08:55:37 UTC; only for finding 1) | `680b29e351e23dcd900aa4cfd9016df4453d2e4ff03bf887093473da3de850c1` |
| `next_rev/solution.pdf` (made 08:55:38 UTC; only for finding 1) | `e610dd825cf67c2a169515ed2e997b1aeb3ef1adef18ae724a9a64e0be05b57a` |
| `next_rev/code/arb/theorem4.py` | `91fb63bd7f51e0c38b0fcda4e34aa0990df5c510c0f0d39c818a078330c640f0` |
| `next_rev/code/arb/test_theorem4.py` | `a065883865f3626f6935c9df7dcba9fb054a8e5176189cb08a62758dd38d25f6` |
| `next_rev/code/arb/algebra_arb.py` | `6e950716f9b98be67fc6453c932a1c0e1aec4d69ba27a7bd3d1b91cfbb662209` |
| `next_rev/data/arb.log` | `6d8fbf8463f0333505823112f1b361882a8832111eb3613a6b57367f10ee6f5a` |
| `next_rev/data/arb_test.txt` | `e2cdda685a15f0b2d300ef8d891c708aec3c5805340f8dde0bb2a23fb7b78a58` |
| `reviews/scratch_arb2/README_new.md` | `e348b4010ab19243a2ba74206d1fe57102bf008d8514ad259ca33a6dbef3df5a` |
| audited program `reviews/scratch_arb/theorem4.py` | `479980647bb41b172249b5f6bebfab0d804f5b9b5382bb95987cabdf535f36d7` |
| `reviews/2027-01-01_arb_audit.md` | `11f7f84491d91966f5f0f6ddfa96ad0ccd9fd3ea27d5630d5ab71bd8460d5ac9` |

## Verdict

**The mathematics of section 12 is right, the changes of the program are harmless, and a complete run of the final program, read with sections 5–8 and 12, proves (O), (E), (T), (I), (A).** All box counts are reproduced.
Before the release three things have to be corrected: one formula of section 12 is displayed wrongly in the PDF and in the HTML file (finding 1), section 10 describes the number 2,327,448 wrongly (finding 2), and the README claims more checking than was done (finding 3). The other findings are unclear or cosmetic.

## Findings

### Errors (none of them in the proof or in the program)

1. **`solution.md` l. 376, and with it `solution.html` and `solution.pdf` (p. 13): wrong formula for a_0 in the two converted files.** The text has `3\cos^22s-1`. TeX reads this as cos²(2s). The converter (pandoc) reads the exponent as 22: both files show a_0 = −(c/2)(3 cos²² s − 1). I made the files again with the author's script, rendered the page and saw it. My HTML file is byte-identical to the one in `next_rev/`, my PDF differs from it only in the creation time and the document ID. *Seriousness: error, in PDF and HTML only.*
   *Correction:* write `3\cos^2 2s-1` (I tested that pandoc converts this correctly for both files) and make the two files again. It is the only place in `solution.md` where a sub- or superscript is followed by a second digit.

2. **`solution.md` l. 294: "(O) with 2,327,448 boxes (261,068 of them contain no point of the region)".** This is not the number of boxes with which (O) is proved. It counts every box that was looked at, also the 1,162,700 that were divided. Accepted are 903,680; together with the 261,068 empty ones these are the 1,164,748 boxes that fill the domain. The same sentence gives 1475 accepted parameter boxes for the other part (without the 682 that were halved), and the table of section 8 also counts accepted boxes. So the reader compares different things. *Seriousness: error in the description, not in the number.*
   *Correction:* "(O) with 903,680 accepted boxes and 261,068 without a point of the region (2,327,448 boxes were examined, including those that were divided), and …". In the printed header (l. 466 of the program) "boxes" could become "boxes examined"; this changes one line of the log.

3. **README draft l. 4: "what was added or corrected after it was checked separately (…, `2027-01-01_arb_audit.md`)".** This is not true as it stands.
   (a) The audit covers the earlier version of the program only. Section 12, the paragraph in section 10, the last changes of the program, the final test program, `algebra_arb.py` and the README text were checked by nobody before this report.
   (b) The old README said openly that the run with a second compiler (GCC) was added after the check of the additions. The draft drops this sentence. I found no review that covers the GCC runs or the last literature search (third check in `novelty.md`). *Seriousness: overstatement.*
   *Correction:* "…was checked separately (`2026-12-31_corrections_check.md`, `_additions_check.md`, `_additions2_check.md`; for the third proof `2027-01-01_arb_audit.md` and `2027-01-01_arb_changes_check.md`), except the runs with GCC and the last literature search." Add the name of this report in section 10 (l. 296) too.

### Unclear

4. **README draft l. 36–41 (the tests of the third proof).** The line above says "only with python-flint". In such an environment the three commands stop: `No module named 'sympy'` for the first, `No module named 'numpy'` for the others (tried). They need sympy, and numpy, scipy, mpmath and numba.
   `test_theorem4.py` also uses `os.sched_getaffinity`, which Python has on Linux but not on macOS or Windows. The times hold for 14 processes; the test takes up to 14 by itself. *Correction:* "Its tests need sympy, numpy, scipy, mpmath and numba as well, and Linux; they use up to 14 processes."

5. **Section 12: letters with a second meaning.** All letters except M (finding 6) are defined, but several are already in use, and the list of such letters at the end of section 1.1 (l. 57) was not extended.
   - t_1 is the radius 0.3 in section 4 and in the rules of section 8. In (iii) it is the end of a cell, in the same paragraph that applies these rules. This is the most confusing one.
   - λ is the contact form in the whole text; in (12.4) it is a number.
   - n is |u|² in (i) and the summation index in (ii). M is a summation bound in (ii) and the mean M(t) in (iii).
   - f_0, f_1 stand next to f(α) of (7.2); (12.3) begins with "d(", which looks like a differential; a_0 is a Legendre coefficient in section 1.2.

   *Correction:* write [t′, t″] for the cell and another letter for λ in (12.4), and add to l. 57: "in section 12 also n, M, d, f, a_0".

6. **Section 12 (ii), l. 382: M is not defined.** The sentence says "terms with n ≤ 8 are summed" and then uses n > M. *Correction:* "…and, with M = 8, …".

7. **Section 12 (i), l. 373: "The program shows that the brackets and the two right sides with ϑ are positive."** This reads as if it were done in every cell and for both inequalities together. In the program each of F_W > 0 and G_W > 0 is proved either directly or in this way; the second way is tried only for p ≥ 0.05 and R > R_L/4. *Correction:* "As in section 6, each of the two inequalities is proved either by (5.2), (5.3) or in this way: the program shows that the bracket and the right side with ϑ are positive."

8. **Section 10, l. 295: "checks that random points of the region lie in accepted boxes".** The test does this on five parameter slabs only (3 of the 2048 of (O), 2 of the 1024 of the second part). *Correction:* add "on five parameter slabs". The complete bookkeeping was done by the auditor, and for the final version by me (see below).

9. **`theorem4.py` l. 9–12: not the whole truth about floating-point numbers.** The comment says: constants that are exact in binary, and the choice of the next box and direction. There are also 0.8 (l. 257, end of the iteration in `level`), 1.3 and 0.004 (l. 351, choice of alpha_±), 0.05 (l. 163, where Lemma 5 is tried) and 0.05 (l. 426, when a direction is given up). They are not exact and do not belong to either group. None of them influences what is proved.
   *Correction:* "…and in decisions without influence on what is proved: which box is divided next and how, when an iteration stops, which alpha are tried, where Lemma 5 is tried."

### Cosmetic

10. **Section 10, l. 296, list of changes.** "One exact constant": there are two (0.35 → 7/20, and r > 0.8 → 5r > 4; the second was not asked for, the audit called it rounded in the safe direction). Two requested changes are missing in the list: an error instead of an assertion, and printed maxima rounded up. See also "The phrase about the audit" below.
11. **Section 12, l. 367: "apart from the following changes".** There are smaller differences too: ρ starts from [0, 16]; (5.10) is used only for the bound of Q_2; 32 instead of 64 parts of s; t ≤ 3/4; the arithmetic is Arb and not the one of the paragraph "Arithmetic" in section 8. No proof is needed for them; one sentence would do.
12. **Section 12 (ii): the formula for b_B′ is missing.** It is needed in (5.5), (5.6), (7.3) and for |û_B′| < 0.1. The program uses b′ = b_0′ + iν(b−b_0) + P(𝒢−g_0). A reader can find it, but it should be there.
13. **Section 0, l. 42: "`independent/` is the work of another agent".** Not the folder `portable/`. The second check of the additions had the same statement corrected in section 10.
14. **Section 0, l. 41 and `code/reproduce.sh` l. 2:** "repeats everything" and "Reproduces every number of ../solution.md" do not hold for the third proof (nor for the second). *Correction:* "repeats the first proof completely".
15. **`theorem4.py`, names and comments.** L. 18: in `shoot` and `rays` S is sin 2s = −sin φ (their comments say so, the table does not). L. 401: "The cell contains points of the annulus": it may contain some. L. 289–292: section 12 says f_0, f_1 and the program `f`, `f1`, while f is also f(alpha); calling it `f0` would make the remark in l. 382 of the text unnecessary.
16. **CPU time "60 to 90 minutes"** (README l. 32, program l. 4). The stored log has 58 minutes, my runs had 64 and 56. *Correction:* "about 1 to 1.5 hours".
17. **README draft l. 3:** it does not say that the first and the third proof have the same author. Section 10 says it. **L. 63:** according to `log.md` the run in a new virtual environment was made before 08:41 UTC, that is, before the last change of `theorem4.py` (08:54 UTC). Either repeat it or refer to my run (complete run of the final file with python-flint as the only package that could be imported: same counts).
18. **Release:** `data/SHA256SUMS` (06:13 UTC) has no line for `code/arb/`, `data/arb.log` and `data/arb_test.txt` and old sums for the text. `test_theorem4.py` leaves files of numba in `code/num/__pycache__` even with `python3 -B`.

If only comments are changed, no new audit is needed: `python3 -B reviews/scratch_arb2/check/same_code.py OLD NEW` compares the code without comments and doc strings (renamed local names can be given, for instance `field:f=f0`).

## Section 12

**Is it true?** Yes. I derived (12.1)–(12.4) from (6.1), (6.2), (7.1), (7.2), (5.8) and section 1.2 with my own sympy script (`derive12.py`, 25 identities; the constants A_0, A_± come out as the only solution of the coefficient equations). Then I checked them with 60 digits against the Hamiltonian (1.1), without using (6.1), (6.2) or (7.1) for the left sides (`num12.py`):

| formula | points | largest relative difference |
|---|---|---|
| (12.1), F_W and G_W from the Hamiltonian, half of the points near the critical energy | 272 | 3e-36 |
| (12.2), (12.3): du/ds of the Hamiltonian flow = k P (b_0′ + iν(b−b_0) + P·right side of (12.3)) | 720 | 4e-34 |
| 𝒢 from (7.1) minus g_0 = right side of (12.3) | 720 | 4e-59 |
| series for 𝔞′, 𝔟′, 𝔢′ | 720 | 1e-47 |
| rest after n = 8, divided by the bound of the text | 720 | 0.99994 (𝔞′, 𝔟′), 0.62 (𝔢′), never above 1 |

**Is it complete?** Yes, with sections 5–8. The points that matter are there: the brackets must be positive before q/y is replaced; y = 0 is treated; Im û < 1 is checked wherever ρ is used; the closing condition keeps its form because b_0 is imaginary at 0 and π/2; the first cell contains t = 0, which is the second half of (I); |û| increases after the last cell. A mathematician would stop at findings 5, 6 and 7, and would miss the formula of finding 12.

**Does the program use these formulas?** Yes. I ran the functions of the final program with 300 bits at exact points (`prog300.py`, `fine_field.py`):
`Outer.neck` equals the right sides of (12.1) (671 values, 2e-53), and with the true q/y it equals nF_W/y and nG_W/y from the Hamiltonian (5e-35). `neck_table` was never above a sampled minimum of g_φ (400 entries). `field` equals (12.3) (400 points, 2e-49, with more iterations and terms). The radius of `tide_rest` is the bound of the text with M = 8.
`shoot`, `orbit` and `ray` against my own integration of the flow in (Z, ŵ) and direct values of (2.1): 720 parameter points, 336,047 comparisons (`orbit_ray.py`). The enclosures DQ and mean of `ray` against the difference quotients themselves: 307,511 comparisons (`dq.py`). No violation.

## The changes of the program

I compared the syntax trees of the two files without comments and doc strings, after mapping the renamed local names back (`astdiff.py`; no new name was in use before). These are all changes of the code:

| change | answers remark | judgement |
|---|---|---|
| `level`: returns nan unless Im(u/k) < 1 | 1 | correct and sufficient. Every accepted Picard set has passed it. Tried: 1, [0.9, 1.1] and nan give nan; `shoot` with a huge alpha returns None |
| `inner`: all entries of the parts must be finite | 2 | correct; otherwise the box is halved |
| 7·g/20 instead of 0.35·g; 5r > 4 instead of r > 0.8 | 3 | exact now |
| `halves` raises an error instead of an assertion | 6 | correct, also with `python3 -O` (tried) |
| maxima rounded up (`math.ceil`) | 13 | correct: 0.02168 and 0.07007 |
| renamed: q → root, rho1; K → f; W → DY; c, s → cx, sx and others; `NAN` as a constant; one line split | 12 | no effect |

Remarks 4, 5, 7, 9, 10, 11, 14, 15, 16, 17, 19 are answered by comments; I checked each of them, they are true. Remark 8 is answered in part (finding 9), remark 12 nearly (finding 15). Remark 18: the numbers 0.1 and 0.05 have a comment, the 4 in l. 451 is covered only by the general sentence at the top. So all 19 are dealt with, and nothing that matters is open. I read every comment of the final program; apart from findings 9, 15 and 16 they are true.

## The phrase about the audit (section 10, l. 296)

"No unsound step, no wrong formula, no part of the domain omitted; the accepted boxes … fill the domain exactly" is what the audit says. "All box counts stayed the same" is true: all 64 lines are equal. The phrase is fair, with two reservations. The list of changes is not exact (finding 10). And it does not say that the audit found a condition that the program used without checking it. I would write:
"It found one condition that was used without a check (Im û < 1 in the integration of B; it holds, and the program checks it now)."

## Numbers and runs

- **Log.** 32 lines in each part, every interval of p has length 1/128, they join without gaps from 1/4 down to 0 (exact fractions, `logs.py`). The sums are right.
- **Texts.** 0.9.0, 3.6.0, 261,068, 1475, 231, 4 minutes (251 s), 58 minutes (3496 s), 2,005,259, 55, 24 agree with the files. 2,327,448: see finding 2. The number of processes is not in the log (CPU time / total time = 13.9).
- **Complete run** with 12 processes, 08:56:01–09:01:27 UTC: status 0, 325 s, 64 minutes of CPU time. All 64 lines of counts, both lines PROVED and the largest values are identical to `arb.log`.
- **Second complete run** with python-flint as the only package that could be imported, 09:31:54–09:36:36 UTC: the same.
- **Third complete run with my own bookkeeping** (`cover2.py`, program unchanged, its functions wrapped): in all 2048 + 1024 tasks the undivided boxes fill the slab (exact volume for (O); 51,200 random points, each in exactly one box and in an accepted cell); in all 1475 parameter boxes the directions fill [0, 2π] for each of the 32 parts of s.
- **Tests of the README**, from a copy with the same relative paths, limited to 12 processes: 7 s, 3 min 20 s, 1 min 2 s. Status 0, and the output is identical to `arb_test.txt`.
- **Negative controls:** with 10 instead of 24 in (T), and, without the neck criterion, with 0.4 instead of 0 for F_W/(8p²) in (O), the program stops with an error (status 1) and prints no PROVED.
- **README commands:** they can be run as written from the main folder, apart from finding 4. The expected outputs are right.

## What I did not check

- FLINT/Arb, python-flint, Python. Lemmas 1, 3, 5, the identities of sections 3 and 5, sections 9 and 11, the first two proofs, and the parts of the README about them.
- The audited program as such: I compared its functions with reference values, but I did not repeat the audit.
- A run with 14 processes, macOS and Windows, a real new virtual environment (I only blocked the other packages).
- My reference values are floating-point or 60-digit numbers, not enclosures.
- Once I wrote a temporary copy of the program to `/tmp` by mistake; I deleted it at once. Everything else is in `reviews/scratch_arb2/`.
