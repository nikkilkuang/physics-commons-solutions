# Programs in this folder

Commands, run times and stored outputs of the programs used in the final document: `solution/solution.md`, Section 10.

## Used in a proof
* `cert_triples.py` — interval arithmetic for Proposition 5.1 (needed for the last sentence of Theorem A(a) and for Theorem A(b) with lambda in Lambda_3). `cert_summary.py` — summary of its output files.

## Rigorous, but not used in a theorem
* `cert_existence.py` — one matched triple of balls exists for d = 2 and for d = 3.
* `cert_admissible.py` — 22 concrete pairs of radii are admissible reference pairs of [WY] (Section 7.3).

## Checks of formulas and constants (outputs in `data/checks/`)
* `check_T1.py`, `check_T1_shape.py`, `check_T1_degenerate.py` — Section 2.
* `check_response.py`, `check_T3.py`, `check_H.py`, `check_resonant_forms.py`, `check_exceptional.py`, `list_exceptional_pairs.py` — multipliers (1.3), limits (1.4), forms (3.4), Lemmas 3.4 and 3.5 with the remark after it, identities (5.3) and (7.3).
* `check_resonant_radii.py` — Section 7.6: lines (7.5), relations (7.6), energy identity (7.7), rational functions R_i and functions g_j in Lemma 7.6, list of exceptional values, common fields for lambda = 1 (Remark (3)).
* `check_H_example.py` — the example for condition (H).
* `check_lemma52.py`, `check_lemma53.py`, `check_lemma53_all.py` — Section 5.
* `check_ball_coefficients.py`, `check_fixed_q.py` — Section 6.1.

## Floating-point illustrations quoted in Section 10
* `find_triples.py` (uses `branch.py`) — list of matched triples of balls.
* `run_illustration.py`, `run_match.py` (use `match_solver.py`) — exact matching equations at finite q for two and three domains.

## Exploration (floating point; not used in the final document, partly quoted in `solution/notes/` and `log.md`)
* `count_radii.py`, `check_two_radii.py`, `pairs_scan.py`, `triples_from_pairs.py`, `explore_triple.py` — search for compatible radii.
* `firstorder.py`, `check_limits.py`, `check_linear.py`, `linear_pair.py`, `oddsector.py`, `pair23.py` — first-order equations at matched balls.
* `pair_solver.py`, `run_pair.py`, `run_pair_lm.py`, `run_pair23.py`, `run_triple.py` — solvers for two or three domains.

## Utilities
* `arxsearch.sh`, `arx.py`, `arxlist.py`, `abs.py`, `texnum.py` — literature search and reading of arXiv sources. `upstatus.py` — updates `status.json`.
