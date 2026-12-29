# Round 6, reviewer L: the complete final text, by a route of its own

Reviewer: fresh context. Start 2026-12-29 08:13 UTC, end 09:15 UTC. Copies of carryover.md, map.md, short_version.md, README.md
(md5 c9ccda75…, 98afc4d3…, 22be8345…, 397d21d8…) in /tmp/refL_round6. The report is about this version (08:13 UTC).
Three of the files were changed while I was working; the new version is treated in the section "The files changed during this review".
References "A1", "(F1)", "[A §…]" are to /workspace/prior/package/proof.md.

## Part 1. Reverse audit: my own list, written BEFORE opening carryover.md and map.md

Read for this list: proof.md lines 223-487 (A0-A7, A.R), Sections 1-7, 9.2, 10-12, 13.1, 14, 17.

Notation: O = M/S^1, O^ = O + {infinity}; sigma = union of arcs sigma_i; Gamma = axis (arcs, circles); e_l exceptional orbits.

### 1a. Properties of the Part I setting that the proofs of A0-A7 use

| No. | Property | Used in | Available on a general orbit surface? | What has to replace it |
|---|---|---|---|---|
| P1 | global homeomorphism Upsilon of the doubled plane, (F1) (symmetry under the inversion iota) | A1 first half Step 1 (max over K), A5 Step 0 (W) | NO (iota needs one circle Sigma, planarity) | A1: weak maximum principle on B_R with test function (rho_bar - max_{dB_R} rho_bar)^+ (Neumann on sigma is built into the weak form); A5: the weak form of Lemma 11.1(i), whose test functions need not vanish on sigma |
| P2 | (F2): no local extremum of rho_bar, z_bar | A1 both halves, Step 1 and Step 3 | NO as proved | strong maximum principle for weak W^{1,2} solutions at an interior point p of dB_R (coefficients jump there); constant near p => constant on {r>R} => contradiction |
| P3 | (F3): Z -> Z_bar holomorphic for r>R, commutes with the reflection, Z_bar = Z + i a_0 + O(1/Z) | A1 (outer comparison functions), A2 (A2.1), A3 | YES, but only as a statement on {r>R}: rho_bar - rho odd, harmonic, O(1/r) by Lemma 11.1(i); the conjugate is single valued on {abs(Z)>R} because the period over the full circle vanishes by oddness; a_0 depends on the branch | derive from Lemma 11.1(i), not from Upsilon |
| P4 | z_bar single valued on B_R | A1 second half; A4(ii) near Sigma (conjugate function); A3 (Z_bar injective) | NO unless O^ is a disc: the period of *d rho_bar around a boundary circle not through infinity is the integral of the normal derivative over its axis part, >0 by Hopf; if O^ has one boundary circle and all periods vanish, Z_bar has degree 1, so O is planar | A1: a statement on measures of gradient lines or on local branches; A4(ii): local branch near a point of sigma or a pole (simply connected neighbourhood) suffices; A3: local coordinate w |
| P5 | z_bar = 0 on Sigma, sign of z_bar on Gamma_+/- | A1 second half (m_- < 0 < m_+) | NO for several sigma_i, also if O^ is a disc: z_bar is a different constant on each sigma_i | needs a normalization of z_bar; without it only osc z_bar <= 8R |
| P6 | Z_bar injective | A3 | NO in general; if O^ is a disc YES (argument principle) | local isothermal coordinate w (injective by construction); d rho_bar may vanish on dB_R, Lemma 11.2 has to allow x_i in dB_R |
| P7 | one global isothermal chart, (rho,z) or (log r, theta), on all of B_R, Sigma a coordinate line | A5 (setting, difference quotients along Sigma, reflection), A6 Step 2 (Poincare on circles), A4(ii) (arcs r=const, rho, T_eps) | NO; only for r>R_0 | A5: local isothermal coordinates of q at points of sigma that make sigma straight, smooth up to sigma; A6: Poincare inequality on compact connected parts for functions that vanish on a part of Gamma; A4(ii): dist(.,Gamma) or b instead of rho |
| P8 | no exceptional orbits | A1 (maximum principle), A4(ii) (Y is C^1), A5 (D_a contains them: b>0 there), A6 (norms, Poincare) | NO | work on slices D_l with Z_p-invariant functions; (W) on the slice by averaging of test functions; point is null for A4(i) |
| P9 | one Sigma, two poles | A4(ii), A5 (Sigma_U one arc), A7 (two caps) | NO: 2 N_Sigma poles, finitely many | same local arguments at each; finiteness |
| P10 | axis = two half lines | A4(ii) (T_eps), A7 (region b small), A1 (Gamma cap B_R) | NO: arcs between poles and closed circles | compactness of Gamma cap B_R; b/dist -> 1 at Gamma |
| P11 | smooth in (rho^2,z) across the axis, local reflection across Gamma | A3 at Gamma cap dB_R, A4(ii), A2 | YES locally, near every component; needs a local argument at poles because (rho,z) do not exist there | local coordinates of the meridian surface |
| P12 | dB_R = half circle abs(Z)=R, connected, meets Gamma_+/- orthogonally; B_R connected | A1, A3, A4(ii), A7 | YES for R>R_0 | - |
| P13 | alpha=0 on the axis, Y bounded and positive | A2 (flux), A4(ii) | YES on every component (Section 11.2) | Hopf / Lipschitz bound |
| P14 | (2.7), dx, (2.9) finite energy | A4 | YES with (11.3); (2.9) must be obtained from Lemma 11.2, where the critical points must be cut out first | order: mass formula first, then (Y2) |
| P15 | R in L^1, d g in L^2, one end, "same compact core" | A2 | YES | - |
| P16 | pointwise algebra at grad f=0; K'(X,eta)=-K(X,eta) | A4(i) | YES | - |
| P17 | equation of f alone on a smooth 3-manifold with boundary; N=delta | A7 | YES (M is smooth, the region contains no e_l if j_a is large; even if it did, M is smooth there) | only the number of caps changes |
| P18 | 0<=rho_hat<=pi R for inputs of the fixed-point map (f not constant on Sigma) | A5 Step 0 | YES if A1 first half is proved for measurable structures | - |

### 1b. Where Sections 11-14 need the repaired step

* A1 first half: Lemma 11.1(ii) (all of it), hence Section 4/Theorem 4.1 in 11.3 (definition of the coupling, Y <= Y_max, inputs of the fixed-point map), Lemma 6.2(ii) in 11.3 (boundary term), Lemma 11.3 (rho_bar <= 8R for r<=4R), Prop. 11.5 (crude bound max_sigma rho_bar <= 4R).
* A1 second half: only the replacement of Lemma 6.1, i.e. Lemma 11.3 (which has its own proof with gradient lines). Not used in (11.13), Sections 12, 14.
* A2: Lemma 11.2 ("including the fluxes at infinity"); hence (11.5), (11.6).
* A3: Lemma 11.1(iii) (Gamma cap dB_R), 11.1(iv) (Z_bar local coordinate also at dB_R), Lemma 11.2 (flux at dB_R; x_i in dB_R), Lemma 11.3 (gradient lines across dB_R), 12.1-12.2 (Phi, orders of critical points on O_d, also on dB_R).
* A4(i), A4(ii): 11.3, Prop. 3.1 -> (11.5); the same divergence theorem with the factor Y near the axis is used in (6.3), i.e. in Lemma 6.2 -> 11.3, (6.4), (11.13); (11.12) needs rho_bar Lipschitz up to sigma.
* A5, A6: 11.3 "Section 4 and Theorem 4.1".
* A7: 11.3, same item (Section 5.5).

### 1c. What I expect the text to deal with, and where I doubt most

1. A3 (P4, P6): is d Z_bar != 0 false in general under the hypotheses of the theorem, and does everything that uses it survive?
2. A1 second half (P4, P5): normalization in the disc case with several sigma_i; the replacement in Lemma 11.3.
3. A4(ii)/A5 at poles and at exceptional orbits (P7, P8, P11): (rho,z) do not exist near Sigma, so the smoothness at the poles needs its own argument.

## Part 2. Comparison of carryover.md and map.md with my list

carryover.md and map.md were read completely after Part 1 was written, and every step was derived again by hand. Result per property:

| My property | Where the text deals with it | Result |
|---|---|---|
| P1, P2 (Upsilon, (F1), (F2)) | Lemma B.1, Lemma B.2, B1a | dealt with; proof correct, also for measurable qbar and for inputs of T |
| P3 ((F3), expansion at infinity) | (B2.1) in B2 | dealt with; the reflection of rho_bar - rho needs only rho_bar=0 on Gamma cap {r>R} |
| P4, P5 (z_bar single valued, normalization) | B1b (proof that dz_bar has periods as soon as O-hat is not a disc; disc case with z_bar=0 on one sigma_i), Lemma B.4 | dealt with, including the normalization with several sigma_i |
| P6 (Z_bar injective) | B3, Prop. B.6, Lemma B.5 | dealt with |
| P7 (one global chart) | B5 (finite atlas), B4 (local charts) | dealt with |
| P8 (exceptional orbits) | Lemma B.1 (coordinate F^p), B4 (Lemma B.7), B5 (slices), B7 (region contains none) | dealt with |
| P9 (one Sigma, two poles) | B7 (2 N_Sigma caps), orientation of the quadrant at the two poles in B0 | dealt with |
| P10 (axis) | (B6.1) replaces the angular Poincare inequality; Prop. B.6 covers circles of the axis | dealt with |
| P11 (smooth in (rho^2,z)) | charts (Gamma), (P) in B0, Lemma B.7 | dealt with, also at the poles and at Gamma cap dB_R |
| P12 | valid for R > R_0 | nothing to do |
| P13 - P18 | B2, B4(i), B4, B6, B7, B1a | dealt with |

No property of my list is left out. No step called "verbatim" (A4(i), A7, and the "cons." rows of map.md) uses an unavailable property.
No use in Sections 11-14 was found that map.md misses. How this was checked:

* the first words of 45 lines of proof.md quoted by number in map.md, carryover.md and README.md were printed and compared with what is claimed about them: all agree;
* `grep` for 8R and z_bar in Part I: the bound abs(z_bar)<=8R is used only in the proof of Lemma 6.1 (l. 915, 917), as the text says (the other places with 8R are its statement, l. 663, and Y_max=8R e^{2j_a}, l. 787, which belongs to rho_bar); `grep` for the bounds 4R, 8R in Sections 10-14: l. 1267, 1290, 1291, 1301, 1379/1380, all in the map;
* `grep` for references to Sections 2-7 (2.x, 3.x, ..., "Lemma 2.", "Theorem 4.1", "Lemma 6.", "Proposition 6.", ...) in l. 1198-1710: every hit is in the map or concerns A8/A9.

Constants derived again: pi R; (2/pi) log((1+t)/(1-t)) at t=1/2, 2+2 log 3 = 4.197; sqrt5 R and 2.7R in (B2.2); R^2/(r^2-R^2), 2.54R, 2.25R (at r=7R/5), sqrt2 R in (B2.3); chi(X)=4 chi(O-hat)-2N_Sigma in (B3.1); 8 pi^2 k rho_bar; 8 pi^2 (k+1-1/p) rho_bar at an exceptional orbit that is also critical; barrier (4/3) eps (1-|y|^2), 20 eps d, 16/21 in B.6'. All agree.

Sources of B.R that I opened (arXiv versions) and compared: [Wa] Thm 1.1, [Ki] Thm 1.8, [Ch] Thm 2.7 and (2.46), Alessandrini-Nesi Section 2. What B.R says about them is correct (one small remark: finding C1 below). Not opened: books and papers without an open version.

## Part 3. Three attacks with my own examples

Own programs in `/tmp/refL_round6/own/` (not part of the project; nothing below is used as a proof).

**My test surface.** Half plane {x>0} with one handle: glue Z in dD(a1,0.09) with a2+c(0.2)^2/(Z-a1) in dD(a2,0.4444), a1=e^{0.9i}, a2=0.5-0.05i, c=e^{1.8i}.
So O-hat is a torus minus a disc, there is no circle of the axis, no Sigma (the mechanism is local, Sigma could be added), and z_bar is multivalued only because of the genus.
For f=0, rho_bar is computed with multipoles (residual 1e-8). In the text, surfaces with handles occur only in the finite element programs (`cross_interface.py`, `check_random_surfaces.py`); the counterexample of Prop. B.6(b) and the other direct programs are annuli.

### Attack 1: A3 (is d Z_bar != 0 on dB_R really false? is Lemma B.5 enough?)

*By hand.* Proposition B.6(a), Steps 1-5, derived again: normalization of Z (constant term in iR because of the symmetry), (2.5) for t f_n, diameter 4R from the area theorem, the identity |d_s k|^2=(A^{-1})_ss Jac, dominated convergence in (B3.2), traces, F=(R/R0)Z, (i), (ii), Theta_n, c_n>0, Hurwitz, the counting argument in Step 5 (a zero at Gamma cap dB_R is excluded by Lemma B.3(a)). (b): all hypotheses of Theorem 3 in [A 10.1] checked one by one (connected, oriented, one end after the cut, Sigma a non-empty sphere with theta_+<0, tr K=0, R=0). I could not break it.

*Own example.* (B3.1) predicts sum k_i = 2 for genus 1 and N_Sigma=0, here two critical points of order 1. Found: 0.46006+0.64013i and 0.70618+0.95027i, no others. The second one has |Z|=1.18394, outside the circle |Z|=1.09 that encloses the glued discs. With R0=1.10308, R=4.1 R0, N=1 and f=t f_n as in Step 2 (cut-offs of width 5 % of log(R/R0), C^2), coupled harmonics m+2nl:

| n | t | critical point at r/R | averaged coefficients |
|---|---|---|---|
| 300 | 0 | none in r>=R | - |
| 300 | 0.6 | 0.99624 | 0.9953 |
| 300 | 0.69 | 1.00012 (1.00013 with more harmonics) | 0.9992 |
| 300 | 0.7 | 1.00049 (same with a finer grid) | 0.9995 |
| 300 | 1 | 1.00802 (1.00803 with more harmonics) | 1.0071 |
| 1000 | 1 | 1.0434 | 1.0430 |
| infinity | 1 | Step 4: abs(Z(x_1))/R0 = 1.0733 | 1.0733 |

So for some t between 0.6 and 0.69 a critical point lies exactly on dB_R. The failure of the literal A3 is confirmed on a surface of another topological type. (The method, coupled harmonics in the ring, is that of `check_b6_harmonics.py`, but with own code, own functions and the pair (rho_bar, conjugate function) as unknowns.)
The same happens for larger R with the same R0 and the same surface: R=20 R0: 0.9887R for n=10^3 and 1.0472R for n=10^4; R=100 R0: 1.0050R for n=10^4 and 1.0478R for n=10^5 (t=1). So the failure is not an effect of small R (finding M1). In all these cases sum n b_n^2 R^{-2n}/R^2 <= 0.034 (energy identity: <= 1), the quotient in (B2.3) is <= 0.13 (<= 1), and abs(z_bar^e) <= 2.03R on r=2R (<= 2.54R).

*Consistency test of (B2.3).* For critical points on the line theta=pi/2 only odd n enter the real part, and the Cauchy-Schwarz argument of (B2.3) gives r <= 3^{1/4} R = 1.316R. The ratios abs(Z(x_1))/R0 of all examples (1.093, 1.186, 1.073) respect the bounds, as they must by Step 4.

*Everything in Sections 11, 12 that uses the interface* was then checked against Lemma B.5 only: Lemma 11.1(iii), (iv), Lemma 11.2 (flux 8 pi^2 k rho_bar, boundedness of the density at dB_R), Lemma 11.3, the Sobolev inequality in 11.5, 12.1-12.4. No place needs the literal A3.

### Attack 2: A1, second half (multivalued z_bar, Lemma B.3(c), (B0.4), Lemma B.4, second proof of Lemma 11.3)

*By hand.* The proof that z_bar has periods when O-hat is not a disc (degree count outside the image of the boundary; every boundary circle contains a point of Gamma cup {infinity}, because the sigma_i are arcs, [A 10.2-10.3]); the disc case with several sigma_i; Lemma B.3; Lemma B.4 with its kernel and sign; the second proof of Lemma 11.3 (with t_2-t_1 <= 2j_a+E); the printed proof of Lemma 11.3. No error found.

*Own example* (the handle surface, f=0). Periods of dz_bar: 0.451591 around the glued circle and 1.047725 along the handle, both non-zero: z_bar is multivalued without any circle of the axis, as B1b says. 1200 gradient lines were followed from rho_bar=5 down to rho_bar=0:

* all of them end on Gamma (abs(x) <= 3.5e-5 at rho_bar=0); 165 pass the handle once, 36 twice, 2 three times (Lemma B.3(b));
* the map z_hat -> end point on Gamma is an interval exchange with exactly 4 breaks = 2 critical points times 2 upward lines (Lemma B.3(c): finitely many exceptional lines), and the three intervals between them are translated by 1.05, 0.458 and -0.592, i.e. by the two periods and minus their difference (line spacing 0.008);
* (B0.4) with G=1/(2 pi rho_bar) on {r<1.6}: 4.01688 from the boundary integral, 4.01711 from the sum over the lines.

So z_hat, its injectivity and the coarea formula behave as stated also when the lines run through a handle several times.

### Attack 3: A4(ii)/A5 at the poles and at the exceptional orbits

*By hand.* (B0.1), (B0.2), parity of q_bar under t -> -t (q_bar_td = N^2 f_t f_d is odd), Neumann regularity on the half disc with free test functions, Y>0 at the pole; lift to the slice and averaging over Z_p; flux at e_l: with rho_bar=c+Re w^{p(k+1)} on the slice, alpha=-(p(k+1)-1) log|w| + Lipschitz, the flux over the angle 2 pi/p is 8 pi^2 (k+1-1/p) rho_bar(e_l), as Lemma 11.2 says.

*Exact example at a pole, f not constant on sigma (the case of A5).* g flat, b=t, N=1, f=phi(r^2), r^2=t^2+d^2: rho_bar=s(r) t/r with s=exp of the integral of (1+4r^2 phi'^2)^{1/2}/r satisfies (B0.3) with free test functions, and Y=s(r)/r is smooth and positive at the pole.

*Numerical example at a pole* with q, N, b, f general functions of (t^2,d) (spectral method in (log r, theta), data on r=1 arbitrary). For f=T on sigma, Y agrees near the pole with a polynomial of degree 6 in (t^2,d) up to 9e-8 (r<0.35), additional terms r, t, r log r get coefficients below 2e-5 in the fit, and Y(pole)=1.0841>0. For an input f that is not constant on sigma the misfit is 1.2e-6 (r<0.1), and d_d Y(pole)=-1.77551 agrees with the value -1.775508 that the conormal condition gives by hand. (A first run showed a misfit of 1e-4 that did not decrease; its cause was the inner boundary condition of my program, not the lemma.) So Lemma B.7 and the weak form of B5 are confirmed at the place that I trusted least.

### Additional tests: the mass formula (2.8) with (11.4) in genus 1, f=0 and f not 0

*Without a jump at dB_R.* Second handle surface: a1=0.9+0.8i, a2=0.95-0.75i, both radii 0.3, c=e^{0.7i}, no Sigma. q=|dZ|^2 and b=rho for r>=1.8; near the glued circles b=0.9 and q=0.09|dZ|^2/|Z-a_j|^2 (so both are smooth on the glued surface). So m=0. N=1, f=t p(r)[1-s(r)(1-cos 2n theta)/2] in the ring 1.9<r<3.8, f=t inside, f=0 outside, n=40. Both critical points (order 1) are in the interior; for t=0 they are 0.66185-0.85717i and 1.18481+0.89815i. All terms were computed by quadrature (`mass.py`, `mass2.py`), rho_bar with the coupled harmonics:

| t | max abs(df) | int e^U R dV of g_bar | 2 int abs(grad U)^2 dx | 2P | sum (must be 16 pi m = 0) |
|---|---|---|---|---|---|
| 0 | 0 | -224.9349 | 69.3985 | 155.5363 | -3.2e-6 |
| 0.05 | 0.76 | -233.2097 | 72.6425 | 160.5690 | 1.7e-3 |
| 0.15 | 2.29 | -273.9526 | 94.4818 | 179.4743 | 3.5e-3 (9.5e-3 with twice the step in r) |

So Lemma 11.2 with the term 2P of (11.4), and with it A2, is confirmed on a surface of genus 1. (Existing tests of the mass formula: in `checks/`, f not 0 on annuli; in the package, f=0, also one case of genus 1, `check_mass_handles.py`. New here is genus 1 together with f not 0.)

*With the critical point exactly on dB_R and a jump of the mean curvature there* (B3, item 5; the place where the literal A3 is replaced). Surface of Attack 1, R0=1.12, q=|dZ|^2 and b=rho for r>=1.11, b=0.6 and q=0.04|dZ|^2/|Z-a_j|^2 near the glued circles; f=t p(r)[1-s(r)(1-cos 2n theta)/2] with p(R)=0 but p'(R) not 0, so f_r(R) is not 0 and depends on theta; n=100. (R<4R0 here; the statement is local.) t was chosen such that the outer critical point has abs(r/R-1)<=2e-7. The other one is 0.4601+0.6401i. The interface term is 2 oint e^U (H_in-H_out) dA. `mass3.py`:

| R | t | max abs(f_r(R)) | int e^U R dV off dB_R | interface term | 2 int abs(grad U)^2 dx | 2P (part of the point on dB_R) | sum (must be 0); same with half the step in r |
|---|---|---|---|---|---|---|---|
| 1.187 | 0.011558 | 0.50 | -510.807 | -2.379 | 428.714 | 84.475 (57.922) | 1.7e-2; 3.3e-3 |
| 1.193 | 0.025429 | 1.01 | -508.903 | -7.303 | 431.319 | 84.899 (58.213) | 5.4e-2; 1.2e-2 |

The error decreases like the square of the step. So a critical point on dB_R counts with the full weight 8 pi^2 k rho_bar, as in the interior, and the density at dB_R causes no additional term. This confirms Lemma 11.2 at the interface.

## Part 4. Form

**(i) use, (ii) verdict, (iii) changed argument or place of failure.** Checked for each repair:

| Item | (i) Used in, with numbers | (ii) Verdict | (iii) Argument |
|---|---|---|---|
| A1, first half | yes (B1a; 11.1(ii), (iv), 11.3, (11.5), (6.4), 11.4, (11.13), (N1), (N2), (N4), (6.7), (11.11)) | with changes | complete: Lemmas B.1, B.2, Step 1 new, Steps 2, 3 of A1 with the two changed sentences written out |
| A1, second half | yes (B1b; not used in Sections 11-14; Lemma 11.3 replaces it) | fails if O-hat is not a disc, otherwise true; with changes | place of failure proved (periods); replacement complete: Lemma B.4 and second proof of Lemma 11.3 |
| A2 | yes (B2; Lemma 11.2, (11.5), (11.6), (4.5), (2.9), 13.4) | one change | complete: (B2.1), and which steps of A2 use only the end |
| A3 | yes (B3; 11.1(iii), (iv), 11.2, 11.4, 11.5 Step 1, 12.1, 12.2, 12.4) | true for a disc, fails in general, with changes for w | place of failure named (injectivity of Z_bar), counterexample proved, Lemma B.5 and items 1-6 complete |
| A4(i) | yes (B4; (11.5), (6.3), (6.5), (11.10), (11.11), (11.13)) | verbatim | reason given ((2.7) also where d rho_bar=0; no frame needed) |
| A4(ii) | yes (B4; same places, 11.2, 11.4, (11.12)) | with changes | complete: Lemma B.7 and "The other uses" |
| A5 | yes (B5; 11.3 second item, 5.1) | with changes | complete: atlas, Step 0, Steps 1-3 |
| A6 | yes (B6; 11.3 second item) | one change | complete: (B6.1) with proof; Steps 1, 3, 4 verbatim |
| A7 | yes (B7; 11.3 second item, 5.5) | verbatim | what has to be verified about the region is verified |

The notation is that of the package; the text ends with the list of standard results that are not in A.R (B.R). Every equation number, lemma, section and B-label that the four files cite exists (checked by a script; in carryover.md 34 equation numbers, one of them, (2.46), from [Ch], and 21 section numbers); every quotation of proof.md in carryover.md is literal up to markup.

**Places where a reader has to guess or cannot follow a reference:** see M1, C2, C4 below. Nothing else.

**Standard theorems.** I listed the theorems that each step uses and looked them up in A.R / B.R: all are there. (Elementary facts such as the comparison at an interior maximum in B.6', (a), Caccioppoli's inequality or the divergence theorem for Lipschitz functions are not listed separately; that is in order.) Hypotheses where applied: measurable Riemann mapping theorem (bounded eccentricity: the structures are extended by the standard one) yes; Weyl's lemma yes; [Ki] Thm 1.8 (scalar equation, interface a circle, coefficients smooth or C^{0,1/2} on each side, u Hoelder by De Giorgi-Nash as the start of the induction) yes; [Wa] Thm 1.1 (H1-H5 with phi=0; C^1 dependence on all variables) yes, but see C1; Meyers after the even reflection (symmetric, elliptic, bounded) yes; Rellich and trace on a Lipschitz domain yes; Neumann regularity at a smooth boundary with a smooth metric, also at the poles after t -> -t, yes; [Ch] Thm 2.7 (k>=5) yes, used only as an input as in A2.

## Part 5. The four files compared

* Verdicts in carryover.md (table, sections), README.md (table), short_version.md and map.md (last column): the same for every item, including the qualifications (disc; R large and kappa R^2 <= 1; f as in (2.5) and N=1, not a solution).
* Constants pi R, 4.2R, 8.4R, 2.25R, 2.54R, sqrt5 R, sqrt2 R agree where they occur twice.
* map.md against the paragraphs "Used in": no use is in one of them and missing in the other, except the "harmless" rows, which both name as such ((4.5), 13.4).
* Tables of B8 against [A 6.6] and [A 11.6], row by row: correct, including "the first condition on eps_1 does not involve j_a".
* README, statement on the outdated passages of Appendix A: the three quotations are correct (see C5 for a fourth place).
* Numbers against the saved outputs: all numbers in carryover.md (2.29; 1.1e-6, 1.3e-5, 1.772, 0.312; -1.73, -6.35, -14.73 and "less than 1e-5"; 4.08, 2.85, 1.67, 1.23, 1.077, 1.093; 1.004, 1.016, 0.745-0.75, 1.0646, 1.0815, 1.0902, 1.0931; 1.186, 1.062; 1.01) and the README table with its text (516/44, 557/3, 9.2e-7, 402 surfaces) agree with `checks/*_out.txt`.
* From a private copy I ran check_b2_bound, check_local, check_f5_flux, check_large_R, check_b6_exterior, check_coupling, check_constants and the report of check_random_surfaces: all pass, same output as saved.
* A claim stronger than what is proved: none found. "Not known" items are marked as not known in all files.

## Findings

**FATAL: 0. GAP: 0. MINOR: 1. COSMETIC: 5.** (For the version of 08:13 UTC. In the version of 08:53 UTC all six are settled, see the next section; nothing is open.)

* **M1 (MINOR), B3, Proposition B.6(a).** The statement says "one can choose ... R0, R > 4R0 and a function f". It does not say that R can be as large as one likes for fixed coordinates, R0 and x_1. Section 11 needs the interface only for R >= C(data) (Theorem 4.1, 1.5(b)), so a reader can object that the counterexample might disappear for large R. It does not: Step 1 only needs R > max(4R0, |Z| at the critical points of rho_bar_0 in Omega), and n is chosen after R. *Fix:* add "for every sufficiently large R, with fixed coordinates and R0" to (a). (The verdict does not change; own examples with R=20R0 and 100R0 above.)
* **C1 (COSMETIC), Proof of B.6', (b).** "its coefficients are Lipschitz functions of all variables": hypothesis (H4) of [Wa, Theorem 1.1] is F in C^1 with bounded gradient. The hypothesis is satisfied, because the parenthesis gives g_R -> delta in C^2 and K_R -> 0 in C^1 and the dependence on the gradient is smooth. *Fix:* write "C^1 functions of all variables, with bounds".
* **C2 (COSMETIC), whole text.** References to `checks/`, `reviews/round5_J.md`, `reviews/round1_B_scripts/` and to "the maintainer's remark" cannot be followed by a reader of proof.md with Appendix B. The header explains them, no proof uses them. *Fix:* if the text is added to the package, drop the reviews and quote the remark in one clause.
* **C3 (COSMETIC), B0, proof of (B0.1), (B0.2).** The letters H and P (sans serif) are coefficients of the metric there, and a few lines later H is the Hilbert space of Lemma 11.1(i); P is the sum (11.4) elsewhere. a, b, c (sans serif) are reused in B.3, B.6(a) and B.6(b). *Fix:* other letters in the proof of B0.
* **C4 (COSMETIC), B1b, "If O-hat is not a disc".** "Every boundary circle of O-hat contains a point of Gamma cup {infinity}" is used without the reason (every sigma_i is an arc between two poles, [A 10.2, 10.3], so no boundary circle consists of sigma only). *Fix:* add it in half a sentence.
* **C5 (COSMETIC), README, "If the text is added to proof.md".** Besides the three passages of Appendix A, l. 114 of proof.md (what the proof relies on: "the standard results listed in Appendix A, A.R") would have to name B.R.

## The files changed during this review

I had saved this report early. At 08:58 UTC I found that carryover.md, short_version.md and README.md had been changed at 08:52-08:53 UTC (md5 now 15c26e3c…, fd91ae5c…, 5cd40f0a…); map.md is the same. I compared the two versions line by line (8 changed lines in carryover.md, 1 in short_version.md, 15 in README.md) and read the new carryover.md once more from the beginning to the end. The changes in the mathematical text correspond to the findings above:

* M1: Proposition B.6(a) now says "for every sufficiently large R there is a function f", with the coordinates and R0 chosen before; Step 1 says "and then any R that is larger than 4R0 and larger than |Z| at all critical points of rho_bar_0 in Omega". This is what the proof gives (R is a fixed number in Steps 2-5, n and t are chosen after it). short_version.md and README.md say the same.
* C1: "C^1 functions of all variables, which are bounded together with their first derivatives, independently of R, c, kappa, y_0". Correct for abs(grad u_d) <= 1 and kappa R^2 <= 1.
* C2: no reference to `reviews/` is left in carryover.md; the header says where the maintainer's remark is stated (B1a, Remark (1): correct).
* C3: the coefficients at Gamma are now gamma_ss, gamma_s phi, gamma_phi phi. G=gamma_ss-t^2 gamma_s phi^2/gamma_phi phi and b^2=t^2 gamma_phi phi are correct. The header has a sentence on the sans serif letters.
* C4: the reason is given, with [A 10.3] (l. 1230 of proof.md: sigma_i is a closed arc whose end points are the poles of Sigma_i; correct).
* C5: README names l. 114.

The other changes in README.md concern run times, the number of threads and the statement that the commands were run again at 08:23-08:37 UTC. I did not check run times; the eight programs that I ran give the saved output. In the new version I found no new error, and the verdicts below hold for it as well.

At 09:14:13 UTC the three files were changed once more (md5 of carryover.md: d94fe2a2…). I compared line by line again: in carryover.md the sentence on the sans serif letters now lists those that are taken from [A] (H, P, D, h, w, m(Gamma'), r; the places (11.4), (11.12), (4.4), 11.1, 11.4, 11.6, 8.1 are correct), and "a third reviewer" became "another reviewer"; short_version.md and README.md say "for every large R (in suitable coordinates of the end)", which is what Proposition B.6(a) states; README.md names l. 9 of proof.md and l. 49 of the package's README.md as well (both quotations correct). In `checks/` only comments on run times changed. No new finding. This is the last version that I have seen.

## What I checked and what I did not check

Checked: all statements and proofs in carryover.md B0-B9 (by hand, step by step); all rows of map.md against proof.md; Sections 10-14 (l. 1198-1710) read completely for uses that the map might miss, and 11.1-11.4, 11.6, 12.1, 12.2, 12.4, 13.1, 14.1-14.3 a second time; the tables of B8 against 6.6 and 11.6; four of the sources in B.R; the numbers and references of the four files; the three attacks and the additional tests above; the changes of 08:52-08:53 and of 09:14 UTC.

Not checked: the accepted proof itself (Part I, A1-A9, Section 13) beyond what is used here; the theorems quoted from memory; the source code of the programs in `checks/` (I read only outputs and ran the eight fast ones); the slow programs were not run again (check_interface_flux, check_mass_formula_annulus, check_wormhole, check_b6_direct, check_b6_harmonics, cross_interface, check_crossing_value, check_disc_case, the random cases themselves).

## Verdict per item

| Item | Verdict |
|---|---|
| A1, first half: with changes (B1a, Lemmas B.1, B.2) | NOT REFUTED |
| A1, second half: fails if O-hat is not a disc, true for a disc, with changes in general (B1b, Lemmas B.3, B.4, second proof of Lemma 11.3) | NOT REFUTED |
| A2: with one change (B2, (B2.1)-(B2.3), (2.9)) | NOT REFUTED |
| A3: true for a disc; fails in general (Prop. B.6); with changes for w (Lemma B.5) | NOT REFUTED (M1: Prop. B.6(a) should say that R can be large; the version of 08:53 says it) |
| A3 for solutions with large R and kappa R^2 <= 1 (Prop. B.6') | NOT REFUTED |
| A4(i): verbatim | NOT REFUTED |
| A4(ii): with changes (Lemma B.7) | NOT REFUTED |
| A5: with changes (B5) | NOT REFUTED |
| A6: with one change (B6, (B6.1)) | NOT REFUTED |
| A7: verbatim (B7) | NOT REFUTED |
| Constants and order of the choices (B8) | NOT REFUTED |
| Completeness of map.md | NOT REFUTED |

END OF REPORT
