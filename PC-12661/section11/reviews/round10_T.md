# Review round 10, reviewer T: A4(i), A4(ii), A5, A6, A7 and the constants

Reviewer: agent with a fresh context. Start 11:40 UTC (`date -u`). Files read before Part 1 was saved: the two instruction files and /workspace/prior/package/proof.md (lines 223-487, 575-1015, 1146-1390, 1392-1480, 1667-1734), nothing else under /workspace.

## PART 1 (blind)

Notation: "line n" = line n of proof.md. O general orbit surface of 10.3 (line 1227 ff.).

### A4(i) (points with grad f = 0)
(a) Proves: at a point with grad f = 0 the integrand of step (b) of Prop. 3.1 is still bounded below by the density in (3.7), with loss term 0 since ell(0)=0. The proof is a computation at ONE point of M: the invariant bulk density, tr K' = kappa f from the invariant form of (3.4), K'(X,eta) = -K(X,eta) for X perp eta, (1.5), mu_em >= |J_em|, (2.7) with C_S=1. Properties of the special surface that are used: none. No chart, no Z-bar, no theta.
(b) Needed at line 1288 (bullet "Proposition 3.1", "the computation is pointwise") for (11.5), hence for (11.6), (11.12)-free part of 11.6, Prop. 11.5(a),(b), and through Prop. 11.5(b) in (14.1), line 1671. It is needed MORE often here than in Part I in one respect: on every exceptional orbit grad f = 0 automatically (line 1190 region, end of 9.2(a)), but these are finitely many circles = null set of M; the statement holds there too since it is pointwise on the smooth 3-manifold M.
(c) Verdict: VERBATIM. Things to check, all fine: (1.5) holds on M (line 1235); (2.7) holds with the definition (11.3), because 2 pi rho-bar |zeta|^2 dA_qbar = |zeta|^2_qbar Y C_S dV with dV = 2 pi b dA_q - no nonvanishing of d rho-bar needed; K^eps(X,eta)=K(X,eta) for X perp eta needs only nu perp eta, true on each Sigma_i; collars of different Sigma_i must be disjoint (choice of chi_Sigma). The null set to be thrown away is Gamma (all arcs AND circles) instead of "the axis"; exceptional orbits and critical points of rho-bar need no exclusion (rho-bar>0 there, Y finite).

### A4(ii) (divergence theorem for X = (Y/N)(P(xi)+kappa f xi) on B_R)
(a) Proves: int_{B_R} div X dV = flux through Sigma + flux through dB_R, although Y = rho-bar/b is 0/0 on the axis. Uses (Y1) Y bounded, C^1 off the axis up to Sigma and dB_R from inside; (Y2) grad Y in L^1. (Y2) from (2.9). (Y1) by regularity in the doubled picture |Z|>=r_0 (global chart), with the conjugate function z-bar = 0 on Sigma (z-bar global: simple connectivity, one boundary component), and integration of d rho-bar along the arcs r = const (the coordinates theta, r on all of B_R); tube T_eps={rho<eps} (rho global).
(b) Needed at line 1288 ("the boundary terms are the same") for (11.5); the same kind of argument is needed for (6.3) in Lemma 6.2, line 1292 and (11.13) line 1375 (multiplication of (3.6) by zeta^2 f Y N). In (11.10) and (11.12) it is not needed because theta_j and Theta vanish near Gamma.
(c) Verdict: WITH CHANGES (statement true, argument local, but the text uses four global objects). Changed argument:
 1. (Y2): (2.9), E<infinity, must come from Lemma 11.2 (line 1278): the paragraph "Convergence" of Lemma 2.3 with the finitely many extra finite fluxes. Then the same Cauchy-Schwarz line, with (2.7) from (11.3). Order: Lemma 11.2 before Prop. 3.1; no circularity, since Lemma 11.2 does not use A4.
 2. (Y1) near an interior point of an arc or a circle of Gamma: q extends smoothly and evenly by reflection in Gamma (for eta = x d_y - y d_x the slice y=0 gives q_xx = g_xx - g_xy^2/g_yy etc., smooth, with the right parity). f is a smooth invariant function, N constant near Gamma, so q-bar is smooth and even. The odd extension of rho-bar is a weak, hence smooth solution. So rho-bar = dist * smooth, b = dist * smooth positive; Y smooth and positive. For a circle of Gamma the doubled collar is an annulus; nothing else changes.
 3. (Y1) near sigma_i including the two poles: take a simply connected neighbourhood of the closed arc sigma_i, doubled across Gamma at both ends (Fermi coordinates of g about Sigma_i: circle x [0,s_0), smooth metric q-bar because f and N are smooth on M). df=0 along sigma_i, conormal derivative 0, so a local conjugate z-bar_i exists there and is constant on sigma_i; subtract the constant; Dirichlet regularity gives z-bar_i smooth up to sigma_i, then d rho-bar = conjugate. (Or directly Neumann regularity.) No global z-bar is needed. This covers a component of Gamma between Sigma_i and Sigma_j (two poles at its two ends).
 4. Near dB_R, including Gamma_± ∩ dB_R: literally as in A4, dB_R lies in the end r>R_0 where (rho,z) exist; transmission regularity is local. A critical point of rho-bar on r=R is harmless: only C^1 up to the boundary from inside is used, not d rho-bar != 0.
 5. rho-bar <= C b near Gamma ∩ \bar B_R: integrate d rho-bar along curves of length <= C dist to Gamma that stay in \bar B_R: arcs r=const near dB_R, curves d_{Sigma_i}=const near the poles, q-normal geodesics of Gamma elsewhere (Gamma ∩ \bar B_R compact, finitely many pieces). 
 6. Tube: T_eps={b<eps}∩B_R instead of {rho<eps}. b vanishes exactly on Gamma, |grad b|=1 there, so for small eps the wall {b=eps} is a union of finitely many smooth curves of bounded length, transversal to sigma_i and to dB_R (at the poles grad b is tangent to sigma). Area of the wall 2 pi eps * length = O(eps).
 7. Exceptional orbits: X is a C^1 invariant vector field on the smooth manifold B_R near them: rho-bar lifted to the slice D_l is bounded, q-bar-harmonic off one point, so smooth (removable singularity), b>0. The divergence theorem is on M, so no boundary term. Critical points x_i, y_j: Y is C^1 there, X contains no alpha, no flux. (Contrast with Lemma 11.2.)

### A5 (C^{1,alpha} up to Sigma for inputs)
(a) Proves (A5.1): |rho-hat|_{C^{1,alpha}(D_a)} <= C(K_0), also when f is not constant on Sigma. Uses: the global chart (log r, theta) in which q is conformal and Sigma straight; the weak form (W) with test functions not vanishing on Sigma, taken from (F1), i.e. from the global map Upsilon (measurable Riemann mapping, simple connectivity, one boundary circle after doubling); rho-hat <= pi R (A1) for the L^2 bound; covering of D_a by squares (no cone points).
(b) Needed at line 1290 ("Section 4 and Theorem 4.1", "interior regularity, and regularity at Sigma (where local conformal coordinates of q that make sigma straight replace (log r, theta))"), i.e. for the compactness of the fixed point map. Nowhere in 11.4-11.6 or in 12-14 except through the existence of a solution.
(c) Verdict: WITH CHANGES. Statement true. The argument for (W) by (F1) FAILS (there is no Upsilon), but it is replaced by something simpler.
 1. (W): rho-hat = chi_c rho + u' with u' in the Hilbert space H of Lemma 11.1(i) (line 1267): functions with finite Dirichlet energy that vanish on Gamma only. The variational equation holds for all test functions in H, with no condition on sigma. This IS (W), for every measurable uniformly elliptic q-bar equal to q outside B_R. One has to say that Lemma 11.1(i) (existence, uniqueness, rho-hat >= 0) is needed for the inputs, while 11.1 (line 1252) assumes f=T on Sigma; its proof does not use it.
 2. L^2 bound: not even A1 is needed. The energy of u' is <= C(K_0) from the variational equation (the functional is supported where chi_c' != 0 or in B_R), and a Friedrichs inequality on O ∩ B_R (functions vanishing on Gamma ∩ B_R, connected compact piece) gives |rho-hat|_{L^2} <= C(K_0). With a version of A1 for general O one can keep pi R.
 3. Charts: near each point of sigma_i that is not a pole any smooth chart (s,t) with sigma_i={s=0}, O={s>=0}. A = sqrt(det) q-bar^{-1} has det 1 in every chart, is C^1 with C(K_0). q need not be conformal to ds^2+dt^2 (ellipticity constant changes by a factor from the data). Steps 1-3 (tangential difference quotients, even reflection with P(A o iota)P, Meyers, algebraic recovery of rho_ss) use only the straight boundary. Verbatim after that. D_a stays away from the poles because b >= e^{-2j_a}/2.
 4. Exceptional points e_l in D_a: work on the slice D_l with the lifted smooth metric; lifted rho-hat is in W^{1,2}, a point has capacity 0, so the equation holds across; f is C^2 on M so its lift is C^2 on D_l. Interior steps on the slice. If e_l is a critical point nothing changes.
 5. Finitely many charts, number depending on the data, j_a, R.
 The consequences (Y-hat, N-hat, coefficients of (5.2)) are verbatim.

### A6 (continuity and compactness of T)
(a) Proves T continuous into C^2 x C^1(D_a) x R and compact. Special features: only in Step 2, the inequality int_0^pi u^2 <= int_0^pi u_theta^2 on each half circle r = const (theta on all of B_R).
(b) Line 1290 ("with the continuity in the energy norm given in 5.1").
(c) Verdict: WITH CHANGES in one line, otherwise verbatim. Replace the circle-wise inequality by a Friedrichs inequality |u|_{L^2(O∩B_{R'})} <= C(R') |grad u|_{L^2(O∩B_{R'})} for u=0 on Gamma∩B_{R'} (connected, compact, Lipschitz boundary, Gamma∩B_{R'} of positive length; by contradiction and Rellich; near a cone point the cone metric is bi-Lipschitz to a flat disc). The constant depends on O and R'. Step 1: verbatim. Step 3: verbatim with A5 changed. Step 4: Schauder on the compact smooth 3-manifold \bar B_R with boundary Sigma_1..Sigma_N, dB_R; uniqueness from the zero order coefficient < 0; exceptional orbits are ordinary interior points of M. e-hat: local integrand. The degree argument at sigma=0 does not see the topology.

### A7 (three-dimensional region)
(a) Proves the C^{2,gamma} bound for f on E_3 up to Sigma and dB_R, uniformly in sigma, from Krylov + interior gradient Hoelder + interpolation + Schauder. Uses that M is a smooth 3-manifold with smooth boundary, N=delta on U_3, f = const on each boundary piece, 0<=f<=T, |grad f|<=C_*. No property of the special orbit surface; "two caps" and "sphere dB_R" are only a count.
(b) Line 1290 ("All other arguments of Section 5 are local"), for the a priori bound that closes the Leray-Schauder argument.
(c) Verdict: VERBATIM up to the count: 2 N_Sigma caps; the tubes {b<e^{-2j_a}} now include tubes around arcs between two Sigma_i and around circles of Gamma (these have no boundary: interior estimate only). Finite number of charts, depending on data, j_a, R. Exceptional orbits are not in {b<e^{-2j_a}} for large j_a and not in {r>R/4} (r<=R_0<R/4 on them); even if they were, M is smooth there. The complementary region is in D_a, where 5.5 is used with local charts at sigma_i and slices at e_l (that is not part of A7, but the last sentence of A7 leans on it).

### Constants (11.6)
Which constant may depend on what (order delta, M; eps_2; T; R_1,R_3,R; j_a; gamma; eps_1):
- eps_2^0, A_0, t_*, Phi_0 (Lemma 6.3): data, delta, M. Must not depend on T, R's, j_a, gamma, eps_1.
- C_12: data only (it enters T_0). T_0 (Prop. 11.4): data, delta, M, C_12, h; not on R's, j_a, gamma, eps_1. C_13, C_14: data, delta, M (and C', eta); not on T, R, Lambda. (log(R/R_3)=log 4+1/eps_2 is what saves the lambda_r term.)
- R_*: data, T, M, delta, eps_2; not on R_1, R_3, R.
- C_10 of (11.13): L_n, T, M, data; NOT on R', R_1, R_3, R, because R_3=R_1 exp(C_10/h) and R<=R_1^2 are imposed afterwards.
- the constant C_rho in "rho-bar <= C_rho R on B_R": must be DATA-ONLY (absolute or at least independent of R), and the bound must be linear in R. It enters (6.4): int_{R_3/2<r<R_3} Y dV <= C_rho C R R_3^2, and the factor (lambda_1 eps_2 T M/R_3)^2 e^{1/eps_2} R_3 -> 0 as R_3 -> infinity. With rho-bar <= C R^2 the factor would be (..)^2 e^{2/eps_2}, which does not become small: the order would break. The same for err_R <= C R^{3-2 vartheta} (step (d) of Prop. 3.1), and (11.13) (<=C L' R).
- C in Lemma 11.3: may depend on R (j_a is chosen after R), not on j_a, gamma, eps_1.
- C(R,T,M) in Lemma 6.2(ii): not on eps_1.
- Y_max: R, j_a. gamma_0: M, delta, R, j_a; not on eps_1.
- C_* of Section 5, C(K_0) of A5, the Poincare/Friedrichs constant of A6, number of charts of A7: may depend on ALL parameters. They are used only to prove existence for fixed parameters and appear in no inequality of 6 or 11.4-11.6.
Answer: rho-bar <= pi R instead of 4R is harmless (smaller; any data-only multiple of R would do, and if the constant were larger than 4 only Y_max=8R e^{2j_a} would have to be enlarged). A Poincare constant depending on R is harmless (Section 5 only). Dangerous would be: a superlinear bound for rho-bar, a constant C_rho depending on T or on later parameters, or an energy bound C(1+R) used where a data bound is needed (it is used only for the choice of j_a, line 1384, which is correct).
The hypothesis A_ax<=1 of Lemma 6.3 / Prop. 11.4: T_0 is defined before j_a, but the hypothesis is verified after j_a, by A_ax <= C(lambda_1/j_a)^2(j_a R+E) and the crude bound E<=C(1+R), which uses (11.6), (6.4), Lemma 6.2(ii), rho-bar<=4R, NOT Lemma 6.3 or Prop. 11.4. No circle.

### Blind verdicts
A4(i) verbatim; A4(ii) with changes; A5 with changes (argument for (W) fails and is replaced, statement true); A6 with changes (one line); A7 verbatim (count of caps); constants: order not endangered as long as rho-bar <= C R with C from the data only.
Tue Dec 29 11:43:39 UTC 2026
Part 1 saved at the time above; not changed after this line.

## PART 2 (opponent; opened /workspace/section11/carryover.md at 11:43 UTC)

Read: introduction and outcome table, B0, B1a, B1b, B2, B3 (Lemma B.5 with consequences, Prop. B.6'), B4-B9, B.R; the stored outputs of check_coupled_system, check_coupling, check_constants. Errata to my Part 1 (left unchanged there): the passage on exceptional orbits is line 1181, not 1190; "(11.12)-free part of 11.6" is a slip, read "Section 11.6".

### Comparison with Part 1
The verdicts agree on every item. Differences in the argument:
1. A4(ii). I kept the tube and (Y2), which needs (2.9), hence Lemma 11.2 first. B4 proves more: Y is a positive C^infinity function on the compact manifold B_R (Lemma B.7), so X is smooth, no tube, no (2.9). Who is right: both; B4 is the better proof. I checked each case of Lemma B.7 by hand: parity of q-bar under t -> -t in (Gamma) and (P) [q-bar_tt even, q-bar_td = N^2 f_t f_d odd, 0 on d=0 because f=T there and 0 on t=0]; odd extension of rho-bar with free test functions on d=0, so Neumann regularity on a smooth half disc without a corner; Y = h_1/beta~ is a smooth function of (t^2,d), hence smooth on M up to Sigma; at Gamma ∩ dB_R the interface is crossed transversally by the reflection theta -> -theta, theta^2 is a smooth function of sin^2 theta. The case "axis meets r=R", "poles", "circle of the axis", "arc between two Sigma_i", "e_l" (also e_l = critical point) and "critical point on r=R, off the axis" are all covered (only smoothness from inside and rho-bar>0 are used).
2. A5, L^2 bound: I used the energy and a Friedrichs inequality, B5 uses 0<=rho-hat<=pi R from B1a. Both correct; B1a is stated and proved for every measurable q-bar of B0, so for the inputs.
3. A6: same change. B6 adds the density of functions with bounded support, which I had not mentioned; it is needed because (B0.3) is stated for bounded support. The inequality int_{k<r<2k} phi^2 r^{-2} <= int |grad phi|^2 is correct (angular inequality for r>R_0).
4. A7: same count (2 N_Sigma caps, circles without caps). B7 also treats the two-dimensional part of 5.5 that A7 quotes (q_12=0 on sigma is needed only for the continuity of the reflected matrix); correct: d_2 f=0 on sigma gives q-bar_12=0.
5. Constants: same picture; B8 has in addition R_5 (optional) and the tube condition for j_a.

### Attempts to refute (what I tried)
- B0/B1a as tools. Lemma B.1 at a pole (two reflections, lambda=1) and at e_l (F^p), Lemma B.2 (connectedness of O minus Gamma, evenness at sigma), B1a Steps 1-3: I re-derived them, no error. Independent cross-check of the bound: the second proof in B2, sum n b_n^2 R^{-2n} <= R^2, re-derived by hand (the integral of rho-bar d_r rho-bar r is (pi/2)[r^2 - sum n b_n^2 r^{-2n}]); it gives rho-bar <= 1.4R + R sqrt(log(1.96/0.96)) = 2.245R. So rho-bar<=4R does not depend on A1.
- B4(i): density computation at grad f=0 repeated: V Q(K')+2 kappa f V tr h = N(|K'|^2+(kappa f)^2). Correct; pointwise; (2.7) with (11.3) needs no d rho-bar != 0.
- B4(ii), Lemma B.7: symbolic and numerical tests below. The remark "Lemma B.3(a) alone is not sufficient at a pole; for a structure that is not orthogonal there Y is 0 or unbounded" is also correct (exponent pi/(2 angle)-1; tested). It does not concern inputs f in C^2_ax: there f_t=0 on Gamma, so q-bar_td=0 at the pole.
- (11.10), (11.12) at an e_l with rho-bar(e_l)>delta'': B4 does not name this case, but it says "Lipschitz functions", and a cone is bi-Lipschitz to a disc; or integrate on M, where N grad f/W is smooth. No gap.
- B5: weak form in (b) with free test functions = (B0.3) with natural boundary condition; signs of the even reflection re-derived; Meyers used only in the interior; slices (capacity of a point). No error.
- B6: (B6.1): connectedness of O∩B_R (path argument through the sphere dB_R) correct; Gamma∩B_R has positive length since Gamma_± reach r=R. No error.
- B7: r(e_l)<=R_0<R/4 and b(e_l)>0, so E_3' contains no e_l for large j_a. No error.
- B8, the four places that had not been reviewed:
  (1) Sentence before the first table. c_I and 1.5(a),(b),(d): data only on general M (10.3; 9.2(a)). C in (3.8): from d_Sigma, chi_Sigma: data. C in |grad lambda_r|: 2 sup|grad log r| r: data. Lemma 6.2(i): absolute once R_3>=R_* and N<=3M. (11.8): absolute (the reflection rho -> Lambda^2/rho at most doubles the Dirichlet integral: re-computed). (11.12): sup H^+, |sigma|, W_sigma: data. So "absolute or data only" is TRUE. Two inaccuracies, see F1, F2.
  (2) "The hypothesis A_ax<=1": TRUE. Chain: (11.6) [Prop. 3.1, Lemma 11.2], (6.4) [Lemma 6.2(i)], Lemma 6.2(ii), B1a, Lemma 11.3; none uses Lemma 6.3 or Prop. 11.4. Solved as a linear system: E <= 2(16 pi m + 4 C_H R + 1) for j_a >= J(R,lambda_1), and A_ax -> 0 as j_a -> infinity.
  (3) Row of gamma_0: TRUE. gamma_0 is defined by (4 gamma Ymax/M)^{1/gamma} <= 5/4, gamma_0>=10, Ymax=8R e^{2 j_a}; on D_a Y <= 4R*2e^{2 j_a}. (N1), (N2) tested numerically, also that they fail if gamma is fixed before R, j_a. (N4) depends on gamma_0 through (N2). (N3), (N5) do not.
  (4) Last sentence: TRUE. B2, B4 give no constant; B3 gives R_5(data, delta, T), chosen between T and R; eps_1<=2T/R^2 comes last. Dependency graph of both tables: no cycle, order respected.

### Tests (scripts in /tmp/refT_round10)
- t1_sympy.py: (B0.2) from a general invariant tensor (h_tt=a+bt^2, h_tphi=ct^3, h_phiphi=at^2, Q=a+bt^2-c^2t^4/a, Q(0)=beta~(0)^2) and the parities of q-bar: all exact.
- t4_pole.py: finite elements at a pole with a non-diagonal q-bar: Y(0)=0.7628>0, linear coefficient in t -3.7e-4 (0 up to the error of the cubic fit), stable for n=40..320. Non-orthogonal structures: exponent of Y 0.499 (predicted 0.500) and -0.249 (predicted -0.250).
- t6_interface.py: the same at Gamma ∩ dB_R with a jump of q-bar: Y smooth and even in theta from inside; one-sided dY/ds 1.743 (inside), 0.884 (outside), ratio = A^{ss} = 0.507 as it must be.
- t2b.py: 4000 random parameter sets, 0<Y<=2Ymax, gamma>=gamma_0: max N/M=1.875<=3, N=delta exactly where lambda=lambda_1. With gamma=20 fixed before (R,j_a)=(1e6,40): N/M=161. So the place of gamma in the order is necessary.
- t3_graph.py: dependency graph of B8, no cycle; two mutations (C_10 depending on R; crude-bound constant depending on j_a) are detected as cycles.
- t5_crude.py: the linear chain of the crude bound, see (2).
- The numbers quoted at the end of B7 agree with the stored output (E'=585.7/586.0, 53018 nodes, max S=2.13, 0.9895R, N=Y=0.6397, flux at e 3.4e-4/1.9e-4). I did not rerun that script.
- t7_64.py: with rho-bar <= C R^s the power of R_3 in the inhomogeneous part of (6.4) is s-2 and that of R in err_R is s+2-2 vartheta. So "R, linearly" in the first row of the second table of B8 is the right requirement (s=1 gives -1 and 3-2 vartheta<0).
- t8_friedrichs_input.py: an input with f oscillating along sigma (chart (b) of B5, free test functions): the conormal flux at sigma tends to 0 (1.7e-5, 2.2e-3 at n=320) although d_d u != 0 there (0.29, 0.48), and the discrete derivative of grad u stays bounded up to sigma.
- grep over lines 1296-1390: no Poincare constant, no C_*, no C(K_0), no reference to Section 5. So the last row of the second table ("not in 11.4-11.6") is true.

### Findings
FATAL: none. GAP: none.

F1 (MINOR). B8, second table and the sentence before the first table. The constant C of the crude bound E <= C(1+R) (11.6, line 1384; 6.6) is in neither list. It is not one "that no repair touches": it contains rho-bar<=4R on sigma (B1a; the row of j_a says so). The non-circularity of the choice of j_a, and with it the paragraph "The hypothesis A_ax<=1", rests on the fact that this C does not depend on j_a, gamma, eps_1; this is true but not said. (By the convention of [A], C means "data only".) Fix: add the row "constant in the crude bound E<=C(1+R) | everything chosen before j_a | data; uses rho-bar<=4R on sigma, h small, j_a>=j_a(R,lambda_1), eps_1<=eps_1(R,T,M)", e.g. E <= 2(16 pi m^+ + 16 pi R |sigma| sup H^+ + 1). No verdict changes.

F2 (COSMETIC). Same sentence: Lemma 6.2(i) is listed among the constants "that no repair touches", but B1a says that Lemma 6.2 uses N<=3M, i.e. rho-bar<=4R through (N1). The value is unchanged (3 is absolute for gamma>=gamma_0). Say "whose value no repair changes; Lemma 6.2(i) uses B1a only through N<=3M", as in the row of eps_2^0.

F3 (COSMETIC). B8, rows eps_2 (first table) and eps_2^0,... (second table): "which give the coupling properties (N1)-(N4)". By B1a, (N3) and N>=delta do not need the bound; what needs it is the upper half of (N1), (N2), (N4). The row of gamma_0 has it right.

F4 (COSMETIC). B4, last sentence ("In [A 11.5] ... Stokes' theorem holds for these Lipschitz functions"): an e_l with rho-bar(e_l)>delta'' lies in the support of theta_j and Theta and is not mentioned. Add: "also near the e_l, since a cone is bi-Lipschitz to a disc" (or: on M, where N grad f/W is smooth).
- t9_bound.py: 4000 random exterior data with sum n b_n^2 = R^2 (the inequality behind (B2.3)): max of rho-bar on r=7R/5 is 2.15R <= 2.245R < pi R. Independent support for the tool B1a.

### Table

| Item | My blind verdict | Verdict of the write-up | Result |
|---|---|---|---|
| A4(i) | verbatim | verbatim | NOT REFUTED |
| A4(ii) | with changes (local charts, tube {b<eps}) | with changes (Y smooth on B_R, no tube) | NOT REFUTED (stronger than mine; F4 cosmetic) |
| A5 | with changes ((W) from (F1) fails as an argument, replaced by the definition; charts; slices) | with changes (the same three) | NOT REFUTED |
| A6 | with changes (one line, Friedrichs/Poincare) | with changes (one) | NOT REFUTED |
| A7 | verbatim (count of caps) | verbatim (count of caps) | NOT REFUTED |
| Constants, order of the choices (B8) | order not endangered if rho-bar <= C R with C from the data only | order not affected | NOT REFUTED (tables: one row missing, F1; wording F2, F3) |
| B8, sentence on the constants not listed | - | absolute or data only | true; not complete (F1), wording (F2) |
| B8, "The hypothesis A_ax<=1" | not circular | not circular | NOT REFUTED |
| B8, row of gamma_0 | M, delta, R, j_a | M, delta, R, j_a | NOT REFUTED |
| B8, last sentence | - | B2-B4 give no constant except R_5 | NOT REFUTED |

Counts: FATAL 0, GAP 0, MINOR 1 (F1), COSMETIC 3 (F2, F3, F4).

### What I did not check
Proposition B.6 and the proof of Proposition B.6' (I only checked what R_5 depends on); the proofs of B1b, B2 and B3 beyond Lemma B.5 with its consequences and the parts used above; the sources in B.R (I opened none; Meyers' estimate, transmission regularity, Krylov's estimate, Schauder estimates, the Hopf lemma for Lipschitz metrics and the measurable Riemann mapping theorem are taken from memory). I did not rerun checks/check_coupled_system.py; I only compared the text with its stored output. The analytic steps (a)-(e) of A7 and Steps 1-3 of A5 I read and followed, but I did not test them numerically except for t8. My finite element tests treat single charts (a pole, a point of Gamma ∩ dB_R, a piece of sigma), not a whole surface with several components. I did not re-check Section 5.4 and 5.5 of the package beyond the places that A7 and B7 quote.

Finished Tue Dec 29 11:56:46 UTC 2026. Part 1 was not changed after 11:43:39 UTC.

END OF REPORT
