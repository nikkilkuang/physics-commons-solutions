# Round 5, referee H: the new numerical test and the 18 edits

`l.` means a line of the frozen text `/workspace/reviews/solution_as_reviewed_round5.md`. My scripts and outputs are in `/workspace/reviews/scratch_h/` (list in Section 10).

**Version of the test.** I reviewed the folder `evidence_kerr_solver` as it was at 06:25. A copy is in `scratch_h/copy_ref/`, checksums in `scratch_h/snapshot_sha256.txt`. `README l.` and the line numbers of the scripts refer to this copy. At 07:40, while I was finishing, the author replaced the folder by a newer version, which already cites this report. Sections 1–7 are about the version of 06:25. Section 8 says what I checked of the newer one, and each finding says whether it is repaired there.

## 1. Verdicts

**The numerical test.** Its numbers are right and reproducible, and it supports what Section 11 claims for axisymmetric data. The discrete problem is the one of the text, up to small changes that are nearly all disclosed. With my own formulas and my own differentiation I confirm the vacuum data of case V, its two Kerr ends, the charges, and (4.1). There is no FATAL or MAJOR finding. Three limits of the test should be stated:

* The charges say nothing about the solver. They come out right even without the correction w (F1).
* Cases J and A have an extra symmetry, so only two of the four components of y occur in them (F2).
* No output would reveal an error in the terms of `P_0^*` that contain div Y (planted errors P3 and P7). My own adjointness test shows that `kerr_solver.py` has no such error.

The newer version of the folder computes the same data. Its README and its selftest repair all three points. The first two are still open in the frozen text (l.880–884).

**The edits.** Edit 17 is the paragraph about the test. Of the other 17, 13 are true and fit the text. Edits 13 and 18 omit a hypothesis and are false as written (F3). Edit 3 is true only with the sign convention of Section 2.3 (F4). Edit 5 has a small slip (F8).

**Effect on the proof: none**, for every finding below. F3, F4 and F8 are wording in the text. The others concern the evidence paragraph and the README, which are not part of the proof (l.12–13).

## 2. The code against the text

*Verified by reading*

* Ψ is (2.1). `P_0^*` is (CD 2.4) term by term, in `kerr_solver.py` and in `galerkin.py`.
* w = ψ²Φ_φT_0y with the right powers of φ in both slots. The base data are interpolated in (g,P), as in Section 3.
* The projection is orthogonal to e_1 = (−βη,N) and e_2 = (−η,0) in L²_ψ(`g_*`). The charges are (2.11), with the measure of the corrected metric, as in Lemma 4.3. The iteration is that of A.4.
* Differences from the text: x(r) is analytic (disclosed); the trial functions vanish for x < 0.04 (disclosed); χ is only C⁵ (said only in the script).
* Ψ(b) is *set* to 0 for r ≤ 5 and r ≥ 10 (`kerr_solver.py` l.391), which is right because b is exact Kerr there. `check_export.py` and my check compute it from the data instead.

*Tested*

* `P_0^*` is the adjoint of the linearized constraints: relative difference 4e-13, on Kerr and on a non-vacuum background with tr K ≠ 0. I linearized my own constraint formulas with a complex step.

*Is anything true by construction?*

| Output | Could a wrong solver make it fail? |
|---|---|
| second charge | No. For axisymmetric data it is 𝗃_out − 𝗃_in for every w |
| first charge | No, up to O(ε), by Lemma 2.1 (F1) |
| (4.1) at the nodes | Yes. The solver only makes the residual orthogonal to the 10982 trial functions; that it equals c_1e_1 + c_2e_2 at each of the 55726 nodes is not built in. With w = 0 the relative deviation is 31, not 2e-4. At points that are not quadrature points it is as small as at the nodes. But an error in `P_0^*` does not show here as long as the iteration converges (P2, P4) |
| contraction factor proportional to ε | Yes. It compares the two codes, but only on the fields that occur (F2) |
| `P_0^*` e_a = 0 | Yes, but both KIDs have div Y = 0 |
| case V, largest \|Ψ\| | Yes. This is a real end-to-end test |

## 3. Planted errors

I planted 23 errors, each in its own copy, and ran them on the author's fine mesh.

* *factor*: second correction divided by the first. *KID*: largest |`P_0^*` e_a|. *(4.1)*: largest relative deviation for 1.95 < r < 21.4. *distance*: last line of `check_export.py`, outer end.
* The unchanged code gives in case A: factor 2.3e-5, KID 4e-12, charges (−0.9999966, 0.6000000), (4.1) 2.0e-4. In case V: |Ψ| 1.47e-9, (m−1)/s² = 5.4802, distance 9e-13.

| Planted error | Cases run | What changes | Detected? |
|---|---|---|---|
| P1 sign of 2NK in `P_0^*` | A | no convergence, KID 1.8 | yes |
| P2 Ricci term of `P_0^*` × 0.9 | A, V | factor 2.2e-2, KID 0.88. Charges, (4.1) (6.9e-4) and the result of V look fine | yes, by factor and KID only |
| **P3 (div Y)K dropped from `P_0^*`** | A, V | A: nothing. V: nothing beyond rounding | **no** |
| P4 2N K·K dropped from `P_0^*` | A | factor 6.3e-3, KID 0.73. The rest looks fine | yes, by factor and KID only |
| **P5 = P3 in both codes** | A | nothing | **no** |
| P6 tr K term of `P_0^*` doubled | A | nothing (tr `K_*` = 0, so harmless) | no |
| **P7 −2(div Y)g replaced by −1.8(div Y)g, a principal term** | A, V | A: nothing. V: slower convergence (fifth correction 2.8e-6 instead of 3.9e-8), same result | **no output fails** |
| P8 (K·∇Y)g × 0.5 in `P_0^*` | A, V | factor 5.0e-3, KID 0.36. The rest looks fine | yes, by factor and KID only |
| P9 = P2 in both codes | A | factor 7.3e-3, KID 0.88 | yes |
| C1 second charge doubled | A, J, V | A: 1.2. J, V: nothing | only in A |
| C2 first charge doubled | A, V | A: −2.0. V: nothing | only in A |
| C3 sign of β in the first charge | A, V | A: −0.99938, which is 6ε off instead of 0.03ε. V: nothing | weakly |
| C4 measure of `g_*` instead of g′ in the charges | A | 4e-6 and 2.5e-6 (an O(ε) change, harmless) | no |
| M1 \|K\|² × 0.9 in Ψ | A, V | A: charge +1.47. V: \|Ψ\| 1.9e-5 | yes |
| M2 ∇tr K × 0.5 in Ψ | A, V | **A: nothing.** V: \|Ψ\| 2.6e-8, factor near 0.5 at the end; `check_export.py` 2.8e-5; selftest 0.8 | yes, but not in A |
| M3 a quadratic term dropped in the formula for Ψ(b+w) − Ψ(b) | J (ε = 1e-2), V | solver output looks fine (1.47e-9; 5.4976). `check_export.py` 3.9e-9; selftest 6.5e-3 | yes, by the selftest |
| O1 outer mass 1 − 1.1ε | J | charge −1.1 | yes |
| O2 outer K_zφ × 1.5, so the outer end is not vacuum | J, V | J: charges fine, (4.1) 1.4. V: \|Ψ\| 2.2e-7, distance 7e-6 | yes, not by the charges |
| O3 mass used differs from mass reported | V | solver output looks fine ("5.2193"). Distance 3.9e-5 | only by `check_export.py` |
| G1 sign of β in the projection | A | (4.1) 1.5 | yes, by (4.1) only |
| W1 wrong power of φ in w | A | divergence | yes |
| B1 inner mass 1.001 | A | charge −11 | yes |
| S1 the same error in the Ricci formula of both codes | A | KID 52, charge −178. First line of the selftest 1.6e-4; its comparison with reviewer A's code still prints 3.6e-15 | yes, but not by that comparison (F5) |

The gap that matters is the terms with div Y (P3, P5, P7): they vanish in cases J and A and hardly matter in V. My adjointness test catches P1–P4, P7 and P8, and P6 on the background with tr K ≠ 0. The selftest of the newer version catches all of P1–P9 (Section 8).

## 4. Independent check of case V

I re-ran V with EXPORT and used only g_ij and K_ij at the nodes.

* *Constraints:* R by reduction along ∂_φ, and a second time from the Riemann tensor. The momentum constraint in the density form (2.2).
* *Differentiation:* least-squares polynomials on windows that cross the element boundaries, so a jump between elements would show. `check_export.py` differentiates only inside elements.
* *Validation:* against 40-digit values for a random metric (largest error 2.5e-8, typically 1e-11).

Results:

* **Vacuum: confirmed.** The largest |Ψ| is 1.47e-9, at 5 < r < 5.5. In 5.5 < r < 9.5 it is 1.1e-9, against 2.79e-4 for the base data. In the rest of 1.9 < r < 21.8 it is at most 1.0e-9, near my rounding level. Closer to the ends rounding hides everything below 3e-8 (r < 1.9), 8e-9 (21.8 < r < 21.9) and 7e-7 (r > 21.9).
* **Kerr ends: confirmed.** Read off from the data, not from the labels in the file: m = 1 to 2e-16 on the first 20 radial nodes; m − 1 = 2.19209278e-5 (spread 6e-15) on the last 20; m·a = 0.600000000000 on both.
* **Not a Kerr slice in disguise: confirmed.** 6(tr Q³)²/(tr Q²)³ − 1, with Q = E + iB, vanishes on every slice of Kerr. It is below 1e-11 for exact Kerr. For the corrected data it reaches 1.0 in 5.5 < r < 9.5, 1e-4 in 2 < r < 5 and 1e-2 in 10 < r < 21. The two end masses differ as well.
* **Cases J and A** at ε = 1e-2, also from nodal values: my charges are (−0.9996585, 0) and (−0.9996596, 0.6000000); the code prints −0.9996552 and −0.9996562. (4.1) holds to 2.1e-4 for 3 < r < 21.4 and 1.0e-3 for 2.2 < r < 3, where my rounding errors take over.

Further tests:

* (4.1) converges under refinement: the largest deviation for 1.95 < r < 21.4 is 5.3e-4, 2.1e-4, 7.8e-5 for h = 0.7, 0.6, 0.5. With x_min = 0.03 the unresolved zones at the two edges shrink. This confirms the explanation in l.882–883.
* The script says that the iteration fails with the C⁴ function x(r) of `galerkin.py`. True. The cause is resolution, not the method: with a C^∞ x(r) that equals the distance near the boundary, as in Section 3, it is also bad at h = 0.6, but at h = 0.05 (l ≤ 2) the factor is 3e-5 and the charge −1.0000033. In those runs (4.1) is not resolved pointwise.
* Six random axisymmetric perturbations with all components (coarse mesh): the mass goes up each time, (m−1)/s² between 7.8 and 67.6.

## 5. The numbers

I re-ran all eight commands. Every stored output is reproduced exactly, apart from the timings. (The stored coarse output is older than the last change of the script, but it is reproduced too.)

Every number in l.880–884 agrees with the outputs. So does every number in the README, except "3 digits or better" in README l.33 (F9).

## 6. Findings

F3, F4 and F8 are about the text only. I did not look at any newer version of the text.

**F1, MINOR, l.880–882, README l.30. The charges are not evidence for Proposition 4.2.** With w = 0 they are (−0.9999911, 0) in case J. With random coefficients of the same norm they are (−0.99861, 0). So their agreement with Lemma 6.1, and between the coarse and the fine mesh, tests Lemmas 2.1 and 6.1 and the normalization only. *Repair:* add "The charges test Lemmas 2.1 and 6.1, not the solver: with w = 0 they are (−0.9999911, 0)." *Status:* repaired in the newer README; open in the text.

**F2, MINOR, l.880–883, README l.8–9 and l.48. Cases J and A run in a smaller class than stated, and one sentence of the README is false.** Their data are invariant under (t,φ) → (−t,−φ). So Y^r = Y^z = 0 (the coefficients are exactly 0), J_r = J_z = 0 and tr K = 0. "The iteration contracts only if both belong to the same operator" is false: it contracts with P2, P4 and P8, and with P3 and P7 the factor in case A does not even change. *Repair:*
* Say in both places that only N and Y^φ occur in cases J and A, and all four components only in case V.
* Replace the README sentence by "The factor is proportional to ε only if both agree on the fields that occur." The docstring of `kerr_solver.py` (l.11–13) needs the same qualification.
* Add an adjointness test to `selftest.py`. `scratch_h/adjoint_test.py` can be used.
* Optional: quote (4.1) for V before the mass is adjusted. For 1.95 < r < 21.4 I find a relative deviation of at most 6e-2 (median at most 4e-3), in absolute size 1.5e-9.

*Status:* all repaired in the newer README, docstring and selftest; the first point is open in the text.

**F3, MINOR, l.644 and l.935 (edits 13 and 18). "The Corollary excludes every J that is determined by the data at S" is false as written.** J = 0 is determined by the data at S. (1.1) then reads m² ≥ 9/10, which holds for these data (l.642). The Corollary itself (l.66–67) has the missing hypothesis. *Repair:* "every J that is determined by the data at S and equals |J_KN| on cross-sections of Kerr–Newman horizons". The rest of the paragraph is true.

**F4, MINOR (wording), l.76–77 (edit 3). "Minus its … angular momentum" needs the sign of Section 2.3.** By (5.2) the wave with s = +1 moves in the direction −∂_φ. So its usual angular momentum is negative, while its second entry in q is +1. With the usual sign a wave therefore enters the second charge with *plus* its angular momentum. The statement about the energy, and the conclusion (a positive multiple of (1,0)), are correct. *Repair:* "(angular momentum with the sign of Section 2.3)".

**F5, MINOR, README l.46, `selftest.py` l.2 and l.33, docstring of `kerr_solver.py`; also l.881 and README l.7. The two codes are not independent in the geometry.** The routines for the inverse metric, the Christoffel symbols, the Ricci tensor and the covariant derivatives are the same as in reviewer A's `ts.py`, up to names and brackets. So the selftest comparison cannot see an error in them (S1). It does test the formula for Ψ (M1, M2). *Repair:* say that these routines are shared, and drop "independent" for this comparison. `check_export.py` and my formulas do not use them. *Status:* repaired in the newer README, docstring and selftest; l.881 is open.

**F6, MINOR, README l.30. "On the coarse mesh the errors are larger" understates it.** There the relative deviation in (4.1) reaches 7.1 for 1.95 < r < 2 and 1.8 for 21.4 < r < 21.8, so (4.1) is not resolved in these zones. *Repair:* give these numbers, or use h = 0.7 and h = 0.5 at x_min = 0.04 for the comparison. *Status:* repaired; the newer README does both.

**F7, MINOR, l.884, README l.48. The list of what is not tested is incomplete.** *Repair:* add "Also not tested: sources near the inner edge (tube 1 is at r = 1.8036, where ψ⁻² is about e^760; the trial functions vanish for r < 1.8446), items 2 and 4 of Proposition 4.2, and a C^∞ cut-off (χ is C⁵ here)." *Status:* repaired in the newer README; l.884 is open.

**F8, TYPO, l.191 (edit 5).** The pair (g′,P′) occurs in the *statement* of Lemma 4.3 (l.354), not in its proof. *Repair:* "in Lemmas 4.1 and 4.3 and their proofs".

**F9, TYPO, README.**
* l.33: for ε = 1e-2 the two numbers are 4202.11 and 4211.44, which differ by 0.2 %. *Repair:* "to 4 digits for ε = 10⁻⁴ and to 0.2 % for ε = 10⁻²".
* l.32: the decay is seen down to x = 0.06. At x = 0.05 several printed values rise again. *Repair:* add "for x ≥ 0.06".
* l.41: "rounding errors elsewhere" covers only 1.95 < r < 21.8, without the six elements that contain a zone limit (215 of 298 elements in all). My check covers these six. *Repair:* say so.

*Status:* all three repaired in the newer README.

**Suggestion, l.883–884.** Before the mass is adjusted, the largest |Ψ| is already 3.56e-8, exactly the size of the KID part ψ²(c_1e_1 + c_2e_2). The adjustment removes that part and leaves 1.5e-9. Saying this would show what the last step itself does. The newer README has these numbers; the text does not.

## 7. The edits

All verdicts here are by reading or by an argument.

| Edit | Verdict |
|---|---|
| 1 | true, except that I could not check "four rounds" |
| 2, 4, 6, 7, 9, 11, 12, 16 | true. No leftover of I_ε, or of x_0 in the old meaning |
| 3 (l.76) | F4 |
| 5 (l.191) | F8, otherwise true |
| 8 (l.347, "For small δ the bound above gives") | true. The constant in the bound does not depend on b, Ψ(`b_*`) = 0, and Ψ is Lipschitz from C⁵ to C³ near `b_*`, so ‖y_j‖ ≤ R_1/2 for small δ. Since ‖y_j′ − y_j‖ → 0, both y_j′ and y(b) lie in the ball where (4.2) holds |
| 10 (l.532–533) | both sentences are true. χ, x and 𝒞 are fixed in Section 3 without reference to ℓ, and 𝒞 contains both tubes for every ℓ ≤ 10⁻³. The choices in Section 10 concern only the exact Kerr part M_− ∪ S ∪ {r < r_a} |
| 13 (l.644), 18 (l.935) | F3. The sentence about the angular momentum of the designated end is true |
| 14 (l.655) | true. The changes of Sections 8 and 10 have disjoint supports |
| 15 (l.675) | true. The bounds on ε in Sections 3, 6 and 7 concern only {r ≥ r_a} |
| 17 (l.880–884) | numbers and statements true; see F1, F2, F5, F7 |

Two statements around the numbers that you asked about:

* *"The sign one expects" (l.884)* is fair. An axisymmetric packet has p·∂_φ = 0, so its Killing energy is positive. My six random perturbations agree, and so does the inequality for axisymmetric vacuum data cited at l.927. It is not proved; the README says so, Section 11 does not.
* *The comparison with (A.12)* (README l.32 only) is correct for r-derivatives and x ≥ 0.06.

## 8. The newer version of the folder

I worked from a snapshot taken at 07:41 (`scratch_h/copy_new/`).

*Compared by reading*

* `check_export.py`, `galerkin.py` and `ts.py` are unchanged. The default computation in `kerr_solver.py` is unchanged. New are an option for another function x(r) (XBEND), runs without correction, (4.1) for case V before the mass is adjusted, and two parts of the selftest.
* Every number in the newer README agrees with the outputs in the folder. What it says about this review is accurate.

*Tested*

* Three of its commands (J without correction; V with s = 0.002 on the meshes h = 0.7 and h = 0.6) reproduce the stored outputs exactly, apart from the timings. The exported data of case V are identical, bit for bit, to those of Section 4. So that check holds for the newer version too.
* Part (iii) of the new selftest compares `P_0^*` with the linearization of Ψ. It gives at most 2.4e-14. With each of the errors P1–P9 planted it gives at least 1.4e-3, so it catches all nine, including the four that nothing caught before.
* Part (iv) compares the matrix of `galerkin.py` with the integral of |T_0y|² for each of the four components of y. It gives at most 7e-16. This was a gap for Y^r and Y^z in the older version.
* The Taylor coefficients of the new x(r) agree with its closed formula to 1e-12.

*Not checked:* the runs with XBEND and the finest run of case V, which take up to 4 minutes. I only compared their stored outputs with the README. For h = 0.7 and h = 0.5 in case J, my own runs of the older version gave the same numbers.

## 9. Not checked

* Non-axisymmetric data and the waves.
* (4.1) for x below about 0.09, where it is not resolved.
* `galerkin.py` for azimuthal numbers other than 0.
* The README's remark on an earlier, faulty version of the script; the other evidence folders; `run.sh`.
* The rest of the document beyond the edits and their surroundings.

Several of my runs took longer than the suggested minute, the longest 267 s.

## 10. Files in `/workspace/reviews/scratch_h/`

| Files | Content |
|---|---|
| `copy_ref/`, `copy_new/`, `snapshot_sha256.txt` | the version I reviewed, the newer version, checksums |
| `rerun/out_*.txt` | the eight re-runs |
| `own_check.py`, `own_check_lsq.py`, `own_check_validate.py`; `rerun/own_check_V*.txt`, `own_check_validate.txt` | independent check of case V |
| `adjoint_test.py`, `adjoint_test.txt` | adjointness of `P_0^*` |
| `planted/<name>/` | the 23 planted errors with their outputs; `diff -r copy_ref planted/<name>` shows each change |
| `exp1.txt` | charges with w = 0 and with wrong w; (4.1) at other points |
| `exp2.txt`, `exp6.txt` | case V before and after the mass is adjusted |
| `exp2_pert.txt` | six random perturbations |
| `exp3.txt`, `exp5_x.txt` | refinement; other functions x(r) |
| `exp4.txt` | my charges and (4.1) for cases J and A |
| `planted_new/<name>/selftest.txt`, `rerun_new/` | the newer version: selftest with P1–P9 planted, three re-runs |
