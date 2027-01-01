# Referee report M2-2 (PC-013158)

Reviewed: `reviews/frozen_M2_2/`. My view was formed before I read report M2-1 and the response. My programs and outputs: `reviews/scratch_M2_2/my/`.

## Verdict

- **Verdict: passed after the corrections listed below.** My own extrapolation, without Ashkin–Teller (AT) corrections, reproduces c, x_σ, x_p, x_t and x_t/4x_p to .4 % or better at ξ = .1, .4, 1.0, to .7 % at 1.8 and 2.4 % at 2.6. No new spectra are needed and no conclusion changes, but Section 1 cannot stay as written (findings 1–3).
- **Claim type "partial result (numerical evidence, no proof)": correct.** No FATAL finding.

Section 1: "compatible with (A)–(D) at all 16 fugacities" is supported (weakly at ξ = .02 and ξ ≥ 2.6). The description of level 2 is wrong (1); the bullet on what the test cannot see is too narrow (2). Section 10: the labels are right, except for the operator list (8) and the central value of ξ* (4).

## Findings

**1. MAJOR – Level 2 is not a "plain least-squares fit" in which "the priors play no role".** (Section 1 item 2; line 262; line 337 "level 2 shows what is left without it"; `checks4.py`, `minfree`)
The reason given is that the assumed error 3·10⁻⁷ is "far below the residuals". T3 contradicts it: for "17+" the rms is 2.7, 1.5, 2.1, 1.3·10⁻⁷ at ξ = .1, .15, 1.0, 1.4, and for ξ ≥ .8 there are 35 parameters for 37 data (32 at ξ = 3.2). I repeated all fits with the priors really switched off (data error 3·10⁻⁸, amplitude widths ×20) and the same error rule. For ξ ≤ .6 nothing relevant changes. For ξ ≥ .8:

| ξ | quantity | quoted | priors off |
|---|---|---|---|
| 1.0 | c | .99990(6) | .9994(6) |
| .8 | x_σ | .12493(8) | .12501(17) |
| 1.0 | x_σ | .12496(12) | .12506(20) |
| 2.2 | x_σ | .1238(20) | .1249(32) |
| 2.6 | x_σ | .121(7) | .123(11) |
| 3.2 | x_σ | .09(4) | .10(12) |

At ξ = 1.0 the fit "14+" alone gives c = .99944(7), eight scatter errors from 1. x_t/4x_p moves by at most 1.2 quoted errors. Everything stays compatible with AT within 1.3 errors.
*Fix:* rerun level 2 as real least squares without "17+" for ξ ≥ .8, or call it a weak-prior fit and include the prior dependence in the error.

**2. MAJOR – The blind spots are larger than stated.** (Section 1, line 77; Section 6.3, line 407)
The text warns only about x_t at ξ ≥ 2.2. For violations ∝ (ℓ/20)^−.3, T11 shows:
- x_σ + .001: χ² 6→11 (ξ = 1.4), 8→9 (1.8), 12→13 (2.2). About 5·10⁻⁴ is returned, i.e. 9, 3 and 2 times the quoted level-3 errors.
- x_t + .01 at ξ = 1.8: χ² 8→19 for 59 data. Returned: .7 % in the ratio; quoted error .08 %.
- c + .01 at ξ = 1.8: χ² 8→11. Returned: .0065; quoted error .0008.

*Fix:* say "x_σ from ξ ≈ 1.4, x_t and c from ξ ≈ 1.8", also beside the ".007–.08 %" of line 76.

**3. MAJOR – Level-1 x_t disagrees with level 3 at two points; not mentioned.** (T2 against Section 1; line 51)
ξ = .2: 1.2662(34) against 1.27856(3), −3.6 errors. ξ = .4: 1.0963(15) against 1.09986(2), −2.3 errors. The sentence "level 1: … 0 by more than two" covers only x_σ, the ratio and c; in the ratio the shift is hidden by the error of x_p. x_t is one of the quantities under review. Level 3 is right here: my temperature slopes give 1.279(2) and 1.099(1). So the level-1 errors of x_t are too small on the KT side.
*Fix:* report it and enlarge these errors.

**4. MINOR – The end point does not follow from the stated criterion.** (Section 7.2, T13)
w = √2g with the tabulated w(20), g(20) at ξ = 3.4, 3.5 gives ξ* = 3.484, not 3.5003; ξ = 3.5 is already on the runaway side (.0178 < √2·.0169 = .0239). `endpoint4.py`, `inside`, follows the flow for only 60 e-folds; with 4000 I get 3.4854. The five variations I checked all shift by −.015; "without plaq" becomes 3.438, just outside 3.50(5).
*Fix:* ξ* = 3.48(5), T* = .314(2).

**5. MINOR – "Data at ξ = 3.4, 3.5 are described as well as at 3.0, 3.2" is not true for the reference fit.** (line 443)
The table below it has χ² = 30/59, 32/54, 40/54, 47/54; for ℓ ≥ 11 it is 73, 101, 146, 176. It holds for ℓ ≥ 16. The author's log (`log.md`, line 97, outside the package) also records a joint fit in which imposing AT with these two points costs 70 for 32 constraints, cause unclear, and an earlier version with x_t/4x_p = .992(3) at ξ = 3.2. Section 9 should mention both.

**6. MINOR – A blind prediction is in the package but not in the text.** (`data/blind`, `predict4.py`)
N = 22 at ξ = .3, .6, .8: rms pull .71, largest 2.43 (x_t, ξ = .6); rms error 4.1·10⁻⁷, against 5.3·10⁻⁸ for a polynomial in 1/N. *Fix:* one sentence in Section 9.

**7. MINOR – Ingredients of the fits that the text does not state.**
- The γ²g term of x_t is exponentiated (`theory.py`, `EXPO`); Section 4.3 gives the linear form. With the linear form x_t/4x_p becomes .9999, .9987, .9965, .985(7) at ξ = 2.2, 2.6, 3.0, 3.2 (reference 1.0006, 1.0008, 1.0007, .998), χ² +2 to +7. This is within the quoted errors but belongs among the variations.
- Priors of the main couplings (`at4.py`, line 175): x_p, g, u centred on earlier fits; γ ±.1 for ξ ≤ .2.
- The cap `.24·tanh` on the level repulsion.
- Level 1: the values of the exponents use x_p from the level-3 fit (`light1`).

**8. MINOR – The operator list is not complete up to dimension 6.** (Section 4.1)
(6,0) satisfies the rule and has dimension 36x_p = 5.9–4.8 for ξ = 2.2–3.2. It is harmless: with natural size it changes the ratio by ≤ 3·10⁻⁵. I found no other omission. *Fix:* add it to the exceptions.

**9. MINOR – Literature comparison is selective.** (Section 8)
Omitted from Alet et al.: T* = 0.29(2), and their table entry .6635 at ξ = 0, which is 3.6·10⁻³ above the .65986(3) of Section 7.1 (18 times their ±.0002).

**10. MINOR – Small items.**
- Line 258: minima with Δln E = −24.8 are called "of comparable evidence"; level 1 uses a limit of 10.
- "Four versions" are three at ξ = 3.0, 3.2 ("17" failed). T3 lists runaway fits at ξ = 3.2 (x_p = .03125; .12(24)) without a flag.
- Line 163: for x_p > .366 (ξ ≤ .05), ℓ^−(1/x_p−2) is slower than ℓ^−2x_p.
- T5: w₃₃ jumps from −261(51) to +183(62) between ξ = .4 and .6; comment on it.
- README: 21 variations, text: 22. "log 10:51" and report M2-1 are cited but not in the package.

## Verified independently

**Transfer matrices** (own Python and C code from the model definition). All levels compared agree with the stored ones to 10⁻⁹ or better: row L = 8, 14 (ξ = 1.0), L = 10 (ξ = 3.0); diagonal N = 8 (ξ = 1.0), N = 10 (ξ = .2), N = 14 (ξ = .4). Example, L = 14: ln Λ₀ = 15.045462233250, x = .121600150, .134485894, .220550537, .875499863; stored: the same digits.

**Extrapolation** (plain least squares, no priors, subsets of the correction exponents, T_c free, both geometries, ℓ ≥ 11; errors = spread over models):

| ξ | x_σ | x_p | x_t | x_t/4x_p | c | theirs (3): x_p, x_t |
|---|---|---|---|---|---|---|
| .1 | .1247(8) | .3605(31) | 1.4422(6) | 1.000(8) | .9999(1) | .36189, 1.44756 |
| .4 | .12498(3) | .27493(7) | 1.0998 | 1.00003(25) | .9998 | .274964, 1.09986 |
| 1.0 | .1248(7) | .2176(11) | .8733(8) | 1.004(5) | .9989(6) | .217813, .87127 |
| 1.8 | .1248(17) | .1789(24) | .718 | 1.003(13) | .993(3) | .17893, .71595 |
| 2.6 | .124(4) | .150(5) | .592 | .99(4) | .976 | .1509, .604 |

My errors are too small for x_t at ξ = .1, 1.0 (ℓ ≥ 14: 1.4442(14), .8716) and for c at ξ ≥ 1.8 (1.000 only if ℓ^−2x_p is included). x_t from temperature slopes: 1.279, 1.099, .997, .872, .713, .592 at ξ = .2, .4, .6, 1.0, 1.8, 2.6; 4x_p = 1.2786, 1.0999, .9976, .8713, .716, .604.

**Theory** (hand, computer algebra, own sums): quasi-primary O, u₁, spin-4 eigenvalues and contact terms, S_j(O) of the ground state, x_t and x_plaq at three x_p in both geometries (8 digits, including the sign change), sources −5/4, −5/24, −9/2, C_σ, slope ratio 2^{8x_p−1}, spin selection rules. All correct.

**Reproduction:** `build.sh`, `at4.py` (ξ = .4, 1.0) and `build_solution.py` work in a separate copy; `solution.md` and `tables.md` come out byte-identical.

## Statistical logic: which errors I would sign

- **Level 1:** yes, except x_t (finding 3).
- **Level 2:** yes for ξ ≤ .6; for ξ ≥ .8 only after finding 1.
- **Level 3:** only as "if all corrections are those of the AT line, with natural size". None of 64 deviations exceeds one error, so these are theory allowances, not standard deviations. Not circular in the strict sense: constant violations are returned completely.

**Alternatives to AT.**
- Without computed corrections, a constant .5–1 % violation of x_t = 4x_p is excluded only for ξ ≈ .4–1.0.
- With them (priors off, "14+"), x_t = 1.01·4x_p raises the residual ×33, 19, 17, 3.2 at ξ = .8, 1.0, 1.4, 1.8; 1.005 raises it ×17, 9, 8, 1.5. So .5 % is not excluded at ξ = 1.8.
- A ratio drifting to 1.01 for ξ ≥ 2.2 fits as well as AT at level 2 (T10: residual ×1.05–1.3), and at level 3 if it decays slowly with ℓ (T11).

## Points of report M2-1

All 17 are dealt with in the text. Three return in a new form: failed fits dropped silently (level 2, finding 10), the prediction test (6), conclusions narrower than the injection table (2).

## Not checked

- E3, E4, F, H and the cross-term tables beyond their stored test outputs; S_j for σ and polarization.
- Spectra for N, L ≥ 16 by independent code.
- Level-2 "17+" with priors off at ξ = .2, 1.8–3.2: not converged; it does not affect the table in finding 1.
- Values digitised from figures; novelty claim.

## Notes on my run

- Compiling my C code wrote two entries to the compiler cache in the home directory, outside its working folder, because I had not set the cache variables. I left them there.
- For some minutes three threads were busy instead of two.
- `log.md` was not on my list of files; I used it only in finding 5.
