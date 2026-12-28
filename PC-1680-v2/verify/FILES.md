# Guide to this folder

**Text.** `solution.md` is the full document. It is assembled by `make_solution.py` from `front.md` (statement, proof map, inputs, computer-assisted steps, limits), `status_line.md` and
`part1_B4.md` (Parts 0 and 1), `part2_j0.md`, `part3_nonlinear.md`, `part4_geometry.md`, `part5_N4096.md`, `part6_durkee.md`.

**Programs.** `python3 run_all.py` runs `verify/` and `arb/` (about 2 min, logs in `logs/`). `bash second_code/run_all.sh` runs the second program (8 min, logs in `second_code/out/`).
They need Python 3.12, numpy, sympy, mpmath and python-flint 0.9.0. Keep the three folders side by side.

`verify/`: exact algebra on the seeds and on the comparison family, and point checks

| File | What it shows | Used in |
|---|---|---|
| `verify_seed_algebra.py`, `verify_seed_axes.py`, `verify_seed_horizon.py`, `verify_seed_flat_end.py`, `verify_seed_positivity.py` | seed facts (S1)–(S4) | Part 0 |
| `verify_seed_charges.py` | leading asymptotics; the numbers used in the isometry count | §§4.1, 4.3 |
| `check_contact_spin.py` | contact data and spin matrix at 50 digits (control) | §1.4 |
| `verify_sigma_identity.py`, `verify_sigma_model.py` | sigma-model form (2.7) | §2.5 |
| `verify_cht_exact.py`, `verify_cht_ricci_modp.py`, `verify_cht_is_ps.py`, `verify_cht_rank.py`, `check_cht_numeric.py` | the comparison family of Chen, Hong and Teo; the determinant (2.9) | §2.6 |
| `check_durkee_orbit.py` | formulas and numbers of Part 6 | Part 6 |
| `ps_metric.py`, `cht_metric.py`, `fpjets.py` | the two metrics; jets over a finite field | – |

`arb/`: ball arithmetic for the contact and for N = 4096

| File | What it does | Used in |
|---|---|---|
| `ringpoly.py`, `ringadm.py` | exact polynomials of §5.2 by exact division; caches `*.pkl` | §5.2 |
| `contact.py` | first proof of (S5)(a), together with (C1) | §5.8 |
| `contact_separated.py` | second proof of (S5)(a), functions of one variable; starts from the metric and needs no other file | §5.8 |
| `arbring.py`, `tm.py`, `slots.py`, `interior.py` | parameter enclosures; Taylor models; the 15 slots and the matrix L; the operator (5.6) on a box | §5.3, §5.8 |
| `exterior.py`, `run_exterior.py` | (C1) | §5.2 |
| `run_interior.py` | (C2), (C3), and the norms of C_i in (C5) | §5.4, §5.5 |
| `run_overlap.py` | the matrices J_1, J_2, K_0 and the loss in (C5) | §5.5 |
| `residual.py` | (C7) | §5.7 |
| `certify_4096.py` | runs all of these except `contact_separated.py`, and (C4), (C6), (C8) | Theorem 5.1 |
| `check_exterior_point.py`, `check_interior_point.py`, `check_residual_point.py` | comparison with brute force on the raw metric at single points | – |
| `ring_finite_basis.txt`, `ring_packets_4096.txt` | data: the matrix L; the two trial packets and the numbers λ | §5.3, §5.7 |

`second_code/`: second program for (C1)–(C8), written by another agent from the text, the metric and a list of constants, without opening the programs in `arb/`; see `second_code/README.md`.
It reads the two data files of `arb/`.
