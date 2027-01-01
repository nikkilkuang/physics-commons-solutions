> **Header note (added for the submission).** This is the run's plan, with its checklist, routes and obstruction notes,
> unchanged below the line. It records intermediate states: for example, the update of 2026-12-30 19:01:24 UTC lists a
> version of Theorem G for zero dipole charge as "not pursued"; the run took up zero dipole charge at |λ| = 1 later, by
> another route, as item N22 (part M, supplementary). The submitted claim is stated in `README.md`.

---

# Plan (PC-004321) — first version written in hour 1; kept current below

## Exact target statement
(T) For 5D Einstein–Maxwell–Λ, Λ<0, with Chern–Simons coupling λ∈R (λ=0: pure EM; λ=1: minimal gauged sugra):
there is no smooth extremal charged black hole with degenerate horizon, sections H≅S¹×S², U(1)² rotational symmetry.
Conventions: L = R − 3Λ − F² − (8λ/3√3) A∧F∧F, i.e. R_{μν}=Λg_{μν}+2(F_{μρ}F_ν^ρ−g F²/6).

## Where it stands after reading the literature (details: log.md)
- The *near-horizon* no-go is FALSE when the S² carries magnetic flux ("dipole charge" q≠0): extreme BTZ×S², any λ,
  known since arXiv:1308.6461. So (T) cannot be proved by a blanket near-horizon classification.
- Hence (T) splits: (a) q=0: is there a near-horizon no-go?  (b) q≠0: do *full smooth* solutions exist, and with what asymptotics?
- arXiv:2611.26287 (Nov 2026) has leading-order blackfold candidates for extremal AdS5 rings (q≠0), regularity left open.

## Checklist
1. [DONE, M1; parts B.1, D.1] Reduce EM-CS-Λ near-horizon eqs with U(1)² to ODEs; verify by CAS against full 5D field eqs; check vacuum
   limit = (Gameq),(Qeq),(P),(omega) of 1808.02727 and a known charged S³ solution (Colling–Liu / AdS2×S³).  [M1]
2. [DONE; parts B.1, D.2, D.3] First integrals and boundary conditions for ring topology; integrated identities.
3. [FAILED: the lemma is false (O1; Theorems B, B2); what survives is Theorem D] KEY LEMMA q=0: no S¹×S² near-horizon geometry for Λ<0.   [M2]
   Routes: (i) integrated identities + sign (6h); (ii) Sturm/maximum-principle argument for the k∥v case (6h);
           (iii) numerical scan of the BVP first, to know whether the lemma is even true (2h).
4. [DONE; section 0, C.1] q≠0: precise statement and proof that near-horizon no-go fails (explicit families, all λ; dyonic at λ=0).
5. [DONE for λ=0: Theorem A; impossible for λ≠0 with SO(3)xU(1) symmetry: Theorem E] q≠0: smooth FULL solutions. Routes: (i) cohomogeneity-1 flow AdS2×S²×S¹ → locally AdS5 (λ=0), analytic horizon,
           existence by analytic barrier argument (8h); (ii) same with validated (interval) integration (6h);
           (iii) flow from other homogeneous S¹×S² near-horizon geometries for λ≠0 (6h).
6. [DONE: Theorems C, E, F] q≠0, smoothness: scaling dimensions of deformations of AdS3×S² for Λ<0; does a smooth horizon force the exact
   AdS3×S² spacetime? Routes: (i) KK spectrum by hand+CAS (6h); (ii) numerical Sturm–Liouville (3h); (iii) transverse-
   deformation equations of Li–Lucietti (6h).
7. [DONE for all adopted parts; running for part H and Corollary F9] Fresh-context review of each claimed step (reviews/), then write solution/.


## Update (hour 2): outcome of the key lemma and new direction
- Item 3 [FAILED, precise reason]: the q=0 lemma is false. For k not parallel to v (v = Killing field vanishing at the poles) there is
  a proof of nonexistence for every lambda. For k parallel to v there ARE regular solutions with Lambda<0:
  bifurcation from the extreme Kerr string with |Lambda| g = eps^4 (1-lambda^2)/9 (so all |lambda|<1), and at lambda=1 a separate branch
  with sign-changing co-rotating electric potential (numerical). No near-horizon argument can therefore prove (T), with or without dipole.
- New decisive question: do FULL smooth solutions with S1xS2 degenerate horizon exist?
  R1 [DONE: Theorem A]: cohomogeneity-one, lambda=0: horizon AdS2xS2xS1 (dyonic), analytic horizon, flows to locally AdS5. Prove by monotonicity.
  R2 [FAILED, see O2: Theorem E]: same for 0<|lambda|<sqrt3/2 (warped AdS3 x S2 horizon) - only if R1 works and time allows.
  R3 [DONE: Theorem E, for all lambda != 0]: lambda=1: SO(3)xU(1) case: horizon must be AdS3xS2; exponents of l=0 deformations are 0.758<g0<1 and 1.155<n<2
     (hand calculation) => not smooth. To prove: "no smooth SO(3)xU(1) extremal ring in minimal gauged sugra", and consequences for the
     blackfold candidates of 2611.26287.
- Proof obligations now: (P1) existence theorem R1; (P2) zero-dipole near-horizon existence: IFT proof for |lambda|<1, validated numerics
  for lambda=1; (P3) R3; (P4) CAS checks of every identity used; (P5) fresh-context reviews.


## Status after the first round of reviews (written 2026-12-30, about 10:00 UTC; exact times in log.md)
Checklist items above: 1 [DONE, M1]. 2 [DONE: parts B.1, D]. 3 [FAILED: lemma false, see part B; what survives is Theorem D]. 4 [DONE: BTZxS2 known; dyonic lambda=0]. 5 [DONE for lambda=0: Theorem A, reviewed].
6 [DONE: Theorem C, reviewed; Theorem E for SO(3)xU(1) symmetry, review running]. 7 [DONE for A, B, C, D].

Obstruction notes
- O1 (key lemma, zero dipole): false for |lambda|<1. The integrated identity 2|Lambda| int Gamma = Phi* int{...} has no sign when k is parallel to v, and solutions bifurcate from the extreme Kerr string with |Lambda| g = eps^4 (1-lambda^2)/9.
- O2 (R2, extension of Theorem A to 0<|lambda|<sqrt3/2): impossible. The flow mode of the dyonic horizon has exponent n=1 only for lambda=0; for lambda != 0 the characteristic polynomial at n=1 is 16 mu^2 B0^2 |Lambda| != 0, the exponent
  moves into (0,1), and the horizon is not C^2. Proved as Theorem E.
- O3 (nonexistence in global AdS5 by local analysis): the local analysis fixes the solution only when the near-horizon geometry is known. Inhomogeneous near-horizon geometries exist (part B), and their transverse modes are not known in closed form.

Open steps, each with three routes and a time box
N1. |lambda|=1, zero dipole: turn the numerical near-horizon solutions (B.4) into a proof.
    (i) Newton-Kantorovich in the Legendre-coefficient Banach algebra with ball arithmetic (python-flint), 5 h; (ii) interval shooting from both poles + interval Newton, 5 h; (iii) perturbative branch at some limit of the family (Gamma(0)->0 or fold), 3 h.
N2. |lambda|=1, only U(1)^2 symmetry: does a smooth S1xS2 horizon admit a non-trivial smooth exterior, and is it locally AdS5?
    (i) numerical exponents at n=1 around the zero-dipole near-horizon geometries (is there a genuine outward mode?), 2 h; (ii) if yes: power series in r with spectral accuracy in x, Pade resummation, look for AdS5 asymptotics, 6 h; (iii) if no: look for an identity that proves it for all such horizons, 4 h.
N3. Global AdS5: (i) use N2 (ii) with regularity on the second axis; (ii) Raychaudhuri/Penrose-type argument for horizons whose first-order data are pure gauge, 4 h; (iii) literature check for new exact or numerical solutions, 1 h.
Priority: N2(i) first (cheap and decisive), then N1(i).


## Update (2026-12-30, about 11:40 UTC): outcome of N2, N3 and what is written next
N2 [DONE, negative for AdS5 asymptotics, numerical]. (i) zero-dipole horizons have a genuine outward mode at n=1; (ii) the exterior of the whole
   |lambda|=1 family computed (Taylor series in r, Pade): the S^1 shrinks along the axis, no AdS-like end. (iii) see O6.
N3 (i) [not possible: the second axis is not reached by the series]; (ii) [partly: see O7]; (iii) [DONE, nothing new].

Obstruction notes (continued)
- O4 (single drivers at exceptional type I parameters, (n,l)=(1,1),(1,2),(2,2), both signs): curvature F^2/2 grows without bound at some latitude. Not locally AdS5 (numerical).
- O5 (two waves, exceptional type I parameters of type P1 with n>=3, valid for every lambda): some latitudes always collapse; analytic reason: the orbit volume is modulated with alternating sign (log.md). Not locally AdS5 (numerical, 6 cases).
- O6 (classification "k not parallel to v => homogeneous horizon"): FALSE. Inhomogeneous purely magnetic horizons bifurcate from BTZxS2 at H=4L/(4+L), L=l0(l0+1), l0=2,4,6 (numerical; exist for every lambda). On all branches found the only sign-definite mode that
  expands the S^2 has exponent <1, so it is not smooth.
- O7 (Raychaudhuri argument): an extremal horizon whose exterior reaches a locally AdS region must have positive mean first-order expansion. This does not exclude BTZxS2, because the tilt v->v+c*phi^2 (locally pure gauge) has mean expansion c*k^2 != 0.
- O8 (pointwise maximum principle for A=ln of the 2D conformal factor and the magnetic potential): fails; at a critical point the inequality needs P_+ >= l/4, and the linear system has two towers of modes.

New line (positive direction, GLOBAL AdS5, all lambda) -- N4
N4. THEOREM F: a black ring with an inner disc and an outer axis cannot have a near-horizon geometry with a reflection symmetry (exchange of the two poles) unless this geometry has a non-gauge transverse mode that is odd under the reflection.
    For the homogeneous horizons (BTZxS2, all lambda; dyonic AdS2xS2xS1, lambda=0) this leaves only a countable set of parameters.
    Steps: F1 write the proof (analytic solutions) [DONE]; F2 numerical exponents for the inhomogeneous horizons [DONE]; F3 fresh-context review [DONE];
    F4 replace "analytic" by "smooth" (the conjecture says smooth) for homogeneous horizons. Routes for F4: (i) strong unique continuation at the degenerate horizon by a Carleman/resolvent estimate for
    the tensors grad F, grad Riem (no gauge choice needed), 5 h; (ii) mixed transport-elliptic system for the difference of two metrics in Gaussian null gauge, 6 h; (iii) harmonic decomposition and ODE uniqueness mode by mode in a fixed gauge, 5 h.
N1 [DONE later: Theorem B2]: computer-assisted proof of the zero-dipole horizons at |lambda|=1. It would not change the claim.


## Update (2026-12-30 12:48:47 UTC): state after the reviews of part F
- N4 (Theorem F, rings with an inner disc / global AdS5, all lambda): F1 [DONE], F2 [DONE, table F.5, one error found by a referee and corrected], F3 [DONE: reviews/review_F_1.md, review_F_2.md, both "correct after minor fixes"], F4 [DONE by route (i): Proposition F2 with the resolvent bound Lemma F3].
  Extensions made after the review (second reader needed): Lemma F5 (dyonic horizons with 0<lambda^2<3/4), second reflection of BTZxS2, part 1 without assumption (R2).
- N1 (zero dipole charge at |lambda|=1) [DONE by route (i'), Taylor models + Newton-Kantorovich in ball arithmetic]: Theorem B2, four members of the family, solution/code/thmB_lambda1_proof.py. Second reader needed.
- Steps before the end (all DONE, see below): S1 second readers for B.4, for the revised F with E.7 and the remark in D, and for reproducibility of all commands; S2 fix what they find; S3 last literature search.
- Open question that is worth numerical work while the readers are busy: Q1. For 0<|lambda|<1 the zero-dipole horizons of Theorem B (k parallel to v) have a genuine smooth outward mode at order n=1. Is the smooth exterior locally AdS5 for some lambda, i.e. does the counterexample of Theorem A have a relative with Chern-Simons term? For |lambda|=1 the answer was negative (numerical).
  Routes: (i) Taylor series in r + Pade along the lambda=0 and lambda=1/2 families away from the Kerr-string limit (tools exist in scratch/pde), 3 h; (ii) relaxation of the elliptic boundary value problem with smooth (integer power) expansion at the horizon, 6 h; (iii) perturbation theory in the rotation parameter around Theorem A at lambda=0, then continuation to zero dipole charge, 6 h.

## Update (2026-12-30 13:45:10 UTC): second readers finished, Q1 closed
- S1 [DONE]: reviews/review_B2_1.md, review_F_3.md, review_claims_repro.md, all "correct after minor fixes". S2 [DONE in the text, final check of the changed passages by a fresh reader still to be made]: E.7 rewritten with explicit assumptions and a shorter argument (only the interior of the orbit space is needed);
  Corollary F1 (III) for type I weakened to "(C3) or (CS0)"; Lambda=0 on the branch of Theorem B at |lambda|=1 now proved (identity (B6)); certificates also verified on complex balls in Gamma(0) and mu^2; hypotheses (R2), (R3), "g in C^2 and F in C^1" stated wherever the result is quoted; supersymmetric no-go theorems added to novelty.md.
- Q1 [CLOSED, no candidate found]. Route (i) was carried out (tools in scratch/pde/q1). Obstruction note:
  O9. The formal smooth exterior of an inhomogeneous horizon with Lambda<0 contains short waves. At order n the modes with exponent gamma close to n are excited with amplitude (source at large l)/(n-gamma). In all members examined (lambda=0.05, 0.1; five members, orders up to 70, N up to 288) they take over from n=14-30 on
      (l=40-130) and reach order one at r of about 0.8 in units where |Lambda|=1. Diagonal Pade approximants do not see such terms (they cannot represent r^33 growth), so "sigma_r r -> 3" found with them is an artefact. For |lambda|=1 the exteriors contract at the poles already at r=0.25.
      Lesson: a locally AdS5 exterior needs horizon data for which these sources vanish, as they do for homogeneous horizons (Theorem A).
  Routes (ii), (iii) are not pursued: (ii) solves a different problem (a boundary value problem has solutions with non-integer powers at the horizon), (iii) starts from Theorem A, whose flow mode has a non-integer exponent for lambda != 0 (O2).
- S3 [DONE 14:01 UTC]: last literature search before the end (queries and hits in log.md; novelty.md updated; nothing that settles the conjecture or contains one of our statements).

## Update (2026-12-30 14:20:49 UTC): step N5, and state after the final reader
- S2 [DONE]: reviews/review_final_1.md ("correct after minor fixes", no gap, 10 issues (the tenth added by the referee at 14:26 UTC), all worked in).
- N5. Prove the assumptions (R2) (Killing fields span a timelike direction outside the horizon) and (R3) (regular course of the two axes) for rings in global AdS5, instead of assuming them. Routes considered:
  (i) [DONE] adapt the lamination argument of Chrusciel-Costa (arXiv:0806.0016, Theorem 5.6) and Chrusciel (arXiv:0812.3424): null orbits form a lamination of the simply connected orbit space, crossed in one direction only by timelike curves; replace asymptotic flatness by "M is the domain of outer communication of a connected timelike conformal boundary on which some Killing field is timelike".
  (ii) [not needed] analyticity in the region where the orbits are timelike plus continuation. (iii) [not needed] keep (R2), (R3) as assumptions and test them on known solutions.
  Outcome: Lemma F6, Lemma F7, Corollary F8 (new section F.6); reviews/review_F6_1.md ("correct after minor fixes", no gap, 10 issues, all worked in; the referee's strengthening is used).
- N6. Theorem F without a reflection symmetry [DONE]: part 1 (a): a regular extremal ring always needs a non-gauge mode of integer order. Applied (numerically, n<=5) to the horizon without reflection symmetry of F.5.
- S4 [DONE 15:04 UTC: reviews/review_F8_1.md, "correct after minor fixes", no gap, 10 issues, all worked in; rebuild done; rerun of all commands: see log.md]: referee for the newest passages; then final rebuild, rerun of the changed commands, last look at all deliverables.
- Not pursued at 14:20 UTC, with reason ((a) was taken up again at 17:40 UTC as N10, with base points that are not affected by this objection): (a) nonexistence for whole families of inhomogeneous horizons by analyticity in the parameter. This would need a proof that no integer exponent persists along the family; at the bifurcation points of the squashed family infinitely many integer exponents occur (Pell equation), and for the zero-dipole family no member with exactly known exponents is available. (b) Exclusion of the exceptional parameters: the all-orders expansion has no obstruction there, so a global argument would be needed; none found.

## Update (2026-12-30 16:25:47 UTC): steps N7 and N8
- N7. Locally AdS5 exterior of a smooth horizon with only U(1)^2 symmetry and lambda != 0, in the one regime where the exterior is under analytic control: nearly planar zero-dipole horizons (wave number m -> infinity on the S1; the exterior is locally a boosted planar RN-AdS5 brane). [CLOSED, no candidate at |lambda|<=1; numerical, log.md 15:43 UTC]. Obstruction note:
  O10. Such horizons exist only for lambda^2>3/4. The boost beta of the local brane at a pole, in units of the boost beta_c at which the S1 direction becomes null at infinity, satisfies (beta/beta_c)^2 -> 1/(4 lambda^2-3) at the poles.
      This is >1 for sqrt(3)/2<|lambda|<1, exactly 1 for |lambda|=1 and <1 only for |lambda|>1. So for |lambda|<=1 the S1 is null or timelike at infinity next to the poles, and no acceptable locally AdS5 end arises. For |lambda|>1 there are formal candidates, but the approximation is not a proof and minimal gauged supergravity is not covered.
- N8. Extension of Theorem E and Corollary E2 (SO(3)xU(1) symmetry) from 0<|lambda|<=1 to all lambda != 0. Routes considered:
  (i) [failed] Raychaudhuri argument along the null generators orthogonal to the horizon sections: it gives S'<=0 for the expansion of a tilted section, but the tilted Killing field may be spacelike at infinity, so no contradiction. The same argument is inconclusive for rings in global AdS5, because the tilted field xi_c is timelike there next to the axis on which d/dphi2 vanishes.
  (ii) [DONE] first integrals of the Maxwell equations and of the (AB) Einstein equations, valid on every interval of timelike orbits: (E9)-(E14), Lemmas E2, E3. Result: the area radius of the S2 is non-increasing away from the horizon for every lambda != 0.
  (iii) [not needed] numerical integration for |lambda|>1 as evidence only (scratch/n8, solution/code/thmE_monotone.py).
  Referee started 16:12 UTC, report in at 16:47 UTC (reviews/review_E2_1.md): "correct after minor fixes", no gap; all nine issues worked in at 16:51 UTC. [DONE]

## Update (2026-12-30 17:48:10 UTC): N9 closed, N10 opened
- N9. Smooth non-gauge n=1 modes on INHOMOGENEOUS horizons with k not parallel to v and lambda != 0 (would give smooth exteriors not covered by Theorem E; a counterexample to the conjecture in minimal gauged supergravity if one of them were locally AdS5). [CLOSED, no counterexample found; numerical, log.md]. Obstruction note:
  O11. The only modes that enlarge the S2 everywhere have exponent n<1 on all branches followed (lambda=0.1 ... 0.5, amplitudes up to the end of the branch), with n -> 1 only for lambda -> 0, for S2 radius -> infinity or in the needle limit. The modes that do reach n=1 change the S2 radius with both signs, and the Taylor series of their exteriors show that the S2 collapses at finite distance where it shrinks at first order. No proof that this is so in general.
- N10. Theorem G: rigorous exclusion for whole families of inhomogeneous near-horizon geometries (fallback class "global AdS5", now beyond homogeneous horizons). Time box: until 2026-12-30 22:00 UTC including the referee. Steps:
  1. [DONE by route (i), written in parts/G_families.md, G.2; referee started 18:11 UTC] Family lemma: for a real-analytic family N_s with k not parallel to v, "no non-gauge integer exponent" is either false for all s or true outside a countable set. Routes: (i) elliptic complex (gauge -> perturbations -> equations) at fixed n, Hodge-type operator (KK*)^2+E*E, analytic perturbation theory with finite-dimensional reduction; (ii) gauge fixing (for example a de Donder type gauge) and analytic Fredholm theory for the quadratic pencil in n; (iii) only for the ODE systems with fixed Fourier mode 0: regular singular points at the poles, a determinant of a connection problem that is analytic in (n,s).
  2. [DONE, G.3 Step 4] Base points: BTZxS2 at irrational H. Along the curve of base points mu*h=(7H-20)/2, so all integer conditions are polynomials in H with rational coefficients; for |lambda|=1 they reduce to an elimination that can be done by hand (parity argument for (P3), one linear step for (CS)). Essential: the sign of h/B (with the other sign an n=1, l=3 mode would exist); checked in three ways (orientation, kernel of M(0,3), numerical exponents).
  3. [DONE, G.3 Steps 1-3] Existence of the branches: implicit function theorem (bifurcation from a simple eigenvalue) in the reduced system, constraint automatic.
  4. [script DONE (solution/code/thmG_families.py), referee running, document changes prepared in scratch/edits/apply_G.py] Script with the computer algebra and a numerical test of the exponents on members of the branch; referee; then adapt F.7 (c), header, README, status.json.
  Note (2026-12-30 18:16:03 UTC): routes not pursued for other inhomogeneous families, with reason: (a) family Phi=beta=0 (starts at rational H=4J/(4+J)): infinitely many exponents are integers at the starting point (Pell equation), so one would need the first-order shift of all of them in closed form. (b) Zero-dipole families: at the known end point (extreme Kerr string, Lambda=0) all exponents are integers, and the first shift appears only at order eps^2 to eps^4 of a degenerate 8-dimensional problem for each n.
  (c) Exceptional parameters of BTZxS2: the modes (P1) are the linear parts of exact solutions: g+Psi(r,theta) k*k with k=(d_v)^flat (null Killing field) and unchanged F solves the full equations if Psi solves one linear equation, whose solutions Psi=r^(n-2)P_l give exactly (P1) (computer algebra, scratch/n11/ks.py). They have constant scalar curvature, so such germs could be excluded. But H(n+1)(n+2)=K, i.e. (P2) at order n, holds for the same H as (P1) at order n+2,
  and the (P2) modes are not of this form (Psi dv*dv is not a solution). So for these parameters there remains a free amplitude for which no exact solution is known, and they cannot be removed from the exceptional set in this way.

## Update (2026-12-30 19:01:24 UTC): N10 done, N11 opened
- N10. Theorem G (parts 1 (a), 2). [DONE] Refereed (reviews/review_G_1.md, 'correct after minor fixes'), thirteen issues worked in, adopted in solution.md.
- N11. Theorem G for lambda=0 and all rational lambda. [DONE 2026-12-30 19:57 UTC: refereed (reviews/review_G2_1.md), all points worked in, adopted] Idea: for rings only the modes odd under a reflection matter, so the base point may have even modes of integer order. Steps:
  1. part 1 (b): perturbation theory restricted to odd fields. [written]
  2. base point: magnetic family Phi=beta=0. The branch starting with P_L has H=4J/(4+J), J=L(L+1); (P1) is (J/2)n(n-1)=l(l+1). If J/2 is a square, the equations (P1)-(P3) have finitely many solutions. L=8: only (n,l)=(2,8), (28,174), both even. L=49 has (2,49), odd: not usable. [done, exact]
  3. numerical check for lambda=0, 1, -1. [done]
  4. fresh-context referee. [DONE: reviews/review_G2_1.md]
  Time box: until 2026-12-30 21:00 UTC.
- Not pursued, with reasons: (a) a version for zero dipole charge (k parallel to v). No member with exactly known exponents exists; the limit eps->0 of part B (|lambda|<1) is the extreme Kerr string, where ALL exponents are integers, so infinitely many first-order shifts of coupled systems would be needed, and for |lambda|=1 there is no such limit. (b) Exceptional parameters by a focusing argument (18:30-18:50 UTC, on paper): for every compact cross-section S of the horizon some null geodesic orthogonal to S reaches infinity without focal point, so the mean first-order expansion must be positive. For k not parallel to v and only gauge modes at n=1 this fixes the sign of the tilt c>0 and nothing more: the helical section on which the expansion vanishes is not compact, and in global AdS5 its Killing field d_2+c xi is timelike near the centre of the disc, where the argument breaks down. So no contradiction, also not for locally AdS5 ends unless d_2+c xi is spacelike everywhere outside.

## Update (2026-12-30 19:30:36 UTC): N12, N13 opened
- N12. Corollary F9 (finite order, small horizons): exceptional parameters are no way out for rings with throat BTZxS2 and |Lambda|/B^2 -> 0. [DONE: written, extended by a first-order statement (part 2), refereed 21:41 UTC (reviews/review_F9_1.md), fixes worked in; ADOPTED 22:35 UTC]
- N13. Theorem H (zero dipole charge, i.e. purely electric charge): for lambda=0 all but countably many members of the family of Theorem B are not horizons of smooth rings in global AdS5. This withdraws the objection "(a) a version for zero dipole charge" above: at the end point eps=0 (extreme Kerr string) all exponents are integers, but their shifts can be computed in closed form, because the linearised equations on NHEKxS1 are solved by P_n, P_n' with rational coefficients. Steps:
  1. [DONE: written (scratch/draft_H/H_zero_dipole.md, H.2), refereed 21:55 UTC (reviews/review_H_1.md), fixes worked in] analytic perturbation theory for odd modes at fixed n (part 1 (b) of Theorem G covers k parallel to v? check), so that it is enough to show for each n that every odd exponent next to n moves.
  2. [done, exact, scratch/n15/thmH_zero_dipole.py] sector p_2=-1 (KK photon and axion; self-adjoint 3-component system): shifts a(n) eps^2 and O(eps^4). Routes: (i) closed-form perturbation theory with symbolic n; (ii) exact rational arithmetic for n<=n0 and bounds for n>n0; (iii) min-max comparison at a finite eps.
  3. [done, exact, same script] sector p_2=+1, p_x=-1 (graviton, photon, dilaton): splitting +-beta(n) eps^3 and shifts O(eps^4), with the 3D constraint for Lambda. Routes as in 2.
  4. [done, command 'sign' of the same script] nonvanishing of all coefficients for every n: exact values for small n, asymptotics with explicit error for large n.
  5. [DONE: written (same file, H.2, Steps 1-3), refereed, fixes worked in] extension to all but countably many lambda in (-1,1) by analyticity in lambda.
  Time box: decision whether it can be completed by 2026-12-31 08:00 UTC; everything including the referee by 2026-12-31 20:00 UTC. The present solution is not touched before that.

## Update (2026-12-30 21:15:10 UTC): N14 opened (near-horizon geometries CLOSE to BTZxS2, thin rings)
- N14. So far the statements on rings in global AdS5 need a near-horizon geometry that is exactly BTZxS2 (or lies on one of the families of Theorems G, H). The candidates of arXiv:2611.26287 only suggest that it is close to BTZxS2. Target: a U(1)^2-invariant near-horizon geometry S1xS2 that is close enough to BTZxS2 IS BTZxS2, (1) for every H=h^2/B^2 outside a discrete set of bifurcation values, (2) uniformly for |Lambda|/B^2 -> 0 (thin rings), lambda=0 and |lambda|=1 included. Then Theorem F and Corollary F9 apply to all rings in this regime.
  Steps:
  1. [done, by hand + sympy; kernel dimension also checked numerically with two independent codes] linearisation of (D4)-(D6) with the two ring conditions (equal omega and equal period at the poles) at BTZxS2, without parity assumption: kernel = scaling + change of H outside 2 theta0-type values. Routes: (i) by hand with Legendre functions + computer algebra; (ii) the matrix M(0,l) of part C at order n=0; (iii) numerical rank as a check.
  2. [done, written: J.2, J.3] local uniqueness by the implicit function theorem in C^1([-1,1]) (submersion onto the image; the zero set has the dimension of the BTZxS2 family).
  3. [done, written: J.4; route (i): Liouville solutions for every lambda, a rational five-parameter solution for |lambda|=1 verified as an identity; excluded values |lambda|=1/2, 4, 8, 13, ... (for 1/2 the statement is false, type II)] uniformity for Lambda -> 0: at Lambda=0 there is an additional kernel (rotation of the S2; at |lambda|=1 also an electric mode). The reduced equation is divisible by Lambda if these directions are tangent to exact Lambda=0 solutions. Routes: (i) explicit solutions (Liouville equations for Phi=0; for |lambda|=1 the five-parameter family of arXiv:1104.2260, to be checked); (ii) dimension count of geodesics in G2/SO(4); (iii) power series to high order as a check.
  4. [written: J.6 with Corollary J4 and Corollary J5 on the AdS5 candidates of arXiv:2611.26287; refereed 22:25 UTC, reviews/review_J_1.md] consequences for rings (Theorem F, Corollaries F8, F9), text, referee.
  [N14 DONE 22:35 UTC: refereed (reviews/review_J_1.md, 'correct after minor fixes'), all points worked in, own exact check of the referee's claim that |lambda|=4, 8, 13, ... must be excluded (command `excl`), adopted as part J]
  Time box: everything by 2026-12-31 14:00 UTC; if step 3 fails for |lambda|=1, state (2) without this value and record the obstruction.
  (2026-12-30 21:50 UTC: the text is scratch/draft_J/J_local_rigidity.md, planned as part J of solution.md. Corollary F9 was refereed (correct after minor fixes), revised, and extended by a first-order statement; the referee of part J also reads the new F9.)

## Update (Wed Dec 30 22:35:59 UTC 2026): N12, N13, N14 done; N15 opened (integration review)
- Corollary F9, part H (Theorem H) and part J (Theorem J, Corollaries J4, J5) are adopted into solution/solution.md (1953 lines), README.md, novelty.md, status.json. Backup of the version before: scratch/before_HFJ/. Two short remarks are new: exact wave solutions at the exceptional values (P1) (end of C.5), and why the values excluded in Theorem J cannot be admitted (end of J.4).
- N15. Checks of the assembled document. Steps:
  1. [done 23:05 UTC] rerun of all published commands (scratch/final/rerun_HFJ_1: version of 22:18 UTC; scratch/final/rerun_HFJ_2: the lines whose scripts changed afterwards).
  2. [done 23:08 UTC: 'correct after minor fixes', no wrong theorem, no gap] integration review by a fresh-context referee (brief: scratch/final/brief_final2.md; report: reviews/review_final_2.md): claims in section 0, README, status.json against the theorems; use of old parts by the new ones; numbers against outputs; the four passages that no referee has read in their present form (C.5 remark, H.9, J.4 remark, equation for X7 in F9).
  3. [findings worked in 23:12 UTC; the last full rerun on the final files stays open until nothing in solution/ changes any more] work in the findings; full rerun on the final files; md5 in log.md; final status.json.
  Time box: 2026-12-31 08:00 UTC.
- What stays open (obstructions, unchanged): rings in global AdS5 with the exceptional parameters of BTZxS2 (dense; local arguments cannot remove them, C.5) and with inhomogeneous near-horizon geometries outside the families of Theorems G and H (no classification, no exact exponents; for zero dipole charge at |lambda|=1 no member with known exponents exists).

## Update (2026-12-30 23:44:11 UTC): N15 steps 1, 2 done; N16 opened (open cell "lambda != 0, only U(1)^2 symmetry, locally AdS5 end")
- N16. Question: does a smooth solution with a degenerate horizon S1xS2 and a locally AdS5 end exist for lambda != 0 (minimal gauged supergravity included) when only U(1)^2 symmetry is required? This belongs to the target (the conjecture as stated does not say "global AdS5"; for lambda=0 Theorem A answers it, for lambda != 0 and SO(3)xU(1) Corollary E2 excludes it). Routes:
  (a) homogeneous throats at exceptional parameters (scratch/n21): [tested, no candidate] modes (P3) collapse where P_l<0, modes (P2) change the S2 only at second order and with changing sign. No proof of absence.
  (b) zero-dipole horizons of Theorems B, B2 (scratch/n22): [running] they have an even mode of order exactly n=1 that is not a gauge mode, so formal C-infinity solutions leave the horizon for each sign of its amplitude. To decide: do they reach a locally AdS5 end? Tools: zdflow.py (conformal gauge), zdflow2.py (orthogonal gauge, exact for the extreme Kerr string).
  (c) gluing / perturbation proof near lambda=0 (openness): needs one zero-dipole flow at lambda=0 that reaches AdS5. [open]
  Results so far (23:41 UTC): power series exist to order 60 (order-1 defect 9e-20, so n=1 exactly). |lambda|=1, Gamma(0)=0.30: the solution expands near the equator and collapses near the poles at r about 1.4. lambda=0.5, eps=0.9: singularity at the equator (r about 0.44: |d_1|^2 -> infinity, |d_2|^2 -> 0, e^(2nu) -> 0), regular at the poles. lambda=0.5, eps=0.6: expands everywhere as far as the resummation converges (r about 1.2).
  Obstruction seen: smoothness of all orders fixes every tidal amplitude A_l r^l P_l of the exterior field, so a C-infinity flow has only the sign of one amplitude free; nothing tunes the flow to the AdS end. For finite differentiability the amplitudes are free.
  Time box: 2026-12-31 08:00 UTC. Then: either a candidate (strengthen, referee, revise the table) or the numerical finding is written down precisely as such.

## Update (2026-12-31 01:56:19 UTC): state of N16
- Route (a): no candidate (unchanged). Route (c) (rigorous proof near lambda=0): failed for lack of a closed-form or validated flow; obstruction: the flow is a solution of an elliptic system on a half-strip with a degenerate end (horizon) and an AdS end; a proof needs (i) a lower bound on |n - exponent| for every integer n (small divisors in the power series at the horizon), (ii) validated enclosures of an 11-field nonlinear system in two variables out to infinity. Neither is feasible in the remaining time. So for lambda != 0 only numerical evidence can be given, and the claim must not use it.
- Route (b), numerical results:
  1. [done] Power series at the horizon exist to every order computed (up to 64), outer solution of the full equations to infinity (outer.py). lambda=0 and lambda=0.05: causal, locally AdS5 end (three runs with different grids at lambda=0.05).
  2. [done] |lambda|=1: about 80 flows from reflection-symmetric horizons (Pade), 3 of them with outer.py: all have closed timelike curves near the boundary. Obstruction in words: the forced angular momentum mixing C(inf) (from the Chern-Simons term) is of order one, while a causal end needs |C|<1 at every latitude; the minimum of the S1 norm tends to 0 from below when the equator of the horizon becomes a narrow neck.
  3. [corrected] lambda>1: undecided (marginal at lambda=1.2), not pursued.
  4. [open] check of the outer solutions by the independent 5D residual off the grid; one more member at lambda=0.05 and one or two at |lambda|=1.
  5. [open] short passage (labelled numerical), code in solution/code with commands in 99_reproduce, table cell in section 0, README, status.json; fresh-context review before adoption.
- Checklist after N16: N15 step 3 (full rerun on the final files, md5, final status.json).

## Update (2026-12-31 03:04:49 UTC): state of N16, corrects the section of 01:56 UTC
- Item 1 of 01:56 UTC is WRONG as written: the outer solutions (outer.py) for lambda=0 and lambda=0.05 are not the C-infinity solutions. At infinity their Legendre degrees >= 8 are fixed by the penalty term, so they have a horizon of finite differentiability only. Correct: [done] formal smooth solutions exist to every order computed and extend smoothly through the horizon; [open] whether they reach infinity.
- Item 2 of 01:56 UTC is too strong: the statements at infinity for |lambda|=1 rest on Pade values and on outer.py. Correct: [done] for |lambda|=1, |Lambda|Gamma(0)=0.254 the high-precision evolution shows a sign change of the S1 norm near the poles at r about 1.3 (closed timelike curves at finite r); [open] whether this solution reaches infinity.
- Item 4 is replaced by: [running] series of order 100 (500 nodes, 75 digits) for lambda=0 (member 23), lambda=0.05 (member 23), |lambda|=1 (member 8), then Cauchy evolution (zero_dipole_evolve.py) with increasing accuracy of the data. Decision rule: if the breakdown radius moves outward with the accuracy of the data, the solution goes on (and the end is read off); if it converges, the solution has a singularity at finite r. If neither is visible: undecided, say so.
- Obstruction, stated precisely: continuing the smooth solution outward from its power series is an ill-posed (elliptic) problem; an error of the data in degree L grows like exp(0.43*3.85*L) up to infinity, and the coefficient of order n and degree L contains 1/(n - exponent), so the quality of the solution changes erratically from member to member.
- Item 5 unchanged: short passage labelled numerical, code, commands, table cell, README, status.json, fresh-context review before adoption. Time box 08:00 UTC unchanged.

## Update (2026-12-31 07:33:02 UTC): N16, large horizons; time box extended to 2026-12-31 14:00 UTC
Reason for the extension: the test that was running when the time box was set has turned positive (see items 3 and 4), and its result changes the answer to the open cell "lambda != 0, locally AdS5 end, only U(1)^2 symmetry".
- 1. [done, numerical] Small zero-dipole horizons (S2 comparable with the AdS length; lambda=0, 0.05, |lambda|=1, with and without reflection symmetry): the smooth solutions do not reach an AdS5 end. The two candidates of the scan (lambda=0.05) were false positives.
  - Correction (2026-12-31 08:29:21 UTC): these computations used the orthogonal gauge, whose growth rates are wrong at large radius (item 3). Recomputed in conformal gauge for four reflection-symmetric horizons (|lambda|=1; lambda=0.05 twice; lambda=0): they still become singular before the boundary, but with a smaller margin. The scan is repeated in the new gauge (163 horizons, running).
- 2. [done, numerical] Large horizons (S2 >> AdS length, locally AdS2 x R^3 with a weak static modulation) exist for |lambda|>sqrt(3)/2; averaged equations, starting values, Newton on the full equations (lambda=0.9 to 3).
- 3. [failed, precise reason] Series in the orthogonal gauge: cannot reach the boundary at any resolution, because the gauge functions nu, bt have a slowly decreasing spectrum that does not depend on r (first-order equation with real characteristics), and its truncation excites modes that grow like r^(k_L). An apparent success with 30 orders (06:55 UTC) was an artefact of the low order.
- 4. [done once, to be confirmed] Conformal gauge with Galerkin truncation (cgal.py) and robust Pade resummation (cmed.py): lambda=1.75, V0=-7, n=16: the solution reaches the AdS5 boundary, S1 spacelike everywhere, (d_1,d_2) block positive definite. To do: (a) N=400, 80 orders; (b) second horizon; (c) residual close to the boundary; (d) |lambda|=1: sign of the S1 norm near the poles at the boundary (leading order: exactly the critical case, so finite-size corrections decide).
  - State (2026-12-31 08:29:21 UTC): (a) done, confirmed (N=400, 80 orders). (c) done: residual of the 5D equations 7e-7 at 0.6 r_inf, 1e-3 to 2e-3 at 0.8-0.95 r_inf (noise of the Pade approximants in the highest degrees). (d) done: at |lambda|=1 the S1 norm is negative near the boundary (min -0.30, N=300 and N=400), closed timelike curves; an identification with a time shift does not help for a reflection-symmetric solution. (b) second horizon: same picture, but the run at N=400 has too much noise in the highest degrees; N=480 is running.
  - State (2026-12-31 09:23:36 UTC): scan of 163 small and medium horizons finished (both signs of the amplitude): in every case the sums break down before z=0 is reached at any latitude; the one candidate (|lambda|=1, |Lambda|Gamma(0)=0.32, six waves) recomputed with higher resolution: z=0 only at one latitude, S1 norm negative before. (b) done, confirmed with N=480: same picture as for the first horizon. In addition one horizon at lambda=1.2 (N=520): also positive. Items 1 and 4 are complete.
- 5. [in progress: draft scratch/n22/pubN/N_numerics.md written, numbers being re-derived with the publication programs] Part N of solution.md (numerical, clearly labelled), programs and data into solution/code, fresh-context review, then adoption. Claim type stays "negative result": the theorem covers lambda=0; for lambda != 0 only numerical evidence.
- Rule: if (a) or (b) fails, part N says "undecided" for large horizons and gives the numbers.

## Update (2026-12-31 09:44:47 UTC): N16 item 5 in review; N17 opened (same open cell, all lambda at once, |lambda|=1 included)
- N16 item 5: part N is written and built into a staging copy (scratch/n22/stage); fresh-context review and a rerun of all its commands are running. Adoption after the review.
- N17. Question: does one of the smooth solutions that leave BTZxS2 at an exceptional parameter value reach a locally AdS5 end? In the sector with F=dA_phi^dphi and ISO(1,1)xU(1) symmetry (string metric e^(2A)(-dtau^2+dzeta^2)+g_3) F^F=0, so a solution holds for EVERY lambda; with momentum added (extremal BTZ) the S1 has norm e^(2A)P>0, so there are no closed timelike curves. Only the modes (P3) occur in this sector. The test of 2026-12-30 (N16 route (a), O4) covered only (n,l)=(1,1), (2,2) with short series, before the conformal gauge and the Pade evaluation existed.
  Routes: (a) planar limit H->4 (S2 much larger than the AdS radius): stripes cos(k chi), k fixed by n and the branch of (P3): one solution for each (n, branch), decides all large l; (b) S2: series in r with polynomials in x=cos(theta) for all (n,l) with n<=3, l<=8, both branches, both signs; (c) if a candidate appears: higher resolution, 5D residual with the independent routine, then part N gets a further section and a second reading.
  Decision rule: the solution reaches the AdS5 boundary at all latitudes (4|dz|^2/|Lambda|=1) -> candidate; collapse (e^(2nu) or the S2 radius -> 0) at some latitude for every case -> one paragraph in N.6, labelled numerical. Time box: 2026-12-31 14:00 UTC.

## Update (2026-12-31 10:27:31 UTC): N18 opened, top priority (target: rings in GLOBAL AdS5); N17 paused
- N18. Statement to prove (part K of solution.md): (K1) Lambda<0, any lambda: no smooth extremal black ring in global AdS5 (definition F.6, conformal class of -dt^2+dOmega_3^2 on scri, no closed timelike curves) is purely magnetic (sigma-invariant: A=A_1 dphi^1, d_1 orthogonal to xi and d_2). No exceptional parameters. (K2) Corollary: if such a ring (no assumption on the field) has a BTZxS2 throat, then (CS) or (CS0) holds for some n>=1; together with Corollary F1 (I) two of the conditions (C3), (CS0) must hold at the same h.
  Steps: [x] equations for u, w (computer algebra); [x] identity on the horizon (computer algebra); [x] tests (flat ring; magnetic family); [ ] classification of the case |xi|^2=O(r^3): N=BTZxS2 (first integral, cubic Q); [ ] positivity of w, behaviour of u at scri, at the rod, at the axes; [ ] nodal domains and planarity; [ ] infinite order: unique continuation (steps 5, 6 of F2); [ ] K2: sigma-invariance of all Taylor coefficients if no sigma-odd mode exists, then F2 and F4; [ ] table of double coincidences (|lambda|=1, 0, 1/2); [ ] fresh-context review; [ ] adoption.
  Routes if a step fails: (a) assume causality (g(d_2,d_2)>0) instead of deriving it; (b) restrict to C^infinity horizons (as in F); (c) state K1 with the number of sign changes of |xi|^2 on scri as a hypothesis.
  Time box: written by 12:30 UTC, reviewed by 15:00 UTC, adopted by 18:00 UTC.

## Update (2026-12-31 10:55:29 UTC): N18 written, in review; N16 reviewed, being corrected
- N18: [x] case |xi|^2=O(r^3) (Lemma K4); [x] boundary values of beta and u (K.3); [x] nodal domains (Lemma K2; two points suffice); [x] infinite order (K.6, Case 2); [x] Corollary K5 (arbitrary fields, throat BTZxS2); [x] Corollary K6 (generic lambda) and table of coincidences; [ ] fresh-context review (running); [ ] adoption into solution/, header, README, novelty, reproduction.
- N16: review_N_1.md received; [ ] corrections; [ ] adoption.
- N17: [ ] evaluate the remaining files run3/*.ev (low priority).

## Update (2026-12-31 11:11:45 UTC): N16 finished
- N16: [x] corrections after review_N_1.md; [x] adoption of part N (numerical) into solution/, README, novelty, reproduction. [ ] complete rerun together with part K at the end.
- N18: [ ] fresh-context review of part K (running since 10:55 UTC).

## Update (2026-12-31 11:34:29 UTC): N17 finished; obstruction note for general fields (N18)
- N16: [x]. N17: [x] all 55 modes evaluated, no candidate for a smooth solution from BTZxS2 to an AdS5 end.
- N18: [ ] fresh-context review of part K (running since 10:55 UTC); [x] search for |lambda|=1, complete in the second condition; [x] draft of the adoption script; [ ] corrections; [ ] adoption; [ ] second reading of the final text by a new referee; [ ] complete rerun of all commands.
- OBSTRUCTION NOTE (extension of Theorem K from purely magnetic to arbitrary fields; hand calculation, not verified by a program, not claimed). Three steps of the proof use that u=-|xi|^2/g(xi,d_2) obeys an equation without source. For general fields: (i) Replace u by the two roots s_+, s_- of |xi+s d_2|^2=0, measured orthogonally to d_1. They obey an elliptic equation without zeroth-order term, but with a source that has one sign by the null energy condition (>=0 for s_+, <=0 for s_-). So only a one-sided maximum principle holds: components of (xi timelike) must reach the axis or infinity, but regions where xi is spacelike may be enclosed near the horizon if there is an electric field or rotation in the S2. Lemma K2 (at most one change of sign, in one direction) is lost. (ii) The horizon identity (K12) becomes (Q y'-Q' y+y^2/2-Q S)'=-6 l Gamma y+S(y-Q') with S>=0 built from the same electric and rotational terms, so int Gamma y dx=0 is lost, too. (iii) With both weakened no contradiction remains. The same for the two special cases tried: zero dipole charge (k parallel to d_1) and static rings; no short global argument was found there. So the global-AdS5 case stays open for rings that are not purely magnetic, except as stated in Theorems F, G, H, J and Corollaries K5, K6.

## Update (2026-12-31 11:55:58 UTC): N18, part K in solution/
- N18: [x] fresh-context review (review_K_1.md: correct after minor fixes); [x] corrections; [x] extension to horizons that are not smooth, condition (R1') (route: leading term of u on the cylinder; time box 2 h, used 0.3 h); [x] adoption into solution/ (11:55 UTC); [ ] second fresh-context referee: new K.1 (R1'), K.6, K.8, longer searches in K.7, summaries (section 0, README, status.json); [ ] corrections; [ ] complete rerun of all commands (N15 step 3), final status.

## Update (2026-12-31 12:34:20 UTC): second report on part K; N19 opened (target: rings in GLOBAL AdS5)
- N18: [x] second fresh-context referee (review_K_2.md: correct after minor fixes, no gap); [ ] corrections (2 must-fix, 5 should-fix, 4 suggestions); [ ] adoption of the additions Lemma K0, K.9 (Corollary K7), remark in D.1 after a referee has read them.
- N19. Theorem L (part L of solution.md): extremal rings in global AdS5 with a reflection symmetry, no other assumption on the field. (S0) static: xi orthogonal to d_1, d_2; (S1) no rotation along the S2: d_1 orthogonal to xi, d_2; (S2) no rotation along the S1: d_2 orthogonal to xi, d_1. Statement: (1) no static ring, every lambda; (2) lambda != 0: (S2) impossible; (3) lambda=0: (S1) impossible; (4) lambda != 0, smooth: (S1) impossible except possibly for type II throats (lambda^2<3/4) or BTZxS2 with (CS0); no exception for |lambda|=1.
  Steps: [x] near-horizon lemma L1 (hand); [x] flux identities and Maxwell equations (computer algebra); [x] argument at the circle R and at the horizon (hand); [ ] write-up with every step checked again; [ ] program thmL_equations.py; [ ] arXiv search for related nonexistence results; [ ] fresh-context referee; [ ] corrections; [ ] adoption.
  Routes if a step fails: (a) restrict to C^infinity horizons (Taylor coefficients, Proposition F2); (b) state (3), (4) with 'no electric field at the horizon' as an extra hypothesis; (c) keep only (1), (2), which need the near-horizon analysis and Maxwell's equations only.
  Time box: written by 15:30 UTC, reviewed by 18:00 UTC, adopted by 20:00 UTC (2026-12-31).
- N15 step 3: [ ] complete rerun (22 of 24 lines finished); afterwards only the lines whose code changes.

## Update (2026-12-31 13:02:17 UTC): staging copy ready for the referees
- N18: [x] corrections of review_K_2.md (staging copy); [ ] adoption together with N19.
- N19: [x] write-up (part L); [x] program thmL_equations.py; [x] arXiv search; [ ] fresh-context referee A (part L, Lemma K0, K.9, remark in D.1, short passages never refereed); [ ] fresh-context referee B (section 0, README, novelty, reproduction, consistency of the whole document); [ ] corrections; [ ] adoption.
- Lemma K0 now needs F^F=0 only; so Theorem K covers every extremal ring in global AdS5 with F^F=0 (with (R1'), (A1), (A2)).
- N15 step 3: [x] complete rerun, all 24 lines exit 0; [ ] rerun of the lines whose code changed (Theorem K/L lines) after the adoption.

## Obstruction note (2026-12-31 13:15:25 UTC): the exceptional cases of Theorem L, part 4 (lambda != 0, no rotation along the S2)
- Open after Theorem L: (S1) with lambda != 0 and a throat of type II (lambda^2<3/4) or BTZxS2 with (CS0). Does not occur for sqrt3/2<=|lambda|<=1, so minimal gauged supergravity is not affected.
- Attempt (global argument instead of Taylor coefficients). Let a=A_2-A_2|_R, b=A_v-A_v|_H, P=g(xi,xi), Y=g(xi,d_2), Z=g(d_2,d_2), D=Y^2-PZ, * the Hodge operator of the orbit space. For lambda != 0 the flux functions of Lemma L2 are not constant along the curves A_1=const, but g_+2mu a and h_-2mu b are; with their values on R and H this gives exact first-order equations on all of M:
  da = 2mu/(|d_1| sqrt D) (Y a - Z b) *dA_1,   db = 2mu/(|d_1| sqrt D) (P a - Y b) *dA_1,   hence   d(ab dA_1) = 2mu |dA_1|^2 (Z b^2 - P a^2)/(|d_1| sqrt D) vol.
  The boundary terms vanish on R (a=0), H (b=0), the axes of d_1 (dA_1=0), and at infinity if F(d_1,.)=0 there. So if xi is nowhere spacelike (P<=0 on M), then a=b=0, the ring is purely magnetic, and Theorem K excludes it.
- Precise gap: P>0 somewhere in M is not excluded. For the null vectors n=xi+u_+ d_2, u_+=(-Y+sqrt D)/Z, the Einstein equations give lap u_+ - (Z/sqrt D)|grad u_+|^2 = R(n,n)/sqrt D = 2|i_n F|^2/sqrt D >= 0: u_+ has no interior maximum, but it may have interior minima, so the electric field itself can create a region P>0 (u_+<0). The equations for (a,b) are those of a self-dual massive vector field on the magnetic background; stationary 'hair' of this kind in a region where xi is spacelike is not excluded by any sign argument that we know, and for BTZxS2 with (CS0) the linearised equations do have such a mode at the horizon. Checked by computer algebra: scratch/final/v3/obst/check_firstorder.py (5 lines, all True).
- Decision: the exceptions stay in the statement of part 4. Nothing of this goes into solution/ (no side results).

## Update 2026-12-31 13:46:19 UTC: Theorem L without exceptions (N19, last step)
- The obstruction note of 13:15 UTC above (exceptional cases of Theorem L, part 4) is SUPERSEDED for rings in global AdS5: the first-order equations written there have a further consequence at the axis of d_2 (alpha'=0, P_0 b_1=mu alpha n_0, P_0 b_1'=mu alpha n_0', so P_0'=0 unless alpha=0), and g(xi,xi) cannot be constant along this axis because it tends to -infinity at the conformal boundary. Idea of the referee of part L (review_L_1.md, c1), derived again by hand. For locally AdS5 ends there is no such axis, and the exceptions stay (Proposition L3).
- N19: [x] referee A (review_L_1.md); [x] referee B (review_final_3.md); [ ] referee C (short passages, review_rest_1.md, running); [x] corrections of A and B in the staging copy; [x] new part L, programs, summaries (staging copy).
- N21 (time box 2 h, until 15:45 UTC): [ ] new fresh-context referee for the new part L, the corrected Lemma K0, K.9 and the changed summaries (reviews/review_L_2.md); [ ] corrections; [ ] corrections of referee C; [ ] adoption into solution/ with scratch/final/v3/adopt_v3.py; [ ] rerun of thmK/thmL programs on the final files; [ ] final status. After that the run can end.

## Update 2026-12-31 14:23:08 UTC
- N19 (Theorem L), N21: [x] referee C (review_rest_1.md, 'correct'); [x] fresh referee for the new part L (review_L_2.md, 'correct after minor fixes', no gap); [x] corrections; [x] adoption into solution/, README.md, status.json; [ ] last rerun of the K/L programs on the adopted files (scratch/final/rerun_v5, running); [ ] final check of all deliverables.
- Open after this (not settled, stated in section 0 and README): rings in global AdS5 with F^F != 0 that rotate along the S2 (for lambda != 0 along both circles) and have an exceptional parameter or an inhomogeneous near-horizon geometry outside the families of Theorems G, H; for lambda != 0 locally AdS5 ends with only U(1)^2 symmetry in the same two cases.

## Final state 2026-12-31 14:28:29 UTC
- N19, N21 finished: [x] last rerun (scratch/final/rerun_v5, exit 0, all True); [x] final check of the deliverables. All items of the plan are done, failed with a stated reason, or listed as not pursued. Nothing is running.
- Target: refuted for lambda=0 with locally AdS5 ends (Theorem A); proved for lambda != 0 with SO(3)xU(1) symmetry (Theorem E); for rings in global AdS5 proved in the cases of Theorems F, G, H, J, K, L, not in general. The precise obstructions for the rest are in section 0 ('What is not settled') and F.7.

## Update 2026-12-31 14:42:41 UTC: stale boxes closed; N22 opened
- *Boxes above that still show "[ ]"* (items N15 step 3, N16, N17, N18, N19, N21 in the updates of 2026-12-31 10:27 to 14:23 UTC): every one of them was completed in a later update (N15/N16: 11:11 and 13:15; N17: 11:34; N18: 12:4x to 13:46; N19, N21: 14:23 and 14:28 UTC; see log.md). They are kept as written, as a record; none is open.
- **N22 (part of the target: minimal gauged supergravity, |lambda|=1, rings in global AdS5).** For |lambda|=1 the only known near-horizon geometries S1xS2 with zero dipole charge and Lambda<0 are those of Theorem B2. That they belong to no smooth ring in global AdS5 is known only numerically (F.5: no odd non-gauge mode of integer order n<=12, sample members). *To prove:* for all but countably many members of the real-analytic curve of Theorem B2 through Gamma(0)=0.30 (|Lambda|=1) all odd modes of all orders n>=1 are gauge modes; then Theorem F, part 1 (b), excludes them.
  Routes:
  (i) [failed, 14:42 UTC] a limit of the curve in which all exponents are known exactly (as in part H). *Reason:* numerically the curve has no such end: for Gamma(0) -> 0.4577 rotation and electric field vanish and the poles become singular (static vacuum solution of Kasner type), on the other side it turns back at Gamma(0)=0.249 and runs to ever larger S2 with more and more waves. It does not start at a Lambda=0 solution either: by (B5), (B6) this needs c6*int(Gamma)+I5*J=0, but on the Lambda=0 curve Phi>0 (near the extreme Kerr string), so the bracket is positive.
  (ii) [time box: decision on feasibility until 16:30 UTC] *complexification:* continue the family to complex Gamma(0)=g_c. There the conformal length chi_1=int_0^1 dx/sqrt(Q) is complex, the mode equations of order n are (d_tau^2+n^2 chi_1^2+n A+B d_tau+C)u=0 with Im(n^2 chi_1^2) of order n^2, so a resolvent bound excludes all n>=n_0 with an explicit n_0; the orders n<n_0 are checked one by one in ball arithmetic at g_c. By analyticity the statement follows for all but countably many real members. Steps: (a) linear system in conformal gauge, regular at the poles, checked against the exponents of F.5; (b) numerical estimate of n_0; (c) reduction of modes to this gauge (hand); (d) certified family on a path from real g to g_c (Arb); (e) certified bounds for A, B, C (Arb); (f) certified non-degeneracy for n<n_0 (Arb); (g) write-up, fresh-context review, adoption.
  (iii) [only if (ii) fails] explicit WKB estimate for real members (heavy).
  Rule: if (b) gives n_0>300 or (d) is not feasible, stop and write the obstruction note; the deliverables stay as they are.

## Update 2026-12-31 18:19:22 UTC: N22, state of the steps
- Decision on feasibility (time box 16:30 UTC): positive at 16:05 UTC (leading-order estimate n_0=31 at g_c=0.30-0.10i).
- (a) linear system: [x] derived, exact checks, 50 of 50 odd exponents agree with thmF_modes.py. (b) [x]. (c) reduction by hand: [x] written (text/M_v2.md, M.2), not reviewed.
- (d) family: first route (discs of radius 1e-5 in g, parameters as intervals) [failed: beyond Im g about -0.02 the remainder at the pole is not controlled; with 1e-5 steps the wrapping of the parameter balls cannot be avoided]; second route (g as a series variable, degree 8) [x] 37 discs certified and glued.
- (e) bounds for all orders n>=60: [x], after the repair of a gap (parity of the variable a, see log.md 18:19 UTC). (f) orders n<=62: [x].
- (g) [ ] text of part M; [ ] fresh-context review -> reviews/review_M_1.md; [ ] corrections; [ ] adoption into solution/ (header, B, B.4, F.5, F.7, H.1, README, novelty, status); [ ] rerun of the new command lines from solution/code. Time box: review started by 19:15 UTC, adoption by 02:00 UTC. If the review finds a gap that cannot be closed by then, the deliverables stay as they are and the obstruction is written here.

## Update 2026-12-31 18:24:51 UTC: N22 (g)
- [x] text of part M (scratch/n25/text/M_v3.md). [>] two fresh-context reviews running since 18:24 UTC (review_M_1.md: mathematics; review_M_2.md: programs). Meanwhile: integration of part M prepared in the staging copy only (scratch/final/v3/stage), not in the deliverables.

## Update 2026-12-31 19:40:39 UTC: N22 (g)
- (Correction of the previous entry: the integration is prepared in scratch/final/v4/stage, not in v3/stage.)
- [x] reports review_M_1.md and review_M_2.md: both 'correct after minor fixes', no gap. [x] corrections (text M_v6.md, programs pub3).
- [>] addition (c) to Theorem M: orders n<=59 for the four given horizons of Theorem B2 (thmM_members.py), because (b) says nothing about a single given member. If an order cannot be decided, (c) is restricted to the decided ones.
- [ ] third fresh-context referee for (c), M.7, the changed Step 5 / M.6, the integration into the whole document and the literature statements of 18:34 UTC -> reviews/review_M_3.md (time box: started by 21:00 UTC, finished by 23:00 UTC). [ ] corrections. [ ] adoption into solution/, README.md, status.json (by 02:00 UTC). [ ] rerun of the new command lines from a fresh copy. [ ] final check.
- Obstruction that remains (stated in M.1): at real g the number int dx/sqrt(Q) is real and the energy estimate for n>=60 has no positive term; so for a single given horizon the orders n>=60 are not controlled, and exceptional values of g exist numerically.

## Update 2026-12-31 21:31:38 UTC: N22 (g), adoption
- [x] (c) of Theorem M: all 236 cases (four horizons of Theorem B2, n=1..59) excluded in ball arithmetic.
- [x] third fresh-context referee (reviews/review_M_3.md, 'correct after minor fixes', no gap). [x] corrections. [x] adoption of part M into solution/, README.md, status.json, novelty.md (21:31 UTC).
- [>] rerun of the published commands of part M from a fresh copy (scratch/final/rerun_M_1; thmM_members.py running). [ ] final check of the deliverables. After that the plan has no open item.
- What stays open, with the precise obstruction: (1) exceptional members of the curve (they exist numerically: n=1 at g=0.3007, n=2 at 0.3185 and 0.3400, n=3 at 0.2944), so no interval of g can be excluded with the odd modes alone; (2) for a single given horizon the orders n>=60: at real g the number int dx/sqrt(Q) is real, the energy estimate of M.5 has no positive term, and exponents must be expected to come arbitrarily close to integers as n grows (numerically already 49.00006 for g=0.35; heuristic, their spacing is asymptotically constant), so an asymptotic formula with an error term cannot decide all n; (3) other zero-dipole horizons at |lambda|=1 (4 to 8 for the same Gamma(0) in the scan of N.6), which are not known to lie on the curve.

## Final state 2026-12-31 22:58:09 UTC
- N22 (Theorem M: zero-dipole horizons in minimal gauged supergravity) closed: [x] proof, [x] three fresh-context reviews, [x] corrections, [x] adoption, [x] rerun of all published commands of part M (scratch/final/rerun_M_1, exit 0) and a sample on the adopted files (rerun_M_2), [x] final check. (The boxes of N22 that still show "[ ]" or "[>]" in the updates of 14:42, 18:19, 18:24, 19:40 and 21:31 UTC were completed later; they are kept as a record.)
- All items of the plan are done, failed with a stated reason, or listed as not pursued. Nothing is running.
- Target: refuted for lambda=0 with locally AdS5 ends (Theorem A); proved for lambda != 0 with SO(3)xU(1) symmetry (Theorem E); for rings in global AdS5 proved in the cases of Theorems F, G, H, J, K, L, M, not in general. The precise obstructions for the rest are in section 0 ('What is not settled'), F.7 and M.1.
