# Changes in `proof.md` that follow from the stationarity step (issue #11439)

Basis: `revision/step4_stationarity.md`, called "II.3" below. It is meant to be added to `proof.md` as a new section "II.3 The stationarity step, written out", after II.2 and before the marker "*[solution.md lines 1112–1113]*", which belongs to the reference list, or as a separate file next to it. (In the folder of this run, `revision/package_changed/` has `proof.md`, `README.md` and `issue.md` with all changes of this list carried out. They are written by `revision/apply_changes.py`.)

Result: the stationarity step is proved from assumptions 1, 2, 3 and 5, in the form of II.3, section 1, and from statements 2 and 3 of A2. **κ = 0.04255, 0.0244 S₀ and 4.1 % do not change.** What changes: the status labels, the text of the step, and the list of assumptions of step 4. To place the packets relative to the hole, step 4 has always needed that the recoil of the hole fluctuates as in Hawking's calculation (statement 3 of A2). II.3 uses statement 2, too, to know the mass of the hole. (The first version read off the mass from the earlier radiation.) Theorem 9 assumes A2. The short proof and claim (B) did not name it. And assumptions 3 and 5 are used for packets that are placed relative to the hole, in a form that is new in two points (II.3, section 1).
- Because the hole recoils, the commutators [f, a*] can be exactly numbers only for a hole that stays at its place. It is enough that the radiation has, up to an error that vanishes for S₀ → ∞, the state and the second moments that it would have for commutators that are exactly numbers. This is (5) of II.3.
- II.3 reads off the place and the velocity of the hole from what is left after a slot. This costs no entropy, and A2 shows how accurate it is. So the mean numbers of quanta, (3a) and (3b) of II.3, and the reflection law (5) are assumed for packets that are placed in this way. This is what assumptions 3 and 5 mean for a hole that moves and whose place is known, but it is not the wording of R7 with the labels of the first version.

If place and velocity are read off from the earlier radiation at the beginning of a slot, as the first version did with the place, (3a), (3b) and (5) are R7 together with causality, with R7 taken literally during the whole slot (about S₀^{3/5}r₀ long). The bound is proved for both kinds of labels (II.3, section 10).

"Old" is quoted word for word from the first version of the package (here `prior/package/proof.md`). "…" means: the rest of the sentence or paragraph stays.

## Part I

**1. Title.**
Old: "(partial result, under stated assumptions; one step of the lower bound open)"
New: "(partial result, under stated assumptions)"

**1a. The paragraph "Claim type" at the head of `proof.md`.** II.3 was not seen by the deep review and the audit.
Old: "(the run's own same-model subagents, a deep review and an audit by Claude Opus 5.5); no human has read them."
New: "(the run's own same-model subagents, a deep review and an audit by Claude Opus 5.5; II.3, the stationarity step, only by its own scripts and by fresh-context subagents of the model that wrote it, Claude Opus 5.6); no human has read them."

**2. §I.1, last paragraph of "Assumptions".**
Old: "`short_proof.md` gives the chain of (B) and (C) under assumptions 1–6, where the dimension bound is not assumed but obtained from assumption 6 (Corollary 5(d))."
New: "`short_proof.md` gives the chain of (B) and (C) under assumptions 1–6, where the dimension bound is not assumed but obtained from assumption 6 (Corollary 5(d)). For the lower bound after the Page time it needs in addition statements 2 and 3 of A2: the mass and the recoil of the hole fluctuate as in Hawking's calculation. Assumptions 3 and 5 are needed for packets that are placed relative to the hole, and assumption 5 only up to errors that vanish for S₀ → ∞ (II.3, section 1)."

**3. §I.1 (B), first sentence.**
Old: "Under assumptions 1–6, for photons and gravitons,"
New: "Under assumptions 1–6 (and, for the lower bound after u_P, statements 2 and 3 of A2), for photons and gravitons,"

**4. §I.1 (B), "Lower bound after u_P".**
Old: "- *Lower bound after u_P* (Step 4, Theorem 9): **argued**: the proof is written out, from assumptions 1–3 and 5, and has one identified gap, the stationarity step (§I.4, item 1). Its key point is …"
New: "- *Lower bound after u_P* (Step 4, Theorem 9): **proved**, for S₀ → ∞, from assumptions 1–3 and 5 (in the form of II.3, section 1) and statements 2 and 3 of A2 (and, for the value at u_P, Step 2). The stationarity step, which was a gap in the first version, is written out in II.3: the bound is averaged over all offsets of the packet lattice, and assumption 3 then fixes the averaged second moments. The proof has been checked only by AI agents. Its key point is …"
(The rest of the sentence, "falls per packet at most by S(fX) − S(X)", stays. II.3 takes a whole period of packets at once. By the chain rule this is the same.)

**5. §I.1 (B), "Accuracy of assumption 5 where Γ is small".**
Old: "κ = 0.04255 needs assumption 5 with errors small compared with Γ at every frequency used, because the errors are amplified by (1 − B*B)^{−1/2}."
New: "For the asymptotic statement it is enough that the errors in assumption 5 are o(1), as R7 says: the commutators may differ from the amplitudes of the linear wave equation by a matrix ε₅ = o(1), and they need not be exactly numbers, if the state and the second moments of the radiation differ only by δ₅ = o(1) from those for commutators that are numbers. For the packets that went out long before, causality (assumption 1) is used. The packets c are used only where Γ is above a fixed number q, the errors enter as ε₅/q and δ₅/q, and q → 0 is taken after S₀ → ∞ (II.3, section 11). For a hole of given size the errors have to be small compared with the smallest Γ at which the packets c are used, because they are amplified by (1 − B*B)^{−1/2}."
The next sentence must say which part of it is proved.
Old: "If assumption 5 is assumed only at frequencies with Γ ≥ 10⁻⁵ (the modes c are then not used elsewhere), the run's computation gives κ = 0.0438 (`barrier_infinity.py`) and the bound becomes about 0.025 S₀ (4.2 % of the maximum)."
New: "If the packets c are not used at frequencies with Γ < 10⁻⁵, the run's computation gives κ = 0.0438 (`barrier_infinity.py`) and the bound becomes about 0.025 S₀ (4.2 % of the maximum). II.3 covers this case (2q = 10⁻⁵ is then kept fixed, and the first integrand of (8.3) is left out where Γ < 2q; section 11), but it uses assumption 5 for packets a_k that contain all frequencies of their band. If assumption 5, too, is assumed only at frequencies with Γ ≥ 10⁻⁵, the same number is **numerical** and not proved: the a_k would have to be replaced by packets without the other frequencies, and this is not worked out."
(Recomputed: 1 + κ = 1.0427, 1.0438 and 1.0495 for the limits 10⁻⁶, 10⁻⁵ and 10⁻⁴.)

**6. §I.1 (B), "Finite holes".** Stays: **numerical**, not part of the asymptotic claim. Add at the end: "The error bounds of II.3 are useful only for very long periods (II.3, section 12), and they prove nothing about these numbers."

**7. §I.3, row 6 of the proof map.**
Old: "| 6 | After u_P, S(N(u)) falls at most (1 + κ) times as fast as S_BH | Step 4; R7, Theorem 9 with proof, §7.4.4 | argued: one gap (§I.4, item 1) | re-derived each sub-step; found the gap |"
New: "| 6 | After u_P, S(N(u)) falls at most (1 + κ) times as fast as S_BH | Step 4; R7, Theorem 9 with proof, §7.4.4; the stationarity step in II.3 | proved from assumptions 1–3, 5 (in the form of II.3, section 1) and A2 (statements 2 and 3), up to o(S₀) | re-derived each sub-step of the first version; found the gap that II.3 closes (II.3 itself was not seen by the deep review) |"

**8. §I.4, item 1.** Replace the item by:
"1. **The stationarity step of Theorem 9 (closed).** In the first version Step 4 averaged the bound over the packets of one lattice and then used that ⟨f_i*f_j⟩ depends only on the difference of the times. This does not follow, because the average over one lattice leaves the terms with ω − ω′ = 2πk/T. II.3 averages also over all offsets of the lattice. The fall of the entropy of the hole in a slot does not depend on them. The average is then an integral over translations in time, over the length of a slot. The bound does not decrease when the second moments increase, so this integral may be extended to all times. Then only the terms ω = ω′ remain, which assumption 3 gives. II.3 bounds every error term explicitly, in terms of S₀, the parameters of the packets and the errors in assumptions 3 and 5; together they are o(S₀). The constant is unchanged. What remains is the rate: κ holds in the limit S₀ → ∞, and these bounds are far too weak for real holes."

**9. §I.4, item 2.**
Old: "The constant κ = 0.04255 needs errors small compared with Γ; with assumption 5 only where Γ ≥ 10⁻⁵ the bound is about 0.025 S₀ (§I.1 (B))."
New: "For S₀ → ∞ errors that are o(1) are enough for κ = 0.04255, together with causality for the packets that went out long before. The commutators need not be exactly numbers, if the radiation has, up to o(1), the state and the second moments that belong to numbers (II.3, sections 1 and 11). For a hole of given size they have to be small compared with the smallest Γ that is used. With the packets c only where Γ ≥ 10⁻⁵ the bound is about 0.025 S₀; if assumption 5, too, is assumed only there, this number is numerical and not proved (§I.1 (B))."
The first sentence of the item ("… is not enough where Γ ≪ 1 …") gets the words "for a hole of given size" after "is not enough".

**10. §I.4, item 6.**
Old: "Leading order in S₀, with errors o(S₀) that are not quantified;"
New: "Leading order in S₀, with errors o(S₀); for Step 4 they are bounded in terms of S₀ and the errors in assumptions 3 and 5 (II.3, section 11), but how fast those errors vanish is not assumed; elsewhere they are not quantified;"

**11. §I.5, relative to #7629, (ii).** Two places in the same sentence.
Old: "(ii) derives, under assumptions 1–6 and without quantum extremal surfaces,"
New: "(ii) derives, under assumptions 1–6 (and, after the Page time, statements 2 and 3 of A2) and without quantum extremal surfaces,"
Old: "rather than assuming an island formula, with one step of the lower bound open (§I.4, item 1);"
New: "rather than assuming an island formula;"

**12. §I.6.** The history stays as it is, except for three sentences.
- In the item "**This package.**".
Old: "Part II was checked by script against the run's files."
New: "II.1 and II.2 were checked by script against the run's files before the changes for the stationarity step."
- In the item "**The audit**".
Old: "and checked Part II against the run's files by its own script."
New: "and checked II.1 and II.2 of the first version against the run's files by its own script."
- In the item "**No human has read the proofs.**".
Old: "They were checked only by AI agents: the run's own same-model subagents, the deep review and an audit by Claude Opus 5.5."
New: "They were checked only by AI agents: the run's own same-model subagents, the deep review and an audit by Claude Opus 5.5; II.3, the stationarity step, only by its own scripts and by fresh-context subagents of the model that wrote it, Claude Opus 5.6."

Add one bullet:
"- **The stationarity step** (II.3, with the changes that go with it in Part I, II.1 and II.2) was written later, by Claude Opus 5.6, after the maintainers' request in #11439. Its scripts (`revision/checks/run.sh`) check the identities with computer algebra, the general inequalities (Lemmas A, C and D, and (2.7), (3.2), (4.5), (7.3), (8.1) to (8.3), (9.2) and (9.3)) on random cases, and the chain of inequalities for one slot (sections 3 to 9) in an exactly solvable hole with the real barrier and an emission that is not stationary. The label and the sum over the slots (section 10) are tested only on random states of small systems, the place of the hole relative to the label in a classical simulation of the recoil, the waves that straddle a cut only for one partial wave in a discrete model, and the assumptions not at all. It was attacked by reviewers of the same model with a fresh context, whose objections led to corrections (reports in the folder `reviews/`). No human has read it."

**13. §I.6, "Where a referee should start".**
Old: "Step 4 of Part II.1 (Theorem 9), with the stationarity step (§I.4, item 1) and the accuracy of assumption 5 (item 2);"
New: "Step 4 of Part II.1 (Theorem 9), with II.3 (sections 1, 4, 6, 9 and 10) and the accuracy of assumption 5 (§I.4, item 2);"

**13a. §I.7, "Sources".** II.3 has its own list of references.
Old: "The other works cited in Part II are listed, verbatim, in its reference list; each was opened by the run (its log or its session record shows it), some as abstracts only, as marked there."
New: "The other works cited in II.1 and II.2 are listed, verbatim, in the reference list of Part II; each was opened by the run (its log or its session record shows it), some as abstracts only, as marked there. The works cited in II.3 are listed at the end of its section 13. They were opened when II.3 was written (arXiv:math/0204049, 1505.05586, quant-ph/0205064, quant-ph/0509154, and 1507.07775 once more)."

## Part II

**14. The description of Part II.** After the items 14a to 28 Part II is no longer a verbatim copy, above all in Step 4 and in §7.4.4. Seven places have to say so.
- The list at the top of `proof.md`, item "**Part II**".
Old: "Its head lists the 33 editorial edits (31 tags " [not included]" at references to omitted material, and two passages of wording that the deep review asked to remove or correct) and every omitted range."
New: "Its head lists the 33 editorial edits of the first version (31 tags " [not included]" at references to omitted material, and two passages of wording that the deep review asked to remove or correct), the later changes for the stationarity step, and every omitted range. II.3, the stationarity step written out, is not the run's text."
- The title of Part II.
Old: "# Part II. The run's text on the critical path (verbatim excerpts)"
New: "# Part II. The run's text on the critical path (excerpts, verbatim except for the changes listed below), and the stationarity step"
- The first sentence of Part II.
Old: "This part copies text written by the run (Claude Opus 5.6), byte for byte, except for the editorial edits listed below."
New: "II.1, II.2 and the reference list copy text written by the run (Claude Opus 5.6), byte for byte, except for the editorial edits and the later changes for the stationarity step, which are listed below. II.3 is not part of the run's text."
- "What is included", II.1.
Old: "Step 4 has one gap, the stationarity step (Part I, §I.4, item 1)."
New: "In Step 4 the paragraphs on one packet and on the largest value were replaced, because they had a gap, the stationarity step (Part I, §I.4, item 1)."
- "What is included". Add after the item II.2: "- **II.3:** the stationarity step, written out later (Part I, §I.6). It is not part of the run's text."
- The last paragraph of "Editorial edits (33)".
Old: "Nothing else was changed. A script checked that, apart from these 33 edits, every included piece and every kept reference line is identical to the run's files, and that the included and omitted ranges cover the files."
New: "In the first version nothing else was changed. A script checked that, apart from these 33 edits, every included piece and every kept reference line was identical to the run's files, and that the included and omitted ranges cover the files.

**Later changes for the stationarity step (II.3).** In II.1: additions to the assumptions and one changed sentence in assumption 5; one remark added to the first paragraph; in Step 4 one remark added to "*c belongs to the later hole.*", the paragraphs on one packet and on the largest value replaced (with the paragraph in brackets after them), the first sentence in brackets of "*Comparison.*" changed, and the last paragraph in brackets replaced; in Step 5 one remark added to "*A check on step 3.*"; one row added to the table "What is used where". In II.2, §2: one remark added to A2. In II.2, §7.4.4: one remark added to R7 and one to "*c belongs to the hole.*"; the sentence on devices in Theorem 9 put in brackets; in the proof "*Labels.*", "*One packet.*" and "*The largest value.*" replaced (with the paragraph in brackets after them), and one remark added to "*A device.*"; after the proof, in "*A hole of finite size.*", the first sentence and the last ones, on the cost of the labels, replaced, and one reference added to "*An upper bound without warm surroundings.*"."
- "How to read Part II", the item on the scripts.
Old: "other numbers in Part II (for example of lattice tests) are the run's and are not re-run here."
New: "other numbers in II.1 and II.2 (for example of lattice tests) are the run's and are not re-run here. The numbers of II.3 are computed by its own scripts (`revision/checks/run.sh`)."

**14a. II.1, first paragraph.**
Old: "This file contains one chain of proof from the assumptions to a result, so that it can be checked without the rest."
New: "This file contains one chain of proof from the assumptions to a result, so that it can be checked without the rest. (This is no longer so for step 4: the exact definition of its packets and the bounds for its errors are in II.3.)"

**15. II.1, "Assumptions".** Add after assumption 6, as a paragraph of its own:
"Step 4 uses in addition statements 2 and 3 of A2 [2]: the mass that is left and the displacement of the hole by the recoil fluctuate as in Hawking's calculation (the recoil also in short times). The first is needed because Hawking's numbers depend on the mass, the second to place the packets relative to the hole. (This includes that the hole begins at rest at the origin. Its position and velocity need not be sharp: it is enough that they have no larger values than √S₀ r₀ and 1/√S₀, up to a probability that is much smaller than S₀^{−3}.)"
Add to assumption 3: "(Step 4 uses this for packets that are placed relative to the hole, whose place is read off after a slot; see II.3, section 1, (3).)"
Add to assumption 5: "(The packets are defined relative to the position of the hole. Because the hole recoils, the commutators can be exactly numbers only for a hole that stays at its place. It is enough that the radiation has, up to an error o(1), the state and the second moments that it would have for commutators that are exactly numbers; see II.3, section 1, (5).)"
And in assumption 5:
Old: "Apart from 2, 3 and 6 nothing else is assumed about the old hole."
New: "Apart from 2, 3 and 6, and statements 2 and 3 of A2, nothing else is assumed about the old hole."

**16. II.1, Step 4, "*c belongs to the later hole.*"** Stays. Add at the end: "(This is the exact form of c for given B. In the proof, II.3, the factor (1 − B*B)^{−1/2} is replaced by a smooth cut where Γ is small, so that small errors in B cannot become large.)"

**17. II.1, Step 4.** Replace the paragraphs that begin with "*One packet.*" and "*The right side is largest for the Gaussian state τ with these mean values.*", with the formulas between them and the paragraph in brackets "(The true numbers [f_j, a_k*] are put into B, …)", by:

> *One period.* Now take packets of finite length. In each of finitely many partial waves there is one packet for every time T = 2π/W, with all frequencies of a band of the width W, whose edges are smooth. (The exact definition is in II.3, section 2.) A period consists of m successive packets and has the length P = mT ≤ ¼ r_h ln S₀. A slot is about S₀^{3/5}r₀ long. Its first period begins at an offset s, which may be chosen freely between 0 and P. Let R be the hole before the packets F of a period have gone out, and R′ afterwards. By step 1, R = F ⊗ R′. Let C be the packets c of this period. By the paragraph "*c belongs to the later hole*" they act on R′. So by strong subadditivity
>
> S(R) − S(R′) = S(FR′) − S(R′) ≤ Σ [S(FC) − S(C)].
>
> The sum runs over the partial waves, and in each term F and C are the packets of one partial wave.
>
> *The average over all offsets.* The sum of the left sides over the periods of a slot is the fall of the entropy of the hole in this slot, apart from the waves that are in no packet, which are bounded separately. This fall does not depend on s. So the right sides may be averaged over the periods and over s. For given second moments ⟨f_i*f_j⟩, ⟨c_i*f_j⟩, ⟨c_i*c_j⟩ the right side is largest for the Gaussian state τ with these second moments: ln τ is a quadratic form in the packets, so S(τ) − S(ρ) = D(ρ‖τ) for every state ρ with the same second moments. The same is true for C alone, and the relative entropy of a part is not larger. This largest value is a concave function of the second moments, and it does not decrease when they increase. So the average is at most the largest value for the averaged second moments. The sum over the periods and the average over s are together an integral over translations in time, over the length of the slot. The second moments are positive matrices for every translation. So this integral may be extended to all times, which can only make the bound larger. In the integral over all times the terms ⟨f(ω)*f(ω′)⟩ with ω ≠ ω′ drop out. For ω = ω′ there remains the mean number of quanta at this frequency, which is Γn by assumption 3. (The average over the packets of one lattice would not be enough. It leaves the terms with ω − ω′ = 2πk/P, and assumption 3 does not fix them.) The second moments with c then follow, as above.
>
> *The value.* For a long period the largest value is the entropy of all f and c together minus that of all c. In the averaged, stationary state both are integrals over the entropies of the single frequencies. At one frequency f and c have these second moments if they arise from a thermal wave b with n quanta and the vacuum a, by the unitary action of the barrier. So their entropy is g(n), with g(n) = (n+1) ln(n+1) − n ln n, and that of c is g((1−Γ)n). In one partial wave the entropy of the hole therefore falls per unit of time at most by
>
> ∫ dω/2π [g(n) − g((1−Γ)n)].
>
> (The true numbers [f_j, a_k*] are put into B, so the c commute exactly with all f. The packets c are used only where Γ is above a small number q, which is fixed before S₀ → ∞ and goes to zero afterwards. II.3 bounds all errors: the finite period, the errors in assumptions 3 and 5, among them commutators that are not exactly numbers, the ends of the slots, the waves that straddle a cut there, and the waves that are in no packet. Together they are o(S₀).)

The paragraphs "*What the hole absorbs.*" and "*The picture near the hole.*" stay.

**18. II.1, Step 4, "*Comparison.*"**
Old: "(This is not only asymptotic. For a hole of one solar mass r_h ln S₀ is 177 r_h."
New: "(The proof is asymptotic. The following numbers are numerical values for the stationary state and one choice of packets, not proved bounds. For a hole of one solar mass r_h ln S₀ is 177 r_h."

**19. II.1, Step 4, last paragraph.** Replace the paragraph in brackets that begins as follows.
Old: "(The mass and the position of the hole, relative to which the packets are defined, can be read off from the earlier radiation. They are fixed anew only once in every slot of the length r_h ln^k S₀ with k ≥ 2. Each time this costs O(ln S₀), together o(S₀).)"
New: "(The place and the velocity of the hole, relative to which the packets are defined, are fixed anew once in every slot of a length of about S₀^{3/5}r₀. They are read off from what is left after the slot, together and as accurately as the uncertainty relation allows. (The cut after which this is done is centred at the hole, so that besides the hole practically nothing is left.) This costs nothing: the entropy of the hole falls in the slot by minus the conditional entropy of the radiation of the slot, given the earlier radiation, and the conditional entropy is a concave function of the state. For the next slot one starts again from the original state. During a slot the hole leaves the straight line that is fixed in this way only by about S₀^{−1/10}r₀, if its recoil fluctuates as in Hawking's calculation (statement 3 of A2), and its mass differs only by a small fraction from its mean value (statement 2). The cuts between the slots are at fixed retarded times. The few waves that straddle a cut have together the entropy o(S₀). Details are in II.3, section 10. One can also read off place and velocity from the earlier radiation, as the first version did with the place. Then all labels together cost O(S₀^{2/5} ln S₀).)"

**19a. II.1, Step 5, "*A check on step 3.*"**
Old: "This gives S(N(u)) ≤ 1.0425 S_BH(u) + o(S₀) directly. So without the thought experiment of step 3 the upper bound is only slightly weaker."
New: "This gives S(N(u)) ≤ 1.0425 S_BH(u) + o(S₀) directly. (II.3 proves step 4 for any two times after the Page time as long as S_BH ≥ δS₀, for every fixed δ > 0. The rest of the evaporation adds at most 0.45 δS₀; see (11.3).) So without the thought experiment of step 3 the upper bound is only slightly weaker."

**20. II.1, table "What is used where".** Add a row: "| A2 of II.2 (the mass and the recoil of the hole fluctuate as in Hawking's calculation) | step 4: statements 2 and 3, for the mass and the place of the hole; step 6: the recoil |".

**20a. II.2, §2, assumption A2.** The three statements stay as they are. Add after statement 3: "(Step 4 uses statement 3 also for short times: in every time of S₀^{1/10}r₀ or more the hole sends out less than twice the energy that it sends out on average in Hawking's calculation; see II.3, sections 1 and 10.)" (The next line of A2, "The probabilities of exceptions may be any fixed power of 1/S₀", holds for this, too.)

**21. II.2, §7.4.4, R7.** Add at the end of the paragraph that states R7: "(The packets are defined relative to the position of the hole. Because the hole recoils, the commutators can be exactly numbers only for a hole that stays at its place. What the proof uses is that the radiation has, up to an error o(1), the state and the second moments that it would have for commutators that are exactly numbers. Position and velocity are read off after a slot, and both parts of R7 are used relative to them; see II.3, section 1, (3) and (5). If they are read off from the earlier radiation, R7 is used as it stands here, during a whole slot; II.3, section 10.)"

**22. II.2, §7.4.4, "*c belongs to the hole.*"** Stays, with the same addition as in 16.

**23. II.2, §7.4.4, Theorem 9, last sentence of the first paragraph of the statement.**
Old: "The same holds for the radiation that a device outside has stored, if it sends back at most S₀^{1−δ} quanta of ordinary energy, for some δ > 0."
New: "[Not claimed, and not redone with II.3: The same holds for the radiation that a device outside has stored, if it sends back at most S₀^{1−δ} quanta of ordinary energy, for some δ > 0.]"

**24. II.2, §7.4.4, proof of Theorem 9.** Replace the paragraph "*Labels.*" by:

> *Labels.* The entropy of the hole is followed through slots with a length between S₀^{3/5}r₀ and 2S₀^{3/5}r₀. The cuts between them are at fixed retarded times. Let E be the radiation before a slot and F that of the slot. The whole is in a pure state, so the entropy of the hole falls in the slot by −S(F|E). Let x be the position and the momentum of the hole after the slot. They are read off from what is left then, together and as accurately as the uncertainty relation allows (with coherent states), after a cut that is centred at the hole, so that besides the hole practically nothing is left. The operators that do this commute with E and F. So the state of E and F is the mixture of its states for given x, and because the conditional entropy is concave, the fall is at most its mean value over x. This label is used only in this slot. For the next one the argument starts again from the original state, so the label costs nothing. From now on x is given, and the packets are defined in the inertial frame in which the hole of this position and momentum is at rest at the origin. By its recoil and by the uncertainty relation the hole leaves the origin of this frame during the slot only by about S₀^{−1/10}r₀. (One can also read off place and velocity from the earlier radiation at the beginning of the slot, as the first version did with the place. This costs O(ln S₀) for every slot, together o(S₀), and R7 is then used as it stands, during the whole slot.) The few waves that straddle a cut have together the entropy o(S₀) (II.3, section 10).

Replace "*One packet.*" and "*The largest value.*", with the formulas between them and the paragraph in brackets "(Only the mean values ⟨f_i*f_j⟩, …)", by:

> *One period, and the average over all offsets.* See II.3. In short: the packets are those of II.3, section 2. A slot is divided into periods of m packets, beginning at an offset s. For every x and s the entropy of the hole falls in the slot by Σ_p S_x(F_p|R_p) + S_x(G_s|R(u_ν)), where F_p are the packets of the period p, R_p what is left after them, and G_s the waves that are in no packet. The left side does not depend on s. By strong subadditivity S_x(F_p|R_p) ≤ S_x(F_p|C_p) with the packets c of the same period, which commute with all radiation that has gone out until then. This is at most 𝒮(N) = Tr g(N) − Tr g(N_CC), where N is the matrix of the second moments. 𝒮 is concave and does not decrease with N. The average over the periods, over s and over x makes N stationary, up to terms that only make it smaller, and assumption 3 (the second part of R7) gives its value at every frequency (II.3, Lemma B). For a long period one finds the integral over the entropies of the single frequencies (II.3, Lemma C): in one partial wave the entropy of the hole falls per unit of time at most by
>
> ∫ dω/2π [g(n) − g((1−Γ)n)].
>
> The errors are bounded in II.3, sections 7 to 10, and are together o(S₀).
>
> (The commutators need not be exactly numbers. S_x(F_p|R_p) = −S_x(F_p|E_p) with the earlier radiation E_p, because the whole is in a pure state, and this conditional entropy is continuous, with a bound that does not depend on the size of E_p [Wi]. So it is enough that the radiation has, up to an error o(1), the state and the second moments that it would have for commutators that are exactly numbers; II.3, sections 1, 3 and 7.)

**25. II.2, §7.4.4, proof of Theorem 9, "*A device.*"** The paragraph uses f_j and X_j of the replaced text. Add at its beginning: "[In this paragraph f_j is one packet, and X_j are the packets of the same partial wave that go out after it and the packets c of its period, as in the first version. The statement about devices is not claimed (Part I, §I.2), and it was not redone with II.3.]"

**26. II.2, §7.4.4, "*A hole of finite size.*"**
Old: "*A hole of finite size.* The result is not only asymptotic. With packets of 4 r_h"
New: "*A hole of finite size.* The proof is asymptotic. The following numbers are numerical values for the stationary state and one choice of packets. They are not proved bounds, and the error terms of II.3 are not included. With packets of 4 r_h"
The paragraphs "*How accurate is R7?*" and "*Numbers.*" stay.

**27. II.2, §7.4.4, "*A hole of finite size.*", last sentences.**
Old: "The labels cost O(ln S₀) for every slot. A slot may last much longer than in Section 6 [not included], for example S₀^{1/4}r_h, because the hole moves in this time only by about S₀^{−1/4}r_h. So this cost is negligible."
New: "The labels cost nothing, because they are read off from what is left after a slot (II.3, section 10)."

**28. II.2, §7.4.4, "*An upper bound without warm surroundings.*"**
Old: "If the hole leaves no remnant in empty space, one can apply the theorem to the time from u until the end."
New: "If the hole leaves no remnant in empty space, one can apply the theorem to the time from u until the end (II.3, (11.3))."

## README.md and issue.md of the package

The same statements occur there. (Line numbers of the files of the first version, here in `prior/package/`.)

**README.md**
- l. 1, title. Old: "(partial result, under stated assumptions; one step of the lower bound open)". New: "(partial result, under stated assumptions)".
- l. 3. Old: "it leaves open 4.1 % of the maximum of the Page curve, and one step of its lower bound is not proved as written." New: "it leaves open 4.1 % of the maximum of the Page curve." And: Old: "(the run's own same-model subagents, a deep review and an audit by Claude Opus 5.5); no human has read them." New: "(the run's own same-model subagents, a deep review and an audit by Claude Opus 5.5; II.3, the stationarity step, only by its own scripts and by fresh-context subagents of the model that wrote it, Claude Opus 5.6); no human has read them."
- l. 10, the item "Its entropy for every given hole". Old: "and no remnants in colder surroundings (assumptions 2–6)." New: "and no remnants in colder surroundings (assumptions 2–6), and for the lower bound after u_P also that mass and recoil of the hole fluctuate as in Hawking's calculation (statements 2 and 3 of A2, `proof.md` Part II.2, §2)."
- l. 14. Old: "The lower bound is written out and has one identified gap, the stationarity step." New: "The lower bound is proved, too, for S₀ → ∞; it also uses that mass and recoil of the hole fluctuate as in Hawking's calculation (A2). Its stationarity step, a gap in the first version, is written out in `proof.md`, II.3."
- l. 22. Old: "The statement on spheres at rest needs in addition A2" New: "The lower bound after the Page time needs in addition statements 2 and 3 of A2 (mass and recoil of the hole), and the statement on spheres at rest needs A2"
- l. 23, the item "The stationarity gap". Replace it by: "**The stationarity step (closed).** The first version averaged over the packets of one lattice, which gives only lattice-periodic second moments. The proof now averages over all offsets of the lattice, too (`proof.md`, II.3). κ is unchanged. The error bounds are useful only for very large ln S₀; the numbers for holes of finite size stay numerical."
- l. 24. Old: "κ = 0.04255 needs the reflection law with errors small compared with the transmission Γ at every frequency used." New: "For S₀ → ∞, errors of the reflection law that are o(1) are enough for κ = 0.04255. The commutators need not be exactly numbers, if the radiation has, up to o(1), the state and the second moments that belong to numbers (`proof.md`, II.3, sections 1 and 11). For a hole of given size they have to be small compared with the smallest transmission Γ that is used." And: Old: "If it is assumed only where Γ ≥ 10⁻⁵, the run's computation gives κ = 0.0438, and the bound becomes about 0.025 S₀ (4.2 %)." New: "If it is assumed only where Γ ≥ 10⁻⁵, the run's computation gives κ = 0.0438, and the bound becomes about 0.025 S₀ (4.2 %). This variant is numerical; the proof does not cover it."
- l. 30. Old: "with 33 listed editorial edits (31 tags " [not included]" at references to omitted material, and two passages of wording that the deep review asked to correct)." New: "with 33 listed editorial edits (31 tags " [not included]" at references to omitted material, and two passages of wording that the deep review asked to correct) and the changes for the stationarity step, which are listed there, too. II.3, the stationarity step written out, is not the run's text."
- l. 32 to 39, the line numbers of `proof.md`. All of them have to be set anew when the changes have been made. (They are too small by two already now: Step 4 is in l. 225, R7 in l. 595, Theorem 9 in l. 617. In `revision/package_changed/README.md` they are set.)
- l. 35, proof map, item 4. Old: "and Theorem 9 with its proof (l. 615, §7.4.4)." New: "and Theorem 9 with its proof (l. 615, §7.4.4); the stationarity step in II.3."
- l. 39. Old: "Step 4 (l. 223), at "One packet" (l. 235), with the stationarity step and the accuracy of assumption 5 (`proof.md` §I.4, items 1 and 2);" New: "Step 4, with the stationarity step in II.3 and the accuracy of assumption 5 (`proof.md` §I.4, items 1 and 2);"
- l. 49. Old: "Part II of `proof.md` was checked by script against the run's files." New: "II.1 and II.2 of `proof.md` were checked by script against the run's files before the changes for the stationarity step. II.3 has its own checks (`revision/checks/run.sh`; they need also sympy, and take about a minute with 16 processes)."
- l. 53, "Sources". Old: "and Part II has the run's reference list, cut to the entries cited in the excerpts." New: "Part II has the run's reference list, cut to the entries cited in the excerpts, and II.3 has its own list (at the end of its section 13)."
- l. 61 to 64, "Run details". They stay (history). Add an item at the end: "**The stationarity step.** `proof.md`, II.3, and the changes that go with it in Part I, II.1, II.2 and this README were written after that by a second autonomous run of Claude Opus 5.6, with fresh-context subagents of the same model as reviewers. The deep review and the audit have not seen them."
- l. 70. Old: "verbatim except for 33 listed editorial edits)" New: "verbatim except for 33 listed editorial edits and the listed changes for the stationarity step, which is II.3)". Add three rows to this table: "| `revision/changes.md` | the changes for II.3, with the old wording |", "| `revision/checks/` | the checks of II.3: scripts, their output, `run.sh` |" and "| `reviews/` | the reports of the reviewers of II.3, and the versions that they read |"

**issue.md**
- l. 1, title. Old: "(photons, gravitons; one proof step open)". New: "(photons, gravitons)". And: Old: "under six assumptions" New: "under stated assumptions"
- l. 11. Old: "that are not derived from a theory of quantum gravity, with one step of the lower bound (stationarity) open." New: "that are not derived from a theory of quantum gravity."
- l. 18. Old: "under assumptions 1–6 below and without quantum extremal surfaces, rather than assuming an island formula, with one step of the lower bound (stationarity) open;" New: "under assumptions 1–6 below (and, after the Page time, statements 2 and 3 of A2) and without quantum extremal surfaces, rather than assuming an island formula;"
- l. 26. Old: "(κ numerical; the stationarity step of the lower bound is open)" New: "(κ numerical; the lower bound after the Page time also uses that mass and recoil of the hole fluctuate as in Hawking's calculation)"
- l. 42. Old: "and its head lists the 33 editorial edits:" New: "and its head lists the changes for the stationarity step (II.3, which is not the run's text) and the 33 editorial edits of the first version:"
- l. 44. Add at the end: "The checks of the stationarity step (II.3) are separate: `revision/checks/run.sh`, about a minute with 16 processes."
- l. 59, "Sources used". Old: "The other works cited in Part II are listed in its reference list; each was opened by the run, some as abstracts only, as marked there." New: "The other works cited in II.1 and II.2 are listed in the reference list of Part II; each was opened by the run, some as abstracts only, as marked there. II.3 cites in addition arXiv:math/0204049, 1505.05586, quant-ph/0205064 and quant-ph/0509154, opened when it was written."
- l. 67 to 70, "Tools used". Add after this list, as an item of its own (the list names the work of another model): "The stationarity step (`proof.md`, II.3) and the changes that go with it in Part I, II.1, II.2, the README and this issue were written after that by a second autonomous run of Claude Opus 5.6, with fresh-context subagents of the same model as reviewers."
- l. 71. Old: "Software: Python 3.12 (numpy 2.2.6, scipy 1.15.3)." New: "Software: Python 3.12 (numpy 2.2.6, scipy 1.15.3; for the checks of II.3 also sympy 1.14.0)."
- l. 75 to 87 (model, harness, working time, cost). They describe the first run. The same data of the second run have to be added by whoever submits it; that run cannot see its own cost.
- l. 95. Old: "(the statement on spheres at rest needs in addition A2 of `proof.md` Part II.2, §2:" New: "(the lower bound after the Page time needs in addition statements 2 and 3 of A2 of `proof.md` Part II.2, §2, on mass and recoil of the hole; the statement on spheres at rest needs all of A2:"
- l. 97. Replace the item by: "The stationarity step of Theorem 9 (the lower bound after the Page time) was a gap in the first version. It is now written out (`proof.md`, II.3): the bound is averaged over all offsets of the packet lattice, and κ is unchanged. It has been checked only by AI agents."
- l. 98. Old: "κ = 0.04255 needs assumption 5 with errors small compared with the transmission Γ;" New: "For S₀ → ∞, κ = 0.04255 needs assumption 5 only with errors o(1) (in the form of II.3, section 1, (5), which allows for commutators that are not exactly numbers); for a hole of given size they have to be small compared with the smallest transmission Γ that is used;" And: Old: "and a bound of about 0.025 S₀ (4.2 %)." New: "and a bound of about 0.025 S₀ (4.2 %), a numerical value that the proof does not cover."
- l. 102. Old: "(the run's own same-model subagents, a deep review and an audit by Claude Opus 5.5); no human has read them." New: "(the run's own same-model subagents, a deep review and an audit by Claude Opus 5.5; II.3, the stationarity step, only by its own scripts and by fresh-context subagents of the model that wrote it, Claude Opus 5.6); no human has read them."
- l. 105. Old: "Part II of `proof.md` was checked by script against the run's files." New: "II.1 and II.2 of `proof.md` were checked by script against the run's files before the changes for the stationarity step."
- l. 106. Old: "at "One packet", with the stationarity step and the accuracy of assumption 5;" New: "with the stationarity step (II.3) and the accuracy of assumption 5;"

## What does not change

- All numbers: κ = 0.04255 (photons alone 0.0441, gravitons alone 0.0288), 0.0244 S₀, 4.1 %, 5.92 and 0.252 for each quantum, S_BH(u_P) = 0.5975 S₀, and all numbers of (A), (C) and (D).
- The inequalities of (A) to (D) and of Theorem 9, and the hypotheses of Theorem 9 (A1–A3 and R7). R7 is used together with the causality in assumption 1, in the form of (3a) to (3d) and (5) of II.3, section 1. If place and velocity of the hole are read off from the earlier radiation (the first version did this with the place), this form follows from the two, with R7 taken literally during a whole slot. For the place that is read off after a slot it is what R7 means for a hole that moves. The average over the offsets and the bound for one slot (II.3, sections 2 to 9) use assumptions 1, 2, 3 and 5 relative to the place of the hole, and statements 2 and 3 of A2 are needed to know its mass and this place (II.3, sections 1 and 10).
- Steps 1, 2, 3, 5 and 6 (in step 5 only a reference to II.3 is added, item 19a), Theorems 1, 2 and 3, Corollary 5.
- "Partial result", conditional on physical assumptions about the hole; "no human has read the proofs".
- `verify/`: its scripts and numbers. The new checks are in `revision/checks/`.
