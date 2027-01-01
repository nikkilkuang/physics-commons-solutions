# Programs

All paths are relative to this directory; results go to `../data`. Python 3 with numpy, scipy, mpmath (tests also numpy only). One BLAS thread per process is set inside the scripts.

## Transfer matrices
| file | purpose |
|---|---|
| `build.sh` | compiles `tm.c`, `tmd.c` and the generated kernels `hpt/pmcd*.c` |
| `tm.c`, `tmlib.py` | row geometry: symmetric matrix in the sectors K = 0, π, even reflection; Lanczos |
| `tmd.c`, `tmdlib.py` | diagonal geometry: V, shift S, sectors (K, P); Arnoldi with two-sided Rayleigh quotients |
| `spec.py`, `specd.py` | spectra at several temperatures (row, diagonal) |
| `spec_hf.py`, `specd_hf.py` | spectra at one temperature with exact temperature derivatives |
| `specd_odd.py` | diagonal geometry, odd N: partner levels with exact temperature derivatives → `../data/odd` |
| `twist58.py N ξ:T[,ξ:T…] [k]` | diagonal geometry, odd N, momentum 2πk/N (default π + π/N): levels of dimension 5/8; separate matrix-free program → `../data/twist/kN.jsonl` (standard output, one line per spectrum); k = 0 reproduces `../data/odd` |
| `spec_hf_lev.py` | row geometry with more levels in the K = 0 sector (ξ ≤ 0.1, two-level analysis) |
| `jobs.tsv`, `run_spectra.sh` | complete list of the runs behind `../data/{prod,row,tc,tc_lev,odd,odd_tx}` and a driver |
| `test_tm.py`, `test_tmd.py [brute]`, `test_free.py`, `test_par.py`, `test_odd.py` | tests against enumeration, full matrices, free fermions, thread number; stored odd-N levels against dense matrices |

Keys of the spectra: row: `lnL0`; `p0`, `n0` (K = 0, positive/negative eigenvalues), `pp`, `np` (K = π, positive/negative); diagonal: `lnq0`, `A1` (P = +, q > 0), `pl` (P = +, q < 0), `B1` (P = −), `sg` (K = π). Values are scaling dimensions computed from the eigenvalues; odd N: `pb`, `tb`, `plb` = ln|q| of the partners of x_p, x_t, x_plaq (`pb2`, `tb2`: next levels). `d…` are temperature derivatives; `res…` residuals.

## Field theory
| file | purpose |
|---|---|
| `test_w6.py` | zero modes of the dimension-6 operators |
| `check_algebra.py` | quasi-primary O, coefficients a, b, dimensions and spins (exact/symbolic) |
| `cpt.py`, `cpt_table.py` | second order in γ: S_j, u₁ → `cpt_table.json` |
| `cptv.py`, `cptv_table.py kind i n` | second order in g → `cptv_{kind}_{i}.json`; `cptv_table.py merge n` joins the n parts |
| `hpt/kjs.py x level operators` | perturbative energies of any order ≤ 4 from KLT-factorised integrals |
| `hpt/kjs2.py x level operators [settings]` | the same with contour radii and point numbers chosen per variable (γ⁴ of x_p; γ⁴g) |
| `hpt/tabv2.py`, `hpt/tabv.py`, `hpt/tab3b.py`, `hpt/oooo_grid.py`, `hpt/tabot.py` | tables g², g⁴, γ²g, γ⁴, γc₃ |
| `hpt/oovv.py`, `hpt/oovv_grid.py`, `hpt/taboovv.py`, `hpt/sfine.py` | γ²g²: integrals, common residues h, r_u, r_T, r_W, remainder R_j |
| `hpt/ktw.py`, `hpt/ktw4.py`, `hpt/sigrun.sh` | σ (twisted sector): γ²g, γ⁴, γ²g², and γ³, γ³g of the row splitting → `hpt/kjs/SIG.jsonl` |
| `hpt/v4s.py`, `hpt/extract4s.py` | σ: g³, g⁴ → `hpt/kjs/VVVV_s.jsonl`, `v4s.json` |
| `hpt/odd2.py`, `hpt/oddp.py` | off-diagonal parts (|n⟩ → |−n⟩) of the second- and fourth-order coefficients for the partner levels → `odd2.json`, `kjs/ODD.jsonl` |
| `hpt/dO.py` | second-order energies of the states O and (1,2): d, 13/24, 15/8 |
| `hpt/t5c.py x nproc` | γ⁴g coefficient of x_t (E5), 65 sectors, about 5 CPU hours |
| `hpt/kappa.py`, `hpt/extract4u.py` | κ; F and H in the scheme with exact T T̄ dressing → `hpt/kjs/v4.json` |
| `hpt/r4fit.py` | the constant r₄ from the poles of the calculated fourth order alone → `../data/record7/r4fit.txt`, `r4fit.json` |
| `hpt/crossb.py`, `hpt/cross12.py`, `hpt/firstb.py` | terms with the spin-4 currents and the (1,2) operator, contact terms |
| `hpt/test_ff4.py`, `hpt/crossb.py test`, `hpt/cross12.py test`, `hpt/test_tables.py`, `test_flow7.py`, `hpt/taboovv.py .109,.2 7`, `hpt/test_ktw.py`, `hpt/test_v4s.py`, `hpt/test_rs.py`, `hpt/test_oddp.py` | tests (outputs in `../data/tests`: `ff4`, `crossb_test`, `cross12_test`, `tables`, `flow`, `taboovv`, `ktw`, `v4s`, `rs`, `oddp`) |

## Fits
| file | purpose |
|---|---|
| `atdata.py` | loads the spectra, level assignment, interpolation in T |
| `theory.py` | tables of the coefficients, levels as functions of the couplings (g, γ, u) |
| `at7.py` | complete theory (flow with all couplings, b_T, b_W, g₁₂, γ²g², γ⁴g …), priors (`nuis`), fit (`fit`); `python3 at7.py 1.0,1.8 "dict(lmin=17.)"` |
| `twolevel7.py` | ξ ≤ 0.1: separation of the energy level from the marginal-operator level (Section 4.3) → `../data/twolevel.json`, `../data/record7/twolevel.txt`; has to be run before `at7.py` when spectra at these fugacities change (`run_all.py` does it) |
| `twolevel0.py` | check of `twolevel7.py` without a fit: coupling and shift from the splitting of the two levels at ξ = 0 → `../data/record7/twolevel0.json` (Section 4.3) |
| `efscan7.py` | reference fits at ξ = .001, .005, .02, free and with (A)–(D) imposed, with the error of the shift S of the two-level analysis multiplied by 1, 3, 10, 100 → `../data/record7/check_efscan.json` (Sections 4.3, 5.3) |
| `record7.py`, `table7.py` | reference fits, variations, data subsets, constrained fits, the variations with seven free deviations (names `7: …`); error budget |
| `checks7.py name all nproc` (or a list of fugacities instead of `all`) | raw, pairs (levels against partners), slopes, light (level 1, with and without equal dimensions of a level and its partner), minimal, minfree (level 2, the same), cross, natural, e3scan, e5scan, wrongmin, wrong, inject, split (splitting of x_t and its partner changed by ±20 %), evidence, minima, ghost, control (fits beyond the end point, ξ = 3.2, 3.4, 3.5, 4.0) |
| `run_all.py nproc [ξ,…]` | all fits of `record7.py` and all checks of `checks7.py` in one process pool (about 1800 tasks, about 15 CPU hours); with a list of fugacities only these are repeated and merged into the stored files |
| `crossing7.py` | test without a fit: temperature where x_p equals its partner level, ratio of the pair means there, extrapolation → `../data/record7/check_crossing.json` (Section 3, T24) |
| `odd_tx.py` | list of the temperatures T_×(N) at which the spectra `../data/odd_tx/` were computed (second temperature for the interpolation of the odd-N levels in `crossing7.py` and `control2.py`) |
| `kt0.py` | close packing (ξ = 0) computed directly: KT temperature from the crossing of x_p and its partner level, and the reference fit at ξ = 0 → `../data/record7/kt0.json` (Section 7.1) |
| `control2.py` | the test without a fit at and far beyond the end point (ξ = 3.0–8) → `../data/record7/control2.json` (Section 6.5) |
| `endpoint7.py`, `ends7.py` | Potts end point; extrapolation to close packing |
| `twist58_theory.py` | the levels of dimension 5/8 calculated from the couplings of the reference fits (Section 5.7) → `../data/record7/twist58.txt`, `twist58.json` |
| `chiat7.py nproc [add]` | rise of χ² when (A)–(D) are imposed, for nine choices of the prior widths, range and data error, and for ξ ≤ .6 also with free amplitudes for g⁷–g¹⁰ (Sections 1, 5.2) (`add`: only choices that are not yet stored) → `../data/record7/check_chiat.txt`, `.json` |
| `kside7.py nproc` | what the rise of χ² consists of when (A)–(D) are imposed (largest residuals and amplitudes, all ξ); for ξ ≤ .1 the same fits with the constant r₆ of the T T̄ coupling varied (which value do the dimer data prefer?) and with the flow of V cut at lower orders; prior width 2 instead of 10 for the g⁶ amplitude of x_t; wider priors of γ (Sections 4.5, 5, 5.3) → `../data/record7/kside.txt`, `kside.json` (about 1 CPU hour). `kside.txt` is the listing made with the first form of the g₁₂² term (Section 4.3). All parts were repeated with the final form; these numbers are in `kside.json` (without the suffix `_first`), in the text and in the listings `kside_final.txt` (largest residuals, prior width of the g⁶ amplitude), `kside_final2.txt` (cut flow, wider priors of γ) and `kside_r6.txt` (scan of r₆, both forms) |
| `margin7.py` | distance of the running couplings from the separatrix of the flow at ℓ = 20, all ξ; for ξ ≤ .05 also with the flow of V cut one order lower → `../data/record7/margin.txt`, `margin.json` (Section 6.5; about 3 minutes) |
| `narrow7.py nproc .3,.4 g34` | the variation with free g³, g⁴ coefficients at ξ = .3, .4 with (A)–(D) imposed (Section 4.3); data/record7/narrow.json, narrow.txt. Without the last argument: fits with one group of omitted terms at a time given a ten times wider prior (written to find the origin of the rises of χ² in version 10; its results are not stored) |
| `pole12.py nproc` | second-order term of the (1,2) operator with constant residues (until version 10) and with the complete pole terms (`DS12`, `source12` in at7.py, option `p12`), ξ ≤ .6: reference fits, narrowest priors, test with a free shift of the coefficient (Sections 1, 4.3); data/record7/pole12.json, pole12.txt |
| `pole32.py` | residues of the g⁴ coefficients at w = 3/2 and the fugacities beyond the end of their tables (Section 4.3) → `../data/record7/pole32.txt` |
| `sym7.py` | symmetries SU(2) and S₄ on the separatrix: test of the tables of the g², g³, g⁴ coefficients, value of k₅ (Section 4.4) → `../data/record7/sym.txt`, `sym.json` |
| `ttbar7.py nproc` | exact constants k₅–k₉, r₄–r₁₀ of the flow of V from Lukyanov's amplitudes of the XXZ chain (Section 4.2); stops if they differ from the constants in `at7.py` and `theory.py` → `../data/record7/ttbar.txt`, `ttbar.json` (about 30 CPU minutes) |
| `xxz7.py nproc` | Bethe ansatz levels of the XXZ chain against the theory of the KT side without free parameters (Section 4.6) → `../data/record7/xxz.txt`, `xxz.json` (about 3 CPU minutes) |
| `e5coarse7.py [K]` | influence of the accuracy of the γ⁴g coefficient E5: reference fits with the value of another quadrature |
| `smooth7.py` | quality of the rows L ≤ 24 without theory (output `../data/tests/smooth.txt`) |
| `predict7.py`, `blind7.py` | predictions of the partner levels at N = 21; comparison of the stored predictions (L = 24, N = 21) with the data |
| `predkt.py` | predictions of T_c and x_p at ξ = .005 and .001 from the fits at .02 ≤ ξ ≤ .6 (reproduces `../data/blind/pred_kt.json`) |
| `predtools.py` | placeholder entries and polynomial extrapolation for predictions |
| `old/` | programs of the earlier versions that wrote the stored predictions for L = 24 (`predict5.py`, `predict6.py` with `at5.py`, `record5.py`); for documentation, they need fits that are not part of this package |
| `dominant7.py ξ` | which free amplitudes dominate the error |
| `compare7.py`, `epsdata.py`, `moritadata.py` | comparison with the literature; reading the vector figures of the arXiv sources (sources not included) |
| `run_analysis.sh`, `build_solution.py` | everything from stored spectra to `../solution.md`, `../tables.md` (text in `solution.tmpl.md`, `texts.json`) |
| `figures.py` | `../fig/*.png` (needs matplotlib) |
