# Check of the changes made after the two follow-up reviews

Referee with a fresh context (AI agent), 2026-12-31. Object: `diff -r work/solution_v2 solution`, `README.md`, `status.json` (`solution/solution.md` with md5 4cf9fdcd…).

## Verdict

**The claim "full solution" still stands.** I found no changed sentence that is false and no check that became weaker. Vectors, certificates, statuses and type numbers are the same files as in the reviewed version. I found seven small points. None affects the result; 1–3 should be corrected, 4–7 are wording.

## Problems, by severity

1. **`solution.md`, 5.2 "Origin" (line 138): the comparison is incomplete.** The sentence is true, but it speaks of "the published inequalities that I know", and the auxiliary inequalities of arXiv:1104.3602, a paper in the author's own source list, were not compared. I count 53 of them with five or six variables, printed inside the proofs of that paper. Two exclude type 981: "L" in the proof of `ineq3.11` (TeX line 1470), value −1 for A=3, B=45, C=4, D=2, R=1, S=5; and "L1" in the proof of `ineq3.20` (line 1748), value −2 for A=1, B=5, C=3, D=2, R=4, S constant. None of the 53 excludes 346, 492, 973 or 1000, so J still does not follow. None excludes 333, 419, 612 or 1313, so the claims about F and C are not affected.
   *Correction:* say "the published inequalities that I compared", base the statement on 346, 492, 973 and 1000, and mention the two inequalities for 981. My scan is in `work/review_final_changes/last/` (`scan_e.py`, `scan6e.c`) and `own/dfz_ineq.json`.
2. **`verify.py`, `check_printed_tables` (line 310): a contradictory row is accepted.** The table of section 1 is read into a dictionary, so only the last row with a given name counts. With a second row "entropic, 138 orbits" before the right one, the result is still ALL CHECKS PASSED. The present text has no such row.
   *Correction (tested):* `C = cells(part('## 1.', '## 2.')); need(len(C) == 5, 'table of section 1'); T = {r[0]: r for r in C}`.
3. **`second_proof.py` and the extra scripts: checks disappear without assertions.** Section 8 says that each script stops with an error if a quoted number is not confirmed. The scripts use `assert`, which `python3 -O` or `PYTHONOPTIMIZE=1` switches off. Then `rule_i2.py`, `dual_check.py` and `pc5395_map.py` accept swapped type numbers, and `second_proof.py` prints "CDM=0 < 0" and SECOND PROOF CERTIFIED for a wrong instance. Normal Python rejects all of these. `verify.py` is not affected.
   *Correction:* `unset PYTHONOPTIMIZE` in both shell scripts, and `if not __debug__: sys.exit('run without -O')` in each Python script.
4. **Section 8, item E (line 307), `violations.json`:** only the stored instances and `min` ≤ `value` are tested, not that `min` is the minimum (a lowered `min` is accepted). The file is not a certificate. *Correction:* say so.
5. **Section 7, item 2 (line 281):** `search/one_copy.py` tests only copies over two or three variables; the repository log and the reviewer's program cover sizes 1 to 4. *Correction:* add "(over two or three variables)".
6. **5.5, after the Fact (line 201):** correct, but the hypothesis of Lemma 7 is not mentioned. *Correction:* add that it holds for every k≥2 because its left side is 0 here, and that h(W|XY)=0 is Construction 2 a).
7. **`status.json`:** "found no error in theorem, proofs or data" is true, but the first literature review did find a false statement about the literature and a novelty claim that was too strong (both corrected). *Correction:* say this there, and update the open issue about this last check.

## What I checked, and how

* **Text (question 1).** I read every changed sentence against its source. The 5.2 statement on arXiv:2509.12439, Claim 44 (iii), is true: my own program (all groupings, all 1,320 orbits) finds that the four variants exclude 23, 16, 41 and 99 orbits, all already excluded by ZY, and gives minimum 0 on all nine types of section 6. The credits to issue #504 and to the repository agree with `Proof.md`, the logs and the comment; quotations are word for word. Lemma 7 and Corollaries F and G are used correctly. I verified the steps of 5.5 by hand. The numbers in sections 2 and 8 are right.
* **Code (question 2).** I read the whole diff: every old check of `verify.py` is still there. Runs: `verify.py` and its self test (numbers as in section 8); `second_proof.py`; `extra_checks.sh` with compiler (9 of 9 ok); `reproduce.sh` with compiler and catalogue (4 min 12 s; all 10 rebuilt data files byte-identical; the response says 11). Tampered copies: `verify.py` rejected 46 of 52, `second_proof.py` 21 of 27 (among them every wrong choice of W or V), the extra scripts 11 of 13. The accepted ones were controls, harmless or true variants, parts documented as not checked, and points 2 and 4.
* **Follow-up reports (question 3).** All 14 and 11 points are resolved as `response_to_followup.md` says, apart from the gaps in points 2 and 3.
* **`README.md`, `status.json` (question 4).** Accurate. The difference between "complete" and "new" is clear. Nothing is overclaimed.

## Not checked

The proofs of J, F, C and of the Fact, and the Ahlswede–Körner lemma; unchanged text and code; the novelty search and works not on arXiv; the 13-variable inequality of issue #10743, which I did not see compared with the nine types anywhere; other compilers and Python versions.
