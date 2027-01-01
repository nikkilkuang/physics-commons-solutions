# PC-16147: materials of this submission (partial result)

**Claim: partial result** (numerical, in the semiclassical model). Only AI agents have checked these computations; no
human has read them.

This header is ours (the submitter's). Below the line follows the README of the autonomous run that produced the result,
with the edits listed in `EDITS.md`.

**Result.** Counts of semiclassical (Gutzwiller-Voros) resonances of four Dirichlet spheres on a regular tetrahedron grow, in A2, E, T1 and T2, with exponents agreeing with 1 + d_H (strips C = 0.60-0.70, 0.48-0.56, 0.405-0.47 at d/R = 6, 8, 10). d/R = 6: A2 1.473(3), E 1.473(3), T1 1.473(4), T2 1.474(5), against 1 + d_H in [1.4698, 1.4726]; d/R = 8, 10: 1.414-1.416(5-6), 1.377-1.378(4-5), against [1.4118, 1.4140], [1.3769, 1.3788]. K reaches 1.15e7 (A2 at 8, 10: 1.15e8; T1, T2 at 6: 4.85e6). The posing paper's d_H (0.2354 at d/R = 6) is an area exponent, about half the Hausdorff dimension; growth with it is excluded. Exact poles match the semiclassical zeros one to one for k <= 200 and near 500 and 1000; beyond, equal exponents are assumed.

**What is proved, what is numerical, what is assumed.**
- *Proved:* s_2 <= dim_H <= upper box dimension <= s_1 for the forward-trapped set in the posing paper's section
  (`solution/solution.md`, Section 2.2); s_1 and s_2 are evaluated in floating point: 0.47256 and 0.46989 at d/R = 6,
  0.41397 and 0.41185 at 8, 0.37876 and 0.37694 at 10. A ball-arithmetic enclosure at d/R = 6 is 0.46121-0.48254 (2.3).
  By the theorem of Nonnenmacher, Sjostrand and Zworski (arXiv:1105.3128), the exact resonances of every sector satisfy
  N_alpha(K; C) = O(K^(1+s)) for every s > s_1 (2.4). No lower bound is proved.
- *Numerical:* the exponents in the Result are those of the zeros of the sector-projected Gutzwiller-Voros zeta function
  in the strips C = 0.60-0.70 (d/R = 6), 0.48-0.56 (8) and 0.405-0.47 (10), over the computed range of K. They are compared
  with 1 + d_H for d_H in [s_2, s_1]; that d_H = s_1 is expected, not shown.
- *Numerical, exact poles:* exact Dirichlet poles (multiple scattering in each sector) correspond one to one to the
  semiclassical zeros, up to a shift of about 0.18/k, 0.12/k and 0.09/k at d/R = 6, 8, 10, wherever both were computed:
  k <= 200, and short windows near k = 500 and 1000 (Section 4).
- *Assumed:* that exact and semiclassical counts have the same exponent above k of about 1000. It is supported by the
  first correction in 1/k, which does not grow up to k = 1.15e6 (in A2 up to 1.15e7), but it is not proved (Sections 4.4
  and 8).

**The posing paper's d_H is about half the Hausdorff dimension.** The arXiv source of the posing paper (arXiv:1008.0718v1,
Section II, its equation "HausdorffSums") defines the printed "d_H" as the exponent s at which the sums over the regions
of the n-th generation of (area of the region)^s are stationary; the areas come from fitted ellipses (A = pi a b). The
Hausdorff dimension is defined with diameters, and areas scale like squared diameters, so the printed number is about half the
dimension (with no escape the area exponent would be 1, and 1 + s would give K^2 instead of Weyl's K^3). The run computes
both (`solution/solution.md`, Section 2.1; `solution/data/out/s2_classical_d6.txt`, `_d8`, `_d10`): the area exponent
s_A = 0.23545, 0.20634 and 0.18884 at d/R = 6, 8 and 10 reproduces the printed 0.2354, 0.2063 and 0.1888, while
s_2 <= d_H <= s_1 as above (2 s_A = 0.47091, 0.41269, 0.37768). Our deep review, with its own periodic-orbit code (no code
of the run used), obtained the area exponents 0.2354 at d/R = 6 and 0.2063 at 8, the printed values, and the dimension
0.47 +- 0.005 and 0.413 +- 0.004. This removes the premise of the "systematically high" A2 fits: they are high only
against 1.2354. The run also reproduces all 17 curves of the posing paper's Figs. 6-8 (A1 and A2 exponents at d/R = 6, 8,
10) from its own lists, with a median difference of 0.002 (Section 3.3).

**Limitations (please read).**
- The quoted errors may be too small by a factor of up to 1.5 (the jackknife of reviews 7 and 9; the statistical part
  alone by up to 2). The definition of the quoted error was chosen after all the fits were known; it widened the errors.
- The four sectors contain the same bands of zeros and deviate from the fits together, so they are not four independent
  measurements of 1 + d_H.
- The exponent of a single strip depends on its width by up to 0.008 in the computed range: 1.467-1.476 for
  C = 0.50-0.95 at d/R = 6, 1.410-1.417 for C = 0.40-0.56 at 8, 1.376-1.381 for C = 0.335-0.47 at 10. The quoted errors
  hold only for the strips named above. That all strips have the same limit is not shown.
- The sector constant chi(sigma_d)(d-2)/(4 pi) in the fits is derived heuristically (Section 5). Without it A2 gives
  1.480, 1.422 and 1.388 (1.480 is 2.5 errors high at d/R = 6). Fits with the constant free give A2 1.4737, 1.4162,
  1.3814 and E, T1, T2 1.4709-1.4730, 1.4163-1.4176, 1.3784-1.3789 at d/R = 6, 8, 10; sums of two sectors in which the
  constant cancels (T1+T2, A2+T2) give 1.4733-1.4734, 1.4137-1.4141 and 1.3774-1.3777
  (`solution/data/out/s6_ext_freeb_d*.txt`, `s6_ext_sums_d*.txt`). The log-periodic form of the modulation is also
  heuristic.
- At d/R = 8 the last half decade of A2 (K = 4e7-1.15e8) has 2 to 3 % more zeros than predicted, and 4.4 % at its five
  points with K = 7e7-1e8; sector E has the same excess at the same K, so it comes from the band structure. Near its
  minimum the modulation grows by 1 to 2 % per period more than the power law, at all three distances, which the fits do
  not describe; the average effect is about 0.002 in the exponent (Section 6.6).
- The range is finite: 4.4 to 4.8 periods of the modulation in the longest lists; T1 and T2 at d/R = 6 stop at
  K = 4.85e6. The rule of the analysis was fixed before any exponent at d/R = 8 and 10 was computed; at d/R = 6 it is not
  blind (Section 6.5).

**Reproduction.**
- *The fits* (the exponents, the classical quantities and the comparison of exact with semiclassical lists; about 2 min
  with 8 processes; Python 3.12), from `solution/code` of these materials:
  ```
  cd solution/code
  python3.12 -m venv venv && venv/bin/pip install -r requirements.txt
  venv/bin/python run_all_checks.py --np 8 --force --only '^(s2_classical|s4_exact_vs_semiclassical|s6_(ext|far)(_freeb|_nocorr|_sums)?)_d(6|8|10)$'
  ```
  This writes `../data/out/<job>.txt` (24 jobs) and `../data/exponents_*.json` again; compare them with the shipped ones
  (for example in a copy of `solution/`). Our re-run of exactly this command from an empty copy (`check_output.txt`:
  shipped `solution/` without `data/out/` and `data/exponents_*.json`, fresh virtual environment with
  `requirements.txt`): all 24 jobs exit 0; their 24 outputs in `data/out/` are identical to the shipped ones apart from the run time on the last line, and the 15 files `data/exponents_*.json` are byte-identical; none differs otherwise.
- *Everything else* from the stored lists: `python3 run_all_checks.py --np 8 --force` (the run's "Reproduction" below and
  Section 9 of `solution/solution.md`; about 510 runs, about 4 h with 8 processes by the run's count; we did not re-run it).
  The stored output of every job is in `solution/data/out/`. The jobs that read `solution/data/second/` need it
  regenerated first (below): `s3_position_errors_*` and `s3_position_errors_low_*` fail without it, `s3_compare_second_*`
  and `s3_compare_wide_*` are skipped, and `s3_shared_joints_*`, `s3_all_joints_wide_A2`, `s3_joint_risk` and `s3_lists`
  read it. `s4_k1000_complete_*` (`test_complete_k1000.py`) needs the operator of review 13 (`reviews/review13_code/` of
  the run), which is not part of these materials; its outputs are stored. The `digitize_*.py` scripts need PyMuPDF and the
  figure PDFs of the digitized papers (from their arXiv sources), which are not included; the digitized data are stored
  in `solution/data/`. Two of them (`digitize_fig6.py`, `digitize_fig678.py`) add the run's user package folder in its
  container to `sys.path`; elsewhere this has no effect.
- *The zero lists* (semiclassical, `run_windows.py`) and *the exact poles* (`run_exact.py`): Section 9 of
  `solution/solution.md`, steps 2 and 3, gives the command for every list (from 2 min to about 1 h per list with 14
  processes; the exact windows near k = 1000 up to 9 GB per process).
- *`solution/data/second/`* (the second determination of 35 lists with other windows, used only for the search
  for lost zeros, Section 3.2; 86.0 MB) is not included. It is regenerated by the last two commands of step 2 of
  Section 9: the command of the same list with `--half 1.1` (complete lists and windows up to K = 1.15e6) or with
  `--half 0.6` (A2) and `--half 0.3` (E, T1) for the lists `d8_*_ext_6_7`, and the output path `../data/second/<name>.npz`.
  The names, sizes and sha256 of its files are in `EDITS.md`.

**Left out of these materials.** `solution/data/second/` (above); the run's `reviews/` (the 14 reports, with the
reviewers' own code), `plan.md`, `work/` (scratch files and earlier lists) and `sources/` (downloads). Files of the run
that refer to them refer to the run's folder; the reviewers' sessions, each ending with its report, are in
`trace/subagents/`. `log.md` is included, under a header note.

**How this was checked.** Only by AI agents:
- The run's reviews: 14 subagents started by the run, fresh-context instances of the same model as the author (Claude
  Opus 5.6), not independent. Reviews 1 and 3 checked the dimension and its bounds, 2 and 4 the spectra and exponents
  (A2 and E at d/R = 6; the other sectors and distances), 5 and 10 the complete text, 6 the correction of order 1/k, 7 the
  range K = 1.2e6 to 1.15e7 and the wide strips, 8 the count without a fit and the root search, 9 the additional decade of
  A2 and the accuracy of T1 and T2 at d/R = 6, 11 and 12 the parts written after review 10, 13 and 14 the exact poles near
  k = 1000; most of them with programs of their own (4931 zeros in 264 windows recounted). All ended with "pass with
  fixes"; the first ones found real errors in the first versions (a false estimate in the first proof of the bounds for
  d_H, a programming error in the fourth digit of s_1, a missing exact pole, a wrong argument for large k, three zeros
  listed twice), all corrected.
- Our deep review (a Claude Code agent, Claude Opus 5.5, fresh context) wrote its own periodic-orbit code (no code of the
  run used): it reproduces the 14 symmetry-reduced cycles of arXiv:nlin/0209032, the escape rates and the posing paper's
  printed area exponents, and brackets the run's interval [s_2, s_1]. Its own cycle expansion of the sector-resolved
  Gutzwiller-Voros zeta function matches the run's zeros for k <= 100 at d/R = 6 (A1 as a control, A2, E, T1, T2; median
  distances 7e-6 to 4e-5) and for k <= 60 at d/R = 8 in every unit box; the remaining differences, for E and T2 at
  79 < k <= 100, come from the truncation of its own expansion. Its own simple fits of the stored lists agree with the
  run's values for the same strip within 0.001, and its re-run of `final_exponents.py` for d/R = 6, 8, 10 reproduced the
  stored tables. It regenerated 214 zeros and 31 exact poles at small k with the run's code. It did not recount zeros at
  large K.
- We re-ran the fit command above (`check_output.txt`).
- An audit of the package (a Claude Code agent, Claude Opus 5.5, fresh context): the fit command re-run from an
  empty copy (identical outputs); 12 sector exponents re-fitted with its own code from the shipped lists
  (agreement with the stored values within 1e-4); a part of `solution/data/second/` regenerated with the
  documented command (agreement within 3e-14); the trace rebuilt from the redacted session files (byte-identical);
  the posing paper's definition of d_H read in its arXiv source; the references checked against the run's record.

**Run details.** Claude Code 2.1.358 with Claude Opus 5.6 (`claude-opus-5-6`), effort max, autonomous, with fresh-context
subagent reviewers of the same model, in a container with internet access (scholarly sources and PyPI, audited), 24 h
budget. Started 2026-12-31T06:40:36Z; it ended by itself at 2027-01-01T06:27:17Z (exit code 0, 23 h 46 min), with no
resumes. API cost: $397.52 (397.5167 USD, `totalCostUSD` of the final cost-state record of the session file, main agent
and subagents). Software: Python 3.12.16 with numpy 2.2.6, scipy 1.15.3, numba 0.61.2 (llvmlite 0.44.0), python-flint
(Arb ball arithmetic), mpmath 1.3.0, sympy 1.14.0, matplotlib 3.11.2 and PyMuPDF (the run did not record the versions of
python-flint and PyMuPDF; `requirements.txt` pins python-flint 0.9.0, which our re-run used).

**Files.** `solution/solution.md` (the statements, derivations, tables and the status of each claim, Section 8),
`solution/code/` (programs, `README.md`, `requirements.txt`), `solution/data/` (the zero lists and exact poles, `out/` the
raw output of every check and analysis), `solution/figures/`, `status.json` (the run's status file), `task.md` (the
problem statement given to the run), `log.md` (the run's work log, with a header note), `EDITS.md` (every change we made
to the run's files), `check_output.txt` (our re-run), `trace/` (the redacted session records; see `trace/README.md`),
`SHA256SUMS.txt`. 858 files, 132.5 MB without this README and SHA256SUMS.txt (trace/: 37 files, 2.6 MB).

---

# PC-016147: fractal Weyl exponents in the nontrivial sectors of the four-sphere billiard

**Claim type: partial result.** The question is answered numerically for all four sectors at d/R = 6, 8 and 10. It is not proved. Proved are two-sided bounds for the dimension d_H and an upper bound for the number of exact resonances in every sector.

**Open part addressed.** Whether the resonance counts in the sectors A2, E, T1, T2 grow like K^(1 + d_H).

**Answer.** Yes, within the errors. In each of the four sectors the number of semiclassical (Gutzwiller-Voros) resonances with 0 < Re k <= K, -C < Im k < 0 grows like K^(1 + d_H), if d_H is the Hausdorff dimension of the forward-trapped set in a cross section. The number that the posing paper prints as d_H (0.2354 at d/R = 6) is one half of this dimension, because the paper sums powers of *areas* instead of diameters. Growth with that number is excluded.

| d/R | 1 + d_H (bounds s_2, s_1) | A2 | E | T1 | T2 | posing paper |
|---|---|---|---|---|---|---|
| 6 | 1.4726 (1.4698-1.4726) | 1.473 +- 0.003 | 1.473 +- 0.003 | 1.473 +- 0.004 * | 1.474 +- 0.005 * | 1.2354 |
| 8 | 1.4140 (1.4118-1.4140) | 1.416 +- 0.005 ** | 1.414 +- 0.005 | 1.414 +- 0.006 | 1.414 +- 0.005 | 1.2063 |
| 10 | 1.3788 (1.3769-1.3788) | 1.378 +- 0.004 ** | 1.377 +- 0.004 | 1.378 +- 0.005 | 1.378 +- 0.004 | 1.1888 |

![Growth exponents of the four sectors against 1 + d_H at d/R = 6, 8 and 10](solution/figures/fig2_exponents.png)

In the figure the thin bars are the quoted errors, the dashed line is 1 + d_H = 1 + s_1 and the gray band is the interval between the bounds. The open circles show the same fits without the sector constant (see "What it depends on").

Units: the spheres have radius R = 1, so K, k and C are in units of 1/R. Range K = 332 to 1.15e7, * to 4.85e6, ** to 1.15e8. Strips: C = 0.60-0.70, 0.48-0.56, 0.405-0.47 at d/R = 6, 8, 10. The inequality s_2 <= d_H <= s_1 is proved; the values of s_1 and s_2 are floating-point results. A computation in ball arithmetic gives the rigorous but wider interval 0.4612-0.4826 for d_H at d/R = 6.

**What supports it** (details in section 0 of `solution/solution.md`)
- **Values and errors.** The values come from fits in which an additive constant of the density has its predicted value (see "The sector constant" below). The errors are the total errors of fits in which this constant is free; these fits give 1.471-1.474, 1.416-1.418 and 1.378-1.381 at d/R = 6, 8 and 10. The analysis rule was fixed before any exponent at d/R = 8 and 10 was computed; the blind values for K <= 1.15e6 were 1.412-1.414 and 1.378-1.379. (The definition of the quoted error was chosen later, after two internal reviews; it made the errors larger. A jackknife gives errors that are up to 1.5 times larger still.)
- **Fits without the predicted dimension.** The fits of the table use the predicted dimension for the period of a log-periodic modulation. With the period and the constant both free, no predicted number enters. The exponents are then 1.471-1.474, 1.416-1.417 and 1.378-1.381, with errors of 0.002 to 0.005. The fitted period is a second measurement of the dimension, because the expected period is ln 3/d_H in ln K. It gives 1 + d_H = 1.471-1.472, 1.412-1.415 and 1.377, with errors of 0.002 to 0.003.
- **Prediction of new data.** Fits on K <= 1.15e6 with the exponent held at 1 + d_H and the constant at its predicted value give the mean density of the next decade (T1 and T2 at d/R = 6: to K = 4.85e6) in all four sectors within 0.5 % (d/R = 6), 0.6 % (8) and 1.4 % (10), and for A2 at 8 and 10 the mean density one decade further within 1.6 % and 0.5 %. Single windows scatter by 3 to 5 %. With an exponent that is off by 0.02 the same fits miss the mean of the next decade by about 10 % and that of the one after it by 12 to 17 % (with a free constant by 4 to 7 % and 8 to 12 %).
- **Count without a fit.** In the complex k plane the zeros lie in bands. While K grows, one band after the other enters the strip through its lower edge. Where no band crosses this edge, the number of zeros follows from the mean flight length, the dimension of the sector, the sector constant and one integer. On all 345 such stretches the lists contain 1149416 zeros and the formula gives 1149436; no stretch differs by more than 4. The integers are visible in the transfer operator as its numbers of significant eigenvalues. From one integer to the next the density, without the constant, grows by a factor of 3. The values of K where this happens give the exponents 1.4726-1.4733, 1.4135-1.4143 and 1.3780-1.3788, with an error of about 0.003.
- **Exact resonances.** Exact and semiclassical resonances correspond one-to-one where both are known: 8416 of 8444 exact poles (k <= 200 and near 500, all sectors and distances); the others have k < 2 or lie on the edge of the strip. In short windows near k = 1000 all 160 exact poles and all 160 semiclassical zeros have a partner (all sectors and distances), and a second, independently programmed operator finds no exact pole missing there. At larger k their distance was computed to first order in 1/k for samples of zeros, up to k = 1.15e7 in A2 and 1.15e6 in E, T1 and T2. It is typically 0.18/k, 0.12/k and 0.09/k at d/R = 6, 8 and 10 and does not grow. Shifts of this size change no exponent by more than 3e-4.

**What it depends on**
- **The strip.** The errors hold for the strips named above. In other strips the same fits give 1.467-1.476 (d/R = 6, C = 0.50-0.95), 1.410-1.417 (8, C = 0.40-0.56) and 1.376-1.381 (10, C = 0.335-0.47). At d/R = 8 they rise slightly with C, also in the longer range of A2 (1.411 to 1.416).
- **The sector constant.** The density contains a constant of opposite sign in A2 and T2, zero in E. It follows from a heuristic counting argument without a free parameter; the complete lists (K <= 1e4) confirm it within 0.2 %. Without it A2 would give 1.480, 1.422 and 1.388. In the sums T1 + T2 and A2 + T2 it cancels, and their exponents are 1.473, 1.414 and 1.377-1.378.

**Why A2 looked too high in the posing paper.** At d/R = 6 its fits of a power law for k <= 2000 (1.30-1.40 in A2) lie below 1.473; they looked too high against 1.2354 only. At d/R = 8 and 10 its fits give 1.18 to 2.33 in A2 and 1.14 to 1.69 in A1, on both sides of 1.414 and 1.379, depending on the strip and the range. The same fits to the lists used here reproduce all 17 published curves (median difference 0.002). On such short ranges the log-periodic modulation (period a factor 10 to 18 in K) shifts the fitted exponent of every sector by -0.2 to +0.4, and the sector constant lifts A2 above A1. Longer ranges do not settle either: between k_max = 2000 and 10000 each of these fits changes by 0.27 to 0.97.

**Limitations**
- The four sectors are not independent of each other. They contain the same bands of zeros and deviate from the fits together. The four values in a row of the table are therefore not four independent measurements of 1 + d_H.
- The shape of the log-periodic modulation changes slowly with K at all three distances: near its minimum, where a new band of zeros begins to enter the strip, the density grows by 1 to 2 % per period more than the power law. The fits leave this out. Averaged over a period the change is at most 0.6 %, which corresponds to 0.002 in the exponent.
- The exponents are numerical and hold for the computed range of K. Only an upper bound follows from a theorem (Nonnenmacher-Sjostrand-Zworski), for the exact resonances: at d/R = 6 no sector grows faster than K^(1+s) for any s > 0.4726 (floating point; 0.4826 with ball arithmetic). No lower bound with an exponent above 1 is known to me.
- Above k of a few hundred the spectra are semiclassical, apart from the short windows near k = 500 and 1000. That exact and semiclassical counts have the same exponents there is supported by the correction of order 1/k. It is not proved: one has to assume that the first correction and everything beyond it (higher orders and diffraction) together change the determinant by a relative amount below 1 on the boundaries of the counting regions (solution.md, sections 4.4 and 8).
- The sector constant and the counting formula are derived heuristically.
- Exponents of different strips differ by up to 0.008 in this range of K, and it is not shown that all strips have the same limit. Narrow strips near half the classical escape rate (C = 0.44 at d/R = 6) give clearly lower values, 1.39 to 1.42.

**Method.** Dimension: a theorem that bounds it by pressure-like sums over finitely many words, checked by direct construction of the trapped regions. Spectra: a symmetry-projected semiclassical transfer operator. In every window the number of zeros must equal the winding number of the determinant of the reduced problem; samples were counted with the full determinant, also by five reviewers with programs of their own (4931 zeros in 264 windows, no wrong count); 3.5 million zeros were computed twice with different windows and compared one by one. In all, seven errors were found in the first versions of the lists, all at the joints between windows, and corrected: two zeros were missing and five were listed twice. Exact poles: multiple scattering in each sector; the code reproduces the published exact A1 poles of arXiv:chao-dyn/9701018 and arXiv:nlin/0209032 (55 of 55 with Re k < 50). Exponents: fits of the density with a log-periodic modulation and a constant. Details: `solution/solution.md`.

**Reviews** (the run's `reviews/`, not part of these materials; each reviewer's session, ending with its report, is in `trace/subagents/`). These are internal checks, not external referee reports: separate AI agents of the same model as the author (Claude Opus 5.6), not independent, started by the author with a fresh context, read the written files and tested them with programs of their own. 1 and 3 dimension, 2 spectra and exponents of A2 and E at d/R = 6, 4 the other sectors and distances, 5 the complete text, 6 the correction of order 1/k, 7 the range K = 1.2e6 to 1.15e7 and the wide strips, 8 the count without a fit and the root search, 9 the additional decade for A2 (K = 1.2e7 to 1.15e8) and the accuracy of T1 and T2 at d/R = 6, 10 the complete final text, 11 and 12 the parts written after review 10 and the agreement of these files, 13 and 14 the exact poles near k = 1000. All ended with the verdict "pass with fixes", and the fixes are made. The first ones found real errors in the first versions, not only wording: a false estimate in the first proof of the bounds for d_H and a programming error in the fourth digit of s_1 (review 1; the present theorem and its proof were written after that and checked by review 3), one missing pole in the first exact list of E and a wrong argument for the agreement of exact and semiclassical zeros at large k (review 2), and three zeros listed twice at joints of windows (review 4).

**Reproduction** (from `solution/code`; Python 3.12 with numpy, scipy, numba, python-flint, mpmath, matplotlib; all commands in section 9 of `solution/solution.md`, which begins with a short test of the whole chain that takes about 2 min)

    python3 run_all_checks.py --np 8 --force        # every check and analysis from the stored lists, output in solution/data/out
    python3 final_exponents.py 6 1.2e7 --ext        # the rule at d/R = 6; --freeb: free constant
    python3 make_tables.py 6 result                 # the table above
    python3 run_windows.py 6 A2 ../data/d6_A2_full_1e4.npz --full 0 10000 --np 14        # recomputes one list of semiclassical zeros

**Sources opened.** https://arxiv.org/abs/1008.0718 (posing paper), https://arxiv.org/abs/1105.3128, https://arxiv.org/abs/2201.00683, https://arxiv.org/abs/2308.12783, https://arxiv.org/abs/nlin/0209032, https://arxiv.org/abs/2512.03773, https://arxiv.org/abs/2301.11077, https://arxiv.org/abs/chao-dyn/9701018. Read in part: https://arxiv.org/abs/chao-dyn/9509015, https://arxiv.org/abs/nlin/0203009. Abstract only: https://arxiv.org/abs/1712.07353, https://arxiv.org/abs/nlin/0208019, https://arxiv.org/abs/chao-dyn/9712015, https://arxiv.org/abs/1407.6134, https://arxiv.org/abs/chao-dyn/9406005, and two recent papers on open baker maps from the novelty search, https://arxiv.org/abs/2611.28242 and https://arxiv.org/abs/2612.15327. The journal version of the posing paper, doi:10.1103/PhysRevE.82.046201, could not be opened (HTTP 403); everything said about that paper refers to the arXiv version.
