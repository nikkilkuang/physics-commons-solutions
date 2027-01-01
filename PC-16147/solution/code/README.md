# Programs

Python 3.12 with numpy, scipy, numba. Extra packages: python-flint (`dimension_rigorous.py` and its test), mpmath (`test_translation.py`), matplotlib (`make_figures.py`), pymupdf (`digitize_*.py`).
Sectors are named A1, A2, E, T1, T2; d is the sphere distance in units of R. Every program prints what it computes; the docstrings give the arguments. Run them from this folder.

`run_all_checks.py` runs every check and analysis quoted in solution.md from the stored lists; the raw outputs are in `../data/out` (first line: the command, last line: exit code and time).
Environment variable `LISTS`: folder of the lists for the programs of sections 5 and 6 (default `../data/`; the wider strips are in `../data/wide/`).

## Classical quantities (solution.md, section 2)
| program | what it does |
|---|---|
| `tetra.py`, `chain.py` | geometry, symmetry group; rays with a prescribed list of reflections (Fermat principle) |
| `classical.py d` | escape rate gamma_0, area exponent s_A, and the zeros s_1, s_2 of the pressures of the two singular values, from transfer operators (for d >= 3; at d = 2.5 the search interval of the root finder is too small, use `table_posing_paper.py`) |
| `table_posing_paper.py` | area exponents s_A and the bounds s_2, s_1 of the dimension for the seven distances in the table of the posing paper |
| `dimension_bounds.py d [m n]` | two-sided bounds from blocks of b = 1..6 flights, floating point (made for d = 6, 8, 10; stops with an error at d = 3) |
| `dimension_rigorous.py d m b q [processes]` | the same bounds as proved enclosures (ball arithmetic) |
| `test_dimension_rigorous.py d m b q N` | N random real rays against these enclosures |
| `dimension_direct.py d 9 11` | true region boundaries in the section of the posing paper (areas, diameters) |
| `box_counting.py d T` | box counting of the trapped set in that section |

## Semiclassical spectra (section 3)
| program | what it does |
|---|---|
| `semiop.py` | transfer operator whose determinant is the Gutzwiller-Voros zeta function, per sector |
| `zeros.py` | zeros in a window, with the winding-number check, the separation of double entries from close pairs, and the comparison of neighbouring windows at their joint |
| `sc_ref.py sector k0 k1 m,q,n [d [folder]]` | reference windows with more memory, for the comparison with exact poles near k = 500 and 1000 |
| `run_windows.py` | production driver (complete lists, or windows on a logarithmic grid); resumes from `out.npz.part`; `--nwmin` smallest number of windows per grid point, `--from`, `--to` part of the grid, `--repair` computes the failed windows of a list again |
| `list_summary.py` | strips, windows, zeros and failed windows of all lists |
| `po.py`, `test_orbits.py` | independent periodic-orbit code; comparison with the table of arXiv:nlin/0209032 |
| `test_traces.py`, `test_zeros.py`, `test_block.py`, `test_shrink.py`, `test_solver2.py` | checks of the operator and of the zero finder |
| `test_count_full.py`, `test_polish.py`, `test_one_zero.py` | number and positions of the listed zeros against the full determinant; one single zero |
| `test_position_errors.py d sector a.npz b.npz m,q,n number [kmin kmax]` | the largest position errors: zeros that differ most between two determinations, against the full determinant; all twelve complete lists, k < 300 and above |
| `test_joints.py d sector k n [C depth]` | joints of windows placed on listed zeros (with C and depth: on deep zeros of a wide strip): every zero is counted once |
| `test_recompute.py [--short]` | sixteen stored windows of all kinds computed again with the present `zeros.py`, zero by zero |
| `test_pairs.py [n]` | the test for double entries in `zeros.py` with four real close pairs whose positions get random errors |
| `close_pairs.py d rmax [name]` | zeros listed twice: every pair of listed zeros closer than rmax is computed again with a reduced problem centred on it |
| `compare_lists.py a.npz b.npz [--test]` | two determinations of the same list, compared one to one: lost or doubled zeros; `--test` with artificial errors |
| `shared_joints.py [--np n] [--only text]`, `shared_joints.py --all NAME` | the joints that both determinations share: zeros around them computed a third time, in windows centred on the joint, and compared with both lists; `--all`: all joints of one list |
| `joint_risk.py` | expected number of lost or doubled zeros at the joints of the lists above K = 1.2e6 that were not computed twice |
| `convergence.py d sector k m,q,n M,Q,N width [C]` | production parameters against more memory and higher degree; prints zeros without partner |
| `test_audit_edge.py d sector k re,im m,q,n [half width]` | zeros of one operator in a narrow window around the side of an audit window: does a zero without partner lie just outside? |
| `repro_fig6.py`, `digitize_fig6.py` | reproduction of the A1 and A2 exponents published in Fig. 6 of the posing paper, and the same fits on longer ranges |
| `repro_fig678.py`, `digitize_fig678.py` | reproduction of all 17 published curves (Figs. 6 to 8; d/R = 6, 8, 10) |
| `kmax_scan.py` | the fits of the posing paper continued to k_max = 10000 |
| `fig6_model.py [Kfit] [d]` | the same fits applied to a model density with the exponent 1 + d_H: effect of the modulation and of the sector constant |

## Exact spectra (section 4)
| program | what it does |
|---|---|
| `exact.py`, `low_k.py`, `run_exact.py` | multiple-scattering determinant per sector; all zeros of the full determinant for small k; driver (`--r`, `--rp`, `--s`, `--stall` set the block iteration and save time at large k) |
| `polish_poles.py list.npz y` | polishes the poles with Im k < -y of a list made with `--nopolish` |
| `test_complete_k1000.py d sector h k0_1,k0_2,.. nev ncv` | are the exact lists near k = 1000 complete? Predictions from the eigenvalues of the independently programmed operator of review 13 against the stored poles (needs the folder `reviews/review13_code` of the run, which is not part of these materials; the stored outputs are `data/out/s4_k1000_complete_*.txt`) |
| `edge_predictions.py` | the predictions of these twelve runs that lie next to an edge and have no stored pole: the zero to which each belongs, and how far it lies outside (reads the outputs `s4_k1000_complete_*`) |
| `test_polish_worst.py d,sector,r ..` | polishes, as a test, the unpolished pole near k = 1000 whose position agrees least with the prediction |
| `cmp_lists.py`, `exact_vs_sc.py d [folder]` | one-to-one matching with the semiclassical lists; real and imaginary part of the shift |
| `two_sphere_shift.py d k1,k2,..` | the same shift for the two-sphere orbit alone, up to large k |
| `first_correction.py two d`, `exact d sector m,q,n [kmin kmax nmax] [--save file] [--folder dir]`, `large d sector list k m,q,n number [--dense] [--strip C0,C1]`, `memory d sector list k m number`, `count d sector list a b m,q,n` | correction of relative order 1/k to the semiclassical zeros, from the next order of the short-wave expansion: two-sphere orbit; against the exact poles one by one; at large k; its dependence on the memory m; number of zeros of the determinant with and without the correction |
| `shift_sensitivity.py d sector list k m,q,n number` | motion of the zeros when every amplitude is multiplied by 1 + i c/k, for four functions c |
| `shift_effect.py d` | effect of a shift (-0.18 + i b)/k of all zeros on the exponents |
| `shift_sign.py d sector k m,q,n M,Q,N [width]`, `truncation_effect.py D [D ..]` | direction and mean of the truncation error of an operator; its effect on the exponents of T1 and T2 at d/R = 6 (constant fixed and free) |
| `test_full_matrix.py` | four-sphere matrix without symmetry reduction: number of zeros and degeneracies |
| `test_henseler.py`, `cmp_henseler.py`, `digitize_henseler.py` | comparison with the matrix and the A1 resonances published in arXiv:chao-dyn/9701018 |
| `cmp_main2002.py`, `digitize_main2002.py` | comparison with the exact and semiclassical A1 poles in Fig. 1a of arXiv:nlin/0209032 |
| `test_exact.py`, `test_exact2.py`, `test_exact2_dense.py`, `test_translation.py`, `test_bc.py` | building blocks, winding number, boundary values of rebuilt waves |

## Exponents (sections 5 and 6)
| program | what it does |
|---|---|
| `analyze.py`, `fit_all.py`, `fit_harm.py` | loading of the lists, densities, the fit with log-periodic harmonics |
| `one_period.py d` | simplest estimate: two counts one period of the modulation apart |
| `final_exponents.py d [Kmax]` | the exponents of the rule (fixed in log.md, 08:11). `--freeb` additive constant free, `--nocorr` no constant, `--C c1,c2,c3` other strips, `--irr` sectors, `--ext` includes the extension lists |
| `make_tables.py d table` | the tables of solution.md from the raw outputs and json files (quoted error: total error of the fits with a free constant, rounded up) |
| `sector_sums.py d [Kmax] [--ext]` | exponents of T1 + T2 and A2 + T2, in which the sector constant cancels |
| `robustness.py d`, `selfsim.py`, `fit_ratio.py` | variations, model-free estimates, ratios between sectors |
| `tied_period.py [--free] [--tilt t] [--np n] [--nb samples]` | the 18 fits of the rule with the period tied to the fitted exponent, P = ln 3/s, or with `--free` as a free parameter (then also 1 + ln 3/P with its error); `--tilt t`: densities multiplied by K^t; `test_tied_period.py`: the tied fits with a second program (scan over s) |
| `common_excess.py d a listA.npz b listB.npz [--fit K] [--from K0 --to K1]` | do two sectors deviate from the prediction at the same K and by the same amount? |
| `same_phase.py d sector list.npz [--fit K] [--from K0 --to K1]`, `phase_cycle.py d [d ...]` | were the deviations from the fits there at the same phase of the modulation in earlier periods? (called `crest.py` in reviews 11 and 12); each period against the one before, at all phases, without a fit |
| `extrapolate.py d [--freeb] [--log] [--fit K] [--new K0,K1]` | out-of-sample test: fits on K <= 1.15e6 against the counts for 1.2e6 < K < 1.2e7 (or other ranges); `--freeb` with a free constant, `--log` with least squares of the logarithm also at fixed exponents |
| `binning.py d` | sensitivity of the fits to the binning and to weights |
| `strip_scan.py d C1,C2,.. Kmax [--ext] [--wide C]` | exponent of single strips against their width |
| `strip_ratio.py d C1,C2 [--ext] [--kmax K]`, `strip_share.py d C1,C2,..` | difference of the exponents of two strips from the ratio of their densities; share of the resonances in narrow strips |
| `strip_derivative.py d [Kmax]` | d ln N/dC of the lists and of single windows, for the effect of position errors on the counts |
| `sector_correction.py d`, `mirror_trace.py d`, `sector_constant.py d [Kmax] [--ext]` | tests of the sector constant chi l0/(4 pi): complete lists; whole range of K with A1; whole range without A1 |
| `absolute_count.py d [--C a,b,..]`, `absolute_count.py d --layers a,b,..` | number of zeros without a fit where no band crosses the lower edge of the strip, against dim 3^m <l>/(12 pi) + chi l0/(4 pi); exponents from the positions of the steps. `--layers`: the first part for other widths of the empty layer |
| `operator_levels.py d [--irr ..] [--levels m1,m2,..] [--points n]`, `operator_levels.py d --block m1,m2,..`, `operator_levels.py d --phase m1,m2,..` | eigenvalues of L_k above the widest gap, counted against the number of words with m + 1 letters in each sector (all eigenvalues; `--block`: the largest ones only, for large m; `--phase`: the sum of their phase velocities against the density of zeros) |
| `strip_steps.py d C1,C2,.. C0 [--wide C] [--irr ..] [--kmax K]` | positions of the steps of the density in different strips: do all strips have the same exponent? (no fit) |
| `mean_contraction.py d` | growth of the positions of the steps from level to level against the dimension |
| `make_figures.py d1[,d2] outdir` | figures |

## Files in ../data
* `d{d}_{sector}_full_1e4.npz`: all zeros with 0 < Re k <= 1e4. `d{d}_{sector}_log_*.npz`: windows on a logarithmic grid up to K = 1.15e6. `d{d}_{sector}_ext_*.npz`: windows from there to K = 1.15e7 (T1 and T2 at d/R = 6: 4.85e6). `d{d}_A2_far_7_8.npz`: one more decade for A2 at d/R = 8 and 10, to K = 1.15e8.
  The lists with K <= 1.15e6 are first determinations, made before neighbouring windows were compared. They were corrected afterwards: three double entries removed (`d6_T2_full_1e4`, `d6_T2_log_4_6`, `d8_E_full_1e4`), one lost zero added (`d6_T1_log_4_6`); see appendix A of solution.md. The present `run_windows.py` makes this comparison itself.
  Arrays: `z` zeros, `run` index of the run of windows a zero belongs to, `runs` the end points of the runs, `bad` failed windows (empty), `C` depth of the strip, `half` half width of the windows. The parameters (m,q,n) are not stored; they are in the commands of section 9 of solution.md and, for lists without `--mqn`, in the function `params` of `run_windows.py`.
* `exact_d{d}_{sector}_*.npz`: exact poles. `scref_*`: semiclassical poles in the same stretch with more memory than in production. `k1000/`: the same for the windows near k = 1000, and the exact poles of one window with more partial waves (`larger_*`).
* `exponents_d{d}.json`, `exponents_freeb_d{d}.json`, `exponents_nocorr_d{d}.json`: output of `final_exponents.py`; `exponents_ext*`: with the extension to K = 1.15e7; `exponents_far*`: A2 to K = 1.15e8; `exponents_wide*`: strips C = 0.80, 0.875, 0.95.
* `wide/`: lists with the wider strip C = 0.95 at d/R = 6 (A2, E), and A1 poles, exact and semiclassical, in wider strips (small k). `second/`: second determination of lists with other windows (search for lost zeros).
* `check/d8_E_far_five_points.npz`: E at d/R = 8 at five K between 7.1e7 and 1.04e8, where A2 lies above the prediction. Used by `common_excess.py` and `same_phase.py` only, in no fit.
* `out/`: raw output of all checks and analyses (`run_all_checks.py`).
* `orbits_nlin0209032.json`: Table 1 of arXiv:nlin/0209032 as printed.
* `posing_paper_fig6_digitized.json`, `posing_paper_fig678_digitized.json`: curves of Fig. 6 and of Figs. 6 to 8 of arXiv:1008.0718v1. `henseler_A1_digitized.json`: poles of Fig. 8 of arXiv:chao-dyn/9701018; `henseler_check_A1_0_20.npz`: the same range computed here. `main2002_A1_digitized.json`: poles of Fig. 1a of arXiv:nlin/0209032; `wide/exact_d6_A1_0_50.npz` and `wide/d6_A1_0_60.npz`: the same range computed here, exact and semiclassical.
