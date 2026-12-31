# Instructions for referee R14 (changes v9 → v10 and short statements)

You are a referee with a fresh context. Be adversarial: assume that a repair introduced an error and try to find it.

Files (read only these; write only your report and, if you need programs, files in `reviews/scratch_M/`):
- `reviews/v10/solution_v10.md` (complete text, version 10), `reviews/v10/diff_v9_v10.txt` (every changed word against version 9)
- `reviews/R13_complete_v9.md` (report that caused the changes), section "R13" of `reviews/RESPONSE_round2.md` (answers of the author)
- `README.md`, `reviews/SUMMARY.md`, `status.json`, `task.md` (the question)
- `solution/solution.pdf` (delivered text; for the changed places only)

Questions:
1. For every changed or added sentence in the text: is it true, is the reason given sufficient, does it fit the text around it (notation, quantifiers, constants chosen before), is anything else in the text now inconsistent with it? Derive the added arguments yourself: Lemma 2 for α=0 (exactly one orbit in each arc, both for J_out and J_in; all other orbits leave U_0 in both time directions); 2.5 (N≥C_0ρ at |X|=X_0 for all small (d,e); 𝐓 = zeros of Δ near (0,0); no circular use of (2.9)); Lemma 7 (no part of Sk attached from outside); Proposition 2 (semicontinuity of the multiplicity "as in Lemma 3 with 4 in place of 10"); Theorem (ii) and its proof with the new meaning of "open".
2. Does every one of the eight points M1–M8 of R13 have a sufficient answer?
3. Is any sentence in README, SUMMARY or status.json untrue, out of date, or stronger than the text? (Numbers of referees, versions, FATAL/GAP/MINOR counts of R13, who read what, what was repeated.) The three files may be brought up to date by the author after your report; judge what is there.
4. Do the changed places in the delivered PDF agree with v10?

Report: `reviews/R14_changes_v10.md`: verdict in numbers (FATAL / GAP / MINOR), a table with one line per changed passage (CORRECT / NOT CORRECT + reason), list of issues with proposed repair, what you did not verify. FATAL = a statement is false; GAP = an argument is missing that a competent reader cannot supply in a few lines; MINOR = everything else. Time box: 30 minutes. Do not use the network. Do not change any other file.
