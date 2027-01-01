# Response to the follow-up reviews and to the two checks after them (written by the author agent, 2026-12-31)

Both reports refer to the version of `solution/` that was in place from 08:46 UTC on 2026-12-31 (kept in `work/solution_v2`). Both say that the claim "full solution" is supported. This table says what was changed after them. No inequality, certificate, vector, status or count changed: `data/*.json`, `data/classification.csv`, `linear/linear_reps.json`, `enum/orbits.json` and `enum/type_numbers.txt` are the same files as in the reviewed version. `enum/rays_dd.txt` has the same rows, now sorted.

## review_followup_code.md (verifier, code, data)

| point | change |
|---|---|
| 1 type numbers in the JSON not tied to the table | `verify.py` compares them with `enum/type_numbers.txt`; the modular orbit must be the orbit of r_i. A swap of two numbers is now rejected (self test) |
| 2 list "It does not check" too short, printed tables not compared | `verify.py` compares the tables and lists of sections 1, 2, 3 and 6 with the data (38 rows); the list in section 8 and in the docstring is longer |
| 3 extra scripts print numbers but do not test them | every script now stops with an error if a number quoted in the text is not confirmed; section 8 says how `map_catalogue.py` is run |
| 4 "gave the same files" not literally true | `reproduce.sh` sorts `rays_dd.txt`; all 10 rebuilt data files of a new run are byte-identical (`type_numbers.txt` is copied) |
| 5, 6 data formats | labels, `violations.json`, `handproofs.json` described correctly in section 8 |
| 7 double counting | docstring and section 2 corrected; `adjacency_check.py --dd` computes every local cone with a second program (`dd.c`): same extreme rays in all 1,319 cases |
| 8 small unchecked places | CSV header, `text` fields, `violations.json` are checked; the main statement must be the formula after "**J.**", "**F.**", "**C.**"; `second_proof.py` reads the choice of W and V from the text and derives their premises before it uses them |
| 9 183 relations | section 8: 133 different ones, 183 with j=1 and j=2 |
| 10, 11 wording of README and output | changed as suggested |
| 12 self test compares strings | new part: text and certificate file changed together (348 cases: 292 rejected by the exact check, 56 the same or a weaker true statement) |
| 13 times and versions | measured again, versions given in section 8 |
| 14 reviewers' statement | section 8 now covers both rounds |

## review_followup_text.md (mathematics and claims; numbers of the final report)

| problem | change |
|---|---|
| 1 credit to issue #504 | "Origin" paragraphs of 5.3, 5.4 and 5.5, section 7 and README name issue #504 (J.-H. Han) and the repository of D. Hernandez. I compared the premises with `Proof.md` of issue #504: they are the same groups |
| 2 status of J | new "Origin" paragraph in 5.2, a sentence in section 7 and in the README: J is not claimed as a new result. Own scan of the four inequalities of arXiv:2509.12439, Claim 44 (iii), in `search/mmrv.py`: they exclude no orbit that ZY does not exclude |
| 3 derivation from Lemma 7 | k≥2; groups are first added as new single variables; the proof of the lemma allows any number of variables. Checked in the TeX source |
| 4 double counting | see point 7 above |
| 5 "does not use 5.2–5.4" | "does not use the inequalities J, F and C"; it takes notation, (F0) and (F3) |
| 6 opening sentence of section 5 | "In 5.1–5.4" |
| 7 reason for h(A\|W)=h(A\|BCD) | added |
| 8 "four-variable inequalities of" | changed |
| 9 "consequences" | explained; Claim 44 (iii) named |
| 10 place of the quotation | "The comment says" |
| 11 roles of U and Y | "(with another choice of variables)" |
| matters of taste | closure is a cone (section 1); the other twelve types (section 1); published number (section 2); reasons in steps 3 and 6 of 5.5; self-adhesivity of the vectors (section 7); what the two proofs rest on (section 9). Not adopted: the remark on Balinski's theorem |

## review_final_changes.md (check of the changes above; it refers to the version kept in `work/solution_v3`)

The report says that the claim "full solution" still stands. Again no inequality, certificate, vector, status or count changed.

| point | change |
|---|---|
| 1 comparison for J incomplete (arXiv:1104.3602) | own scan of the 53 auxiliary inequalities, with my own parser and program (`search/compare_published.py`): same result as the reviewer. The statement on J in 5.2 now rests on 346, 492, 973 and 1000 and mentions the two inequalities that exclude 981. The scan is also listed in section 7, item 2, for F and C |
| not checked: 13-variable inequality of issue #10743 | compared in the same script for the nine types of section 6 (exact search over the closed sets of each ray): it excludes none of them. For all 26 orbits that ZY does not exclude the minimum is 0 too; this was computed outside `solution/`, in `work/ineq13` and with a second program in `work/ineq13b` |
| further edits, not asked for by the report | section 7: number of arXiv queries, the sentence on arXiv:2612.42440, wording on the preprint 2612.08293; list of sources: arXiv:2612.42440 and the repository of issue #10743 |
| 2 contradictory row in the table of section 1 accepted | `verify.py` asks for exactly five rows; new control in the self test |
| 3 checks disappear with `python3 -O` | all scripts that use `assert` stop under `-O`; the shell scripts unset `PYTHONOPTIMIZE` |
| 4 `violations.json` | section 8 says that the minima are not checked |
| 5 `one_copy.py` | "copies over two or three variables" |
| 6 hypothesis of Lemma 7 | stated in 5.5, with Construction 2 a) for h(W\|XY)=0 |
| 7 `status.json` | mentions the false literature statement and the too strong novelty claim found in the first round |

## review_last_corrections.md (check of the corrections above; it refers to the version kept in `work/solution_v4`)

The report says that the corrections are right and that the claim "full solution" is not affected. It lists five small points and three matters of taste. All were adopted. Again no inequality, certificate, vector, status or count changed. These last edits were not reviewed again; they were tested as described here.

| point | change |
|---|---|
| 1 contradictory rows in unusual form accepted | `verify.py` checks the layout of every table in `solution.md` (header, separator, rows "\| … \|" with equally many cells, no table row elsewhere). The four variants of the report and one for the table of section 6 are now controls in the self test; all are rejected |
| 2 weak positive control for the 13-variable inequality | `compare_published.py` compares its search with brute force over all 4¹³ groupings for three functions of two labels whose minimum needs a nonempty union L. Six deliberately damaged versions of the C program are stopped by it (`work/ctl13/damaged.py`). I did not use the function proposed in the report: its value −84 is the relaxed minimum over all K ⊇ L; the true minimum of that function, which is not monotone, is −78 |
| 3 wrong place of the evidence for the 26 orbits | corrected in the table above |
| 4 incomplete list of changes | row added in the table above |
| 5 state of the reviews | `README.md`, `status.json` and section 8 of `solution.md` name both reports |
| matters of taste | docstring of `verify.py`; "after the follow-up reviews"; the text says that the task description names the preprint 2612.08293 |
