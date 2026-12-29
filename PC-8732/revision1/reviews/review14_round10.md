FINAL

# Review 14, round 10: the sentences that were changed after round 9

Fresh context. "The text" is `revision/step4_stationarity.md` (II.3 of the package). "The changed package" is the test copy `scratch/r7/applied9/` (`final_proof.md`, `final_README.md`, `final_issue.md`); its line numbers are used with these names. "The first version" is `prior/package/`. Reviewed versions (md5): text a8a49563…, `changes.md` 5d513a45…, `/workspace/README.md` 5832b43f…, `/workspace/status.json` c3d93567….

Result: no FATAL, no GAP, no MINOR, three points of WORDING. None of them touches the proof, the constant or the status "proved". (The author has corrected all three since; see the addendum at the end.)

## Objections

### 1. WORDING. What the first version needed (`changes.md`, l. 5, head; new in this round)

*Sentence.* "To know the mass of the hole and to place the packets relative to it, step 4 has always needed that the mass and the recoil of the hole fluctuate as in Hawking's calculation (statements 2 and 3 of A2)."

*Why it fails.* For the recoil this is right. For the mass it is not: the first version did not take the mass from statement 2, it read it off from the earlier radiation, at the cost O(ln S₀) for every slot. `changes.md` quotes this itself (item 19, "Old": "The mass and the position of the hole, relative to which the packets are defined, can be read off from the earlier radiation."); the old paragraph "*Labels.*" (first version, `proof.md` l. 624) says the same. The text has it right in two places, and the new sentence contradicts them: l. 29 ("Step 4 of II.1 used its statement 3 without naming it … Its statement 2 is needed here for the mass of the hole") and l. 389 ("The package reads off the mass and the place. … Here the mass is known well enough from statement 2 of A2."). What is needed now is stated correctly everywhere; wrong is only what is said about the first version, and only here.

*What settles it.* For example: "To place the packets relative to the hole, step 4 has always needed that the recoil of the hole fluctuates as in Hawking's calculation (statement 3 of A2). II.3 uses statement 2, too, to know the mass; the first version read off the mass from the earlier radiation."

### 2. WORDING. Two things that go wrong when II.3 is put into `proof.md` (`final_proof.md` l. 725 and 735; `changes.md` l. 3; text l. 7)

a. *The marker.* In the test copy the line "*[solution.md lines 1112–1113]*" (l. 725) stands directly above "## II.3 The stationarity step, written out" (l. 727). The heading "## References (all opened during this work …)", to which it belongs, comes only at l. 1308. By the rule at the head of Part II (l. 131: "Each included piece starts with a marker *[solution.md lines a–b]*") this says that II.3 is lines 1112–1113 of the run's `solution.md`. That is false, and it contradicts l. 7, 125 and 130 ("It is not part of the run's text"). The cause is the instruction in `changes.md`, l. 3: "after II.2 and before the reference list". The marker (first version, `proof.md` l. 720) is the first line of the reference list, and the instruction does not say so.
*What settles it.* In `changes.md`, l. 3: "… before the marker *[solution.md lines 1112–1113]* of the reference list", and II.3 inserted there.

b. *A pointer to a file that the package does not have.* Head of II.3 (text l. 7, changed in this round): "The changes in `proof.md` that follow from this text are listed in `changes.md`." The table "What is in this folder" (`final_README.md` l. 69–77) has `revision/checks/` and `reviews/`, but no `changes.md`. In the package the list for Part II is at the head of Part II ("Later changes for the stationarity step"). This does not mislead about the proof; it is in the same paragraph in which the paths of the scripts were just adapted to the package.
*What settles it.* "… are listed at the head of Part II and, with the old wording, in `revision/changes.md`", and one more row in the table; or only the first half.

### 3. WORDING. Who wrote and who checked the changed parts outside II.3 (`final_proof.md` l. 106; `final_README.md` l. 64 and 65)

a. §I.6, item "**The audit**": "… and checked Part II against the run's files by its own script." This is the same statement as the one in l. 105 that round 9 objected to and that now reads "II.1 and II.2 were checked by script against the run's files before the changes for the stationarity step". The audit saw the first version. After the changes Part II contains II.3 and the replaced paragraphs of Step 4 and of the proof of Theorem 9.
*What settles it.* "… and checked II.1 and II.2 of the first version against the run's files by its own script" (item 12 of `changes.md`: three sentences instead of two).

b. `README.md`, "Run details": "Claude Code agents (Claude Opus 5.5), supervised by the human, … wrote Part I, this README and `verify/check.py`, and ran the checks; a separate agent (Claude Opus 5.5, fresh context) audited the package." The new item after it says only of II.3 that it was written later and that "The deep review and the audit have not seen it." But the sentences of Part I and of the README that matter most here (the label "proved" of the lower bound, §I.4, item 1, "The stationarity step (closed)") and the replaced paragraphs in II.1 and II.2 also come from the second run, and the deep review and the audit have not seen them either. As it stands, l. 64 attributes them to the first agents and says that they were audited.
*What settles it.* In the new item: "`proof.md`, II.3, and the changes that go with it in Part I, II.1, II.2 and this README were written after that by a second autonomous run … The deep review and the audit have not seen them."

## Answers

### (a) The five objections of round 9

1. **Yes.** All four places now have the half-sentence (`final_proof.md` l. 11 and 108, `final_README.md` l. 3, `final_issue.md` l. 103), and it is true.
2. **Yes**, for every place that it names. The two general sentences no longer claim completeness. The list "Later changes" is exact: I compared it with every difference between the first version and the changed II.1 and II.2, in both directions. "Seven places" in item 14 is right. The line numbers of `proof.md` in l. 32 to 39 of the old README (twelve in the proof map, two in "Where to start") are all too small by exactly two, as the new note says. The number P ≳ 10⁶ r_h is gone from Part I, and Part I, the README and the issue contain no new computed number, so what is said about `verify/check.py` is true again. (Two places of the same kind that round 9 did not name: numbers 2a and 3a above.)
3. **Yes**, in both places (item 8; text l. 480). Both sentences agree with (6.2) and (6.3).
4. a. **Yes** in the places that it names (text l. 29, 93, 98, 485; item 15; `/workspace/README.md`); but the sentence that was added in the head of `changes.md` goes too far, number 1 above. b. **Yes**; the next line of A2 is quoted correctly. c. **Yes**.
5. **Yes.** With the definition in the head, every sentence of the text with "the package", "Step 4" or "the proof of Theorem 9" is true (I read all of them), and all quotations in the text stand in the first version. The paths of the scripts are explained.

### (b) The changed sentences

One is false in one half and contradicts the text: number 1. One points to a file that is not in the package: number 2b. I found nothing wrong in the others. In particular the new sentences about the mass (text l. 29, 93, 98, 485; items 15 and 20) agree with each other and with section 1 of the text (mass within ln S₀ Planck masses by statement 2, counted to ε₃, ε₅ and δ₅) and with section 10.

### (c) The changed package, `/workspace/README.md`, `/workspace/status.json`

*Changed package:* numbers 2a, 3a and 3b. No sentence says more about the lower bound than is proved: wherever it is called "proved", S₀ → ∞, the form of assumptions 3 and 5 or a reference to II.3, and A2 are named in the same place or in the same paragraph.

*`/workspace/README.md` and `/workspace/status.json`:* nothing false or misleading. The two quotations from round 9 are word for word. The numbers that I compared with the stored outputs are right (0.97 to 1.03; less than 0.1 at P = 10⁶ r_h for the first two choices of parameters; ln S₀ = 4·10⁶; ten outputs, all passed; versions).

## Looked at and not counted

- `/workspace/README.md` l. 3 and `status.json` ("nine rounds", "thirteen reports", "The last reviewer wrote", "The last one (round 9)", M2) have to be brought up to date when this report is added. The quotation in the README stops in the middle of the sentence; it goes on: "; numbers 1 to 5 should be corrected before the changes go into the package." The README says just before that the smaller points are corrected, so nobody is misled.
- `/workspace/README.md` l. 9 ("Theorem 9 assumes A2 already; the short proof used it without naming it.") and `status.json` ("The short proof used A2 without naming it.") are true, because the short proof used statement 3 of A2. They stand next to "statements 2 and 3", so when number 1 is corrected, "used its statement 3 without naming it" (as in l. 29 of the text) would be exact here, too.
- `final_proof.md` l. 41, "*Lower bound after u_P* (Step 4, Theorem 9): **proved** … from assumptions 1–3 and 5 … and statements 2 and 3 of A2." This is the list for Step 4 and Theorem 9 (with its term Δ(u_P)), as the brackets say, and row 6 of the proof map is exact. The inequality in (B) also uses the value at u_P, that is Step 2 and assumption 4. The first version had the same list. A half-sentence "(and, for the value at u_P, Step 2)" would make it exact.
- The same item: "assumption 3 then fixes the averaged second moments". Short, but right up to the ends of the slot, which only make the bound larger; §I.4, item 1, says it in full.
- §I.4, item 1: "on which the left side does not depend". The item does not say of what; meant is the fall of the entropy of the hole in a slot.
- Text, section 11, table "All errors": the difference between the mass and M (section 1: 26 ln S₀/√S₀ and S₀^{−2/5}) has no row of its own. It is a part of ε₃, ε₅ and δ₅, which have rows.
- The line numbers in the proof map and the data of the first run in `final_issue.md` (see the brief).

## What I checked

- The two difference files are complete (I made them again from the versions of rounds 9 and 10). II.3 in the test copy is the text, byte for byte. I built the changed package again from `changes.md` and the text: identical with the test copy. So the changed files contain exactly what `changes.md` says.
- I read `changes.md` as a whole, the parts of the changed package that the brief names, and sections 2 to 10 of the text once in passing. I saw no error there; I did not derive the proof again.
- Besides the files of the brief I used: the task, the maintainers' request, the stored outputs of the checks, the first lines of the briefs of rounds 6 to 9 (what the reviewers were asked to read), and the two sentences of the verdict of round 9 that are quoted in the README and in the status file. I read none of the other reports before the objections and the answers were written (see the next section), and `log.md` and `plan.md` not at all.
- I did not run the ten check scripts again; I only read their stored outputs.

## The history of the review in the two files (added last)

When everything above was written, I compared what `/workspace/README.md` and `/workspace/status.json` say about the earlier rounds with the heads and the lists of objections of the thirteen other reports (I did not read them in full, except the one of round 9). The statements are true. There are nine rounds and thirteen reports before this one. Gaps were found in rounds 1 (there called "major"), 2, 4 and 5, none in round 3. The four reports of rounds 6 to 8 have no FATAL and no GAP; three of their authors refereed the whole text, one (`review10`) sections 1 and 9 to 11, with sections 3 to 8 taken as given. Round 9 has 0 FATAL, 0 GAP, 1 MINOR, 4 WORDING. Whether each repair is right I did not check again. After this comparison I changed no objection and no answer; I only made the sentence on the line numbers in answer (a) 2 exact and added the second remark under "Looked at and not counted".

## Verdict

Nothing is left that has to be repaired before the claim "stationarity step: proved, constant unchanged" may stand; numbers 1 to 3 are points of wording in the list of changes and in the description of the package, and should be corrected there.

## Addendum (2026-12-29, 11:17Z): the corrections that followed this report

Everything above is about the versions named at the top (stored as `reviews/round10_reviewed_version.md` and `reviews/round10_reviewed_changes.md`). While I finished the report, the author corrected the text (md5 b6a1d41a…), `changes.md` (3aad320f…), `/workspace/README.md` (a300aa68…) and `/workspace/status.json` (0b997ecd…). I looked at these versions, too.

*What I did.* I compared the first two files with the reviewed versions: `changes.md` differs in nine places (l. 3, 5, 33, 51, 68 with 72 to 74, 80, 218, 219, 229), the text in two (l. 7, and one new row in the table "All errors", l. 472). I built the package again from them: identical with the author's new test copy `scratch/r7/applied10/`. Against the reviewed test copy it differs only in `final_proof.md` l. 41, 77, 106, 107, in the place of the marker and in the two places of II.3, in the new item and one new row of the README, and in l. 71 of the issue. II.1 and II.2 are the same as before, so the list "Later changes" at the head of Part II is still exact.

*Result.* Numbers 1, 2a, 2b, 3a and 3b are settled: the head of `changes.md` now says the same as the text about statements 2 and 3 of A2; the marker (now l. 1307) stands directly above "## References" (l. 1309); `revision/changes.md` is in the table of files; the audit is said to have checked II.1 and II.2 of the first version; the README and the issue say that the changes outside II.3 come from the second run, and the README says that the deep review and the audit have not seen them. The other changed sentences are true: "(and, for the value at u_P, Step 2)", "The fall of the entropy of the hole in a slot does not depend on them", and the new row for the mass. The row agrees with section 1 (l. 39); at S_BH = S₀/50 I get 25.1 ln S₀/√S₀ and 0.67 S₀^{−2/5} of M.

*`/workspace/README.md` and `/workspace/status.json`.* The changed sentences are true: ten rounds and fourteen reports; "used its statement 3 without naming it"; "after round 10 only wording was changed (in the list of changes and in the head of the text), and one row was added to the table of all errors". The quotation from the verdict of this report is word for word; it leaves out the second half (numbers 1 to 3 should be corrected), and both files say just before it that the smaller points are corrected. (A version of the README in between, 31661842…, said that five places of the list of changes were corrected and that no reviewer has read them. There are nine, and I have read them for this addendum. The sentence is gone.)

*Not counted.* When `changes.md` goes into the package, its head names `revision/step4_stationarity.md` and `prior/package/proof.md`, which the package does not have; meant are II.3 and the first version.

No objection is left. The sentence under "Verdict" holds for the corrected versions, too.
