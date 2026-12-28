> **Note added for this submission (not part of the run's log).** This is the work log of the run, unchanged below the line. The run used Claude Opus 5.6 in Claude Code 2.1.358 and worked alone in a container from 2026-12-26T20:51:10Z to 2026-12-27T20:45:59Z. Paths such as `/workspace/...`, `solution/...`, `scripts/...`, `data/...` and `review/report*.md` are inside the run's container. Only the programs in `verify/` and the sections of the write-up in Part II of `proof.md` are part of this submission.
> The log records states that were later corrected, and claims that this submission does not make (`proof.md`, Part I, Section I.5). Examples are the optimality of Theorem A (ii), Theorem E (v), and the additions of the last half hour (from 20:31 UTC). The run did not know of Mefford–Shaghoulian–Shyani (arXiv:1711.03122), which already has the upper bound S ≤ π(E² − J²)/E of Theorem A (ii).
> Two time stamps. The entries for 00:49–01:52 UTC on 2026-12-27 were written together at 01:52:16 UTC, as the heading there says. The heading "18:20 UTC" was typed by hand for an entry written at 18:17 UTC, as the run itself notes at 19:26 UTC.

---

# Work log — PC-006466

## 2026-12-26 20:51 UTC
- Started. Read /workspace/task.md. Budget: 24 h, deadline 2026-12-27 20:51 UTC.
- Plan: (1) read the two arXiv sources and the earlier Commons submission, (2) search newer literature, (3) decide target.

## 2026-12-26 21:11 UTC
- Read 2305.08922 (main source), 2309.14672, the earlier Commons submission (accepted 2026-12-24, status AI-checked), and Folkestad 2502.01723 (microcanonical dominance <-> AdS Penrose inequality).
- Idea A (full CFT, no gas model): conformal rep theory gives N(E+1,J+1)>=N(E,J) and N(E,J+1)<=N(E,J). With canonical (Hawking-Page) input: s <= (eps^2-j^2)/eps. Sandwich f(q) <= G S/pi <= min{(eps^2-j^2)/eps, s_SR(eps)}.
- Idea B: exact S has thermodynamic omega<=1, so black resonators etc. can never dominate; only an unknown omega<1 black hole could beat the core.
- Idea C: area-angular momentum inequality for Lambda<0 limits such exotics. Gabach Clement-Reiris-Simon 1501.07243 Sect. 6 say Lambda<0 is open. Candidate short proof found: alpha^2=1+t x^2 in symplectic coordinates.
- scripts/explore_bounds.py: ratio U*/f <= 2.22, ->1 at q->0 and q->infinity.

## 2026-12-26 21:17 UTC
- Living Review 1710.04457 (Dain & Gabach-Clement), open problem "Quasilocal estimate with negative Lambda": "far from solved and new techniques must be implemented". 15 papers citing 1501.07243 checked by title: none treats Lambda<0.
- check_AJ_symbolic.py: every algebraic step of the short proof = 0 residual.
- test_AJ_numeric.py (seed 1): adversarial maximisation of |J|/bound over random horizon metrics and rotation profiles: 0.9929-0.9999998, never >1, for -Lambda A/4pi in {-0.5,0,0.3,1,3,10,60}.
- test_monotone.py: exact GFF counts (scalar Delta=2, graviton) up to E=26: 1400 inequalities, 0 violations.
- Next: adversarial test of axisymmetric t-phi symmetric AdS4 Penrose inequality with J (the only place a competitor with omega<1 could hide).

## 2026-12-26 21:21 UTC
- solution/pi_solver.py: spectral solver for axisymmetric t-phi symmetric vacuum initial data in AdS4 with a minimal-surface inner boundary (Radau nodes in rho, Legendre in x, background cancelled analytically).
- First version (linear radial map), scripts/pi_test1.py: Schwarzschild-AdS r+=1: GE=1.00000002056, r+=2: GE=5.000000000141, but r+=0.3: GE=0.163743791 vs exact 0.1635 (under-resolved).
- Changed radial map to rho=rho0^{(1-t)/2}. Now r+=0.3, 1, 2 all agree with exact GE and s to <1e-12. Adjoint gradient check: 0.03407160990 vs 0.03407161003.
- FAILED: 8 parallel runs of scripts/pi_opt.py all aborted: "pthread_create() failed" (container pids.max=4096; JAX opens one pool per visible core, 96). No data from that run. Fix: pin each process to one core with taskset.

## 2026-12-26 21:24 UTC
- scripts/pi_opt.py seeds 1-8, pinned to one core each (55 s each): unconstrained minimisation of D=E/E_Kerr(s,j)-1. NOT a valid test: many starts already have D<0 (e.g. seed 3: D=-0.298 at s=0.629, j=0.028) and most runs end at D=-1 or lower with s up to 1e8. Suspected causes: (i) the inner boundary is not the outermost minimal surface (nothing enforces it), (ii) phi changes sign, (iii) unresolved data. None checked yet for these runs.
- Next: enforce d(phi^4 rho^2)/d rho > 0 for rho>rho0 (surfaces rho=const mean-convex => inner boundary outer-minimising), phi>0, bounded coefficients, and re-check every minimum on a finer grid.

## 2026-12-26 21:26 UTC
- scripts/pi_opt2.py (penalty for non-mean-convex rho=const surfaces, phi>0, bounded coefficients, endpoint re-solved at Nr=28,Nx=18), seeds 1-7: every endpoint with conv>0 on the fine grid has fine-grid D>0 (6e-11 to 5e-5) except seed 4's s=0.614 run, where D=-0.676 coarse but +0.104 fine (unresolved). All endpoints with fine-grid D<0 have conv<-15, i.e. outside the admissible class. Raw output in data/opt2_test.jsonl.
- Weakness: most runs drift to s~24, j/jext~0, so small and rapidly rotating black holes are hardly tested. Next: minimise E at FIXED (s,j) with an interior (log) barrier so that iterates never leave the admissible class.

## 2026-12-26 21:28 UTC
- solution/penrose_search.py first version (fixed s and j, log barrier, grid 20x14, basis 4x5). s=3,10,30, x=0: D=7e-9, 9e-9, 4e-8 (fine grid 6e-9, 4e-9, 4e-8). s=0.03,0.1,0.3,1: optimiser exploits discretisation error: D=-0.41,-0.12,-0.13,-0.15 coarse but +0.13,+0.04,+0.07,+0.44 on the finer grid. s=0.01 not converged. So this run says nothing about s<=1.
- Fix: finer grid, barrier on |a|,|b| (metric deformation at most e^{2M}), analytic Jacobian assembly for speed.

## 2026-12-26 21:32 UTC
- scripts/jac_test.py: assembled Jacobian equals autodiff to 6e-16 (relative, worst row); adjoint gradient -0.0804235320 vs finite difference -0.0804235223.
- scripts/ps_debug.py (barrier nu=1e-4): traces at (s=0.1,x=0), (0.3,0), (1,0.4) stay resolved and D falls monotonically to 1.2e-6 .. 2e-5 (coarse and fine grids agree to 3-4 digits in two traces; in one the fine value stays at 4e-5 while the coarse one keeps falling to 2e-5, i.e. discretisation error starts to be exploited; angular spectral tail 2e-5). (s=10,x=0.4): Newton continuation in J diverged, no data.
- Consequence: more angular nodes, barrier floor, spectral-tail rejection, adaptive J steps, JAX compilation cache.

## 2026-12-26 21:34 UTC
- penrose_search.py with grid 24x22, barrier 1e-4..1e-6, tail tolerance 1e-6 (data/ps_test3.jsonl). All fine-grid D>0: x=0: s=0.01: 3.5e-5 (|g|=7e-3, not converged), 0.03: 4.1e-6, 0.1: 4.2e-7, 0.3: 2.8e-7, 1: 1.5e-9, 3: 5.2e-8, 10: 1.6e-8. x=0.5: s=0.3: 5.7e-6, 1: 4.6e-5, 0.1: 3.0e-4, 0.03: 6.6e-4, 0.01: 0.14 (last four stopped by the time limit). Coarse D slightly negative twice (-6.0e-7, -3.1e-7) where fine D is positive.
- FAILED: conformally flat start data with large j are not admissible (s=3: stops at 0.855*0.5 and 0.474*0.9 of j_ext; s=10, s=30 worse), so no data there. Fix: walk up in j with re-minimisation. BFGS too slow; replace by Newton with exact reduced Hessian.

## 2026-12-26 21:35 UTC
- penrose_search.py rewritten: interior-point Newton with exact reduced Hessian, "walk" mode in j. First run (data/walk_test.jsonl, 24x20, barrier down to 1e-8), x=0: fine-grid D = -1.6e-6 (s=0.1, slack -0.016 i.e. slightly outside the class on the fine grid), 6.6e-8 (0.3), -5.1e-8 (1, slack -0.006), 1.5e-7 (3), 2.7e-13 (10), 3.1e-12 (30); s=0.01, 0.03 not converged (2.6e-4, 1.5e-4). Coarse values down to -4.5e-3 = discretisation exploitation along the gauge orbit (rho-reparametrisation).
- Walk in j stopped at the first step for almost every s because the x=0 endpoint sits on the boundary of the class. Fix: Tikhonov penalty eps*sum(w q^2) selects the smoothest gauge; bias on D is at most eps*sum(w q_Kerr^2).

## 2026-12-26 21:39 UTC
- walk mode with smoothness penalty (data/walk_test2.jsonl; basis 4x5, grid 24x20; fine 32x26). Clean endpoints (all Hessian eigenvalues >0, coarse=fine): x=0: |D|<=6e-13 for all 8 values of s; x=0.2-0.8 at s=0.1: 4.0e-8, 6.9e-8, 5.8e-8, 5.7e-8; s=0.3: 3.7e-8, 5.8e-8, 2.7e-7, 1.5e-6; s=1: 5.6e-8 (0.2), 3.9e-6 (0.4), 5.3e-5 (0.6). No D<0 on the fine grid.
- Not reached: s=10 x>=0.2, s=3 x>=0.4, s=30 x>=0.2, s=0.01 x>=0.4, x=0.9 everywhere: expansion about flat space is a bad basis for fast rotation. Decision: new solver with exact Kerr-AdS4 as background.

## 2026-12-26 21:41 UTC
- scripts/check_background.py: Kerr-AdS4 slice formulas verified symbolically; twist potential Y=2J[(3x-x^3)+a^2 x(1-x^2)^2/Sigma] correct (ratios exactly 1), constraint residual ~1e-40.
- solution/kads.py: new solver, exact Kerr-AdS4 background (D=0 at zero deformation for every (s,j)). Tests (scripts/kads_test.py): Jacobian vs autodiff 4e-16; gradient 0.0840937188 vs 0.0840937121; Hessian 2.9170249 vs 2.9170244. Cross-check with independent pi_solver.py on identical deformed J=0 data: rp=0.5: GE 0.2550375530/0.2550375525; rp=1: 0.8527543567/0.8527543567; rp=2: 4.7018763875/4.7018763875; s agrees to 4e-10 or better.

## 2026-12-26 21:43 UTC
- solution/kads_search.py first runs. (a) hess mode (data/hess_test.jsonl): x=0: min eigenvalue between -7e-6 (s=0.01) and -9e-11, |grad|<=2e-5. x>=0.6: NEGATIVE eigenvalues down to -0.088 (s=1, x=0.9, basis 8x8, grid 32x22), but |grad| at exact Kerr is 1e-4..1e-3 there although it must vanish, so not resolved. Needs a convergence study before any conclusion.
- (b) random mode (data/rand_test.jsonl), 6 cores: all fine-grid endpoints D>0 (2.8e-15 .. 7.2e-7), coarse values as low as -2.5e-6; slack_fine negative for s=10, x=0.6, 0.9 and s=3, x=0.9 (endpoint not resolved). BUT start deformations were tiny (lam=0..0.14, D0<=4e-2, about half with lam=0.00), so this is NOT yet a global test.

## 2026-12-26 21:44 UTC
- scripts/hess_conv.py (basis 4x4; grids 24x18, 32x26, 40x34, 48x40): negative eigenvalues were a resolution artefact. |grad| at exact Kerr-AdS falls to 1.1e-10 (s=1,x=0.9), 1.1e-14 (1,0.6), 3.8e-13 (0.1,0.9), 3.7e-9 (10,0.6); lowest eigenvalue converges to +4.81e-7, +4.50e-7, +1.17e-8, +2.43e-6 (largest 0.45-1.25). So local minimum in this 48-dim basis at these four (s,j).
- scripts/slack_test.py: random deformations are limited by mean convexity (23 of 24 directions at tol 1e-4 and 22 of 24 at 1e-6), not by resolution; decay rate kappa>=0.7 gives starts with D0 up to 0.21. Random mode now draws kappa uniformly from [0.35,2].
- Started production search in background: 8 processes (one core each), s=0.01..30, x=0,0.2,0.4,0.6,0.8,0.9, basis 4x5, grid 32x26 (36x30 for s>=3), 600 s each -> data/search_s*.jsonl

## 2026-12-26 21:48 UTC
- Literature: arXiv API search for rotating AdS Penrose / area-spin inequalities. Opened hep-th/9811056 (Kerr-AdS4 action changes sign at r+=1), hep-th/0408217 (beta, Omega, action: same as mine), 1106.3743 (Lemma 1 = stability inequality used in Theorem B), 1707.09398 (Cha-Khuri). IMPORTANT CREDIT: Cha-Khuri eq. "smarr" already states the generalised AdS Penrose inequality with J and Q as a conjecture, saturated by Kerr-Newman-AdS; at Q=0, lambda=1 it equals E^2>=s(1+s)^2/4+(1+s)j^2/s (sympy difference 0). They call the physical motivation weak because of AdS instability.
- Production search stopped by me after ~5 min (155 runs, moved to data/prelim/): 151 runs end with fine-grid D<1e-6; 4 end on the mean-convexity boundary with D=0.106 (s=0.1,x=0.2), 0.103 (0.3,0.2), 4.6e-4 (1,0.2), 0.141 (10,0.4). No D<0 beyond -2.7e-16. They were labelled "conv" although they hit the iteration limit (label bug).
- WEAKNESS found: the penalty 10*nu*sum(w q^2) starts at weight 1e-2 and pulls to q=0, which here IS Kerr-AdS. So this batch is biased towards the expected answer. Rerun with penalty weight 1e-6 -> 1e-8, separate from the barrier.

## 2026-12-26 21:50 UTC
- Penalty decoupled (weight 1e-6 -> 1e-8, size at start <=2e-6 against D0=0.006..0.16), 60 s test (data/weak_test.jsonl): converged runs still reach D=3.4e-10..3.4e-9 (s=0.1,0.3,1,10 at x=0.2), so the penalty did not create the result. Unfinished at 60 s with D>0: (0.1,0.4) 0.111, (1,0.4) 0.049, (3,0.2) 9.0e-6, (30,0.6) 3.5e-6.
- Starts at s=0.01 were undeformed because the spectral-tail condition fails already for tiny deformations (needs more radial nodes: u grows like z^-2 between r+ and the AdS scale). s=0.03 is limited by convexity (10 of 12), as it should be.
- Remaining bias: amplitude and twist barriers are centred at q=0=Kerr; the recentring step uses barrier 1e-2. Now those two barriers get fixed weight min(nu,1e-6). Adding independent random-sampling mode ("sample").

## 2026-12-26 21:51 UTC
- "sample" mode (data/sample.jsonl, seeds 300-305, 55 s x 6 cores): see count printed below; every random admissible datum has D>0, smallest 4.62e-5 (s=10,x=0), largest 1.78. Few samples at x>=0.8 (24) and s=0.03 (8), so those corners are thinly covered.
- Unbiased descents (data/weak_test2.jsonl): (0.1,0.4) D0=7.8e-3 -> 1.0e-9 (converged); (0.1,0.4) D0=2.6e-2 -> 2.7e-6 and (1,0.4) D0=3.8e-2 -> 2.9e-4, both still decreasing at the time limit.
- Started unbiased production search in background: 8 processes x 1500 s -> data/prod_*.jsonl (grids 28x22 to 44x20, basis 4x5; 3x4 for s=0.01; x up to 0.9).
- Exact sample count: 3162 admissible random data over 29 (s,x) pairs, D in [4.62e-5, 1.78]. (My message to the user said "about 2,750"; that estimate was wrong.)

## 2026-12-26 21:59 UTC
- solution/check_theory.py written. It exposed two errors of mine:
  (1) CORRECTION to the 21:17 and earlier entries: "ratio U*/f <= 2.22" is WRONG (coarse q grid). The ratio peaks where the two upper bounds cross, see next lines for the value (about 2.55 near q=0.165).
  (2) Rigidity case of Theorem B: equality in Cauchy-Schwarz means Omega_phi = kappa B/alpha^2, not kappa B/alpha^4 as I had noted. The inequality itself does not use this.
- New lemma (monotonicity in the product order of (q,j)): a competitor must have j_SR(s) < j <= g(s), i.e. more spin than the omega=1 Kerr-AdS hole of the same area.

## 2026-12-26 22:00 UTC
- check_theory.py: 25/25 checks pass (10 s; output data/check_theory_output.txt). Corrected: max U*/f = 2.5527 at q=0.164883 (crossing of the two bounds), max U*-f = 0.2292 at q=0.877.
- Unbiased production search stopped by me after ~7 min: 56 runs (data/prelim2/), 40 with |D_fine|<1e-6, 16 stopped on the mean-convexity boundary with D_fine from 2.8e-6 to 3.7e-2, none negative beyond -4.7e-13. The boundary refers to the coordinate surfaces r=const only, i.e. it is a gauge restriction. Next: let the foliation F(sg,x)=const vary as extra optimisation variables, condition div(grad F/|grad F|)>0.

## 2026-12-26 22:02 UTC
- kads.py: admissibility now "some smooth foliation F=const with div(grad F/|grad F|)>0 exists" (20 extra foliation variables). scripts/fol_test.py: agrees with independent finite-difference mean curvature at 3 points (2.239138/2.239186, 3.749566/3.749724, 4.034059/4.034783); gradient and Hessian with the new variables agree with finite differences (rel. 4e-8, 8e-8).
- 70 s test (data/fol_test.jsonl): 10 runs, all D_fine>0. Several still stop at D=3.5e-6..1.2e-4 because D=0 along the whole Kerr-AdS family: they drift in area (s_end/S down to 0.09) until the basis or the class boundary stops them.
- Fix: hold s at a random target s_t in [0.75,1.33]*s0 (term (ln s/s_t)^2, zero for every datum with s=s_t, so no bias towards Kerr). The expected minimum Kerr(s_t,j) is then NOT the background q=0.

## 2026-12-26 22:06 UTC
- Area held at random target s_t (data/fix_test.jsonl, data/lim_test.jsonl): converged runs hit s/s_t=1.0000 with |D_fine|<=4e-9 mostly (3 at ~1e-6 for s=3,x=0.6), i.e. they find Kerr-AdS(s_t,j), not the background.
- Diagnosis of stalled runs: 9 of the 11 endpoints with D_fine>1e-7 are limited by the artificial amplitude bound |a|^2+|b|^2<1.5^2, reached by A (max coefficient up to 10) = coordinate freedom left by a diagonal metric ansatz; 1 by convexity, 1 not limited (D=1.6e-7).
- Fix: gauge A=0 (linearised gauge condition is elliptic: 4 xi_ss+2 d_x((E/G) xi_x)=..., so attainable near the background); search variables are now b, h and the foliation only.

## 2026-12-26 22:07 UTC
- First A=0 attempt crashed (my inline comment cut the line, no data). Second attempt (data/a0_test.jsonl) FAILED for a good reason: runs could not reach the target area (s/s_t=1.18..1.33 with D~1e-4) or stopped at D~1e-3..1e-2. A=0 is not attainable in general: integrating the spherical part of the gauge condition gives xi(1)-xi(0)=(1/4) int f, a one-dimensional obstruction (conformal modulus of the orbit space, the analogue of rho0). So data/a0_test.jsonl is a test of an over-restricted class.
- Fix: gauge a = A0 z^3 with one free constant A0.

## 2026-12-26 22:09 UTC
- Gauge a=A0 z^3 (data/a1_test.jsonl, 22 runs): 17 converge to interior minima with positive Hessian and s/s_t within 1.3%; D_fine from -5.9e-11 to 2.3e-3. D is larger when s_t is further from s0 (s_t/s0=0.75: 3.2e-4; 1.02: 6.3e-6 at s=1), consistent with basis truncation (to be tested with larger bases). 5 stop at the class boundary (convexity or twist limit) with D=9.1e-3, 1.6e-2, 4.3e-2, 6.0e-2 or at the time limit; all D>0.
- Final production search started in background: 8 processes, 600 s each -> data/final_*.jsonl.

## 2026-12-26 22:10 UTC
- Novelty: more arXiv queries for a Lambda<0 area-spin inequality: nothing. Opened arXiv:2512.07825 (Bakhtiarizadeh, Dec 2025): different inequality 4 pi J^2/(3MV)<1 with the thermodynamic volume, for known solutions; no overlap with Theorem B. Read the exact "open" statements in 1501.07243 Sect. 6 and 1710.04457 (problem list) and the abstract of 2502.01723. Opened 1402.4317 (Ambrozio: Penrose inequality for small perturbations of Schwarzschild-AdS, J=0, time-symmetric) and hep-th/9810200 (Peet-Ross: localized vs smeared black holes, microcanonical).

## 2026-12-26 22:11 UTC
- Simplification: by the identity q^2-s(1+s)/4=(j-sq)^2/(s(1+s)) on the Kerr mass shell, E_Kerr(s,j)-j >= sqrt(s(1+s))/2 for ALL j. So the conclusion S=A_c/4G needs only (N): E-J >= sqrt(s(1+s))/2 for stationary axisymmetric holes, and conversely (N) follows from the claim. The Cha-Khuri conjecture implies (N).
- status.json updated.

## 2026-12-26 22:19 UTC
- README.md and solution/solution.md first complete drafts written (numerics, reproduction, references sections still to fill).
- Final search batch 1 (seeds 600-607) finished; summary in data/final_batch1_summary.txt.
- Found: some descents of batch 1 started from UNDEFORMED Kerr-AdS4 (lam=0): the spectral-tail criterion refused every random deformation. scripts/slack_kerr.py shows why: tail in x is 1e-8..1e-6 on 32x26 at s=10,30 and at x=0.95, against 1e-10..1e-9 on 44x34. These descents only test paths between Kerr(s) and Kerr(tau s) and must be counted separately.
- Batch 2 started on finer grids, concentrated on the window j_SR<j<g and near-extremal spins (x=0.7..0.95), seeds 700-707.

## 2026-12-26 22:31 UTC
- CORRECTION (found by the basis-convergence test that was still open). Descents with target area s_t != s0 ended at D~1e-4..3e-3. I had put this down to basis truncation. Test: constrained critical point reached from Kerr(s0,j) when the area is moved to tau*s0, S=1 x=0.4 tau=0.85 (kads_newton.py basis): with the gauge a=A0 z^3 used in the "final" runs D=3.560e-4, 3.525e-4, 3.523e-4 for bases 3x4, 4x5, 5x6, i.e. it does NOT go to 0. With a=z^3 alpha(x): 5.7e-6, 1.4e-6, 4.6e-8, 3.2e-9 (bases 3x4,4x5,5x6,6x8, fine grid). With general a: 1.7e-6, 3.1e-8.
  Reason: a=A0 z^3 is one gauge condition too many. For orthogonal coordinates write xi=(d_r chi,-d_x chi); the condition fixes chi by an elliptic equation, but both components of xi must vanish at infinity, so one function of x has to stay free. Hence alpha(x).
  Consequence: runs with seeds 600-607 and 700-707 explored a smaller class than the general t-phi symmetric one. Their data are valid initial data with D>0 (no violation), but the claim is weaker than I thought. Moved to data/restricted_gauge/. Batch 2 stopped.
- A Hessian eigenvalue -1.0e-3 (basis 6x8, grid 28x22, S=1 x=0.4) is a grid artefact: all eigenvalues positive on 34x26, 40x30, 46x36, 34x34, and the spectrum is stable there.
- Tried: Newton search for critical points of any index, with and without deflation of the Kerr root (kads_newton.py search). It finds saddles with D>0 and ~10 negative directions whose D drops by ~3 when the basis is enlarged (6.1e-3->1.8e-3, 1.8e-3->6.7e-4, 7.9e-3->2.6e-3): basis artefacts. Not useful for the question, because a competitor with D<0 lowers the minimum anyway. Not used in the write-up.
- check_canonical.py: PASS. The full canonical statement (Kerr-AdS action also for beta<beta_HP) does not lower the bound min{(e^2-j^2)/e, s_SR(e)} anywhere in the band sample.
- Batch 3 started (corrected gauge, finer grids, target areas kept below the extremality bound), seeds 800-807, files data/final_*.jsonl.

## 2026-12-26 22:40 UTC
- Opened arXiv:1903.00555 (Engelhardt-Horowitz), before only the abstract. Their construction keeps all asymptotic charges of the exterior of an apparent horizon and gives a CFT state with entropy A/4G. So (i) it supports the assumption "a hole of area A accounts for e^{A/4G} states" of Theorem C, now called (H4); (ii) with Theorem A it gives A/4pi <= min{(e^2-j^2)/e, s_SR(e)} for any data with an apparent horizon in the band; (iii) the core rule implies the inequality (*) E-J>=sqrt(s(1+s))/2 for ALL such data, so one violating data set refutes it. They discuss fixed E only; (*) is not in the paper.
- Checked for overlap: 2512.00158 (large spin with twist ~ sqrt(J)), 2603.10197 (pp-wave limit): no bound of the type of Theorem A.
- check_deformed.py: generic tensor code on deformed spinning data, s0=1 j/g=0.6: Hamiltonian constraint 8e-7 relative (off-node), momentum constraint 1e-15, trK=0, horizon mean curvature 1e-13, area 7e-16, J 4e-15. Other cases to be run in parallel after the search.
- Notation: the inequality (N) is now called (*) [star] in the text, to avoid confusion with N(E,J).

## 2026-12-26 22:43 UTC
- New Proposition D: on the omega=1 Kerr-AdS4 hole -g(K,K)=(r-r+)[r+ + y +(2r+^3+6r+^2 y+4r+ y^2+y^3)x^2+(r+^5+r+^4 y)x^4]/(r^2+a^2x^2)>0, y=r-r+, K=d_t+d_phi (check_core_local.py PASS; identity re-checked with sympy). With the first law: small DEC matter obeys delta(E-J)>=kappa dA/(8 pi G), so (*) holds to first order. Opened hep-th/9908109 (Hawking-Reall), which uses the same mechanism against superradiance.
- Chain running: grid batch 3 -> checks -> basis -> hess -> sample -> window (scripts/chain.sh).

## 2026-12-26 22:47 UTC
- Theorem B tested on initial data: 10 descents (data/restricted_gauge/final2_*.jsonl and others) had target areas with j/g(s_target) between 1.002 and 1.275, i.e. beyond the bound. All stopped at j/g(s_end)=0.9975..0.9998. Largest j/g(s_end) over 221 descents: 0.9998.
- Independent referee (separate agent, own checks, no network) started on Sections 0-5, 7, 8 of solution.md; report goes to review/report.md.

## 2026-12-26 22:51 UTC
- Batch 3 (corrected gauge a=z^3 alpha(x), seeds 800-807, 20 min on 8 CPUs) finished: 154 descents from random starts (start D0 median 8.9e-3, max 0.58) at 27 (s0,j/g) pairs, s0=0.01..10, j/g=0..0.9. 127 interior minima: D_fine -1.1e-10..2.0e-4, median 5.7e-8. 27 stopped at the class boundary or time limit: D_fine 8.9e-7..2.0e-1 (inconclusive). No violation, no unresolved case. Smallest (E-J)/(sqrt(s(1+s))/2) at an endpoint: 1.00000102. Summary: data/final_summary.txt.

## 2026-12-26 22:54 UTC
- Basis convergence (kads_newton.py basis, files data/checks/basis_*.txt): constrained minimum near Kerr when the area is moved from s0 to tau*s0, D on the finer grid, bases 3x4, 4x5, 5x6, 6x8:
  s0=.01 x=.6 tau=.85: 2.3e-7, 1.1e-8, -4.1e-10, 2.7e-10;  s0=.1 x=.6 tau=.85: 6.3e-7, 1.4e-7, 1.1e-8, 1.8e-10;  s0=1 x=.6 tau=.85: 1.7e-5, 1.1e-5, 1.1e-6, 6.0e-8
  s0=1 x=.8 tau=1.2: 2.9e-5, 1.1e-5, 9.5e-7, 2.6e-7;  s0=3 x=.6 tau=.85: 6.3e-5, 4.4e-5, 6.9e-6, 7.5e-7;  s0=10 x=.6 tau=1.15: 6.2e-5, 1.3e-5, 1.6e-6, 1.1e-6
  old gauge a=A0 z^3, s0=1 x=.6 tau=.85: 2.834e-4, 2.800e-4, 2.790e-4, 2.788e-4 (does not converge to 0).
  Lowest Hessian eigenvalue at fixed area positive in every case.
- check_deformed.py: the residual of the Hamiltonian constraint falls from 8.1e-7 (34x28) to 4.1e-10 (42x38). FIX: three cases printed nan for the horizon mean curvature (0/0 in g_rr exactly at the horizon) and the PASS line did not notice. Now only the angular components are used there, and nan fails the test. Cases 1-3 rerun.
- kads_test.py a, b rerun with the final code: Jacobian 4e-16, gradient -0.0124845568/-0.0124845457, Hessian 3.00626157/3.00626093, cross-check with pi_solver to <=1e-9 in E and <=4e-10 in s.

## 2026-12-26 22:58 UTC
- Hessian of E at exact Kerr-AdS4, at FIXED area and spin, gauge a=z^3 alpha(x), basis 6x8 (104 parameters for J>0), grid 44x38 (kads_newton.py hess; data/checks/hess_*.jsonl): strictly positive at all 56 points s in {.01,.03,.1,.3,1,3,10,30} x j/g in {0,.2,.4,.6,.8,.9,.95}. Lowest eigenvalue 8.6e-8 (s=.01, j=0). Finer grids (56x38 at s=.01, 52x44 at s=1, 44x50 at s=30) reproduce the quoted digits. The lowest eigenvalue falls with the basis size (1.4e-4 for 4x5, 3e-5 for 5x6, 5e-6 for 6x8 at s=1 x=.6), as expected for a coefficient norm.
  Earlier versions of this table had +-1e-9 eigenvalues: first gauge directions (all coefficients of a kept), then the flat direction along the Kerr-AdS4 family (area not fixed). Both removed.

## 2026-12-26 23:00 UTC
- Opened arXiv:2205.02801 (Graf-Holzegel). Main theorem: (1) on every subextremal Kerr-AdS4 there are no real-frequency Teukolsky modes except modes stationary w.r.t. the Hawking field K; (2) those are excluded if they are also time-independent, or if a<=k r+^2 and (a k<=1/20 or a<=k r+^2/4). Consequence used in Section 5: no stationary axisymmetric family branches off Kerr-AdS4 (at the level of Teukolsky scalars), so a competitor must be a disconnected family. At omega=1 a=r+^2, so only a<=1/20 (s<=1/19) helps for non-axisymmetric branches.
- Plain sampling with the final code: 1682 admissible data at 36 pairs, D from 6.36e-5 to 1.32, all >0 (data/checks/sample_*.jsonl).
- Section 2: remark that (H2) is used only near two points of the omega=1 curve. Section 4: symmetry-free form of the equivalence.
- Window search (random s0 and j/g in the window of Theorem C(b), seeds 900-907, 30 min) running since 22:58.

## 2026-12-26 23:08 UTC
- New independent check of the ENERGY formula for deformed spinning data (check_energy.py): Hamiltonian boundary term relative to the Kerr-AdS4 slice, with the lapse of d_T, evaluated by automatic differentiation on spheres z=r+/r=.04,.02,.01,.005 and extrapolated. Six cases (s0=.1,.3,1,3,10 with j/g=.4..95, and s0=1 J=0): relative difference in G dE 2.6e-12 .. 7.5e-9. Before this the formula had been checked only for J=0 (second solver) and along the Kerr family.
  Two mistakes in the check itself on the way: (1) wrong index order in the Christoffel symbols gave differences of 66-92 percent; (2) Richardson extrapolation with powers z, z^2 although the error is z^3, which left 1e-6..1e-5. The energy formula in kads.py was right and was not changed.

## 2026-12-26 23:35:23 UTC: referee report, literature re-check, window search
- Read review/report.md (independent agent, own scripts). No error found in Lemma 1, Theorems A-C, Prop. D. Wrong or too strong as written: (2.1) "the two sides agree" in Section 0; (4.2) "cannot branch off at any charges"; (4.3) "near cores". Several missing disclosures. All points accepted after own check (scripts/verify_report.py: identities of points 2.3 and 2.4 are exact; tau<1 at 2000 of 2000 random band points).
- Hennig arXiv:1402.5198 opened: he derives the uncharged case of Theorem B's inequality for Kerr-Newman-AdS and conjectures it for general holes with Lambda<0; he also shows equality for every degenerate stationary axisymmetric hole (from Kunduri-Lucietti arXiv:0806.2051). So Theorem B is a PROOF of a published conjecture (Q=0), not a new inequality. Text must say so.
- INSPIRE novelty search for Theorem B redone (earlier queries were malformed and returned 0 hits): lists of papers citing 1402.5198 (15), 1501.07243 (15), 1710.04457 (28) and two title searches, saved in sources/lit/inspire/theoremB_novelty.txt. No proof for Lambda<0 in 4D found. Abstracts of 2609.14108, 2610.35264, 1712.01764, 2310.19900, 2205.09737 read: no overlap.
- Figueras-Rossi arXiv:2311.14167 opened: "nonlinear instability" of Kerr-AdS4 with Omega_H<1. Their dominant non-decaying deformation is l=m=1 and their late-time fit has frequencies 1 and 2. In every CFT3 on R x S^2 the l=1 moment of T_tt obeys e''=-e (checked: D_iD_jY1=-g_ijY1, scripts/verify_l1_mode.py), so this mode is centre-of-mass motion and cannot decay. The weaker l=m=4,6,8 modes are not explained by this.
- Window search ended 23:26:41 UTC: data/window_summary.txt. 131 random descents + 2 undeformed starts, no violation.

## 2026-12-26 23:52:40 UTC: zero modes of the core, cleaner check scripts, hit-and-run search started
- New solution/check_zero_modes.py: horizon-stationary vacuum modes of Kerr-AdS4 with w<=1 from the Teukolsky equations and boundary conditions of arXiv:1312.5323. Bugs met on the way: (i) 48 angular nodes are too few for a>0.95, gave Lambda_1<0 and fake sign changes; (ii) collocation gave a spurious eigenvalue at m=20, replaced by a symmetric Galerkin method (agrees with collocation to 1e-11 where both work); (iii) beta_s passes through infinity at Lambda_2=0, which flipped the sign of my first indicator without a mode; now F=rho*Lambda_2. Strong check: phase of (b-beta_s)/(b-beta_v) = arg(sqrt(Lambda_1)+12iM Xi w)-pi/2 to 1e-9 everywhere. Result: F>0 at 72000 combinations with w<=1 and at 9450 combinations on the cores (a=.002...97, i.e. s up to 32, m<=30). Onset curves at w>1: 1.4745, 1.3252 (l=m=2,3, r+=.05), limits 1+1/m and 1+2/m, m=2 and m=3 curves cross near r+=.4, as in the paper. Output data/checks/zero_modes.txt.
- check_theory.py rewritten in the order of the text; it now contains the former check_canonical.py (as exact identities) and check_core_local.py. test_monotone.py and test_AJ_numeric.py tidied; test_monotone now also tests N(E+1,J)>=N(E,J). All PASS, outputs stored in data/checks.
- Core plus distant matter with charges (d,d): eps^2-eps_K(s,j)^2 = -d^2/s < 0 (exact). So the Cha-Khuri form with TOTAL spin fails for data whose matter or waves carry spin; they state it for axisymmetric data. (*) is not affected.
- kads_search.py rewritten in readable form; reproduces stored runs (seeds 803, 900) digit for digit where no time limit acts. New mode 'walk' (hit-and-run starts, D0 typically .02-.5). Trial: scripts/hitrun_trial.py. Batch started: seeds 1000-1007, 45 min.

## 2026-12-27 00:48:41 UTC: text rewritten, weaker assumptions for Theorem A, hit-and-run batch, near-extremal batch
- solution.md, README.md, status.json rewritten with all corrections of the referee report (review/report.md).
- Theorem A split by assumption. The main bound f(q) <= s < f(q)+1/2 needs only (H0) (a Kerr-AdS4 hole accounts for e^{A/4G} states) and (H1) (Hawking-Page). Dominance of Kerr-AdS4 outside the band, (H2), is used only for s <= s_SR(eps). Theorem C(c) restated for holes with charges in the band; it does not use (H1).
- New remark: if all data in the band evolve to a Kerr-AdS4 hole plus matter with E>=|J|, the area theorem and (K2) give (*).
- Hit-and-run batch (seeds 1000-1007, 23:52:38-00:35:53): data/walk_summary.txt. 97 random descents, s0=0.0105-20.1, j/g=0.20-0.95, D0 median 5.7e-2, max 0.57; 86 interior end points D 2.5e-12..5.2e-5; 11 stopped at the edge or time limit with D 8.5e-8..8.7e-2; plus 3 undeformed starts (stopped, D 3.6e-4..8.4e-4). No violation.
- summarize_search.py rewritten in readable form (it ignored mode 'walk'); reproduces final_summary.txt and window_summary.txt exactly.
- Gap found: an extremal competitor that violates (*) shows up as D<0 only for j/g > x_e(s), with x_e=.935,.974,.9915,.997 at s=1,3,10,30. Earlier batches stop at j/g=.95. New mode 'edge'.
  Failed designs: (1) isotropic hit-and-run from a near-extremal background: D0 only 1e-4..1e-3, steps hit the edge at once; (2) directions from the barrier Hessian: Hessian indefinite (17 negative eigenvalues), all steps zero; (3) directions vanishing at the horizon: better at s<2, zero steps at s>=10. Reason: at fixed J the extremal area is the smallest one allowed, so near-extremal data lie on the boundary of the admissible set.
  Working design: far start on a background with j/g=0.8-0.95, target area at j/g(s_target) in [max(.95,x_e),.9985]. Trial (19 descents): 12 interior end points D 4e-8..1.7e-5. Batch started 00:48:24, seeds 1100-1106, 60 min, data/edge_*.
- Second cold read of the final text by a fresh agent started 00:29 (report will be review/report2.md).

### 2026-12-27 01:52:16 UTC — near-extremal batch, second referee report, control runs (entries for 00:49–01:52 written now)
- Second referee pass (separate agent, clean copy; report in `review/report2.md`, its scripts in `review/scripts2/`): re-derived Theorem A, C, the model with u, the extremal threshold x_e, and the zero modes with its own solver; found no wrong theorem. Points accepted after my own check and corrected in the text: (H1) is itself a dominance statement; missing assumptions in the short summaries; the largest interior end-point D (2.0e-4) is basis error; the earlier set with the narrower gauge has 198 descents (not 164) with interior D up to 3e-3; the inconclusive (stopped) runs must be mentioned; scan range of the zero modes; the comparison with the quasi-normal ringing in [FR].
- Basis check of the largest interior end point (s0=10, j/g=0.4, s/s0=0.76): D = 2.146e-4 (basis 4x5), 3.739e-5 (5x6), 6.382e-6 (6x8) -> `data/checks/basis_7.txt`.
- Control: same search without the outer-minimising condition (`run_numerics.sh control`): 5 descents, 4 end with D<0 (-0.149, -0.073, -0.0067, -0.021), smallest N=0.848 -> `data/control/`. So the search does find violations when they exist, and the condition is needed.
- Near-extremal batch (`run_numerics.sh edge`, started 00:48:24, ended 01:47:50, 7 processes): 103 descents from starts at j/g(s0)=0.80-0.95 to target areas with j/g(s) up to 0.9985; 75 interior end points D=1.4e-9..2.0e-5, 28 stopped with D=5.5e-6..8.8e-2; largest j/g(s) at an end point 0.9965; no violation -> `data/edge_summary.txt`.
- Totals of the four batches (random deformed starts): 485 descents, 393 interior, 92 stopped at the edge of the class or at the time limit. No D < -1e-7.
- Designs for near-extremal starts that failed: isotropic walk from a near-extremal background; directions from the barrier Hessian (indefinite); directions vanishing at the horizon (zero step lengths for s>=10).
- New check `check_endpoints.py` (is the end point the critical point connected to Kerr-AdS4?): finished for the grid batch and two files of the window batch, 190 runs: 158 of 158 interior end points are that critical point; the rest is running on 7 cores.
- Null-shell test started (scripts/shell): formulas validated against spheres, light cones with arbitrary cross-section and a shell from the light cone of an orbiting point; first minimisation at s~1: smallest G(E-J)/(sqrt(s(1+s))/2) = 1.38 (L=2), with the shell energy density slightly negative between grid nodes, so a finer grid is needed.

### 2026-12-27 02:43:12 UTC — end-point check finished; null-shell test of (*)
- `check_endpoints.py` finished for all 485 descents (`data/endpoints/endpoints.jsonl`, `summary.txt`): 393 of 393 interior end points are the critical point connected to Kerr-AdS4 (coefficients agree to 1.2e-8, D_end-D_K <= 5.6e-9, lowest Hessian eigenvalue > 0). Of the 92 stopped runs, 25 lead to the same point under Newton iteration, 67 do not (44 of these do not converge, 23 converge to another critical point).
- The 23 other critical points (`scripts/other_roots.py`, `data/other_roots/`): all have D > 0, 2-15 negative Hessian eigenvalues, coordinate spheres not mean convex; on larger bases D falls (e.g. 2.2e-3 -> 7.5e-4 -> 3.2e-4) and the number of negative eigenvalues grows. No threat to (*).
- Sources opened for the null-shell part (LaTeX from arXiv, sources/lit/): 2611.08609 (Wan, Wang: Gibbons-Penrose inequality in Minkowski proved, Nov 2026), 1209.0438 (de Lima, Girao), 2404.08410 (Harvie), 1210.1853 (Dolbeault, Esteban, Kowalczyk, Loss: sharp interpolation inequality on spheres), 1307.4239 (Natario). First guess of the arXiv number of the last paper (1301.2153) was wrong: that is an astronomy paper; not used. Also fetched, not yet read: 1106.2683, 0906.5566.
- Exact identities for null shells in AdS4 with P normalised by K.P=1 (K = d_t+d_phi): 8 pi G(E-J) = (1/2) int tr M (N^2+|Y|^2), area = int det M, int (N^2+<Mc,Y>) = 4 pi + area. Checked numerically to 1e-14 relative (`scripts/shell/ident.py`). Hence (*) for shells <=> (8 pi G(E-J))^2 >= A(A+4 pi).
- Second, independent shell code `scripts/shell/surf.py` (surface as a graph over S^2 instead of a cut of the boundary): agrees with the first code to 9 digits on spinning non-axisymmetric data.
- First minimisations of N = 8 pi G(E-J)/sqrt(A(A+4pi)) (L=4): N>1 always, but the minimum falls with resolution (s=1: 1.3845 (L=2), 1.2915 (L=4), 1.2482 (L=6)), so not converged. Infinitely long twisted tubes (s -> infinity): minimum N = 1.45351 (4, 8, 16 Fourier modes: 1.45392, 1.45351, 1.45351).
- Failed attempts: general proof of (*) for shells by the method of 2611.08609. The boundary metric of the cut is round in flat space but not in AdS, so the comparison step needs a curvature bound that does not hold in general.

### 2026-12-27 03:43:32 UTC — null shells: results since 02:43
- Continuation in the resolution (scripts/shell/surf_cont.py, surfaces as radial graphs, even in z and under rotation by pi; L = 4, 6, 8, 10; data/shells/c_*): smallest N = 8 pi G(E-J)/sqrt(A(A+4 pi)): s=.03: 1.0149, 1.0143, 1.0138, 1.0135; s=.1: 1.0448, 1.0437, 1.0412, 1.0404; s=.3: 1.1229, 1.1135, 1.1065, 1.1016; s=.6: 1.1958, 1.1767, 1.1718, 1.1719; s=1: 1.2915, 1.2482, 1.2314, 1.2263; s=2: 1.4925, 1.4086, 1.3629, 1.3268; s=4: 1.8217, 1.7111, 1.5939, 1.5393; s=10: 2.5725, 2.4045, 2.2166, 2.1554. Always > 1; not converged for s >= 1 because the minimisers are long rotating bars, badly described by radial graphs.
- Random starts at L=5 without any symmetry (s=.3, 1, 3) and at L=6 even in z (data/shells/r_*): nothing below the symmetric minima, e.g. s=.3: 1.112451 in six of six runs.
- New parametrisation for long bars (scripts/shell/bar.py): s=1: 1.2238 (L=4), 1.2228 (6), 1.2147 (8); s=3: 1.3442, 1.3398, 1.3387. Scan s=.03-100 running.
- hess_sphere.py: the round shell is unstable against high-m modes at every s tested (the term -J has one more derivative than E). The gain is limited by the conditions 'no caustic' and 'positive energy'.
- Proof found for a class: with c0 = sqrt(s/(1+s)), E-J minus the bound is the integral of a quadratic form in the tangential part of K; it is non-negative pointwise if the eigenvalues k1<=k2 of the null second fundamental form (normalised with K.P=1) obey (k1+k2)^2 >= 2 c0 (k1+k2) k1 k2 + c0^2 k2^2, e.g. if k2 <= 3/4.
- Small shells: expansion N = 1 + s(1/2 + <f>) for wrinkles of angular size sqrt(s) derived; agrees with the exact code up to O(s^2) (scripts/shell/small_check.py). Exact identity for <f> found and checked on random periodic functions (/tmp/ident_cell.py -> will go to solution/). It gives <f> >= -2/3 |w|^2, hence N >= 1 + s/18. Numerical minimum of the cell problem: -0.3423 (1D, extrapolated), and two-dimensional patterns do no better (cell2d.py, 4 and 8 modes): N >= 1 + 0.27 s.
- Failed: (1) proof through growth of N under outward displacement of the shell: my first formula for the derivative had the wrong sign of the |zeta|^2 term (found by a numerical check), and with the right sign the growth is not guaranteed; (2) transport-map proof for all shells in the frame of K: the map K-frame direction -> sphere has an antisymmetric part in its derivative, which spoils the last inequality for facetted shells.

## 2026-12-27 04:18:41 UTC - null shells: universal bound, clean script, final runs started
- **New (proved): Theorem E(i).** For every null shell with chibar >= 0 (no caustic outside), any shape/spin/size: A + int P_z^2 dA <= 8 pi G (E-J), i.e. S <= 2 pi (E-J).
  Proof: with c = tangential part of KK P (K-gauge), div c = -(1+P_z^2) + z P_z trchibar + <cof chibar c, V>  [identity (3)]; integrate; z P_z trchibar + <cof chibar c,V> <= trchibar sqrt(z^2+|V|^2) sqrt(P_z^2+|c|^2) <= trchibar (1+z^2+|V|^2)/2, because |c|^2+P_z^2 = 1; then identity (1).
  Consequence: margin N >= sqrt(s/(1+s)); s <= 2q < f(q) + 1/2, so a shell can exceed the bound (*) by at most pi/(2G) in entropy.
- Old Theorem E(i) restated with the sharp form of the curvature bound: chibar <= (4+3s)/(4 sqrt(s(1+s))) => (*).  (min over eigenvalue ratio is at the umbilic point; checked analytically.)
- Small-shell functional in a positive form: (N-1)/s -> < trchi |v|^2/2 + C(v,y)/2 + |y|^2 det chi/4 >, y = dp - w, v = w - dtau, chi = 1 - D^2 p, C = cof chi; the constants cancel exactly (1/2 - 3/4*2/3 = 0). Lower bound improved from 1/18 to 1/12.
- New script solution/shells.py (modes check, minimise, table, tube, cell): 'check' takes 21 s, all pass (identities (1)-(3) to 1e-14 on random moved surfaces; E, J of moved round spheres; Theorem E(i)-(v)).
- Tubes from random starts without symmetry: N = 1.453558 / 1.453516 / 1.453511 for 4/8/16 Fourier modes; pitch b -> 0.
- Exploratory bar.py scan (data/shells/exploratory/bar_*): N = 1.0140 (s=.03), 1.0406 (.1), 1.0968 (.3), 1.1591 (.6), 1.2147 (1), 1.3379 (3), 1.3777 (5), 1.4090 (9), 1.4336 (20), 1.4406 (30, L=10); rises to the tube value. s=2 random starts were under-resolved (coarse and fine grid disagree) - not used.
- bar parametrisation without symmetry ('free', L=4, s=1): random asymmetric start -> N = 1.223725, same as symmetric family (1.223722).
- Correction to the 02:43 entry: the 23 other critical points have 2 to 19 (not 2-15) negative Hessian eigenvalues.
- Final null-shell runs started 04:16 (run_numerics.sh shells, output data/shells/shells_*.{jsonl,txt}); earlier exploratory output moved to data/shells/exploratory/.
- Tried and not completed: full proof of (*) for all null shells by an ABP/degree argument (Wan-Wang). Obstruction: the flat frame gives M = N chibar - P_z(t + sigma J) (non-symmetric) and terms linear in V that are not multiplied by chibar, so no pointwise inequality holds on facets.

## 2026-12-27 05:18:33 UTC - null shells: (*) proved for all shells with s >= 9/7
- **New (proved): Theorem E(i), first bound improved from A <= 8 pi G (E-J) to A <= 6 pi G (E-J) for every null shell.** So (*) holds for every shell with A >= 36 pi/7 (s >= 9/7), any shape, spin, curvature. For smaller shells the excess over the core is at most (1/2 - sqrt(7)/8) pi/G = 0.169 pi/G.
  How: all divergence identities linear in the curvature whose multipliers are functions of (z, P_z): fields c, *c, *V. New identities: Dz = P_z V - z c + *c; DP_z = chi w + P_z c; div *c = -P_z theta + <cof chi V, *c>; div *V = 2(V.*c - P_z). The best multipliers solve a convex problem.
  Optimisation (scripts/dual/*.py, solved with Clarabel): multipliers of P_z only, C = 1.246 (degree 7) / 1.263 (degree 11) / 1.344 (with the second function h); of (z, P_z): C = 1.3986 (converged: 1.3981, 1.3986). With theta_k >= 0 used as well: 1.4006 (scripts/dual/sig.py), so not worth it. C = sqrt 2 (s >= 1) is out of reach of the method.
  Simple ansatz Phi = C/(1+p), Q = -(a+bz)/(1+p)^2: best C = 1.3358 numerically. Chosen: C = 4/3, a = 5/7, b = 8/15.
  Proof of positivity: 4x4 Gram matrix, polynomial in p, S = 3/10; leading minors of degree 3, 6, 9, 12 without root in [0,1] (Sturm, exact). In check_theory.py (Section 7). All PASS.
  Pointwise check against automatic differentiation on random moving surfaces: relative error 8.5e-15 (shells.py check, now about 1.5 min because of compilation).
- First tries that failed or were discarded: cvxpy version of the optimisation (killed, out of memory; no other process affected); demanding Q(z,0) even in z (not needed, and it slowed the convergence: 1.3947 at degree 13x11).
- Same idea for the curvature condition (ii) at s < 9/7 (scripts/dual/kappa.py): gain only for s > 0.5 (s=0.85: 1.77 instead of 1.31). Not used.
- Earlier today, not logged before: second bound A <= 4 pi G E (Theorem E(i)); shells.py check extended; explicit ridged shells 40-320 ridges (N-1)/s = 0.3148, 0.2985, 0.2943, 0.2933; four more seeds (shells_8..11), first two finished with the same minima; Section 7 inserted in solution.md, Sections renumbered; check_theory.py and check_area_spin_data.py rerun 04:33, all PASS.
- Read Wan-Wang (2611.08609) proof again: ABP argument needs the null Gauss map to have a symmetric derivative and curvature 1 of the target; in AdS4 with K the derivative is N chi - P_z (tanh rho + J/cosh rho). Not adaptable as it stands.
- Tubes without the condition theta_k >= 0: same minimum 1.45356 (4 modes), so that condition is not active there.

## 2026-12-27 05:56:21 UTC
- Null-shell scan finished (`data/shells/run.log`; the script stopped with a syntax error in its very last line because I had edited the file while bash was reading it; all runs, the tubes, the cell problem and the table were already written; `bash -n` is clean now). 76 runs: 58 at s = 0.03 ... 30 in bars/graphs/free form plus repeats with other seeds. Smallest N (fine grid): s = 0.03: 1.013503, 0.1: 1.039410, 0.3: 1.094150, 0.6: 1.155300, 1: 1.217147, 1.5: 1.265492, 2: 1.297235, 3: 1.337860, 4: 1.361773, 6: 1.388648, 9: 1.408950, 13: 1.422557, 20: 1.433290, 30: 1.442325; tubes 1.45351 (one of nine tube runs, 8 modes seed 1, stopped early at 5.44). No N < 1. `shells.py table` now also ignores runs that ended more than 10% away from the target area (one bar run, target 0.1, ended at s = 0.307, N = 1.774).
- Literature check for Theorem E (arXiv API and INSPIRE, queries in scripts/arxiv_search.py and scripts/inspire_q.py; titles of the papers citing hep-th/9701049 (48), 1303.1863 (10), 1608.06092 (5), 1106.2683 (14)). Closest results: 2611.08609 (flat space, all shells), 1608.06092 (Bengtsson, Jakobsson: 2+1-dimensional AdS, all shells, static Killing field, complete proof), 1209.0438 (static slices of AdS4; already used), 1209.0669 (Brendle, Hung, Wang: the same type of inequality in AdS-Schwarzschild). All of them bound E with a static Killing field. No version with E - J found. Opened: 1608.06092, 1209.0669 (LaTeX), 1106.2683 (no shells), hep-th/0506233 (bound on E at fixed area for Kerr-AdS), 1709.02395 (spherical data).
- Attempt to close s < 9/7 by optimal transport (2 h of thought, no code): the proof of 2611.08609 can be read as transport of the area measure to S^2 with cost d^2/2 between null directions. In AdS4 take a cost F([P];y) on the conformal boundary (degree 0 in P). Then the Hessian is symmetric in chi_P automatically, and with a weight omega(P) of degree 3 all terms without chi_P combine to 2 omega L_K F, which integrates to zero if F is invariant under a joint flow. This removes the obstruction noted earlier (terms with V but without chi_P). It gives an exact inequality for all shells, but with the weight omega = (1/cosh beta)^3 <= 1 that falls off away from a base point, so for elongated shells the area is undercounted; and for ridges along meridians the pointwise estimate has zero margin at the equator. So it yields only the regime s -> 0 near round shells. Not used in the text.
- By-product: better and shorter proof of Theorem E (v), margin s/6 instead of s/12: from (B), <|du|^2/4 + du.m v0/2 + m(v0,v0)/3> >= 0 because <m(du,du)> <= (4/3)<|du|^2>, and the rest is >= m(w,w)/2 pointwise. Tests: 4000 + 600 random periodic cells with rho random or optimised (scratch code): smallest I/|w|^2 = 0.636 (claim >= 1/4), both partial inequalities hold.
- `shells.py check`: ALL CHECKS PASS (38 s; stored in data/shells/check.txt).
- Correction to the entry above (2026-12-27 05:56:32 UTC): the count "58" is wrong and has no source. The 76 runs are 21 + 24 (bar scans over all areas, two seeds), 4 x 3 + 4 x 3 (bars at s = 1, 0.3, 0.6, 2 and again 1, 0.3, 0.6, 0.1 with other seeds), 4 (free) and 3 (graph).

### 2026-12-27 06:19:53 UTC — audit of the numbers in Sections 5-6, corollary on large spin
- Independent small script (not kept in the deliverables) recomputed the numbers of Section 5-6 from the stored files: four batches 154/131/97/103 descents, ranges and medians of D and D0, 1682 random data at 36 pairs (D 6.36e-5 to 1.32), 56 Hessians (all eigenvalues > 0), control run (4 of 5 to D<0, -0.1486, ratio 0.848), "D needed" table, onset tables. One slip found: batch 3 starts at s0=0.0105, text said 0.011; corrected to 0.010. Run time of the shell scan in Section 11 corrected (04:16-05:36, about 1 h 20 min).
- Edits since the last entry: Section 5 remark (second order = canonical energy, marked as a sketch), Section 9 item 7 (weak points of Theorem E), Section 10 comparison with the literature on null shells, data/README.md. Removed my own temporary files data/endpoints/ep_* after checking that their 483 records are contained in endpoints.jsonl (485 records).
- Third independent review (null shells and the Section 5 remark) running since 05:59.
- New corollary (Section 2): at fixed q=G(E-J) the entropy does not decrease with J (Lemma 1), so the core rule holds in the whole band iff it holds for j->infinity at each q, i.e. below the extremal Kerr curve. Check: q_ext(s) = (1+s)sqrt(s(2+3s))/2 - g(s) has derivative (6s^2+6s+1)(1/r1-1/r2)/2 > 0 and runs from 0 to infinity (check_theory.py, three new lines, ALL PASS). No Kerr-AdS4 hole found at 300 random points with j > j_ext(q).
- Looked again at s < 9/7 for null shells (30 min, no code): Natario's parallel-surface method (1307.4239) gives a different (logarithmic) inequality in H^3; conformal maps to flat space make facets non-convex, so the theorem of 2611.08609 cannot be used as a black box. Gap stays open.
- Correction to the entry above: the second look at s < 9/7 took about 15 min (between the clock readings 06:01:34 and 06:16:32), not 30 min.

### 2026-12-27 06:25:37 UTC — zero-mode scan extended; mode stability of the cores
- Read the main theorem of arXiv:2205.02801 again: part 1 excludes all real-frequency modes that are not stationary with respect to d_t + w d_phi, on ALL subextremal Kerr-AdS4 holes; their Theorem "fullmode" gets full mode stability from this by continuity in the parameters (for a<=1/20 or a<=r+^2/4, Hawking-Reall bound a<=r+^2 included). So with my scan of zero modes the same continuity argument gives mode stability along the cores. Added to Section 5 (marked [N]).
- check_zero_modes.py: core scan extended from m<=30, 3 lowest l (9450 cases) to m<=60, 8 lowest l (50,400 cases, 105 cores 0.002<=s<=32): F between 4.1e-5 and 1.33, all positive; F changes by at most a factor 2.18 between neighbouring cores; reality test violated by at most 8.8e-9; spectral tail 1.2e-6. The smallest values are at a=0.97, where F falls to zero like a power of 1-a. Other parts of the output unchanged. PASS -> data/checks/zero_modes.txt.
- The first run of the new version hit the 120 s limit because every worker started 64 BLAS threads; the script now sets one thread per process (50 s on 4 CPUs).

### 2026-12-27 06:31:13 UTC — one more failed route for null shells with s < 9/7 (paper calculation, no code)
- Idea: deform the AdS radius (curvature -k, k from 1 to 0) and use the flat theorem of 2611.08609 at k=0. A shell is given by the cut sigma(n) of the boundary and a second function y(n); with S = Hess(sigma)+sigma g0, h_k = g0 - k dsigma^2/(1-k sigma^2), tau = (1-k sigma^2-k|dsigma|^2)^(-1/2) one finds M = chi_P^(-1) = tau (S - y h_k) (static gauge), so facets are preserved and M >= 0 is preserved for decreasing k if y <= 0. This would reduce the problem to d/dk [X^2 - 4 pi A - k A^2] >= 0.
- Why it fails: K = d_t + sqrt(k) d_phi, so X contains a term linear in sqrt(k) times the spin of the shell. For wrinkled nearly round shells N-1 = a0 + a1 R + a2 R^2 with a0 >= 0 (flat) but a1 of either sign, so a violation at some R need not persist to R -> 0. One would need a sharper flat inequality (a0 >= a1^2/4a2). The strengthened inequality in 2611.08609 has the coefficient 1/4 for theta|V|^2, and 1 would be needed here. Not pursued.

### 2026-12-27 07:28:12 UTC — third review received; check of the shell formula; small-shell identities
- Third independent review (review/report3.md, scripts in review/scripts3): no error found in the proofs of Theorem E or identities (1)-(5). One wrong statement in the numerics: for s <= 0.6 the minimisers are not long bars; shells with M-fold ridges found by the reviewer have smaller N (s=0.030: 1.01152, 0.099: 1.03257, 0.297: 1.08609, 0.588: 1.15249). Several missing qualifiers (G1-G5, O1-O5, U1-U3). To be checked and entered now.
- The formula M = tau (S - y h_k) quoted in the 06:31 entry was checked numerically (curvature 1, 0.5, 0.1, 0.01; 20 random points): identities hold to 5.7e-14.
- scripts/small/ident_small.py (06:47): exact identities for shells given by (sigma, y) on the sphere, checked by automatic differentiation for sizes R = 1 ... 0.01: largest violation 8.4e-14. They are the input for an attempt to prove (*) for all sufficiently small shells.

### 2026-12-27 08:03:24 UTC — small shells: proof of N >= 1 + s/6 - K s^(3/2) for ALL shells of bounded extent; review corrections; ridge scan
- **New theorem (replaces the old (v), which covered one family of wrinkled shells):** for every C there is K(C) such that every connected shell that fits into |x|, |X^0| <= C sqrt(s) in the static frame of some point p at rest with K has N >= 1 + s/6 - K(C) s^(3/2). Proof in six steps: (1) Proposition of Wan-Wang (2611.08609, for n=3: int theta/2 + 3/8 int <cof chi v,v> >= sqrt(4 pi A)) carried over to AdS4 with error terms that vanish with x_perp, by optimal transport on S^2 (smoothness of the map: Loeper 1301.6229, Theorem on smooth densities); (2) the unused half of the kinetic energy completes a square with the rotation term; (3) first bounds; (4) Fourier argument on S^2: shell is round up to O(R^2) in L^2; (5) the remaining term is >= (8 pi/3) R^3 - O(R^4), needed is 2 pi R^3; (6) conclusion.
- Slip found by the numerical test (scripts/small/formulas.py, 07:52): the identity int [xN <cof chi v, b^T w> + theta x_perp.w/2] = 0 is exact only in flat space; in AdS4 it holds up to relative O(R^2), which is enough. Key simplification: M(b v) = grad xN - x_perp (exact).
- Checks (solution/check_small_shells.py): all exact formulas to 1e-12 or better on 15 random moving shells; transport inequality with the exact optimal map on 120 strongly deformed axisymmetric shells per size (running).
- Approximation chi >= 0 by chi > 0 made explicit: flow of the conformal Killing field grad(X.e_0) adds a positive multiple of the metric to chi.
- Review 3: findings G1-G5, O1, O3-O5, U2, U3 entered in null_shells.md and solution.md. Optimality of 1/6 checked independently (/tmp/w/opt16.py: 0.2505 |w|^2 -> 1/4). W1, O2, U1: M-fold ridge family added to shells.py; scan running since 07:35 (data/shells/ridges). So far N = 1.01114 (s=.03, M=16), 1.03228 (.1, M=10), 1.0878 (.3, M=4, L=24): confirms the reviewer.

### 2026-12-27 08:12:48 UTC — small-shell theorem written up; bookkeeping test; fourth review started
- null_shells.md: Theorem E (v) replaced by the statement for all small shells of bounded extent, with full proof (formulas (6)-(17), Steps 1-6); the wrinkle expansion is kept only for the optimality of 1/6 and for the numerics. solution.md Sections 0, 7, 9, 10, 11 and data/README.md adapted. check_small_shells.py: ALL PASS (data/checks/small_shells.txt).
- Scratch test of the bookkeeping (each term of the proof on explicit wrinkled shells, 3 patterns, R = 0.1, 0.05, 0.025): remaining term/((8 pi/3)R^3) = 0.998 ... 1.0000; X_B/R^3 < 4e-5; delta/R^5 between -1.2e-3 and 0 and falling; int theta v^2/R^3 and int theta x_perp^2/R^5 bounded; lhs of (14) never below the right side by more than 0.01 R^4.
- Wan-Wang (2611.08609) read again: their auxiliary Proposition for n = 3 is exactly the flat case of inequality (12), with the same constants 1/2 and 3/8 (they use ABP, I use optimal transport). Credited in the text. Loeper 1301.6229 opened for the smoothness of optimal maps on the sphere.
- Independent review of this proof only started 08:10 (review/report4.md). Ridge scan: 14 of 26 runs done.

### 2026-12-27 08:48:27 UTC — fourth review received; corrections entered; resolution of the bar runs
- Fourth independent review (review/report4.md, scripts in review/scripts4), only on Theorem E (v), its proof and the optimality of 1/6: "proved as stated, with small gaps"; no wrong formula, no circular use of a bound, no counterexample. Its exact ridged shells (up to 4 million folds, strictly convex) give (N-1)/s = 0.1731 at s = 1e-6, consistent with the limit 1/6.
- Entered: G1 (cut-off for the ridges near the poles), G2 (choice of the base point p moved before Step 1, so that all bounds refer to the final p), G3 (values of s that are not small), U1 (hypothesis |x_perp| <= 1 in (12) not needed; the length |g b^-1 e - b^T e| = g - 1 is exact, checked on 2000 random b to 1e-12; constant 2 pi in (12) improved to pi/2), U2 (fast shells are not covered either), U3 (sign X.p < 0), U4 (labels in check_small_shells.py), U5 (chi >= delta), U6 (smoothness). check_small_shells.py rerun with the new constant.
- Bars, convergence of N-1 with the degree L = 6, 8, 10: last step 2.4-3.6 % of N-1 for s <= 0.6, at most 0.5 % for 1 <= s <= 20, 1.4 % at s = 30.
- shells.py: new step "strict": the deformation of the best end points is scaled down until all constraints hold on two finer grids, so the tabulated value is an upper bound for the infimum up to quadrature error. Test on one bar at s = 0.03: factor 0.93, N = 1.013737 instead of 1.013503.
- Ridge scan: 18 of 26 runs done. Best so far: 1.01114 (s = .03, M = 16), 1.03228 (.1, M = 10), 1.08318 (.3, M = 5, L = 40), 1.14702 (.6, M = 4, L = 32).
- Theory, no result (08:15-08:45, paper only): looked for a proof of (*) for all null shells with s < 9/7. (a) There is a global orthogonal frame K, W1, W2, grad z of equal length (W1, W2 the other generators of the sl(2) that contains K). It gives a U(1,1)-invariant Gauss map to S^2 with derivative (1-zJ)chi + P_z J. Transport with this map fails on flat parts, where the derivative does not vanish. Transport with the boundary end point of the generators works on flat parts but needs a base point, and fails for far parts. (b) For sections of a fixed null surface that minimise E-J at fixed area, X = 8 pi G(E-J) obeys d(X^2-A^2-4 pi A)/dA = 2 Delta; I could not show Delta >= 0. In flat space Delta has the sign of the deficit itself at a global minimiser, so this only restates the problem.
- Observation: (*) reads X^2 >= A^2 + 4 pi A with X = 8 pi G(E-J). This is the isoperimetric inequality of the hyperbolic plane of curvature -1, with X as length.

## 2026-12-27 09:09:19 UTC — figures, isoperimetric form of (*), corrected numerics text

- Correction of the previous entry: "18 of 26 runs done" counted output files. A file appears after the first degree L. At 09:05 seven runs of the ridge scan were active and three had not started.
- New: `solution/make_figures.py` draws `solution/figures/entropy_bounds.png` (bounds of Theorems A and C relative to the core) and `solution/figures/null_shells.png` (smallest N found per area, proved curve). Both looked at; embedded in the texts.
- Observation (checked in `check_theory.py`, Section 4 block, ALL PASS): (*) is (8 pi G(E-J))^2 >= A^2 + 4 pi A, the isoperimetric inequality of the hyperbolic plane. The core with radius r_+ corresponds to the disc of radius r_+ in the Poincare disc. No proof of (*) came out of it. It is in Section 4 as a remark.
- Ideas for (*) for all shells with s < 9/7, on paper only, no result: truncating thin spikes along the generators (they cost neither area nor E-J) plus a concentration argument to remove the hypothesis on the extent in (v); an Alexandrov-Fenchel type (Lorentzian) form for the area of the sections of one null surface (it has further positive directions, so the argument fails for sections that are not "parallel"); averaging the base point over U(1,1) (loses the sharp constant for small shells).
- `check_small_shells.py` rerun after the changes of review 4: ALL PASS (`data/checks/small_shells.txt`).
- Review 4 (`review/report4.md`) finished: Theorem E (v) is proved as stated, small gaps only; all of them are now closed in the text. Last open point (shells that move fast relative to K are not covered) entered in Section 5 of `null_shells.md` and Section 9 of `solution.md`.
- Numerics text corrected in both files: for s <= 0.6 the best shells have M ridges along the meridians (M = 16, 10, 5, 4 at s = 0.03, 0.1, 0.3, 0.6; N = 1.0111, 1.0323, 1.0832, 1.1470). The earlier text said that long bars are best at every s; that was wrong. Runs so far: 112. The numbers will be updated when the scan ends.
- README: figure added, item 5 made precise, review files described.

## 2026-12-27 09:58:28 UTC — fifth review (cold read) received; corrections entered; ridge scan almost done

- Fifth independent check (`review/report5.md`, scripts in `review/scripts5`), a cold read of all three texts: no error in any statement that the headline rests on; Lemma 1, Theorems A, B, C, the corollaries, Proposition D and Theorem E (i)-(iv) re-derived. 18 findings F1-F18, all about wording. Its strongest objection: only Theorem A rests on accepted input, and at large J it allows about 5 times the core value at G(E-J) = 0.1; Theorem C (c) nearly restates its assumptions; no genuinely new competitor was tested. The README now leads with what does not depend on this and states the limits with numbers.
- Entered in solution.md and README.md: definitions (core rule, U*, E_SR, Komar spin, apparent horizon with least enclosing area), assumptions (H0)-(H2) in the heading of Theorem C, wording of (H4) (Engelhardt and Horowitz fix energy and electric charge; fixed J is part of my assumption), "growing modes with these m and l", class of 45 parameters, amplitude bounds of the numerics, Hessian numbers (lowest eigenvalue 8.6e-8, finer grids agree to 0.2 %, no gap), reasons for the inconclusive runs.
- Checked by me before changing the text:
  - Control runs without the condition that no surface around the horizon has less area (`solution/check_control.py`, output `data/control/areas.txt`): inner s = 0.1409, 0.1358, 0.9436, 13.5741; smallest coordinate sphere outside s = 0.0898, 0.0921, 0.8737, 10.5758; core value f(q) = 0.1047, 0.1232, 0.9947, 11.6272. So (*) fails for the inner boundary and holds with the smaller area. These data are no counterexamples. The texts say so now.
  - Gap thresholds: upper bound minus core exceeds the core for q < 1/3 (large j) and for q < 0.1443 (upper edge of the band). Ratio 2q/f = 10.10, 5.19, 2.85, 1.62, 1.28 at q = 0.05, 0.1, 0.2, 0.5, 1.
  - Inconclusive descents: 92 = 59 stopped at the mean-convexity limit, 18 at the amplitude limit, 13 because the foliation used to monitor the condition broke down, 2 for other reasons.
- New paragraph in Section 2 ("a stronger form of (H1) does not help either"): even dominance of thermal AdS below the Hawking-Page temperature for the exact partition function, with the exact values on the line, does not improve the upper bound at large j. Proof by a mixture (straight-line) argument.
- Section 4, "The form of (*)": with X = 8 pi G(E-J), (*) is X^2 >= A^2 + 4 pi A. For a family of vacuum holes with horizon generator d_t + d_phi one has d(X^2-A^2-4 pi A)/dA = 2(kappa X - A - 2 pi), so kappa X >= A + 2 pi along the family would prove (*). This fails with matter: a light static shell at radius 2.5GM < r < 3GM around a small Schwarzschild hole (checked in check_theory.py). No proof came out of it.
- Theory attempts for (*) for all shells with s < 9/7, on paper only, no result: (a) removing the hypothesis on the extent in (v) by bounding the null surface and truncating its sections (truncation from above can destroy the convexity); (b) sections of a fixed null surface that are critical for E-J at fixed area (the sign needed is only fixed at second order in flat space). Stopped.
- Ridge scan: the runs with M = 2 and with M = 3, L = 27 at s = 1 and 1.5 use gaps between the grid points (N on the coarse and on a fine grid: 1.167/1.311, 1.195/1.228, 1.223/1.339). They are discarded by the filter (0.3 %). I stopped the other M = 2 runs, the runs M = 8, 14, 28 (worse than neighbouring M at their first L) and s = 2, M = 3, L = 27. Added: higher L for the best M at s = 0.1, 0.3, 0.6 and 1 (still running since 09:17).
- `shells.py strict`: list of factors extended by 0.87, 0.84, 0.80. For bars no factor >= 0.9 gives an admissible shell on the finer grids; strictly admissible ridged shells: s = 0.03: N = 1.01127, s = 0.1: 1.0332, s = 0.3: 1.0894.
- `shells.py check` rerun: all checks pass, 56 s on 2 CPUs (`data/shells/check.txt`).
- Errors found and fixed during the whole run (moved here from solution.md, Section 9): max U*/f = 2.22 (grid too coarse; correct 2.553); Omega_phi ~ B/alpha^4 in the equality case of Theorem B (correct B/alpha^2); a first search in a gauge that excluded neighbouring Kerr-AdS4 holes (Section 6); fake zero modes from too few angular nodes near a = 1 and from a pole of the boundary condition (Section 5); an earlier text that called Theorem B a new inequality before I had read arXiv:1402.5198.

## 2026-12-27 12:07:09 UTC — shells in empty AdS4 finished; new test: shells that fall onto a Kerr-AdS4 hole

- Correction to the entry of 09:58: in the control runs, D < 0 means less energy than Kerr-AdS4 of the same area and spin (Cha-Khuri form). The area of the inner boundary violates (*) in three of the four runs with D < 0 (N = 0.848, 0.947, 0.861), not in the one with s = 0.944 (N = 1.040). With the smaller sphere (*) holds in all of them. (This status update is late: more than two hours since the last one.)
- Idea tested and dropped (`scripts/scale/`): scale the data of a shell towards a point and show that (X_E^2 - A^2 - 4 pi A)/lambda^2 grows with lambda (X_E = 8 pi G E), to get (*) for all shells without spin from the flat theorem. The derivative is positive on 303 random shells, but a direct minimisation finds admissible shells far from the centre with a negative derivative. So there is no monotonicity for all shells.
- Shells in empty AdS4: the four longer runs ended (L = 44, 44, 55, 70). 120 runs in total. New smallest N: 1.0307 (s = 0.1, M = 10), 1.0808 (0.3, M = 5), 1.1426 (0.6, M = 4), 1.2099 (1, M = 4; now below the bar value 1.2171). Final table written (`data/shells/shells_table.txt`, computed in 14 parts, one per area, and merged), figure redrawn, null_shells.md Section 4 and the table in solution.md Section 7 updated. The ridge scan took 14.0 h of CPU time, 1.75 h on 8 CPUs.
- New (answers the main objection of review 5, that no new competitor was tested): `solution/hole_shells.py`. A null shell of any shape and spin falls onto a Kerr-AdS4 hole. 8 pi G(E-J) = that of the hole + int theta_k dA. Kerr-Schild coordinates; checks: R_ab = -3 g_ab, round shells on Schwarzschild-AdS4, no hole = formulas of shells.py, theta_k = 0 on the horizon.
  - Second-order formula near the horizon derived by hand: 8 pi G(E-J) - kappa A changes by I/2 with I = int theta_P |df + 2 f zeta|^2 + f^2 [2 kappa det chi_P - theta_P (K + |zeta|^2)], for a shell at affine distance f from the horizon. Agrees with a direct evaluation to 1e-7. With the spin of the hole as a further variable, X^2 - A^2 - 4 pi A = c (dA)^2 to leading order near a core. Minimised over all profiles f, the spin, and the section of the horizon (harmonics up to degree 5): c = 1.1e-4, 4.5e-3, 0.151, 0.438, 0.776, 0.928 at s = 0.01, 0.1, 1, 3, 10, 30. Always positive.
  - Finite shells, axisymmetric: N - 1 = 4e-8 at s = 0.03 with 95 % of the area in the hole, 1.1e-5 at s = 0.1 and 1.1e-3 at s = 1 with 80 %. Never below 1.
  - Mistakes fixed on the way: the condition chi_P >= 0 is the no-caustic condition only in empty AdS4; near a hole the generators have to be followed to the boundary (now done). The first integrator for this lost accuracy far out (radial momentum ~ 1/r^2); rescaled. Runs made before these fixes are not used.
  - Scan over size and hole fraction, with and without symmetry, is running since 12:04.

## 2026-12-27 13:00 UTC
- `hole_shells.py`: the generators of the shell are now integrated in the embedding space R^(3,2), only the deviation caused by the mass (exact without a hole). All checks pass (`data/shells/holes/check.txt`; second-variation formula against direct evaluation 7e-9).
- The scan started at 12:17 ran into the 16 GB memory limit; two of six processes were killed (each needs about 3 GB, mostly for compilation). Fixes: explicit 5x5 determinant, looped Runge-Kutta stages, checkpointing, shared compilation cache. Restarted 12:59 for the shells without axisymmetry. The axisymmetric scan (s = 0.03 ... 30, hole/total area 0.95 ... 0.1) finished before that and is kept.
- Correction to the plan for the second-order test near the core: requiring only theta_P > 0 on the section is not enough. Sections with theta_P close to 0 and large shear have caustics just outside, and on them the quadratic form can be negative (one start at s = 3 ran there). They are not admissible. The local search and the new survey of random sections now follow the generators to the boundary.
- c/s tends to about 0.0067 at s = 0.001; the earlier guess c ~ 0.11 s^(3/2) was wrong. A computer-algebra calculation of the limit is being written (`scripts/holes/small_core.py`).
- Draft of `solution/hole_shells.md` written (derivation; tables still missing).

## 2026-12-27 13:53 UTC
- Small-core limit by computer algebra (`scripts/holes/small_core.py`): c/s0 -> 1/160 for the best axisymmetric section, 9/88 on the section t = 0; `hole_shells.py` gives 0.00674 and 0.1024 at s0 = 0.001. The l = 1 modes are a flat direction at leading order; at the next order they raise c: (1 + 472 v^2 + 16 v^4)/160.
- Found an inconsistency between the finite axisymmetric shells and the second-order formula at s = 0.03 (factor 1.5 as the shell gets small). Cause: the stopping rule of the minimiser was absolute (1e-9), too coarse where N - 1 is 1e-8. Now relative. The factor is 1.09 at hole/total = 0.95 and 1.18 at 0.9, so it tends to 1. Axisymmetric scan repeated (109 runs, `data/shells/holes/axi.jsonl`); smallest N - 1 = 2.35e-8.
- Runs without axisymmetry that started far from the optimum ended above the axisymmetric value (0.041 against 0.032 at s = 1, ratio 0.5), so they had not converged. They now start from the axisymmetric optimum plus random harmonics. At s = 0.1 they return to the axisymmetric value.
- Local search near the core, s0 = 3: three random starts agree on c = 0.42247, below the axisymmetric 0.43774, with the no-caustic condition active.

## 2026-12-27 14:50 UTC
- Generator integration in the no-caustic test was too coarse for s >= 3 (error up to 0.04 in the normalised area, always on the strict side; it even rejected the section t = 0 at s = 30). Fixed with a finer step map near the hole; the runs without axisymmetry and the local searches at s >= 1 were restarted at 14:12. Axisymmetric values did not change. The s = 30 row of the first survey of random sections is invalid and will be repeated.
- Found by the independent check that is still running (files in `review/scripts6`): fine wrinkles on the horizon section lower the second-order margin c well below the values for smooth sections (degree <= 5), e.g. 0.151 -> about 0.086 at s0 = 1. The low-degree search could not see this. c stays positive in all cases tested. In the limit of infinitely fine wrinkles c is bounded below by c_low = the form with X0 int (chi_P - Q)(V,V) subtracted, V = df + 2 f zeta - omega_j delta e_phi. I derived this bound myself and get the same formula. Values of c_low/s0 from the checker: 0.0065 (s0 = 0.001), 0.0085 (0.01); they tend to about 1/160, the smooth value. Own code for this: `scripts/holes/wrinkles.py` (being tested).
- New exact simplification (by hand, then checked on random sections and displacements without symmetry at s0 = 0.05, 1, 10: 12 digits). With f = g^2, p = ln g, eta = zeta + dp, A = (K+3)/2 gamma - Hess(g)/g, w = curl zeta:
  kappa I[f] = int g^4 { 2 det A - tr A (K+|dp|^2) - w^2/2 + 4 A(eta,eta) + 2 (K+|dp|^2)|eta|^2 - 3|eta|^4 }, kappa dA = int g^2 (tr A - |eta|^2).
  So for a given displacement the section enters only through the first derivatives of T, algebraically.

## 2026-12-27 15:27 UTC
- Independent check 6 of the hole-shell part received (`review/report6.md`, own code in `review/scripts6`): it confirms all formulas (Lemma 1, second-variation formula, equations (4), (5), the limit s0/160) and finds no violation. Corrections needed: the low-degree values of c are not the smallest ones (fine ridges lower them by up to 45 %); one sentence in the proof of Proposition F was wrong; label for s0/160 (axisymmetric, near T = 0); the reference Brendle-Wang arXiv:1303.1863 was missing. I opened and read that paper (11 pages). All corrections are in the new version of the note, which is being finished.
- New exact formula (Proposition H, by hand; checked on random surfaces without symmetry, 12 digits): int theta_k dA is an integral over the projection of Sigma to the space of orbits of a Killing field; the time function enters only through its first derivatives, algebraically. For a static hole this is Section 3.4 of Brendle-Wang. Consequence for axisymmetric shells: the best shell is momentarily at rest, 8 pi G(E-J) = X0 + (1/2) int (lapse)(mean curvature) dA. This gives a one-function minimisation, a second and independent computation of the table for finite axisymmetric shells. It agrees with the full search.
- Scripts moved and renamed: scripts/holes/algebraic.py, wrinkles.py, small_core.py are now solution/hole_algebraic.py, hole_wrinkles.py, hole_small_core.py. `hole_algebraic.py check`, `hole_wrinkles.py check` (s0 = 0.01, 1, 10) and `hole_small_core.py` pass.
- Lower bound for all wrinkled sections, c_low, from my own code (axisymmetric mean sections, two starts each agree): 6.478e-6, 8.483e-5, 2.524e-3, 0.01484, 0.0795, 0.2414, 0.5136, 0.7381 at s0 = 0.001, 0.01, 0.1, 0.3, 1, 3, 10, 30. Values for explicit fine ridges along the meridians are at most 2.3 % higher. Agrees with the checker's independent values. Without symmetry (degree 4, s0 = 1): 0.0798, the same minimum. Computer algebra for the lower form: c_low/s0 -> 1/160 with the same minimiser as c.
- Shells without axisymmetry (147 runs so far): the same as axisymmetric for small s and large holes; elsewhere slightly lower (e.g. s = 1, hole/total 0.5: 0.0279 against 0.0318). Smallest N - 1 of all runs 2.35e-8 (s = 0.03, hole/total 0.95). None below 0.

## 2026-12-27 16:24 UTC
- Tested the lower bound c_low for sections without axisymmetry. At s0 = 1 the first runs gave negative values (down to -0.17) on admissible sections with a large two-fold deformation. A negative value would mean a violation of (*) at second order, and the core would be linearly unstable. I followed it up:
  - The generators of such a section have no focal points and do not cross on the way to the boundary (test with 1152 other null rays from each of 60 points).
  - The checker's formulas (review/scripts6), extended to sections without axisymmetry, gave the same c and the same smallest eigenvalue of E, but a positive c_low (0.131 instead of -0.020).
  - Cause: error in my `hole_wrinkles.py`. The vector d_phi modulo the null normal is (coordinate vector)/(1 - T_phi); the factor was missing. It is 1 for axisymmetric sections, so the table of axisymmetric values was not affected. Fixed; `hole_wrinkles.py check` now tests the length of this vector. All results without axisymmetry obtained before 16:16 are discarded (kept in /tmp only) and repeated.
  - The comparison also showed an error in the checker's `relaxed_exact.py`: the matrix Q is computed in a frame rotated against the one used for chi_P. This explains the difference of 4 % at s0 = 1 (0.083 against 0.0795). With the rotation included both codes agree on 15 random sections without symmetry: c to 2e-5, c_low to 5e-4 relative or better (`scripts/holes/compare_lower_form.py`, 6.5 min).
- With the corrected program the two-fold symmetric search (degree 8) and the search without symmetry (degree 4), two random starts each, all return to the axisymmetric minimum at s0 = 1 (0.0795). The Hessian of c_low there is positive against folds with M = 2, 3, 4, 6, while the Hessian of c is negative for M >= 3.
- New, by hand: the bound c_low is sharp. Fine ridges with normal along E V (V = df + 2 f zeta - omega_j delta e_phi) and the curvature on narrow edges reach it: the average of theta_P |V|^2 falls by V_n^2/(n E^-1 n), whose maximum over n is E(V,V). So inf c over all sections = min c_low, and c_low is the quantity to minimise.
- Explicit admissible ridged sections at s0 = 1 (two-fold symmetry, exact no-caustic condition): c = 0.1371 (degree 12), 0.131 and still falling (degree 20), against 0.1506 for the best smooth axisymmetric one.
- Finite shells with six-fold ridges (degree 24), started from random ridges: s = 0.1, hole/total 0.8: back to the axisymmetric value 1.0745e-5; s = 1: 1.073e-3 (axisymmetric 1.137e-3).

## 2026-12-27 17:19 UTC
- Correction to the entry of 16:24: for large cores the axisymmetric section does not minimise c_low. A two-fold symmetric search at s0 = 3 (degree 8) ended at 0.2334, below the axisymmetric 0.2414, on a section with the no-caustic condition active. The Hessian of c_low at the axisymmetric section is positive for s0 = 0.1 (M = 2..20) but negative for s0 = 10 (M = 3..20: down to -3.4e-3) and very slightly for s0 = 1 (M = 12, 20: -2e-4).
- Why the earlier searches missed it: with the first, strong barrier the optimiser moves to the axisymmetric section and then stays there, since it is a saddle and the gradient vanishes by symmetry. The searches now get small random kicks.
- New program `solution/hole_folds.py`: closed formulas in the co-rotating angle, Q interpolated from a table; one gradient takes 9 ms instead of about 1 s. Agrees with `hole_wrinkles.py` on nine random sections without axisymmetry (c and c_low to 1e-5 relative or better at the same section). All results are evaluated again with the exact Q on a finer grid.
- New exact test: a generator reaches the boundary if and only if the radial potential of the null geodesic with its conserved quantities is positive outside the horizon. Agrees with direct integration in 17 of 17 cases. All generators of the sections below pass.
- Smallest c_low so far (axisymmetric value in brackets): s0 = 1: 0.07944 (0.07954), six folds; 2: 0.1617 (0.1687), five folds; 3: 0.2286 (0.2414), five folds; 10: 0.4946 (0.5136), six folds; 30: 0.7281 (0.7381), eight folds, not converged. Most random starts agree. Still positive in all cases. Runs at higher degree, at small s0 and without any symmetry are in progress.
- Final check runs: `hole_shells.py check` passes (3.5 min on one CPU), `hole_wrinkles.py check` passes (2.3 min), `compare_lower_form.py` finished (5.5 min).

## 2026-12-27 18:04 UTC
- The texts now contain the shells that fall onto a hole: `solution/hole_shells.md` (new version), a subsection in Section 7 of `solution.md`, item 5 of the README. A seventh independent check (Proposition J, the lower form and the fold results) has been running since 17:42.
- Error found in `hole_folds.py` between 17:18 and 17:39: directions of generators that turn back were marked in the table of Q by a large number, and the interpolation near them was wrong. One run at s0 = 10 exploited this (0.333 with the table, 0.497 with the exact Q). No reported value was affected, since these are always computed with the exact Q on a finer grid. Now Q is tabulated without marks and the radial potential is a separate condition with its own barrier. The standard searches were repeated with the final program and give the same values.
- Generators of the finite shells (exact test, `scripts/holes/check_generators.py`): they all reach the boundary for 151 of the 153 stored shells. For two shells at s = 10, hole/total 0.8, two- and three-fold, up to 2 % of the points have generators that turn back, so these two lie slightly outside the admissible class.
- Convergence of the smallest c_low with the degree: s0 = 1: 0.07944 (24), 0.07938 (36); s0 = 3: 0.2286 (20), 0.2266 (30); s0 = 10: 0.4946 (24), 0.4947 (36). At s0 = 30 there are many local minima, 0.728 to 0.740. For s0 = 0.3, 0.1, 0.01, 0.001 all 48 runs with 2, 3, 4 and 6 folds return to the axisymmetric section. Without any symmetry (degree 8): 0.2363 at s0 = 3, 0.5098 at s0 = 10, above the values with folds.
- Explicit admissible ridged sections at s0 = 1 (minimising c itself, `hole_folds.py ridges`): c = 0.1298 with four ridges and degree 20, against 0.1506 for the best smooth axisymmetric section.
- The slow script for explicit ridges was removed; the fast program replaces it. The reproduction script for the axisymmetric finite shells was run again for s = 1 and gives the stored values to at least five digits. `check_theory.py` (13.5 s) and `hole_folds.py check` (4.5 min) pass; outputs stored.

### 18:20 UTC — error found by the seventh check: the limit in Q was taken too early
- The checker's own code (`review/scripts7/own.py`, end points of the generators in Mino time, no limit in the affine parameter) gives slightly different c_low for the stored sections: s0 = 1: -3e-5, s0 = 3: -1.4e-4 to -4e-4, s0 = 10: -1.3e-3, s0 = 30: -2.2e-3 (relative).
- Cause (`/tmp/w/qq/conv.py`): `hole_wrinkles.excess` takes Q = -lim S^-1 C from the affine parameters up to 40(1+r0), extrapolated linearly in 1/lambda. For generators that almost turn back this is not far enough. Largest error of Q sqrt(s0) at 80 points of the section s0 = 30, M = 8: 0.32 (range 40), 0.017 (400), 0.002 (4000, 96 steps), 1.2e-4 (4000, 200 steps), against the end-point formula.
- Consequence: values of c_low change by at most 0.2 %, but the no-caustic condition is violated more strongly than stated at s0 = 30 (smallest eigenvalue -0.3 instead of -0.03, on 0.2 % of the area). No sign and no conclusion changes.
- Action: exact end-point formula for Q in `hole_folds.py` (no table, no limit), larger range in `hole_wrinkles.py`; searches with the old Q stopped (folds_1, folds_2, folds_30x, free_3b, refine at s0 = 3, L = 40); all c_low values to be recomputed.

### 18:35 UTC — seventh check finished (`review/report7.md`); new programs
- Findings of the check: (1) Q cut off too early (see 18:20); (2) fine ridges of Proposition J need theta_k < 0, so c_low is a lower bound for admissible shells, not their infimum; with theta_k >= 0 the gain disappears for fine ridges; (3) proof of J (ii): needs tr Q >= 0 (short proof given) and shows only "at most c_low + eta"; (4) scope: sections with E > 0; (5) last digits: 0.513, 0.737 (axisymmetric, s0 = 10, 30), 0.494 (s0 = 10); (6) det S/lambda^2 falls to 0.68, not 0.78; (7) s0 = 30 not converged, its own minimiser reaches 0.7249. Confirmed: Proposition J for c as defined, conjugate-point statement, radial-potential test (96 of 96), c and c_low of the stored sections to 0.004-0.22 %.
- `solution/hole_folds.py` rewritten: E from the end points of the generators on the boundary (Mino time), no table, no limit. The old version is kept in `review/code_snapshot7/`. `hole_folds.py check`: c_low agrees with `hole_wrinkles.py` (Jacobi fields, now up to 4000(1+r+) with 200 steps) to 2e-5 or better on 8 random sections, s0 = 1, 3, 10, 30; gradient agrees with finite differences.
- Stored section s0 = 10, M = 6: new program 0.493984, checker 0.493984. Axisymmetric minimum at s0 = 3: 0.241345, checker 0.241345.
- New `scripts/holes/positive_energy.py`: smallest c with theta_k >= 0 (quadratic program), also as a function of the section.
- Stopped without result: rid1 (M = 12), rid2, folds_1/2 (partly), free_3b, folds_30x (old Q).

### 18:57 UTC — corrected values with the end-point formula
- Accuracy (`/tmp/w/qq/agree.py`): the present `hole_folds.py` gives c_low = 0.079373143, 0.22850864, 0.49398422, 0.72645038 for the four stored best sections (s0 = 1, 3, 10, 30); the checker's own code gave 0.079373143, 0.228509, 0.493984, 0.72645038. Smallest eigenvalue of E sqrt(s0): -0.005, -0.003, +0.001, -0.33.
- Axisymmetric minima (degree 12, two starts each): 6.47758e-6, 8.48293e-5, 2.52388e-3, 0.0148413, 0.0795418, 0.168239 (s0 = 2), 0.241345, 0.513305, 0.737093.
- Refined folded sections: s0 = 1: 0.0793709 (M = 6, L = 36); s0 = 2: 0.161642 (M = 5, L = 20); s0 = 3: 0.228618 (M = 5, L = 20), new random start 0.228469; s0 = 10: 0.492986 (M = 6, L = 24). With the folds times 0.985-0.99, E >= 0 on the finer grid and c_low = 0.16202, 0.22919, 0.49348; radial potential >= 0.0077, det S/lambda^2 >= 0.70 up to the boundary.
- 100 random sections without symmetry (degree 5): smallest c_low 8.54e-4, 6.66e-3, 0.0864, 0.2524, 0.5273, 0.7462 at s0 = 0.01, 0.1, 1, 3, 10, 30.
- Positive energy density (`scripts/holes/positive_energy.py`): the stored folded sections have c = 0.15088, 0.3890, 0.72660 (s0 = 1, 3, 10) with theta_k >= 0, as in the check. Minimising over the section as well (one start each, 750 steps at most): 0.13438 (s0 = 1, M = 4), 0.1375 (M = 6), 0.37512 (s0 = 3, M = 5), 0.70849 (s0 = 10, M = 6), 0.90107 (s0 = 30, M = 8), against 0.1506, 0.437, 0.774, 0.928 for the best smooth axisymmetric sections.
- Failed: `refine` from a section of higher degree (truncated, not admissible; start check made robust); a version of the end-point code with DOP853 (compilation too slow, RK4 used instead).
- Texts corrected: hole_shells.md (Results, Sections 1, 3, 5, 6, 7), solution.md (0.5, 7, 10, 11), README. `run_numerics.sh holes` adapted and dry-run with a stub interpreter.

### 19:19 UTC — more runs with the present program
- s0 = 30: M = 8 refined from the check's section: 0.72406 (L = 32), 0.72305 (L = 40); M = 10, L = 40: 0.724102; a new random start with M = 8, L = 32: 0.724053. s0 = 10, M = 6, L = 24, random starts: 0.492933, 0.492933. s0 = 3, M = 5, L = 20, random starts: 0.228469 (three times); L = 30 (section of 18:03, exact formula): 0.226459. s0 = 1, M = 6, L = 24, random starts: 0.0795085, 0.0794422. No symmetry, L = 8: 0.23617 (s0 = 3), 0.509383 (s0 = 10).
- `scripts/holes/compare_codes.py`: best section of every s0 with the code of the seventh check: c_low agrees to 4e-8 or better (relative).
- `hole_folds.py final`: folds times 0.98-0.998 give E >= 0 on the finer grid; c_low then 0.079395, 0.162018, 0.226555, 0.493911, 0.723214 (s0 = 1, 2, 3, 10, 30); radial potential >= 0.0006, det S/lambda^2 >= 0.52.
- Positive energy, further starts at s0 = 1: 0.1404, 0.1367 (M = 3), 0.1375 (M = 6).

### 19:26 UTC — correction of a time stamp; higher degrees
- The heading "18:20 UTC" above was typed by hand. That entry was written at 18:17 UTC (output of `date -u` in the same command). All other headings since then come from `date -u`.
- `hole_folds.py refine`, converged: s0 = 3, M = 5, L = 30: 0.225848 (L = 20: 0.228469); s0 = 10, M = 6, L = 36: 0.490134 (L = 24: 0.492933). So the values for s0 >= 3 still fall by up to about 1 % with the degree. Runs with L = 40 (s0 = 3) and L = 48 (s0 = 10) started at 19:23 with a time limit (`scripts/holes/higher_degree.py`).
- Data stored in `data/shells/holes/` (refined, positive, folds_axi, folds_more, ridged, low_survey, q_range, checks); description in `data/README.md`.

### 20:00 UTC — eighth independent check (repaired proof of Proposition J)
- A separate instance read only the caustic criterion, Proposition J with its proof, the paragraph after it and the argument for positive energy density (`review/report8.md`, scripts in `review/scripts8/`). Verdict: Proposition J (i), (ii) and the equality of the infima are correct for sections without conjugate points. Its own test with oblique ridges on a section without symmetry gives the predicted limit (2189.61761).
- Errors it found in the text: (1) the criterion "no caustic if and only if E >= 0" and "tr Q >= 0 always" need the hypothesis that the generator has no conjugate point (counterexample on the core s0 = 1). I confirmed the counterexample with `hole_folds.py`: radial potential >= 0.249, det S/lam^2 down to -0.22. (2) The function T was never defined, and Section 4 used another zero for it than Section 5: kappa T = ln g - (1/2) ln(r+^2 + a^2 cos^2 theta) + const. The programs use v = T (ingoing time), so no number changes. (3) The proof of J (ii) was too brief: case c_low = -infinity, constraint dA = 1, strips of the cut-off, zeros of V, order of the limits. (4) "Ridges do not lower c_low" was argued only for one change of f; now for all f. (5) The same for positive energy density.
- All five points are corrected in hole_shells.md. New number from the check: for shifts across the axis the lower form gives (1 + 100 v^2 + 16 v^4)/160 (numerical).
- New `scripts/holes/positive_generators.py`: the sections with positive energy density reach the boundary without conjugate points (radial potential >= 0.0020, det S/lam^2 >= 0.597; stored c_low and smallest eigenvalue of E reproduced).
- status.json said that the review passes "found no error in the statement of a proved result". That was too favourable (report 2 lists five wrong statements, reports 3, 7 and 8 missing hypotheses or claims beyond the proof). Reworded at 19:35.
- Two sentences weakened: "With positive energy density c stays larger" (hole_shells.md) and "c stays larger than c_low" (solution.md) are numerical statements and now marked [N].
- Convergence in the degree: s0 = 3, M = 5, L = 40: 0.225673, converged (L = 30: 0.225848). s0 = 10, M = 6, L = 48: 0.490071 (L = 36: 0.490134).

### 20:13 UTC — last runs finished
- s0 = 10, M = 6, L = 48 (time limit): 0.490043. s0 = 30, M = 12, L = 48, converged: 0.724676, above M = 8, L = 40 (0.72305). New random starts at s0 = 30, M = 8, L = 32: 0.724053 and 0.724057; two more starts (seeds 21, 23) did not finish within 30 min.
- `hole_folds.py final` on the best sections: folds times 0.985, 0.995, 0.998, 0.995 (s0 = 1, 3, 10, 30) give E >= 0 on the finer grid and c_low = 0.0793954, 0.225926, 0.490161, 0.723214; radial potential >= 0.0006, det S/lambda^2 >= 0.520.
- `compare_codes.py` on the same sections: c_low agrees with the code of the seventh check to 4e-8 or better (relative).
- New `scripts/holes/survey_generators.py`: the 600 random sections of `low_survey.txt` again (same random numbers, same smallest c_low): none has a conjugate point (det S/lambda^2 >= 0.689).
- All searches stopped. Texts, data/README.md and status.json updated.

### 20:16 UTC — last convergence test, end of the numerical work
- Axisymmetric minimum of c_low at degree 20 from a new random start: 6.47758e-6, 8.48293e-5, 2.52388e-3, 0.0148413 at s0 = 0.001, 0.01, 0.1, 0.3, the same six digits as at degree 12 (`data/shells/holes/folds_axi20.txt`).
- Smoke test after the last edits: check_theory.py ALL PASS; hole_small_core.py gives (1 + 280 v^2 + 16 v^4)/160; hole_wrinkles.py check ends without error.
- `run_numerics.sh holes` extended to the degrees quoted in the text (40 at s0 = 3, 48 at s0 = 10, 40 at s0 = 30); syntax checked, not rerun.

### 20:18 UTC — cleanup
- Scratch scripts quoted above are kept: `/tmp/w/qq/agree.py` is now `scripts/holes/compare_stored.py`, `/tmp/w/opt16.py` is `scripts/small/ridge_infimum.py` (both rerun, same numbers), `/tmp/w/qq/conv.py` was replaced earlier by `scripts/holes/q_range_test.py`. Paths in `scripts/dual/` changed from /tmp/w to /tmp. The rest of /tmp/w (intermediate versions, caches) is deleted.

### 20:31 UTC — last half hour: weakest step tested again, new approach to (*)
- Weakest step chosen: the edits of today that nobody has read again, in particular the new formula kappa T = ln g - (1/2) ln(r+^2 + a^2 cos^2 theta) + const in hole_shells.md. Test (`scripts/holes/check_section_formula.py`, output `data/shells/holes/section_formula.txt`): with this T the general second-order form gives c = 0.0044846846, 0.15064016, 0.77372151 at s0 = 0.1, 1, 10, equal to the minimum of Proposition I (relative difference < 1e-6). The formula that stood in the text before (without the second term) gives 0.00914, 0.1887, 0.8358. The same wrong sentence stood in a comment of `hole_algebraic.py` (corrected; the program itself does not use it).
- New approach: the orbit space of K = d_t + d_phi. Result (`solution/check_orbit_space.py`, 8 x PASS): each open hemisphere of the boundary is conformal to AdS3 with K along the fibres over a hyperbolic plane; AdS4 is a warped product over the same plane; a round shell of area A covers a disc of area exactly A; the horizon ellipsoid of a core covers exactly the disc |w| <= r+. This explains the isoperimetric form of (*), which I could not explain before. There is also a vacuum black hole that is homogeneous over this plane, with area 1 per unit area at kappa = 1.
- Attempt to prove (*) from this: assign to a horizon a region of the plane with perimeter <= X and area >= A. The image of the horizon fails: small flat disc of radius R, perimeter 4 pi R > X = pi^2 R; long thin shells: area too small. No other natural region found. So no proof.
- By-product, proved: E - J >= E0 - |J0| in every frame (so(3,2) = sp(4,R), Cauchy-Schwarz). So (*) is needed only for data at rest; Kerr-AdS4 holes that are tilted or move, and several far apart, obey it; A <= 6 pi G (E0 - |J0|) for null shells. Tested with 5 x 5 charge matrices in 2000 random frames with 100 spins each and both signs.
- Also considered, by hand only and not checked: a Witten-type spinor identity with the boundary condition (normal gamma matrix) psi = -psi on the horizon. It gives a positive horizon term, the integral of (1 + H/2)|psi|^2, but |psi|^2 is a subsolution of (Laplace - 3), so the maximum principle bounds it from above, not from below. No bound for the area. Dropped.

### 20:35 UTC — new approach, second step: mean over all axes
- For shells in the slice t = 0 of AdS4 (J = 0) the single image in the orbit space can be replaced by the mean over all axis directions n. Proved (substitution m = Tn/|Tn|, Crofton's formula): A = mean over n of the hyperbolic area of the image. Tests: pointwise identity, 3 random cases, 11 digits; six ellipsoids in the Klein ball, one off centre, 7 to 9 digits (`solution/check_mean_image.py`, `data/checks/mean_image.txt`).
- In the same six tests X >= mean perimeter >= sqrt(A^2 + 4 pi A): 9.6736/8.3776/8.3776, 16.186/11.987/11.432, 15.009/9.4446/7.1463, 47.861/24.310/22.688, 10.127/7.5383/7.4463, 0.52445/0.52395/0.50226. Not proved. Jensen's inequality does not give the second step (sqrt(a^2 + 4 pi a) is concave).
- Why this does not give (*): for rotating data the mean over n of E - J_n is E, so means over axes bound E, not E - J. (*) stays open.

### 20:39 UTC — attack on the newest claim, charged holes
- Correction to the entry above. The chain X >= mean perimeter >= sqrt(A^2 + 4 pi A) had been seen only in six examples. Attack with random ellipsoids (`solution/attack_mean_image.py`, output `data/checks/attack_mean_image.txt`): 360 with random offset: X/perimeter >= 1.009, but perimeter/sqrt(A^2 + 4 pi A) falls to 0.949 for small bodies far from the centre. So the second inequality is FALSE in general. For 360 centred ellipsoids both hold (>= 1.010 and >= 1.0003). solution.md, Section 4, corrected. (*) itself is not affected: X is large for such bodies, and (*) is proved for them (Theorem E (iv)).
- New class for (*): charged rotating holes. Exact: at fixed (r+, a) the area does not depend on the charge and E - J grows with it; at zero charge G^2(E-J)^2 - s(1+s)/4 is a square times positive factors. So all Kerr-Newman-AdS4 holes obey (*). Supersymmetric holes: G(E-J) is exactly twice the right side. (`solution/check_charged_holes.py`, 4 x PASS.) The charges E = m/(G Xi^2), J = am/(G Xi^2) are the standard ones; not re-derived.
- (*) for general black holes stays open.

### 20:41 UTC — charged holes: source opened, sharper statement
- Weak point of the entry above: the charges were quoted from memory. Opened hep-th/9908022 (Caldarelli, Cognola, Klemm; TeX source from arXiv, in `sources/lit/hep-th_9908022`): M = m/Xi^2, J = am/Xi^2, Q = q/Xi, supersymmetry m^2 = a(1+a)^4, q^2 = a(1+a)^2, r+^2 = a, Omega = 1. All as used. First law checked by computer algebra.
- Their mass formula gives a sharper bound with a short proof (Cauchy-Schwarz): E - J >= (s(1+s) + Q^2)/(2 sqrt(s(1+s))) for all Kerr-Newman-AdS4 holes (G = 1), equality exactly at Omega = 1. Installed in solution.md, Section 4, in place of the first version. `check_charged_holes.py` now 8 x PASS; smallest ratio in 2,137,929 random holes 1.000000000000.
- For charged holes only; it says nothing new about vacuum holes.

### 20:41 UTC — final state
- All files named in README.md, solution.md, hole_shells.md and data/README.md exist; all citation keys are defined; status.json is valid; check_theory.py ALL PASS. Temporary files deleted, no process running.
- Final claim: partial result. (*) for general black holes, and so the core rule in the band, is not proved.

### 20:43 UTC — last test: the route through the first law
- Weakest open step tested: the "other possible route" to (*) in solution.md, Section 4, needs kappa X >= A + 2 pi for every hole with generator d_t + d_phi (X = 8 pi G (E-J)). Exact test on the charged holes with Omega = 1 (computer algebra, ninth check in `check_charged_holes.py`, PASS): kappa X = (A + 2 pi)(1 - Q^4/(s(1+s))^2), smaller than A + 2 pi for every Q != 0, although (*) holds for them.
- So this route cannot work from the dominant energy condition alone; it must use the vacuum equations. This was known here only from a light shell of matter (approximate); now there is an exact example. For vacuum holes the inequality stays unproved, and so does (*).
- solution.md, status.json updated. README.md unchanged (claims unchanged).

### 20:44 UTC — rerun of the newest checks, one more competitor
- Rerun of `check_orbit_space.py`, `check_mean_image.py`, `check_charged_holes.py` in their final form: all pass, output identical to the stored files in `data/checks/`.
- Competitor not considered before: a charged hole in a gas of the opposite charge (total charge zero). With the mixing assumptions of (H3) and negligible electric interaction, the charged bound gives E - J >= (s(1+s) + Q^2)/(2 sqrt(s(1+s))), more than the neutral core of the same area. So it cannot beat the core. Conditional remark, added to solution.md, Section 4. Holes with scalar hair are not covered.
- (*) for general vacuum holes stays open. End of the run.

### 20:44 UTC — README: review coverage stated exactly
- README.md now lists the additions that no separate instance has read (Section 4 of solution.md: orbit space, mean over axes, reduction to data at rest, charged holes). No claim changed.
- Same line of README.md: the corrections made in response to the eighth check were not re-read either; now stated. (20:44 UTC)

### 20:45 UTC — second test of the reduction to data at rest
- New `solution/check_rest_frame_sp4.py` (output `data/checks/rest_frame_sp4.txt`): charges as a quadratic form on R^4, frames in Sp(4,R), as in the proof. 20000 random frames: smallest (E-J)/(E0-|J0|) = 1.00042. Direct minimisation over frames, 12 starts: 1.000000000, so the bound is sharp. 2 x PASS. No claim changed.
- README.md, Reproduction: the two newest check programs added. (20:45 UTC)
