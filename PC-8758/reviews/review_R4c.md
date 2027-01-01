> **Note added for the submission.** Report of a referee of the run: a subagent of the run (Claude Opus 5.6) that started with a fresh context. It is the same model as the solver, not an independent reviewer. The report concerns the text and data at the time it was written; later changes are in the later reports, `log.md` and `solution/solution.md`. It refers to files of the run that are not all part of these materials (for example the brief it was given). Kept as written, except for the edits listed in `EDITS.md` (the container path of the run replaced by `<run>`; bracketed markers).

# Check of the corrections after the second look (R4c)

Referee with a fresh context. Reviewed: <run>/reviews/r4c_frozen/ (version of 19:42 UTC, 2026-12-31). Work: 19:42 to 19:48 UTC. Own programs and outputs: <run>/reviews/r4c_work/ (`check.py`, `calib.py`). "sol" = solution.md, "app" = appendix.md, numbers = lines in the frozen files.

## 1. Verdict

**PASS. The claim may be set to "partial result" for d = 4 and d = 5 (d = 6: none yet), if the four text changes A1 to A4 go in with the same edit.**

- C1, C2 and C4 are corrected. C3 is corrected in the number; its condition and its source are missing (A3).
- Of O1 to O15, eleven are corrected and four partly (O2, O4, O7, O12; each needs a few words).
- The new numbers agree with their tables. The reasoning is sound, but the text on the exponent w leaves out two facts (B4).
- No new runs or fits are needed. If the suggested texts are used, no further review of these lines is needed.

## 2. What must still be changed

### Before or together with the claim

**A1. sol 23, "this rule was fixed before the runs", is wrong as it stands** (also sol 89; status.json 4: "the form fixed before the runs"). By app 123 the protocol was written at 08:59 UTC, before the data at L >= 48 (d = 5) and L >= 96 (d = 4) were looked at, but after smaller sizes had been seen. The rule was written for the primary fit, form (a) (app 132).
- sol 23: "this rule was fixed before the runs at the large sizes, for form (a)". sol 89: "fixed before the runs at the large sizes". status.json 4: "in the form fixed before the runs at large sizes".

**A2. sol 23, "This holds for all windows and forms", can be read as a statement about the limits 0.264 and 0.238.** That would be false: the tables of sections 5 and 6 contain limits up to 0.287 and 0.262.
- "alpha - 1/d stays below 2 standard errors for all windows and forms in the tables of sections 5 and 6 that contain the k^2 term; the upper limits there reach 0.287 (d = 4) and 0.262 (d = 5)."

**A3. sol 23 and README 12: the probability 0.97 to 0.99 has no condition and no source.** Neither `rulepower.py` nor `headline_pw.json` is named in solution.md, appendix.md or README.md.
- sol 23, README 12: "if the published values were exactly right, which with these data requires a slow term with b of about 0.1 (d = 4) and 0.28 (d = 5), the same rule would still say "consistent" with a probability of 0.97 to 0.99 (appendix, section 12)."
- app, after line 1259: "**Power of the decision rule** (`src/rulepower.py`, `tables/headline_pw.json`). If the published alpha is right, these data require b = 0.105 (d = 4) and 0.277 (d = 5). Form (b2) then returns 0.2517 and 0.2133 on average, with a scatter of 0.0071 and 0.0099, and the rule says "consistent" with probability 0.991 and 0.994. With bias and scatter from the synthetic data above, the probability is 0.98 to 0.99 and 0.97 to 0.98. Averaged over the prior of the slow amplitude it is 0.945 and 0.625."

**A4. sol 30, 156, 202 and README 15: the measured b depends on an assumption that is not named** (not in the second look). The skewness is calibrated with the models with evaporation. The calibration assumes that these models contain a slow term, with amplitude -0.32 (d = 3) and -0.49 (d = 4). These amplitudes come from the fits with the narrow priors (the relative strengths 0.89/1.11 and 0.96/1.04 in app 975 are exactly those of these fits), and sol 138 itself says that these priors may be too narrow for these models. With free fast terms the amplitudes are -0.59(18) and -0.85(21) at d = 3, -0.55(21) and -0.99(33) at d = 4, and sol 31 says that the slow term of these models is not established at all. The measured b scales with this amplitude.
- My estimate (Gaussian approximation, `calib.py`) with the mean amplitudes of the free fits: b from the skewness 0.17(12) at d = 3 and 0.05(14) at d = 4; alpha(4) = 0.2480(75). Without the skewness: 0.2482(89). The significance (1.4 and 0.3 standard errors) does not change, and alpha(4) moves by less than 0.001. So the claim is not affected; only the quoted errors of b and alpha(4) are too small.
- sol 30, after "skewness of block averages": "(calibrated with the models with evaporation, assuming that they contain a slow term of the size that the narrow priors of form (a) give; with free fast terms the errors of b are about 1.4 to 2 times as large)".
- sol 202, list of assumptions: add "and the slow amplitude -0.49 of the models with evaporation, which comes from the fit with narrow priors". The same clause in sol 156.
- README 15: "(b = 0.03 +- 0.10 at d = 4, calibrated with the models with evaporation; not measured at d = 5)".

**Claim lines** to change: sol 7, README 3, status.json 3, 4 and 22. Suggested for sol 7: "**Claim: partial result for d = 4 and d = 5; none yet for d = 6.** The data do not decide whether alpha(d) <= 1/d holds. The result is which correction decides the question and how large it would have to be."

### Smaller corrections (not a condition for the claim)

- **B1. app 1008:** "1.5 combined errors apart" is wrong: (1.47 - 1.08)/sqrt(0.26^2 + 0.15^2) = 1.3.
- **B2. app 795:** "1.4 to 1.6 errors above 1/5": the table (app 792, 793) gives 1.33 and 1.56. Write "1.3 to 1.6".
- **B3. app 534, 905, 1290:** "at d = 3 and 4 by about 3 standard errors" is the old summary. Write as in sol 283: "by 3 to 4 standard errors at d = 3 and by 0 to 3 at d = 4, and as strongly at d = 2, where the known alpha needs no slow term". app 1290 also names alpha(6), which does not exist yet.
- **B4. app 1282, exponent w:**
  - "at d = 3 it depends on the higher cubic terms" hides the largest deviation of the table: with these terms w = 1.15(3) is 7.5 to 8 errors below 2 - 2 alpha. Without them it is 1.5 errors low. At d = 4 the deviations are 2.6 and 1.1 errors. Say so.
  - "3 to 4 errors too low" at d = 2: the table gives 2.9 to 4.5.
  - The grid of w starts at 0.9 (`wfree.py`, line 9), only 1.5 errors below the d = 2 values of (b2). This cuts the distribution off; without the cut I estimate w = 0.95(8). alpha is hardly affected.
  - "the tied fit uses an exponent measurement that fails at d = 2" is a fair reason, but the reader must also learn that the tied fit itself gives the right alpha: 0.3873(29) at d = 2, 0.3114(37) and 0.3150(38) at d = 3. So it is not refuted by the tests of section 4.
  - The limit 0.271 does not follow from the table (0.2559 + 1.645 x 0.0088 = 0.270).
- **B5. sol 78:** "alpha does not change" -> "alpha changes by at most 0.3 of its error, but the free exponent itself comes out too low at d = 2 to 4 (section 8)". sol 271: add "(2.6 and 1.2 errors too low)".
- **B6. sol 294:** add the upper limits with the tied exponent, 0.270 (d = 4) and 0.241 (d = 5), and the values of the tied fit at d = 2 and 3.
- **B7. sol 202, app 975:** say that alpha(4) = 0.2478(66) contains the two higher cubic terms (now only in sol 154). app 975 still says "form (a)".
- **B8. For outside readers,** one sentence before item 1 of the Statement: "k = 2 pi |n|/L is the wave number of a Fourier mode of the surface. Form (a) corrects the power of the modes with k^2 and k^(2 - 2 alpha) terms only; form (b2) has in addition a slow term b k^0.5 in each model, with b limited by a prior of width 0.3 (without this prior the upper limits are 0.267 and 0.262)." At present the table uses (a) and (b2) before they are explained, and the prior on b, which matters at d = 5, is not in the Statement.
- **B9.** sol 26: give the values behind 2.4 and 2.5, which are not in the Statement: "alpha = 0.2455 +- 0.0034 and 0.2035 +- 0.0088". sol 27: "With b = 0.1 at d = 5, which the measurements at d = 3 and 4 allow, ..." (this clause was part of the suggestion in C2). sol 15, README 10: "0.197(8) (two sources)" instead of the same number twice. README 12: the rule is not defined there; add "(alpha - 1/d below 2 standard errors)".

## 3. Findings of the second look: corrected?

| finding | result | where |
|---|---|---|
| C1 | corrected | sol 26, 171, 201, 240, 281, 288; README 14; status.json 4. 2.4 and 2.5 come first, 4.2 and 3.9 only with the prior |
| C2 | corrected; new wording ambiguous (A2) | sol 23, 27, 172 |
| C3 | number corrected; condition and source missing (A3) | sol 23, README 12 |
| C4 | corrected | app 7 refers to the full list in 11.0 |
| rest of B2, B5 in the appendix | corrected | app 151, 271, 582, 1206 |
| O1 | corrected | sol 32, README 31 |
| O2 | corrected in sol 31, 283 and README 15; old summary left in the appendix (B3) | app 534, 905, 1290 |
| O3 | corrected | README 28 |
| O4 | corrected in sol 30, 154 and README 15; not in sol 202 and app 975 (B7) | |
| O5 | corrected | sol 294 |
| O6 | corrected | sol 269; agrees with tables/synth3_d5.txt |
| O7 | ranges corrected; "1.4" should be 1.3 (B2) | sol 175, app 795 |
| O8, O9, O10, O11 | corrected | sol 243; app 1062; sol 217; sol 281 and status.json 4 |
| O12 | source added (app 1010-1014, tables/n2ratio.txt); new sentence has a wrong number (B1) | app 1008 |
| O13 | corrected; values agree with headline_d3.json; grid change recorded | app 152, 756-759, 870-884 |
| O14, O15 | corrected | sol 21; README 3 |

## 4. New numbers

- **Probabilities.** From mean, scatter and error in headline_pw.json I get 0.991 and 0.994, averaged over the prior 0.945 and 0.62, as in the file. The formulas in `rulepower.py` for the bias from the prior and for the scatter are right. The means 0.2517 and 0.2133 agree with the second look (0.2517, 0.2134; own program). From the synthetic tables I get 0.98 to 0.99 (d = 4) and 0.967 to 0.976 (d = 5). So "0.97 to 0.99" is right.
- **Exponent w.** The 16 rows in app 1265-1280 are identical with tables/wfree.txt. All values in sol 271 and 294 and all shifts in app 1282 agree with them. With w free, alpha moves by at most 0.31 of its error. The likelihood in `wfree.py` for the tied fit is right. The deviation of w at d = 4 (-0.2) has the size of the one at d = 2, where it is known to be an artefact; this supports the author's choice.
- **Result tables.** All 26 rows of the main tables in sections 5 and 6 (alpha, distance, limit, distance to the published value) agree with headline_d4.json and headline_d5.json.

## 5. The Statement read as an outside reader

- Right and not too strong: "In short", the table, items 2, 3, 4, 5 (second and third point), 6 and the last two sentences. I checked every distance and ratio in them.
- To change: item 1 (A1 to A3) and item 5, first point (A4). For readability: B8 and B9.

## 6. Claim

- "Partial result" is right for d = 4 and d = 5 separately. For d = 6 "none yet" is right.
- The content is: the present data do not decide; what decides is the size of a slow isotropic correction, and the sizes that the published values need are given. The title must not suggest evidence for or against the bound.

## 7. Not checked

- No fit was repeated: the raw data are not in the frozen folder. The fits were recomputed in the second look.
- The figures (not in the folder); d = 6; the runs in progress; log.md and plan.md (the times in A1 rest on app 123); appendix sections that no finding points to.
- My numbers in A4 are estimates from the published tables, not a new analysis.
