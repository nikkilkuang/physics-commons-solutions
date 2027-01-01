Second certificate for Proposition S.1 of ../../solution/slope_bound.md (P'(alpha) > 4 for c <= 4/5, alpha <= a_1(c)); an additional check, not a part of the proof.
This folder: 0.06 <= c <= 4/5.  For c <= 0.06 the certificate in ../ext_B_all is sufficient (a_1 = a_0 there).
The driver was checked during the run by a referee with a fresh context: ../review10_second_slope.md (yes, if the run ends with "VERIFIED BY THE SECOND PROGRAM").  The output was read and its coverage tested again by another reader: ../review11_additions.md.

own_slope_new.py      the driver (written by the author of the text); uses own.py, own_cert.py, own_strip.py of ../ext_B_all (written by a referee) unchanged
second_slope.jsonl    one line for every strip (part A) and every block of cells (part B) with the numbers alpha between the accepted cells
second_slope.txt      output of the run (2027-01-01 14:47:30 to 19:04:49 UTC, 16 processes); the last lines are the table and the result
sample_second.py/txt  test: areas with exact fractions, 400 computed orbits (time integration) against the bounds of the blocks
simcheck_new.py       test of the coverage check with simulated output and planted defects
own_slope.py, slope_second.*, simcheck.py, first_start/
                      first version of the driver and its output (13:38:42 to 14:47:06 UTC).  82 strips of its part A are used in second_slope.jsonl; its part B is not used (see the docstring of own_slope_new.py)

Repeat:  python3 own_slope_new.py check second_slope.jsonl          coverage and final line from the stored lines (seconds)
         python3 ../ext_X/cover.py second_slope.jsonl               the same with the test of the referee
         python3 own_slope_new.py all OUT.jsonl 16                  everything (about 80 h of CPU time)
         python3 own_slope_new.py block 0.6 0.61 0 5.1              one block with a line for every cell (about 2 minutes)
