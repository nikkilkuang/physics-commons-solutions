# Reviews of the run (index, written for the submission)

**AI reviews by fresh-context subagents of the same model (Claude Opus 5.6) during the run; not independent, not human.**
We do not count them as verification. Each report is the run's file, with a header note and with the container path of
the run folder removed (`EDITS.md`, section 2); it refers to the text as it was at the time of the report. The folders next
to the reports hold the reviewers' scripts and outputs. The session of each subagent (its task from the main agent, its
work and its final message) is in `trace/subagents/<label>-<agent id>/session.jsonl.gz`. Some reports refer to files of
the run that are not included (its plan, log and status file).

| report | what it reviews (its first line) | session in `trace/subagents/` |
|---|---|---|
| `review_A4_repair.md` | Referee report: the repaired step in Appendix A.4 and the accompanying wording changes | `review_A4_repair-a83f12809543da946/` |
| `review_adversarial_1.md` | Adversarial review 1: main chain (Sections 0, 1, 2, 3.1, 3.2, 3.4) | `review_adversarial_1-ae43b58240640ef6e/` |
| `review_adversarial_2.md` | Adversarial review 2: Section 3.3 and Appendix A (modules (I1)-(I7)) | `review_adversarial_2-ab9367fb318563bbe/` |
| `review_adversarial_3.md` | Adversarial review 3: Section 4 of solution/solution.md | `review_adversarial_3-a9f464e392d32ac5f/` |
| `review_appendix_modules.md` | Referee report on Appendix A, "Proofs of the modules (I1)-(I7)" | `review_appendix_modules-a4718bc069a55baa2/` |
| `review_final_complete.md` | Referee report on the complete document (PC-9560) | `review_final_complete-ad386710f3dbef037/` |
| `review_final_consistency.md` | Consistency check of the final files after the addition of Remark 6 | `review_final_consistency-a8df982a397c5a157/` |
| `review_final_part1.md` | Final review, part 1: Sections 0, 1, 2, 3 and Appendix A of `solution/solution.md`; README.md and status.json | `review_final_part1-a889f3a55cf80dbf2/` |
| `review_final_part2.md` | Final review, part 2: Section 4 (lower bound for rule (b), classes A and B) | `review_final_part2-ab8e74b5cf94025e0/` |
| `review_fixes_section4.md` | Re-check of the changed passages of Section 4 | `review_fixes_section4-a1bf060589b7bff62/` |
| `review_last_changes.md` | Review of the last changes (status paragraph, rule (b⁺) in Remark 1, wording changes) | `review_last_changes-aac5c31049bbb8632/` |
| `review_localised_contact.md` | Referee report: the localised contact theorem (Sections 4.1, 4.3, 4.4) | `review_localised_contact-adf77c28e314c151b/` |
| `review_localised_lemma.md` | Referee report: Lemma 4.5 (cut-off) and the second variation formulas (4.6), (4.7) | `review_localised_lemma-ac5811800de66289e/` |
| `review_lower_a_1.md` | Referee report 1 on Section 3, "Lower bound for rule (a)" | `review_lower_a_1-af78186bbab241de7/` |
| `review_lower_b_i.md` | Referee report: the contact theorem and Theorem 4.1(i) | `review_lower_b_i-af0229f0b62f008ec/` |
| `review_lower_b_ii.md` | Referee report on Section 4, part II: Theorem 4.1(ii), Corollary 4.2, Lemma 4.3, Section 4.5, Remarks 4.6 | `review_lower_b_ii-a61758f7a0f6bd8f5/` |
| `review_nosphere_part1.md` | Referee report: contact theorem without topological hypothesis, part 1 | `review_nosphere_part1-a8732b5e73b44dde7/` |
| `review_nosphere_part2.md` | Review of Proposition 4.4, Step 4, items (4d), (4e), (4f), (4g) | `review_nosphere_part2-a2208735fcff71306/` |
| `review_oneclass_section4.md` | Review of the shortened Section 4 (one class of exteriors) and of the summary files | `review_oneclass_section4-a8dba247b4759f01c/` |
| `review_reduction_G1_G2.md` | Review of plan.md, "Step 8, exact form of what is missing" (reduction to (G1), (G2)) | `review_reduction_G1_G2-a120708b6e675a117/` |
| `review_remark4_sentence.md` | Review: the changed sentence in Section 4.6, Remark 4 | `review_remark4_sentence-ab8be7b94e14a3b49/` |
| `review_remark6.md` | Review of Remark 6 (Section 4.6) and of the new parenthesis in Section 4.1 | `review_remark6-a25d502a60c9b6574/` |
| `review_strengthened_41i.md` | Review of the strengthened Theorem 4.1(i) / Proposition 4.4 (hypothesis (h4) with theta) | `review_strengthened_41i-a66c4744bc0497400/` |
| `review_thin_collar.md` | Review: thin collars (Section 4.5, Theorem 4.1(ii), Corollary 4.2(2)) | `review_thin_collar-a58bde68de709a6d8/` |
| `review_thin_collar_followup.md` | Follow-up review: two changes in Section 4 (definition of ℬ_r / (4.13); Remark 5 of Section 4.6) and the summary files | `review_thin_collar_followup-af9efc8193cd6c8c3/` |
| `review_upper_bound_1.md` | Referee report 1: Theorem 2.1 (upper bound, both admissibility rules) | `review_upper_bound_1-ab816a6c9ff6f2b58/` |
| `open_case_counterexample_attempt/report.md` | Open case of rule (b): attempt at a counterexample (fresh context, time box 2027-01-01 06:42:45–07:12:45 UTC) | `open_case_counterexample_attempt-af5209156d3b5ff3c/` |
| `open_case_proof_attempt/report.md` | Attempt at the open statement (O): report | `open_case_proof_attempt-a0754c08f152c035a/` |

Subagent session without a report in this folder: `fork_section3-af937f15ae383c615/`, a fork of the main agent (with its context, not a reviewer) that wrote the first version of Section 3 (`solution/parts/03_lower_a.md`, Theorem 3.1 and Corollary 3.2); see `trace/README.md`.
