> **Header note (added for the submission).** This is the run's plan, with its checklist, routes and obstruction notes,
> unchanged below the line. It records intermediate states; the submitted claim is stated in `README.md`.

---

# Plan — PC-13306: same-sign exterior contacts of g-SQG patches

Conventions: equation/theorem numbers refer to arXiv:2509.01687 (PDF numbering). Two patches,
strengths θ1, θ2 with θ1θ2 > 0, boundaries z = (z1, z2), exterior touch = disjoint interiors, touching boundaries.

## 0. Exact target statement

Framework: Definition 1.5 (H² patch solution, eq. (1.7)) and Theorem 1.6 of 2509.01687.

**Target theorem (to be proved).** Let 0 < α ≤ 1/6, θ1θ2 > 0, and let z⁰ be ANY pair of positive simple closed
H² curves with disjoint interiors and touching images. Then
- (a) *norm inflation / no continuous dependence at z⁰*: there are data z⁰_n with Δ(z⁰_{n,1}, z⁰_{n,2}) > 0,
  z⁰_n → z⁰ in H², whose unique H² patch solutions (they exist by Thm 1.6) satisfy
  sup{ ‖z_n^t‖_Ḣ² : t < min(T_n, 1/n) } ≥ n;
- (b) *no local existence*: arbitrarily H²-close to z⁰ there is a touching pair z̄⁰ (same class) that has NO
  H² patch solution on [0,T) for any T > 0.

Either part answers the question of task.md with "yes, ill-posed". Topology: H²(T;R²) for data, Ḣ² (curvature in L²)
for solutions, d_F in time as in Def. 1.5.

## 1. Mechanism (found by re-deriving the heuristic; to be checked numerically)

Linearise about a flat gap of width δ between two half-planes of strength θ1 (below), θ2 (above). With
K(x)=C|x|^{-2α}, M(k)=FT of K(·,0), m(k)=FT of K(·,δ), a=∫(K(x,0)-K(x,δ))dx, the dispersion relation has discriminant
  disc(k) = (θ1+θ2)²(M(k)-a)² - 4θ1θ2 m(k)².
- At the frequency k* with M(k*) = a: disc = -4θ1θ2 m² < 0 iff θ1θ2 > 0. So there is exponential growth with rate
  k* m(k*) sqrt(θ1θ2) ~ δ^{-2α}, at k* ~ 1/δ. (Rayleigh-type instability of the thin gap.)
- Authors' regime (k = n, δ ~ n^{-2}, so kδ ~ 1/n → 0): disc ≈ (θ1-θ2)² m² > 0 if θ1 ≠ θ2, i.e. linearly STABLE with an
  n-independent amplification bound (~ (θ1+θ2)/|θ1-θ2|). The n^{2α} instantaneous growth is real but transient. For θ1 = θ2 it is
  only algebraic (t n^{2α}). So the heuristic of pp. 10-11 is NOT by itself a route to a proof when θ1 ≠ θ2:
  its claim that the diagonal combinations are the only controlled ones ignores the cross term of the two curvatures.
- Key simplification: an a-priori Ḣ² bound M makes the curves nearly flat at scale δ (error δ^{1/2}M), so after zooming by δ in space
  and δ^{2α} in time the bounded solution converges to a solution of the LINEAR strip problem that is bounded for ALL
  rescaled times. A bump of Ḣ² size b at scale δ survives in the limit and must grow exponentially: contradiction.

## 2. Checklist

- [x] S0 [done (num/check_sign_kernel.py; notes_M1.md)]. Conventions: kernel, normalisation, sign of (1.6) versus (1.5). (M1)
- [x] S1 [done (num/heuristic_growth.py)]. Numerical check of the n^{2α} instantaneous growth of the heuristic family. (M1)
- [x] S2 [done (log.md 14:44Z; repeated 15:04Z before the claim; broad listing 16:33Z, log.md 16:34Z; Commons results #11220 and #661 read, log.md 16:38Z)]. Novelty check (citers of 2509.01687, newer arXiv). (M1)
- [x] S3 [done (solution.md Step 6; num/strip*.py)]. Linear strip system: derivation, dispersion relation, unstable band. Numerical check against contour dynamics.
- [x] S4 [done; review A]. Persistence of the graph representation near the contact for t ≤ t0 (t0 independent of the perturbation), from Def. 1.5 only.
- [x] S5 [done; review A]. Evolution equation for the graphs f_i from (1.7); formula for the weak derivative of the normal velocity.
- [x] S6 [done; review A (route R1)]. Gap lemma: gap/δ → 1 on rescaled compact time intervals, gap positive on |x-c(t)| ≤ δ^{2/3}, so |g'| ≤ C δ^{1/3}.
      Must hold for EVERY H² patch solution, since Def. 1.5 does not forbid crossings for t > 0.
- [x] S7 [done; review A (route R1)]. Passage to the limit in the equation for the rescaled second derivatives W_i (near/far splitting).
- [x] S8 [done; review A (route R1)]. Contradiction: bounded solution of the linear system versus exponential growth on an unstable band.
- [x] S9 [done; review B]. Data for (a): separated perturbations of an arbitrary touching pair; no crossing; H² smallness.
- [x] S10 [done; review B (route R1)]. Data for (b): lacunary bumps at contact-preserving locations; no crossing; inductive choice of scales.
- [x] S11 [done (num/two_patches.py, table in solution.md Section 6)]. Nonlinear numerical illustration (norm inflation as δ → 0, rate ∝ δ^{-2α}).
- [x] S12 [done; reviews A, B, C; all objections repaired]. Write solution.md; fresh-context reviews; fix; README, status.
- [x] S13 [done 2026-12-31T18:14Z; reviews D and E (route R1)]. Explicit error control in the growth lower bound (M2 asks for it "with error control"; so far the errors vanish only qualitatively, by compactness). Same statement, same target; no new theorem outside it.
  - [x] S13a [done; review D]. Direct version of Proposition 2.1: errors bounded by powers of δ, M and 1/|b| may grow like a power of 1/δ. No compactness.
  - [x] S13b [done, num/duality_defect.py, num/dual_function.py]. Numerical test of the dual identity (signs, adjoint, limit constants, decay of the defect with δ).
  - [x] S13c [done; review D, except the new datum in 8.2(c), see S13e]. Consequences inside the target only: rate in (a); explicit condition on the scales in (b), and one explicit datum. This also gives a second proof of (a) and (b).
  - [x] S13d [done 2026-12-31T17:33Z: passed, no gap in the proofs; objections repaired by 17:38Z]. Fresh-context review D of the new section; repair. The reviewed proof (Sections 1-4) stays unchanged.
  - [x] S13e [done 2026-12-31T18:14Z: passed; four must-fix items outside the proofs and ten minor ones repaired]. Fresh-context review E of the repaired text, the new explicit datum in 8.2(c) and the integrated candidate; only then put it into solution.md, README, status.json.
- [x] S14 [done 2026-12-31T19:18Z: passed, no gap, no must-fix item; four minor objections repaired]. Fresh-context review F of the FINAL text: solution.md has changed since review E (repairs, escapes, item 13 of Section 6, Section 7), and no reviewer has seen its present form. Whole text, with weight on part (b), on the use of Definition 1.5, and on the passages changed since review E. Fix or downgrade.

## 3. Routes for the non-routine steps

**S7/S8 (core).**
- R1 (chosen, 4 h): compactness/blow-up argument, contradiction with the a-priori bound; no explicit rates needed.
- R2 (4 h): quantitative version: Duhamel for the unstable spectral projection with error O(δ^{2α}) relative to M.
- R3 (3 h): analytic data + Cauchy-Kovalevskaya + time reversal (classical Hadamard construction) for a special symmetric strip.

**S13 (explicit error control).**
- R1 (chosen, 3 h): duality. Test the rescaled equation (3.12) with a band-limited solution of the adjoint linear equation, run backwards from the final time; cut off at |X| = δ^(-small). All errors become explicit powers of δ.
- R2 (3 h): Duhamel for the unstable spectral projection of W; needs a cut-off of W in X and commutators with the kernels.
- R3 (2 h): make the compactness argument quantitative with explicit moduli of continuity (poor rates expected).

**S6 (gap control without assuming non-crossing).**
- R1 (chosen, 1 h): along particle paths |d/dt |g|^{2α}| ≤ ε with ε → 0, because slopes near the contact are small.
- R2 (1 h): weak evolution equation for g' tested with a fixed bump, Grönwall.
- R3 (1 h): use the mean-zero property of ψ' so that only g' = o(δ^{1/6}) is needed.

**S10 (non-existence).**
- R1 (chosen, 1 h): lacunary superposition with scales chosen inductively from the key proposition.
- R2 (2 h): Baire category in the space of touching pairs; needs closedness of {data with solution bounded by N on [0,1/N]}.
- R3 (3 h): quantitative growth beating b_j → 0 for an explicit sequence of scales.

## 4. Fallback
- F1: norm inflation only (part (a)).
- F2: rigorous linear Hadamard-type growth δ^{-2α} for the strip, plus the instantaneous-growth bound for separated curves.

## 5. Obstruction notes
- The heuristic of pp. 10-11 as a route to a proof (frequency n, gap ~ n^-2): fails for θ1 ≠ θ2. The linearised flow in this regime is bounded uniformly in n and t
  (for n >= n0(θ1,θ2,α); num/strip.py, num/heuristic_regime.py: sup_t norm 6.16 for (1,2), 4.24 for (1,3)), so the n^{2α} instantaneous growth saturates after time ~ n^{-2α} at a bounded factor. No norm inflation can come from it at linear level.
  For θ1 = θ2 it is not an obstruction: there the linearised growth is ~ t n^{2α}, unbounded in n at fixed t > 0.
  Replaced, for all θ1θ2 > 0, by the instability at frequency ~ 1/gap.
