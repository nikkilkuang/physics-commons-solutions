# Review of Part 5 (the harmonic N = 4096), round 1

**Verdict: PASSED AFTER MINOR FIXES.** The fixes have since been made. I checked the revised version (section 4): it PASSES.

Theorem 5.1 follows from the certified inequalities (C1)-(C8), and those inequalities are the ones the proof needs. I found one real bug: `possq` in `exterior.py` returns a wrong
enclosure. As shipped, certificate (C1) is therefore not rigorous. The repair is one line. I made it in a copy and reran the affected stages. All 7284 boxes are still accepted
and no printed number changes. The other findings are a latent `nan` problem, one wrongly rounded number and a few missing sentences.

Reviewed version: `part5_N4096.md` with sha256 46e607cd..., all hashes in `scratch/review_part5/out/sha256_reviewed.txt`. Parts 1-4 were being edited by someone else during the review.
Part 5 and `arb/` did not change until this report was first saved (04:12). Sections 1-3 refer to that version. Section 4 covers the revised one.
My scripts are in `/workspace/scratch/review_part5/own/`, their outputs in `/workspace/scratch/review_part5/out/`.

## 1. Table of items

"Hand" = re-derived by me. "Num" = tested with my own code, which starts from the metric typed in from hep-th/0612005 and imports nothing from the author for the reference values,
except the archived data (frame, matrix L, packets).
These tests are floating-point samples (double, long double or 50-60 digits), not proofs.

### Mathematics

| Item | Result | Basis |
|---|---|---|
| Lemma 5.2, (5.1), no boundary term at the horizon | OK | Hand. Num: both sides agree to 3e-9 (s=1) and 6e-13 (s=2) for regular tensors that do not vanish at j=1, l=3 (`t_ibp3.py`, long double; in double precision s=1 agrees only to 4e-6, because of rounding near the horizon) |
| (A1) | OK | Hand. Num: exact pointwise minimum over the derivatives of v is above the bracket at 310 points, for s=1,2 and l=3, 30, 4096 (`t_A1.py`) |
| (A3) | OK | Hand. Num: identity and the bound of B_X for s=1 only (`t_A3.py`) |
| (5.2) | OK | Hand. Num: agrees with a Christoffel evaluation to 6e-15 at 5 points (`t_misc.py`) |
| Exact data of 5.2 (F_1, F_12, F_2, omega, L^2, P, A, B) | OK | Hand (P, A, B, scalings). Num: through the comparison of the program values. Pickles rebuilt from source are identical to the shipped ones; positivity script rerun |
| (5.3), (5.4) | OK | Hand. Num: P, r, K_0^2, D_1, D_2 and the bound agree to 3e-12 at 40 points, down to distance 1e-9 from edges and infinity (`t_scaled.py`) |
| (5.5) | OK | Hand (Gauss, Codazzi, vacuum trace, 1+4+4 positions). Num: the true norm of Riem is at most 0.34 of the bound at the sample points of all leaves (`check_leaves.py`) |
| (5.6), (5.7), (5.8) | OK | Hand. Num: M, B_i, C_i, Z_0, P agree to 2e-13 at 5 points, both ranks, with matrices built directly from -Box - 2 Riem (`refop.py`, `t_misc.py`) |
| Real structure, sigma acts as f -> conj(f) on tensors | OK | Hand |
| 5.4, first tensor harmonic | OK | Hand, including the estimate with -2 eps in all cases (also when the overlap (r,g) is small) |
| 5.4, higher tensor harmonics (all j >= 2) | OK | Hand. The convex combination in Z_0 and the sign of the C C^T term are right |
| 5.4, covectors (all j >= 1) | OK | Hand |
| J_1, J_2 and their inverses | OK | Hand. Num: per box (`t_boxes.py`) |
| Prop. 5.3, density and Fatou, cutoff identity, active direction | OK | Hand. Num: in a trial space of 64 functions per component, supported in D, the smallest quotient is 0.133 (s=2, j=1), 0.264 (s=1, j=1), 0.418 (s=2, j=2), against c_M = 0.05 (`t_prop53.py`) |
| Concavity in a, monotonicity in l, m, C_i, K_0, e | OK | Hand. Num: minimum of T_i on a fine grid of s_D and a is 0.0061, certified 0.0052; larger for j=2, 3, 6 (`t_join.py`) |
| 5.6, items 1 and 2; (5.11) | OK | Hand |
| (5.12) and the signs | OK | Hand. Num: d_N = -0.0687 at sigma=0.54, +0.0099 at 0.555, +0.0777 at 0.57, the same with 675 and with 1365 basis functions (`t_dN.py`, `t_dN12.py`) |
| Remark on the scale k_t | OK, but incomplete | See finding 5 |
| Definition of t_* | small gap | See finding 4 |

### Are (C1)-(C8) what the proof needs?

Yes. I checked each use.

* (C1) covers s_D >= 0.999999 and all t in [t_* - 0.57/N, t_*]. The proof needs s_D >= 1 and t in I. The step to all l >= N and to s=1 is correct.
* (C2) and (C3) cover closed D and all of I in one parameter ball, both ranks, with and without Z_0. This gives every j.
* (C2) also gives H_i > alpha_i, which Young's inequality needs.
* (C5) covers 1/2 <= s_D <= 1, both ranks. (C6) uses only the constants of (C2)-(C5) and the fixed parameters.
* gamma >= eta and the oscillator gap > eta are checked in the `join` stage. lambda + eta l_N(u) > 0 follows from (C7).
* I found nothing that is used but not certified, except the points in findings 4 and 5.

### Code

| Item | Result |
|---|---|
| `ringpoly.py`, `ringadm.py` | OK. Exact divisions with zero remainder; rebuild takes 0.5 s |
| `arbring.py`: second-order form in t, variable S | OK. S^2 terms go into the constant ball. No violation at S = -1, 1 and random S |
| `tm.py`: products, dropped terms, reciprocals, derivatives | OK. 12960 containment tests with the true geometry and 300 random models, no violation |
| `exterior.py` | **Bug in `possq`**, finding 1. Everything else OK |
| Half-range for even monomials | OK. Applied only if both exponents are even |
| `run_exterior.py`: coverage | OK. Accepted leaves plus cells inside {s_D < 0.999999} tile the rectangle, all 16 pieces (exact rational check) |
| `nan` in comparisons | OK in `run_exterior`, `merge`, `join`. Not in `run_overlap.overlap`, finding 2 |
| `interior.py`, `slots.py` | OK |
| LDL^T, radii charged by the Frobenius norm | OK. Floating point only proposes the shift. 800 random perturbations, no violation |
| Corners argument for affine matrices | OK (lambda_min concave, lambda_max convex) |
| `run_overlap.py`: inverse Gram matrix, unscaling by (R_0/d_0)^2 | OK. The inverse formula D^-1 Gram(Q^-1) D^-1 is right; the upper end of the factor is used |
| `residual.py`: vector models, Gaussian mass, commutator, erfc bound, moments | OK. The remainder of `TV` is a bound of the sup of the Euclidean norm, and `times`, `left`, `sup` respect that |
| 1.875 and 5.7736 | OK. The maxima are 15/8 and 10/sqrt(3) = 5.77350 |
| `contact.py` | OK. My Newton iteration from the raw metric gives t_* = 0.94585054079704846320613925 |
| `certify_4096.py` | OK. Rerun with 8 processes: all PROVED lines are identical to the shipped output |

### Attempts to violate the certified bounds

| Quantity | Certified | Constant used | True extremum (my code) |
|---|---|---|---|
| loss/(l P), s_D >= 0.999999 | < 0.499881 | 0.5 | 0.3370 |
| P-hat | > 5.630e-5 | - | 6.184e-5 |
| lambda_min tensors, with / without Z_0 | > -0.327988 / -0.327684 | -0.3285 | -0.326366 / -0.326300 |
| lambda_min covectors, with / without Z_0 | > -0.056428 / -0.056448 | -0.0570 | -0.055508 / -0.055530 |
| N(P - V_alpha) | > 0.37062 | 0.3700 | 0.371438 |
| H_1; H_2 | (0.829169, 1.174266); (0.968325, 1.003937) | (0.829, 1.175); (0.968, 1.0045) | (0.829178, 1.174258); (0.968325, 1.003922) |
| J_1 | (0.703088, 1.458327) | (0.7020, 1.4600) | (0.703202, 1.458118) |
| J_2 | (0.045703, 8.868461) | (0.0456, 8.9000) | (0.045708, 8.864773) |
| norm of C_1; C_2 | < 2.3124; 4.8144 | 2.330; 4.830 | 1.8911; 3.6162 |
| K_0; loss e | < 0.41490; 0.96754 | 0.4220; 0.9750 | 0.40415; 0.92545 |
| norm of E at sigma = 0.54; 0.57 | < 0.001134; 0.001170 | 0.00125 | 0.000454; 0.000440 |
| l_N(u) | > 0.98194 | 0.98 | 0.99976 (with my choice of the cutoff) |

I evaluated (C1) at about 700 000 points: uniform, near all edges and corners, near infinity, and on the boundary of D, at t_*, t_1, t_2 and one value between.
I also compared every accepted leaf with 24 sample values, and the interior and overlap bounds box by box. There was no violation.
Sampled loss ratios above 0.3370 (up to 0.348) occur only in 17 leaves that are cut by the boundary of D. Finer sampling of the leaves near D gave at most 0.331 at points with s_D >= 0.999999 (`out/t_ratio.txt`).

## 2. Findings, by severity

**1. Bug: `possq` in `exterior.py` (line 32-33) does not enclose z^2 when z contains 0. Must be fixed.**
The code uses `l = abs(z).lower()`. In python-flint, `abs` of a ball containing 0 can have a negative lower end. For z = [-2, 4] this gives l = -2, and `possq` returns [4, 16] instead of [0, 16].

* The lower end matters in one place: `Pg = possq(k[0]) + possq(k[1]) - possq(kn)`, whose lower end is a lower bound of P-hat. There a number that is too large is used as a lower bound.
  (It also enters the upper bound `Phi` of P-hat, which no certificate uses.)
  All other uses (K_0, r, D_1, D_2, K_1, k(n)) take only the upper end, which is correct. So (C5) is not affected.
* It happens in the shipped run. In 368 of the 7284 accepted boxes the enclosure of k[0]^2 or k[1]^2 is wrong. In 64 of these the P-hat bound changes with the repair, by at most 3.3e-4 (relative). In the other 304 the shipped bound is bit-identical to the repaired one (`out/possq_count.txt`).
  In the 64 boxes the sampled true minimum is at least 1.44 times the shipped bound (`out/possq_count2.txt`), and a search over 16097 dyadic boxes found none where the shipped bound is false (`out/possq_demo.txt`).
  Correction: the first saved version of this report said 247 boxes. That number was wrong. It counted relative changes above 1e-9, and 215 of those are harmless differences in the rounding of k(n)^2.
  But the sentence in 5.8 that a box is accepted "only if every comparison is certainly true" is not correct as the code stands.
* Repair: `m = z.abs_upper(); l = z.abs_lower(); return hull(l*l, m*m)`.
* With the repair: 7284 accepted, 482 rejected, minimum of P-hat 5.6301e-5, maximal ratio 0.4998804, `overlap` unchanged (`out/possq_effect.txt`, `out/certify_fixed.txt`). The certificate should be rerun and the output file replaced.

**2. Latent flaw: `max(..., key=float)` can hide a `nan` and ignores ties.**
In `run_overlap.overlap` the maximum over rows is taken with `max(..., key=float)`. If a row other than the first is `nan`, Python skips it and the check can still print PROVED.

* It did not happen: all 128 loss rows and all 32 J rows are finite (`out/t_nan.txt`).
* The same construction in `lammax_affine` and `opnorm` compares rounded floats, so it can pick a value too small by about 1e-16 (relative). The margins are far larger.
* Repair: fold with `arb.max` and require `is_finite()` for every entry.

**3. Wrongly rounded number: "< 0.49988" (5.2 and first row of the results table).**
The largest certified ratio is 0.49988041, so the statement "< 0.49988" is not proved. Write "< 0.49989". The proof uses 1/2 and is not affected.
The cause is that `run_exterior.py` prints with `%.6f` and `certify_4096.py` with `str(9, radius=False)`, which round to nearest. Print bounds with outward rounding. All other numbers quoted in Part 5 are rounded in the safe direction.

**4. Small gap: the t_* of Part 5 is not shown to be the t_* of (S5).**
The Krawczyk test proves a unique zero of (P, P_x, P_j) in a small box. To identify it with the contact of (S5) one must know that z_* lies in that box. This is not said, and `certify_4096.py` runs only the box of radius 1e-25.

* The theorem does not need the identification.
* Repair: in Part 5 let t_* denote the certified zero. Then I lies in (0, t_*) for the t_* of (S5), because t_2 < 0.94572 < 0.94585. In addition (C1) and (C2) prove P_t > 0 at all free points for t in I.

**5. Missing sentences in the remark on the scale.**
The transport formulas for r_N, l_N and d_N are correct (re-derived). Two things are not said:

* (H_N), E_t and "regular" are defined only for the metric with kappa = 1. Define the encoding for g_t^(1/u) as the one transported by Phi.
* (H_N) asks for continuity of r_N and l_N in t. After the rescaling they depend on t, through s(t) and Phi. Say that both are smooth in t.

**6. Minor points.**

* 5.8: "K_0 and e ... multiplied by (R_0/d_0)^2". For K_0 it is the square that is multiplied. The code is right.
* `certify_4096.py` reads cached pickles. Add a stage that rebuilds them; it takes half a second.
* `check` stops the run by `assert`, which `python -O` removes. Use an explicit exception.
* 5.8: say that the Taylor-model argument is applied for each fixed S, because the constant ball contains a term that depends on S.
* Docstrings: `interior.py` refers to section 5.2 (should be 5.3), `residual.py` to 5.5 (should be 5.7).

## 3. What I could not check or did not do

* I did not write a second rigorous (interval) implementation. My numerical tests are samples. That the bounds hold on whole boxes rests on my reading of the code and on Arb, FLINT and python-flint being correct.
* The column "prior certificate", the statements about the prior package and the origin of the archived data: I did not open that package. The proof does not use them.
* (S1)-(S5) and Theorems 1.3, 1.6, 1.7 were used as given, as instructed. I reran only the positivity script and checked 2 Omega_phi = Omega_psi numerically.
* (A3) was tested numerically only for s=1. For s=2 I checked the algebra by hand.
* d_N was computed with functions localised near D, not on the whole manifold. The packet is of size about e^-15 at the edge of D, so I expect no visible difference, but I did not bound it.
* The density and Fatou step of Prop. 5.3 and the uniform equivalence of norms were checked by reading only.
* There is no step of Part 5 that I could not follow.

## 4. The revised version

After this report was first saved, `arb/` and Part 5 were revised. I read the complete diff of text and code. The hashes of the state I checked are in `out/sha256_revised.txt` (`part5_N4096.md`: f8dbf484...).

| Finding | State |
|---|---|
| 1, `possq` | Repaired as proposed. The accepted boxes are the same 7284 |
| 2, `nan` and ties | Repaired. The new helper `fold` uses `arb.max` and `arb.min` and stops on an entry that is not finite |
| 3, rounding | Text corrected. Bounds are now printed with outward rounding, see the remark below |
| 4, t_* | Repaired by a proof that the certified zero is the t_* of (S5) |
| 5, scale | Both sentences added, correct |
| 6, minor points | All done |

* **Rerun.** `certify_4096.py` with 8 processes from a copy: all stages pass, and all PROVED lines agree with the new shipped output (`out/certify_v2.txt`). Later `ringpoly.py` and `ringadm.py` were changed once more. Only the way the cache file is written differs, and the cached polynomials are byte-identical. I reran the stages `polynomials`, `contact` and `join` with them (`out/certify_v3_short.txt`). The three point checks of the author also pass.
* **New argument for t_* (5.8, `contact.unique_on_D`): OK.** I re-derived it. The start rectangle contains D, and the 178 positive boxes and the 8 boxes inside the Krawczyk box tile it (both checked with exact rationals). P from the raw metric is positive at 2136 sample points of the 178 boxes. Negative controls, run with my copy of the subdivision loop: it fails, as it should, if the box is shifted by 3e-4 in x or if t = 0.94586 > t_*. The Krawczyk test also fails on the shifted box (`out/t_v2.txt`).
* **"Tests by the reviewer" (5.8)** describes my tests correctly. They are floating-point samples.
* **New remark, cosmetic.** `_dec` in `arbring.py` adds a safety margin of 1e-30, but Python's `decimal` works with 28 digits by default, so the margin is lost. `up(0.5 + 1e-33)` gives 0.500000000. Of the 31 numbers printed this way, three lie beyond the end of their own enclosure, by less than 1e-38: 0.00350000000 (twice) and 0.0537651106 (`out/t_printed.txt`). In all three cases the printed decimal is the exact value, so no printed statement is false, and no comparison uses these strings. Repair: compute inside `decimal.localcontext()` with `prec = 60`.

The limits of section 3 apply to the revised version too.
