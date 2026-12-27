# The projected solver of Appendix A on the Kerr shell itself (numerical evidence, not part of the proof)

`kerr_solver.py` solves the nonlinear projected equation (4.1) for axisymmetric data on the shell of the text: Kerr with m = 1, a = 3/5,
1801/1000 < r < 22, with K ≠ 0, both KIDs, and fields that depend on r and z. The base data are those of Section 3 without the waves
(interpolation from Kerr of mass 1 to Kerr of mass 1 − ε). The spherically symmetric model in `../evidence_solver/` has only one KID.

*Two codes.* The matrix of L_0 comes from `../evidence_eigenvalues/galerkin.py`, written by an AI reviewer (reviewer A of round 1). The constraint
map, the adjoint P_0^*, the correction w and the charges are computed by `kerr_solver.py`, written by the author. The first contraction factor
is proportional to ε only if both agree on the fields that occur. The two codes are not independent in the geometry: the routines for the
inverse metric, the Christoffel symbols, the Ricci tensor and the covariant derivatives in `kerr_solver.py` are the same as in the reviewer's
`ts.py`, up to names. `check_export.py` does not use these routines.

    NPROC=4 python3 kerr_solver.py J 1e-4 0.04 0.6 9      > out_J_eps1e-4.txt           # about 1 minute each, 4 processes
    NPROC=4 python3 kerr_solver.py A 1e-4 0.04 0.6 9      > out_A_eps1e-4.txt
    NPROC=4 python3 kerr_solver.py J 1e-2 0.04 0.6 9 9 5  > out_J_eps1e-2.txt
    NPROC=4 python3 kerr_solver.py J 1e-4 0.04 0.7 9      > out_J_eps1e-4_h0.7.txt      # coarser and finer mesh
    NPROC=4 python3 kerr_solver.py J 1e-4 0.04 0.5 9      > out_J_eps1e-4_h0.5.txt
    NPROC=4 python3 kerr_solver.py J 1e-4 0.06 0.7 6 7    > out_J_eps1e-4_coarse.txt    # much coarser
    NPROC=4 python3 kerr_solver.py J 1e-4 0.04 0.6 9 9 0  > out_J_eps1e-4_no_correction.txt
    EXPORT=/tmp/kerr_V.npz NPROC=4 python3 kerr_solver.py V 2e-3 0.04 0.6 9 9 5 > out_V_amp2e-3.txt    # the last step, see below
    python3 check_export.py /tmp/kerr_V.npz               > out_check_export.txt        # check of that run with other formulas, a few seconds
    NPROC=4 python3 kerr_solver.py V 1e-2 0.05 0.7 6 9 8  > out_V_amp1e-2.txt
    NPROC=4 python3 kerr_solver.py V 2e-3 0.05 0.7 6 9 6  > out_V_amp2e-3_coarse.txt    # the same perturbation on a coarser and on a finer mesh
    EXPORT=/tmp/kerr_V_fine.npz NPROC=4 python3 kerr_solver.py V 2e-3 0.04 0.5 11 9 5 > out_V_amp2e-3_fine.txt   # about 3 minutes
    python3 check_export.py /tmp/kerr_V_fine.npz          > out_check_export_fine.txt
    XBEND=0.1 NPROC=4 python3 kerr_solver.py J 1e-4 0.06 0.3 6 9 3  > out_J_eps1e-4_xbend0.1_coarse.txt     # another x(r), see below; 1 to 2 minutes
    XBEND=0.1 NPROC=4 python3 kerr_solver.py J 1e-4 0.04 0.2 9 11 3 > out_J_eps1e-4_xbend0.1.txt            # 3 to 4 minutes
    XBEND=0.1 NPROC=4 python3 kerr_solver.py J 1e-4 0.04 0.12 9 11 3 > out_J_eps1e-4_xbend0.1_h0.12.txt     # 5 minutes
    for h in 0.2 0.12 0.08 0.05; do XBEND=text NPROC=4 python3 kerr_solver.py J 1e-4 0.04 $h 9 11 3 > out_J_eps1e-4_xtext_h$h.txt; done     # 2, 4, 6 and 9 minutes
    python3 selftest.py                                   > out_selftest.txt            # half a minute

## What the output shows

| | case J (same m·a, as in Theorem A), ε = 10⁻⁴ | case J, ε = 10⁻² | case A (same a, so the angular momentum changes), ε = 10⁻⁴ |
|---|---|---|---|
| successive corrections of the iteration in A.4 | 4.2e-1, 9.2e-6, 3.3e-11 | 4.2e1, 9.2e-2, 3.5e-5, 5.2e-8 | 4.1e-1, 9.2e-6, 5.3e-11 |
| charges / ε | (−0.9999965, 0.0000000) | (−0.9996552, 0.0000000) | (−0.9999966, 0.6000000) |
| Lemma 6.1 and its analogue for case A, up to O(ε) | (−1, 0) | (−1, 0) | (−1, 0.6) |

* The first contraction factor is proportional to ε.
* (4.1) holds at all quadrature points: ψ^(-2)Ψ(b+w) = c_1 e_1 + c_2 e_2. Largest relative error in case J, ε = 10⁻⁴:

  | mesh (x_min, h) | 1.95 < r < 21.4 | 21.4 < r < 21.8 |
  |---|---|---|
  | 0.04, 0.7 | 5.3e-4 | 4.4e-3 |
  | 0.04, 0.6 | 2.1e-4 | 1.7e-3 |
  | 0.04, 0.5 | 7.8e-5 | 5.3e-4 |

  This includes a part of the ergoregion (r < 2 on the equator). Closer to the boundary the error is not resolved, because the trial functions end
  at x_min and ψ^(-2) is large there. The much coarser mesh (0.06, 0.7, with polynomials of lower degree) does not resolve (4.1): the error reaches 7.1 for 1.95 < r < 2 and
  1.8 for 21.4 < r < 21.8.
* P_0^* e_a = 0 at all quadrature points up to 5e-12.
* The correction and its first two derivatives in r decay towards the boundary faster than the bound (A.12) requires. This is resolved for x ≥ 0.08
  on the meshes with x_min = 0.04 (the values for h = 0.7, 0.6 and 0.5 agree up to 10 %) and for x ≥ 0.15 on the mesh (0.06, 0.7). Closer to the boundary the
  printed values depend on the mesh, and some of them rise again.
* The correction depends on ε in a Lipschitz way: |T_0(y(1.1ε) − y(ε))|/(0.1ε) agrees with |T_0 y(ε)|/ε up to 0.2 % for ε = 10⁻² and up to 3e-5 for ε = 10⁻⁴.
* *The last step (case V).* An axisymmetric perturbation of size s is added to Kerr in 5.5 < r < 9.5, and the mass m' of the outer Kerr end is
  adjusted, with the same m·a, until both charges vanish (the second one vanishes because of the axial symmetry and the equal m·a). By Lemma 4.3 the corrected data are
  then vacuum. Largest value of |Ψ|:

  | mesh (x_min, h, degree in z) | s | base data | after the solver, m' = 1 | after m' is adjusted | (m' − 1)/s² |
  |---|---|---|---|---|---|
  | 0.05, 0.7, 6 | 0.01 | 1.4e-3 | 8.9e-7 | 1.6e-7 | 5.4974 |
  | 0.05, 0.7, 6 | 0.002 | 2.8e-4 | 3.7e-8 | 3.6e-8 | 5.4802 |
  | 0.04, 0.6, 9 | 0.002 | 2.8e-4 | 3.6e-8 | 1.5e-9 | 5.4802 |
  | 0.04, 0.5, 11 | 0.002 | 2.8e-4 | 3.6e-8 | 6.9e-10 | 5.4802 |

  What is left before m' is adjusted is the right side of (4.1) plus the error of the mesh. What is left afterwards goes down with the mesh.
  The mass goes *up*. That is the sign one expects for axisymmetric perturbations (it is not proved here). Theorem A lowers the mass with waves that are not axisymmetric.
  Before m' is adjusted, all four components of y occur and c_1 ≠ 0. There (4.1) holds for 1.95 < r < 21.4 with relative error at most 6.2e-2, median at most 4.3e-3 (mesh 0.04, 0.6, 9),
  and 2.9e-2, 1.3e-4 (mesh 0.04, 0.5, 11).
* *Check of case V with other formulas.* `check_export.py` reads only the values of g_ij and K_ij at the nodes. It computes all derivatives from these values by
  differentiating interpolation polynomials, and the constraints from explicit Christoffel symbols. It finds the same drop, from 2.79e-4 to
  1.47e-9 in 5 < r < 10, and rounding errors in the other elements that it uses (it leaves out the six elements that contain the end of a zone, and those with r < 1.95 or r > 21.8). At the two ends of the shell the largest
  difference to a component of the exact Kerr slices is 7e-15 and 9e-13.
  This check found an error in an earlier version of the script (the profile of the perturbation was evaluated with large rounding errors); the
  outputs here are from the corrected version. Cases J and A do not use this profile.
* *The choice of x(r).* The default x(r) is analytic and equals the distance to the boundary only to first order. The x(r) of the text is the distance to the
  boundary near the boundary and lies between 1/4 and 1/2 in the interior. The option XBEND=0.1 uses an analytic function close to such an x(r): it bends from the distance to the constant 0.4, and the bend has
  width 0.1. The iteration contracts as well: the first two corrections have norms 7.6e-1 and 1.4e-5, so the first factor is 1.9e-5 (default x(r): 2.2e-5). The third correction is 5.4e-10, 8.6e-10 and 4.6e-9 on the three meshes
  below; at this size it is dominated by the numerical error. The first charge / ε is −0.9999963, −0.9999967 and −0.9999970, the second is 0. But the bend is hard to resolve. Relative error of (4.1), largest value and
  median over the quadrature points, on the meshes (x_min, h, degree in z, degree of the splines):

  | r | default x(r); 0.04, 0.6, 9, 9 | XBEND=0.1; 0.06, 0.3, 6, 9 | XBEND=0.1; 0.04, 0.2, 9, 11 | XBEND=0.1; 0.04, 0.12, 9, 11 |
  |---|---|---|---|---|
  | 1.95 to 2 | 2.1e-4, 1.2e-4 | 1.1, 7.1e-1 | 1.8e-4, 3.7e-5 | 1.3e-4, 3.3e-5 |
  | 2 to 2.2 | 1.9e-4, 6.8e-5 | 1.3e1, 9.5e-1 | 3.4e-2, 2.4e-4 | 6.7e-4, 5.7e-5 |
  | 2.2 to 5 | 1.3e-4, 8.2e-6 | 4.3e1, 7.1e-3 | 1.1e-1, 1.1e-6 | 1.4e-3, 5.2e-6 |
  | 5 to 10 | 1.2e-4, 7.5e-7 | 7.2e-4, 9.7e-6 | 2.9e-6, 6.5e-7 | 2.0e-5, 4.5e-6 |
  | 10 to 21.4 | 1.9e-4, 9.3e-9 | 3.4e1, 1.5e-7 | 8.4e-2, 1.9e-7 | 7.9e-4, 1.4e-6 |
  | 21.4 to 21.8 | 1.7e-3, 4.2e-4 | 2.6e2, 1.8e1 | 6.6e-1, 1.9e-2 | 4.9e-3, 2.4e-4 |

  On the three meshes the largest error for 1.95 < r < 21.4 goes down from 43 to 1.1e-1 and to 1.4e-3. So (4.1) holds for this x(r) as well, but a much finer mesh is needed (h = 0.12 instead of 0.6), and the largest
  error is still larger than with the default x(r) (2.1e-4). On the finest mesh the third correction, three of the medians and the largest value for 5 < r < 10 are larger than for h = 0.2, probably because of rounding errors.
* *An x(r) with exactly the properties of Section 3.* XBEND=text uses a C^∞ function that is equal to the distance up to 1/4 and then, between the distances 1/4 and 3/4, bends to the constant 1/2.
  This bend is much harder to resolve (x_min = 0.04, degree 9 in z, splines of degree 11):

  | h | first contraction factor | first charge / ε | (4.1) for 1.95 < r < 2: largest error, median | (4.1) for 5 < r < 10 | (4.1) for 2.2 < r < 5 |
  |---|---|---|---|---|---|
  | 0.2 | 9.1e-2 | −0.9473175 | 1.4e4, 8.6e3 | 1.3, 2.5e-1 | 5.7e5, 8.3e2 |
  | 0.12 | 2.6e-3 | −0.9982133 | 1.7e3, 4.8e2 | 2.4e-3, 2.3e-3 | 2.8e5, 9.4 |
  | 0.08 | 2.8e-4 | −0.9998160 | 2.9e-1, 3.5e-2 | 1.5e-4, 1.3e-4 | 5.1e4, 4.8e-2 |
  | 0.05 | 1.8e-5 | −0.9999957 | 9.4e-4, 2.3e-5 | 1.2e-4, 3.2e-5 | 1.2e4, 5.7e-5 |

  The first contraction factor and the error of the first charge get smaller with every refinement, and (4.1) is resolved for 5 < r < 10 and, on the finest mesh, for 1.95 < r < 2. In the bend (2.05 < r < 2.55, and the same at the outer edge)
  it is not resolved: the largest error falls when the mesh is refined, but on the finest mesh it is still 1.2e4 at the inner and 2.4e4 at the outer edge. Reviewer H of round 5 found the same with another function of
  this kind: at h = 0.05 (degree 2 in z) the contraction factor is 3e-5 and the first charge −1.0000033 ε, but (4.1) was not resolved pointwise.

## What the outputs can detect, and what not

* The charges do not depend on the correction to leading order (Lemma 2.1). With no correction at all the code gives (−0.9999911, 0.0000000) in case J with ε = 10⁻⁴. So the charges test
  Lemmas 2.1 and 6.1, their normalization and the constraint map, not the solver. The solver is tested by the contraction and by (4.1).
* In cases J and A the data are invariant under (t, φ) → (−t, −φ). Then Y^r = Y^z = 0, div Y = 0 and tr K = 0, and terms with these quantities are not tested. The perturbation of
  case V breaks this symmetry.
* `kerr_solver.py` sets Ψ(b) = 0 for r ≤ 5 and r ≥ 10, because the base data are exact Kerr slices there. `check_export.py` computes it.
* As long as the iteration converges, an error in the lower-order terms of P_0^* does not spoil the final data: the correction then has a slightly different form, and the corrected data are vacuum all the same.
  (With some errors the iteration does not converge, for example with the wrong sign of 2NK.)
  So P_0^* and the matrix of L_0 are tested directly in `selftest.py`.
* `selftest.py` compares (i) the difference formula for Ψ(b+w) − Ψ(b) with the definition, for large random perturbations, and (ii) Ψ with reviewer A's implementation (which has the same formulas for the
  geometry): both agree up to 2e-14. It tests (iii) that P_0^* is the adjoint of the linearized constraint map, on backgrounds in which all components of g and K are perturbed (relative difference at most
  3e-14), and (iv) that the matrix of L_0 from `galerkin.py` is the integral of |T_0 y|² computed with this P_0^*, for random y in each of the four components (relative difference below 1e-15).

*Planted errors.* Reviewer H repeated all eight runs of the first version of this folder and three of the present one, but not the runs with XBEND and not the finest run of case V. The reviewer wrote separate checks and planted 23 errors, one at a time, in private copies of the codes (report `reviews/round5_H_evidence.md` in the
package that contains this folder; table in its Section 3). 18 of them were detected by at least one output. Five were not: the measure of g_* instead of g' in the charges (an O(ε) change, harmless), and four errors in P_0^*: the term (div Y)K left out in one code
or in both, the tr K term doubled, and a wrong factor of (div Y)g. Parts (iii) and (iv) of `selftest.py` were added for this reason. They show these four errors and the two others that were tried.

## What it does not test

* Non-axisymmetric data, in particular the waves of Theorem A; for these see `../evidence_waves/` (charges) and `../evidence_eigenvalues/` (L_0 for azimuthal numbers 1, 2, 3).
* Sources outside 5 < r < 10, in particular near tube 1 of the text (r = 1.8036; the trial functions vanish for r < 1.845) and near tube 2 (r = 20.208).
* Items 2 and 4 of Proposition 4.2 (the bounds in terms of the base data).
* The cut-off of the text: here χ is a polynomial step with only five continuous derivatives, and so is the perturbation of case V.
* (4.1) with the x(r) of the text inside the zones in which it bends: computed, but not resolved (see above).

This folder is not run by `run.sh`.
