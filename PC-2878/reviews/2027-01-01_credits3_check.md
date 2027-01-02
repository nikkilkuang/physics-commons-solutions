> **Header note (added for the submission).** This is the report of a third checker of the credits of the run: a
> subagent of the run, of the same model as the author (Claude Opus 5.6), with a fresh context and a brief written by
> the run; it is not an independent review. The report is unchanged below the line, except that the container path of
> the run folder is removed (`../EDITS.md`). Line numbers and versions in it refer to the files as they were when it was
> written; what it asked for was done by the run afterwards, as `../log.md` records. Its working folder
> (`reviews/scratch_*/`) is not included; its session record is in `../trace/subagents/` (see `README.md` in this
> folder). Folders and files of the run that it names (for instance `archive/`, `sources/`, `next_rev/`, the top-level
> `independent/`, `reviews/scratch_*/` and `solution/novelty.md`) are not included (`../EDITS.md`, section 6).

---

# Check of the last changed passages (`solution.md`, `novelty.md`, `README.md`, `status.json`)

Reviewer: AI agent with a fresh context. Scope: only the passages that no reviewer had seen. Not in scope: the proof, the programs, a new literature search.

- Start: 2027-01-01 14:11:59 UTC. End: 14:25:07 UTC.
- SHA-256 as I read them at the start:
  - `next_rev/solution.md`: `fc27ba61c47b3bcbdf2e43a1953f60a58f4299ef761fd6dfba1e02bbe449b8dd`
  - `next_rev/novelty.md`: `9fec09e4666830093e01ba083e939e37d75b25435010a678cf5ef8c9c2c0efa5`
  - `README.md`: `b6df9e591a1b5c6237e731b36c7694e94a45fc1da49a63d27245ecd0a68984d4`
  - `status.json`: `ca89e4c2017cf3e5e27ba06e45f4835f0a0df77a058fa76d229f74b83f312d66`
  - compared with `/tmp/rec/next_rev/solution.md`: `50f779d54e2e04cbccb3eb15c948d85fe089b4a50030e4bf0228c47de186cd3d`
- At the end: all four files have the same SHA-256 as at the start.
- I changed no existing file and used no network. My scratch files are in `reviews/scratch_credits3/`.

"The paper" is arXiv:2612.30195, version 2. Line numbers (l.) are those of the files named above.

## Verdict

**The changes in `solution.md` do what the last report asked for, and they are true, except for one phrase (no. 3). No formula was changed by accident. The result, the claim and the statements on what is new are right in all four files.**

There are six things to correct (nos. 2 to 4 are mistakes, 1 and 5 omissions, 6 is an update). All are wording; none touches the mathematics.

| no. | file | level |
|---|---|---|
| 1 | README l. 20: it does not say that the plan of the proof came with the instructions | important omission |
| 2 | README l. 34: one sentence is false, the next one is now out of date | mistake |
| 3 | `solution.md` l. 222: "is Birkhoff's idea" is more than the sources say | small mistake |
| 4 | `novelty.md` l. 9: "it does not compare actions" is not known for the unread supplement | small mistake |
| 5 | README l. 27–31: requests made in the reports are left out or called too mildly | incomplete |
| 6 | `status.json` l. 5: "not checked again" is out of date with this report | update |

One further point is for a person to decide (no. 7: four works in the list of references were not opened). Everything after that is optional.

If the wordings below are used as they stand, no further check is needed.

## Problems, in order of importance

### 1. README l. 19–20: the origin of the plan is missing (important omission)

*What is there:* "New is the comparison with the contact form, that is, with the action, for all parameters, and the bound for the action of B."

*What is missing:* `solution.md` l. 3 and l. 387 say that the plan for exactly this comparison (an angle on the complement of B whose speed along the Reeb field is less than 2π/A(B), with `arg W_*` as one candidate) was part of the instructions with which the AI agent was started.
The README says in l. 4 that text and programs are the work of AI agents, and it calls the comparison new, but it does not mention the plan. A person who reads only the README gets a wrong picture of who had the idea.

*Proposed wording,* new sentence at the end of l. 20:

> The plan (bound the action from below by an angle on the complement of B whose speed along the Reeb field is less than 2 pi/action(B), with `arg W_*` as one candidate) was part of the instructions with which the AI agent was started; the coefficient, omega, the cut-off radii and the proofs were worked out here (`solution.md` §11, "Origin of the plan").

### 2. README l. 34: one false sentence, one that is out of date (mistake)

*Text:* "The other reports check the corrections that were made after these. The last ones, asked for by `2027-01-01_credits2_check.md` (wording, places in §11, no formula), were not checked again."

*What is wrong:*
- `2026-12-31_independent_verification.md` is one of the other reports. It does not check corrections: it is the report of the agent that wrote the second proof. The README names it nowhere.
- `2026-12-31_additions_check.md` and `2026-12-31_additions2_check.md` check additions (other builds, the Commons solutions, the volume test, `portable/`), not only corrections.
- The last corrections are checked now, by this report. Also new and unchecked until now were the last sentence of `solution.md` l. 373, the top of the README and the summary in `novelty.md`; the README did not say so.

*Proposed wording:*

> `2026-12-31_independent_verification.md` is the report of the agent that wrote the second proof. The other reports check additions and corrections that were made after the first ones. The last one, `2027-01-01_credits3_check.md`, covers the corrections asked for by `2027-01-01_credits2_check.md`, the newest sentence of §11, the top of this README and the summary in `solution/novelty.md`; the changes of wording that it asked for were not checked again. No reviewer repeated the runs with the compiler GCC.

### 3. `solution.md` l. 222 (§7): "is Birkhoff's idea" (small mistake)

*Text:* "To find a symmetric orbit from two orthogonal crossings of the axis is Birkhoff's idea; he shoots from both sides of the primary and shows that two curves cross (as explained in arXiv:2506.17867, §5)."

*What is wrong:* the first half says that Birkhoff was the first. The two sources named there do not say this. arXiv:2506.17867, §5, says that he "used the shooting method to prove the existence"; arXiv:2407.19159, §3.1, says "Our argument follows Birkhoff's original argument".
From my memory only, not from the files: Hill (1878), Poincaré and Darwin (1897) used orthogonal crossings before 1915. The phrase was proposed by the last report; the author took it over as asked. The second half of the sentence is right.

*Proposed wording:*

> (The near resonance is pointed out in arXiv:2612.30195, §3.6, after (32). Birkhoff's proof that the orbit exists also rests on two orthogonal crossings of the axis: he shoots from both sides of the primary and shows that two curves cross (as explained in arXiv:2506.17867, §5). The form used here, a change of sign of one function, is that of arXiv:2407.19159, §3.1, where it is carried out with validated numerics, for the retrograde orbit on small sets of parameters.)

(The words "for the retrograde orbit" are optional: for the direct orbit that paper covers larger sets.)

### 4. `novelty.md` l. 9: the paper "does not compare actions" (small mistake)

*What is right:* this is true for the paper itself. I searched its text for action, systole and Reeb period; about the action of B it has only the area of a page (Proposition 3.16). But its supplement "compares one or two periodic orbits with the volume of the energy surface" (the paper, §1.1), and the supplement was not opened. L. 14 lists the supplement as not read, but the summary does not say why it matters.

*Proposed wording* for the end of the sentence:

> … for every other closed orbit gamma; the paper itself does not compare actions (its supplement, which was not read, compares one or two periodic orbits with the volume of the energy surface, according to the paper).

### 5. README l. 27–31, table of reviews: requests left out (incomplete, not false)

Every "result" agrees with the verdict of the report. But l. 27, 29 and 32 name what the report asked for, and l. 28, 30 and 31 do not. And l. 27 is milder than the report: "two additions" are there two points under the heading "Gaps that need an argument or evidence" that "have to be repaired before submission".

*Proposed wording* (last column):

- l. 27: "no fatal gap, no wrong step; two gaps in the text to be filled: the results of the programs, and two facts used for the index (done)"
- l. 28: "no unsound step; asked for a complete run of the final sources and for three safeguards (done; the final sources were read again in the final review)"
- l. 30: "no unsound step; one condition to be tested by the program, missing explanations (done, see `2027-01-01_arb_changes_check.md`)"
- l. 31: "no gap, no error; ten small corrections asked for, mainly missing explanations (done)"

### 6. `status.json` l. 5 (update)

"its points on wording and places are carried out, not checked again" →

> its points on wording and places are carried out and were checked by one more agent, 2027-01-01_credits3_check.md; the changes of wording that this last check asked for were not checked again

If you like, add the name of this report at the end of `solution.md` l. 312 too ("corrected after that, and checked in `../reviews/2027-01-01_credits3_check.md`").

### 7. For a person to decide: works that were cited but not opened

`task.md` (section "Rules") says: cite sources "with URL, arXiv id or DOI, and only sources you actually opened". The list of references of `solution.md` has four entries marked "(not opened)": l. 392 (Albers et al.), l. 394 (Birkhoff), l. 396 (Grisa), l. 398 (Joung's thesis); README l. 96 has the first two.
This is said openly and is honest, and an earlier report (`2027-01-01_credits_check.md`) asked for the first three. But it is against the letter of the rule, and I found no file that tells the person who submits about it. Two things can be improved now:
- arXiv:1010.2140 (Albers et al.) is on arXiv. If the run may still use arXiv, it can be opened.
- Birkhoff's article has neither URL nor DOI in both files. The reference list of arXiv:2612.32098 gives doi:10.1007/BF03015982.

It may also help to put these four works under a heading of their own in `solution.md` ("Named here, not opened"), as the README does.

## Optional improvements

- **README l. 14,** after "(cited, not reproved)": add "; it is a separate problem and not part of the question of PC-2878". `task.md` says this. Without it a reader may think that a part of the question is only cited.
- **README, top:** what a person should do before submission stands only in l. 107–111. A pointer after l. 4 would help: "Before submission a person should read the proof, look at three works that could not be opened, and repeat the literature search (see Limitations)."
- **README l. 19:** name Birkhoff's theorem of 1915 (the orbit exists for all parameters) under "What is from the literature". It is now only in l. 91. `status.json` and `solution.md` have it.
- **README:** a link to the problem, <https://openrsi.foundation/openrsi-physics/#commons/p/PC-2878> (from `task.md`).
- **README l. 16:** say that `W_*` vanishes exactly on B; this is why the angle is defined on the complement.
- **`novelty.md` l. 53** (old passage on arXiv:2612.32098): "No statement about the action" is not exact. Its §2.6 reports the theorem of Abbondandolo, Edtmair and Kang on closed characteristics of minimal action. Better: "No statement about the action of the retrograde orbit."
- **`novelty.md` l. 14:** the paper cites two more manuscripts of Grisa with programs, on Zenodo (doi:10.5281/zenodo.21376298 and 10.5281/zenodo.22999413). According to its Appendix E they treat surfaces of section, and by the title of the first also convexity, for single mass ratios. No file names them as not read.

## What I checked without finding a problem

**`solution.md`: accidental changes.**
- I read the complete diff of the two versions. Changed are only l. 222, 239, 312, 350, 355, 356, 358, 363, 365, 373, 375, 377, 380, 385 and the references.
- My script `formulas.py` compares all TeX formulas: 1337 before, 1342 now. None is lost. The five new ones are 3, 𝔥, c g, ℝ⁴ and (4−ν)(4+ν), all in the changed sentences. The 58 displayed formulas are the same, in the same order.
- Against the released `solution/solution.md` only l. 373 and the reference l. 391 are new.

**`solution.md`: each changed passage, compared with the source itself.**

| l. | passage | result |
|---|---|---|
| 222 | Birkhoff shoots from both sides; two curves cross (arXiv:2506.17867, §5). Change of sign of one function (arXiv:2407.19159, §3.1, slope function) | true, except problem 3 |
| 239 | only the description of the programs of the paper was read (its Appendices A, B, D.4) | true |
| 312 | what the last two reports found | agrees with the reports |
| 350 | (35) in §3 of the paper contains R_L ≤ 1, with its reason before and the identity after it | true; 6 places for 6 items |
| 355 | 𝔥 = c g (by hand); §4.4(ii) | true; 6 for 6 |
| 356 | step (i) in the proof of Lemma 4.7; Appendix D.2 at L1 and, for mu → 0, at L2 | true; 6 for 6 |
| 358 | §4.3 of the paper | true; 4 for 4 |
| 363 | Theorems 4.1 and 6.1; arXiv:2612.32098, Theorem 1.1 | true |
| 365 | arXiv:2407.19159, §3.2: enclosures of the action by integrating the extended vector field; §2.3: frames | true |
| 373 | new sentence on arXiv:2412.01777: every systole of the boundary of a uniformly convex domain in ℝ⁴ bounds a disk-like global surface of section; it does not say which orbit this is | true (abstract and main theorem) |
| 375 | when the Commons solutions were read | agrees with `log.md` |
| 377 | the product (4−ν)(4+ν) in PC-1147 | true up to a constant factor 1/4 (by hand) |
| 380 | both clarifications on formulas for G | true |
| 385 | what the paper cites Joung's thesis for (§1.5, Appendix E) | true |
| references | titles, authors, versions | agree with the stored sources and search answers |

**README.**
- The result (l. 6–11) is Theorem 1 of `solution.md`. Claim, "Which open part it addresses" and "Method" agree with `solution.md` §§0, 2. Theorem C and Theorem 6.1 of the paper say what l. 13–14 says.
- "What is from the literature, what is new" (l. 19–20) agrees with §11 and with the paper, apart from problem 1.
- L. 34: "No reviewer repeated the runs with the compiler GCC" is true.
- L. 83: the times and the results agree with `archive/package_test/package_test.txt` (20 commands, all with status 0). "Since then only the text, `novelty.md` and the list of checksums have changed" is true: the old and the new `SHA256SUMS` differ in `novelty.md` and `solution.md/.html/.pdf` only.
- Sources (l. 85–98): all opened ones are in `sources/`, titles agree; versions 1 and 2 of the paper differ only in the note on AI use.
- Limitations (l. 100–111): agree with `novelty.md`, `solution.md` §11 and the stored logs, as far as I compared them.
- Every file that the README names exists.
- Display: converted with pandoc as GitHub Markdown. Table, code blocks and lists are right, no star is swallowed, no text is set in italics or bold by mistake. The same holds for `novelty.md`.

**`novelty.md`.** The summary agrees with the record below it (13 + 8 + 4 = 25 queries, times, what was not read) and with `solution.md` §11 ("new" and "not new"). Nothing is overstated, apart from problem 4. The passage on Joung's thesis and the section "What is new and what is not" agree with the stored search answers, with `log.md` and with the sources.

**`status.json`.** Valid JSON. Claim, headline, numbers, novelty and open issues agree with README, `solution.md` and the reports; all reports and files that it names exist.

**Checksums.** 99 of 99 right in `next_rev/` and in `solution/`.

## What I did not check

- The proof and the programs. I ran none of them.
- New literature; whether the stored search answers are complete.
- The PDF. In the HTML I only looked for the new sentence of l. 373; it is there.
- The display on GitHub itself.
- Works that are not in the files: Birkhoff, Albers et al., Grisa, Joung's thesis, the supplement and the programs of the paper.
- README, "Files" and "Reproduction": only compared with the earlier draft and with the stored test record; no command was run.
- The instructions that contained the plan, and whether the Commons solutions were really not read before the proof was finished. The files only contain the author's statements about this.

I saw one line of the author's memory index at the start (it says that the claim is "full solution"), and I read `log.md` and the earlier reports, because the task needed them.
