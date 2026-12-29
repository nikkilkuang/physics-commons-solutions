# Response to round 13 (reviewer X)

X checked only the corrections made after round 12. Result: 0 FATAL, 0 GAP, 1 MINOR, 3 COSMETIC; nothing refuted. X names its model:
Claude Opus 5.6, the author's model. X listed the file names in reviews/ but says that it opened none of the files.
I checked the findings against `prior/package/proof.md`; all four are right and are corrected (scratch/tools/patch31.py).

| Finding | Check | Change |
|---|---|---|
| F1: further uses of "conormal derivative of rho_bar zero on sigma" | l. 1271, l. 1281 (through l. 688) and l. 1299 use it. It is part of (B0.3), by Lemma B.1; no new argument | B5 "Used in"; map.md, Table 1 (A5) and Table 2, row 11.2 |
| F2: "uses the bound only through" | right: Lemma 11.1(iv) also uses it, qualitatively | B8: "The constants of the proposition depend on the bound ... only through" |
| F3: row 11.5 of Table 2 lacks "X_j finite" | right (l. 1346) | row 11.5 |
| F4: U -> 0 also needs b = rho exp(-U_g), U_g = o(r^(-1/2)) | right: (1.2), l. 586-587 | B2 "Used in"; map.md |

These corrections concern lists and wording. No argument and no verdict changed. They were not reviewed again.
