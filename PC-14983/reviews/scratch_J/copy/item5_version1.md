<!-- For referee R11. VERSION 1 (PRELIMINARY), 2026-12-30 20:40 UTC. Two things in example (b) are still running and will be in the final version of this file (its first line will then say FINAL):
     the value for n=8 of the sequence ln(1/ε'_n) of (b), and for (b) the test "for ε=−ε_1 both separatrices keep their walks". Everything else is final. The old item 5 (figures) becomes item 6.
     Programs: solution/code/run_sparkling.py, local_model.py, hidden_pair.py, taylor.py; second program: verify_sparkling.py (needs python-flint). Logs and data: solution/code/sp_a.log, sp_a.json (final), sp_b.log (growing), tri_d0.05_l1.5_1_1.7.log
     (limit (3.2) for this d); logs of the second program: /tmp/vs/va_*.log (will be stored as solution/code/verify_sparkling.log). -->

5. *Numerical illustration of Propositions 5 and 6 (not part of the proof).* `code/run_sparkling.py` computes a point α_0 of Σ as in item 4 and follows w and w'. Then it keeps E_1,…,E_4, breaks E by a gap ε on the section I→S_1 (sign as in Proposition 6) and computes the values ε_n and ε'_n for which w, resp. w', is a connection after n turns along γ, resp. γ'. Examples, both with l=(3/2,1,17/10): (a) the field of item 4, η=30; (b) the family of item 3 with its c, R_1, R_2, hence with terms of higher degree, for d=0.05, near a point of 𝐓' with triangles of size 0.1 (found by `code/local_model.py`), η=60. The computation uses 620 and 800 bits; the residuals of the nine gaps are 10^{−179} and 10^{−231}. In both cases w follows the walk of γ and, in reversed time, w' the one of γ' for all computed turns. For each value found, w (w') passes S_1 (S_2) on different sides for ε_n(1±10^{−6}) (for ε'_n(1±10^{−6})); for ε=−ε_1 both separatrices keep their walks during the first four turns, as they should. In the approximation ln(1/𝒫(s))=λ ln(1/s)+const the differences of successive values ln(1/ε_n) form a geometric progression with ratio λ(γ), those of ln(1/ε'_n) one with ratio λ(γ')^{−1}; this is what one sees:

| example | sequence | values for n=1,2,… | ratios of successive differences | λ(γ), resp. λ(γ')^{−1}, at α_0 |
|---|---|---|---|---|
| (a) | ln(1/ε_n) | 26.51, 44.07, 77.91, 143.11, 268.73 | 1.9267, 1.9267, 1.9267 | 1.9267 |
|  | ln(1/ε'_n) | 22.89, 29.47, 38.18, 49.70, 64.96, 85.15, 111.88, 147.25, 194.07, 256.04 | 1.3236, 1.3238, 1.3236, 1.3236, 1.3236, 1.3236, 1.3236, 1.3236 | 1.3236 |
| (b) | ln(1/ε_n) | 49.10, 83.38, 152.30, 290.87 | 2.0106, 2.0106 | 2.0106 |
|  | ln(1/ε'_n) | 48.79, 61.49, 79.54, 105.20, 141.66, 193.50, 267.18 | 1.4214, 1.4214, 1.4214, 1.4214, 1.4214 | 1.4214 |

The exponents at α_0 give φ(α_0)=2.3395 in (a), where A_1/A_2=2.3396, and 1.9862 in (b), where the limit from (3.2) for this d is 1.9865 (it tends to A_1/A_2 only for d→0). (The numbers ν, ν' themselves have the ratio φ only in the limit ln ln(1/ε)→∞, which is approached very slowly.) A second, independent program (`code/verify_sparkling.py`: other arithmetic, own integrator, own treatment of the saddles and separatrices) confirmed the point α_0, the two exponents and the change of side at the values ε_1, ε_2, ε_3, ε'_1, ε'_2, ε'_4 of (a).

