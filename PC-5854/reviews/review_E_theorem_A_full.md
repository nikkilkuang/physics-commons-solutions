# Referee report E: Theorem A and Theorem B(a), Sections 1 to 10

- Text reviewed: `/workspace/scratch/v3/solution_v3.md`, 880 lines, scope lines 1-695.
  sha256 `1d4c9915ef4076a3d487e06c11dca01da2dd17ef01d5a22539c24d974c241fbc` (same value at the start and at the end).
- Target used: `/workspace/solution/target.md`, sha256 `398c383ac930002d4261520ef0bae8b01892fa64090abce5e98d4b2e90870802`. This file was
  changed by someone else while I worked; I re-read it. Only the escaping of `|` in a table of its Section 3 differed.
- Time: work from 10:43 UTC, report finished 11:24 UTC, 30 December 2026. Own scripts and logs: `/workspace/scratch/revE/`.

## 1. Verdict

**No gap and no wrong statement found in scope. No correction of substance is needed.** I read every line of 1-695 twice, the second time
from the start again, and redid the estimates by hand. This holds given the PC-980 inputs, whose internal proofs I did not re-check (Section 6).

## 2. Item by item

| Item | Lines | Verdict | What I checked |
|---|---|---|---|
| Theorem A gives (T1)-(T5) | 70-98 | CORRECT | J1 = J+1, J2 = J3 = J+K1; same component on both sides; for each m; compared with the LaTeX source |
| Setting, (1.1), foliation remark | 15-44 | CORRECT | printed c_f = 0 needs a rise of 6.02, at most 2.14 is possible; c_f = 5 works (explicit f, G(dt*,dt*) <= -0.99) |
| Data norm (1.2), remark on [BT] Prop. 3.11 | 46-64 | CORRECT | admissible, see Section 5; the constraint is of Cauchy-Riemann type, as claimed (residual 3e-15) |
| (2.1), bounds of the eigenvalues | 138-149 | CORRECT | derived from Teukolsky's 1973 equation, residual 0 |
| (I1) | 151-159 | CORRECT use | Lemma A9 for N >= N_* (any C2 >= 3K0 = 300), A7, A8(b), B5 for bounded N; m = 0 and both signs of omega included |
| (I2) | 161-166 | CORRECT use | this is Lemma C3 with its uniqueness part |
| (I3), with proof | 168-185 | CORRECT | m != 0 with 4/3 and the new case m = 0 with 3/2; all constants redone |
| (3.1)-(3.5), sphere norms | 191-238 | CORRECT | both ends by computer algebra; g(x) by hand |
| Lemma 4.1 (i)-(iii), remark | 247-292 | CORRECT | (4.2)-(4.4), Re B = 0 included; contraction; C^1 regularity of D psi at z = 0 |
| Lemma 5.1 | 306-317 | CORRECT | |
| Prop. 5.2 | 319-357 | CORRECT | sources, core, arms, both exponents, sum over levels |
| Lemma 5.3 | 359-370 | CORRECT | needs only f continuous and W^{1,1} at the ends |
| S, Lemma 6.1 | 376-399 | CORRECT | no d_z term at either end, for either sign of h |
| Lemma 6.2 | 401-426 | CORRECT | flow argument; enough regularity at each of the three steps |
| (6.4), Lemma 6.3 | 428-446 | CORRECT | Gamma(0) = -l(l+1); at m/2 the skew part is 2i omega |
| Prop. 6.4 | 448-469 | CORRECT | induction (6.7), (6.8), with different weights for the two parts of (6.7) |
| Prop. 6.5 | 471-475 | CORRECT | |
| Lemma 7.1 | 481-496 | CORRECT | signs at both null boundaries, excised region at infinity, closed commuted system (by hand, not by code) |
| (7.1), Lemma 7.2 | 498-506 | CORRECT | at most two d_X-derivatives are used, as (1.2) provides |
| Prop. 7.3 | 509-520 | CORRECT | integrable majorant (Lambda^3) kappa^{-1/2} |
| Lemma 8.1 | 526-532 | CORRECT | all cases of e, z above and below 1/tau |
| Prop. 8.2 | 534-552 | CORRECT | |
| (9.1)-(9.6) | 558-587 | CORRECT | frame, spin coefficients, (9.3), (9.4) with q(z) |
| Lemma 9.1 | 589-604 | CORRECT | every term of E^1 with its weight, at both ends |
| (1.3) | 606-614 | CORRECT | |
| (1.5), (1.6), (1.6'), B(a) for m = 0 | 616-618 | CORRECT | |
| (1.4) for m = 0 | 620-622 | CORRECT | |
| Prop. 10.1 | 628-645 | CORRECT | the three integrals for beta = 0 and -7/6, x > X0, commutator term, arms |
| (10.2), Lemma 10.2 | 647-659 | CORRECT | A0, A1, A2 by computer algebra; bounds by hand |
| Prop. 10.3 | 661-669 | CORRECT | |
| Lemma 10.4 | 671-682 | CORRECT | |
| (10.4), (10.5), (1.4) and B(a) for m != 0 | 684-695 | CORRECT | |

## 3. Where I expected a gap, and why there is none

1. **Circularity (Sections 5-8).** Prop. 5.2 is a statement at one frequency and uses only (I1) and Lemma 4.1. Lemma 6.2 uses Prop. 5.2, never decay.
   Prop. 7.3 uses (I2), Prop. 5.2 and Lemma 5.3. Decay enters only in Section 8.
2. **Arms near z = 0.** The constants do not contain x: Lemma 4.1 holds up to z = 0, and S commutes with kappa d_z exactly (line 396).
3. **m = 0, both ends critical at omega = 0.** One vector field serves both ends (v_e = 1). As sigma_H = -sigma_I, only one end needs the subtraction (6.4).
4. **Data that do not vanish at null infinity.** Then f(omega, I) != 0. For sigma_I = 1 this is subtracted; for sigma_I = -1 the exponent -3/2 is below 0
   and beta = 0 suffices. Smoothness at null infinity is not used, only a finite (1.2).
5. **End of Section 10.** (a) Uniformity: (10.3) and (6.6) at the non-critical end H are uniform for x in (0,1], so the constant in (10.4) is too.
   (b) No jump: the difference of the two limits grows at most like x^{1/6} (log x)^p, a homogeneous solution regular at H grows like x^{l+2}, l >= 1, because
   the polynomial has degree exactly l+1. (c) Second derivative: |w dF| <= C|w| L^p and |(w d)^3 F| <= C L^p give |(w d)^2 F| <= C|w|^{1/2} L^p on unit intervals
   in log|w| (w = omega, L = Lambda), so |F''| <= C|w|^{-3/2} L^p, and (10.4) follows. (d) The threshold m/2 gives tau^{-1}(x+1/tau)^{1/2},
   which is tau^{-3/2} only at x = 0; the text claims it only there.
6. **Weights in Prop. 10.3.** Multiplying by |w|^{7/6} makes sup and integral of [S,L]psi bounded: |w|^{7/6} |w| |w|^{-13/6} = 1. The term w^{-1} D f costs only |w|^{-1/2}.

## 4. Independent verification (own code)

- **Algebra** (`a1`-`a5`): (2.1), (3.1) at both ends, (3.3), (6.2) in both regimes, Lemma 10.2: residual 0. Frame, trace and spin coefficients behind
  (9.2)-(9.6): at most 4e-28 at random points.
- **Inputs on the whole square [a0,b0]^2** (`t6_kernel.py`, C2 = 300): 624 cases, s = +-1, m in {0,1,2,-3,5,10,20,40}, up to 40 levels above the lowest, |omega| up to 30 and
  down to 1e-8, distance to m/2 down to 1e-7. 6 cases (m = 40) dropped because my two Wronskians disagree by more than 1e-3; the other 618 agree to 2e-4.
  Smallest constant in (I1): 880 for N < 3, 183 for N in [3,6), 92, 59, 8.4 for larger N; no growth at the thresholds. In (I3): at most 1.54, for m = 0 and
  for m != 0. My first version of this test gave false values up to 3e10, because I matched inside the forbidden interval; corrected, not a fault of (I1).
- **Prop. 6.4** (`t1`): both sides divided, i = 0..3, |h| = 1e-2 to 1e-6, both signs, z from 0, sources that do not vanish at the ends, 12 cases with m = 0, +-1, 2, 3: no growth as h -> 0.
- **Prop. 10.1** (`t2`): worst case over the source class, |omega| = 1e-2 to 1e-6: the constants do not move (for example 14.2-14.7 on U_H for m = 1).
- **Prop. 10.3, Lemma 10.4** (`t3`), m = 1, -1, 2, 3: max of |d_omega psi| over x <= 1 tends to a constant (2.27, 1.90, 0.46, 0.08);
  |psi(+omega)-psi(-omega)| is linear in omega, from 4.5e-2 to 4.5e-6 for m = 1.
- **Time evolution** (`t4`, 192 radial nodes, 3 coupled levels, data nonzero at both ends). Local exponents at tau = 384-768, the range that is converged:

  | s, m | norm of phi on H+ | other quantity on H+ | energy near H+ | claim |
  |---|---|---|---|---|
  | +1, 1 | -1.46, -1.47, -1.46 | d_x phi: -0.48 | -1.79 | -3/2; -1/2; -2 with logs |
  | +1, 2 | -1.44, -1.46, -1.47 | d_x phi: -0.45 to -0.47 | -1.74 to -1.79 | the same |
  | +1, 0 | -2.92, -2.97, -2.95 | d_x phi: -2.0 | -4.9 | better than claimed |
  | -1, 1 | +0.48 | K phi: -0.49 | -1.69 | +1/2; -1/2; -2 with logs |
  | -1, 0 | -0.98, -0.98, -0.99 | d_x phi: constant | -4.9 | -1 (Theorem B(c)); no claim in scope; energy better than claimed |

  The energy exponents near -1.8 are a logarithm, not a slower power: tau^2 E is linear in log tau (s = +1, m = 1: 271, 318, 338, 367 at tau = 192, 384, 512, 768).

## 5. Remarks (no change required)

- **Data norm.** For r^2 alpha, (1.2) is stronger at null infinity than the energies of Theorem 5.1 of the paper. The conjecture leaves the data energies open, and
  lines 63-64 say this. A reader who insists on the weaker norm would ask for more than the conjecture states.
- **Reading of the transformed component.** T(r alpha-bar) := r T(alpha-bar) is forced: read literally, E^1 is infinite for every field that radiates. On H+ both readings agree.
- **(I3).** The status table of PC-980 calls (R16)-(R22) "argued; not audited". This does no harm: Section 2 proves (I3) again from (I1), and I checked that proof.
- **Scope of the claim.** Only |a| = M and fixed m. The uniformity in |a| <= M of the original conjecture is neither claimed nor asked for in `task.md`.

## 6. Not verified

- The proofs inside PC-980 (Appendix A-C) and the mode stability theorem they use. I compared statements and hypotheses and tested (I1), (I3) numerically; numbers do not prove them.
- By code: Lemma 7.1 and the sums over levels, which I checked by hand only. The same holds for large frequencies in Props. 5.2 and 6.5, except through (I1).
- The time evolution uses three angular levels and is reliable only to tau about 768; later rows of the logs are rounding and resolution errors.
- The author's scripts in `/workspace/solution/code/` were not run. Sections 11-13, Theorem B(b), B(c): outside my scope.

## 7. Conclusions, given the PC-980 inputs

- Theorem A for m = 0: **proved**.
- Theorem A for every fixed m != 0: **proved**.
- Theorem B(a): **proved**, for every fixed m.
- Theorem A implies all estimates of Conjecture 5.6 at |a| = M for fixed m: **proved**, with the reading of the transformed component stated in Section 5.
