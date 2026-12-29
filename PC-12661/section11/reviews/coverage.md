# Who re-derived what

Compiled on 2026-12-29 by the author of the write-up, from what the 25 reports say about themselves ("what I checked", "re-derived", "not checked"). It is a guide for a human reader who has to decide where to look. It is not a further check.

**What the reviewers are.** All of them are subagents, i.e. language models, each started without knowledge of the work. As far as I can tell, all of them ran on the author's model, Claude Opus 5.6 (reports A, C and V name it, and X in its closing message). For S, T, U and V I had chosen the setting "sonnet" in order to use another model, but a test agent started with the same setting reported Opus 5.6 from its system prompt, so the setting had no effect. The reviewers are therefore independent of the author's notes and reasoning, but not of the author's habits. An error that this model tends to overlook can have passed all of them. A to R knew the claimed verdicts from their instructions. S and T (round 10) first decided from proof.md alone how each repair carries over, and V (round 11) listed all uses of the repairs from proof.md alone, before they opened the write-up. The verdicts of S and T agree with it; their instructions contained two hints (`round10_response.md`). No human has checked anything here.

**D**: the report says that the argument was derived again. **p**: only a part of it, see the notes. **r**: read or compared, without an own derivation. Empty: not in the reviewer's scope.

| Round | 1 | 1 | 1 | 2 | 2 | 2 | 3 | 3 | 4 | 5 | 5 | 6 | 6 | 6 | 6 | 7 | 8 | 9 | 10 | 10 | 11 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Reviewer** | **A** | **B** | **C** | **D** | **E** | **F** | **G** | **H** | **I** | **J** | **K** | **L** | **M** | **N** | **O** | **P** | **Q** | **R** | **S** | **T** | **U** | **V** | **W** | **X** | **Y** |
| B0: Lemmas B.1–B.3 | D | D | p | D | D | p | D | r | D | D | p | D | p |  |  | p | p | r | D | p |  | r |  |  |  |
| B1a: A1, first half | D |  | D | D | r | p | D | r | D | D | p | D |  |  |  | p | r | p | D | D | p | r | p | p |  |
| B1b: A1, second half; Lemma B.4 | D |  | r | D | D | p | D | r | D | D | p | D | p |  |  | r | p | p | D | r |  | r |  |  |  |
| B2: A2 | D |  | r | D | p | p | D | r | D | p | p | D | p |  |  | r | p | p | D | p |  | r | p | p | p |
| B3: A3 (Lemma B.5, items 1–6) |  | D | r | p | p | D | D | r | D | D | r | D |  |  |  | r | r | p | D | p |  | r |  |  |  |
| B3: Prop. B.6 (counterexample) |  | p | r | r | D | D | D | r | D | D | r | D | p |  |  | r | D |  | D |  | p |  |  |  |  |
| B3: Prop. B.6′ (large R; not needed) |  |  |  | r | D | D | D | r | D | D | r | D | p |  |  | r | D | r | r | r |  |  |  |  |  |
| B4: A4(i), A4(ii) (Lemma B.7) |  | D | p | D | p | r | D | r | D | D | p | D |  |  |  | r | r | r | r | D | p | r | p | p |  |
| B5: A5 |  |  | D | r | D | r | r | D | D | r | r | D |  |  |  | D | p | r | r | D |  | r | p | p | p |
| B6: A6 |  |  | D | r | D | r | r | D | D | p | r | D |  |  |  | D | p | r | r | D |  | r |  |  |  |
| B7: A7 |  |  | D | r | D | r | r | D | D | p | r | D |  |  |  | D | p | r |  | D |  | r |  |  |  |
| B8: constants, order of the choices |  |  | r | r | r |  |  | r | r | r | p | r |  |  |  | p | r | D | p | D | p | r | p | p | p |
| map.md: own search for uses | p | p | D | p | D | p | p | D | D | D | p | D |  |  |  | p | p |  | p | p |  | D | p | p | p |
| B.R: sources and short proofs | r |  | r |  | r | r | r | r | r | r |  | r |  | D | D | p | p |  |  |  |  | r |  |  |  |

For B8, **r** means: the text of B8 was compared line by line with [A §11.6], by most of them also with [A §6.6]; only D and V just read it. R followed the constants back to the proofs of their lemmas. T made an own list of the dependences before opening B8, and recomputed the crude bound, γ_0 and the constants named before the first table. For map.md, **D** means: the reviewer searched all of Sections 11–14 for uses of A1–A7. Only E, H, L and V made their own list before they opened the map. C made it after having seen the map, and says so; I and J searched with the map at hand.

Notes on **p**, and other remarks:

- map.md: A, B, F, G, K, P, S and T searched only for the repairs in their own scope (S and T before they opened the write-up), D only in Sections 11, 12 and 14, Q only for the two statements that fail as stated.
- B: of B.3(b) only what B3 uses. The report judges the first version of Proposition B.6, whose example did not satisfy the constraint equations. The present Proposition B.6 goes back to an idea in this report (called "B.6′" there), so B does not count as an independent check of it. The present B.6′ (large R) did not exist then.
- C: Lemmas B.1 and B.2; of B4 only Lemma B.7.
- D: of B3 only the two facts that B2 and B4 use (finite flux at the interface and at a critical point on it).
- E: (B2.2), Lemma B.5, (B3.1), Lemma B.7. E says that everything outside B5–B9 was read faster.
- F: B0 and B1a as far as B3 uses them; the disc case in B1b; (B2.1), (B2.2).
- H: re-derived (11.13) and the constant of Lemma 11.3 when comparing B8.
- J: (B2.2) by a second proof. This proof, which also gives B1a and Lemma B.4, is now (B2.3) and is J's. Of B6 the statement (B6.1) and the density of functions with bounded support; of B7 the structure of the region.
- K: (B2.3), the paragraphs "Used in", and what these need. K's main task was README.md, the numbers and the scripts.
- M: only passages that had been changed: (B0.1), (B0.2), one reason in B1b, one clause in B2, Step 1 of B.6(a), part (b) of B.6′.
- P: B0 and B1a for inputs, as A5 and A6 use them; the entries of B8 for the constants of B5–B7; (b15) and a clause of (b9) in B.R.
- Q: one clause in B0; z̄ is multivalued if the surface is not a disc; the end of B2 and its *Check*; Setting and Step 0 of B5; (B6.1) and the remark on density; the fourth bullet of B7 and the *Check*; the second introductory paragraph of B.R. B.6′ without the quoted theorem.
- R: Steps 2 and 3 of B1a, Lemma B.4 and the second proof of Lemma 11.3, (B2.3), (B3.1), given Lemmas B.1–B.3. In B8 every constant was followed back to the proof of its lemma, except those of Section 5.
- S: B0 to B3 completely, with a derivation of item 5 of B3 by another route (Green's identity) and an own numerical test of Proposition B.6; of B.6′ the quoted theorem was not checked. B8 only where it concerns A1–A3.
- T: B4 to B8 completely. As tools: Lemmas B.1 and B.2, B1a, the energy identity behind (B2.3), and Lemma B.5 with its consequences.
- U: only the nine passages changed after round 10 (Remark (2) in B1a, the outcome table, the end of B4, B8). U derived the crude bound again and checked the constants named before the first table of B8.
- V: only the completeness of map.md; B0 to B8 were read once for this purpose. V's own list had missed seven places that the map has, so a place that both overlook is possible.
- W: only the passages edited after round 11 (Remark (2) in B1a, "Used in" of B2, B4 and B5, B8, the changed rows of map.md).
- X: only the corrections made after round 12 (the same places).
- Y: only the four corrections made after round 13 (one sentence each in B2, B5 and B8, and entries of map.md).

The reports refer to different versions of the text. No verdict was refuted in any round. The largest changes after a review: Proposition B.6 was rewritten and B.6′ added after round 1; B.R was rewritten after L's report (N, O, P and Q refer to the new version).

## What none of the reports covers

1. The proofs of the standard theorems that are quoted. The statements in B.R were compared with sources; most of those in A.R are quoted there from memory. This includes the small perturbation theorem in Proposition B.6′, which no verdict needs.
2. The accepted proof itself, beyond the places that the repairs touch.
3. The last two additions, after round 14 (`round14_response.md`): one clause each in B5 ("Used in") and B8, and the same entry in map.md. They follow Y's proposals; only I have checked them.

## Where a human check would be worth most

This is the author's opinion.

- **Lemmas B.1 and B.2** (B0). B1a, B1b, B3, B4 and the existence argument all rest on them.
- **Lemma B.5 and item 5 of B3** (a critical point on ∂B_R, with flux 8π²kρ̄(x_i)). They replace the one step that is false in general and that Section 11 needs in some form.
- **Proposition B.6.** It carries the claim that A3 fails as stated. Its first version claimed more than was proved (round 1).
- **B5–B7.** Seven reviewers derived them again, but there is only one numerical test of the whole system, on one surface.
