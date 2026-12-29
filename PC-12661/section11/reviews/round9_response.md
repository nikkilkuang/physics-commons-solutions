# Response to round 9 (reviewer R)

Reviewer R (from 11:12 UTC, report finished 11:26 UTC by `date -u`; the line "Finished 11:29 UTC" in the report is wrong, as R says in the closing message) worked on one verdict only: "No constant that [A §11.6] needs to be uniform changes, and the order of the choices is not affected" (B8). No earlier reviewer had followed every constant back to the proof of its lemma. R first made a list of all constants with what their proofs use and on what they depend, without having read B8, and then compared it with B8. Report: `round9_R.md`; scripts: `round9_R_scripts/`. The deliverables were not changed while R was working.

Result: 0 FATAL, 0 GAP, 0 MINOR, 3 COSMETIC. The verdict was not refuted. No dependence in the tables of B8 is wrong, no condition of [A §6.6] or [A §11.6] is missing, and ten attempts to construct a circle in the order of the choices failed. I checked the three points against [A §§4.2, 6.6, 11.6]; all are correct.

| Finding | What was done |
|---|---|
| 1. The hypothesis 𝒜_ax ≤ 1 of Lemma 6.3 and Proposition 11.4 is not mentioned, although it can be verified only after j_a has been chosen | Paragraph added after the tables: it is not circular, because 𝒜_ax ≤ 𝗁 follows from Lemma 11.3 and the crude bound of 𝓔, which use neither result ([A §6.6] says the same for Part I) |
| 2. Row "γ_0 (Theorem 4.1, (N5))": (N5) needs only γ ≥ n | Now "(Theorem 4.1; (N1), (N2), (N4))" |
| 3. Two sentences claim completeness: the constants that no repair touches are not listed, and "A2, A3 and A4 contain no constants" is not what is needed | The untouched constants are named before the tables; the last sentence now says that B2–B4 produce no constant that 11.6 uses, except R_5 if one wants it |

The corrections follow R's proposals. No reviewer has read them in their final form.
