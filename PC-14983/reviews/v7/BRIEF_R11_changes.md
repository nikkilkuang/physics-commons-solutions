# Brief for the referee R11 (changes from version 6 to version 7)

You are an expert in planar vector fields and bifurcation theory. A long text has been refereed completely in version 6; you check only what was changed afterwards, but you check that completely.

Text: `reviews/v7/solution_v7.md` (raw source; `_` is a subscript, `^` a superscript; Figures 1-3 in the same folder). List of changes: `reviews/v7/diff_v6_v7.txt` (word difference).
Question: `task.md`. Read nothing else in `reviews/` and not plan.md, log.md, status.json.

1. For every changed passage in sections 0-5: read the whole subsection in which it stands. Is the new wording mathematically correct, is every symbol defined at that point, does it say the same as the
   statement that is used later, does it contradict another place? If a reason or an estimate was added, derive it yourself (computer algebra or a short program where possible).
2. For the changed passages in section 6: compare every number and every statement about a program with the programs and logs in `solution/code/` (read the programs concerned; run the quick ones in
   a copy, e.g. `check_algebra.py`, `check_example.py`, `check_three_parabolas.py`, `check_graph.py`, 1-8 s each).
   Do this point LAST: a further numerical item (illustration of Propositions 5 and 6, to be inserted as item 5 in section 6.4) is written to `reviews/v7/item5.md` when its computation is finished
   (expected about 20:30 UTC, `date -u`). When you have finished everything else, look whether the file exists (if not: first write your report on the other points; then wait with a background command that ends when the file appears, at most 40 minutes;
   if waiting is not possible for you, write NOT VERIFIED for this item, another referee will check it). Then check it: read `run_sparkling.py`, `local_model.py`; compare every number with `sp_a.log`, `sp_a.json`, `sp_b.log`, `sp_b.json`, `local_0.05_0.1_1.5_1_1.7.json`, `tri_d0.05_l1.5_1_1.7.log`; do the programs compute
   what the text says? Recompute the derived numbers (ratios of differences, limits, exponents at the stored point) yourself. Is it clear that the item is not part of the proof?
3. Letters: the contact numbers of section 2 were renamed from E_i to ξ_i, the saddles in Lemmas 8 and 9 from A_i to V_i, the spaces of 1-jets in 3.5 from 𝔅_p to 𝔍_p. Search the whole text: is an old letter left
   somewhere, has a new letter a second meaning, do Figure 2 and the index of notation (end of section 0) agree with the text?
4. The example of levels for l=(3,1,4) in the proof of Proposition 5: recompute it from the rules (a)-(c) there. The table in the proof of Lemma 4: recompute it from 2.2 and compare it with Figure 2.
5. The derivation of (E3) from the wording of the problem (`task.md`) was moved from section 0 to section 6.2 and two sentences in it were made more explicit: check this argument completely, sentence by sentence.
6. Is the statement of the Theorem unchanged? Is any claim in the text stronger than before?

Severity: FATAL, GAP (missing argument), MINOR (wording, typo). Do not soften and do not invent problems; for each issue give the location, a concrete reason and the repair. If you could not verify something,
say NOT VERIFIED.
Report: `reviews/R11_diff_v7.md`: result in numbers, list of issues, a verdict for every change (CORRECT / CORRECT AFTER REPAIR / WRONG), what you recomputed. Scripts only in
`reviews/scratch_J/` (each command under about one minute, at most 4 processes). No network. Change no other file.
