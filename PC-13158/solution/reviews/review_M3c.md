# Review M3c: check of the corrections (version 9)

## (a) Verdict

No fatal error: the new numbers follow from the stored fits, and my own code reproduces both new tables of Section 1. Nine of the eleven M3b findings are corrected, 6 and 8 only in part. One new README statement, on where the identification is open, is false next to close packing. The claim type "partial result (numerical evidence, no proof)" is still right.

## (b) Findings

**FATAL:** none.

### MAJOR

**1. README "Where the identification itself is open"; 6.5; 10.** "For ξ ≤ 2.2 the running couplings are far from the separatrix" (6.5: "w(20) > 0.6") is false for ξ ≤ .02. There w(20) = .418, .435, .501, and its distance from the separatrix (my integration of the flow) is .006, .030, .118 at ξ = .001, .005, .02, against .200, .115, .035 at 3.0, 3.2, 3.4. The level-2 version `7 17+` even runs away at .001 (x_t/4x_p = .9962) and sets the error of 1.000(4). M3b finding 6 named it; the text does not, because `pottsend()` scans only 2.2 ≤ ξ < 3.5. ξ = 2.6 is in neither group. *Fix:* ".05 ≤ ξ ≤ 2.6", and the reservation made for ξ ≥ 3 also for ξ ≤ .02.

### MINOR

**2. 5.1; README "Level 3"; Section 1.** 5.1: the rise of χ² at ξ ≤ .3 "shows that single omitted terms are larger there than the prior widths suggest". This contradicts Section 1 ("the data do not prove that reading") and presupposes (A)–(D). At ξ ≤ .3 too the evidence prefers *narrower* widths (s = .1: 7 of 8 fugacities, ln E +39; with k_G = 1: +91). With these the rise is 115 (stored) and 152 (my fits) for 32 constraints, not 69. README says only that disfavoured wider priors reduce it. The conclusion survives: ln E still favours the relations, by 13–42 at every fugacity. *Fix:* delete the sentence, give both directions.

**3. README "What x_t/4x_p means"; 5.6.** First-order term changed by 20 %: "about 4 of its errors". `split` adds a power with the exponent frozen at ℓ = 20 (.24, .15, .07), nearly a constant. With the term as the fits contain it (local exponent .57–.45) the ratio moves by 2.3, 3.1, 4.0·10⁻³ at ξ = 3, 3.2, 3.4: 1.8–1.9 errors, Δχ² ≤ 6.2. *Fix:* "about 2".

**4. 5.3.** Numbers right, conclusions only partly supported:
- At .005, g⁷–g¹⁰ move x_t/4x_p by only 1.5 of 20.5·10⁻⁵; the rise stays 12.
- By ln E the free fits prefer k₅ = +.5…+1; k₅ = −1 costs 11 (15 with g⁷–g¹⁰). Half of the fall of the rise (26 → 10) is the free χ² going up (44 → 52).
- "The errors … cover it, because they contain the shifts by these terms": the error is the shift by k₅ = +3, *away* from 1. Towards 1 the largest shift at .005 is 1.6·10⁻⁴ < 2.05·10⁻⁴.
- `kside7.py` starts the combined fits once: at ξ = .02, k₅ = −.5, another start gives χ² 13.1, not 17.1 ("19" → 15).

*Fix:* "can partly be absorbed by"; name k₅ = +3.

**5. README "Answer".** "All 20 fugacities … to 3.4, and at 3.5" is 19 + 1. "Within the errors": 4x_p·x_plaq at .2 is 1.6 errors off. *Fix:* give both numbers.

**6. M3b finding 8.** README still omits that at ξ ≥ 3 the level-2 residual is 2.4–3.5 times smaller with c = 1.01 than with c = 1. "10–17 times the scatter of the residuals" should read "the error derived from the scatter" (ratio to the rms residual: 340–860). *Fix:* add the first, reword the second.

**7. README "only at ξ = 6 and 8, where x_p < 1/8 alone excludes the line".** At ξ = 4.0, x_p = x̃_p = .1160–.1156 (N = 9–19) is below 1/8 too. *Fix:* say that x_p itself excludes ξ = 4.0 from the line.

**8. README read alone.** Never defined: ξ, the energy, x_σ, x_p, x_t, x_plaq, ℓ, L, N, "(B)". "Level" means input level and eigenvalue. The outcome of the comparison with arXiv:2401.14830 is missing: its T_c is higher at every point, by .001–.004 for ξ ≥ 1 and by up to .077 towards ξ = 0 (T14). *Fix:* define the symbols, state the outcome.

**9. Small.** `injclass()` counts missing fits as "noticed" (opposite signs at ξ = .2; x_plaq alone at 1.8). μ₁: caption of Fig. 11 (T14) or 12 (`compare7.py`)? "Deviations" silently omits (C) at level 1 (+1.7 errors at .8). README's status line needs updating.

## (c) Checks

| checked | result |
|---|---|
| M3b 1–11, text and code | 1–5, 7, 9–11 done, but 7 and 10 brought new wrong sentences (findings 2, 1); 6, 8 in part |
| tables "Deviations", "Blind spots", recomputed | identical |
| README numbers | agree except 1, 3, 5–7 |
| Section 1 main table, error budget, χ² rises | agree |
| flow ℓ = 31 → ∞ (own integration), numbers in 5.3 | agree |
| refits: opposite signs (ξ = 2.6, 3.2), T20b (2.6, 3.0, 3.4) | identical |
| T14: ξ, T_c differences | agree |
| `build_solution.py`, `compare7.py`, `at7.py 1.0`, one `odd_tx` job | reproduce |

## (d) Not checked

Perturbative coefficients, flow equations; spectra beyond one N = 9 job; literature values against the papers; `figures.py`; full reruns of `kside7.py`, `run_all.py`; time stamps of the predictions.
