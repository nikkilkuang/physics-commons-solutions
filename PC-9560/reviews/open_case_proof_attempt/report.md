> **Header added for the submission.** AI reviews by fresh-context subagents of the same model (Claude Opus 5.6) during the run; not independent, not human. This file is an attempt at the open case written by one of them, the run's file. It is unchanged. It refers to the text as it was at the time of the report (section, line and equation numbers may have changed since), and it may name files of the run folder that are not in these materials (`plan.md`, `log.md`, `status.json`, `scratch/`, `sources/`). The session of the subagent is in `trace/subagents/` (see `reviews/README.md`).

---

# Attempt at the open statement (O): report

Start 06:42:33 UTC, time box 30 min. **Result: no proof of (O).** One idea that I did not find in the notes (Section 1), with one lemma proved and three gaps; the gaps are essential.
Disclosure: I searched plan.md / contact_notes.md at 06:55:22, i.e. after about 13 minutes, not 15 as asked. The idea of Section 1 was formed before that search, but its tests and the write-up came after it.
What is checked by machine: formula (1) (40 random jets), the second-order tests in 1.5. Everything else, including Lemma A, is by hand and unreviewed. No literature check (no network), so I do not know whether the envelope idea is new outside these notes.

## 1. Best idea: use the gauge freedom of Jang's equation and take an envelope

Jang's equation has infinitely many solutions near infinity (one for every inner Dirichlet datum). A neck in g+df^2 for ONE solution f is not a barrier for (g,K), because f is not constant on it.
But take ALL solutions f and the union of the regions inside their necks: at a boundary point of the union the neck is stationary under all changes of f, and this forces d(f|_T) = 0 there, which is exactly what makes H <= |P|.

**1.1 Formula.** T = boundary of E, normal nu out of E, f a solution of Jang's equation near T, gbar = g+df^2, tau = f|_T, L = sqrt(1+|d tau|^2), sinh z = f_nu/L, P = tr_T K, om = K(nu,.)|_T, q as in A.4. Then

    (1)  theta_f(T) := Hbar - q(nubar) = H cosh z - P sinh z - < dz - om, d tau >/L .

(`check_boundary_formula.py`. Notes 58 have "+ om"; the correct sign for om = K(nu,.) is "- om". There om = 0, so nothing changes there.)
If theta_f(T) = 0 and d tau(x) = 0, then H(x) = P(x) tanh z(x), so |H(x)| <= |P(x)|.

**1.2 Class.** F = all pairs (E,f): E compact, smooth, contains a neighbourhood of S_r; T = dE in int X; f solves Jang's equation on X minus E_0, where E_0 = {x in E : dist(x,T) >= s} for some small s; f -> 0 at infinity; theta_f(T) = 0;
the linearisation LL of T -> theta_f(T) has principal eigenvalue > 0. E* := closure of the union of all these E.

**1.3 Lemma A (proved).** *If x in dE* lies on T for a pair (E,f) in F, then d(f|_T)(x) = 0, hence |H_T(x)| <= |P_T(x)|.*

Proof. The Jang operator contains only df and the Hessian of f, so its linearisation J has no zeroth-order term, and the Dirichlet problem for J on X minus E_0 (data on dE_0, decay at infinity) is uniquely solvable. By the implicit function theorem every small phi on dE_0 gives a solution f_phi = f+phi on dE_0,
and, since LL is invertible, a surface T_phi near T with theta = 0; again (E_phi,f_phi) in F. Let psi = d/de f_{e phi}, so J psi = 0, and let eta be the normal speed of T_{e phi}: LL eta = -D(psi), D(psi) = d/de theta_{f+e psi}(T).
E_{e phi} is contained in E* and x is in dE*, so eta(x) <= 0 for all phi, and eta(x) = 0 by linearity. With the Green function G(x,.) of LL this says: int_T G(x,y) D(psi)(y) dy = 0 for all phi.
 - *Density.* {psi|_T} is dense in C^infty(T): if a distribution k on T kills all of them, solve J^* v = k delta_T, v = 0 on dE_0, v -> 0. Green's formula gives also zero conormal derivative on dE_0, so v = 0 in the collar between dE_0 and T (unique continuation);
   v is continuous across a single layer, so v = 0 on T from outside, and v = 0 outside by uniqueness. So k = 0.
 - *Symbol.* psi_nu = Lam(psi|_T), Lam the Dirichlet-to-Neumann map of the OUTER region, with principal symbol lam(y,xi), Re lam != 0 for xi != 0. So D is a pseudodifferential operator of order 2 in u = psi|_T; by (1) only -<d(delta z),d tau>/L has order 2, with symbol
   -(i<xi,d tau>/(L cosh z)) (lam/L - i f_nu <d tau,xi>/L^3).
 By density the distribution D^*G(x,.) is 0. If d tau(x) != 0, its principal symbol at y = x is a nonzero symbol of order 2 divided by the symbol of LL, so it is singular at x: contradiction. So d tau(x) = 0, and (1) gives the rest. QED

**1.4 What would follow.** If S_r is in int E* and every x in dE* is attained as in Lemma A, then E* is touched from inside at every boundary point by a smooth region with H <= |P|, which should give a horizon strictly enclosing S_r by Eichmair's theorem (gap G3). Note that K may be arbitrarily large; no bound on R_g is used.

**1.5 Tests.**
 - *Schwarzschild neck* (K = 0, T_0 the horizon). f = 0 is admissible, d tau = 0, T = T_0. For f = e psi the neck moves by eta, LL eta = e^2 <d psi_nu, d psi>, LL = -Lap + e2, e2 = -Ric(nu,nu)-|A|^2. DEC and Gauss give e2 <= K_T (Gauss curvature).
   On the round unit sphere (K_T = 1; Schwarzschild: e2 = 1, psi_nu = -(l+1/2) psi) the quadratic form psi -> eta(x) is negative definite for e2 = 1 and 10 (l <= 21, m <= 2): to second order all nearby Jang necks lie INSIDE the horizon, and f = 0 is a strict local maximum, as the idea requires.
   For e2 = 20, 40, 100, which violate the DEC, it is indefinite: some Jang neck sticks out of the horizon. (`test_envelope_sphere_refined.py`; stable under refinement of the quadrature. Numerical, second order, truncated in l; not a proof.)
 - *Remark 6.* X' has rule (b) and tiny surfaces in g. So (if G3 is granted) E* does not contain a neighbourhood of S_r, or it is not attained somewhere. The folds are absorbed by f (f is about the folding function), so the tiny surfaces are not necks of g+df^2. So the class F does see more than the area in g. (Not proved: that F is empty there.)

## 2. Where it stops

**G1 (F is not empty, and S_r is strictly inside).** Theorem 3.1 gives a surface of small area in g+df^2 (for the modified, filled-in data and on a cover). Two things are missing. (a) Its hull has Hbar = 0, but one needs Hbar <= q(nubar); q is not a gradient, so this is not a minimisation problem, and the sign of q(nubar) is unknown.
(b) The neck must not touch S_r: this is the contact theorem in the Jang metric, whose term -2 div q is not controlled along S_r (the notes report the same obstacle).

**G2 (the supremum is attained) - the decisive gap.** Let x in dE*, x_n in T_n, x_n -> x. The graphs f_n - f_n(x_n) converge near (x,0). If the limit is vertical there, it is a cylinder Sigma x R with H = +-P, and if d tau_n stays bounded near x, T_n converges to Sigma there and x is good. Two cases remain:
 (i) the limit is a graph near x with d tau != 0, but f_n blows up elsewhere or the eigenvalue of LL tends to 0: the response eta(x) in Lemma A has no uniform lower bound; (ii) |d tau_n(x_n)| -> infinity: the necks cross a blow-up cylinder transversally; no conclusion.
Lemma A does not use the DEC. The DEC must enter in G2: the tests with e2 >= 20 indicate that without the DEC near the neck Jang necks can leave the largest horizon region, so there the supremum cannot be attained at every point. In other words, the statement "a neck of a Jang metric that strictly encloses S forces a horizon that strictly encloses S" (which, with G1, would prove (O)) seems to be false without the DEC, for general S. A proof has to use the DEC at the neck once more.
I have no argument that turns the DEC (an integral statement for g+df^2) into this compactness.

**G3 (minor, not written out).** From "touched from inside by H <= |P|" to a C^2 barrier (parallel sets, smoothing, limit of H = |P| + e).

So (O) is neither proved nor reduced to one clean statement: G1 and G2 are both needed.

## 3. Other ideas

1. *Development.* "No development is available" is not quite right: data with strict DEC (Lemma 3.5) are data of Einstein-dust, with velocity J/mu and rest density (mu^2-|J|^2)/mu, so they have a maximal development with the DEC. (The stress in Remark 6(i), G_ij = 8 pi J_iJ_j/mu, is this one.) It may be arbitrarily thin; an extremal surface in it is not available. That, not the matter model, is missing in Remark 4.
2. *Developments with the NEC only*: very flexible (huge pressure changes K at once), but everything becomes trapped and no extremal surface is produced.
3. *Hypersurfaces in X x R^k with H <= |tr K|*: only the silhouette matters, i.e. the vertical points. Regions between two Jang graphs have a convex edge as silhouette: wrong sign.
4. *Dual certificate.* No horizon => a graph u over the region outside the obstacle horizon with H = |tr K|, vertical at the contact points, and |f| <= u there for every Jang solution f (maximum principle; sketch). No contradiction with a small mass results.
5. *Jang with f = c on the ball* (vertical walls over S_r). The edge at the ball has the good sign (2/r against 0), but near the top of a wall R = -6/r^2 and q = -ds/s. A field y with R >= 2y^2-2y' satisfies y >= -2/r on the wall, so it cannot be matched to -1/s for s << r.
6. *Iterate "hull in the Jang metric with f = 0 on the last hull".* The increasing limit may keep contact with earlier hulls; there only the lower bound Hbar - q >= 0 is known, not H <= |P|.
7. *Stability of MOTS* needs only mu-|J| >= 0, no bound on R_g. It would replace R_g >= -c^2 r^-6 if tr K - K(n,n) had one sign near S_r. For mixed signs the symmetrised inequality has an extra term on the curves {P = 0}, 2 int psi^2 |K(nu,n)|, without control.
8. *Replace K by sK, |s| <= 1* (fewer horizons): mu changes by -(1-s^2)((tr K)^2-|K|^2)/16 pi, which destroys the DEC exactly where R_g is very negative.
9. *Fill-in with a black hole and a Penrose inequality*: gives only the least enclosing area, which is tiny; for generalized horizons the inequality with the area of the horizon is false (Carrasco-Mars; from memory, not checked).
