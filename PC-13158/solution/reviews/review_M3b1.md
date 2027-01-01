# Review M3b1: Sections 3, 6.5 (test without a fit), 4.3 (level crossing), 7.1 (ξ = 0)

## (a) Verdict
No FATAL error: the numbers reproduce with my own code, the level crossing is real and its shift S is correct, and T_KT = .6599 is right. The test without a fit is not trivial, but it is blind to the largest part of x_t − 4x_p in the data, and its "3·10⁻⁴" is the spread of two one-power extrapolations, not a resolution. Several explanations, some digits and one record need correction.

## (b) Findings
**FATAL:** none.

**MAJOR 1. Section 3: R tests the pair means, not (B).** x_t = 4x_p + d, x̃_t = 4x̃_p − d gives R = 1 for every d, and the data contain such a d: at T_×, N = 21, the energy level itself has x_t/4x_p = 1.0078 / 1.022 / 1.046 / 1.080 at ξ = 1 / 1.8 / 2.6 / 3.4 (partner .996 / .982 / .959 / .930). That d → 0 is theory. The bold sentence says "for the pair means"; the next paragraph ("(A), (B) and (D) are visible") drops it.
*Fix:* keep the qualifier and show the splitting (local power 1.48 / .96 / .62 at ξ = 1 / 1.8 / 2.6; 16x_p − 2 = 1.48 / .86 / .42). For x_t/4x_p itself the free-power limit is 1.0001 (ξ = .6), 1.0002 (1), 1.001 (1.4), 1.003 (1.8), 1.013 (2.6).

**MAJOR 2. Section 3: 3·10⁻⁴ is too strong.** R − 1 is .002 at N = 21, and both limits assume one power, although your theory has slow terms (γ²ℓ^(−2x_p), g²). R₀ + aN⁻² + bN^(−2x_p) fits to 10⁻⁵ or better with R₀ = 1.0003–1.0005 (ξ = 1), 1.0007–1.0010 (1.8), .998–.9995 (2.6).
*Fix:* quote 5·10⁻⁴, 10⁻³, 2·10⁻³, or state the assumption.

*What escapes the test:* an antisymmetric d; slow terms below these limits; anything that starts beyond N ≈ 21. R ≈ 1 needs only the n² law of a planar rotor with weak fourfold anisotropy, not criticality.

**MINOR 3. `crossing7.py`, `control2.py`: odd-N levels are continued linearly in T** over up to 6·10⁻⁴. With spectra recomputed at T_× (N ≤ 17), R rises by 2·10⁻⁴ at ξ = 2.6 (limits 1.0002 / 1.0004) and 5–8·10⁻⁴ at 3.4–3.5; no effect for ξ ≤ 1. Section 6.5, N = 9/13/17, should read 1.0182/1.0130/1.0106 (ξ = 4), 1.0372/1.0354/1.0381 (6), 1.0579/1.0684/1.0848 (8).
*Fix:* compute odd N at T_×.

**MINOR 4. Section 6.5: no fair control.** At ξ = 6, 8 x_p = .083, .062 already excludes the line, yet R is only 4–8 % off. At ξ = 4, beyond the end point, R tends to 1.007, not "towards 1", smoothly continuing 1.003 at 3.5.
*Fix:* say that the test does not see the end point.

**MINOR 5. Section 3, T_×.** At T_c(fit) x_p and x̃_p differ by .4 / 6 / 12 % (ξ = 1 / 2.6 / 3.5, N = 21), decaying roughly as N^(−2x_p). T_× → T_c holds for any such difference and does not support the AT line. Free-power limits miss T_c(fit) by −94, −57, −16·10⁻⁶ at ξ = .001, .005, .02; the text mentions only ξ ≥ .1.
*Fix:* state both.

**MINOR 6. Section 4.3, text.**
- M is not simply a spin-4 element: that would give M_row = −M_diag. It is the ξ = 0 lattice splitting in a rotated basis (below). "62 times" is the zero of M_row near L = 21.
- The ratio of derivatives changes sign at ψ ≈ 30°, where the lower level is still 93 % energy level; that is not the exchange.
- S "at most 1·10⁻²": the table has 1.29·10⁻².
- `efscan.txt` is cited without its result: error × 100 gives x_t/4x_p = .9998(6) instead of .99976(8). The latter and .99980(6) at ξ = .005 are 3σ below 1 (posterior errors): comment.

**MINOR 7. Section 7.1: stale fit.** The frozen data contain L = 20 and N = 19, `kt0.txt` does not. Rerun: T_c = .659913(44), χ² = 3.1/39, instead of .659899(16), 3.5/32. Without odd N the fit does not fix T_c (.665(4)), so it is no independent confirmation.
*Fix:* rerun; do not quote .65990(2).

### Level crossing: answers
*Picture right.* gap²(T) from the scans gives, without a model, the angle χ between the vector (δ, 2M) and its T-derivative. At ξ = .001 cos χ runs from +1.00 (N ≤ 10) to about −½ (L ≥ 20, slightly extrapolated). SU(2) predicts −½ for M = 0 (my derivation, leading order).

*S is fixed by the data.* At ξ = 0 winding conservation forces (δ, 2M) parallel to its T-derivative, i.e. to 120°, so |M| = (√3/4)·gap(ξ = 0, T_KT). This parameter-free M agrees with your fit within 1 % for N = 12–20 and gives the same S (table). Nineteen other fit forms stay within 1.5 of your errors in the diagonal geometry.

*Hidden assumption:* only δ → 0 at x_p = ½, i.e. x_t = 2 at the KT end. A free offset gives δ = .0006(6) to .0015(8) and changes S by less than 10⁻⁴. No circularity for ξ > 0.

## (c) Own checks
| quantity | author | mine |
|---|---|---|
| raw spectra, dense matrices from scratch (L = 6; N = 6, 7) | – | agree to 10⁻⁹ |
| R(21), ξ = .3/.6/1/1.8 | .99387/1.00054/1.00208/1.00211 | same |
| R(21), ξ = 2.6/3.4, with curvature | 1.00245/1.00474 | 1.00260/1.00520 |
| M [10⁻⁵], N = 12/16/18/20; L = 22 | 910/477/365/288; +8 | from ξ = 0: 910/474/362/287; −10 |
| S [10⁻⁵], ξ = .001, N = 16/18/20 | 523(24)/332(21)/210(18) | from ξ = 0: 535/320/210; angle: 528/333/208 |
| S, ξ = .001, L = 16/18/20 | 47(11)/11(7)/2(2) | 50/9/1; 52/10/1 |
| S, ξ = .005, N = 16/18/20 | 121(11)/63(7)/36(5) | 122/64/36; 128/69/40 |
| T_×(ξ = 0), N = 15/17/19 | .659922/.659915/– | .659921/.659916/.659912 (new N = 20) |
| T_KT | .65989, .65986 | **.65990(1)**; with 1/N .65988 |
| slopes dx_p/dT : dx̃_p/dT, N = 9 → 17 | – | −1.80 → −1.90 (triplet: −2) |
| (3x_p + x_plaq)/4 = ½, N⁻² | .6567 | .6567; with N = 19 .6569; row strips .6561–.6567 |

*ξ = 0:* the criterion is correct; fair error 1–2·10⁻⁵. Even sizes alone (exact crossing of the two lowest energy-sector levels at ξ = 0) give .6587–.6601 and exclude .6566. Your explanation of .6566 is plausible, since the extrapolated value drifts upwards (.6558, .6561, .6564, .6567, .6569), but the agreement to 10⁻⁴ is accidental; use row strips, as in the paper.

## (d) Not checked
`at7.py`, `theory.py` and their coefficients (only `kt0.py` rerun); arXiv:0908.0120 itself (that it used row strips and which extrapolation is my assumption from your text); averages of x_σ and c (program rerun only); exact odd-N spectra at T_× for N = 19, 21 (curvature extrapolated); the orbifold derivation of the partner levels. Scripts and new spectra: `reviews/scratch_M3b1/mine/`.
