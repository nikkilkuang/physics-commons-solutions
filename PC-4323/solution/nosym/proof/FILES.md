# Programs and data of Theorem 8 (Section 15 of `solution.md`)

`NT=8 ./run_all.sh NEW_DIR` runs everything and ends with `ALL VERIFIED` (exit status 0). The output of the complete run whose numbers are printed in Section 15.9 is in `out/`
(`programs.md5`: checksums of the programs and data of that run; the intermediate files `*.pkl`, about 25 MB, are not included).
Python 3.12 with numpy, scipy, sympy, numba, python-flint.

| step of `run_all.sh` | certified statement | where it is used |
|---|---|---|
| `check_identities.py` | the identities quoted in 15.1, 15.3 and (15.24), exact arithmetic at random jets | 15.1, 15.3, Lemma 15.8 |
| `coef_fields.py` (twice) | the coefficient functions of the linearised operator = polynomial (degree 40, 64) + error with a known sup norm; positivity of `z`, `s`, `sY` | all following steps |
| `bilinear.py` | the functions in the bilinear form `a(v,u)` as polynomials of degree 52 + error; the matrix `ε` | (15.15) |
| `linear_bounds.py` | `σ`, `k_{Ew}, k_w, k_b`, `k̂`, `d`, `ρ̃` (polynomials of degree ≤ 34, 36, 88) | Lemma 15.4, (15.17), (15.18) |
| `supnorms.py` | (15.4) and the constants with a star | Lemmas 15.5–15.10 |
| `pointwise.py` | the matrix inequality (15.13) on all of S³ (grid 640·320·1280) | Lemmas 15.2, 15.3 |
| `residual.py` | norms of `s²𝓔₁,…,s²𝓔₄` at the approximate solution, `sup s²|Ric(ĝ)−S|` | `η₂`, `η₁` |
| `final.py` | (15.18)–(15.22): the ball is mapped into itself | 15.7 |
| `gauge_killing.py pointwise`, `matrix` | the matrix inequality in the proof of Lemma 15.9; injectivity of `𝖻` on `𝒳_+` and `𝒳_−` | Lemma 15.9 |
| `closeness.py` | `κ₁+κ₂ ≤ κ₀` | Lemma 15.10 |
| `volume.py` | an interval for `∫ẑ³/det Y dμ` | 15.8, case (i), and Theorem 8 |
| `summary.py` | reads all results and tests the inequalities again | the verdict |

Libraries: `wigner.py` (basis functions, derivatives), `grids.py` (evaluation with error bounds, covering grids of Lemma 15.11, quadrature), `fballs.py` (polynomial + error), `galerkin.py` (matrix elements).
Data: `data.npz` (the approximate solution: coefficients of `Y`, `z`, `A` up to degree 88 and of the weight `s`; computed with the programs in `../data_generation/`, which play no role in the proof), `pointwise_par.npz` (parameters `t, r, m` and the diagonal matrix `G₁` of the matrix inequality).

Tests that are not part of the proof (`tests/`, run them from that directory):
`compare_printed.py OUT_DIR [solution.md]` compares the printed numbers with a run; `chain.py printed.json` evaluates the chain of inequalities again from the printed numbers;
`test_linear.py OUT_DIR` and `test_quadratic.py` compare the linear and the non-linear estimates with an independent program for the exact equations (`exact_map.py`); `test_linear.py` needs the files `*.pkl`, so a directory written by `run_all.sh`.
