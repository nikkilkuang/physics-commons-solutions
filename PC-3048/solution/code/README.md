# Scripts (Python 3.12, numpy, scipy, sympy, numba; matplotlib for the figures)

Run inside `code/`. Set `NUMBA_NUM_THREADS=1 OMP_NUM_THREADS=1` when several run at once. `nproc` is the number of worker processes. Printed output is stored in the `.out` file of the same name.
Library modules: `mct3d.py` (static MCT solver, structure factors), `lattice_sor.py` and `lattice_fast.py` (equation (U) on a cubic lattice), `lattice_nd.py` (the same for $d=2$ to 5), `f123_lattice.py`, `fpoly_lattice.py` (schematic MCT lattice models with full memory).
Times are for the 16 processors used here. Noise samples are fixed by their seeds, so repeated runs give the same numbers.

| script | used in | command | time |
|---|---|---|---|
| `run_hs.py` | Sec. 6, hard spheres | `python3 run_hs.py 300 0.2` | 0.5 min |
| `find_a3.py` | Sec. 6, A₃ point of the square well | `python3 find_a3.py 0.03 MSA 500 0.4 0.5448412 5.520433 out.npz` | 15 min |
| `a3_scales.py` | Sec. 6, parts of mu3, dmu1, scales | `python3 a3_scales.py ../data/a3_msa_d03.npz` | 0.2 min |
| `noise_strength.py` | Sec. 2.1, 2.2, 6: algebra of (2.1)-(2.7), noise strength, scales | `python3 noise_strength.py` | 0.5 min |
| `e_operator.py` | Sec. 2.1: eigenvalues of the operator of e | `python3 e_operator.py` | 0.5 min |
| `b1_class.py` | Sec. 2.4 (iv) | `python3 b1_class.py` | 1 min |
| `check_covariance.py` | Sec. 2.4 (i), weight of the literal covariance | `python3 check_covariance.py 6 160 10` (also 9, 4.5) | 1 min |
| `class4_checks.py` | Sec. 2.5, exact arithmetic | `python3 class4_checks.py` | 0.3 min |
| `scheme.py` | Scheme 1 | `python3 scheme.py` | 5 s |
| `dyn_loops.py` | Sec. 2.5, loops without frozen insertion in the dynamics: (2.14), (2.15), coefficients of (2.16), $\kappa(y)$ for a range $\ln t\le4.6$ | `python3 dyn_loops.py 96` | 4 min |
| `dyn_loops_graphs.py` | Sec. 2.5, the same loop from its graphs, coefficients of (2.16) | `python3 dyn_loops_graphs.py` | 10 s |
| `dyn_loops_series.py` | Sec. 2.5, coefficients of (2.16) in exact arithmetic, $\kappa(y)$ for $y\le\frac12$ and an unlimited range of $\ln t$ (needs `python-flint`) | `python3 dyn_loops_series.py 128 13 6 series_128.pkl` | 11 min |
| `dyn_loops_log.py` | Appendix A.2–A.4: the loop on logarithmic time grids; changing slope (solvers written by the reviewer) | commands in `dyn_loops_log.out` | 20 min |
| `dyn_loops_spectrum.py` | Appendix A.1: exact spectrum of the ladder operator in a moving background, its null space, dual fields, $\Phi$ (rational arithmetic; needs `python-flint`) | `python3 dyn_loops_spectrum.py 8` | 3 s |
| `dyn_loops_soft.py` | Sec. 2.5, (2.20), (2.21), Appendix A.1–A.3: soft modes in exact arithmetic, constant $C$, table of $\kappa$ | commands in `dyn_loops_soft.out` | 15 min |
| `dyn_loops_two.py` | Sec. 2.5, Appendix A.4, A.6, two loops in the dynamics: (2.18), (2.19), tables of $F_2$; one loop for $g$ that differs between sites; ultrametric times | commands in `dyn_loops_two.out` | 45 min |
| `dyn_loops_three.py` | Sec. 2.5, Appendix A.5, A.6: three loops, limits for large $y$, double pole of the ladder | commands in `dyn_loops_three.out` | 25 min |
| `dyn_loops_three_ld.py` | Appendix A.5: three loops in extended precision, $N\ge5$ | commands in `dyn_loops_three_ld.out` | 30 min; $N=12$: 2.5 h and 34 GB |
| `smooth_response.py` | Secs. 2.5, 13: ladder on the actual static solution | `python3 smooth_response.py 4 128 1.0 -0.65 8 0,-0.008,-0.012,-0.014,-0.016 out.npz`; the other commands in `smooth_response.out` | 45 min |
| `dyn_loops_mass.py` | Sec. 2.5 (2.21'), Appendix A.7: one loop with a mass of the ladder that depends on time (solver of the reviewer, checked against own perturbation theory) | `python3 dyn_loops_mass.py check`; `... ratio`; `... speed` | 1 min |
| `two_time_field.py` | Sec. 2.5(d): the two-time form (2.20'') with a field that depends on time, for one region: identity (2.21a), response, passage of an instability, region at rest | `python3 two_time_field.py` | 2.5 min |
| `dyn_loops_rest.py` | Sec. 2.5(e), Appendix B.6: two loops at a region at rest next to a moving one, (2.23); how fast it is dragged along | `python3 dyn_loops_rest.py` | 15 s |
| `walking_field.py` | Sec. 13: descending branch of (U) with a random field that walks while $g$ decays | `python3 walking_field.py ../data/walk_L16_tau0.012.npz 4 16 -0.65 0.012 0 64`; the same with (L, nsamp) = (32, 32), (64, 12) and with tau = 0.048; last argument `0.01` or `0.04` for another step in $g$; analysis: `python3 walking_field.py - ../data/walk_*.npz` | 1–20 min each |
| `bounded_factor.py` | Sec. 9(iv), changed local speed | `python3 bounded_factor.py` | 1.5 min |
| `check_couplings.py` | Sec. 3.2 and 4 | `python3 check_couplings.py gamma`; `... reduced`; output in `check_couplings_gamma.out`, `check_couplings_reduced.out` | 2 min |
| `cas_checks.py` | Sec. 4, 5, 10, 13: kernel expansion, scaling, one-loop terms | `python3 cas_checks.py` | 0.5 min |
| `test_critical.py` | Sec. 4, full-memory model against (U) | three commands, listed in `test_critical.out` | 15 min |
| `extrapolate_g0.py` | Sec. 4, limit $g_0\to0$ of the full-memory model | `python3 extrapolate_g0.py` | 1 s |
| `test_reduction.py` | Sec. 4, F13 model against (U) | `python3 test_reduction.py nproc 16 0.5` | 1 min |
| `exact_checks.py` | Sec. 9 (i), (ii), (iv) | `python3 exact_checks.py` | 2 min |
| `trap_bound.py` | Sec. 9 (vi), bounds (9.1) and (9.2) | `python3 trap_bound.py` | 2 min |
| `cell_bound.py` | Sec. 9 (vi), bound (9.3) for unit cells | `python3 cell_bound.py` | 5 min |
| `decay_check.py` | Sec. 9 (vi)(C) in $d=1$, steps 9 and 10, decay at $r=h=0$ | `python3 decay_check.py` | 4 min |
| `steps_9_11.py` | Sec. 9 (vi)(C), all inequalities of steps 9–11 in $d=2,3,4$ (written by the reviewer) | `python3 steps_9_11.py` | 5 min |
| `mf_jumps.py` | Sec. 9 (vii), effect of local jumps, infinite-range model | `python3 mf_jumps.py p dh lmax`: p = 0 (lmax = 256), 0.1, 0.3 (lmax = 512) with dh = 0; p = 0, 0.1, 0.3 with dh = -1e-2, -1e-3, -1e-4; p = 0, 0.3 with dh = -1e-5 (lmax = 2048); printed output collected in `mf_jumps.out`, curves in `../data/mf_jumps_p*_dh*.npz` | 1–10 min each |
| `graph_delay.py` | Sec. 9 (vii), test 2 (a): mean delay of a site at a constant rate of change of the field, finite and infinite range; number of sites that feel a jump | commands in `graph_delay.out` | 1 s to 40 min each, 1 process |
| `graph_jumps.py` | Sec. 9 (vii), test 2 (b), (c): law of motion and decay laws on a random graph (mean-field statics, finite range) | for seeds S = 21 to 29: `python3 graph_jumps.py run 1e6 -2.2 -0.41 S 0.05 29 0,0.03,0.01,0.003,0.001 800 0.1 ../data/graph_jumps_r220_sS.npz` (made with the tolerance 1e-4 for the coarse static branch, which is not used any more), for S = 31 to 38: `python3 graph_jumps.py run 1e6 -2.24 -0.427 S 0.05 31 0,0.03,0.01,0.003,0.001 800 0.1 ../data/graph_jumps_r224_sS.npz`; for every file `python3 graph_jumps.py dense FILE` (adds the finely sampled static branch); for r = -2.24 `python3 graph_jumps.py more FILE 0.03 0.9 800 0.1` (the relaxation 0.03 below the critical field once more, down to a lower $\langle g\rangle$); then `python3 graph_jumps.py ana 1.7 ../data/graph_jumps_r220_s*.npz` and the same for r224; `python3 graph_jumps.py test` (step and tolerance, 30 s) | 1 h + 20 min per graph, 1 process |
| `friction_rate.py` | Sec. 9 (vii), test 3 (a): $F_s/v$ in (U), $d=3$, with a field that falls at a constant rate | commands in `friction_rate.out`, results in `../data/rate_*.npz`; analysis: `ana` (window), `parts` and `prof` (along the branch), `match` (against relaxations at fixed $h$), `stop` and `anastop` (the field falls and is then held), `matchstop` (motion after the stop against the constant rate); `more` adds a rate to a file | 2–60 min each, 4–7 processes |
| `friction_law.py` | Sec. 9 (vii), test 3 (b): $F_s/v$ in relaxations of (U) at fixed $h$, $d=3$ | commands in `friction_law.out`, results in `../data/friction_*.npz` | 2–40 min each, 4 processes |
| `velocity_time.py` | Sec. 9 (vii), test 3: decay of $v$ with $\ell$ away from the singularity | commands in `velocity_time.out` | 1–4 min each, 4 processes |
| `oneloop.py` | Sec. 10, Eq. (10.1) and table | `python3 oneloop.py nproc` (`0`: only the theoretical rows, 10 s) | 5 min |
| `hartree.py` | Sec. 10 (end of L1), Sec. 11, Eq. (11.1) | `python3 hartree.py ../data/path_r0_L64.npz` | 0.2 min |
| `relax.py` | Sec. 11, relaxation of (U) at $\mu_1=0$ | `python3 relax.py ../data/path_r0_L64.npz 16 64 0.5 12 40 0 -3,-1,-0.5,-0.2,-0.1,-0.05,-0.02,-0.01,0 5000 0.05 3e-4 - 1` | 10 min |
| `log_window.py` | Sec. 11, slope and window of L2 | `python3 log_window.py ../data/path_r0_L64.npz` | 1 s |
| `early_times.py` | Secs. 11, 12: error of the time step for $\ell\le10$ | `python3 early_times.py` | 6 min |
| `branch_sor.py` | Sec. 12, quasi-static branch | `python3 branch_sor.py ../data/jumps_a1_L64.npz 16 64 1.0 64 -0.55,-0.6,-0.65,-0.7,-0.75 0.03 0.001 -0.35`; the other sizes with the parameters stored in the data files | 1–60 min |
| `fss.py` | Sec. 12, position of the singularity | `python3 fss.py ../data/jumps_a1_L16.npz ../data/jumps_a1_L32.npz ../data/jumps_a1_L64.npz ../data/jumps_a1_L128.npz`; lattice constant ½: `python3 fss.py ../data/jumps_a05_L32.npz ../data/jumps_a05_L64.npz ../data/jumps_a05_L128.npz` | 2 min |
| `relax.py` | Sec. 12, relaxation near the singularity | `python3 relax.py ../data/relax_r065_L128.npz 16 128 1.0 16 400 -0.65 -0.2,-0.12,-0.08,-0.055,-0.04,-0.03,-0.024,-0.02,-0.016 7000 0.1 5e-4 4,8,16,32,64,128,256` | 15 min |
| `relax.py` | the same, $L=256$ | `python3 relax.py ../data/relax_r065_L256.npz 16 256 1.0 16 1000 -0.65 -0.016,-0.014,-0.018,-0.02 9000 0.1 5e-4 - 0 1e-7` | 1 h per field near $h_c$ |
| `relax.py` | the same, $L=512$ | `python3 relax.py ../data/relax_r065_L512.npz 8 512 1.0 10 400 -0.65 -0.0155,-0.016,-0.0165 9100 0.1 5e-4 - 0 1e-7` (run in three parts with the seeds 9100–9104 and 9105–9109, then merged) | 7 h, 14 GB |
| `full_e.py` | Sec. 14: equation (E) with its full memory kernel at the coupling of the square well, against (U) | `python3 full_e.py 3 32 0.5 0 -1,-0.5,-0.2,-0.1,-0.05,-0.02,-0.01,0 6 12 0.1345 ../data/full_e_r0.npz`; `python3 full_e.py 3 32 1 -0.65 -0.2,-0.12,-0.08,-0.055,-0.016 4 40 0.1345 ../data/full_e_r065.npz` | 25; 35 min (3 processes) |
| `drift_fit.py` | Sec. 12, form of the drift at the singularity | `python3 drift_fit.py 13 300 ../data/relax_r065_L256.npz -0.014,-0.016,-0.018`; `... relax_r065_L512.npz -0.0155,-0.016,-0.0165` | 10 s |
| `phi_fit.py` | Sec. 12, $\ell_*$, $v_m$, $\varphi$, $h_c$ | `python3 phi_fit.py -0.056 ../data/relax_r065_L128.npz ../data/relax_r065_L256.npz` | 20 s |
| `drift_hc.py` | Sec. 12, critical field from the drift | `python3 drift_hc.py ../data/relax_r065_L256.npz` (and `..._L512.npz`) | 5 s |
| `relax.py` | Sec. 12, step and tolerance test, `kappa_steps.out` | `python3 relax.py out.npz 1 64 1.0 4 100 -0.65 -0.03 0 dl tol - 0 1e-6` with (dl, tol) = (0.1, 5e-4), (0.05, 5e-4), (0.025, 5e-4), (0.1, 1e-4) | 2–5 min each |
| `phi_edges.py` | Sec. 12, fits of $\ell_*$ without the additive time (superseded by `phi_shift.py`; kept because it documents the data of the edges) | `python3 phi_edges.py`. Data: `python3 relax.py ../data/relax_edges_L128.npz 16 128 1.0 16 400 -0.68,-0.64 -0.12,-0.08,-0.055,-0.04,-0.03,-0.026 7000` (50 min with 6 processes) | 5 s |
| `phi_shift.py` | Sec. 12, exponent $\varphi$ from $\ell_*$ with the additive time $\ell_p$, from the width of the decay and from $v_m$; $h_c$ from the field of the jump; height of the decay | `python3 phi_shift.py` | 20 s |
| `critical_relaxation.py`, `window_rc.py` | Sec. 12, tables and fits | `python3 critical_relaxation.py ../data/relax_r065_L256.npz` (and `..._L128.npz`, `..._L512.npz`); `python3 window_rc.py ../data/relax_r065_L128.npz -0.016` (and `..._L256.npz -0.016`) | 5 s |
| `avalanche.py`, `avalanche_z.py` | Sec. 12, durations of avalanches | `python3 avalanche.py ../data/avalanche_L64.npz 16 64 1.0 48 -0.65 0.03 0.001 -0.35 8 8000`; `... avalanche_L32.npz 16 32 1.0 64 -0.65 0.10 0.002 -0.35 8 6000`; `... avalanche_L16.npz 16 16 1.0 96 -0.65 0.03 0.004 -0.35 8 40000`; `python3 avalanche_z.py ../data/avalanche_L16.npz ../data/avalanche_L32.npz ../data/avalanche_L64.npz` | 6 min; 5 s |
| `branch_nd.py` | Sec. 13, $d=4$, quasi-static branch, lattice constant 2 | `python3 branch_nd.py out.npz nproc 4 L 2.0 nsamp r1,r2 hstart dh mstop`; (L, nsamp, hstart, dh, mstop) = (12, 96, 0.04, 0.0015, -0.25), (16, 60, 0.03, 0.001, -0.25), (24, 35, 0.012, 0.0005, -0.2), (32, 21, 0.006, 0.0003, -0.2); stored in `../data/jumps_d4_L*.npz`; for lattice constant 4: `4.0` instead of `2.0`, r = -0.09, -0.10, -0.11, (12, 96, 0.03, 0.001, -0.25), (16, 60, 0.02, 0.0007, -0.25), (24, 30, 0.01, 0.0004, -0.2), (32, 24, 0.005, 0.0002, -0.2; r = -0.09, -0.095, -0.10), stored in `../data/jumps_d4_a4_L*.npz` | 5–60 min |
| `d4_fss.py` | Sec. 13, $d=4$, position of the singularity | `python3 d4_fss.py 12 -0.13 -0.12 ../data/jumps_d4_L12.npz ../data/jumps_d4_L16.npz ../data/jumps_d4_L24.npz ../data/jumps_d4_L32.npz`; `python3 d4_fss.py 12 -0.11 -0.08 ../data/jumps_d4_a4_L12.npz ../data/jumps_d4_a4_L16.npz ../data/jumps_d4_a4_L24.npz ../data/jumps_d4_a4_L32.npz` | 1 min |
| `lattice_nd.py` | Sec. 13, $d=4$, relaxation | `python3 lattice_nd.py out.npz nproc 4 L 2.0 nsamp 300 -0.13 h1,h2,... seed`; (L, nsamp, seed) = (32, 12, 4000), (48, 8, 6000), (64, 8, 8000); stored in `../data/relax_d4_L*.npz` | up to 1 h per field |
| `d4_analysis.py` | Sec. 13, $d=4$, tables | `python3 d4_analysis.py -0.03 -0.0003 ../data/relax_d4_L48.npz` (and `_L64`, `_L32`) | 5 s |
| `lattice_jumps.py` | Sec. 13, $d=4$ and 5 with a lattice constant much larger than $\xi_0$: position of the singularity, final states on both sides of it, relaxation at the critical field, collapse of the decays below it | commands in `lattice_jumps.out` (scan of the static branch, runs, analysis: modes `branch`, `crit`, `collapse`, `straight`), results in `../data/lattice_d*.npz` | scans: 1–30 min each; runs: 10–30 min each, 4–10 processes or threads; analysis: 30 s for everything |
| `above_critical.py` | Sec. 13: relaxations above the critical field in $d=4$ and 5, test of (8.1) for $\sigma>\sigma_c$ | `python3 above_critical.py`; the runs: `lattice_jumps.py add` with negative distances, see the head of the script | 2 s; runs 3 min with 16 processes |
| `final_states.py` | Secs. 12, 13: exponent $1/\delta$ from the difference of the final states at equal distances above and below $h_c$, $d=3$, 4, 5 | `python3 final_states.py` (data of `branch_sor.py`, `relax.py`, `lattice_jumps.py`) | 1 s |
| `figures.py` | Figs. 1–6 | `python3 figures.py` | 20 s |

A relaxation run ends when the mean velocity falls below a limit: $2\cdot10^{-6}$ for $L=128$, $10^{-7}$ for $L=256$ (last argument of `relax.py`).

`lattice_u.py` and `upper_branch.py` are slow reference versions of `lattice_sor.py` and `branch_sor.py`.
