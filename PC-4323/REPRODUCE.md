# How to reproduce the certificates

This file is ours (the submitter's); it collects the commands of the run's README ("Reproduce") and of
`solution/solution.md`, with the run times of the run and of the reruns made for this submission.

## Environment

- Python 3.12 with the packages of `solution/requirements.txt` (the versions that the run used):
  `python3 -m venv venv && venv/bin/pip install -r solution/requirements.txt && . venv/bin/activate` (so that
  `python3` is the Python of the venv). With newer numba and numpy the programs
  also work. On other processors or with other versions `run_short_checks.sh` may end with `ALL VERDICTS AS
  RECORDED, some digits differ` (digits of printed numbers in check10 and check15; the programs test the numbers
  themselves).
- Run every program from its own folder, with plain `python3` (as in the commands below). Several programs import modules
  of their folder (`jets.py`, `check7_*.py`, the programs of `one_u1/`, `connected_sum/`, `nosym/proof/`), so
  `python3 -I`, which leaves the folder of the script out of the module path, does not work for them.
- Thread counts: the scripts set `OPENBLAS_NUM_THREADS` themselves; `NT` is the number of threads of Theorem 8.
- `one_u1/run_all.sh` and `connected_sum/run_all.sh` delete and rewrite the result files of these materials; run them in
  a copy of `solution/` if you want to compare. `nosym/proof/run_all.sh` writes only into the (new or empty) folder that
  is given.

## Certificates (computer-assisted and exact parts of the proofs)

All commands start in `solution/`.

1. **Short checks** (Theorems 1, 2, 4, 6, 7, 9, 10, the family `D` in the full 5D equations, an independent test of the
   program of Theorem 3, a second implementation of the programs of Theorem 5, and a check of the stored complete run of
   Theorem 8):
   `./run_short_checks.sh`
   last line `ALL AS RECORDED` (other versions: `ALL VERDICTS AS RECORDED, some digits differ`), exit status 0; about
   15 minutes on one core; it runs 24 programs (`check4_family.py` twice, the second time as the negative control) and
   compares their outputs with the recorded outputs in `check_outputs/`.
2. **Theorem 3** (dyonic horizons with exactly one U(1), `n = 2,…,16`; ball arithmetic):
   `cp -r one_u1 /tmp/one_u1_copy && (cd /tmp/one_u1_copy && ./run_all.sh 8)`, or in place
   `(cd one_u1 && ./run_all.sh 8)`; per `n` the last line of `out_n<n>.txt` is `RESULT n=<n>: PROVED`, the last line of
   the run `ALL PROVED`, exit status 0. The only input of the proof is `data/ubar_n<n>.json`. Time: the run's README
   gives about 4 minutes for `n = 3..16` with 10 processes and about 35 minutes and 11 GB of memory for `n = 2`; a rerun
   during the preparation of this submission took 396 s for `n = 3..16` and 2735 s for `n = 2`.
   `./run_all.sh 4 5 6` runs `n = 5, 6` only (about one minute). `data/part2_n2.npy` (69.7 MB) is not included; it is
   written by `./run_all.sh 8 2` and needed only by `python3 check15_one_u1_program.py 2` (the files for `n = 3..16`
   are included, so `check15_one_u1_program.py` runs without it for these `n`).
3. **Theorem 5** (purely magnetic horizons on `#^p(S¹×S²)#k·RP³`; ball arithmetic, and double-precision matrix products
   with a priori rounding bounds, Section 11.7(e)):
   `(cd connected_sum && ./run_all.sh 8)`; last line
   `ALL INEQUALITIES VERIFIED: tau=[0.59517 +/- 1.34e-6]<1, 4qK^2eps=[0.419 +/- 4.84e-4]<1, J changes sign on [a0-delta,a0+delta]`,
   exit status 0. The inputs are `finite.npz` and `ubar.json`; `./run_all.sh 8 full` also recomputes `finite.npz`. Time:
   about 8 minutes with 14 processes, one of which needs 7 GB (run's README); 11 min 46 s with 8 processes in a rerun
   during the preparation of this submission, with a log that agrees with the recorded `run_all.log` apart from the
   times. The combinatorics and homology of the gluings (Section 11.9): `python3 check14_gluings.py`, `ALL OK`.
4. **Theorem 8** (a dyonic horizon on S³ with finite symmetry group; ball arithmetic, and IEEE double precision with a
   priori rounding bounds, Section 15.10):
   `(cd nosym/proof && NT=8 ./run_all.sh /path/to/new_empty_dir)`; last line `ALL VERIFIED`, exit status 0. The inputs
   are `data.npz` and `pointwise_par.npz`; `FILES.md` says which program proves which inequality; `out/` is the output of
   the stored run, and `python3 check17_theorem8_run.py` (part of the short checks) tests that the programs and data are
   those of that run, repeats its fast steps and checks all inequalities and the printed numbers of Section 15.9. Time
   and memory: about 30 GB; 1 h 42 min with 8 threads for the stored run and 86 min with 8 threads in a rerun during the
   preparation of this submission, both on machines with other jobs. In that rerun the closing inequalities (15.22) were
   `1.5113e-07 <= 2.1316e-07` and `2.1102e-09 <= 2.2884e-09` (stored run: `1.5116e-07 <= 2.1319e-07` and
   `2.1107e-09 <= 2.2888e-09`), and the volume of the solution divided by `2π²` in `[9.900234, 9.928162]`, as stored.
   Two inequalities hold with small margins: (15.16), `9.731·10⁻⁴ ≤ 9.735·10⁻⁴`, and the condition on `x_B` in Lemma
   15.9 for `𝒳_+`, `3.04547·10⁻³ ≤ 3.04568·10⁻³`, evaluated from the printed numbers of Section 15.9 as in
   `tests/chain.py` (`1/x₀` and `1/x_B` are rounded down to 4 digits from the limits of these conditions). The programs
   refuse to run under `python -O`.
5. **Theorem 9** (Lemma 16.4: an exact rational certificate, a positive definite quadratic form in 1086 polynomials):
   `python3 check20_electric_certificate.py`; `ALL OK`, about 20 s; standard library of Python only; the certificate is
   `electric_u1/certificate.json`. How it was found (not part of the proof): `electric_u1/make_certificate.py new.json`,
   about 2 minutes with 4 threads; another run gives a slightly different certificate, which
   `python3 check20_electric_certificate.py new.json` accepts or rejects.
6. **Theorem 6** (exact computer algebra for the terms of order 3, 4 and 6 at AdS₂×S³): `python3 check11_local.py`,
   `ALL OK`, about a minute (part of the short checks).
7. **The family `D`** in the full 5D equations with 60 digits: `python3 verify_family_5d.py`, `ALL OK` (part of the
   short checks); the stored solutions of Theorems 3 and 5 in the full 5D equations: `python3 verify_one_u1_5d.py`,
   `ALL OK` (part of the short checks).

## Numerical evidence [N] (not used in any proof)

The commands are those of the run's README ("Reproduce"), from `solution/`. They need jax in addition (0.12.2 was
used) for the random-start searches in `search/`, `nosym/data_generation/`, `electric/data_generation/`,
`electric/verify_electric_5d.py` and `search/u2d/check_u2d.py`.
- `(cd nosym && ./run_checks.sh 4)`: the second, numerical horizon on S³ without Killing field; last line `ALL OK`.
- `(cd electric && python3 verify_electric_5d.py data.npz)`: the numerical purely electric horizon on S³ without Killing
  field in the full 5D equations; `ALL OK`, about 2 minutes. How `data.npz` was computed:
  `electric/data_generation/make_data.sh` (29 minutes with 3 threads).
- `(cd search && python3 crit_xi.py; python3 zero_modes_plus.py; python3 zero_modes_eig.py)`, `(cd search/u2d && python3 sym.py && python3 selfsim.py && python3 check_u2d.py)`,
  `(cd search && python3 zero_modes_electric.py; python3 beltrami_electric.py crossings)`,
  `python3 magnetic/evaluate.py; ./literature/run_all.sh`.
- Not included: the Python pickle files written by `search/run_search.py` and `search/run_pq.py` (read by
  `search/continue_undecided.py`; its output `continue_undecided.txt` is included), and the states in `search/u2d/st/`
  other than `turn_*.npz` (`search/u2d/run_all.sh` computes them again).
- How the approximate solutions of the proofs were computed (not part of the proofs): `one_u1/numerics/COMMANDS.txt`,
  `connected_sum/data_generation/make_ubar.py`, `nosym/data_generation/make_data.sh` (Theorem 8; 38 minutes with 8
  threads).

## Our re-run

In a new virtual environment (Python 3.12.12; llvmlite 0.44.0, mpmath 1.3.0, numba 0.61.2, numpy 2.2.6, python-flint 0.9.0, scipy 1.15.3, sympy 1.14.0), on 8 cores, `./run_short_checks.sh` ended after 6 min with `ALL VERDICTS AS RECORDED, some digits differ` (exit status 0; 25 programs and runs; one printed line of `check15_one_u1_program.py` differs: `adjoint 1.22e-15 < 1e-09 ok`, recorded `adjoint 1.21e-15 < 1e-09 ok`), and `(cd one_u1 && ./run_all.sh 8 3 4 … 16)` after 3 min with `ALL PROVED` (exit status 0; n = 3..16, each `RESULT n=…: PROVED`). The complete record is `check_output.txt`.
