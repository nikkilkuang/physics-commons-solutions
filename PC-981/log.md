> **Note added during preparation of this submission.** Below is the raw work log of the autonomous run, unchanged. It records the work as it happened. It contains claims that were later corrected or dropped, among them Theorems 11–12, Corollaries 13–14 and the "correction" of the charge exponent, none of which is part of the submission (see proof.md, Part I §8). The current statements are those of proof.md.
> Timestamps: the clock times of the first entries (09:00–10:45Z) were guessed by the agent. Its entry "2026-12-23T09:46Z CORRECTION ON TIMESTAMPS" corrects them: that work happened between 09:00Z and 09:35Z. The entries dated 2026-12-24T06:42Z and 06:48Z were written at 06:41Z and 06:45Z, as the entry that follows them says. The "min left" figures in the stop-hook headers from 08:33Z on do not all match the timestamps, for example 21 min left at 08:46Z and 13 min left at 08:47Z.

---

# Work log: PC-981

- 2026-12-23T09:00:06Z start. Read task.md.
- 09:00-09:05Z Read RT (arXiv:1203.3766) fully; it proves existence only ("We do not study perturbations"). Read survey 2507.07636 secs II.C, III, VII.D-G and Kehle-Unger 2402.10190 sec 1.2/Remark 1.4.
- Literature search (arXiv API, INSPIRE refersto:recid:1094078 [30 citations] and recid:2944628 [35 citations]). First INSPIRE attempt with `refersto:arxiv:` syntax did not filter (25k hits) -> discarded, redone by recid.
  Nearest prior work found: Reiterer arXiv:1510.05310 (finite codimension stability, abstract); Glogic-Hilditch-Wallauch arXiv:2512.16623 (DSS wave-maps-type toy); Cicortas-Rodnianski arXiv:2612.15843 (2+1 critical collapse); Singh-Zheng/Zheng arXiv:2605.16095, 2605.16235 (CSS naked singularities).
- RT ancillary data downloaded (RefA.dat 207kB, RefAplusB.dat 129MB): certified background available.
- 09:10-09:20Z RT data converted to Bondi (explore/convert.py): Delta/2=1.72272620136 (RT certified 1.72272620111). Newton in y=x/X(tau) (explore/newton2.py): T=1.72282(N=64),1.7227305(N=80),1.7227256(N=100) -> RT value. First tries failed: overflow from extrapolated guess; N=40 gives wrong T=1.71787 (under-resolved).
- Singularities (AAA): Bernstein parameter 1.17-1.5 in y, but 1.8-2.4 in RT's xi. Decision: use null coordinate eta = 1-V/U, characteristics d eta/dS = mu(eta-1) exactly linear.
- Plan: evolution (Gronwall) approach. Linearized Bondi eq on complex convex domain D containing [0,1] in eta-plane; echo map compact; finite-rank approx + interval residuals -> certified spectrum; then stable manifold + scaling law.
- 09:22-09:35Z explore/lag.py: Newton in null gauge (x,H,mu). Odd time grid gave singular Jacobian (Nyquist null mode of antiperiodic H) -> use even M; Jacobian checked by finite differences. N=40,M=30,b=1.02: T-T_RT=2.6e-9, mu-mu_RT=1.1e-10. Continued to eta=1.5 (explore/cont.py).
- explore/mono.py (NON-RIGOROUS): half-echo multipliers -100.15346567, -5.59977380 (=-e^T, time-translation gauge), -1.00000008 (S-shift), +1 (phi const), 0.2141, 0.0502, 0.0104+-0.0053i ... same on eta<=1.02,1.2,1.5. gamma=0.3739607. Unweighted sup-norm Gronwall exponent int c dS = 12.74 -> C=3.4e5.
- 09:37Z explore/majorant.py: weighted-sup-norm growth constant (spectral radius of positive majorant) = 426 on eta<=1.02,1.2,1.5; plain sup norm of majorant 910.
- 09:45Z KEY REFORMULATION. State y=(q,H) on outgoing cone labelled by null label eta, q=r_eta/r_eta(eta=1), time s with d eta/ds=eta-1 along ingoing rays:
    q_s+(eta-1)q_eta=-2q(0)[kappa-kappa(1)]q ,  H_s+(eta-1)H_eta=2q(0) kappa Psi ,
    x=int_0^eta q, Hbar=(1/x)int Hq, Psi=H-Hbar, g=exp int Psi^2 q/x, gbar=(1/x)int gq, kappa=(g-gbar)/(2x).
  Autonomous + semilinear (no derivative loss) => analytic semiflow on analytic AND C^k spaces. DSS = periodic orbit up to H->-H, half period s0=2 pi mu. Scale sigma'/sigma=-(1+2q(0)kappa(1)).
  Expected multipliers of Pi=(q,-H)oPhi_{s0}: physical +100.15; e^{s0}=2.879 (relabelling of critical ray); 1 (flow); -1 (H+const); gauge e^{-(k-1)s0}=0.347,..; 0.214...
- 09:55Z explore/qh.py confirms (q,H) formulation: residual 2.5e-7 at N=40; scale law gives T=1.7227262037; multipliers of Pi: 100.1534657, 2.8791772 (=e^{s0}), 1, 1, -1, 0.3473213 (=e^{-s0}), -0.2141009, 0.1206302 (=e^{-2s0}), -0.05005, 0.04189. Second +1 = scaling q->cq (delta q(1) conserved; removed by q(1)=1). -1 = H+const (removed by quotient).
- 10:00Z explore/constC.py: crude Gronwall exponent for the coupled (q,H) system is useless for rigorous bounds: 31 (real line, best weight tried), 57 (semiminor .1), 109 (.15), 442 (.2). => do certified numerics on the SCALAR Bondi perturbation E=dH-H_r dr (exponent 12.7 on real line); coupled system is block triangular over it with explicit gauge part.
- 10:08Z explore/constS.py: scalar growth on ellipse [0,1.1]: semiminor 0: e^13.2 crude / 723 weighted; .05: e^14.9 / 1157; .10: e^23.8 / 4038; .15: e^58 / 4.9e4; .20: e^257 / 5e7. => use thin ellipse (.05-.1) + analytic weight.
- DESIGN: (A) high-precision background, residual <~1e-22, interval verified; (B) scalar linear evolution, a-posteriori residual * weighted Gronwall constant; tail via domain contraction phi_{-2pi}(D) cc D; (C) Newton-Kantorovich for DSS orbit; (D) eigenvalue count outside |z|=1/2; (E) transfer to C^k via semilinear (q,H) system, stable manifold, scaling law.
- 10:20Z explore/hires.py M=40 N=72 b=1.1: T-T_RT=1.0e-13, mu-mu_RT=-6e-15; H Chebyshev decay .66/order, Fourier ~1/17 per 4 harmonics.
- 10:30Z solution/code/background_newton.py: (x,phi,mu) system, float32 LU + ARB residuals. Test M=40,N=64: mu=0.168307078963449969613 (RT: 0.168307078963449969510...), diff 1e-19. Production runs (66,136),(80,168), b=21/20 started.
- 10:45Z float32 LU stalled at N=136 (|d|~1e-12, not converging) -> float64 LU: converges in 3 its. (66,136): mu=0.16830707896344996951013497904286, equal to RT's certified mu to all printed digits.
- 2026-12-23T09:46Z CORRECTION ON TIMESTAMPS: all clock times written above after the first line (09:05Z ... 10:45Z) were my estimates, not clock readings, and run ahead of the true time. According to file mtimes, everything above happened between 09:00Z and 09:35Z. From here on every entry uses `date -u`.
- 2026-12-23T09:46Z (80,168), b=21/20, float64 LU: |R| 1.5e-9 -> 8.8e-20 -> 4.6e-30 -> 2.4e-39 (collocation residual), 45 s. mu=0.16830707896344996951013497904286. (The older bg_80_168 file from the float32 run was overwritten by this one.)
- 2026-12-23T09:46Z solution/code/fc.py (ball arithmetic for Fourier-Chebyshev series with sup-norm error on a Bernstein ellipse) + test_fc.py: unit tests pass (errors <1e-57 at 200 bits).
- 2026-12-23T10:04Z background.py (two-grid Newton-GMRES in (q,H) variables; the (x,phi) version stalled because of the boundary derivative x_eta(S,0)): M=136,N=216,b=21/20: |R| 2.4e-60 (collocation), mu=0.168307078963449969510134979042857420721001991 (RT: ...8574207210...). 83 s. data/bgqH_136_216.txt
- certify_background.py first run (N=232): works; 1/q and g decay slower (zeros of x/eta in complex plane, Bernstein param ~1.46), so degree ~480 needed for residual ~1e-44 on ellipse with semi-minor .085.
- explore/wopt.py: Gronwall exponent in weighted sup norm with analytic weight exp(p(eta)), p cubic and independent of S: semi-minor .05: 7.74 (C=2289), .08: 8.46 (C=4716), .10: 9.38; crude (no weight) 14.7/18.5/23.5.
- explore/proto.py (float): resolvent norm of half-echo map on |z|=1/2: 1.3e3 (semi .05), 4.8e2 (semi .08). => accuracy 1e-5 of monodromy operator suffices.
- 2026-12-23T10:23Z fc.py: two ball-arithmetic traps found and fixed (division recursion and three-term Chebyshev recursion both blow up like 2.41^n in ball radii) -> closed forms. Quotients (phi_x, kappa) now certified by their defect.
- growth.py (step B): cell bounds with plain balls useless (exponent 51); reformulated kernel without cancelling logs + Taylor models + graded cells: per-cell bound within 4-8% of midpoint value. Target exponent ~8.7-9.
- certify_residual.py (step A2): slice-wise residual on S-nodes + strip argument. First run: H-residual 5e-29 because coefficient noise (1e-59) times rho^400; rerunning background with 275 bits.
- 2026-12-23T10:29Z background M=136,N=400,275 bits: Newton step 2.6e-71 (data/bgqH_136_400.txt, 247 s); older bg files removed (superseded, produced by me). New modules: slices.py (1-d ball arithmetic at fixed S), certify_residual.py (A2), kmatrix.py (C1), evolve.py (C2, tested with float prototype matrices: 26 s, rounding part of residual <3e-10). Production pipeline A2 -> B -> C1 started.

### 2026-12-23T10:42Z
- Final background M=208,N=352 (275 bits): Newton |d|=8.6e-79, 288 s. mu=0.168307078963449969510134979042857420721001991... (all RT digits reproduced).
- certify_background.py (K=60,N=260, semi .085, strip 1/2) rerun on it -> data/background_cert.{npz,json,log}.
- certify_residual.py 481 nodes N=480 300 bits: q 3.60e-43, H 8.61e-40, phi_x err 3.6e-55, aliasing 1.7e-54 => sup_{RxD1}|r| <= 5.072e-39 (92 s, 5 procs).
- Re-derived the forced linearised system by hand (covariance argument), incl. exact r-terms:
  L(delta)=f+rho, rho_H=a' r_H+a r_{H,s}+b~ r_{H,eta}; rho_q=(a'-c+b~_eta) r_q+b~ r_{q,eta}+a r_{q,s}-q b~(1) r_{q,eta}(1). To be checked numerically (verify_structure.py).
- Test K-matrix (NR=480) still running for the end-to-end test of evolve.py.

### 2026-12-23T11:00Z
- verify_structure.py: triangular structure identities incl. exact r-terms hold to 1e-12 (H) / 1e-9 (q) for random non-solutions. PASS.
- Certified growth exponent at (NS,Nv)=(768,160), semi .08: int c <= 8.9317 (midpoint 8.486), 184 s on 4 procs.
- evolve.py: uniform panels gave column errors 355 (time truncation of high Chebyshev modes near S=0) -> graded panels 1,1,2,4,8,16,16,16,32,...: eps=9.1e-5 (tail 2.8e-6 for Nc=360). Then moved residual evaluation to 80-bit arithmetic (rounding bound was dominant).
- END-TO-END TEST (background 136x400, kmatrix NR=480 M=199, 797 s): spectrum.py: sup_{|z|=1/2}|(z-S_a)^-1| <= 1567, eps*sup=0.143<1 => exactly 4 eigenvalues of S_B with |z|>1/2 (certified for the operator with background y_a). lambda_1 in -100.15347 +- 9.1e-4.
- Lesson: BLAS threads + several jobs on the 6-CPU quota thrash badly; run with OPENBLAS_NUM_THREADS=1 where possible. background.py 296x560 needs 7.8 GB RAM (limit 12 GB): do not run other large jobs next to it.
- Higher precision background (296,560), 380 bits running for the existence step (crude constants K2 up to 1e25 need residual <=1e-60).

### 2026-12-23T11:09Z
- verify_einstein.py (sympy): Bondi reduction of Ric=2dphi^2 -> Christodoulou equation verified, incl. supplementary uu equation (r^2 E_uu constant). PASS.
- independent_evolution.py (RK4/splines in (u,r), no shared discretisation): echo property max error 2.1e-7 (n=400), 3.1e-8 (n=800); power iteration of the half-echo map: -100.17446 after 5 iterations with ratio ~0.056 -> consistent with -100.15347.
- existence.py (constants of Newton-Kantorovich, all from certified sup norms): with crude constants K2=2.9e26, L=1.1e16 => need residual <~1e-70. Rewrote background.py matrix-free (old version stored 4MN^2+2MN^2 dense blocks, 7.8 GB); running 384x736, 480 bits (83 s/iteration).
- certify_background.py: products now use truncations (K<=100,N<=320) with tracked error; identical bounds on the 208x352 background.

### 2026-12-23T11:30Z
- certify_residual.py extended: T_a = 1.72272620111391067498575597278819186222103 +- 5.8e-42 (208x352 background): agrees with all RT digits of Delta/2.
- eigenmode.py (new): Newton-GMRES for the growing mode in 120-bit test (64x110): lambda_1=100.15346556405219474754501591238290 (not yet certified).
- Exploration "fate": perturbing along the growing mode: one sign -> 2m/r -> 1 (collapse) within <1 half echo after amplitude 0.01, other sign -> dispersal. Christodoulou's 1991 annulus criterion only reached ratio ~0.45 when 2m/r~0.7, so direct detection of q<0 is preferable.
- Exploration: logarithmic norm of the coupled (q,H) linearisation on the REAL interval [0,1.05] with cubic weights: only ~10.0 per half echo (complex domain estimates were 31-442). => validated integration along the unstable manifold looks feasible. Plan (extension): prove that data on one side of the threshold manifold form trapped surfaces and on the other side disperse.
- First full draft of solution/solution.md (theory, sections 0-7) written; numbers still placeholders.
- 11:49Z final background bgqH_384_736 saved (24 Newton its, |R|=1.7e-137, |d|=1.1e-137, 2585 s). existence.py corrected: residual for mu != mu_a now contains (1-mu/mu_a)y_s, mu interval restricted to 4*K_e*eps, explicit check D_0 c D'. Started certify_background + eigenmode solve on it.
- 12:0xZ certify_background on 384x736 first FAILED (phi_x error 9.3): reason = 150-bit DFT noise 1e-46 in high harmonics times e^{|j|/4}. Fixed: exact polynomials now always DEFINED by the 480-bit computation (certify_background.approx), all scripts use the same object. Rerun OK (228 s): same constants as before.
- eigenmode solve on final background (160x260, 260 bit): lambda_1 = 100.15346556405219474754501591237610228890... (uncertified), 38 s.
- certify_residual started: 801 nodes, N=800, 480 bit, 5 procs.
- EXTENSION exploration (explore/unst.py, ends.py, mts.py, cpath.py, maj.py; float only): unstable manifold as power series in amplitude A (|A|<=0.4, 40 orders, 22 harmonics, 80 Chebyshev modes => ~1e-10). Collapse for A<0, dispersal for A>0. Along ingoing rays dy/dln r = 1-(1+f^2)y, y=1-2m/r, f=dphi/dln r: y(1+f^2)<1 on some ray in every phase already at A=-0.4. Error growth: with S-periodic weights exponent per half echo 7.4 at A=0 (< 2 ln lambda_1=9.21), 7.0-7.3 for A>0; from A=0.4 to dispersal (A~100) total exponent 7-8; on the collapse side pointwise majorants in the gauge sigma'=-sigma grow only by 10-100 up to A=-0.65.
  => plan: rigorous integration in double precision with a-priori rounding bounds, then analytic lemmas for trapped surface / small data.
- 12:04Z certify_residual: sup_{R x D1}|r| <= 2.023e-80 (418 s); T_a=1.722726201113910674985755972788191862221034588057810886347884035705403(+-2.9e-70). run_pipeline.sh started (growth, kmatrix, evolve, spectrum, existence, eigenmode).

### 2026-12-23T12:30Z
- run_pipeline.sh: growth OK (exponent 8.932), kmatrix OK (d_op 3.6e-15, round 7.6e-16, drop 7e-15 at n=360), evolve OK (|S_B-S_a| <= 3.53e-6), spectrum OK: exactly 4 eigenvalues of S_B outside |z|=1/2 (-100.1534655641 +- 3.6e-5, -5.5997737835 +- 1.6e-4, 1 +- 4.2e-5, -1 +- 9.4e-4), existence OK: 2 L K2^2 eps = 2.12e-10 < 1; |y_*-y_a| <= 6.9e-53, |mu_*-mu_a| <= 4.2e-57; T_* = T_a +- 2.6e-47; transfer to the exact solution: product 6.4e-17 < 1.
- eigenmode certify (401 480 300 5) running.
- fate.py: past() bug fixed (scaling 1e-15); mesh (m=8,n=200) gives exponent ~12 per half echo (need < 9.21), finer meshes being tested.

### 2026-12-23T12:30Z
- PIPELINE COMPLETE (12:30Z). eigenmode certify: residual at nodes 2.8e-25, sup <= 1.6e-24; for the exact background |lambda_1 - lam| <= 5.9e-8:
  lambda_1 = 100.1534656 +- 9.5e-8, gamma = T/ln lambda_1 = 0.3739607160 +- 6.1e-11, ln lambda_1 = 4.606703665 +- 8.4e-10, Delta = 3.44545240222782134997151194557638...
- Main theorem (existence, exactly one growing physical mode, C^1 codim-1 threshold manifold with attraction inside, universal scaling with log-periodic modulation) now has all certified inputs. Next: fill numbers into solution.md, README; then extension (which side collapses / disperses).

### 2026-12-23T12:34Z
- solution.md: certified numbers inserted, section 3 corrected (mu-interval, r contains (1-mu/mu_a)y_s), interim sections 8/9, references. README.md written (main theorem). Deliverables are now valid for the main theorem.
- Continuing extension (fate theorem). Idea for a further step (phase 2): exterior region + asymptotically flat data (global dispersal on one side) by a second label patch zeta=ln(eta-1), where D=d_s+d_zeta.

### 2026-12-23T12:41Z
- fate.py past(): infinite-past contraction CLOSES (test residuals): m=16 phase cells/panel, n=400 label cells: ln(theta)=8.748 < 2 ln(lambda_1)=9.213; majorant at |A|=A_c=A1/lambda_1: q 2.2e-9, H 3.6e-9, H_eta 2.6e-7. (115 s single core)
- Exterior exploration (explore/exterior.py, float): at label b of the DSS solution |Psi|<=.39, x|h_x|<=.18, 2m/r<=.30; decays fast outward (2m/r ~3e-5, x h_x ~3e-3 at eta~86). => plan phase 2: asymptotically flat data and global dispersal on the side A>0 via an analytic lemma (scale-invariant small data on a full cone).

### 2026-12-23T13:03Z
- fate.py main orbit runs implemented (stage A from |A|=A_c, stage N to collapse). First test: errors ~1e-4 at A=-.4, ~1e-2 near collapse; last steps did not close (interval widths). Cause of the size: eps ~1e-7 from double-precision noise in the polynomials p,g,k. Now computed with 80-bit arithmetic (auxpoly, own degrees): eps_q ~1e-9, worst panel 5e-7 (before 2e-4).

### 2026-12-23T14:03Z
- manifold.py: auxiliary polynomials in 80-bit; stage N now on adaptive boxes in (S0,t) (needed because the trapping time depends strongly on the phase). Collapse side: 555 boxes, end criterion value <=.08 at all phases; dispersal side: 280 boxes up to t=1.6*2pi.
- ends.py: rigorous end criterion (marginally trapped sphere on an ingoing ray, bootstrap lemma). Passes on all 113 final phase intervals with zero error and with errors (q,H,p,H_eta) = (1e-4,3e-4,.02,.03). First versions failed: (i) crude sup bounds for the lapse ratio, replaced by the flux formula; (ii) label mesh too coarse, now 3200 cells without kernels.
- verify_ends.py: identities (E1)-(E8) (Einstein equations in double null form, Raychaudhuri, evolution of h_r) verified with sympy.
- residual runs for the new boxes started (run_fate_data.sh). An earlier residual run hung because 6 workers exceeded the 12 GB memory limit; chunk size reduced.

### 2026-12-23T14:59Z
- Rigorous residuals of stage N complete (collapse: 555 boxes eps_q<=1.3e-5, eps_H<=3.1e-4 near the very end, median 2e-7/1.6e-6; dispersal: 280 boxes eps_q<=2.3e-9, eps_H<=1.4e-8).
- fate.py: first runs failed near collapse. Causes found: (i) interval widths of g=exp(int..) and kappa accumulate over the label cells -> now intersected with enclosures of the polynomials for g,kappa,gbar (certified errors) plus tube effect; (ii) at least 8 steps per box; (iii) bound of the phi_x error by H_eta only -> now also through H (delta Psi/x) away from the centre: error of phi_x drops from 1.4 to .02. Hard phase cells k=50,60 now reach the trapped-surface criterion even on the coarsest level.
- correction.py (new): exact eigenfunction against the polynomial one. By-product: resolvent on the circle |z+100.15|=60 gives lambda_1 = 100.1534655640522 +- 1.1e-14, gamma = 0.37396071601257408 +- 6e-18 (previous enclosure: +- 9.5e-8).
- extension 2 (asymptotically flat data): exterior.py (rigorous majorants of r|h_r|, |Psi|, 2m/r outside label b), dispersal.py (global existence lemma, admissible N0 up to ~.37). Literature opened: Dafermos gr-qc/0403032 (Theorem 1: a trapped surface implies complete null infinity and an event horizon, assumptions A'-Sigma T'), Dafermos gr-qc/0403033 (extension principle for scalar fields).

## 2026-12-23 15:14 UTC
- `verify_majorant.py` written (net kernels against complex-step derivative of the independent spectral operator: first-order convergence, relative differences <4e-3 at n=800; 120 random finite perturbations: true change / bound <= 0.89): PASS.
- Hard phase range k=40..75 (step 2) of the collapse run (without corrections): all cells pass, levels [14,6,4]; end criterion holds with t/2pi in [.1207,.1319] (`/tmp/fate_neg.log`).
- `correction.py` finished: differences between exact and polynomial orders 0,1 are tiny (q 1.4e-10, H 5e-12, H_eta 5e-9) but the resulting residual corrections were useless (q 1e-2, H 3e-2): product of global sup norms. Fixes: (a) resolvent on X_D' via R(z)=1/z+R(z)|_{X_D} S/z, bound (1+Gamma*Rb)/|z| instead of Gamma^2 Rb/|z|^2; (b) profiles in eta of |q|,|p|,|g|,|kappa|,|H_eta|,|a0| on |A|=A1 (new key `cells` of manifold_A_res.json). Stage A residual rerun with finer grid (2.2,2.2,2.2).

## 2026-12-23 15:21 UTC
- Self-review of `ends.py` (Lemma on trapped spheres) found an error: the lower bound of 2m/r at later times used 2m>=2m0-r F^2 tau/2 (wrong by a factor >=2). Replaced by the ODE bound from (E2): o=2m/r satisfies do/d(-ln r)=(1+f^2)o-f^2, so o>=o0 if o0>=F^2/(1+F^2), else o>=eq-(eq-o0)(r0/r)^(1+F^2). Closing inequalities now strict (continuity argument). Criterion ray restricted to labels <=1 (needed for the mass law on the ray eta=1). Re-evaluation on the 24 stored cells of the hard range: all OK (tz/tau<=.985).
- Self-review of `exterior.py`: the start-up run used critical edge data (A=0) only, but must cover all |A|<=A1/lambda_1 (orbits before the recorded last na+1 half echoes). New function cells0 (hull over amplitudes).
- `correction.py` with sharper resolvent bound: lambda_1=100.1534655640521947475450(+-2.3e-23), ln lambda_1=4.606703665248051404180049(+-4.2e-25), gamma=0.37396071601257407866513171(+-7.8e-27); replacement of orders 0,1: |Dq|<=2.6e-12, |DH|<=1.1e-12, |DH_eta|<=3.6e-9; residual corrections 5.8e-9, 8.9e-9, 1.6e-7 (json dump failed because of a shadowed variable; rerun).
- Started: full collapse run `fate.py ... - ` (256 phase cells) -> data/fate_neg.*

## 2026-12-23 15:45 UTC
- Collapse run 1 (old stage A, corrections 5.8e-9/8.9e-9): phases k=0..~100 of 256 all OK, then stopped on purpose (superseded).
- `correction.py patch` + `manifold.py P`: orders 0,1 of the stage A polynomials replaced by the correctly rounded exact ones (largest coefficient change 1.9e-13) so that the crude correction term becomes negligible. All dependent data are regenerated by the new `run_fate_data.sh` (complete extension pipeline).
- `fate.py`: tube test now strict (no 1e-9 tolerance); recorded edge radii of the past rescaled to |A|<=A_c.
- `independent_fate.py` (finite differences for (CE) in (u,r), no common code with manifold.py): end states of stage N agree: side + (t=1.6*2pi) |dh|<=9e-12, |dy|<=1.5e-12; side - (just before collapse, r_b|h_r| up to 370) |dh|<=3e-3, |dy|<=3e-5 with n=2000.
- `exterior.py startup` tested with |A|<=A_c: start phases 0, 1/2: rays older than 5 half echoes n<=.306, |Psi|<=.288, 2m/r<=.086 (nu=.32 will be used); all rays n<=.403, |Psi|<=.399, 2m/r<=.302.
- Float check for a new corollary (peak curvature on the dispersing side): max_t |h_r(u,0)|>=33.4/sigma_0 before the last cone, <=Nm/(kappa r_b)=23.6/sigma_0 afterwards -> `peak.py`.
- Dafermos gr-qc/0403032 re-read: Lemma 3 gives r<=2M_f on the event horizon, so the final Bondi mass is >= the mass of the first marginally trapped sphere.

### 2026-12-23T15:59Z – audit of the main-theorem code
- Extension pipeline: correction.json done (corr q/H/H_eta 4.9e-10 / 7.4e-10 / 1.3e-8), manifold_N± computed, residual of N− running.
- Read growth.py, kmatrix.py, evolve.py, spectrum.py, existence.py, eigenmode.py against solution.md §§2–4 (all formulas re-derived by hand). Findings:
  (a) evolve.py: the 80-bit matrices T_m(t_q), T_m'(t_q) came from numpy recurrences; new check verify_rounding.py shows errors up to 59u resp. 3860u m^2, more than the allowance 32u. Fixed: computed exactly in ball arithmetic and rounded (cheb_exact).
  (b) growth.py: the float64 Clenshaw rounding is now bounded a priori (<=6.2e-11, was assumed 1e-13*norm) and added to the error radii, plus a margin 1e-6 in c(S).
  (c) spectrum.py: formula for the unused constants E2,d2 of the bordered operator corrected (E2=bE2+bE1*pert/(1-pert)).
  None of this changes a statement (criteria have margins >=1e2), but all numbers from growth.npz on are being recomputed (old ones in data/prev). run_fate_data.sh stopped (its running child kept) so that the fate runs start with the new correction.json.

### 2026-12-23T16:19Z – chain recomputed with the corrected rounding allowances
- growth (exponent 8.9317), evolve (eps 3.531e-6), spectrum (count 4, eps*sup 5.5e-3), existence (2LK^2eps 2.1e-10), eigenmode: all constants agree with the previous run to <1e-4 relative; only E2,d2 (unused) changed. correction.py running again.
- fc.py, slices.py, certify_background.py, certify_residual.py re-read line by line: no error found.
- New Lemma 9.3 (far region) replaces a sketchy argument in the proof of Theorem 6(c). Formulas of Lemma 8.2 (K3, hat g, C3) corrected in the text (the code was right).
- independent_scaling.py (float64, characteristics, no shared formulas): Y(-A1,S0) collapses and Y(+A1,S0) disperses for 32 phases; T=1.72272620; family A p_*=-0.010108373456175. Families still running.

### 2026-12-23T16:34Z – audit of the extension code before the final runs
Read manifold_residual.py, majorant.py, fate.py, ends.py, exterior.py, dispersal.py, peak.py line by line against §8–9. Findings, all fixed before the runs start:
- manifold_residual.py: lower bound of |g| between eta-nodes for complex A used min of the end values; the chord can come closer to 0. Now sqrt(m^2-(d/2)^2). Stage A residual + correction.py recomputed (chain2).
- majorant.py: entry (0,0) of R2=int(2pqHb/x-p^2q) lacked the regular part p^2 q (tiny). Added.
- fate.py: remesh() used a -3e-13 tolerance (shrinking); now enlarging by 1e-13. The float64 rounding allowance (1e-13+4e-14*norm) was not a priori sufficient (verify: worst-case ratio up to 23 for H_eta); replaced by an a priori Clenshaw bound (function rnd, <=2.4e-10; true errors 100x smaller, verify_rounding.py).
- peak.py: rounding allowance enlarged.
- Text: x_b exceeds the light-cone radius by 16.5% (not 5%, that is the label); normalisation sigma_*(0) in §6 corrected; verify_class.py: r|h_r|=0.1742004 at x_b, u=-1 (certified) so the class U_AF of Theorem 6 is non-empty.
- independent_scaling.py: first version compared runs on different grids (p_* differs by the discretisation error); now p_* is bisected on the grid used for the scan. Running.

## 2026-12-23 16:46 UTC
- correction.py recomputed with the new stage A residual file: corr (4.922e-10, 7.435e-10, 1.257e-8), lambda_1, gamma unchanged to all printed digits.
- Test of the corrected fate.py on the four cells k=0,45,58,130 (incl. the hardest): all OK, sup error at |A|=A1 (5.5e-7,1.3e-6,4.0e-5), at the end (2.6e-3,8.7e-2,7.2); end criterion satisfied.
- independent_scaling.py: the family test was wrong (slope 1.34): the bisection used only the rays up to N, so it located the parameter at which N itself grazes the singularity instead of p_*. To be rewritten: bisection with rays outside N, N tracked as an interior ray, outer rays dropped when trapped. Old run killed.
- Started run_fate_data.sh (final certified extension runs: fate -, fate +, exterior start, exterior orbit, dispersal, peak, checks).

## 2026-12-23 17:16 UTC
- **fate.py, side A<0 (collapse), final run: ALL CELLS OK** (265 S0-cells, levels [248,15,2,0], no gaps; 1778 s). sup error at |A|=A1: q 5.64e-7, H 1.26e-6, H_eta 4.11e-5; at the end 2.60e-3, 8.73e-2, 7.24. End criterion (Lemma 8.2) verified on 1056 S0-cells, t/2pi in [.1110,.1384], tz/tau<=.998. fate_pos started 17:15:46.
- New certified fact (transversality.py -> data/transversality.json): Dd(h_*)F for explicit directions. F=h_*: -2.2860 +- 4.6e-5 (so increasing the amplitude leads to the trapped side); F=xi: .09004(+-2.6e-6), xi^2: .01131, xi^3: .00104, xi^4: 4.5e-5; F=1: 0 +- 4.9e-6 (symmetry check). Gives a corollary for amplitude families p*h_0. Float table of the window function W with Dd(h_*)F=int W dF.
- independent_threshold.py: threshold shift of h_*+delta f2+p f1 measured by bisection with the independent evolution code against the functional: family A predicted -0.336934, measured -0.336934 (rel. diff 1.1e-6). Families B, C running.
- independent_scaling.py: two bugs of the test fixed (stopping rule when an interior ray is trapped first; overflow guard ln g<9 too small, gb on N reaches 1e2 near collapse). Running (family A: scale 1e-7 reached).

## 2026-12-23 17:35 UTC
- **New certified result (modulation.py -> data/modulation.json): the periodic function of the mass law is not constant**, max varpi - min varpi >= 0.0917 (float value 0.124). Enclosures of varpi at 256 phases from the last cones of fate_neg.pkl: r(v1)e^{-tz} <= r_N <= r(1)(1-y(1)), plus the scale ln sigma from Gauss-Legendre quadrature of B kappa_1 along the orbits (error 1.9e-5). Largest lower bound -2.7699 (k=228), smallest upper bound -2.8616 (k=67).
- independent_scaling.py: the universal curves lacked the scale shift a_1 of the orbit (section 7); added (side C a_1 in [-.208,-.152]). Restarted.
- summary.py (quick re-test of all stored certificates), run_checks.sh written; run_fate_data.sh replaced (by mv, the running instance keeps the old file) with the steps transversality; section 2.5 table extended; README rewritten (interim claim).
- Text: Corollary 7 (amplitude families), Corollary 8 (Cauchy data, Schwarzschild outside a ball) with proofs in _end.md.

## 2026-12-23 17:52 UTC
- independent_threshold.py finished: families A, B, C: predicted/measured dp_*/d delta agree to 9e-7, <1e-6, 1.5e-6; sides of collapse as predicted.
- independent_scaling.py, family A (n=1200, c=.01): masses follow the universal curve to 7e-3 for 1e-9<|p-p_*|<1e-2 (slope with the periodic part removed .3752). Peak curvature side was noisy (dev up to .7): cause: extrapolation to the centre over a gap of ~16 grid spacings. Fixed (wider stencil); convergence test: ln M stable to 1e-4, universal data to 1e-5. Restarted with n=600, c=.005.
- Correction in the text: the proof of Corollary 8 (Cauchy data) used that cone data with compactly supported h_r are Schwarzschild far out; wrong (phi=h_inf+C/r, radiation). New proof: cut-off at large radius R_1 and exterior strip estimate.
- fate_pos: 99 of 256 phase cells done, all OK so far.

## 2026-12-23 18:12 UTC – second line-by-line review; new independent test of F8
- fate_pos run: k=160/256, all phase cells OK so far (levels [0] only). independent_scaling.py: universal curves done, family A in its first iteration.
- Re-derived by hand (fresh): (E1)-(E8), Lemma 8.2 with (8.8), (C1)-(C4), Lemma 9.1, (9.1),(9.2), Lemma 9.2, incompleteness argument in Theorem 6(c). No error found. Re-read majorant.py, fate.py, ends.py, exterior.py, dispersal.py, peak.py line by line against the formulas of the text. Findings:
  1. Lemma 8.2: the text has K3=K1(v_*)+A^2 r1 r_* g/4, the code uses the slightly smaller (also valid) K1(v_*)+A^2 r1 r_* g/4*min(1,lambda(v_*)) (lambda is increasing in v). Text to be adapted.
  2. fate.py, StageA.enclose: when a step crosses an S-panel boundary the hull is formed from the polynomials of two panels; the jump between them (<=6.2e-15 q, 1.8e-14 H, 6.7e-13 H_eta) must be covered by the slack between the majorant and the tube radius. Stored majorants are >=40 times larger than the jumps and the tubes are 1.5 times the majorants, so this holds with a wide margin, but the program does not check it. To do: add the check to fate.py and re-run at the end.
- New script code/verify_residuals.py: evaluates the residual LY-mu N(Y) of the stored polynomials in long double at random points with functionals computed by composite Gauss-Legendre quadrature (no use of the stored p,g,kappa). First version had a wrong factor in the n=0 row of the integration matrix (reported FAIL with ratios 1e9, i.e. residuals O(1)); fixed. Result with 3000 points x 820 labels per stage and side: largest |residual|/(certified bound) = stage A (.183,.242,.142), N+ (.661,.473,.109), N- (.493,.296,.088): OK.

## 2026-12-23 18:36 UTC – independent checks: exterior bounds, family A
- New script code/independent_exterior.py (float): evolves (CE) including the exterior region (exterior profiles n=r h_r: +.179, -.179, .179 cos(3l), 0) from 2 half-echoes before |A|=A1 to dispersal/collapse. First version with m=3 half-echoes and 200 rays per e-fold was useless for S0/2pi>=.375 (discretisation error x lam^3 changes the amplitude, a_1=.24 instead of <=.093, side flipped at S0/2pi=.5; endless loop) -> m=2, 300 rays per e-fold, guard for the wrong side. Results (data/independent_exterior.log), 8 phases x 4 profiles, side +: sup over r>=r_b of r|h_r| <=.222, |Psi|<=.398, 2m/r<=.296; last cone: N0=sup(r+.15r_b)|h_r|<=.177; a_1 in [.075,.092] as in independent_scaling.py; afterwards r|h_r| falls below .02. Side -: 2m/r=.99 reached at r=.98-1.05 r_N in all cases.
- independent_scaling.py, family A finished: p_*=-0.0101069800387175; side C: |ln M-(universal law)| <=6.5e-3 (41 values 1e-2...1e-10), slope with periodic part removed .37355; side D: deviation <=3.9e-4 for |p-p_*|<1e-4 (<=2e-3 at 1e-2), slope .373961 (gamma .373961).
- Prepared (in /tmp/rev/new) a revised fate.py which adds the jumps between neighbouring S-panels (q 6.2e-15, H 1.8e-14, H_eta 6.7e-13, phi_x 1.4e-11) to the enclosures; to be used in a complete re-run after the present pipeline has finished.

## 2026-12-23 18:39 UTC – F10, side A>0 complete
- fate_pos.log: 256 S0-cells (all at level 0), "ALL CELLS OK", no gaps; sup errors at |A|=A1: q 5.05e-8, H 1.12e-7, H_eta 3.20e-6; at t=1.6*2pi: q 3.26e-7, H 5.05e-7, H_eta 9.04e-5 (5021 s).
- exterior.py startup started 18:39:28.

## 2026-12-23 19:00 UTC – F12 certified
- exterior_start.log: edge data with |A|<=A1/lam, 1024 start phases, exterior data r|h_r|<=.18: at all times r|h_r|<=.4033, |Psi|<=.3989, 2m/r<=.3021; rays older than 5 half-echoes: .3075, .2888, .0860 (nu=.32, nu^2=.1024): OK (1235 s). exterior_pos started 19:00:03.
- Text error found and corrected: Lemma 9.3 used (B) (nu=.32) also during the first five half-echoes for the rays present at u=-1, where only |Psi|<=1/2, y>=1/2 is known. New proof: r_b is bounded below there, exponent nu^2 replaced by 1/4.

## 2026-12-23 19:20 UTC – F13 restarted; independent scaling test without free parameters
- exterior.py orbit stopped at 19:16 with "BadZipFile: Overlapped entries": the lazily read npz file was opened before the fork, so the workers shared one file position (technical, no wrong numbers: the zip CRC check catches it). Fixed (every process opens the file itself); restarted via the new run_fate_data.sh (now with F18 and verify_residuals.py) at 19:21.
- independent_scaling.py (first version) finished: family B p_*=0.0398868970863933, side C deviation <=2e-3, slope .3737..; side D <=5.5e-4, slope .373960. Float curve varpi lies inside the certified enclosures of F17 at all 256 phases (margins >=.002); varpi~ in [-3.3729,-3.0808].
- NEW TEST: the fitted constants are predicted by the certified functional: c'=ln|Dd(h_*)f1| mod ln lambda_1, c=gamma ln|Dd(h_*)f1| to first order. Family B: predicted c=-1.2677, c'=1.2169; fitted -1.2672/-1.2677, 1.2162/1.2162 (mass/peak side). Family A: predicted -1.2692, 1.2129; fitted -1.2677/-1.2696, 1.2047/1.2116.
- Sampling flaw: 41 values of |p-p_*| in ratio 10^.2 hit only 10 phases (lambda_1~100.15). New version of the script: 44 and 47 values, comparison with predicted constants. With it side D of family A shows deviations up to 7e-3 near the corners of varpi~ (sup over u of |h_r| switches between maxima): 32 phases are too few for the interpolation there -> use 128 phases.

## 2026-12-23 19:42 UTC – F13, F14, F15 certified: the chain for Theorem 6 is complete
- exterior_pos.log: 1024 orbit cells: r|h_r|<=.3696, |Psi|<=.3983, 2m/r<=.2990 outside label b at all times; rays older than 5 half-echoes .2755, .2655, .0747 (nu=.32) OK; at the end r|h_r|<=.3200 (1266 s).
- dispersal.log: L0=.15 r_b: N0<=.3683 (inside .1377, outside .3683); Nm=.4383; closing condition .4348<Nm; second weight .233<1: OK. Largest admissible N0 about .395.
- peak.log: max|h_r(u,0)| up to the last cone >=32.823, afterwards <=23.922: OK.
- independent_scaling.py (44/47 values, no fit, constants predicted by the certified functional): family B: mass law <=2.0e-3, peak law <=7.5e-4 for 1e-10<=|p-p_*|<=1e-4; slopes with periodic part removed .373866, .373962. Family A: 8.1e-3, 6.8e-3 (the latter near a corner of varpi~, interpolation with 32 phases).

## 2026-12-23 19:45 UTC – F18 certified; complete re-run started
- modulation_peak.log: k=56: 33.1421<=P<=33.7269, varpi~ in [-3.08977,-3.07225]; k=184: 46.3257<=P<=47.2543, varpi~ in [-3.38288,-3.36299]; max-min >= .2732: OK. All facts F1-F18 hold with the present data.
- /workspace/rerun: all certified steps F1-F18 (and the approximations of the unstable manifold) are recomputed from bgqH_384_736.txt with the final code (fate.py with panel jumps in the enclosures; exterior.py with one file handle per process). Expected duration about 6 h.

## 2026-12-23 19:57 UTC – solution.md: complete version (Theorems 1-6, Corollaries 7, 8, Prop. 9.4)
- Assembled from the parts (moved to tmp_old/parts; old version tmp_old/solution_v1.md). Figure data/modulation.png (figure_modulation.py).
- independent_scaling.py with 128 phases: varpi in [-2.8642,-2.7403], varpi~ in [-3.3734,-3.0807]; inside the certified enclosures F17 (256/256 phases) and F18. Families without fit (c, c' predicted from Dd(h_*)f1), |p-p_*|<=1e-4: A mass 8.1e-3, A peak 8.8e-4, B mass 2.0e-3, B peak 3.6e-4; slopes with periodic part removed .37355, .373969, .37387, .373965 (gamma .373961).
- First complete pass of run_fate_data.sh finished 19:49Z: summary.py "ALL INEQUALITIES HOLD", verify_residuals/majorant/class/rounding OK.

## 2026-12-23 20:10 UTC – referee reading finished; README/status final wording
- Read solution.md lines 246-730 as a referee: no error found (constants of section 3, Lemmas 4.1, 4.2, 5.1, Props 5.2, 6.1, Theorem 3-6 logic re-checked).
- README.md and status.json: claim now 'full solution' of the (local) problem as posed; interim wording removed. Re-run continues in /workspace/rerun.
- Next: study whether an upper bound / scaling law for the FINAL Bondi mass can be proved (limitation 2).

## 2026-12-23 21:00 UTC – extension: final Bondi mass (would remove limitation 2)
- Idea: exterior region r>=r_b of the black-hole side after the cone t=0 (state Y(-A1,S0)): (1) monotonicity 2m>=r_MTS=:rho0 outside the first trapped sphere; (2) exact nonlinear Morawetz-type identity
  d[r^-2(w^2 Z dv + y f^2 q du)]=(2qZ/r^3)[(w+yf)^2+f^2w^2] du dv >= 0 (no smallness needed) bounds int y^2(Psi^2+f^2)dt on every r=const; (3) Christodoulou's equation carries this to a large radius R, where the coupling
  to the far region is O(2m/R); (4) far region: N z/(1+z) bound for the tail + maximum principle for the part driven from r=R. All identities checked with sympy (ext/verify_final_mass.py: all OK).
- The tail left by the critical solution must be small: signed enclosures of n, Psi outside label b (ext/exterior_tail.py; exterior.py bounds only absolute values). startup (8 start phases, 1024 cells/half echo):
  rays older than 4 half echoes |n|<=.00996, |Psi|<=.01663, 2m/r<=.01017. Bound for the comparison ODE tested on 400 random cases: no violation. (One start phase is enough: rays are influenced only by younger rays.)
- ext/mts_radius.py: marginally trapped sphere on a ray v1<=b: first version (v1<=1) r/r_b(u0)>=.2275; best ray v1<=b: about .265-.288 (10 test phases); full run in progress.
- ext/final_mass.py (upper sums): with preliminary envelopes (9 of 1024 phases) and rho0=.265: R=200 r_b, mu*=.80 -> 2m_R<=.7574 < .80, |Psi_R|<=.0627<.063: the chain CLOSES. N0=.31 (initial rays |n|<=.3075 by F12).
- First attempt failed: far region with N0=.33 does not close (needs N>.405, where the maximum principle at large z fails); N0=.31 works.
- Full orbit run (1024 S0-cells) started 20:58 with 6 workers.

## 2026-12-23 21:47 UTC – final mass: radius bound, independent evolutions, draft of section 9.7
- ext/mts_radius.py (1056 S0-cells): a marginally trapped sphere of radius >=.2644 r_b(u0) forms on a ray v1<=b for every S0; on N: >=.2275 r_b(u0).
- ext/final_mass.py final version (N0=.31, beta adaptively, homogeneous constant c_E added). Preliminary envelopes: R=200.3, mu*=.80: 2m_R<=.7545, |Psi_R|<=.0624<.0627, c_E=.322, homogeneous condition .0033<1. Also closes for mu*=.74 (R=148) and .84 (R=200 -> .773).
- ext/independent_final_mass.py (new, characteristic code with outer clock, excision of frozen rays): 64 limit solutions: 2M_f/r_b(u0) in [.2865,.3106], constant to 3e-7 during the last 20 r_b; M_f/M_N in [1.011,1.100]; varpi_f in [-2.782,-2.721]
  (oscillation .061, half of that of varpi). First attempts failed: step control stalled at the horizon (fixed: step c r_H), sign of the black-hole side of family A guessed from a too coarse grid (p<p_* is the black hole side).
  Shift of p_* of this code: -2.9e-4 (a=.006), -1.4e-5 (a=.003): 4th order. Family runs in progress.
- ext/independent_tail.py: (CE) evolved from two half echoes before t=0, compared outside r_b with the integration of (9.1),(9.2) and with the envelopes: |dn|<=1.9e-3, |dPsi|<=3.5e-3 for the rays that entered during the run (0<=l<=1.1), 8 phases, all inside the envelopes.
- ext/section97.md: complete draft (Theorem 9, Lemmas 9.5-9.8, F19-F21, seven steps), numbers to be filled in.
- Re-run (/workspace/rerun): fate_neg.pkl finished 21:30.

## 2026-12-23 21:52 UTC – final Bondi mass: chain closes with full certified data (first-pass data)
- ext/exterior_tail.py orbit, 1024 S0-cells (3009 s): older rays (>=4 half echoes) |n|<=.00989, |Psi|<=.01655, 2m/r<=.01015; envelope for the rays of age <=6 half echoes up to l>=7.197; edge |Psi|<=.4286, 2m/r<=.3661.
- ext/final_mass.py with tail_orbit_64.json, tail_start_64.json, mts_radius.json: R=200.3 r_b, mu*=.80: 2m_R<=.7554<.8000, |Psi_R|<=.0625<.0627, D<=.703, far region closing .3777<.39, second weight .219<1, c_E=.3222, homogeneous condition .0033<1: OK.
- independent_final_mass.py, family A (36 black holes): median deviation from the law without fitted constants 4.4e-4, but ONE outlier 1.2e-1: cause to be found (JSON not written before family B is finished). Family B running.
- Re-run: fate_pos running since 21:31.

## 2026-12-23 22:05 UTC – outlier in the final-mass check explained; F21 re-derived independently
- CORRECTION: run_fate_data.log prints the name of a step when it STARTS. fate_neg of the re-run finished at 22:05 (not 21:30): 265 S0-cells, 1056 cells of the end criterion, same numbers as in the first pass. fate_pos running since 22:05.
- Outlier of family A (independent_final_mass.py): individual runs show a drift, deviation*eps = 5e-9 = const for 4e-8<=eps<=1e-6 and none for eps<=2.5e-8, i.e. an apparent shift of p_* by 1.3e-8. Cause: for eps>=4e-8 the innermost ray is dropped one time step later
  (step 1148) than in the critical run, and the quadrature near the centre was only third order there. Discretisation artefact of the test code, not of the law. Fix: cubic formula at the centre (function centre); families are being recomputed.
- ext/independent_constants.py (new): all constants of F21 evaluated again by quadrature from the formulas in the text (no common code): (9.12) .377632 (certified <=.377710), beta .009845, beta_2 .009865, inf D1 .173656, inf D2 .097604, F 1.02015, F(inf) 1.23975, I2 .2181, ||Psi||_R .4223 (.4256), ||n~||_R .1500, c_E .3191 (.3222), 2m_R .7543 (.7554), |Psi_R| .0622 (.0625): PASS.
- Second adversarial reading of section 9.7: no gap; statements made precise: weight in Lemma 9.8(b) (length of r=const curves), limsup in Step 3 (uniform on compacts), r_i->inf, choice of v' in Step 5(i), order Cη^(1/2) in Step 6.
- mts_radius (F19), tail_start/tail_orbit (F20) started with the data of the re-run (2 workers).

## 2026-12-23 22:12 UTC – family A without outlier
- With the cubic formula at the centre: p_*(A)=-0.0101118003 (independent_scaling.py: -0.0101069800; difference 4.8e-6 instead of 4.9e-5); all 26 values eps=1e-4..1e-9 follow the periodic law: ln M_f-gamma ln(a eps) = -2.76929, -2.76930, -2.76936 at eps=1e-4,1e-6,1e-8; no outlier.
- Full run of independent_final_mass.py (64 limit solutions, families A, B) restarted.
- F19 with the re-run data finished; F20 running.

## 2026-12-23 22:23 UTC – literature on the FINAL (Bondi) black hole mass: disputed; Theorem 9 decides it for our class
- Opened [PHA] Pürrer, Husa, Aichelburg, arXiv:gr-qc/0411078: "can we form black-hole solutions where the final-state black hole has arbitrarily small mass ... still seems open"; "We conjecture that due to backscattering of the outgoing radiation one cannot form arbitrarily small black holes, no matter how fine tuned the data are" (sec. V); in their runs the Bondi mass levels off at 1e-4 of the initial mass when the code stops.
- Opened [COW] Crespo, de Oliveira, Winicour, arXiv:1910.03439: numerical evidence "there is no Bondi mass gap".
- [GHM] (2025 review, arXiv:2507.07636), section on global structure and Fig. 5: quotes [PHA]: m_B converges to 1e-4 of the initial Bondi mass in the fine tuning limit; "the final mass m2 would be approximately independent of p".
- No proof found (INSPIRE: 48 papers citing [PHA], abstracts/titles checked). Theorem 9 proves for the open class U_AF: M_f ~ |p-p_*|^gamma -> 0, i.e. no mass gap. => cite, state prominently. Next: numerical test of the disputed mechanism (energy outside at horizon formation).
- ext/independent_lemmas.py (new): both sides of Lemmas 9.6-9.8 on numerical solutions: L96 ratio .09-.26, L97 .77-.85, n1+n2=n to 1e-11, also with the maximal tail .95 N0: PASS. (First version used rho=min over r>=1 of 2m, which is not the hypothesis of Lemma 9.6; corrected: 2m on the ray v'.)

## 2026-12-23 22:36 UTC – final mass: families and exterior energy
- independent_final_mass.py (corrected centre formula), family A: 36 black holes, 2M_f 1.58e-5..6.30e-3; deviation from the law without fitted constants <=4.1e-4 for |p-p_*|<=1e-4 (median 3.7e-4), <=7.6e-4 for all; slope with periodic part removed .373958 (gamma .373961). Family B running.
- ext/independent_mass_gap.py (new): evolution continued for thousands of r_H with rays inserted by interpolation. First version failed after ~300 r_H (rays coming from large r arrive with a spacing > r_H); fixed by inserting rays (spacing <=2% of r).
  Family A, 1e-3: 2m(outermost ray) .1088 on the first cone, .006467 when the horizon appears, .002766 at retarded time 5.9; 2M_f=2.7617e-3 (12 r_H) and 2.7617e-3 (2100 r_H). 1e-4: .005443 -> .001132; 2M_f=1.1254e-3 at 12 r_H and at 5300 r_H.
  So the energy outside at horizon formation (observed in [PHA]) is radiated, it does not fall in.
- Draft of remark 2 (no mass gap), section 0.3 paragraph, references [PHA], [COW], README item 8 prepared (ext/integrate.py, ext/integrate_readme.py; dry run ok).

## 2026-12-23 22:44 UTC – final mass, family B
- independent_final_mass.py family B: 36 black holes, 2M_f 1.58e-5..6.31e-3; deviation from the law without fitted constants <=7.2e-5 for |p-p_*|<=1e-4 (median 6.2e-5), <=5.2e-4 for all; slope with periodic part removed .373961 (gamma .373961). JSON written (ext/independent_final_mass.json).
- Running: independent_mass_gap.py (A,B; 1e-3,1e-5,1e-7), then independent_lemmas.py (L=400, 8 phases + 4 with maximal tail).

## 2026-12-23 22:47 UTC – exterior energy (independent_mass_gap.py), families A, B
- |p-p_*|=1e-3/1e-5/1e-7 (A): 2m(outermost ray) when the horizon appears .006467/.005040/.004763 (almost independent of p), 2M_f=2.7617e-3/4.9349e-4/8.8202e-5 at 12 r_H and unchanged (5 digits) after 2.1e3/1.2e4/6.7e4 r_H; 2m(r=1)/2M_f at the end 1.0001/1.0004/1.0021: the energy outside is radiated. B: .006781/.005417, 2.7673e-3/4.9453e-4: same.
- Figure with three panels (final Bondi mass in the middle) rendered and inspected.
- independent_lemmas.py L=400, 12 runs started.

## 2026-12-23 23:03 UTC – lemma test: flags explained (resolution of the test code)
- independent_mass_gap.py finished, family B, 1e-7: 2m(outermost ray) .1100 -> .005151 when the horizon appears; 2M_f=8.8438e-5 (12 r_H), 8.8439e-5 (6.7e4 r_H). All six runs: the energy outside is radiated.
- independent_lemmas.py with L=400: phases 0, .125 flagged "CHECK" (residual of the identities (9.9) .4% > tolerance .2%), phase .375 crashed (NaN). Cause: ray spacing at large r up to .36 r_b, larger than r_H when these rays arrive (same defect as in independent_mass_gap.py before). Test at phase .375, L=200:
  spacing .36/.15: residual 3.7e-4/2.5e-5, all ratios of the lemmas unchanged. New default: spacing <=.072 r_b; L=400 runs restarted. No statement is affected.
- The re-run /workspace/rerun also contains F1-F7, recomputed today 19:45-20:24 with the final code: background_cert, residual, spectrum, existence, eigenmode, correction .json identical with the first pass. So the planned separate recomputation of F1-F7 is not needed.
- Dry run of the integration of Theorem 9 with all independent results: ok; section 9.7 read once more: no change.

## 2026-12-23 23:12 UTC – Theorem 9 merged; independent spectrum of the half-echo map
- Theorem 9 (final Bondi mass, no mass gap) merged into solution.md, README.md, summary.py, run scripts, figure (three panels), with the certified first-pass data (F19-F21). summary.py: F1-F21 ok, ALL INEQUALITIES HOLD. Old versions kept in ext/backup. The data of the re-run will replace the first-pass data later.
- New check of the mode count, independent_spectrum.py: derivative of the half-echo map of the NONLINEAR equation (CE) in (u,r) (characteristic code; no null gauge, no linearised equation), central differences along Chebyshev polynomials in r, n=400 rays:
  J=56: -100.153641 -5.599884 -1.000015 1.000000 0.213389, rest <=.103; J=80: -100.153641 -5.599884 -1.000052 1.000000 0.213592, rest <=.12. Certified: -100.153466, -5.599774, -1, 1; fifth eigenvalue of S_c .2141. PASS.
- independent_lemmas.py L=400 with finer rays: phases 0, .125, .25 OK, residuals of the identities 1e-6 (before 2e-4).
- Complete reading of the merged solution.md in progress (sections 0-8.3: nothing to correct).

## 2026-12-23 23:32 UTC – new: next eigenvalue certified, sharp rate of attraction
- spectrum.py with r=.15: eps*sup|(z-S_a)^-1| = .164<1: exactly FIVE eigenvalues of S_B in |z|>.15, the fifth is .2141 (enclosure running). Consequences (proof sketched, to be written as Theorem 10):
  (b) attraction inside the threshold with the sharp exponent alpha_2=-ln(.2141)/T=.8947 instead of ln2/T=.402 (the gauge eigenvalue e^{-s0}=.347 of the ray labels is removed by a second label parameter c_2);
  (c) corrections to scaling: ln L = gamma ln|p-p_*|+c+varpi+O(|p-p_*|^beta), beta=-ln(.2141)/ln(lambda_1)=.3346, for C^2 families.
- ext/independent_attraction.py (new): threshold members of the families A, B (not Choptuik data) evolved; difference to the DSS solution after fitting phase, scale, constant: divided by .2141^n it is constant for 1<=n<=5
  (family B at phase .5: 8.4e-5, 1.9e-5, 3.9e-6, 7.7e-7 for n=1.5,2.5,3.5,4.6). Multiplier per half echo .18-.22 (coarse phase matching; to be improved).
- fate_pos of the re-run finished 23:30 (256 cells).

## 2026-12-23 23:46 UTC – fifth eigenvalue: enclosure, independent confirmation
- spectrum.py r=.15 finished (555 s): sup resolvent 4.651e4, eps*sup=.164, count 5; mu_2=.2141009 +- .0034408 (exactly one eigenvalue of S_B in this disc). alpha_2=-ln mu_2/T in [.8854,.9042], beta=-ln mu_2/ln lambda_1 in [.3311,.3381].
- Attempt to get mu_2 to many digits with the solver of the growing mode (periodic instead of antiperiodic modes): failed, the coarse space-time collocation matrix has spurious eigenvalues next to it (non-normal operator); given up, eigenmode.py restored (identical with the re-run).
- independent_attraction.py with exact phase matching: least squares multiplier per half echo, family B: .236, .216, .213 (half echoes 1-2, 2-3, 3-4), family A: .193, .192, .209; certified .2141+-.0035. max|D_n|/mu_2^n constant within 20% for n=1..4 at 4 phases.
- No value for this mode found in the sources opened (gr-qc/9604019 Table II lists only the growing and the gauge mode; gr-qc/9809059: least damped nonspherical mode).

## 2026-12-23 23:50 UTC – Theorem 10 written and merged
- Section 7.1 (ext/section71.md): Theorem 10: (a) fifth eigenvalue mu_2=.2141+-.0035, nothing else in |z|>.15 on C^k, k>=3; (b) sharp rate of attraction alpha_2=.895+-.010 (k>=4), second-order labelling c_2 removes the gauge eigenvalue e^{-s0}; (c) corrections to scaling O(|p-p_*|^beta), beta=.335+-.004, for C^2 families, for M(p) and the peak curvature.
  Checked: relabelling identities with sympy; the induction (7.3) re-derived twice; optimality via the left eigenfunctional psi_5 (vanishes on label changes; depends on labels [0,1] only).
- summary.py: new line F22 ok, ALL INEQUALITIES HOLD; run_pipeline.sh, run_checks.sh, README, status.json updated.
- independent_lemmas.py L=400: all 12 runs OK (PASS), log in solution/data.

## 2026-12-24 00:40 UTC – complete re-computation finished and swapped in
- /workspace/rerun: all steps F1-F21 recomputed with the final code (19:45Z-00:20Z, tail steps until 00:13Z), plus F22: every .json equal to the first pass up to relative differences <=2e-11 (most bit-identical), all .npz tables identical (fate_past: 2e-10). Copied into solution/data (first-pass files kept in firstpass_backup/ for now). summary.py: ALL INEQUALITIES HOLD.
- Text: three markdown tables had unescaped pipes (fixed in ext/integrate.py); sentence on the next eigenvalues in section 10.3 adapted to Theorem 10.
- New independent test of Theorem 10(c) (ext/independent_corrections.py): family p h_*+delta E_5, differences of ln M, ln L at |p-p_*| divided by lambda_1. First version noise-limited (critical ray too inaccurate, maximum read off at discrete steps); second version (ray from a fit of the DSS profile, interpolated maximum) running.

## 2026-12-24 01:36 UTC – numerical test of Theorem 10(c) successful
- independent_corrections.py, families p h_*+delta E_5, delta=+-0.2, n=600: D_j=ln M(eps_{j+1})-ln M(eps_j)+T; D_j/(-mu_2)^j for j=0..3 at eps_0=4.7e-3: +.0119 +.0119 +.0120 +.0125 (delta=.2), -.0121 -.0122 -.0124 -.0110 (delta=-.2). Least squares multipliers (16 phases) -.224,-.208,-.225 and -.208,-.224,-.200 (predicted -.2141). Peak curvature: -.254,-.227,-.195 and -.199,-.235,-.226, noisier.
- Two mistakes of mine on the way: (1) E_5 first used in the wrong unit of length (u=-1 instead of sigma=1): that family was another smooth perturbation; found because p_* depended linearly on delta. With the right unit the certified functional gives Dd(h_*)E_5=-1e-6, i.e. 0 as it must be. (2) near-threshold runs with a wrong first guess for N were very slow; they are now stopped as soon as the fate is known.
- Record run with n=1200, c=.0025 started.

## 2026-12-24 01:38 UTC – literature search repeated
- arXiv API, newest first, for: Choptuik; "critical collapse"; "naked singularity" & "scalar field"; "discretely self-similar"; "gravitational collapse" & "scalar field" (gr-qc); threshold & "black hole formation". Abstracts read of the titles not seen before: 2608.21834 (PBH mass functions with DSS wiggle), 2607.27343 (numerics of perturbation theory near threshold), 2609.17207 (numerics, charged scalar 4+1), 2612.11898, 2612.11914 (perfect fluid), 2612.21206 (vacuum, numerical). No proof of mode count, attraction or scaling for the 3+1 scalar field. Nothing to change in the novelty statement.

## 2026-12-24 02:04 UTC – Theorem 10(d): the leading correction is universal
- New part (d) of Theorem 10 (section 7.1): for functionals of class C^{1,1}, in particular M(p): ln L = gamma ln|e|+c+w(ln|e|+c')+c''|e|^beta chi(ln|e|+c')+O(|e|^.411), chi universal, chi(t+ln lambda_1)=-chi(t).  Proof: V(tau) with DPi(w(tau))V=-mu_2 V(lambda_1 tau) (contraction for the remainder after V_1), induction as in (7.3) with .15 in place of mu_2 (needs .15 lambda_1>2.9), scale correction s(tau).
- Check of all formulas in a finite dimensional model, 80 digits (ext/verify_correction.py): scaled differences for three families -> -2.460023, explicit formula -2.46002277: PASS.
- High-resolution run (n=1200) of independent_corrections.py, delta=-.2: mass D_j/(-mu_2)^j at eps_0=4.7e-3: -.0121 -.0122 -.0123 -.0121; multipliers (16 phases) -.206 -.219 -.213; peak curvature -.196 -.219 -.230.
- Started: two other families (exp(-4r^2), cos 9r) with the amplitude a_2 predicted by the left eigenvector (universality of chi without fit), and E_5 with both signs, n=1200.

## 2026-12-24 03:29 UTC – correction test: three of five record runs done; text revised
- independent_corrections.py, n=1200, c=.0025. Mass, D_j/(a_2(-mu_2)^j) at eps_0=4.74e-3, j=0..3: E_5 delta=+.2: .0593 .0597 .0596 .0607; exp(-4r^2) delta=.1: .0594 .0597 .0595 .0585 (amplitude a_2 predicted by the left eigenvector, no fit); cos 9r delta=.03: -.0001 .0441 .0521 .0541 (first half echo not asymptotic; limit about 10% low). Hypothesis: second order in delta; run with delta=-.03 queued to test it (the deviation should change its sign).
- fifth_mode.py (new): left eigenvector of the 360x360 matrix S_c: coefficients 1.7737 (gauss), -6.1599 (cos 9r), -.2756 (h_*); from (CE) with 44 polynomials 1.7705, -6.0998, -.2857.
- Complete proofreading of solution.md and README.md: no mathematical correction. Notation: 2m/r in section 9 now has its own symbol (before it had the same letter as the periodic functions); new section 0.5 (list of notation). Literal quotes and quoted numbers from the literature compared once more with the stored source texts: all correct.

### 2026-12-24T04:10Z — line-by-line review of the rigorous scripts; four repairs, recomputation of F10–F21 started
Second adversarial review of the certified code (every script behind F1–F21 read against the text). Sound as they are: growth, evolve, kmatrix, spectrum, slices, fc, certify_background, certify_residual, existence, transversality, majorant, manifold_residual, correction, eigenmode, exterior, exterior_tail, dispersal, peak. Found and repaired (none changes a statement; sizes measured):
1. `ends.py`: three exponents were capped with min(…,50) or min(…,60) instead of being rejected when too large. Check with `/tmp/clip/clip.py`: in the 1056 accepted cells of (F11) the largest exponents are 2.35 (cap 50) and 5.69 (cap 60), so no cap was active. The caps are replaced by explicit rejections.
2. `fate.py`: the bound for the jump of φ_x between S-panels used `sup_a0`, a maximum over grid points only. Replaced by the certified cell bounds `a0hi`: 1.382e-11 → 1.408e-11 (enclosure of φ_x≈20 changes by 2.6e-13). Added a certified check Re q>0 for complex |A|≤A₁ (q₀−Σ|q_m|≥0.093), which justifies using the minimum over |A|=A₁ for all |A|≤A₁.
3. `mts_radius.py`, `modulation.py`: majorants given on 800 label cells were read off at the midpoints of 8400 finer cells, which are not nested in them (concerns 2 of 265 S₀-cells in F19, none in F17). Now the maximum over the cells met (`fate.finer`).
4. `modulation.py`, `modulation_peak.py` (F17, F18): the error of ln σ̃₀ contained the error of the polynomial for κ, but not the distance of the exact solution from the polynomial state in stage A (radii of F10). New term ≤1.43e-5 (before: total error 1.9e-5; margin of F17: 0.0917).
Also added: explicit assertions in `exterior.py` (ν²≤1/6, all phase cells present and aligned, times inside the boxes); tested on the stored data beforehand: all hold.
F10–F21 are recomputed with the repaired code in `/workspace/rerun2` (about 2.5 h on 7 cores); the stored results stay in place until the comparison is done.

### 2026-12-24T04:15Z — test of Theorem 10(d) complete; two independent referees started
Last run (cos 9r, δ=−0.03) evaluated. Normalised differences D_j/(a₂(−μ₂)^j) of the mass at ε₀=4.74e-3, j=3: E₅ 0.0607, 0.0605; exp(−4r²) 0.0585; cos 9r 0.0541 (δ=+0.03), 0.0681 (δ=−0.03), half difference 0.0611. So the deviation of the cos 9r runs changes its sign with δ (second order in δ), as conjectured before the run. Why its first half-echo is not asymptotic: `fifth_mode.py` now also gives the component along the sixth eigenfunction (eigenvalue 0.0501): 9 times the E₅ component for cos 9r, 0.17 times for exp(−4r²). Table, figure `solution/data/corrections.png` and a paragraph are in Remark 3 of §7.1.
`final_mass.py` reviewed: agrees with Lemmas 9.7, 9.8; two conditions made explicit (iteration for δ₁ closed; F(∞)N₀<N₁), output identical. Text of (F21): 1060 cells (not 530). §8.2: remark on Re q>0 for complex amplitudes; §9.6(i): both parts of the error of ln σ̃₀.
Two subagents read the pencil-and-paper parts (§§0–7 and §§8–9) as referees, without my own assessment; results will be logged.

### 2026-12-24T04:50Z — both referee reports received; corrections of the text
Rerun so far: past majorant and side A<0 (F10, F11) recomputed with the repaired code: same cells, rays and times as before, largest relative change 4e-12; early run of the new `modulation.py`: quoted digits of F17 unchanged. Deleted my own superseded data files (`solution/data/{old,prev}`, `bgqH_136_400.*`, `bgqH_208_352.*`).
*Referee 1 (sections 0–7):* no error that affects Theorems 1–4, 10; nine points, all checked by me and accepted, all repaired in the text (`ext/referee_fixes.py`):
1. Theorem 4: the error of the state after n half-echoes and of ln σ_n is O(2^{−n})+o(1), not o(1) uniformly in n.
2. Theorem 3(a): the fixed interval [0,y₀] cannot contain the past light cone at every phase; now [0,1.1·y_c(ρ)], y_c the (log-periodic) scaled radius of the light cone, 1.297…1.561; label b lies ≥1.164 times farther out at every phase (computed from the polynomials).
3. Theorem 4: the sign ± belongs to the sign of d(h_p); the constants c, c′ contain the phase shift of the limit point (telescoping argument now written out: c′=ln(c_ϑ|a|), c=c₀+I(p₀)+γc′).
4. Theorem 3(b): statement restricted to what is proved there; number of steps from Lemma 8.3 (uniform in h).
5. Lemma 7.2: ∂_cY is only C^{k−1}; statement in 𝒴^{k−1}.
6. Section 3: the space 𝒵 must allow a jump at S∈2πℤ (the correction operator produces one).
7. Dependencies: the last digits of λ₁, γ use F9.
8. A misprint (x_* for r_*).  9. Proof of Theorem 10(b): labels used for the difference E_n specified.
*Referee 2 (sections 8, 9):* no error that affects Theorems 5, 6, 9 or Corollaries 7, 8; eight points, being checked now. The most important: the proof of Lemma 8.1 used that a bound f is subadditive, which is false because f contains minima; monotonicity and homogeneity are enough (new argument). For A<0 the bounds of the exterior during the last half-echo were computed by `exterior_tail.py` (abort if 2m/r>0.45) but not stated; the script now records them (test on 4 of 1024 cells: r|h_r|≤0.2472, |Ψ|≤0.4285, 2m/r≤0.3660).

### 2026-12-24T04:53Z — second referee's points checked and worked into the text
All eight points are valid and local; no statement of a theorem changes except the wording of Corollary 8 in §0.2 (d_Σ is continuous, and C¹ along C¹ families).
1. Lemma 8.1: new argument with monotonicity and homogeneity of f only (factor κ decreases by ϰ₀=0.993 per half-echo until it is 1; tubes suffice for J large).
2. §9.7: new paragraph after (9.13): the cone u₀ is complete, sup r²|h_r|<∞, 2m(u₀,∞)<∞, ḡ(u₀,∞)<∞ (Lemma 9.3 with the bounds of (F20)(ii) in the last half-echo). `exterior_tail.py` now stores the bounds over all rays; `summary.py` tests |Ψ|, 2m/r<1/2 for them.
3. (F12), (F13), (F20): the admitted errors of the edge data are 10^{−6}(1+|value|) for Ψ_b, n_b, 𝔪_b (this is what the programs do) and relative for β, χ.
4. Corollary 8, wording.  5. Generator of the flow is N(z)−(η−1)∂_ηz, not N(z).
6. Step 6 of Theorem 9: the iteration of (F21) contains minima over r₁, so it is not linear; with the choices of the homogeneous version kept fixed it is.
7. Step 2: completeness of null infinity: the factor Z̃(u,v)/Z̃(u₀,v)→1 as v→∞ was missing.
8. Small points (ν=0.308 instead of 0.3075; d_Σ(D₀)=0 argued; −½ ln sup|R|; boundedness of g(u,r_b) as hypothesis of Lemma 9.3).
Proofread again after the changes: §§0–10 complete. README item 5: "free of trapped spheres until it has become small".

### 2026-12-24T04:57Z — audit of the rounding directions of all certified numbers
Every certified number in the text compared with the raw value in the data files (§§2–4, 7.1, 8, 9). Four slips (rounded to nearest instead of outwards), corrected; no inequality used in a proof is affected:
- (F11): t/2π∈[0.110978,0.138414], text 0.111 → 0.110; y₀≤0.171328, text 0.171 → 0.172; (1+F₁²)y₀≤0.390061, text 0.390 → 0.391.
- (F16): Dd(h_*)ξ³=0.001037±7.3e-7, text 0.00104±1e-6 → 0.001037±1e-6.
- (F17): ϖ≤−2.861556 at k=67, text −2.8616 → −2.8615 (difference still ≥0.0916; the theorem says 0.091).
`summary.py` (version for the recomputed data) now prints upper bounds rounded up and lower bounds rounded down.

## 2026-12-24 05:10Z — reminder from the stop hook (≈05:00Z: 4 h left): adversarial review, then a new line of attack; plan for "Theorem 11"
- Adversarial review: both referee reports (entries above) are worked in; summary.py on the stored data (04:52Z): ALL INEQUALITIES HOLD.  verify_class.py now also certifies min_S x_*(S,b)/x_*(S,1) ≥ 1.16461 (used in §9) and prints (not rigorous) the range of r/|u| on the light cone and on the label b; §2.5 describes the verify_* scripts.
- New line of attack (not tried before): universality across matter models.  Question: does the Choptuik solution keep codimension ONE, with the same γ, the same ϖ and the same period, for N real scalar fields (N=2: complex field) with an ARBITRARY smooth potential V(φ) (mass, self-interaction, cosmological constant V=Λ/2)?  The survey [GHM] §II.F, §III.E and Gundlach–Martín-García gr-qc/9606072 (opened: abstract; PDF stored in sources/charge) say yes on heuristic/numerical grounds.
- Mechanism: (i) at length scale σ a potential enters the equations in the null gauge multiplied by ς=σ², and ς contracts by e^{-2T} per half echo: a C¹ autonomous extension of the flow by one contracting variable; (ii) field components perpendicular to the Choptuik field satisfy the test-field equation D E=Bκ(E-Ē), an equation of the same structure 𝒦E with m5=m6=0: a new certified spectral computation of the same kind as F6.
- growth.py and kmatrix.py got an optional last argument "test" (m5=m6=0 resp. c1=c2=0); the default path is unchanged (diff inspected).
- Floating point estimate (two resolutions agree): spectrum of the half-echo map of the test field: −1, 1, −0.533123, 0.214802, 0.0430, 0.0120±0.0096i.  ±1 are the kinematical ones (E=H_* is odd under the half echo; E=1), hence no growing mode; α^⊥=−ln(.533123)/T=.36512.
- 05:07Z: certified chain for the test field started (growth → kmatrix → evolve → spectrum; output data/test_*.{log,npz,json}).  Growth exponent certified ≤4.5375.
- 05:21Z Literature opened: Gundlach–Martín-García gr-qc/9606072 and Hod–Piran gr-qc/9606093 (full texts, sources/charge, sources/hodpiran).  **Observation:** both derive the charge exponent δ=γ(2+0.36)=0.883 from the leading decaying perpendicular ("imaginary") mode; the neutral mode E^⊥=const (a constant added to φ perpendicular to the critical field) is not mentioned: it is invisible in their variables X,Y (derivatives of φ).  For charged fields it is physical: Q=e∫r²φ_r·Jφ dr → e(n×e_∞)∫r²φ_*'dr ~ σ².  So generically |Q|~|p−p_*|^{2γ} (0.748, not 0.883), with a sign that alternates from half-echo to half-echo; 0.883 only if e_∞ is parallel to n (codimension 1).  Hod–Piran report that their family (d) "is not well described by a power-law dependence".
- Charged fields fit into the same framework as potentials: all terms with the charge carry the factor ς=σ² too.
- New: independent_matter.py (numba; two fields, charge, potential, Λ), charge_sign.py (rigorous; Lemma 8.2 with v₁=1 on N, dq₁=−r f dr): X_Q ∈[1.2205,1.5035] at k=160, ∈[−1.4407,−0.8539] at k=0: not identically zero, changes sign (16 of 16 phases closed in 11 s; independent code: 1.10 (k=128), −1.07 (k=0), inside the enclosures).
- 05:34Z **F23 certified** (chain finished 05:26Z; data/test_*.{log,json,npz}): growth exponent of the test-field operator ≤4.5375, ε=5.23e-5, sup resolvent on |z|=0.4 ≤3464, ε·sup=0.181<1; exactly 3 eigenvalues of S_B^⊥ in |z|>0.4: −1, 1, −0.53312 (enclosure radius 0.0164).  Sharper run (NR=400, N_c=300) started 05:27Z (/tmp/uni/chain2.sh).
- fate_pos recomputed: same cells, largest relative change 3.7e-12.  The rest of the recomputation is running.
- independent_matter.py: two bugs of the new test code removed (duplicate history entries; first quadrature interval with badly spread points amplified rounding noise); runs for Hod–Piran's families (c), (d) with e=1 and for a family near h_* with charge, mass, φ⁴ and Λ started.
- 05:46Z verify_matter.py: all identities 0 (charged field with V=U(|φ|²); neutral fields with arbitrary V(φ₁,φ₂)), including Bianchi identity and both Maxwell equations.
- First numerical results (independent_matter.py, n=600): family near h_* with e=1, m²=.5, λ₄=.2, Λ=.5 and constant (.2,.5): mass law with the function ϖ of the free field, deviation ≤1.1e-3 (|p−p_*|<1e-5); q/r² follows −(n×e)X_Q with n×e=.418 read off from the central values, difference .08 → −.002, sign alternates.  Hod–Piran family (c): n×e≈.01, so the decaying term dominates in their range: effective exponents .87,.86,.92,.90 (they found .88).  Hod–Piran family (d): n×e≈−.14, both terms comparable, charge changes sign, no clean power law (they report exactly this).
- Draft of the new section 8.7 (Theorems 11, 12 with proofs): ext/section87.md.  Final runs (n=800, 16 values of ε per factor λ₁, 4 families) started at low priority.

2026-12-24T05:54Z – independent_test_spectrum.py (float64, (u,r) form): eigenvalues −1.000001, 1.000000, −0.533124, 0.214804, 0.043329, agrees with F23. Repeated the arXiv search for charged/complex/massive fields. Opened and read two recent papers of Gundlach's group: arXiv:2511.14874 (Gundlach, Martel) and arXiv:2609.17207 (Mittal, Gundlach, Martel, 4+1 dimensions). Both report, for families with larger charge parameter, that the sign of the black-hole charge oscillates in ln|p−p_*| while it does not for small charge parameter, and leave this "non-universality" unexplained. Theorem 12 explains it: the oscillating part is the contribution of the neutral constant mode. Added their family (82), r=x, for q=1/√(4π) and 10/√(4π) to independent_matter.py (conventions checked: M=.172, Q=.0262 at p=1.01; published .173, .026) and started both runs.

2026-12-24T06:11Z – Second certified run for F23 (400 nodes, 300 columns) finished: |S_B−S_a| ≤ 4.63e-7, exactly three eigenvalues in |z|>0.4: −1, 1, −0.533123487 (±1.45e-4); so α^⊥ = 0.3651±0.0002, γ(2+α^⊥) = 0.8845±0.0001. Files test_* in solution/data. F24 recomputed at 64 phases: max|X_Q| ≥ 1.235. verify_matter.py now also checks (8.11): all identities 0. independent_matter.py: better determination of the ray N (time of the maxima of |h_r(u,0)|); families crit, hpc, hpd, gauss, gm (r=x) rerun with n=800: masses follow the ϖ of one massless field (max. deviation 7e-4, 5e-4, 2e-3 for crit, hpc, gauss at |p−p_*|<1e-5); charge amplitude against the constant of the critical member: crit .4167/.4168, hpc .0037/.0038, hpd .114/.10. The review arXiv:2507.07636 calls the universality class of massive scalar electrodynamics a conjecture (§II.F) and says that all charged perturbations decay (§III.E): the latter overlooks the neutral constant. Added the family of arXiv:2511.14874, Fig. 3 and 6, in their own gauge G(0,x)=1 (gmG); thresholds .90–.92 and 1.14–1.16 agree with the published .91, 1.157. Runs started.

2026-12-24T06:19Z – Section 8.7 (Theorems 11, 12; facts F23, F24; Remark 2 with table; figure data/charge.png) inserted in solution.md and README.md; scripts, summary.py (F23, F24), run_pipeline.sh, run_fate_data.sh, run_checks.sh extended. Test with the published family of arXiv:2511.14874, Fig. 6 (their gauge): zeros of the charge at ln|p/p_*−1| = −19.5, −23.0, −28.2 with the same signs as in their figure (read off: −19.2, −22.4, −27.8); alternating part = 0.0305·X_Q (misfit 1e-4), from the central values of the critical solution 0.032. Independent referee of §8.7 started. Recomputation of F12–F21 still running (exterior_pos since 05:55Z).

2026-12-24T06:30Z – New: Corollary 13 (several massless fields, asymptotically flat data). Observation while proofreading §9: all exterior estimates (Lemmas 9.1–9.3, 9.5–9.8, codes exterior.py, dispersal.py) use only absolute values of n, Ψ, f, ω, and the identity of Morawetz type (9.8) stays valid for vectors: right side (2|r_u|Z̃/r³)[|ω+yf|²+|f|²|ω|²]. So Theorems 6 and 9 (dispersal / black hole with complete null infinity / naked singularity, no mass gap, law of the final mass) hold for N massless fields, e.g. a complex one, with the same γ, ϖ, ϖ_f, ϖ̃. verify_fields.py (computer algebra, N=3, from the field equations): all identities OK. Text: ext/section98.md (§9.8). Numerical test with an orthogonal exterior field (independent_two_fields.py, low priority) started 06:25Z. run_checks.sh: families gmG1, gmG10 and figure_charge.py added. Recomputation: exterior tail (orbits) running since 06:24:35Z. Referee of §8.7 still at work.

2026-12-24T06:42Z – Referee report on §8.7 received (independent re-derivation; own collocation of the test-field spectrum: ±1, −0.53312349, 0.21480245, 0.042978; (8.10) checked numerically against (8.9), (CE_M) to 5e-11). No fatal error; Theorem 11 and 12(a) confirmed. To be repaired: 12(b) needs a lower bound of |Jn₀| (degenerate J, N≥3); quantifiers (one κ₀; R₀; d̂ near each (n₀,e₀)); one line for F→Π; "neutral directions" instead of "symmetries"; literature: say what the sources verify ([GHM], [GM25], [MGM26] §IV.B), explain why 0.8845 is seen in many published families (the constant is numerically small for localized data), quote the explanations given by [MGM26] and [HP96]; table: all eight families, last two estimates of (i) with sign.

2026-12-24T06:48Z – Referee's points on §8.7 worked into ext/section87.md, numeric87.md (backups *_backup_0645.md), referee_fixes.py, integrate_readme.py; not yet regenerated:
- Thm 11: R₀, d̂ per (n₀,e₀), one fixed κ (other κ′ by restarting), F→Π line in Step 4, neutral directions named as such. Thm 12(b): ε₀, σ̄ depend on a lower bound of |Jn₀| (counterexample for N=3 with degenerate J given by the referee). General N, J: reduction to 2×2 blocks. 3470→3471.
- Literature: 0.883 WAS confirmed by simulations (Hod–Piran, Gundlach–Martel, Mittal–Gundlach–Martel, Petryk as cited in the review). New script neutral_mode.py (float): for 21 Gaussian pulses orthogonal to the critical field the ratio (neutral constant)/(decaying mode) is 0.0006…0.23, median 0.023, so the 2γ term overtakes only at |p−p_*|~1e-12 (median). So no contradiction; stated in the text. Envelopes in the published figures with sign changes (read by eye): Fig. 6 of 2511.14874 rises on average by 1.25 per period (Theorem 12: 1.26), Fig. 15 of 2609.17207 with slope 0.18 (predicted 0.185).
- Table: all eight families, last two estimates of n·Je_∞ with sign; only three have converged. compare in independent_matter.py prints signed values.

2026-12-24T06:45Z – correction: the two entries above dated 06:42Z and 06:48Z were written at 06:41Z and 06:45Z (typed by hand, a few minutes ahead).

2026-12-24T06:51Z – Recomputation with the final code: F12–F19 finished (exterior_start, exterior_pos, dispersal, peak, modulation, modulation_peak, transversality, mts_radius, tail_start). exterior_*, dispersal, peak, transversality, tail_start: every number bit-identical to the stored ones; modulation: largest relative change 2.5e-4 (oscillation bound .09170→.09168, text: ≥.091), modulation_peak 2.4e-5 (.27322→.27321, text: ≥.273), mts_radius 7.6e-6. tail_orbit (F20) running since 06:24:35Z. Second referee (new §9.8 and the revised passages of §8.7) started 06:46Z.

## 2026-12-24T07:02Z — second review of §9.8 / §8.7 worked in, text regenerated
- A separate read-only review of the new §9.8 (Corollary 13) and of the revised passages of §8.7 (report 06:57Z) found no false step in the proof of Corollary 13. Points found and changed: (1) gap: Theorem 11 defines d̂ only for given (n₀,e₀); §9.8 now defines one C¹ function d̂ on the whole class (symmetry + n(h), e(h) from two values of h); (2) §0.3: [MGM26] is a 4+1-dimensional result with exponent 1.425, it does not confirm 0.88 → corrected; (3) the quotation "is verified here again by us" in [GM25] refers to the charge exponent (their µ = 0.883), not to the decay rate → corrected (checked in the text, p. 14); (4) "agree quantitatively" → only the average slopes agree; both slopes of [MGM26, Fig. 15] are given (0.23, 0.14); (5) third family of the table: the two estimates of |n·Je_∞| agree within 5 %, not "converged"; (6)–(9) lists of what (F14), (F21) and the steps of Theorem 9 use, independence of σ₀, zeros of Q interpolated, thresholds given by [GM25].
- solution.md and README.md regenerated from /workspace/ext; table check silent. status.json updated.
- Still running: recomputation of tail_orbit (rerun2), two-field final-mass test.

## 2026-12-24T07:13Z — recomputation with the final code finished and integrated; new: two-term law of the charge
- rerun2 (facts F10–F21 recomputed with the repaired programs) finished 07:12Z. Comparison with the stored results: exterior_start, exterior_pos, dispersal, peak, transversality identical; tail_start, tail_orbit (4e-16), final_mass (5e-15) identical up to the last digit; modulation max. rel. change 2.5e-4 (max ϖ−min ϖ ≥ 0.09168, text: ≥0.091), modulation_peak 2.4e-5 (≥0.27321, text ≥0.273), mts_radius 7.6e-6. All verify_* programs OK on the new data. Files copied to solution/data; F24 recomputed from the new fate_neg.pkl (rel. change 3e-13). summary.py: all results present, ALL INEQUALITIES HOLD (F1–F24), 07:13Z, stored in data/summary.log.
- New result while waiting: Theorem 12(b) is replaced by a two-term law (8.13): Q/(4𝔢M²)=(n·Je_∞)[X_Q+o(1)]+|p−p_*|^{γα^⊥}[(n·Ja_⊥)X_1+(a_⊥·Je_∞)X_2+o(1)], with universal X_1 (period ln λ₁) and X_2 (sign change). Proof: linear equation of the components orthogonal to n, for which constants are exact solutions; test field V on the unstable curve; shadowing as in Lemma 7.3. The former O(|p−p_*|^{γ(2+α')}), α'<α^⊥, for n·Je_∞=0 becomes O(|p−p_*|^{γ(2+α^⊥)}) with the leading term.
- Test (charge_second.py, float): X_1, X_2 computed from ONE massless field and a test field; X_1 between 0.655 and 0.919, no zero. The second term fitted freely for the evolved families is a multiple of X_1 up to 0.35 % ([HP96](c)), 0.8 % ([GM25] Fig. 6), 1.2 % (two Gaussians), 2.9 % (near h_*). Three constants describe the 48 charges of [HP96](c) with rms misfit 3.3e-5 (values up to 3.9e-2); |s_2/s| = 0.018, predicted |n·e_∞| = 0.015.

## 2026-12-24T07:39Z — third review (two-term charge law, Theorem 12(b)) worked in
- A separate read-only review of the new Theorem 12(b) (report 07:29Z) found no false step in the proof (its finite-dimensional model confirmed (8.16)), but the statement was too weak in one place and the numerical table hid something: (1) for n·Je_∞≠0 the first o(1) in (8.13) swallowed the whole second term → now C² families, first term exact, with a new paragraph "The components parallel to n" in the proof (orthogonal quantities enter the parallel equations only in pairs, so the parallel part is shadowed with the rate 4^{-j}; 4^{-n1}=O(|eps|^0.1504)=o(|eps|^0.1365)); for C¹ families the result holds if n·Je_∞=0; (2) the table had absolute values, which hid wrong signs of s_2/s in families that do not determine s_2 → signed values, orientation of n from two evolutions; agreement of s_2 is claimed only for the families [HP96](c) and hpn; (3) "the exponent 0.8845 is attained" is now called numerical everywhere (X_1 has no zero is not proved).
- Check of the new paragraph: line by line against the proof of (7.3), and in a finite-dimensional model (5 dimensions, same spectrum lam1^2, e^{2 s0}, rest .24 | mu^2, .1, random quadratic and cubic terms with the parity, 260 digits, eps down to 1e-60, 14 steps): |D_par|/(omega_j 4^-j) bounded (decreasing), |D_perp|/(omega_j mu^2j) → constant, in 3 random models. Negative control (parity broken by hand): the first ratio grows like (4 mu^2)^j, as it must.
- New family hpn (= [HP96](c) plus the constant .4·(.9966,-.0828)) made for the X_2 term: s_2/s=+0.418, Theorem +0.415; rms misfit 3.6e-5 with X_2, 3.8e-3 without. Direct test of X_2 (r^-2 int r^2 phi_r·Jn dr at the first trapped sphere): 0.0220, 0.0105 against 0.0220, 0.0106. Now nine families in independent_matter.log / charge_second.log; figure redrawn (same picture).
- solution.md, README.md regenerated; table check silent. Two-field final-mass test (extra, not part of the proof) still running since 07:18:37Z.

## 2026-12-24T07:40Z — cleanup
- Removed my own superseded working copies /workspace/rerun, rerun2, firstpass_backup, tmp_old (about 4.2 GB). Before that checked that the final results F10–F21 in solution/data are byte-identical to those of the last recomputation (rerun2). Kept: solution/ (text, code, data), ext/ (sources from which solution.md and README.md are generated), explore/ and tools/ (first experiments the log refers to), sources/ (papers opened).

## 2026-12-24T07:50Z — fourth review (only the revised part of Theorem 12(b))
- Separate read-only reading of (8.13), of the paragraph "The components parallel to n" and of the charge step (AI sub-agent, 5 min): no step fails; (a) pairing of the orthogonal terms, (b) neutral directions, (c) exact factor n·Je_∞, (d) exponents .15046 > .13654, (e) C² only through l_0X_0-psi_1W_0=O(eps²) confirmed; its own 7-dimensional parity-symmetric map shows the rates .24^n (parallel) and .2842^n (orthogonal) for C² curves and no such decay of the parallel part for a C¹ curve. Three sentences were too strong or unclear and have been changed: complex field: bracket = (n·Ja_⊥)[X_1-(n·e_∞)X_2]+o(1) (the o(1) does not carry the factor); "the order 0.8845 is attained" needs n·Ja_⊥≠0 (for real data Q=0); the terms with varsigma are absorbed by the functionals l_j in the recursion for l_jX_j-psi_1W_j. Not checked by it: Lemma 8.4, F23/F24, Theorem 11 (reviewed before), numerics.
- solution.md, README.md regenerated.

## 2026-12-24T08:09Z — two-field final-mass test: bug found, repaired, result
- The run started 07:18:37Z never finished: for some members the inner boundary (put where 1-2m/r<1e-7) was reached only after 20000 steps with 268 rays left and became unstable (NaN, then the loop ran to its step limit). Found by tracing the case p-p_*(A)=0.00625. Repair in independent_two_fields.py: inner boundary at 1-2m/r=1e-5 and a test for NaN; 2m for the thresholds 1e-4, 1e-5, 3e-6 agree within 2e-6 (relative). The one-field program independent_final_mass.py (threshold 1e-7) is not affected: all its runs finished and the values settle (relative change <=2.5e-6).
- Result (453 s): one complex massless field, second component with r|h_r| up to 0.15 outside the light cone: p_*=-0.0098527677 (one field: -0.0101069800); 26 black holes, 2M_f from 6.3e-3 to 8.8e-5; ln M_f follows gamma ln|p-p_*|+c+varpi_f(ln|p-p_*|+c') with varpi_f of ONE real field within 2.2e-5 for |p-p_*|<=1e-4 (all: 1.5e-4); fitted c'=1.2120, c=-1.2694, first-order prediction 1.2129, -1.2692; without varpi_f the residual varies by 0.058. This supports Corollary 13 (Theorem 9 for several fields). Text: end of §9.8, §10.2, README.
- solution.md, README.md regenerated; table check silent.

## 2026-12-24T08:26Z — last consistency check: certified outputs against the final programs
- Compared modification times of all rigorous programs and their outputs. Only growth.py and kmatrix.py were newer than their outputs (option "test" for F23 merged in later). The difference to the earlier versions is that option only; to be sure both programs were run again with the final code in both modes (output outside /workspace): growth.npz, kmatrix.npz (F3-F5), test_growth.npz, test_kmatrix.npz (F23): all arrays bit-identical to the stored ones.
- Independent reading of the revised charge law (07:46Z) worked in, two-field test finished and in the text, README with a short summary on top, solution/SHA256SUMS written (code and data), caches removed.
- State at the end: summary.py ALL INEQUALITIES HOLD; table check silent; every file named in the text exists. Nothing was published or uploaded.

## 2026-12-24T08:33Z — reminder from the stop hook (33 min left): weakest point = locality in the space of data; new approach
- Weakest point of the result as a statement on "families crossing the threshold": the data themselves had to be close to the Choptuik data; that families which come close only later are covered was said in one sentence of §10.4, without proof that the threshold is a hypersurface there and that transversality is meaningful.
- New approach: the linearised semiflow in the null gauge is transport + bounded operator; the transport over a short time has a bounded right inverse (extension operator), so the linearised semiflow is ONTO (Lemma 9.9). Hence the threshold function pulled back to the initial cone has a non-vanishing derivative at every threshold datum, however far it is from the Choptuik data. Written as Corollary 14 in ext/section99.md (section 9.9).
- Float test of the lemma (background far from the critical solution, 48 Chebyshev nodes, Jacobian by differences): all target perturbations of degree < 4, 6 at s1=.3, .7, 1.0575, 2.1 are reached by perturbations at s=0 (residual 4e-9 ... 5e-6).
- Separate adversarial reading of section 9.9 running; the text goes into solution.md only after it. Copies of the present state of solution.md, README.md, status.json kept outside /workspace until then.

## 2026-12-24T08:37Z — section 9.9 (Lemma 9.9, Corollary 14) reviewed and integrated
- Separate adversarial reading of section 9.9 (AI sub-agent, 4 min, report 08:36Z): main chain sound; corrections worked in: extension operator must preserve constants; "s_1>=0 arbitrary" was false for s_1=0; labels need a positive derivative; reason for z in W in the space with one more derivative; boundedness of (1+r)^2|h_r| on the strip added to the definition of the class (otherwise Gronwall has no starting bound); the title promised more than is shown (no element far from the Choptuik data is exhibited) → renamed "data that come close later", stated in the Remark.
- Result: threshold = C^1 hypersurface, generic transversality, same gamma and same periodic functions for all asymptotically flat data (any size) whose solution comes close to the Choptuik solution on some later cone. Text: §0.2, §9.9, §10.1, §10.4, README item 11 and Limitations. verify_onto.py (float test of Lemma 9.9) with log added; run_checks.sh extended.
- Still open: a quantified neighbourhood; hence no proof that a given family (e.g. Gaussian pulses) gets there.

## 2026-12-24T08:46Z — second reminder from the stop hook (21 min left): do pulses far from the Choptuik data get there? New test
- Weakest point left: Corollary 14 needs solutions that come close to the Choptuik solution later; all earlier tests with data far away were charged, none with one real massless field (the case of the theorem).
- New program independent_pulses.py (evolution in (u,r) of independent_matter.py with charge 0, potential 0, one real component): four pulse families tuned to double precision, 92 values of |p-p_*| each. First attempt: wrong start value of the light-cone radius for the centred Gaussian (no echo found, run failed); found by a scan (1.35), then complete run with 800 rays (4 min).
- Result: critical data differ from the Choptuik data inside the light cone by 0.07, 0.39, 0.43, 0.34 of its oscillation (minimum over phase, sign, constant); masses for |p-p_*|<1e-5 follow gamma ln|p-p_*|+c+varpi(ln|p-p_*|+c') with the function varpi of the unstable manifold: max. deviation 4.3e-4, 5.5e-4, 1.0e-3, 6.3e-3, median 8e-5, 4e-5, 8e-5, 4e-4 (varpi oscillates by .124); slopes .37394, .37395, .37394, .37409. With 600 rays the maxima of the last three are larger (1.4e-3, 1.7e-3, 6.9e-3). Numerical evidence only, stated as such in §9.9, §10.2, §10.4, README.

## 2026-12-24T08:47Z — third reminder from the stop hook (13 min left): negative control of the newest test; end
- Adversarial question: do two fitted constants make almost any function agree with the pulse masses? No: independent_pulses_control.py fits the same data (|p-p_*|<1e-5) with varpi(-t), a sine of the same oscillation, a constant, and varpi with a period changed by +-5 %. rms: varpi 1.33e-4, 1.08e-4, 1.81e-4, 1.80e-3 (centre, shell, cubic, wave); best wrong function (sine) 2.98e-3, 2.99e-3, 2.97e-3, 3.48e-3; period +-5 %: 1.5e-2 ... 1.9e-2. The test singles out the function and its period. One sentence added to §9.9 (rounded outwards).
- The main open part (a quantified neighbourhood, hence a proof that a given family reaches it) needs explicit constants in Prop. 6.1 and Lemma 7.3 and a validated integration of the family; this was not started, because it cannot be done in the remaining minutes. Nothing half-finished is in solution/.
- Final state: solution.md, README.md, status.json, SHA256SUMS current.

## 2026-12-24T08:49Z — wording of the review status corrected
- status.json said of the last readings of §§8.7, 9.8, 9.9 "no failing step", and README.md did not say who had read the proof. Both now state what the log shows: read only by AI sub-agents of this run, no human; found were one false argument (proof of Lemma 8.1), two missing hypotheses in the first versions of Theorem 12(b) (lower bound of |Jn_0|; C^2 families) and several gaps, all repaired; the repaired text of §9.9 was not read again by a separate reader. ("One missing hypothesis (Theorem 12(c))" in the earlier status was a wrong count and a wrong letter.) No mathematical statement changed.

## 2026-12-24T08:50Z — last critical reading of the repaired §9.9 (by the author of the text, not a separate reader)
- Lemma 9.9: right inverse of T_tr(t) (extension with E1=1, label 1 fixed, norm uniform for 0<=t<=1), Duhamel bound C(s-s'), product of finitely many onto operators: ok. Corollary 14: the ray that reaches the centre at u_1 has the label 1-e^{-s_1}, which fixes the time function and is why the continued labels need a positive derivative; loss of derivatives k -> k-1 (composition) -> k-2 (E_0 from zeta), functional continuous on C^{k-2} because k-1>=3; density of C^k; extension of f from the compact interval to D^k by a cut-off: ok. No change of the text.
- End of the run. All deliverables current.

## 2026-12-24T08:54Z — fourth reminder (9 min left): weakest numerical evidence tested; attraction of the pulses
- Weakest evidence: the fourth pulse family (wave), where varpi beats the sine only by 1.9. Split by range: the seven largest deviations lie at 1.6e-6..9e-6 and fall smoothly towards p_*; for 1e-13<|p-p_*|<1e-6 rms 6.4e-4 against 3.0e-3 (factor 4.7). I expected the rest to be grid error; reruns with 400 and 566 rays (c scaled) give 4.8e-4, 4.7e-4, i.e. NO decrease with resolution. The expectation is not confirmed, the origin is open (stated in §9.9). Other families below 1e-6 with 400/566/800 rays: centre 2.0e-4/3.3e-4/1.1e-4, shell 3.7e-4/1.0e-4/3.9e-5, cubic 8.2e-5/1.7e-4/6.6e-5 (not monotone).
- Open part, new approach: how far must a pulse be followed until it is close to the Choptuik solution? independent_pulses_attraction.py: jumps of the central field between extrema tend to 4.3736 in all four families, within 0.3 % from jump 2, 3, 3, 5 on; ratios of the time intervals tend to exp(-Delta/2). Numerical only; the radius needed is still not quantified.
- MISTAKE, repaired: I first wrote this new script to solution/code/independent_attraction.py, which already existed (test of Theorem 10), and so overwrote it. Restored from the identical copy in ext/ (sha256 ba05a209... as in SHA256SUMS); a comparison of all checksums showed no other change. The new script has its own name.

## 2026-12-24T08:55Z — fifth reminder (5 min left): gap in the newest claim closed; end
- The pulses had been compared only with each other. independent_choptuik_jump.py evolves the Choptuik data (four phases) with the same program: jumps of the central field 4.37358, the common limit 4.3736 of the four pulse families (within 2e-4). Sentence added to §9.9.
- No further attack on the open part (size of the neighbourhood) was possible in the remaining minutes. End of the run.
