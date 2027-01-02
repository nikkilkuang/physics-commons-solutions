# Reviews of the run

These are the reports of the 24 reviewing subagents that the run started: instances of the same model as the author
(Claude Opus 5.6), each with a fresh context and a brief written by the run. They are not independent reviews. Two of
them (2 January 2027) were started with the model name "sonnet", which in the run's environment led to the same model;
their reports say so. Each report has a header note; otherwise the reports are unchanged, apart from the container path
of the run folder (`../EDITS.md`). The session record of each subagent is in `../trace/subagents/`, in a folder named
after its report (`../trace/README.md`). The run also started helper subagents that wrote no report; they are listed in
`../trace/README.md`.

| report | who | what it checked | verdict (from the report, shortened) | trace |
|---|---|---|---|---|
| `2026-12-31_additions2_check.md` | second checker of additions | the additions of 15:14 UTC: the volume test, `independent/portable/`, the table scripts, the README | "Yes, `next_rev/` may replace `solution/` after the corrections 1 to 4" | `additions2_check-ad6a761f128fbe45d` |
| `2026-12-31_additions_check.md` | checker of additions | the additions to the text of 11:05 UTC (staging copy `next_rev/`) | "Yes, `next_rev/` may replace `solution/`, after the corrections 1 to 3" | `additions_check-ad06d7d4ed02b3fd2` |
| `2026-12-31_code_audit.md` | auditor of the programs | the C++ programs of `solution/code/` (version of 03:04 UTC) | "No unsound step"; three weaknesses and a missing complete run of the audited sources, fixed by the run | `code_audit-a73520b795f68ff14` |
| `2026-12-31_corrections_check.md` | checker of the corrections after the final review | the corrections after the final review | all OK except the credits ("the list is not complete"); completed by the run | `corrections_check-ab7e82510befcd681` |
| `2026-12-31_final_review.md` | final referee | the complete files of 04:56 UTC (text, programs, logs, reproduction, credits) | "Verdict: no gap found"; two corrections outside the proof required (done) | `final_review-a15fb33a0902e51dd` |
| `2026-12-31_independent_verification.md` | author of the second proof | a second proof of Theorem 4 with new programs written from `solution.md` only (now `solution/independent/`) | "My programs prove (E), (T), (O), (I) and (A) on the complete parameter domain" | `independent_verification-ac9b5d7ea45033de9` |
| `2026-12-31_math_review.md` | referee of the mathematics | the statement, the logic and every hand-made step of `solution.md` (version of 03:04 UTC); Theorem 4 taken as a list of inequalities for the programs | "I found no fatal gap and no wrong step." Two repairs required, made by the run | `math_review-a5d9b37eba3c764a2` |
| `2027-01-01_actionmap_check.md` | checker of the action map | the corrected numerical action map, with a search of its own at all 84 parameter points | "The changes are right in substance"; 14 orbits that the table lacked (added) | `actionmap_check-a35beb96c6928716f` |
| `2027-01-01_arb_audit.md` | auditor of the third proof | the Python program `code/arb/theorem4.py` (Arb) | "Yes: a complete run of theorem4.py proves Theorem 4 as stated in section 4"; one condition to be tested by the program (done) | `arb_audit-a60678f5ccb4d4e54` |
| `2027-01-01_arb_changes_check.md` | checker of the changes after that audit | the final `theorem4.py`, §12, the numbers, the README draft | the mathematics of §12 right, the changes harmless; three corrections of the description and the PDF (done) | `arb_changes_check-a1070befe8158611f` |
| `2027-01-01_complete_review.md` | referee of the whole text | the whole text with the hand derivations of §13, and the third proof | "Yes. The claim 'full solution' is justified." Ten small corrections, mainly explanations (done) | `complete_review-a2c7ab001e53d4914` |
| `2027-01-01_corrections2_check.md` | checker of the corrections after the complete review | the changes of the text and of `algebra_appendix.py`, the README draft | "No change to the mathematics is wrong"; one false sentence of the README draft (corrected) | `corrections2_check-ac7ca1ea6a459bbe1` |
| `2027-01-01_credits2_check.md` | second checker of the credits | the changed credits, §11 and the references | "The changed passages are right in substance" | `credits2_check-aed76f924f3363896` |
| `2027-01-01_credits3_check.md` | third checker of the credits | the last changed passages of `solution.md`, `README.md` and `status.json` | true except for one phrase; six things to correct (done) | `credits3_check-a971f6ced89ecdaef` |
| `2027-01-01_credits4_check.md` | fourth checker of the credits | the passages changed after the third check (older literature, the rotating Kepler limit) | "The new credits are right" | `credits4_check-afcdc0af1a076bbb2` |
| `2027-01-01_credits_check.md` | checker of the credits | the comparison of the text with its sources | "The credits are not complete, and two sentences of §11 are wrong" (corrected) | `credits_check-afbcdf4228df3cce4` |
| `2027-01-01_last_check.md` | checker before a release | the corrections, the records of the GCC runs, the last literature search, the README draft | "I found no error in the mathematics, the program, the numbers or the PDF and HTML files"; three sentences to correct (done) | `last_check-a51fde94b960bc968` |
| `2027-01-01_numpy_changes_check.md` | checker of the changes after that audit | the changes of `theorem4_numpy.py`, its test, `solution.md`, `README.md` | "every change is harmless for the proof"; more tests and more exact wording asked for (done) | `numpy_changes_check-a32969c92f8eda0e9` |
| `2027-01-01_numpy_program_audit.md` | auditor of the fourth proof | the program `code/numpy_only/theorem4_numpy.py`, line by line | "Yes." No error that invalidates the proof; eleven remarks (done) | `numpy_program_audit-ad6b4bcb71fa40e9e` |
| `2027-01-01_referee_final_text.md` | referee of the whole text | the whole text once more, with own calculations | "Accept after a minor correction"; one false sentence on the literature in §0, not used in the proof (corrected) | `referee_final_text-a67b4709250821ee8` |
| `2027-01-01_second_audit_changes_check.md` | checker of the changes after the second-proof audit | the changed programs of the second proof and their records | "The changed programs are sound" | `second_audit_changes_check-aec9a1628c0862625` |
| `2027-01-01_second_proof_audit.md` | auditor of the second proof | the programs of `solution/independent/`, line by line | "I found no error that opens a hole"; two conditions to be put into the programs (done) | `second_proof_audit-ad316546cd3b72a8d` |
| `2027-01-02_arb_program_audit.md` | auditor of the third proof | `code/arb/theorem4.py` once more, with a complete run and own tests | "I found no error and no gap"; three remarks on style | `arb_program_audit-a1da51a6238ab283c` |
| `2027-01-02_text_review.md` | referee of the hand-written part | §§0-9 and 13, with own calculations | "I found no error and no gap that would invalidate Theorem 1"; three remarks on wording (done) | `text_review-a10bb02a3cf443e7f` |

The working folders of the reviewers (`reviews/scratch_*/`, with their own programs and logs) are not included.
