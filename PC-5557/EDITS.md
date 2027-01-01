# Changes made for this submission

The run (GPT-6.2 Astra in the Codex CLI 0.177.3, 2026-12-31 to 2027-01-01) left 41 files in `solution/`, 105 rereads
of its own text in `reviews/`, a `README.md`, `status.json`, `log.md`, `plan.md` and downloaded material in `sources/`.
This folder contains a selection of them, with the changes below and nothing else. The changes were made by the
packaging agent (Claude Opus 5.5) following our deep review of the run and the instructions of the human. They add no
mathematics: the one added subsection and the notes are marked "added for this submission" (or "for this submission")
where they appear.

**Unchanged copies of the run's files:** `solution/verify.py`, the eight helper modules `solution/verify_*.py`,
`solution/effective_oracle.py`, `solution/verification.txt`, and the 10 files in `sources/` (other than
`sources/README.md`). The bodies of `solution/query-memory.md`, `solution/uniform-criterion.md` and
`solution/effective-oracle.md` are unchanged below their header notes.

**New files:** `README.md`, `status.json` (replacing the run's), `EDITS.md`, `SHA256SUMS.txt`,
`solution/run_verify.py`, `solution/requirements.txt`, `sources/README.md`, `trace/` and `independent_checks/` (our
deep reviewer's check and its output, unchanged, with a README).

**Not included from the run:** its `README.md` and `status.json` (replaced), `plan.md`, `task.md` (the problem
statement on the Physics Commons site), `reviews/` (the 105 same-session rereads), the notes of `solution/` other than
those above (`accepting-sets.md`, `checkpoint-attempt.md`, `checkpoint-seeds.md`, `classical-addresses.md`, `complement-criterion.md`, `cycle-congruences.md`, `cycle-density.md`, `cycle-edits.md`, `cycle-moment-test.md`, `cycle-preparation.md`, `cycle-promise.md`, `cycle-witnesses.md`, `dual-scores.md`, `fiber-interpolation.md`, `four-scan.md`, `gap-obstruction.md`, `local-row-tests.md`, `ordered-score.md`, `product-projection.md`, `singleton-test.md`, `spectral-traces.md`, `witness-length.md`, `word-degree.md`, `word-frequencies.md`, `word-gap.md`), and, in `sources/`, everything except the saved responses that `verify.py` parses
(downloaded papers, extracted texts, publisher pages and other search responses).

The sha256 of the run's final `solution/solution.md` is `c09da8beda68ee97f236f9f0031e2ac858ed089327200616968d5ba73ad6ad6a`. In the lists below, "run line" numbers refer to
the run's files; each replaced text occurred exactly once in its file. Line breaks inside quoted text are shown as
spaces, and long removed passages are given by their line range, length, sha256 and first words.

## `solution/solution.md`

1. (replace, run line 3) heading: the file task.md (the problem statement given to the run) is not included.

Old:
```text
## Problem from task.md
```
New:
```text
## Problem
```

2. (replace, run line 21) heading of the paragraph: scope wording of the deep review (no "sharp separation" headline).

Old:
```text
**Sharp restricted separation on one word language.**
```
New:
```text
**Total-query bounds for one word language.**
```

3. (replace, run line 21) pointer added (deep review, gap a): the general-threshold upper bound holds on the joint oracle with (182).

Old:
```text
each using a single batch.
```
New:
```text
each using a single batch. *(Added for this submission: the \(\lceil(n+1)/2\rceil\) bound uses the paired auxiliary block (182) of this oracle; see "Matching the all-gap lower bound in total queries" below.)*
```

4. (replace, run line 21) the per-witness memory-round inequality (173) is not claimed.

Old:
```text
For uniformly specified rounds the general-threshold bound strengthens to \(2T_w+S_w\ge n-O_V(\log(n+2))\), where \(T_w\) is the largest number of calls in a round and \(S_w\) the largest retained \(c+2b\) at a boundary over that witness's positive-probability branches, with \(c\) classical bits and \(b\) qubits. The maxima may occur on different branches. 
```
New:
```text
[… omitted for this submission: two sentences on a per-witness bound for calls per round and retained memory, (173) of the supplementary `query-memory.md`, which is not claimed …] 
```

5. (replace, run line 21) links: the proof is now in this file; the self-rereads in reviews/ are not included.

Old:
```text
[Full proof (173)–(182)](query-memory.md) · [Per-witness review](../reviews/103-per-witness-query-memory.md) · [Perfect-completeness review](../reviews/104-perfect-word-query-bound.md) · [Joint-oracle review](../reviews/105-paired-column-upper.md)
```
New:
```text
[Proof of the one-round case, (174)–(182)](#a-fixed-language-total-query-bounds) · [Supplementary note](query-memory.md)
```

6. (replace, run line 23) link to a self-reread in reviews/ (not included).

Old:
```text
 · [Written review](../reviews/47-computable-oracle.md)
```
New:
```text
(deleted)
```

7. (replace, run line 61) link to a self-reread in reviews/ (not included).

Old:
```text
 [Written review](../reviews/03-scope.md)
```
New:
```text
(deleted)
```

8. (replace, run line 80) pointer to a side result in a note that is not included.

Old:
```text
The [parity restriction](classical-addresses.md) gives the exact failure of that substitution at perfect completeness.
```
New:
```text
[… omitted for this submission: one sentence pointing to a side result on measured query addresses (`classical-addresses.md` [not included]) …]
```

9. (replace, run line 221) link to a self-reread in reviews/ (not included).

Old:
```text
 · [Written review](../reviews/48-computable-query-budgets.md)
```
New:
```text
(deleted)
```

10. (replace, run line 235) side results on measured query addresses and coherent-sample spans (not claimed; note not included).

Old: 690 characters, sha256 `b241ac76b81c69be73a657b0c7b71da7070e906bc73dfb443d56d389a6a590d9`, beginning:
```text
The [parity CNF argument](classical-addresses.md) excludes measured query addresses at perfect compl …
```
New:
```text
[… omitted for this submission: five sentences on side results for measured query addresses and for coherent-sample spans (`classical-addresses.md` [not included]); not claimed …]
```

11. (cut, run line 27–31) three further restricted separations (retained memory, measured addresses, limited quantum memory) proved in classical-addresses.md; not claimed.

Old: 3,079 characters, sha256 `f263bc9c712c855341460920aa0f5986f07601967a83dad69589fc34d3aa2a80`, beginning:
```text
**Fixed-language separation at all precise gaps.** There is an oracle on which the complete unary wo …
```
New:
```text
[… omitted for this submission: three paragraphs on further restricted separations for the same word language (a bound on retained classical and quantum memory between query rounds, a bound for perfectly complete verifiers that measure their query addresses, and a bound for limited retained quantum memory), proved in the run's `classical-addresses.md` [not included]; not claimed …]
```

12. (cut, run line 237–300) the collapsed block with Theorems 3–6 and exploratory notes; not claimed.

Old: 22,222 characters, sha256 `8e01fed544770ff13603c119ed1c005112768d3ef20898b359340b324cda5af7`, beginning:
```text
<details> <summary>Further reviewed restrictions and attempts at the unrestricted lower bound</summa …
```
New:
```text
[… omitted for this submission: the run's collapsed block "Further reviewed restrictions and attempts at the unrestricted lower bound" (its Theorems 3–6 and about thirty exploratory notes, with links to notes and self-rereads that are not included); not claimed …]
```

13. (added, run line —) added: the note at the top, the sections moved in (above), the note "added for this submission" at the start of the fixed-language section, the subsection "Consequence for P^PP" and the appendix header; order: Results, §§1–5, the fixed-language section, the criterion, §6, the omission marker of the collapsed block, the last line of the run's file, the appendix.


## `solution/query-memory.md` (moved into solution/solution.md)

14. (cut, run line 3–7) the rest of the theorem: the inequality (173) and its memory model (not claimed).

Old: 982 characters, sha256 `9ce6ef69d011f0d71f5fa4843571e628ab484576a85ccd19dea950148f4b6f4c`, beginning:
```text
Fix any correct PreciseQCMA verifier \(V\), with any allowed thresholds, and a uniform specification …
```
New:
```text
[… omitted for this submission: the rest of the theorem, i.e. the per-witness inequality (173) for every correct PreciseQCMA verifier and its resource model (see the note above) …]
```

15. (cut, run line 11) verifiers with bounded retained memory (not claimed).

Old: 624 characters, sha256 `c01d9de47a3b48af77c8684274d5306974457aaecd6c19420e7f708c284ed2c1`, beginning:
```text
On this **same oracle**, one correct classical-witness verifier uses one query per round, \(n/2+O(1) …
```
New:
```text
[… omitted for this submission: a paragraph on two further classical-witness verifiers on the same oracle with bounded retained memory and on the restricted separation given by bounding 2T_w + S_w; not claimed …]
```

16. (cut, run line 77) a verifier with n/2 + O(1) retained qubits, using (164) of a note not included.

Old: 892 characters, sha256 `f25724d9d1c60517f34fb638c1bf8d58fcc1a4f79ea60c93999baae161d3a468`, beginning:
```text
For the one-call-per-round verifier use the two sectors of dimension \(D\) in [the half-address chan …
```
New:
```text
[… omitted for this submission: the paragraph on the one-call-per-round verifier with n/2 + O(1) retained qubits, which uses (164) of `classical-addresses.md` [not included]; not claimed …]
```

17. (replace, run line 20) link to the passage copied into the appendix.

Old:
```text
(word-degree.md#cost-in-actual-permutation-letters)
```
New:
```text
(#cost-in-actual-permutation-letters)
```

18. (replace, run line 28) link to the passage copied into the appendix.

Old:
```text
(word-degree.md#a-column-selected-by-an-integer-sum)
```
New:
```text
(#a-column-selected-by-an-integer-sum)
```

19. (replace, run line 103) link to the passage copied into the appendix.

Old:
```text
(word-degree.md#a-coefficient-free-estimate-and-the-support-cost-at-arbitrary-degree)
```
New:
```text
(#a-coefficient-free-estimate-and-the-support-cost-at-arbitrary-degree)
```

20. (replace, run line 41) link to the passage copied into the appendix.

Old:
```text
(classical-addresses.md#simulating-the-unconditioned-state)
```
New:
```text
(#simulating-the-unconditioned-state)
```

21. (move, run line 1–end) moved into solution/solution.md as section "A fixed language: total-query bounds" (title replaced by that heading and a note; section headings one level lower).


## `solution/uniform-criterion.md` (moved into solution/solution.md)

22. (move, run line 1–81) its introduction and the sections "The two languages" to "A necessary uniform circuit lower bound" copied into solution/solution.md as section "The missing uniform reduction" (headings one level lower); followed there by the subsection "Consequence for P^PP (added for this submission)".


## `solution/word-degree.md` (passages copied into the appendix)

23. (replace, run line 41) link to a note that is not included.

Old:
```text
[equation (2)](accepting-sets.md)
```
New:
```text
equation (2) of the run's note `accepting-sets.md` [not included]
```

24. (copy, run line 11–35, 37–43, 93–100) copied into the appendix of solution/solution.md (headings one level lower): the section "A column selected by an integer sum" (complete) and the first three paragraphs of "Cost in actual permutation letters" and of "A coefficient-free estimate and the support cost at arbitrary degree".


## `solution/classical-addresses.md` (passage copied into the appendix)

25. (copy, run line 237–261) copied into the appendix of solution/solution.md: the first four paragraphs of the section "Simulating the unconditioned state" ((160)–(162)).


## `solution/query-memory.md`

26. (added, run line —) header note added; body unchanged.


## `solution/uniform-criterion.md`

27. (added, run line —) header note added; body unchanged.


## `solution/effective-oracle.md`

28. (added, run line —) header note added; body unchanged.


## `solution/sources.md`

29. (replace, run line 3) label of the run's internal plan removed from the heading.

Old: 44 characters, sha256 `c0e458756f431ec3ef4c1f2d5709884e76894dee8ea5a2334022b7483eef6720` (not quoted).
New:
```text
## Posed question and oracle conventions
```

30. (replace, run line 26) label of the run's internal plan removed from the heading.

Old: 49 characters, sha256 `c258083986dc44480de89f797e600b658ddf3d638d1f346a16dde141d014bfce` (not quoted).
New:
```text
## Classical question and lower-bound sources
```

31. (replace, run line 44) sentence on a failed rate-limited request (the later citer check is in README.md).

Old: 83 characters, sha256 `ddc878435a97bce5f4250ccf8da71ebeed8e91df48a58cbdb670bfc5d068f6d3` (not quoted).
New:
```text
(deleted)
```

32. (replace, run line 46) sentence on a failed rate-limited request.

Old: 122 characters, sha256 `31892a97971965fc139fbed90cb99ab776c1bccd10f3967b90b0d87085e002f9` (not quoted).
New:
```text
(deleted)
```

33. (replace, run line 48) sentences on a failed rate-limited request, a link to a saved response that is not included, and the link of the failed request.

Old: 335 characters, sha256 `2529342a3ca05661513029c54649681fd05af690b80e3ecf2054219a0301a5fa` (not quoted).
New:
```text
(deleted)
```

34. (replace, run line 56) sentence on a report that could not be read (not cited).

Old:
```text
 The original Allender–Gore report's DOI resolves to the Rutgers publisher portal, whose public HTML returned a JavaScript shell.
```
New:
```text
(deleted)
```

35. (replace, run line 56) link to that report (not opened, so not cited).

Old:
```text
 · [Allender–Gore report DOI](https://doi.org/10.7282/t3028w0k)
```
New:
```text
(deleted)
```

36. (replace, run line 105) link to a note that is not included.

Old:
```text
[word-degree.md](word-degree.md)
```
New:
```text
`word-degree.md` [not included]
```

37. (cut, run line 62–67) section "Accepting sets and the witness-length restriction" omitted (side results or exploratory attempts).

Old: 1,260 characters, sha256 `612c3206b8120c83d411689e1b5165c251133b105de52501559c75cb5b582655`, beginning:
```text
## Accepting sets and the witness-length restriction  The bound for interleaved products in Gowers a …
```
New:
```text
(omitted)
```

38. (cut, run line 68–71) section "Exact-cover literature checked for the row argument" omitted (side results or exploratory attempts).

Old: 1,318 characters, sha256 `d5a4835716f02585ec48c78bd136f1441b0c8401d40a0566279c4638bbcdeada`, beginning:
```text
## Exact-cover literature checked for the row argument  Johnston's December 2026 Theorem 3 gives a w …
```
New:
```text
(omitted)
```

39. (cut, run line 72–81) section "Testing the published correlation bound on one witness" omitted (side results or exploratory attempts).

Old: 2,347 characters, sha256 `0b4b9a30f5b7839aedc841b1219ee3786f68cf589c0c0dedf91fb3bc8c93915e`, beginning:
```text
## Testing the published correlation bound on one witness  Kumar's Theorem 5.3 in arXiv:2304.02770 u …
```
New:
```text
(omitted)
```

40. (cut, run line 82–93) section "Checking the coded-GIP parameters" omitted (side results or exploratory attempts).

Old: 2,618 characters, sha256 `d2bddb2a8311fe2d0954466e5ca1c9293b4dce1089ad1721562437460445383a`, beginning:
```text
## Checking the coded-GIP parameters  Lemma 5.3 and the proof of Theorem 5.1 of Wang, Wang and Wu bo …
```
New:
```text
(omitted)
```

41. (cut, run line 94–97) section "Dimension in the group-product attempt" omitted (side results or exploratory attempts).

Old: 864 characters, sha256 `bb139bd79d658e01d4288586261467ab9a6fc36e75de6ddf1e481070a92b73bc`, beginning:
```text
## Dimension in the group-product attempt  Zorin-Kranich gives precisely the product-to-corners chan …
```
New:
```text
(omitted)
```

42. (cut, run line 98–102) section "Scope of the finite-program and uniform-circuit comparisons" omitted (side results or exploratory attempts).

Old: 1,222 characters, sha256 `d2136b7e7b385124a99da129d4194f056ef9d6f808277b23682f522d69b058b9`, beginning:
```text
## Scope of the finite-program and uniform-circuit comparisons  Idziak, Kawałek and Krzaczkowski des …
```
New:
```text
(omitted)
```

43. (cut, run line 107–110) section "Short checkpoint addresses" omitted (side results or exploratory attempts).

Old: 632 characters, sha256 `1c26eda9d53f05e5bd80a2e1ffad4202b5498607caf5a7dee36f82cf420ec078`, beginning:
```text
## Short checkpoint addresses  Cohen, Doron and Goldgraber describe the INW generator in section 2.3 …
```
New:
```text
(omitted)
```

44. (cut, run line 111–114) section "Sign rank in the competing-witness test" omitted (side results or exploratory attempts).

Old: 757 characters, sha256 `0ac3557b0d41f1b0561a3bb9b016b292cb9ca633de4f79304c409a639facc181`, beginning:
```text
## Sign rank in the competing-witness test  Alon, Moran and Yehudayoff state Forster's spectral boun …
```
New:
```text
(omitted)
```

45. (cut, run line 115–128) section "Moments on long permutation cycles" omitted (side results or exploratory attempts).

Old: 4,087 characters, sha256 `f3afae97431938a7a84d5511c830999fc2d9ac04aaeb7dff88232e5a28768fea`, beginning:
```text
## Moments on long permutation cycles  Campion Loth, Levet, Liu, Stucky, Sundaram and Yin define a w …
```
New:
```text
(omitted)
```

46. (cut, run line 129–138) section "Sources checked for the final uniformity and divisibility attempts" omitted (side results or exploratory attempts).

Old: 2,850 characters, sha256 `aa491c1b33fe601bcb12d17d66e0bbb995ed69443cd07c5bcb7eb15bb0f8966e`, beginning:
```text
## Sources checked for the final uniformity and divisibility attempts  The all-oracle bit criterion  …
```
New:
```text
(omitted)
```

47. (cut, run line 139–146) section "Torus approximation in the unrestricted nonzero-row test" omitted (side results or exploratory attempts).

Old: 2,022 characters, sha256 `a04d98b5e2f451e827a034975e53a39ef89ce91a25038f300cd5cf873ae0bc8c`, beginning:
```text
## Torus approximation in the unrestricted nonzero-row test  The saved arXiv title/abstract query in …
```
New:
```text
(omitted)
```

48. (cut, run line 147–150) section "Factorization proposal for the unrestricted word" omitted (side results or exploratory attempts).

Old: 703 characters, sha256 `027851a19aec55faafc22ce86cf911b3275f33d3c4eaff886885a0ab63074c73`, beginning:
```text
## Factorization proposal for the unrestricted word  Kufleitner gives a bounded-height factorization …
```
New:
```text
(omitted)
```

49. (cut, run line 151–159) section "The composition test" omitted (side results or exploratory attempts).

Old: 2,154 characters, sha256 `169f5c8ec9b3de258c8bf51174f8be090e95ddfcfe608ce693a74f3757d16b6e`, beginning:
```text
## The composition test  The cached arXiv search in composition-weak-error.xml returned six records. …
```
New:
```text
(omitted)
```

50. (cut, run line 160–163) section "Witness alignment across the two graph labels" omitted (side results or exploratory attempts).

Old: 612 characters, sha256 `b4eccd4b210d1b9931ff3ca57fa3a6d681a11cbbc0f752829ae3f3dda8315923`, beginning:
```text
## Witness alignment across the two graph labels  Sanders' Theorem 1.3 states a twofold-sumset obstr …
```
New:
```text
(omitted)
```

51. (cut, run line 164–167) section "Counting-complete bases" omitted (side results or exploratory attempts).

Old: 1,050 characters, sha256 `c00b294b4912d7e1141251d7829c9e738321ecdf7b07142dfb9db44dbcc107e7`, beginning:
```text
## Counting-complete bases  Kristiansen's publisher abstract states inversion for a jump on **honest …
```
New:
```text
(omitted)
```

52. (cut, run line 168–171) section "Perfect completeness with measured query addresses" omitted (side results or exploratory attempts).

Old: 705 characters, sha256 `9346403c017abd22e87d799f44d1eaeca0eb02f6d165c8b262da4afaf6250f4b`, beginning:
```text
## Perfect completeness with measured query addresses  Emdin, Kulikov, Mihajlin and Slezkin state th …
```
New:
```text
(omitted)
```

53. (cut, run line 172–175) section "Spectral simulation of the complete word verifier" omitted (side results or exploratory attempts).

Old: 702 characters, sha256 `fa9f0fd39194f8567269d19b7cbdacd3b3af9dc11e81a58fbf7aafe5cfd04829`, beginning:
```text
## Spectral simulation of the complete word verifier  Deshpande, Gorshkov and Fefferman define inver …
```
New:
```text
(omitted)
```

54. (cut, run line 176–182) section "Communication lower bound for limited quantum memory" omitted (side results or exploratory attempts).

Old: 1,521 characters, sha256 `8ec3ca863074632ae86ac999df442e60b0311b56fa1be2345a31ba23a214c8ad`, beginning:
```text
## Communication lower bound for limited quantum memory  The coherent-memory restriction uses Cao–Qi …
```
New:
```text
(omitted)
```

