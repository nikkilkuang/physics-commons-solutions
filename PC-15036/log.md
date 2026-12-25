> **Note added for this submission (not part of the agent's log).** This is the raw work log of the autonomous run (Claude Opus 5.6), unchanged. It records intermediate results and claims that were later dropped or corrected, for example the early graviton total 4597/225 (withdrawn at "12:07Z"), the first scalar and fermion coefficients without the second logarithm, and the reason given at 23:29 UTC for the failure of the dust test, which the 23:32 UTC entry corrects. What is claimed is in `proof.md`.
> Time stamps: the headings between "11:06Z" and "12:35Z" on 2026-12-23 were typed by hand and run ahead of the real clock; the agent says so in its entry "12:07Z" (the entry headed "12:35Z" was written at 11:59 UTC). Later headings were produced by `date -u`. The run's wall-clock window was 2026-12-23T09:03:56Z to 2026-12-24T09:05:32Z.
> Paths such as `/workspace/...` are inside the run's container; `solution/code` and `solution/data` of the run correspond to `verify/code/` and `verify/data/` of this package, which keep only the scripts and data behind the claimed results.

---

# Work log: PC-015036

## 2026-12-23T09:04:09Z start
- Read /workspace/task.md. Deadline 2026-12-24 09:03 UTC.
- Source 3 is linked in task.md at the host borowiecki.dev, which is not on the allowed network list
  (arXiv, INSPIRE, Semantic Scholar, ADS, doi.org/publishers, Wikipedia, DLMF, PyPI, GitHub). Not visiting it.
  Its id has the form of an arXiv id (2609.25875), so I will look for the paper on arXiv.

## 2026-12-23T09:14:35Z sources read, literature check
- Opened: arXiv:2604.08679 (review, TeX), arXiv:2609.25875v2 (Elkhidir et al., TeX), arXiv:2011.03337 (Kim-Shim, = PRD 104 046022; the publisher page returned 403, arXiv TeX read instead).
- 2609.25875: running of scalar (l=1 static: -1/(40 pi) lpl^2/rh^2) and photon (39/(40 pi), E and B) Love numbers at 1PM one quantum loop.
  Gravity: only the power counting lambda ~ M rh^2 lpl^2 (3PM, one quantum loop + two classical loops). Coefficient NOT computed. This is the open part.
- 2011.03337: finite estimate C_E = hbar (GM)^3/(135 pi) from a sum rule with the Hawking spectrum (assumption based, no running).
- arXiv/INSPIRE searches (2026-12-23): newer "quantum Love" papers 2610.17259, 2610.03708, 2612.32850 treat near-extremal charged BHs (Schwarzian);
  2602.00349 charged BHs/EFT operators; 2608.17946 classical 5PM Compton. None computes the Schwarzschild spin-2 quantum running.
- Two arXiv API queries returned HTTP 429 (rate limit); to be repeated later.

## 2026-12-23T09:27:14Z method and first modules
- Plan: S_eff/T = -E_vac, E_vac = (1/2pi) int_0^inf dxi Tr log D_xi. The universal log is the 1/xi term F(xi) = C (GM)^3 E_ijE_ij/xi of Tr log D_xi
  => lambda_E(mu) runs with beta = (2C/pi) hbar (GM)^3 = C hbar rh^3/(4 pi).
- Temporal gauge h_0mu=0 for the fluctuations, background ds^2=-e^{2U}dt^2+e^{-2U/(d-2)} g_ij dx dx: g flat at O(M) and at O(E); no ghosts, no recoil in dim reg.
- code/integrals.py: 3-loop vacuum integrals (3 massive + 3 massless lines) reduced to T^3 and K3 (Gamma functions). 9000 random IBP identities exact at d=289/97; absolute normalisation checked.
- code/background.py (FORM + sympy): D-dim background H20,H11,H02,H22,U21,U12 solved with a free gauge parameter e.

## 2026-12-23T09:43:17Z loop code: bugs found and fixed
- vertices.py (V_nm for s=0,1,2 in temporal gauge), loops.py (all cyclic words at order m^3E^2 -> integrals).
- Bug 1: XX derivative operators ordered to the right of the functions (vertices V11,V21,.. came out 0). Fixed.
- Bug 2: FORM breaks long integers with a backslash; parser corrected.
- Bug 3: implicit (q^2)^sigma of O(m^2) vertices was not Taylor-shifted when a tide insertion preceded it on the same line -> gauge dependence. Fixed.
- After the fixes: order m^2E^2 and m^3 are gauge independent (background gauge parameters e, g20) for s=0,1,2 (m^3) and s=0 (m^2E^2);
  order m^3E^2 gauge independent for s=0 and s=1 to 20 digits (e=0,1,-3/2), 1/eps poles cancel.
  eps=1/1000: F32(s=0)=0.16639810479069862662, F32(s=1)=-0.070153992833641022529.

## 2026-12-23T09:49:06Z near-zone coefficients (dim reg)
- Bug 4: V22 for gravitons needs cubic order in the metric fluctuation (c sqrt(g')g'^{ij} dU dU with one H and two chi); expansions of sqrt(g), g^-1 extended to 3rd order.
  Before the fix the graviton had a gauge-dependent 1/eps pole; after it F32(s=2, eps=1e-6) = 24.2000494649495143863 for e=0 AND e=1.
- C_near(dim reg, eps->0): s=0: 1/6 ; s=1: -1/15 ; s=2: 24.2 = 121/5 (to be confirmed with -eps).
- Next: evanescent Gauss-Bonnet contribution X_s = (1/4) alpha_s chat, alpha = 1/180, -13/180, 212/180.

## 2026-12-23T09:51:55Z graviton near-zone coefficient confirmed
- driver.py 2 -1/1000000 -3/2: F32(s=2) = 24.1999505357920781 ; mean with eps=+1e-6 (24.2000494649495144) = 24.20000000037 -> C_near,2 = 121/5. Three gauges, both signs of eps.
- gb.py part A: <C[H11]^2> = 4 E^2 R^2 m^2 (d-3)(d-1)(d+1)/(d+2), independent of gauge parameter e; contribution to chat = -64/5.
- gb_partB.py: first run failed (FORM: undeclared k1..k4, h22). Fixing.

## 2026-12-23T10:00:19Z evanescent GB coefficient; Newton-potential check of the formalism
- gb_partB.py (d=3, e=0,1,-3/2): < N sqrt(g) R_ij R^ij > at order m^3E^2 = 0 in all three gauges, as required (total derivative with scale-free flux). So chat = -64/5 (part A only).
  => X_s = alpha_s chat/4: s=2: -848/225, s=1: +52/225, s=0: -4/225.
  => candidate totals C_tot = 121/5-848/225 = 4597/225 (s=2), 37/225 (s=1), 67/450 (s=0). NOT yet independently validated.
- The "trace check" printed by gb_partB.py at order m^3E^2 is incomplete by construction (needs U32, H of order 4); to be replaced by lower orders.
- checks/newton_potential.py, newton_graviton_momentum.py: one-loop Newton potential of two static masses from the single V10-V10 bubble in temporal gauge:
  E = -(kappa/pi) hbar G^2 m1 m2/R^3 with kappa = 1/20 (scalar), 4/15 (photon), 41/10 (graviton): all equal to the literature values. First position-space attempt for the graviton gave an IR divergence (oo); momentum space + analytic continuation in xi gives 41/10.

## 2026-12-23T10:04:32Z independent checks of the Gauss-Bonnet (outer-region) logic
- checks/a2_explicit.py (explicit components, sympy): on shell (e=0,1) <N sqrt g Riem^2>=<Ric^2>=<R^2>=0 at order m^3E^2: PASS (also checks background_solution.txt at d=3).
  Off shell b->b+delta: Riem^2=-(64/15)delta^2, Ric^2=-(4/5)delta^2, R^2=(16/15)delta^2.
- checks/offshell_pole.py: 1/eps pole of the 3-loop F(xi) for off-shell backgrounds vs heat-kernel prediction A/8:
  s=0: b+1/3: -6.17283456e-5 vs -1/16200=-6.17283951e-5 ; h20+1/3,u12+1/5: -0.02666666509 vs -2/75
  s=1: b+1/3: -0.00320987700 vs -13/4050=-0.00320987654 ; h20,u12: -0.05333332903 vs -4/75. All PASS (eps=1e-9).
  => sign and normalisation of the outer-region (a_2) contribution confirmed for s=0,1.
- Next: reproduce the published 1PM numbers -1/(40 pi) (scalar) and 39/(40 pi) (photon) with the same formalism.

## 2026-12-23T10:09:57Z 1PM check against arXiv:2609.25875
- checks/onepm_scalar.py: graviton-scalar loops in temporal gauge, order mu E^2: contributions 28/5+1/30-31/10-31/10+1/3+1/3 = 1/10 -> |beta| = 1/(40 pi) lpl^2/rh^2: magnitude agrees with the published value.
- Sign: my loop amplitude is -(1/160) p_i.p_f (kappa^4 M/16pi^2) log(Lambda^2/Q^2), identical (sign and size) to the UV pole printed in 2609.25875 (Eq. iM^UV).
  From that pole d lambda_eff/dlog Q = -2R = +1/(40 pi); the paper quotes -1/(40 pi). In the paper the residue is held fixed in lambda_bare = mu^(2eps)(lambda+delta), but it contains kappa^2, which scales as mu^(-2eps) in D dims.
  checks/rg_sign.py shows the algebra. So: amplitude agrees, sign of the quoted beta does not follow from the quoted pole. To be stated carefully in the write-up. Same remark would apply to the photon (39/(40 pi)).
- Next: independent recomputation of the graviton coefficient 121/5 in covariant (de Donder) gauge with ghosts, source terms and worldline recoil.

## 2026-12-23T10:19:02Z INDEPENDENT CONFIRMATION of C_near,2 = 121/5 in de Donder gauge
- cov_vertices.py / cov_loops.py: all D-dim components of h, flat de Donder gauge fixing, FP ghosts, source term h00^2 and worldline recoil J(1+E)^-1 J. Shares only the scalar-integral reduction (integrals.py) and the momentum routing with the temporal-gauge code.
- order (3,0), eps=1/1000: hh 23147.493624254625, gh -12484.305577811318, sum 10663.18804644330705 = temporal gauge value.
- order (2,2), eps=1e-6: first run gauge dependent with a pole (bug: degree-1 x-insertions, E.x from dU, were dropped in the contraction loop; fixed).
  After the fix: 10.42224875708172619670128486 for e=0 and e=1 = temporal gauge value.
- order (3,2), eps=1e-6, e=0: hh -2930260.6463625520, gh +2930284.8464120170, sum 24.2000494649495143863293032941 = temporal gauge value to 30 digits.
- Next: magnetic tide. Expectation to test: the helicity-flip combination C_E - C_B should be proportional to N_bosons - N_fermions (as the log of the two-loop R^3 / all-plus amplitude), i.e. ratio 1:2:2 for s=0,1,2, only after the evanescent Gauss-Bonnet piece is included.

## 2026-12-23T10:29:55Z magnetic tide: background, vertices, near-zone coefficients
- mag_background.py: D-dim stationary solution om=G(r)om0, U^(n,2), gamma^(n,2), n<=2; all redundant equations satisfied; at d=3 G=1+3m/rho+(15/4)m^2/rho^2 = (r_s/rho)^3 (exact static solution). Three-parameter radial gauge family (aa,bb,kk).
- mag_vertices.py, mag_driver.py (temporal gauge). Regression of the electric numbers after patching loops.py: unchanged.
- order m^2B^2: gauge independent, -> 0 for s=0,1,2. Order m^3B^2 (eps=1e-6): s=0: 0.02222208543 (two gauges identical; -> 1/45), s=1: -2.94e-7 (-> 0), s=2: -1.06665727 (-> -16/15, one gauge so far).
- gb_mag.py: for Ricci-flat stationary metrics Riem^2 = d_i J^i + [W^2-4(d-3)/(d-2) calE^2] exactly => chat_B = -4<sqrt(-g)calE^2> = +64/5 = -chat_E.
  => C_tot,B = 1/45+4/225 = 1/25 (s=0); -52/225 (s=1); -16/15+848/225 = 608/225 (s=2).
- FAILED EXPECTATION: C_E-C_B is NOT in the ratio 1:2:2 for s=0,1,2 (values 49/450, 178/450, 7978/450). The argument was wrong: a real mass M is the sum of self-dual and anti-self-dual sources,
  so the flip amplitude also contains sectors that are not all-plus and have ordinary D=4 cuts. The test would need a self-dual (NUT) background; it is not a test of the present numbers. Dropped as a check.
- Next: de Donder recomputation of the magnetic graviton coefficient.

## 2026-12-23T10:32:52Z magnetic de Donder check, order m^2B^2
- mag_cov.py first version: sum gauge independent (radial family) but with a pole (-266675.68 at eps=1e-6). Cause: frame derivative A_KM contained c U_K om_M; re-derivation: d(VS)(VS)^-1 = s U_K + i e^{cU} u x d_K om, the U om terms cancel. Fixed.
- After the fix: hh 16.600913356949581345, gh -16.600911810279427191, sum 1.5466701541540579383370148047e-6 = temporal gauge value (29 digits).
- order m^3B^2 de Donder run started in background (/workspace/scratch/magcov_a.log).

## 2026-12-23T10:47Z magnetic graviton coefficient confirmed at the other sign of eps; Ricci-flat checks; literature GB input
- mag_driver.py 2 -1/1000000 1/3,1/5,-1/2: F = -1.06667606143601570490239758579. Average with eps=+1e-6 (gauge 0,0,0; -1.06665727193460877930837779457) = -1.06666666668531 = -16/15 + O(eps^2): other radial gauge and other sign of eps agree. PASS
- checks/ricci_flat.py: the D-dimensional backgrounds (E: e=0,1; B: two gauges) are Ricci flat through the needed order, "violations: none" for all four. PASS
- Gauss-Bonnet coefficient of the graviton loop read in arXiv:1507.06118 Eq. (GaussBonnetDivergence): (1/(4 pi)^2)(1/eps)(53/90 + n_s/360 + ...), ratio graviton:scalar = 212:1. PASS (literature input confirmed)
- checks/d4_modesum.py written: strict D=4 mode sum for the scalar loop with a smooth cutoff of the magnetic tide. First run (Rc=6,lmax=80) gives nonsense at m^2,m^3 (-1.4e7,-1.4e8): panels too wide for r^(2l) (left-end error e^29*1e-5). To be fixed with finer panels.

## 2026-12-23T10:53Z magnetic de Donder m^3B^2 finished; D=4 mode sum debugging
- mag_cov.py 1/1000000 0,0,0 32: hh -555972.3108824015, gh +555971.24422512956542, sum F = -1.06665727193460877930837779457 = temporal gauge value to 30 digits (903 s). => C_near,B(s=2) = -16/15 confirmed in two unrelated gauges. PASS
- d4_modesum.py: fixed (narrower panels, better tail fit). With chi=exp(-(r/Rc)^8) the 1/Rc^2 series converges slowly (m^0: 0.0299..0.0345 -> c2off 0.03508; m^3: scattered 0.03-0.10). Gaussian cutoff has a factorially better series; rerun with chi=exp(-(r/Rc)^2). Old data moved to scratch/old_d4.

## 2026-12-23T11:06Z STRICT D=4 CHECK DISAGREES WITH THE EXPECTED GAUSS-BONNET PIECE (scalar loop, magnetic tide)
- d4_modesum.py + d4_fit.py (Gaussian tide cutoff, 21 radii Rc=2.5..9, exact Rc^(7-k),Rc^(5-k) terms from c_0,c_1): m^0: 0.0034270308 vs c_2 prediction 0.00342703084; m^1: -0.0029629 vs -0.00296296; m^2: 0.00162..0.00164 vs 0.0016428. So heat-kernel terms are verified to 1e-9.
- m^3B^2 coefficient of Rc^0: 0.000 +- 0.002 .  checks/swave_evanescent.py: the scalar s-wave operator (1/eps pole) times O(eps) coincident tide Green function gives a finite dim-reg-only piece = 0.02222222 = 1/45 for B, to be subtracted from C_near(s=0): 1/45-1/45 = 0.
  Expected strict D=4 value 0 + X_0 = 4/225 = 0.0178 -- NOT seen; the data say 0. So either chat_B or the flux argument is wrong (possible culprit: J^i was derived on shell; the flux of the off-shell Chern form K^i can differ by an identically conserved current).
- Next: compute int sqrt(-g) E_4 for a compactly supported tide explicitly in D=4 (axisymmetric metric), for B and for E.

## 2026-12-23T11:20Z ERROR FOUND in chat_B (by the strict D=4 check)
- The conserved current gives sqrt(-g) P^t_t (mixed component), not sqrt(-g) P_00 in the orthonormal frame: P^t_t = P^0_0 - N om_i P^i_0. In D=4 P^i_0=0 (Riem.Riem ~ g/4), but for d!=3 P_i0 = -2(d-3)/(d-2) calE_jk R_0jik, i.e. O(d-3), same order as the term kept.
- Hand evaluation at d=3: extra term = 64 s/5 with s the sign in R_0jkl = s[(N/2) D_j f_kl + ...]; for s=-1 chat_B = 64/5-64/5 = 0. Then C_tot,B = C_near,B: s=0: 1/45 (dim reg; strict D=4: 0, as measured), s=1: 0, s=2: -16/15. Sign s to be verified with explicit components.
- Electric case has om=0, so chat_E=-64/5 is not affected by this mistake, but it must now be tested by the same strict D=4 mode sum. Doing that next (Regge-Wheeler gauge tide with smooth cutoff).

## 2026-12-23T11:24Z strict D=4 electric mode sum: first results
- d4_el_background.py: RW-gauge tide on shell (first-order Ricci = 0), second order monopole A2,B2 found (gauge C2=0).
- d4_modesum_el.py (scalar loop, E tide, chi=exp(-r^2/Rc^2)), 11 radii 2.5..8. Heat-kernel terms reproduced: m^0 -0.01542168 vs -0.01542164; m^1 -0.0261 vs -0.02611; m^2 0.033 vs 0.03399.
- swave_evanescent.py: s-wave evanescent piece is 1/45 also for E.
- m^3 coefficient of Rc^0 (c2off=83/1800 subtracted): 0.1127..0.137 depending on fit; expectation 19/150=0.12667 with the Gauss-Bonnet piece, 13/90=0.14444 without. Need higher precision to discriminate.

## 2026-12-23T11:32Z strict D=4: magnetic result decisive, electric needs a better cutoff
- mag_scalar, 17 radii 2..8 (log scale of s-wave term now fixed at r=1/xi): m^3 coefficient = 0.0000 +- 0.0005 (fits with rms/noise<1: 0.00016, -0.0003, 0.00023, 0.00001, -0.0006, -0.0004). Prediction with chat_B=0: 0. The old chat_B=64/5 (0.01778) is excluded.
- el_scalar, 21 radii: 0.118..0.139 for acceptable fits: favours 0.12667 but does not exclude 0.14444. Change the cutoff to chi=(1+x+x^2/2)exp(-x), x=r^2/Rc^2 (first deviation from 1 at r^6), which removes the log terms at Rc^-2 and Rc^-4.

## 2026-12-23T11:40Z electric strict D=4 check: long double precision is not enough
- cutoff N=3 (chi=1-O(r^6)), 20 radii 1.5..8: acceptable fits 0.100..0.108 (rms/noise 1.5-3) and 0.13-0.15 with more terms; N=1: 0.118..0.139. Spread too large to separate 0.1267 from 0.1444. Rounding noise of the long double sums (1e-19*S, S~1e6) is amplified by tail extrapolation and by the fit.
- Plan: rewrite the kernel in C with double-double arithmetic (compiled with the ziglang PyPI package), scaled radial functions, n=24 Gauss nodes.

## 2026-12-23T11:46Z double-double strict D=4 electric data
- d4dd.c/d4dd.py: double-double kernel, n=24 Gauss nodes, agrees with the long double code; F(Rc) accurate to ~1e-14 relative 1e-19. Radii 2.6..8.
- d4dd_fit.py E1: m^3 coefficient of Rc^0 (c2off subtracted) converges slowly: 0.106..0.1115 with 12-15 terms. This is NEITHER 0.12667 NOR 0.14444. Something in the electric prediction is still wrong (chat_E, s-wave piece, c2off or C_near,0). Larger radii running (9..14).

## 2026-12-23T12:00Z STRICT D=4 ELECTRIC RESULT: 1/9
- d4dd_fit.py E1 with 21 radii 2.6..14: coefficient = 0.11111(2) -> 1/9 (converged sequences 0.111118, 0.111101, 0.111113, ...). My prediction 19/150=0.12667 (and 13/90 without Gauss-Bonnet piece) is excluded. C_near-1/45-1/9 = 1/30.
- weyl_check.py: <C^2> average formula verified by explicit components at d=4 (value 10, e=0,1).
- So one ingredient of the electric prediction is wrong; candidates: flux of the off-shell Chern form, C_near(s=0)=1/6, further evanescent pieces. Next: explicit int sqrt(-g)E_4 for the cut-off tide in D=4.

## 2026-12-23T12:15Z KEY CONCEPTUAL CORRECTION: covariance of the outer region at fixed Killing frequency
- sign_s.py: s=-1 confirmed by explicit components, P^t_t formula confirmed => chat_B(GB)=0 (derivation (i)).
- gb_flux_el.py: explicit total int sqrt(-g)E_4 at M^3E^2 = -32/3 for the cut-off tide = -(flux of J): flux argument confirmed. chi=1 densities vanish at M^3.
- The failing assumption: that the O(d-3) part of the outer c_2 at FIXED xi is that of the covariant int sqrt(-g) a_2. For d != 3 int c_2 (fixed Killing frequency = optical metric) differs from int sqrt(-g)a_2 by (d-3) x (Weyl-anomaly functional with sigma=-log N). 
  For the minimal scalar on a static vacuum background: chat_opt = chat_GB - <sqrt(-g) U Riem^2> - 2 <sqrt(-g)(grad U)^4> (derived; N=e^U).  Must give -24 for E to match the measured 1/9.
- The same anomaly functional also enters the covariant (physical) result: a cutoff on the Killing frequency is not covariant. Physical log coefficient = C_near - (3/2) k chat_opt + k chat_GB (k=-alpha/2), = C_strict + k(chat_GB - chat_opt), instead of C_near - k chat/2. ALL C_tot VALUES QUOTED SO FAR ARE THEREFORE WRONG and are withdrawn until chat_opt is known for s=1,2.

## 2026-12-23T12:35Z the correction works for the scalar: predicted 1/9, measured 0.11111(2)
- anomaly_el.py: rho^2<sqrt(-g)U Riem^2> = 224/(15 rho), rho^2<sqrt(-g)(grad U)^4> = -28/(15 rho) at M^3E^2 => chat_opt(scalar,E) = -64/5-224/15+56/15 = -24, strict D=4 value 13/90-24/720 = 1/9 EXACTLY the measured number (the log^2 term printed is an artefact of sympy series(); to be recomputed with diff).
- General spin (Laplace-type operator on a bundle, A = connection along the Killing vector, all optical): derived evanescent shift of the fixed-xi coefficient b_2:
   Delta b_2 = (d-3) { -U a_2 - (n_s/90)(grad U)^4  +  tr(A^2 E) - (1/6) tr(D_iA)^2 + (1/3) tr A^4 } on shell. (trA^4 and trA^2E coefficients checked against the exact constant-A formula.)
- Physical (covariant) coefficient: C_phys = C_near + (3/4) alpha chat_opt - (1/2) alpha chat_GB ; coefficient of 1/xi in F(xi): C_strict = C_near + (1/4) alpha chat_opt.
- To do: traces for s=1,2; independent check for the photon; magnetic case with rotation.

## 2026-12-23T12:07Z note on time stamps, status corrected
- The headings between "11:06Z" and "12:35Z" were typed by hand and run ahead of the real clock (the entry "12:35Z" was written at 11:59 UTC). From here on headings are produced by `date -u`.
- bundle_traces.py: vector tr A^4 = 2 a^4, tr A^2 = -2 a^2; symmetric tensor tr A^4 = 36 a^4, tr A^2 = -12 a^2, tr(A^2 E) = -12 a_i a_j calE_ij, tr E^2 = 24 calE^2, tr Omega^2 = -6 Riem^2; alpha_2 = 53/45, alpha_1 = -13/180 reproduced. 
- status.json corrected: 4597/225 withdrawn.

## 2026-12-23T12:18Z outer-region formula for the photon confirmed by a second continuation; duality check
- photon_continuation.py: near-zone photon coefficient for four continuations of the D=4 operator (weights xi^2 e^{P1 U}, e^{P2 U}F^2/2): Maxwell in D dims (M), Maxwell on the optical metric (O), and (a,b)=(1,0),(0,1). eps=+-1e-6 averages: all -0.0666667 = -1/15 (at finite eps they differ: M -0.07015, O -0.07108 at eps=1e-3, so the runs are really different).
- Outer coefficient by hand: M (with Killing-connection terms) alpha*chat = 4/5; O (Hodge Laplacians on the d-dim optical metric, no connection) -u/10-(11/15)g4+208/225 = 4/5. Agreement => connection terms (1/3)trA^4 - n/90 confirmed for s=1.
- Identity u = -8 g4 (from sqrt(-g)calE^2 = total derivative), hence alpha_s(chat_opt-chat_GB) = kappa_s g4 with kappa = 1/30, 1/15, 121/15 (s=0,1,2).
- Duality check 2-form = scalar: extra alpha=1/2 gives -u/2, tr(A^2Q) on 2-forms gives -4 g4, sum = 0. Confirms the tr(A^2 Q) coefficient.
- D=4 conformal anomaly action for Maxwell with heat-kernel box R coefficient -1/10: (8c-6a-3e) g4 = g4/15, same kappa_1.

## 2026-12-23T12:27Z stationary engine: electric outer region confirmed independently, magnetic outer region obtained
- a_6 coefficient read in hep-th/0306138 (Vassilevich), eq. (a6nobou); curvature sign there is opposite to mine for R_ijkl (Ricci sign equal).
- checks/stationary_engine.py (exact rational 4D/3D component engine; metric to O(M^3), O(tide^2); bundles by explicit 4x4 and 10x10 matrices).
  E: u=224/15, g4=-28/15; T+X = -14/225 (s=0), -28/225 (s=1), -3388/225 (s=2) = outer_region.py. Sum rule b0+b1/2+3b2/4 = 0 at M^3 for all fields.
  B: T+X = 0 (s=0), 0 (s=1), -32/15 (s=2); sum rule 0 for all. s=0 agrees with the strict D=4 measurement 0.0000(5).
- => magnetic coefficients (with chat_GB,B=0): fixed Killing frequency C_B = 0, 0, -8/5; covariant C_B = 0, 0, -8/3 (s=0,1,2).

## 2026-12-23T12:28Z duality and conformal checks of the outer region pass for E and B; result for both channels
- stationary_engine.py now also has: 2-form bundle (T+X = -14/225 (E), 0 (B) = scalar values, although T and X separately are -1694/225, 112/15 and 32/15, -32/15);
  photon via Maxwell on the optical 4-metric (T^O=-28/225,X^O=0 for E; 16/15,-16/15 for B) = D-dim Maxwell result; chat_GB,B = 0 from -4e^2+8N a.e.R (e2 alone would give -64/5).
- RESULT: C_E = 2056/225 (graviton), 2/25 (scalar), 16/225 (photon);  C_B = -8/3 (graviton), 0 (scalar), 0 (photon).
- Next test (end to end): near-zone loop of a 2-form (dual to a scalar only in D=4). Prediction: C_near(2-form)-DeltaC = 13/90+8/5 = 157/90 (E), 0 (B).

## 2026-12-23T12:33Z end-to-end duality test passed; SIGN CORRECTION for the magnetic graviton number
- 2-form near-zone loop (new spin label 3 in loops.py/vertices.py/mag_vertices.py): E: 5.76668989576/5.76664343729 at eps=+-1e-6 -> 173/30 (two gauges identical to 28 digits); B: -1.977774 -> -89/45 (two gauges identical).
- checks/operator_piece.py: worldline-operator finite pieces DeltaC: scalar 1/45 (E), 1/45 (B); 2-form 4.02222222 = 181/45 (E), -1.97777778 = -89/45 (B).
  => C_near-DeltaC (2-form) = 157/90 (E), 0 (B): EXACTLY the predictions 13/90+8/5 and 0. Hence C_E(2-form)=C_E(scalar)=2/25, C_B=0. Full chain (near zone + operator + Gauss-Bonnet + anomaly) confirmed.
- SIGN: stationary_engine.py normalises to the Euclidean invariant T^2=Riem^2/8, and T^2=-B^2 for a Lorentzian magnetic tide (e.g. <calE^2>: engine +16/5 per T^2, gb_mag.py -16/5 per B^2; (grad U)^4: +8/15 per T^2, hand: -8/15 per B^2).
  So per B^2 the graviton value is T+X = +32/15 (not -32/15). Corrected magnetic coefficients: fixed Killing frequency -16/15+8/15 = -8/15, covariant C_B = -16/15+(3/4)(32/15) = +8/15. (-8/5, -8/3 of the two previous entries are WRONG.) Scalar and photon stay 0.
- To do: independent test of the relative sign (off-shell pole of the magnetic loop vs heat kernel).

## 2026-12-23T12:35Z sign of the magnetic channel confirmed by off-shell poles
- checks/offshell_pole_mag.py (eps=1e-7): shift g1+1/3: loop pole 0.00164610 (s=0), 0.01975310 (s=1) vs heat kernel 2/1215=0.00164609, 8/405=0.01975309; shift (g1,h20,u12,h12): -0.02088455, -0.01216882 vs -203/9720=-0.02088477, -23/1890=-0.01216931. PASS.
  (A shift of the pure tide u02 fails as expected: it excites the pole of the s-wave worldline operator; excluded.)
- FINAL TABLE  (C_near-DeltaC ; fixed Killing frequency ; covariant = physical):
   E: s=0 13/90 ; 1/9 ; 2/25     s=1 -1/15 ; 2/15 ; 16/225    s=2 121/5 ; 50/3 ; 2056/225
   B: s=0 0 ; 0 ; 0              s=1 0 ; 0 ; 0                s=2 -16/15 ; -8/15 ; 8/15

## 2026-12-23T12:49Z solution.md drafted, near-zone data regenerated, assembly script
- Regenerated F32_s{0,1,2}, magF32_s2/s3 at eps=+-1e-6 (two gauges each); code/assemble.py rebuilds the full table from the JSON data + engine: C_E = 2/25, 2/25 (2-form), 16/225, 2056/225; C_B = 0, 0, 0, 8/15.
- arXiv API searches repeated (Love numbers + beta function / vacuum polarization + tidal / graviton loop / quantum corrections / one-loop quantum gravity): nothing on the massless-loop running for Schwarzschild spin 2. Related: 2501.18684, 2602.00349, 2601.20962, 2608.05061 (EFT operators, charged BHs, cubic gravity).
- Weakest step identified: C = C_Killing + A/2 (two analytic derivations, no numerical test). Plan: brute-force Pauli-Villars test. For F_m = Tr log(-Box-Q+mu^2) the local density at order M^3T^2 has a 1/r^3 term L(y)/kappa, y=xi^2/kappa^2, kappa^2=xi^2+mu^2;
  covariant regularisation requires  int_0^inf dxi L/kappa = -A/2 : 7/225, 14/225, 1694/225 (E, s=0,1,2) and 0, 0, -16/15 (B).

## 2026-12-23T12:56Z Pauli-Villars brute-force test of C = C^Killing + A/2: PASS in all six cases
New: `checks/pv_local.c` (local density of Tr log of a matrix-valued second-order operator from Taylor-expanded symbols, momentum space) and `checks/pv_local.py E|B s [nworkers] [n_radial]`.
Input: only the exact D=4 vacuum metric to O(M^3), O(tide^2) and the operators -Box (scalar, covector), -Box-2Riem (sym. tensor). No heat-kernel coefficient, anomaly or optical metric.
int_0^inf dxi L(y)/kappa   computed / required -A/2 (per Euclidean T^2):
- E: s=0 0.0311111111 / 7/225 (diff 1e-13); s=1 0.0622222222 / 14/225 (1e-12); s=2 7.5288888889 / 1694/225 (3e-13)
- B: s=0 0 / 0 (1e-14); s=1 0 / 0 (2e-13); s=2 1.0666666667 / 16/15 (2e-14)
- L(1)=0 in all cases (<4e-13); Ricci=0 checks of the background 1e-14.
Run times 2-40 s (6 workers). First attempt, nothing tuned. The step from the Killing-frequency coefficient to the covariant one is therefore verified for the graviton.

## 2026-12-23T13:02Z Fixed-xi outer coefficient evaluated directly in d dimensions, graviton included: PASS
New `checks/outer_ddim.py` (2 s): b(d)=b0+(2-d/2)b1+(2-d/2)(3-d/2)b2 with all traces over D-dimensional bundles (sym. tensors - 2 vectors), static identities valid in any d, total derivatives dropped.
Coefficient of (d-3): scalar -2/15, photon 4/5, graviton -452/15 ; prediction alpha*chat+A from the D=4 anomaly/cut-off argument: -2/15, 4/5, -452/15. All equal; b_v(3)=0 in each case.
=> for the electric tide every term of the master formula is now checked for the graviton: C_near (two gauges), (alpha chat + A)/4 (two regularisations), A/2 (Pauli-Villars). For the magnetic tide A (Pauli-Villars) and chat=0 are checked; the d-dimensional direct evaluation is not done.

## 2026-12-23T13:23Z Extension: massless Weyl fermion in the loop; latent rounding bug found and removed
New `spinor.py` (first-order Dirac form, FORM traces), `checks/operator_piece_spinor.py`, `checks/spinor_continuation.py`; spinor bundle added to `checks/pv_local.py`, `stationary_engine.py`, `outer_ddim.py`.
- First run was wrong (1/eps pole, gauge dependent): FORM `tracen` leaves terms without gamma matrix untraced (tr 1 = 4 missing). Fixed with gi_(1).
- Results: C_near = 31/120 (E), -1/144 (B); DC = 11/360 (E), 7/720 (B); alpha = 7/720; A = -49/450 (E), +1/30 (B, per B^2).
  => C^Killing = 61/360 (E), -1/120 (B);  C = 23/200 (E), 1/120 (B).
- Checks: two gauges each; Newton potential kappa=1/15 by hand; PV integral E: 0.0544444444 = 49/900 (predicted before the run), B: 0.0166666667; exact engine -49/450, -1/30 (Euclid); d-dim outer coefficient -7/30 = alpha*chat+A;
  D=4 anomaly numbers (c=1/40,a=11/720,box R 1/60): (8c-6a-3e)g4 = 7 g4/120 = -49/450 ok; three continuations of the optical metric: C_near = 0.258333, 0.275, 0.358333 all give C_near-DC+Z/4 = 0.1694444 = 61/360.
- Observation: for the magnetic tide C_near-DC = -A/2 for all five fields (scalar 0, 2-form 0, photon 0, Weyl -1/60, graviton -16/15), i.e. C_B = A_B/4 = -C_B^Killing. Not derived.
- BUG found by the fermion gauge check at (aa,bb,kk)=(1,2,3), eps=1e-6: `mag_vertices.params`/`vertices.params` used sympy nsimplify, which rounds exact rationals within ~1e-7 of a simpler number (h12=6-1.8e-7 -> 6).
  Replaced by exact conversion with an assertion. All loop data deleted and regenerated (reproduce.sh loops); electric values identical to 30 digits, magnetic rerun in progress. Earlier numbers were protected by the gauge/formalism agreement.

## 2026-12-23T13:31Z Self-review items closed
- `checks/partial_waves.py` (new): f_++, f_+-, delta_2 = (2/5)G w^5 lambda, unitarity with Burke-Thorne reaction, cross-section, conversion factors, E_ijE_ij = 6G^2M'^2/r^6: all verified symbolically.
- `checks/polarisability_log.py` (new): is the matter part of C body independent? Static EM polarisabilities ~ r_h^3 would add a log through <E_i^2>,<B_i^2> at order T^2. Computed: zero (<2e-12) for both tides => no extra log. Universality statement kept, now with evidence.
- Helicity pattern: A_E = (g4/30)(1-10s^2+10s^4), A_B = (4/45)s^2(s^2-1) per helicity state; s=0,1/2,1 fix the quartic and predict the graviton values exactly.

## 2026-12-23T13:44Z Loop data regenerated; limits identified to 27+ digits
- reproduce.sh loops: all F32/magF32 data regenerated after removing nsimplify; identical to the previous files to 40 digits (except the two fermion runs that exposed the bug; now gauge independent).
- `assemble.py` (fermion added): table reproduced.
- `sharpen.py` (new): eps = +-1e-15, exact arithmetic. averages minus rationals: E s=0 -4e-31, 1/2 -1e-30, 1 1e-29, 2-form -1e-28, graviton 3.7e-28; B s=0 4e-31, 1/2 -2e-30, 1 -3e-30, 2-form 7e-30, graviton -1.9e-29.
- de Donder rerun, electric: hh -2930260.6463625520258, gh 2930284.8464120169754, sum 24.2000494649495143863293032941 (unchanged). Magnetic rerun in progress.

## 2026-12-23T13:55Z Remark on 2609.25875 re-verified; covariant rerun finished
- `reproduce.sh covariant`: electric 24.2000494649495143863293032941 (63 s), magnetic -1.06665727193460877930837779457 (919 s). Both identical to the earlier runs.
- Re-read 2609.25875, Eqs. (iM^UV), (TidalVertex), (BetaFunctions) and the statement that the loop measure carries mu^(2 eps). Their metric is mostly minus, so S_tid = -(M kappa^2 r_h^2/2) lamhat (d_i phi)^2.
  Renormalised amplitude: lamhat(mu) + a ln(mu^2/Q^2), a = -(1/160) kappa^2/(16 pi^2 r_h^2). mu-independence gives beta = -2a = +1/(40 pi) (lpl/rh)^2; the paper prints +2a.
  checks/rg_sign.py rewritten: four explicit steps with assertions, including the pole from my own loop result (C' = 1/10 <-> residue -1/160). Text in Sec. 10 made precise.

## 2026-12-23T14:02Z Full runs of `reproduce.sh checks` and `reproduce.sh pv`
- checks: every script finishes and agrees with solution.md (2 min 26 s). pv: all eight cases agree to < 1e-12 (2 min 21 s). Run times in README corrected (covariant 17 min).
- newton_potential.py printed "graviton kappa = oo": the x-space xi-integral of the temporal-gauge graviton bubble diverges at xi->0 term by term, the graviton case belongs to
  newton_graviton_momentum.py (41/10). Branch removed; expected values 1/20 and 4/15 now derived in the docstring from a_2 (kappa = 8c/3+2b) and asserted.
- pv_local.py printed "required nan" for the magnetic Weyl fermion (reference value was missing); set to A = -1/30 (Euclidean), difference < 1e-12.
- Added the graviton+photon numbers: C_E = 2072/225, dk2/dlnmu = 259/(75 pi) = 1.0992.

## 2026-12-23T14:11Z Outer term in d dimensions for the magnetic tide (gap closed)
- scratch/magouter/outer_ddim_mag.py: local density b(d) = b0+(2-d/2)b1+(2-d/2)(3-d/2)b2 from explicit D-dim tensors; hook tensor split into SO(d-1) sectors V,S,A,H (H is evanescent, dim ~ d-3),
  remaining directions through polynomials in their number n_t; orders in M, B by discrete Fourier transform. Total-derivative flux removed with the off-shell D=4 background tide*r^(-eta).
- d=3: M^0 values 2/45, 7/90, -26/45, 424/45 (as in the exact engine), M^3: 0 for all fields.
- omega = d bbar/dd - d bbar_off/d eta = -1e-8, -0.033333343, 1.1e-7, -2.133334574 ; expected alpha chat_B + A_B = 0, -1/30, 0, -32/15 (per Euclidean B^2). Agreement.
- Two independent reviews (physics; reproducibility and citations) are running.

## 2026-12-23T14:15Z Outer term in d dimensions, both tides, one code (checks/outer_ddim_num.py, checks/background_m3.py)
- E (gauge e=0.7, p3=0.4): omega = -0.133333339, -0.233333317, 0.799999964, -30.133331911 vs alpha chat+A = -2/15, -7/30, 4/5, -452/15. B: 0, -1/30, 0, -32/15 as before. 49 s with 4 processes.
- First version failed for E because the Fourier extraction assumed evenness in the tide amplitude (true for B only); fixed by using the full circle.
- Order M^3 E of gamma_ij solved with the FORM background code (background_m3.py), u30 = -1/12.
- Idea being tried: integrals in exactly d=3 with an analytic regulator r^(-1-eta) on one mass insertion -> strict D=4 value C^Killing directly for scalar, 2-form, Weyl fermion, photon.

## 2026-12-23T14:29Z — strict D=4 evaluation with an analytic regulator (closes a declared gap for s=0, 1/2, 1, 2-form)

* Idea: put everything (background coefficients, tensor algebra, loop integrals) at d=3 and regulate only one of the three mass insertions, 1/r -> r^(-1-2 dl); C^Killing = lim F(M^2 m' T^2)/3, mean over +-dl.  No alpha*c-hat, A or Delta C piece enters.
* Code: /workspace/scratch/strict4/{analytic_integrals.py,analytic.py}. Integrals: IBP recursion with one non-integer line, ball arithmetic; 400 random independent IBP identities hold to 1e-209; I(1,1,1;1,1,1-dl) at dl=0.75, 0.6 against a direct partial-wave integration: 16.4378794 vs 16.4378638, 12.6874007 vs 12.6873991 (tail-limited).
* First attempt at the direct check used dl=0.3, 0.1 and then dl<0: slowly convergent or divergent at large r there, so the comparison was meaningless; replaced.
* Results (dl=1e-6, gauge e=0): scalar E 0.111111111112 (1/9), 2-form E 0.111111111112 (identical to the scalar digit by digit at finite dl), photon E 0.133333333335 (2/15), Weyl fermion E 0.169444444446 (61/360); scalar B 8e-14 (0), Weyl fermion B -0.00833333333329 (-1/120).
* Second gauge (e=-4; aa,bb,kk=1,2,-1 for B): 0.111111111111, 0.133333333336, 0.169444444445, scalar B 2e-11.
* Graviton (temporal gauge) running as an exploratory test only: the regulated background is off shell at O(dl) and the graviton loop is then gauge dependent.

## 2026-12-23T14:55Z — ERROR FOUND BY REVIEW: horizon absorption for scalar and fermion loops

* The reproducibility audit (independent agent, own copy) reports: graviton and photon numbers reproduce; the claim "does not depend on the horizon" is false for minimal scalars and Weyl fermions. A black hole absorbs the s wave with sigma = A_h (scalar) and j=1/2 with A_h/8 (fermion): worldline term K = sigma xi, coefficient only (length)^2, times the coincident correlator at order M T^2. My Sec. 8 had considered only (length)^3 operators.
* Own check (checks/absorption.py; D=4 position space, closed-form first-order perturbations, no FORM, two gauges): scalar E 0.088888888888889 = 4/45, scalar B 0 (2e-20), Weyl E 0.052777777777778 = 19/360, Weyl B 0.0083333333333333 = 1/120; the order M^0 T^2 correlators vanish (1e-23). First run gave a wrong Weyl B value (0.1435, with nonvanishing M^0 T^2 term): sign of V01 in the transposed solution; fixed.
* Corrected for a black hole (Boulware): scalar 2/25+4/45 = 38/225, Weyl E 23/200+19/360 = 151/900, Weyl B 1/60. Photon (l=1, r_h^4 xi) and graviton (l=2) unchanged. solution.md Secs. 1, 2, 8, 11, README and status.json corrected.
* Region analysis of the loop words (scratch/strict4/regions.py): all poles of the three-loop integrals come from r->infinity and r->0; the cut part is regulator independent on 300 random three-loop and 216 two-loop integrals (4e-16), and word by word for scalar, photon, 2-form, Weyl fermion.
* Graviton, temporal gauge, analytic regulator: F/3 = 20.8111463846 = 294998/14175, not 50/3. The regulated background is off shell at O(dl), and O(dl)/dl terms from r->infinity and r->0 are then expected; being computed separately.

## 2026-12-23T15:46Z — graviton integrands reproduced by independent code; graviton with the analytic regulator reported as inadmissible

* `checks/independent_words.py` (new): second variation of sqrt(-g)R in explicit components of the full (d+1)-metric, exact rational vertices, matrices, no FORM. Integrand of every word at a random momentum against the FORM table: d=3 E and B (20 words each) and d=5 E: relative differences <= 6e-19 (limited by the finite-difference step 1e-20), 1e-122 for words without pure-tide vertices. First two versions gave nan for two words (python-flint `arb**int` on a ball containing zero) and the summary line ignored it; fixed, nan now counts as failure.
* Graviton B with the analytic regulator: F(AN) = 4.685714 = 164/35 (not -8/15), F(DR) = -16/15; F_cut agrees (52.0146946962), word by word 3e-10. Electric tide, gauge e=-4: F(AN) = 29.399788 (20.811 at e=0), F(DR) = 24.2, F_cut 3.1350598 in both. The r->0 part in DR is gauge dependent for the graviton: 23.2525 (e=0), 27.6790 (e=-4), and -30.4638 for B. So it is no test of Delta C = 0. The equivalence-theorem argument for Delta C = 0 is now written out in Sec. 5.
* For spins <= 1 and the 2-form the r->0 part in DR equals Delta C in all eight cases.
* d4dd_fit.py B with 11 radii: 4.8e-5 (11 terms), windows between -5e-4 and +5e-5; error kept at 5e-4. E: error enlarged to 1e-4.
* solution.md: citations corrected (1507.06118: only the ratios 212:91:1; 2602.00349; 2008.02738 and 2104.06013 added, abstracts read), symbols defined, names A_W, A_xi.

## 2026-12-23T16:27Z — numerical test of Delta C = 0 for the graviton; text additions

* `checks/graviton_operators.py` (new): action S_EH + c O with O = int R or int R_vv, first order in c, explicit components in temporal gauge. Part I = second variation of O on the pure tide, part II = second variation of S_EH on the background with the induced contact term c delta^d(x) z_mn. Results (I, II): d=3 E and B, O_R: -51.0466709, +51.0466709; d=3 E, O_V: +11.3437046, -11.3437046; d=3 B, O_V: 0, 0; d=5 E: O_R +-257.0564499, O_V -+138.7578158. I+II = 0 to 40 digits in all cases, two gauges at d=3. First run failed (singular matrix: one sample momentum hit k^2 = -1); sample points changed. d=5 takes 7 min per operator, d=3 15-30 s.
* This removes the last ingredient of the graviton result that rested on an argument alone. Still missing: the graviton coefficient as a whole in strict D=4.
* independent_words.py: also d=4 E and B (1.4e-18) and a second gauge at d=3, E and B. Infinite on-shell coefficients at d=4 replaced by 3/7 in both codes (they are gauge parameters there).
* All check scripts (incl. outer_ddim_num.py) rerun from the final code: exit 0, documented numbers. PV cases rerun: < 1e-12. strict4 run for spins 0, 1/2, 1 and the 2-form rerun: values of the table in Sec. 7.
* solution.md: Sec. 5 table of the operator test; Sec. 8: the constant in the exact Boulware state is not finite at a horizon (known divergence of the energy density); Sec. 9: lower orders in GM of the quantum amplitude, and why a positive beta does not contradict unitarity. The sign remark on arXiv:2609.25875 was re-derived from the TeX source (their relation lam_bare = mu^(2 eps)(lam + delta) with delta ~ kappa^2): unchanged.

### 17:20 UTC, graviton outer term from the loop words in background-covariant gauge
* Full re-read of solution.md: no error found. Weakest point for a reader: the strict D=4 check with the analytic regulator is not admissible for the graviton in temporal gauge, so C^Killing = 50/3 had no check at the level of the loop words.
* New code strict4/covgauge.py (electric), covgauge_mag.py (magnetic): graviton loop with F_N = nabla^M eta_MN - 1/2 nabla_N eta (full background metric), ghosts -box - Ric, source term and recoil. Off shell the operators are -box - 2 Riem + O(Ricci), so the local density at the relevant order is quadratic in Ricci up to total derivatives, and the analytic regulator is harmless for r -> infinity.
* Third gauge for the near zone: E, eps=1e-6: F = 24.200049464949514386329303294065 (fields -822201.26976737, ghosts +822225.46981683), 30 digits as in the other two gauges. Order M^2 T^2: 10.422248757081726196701284860429 (E), 1.5466701541540579383e-6 (B), equal to temporal gauge.
* Region sums, E, background gauge e=0: outer(AN)-outer(DR) = -7.2666666675 (fields), -0.2666666670 (ghosts), sum -7.5333333344. Predicted (alpha chat+A)/4: -109/15, -4/15, sum -113/15 = -7.5333333333. The single bundles agree separately.
* Order M^2 T^2 coefficients in the limit d -> 3 (temporal gauge, scratch): E: scalar 0, 2-form 0, Weyl -1/45, photon -11/90, graviton 469/45; B: 0 for all five fields.
* A partial-wave test of the idea that the magnetic tide does not scatter the scalar at order M^3 was negative: only the sum over partial waves vanishes.

### 18:19 UTC, covariant-gauge test finished; clean-copy reproduction finished
* Outer term of the graviton from the loop words in background-covariant gauge (analytic regulator minus dimensional regularisation, contact terms of the point mass left out):
  E, e=0: -7.2666666675 (fields) -0.2666666670 (ghosts) = -7.5333333344; E, e=-4: -7.2666666649 -0.2666666659 = -7.5333333308; B: +0.5333333328 +0.0000000001 = 0.5333333328.
  Predicted: -109/15, -4/15, -113/15; 8/15, 0. With dl, eps = 1e-7 (E, e=0) all ten printed decimals agree. F_cut agrees word by word between the two regularisations to 4.9e-10 (E, e=0).
* Third gauge for the near zone, B, eps=1e-6: F = -1.0666572719346087793083777945721 (fields -822222.99573224, ghosts +822221.92907497).
* Hence C^Killing = 50/3 and -8/15 for the graviton follow from the loop words plus Delta C = 0. The r -> 0 part cannot be tested with the analytic regulator (off-shell terms matter there).
* Note: with the source terms included the closed-form "outer" part changes (17.79 instead of 28.20 for the fields in dim. reg.), because a contact term times a function that is constant at small momentum transfer has an
  infrared pole that cancels against its ultraviolet one. These terms sit at r=0 and are not part of r -> infinity; they are left out in both regularisations.
* checks/stationary_engine.py now also prints the symmetric tensor and one vector separately (E: A = -140/9, -56/225; B, per Euclidean invariant: -32/15, 0).
* Full reproduction from a clean copy (bash reproduce.sh all, version of 16:28): exit 0 after 87 min with other jobs running; all numbers equal to those in solution.md.
* solution.md: Sec. 4 (third gauge), Sec. 7 (graviton with the analytic regulator, rewritten), Sec. 9 (why the static calculation fixes the logarithm of the amplitude), Sec. 11 (status rows). README: checks and limitations. reproduce.sh: new target covgauge.

### 18:35 UTC, near-zone coefficients as closed functions of d
* New script code/closed_form.py. F(d) = N(d)[cT(d) T^3 + cK(d) K3] with cT, cK rational in d. Exact evaluations at 30 rational points d = k+2/7, numerators interpolated from 28 of them, the other 2 points and the stored data at eps = +-1e-6 (two gauges) used as checks; the limit d -> 3 is then taken with computer algebra.
* First attempt failed for cK: my list of linear factors of the denominator lacked (d-5) and (d+2). Found by exact factorisation, list corrected.
* Results so far (all 6 check points exact): E: scalar 1/6, Weyl 31/120, photon -1/15, 2-form 173/30; B: scalar 1/45, Weyl -1/144, photon 0. These limits are now exact, no longer rational identifications of decimal numbers. Graviton running.

### 19:14 UTC, closed forms: matter fields finished, graviton E finished
* closed_form.py: all eight matter cases and the graviton with the electric tide are exact rational reconstructions; every one passes 6 exact check points (2 values of d, eps = +-1e-6 in two gauges). Limits: E: 1/6, 31/120, -1/15, 173/30, graviton 121/5; B: 1/45, -1/144, 0, -89/45. Graviton B running (30 evaluations, about 45 min).
* New checks/closed_form_check.py evaluates the closed forms with Gamma functions only (difference to the stored loop data < 1e-39 at eps = +-1e-6) and gives the limit by hand: with x = d-3, N T^3 -> -1, K3/T^3 = -1/x + 1 + O(x), so F(3) = -t_0 + k_1 - k_0.
* Sec. 8: outside the Boulware vacuum the coefficient of T^2 ln R is ambiguous, because the quanta outside the hole give a term ln R at zeroth order in the tide (checks/state_log0.py: thermal gas -g/(1440 pi r_h), Hawking flux L_H r_h), and a redefinition of r_h at order T^2 mixes the two. The Boulware coefficient does not have this ambiguity. Text and check added.
* Clean-copy run of the covgauge target: total E, total B, regions E (e = 0 and -4) reproduced the documented numbers; regions B still running.

### 19:30 UTC, clean-copy run of the covariant-gauge target finished; quick check added
* bash reproduce.sh covgauge from a clean copy: exit 0 after 67 min with other jobs running. E: -7.2666666675 -0.2666666670 = -7.5333333344 (e=0), -7.5333333308 (e=-4); B: 0.5333333328 + 0.0000000001 = 0.5333333328; both near-zone totals as documented.
* New target "quick" in reproduce.sh (3.5 min, no FORM): final table, closed forms and limits, stationary engine, phase shifts, worldline operators, Pauli-Villars step for the graviton. All numbers as in solution.md.
* solution.md Sec. 4 rewritten: closed form in d, graviton E formula printed (parsed back from the text and compared with the data file: identical), table for the limit by hand. README limitation on rational identification reduced to the graviton with the magnetic tide.
* Independent reviewer started on the sections that are new since the last review (Secs. 4, 5, 7, 8, 9, 11).

### 20:02 UTC, all closed forms finished; third internal review and corrections
* Graviton B: closed form in d, 6 exact check points, limit exactly -16/15. All ten near-zone coefficients are now exact.
* Third internal review (independent agent, sections new since the last review). No contradiction to 2056/225 and 8/15; the reviewer re-derived the chain E_vac -> lambda -> delta_2, both derivations of formula (6), A_E for all spins and chat_E from the exact Weyl metric, and the scalar absorption term. Errors found and corrected:
  1. Sec. 9: the argument "the same counterterm, no other operator" ignored the counterterm of GB_D. With the lambda pole alone one would get 968/75 instead of 2056/225. Argument rewritten with both counterterms.
  2. Sec. 8(i): "a two-derivative contact term acts only on l <= 1, which gravitons do not have" is wrong for spin 2 (hdot_ij hdot_ij at the origin is pure j = 2). Replaced by gauge invariance.
  3. Sec. 6.3(b): the Delta C term scales as R^(2 eps), not R^(6 eps); coefficient of ln R unchanged.
  4. Universality needs the qualifiers non-rotating, neutral, vacuum exterior. A permanent quadrupole does not contribute at linear order (checked, exact); spin is not covered.
  5. Eq. (4) holds in the Boulware vacuum only; in the Unruh state the Hawking quanta give a term of order kappa_H (l_pl/r_h)^2 in delta_2.
  6. The gauge-dependent r -> 0 parts of the graviton are now quoted; the status of Delta C = 0 is worded as argument plus test of its central identity.
  7. "Independently in momentum space" for the absorption terms was wrong: the second calculation uses the exact Weyl metric. Its scripts are now in checks/weyl_metric/.
* Next: test of the on-shell statement (4) by unitarity: Im delta_2 at order (GM omega)^3 from the pair-production probability g -> X X in the field of the body.

### 21:04 UTC, on-shell test by unitarity: what the cut gives and what it does not
* scratch/cut/: tree-level conversion of an l = 2 graviton into two scalars in the field of a point mass, strict D = 4, no regulator, partial waves with exact radial functions expanded to order M^2. Tests: the amplitude at order M^0 vanishes (1e-13), two gauges give the same integral (gauge identity exact order by order), independence of contour and matching radius.
* Probability P = (l_pl w)^2 [p2 x^2 + p3 x^3], x = GMw. l = 2: E p2 = 0.040136, p3 = 0.062516; B p2 = 0.019998, p3 = 0.032716.
* p2 checked independently: momentum-space Feynman amplitude (de Donder gauge, explicit tensors) projected on J and parity gives 0.040138 and 0.0200000 at the finest grid, decreasing towards the partial-wave numbers; l = 3, 4 agree as well. For large l, l^2 p2 approaches the eikonal (dipole) limits 0.1198 (E), 0.0896 (B).
* The formula I had planned to test, Im delta_2 = -(pi/2) x (coefficient of the logarithm), is WRONG. It assumes that delta_2(w)/w^5 is analytic in the upper half plane; a partial wave in a long-range field also has a left-hand cut. Evidence: the combination 2 pi p2 - p3 is 0.190, 0.093 for l = 2 but also 0.055, 0.043 for l = 3 (E, B), where there is no logarithm at this order. The formula was never in the text.
* Next (time limit about 4 h): dispersion relation at fixed momentum transfer, which has no left-hand cut. In the forward limit it should relate C_E + C_B to the pair-production data of all l.

### 21:45 UTC, dispersion relation inconclusive; scalar loop at lower orders written up
* Dispersion relation at fixed momentum transfer, forward limit: it gives C_E + C_B + J_2, where J_2 contains a real part of the helicity-flip amplitude at order x^2 (terms w^2 |q| and |q|^3, analytic in w^2) that no cut in w determines. With pair-production data for l <= 12 the combination comes out anywhere between -3.1 and +3.4, depending on the tail fit. Inconclusive in both respects, so it is NOT used as a test of C. Stopped here.
* First order in GM, now also with computer algebra: <T_mn> of the scalar loop in the field of two gravitons of equal helicity, f_{+-} = hbar G^2 M (3 q^2 + 2 w^2)/(360 pi), delta_2 = +-11/(1080 pi) (l_pl w)^2 x. Tree amplitude |M4| = (mu^4/4)(1/d1+1/d2) checked from explicit Feynman rules at 20 random points (4e-13). A first version of that test showed a deviation of 0.8; the cause was a factor 4 in the test line, the ratio is constant.
* Clean versions of the scripts in solution/code/checks/unitarity_cut/ (target "cut" of reproduce.sh, 3 min). New exact tests: linearised vacuum equations of the graviton wave for both parities through M^2 (1e-33) and the gauge identity (identically zero). Negative controls: a 1 % change of K or an M^2 change of the odd wave is detected by both tests.
* p_2, p_3 for l = 2..12 stored in data/pair_probability.json. For l >= 13 the tail fits become unstable; not used.
* solution.md: Sec. 9 (new paragraph on the scalar loop at lower orders, with the warning that C cannot be read off from the absorptive part), Sec. 11 (three rows). README and status updated.
* Full reproduction (reproduce.sh all) from a clean copy started at 21:45 UTC.

### 22:27 UTC, error found and corrected: matter loops have a second logarithm
* Weakest step tested: the transfer of the logarithm from the static tide to a wave (Sec. 9). For gravitons and photons the argument holds. For scalars and Weyl fermions it does not: the response of the body to the matter
  field in its lowest partial wave also runs at order (GM)^3 (K_phi = 32 pi (GM)^3 xi^2 ln(1/(xi r_h)), K_psi = 4 pi (GM)^3 xi ln(1/(xi r_h)); 8M^3/r and 4M^3/r terms of the exact radial equations). Its correlator vanishes in the
  window xi >> 1/R, so the numbers C_X stand, but the integral over xi ~ 1/R (or omega) does not vanish. So eqs. (3), (4) of the earlier versions were WRONG for n_0 and n_1/2. Gravitons and photons are not affected
  (no such running coupling), 2056/225, 16/225 and 8/15 stand.
* Matrix elements, exact: static tide with the xi integral last: scalar -(1/45)(E^2+B^2), Weyl -(11/360)(E^2+B^2). First guess for the scalar (-1/15 E^2) was wrong, found by numerical integration.
  Covariant regulator: -(1/45)(E^2-B^2)(1+2w^2/q^2) and +(1/90)(E^2-B^2)(1+2w^2/q^2), from Feynman diagrams at three kinematic points for each field; zero if the helicity is preserved.
* Consistency test (prediction made before the calculation): with the tide continued to d dimensions the matrix elements must be larger by 2 Delta C. Found: scalar 1/45, 1/45; Weyl 11/360, -1/90 (E, B). All four agree.
* Totals in graviton scattering, coefficient Chat in delta_l = (4 Chat/5 pi)(l_pl w)^2 (GMw)^3 ln(w r_h): scalar on a black hole 239/1800 (E), -1/120 (B); Weyl 173/1200, -1/48; body that does not absorb: 79/1800, -1/120; 329/3600, -7/240;
  l >= 3: -+1/(3N_l) (scalar), +-1/(6N_l) (Weyl), N_l = (l-1)l(l+1)(l+2).
* solution.md: box (2) and eqs. (3), (4) now for gravitons and photons only; new eq. (5) with a table for all fields (Sec. 1); derivation in Sec. 8 (new eqs. (9), (10)); Sec. 9 (scalar loop, two-body potential), Sec. 11. Equation numbers
  shifted: old (5)-(8) are now (6), (7), (8), (11). README, status.json changed accordingly. New scripts checks/matter_running/, new target "matter" of reproduce.sh (36 s).
* A bug on the way: sympy.nsimplify rounds rationals with 18-digit denominators and removed the O(eps) terms of the background in the first clean version of static_tide.py; caught by the built-in assertion.

### 22:55 UTC, relations between the fields (a posteriori check)
* With the Gauss-Bonnet term 32 alpha/5 (E) separated, C is (4/15)s(s+1) (E) and (4/15)s(s-1) (B) for photon and graviton; for scalar and Weyl fermion, with the matrix elements X, it is +1/45 (E), -1/45 (B) for both.
  Equivalent: C_E - C_B = -(4/7) A_E for s = 1, 2 and -(4/7) A_E + 2/45 for s = 0, 1/2. Exact, observed after the calculation, no derivation. Added to Sec. 7 and as assertion to checks/matter_running/coupling_and_totals.py
  (a first version of the assertion failed because I had typed the formula for C with the Gauss-Bonnet term already removed; the relations were right).
* Next: independent review of the new parts on the second logarithm.

### 23:29 UTC, relations used as a prediction; order at which partial waves run; a failed strict-D=4 test for the graviton
* The relations between the fields rewritten without the Gauss-Bonnet term (the 2-form, dual to the scalar, violates the version with alpha): C_B = A_B/4 for all five fields, C_E - C_B = -(4/7) A_E for photon and graviton,
  -(4/7) A_E + 2/45 for scalar, 2-form, Weyl fermion. With A_E and C_B as even quartics in the helicity fixed by spins 0, 1/2, 1, the graviton values 2056/225 and 8/15 follow as predictions. Both relations need Delta C = 0 for the graviton.
* The analogous relation for the helicity-preserving sum, C_E+C_B+X_E+X_B = -(4/7)A_E, holds for scalar, Weyl fermion and photon but not for the graviton (excess 16/15 = 2 C_B). I looked for a missing graviton contribution of the type
  "second logarithm" and found none: the lowest partial wave of a massless field of spin s = 0, 1, 2 has the exact static solution r^(s+1), its response first runs at order (GM)^(2s+3) xi^2, i.e. (GM)^3 for scalars, (GM)^5 for photons, (GM)^7 for
  gravitons (checks/matter_running/lowest_wave.py, exact). int R and int R_vv contain only the j=0 wave, which has no degree of freedom for gravitons.
* Text has to mention a third two-derivative worldline operator, int a_mu a^mu (acceleration); it is removed by a shift of the worldline position.
* scratch/dust/: attempt to treat the r -> 0 region of the graviton in strict D=4 with the analytic regulator and a consistent source: the smeared mass as dust held by a conserved stress (P_M = -(M/2) x_i x_j/r^3,
  P_T = (e/4)(x_i y_j + x_j y_i - delta_ij Exx) - r^2 E_ij, exact), displacement of the dust integrated out. Target uv(DR)-uv(AN) = -92/567 (e=0); result +36.0097. NOT a valid test: the dust has no internal stiffness, at fixed xi and
  finite order in M its shells move as free particles and their higher multipoles (l=4 at order M^3) produce logarithms that depend on the stress distribution. Abandoned; nothing in the result depends on it.

### 23:32 UTC, correction to the 23:29 entry (dust test)
* The 23:29 entry gives a reason for the failure of the dust test ("NOT a valid test: the dust has no internal stiffness ...") as if it were established. It is not; it was my guess, written before the discriminating run.
* Discriminating run, second electric gauge: `dust_E.py -4 2` (23 s): uv(V_z) = +48.1299470902, outer(V_z) = +8.8088888893 (target for uv(V_z) if the r -> 0 region equals the dim-reg one: -6.6175661).
  If the dust theory were gauge independent, F(AN)+uv(V_z)+outer(V_z) would be the same in both gauges: e=0: 20.8111463846+36.0097354499+10.2641269842 = 67.0850088187; e=-4: 29.3997883600+48.1299470902+8.8088888893 = 86.3386243395.
  They differ by 19.25. So the test fails twice: the target is not met, and the total depends on the gauge.
* Possible causes, NOT distinguished: (a) an error in the vertex or its implementation; (b) the regulated backgrounds with e=0 and e=-4 are not diffeomorphic at O(delta), so the O(delta) stress is physically different and the result depends on it.
* Status: the test is inconclusive and gives no support for Delta C = 0 of the graviton; it is also not evidence against it, because the set-up does not pass its own consistency check. Delta C = 0 rests, as before, on the
  gauge-invariant dim-reg derivation (field redefinition; cancellation of the two contributions to 40 digits), and on the relations between the spins (observed, not derived). To be named as an open point in solution.md.
* Addendum (23:32 UTC), by algebra from stress_E.py: P_T^ij = (e/4)(x_i y_j + x_j y_i - delta_ij Exx) - r^2 E_ij depends on e. At order M T the tensor W^ij is gauge invariant (W^ij vanishes at orders M and T separately), so the regulated
  backgrounds e=0 and e=-4 ARE physically different sources: cause (b) is present. Consequence: the comparison e=0 / e=-4 above was not a gauge check at all, its failure says nothing about cause (a), and the statement "failed its own
  gauge-independence check" in status.json is to be reworded ("the result depends on the choice of the stress, no conclusion"). An implementation error is still not excluded. Work on this test stops here.

### 23:51 UTC, new test: graviton loop without a tide, dimensional regularisation = Regge-Wheeler/Zerilli partial waves in strict D=4; first referee report
* Motivation: the only argued step for the graviton is the region r -> 0 (Delta C = 0). At order (GM xi)^3 WITHOUT a tide the same region produces the same worldline operators, and there the physical spectrum is known exactly (Regge-Wheeler, Zerilli). 
* checks/tide_free.py (10 s). Residue of 1/eps in the loops (existing FORM code, order (3,0)): scalar 10/3, 2-form 10/3, Weyl -29/3, photon 32/3, graviton 32/3. The region r -> infinity gives 16/3 per physical state (leading heat-kernel term), so r -> 0 gives
  -2, -2, +1, 0, 0. Predicted from eq. (9): -2, -2, +1, 0, 0. So the loops contain exactly the running responses of eq. (9), and none for photon and graviton.
* Finite part of graviton - [(d+1)(d-2)/(2(d-1))] photon: loops at eps = 1e-12: 28.39301914364569705763; partial waves (Frobenius + asymptotic series, 70 digits, l <= 40, tail fitted): 28.39301914364569705763. Closed form (PSLQ): 56/27 + 8 pi^2/3.
  At eps = 1e-6 the difference is 1.2e-9, as expected for an O(eps^2) error. The partial-wave code reproduces (12/N)^3/3 for Zerilli - Regge-Wheeler and the static response without logarithm.
* First attempt of the partial-wave run stopped at l=13 (rounding in v_0 of the Zerilli potential spoiled the exact resonance test); fixed by using l(l+1) exactly.
* Meaning: in dimensional regularisation the region r -> 0 of the graviton loop leaves nothing at order M^3, neither a pole nor a finite term, compared with the physical modes in D=4. Limitation: this is without the tide; with the tide the same operators act, and the
  identity I+II=0 of Sec. 5 is what removes them.
* Referee 4a (scratch/review4a/report.md, 40 min): all numbers of the matter part re-derived with own code and confirmed ((9), X static and wave, conversion of regulators, Delta C, Delta C_abs, table of (5), potential), plus an independent large-l check of sign and size of (5).
  Errors found in the text: (1) line 85: absorption entry of the 2-form, E, must be 4/45 (duality), not 0; (2) lines 351-353 have to be replaced (already planned). Ten passages incomplete or too strong. No effect on (2) or (5). To be corrected.
* The referee also notes C_E+C_B+X_E+X_B = -(4/7) A_E for scalar, 2-form, Weyl, photon, but not for the graviton (excess 16/15 = 2 C_B), and asks whether a graviton term is missing. My answer: a worldline term of order (GM)^3 has two derivatives; a gauge-invariant
  bilinear in the graviton contains two Weyl tensors, i.e. four derivatives; so there is no such term, and the test above confirms it. The mismatch stays unexplained and will be stated in the text.

### 00:03 UTC (Dec 24), second referee report; a wrong universality claim and other corrections; text installed
* Referee 4b (scratch/review4b/report.md, 58 min; question: is a logarithm missing for gravitons or photons?). Result: for a body that is spherical without the tide none found (referee's own confidence about 90 %). Re-derived: formula (7), the r -> 0 argument
  as a general statement about field redefinitions of the background, the absence of a (length)^3 logarithm in the exact static l=1 and l=2 equations. Own scripts: quad_check, quad_linear, cv_multipoles (I+II=0 also for tides of degree 3 and 4), toy_redefinition.
* ERRORS found by the referee, corrected in solution.md and README.md:
  (1) "The result holds for every compact body ..." was WRONG for bodies with a permanent quadrupole moment Q_ij. G Q is of order (length)^3, and it enters linearly at the same order as (GM)^3. The averages chat and A vanish at order Q T^2 (that is what
      checks/weyl_metric/permanent_quadrupole.py shows), but they are not the whole contribution. The statement is now restricted to bodies that are spherical when no tide acts. The referee gives (hbar G/2 pi) Q_ij [(51/5) E_jk E_ki + 3 B_jk B_ki] ln R from one
      calculation; I have not verified these numbers and do not quote them in the text.
  (2) "int R and int R_vv have no effect" is not true for a photon loop, where R_mn = 8 pi G T_mn: c_V acts as a polarisability there. The result is unchanged, because the total static polarisability does not run at this order (exact l=1 solution). Reworded.
  (3) from referee 4a: absorption entry of the 2-form (E) is 4/45, not 0; relations between the fields rewritten without the Gauss-Bonnet coefficient.
* Argument for Delta C = 0 of the graviton rewritten (Sec. 5): a gauge-invariant bilinear in the graviton contains two Weyl tensors, so four derivatives, i.e. order M^5; all two-derivative operators (int R, int R_vv, int a^2) are removable by a redefinition of the
  background, which changes the loop by 2c Tr Z' ~ delta^(d)(0) = 0.
* The relation C_E+C_B+X_E+X_B = -(4/7) A_E, which fails for the graviton (excess 16/15), is now stated in Sec. 7 as unexplained.
* New in solution/code: checks/tide_free.py; checks/matter_running/large_l.py (own version of the referee's large-l check of (5): ratio 1); checks/internal_review/ (scripts of the two referees, written without my code; paths made relative, one header line each).
  Two of them agree with the numbers of Sec. 8: X = -0.0222222 (scalar, E and B), -0.030560/-0.030551 (Weyl, E/B; exact -11/360 = -0.030556).
  New targets in reproduce.sh: tidefree (10 s), review (33 s); large_l added to quick and matter.
* Installed: solution/solution.md and README.md (previous versions: scratch/solution_before_edit2.md, README_before_edit2.md).
* Running: full reproduction of the 21:45 version from a clean copy (scratch/clean_final), at covgauge.

### 00:20 UTC (Dec 24), test on Schwarzschild-de Sitter in progress; prediction written down BEFORE the graviton loop has finished
* Idea: Schwarzschild-de Sitter is the solvable analogue of "mass + quadratic tidal potential": order M^3 h^2, h = Lambda/3, same power counting as M^3 T^2. The graviton loop in dimensional regularisation (existing FORM word code, new background and
  one extra vertex) must equal the determinants of the physical modes (Regge-Wheeler and Zerilli with Lambda in D=4, exact; r -> infinity from the Kodama-Ishibashi potentials in D dimensions by WKB) if nothing is left at r -> 0. No heat-kernel input.
* Photon: partial waves 56/45, outer -4/9, sum 4/5. Loop: 0.79998979749683712574 (eps=1e-6), 0.80001020265243920433 (eps=-1e-6), mean 0.8000000000746. Agreement.
* Graviton: partial waves 28.7444444444 (= 2 sum_{l>=2} (2l+1)(4 l(l+1) - 59/6), zeta-regularised), outer -24.9444444444; PREDICTION for the loop at d -> 3: 19/5 = 3.8. (Loop at order (3,2) still running. First run gave -1.387e9 at eps=1e-6; cause: wrong
  power of r in my new Lambda vertex, found with the gauge-pole at order (2,1); fixed before this entry.)
* Scalar: partial waves 79/180, outer -29/36, sum -11/30; loop -3/2. The difference -17/15 must come from r -> 0 (s wave, as Delta C for the tide); to be checked with the l=0 mode in D dimensions.

### 00:24 UTC (Dec 24), Schwarzschild-de Sitter test: the prediction for the graviton is confirmed
* Graviton loop, order (GM)^3 h^2: 3.79996001674099255086 (eps = 1e-6); prediction 19/5 written down in the previous entry. (eps = -1e-6: see scratch/sds/g_m.log; sharper runs at eps = +-1e-12 started.)
* Scalar: the mismatch -17/15 is exactly the l = 0 mode: its radial determinant tends to -67/30 for d -> 3 while the value in D = 4 is -11/10 (pwD.py, delta = 1e-20). So the test does see what r -> 0 leaves behind when there is something (scalar), and there is
  nothing for photon and graviton. For l >= 1 (photon) and l >= 2 (graviton, Kodama-Ishibashi vector and scalar type) the D-dimensional modes are continuous at d = 3.
* Meaning: for the graviton, dimensional regularisation = physical modes in D=4 at order M^3 and SECOND order in a quadratic potential. This was the missing piece in the list of open issues (strict D=4 calculation with a tide-like field in all regions at once).
  Difference to the real problem that remains: the quadratic potential of de Sitter is isotropic and has Lambda != 0, the tide is traceless and Ricci flat.

### 00:38 UTC (Dec 24), de Sitter test packaged and installed
* Sharper runs: eps = +-1e-12, mean of the two loops minus the rational number: scalar -1.3e-22 (-3/2), photon 7.5e-23 (4/5), graviton 2.7e-22 (19/5).
* solution/code/checks/de_sitter/: sds_background.py (exact background, field equations checked), sds_vertices.py, sds_loops.py (needs FORM), sds_modes.py (D=4, ball arithmetic), sds_ddim_modes.py, sds_outer.py, run_sds.py (all comparisons with assertions: "all agree", 56 s with
  other jobs running). Data: data/sds_loops.json (written by the packaged code, not by the scratch version). New target "desitter" in reproduce.sh; run_sds.py added to "quick".
* D=4 determinants: coefficient of M^3 h^2 is 4 l(l+1)+c with c = -11/6 (scalar, l >= 1), -5/6 (photon), -59/6 (Regge-Wheeler = Zerilli); deviation < 4e-32 for five l each.
* Text: new paragraph in Sec. 5, two rows in Sec. 11, README and status.json. The open issue "strict D=4 for the graviton only region by region" is reworded: tested with the potential of de Sitter space, not with the traceless tide itself.
* pwsds.py had an arithmetic slip in the first version (64 m^2 instead of 32 m^2 in the Zerilli potential), caught by an assertion; the vertex with Lambda had a wrong power of r (see 00:20 entry).

### 00:46 UTC (Dec 24), text: structure, two over-general sentences
* solution.md: reading guide after the conventions; the by-product (scalar loop at lower orders) moved from Sec. 9 to an Appendix; README: the questions of the problem answered one by one.
* Sec. 8 "Finite part": "no unknown short-distance coefficient enters at order hbar r_h^3" holds for a black hole; inside the matter of a star R^2 and R_mn^2 do not vanish. Restricted.
* Sec. 1, eq. (3): matter that produces the tide contributes further terms of the same order hbar (GM)^3 E^2 (local terms at its own position, U_M^3 ~ (GM/R)^3), without ln r_h. This was only in the table of Sec. 2; now said next to (3). For a gravitational wave there is no such matter.
* I went through the referee's argument on the permanent quadrupole again. The direct part (second variation of -Q_ij E_ij/2; 19/5 and 3) is non-zero, and the same script reproduces my value 11.3437 for int R_vv; the contact part (32/5) depends on what is counted as belonging to the body. So the text keeps
  the qualitative statement (such terms exist at the same order) and gives no coefficients.
* formrun.py: clear error message if FORM is not found. data/sds_loops.json now also contains eps = +-1e-12 (mean minus 19/5: 2.7e-22).

### 00:58 UTC (Dec 24), fifth review (a new reviewer, frozen text of 00:20 UTC): result and first consequences
* Verdict: no error that changes 2056/225, 8/15, 16/225; no counterexample to Delta C = 0; formula (7), Secs. 6.3, 8, 9 re-derived by hand; all tables consistent. Six wrong or contradictory statements in the text and several that are stronger
  than what is shown (list in scratch/review5/report.md, E1-E6, O1-O9, U1-U10). I agree with all of them; they are being corrected now.
* New test proposed by the reviewer and now packaged as code/strict4/uv_poles.py (own code): with the tide switched on, the residues of 1/eps at r -> 0 of the loop words cancel in the sum. Graviton E (e=0): +5.0044444 (all M on one vertex),
  -42.9625397 (2+1), +37.9580952 (1+1+1), sum 1.6e-10; graviton B: 0, -11.0730159, +11.0730159, sum -5e-11; scalar, 2-form, Weyl fermion, photon, E and B: zero in each class.
* The reviewer noticed that the test without a tide (tide_free.py) does not probe c_R: both parts of its effect vanish there. Confirmed. Prompted by this I computed the same two parts for the de Sitter potential at order h^2
  (checks/de_sitter/sds_operators.py, engine of graviton_operators.py with a new background and the term -2 Lambda sqrt(-g)):
      no tide:            c_R: 0, 0;                      c_V: +4 sqrt(pi), -4 sqrt(pi)
      de Sitter, h^2:     c_R: -96 sqrt(pi), +96 sqrt(pi);   c_V: 0, 0            (sum 1e-40 in each case)
  So the two comparisons with physical modes in D=4 are complementary: the first probes c_V, the second c_R.
* Header of checks/polarisability_log.py claimed the opposite of what the script shows; corrected.
* The full reproduction of the 21:45 version (scratch/clean_final) reached the final table without an error (all targets).

### 01:06 UTC (Dec 24), text corrections of the fifth review installed; final clean reproduction started
* solution.md: "What the result rests on" added to Sec. 1; C^Killing and C separated in Sec. 2; Sec. 5: operator table with two new rows (no tide; de Sitter), table of the 1/eps residues at r -> 0, limits of the two D=4 tests, rotor term
  and int a^2 named in the small-body argument, dust attempt mentioned; Sec. 6.3: "minus Delta C" added (the sentence was wrong for the fields with Delta C != 0); Sec. 8: photon correlators, definition of lambda for the finite part
  (Gauss-Bonnet term: 32 pi kappa outside a horizon), last sentence restricted to the Unruh state; Sec. 9: what identifies the term (4); Sec. 11 rewritten with the labels exact / numerical / argued, first row for (2).
* README.md, status.json: same corrections. Wrong before: "every intermediate number differs" (2-form), "the graviton closed form is printed" (only the electric one), "the two contributions are nonzero" (both vanish for int R_vv, magnetic tide).
* uv_poles.py, second gauge (E, e=-4): 1.3777778, -42.3936508, 41.0158730, sum 1e-10; finite part 27.679. 
* bash reproduce.sh quick: exit 0, 3.5 min.
* Final reproduction in scratch/clean_final3, split into parts (time limit of 2 h per command). The loop data files were deleted in the clean copy, so they have to be regenerated; they will be compared with the stored ones.

### 01:14 UTC (Dec 24), second literature search; relation to a classical non-renormalisation theorem
* arXiv (keywords as on Dec 23 plus "running", "quantum corrections") and INSPIRE (all papers citing 2609.25875: 5; 2011.03337: 33; 2510.20694: 46). No computation of the graviton coefficient found.
* Missed on Dec 23: arXiv:2510.20694, "Naturalness of vanishing black-hole tides". Source downloaded to refs/2510.20694; abstract, introduction, selection rules, EFT argument, dynamical tides and conclusions read. It proves vanishing and non-renormalisation of static Love numbers "fully nonlinearly in classical gravity" by a symmetry of the
  static sector (potential -> -potential, M -> -M). My term hbar (GM)^3 E^2 is odd under it. No contradiction: the xi^2 terms of the quadratic forms (time derivatives) break the symmetry. For the scalar this is explicit: the static part depends on gamma_ij only,
  which is even. Added to Sec. 10, README, status.json.

### 01:23 UTC (Dec 24), final reproduction: first target; documentation
* Clean copy, loops: ok (1012 s with other jobs). All 41 regenerated files of near-zone loop data are identical to the stored ones, including the exact rational coefficients of every word (scratch/clean_final3/compare.py).
* solution/code/INDEX.md added: which script produces which number. solution.md: remark in Sec. 7 on the relation that fails for the graviton (difference in structure between s <= 1 and s = 2, not a derivation); Sec. 9: second form of the argument for waves
  (ln r_h can only come from r_h << r << 1/omega, where the wave is a slowly varying tide); d=5 values of the two operators without a tide and on de Sitter space.

### 01:48 UTC (Dec 24), clean Python environment; documents re-read
* Fresh virtual environment with exactly the packages named in README.md (sympy 1.14.0, mpmath 1.3.0, numpy 2.5.5, scipy 1.18.1, python-flint 0.9.0, ziglang 0.17.1; numpy and scipy are newer than the versions used so far, 2.2.6 and
  1.15.3), empty HOME, no FORM: bash reproduce.sh quick: exit 0, 227 s, same numbers.
* Clean reproduction (scratch/clean_final3): sharpen ok (430 s), covariant ok (1020 s, 24.2000494649495143863... and -1.06665727193460877... again).
* solution.md re-read completely; all formulas (38 displayed, 1282 inline) parse as LaTeX (latex2mathml); one non-standard macro and five bare "<" inside formulas replaced.
* Remark on the sign of the scalar running in 2609.25875 re-derived from the source text (loop measure mu^(2 eps), pole -1/160, tidal amplitude M kappa^2 r_h^2 lambda X): beta = -2a = +1/(40 pi) (l_pl/r_h)^2; the printed formula
  drops the mu-dependence of kappa^2 in the counterterm. Remark unchanged.

### 03:05 UTC (Dec 24), graviton Delta C = 0: the identity I + II = 0 now exact for every d; an empty check removed
* Two defects of the test in checks/graviton_operators.py found while re-reading:
  (a) It was done at d = 3 and d = 5 only. A finite remainder of a pole 1/(d-3) of c_R or c_V would be the pole times the DERIVATIVE of I+II at d = 3, which these two points do not test. (For the magnetic tide and c_V both parts vanish at d = 3,
      so this row of the table tested nothing at d = 3.)
  (b) "Two gauges" for the electric tide was empty: the background without mass does not contain the parameter e (vertices of order T and T^2 are identical strings for e = 0 and -4). For the magnetic tide the second gauge (parameter bb) is genuine.
      I checked the other "two gauges" statements (loops, static_tide.py, absorption.py): there the second gauge does change the input.
* New: checks/operators_all_d.py (FORM, exact arithmetic, any rational d). I and II computed separately at 29 values of d (among them 3, 3 +- 2e-6, 5): I + II = 0 exactly for c_R, c_V, both tides and no tide. Rational functions reconstructed
  (numerator degree <= 9, at most 13 points needed, the others confirm). For c_V and the magnetic tide part I alone is proportional to d-3. Without a tide part I of c_V is -(d+1)(d-2)/2, minus the number of graviton polarisations.
  Second gauge, electric tide (coordinates x+zeta, zeta_i = (E_ij x_j x^2 - x_i xEx)/3): same rational numbers at d = 3, 17/5 and 3-2e-6 (7 min per value of d). Magnetic tide, bb = 1/5: d = 3, 3-2e-6, 17/5.
  First version of the script was too slow (expansion of terms that vanish); fixed by cutting powers early.
* solution.md Sec. 5 (table with the closed forms), Secs. 1 and 11, README.md, status.json, INDEX.md, reproduce.sh (new target operators) changed accordingly.
* Clean reproduction: independent, checks, tidefree, desitter, closed (4639 s), covgauge (3473 s) ok.

### 03:42 UTC (Dec 24), clean reproduction complete; literature; new strict D=4 test started
* All targets of reproduce.sh have run in the clean copy (scratch/clean_final3/summary.txt): loops 1012 s, sharpen 430, covariant 1020, independent 119, checks 350, tidefree 9, desitter 368, closed 4639, covgauge 3473, pv 162, matter 36, review 32, cut 165,
  modesum 102, table 15, strict4 1836, uvpoles 639 (with other jobs on the machine). All 46 regenerated data files identical to the stored ones (compare.py). For data/sds_loops.json this needed one more command: the values at eps = +-1e-12 (quoted in Sec. 5)
  were not recomputed by the target desitter; recomputed (11 min) and identical; the target now runs both values of eps.
* New target operators: first run ended with exit code 2 AFTER all its computations had passed: I had edited reproduce.sh while bash was still reading it. Repeated from an unchanged copy: exit 0, 6 min 33 s.
* Literature, 03:21 UTC: no computation of the coefficient. Three papers on non-zero CUBIC Love numbers of Schwarzschild (2611.25059, 2612.01349, 2612.04246): the vanishing in 2510.20694 needs analyticity in M, which can fail at third order in the tide. The linear response is not concerned.
  Remark in Sec. 10 made precise.
* Started: graviton in strict D=4 with the tide itself, resolved by total angular momentum J of the loop (scratch/pw). Idea: Delta C concerns r -> 0 only, which at order M^3 is felt by low J only. Compute ln det_J in covariant gauge (fields - 2 ghosts) for J >= 6, where every radial
  function is regular at r = 0; this fixes a rational function of J, continue it to the physical J >= 2 and sum with the analytic regulator. If Delta C = 0 is right the result must be 50/3 (E) and -8/15 (B). Tests: scalar 1/9, 0; photon 2/15, 0.
  First result, scalar, E: ln det_J at order M^3 T^2 is (2J+1)(-(3/5)J(J+1)+7/30) x 2/3, a polynomial as on de Sitter space.

### 03:53 UTC (Dec 24), partial-wave test in strict D=4 with the tide: scalar done; correction
* Correction to the last entry: ln det_J of the scalar is NOT a polynomial in J. Only its large-J behaviour is (2J+1)(-(3/5)J(J+1)+7/30); the deviations are -0.3406 (J=0), -0.0948 (1), 0.0217 (2), -0.00225 (3), ..., of order 1/J^4 for large J. So the continuation to low J needs the
  exact dependence on J (closed form or non-integer J), not just a polynomial.
* Scalar, E, J = 0..16, dl = +-1e-8, sum over J with the analytic regulator (scratch/pw/jsum.py; asymptotic fits with 6 to 11 terms): 0.1111111029 (11 terms), 0.1111111047 (10), 0.1111110975 (9); expected C^Killing = 1/9. The method works for this field.
* Photon (vector minus 2 scalars) started.
* README.md: run times updated; status.json updated.

### 04:49 UTC (Dec 24), strict D=4 with the tide: calibration done, graviton boundary conditions solved
* Calibration with the analytic regulator (J = 0..16, dl = +-1e-8), total over J: scalar E 0.11111110 (1/9), photon E 0.1333333 (2/15), scalar B 1e-10 (0), photon B 1e-9 (0).
* Graviton: for low J the regulated background is not a vacuum solution at O(dl) and poles 1/dl from r -> 0 make the result gauge dependent. New approach: low J exactly at dl = 0 (recursion with powers of ln r, scratch/pw/pwlog.py) with boundary conditions at r = 0 that respect
  gauge invariance. Two maps are used: N: xi -> 2 nabla_(mu xi_nu) (ghost solutions -> field solutions) and F: h -> nabla^mu h_mu,nu - d_nu h/2 (field solutions -> ghost solutions). Checked: both map solutions into solutions through order M^3 T^2, all J <= 3, deviation <= 1e-177
  (pwgauge.py, pwbrst.py, t_brst.py). This also tests the operators, the background and the harmonics.
* The conditions N(Wg) in W, F(W) in Wg for the spaces of regular solutions of ghosts and fields are solvable at every order (residual 1e-177) with local terms plus the exchange of the position z of the mass (J = 1, recoil); for J, j >= 2 with a tide the solution is unique (pwbc.py).
* First version of the invariance test failed (sum changed by 21.2 with another choice of the free parameters). Reason: the determinants need the factor det v of the exact sequence ghosts -> fields -> ghosts (pwdetv.py); with it the sum is unchanged to 1e-10 (E). For B a second failure:
  arbitrary non-local terms for J = 1 at order M^2 changed the result; with the structure allowed by z exchange only, all remaining free parameters drop out (t_inv.py, B: 1e-15).
* Failure on the way: S_J wrong by 1e46 because coefficients below 1e-250 were cut as "zero" (double underflow); fixed (relative criterion).
* Test without a tide: covariant fields - 2 ghosts at order M^3 for each J: 0 for J = 0, 1; equal to Regge-Wheeler + Zerilli for J = 2..6 to 18 digits (t_rwz.py).
* Missing for the final number: runs of the symmetric tensor with dl = -1e-8 (E) and +-1e-8 (B), about 1 h.

### 04:57 UTC (Dec 24), RESULT: strict D=4 sum over J for the graviton, electric tide: 50/3
* Sum over J = 0, 1, 2, ... of ln det(symmetric tensor) - 2 ln det(vector ghosts) at order M^3 T^2. J <= 5 from the exact vacuum background with the gauge-consistent boundary conditions at r = 0 (tr_E.pkl), J = 6..16 and the asymptotic series from the runs with dl = +-1e-8, analytic
  regulator at r -> infinity (scratch/pw/t_total2.py). Leading coefficients of the asymptotic series recognised as rational numbers: F_J = (nu/2)^(-6 dl)[-12 nu^3 + (67/15) nu + ... + dl (46 nu^3 - (677/6) nu + d_2/nu + ...)], nu = J+1/2.
  Total x 2/3 = 16.6666641, 16.6666683, 16.6666656, 16.6666675, 16.6666656, 16.6666697 for asymptotic fits with 6..11 terms; expected C^Killing = 50/3 = 16.6666667. If the fitted d_2 = 346.75833(2) is replaced by the rational number 41611/120: 16.666666665(3).
  Same procedure: scalar 0.1111111109 (1/9), photon 0.1333333329 (2/15), scalar B 2e-10, photon B 5e-10.
* So Delta C = 0 for the graviton (electric tide) is now confirmed by a calculation in strict D=4 with the tide itself. Neither dimensional regularisation nor the enumeration of worldline operators enters.
* First evaluation gave 16.6669, 16.6662, 16.6673, 16.6656, 16.6699 (free fit of all coefficients); a cut at J = 4 instead of 5 would be wrong: F_5 in the regulated run is still affected by the poles of J = 3 (pair 5-3): -1971.487 instead of -1971.204.
* Magnetic tide: runs in progress.

### 2026-12-24 05:28 UTC - RESULT: strict D=4 sum over J for the graviton, magnetic tide: -8/15
- Runs finished: g2_B_p (918 s), g2_B_- (998 s), low_B (678 s, J <= 6 with the boundary conditions from gauge invariance). Assembled with the clean code `solution/code/partial_waves/pwsum.py B`.
- Free fit of all large-J coefficients (6..11 terms): -0.53169, -0.53367, -0.53326, -0.53335, -0.533329, -0.5333327. Expected -8/15 = -0.5333333.
- Leading coefficients of the tensor recognised as rational: c0 = -4/9, c1 = 53/45, c2 = 0, d0 = -14/3, d1 = -683/90, d2 = 5743/360 (fit with the first four fixed: 3600*d2 = 57430.0000(5)). With them -0.5333333318, ...3335, ...3332, ...3333, ...3333, ...3333.
- The other choice of the free parameters at r = 0 (seed 5) gives the same total; without ln det v it would be -0.63298. J = 6 computed in both ways agrees to 8e-13.
- Same code: scalar 3e-11, photon 7e-11 (expected 0, 0).
- Electric tide again with the clean code: 16.6666666722, ...641, ...651, ...648, ...647, ...646 (6..11 terms), expected 16.6666666667; order M^3 without a tide: `pwtest.py tidefree` ok (J = 0..6, both seeds, 15-18 digits).
- So C^Killing of the graviton, 50/3 (E) and -8/15 (B), and with it Delta C = 0, are confirmed in strict D=4 with the tide itself. This was the main open point of the derivation.
- Tests with the clean code: `pwtest.py maps B 3` ok (largest deviation 9e-177), `bc E` ok (2.0e-177), `bc B` ok (3.8e-178).
- Next: (a) test of the last argued ingredient of this calculation (a regulator that violates the vacuum equations at order delta is harmless at r -> infinity): second regulator, M -> M r^(-2 delta) and T -> T r^(-2 delta) together (option REGAB=1,1 of pwreg.py). First look at the scalar (J = 6, 7): F_J and the coefficient c_R of R^(-2 g delta) both change (c_R/(2J+1) from -2/15 to -4/25), their sum does not. (b) documents.

### 2026-12-24 05:38 UTC - second regulator at r -> infinity (in progress); documents updated
- Documents: solution.md (Secs. 1, 5, 7, 8, 11), README, INDEX, status.json, reproduce.sh (targets partialwaves, partialwaves_full) now contain the strict D=4 graviton calculation. `pwtest.py need` added: (12) has no solution without the recoil (residual 27) or without the ghost term (24); with both 1e-178.
- `pwtest.py invariance E`: 12 groups of free parameters and all together, ln det changes by up to 5.86, compensated by ln det v to 3e-12; `invariance B`: 7 groups and all together, compensated to 6e-14.
- Second regulator (M and T both times r^(-2 delta), option REGAB=1,1), electric tide, J = 0..16, delta = +-1e-8. Coefficient of R^(-2 g delta) divided by 2J+1: scalar -4/25 (first regulator -2/15), vector -48/25 (-28/15). c_1: 41/50 (23/30), 6/25 (2/15). d_2: 6.5708333 (first 4747/1200), -18.45 (-3313/300); it enters as d_2/10 instead of d_2/6.
  Totals (code units, 3/2 of C^Killing): scalar 0.16666666 with both regulators, vector 0.53333333 with both. For the scalar the value of d_2 that independence requires, 4731/720 = 6.5708333, was worked out before the run had finished.
- Noticed: for J >= 6 the ghosts are computed with the photon operator -box + Ric on the regulated background, not with -box - Ric. The difference is O(delta), harmless by the same argument; runs with the other sign are queued.
- An independent agent is refereeing the new part (its report goes to the log when it arrives).

### 2026-12-24 05:55 UTC - second regulator, tensor (electric tide): prediction before the result
- g2_E_p with the second regulator finished (1024 s). Coefficient of R^(-10 delta) divided by 2J+1: -352/25 for J >= 2, -344/25 for J = 1, -176/25 for J = 0 (first regulator -40/3, -196/15, -20/3).
- If the total is independent of the regulator, the coefficient d_2 of the tensor with the second regulator must be 10*(d_2/6 + zeta-regularised sum of the changes of c_R) = 69917/120 = 582.641667. The run with delta = -1e-8, which is needed to measure d_2, has just started.

### 2026-12-24 06:20 UTC - second regulator confirmed; internal review of the strict D=4 calculation and its consequences
- Second regulator, tensor, electric tide: fitted d_2 = 582.64164, ...68, ...66, ...67, ...66, ...69 (6..11 terms, rational d_0 = 230/3, d_1 = -73537/450); predicted at 05:55: 582.641667. Totals with the second regulator: scalar 0.1111111105, photon 0.1333333322, graviton 16.666665 to 16.666668. So the regulator at r -> infinity is harmless, as argued.
- Other ghost operator at large r (-box - Ric instead of -box + Ric): d_2 = 4.1566667 instead of -11.0433333, c_1 = 10/3 instead of 2/15; vector total 0.3555556 in both cases, provided that J <= 4 is taken from the exact background. My first evaluation used the regulated values from J = 4 on and gave -0.26 instead of 0.3556: with -box - Ric the poles at r -> 0 reach up to J = 4.
- Internal review (separate agent, 38 min). No error that changes 50/3 or -8/15. Main points, all accepted:
  1. (12) alone does not fix the answer: with arbitrary non-local terms at J = 1 it stays solvable and the total moves. Locality and the recoil as the only degree of freedom are inputs. The text claimed that the condition "follows from gauge invariance". Corrected.
  2. For the magnetic tide 18 of the free parameters (list SKIP in pwbc.py) were held at zero in my test, and the text did not say so. I have now computed the space of these parameters that is compatible with (12) at the next order: dimension 13; the total does not change on it (`pwchoices.py`).
  3. The solution used is not symmetric; a symmetric member exists, its non-local part at order M is exactly V V^T (exchange of one coordinate = recoil). Same total. Added to `pwchoices.py`.
  4. The ghost operator of the regulated runs is that of the photon. Now stated and tested.
  5. "9 digits" holds only with the rational numbers recognised in the fits; otherwise 6 digits (d_2 fitted) or 3 to 4 (all fitted). Now stated everywhere.
  6. ln det v vanishes for solutions that are even under time reversal, so the final number does not depend on it. Added.
  7. Wording: form of the operator, magnetic metric, role of J = 4, 5. Corrected.
  Own code of the review: both metrics solve the vacuum equations through M^3 T^2; scalar modes J <= 14 with another radial solver (total 0.111112, 0.1111107, 0.1111115); sums from the stored data; Regge-Wheeler/Zerilli. Copied to `solution/code/checks/internal_review/partial_waves/`.
- `pwchoices.py` at R = 16 (accuracy about exp(-2R)): E, 48 parameters: change of the total up to 2e-6 while ln det v changes by up to 8.8; B: 19 parameters 3e-8, 13-dimensional space 5e-9. Non-local terms: E 11 of 140 separately solvable directions change the total (up to 4.7), B 12 of 92 (up to 7.9).
- Running: second regulator for the magnetic tide.
- 06:21 UTC, magnetic tide, second regulator: c_R = 0 for all fields with both regulators. Prediction if the regulator is harmless: d_2 (second) = (10/6) d_2 (first), i.e. scalar -17/2160 = -0.00787037, vector 101/180 = 0.5611111, tensor 5743/216 = 26.587963. The scalar runs are finished (evaluated next), vector and tensor are running.

### 2026-12-24 06:22 UTC Magnetic tide, second regulator: scalar as predicted
- sec_test.py s0_B: d2 = -0.0078703704 (predicted -17/2160 = -0.00787037), d0 = -7/9, d1 = -7/108, total -1.8e-10 (expected 0).
- Clean copy of /workspace/solution in scratch/clean4: `reproduce.sh review` ran without errors (42 s).

### 2026-12-24 06:22 UTC Magnetic tide, second regulator: vector as predicted
- sec_test.py v1_B: d0 = -28/9, d1 = -61/27 (as predicted), d2 = 0.561111116 fitted (predicted 101/180 = 0.561111111), total -2.2e-10 (expected 0).
- tensor (g2 B p, m) running since 06:22, expected end about 07:00.

### 2026-12-24 06:26 UTC pwchoices at R = 22 from the clean copy (scratch/clean4), magnetic tide
- change of the total: symmetric member -3.2e-12; 19 random parameters -1.0e-12, -8.7e-14; all 13 null vectors of the restricted 18 parameters and 3 combinations <= 1.3e-13; solutions even under time reversal <= 1.8e-12 with ln det v = 0. ln det v changes by up to 0.81. So the statement "to 1e-9" in Sec. 7 holds for B with a large margin (the earlier run at R = 16 had an accuracy of 1e-7 only).
- electric tide at R = 22 running.

### 2026-12-24 06:30 UTC pwchoices at R = 22, electric tide
- change of the total: symmetric member 3.3e-10; 48 random parameters 3.9e-11, 8.4e-11; even under time reversal <= 1.8e-10 (ln det v = 0). ln det v up to 8.8. "To 1e-9" in Sec. 7 is confirmed for both tides.

### 2026-12-24 06:36 UTC Clean copy (scratch/clean4), results so far
- review 42 s, quick 291 s (with 6 other processes), pwtest maps E 43 s / B 55 s, bc E 39 s / B 44 s, need 18 s, pwchoices B 216 s / E 268 s (2 workers): all exit 0.
- running: pwlow for B and E from the clean copy (2 workers), g2 B p of the second regulator.

### 2026-12-24 06:39 UTC Preliminary: tensor, magnetic tide, second regulator (one sign of delta only; F_J(0) from the first regulator)
- script scratch/pwreg2/prelim_g2B.py, free fit with 11 terms: d0 = -7.777778 (expected -70/9), d1 = -13.537037, d2 = 26.58798 (predicted 5743/216 = 26.587963).
- d2 agrees with the prediction. d1 does NOT follow the scaling by 5/3 that I had written down as an expectation: found -731/54, expected -683/54. (For scalar and vector the scaling holds for d0 and d1 too.)
- d1 does not enter the total for delta -> 0 (it multiplies delta*zeta(-1)), and independence of the regulator requires the factor 10/6 for d2 only. The expectation for d0, d1 was a guess from the pattern of scalar and vector and had no argument behind it.
- To be repeated with both signs of delta when the second run is complete.

### 2026-12-24 06:53 UTC Magnetic tide, second regulator: complete, prediction confirmed
- g2 B p (1312 s) and m finished 06:51. Free fit, both signs of delta: d0 = -7.7777777778 = -70/9, d1 = -13.53703707 = -731/54, d2 = 26.58799. With d0, d1 rational: d2 = 26.5879645, 26.5879626, 26.5879629, 26.5879629 (n = 7..10); predicted 5743/216 = 26.58796296.
- Totals with the second regulator (B): scalar 7e-10, photon 1.4e-9, graviton -0.53333344, -0.53333331, -0.53333334, -0.53333333 (n = 7..10); expected 0, 0, -8/15 = -0.53333333.
- F_J for J >= 6 agrees between the two regulators to 1.2e-11.
- pwsum.py: rational d0, d1 of the three magnetic runs added; data files *_B_?_r11.json installed; solution.md (Sec. 7, test 7), README, status updated.
- pwlow B from the clean copy: all numbers identical to the stored file (compare.py: difference 0).

### 2026-12-24 06:55 UTC reproduce.sh
- Dry run of partialwaves_full and partialwaves_reg2 (python3 replaced by a function that prints its arguments): the 26 commands have the arguments, precision and regulator recorded in the 26 data files.
- pwbackground.py (second-order background, 62 s) was assigned to the target partialwaves in INDEX.md but was not called there; added. Its output agrees with p, q and the magnetic metric printed in Sec. 7.

### 2026-12-24 07:01 UTC Clean copy (scratch/clean4), continued
- pwtest invariance B 89 s, E 103 s: ok (all parameters together 6e-14, 1.2e-12). pwbackground 62 s: ok.
- regulated runs repeated from the clean copy: s0_E_p (82 s, 4 workers), v1_B_m (206 s, 4 workers); comparison with the stored files by compare.py.
- running: pwlow E.

### 2026-12-24 07:05 UTC Clean copy: data of the strict D=4 calculation reproduced
- pwlow E (801 s) and B (806 s) with 2 workers: numbers identical to the stored low_E.json, low_B.json. s0_E_p, v1_B_m: strings identical for all 17 values of J.
- running from the clean copy: g2_E_p (the tensor run for the electric tide, 6 workers).
- elementary recheck of eq. (4): radiated power / incident flux of Q = -lambda E gives sigma = (8 pi/5) G^2 lambda^2 omega^8, hence delta_2 = (2/5) G omega^5 lambda, and the integral of |f|^2 of (11) is the same sigma. Table rows of Sec. 2 recombined in rational arithmetic: ok.

### 2026-12-24 07:06 UTC Test 7 of Sec. 7 made checkable
- rho_J = coefficient of R^(-2 g dl) in ln det. F_J + rho_J is independent of the regulator (checked: <= 2.8e-10 for J >= J0, all fields). Change of the zeta-regularised sum of F_J (exact arithmetic): scalar 1/450, vector 1/225, tensor -106/225; hence d2 (second) = 10 (d2/6 - change) = 1577/240, -369/20, 69917/120. Found: 6.57083336, -18.4499999, 582.64166(1).
- text of test 7 now contains these steps.

### 2026-12-24 07:19 UTC Clean copy: tensor run for the electric tide reproduced
- g2_E_p from the clean copy: 908 s (6 workers), strings identical to the stored file for all 17 values of J.
- operators (FORM) running from the clean copy. The 46 loop-data files regenerated in scratch/clean_final3 were compared again: equal as JSON (bytes differ only by key order and timings).

### 2026-12-24 07:26 UTC Clean copies: last target, final state
- operators from the clean copy: exit 0, 409 s (I + II = 0 in all cases, both gauges). With this every target except partialwaves_full and partialwaves_reg2 has run from a clean copy; of their 26 runs s0_E_p, v1_B_m and g2_E_p were repeated with identical numbers. Sentence added to README.
- quick started on two fresh copies of the final state: scratch/clean5 (system Python) and scratch/clean6 (virtual environment with numpy 2.5.5, scipy 1.18.1, empty HOME, no FORM).

### 2026-12-24 07:31 UTC Final state checked in two environments; one more independent check started
- quick on two fresh copies of the final state: system Python 272 s, virtual environment (numpy 2.5.5, scipy 1.18.1, no FORM) 285 s, exit 0; outputs equal except timings and rounding (1e-13).
- Started: independent check of the vector and tensor modes with the tide (item 8 of Sec. 7 says that they were computed with one code only): rebuild h_mn(x) in Cartesian components from the radial solutions and insert it into -box h - 2 Riem h with separately written tensor calculus.

### 2026-12-24 07:39 UTC Independent substitution test of the vector and tensor modes: passes
- scratch/subst/pwsubst.py: from pwrun.py/pwlog.py only the radial coefficients and the definition of the tensor harmonics are used; the field is rebuilt in Cartesian components t, x, y, z and inserted into box v, box h + 2 Riem h, with metric (formulas printed in Sec. 7), Christoffel symbols, Riemann tensor and covariant derivatives written from scratch as truncated series in M, T (double precision). Orders T^0, T^1: all components at random points. Order T^2: summed over m and projected on J.
- J = 6, both tides, scalar, covector, tensor: relative residual <= 3.4e-13 at all orders M^0..3 T^0..2. Control: without the curvature term 6 % to 35 %.
- J = 1, 3 with the solutions singular at r = 0 and powers of ln r: <= 8e-13. J = 0, 2: my script used the wrong magnetic quantum number for the coupling to J' = 0; corrected.
- Regulated background (delta = 1/7): scalar J = 6 passes (7.8e-13). Full batch (J = 0..6, 10, 16; regulated J = 6, 16) running.

### 2026-12-24 07:47 UTC Substitution test, results so far
- Exact background: J = 0..6, scalar, covector, tensor, both tides, J <= 3 with the singular solutions: all pass, largest relative residual 6e-13 (tensor), control 0.12 to 1.5 for the tensor without the curvature term.
- Regulated background, delta = 1/7, J = 6: both regulators, both tides, tensor <= 8e-13, covector with -box + Ric <= 2e-12.
- Two corrections of my script (not of the code under test): 0/0 when an order vanishes identically (scalar s wave, magnetic tide); an absolute threshold that has to scale with r^J. Solid harmonics of the script agree with scipy to 2e-15.
- Installed as solution/code/partial_waves/pwsubst.py, target partialwaves_subst; J = 10, 16 running.

### 2026-12-24 07:52 UTC Item 9 of Sec. 7 installed
- solution.md (Sec. 7 items 8 and 9, Sec. 11 new row), README, INDEX, reproduce.sh (target partialwaves_subst), status.json. Statement covers what has been run: J = 0..6 exact background, J = 6 with both regulators, both tides, scalar/vector/tensor, residual < 1e-11.
- J = 10: scalar, vector, tensor (E) pass as well (<= 2e-13); J = 16 running.
- Own assertion on the control number replaced by "at least 1e5 times the residual" (for scalar and vector at J >= 10 a change of one M^3 T term of g_tt is only 1e-4 of the leading terms).

### 2026-12-24 08:11 UTC Substitution test complete for the exact background
- J = 0..6, 10, 16, both tides, scalar, vector, tensor on the exact background; J = 6 (both regulators) for all fields and J = 16 (first regulator) for scalar and vector on the regulated one: all pass. Largest relative residual: tensor 1e-12, scalar and vector 3e-11 (single-solution sectors in which the reference term is small at the chosen radius). Smallest control for the tensor (curvature term left out): 0.0028 (E, J = 16, parity -1).
- My first draft of item 9 said "below 1e-11" and "1 % or more"; both corrected after collecting all logs.
- Target partialwaves_subst from a clean copy (scratch/clean7): 54 of 54 cases ok, exit 0, 503 s with other jobs running.
- Regulated tensor at J = 16 (E, B) still running.

### 2026-12-24 08:14 UTC Substitution test: all cases complete
- Regulated background, J = 16, tensor: E <= 5e-13, B <= 5e-13 (control 3.5e-3 and larger). With this all 66 combinations (tide, field, J, background) have passed. Text of item 9, INDEX, README, status updated.

## 2026-12-24 08:25 UTC — second evaluation of the determinants (pwdetcheck.py)
- New script pwdetcheck.py: takes from the partial-wave code only the coefficients of the radial solutions (which pwsubst.py has checked by insertion) and evaluates S_J (J = 6) again with separate code for the summation, the matrix algebra, the m-sums and the R -> infinity constant.
- The FIRST version did not agree with the stored value (electric tide, vector: 338529 versus -1341.59). Two defects of the check itself: (a) it assigned the second-order terms through an intermediate j completely to J, while pwreg.combine (documented in its header) shares them equally between J and j ; the sum over J is the same, single S_J are not ; (b) R <= 100 with 46 radii was not enough for the fit (two fits differed by 6.5).
- With the documented definition and larger range: vector E -1341.593946456473 (stored -1341.593946456507, own fit error of the stored value 3.9e-11), vector B -47.3791535325751 (stored -47.37915353257532, 2.3e-13); scalar B -12.13346731896399 (mean of the two runs at delta = +-1e-8: -12.133467318964). No change of any result. Graviton running.

## 2026-12-24 08:47 UTC — second evaluation of the determinants: complete
- pwdetcheck.py extended to J = 0..5 (solutions singular at r = 0 enter; the numbers kappa that solve (12) are taken from pwbc.py, all products are formed anew). Vector and tensor, both tides, J = 0..6: all 28 values agree with the stored ones. Largest differences: tensor E 5.9e-10 (J = 6), tensor B 4.3e-13, vector E 5.9e-11, vector B 2.2e-13, i.e. the errors of the stored fits (the new fits, with fewer powers and smaller J-dependent terms, differ among themselves by 2e-13 or less).
- Tensor at J = 10 against the mean of the regulated runs at delta = +-1e-8 plus rho_J: E -14124.51109121333 (runs: -14124.51109121349), B -502.1176051172677 (runs: -502.1176051172664).
- Not evaluated by separate code: the solution of (12) itself, ln det v, and J > 6 other than the tensor at J = 10. No result changed. Installed: Sec. 7 item 10, row in Sec. 11, README, INDEX, target partialwaves_det, output in data/partial_waves/detcheck.txt.

## 2026-12-24 08:48 UTC — end of the run
- Correction to the previous entry: the two fits of pwdetcheck.py differ by at most 2.4e-13 (not "2e-13 or less"), and the remark in brackets on why they are better than the stored fits was not tested; disregard it.
- Installed script run from its final place with the default data path (vector, B, J = 6): ok, 32 s. reproduce.sh: syntax and target table ok; the target partialwaves_det was run in parts (same arguments), not as one command.
- Final state: solution/solution.md, README.md, status.json, solution/code (INDEX.md, reproduce.sh), solution/data. Claim: partial result. Nothing was published or uploaded.

## 2026-12-24 08:54 UTC — adversarial test of the weakest step: conditions (12) at r = 0
- Weakest step of the strict D=4 calculation = the solution of (12), so far tested only with the code that produced it. New script pwbccheck.py: fields I + K kappa and ghosts I + K kappa_g rebuilt in Cartesian components; F h and N zeta formed with the separately written Christoffel symbols of pwsubst.py; result expanded in ghosts / fields that obey the boundary conditions, order by order.
- Orders M^a T^0 and M^a T^1 (a <= 3), J <= 3, m = 0, 1, both tides, all 7 sectors: relative residual <= 4.3e-14. Control kappa = kappa_g = 0: fails in 6 of 7 sectors (E) and 5 of 7 (B), residuals 0.004 to 2.
- Not covered: the T^2 terms of kappa, kappa_g (only tests 1 to 3 of Sec. 7). Common to both codes: radial coefficients (checked by insertion, item 9), definition of the harmonics, and the ASSUMPTION which entries of kappa are allowed (locality, recoil).
- Installed: Sec. 7 item 11, row in Sec. 11, README, INDEX, status, target partialwaves_det, output data/partial_waves/bccheck.txt. No result changed.

## 2026-12-24 08:56 UTC — last minutes: the relation that the graviton does not obey
- The excess 16/15 (Sec. 10 of solution.md, "A relation that the graviton does not obey") cannot be excluded by data at s = 0, 1/2, 1. Lowest even polynomial that vanishes there: k s^2 (s^2-1)(4 s^2-1), k = 4/675 ; it would give 2/15 for spin 3/2 (exact arithmetic). Conjecture, not an explanation; the spin-3/2 loop was not computed. One sentence added.
- With the time left (about 6 minutes) no further attack on the open parts (finite constant, totals in the Unruh and Hartle-Hawking states, full amplitude) was possible; they stay open as listed in status.json.
- Correction: the passage is in Sec. 7 (not Sec. 10). pwbccheck.py run from its installed place, both tides: see next line. End of the run, 08:57 UTC.
- (E)
- (The line above was written before the electric run had finished.) Installed pwbccheck.py: B: largest residual 4.3e-14, ok ; E: largest residual 4.3e-14 boundary conditions: ok . 08:57 UTC, end.
- 09:02 UTC, sensitivity of pwbccheck.py (E, J=1, parity -): field terms kappa (recoil) changed by 0.1 % -> detected (residual 4e-3 instead of 6e-15). Ghost terms of the same sector scaled by 0.1 % -> no change of the residual ; probably they are zero there, NOT checked. No result changed.
