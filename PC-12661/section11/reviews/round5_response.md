# Review round 5: what was done about each point

Two reviewers with a fresh context: `round5_J.md` (the mathematics of the corrected text) and `round5_K.md` (README.md, the numbers, the scripts of the random surfaces). No verdict refuted.

## Reviewer J (0 FATAL, 0 GAP, 1 MINOR, 4 COSMETIC)

J read the version of 06:53 UTC completely and then every changed passage of the version of 07:11 UTC. Its scripts are in `round5_J_scripts/`.

| Finding | What was done |
|---|---|
| MINOR 1: the list of places that use N <= 3M omits the bound of D after (11.12) and Lemma 6.2(ii) | corrected at 07:10 UTC from J's interim report. The list is now ordered by property: only N <= 3M and "N = delta where lambda >= lambda_1" need the bound of rho_bar (`checks/check_coupling.py`); all their uses in Sections 4-6 and 11-14 were searched again. J checked the new text |
| COSMETIC 1: map.md, "inputs have df != 0 on sigma" | corrected at 07:10 UTC |
| COSMETIC 2: map.md, "the statement has no meaning as it stands" | "if O-hat is not a disc" added |
| COSMETIC 3: the bound of z_bar for a disc needs the normalization z_bar = 0 on one of the sigma_i | added in the outcome paragraph, in the short version and in the map |
| COSMETIC 4: "The repairs need neither of the two" is unclear | "The repairs use neither Proposition B.6 nor Proposition B.6'" |
| Optional: a second, shorter proof of B1a, Lemma B.4 and (B2.2) with smaller constants | verified with computer algebra and added in B2 as a remark, (B2.3). The first proofs are unchanged, and nothing depends on the remark |

## Reviewer K (0 FATAL, 0 GAP, 2 MINOR, 5 COSMETIC)

K worked on the version of 07:37 UTC: README.md, all numbers, the test on random surfaces, (B2.3), the list "Used in" of B1a, and the paragraph after the outcome table. Its scripts are in `round5_K_scripts/`. The corrections were installed at 08:08 UTC (`scratch/tools/patch8.py`), the new output of `check_disc_case.py` at 08:11 UTC.

| Finding | What was done |
|---|---|
| MINOR 1: "560 random surfaces" are 560 cases on 420 surfaces | correct. Own count (`scratch/k5/count_geom.py`): 560 different structures, 420 random seeds, 402 different surfaces, because 19 seeds give the surface without handles, circles and with one component of sigma. README (table, text), carryover.md (end of the proof of Lemma B.4), `check_b2_bound.py`, the report of `check_random_surfaces.py` and status.json now say "cases" and give the number of surfaces. The disc test has the same feature: 96 cases on 77 surfaces; corrected in README and in `check_disc_case.py` (run again, same numbers) |
| MINOR 2: the list in README of sentences that need a reference to Appendix B is not complete | l. 1276, 1316, 1328, 1349, 1378 and the places in Section 12 added; the text says that places which use only a conclusion are in map.md |
| COSMETIC 1: "amplitude of f <= 1" is a factor, not a bound of abs(f), and f is not as in (2.5) | README and the header of the script describe f. The numbers (maximum of abs(f) 2.5 to 10.4 times the factor, up to 7.5, 22.8 and 209) were computed again with an own script (`scratch/k5/fmax.py`) and agree |
| COSMETIC 2: 9e-07 instead of 9.2e-07 | corrected |
| COSMETIC 3: "resolved" is not an error bound; nine circles in the column (B2.2) | both sentences added; the values of seed 306 for the orders 4 to 10 were computed again and agree |
| COSMETIC 4: normalization z_bar = 0 on one of the sigma_i missing in README | added in the first table and in the row of `check_disc_case.py`; the row also says that the structures of this test are moderate |
| COSMETIC 5: the second proof does not mention rho_bar <= rho + 4R for r >= R | one clause added in B2: rho_bar <= rho + 2.25R for r >= R by the maximum principle for rho_bar - rho in r > R (rho_bar - rho is at most 2.25R on r = R, 0 on the axis and tends to 0) |

K did not run `check_disc_case.py`, `check_b6_direct.py`, `cross_interface.py` and the full `check_interface_flux.py`. I ran them again on the same day; see log.md for the comparison with the saved outputs.
