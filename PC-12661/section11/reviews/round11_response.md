# Response to round 11 (reviewers U and V)

**Task.** U: refute nine passages of `carryover.md` that were changed after round 10 and that no reviewer had read. V: test the claim that `map.md` lists every place in Sections 11–14 where A1–A7 are used. V worked blind first: V made a list from `proof.md` alone (71 entries, saved at 12:04 UTC) and only then opened the map. Both signed off before 12:13 UTC. The deliverables were not changed while they worked.

**Model.** Both were started with the setting "sonnet", which was meant to give another model. V's report names Claude Opus 5.6, and a test agent started with the same setting quotes from its system prompt: "You are powered by the model named Opus 5.6." So the setting has no effect here, and my earlier statement that the reviewers of round 10 ran on another model was wrong. It is corrected in all files.

**Result.** No verdict refuted. U: 0 FATAL, 0 GAP, 1 MINOR, 4 COSMETIC. V: 0 GAP, 3 MINOR, 11 COSMETIC; verdict "not refuted, but incomplete": every place that V found is covered by an argument in `carryover.md`, but three uses were not named. V found no wrong line number and no wrong repair in the map. In the other direction, V's list had missed seven places that the map has, and two of V's entries were wrong; V says so.

| Finding | What was done |
|---|---|
| U1 MINOR: B1a, Remark (2): the case m′ = 0 is missing, and the position of the maximum off the axis needs m′ > 0 | both cases named |
| U2 COSMETIC: B8, "the constants whose value no repair changes" clashes with the rows "unchanged" in the table | "the following constants, whose values the repairs do not change" |
| U3 COSMETIC: B8, row ε_2^0: only parts of (N1), (N2), (N4) need the bound | reference to B1a added |
| U4 COSMETIC: B8, crude bound: other parameters as in the first table; uses 𝓔 < ∞ | added |
| U5 COSMETIC: B8, last sentence: the conclusion needs more than B2–B4. U proposed "B2–B7 produce no constant" | conclusion written out. Not in U's words: B5 and B7 do need one condition from 11.6, the tube condition for j_a |
| V-M1 MINOR: (11.7), l. 1311–1313, uses A4(i) (∇f = 0) and A4(ii) (U Lipschitz) | named in B4, "Used in", and in the map |
| V-M2 MINOR: (11.8), l. 1318–1322, uses the weak form with free test functions (first step of A5) | named in B5, "Used in", and in the map |
| V-M3 MINOR: l. 1380, the identity with min(ρ̄, 2L′) uses the same weak form | the same, with the cut-off that is needed |
| V-C1 to C9, C11 COSMETIC: places named in the text but not in the map, or consequences | rows added to the map, marked (V) |
| V-C10 COSMETIC: "(2.9) is used in 11.4": Lemma 11.3 is trivial if 𝓔 = ∞ | corrected in B2, "Used in", and in the map |

I checked each point at its place in `proof.md`. No reviewer has read these last corrections.
