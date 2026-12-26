> **Note added for this submission (not part of the agent's log).** This is the raw work log of the autonomous run (Claude Opus 5.6), unchanged. It records intermediate results and claims that were later dropped or corrected, for example the bound for all pairs of axis rods (rejected in the entry headed "10:05"), spurious two-horizon solutions and a wrong side remark on Myers–Perry (entry "11:40"). It also records work that is not part of this submission: the classification of all regular rings, the separate texts on two horizons ("Theorem D", with the double Myers–Perry solution) and on one axial symmetry. What is claimed is in `proof.md`. The "referees" and "independent reviews" of the log are subagents of the same model.
> Time stamps: the headings "~10:05" and "~11:00" on 2026-12-23 were guessed; the entry "09:43" corrects them (that work was done between 09:11 and 09:25 UTC). The entry headed "10:05" was written at 09:55, as the entry "09:56" says. These entries are therefore out of order. Later headings were produced by `date -u`. The run's wall-clock window was 2026-12-23T09:00:56Z to 2026-12-24T08:56:48Z.
> Paths such as `/workspace/...` are inside the run's container. `solution/code` and `solution/data` of the run correspond to `verify/` and `check_output.txt` of this package, which keep only the scripts behind the claimed results.

---

# Work log — PC-008431 (vacuum black lens)

All timestamps UTC. Append-only.

## 2026-12-23 09:01 — start
- Read /workspace/task.md. Budget: until 2026-12-24 09:00 UTC. Machine: 6 CPUs / 12 GB, Python 3.12, numpy 2.2.6, scipy 1.15.3, sympy 1.14.0, mpmath 1.3.0, numba 0.61.2.
- Network rule: only arXiv, INSPIRE, Semantic Scholar, ADS, doi.org/publishers, Wikipedia, DLMF, PyPI, GitHub.
  The task lists one source on irsi.ai (IRSI note "A uniform algebraic obstruction for the simplest vacuum black lens").
  That host is NOT on the allowed list, so I will not visit it; I will look for a mirror on an allowed host, and disclose this.

## 2026-12-23 ~09:20 — literature pass 1 (all from arXiv / INSPIRE)
- Read in full: 2012.00381 (Lucietti–Tomlinson, 4-rod L(n,1) lens: analytic for J2=0 and J2+nJ1=0, numerics otherwise),
  2008.12761 (general axis solution for any rod structure; moduli space eqs). (2003.12761 was a wrong guess of mine for the id: unrelated paper, ignored.)
- arXiv API + INSPIRE citation search found newer relevant work:
  * 2612.22142 (Armas, 14 Dec 2026): non-extremal L(2,1) lens in minimal SUGRA. Its supplement summarises the IRSI note
    (elimination identity (I) + positivity identity (II) exclude generic spins for the 4-rod L(n,1), n>=2, nondegenerate),
    extends it to extremal horizons under extra near-horizon assumptions, and reports numerical searches for L(5,2)
    with five-, six-, seven-rod structures (no regular root found; not exhaustive). Conjectures nonexistence with extra axis rods.
  * 2612.14969 (Sakamoto–Tomizawa, 9 Dec 2026): monodromy matrix from rod data (product of nilpotent factors), equivalent to LT.
  * 2510.02093 (Sakamoto–Tomizawa): monodromy matrices for singly spinning MP, ring, Chen–Teo lens.
  * 2610.41875 (Andersson–Dahl–Nilsson), 2611.03750 (Aksteiner): toric gravitational instantons as solitons; closed formulas, convex potential.
- irsi.ai NOT visited (not on the allowed host list). Knowledge of the IRSI note is second-hand via 2612.22142 and task.md.
- Consequence: open part = rod structures with ADDITIONAL finite axis rods / general L(p,q). Target that.

## 2026-12-23 ~10:05 — numerical axis solver + key observation
- work/num/rods.py, phys.py: Newton + homotopy solver for the LT axis equations, any rod structure. Path: chain integers scaled s:0->1
  from a diagonal static Weyl solution (adjacent dets stay +-1), then spins 0->1. Validated: Myers–Perry kappa^2, Eguchi–Hanson c^2=1/4,
  balanced Emparan–Reall ring (log c^2=0), LT singly-spinning lens C-values for n=0,1,2,3 (agree to 1e-13).
- 5-rod scan (77 structures, ~150 random points each): every lens structure has strongly negative log c^2.
- CONJECTURE spotted from data: p * c_- * c_+ <= 1, with p=|det(v_-,v_+)|, c_± = cone factors (rho^2 e^{2nu}/|v|^2)^{1/2} of the two axis
  rods adjacent to the horizon. Equality for Myers–Perry (all spins). Regular => c_±=1 => p<=1 => no black lens for ANY rod structure.

## 2026-12-23 ~11:00 — SL(3) T-matrix formalism (own derivation), numerically verified
- F0=F_L(k)=2k e1e1+B+sum sigma_i s_i s_i^T/(k-z_i), F0^{-1}=-2k eNeN+B'-sum sigma'_i t_i t_i^T/(k-z_i), s_i.t_i=0.
- T_ij=s_i.t_j/(z_i-z_j), T_ii=sigma_i alpha_i (F0(z_i)t_i=alpha_i s_i). TT=[[T,sqrt2 s_N],[sqrt2 t_1^T,0]] satisfies TT S' TT^T=S with
  S=diag(1,..,-1 at h+1,..,1), S'=diag(1,..,-1 at h,..,1) (exactly one wrong sign each: single horizon).
- cone-normalised rods r_j=c_j v_j (up to sign) = (-1)^j (2 t^0.adj(T_j)s_N, 2 t^1.adj(T_j)s_N, det T_j), T_j=leading jxj block.
- work/num/tmat.py: all verified to ~1e-11 for 4-,5-,7-rod examples.
- Geometry: two orthonormal bases E,E' of Minkowski R^{n,1}; k <-> timelike vector K (|K|^2=-4M/3pi); "rod j has no k-component" <=>
  K in span(e_1..e_j)+span(e'_{j+1}..e'_n).

## 2026-12-23 09:43 — correction of time stamps
- The two stamps above "~10:05" and "~11:00" were my estimates and are wrong (file mtimes show the work was done between 09:11 and 09:25 UTC).
  From here on every stamp is taken from `date -u`.

## 2026-12-23 09:43 — candidate theorem and hand proof (NOT yet code-verified)
- look1.py: s_{i0}=0 for all nodes above the horizon when the horizon is leftmost. look2.py/look3.py: T_PP block has max singular value > 1 in
  ~46% of cases while det T_PP <= 0.9966 always, so the bound p c_- c_+ <= 1 is a determinant property, not an operator-norm bound.
- Hand derivation (after look3) of a proof of  p c_- c_+ <= 1  for ANY admissible rod structure with one nondegenerate horizon:
  Step 1  kappa^{-2} <= 2AB/mu^2 (reverse Cauchy-Schwarz + pseudo-orthogonality of T);
  Step 2  p^2 q_h q_{h+1} <= mu^4/(4AB) (Cauchy-Schwarz + residue identity of the axial 2x2 minor);
  definitions in work notes; only checked by hand on one one-sided example so far. Next: code verification incl. two-sided structures.

## 2026-12-23 09:50 — hand proof verified numerically (double precision)
- work/num/verify1.py, 5 seeds x 40 s, 3505 accepted random configurations (19 rejected by solver/sign tests), 0-3 axis rods on EACH side of the horizon.
  Tested: signs of residues, s_{i0}=0 above / t_i^0=0 below the horizon, A and B sum rules, pseudo-orthogonality, kappa^{-2}=4B D_h^2,
  RR^T <= 1+s0 s0^T/mu^2, G(dt,dt)=4x^2 F^{00}, G(dt,dt')=4xy, G(dt',dt')=4y^2 F_00, rank/sign of residues, (V), (M1), (M1'), (I), t_h || v_-, t_{h+1} || v_+,
  q_h=kappa^2 c_-^2 B, q_{h+1}=kappa^2 c_+^2 A.  All pass (worst residuals 1e-6..1e-9, consistent with solver tolerance on stiff points).
  max(step 1 ratio)=1+2e-11, max(step 2 ratio)=1+1e-12, max(p c_- c_+)=1+3e-12 (equality = Myers-Perry points (0,0)). min(Omega.chi/2)>0 always.
- NOTE found while re-deriving: \hat t_i must be the axial part in the xi-decomposition t_i = dt(t_i) xi + \hat t_i (not the k-decomposition).
- NOTE: admissibility |det(v_j,v_{j+1})|=1 is never used, so the theorem should hold for arbitrary real rod vectors:
  |det(c_- v_-, c_+ v_+)| <= |det(v_L,v_R)|  (covers orbifold points, ALE asymptotics). To be checked.
- mu^2>0: elementary proof from d(rho N^{-2} h_ij dω^j)=0 => Omega.J>=0 => mu^2 >= ell. No positive mass theorem needed.

## 2026-12-23 10:05 — stronger all-pairs bound tested and REJECTED
- Tried: |det(c_j v_j, c_k v_k)| <= 1 for every axis rod j left / k right of the horizon (would leave only Myers-Perry and rings). pairs1.py, 6 seeds, ~31000 configs.
  False for two-sided structures: e.g. bs=[-2], as=[-1], l=[0.163,0.077,18.423], chi=[11.305,10.64] gives 1.154 for the non-adjacent pair (v_-, v_R);
  bs=[2],as=[1],l=[17.968,.06,.063],chi=[-13.88,7.497] gives 1.096. For one-sided structures no violation seen (max 0.9974).
  The proved statement concerns only the pair adjacent to the horizon and is unaffected (max stays <= 1).

## 2026-12-23 09:56 — time stamp correction
- The entry stamped '10:05' above was written at 09:55 (estimated stamp again). Entries from here on are stamped automatically by work/logit.sh.

## 2026-12-23 10:00 — degenerate horizon: numerical test passes; proof sketch
- ext1.py (l_H=0, gluing matrix K=1-\hat\chi xi^T/(2(k-z0)), obtained by continuation l_H -> 0): 5 seeds x 40 s, 6971 accepted, 26 rejected.
  max p c_- c_+ = 0.9741; max[c_-^2/(a alpha_-/2mu^2)] = 0.9938; max[p^2 alpha_- alpha_+ a b/(4 mu^4)]^{1/2} = 0.9992 (all <= 1, all have at least one extra axis rod).
  G=P^T F0^{-1} P regular at z0 to 1e-9, G0(dt,dt)=4b, G0(dt',dt')=4a, G0(dt,dt')=0 to 2e-10.
- Proof sketch for degenerate case (details to be written): Step 1L c_-^2 <= a alpha_-/(2 mu^2), Step 1R mirror, Step 2 p^2 alpha_- alpha_+ <= 4 mu^4/(ab). Product gives p c_- c_+ <= 1.
- Needs near-horizon scaling in Weyl coordinates; fetching arXiv:0906.5565, 0806.2051 for the precise statements.

## 2026-12-23 10:04 — proof re-derived in detail; imported facts pinned down
- Re-derived every step of the nondegenerate proof from: LT product formula F_0=-P_1..P_n C + symmetry; corner relation c_{j-1}^2|r+|=c_j^2|r-|; signs of f_j on rods; Omega.chi>=0.
  Clean facts obtained: F_0 = 2k e1e1 + diag(1,g,0)+O(1/k) follows from product formula + symmetry alone; tau_h || v_-, tau_{h+1} || v_+ - chihat(v_+) xi from residues;
  F_H(tau_h,tau_h)=-x+O(x^2) via 2x2 minors; A,B nonzero from y_h^T F_0 e_0 = -1/(2y) and xi^0=1.
- Degenerate case: near-horizon expansions lambda_ij=lambda_ij(x)+O(r), Y_i=Y_i(x)+O(r), omega=Omega-k r+O(r^2) taken from Figueras-Lucietti arXiv:0906.5565 (opened, sec. "Near the horizon", Appendix A).
  They also give the identity int rho/det(lambda) lambda^{ij} dY_i dY_j = (4/pi) Omega.J (>0 unless static), valid for degenerate and nondegenerate horizons => mu^2>0.
- Equality case: forces all other residue vectors tau to vanish => no extra nodes => Myers-Perry (uniqueness for that rod structure). So: regular + horizon not S1xS2 => Myers-Perry.

## 2026-12-23 10:08 — novelty search, second pass
- arXiv API (6 queries: "black lens", "black lenses", "rod structure", 5D vacuum uniqueness, biaxisymmetric, lens space+horizon) and INSPIRE citation lists of 2012.00381, 2008.12761, 1711.05229, 0906.5565.
  Nothing newer than 2612.22142 (Armas, 14 Dec 2026) on vacuum black lenses. That paper: (i) reports IRSI note covers 4-rod L(n,1), generic spins, nondegenerate; (ii) extends to extremal
  4-rod L(n,1) under extra assumptions, incl. the same gluing matrix I+N/(2k) across the extremal horizon; (iii) CONJECTURES nonexistence "even with additional axis rods";
  (iv) L(5,2): searches in 5,6,7-rod structures, no regular root. My theorem would prove the conjecture for connected horizons.
- 2608.23325 (Han-Khuri-Weinstein): 4D multi-Kerr excluded, angle defect negative on every bounded rod (max. principle) - 4D analogue, different method.
- 2508.19415: regular Chen-Teo family: horizon S^3, infinity L(2,1). Consistent with ALE version p <= N (1 <= 2). Good external consistency check to run.

## 2026-12-23 10:13 — high-precision verification passes
- solution/code/axis_solver.py = consolidated double-precision solver (from work/num/rods.py, phys.py, ext1.py). solution/code/verify_highprec.py = independent mpmath check (100 digits).
- First two versions of the checker FAILED for numerical reasons, not because of the identities: (i) 90 digits with limits taken at distance 1e-45 leaves no digits after inverting F_0
  (condition number 1e90); (ii) s.t and the double-pole coefficients at zeta lost all accuracy when read off at finite distance. Fixed by computing Laurent coefficients with contour sums.
- Now: 23 configurations (12 nondegenerate, 11 degenerate; up to 4 axis rods next to the horizon, p up to 5), 41 resp. 38 checks each: 0 failures, worst error 1.2e-79.
- Observation: in the degenerate case c_-^2/(a alpha_-) = c_+^2/(b alpha_+) to 100 digits (analogue of "surface gravity equal at both poles").

## 2026-12-23 10:22 — proof re-derived a second time line by line; geometric reformulation
- Re-derived all steps (product formula, residues, Step 1, horizon function, Step 2, equality, degenerate gluing, local lemma) from the imported facts (LT 2008.12761 sec. 2-4 + App. B, FL 0906.5565 sec. 2-3 + App. A). No gap found.
- Cleaner statement: with R_-, R_+ = radii of the non-collapsing circles at the two poles of the horizon (norm of u, |det(v_-,u)|=1), 2mu^2 = 8M/(3pi):
    (i)  p R_- R_+ <= 8M/(3 pi)       (Step 2; only uses the Killing part g_AB, no cone factors)
    (ii) c_- c_+ 8M/(3 pi) <= R_- R_+ (Step 1)
  R_-^2 = 4 B q_h = (2 B kappa c_-)^2, R_+^2 = 4 A q_{h+1} (nondegenerate); R_-^2 = b alpha_-, R_+^2 = a alpha_+ (degenerate). Myers-Perry: equality in both (R_-R_+ = rho_0^2, checked by hand).
- (M1) also gives purely algebraically mu^2(mu^2-ell) >= 0.
- Corner relation: found a short direct proof (dnu/dtheta = O(r) on small semicircles if g_AB is smooth in r-(z-z_j), r+(z-z_j)), so it also covers conically singular solutions.
- Regularity is only needed on the two axis rods adjacent to the horizon.

## 2026-12-23 10:25 — exact-metric tests pass
- solution/code/check_exact_metrics.py (60-digit mpmath, 21 s): Myers-Perry with two spins, nonextremal (4 cases) and extremal (2 cases): product formula (with R_h, resp. gluing factor K=1-chihat xi^T/2x)
  reproduces the exact metric on the left axis; c_L=c_R=1; kappa; b_0(z_1), b_n(z_n) by quadrature; R_-R_+ = 8M/(3 pi) exactly.
- Chen-Teo rotating black lens 0808.0587 (18 parameter sets incl. a=0 Emparan-Reall rings): transcribed metric solves the vacuum equation; cone factor from the metric c_+=1/m; kappa, Omega ok;
  double-precision solver reproduces c_+, Omega, kappa to 1e-7. Inequalities: p R_-R_+/(8M/3pi) in [0,0.981], R_-R_+/(c_-c_+ 8M/3pi) in [1.06,5.98]. 0 failures.
- Closed form scan of p c_-c_+ = n/m for their range I (2e6 points): max 0.999996 (<1). Chen-Teo state m^2>(n+a)^2, consistent with the general bound m>=n.
- First run failed: ZeroDivision in the test itself (cos^2 theta by cancellation at |z|~1e50); fixed with a cancellation-free formula.

## 2026-12-23 10:32 — random scans of the two final inequalities: 0 violations
- solution/code/scan.py tests ONLY the final statements (up = p R_-R_+/(8M/3pi), lo = c_-c_+ (8M/3pi)/(R_-R_+), fin = p c_-c_+). 6 jobs x 40 s: 13085 solutions, 228 rejected (solver/closure), 0 violations.
  int (0-3 rods per side): 5906; long (4-7 finite axis rods): 1443; real rod vectors: 2611; degenerate horizon: 3125.  max: up 0.99922, lo 0.99167, fin 0.96956 (Myers-Perry excluded, there all three are 1 to 1e-6).
- Before that, four versions of the script printed 'VIOLATION' lines. All traced to the evaluation of R_+-, not to the theorem: (1) dual() used the time component of the 3-vector; (2) evaluating the metric
  1e-7 from a pole loses all digits; (3) circle averages can enclose spurious poles. In all of them fin<=1. The one flagged integer case (bs=[3,-3,1], as=[3,3,-3], up=1.0149) was recomputed with 100 digits: up=0.98230.
  Final version: ratio of Laurent coefficients at the pole.
- Identity R_-=2B kappa c_-, R_+=2A kappa c_+ confirmed independently from the horizon metric (3e-8 in double precision, 12 digits in mpmath).

## 2026-12-23 10:35 — computer algebra checks pass; regular ALE black holes consistent
- solution/code/check_algebra.py (sympy, exact): 26 checks, all pass (X_j, R_j, gluing components, corner lemma, asymptotics of F_0, node expansion with exact rational matrices, horizon factors, minor identity, (V)<=>(M)<=>(M'), Step 2 algebra, local lemma, determinants, Myers-Perry saturation).
- check_exact_metrics.py part C: opened arXiv:2508.19415 (regular vacuum black holes, horizon S^3, infinity L(2,1); special curve a=3(1-c)/(3+5c), b=4c(3-c)/(5c^2-6c+9) of the Chen-Teo metric). Found: n=1, cone factor of (1/2,1/2) = 1 (regular),
  p c_-c_+ = 1 <= N = 2. So the ALE version p c_-c_+ <= |det(v_L,v_R)| does not contradict the known regular ALE solutions, and asymptotic flatness (N=1) is what excludes the lens.
- Derived Omega.chi>=0 directly in my conventions: int rho/det(lam) lam^ij grad chi_i.grad chi_j = int d(chi_i d omega^i) = Omega.chi. In the degenerate case mu^4=a+b+...>0 then gives mu^2>0 without using the exclusion of static extremal black holes.

## 2026-12-23 10:53 — verifier extended (radii, residue sums, local lemma) + negative control
- verify_highprec.py now also tests: R_-^2=4Bq_-, R_+^2=4Aq_+ from the horizon metric, R_-=2B kappa c_-, R_+=2A kappa c_+, and in the degenerate case the residue sums for S(k), the local lemma omega_0^2-P_0B_1=G_zeta(dt,h_0)^2/4,
  R_-^2=b alpha_-, R_+^2=a alpha_+ from the axis metric. 23 configurations, 44 (nondeg.) / 45 (deg.) checks each = 1023 checks, 0 failures, worst error 1.2e-79. (Previous version: 910 checks.)
- Negative control (python3 verify_highprec.py control): Omega_1 shifted by 1e-20 -> 78 of 133 checks fail at the 1e-20 level (the others are structural identities valid for any product formula). So the checks are not vacuous.
- Re-read the sources to quote them correctly: LT App. B derives the corner relation from smoothness on both sides (all c_j=1), so for conically singular rods my own corner lemma is needed (state this).
  2612.22142 supplement: four-rod L(n,1), n>=2, only; 'Additional axis rods ... lie outside this argument'; L(5,2) tested numerically; general nonexistence is stated there as a conjecture.

## 2026-12-23 11:00 — solution.md, README.md written (first complete version)
- solution/solution.md: statement, imported facts, complete proof (nondegenerate and degenerate), equality case, corollaries, remarks, checks, limitations, Appendix A (where the LT formulas come from).
- First read-through corrections: notation clash (tau_l in sec. 4 renamed pi_l), sign in the reflection argument beta_0^refl = Pi C beta_n(-z), integration constants of beta_0, beta_n stated, corner estimate made precise.
- New script code/nonadjacent_pairs.py: the counterexample to 'all pairs across the horizon' at 100 digits: 1.153894687 and 1.097068027 (closure c_n=1 to 1e-83).
- README.md written, status.json refreshed. Next: adversarial review.

## 2026-12-23 11:07 — exact ring with two spins (extremal too) and static example pass
- code/check_doubly_spinning_ring.py: Pomeransky-Sen'kov ring (hep-th/0612005, opened). 5 nonextremal + 4 extremal parameter sets, one finite axis rod next to the horizon. Axis solution (2.10) (K of Lemma 7 in the extremal case) reproduces M, Omega_i, c_+=1, closure, R_+-, axis metric (<1e-60). 0 failures.
  This is the first independent exact test of the degenerate branch (Lemmas 7, 8, Prop. 9) with an EXTRA rod. (Two crashes on the way: mpf('.0') is not a number for mpmath; and for lambda=.6, nu=0 a test point lay exactly on the ergosurface, where the coordinates of the paper are singular - parameter changed to .55.)
- Exact (sympy): R_-=2k(1-y_h)/|1+y_h|, R_+=2k(1-nu y_h)/(1+nu y_h), R_-R_+/(8M/3pi)=(1+lambda+nu)/(2 lambda) > 1 because lambda<1+nu. So the constant in Corollary 4 is optimal.
- code/check_static_example.py: rods m_2|m_1|H|m_2|m_1, static, closed forms for c_+-, kappa, R_+-; agree with the Weyl metric (5e-12) and with (2.10) (1e-55); (a),(b) reduce to z21 z43<=z42 z31 and z31 z42<=z41^2. Added as Remark 6.
- solution.md, README.md, status.json updated; placeholder reference in sec. 2.2 fixed.

## 2026-12-23 11:11 — constants optimal for every p (Chen-Teo, b->1); a false alarm
- Exact: on the Chen-Teo family put 1-b=beta, a^2(1+b)=beta(1-delta) (Range I <=> 0<delta<1). Then n=2a[c+(1-delta)(b-c)/(2-beta)]/(delta(1-c)), n/m=2 sqrt(1-delta)[c+(1-delta)(b-c)/(2-beta)]/((1-a^2)(1+c)).
  With n=p and c fixed, beta->0: a~sqrt(beta/2), delta~a(1+c)/(p(1-c)) -> 0 and n/m->1. So p c_-c_+ -> 1, and then (a) and (b) are both saturated in the limit. The constants cannot be improved for any p>=1. (Limit = singular extremal singly spinning MP bound J^2=32M^3/27pi.)
- FALSE ALARM: first run showed p R_-R_+/(8M/3pi)=1.00000081 > 1 for p=7, c=.1, 1-b=1e-12. Cause: metric evaluated at distance 1e-20 from the pole of the horizon, not small enough there (R_-=5.7e12). Offsets 1e-25,1e-30,1e-40,1e-60 converge to 1-6.17e-8 < 1. Script now evaluates at 1e-40 and 1e-50 and tests convergence. Script: code/check_optimality.py.

## 2026-12-23 11:14 — hypothesis (E) follows from smoothness of the degenerate horizon (new Lemma 10)
- Read Kunduri-Lucietti-Reall 0705.4214 (Gaussian null coordinates, sec. 2.1) and Kunduri-Lucietti 0806.2051 (vacuum near-horizon data: h_i=k_i/Gamma, k^i const, F=(A_0 Gamma+k^2)/Gamma^2, A_0<=0 with equality only for k=0).
- Derivation: with rho^2=R^2 Q, Q=w*Qhat, Q|_0=C^2 det(lambda)/Gamma>0, dz=-*drho becomes a smooth 1-form in (R,sigma); r=R*S with S smooth and >0, cos(theta)=zhat/S. So (R,sigma)<->(r,cos theta) is a diffeo up to r=0 and up to the poles => lambda_ij, chi_i, omega^i/r smooth. (E) is now a lemma for smooth horizons, not an assumption.
- code/check_smooth_horizon.py: 10 sympy identities ok; exact extremal PS ring (nu=.04,.2,.5): 2d Chebyshev coefficients of lam_ij, lam_i2/sin^2, omega^i/r, det(lam)/sin^2 on [0,r0]x[-1,1] decay geometrically (factor <=0.028 per 4 orders).
- One failure on the way: for nu=.5 the coefficients did not decay. Cause: root finder returned points BEHIND the horizon (u<0) having the same (rho,z). Now rejected and counted (3 cases). A second FAIL (nu=.2) was only the absolute threshold 1e-6 after lowering N from 20 to 18; criterion is now the decay rate.

## 2026-12-23 11:40 — referee 1 report (non-extremal proof) received; literature hit; two-horizon exploration
REFEREE 1 (independent agent, own axis solver; scripts in work/review1): no fatal error; every step of secs. 2-7 + App. A re-derived. Findings to act on:
 1. GAP: smooth => (H2) / continuity of Psi at the nodes was asserted, not proved (LT: "Clearly we must impose continuity"). Repair suggested (saddle of the harmonic function rho in x_a=sqrt(X_a)). -> to be written as a lemma.
 2. For conical solutions the class must be defined completely (regularity at open rods, lambda_ij>0, falloff), not only (H2).
 3. WRONG side remark: A=B=mu^2 for Myers-Perry holds only without spin (A=mu^2+s_1^2, B=mu^2+t_2^2). Saturation itself is right.
 4. "constants optimal" for p>=2 is within the class allowing conical singularities; lambda_ij>0 for rotating Chen-Teo Range I only checked numerically by CT.
 5.-8. LT corner relation has c^{-1} (fine for c=1); identification F_j(v_j,v_j)=f_j needs det F_j=-1; (a) also needs node regularity; R_- outer/R_+ inner for the ring; reused symbols; Remark 6 bound 1/2 can be 1/4.
LITERATURE: found arXiv:2608.23325 (Han-Khuri-Weinstein-Xiong, "Kerr Black Hole Uniqueness", Aug 2026) and 2609.11140 (electrovacuum). 4D only: no equilibrium of several black holes (all bounded rods have negative log angle defect), via maximum principle for the Weyl conformal factor. No 5D statement. To be cited as the 4D analogue.
TWO HORIZONS (outside PC-8431, exploratory, work/multi): multi-horizon version of the axis solver.
 - first runs gave configurations with ALL cone factors >1; these were SPURIOUS branches of the algebraic equations (wrong signature inside rods, or not connected to the static solution). Added full signature test and continuation from the static solution along several paths.
 - verified example m_2|L(2,1)|(2,1)|ring|(2,1)|m_1, lengths (.5,10,.5,5), chi_ring=(-1280,2560), lens without spin: p c_-c_+=1.11991458425396 > 1 (100 digits, closure 1e-94, 3 paths). So connectedness is essential for (c). code/two_horizons.py.
 - no balanced lens found: on the physical branch the smallest cone factor stayed below 1/sqrt(n) (n=.5: 1.300<1.414, n=1: .961<1, n=2: .682<.707, n=3: .546<.577).
 - connected ring horizon with extra rods: smallest cone factor <1 in all structures tried (B1 .961, m2|H|m2|(1,1)|m1 .950, two 3-rod chains .47,.73), >1 only for the standard ring structure.

## 2026-12-23 11:45 — referee 2 report (extremal case, literature); corner lemma checked numerically
REFEREE 2 (independent agent; scripts in work/review2): no fatal error in sec. 8, Lemma 10, Remarks 2,4,5. Own code: 32 extremal solutions with 1-5 finite rods satisfy all identities of sec. 8 (<1e-59). Findings to act on:
 A1. FALSE sentence: "no other work that treats additional axis rods or general L(p,q) in vacuum" - 1807.03452 (Thm 3, sec 4.5: RP^3 lenses with 1 and 3 finite rods), 1810.13210 (identities, arbitrary extra rods), Evslin 0806.3389, CT sec 4, KWY sec 4, 2612.14969. Correct: no other nonexistence/regularity theorem.
 A2. cite 2611.03750 (Aksteiner, 4D Riemannian: rank-one residues of definite sign, bounds on |det(v_a,v_b)|) and 2608.23325.
 A3. credit [Ar] supplement for the extremal gluing matrix I+N/(2k) and the positive double pole.
 A4. LT2 sec 5 already asks whether exotic rod structures always give conical singularities; residue signs from signature are in LT2 sec 2.
 A5. KWY existence theorem needs a compatibility condition and excludes degenerate horizons; their sec 8.1.2 expects many more regular solutions.
 A6. assumptions of LT sec 2.1 include "non-degenerate"; for extremal cite FL sec 2.2. A7. (E) is stronger than FL's version.
 A8. A=B=mu^2 (same as referee 1). A9. "less than 1e-6" wrong for p=1 (1.36e-6). A10. Remark 5 wording (Range II). A11. table wording. A12. titles: "connected horizon".
 B13. mass formula at kappa=0 needs one line. B14. (3.9) used, not only Lemma 3(iv). B15. T^2-invariant cross-section: average. C16. small items.
CORNER LEMMA (smooth => (H2)): proof worked out (saddle of rho in x_a=sqrt(X_a)); code/check_corner_smoothness.py: 4 sympy identities, exact MP (2 spins, both poles) and exact PS ring (2 parameter sets, both poles + axis-axis corner): 2d Chebyshev coefficients of g_AB, g(v_j,.)/w_1, g(v_{j-1},.)/w_2, X_a/w_a fall to <1e-15 at order 15; control |v_j| stays at 6e-4.
 (First version of the script reported FAIL only because my criterion for the control was wrong: power-law decay gives a ratio .25 between orders 11 and 15. Criterion now: control >1e-5 and functions <1e-12 at order 15.)

## 2026-12-23 11:59 — linear system derived and checked; edits 4-6 of solution.md
- Appendix A rewritten as a self-contained derivation of the axis solution (spectral function/cut, rods and nodes, relation across the cut, infinity => C, branch-point limit => F_j on the axis). New Lemma 2(i): smooth metric => (H1),(H2) at every rod end. New Proposition A. Both written AFTER the two reviews -> need their own review.
- code/check_linear_system.py: integrates the Belinski-Zakharov system numerically for exact metrics at complex k and compares with the node product and with C on the cut. Residuals: MP 2.5e-13, extremal MP (gluing matrix K) 3.6e-13, PS rings 8.1e-12 / 2.8e-12; cut: 8.6e-11, 9.9e-11, 2.8e-9, 7.7e-10. 8 sympy identities ok.
  Problems on the way: brentq/quadrature near infinity ill-conditioned -> Gauss-Legendre in (x,y) at 40 digits; MP residual 3.4e-6 was double-precision cancellation in g(xi,.) -> mpmath; extremal residual 2.2e-8 was rounding in sqrt(B^2-4a^2b^2) -> L=0 set exactly.
- check_optimality.py part 3: lambda_ij>0 for the rotating Chen-Teo members used (26896 grid points). check_static_example.py: also checks c_-c_+<=1/4.
- Opened Lu-Mei-Pope 0804.1152 (cited in Remark 2).
- Text errors corrected in solution.md: [KMWY] section number (4.5, not 5.5); "no other work treats additional axis rods" (false); A=B=mu^2 (false with spin); "less than 1e-6" -> <=1.4e-6; removed an unverified side remark.
- Proofread again: secs 0-4, 7, 8.1-8.4.

## 2026-12-23 12:35 — two more papers cited, PDF version, third referee started, ring exploration
- Found and cited: Tomizawa-Mishima 1902.10544 (four-soliton L(2,1); CTCs near the corner whenever there is no conical singularity) and Tomizawa-Suzuki 2209.11640 (static lens in a bubble of nothing; not AF, not balanced).
- All sections and Appendix A of solution.md re-derived by hand once more: no mathematical error. Formatting fixed (\rm, \!, long equation). New: solution/solution.pdf (18 pages) made by code/build_pdf.py (pandoc + typst).
- Third independent review started 12:01 (sections 2.1-2.2, Lemma 2, Proposition A, Appendix A = the parts written after reviews 1 and 2).
- EXPLORATION, not part of the result: regular black rings (p=0) with extra axis rods (scripts in work/ring).
  * m_2|v|H|v|m_1, v=(n,1): numerically sup min(c_-,c_+) = 1/sqrt(n) (.910 found for n=1, .57 for n=2), reached only when all rods are short compared with mu. A naive guess 1/c_-^2+1/c_+^2 >= 2n is false (n=2: c=(.565,1.537)).
  * chain_test.py, real rod vectors with |v1 v2|=1 and additional rods further out: min(c_-,c_+)=1.145 occurs (nl=1), so a bound that uses only the two horizon-adjacent cone factors is false for rings; the product over all corners stayed < 1.
  * feas_R2.py: the scalar inequalities I have for this structure are infeasible for c_-=c_+=1 numerically (sup = 0 reached only in the degenerate limit d,e,l->0). Not proved.

## 2026-12-23 12:43 — correction on feas_R2 (ring exploration); rigidity theorem opened
- CORRECTION of the previous entry: in feas_R2.py the equality constraint enters as "-3*penalty" inside the min, so the largest possible value is 0; "best = -0.000000" for v=(1,1) therefore means FEASIBLE (e.g. l->0, alpha*d=.6, beta*e=.4, d/(d+e)=.8 satisfies all inequalities with slack). The scalar inequalities do NOT exclude the ring structure m_2|(1,1)|H|(1,1)|m_1. Only v=(2,1) (-0.057) is infeasible numerically.
- Opened gr-qc/0605106 (Hollands-Ishibashi-Wald, rigidity, Thm 2), 0809.2659 (Hollands-Ishibashi, extremal, diophantine condition), gr-qc/0203004 and hep-th/0206049 (Gibbons-Ida-Shiromizu, static uniqueness).
  Consequence with Theorem 1 (to be added as Corollary 5): an analytic nondegenerate black lens without two axial Killing fields must have d_t = K + Omega*phi with a single phi with closed orbits. If the orbits of d_t-K are not closed, HIW give two commuting axial Killing fields and Theorem 1 applies; if d_t = K the solution is static, hence Schwarzschild-Tangherlini.

## 2026-12-23 12:59 — W-picture: sharper form of (b),(c)
Ring exploration led to a cleaner structure that sharpens the main theorem:
- U=R^n with form diag(sigma_i) contains columns T^(l), hat s, check s; W={hat s, check s}^perp is Euclidean of dim n-2. With D'=vol_W(T^(l), l<h; e_i^W, i>h+1), D=vol_W(e_i^W, i<h; f_l^W, l>h+1):
  kappa^-2 = 2AB D'^2/mu^2,  c_-c_+ 2mu^2 = D'^2 R_-R_+,  p R_-R_+/(2mu^2) = |D/D'|,  p c_-c_+ = |D D'|.   (6468 random solutions, double precision, worst 2e-6)
- Gram matrices 1-2 tt^T and 1-2 ss^T give D'^2 <= (1-2 sum_{l<h} tt_l^2)(1-2 sum_{i>h+1} ss_i^2) (Hadamard), and 2tt_1^2 = p_1 c_1 N_1, 2ss_n^2 = p_n c_{n-1} N_n with N = sqrt(-g_tt) at the first/last axis corner. So (b),(c) get the factor (1-p_1c_1N_1)(1-p_nc_{n-1}N_n). Checked by hand on the exact PS ring: N=(1+nu-lambda)/(1+nu+lambda), R_-R_+(1-N)=8M/3pi exactly.
- conj_test.py: "product over all corners <= max(c_-/c_+,c_+/c_-)" is FALSE for real rod vectors when v=m_2 (Q=+1.48 for m_2|H|m_2|(-8.07,201.6)|m_1). No general ring theorem from this.
- r2exact.py: complete exact scalar system for m_2|v|H|v|m_1 verified (<=6e-9); r2feas.py: for v=(1,1), c=1 solutions only in the degenerate limit. No proof for rings.

## 2026-12-23 13:15 — Theorem 1' / Appendix B / Corollary 5 written; third referee report received and worked in
- solution.md: new Theorem 1' (sharper form of (b),(c)), Corollary 5 (what is left for one axial Killing field), Appendix B (proof of Theorem 1'). Appendix B re-derived line by line against secs. 2-8 (nondegenerate and degenerate): no error, some wording changed.
- code/verify_highprec.py extended by the identities of Appendix B: groups 0-5: 162+222+222+226+220+220 = 1272 checks, 0 failures, worst error 1.21e-79. Control: 102 of 162 fail as they should.
- code/scan.py now also tests (b'),(c'): six runs of 60 s: 2024+2033+3248+3315+1781+3221 = 15622 solutions, 289 rejected, 0 violations; max of (b') ratio 1.000000001 (equality cases, one extra node: |ratio-1| <= 9.2e-9).
- code/check_sharper_form.py (new, sympy + numbers): Chen-Teo: N^2=(1-b)/(1+b), (1-c)(N+a)(m-n-N)=c(2N^2-a^2(1+N^2))+a^2(1-N^2); Pomeransky-Senkov: R_-R_+(1-N)=8M/3pi; static example. All True; (b') equality on 6 Chen-Teo metrics <= 1.9e-19.
- THIRD INDEPENDENT REVIEW finished (sections 2.1-2.4, Appendix A; own code, 12 exact metrics, 39 symbolic identities): no fatal error. Findings: F1 c_0=c_n=1 needs the normalisation of nu at infinity (gap, small); F2 (H1)/cone angles paragraph of Lemma 2(i) too short (gap, small); F3 wrong reference for det F_j=-1; F4 wrong remark on [LT, App. B] at horizon nodes; F5-F12 wording; F13 shorter proof of Lemma 2(ii); F14 notation. Each one checked by me and repaired in solution.md.
  F4 checked in the TeX source of 2008.12761 (eqs. regcorner, contHA): correct, LT's formula contains the horizon rod through kappa^2; only axis rods with c != 1 differ.
  F13 checked with sympy: d_theta nu = (w_2 n_1 - w_1 n_2)/(4 rho) exactly; check_algebra.py updated, 26/26 pass (8 s).
- Opened Tod-Metzner-Mason 1303.0849 (continuity of |z-z_j|e^{2nu} at a node of two axis rods: their sec. 3.3; factorised form near a node: sec. 3.2). Cited in Lemma 2.

## 2026-12-23 13:22 — complete metrics with several extra axis rods (check_full_metric.py)
- The third referee could not test a metric with two spins and several extra rods (no closed form known). Built such metrics: F_0(k) continued off the axis by Riemann-Hilbert factorisation. With k=z+(rho/2)(lam-1/lam) and rank-one poles the problem reduces to a linear system of size n+1 at each point: sum_l T_il(1+lam_i lam_l)u_l^T+lam_i s_i(m_2)x^T=-s_i^T, sum_l lam_l(2/rho)t_l^(m_1)u_l^T=-m_1^T; Phi=X(-1/lam)^T F_0 X(lam); w^a=-2 sum_l t_l^a u_l(m_2)+const.
- code/check_full_metric.py: 7 cases (p=5,3,2,4,1,0,2; 2 or 3 finite axis rods; two spins). Vacuum equation for the full 3x3 metric to 3e-25...9e-24, det g+rho^2 1e-50, mass 1e-18, c_n-1 1e-21, c_j constant along rods 1e-10 or better, c_j equal to the corner recursion 2e-11 or better, lam_ij>0 on 256 grid points. (a),(b),(c),(b'),(c') hold with the measured values. 0 failures. Output data/check_full_metric.txt.
- First run: 3 cases failed only because of my evaluation point rho=1e-16 (matrix Phi ~ rho^-2 on rods parallel to m_1, loss of 32 digits): now rho=1e-10.
- Fourth independent review (Theorem 1', Appendix B, Corollary 5, rewritten parts of Lemma 2) started 13:16.

## 2026-12-23 13:41 — one-sided theorem (paper proof), two-sided and crossing tests
- NEW on paper (not yet in solution.md): "one-sided theorem". Nondegenerate horizon that touches the right semi-infinite axis rod (h=n-1). Then for every axis rod I_j with j<=h-1: |v_j^(2)| c_j <= 1-2 sum_{l<=j} (t_l)_(m1)^2 < 1. For a regular solution all v_j on the left are then +-m_1, and as neighbouring rod vectors are independent there is at most one finite axis rod: Myers-Perry or the rod structure m_2|m_1|H|m_1 of the known black ring.
  Proof idea: Cauchy-Schwarz in W for sub-boxes of T gives |det T_[j]| <= Delta_j Delta_{o,j}; the residue identities (G1),(G2) of the 2x2 minors of F_0, summed with weights (z_{h+1}-z_l), give Delta_{o,j} <= Delta_j.
- Numerics (double precision): onesided.py 3529+3750+3139=10418 one-sided solutions, 0 violations (max .9972); subbox.py 2058+2093=4151 solutions: Delta_{o,j}<=Delta_j always (max ratio .99977).
- Rods on both sides: twosided.py 1248+1275+622=3145 solutions: min(|v_j^(2)|c_j,|v_k^(1)|c_k) max .950. optmin.py: sup=1 only in the trivial limit (a corner disappears). On paper: for exactly one finite axis rod on each side min(|v_-^(2)|c_-,|v_+^(1)|c_+)<1, so the regular ring m_2|(1,+-1)|H|(1,+-1)|m_1 is excluded.
- optcross.py: "crossing" version min(|det(v_i,v_k)|c_i c_k,|det(v_j,v_m)|c_j c_m)<1 for i<j<h<k<m: no violation (sup 1 in trivial limits; ring case .58 and .72). optnf.py (near/far scales): general vectors sup 1 in the trivial limit, ring vectors .50. Conjecture only.

## 2026-12-23 14:06 — PROOF (paper) that regular rings have exactly one finite axis rod: complete classification
Path: boxes.py (volumes of all index boxes; identity |det(v_j,v_k)|c_j c_k = |det P| verified to 1e-5 in double precision, 9768 solutions), optbox.py (inner crossing ratio: sup = 1 only when the horizon decouples),
optT.py (version without the factor Delta^2 is FALSE: ratio up to 5840), corner_test.py (Delta^2 <= 1-E_jN_j at every corner, 7142 solutions, not proved), optG.py: min(N_-,N_+)*G <= 1 numerically sharp -> proof found:
Setting p=0, v=v_-=v_+, alpha=v x xi, a_c=alpha(tau_c) (c in L={l<h} or U={i>h+1}; a_h=a_{h+1}=0), Gamma=G(alpha,alpha)=Om_u^2-sum_L a_l^2/(k-z_l)+sum_U a_i^2/(k-z_i), Gamma(z_h)=-1/R_-^2, Gamma(z_{h+1})=-1/R_+^2,
 a'=F_0^{-1}(dt,dt), a=F_0(d_t,d_t); lapse at a left corner N_l^-2=a'(z_l), at a right corner N_i^-2=a(z_i). f_{h-1}=Lam_-^2-a'Gamma, f_{h+1}=Lam_+^2-a Gamma, f_{h-1,h+1}=Lam_-Lam_+-Gamma.
 x := sum_L rho_l^- g_l + sum_U rho_i^+ g_i in W (g = "good" vectors T^(l), e_i^W of Appendix B), rho_c = +-a_c/N_c = coefficients of Y_{h-1} resp. F_0Y_{h+1}. (x,g_l)=rho_l^- - rho_l^+, (x,g_i)=rho_i^+ - rho_i^-.
 (M1) sum_L (z_h-z_l)(x,g_l)^2 + sum_U (z_i-z_h)(x,g_i)^2 = l(A+t)/R_+^2, t=th_{h+1}^2 (residues of (k-z_h)F_0(Y_+-Y_-,Y_+-Y_-)).
 Cauchy-Schwarz with weights + (5.9),(5.10): sum_c |a_c (x,g_c)| <= mu^2/(R_-R_+). So |x|^2 = sum_c (rho_c)(x,g_c) <= max(1/N_c) mu^2/(R_-R_+).
 Corner relation: p_{h-1}c_{h-2}c_+ = 2c_-c_+ a_{h-1}^2/N_{h-1}; Lemma B2: 2mu^2 c_-c_+ = Delta^2 R_-R_+; |a_{h-1}|Delta/N_{h-1} <= |x| vol(g_c, c != h-1).
 => if N_{h-1} <= N_{h+2} (or there is no right corner): p_{h-1} c_{h-2} c_+ <= (1-2sum_{l<=h-2} tt_l^2)(1-2sum_U ss_i^2), which is < 1 as soon as there is a second finite axis rod. Mirror statement otherwise.
 => a regular solution with p=0 has exactly one finite axis rod, i.e. the rod structure of the known ring. With Theorem 1: regular = Myers-Perry or known ring.
TO DO: 100-digit check of every identity, degenerate horizon, write-up (Theorem 2, Appendix C), independent review, fresh literature search.

## 2026-12-23 14:11 — Theorem 2 (rings) verified at 100 digits; novelty search; fourth review received
- code/check_rings.py (new, mpmath 100 digits): every identity and inequality of the ring proof on p=0 solutions, nondegenerate and degenerate, 1-3 finite rods left, 0-2 right, two spins, one case with real rod vectors: 19 true p=0 solutions, 583 checks, 0 failures, worst 5e-80. (Two further runs, left [1,2,1] right [1], had p=1 by a design error of the test case and failed the p=0 checks as they must; case replaced.) Control (Omega_1 shifted by 1e-20): 82 of 126 checks fail at the 1e-20 level.
- Degenerate horizon: same proof with l=0; needs Delta_refl=Delta, which is trivial because the Gram matrix (B.2) of the vectors g_c is invariant under reflection (T_il^refl=T_il). This also proves the "cross-check" at the end of 8.4.
- Sources re-read: LT 2008.12761, sec. on the black ring: "the Pomeransky-Sen'kov black ring is the most general regular solution within this class of rod structures" (nondegenerate). FL 0906.5565 Thm 2: at most one solution for given J_i and interval structure (degenerate).
- NOVELTY (rings/classification), INSPIRE citation lists: LT 2008.12761 (16), LT2 2012.00381 (13), KWY 1711.05229 (12), KMWY 1807.03452 (8), KL2 1810.13210 (10); arXiv queries: "black ring"+uniqueness+vacuum/five, "rod structure"+classification, biaxisymmetric+vacuum+black, "black hole uniqueness"+five-dimensional, "conical singularities"+five+rod, topological censorship+bubble+"black ring", "stationary vacuum black holes"+"5 dimensions". No nonexistence theorem for rings with several axis rods and no classification found. Tomlinson's thesis (2022, not on arXiv) could not be opened (host outside the allowed range).
- FOURTH REVIEW (Theorem 1', Appendix B, Corollary 5, end of Lemma 2, secs 10-11): no fatal error, no gap; 6 minor points, 6 style points, 1 optional strengthening (Corollary 5: "commutes with d_t and phi" can be weakened to "commutes with d_t"). To be worked in now.

## 2026-12-23 14:41 — Write-up of Theorem 2, classification (Corollary 4), Appendix C; new checks; renumbering
- NOTE on numbering: corollaries now have their own counter. Old Corollary 2,3,4 = new Corollary 1,2,3; Corollary 4 is new (classification); Corollary 5 keeps its number (statement widened: not only lenses, everything except Myers-Perry and the known ring).
- solution.md: Theorem 2 (sec. 0), Corollary 4, Appendix C (C.1-C.7), B.4 rewritten (Delta_refl=Delta, (B.6), (B.7)), Remark 8, Lemma 2(ii) with the smoothness argument written out, secs 1, 2.5, 7, 10, 11 updated; all points of the fourth review worked in except the optional one (weaker hypothesis in Corollary 5). Backup of the previous text: work/solution_backup_1430.md.
- NEW: extremal ring. For a degenerate horizon and p=0: R_-=R_+, c_+/c_-=b/a. With one finite axis rod and no conical singularity all Cauchy-Schwarz steps are equalities and the axis data follow by hand: z_3-zeta=mu^2N/(2(1-N)), chi_1^2=mu^6(3-N)^2/(2(1-N)), chi_2^2=mu^6(1-N)/2, 0<N<1. This is the extremal Pomeransky-Sen'kov ring (exact, sympy), and with FL Theorem 2 the classification is complete also for extremal horizons. Answers a question in FL sec. 4 (which near-horizon geometries belong to asymptotically flat vacuum black holes) in this class.
- code/check_rings.py groups 0-5: 677 checks on 22 solutions, 0 failures, worst 4.9e-80; control 82/126 fail as they should (data/check_rings*.txt).
- code/check_extremal_ring.py: 0 failures (exact part + 100 digits). Example: |det|cc=1.1190935 at the corner with the LARGER redshift factor, so the choice of the corner in Theorem 2 is necessary.
- code/scan_rings.py: 15847 random ring solutions with 2-6 finite axis rods (int 5225, real 5023, degenerate 5599), 175 discarded, 0 violations, max ratio .9992. First version discarded 23% of the runs with real vectors: the continuation path ran through a zero rod vector (v_+=-v_- replaced by +v_-); repaired.
- code/check_full_metric.py: two more ring cases (rods left/right 1/1 and 2/1); (d) and Lemma C1 measured on the complete metric in the three ring cases: .4411<=.6763, .4208<=.7237, .4268<=.7875. 9 cases, 0 failures.
- code/check_sharper_form.py: equality (b') for the Chen-Teo family now exact (sympy).

## 2026-12-23 14:57 — Closed form of all regular rings; Corollary 4 no longer needs [LT, 5.6]; run_all.py
- While the fifth review is running: for one finite axis rod all relations of Appendix C have a single term and can be solved by hand for NONDEGENERATE horizons as well. Parameters N (redshift factor at the centre), r=R_-/R_+: T=(1-N)/N, A=(r-N)/(N(r^2-1)), l=mu^2N(r-1)/((1-N)(r+1)), d=mu^2N/((1-N)(r+1)), Omega_1^2=(1-N)/(2mu^2), chi_1^2=8mu^6(1+r+r^2-rN)^2/((1-N)(1+r)^4), chi_2^2=8mu^6 r(1-rN)(r-N)/((1-N)(1+r)^4), 1<=r<=1/N; r=1 is the extremal family found before.
- sympy: identical with LT sec. 5.6.2 (omega_1^2=1-N, t=r+N) and with the Pomeransky-Sen'kov ring; every (N,r) in the range is realised by a PS ring. So Corollary 4 now needs only "rod structure + spins determine the solution" (LT Theorem 1 = Hollands-Yazadjiev; FL Theorem 2); LT sec. 5.6 is an independent confirmation.
- solution.md: C.7 rewritten (Lemma C3 for both kinds of horizon, (C.18)-(C.24)); secs 0, 2.5, 7, 10, 11 adapted; Remark 8: number .9986 corrected to .9992 (final scan). Backup: work/solution_backup_1505.md.
- code/check_ring_family.py (new): 13 exact statements; 19 relations on ten rings at 100 digits, worst 1.4e-80; negative control. 0 failures.
- code/run_all.py (new): runs all checks, 48 processes, 189 s with 4 jobs, 0 failed. All stored outputs in solution/data are reproduced literally (random scans excepted, which depend on the running time). Times quoted in sec. 10 replaced by measured ones.
- Own line-by-line re-reading of Appendix C (all formulas C.1-C.17 re-derived): no error found.

## 2026-12-23 15:20 — Fifth independent review received (Theorem 2, Corollaries 4, 5, Appendix C, B.4, Lemma 2(ii))
- Verdict: Theorem 2 proved; Corollary 4 proved given the cited literature once the regularity of the Pomeransky-Sen'kov ring is supported (B1); Corollary 5 proved given the cited literature. No fatal error, no gap in C.1-C.6, B.4, Lemma 2(ii). Own code of the referee: 1172 checks at 170 digits, 0 failures; 6.4 million static solutions, (d) never violated.
- Findings: B1 regularity of the PS ring used without proof/reference (referee gives a positivity certificate); B2 nondegenerate ring family should be derived (already done at 14:50, same formulas with rho=1/r); B3 one sentence on the hypotheses of [FL, Thm 2]; B4 number in Remark 8 (already corrected), sharpness of (d) can be proved with static rods; B5 definition for corners with p_j>1; B6 wording of Corollary 5; B7 style (quote of [KWY], [FL]/[KL] heuristics, mirror image).

## 2026-12-23 15:51 — Fifth review worked in; regularity of the known rings proved exactly; (d) is sharp
- B1: opened arXiv:0911.0802 (Chrusciel-Cortier-Garcia-Parrado) and arXiv:1010.0213 (Chrusciel-Szybka): they prove H(x,y)!=0, no struts, asymptotic flatness, extension through the horizon (extremal case included) and lambda_ij>0 for all PS rings with nu>0. Own exact proof code/check_ps_regular.py (sympy; positivity by coefficients of one sign after a rational substitution; nu=0 included; Ric=0 in rational arithmetic at 8 random points; control): 0 failures, 70 s + 34 s. Global hyperbolicity (left open in 1010.0213, assumed in the uniqueness theorems): short argument in C.7.
- Opened arXiv:0707.2775 (Hollands-Yazadjiev): the theorem asks for equal rod structure, mass AND angular momenta. We have equal mass, so it applies directly; text corrected.
- C.7: exact bijection t(alpha)=sqrt(N/r), t(beta)=sqrt(N r), t(u)=(1-u)/(1+u) replaces the intermediate value argument.
- B3: boundedness of Tr Psi at the corners and near a degenerate horizon: estimates written down (C.7).
- B4: (d) is sharp: static rings m_2|m_1|H|m_1|m_2|m_1, c_+=(z41/z51) sqrt(z52 z43/(z53 z42)), 1-delta_+=z41/z51, quotient sqrt(1-z54 z32/(z53 z42)) -> 1 as z32 -> 0. Derived by hand from (2.6), checked exactly and against the Weyl metric (check_static_example.py extended).
- B5, B6, B7: definition at corners with |det|>1, Corollary 5 (linearly independent, effective torus, kappa!=0), quotation of KWY corrected ("conjecture", not "expect"), heuristics of KL sec. 6 and FL sec. 4 mentioned.
- run_all.py: 50 processes, 0 failed, 183 s with 5 jobs. All old deterministic outputs reproduced literally. Backup of the previous text: work/solution_backup_1550.md.

## 2026-12-23 16:39 — Sixth review (rewritten passages) worked in; new structural identity found
- Independent check of the passages rewritten after review 5 (C.7 (i)-(iii), Tr Psi, Remark 8, Corollary 5, Section 0): no fatal error, no wrong formula. One must-fix: the uniqueness theorem for nondegenerate horizons has to be cited from Hollands-Yazadjiev arXiv:0812.3036 Section 5 (maximum principle, bounded Tr Psi, no equal masses needed), not from 0707.2775. Source opened, Theorem and proof read. All findings worked in (work/edit10.py, 15 edits): Corollary 5 slightly stronger ("commutes with d_t" is enough, short proof added), fall-off at infinity with constant L (checked numerically at s=1e3, 1e5), event horizon and spacelike hypersurface of the [PS] ring, Tr Psi written out.
- Multi-horizon exploration: PDE analogue of the 4D maximum principle (HKWX) does not transfer: the function nu+ln rho+(1/2)ln lambda^{-1}(zeta,zeta) has boundary values ln(c_j |zeta(v_j)|) on all axis rods, but Delta = -P' + positive twist terms, and P' has two neutral fields.
- Found and checked numerically (resid.py, gram.py, geo4.py, check_new.py): (1) hat s = -(1/2) sum_a w_a, one vector per horizon, Gram matrix G_ab=<w_a,w_b>/4 has the Komar masses mu_a^2 as row sums; (2) on the complement of check s: sum_i sigma_i z_i e_i^2 = sum_l sigma'_l z_l T_l^2 + <hat s,.>^2 (error <= 2.5e-7 on 1856 random one-horizon solutions, double precision); (3) for one horizon p c_- c_+ = Delta Delta', Delta' <= Delta <= 1: a second, much shorter proof of Theorem 1(c); max Delta'/Delta 0.954 in the samples; (4) two horizons with one finite axis rod v between them: c min(|v1|,|v2|) < 1 (proof by hand, to be written up and tested).

## 2026-12-23 17:00 — Appendix D: second, short proof of (c) and (c') written up
- solution.md, new Appendix D (one page plus degenerate case): p c_-c_+ = Delta*Delta' (exact), Delta' <= Delta (residue theorem for (k-z_h)F_0^{-1}(S,S) on W = {s^,s'}^perp), Delta^2 <= (1-delta_-)(1-delta_+). Needs only secs 2, 3 and B.1-B.3; no surface gravity, no radii, no corner relation at the poles of the horizon. Holds for nondegenerate and degenerate horizons (extra squares P^2+P'^2 at zeta). With Lemma B2: p R_-R_+ = 2mu^2 Delta'/Delta, so (a) <=> Delta'<=Delta and (b) <=> Delta<=1; equality case included.
- Sign question in Delta Delta' = p c_-c_+ settled: det T_LL = w v_-^(2), 2 t adj(T_LL) s = w v_-^(1) with the SAME w (|w|=c_-), because the m_1 component of Y_{h-1} is -v_-^(1)/(2k)+...
- code/check_second_proof.py (new, 100 digits): 434 checks on 23 solutions, 0 failures, worst 9.9e-79; control 64/92 fail as they should. Added to run_all.py (now 55 processes) and data/.
- "Idea of the proof", "How to read this document", sec. 10 adapted; backup work/solution_backup_1710.md, edits work/edit11.py.
- Two horizons, one axis rod (n=4): all formulas of the hand proof tested on 2134 random solutions (two4.py): median error 1.8e-13; (a1 P2^2+a2 P1^2)/Delta^2 <= 0.89. Proof still needs positivity of a 2x2 matrix G; not in solution.md.

## 2026-12-23 17:50 — Several horizons: trace inequality (hand proof, one assumption), window version not valid in general
- Setting: any number N of nondegenerate horizons, any rods. G_ab = <w_a,w_b>/4 (N x N, row sums mu_a^2). For x in X = {s^,s'}^perp the virial identity gives sum over finite axis rods lambda_j D_j(x) >= 0 with lambda_j >= l_j > 0. Taking the trace over X (metric positive on span(w_a), negative on the complement) and AM-GM: tr_X D_j <= 2 - 2 e^{-r/2}(sqrt(q) P2 + sqrt(p) P1)/s - r, P1 = c_j|v_j^(1)|, P2 = c_j|v_j^(2)|, sqrt p + sqrt q >= s. Hence NOT all finite axis rods can have c_j|v^(1)| >= 1 and c_j|v^(2)| >= 1. Assumption: G positive definite (automatic for N=1; true in all samples, min eigenvalue 0.073; not proved for N>=2).
- Numerical tests: trj.py (6564 solutions, 6 structures): tr_X D_j <= 2(1-min(P1,P2)) without exception; fine.py (1171 solutions): exact trace formula to 3e-14 (median), all estimates hold; r>0 not tested.
- Mixed structures (exotic rod next to rods +-m_1, +-m_2), es6.py searches: max of c min(|v1|,|v2|) over the exotic rod: balanced E4 0.797, H1 0.505, K1 0.713; not balanced K1 0.944, E4 0.858. No counterexample to 'no exotic rod in a regular solution', no proof.
- Window version (test fields grounded outside two axis rods j1<j2): window.py, 12 structures: rods outside give D_k<=0 (this I can prove), rods inside tr <= 2(1-min(D_{j1 i},D_{i j2})), D_jk=c_j c_k|det(v_j,v_k)|, in all samples; adversarial search wsearch.py (300 s each): max of the min 0.852 (P1), 0.763 (E5), 0.620 (M4). BUT the statement cannot hold for all solutions with conical singularities: scale separation multiplies D^win by D_{j1 j2}, which is unbounded (over-rotating ring: c_2 -> infinity), and a small Eguchi-Hanson bubble has D^win=1/2. So a proof would have to use balance of the outside rods. Stopped here.
- Short proof for rings (p=0) found: Delta'=0, the b-vectors span a hyperplane n_0^perp of W; comparing the two forms of (D.3) there gives M_{h-1} <= 1-delta_+ or M_{h+2} <= 1-delta_-, M_{h-1}=c_{h-2}c_+|det(v_{h-2},v_+)|, M_{h+2}=c_- c_{h+3}|det(v_-,v_{h+3})|. To be tested numerically, then App. D.5.

## 2026-12-23 18:09 — Short proof for rings tested; text restructured into main text + supplement (drafts); renormalised window inequality is false
- Short proof of the ring statement (p=0, >=2 finite axis rods) tested step by step at 100 digits: work/d5/check_short_ring_proof.py, 22 solutions, 274 checks, 0 failures, worst 6.9e-81; control 20 of 52 fail as they should. Index slip in the entry of 17:50 corrected: M_{h+2}=c_- c_{h+2}|det(v_-,v_{h+2})| (rod h+2, not h+3).
- Restructuring (drafts in work/new/, installed after the review of App. D is finished): solution.md = short main text (Theorem A: p c_-c_+ <= 1, < 1 with a finite axis rod; Theorem B: rings; Corollary: regular solutions have the rods of Myers-Perry or of the known ring; complete proofs, about 8 pages); supplement.md = former long text (radii/mass inequalities, sharper forms, all regular rings, App. A-C). Programs renamed: check_main_proof.py (extended check_second_proof.py: 446 checks, 0 failures, worst 9.9e-79, now with Lemma 5 for all pairs of axis rods; control 69 of 95 fail as they should), check_ring_proof.py.
- Every step of secs. 3-7 of the new main text re-derived by hand once more (signs of (17) for z*=z_h and z*=z_{h+1}, block determinant in Lemma 5, Cauchy-Binet in (22), principal angles in (23)): no error.
- Several horizons, window version with the window's own normalisation (win3.py): FALSE numerically (tr - 2(1-min Q) up to +2.62). The version with D_jk holds in all samples but cannot hold in general (see 17:50). This line is stopped; several horizons stay outside the claims.

## 2026-12-23 19:00 — Review of the short proof (Appendix D) finished; further tests of the hypotheses
- **Independent review of the short proof** (report: `/workspace/work/review7/report.md`; own code, 60–80 digits; 17 + 317 solutions, all formulas; random scans 13221 nondegenerate + 13420 degenerate; climbs towards equality with 60-digit control; cone angles measured on complete metrics): *correct with gaps, no fatal error*. Findings: (1) mu^2>0 is an essential input and was not named in App. D (in the new main text it is Fact 3); example with all signs correct, lambda_ij>0 along the whole axis, mu^2=-0.789, p c_-c_+=5.21; (2) positivity of both double poles (degenerate horizon) used without being stated; the reviewer gives a shorter derivation that replaces Suppl. Lemma 8 and (8.3); (3) equality discussion only for nondegenerate horizons; (4)-(6) wrong statements about what the appendix uses and about independence; (7)-(12) wording, notation (U index set / space); (13) scripts: acceptance by residue signs does not guarantee mu^2>0. All to be worked into the new version.
- Own tests since 18:09: new `run_all.py` with all 62 processes: 0 failed, 413 s with 4 jobs, deterministic outputs identical with the stored ones. `check_hypotheses.py` (new): algebraic solutions from random starting points: with correct signs and mu^2>0 11388 (Theorem A) and 9996 (Theorem B) solutions, 0 violations; with mu^2<=0 or wrong signs many violations; 100-digit example mu^2=-3.068, p c_-c_+=55.93. Formula (6) also holds for j=n (Y_n^T F_0 = -m_1^T), added.
- Several horizons (outside PC-8431, exploration only): sketch of a proof that the N x N matrix G of the Lorentzian construction is positive definite (`/workspace/work/multi/notes/G_positive.md`), which would show that not all finite axis rods can be exotic (weak). Conjecture (*): for axis rods j1<j2 and the axis rods i between them min_i min(D_{j1 i},D_{i j2}) < max(1,D_{j1 j2}), D_jk=c_j c_k|det(v_j,v_k)|; it would exclude all lenses with any number of horizons. Adversarial numerical search: largest ratio 0.9545 (3 rods between), 0.852, 0.812, 0.655, 0.498; for one horizon 7943 random solutions, largest ratio 0.678. No proof; not in the deliverables.

## 2026-12-23 19:17 — New version installed: short proof is the main text, long version is the supplement
- Findings of the review of the short proof worked in: main text: "What the proofs use" (end of sec. 6), Lemma 5 "rank at most one", sec. 7 rewritten: Fact 4 now contains only what comes from the behaviour at the horizon (product formula with K, mu^2>=0 with equality only for chi=0, limits N_-,N_+>0), and the new Lemma 7 proves from it mu^2>0 and the positive double poles (24) (derivation suggested by the reviewer, checked by hand and at 100 digits); P(d_t)!=0 now follows from (16). Space called L (blackboard) instead of U. Supplement: list of quoted facts, relation of the two proofs, (8.0), B.4, B.5, sec. 10.
- `check_main_proof.py`: tests of Lemma 7 and mu^2>0 added: 513 checks (108+135+135+135), 0 failures, worst 9.88e-79; control: 75 of 108 fail.
- `check_hypotheses.py`: second example (from the reviewer, recomputed with own code at 100 digits): rods m_2|(1,1)|H|m_1, lengths 0.29, 0.1256, chi=(-1.828,1.6182): all signs correct, lambda>0 along the axis, mu^2=-0.788934849, p c_-c_+=5.20835636; det(lambda)=-108 at (rho,z)=(0.6,0.44).
- `scan.py`, `scan_rings.py`: fixed number of parameter sets instead of a time limit, so the quoted numbers are reproducible; mu^2>0 (degenerate: also N_-,N_+>0) counted. Two runs give identical files. Totals: 16078 solutions (300 discarded) and 16018 ring solutions (182 discarded), 0 violations, mu^2>0 always. Maxima as before (0.9992, 0.9917, 0.9696; rings 0.9992).
- Complete run of the new `run_all.py` (4 processes): 64 processes, 463 s; all ok except the expected count of the control (was 69, now 75; pattern corrected). Outputs of all unchanged programs identical with the stored ones. Installed to `solution/` (old files in `/workspace/work/old_1917`), PDFs rebuilt (9 and 30 pages), README and status rewritten for the new structure.
- Next: end-to-end review of the new main text by a fresh reviewer.

## 2026-12-23 20:09 — End-to-end review of the main text finished; several horizons: new results of the exploration
- **Referee report on the new main text** (`/workspace/work/review8/report.md`, own code): *correct and, given the quoted facts, complete; no fatal error, no gap*. Every step of secs. 3-7 re-derived by hand; 5751 checks at 60-100 digits on 34 solutions; no violation of Theorems A, B on about 67000 solutions that satisfy the hypotheses (hill climbing, random algebraic branches, 3800 closed-form static solutions with 2-16 finite axis rods); six complete metrics reconstructed. 12 minor findings (list of what the proof uses, a wrong number in README, references, notation) worked in: `work/edit_ref8.py`; new version installed 20:09, PDFs rebuilt (9 and 30 pages).
- Several horizons (exploration, outside PC-8431):
  - The inequality (*) of 18:46 for *sub-windows* is FALSE. Pure linear algebra (random pseudo-orthogonal frames, `work/multi2/frames.py, adv.py, adv2.py`): the full window holds, sub-windows fail. Actual one-horizon solutions with large spins (`staradv.py`, rods m_2|H|v_2|v_3|m_1, window of the rods 2..4, total length 1): ratio 1.27 for |chi|<=300, 2.1 for |chi|<=3000. The earlier searches had limited the spins to about 30-70.
  - Rod patterns with normal rods (+-m_1, +-m_2, balanced) and exotic rods with free directions (`mpat.py`): two horizons, two finite axis rods, all 5 patterns: largest min(c|v^(1)|, c|v^(2)|) over the exotic rods 0.51-0.88 (<1; a regular solution needs >=1).
  - Hand argument for m_2|H|m_2|H|v|m_1 (ring + lens): test field orthogonal to the normal of the balanced rod gives c|v^(1)| < 1. Generalisation under study: test fields K = W minus the normals H_k of all normal rods; tr_K D_k <= 0 for these rods can be proved; for exotic rods the sign follows numerically in 11 patterns (`cut.py`), but not without the balance condition (pattern H2xH: 1.83 with c_2=2.67).

## 2026-12-23 20:45 — Several horizons (exploration): solver for actual solutions of pattern m_2|H|m_2|x|H|m_1 validated; climbs approach 1 from below
- `work/multi3/conv.py`: actual solutions converted to the frame coordinates of `real.py`; all 9 equations hold (residual < 1e-6 in 4 of 4 cases), the two products D_0i, D_in agree to 5 digits. So the parametrisation is right; the earlier failure of `real.py` from random starts was poor convergence.
- `climb.py` / `climbs.py` (path following inside the set of actual solutions with balanced rod 2, then maximisation of min(D_0i, D_in)): with residuals relative to the size of the forms some runs ended at 1.00076 with D_in=701; 40-digit Newton (`hp.py`) shows these run off to infinity (no solution). With entrywise relative residuals 12 of 12 climbs stay below 1; best 0.9934, in degenerate limits (horizon 1 and rod 2 small compared with rod x, or x and horizon 2 small). For cone factor c_2=0.3, 0.6: also <1; for c_2=1.2: 1.144 (>1).
- Reading: the pattern seems to be excluded for c_2<=1 with supremum 1, but a proof has to use the balance condition and the cross equations with s-hat (sign conditions alone are not enough).

## 2026-12-23 21:05 — Several horizons (exploration): the pattern m_2|H|m_2|x|H|m_1 with balanced rod seems excluded; structure of a possible proof; line stopped
- Convex dual (`work/multi3/sdp.py, forms.py, forms2.py`, cvxpy/Clarabel): for frames with c_2=1, D_0i>=1, D_in>=1 a multiplier matrix M exists that excludes any choice of lengths and boosts: 50 of 50 tested frames (out of 2000 collected frames for which the sign conditions alone fail, `collect.py`). The form M = k k^T + sym(p-hat r^T) (k = direction in W orthogonal to the normal of the balanced rod, p-hat = direction in the plane of the two horizon vectors orthogonal to s-hat, r free) is sufficient in all of them. Relaxed primal problem (`rel.py`): climbs also stay below 1 (best 0.992).
- Trade-off for c_2=1 (`trade.py`): at D_0i=0.7 values D_in up to 7.3, at D_in=0.95 values D_0i up to 7.5; at D_0i=0.95 D_in<=0.9931. So the statement "D_0i<1 or D_in<1" seems sharp with corner (1,1). For c_2>1 it is false (maximum of the minimum grows like c_2: 1.15 at 1.2, 1.82 at 2, 3.25 at 4).
- Status: numerical evidence only for this pattern; the proof would need case distinctions special to it. No general theorem for several horizons. Line stopped; deliverables keep "several horizons: not decided".

## 2026-12-23 21:23 — Several horizons (exploration): can extra rings balance a lens? no sign of it
- `work/multi4/gcl3.py`: climb inside the set of actual solutions for any rod pattern, all standard rods (+-m_1, +-m_2) kept balanced, objective min(c|v^(1)|, c|v^(2)|) of the exotic rod (a regular lens needs >= 1). Limited by double precision at large spins: for m_2|H|m_2|x|H|m_1 it reaches 0.83-0.88 where the frame coordinates (climbs.py) reach 0.993.
- Three horizons: m_2|H|m_2|x|H|m_1|H|m_1 best 0.812 (35 balanced starting solutions), m_2|H|m_2|H|m_2|x|H|m_1 best 0.807 (22). Not higher than with two horizons at the same accuracy: no sign that additional rings can balance an exotic rod. Patterns m_2|H|m_1|H|m_2|x|H|m_1 and m_2|H|x|H|m_1|H|m_2|m_1: no balanced solution found from 234 and 249 starting solutions.
- The maximum-principle method of arXiv:2608.23325 (4D) cannot be copied: in 5D the balanced black ring exists, so a function that is < its boundary value on every finite axis rod cannot exist.
- Nothing of this enters the deliverables.

## 2026-12-23 21:33 — Closed-form static test added; remark on helical rings; new version installed
- New program `check_static_many_rods.py` (suggested by the last referee): static diagonal solutions with 0-24 finite axis rods in closed form (products of rod potentials, Emparan-Reall hep-th/0110258), exact fractions, no F_0 and no solver; c_j^2 from the corner relation. 3900 solutions (seeds 1 and 2: 3900 each), c_n=1 exactly in all, -g_tt decreases towards the horizon in all, 0 violations of Theorems A, B, 1, 1', 2. Limits: static, so p<=1; it tests the many-rod part, not the spins.
- Complete `run_all.py` with the new program: 65 processes, 0 failed, 404 s with 5 processes (`work/rerun_2126`). Outputs identical with the stored ones except (a) the new file, (b) `check_main_proof_control.txt`, where the stored file had one additional blank line from the run in which the expected count of the control was still wrong (19:17).
- Text: Lemmas 3-7 and all displayed relations of the main text and of Suppl. secs. 3-8, App. B, C re-derived or re-read once more: no error. Two old symbol names in the table of Suppl. sec. 10 corrected (A_i, B_i instead of g_i, h_i).
- "Not covered" (one axial symmetry): new remark with source. Emparan-Harmark-Niarchos-Obers arXiv:0912.2352 (source opened, sec. 3.3): in the leading order of the blackfold approximation there are helical black rings with exactly one axial symmetry in every D>=5. So the classification cannot be expected to extend to one axial symmetry. No such construction for lens spaces known to us.
- PDFs rebuilt (9 and 30 pages), installed 21:35 (old files in `work/old_*`).

## 2026-12-23 22:15 — Remark on branching added; several horizons: a mass-weighted inequality, proved for one small case modulo G>0
- Correction to the entry of 21:33: the installation was done at 21:33, not 21:35.
- Supplement, after Corollary 5: new paragraph (a lens with one axial symmetry cannot branch off from a biaxisymmetric regular solution without change of the horizon topology, because by Corollary 1 there is no biaxisymmetric regular lens to start from). PDF rebuilt (30 pages), installed 22:17.
- Semantic Scholar: keyword search answered only two of the queries (nothing new), all others HTTP 429, also with long pauses. Not usable; the novelty search rests on arXiv and INSPIRE.
- Several horizons (exploration, `work/multi4/`, NOT in the deliverables). Notation: N horizon rods h_a, P_a = p_a c_-^a c_+^a, m_a = Komar mass parameters, sum m_a = mu^2, G = Gram matrix <w_a,w_b>/4.
  - Conjecture T3: sum_a |m_a| P_a <= mu^2. It would imply that a regular solution cannot consist of black lenses only. For N=1 it is Theorem A.
  - It follows from (C2) 2 sum m_a^2/b_a <= mu^2 and (C3) sum b_a P_a^2 <= 2 mu^2 (b_a = R_-^a R_+^a/(c_-^a c_+^a)); for N=1 these are the two steps Delta<=1, Delta'<=1. C3 follows from (C0) sum V_a^2 <= 1 (volumes in the Euclidean space orthogonal to all w_a and s-check).
  - Hand proof for two horizons and one finite axis rod (n=4), given G>0. General case open.
  - Numbers: T3 on 9575 random solutions (13 runs, 27-115 of them per run with a negative m_a): 0 violations, max 0.870; climbs: max 0.889. C1-C3 on 10075 + 8702 solutions (structures with 2-4 horizons): 0 violations; max C2 0.902, C3 0.828, C1 0.875.
  - Refuted: product of all P_a <= 1 (a tiny black hole at a corner with p c_-c_+ = 2.41 next to a black hole with 0.467 gives 1.126); sum p_a R_-R_+ <= 2 mu^2 (ratio up to 112); b_a >= 2 G_aa for each a separately.
- Next: numerical test of C0, search for a general proof of C0, C2 and of G>0. Time limit about 02:00 UTC, then final novelty search and final consistency check.

## 2026-12-23 23:09 — Several horizons (exploration): two of the three inequalities proved for two horizons modulo G>0; corrections to the entry of 22:15
- Corrections to the entry of 22:15: (a) the PDF with the branching remark was installed at 22:15, not 22:17. (b) C1-C3 were tested on 10075 solutions in total (12 runs); the 8702 solutions named there are part of these 10075, not additional ones.
- Everything below is exploration beyond PC-8431 (which asks for a connected horizon) and is NOT in the deliverables. Programs in `work/multi5/`. Notation as in the entry of 22:15; W = Euclidean space orthogonal to all w_a and s-check.
- Reformulation: |m_a| P_a = mu^2 V*_a V'_a with two volumes in the space orthogonal to s-check and s-hat; C2 is sum V*_a^2 <= 1, C3 is sum V'_a^2 <= 1, and C3 follows from C0: sum V_a^2 <= 1 (volumes in W).
- Hand proofs, two horizons, given G>0 (not yet proved in full):
  - C2 for any axis rods (test field in span(w_1,w_2) orthogonal to s-hat).
  - C0 if there are no finite axis rods outside the two horizons, any number of rods between them (interlacing of the eigenvalues of two matrices; V_1^2 and V_2^2 are bounded by the first and the last partial-fraction weight, the sum of all weights is 1). So T3 (sum |m_a| P_a <= mu^2) holds there.
  - With rods outside the horizons only V_1^2 <= 1 and V_2^2 <= 1 separately (sketch), that is T3 with constant sqrt(2).
- Numbers: relaxed linear-algebra problem with one outer rod (`outer1b.py`), about 2200 annealing runs, ratio of lengths 0.001-100: supremum of V_1^2+V_2^2 is 1.000000, never above; explicit extremal family with 1-V_1^2-V_2^2 = (1-xw)^2 (c-x^2)(c-w^2)/(c(c-1)(x-w)^2) >= 0 (sympy). Middle and outer rods together (`lmr.py`; (|L|,|M|,|R|) = (1,0,0), (0,1,0), (1,0,1), (1,1,0)): best 0.999979, 0.999997, 0.998605, 0.997493.
- Refuted: det(A_j+B_j) <= 1 (values up to 1+ratio of lengths, `outer1c.py`); C0 for three or more horizons (nested model: up to 1.25); sum V'^2 <= sum V*^2 (ratio up to 75).
- First model used for C0 assumed the flags of subspaces to be nested across a horizon. That is wrong; corrected in `rel2.py` and in the proofs named above.
- Next: general proof of C0 with outer rods and complete proof of G>0, until about 02:00 UTC; then final novelty search and final consistency check.

## 2026-12-23 23:57 — Several horizons (exploration): second volume inequality proved for one axis rod between the horizons and any outer rods (modulo G>0)
- Exploration beyond PC-8431, NOT in the deliverables. Notation as in the entry of 23:09. (|L|,|M|,|R|) = number of finite axis rods outside left, nodes between the horizons (M empty = exactly one axis rod between them), outside right.
- New hand proofs of C0 (V_1^2+V_2^2 <= 1), each given G>0:
  - (L,0,0) and (0,0,R): pencil relative to A = sum u^2, interlacing of its eigenvalues with the node positions. 14706 + 4835 sampled configurations: 0 violations.
  - (L,0,R), any L and R: two-variable determinant f(s,t) = det(Y0 - s A_u - t A_tau), Cauchy-Binet identity for f(0,0), interlacing in each variable, sum of two partial-fraction inequalities. Written down in `work/multi5/notes/C0_M0.md`. Test of every single step (`m0proof.py`): 27682 configurations ((1,0),(2,0),(0,2),(1,1)), 332k checks, 0 failures; largest V_1^2+V_2^2 0.9955. For (2,1) the sampler found no feasible configuration in 50 s.
  - Short proof that V_1 <= 1 and V_2 <= 1 separately for any (L,M,R) (Schur complement); gives T3 with constant sqrt(2).
- Still open: M not empty together with outer rods. There the interlacing fails (155 of 576 samples for (1,1,0)), and the natural sufficient conditions fail (`want.py`, `want3.py`, `star.py`). Annealing (`lmr.py`): suprema .999979 (1,0,0), .999997 (0,1,0), .998674 (1,0,1), .999503 (1,1,0): never above 1.
- Linear programs in squared minors (`lpcert.py`, `lpsig.py`): with the sign conditions from the inertia of all identities the maximum is exactly 1 for (1,0,0), (0,1,0), (0,2,0); for (1,1,0) exactly 1 in 11 of 20 parameter sets, 1.003-1.071 in the others (small G). One more inequality is missing there.
- G>0 (positive capacitance matrix; needed for all statements): energy identity for a test Maxwell field derived on paper: sum_a u_a zeta_a = integral of rho lambda_ij db^i db^j + (rho/tau)|dpsi - b^i dchi_i|^2; the identification with <w_a,w_b>/4 by the extended (6x6) axis metric is done on paper. Missing: existence and boundary behaviour of the test field, computer-algebra check.
- Next: G>0 (complete proof), then decision whether an addendum is written. Limit now about 03:00 UTC.

## 2026-12-24 00:38 — Several horizons (exploration): capacitance matrix G>0 derived with an explicit test field and checked; second volume inequality for one more class
- Exploration beyond PC-8431 (which asks for a connected horizon), NOT in the deliverables. Notation as in the entries of 23:09 and 23:57.
- G>0 for any number N of nondegenerate horizons (hand derivation; write-up of the boundary regularity still to be done). Explicit test field: a_u = - sum_i sigma_i x_i |y_i|^{-1} Phi_0(rho,z;z_i) s_i with x(u) = -(1/2) sum_a u_a w_a and Phi_0 the normalised solution of the Lax pair (A.3). It vanishes on the axis rods in the direction of the rod vector, equals u_b on horizon b in the direction xi_b, and the jump of its magnetic potential over horizon b is -2 G(u,eps_b). An energy identity (integrand = sum of squares) then gives 2 G(u,u) = integral >= 0, = 0 only for u=0.
- Program `work/multi6/tf2.py` (explicit metric and explicit field for any number of horizons, complex-step derivatives). Worst values of |boundary values - prediction| / |potential - prediction| / |energy integral : 2G(u,u) - 1|: structure A1 (3 solutions, 6 vectors u) 8.2e-10 / 1.6e-14 / 7.9e-11; A2 (8 solutions) 5.9e-9 / 2.3e-11 / 6.2e-8; B1 (8) 1.3e-8 / 1.2e-9 / 2.4e-5 (quadrature, nodes close together); E5 with three horizons (6) 6.8e-9 / 3.4e-12 / 2.7e-9. det g = -rho^2 and the vacuum equation hold to 1e-10...4e-6. For D1, D2 the sampler found no solution. Outputs `work/multi6/t*.txt`.
- Failed first version `testfield.py` (integration of the Lax pair + finite differences): unstable near the axis, abandoned.
- C0 (V_1^2+V_2^2<=1) proved by hand also for (|L|,|M|,|R|) = (L,1,0), any L, and mirror images; proof in `work/multi5/notes/C0_M0.md`.
- General M with outer rods on one side only: two-step bounds g_N, N a subset of the middle nodes (`case12.py`): V_1^2+V_2^2 <= 1 follows for all M if the form det_{ker u}Y Gram(u) is >= V_2^2 (N empty). In the other case the minimum over N of the bounds is <= 1 in every sample: (1,1) 24641, (2,1) 7218, (1,2) 7731+10123, (1,3) 2430 configurations, 0 failures, largest sum .9613; N = M alone is not enough (fails in 9+23 samples for |M|=2 and 1 sample for |M|=3). The rule for choosing N is not known: no proof for |M|>=2 yet.
- Did not help: linear programs with the additional positivity of mixed discriminants (`lpsig3.py`), the statement S(n_u) >= beta/(a b) det S (false in 4 of 582 samples).
- New sampler `samp2.py` (first an optimisation to a feasible point, then a random walk), because rejection sampling finds nothing in dimension >= 4.

## 2026-12-24 01:08 — Several horizons (exploration): second volume inequality proved for two horizons with any number of rods, outer finite rods on one side (node-removal argument)
- Exploration beyond PC-8431, NOT in the deliverables. Notation as in the entries of 23:09-00:38. Statement C0: V_1^2+V_2^2 <= 1.
- New short proof for (|L|,|M|,0), any L and M (and mirror images), given G>0. Idea: on each of the two hyperplanes W_+-: u_1 = +-T_1 of W the outer node 1 drops out of all identities, with the new Euclidean form 1-T_1^2; the determinants are the mean of the two restricted ones; the weights are |1-+C|, C=(u_1,T_1), |C|<=1, so their mean is 1. Before the removal two monotone deformations (raise the weights a_i; the objective does not decrease because of the inertia of the first identity) give u-frame = e-frame and the needed rank. Basis of the induction: no outer nodes (residue theorem). It replaces the earlier case distinctions.
- Check of every step on random configurations (`work/multi5/noderem.py`): (1,1) 5268, (1,2) 1919, (2,0) 2912, (2,1) 970 configurations, 717299 single checks, 0 failures; largest V_1^2+V_2^2 .9881.
- Did not work before: sum rule for F_eff with all middle nodes (`feff.py`, sign conditions fail in 5% ... 36% of the samples); with an upper segment of the middle nodes all terms have the right sign in all but 8 of about 51500 samples (`upper.py`), no proof from this.
- Outer rods on both sides: the same removal needs the joint Gram condition sum_L T^2 + sum_R e^2 <= 1, which does not hold. The scalar inequality without it is false (`twoside.py`: 1.249; 1.076 with the factor sqrt(det Gram)). The version with the right nodes as spectators is false too (`spect.py`: 217 of 14446 for (0,1,1)); V_1^2+V_2^2 <= det Y/(Pi alpha Pi z) has 0 violations in 53397 samples.

## 2026-12-24 01:25 — Several horizons (exploration): two-sided case not reached; decision to write a separate addendum on two horizons
- Outer finite axis rods on both sides together with >= 2 axis rods between the horizons: C0 (V_1^2+V_2^2<=1) not proved. Tried: enlarged family of subspaces with an optimal signed measure (`lpmeas.py`, linear program: 1.20 instead of 1.25, needs <=1); joint Gram condition on actual solutions (`work/multi6/jgram.py`: violated in 232 of 711, 247 of 1527, 192 of 688, 338 of 1477, 272 of 1447 solutions, largest eigenvalue 1.36, so no hidden identity); spectator inequalities with Y0 (`spect0.py`: each one-sided version fails in some of 3342 samples of (1,1,1), never both). Numerically C0 holds (annealing `ann.py`: best .940 for (1,1,1), .891 for (1,2,1), .986 for (1,0,1)).
- What is complete on paper for two nondegenerate horizons: (0) G>0; (i) all rod structures: sum |m_a| P_a <= sqrt(2) mu^2; (ii) sum |m_a| P_a <= mu^2 if the finite axis rods outside the horizons are on one side only, or if there is exactly one axis rod between the horizons.
- Decision: write this as a separate addendum (own file, marked as going beyond PC-8431, which asks for a connected horizon), with all proofs, a check program and an independent review. If the review finds a gap that cannot be closed, it stays in the log only. The main claims do not change.

## 2026-12-24 02:13 — Addendum on two horizons: text complete, checks extended
- Text `work/new/addendum_two_horizons.md` (Theorem D for two horizons, goes beyond PC-8431) is written except for its last section; proof of the case "exactly one axis rod between the horizons" simplified with a lemma on interlacing numbers.
- New programs in `work/new/code`: `multi_axis.py` (axis data for any number of horizons), `check_addendum.py` (all numbered statements), `check_testfield.py` (metric and test field of Proposition D4).
- First runs of `check_addendum.py`, 0 failures: random solutions with two horizons (seed 1, 20 each): patterns 0,1,3,4,6,8: 2280, 1920, 3339, 2900, 2400, 1760 checks; random walks on data that do not come from solutions: `walk11` (1,1),(1,0),(2,1): 25756, 15748, 22964 checks; `walk13` (0,2),(1,1),(2,1): 12156, 55644, 90164 checks, largest Phi .99952; three horizons: 1140 checks; computer algebra 11 of 11.
- `check_testfield.py`: the first version evaluated the node estimates at r=1e-5 and theta=1e-4, where w_1 is below the round-off error (case 0: spurious failure, case 1: singular matrix). Radii changed to 1e-2, 1e-3, 1e-4 and .05<theta<pi-.05; one rod vector of case 3 corrected (a determinant vanished on the continuation path). Now cases 0-5 (up to three horizons): 11 of 11 tests ok in each; energy integral (D.21) agrees with 2G(u,u) to 1e-11.
- Own re-derivation of D.3-D.9 line by line: no error found. Two independent readings (D.1-D.2 and D.3-D.9) started.

## 2026-12-24 02:59 — Addendum: first independent reading (D.0-D.2) done, corrections made; two-sided class still open
- Independent reading of D.0 (logic), D.1, D.2 (report `work/review_D1/report.md`): no fatal error; all of (D.1)-(D.21) re-derived by hand and tested with separate code (60 digits, up to three horizons). One small gap: mu^2>0 (positive total mass) was asserted for several horizons, but Fact 3 of the main text is proved for one. Closed: Proposition D4 with u=(1,...,1) gives mu^2 = sum G_ab > 0; no circle, because D.2 does not use it. Also rewritten: definition of the test field for complex k and the limit k->z_i, the right half of the estimate at infinity, the second case of a horizon rod meeting an axis rod, some wording.
- `check_addendum.py`: new patterns 9-13 (finite rods on the right only; three patterns with finite rods on both outer sides and >=2 rods between the horizons), new mode `anneal` (search for large values on solutions with real rod vectors, all statements checked on the way). For rods of relative length 1e-3 the identities hold only to 1e-5...1e-4 in double precision; new program `check_addendum_mp.py` recomputes the worst solutions with 110 digits: identities to 1e-20, so these were rounding errors. (Its first version used 60 digits and lost 50 of them in the residues of f_j; error 1e-8 in Lemma D3, understood and corrected.)
- Largest values found by the search for the open class (rods on both outer sides, >=2 between): V_1^2+V_2^2 .956, .923, .844 (three seeds), (|M_1|P_1+|M_2|P_2)/M .960, .970 (two seeds): never above 1.
- Attempts to prove the open class (`work/open/`), all without success: (1) simultaneous removal of all outer nodes with natural pairs e_i=+-t_i and the triangle inequality: bound up to 1.10 even for one axis rod between the horizons (`annw.py`); (2) enlarged families of subspaces p=Oq, O expanding for two diagonal metrics, with the optimal signed measure (`lpdiag.py`, `lpfull.py`): 1.15 and 1.12, needs 1; (3) weaker norm condition for the second side: false (1.28, `hstar2.py`); (4) Lorentzian version in the space H: false without further structure (`hbase.py`: 11.3); (5) symmetric bilinear form: not symmetric (`sym.py`); (6) middle nodes first: mean weight up to 1.04 (`kfirst.py`). New observation without proof: V_1^2+V_2^2 <= det Y_0/(prod(1+alpha) prod(1+gamma)) with Y_0 the right side of (D.24) without D; 0 violations in about 15800 sampled data of 7 classes (`cstar.py`), values up to .9999.

## 2026-12-24 03:11 — Addendum: second independent review finished; reflection step proved; flagged solutions recomputed with 110 digits
- Second reviewer (fresh reader, own code, sections D.3-D.9 and D.0; report in work/review_D2/report.md): no error found; every step checked by hand; 279 own two-horizon solutions, all numbered statements hold (identities to 8e-12); searches for counterexamples to Lemma D13, Prop. D9, D11, D12: none (suprema approach 1); negative controls (one hypothesis dropped) are violated, so the searches do find violations. Hill climbing on true axis data: largest (|M_1|P_1+|M_2|P_2)/M 0.99996 (no finite rods), 0.951/0.945/0.976 in the open class (rods 111, 211, 112).
- Findings: (A1) reflection symmetry used in D8, D9, D11, D12 was asserted, not proved. Repaired: isometry iota x=(<x,T^(l)>)_l of s-check^perp onto the corresponding space of the mirrored solution, w_a -> w_a^refl, (D.28a); derived by hand from (3), (D.2), (D.3) and tested numerically (new function reflection() in check_addendum.py, mirrored solution built from its own data; a wrong map is detected). (A2) numbering of alpha_i after Step 1 of Lemma D13, (A3) corank>=2 and theta_i=0 branches: sentences added. (A4) "nondegenerate" added to the statements about double Myers-Perry. (A5) D.10 still to be written.
- run_all.py (filter addendum): 34 processes, 1 failed: search `anneal 0 1 1500 1` missed the tolerance 1e-3 for Lemma D3 at 27 near-degenerate solutions (rod lengths 0.005, 0.994, 0.0007; relative error up to 3e-2 in double precision). Recomputed all 27 with 110 digits: identities hold to 1e-17, all inequalities hold. So it was rounding. The tolerance was NOT raised; instead check_addendum_mp.py now runs the search and recomputes every solution that misses a tolerance.

## 2026-12-24 03:17 — Addendum programs final; full run started
- A6 of the second review (index 1 used in two senses after reflection): sentence added in D.3.
- `solutions 10` (now with mirrored solutions) missed |p_pm|<=1-+c in the step-by-step run of Lemma D13 by 5e-6. Cause: s=1.6e6 in Step 4 (cancellation). Recomputed with 60 digits: equality to 50 digits (lambda=1, m=0 is an equality case). Program now does this step with 50 digits if s>1e4; tolerance unchanged.
- multi_axis.py: contour sums compiled (numba), results unchanged, search time halved.
- New separately counted test (D.40): V_1^2+V_2^2 <= det Y_0/(prod(1+alpha) prod(1+gamma)), Y_0 = right side of (D.24) without D. NOT proved; it would imply (ii) without (A),(B). 0 violations.
- Started full run: run_all.py /workspace/work/rerun_final 5 (102 processes).

## 2026-12-24 03:29 — Theorem D against exact solutions: black Saturn and double Myers-Perry
Aim: test the two-horizon theorem (addendum, beyond PC-8431) against exact solutions of the literature with programs that share nothing with my solver.
- Literature search of today (arXiv API, Semantic Scholar/INSPIRE citation lists; outputs in work/search/run_1224/): nothing newer than 2612.22142 and 2612.14969 for the black lens problem. For several horizons found and opened: 2602.16243 (balanced multi-centred extremal S^3 horizons, infinity S^3/Z_N, not asymptotically flat), 2611.20701 (doubly spinning black Saturns), 2612.11449 (Myers-Perry binaries), 0907.1193 (two bodies with a reflection symmetry). No nonexistence theorem for several horizons in 5D vacuum without such a symmetry found.
- code/check_saturn.py: closed formulas of [EF, hep-th/0701035]. 4*10^6 random parameter sets: |M_BH| c_- < M always. 40 solutions in all four sectors: multi_axis.py gives the same Omega_a, M_a, P_a to 6e-8. 4520 checks of 88 statements of the addendum, 0 failures. (First version used c_- = 1/r instead of c_- = r; corrected. The Smarr test used an absolute tolerance at extreme parameters; now relative to the largest term.)
- Double Myers-Perry solution of [HRZC, 0805.1206], work/add/hrzc_test.py: on the range 0 < bt*ct < 2 a51 a42 a43 of their axis condition |M_1|P_1+|M_2|P_2 < M in 10^6 of 10^6 random sets (largest .999999998). On the other formal range bt*ct < -2 a51(a41^2-a42 a43) the sum is >= M in ALL 10^6 sets. This would contradict Theorem D if these metrics were regular. Examined:
  (1) H_x does not change its sign in 300 of 300 examples (hrzc_metric.py), so this gives no decision.
  (2) hrzc_solver.py: same rods and spins put into my solver: first range: Omega_a, m_a, P_a agree with the closed formulas to all digits (12 of 12); second range: the solver finds another solution (12 of 12), so by uniqueness at most one of the two is regular.
  (3) hrzc_ctc.py (60 digits, explicit metric, det g correct to 1e-54): first range: g_phiphi/rho^2 > 0 at all 6000 points; second range: g_phiphi < 0 at 12-35 of 500 random points in each of the 12 examples, i.e. closed timelike curves off the axis.
  Decision: the metrics of the second range violate the hypotheses (Gram matrix of the axial Killing fields not positive off the axis). No contradiction. To be turned into a check program.
- Full verification run (102 processes, 5 at a time, 598 s): 0 failed; outputs in work/rerun_final.

## 2026-12-24 03:58 — Addendum on two horizons installed
- code/check_double_mp.py (new): exact double Myers-Perry solution of [HRZC]. 10^6 random sets on each range of their axis condition; H_x = (sqrt M_0+bc sqrt M_4)^2+(b sqrt M_1+c sqrt M_2)^2 (sympy), so H_x > 0 on the first range (bc > 0), while on the second range it vanishes at a point off the axis (found in 60 of 60 examples; g_tt unbounded, g_phiphi < 0 next to it). On the second range all relations of D.1 hold with the correct signs of all residues and the first statement that fails is G > 0 (Prop. D4), 8 of 8 examples: regularity off the axis is needed exactly where the proof uses it. First range: 40 solutions, multi_axis.py agrees to 1e-9, 73 statements without failure.
- Two defects of the check programs found and corrected: (1) the walks for Lemma D13 with two outer rods and for D11 with (2,1) rejected starting data by rounding (hypothesis (b) holds there with equality), so walk13 2 1 had tested 0 data; tolerance 1e-12, now 800 data, largest Phi .968921, 0 failures. (2) With 40 instead of 20 random solutions per rod structure one solution missed (D.25) by 1.1e-6 (an exact equality case, identities of this solution accurate to 7e-7). Recomputed with 110 digits: holds. check_addendum_mp.py has a new mode "solutions" that does this recomputation for every missed tolerance; (D.25) added to the 110-digit checks.
- Complete rerun of the addendum programs: 33 processes, 0 failed (work/rerun_add4); D.10 of the addendum is filled by script from these files.
- Literature: complete INSPIRE citation lists of [EF] (342), 0911.4654, 0906.5565, [NH], [BGS], [TSS], [HRZC] and of the key papers of the main result (2012.00381, 2008.12761, 1711.05229, 1807.03452, 1810.13210, 2612.22142, 2612.14969). New and opened: 2611.03766 (Huang, nonexistence of multiple black holes, analytic, four dimensions only) and 2611.16853 (smooth uniqueness, four dimensions). 2608.23325 (any number of black holes, four dimensions) is now cited in the addendum too. Nothing for the black lens beyond what is cited; no nonexistence theorem for two rotating horizons in five dimensions without a reflection symmetry.
- Installed with work/install2.sh: solution/addendum_two_horizons.md/.pdf (13 p.), 6 new programs + multi_axis.py, new data files; short pointers in solution.md sec. 2 and 9, supplement.md sec. 1, Remark 7, sec. 11, README, status. Statement and proof of the main result unchanged. Old version in work/old_1224_*.

## 2026-12-24 04:11 — Verification run from the installed directory; first look at the open rod structures
- run_all.py started from /workspace/solution/code (03:58:40, 5 processes): 104 processes, 0 failed, 600 s. All 37 output files are bit-identical to solution/data (work/rerun_installed, table in work/add/run_installed.txt).
- Open class of Theorem D(ii) (l>=1, m>=2, r>=1): work/open/relax.py maximises V_1^2+V_2^2 over ALL abstract data satisfying only (D.23), (D.24) with D>=0, (D.25), (D.27). |L|=|K|=|R|=1: 36 runs, largest values .99701, .99781, .99957, never > 1. (D.40) on the same set (relax2.py, 8 runs): largest quotient .99997. So (ii) should follow from these relations alone.
- If one of the two inequalities (D.25) is dropped, both V_1^2+V_2^2 <= 1 (values up to 4.19) and (D.40) (quotient up to 1.47; for L empty 3.13) fail. So both are needed.
- First idea for a proof (all 2^N subspaces u_i=+-t_i, r_l=+-e_l, metric 1-sum_L t^2-sum_R e^2, weights W_sigma, W_sigma^2=(-1)^N det[[1-FF^T, s-FG^T],[s-GF^T,1-GG^T]]) would need sum W_sigma <= 2^N; with (D.24), (D.25) alone this is false (N=2: maximum 5 > 4, t=e). The counterexample violates (D.23). Next: the same test with (D.23).

## 2026-12-24 05:04 — Open rod structures of Theorem D(ii): further attempts, no proof
All in work/open/ (scratch, not deliverables). Notation of D.3; w.l.o.g. tests with g=g'=0 and |L|=|K|=|R|=1 unless said otherwise.
- Subspaces V_sigma={g_i=sigma_i f_i} (2^N of them, metric 1-sum f^2): (V_1^2+V_2^2)^(1/2) <= 2^-N sum W_sigma is correct, but sum W_sigma <= 2^N is FALSE: 5/4*2^N with (D.24),(D.25) only, and still up to 1.0003*2^N when all relations (D.23)-(D.27) hold (wtau*.py, wsum2.py). More general families of planes (semidefinite optimisation of the measure, sdp.py) do not repair it.
- K empty, g=g'=0: trivial by Cauchy-Binet. "S <= max over Lambda of W_(R_Lambda)" is false (.68 against .47). The quotient argument of kbound.py needs that all node vectors vanish on the kernel of R_Lambda; not true at maximisers. Discarded.
- Interlacing sums s_A, s_B (inter.py, inter2.py): s_A<=1 or s_B<=1 would each give (ii). For L or R empty one of them holds in all tests; for (1,1,1), (1,2,1) max min(s_A,s_B) = .9999968, .9999995 (13 runs), never > 1, but each alone reaches 1.0004. No proof.
- Easy case, provable from Lemma D13: if Gram(u_L,e_R)<=1 or Gram(t_L,r_R)<=1 then V_1^2+V_2^2<=1 (g=g'=0). Explicit form for (1,1,1) (expl.py, expl2.py, 44 runs): largest .99983; dropping |f_1|<=1, M_1>=0 or M_2>=0 makes the quotient unbounded. The condition is not a condition on the rod structure, so this gives no better theorem.
- Interpolation over all nodes (allnodes.py): V_1^2+V_2^2 = det(A+B+Q+Q') - sum_i rho_i/(z_i(1-z_i)), identity to 1e-15; the L and R terms are <= 0 in 15000 sampled data, the K terms not always (up to +.018).
Decision: one last attempt until about 06:00, then only presentation checks.

## 2026-12-24 05:24 — Open rod structures of Theorem D(ii): last attempt, stopped
Three more ideas, none gives a proof (work/open/):
- Complementary frame (compl.py): relative to Y_0 the vectors form a Parseval frame; its Naimark complement has dimension |K|+1 only, and (D.40) would follow from an interlacing of eigenvalues there. The necessary condition for this is violated already with one outer rod (min(delta-beta) = -.0365 for (0,1,1), min(kappa-(1-beta)) = -.078 for (1,1,0), -.103 for (1,2,1)). Discarded.
- Averaging: if an outer left node is removed as in Lemma D13, the inequality (b') sum_R e^2 <= q is lost on one of the two hyperplanes, but it holds on average: w_+ eta_+ + w_- eta_- <= |e|^2 <= 1 with w_+- = (1-+c)/2 (if |u_1| <= 1). So a bound S*(eta) of V_1^2+V_2^2 for one outer rod with |e|^2 = eta that is linear in eta would be enough. sstar.py: S*(eta) = (1+gamma eta) min(eta, 1/(1+gamma)) for eta <= 1 to 4-5 digits, and (1+gamma eta)/(1+gamma) for many eta > 1, but not for all: gamma=.25, beta=.5, eta=1.2 gives 1.0527 > 1.0400; eta=2 gives 1.303 > 1.2. So this does not close the proof.
- At all maximisers of V_1^2+V_2^2 for (1,1,1) (60 runs, wsum2.py obj 1, largest .999923) at least one outer node is decoupled (u_1=+-t_1 or r_1=+-e_1, two of the four weights W vanish). The mean weight exceeds 1 (up to 1.0037) only where V_1^2+V_2^2 <= .951. So the value 1 seems to be approached only in cases that are proved.
Decision: stop. (ii) for l>=1, m>=2, r>=1 stays "supported by numerics only". Next: a small check program for this evidence, one sentence in D.10, then proof-reading.

## 2026-12-24 05:44 — Addendum: check program for the unproved inequality; new version installed; full run
- code/check_relaxed.py (new): maximises V_1^2+V_2^2 and the quotient of (D.40) over all data with |L|=|K|=|R|=1 that satisfy the relations of D.3 (not only solutions). Largest values .998271 (12 runs) and .999949 (6 runs); without one of the two inequalities (D.25): 1.7817, 1.6685. First version flagged one maximiser (residual of (D.23) 1.2e-10): recomputed with 50 digits (work/open/diag_relaxed.py): residual 4e-45, same value; cause = ill-conditioned parameter matrix (condition number 1.3e3). Corrected by a second orthonormalisation step, tolerance not changed.
- D.10 of the addendum: this evidence and one sentence on where the proof of D.8 stops. Running time of run_all.py in solution.md and supplement.md corrected (13 minutes, not 8: the old number was from before the addendum).
- Main text read again from start to end, every step of sections 3-7 re-derived by hand: no error.
- Layout: in the supplement two program names crossed table lines (pages 8, 9); column widths changed. work/new/tabletest.py now tests all PDFs for this: 0 crossings.
- Installed (old version in work/old_1224_0531). run_all.py from the installed directory: 108 processes, 0 failed, 707 s with 5 processes; all output files compared with solution/data (result below).
- Another idea for the open rod structures: V_1^* and V_2^* both contain t_L and e_R, so the proof of Prop. D8 gives V_1^*2+V_2^*2 < Gamma := Gram(t_L,e_R), and it would be enough to show Gamma (V_1^2+V_2^2) <= 1. The averaging argument then needs sqrt(Gamma)*(mean weight) <= 1: true in 28 runs with free node positions, but false for moderate alpha, gamma (up to +8.6e-3, work/open/gam5.py). No proof.
- Comparison: 38 files, 0 differ.

## 2026-12-24 05:58 — Small checks after the installation; one more look at the maximisers
- README: one sentence added on the helper modules (axis_solver.py, multi_axis.py, ps_ring.py, degenerate_cones.py, build_pdf.py); installed 05:48.
- Clean copy (work/clean_1224): check_main_proof (5 processes) 0 failed, outputs identical to solution/data; no absolute paths in the installed programs. All links and program names in README and in the three documents exist. PDFs: 0 table crossings (work/new/tabletest.py).
- Side question (open rod structures of Theorem D(ii)), work/open/sat.py: at the maximisers of V_1^2+V_2^2 over the relaxed set the matrix D of (D.24) tends to 0, det Y/prod(1+a) tends to 1 and the restriction of T=Y-sum(1+a)g^2 to the complement of ker g tends to 0. So the supremum 1 is approached only at D=0. (Y=q+sum a f^2.)

## 2026-12-24 07:21 — Open rod structures of Theorem D(ii): reformulation with weights; proof for |K|=1 if the vectors g, g' vanish (scratch)
All in work/open/ (scratch; the installed deliverables were not changed). Notation of D.3 with g=g'=0 in (D.27): outer nodes i in L: g_i=u_i, f_i=t_i, a_i=alpha_i; i in R: g_i=r_i, f_i=e_i, a_i=gamma_i; Y=|x|^2+sum_L alpha t^2+sum_R gamma e^2.
- Reformulation: for ARBITRARY weights b_i in (0,1) and M(b)=sum b_i(1+a_i)g_i^2+Z (Z=r_0^2+sum_K beta t^2) the eigenvalues eps of M(b) relative to Y give V_1^2 prod(1+a)/det Y=prod eps/(prod b prod beta), V_2^2 prod(1+a)/det Y=prod(1-eps)/(prod(1-b) prod(1-beta)). If the eps interlace with {b_i} u {beta_j} for ONE choice of b, Lemma D10 gives (D.40).
- Numbers (both.py, viol*.py, bl*.py): such b in [0,1]^N found for all samples: (|L|,|K|,|R|)=(0,1,1),(1,1,0),(1,2,0): 600 points each; (1,3,0): 400; (1,1,1): 120; (1,2,1): 80. Adversarial search: never below -1e-8.
- Tried without success: averaging over u_1=+-t_1 (mean <= 1 in 18 runs, largest .9998, no proof); the bound (1+a eta)/(1+a) after the removal of one node fails (ratios 1.006, 1.33), but in ~300 runs not for both orders of removal.
- PROOF for |K|=1 (two axis rods between the horizons), any L, R, if g=g'=0: (S1) n_+(M(b)-kY) <= 1+#{b_i>k} for beta<=k<1 with b_L=(beta+alpha)/(1+alpha), b_R=1 [from the first equation (D.23) and (D.25) for L], its mirror (S2), then removal of the nodes one after the other until n_-(M-beta Y)=1 (S3), then Lemma D10. spade.py, |L|=|R|=1: 1600 points, violations S1 0, S2 0, S3 0. (First version of the program had the term D on the wrong side in the mirrored case: 3 false violations, corrected.) No start data found for |L|+|R|>=3.
- Obstacle: for solutions g, g' are in general not 0; then b_L=(beta+alpha)/(1+alpha) is not an admissible weight (V_2 gets a factor < 1). So this does not yet give a theorem about solutions. One more attempt until about 07:50.

## 2026-12-24 07:59 — PROOF for the rod structure (1,2,1): the first open case of Theorem D(ii)
- New idea: (D.40) for |K|=1 becomes a statement on vectors in the plane (orthogonal complement of the frame given by Y_0): sum of c c^T = 1, V_1^2 and V_2^2 are squared areas. Notes: work/open/NOTES_planar.md.
- Proof found for |L|=|K|=|R|=1 and arbitrary g, g' (the obstacle g != 0 of the last entry is removed): Lemma D15 with three cases, two exact identities (D.49), (D.50), then a convex combination of the two sides. Identities checked with sympy (work/open/idcheck.py).
- code/check_two_between.py (new): identities; 60 solutions (1,2,1); 1.66 million random data that satisfy only the conclusions of Step 2, every branch of the proof visited more than 100000 times: 0 failures. Sup of the sum in planar2.py: 1.0000000, never larger, also for (|L|,|R|)=(2,0),(2,1).
- For |L|>=2 the case (c) of the lemma is still without proof, so the new class is only (C): one finite rod on each outer side, two axis rods between the horizons.
- Plan: section D.11 in the addendum, small changes in README, status; installation only if all checks pass before 08:45, otherwise the installed version stays.

## 2026-12-24 08:07 — Section D.11 written; review started
* The proof for the rod structure (1,2,1) is now Section D.11 of the master text of the addendum (work/new); Theorem D(ii) has the new condition (C). The installed version in solution/ is still the one without it.
* run_all.py with the filter check_addendum: 41 processes, 0 failed, 245 s. (D.40) held for all 560 random solutions and for all 10088 solutions visited by the searches; largest quotient 1.0 (reached when there are no nodes outside the horizon rods), 0.9990 for (1,2,1).
* check_two_between.py has a new part 4 for g=0 (Step 2 and case (c) of the proof have an own argument there): 873684 sets, largest sum 0.99987873, 0 failed. Parts 2-4 together: 2531886 sets.
* I went through the proof a second time, line by line, against the definitions in D.3 and D.7: no gap found; clashes of letters (nu as index, n, h) repaired. A separate adversarial review without access to my programs is running (until about 08:27 UTC).
* Plan: install only if the review finds no gap and all checks pass before about 08:45 UTC. Otherwise the installed version stays as it is.

## 2026-12-24 08:24 — Section D.11 reviewed and installed
* Full suite with the final programs: python3 new/code/run_all.py /workspace/work/data_d11_full 5 -> 113 processes, 0 failed, 586 s. All outputs outside the addendum are bit-identical to those installed before; check_addendum_solutions.txt and check_addendum_search.txt have a few more checks per solution (line 152 of check_addendum.py now also tests V1^2+V2^2<=1 for (1,2,1)); check_addendum_between.txt is new. (Five short programs of the suite start their own pools of 3-6 workers, so for about 20 s more than six processes were running.)
* Separate adversarial review of D.11 with own code (files in work/review_d11): verdict "proof correct and complete"; 4.6 million accepted random data sets and hill climbing, largest value of the sum 1-5e-6, exactly 1 in a degenerate example; 1296 data sets of forms on R^4 that satisfy only the relations of D.3 confirm (D.43), (D.44a), (D.44b) and their mirror images. Without one of the four relations the sum reaches 169 to 6200, so the test does detect false statements.
* 11 findings, all about wording; worked in: hypotheses inside Lemma D15, mirrored relations written out, limit for g=0, reason for Y_0>0, clashes of letters (H, d, phi, M, Lambda'), how to check (D.49), (D.50) by hand, remark that the bound is sharp for the vectors.
* Installed: addendum (16 pages) with condition (C) in Theorem D(ii), README, 36 programs, 39 data files, status.json. Main text and supplement are unchanged (byte-identical, PDFs too). Previous version: see the newest directory work/old_1224_08*.
* Still open there: |K|=1 with more outer rods (only case (c) of Lemma D15 for |L|>=2 is missing), |K|>=2 with finite rods on both outer sides, a lens together with a ring, degenerate horizons, N>=3.

## 2026-12-24 08:39 — Clean rerun ok; general proof for |K|=1 found (draft, not installed yet)
* Addendum checks from a clean copy of the installed directory (work/clean_0825): 42 processes, 0 failed, 238 s, all six outputs identical to the installed ones.
* While that ran: a shorter proof of (D.40) for two axis rods between the horizons and ANY number of finite rods on the outer sides. Idea: with N(k)=1-uu^T/k-vv^T/(be+(1-be)k)+sum (1-kappa'_i)/(kappa'_i-k) c_i c_i^T and rho(k)=prod (k-kappa'_i)/(k-kappa_i), all residues of rho N and rho det N in [0,1) are <=0. The sum of the residues of rho det N/(k-1) is 1, which gives nu det Z'+|v|^2+(phi/tau)(u^v)^2<=1, i.e. Psi<=(1-|v|^2)/(1-be). This replaces the cases (b), (c) of the old proof; Step 4 is unchanged. So condition (B) of Theorem D(ii) becomes "at most two axis rods between the horizons", and (C) is not needed any more.
* Checks: work/open/general.py and general2.py (scratch), then check_two_between.py rewritten: 175 solutions with the rods (0,2,1),(1,2,1),(2,2,1),(1,2,2),(2,2,2),(3,2,1),(1,2,3), 2531886 random data sets for |L|=|R|=1, 18296 one-sided ones for |L|=1,2,3: 0 failed. A first version reported 88 and 2360 failures and a division by zero in parts 2-4: rounding in my test (tiny number times huge determinant when kappa'~kappa); with the exact formula without cancellation 0 failures.
* Text: work/open/d11_general.md, inserted in work/new/addendum_two_horizons.md (16 pages). A quick separate review is running. Rule: install only if it reports no gap before about 08:50 UTC; otherwise the installed version (reviewed proof for the rods (1,2,1)) stays.

## 2026-12-24 08:45 — General version of D.11 reviewed and installed (final state)
* Separate short review of the general proof (own code, files in work/review_d11b): "proof correct and complete"; wording findings worked in (names b_j instead of h_j, why the poles of rho are simple, Q written out, letters, example for sharpness). My own extra test with coinciding kappa's (work/open/degenerate.py): 24180 sets, no violation.
* Installed at 08:43 UTC: addendum (16 pages) with Theorem D(ii) for (A) no finite axis rod on one outer side or (B) at most two axis rods between the horizons; README, status.json, 36 programs, 39 data files. Previous versions: work/old_1224_0824 (before D.11), work/old_1224_0843 (D.11 for the rods (1,2,1) only).
* Verification: installed files equal the masters; check_two_between.py from a clean copy (work/clean_0845): 6 processes, 0 failed, output identical to the installed file. The other 108 processes ran at 08:08-08:18 with the same programs: 0 failed. So all 114 processes of run_all.py have passed today with the installed programs (not in one single run, because check_two_between.py was rewritten afterwards).
* Main text and supplement (the result on PC-8431) were not changed in this step: byte-identical.
* Open: PC-8431 for solutions with only one axial Killing field. In the addendum: >= 3 axis rods between the horizons together with finite rods on both outer sides (numerically true), a lens together with a ring, degenerate horizons, N >= 3.

## 2026-12-24 08:53 — Last adversarial test of the newest claim; new attempt on the case with one axial symmetry
- WEAKEST STEP TESTED: Theorem D(ii), class (B) with several finite rods on both outer sides (D.11 in its general form, added this morning). So far searches for counterexamples had been made only for the rod numbers (outer left, between, outer right) = (1,2,1) and (2,2,1). New: annealing searches on complete solutions with real rod vectors for (1,2,2), (2,2,2), (3,2,1), script work/open/last_search.py, outputs work/open/last_search_*.txt.
  * 10 searches started, 9 completed: 11762 solutions, 1075126 checks, 0 failed (tolerances of the search mode: 1e-3 for identities, 1e-4 for inequalities). Largest V_1^2+V_2^2 = 0.9280, largest (|M_1|P_1+|M_2|P_2)/M = 0.9454 (bound 1); (D.40) never violated, largest quotient of its two sides 0.9990.
  * NOT completed: (3,2,1), seed 912, stopped by its time limit of 285 s without output. 1186 configurations were skipped because the numerical solution was not accurate enough.
  * These searches are not part of the programs in solution/code and are not quoted in the addendum.
- NEW ATTEMPT on the main open part (exactly one axial field phi): reduction along phi. By Corollary 5 the horizon does not rotate in the quotient, so one may hope for "static quotient". Result, written as a separate note solution/note_one_symmetry/note.md:
  * Proposition E: lens horizon with p>=2, phi free on H, weights m,n != 0 at infinity => the quotient by phi is NOT static. Idea: in a static quotient the electric and magnetic fluxes are proportional along field lines; at an isolated zero of phi (or a fixed surface with curved normal connection) the factor vanishes, so a = g(K,phi)/f is constant, the 5D solution is static and H = S^3; the flux balance +-p = +-1/(mn)+... enforces such a zero or surface.
  * This does NOT settle the case: "non-rotating horizon => static quotient" is false in general (Myers-Perry with a_1^2 != a_2^2 and rational Omega_1/Omega_2). The case of one axial symmetry remains open.
  * Checks: three Hodge identities at 20000 random points (errors <= 1e-10), condition at infinity with sympy. NOT reviewed by a second reader, no literature search, NOT part of the claimed result. Marked like this in the note, in README.md and in status.json.
- Files changed: README.md (one line in the table of files), status.json (one addition in open_issues), new folder solution/note_one_symmetry. solution.md, supplement.md, addendum_two_horizons.md, solution/code and solution/data are unchanged.

## 2026-12-24 08:56 — Last check of the note; unfinished search repeated
- Weakest item = the unreviewed note (Proposition E). Two local claims tested with sympy (solution/note_one_symmetry/check_local.py): (1) flat space, weights (m,n): *(K^phi^dphi) = +- m n d(rho^2), so the potential has a nondegenerate extremum at an isolated zero; (2) the black ring with phi along the S^1 has a static quotient with non-constant a; consistent with the note, because F = 0 and there is no isolated zero. Both ok; sentence added to the note.
- Search (3,2,1), seed 912, repeated with 1500 instead of 4500 steps: stopped again by the time limit (95 s) without output. It remains NOT completed; reason not investigated. The other two searches for (3,2,1) (seeds 902, 915) were completed without a violation.
- No further approach to the case of one axial symmetry was tried in the last minutes. It remains open. End of the run.
