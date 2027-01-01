# Response to the first round of reviews (written by the author agent, 2026-12-31)

The three reports refer to the first version of `solution/` (kept in `work/solution_v1`). They found no error in the theorem, the proofs or the data. They found one false literature statement, a novelty claim that was too strong, and many smaller points. This table says what was changed. Section numbers refer to the current `solution/solution.md`.

## review_literature.md

| point | change |
|---|---|
| P1 false statement about W | removed. 5.3 "Origin" and 5.5 now say that W exists for almost entropic vectors (arXiv:2512.02767, Corollaries F and G) and that the idea of the proof is known |
| P2 short route not disclosed | sections 1, 7 (item 1) and README say it; the derivation is written out as a second proof in 5.5 and certified by `second_proof.py` |
| P3 arXiv:2607.16773 missing | opened and cited (Lemma 4, 5.5, 7) |
| P4 credit for several copies | section 4, after Lemma 3 and at Lemma 4 |
| P5 six types "hedged" by BBS | "left open by BBS"; described as a routine consequence of the published [4cI], not claimed as new |
| P6 "820 without contraction" | contraction removed everywhere: Lemma 2 is grouping only, all instances were searched again without contraction |
| P7 credit to the PC-5395 repository | names added; instances of F, the scan of Ingleton expressions and the name CDM credited |
| P8 E2 | 5.1 rewritten; `search/published_forms.py` compares the printed forms exactly |
| P9 1,165 | derived from 1,319 and 154 in section 7 |
| P10 fields | sections 1 and 3 |
| P11 duality | paragraph "Duality" in section 7; reason given in section 8 |
| P12, P13 unopened works, search description | section 7, "Novelty search" and "Not compared" |
| P14, P15 wording | 5.4 "Origin" rewritten; the remark on Matúš's families dropped |
| P16 | said once in section 1 |

## review_data.md

| problem | change |
|---|---|
| 1 `verify.py` accepts undecided orbits | it now asserts the claimed counts, the nine types and "no undecided orbit" |
| 2 "every displayed step" | now true: `verify.py` reads all 183 displayed relations of 5.2–5.4 from `solution.md` and checks each |
| 3 contraction | see P6 |
| 4 missing second certificates | added (21 in total); the text says that C excludes all four types that were open |
| 5 completeness | adjacency argument and `enum/adjacency_check.py` in section 2 |
| 6 type numbers | `enum/type_numbers.txt`, checked against the catalogue copy by `enum/map_catalogue.py` |
| 7 CSV, proof statements, S_i and K | CSV compared; list of relations must equal the text; no K any more |
| 8 `reproduce.sh` | path fixed; the catalogue is now only a check |
| 9 formats | section 8, "Data formats" |
| 10 binaries | removed |
| 11 split by field | said under the table in section 1 |
| 12, 13 | corrected |

## review_proofs.md

| problem | change |
|---|---|
| 1, 14 contraction | see P6 |
| 2 overstated verification | see problem 2 above |
| 3 "linear" in two senses | section 6: "nonnegative combination of linearly representable ones" |
| 4 mutual independence | 5.4, first paragraph |
| 5 opening sentence | section 5, first paragraph |
| 6 reasons | P and Q named at each use of Lemma 4; (J7), (F5), (C15) |
| 7, 8 certificates, "value" | section 4 |
| 9 letters | base set of Lemmas 3 and 4 is now G |
| 10 "Milestone M2" | not used in the text any more |
| 11, 12 wording | 5.4 "Origin", (F4) |
| 13 E1, E2 | said in 5.1 |
| 15 C on 333, 419, 612 | second certificates in the table; said in section 6 |
