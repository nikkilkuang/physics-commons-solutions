*Header note for this submission.* This is the run's plan `plan.md`, unchanged below the line, in its final state (all items done). It was written at 08:27Z and updated during the run; `log.md` records the changes. "PC-980" means Physics Commons #8644, and `prior/PC-980/` its materials. Folders it names that are not in `verify/` (`scratch/`, `sources/`) are not included.

---

# Plan — PC-005854, |a| = M case of Conjecture 5.6 (Benomio–Teixeira da Costa, arXiv:2512.08917v1)

## Target (exact statement: solution/target.md, copied with equation numbers)

Fix m in Z, |a| = M. For every solution of the modified Maxwell system (3.32)-(3.37) from seed data (Def. 3.7) on
Sigma_0 supported on azimuthal mode m (Rem. 3.9), for 0 < eta < 1 and U = r^2 alpha, r alphabar:
- (T1) boundedness  E^{J1}[U](tau) <= C D_bdd^{J2}[U](0);
- (T2) decay        E^{J1}[U](tau) <= C (1+tau)^{-1+eta} D_dec^{J3}[U](0);
- (T3) horizon flux E_{H+}[r^2 alpha](tau, infinity) <= C (1+tau)^{-2+eta} D_dec^{J3}[r^2 alpha](0);
- (T4) on S^2_{tau,r+}: |nabla T(r^2 alpha)|^2 + |T(r^2 alpha)|^2 <= C (1+tau)^{-1+eta} D_dec[r^2 alpha](0);
- (T5) the same for Tbar(r alphabar);
- (T6) behaviour on H+: m != 0: alpha decays, alphabar can grow like tau^{1/2}; m = 0: alphabar decays, a transverse
  derivative does not.
Here E^J = E^J_0 (Sec. 4.1). D^J are "J-th order energy quantities depending only on the seed data" (not specified further).

## Route (one route for all m)

Units M = a = 1, x = r-1, kappa_h = 2 omega - m, kappa_inf = omega.
Observation: in the gauge regular at an end (z = x at H+, z = 1/x at scri+) the separated equation is, at BOTH ends,
  D^2 psi + 2b D psi - 2i kappa d_z psi + [c0 - lambda + c1 z + c2 z^2] psi = f,  D = z d_z,  b = 1/2 - sigma - 2i omega,
with sigma = s at H+ and sigma = -s at scri+. So one end lemma serves both ends.

## Checklist
Status: [ ] open / [w] written, not reviewed / [x] done / [f] failed (reason). R = needs independent review.
Last change of the marks: 2026-12-30 14:34 UTC (S15; see log.md). All items are done; none is open.

- [x] S0. target.md: statement + numbers; reading of "Tbar(r alphabar)"; map of PC-980 estimates; novelty check. (M1)
- [x] S1. Normal form at both ends, by computer algebra; relation to the paper's components, gauge and foliation. (routine)
- [x] S2. Inputs from PC-980, stated precisely and used as cited:
      (I1) per-level real Green bound (R3) via Lemmas A8, A9, A7, B5; (I2) Lemma C3: real-axis synthesis = forward
      solution for smooth compactly supported sources, each spin; (I3) (R16)-(R17), decay through the forbidden interval.
      Independent numerical test of (I1) for m = 0, 1, 2, up to |kappa| ~ 1e-6.
- [x] S3. (review A: correct) [solution.md sec. 4; route a] Arm estimate (0 <= z <= |kappa|/T) in the regular gauge, up to and including the horizon. NEW. (R)
- [x] S4. (review A: correct) [sec. 5, 6.4; route a] Basic radial estimate on the whole line = S3 + (I1); subtraction of the constant at sigma = +1 ends. NEW. (R)
- [x] S5. (review A: correct) [sec. 6; route a] Scaling commutator S = kappa d_kappa + z d_z: conormal regularity of the transform near thresholds. NEW. (R)
- [x] S6. (review A: correct) [sec. 7; route a] Representation of the solution for sources reaching H+ and scri+ (truncate the SOURCE, not the data). NEW. (R)
- [x] S7. (reviews A, B: correct) [sec. 8, 9.3-9.5, 10] Fourier inversion: pointwise bounds uniform up to H+; then T1-T5. NEW. (R)
- [x] S8. (review A: correct) [sec. 9.1, 9.2] Translation from spin-weighted scalars to the tensorial energies E^J, all J, both ends. (R)
- [x] S9. (review C: correct; the stronger formula (1.7) with its constant: review D, correct) [sec. 11; route a] m != 0: lower bound tau^{1/2} for alphabar (principal level exists for every m != 0). NEW. (R)
- [x] S10. (reviews C, D: rate, charge and limit correct; existence of data with Q != 0 repaired with explicit data after C; review F (12:03): Prop. 12.1, (12.1), charge, limit and data (12.2) correct) [sec. 12] m = 0: decay of alphabar on H+ and the conserved charge (non-decay of the transverse derivative). (R)
- [x] S11. Independent time-domain numerics (2+1 Teukolsky, compactified) for rates; not part of the proof. Done: evolve.py, test_rates, test_energies,
      test_profile, test_pointwise, test_alpha_rate, test_growth, test_growth_constant, test_charge (time side), test_conormal, test_forbidden (frequency side), and end to end with
      actual Maxwell data: test_growth_maxwell (m = 1, 2), test_charge_data (m = 0); for whole spaces of data: test_all_data (Theorem A and the rates on H+), test_growth_functional (Lemma 11.1 and (1.7)); results in log.md. All rates of
      Theorems A, B are confirmed; no contradiction found.
- [x] S12. Fresh-context reviews; fix; claim.
      (a) [x] reviews A (sec. 1-9 = M2), B (sec. 10), C (sec. 11-12) of the first version: done; no gap in A, B; one small gap in C (existence of data with Q != 0).
          [x] review D of the second version (growth formula, m = 0 rate, (I3)): no wrong step; one missing sentence and the minor remarks applied (scratch/v4/apply_v5a.py, apply_v5b.py);
              (R16)-(R17) of PC-980 are no longer an input, they are proved in Section 2.
      (b) [x] second version and all repairs merged into solution.md (explicit data with Q != 0, verified by check_I_data.py; Prop. 3.11 of [BT] no longer used).
      (c) [x] one more fresh-context review of the whole merged text. [x] E (sections 1-10, Theorem A, B(a), fidelity to the conjecture; text scratch/v3/solution_v3.md): no gap, no
          wrong statement, no correction needed, given the PC-980 inputs. [x] F (sections 11-13, examples, README, normalizations; text
          scratch/v3/solution_v4.md): no gap, no false mathematical step; five small fixes applied. [x] G: fresh review of all changes after version 4, README, target.md and the wording of the claim (text scratch/v3/solution_v5.md): passed (reviews/review_G_last_changes.md).
      (d) [x] claim changed to "full solution" (README, status.json) after G had passed.
- [x] S13. Behaviour of ᾱ on H⁺ for all data of Theorem A (m ≠ 0): before this step (1.7) was proved for data compactly supported in r > r₊ only. R.
      Route 1 (time box 2 h): error estimate for the integral in (11.2) with the cut-offs of (5.1), Lipschitz in ω up to x ≍ |d| (Lemma 11.1). Written, tested numerically (m = 1, 2, 3; also as a bound over a whole space of data), reviewed by H (reviews/review_H_growth_all_data.md), merged.
      Route 2: approximation by compactly supported data; needs the same uniform error bound, so no gain. Route 3: only the weaker statement limsup τ^{−1/2}‖rᾱ‖ > 0 outside a proper subspace, which follows from (1.7) by linearity (remark of G).
      If H finds a gap that I cannot close: keep the present text and use route 3.

- [x] S14. Tested range of the input (I1). Found after S13: the numerical test of (I1) covered only levels k <= 8 above the lowest one and |omega| <= 4, and Section 2 did not say so. New test
      test_kernel_large.py (|omega| <= 60, levels up to 150 above the lowest one; N ~ 10^3; N from 1.03*10^4 to 1.4*10^4; levels at the top of the potential barrier; small lambda/N^2): (I1) holds with
      ratios that decrease like 1/N. Section 2, Section 13 and the README now state the range; beyond it (I1) rests on the proof in PC-980 (Lemma A9 for N >= N_*, N_* not explicit there).
      Also corrected: test_conormal.py (round-off near the thresholds) and test_rates.py (grid at tau = 1024); no result changed.

- [x] S15. Mode stability in the cases used (new Section 14). Before this step the chain of proofs rested on Theorems 4.1 and 4.2 of arXiv:1910.02854 (through PC-980, Lemmas A7 and C3), and Section 13 had to say that their proof was not checked. R (box 3 h).
      Route 1: own proof for exactly these cases (|s| = 1, |a| = M; real omega with real lambda; Im omega > 0 with eigenvalues of A(omega) or of its compressions), method of Section 3 of that paper with a simpler normalization. Written (scratch/v9/sec14.md), script check_J_modestability.py passes, read by reviewer I (reviews/review_I_mode_stability.md), merged.
      Route 2: keep the citation and describe the check of the published proof (done: right for our cases, misprints without effect). Route 3: keep Section 13 as it is. If I finds a gap that I cannot close: route 2.

## Non-routine steps: alternative routes and time boxes

S3/S4 (estimates up to the horizon), box 5 h:
  a) first-order a-priori estimate for d_z psi and d_z^2 psi in the regular gauge (preferred: no contour, no Borel sums);
  b) subtract a two-term Taylor polynomial and use absolutely convergent kernel integrals (as PC-980 Sec. 5);
  c) explicit Whittaker/confluent representation at bounded index plus coercivity at large index.
S5 (frequency regularity), box 4 h:
  a) commute with S (exact cancellation of the singular term -2i kappa d_z);
  b) differentiate PC-980 (R5)-(R9) and extend to x -> 0;
  c) L^2 route: one derivative and interpolation; enough for the 1-eta rates.
S6 (representation), box 3 h:
  a) truncate the source in x, domination by |kappa|^{-1/2}, Borel + non-stationary phase for the limit;
  b) PC-980 (R15) at r >= M+delta + sub-exponential growth near the ends + local analyticity of each angular level;
  c) PC-980 Sec. 5 particular solution with the factor (2 omega - m)^2.
S9 (growth), box 4 h:
  a) real-axis asymptotics of the transform at kappa -> 0+ and a duality argument (o(tau^{1/2}) is contradictory);
  b) the same on kappa in i R+ (PC-980 B2-B4 hold in the closed half-disk), Abelian argument;
  c) full late-time asymptotics with the log-periodic amplitude.

## Fallbacks
m = 0 only (S10 + T1-T5); or m != 0 with an explicit extra hypothesis.

## Obstructions found so far
- Truncating the DATA near H+ and passing to the limit in frequency space fails: the transform is of size eps^{-3/2} for
  |kappa| < eps, so there is no dominating function. Hence S6a truncates the source instead.
- PC-980's final theorem alone is not enough for T3: rate tau^{-1} at r = M+delta only gives alpha ~ tau^{-1} on H+,
  that is flux tau^{-1}, not tau^{-2+eta}. Frequency regularity near omega = m/2 is needed (S5).
- For m != 0 the threshold omega = 0 must be treated better than (I1) alone for T3 (it would give tau^{-1} on H+): use (I3).
