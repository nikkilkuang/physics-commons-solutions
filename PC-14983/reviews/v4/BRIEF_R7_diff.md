# Brief for referee R7: check of the changes between version 3 and version 4

You are a fresh-context referee (planar vector fields, bifurcation theory). Read only files in `reviews/v4/`:
- `solution_v4.md`: complete text of the solution, version 4 (raw source text; `_` is a subscript, `^` a superscript; section numbers as in the text);
- `diff_v3_v4.txt`: word-by-word difference from version 3 (`[-old-]` / `{+new+}`).

Version 3 was read completely by another referee. Your task is only this: for **every** change in the difference file decide whether the new text is correct,
whether it is consistent with the rest of the text, and whether the passages that refer to it still use it correctly. In particular:

1. **1.5, paragraph "No elliptic sectors"** (new, replaces a citation of Andreev's theorem). Re-derive it completely: the semi-hyperbolic case; the nilpotent case
   (normal form x˙=y; sign of the index; at most one crossing of the axis {y=0}; the possible first and last quadrants; the differential inequality for m=2).
   Then check its use in Lemma 9 (3) and (4): that the hypotheses (multiplicity 2 and index 0, or multiplicity 3 and index −1, nonzero 1-jet) are really what is known there,
   and that the maximal invariant set in a small closed neighbourhood of such a zero is the zero itself.
2. **Section 0, derivation of (E3)** from the formulation of the problem statement (homeomorphisms H_α between neighbourhoods of the two equilibria; **H**, **H**^{-1} continuous at (0,O), (0,Õ)).
3. **Section 4, "Proof of (4.1)"** (new; short direct proof of the three estimates for the correspondence map of a hyperbolic saddle, uniform in the parameters). Re-derive it completely:
   the coordinate change (signs, smoothness, that the numerator vanishes on both axes), the reduction to the sections {Y=1}, {X=1}, the bound for u, the divergence formula for ∂_xD_v, the bound for ∂_αu,
   and the statement about the inverse maps.
4. **3.5 (3)**: coordinates in which the gaps Δ^ε are measured.
5. **6.1**: is every row of the second table a true description of what is proved at the place given?
6. All other changes (names of maps, references, wording).

Do not trust statements such as "checked" or "correct" in the files; verify. Use computer algebra or small numerical tests where useful
(own scripts only in `reviews/scratch_G/`, no command longer than about a minute). Do not change any file outside `scratch_G/` and your report. No network use.

Report: write `reviews/R7_diff_v4.md` with a list: change → CORRECT / GAP (with a precise description and, if possible, a repair) / FATAL / MINOR; then a one-paragraph verdict.
Say explicitly which changes you re-derived and which you only read. Your final message: the verdict in at most 15 lines.
