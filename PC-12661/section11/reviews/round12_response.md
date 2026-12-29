# Response to round 12 (reviewer W)

W checked only the passages that were edited after round 11: Remark (2) in B1a, "Used in" of B2, B4 and B5, the changes in B8, and the
changed rows of map.md. Result: 0 FATAL, 0 GAP, 4 MINOR, 4 COSMETIC; no verdict refuted. As far as known, W ran on the author's model.
I checked every finding against `prior/package/proof.md`; all eight are right, and all are corrected (scratch/tools/patch30.py).

| Finding | Check | Change |
|---|---|---|
| M1: (2.9) is not used in 11.5 | l. 1307: Proposition 11.4 assumes E <= C' Lambda; l. 1338 uses this. The hypothesis is verified in 11.6, l. 1388, with an absorption that needs E < infinity | B2 "Used in"; B8 "The boundary term"; map.md, row (2.9) and Table 2, row 11.5 |
| M2: U -> 0 at infinity (l. 1312, 1481) is missing in B2 | right; map.md had it, B2 not. The argument (rho_bar = rho h, h - 1 = O(r^-2)) is in B2 | B2 "Used in"; Table 2, rows 11.5 and 12.4 |
| M3: apparent circle between Lemma 11.1(iii) at a pole and Lemma B.7 | no circle: the smoothness part of the proof of Lemma B.7 does not use Lemma 11.1(iii); only the step h_1 != 0 does | map.md, row l. 1269; B4 "Used in" now lists the place and says this |
| M4: Table 2, row 11.2, lacks A4(i) | right (l. 1276, "(2.7) holds unchanged") | row 11.2 |
| C1: "m = m'" is not said; connectedness of O is enough | right: the extended test function has zero gradient on all of O | B1a, Remark (2); the reference to B6 is no longer needed |
| C2: "first step of A5" is called Step 0; flux of rho_bar through sigma in l. 1301 not listed | right; that the flux is zero is shown in B1b | B5 "Used in"; map.md |
| C3: the tube condition for j_a is not new | right: l. 798 | B8, last paragraph |
| C4: row 11.6 of Table 2 | right: l. 1386 and 1388 use Lemma 11.1(iv), (11.2), (11.4) | "11.1-11.5" |

W's numerical example for the limit of the cut-off function in (11.13) is in `round12_W_scripts/cutoff.py`.
These corrections change lists and wording, no verdict and no argument. They were not reviewed again.
