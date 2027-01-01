# Referee report: theory of part (b) (Secs. 8-10, 13, 15) and the changed passages of part (a)

Started 2026-12-31 11:31 UTC, finished 2026-12-31 12:02 UTC.
Reviewed: `scratch/review_d/solution_frozen.md` (67948 bytes). My code: `scratch/review_d/own/`. I did not rerun the author's scripts.
Notation: l = ln t / l0, r = mu_1/(mu_3 g0^2), h = sigma/sigma_G, a = lattice constant, v = -d<g>/dl.

## Verdict

**Part (b), theory: no FATAL finding. Sound in its core, but five MAJOR points must be fixed. All five are fixed by changing or adding a few sentences.**
The proof in Sec. 9(vi) is correct for what its two bullet points say: a lattice with fixed spacing, and bounded noise for the dynamic part. The sentence in brackets about Gaussian noise in a finite system is wrong.
The answer in Sec. 8 says more than Secs. 9-15 show: "proved for (U)" and "in d < 6" are both too wide.
For d >= 6 and close to d = 6 the text misses a mechanism that follows from its own identity 9(v). The mechanism makes the negative answer stronger, not weaker.
The answer for d = 3 is not touched by any of this.

**Part (a), changed passages: accepted.** MAJOR 1, MAJOR 2 and the minor points of `review_M2_3.md` are resolved. The new sentences are correct (one wording point, MINOR 11).

## FATAL

None.

## MAJOR

### MAJOR 1. "Proved for (U)" is wider than the proof, and one sentence of the theorem is wrong
**Where.** Sec. 8, table, row 2: "that both laws are cut off is **proved** for (U) (Sec. 9(vi))". Sec. 15: "In particular both logarithmic laws are cut off for mu_1 >= 0, for any strength of the noise." Sec. 9(vi): "(For Gaussian noise the same holds in a finite system of N sites, with k depending on ln N.)"

**What is wrong.**
1. *L1 is not proved for the noise of (U).* The noise in (U) is Gaussian and the system is infinite. The dynamic part is proved for bounded noise only.
2. *The sentence in brackets is false.* At fixed N and l -> infinity the noise average decays as a power of l. For N = 1, scaling gives <g>(l) = C l^-8 exactly. My integration gives the local exponents 7.89, 8.00, 8.00, 8.00 between l = 4 and 64 (`finite_N.py`). For N sites I expect a power that grows with N (estimate). On a finite torus S(t) >= eps^N, so step 4 fails there as well.
3. *The constants are not uniform in the lattice constant.* In d = 3 the proof gives K >= 207/a for small a (Jensen's inequality for S, `uniform_a.py`). (U) is the leading order for g0 -> 0. In that limit the microscopic length in units of xi_0 goes to zero, so a -> 0 and the proved window |h| < (delta/K)^(3/2) shrinks to nothing. The measured response 4.4 does not depend on a, so the statement is very likely true, but it is not proved in the limit in which (U) is derived.

**Smallest fix.** In Sec. 8 write "proved for (U) on a lattice with fixed spacing (L1: for bounded noise)". Put the same words in Sec. 15. Delete the sentence in brackets.

**Better fix, short.**
* *Gaussian noise, infinite lattice.* Start from g = G1 at l1. Let B be a box of radius l around the origin and hold g = G1 outside B. By order this solution lies above g at the origin. Let E be the event |s| <= l^(2/13) in B.
  If E fails, use g <= G1; this has probability at most of order l^d exp(-a^d l^(4/13)/2). If E holds, all forces are at most M = G1^3 + l^(2/13), so step 5 gives S(l/sqrt(M)) <= C exp(-k l^(4/13)). (9.1) holds in B for any boundary values. The effect of the boundary on the static state at the origin is exponentially small in the radius of B, because the walk visits at least that many distinct sites before it leaves.
  Result: <g>(l) <= C exp(-k l^(4/13)), faster than any power, for the noise of (U).
* *Uniformity in a.* (9.1) has a block version. Take bumps eta_j on disjoint unit cells with int eta_j^2 = 1. Then P(int g^2 eta_j^2 < c^2 for all j in S) <= [2c (2 pi)^(-1/2) (int |grad eta|^2 + 3c^2)]^|S|. Reason: the matrix d<eta_i,g>/d<eta_j,s> = P A^-1 P is at least (P A P)^-1, then Hadamard. The constants do not depend on a.
  I checked it in d = 1, 2, 3 for several a (`density_bound.py`). What remains is that a visit to such a cell kills with a probability bounded below, uniformly in a. For d < 4 this should follow from the local regularity of g. I have not written that out.

### MAJOR 2. The headline "in d < 6" is shown for d = 3 only, and Sec. 13 says the opposite for L2 near d = 6
**Where.** Sec. 8: "**The logarithmic laws do not survive at the singularity in d<6.**"

**What is wrong.**
1. The evidence at the singularity is the d = 3 simulation of Sec. 12. For d = 4 and 5 the text itself calls the table of Sec. 13 a conjecture.
2. Sec. 13 finds near d = 6 that "L2 keeps B ~ |sigma-sigma_c|^(1/2)", with a window that grows even faster than in mean field. That is a surviving logarithmic law. Sec. 8 itself says so a few lines below the headline: "both laws persist with modified exponents".
3. The only *proved* row of the table (mu_1 >= 0) does not bear on the headline. It is about the old position of the singularity. It holds for d > 6 as well, as Sec. 9 says, where the text claims that the laws reappear at the new position. A reader of Sec. 8 alone will take it as the proof of the negative answer.

**Smallest fix.** Headline: "In d = 3 the logarithmic laws do not survive at the singularity (simulation of (U)). For d = 4, 5 I expect the same (Sec. 13)." Add to row 2: "this is an effect of the shift of the singularity and holds in every d". Then state the case near d = 6 as in MAJOR 3.

### MAJOR 3. For d >= 6 and close to d = 6: local jumps cut off both laws at late times. The text claims the opposite for d > 6
**Where.** Sec. 9, *Consequences*: "for d>6 the singularity is also shifted, but there the mean-field laws reappear at its new position". Sec. 13, last row of the table, "d >= 6 (mean field): z = 1/2, theta = 2, 1/6". Sec. 8: "Near d=6 ... both laws persist with modified exponents". Sec. 15: "Their avalanches could add a slower decay at very late times; I have not estimated it."

**What is wrong.** The estimate is short and uses 9(v).
1. (U) is invariant under l -> -l. Perturbation theory can therefore never produce a term linear in d<g>/dl. Irreversible local jumps can.
2. A jump of finite size contributes a fixed amount to int dl (dg/dl)^2. If rho jumps occur per unit volume and unit change of <g>, the left side of 9(v) contains, besides the term ~ v^2 of mean field, a term kappa_0 v with kappa_0 proportional to rho.
3. For v < kappa_0 the linear term wins, however small rho is. For d > 6 the right side scales like (g-g_c)^3, so L1 crosses over from l^-2 to **l^(-1/2)**, up to a logarithm of l. The slope of L2 becomes ~ |sigma-sigma_c| instead of |sigma-sigma_c|^(1/2).
4. rho > 0 in every dimension, because the shifted singularity has r_c < 0. A region of radius well above |r_c|^(-1/2) in which the noise happens to be nearly zero is bistable. For weak noise such regions are exponentially rare. So for d > 6 the mean-field laws hold in a very long window, but they are not the asymptotic laws.

**How I know.** (a) Points 1-3 follow from (U) and 9(v). Point 4 is an estimate, not a proof. (b) Own test, infinite-range version of (U) at its critical point (`mf_jumps2.py`; coupling J = 3, noise 0.5, bistable sites have r_i = -J-1), local exponent of <g>-g_c:

| fraction of bistable sites | l = 8 | 16 | 32 | 64 | 128 | 256 | <v^2>/v at late times |
|---|---|---|---|---|---|---|---|
| 0 | 1.96 | 1.99 | 2.00 | 2.00 | 2.00 | 2.00 | -> 0 |
| 0.5 % | 1.39 | 0.65 | 0.51 | 0.46 | 0.44 | 0.44 | 0.0105 (predicted 0.0109) |
| 2 % | 0.82 | 0.50 | 0.45 | 0.43 | 0.43 | 0.43 | 0.048 (predicted 0.049) |

The predictions use the density of jumps and int v dg over one jump, without fit (`kappa_theory.py`). The exponent stays a little below 1/2 because in (U) the passage through a saddle-node takes a time ~ ln(1/v). The size of this logarithm also agrees (0.085 against 0.092; 0.0196 against 0.0205).
(c) The literature used in the table says the same. In cond-mat/9807336 the mean-field column has sigma nu z = 1/2 and sigma nu = 1/4, i.e. **z = 2**, not 1/2. cond-mat/9507118 gives z = 2 + O(eps^2). So rows d = 3, 4, 5 are for dynamics with jumps and the last row is for dynamics without. This is why z falls from 1.9 to 1/2 between d = 5 and 6.
(d) With z = 2 one gets theta = (1 - eps/2)/2 and nu z/(beta delta) = 2/(3 - eps/2). At d = 5 this is 0.25 and 0.80; the table has 0.20(5) and 0.8(2). (13.1), theta = 2 - 2 eps, gives 0 there.

**Smallest fix.** Split the last row: "without jumps (intermediate times): z = 1/2, 2, 1/6, 1/3" and "with jumps (late times): z = 2, 1/2, 2/3, 1/3". Say in Secs. 9 and 13 that the mean-field laws for d > 6 and (13.1) for d < 6 hold until v falls to kappa_0. Replace the sentence in Sec. 15 by the estimate. Then the negative answer at late times no longer depends on "as long as g is smooth", but it is no longer special to d < 6 either. Say both.

### MAJOR 4. Sec. 8 does not say that it contradicts the paper that posed the question
**Where.** Secs. 1 and 8.
**What is missing.** LJS write in their outlook, about A3: "In such a scenario, the characteristic logarithmic decay of correlation functions should persist, much like the von-Schweidler law is preserved by the current calculations" (arXiv:2512.13092, concluding section). The second question of `task.md` is about this sentence. Sec. 1 reports the first half of that paragraph (the equation) but not this half. Part (b) does not mention LJS at all. `log.md` (06:42 entry) shows that the author knows the sentence.
**Smallest fix.** Two or three sentences in Sec. 8. Quote the expectation. Say that it holds for |sigma| >> sigma_G and fails at the singularity in d = 3. Say why the analogy fails: the von Schweidler law lives at large |g|, where gradient and noise are negligible; L2, and L1 at late times, live at small |g|, where they dominate.

### MAJOR 5. The driven random-field picture of dynamical arrest has a published precedent that is not cited
**Where.** Sec. 1: "I found no published counterpart of: ... Part (b)". Sec. 9(i), bold sentence; Sec. 9(ii), remark on A2; Sec. 12, last sentence.
**What is missing.** Nandi, Biroli, Tarjus, "Spinodals with Disorder: from Avalanches in Random Magnets to Glassy Dynamics", arXiv:1507.06422. I read the abstract today, not the paper. It treats the quasi-statically driven random-field Ising model at zero temperature and draws conclusions for the mean-field dynamical transition of glasses. By the abstract this is the A2 counterpart of 9(i). It also says that the spinodal in finite d is due to rare droplets that depin and expand, with an exponentially growing length. This concerns the region r < r_c, where Sec. 12 says only "the plateau is lost in one system-wide avalanche". The paper is listed in the .bib file of arXiv:2612.18833, which was downloaded.
**Smallest fix.** Read it, cite it in the list "Known before" and at 9(i), 9(ii) and the end of Sec. 12, and limit the claim of novelty to A3.

## MINOR

1. **9(ii), "then not singular".** Strict convexity alone does not give a finite response in an infinite system (a massless Gaussian field is strictly convex in every finite volume). The finite response comes from 9(vi). Say so. The bound (9.1) does not use h, so 9(vi) works at every h, which is what "a singularity can exist only at r_c < 0" needs.
2. **9, "Solutions therefore keep their order".** The right-hand side is not Lipschitz, so this needs a word. For r >= 0 it is safe: at the site where g - g' is largest, R(g) >= R(g'), so the largest difference never grows. This gives uniqueness and order. For r < 0 uniqueness fails at an unstable static state (N = 1, h = s = 0: from g = 0 both g = 0 and g ~ -|r| l^2/4 are solutions).
   (i) is still true, because g starts above all static states, and just above an unstable G there is a strict subsolution that g cannot cross. (iv) is true because the comparison equation is Lipschitz.
3. **9(iii)** holds as written for r = 0 only. In general r becomes r|h|^(-2/3), and on a lattice a becomes a|h|^(1/3).
4. **(9.2), order of limits.** N -> infinity has to come first, at fixed t; then t -> infinity. On a finite torus S(t) >= eps^N and the integral for K diverges. One sentence. Also K and k depend on r through eps; for r >= 1 use V >= r instead, then K can be chosen independent of r.
5. **Consequence for L2.** The static bound removes only the lower half of the window (g < 0). For the upper half add: at h < 0 the solution lies below the one at h = 0, so the dynamic bound applies, while L2 would need <g> ~ |h|^(1/3) for a time ~ |h|^(-1/6).
6. **What the noise must satisfy.** Final state: independent s_i with a bounded density; symmetry is needed only for <g>(h=0) = 0. No Gaussian property and no bound on |s|. Dynamics: additionally bounded, or the box argument of MAJOR 1. This could be said in one line.
7. **Table under (10.1).** The row g1 is for a box of 48^3 sites with a = 0.25 and without q = 0, not for the continuum. My code gives the printed values for that box. In the continuum I get -0.0004, -0.0014, -0.0038, -0.0074, -0.0106, -0.0091, 0.0016, 0.0195 (`oneloop_own2.py`). State the box.
8. **(10.2).** "L1 ends there" is an estimate (correction = 1). "Later still as d -> 6" is true down to 6 - d = 0.025; below that the trend reverses in these units, and the criterion gives l_end < 1 for 6 - d < 0.009. Write "for d = 5.5: 85" instead.
9. **nu z/(beta delta) in d = 3** is 1.3(3) in Sec. 12 and 1.3(4) in Sec. 13. I get 1.31(35). The published combinations sigma nu z and sigma beta delta give the smaller errors 1.33(23), 1.04(16), 0.81(14).
10. **Use of the published z for (U).** cond-mat/9507118 warns in a footnote that z may depend on the details of the dynamics, unlike the static exponents. Quote this at the table of Sec. 13.
11. **[H4], "In the static theory their absence is derived".** They are not absent. They are of relative order g0, and larger near local instabilities. Use the wording of Sec. 7.
12. **Sec. 14, "Testable on the path mu_1 = 0 for |sigma| < 0.1 sigma_G".** By Sec. 5 the shift that is not computed is between -0.13 and -0.44 sigma_G for this fluid, i.e. larger than the range of the test. The path cannot be located from MCT. Say that the true singularity must be found first.
13. **Activation in Sec. 14 and Sec. 8.** With T^ = 0.0016 and l0 = 3.5 the scale (T^ ln t)^(2/3) is 0.09 at sigma = -0.2 sigma_G and 0.11 at -0.12 sigma_G; the distances to h_c are 0.185 and 0.105. For the square well the last two rows of Sec. 8 are therefore cut off by activation at about |sigma-sigma_c| = 0.1 sigma_G (with prefactor 1). Say in Sec. 8 that the table is for g0 -> 0 at fixed l.
14. Sec. 14: the width at sigma = -0.12 is 2.5 by the table of Sec. 12, not 2.4.
15. **Sec. 12, Mechanism, "kappa ... stays at 0.08-0.10 from l = 4 on".** Say for which field. At h = -0.055 I find 0.13 at l = 4, growing to 0.19 at l = 12 (3 samples of 32^3, `u3d.py`).

## Answers to the specific questions

* **Is 9(vi) proved?** Yes, for a fixed lattice; the dynamic part for bounded noise. I found no wrong inequality. See the step table.
* **Do the consequences show that both laws are cut off at mu_1 >= 0?** L2: yes for the window as defined there, on a fixed lattice (add MINOR 5). L1: yes for bounded noise; for Gaussian noise with the box argument of MAJOR 1. For mu_1 > 0 there is nothing to cut off, since mean field has neither law at fixed mu_1 > 0.
  For d >= 4 the point mu_1 = 0 is at a cutoff-dependent distance from the singularity, so the statement has little content there.
* **(i), (iii), (iv), (v) for the non-Lipschitz equation?** Correct, with MINOR 2 and 3.
* **Sec. 13.** Statics, non-renormalisation at one loop, z, theta and the window exponent are correct in the sector without jumps. The table entries for d = 3, 4, 5 are correct.
* **Sec. 15.** The activation estimate is correct as an order of magnitude. The list is honest, apart from "for any strength of the noise" (MAJOR 1) and "could add" (MAJOR 3).

## Step table

| step | verdict | how checked |
|---|---|---|
| 9: order, R >= 0 | correct | by hand (MINOR 2) |
| 9(i) final state = maximal static solution = descending branch | correct | by hand |
| 9(ii) | conclusion correct, reason incomplete | MINOR 1 |
| 9(iii) | correct for r = 0 | by hand, sympy |
| 9(iv) | correct; for r >= 0 the largest force never grows, so M is the largest force at l1 | by hand |
| 9(v) | correct | by hand |
| 9(vi) step 1: V >= (3/4)(g^0)^2, V >= w^2/4, w <= (4 abs(h))^(1/3) | correct | by hand |
| step 2: map one-to-one, Schur complement, Hadamard, (9.1) | correct | by hand; own Newton solver, d = 1, 2, 3, sites and pairs |
| step 3: Feynman-Kac form, expansion of the product, (9.2) | correct; order of limits missing | by hand |
| step 4: bound on S(t) in any d | correct | by hand |
| step 5: dynamics, bounded noise | correct | by hand; d = 1 chain of 2x10^5 sites, uniform noise: local exponent of <g-g_inf> is 2.0, 2.2, 4.9, 19.6 up to l = 6; response 1.21 for h = -0.1 to -0.003 |
| bracket on Gaussian noise, finite N | **wrong** | N = 1: l^-8 |
| K uniform in a | not shown, K >= 207/a | own estimate |
| consequences L1, L2 | correct within the limits above | by hand |
| "for d > 6 the mean-field laws reappear" | only for a limited time | MAJOR 3 |
| (10.1) and boundary condition | correct | sympy; own integration gives the printed row for the author's box |
| (10.2) | correct as an estimate | by hand |
| (11.1): m^2 = 0.242, 4.1, 2.0 and all bracketed B, window and final values of the table | correct | own quadrature |
| Sec. 11, r = h = 0 (spot check only) | agrees | own solver `u3d.py`, a = 1, 32^3, 3 pairs: 1.05, 0.45, 0.19, 0.05, 0.00 at l = 2...6 (text: 1.02, 0.43, 0.18, 0.04, 0.00 for a = 1/2); response 4.4 |
| 13: static exponents to first order | correct | source, by hand |
| 13: (d<g>/dl)^2 not renormalised at one loop | correct: -72 and +36 times g^2 g'^2 int K^-4, no logarithm at d = 6 | by hand |
| 13: z = 1/2 + eps/4, theta = 2 - 2 eps, window -1/6 - eps/9, B exponent 1/2 | correct without jumps | sympy |
| 13: table d = 3, 4, 5 | correct: z = 1.68(26), 2.00(31), 1.88(27); theta = 0.015(12), 0.095(29), 0.197(51); 1.31(35), 1.03(26), 0.81(22); 0.019(16), 0.098(32), 0.160(50) | from tables 1 and 2 of cond-mat/9807336 |
| 13: row d >= 6 | does not belong to the same dynamics | MAJOR 3 |
| 15: T^ = mu_3 g0^2 T/Dsig2 = 0.0016, eps^(3/2) barrier, g0^(3/2) | correct up to factors of order 1 | by hand |
| logic of Secs. 11, 12 | conclusions follow from the data shown, given universality; numbers not checked | reading |
| (a) (2.8): -1, -3, -4 and the estimate of T | correct | by hand: T = 1 + U - 4 11^T at n = 1; T-projection of the sampling covariance gives (S-F)^2 and 2F(2S-F) |
| (a) rows 5, 6, 6' | correct, signs included | own derivation: V:T = 4, T_ii = -1, second term of (2.12) |
| (a) 2.2(iii) | correct; 0.0170 and f_0 = 0.95 recomputed | by hand |
| (a) 2.5: general vertices, alpha = 0 | correct; uniform legs do not mix critical and non-critical modes, since 1^T(1-T) = 0 | by hand |
| (a) (2.13) with powers of mu_3, bound 1/2 + n_4/2 | correct | own power counting |
| (a) 2.5, soft modes: tau/eps, tau/eps^2, tau^(1/2) | correct at face value, as the text says | by hand |
| (a) 2.5, dynamics: Q = -J, cross term 2(lambda-1) c phi | correct | by hand |
| (a) last table of Sec. 5 | 0.4, 2.3, 3.6, 1.9, 1.6, 0.012, 0.11, 0.09, 0.0016 confirmed; 5.0 not checked | by hand |
| (a) Sec. 1 "Known before", Sec. 7 | correct; add MAJOR 4 and 5 | sources |

## Status of `review_M2_3.md`

MAJOR 1 ([H4]): resolved. The wrong row-sum condition is gone, the quasi-static condition is stated as not derived, "at least as relevant" is used, and the consequence g0^(1-m) is given.
MAJOR 2 (soft modes): resolved in Secs. 2.5, 5, 7 and 15.
MINOR 1-8: resolved.

## What I did not check

* The simulations of Secs. 11 and 12 (separate review), apart from one spot check. A hint for that review: an explicit scheme produces a constant <v^2>/v that is purely an effect of the time step (my first integrator did). My own implicit solver gives the same kappa for dl = 0.1 and 0.05 (r = -0.65, h = -0.055), so the author's implicit scheme should be safe. This should be shown once at the critical field.
* A finite-dimensional test of MAJOR 3 for d >= 6. The existence of rare bistable regions there is an estimate.
* The killing estimate needed to make K uniform in a.
* arXiv:1507.06422 beyond its abstract.
* mu_4, d mu_2/d sigma, Gamma, d sigma/dn (earlier reports), Secs. 3, 4 and 6.
