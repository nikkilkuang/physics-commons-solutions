FINAL

# Review 13, round 9: the last corrections in `revision/step4_stationarity.md` and `revision/changes.md`

Fresh context. "The text" is `revision/step4_stationarity.md`, "the package" is `prior/package/`. Line numbers of the package are those of the files in `prior/package/`. "After the changes" means a copy of the package in my scratch folder in which I carried out *every* item of `changes.md` (Old/New, "Replace" and "Add") and put the text in as II.3; I read that copy, not only the list.

Reviewed versions (md5): text 3a6049c4…, `changes.md` 43c1d025…, README draft 70681864…, status draft a6ef5e26…. I did not read `log.md`, `plan.md` or `status.json`. Of the other reports I read only `review12_round8.md` before the objections and the answers (a) to (d) were written. Then I looked into the others, only to check what the drafts say about the history. After that I added the section on the history and made some sentences about my own checks more exact; no objection comes from another report. A possible sixth one, about the history itself, fell away, because the reports show that the statements are true. I also read the task, the maintainers' request, the review note and the coordinator's note, which the brief does not name.

**Count: 0 FATAL, 0 GAP, 1 MINOR, 4 WORDING.** None of them touches the proof.

## Objections

### 1. MINOR. Who has checked the proofs (package `proof.md` l. 11 and l. 107, `README.md` l. 3; not in `changes.md`)

*Statement that fails.* The head of `proof.md` and l. 3 of `README.md`: "**The proofs were checked only by AI agents** (the run's own same-model subagents, a deep review and an audit by Claude Opus 5.5); no human has read them." And §I.6: "They were checked only by AI agents: the run's own same-model subagents, the deep review and an audit by Claude Opus 5.5."

*Why.* After the changes "the proofs" include II.3, the step that turns the lower bound from "argued" into "proved". None of the three has seen II.3. The new texts say so themselves (item 7: "II.3 itself was not seen by the deep review"; `README.md`, "Run details": "The deep review and the audit have not seen it"; the item added to `issue.md` l. 102–105). So the first page of both files tells a referee that the decisive step was reviewed by another model, and it was not. Item 12 says "The history stays as it is", and the item for `README.md` l. 3 changes only the other half of this line. In `issue.md` l. 102 the same sentence stands, but the item added below it corrects it.

*What settles it.* At these three places (and best in `issue.md` l. 102, too) a half-sentence, for example: "; II.3, the stationarity step, only by its own scripts and by fresh-context subagents of the model that wrote it".

### 2. WORDING. The list of changes is still not complete (text l. 7; README draft, table "Files")

*Statements that fail.* "All places of `proof.md` that have to be changed are listed in `changes.md`." And: "every place in `prior/package/proof.md` (and in its README and issue text) that has to change, with the new text".

*Why.* Besides number 1 these places are false or misleading after the changes, and they are not in the list:

- `proof.md` l. 105 (§I.6): "Part II was checked by script against the run's files." The same sentence gets a new text in `README.md` l. 49 and in `issue.md` l. 105, but not here.
- `proof.md` l. 141: "`verify/run.sh` reproduces the numbers that Part I quotes; other numbers in Part II (for example of lattice tests) are the run's and are not re-run here." The numbers of II.3 stand in Part II, are not the run's, and have their own scripts. The new number P ≳ 10⁶ r_h of item 6 stands in Part I, and `verify/` does not reproduce it. For the same reason `verify/check.py` no longer compares "every number quoted in Part I" (l. 105, `README.md` l. 45, `issue.md` l. 44).
- `proof.md` l. 150, first sentence of II.1: "one chain of proof from the assumptions to a result, so that it can be checked without the rest". After item 17 Step 4 refers to II.3 for the definition of the packets and for all error bounds.
- Item 14, last bullet, the new list "Later changes". This list declares what is no longer the run's text, so it should be exact. It says that one remark is "added" to "*A hole of finite size.*". But item 26 takes away the run's sentence "The result is not only asymptotic." And item 16 adds two sentences to "*c belongs to the later hole.*", not one.
- `README.md` l. 32–37, the line numbers in the proof map. In the package they are already too small by two (Step 4 is at l. 225 and not 223, R7 at 595 and not 593, Theorem 9 at 617 and not 615). After the changes all of them are wrong by more; in my copy Step 4 is at 229, R7 at 602 and Theorem 9 at 624. The *new* text for l. 35 repeats "l. 593" and "l. 615". The note "(The line numbers change.)" stands only at l. 39.
- `README.md` l. 45 and `issue.md` l. 71 (software: "numpy 2.2.6, scipy 1.15.3"). `revision/checks/run.sh`, which the new texts add, also needs sympy (`check_identities.py`). It is not in `verify/requirements.txt`. And "about a minute" (new texts for `README.md` l. 49, `issue.md` l. 44) holds with up to 16 processes; the package gives the number of cores for its own times. One after the other, with at most 5 worker processes, the ten checks took 2¼ minutes here.
- `issue.md` l. 75, 79, 83 and 87 (models, harness, "About 23.9 hours of autonomous run time", "About $533 for the autonomous run"). They do not count the second run, which the new item for l. 67–70 names.
- Item 12 sends the reader to "the folder `reviews/`", but the table "What is in this folder" gets a row only for `revision/checks/`.

*What settles it.* Add these places.

### 3. WORDING. "Only the terms ω = ω′ remain" is left in two places (`changes.md`, item 8, l. 47; text, section 11, table "Which assumption is used where", l. 479)

*Statements that fail.* Item 8: "II.3 averages also over all offsets of the lattice. The left side does not depend on the offset, and only the terms ω = ω′ remain, which assumption 3 fixes." Table: "the diagonal of the averaged second moments, the only part that the average over the offsets leaves".

*Why.* This is objection 4 of round 8. The average over the offsets is an integral over one slot, (6.2). It leaves the terms with |ω−ω′| up to about 2π/(n_PP). Only the extension to all times, (6.3), removes them, and this step is an inequality that needs that the bound does not decrease when the second moments increase. Section 0, item 17 and the README draft now say this correctly. Item 8 is the entry on this step in §I.4, "Limits and known gaps", where the maintainers will probably look first.

*What settles it.* The same half-sentence as in item 17, for example in item 8: "The bound does not decrease when the second moments increase, so the average may be extended to all times, and then only the terms ω = ω′ remain, which assumption 3 bounds." In the table: "the diagonal of the second moments, the only part that is left when the average is extended to all times, (6.3)".

### 4. WORDING. What is said about A2 (three places)

a. *The mass.* Text, (A2), l. 97: "All this is needed only for the label x and for the errors that come from the motion of the hole (section 10)." Also l. 92 ("To know where the hole is, one needs statements 2 and 3 of assumption A2"), l. 28 ("needed here only to place the packets relative to the hole"), item 15 of `changes.md` ("They are needed only to place the packets relative to the hole") and the README draft ("To know its place, one needs that the mass and the recoil of the hole fluctuate …").
*Why it fails.* Statement 2, on the mass, is not needed for the place. It is needed because N_H, Γ, r′, T_H and r_h in (3a) to (3c) and (1.2) are those of the mass M of Hawking's calculation. Section 1 uses it for just this (l. 38: the mass "differs from M by at most ln S₀ Planck masses (statement 2 of assumption A2) … These small differences are counted to the errors ε₃, ε₅ and δ₅"). The first version read off the mass as a label for the same reason.
*What settles it.* "Statement 2 is needed so that Hawking's numbers for the mass M may be used, statement 3 to know where the hole is." No assumption is missing: both statements are named everywhere.

b. *The probability of exceptions.* `changes.md`, item 20a: "… up to a probability that is smaller than every power of 1/S₀".
*Why it fails.* The remark says in which form Step 4 *uses* statement 3. By (A2) of the text a fixed power is enough ("S₀^{−4} for all times together is enough here"), and I confirm this. The next line of the package (l. 308) is: "The probabilities of exceptions may be any fixed power of 1/S₀." So the remark claims a stronger use than the text needs and than A2 grants two lines below. (Section 10, l. 360, also says "smaller than every power of 1/S₀". For Hawking's state this is right. For Ψ A2 gives only the fixed power, and no more is used.)
*What settles it.* "up to a probability that may be any fixed power of 1/S₀".

c. *The new row of the table "What is used where".* `changes.md`, item 20: "| A2, statements 2 and 3 (mass and recoil of the hole) | only step 4, to place the packets relative to the hole |".
*Why it fails.* Step 6 uses statement 3, too: "The recoil of the radiation makes the hole wander, by 56 r₀√S₀". The remark in brackets behind the row says so ("Step 6, on spheres at rest, uses A2, too, as before"), but it is not part of the row.
*What settles it.* "step 4, for the mass and the place of the hole; step 6 (the recoil)".

### 5. WORDING. When the text stands in the package as II.3, "the package" and "Step 4" in it mean something that is no longer there (text l. 12, 28, 32, 60, 88, 95, 360, 388–394, 519)

*Statements that fail,* read inside the changed `proof.md`. L. 12: "Step 4 then says that in this mean state ⟨f_i*f_j⟩ depends only on the difference of the times". L. 60, new in this round: "In the package the proof of Theorem 9 takes the place that the earlier radiation shows, and here the place is read off after the slot." L. 95, new in this round: "the list in Section 2 of the package speaks only of a random walk of ~S₀ steps". L. 32: "In the package they are shorter."

*Why.* Items 17, 19, 20a, 24 and 27 change exactly these passages. After them Step 4 and the proof of Theorem 9 read off the place after the slot, the slots are S₀^{3/5}r₀ long, and the list in Section 2 names the short times. Four quotations then have no source in `proof.md`: "as the earlier radiation", "much longer than in Section 6", "because the hole moves in this time only by about S₀^{−1/4}r_h" (all l. 88), and "From now on x is given, and the packets are defined relative to this position." (l. 394). `changes.md` avoids this by "the first version"; the text never uses these words. The paths `checks/…` (l. 235, 488, 517) are `revision/checks/…` when seen from `proof.md`.

*What settles it.* One sentence in the head of the text: "'The package', 'Step 4' and 'the proof of Theorem 9' mean here the first version, before the changes in `changes.md`."

## Answers

### (a) The six objections of round 8

1. (item 11, A2 in §I.5) **Yes.** Both places in the sentence are changed, and the new sentence agrees with items 2, 3, 4 and 7.
2. (form of A2) **Yes.** Section 1 now has (A2), and the package gets item 20a. What is left is wording (number 4).
3. (completeness of `changes.md`) **Yes for every place that round 8 named** (first sentence of Part II, §I.7, `issue.md` l. 59, l. 96, §2, proof map item 4, l. 4 of the text). **No for the two sentences that failed:** they still say that the list is complete, and it is not (numbers 1 and 2).
4. ("all translations in time") **Yes for the three places named** (section 0, item 17, README). **No in item 8 and in the table of section 11,** which say the same thing in other words (number 3).
5. (section 1, (2)) **Yes.**
6. (R7 does not place the packets) **Yes.** The new sentence describes R7 correctly. For "the package" in it see number 5.

### (b) The new and changed sentences

*(A2) against section 10 and the errors in section 1.* I went through every use:

| used in | what is used | contained in (A2)? |
|---|---|---|
| l. 38, errors in ε₃, ε₅, δ₅ | mass up to ln S₀ Planck masses | first bullet |
| recoil 8 S₀^{−1/10}r₀ in a slot, read backwards from t_ν | variance of the random walk in a given time | second bullet |
| way of the hole between the two cuts, rms velocity 5.2/√S₀, rms place 185.2 √S₀r₀, set 𝒳 | the same, from the beginning | second bullet, and "begins at rest at the origin" |
| energy under way at both cuts, 8\|X\|²/(3t_r), 3 S₀^{−9/10} | less than twice the mean energy in every time ≥ S₀^{1/10}r₀ | third bullet |

Nothing that is used is missing, and nothing goes beyond A2 of the package. The third bullet follows from its first sentence ("A2 says that energy, momentum and κ̂ of the radiation are distributed in Ψ as in ρ_H", also "between two cuts"), though not from the three listed statements read alone, and the text says this openly. What fails is only the sentence on what the mass is needed for (number 4a).

*Probability of exceptions.* Right in (A2). With S₀^{−4} for all times together the set 𝒳 has at most the probability S₀^{−3}, step 2 of the label works with S₀^{−3}, and the rms values change only negligibly: no displacement is larger than the time of the whole evaporation, 354 S₀r₀, and S₀^{−4} times its square is far below r₀². Item 20a does not agree with it (number 4b).

*Average over the offsets.* The sentences in section 0, item 17 and the README draft are true as they stand and agree with Lemma B: (6.2) is an integral over the length of the slot, the integrand is a positive matrix, 𝒮 does not decrease, so the integral may be extended to (6.3), and only then the terms with ω ≠ ω′ drop out.

*The factor 1 + S₀^{−2/5} in (10.1).* True. S − c/r_h(S) increases with S, so the slowest fall that (3c) allows is the one with equality in every slot. I iterated it for S₀ = 10⁴ to 10¹⁰: the time taken by the whole slots until S₀/50 exceeds the integral by a relative 1·10⁻⁴ at most, and by less than 10⁻⁶ at S₀ = 10¹⁰. By hand the excess is (L/4) ln(0.5975/0.02), that is at most 0.0105 S₀^{−2/5} of the whole. So n_s ≤ 170 S₀^{2/5} holds for ε₃ ≤ 0.03.

*The other changed sentences* (head l. 4; (2); "many quanta in many independent waves"; items 11, 12, 13a, 14; the new items for `README.md` and `issue.md`) are true, except for what numbers 1 to 5 say.

### (c) The list of changes

Not complete: numbers 1 and 2. The "New" texts are true and not stronger than what the text proves, with these exceptions: item 8 (number 3), item 20 (number 4c), item 20a (number 4b), the line numbers in the new l. 35 of `README.md` (number 2). None of them claims a stronger bound, a better constant or fewer assumptions. No status label is left over. After the changes no place calls the lower bound open or argued any more, every place that lists its conditions names statements 2 and 3 of A2 or says what they say, and "argued" stands only at the location of N(u₀).

### (d) The two drafts, and the claim

"Stationarity step: proved, constant unchanged" is right.

*Proved.* The step that was missing is Lemma B. It needs (3a), the positivity of the second moments, and the concavity and monotonicity of 𝒮. It needs nothing about the terms with ω ≠ ω′. All the rest of the argument is written out, with explicit error terms whose sum is o(S₀).

*Not "under an added hypothesis".* This is the point where one could disagree, so I give the reason in full. The text uses assumptions 3 and 5 for packets that are placed relative to the hole, and it treats two ways to know where the hole is.
- Place and velocity from the earlier radiation, as the package does it with the place. Then (3a), (3b) and (5) follow from R7 and the causality in assumption 1, with R7 taken literally during a whole slot, relative to the line of the hole. R7 as the package states it contains no limit for the length of a slot. The package itself uses it in slots of S₀^{1/4}r_h, with the reason that the hole moves little in this time, and the same reason holds here (S₀^{−1/10}r₀). The cost is O(S₀^{2/5} ln S₀). A2 is a hypothesis of Theorem 9 already. So this version needs nothing beyond A1 to A3 and R7.
- Place and velocity from what is left after the slot, which the text prefers. Then (3a), (3b) and (5) are assumed in this form, they do not follow from R7, and the text and both drafts say so. If this were the only version, "proved under an added hypothesis" would be a defensible label. It is not the only version, and the bound with its constant is the same.

For the short proof A2 is new in the list of assumptions 1–6. But it used the recoil already when it fixed the position only once in every slot, and the drafts say that it did so without naming it.

*Constant unchanged.* My own solver gives κ = 0.04255, σ = 1.88371·10⁻³, 5.922 and 0.2519 for every quantum.

*Do the drafts name every condition?* Yes: assumptions 1, 2, 3 and 5 relative to the hole, the form (5), (3a) and (3b) for the preferred labels, statements 2 and 3 of A2 (3 also for short times), R7 literally during a slot of S₀^{3/5}r₀ for the other labels, S₀ → ∞, and that no human has read the proof. "Less than 0.1 to κ" at P = 10⁶ r_h is right (0.059 + 0.019 and 0.016 + 0.066), and so is "ln S₀ above about 4·10⁶" (P ≤ ¼ r_h ln S₀). What the drafts say about each script agrees with its output. They say no more than the text proves. What fails in the README draft is one entry of the table "Files" (number 2) and the word on the mass (number 4a).

## Looked at and not counted

- "all translations in time that keep the packets inside the slot" (section 0): at the ends up to 2λ + 2P of them are missing, (2.7). The extension to all times covers them.
- Item 4: "assumption 3 then fixes the averaged second moments". (3a) bounds them from above, and this is all that is needed.
- (10.1): 163.5 S₀r₀ is the time until S_BH = 0. Until S₀/50 it is 162.5. As an upper bound it is right.
- (A2), third bullet: in Hawking's state the exceptions in the shortest times are rarer than S₀^{−4} only for ln S₀ above about 150, not from ln S₀ = 50 on. The statement is asymptotic, like the others.
- The new Step 4 has P ≤ ¼ r_h ln S₀, 44 r_h for one solar mass, and "*Comparison*" still gives values for 60 and 163 r_h at one solar mass. They belong to the run's condition "shorter than r_h ln S₀" and are now called numerical values and not proved bounds.
- "31 tags": item 27 removes one of them together with its sentence. As the number of edits in the first version it stays right.
- `README.md` l. 24 and `issue.md` l. 98 do not name causality. Assumption 1 holds throughout, and items 5 and 9 name it.

## The history of the review in the two drafts

Checked last, from the heads and the lists of objections of the other reports. The statements are true: there are nine rounds and, with this one, thirteen reports; the gaps were found in rounds 1, 2, 4 and 5 (round 1 calls them "major"), and I find the repair of each of them in the present text ((1.3) and τ₁, the ideal hole with δ₅, the label after the slot that is used only once, the second cut around the hole, the algebra for a single cut around N_ν, (3d) with the ends of the slots, S(Q)); the four reports of rounds 6 to 8 say that their authors read the whole text, and none of them has a gap. (One of the four, `review10`, took sections 3 to 8 as given and refereed sections 1 and 9 to 11. If one wants to be exact, this can be said.) The sentence "Their smaller points are corrected in the present text" becomes fully true when number 3 is settled. That reviewers derived the numbered equations again and found κ = 0.0425 and σ = 1.8837·10⁻³ with their own code is right, too.

## What I checked

- The text (all 576 lines), `changes.md`, `proof.md`, `README.md` and `issue.md` of the package, and both drafts, completely.
- All 51 "Old" quotations: each stands in the package word for word, exactly once, and the line numbers that `changes.md` gives for `README.md` and `issue.md` are right (`quotes13.py`). All items can be carried out as written (`build13.py`). The reference lists still fit the citations (`refs13.py`).
- By hand: Lemma A (i) and (ii) (the monotonicity from g′(N) ≥ g′(N_CC) ⊕ 0), Lemma B, (7.2), (10.2), (10.3) with the direction of each inequality, and the numbers of section 10 that depend on (A2).
- Own solver for the barrier: κ, σ, the values for each quantum, β, S_BH(u_P), 1 + κ without the c at small Γ (1.0428, 1.0438, 1.0495), d_P, d_E, the recoil in a slot (6.97 and 0.0998), the Chernoff rate (1.08·10⁻⁴/r_h) (`rw.py`, `nums.py`). (10.1) in `slots.py`.
- The author's ten checks, from a copy in my scratch folder without the stored tables, with at most 5 worker processes: all pass, and all ten outputs are identical to the stored ones.
- Read, but not derived again line by line: sections 2 to 5, the rest of section 7, sections 8 and 9. For them I rely on reading, on the scripts and on round 8. Not checked: whether the assumptions hold, and the sources.

## Verdict

I tried to refute the claim and could not. The corrections of this round do not touch the proof, and the one addition that concerns its hypotheses, (A2), states what section 10 uses and nothing beyond A2 of the package. The stationarity step is closed by averaging over the offsets and extending the integral to all times; this uses only what assumption 3 says about the mean numbers of quanta. The constant κ = 0.04255 is unchanged. The result is asymptotic and conditional on assumptions 1, 2, 3 and 5 in the form of section 1 and on statements 2 and 3 of A2; for labels from the earlier radiation these are the hypotheses that Theorem 9 already had. What is wrong lies in sentences that describe the proof, its conditions and its checking, not in the argument. The most serious point is that the head of `proof.md` and of `README.md` would still credit the deep review and the audit with having checked a proof that they have not seen.

Nothing is left that has to be repaired before the claim "stationarity step: proved, constant unchanged" may be recorded; numbers 1 to 5 should be corrected before the changes go into the package.
