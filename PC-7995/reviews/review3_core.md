# Referee report (review 3, core: Sections 1-6)

File refereed: `scratch/review3_input/solution.md`, sha256 `22a20454fce88ac5...`, 615 lines.
Scope: Sections 1-6. Sections 7-10 were read only for orientation. Own scripts and outputs: `scratch/review_E/`.
I did not open any other review, log or plan, and did not run or read the author's scripts.

## (0) Overall verdict

**I found no gap in Sections 1-6.** The proofs of Theorem A, Corollary 1.2, Theorem B and Corollary 1.3 are correct as written,
given the two cited inputs (GRS for the shells, Rein-Rendall-Schaeffer for the exterior problem). The remaining points are wording,
one harmless constant, and one place where the summary says slightly more than the corollary states (with a one-line repair).

| Item | Proved as written? | Remark |
|---|---|---|
| Prop. 2.1 | yes | given RRS Thms 3.1, 3.2 and the paragraph after 3.2, which are quoted correctly |
| Lemma 3.1, (3.1)-(3.7) | yes | |
| Section 3.4 (budget) | yes | reproduced independently |
| Lemma 4.1, (4.1)-(4.3) | yes | constants b_*/8 and b_*/(12M) correct |
| Lemma 4.2, (4.4) | yes | |
| Lemma 4.3, (4.6)-(4.8) | yes | signs, flux and antisymmetry correct; C^1 is enough |
| Lemma 4.4, (4.9)-(4.11) | yes | all constants correct (sum 11.57 <= 12; 13.37 <= 14) |
| Theorem A, (5.1), (5.2) | yes | |
| Cor. 1.2 | yes | |
| Lemma 6.1, (6.1) | yes | |
| Lemma 6.2, (6.2)-(6.5') | yes | |
| (6.6a), (6.6b), Lemma 6.3 | yes | see P2 (harmless constant) |
| Lemma 6.4, two-step argument in 6.5 | yes | not circular |
| Lemma 6.5 | yes | |
| Theorem B | yes | smallness conditions are only implicit, see P3 |
| Cor. 1.3 | yes | the summary text is slightly stronger than the statement, see P1 |

## (1) Problems, in order of severity

No serious or medium problem. All of the following are minor.

**P1. The summary claims Lyapunov stability "in this norm", but Cor. 1.3 controls only r > r_b at later times.**
*Location:* "Answer" (line 6), Cor. 1.3, and the paragraph after it.
*Quote:* "they are nonlinearly stable in the sense of Lyapunov in this norm".
*What is wrong:* the initial smallness (1.10) is measured on the whole phase space, the conclusion only on {r > r_b}. So the two norms are
not the same, and the region 2M' < r <= r_b is left out. The statement of Cor. 1.3 itself is exactly what is proved.
*Smallest fix:* add one line. The shell has no matter in r <= r_b, so by (3.3)
`int_{2M'<r<=r_b} <v>|f(t)-f^delta| dx dv = m(t,r_b)-M' = (M-M') + Delta(t,r_b) <= eps + C(sqrt(delta eps)+eps)`.
Hence Cor. 1.3 holds with the norm over the whole exterior {r > 2M'}, and the summary becomes literally true. (Also |m(t,r)-M| is
controlled for r <= r_b, because M' <= m(t,r) <= m(t,r_b).)
In the same sentence, "For the shells that GRS prove to be linearly stable" should say "for delta <= delta_1": GRS have an inexplicit
delta_0, and whether delta_1 reaches it is not known. Section 10 item 1 says this correctly; the summary does not.

**P2. A constant in the second part of (6.8).**
*Location:* Lemma 6.3, proof of (6.8), second part.
*Quote:* "h_0 >= kappa_b Psi_L >= kappa_b e_min >= 1/2".
*What is wrong:* Lemma 6.1 records only kappa_b >= 1/2, which gives kappa_b e_min >= 0.47. One needs kappa_b >= 0.531.
*Fix:* "for small delta" (kappa_b >= 1 - C delta), or replace the factor 3 in D(0) <= 3N(0) by 4. No consequence.

**P3. The smallness conditions behind delta_B and c_0 are never listed.**
*Location:* Theorem B, Lemma 6.3 ("for small delta and eta+|M'-M|"), 6.5.
All of them are implied by the hypotheses, and I found no circularity, but the reader has to collect them:
(i) eta+|M'-M| <= M min{1/100, b_*/8, g/112} (Lemmas 4.1, 4.4 with the 5/8-version of (4.10));
(ii) M^delta <= M/100, so that the shell's own masses m_0 also satisfy x >= 0.18;
(iii) C|Delta|_inf <= g/(8(E^0+g)), where |Delta|_inf <= |M'-M|+eta+M^delta a priori;
(iv) absorption in (6.5'): C(N+|Delta|_inf eta) <= 1/2;
(v) kappa_b > 1-3g/4 (boundedness of the set S) and kappa_b >= 0.531 (P2);
(vi) C_3 delta + C_3 D(t) <= 1/2.
*Fix:* add this list at the start of 6.5.

**P4. Notation.** The local energy is `\varepsilon` and the size of the perturbation in (1.10) is `\epsilon`; both occur in the same
corollary and are hard to tell apart. In 6.3, `e` is both the exponential and the function e(z;m) in one formula ("e^{-C|Delta|}e(z;m)").
*Fix:* rename the quantity in (1.10).

**P5. "min over r >= s_L" in the definition of E_m(L).** The domain is unbounded, so this is an infimum. Harmless, because the function tends
to 1 > E^delta at infinity.

## (2) What I re-derived, and how

*By hand, line by line:* everything displayed in Sections 1-6, including the GRS consequences (a)-(c), L in K, (1.6), b_*.
*With own scripts (none of them uses the author's code):*

1. `sym_identities.py` (sympy): (1.1) from GRS (1.6) in Cartesian form, Hamiltonian form, (3.2), (3.5), (3.6), (4.3), (4.5), factorised
   (ln Psi_L)', S/eps, (4.6) => (4.7), (6.2), the source term of Lemma 6.2. All pass.
   Antisymmetry is immediate in terms of moments, which may be worth adding to the text:
   int[rho w^2/<v> - p<v>]f dv = rho p - p rho = 0 and int[j(<v>+w^2/<v>)-(rho+p)w]f dv = j(rho+p)-(rho+p)j = 0; the flux terms in (4.8) are
   dPi/dt - F = 4 pi r^2 e^{mu+lam}(p-uj) and dE/dt = 4 pi r^2 e^{mu-lam}(j-u rho).
2. `constants_iv.py` (interval arithmetic): every numerical constant of (4.1), Lemma 4.4, Section 5 and Cor. 1.2. All pass. The tightest are
   term 3 (1.3083 <= 1.31) and term 2 (2.2451 <= 2.25).
3. `shell.py`, `test_shell_facts.py`: own shell solver (direct phase-space quadrature), 56 random shells with L_0/M^2 from 12.01 to 150, E^0 near
   both ends of its range, l from -0.45 to 2.5, continuous and discontinuous Phi. (1.5), kappa monotone, support in K, (5.3), (6.1),
   alpha <= alpha_*, Psi_L >= e_min on r > a_L: no violation. (A first run showed violations of size 1e-4. They came from linear interpolation in my
   solver and vanished with Hermite interpolation.)
4. `test_sec6.py`: (6.4) for arbitrary f >= 0 and M' = 0.995, 1, 1.003: residual <= 6e-15. (6.6a), (6.6b), (6.7) for r > a_L at 6e4 random points for
   each of 4 shells, including l = -0.45 and Phi with a very small or very large slope: no violation beyond rounding.
5. `check_section_constants.py`: (4.2), (4.3), (4.11) and the monotonicity condition F/r <= B for 3000 random shells with the worst admissible
   M' and masses, and for 1e6 random momenta up to 1e6 and L up to 1e8. The smallest B found is about 3 times b_*/12.
6. `pic.py`: own variational particle code (the discrete ADM mass is the Hamiltonian; gradient check and ADM conservation tested). With it:
   * `check_47.py`: along simulated trajectories ln eps - beta changes by the integral of the right side of (4.7) up to 0.1-0.3% of eta,
     while ln eps itself changes by up to 1.0 eta. The same holds for the equation for theta-hat.
   * `run_transit.py`, `run_transit2.py`: 8 adversarial runs with the largest admissible eta; ultrarelativistic matter crossing outward and
     inward, thin beams, matter with L up to 1e5 near the photon sphere, good particles from almost at rest to gamma ~ 1e3, b_* from 1e-3 to 0.08.
     No particle turned around. Extreme values of [ln eps(t)-ln eps(t_0)]/eta: +3.85 and -0.81 (bound: 12). This fits the analytic value
     2/(r-2m), about 4.2, for one crossing by null matter at r_b.
   * `evolve_E.py`: 4 nonlinear runs to t = 500M with strong kicks, foreign matter inside r_b and falling in, M' - M = +0.002, -0.003, 0, +0.0005,
     delta = 1e-5 to 1e-3, losses up to 9%. (4.4), Lemma 4.2, (5.1), (6.9) hold up to discretisation error (4e-5 M^delta in the one case where (4.4)
     is an equality). Every lost good particle crossed r_b with eps >= 0.98793 > E^0+g/2 = 0.98226.
7. `budget.py`: the map of Section 3.4 with self-gravity for delta = 1e-4, 1e-5, 1e-6: all matter in r < 2.40M and the same M_ADM, for tau = 62 to 68 (a = 0.3).
8. `cor12_lemma65.py`: the example constants of Theorem A are reproduced (eta_0 = 8.08e-5, R_* = 57.5, zeta_0 = 0.0463, delta <= 1.187e-6). In 15 cases
   with M^delta = eta_0/2, |M'-M| = 0 or eta_0/4 and a perturbation of exactly the size g M^delta/16 (removing the least energetic, the innermost or the
   outermost particles; adding foreign matter inside or outside) (1.8) holds with a margin of at least 1.65 g M^delta. Lemma 6.5: same sign for all q confirmed.

*Quantifiers and special cases checked against the proofs:*

* **Constants:** none depends on delta, t, the data or the particle. c_1 is chosen from (M, L_0, E^0) only.
* **M' different from M:** (4.2) uses m >= M' and M-M' <= b_*M/8; (6.4) and Cor. 1.2 hold for M' on either side of M. No matter-free zone up to 2M is used.
* **L = 0, L outside K, particles that start inside the barrier:** they are foreign. Only Lemma 4.1(a), Lemma 4.2 (valid for all L >= 0) and eps > 0 are used for them.
* **w = 0:** covered by the sign of dw/dt in Lemma 4.1.
* **Unbounded momenta:** (4.11) and (6.3) are uniform in w and q.
* **Matter close to r = 2M':** only the step length in Prop. 2.1 depends on it.
* **l <= 0:** A(L) is integrable for l > -1, and G, H are finite and monotone in y for l > -1/2.
* **Shells that are not C^1:** f^delta is only compared with, never evolved.
* **t_b = infinity:** the estimates are for finite t in [t_0, t_b], so it is covered. (By the monotonicity of theta-hat it does not occur.)
* **N_g = 0:** Theorem A is trivial.

*Is 6.5 circular?* No. |Delta|_inf <= |M'-M|+eta+M^delta and N <= C(eta+M^delta) hold for all t by conservation of M_ADM alone. They give the hypothesis
of Lemma 6.3 and the rough bound on D(t) without a continuity argument; the final bound then uses (6.9) once.

*Quoted facts.* GRS (1.4)-(1.19), (2.1)-(2.20), Lemmas 2.1, 2.2, Prop. 2.3, Thm 7.1 and (S3): numbers and contents agree with the source, including the
misprint 8 pi/r in GRS Prop. 2.3 noted in Appendix A. GRS indeed only state, without proof, that the RRS methods give global existence; Prop. 2.1
supplies the argument. The RRS conditions (3.3), (3.4) become m(0,r) < r/2 and eta < M_ADM (true since M' > 0). No matter reaches the moving
inner boundary for t <= d/4, uniqueness is inherited from RRS, and the step lengths are bounded below on bounded time intervals.

## (3) What I did not check

* Sections 7 (Theorem C) to 10, novelty claims, and the author's scripts and their quoted output.
* The proofs inside the cited papers. RRS Theorem 3.1 is itself only sketched there (it refers to Rein-Rendall 1992), and GRS Lemma 2.2 refers to
  Rein 1994 for the continuation of y^delta to all radii. I checked that the statements are used correctly.
* The size of the constants in Theorem B. They are not computed in the manuscript.
* In the simulations, Theorem B was tested only through (6.9), not through its final constants. Discretisation error limits these tests; they
  support the hand derivation and do not replace it.

## (4) Places that a careful reader cannot easily follow

* **(3.7), Lemma 4.2:** that the time integral of the flux is the sum of the crossing energies uses dz = |dr/dt| ds dq dL on the sphere. One line would help.
* **Lemma 4.3:** the moment form of the antisymmetry (item 1 in part 2) makes the step "changes Pi only through S" immediate.
* **Lemma 6.1:** M^delta/delta -> const uses that G is continuous in y (GRS: G is C^1). This is not said.
* **6.3 and 6.5:** see P3 for the list of smallness conditions.
* **(6.7), third line of the proof:** e(z;m(t,r)) = eps(t) holds because z = (r,q,L) with q = e^{lambda(t,r)}w. This is correct, but it is the one place where
  the choice of canonical coordinates matters, and it deserves a remark.
