**Verdict: nothing fatal; the claim type "partial result (numerical evidence, no proof)" is right. 5 MAJOR points: statements about version 11 and about the deviations that are wrong, incomplete or too favourable; no number behind the main result has to change. 9 MINOR points. Every recomputed number agrees with the text except where noted.** (Frozen copy `frozen_M3h`, 1 January 2027, 06:20–06:27 UTC)

## FATAL

None.

## MAJOR

**M1. "All fits at ξ ≤ 0.6 were repeated" is not true.**
Places: README, bullet "An error found in the last hours": "All fits at ξ ≤ 0.6 were repeated; at level 3 x_t/4x_p changed by at most 1.1·10⁻⁵"; solution.md Section 9, item 12: "The fits at ξ ≤ 0.6 were all repeated; nothing else was changed"; status.json: "all fits at xi<=.6 were repeated".
Contradicted by history.md, item 29: "the scan of r₆ in Section 5.3 and the low-parameter fits (level 2) at ξ ≤ 0.1 were made with the first form of the correction …, and the cross-check of the latter with level 3 at ξ ≤ 0.1 is that of version 10".
Checked in the data: the reference χ² in `check_cross.json` at ξ = 0.001, 0.005, 0.02, 0.05, 0.1 is 7.51, 7.17, 11.63, 11.54, 6.06, equal to the *old* values in `pole12.json` (new: 7.34, 6.80, 12.77, 9.16, 4.58). The cross-check table of Section 5.2 prints these version-10 numbers above version-11 numbers (ξ ≥ 0.15) without a note. The level-2 columns of Section 1 at the five fugacities ξ ≤ 0.1, and "0.04–0.1 % (level 2)" in the README, come from a superseded form of the term, also without a note.
Proposed (README, and the same in Section 9 and status.json): "All reference fits (level 3) at ξ ≤ 0.6 were repeated with the final form of the term; x_t/4x_p changed by at most 1.1·10⁻⁵. The level-2 fits at ξ ≤ 0.1 were made with its first form, and a cross-check of them (Section 5.2) is still that of version 10; at these ξ the forms hardly differ." Footnotes at the rows ξ ≤ 0.1 of the level-2 table in Section 1 and of the cross-check table in Section 5.2.

**M2. "This does not depend on the assumed size of the omitted terms" is documented only for ξ ≤ 0.3; the larger numbers elsewhere are not given, and one sentence is wrong.**
Places: README, Level 3: "This does not depend on the assumed size of the omitted terms: with the narrowest prior widths tested, which the Bayesian evidence of the data prefers, the sum for the 32 constraints at ξ ≤ 0.3 is 16 instead of 5"; Section 1: "With the narrowest choice the largest rises are 4.3 and 4.3 at ξ = 0.15 and 0.005".
Recomputed (`check_chiat.json`, prior choice "s.1 kG1"): over all 20 fugacities the sum is 44 for 80 constraints (reference 11), and the largest rises are 5.6 (ξ = 3.5), 4.8 (ξ = 0.8) and 4.7 (ξ = 3.4); 4.3 and 4.3 are the largest only within ξ ≤ 0.3 (if that is meant, the sentence does not say it). The evidence prefers these priors at each of the 20 fugacities (`check_evidence.json`: ln E higher by 6.9–25.5), so the other 12 cannot be left out on that ground. Moreover (`pole12.json`, "narrow"), x_t/4x_p − 1 at ξ = 0.15 is then −1.52(0.75)·10⁻⁵, 2.0 posterior errors. "The largest deviation is 1.1 posterior errors" holds for the reference priors only.
Not a significant violation, but it has to be said.
Proposed (README): "With the narrowest prior widths tested, which the evidence prefers, the sum is 44 for the 80 constraints (16 for the 32 at ξ ≤ 0.3), at most 5.6 at one fugacity (ξ = 3.5), and x_t/4x_p at ξ = 0.15 is 2.0 posterior errors below 1. This is more than with the reference priors, but not significant." Section 1: "the largest rises are 5.6, 4.8 and 4.7 at ξ = 3.5, 0.8 and 3.4 (within ξ ≤ 0.3: 4.3 at ξ = 0.15 and 0.005)", with the sum for all 80 constraints.

**M3. The comparison of version 10 with version 11 tells what improved, not what did not.**
Places: README bullet "An error found …"; Section 1, "An error of the theory that these fits revealed"; Section 9, item 12 ("the improvement is much larger than what the relations need").
Not said (`pole12.json`, `minfree_v10.json`, `check_minfree.json`):
(a) ξ = 0.15: the rise with the narrowest priors stays 4.3 (visible in the table, no comment), and x_t/4x_p − 1 moves from +0.27(1.08) to −0.88(1.09)·10⁻⁵ with the reference priors and from −0.10(0.75) to −1.52(0.75)·10⁻⁵ with the narrowest, i.e. from 0.1 to 2.0 posterior errors;
(b) ξ = 0.6, level 2: the deviations grow in units of the scatter error, x_t/4x_p from +3.2 to +5.3 and 4x_p·x_plaq from +2.7 to +5.0. The text gives "changes from 1.000054(27) to 1.00011(6)" without saying that this is twice as far from 1, and does not mention 4x_p·x_plaq (1.00005(6) → 1.00010(5));
(c) the table starts at ξ = 0.05. ξ = 0.001, 0.005, 0.02 were refitted as well; there ln E of the free fit is lower with the new term by 0.1, 0.5, 0.7, and χ² at ξ = 0.02 rises from 11.6 to 12.8 (two minima). The omission is not mentioned.
Proposed, after the table: "Not everything improves. At ξ = 0.15 the rise with the narrowest priors stays 4.3, and x_t/4x_p is then 2.0 posterior errors below 1 (0.1 in version 10). At ξ = 0.6 the level-2 values of x_t/4x_p and 4x_p·x_plaq are farther from 1 than before, 5 scatter errors instead of 3. At ξ ≤ 0.02 (not in the table, see `pole12.txt`) the data do not distinguish the two forms: ln E is lower by 0.1–0.7 with the new one."

**M4. README, Level 2: the deviations in units of the scatter are given for c only, not for relation (B).**
Place: "c is above 1 by 0.0005–0.012 at ξ ≥ 1.8; this is less than the quoted error …, but 10–16 times the error that follows from the scatter of the residuals alone."
Section 5.2 (iii) gives in the same units x_t/4x_p: −5.6 (ξ = 0.3) and +5.3 (ξ = 0.6), and 4x_p·x_plaq: +3.2 to +5.1 at eight fugacities (recomputed, confirmed). A reader of the README learns only about c.
Proposed addition: "In the same units x_t/4x_p deviates by −5.6 at ξ = 0.3 and +5.3 at ξ = 0.6, and 4x_p·x_plaq by +3 to +5 at eight fugacities ξ ≤ 0.8; the quoted errors cover this only through the spread between the versions of the fit (Section 5.2)."

**M5. "Their findings are corrected" is not true for review M3g.**
Places: README, first paragraph: "`review_M3g.md` (the corrected term of version 11: confirmed, with two corrections). Their findings are corrected"; status.json: "All findings of these reviews were accepted and are corrected".
Section 4.3: "Three small defects found in the same review were not corrected" (interpolation of S¹² of x_plaq, wrong by 0.03 at ξ = 0.4; a coefficient interpolated across its pole at x_p = 1/3; the pole of γ³g at x_p = 1/5). History item 29 says the same.
Proposed: "The major findings are corrected; three small defects named in review_M3g.md were left as they are (Section 4.3: as far as tested they change the two ratios by less than 10⁻⁶ and χ² at ξ ≈ 1–1.8 by at most 1.4)." Same in status.json.

## MINOR

1. README, Level 2: "the following values deviate by two errors or more: 1.010(5) at ξ = 2.6, 2.0 errors". Recomputed: 1.96, and 1.95 at ξ = 3.0. None reaches two; the table of Section 1 has "more than two: 0". Proposed: "no value deviates by more than two errors; the largest are 1.010(5) at ξ = 2.6 and 1.019(10) at ξ = 3.0, 1.96 and 1.95 errors (not assumed equal)".
2. README, Level 1: "by 0.6 to 0.9 without" suggests that the deviation is due to the assumption of equal dimensions. The ratio of the pair means, which does not need it either, is below 1 by 2.2, 2.4, 2.7, 1.8 errors at ξ = 0.15, 0.2, 0.3, 0.4 (`check_light.json`, 0.9945(25) … in Section 1). Add: "(ratio of the pair means: 1.8 to 2.7)". At level 2 the same ratio is below 1 at all four, by 1.4, 1.8, 1.7, 0.8 errors; also not mentioned.
3. Section 1, table of versions, last columns: "it should be zero if nothing is missing in this term", while δ = −0.4(0.2) at ξ = 0.3 reads as two errors, without comment. Unrounded: −0.39(0.23), 1.7 errors; +0.54(0.37), 1.5 errors at ξ = 0.15. Give two digits and add: "the largest values now are 1.7 (ξ = 0.3) and 1.5 errors (ξ = 0.15)".
4. README and Section 1, close-packed end: "0.04–0.1 % (level 2)". The table of Section 1 has 0.9987(15) and 0.9988(14) at ξ = 0.001 and 0.005. Recomputed 0.145 % and 0.142 %. Write "0.04–0.15 %".
5. README, Level 3: "the largest deviation is 0.7 quoted errors" holds with equal dimensions only. Without them it is 1.0 (x̃_t/4x_p, ξ = 3.5; table of deviations in Section 1), in posterior errors 1.2 (4x_p·x_plaq, ξ = 0.02). Add "(equal dimensions; 1.0 without)". Same for "Largest deviation left at the most precise level" in status.json.
6. Section 9, item 3, list of corrected errors "(`history.md`, items 1, 4, 7, 11, 12, 15, 16, 20)": items 26 (missing r₆, rounded r₄), 27 (pole term at w = 1) and 29 (g₁₂²) are missing, the most consequential ones at the end.
7. History item 29: "with two exceptions" is followed by three (r₆ scan; level 2 at ξ ≤ 0.1; cross-check at ξ ≤ 0.1). Write "three".
8. ξ = 0.6: README "only in part", Section 1 "it had been left out, although the flow contains its own part there, too", Section 9 "where the term had been left out". Use one wording, e.g. "the coefficient was left out, only the part returned by the flow was present".
9. Section 1: "The correction …; nothing in it was adjusted". Section 1 says that the first form was wrong at ξ = 0.4, but not that it had failed the δ test of this very table there (+1.5(0.5); history item 29 (f)) before the form was changed. Add: "the first form had given δ = +1.5(0.5) at ξ = 0.4".

## Recomputed from the stored fits (text → recomputed)

Own script; total error = posterior ⊕ largest shift of the variations, rules as in `table7.py`.

| quantity | text | recomputed |
|---|---|---|
| x_t/4x_p, ξ = 0.001; 0.005 | 0.99996(10); 0.99993(9) | 0.999957(104); 0.999934(88) |
| ξ = 0.1; 0.4; 1 | 0.99999(7); 0.999999(15); 0.999998(21) | 0.999986(71); 0.9999992(154); 0.9999979(208) |
| ξ = 3; 3.4 | 0.9998(13); 0.9998(20) | 0.99984(129); 0.99981(203) |
| not assumed equal, ξ = 1; 3.4 | 0.99999(7); 0.996(6) | 0.999987(73); 0.99636(564) |
| pair means, ξ = 0.4; 3.4 | 0.999997(15); 0.9999(21) | 0.9999969(151); 0.99992(207) |
| largest deviation, quoted errors: (B); other relations | 0.7 (ξ = 0.005); 0.7 | 0.75; 0.70 (x_σ, ξ = 3.4) |
| same in posterior errors; number above 1 | 1.1; 1 of 80 | 1.13; 1 of 80 |
| largest at level 3 with free partners | +1.0 (x̃_t, ξ = 3.5) | +0.96 |
| rise of χ²: sum; ξ ≤ 0.3; maximum | 11; 5; 1.8 (ξ = 0.005) | 11.08; 5.07; 1.75 |
| rise with ℓ ≥ 14; ℓ ≥ 17 | 17; 9 | 16.98; 9.14 |
| ξ ≤ 0.3: s = 1; l₀ × 1.25; k_G = 4; g⁷–g¹⁰; s = 0.1; narrowest | 3; 3; 4; 3; 11; 16 | 3.34; 3.04; 3.78; 3.10; 11.07; 16.47 |
| narrowest, all ξ: sum; maximum | not given; "4.3" | **44.4; 5.6 (ξ = 3.5)** |
| table of versions, χ² free/imposed at ξ = 0.05–0.6, rises, x_t/4x_p, 4x_p·x_plaq, δ (7 rows, 70 entries) | as printed | all equal |
| 4x_p·x_plaq at ξ = 0.2, version 10; now | 3.0 errors; 0.3(0.7)·10⁻⁵ | 2.97; 0.29(0.71) |
| largest change of x_t/4x_p, all ten ξ ≤ 0.6 | 1.1·10⁻⁵ | 1.15·10⁻⁵ (ξ = 0.15) |
| prediction rms, ξ = 0.15, 0.2, 0.3, 0.4 | 0.45, 0.75, 0.86, 0.85 → 0.30, 0.17, 0.26, 0.38 | 0.454, 0.746, 0.857, 0.848 → 0.297, 0.168, 0.260, 0.377 |
| level 2, change of the scatter, ξ = 0.15; 0.2; 0.6 | −7–23 %; −13–32 %; −12–20 %, +7–48 % | −7.2…−23.3; −13.2…−31.7; −11.7…−20.2, +7.3…+48.0 |
| level 2, x_t/4x_p at ξ = 0.6, version 10; now | 1.000054(27); 1.00011(6) | 1.000054(27); 1.000108(63) |
| level 2, ξ = 2.6, not assumed equal | 1.010(5), 2.0 errors | 1.0101(52), **1.96** |
| level 2, c − 1 at ξ ≥ 1.8, scatter errors; c = 1.01 imposed, ξ ≥ 3 | 10–16; 2.4–3.5 times smaller | 10.4–16.4; 2.4–3.5 |
| level 1, ξ = 0.15–0.4: equal; not equal | 1.6–2.8; 0.6–0.9 | 1.63–2.81; 0.55–0.95 |
| former width of the g⁶ prior: change of the rise | < 1 | at most 0.49 (ξ = 0.15) |
| numbers fitted; largest misfit; largest amplitude; g₁₂ at ξ ≥ 0.8 | 1475; ξ = 3.5; 1.7 (ξ = 0.8); 1.2 errors | 1475; ξ = 3.5; 1.65; 1.21 |
| without a fit: N⁻²; free power; slow term | 0.9999–1.0002; 1.0000–1.0004; 2·10⁻³ (4·10⁻⁴) | 0.99987–1.00020; 1.00003–1.00035; 1.8·10⁻³ (3.8·10⁻⁴) |
| single level at N = 21; calculated R(21) | 1.008, 1.081; 3.3·10⁻⁴ | 1.0078, 1.0808; 3.33·10⁻⁴ |
| ξ = 0: x_σ; 4x_p·x_plaq; c | 0.12503(12); 1.0003(8); 1.0001(6) | 0.12503(11.9); 1.0003(8.1); 1.0001(6.4) |
| ξ = 4.0: χ²; with the wider prior; x_p at ξ = 4, 6, 8 | 70/49; 6, 9; 0.116, 0.082, 0.061 | 69.9/49; 6.2, 8.9; 0.116, 0.082, 0.061 |
| blind-spot table (8 rows, ℓ^−0.3), list of fits without a result | as printed | all entries equal; 14.3 confirmed |

## Not checked

- No fit was repeated; everything is a re-evaluation of stored results. Whether the stored level-2 fits at ξ ≤ 0.1 used the first form of the term is taken from history item 29; only the version of the cross-check table was verified in the data.
- The derivation and the code of the g₁₂² term, the perturbative coefficients, the spectra.
- Section 8 and T14 (arXiv:2401.14830), the predictions, the XXZ chain, the levels of dimension 5/8, T_c and x_p tables, budget of ξ* and T* (only the central values 3.4836, 0.31373 were read), flow beyond ℓ = 31 (14 %, 1 %, 0.7 %), literature statements.
- Sections 2–8 were read only where a statement of README, Section 1 or 9 leads there (4.3, 5.1–5.3, 6.5 in part).
- Outside the frozen copy I read the task file, a search of `task.md`, and the first part of `reviews/review_M3g.md` (the README refers to it).
