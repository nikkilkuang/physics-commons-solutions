> **Note (added when this package was prepared).** Below is the raw work log of the autonomous run, unchanged. It was written while the work went on: it contains claims that were later corrected, superseded or dropped from this submission (among them Theorems N, P, Q and the statements on data that coincide with Kerr data near infinity), and it names scripts and files of the original run, of which only the ones in `verify/` are part of this package.
> Times are UTC. The log corrects eight of its own time stamps, each in a note just after the entry concerned (lines 31, 72, 126, 387, 436, 446, 611 and 614 of this file). On 2026-12-23 the entries stamped 10:40, 11:12 and 12:20 were written at about 09:35, at 11:07 and at 11:58, and the time range in one heading should read 21:04–21:30. On 2026-12-24 the times 00:20 and 00:26 should read 00:14, 00:57 should read 00:55, and the end times in the headings of two entries written at about 08:16–08:17 are wrong.
> At 13:31 on 2026-12-23 the numerical part of the check `check_H4_ingoing_invariant.py` failed because of a bug in the test (wrong profile function), and it passed at 14:14 after the fix. That check concerns the range 3 ≤ z_0 < 4, not Theorem A. The check names (A1, …, H4, …) are serial labels; check H4 has nothing to do with the hypotheses (H_4) and (H_4') of the solution.

---

# Work log (append-only, UTC timestamps)

## 2026-12-23 09:08 UTC — start
- Read task.md. Problem: PC-005848, generic nonvanishing of the t_*^{-3} tail coefficient in Hintz's Theorem 13.5 (arXiv:2606.28253, Sec. 13.2, Remark 13.6, p. 323).
- Plan: (1) get source paper, read Thm 13.5 + Remark 13.6 + context; (2) search arXiv for newer work; (3) decide on approach; (4) prove / compute; (5) write up.

## 2026-12-23 09:30 UTC — source paper read (Sec. 13, Defs 5.x, 10.1), first idea
- Downloaded arXiv:2606.28253v2 (TeX + PDF) to sources/hintz2606. Thm 13.5 = \ref{ThmSt3}; Remark 13.6 = \ref{RmkSt3Sharp}.
- Key structural fact (Def. DefExP/DefDMetBasic): \slpi_0 h (trace-free spherical part) has scri^+ index set \cE_scri^C u (1,0), with min Re \cE_scri^C > 1+2 gamma^Ups: NO rho_scri log rho_scri term.
- Heuristic: t_*^{-3} r^2 (l=2) in compact sets matches onto a homogeneous degree -1 linearized vacuum solution at iota^+, curvature homogeneous of degree -3, regular at r=0. Spherical mean of Cartesian curvature components then = c * t/(t^2-r^2)^2 ~ c/(r u^2) at light cone => needs r \slpi_0 h ~ log u. EXCLUDED by the function space. => conjecture: scal_2 = vect_2 = 0 for ALL data (negative answer), improved decay.
- Physical cross-check: nonlinear memory source (null dust, T = F(omega) r^{-2} delta(u) k k) has retarded field k k/(k.x), pure gauge inside the light cone.
- To do: verify h_{b,s2}^{(-2)}, h_{b,v2}^{(-2)} definitions; literature search; then sharp-rate part (data exponents z0 in (1,2) => t^{-2-z0}?).

## 2026-12-23 09:50 UTC — literature found (INSPIRE; arXiv API gave 429 so stopped using it)
- Rostworowski 2612.00198, 2612.11693 (Dec 2026, after task's search date): 2nd-order tails vanish on Minkowski (axisym., twist-free, l=2,4 seeds; perturbative, master scalar), tails appear at 3rd order at rate r^{l+1}/t^{2l+2}. Consistent with my conjecture; does NOT treat Hintz Thm 13.5 or t_*^{-3} coefficient or black holes rigorously.
- To read: Gajic-Kehrberger 2511.23242, Luk-Oh 2404.02220, Ling-Wong 2603.20379, Ling-Shah-Wong 2503.19967, Kehagias-Riotto 2504.06224, Cardoso+ 2405.12290.

## 2026-12-23 10:40 UTC — proof strategy fixed
- code/flat_spin2.py: flat s=+2 Teukolsky l=2: general sol. psi = r^-5 [F(u) - sum_{k<=4} (-2r)^k/k! G^(k)(v)]; regular at r=0 iff F=G. Homog. degree -2-z regular sol. has light-cone (ingoing) coefficient binom(2-z,4)(2r)^(3-z) (or log-derivative at z=1,2,3): nonzero. For z=1: -(1/3) r^-3 vs value -16/15 t^-3 at r=0.
- => Thm A (vanishing): R_{0a0b} of iota^+ leading coeff must be o(r^-3) at light cone by the function space of Thm 13.1/13.5 => coefficient = 0. This needs NO assumption on log terms at iota^+.
- Plan Thm B (sharp generic rate): conservation of r^{-2-z} coefficient of Psi_0 along scri^+ via NP Bianchi (N0)-(N3), for z<3; matching I^0 -> scri -> iota^+ -> K^+; rate t_*^{-2-z0}, z0 = min Re E_0 in (1,3).
- Genericity: explicit open dense set depending only on leading data coefficients (dimension argument, no continuity of final boost needed).

## 2026-12-23 09:45 UTC — correction + status
- CORRECTION: the previous entry is stamped "10:40 UTC" but was written at about 09:35 UTC (clock misread; `date -u` at 09:42 confirms). All later stamps come from `date -u`.
- Re-read source TeX: index sets at scri^+ (Def. DefExP, eqs. EqExPOther): slpi_0 h: E_scri^C u (1,0); pi^C h: E_scri^C (min Re > 1+2 gamma^Ups); h_01: u (1+(1-e)gamma,0); h_1b: u (1+gamma,0); h_11: u (1,0) u ...; no rho log rho term anywhere at order 1. Thm 13.5 as in task: h in H_b^{oo,(E_0,4+eps_0),(<E_scri^C>,4+eps_scri),(E_+,4+eps_+),((3,0),3+eps_K)}.
- Detailed plan for Thm B written down: scri^+ transport of W-components with exact Bianchi identities in a null frame adapted to g; exponents bookkeeping gives Psi_0^{[p]} u-independent for Re p<4 (even <5).

## 2026-12-23 10:00 UTC — checks A1, A2, A3 pass
- code/check_A1_psi0_formula.py (4.5 s): TF part of linearised R(e0,ea,e0,eb) depends only on h00, h0a, h_ab^TF; on h_ab = c(u,w) r^-p it equals -(p(p-1)/8) c r^{-p-2}: vanishes for p=1 (and 0). Residuals 0.
- code/check_A2_regular_solution.py (2 s; first version with sympy simplify was too slow (>10 min) and was killed; second version needed 160 digits near the light cone): explicit TT-gauge l=2 solutions with generic STF tensor C, z=1,1.25,1.5,1.75,2,2.5: vacuum identities hold to 1e-150; ratio Psi0(t,0)/(light-cone coefficient) = 3.19994, 3.32971, 3.39403, 3.36350, 3.19991, 2.26267 vs predicted (32/5)(3-z)2^(z-3) = 3.2, 3.32978, 3.39411, 3.36359, 3.2, 2.26274.
- code/check_A3_indicial_curvature.py (3 s per type): with Hintz's E^Ups, E^C (sample parameters) the rho^-2 indicial solutions of type s2, v2 are unique up to scale, satisfy DRic=0 + gauge condition, and have CONSTANT curvature: s2: E_ij = -21/32 C_ij, B=0; v2: E=0, B_ij = -45 C_ij. Bug found on the way: sympy nsimplify silently approximates big rationals -> replaced by exact evaluation.

## 2026-12-23 10:13 UTC — NP identities, exact nonlinear Teukolsky identity, first linear evolutions
- code/check_B1_np_equations.py (7 s): on Kasner(-2/7,3/7,6/7) with a generic position-dependent null tetrad (all spin coeffs and Weyl scalars nonzero): NP Bianchi (1)-(8) residuals < 1e-56; exact identity [D1 A - B1 C - 3Psi2 + 3(sigma lam - kappa nu)]Psi0 = 4 sigma delb Psi1 - 4 kappa Delta Psi1 + [4 delb sigma - 4 Delta kappa + 4kappa(5gamma+gammab-mub) - 4sigma(5alpha-betab+taub) - 10 Psi1]Psi1, residual 7.6e-44. Every term on the right has a factor Psi1 and a second small factor => allows z0 up to 3.
- code/check_B5_rw_evolution.py (1.3 s per run, h=0.1, tmax=4000): Schwarzschild RW l=2 with data r^{1-z}: ratio measured/predicted c_z r^3 t^{-2-z} at r=10: z=1.5 (A=1,B=0): 1.0329,1.0165,1.0082,1.0046,1.0031 (t=410,810,1610,2810,4000); z=1.5 (A=0,B=1): .9583,.9791,.9894,.9938,.9956; z=1.2 (1,1): .513,.755,.877,.930,.952 (error halves per doubling); z=2.5 (1,.5): .970,.985,.993,.999,.991 (roundoff noise at late t). Local powers -3.50, -4.49: prediction -(2+z) confirmed, incl. absolute coefficient.
- Millet arXiv:2302.06946 opened: Prop. 6.40 (explicit kernel of static Teukolsky operator, horizon-regular solutions) and Prop. 7.1 (invertibility at zero energy for -3/2-s-|s|<l<-1/2) are what the K^+ step needs.
- Decision: Theorem B for all z0 in (1,3) using exact NP equations; bound O(t^{-min(2+z0,5)+delta}) for ALL data; genericity via leading data coefficient + constraint lemma.

## 2026-12-23 10:18 UTC — checks A4, B2, B3/B4 pass; Millet's spaces read
- code/check_A4_radial_solutions.py (1.5 s): derivation of (T)_l residual 0; Psi_{l,z} = r^{l-2}(t+r)^{-l-z} 2F1(l-1,l+z;2l+2;2r/(t+r)) solves (T) for l=2,3,4,5,7, real and complex z (residual ~1e-60); light-cone limit = 1/kappa_l(z); independent ODE integration agrees to <=1e-5 relative.
- code/check_B2_frame_orders.py curv (2.5 s; gamma=0.1, e=0.3): measured r-decay slopes at scri^+ of spin coefficients and Weyl components for a metric with exactly the allowed leading terms: kappa 2.229, sigma 2.000, nu 1.1, lam 1.0, tau/pi/eps/beta/alpha/mu 1.23, gamma 1.07, rho 2.067; Psi4 1.0, Psi3 1.23, Psi2 2.23, Psi1 2.23, Psi0 3.23. All >= the orders used in the proof.
- code/check_B34_corner_and_tidal_formula.py (3.5 s): moving Schwarzschild mass has (Psi0..Psi4) orders 5,4,3,3,3 at fixed u; boost law |Q'(w)| = A(w)^{-z}|Q(w~)| (z=1.3,1.8); tidal formula E0_ij = -(1+z)<E_ij> + <d_t E_ij> to 1e-11 for z=1.25,1.5,2.5.
- Millet 2302.06946: W^{r,l}_sigma = {u in \bar H_b^{r,l} : \hat T_s(sigma) u in \bar H_b^{r,l}} (graph norm), read in Sec. 6.4.
- Next: write solution.md (Theorem A first), README.md.

## 2026-12-23 10:35 UTC — simpler and stronger proof of the sharp rate; check C1
- Re-derived Theorem B. (1) scri^+: one pass (8)->(7)->(6)->(5) of the NP Bianchi equations; only a-priori orders needed: Psi_0,Psi_1,sigma in O[2], everything else O[1] (pure boost-weight counting). (2) iota^+: for orders w<4 linear flat theory, for 4<=w<5 exact nonlinear Teukolsky identity (check B1). (3) K^+: static operator inverted on weights r^-alpha, 0<alpha<5 (Millet Prop. 7.1).
- Consequence: for z0 in (1,2) the result needs only Theorem 13.1 of the source (fully proved there, data remainder 3+eps0), NOT the sketched Theorem 13.5. For z0 in [2,3) Theorem 13.5 is used.
- code/check_C1_kerr_static.py (0.6 s): NP operator vs Millet's T_2: first run "FAIL" with residual exactly 2.0 = my sign guess was wrong; correct identity 2 Sigma P psi = Delta^-2 T(Delta^2 psi), residual now tiny. Horizon-regular static l=2 solutions = degree-4 polynomials p_m, normalised profile R_m -> 1 at infinity; for m=0 or a=0 R=(Delta/(r^2+a^2))^2, zero on the horizon, nonzero outside.
- Opened Gajic-Kehrberger 2202.04093 (linear "dictionary" scri^+ <-> i^+, modified NP charges; spin 2 only announced/heuristic) = prior art for the linear mechanism; Chrusciel-Delay gr-qc/0301073 (constraint operator, weighted spaces).

## 2026-12-23 10:52 UTC — first complete write-up; checks D1 (ok) and C2 (first attempt failed)
- solution/solution.md (first complete version) and README.md written ~10:43-10:46 UTC. run_all.sh now runs the checks in parallel (5 procs): 14/14 exit 0 in 8.5 s.
- New check_D1_tail_functional.py (9 s): reduced ODE and energy identity of Lemma 8.1 (exact); sup |f(1)|/((1+l)(|f(0)|+|f'(0)|)) = 0.243 over z in {1.1..2.9}, l<=60, not growing with l; TT solution (8.1): h(t,0)=(4/5) f^(5) C, B[curl h]=(2/5) f^(8) C, spherical mean 2/5, vanishing for y^3 / y^4; products in (8.2) vanish in (1,3) only at z=2, where the logarithmic case applies (f^(7)=-36/Y^4, f^(8)=-144/Y^4). ALL OK.
- New check_C2_kerr_tail.py (time evolution of s=+2 Teukolsky on Kerr, coupled l): first attempt FAILED for numerical reasons: (1) unit test of the static profile divides by 0 on the horizon when m a=0; (2) for a=0.9 the wanted amplitude (~1e-12 of the data) is below the rounding error of a double precision Chebyshev second-derivative matrix. To be redone in multiprecision (python-flint, repeated squaring of the propagator).

## 2026-12-23 11:12 UTC — self-review round 1
- check_C2_kerr_tail.py now works. History: double precision Chebyshev + matrix exponential failed (truncation, not round-off: error fell x17 for 8 more points); quadratic map toward scri+ gave spurious unstable eigenvalues for N>=56; replaced time stepping by a numerical inverse Laplace transform (python-flint, 200 bits). With NT=22 contour nodes the ratio drifted away from 1 at large tau (0.962 at r=4, tau=12800) although converged in N: quadrature error 2.85^-NT of the analytic part vs. signal tau^-2.5. With NT=42 and 50 (identical digits) ratio = 1.0023, 1.0016, 0.9986 at r=1.25r+, 4, 10. So kappa_2 and R_m confirmed to 0.2% (a=0). a=0.9, m=2, tau=1600: 1.0034-0.0025i at r=4.
- AUDIT of check scripts: (1) D1 had a vacuous line ("if False else True") for the TT property -> replaced by a real check (passes). (2) A1, A3, B5, flat_spin2 printed numbers without any pass/fail criterion -> assertions added, all pass. t|ratio-1| in B5 constant to 3%.
- run_all.sh: 22/22 pass, 49 s wall on 5 procs.
- Re-read in the source: Thm 13.1, Thm 13.5 + sketch, Remark 13.6, Defs 2.8, 5.3, 11.3, Lemma 3.19, 6.6, 8.4, Prop 8.14, Cor 11.67. All uses in solution.md confirmed; eps_K < eps_0 < z0-1 in the source, consistent with the lower bound of Cor. D.
- solution.md: printed theorem numbers; delta-loss bookkeeping in Section 7; Prop. 9.1 (lower bound in other gauges) instead of a loose remark; smallness of the boost not needed for density (transversality argument); check tables updated (z=2.5: last two entries are round-off limited, not only the last).
- INSPIRE search repeated: no newer paper on the question (hits: 2612.11693, 2612.00198, 2603.20379, 2601.16016 massive scalar, 2610.33812 Myers-Perry scalar, 2607.12151 linear Kerr tails).

(Correction: the entry above was written at 11:07 UTC, not 11:12.)

## 2026-12-23 11:15 UTC - Theorem D (metric tail modulo gauge): idea and charge check
- Gap being worked on: the sharp rate is proved only for the curvature Psi, not for the metric h itself.
- Idea: in r <= t_*/4 Remark 13.4(1) of [H] gives g = g_b + h_{b,rem}(q) + htilde, htilde = O(t_*^{-4-eps}) on compact sets. Every summand of h_{b,rem}
  is pure gauge, or gdot_b(b_rem(t_*)), or the tidal tensors h_{b,s2}^{(-2)}(S_2(t_*)), h_{b,v2}^{(-2)}(V_2(t_*)). Theorem B fixes S_2, V_2 to leading
  order (rate t_*^{-2-z0}); b_rem is slaved to them by linearised conserved charges.
- New script check_E1_charges.py (a, r1, r2). Runs: (0.6,3,5), (0.6,2.5,7), (0,3,5), each < 115 s, in parallel:
  (a) dQ/dv + int<Gh,W> = 0 to 2e-20 / 5e-15 / 4e-20 (relative); (b) Q[L_Y g_b]=0 for time dependent Y to 1e-22 / 1e-16 / 3e-22;
  (c) Q_dt = -8 pi dm, Q_dphi = 8 pi d(m a) (matrix/(8 pi) = [[-1,0],[a,1]] for (dm,da)), determinant -1, independent of the cut-off.

## 2026-12-23 11:26 UTC - Theorem E / Corollary F: algebra verified, draft being written
- Re-read in [H] (source file lines): Remark 13.4(1), EqEfPMap, EqEfhrem, Def. DefD6Aug5, Def. DefD6Order, Thm 11.59, Props. 6.15, 6.18, 8.9, 8.14, Remark 8.10, sketch of Thm 13.5.
  Important: the sketch says that (S_2,V_2) of Theorem 13.5 is "precisely" the t_*^{-3} coefficient of the functions S_2^{(-2)}(t_*), V_2^{(-2)}(t_*), and these
  functions already occur in Remark 13.4(1), i.e. in the fully proved Theorem 13.1. => the vanishing statement can be made without the sketched Theorem 13.5.
- Harmless normalisation slip noted in [H], Prop. 6.18(1): delta^* omega^{(0),<=k+1} equals (k+1) times the displayed h^{(0),<=k}. What is used (kernel of L_b) is right.
- [H] has its own nondegenerate pairing (Lemma "L^2-pairings": -16 pi dm, -16 pi (q.a) dm, -16 pi m (q.da)), consistent with my charges up to normalisation.
- check_E2_exact.py (10 s, exact): I^3-27J^2 = 81 Psi2^4 Psi0 Psi4 + O(3); flux matrix on Kerr with symbolic m,a: Flux_dv = 8 pi dm, Flux_dphi = -8 pi d(m a),
  exactly conserved current; Schwarzschild static tidal tensors are vacuum with Psi0 = 2 f^2 (E-iB)_ij m^i m^j, Psi4 = (1/2)(E-iB)_ij mbar^i mbar^j.
- check_E3_invariant.py a (a=0.6, 0; < 60 s each): linearised Psi0, Psi4 vanish on L_Y g_b (time dependent Y) and on dg/dm, dg/da to 1e-17 or better (generic h: 5e-3..5e-2);
  K=I^3-27J^2 agrees in a second, randomly transformed tetrad to 1e-41; K/eps^2 = 81 Psi2^4 T(h) T4(h) (1 + 3e-9 .. 1e-7) at eps=1e-9.

## 2026-12-23 11:53 UTC - Theorem E finished as a draft, review 1 processed, new checks
- check_E4_weyl_algebra.py: first version FAILED ("mismatch 1.2e-5"): it compared Psi0, Psi4 of two normal tetrads without allowing for the residual boost 1+O(eta^2) from
  composing null rotations. Fixed by comparing boost invariants (Psi2, Psi0*Psi4; mismatch 1.4e-40) and bounding the residual boost (<= 7.74 eta^2). Statement in the text unaffected.
- check_C1 extended by part (iv): spin -2 identity (substitution P' = exchanged P) and separation of the static spin -2 operator; residuals ~1e-50.
- New Proposition 10.1 (scratch/prop10.md): lower bound t_*^{-(2+z0)} in all coordinates with bounded Jacobian for 1<z0<3 (replaces the narrower old Prop. 9.1).
- Full run_all.sh at 11:34: 29/29 exit 0, 61.8 s on 5 processes.
- Review 1 (independent agent, Sections 1-4, 8, 9 of the 11:07 version): no fatal error. Accepted findings: (1) title/answer must say "modulo gauge", since in the gauge of [H] itself a
  slower pure gauge term with exponent lambda_{2,3} in (3, 3+2 gamma^Ups) may be present; (2) the "consistency" paragraph was circular for N=4 (use N=3); (3) hypotheses z0<N-1 and
  "only element with real part z0" missing in Section 0; (4) wording about [H, Cor. 11.67]; (5) script coverage (phase, magnetic part, z=2); (6) C_s|_V is an isomorphism for every boost;
  (7) Prop. 9.1 title too broad; (8) more literature on nonlinear tails; (9) cosmetic points.
- New checks from the reviewer's independent scripts, with pass criteria: check_F1_symbolic_modes.py (7 s; det N_{s,2}(-3)=168 e gamma^2, E=-21e/(4(e+1)) C, B=-9/(2 gamma) C for symbolic
  gauge parameters), check_F2_radiated_energy.py (4 s; r^2/t^3 metric term with zero curvature), check_F3_boost.py (11 s; complex phase law, rel. error 1.9e-12 at distance 1e-32 to the cone;
  lambda_m(s)>0), check_F4_tidal_general.py z... (25-32 s; formula (2.2) as a complex identity, electric+magnetic, z=1.2,1.5,2,2.5,2.8).
  Failures on the way: F3/F4 first failed (1e-17 trace, relative error 6e35) because constants were created at default precision on import; fixed by setting the precision first.
  A debugging run showed that the phase law holds up to O(|t-r|^{3-z}) off the cone (null rotation between the two radial tetrads); the proof of Lemma 8.1(ii) should say so.
- Idea: in a tetrad with Psi1=0 the right-hand side of the exact identity (1.5) vanishes identically. This should remove the need for Theorem 13.5 (N=4) in the range 2<=z0<3. To be worked out.

## 2026-12-23 12:20 UTC - review 2 processed; plan for a restructured, stronger version
- Review 2 (independent agent, Sections 1, 3, 5-7, Theorem B; scripts in scratch/review2): no fatal, no major finding; 7 minor, 6 cosmetic. Independently verified there: (1.5) symbolically
  (difference exactly 0), Lemma 5.1 orders on a generic non-vacuum metric, exact boosted Kerr orders 5,4,3,3,3, static operator to 1e-139, Lemma 5.2 on a nonlinear radiating Bondi-Sachs
  expansion with z0=3/2 (r^{7/2} Psi0 constant in u; conservation stops exactly at order 3+z0), (6.1), z0=2 on Schwarzschild (ratio 0.9992, 1.0004, 1.0003), Kerr a=0.9 z=5/2 with my C2 code.
  Accepted findings: circular use of Theorem A in the "second proof" (drop it: order 3 at K+ is given); hypotheses missing in title/answer/Section 0; Lemma 1.1 needs p_* <= remainder order and
  its error only up to logs; (P3) needs its one-line reason; three entries of the Kerr table (a=0.9, tau=800, r=1.25r+, N=92) are not converged (converged: 1.0066, 1.0425+0.1006i, 1.0526+0.0319i);
  no test at z0=2 or on Kerr for z0>=2; B2/B3 test less than stated; 2612.11693 does discuss consequences for black holes; order min(3+z0,5) should be in Lemma 5.2; wording points.
- Plan (stronger and simpler):
  (1) In a tetrad with Psi1=0 (reached by a small null rotation, since Riem(g)-Riem(g_b) has order > 3 at iota+) identity (1.5) is exactly homogeneous, P_g Psi0 = 0. Then N = (P_{g_b}-P_g)Psi0 is
      linear in Psi0 and order 2+eps of h at K+ is enough for all 1<z0<3.
  (2) At scri+ replace expansion coefficients by the transport integral of d_{t*}Psi0, which has order >=5 at scri+ if z0>=2 already for N=3.
  => Theorem B, C for all 1<z0<3 from the fully proved Theorem 13.1 only (Theorem 13.5 no longer needed, except to define S_2,V_2).
  (3) Metric modulo gauge for all 1<z0<3 by an iteration at K+ using [H, Sections 6-8]: surjectivity on growing weights, every growing zero energy state satisfies DRic=0, list of states with growth < r^4
      (pure gauge, linearised Kerr, physical l=2,3; exceptional s1/v1 root -1 excluded by [H, Lemma 8.15]).

(Correction, read from the clock at 12:01 UTC: the entry headed 12:20 UTC was in fact written at 11:58 UTC.)

## 2026-12-23 12:18 UTC - code extended (45 runs), detailed derivation of the stronger version finished on paper
- New check_B6_psi1_zero.py (5 s): on Kasner, null rotation about n to a tetrad with Psi1=0 (|Psi1| 5.9e-73), homogeneous form of (1.5): residual 3.9e-45, largest single term 0.0115;
  transformation formula of Psi0: residual 5.6e-72.
- check_B5_rw_evolution.py: closed formula c_z=[(3-z)(z^2-1)A+z(z-2)B]/15 for all 1<z<3 (c_2=A/5). New runs z=2 (A=1,B=0: ratio 0.9991,0.9996,0.9997,1.0000,0.9995 at r=10, t=410,810,1610,2810,4000;
  A=1,B=1/2: 1.0102,1.0051,1.0025,1.0016,1.0006). First run with z=2,B=0 "FAILED": t|ratio-1|=0.37,0.35,0.46 is tiny but not constant to 15%; criterion extended by "or <1".
- check_C2_kerr_tail.py: exponent z as 9th argument, half contour for m=0 or a=0. First version of the half contour gave |Psi3/Psi2|=1.2e5 for a!=0, m=0, because the l<->l+1 coupling is imaginary there;
  fixed with the sign (-1)^(l-l0); full and half contour then agree (2.0e-3). z=2.5 first "FAILED" with the fixed tolerance 45/tau (constant about 58/tau); tolerance now 14(2+z)/tau.
  New: a=0.9,m=2,z=2.5: tau=1600: 1.0263+0.0218i, 0.9935-0.0012i, 0.9637-0.0011i; tau=3200: 1.0151+0.0108i, 0.9987-0.0006i, 0.9835-0.0006i (r=1.25r+,4,10). a=0.9,m=2,z=1.75, tau=1600: 1.0300+0.0170i,
  1.0022-0.0023i, 0.9770-0.0022i. a=0.9,m=2,z=1.5,tau=1600 (N=120): 1.0292+0.0155i, 1.0034-0.0025i, 0.9798-0.0023i. Entries at tau=800 recomputed with N=112 (converged).
- New G1-G4 (reviewer 2's independent scripts with pass criteria; jets.py): frame orders of a generic metric; exact boosted Kerr orders 5,4,3,3,3; Bondi-Sachs expansion with radiation, z0=3/2:
  r^{7/2}Psi0 = -0.3189857983 constant in u to <1e-9, next coefficient (order 9/2=3+z0) not constant (from -4.95 to 1.36); orders at iota+.
- run_all.sh: 45/45 exit 0, total 110 s on 5 processes (12:06-12:08 UTC).
- Re-read [H] Def. 2.8, Thm 13.1, Remark 13.4, Thm 13.5+sketch and the zero-energy results of Sections 6-8 (Lemmas 6.6, 6.13, Props 6.15, 6.18, Remark 6.19, Thm 7.1, Prop 7.3, Lemma 8.4, Props 8.9, 8.11, Lemma 8.12,
  Cor 8.13, Prop 8.14, Lemma 8.15): they supply all inputs of the planned iteration for the metric modulo gauge.
- Worked through on paper: (I) Theorem B, C for all 1<z0<3 from Theorem 13.1 only (tetrad with Psi1=0; transport integral along scri+); (II) metric modulo gauge for all 1<z0<3 (iteration at K+).
  Next: write scratch/solution_v4.md.

## 2026-12-23 12:49 UTC - version 4 of the solution installed

- Wrote section 9 anew (scratch/v4/p9.md): classification of stationary solutions with growth below r^4 (Lemma 9.1), injectivity of the static Teukolsky scalar (Lemma 9.2),
  charges (9.2), one-step iteration (Prop. 9.3), two-tetrad lemma (Lemma 9.4), Prop. 9.5, end of the proof of Theorem E, Prop. 9.6 (coefficient functions), Corollary F.
  Consequence: the sharp metric statement now holds for the whole range 1<z0<3 (version 3 had it only for 1<z0<2), and it rests on [H, Theorem 13.1 and sections 6-8] only.
- Re-read in [H] (text extracted from paper.pdf with scratch/hz_text.py): Remarks 13.2, 13.4, 13.6, Theorem 13.5 and its sketch, Lemma 6.13, Props. 6.15, 6.18, Remarks 6.17, 6.19, Lemma 8.4,
  Props. 8.9, 8.11, 8.14 (Step 0), Lemma 8.15, Definition 4.1.  Corrected one citation (polyhomogeneity is Lemma 2.13, not 2.15).
- Draft errors found and fixed while writing: bound on the gauge 1-form where the cutoff is not 1; leading terms used only for non-decaying stationary solutions; imprecise statement on l<=1 modes in Lemma 8.1(ii).
- New checks: check_E4_two_tetrads.py (Lemma 9.4; max |ratio-1| = 2.76 eps), check_E5_weights.py (5690 weight inequalities, exact).  Removed the old E4 (it only served the dropped Prop. 10.1; moved to scratch/old_checks).
- Sections 10-13 rewritten (remarks, tables with numbers re-read from the logs, literature with URLs, limitations).
- Assembled scratch/v4/p*.md -> solution/solution.md (780 lines); previous version saved as scratch/solution_v2.md.

## 2026-12-23 13:17 UTC - version 4.1 installed; 51/51 checks pass; next: range 3 <= z0 < 4

- 12:51-13:00: new section 10 (Theorem G): logarithms at leading order. Hypothesis (S) replaced by (S_J) (elements of E_0 with real part z0 are (z0,0..J)); generic sharp rate t_*^{-(2+z0)} (log t_*)^J.
  Tool: (-d/dz)^j of the power-law solutions kappa_l(z) Psi_{l,z}. Remark in section 8: (2.2) is Kirchhoff's formula at r=0. Remark on z0=3 corrected (kappa_2(3)=0 but the product (2.2) stays finite).
- check_B5 extended by data with (log r)^J and by z>=3. Ratios numerical/predicted at t=410,810,1610,2810,4000: z=1.5,J=1: 1.0539 1.0256 1.0122 1.0067 1.0045; z=2.5,J=1: 0.9884 0.9934 0.9962 0.9992 0.9968;
  z=2,J=2: 1.0353 1.0161 1.0074 1.0039 1.0025; z=3,J=0: 0.9013 0.9502 0.9734 (t=410,810,1610); z=3.5,J=0: 1.0848 1.0431 1.0210.
  Failed first attempts: constancy criterion for t|ratio-1| (15%) too strict with logarithms (now 35% for J>0); z=3.5 with A=B=1 has a tiny coefficient (-0.025), subleading terms dominate; z=3.5 with A=0,B=1 fails at t=1610 from round-off (not in the suite).
- README.md rewritten for version 4.1.
- run_all.sh with 51 runs: 51/51 exit 0, 1m47s real, 8m46s CPU (13:05-13:07 UTC).
- Two independent AI reviews of the 12:50 version are running (section 9; sections 0-8 and 10-13).
- Idea now being worked out: extend Theorems B, C, E to 3 <= z0 < 4.  Ingredients: (1) Ric(l,l)=0 (Raychaudhuri) forces h_00 to have order 2 at scri+ if z0>=2; (2) then in a tetrad adapted to dt_*, P_flat Psi0 has
  order 7-delta at scri+, so all coefficients of Psi0 of order <6 except the one of r^-5 (without logarithm) are conserved; (3) for l=2, r(d_t+d_r)psi+5psi is constant along ingoing rays, which gives the amplitude
  c_m = (1/5)[d_t psi_F+(3-z0) psi_F]_{2m} at t=0, r=1 for every z0.

## 2026-12-23 13:31 UTC - reviews of version 4 finished; extension to 3 <= z0 < 4 under test

- Both AI reviews of the 12:50 version finished (scratch/review3/A/report.md, scratch/review3/B/report.md). No fatal error. Review A: 11 points on section 9 (quantifier in Theorem E, pull-back argument in Step 4,
  coordinates used in Corollary F(ii), a wrong equation number, ...): all fixed in the pieces scratch/v4/p*.md (not yet installed). Review B: 15 points on sections 0-8, 10-13 (one false sentence on tails for
  compactly supported data in the literature section; the *expectation* of the rate is already on record in arXiv:2202.04093 section 7 and arXiv:2511.23242 section 1.1.2; incomplete list of the results of [H] used;
  convergence of check C2 not documented; ...): fixes in progress.
- check_E1_charges.py now tests the values and signs of the charges (largest deviation 9.4e-16), not only proportionality.
- New check_H1_ricci_null.py (structure and orders of Ric(l,l), Ric(l,e_a) near scri+): part A exact for all ten components; part B first FAILED for orders (1.4,1.3) at r=1e9..1e13 (measured 2.62, 2.68, claimed 2.7).
  Cause: two terms of nearly equal order 2.7 and 3 (mixture); at r=1e24..1e32 with 150 digits all rows pass (2.7, 2.7).
- New check_H2_orders_scri.py: orders of the spin coefficients for h_00,h_0a of order 2: pass.
- check_H4 (ingoing invariant X psi = r(d_t+d_r)psi+5psi, l=2): the identities pass; the numerical part FAILED because the script used f instead of f'' as profile in the general solution (wrong homogeneity); being fixed.

## 2026-12-23 14:14 UTC - range 3 <= z0 <= 4 and z0 > 4: proofs worked out, supporting checks pass, text being written

Results since 13:31 (all scripts in solution/code):
- check_H1_ricci_null.py: PASS (part A exact for all ten components; part B at r=1e24,1e32 with 150 digits: orders (p0,p1)=(1.1,1.1): 2.2/2.2; (1.2,1.1): 2.4/2.3; (1.4,1.3): 2.7997/2.7; (2,1.5),(2,2): 3/3).
- check_H2_orders_scri.py: PASS (kappa 3; sigma, rho+1/r, epsilon 2; Psi0 4 for a generic non-vacuum metric with k_00,k_0a of order 2).
- check_H3_bondi_z72.py 0|1 (nonlinear Bondi-Sachs series, z0=7/2, two gauges): PASS. r^-11/2 coefficient of Psi0 = -3.72150097990388, constant along scri+ to 6.9e-22 (Bondi gauge) and 5.0e-20 (second gauge);
  the r^-5 coefficient varies between -6.898 and 1.732.
- check_H4_ingoing_invariant.py: PASS after the profile was corrected (f'' for the electric, f''' for the magnetic field). 5*A_m from data at t=0, r=1 equals 5*(value at r=0, t=1) to 1e-40 for eight values of z0 in [1.3,4].
- check_H5_radial_gauge.py: PASS (radial gauge identities exact). check_E5_weights.py generalised to both versions of the iteration: 11415 inequalities, exact.
- check_H7_np_constants.py: PASS. l=2 projection of the r^-6 coefficient of Psi0 (Newman-Penrose constants) exactly constant (-3392/1155) in a nonlinear radiating Bondi-Sachs series, while the l=3 projection is a polynomial
  of degree 7 in u; for an exact boosted (v=0.4), displaced Kerr metric with a=0.8 the l=2 projection vanishes to 1.7e-15 / 6.4e-15 although the coefficient itself is 19.9 / 147.9.
- check_C2_kerr_tail.py extended to z>3: ratios to the predicted amplitude at r=4: z=3.5, a=0: 0.96600, 0.99144, 1.00015, 1.00233 at tau=400,800,1600,3200; z=3.5, a=0.9, m=2: 0.96365-0.00965i, 0.99053-0.00572i at tau=400,800;
  z=4, a=0: 0.97938, 0.98972 at tau=1600,3200; z=4, a=0.9, m=2: 0.87716-0.01449i, 0.93722-0.00810i at tau=400,800.
  Convergence in the number N of radial nodes documented: a=0.9, m=2, tau=800, z=3.5: N=144 and 160 agree to 5 digits, N=128 differs by 2e-4 at the horizon, N=112 is not resolved there (1.176); z=1.5: N=112,128,144 agree.
  FAILED run: a=0.9, m=1, z=3.5, N=116: point r=1.25 r_+ not resolved (0.980+0.237i at tau=800), points r=4, 10 fine. Not used in the suite.
- New theorem (I): for z0>4 (e.g. data exactly Kerr outside a compact set) the Newman-Penrose constants of g vanish, and this excludes a t_*^-6 tail; for z0=4 they give the sharp generic rate t_*^-6.
  This contradicts the u^-5 tail on scri+ (t^-6 at fixed r) expected in arXiv:2202.04093 section 7 and arXiv:2511.23242 section 1.1.2 for compactly supported data; the reason is that l=2 is the lowest gravitational mode, the analogue of l=0 for scalar waves.
- Written: scratch/v4/p9c.md (section 11, Theorem H, 3<=z0<4). Next: section 12 (Theorem I), remaining corrections of review B, new check runs, new assembly.

## 2026-12-23 14:45 UTC — version 5 installed (Theorems H and I added)

- Check H8 (new, `check_H8_t6_tails.py`, double-double evolution of the l=2 Regge-Wheeler equation on Schwarzschild): t^-6 tails.
  First version FAILED: for data phi=r^-2 I had predicted phi -> +(5/3) M r^3 t^-6, the run gave -9.0 M r^3 t^-6. Cause: my error, I had forgotten the Newman-Penrose constant 5Mq of
  the static field itself; the correct sum is -32/3+5/3=-9. Rewritten with data that are exactly the static decaying solution at large r (prediction -32/3): computed/predicted at r=10:
  1.0165, 1.0071, 1.0030 at t=404, 804, 1600. Also z=4 (A=1: 1.0151, 1.0068, 1.0030; B=1: 0.8395, 0.8997, 0.9392) and z=4.5 (0.9480, 0.9700, 0.9832).
- Theorem I reformulated through the Newman-Penrose constants G_m (exactly conserved): the t_*^-6 amplitude is -(64/5) G_m; G_m=0 for Kerr and for z0>4; for z0=4 G_m=-(5/64) A_m[F].
- Literature on Newman-Penrose constants opened: gr-qc/0105109 (Dain, Valiente Kroon), 2301.05268 (Frauendiener, Goodenbour, Stevens), gr-qc/0612109 (Wu, Shang), gr-qc/9812004 and gr-qc/9805094
  (Valiente Kroon). The original paper of Newman and Penrose (1968) could not be opened (publisher page behind a bot check); it is not listed as a source.
- arXiv:2202.04093 sec. 1.2 already states the rate u^-5 for linear fields consistent with peeling (linear version of Theorem I(a)); credited in sec. 15.
- Convergence of check C2 documented: N=144/160 (z=3.5) and 112/144 (z=1.5) agree in all printed digits; modes l=2,3 vs l=2,3,4 and contour nodes 36 vs 48 agree in all digits (z=1.5, tau=400).
- run_all.sh extended to 74 runs. First full run (72 runs): one "FAILED": C2 `0.9 2 2 144 2 800 1 52 4`; not a numerical failure, the script's criterion for z=4 needs two times. Replaced by a two-time run, which passes.
- Text: version 5 assembled from scratch/v5 (new secs. 11, 12; secs. 0-2 rewritten for the full range of z0; remaining items of review B incorporated: literature statements, dependence on [H], unitary matrix in 8.1, (5.1)).
  Script assemble.py checks that all equation and section references exist.
- Next: independent review of secs. 10-12; then a worked example (two black holes in the close limit).

## 2026-12-23 15:08 UTC — example of two black holes at rest (§12.5) and Theorem J (complex exponents)

* **Two black holes at rest** (Brill–Lindquist data, close limit). By hand: Psi0 on the slice = -6 Q sin^2(th) r^-5 (1+9M/(2r)+...), static decaying solution
  q r^-5 (1+5M/r+...), the remaining field p r^-6 with p=-Mq/2 is even in t. NP constant G_0 = 5Mq + 5p/64 = 5Mq*127/128 = -(127/32) sqrt(30 pi) m1 m2 d^2,
  so by Theorem I(a) Psi -> (381/2) m1 m2 d^2 (1-2M/r)^2 sin^2(th) t^-6. New Proposition 12.3.
* Downloaded and read gr-qc/9910077 (Friedrich, Kánnár; text layer garbled, pages rendered to PNG and read). Their (4.69) has the factor 127; Dain–Valiente Kroon (18) = 127 m1 m2 d^2 up to
  normalisation. Traced the normalisation: |(4.69)| = (2 sqrt2)^3/2 |G_0| (frame l_FK = 2 sqrt2 l because f_0=-1/(2 sqrt2) in (4.36); measure mu in (4.67) has mass 2);
  [DK,(18)] is smaller by a further factor 2 (W_2 defined without 1/2!). For the static field their R* term changes 127 to 128: confirmed by computing the conformal metric of the static field.
* New check `check_H9_two_black_holes.py`: `algebra` (exact, PASS, 15 s), `evolve 0.1 6400` (Zerilli equation, double-double, initial data in 80-bit precision; PASS, 18 s):
  ratio computed/predicted at r=10: 1.01946, 1.00966, 1.00475 at t=1616, 3216, 6400; extrapolated 0.99980 (Brill–Lindquist), 0.99978 (static), 0.99743 (difference of the two, amplitude +1/3).
  First version with double-precision initial data was too noisy for the difference field at t=6400 (0.500, 0.486, 0.492 at the three radii), therefore the 80-bit data.
* **Theorem J** (§13.1): hypothesis (S_J) removed; complex leading exponents, 1<z0<=4. Lower bounds for the sup over [t, Lambda t]; at single times for generic data if there are at most 6 conjugate pairs
  (dimension count 10+3+n<20). New check `check_J1_complex_exponents.py` (PASS, 4 s): A_m against the value at r=0 for five complex z (1e-40); evolution with z=1.5+0.8i, 2+1.3i, 3+0.7i, t*|ratio-1| constant.
* Runner now has 77 runs.

## 2026-12-23 15:18 UTC — new version installed (§12.5, §13.1, formula (8.6))

* **Formula (8.6)**: the amplitude of Theorem B in terms of the leading coefficients (gamma',k') of the data, by integration by parts on S^2 (<d_k f> = (2-p) <n_k f> for f homogeneous of degree -p).
  New check `check_F5_explicit_amplitude.py` (PASS, 6.7 s): (8.6) against (2.2) for z=1.3, 2, 2.6, 3.2, 3.7, 2.2+0.7i, 3.5-1.1i, errors <= 2.5e-12 (double precision); an earlier 60-digit version agreed to 1e-57 but took 4 min.
* **Correction in the proof of Prop. 12.3**: I had written that Sigma_IVP and the time-symmetric slice agree for large r. This is false in [H]: {t_*+r=0} and the Boyer–Lindquist slice differ by O(log r).
  Data on the Boyer–Lindquist slice are treated in [H, §5.7.1]; the index set becomes {(j,k): j>=3, 0<=k<=j-3}. No effect on the result, because the order-5 field is static.
* Runner: 78 runs. README, status.json brought in line. Full suite started 15:17 UTC.

## 2026-12-23 16:07 UTC — referees A and B, Theorem K (null infinity), metric rate for all z0 (§11.6)

* **Full suite of 78 runs** (15:17–15:23 UTC, `JOBS=5 sh solution/code/run_all.sh`): all exit 0, 5 min 16 s.
* **Independent review of §§10–12** by two AI agents that did not know my view (reports: scratch/review4/A/report.md, scratch/review4/B/report.md, with their own scripts):
  - A (§§10, 11; finished 15:47): Theorems G, H, Lemmas 11.1–11.3, Prop. 11.4, old Lemma 11.5 "proved"; no fatal error, no gap; 2 imprecise points (data class missing in the summary for 3<=z0<4;
    regularity of psi asserted without a reason), 9 minor. Own tests: nonlinear Bondi series for z0=7/2 and for z0=3 with a logarithm (coefficient of r^-5 log r: -2.551886, constant along scri+ in two gauges),
    (11.11) for boosted fields with z up to 4.3 (deviation <= 4e-22), amplitudes on Schwarzschild for z0 = 2.5 ... 3.9 with and without logarithms.
  - B (§12; finished 15:26): Theorem I, Lemmas 12.1, 12.2 "proved"; no fatal error, no gap; 4 imprecise points (the quoted expectation concerns scri+, not fixed r; prior art on NP constants and tails missing;
    "exactly Kerr outside a compact set" is wider than the class treated; statement about [R2]), 7 minor. Own tests: Newman–Unti expansion without symmetry confirms both coefficients in (12.5);
    NP constants of a generically boosted and displaced Kerr metric vanish to 5e-15.
  - All points incorporated (edits 11–17 in scratch/v5).
* **New: Theorem K (§13.2)**, tail of lim r Psi_4 on scri+: t_*^-(1+z0), amplitude (13.4), (13.5); O(t_*^(-5-eps)) for z0>4. Reason for adding it: referee B's first point. My first draft had two wrong statements
  (order of the products of Psi_0, Psi_1 with spin coefficients; treatment of logarithms), corrected before installation.
  Check K1 (new): flat identities 1.5e-30, 1.7e-24; nonlinear Bondi series: Psi_4^0=-d_u^2 sigma^0 to 1e-21, equations (13.6) to 2.5e-12; evolution on Schwarzschild with a grid up to v=1e14,
  computed/predicted at u=1140 for phi on scri+ / r Psi_4 on scri+ / phi at r=10: z=1.5: 0.99582/0.98386/1.0116; z=2: 0.98997/0.97437/1.0036; z=3.5: 0.98910/0.98418/1.0290; static field: 0.97412/0.96116/1.0005;
  extrapolated phi on scri+: 0.99995, 1.00000, 0.99940, 1.00000.
  FAILED intermediate versions: v_max=2e8 too small (0.984 instead of 0.996), static data with grid step 0.004 (0.9946 after extrapolation; 1.00000 with step 0.001).
* **New: §11.6 (Proposition 11.5, Lemma 11.6)**: the metric modulo gauge has the same rate as the curvature scalar for every rate below t_*^-7. Before, the metric statement stopped at t_*^-5 because tensors of size
  t^-a r^(a-1) leave the range of the iteration for a>=5. Way out: small Psi near iota^+ => all curvature components small there (Bianchi equations along outgoing rays) => better radial gauge => continue.
  Consequences: metric rate sharp for z0=4, metric O(t_*^(-6-eps)) for z0>4, and z0=3 needs only Theorem 13.1. A first idea (removing homogeneous gauge terms at iota^+ directly) was dropped: it does not exclude
  residual r^1 terms (rotating or accelerated frames).
  Checks: E5 rewritten (s=1,2,3 and Lemma 11.6): 17738 inequalities, all exact; at most 5 steps for z0<=4.5. H6 (new): the ray equations (11.15) for the trace-free part of the linearised curvature of random non-vacuum
  perturbations, residual 1.4e-38; the control without removing the trace fails, as it must.
* Sources opened today in addition: arXiv:1612.01566 (Angelopoulos, Aretakis, Gajic); Gomez, Winicour, Schmidt, PRD 49, 2828 (abstract only, INSPIRE record 378579); quotation of Luk–Oh (2404.02220, p. 7) verified.
* Runner extended to 85 runs (K1 x6, H6). New version of solution.md installed 16:04 UTC; README and status.json rewritten.
* 16:05 UTC: two new independent referees commissioned on the parts not yet reviewed: C (§11.6, metric statements of Theorems H, I, §12.5, (8.6)), D (§§13.1, 13.2, summary statements). Frozen copy: scratch/review5/solution_frozen.md.

## 2026-12-23 17:05 UTC — referees C and D, Bowen–York data (§11.7), larger suite

* **Full suite of 85 runs** (16:04–16:10 UTC): all exit 0. The ten checks built from the scripts of referees A and B (`check_R_referee.py`) pass (times 0.7 ... 81 s).
* **Literature search, continued** (INSPIRE-HEP): "Bowen-York initial data late-time tail": 0 results; "conformally flat initial data peeling spatial infinity": gr-qc/0701166, gr-qc/0605056 (abstract).
  Tails in merger simulations: arXiv:2412.06887, arXiv:2412.06906 (both opened). Opened for §11.7: gr-qc/9703066 (Brandt, Bruegmann), gr-qc/9608064 (Baker et al.), gr-qc/0701166 (Valiente Kroon).
  gr-qc/9802063: PDF downloaded, only the abstract read; not cited.
* **New: §11.7 (Propositions 11.7, 11.8).** What happens if the leading coefficient of the data vanishes (set U is missed)? Example: two equal Bowen–York punctures at +-d/2 with momenta +-P, equal spins, small |d|.
  z0=2, but the order-4 field is C(omega)(r-t)/r^5, purely outgoing, so Q=0 and there is no t^-4 tail. At first order in the mass a term r^-5 log r appears in Psi_0 with coefficient -(297/16) m P_ij m^i m^j
  (P = STF part of d⊗P). Exact rate t^-5, tidal field -(297/5) m P_ij t^-5; lim r Psi_4 = -(297/16) m P_ij mbar^i mbar^j t^-4.
  Three derivations: Zerilli–Moncrief analysis (scratch/v6/by1.py), first order in m of the Teukolsky equation (scratch/v6/by3.py, 80 s), numerical evolution (scratch/v6/by_evolve.py, now check H10).
  Numbers (H10): evolution at r=10 m, computed/predicted 1.00629, 1.00302, 1.00141, 1.00061 at t/m=510, 1010, 2010, 4000, extrapolated 0.99979 (h=0.1), 0.99916 (h=0.2);
  on scri+ 0.921, 0.950, 0.970, 0.982 at u/m=150, 300, 600, 1140, extrapolated 1.00012.
  FAILED on the way: first symbolic version of H10 too slow (stopped after 10 min, replaced by polynomial arithmetic, 39 s); a guessed constant 3/2 for the trace part was wrong (the trace part is 3 d_i d_j (1/s)); caught by the check.
* **Referee C** (§11.6, metric statements of Theorems H, I, §§12.4, 12.5, (8.6); scratch/review5/C/report.md): no fatal error. One gap, in Remark (i) of §12.5 (unequal masses): the constants are computed in the rest frame of the
  data, Theorem I(a) needs that of the final hole. Repaired by the known transformation law of the constants (gr-qc/0701166, §10); no theorem uses this remark. One imprecise point (range of z0 in a table), nine minor ones; all incorporated.
  Own tests of C: (8.6)=(2.2)=(11.1) exactly for ten z; 1.56 million weight inequalities; own evolution for the two holes at rest: 1.01967, 1.00988, 1.00496 at t/m=1616, 3216, 6400, limit 1 within 1.5e-5.
* **Referee D** (§§13.1–13.3; scratch/review5/D/report.md): no fatal error. One gap: for z0<3 the existence of the coefficient of r^-5 in Psi_0 was not shown (Lemma 5.1 states only the remainder order 4+eps); the same omission in §11.3.
  Repair: Psi_0 has spin weight 2, which excludes the terms with the smaller order. Six imprecise points (N=4 missing in K(c); z0 must be computed from the part of E_0 invariant under conjugation; the finer index sets at scri+ are also used in
  §13.2; one frame coefficient; (S_J) and "explicit" in the summary; (S) in comment (i)), five minor ones; all incorporated. D also pointed out that the amplitude at scri+ is explicit for 3<=z0<4, J=0; added to Theorem K(a).
  Own tests of D: (13.6), (13.7) exact on nonlinear radiating vacuum metrics with z0=3/2 and 2 (my check K1 covered only z0=7/2); 15 evolutions up to scri+, extrapolated ratios within 0.1 %; rank in Theorem J(ii).
* Scripts of C and D added to the suite (`check_S_referee2.py`, 14 modes). Two modes failed at first because of my wrapper: the harmonics in C's script have no Condon–Shortley signs, and C's evolution prints only up to t=2800; corrected.
  The runner now has 112 runs (85 + 10 R + 3 H10 + 14 S).
* 17:00 UTC: referee E commissioned for §11.7 (frozen copy scratch/review6/solution_frozen.md).
* 17:02–17:12 UTC: **full suite of 112 runs** (`JOBS=4 sh solution/code/run_all.sh`): all exit 0, about 10 minutes with 4 processes while another job was running. solution.md (with §11.7, the repairs of C and D, new §§14–16) and README.md installed 17:05 UTC.

## 2026-12-23 17:20–17:50 UTC — gauge remark sharpened; a published nonlinear evolution tests Theorem K(b)

* Proofread §§10–12.4, 13.3, 16 of the installed text: no errors found.
* Question: can the rate of h itself be fixed in the gauge of [H]? No. [H] chooses 1+2 gamma < min Re E_0 (proof of Thm 13.1, Step 1), and the pure gauge terms with lambda = lambda_{s2,3}, lambda_{s3,3} in (11.196c)
  have size t^-lambda with 3 < lambda < 3 + (2/3) e gamma^2 < 2+z_0 (Lemma 6.6; checked numerically for 0<z<=2 with a one-line script). So they would dominate the tidal term if present. Remark 3 of §13.3 now says this. Also
  no gain from choosing eps_K close to z_0-1: eps_K < eps_ind, which is at most the distance of these lambda from 3.
* §16 item 3: added what the linear theory suggests for z_0>4 (check H8 for z=4.5), marked as not proved.
* **Literature search repeated** (INSPIRE: Hintz 2026, Price's law, late-time tails, nonlinear stability Kerr, Newman–Penrose constants, Gajic, Kehrberger, Luk; arXiv API: four queries sorted by date). arXiv:2606.28253 is still at v2.
  New hits, opened: arXiv:2611.41779 (Zenginoglu, Nuetzi, Bernuzzi, 30 Nov 2026), arXiv:2608.08863 (semilinear waves, homothetic coordinates), arXiv:2612.29348 (tails of plunging particles on Kerr, linear). Abstracts: 2612.34877 (Kerr–Newman,
  asymptotic region), 2606.31090 (Minkowski in Newman–Unti gauge), 2507.02237. None answers the question.
* **arXiv:2611.41779 contains a fully nonlinear evolution of a perturbed Schwarzschild black hole up to scri+ in which the five Newman–Penrose constants (|G_2| = |57.63+139.56i| M^4, constant to 2e-7) and the tail (slope -4.86 on
  280<=s<=400) are measured independently.** Theorem K(b) predicts M|q_22| s^5 -> (16/5)|G_2|/M^4 = 483.17 in their normalisation. I extracted the curve of Fig. 3(c) from the vector graphic of the PDF
  (solution/code/data/digitize_fig3c.py; the authors' own s^-5 guide line comes out constant to 3e-5, so the axes are right). Result (check L1): fit of amplitude and time origin 480.8 = 0.995 x prediction (0.98–1.02 if one vertex is omitted;
  1.002 with s>=300 only); with the amplitude fixed to the prediction the residuals are <0.2 % for s>=320 and 1.3 % at s=282.5 (ringing); slope of the predicted curve -4.863.
  The form of the first correction, (u + 2 log u + beta)^-5, was found with two linear evolutions: beta = -5.035, -5.006, -5.010 at u=300, 600, 1140 (static field), -4.923, -4.959, -4.990 (z=4). Normalisation of their (10), (11) checked with sympy.
  First run of the check FAILED: tolerance 0.05 for the coefficient of log u was too strict for z=4 (1.950); set to 0.1, since corrections are O(log^2 u/u).
* Added: check_L1_nonlinear_simulation.py, data/, paragraph in §14, entry [ZNB] in §15, comment (vi) in §13.2, sentences in §§0, 12.4, 16, README. The suite has 113 runs now.

## 2026-12-23 17:46–17:57 UTC — review of §11.7 by a fifth agent (E); repairs; check T

* Full suite of 113 runs (started 17:41 UTC, `JOBS=4 sh run_all.sh`): all exit 0 at 17:52 UTC.
* Report of referee E on §11.7 (`scratch/review6/E/report.md`): no fatal error, no gap. Props 11.7, 11.8, (11.18)–(11.23) confirmed with constants and
  signs. E's own derivation (Regge–Wheeler equation + flat retarded kernel, exact): −297/5 at fixed r and −297/16 on scri+. E's own evolutions,
  extrapolated without the claimed values: −59.40 ± 0.01 (claim −59.4), −18.555 ± 0.01 (claim −18.5625).
* Five imprecise statements, all repaired (edit30.py): error terms in (11.21) and in the head-on formula are now additive (the leading term has zeros, a
  factor 1+O(t^-η) was not justified); Remark (ii): the tail is not "the backscattering" alone: backscattering of an exactly linearly growing quadrupole gives
  −384/5, the data contribute the rest, ratio 99:128 (my own check with operator X: c = −(59+β)/32·𝔪C, β=5 → −2, β=−19/2 → −99/64); Remark (iv) now says
  openly that (11.20) contradicts Remark 1 after Prop. 4 of gr-qc/0701166 if that remark includes punctures with momenta (quotation checked in the text, p. 16);
  Remark (i): Z_st instead of r^3, angular function P_2; Remark (v): conditions for seeing the tail in simulations. Eight minor points also done.
* Check H10 `evolve` now runs two step sizes and extrapolates: ratios 1.00650, 1.00323, 1.00162, 1.00082 at t=510, 1010, 2010, 4000 (r=10), extrapolated in 1/t: 1.00000.
* New check T (`check_T_referee3.py`, 7 modes) runs E's scripts (copied unchanged to `solution/code/referee/E`): all pass (4–63 s). `run_all.sh` has 120 runs now.
* Full suite of 120 runs (`JOBS=5 sh run_all.sh`): all exit 0 at 18:04 UTC. solution.md, README.md, status.json updated.

## 2026-12-23 18:00–18:58 UTC — direct test of the "no t^-6 tail" statement at second order (new check U)

Aim: Theorem I(c)/K(c) (no t^-6 tail for data equal to Kerr outside a compact set) contradicts published expectations, so test it by a computation that does not use §§8–12.
Setting: Schwarzschild, (l=2 even)x(l=2 even)->l=2, axisymmetric; only the exact equation (1.5) is expanded to second order. Work files: scratch/v9 (alg1–alg4, so2–so4, ser, gauge, cmp*, fit4).

- First order in a linearised Bondi gauge: one potential K; X=r^3 K_rr satisfies Regge–Wheeler; Psi_0=(rX)_rr/(8r^2) sin^2. Source p_1 derived by sympy from the metric (spin coefficients, Weyl scalars, projection).
- Analytic result: the r^-6 coefficient of psi_2 changes by a total derivative, a_6' = (4/(21M)) (x_1 a_5)' -> no net change -> no t^-6 tail. A single source term (X_v^2) gives a_6=(1/(21M)) int x_1^2 du != 0, i.e. a t^-6 tail.
- Failed / repaired: alg2 first version (sympy simplify with trig functions) ran > 10 min -> stopped, rewritten with polynomial jets (2 s). so2.py (RK4) not converged in du at late times, and the second-order field jumped after a shift of the grid window (u=496/546):
  cause: missing offset for d_u X at the window edge (relative error decays only like e^{-(v-v_0)/4}). Removed the window (80-bit range suffices) and replaced RK4 by the 8th-order DOP853 tableau -> du=1, 0.5, 0.25 agree.
  While condensing the scripts: a helper used subs(s**k) and sympy produced spurious 7th roots -> replaced by reduction by exponent.
- Independent tests of the second-order equation: (a) nonlinear Bondi–Sachs hierarchy expanded to O(eps^2), exact rationals: P_0 psi_2+p_1=0 at r^-7..r^-10; removing any one term of p_1 breaks it;
  first run printed three side checks "False": reason understood: the inertial Bondi gauge has W=K_r+w_2(u)/r^2; w_2 drops out of p_1 exactly (8+6-14=0), now proved in mode 'algebra' for arbitrary w_2(u). (b) gauge covariance under the residual gauge function a(u): identity holds.
- Evolution (80 bit, v up to 1e10, T=600 M): local powers at u=600: r=10: first order 7.22, second order 7.24, X_v^2 term alone 6.10; on scri 2.066, 2.069, 1.013. Amplitude of the single-term tail / prediction, extrapolated on scri: 0.9996 (data A), 0.9988 (data B).
  u^-1 coefficient of the full second-order field in the same units: +0.00005 (A), -0.00006 (B). Constraint P_0 psi_2+p_1=0 (not imposed) violated by 5e-7..3e-3 relative.
- New file solution/code/check_U_second_order.py (modes algebra 10 s, chain 14 s, series 4 s, evolve A 37 s, evolve B 38 s, evolve fine 72 s): all pass.
- 18:59–19:08 UTC: §12.6 written, §§0, 12.4, 14, 16, README, status adapted; `run_all.sh` extended to 126 runs; full suite: 126 of 126 exit 0 (8 min 49 s, JOBS=5).
- 19:06 UTC: compared the current text with the versions read by the reviewers (scratch/v10/changed2.py): about 35k characters of §§1–13 are newer than the last independent reading; re-read all of them myself, no error found.
  A fresh AI agent (F) got a frozen copy for a final cold read (main line, §12.6, changed paragraphs, consistency of the summaries): scratch/review7.
- 19:12–19:17 UTC: check U extended by data set C (K=r^-4 for large r, Newman–Penrose constant b_1=15 at first order, psi_2=0 initially). First-order tail: amplitude/(-(64/5)b_1) extrapolates to 0.99998 on scri, 0.9989/0.9992/1.0045 at r=4/10/30.
  Second order: predicted correction (6/7) b_1 int K_r(u,inf) du = 0 because of (12.14) (numerically 1e-10 against int|K_r| = 2.6e-3); evolution: u^-1 coefficient -1.4e-4 in units of the single-term control (which gives 1.0001). First run of an exploratory version divided by the tiny number b_2(inf) and printed useless ratios ~1e5;
  reason: the prediction is exactly zero. A second set (transition 3<r<9): -3.4e-4 and 1.0005. Also verified: K -> 0 at fixed r (1e-9 at u=300), as used in the text. run_all.sh: 127 runs.
- 19:17 UTC: **error found in status.json** (not in solution.md or README.md): the headline said "one more logarithm for z0=3", a leftover of an early draft. Theorem H and checks H4, H8, R give t_*^-5 (log t_*)^J for z0=3, without an additional logarithm. Corrected.

## 2026-12-23 19:18–20:40 UTC — final cold review by a sixth agent (F); repairs; checks `finev` and V; suite of 135 runs

* Referee F (AI agent, started ≈19:06 UTC, report 20:04 UTC, `scratch/review7/F/report.md`) read the frozen complete text cold and used own code only.
  Verdict: hypotheses (H3), (H4) agree with the LaTeX source of arXiv:2606.28253; main claim correct by two independent arguments; no error and no gap found in a theorem or proof.
  F's numbers: NP and Teukolsky identities on the Kasner metric to 1e-15; second-order source (12.13)–(12.15) from the exact metric, ratio 1 to 1e-14; linear tails ratio 1.0000–1.001; t^-6 tails 1.001, 1.002; amplitude on scri+ to 1e-4;
  second-order evolution without t^-6 tail; Bowen–York amplitude −297/5 to 4e-5; two holes at rest 190.4–190.5 against 381/2.
* Nine findings, all of wording/consistency, all repaired: (1) headline of status.json (already corrected at 19:17); (2) status/§16/README did not list Theorems J, K for z0>3 among the results that need [H, Thm 13.5]; (3) §12.6 was not listed as not independently reviewed at that time;
  (4) restriction "in the simplest case (Schwarzschild, l=2 even with l=2 even to l=2)" added in §§0, 12.4; (5) "rate" now specified as rate of the curvature and, modulo gauge, of the metric; (6) §12.6: choice of the second-order data and t^-6 coefficients at r=10M stated;
  (7) §12.6: step errors stated separately for u and v (needed a new run, see below); (8) comparison with [ZNB]: "one number, the origin of time, is adjusted"; (9) number of runs.
* New mode `check_U_second_order.py evolve finev` (step in v halved: dv=0.25, 4300 points, 70 s). Change of the second-order field, relative, at u=400/600: step in u halved: r=4M 3.0e-4/1.0e-3, r=10M 2.8e-5/9.4e-5, r=30M 5.5e-6/1.8e-5, scri+ 2.6e-6/6.1e-6; step in v halved: −3.6e-5 … −4.8e-5 everywhere.
  The output format of the evolve modes had too few digits for this comparison; now 8 digits.
* New check V (`check_V_referee4.py`, 7 modes, runs copies of F's scripts in `referee/F/`; only the `sys.path` line was changed):
  identities OK; source OK for three (M, r); second_order: u^-1 coefficient on scri+ −0.0140, −0.0011, +0.0032 (full field) against 0.9918, 0.9968, 1.0019 (single source term); second_order_np (data with a nonzero first-order Newman–Penrose constant): −0.0005 and 1.0001; tails 1.0001, 1.0002, 0.9998, 1.0010, 1.0004 and 1.0010, 1.0018, 1.0003; scri within 5e-4; holes −59.402 and 190.37–190.55.
  Failed first attempts of the wrapper (not of the physics): compared printed digits for exact equality (now relative 2e-3); used the arguments `5 4` for the data that belong to `6 2`; a wrong regular expression.
  Not included: F's by_data.py, by_data_jets.py. They give the ratio −1 because F took the opposite sign convention for the second fundamental form. The sign in (11.22), (11.23) was confirmed once more by hand from the quadrupole moment (I_ij = 2 P_ij t gives Psi_0 = −12 P_mm t r^-5).
* I read the complete assembled text (§§0–16) again after this. No mathematical error found. Two small additions: §13.3 Remark 7 (what is missing for z0>4: remainders of order 4+eps in [H, Thm 13.5], longer expansions are [H, Conjecture 13.7]) and the last sentence of §14.
* Considered and dropped: a sharp rate for 4<z0<5 under [H, Conjecture 13.7]. It would be conditional on a conjecture and needs a Bondi-type gauge with noninteger exponents near scri+; only a remark was added.
* Full suite: `cd solution/code; JOBS=5 sh run_all.sh`, 20:26:16–20:35:59 UTC: **135 of 135 runs exit 0** (9 min 43 s).
* 20:38 UTC: solution.md (295,823 characters), README.md, status.json installed from the pieces in scratch/v5.

## 2026-12-23 20:45 UTC — new attempt: go beyond order 6 and remove Theorem 13.5

* Idea: psi (tetrad with Psi_1=0) satisfies an exactly homogeneous linear equation. So its decay at iota+ and scri+ can be improved step by step from the equation itself, with g known only as in (H3) (Theorem 13.1), instead of being read off from the expansion of h.
  Expected gain: sharp rate for z0<5 (so far z0<=4), O(t^{-7+delta}) for z0>=5 and for data equal to Kerr outside a compact set (so far O(t^{-6-eps})), and Theorem 13.5 (sketched in [H]) needed only for Theorem A.

## 2026-12-23 21:04–21:50 UTC — Theorem L: machine checks of the key steps (scratch/v11)

* `kern2.py`: explicit solution formula (R) for the flat equation (T_l) with source, l=2..10, Gauss quadrature against exact test functions: worst relative error 3.0e-12. Orthogonality of the Jacobi polynomials P_n^(0,4) to r'^-6: exact zeros (sympy).
  (The first version `kern.py` had crashed on a removable 0/0 at the end point.)
* `w2.py`: linearised Ricci tensor: Ric_00 contains r^-1 d_u k_00 - r^-1 d_r k_01; the only terms of Ric_11 with two u-derivatives are -1/2 d_u^2 (k_22+k_33); Ric_ab^TF contains (d_r+1/r) d_u k_ab^TF. As needed.
* `w3.py`, `w3b.py`, `w3c.py` on the nonlinear Bondi–Sachs series with radiation (z0=7/2): r^7 P Psi_0 = 4 eth'(sigma^0 Psi_1^0) = 1.51553121984, the difference has order 1.000 (Bondi coordinates), 0.898 and 0.600 (after changes of coordinates with s=O(r^-1.9), O(r^-1.6)) as predicted.
  r^7 P psi converges with order 0.500 (= z0-3). l=2 projections of its limit A and of d_u B, B=4 varsigma_0 eth' psi^0: relative difference 5.8e-4 with 20 nodes, 8.5e-7 with 36 nodes (quadrature error).
* `w4.py`: a source r^-7 A(u), A=u^-2.5, produces psi_l ~ u^-7.500 for l=3..6 (gain by orthogonality); a source r^-6.5 gives u^-5.51. The coefficient of the radiation field (13.5) follows from (R) for z=3.4, 4.5, 4.8, 5.5 and l=2..7 (ratios 1.0).
* [H, Theorems 5.21, 5.23] hold for every remainder order of the data at spatial infinity, and by Steps 2 and 4 of the proof of [H, Theorem 13.1] g is this exterior solution at early retarded times. So for data in D_N the expansion at I^0 holds up to order N+eps0.
* New idea: with one order more in the lemma on the coordinates the method gives the exact asymptotics at order 7 for localized data (limit instead of O(t^{-7+delta})), and z0=5 with logarithms.

## 2026-12-23 21:30–22:00 UTC — plan for sections 12.7 and 12.8 (Theorems L and M)

(The time range in the heading of the previous entry should read 21:04–21:30.)
* Architecture changed: instead of a chain of approximate coordinate changes use *exact* null (Newman–Unti) coordinates near scri+, built from the null geodesics that end there. Then k_00=k_01=k_0a=0 exactly, all other components follow from radial ODEs, no index sets are needed.
* With these coordinates f=P_flat psi has the expansion r^-7 A + r^-8 A_8 + O(r^-9) without logarithms. The l=2 part of A is d_u B. Hence for z0>5 the coefficient D_m(u) of r^-7 in X psi_2m has a limit as u->infinity and Psi = t^-7 (sum c_m R_m 2Y2m + O(t^-eta)), c_m = (128/5) lim D_m.
  Consistency (by hand): for linear perturbations of Schwarzschild A_8=-15 M psi^0, so c_m=-384 M int psi^0_2m du; the static solution r^-5(1+5M/r) is reproduced.
* Prop. 11.5 extends to 5<=w0<8 (one more step s=4); needed for the metric at order 7.
* Nonvanishing of c_m for localized data: linear coefficient from Millet arXiv:2302.06946 (Cor. 8.5, Prop. 7.18; read again now: the constant is proportional to M, the terms with the rotation parameter cancel), Hertz potentials for compactly supported linearised vacuum data (arXiv:1908.09095 opened), and C^1 dependence of the solution on the data.
  The latter is not stated in [H]; for Kerr–de Sitter it is stated in Hintz–Vasy arXiv:1606.04014 (opened now, proof of Thm 11.2 and Thm B.1). It will be a separate, explicitly listed hypothesis.
* 21:52 UTC: first numerical test of the new formula c_m=(128/5) lim_{u->inf} D_m(u), D_m = coefficient of r^-7 in X psi_2m on scri+ (scratch/v11/x1.py = check U with two more outputs; x1_an.py).
  Compactly supported data A, B, Schwarzschild, first and second order. First order: D_1(u) = -15 int psi^0 du to 1e-7 (all u). Tail/prediction, extrapolated in t: r=30M: first order 0.994 (A), 0.941 (B); second order 0.975 (A), 0.997 (B); r=10M: 1.57, 1.17; 0.90, 1.01 (t<=600 is too short there, corrections ~175/t).
  D_2(inf) is not -15 int psi^0_2 (7.95e6 against -1.8e6 for A), so the quadratic terms matter and are confirmed. Longer runs (u<=1500) started.
* 21:56 UTC: longer runs (u<=1500, `x1L.py evolve A|B 1500`, 198 s / 156 s; analysis `x1L_an.py`). Ratio (evolved field)/(prediction (128/5) D_m(inf) R_m t^-7, on scri (2/15) D_m(inf) u^-2), extrapolated with 5 terms:
  scri: first order 1.0000 (A), 1.0003 (B); second order 0.9995 (A), 1.0001 (B). r=30M: 1.0004, 1.0026; second order 0.9931, 1.0000. r=10M: 1.0011, 1.0071; second order 0.9645, 0.9928. r=4M: 1.0015, 1.0097; second order not resolved (1.37, 0.85; 3 terms: 0.96, 0.99).
  Raw ratios at u=1500 without extrapolation: 1.02-1.03 (scri, r=30M), 1.09-1.18 (r=4M, 10M).
* `w5.py`: nonlinear Bondi–Sachs metric without half-integer terms: r^8 (P_flat psi - A r^-7) converges, successive doublings of r give 32.352027, 32.351879, 32.351805 (differences halve), so there is no r^-8 log r term.

## 2026-12-23 22:02-22:52 UTC — sections 12.7 (Theorem L) and 12.8 (Theorem M) written out and checked line by line
- Re-read the statements used from [H] in the LaTeX source (`ThmExPhg` = 5.21, `ThmExBoStab` = 5.23, `ThmSt` = 13.1 and Steps 2 and 4 of its proof): the remainder order of the data at spatial infinity is arbitrary in 5.21/5.23, so for data in D_N (any N >= 3) item 1 of (H_3) holds with order N+eps_0. [H, Thm 13.1] states existence with |b-b_0|, |S| small, but NO Lipschitz/continuous dependence of the nonlinear solution on the data (grep over the source: continuity only for the linearised problems). So everything that needs it (genericity of the order-7 term) is stated conditionally, as hypotheses (Q), (Q_0).
- Drafts (not installed): scratch/v5/p9e2.md (12.7), scratch/v5/p9e3.md (12.8), edits of p9c.md (Prop. 11.5 and Lemma 11.6 extended to 5 <= w_0 < 8), p9f.md (Theorem K(d) with proof).
- Adversarial line-by-line re-derivation of the drafts found three slips, all repaired, no change of the statements: (1) in Lemma 12.4 the angular component of the geodesic equation lacked its linear term r^{-1}W^a, and uniqueness needs lambda*b -> 0; (2) the class assumed for psi in (12.38) was too weak, corrected to [6;6]; (3) in Lemma 12.7 the integration started at u'=-v (t=0), which for boosted data can lie outside the domain, now u'=-v/2. Also: a formula planned for the radiation field at order 7 had omitted a possible l=3 part of the same order; now included ((13.9)).
- Checks run: scratch/v11/kern2.py (solution kernel, l=2..10, rel. error 3e-12), w2.py (linearised Ricci), w3b.py 20 and w3c.py 36 (nonlinear Bondi-Sachs source, coefficient 1.51553121984 = 4 eth'(sigma0 Psi1^0)), w4.py, w5.py (no r^-8 log r), x2.py (Kerr, linear order-7 amplitude: E1/a=5M-(4/3)iam, sigma0 term +(4/3)iam, D/a=-15M, c/a=-384M for m=-2..2), x1L.py/x1L_an.py (second-order evolution to u=1500M: ratios evolution/prediction 1.0000/0.9995 on scri, 1.0004/0.9931 at 30M, 1.0011/0.9645 at 10M for data A; 1.0003/1.0001, 1.0026/1.0000, 1.0071/0.9928 for data B; r=4M second order not resolved), scratch/v12/k1.py (exact constants of the l=2 and l=3 solutions of order 7, amplitude on scri; errors <= 1.2e-13), Beta-function formula in the proof of K(d) for w=5.4,5.8,6.3,6.7 and l=2..7 (errors <= 4e-12).
- check_E5_weights.py extended to s=4 and Lemma 11.6 for s=3: 23752 inequalities, all hold.

### 2026-12-23 22:52–23:27 UTC
- Written into the drafts (scratch/v5, not installed): Theorem K(d) (radiation field at order 7 under Theorem 13.1), Theorem L(c) (Newman-Penrose constants and Theorem I under Theorem 13.1 only), Theorem M / Prop. 12.8 / 12.9 (order t^-7), all summaries adapted (sections 0-2, 11-16). Scripts: scratch/v12/ed_*.py. Test-assembled: scratch/solution_v6_test.md, 366,460 characters, 126 equation tags, no duplicates.
- New checks (scratch/v12/code): check_W_homogeneous.py (exact kernel n=0..8; Jacobi residual 1.5e-50; formula rel. error 3e-12; Ricci-flat Bondi-Sachs source coefficient 1.51553121984; projection rel. 8.5e-7; gain 7.50 vs 5.50 for the comparison case) and check_X_order7.py (Kerr: D=-15M a_m, c=-384M a_m for m=-2..2; second-order evolution A/B reproduces the table in 12.8; Kerr a=0.9, m=2: evolution/prediction 0.99945 (4M), 0.99978 (10M) for l=2 data and 0.99942, 1.00034 for l=3 data).
- Slips found and repaired while writing: label of the comparison case in W (q-1=5.5, not 6); a wrong assertion in X (r^-6 coefficient for l=3 is not zero, d_u psi^1 = 3 psi^0); pass criterion in X used 3-term instead of 5-term extrapolation; "relative error 1e-7" -> "below 1e-6 for u>=100M"; remainder in step 8 of 12.7 is r^(-7+delta).
- 23:14: complete suite started in the staging copy (148 runs); 23:15: two independent reviewers started (G: 11.6, 12.7, K(d); I: 12.8 and all summaries).
- Idea for the weakest point (Prop. 12.9 is conditional on Lipschitz dependence (Q) of the nonlinear solution on the data): [H], step 3 of the proof of Thm 13.1, verifies the hypotheses of Saint-Raymond's Nash-Moser theorem for phi_D = P∘Psi_D near 0. Rescaling phi_lambda(V)=phi(lambda V)/lambda keeps all constants, so the theorem gives |U| <= C|phi_D(0)|, i.e. (Q_0); the same with base point U_D gives solutions for D' with |U'-U_D| <= C|D'-D|, i.e. (a local form of) (Q). To be worked out and checked.

### 2026-12-23 23:27–23:42 UTC — Theorem N: hypotheses (Q), (Q_0) removed
- Complete suite in the staging copy (scratch/v12/code, `JOBS=5 sh run_all.sh`): 148 runs, all with exit status 0 (started 23:14, 13 minutes).
- New section 12.9 (scratch/v5/p9e4.md, not installed yet), Theorem N, replaces the conditional Prop. 12.9. Way: [H], Step 3 of the proof of Thm 13.1, verifies tame estimates for F_D = P∘Psi_D near 0. Lemma 12.9: the scaled maps F(lambda V)/lambda satisfy the same estimates with the same constants, so Nash–Moser gives a solution with the linear bound |U| <= C|F_D(0)|; the proof is written out (theta_{k+1} = theta_k^{5/4}, orders 23d+1, 24d+1). Prop. 12.10: applied to F_D(U_{D'} + .) this gives |U_D - U_{D'}| <= C|D - D'|, i.e. Lipschitz dependence on the data. Lemma 12.11: the coefficient functions D_{2m}(u) and their limits are Lipschitz in the solution. Together with the linear theory (Prop. 12.8: c = -384 m_0 a_m, onto C^5) this gives: the coefficient of t_*^-7 is nonzero for an open dense set of data, also within the data that are equal to the given Kerr data for r >= R'.
- NOT stated in [H] and therefore marked in the text as additions of ours: uniformity in D of the constants in the tame estimates, and Lipschitz dependence of F_D on D (it enters only through the extension h^D of the data).
- `scratch/v13/nm_exp.py`: bookkeeping of the exponents and simulated recursion for d = 1, 2, 5, 11, 40 and constants up to 1e6: all inequalities needed hold.
- Slips found in my own pass and repaired: the first version of Prop. 12.10 had wrong quantifiers (smallness in a norm of order k does not control the norm of order 3d; now k = 3d, k^ = 25d+1); an awkward inequality for the shifted map; two unproved side remarks removed.
- Case z_0 = 5, J = 0 of Theorem J now covered (13.1, 'The case z_0 = 5'), so with Theorems E, H, J, M, N the exact generic rate is known for every index set with min Re > 1.
- 23:37: third independent reviewer started (J: section 12.9 and all statements about it); reviewers G and I still running. README template for the new version: scratch/v5/mk_readme_v6.py.

## 2026-12-23 23:42 – 2026-12-24 00:08 UTC — z_0 = 5, Proposition 12.12, start of the gauge question; two referee reports
- Added to section 12.9: the two missing sentences for z_0 = 5, J = 0 (the term A_m changes only through the boost), and Proposition 12.12 (data with E_0 empty or z_0 > N+eps_0 < 5, i.e. the literal classes N = 3, 4: the exponent 2+N+eps_0 is optimal for a countable intersection of open dense sets, and not for an open set).
- New question: Remark 3 of 13.3 left open how fast h = g - g_b decays in the gauge of [H] itself. Hand calculation: the gravitational-wave memory (second order in the data) forces pure gauge terms t_*^{-lambda_{l,l}}, lambda_{2,2} = 2+(2/5)z+..., lambda_{3,3} = 3+(2/7)z+..., z = e^Y (gamma^Y)^2. First numerical test `scratch/v14/cone.py`: connection coefficients from the light cone to r = 0 tend to 8/5 (l=2) and 16/7 (l=3) for small gauge parameters, as predicted by hand.
- 00:03: referee J (section 12.9, Theorem N) finished: no error that destroys the theorem; one gap in part (b) (right inverse G_c not uniform as D -> D_{b_0}, repair given in the report), part (c) wrong as written for a_0 = 0 (moving axis), attribution of the tame estimates too strong, several small additions. Report: `scratch/review9/J/report.md`.
- 00:03: referee I (section 12.8 and summaries, OLD draft) finished: Theorem M, Prop. 12.8 and all constants confirmed with own code (linear theory on Schwarzschild and Kerr, second order on Schwarzschild); wording errors (in particular the old hypothesis (Q), which is no longer in the text, and one wrong sentence in section 0), several small gaps. Report: `scratch/review8/I/report.md`.

## 2026-12-24 00:08–00:20 UTC — referee reports G, I, J worked in
- 00:05: referee G (sections 11.6, 12.7, K(d); old draft) finished: Theorem L and K(d) correct, constants 1/5, (2/15)D_2, -(2/21)D_3 confirmed with own code; ten smaller points (hypothesis N+eps_0 not in Re E_0, trace of k-slash, explicit form of the operator C^0, condition c<3/2, loss in Step 8, definition of the coefficient in K(d) for z_0>4). Report: `scratch/review8/G/report.md`.
- All findings of G, I, J accepted and repaired in the drafts (scripts `scratch/v15/ed_refG.py`, `ed_refI.py`, `ed_refJ.py`, `ed_refJ2.py`, `ed_refJ3.py`; backups `scratch/v5/bak_0010/`). Main changes: (1) proof of Theorem N(b) rewritten: right inverses with the FIXED kernel of P_0^* at the reference data and correcting sources eta_i in r<m_0, uniform by a Neumann series; (2) all vectors (c_m), (a_m) in 12.9 refer to one fixed axis; (3) it is now said exactly which tame estimates are stated in [H] ((12.46)(c) = Thm 12.8), which are asserted there with a short reason ((a),(b)), and which additions are mine (all s, uniformity, (12.47)); (4) Baire statement of Prop. 12.12 formulated without the choice of the solution; (5) factor -256/5 and the wording of Theorem M in section 0 corrected.
- Test-assembled: `scratch/solution_v6_test.md`, 401,661 characters, 132 equation tags, no duplicates.
- 00:26 UTC: improved version INSTALLED (solution/solution.md 402,489 characters, Theorems A–N, Prop. 12.12; solution/code with 148 runs, logs of the complete run of 23:14–23:27 UTC; README.md; status.json). Previous version kept in `scratch/installed_backup_0024/`.
- (Correction of the clock times in the last two entries: they were made at 00:14 UTC according to `date -u`, not 00:20/00:26.)

## 2026-12-24 00:15–00:57 UTC — tenth referee (K), repairs, new section 13.4
- 00:15: independent referee K started (section 12.9 as repaired after J, Prop. 12.12, case z_0 = 5 of section 13.1); report finished about 00:43 (`scratch/review10/K/report.md`). Confirmed: Theorem N(a),(c), Lemma 12.9 (all exponents), Prop. 12.10, Lemma 12.11, Prop. 12.12; own evolution gives c_m = -384 m_0 a_m with ratio 0.9999. Errors found: F1 a FALSE sub-case in section 13.1 (z_0 = 5, J = 0, non-real exponents with real part 5 but 5 itself not an exponent: the coefficient of the non-oscillating t^-7 term had been omitted); F2 the summaries claimed a bound at single times also in that case; F3 wrong order of quantifiers in Theorem N(b); F4 the right inverse of the linearised constraints at D is not uniformly bounded, and the text did not say how this is avoided; F5-F8 missing remarks in Prop. 12.12; F9 wording and attributions. The version installed at 00:14 UTC contains F1-F4; the repaired version replaces it.
- Repairs: scripts `scratch/v15/ed_refK1.py` ... `ed_refK4.py`, `ed_g1.py` ... `ed_g4.py`. Theorem N(b): "there is R_1 such that every neighbourhood of D contains data in V' that coincide with D for r >= R_1". Uniform right inverse: fixed inverse at D_{b_0} with correcting sources in r < m_0, Neumann series.
- New section 13.4, Theorem O (draft `scratch/v5/p9g.md`): the gravitational-wave memory forces a pure gauge term t_*^{-lambda_{l,l}} in h in the gauge of [H], lambda_{2,2} = 2+(2/5)z+..., lambda_{3,3} = 3+(2/7)z+..., z = e^Y (gamma^Y)^2. New check `check_Y_gauge_memory.py algebra|connect|dust` (21/28/9 s, all pass): connection coefficients B_2 = 2.49871247, 2.02566569, 1.80656094, 1.68105914, 1.64026594, 1.62006226 for (gamma,e) = (0.2,0.3), (0.1,0.2), (0.05,0.1), (0.02,0.05), (0.01,0.02), (0.005,0.5), limit 1.6; B_3 = 4.16010657, 3.13390258, 2.68805912, 2.44149364, 2.36275268, 2.32401649, limit 16/7 = 2.2857; two methods agree to 4e-10. An exact null-dust solution confirms the normalisation of the memory formula.
- `scratch/v15/lam.py`: expansions lambda_{2,2} = 2+2z/5-29z^2/125, lambda_{2,3} = 3+2z/5+38z^2/375, lambda_{3,3} = 3+2z/7-110z^2/1029.
- 00:54: complete suite (now 151 runs) started in staging; 00:55: referee L started for section 13.4.

## 2026-12-24 00:55–01:09 UTC — complete suite, installation of the repaired version
- (The previous entry was written at 00:55 UTC, not 00:57.)
- Complete suite in staging, `JOBS=5 sh run_all.sh`: 151 runs (148 + 3 of check Y), all with exit status 0; started 00:54:15, finished 01:07:54 UTC (13 min 39 s).
- Memory formula (13.17) compared with the published one (Bieri, Garfinkle, arXiv:1312.6871, eqs. (59), (71)-(73), opened): identical for S = 0 (coefficient 16 pi F_l/((l-1)l(l+1)(l+2)) of the displacement = c^infty/2). Citation added.
- arXiv searches for the effect of the memory on the interior in wave gauges ("memory" with "harmonic gauge", "wave gauge", "generalized harmonic", "stability"): nothing relevant found. [H] and arXiv:1711.00195 do not contain the word "memory".
- Scripts of the later referees G, I, J, K copied to `solution/code/referee/` with a README and logs of a rerun; all ran without error (kerr_own.py: as reported by the referee, the last time tau = 800 M is not resolved at r = 4M, 10M).
- 01:08:40: INSTALLED solution.md (443,582 characters, Theorems A–O), code (151 runs), README.md, status.json. This removes the false sub-case F1 and the wrong quantifiers F3. Section 13.4 is marked as not yet reviewed. Backup of the previous version: `scratch/installed_backup_0108/`.

## 2026-12-24 01:09–01:32 UTC — resonances of the gauge operator, referee L on §13.4, final reader M

- 01:09: started an independent reader (M) for a last reading of the whole text except §13.4 (version installed at 01:08).
- Exponents of homogeneous gauge potentials without incoming data (development: `scratch/v16/reso*.py`, now mode `resonances` of `solution/code/check_Y_gauge_memory.py`): for scalar type l = 0..3 and (gamma, e) = (0.2, 0.3), (0.05, 0.3) smallest singular values <= 4e-15 at the predicted degrees k = l+3+n, lambda_{l,l}+1+n, lambda_{l,l+1}+1+n, and >= 1e-9 at distance 0.003-0.004. Argument principle in 0.35 < Re k < 3.45, |Im k| < 2 for (0.2, 0.3): exactly the predicted zeros (3, 3, 1, 0 for l = 0, 1, 2, 3). First version in mpmath was too slow, replaced by numpy. Used only for the expectation stated in Remark (ii) of §13.4 (that t^-lambda_3 is the exact rate of h in the gauge of Theorem 13.5 for localised data); not a theorem.
- 01:24: report of referee L on §13.4 (`scratch/review11/L/report.md`), own code. Verdict: Theorem O(a) correct, (b) correct under (H4'), (c) correct with the declared additions. Findings F1-F12, all repaired in the drafts: a false auxiliary bound in Lemma 13.1 (harmless; the constant depends on where the source vanishes), three small gaps (existence of the linearised solution, support of translated data, joint C^2 dependence on data and boost), missing dependence of varrho_l on the cutoff, attribution of a formula to [H, Def. 11.55] (an index is missing there), and summaries that omitted the conditions.
- 01:27: second complete run of the suite (152 runs) started, `JOBS=5 sh run_all.sh`.
- 01:20: preliminary findings of reader M (nine, small): repaired so far F1 (cutoff in the extension operator, §12.9), F2, F4 (where Theorem 13.5 is needed), F5 ("near the given Kerr data" in README and status), F6 (range of constants in Lemma 12.9), F7 (single times in Theorem J(iv)).
- 01:27:00–01:40:37 UTC: complete suite in staging, `JOBS=5 sh run_all.sh`: 152 runs, all with exit status 0 (13 min 37 s).
- 01:33 UTC: searches repeated: INSPIRE "refersto:arxiv:2606.28253": 0 papers; arXiv "Price's law" + Kerr, "late-time tails" + nonlinear, "sharp decay" + Kerr, tails + "Einstein vacuum", "Newman-Penrose constants" (sorted by date): nothing newer than [ZNB] (2611.41779) that is relevant. One query (Kerr stability) was refused by the server (HTTP 429); to be repeated.
- 01:42:14 UTC: INSTALLED solution.md (450,472 characters, Theorems A–O), code (152 runs), README.md; status.json updated. Contains all repairs for referee L (F1–F12) and for the preliminary findings F1, F2, F4–F7, F9 of reader M. Backup of the previous version: `scratch/installed_backup_0142/`.

## 2026-12-24 01:42–01:56 UTC — report of the final reader M, repairs, Lemma 12.13

- 01:42–01:45: report of reader M (`scratch/review11/M/report.md`). Verdicts: Theorem A correct (given [H, Thm 13.5]); generic sharp rates for 1<z_0<5 correct; Theorem M correct (all constants re-derived); Theorem N and Prop. 12.12 correct relative to their stated inputs, one small gap (F1). No false theorem. Own computations of M: (2.2), (8.2), (8.6) in exact rational arithmetic; Regge–Wheeler evolutions for the sum formula (12.44) and the case Re z = 5, J = 0 of §13.1 (z=5: predicted -0.4806, found -0.4804/-0.4805).
- Repairs: F1 (cutoff, R_1-1), F2, F3 (already done after L), F4, F5a, F6, F7 (single times also for the metric), F8 (§1.4), F9 (borderline case), F10 (remark on [H, Remark 11.60(4)], which calls the t^-3 decay "sharp": it refers to the gauge-fixed equation with arbitrary sources), F11 ([CL] cited at (1.5)), F12 ([DR], [LO2], [Ga], Ma–Zhang 2111.04489 opened and cited; the proof of Theorem N has the same structure as [LO2] for a matter model in spherical symmetry), F13 (the 2% agreement with [ZNB] uses an empirical first correction).
- F5b (Theorem N only "for a suitable choice of the solution"): replaced by a proof. New Lemma 12.13: two solutions with the same data are related by an isometry chi, defined for r_in <= r <= R and all times, with |r o chi - r| <= delta and C^-1 t - C <= t o chi <= C t + C. Idea: the simple eigenvalue of the Weyl tensor and its eigenform determine r and the principal null directions, so d chi is bounded; continuation along t_*-lines inside the maximal development. Consequence: c[D,U] != 0 iff c[D,U'] != 0; the exponents in Prop. 12.12 hold for every solution.
- Scripts of M rerun from a clean copy (parameters r1=5, r2=15 of the evolutions recovered from the integrals I in M's logs): identical output. Added as `code/referee/M` with logs.
- Papers opened now: gr-qc/9811019, gr-qc/0309115, 1702.05715, 1702.05716, 2412.17927, 2111.04489.
- 01:53: started one more agent (N) with a narrow task: check Lemma 12.13 and the other passages changed tonight.
- 01:56: INSTALLED (backup `scratch/installed_backup_0155/` or `_0156/`), status.json updated.

## 2026-12-24 01:56–02:36 UTC — quick script, own rereading, review N, a proof of [H, Conjecture 13.8]

* `run_quick.sh` (new): 28 of the runs of `run_all.sh`, those behind the main claims, with the statement each belongs to; about 42 s on 5 processes. Tested twice in the staging folder and once in the installed one: 28 ok, exit status 0. Installed at 02:04 UTC (backup `scratch/installed_backup_0204`).
* Own rereading of §§1–4 (Theorem A), of §13.4 (all signs, Fourier and integration-by-parts steps, second differences redone by hand) and of Lemma 12.13. No error found.
* Review N (AI agent, scope: Lemma 12.13 and its uses, perturbations of the data in §12.9, Theorem J(iv), Remark (ii) of §13.4, the remark on [H, 11.60(4)], five entries of §15); report `scratch/review12/N/report.md`, final at 02:16. No error that affects a theorem. 13 findings: missing hypotheses on r_in, R, delta in Lemma 12.13 and two reasons in Step 1 of its proof; Theorem J(iv) needs an exception for z0=5, J=0, and a remark that the point (r_0, omega_0) depends on t; in Remark (ii) of §13.4 the exponents for l=0 were wrong and small shifts of the degrees k were missing, and the numerical count was for one pair (gamma, e) only; two descriptions in §15 ([DR], [LO2]) said slightly too much. All repaired (scripts `scratch/v15/ed_N1.py`, `ed_N2.py`). N also gave a short argument that there are no further resonant degrees; I checked it against [H, Lemma 6.8] and included it.
* Check Y, mode `resonances`: the count of resonant degrees (argument principle) now runs for three pairs (gamma, e) = (0.2, 0.3), (0.05, 0.3), (0.1, 0.45).
* **New (by-product, not part of the question): Theorem P, §13.5: a proof of [H, Conjecture 13.8] on the Bondi mass.** It follows from the equation behind (13.16) applied to phi_S^* g, with the comparison of the two rest frames. Result: M_B(phi_S^* g; u) -> m_0 (u -> -oo), -> m cosh(chi) (u -> +oo), mass loss formula (13.11) of [H]; m_0 sinh(chi) v = p, m = sqrt(m_0^2+|p|^2) - E with the radiated energy E and momentum p; hence m <= m_0 e^(-chi), stronger than [H, (13.12)].
* Check Z (new, `check_Z_bondi_mass.py`): `algebra` (sympy) all exact. `boost`: nonlinear radiating Bondi–Sachs metric seen from a frame with v = 0.45: M_B from the curvature 1.012271625750355 (u=0.7), 1.125837838206423 (u=-0.9), predicted values agree to 3.2e-16, 2.8e-17; mass loss 0.11356621245607, agreement 6.8e-17; v = 0: 0.9261037037037037, 1.023583284742468, agreement <= 4e-33. `hawking`: Hawking masses from the mean curvature vectors of the spheres t_*=u, r=R, extrapolated to R=oo: agreement 1.1e-34 (v=0), 5.9e-33, 7.3e-33 (v=0.45). A first version of the transformation law of sigma^0 in my script was wrong (factor 1/K instead of K); the test failed and showed it.
* Literature for the Bondi mass (arXiv API, about 02:13 UTC): "Bondi mass" with Kerr and stability: no hit; "Bondi mass" with "nonlinear stability"/"mass loss": only arXiv:1711.00195. Opened: arXiv:1711.00195 (Hintz–Vasy, Theorems 1.10, 8.14), arXiv:2104.11857 (Klainerman–Szeftel, §§3.4, 3.8: Bondi mass, its limit m_oo and its law for slowly rotating Kerr), arXiv:2412.20119 (Klainerman–Shen–Wan, Theorem 1.15: laws for energy, momentum, centre of mass, angular momentum; Theorem 1.17: estimate for the displacement of the centre of mass, "recoil"). None contains the relation between final mass, boost and radiated energy. Two queries returned HTTP 429 (Bondi momentum and Kerr; recoil and Bondi and inequality); to be repeated in the final search.
* 02:33: independent review of §13.5, of the changed Remark (ii) in §13.4 and of the repaired hypotheses started (AI agent Q, `scratch/review13/Q`). 02:35: complete run of the suite started (155 runs).

## 2026-12-24 02:36–03:16 UTC — complete suite, correction of a search, review Q, the inside of the black hole (§13.6)

* 02:35:32–02:50:25 UTC: complete suite in staging, `JOBS=5 sh run_all.sh`: 155 runs, all with exit status 0.
* **Correction of the entry of 01:33 UTC.** The INSPIRE query "refersto:arxiv:2606.28253" gave 0 papers because it was formed wrongly, not because nobody cites [H]. With the INSPIRE control number (`scratch/citers.py`) there are 19 citing papers: 2612.36763, 2609.06344, 2607.08958, 2612.34877, 2612.23128, 2612.14297, 2612.00023, 2610.39181, 2610.13612, 2609.40315, 2609.40068, a thesis (Haghshenas), 2609.33661, 2609.23872, 2609.20809, 2609.13394, 2608.11823, 2607.09326, 2606.27658. Titles and abstracts checked: none treats Remark 13.6 or sharp nonlinear rates. The statements in README and solution.md are changed accordingly.
* Opened: arXiv:2609.40068 (Szeftel, *Kerr stability in the full subextremal range*: independent proof of stability, no expansions, no sharp rates; its Theorem 1.4 extends the Bondi mass statements of Klainerman–Szeftel to all |a|<m; §13.5 now says so and claims less), arXiv:2604.04877 (Luk–Sbierski), 2603.17911 (Gurriaran), 1710.01722 (Dafermos–Luk), 2411.12568 (Hintz, horizons).
* arXiv queries 02:52–03:02 UTC ("strong cosmic censorship"+Kerr, "weak null singularity", "Kerr Cauchy horizon", "Cauchy horizon"+vacuum+generic, "Kerr stability", Lipschitz+inextendibility): no paper that derives the assumptions of Luk–Sbierski or Gurriaran for solutions given by Cauchy data. The seventh query (recoil+Bondi+black hole) was refused with HTTP 429; it is being repeated.
* **New (second by-product): Theorem Q, §13.6.** The decay theorems of this work verify the assumptions of [arXiv:2604.04877, Theorem 1.2] for generic data (a_0 != 0; z_0 in {2, 5/2, ..., 5}, or z_0 > 5, or localised data): q = 2 min(2+z_0,7) - 1. So the Cauchy horizon near i^+ is a weak null singularity for generic data. The conclusion itself is quoted from that paper.
* Checks for it: `check_C2_kerr_tail.py ... horizon` (field at r_+ and inside, a = 0.9): ratio to kappa_2 R_m tau^(-2-z) at r_+, tau = 400 -> 800: m=2, z=3/2: 1.11271+0.05532i -> 1.06167+0.02593i; m=1: 1.09160+0.09991i -> 1.05254+0.04747i; m=2, z=4: 1.06826+0.09100i -> 1.03587+0.03466i; m=0 (profile vanishes at r_+): local exponent 4.5415, predicted 4.5. The first version of this mode reported FAIL: a NaN at r_+ (0**0 in ball arithmetic) and an acceptance test that did not allow a change of sign of the deviation at r = 4; both corrected (Horner scheme, test adapted), then all four runs OK.
* New check AA (`check_AA_interior.py`): `profile` exact (p_m = A_m of 2603.17911 (4.1.1); p_m(r_+) = (2/3) a m (a m - 2ik)(k^2+a^2m^2)); `typeD`: linear terms <= 7e-40, order in the displacement 2.0001; `gauge` (g_b + v^-4 H, a = 0.7): |Theta-id| v^3 = 1.158, 0.974, 0.898, 0.832, 0.800 for v = 61...246, local exponents 3.43 -> 3.14 (limit 3); the difference between R(e4,m,e4,m) and the linearised scalar decays with exponents 6.55, 6.75, 6.81, 6.92 (bound: 6). Errors made on the way: a factor in e_3 (2/(r^2+a^2), not 4), a too slow first version (timeout), wrong extrapolation for an example that oscillates with the rotation of the horizon.
* 03:05: review Q finished (`scratch/review13/Q/report.md`; scope: Theorem P, Remark (ii) of §13.4, Lemma 12.13, consistency). No error that affects a theorem; own Hawking-mass test without symmetry, both polarisations, generic boost, chi up to 0.9: agreement 1e-14. Findings, all repaired as proposed (`scratch/v16/ed_1.py`, `ed_Q.py`): [H] refers to §8 of arXiv:1711.00195, not to §1.3; the reason for spheres of constant area radius was incomplete; arXiv:2104.11857 also states m_oo < m_0; Remark (i) of §13.5 needs the extra facts of Theorem O; order of the choice of the constants in §12.9; the parenthesis in Remark (ii) of §13.4 is now marked as a sketch, with the two missing steps; test of check Z described more precisely.
* Compared line by line: §13.6 against [arXiv:2604.04877, §§1, 2.4, 4.1, 4.2.1, Theorem 6.7] and [arXiv:2603.17911, §§1.3.3, 1.5, 4.2]. Changes: coordinates agree only up to a translation in u; f > 0 for s > 0 is needed and holds; the comment on other exponents restricted to 1 < z_0 <= 4, because Remark 1.5.2 of 2603.17911 assumes a rate exponent of at most 3+delta for the metric.
* 03:13: complete suite with the 7 new runs (162) started; reviewer R (AI agent, scope: §13.6) started, folder `scratch/review14/R`.

## 2026-12-24 03:16–03:40 UTC — comparison with Boschetti–Campiglia, complete suite (162), review R of §13.6, installation

* **Comparison with literature on null infinity.** Opened: arXiv:2603.22681 (Boschetti, Campiglia: matched expansions at the end of null infinity), arXiv:2603.08705 (Compère, Robert), arXiv:2603.09844. The matching condition (68) of arXiv:2603.22681, for one massive body in the final state, is equivalent to (13.5) of `solution.md` for z_0 = 2, for every l. So the relation between the peeling-violating coefficient and the u^-1 tail at null infinity (Theorem K for z_0 = 2) was known from formal matched expansions; the text, README and status now say so. New check K2 (`check_K2_matching.py`, Taylor series in theta and jets, 9 s; a first version with symbolic third covariant derivatives ran into a timeout of 110 s without output): Psi_0 = -p_mm r^-4 (relative error 2.5e-28), normalisation (1.5e-44), (1/2) D^3 C^1 + D.p = 0 for l = 2,...,8 and all m, 77 cases (relative residual 4.5e-49), control with a wrong factor fails (>= 0.014).
* arXiv queries repeated (Lipschitz+inextendibility; recoil+Bondi+black hole; "Bondi mass"+Kerr; "black hole interior"+vacuum): nothing relevant. All queries answered this time.
* 03:13:15–03:29:38 UTC: complete suite in staging, 162 runs, all with exit status 0. 03:31: check K2 separately, exit status 0, then added to `run_all.sh` (163 runs).
* Scripts of the reviewers Q and R copied to `code/referee/Q`, `code/referee/R` and run once from there (logs in `code/referee/logs`); the output of R's script is identical to R's own.
* 03:37: review R finished (`scratch/review14/R/report.md`; scope: Theorem Q, §13.6). The agent tried to refute the theorem and could not; own test of Steps 2–4 also for s > 0 (which check AA does not cover): form of the metric to 1e-10, last local exponents 3.00 (Theta - id), 2.9–3.7 (metric coefficients), 3.99 (alpha), 6.92 (difference to the linearised scalar) for p = 4. 13 findings, all checked against the sources and repaired (`scratch/v16/ed_R2.py`, `ed_R3.py`, `ed_R4.py`): Step 6 used that h is small (this is in the proof, not in the statement, of [H, Theorem 13.1]; the solution of Proposition 12.10(i) is taken now); "limit point" in (b) replaced by convergence, as in [LS]; [LS] use a third fact from a paper in preparation, which also follows from (13.26); the set S of [LS] contains xi, not xi-bar; normalisation of Gurriaran's scalar ((r^2+a^2)^2 Psi); reference for z_0 = 9/2; the gauge does not depend on p'; "one power" for m = 0 is proved for the linear equation only; (S_J) missing in a table.
* Own error, noticed after two minutes: the status file of 03:33:51 UTC named a wrong arXiv number for Luk–Sbierski (typed from memory). Corrected at 03:35:19 UTC to arXiv:2604.04877, the paper that was opened. The wrong number never was in README or solution.md.
* 03:38: INSTALLED (backup `scratch/installed_backup_0338/`), status.json updated.

## 2026-12-24 03:40–04:05 UTC — clean-copy run, typeset version, final reading

* 03:39:32–03:54:40 UTC: complete suite of 163 runs from a clean copy of the installed folder (`scratch/final_test/solution/code`, `JOBS=5 sh run_all.sh`): exit status 0 for all. Comparison of all 163 logs with the installed ones: 68 differ, in every case only in run times and one path name; all numbers are identical.
* 03:40: papers citing [H] on INSPIRE queried again: the same 19, nothing new that is relevant.
* Reread §§0–2, 13.4, 13.6, 15, 16 and README. Comment (vii) of §13.2 (not seen by a reviewer) checked once more line by line against arXiv:2603.22681, (13), (20), (27), (34), (39), (68).
* Typeset version `solution/solution.pdf` (97 pages) made with `solution/make_pdf.py` (packages pypandoc_binary and typst from PyPI). Read all pages. Found through it: a broken table row in §14 (check Y), a macro that GitHub does not know (`\slashed`, replaced by `\mathring`), five equations wider than the page (split), a review history of one page (replaced by a table at the end of §16; the number of reviewing agents is nineteen: four for §§0–10 in the first three rounds, fifteen later).
* Installed 03:52 and 04:04 UTC (backups `scratch/installed_backup_0352/`, `_0404/`); status.json 04:04:35 UTC.

## 2026-12-24 04:05–04:50 UTC — Theorem B at second order of perturbation theory (new mode of check U), shorter README

* Gap noticed when rereading §§12.6, 14: the second-order (nonlinear) evolutions covered compactly supported data and z_0 = 4, not the main range 1 < z_0 < 3 of Theorem B. New mode `check_U_second_order.py slow z [T]`: data K = r^-z (z = 5/4, 3/2, 5/2) or r^-2 log r (z = 2) for large r, psi_2 = 0 on the initial cone.
* First trial z = 3/2: the second-order field decayed only like t^-4 (local power 4.02), half a power faster than the first-order field t^-3.5. Explanation: psi_2 = 0 in the tetrad with Psi_1 = 0 means a term q_2 r^-(1+2z), q_2 = -(16/21) q^2/((2-z)^2 M), in Psi_0 (verified with sympy). It is conserved along null infinity (1+2z < min(3+z,5) for z < 2), so it generates the tail kappa_2(2z-1) q_2 t^-(1+2z): an absolute prediction for the second-order field.
* Results at u = 3000 M (`logs/check_U_second_order.py_slow_*_3000.log`, about 10 minutes each): first-order field / prediction extrapolates to 0.9999 ... 1.0002 for all four z at r = 4, 10, 30 M. Second-order field / its own prediction: 1.003, 0.999, 0.984 (z = 5/4), 1.009, 1.005, 0.987 (z = 3/2); local powers 3.498 and 4.003 at r = 10 M (predicted 3.5 and 4). z = 2: coefficient of t^-5 log t between 0.91 and 1.11 of the predicted -(1024/105) q^2/M. z = 5/2: second-order field 6.9e-5 of the first-order prediction and decreasing.
* At null infinity: first-order coefficient of r^-(2+z) constant to 1e-6; second-order coefficient b_2(u) agrees with (2/7)(z-1) q int K_r du to 6e-4 of its maximum and tends to 0. So no correction of the amplitude at second order, as Theorem B says.
* Errors on the way: at first b_2 was read off at the last grid point, where the finite-difference derivative of a growing function is wrong (factor 2.19 against the law for z = 3/2); now 20 points inside. For z = 5/2 the r^-5 term had to be eliminated (two radii).
* Suite: 167 runs. §12.6, the table in §14, §0 (Theorem B) and README changed accordingly. README shortened (result section: seven points instead of seventeen). Installed 04:48 UTC (backup `scratch/installed_backup_0448/`).

### 2026-12-24 04:50–05:03 UTC — closing a declared gap in Theorem O; comparison of versions
* Word-level comparison of the current text with the version read by the last full reviewer (01 h UTC): §§3–8, 10, 11, 12.1–12.3, 12.5, 12.8 unchanged; the small changes in §§1.1, 1.3, 1.4, 2, 9.1, 9.5, 12.4, 12.7, 13.1 rechecked, no error found.
* Theorem O(c) for the gauge of [H, Theorem 13.5] used a "standard fact" (an isometry between two such metrics induces a BMS transformation) that was declared as not proved. First plan: the two metrics are related by an exact Lorentz transformation up to retarded time 1. **This is wrong in general**: the LaTeX source ([H], discussion before Theorem 5.23) shows that for different boost parameters the solutions near scri+ are not pull-backs of one another, because the gauge term chi_0 E^Upsilon is not boost invariant; it holds only near Sigma_IVP.
* Second plan, carried out: new **Lemma 13.4** (§13.4). Integrate the transformation law of the Christoffel symbols along lines x=const from Sigma to t_*=r: d chi = Lambda + O(r^{-1+2 delta}). The Kretschmann scalar at iota+ (48 m^2/r^6 + lower order) forces r(Lambda p) = const r(p), so Lambda is a rotation, m'=m, and by the polar decomposition S'=S, Lambda=1. The null condition for d chi(l) gives convergence of t_* o chi to t_* + alpha(omega); so Psi_4^0, the news and M(omega) agree up to this shift, M'=M. Consequence: B_l in Theorem O depends only on the data; Theorem O(b),(c) now needs only (H_4').
* Exact checks added to `check_Y_gauge_memory.py algebra` (item 6: Ricci flatness and Kretschmann scalar of gbar+(2m/r)dt_*^2, norm of (1+a)l+e+cn, boost matrices): ALL OK (21 s).
* Passages changed: §0 (Theorem O, table), §1.4 (notation), §13.4 (introduction, (c), proof of (c), Remark (iii)), §13.5 Remark (i), §16 items 2, 4; README; status script. Not yet installed.
* Started a reviewing agent for the three passages added after the last reviews (Lemma 13.4; comment (vii) of §13.2 with check K2; "Theorem B at second order" in §12.6 with the slow mode of check U).

### 2026-12-24 05:03–05:07 UTC — complete suite from a clean copy
* `JOBS=5 sh run_all.sh` in a clean copy of the installed folder (version of 04:48 UTC), 04:48:50–05:06:23 UTC: 167 of 167 runs exit 0. Comparison with the installed logs: 88 of 167 files differ in the raw text, all differences are run times; all other numbers identical.
* Test PDF with Lemma 13.4: 98 pages, no overflow; pages 77, 78 looked at.
* Reread §§3, 4 (Theorem A) and §0: no change needed. In Lemma 13.4, step (2), the reference to Step 1 of the proof of Theorem O made precise (only its statement on the curvature is used, which needs §1.1 only).
* 05:07 UTC: installed the version with Lemma 13.4 (backup `scratch/installed_backup_0507`); README now takes the page number (98) from the PDF; `check_Y_gauge_memory.py algebra` run again (exit 0, 19 s); status.json refreshed 05:07:54 UTC.
* 05:08–05:18 UTC: last literature check. INSPIRE: the same 19 papers cite arXiv:2606.28253. arXiv (newest first; queries on Kerr stability, "Price's law", nonlinear black hole tails): nothing that concerns the question. Two titles not seen before were read in abstract on INSPIRE: arXiv:2612.24785 (second and third order ringdown signals on Schwarzschild; no late-time rates for the vacuum equations) and arXiv:2612.23166 (numerical extraction of quasinormal modes and tails for test scalar fields on deformed backgrounds). Neither affects the claims; not cited. One arXiv query timed out and one was refused (HTTP 429); after that no further arXiv queries.

## 2026-12-24 05:18–05:43 UTC — review S and the repairs

* Report of the reviewing agent on the three late additions (`scratch/review15/S/report.md`; its scripts are now in `solution/code/referee/S`): no stated result is false.
  * *Lemma 13.4:* proof confirmed step by step. The lemma allowed a supertranslation alpha(omega) between the two metrics; the agent showed that alpha = 0, because both metrics are perturbations of the same (phi_S)_* g_{b_0} near I^0 and scri+ with perturbations of order z_0 > 1 at I^0. I checked this argument and rewrote the lemma: N' = N (step (3): |chi(p)-p| <= C r^{-min(z_0-1,1)+5 delta}). Wording repaired: chi is phi_S' o phi_S^{-1} *on* the initial surface; near it only for metrics in the same gauge (checked in the source, Steps 2 and 4 of the proof of [H, Theorem 13.1]).
  * *Comment (vii) of §13.2:* the reason why the right-hand side of [BC, (68)] vanishes (c^{rad+} = -2Gp) and the right source of the matching (arXiv:2603.09844, (5.17), (5.19)) added. The agent confirmed the relation with own code for both parities, l = 2,...,8.
  * *§12.6, slowly decaying data:* (a) the entry 6.3 of the table (local power, z_0 = 5/2, r = 4M) was rounding noise; (b) "predicted power > 5" was not derived; the right prediction is t^-6 with the amplitude kappa_2(4) q_2 = 26.25; (c) for z_0 = 2 the complete leading term is -(1024/105)(q^2/M) t^-5 (log(t/2)-11/6), I had only the logarithm; (d) Lemma 5.2 was cited outside its hypotheses (right reason: p_1 has no term r^-(2+2z_0)).
* Check U changed. `slow`: absolute prediction for all four exponents, extrapolation of the second-order field, local power over the last 10% of u. `chain`: laws for the coefficients of r^-(2+z), r^-(3+z), r^-(1+2z) at null infinity (exact). First version of the new pass criterion failed for z_0 = 5/4, 3/2 at T = 1000 (extrapolated 0.73–0.94 although the ratios themselves were 0.955–1.030): terms of faster decay are still too large there for an extrapolation. Now for z_0 < 2, T < 3000 the ratio itself is tested (|ratio-1| < 0.06); for T = 3000 the extrapolated value (|..-1| < 0.01).
* Results, u = 3000M, r = 4;10;30M, second-order field / own prediction: 1.003;0.999;0.984 (z_0=5/4), 1.009;1.005;0.987 (3/2), 1.014;1.008;0.988 (2), 0.804;0.801;0.783 (5/2); extrapolated 0.993;0.993;0.994, 0.994;0.995;0.996, 0.997;0.997;0.999, 1.002;1.000;1.001. For z_0 = 5/2 the correction is about -600M/t; a fit with an additional term t^-1/2 gives no significant coefficient for it (r = 10M: between -0.3 and 0.1, against -590 for 1/t).
* The agent's own evolution (another discretisation, u <= 60M, z_0 = 2 and 5/2) rerun by me: psi_1 agrees to 2e-6, psi_2 to 1e-4 or better (relative), except near a zero of psi_2 at r = 10M, u = 50M.
* `check_Y_gauge_memory.py algebra`: test of the norm of (1+a)l+e+cn removed (no longer used); ALL OK (15 s).
* Text: §12.6 (paragraph and table), §12.9 (Lemma 12.13, Step 1), §13.2 (vii), §13.4 (Lemma 13.4), §14 (row of check Y), §16 (20 agents); README, status script. Test PDF: 98 pages, no overflow; pages 47, 48, 69, 77, 78 looked at.

### 2026-12-24 05:43–06:13 UTC — final runs and installation
* Eight evolutions with slowly decaying data repeated with the final code of `check_U_second_order.py slow` (T = 3000: 05:39:56–05:51:06 UTC, four in parallel; T = 1000 for z_0 = 5/4, 3/2): all exit 0, numbers identical with the first series. Logs `logs/check_U_second_order.py_slow_*`.
* Scripts of the reviewing agents E and M contained absolute paths of this machine; replaced by relative ones; the modes `evolve`, `scri`, `zerilli` of `check_T_referee3.py` and the scripts of M run again from the installed folder.
* Complete suite from a clean copy of the final code (`scratch/final_test4`), `JOBS=5 sh run_all.sh`, 05:55:05–06:11:08 UTC: 167 of 167 runs exit 0. Compared with the stored logs only run times differ. (A run started at 05:51 with the previous code was stopped after 3 minutes, because the paths just mentioned were changed.) The logs of this run are installed.
* Text: wording of the prediction for z_0 = 2 in §12.6 (differentiation with respect to z at z = 3; (10.1) itself is stated for Re z < 3 only); points at which the constraint (12.15) was evaluated.
* Installed 06:12 UTC (backup `scratch/installed_backup_0612`): solution.md (526,054 characters), solution.pdf (98 pages), code, README.md; status.json refreshed.

### 2026-12-24 06:13–06:29 UTC — accuracy of the evolutions with slowly decaying data
* These runs had only been controlled by the constraint (12.15) and, up to u = 60M, by the reviewer's own code. New mode `check_U_second_order.py steps z`: the runs up to u = 1000M repeated with half the step in u and with half the step in v (four processes, 06:20:21–06:27:17 UTC, all exit 0; logs `logs/check_U_second_order.py_steps_*.log`). Largest relative change at r = 4, 10, 30M, u = 200, 400, ..., 1000M: first order 9e-8; second order 3.2e-6 for z_0 <= 2; for z_0 = 5/2 1.3e-4, and 1.3e-3 at u = 600M, where the field changes its sign. (The first trial with a separate script, 06:14–06:20, gave the same numbers.)
* Rounded bounds in §12.6 checked against unrounded values and corrected where the rounding went the wrong way (e.g. "at most 1e-4" for 1.06e-4).
* §14: the eight longer runs of check U that are not part of `run_all.sh` are listed with their commands; reviewer S added to the list of folders.
* Quick suite in the clean copy: 28 of 28 passed (43 s).
* Installed 06:27 UTC; complete suite started again from a clean copy, because `check_U_second_order.py` (used by check X, too) has a new optional argument.

### 2026-12-24 06:29–06:47 UTC — last complete run and final installation
* `JOBS=5 sh run_all.sh` in a clean copy of the final code (`scratch/final_test5`), 06:27:43–06:45:22 UTC: 167 of 167 runs exit 0. Compared with the logs of the run of 05:55 UTC: only run times differ. The logs of this run are the installed ones.
* Installed 06:46 UTC (backup `scratch/installed_backup_0645`): solution.md, solution.pdf (99 pages), code, README.md; status.json refreshed 06:46:07 UTC. After the start of the run only the text was changed (bounds in §12.6), no code.

## 2026-12-24 06:47–07:25 UTC — adversarial review after the stop hook; new approach: full nonlinear evolution on light cones
* Weakest step chosen for a test: the *nonlinear* content of Theorems B, L, M (radiation, mass loss and memory do not change the leading amplitude; no t^-3 term). So far it had been tested only at second order of perturbation theory and by one published simulation (Newman-Penrose case).
* New approach: axisymmetric vacuum Bondi-Sachs evolution on the outgoing light cones of a regular central geodesic, reflection symmetric. By symmetry the frame at the centre needs no correction, u is proper time, and the tidal field E(u) at the centre is an invariant with a parameter-free prediction E/E_lin -> 1. (A regular centre replaces the black hole: the final state is flat. This tests sections 5, 6, 12.7, 12.8, not the Kerr part.)
* Failures on the way (scratch/v17): (1) grid variable g_l with one-sided differences at r=0: growing modes for l>=4 (eigenvalues +40..+390 at h=0.1) -> factor tanh^(l-2) taken out of each mode, then the linear operators are stable. (2) blow-up at large r for a>=1: the coordinates flow along null infinity, time step must follow this speed; central stencils and dissipation outside. (3) noise in the highest mode grew by 10^3 at each change of the grid -> polynomial fit near the centre for the high modes. (4) at h=1/40 an error of 1e-2 near r=1: stencils biased the wrong way where the characteristic speed changes sign -> bias only for r<0.5, dissipation 1.0; afterwards the solutions at h=1/20,1/30,1/40 agree to 2e-6, 7e-8.
* Results (code: scratch/v12/code/check_BB_nonlinear_cone.py, logs scratch/v17/bb): linear regime against the exact solution up to u=1000: relative error <=9e-6. All ten components of the Ricci tensor, computed with sympy from the metric, vanish up to 1e-2 (h=0.1), 5e-4..1e-5 (h=0.05), also those that the scheme does not use.
  z0=2, a=1: E/E_lin = 17.4 (u=1), -0.50 (3), 0.82 (10), 1.0036 (100), 1.00021 (1000). a=-5/2: 4.5, 2.2, 2.4, 1.011, 1.0015. All 14 runs with |a|<=3/2, z0=5/4,3/2,2,5/2: extrapolated limit within 1.5e-4 of 1.
  Localised data G=a r^2 exp(-r^2) (no tail at all in linear theory): E u^7 -> 1.08 (a=1/4), 8.5 (a=1/2), odd and cubic in a: the rate t^-7 of Theorems M, N. The profile on the cones is F(7,5;6;-2r/u) within 15% at u=20.
  An apparent t^-3 term for a=-1 (coefficient 4e-4) was an angular truncation error: 4.2e-4, 6.0e-5, 7.2e-6 for 6, 8, 10 modes, independent of the radial step.

## 2026-12-24 07:25–07:45 UTC — nonlinear evolution (check BB): final form
* Changes after the first results: evolution to u=4000 instead of an extrapolation (Aitken was unstable where the differences were nearly constant: 0.9896 for a=-3/2); Legendre instead of monomial basis for the angular derivatives (with 22 nodes the monomial basis was ill-conditioned and the run a=5/2 failed at u=0.12); 16 modes for a=+-5/2; a factor 2 of mine in the profile test was wrong and has been removed.
* Final numbers (scratch/v17/bb/*.log): E/E_lin at u=4000 for all 16 runs (z0=5/4,3/2,2,5/2; |a|<=5/2) between 0.99981 and 1.00047; e.g. z0=2, a=5/2: 141 (u=1), -0.72 (3), 0.63 (10), 1.0120 (100), 1.00086 (1000), 1.00021 (4000). Linear regime: relative error <=2e-5 up to u=4000. Ricci tensor: 1.3e-2 -> 3.4e-4 (fine grid; other cases 1e-4, 5e-6).
* New mode np: z0=7/2 and z0=4 (nonzero Newman-Penrose constant 12a): ratio at u=500 between 0.9999 and 1.0003 -> Theorems H and I(a) for the nonlinear equations.
* Localised data: tail t^-7, C=68 a^3. Agrees with Rostworowski (arXiv:2612.00198, 2612.11693, opened again): second-order tails cancel on Minkowski space, third-order tail ~ r^3/t^7 of his master scalar, evolutions there up to about 6 widths.
* Consistency with section 12.6: the correction t^(-1-2z0) found there comes from the special second-order data (psi_2=0 in the tetrad with Psi_1=0, on a background with mass) and is absent here, as it should be.
* Added Corollary 12.14: in each ten-parameter family of data used in the proof of Theorem N at most one element does not have the exact rate t^-7 (codimension 10 instead of only "open and dense"). Proof: (12.50) for pairs of parameters.
* Not possible with this method: a black hole. In coordinates based on retarded time the horizon is at u=infinity, gamma_r^2 is concentrated in a layer of width exp(-u/4M) and beta diverges; a double null code would be needed. So the region near the black hole and the final boost remain untested at the nonlinear level (stated in section 16).
* Complete suite (177 runs) from a clean copy started at 07:34:16 UTC.

**07:46 UTC (12-24).** Corollary 12.14: added the consequence for D = D_{b_0} (all data D_{b_0}(v), v≠0, have the exact rate t^{-7}). Mode `np` of check BB complete (133.8 s, ALL OK): E/E_lin at u=500: z0=7/2: 0.999934, 0.999924, 1.000298; z0=4: 1.000021, 1.000053, 1.000068 (a = 1/2, 1, -1). Text of check BB filled from the logs. An independent AI review of check BB and of Corollary 12.14 was started (folder scratch/review16). Suite of 177 runs in the clean copy: 35 finished, none failed.

**07:46–07:53 UTC (12-24).** Suite of 177 runs (clean copy scratch/v17/clean3, JOBS=6): 07:34:16–07:52:42 UTC, exit code 0, 177 finished, 0 failed (contains check BB without mode `np`).
New idea for the part that check BB did not test, the *effect of the final boost* (Theorem B: the amplitude is the l=2 part of the leading coefficient in the rest frame of the final state). Generalised the code to data without reflection symmetry (all l = 2..Km+1); generators of scri integrated together with the evolution (dy/du = -(1-y^2)W_infinity). Test of the generalisation: a=1, z0=2 with and without imposed symmetry agree to 1e-11 at u = 1, 3, 10, 20.
Data: gamma = sin^2(theta)[a2 r^2 exp(-r^2) + a3 cos(theta) r^3 (1+r^2)^(-(3+z0)/2)]: leading term purely l=3, so without boost there is no t^{-2-z0} tail at the centre.
First numbers (z0=2; E/predicted at u = 200, 500, 1000): a2=a3=1, 26 nodes, l<=18: 1.0351, 1.0117, 1.0066 with v = 0.0249; differences of the rapidity between generators 1.8e-3 (18 nodes) -> 7.3e-4 (26 nodes). a2=a3=1/2: v = 0.006105, differences 5.7e-5 (18 nodes) -> 1.3e-6 (26 nodes); 1.0594 at u=200.
Failures: a2=2, a3=1 (24 nodes) breaks down at u=0.81; a2=-1, a3=1 with 22 nodes shows a spurious t^{-3} term (coefficient about 3e-4, angular truncation), so more modes or smaller amplitudes are needed there.

**07:53–07:59 UTC (12-24).** Boost test finished as mode `boost` of check_BB_nonlinear_cone.py (36 nodes, l<=24, u<=4000), final script sha256 c44400ff35b3…; all modes are being run again from the clean copy scratch/v17/clean4 (start 07:54:18 UTC, 7 processes). E/predicted at u=4000 (nothing fitted; v from the generators of scri):
a2=a3=1, z0=2: v=0.02481, 1.00131; a2=a3=1/2, z0=2: v=0.006105, 1.00152; a2=-0.7, a3=0.7, z0=2: v=-0.01431, 1.00176. (Earlier run with b1.py for a2=a3=0.7, z0=3/2: 0.99974.) Seven generators give the same rapidity up to 5.0e-5, 3.4e-7, 2.0e-5.
For a2=a3=1/2 a relative drift of about -1e-3 at u=4000 remains, independent of the number of modes: a t^{-3} artefact of size 1.4e-9 of the discretisation in r or of rounding; harmless for the first table (relative 2e-6 there).
New separate check BB2 (check_BB2_boost_amplitude.py): the amplitude in a boosted frame (Lemma 8.1(ii) with kappa_2) against an exact linear l=3 solution evaluated on x = vt: |ratio-1| <= 9e-13 for z0 = 1.25, 1.5, 1.75, 2.5, 2.8 and v = 0.025, 0.3, 0.7, 0.9; A = 0 for z0 = 4 (2e-45).

**08:02–08:07 UTC (12-24).** Independent AI review of check BB and Corollary 12.14 (scratch/review16/report.md; state of the text of 07:45, i.e. before the boost test). Result: evolution equations and code confirmed (own derivation, own evolution), proof of Corollary 12.14 correct. Findings, all accepted: (1) sign: with Psi_0 = R(l,m,l,m) the tidal field is E = -Psi_0/sin^2(theta), and the r^{-6} coefficient for z0=4 is -12a (I checked the sign again with the geodesic deviation equation: (r e^gamma)''/(r e^gamma) = -R(l,e,l,e)); (2) "nothing in common", "140 times the linear field" is misleading: the large ratios occur at zeros of E_lin (z0=2: u=0.994, 3.464). Better measure max|E-E_lin| over u=1..10 divided by max|E_lin| for u>=1, computed from my logs: 0.10-0.67 for |a|<=1, 1.36 and 0.21 for a=3/2, -3/2, 4.5 and 0.35 for a=5/2, -5/2; (3) the final state is flat, so effects proportional to the final mass are not tested; (4) numbers of angular modes not given, no test at the resolution of the table up to u=4000 (new mode `modes`); (5)-(11) smaller points; (12)-(15) wording in Corollary 12.14 (one right inverse for all v; hypotheses; case z0=5, J=0; remark on 7 instead of 10).
Mode `identity` failed at first (07:54 version): tolerance 1e-5, but with 12 modes the generators return only up to 7.5e-5; now two resolutions and a convergence criterion.
Final script (sha256 3b0cfb4375e9…): complete rerun of all 19 runs of check BB and of BB2 from the clean copy scratch/v17/clean5, start 08:03:32 UTC.

**08:07–08:18 UTC (12-24).** Rerun of checks BB and BB2 from the clean copy scratch/v17/clean5 (script sha256 3b0cfb43…): 20 runs, all exit 0, 08:03:31–08:12:52 UTC. The reviewer showed that 16 angular modes are not enough for a = ±5/2 at u=4000 (1.00021 with 16, 1.00014 with 20 modes), so I changed one line (number of modes for |a|=5/2: 20 instead of 16; final script sha256 1e9718e1…) and ran the two modes that use it again (scratch/v17/clean6, 08:09:42–08:15:11 UTC, exit 0): a=5/2: 1.000149 (20 modes), 1.000154 (24 modes); a=-5/2: 1.000443, 1.000442. Changes with four more modes for |a|=1: at most 4.4e-6; |a|=3/2: 1.2e-7.
Mode `identity`: with 24 modes the generators of scri return to their initial angles up to 6.7e-7 at u=1000 (7.5e-5 with 12 modes).
Boost test, E/predicted at u=4000: 1.00131, 1.00152, 1.00176, 0.99961 (a2,a3,z0 = 1,1,2; .5,.5,2; -.7,.7,2; .7,.7,3/2).
Scripts of the reviewer added as code/referee/T (paths made relative; r3, r10, r16 run again with the final script: exit 0). Text repaired according to the 15 findings. Installed at 08:15 (102 pages, 187 runs in run_all.sh; backup scratch/installed_backup_0815). status.json refreshed 08:15:39.
Complete suite of the installed version (187 runs, JOBS=7) started from a fresh copy of solution/code (scratch/v17/clean7).
(Correction: the end time in the heading of the previous entry is 08:16, not 08:18.)

**08:17–08:20 UTC (12-24).** Text: remark after Corollary 12.14 written out (for 1<z0<5, resp. z0=5 and J>=1: near D_{b_0} at most one of the ten-parameter family D(v) of Lemma 8.3 is exceptional; proof with (12.48), Lipschitz dependence of the final boost on v; suggested by the reviewer in finding 15). The bound 7 for all data in D_N stays. Marked in sec. 16, item 8 as not reviewed.
(Correction: the previous entry was written at 08:17 UTC; the end time in its heading is wrong.)

**08:18–08:34 UTC (12-24).** Complete suite of the installed version from a fresh copy of solution/code (scratch/v17/clean7, JOBS=7): 187 runs, exit code 0, 0 failed, 08:15:53–08:33:28 UTC. Quick suite in the same copy: 28/28, 08:33:36–08:34:18 UTC. The 19 logs of check BB of this run are identical (apart from the times) to those from which the text had been filled.
Two sentences in sec. 0 and sec. 14 made more precise ("leading term of the data at large r"; "according to the theorem it can come only from the boost"); running time in README and run_all.sh set to 25 minutes on 5 cores (measured: 17.6 minutes with 7 processes).
Final installation 08:34 UTC (solution.md 547245 bytes, PDF 102 pages without overflow, README, code with the logs of the last run; backup of the previous state: scratch/installed_backup_0834). status.json refreshed 08:34:39 UTC.

**Result of the last working period (since the stop hook at 06:46 UTC).** (1) Adversarial review of the newest parts by an independent agent, with own derivation and own evolution: no error in a theorem; a wrong sign, an overstatement and gaps in the description of check BB repaired. (2) New approach to the part that had not been tested before: evolution with the full nonlinear vacuum equations. The leading tail is the predicted one, without free number, for z0 = 5/4 ... 4; no t^-3 term; t^-7 for localised data; and the tail that exists only because of the boost of the final rest frame has the amplitude demanded by Theorem B within 0.2%. (3) Corollary 12.14: near the Kerr data the exceptional set has codimension at least 10.
Open (unchanged): dependence on [H, Theorem 13.1] and [M, Prop. 7.1]; Theorem A on the conclusion of [H, Theorem 13.5], whose proof is only sketched there; hypothesis (H4') for Theorem O in the gauge of Theorem 13.5; no nonlinear evolution of a black hole of my own; no check by a human expert.

**08:35–08:46 UTC (12-24).** Short second review by a new AI agent (U; scratch/review17/report.md) of the three pieces written after the previous review: remark after Corollary 12.14, boost test in check BB, check BB2. No error; two small gaps in the remark (hypotheses (S_J), N; reason for the uniformity in D_0) and six smaller points (limit 1 only within about 1e-3; only first order in v tested by the evolution; meaning of the column "rapidity, difference"; rounding 1.0199 -> 1.0200). All repaired. The reviewer derived the generator equation and the formula for A again (explicit 4-vectors: agreement 1e-15), repeated the run a2=a3=1/2 (same output; 15 and 31 modes: v = 0.0061070, 0.0061048 against 0.0061050 with 23), and confirmed BB2 with the full linearised Riemann tensor of an exact l=3 solution. A shorter form of A suggested by them is included; I tested it numerically (differences <= 4e-32).
The scripts themselves were not changed after the complete suite of 08:15–08:33 UTC (only the comment on the running time in run_all.sh); referee/U added, own_A.py and l3_check.py run again from the staging folder (exit 0).
Final installation 08:46 UTC: solution.md, PDF (103 pages, no overflow), README, code; backup of the previous state scratch/installed_backup_0846. status.json refreshed 08:46:35 UTC. End of the work.

**08:47–08:58 UTC (12-24).** Last test after the second stop hook. Weakest tested step chosen: Theorem M's amplitude of the t^-7 tail read off at null infinity, C = -(256/5) lim D(u); so far tested only to second order and, in the nonlinear evolution, through the profile on the one cone u=20.
Attempt 1 FAILED: direct fit of the r^-7 coefficient D(u) at r>>u in the nonlinear evolution (scratch/v19/check_BB3_scri_amplitude.py; localised data a=1/2, -1/2, 1/4). Expected D = -0.169, 0.165, -0.0211; three fit ranges gave e.g. for a=1/2, u=5: -1.50, -8.38, -2.59 and for u=20: -135, 337, -233. Fits nearer to the cone (1.5u...20u) are unusable too: calibrated on the exact profile they return 0.82-0.99 instead of 1, on the evolution at u=20 between 1.4 and 20. Reason: ill-conditioned fit plus discretisation error of gamma_rr+2gamma_r/r at large r. So D(u) itself is NOT tested by the evolution.
Attempt 2 (scratch/v19/ratio.py, res.py; clean version solution/code/extra_BB_profile_late_cones.py, output logs/extra_BB_profile_late_cones.txt): ratio psi/(C u^-7 F(7,5;6;-2r/u)) on later cones, C = 8.72, -8.46, 1.09 estimated by hand from E u^7 at the centre (u=50, 70, 100: 8.2587 8.5149 8.6743; -8.4309 -8.4360 -8.4527; 1.0445 1.0678 1.0809). u=30, spacing 0.04, r/u=1...4: 0.972-0.993, 0.998-1.005, 0.980-0.993. u=60, r/u=1/4, 1/2, 1: within 1.4% of 1.
Suspicious point found and tested: at u=60, r>=2u the ratio drifts away from 1 (r=4u, spacing 0.05: 0.83, 1.31, 0.62; deviation of one sign, about proportional to a^2, which would contradict Theorem M if real). It is a discretisation effect: r=4u, a=-1/2: 1.306 (0.05), 1.149 (0.04), 1.091 (0.03); a=1/4: 0.615, 0.932, 1.138 (sign changes); time step 0.8 instead of 1.2: no change (1.310). At r=8u there is no convergence at u=60 (a=-1/2: 1.757, 1.805), so nothing is claimed there.
Text: four sentences added to the paragraph "Localised data" of check BB, including the failure of attempt 1. No theorem changed.

**08:57–08:59 UTC (12-24).** Final installation 08:57 UTC (solution.md 549844 bytes, PDF 103 pages, README, code; backup of the previous state scratch/installed_backup_0857). New script run again from a clean copy with two threads (a=-1/2, spacing 0.04, u=30): 0.9950 0.9972 0.9981 0.9989 1.0011 1.0048 1.0391, i.e. the logged values up to 1e-4 for r<=4u and 5e-4 at r=8u (rounding). No other script was changed since the complete suite of 08:15-08:33 UTC. status.json refreshed 08:57:44 UTC. End of the work.

**08:59–09:01 UTC (12-24).** After the third stop hook (9 minutes left): new approach to the coefficient D(u) at null infinity, which the attempt of 08:47 could not read. F(7,5;6;-2z) = (1+z/3)/(1+2z)^6 is rational (checked in the script), so with w = 1/(1+2r/u) the function w^-5 psi u^7 is a polynomial in w, C(1/6+5w/6), between null infinity (w=0) and the centre (w=1), and D = (15 y0 - 6 y1 + y2)/128. Script solution/code/extra_BB_scri_amplitude.py, output logs/extra_BB_scri_amplitude.txt.
Numbers for -(256/5) D(u)/C (Theorem M: limit 1), six fits each: u=20, spacing 0.035: a=1/2: 0.985-1.044; a=-1/2: 0.901-0.984; a=1/4: 0.966-1.040. u=20, spacing 0.05: 0.971-1.154; 0.752-1.763; 0.888-1.663. u=30, spacing 0.05: 1.10-1.47; 0.10-0.88; 1.19-2.14 (discretisation error; with 0.035 for a=-1/2, 1/4: 0.59-0.92; 0.98-1.12). u=10, 15: useless (field near the centre not yet the tail).
Conclusion: sign and factor of Theorem M's formula are confirmed by the nonlinear evolution at the level of 10% on one cone (u=20); the limit u->infinity is not tested in this way. Text of check BB changed accordingly (the sentence "not separately the limit of D" replaced). No theorem changed.

**09:01–09:02 UTC (12-24).** Final installation 09:00 UTC (backup of the previous state scratch/installed_backup_0900), PDF 103 pages. Added to the previous entry: a=1/2, spacing 0.035, u=30: 1.025-1.077. The new script was run again from a clean copy of the installed code (a=1/2, spacing 0.035, u=20; exit 0). status.json refreshed 09:00:41 UTC. End of the work.

**09:01–09:03 UTC (12-24).** After the fourth stop hook (6 minutes left): weakest point of the last addition is that the cone u=20 with spacing 0.035 had been chosen after seeing the scatter. New runs of extra_BB_scri_amplitude.py with the expectation fixed before ("all fits within about 10% of 1"):
u=20, spacing 0.028: a=1/2: 0.985-1.043; a=-1/2: 0.902-0.986; a=1/4: 0.967-1.040; changes against spacing 0.035 at most 0.0081: the reading at u=20 does not depend on the grid. Expectation fulfilled.
u=25, spacing 0.035: a=1/2: 1.014-1.047; a=1/4: 1.003-1.063; a=-1/2: 0.929 0.936 0.908 0.873 0.809 0.870: expectation NOT fulfilled for three of the six fits. (At u=30 the same data gave 0.59-0.92 with this spacing; whether a finer grid cures this was not tested.)
Conclusion unchanged but stated more carefully in the text: agreement within 10% at u=20 only; no test of the limit u->infinity. No theorem changed.
