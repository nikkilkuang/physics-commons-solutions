# PC-13158: materials of this submission (partial result)

**Claim: partial result (numerical evidence, no proof).** Only AI agents have checked these computations; no human has read them.

This header is ours (the submitter's). Below the line follows the README of the autonomous run that produced the result,
with the edits listed in `EDITS.md`.

**Result.** Numerical evidence, no proof. Exact transfer-matrix spectra on infinite cylinders in two lattice orientations (circumference ≤ 31; odd-N cylinders twist the columnar order) at 20 fugacities 0.001 ≤ ξ ≤ 3.5. Using only Ashkin–Teller correction exponents, x_t/4x_p = 1 within 0.1–1.3 % for 0.1 ≤ ξ ≤ 1.8; raw level–partner means give it within 0.2 % for 0.6 ≤ ξ ≤ 2.6 without a fit. Assuming calculated Ashkin–Teller corrections to scaling and equal level and partner dimensions, x_σ = 1/8, x_t = 4x_p, 4x_p·x_plaq = 1 and c = 1 hold within 1·10⁻⁵–2·10⁻³ at the 16 points ξ ≤ 2.6. At ξ = 3.0–3.5, beyond the CTMRG end point ξ ≈ 2.92, they hold but cannot show criticality: they also pass at ξ = 4.

**Scope.**
- *Evidence* for the Ashkin–Teller identification, (A) x_σ = 1/8, (B) x_t = 4x_p, (C) 4x_p·x_plaq = 1, (D) c = 1, at the
  16 fugacities 0.001 ≤ ξ ≤ 2.6. The tests that need the least input are level 1 (extrapolation with the known correction
  exponents only; a level and its partner not assumed equal): x_t/4x_p = 1 within its errors of 0.09–1.3 % for
  0.1 ≤ ξ ≤ 1.8; and the test without a fit: the ratio R of the raw level–partner means extrapolates to 1 within 2·10⁻³
  (4·10⁻⁴ at ξ = 1) for 0.6 ≤ ξ ≤ 2.6. Towards close packing (ξ ≤ 0.05) level 1 gives no useful test, and at ξ ≤ 0.02
  the fitted couplings come close to the separatrix of the Ashkin–Teller flow, so that criticality there follows only if
  that flow is assumed (run README, "Where the identification itself is open").
- *Conditional precision.* Levels 2 and 3 use corrections to scaling calculated by perturbation theory around the
  Ashkin–Teller line. At level 3 (with a level and its partner of equal dimension, which fixes T_c) the four relations
  hold at these 16 points with errors from 1.2·10⁻⁵ (c at ξ = 0.4) to 2.3·10⁻³ (c at ξ = 2.6), every deviation within 0.8
  of its error. This precision is conditional on the Ashkin–Teller form of the corrections; at levels 2 and 3 x_t/4x_p
  measures a constant offset over 16 ≤ ℓ ≤ 31, not the limit ℓ → ∞ by itself (run README, "What x_t/4x_p means here").
- *No contradiction, but no evidence,* at ξ = 3.0, 3.2, 3.4 and 3.5 (ξ = 3.5 lies slightly beyond the end point that
  the fits give, below). The relations pass there as well (level-3 errors
  1.3·10⁻³–6·10⁻³), but they also pass in a control at ξ = 4.0, beyond the end point found here (with one prior widened),
  so passing does not show that a point is critical (Section 6.5 of `solution/solution.md`). Where the Potts end point lies is open: the corner-transfer-matrix
  study arXiv:2401.14830 puts it at ξ ≈ 2.92, the fits here, if the relations are assumed, at ξ* = 3.484(10),
  T* = 0.3137(5), and the estimate T* = 0.29(2) of the paper that posed the problem (arXiv:cond-mat/0607747) corresponds,
  by its own table of T(ξ), to ξ near 4; T* found here lies just above its error range (0.27–0.31).
- *Deviations and history.* At level 1 x_t/4x_p is below 1 by 1.6–2.8 of its errors at ξ = 0.15–0.4 with equal dimensions
  (0.6–0.9 without); the run ascribes this to the logarithms of the close-packed end, which level 3 describes, but this is
  not shown separately. The analysis was not blind: two terms of the theory of the corrections were added or corrected
  after deviations had been seen (a sixth-order term of the marginal coupling, and in the last hours of the run a
  second-order term in one coupling, both from calculated coefficients without a free parameter), and the last changes
  were checked by the author only (`solution/history.md`; Section 9 of `solution/solution.md`).

**What is new here, and what is not.** The paper that posed the problem (Alet et al., arXiv:cond-mat/0607747) located the
transition line with transfer matrices on strips up to width 16, found x ≈ 1/8 along it and conjectured the Ashkin–Teller
identification, with the end point T* = 0.29(2); it gives no quantitative test of x_t = 4x_p. Papanikolaou et al.
(arXiv:cond-mat/0607316) give the field theory and Monte Carlo results; Morita et al. (arXiv:2306.02578) study, with
tensor networks and Monte Carlo, a model with a further coupling that contains one point of this line (ξ = 0.2), where their exponents satisfy
x_t/4 = x_nem (x_p here) within their errors of about 2 %; the
corner-transfer-matrix study (Chatelain, arXiv:2401.14830) gives transition temperatures and exponents along the line,
and for ξ ≥ 1 its ratio y_t/y_h is below the values found here at every point (0.49–0.69 against 0.63–0.79; Section 8). New in this submission: (i) the quantitative test of x_t = 4x_p above, with little input from the theory;
(ii) a consistency test of all four relations at the 10⁻⁵–10⁻³ level, conditional as stated; (iii) the method: cylinders
in two lattice orientations up to circumference 31, and cylinders with an odd number of sites, on which the columnar order
parameter changes sign around the cylinder and the partner levels fix T_c and separate the marginal coupling;
(iv) the comparison with arXiv:2401.14830 at all its 15 chemical potentials (Section 8, table T14).

**Where to start.** The run's README below ("Result in short" and "Which part is open"), then `solution/solution.md`:
Section 1 (all results), Sections 2–5 (transfer matrices, test without a fit, theory of the corrections, fits), Section 6
(checks and blind spots), Section 8 (comparison with the literature) and Section 10 (status of every statement, and what
stands in the way of a complete answer). `solution/tables.md` has all tables; `solution/history.md` what was changed after
looking at results.

**How to check.**
- *Quick re-run* (under 3 min on 8 cores, with the installation; Python 3.12 and a C compiler), in a copy of `solution/`:
  ```
  cd solution/code
  python3.12 -m venv venv && venv/bin/pip install -r requirements.txt
  export PATH=$PWD/venv/bin:$PATH
  ./build.sh                               # C kernels
  python3 at7.py 0.005,0.2,1.0,2.6,3.4     # five reference fits (level 3) from the stored spectra, printed
  python3 crossing7.py                     # the test without a fit -> ../data/record7/check_crossing.json
  python3 build_solution.py                # ../solution.md, ../tables.md, ../history.md from the stored results
  ```
  then compare the printed fits with the stored ones in `../data/record7/xi_*.json` (key `ref`) and the four written files
  with the shipped ones. Our re-run of exactly this (`check_output.txt`; python in isolated mode, from a copy of the shipped
  `solution/` without the four files that these commands write, in a fresh virtual environment): all commands exit 0 (2 min); `check_crossing.json`, `solution.md`, `tables.md` and `history.md` are byte-identical to the shipped files, and no other file changed. The printed reference fits are identical to the stored ones at ξ = 0.005, 1.0 and 2.6; at ξ = 0.2 one printed number (the coupling g12) differs by one unit of its last digit, and at ξ = 3.4, where the fit is iterated to self-consistency, eight (γ, the four deviations from (A)–(D), u, b_W and χ²) differ by 1–3 units of their last digit, far below their errors; T_c, x_p and x_t/4x_p, as printed, are identical at all five.
- *Everything else:* the run's "Reproduction" section below: all fits and checks from the stored spectra
  (`./run_analysis.sh 16`, about 15 CPU hours), the figures (`python3 figures.py`, needs matplotlib) and the spectra
  themselves (`./run_spectra.sh small | medium | large`; the largest diagonal cylinders, N = 22, need 31 GB of memory).
  We did not run these in full. In a test, the complete analysis at one fugacity (`python3 run_all.py 8 1.0`: all 84
  fits and the 17 checks at ξ = 1.0, 34 min on 8 cores, same pinned versions) gave T_c, x_t/4x_p and the four deviations
  of all 84 fits equal to the stored ones within 4·10⁻¹⁰, but not byte for byte: in 6 of the 17 checks a printed number
  differs in its last digit, and two auxiliary fits (of a deliberately wrong model and of an injected violation) that
  gave no finite result in the run give one in ours.

**Left out of these materials.** From the run's `solution/`: the ten task files that the run gave to its referees, and 23
legacy scripts of the first draft with absolute paths of the run's container, which no shipped program uses (names and
sha256 in `EDITS.md`). Not included at all: the run's log, plan and status file, its top-level `reviews/` folder (the
frozen copies the referees reviewed and their working folders) and its other working directories. Files of the run that
name these refer to the run's folder; what the run wrote to them, and each referee's complete session, are in `trace/`.

**How this was checked.** Only by AI agents:
- The run's referees: 14 subagents started by the run, fresh-context instances of the same model as the author (Claude
  Opus 5.6), not independent. Thirteen reviewed successive versions of the materials; between them they wrote their own
  transfer matrices from the model definition and compared them with the stored spectra, recomputed numbers from the stored
  fits and spectra, re-ran parts of the analysis and checked the text against the data. One calculated the third-order coefficients
  of the theory from the definitions only (`solution/reviews/README.md` lists the reports).
- Our deep review (a Claude Code agent, Claude Opus 5.5, fresh context) wrote its own transfer matrices for both
  orientations and for odd N (checked against brute-force enumeration to 6·10⁻¹⁵) and compared them with the stored spectra
  at ξ = 0.001, 0.2, 1.0 and 3.4 (row L = 8–14, diagonal N = 8, 10, odd N = 7, 9, 11: all agree to 1·10⁻¹² or better);
  re-ran the reference fits at ξ = 0.005, 0.2, 1.0, 2.6 and 3.4 (T_c to 1·10⁻⁸, x_t/4x_p to 7·10⁻⁸ at ξ ≤ 2.6 and
  9·10⁻⁶ at ξ = 3.4) and the test without a fit (4068 stored numbers, to 4·10⁻⁷) from a clean copy; checked the cited
  passages of the sources; and made its own crude extrapolation of the raw x_t/4x_p. It did not check the tables of
  perturbative coefficients, the level-1 and level-2 code paths, or the spectra at N ≥ 12, L ≥ 16 directly.
- Our audit (a separate Claude Code agent, Claude Opus 5.5, fresh context) wrote its own row and diagonal transfer
  matrices, odd N included, and compared them with the stored spectra at small circumference (row L = 6–10, diagonal
  N = 7–10, at ξ = 0.001, 0.2, 1.0 and 3.4: agreement to 1.4·10⁻¹² or better); recomputed the test without a fit from
  the raw spectra at ξ = 0.6 and 1.0 (agreement with the table to 2·10⁻⁵) and, more roughly, at ξ = 2.6; re-ran the
  quick part from an empty copy (identical outputs); and checked the issue and this header against the tables, the
  trace (`pc_trace.py check`), `SHA256SUMS.txt`, the cited passages of the sources, and all files for text of the
  run's instructions and for private data.

**Run details.** Claude Code 2.1.358 with Claude Opus 5.6 (`claude-opus-5-6`), effort max, autonomous, with fresh-context
referee subagents of the same model, in a container with internet access (scholarly sources and PyPI, audited), 24 h budget,
started 2026-12-31T06:41:01Z; it stopped by itself at 2027-01-01T06:33:33Z (23 h 52 min). API cost $352.00, as recorded by
Claude Code in the session's cost record (195,253 input, 6,763,991 output, 623,183,203 cache-read and 18,260,500 cache-write
tokens). These materials are made from a copy of the run's files taken after its end. Software: Python 3.12 with numpy
2.2.6, scipy 1.15.3, mpmath 1.3.0 and sympy 1.14.0; C kernels compiled with a C11 compiler (the run used
`python3 -m ziglang cc`); matplotlib for the figures.

**Files.** `solution/solution.md` (statement, method, theory of the corrections, results, error budget, comparison with the
literature, status of every statement), `solution/tables.md`, `solution/history.md`, `solution/fig/`, `solution/code/`
(programs, `README_code.md`, `requirements.txt`), `solution/data/` (spectra, perturbative coefficients, stored fits),
`solution/reviews/` (the referees' reports and the author's responses), `task.md` (the problem statement given to the run),
`EDITS.md` (every change we made to the run's files), `check_output.txt` (our re-run), `trace/` (the redacted session
records; see `trace/README.md`), `SHA256SUMS.txt`. 1,324 files, 14.9 MB without this README and SHA256SUMS.txt (trace/: 37 files, 2.7 MB).

---

# PC-013158: Ashkin–Teller criticality of monomer-doped aligning dimers

**Claim type: partial result (numerical evidence, no proof).** Version 11 (1 January 2027). Last checks by fresh-context AI reviews (separate agents of the same model as the author, Claude Opus 5.6; not independent human review): `solution/reviews/review_M3g.md` (the corrected term of version 11: confirmed, with two corrections) and `solution/reviews/review_M3h.md` (final texts of version 11: nothing fatal, claim type confirmed, more than 40 numbers recomputed; five major points about statements that were incomplete or too favourable). All major findings are corrected; three small defects named in `review_M3g.md` were left as they are (Section 4.3 of `solution/solution.md`). The corrections made after the last report were checked by the author only.

## Result in short

**Question.** Hard-core dimers on the square lattice; every uncovered site (monomer) has the fugacity ξ, every elementary square with two parallel dimers the energy −1, T is the temperature. At low T the dimers order in columns. Is the whole continuous transition line T_c(ξ) of this columnar order Ashkin–Teller critical, from the close-packed (ξ = 0) Kosterlitz–Thouless point to the proposed four-state Potts end point? This means

(A) x_σ = 1/8, (B) x_t = 4x_p, (C) 4x_p·x_plaq = 1, (D) c = 1,

where x_σ, x_p, x_t, x_plaq are the scaling dimensions of the columnar order parameter, of the polarization (number of horizontal minus vertical dimers), of the energy and of the staggered (momentum (π,π)) operator, and c is the central charge.

**Answer.** Tested were 20 fugacities: 16 from ξ = 0.001, next to close packing, to ξ = 2.6, where the data are evidence for (A)–(D); ξ = 3.0, 3.2 and 3.4, where they show no contradiction but cannot show that the points are critical (“Region near the end point” below); and ξ = 3.5, slightly beyond the end point that the fits give. With only the correction exponents as input (level 1 of the table below), x_t/4x_p agrees with 1 within its errors of 0.09–1.3 % for 0.1 ≤ ξ ≤ 1.8, without assuming equal dimensions of a level and its partner; without any fit, the ratio of the raw level–partner means extrapolates to 1 within 2·10⁻³ for 0.6 ≤ ξ ≤ 2.6 (“Without any fit” below). In the most precise analysis (level 3), which is conditional on the Ashkin–Teller form of the corrections, relation (B) holds at all 20 fugacities within 0.7 of the quoted errors, the other three within 0.7. Analyses with less input show deviations of up to 2.8 of their errors; they are listed under “Details”, and we do not regard any of them as a violation. This is a numerical test, not a proof, and near the end point it cannot tell the critical line from a weakly first-order transition with a large correlation length.

**What is proved.** The identification along the whole segment is not established (see “Which part is open”). Proved or exact are only auxiliary statements (the transfer matrices, their symmetry sectors, the algebra of the operators; marked [P] in `solution/solution.md`, Section 10); everything about the critical line is numerical evidence.

**Method.** Exact leading eigenvalues of the transfer matrices of infinite cylinders in two lattice orientations: rows along a lattice axis (circumference ℓ = L ≤ 24) and along the diagonal (N ≤ 22 sites, ℓ = N√2 ≤ 31). By conformal finite-size scaling every eigenvalue gives a scaling dimension x(ℓ) plus corrections that vanish for ℓ → ∞; T_c is a parameter of the fits. It uses neither the published corner-transfer-matrix results nor Monte Carlo. (“Level 1, 2, 3” is the amount of input to a fit, see the table; “level” without a number is an eigenvalue, expressed as a scaling dimension.)

**Precision** of the test of x_t/4x_p = 1. It depends on two kinds of input. (i) The corrections to scaling: known exponents only, or the corrections calculated by perturbation theory around the Ashkin–Teller line. (ii) The *partner levels*: on cylinders with an odd number of sites the order parameter changes sign around the cylinder, and the spectrum contains a partner x̃ of each of the levels x_p, x_t, x_plaq, with the same dimension on the Ashkin–Teller line and the opposite sign of the leading corrections. The equality can be used or not.

| corrections to scaling | level and partner | error for 0.1 ≤ ξ ≤ 1.8 | 3.0 ≤ ξ ≤ 3.4 |
|---|---|---|---|
| level 3: calculated; omitted terms with amplitudes of natural size | equal dimensions | 0.001–0.02 % | 0.1–0.2 % |
| level 3 | not assumed equal | 0.004–0.06 % | 0.4–0.6 % |
| level 3, ratio of the pair means (x_t+x̃_t)/4(x_p+x̃_p), ξ ≥ 0.15 | not assumed equal | 0.001–0.02 % | 0.1–0.2 % |
| level 2: calculated; least squares without priors, 32–48 parameters | equal dimensions | 0.003–0.04 % | 0.3–0.4 % |
| level 2 | not assumed equal | 0.03–0.1 % | 1.0–2.8 % |
| level 1: only the exponents (and the operators T T̄, T²+T̄² of every conformal field theory on this lattice) | equal dimensions | 0.08–0.8 % | 7 % at ξ = 3 (no useful result at ξ = 3.2, 3.4) |
| level 1 | not assumed equal | 0.09–1.3 % | 7 % at ξ = 3 (no useful result at ξ = 3.2, 3.4) |

Levels 2 and 3 are conditional on the Ashkin–Teller form of the corrections.

![Extrapolated x_σ and x_t/4x_p at 20 fugacities for the three levels of input](solution/fig/test.png)

(All three levels with equal dimensions of a level and its partner.)

## Details

(Section numbers refer to `solution/solution.md`.)

**Range.** x_p runs from 0.485 (ξ = 0.001; 1/2 at close packing) through 1/4 (near ξ = 0.6) to 0.128 (ξ = 3.4; 1/8 at the end point).

**Values of x_t/4x_p** (level 3; all values: Section 1; –: the partner of x_t is not used for ξ ≤ 0.1).

| ξ | 0.001 | 0.005 | 0.02 | 0.1 | 0.4 | 1 | 1.8 | 2.6 | 3 | 3.2 | 3.4 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| equal dimensions | 0.99996(10) | 0.99993(9) | 0.99998(13) | 0.99999(7) | 0.999999(15) | 0.999998(21) | 1.00000(22) | 0.9999(7) | 0.9998(13) | 0.9998(17) | 0.9998(20) |
| not assumed equal | 1.0000(6) | 0.9999(5) | 1.0002(6) | 1.00007(13) | 1.00001(6) | 0.99999(7) | 1.0000(6) | 0.9996(22) | 0.999(4) | 0.998(5) | 0.996(6) |
| ratio of the pair means | – | – | – | – | 0.999997(15) | 1.00000(3) | 1.00000(22) | 1.0000(7) | 1.0000(13) | 1.0000(17) | 0.9999(21) |

**What x_t/4x_p means here.** Only level 1 extrapolates x_t and x_p to infinite size separately. At levels 2 and 3 x_t(ℓ) is described by 4x_p(ℓ) of the Ashkin–Teller flow, the calculated corrections and a constant offset δ_t, and x_t/4x_p stands for 1 + δ_t/4x_p(∞). These levels test whether there is an offset that does not depend on the size for 16 ≤ ℓ ≤ 31, not the flow beyond: between ℓ = 31 and ∞ the assumed flow still changes x_p by 14 % at ξ = 0.001, 1 % at ξ = 0.1, at most 0.7 % for 0.15 ≤ ξ ≤ 3.4. The ratio of the pair means does not need equal dimensions, but at levels 2 and 3 it needs the Ashkin–Teller form of the splitting between level and partner: if its first-order term is changed by 20 %, the ratio at ξ = 3.0–3.4 moves by about 2 of its errors, and χ² hardly shows it.

**Deviations that were seen.**

- Level 1: x_t/4x_p is below 1 by 1.6 to 2.8 of its errors at ξ = 0.15–0.4 (0.25–0.53 %) with equal dimensions, by 0.6 to 0.9 without, and by 1.8 to 2.7 for the ratio of the pair means. Powers of ℓ alone do not describe the logarithms of the close-packed end. The other relations deviate by at most 1.7 errors at this level (more than 1.5: x_σ at ξ = 2.2, 4x_p·x_plaq at ξ = 0.8).
- Level 2: no value deviates by more than two errors; the largest deviations are 1.010(5) at ξ = 2.6, 1.96 errors and 1.019(10) at ξ = 3, 1.95 errors (without equal dimensions). Without equal dimensions x_t/4x_p is above 1 at all 7 fugacities ξ ≥ 1.8, by 0.12–4.5 % or 1.1–2.0 errors, while the ratio of the pair means does not deviate there; at ξ = 0.15–0.4 that ratio is below 1 by 0.8 to 1.8 errors. c is above 1 by 0.0005–0.012 at ξ ≥ 1.8; this is less than the quoted error, which contains the spread between versions of the fit, but 10–16 times the error that follows from the scatter of the residuals alone. In the same units x_t/4x_p deviates by −5.6 at ξ = 0.3 and +5.3 at ξ = 0.6, and 4x_p·x_plaq by +3.2 to +5.1 at 8 of the fugacities ξ ≤ 0.8; the quoted errors cover this only through the spread between the versions of the fit (Section 5.2). At ξ ≥ 3 the level-2 fit with (A)–(D) imposed even becomes better if c = 1.01 is imposed instead of c = 1 (residuals 2.4–3.5 times smaller): at this level c = 1 is not confirmed near the end point. We read these deviations as effects of the orders that are neglected at level 2 (Sections 5.2 and 5.6); at level 3, where these orders have amplitudes, the deviations are absent.
- Level 3: the largest deviation is 0.7 quoted errors (x_t/4x_p at ξ = 0.005) with equal dimensions and 1.0 without. In units of the posterior error alone, without the allowance for variations of the fit, it is 1.1 errors (x_t/4x_p at ξ = 0.005). Imposing all four relations raises χ² by 11 for 80 constraints, at a single fugacity by at most 1.8 (ξ = 0.005) for four constraints. With the narrowest prior widths tested, which the Bayesian evidence of the data prefers at every fugacity, the sum is 44, at a single fugacity at most 5.6 (ξ = 3.5), and x_t/4x_p at ξ = 0.15 is 2.0 posterior errors below 1: more than with the reference priors, but not significant. One width, that of the g⁶ term of x_t at ξ ≤ 0.6, was raised from 2 to 10 in version 10; with the former width the rise changes by less than 1 at every fugacity (not counted: ξ = 0.02, where the free fit has two minima).
- *An error found in the last hours of the work (version 11).* Until version 10 one calculated term, the second order in the coupling g₁₂ of the operator (1,2), was used with a wrong treatment of the poles of its coefficient (ξ ≤ 0.4); at ξ = 0.6 the calculated coefficient was left out, and only the part returned by the flow was present. This showed as rises of χ² by 9.2 and 9.5 at ξ = 0.2 and 0.3 when the relations are imposed and as 4x_p·x_plaq − 1 = 2.1(0.7)·10⁻⁵ at ξ = 0.2, which we had ascribed to omitted terms of unusual size. The corrected term follows from the same calculated coefficients and has no free parameter. With it χ² of the free fits at ξ = 0.2, 0.3, 0.4, 0.6 falls from 22, 30, 29 and 14 to 2, 6, 5 and 6, the rises become 0.4, 0.3, 0.1 and 1.0, and 4x_p·x_plaq − 1 at ξ = 0.2 is 0.3(0.7)·10⁻⁵. A fresh reviewer confirmed the correction, and corrected its form near one pole (`solution/reviews/review_M3g.md`). At ξ = 0.6 the evidence for the term is mixed: the level-3 fits prefer it, the level-2 fits only in part. Not everything improved: at ξ = 0.15 the rise with the narrowest priors stays 4.3, and x_t/4x_p moves from 0.1 to 2.0 posterior errors below 1 with these priors; at ξ = 0.6 the level-2 values of x_t/4x_p and 4x_p·x_plaq are farther from 1 than before, 5 instead of 3 scatter errors (Section 1). All fits at ξ ≤ 0.6 were repeated; at level 3 x_t/4x_p changed by at most 1.1·10⁻⁵ (Sections 1, 4.3 and 9).
- *A gap in the calculated corrections.* At ξ = 0.3 and 0.4 two of the coefficients (orders g³ and g⁴ of the marginal coupling g) lie beyond the end of their tables and next to a pole; the last value of the tables is used. If they are left free, x_t/4x_p and 4x_p·x_plaq change by at most 14 % of the quoted error of level 3 (Section 4.3).

**Without any fit.** At the temperature where x_p (even N) equals its partner level (odd N), the ratio of the pair means R = (x_t+x̃_t)/4(x_p+x̃_p) of the raw levels approaches 1 like N⁻² for 0.6 ≤ ξ ≤ 2.6; extrapolated with that power it is 0.9999–1.0002, with a free power 1.0000–1.0004. If a slower term N^(−2x_p) is allowed in addition, the limits differ from 1 by up to 2·10⁻³ (4·10⁻⁴ at ξ = 1.0). This is a statement about the mean of a level and its partner: a violation with opposite signs in the two would not be seen, and the single level x_t/4x_p still is 1.008 (ξ = 1) to 1.081 (ξ = 3.4) at N = 21. x_σ and c, averaged over the two lattice orientations and extrapolated with ℓ⁻², are 0.1250–0.1253 and 0.9997–1.0003 for 0.3 ≤ ξ ≤ 1. Towards both ends the corrections decay more slowly, and the simple extrapolation of R misses 1 (by up to 0.3 % for ξ > 2.6 and 1.1 % at ξ = 0.15); the calculated corrections, without a free amplitude, reproduce R at N = 21 to 3.3·10⁻⁴ at all ξ ≥ 0.15 (Section 3).

**Further checks.**

- The thermal exponent from the temperature derivatives of the levels, an independent determination, agrees with x_t for 0.15 ≤ ξ ≤ 3.2.
- That cylinders with an odd number of sites N contain the expected sector was tested with levels that are not used in the fits: states of dimension 5/8 with spin 1/2 are present, and their deviation from 5/8 (up to 0.11 at N = 13) is reproduced without a free parameter to 0.004 at N = 13 (0.009 at N = 9; Section 5.7).
- The theory of the corrections on the close-packed side was tested on the periodic XXZ chain. Its spectrum contains the levels x_p and x_t with corrections of the same form, x_t = 4x_p is exact there, and the levels follow from the Bethe ansatz. Without any free parameter the theory reproduces these levels and the ground state (as x_j − c/12) at N = 2048 to 1.4·10⁻⁸ or better for the 6 values of w = 1/x_p − 2 between 0.09 and 0.6 that were compared (Section 4.6). The couplings are smaller there than in the dimer model at ξ ≤ 0.05, so that higher orders are tested less than they are needed. For short chains x_t deviates more (2·10⁻⁴ at N = 32), which we attribute to operators of spin 2 that the square lattice does not have.
- *Predictions.* The largest row sizes (L = 24) were computed after predictions for them had been stored. The first set (previous version of the theory) was right for all levels but missed c near the end point by up to 4.5 predicted errors; this exposed prior widths that were too narrow there. The second set, stored after the widths had been changed, agrees with the data (root mean square 0.56 predicted errors), but for c only because its predicted errors are larger; the values are not closer to the data. The partner levels at N = 21 were predicted before they were computed: 51 numbers, root mean square 0.81 predicted errors, largest +3.3. T_c and x_p at ξ = 0.005 and 0.001 were extrapolated from ξ ≥ 0.02 before these points were computed, and are confirmed (Section 7.1).
- *Comparison with arXiv:2401.14830* (corner transfer matrices), point by point for all its 15 chemical potentials (Section 8, table T14). Its transition temperatures are higher than ours at every point, by 0.001–0.004 for ξ ≥ 1 and by up to 0.077 towards close packing. For ξ ≥ 1 its x_p = 2 − y_h differs from ours by up to 0.045 without a clear trend, and its ratio of exponents y_t/y_h = (2−x_t)/(2−x_p) is always below ours (0.49–0.69 against 0.63–0.79); our values lie on the Ashkin–Teller curve within the errors above.

## Which part is open

(What stands in the way of a complete answer is stated in Section 10 of `solution/solution.md`, “Obstruction to a complete answer”.)

- It is a numerical test, not a proof. The precision of levels 2 and 3 is conditional on the Ashkin–Teller form of the corrections to scaling. The precise values of x_t/4x_p also need the equal dimensions of level and partner, above all x̃_p = x_p, which fixes T_c; without this assumption only the ratio of the pair means is tested with that precision (with the form of the splitting as input).
- **Where the identification itself is open.** For 0.05 ≤ ξ ≤ 2.6 the running couplings are far from the separatrix that bounds the critical line in the Ashkin–Teller flow, and nothing in the data suggests anything but a critical point of this type. Towards both ends they come close to it (Section 6.5). There the relations hold with the errors above, but that the points are critical follows only if the Ashkin–Teller flow is assumed. At the close-packed end (ξ ≤ 0.02) this is supported by the Kosterlitz–Thouless temperature that was found directly at ξ = 0; at the Potts end (ξ ≥ 3) there is no such support: ξ = 3.0, 3.2 and 3.4 lie beyond the end point given in arXiv:2401.14830 (ξ ≈ 2.92). The estimate T* = 0.29(2) of the paper that posed the problem (arXiv:cond-mat/0607747) lies, by its own table of T(ξ) (T(4.0) = 0.2970), near ξ = 4, and the end point found here (T* = 0.3137(5)) lies just above its error range (0.27–0.31); the present data do not decide between these locations.
- **Region near the end point.** If the relations are assumed, the end point is at ξ* = 3.484(10), T* = 0.3137(5) (the error of ξ* is a minimum set by hand), so that ξ = 3.4 is the last of the 20 points on the critical line. In a control at ξ = 4.0, beyond that end point, the relations pass as well (with one prior widened; with the unchanged priors the fit is poor), presumably because the correlation length there is much larger than the systems: near this end compatibility with the relations does not show that a point is critical. The test without a fit does not see the end point either: at ξ = 4 the ratio R behaves as on the critical line; it moves away from 1 with increasing size only at ξ = 6 and 8. What excludes ξ = 4, 6 and 8 from the Ashkin–Teller line without a fit is x_p itself: at the crossing temperature it is 0.116, 0.082, 0.061, below 1/8 (at ξ = 3.4 it is 0.129).
- **Close-packed end.** At ξ = 0.001 and 0.005 the energy level crosses another level of the same symmetry within the range of sizes; it is separated by a two-level analysis, an additional input. The errors for ξ ≤ 0.05 are 0.009–0.02 % (level 3) and 0.044–0.14 % (level 2); exponents alone give no useful test there (1.4–26.3 %). The result at ξ ≤ 0.02 depends on constants of the flow equations beyond the orders of our perturbative calculation. Until version 9 one of them was missing and others were inaccurate, and x_t/4x_p seemed to be below 1 by 2·10⁻⁴, 3–4 posterior errors, at ξ = 0.001 and 0.005. That deviation triggered a search for its origin. Exact levels of the XXZ chain showed that the theory lacked a term of sixth order in the marginal coupling, and a trial with the dimer data showed that such a term in the equation of the T T̄ coupling would remove the deviation. The values now used were then calculated from exact results for the XXZ chain, without the dimer data, and were confirmed by a second derivation of a reviewer. With them the deviation is absent (Sections 4.2, 5.3, 9). The close-packed point itself (ξ = 0) was computed as well: the KT temperature from a level crossing without any fit, T = 0.6599, is the end of the line extrapolated from ξ > 0 (0.6599; note added in the preparation of this submission: this value of T_KT is not part of the claim; it disagrees with published values and was not examined for this submission), and the theory of the corrections describes the levels there with x_σ = 0.12503(12), 4x_p·x_plaq = 1.0003(8), c = 1.0001(6) (Section 7.1; (B) is not tested at this point).
- A crossover at a length much larger than 31, e.g. a weakly first-order transition near the end point, cannot be excluded by any study of this size.
- The analysis was not blind; its history, including errors found and choices made after seeing results, is in `solution/history.md` (summary: Section 9 of `solution/solution.md`).
- **Blind spots.** See the following table.

Some small violations that decay slowly with the size would not be seen. Each violation of the table, multiplied by (ℓ/20)^−0.3, was added to the data and the fits were repeated (Section 6.3). “Unnoticed” means: for at least one of the two signs χ² rises by less than 9 and the fit returns a deviation below three quoted errors.

| violation at ℓ = 20 | unnoticed at ξ = | unnoticed by the fits with seven free deviations at ξ = | not seen in χ², but the fit returns a deviation above three quoted errors, at ξ = |
|---|---|---|---|
| x_t ± 0.01, partner x̃_t ± 0.01 | nowhere | – | 0.001, 3.4, 3.5 |
| x_t ± 0.01, partner unchanged | 3.2–3.5 | 3–3.5 | 0.001, 3 |
| x_t ± 0.01, partner x̃_t ∓ 0.01 (mean of the pair unchanged) | 3.2–3.5 | 2.6–3.5 | 0.001 |
| x_plaq ± 0.01, partner ± 0.01 | 3–3.5 | – | nowhere |
| x_plaq ± 0.01, partner unchanged | nowhere | – | nowhere |
| x_σ ± 0.001 | 3–3.5 | – | 0.001, 0.005, 1.8–2.6 |
| c ± 0.01 | 2.6–3.5 | – | 0.001–0.05, 1.8, 2.2 |
| partner x̃_p·(1 ± 0.003), x_p unchanged | 2.2–3.5 | – | 0.005, 0.02, 1.8 |

In the real data no deviation exceeds three quoted errors, which speaks against the cases of the last column; but they show that the quoted errors do not cover slowly decaying terms that are not part of the theory. In the last line the result that is compared is x_t/4x_p; where χ² does not show the violation it is shifted by up to 14.3 quoted errors. For at least one sign the fit gave no finite result in these cases, which are not listed as unnoticed: opposite signs in x_t and x̃_t at ξ = 0.15, 0.2; x_plaq alone at ξ = 1.4–2.2.

## Files

- `solution/solution.md`: statement, method, theory of the corrections, results, error budget, point-by-point comparison with arXiv:2401.14830, status of every statement. `solution/tables.md`: all tables. `solution/history.md`: what was changed after looking at results. `solution/fig/`: figures.
- `solution/code/`, `solution/data/`: programs (list in `solution/code/README_code.md`), spectra, perturbative coefficients, stored fits. `solution/reviews/`: reports of fresh-context AI reviews by separate agents of the same model (Claude Opus 5.6; not independent human review), and the author's responses (index: `solution/reviews/README.md`).
- Not part of these materials: the run's log, plan and status file, its top-level `reviews/` folder (the task files given to the referees and the copies they reviewed) and its other working directories; `solution/` does not need them. The referees' sessions are in `trace/subagents/`.

## Reproduction

From `solution/code/` (Python 3 with numpy, scipy, mpmath; a C compiler or `pip install ziglang`):

```
./build.sh
python3 at7.py 1.0              # one reference fit, seconds
./run_analysis.sh 16            # all fits and checks from the stored spectra, about 15 CPU hours
python3 build_solution.py       # solution.md, tables.md, history.md
python3 figures.py              # needs matplotlib
./run_spectra.sh small          # recomputes the spectra (small | medium | large)
```

## Sources

- F. Alet, Y. Ikhlef, J. L. Jacobsen, G. Misguich, V. Pasquier, Phys. Rev. E 74, 041124 (2006), <https://doi.org/10.1103/physreve.74.041124>, <https://arxiv.org/abs/cond-mat/0607747>
- S. Papanikolaou, E. Luijten, E. Fradkin (2006), <https://arxiv.org/abs/cond-mat/0607316>
- S. Morita, H.-Y. Lee, K. Damle, N. Kawashima, Phys. Rev. Research 5, 043061 (2023), <https://arxiv.org/abs/2306.02578>
- C. Chatelain, J. Stat. Mech. (2024) 083201, <https://arxiv.org/abs/2401.14830>
- H. Otsuka, Phys. Rev. E 80, 011140 (2009), <https://arxiv.org/abs/0908.0120> (close-packed point only)
- S. Lukyanov, *Low energy effective Hamiltonian for the XXZ spin chain* (1997), <https://arxiv.org/abs/cond-mat/9712314> (exact amplitudes of the leading corrections to scaling of the XXZ chain; used for the constants of the flow equations)

All six were opened (arXiv sources). Textbook facts used without an opened source are listed at the end of `solution/solution.md`.

## Limitations

See "Which part is open". In addition: the assignment of levels to operators inside a symmetry sector is numerical; the perturbative coefficients are numbers with checks, not proofs; the spectra for N = 22 need 31 GB of memory to recompute.
