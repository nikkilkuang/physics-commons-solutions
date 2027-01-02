> **Header note (added for the submission).** This is the report of a checker of the corrections after the final review
> of the run: a subagent of the run, of the same model as the author (Claude Opus 5.6), with a fresh context and a brief
> written by the run; it is not an independent review. The report is unchanged below the line, except that the container
> path of the run folder is removed and three sentences that pointed to the run's instructions are reworded
> (`../EDITS.md`). Line numbers and versions in it refer to the files as they were when it was written; what it asked
> for was done by the run afterwards, as `../log.md` records. Its working folder (`reviews/scratch_*/`) is not included;
> its session record is in `../trace/subagents/` (see `README.md` in this folder). Folders and files of the run that it
> names (for instance `archive/`, `sources/`, `next_rev/`, the top-level `independent/`, `reviews/scratch_*/` and
> `solution/novelty.md`) are not included (`../EDITS.md`, section 6).

---

# Check of the corrections made after the final review (PC-2878)

2026-12-31, 06:28–06:53 UTC. Referee with fresh context; brief: `reviews/scratch_corrections/BRIEF.txt`. All tests ran in copies under `reviews/scratch_corrections/`.
Version checked: `solution.md` sha256 8e527fe9…, `novelty.md` d1bb02e8…, `README.md` 2afc4214…, `solution.pdf` 9908438f…, `solution.html` 2eba46ff…; nothing in `solution/` changed while I worked.
"P" is arXiv:2612.30195 (Kandel), `sources/2612.30195/x/main.tex`; "l." after P is a line of that file. Equation numbers of P were counted with `number.py`.

## Summary

| question | verdict |
|---|---|
| 1 difference | OK |
| 2 R1, scripts | OK |
| 3 R2, credits | **PROBLEM**: every credit that is there is right, and nothing called new was found in the sources, but the list is not complete |
| 4 new table | OK |
| 5 PDF and HTML | OK |
| 6 claim | OK for the mathematics; the text changes of question 3 come first |

No finding concerns the proof. The required changes are sentences. No program has to be run again.

## 1. Difference: OK

* Byte-identical with `archive/solution_final_reviewed/` (cmp): `iv.hpp`, `model.hpp`, `orbit.hpp`, `outer.cpp`, `inner.cpp`, `build.sh`, `run_outer.sh`, `run_inner.sh`, `summarize.py`, `data/outer.log`, `inner.log`, `outer.time`, `inner.time`. The proof programs of `independent/` (`*.cpp`, `*.hpp`) are unchanged too.
* Changed: `code/num/{actionmap,margins,scan1}.py`, `run_margins.sh`, `reproduce.sh`, `data/{margins.txt,evidence.png,SHA256SUMS}`, six scripts and result files in `independent/`, `solution.md`, `novelty.md`. New: `num/compare.py`, three test scripts and two result files in `independent/`, PDF, HTML. `data/SHA256SUMS`: 86 of 86 correct, and it lists every file except itself.
* `solution.md`, word by word after undoing `\operatorname` -> `\mathop{\mathrm}` (`normdiff.txt`): no statement, formula or number of the proof changed. The only changed number is the margin 0.0728 -> 0.0723 (l. 299), which belongs to the new table. ρ is now called rot(B) in §9.
* I checked every changed or added sentence. They are true except l. 331 (required change M3) and small inaccuracies in l. 24, 56 and 321 (see Optional). R1, R2(a), R2(b) and the five optional points of the final review are all done.

## 2. R1 and the scripts: OK

Clean copy, `NUMBA_NUM_THREADS=8`:
* `./reproduce.sh quick 8`: status 0 in 1 min 32 s including compilation, ALL OK, 0 violations; the five sample slabs are identical to lines of the stored logs.
* `./reproduce.sh tables 11`: complete run, status 0 in 3 min, all seven tables identical, ALL TABLES REPRODUCED.
* With stub programs I produced the following errors. Each gives FAILED and status 1, and a message names the table (except in the second case): program crashes; right table but program status 1; table not written although an old one was there; empty table; one number changed by 1e-4; last line missing; one line too many; nan; a changed word; error text in place of a table; stored table missing. A difference of 1e-10 passes, as intended.
* The real `run_margins.sh` with one failing mass ratio: status 1. Unknown mode: status 2.

## 3. R2, credits: PROBLEM (list not complete)

### 3a. What is credited is right
Compared with P: `solution.md` l. 24 (Theorems 4.1, 6.1: P l. 929, 1445), 34–35 (§3.5, §6.3 (59), (60): l. 652, 1499, 1512), 48, 56 (§§2, 2.4, 3.2), 61 (Lemma 3.3: l. 443), 64, 66 (Lemma 3.2, (17): l. 409, 470), 75 (Lemma 3.4: l. 474), 82 ((23): l. 592), 114 (Lemma 3.2; proof of Lemma 3.9: l. 621–648), 125 (§3.5), 171 (§2.4 (7)), 195 (Lemma 3.5: l. 498), 205, 207 (Proposition 3.8, ν: l. 612, 698), 264–266 (l. 1507), 313–328.
The special case of (6.2) is P (19) times a positive factor (40 digits). Also right: arXiv:2407.19159 Definition 2.1, Proposition 2.4, Theorem 3.6; arXiv:2612.41346 §2.1. The two sentences that called the term with Re(Z̄ŵ) new are gone everywhere.

### 3b. What is still missing
`log.md` (06:28) says that §§2, 3, 6 of P were read again. Most of the missing items are in the other parts: §§1.4, 4 and Appendices B, D. I confirmed the formulas numerically with 40 digits (`credits_num.py`, `credits_num2.py`, largest error 1.3e-37).

1. **A result that is proved again in §9 without saying so.** `solution.md` l. 270–271, 278: in the coordinate u every normal vector turns along B by an angle in (2π,4π), and B is non-degenerate. This is Theorem 4.1(3) of P (l. 934, used in l. 1507). The lower bound is also proved there in the same way: the inequality for X arg W_g passes to the limit u→u_B from every direction (l. 1036; again l. 1592). Only the upper bound is obtained differently (P: second angle; here: F_g>0). §11 names Theorem 4.1 only "for comparison", for uniqueness.
2. **The scheme of §2.** P §1.4 is called "a comparison of two speeds"; see l. 153 and §6.2, l. 1474: compare the speed of arg W_* at every point with another speed, "up to a term whose mean is zero", integrate over γ, "and nothing has to be known about γ". Proposition 2 is this scheme with ωλ(X) as the other speed. §0 and §11 mention the inequality of §6.3, but not that the argument is the same. The argument for lk≥1 and the sign ε=1 (l. 93–94) is in the proofs of Propositions 6.5 and 6.8(1) (l. 1505, 1590); lk≥1 is also Proposition 3.16(2) (l. 809).
3. **Formulas and parameters.**

| `solution.md` | in P |
|---|---|
| l. 79–83, (1.5): D=1−d₁ as parameter, c=D³g, κ, Γ_L (only R_L is credited) | (48) §4.5, l. 1212; (79) App. D, l. 2046–2049; l. 2061 |
| (1.6): 1−r≥D, so the bounds stay finite for D→0 | App. D, l. 2058 |
| (3.3), XS | (77) App. D, l. 2019; l. 1515 |
| (5.1) | (78) App. D, l. 2025; with k√R as variable l. 2128 |
| (5.8), first formula | (44) §4.4, l. 1134; proof of Lemma 3.9 |
| (5.9), 𝔟 and 𝔢 (only 𝔞 is credited) | (49) §4.5, l. 1216; (80) App. D, l. 2050 |
| §5: ρ=k²R, u_B=k⁻²b_B, regular at k=∞ | App. B, l. 1797 |
| l. 180: five variables (D,p,x,φ,ψ); l. 28, 85: the limits belong to the boxes | Table 2 region K, l. 1559; l. 1548, 122 |
| (7.1) and the formula for ρ−4 (only ν is credited) | (31), (30) §3.6, l. 705–706, rescaled |

So "§11 has the complete list" (`novelty.md` l. 33) is not true yet.

### 3c. Is anything called new already known?
I found nothing. P says about the action only that the area of a page is the Reeb period of B (Proposition 3.16(1), l. 808). arXiv:2612.32098, 2612.41346, 2606.12912, 2108.04581 and 2412.01777 contain no inequality for the action of the retrograde orbit (text search; I read only parts of these papers). arXiv:2407.19159 treats symmetric orbits on small parameter sets and says that numerical experiments suggest the general statement.

One gap: P has a **supplement** (doi 10.5281/zenodo.25313071, l. 2293). It "compares one or two periodic orbits with the volume of the energy surface" (l. 85, 2274). This is a statement about actions and may contain a bound for the action of B, and (T) is called new. The supplement is not in `sources/`, and no file says that it was not opened.

### 3d. The sentence about the plan (l. 331)
`task.md` does not contain the plan, so a reader cannot check this sentence. The run's instructions contain the plan, and they also name "the angle arg W_*" of P as a candidate for the angle. So "the choice of the angle … worked out here" claims too much. Own work is the coefficient 2/k² of the correction term (the term itself is in §6.3 of P), ω, the cut-off radii and the proofs.

## 4. New table: OK

* I evaluated Xφ/(ωΛ) with own code from the definitions only (`tools/chk_margins.py`): Hamiltonian (1.1), field by differences, own integration of u_B, W_* of §4 with the power σ, φ differentiated along X. Seven parameter points (μ from 0 to 0.9999, k/k_c from 1 to 2.5), all 77,184 phase points each, in all three zones of |u|. The largest difference to `margins.py` is 5e-8, or 3.4e-7 at points closer than 0.001k to B. Minimum and maximum agree with the table in all printed digits.
* So `margins.py` uses φ and ω of §§2, 4. Its σ is C¹ with slope at most 1.05/ln 2, which is enough for Proposition 2.
* l. 299 states what `data/margins.txt` shows: 14 mass ratios, 6 energies, 77,184 points each, all values in (0,1); smallest distance to 1 for k≤1.1k_c 0.07231; distance·k³ between 11.97 and 12.00 at 2.5k_c; smallest value 0.50481.

## 5. PDF and HTML: OK

* HTML: all 823 formulas and 84 code pieces equal the source, the text is equal word by word, all 30 equation numbers are there, no conversion remains.
* A copy of the conversion script (`archive/staging/make_doc.py`), run on the present `solution.md`, gives the same HTML byte by byte and the same PDF pixel by pixel; so both files belong to this version. I looked at all 11 pages, and at the dense formulas (1.5), (1.6), (4.1), (5.2)–(5.10), (6.1), (6.2) enlarged. They are correct.
* Small difference: the HTML shows the items (a), (b), (c) of Theorem 1 and Lemma 1 as "a.", "b.", "c.".

## 6. The claim "full solution"

* Theorem 1 answers both parts of the question in `task.md`, for all 0<μ<1, all E<L₁ and both components. The README states the theorem correctly.
* README commands of the second proof in a clean copy: 46 s with 4 threads, "0 NOT proved", "0 NOT proved", "NOT proved 0", same numbers as stored. Mutation tests: 23 of 23 and 11 of 11 detected. Versions, 113 and 730 lines, file list and the numbers of §10 on the second proof are right.
* I found nothing in the README that the files do not support, except that §11 does not yet list everything that is from P (README l. 14).
* Nothing mathematical stands against the claim.

## Must be changed before the claim

**M1.** Add the missing credits (3b) in §11, and at the place of use for items 1 (§9) and 2 (§2 or §0). Text that would be enough:
> §2: the scheme of Proposition 2. There too the speed of arg W_*, corrected by a term with mean zero, is compared at every point with another speed, and integration over the closed orbit gives the result without any knowledge of the orbit (§§1.4, 6.2, Proposition 6.5); also the argument for lk≥1 and ε=1 (proofs of Propositions 6.5, 6.8(1)). There the other speed is the rotation of the linearised flow, here it is ωλ(X).
>
> §9: that every normal vector turns along B by an angle in (2π,4π) in the coordinate u, and that B is non-degenerate, is contained in Theorem 4.1(3). The lower bound is obtained there in the same way, the upper bound from a second angle, here from F_g>0.
>
> Formulas that are also there: (1.5) with the parameter D (there d̄) and the reason why (1.6) stays finite for D→0 ((48); (79) and the text after (80)); XS in (3.3) ((77)); (5.1) ((78)); 𝔟 and 𝔢 in (5.9) ((49), (80)); the first formula of (5.8) ((44)); the scaling ρ=k²R, u_B=k⁻²b_B (Appendix B); (7.1) and the formula for ρ−4 ((31), (30)). The five variables of §6 are those of region K in Table 2 of §6.3, where the limits also belong to the boxes.

**M2.** `novelty.md`: l. 33 "complete list" must be true after M1, or be replaced by "a list". L. 32 "No statement about the action": say what the paper has (area of a page = period of B). Then either open the supplement and report what it says about the action of B, or say that it was not opened. In the second case say so also where (T) is called new (`solution.md` l. 330).

**M3.** `solution.md` l. 331: say that arg W_* was also named in the run's instructions as a candidate for the angle; own work is the coefficient 2/k² of the correction term, ω and the proofs.

**M4.** After these edits make PDF, HTML and `data/SHA256SUMS` again, and bring README l. 3 and `status.json` up to date.

The proof is not touched, so I do not think that another review is needed. It is enough to compare the new sentences with the lines of P given above.

## Optional

* l. 56: t is the distance from u_B in §§5, 8, 9 (in §4 the letter is τ); h is also the step length in §7.
* l. 321: the maps I, J are defined in §6.2 before Lemma 6.4, not in the proof of Proposition 6.5.
* l. 24, README l. 9, `novelty.md` l. 32: lk≥1 is in Theorem 6.1, which contains Theorem C, but not in Theorem C itself.
* §11 could name Proposition 3.11 (X arg W_*>0 for all parameters), of which the left inequality in (0.1) is a variant.
* README: name the conversion script (`archive/staging/make_doc.py`) and its packages; HTML: labels (a), (b), (c).
* An accepted Commons result on disk-like global surfaces of section (PC-1147, issue #2712) is related. No file mentions it and I have not seen it. `novelty.md` could say whether it was looked at.

## Not checked

* `reproduce.sh full` was not repeated: programs and logs are byte-identical with those of the final review; I ran only the five sample slabs.
* `independent/run_all.sh` and `controls.sh` were not run (the start of this run was refused in my session). I read their stored output and ran the three proof commands and `build.sh`.
* No network: the supplement of P, and literature that is not in `sources/`.
* The proofs in P. The HTML in a browser; I checked its formulas and structure, not its appearance.
