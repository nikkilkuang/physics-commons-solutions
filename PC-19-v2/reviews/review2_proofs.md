**Overall verdict: proof stands.** (Theorem 1, Corollary 1, Theorem 2.)

No fatal problem and no gap that needs a new idea. Two steps are used without being stated (S1, S2 below); each is closed by one sentence, given below. The rest is presentation.

Line numbers "l. n" refer to `/workspace/reviews/work3/input_sections_1_2_3_5.md`.
"By hand" = I redid the derivation on paper. Script names without a path are mine, in `/workspace/reviews/work3/`.

## Table

| Item | Result | Basis of my judgement |
|---|---|---|
| A. Slice claim, (i)-(iv) | correct | By hand, all four steps. eps_1 is uniform: only the C^{2,alpha} norm of k enters. Numerical illustration `ref_slice.py`. One unstated step (S1). |
| B. Section 2.3, poles, cases (a)-(d) | correct | By hand; (2.2) and all equations rechecked by `ref_linearised.py` (different method, non-axisymmetric Y, l = 1-5 and 7). The other pole in (d) is covered. |
| C. Energy argument (2.3)-(2.5), Lemma 1, m = 3 and l = 2 | correct | By hand. Global kernel test without the author's reduction: `ref_kernel.py`, `ref_kernel_l1.py`, `ref_scan_m.py`. |
| D. Section 2.4, isometry algebra, conclusion | correct | By hand; 2.4 also numerically (`ref_kernel_l0.py`). Every nearby solution is captured; equivariance is used correctly. A shorter argument exists (P1). |
| E. Corollary 1 | correct | Open-closed argument checked, including constant u and m_s = 3. Uses HPW Theorem 1.5 plus one unstated sentence (S2). |
| F. Section 3.1 | correct | By hand, every step. |
| G. (3.1)-(3.4) | correct | Own derivation by hand; `ref_orbit.py` tests them on formal non-LCF solutions. Factor 6 and all signs confirmed. |
| H. Sections 3.3, 3.4 | correct | By hand; boundary value and (3.3) also along non-LCF ODE solutions (`ref_torus.py`). |
| I. Statements against proofs, citations | correct, one citation slightly stretched (S2) | HPW source read: Prop. 2.1 and Theorem 1.5 are numbered as cited and hold for real m > 1, n = 3. |
| J. The four scripts | they test what the text says, except (2.2) (P2) | All run, all "ALL ZERO". 11 of 11 deliberately wrong copies were detected. |

## Fatal problems

None found.

## Gaps

None that affects validity. Two steps are used but not written down.

**S1 (l. 137-138, used in l. 153 and 167). phi_X is never shown to be a diffeomorphism.**
The Claim gives only a map phi_X with delta(phi_X^* g) = 0; l. 167 calls it "the slice diffeomorphism". Without this one cannot carry invariance back from phi_X^* g to g.
*Repair:* add to the Claim: "Decreasing eps_1, ||X||_{C^1} is so small that phi_X is a local diffeomorphism homotopic to the identity, hence a diffeomorphism of S^3."

**S2 (l. 21-22, used in l. 170). HPW Theorem 1.5 does not literally give (1.2).**
It gives g = dt^2 + psi(t)^2 g_L, u = u(t), with g_L "Einstein", for nontrivial u on a complete simply connected manifold. For dim L = 2, "Einstein" has to be read as constant curvature (this is their Theorem 7.9 in the LCF case).
*Repair:* add: "S^3 is closed and simply connected, so psi vanishes at both ends of a compact t-interval; smoothness there forces L to be a round S^2. If u is constant, g is Einstein, hence round, and this is also of the form (1.2)."

## Details of what was checked

**A.**
- (i) q depends on the 2-jet of X and vanishes at 0 together with its first derivatives, so the difference estimate holds in C^{0,alpha}.
- (ii) B_k contains k and dk composed with phi_X. The Lipschitz bound in X uses d^2k composed with phi_{X_s} only in C^{0,alpha}, so it costs exactly ||k||_{C^{2,alpha}}. No modulus of continuity of d^2k beyond that is needed. This is why a contraction works where a C^1 implicit function theorem would lose a derivative.
- (iii) P is self-adjoint elliptic with kernel the Killing fields, so its range is their complement and the map is an isomorphism. c = 0 follows because delta^* omega_j = 0 and the Gram matrix is invertible; phi_X^* g is C^{1,alpha}, enough for the integration by parts.
- (iv) Both C^{1,alpha} estimates are right. Absorption is legitimate because X is already known to be smooth, so its C^{3,alpha} norm is finite.
- The consequence after (iv) needs exactly the C^{3,alpha} bound on X, which is there.
- `ref_slice.py` (flat 2-torus, a model and not S^3): with k bounded in C^{2,1/2} and max|d^3k| growing from 0.5 to 2.0, the contraction factor stays at 0.02-0.03, c is 1e-20 or smaller (rounding level), and |X|_{3,alpha}/|k|_{2,alpha} stays between 0.72 and 0.99.

**B.**
- Pole orders: confirmed by a second route. Smooth polar tensors of degree l are generated over even functions by x_i x_j Y, delta_ij Y, sym(x_i d_j Y), d_i d_j Y, and axial ones by sym(x_i R_j), sym(d_i R_j). This gives exactly the exponents in l. 82-86 and w_1 = O(t^3) in (c).
- "Poles": the scaling argument is right. In dimension 3 a bounded xi gives O(eps^2), while a nonzero distribution supported at a point does not tend to 0 for all psi.
- (b): w_2 is bounded because |h|^2 >= w_2^2 |sym grad S|^2 at a point of S^2 where that tensor is nonzero.
- (d): the exponent at t = T needs no separate treatment. Solutions that are O(t) at t = 0 form a one-dimensional space on all of (0,T), spanned by b'/b^{m+1}, so chi is a multiple of it everywhere.
- "Affine in l(l+1)" (l. 74-75) is correct; l = 5 and 7 were also tested directly.

**C.**
- The identity in Lemma 1 follows from Bochner's formula for any static circle-symmetric (h, N, u); I rederived it. P - 1 = N^2 (lambda/(m+2) - K_theta), so P is smooth on S^3 and equals 1 on the whole boundary, corners included. The maximum principle is used only in the interior.
- (2.5), the boundary term O(t^{2l+1}) and the bound lambda(3-m)/(m+2) are right. The contradiction for m = 3, l = 2 is right (also seen from a = sin(ct)/c with c^2 = lambda/5).
- Kernel test: the full linearised operator together with delta h = 0, with no gauge reduction, was discretised on S^3 at nonconstant backgrounds.
  - l = 1-4, m = 1.5, 2, 3: smallest singular value 0.806 (m = 1.5), 0.988 (m = 2), 1.297 (m = 3). These are converged; the l = 1 polar value needs about 48 basis functions.
  - Without the condition delta h = 0 the smallest singular value drops to about 1e-12 or below in every case, as it must (gauge directions).
  - l = 1-6 along the first two solution families, ten values of m from 1.05 to 3.3: never below 0.355 (attained at m = 1.05).
- On the 17 computed backgrounds min K_theta is 2.2 to 4.1 times the bound of Lemma 1.

**D.**
- 2.4: all three eigenvalue conditions (j(j+2) = 4, j(j+2) = 2, nabla^*nabla h = -lambda h) are right. Numerically, degree 0 at the round solution has exactly one zero mode, (0, const).
- At the nonconstant backgrounds tested the only zero mode is (0, u_0), i.e. rescaling of u. It is SO(3)-invariant, as the text requires.
- Principal symbol, Pi, surjectivity onto Pi C^{0,alpha} = calL(C^{2,alpha}), uniqueness and hence equivariance of zeta: checked. A solution in slice gauge is a zero of Phi, hence of Pi Phi, hence of the form k + zeta(k, m, lambda).
- The isometry argument (d > 3 implies d = 6 implies u_0 constant) is correct.

**E.** I is closed (Cotton tensor continuous in C^3), open (Theorem 1 applies at every LCF element, including constant u and m_s = 3) and nonempty. Connectedness is enough; no path is needed.

**F.** Ground-state argument, d(w u^2) = 0, Smith theory (for p = 2 as well, since the action preserves orientation), freeness off Gamma, disk, flat connection, and Theta independent of r: all correct. N = r times a smooth positive function on the closure of Sigma.

**G.**
- Derived by hand from the conformal change g = N^2 (hhat + dtheta^2).
- `ref_orbit.py` solves the first two equations of (3.1) as power series to order 9 with random data. dkappa is of size 3 to 21 at the generic points, so the test is not vacuous.
- Residuals: (3.2) and (3.3) below 1e-44, (3.4) below 1e-48.
- The 3D tensor of (E_2) vanishes to 1e-30 exactly when the third equation of (3.1) is also imposed, and not otherwise. This confirms the claimed equivalence.

**H.**
- kappa = -1 on Gamma, the Cotton criterion (Schouten tensor of hhat + dtheta^2 plus conformal invariance), openness and closedness of {kappa = s}, and both determinant signs: correct.
- At a critical point the Hessian does not depend on the metric, so the determinants for h and hhat differ by a positive factor.
- Side result: among T^2-invariant metrics my shooting (b(0)/b_const from 0.004 to 60) found no solution regular at both ends except the round one (sign-change search on a grid of 467 values), so it offers no test case for part 2.

**I.** Apart from S2, no statement in Section 1 claims more than is proved, and I found no unstated hypothesis. (1.1) was rederived by hand for real m.

**J.** `check_R1.py` was run as "1 2" and "3 4" to respect the two-process limit; the code path is the same as in the default run.

## Presentation

- **P1 (l. 161-163).** The isometry-algebra paragraph can be replaced by one line. By the argument of l. 178 applied to the trace of (E_m), -m Lap u + (R - 3 lambda) u = 0, every isometry of g_0 preserves u_0; hence xi u_0 = 0 for every Killing field xi.
- **P2 (l. 73, 80).** "All equations below were derived ... in check_R1.py" is not true of (2.2), and no script tests the pole orders. Both are correct. *Repair:* say that (2.2) is elementary, or add it to the script.
- **P3 (l. 94-96).** q is given only implicitly. Explicitly (verified in `ref_q.py`):
  q = -l(l+1)/a^2 - (4(m+1)/m) K_theta + 8(m+1) a'b'/(ab) - 2(m+1) b'^2/b^2 + (4m+2) lambda/m.
- **P4 (l. 82-86).** Only t = 0 is treated. *Repair:* add "the same at T by t -> T - t, since xi_0 and xi_1 are given by local formulas in H_1 and G".
- **P5 (l. 124).** Say why chi = O(t) (V = O(t), xi_0 bounded, b' = O(t)), and that no condition at T is needed.
- **P6 (l. 150).** Ellipticity also uses that k is small, not only X.
- **P7 (l. 166).** calL is the derivative at (0; m_0, lambda_0), not for all (m, lambda).
- **P8 (l. 36).** "u = u(D)" should read "u is a function on D".
- **P9 (l. 191-198).** The second equation of (3.1) is used only to name S = Lap L - <dF,dL>; (3.2)-(3.4) follow from the first equation alone.
- **P10 (l. 237-241).** Not listed as sources or standard facts: Böhm's existence theorem (used in l. 30 and 32), zero sets of Killing fields, surjectivity of pi_1(S^3) -> pi_1(D), classification of compact surfaces.
- **P11.** Several letters have two or three meanings: q (l. 92, 143, 190), P (l. 58, 141), h, w, S.

## Not checked

- Section 4, and therefore the premise of the Remark in l. 233-234 (the cone-angle solutions).
- The novelty claims in l. 43-44; `/workspace/prior` was not opened.
- [GV]: not opened, so the remark on its proof in l. 140 is unverified. It is not used in the proof.
- The proof of HPW Theorem 1.5: skimmed, not refereed. Corollary 1 depends on it.
- Böhm's papers. I only found the first three or four solutions per m numerically.
- Textbook theorems (Schauder theory, pseudodifferential operators on Hölder spaces, Smith theory, strong maximum principle) were taken as known.
- My numerical tests are floating-point, for finitely many l, m and backgrounds, all reflection-symmetric. They support the proof but do not replace any step.
