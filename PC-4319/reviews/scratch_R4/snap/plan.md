# Plan for PC-004319 (non-axisymmetric static vacuum de Sitter black holes)

Written 2026-12-30, first hour. Status marks: [ ] open, [w] written in solution/solution.md but not yet passed by an
independent reviewer, [r] passed one fresh-context review (R1 or R2) but changed since or conditional on another part,
[x] done, [F] failed (reason given). The whole-proof review R3 of the frozen file reviews/solution_v2_reviewed.md passed; all steps S3-S13 count as done.

## 1. Exact target statement

**Theorem (target).** Let P = {p_1,...,p_n} in S^2 in R^3, n >= 3, be an orbit of a finite group G < O(3) such that the
stabiliser G_p of p in P fixes only the line R p (examples: regular n-gon with G = D_n; vertices of a Platonic solid with
its rotation group). Then for every sufficiently small m > 0 there is a triple (M,h,N) with Lambda = 3:
- M compact connected orientable, closed 3-ball minus n open balls, boundary = n+1 spheres;
- N > 0 inside, N = 0 and |dN| = const > 0 on each boundary component (nondegenerate horizons);
- Hess N = N(Ric - 3h), Delta N = -3N, h and N smooth up to the boundary;
- G acts by isometries, permuting the n small horizons transitively;
- Isom(M,h) is finite, so there is no Killing field, in particular no axial one.
Scaling gives every Lambda > 0.

## 2. Checklist

- [x] S1 Novelty check (arXiv after 2026-12-02).                                        (M1)
- [x] S2 Leading-order balance condition for symmetric configurations, checked by CAS.  (M1)
- [x] S3 Function spaces for 4D lift g4 = N^2 dtau^2 + h, tau-invariant, tau-even, G-invariant; regularity at horizons. (M2)
- [x] S4 Gauge-fixed operator; zeros solve Einstein; no G-invariant Killing fields of the background.   (M2)
- [x] S5 Kernel on round S^4 (de Sitter): zero.                                          (M2)
- [x] S6 Kernel on flat space minus finitely many points: zero.                          (M2)
- [x] S7 Kernel on Schwarzschild WITHOUT axial symmetry (all l, m, both parities) = 3 translations; G_p-invariant part = 1. (M2)  NOT ROUTINE
- [x] S8 Uniform inverse modulo one obstruction (blow-up argument), index zero.           (M2)
      (S3-S8: review R1, 2026-12-30 09:03 UTC: Proposition 6.1 proved as written; 8 minor wording items repaired. M2 done.)
- [x] S9 Explicit approximate solution and error estimate. (R2: all formulas and bounds correct)
- [x] S10 Projected nonlinear problem (contraction), continuity in the scale parameter s. (R2: correct; continuity was too terse, rewritten)
- [x] S11 Balancing formula c_* lambda(m,s) = 16 pi D (s - s^-2) + O(m^(1/2)), zero by the intermediate value theorem.  NOT ROUTINE
      (R2: every error term rederived, all at least m^(3/2) against m^(4/3); own numerical test agrees)
- [x] S12 Recovery of a smooth static triple with nondegenerate horizons. (R2: correct)
- [x] S13 No Killing field: finite isometry group.                                       NOT ROUTINE
      (R2: finiteness correct; "no Killing field at all" had a gap, see obstruction note O1; repaired by Lemma 10.1; R3: correct)
- [x] S14 Independent numerical check of the balancing formula with the real approximate metric. (done twice: by me and, with other
      code, by R2)
- [x] S14b Numerical test of the full nonlinear projected problem (code/fem), square and octahedron. Not part of the proof.
      (agrees with the balancing formula; mesh failures for small m fixed with structured layers at the holes)
- [x] S15 Fresh-context reviews: R1 linear theory, R2 nonlinear part, R3 whole revised proof (2026-12-30 09:54 UTC: "Theorem 1.2 is
      proved as stated"); all items repaired; final write-up.
- [ ] S16 Last fresh-context check of the changes after R3 and of the deliverables (R4).

## 3. Routes for the non-routine steps

**S7 (Schwarzschild kernel, no axial symmetry).** Time box 3 h in total.
 a. Mode decomposition for each l and any Y in H_l (radial equations do not depend on the azimuthal number) plus the
    odd-parity sector, which axisymmetric papers discard by reflection. Check all radial equations by CAS.
 b. TT reduction: tr k and div k vanish by maximum principle/integration by parts, then the Lichnerowicz operator on TT
    tensors, with the known spectrum of Euclidean Schwarzschild.
 c. Static 3D formulation: linearised Bunting-Masood-ul-Alam / Robinson-type divergence identity for the decaying kernel.

**S11 (balancing).** Time box 4 h in total.
 a. Pair the equation with the cut-off translation mode; reduce to a flat integral evaluated exactly (distributional identity).
 b. Boundary (flux) form: Green's identity for the linearised Einstein operator on a sphere around one black hole.
 c. Reduced energy: Einstein-Hilbert action of the approximate family as a function of s, lambda = its derivative.

**S13 (finite isometry group).** Time box 2 h in total.
 a. Blow-up at the scale of the configuration: Killing fields converge to a flat Killing field whose flow preserves the
    distances to >= 3 non-collinear points, hence is zero.
 b. Same argument with the action on the set of small horizons: a circle fixes each horizon; rotation axis would contain all centres.
 c. Outer limit: Killing fields converge to rotations of the hemisphere; combine with the action near one horizon.

## 4. Fallback
Precise reduction to the finite-dimensional balance problem with the cokernel computed, rigorous solution of that
problem, and the remaining analytic step stated exactly.

## 5. Obstruction notes
**O1 (found by reviewer R2, 2026-12-30; resolved).** Route: "Isom(M,h) is finite, hence there is no Killing field". This inference
fails on a manifold with boundary: a Killing field of h need not be tangent to the boundary, and then it generates no isometries.
Counterexamples to the inference: the de Sitter hemisphere (6 Killing fields, only 3 tangent to the horizon) and the Nariai solution
(d/dr is transverse to the horizons). What was missing: a proof that Killing fields are tangent to the boundary for our solutions.
Resolution: Lemma 10.1 (if a horizon has Gauss curvature > 3, then K(N) = 0 for every Killing field K). The small horizons have Gauss
curvature about 1/(4 m^2).
