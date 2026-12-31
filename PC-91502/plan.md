> **Header note (added for the submission).** This is the run's plan, with its checklist and the routes that failed,
> unchanged below the line. It records intermediate states; the submitted claim is stated in `README.md`.

---

# Plan — PC-091502 (three strictly convex inclusions, one far field)

## 0. Exact target
d = 2 or 3. Find k, q, lambda > 0, (q,lambda) != (1,1), a unit vector e, and three pairwise distinct bounded
strictly convex domains D_1, D_2, D_3 with real-analytic boundary such that the transmission problems of task.md
(same k, q, lambda, e) have the SAME far field F != 0. Proof required.
Fallbacks: (F1) reduction to one finite-dimensional nondegeneracy condition verified with interval arithmetic;
(F2) a precise, proved obstruction showing why the Wu–Yang mechanism cannot give a third domain + the missing ingredient.

## 1. Working facts (rescaled: lengths x k sqrt q, eps = q^{-1/2})
Inside (Delta+1)v=0, outside (Delta+eps^2)u=0, u=v, d_nu u = lambda d_nu v, incident e^{i eps x}.
Two REAL fields (Re, Im of a complex multiple of the total field): E_0 (monopole), E_1 (dipole).
Static limit eps=0 on a ball B_s: E_0 ~ log rho - A(s) (d=2), 1 + A(s)/rho (d=3); E_1 ~ (rho + C(s) rho^{1-d}) cos theta.
Pair: A(r)=A(R), C(r)=C(R) and then a contraction with 2 unknown shape functions, 2 real function equations.
Triple: 3 unknown shape functions, 4 real function equations. FIRST COUNT: one real function short.

## 2. Checklist   (status of 2026-12-31, 11:10 UTC)
- [x] S1 novelty search (arXiv after 2026-12-24)                                             done; to be repeated before the final claim
- [x] S2 Wu–Yang pair: exact list of equations/free parameters; one numerical example (M1)    done: solution/notes/M1_pair_and_novelty.md
- [x] S3 condition count for the triple, done as a theorem about the linearized map (M2)      done: Theorem D / Prop. 8.1 (reviewed, reviews/M2_review.md)
- [x] S4 source of the missing real function, or proof that the mechanism cannot supply it    decided: no source found; obstruction proved (fallback F2)
- [x] S5 full nonlinear statement + proof                                                     local non-existence (route P2 in a simpler form): Theorems A, B, 4.1; notes and whole document reviewed (PASS WITH FIXES, fixed in version 3); bounded q: Prop. 6.1 (reviewed)
- [x] S6 rigorous numerics (Arb)                                                              route N1 for ALL matched triples with r_3<z_16 (Prop. 5.1); final run complete (data/cert_final), audit PASS
- [x] S7 fresh-context reviews, write-up, README, status                                      notes and certificate reviewed; final_review_1..6 (versions 1-5): all PASS WITH FIXES, all fixes in version 5.1 (07:52 UTC); claim "negative result" set 07:52 UTC
- [x] S8 all three radii near resonant values (Section 7.6: Lemma 7.6, Proposition 7.7)        partly: symmetric far fields and different radii settled for lambda outside a finite set (review 7: PASS WITH FIXES, no gap; fixes in version 7). Open with precise reasons: notes (ii), (iii), (iii') below
- [x] S9 version 7: Theorem A(a) for every lambda, finitely many excluded pairs (lambda, radius)  review 9 (final 09:32 UTC): PASS, no gap; two scope sentences and reader pointers fixed in version 7.1 (09:36 UTC)
- [ ] S10 last novelty check, then final proofreading and status. arXiv schedule (info.arxiv.org/help/availability.html, read 10:56 UTC): the announcement of Thursday 31 Dec, 20:00 US Eastern = 1 Jan 2027, 01:00 UTC, takes place; the next one is on Sunday 3 Jan, after the deadline. So this check (after 01:00 UTC on 1 Jan) is the last possible one.
- [x] S11 short self-contained proof of the case lambda=1 for human readers (solution/short_proof_lambda1.md)            review: PASS WITH FIXES, no gap (reviews/short_proof_review.md); all six fixes done 11:09 UTC; linked in version 7.2

### S3/S4 routes (find a third function of freedom)          time box in total: until M2 (2026-12-31 13:51 UTC)
- R1 (2 h) Symmetry: a domain D with a G-invariant pattern but D not G-invariant gives the whole orbit. Count per group.
- R2 (3 h) Degenerate symbol: reference configurations where the principal symbol of the pair map vanishes identically,
     so that pairs come in infinite-dimensional families (q->infinity with fixed k r; near-periodicity r -> r + m pi/(k sqrt q)).
- R3 (2 h) Extra real functions from D_1 (temporary corner of jma02/schiffers-problem; stream-function multiplier and
     transverse zero of 2612.41111): decide whether they add a function or only finitely many parameters.
- R4 (2 h) Special parameters (q=1, lambda q=1, lambda sqrt q=1, sqrt q rational) with exact extra identities.

### S5 routes
- P1 existence by contraction if S4 finds the function.
- P2 local non-existence: compare the two pair families (D_1,D_2) and (D_1,D_3) issued from a matched triple of balls;
     a triple forces their D_1-components to coincide; expand in (tau, eps, lambda-lambda_0) and show linear independence.
- P3 infinite codimension statement: linearized triple map injective modulo translations with infinite-dimensional cokernel.

### S6 routes
- N1 Arb interval Newton for the matched triple of radii + lambda; Arb evaluation of a finite determinant; analytic tail bounds.
- N2 the same with mpmath iv as an independent check.
- N3 purely analytic sign argument valid for every matched triple (no computer).

## 3. Status of routes / obstruction notes
- R1 (symmetry) FAILED 2026-12-31: orbit of D under G with G-invariant pattern: unknown 1/|H|, equations 2(1/|H|-1/|G|) (H = stabilizer);
  balanced only for |G|=2|H|, which gives orbits of length 2. General count: deficit (N-2)/|G|, also for G containing conjugation combined with x_1 -> -x_1. Triples stay overdetermined.
- R2 (degenerate symbol) FAILED 2026-12-31: the symbol of h -> response of E_0 at a sphere is -eta Y_0/((1+lambda)s) (lambda != 1), resp. s F/(2n) (lambda=1). It vanishes for all n only if b_1(s)=0, resp. b_0(s)=0.
  There E_0 does not react to first order, but E_1 does, so a domain still contributes one function and three domains still have 4 equations for 3 functions. For lambda=1 at most one of the radii with a common A can have b_0(s)=0.
- R2b (thin symmetric lens, interior wave number K->infinity, lambda*K=Lambda fixed, half-thickness a~1/K; 07:03 UTC) FAILED, formal leading-order computation (scratch/res/thin_lens.py), not a theorem. To leading order the lens acts by u_y=Zu, Z=-Lambda tan(K a), so thicknesses that differ by multiples of
  pi/K have the same far field, and this for every profile. With the flux J=Im(conj(u) grad u), N such lenses share a field to the next orders iff J_y=O(y^N) on the plate. d_yJ_y=-d_xJ_x, d_y^2J_y=-2 d_x(Z J_x): N=2 asks for constant tangential flux J_0 (one condition for one function), N=3 asks in addition for J_0 Z'=0.
  J_0=0 would make u a multiple of a real field (impossible), and Z'=0 is impossible for a closed convex lens. So the third domain again costs one more function.
- R2c (slender body of revolution, d=3, cross-section radius a(x) -> 0 with K a(x) = O(1), noted 11:02 UTC) FAILED, formal computation, not a theorem. To leading order the body acts on the axis by q(x) = sigma(a(x)) A(x) (A = value, q = line density of the exterior field, sigma real, not monotone in a), so all profiles a_1(x) < a_2(x) < a_3(x) < ... with the same sigma share the
  field, for every number N of bodies. The next order is a flux balance: J(x) [M(a_j(x)) - M(a_1(x))] = c_j for j = 2..N, with J = Im(conj(A) A') and M(a) = lambda * (interior cross-section integral) - pi a^2. N=2: one condition for the one free function sigma(x). N=3: one more. J = 0 would satisfy all N at once (this is what incidence perpendicular to the axis asks for
  by symmetry), but then A and q have one constant phase, the exterior field is a constant multiple of a real field, and this contradicts the radiation condition. So the third body again costs one more function, as in R2b.
- R3 (temporary corner / stream-function multiplier) FAILED 2026-12-31: the corner makes finitely many real variations of the field independent and
  uses a common reflector (an additional free function that one convex inclusion does not have); the stream multiplier changes the contrast, not allowed here.
- R5 (one real field instead of two; 07:24 UTC) FAILED. If Re U and Im U were exchanged by an isometry g(x)=Rx+b that maps every D_j to itself, U(gx)=exp(i alpha)U(x) with alpha not in pi Z, only one real equation per domain would remain and any number of domains could share the field
  (this happens for waves f(r)exp(i beta x) and infinite cylinders, or f(r,theta)exp(i m phi) with real f and bodies of revolution). For the plane wave exp(ik e.x) it needs R^T e=e and alpha=k e.b. A bounded D_j with g(D_j)=D_j has a fixed point p of g (its centroid), so e.b=e.p-e.Rp=0 and alpha=0.
  With complex conjugation, U(gx)=conj U(x), the scattered wave would have to be incoming. So no symmetry identifies the two real fields.
- R4 (special parameters q=1, lambda q=1, lambda sqrt q=1, rational sqrt q) CLOSED without result (07:25 UTC). Written as div(a grad U)+k^2 b U=0 with a=lambda, b=lambda q inside, the special cases are b=1 (lambda q=1), a=b (q=1), ab=1 (lambda^2 q=1). None of them gives an additional pointwise identity on dD or a symmetry of the
  plane-wave problem that would make one of the six boundary equations redundant; the function count is the same for all q, lambda. For q=1 a flat interface is solvable by images for every incident field, but a bounded domain with analytic boundary has no flat part. In one dimension slabs with rational sqrt q, or matched impedance, do share R and T
  for infinitely many lengths; this uses that each domain is described by finitely many numbers. For bounded q near-spherical domains are excluded at regular parameters (Prop. 6.1), so a triple at these parameters would have to be far from spherical.
- R6 (domains at which the far-field map is degenerate, 07:25 UTC) FAILED. For lambda=1 the derivative of the far field in direction h is generated by the source h U on dD, so it vanishes for ALL h iff U=0 on dD; near such a D the far field depends on h^2 to leading order, a natural two-to-one mechanism. But U=0 on dD are two real conditions for one shape
  (not satisfied by balls: it needs b_n(s)=0 for all n), so this costs again one function. For lambda!=1 one would need U=0 and grad U=0 on dD, which is impossible.
- Finite parameters (q, k, lambda, tau) cannot repair an infinite cokernel: static matched triples of balls exist only for lambda<1, C>0 (Theorem C).
- Reformulation: one net real function equation per domain on the complex field u. N=3 is overdetermined by one real function.
- P1 (existence by contraction) NOT AVAILABLE: S4 found no extra function.
- P2 (compare the pair families (D_1,D_2), (D_1,D_3)) REPLACED by a simpler argument: for C>0 the outer pair (D_2,D_3) alone is overdetermined once the field exists slightly inside D_2.
- P3 DONE (Theorem D).
- N1 DONE for all matched triples with r_3<z_16. N2: the auditor's independent programs (mpmath solver, own exclusion scan) play this role.
- N3 (analytic argument for every matched triple) FAILED 2026-12-31: (N4) would follow from a positive polynomial in the pencil spanned by the matching equations, but such a polynomial is missing in about 70% of the sampled
  parameter cases (scratch/pencil.py); (N3) contains Bessel functions of all orders, no structural reason known why U_n(r_2) != U_n(r_3). So the radius bound remains for the exceptional lambda.
- N3 replaced by a weaker analytic fact that makes the exceptional set countable: Lemma 5.3 (05:15 UTC). Matched triples are isolated in the (lambda, C)-plane, so they exist only for countably many lambda.
  For all other lambda Theorem A(a) needs neither (N2)-(N5) nor the certificate, and has no radius bound.

- Notes of 08:00 UTC, not pursued further:
  (i) Theorem A(a) for EVERY lambda without a radius bound: it would suffice that the three numbers U_n(r_j) are not all equal for each order n of a matched triple. For each single triple and order this can be computed, but infinitely many triples and orders occur and near coincidences cannot be excluded without a structural reason. None found.
  (ii) Resonant radii without the symmetry, d=2, limit field = one pure resonance plane z^{-n}: the first-order operator is diagonal in Fourier series with symbol tau(m)=s(eta n J_{m-1}+lambda s J_m)(s); a triple is excluded if det[1,A(r_j),R_j(n)] != 0. This needs an analytic estimate for all orders like Section 4; for d=3 the
      operator is not diagonal. Not done; Proposition 7.7 covers the symmetric far fields only.
  (iii) Three domains near one and the same resonant sphere: the limit planes {E_0+alpha M_n, E_1+beta M_n} (M_n = resonant static field) contain two free coefficients alpha, beta, and nondegeneracy for ALL (alpha, beta) is not available. Open.
  (iii') 08:25 UTC, second attempt at (iii), d=2 (heuristic, nothing proved). For two domains near B_s with limit plane V and normalized difference kappa one has int kappa b(W,Y)=0 for all W in V and all interior solutions Y. In Fourier series this is a banded recursion with principal symbol z F_W'(z) (W=Re F_W outside B_s), so kappa continues
        analytically to |z|>s except at COMMON critical points z_0 of all W in V. Without such a point kappa is a finite sum and the top order gives a contradiction. At a common critical point the exponents must agree for all W in V: with W_* in V having a double critical point at z_0 this gives F_*(z_0)+conj(F_*)(s^2/z_0)=0, and further conditions at every higher order.
        For V in span{E_0,E_1,M_n} the first condition has solutions for typical lambda (isolated planes), so at least one more order is needed; for tuned resonances V may contain growing parts up to order L_S, i.e. many free parameters, and the independence of the conditions is not clear. A complexification argument (exceptional set analytic in s, one good
        complex s suffices) fails so far because the set of bad planes is not closed when z_0 tends to 0 or infinity or crosses |z|=s. Left open.
  (iii'') 09:12 UTC, why (iii) needs more than a linear argument. Near an n-resonant radius the limit plane V = span(E_0+alpha M_n, E_1+beta M_n) can have ANY real alpha, beta (detuning and asymmetry of the domains tend to 0 at the same rate). In d=2 a common critical point z_0 of V exists on the curve z_0^n = n alpha, beta/alpha = z_0 - C/z_0 (z_0 real),
        so for every lambda there are planes V with |z_0| = s. There the linearized operator is not elliptic at one boundary point, the o(1) error in (3.6) is not smaller than the degenerate symbol, and two domains near B_s with the same far field cannot be excluded by the argument of Lemma 3.3. A second-order (nonlinear) analysis at that point would be needed.
  (vi) 09:28 UTC, lambda=1, attempt to exclude two domains near one and the same sphere for ANY limit plane V: FAILED at resonant radii. For lambda=1 the form is a multiplication, B_W(kappa,w) = -int kappa W w. If b_n(s) != 0 for all n, the two boundary data of the difference field satisfy ||W kappa|| <= C ||kappa^2|| for every common real field W, and a covering
        argument also handles simple common zeros of V. But for lambda=1 a radius is resonant exactly if b_{n-1}(s)=0, i.e. 1 is a Dirichlet eigenvalue of B_s; then a source of order n-1 is invisible and only kappa W in H_{n-1} for W in V follows. For V = span(E_0 with E_0=0 on the sphere, ...) or V = span(1, x_1 - s^d x_1/rho^d) at b_1(s)=0
        the second field vanishes on the sphere and kappa = e.omega (a translation) survives the first-order test. For the same reason N domains near N different zeros of b_{n-1} (d=2, V = rho^{-n} H_n) have a common first-order deformation of frequency 2n-1 besides the translation (finite-dimensional, so not a source of a free function).
  (vii) 09:47 UTC, where exactly (iii) is stuck (two axisymmetric domains near one n-resonant sphere B_s, symmetric far field, lambda generic, n>=2; heuristic, nothing proved, NOT in solution.md). Phi = rho^{-(n+p)} Z_n.
        1. Only two kinds of limit planes V: if N_0 -> infinity (d=3; d=2 with the logarithm), then W_0* = Phi, so V contains Phi; otherwise N_1 >= c eps and V = span(E_0+alpha Phi, E_1+beta Phi). The planes with growing parts of order >= 2 (tuned resonances) all contain Phi.
        2. V contains Phi (d=2): B_Phi gives a two-term recursion K_{m+n} = -(B_m/A_m) K_{m-n} with A_m = eta n (d_m+m)+lambda s^2 ~ m, B_m = eta n (d_m-m)+lambda s^2 = O(1), so the coefficients decay like 1/Gamma; the second field then forces kappa=0 (top growing order dominates) apart from finitely many lambda. No problem here.
        3. V = span(E_0+alpha Phi, E_1+beta Phi): eliminating Phi gives a three-term recursion, so the axisymmetric kernel has dimension <= 1 for every (alpha,beta). It is zero unless all W in V have a common critical point z_0, |z_0| >= s. Then a singular kappa ~ (z-z_0)^sigma needs W_a(z_0)=0 (W_a in V with a double critical point) AND a second explicit equation (next order of the expansion), and more at every
           higher order. Missing: a proof that these two equations in (s,z_0) have no common curve, for every n. The limit s -> 0 (lambda -> -1) is degenerate (sigma -> 0), lambda -> 1 is a singular limit.
        4. A common critical point ON the sphere is not an additional obstacle in d=2: the combination W_* in V with W_*(z_0)=1 and vanishing 2-jet of the gradient gives a zero-order term -lambda kappa there, and the pair (W_a, W_*) is uniformly solvable. For d=3 and domains that are not axisymmetric the degeneration at the zeros of Z_n in azimuthal direction is a separate problem.
        Decision: not pursued (it would settle only the axisymmetric or d=2 symmetric case; Wu-Yang pairs use non-resonant radii, so Theorem B does not need it).
  (viii) 11:00 UTC, static rigidity for lambda != 1 in d=2 (a domain D* that is not a ball but has the static fields E_0, E_1 of a ball), third attempt, Schwarz function S of dD* (heuristic, nothing proved, NOT in solution.md). On dD*: 2 v_z = al e'(z) + be e'(S) S' (e = log, al=(1+1/lambda)/2, be=(1-1/lambda)/2), and the same with f(z)=z+C/z for E_1.
        If S extends meromorphically to D*, then D* is a disc about 0: S has no zero in D* (log S would make v_0 singular), the winding number of conj(z) on dD* is -1, so S has exactly one simple pole and D* is a one-point quadrature domain; a pole at z_* != 0 is excluded because E_0 would need b_1(sqrt a)=0 and E_1 would need lambda d_1(sqrt a)=1 for its residue a.
        Missing: S continues into D* only as the solution of a nonlinear Volterra equation (Riemann function J_0), which stops where S is unbounded; the type of such a singularity is not known. Rescaling at such a point leads to a curve for which the exterior field 1 is transparent, i.e. to the overdetermined Neumann problem of Schiffer/Pompeiu. So this route
        is as hard as a Schiffer-type problem; closed. Theorem A(c) (lambda=1) stays the only case in which a third domain that is not near-spherical is excluded.
  (ix) 11:18 UTC, inclusions of FIXED size, q->infinity, lambda fixed (sharper form of note (iv)); FORMAL leading order, nothing proved, NOT in solution.md. K = k sqrt(q), ball of radius r, s = K r, d=2, phi = s-pi/4. To first order in 1/K the ball acts like a sound-soft ball of radius (s+cot(phi)/lambda)/K for even orders
        and (s-tan(phi)/lambda)/K for odd orders. Two radii give the same two numbers iff t'=(2m+1)pi-t and 2t+(4/lambda)cot(t)=(2m+1)pi, with t=2phi; so pairs exist at this order as well. A third radius would need sin(t) and t+(2/lambda)cot(t) equal for three values of t: impossible (at most two solutions).
        Test with the exact ball coefficients (scratch/v9/fixedsize.py, d=2, k=1, lambda=2, orders 0-6, floating point; run 11:17 UTC), K=100,200,400,800,1600: pair mismatch times K^2 = 124.5, 169.3, 137.5, 151.1, 148.4 (so O(1/K^2)); smallest mismatch of any third radius times K = 2.67, 2.23, 2.68, 2.57, 2.63 (so not better than O(1/K)).
        Same count as in the Wu-Yang regime: N=2 works, N=3 needs one more function. No construction route.
  (x) 12:10 UTC, two sources of freedom in d=3 that exist but are too small (formal linear count, nothing proved, NOT in solution.md; numerical check of (a): scratch/v10/sector_rank.py).
        (a) Pairs without axial symmetry. In azimuthal order m the linearized pair equations start at n=m; row n=m contains only h_{m+1,m}, so h_{m,m} stays free. SVD of the truncated system (lambda=1 and 1/2, m<=5, N<=30 orders): kernel dimension 2 for m=0 (mean radius tau, axial translation), 1 for every m>=1
            (m=1: transverse translation). So in d=3 pairs have, to first order, one free function of ONE variable (azimuth). A third domain needs one function of TWO variables (one real number for every (n,m)), so this does not help. A nonsymmetric D_1 with an axisymmetric far field (its rotated copies would all be solutions) is excluded by Lemma 3.3.
        (b) Rotating resonances U_0=f(r,theta)exp(i m phi), f real, decaying at infinity. At q=infinity any number N of bodies of revolution share such a field and one real function of theta remains free (N equations for N shapes and f; this is the mechanism of R5). A plane wave has components in all other azimuthal orders. They force the sectors h exp(i l phi), l>0,
            and in each of these sectors there are 2N equations for N+2 unknown functions of theta, as before. For incidence along the axis only one azimuthal component is present, but then the sector l=m is forced. One free real function cannot satisfy one complex function condition (N=3). So again no construction route.
  (v) 09:12 UTC, third domain that is NOT near-spherical, lambda != 1: by Lemma 7.1 the limit D* of such domains (bounded geometry) has the same static fields E_0, E_1 as the ball B_r. For lambda=1 rotations show D* = ball (Lemma 7.3). For lambda != 1 this fails: L v_0 = (1/lambda-1)(Lx.nu) d_nu E_0 on dD* is not 0. The field E_0 alone does not force a ball
        (for lambda != 1 non-spherical solutions can bifurcate from balls where G_n(s)=0); E_0 and E_1 together are one function too many, but no rigidity proof was found (tried: Pohozaev/translation/rotation identities; Schwarz function S in d=2: S' = G(z,S) from E_0 and a second equation from E_1, but the data leave D x D* at once). Open.
  (iv) q->infinity with inclusions of FIXED size: interior shifts by multiples of pi/K (K = interior wave number) leave the leading-order boundary condition unchanged, so N domains agree to leading order; the next orders ask for constant impedance and constant tangential flux as in R2b. N=3 again needs one more function.

## 4. Main line (F2, strong form) and where it is written
- T1 -> Theorem C (section 2). DONE, reviewed.
- T2 -> Theorem B (section 7). DONE, reviewed (statement (b) is a corollary of Theorem A(c)).
- T3 -> Theorem 4.1, Prop. 5.1, Theorem A(a),(b) (sections 4-6). DONE, reviewed (Lemma 5.3 and the form of Theorem A: final_review_1; Theorem 4.1, certificate: final_review_2).
- T4 (lambda=1, only one of the three domains has to be near-spherical) -> Theorem A(c). DONE, reviewed (final_review_1); the hypothesis on the other radii was removed in version 3 (final_review_4 checks this).
- T5 (bounded q: near-spherical domains with a common far field are near one ball, and equal at regular parameters) -> Proposition 6.1. DONE, reviewed (final_review_3).

- Version 4 (06:40-06:53 UTC): Theorem A(a) needs only ONE non-resonant radius (Lemma 3.3 with Robin test functions, Lemma 3.4 for all compatible radii with b_1(s) != 0). Review: final_review_5 (PASS WITH FIXES, fixed).
- Version 5 (07:13-07:20 UTC): Remark 3.5 (exceptional lambda are isolated for bounded radii), Theorem A(c) with near-spherical or K(S,eta_0) partners, scope lists. Review: final_review_6.
- Not closed: all three radii near resonant values. Reason: for every lambda three different radii can satisfy mu_n(s_j)=0 with the same n and then share the static field rho^{-(n+p)}Y_n. In d=2 with limit fields z^{-n}, conj(z)^{-n} the first-order equations decouple order by order, and
  in the finitely many orders with a forcing by the plane wave there are more unknowns (3 shapes, 2 responses, 2 growing coefficients) than equations; so a first-order argument cannot exclude this case, a second-order one would be needed. The count (one real number per order missing) is unchanged, so this is no construction route either.

## 5. After the final review (time left: until 2027-01-02 01:51 UTC)
- Only if the document is finished and reviewed: reconsider the full target (is there any mechanism with a free function?), time box 6 h; results only as notes unless proved.
