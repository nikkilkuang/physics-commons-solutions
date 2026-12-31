# Brief for referee R8: check of the changes between version 4 and version 5

You are a fresh-context referee (planar vector fields, bifurcation theory). Read only files in `reviews/v5/`:
- `solution_v5.md`: complete text of the solution, version 5 (raw source text; `_` is a subscript, `^` a superscript);
- `diff_v4_v5.txt`: word-by-word difference from version 4 (`[-old-]` / `{+new+}`);
- the figures `lemma4.png` and `prop5.png` (new in version 5; Figures 2 and 3 of the text).

The complete text was read by other referees in versions 2 and 3. Your task is only this: for **every** change decide whether the new text is correct, whether it is consistent
with the rest of the text, and whether the passages that refer to it still use it correctly. In particular:

1. **Definition of Σ, (S1)** (new condition: i and i' have exactly four sectors, all hyperbolic): is it a topological property of a single field, so that (5.1) h(Σ)=Σ̃ still follows? Is it verified where
   points of Σ are constructed (Proposition 5) and compatible with Propositions 4 and 6 and Lemma 12?
2. **Lemma 9, step (1)**: the argument by the local multiplicity at η=0. Re-derive it.
3. **Proposition 5, step (1)**: the use of Brouwer's theorem. Re-derive it (which map, which ball, why self-map).
4. **Section 0, (E3)**: the remark on H_0(O)=Õ.
5. **3.5 (2)**: the fixed complements.
6. **Figures 2 and 3**: compare Figure 2 with (2.8), with the position rules at the end of 2.2 and with the tables in the proof of Lemma 4 (in/out, above/below, cyclic order, direction of crossing).
   Compare Figure 3 with the nine prescriptions, the corners and the sides in the proof of Proposition 5 (positions of E, E_2, E_3, w, w_2, distances x_1, x_2, y_1, z_1, levels).
7. **2.1**: the added reason why the three omitted monomials are complementary also for v* (compare the proof of Lemma 1; is the matrix really block triangular with the same diagonal blocks?).
8. **1.5, "No elliptic sectors"**: the new wording ("stays in it") and the reason for "at most one crossing"; does Lemma 9 (3), (4) use exactly this statement?
9. **Proof of (4.1)**, last sentence (inverse maps).
10. All other changes (references, wording, tables in 6.1, list of standard facts, section 6).

Do not trust statements such as "checked" or "correct" in the files; verify. Own scripts only in `reviews/scratch_H/`, no command longer than about a minute. No network use.
Do not change any file outside `scratch_H/` and your report. Do not read plan.md, log.md, status.json, notes/ or other referees' reports.

Report: `reviews/R8_diff_v5.md` with one line or short paragraph per change: location, CORRECT / MINOR / GAP / FATAL, reason, repair if possible; what you re-derived and what you only read; one-paragraph verdict.
