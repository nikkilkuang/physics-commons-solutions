> **Header note (added for the submission).** This is the report of a checker before a release of the run: a subagent of
> the run, of the same model as the author (Claude Opus 5.6), with a fresh context and a brief written by the run; it is
> not an independent review. The report is unchanged below the line, except that the container path of the run folder is
> removed (`../EDITS.md`). Line numbers and versions in it refer to the files as they were when it was written; what it
> asked for was done by the run afterwards, as `../log.md` records. Its working folder (`reviews/scratch_*/`) is not
> included; its session record is in `../trace/subagents/` (see `README.md` in this folder). Folders and files of the
> run that it names (for instance `archive/`, `sources/`, `next_rev/`, the top-level `independent/`,
> `reviews/scratch_*/` and `solution/novelty.md`) are not included (`../EDITS.md`, section 6).

---

# Last check before the release: the 18 corrections, the records of the GCC runs, the last literature search, the README draft

Reviewer: agent with a fresh context. Start 2027-01-01 09:50:53 UTC, end 2027-01-01 10:13:54 UTC. My scripts and outputs: `reviews/scratch_arb3/` (`run/`, `tests/`, `sec12/`, `doc/`, `lit/`, `snap/`).
I worked only with local files, used no C or C++ compiler, and changed nothing outside this folder and this report.

| file | SHA-256 |
|---|---|
| `next_rev/solution.md` | `7f5ed10caedeaaba39ff9d207ad89215a1ba9623cb406addaaccc5cdeae4ff3b` |
| `next_rev/solution.html` | `4a17509e8f58ffa864ba3868c154adfaaed280fb166459f444004da61a025767` |
| `next_rev/solution.pdf` | `9c5b3105a7f6c71e0a445f41cee89d3bb829ed4c660b3730f271a62790bfea62` |
| `next_rev/novelty.md` | `c847ad831d93afd4478e402ec39e47514144363acbe331ac44d9efccfec297c6` |
| `next_rev/code/arb/theorem4.py` | `3189614085cc1138d3043986b5b07ee570788358202d087ff2e713d8887f979b` |
| `next_rev/code/arb/test_theorem4.py` | `a065883865f3626f6935c9df7dcba9fb054a8e5176189cb08a62758dd38d25f6` |
| `next_rev/code/arb/algebra_arb.py` | `4bc35eb1a3587a304005bda994269db6fd5ddf15487befd412e9b3a85ace06e9` |
| `next_rev/code/reproduce.sh` | `ebef1f614ccb2b9b5314999f9043305689a07ff04ba9c8475c2757341d3a2938` |
| `next_rev/data/arb.log` | `4837d78c1191f48c7c8b57445c8d2039d8a6470ac0d2ffe66dd1c06b3a299571` |
| `next_rev/data/arb_test.txt` | `081b9c9e16010fde2061bd60edbe147426a0dcf67728ef7de6798e8237e91a08` |
| `reviews/scratch_arb3/README_new.md` | `acc3360e369d94787b570ecbc43bce7ebb97b52c41300e83d06bac4bf6651ec4` |
| `status.json` | `1fc9214d93957c7fee1ba346879a36320c27ef8ef42234942bcb43b23ffe1e2f` |

These files were the same at the end of my review. `log.md` got its entry of 09:51 UTC just after I had started; the older entries did not change.

## Verdict

**I found no error in the mathematics, the program, the numbers or the PDF and HTML files, and two complete runs of the final program prove Theorem 4 again with the stored counts; `next_rev/` can be released after three sentences have been corrected (findings 1 to 3; findings 4 to 8 are cosmetic, and none touches the proof).**
The statements about GCC are supported by the records, and no title or abstract in the stored search results contradicts the claim that the result is new.

## The 18 findings of `2027-01-01_arb_changes_check.md`

| no. | subject | state | remark |
|---|---|---|---|
| 1 | a_0 shown with cos²² in PDF and HTML | resolved | now `3\cos^2(2s)-1`; right on p. 13 of the PDF and in the HTML |
| 2 | "2,327,448 boxes" | resolved | 903,680 accepted and 261,068 empty boxes, as in my runs |
| 3 | more checks claimed than made | resolved | the README sentence has to be changed once more after this report: finding 3 below |
| 4 | packages for the tests | resolved | |
| 5 | letters with a second meaning in section 12 | resolved, small rest | `f` in (iii): finding 7 below |
| 6 | M not defined | resolved | the sums are written for n ≥ 9 |
| 7 | what the program shows in (i) | resolved | |
| 8 | "random points lie in accepted boxes" | resolved | "on five parameter slabs" (3 of (O), 2 of the second part) |
| 9 | comment on floating-point numbers | resolved | I went through all such constants; the comment is true |
| 10 | list of changes in section 10 | resolved | |
| 11 | smaller differences from sections 6–8 | resolved | the sentence in brackets is true |
| 12 | formula for b′ | resolved | |
| 13 | `portable/` is not by the other agent | resolved | |
| 14 | "repeats everything" | resolved | section 0 and lines 2–3 of `reproduce.sh` are true |
| 15 | names and comments of the program | resolved | |
| 16 | CPU time | resolved | "50 to 90 minutes"; the known runs took 52 to 85 |
| 17 | README: author, "final files" | resolved | the author is named; the second point is true since my runs: finding 1 below |
| 18 | `SHA256SUMS`, `__pycache__` | due at the release | there is no `__pycache__` in `next_rev/` now |

No correction brought in a new error in a formula or a number.

## My findings

None is an error or a gap in the proof or in the program.

### Unclear

1. **README draft l. 63: "The commands of the third proof were run on 2027-01-01 with the final files".** The author's records do not show this. The stored run ended at 09:46:58 UTC and the stored tests at 09:49:51, but `theorem4.py` was written once more at 09:50:07. The version that ran was not kept, so I cannot see what was changed.
   I have therefore repeated everything with the final file: the complete program in the author's environment with only python-flint (`/tmp/arbenv`), and the three test commands. All counts are the stored ones. So the sentence is true now.
   *Correction:* name the source: "… with python-flint and nothing else (`reviews/2027-01-01_last_check.md`)". Do not change `theorem4.py` any more, not even a comment; its checksum must stay `31896140…`. Otherwise the runs have to be repeated, or the README must say what was changed afterwards.

2. **`solution.md` l. 297: "Since then only the counting of the boxes for the output, names and comments were changed."** This is true for the program. But the sentence before it also speaks of section 12, and section 12 was changed too: letters, the form of (12.3) and (12.4), the formula for b′, the sentence in brackets. `algebra_arb.py` was adapted.
   *Correction:* "After that only the counting of the boxes for the output, names and comments were changed in the program, and letters, the form of some formulas and explanations in §12. A last check (`reviews/2027-01-01_last_check.md`) found the final §12 right; the complete run and all tests, repeated with the final program, gave the same counts."

3. **README draft l. 4: "… except the runs with the compiler GCC, the last literature search, and the corrections that the last two reports asked for."** This does not describe the gap correctly. The corrections asked for by the audit were checked (by `_arb_changes_check.md`). On the other hand, no later report says that it looked at the corrections that `_corrections_check.md`, `_additions_check.md` and `_additions2_check.md` asked for. I have now looked up the required ones in the present files: all are carried out.
   *Correction:* "What was added or corrected after it was checked separately (`2026-12-31_corrections_check.md`, `_additions_check.md`, `_additions2_check.md`; for the third proof `2027-01-01_arb_audit.md` and `2027-01-01_arb_changes_check.md`; `2027-01-01_last_check.md` for the last corrections, the records of the runs with GCC and the last literature search). No reviewer repeated the runs with GCC, and the few changes of wording that the last report asked for were not checked again. No human has checked the proof yet."

### Cosmetic

4. **`novelty.md` l. 97, on arXiv:2506.17867: "actions occur only in upper bounds and in a condition on orbits that are not linked with the retrograde orbit".** "Only" is not right. The paper also has a corollary about the Lyapunov orbit with the largest action (`CR3BP-arXiv-2.tex` l. 281, proof l. 983). It says nothing about the retrograde orbit.
   *Correction:* "actions occur only in upper bounds, in a comparison of the Lyapunov orbits with each other, and in a condition on orbits …".

5. **`novelty.md` l. 96: "The abstracts of those on arXiv were read".** For one of the 8 papers that cite arXiv:2407.19159 no abstract is stored: arXiv:2410.03352, on relativistic particle pushers. By its title it has nothing to do with the question.
   *Correction:* add "(of arXiv:2410.03352, on relativistic particle pushers, only the title)", or store the abstract.

6. **`novelty.md` l. 92: "neither mentions the three-body problem".** The list of references of arXiv:2612.50324 contains the book *The restricted three-body problem and holomorphic curves* (`main.bbl` l. 55).
   *Correction:* "neither treats the three-body problem".

7. **`solution.md` l. 57: "$f$ (in (4.1), in (7.2) and, with an index, in §12)".** In section 12 (iii) `f` has no index and a third meaning: one of the four functions of (5.8). It is defined there, so nothing is wrong in (iii).
   *Correction in l. 57:* "$f$ (in (4.1), in (7.2) and in §12)".

8. **`archive/ubcheck/gcc.sh` l. 15–17.** The part for the second proof works only on a processor with AVX-512: it builds with `-march=cascadelake`, and it does not copy the folder `portable/`. The script does not say so, and the README (l. 78) names the script without this condition. (From reading; I did not run it.)
   *Correction:* add to l. 2: "the second half needs a processor with AVX-512".

After the changes in `solution.md` the PDF and the HTML file have to be made again, and then `data/SHA256SUMS`.

### Remarks; no change is necessary

* `theorem4.py` l. 234, comment "F_W > 0 and G_W > 0 in all cells": cells that lie completely in |u| < t_1 k are left out, as they may be in (O). The function `check` counts such a cell as done (l. 199–200; the description of `direct`, l. 171, names the case). Leave the comment as it is, because of finding 1.
* `novelty.md` l. 82: after the whole announcement had arrived, only r1, r2, r3, s1 and s4 were asked again. The text says so. It is enough for the purpose: r1 and r2 return the 100 newest papers in math.SG, and in math.DS with the words Hamiltonian, three-body, periodic orbits or Reeb; r3 returns the newest papers with "three-body problem".
* README l. 36: with 12 processes the long test took 4 min 23 s here, not "2 to 3 min", because 13 runs then need two rounds.
* `status.json` does not mention the third proof yet. A draft of 09:51 UTC, `/tmp/status_new.json`, does. I read its field `verified` only: the statements about the third proof and about GCC agree with the files. "All commands of README.md for (1) and (2)" should have "except the one with CXX", as in the README.

## What I checked and how

**Section 12.** With an own sympy script (`sec12/alg12.py`) 24 identities, all true: (12.1) is (6.1), (6.2) divided by y; the case y = 0; (12.2) solves its equation, has period π, and b_0(0), b_0(π/2) are imaginary; the formula for b′; f_1 = f_0 − 64ν and its closed form; (12.3) follows from (7.1); both sums for n ≥ 9; (12.4) with its two end values; the closing condition.
The present (12.3) and (12.4) say the same as the forms in the snapshot. I read the argument in (iii) step by step: it is complete. I compared the sentence in brackets with the program: start [0, 16] for ρ, only the estimate of Q_2 after (5.10), 32 parts of s instead of 64, arithmetic of Arb. It is true.

**Program.** `same_code.py` with `field:f=f0`: the only differences are the counters, the returned numbers and the header. A box is accepted under the same condition as before. I read all comments and formulas of the final file against the text.

**Two complete runs of the final file with 12 processes.**

| | environment | UTC | time | CPU |
|---|---|---|---|---|
| 1 | the system's Python | 09:51:20–09:55:49 | 269 s | 3215 s |
| 2 | `/tmp/arbenv`, only python-flint 0.9.0 (FLINT 3.6.0), empty home directory | 10:05:26–10:10:09 | 283 s | 3368 s |

Both: status 0, no error output, two lines PROVED. All 64 lines of counts, the sums (903680, 261068, 1162700; 1475, 231, 682) and the largest values (23.944, 0.02168, 0.07007) are those of `data/arb.log`; only the lines with times differ.
In each of the 32 intervals of p in the first part accepted + empty + halved is the first number of the snapshot (sum 2,327,448), and the number of empty boxes is the same. Accepted + empty − halved is 64 per interval in the first part and 32 in the second, as it must be when every halved box gives two new ones.

**Tests with the final files** (09:59:01–10:05:12 UTC, status 0 each): 24 of 24 identities; 2,005,259 comparisons without violation; 55 of 55 planted errors found. The three outputs are identical with the stored `data/arb_test.txt`.

**Numbers** in section 10, section 0 and the README draft against `data/arb.log` and `data/arb_test.txt`: all agree.

**PDF and HTML.** Made again from `next_rev/solution.md` with `make_doc.py`: the HTML is byte-identical, the PDF differs only in date and identifier. So both files are made from the present text. I looked at pages 9–13 as images; all formulas of sections 10 and 12 are displayed correctly.

**GCC.** The statements in `solution.md` section 10, the README, `status.json`, `archive/README.md` and `log.md` agree with `gcc_run.txt`, `gcc.sh` and `gxx.sh`. The recorded checksums 8dc6d7e4… and f346b952… are those of `solution/data/outer.log` and `inner.log` and of the same files in `next_rev/`.
The proof programs and logs have not changed since these runs; changed are only the two `build.sh`, and the folder `independent/portable/` is new. The numbers of lines and the times are consistent. Two printed margins of the second proof have other last digits; the record says so and gives the reason. The test with `CXX` and `reproduce.sh quick` is recorded only as a note without output.

**Literature.** I read the stored answers with own scripts. The numbers of hits, the dates, the versions and the count of 26 new papers (15 of December) are right. The next announcement is on 2027-01-04 (UTC) according to the stored schedule.
I searched the titles and abstracts of all 483 different papers in the stored answers of the three searches (470 of them in `sources/search3/`) for "retrograde", and for words on least action together with words on the three-body problem, and looked at every hit. I also read the abstracts of the new papers of December and all titles in the two announcement lists of 31 December. No paper claims, proves or disproves that the retrograde orbit has the least action among all periodic orbits.
Also right: what is said about 2612.48586, 2612.49329, 2612.50324 (except finding 6), 2612.50378 and 2611.09034, the numbers of citing papers (8, 3, 0, 0), the data of Grisa's article, and the seven searches in the Commons.

**README draft.** I read it completely. What it and section 10 say about the reviews agrees with the reports (final review: "no gap found"; audit: no unsound step, no wrong formula, no dropped part of the domain, accepted boxes fill the domain exactly), except findings 1 to 3.
For finding 3 I looked up every required correction of the three reports of 31 December in the present text, scripts and README, and read what the author changed in `independent/build.sh`, `immintrin.h` and `run_actionmap.sh` after the last of them. I saw no mistake there.

## What I did not check

* The proof in sections 1–9, and the programs of the first two proofs. I only compared them with the versions that were reviewed. The programs are the same files. In sections 1–9 credits, a list of letters and the name rot(B) in section 9 were added or changed since the final review, but no other formula and no number of the proof; new since the last release is only the remark on `f` in l. 57.
* The runs with GCC were not repeated, and nothing was compiled. The GCC archive is no longer there, so its checksum could not be compared. That the stored logs were made with clang 22.1.8 is written in `log.md` and `build.sh`, but not in the logs.
* Nothing on the network: no state of arXiv, Semantic Scholar or the Commons after the stored answers; not the article of Grisa; not the supplement of arXiv:2612.30195. Both still have to be looked at by a person.
* Pages 1–8 of the PDF were compared only through the source, not looked at.
* The tests of the earlier reports were not repeated. For their corrections I only looked whether they are carried out.
* The final release: renewed `SHA256SUMS`, the swap, and the corrections asked for here.
