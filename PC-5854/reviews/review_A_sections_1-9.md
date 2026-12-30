# Referee report A: Sections 1-9 of solution/solution.md

Time stamp (date -u): Wed Dec 30 10:41:52 UTC 2026

Claim refereed: |a| = M, m = 0, all of Theorem A ("M2"); and, by the same text, (1.3), (1.5), (1.6), Theorem B(a) for fixed m != 0.

**Which version.** `solution.md` was edited several times while I was working. My verdicts cover v1 and v3:
- **v1** = sha256 e59f0330... (snapshot `reviews/reviewed_versions/solution_v1_reviewed_by_A_B_C.md`). I refereed this version line by line.
- **v3** = sha256 cf27c20d... (file time 10:41:10 UTC; my copy is `scratch/revA/solution_current_copy3.md`). I diffed Sections 1-9 against v1, read every changed passage and
  re-checked those with mathematical content (Section 2 below). All other text of Sections 1-9 is unchanged. Changes made after v3 are not covered.
- v2 = sha256 cee9a75a... (10:36:05 UTC) is an intermediate version. In Sections 1-9, v3 differs from it only by the new estimate (1.6') and its proof.
- `prior/PC-980/proof.md` (0ed9185f...) did not change. In `target.md` only the line on Prop. 3.11 changed (7c96eeb0... to 4265cc13...).

I did not read the other referees' reports. An earlier draft of this file (10:28 UTC) covered v1 only; this text replaces it.

## 0. Result in brief

No gap in the proofs of Sections 1-9, in either version. One supporting statement in v1 was wrong (P1 below); it is outside the
chain of proof and is corrected in v2. The other remarks concern wording.

- **M2 (m = 0, all of Theorem A, including the new (1.6')): proved, given the PC-980 inputs (I1) and (I2).**
- **(1.3), (1.5), (1.6), (1.6') for fixed m != 0: proved, given the same inputs.** (1.4) for m != 0 is not claimed in Sections 1-9.
- **Theorem B(a):** for m = 0 (rate tau^{-3/2}) proved. For m != 0 Sections 1-9 prove the rate tau^{-1}, which is what v1 claimed. v2 claims tau^{-3/2} for
  every m; for m != 0 that rests on Section 10, which I did not referee.

(I3) is not used in Sections 1-9.

## 1. Verdicts

| Item | Lines v1 | Lines v3 | Verdict |
|---|---|---|---|
| **1. Section 1** | 19-90 | 19-111 | correct in v3; v1 correct after a small repair (P1) |
| - foliation remark | 23-30 | 23-31 | correct: a rise of 6.0226 is needed on [3,4], at most 2.1443 is possible |
| - (1.1), form and conjugate, both signs of m | 32-40 | 33-41 | correct |
| - data norm (1.2) as a data energy of the seed | 42-56 | 43-62 | legitimate; justification repaired in v2 (P1, R1, R2) |
| - Theorem A contains (T1)-(T5) of target.md | 62-79 | 67-96 | correct: J_1 = J+1 for every J >= 0, J_2 = J_3 = J+K, right component on each right side |
| **2. Section 2** | 94-148 | 115-182 | correct |
| - (I1) = (R3) | 117-125 | 147-155 | quoted correctly: A9 per level for N >= N_*; A7, A8(b), B5 per group below; C_2 free; weights comparable. m = 0 with its double threshold **is** covered by B0-B5 (index l+1/2 >= 3/2) |
| - (I2) = Lemma C3 | 127-132 | 157-162 | quoted correctly |
| - (I3), statement and proof | 134-148 | 163-182 | correct in both versions; v2 has the better rate 3/2 for m = 0 (checked, see 2) |
| **3. Section 3** | 152-200 | 185-234 | correct at both ends, both spins: table, (3.1)-(3.3), global gauge, (3.4), (3.5), sphere norms |
| **4. Lemma 4.1** (i)-(iii) | 209-250 | 243-284 | correct, including Re B = 0 (conditional convergence through (4.3)) and the step B -> B+1 |
| - Remark | 252-254 | 286-288 | correct |
| **5. Lemma 5.1** | 268-279 | 302-313 | correct |
| - Proposition 5.2 | 287-319 | 321-353 | correct; powers of N, Lambda^3, M_beta checked for eps = 1/2 and -3/2, core and arms; sum over l converges |
| - Lemma 5.3 | 321-332 | 355-366 | correct |
| **6. Lemma 6.1** | 350-361 | 384-395 | correct; the d_z terms cancel exactly |
| - Lemma 6.2 | 370-388 | 404-422 | correct, not circular (uniform bound, then convergence, then difference quotient; two D-derivatives lost; uniqueness in the class C^1 up to both ends) |
| - Lemma 6.3 | 396-408 | 430-442 | correct |
| - Proposition 6.4 | 410-431 | 444-465 | correct; M_beta <= C for the stated beta |
| - Proposition 6.5 | 433-437 | 467-471 | correct |
| **7. Lemma 7.1** | 443-458 | 477-492 | correct; nothing is assumed at null infinity; the commuted system closes with a <= 2; loss of 2 derivatives |
| - (7.1), Lemma 7.2 | 460-469 | 494-503 | correct; at most two d_X-derivatives of phi |
| - Proposition 7.3 | 471-482 | 505-516 | correct |
| **8. Lemma 8.1** | 488-494 | 522-528 | correct for e in (-1,1) and e = -3/2 |
| - Proposition 8.2 | 496-514 | 530-548 | correct, all bounds, including non-critical ends (n_m), z = 0 at H+, logarithms |
| **9. (9.1)-(9.6)** | 522-549 | 556-583 | correct |
| - Lemma 9.1 | 551-566 | 585-600 | correct term by term, with volume factor and commuted tensors (R6) |
| - 9.3: (1.3) | 568-576 | 602-610 | correct |
| - 9.4: (1.5), (1.6), (1.6') / pointwise bound, Theorem B(a) | 578-579 | 612-615 | correct (R5; Theorem B(a) as stated in Section 0) |
| - 9.5: (1.4), m = 0 | 581-583 | 616-619 | correct |

## 2. Problems and remarks

**P1 (v1 l. 51-53; repaired since v2, v3 l. 51-57). Wrong supporting statement, not serious.** v1 obtained T Psi on Sigma_0 from "the transport equation in the
proof of Proposition 3.11" of the paper. For a != 0 that equation is not a transport equation (ODE). I missed this in my first pass; v2 raised it, and I
then derived it independently (`recheck_v2.py`). The closed self-dual form F_0 = (r-i cos th)^{-2}[(dt-sin^2 th dphi)^dr + i sin th dth^((r^2+1)dphi-dt)],
restricted to Sigma_0, has kernel (r^2+1)d_r + i sin th d_th + (real function of r)Z, and the last coefficient is 1 near H+. This is v2's formula.
- Consequence for Section 1: only uniqueness of upsilon is needed, for "(1.2) depends on the seed data only". The Cauchy-Riemann argument in v2 is correct.
- Consequence for Theorem A: none. It concerns given solutions with finite norm.
- Consequence for the paper: the existence part of its Prop. 3.11 is not proved as printed for arbitrary seeds.

**Re-check of the other mathematical changes.** (1.6') in Theorem A (new in v3; it replaces the pointwise bound on compact r-sets) is correct for every m. For r alphabar at infinity use (8.1) with sigma_I = 1.
For r^2 alpha = O(z)Psi_+ use (8.3): tau^{-1}z^{-1/2} for z >= 1/tau, and z tau^{1/2} <= tau^{-1/2} for z <= 1/tau, which is the factor min(r,1+tau)^{1/2}. The new proof of (I3) for m = 0 is correct: comparison function E, the bound rho <= 1/4 with integral
<= 1 (I get at most 0.017), and P <= (3/2)DE. Numerically |K| exp((3/2)d) = 0.333 on J_omega for l = 1, both spins, omega = 1e-4 to 1e-8. The new sentences on leaves, on
z_3 <= 1/6 and on bounded tau are correct.

**Remarks on wording.** R1-R5 are settled in v2.
- R1 (v1 l. 54-56): "(1.2) is the p = 2 endpoint" holds for r alphabar, not for r^2 alpha, where (1.2) is stronger at infinity. Harmless: the
  conjecture leaves the data energies open.
- R2 (v1 l. 51-53): D^J[r^2 alpha](0) involves all seeds through T-derivatives, as in Theorem 5.1 of the paper.
- R3 (v1 l. 23-30): the printed leaf function is not spacelike at |a| = M, so a corrected one is used. Unavoidable, and the proof is insensitive to it.
- R4 (v1 l. 265-266): z_3 <= 1/3 at infinity was used but not stated.
- R5 (v1 l. 496, 578): Prop. 8.2 is stated for tau >= 1, (1.5), (1.6) for tau >= 0; the case tau <= 1 was not mentioned in 9.4.
- R6 (target.md l. 64-68; v3 l. 577-583): Tbar(s) = r Tbar(r^{-1}s), also for commuted tensors, is a convention. It is justified: read literally, E^1[r alphabar] is
  infinite for every field with non-zero radiation field, and on H+ the readings agree.
- R7 (paper only): (3.27) prints Sigma^{-2} for Sigma^{-1}; (3.38) and (4.2) differ by a factor 2. No effect here.

## 3. What I verified independently, and how

Scripts and logs: `/workspace/scratch/revA/`. All code is mine except the copies in `author_runs/` and `author_runs_v2/`.

1. **Geometry of 9.2** (`geom_check.py`; Levi-Civita connection from the printed metric, 60 digits, 16 random points): frame, chi, omegahat, gamma(e_3), gamma(e_4),
   (9.2)-(9.4) hold to 1e-35 or better.
2. **Equation and normal form** (`sep_normal.py`; starts from Teukolsky's 1973 master equation, not from (3.27)): (2.1) for both spins, eigenvalues of A_0, (3.1), (3.3), (6.2),
   (3.5), Gamma: residuals below 1e-170.
3. **Lemma 9.1** (`lemma91.py`; real commuted tensors, J_1+J_2+J_3 <= 2, m = 0, 1, -1, 2, 100 terms per case, weights and volume factor included): the measured
   powers of z agree in all six cases, no violation.
4. **Propositions 5.2 and 6.4** (`resolv.py`, 330-bit arithmetic, coupled levels, sources that do **not** vanish at the ends; m = 0, 1, 2, both spins, every
   threshold, both signs of h, z from 1e-2 kappa to 1e-1). Quantity: |D^j (h d_omega)^i psi_1| and q|d_z D^j (h d_omega)^i psi_1|, divided by q^{eps} (by 1 at non-critical ends).
   - i <= 3, j = 0, |h| from 1e-1 to 1e-6 (1e-8 for m = 0) (`test_prop64.py`): largest ratio for |h| <= 1e-2 is 0.45 (m = 0), 5.8 (m = 1), 30.7 (m = 2).
   - i <= 2, j <= 2, |h| from 1e-2 to 1e-6 (to 1e-7 for m = 1) (`test_prop64_j.py`): largest ratio 0.45 (m = 0), 7.7 (m = 1), 110 (m = 2).
   - No power growth as h -> 0 in any entry. For m = 0 and 2 the largest ratio is the same at every |h|. For m = 1 the ratios vary slowly: at H+ (s = 1, h < 0, i = j = 0) the d_z ratio is
     1.8, 3.0, 4.4, 5.8, 5.3, 4.8 for |h| = 1e-2, ..., 1e-7. That fits the slow oscillation in log|h| expected from the small near-horizon index nu = 0.384.
   - Control (`nosub_control.py`): without the subtraction (6.4) the ratio at the sigma = 1 end is 3.55, 35.7, 357 for |h| = 1e-2, 1e-4, 1e-6 (m = 0, s = 1); with it 0.434, 0.449, 0.449.
     So the test can detect a failure, and the subtraction is needed.
5. **"C^1 up to both ends" = radiating** (`compare_codes2.py`): `resolv.py` and a Chebyshev collocation of L(omega) without boundary conditions agree to 4e-9 to 5e-7 in six
   cases, and to 1.5e-5 in a seventh (omega = 0.02), which I attribute to resolution.
6. **Proposition 6.5** (`prop65.py`, i <= 2, j = 0): no growth in omega for 0.3 <= |omega| <= 8.
7. **Lemma 8.1** (`lemma81.py`): on the profile (h+z)^e, with closed-form integral, integral/bound lies between 0.69 and 2.0 for tau from 10 to 1e6.
8. **Time domain** (`timedom.py`, `timedom_run.py`, `td_probe.py`; own evolution of 2-3 coupled levels up to both boundaries, data not vanishing at the ends; W in {phi, T phi, D phi}).
   I compared with (8.1)-(8.3) and with tau^{-2} for the right side of Lemma 9.1.
   - m = 0, tau <= 2048: after a transient up to tau about 64 all ratios decrease. An upturn at the last one or two times moves later as the resolution grows (N = 100, 140, 200);
     I read it as resolution error. It is still present at tau = 2048 for N = 200.
   - m = 1, s = -1 at H+, tau from 128 to 1024: sup|W| tau^{-1/2} = 1.30 to 1.26 and the ratio for KW is 0.93 to 0.99. This indicates that the exponents in (8.2), (8.3) are sharp for m != 0.
   - m = 1, 2, s = +1 at H+: some ratios still grow slowly at the end of the run. For m = 1, tau^2 x energy is 4.5e4, 6.8e4, 1.0e5, 1.42e5 at tau = 128, 256, 512, 1024. For m = 2 the ratio for
     d_z D phi is 226, 282, 330, 367 at tau = 512, ..., 4096 (same values for N = 200 and 280). The growth factor falls at each doubling. These runs alone cannot distinguish log^p growth
     from a small power. What excludes a power is item 4, which tests the hypothesis of Lemma 8.1 directly for the same quantities down to |h| = 1e-6 or below, together with the proof.
9. **Author's scripts**: copies of check_A, B, C, D, E, G (v1) and check_I (v2) ran with exit code 0 and "ALL PASS".

By hand: every step in the table of Section 1, in particular (4.2)-(4.4) and the contraction constants, the bound on the source norm and the arm estimate in Prop. 5.2, the flow argument of Lemma 6.2,
the choices of beta in Prop. 6.4, the moving boundary in Lemma 7.1 (spacelike because z^2 - 2 zeta' < 0), the closure of the commuted system, and the integrals in 9.3-9.5.

## 4. Overall verdict

- **Is the m = 0 claim (M2) proved, given the PC-980 inputs? Yes.** (1.3)-(1.6) and (1.6') hold for m = 0 and every J >= 0. So all estimates of Conjecture 5.6 at |a| = M hold for m = 0,
  with energy decay tau^{-2} log^p instead of tau^{-1+eta}.
- **Is the m != 0 part of Theorem A treated in Sections 1-9 proved? Yes**: (1.3), (1.5), (1.6), (1.6') for each fixed m, with constants depending on m.
- No further change to Sections 1-9 is required in v3.

Everything rests on (R3) of PC-980: if it failed, Prop. 5.2 and all that follows would fail. PC-980's own table (its l. 22) records it as "proved with gaps, all routine", later
written out in its Appendix A. I took it as given.

## 5. Not checked

- The proofs of the PC-980 lemmas. I read the statements, and A7, A8, B0-B5 far enough to see that m = 0 is covered. My numerics test (R3) only indirectly.
- Sections 10-13 in any version, hence (1.4) and the rate tau^{-3/2} in Theorem B(a) for m != 0, and Theorem B(b), (c).
- The paper's derivation of (3.27) from Maxwell's equations: I relied on Teukolsky's equation and on the author's check_A. In P1, the statement that upsilon *exists* only for compatible seeds: plausible, not used, not proved by me.
- Uniformity in m or in a: not claimed.
- Lemmas 7.1, 7.2 and the limit in Prop. 7.3 were checked by hand only.
- Numerics cover |m| <= 2 and at most 5 coupled levels (2 or 3 in most runs). They are evidence, not proof; the step to all levels rests on the hand check of the powers of N.
