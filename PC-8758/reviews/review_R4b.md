> **Note added for the submission.** Report of a referee of the run: a subagent of the run (Claude Opus 5.6) that started with a fresh context. It is the same model as the solver, not an independent reviewer. The report concerns the text and data at the time it was written; later changes are in the later reports, `log.md` and `solution/solution.md`. It refers to files of the run that are not all part of these materials (for example the brief it was given). Kept as written, except for the edits listed in `EDITS.md` (the container path of the run replaced by `<run>`; bracketed markers).

# Second look after the fourth review (R4b)

Referee with a fresh context. Reviewed: <run>/reviews/r4b_frozen/ (version of 19:24 UTC, 2026-12-31). Work: 19:25 to 19:38 UTC. Own programs and outputs: <run>/reviews/r4b_work/. "sol" = solution.md, "app" = appendix.md, numbers = lines in the frozen files.

## 1. Verdict

**PASS WITH CORRECTIONS. "Partial result" may not be claimed with the frozen wording. It may be claimed for d = 4 and d = 5 as soon as C1 to C4 are corrected.** These are text changes of a few lines each. No new runs and no new fits are needed. A comparison of the changed lines is enough as the next check.

- B1 and B3 are corrected everywhere. B2, B4 and B5 are corrected in the main text; single sentences in the appendix still carry the old claims (table in section 3).
- All new numbers that I recomputed with my own fit program are right.
- Three sentences about the main result are still too strong or wrong (C1, C2, C3), and one false statement of B4 is left in the appendix (C4).

## 2. Blocking findings

**C1. "Excluded by 4.2 and 3.9 combined errors" needs a second assumption that is not named** (sol 21; also sol 160, 190, 269; README 14; status.json 4).
- sol 21 says: "If they contain none [no slower correction], form (a) is right and the published excesses are excluded by 4.2 and 3.9 combined errors." This does not follow. Form (a) also limits the amplitude of the k^(2 - 2 alpha) term by a prior of width 0.1.
- Without a slower correction, but with this amplitude free, the distances are **2.4 (d = 4) and 2.5 (d = 5) errors**: the author's own rows sol 186 and 226, and my code gives 2.4 and 2.5. That is not an exclusion.
- At d = 5 the data do not support the narrow prior: the free amplitudes are -0.01(23) and +0.17(24) (my fit).
- The prior is described (sol 76, app 134 and 1261), but neither the Statement nor the list of assumptions (sol 273-277) says that the exclusion depends on it.
- Suggested: "If they contain none, and if the amplitude of the k^(2 - 2 alpha) term is limited by the prior of width 0.1 of form (a), the published values are 4.2 and 3.9 combined errors too high. With this amplitude free the distances are 2.4 and 2.5 errors." Change README 14, status.json 4 and sol 269 in the same way.
- R4 proposed a similar sentence and overlooked this point.

**C2. "'Consistent' holds for every window and for every form of the corrections that contains the k^2 term" is contradicted by the paper itself** (sol 19).
- sol 161: with a slow term b = 0.1, "which the measurements at d = 3 and 4 allow", alpha(5) = 0.2120 +- 0.0041, 2.9 errors above 1/5. My code: 0.2122(41), 3.0 errors. This form contains the k^2 term, and by the decision rule (below 2 errors) it is not "consistent".
- The sentence is true for the rows of the tables in sections 5 and 6, where slow amplitudes are free or limited by a prior centred at zero.
- Suggested: "It holds for all windows and forms in the tables of sections 5 and 6 that contain the k^2 term. With a slow term of fixed amplitude b = 0.1, which the measurements at d = 3 and 4 allow, alpha(5) would be 2.9 errors above 1/5."

**C3. The probabilities 0.94 and 0.62 are calculated correctly but do not mean what the sentence says; the rule has much less power** (sol 19, README 12).
- They are Phi((1/d + 2 err - alpha_pub)/err) = 0.945 and 0.625. This takes the full quoted error, which is mostly the prior on the slow term, as scatter around the true value. It is an average over all slow amplitudes of the prior, of both signs.
- "If the published values were exactly right", these data fix the slow amplitude: b = 0.105 and 0.277 (sol 153, 154). With that amplitude (b2) returns a value that is too low, with a smaller scatter. My calculation (linear response of the fit, `t2.py`): mean 0.2517 at d = 4 and 0.2134 at d = 5, **P("consistent") = 0.99 and 0.99**. With bias and scatter from the author's own synthetic tables (app 1230-1246): 0.99 and 0.97.
- So the chance that the rule would have noticed the published value is 1 to 3 %, not 6 % and 38 %. The low power is part of the planned claim, so the number must be right.
- Suggested: "If the published values were exactly right, which with these data requires b of about 0.1 (d = 4) and 0.28 (d = 5), the same rule would say 'consistent' with probability 0.97 to 0.99 in both dimensions (0.94 and 0.62 if averaged over the prior of the slow amplitude)."
- The numbers come from a proposal of R4. The error makes the test look stronger than it is.

**C4. Rest of B4: false statement in section 1 of the appendix** (app 7-15).
- "The published values that lie above 1/d are", followed by a table with three values, then "A fourth value is relevant for d = 5" (0.205). Missing are 0.255(3), 0.251(5), 0.264(9) at d = 4, 0.225(8), 0.206(8) at d = 5 and the second 0.197(8) at d = 6. This contradicts sol 9-13, sol 38 and app 11.0.
- Suggested: "The question names three published values above 1/d; the full list is in section 11.0."

## 3. B1 to B5: corrected everywhere?

| finding | main text, README, status, figures | what is left |
|---|---|---|
| B1 | yes. 0.2511(62) appears only as history (sol 263, README 32, app 973); item 3 ("powers alone") is deleted; correlation and prior effect are stated | nothing |
| B2 | yes: heading, fits with free fast terms, logarithm, failure of (b2) are in sol 107-132 | app 151: "after a slow term had been found in models with weak evaporation". app 580, heading: "what a slow term looks like when it is there". The failure of (b2) is not in the Statement (O1) |
| B3 | yes (sol 206). Sizes, 37.7/16, 0.2548(36), 0.2576(71), 0.2501(27), 0.2475(50) agree with tables/d4_pubjoint.txt and headline_d4w.json | wording, see O10 |
| B4 | yes. The row "from growth exponents" agrees with Table 1 of the posing paper; fig_alpha.png has it | app 7-15 (C4) |
| B5 | yes, except for the number in C3. "Do not survive" and "their errors are too small" are gone; sol 243 is right | app 1195: "Depending on the form, alpha lies between 0.02 and 0.5" still includes the fits with chi^2 = 20.5/1 and 20.6/2. app 270: "all forms that fit the data ... lie between 0.243 and 0.251, below the published 0.2537(8)" leaves out the errors of up to 0.008 |

## 4. New numbers (own calculation unless "read")

Own program: marginal covariance instead of mixed-model equations, own jackknife errors, own correlation classes.

| quantity | author | referee |
|---|---|---|
| alpha(4): (a); (a) free amplitude; (b2) | 0.2441(21); 0.2455(34); 0.2488(92) | 0.2441(21); 0.2455(34); 0.2489(92) |
| alpha(5): the same | 0.2006(40); 0.2035(88); 0.2064(191) | 0.2008(40); 0.2039(88); 0.2068(190) |
| alpha(3): (a); (b2) | 0.3052(9); 0.3096(39) | 0.3052(9); 0.3096(39) |
| d = 4, b from the skewness; with the powers | +0.033(104); +0.048(69) | +0.032(105); +0.048(69) |
| **alpha(4) with measured slow term** | 0.2478(66) | **0.2477(66)** |
| gain in -2 ln L, d = 3; d = 4 (1/32); d = 4 (1/64); d = 5; d = 2 | 10.1, 16.4; 6.6, 9.2; 0.0, 5.2; 0.3, 1.4; 7.5, 14.2 | 10.1, 16.4; 6.6, 9.3; 0.0, 5.2; 0.3, 1.5; 7.6, 14.1 |
| the same with k^3 and k^(4 - 4 alpha), and with ln k | tables/slowev.txt | equal within 0.2 |
| exponents with evaporation, 15 values | tables/evtab.txt | equal within 0.0004 |
| single powers, d = 4 and 5, all windows | tables/onepw.txt | equal within 0.0007; chi^2 differences within 0.5 |
| response ratio in the skewness, d = 4 (sol 145) | 1.5(3) | 1.47(26) |

- *Control of the skewness step.* If the free skewness amplitudes are integrated out instead of maximised, the data give b = +0.175(64). In synthetic data with b = 0 this version is wrong by +0.13. The author's version has a mean of -0.03 there and covers the truth in 78 % / 99 % of the sets within 1 / 2 errors. So the author's choice is right and 0.2478(66) stands.
- Compared by program, not recomputed: all rows of stepR, slowev, slowev_short, evtab, onepw, bslope, d4_pubjoint and collapse in the texts are identical with the files in tables/; the result tables of sections 5 and 6 agree with the json files. Of bslope.txt I recomputed the values at b = 0, 0.1 and at the needed b for d = 4 and 5: 0.2534(22) and 0.2539(22), 0.2122(41) and 0.2322(43), right.
- Checked by hand: distances and limits in sol 19-21, 38, 161, 189, 229 (right).

## 5. Other findings (not blocking)

- **O1. The Statement does not say that (b2) fails for models of the same class** (sol 22-23). It is in sol 107, README 31 and status.json 26. For p- = 1/32 at d = 4, (b2) gives 0.325(18) with a good chi^2 (100/92), 4 of its errors above 1/4. This is the clearest warning that the quoted error of (b2) may be too small. R4 asked for it in B2, item 4. Add one sentence to the Statement.
- **O2. The summary of the evidence is too favourable** (sol 23, 271; README 15). It leaves out: p- = 1/64 at d = 4 gives 0.0 and 2.3 errors; with more fast terms d = 4 has 1.4 and 2.4; and d = 2, where the known alpha needs no slow term, shows the same gain as d = 3 (2.7 and 3.8). The last point is in sol 128 and belongs in the Statement.
- **O3. README 28:** "assumptions within limits set by tests" is too strong. sol 276 says that the prior width is a choice; at d = 5 nothing was measured; no test limits the exponent.
- **O4. alpha(4) = 0.2478(66)** (sol 23, README 15) holds for a slow exponent fixed at 0.5. Say so there: with 0.2 the error is 0.017. The number also contains the two higher cubic terms, which sol 191 does not say; app 971 says "form (a)". Without them I get 0.2487(71). The point in fig_bslope.png lies at 0.2485 for this reason.
- **O5. sol 282:** "shifts alpha by about 0.2 to 0.3 of the quoted error" is too small. With w tied to alpha I get for (b2) at d = 4 0.2562(86), a shift of +0.8 errors (limit 0.270); with the two higher cubic terms 0.2501(79), +0.3 errors. At d = 5: 0.2116(185), +0.25 errors (limit 0.242). R4's own pair, 0.2478 to 0.2516, is 0.4 errors. The conclusion does not change. Form (a) moves by at most 0.23 errors.
- **O6. sol 258:** "62 to 85 % within 1 error" leaves out the row "k^0.5, +0.3 in both" at d = 5: 54 %, with (b2) too low by 0.019 (app 1236). This is the case that 0.232(7) needs.
- **O7. sol 164 and app 791** do not agree with their own table (app 784-789). alpha(5) is 0.210 to 0.212 (text: 0.211 to 0.212) with d = 3 as reference and 0.201 to 0.203 (text: 0.202 to 0.204) with d = 2. "1.4 to 2.6 errors above 1/5" does not follow from the table either (I get 1.3 to 1.6).
- **O8. sol 232:** "The excess belongs to this window" is wrong. For k <= 1.0 it is larger: 9.9 and 3.4 errors, with a worse chi^2. Write "appears only for k <= 0.8 and larger windows".
- **O9. app 1051:** "improves the fits very much, except at d = 2" is wrong. With the narrow priors the gains at d = 2 are 15.3 and 20.7, as large as at d = 5 (18.7, 13.7) and at d = 4 with p- = 1/64 (20.8, 25.2).
- **O10. sol 206:** "So a missing constant does not explain the excess" is stronger than app 1128 ("do not show that a missing constant causes the excess"). Use the wording of the appendix.
- **O11. "Equally"** (status.json 4, sol 269): values at the 95 % limit are 1.6 errors away. Write "also".
- **O12.** sol 145: 1.5(3) and 1.1(2) at d = 4 have no source in the appendix or in tables/.
- **O13.** app 754-757 and 864-880 come from the old grid of the random mode width (chi^2 = 1693, alpha 0.3051 and 0.3095). headline_d3.json has 1497, and sol 89 has the new values 0.3052 and 0.3096. The extension of the grid to 0.10 and 0.14 is not recorded in app 126.
- **O14.** fig_alpha.png does not show 0.206(8) at d = 5 and the etching values 0.205(3) and 0.154(2). Say so in the caption.
- **O15.** README 3: "passed the numbers with corrections" should mention the five blocking findings, as status.json does.

## 6. Claim type

- **"Partial result" is the right type after C1 to C4**, for d = 4 and d = 5 separately. It is not a "negative result": nothing is proved and there is no counterexample. For d = 6 "none yet" is right.
- Its content is: the present data, new and published, do not decide the question; the published errors hold only within their assumed forms (shown for d = 4 only); the deciding quantity is the amplitude b of a slow isotropic correction, and the values of b that the published exponents need are given. It is not evidence for the bound, and the title of the claim must not suggest that.
- **Do not write "on larger lattices" for d = 4.** The wording in the brief says so, but the sizes here are L <= 96, and the published analysis has L = 128 (and three samples at 256). It is true only for d = 5 (64 against 32). The frozen texts give the sizes correctly.
- The limits 0.264 and 0.238 must be called limits within form (b2), which was chosen after the data were seen (sol 22 says this).

## 7. Not checked

- d = 6, the runs in progress, and all simulation programs.
- The other rows of tables/stepR.txt, and the skewness step at d = 2 and 3.
- The width fits (compared with the tables only), the synthetic tables of the author, the polymer runs, the forecast for L = 128 and 192, sections 9a and 9c to 9g.
- The original papers behind the published values. I compared only with Table 1 of arXiv:2611.26166; 0.255(3), 0.206(8), 0.205(15), 0.245(1) and 0.198(16) are not in that table.
- The correlations of -0.1 to -0.45 between skewness and powers that R4 found.
- Anything the author changed after 19:24. Files outside the frozen folder changed while I worked (README.md, status.json, log.md, plan.md, programs in src/); I did not read them.
