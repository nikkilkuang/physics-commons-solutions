# Reviews of the follow-up run (seven reports)

The follow-up run started nine reviewing subagents: instances of the same model as the author (Claude Opus 5.6), each
with a fresh context and a brief written by the run, asked to find the gap. They are not independent reviews. Two of them
(R1 and R2) reviewed the contact case (Theorems 2 and 3); their reports are part of our earlier submission #18047. The
other seven reports are included here. Each has a header note and is otherwise unchanged, apart from the container path
of the run folder (`../EDITS.md`).

Each review read a frozen copy of the texts as they were when it was started. The run applied the repairs afterwards;
the texts in `../solution/` are the later ones. The final texts of Parts A-C of `../solution/solution.md` (unchanged
since 14:02 UTC on 2027-01-01) had no further review by the run. The session of every review, with its brief and its
report, is in `../trace/subagents/`; see `../trace/README.md`.

| file | started, last entry (UTC) | what it reviewed | verdict of the report | session |
|---|---|---|---|---|
| `review_R3a_lemmaNT_sec0-5.md` | 10:22, 11:02 | Lemma NT, Sections 0-5 (Part B), before the edits of Section 8 and of Lemma NT′ | proved by this text; no fatal or major issue, seven minor remarks | `../trace/subagents/review_R3a_lemmaNT_sec0-5-a1f9477a18bf93d6f/` |
| `review_R3b_lemmaNT_sec6-7.md` | 10:22, 10:48 | Lemma NT, Sections 6-7 (Part B), given the statements of Lemmas 1-8, same version | proved by this text; no fatal or major issue, six minor remarks | `../trace/subagents/review_R3b_lemmaNT_sec6-7-a1465c830e8ea6218/` |
| `review_R4_theoremP.md` | 10:22, 10:47 | an earlier form of Theorem P (a "volume" version of Section 3 of Part A, later replaced) | proved by this text (given Lemma NT and [DS]); no fatal or major issue, six minor issues | `../trace/subagents/review_R4_theoremP-ae7c1ba9907592064/` |
| `review_R5_theoremP_E.md` | 12:08, 12:42 | Lemma NT′ (Part B, Section 8) and Theorem P, Sections 0-2 (Part A) | proved by this text; no fatal or major issue, four minor issues | `../trace/subagents/review_R5_theoremP_E-afd20da25d5311a45/` |
| `review_R6_theoremP_sec3.md` | 12:40, 13:01 | the statement of Theorem P and Section 3 of Part A, with Section 3 of [DS] | proved by this text (given Lemmas 1, 2 and [DS]); five minor points | `../trace/subagents/review_R6_theoremP_sec3-a591bc867c1df2004/` |
| `review_R7_theoremQ.md` | 13:26, 13:53 | Theorem Q, its Corollary and the Example (Part C), with Section 2.2 of [MOT] | proved after minor repairs; no fatal or major issue, seven minor issues | `../trace/subagents/review_R7_theoremQ-a215ef78335008cbe/` |
| `review_R8a_nonorientable.md` | 13:40, 14:01 | Section 4 of Part A (exteriors that are not orientable) and Lemma NT′ (Part B, Section 8) | proved by this text; no fatal or major finding, four minor findings | `../trace/subagents/review_R8a_nonorientable-ad0ff0337205111ef/` |

Not included: the frozen inputs of the reviews (`reviews/input_*/`: copies of the texts as reviewed and of third-party
sources) and their working folders with the reviews' scripts (`reviews/scratch_*/`).
