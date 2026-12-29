# Review round 4: what was done about each point

The report is `round4_I.md` (one reviewer with a fresh context; the whole text, the map, the short version, README and the new scripts). It refers to
the fifth draft of `section11/carryover.md` (2026-12-29 05:47 UTC); at the end the reviewer compared the text corrected at 06:53 UTC with its copies
and read `carryover.md` once more. Result: 0 FATAL, 0 GAP, 3 MINOR, 6 COSMETIC; no verdict refuted. The reviewer's own scripts are in `round4_I_scripts/`.

| Finding | What was done |
|---|---|
| M1 MINOR: B1a, "Used in", and the map name only Lemma 6.3 and (11.11) as places that use (N1)-(N4) | checked in `proof.md` (Section 5, l. 1293, 1299, 1338, 1390, (6.3)): correct. Both lists were completed at 06:53 UTC. At 07:10 UTC they were ordered by property, because only N <= 3M and "N = delta where lambda >= lambda_1" need the bound of rho_bar; (11.6), (11.10) and Proposition 11.5(b) use only (4.4) and are not uses of A1. Reviewer I checked this version too and agrees. All places use only the conclusion; no argument changes |
| M2 MINOR: the main text does not say that the question is open for solutions with other parameters | one sentence added in B3, "Complement" |
| M3 MINOR: README says that the unresolved random cases "show no violation", but in one of them the discrete rho_bar is -1.1 percent of its maximum, while rho_bar >= 0 is proved | the paragraph is rewritten: the maximum bound and the lower bound are reported separately, with the undershoots and their reason |
| C1: map.md, row A3 / Lemma 11.2, omits kappa R^2 <= 1 | added |
| C2: in check_interface_flux.py the interface is not r = R | said in B3, item 5 |
| C3: 1.187 should be 1.186 | corrected (1.19832/1.01 = 1.18646) |
| C4: the script hides negative or odd counts of zeros | the raw count is recorded; all 560 cases were computed again with the new version (finished 07:36 UTC): the count is 0 in every case |
| C5: README, names of the saved outputs; check_coupling.py is not in the table | corrected |
| C6: map.md, table 2, row 11.5, does not list the first half of A1 (through (N1)-(N4)) | added at 07:03 UTC |
