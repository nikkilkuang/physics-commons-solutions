# Review round 3: what was done about each point

The two reports are `round3_G.md` (header, outcome table, B0-B4) and `round3_H.md` (B5-B9, B.R, map, short version, README, scripts, clarity).
They refer to the fourth draft of `section11/carryover.md` (2026-12-29 04:06 UTC). Every point was compared with `proof.md`, the outputs or the
cited source before anything was changed.

## Reviewer H: 0 FATAL, 0 GAP, 3 MINOR, 9 COSMETIC; no verdict refuted

| Finding | What was done |
|---|---|
| H1 MINOR: short_version.md says that a critical point on dB_R contributes -8 pi^2 k rho_bar "to the mass formula" | wrong, as the reviewer says: this is the contribution to int div X dx; in (11.4) the term is +8 pi^2 k rho_bar. Corrected at once (04:46 UTC). carryover.md had it right. |
| H2 MINOR: the crossing between T = 0.745 and T = 0.75 was computed with averaged coefficients, not with f_n | corrected: for f_n the crossing is between T = 0.5 and T = 0.8; the narrow bracket is now attributed to the averaged coefficients |
| H3 MINOR: Kim's Theorem 1.8 assumes that u is already C^{m,gamma} on each side ((1.15)) | checked in the paper: correct. The hypothesis and the induction on m are now stated in B.R |
| H4: Step 3 of A1 does not use r > R only | short version corrected |
| H5: conditions missing in the tables of B8 | added: j_a >= j_a(R, lambda_1), j_{a,n} -> infinity, h_n <= n^-3 fixed before T, "data" for R_* |
| H6: (N1)-(N5) should be (N1)-(N4) | corrected (also G3) |
| H7: Rellich-Kondrachov in the Wikipedia article only for p < n | one clause added |
| H8: ambiguous sentence in B6, Step 2 | rewritten |
| H9: README, "so every step ... has a written proof" does not follow | two sentences |
| H10: "false for data that satisfy Theorem 3" can be read as a statement on solutions of the coupled system | explained in the table of carryover.md and in README |
| H11: status.json has old numbers | updated |
| H12: map.md, column "First verdict" and the marks (*) are working history | column renamed and brought into line, marks removed |

## Reviewer G: 0 FATAL, 0 GAP, 2 MINOR, 4 COSMETIC; no verdict refuted

| Finding | What was done |
|---|---|
| G1 MINOR: in the paragraph "Checks" after Proposition B.6 two numbers of check_b6_direct.py are described wrongly (the number 0.972R for T = 0.5 is a zero of the continued exterior series, not the critical point; T = 0.745 and 0.75 belong to the averaged coefficients) | the same point as H2; corrected as proposed: no critical point in r >= R for T = 0.5; the interval 0.745-0.75 is attributed to the averaged coefficients. (The reviewer found with f_n itself a crossing at T = 0.744-0.745 and, for averaged coefficients and T = 0.5, the critical point at 0.9637R.) |
| G2 MINOR: (8.1) gives U_0 but not alpha_0 | the orbit metric of the extreme Kerr-Newman slice and the formula for alpha_0 are added, also in map.md |
| G3: (N1)-(N5) should be (N1)-(N4) in B1a; (N5) is used in 14.2 but does not need the bound of rho_bar | corrected; the remark on (N5) is added in B1a and in map.md |
| G4: r is written for abs(Z) in the region where r is only some extension | "In this proof r = abs(Z) on all of Omega" added |
| G5: at Gamma and dB_R, Lemma B.5 is needed besides Lemma B.3(a) | reference added |
| G6: "two statements of Appendix A fail" is not exact, because (F1), (F2) are not available either; "after the table" should be "after the tables" | both sentences changed |

The reviewer's scripts are in `round3_G_scripts/`. I repeated the two that test something new: `interface_flux_theta.py` (flux balance with a jump of
qbar that depends on theta, critical points of order 1 and 2 exactly on r = R, on and off the equator: the defect is 8 pi^2 k rho_bar(x_i) up to 2.4e-10)
and `pole_and_axis.py` (exact power series at a pole: Y is even in t and positive, alpha = O(t^2)). Same results.
`crossing.py` (Proposition B.6(a) with the oscillating f itself, another surface, coupled harmonics instead of finite elements) confirms that the literal A3
fails in general: for n = 180 the critical point crosses r = R at T of about 0.99; for n = 360 there is none outside for T = 0.4 and one at 1.062R for T = 1.
I repeated these cases and added the program, with a driver, as `section11/checks/check_b6_harmonics.py`.
