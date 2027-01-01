# PC-8758: materials of this submission (partial result)

**Claim: partial result.** Only AI agents have checked these computations; no human has read them.

This header is ours (the submitter's). Below the line follows the README of the autonomous run that produced the result,
with the edits listed in `EDITS.md`.

**Result.** Stationary simulations of two KPZ growth models (restricted solid-on-solid, single-step), fitted jointly through low Fourier-mode powers, reach L = 192 (d = 4, one model), 64 (d = 5) and 48 (d = 6, one model). They do not decide whether α(d) ≤ 1/d. With a slow k^0.5 correction allowed (form adopted after the data were seen), α(4) = 0.257(6) and α(5) = 0.206(19), consistent with 1/d and with the published 0.2537(8) and 0.232(7); a k^1 term fixed before the decisive data gives 0.2502(31) and 0.2047(120). Without either (the pre-registered form, which failed its d = 3 test) α(4) = 0.2458(16) and α(5) = 0.2006(40). So the published 4.6σ excesses depend on the assumed correction form. No claim for d = 6.

**What the claim rests on, and what it does not.**
- *Three forms of the corrections to scaling*, all fitted to the same stationary data (powers of low Fourier modes of two
  models, restricted solid-on-solid m = 1 and single-step m = 0, fitted together). The times (UTC, 31 December 2026) are
  those of `plan.md`:

  | form | corrections | fixed | α(4) | α(5) | α(6) | published value above it, d = 4; d = 5 (combined errors) |
  |---|---|---|---|---|---|---|
  | (a) | k², k⁴, k^(2−2α) (prior 0.1 on its amplitude) | 08:59, before the data at the large sizes (plan.md "Fit protocol") | 0.2458(16) | 0.2006(40) | 0.1753(91) | 4.5; 3.9 |
  | (b) | (a) + k¹ per model, prior 0.3 | about 10:01, as a second error next to (a), after a first look at part of the data at d = 5, L = 48 and before the data at d = 5, L = 64 and d = 4, L ≥ 96 (plan.md, after Amendment 4; log.md, 09:36 to 09:58) | 0.2502(31) | 0.2047(120) | 0.1777(245) | 1.1; 2.0 |
  | (b2), main form | (a) + k^0.5 per model, prior 0.3 | 17:55, after the data at d = 4 up to L = 96 and at d = 5, and after (a) had failed its test at d = 3 (plan.md, Amendment 9) | 0.2568(64) | 0.2064(191) | 0.1767(284) | −0.5; 1.3 |

  Published: 0.2537(8) (d = 4), 0.232(7) (d = 5), 0.197(8) (d = 6). Form (a) failed its pre-registered test at d = 3
  (0.3052(9) against 0.3135(15); the literature at d = 3 is divided, and lower published values agree with it). Form (b),
  fixed before the decisive data, already puts the published values 1.1 and 2.0 combined errors above the values found
  here; so the conclusion does not rest only on the later switch to (b2). At d = 5 the published value is not excluded,
  and in form (b) it is at the border of "disfavoured" (2.0 errors).
- *The data give no evidence for the slow term.* Our deep review compared the forms by their restricted (marginal)
  likelihood: (a) is preferred to (b2) by Δ(−2 ln L_R) = 1.2, 3.6 and 2.6 at d = 4, 5 and 6, and by 5.6 at d = 3, where (a)
  fails its test. So the data neither call for the slow term nor can detect it where it may matter; its inclusion rests on
  the failed test at d = 3 and on models with weak evaporation, which the run itself calls weak evidence. The prior on its
  size (width 0.3, a choice) supplies 12 %, 58 % and 89 % of 1/error² of α in form (b2) at d = 4, 5 and 6.
- *Size of the slow term that decides.* A term b k^0.5 with b = 0.097(22) at d = 4 or 0.277(71) at d = 5 turns the same data
  into the published values. Measured at d = 4 (skewness of block averages and the mode powers, under further assumptions):
  b = 0.113(53), 2.1 errors from zero; at d = 5 b was not measured.
- *d = 4 is not robust.* The number of modes in the fit (|n|² ≤ 66, 168 modes) was limited after the data had been seen.
  With all 448 modes in the window α(4) in form (b2) lies 1.6 to 2.2 errors above 1/4 in the run's fits, and 0.9 to 3.3
  errors above (0.2552(59) to 0.2664(49)) in our deep review's fits, depending on how the correlations between the modes are
  estimated; single variations of the fit listed by the run reach 2.8 errors (3.1 with two changes at once). At d = 4 the
  value found here is above the published one; only its error is larger (0.0064 against 0.0008).
- *The published fit form at d = 4* (appendix, section 11a): on the run's widths of model m = 1 the published form of the
  width fit (three cumulants, one correction power, no constant) gives 0.2540(5); with a constant the value stays but the
  error grows about sevenfold (0.2547(33), 0.2569(60)). Fitted to both models together, the published form is rejected
  (χ² = 6496/45), the form with constants fits and gives 0.2515(23) and 0.2514(41). This shows that the published error of
  0.0008 holds within one form of the corrections; it does not show that the excess is spurious.
- *d = 6:* no claim. Nearly the whole error there is the assumed prior on the slow term.
- *Sources.* The paper behind the published values at d = 5 and 6 (J. Stat. Mech. 2019, doi:10.1088/1742-5468/ab4e8c)
  could be read only in its abstract; its values are compared as published (they are also listed in the table of
  arXiv:2611.26166), not reanalysed.

**Where to start.** `solution/solution.md`: the Statement (points 1 to 6 with the conditions of each), section 3 (the
observable and the fit), section 4 (the test at d = 2 and 3 and the question of a slow correction), sections 5 to 7 (d = 4,
5, 6) and section 9 (what is proved, supported and assumed). `solution/appendix.md` has the details and all tests;
`solution/tables/` the unedited program outputs quoted in the text (`tables/INDEX.md`: command and place of each).

**How to reproduce the fits.** In this folder, with Python 3.12:
```
python3.12 -m venv venv && venv/bin/pip install -r solution/code/requirements.txt
PYTHON="$PWD/venv/bin/python -I" bash solution/code/repro_fits.sh
```
`repro_fits.sh` copies `solution/code` and `solution/data/red` into a new folder `repro_fits/` with the run's layout, runs
the run's `headline.py` for d = 4, 5, 6 (the statement, all fit forms) and d = 2, 3 (the test of the method) and compares
every output with the stored `solution/tables/headline_d*.json`. Our re-run of exactly this from an empty copy of these
materials (`check_output.txt`; a new virtual environment with Python 3.12.16, numpy 2.2.6 and scipy 1.15.3, python in isolated mode, 8 threads; 43 s, and up to 5.5 minutes in earlier runs of the same command on our shared machine): all five fits exit 0, and every stored field of `solution/tables/headline_d{2..6}.json` is reproduced exactly (the values of the Result among them); the stored files for d = 2 and 3 were written by an earlier version of `headline.py` and lack four fitted amplitudes of one variation, which the re-run adds. Every other table: the run's "Reproduction" section below and
`solution/tables/spec.txt`.

**Simulations (not re-run by us).** The raw time series (about 90 GB at the end of the run) are not included. The stored block means in
`solution/data/` are what the fits use. To regenerate the simulations: the C programs in `solution/code/` (`rsos.c` and
others), built by `solution/code/build.sh` and `build3.sh` with the C compiler of ziglang 0.17.1 (`python3 -m ziglang cc`,
`-march=cascadelake`, so AVX-512 is needed), and every simulation command with its seed in `solution/data/jobs.txt`
(1,464 runs). `build.sh` and `build3.sh` build the programs in `bin2/` and `bin3/` made from `rsos.c` and `dp.c`; the other programs in `jobs.txt` were compiled by commands that are in `trace/`, and the 116 runs on tilted surfaces and for the growth velocity (`bin4/tilt_*`, `bin4/vel_*`) use `rsos_tilt.c`, which `mktilt.py` makes from `rsos.c` (made from the included `rsos.c`, it differs from the run's file by one comment line). `solution/code/README.md` names the programs that reduce the raw output to the block means.

**How this was checked.** Only by AI agents:
- The run's 13 referees: subagents started by the run, fresh-context instances of the same model as the solver (Claude Opus
  5.6), not independent. Two checked the code and the fit at d = 5, one the methods and the tests for slow corrections,
  three the slow correction and the wording of the claim, two the complete text (data and numbers; statement and
  literature), and five the later data (L = 128 and 192 at d = 4, L = 48 at d = 6) and additions. All gave "pass" or "pass with corrections" (five of them, M2, S9, R4, R4b and full_B, with blocking findings that had to be fixed first), and the corrections are included; the two referees of the complete text passed the claim for d = 4 and 5 and disagreed on d = 6, where the claim stayed "none yet". Several reproduced α with their own fit programs. Their reports are in `reviews/`.
- Our deep review (a Claude Code agent, Claude Opus 5.5, fresh context) re-fitted every form with its own code (a GLS/REML
  fit that shares no code with the run's; the values of the table above agree within 0.0004 at d = 4 and 5 and within 0.0007 at d = 6), tested other estimators of
  the correlations between modes, re-simulated d = 4 and d = 5 at L = 12 with its own plain C program and another random
  number generator (stored values reproduced within 0.04 to 0.9 errors), redid a width fit at d = 4 and checked the sources
  and the literature up to 2027-01-01.
- Our re-run of the fits from an empty copy (above).
- Audit: an independent audit (a Claude Code agent, Claude Opus 5.5, fresh context) re-fitted forms (a), (b) and (b2) at d = 2 to 6 from the shipped block means with its own code (the same values to five decimals), re-ran the fit command of the README from an empty copy, and checked the numbers, the sources, the trace, the redactions and the checksums.

**Run details.** Claude Code 2.1.358 with Claude Opus 5.6 (`claude-opus-5-6`), effort max, autonomous, with fresh-context
referee subagents of the same model, in a container with internet access (scholarly sources and PyPI, audited), 24 h
budget; started 2026-12-31T06:40:11Z, ended by itself 2027-01-01T06:24:59Z (23 h 45 min), no restarts. API cost $360.23,
the total of the session's final cost record (main agent and subagents). Tokens (Claude Opus 5.6): 141,637 input,
6,296,956 output, 593,601,540 cache read, 22,999,869 cache write. Software: Python 3.12.16 with numpy 2.2.6 and scipy 1.15.3
(fits), matplotlib 3.11.2 (figures); simulation programs in C, compiled with ziglang 0.17.1.

**Files.** `solution/solution.md` (result and reasoning), `solution/appendix.md` (details, tables, tests), `fig_*.png`,
`solution/code/` (programs, `requirements.txt`, `repro_fits.sh`), `solution/data/` (block means and job lists),
`solution/tables/` (program outputs), `log.md` and `plan.md` (the run's working log and plan, under a note),
`reviews/` (the 13 referee reports, under a note), `status.json` (the run's status file), `task.md` (the problem statement
given to the run), `EDITS.md` (every change we made to the run's files), `check_output.txt` (our re-run), `trace/` (the
redacted session records of the run; see `trace/README.md`), `SHA256SUMS.txt`. 1,397 files, 101.5 MB without this README and SHA256SUMS.txt (trace/: 35 files, 2.7 MB); the largest file has 5.4 MB.

---

# PC-008758: does the strong-coupling KPZ roughness exponent obey alpha(d) <= 1/d for d = 4, 5, 6?

**Status: finished (updated 2027-01-01 06:23 UTC). Claim: partial result for d = 4 and d = 5; none yet for d = 6.** The data do not decide whether alpha(d) <= 1/d holds. With a slowly decaying correction to scaling allowed (form (b2), adopted after the data at d = 4 up to L = 96 and at d = 5 had been seen), the fits give alpha(4) = 0.2568 +- 0.0064 and alpha(5) = 0.206 +- 0.019, consistent with 1/d and with the published values; without it (form (a), fixed in advance, which failed its test at d = 3) they give alpha(4) = 0.2458 +- 0.0016 and alpha(5) = 0.2006 +- 0.0040. So the published excesses are not reproduced once a slow correction is allowed, and they are not contradicted either. The result is which correction to scaling decides the question and how large it would have to be. Lattices clearly larger than those behind the published value were reached at d = 5 (L <= 64 against 32). At d = 4 one of the two models reaches L = 192, the other one L = 128, which is the largest size with full statistics in the published work (that work has three samples at 256). At d = 6 one model reaches L = 48 against 32.

## Result
| d | 1/d | published values above 1/d | **this work, slow correction allowed (b2)** | without slow correction (a) | sizes here; published |
|---|---|---|---|---|---|
| 4 | 0.2500 | 0.2537(8), 0.255(3), 0.251(5), 0.273(9)*, 0.264(9)*, 0.261(15)* | **0.2568 +- 0.0064** | 0.2458 +- 0.0016 | L <= 192 (m = 1 up to L = 128); published 128, three samples at 256 |
| 5 | 0.2000 | 0.232(7), 0.225(8)*, 0.22(1), 0.206(8)*, 0.205(15) | **0.2064 +- 0.0191** | 0.2006 +- 0.0040 | L <= 64; published 32 for 0.232(7), 8 to 64 for 0.22(1) |
| 6 (no claim) | 0.1667 | 0.197(8), 0.197(8)* | **0.177 +- 0.028** | 0.175 +- 0.009 | L <= 48 (m = 1 up to L = 32); published 32 |

(Values with a star are converted from growth exponents, alpha = 2 beta/(1 + beta).)

- **d = 4 and d = 5: alpha(d) <= 1/d is consistent with the data, and so are values up to 0.267 and 0.238** (one-sided 95 % limits within form (b2)). "Consistent" means that alpha - 1/d is below 2 standard errors. This holds for fits that contain a k^2 correction. At d = 4 it is not far from the limit: with all modes in the fit window alpha(4) lies 1.6 to 2.2 errors above 1/4, and single variations of the fit go beyond 2 errors, up to 2.8 (two changes at once: 3.1; complete list in `solution/appendix.md`, section 12). It is a weak statement: if the published values were exactly right, the same rule would still say "consistent" with a probability of 0.92 to 0.99.
- **The published excesses are not reproduced once a slow correction is allowed, and they are not contradicted either: they are neither confirmed nor excluded.** 0.2537(8) and 0.232(7) lie 4.6 of their standard errors above 1/d; in the data of this work, with a slow correction allowed, the excess is 1.1 and 0.3 standard errors. At d = 4 this is so because the error grows, not because the value falls. The published values differ from the values found here by -0.5 and +1.3 combined standard errors (positive: the published value is higher).
- **What decides the question is the size of an isotropic correction that decays more slowly than k^(2 - 2 alpha).** Without one the published values are too high by 1.7 to 4.5 combined errors (fit windows k <= 0.5 to 0.8). A slow term b k^0.5 with b = 0.097 (d = 4) or 0.277 (d = 5) turns the same data into the published values.
- **The evidence for such a correction is weak, and its size is not known well enough.** In the two models used for the results it is not established: at d = 4 the skewness of block averages gives b = 0.07 +- 0.08 and the mode powers give 0.14 +- 0.07, together 2.1 standard errors from zero (the powers alone 1.9, or 2.1 to 2.5 with all modes); at d = 5 b is not known. Models with weak evaporation prefer one by up to 4 standard errors at d = 3 and up to 3 at d = 4, but a different effective exponent fits them equally well, and they are not far from a transition to a smooth phase, where corrections are large.
- **The form fixed in advance, without a slow term, failed its test at d = 3** (0.3052 +- 0.0009, published 0.3135(15); lower published values, 0.308(2) and 0.29(1), agree with it). Therefore form (b2) became the main form, after the data at d = 4 (L <= 96) and d = 5 had been seen.
- **d = 6 (no claim):** alpha(6) = 0.177 +- 0.028 in form (b2) and 0.175 +- 0.009 in form (a), 0.4 and 0.9 errors above 1/6. By the same rule alpha(6) <= 1/6 is consistent with the data, and so is the published 0.197(8). This says little, because the error is mostly the assumed prior on the slow term. Fits with one correction power and no k^2 term lie higher here as well (k^(2 - 2 alpha) alone: 2.6 errors above 1/6). One model reaches L = 48 (m = 1 up to L = 32), against 32 in the published work.
- This is no proof of the bound, and no evidence that it is violated.
- **Why the claim is "partial":** the problem (task.md) asks whether the excesses survive once corrections to scaling are controlled. The statement "alpha(d) <= 1/d is consistent" is given with an upper limit, but it is the weak one of the two possible statements, and the data agree with the published excesses as well. So it is not decided whether these excesses are real. In addition, clearly larger lattices than those behind the published value were reached only at d = 5, and for one of the two models at d = 4 and 6.

## Which open part this addresses
Problem PC-008758 asks whether the excesses over alpha <= 1/d at d = 4, 5, 6 survive when corrections to scaling are controlled.

The posing paper (arXiv:2611.26166) names two readings: the published estimates are not asymptotic yet, or the upper bound fails. Neither is established here. At d = 5, where it proposes larger lattices to see whether the excess shrinks, no excess is seen at finite size: the local exponents of the low modes, averaged over directions, lie below 1/5 up to L = 64 and rise, and how far they rise depends on the slow correction (`solution/solution.md`, section 9).

## Method in short
Stationary simulations of two lattice growth models of the KPZ class (restricted solid-on-solid and single step) with a bit-sliced code. The surface width contains a slowly decaying constant, so the power of single Fourier modes at fixed integer wave vector is fitted instead, for both models together. Corrections: k^2, k^(2 - 2 alpha) (from tilt invariance, measured 1.55(12) at d = 5), and one slow term k^0.5 per model with a prior of width 0.3. The method was tested at d = 2 and d = 3 and on synthetic data.

Files: `solution/solution.md` (result and reasoning), `solution/appendix.md` (all details, tables and tests), `plan.md`, `log.md`, `reviews/` (all review reports).

**Reviews.** All reviews are by separate AI agents of the same model family (subagents of the run, Claude Opus 5.6, each with a fresh context; not independent). The claim was set after a review of the text (R4) with a second and a third look. A later review of the complete text by two referees (`reviews/review_full_A.md` for data and numbers, `reviews/review_full_B.md` for statement and literature) passed the claim for d = 4 and 5 with corrections of the text, which are included here. On d = 6 the two referees disagreed: A would extend the weak statement to d = 6, B would not with L <= 32. A second check after the data with L = 128 at d = 4 (`reviews/review_delta.md`) passed with corrections; it found that the text named only one variation beyond 2 errors at d = 4, although the fits with all modes were beyond it as well (this is stated now). The first part of the last check (`reviews/review_delta2a.md`: d = 4 with L = 192, the changed text) passed with corrections; it found further variations beyond 2 errors, which are listed now. The second part (`reviews/review_delta2b.md`: d = 6 with L = 48) reproduced all values of alpha(6) and passed with corrections, which are included; it kept "none yet" for d = 6, because 89 % of what form (b2) says about alpha(6) comes from the assumed prior, only one model reaches L = 48, and single correction powers, which the data at d = 6 cannot reject, lie well above 1/6. I follow this. A last check of the additions of 1 January on the published values (`reviews/review_delta3.md`) passed with ten corrections of the text, all included. The additions made after it (plain programs and start-up time for the runs of 1 January, appendix 11c, last part; comparison of parallel runs, appendix 12) passed a further check with corrections, all included (`reviews/review_delta4.md`; only the sentences on the length of the blocks, appendix 12 and section 9, were added after it). It found that at d = 5 the errors of the lowest modes (|n|^2 = 1 and 2) are probably too small by 20 to 30 %; with errors 1.3 times as large alpha(5) is 0.2083(196), higher by 0.002.

## Limitations
- The exponent of the slow correction and the width 0.3 of the prior on its size are choices, not measurements. At d = 5 the result depends on the prior width (without prior: 0.214 +- 0.029), and at d = 6 the error is the prior (it supplies 12 %, 58 % and 89 % of 1/error^2 at d = 4, 5 and 6).
- At d = 4 the number of modes in the fit was limited (|n|^2 <= 66) after the data had been seen, because with all modes in the window, the selection fixed in advance, the quoted errors are too small. With all modes form (b2) gives 0.2604 +- 0.0061, 1.7 errors above 1/4 (2.2 with two higher cubic terms), and with a better treatment of the correlations 0.2606 +- 0.0062, 1.7 errors above (1.6). Before the runs with L = 192 these distances were 2.0 to 3.1. In smaller windows both selections agree at less than 1 error above.
- The prior of width 0.1 on the amplitude of the k^(2 - 2 alpha) term was derived with an incomplete argument. Without it form (b2) gives 0.2586 +- 0.0112 (d = 4) and 0.2050 +- 0.0197 (d = 5), and the conclusions stay the same. With a prior of -0.2 +- 0.1 instead of 0 +- 0.1, alpha(4) is 0.2653 +- 0.0065, 2.4 errors above 1/4, if the amplitude is negative in both models, and 1.6 or 1.9 errors above if it is negative in one of them, as at d = 1 and 2. Without both priors the data hardly restrict alpha: 0.274 +- 0.018 and 0.24 +- 0.09.
- Other variations beyond 2 errors at d = 4: a slow term k^0.2 or k^0.35 with the amplitude measured from the skewness and the powers, in the full likelihood (2.8 and 2.1); form (a) with a slow term of the fixed size b = 0.1 (2.6; at d = 5 2.9); k^0.35 in form (b2) with the exponent of the fast terms tied to alpha (2.0). Form (a) itself lies below 1/4, so the rule for "alpha > 1/d" (more than 3 errors, the same sign in all variations) is not met either.
- Fits with only one correction power, without a k^2 term, give larger values: at d = 5, k <= 0.8, 0.2073 +- 0.0019 for k^(2 - 2 alpha) and 0.2252 +- 0.0026 for the published exponent 1.07, 3.9 and 9.7 errors above 1/5. They are not used, because their values depend on the fit window, because a k^2 term must be present, and because they are too high at d = 2. At d = 5 the data alone do not exclude them. With the k^4 term that all other forms have they give 0.2041 +- 0.0039 and 0.2131 +- 0.0055, 1.0 and 2.4 errors above 1/5 (for k <= 1: 1.2 and 3.7). At d = 6 the data do not exclude single powers either; they lie up to 4.7 errors above 1/6, with the k^4 term up to 3.5.
- Corrections with a still smaller exponent, or a crossover at much larger L, cannot be excluded by finite-size data.
- No form used here describes the models with weak evaporation; form (b2) gives 0.325 +- 0.018 for them at d = 4. If they belong to the class, the error of (b2) is too small for them. Whether it is large enough for the two models used here is not proved.
- The paper behind 0.232(7) and 0.197(8) could be read only in its abstract; that its sizes end at L = 32 is stated for d = 5 in arXiv:2611.26166 and for d = 6 in the task of this work. For two simple polymers simulated here the widths up to L = 32 at d = 5 give values of alpha from below 0.1 to 0.5, depending on the form of the fit, so for such polymers the published error can hold only within one form; but the published polymer may be a different one. The growth exponent behind 0.273(9) at d = 4 is quoted from arXiv:1603.08457.
- Errors found and corrected during the run: aliasing of block averages, overlapping random seeds, a wrong aliasing factor for one model (found by a reviewer), an error estimate based on an unjustified assumption (withdrawn after review), a wrong argument for a planned growth simulation (found before it ran), two amplitudes of one model quoted as those of two models, a biased likelihood in the analysis of the slow amplitude (found by the fourth reviewer; alpha(4) = 0.2511(62) became 0.2478(66)), a misleading chi^2 column and wrong published sizes at d = 5 (found in the full review), the sentence that only one variation (later: one kind of variation) with a k^2 term goes beyond 2 errors at d = 4 (wrong in two versions of this text; found by the second check and by the last one; the list is now made by a program), a mode limit typed into a program that left out 16 of the modes at L = 192, data and intermediate files missing in the folder for reproduction and five tables from an earlier stage of the data or of a program (found by rebuilding everything from a copy of that folder; no conclusion changed), and several other statements that were too strong or wrong. All are recorded in `log.md`. Two steps of the plan that concern the published values had been overlooked and were done only at the end (appendix, sections 11a and 11c).

## Reproduction
```
# in a folder with the run's layout: src/ (= solution/code), data/ (= solution/data) and solution/ side by side;
# solution/code/repro_fits.sh makes one from a copy and runs the fits of the statement
python3 src/headline.py 5 1,0 16 0.8            # alpha(5) for all forms of the correction, about 20 s
python3 src/headline.py 4 1,0 24 0.8            # alpha(4)
python3 src/protocol.py 5 1,0                   # protocol fit with all its variations
python3 src/tables.py 'REGEX'                   # any table of solution/tables (commands: solution/tables/spec.txt)
python3 src/stepR.py 4                          # slow term from the skewness, all variations, about one minute
python3 src/build_solution.py                   # numbers and tables -> solution.md, appendix.md, README.md, status.json (needs the text sources of solution/, not included)
```
Simulations: `src/build3.sh` (compiler: `python3 -m ziglang cc`, AVX-512 needed), run commands with seeds in `data/jobs.txt`. More in `solution/code/README.md` and section 14 of `solution/appendix.md`.

## Sources (all opened unless stated otherwise)
| source | used for |
|---|---|
| Chasing the KPZ exponents (2026), https://arxiv.org/abs/2611.26166 | the question, table of published values, bounds |
| M. S. Gomes-Filho, P. de Castro, D. B. Liarte, F. A. Oliveira, Entropy 26, 260 (2024), https://arxiv.org/abs/2402.15576 | effective-noise argument behind the bounds (pages 1 to 4 and the derivation of the bounds on pages 5 and 6 read) |
| A. Pagnani, G. Parisi, Phys. Rev. E 87, 010102 (2013), https://arxiv.org/abs/1210.2512 | alpha(4) = 0.2537(8); widths reproduced for L = 8 to 64; fit form analysed in the appendix, section 11 |
| Directed polymer in random potentials on 5 + 1 and 6 + 1 dimensions, J. Stat. Mech. (2019), https://doi.org/10.1088/1742-5468/ab4e8c | alpha(5) = 0.232(7), alpha(6) = 0.197(8); **only the abstract was accessible** |
| E. Marinari, A. Pagnani, G. Parisi (2000), https://arxiv.org/abs/cond-mat/0005105 | RSOS exponents for d = 2, 3, 4; alpha(3) = 0.3135(15) is the reference of the failed validation; the fit for d = 4, 0.255(3), is reproduced with the same update scheme (random sites) |
| E. Marinari, A. Pagnani, G. Parisi, Z. Racz (2001), https://arxiv.org/abs/cond-mat/0105158 | alpha(5) = 0.205(15) for RSOS (footnote 31) |
| S. G. Alves, S. C. Ferreira (2016), https://arxiv.org/abs/1603.08457 | intrinsic width of ballistic deposition, d = 3 and 4; quotes beta(4) = 0.158(6) of an RSOS model with an optimized restriction at d = 4 |
| A. Pagnani, G. Parisi (2015/16), https://arxiv.org/abs/1611.08445 | alpha(2) = 0.3869(4), reference of the validation |
| T. J. Oliveira (2022), https://arxiv.org/abs/2212.03847 | growth exponents: second reference for d = 2; 0.264(9), 0.225(8), 0.197(8) for d = 4, 5, 6 |
| G. Odor, B. Liedke, K.-H. Heinig (2010), https://arxiv.org/abs/0907.3297 | d-mer estimates; quotes alpha(3) = 0.308(2), alpha(4) = 0.245(1) from the next entry |
| T. Ala-Nissila, T. Hjelt, J. M. Kosterlitz, O. Venalainen, J. Stat. Phys. 72, 207 (1993), https://doi.org/10.1007/BF01048047 | RSOS exponents; **only the abstract was read** (Semantic Scholar) |
| T. Halpin-Healy, Phys. Rev. E 111, 014147 (2025), https://doi.org/10.1103/PhysRevE.111.014147 | beta(3) = 0.1845(4); **only the abstract was read** (Semantic Scholar) |
| J. M. Kim, Restricted Solid-on-Solid Model with Various Deposition and Evaporation Probability on d = 4 + 1 dimensions (2020), https://doi.org/10.3938/jkps.77.1 | transition to a smooth phase caused by evaporation at d = 4; **only the abstract was read** (Semantic Scholar) |
| J. Cao et al. (2026), https://arxiv.org/abs/2607.28106 | stationary RSOS correlations at d = 3 |
| P. L. Ferrari, R. Frings (2011), https://arxiv.org/abs/1104.2129 | exact corrections at d = 1 |
| L. Canet, H. Chate, B. Delamotte, N. Wschebor (2011), https://arxiv.org/abs/1107.2289 | correction exponent from the functional renormalization group |
| C. Monthus, T. Garel (2006), https://arxiv.org/abs/cond-mat/0606132 | droplet picture of the zero-temperature fixed point |

Also read or searched, not used for a number: arXiv:1405.0974, 1707.05693, 2404.19516, 2603.02000, 1209.4650, cond-mat/9904434. The etching values 0.205(3), 0.154(2), 0.117(1) are quoted from arXiv:2611.26166.
