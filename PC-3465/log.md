> **Header note added during preparation of this submission.** Below is the raw work log of the autonomous agent, unchanged. It records plans,
> intermediate claims and routes that were later dropped or corrected; the claimed statements, with the parts of the run's write-up
> that they use, are in `proof.md` (the full write-up is not included). Times are UTC. A few headings were typed ahead of the clock and corrected in place by the
> agent: "09:35" and "10:00" on 23 Dec were written before 09:14 (note at 09:14); "02:20" and "02:35" on 24 Dec were written at about 02:08
> and 02:17; "08:59" and "09:00" on 24 Dec were written at 08:57 and 08:58. The last entry is at 08:59:44 UTC, before the deadline 09:04.
> Files under `work/` that the log mentions are not part of these materials; the full session record is available on request.

# Work log: PC-003465 (toric SUSY AdS5 black hole uniqueness)

All times UTC. Append-only.

## 2026-12-23 09:05 — start
- Read task.md. Deadline 2026-12-24 09:04.
- Plan: (1) read the 4 listed sources (LaTeX source where possible), (2) search arXiv/INSPIRE for newer work, (3) pick an attackable sub-problem.

## 2026-12-23 09:35 — sources read; plan
- Read in full (LaTeX): 2208.00896 (Lucietti-Ntokos-Ovchinnikov); read intro/discussion of 2311.06124 and 2105.08542.
- State of the art: uniqueness of CCLP proven only if the toric Kähler base is *separable* (Calabi/orthotoric/product), or with SU(2) symmetry (analytic horizon).
- Observation 1: PDE nabla^2(1/2 nabla^2R+2/3|Ric|^2-1/3R^2)+nabla^a(R_ab nabla^b R)=0. For Kähler surfaces *(rho^rho)=(R^2-2|Ric|^2)/4, so quadratic term = -(4/3)*(rho^rho); in toric symplectic coords = -(8/3) det(d^i P_j). 
- Observation 2: Lemma 5 of 2208.00896 says remainder \tilde g is "smooth at the horizon point" as a function of x. But regularity in Gaussian null coords only gives smoothness in (lambda, eta) (i.e. on the blow-up). So the near-horizon Taylor expansion is g = g_NH + sum_{n>=2} rho^n q_n(eta), q_n in C^infty[-1,1].
- PLAN A: near-horizon (transverse) deformation analysis at all orders: linearise PDE about NH geometry on rho^n q(eta) -> 8th-order ODE operator L_n in eta. If ker L_n = 0 for n>=3 and = span{1} at n=2, then any toric SUSY solution with *analytic* horizon is CCLP or NH, with NO separability assumption. For A^2=B^2 modes are Legendre P_k and L_n -> polynomial c(n,k;A^2).
- PLAN B: check exceptional parameters; C^infty (non analytic) horizons via unique continuation; global asymptotics.

## 2026-12-23 10:00 — key computation (work/lin1.py, ind_equal.py, ind_equal2.py)
- Linearised PDE around general NH geometry (a=A^2,b=B^2) on rho^N q(eta): exactly homogeneous, gives 8th-order ODE operator L_N(a,b) with polynomial coefficients, leading coeff (1-eta^2)^4 (a(1+eta)+b(1-eta))^4/32. Background residual = 0 (checks my form of PDE).
- a=b: Legendre P_k eigenfunctions, eigenvalue c(N,K;a), K=k(k+1). With M=(N-1)^2, Y=M-aK:
  c = Y^4/2-(4a+5)/3 Y^3-(20Ka^2+10Ka-16a-11)/6 Y^2+(2a+1)(7Ka-2)/3 Y+Ka(2a+1)(6Ka^2+3Ka-4)/6.
- k=0: c = M (M-1)^2 (3M-8a-4)/6 -> agrees with eq. in 2105.08542/2208.00896 (3(n^2-1)(3(n^2-4)+8(1-a)), n=N-1). 
- a=1: roots m=N-1 = k+2,k+1,k,k-1 (flat/BMPV limit: integers). For 0<a<1 exponents generically NON-integer => analytic horizon kills all deformations for generic a. Exceptional a: countable (but dense) set where some root is an integer.
- PDE is variational: S = 1/4 int R^2 - 16/9 int U det(dP), U=1/2 log det Hess g (to be double-checked).

## 2026-12-23 09:14 — timestamp correction + literature hit
- NOTE: the two previous headings ("09:35", "10:00") were typed by hand and ran ahead of the real clock; both were actually written before 09:14. From now on timestamps come from `date -u`.
- arXiv search found a NEW paper after the task's literature date: arXiv:2612.21238 (S. G. Ovchinnikov, 2026-12-13) "Uniqueness of toric supersymmetric AdS5 black holes with hidden symmetry". Must read before claiming anything.

## 2026-12-23 09:17 — read 2612.21238 in full
- Ovchinnikov (13 Dec 2026): uniqueness if Kähler base admits a CKY 2-form independent of J (still analytic horizon when A^2=B^2). Says explicitly: "Whether toric symmetry alone suffices for uniqueness remains open"; and "Does such a form always exist in the exterior? ... a positive answer to this open question would establish local uniqueness in the toric class".
- It does NOT do a mode/deformation analysis of generic toric perturbations. My indicial result says: YES for generic horizon parameters (analytic horizon), but at a countable dense set of exceptional (A^2,B^2) the linearised problem has extra analytic modes -> local uniqueness should FAIL there. Both directions would be new.
- Structural facts found by hand (to verify by CAS): PDE is E-L eq of S = 1/4 int R^2 - (16/9) int U det(dP); on Bergmann (AdS5) background the second variation is (1/2) int gamma Delta^2 (Delta+2kappa)(Delta-2kappa/3) gamma >= 0, with -Delta >= 4 exactly saturating (BF-type threshold).

## 2026-12-23 09:21 — linearisation about full GR black hole (work/lin_GR.py, lin_GR_K.py)
- INSPIRE: 15 papers cite 2208.00896; relevant new: 2612.21238, 2412.21114, 2608.22509 (vector-multiplet horizons), 2511.15666, Ovchinnikov thesis (2023). None (by title) does toric deformation analysis; to be opened: 2608.22509, 2412.21114.
- Operator P_k acting on w(rho), background F=rho^2+s rho^3, G=a(1-eta^2): 8th-order Fuchsian ODE, singular points rho=0,-1/s,infinity. P = sum_j rho^{j-4} P_j(theta), j=0..4; P_0 = NH indicial polynomial; P_4 = N^2 s^4 (N-1)(N+1)^2(N+2)^2(N+3)/2 -> exponents at infinity 1,0,0,-1,-1,-2,-2,-3 (independent of k,a).

## 2026-12-23 09:23 — positivity of second variation on full GR black hole (numerical, work/selfadj.py, posQ.py)
- P_k is exactly formally self-adjoint wrt rho d rho. Q_k[phi]=sum_j int q_j |phi^(j)|^2 dt, delta g = rho phi(t) P_k. On NH background all q_j>=0.
- On full GR BH: min eigenvalue of Q_k on [-8,8] and [-14,14] with clamped ends is >0 for k in {0,1,2,3,5,8}, a in {.02,.1,.3,.5,.7,.9,.99} (42 cases x 2). Tends to 0 with interval length (threshold at infinity, as in AdS5 where -Delta-4>=0). => suggests linear rigidity of GR with AdS5 b.c. at ALL a, including exceptional ones.
- Next: is the functional S convex along linear paths g_t=(1-t)g0+t g1 also off-shell? That would give a full nonlinear uniqueness proof.

## 2026-12-23 09:25 — variational principle corrected and verified (work/k0_check2.py)
- FAILED first version: S=1/4 int R^2 - 16/9 int U det(dP) misses flux of the Monge-Ampere term through the axes. Correct: S = 1/4 int R^2 - (16/9)[ int U det(dP) d^2x + (1/2) sum_axes int (U+y^v) dP_w ].
- In k=0 sector: S/2 = int { (F''-2a)^2/(4rho) + (8/9) log F P'(P+3a/2) } drho, P=-F'/(2rho). EL * F^2/rho = (a^3/18) * (lhs of ODE-calF2 of 2208.00896) exactly, off-shell (3 test functions, CAS).

## 2026-12-23 09:32 — off-shell convexity FAILS; new ideas
- Convexity of S along g-linear paths fails off-shell (k0_conv_num.py: min eig negative for many random backgrounds with R<0). Along F-linear paths (k0_convF.py) better but still fails for large bumps. => no cheap nonlinear uniqueness proof from convexity.
- Exceptional parameters on GR line at order rho^2 (m=1): K^2a^2[3K^2a^2-12Ka(1+a)+8+16a+12a^2]=0 -> k=2: (6a-1)(a-1)=0 -> a=1/6 is exceptional (rational!). Candidate explicit local counterexample: g_NH + rho^2(s0+eps P_2)+...
- Linearised-global idea ("Liouville"): for a=b mode ODE has singular points 0,-1/s,inf; exponents at -1/s are {0,0,1,1,2,2,3,3}, at inf integers. Mode analytic at 0 and log-free at inf => single valued => entire & bounded => zero. So no infinitesimal AdS5-preserving deformation even at exceptional a.
- MUST CHECK: does analytic g(rho,eta) imply an analytic 5D horizon? Obstruction: Hamilton-Jacobi function S=-c/rho+c1(eta) log rho+...: need c1 constant.

## 2026-12-23 09:39 — exact series engine; local COUNTEREXAMPLE candidate at A^2=B^2=1/6
- work/ser.py: exact arithmetic in Q[eta][[rho]] (python-flint). Tests: CCLP (a=1/3) residual exactly 0 to order rho^4; recursion from q2=const reproduces CCLP.
- a=1/6, q2=-s/2+eps P_2: recursion solvable at every order tried (n<=9) with exact zero residual; deg q_n <= 2(n-1).
- work/fived.py: omega integrated (Lambda=0 on both axes, no log rho in omega, axis conditions hold at every order). Null function S=-c/rho+c1 log rho+..: c^2=125/995328 const; 2 c c1 = 1025/1492992 (s=1,eps=1/10), 0 (s=0,eps=1): CONSTANT in eta => horizon extends smoothly.
- Consequence: local uniqueness (toric + smooth horizon, no asymptotics) FAILS at A^2=B^2=1/6. It would answer Ovchinnikov's open question negatively at exceptional parameters, positively at generic ones.
- TODO: (1) independent check of linearised operator via generic 4D tensor code; (2) independent 5D Einstein-Maxwell-CS check of the a=1/6 solution; (3) convergence proof (Fourier-algebra norm on SU(2): ||P_k||=1, ||fg||<=||f|| ||g||); (4) proof for A!=B via analytic determinant; (5) Liouville-type linear rigidity with AdS5 asymptotics.

## 2026-12-23 09:43 — independent checks PASSED
- check4d_jet.py: generic 4D tensor calculus (Christoffel->Ricci->PDE) with Taylor jets, 60 digits, vs operator L_N: rel. diff 2e-35, 1e-37, 2e-36 for (a,b,N)=(1/3,1/3,3),(2/5,1/4,2),(1/6,1/2,4), non-eigenfunction q's.
- check5d.py: 5D Einstein + Maxwell-CS residuals (l=1, Gutowski-Reall conventions) for a=1/6,s=1,eps=1/5 at rho=.02, eta=.37: rel. residual Einstein 9.9e-11 / 4.1e-17 / 1.5e-23 with 6/10/14 orders; Maxwell-CS 2.5e-9/1.1e-15/3.9e-22. CCLP control: 1e-60. => the deformed series IS a solution of minimal gauged sugra.

## 2026-12-23 09:56 — non-resonance at a=1/6, scalar invariant
- nonres.py: at a=1/6 the only integer zeros of c(m^2,k(k+1)) with k<=2m, m<=400, and with |k-2.449m|<=6, m<=2000, are (1,0),(1,2). min of c/m^8 over 2<=m<=400, k<=2m is -0.0130 at (2,2) (so c changes sign but never vanishes there). Needed: rigorous lower bound for all m.
- invariants.py (exact): F_ab F^ab to order rho^2. a=1/6: s=1,eps=0: -33/5 + (1512/25) rho + ... (no eta dependence, as it must be); s=1, eps=1/5: O(rho) coefficient 1512/25 - (108/5) P_2(eta). So u(eta)=dF^2/drho|_0 is non-constant when eps!=0.
  => with I2=|grad F^2|^2, dF^2 ^ dI2 != 0 near horizon -> cohomogeneity 2 -> not the (cohomogeneity-1) equal-parameter CCLP = Gutowski-Reall black hole.
- invariants.py last line crashed (float overflow in ev() with big rationals; harmless; to be redone with mpmath: compare to check5d value -5.42160355831 at rho=.02, eta=.37).
- Re-read 2208.00896 Secs 2.3-2.4, 3.3, App. B. NOTE for write-up: (a) its Lemma on NH says the O(1) term is "smooth in (x1,x2)"; GNC regularity only gives smooth in (rho,eta); my a=1/6 solution has rho^3 P_4 terms, not smooth in x but smooth horizon. (b) they fix F_3=s to 4/l^2 "by scaling", which misses s<0; s<0 is the region behind the CCLP horizon (rho->-rho, h->-h, f->-f).
- PLAN: Thm A (generic uniqueness, analytic horizon), A' (C^inf horizon via Mellin/Carleman + wide-strip analyticity), B (explicit parameters: A rational -> finite check), C (local counterexample a=1/6, majorant proof), D (linear rigidity a=b), numerics of a=1/6 family to infinity.

## 2026-12-23 10:03 — structure of the linearised operator (all CAS-exact)
- Lstruct.py: L_N formally self-adjoint in d eta, even in N-1, leading coeff G^4/2, exponents at eta=+-1: {0,0,1,1,2,2,3,3}.
- Lclosed.py: with M=(N-1)^2, Y=M+d_eta G d_eta, c0=a^2-ab+b^2:
  L_N = Y^4/2 - G'' Y^3 - [ (5/3)M(1-G'') + G''^2 - 6c0 + 3G'''G d_eta ] Y^2 + (M/3)[4G''^2 - G'' - 28c0 + 4 + 10 G'''G d_eta] Y + M^2(4c0-2G''+1)/2 - (M/3)[G''^2-2G''-4c0+2+G'''G d_eta].  (verified for all a,b,N)
  Consequence: lower-order terms have "Levi" orders (B_j of order <=4-j) => resolvent of L_N polynomially bounded for |Im N|>=H; this opens the way to C^infinity horizons (Mellin/Carleman).
- a=b: c = Y^4/2+2aY^3+(2a^2-(5/3)tM)Y^2+(2/3)t(2-3a)MY+t^2M^2/2-(2/3)tM, t=1+2a, Y=M-aK.
- GRexp.py: operator about Gutowski-Reall: exponents at rho=-1/s are {0,0,1,1,2,2,3,3} (now CAS-checked), at infinity rho^{1,0,0,-1,-1,-2,-2,-3}.

## 2026-12-23 10:07 — a=b=1/6 family reaches infinity (numerics, zarb.py + pade.py)
- New variable rho=4z/(1-z)^2 (s=1) maps rho=0,inf to z=0,1. w=g-g_NH=rho*v(z,eta); recursion solved with 900-bit arithmetic to order z^120, then diagonal Pade in z at fixed eta.
- eps=+-0.1, 0.01: Pade orders [60/60] and [57/57] agree to ~1e-12 or better up to z=0.95 (rho=1520). No genuine pole on 0<z<1 (isolated Froissart doublets appear for eps=0.01 at z=0.74,0.77; to be confirmed).
- v-v_GR tends to a finite non-constant A(eta): eps=0.1: A(1)=0.218+, A(1/2)=-0.0242, A(0)=-0.0941 at z=.95. AdS5 asymptotics <=> A affine in eta. So these are asymptotically LOCALLY AdS5, not globally AdS5.
- First float version (zser.py) FAILED at first by rounding noise in modes k>2n; fixed with degree/parity filter, still loses digits -> superseded by zarb.py.
- NEXT: scan eps for (i) any zero of the non-constant part of A, (ii) loss of regularity (f, det, CTC).

## 2026-12-23 10:12 — eps scan (n=60) and plan for a global existence theorem
- zscan.py, eps in {+-1/20,+-1/5,+-3/10,+-1/2}: Pade stable for |eps|<=1/20 (1e-7), eps=-1/5 (5e-5), eps=1/5 (3e-3, marginal); for |eps|>=0.3 Pade fails / det(1+S) and f change sign -> solution singular at finite rho. A(eta) non-constant in all reliable cases.
- IDEA (Thm E): existence to infinity for small eps can be PROVED: evolve in t=log rho in analytic norms sum |f_k| R(t)^k, eta-derivatives cost k*(1+rho)^(-1/2), so total loss of radius int (1+rho)^(-1/2) dt is finite. At infinity variables y2=(theta^2-theta)W, y4=W_{eta eta}/rho are neutral, all others decay (exponents 0,-1,-1,-2,-2,-3 and -1/2).

## 2026-12-23 10:16 — exceptional parameters, horizon regularity: exact results
- rationalA.py (exact, factorisation over Q): for A=B=p/q, q<=40 (490 values incl. all q<=14) the ONLY exceptional one is A=1/19, with (m,k)=(1,17). bound6.py: zeros of c need |Y|<6m, so the search over residues is complete. m=1 curve: rational a iff 3K^2-8 is a square: K=6 -> a=1/6, K=306 (k=17) -> a=1/361.
- excurves.py: Galerkin eigenvalue sign changes on the diagonal reproduce a=1/6, .3506,.0761 for m=1.
- horizon_check.py: in coordinates v=t+S, S=-c/rho+c1 log rho, phh^i=phi^i+k^i log rho, all components g_vr,g_ir,g_rr,g_re are free of negative powers, A_rho singular part 0; c^2=125/995328, k^psi/c=576/5, c1/c=(41/15)s, independent of eps. PASS for (s,eps)=(1,1/10),(0,1),(-1,2/3) and CCLP control a=1/3.
- lit: arXiv queries now work one at a time (lit_out.txt).

## 2026-12-23 10:19 — 5D regularity of the deformed family; Calabi identity; prior art
- calabiE.py (CAS): for F=rho^2+s rho^3 and ARBITRARY G(eta): rho^3 E = -(1/2)(G^2 G'''')''. Used for the structure at infinity (neutral manifold).
- reg5d.py (n=60 series, 700 bits, Pade [30/30] vs [28/28]): for eps in {1/1000, +-1/20, +-1/10}: f^{-1}rho/(1+rho) >= 0.081, (1-f^3|om|_h^2)(1+rho) >= 0.08 on 5 eta x 10 z points up to rho=360 -> no CTC, t is a time function; Lambda(eta=1)=0 to 1e-109 or better at every order. eps=-1/5: Pade error 1e-2 at n=60, not reliable (needs larger n).
  First run FAILED with singular Pade matrices (odd functions vanish identically at eta=0; eps=0 gives rational functions): fixed by special-casing zero series, GR replaced by eps=1/1000.
- PRIOR ART (opened): Kolanowski arXiv:2111.00806 (first-order transverse deformations of extremal RN-(A)dS: generic charge only spherical; fine-tuned charges more); Horowitz-Kolanowski-Santos arXiv:2210.02473 (non-integer scaling dimensions => singular extremal AdS horizons; remark that SUSY solutions are special); Li-Lucietti 1509.03469, Fontanella-Gutowski 1610.09949 (moduli of transverse deformations finite-dim). None treats the toric SUSY AdS5 problem, all orders, or nonlinear existence. Must be cited as precedent for the mechanism.

## 2026-12-23 10:21 — EXACT linear hair (closed form), sequence of critical parameters
- lin_alpha.py: at a=b=1/6 the linear mode about Gutowski-Reall is W1 = 2(rho-log(1+rho))P_2(eta) exactly; lim W1/rho = 2 (alpha1=2 exact).
- lin_seta_sym.py (CAS, fully symbolic, difference = 0): for ALL a,b,s and ANY q(eta):
      P_CCLP[ phi(rho) q(eta) ] = rho^-4 phi(rho) L_2 q ,  phi = log(1+s rho)/s - rho.
  Hence for every (a,b) in E_1 (ker L_2 bigger than constants) phi*q is an exact regular linear deformation of the full CCLP black hole (= s made eta-dependent), smooth horizon, asymptotically locally AdS5 (changes rho*A(eta) term), not globally AdS5. L_2[1]=0, L_2[eta] != 0.
- eps_orders.py: second and third order in eps have no elementary pattern (rational coefficients with large primes) -> no closed form for the nonlinear solution.
- seqk.py: a_k=(6K-8-2sqrt(3K^2-8))/(3(K-2)^2), K=k(k+1): for k=2..24 cone condition sqrt(a)k<1 holds and NO further resonance (m,j), j<=k m, for any m>=2 (analytic bound for m>=m0<=10 + ball-arithmetic check below). a_2=1/6, a_17=1/361.

## 2026-12-23 10:25 — resolvent sanity check, longer scan
- resolvent.py: (a,b)=(.4,.2) and (.3,.3): on suitable lines Re n=tau in [x0,x0+1], x0=5,10,20,40: sup_y |n|^4 ||L_N^{-1}|| = 2.4,2.8,3.2,3.4 resp. 1.2,1.0,1.2,1.1; 7-8 resp. 3-4 real poles per unit interval. Supports the uniform resolvent estimate needed for C^infinity horizons.
- zscan n=120: eps=+-3/20: Pade diff <=1e-12, regular (f>0, det>0) up to rho~1000; eps=+-1/5: Pade not converged (R diff large) near the outer region; eps=+-1/4 singular. So regular global branch at a=b=1/6 covers at least |eps|<=3/20 (s=1).
- e1curve.py: E_1 curve through (1/6,1/6) continues to a!=b: (0.14295,0.19295),(0.12181,0.22181),(0.10325,0.25325),(0.08729,0.28729),...

## 2026-12-23 10:30 — horizon and axis regularity of the deformation for EVERY k (symbolic)
- order2_sym.py (symbolic in a, K=k(k+1), using only Legendre's equation for q): first-order deformation W=rho^2 q about the a=b near-horizon geometry:
  * dLambda closes modulo c(1,K;a)=0 and Lambda = -(a/6)(3K^2a^2-6Ka^2-18Ka+4a+32)(1-eta^2)q' vanishes on both axes;
  * delta omega has an antiderivative meeting both axis conditions; no log rho in omega;
  * the only rho^-1 obstruction in g_rr is -(3K^2a^2-12Ka^2-12Ka+12a^2+16a+8)/(12(3a+1)) q, i.e. proportional to c(1,K;a): vanishes at every exceptional a_k.
  * c^2=(1-a)^3(3a+1)/6912, kappa^psi=144/((1-a)(3a+1)), kappa^phi=0.  At a=1/6: 125/995328 and 576/5 as found before (check).
  => horizon regularity of the local counterexample holds for every m=1 exceptional parameter, not only a=1/6.
- NEXT: write solution.md / README.md first versions, then full proofs and self-review.

## 2026-12-23 10:40 — proof plan, two strengthenings
- Linear rigidity with AdS5 asymptotics can be extended from A=B to ALL (A,B) in D: with T=int drho/sqrt(F)=log[(Z-1)/(Z+1)], Z=sqrt(1+s rho), the operator about CCLP is elliptic (symbol rho^-4 (xi^2+sigma^2)^4/2) on every line Im T=const, so a regular solution extends holomorphically to rho in C minus (-inf,-1/s]; log-free at infinity => single valued => singularity at -1/s removable => entire, O(rho), O(rho^2) at 0 => 0. To be written and checked.
- Global existence for small eps (Thm on AlAdS5 continuation): use grading eps^j <-> degree <= k0 j, time-dependent weight exp(-k0 j G(t)), G'=C(1+rho)^(-1/2) integrable. Replaces the abstract Nishida theorem by an elementary majorant.
- AdS5 => A''=0: clean argument from det K = -det G_ij and moment maps: AdS5 has det G_ij -> 8 x1 x2 (x1+x2) (l=1).
- CAS checks to do: (V2) resonances for more k0; (V3) complete list of integer zeros at a=1/6; (V5) equilibria at infinity; (V7) F^2 invariant for general k; AdS5 asymptotics formula.

## 2026-12-23 10:48 — KEY STRUCTURAL RESULT: closed forms and sum of squares
- factor.py (exact): for a=b, c(n^2,K;a) = 1/2 { [Y(Y+2a)-(1+2a)n^2]^2 - (4/3)(1+2a) n^2 (Y-1)^2 }, Y=n^2-aK. m=1: exceptional iff a K = 2(1+a) -+ 2 sqrt((1+2a)/3).
- linCCLP.py (exact, second independent implementation of the linearised operator, for all a,b,s, on monomials rho^N eta^k): L_N = X^2/2 - (2/3) n^2 (Y-1)(1-G'')(Y-1), n=N-1, Y=n^2+d G d, X=Y^2 - d G G'' d - n^2. Also E = (1/2) K R - (8/3) Lap det(dP), K=d^i d^j G_ik G_jl d^k d^l.
- sos.py (exact, all a,b,s): with w=rho W, t=log rho, Ft=1+s rho, YY=d_t Ft d_t + d_eta G d_eta, XX=YY^2 - d_eta G G'' d_eta - d_t Ft d_t:
     rho^3 P_CCLP(rho W) = (1/2) XX^2 W - (2/3) (YY-1) d_t [ Ft (1-G'') d_t (YY-1) W ].
  Measure dt d eta: XX self-adjoint, d_t antisymmetric => second variation about CCLP = int (1/2)(XX W)^2 + (2/3) Ft (1-G'')(d_t (YY-1)W)^2 >= 0 if 1-G''>0.
  Consequence: linear rigidity for ALL (a,b) by integration by parts, also with weak horizon regularity.

## 2026-12-23 10:53 — SU(2) sector shooting: a flaw found, and an extra regularity condition
- k0_shoot.py/k0_scan.py/k0_curve.py: shooting in the k=0 sector with weak horizon regularity. The rho^2 log rho ("L") data are NOT admissible: that mode has nonzero first integral C=F(lam1'+r1 R'), i.e. nonzero flux of E=d^i J_i, which equals the jump of Lambda between the two axes; regularity of omega needs Lambda=0 on both axes, so C=0. Runs with L!=0 are discarded. With C=0 the only decaying data are (s,c) and one condition at infinity.
- Consequence to check: for a!=b a first-order deformation rho^2 q (q in ker L_2) has flux C ~ (a-b) int G q' d eta. It must vanish for a regular 5D solution.
- fluxproof.py (exact): L_2 q = d/deta ( G Q[G q'] ), Q p = (1/2)(d^2 G+2-G'')(G p''+(2-G'')p)'' - (2/3)((1-G'')p')'. With zeta=(1-eta^2)(3(a+b-2)+3(a-b)eta)/(16(a^2-ab+b^2-a-b+1)), Q zeta=1, so int G q' d eta = 0 for all q in ker L_2: the flux C vanishes automatically on E_1 (numerically confirmed by fluxE1.py, 40 points, 6 offsets b-a).
- |a-b|<1/3 on D (kappa^2 at |a-b|=1/3 equals (sigma-1/3)(-sigma^3+5sigma^2-7sigma-23/3)/16<0), hence T=1-G''>=1-2|a-b|>1/3 on D.

## 2026-12-23 10:59 — nonlinear positivity (numerical discovery, k=0 sector)
- k0_star.py (FFT) and k0_star2.py gave spurious negatives (round-off, then truncated Gaussian tails: weights grow like rho^2). k0_star3.py: exact jets, background cancelled analytically, panel Gauss quadrature, window 13 sigma.
- Result: I_al(F) = int w E[F] rho drho with w''=rho(F0-F)/(F^al F0^(2-al)), F=F0(1+h), random h with amplitude 1e-3..100, a in {.02,.15,.3,.6,.95}, 1320 samples per amplitude: al=1.5 and al=2: NO negative value; al=1 (w=g-g_s): one marginal -4.7e-5 at amplitude 100 (to be checked); al=0, .5: negatives for amplitude >=1.
- Meaning: if I>0 for every admissible g != g_s the only AdS5 solution is CCLP, for any horizon regularity. To test in the full toric problem.

## 2026-12-23 11:02 — k=0: exact Bogomolny form (hand derivation), conjecture for all toric metrics
- k0_star_adv.py: Nelder-Mead minimisation of I/int|.|: only under-resolved quadrature artefacts, refined values positive.
- Hand derivation (k=0): with F=rho^2 Phi, t=log rho, z=Phi'-Phi+1 (zero for CCLP):  S = const + int { (1/4) z'^2 + z^2 (3(1+2a)-z)/(9 Phi) } dt.
- Covariant candidate for every toric Kaehler metric: mu=X_1 (moment map of xi=(a m1+b m2)/2), Phi=G_11/X_1, z=1-2P_1-3G_11/X_1 = 1+mu^3 div(mu^-3 grad mu), z2=-X_1 R - G''(X_2/X_1) + 8P_1 + 6 G_11/X_1, S = const + int { z2^2/4 + z^2(3T-z)/(9 Phi) } d^2X/X_1^2. To be tested.

## 2026-12-23 11:06 — exact Bogomolny identity for ALL toric Kaehler metrics (hand derivation; test running)
- bogo.py: first covariant guess is exact for F-only deformations (also a!=b), but for non-separable deformations fails at quadratic order in E (order rho^-1). So the guess needed a cubic correction.
- Derivation in partial-Legendre (LeBrun) coordinates (mu=X_1, x=dg/dX_2): G_ij = mu [[Phi,(eta+be)Phi],[.,(eta+be)^2 Phi+M]], u=log det G, constraints M_t = M be_eta - be M_eta, be_t+be+be be_eta = M Phi_eta/Phi^2, z = 1-Phi+Phi_t+(be Phi)_eta = 1-2P_1-3Phi, Y = d_eta(M u_eta) = -2 d_eta(P_2-al P_1), al=eta+be.
  Result: S[g] = const + int int { ZZ^2/4 + z^2/(9 Phi) [ (3-z)(1+be_eta) - 3Y ] } dt d eta,  ZZ = -mu R - 4z + 4 - 6 Phi - G''(eta).

## 2026-12-23 11:18 — weak.py: exact Bogomolny identity for all toric Kaehler metrics VERIFIED
- weak.py (jets.py engine, complex step, random non-separable w and test functions v, random a,b, s in {0,1,2}): d/dtau S_B[g+tau v] = int v E[g] d^2X with rel. diff 1e-14...9e-9 in the 9 runs where Hess g>0 stays positive (3 runs with an indefinite metric are meaningless and are ignored). So
     S[g] = const + int int { ZZ^2/4 + z^2/(9 Phi) [ (3-z)(1+be_eta) - 3Y ] } dt d eta   (exact, no separability).
- k=0 sector: short uniqueness proof found by hand. S is invariant under t-translation; under Phi -> Phi + eps e^t z is unchanged and S decreases, dS/deps = - int e^t z^2(3T-z)/(9 Phi^2) dt. For AdS5 asymptotics v = Phi' - s e^t is an admissible (decaying) variation, so 0 = s int e^t z^2 (3T-z)/(9 Phi^2) dt, hence z=0 (needs z<3T).  To be generalised.
- In (t=log mu, x=dg/dX_2) variables with th = V/mu, Om = th*Phi: th z = th + Om_t - Om, th ZZ = (log Om)_xx - (G'(eta))_x + d_t(th z - th), constraint th_tt + th_t + (th/Om)_xx = 0 (Toda-like form).

## 2026-12-23 11:26 — star-shapedness test in the full problem, and a much better idea (weighted Kaehler-Ricci flow)
- star2d.py: I = d/dtau S_B[g_s+tau w] at tau=1 for random NON-separable w (2105 samples, amplitudes up to 0.95 of the positivity limit, a!=b): no negative value, I/int|integrand| = 0.98...1.00. But by hand in the k=0 sector the g-linear path must fail for extreme metrics (int (Phi-1/2) Phi_tt^2 <0 possible when Phi_min < Phi_s/2), so this path cannot give a proof.
- By parts the exact functional simplifies to an ALGEBRAIC form: S = const + int int { (1/4)(ZZ - 2 z^2/(3 Phi))^2 + z^2 (3 T Phi - z)/(9 Phi^2) } dt d eta, T=1-G''(eta).
- Structure found by hand: z = d_{y1} Q, ZZ = T(eta) + mu Lap Q - d_{y1} Q with Q = log(det G_ij/mu^3) + y^1. Under the projective (CR-twist) change (nu,eta)=(1/X_1, X_2/X_1), potential g/X_1, the CCLP base becomes a PRODUCT metric  nu(nu+s) (+) G(eta), AdS5 infinity becomes the regular edge nu=0, and Q = log det H - log nu - phi_check: CCLP <=> weighted, twisted Kaehler-Einstein equation Q=Q_s(y^2).
- k=0 sector: S = int {nu e^{y-Q} Q_yy^2/4 + (T/3) Q_y^2 - Q_y^3/9} dy, linear in the parameter s; dS/ds at fixed Q(y) = -(1/4) int e^{y-Q} Q_yy^2 dy: unconditional uniqueness proof in the k=0 sector.
- NEW CONJECTURE (to test now): S decreases along the weighted Kaehler-Ricci flow d phi_check/d tau = Q - Q_s(y^2), i.e. int mu (Q-Q_s) E[g] d^2X >= 0 for every toric Kaehler metric, = 0 only for CCLP. In the k=0 sector the zero-order part is (z^2/Phi)[2T/3-(1+T)z/3+2z^2/9], which is >=0 for all z exactly when 1/3<=T<=3, the physical range.

## 2026-12-23 11:29 — krf.py: S decreases along the weighted Kaehler-Ricci flow (numerical, strong evidence)
- D = int mu (Q-Q_s(y^2)) E[g] d^2X for random non-separable g (8-jets, 1470 samples, a!=b, s=0,1): positive in all samples up to amplitude 0.6 of the positivity limit and in all but 5 at amplitude 0.8, where |D|/int|.| < 0.03 and the quadrature is not converged (the k=0 control with the hand formula deviates there by up to 14%).
- k=0 hand formula CONFIRMED to 6 digits: dS/dtau = - int { Phi z_tt^2/2 + z_t^3/4 - (5/3) z z_t^2 + z_t^2/2 + (2/9) z^4/Phi - z^3/(3Phi) + T[ (2/3) z_t^2 + z^2(2-z)/(3Phi) ] } dt.
- If a sum-of-squares form can be proved in general, uniqueness follows for ALL parameters (critical point => D=0 => Q=Q_s => CCLP). Next: SDP certificate, first k=0, then the full problem.

## 2026-12-23 11:36 — certificates for dS/dtau <= 0
- k0neg2.py: direct minimisation of D/int|terms| in the k=0 sector: positive for T=1, 2.99 (minimum ratio about .22, .33); tends to 0 only for T->1/3 with Phi_min->0. So monotonicity holds in the physical range 1/3<T<3.
- sdp1/sdp2/sdp3.py: SOS certificates modulo exact terms exist in the k=0 sector (level 1 basis; margin .05,.32,.52,.54 at T=.3334,1,2,3). Multipliers (e^{th f}-1)/th: th in [0,1/3] works, negative th does not.
- Local (short-wave) limit by hand: S_loc = int (1/4)(Lap f)^2 dvol + (2/9) f det(f_ab) d^2y, f=log det psi_ab, dS_loc/dtau = - int { |grad Lap f|^2/2 + (5/6) Lap f |H f|^2 - (7/12) (Lap f)^3 } dvol. Next: test/certify this 2D local inequality.

## 2026-12-23 11:49 — compact form of S and of its dissipation D (hand derivation, a=b; numerical check running)
Frame: y^i = dg/dX_i, phi = Legendre transform (Kaehler potential), mu=phi_1, Gh_ij = phi_ij/mu, Lap = Gh^ij d_i d_j - d_1, dm = det Gh d^2y = dt d eta, Q = log(det phi_ij/mu^3)+y^1, f = Q - Q_s(y^2), z = f_1, sigma = G(eta_s(y^2)), T = 1+2a.
- S = (1/4) int ZZ^2 dm + (2/9) int f det(f_ij) d^2y + (T/3) int sigma f_1^2 d^2y ,  ZZ = T + Lap Q = Lam + d, Lam = Lap f, d = T - r, r = T sigma/th.
- Euler-Lagrange: Lap[ Lap ZZ/2 - ZZ^2/4 + (T-1)ZZ/2 + (2/3) DQ ] + mixeddet(ZZ,Q) - (2/3)(1-z) DQ = 0, DQ = det(Q_ij)/det Gh.
- D = -dS/dtau (flow phi_tau = mu f) = int dm { |grad ZZ|^2/2 - (d/2)<grad ZZ,grad L> + ZZ^2/2 + (2/3) r (P1^2+P3^2+z^2/Phi) + ZZ^2 Lam/4 - d ZZ P1/2 - (T/2) Phi (m^2+q^2) ZZ - (5/3) ZZ (P1 P2-P3^2) - (r/3) z^3/Phi - (z^2/Phi)(1-4z/9) P2 + (1+m)(z^3/Phi)(2/3-2z/9) },
  P = Hess_y f in the orthonormal frame, m = d_t log th, q = D log(1/Phi), L = log(r/T).
- Exact identities available (div V = ...): V0..V6, see sdpfull.py.
- Dform.py: S and D formulas and the identities V1..V6 all VERIFIED on random non-separable metrics (rel. errors 1e-10..1e-13 for s=0; larger only from round-off at rho~2e4 for s=1).

## 2026-12-23 11:55 — the KRF multiplier is NOT positive for all metrics (sphere sector); switch to the weighted Calabi multiplier
- sdpfull.py: full a=b certificate for D (basis weight 3) is infeasible at T=2,3; weight 4 was killed (memory).  Reason found: in the sphere sector (product metrics) D is LINEAR in ZZ near the orbit y^2 -> y^2+c (s2orbit.py), so D<0 occurs. y^2 -> y^2+c is pure gauge (g -> g + c X_2), but the multiplier Q-Q_s(y^2) is not gauge invariant. So S is not monotone under this flow for all metrics; the earlier random tests did not reach that region.
- Better structure (hand): ZZ = 2a + nu d^a d^b (H_ab/nu) in the twisted frame (nu=1/X_1, eta): S_C = (1/4) int ZZ^2 dm is a WEIGHTED CALABI ENERGY (weight 1/nu), and dS_C[g=ZZ] = (1/2) int |Hess_sympl ZZ|^2 dm exactly. The full variation with the gauge-invariant multiplier ZZ:
   D_Z = int dm { |Hess_sympl ZZ|^2/2 + (2/3)(Lap ZZ-(1-z)ZZ)[P1(ZZ-P1+z-T)-P3^2] }.
- dz0.py (k=0): D_Z / int|terms| minimised: stays >= .51 (T=.4), .76 (T=1), .76 (T=2), .82 (T=2.95). Much stronger than the KRF multiplier. Sphere sector: D_Z = perfect square. Weighted Bochner identity: int |Hess_sympl w|^2 = int (Lap w)^2 + (1-z)|grad w|^2 + M_Q(grad w,grad w).

## 2026-12-23 12:01 — D_Z: formula verified for general (a,b); numerically strongly positive
- dzform.py: D_Z = int dm {|Hess_sympl w|^2/2 + (2/3)(Lap w-(1-z)w)(P1 P2'-P3^2)}, w=ZZ, P2'=w-T(eta)-P1+z agrees with -int ZZ rho^3 E to 9..11 digits (a!=b, non-separable). (dzfull.py "negatives" = broad Gaussians cut by the window at rho~1e5; not valid data.)
- dzmin.py: adversarial minimisation of D_Z/int|terms| (Hess g>0 only): >= .88 on the coarse grid, .997 after refinement; (a,b)=(.3,.3),(.1,.35),(.9,.9),(.02,.3). So the perfect square dominates.
- Plan: exact certificate for D_Z >= 0. If found: any critical point g (E=0) for which g -> g + eps mu ZZ is admissible has ZZ-Hessian zero etc. => CCLP. This would settle the global AdS5 problem for ALL parameters.
- Independent exact fields for integration by parts: F0 e_t, F9 e_D, F1 (m,q), F2 grad z, and the weighted Bochner field; F polynomials in (a,k,l,U,X,Y).

## 2026-12-23 12:24 — D_Z >= 0 is FALSE for general metrics (short-wave limit); the certificate route with multiplier ZZ is dead
- dz0sdp.py: k=0 reduction HAS a certificate (margin .768 at T=1,2,3). dzsdp.py (full 2D, T=2) infeasible.
- locsdp*.py: short-wave limit D_loc = int {|Hess_s w|^2/2 + (2/3) Lap w det(f_ij)/det psi} det psi d^2y with full O(2) symmetry, null (Bochner type) fields included, SDPA-GMP 200 bit: best margin g = 1 - 1.68816 c0, i.e. -.12543704 at c0=2/3 (needs c0<=.592). Extra local multipliers |grad f|^2, |psi_3|^2: -.11634. No certificate.
- Explicit obstruction: psi=(y1 y2)^(-1/2) on a quadrant is homogeneous under a 2-parameter group with critical weight (density constant in d log y1 d log y2): |Hess|^2/2 = 405/4, cross term = -108 (units (y1y2)^2), so the D-density is -27/4 < 0. Large cut-off regions give D_loc<0, hence D_Z<0 for some metrics.
- locmin.py (JAX, periodic metrics) reaches only .95 (2 modes), .877 (4 modes): needs huge scale separation, so random searches cannot see it.

## 2026-12-23 12:33 — short-wave analysis of the other multipliers; this route is parked
- locf.py: multiplier v=-f (f=log det psi, Kaehler-Ricci direction), short-wave SOS margin wrt |grad w|^2/2: .5737 (c0=1/3), -.0028 (c0=2/3, the 5D sugra value), 2-3c0 for c0>=2/3. Borderline.
- homE.py: on psi=y1^-p y2^-q the field equation is EL = -2(p+1)(q+1)(p^2+pq+p-3q)(pq-3p+q^2+q)/(3p^2q^2(p+q+1)^3) psi^-3 det psi: psi=1/(y1y2) solves it, has critical weight for weight-0 multipliers and grad w != 0 => no multiplier of weight 0 can give a strict bound on |grad w|^2. homper.py: second-order coefficient of -D_f around it positive on the sampled modes (k<=6,|l|<=6).
- By-product: dI1/dtau = -2 int f det f_ij - 2 int w^2 dm for I1=int |grad f|^2 (local); S_loc has coefficient 2/9 instead of 1/4, so S is not that second derivative.
- Decision: no all-parameter nonlinear uniqueness proof from a pointwise multiplier for now. Write up Theorems A-F first.

## 2026-12-23 13:07 — asymptotics, corrected k=0 field equation, new complete proof in the Calabi-type sector
- asymC*.py: free data C(eta), D(eta)/rho,... in w at infinity change neither the round boundary metric nor A_(0); sources are A''(eta) and log coefficients.
- solution/code/check_linear.py PASS (exact): linearised operator / sum-of-squares form at random rational points for random (a,b,s).
- check_k0.py: my earlier k=0 Euler-Lagrange expression missed the term -V_z (script failed). Corrected: EL=V_Phi-V_z-(V_z)_t+(z_tt+z_ttt)/2 and int rho^3 E d eta=-2 rho^2 (Phi^2 EL)''. The earlier deduction "z_inf in {0,2T}" was wrong: z_inf=z0 is free (page.py: Page charge gives only 12 p1=z0(z0-2T); bdy0.py: round boundary for every z0).
- NEW complete proof (all identities exact in check_k0.py): int rho (z_t/2-(z-1)_+^2/(3Phi))^2 dt + [z0^2(3T-z0)+(z0-1)_+^3]/(9s) = 0, bracket >=0 for T>=1 with equality only at z0=0 => z=0 => CCLP. No analyticity of the horizon needed.
- check_k0_boundary.py: a term c*log(rho) in Phi gives g_sigma sigma=(a+c/2) rho and A_sigma=-(sqrt3/12)c: squashed boundary unless c=0. PASS.
- k0shoot2.py: scan of k=0 solutions from the horizon: every non-CCLP solution has a non-zero log slope or collapses (consistent with the proof).

## 2026-12-23 13:20 — first complete draft of solution.md and README.md
- check_rigidity.py PASS: Green identity for the linearised operator with explicit boundary form (a!=b), affine modes, boundary terms O(1/rho) for log-free W.
- Simplification found while writing: Dirichlet problem for L(d_t) on t-intervals of any length is uniquely solvable by the sum of squares (used in the holomorphic extension step).
- Convergence proof of the deformed series made elementary: norm sum |c_k| R^k (R>1) on Legendre coefficients is submultiplicative and derivatives cost O(k).
- Elementary proof of the resonance list at a=1/6: (24m-2Z-9)(8m+2Z-5)=45, Z=6m^2-k(k+1).

## 2026-12-23 13:23 — reproduction scripts in solution/code, run_all.py (10 s)
- PASS: check_domain, check_linear, check_rigidity, check_k0, check_k0_boundary, check_exceptional, check_horizon (exact, incl. F^2 coefficient), check_horizon_symbolic, check_5d (residuals 1e-11, 1e-17, 1e-23 at orders 6, 10, 14), check_functional, check_obstruction.
- New: the Euler-Lagrange identity delta S/delta g = E[g] is verified exactly at random rational 8-jets (not only numerically).
- Correction: the obstruction density is 405/8-54=-27/8 per d log y1 d log y2 when det psi=(1/2)(y1y2)^-3 is included (earlier note 405/4-108=-27/4 omitted this factor). Same sign.

## 2026-12-23 13:50 — twisted form of the field equation, Fuchsian system at the AdS5 end; plan for a global existence theorem
- Theorem 5: statement and proof corrected (variations of (a,b) are also perturbations; kernel = tangent space of the CCLP family).
- check_twisted.py PASS: with nu=1/X_1, eta=X_2/X_1, g=X_1 ghat, E=-nu^3[nu d_nu^2(nu B11)+2 nu d_nu d_eta B12+d_eta^2 B22], exact at random rational jets (a!=b).
- check_fuchs.py PASS: first-order system for even variables e=(W,h11,Psi,Y) and odd variables o=d_nu e: nu d_nu o_i = R_i, with R_i regular at nu=0.
- Observation (hand): with y=sqrt(nu), õ=y o: d_y e=2õ, d_y õ=õ/y+2R; the integral kernel (y/y')<=1, so the singular term is harmless and a Cauchy-Kovalevskaya / majorant argument in the deformation parameter eps reaches infinity.
- Plan: (1) Theorem E: at a=b=a_k0 the solutions g_{s,eps} exist up to infinity for small eps, are AlAdS5, no CTC. (2) complete local classification at a=b=1/6 (Prop. 3.2 works for any smooth background). (3) sharpness of the exceptional set.
- Ideas examined and rejected for full nonlinear uniqueness at exceptional parameters: weight-0 local multipliers (short-wave obstruction); weight w>0 identities (L(nu) has zeros on Re nu=-w/2 for suitable (a,k)); projective-shift multiplier (k=0 and large k have opposite signs); continuity in (a,b) (weak horizons exist); on-shell value of S.

## 2026-12-23 14:10 — new exact inputs for Theorem 4 (dense set) and Theorem 8 (global AlAdS5 black holes)
- check_fuchs.py (rewritten) PASS: explicit first-order system in y=sqrt(nu), equivalent to E[g]=0 (exact, a!=b); derivative count of R_1..R_4 = 0,2,4,6 (level argument); CCLP is the exact background.
- check_infinity.py PASS (1 min): general series solution at nu=0 with 8 free functions and logs: R->-6h0, lambda1->-6h0^2, omega_i=(h0^2/8)(1,eta)/nu, g_ij=O(1/nu) (nu^-2 and nu^-1 log cancel), A_i=O(1), dnu^2/(4nu^2): every solution that reaches nu=0 is asymptotically locally AdS5.
- check_ctc.py PASS: CCLP a=b: g_sigma sigma numerator has only positive coefficients in (rho,b,s), a=1/(1+b): no CTC, also in the limit rho->infinity (a s/4>0).
- check_resonance_curve.py PASS: the resonance curve is irreducible (conic determinant (a-1)(2a+1)(3a+1)/3, square only for a=1,-4/5), >=3 points at infinity or genus 1 => finitely many resonances for each a (Siegel). (My hand value a=-2 was wrong, script gives -4/5; irrelevant for 0<a<1.)
- Consequence: Theorem 4 holds for every a that has a resonance (m,k) with a k^2<m^2 (take the one with maximal m); these a are dense in (0,1).
- Remark: at a=1 (ungauged limit) all exponents are integers nu in {k-1,k,k+1,k+2}, consistent with the many multi-centre solutions of ungauged supergravity.

## 2026-12-23 14:52 — isolation theorem for all (a,b); complete local classification at all a_k; new numerics
- solution.md rewritten with Theorems 1(i)-(iii), 3 (dense set), 4 (every a in E_c), 8 (complete AlAdS5 exteriors). check_twisted.py: random.seed moved to __main__ (import bug).
- NEW (Theorem "CCLP is isolated", all (a,b)): with nu=1/rho=|x|^2, x in R^4, the linearised operator becomes a smooth elliptic operator on R^4 x S^2 with one cylindrical end (horizon):
  rho^4 E'[g_s]=P^=(1/2)X^^2-(2/3)(Y^-1)T(Y^-A)(Y^-1), Y^=(1/4)(|x|^2+s)Lap_{R^4}+(1/2)x.grad+1+A. E[g_s+U]=O(nu^4) for every U smooth at nu=0; the operator is of order 8 also at the corner nu=0, eta=+-1.
  With Theorem 5 (trivial kernel) this gives nonlinear isolation. check_isolation.py PASS (seeds 11,2,3).
- toric.py: S.inv converted an int constant term to float (1/1=1.0); now Fraction. Found because an exact zero came out as 5e-17.
- NEW: all resonances at a_k (m=1): check_resonances_m1.py PASS. a_k irrational: elimination gives m^2(m+1)(m-1)^2[(K^2-4)(3m^3-9m^2-4m+16)+4(m-3)(m^2-4)], no further integer zeros; rational only k=2 (1/6), k=17 (1/361) for k<=10^6, done by factorisation. => Theorem 1(iii) holds at all these a_k.
- Numerics at a=b=1/6, eps-expansion integrated to infinity with the first-order system (work/glob): two runs (rho0=.03,.04) agree to 1e-7 for j<=30, 2e-5 at j=36, noise beyond j=37 (discarded). Radius of convergence eps_c=0.1846 s for both signs. A'' never 0 for 0<|eps|<eps_c.
- First scan of all directions (s,eps) at a=b=1/6 (work/scan, Pade in rho and z): |eps|>eps_c s: f diverges at finite rho on the equator (eps<0) or on the axis (eps>0), or the axis runs into a singular point (det->infinity, F=24rho/f diverges like a logarithm).
- Precision: the horizon recursion loses about 2.9 digits per order for k=2 (5.5 for k=3) -> first n=180 run with 1800 bits was useless, repeated with more bits.
- hseries.py: general-parity series engine, agrees with the old one to 1e-171 (n<=20).

## 2026-12-23 15:32 — solution.md extended (isolation, Lemma 7.1), README rewritten, clean numerics scripts; k=4 rescan running
- solution.md: new Sec. 5.2 (Lemma 5.3, spaces, (5.8), (5.9)), Sec. 7.2 (Lemma 7.1 with eq. (7.0)), Theorem 1(iii)/5(b)/8(2) updated. README.md rewritten. Backup of the previous text: work/sol_backup_1453.md.
- run_all.py: 18 checks, ALL PASS (15:10 UTC, 80 s).
- New scripts in solution/code: hseries.py, eps_seed.py, eps_integrate.py, eps_table.py, scan_series.py, scan_events.py, run_numerics.py (pipeline for numerical result 9).
- Scan k=2 (72 directions (cos th, 0.25 sin th)): reaches infinity iff s>0 and |eps/s|<=0.175 (next direction 0.2098 does not). Otherwise f->infinity at finite rho, or det D^2g->infinity on an axis with a corner number -rho_* J'/a between 14 and 87 (must be 1 at a smooth corner).
- Scan k=3 (25 directions): reaches infinity for eps/s<=0.1535; eps/s>=0.2 ... s=0: det D^2g->0 on the axis eta=1; s<0: f->infinity on eta=1.
- Scan k=4: rays eta=1,0,-1 are not enough (for eps<0, s>=0 no event there, but f->infinity on eta=0.5). P_4 has its minimum at eta^2=3/7. scan_series.py now uses rays through all critical points of P_k; k=4 scan restarted 15:24 (3 processes).
- Opened 1306.2517 (LaTeX), Sec. 7.1.1: uniqueness for R x U(1)^2 supersymmetric AdS5 black holes is stated there as an open problem.
- Running: seeds for the eps-expansion (k=2: J=36, k=3,4: J=24).

## 2026-12-23 16:02 — referees started; scan of all horizon data extended to higher resonances
- 15:33: two independent referee agents started (Sections 2-5; Sections 6-9). Scratch: work/ref_A, work/ref_B.
- eps-expansion at infinity (clean scripts): k=2 (J=36), k=3, k=4 (J=24): two runs (rho0=.04,.03) agree per order to 3e-5 (k=2, j=36), 5e-8 (k=3), 2e-8 (k=4). Tables data/boundary_k{2,3,4}.csv.
- Independent cross-check of A(eta)=W(infinity): Pade continuation of the horizon series vs eps-expansion: k=2, eps=+-0.1: differences <=9e-7; k=3, eps=0.1: <=3.3e-6.
- Pade in eps at infinity: k=3 threshold |eps|/s~0.185 (first at eta=-+0.447), k=4: +0.16 (eta=0) and about -0.27 (eta between 0.5 and 0.8).
- Old k=4 scan on rays eta=1,0.6547,0: near the threshold and for eps<0 the critical ray is near eta=0.5, not at the critical point of P_4. scan_series.py/scan_events.py rewritten (9-17 rays, 2 percent agreement criterion, corner number, values at infinity).
- hseries.py: resonances (m,k) with m>=2 and a!=b (engine). New check_resonances_m.py: exact elimination for all 432 exceptional a with m<=12,k<=24,ak^2<m^2: exactly one resonance each (46 s).
- (m,k)=(2,1), a=0.31306823: 25 directions: regular up to infinity only for eps/s^2<=0.028, all others f->infinity on the axis eta=1.
- a!=b: at (a,b)=(0.196032,0.140476) on E_2 the formal series has geometric growth (2.87 per order in the norm R=1, 11.5 for R=2, 75 for R=4) up to n=44: no sign of small-divisor divergence (series_aneb.py).
- Queue of 9 scans running (work/scan2/queue.sh).

## 2026-12-23 16:35
- Scan (m,k)=(1,3) finished 16:03 (see data/scan_m1k3.csv), (1,4) finished 16:26. Exact elimination: 815 parameters a=b with a resonance m<=12,k<=24, each with exactly one resonance besides (1,0); 432 fulfil a k^2<m^2 (check_resonances_m.py, variant work/m2/crm_all.py).
- Exact separable linear modes on CCLP for every resonance (check_linear.py, (8.7)); a!=b horizon check (check_aneb_horizon.py); exceptional curves data (exceptional_curves.py). matplotlib installed with pip --user for the figure.
- Referee A (independent agent, own code, Sections 2-5) finished: no fatal error; 4 fixable gaps (linear perturbations not tangent to families; quotient CCLP/Gamma; FG log statement can be proved in our variables; uniformity in (a,b)), 13 minor points. Report: work/ref_A/report.md. To be worked in.
- Referee B (Sections 6-9) still running; interim: Prop. 7(c) "exact terms contribute 0" needs naturality. Testing whether D_loc<0 is possible for compactly supported perturbations (work/dloc): second variation at H2xH2 is negative for low frequencies (alpha+beta<2/3, spectrum starts at 1/2); radial potentials: min ratio cubic/quadratic so far -0.88 (needs < -1).

## 2026-12-23 16:55
- Referee B (independent agent, own code, Sections 6, 7, 8.1-8.4, 9) finished: no fatal error; 3 gaps (7(c): no metric with D<0 shown; Sec. 7.3 "not CCLP" isometry argument incomplete; Theorem 6: coverage of the exterior), formula (9.2) false as printed unless Hess, Delta, vartheta are defined suitably; 8 minor points. Report: work/ref_B/report.md.
- Referee B found an explicit smooth strictly convex psi on R^2 with D_loc<0 (psi=exp(u(y1)+u(y2)), D_loc=-(27/8)L^2+O(L)). My own searches (periodic K<=5, radial, thin-shell limit; work/dloc/) only reached ratio -0.88: they missed it because psi has to grow outside. Search stopped. Prop. 7(c) will be restated with this potential.
- Started check_nolog.py: symbolic proof that vanishing boundary field strength excludes logarithms (replaces the quoted Fefferman-Graham statement, referee A issue 3). Psi_0=s^2 Dl confirmed symbolically.

## 2026-12-23 17:02
- check_nolog.py finished: PASS (25 s, a!=b, all free functions symbolic). With the boundary field strength zero (Psi_0=Omega_0=0 at rho=infinity) no logarithms occur, so (5.4) follows from (R3) without quoting a Fefferman-Graham theorem.
- check_notcclp.py: F^2=3R_5+60 (l=1) as a scalar invariant; its first variation along the exact modes on the near-horizon geometry is non-zero at every resonance in the cone, constant on the horizon only for a=b. So the solutions g_{s,eps}, eps!=0, are not isometric to CCLP.
- check_obstruction.py rewritten: exact constant -27/8 for the potential of referee B, scaling and quadrature (h^2 D_loc/e = 318.684 (L=20), 16.088 (24), -175.710 (26), -394.508 (28), -913.104 (32), -1539.700 (36), -3116.892 (44)).
- check_functional.py: formula (9.2) now with explicitly defined Hess, Delta_*, vartheta: pointwise 1e-15, integrated <=4.6e-9.
- check_linear.py and check_isolation.py strengthened to polynomial degree 8 in rho and eta (64 s, 16 s): PASS.
- Abstract pages opened for the citations in Sec. 11: 1306.2517, hep-th/0401042, hep-th/0506029, hep-th/0611351, 1711.08292, 1711.10483, 1809.02149, 1903.00021, hep-th/0304064, 2210.02473.
- All referee points (A1-A17, B1-B12) worked into patch scripts work/edit/e1..e5.py -> work/edit/new.md; proof-reading before installation.
- Scan queue: (1,2) finished 16:59 (NP=4), (2,3) running; upper-branch parameters (1,3) a=0.3506, (1,4) a=0.1863 running with NP=2 (queue2b.sh).

## 2026-12-23 17:35
- NEW RESULT (Prop. 3.3, Cor. 3.4, Theorem 1(i)): every C^infinity horizon of a timelike toric supersymmetric solution is real-analytic. Proof: W(t) extends to strips |Im t|<Theta of any width near the horizon (Sec. 3.4(d)); W(t+2 pi i) solves the same autonomous equation and has the same Taylor coefficients (Phragmen-Lindeloef), so it equals W by the strong uniqueness statement Prop. 3.2; hence W is single-valued and holomorphic in rho=e^t.
- Consequence: the case A^2=B^2 of the uniqueness theorems of LO (2105.08542), LNO (2208.00896) and O26 (2612.21238), proved there for analytic horizons only, holds for C^infinity horizons. LO: "The status of this assumption therefore remains unclear"; O26 (abstract and Theorem 1) still assumes analyticity. Elementary ODE proof in Sec. 6(a); check_smooth.py PASS (3 s).
- First version of check_smooth.py was killed (memory, symbolic E[g]); replaced by exact Taylor arithmetic (toric.py).
- scan_events.py rewritten: explicit exclusion rules (f->inf, det G->inf, or det G->0 on an axis with non-integer corner number p), 'undecided' if approximants disagree; chi_0(eta)/s at infinity added. scan_series.py: lists of directions, dW/deta on the axes stored.
- queue3.sh running: extra small amplitudes, corner numbers for (1,2), higher orders for doubtful directions.

## 2026-12-23 17:50 UTC
- Installed the revised solution.md at 17:38 (Prop. 3.3: C^inf horizons are analytic; Corollary for LO/LNO/O26; Thm 6 restructured; Lemma 8.4). Third independent referee pass started 17:39 (report: work/ref_C/report.md).
- code/check_resolvent.py: numerical test of the resolvent bound (3.4): constants 15-51 on the best line in [tau,tau+1] for tau up to 32, 2e2-2e4 on the worst line. PASS.
- Corner numbers for (m,k)=(1,2), a=1/6 (scan2/m1k2pq): along the arc of directions where det G->0 comes first p+q stays in (3.38,4.89); both p and q can be integers only at p+q=4, where p is about 56.3, not an integer. So the whole arc is excluded as a smooth exterior, not only the sampled directions (refined runs in progress).
- Idea tested: nonlocal multiplier V g (translation in nu of nu*d_nu^2(g/rho)), which reproduces the completed square (6.3) in the Calabi sector and has a non-negative short-wave limit. Quadratic form at CCLP (work/nonlocal/q1.py): positive for k=0,1 but NEGATIVE for larger k (a=1/6: k=2 -0.0034, k=3 -0.28, k=4 -0.43). Variant multipliers w -> rho(w_t - c w), c=1/2,1,3/2,2 (q2.py): negative from k=3 on for a=1/6. So these do not give uniqueness.

## 2026-12-23 18:18 UTC
- New: Prop. 3.5 / 8.5 (horizons of class C^k do not suffice; exponents p with arbitrarily large real part; complete AlAdS5 exteriors with C^k horizons for every a=b). Proof written (work/edit/e7.py, not yet installed), check code/check_sharp.py PASS (exponents a=b and a!=b; third-order nonlinear solution for p=5.7676; 5D metric changes by rho^(p-2); 7.2 million cone values c>0).
- New idea (work/nonlocal/signs*.py): sign pattern of the horizon series at exceptional a=b. For (m,k)=(1,2),(2,1),(2,2)x2,(2,3)x2,(3,2),(3,3)x2,(3,4)x2,(4,3),(4,5)x2 ALL Legendre coefficients of (-s)^i eps^j terms are >=0 (orders 20-48). It fails for (1,3) (from order 10), (1,4) (order 4) and when a k^2/m^2 is close to 1. If positivity can be proved, eps>0 is excluded for global AdS5 (P_k coefficient of W at infinity >0), and for odd k also eps<0 by reflection.

### 2026-12-23 18:31 UTC Referee C and installation
- Third independent referee (report: work/ref_C/report.md): no error in a theorem; four gaps: B1 (Prop. 7(c): "this route cannot prove uniqueness" does not follow, because the metrics built there have R>0, i.e. f<0, somewhere), B2 (reflection remark needs a horizon component mapped to itself), B3 (Theorem 6(b) Step 0: lines ending at another horizon), B4 (hypotheses |x|->infinity, f bounded missing in a parenthesis of Theorem 2). All repaired in the text (work/edit/e8.py), claim of Prop. 7(c) weakened accordingly.
- check_obstruction.py extended: psi_h*w >= 1.02 on all quadrature grids (L=20..44), i.e. R<0 before the cut-off; PASS, 9 s.
- Installed solution.md (100 kB) with Theorem 1(v), Prop. 3.5, Prop. 8.5 (C^k horizons) and the corrections.
- Positivity idea: run signs6.py. In Kaehler coordinates (r,eta_0) with s=0,1 and eps<0 all Legendre coefficients of rho/r, Phi, -rho R, F=log(det/det0), -rho^2 lambda_1 are >=0 up to order 24-30 for every tested resonance that is the UPPER root (Y0>m): (2,1),(2,2)a,(2,3)a,(3,2),(3,3)a,(3,4)a,(4,3),(4,5)a; it fails for the lower roots (Y0<m), first at order 6-20.

### 2026-12-23 19:02 UTC Positivity: partial Legendre frame
- High-order checks: for all tested parameters with Y0=m^2-ak(k+1)>1, s=1, eps=0.02,0.3,5 all Legendre coefficients of W-W_s as series in x=rho/(1+rho) are >=0 up to order 64 (work/nonlocal/high.py, high64.txt; solution/code/check_positivity.py).
- Structural: positivity also holds for arbitrary non-negative data on modes with Y>=1 (gen.py, gen2.py: 60 random tests).
- New idea: coordinates (rho,eta0) (Legendre transform only in y^2; rho=moment map of the U(1) of the SU(2)xU(1) background, eta0 = complex coordinate on CP^1). The field equation becomes SO(3)-covariant: with w, X=-A w, T=1+w_tt+w_t, XX=1+X, l=log(T/XX), zh=l-w-w_t, zeta=zh_t.
  First attempt (cov.py) used the wrong measure (dt d eta0 instead of XX dt d eta0 = dt d eta): the series disagrees with the original one (cmp.py). Corrected Lagrangian: XX pi^2+e^{-l}(T0 zeta^2/3+zeta^3/9), 2 XX pi = d(e^{-l}zeta)+(2/3)e^{-l}zeta^2+A zh-T0 X, T0=1+2a.
  By hand the field equation is then equivalent to a first-order system in t whose right-hand sides have only non-negative coefficients (=> positivity by induction for the largest root). To be verified now.

### 2026-12-23 19:23 UTC Positivity theorem: proof found (to be written up and refereed)
- cov5.py: corrected first-order system (9 unknowns w,V,Zh,zeta,Pi,Xi1,Y,q,N) reproduces the original series W(rho,+-1) to 1e-146 for (m,k)=(2,1),(2,2),(3,3),(1,2), s=0,+-1. work/pos/t1.py: for random potentials (no equation used) the Euler-Lagrange expression of the covariant frame equals rho^3*XX*E[g] to 25 digits.
- All right-hand sides have only non-negative coefficients (also on the CCLP background for every s, with factors 1/F, F=1+s rho>0). det(n-M_l)=2(n+1)c(n,l) (lemD.py): largest eigenvalue of the linear part on P_l = largest zero p_l of c(.,l;a). For m=p_k, m>=2: p_l<jm for l<=jk, j>=2. So the eps^j-coefficients solve linear ODEs with a Metzler matrix, a non-negative source and decay faster than any homogeneous solution => they are >=0. So eps>0 => all Legendre coefficients of all nine functions are >=0, for all rho (propagation by Picard iteration in the norm sum|c_l|R^l).
- Consequences for eps>0: Pi=-Psi has d Pi>=0 and Pi_k>0, but global AdS5 needs Pi->0 at infinity. Corners: zeta(rho,1)>=0 contradicts the geometry if |Gamma|a<1. Second horizon on the axis: X(rho,1)>=0 gives a2+gamma b2>=1, Pi(rho,1)>=0 then needs 3(1-2a2+b2)<=(1-b2)^2, impossible in D since kappa^2=-b(1-b)^2(b^2-11b+64)(b^3+5b^2+32b+16)/1296 on 6a=2+5b-b^2. So eps<=0; for odd k also eps>=0 by reflection => CCLP. No topological assumption is needed.
- queue3 duplicate m1k4 job killed; events of m1k3, m1k3u evaluated (19:11).

### 2026-12-23 19:39 UTC Theorem 9 written and installed (solution.md Sec. 10, 125 kB)
- New scripts in solution/code: mpjets.py, possys.py, check_covariant.py (PASS, 13 s), check_second_component.py (PASS, 5 s), check_upper_roots.py (PASS, 39 s), check_positivity.py (rewritten, PASS; old version in work/edit/check_positivity.old.py).
- Second cone: functions f with f(i sigma) having non-negative Taylor coefficients at eta0=0; -A=a d_sigma(1+sigma^2)d_sigma preserves it, and -P_k(i sigma)>=0 for k=2 mod 4 => eps<0 excluded for k=2 mod 4 if there are no fixed points and only one component.
- 209 maximal resonances with m<=12, k<=24 (102 with k odd, 51 with k=2 mod 4); q irreducible mod 13 for (m,k)=(2,5) mod 13 and 9 other classes => dense set of parameters with exactly one resonance.
- Tried to extend to non-maximal resonances with Y0>1: w,V,X>=0 in low orders for small m, but false for (5,6), a=0.4928, already at second order (low.py, low2.py). Not pursued. For a!=b the coefficients of eps^j are not polynomials, so exponents > jm occur; not pursued.
- Running: scan2/queue7.sh (higher orders for the undecided directions of the scan).

### 2026-12-23 20:00 UTC Theorem 9 strengthened (new10.md installed)
- New check code/check_monotone.py: fields Pi, zeta, dV, X at finite eps from the independent series (hseries.py), Pade to rho=infinity. (2,1) eps=.02, (2,2) eps=.01, (3,2) eps=.002, (2,3) eps=.02: all Legendre coefficients >=0 and Pi_l increasing; Pi_k(inf)=0.544, 0.187, 0.585, 0.344. Controls (2,2) lower root and (1,2): signs fail, as expected. PASS (64 s).
- Case k=2 mod 4, eps<0: positivity in the cone C_E is local at eta=0, so it can be followed along the central ray only, past corners at the axes. End of the ray at finite rho: corner/horizon => d eta/d eta0 = 1/(a rho G^{22}) -> 0, contradicts X>=0; axis {X_1=rho_e}: zeta -> -(1/alpha-dependent) = (1-alpha/a) rho_e/u -> -infinity for alpha>=1>a, contradicts zeta>=0. At infinity Pi(rho,0) -> 0 independent of the origin of rho (checked numerically, check_second_component.py parts 3,4). => Theorem 9(b) now for all k not divisible by 4, any number of components/fixed points, S^3 section.
- For S^3/Gamma with k=2 mod 4 the limit at infinity is a'-a = a(1/kappa-1) >= 0, no contradiction if kappa=alpha1+alpha2<1; so S^3 sections only.
- Examined again k=0 mod 4, eps<0: no cone of the type "monomials in linear forms on the complexified sphere, closed under products and -Laplacian" contains -P_k (checked for u,v,z generators and for all null forms). Stays open.

### 2026-12-23 20:07 UTC README.md rewritten (Theorems 1-9, open cases, sources, limitations)
- Referee D (Section 10, Props 3.5, 8.5) started 20:01 UTC in work/ref_D. Scans: queue7 (higher orders), queue8 ((m,k)=(2,4), a=0.0507, smallest open case with 4|k).

### 2026-12-23 21:05 UTC Referee D finished (Section 10, Props 3.5, 8.5); exploration of k=0 mod 4, eps<0
- Referee D (work/ref_D/report.md): no fatal error, no counterexample. F1 (gap, closable): Pi->0 at infinity used (8.6)/Lemma 8.4 without deriving their hypotheses from (R3); the referee gives a half-page closing argument (term-by-term FG expansion of the moment maps, no logarithms). F2 (statement): Theorem 9 needs V timelike in the WHOLE exterior, must be said. 11 minor points (M1-M11). Both to be worked in (e11.py).
- Exploration 19:40-20:55 (work/sixth): (1,2), a=1/6: exact rational series to order 16; no closed form; Perron-Frobenius excludes a cooperative formulation (p_2=2.09>2 at second order). For eps<0 all fields have definite signs in the cone C_E to order 16, no mechanism known.
- eps<0 in the frame of the full Kaehler potential (slices rho*exp(V)): for (2,1),(2,2),(2,3),(2,4),(3,2)...(12,14) all coefficients of u,p,q,z,Phi-1,... are >=0 (orders 3-8; (2,4) to order 20), BUT it fails for (15,20),(20,25),(30,45),(20,60) at second/third order. So it is not structural in this frame. In slices rho*exp(cV) with c>=3 it holds in all tested cases, but these slices turn around at Phi=c/(c-1).
- Lens spaces: Theorem 9(b) for k=2 mod 4 extends to S^3/Gamma, |Gamma|<1/a: axis end needs only j a<1 (j=divisibility of m1+m2 in the lattice, j<=|Gamma|); at infinity Pi(rho,.) -> const independent of eta, so use the coefficient of sigma^k of Pi (positive, non-decreasing, must tend to 0). To be written up.

### 2026-12-23 21:25 UTC Referee D worked in (new11.md installed)
- F1 closed: new Lemma 8.4a (AdS5 end in moment-map coordinates), check_end.py (PASS). F2: Theorem 9 now states that V is timelike in the whole exterior. M1-M11 done (notation, l>=2 in Prop 8.5, closedness in Lemma 10.5, ...).
- Theorem 9 extended uniformly to sections S^3/Gamma with |Gamma|<1/a: axis end of the central ray m1+m2=-j m', z->1-ja>0; infinity: K=d K~, rho=d rho~+delta, Pi->a(d-1) constant, so the coefficient of sigma^k of Pi must tend to 0 (10.23), contradiction to monotonicity.
- Nonlinearity test (nl.py, nl2.py): relative size of the nonlinear terms of rho/G11 is O(1) for all m (planar second-order coefficient 1.3 ... 2 for m up to 60), so no perturbative proof for the other sign of eps.

## 2026-12-23 22:20 UTC — open sign eps<0 (k=0 mod 4): cones exhausted, large-(m,k) limit; scans completed
*Goal:* remove the restriction "k not divisible by 4" in Theorem 9(b), i.e. exclude eps<0 for 4|k. Nothing of this entry is claimed in solution.md.
- Evaluation at the crest c=cos(pi(2i+1)/k) as positive functional for -P_k (work/seventh/evcone.py): >=0 on all random products up to order 4, but fails at higher order, because P_k'(c)!=0 (e.g. -Delta(g^n)(c)<0 for k=4, n>=10). Rejected.
- General argument why no cone of the types used can contain -P_k for 4|k: Taylor-type cones closed under -Delta are generated by products of (n.N_i), N_i null vectors with N_i.N_j<=0, i.e. future null vectors of a real form R^{2,1}; the zonal functions in such a cone are the positive multiples of i^k P_k (=+P_k for 4|k).
- Large m, one complex wave (work/seventh/amp.py, amp2.py): the leading amplitude equation has the exact solution v=W, w=W exp(-c W), c=(1+3beta/2)/(sqrt a+3beta/2), i.e. V=1+W/(1-cW) (normalised), all coefficients of the tree function. This explains why the D-frame coefficients change sign for large m (c>1 for a<1).
- True solutions are superpositions (P_k near the pole is a J_0 wave), and products of waves with different directions are not resonant: at s=0 the second-order coefficient at the pole relative to the square of the first one is 1.11 (2,4), 1.04 (4,8), 0.87 (8,16), 0.68 (16,32), 0.50 (32,64); 1.05, .89, .70, .53, .39 for (4,4)...(64,64), i.e. ~3-4 k^{-1/2} (work/seventh/lin.py). So near the horizon the solution becomes linear for m->infinity and V=rho/G_11 changes sign for either sign of eps.
- But for s>0 the same ratio at rho=infinity stays of order one: 4.23 (2,4), 2.26 (4,4), 2.01 (4,8), 1.53 (8,8), 1.48 (8,16), about 1.3-1.5 at m=16 (work/eighth/r2.py, second order in eps, all l, Pade in rho/(1+rho)). Reason: binom(4m,2m)/binom(2m,m)^2 ~ (pi m/2)^{1/2} compensates k^{-1/2}. So for eps^{-1} s^m ~ binom(2m,m) k^2 the problem stays nonlinear for m->infinity, and no perturbative proof for large m results. Given up.
- Scan sets completed: (2,4), a=0.0507 (the smallest case left open by Theorem 9): 48 directions, regular for -0.0448<=eps/s^2<=0.0133 with a non-round boundary, all others f->infinity (for eps<0 on the critical ray eta=0.6547 of P_4). Six older (1,2) directions recomputed (they lacked dW/deta on the axes); single directions of the older sets are being recomputed with the final version of scan_series.py (work/scan2/redo_wp.py), so that data and code agree.
- run_numerics.py: table RUNS now lists exactly the runs made. fig_fate.py: figure figures/fate_a16.png.

## 2026-12-23 22:57 UTC — referee E finished; symbolic proof of the basic computation; two small new statements; new14.md and README.md installed
- Referee E (work/ref_E/report.md; Lemma 8.4a, §10.4, §10.5(b), Theorem 9, logic of §8.5): no error in a theorem. F1 = gap before (10.22): a symmetric cone gives only x1~ -> lambda x2~; lambda=1 follows from g=1/2 x~ log x~+analytic and evenness (closed). F2-F8 wording/cross-references (all worked in, e14.py). In Sec. 8.5 "chi_0=s" was wrong if read literally (s at the horizon versus s at infinity); the code tests that chi_0 is constant, which is right.
- New code/check_main_symbolic.py: E[g_s]=0, (5.1) and (1.1) proved symbolically from the definition (2.1), arbitrary W and q, 1 s, sympy only. Three mutations of the formulas are detected.
- New Lemma 7.2 (code/check_flux.py): L_2[log Delta-(a-b)eta/2] = -(4/3)(a-b)[3/4(a-b)^2+((a+b)/2-1)^2]G', hence (a-b) int G q' deta=0 on ker L_2: no obstruction for the rotation one-form at first order for a!=b.
- New in Theorem 3: rational a with 12(1+2a) not a rational square are not exceptional (e.g. 1/2,1/3,1/4,1/5). Brute force control for all 484 such a with denominator<=40, m<=40 (work/ninth/rat.py).
- code/exceptional_dense.py: 60 random squares of side .02 in D all meet some E_N, N<=7; 40 of side .002 with N<=35: the exceptional set is probably dense in D (said so in Sec. 12).
- arXiv search repeated (work/ninth/lit.py): nothing new.
- Existence of analytic non-CCLP solutions for a!=b considered again: small divisors |n-p_l| plus loss of derivatives near l~n/sqrt(a) => KAM-type problem for a quasilinear system of order 8; not attempted. (For a=b the Diophantine condition is automatic by Liouville.)
- Started: scan at one exceptional point with a!=b, (a,b)=(0.253252,0.103252) in E_2, a-b=0.15 (code/scan_series_ab.py, 64 orders, L=300, 3000 bits; 745 s per direction). First direction eps/s=0.1: det G->inf at eta=-1, rho=18.563, approximants agree to 9e-17.

### 2026-12-23 23:05 UTC — Lemma 7.3 (converse of Lemma 2.1) added; new15.md installed
- Lemma 7.3: for every (a,b) in D and every solution W in rho*C^inf of (2.1) the 5D horizon is C^inf: the only possible singular term X(eta) drho^2/rho satisfies, by the rho-rho component of the linearised Einstein equation and scaling, a 2nd-order ODE O X=0 whose only smooth solution is const*g_{v rho}, a shift of y_h. Re-derived by hand twice; consistent with (7.7) (a=b, symbolic) and with check_aneb_horizon.py (1e-85). So smooth horizons with parameters (a,b) <-> solutions W in rho*C^inf of (2.1), exactly.
- run_all.py: check_flux added. Background: redo_wp.py (m1k4u), a!=b scan (ab/d15).
- New idea to examine: for even k the local solution near H_1 is invariant under the exchange of the rotation planes; by analyticity this extends to the whole exterior, and since there is one asymptotic end the fixed ray must end at infinity. This would remove |Gamma|<1/a where the cone C_E is used.

### 2026-12-23 23:28 UTC — convex polygon lemma, Theorem 11, Theorem 9 for |Gamma|<2+1/a; new17.md and README installed
- Lemma 2.2: with the flat metric |dx|^2 (x moment maps) the completed orbit space is a complete length space that is locally isometric to convex planar sets; shortest curves are straight, so x is injective with closed convex image. Hence: Q simply connected, one symplectic chart, polygon in the quadrant, normals mu m1~+nu m2~ with mu,nu>=1. LNO (Sec. 2.3) assume the single chart and "expect that it is possible" to prove it. The old Lemma 10.5 (rays) and the paragraph "the ray does not end" are no longer needed.
- Prop. 10.7 / Theorem 11(b): if a=b and all resonances have even k (e.g. 1/6), g is even near H_1, by analyticity the polygon is symmetric and the exchange of the rotation planes is an isometry; m_1=mu1 m1~+mu2 m2~, |Gamma|=|mu1^2-mu2^2|. For an S^3 section the polygon is the quadrant: no bubbles, no other horizons. |Gamma| odd or divisible by 8.
- Prop. 10.6 extended from |Gamma|<1/a to |Gamma|<2+1/a: gamma>=(1+|Gamma'|)/|Gamma| from the polygon; second horizon excluded because in D always 54a'<18+33b'-b'^2 or a'<3 sqrt(b')-1-b' (kappa^2<0 on the curve a'=max of the two; exact factorisations, work/tenth/ineq.py, now in code/check_second_component.py).
- Theorem 9(b): for even k the sign i^k eps>0 is excluded for every Gamma (central ray lies in the interior of the polygon).
- Tried without success: corners with |Gamma|>=2+1/a by the signs of the other fields (work/tenth/corner9.py: for 0<gamma<1-A0 all nine fields are positive at the corner).
- Scripts changed: check_second_component.py, check_covariant.py, check_end.py (labels); all PASS.

## 2026-12-24 00:15 UTC
- Referee F (independent model run, own code, report `work/ref_F/report.md`) on the new parts (Lemmas 2.2, 7.2, 7.3, Prop. 10.6 for |Gamma|<2+1/a, Prop. 10.7, Theorem 11, §10.5, rational a): no error in a proof. One FALSE sentence in §1 (last parenthesis of "What stays open": bubbles are excluded by Theorem 11 only for S³ sections of H_1), four over-claims (Theorem 9 last paragraph needs |Gamma|<1/a or S³ at infinity; README row Theorem 11; remark after Lemma 2.2 on LNO's gensymp; two sentences after Lemma 7.3) and one missing reference (Prop. 10.7 needs Prop. 3.2/3.3 for C^infinity horizons). To be repaired in e18.py.
- redo_wp finished: table regenerated, identical to the installed one (487/86/395/6). Figure regenerated.
- a!=b scan: remaining 46 directions started 23:31 UTC (5 processes), end about 01:20 UTC.
- New idea tested (work/eleventh): non-maximal resonances. Signs of the coefficients for a=b, s=0: third branch (e.g. a=1/6) no clean pattern (w_{j,l}>=0 fails at j=5,l=0). SECOND branch (largest zero of g^-): with Q=Pi+(beta/2)zeta etc. the linear system is again cooperative and the kernel vector is >=0 (Q-part 0); quadratic terms: LP finds a completion with all quadratic coefficients >=0 at a=0.2 (lp2b.py, lp2s.py). On-shell multi-mode test (multi2.py): all coefficients of w at orders 2,3,4 are >=0 for 150 random mode sets each at a=0.1,...,0.6, whenever n_S>p_l. So a positive system for the second branch probably exists. Being pursued.
(Correction: the time stamp of the last entry should read 00:06 UTC.)

### 2026-12-24 00:40 UTC — second branch given up; main_theorem.md; undecided directions
- Second branch (resonances with m = second largest zero of c(.,k;a)): with Q=Pi+(beta/2)zeta the exact system in the variables (w,u=dw,V,l,P=dl,Q,X,Upsilon,q,n) is short, but terms with a negative sign (-kappa*(beta/2)*p*zeta, -(beta/2)T E p Au, kappa=beta-1) remain that no near-identity change of variables found so far removes to all orders. P=d(l) closes with non-negative coefficients for beta<=4/3 (a<=1/6) if 2(1+p)Q+(beta-2/3)p^2>=0. The condition p_l<jm needed for positivity holds only for (2,k), (3,k) with k<=8, (4,4),(4,5),(4,6),(5,5) in the range m<=6, k<=13 (work/eleventh/list2.py), so the gain would be small. Given up; nothing added to solution.md.
- New file solution/main_theorem.md: statement and proof of Theorem 2 in one piece (100 lines).
- The 6 undecided directions of Sec. 8.5, eleven approximants per ray (work/twelfth/und.py): for 5 of them (almost) all approximants show f->inf or det G->inf first on one ray (positions differ by ~10%), for (1,4), a=0.186, eps/s=0.1155 no ray shows a zero in more than one approximant (probably regular). Recomputation with higher order and more rays started (work/twelfth/hi.sh).
- scan_series.py: optional additional rays (environment variable RAYS).

## 2026-12-24 00:55 UTC — the a≠b direction scan at a−b=0.15 is invalid (discarded)

- Scan `scan_series_ab.py 3/20 0.35 0.365 64 300 3000 48 …` ((a,b)=(0.253252336,0.103252336) on ℰ_2, m=1) stopped and discarded.
- Reason: for ε/s=0.03 the evaluation showed a spurious zero of J at ρ=1438 although three Padé approximants agreed to 1e-8. Test with L=140, 200, 240, 300 (`work/twelfth/cmp.py`, `cmp2.py`): the coefficients W_n agree only up to n≈14–15; they differ by O(1) at n=16 and grow like 1e52 (n=24), 1e94 (n=30), 1e287 (n=50).
- Cause: truncation of the Taylor polynomials in η at degree L (singularity at η=−(a+b)/(a−b)=−2.377); the error is multiplied by about 1.05^L per order, so a larger L does not help. The indicator used so far (size of the last Legendre coefficients, 1e-38) does not show this error.
- Consequence: the preview line "First direction eps/s=0.1: det G->inf at eta=-1, rho=18.563, approximants agree to 9e-17" (entry of 22:57) must not be used. Nothing of this scan was in solution.md or README.md.
- The a=b scans use exact polynomials in η (degree k·n/m) and are not affected.
- The older run `series_aneb.py` (a−b=1/18, end of §7.3) uses the same representation; it is being repeated with L=140 and L=240 (`work/twelfth/aneb_cmp.py`).

## 2026-12-24 01:09 UTC — referee G on main_theorem.md; corrections; truncation test for §7.3

- §7.3 numbers (`series_aneb.py`, a−b=1/18): repeated with L=140 and L=240. L=240 reproduces all printed digits of the runs with L=190 (s=0, orders ≤44) and L=180 (s=1, orders ≤40) (only |W_44|_4 changes, 1.132e80 → 1.133e80). L=140 breaks down at n≈32–36. So the statement stands; a sentence on the truncation was added.
- `scan_series_ab.py`: new option FILT=Δ (Legendre coefficients of W_n with l>kn/m+Δ are dropped). At the failed point (a−b=0.15) this moves the breakdown from n≈16 to n≈24 (L=160) and n≈36 (L=240), i.e. now a larger L helps; n=64 with useful accuracy would need L≈500–600.
- Referee G (separate run, own code, 25 min; report `work/ref_G/report.md`): no error in the main theorem or in formulas (1)–(6). False or overclaimed sentences: "for (a,b)∈ℰ the horizon does not determine the solution" (proved only for a=b, ak²<m²; also in solution.md §1), "dense subset of ℰ" (dense on the diagonal only; also in README), "another dense set" for Theorem 9, "any width Θ" without smallness, determinant for N=2, T<3 not proved by `check_domain.py`, wrong attribution of (3) and of the ω formula to arXiv:2208.00896, undefined symbols, missing statement that no explicit a≠b is known to lie outside ℰ.
- Done: `main_theorem.md` rewritten; `solution.md` updated (work/edit/e19.py); README updated; `check_domain.py` now proves T<3; new `check_setting.py` (4D curvature check of (2.1); ω formula against CCLP; code from the referee) added to `run_all.py`. The U(1)² invariance of the Maxwell field is now derived, not assumed.

## 2026-12-24 01:42 UTC — scans extended; perfect-square form of the functional

- hi_f: direction (m,k)=(2,3), a=0.43583947, ε/s²=0.0133 repeated at order 200: all 11 approximants give f→∞ at η=1, ρ=7.3223 (relative differences 5e-5) before det G→∞ at 7.43 → excluded, no longer undecided (5 left).
- INSPIRE 01:15 UTC (`refersto:recid:2129528`): still 15 papers citing arXiv:2208.00896, nothing new.
- New small lemma (in `check_upper_roots.py`, item (6)): every resonance has m ≤ k+1. Sturm count: exactly 25 parameters 0<a<1 have a resonance (m,k) with k ≤ 4; 12 had been scanned; the other 13 are running (`work/twelfth/jobq.py all.jobs`, outputs in `work/scan3`).
- a≠b direction scan restarted at a point with better convergence: (a,b)=(0.36970241406829275553,0.26970241406829275553) on ℰ_3, (m,k)=(2,1); truncation test L=200/FILT=70 against L=280/FILT=90: agreement ≤1e-48 at n=40, ≤3e-18 at n=56, 1e-15…1e-2 at n=64. First two directions: ε/s²=0.0277 regular up to infinity, ε/s²=−0.0277 excluded (f→∞, η=−1, ρ=16.114).
- **New: perfect-square form of the functional (9.1).** For every constant vector K=c^i m_i put P(K)=c^iP_i, |K|²=G_ij c^i c^j, 𝒬_K=½R+(4/3)P(K)²/|K|². Then E[g] (the left-hand side of (2.1)) is exactly the Euler–Lagrange expression of ∫𝒬_K² d²X, for *every* K. Exact rational test at 3 random 8-jets (no symmetry) × 4 vectors K: `work/thirteenth/sq.py`, all equal. Reason: E is homogeneous of degree −3 in g; the terms of (9.1) of other degrees are null Lagrangians.
- Consequence (to be examined): every toric Kähler metric with 𝒬_K≡0 for one K solves the field equation.

## 2026-12-24 02:20 UTC — straight-line multiplier in the partially Legendre-transformed potential

- With H(μ,x)=g−X_2x, x=∂g/∂X_2, v=−H_xx, w=H_μμ, u=log(v/w), T[u]=u_xx+e^u(u_μμ+u_μ²/3) one has 𝒬_K=−T/(2v) (K=∂_1) and S=∫𝒬²d²X=¼∫T²/v dμdx; the constraint w_xx+v_μμ=0 is *linear* in (v,w).
- Multiplier H−H_0 (straight line to the reference solution): `work/fourteenth/conv.py, star.py, star2.py, star3.py, kr.py` (a=b, NH background, periodic in t): J=dS[w](w)>0 in 6400 random configurations and in 96 minimisations with X,Y≥0.1 (ratio to the quadratic form ≥0.135); but the high-frequency symbol shows that J can be negative where v>3v_0 or Y(1+1/X)>4Y_0. So it cannot be positive for all metrics.
- By hand, one-dimensional reductions (reference v_0=w_0=1): v=1, w=1/r(μ): S=¼∫r''², J=∫(r−½)r''²; w=1, v=e^{ℓ(x)}: J=¼∫v^{-2}(3−v)(ℓ_xx−(2/3)ℓ_x²)². In both cases the sign is decided exactly by the symbol. Next: is this true in two dimensions? If yes: uniqueness for all a=b under explicit pointwise bounds on the metric.
- Two-solution identity (convexity of S in the matrix G_ij for 𝒬_K≥0): S[G_0]−S[G*]=∫(𝒬_0−𝒬*)²+(8/3)𝒬*|K|_0²(p_0−p*)²+tr(N*DG_0D), D=∂²(g_0−g*); for CCLP with a=b M_0=(2/3)(a+1/3)ρ^{-1}|K|^{-4} c⊗c ≥0.

## 2026-12-24 02:35 UTC — local certificate for the straight-line multiplier (exact null spaces, SDP)

- `work/fifteenth/exact.py`, `flat2d.py`: S, −∫S_v, −∫S_w (local problem, x∈R¹ or R², O(2)-covariant) are, modulo divergences and the constraint, integrals of quadratic forms z^TQz in the weight-2 monomials (exact linear algebra over Q).
- `sdp2.py`, `sdp2d.py`: for fixed ratios α=v_0/v, β=w_0/w the Gram matrix −Q_S+αQ_v+βQ_w can be made positive semidefinite exactly in the region α≥1/3, 4β≥1+α given by the high-frequency symbol (1D and 2D).
- `sdp6.py`: one and the same (affine) certificate on the whole box α,β∈[1/c,c]: smallest eigenvalue .278 (c=1.1), .163 (c=1.3), .042 (c=1.5), .008 (c=1.55); symbol limit c=1.56.
- So for the local problem J≥0 for all metrics within a factor 1.5 of the reference, without any assumption on derivatives. Next: the full problem on S²×R with the CCLP reference (lower-order terms). Aim: uniqueness for every a=b under an explicit C⁰ bound.

## 2026-12-24 02:32 UTC — straight-line multiplier abandoned; CCLP is an absolute minimiser for a=b; one Killing field

(Correction: the two previous entries, headed 02:20 and 02:35, were written at about 02:08 and 02:17 UTC.)

- Full problem on S²×R with the CCLP/NH reference (`work/fifteenth/full.py`, `gridsdp.py`, `gridsdp2.py`): the pointwise certificate has margin 1/3 at the reference point, but on grids it becomes slightly negative (−.002 at c=1.2, −.007 at c=1.4) and with the exact kernel imposed it is infeasible. Reason found by hand: the boosted solutions X_M=(cosh c+sinh c·η)^(−2), Y=1 are exact solutions, J(X_M)=0, but the second derivative of S at X_M in the direction (h, X_M−1) does not vanish for all h; so J takes both signs arbitrarily close to CCLP for every pinching constant c>1. **The route "uniqueness for all a=b from the straight-line multiplier" does not work.** (Negative result; the 6400 random samples with J>0 did not see this direction.)
- Minimality of CCLP: 𝒬_K is convex in the matrix G_ij. `work/sixteenth/nk.py`: with P_i=−½∂^jG_ij, R=−∂^i∂^jG_ij the first variation is δS=∫M^{ij}δG_ij, N=GMG, E=−∂^k∂^lN_kl (checked: div div N_K=0 for CCLP, all (a,b)). For a=b, K=∂_1: N_c=(2/3)(a+1/3)ρ^(−3) X⊗X ≥0 and 𝒬_c>0; hence S[g]−S[g_c]≥0 for every toric Kähler metric g that agrees with CCLP outside a compact set, equality only for g=g_c. For a≠b no average over K gives N≥0 (LP margins −1.4e-5 … −0.038 at 8 points (a,b)), so the unconditional statement is restricted to a=b.
- `work/sixteenth/s1inv.py`: the perfect-square form does not need toric symmetry. For a Kähler surface with ONE holomorphic Killing field K with moment map μ, 𝒬=½R+(Δμ)²/(3|∇μ|²), the 4D equation ∇²(½∇²R+(2/3)Ric²−(1/3)R²)+∇_m(R^{mn}∂_nR)=0 is the Euler–Lagrange equation of ∫𝒬²dvol under variations of the Kähler potential invariant under K: exact rational test on 3 random non-toric 8-jets and 1 toric jet, ratio EL/E4D=1. In LeBrun form (w=1/|∇μ|², e^u=v/w): 𝒬=−(1/2v)(Δ₂u+e^u(u_μμ+u_μ²/3)).

## 2026-12-24 03:15 UTC — new: uniqueness without rotational symmetry (Theorem 12)

- Idea: near an analytic horizon whose near-horizon geometry is that of CCLP, a perturbation of order λ^n of the Kähler base is a homogeneous perturbation (weight n+1 under D=λ∂_λ) of the near-horizon base B_0≅C²∖{0}. By Dolbeault cohomology with weights it is a diffeomorphism plus a Kähler potential ψ in the kernel of the linearised equation; no toric symmetry is needed.
- a=b: eigenvalue of the linearised equation on ρ^{1+p}·(spin j, Hopf charge q): fitted exactly to 250 polynomials (`work/seventeenth/lin4.py, fit2.py, fit3.py`), then derived by hand: c=½{[y(y−1)−3μ²−Tν]²−(4T/3)(y−1)²(y+ν)−4μ²(y−a)²}, μ=a|q|, ν=a(j(j+1)−q²), y=p²−ν−μ². All zeros p² are real (proof by sign changes; numerically for j≤30, 93000 cases). Smoothness in Gaussian null coordinates forces p=n−2iqκ¹ with κ¹=−(a/2)√(3(1−a)/(1+3a))≠0, so charged modes never occur.
- Consequences: (i) a=b without resonance: the solution near H_1 is CCLP without assuming any rotational symmetry; (ii) by analytic dependence on (a,b) the same for (a,b) outside a set ℰ^♯ of measure zero; (iii) for every a=b the Hopf Killing field is automatic; (iv) global version. Analogue of Reall's Theorem 2 (hep-th/0211290, source opened) for BMPV. Assumptions: analytic horizon, near-horizon geometry of CCLP.
- Text: `work/edit/sec11.md`, inserted by `e20.py` as new §11 (old §§11,12 are now §§12,13). Scripts: `code/check_nosymmetry.py` (17 s, all PASS), `code/check_square.py` (75 s, all PASS), `code/check_minimum_ab.py` (77 s, all PASS).
- Not yet refereed; not yet installed in solution.md.

## 2026-12-24 03:52 UTC — referee H: Theorem 12 confirmed; near-horizon assumption removed; new: solutions with exactly one rotational symmetry

- Referee H (separate run of a language model, own code; `work/ref_H/report.md`): Theorem 12 (a),(b),(c) correct, no error in §11; (11.5) confirmed by an independent exact computation (29 cases). Corrections worked in: Prop. 7(d) as printed in §1 was **false** ("outside a compact set": an annulus separates horizon and infinity; counterexample S−S_c=−2.6e-4 at a=b=1/2, s=1) → "outside a compact subset of the interior of the orbit space", as proved in §9(e); "two rotational Killing fields" only locally; descent of K_0 to S³/Γ (average over Γ); hypotheses of (b) written out; comparison with Reall's theorem corrected; remark on the translation cut-off corrected.
- Literature check for Theorem 12 (arXiv API, INSPIRE citations of hep-th/0211290, 1306.2517-related, 1509.03469, 2111.00806, 2105.08542, 1610.08953, 1610.09949; 03:28-03:31 UTC): no uniqueness result for supersymmetric AdS5 black holes without rotational symmetry. Related and new to us: arXiv:2611.11495 (vacuum, Λ>0: finite transverse jet at a degenerate horizon determines the metric; "resonant" weights), arXiv:2606.27843 (D=11 horizons beyond the near-horizon limit), arXiv:2608.22509 (second rotational Killing field on horizons with vector multiplets).
- The assumption "near-horizon geometry of CCLP" in Theorem 12 is superfluous for sections with finite fundamental group: arXiv:1303.0853 + arXiv:1306.0017 + KLR (sources opened), stated as a theorem in the review arXiv:1306.2517. My sentence "near-horizon geometries with fewer symmetries are not classified" was wrong and is removed.
- solution.md updated (work/edit/new20.md).
- **New:** for a=b the first-order system (10.4)-(10.12) with 𝒜=aΔ on the round S² is exactly the supersymmetry equation for metrics with the Hopf Killing field only (`work/eighteenth/nt1.py`, exact, 4 random non-axisymmetric 8-jets). At a=1/6 the free coefficient can be any ψ in the 5-dimensional space of spherical harmonics of degree 2; exact series for a generic non-axisymmetric ψ (`nt2.py`): all compatibility conditions vanish identically, no logarithm, no flux. The 5D Einstein-Maxwell-Chern-Simons equations hold with residual 9e-6, 4e-12, 1e-18 at orders 4, 8, 12, ρ=1/50 (`nt3.py`, only metric and gauge potential used). So there are supersymmetric solutions with smooth horizon and exactly one rotational symmetry.
- Closed forms (exact at random jets, `nt4.py`, `nt5.py`, `nt7.py`): 24ρ/f=(2/3)(3−ζ)²/p−2(2+a+Π), 48ρ ω(K)=Φ+(2/9)(3−ζ)³/p²−(3−ζ)(2+a+Π)/p+1+a+a², p=1+∂𝔳, 𝒜Φ=𝔮. S²-covariant second-order system regular at infinity.

### 04:18 UTC (24 Dec) — Theorem 13 written (black holes with exactly one rotational symmetry); global check
- New §12 of solution.md (old §§12, 13 are now 13, 14); statement in §1. Installed `new21.md` as `solution/solution.md` (marked there as not refereed). Contents: Lemma 12.1 (Kähler bases with only the Hopf symmetry from a function w on I×S²; closed formulas for f, omega, g(K,K)), Lemma 12.2 (submultiplicative norm on functions on S²: Fourier-algebra norm), local solutions g_{s,psi}, psi in V_k (2k+1-dim.), horizon, *all* solutions with analytic horizon if (m,k) is the only resonance, second-order system (12.11)-(12.12) and continuation to infinity, boundary metric (12.14), all Killing fields.
- Correction to my notes: the determination of the Killing fields does not need the Killing algebra of the near-horizon geometry; the argument in Gaussian null coordinates (Step 2: components of the Killing equation at order lambda + maximum principle) is enough.
- `solution/code/check_onekilling.py` (self-contained, 42 s): ALL PASS. (1)-(4) identities at random non-axisymmetric jets (exact); (5) a=1/6, psi=(x²-1/3)/4+(y²-1/3)/9: 5D residual at rho=1/50: 8.7e-6, 4.0e-12, 1.2e-18 (orders 4, 8, 12); (6) NEW, far from the horizon: expansion to second order in the amplitude e, resummed in z=rho/(1+rho), 5D residual at rho=1: 1.84e-7, 2.29e-8, 2.87e-9 for e=0.02, 0.01, 0.005 (ratio 8.0 = third order), 1e-49 for e=0. With 72 terms the same at rho=3: 1.10e-6, 1.38e-7, 1.74e-8 (`work/nineteenth/glob.py`, `glob_2_72.txt`). (8) limits at infinity symbolic to first order: chi_0=s-2 psi.
- First version of the resummation failed (residual 1.5e-3 at rho=1 already for CCLP): growth factors (1-z)^G had to be taken out first.
- Referee I started (04:18) on Theorem 13/§12.

### 04:40 UTC (24 Dec) — literature: two recent papers opened; 25 parameters
- arXiv API (remaining queries of `sources/search_thm13/q_arx.py`, some answered with HTTP 429) found two recent papers, sources opened: arXiv:2606.16986 (D. Cassani, E. Turetta: on-shell action of supersymmetric black saddles with toric symmetry "explicitly known or just assumed to exist"; black lenses and rings in AdS5: "possible realization in AdS, which is presently unknown"; "Understanding whether additional supersymmetric geometries exist [...] remains an open problem") and arXiv:2611.26287 (J. Armas, G. Batzios, P. V. Marto, C. Toldo: extremal AdS5 black rings by blackfolds, "do not preserve supersymmetry"; quotes KLR and arXiv:1306.0017 for the exclusion of supersymmetric rings in the minimal theory). Neither contains a uniqueness theorem; both are consistent with our Theorem 2. To be cited.
- `check_resonances_m.py` now also lists the parameters with k<=4 (exactly 25) and checks m<=k+1 for all 815 (proof of m<=k+1 for every resonance: larger zero of g^+(m,.) increases with a and is 3m-2 at a=1). `check_onekilling` added to `run_all.py`.
- Scans evaluated: m3k4b, m3k4c (15 undecided at order 96, recomputation at order 160 queued), m4k4a, m4k4b, m5k4 (running). a!=b point (0.36970,0.26970) in E_3: 9 of 48 directions: regular for -0.0133<=eps/s^2<=0.0277, all with non-affine A and non-constant chi_0; f->inf on an axis at -0.0277, ±0.0448, ±0.0667.

### 04:49 UTC (24 Dec) — referee I: Theorem 13 confirmed; corrections installed; Lemma 8.3a
- Referee I (separate run of a language model, own code; `work/ref_I/report.md`): no error in Theorem 13 and no wrong formula in §12. Own exact checks: Lemma 12.1, 12.3 from the curvature of h; all components of the 5D Einstein and Maxwell-Chern-Simons equations for non-axisymmetric psi as power series (rho^14 for a=1/6; rho^5..rho^8 for (1,3),(1,4),(2,2),(2,3),(2,4),(3,3),(3,4)); three curvature invariants functionally independent (only 2 Killing fields); continuation to rho=1e6.
- Findings worked in (`work/edit/sec12.md`, `e22.py`, installed as `new22.md`): F1 k>=2 on a dense set (k=1 only for a=(15-3 sqrt 21)/4: c(1,1;a)=(16/3)a^2(1-a), c(2,1;a)=(16/3)(1-a)(4a^2-30a+9)); F2 isometry across rho=0; F3 analyticity/continuation of Killing fields; F4-F9 wording; hard-coded PASS in check_onekilling.py replaced by a real test.
- New Lemma 8.3a (suggested by the referee, proof rewritten): if the boundary metric is conformally flat, lim f is constant [V null CKV <-> M in so(2,4) with M^2 proportional to 1; Schouten(V,V)=16/chi_0^2]. Consequence: in Theorems 8 and 13 the boundary metric is not conformally flat for small non-zero eps, psi, also for k=1. Independent exact test: `code/check_boundary.py` (linearised Weyl tensor vanishes only for constant chi_0; k=1,2,3).
- Scans: (2,3), a=0.43583947, eps/s^2=0.0133 at order 200: excluded; (1,4), a=0.18626616: 0.3464, 0.4828, 0.7464 excluded at order 150 (det G->infinity).

### 05:01 UTC (24 Dec) — the boundary Maxwell field need not be assumed to vanish; full check run
- `python3 run_all.py` with the 40 scripts of 04:49: all `ok` (about 6 minutes, with the scan queues running at low priority).
- Observation while re-reading (R3): the assumption "vanishing boundary field strength" is used only in Lemma 8.4/8.4a. New formula (8.6b) for the boundary metric of the torus in terms of Ψ_0 and the boundary gauge field: γ_ij=γ⁰_ij+s[Ψ_0 n_i n_j/12-(n_iA_j+n_jA_i)/2], n=(1,η). If γ is that of CCLP (round R×S³), A_i=const+Ψ_0n_i/12, so A_2'-ηA_1'=Ψ_0/12; but (8.6a) says Ψ_0/3. So Ψ_0=0, A_i constant, Ω_0=0: the assumption is a consequence. Symbolic: `check_nolog.py` part (3) (PASS, 28 s). Independent: `check_boundary_gauge.py` (exact asymptotic series with random data, ω_i by integration; PASS, 7 s).
- Source opened: arXiv:1207.2181 (Cassani, Klare, Martelli, Tomasiello, Zaffaroni), LaTeX source; Introduction: "The gauge field A_mu can then be determined purely from data of the metric on M_4"; subsection "Determining the gauge field". Consistent with our result.
- (R3) in §2.4, Lemma 8.4, end of Lemma 8.4a, §5.1 (linear perturbations: only the round boundary metric is kept), §14 item 3 changed; `run_all.py` has now 41 jobs. Installed as solution.md at 04:59.
- Referee J (separate run) started: Lemma 8.3a, Lemma 8.4 (new part), and whether the corrections after reports G, H, I repair the findings.
- m3k4c at order 160: the directions with s=0 (j=12, 36) failed (`max()` of an empty list: 160 is not a multiple of m=3, so the last order is empty); restarted with order 159.

## 05:46 UTC (24 Dec) — tenth referee report worked in; solution.md = edit/new24.md installed (05:45)
Referee J (separate model run, own code; report: work/ref_J/report.md) checked the corrections made after reports G, H, I: Lemma 8.3a, the boundary value of the Maxwell field (Lemma 8.4), sec. 5.1, 12.4, 12.5, the reading guide.
No theorem affected. Findings and what was done:
- F2 (false half-sentence in 5.1): linear perturbations must keep the round boundary metric AND the normalisation f->1 of V (counterexample d/ds g_s). Corrected; the boundedness step of Lemma 8.4a is linear at a background with constant chi_0, now said.
- F1: "every resonance has m<=k+1" was used in 12.5 without proof. Now Lemma 7.1(c) with proof (g+(m,3m-2)>0; check_upper_roots.py (6)).
- F7: Lemma 8.3a has a new, shorter and more general proof: for every null Killing field of a 4-dim. metric 3 d_a P(V,V)=2A_abc V^b V^c-C_bcad V^d nabla^b V^c (8.5a). New part (c): (8.5) is conformally flat iff (8.5b), and then it is the CCLP boundary metric; so conformal flatness alone gives (8.6).
- F8: closed formula (8.6b) for the boundary gauge field; then (8.5b) => A_i constant => Psi_0=Omega_0=0 => no logarithms. Prop. 8.5: "not conformally flat" instead of "not conformal to the round one".
- F3-F6, F9-F11: wording (analytic horizon in the comment to Theorem 12; hypotheses of Theorem 13(d); induction in Lemma 8.4; reading guide; account of the reports; symbols in main_theorem.md).
Own checks: check_boundary.py extended (identity exact for 3 random metrics; symbolic Weyl tensor of (8.5) with arbitrary functions; algebra of Lemma 8.4): PASS 20 s. check_boundary_gauge.py extended (closed formula also for arbitrary boundary data, 4 seeds): PASS 83 s. refs.py on new24.md: no undefined labels.
README: ten referees, source arXiv:1207.2181.
Numerics: direct multi-precision integration of the first-order system (work/integ/scan_direct.py) as a second method besides Pade: regular directions agree to 1e-6 relative or better in most cases; not usable near det G->infinity (not converged in eta), so it is not used to decide the undecided directions. Sample of 49 directions running.

## 06:46 UTC (24 Dec) — eleventh referee report (K), literature, second numerical method
- Referee K (separate run, own code, report in `work/ref_K/report.md`): main theorem checked again line by line, L_N and (3.2) recomputed from the curvature of the toric 4-metric; all passages changed after the tenth report checked. No error in a theorem, no gap in a proof. 12 false or misleading sentences and 8 cosmetic points: all worked in (`work/edit/e25.py`, `readme_k.py`; main_theorem.md §1, §4, §5, §6). Main ones: Lemma 7.1(b) "different for different a" (288 pairs, 815 numbers); "special to the Calabi class" (wrong for (a,b) not in E); hypothesis s>0, eps!=0 missing in the README rows; global asymptotics missing in the README row of Theorem 6; reading guide.
- `exceptional_dense.py` now uses three samples of 60 squares (side 0.02): all are met by some E_N, N<=7, 12, 10; 40 squares of side 0.002: N<=35. Output: `data/exceptional_dense.txt`.
- arXiv:1509.03469 (Li, Lucietti) added to the literature paragraph.
- Final literature check 06:13 UTC: INSPIRE citations of 2208.00896 (15), 2105.08542 (18), 2612.21238 (0), 2311.06124 (8) and arXiv listings: nothing new that competes.
- §8.5, second method: direct integration of (8.2) at fixed (s,eps) in multi-precision arithmetic (`scan_direct.py`, `compare_methods.py`). It agrees with the Padé continuation where it converges in eta, but it found that two directions listed as "regular up to infinity" are singular: (2,1), eps/s^2=0.02774 (f->infinity at rho~8000; the scan had looked only up to z=.97, rho~4300), and (1,4), eps/s=-0.2 (singular between the rays, eta=0.70..0.76, rho~45..60, seen with 47 rays). Both lie at the end of the regular range. Consequence: `scan_events.py` got a second step (z up to .9999, rho~4e8/s); all "regular" directions are being re-evaluated. The conclusion does not change (a regular direction violates (8.6), a singular one is excluded), but counts and ranges do. Interim correction note in solution.md (§1, §8.5) and README.

## 07:16 UTC (24 Dec) — new: ℰ is dense in D; explicit pairs a≠b outside ℰ (Proposition 3.6, §3.7; under review)
- Large-N analysis of L_N for a≠b. Liouville normal form of L_N; limit operator ½(4D²-T)²-(8/3)DTD with Floquet phase exp(-2inI_0). Its zero-energy equation is the third symmetric power of y''+(T/12)y=0, so the multipliers are explicit: e^(±iI_1), e^(±3iI_1), with I_0=∫G^(-1/2)dη, I_1=c_0∫G^(-1/2)(3-T)^(-1)dη.
- Results: (a) asymptotic formula for ℰ_N, (cos2nI_0+cosI_1)(cos2nI_0+cos3I_1)→0; (b) ℰ dense in D (before: only on the diagonal, and samples of squares); (c) curves C_r (I_0=rπ, r rational) with at most countably many exceptional points; (d) (a,b)=¼m(e)²(1+e,1-e), |e|≤1/200, is outside ℰ (before: no explicit pair a≠b known).
- Exploration in `work/density/`. Check script `solution/code/check_large_N.py`: symbolic identities; multipliers to 1e-11 at 6 points; negative index of L_N = that of the limit operator in 28/28 comparisons (N=30..60); zeros of L_N against the formula, n²·deviation 0.13-0.14 for N=11..81; curve C_2 (I_1/π from 1.4142 to 1.3335, index constant for N<=30; separate run N<=60 at 41 points); part (d) in exact rational arithmetic. All pass (10 s).
- Text in `work/edit/new26.md` (e26.py); not installed until the twelfth referee (separate run, `work/ref_L/`) has reported.
- Tried and rejected: convergence of the formal series at points of ℰ with a≠b by small-divisor majorants (L_N^-1 gains only n^-4 near the characteristic Gξ²=1, i.e. 4 derivatives are lost at every order).
- `figures/exceptional_set.png`: curve C_2 added, subtitle "measure zero and dense".
- §8.5: evaluation of all 121 "regular" directions up to z=.9999 finished: (2,1) ε/s²=.02774 is singular (f→∞ at ρ=7723, η=1); (1,4) ε/s=-.2, (2,4) [a=.1162] ε/s²=-.02774 undecided at the present order, (4,4)b .0003 badly resolved; these are being recomputed with order 120-180 and more rays. Direct integration: 48 of 146 directions done.

## 07:41 UTC (24 Dec) — Proposition 3.6 installed after the twelfth referee report (L)
- Referee L (separate run, own code, `work/ref_L/report.md`): Proposition 3.6 (a)-(d) and the proof correct; all constants of Step 6 reproduced; Floquet multipliers by its own integration; n_-(L_N) against n_-(limit operator) at 98 points (94 agree, the 4 others lie next to zeros of the formula); C_2 for N<=60; part (d) directly for N<=60 (smallest |eigenvalue|/n^4=0.055). 9 minor and 4 cosmetic points, all worked in (`work/edit/e27.py`): self-adjoint extension named in Step 1; uniformity of (3.9); strong convergence in Step 2; derivation of the tail constants in Step 6; 0.16/n² instead of 0.15/n² in Remark 1 (N=11: 0.1510 at a=0.5553); "only the density in Theorem 1 and the examples a≠b in Theorem 2 use this section"; skipped comparisons stated.
- `check_large_N.py`: zeros of L_N now on the whole lines a-b=0.1, 0.05 (N=11: b>=0.01, 21: 0.1, 41: 0.25), C_2 for N=2..60, sharper tail constants; added to `run_all.py` (42 checks).
- New remark: each ℰ_N is locally a finite union of points and real-analytic arcs (zero set of a real-analytic function of two variables), and by the proof of (b) every open set contains an arc of ℰ_N for large N.
- README, main_theorem.md (§1, §4) and status.json updated.
- Numerics: dense rays: (1,4) ε/s=-.2 excluded (f→∞, η=.72, ρ=60.1/s); (2,4) [a=.1162] ε/s²=-.02774 undecided (f→∞ near ρ=3.3e4, approximants differ by 4%); (4,4) [a=.6186] .0003 and (2,4) [a=.5069] .013279 regular. a≠b table finished: 33 directions, 4 regular (with CCLP), 29 excluded.

## 08:03 UTC (24 Dec) — §8.5 rewritten with the final tables
- Installed (`work/edit/inst28.sh`, `e28.py`): 25 parameters a=b (all resonances with k<=4), 1082 directions: 142 regular (117 with ε≠0), 906 excluded, 34 undecided; one point with a≠b (0.36970241,0.26970241): 33 directions, 4 regular, 29 excluded. Data: `data/scan_*.csv`, `scan_dense.csv`, `compare_methods.csv`, `scan_summary.txt`; figure `figures/scan_all.png`; driver `run_numerics.py`.
- Stricter classification: regular only if the approximants of χ_0 at infinity agree within 5 percent, search up to z=.9999; where a denser set of rays was computed, it decides. Four directions at the ends of the ranges are now undecided: (1,4) ε/s=-.2 and -.15347, (1,3) [a=.3506] ε/s=.080385, (2,4) [a=.1162] ε/s²=-.02774; (2,1) ε/s²=.02774 is excluded by both methods.
- Second method (direct integration of (8.2)): 83 of the 117 regular directions compared, 82 agree (A to 2e-4 or better, median 2e-6); (2,4) [a=.5069] .013279 does not converge in L, but 42 rays confirm it. Excluded directions: 14 of 23 agree, the others (all det G→∞ and some f→∞ cases) not converged. The row (2,4) [a=.5069] .02774 is still being computed.
- Referee M (thirteenth, separate run) checks §8.5; from its partial report already used: the two directions above fail our own 5-percent rule on the dense rays; for (1,2) ε/s=-.2098, η=0 F vanishes like (ρ_*-ρ)^(1/2) (own check: residue of F'/F 0.48-0.52), wording changed; monotonicity of the deviations in ε (own check at all 25 parameters), added.

## 08:26 UTC (24 Dec) — referee M (thirteenth, §8.5) worked in
- Report `work/ref_M/report.md` (own series for 17 directions, no module shared). Text against data: correct. Findings: (S1) the exclusion of (2,4) [a=.2480] ε/s²=-.02774 rests on a spurious zero of 𝒟 (zero next to a pole in both approximants), the place at ε/s²=-.0967 is not reliable; (S2) at the zeros of 𝒟 it tested f→0, V becomes null, no evidence for a singularity: exclusion by (R1); (S3) "all solutions" overstated a grid. Nine minor points.
- New script `code/recheck_events.py`: 109 exclusions (63 with relative difference >=1e-4 of the two approximants, 46 others with det G→∞) tested again with eight approximants [N-i/N-i], zeros next to a pole discarded, at least six must agree within 2 percent: 78 confirmed (11 with another first event), 31 not confirmed → undecided (24 of them at the two parameters with ak²/m²≈1). `data/scan_recheck.csv`. At 42 of 50 confirmed zeros of 𝒟 1/F vanishes at the same place.
- Final counts: 1082 directions: 141 regular (116 with ε≠0), 875 excluded, 66 undecided (49 at two parameters); a≠b: 4 regular, 29 excluded (unchanged). Second method: 93 of 116 regular directions compared, 92 agree.
- Own finding: the grid search had missed a zero of F just before the end of the axis at (1,2), ε/s=.298 and .3 (now `before_end()` in `scan_events.py`): f→∞ comes first up to ε/s≈.30, the axis ends first for ε/s>=.32. Table of p, q changed accordingly; s=0 recomputed to order 110 (p=14.19, p+q=3.58). p+q=4 at ε/s≈.37, p≈55: accuracy not sufficient to exclude an integer p there; stated.
- Wording in §1, §8.5, §13, §14, README, figures corrected (`work/edit/patch28.py`, `e29.py`, `inst29.sh`).

## 08:44 UTC (24 Dec) — all exclusions of §8.5 tested again with eight approximants; final tables
- The re-test of 08:26 (109 weak exclusions) used a filter that also rejected clean zeros (example: (2,3) [a=.4358] ε/s²=.34641, η=1: all eight approximants of F have a zero at ρ=.8970 and no pole nearby). Filter corrected: a zero is discarded only if there is a pole within 2 percent AND the function does not decrease towards it. In addition: finer second grid (2000 cells) if nothing or another event is found (two zeros in one cell of the grid of 400 cells were missed at (1,2), ε/s=-.357), and the median is taken over the first zero of each approximant.
- With this final version of `code/recheck_events.py` ALL 897 exclusions of the first step by a zero of F or 𝒟 were tested (command: `KEEP=... TABLES=... python3 recheck_events.py out.csv <pickle directories>`, about 6 min on 8 processes): 877 confirmed (12 with another first event), 20 not confirmed → undecided. `data/scan_recheck.csv`. The 29 exclusions at the point a≠b are all confirmed (`data/scan_recheck_ab.csv`).
- Final counts (replace those of 08:26): 1082 directions: 141 regular (116 with ε≠0), 886 excluded, 55 undecided (39 at the two parameters with ak²/m²≈1). At 45 of the 61 confirmed zeros of 𝒟 1/F vanishes at the same place (V null).
- (2,4) [a=.5069] ε/s²=.02774: order 128 on 42 rays: no zero, χ_0/s from .714 to 2.444 (error .01); direct integration breaks down at ρ≈21 for L=52, 80; stays "undecided", both facts stated.
- `run_all.py` once more: all 42 check scripts ok (5m13s).
- Installed with `work/edit/go.sh` (patch28.py, e28b.py, e29.py, inst29.sh, final_status.py). Intermediate files stay in `work/`.

## 08:45 UTC (24 Dec) — final state
- `status.json`: headline shortened to one sentence, further results moved to "novelty", "verified" condensed (previous version: `work/edit/status_before_0845.json`).
- Consistency pass: counts in README, solution.md, status.json recomputed from the CSV files (141/886/55; a≠b 4/29); every file named in README, solution.md and main_theorem.md exists; 67 scripts parse; `check_main_symbolic.py` passes from the cleaned directory. `solution/code/num` (intermediate files of my own ε-expansion runs) moved to `work/num_boundary_code`.
- Claim: partial result. Open: all horizon components exceptional and none of the cases of Theorems 5, 6, 9 (see README "Still open"). No background jobs left. Nothing was published or uploaded.

## 08:50 UTC (24 Dec) — final adversarial test and one new approach to the open case
- *Weakest step (the unrefereed re-test of the exclusions, §8.5):* test for false positives. The criterion (six of eight approximants, no pole within 2 percent) was applied to the 46 outermost regular directions with ε≠0 at all parameters: no zero is "confirmed" (`recheck_events.py regular`, `data/scan_recheck_regular.txt`). The converse error (missed zeros) is conservative: it leads to "undecided".
- *New approach to the open case of non-maximal resonances (a=b=1/6):* signs of the coefficients of ε^j at infinity (from the stored runs of `eps_integrate.py`, two runs, order 36/24/24). Combinations of A(η) that vanish for affine A have fixed signs at all computed orders: (1,2): A(1)-A(0) all +, A(0)-A(1/2) alternating; (1,4) [a=.0442]: A(0)-A(1/2) all +, A(3/4)-A(9/10) alternating; (1,3) [a=.0761]: even part E(.55)-E(0) all + (weaker: only in a narrow window of points). If the patterns continue, there is no round boundary for any ε≠0 in the interval of convergence; for a=1/6 this is the whole regular range. Not a proof: positivity of all Legendre coefficients fails (P_2-coefficient of A_4 is -0.083 for (1,2)). Things that did not work: a single combination for both signs of ε; A(1)-A(0) for (1,4); the odd part for (1,3) with nice points.
- Consistency: sum of the 36 terms at ε=.15 gives A(1)-A(0)=.4893; the independent horizon series with Padé approximants gives .489269.
- New: `code/eps_signs.py`, `data/boundary_signs.csv`; §8.5 "All ε at once", one sentence each in §1 and README.

## 08:55 UTC (24 Dec) — conjecture for non-maximal resonances (new, numerical evidence only)
- Order by order in ε the horizon series of ℓ(W), ℓ = difference of two values of η, W=(g-g_NH)/ρ, has strictly alternating coefficients in sρ (j≤12, i≤12), for (1,2) a=1/6 and (1,4) a=.0442. Hypothesis: σ_j f_j(t)=∫_0^1(1+tx)^{-j}dμ_j(x), μ_j≥0. Tests: Hankel/Hausdorff determinants up to size 6 all positive for exponent j, not for j-1 (`code/eps_stieltjes.py`, `data/boundary_stieltjes.txt`; smallest relative determinant 7e-24 at 60 digits).
- Independent check: Gauss quadratures from the horizon coefficients (2, 4, 6 nodes) increase and stay below the coefficients c_j at infinity from the integration in ρ, all j≤12, two combinations (`code/eps_gauss.py`, `data/boundary_gauss.txt`).
- If true for all j, ℓ(A) has a fixed sign for all ε of one sign in the interval of convergence, so no round boundary there. Stated in §8.5 as conjecture [O]; not refereed; not proved.
- A first version of the script that recomputed the series in ball arithmetic was too slow (>2 min) and was replaced by one that reads the stored series.
- False-positive test of the re-test criterion: 46 regular directions, 0 zeros confirmed (`data/scan_recheck_regular.txt`).

## 08:57 UTC (24 Dec) — end of the run
- The moment test of the conjecture extended to j≤24 (both resonances, five combinations): all Hankel/Hausdorff determinants up to size 6 positive for exponent j; smallest relative determinant 7e-26 (60 digits). For exponent j-1 the tests fail for 2≤j≤22 ((1,2), W(1)-W(0)).
- solution.md §8.5, README, status.json, run_numerics.py updated. Claim unchanged: partial result. The conjecture is the suggested next step for the open case of non-maximal resonances. Nothing published or uploaded; no background jobs left.
- Wording: "moment tests up to size 6" instead of "all available tests" (size 7 of one of the three matrices would need the last coefficient and was not tested).

## 08:58 UTC (24 Dec) — two last tests of the conjecture
- (1,3), a=.0760583, even part E(.55)-E(0) and E(.525)-E(0): moment tests up to size 6 passed for all even j≤24. So the conjecture is supported at all three non-maximal resonances for which the ε-expansion exists.
- (1,2), W(1)-W(0), j=1: moments exactly 3/(i+2), i≤12 (60 digits), i.e. dμ_1=3x dx. No simple closed form for j=2 (ν_0=57/136, ν_1=1338127/4114816).
- `eps_stieltjes.py`, `data/boundary_stieltjes.txt`, §8.5, README, status.json updated. The conjecture is not proved and not refereed.

## 08:58 UTC (24 Dec) — control of the moment test
- (1,4), W(1)-W(0) and W(1)-W(1/2), whose coefficients at infinity change sign: the moment test fails at every order with c_j<0 (mostly at size 1) and at most later orders (`code/eps_control.py`, `data/boundary_control.txt`). So the test discriminates; the combinations in the conjecture have to be chosen for each resonance. Added to §8.5. End of the run.

## 08:59 UTC (24 Dec) — which combinations pass at a=b=1/6
- W(1)-W(η), sign +: moment tests up to size 6 passed for j≤12 at all η=0, .05, .1, .2, …, .9, .95. W(0)-W(η), sign (-1)^j: passed for η=.05 to .8, not for .9, .95 (`code/eps_which.py`, `data/boundary_which.txt`). So for ε>0 the conjecture at 1/6 can be stated without a choice of points: order by order in ε, W(1)-W(η) is a generalised Stieltjes function with positive measure for every η. Added to §8.5. End of the run; no background jobs; nothing published.

## 09:00 UTC (24 Dec) — first order of the conjecture proved
- By (8.7) W^{(1)}=φ_n(ρ)q(η), φ_n=ρ^n 2F1(n,n+1;2n+1;-sρ); Euler's integral: φ_n=Cρ^n∫_0^1 x^n(1-x)^{n-1}(1+sρx)^{-n}dx with C>0. So the representation with a positive measure holds at order j=1 for every resonance (`code/check_first_order.py`: recursion symbolic, coefficients exact for m,i<=12, n=1 in closed form symbolic). j>=2 stays a conjecture. Added to §8.5.

## 08:59:44 UTC (24 Dec, clock time) — closing note
- check_first_order.py added to run_all.py and run alone (exit 0); the full suite was NOT re-run after that (last full run 08:30, 42/42 ok).
- The remark "exponent -mj at order j for m>1" is now marked in §8.5 as an untested guess (all tests have m=1).
- Clock correction: the headings "08:59 UTC" and "09:00 UTC" above were written about two minutes ahead of the clock (real times 08:57 and 08:58).
