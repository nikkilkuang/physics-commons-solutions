# Brief for R10: reproduction of the computations and check of the citations

You did not write any of this. Your task is to find out whether a reader who has only the deliverables can reproduce every number, and whether the text says exactly what the programs show.

Work in the copy `reviews/repro/` (README.md and `solution/`); do not change anything outside this folder except your report. No network. The stored logs (`*.log`, `hp_*.json`)
were written by the author: first move them to a subfolder `stored/`, run the programs yourself, then compare.

1. **Commands.** Follow the section "Reproduce" of README.md literally: `run_quick.sh`, then every command that is not covered by it (check_double_eye.py; check_triangles.py for
   d=0.1, 0.05, 0.02; the three runs of run_hidden_pair.py; the two figure programs; the build of the text). Report run times, exit codes, and every difference between your output and the
   stored one (expected: only times and last digits). Run the long ones one after the other, each in the background with a log file, not in one long foreground command.
2. **Every number in section 6 of `solution/solution.md`** (6.1 first table, 6.3 completely, 6.4 completely including both tables) and every number in README.md: name the output line that shows it,
   or say that it is not reproduced. Recompute the closed formulas (values of m, determinant of condition (B), the closed form of the curve T for the example, multiplicities 4+4+1+1) with a few lines of
   your own code, without importing the author's programs.
3. **Do the programs check what the text says they check?** Read each `check_*.py` and `run_hidden_pair.py`. For each: what exactly is asserted, would a wrong formula in the text be noticed, is there a
   test that can never fail, is anything claimed in 6.4 or in the README that the program does not do? In particular check_algebra.py ("all displayed formulas of sections 1-4 that are identities", "rank
   statements ... symbolically for all l_i>0"), check_T_combos.py (108 combinations), check_graph.py (cyclic orders, corners, faces, closed walks, time reversal).
   For at least four of the programs introduce a small deliberate error in a scratch copy (e.g. change a sign or an index in a formula) and see whether the program stops with an error.
4. **Citations.** Compare the list of references at the end of `solution/solution.md` and the section "Sources" of README.md with the saved sources in `sources/` (TeX sources, saved abstract
   pages, saved article texts): authors, titles, identifiers, version, journal data, literal quotations in sections 0 and 6.5, the statement attributed to each source. Say for every entry: confirmed, wrong,
   or not checkable from the saved files.

Do not trust words such as "checked" or "pass"; look at what is computed. Scripts of your own only in `reviews/repro/scratch/`; every single command under about two minutes.
Report: `reviews/R10_reproduction.md` with sections 1-4, a list of all discrepancies with severity (WRONG NUMBER / MISLEADING STATEMENT / MINOR), and a one-paragraph verdict. Write only what you did
yourself; mark everything else NOT CHECKED.
