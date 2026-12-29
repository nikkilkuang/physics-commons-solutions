p = '/workspace/reviews/round2_E.md'; s = open(p, encoding='utf8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b)

# MINOR 1: exact statement of what needs the bound
rep("""*What is wrong.* Both proofs use N <= 3M: Lemma 6.3 in (6.7), Proposition 11.4 in l. 1332 (S^2/W <= 3M S^2/(NW), hence (11.11)) and in the estimate of D. Both use the bound of |n_1| that follows from (N3), and Y > delta and E' < 2E_1 where w > 0, i.e. (N4). [A 4.2] proves (N1)-(N6) only for 0 <= Y <= 2Y_max and gamma >= gamma_0(M, delta, Y_max). On D_a this is Y <= Y_max = 8R e^{2j_a}, i.e. rho_bar <= 4R, i.e. B1a. [A 11.3] says so itself (l. 1291: "They use (3.6), (2.7), 1.5, and rho_bar <= 4R").""",
"""*What is wrong.* Lemma 6.3 uses N <= 3M in (6.7) (l. 954) and E' < 2E_1 where w > 0 (l. 947). Proposition 11.4 uses Lemma 6.3, and N <= 3M again in l. 1332 (S^2/W <= 3M S^2/(NW), hence (11.11)) and in the estimate of D. N <= 3M is (N1), and E' < 2E_1 comes from (N2). [A 4.2] proves (N1) and (N2) only for 0 <= Y <= 2Y_max and gamma >= gamma_0(M, delta, Y_max), and Y <= Y_max = 8R e^{2j_a} on D_a is rho_bar <= 4R, i.e. B1a. [A 5.2] derives it in this way (l. 834: "Lemma 2.2(ii) gives 0 <= rho_bar <= 4R in B_R, so 0 < Y <= Y_max on D_a and delta <= N <= 3M"), and [A 11.3] says the same (l. 1291: "They use (3.6), (2.7), 1.5, and rho_bar <= 4R"). The other properties used, (N3) and Y > delta where w > 0, hold for all Y > 0.""")
rep("""*Fix.* "uses rho_bar <= 4R only through (N1)-(N4) (valid because Y <= Y_max on D_a and gamma >= gamma_0); the bounds delta <= N <= 3M and w <= 2 do not depend on R, j_a, gamma".""",
"""*Fix.* "uses rho_bar <= 4R only through (N1), (N2) (valid because Y <= Y_max on D_a and gamma >= gamma_0); the bounds delta <= N <= 3M and w <= 2 do not depend on R, j_a, gamma".""")

# MINOR 5: numbers from the complete re-run
rep("""*What the saved outputs show.* "smallest nodal value -7.0e-02" and "-6.0e-02" among the *resolved* cases. I located the first: seed 106, minimum/maximum -2.7 percent on grid 2 and -1.7 percent on grid 3. In the refinement run the minimum is negative in all 21 runs, and it does not decrease as the maximum excess does: for seed 170 it is -0.27, -0.52, -0.68 on grids 2, 4, 8, i.e. -8, -15, -19 percent of the maximum; for seeds 54, 62, 304, 306 it grows from grid 2 to grid 4 and then decreases.""",
"""*What the runs show.* The saved outputs give the smallest nodal value for the resolved cases only (-7.0e-02 and -6.0e-02), and for the refinement run. I re-ran both rows of the table and looked at the minimum in all cases. Below, percent means smallest nodal value / largest value on B_R, on grid 3 if nothing else is said.

- Resolved, 10^0.5: the worst case is seed 106. It has -2.7, -1.7, -1.1, -0.7, -0.3 percent on grids 2, 3, 4, 5, 7, so here the negative values tend to 0, as they must.
- Resolved, 10^1.5, q + df^2: 4 of 33 cases are below -0.1 percent, the worst is -1.4 percent (seed 78).
- Unresolved, 10^1.5, q + df^2: 35 of 37 cases are below -0.1 percent, the worst is -31 percent (seed 118; -28, -31, -31, -26 percent on grids 2, 3, 4, 6). This is larger than the 12 percent quoted for the maximum, and no saved output shows it.
- Refinement run: the minimum is negative in all 21 runs, and it does not decrease as the maximum excess does. For seed 170 it is -8, -15, -19 percent on grids 2, 4, 8; for seeds 54, 62, 304, 306 it grows from grid 2 to grid 4 and then decreases.""")
rep("""But "This is the behaviour of a discretization error" is supported by the maximum only, and "resolved" (convergence on r = R) does not mean that the discrete solution is accurate near the core.

*Fix.* Add these numbers to "Limits of the random test".""",
"""But "This is the behaviour of a discretization error" is supported by the maximum only, and "resolved" (convergence on r = R) does not mean that the discrete solution is accurate near the core.

*Fix.* Say in "Limits of the random test" that the test looks at the upper bound only, and add these numbers.""")

# Section 2: what was read for completeness
rep("""- I found no place that is missing in map.md. In particular 12.3, 13.1-13.8 and 14.1-14.3 contain no further use.""",
"""- I found no place that is missing in map.md. In particular 12.3, 13.1-13.8 and 14.1-14.3 contain no further use: I read 8.1-8.3 and 13.1-14.3 again completely for uses without a cross-reference. 8 and 13 are about maps on R^3 and on the half-plane {rho > 0}, which is simply connected (this is where alpha in 13.5 is defined); 14.2 uses (N5), which needs Y <= M only and no bound of rho_bar.""")
rep("""- All line numbers in map.md are correct.""",
"""- All line numbers in map.md are correct. By a script: every phrase that carryover.md and map.md put in quotation marks is in proof.md (some formulas are abridged or in ASCII), and every equation, lemma and proposition number they refer to exists.""")

# Section 6: re-runs
rep("""*Re-run from a private copy (at most 4 processes; results equal to the saved ones up to rounding):* check_local, check_f5_flux, check_b6_exterior, check_constants, check_large_R, check_wormhole, check_b2_bound, check_crossing_value: completely. check_disc_case: seeds 0-47. check_a1_random: the 70 surfaces with q + df^2, amplitude 10^0.5 (57 resolved, 13 unresolved, minimum -7.0e-02, as saved). cross_interface: part A level 1; part B, T = 0.5 with 8 nodes per period.

*Not re-run:* check_a1_refine (only grids 2 and 3 of its seeds), the rest of check_a1_random and cross_interface, check_disc_case seeds 48-95.""",
"""*Re-run from a private copy (at most 4 processes; results equal to the saved ones up to rounding):* check_local, check_f5_flux, check_b6_exterior, check_constants, check_large_R, check_wormhole, check_b2_bound, check_crossing_value, check_disc_case (seeds 0-95), check_a1_random (both rows; resolved/unresolved 19/51 rough, 57/13 and 33/37 for q + df^2) and cross_interface A: completely. cross_interface B: with 12 and with 8 nodes per period. check_a1_refine: grids 2 and 4 of all seven seeds. (Four of these commands took 80 to 100 s, a little over the limit of about one minute.)

*Not re-run:* check_a1_refine on grid 8; cross_interface B with 16 nodes per period.""")

# Section 8: what was not checked
rep("""*Not checked by me:* [A 8] beyond 8.1, [A 13.2-13.3, 13.5, 13.7-13.8] beyond the search for uses of A1-A7; the standard theorems quoted from memory;""",
"""*Not checked by me:* the correctness of the arguments in [A 8.2-8.3], [A 13.2-13.3, 13.5, 13.7-13.8] (I read them only for uses of A1-A7); the standard theorems quoted from memory;""")
open(p, 'w', encoding='utf8').write(s); print('ok', len(s.splitlines()), 'lines; last:', s.splitlines()[-1])
