The computer-assisted inputs of Theorem 1 in solution/solution.md (Theorem H), verified once more without the library Arb (python-flint).

  bash run_all.sh [processes]        5 minutes of CPU time; half a minute to two minutes with 15 processes. It must end with "ALL THREE PARTS VERIFIED".
  The output of 2027-01-01 19:52-19:54 UTC is in run_all_output.txt.

Part  input                                  program                                          written by                      arithmetic
1     Proposition 4.5 (348 cells, with the   ../review1_computer_code/ind_midrad.py           a referee                       own midpoint-radius arithmetic on doubles with a-priori
      Hopf point in the last cell)                                                            (../review1_computer.md)        rounding bounds, exponentials from mpmath
2     Proposition 4.6 (junction at omega_0)  junction_without_arb.py (uses verify() of        the author                      the same, then intervals of mpmath (mpmath.iv)
                                             part 1)
3     the numbers of Sections 5 and 6        ../review1_analysis_code/check_numbers.py and    a referee                       intervals of mpmath; closed formulas with sympy
      (alpha >= 3)                           the last lines of run_all.sh                     (../review1_analysis.md),
                                                                                              the last lines: the author

Parts 1 and 3 are the programs of the first two referees, unchanged (byte-identical to the files in their working folders of 2026-12-31 21:24 UTC), applied to the final file solution/data/centers.json. Part 2 is new: until then both programs for Proposition 4.6
(certify_curve.py and the referee's ind_junction.py) used Arb.

Notes
* The estimates that part 1 evaluates are NOT those of Section 4.4 of solution.md. They are described at the beginning of ind_midrad.py (pieces in t, a maximum over pairs of coordinates,
  s' < 0 in the last cell). Another referee derived them again: ../review12_without_arb.md.
* ../review12_without_arb.md checked this folder: part 2 is a valid proof, and the three parts cover every computer-assisted input of Theorem 1. Because of its findings 1 to 3 the following was
  added to run_all.sh at 19:52 UTC, while the referee was working: the test that all 348 records are there and true, the test that the mesh increases from double(0.885) to exactly pi/2, and 0.33 e^3 > 4. The programs
  were not changed. Damaged copies of the data and of the records (last node moved, two nodes exchanged, one test false, one record missing) are rejected by the new test.
  The referee read and ran this new version too (the report says which findings it repairs).
* python-flint: in parts 2 and 3 run_all.sh blocks its import. For part 1 it tests only that importing ind_midrad.py does not load it; the referee of this folder ran all 348 cells with the
  import blocked in every worker process, and all pass. Called directly, check_numbers.py would load python-flint through sympy, but only for the closed formulas.
* ind_midrad.py would lose a NaN silently, because Python's max(x, nan) is x. The referee of this folder ran all cells and the short cell of part 2 with versions of max, min and the sums that stop
  at NaN or infinity: none occurs.
* The tests are assert statements, so the programs must not be started with python3 -O.
* The intervals that junction_without_arb.py prints are rounded to the nearest decimal; its tests use the unrounded end points.
* The mesh and the centres are those of the text; they are data, not claims. Trusted are IEEE double arithmetic, the matrix product of numpy/OpenBLAS (within the error bounds in
  ind_midrad.py), mpmath and, for the closed formulas, sympy.
* curve_cells.json: one record for every cell (Z, radius r, M, rho, margins).

This is an additional check. The proof in solution.md rests on solution/code/certify_curve.py and solution/code/check_tail.py.
