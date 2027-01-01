# Fractal Weyl exponents in the nontrivial sectors of the four-sphere billiard

Physics Commons PC-016147. Four Dirichlet spheres of radius R = 1 at the vertices of a regular tetrahedron of edge d.
All lengths are in units of R, all wave numbers in units of 1/R.

## 0. Result

For an irreducible representation α of T_d let

    N_α(K;C) = number of resonances k of sector α with 0 < Re k <= K, -C < Im k < 0      (each k counted once),

and let d_H be the Hausdorff dimension of the set of rays, in a two-dimensional cross section, that stay trapped forward in time. Question: does N_α grow like K^(1 + d_H) in the sectors A2, E, T1, T2?

**Answer: yes in all four sectors, within the errors of this numerical work**, if d_H is the Hausdorff dimension. No for the number 0.2354 (d/R = 6) that the posing paper prints as d_H; it is one half of the dimension.

*What was counted.* Zeros of the Gutzwiller-Voros zeta function, that is *semiclassical* resonances, in each symmetry sector. Up to K = 1e4 the lists are complete: in every window the number of zeros equals the winding number of the reduced determinant, and each of the twelve lists was computed twice with different windows. The two versions agree zero by zero (2.48 million zeros, none missing, none double; section 3.2). Above K = 1e4 the density of resonances dN_α/dK was measured in windows on a logarithmic grid.

<!-- RESULT -->
| d/R | sector | growth exponent | constant fixed at the prediction | constant free | 1 + d_H | strips C | range of K | first result, K <= 1.15e6 |
|---|---|---|---|---|---|---|---|---|
| 6 | A2 | **1.473 +- 0.003** | 1.4734 +- 0.0017 | 1.4737 +- 0.0022 | 1.4726 (1.4698-1.4726) | 0.6-0.7 | 332-1.15e7 | 1.474 +- 0.005 |
| 6 | E | **1.473 +- 0.003** | 1.4733 +- 0.0016 | 1.4730 +- 0.0026 | 1.4726 (1.4698-1.4726) | 0.6-0.7 | 332-1.15e7 | 1.473 +- 0.005 |
| 6 | T1 | **1.473 +- 0.004** | 1.4730 +- 0.0021 | 1.4716 +- 0.0031 | 1.4726 (1.4698-1.4726) | 0.6-0.7 | 332-4.85e6 | 1.473 +- 0.005 |
| 6 | T2 | **1.474 +- 0.005** | 1.4736 +- 0.0020 | 1.4709 +- 0.0042 | 1.4726 (1.4698-1.4726) | 0.6-0.7 | 332-4.85e6 | 1.474 +- 0.006 |
| 8 | A2 | **1.416 +- 0.005** | 1.4160 +- 0.0020 | 1.4164 +- 0.0045 | 1.4140 (1.4118-1.4140) | 0.48-0.56 | 332-1.15e8 | 1.414 +- 0.018 |
| 8 | E | **1.414 +- 0.005** | 1.4140 +- 0.0021 | 1.4169 +- 0.0048 | 1.4140 (1.4118-1.4140) | 0.48-0.56 | 332-1.15e7 | 1.413 +- 0.011 |
| 8 | T1 | **1.414 +- 0.006** | 1.4141 +- 0.0024 | 1.4163 +- 0.0058 | 1.4140 (1.4118-1.4140) | 0.48-0.56 | 332-1.15e7 | 1.412 +- 0.013 |
| 8 | T2 | **1.414 +- 0.005** | 1.4140 +- 0.0025 | 1.4176 +- 0.0042 | 1.4140 (1.4118-1.4140) | 0.48-0.56 | 332-1.15e7 | 1.413 +- 0.010 |
| 10 | A2 | **1.378 +- 0.004** | 1.3780 +- 0.0012 | 1.3812 +- 0.0037 | 1.3788 (1.3769-1.3788) | 0.405-0.47 | 332-1.15e8 | 1.379 +- 0.011 |
| 10 | E | **1.377 +- 0.004** | 1.3773 +- 0.0017 | 1.3788 +- 0.0037 | 1.3788 (1.3769-1.3788) | 0.405-0.47 | 332-1.15e7 | 1.378 +- 0.007 |
| 10 | T1 | **1.378 +- 0.005** | 1.3775 +- 0.0017 | 1.3789 +- 0.0043 | 1.3788 (1.3769-1.3788) | 0.405-0.47 | 332-1.15e7 | 1.379 +- 0.009 |
| 10 | T2 | **1.378 +- 0.004** | 1.3775 +- 0.0018 | 1.3784 +- 0.0037 | 1.3788 (1.3769-1.3788) | 0.405-0.47 | 332-1.15e7 | 1.378 +- 0.007 |
<!-- /RESULT -->

![Growth exponents of the four sectors against 1 + d_H at d/R = 6, 8 and 10](figures/fig2_exponents.png)

(The same as a picture; this is Figure 3, explained in section 6.2.)

*How to read the table.* The density of resonances is fitted with c K^s (1 + log-periodic modulation) + b (section 6). The constant b is either fixed at the value chi_α(sigma_d) (d-2)/(4 pi), which follows from a counting argument without a free parameter (section 5), or it is a free parameter. The two columns with four decimals give each variant with its total error (statistical and systematic). The growth exponent is the first value with the total error of the second variant, rounded up. The last column gives the same for K <= 1.15e6. Its central values at d/R = 8 and 10 are blind: the rule was fixed before any exponent had been computed there. The definition of the quoted error is not blind; it was chosen after two internal reviews (section 1), when all these fits were known, and it made the errors larger. The fits use the predicted dimension in one place, the period of the modulation. If the period and the constant are both free parameters, no predicted number enters; the exponents of the four sectors are then 1.4711-1.4737, 1.4161-1.4168 and 1.3783-1.3813 at d/R = 6, 8 and 10, with errors of 0.002 to 0.005. The fitted periods P are a second test, because the expected period is ln 3/d_H in ln K. They give 1 + d_H = 1.471-1.472, 1.412-1.415 and 1.377, with errors of 0.002 to 0.003 (section 6.6).

*Evidence that does not rest on these fits.*
- **Counting without a fit.** At those K where no band of zeros crosses the lower edge of the strip, the number of zeros follows from the mean flight length, the dimension of the sector, the constant b and one integer m, the number of resolved bounces. In all 345 such stretches the lists contain 1149416 zeros and the formula gives 1149436; no stretch differs by more than 4 (section 5, test 4). The integers behind the formula are visible in the operator: its number of significant eigenvalues is (3^m - 3)/6 in A2, 3^m/3 in E, (3^m - 1)/2 in T1 and (3^m + 1)/2 in T2, for k on the lower edge and in the middle of the strip, at every distance and every level m that was tested. The rotation of these eigenvalues with k gives the same density, the constant b included, without any zero (section 5, test 5).
- **Exponents without a fit.** From one level m to the next the density grows by the factor 3. The positions of these steps, averaged over the three strips, give the growth exponents 1.4726 to 1.4733, 1.4135 to 1.4143 and 1.3780 to 1.3788 in the four sectors at d/R = 6, 8 and 10, with an error of about 0.003. The steps lie at the same K in all four sectors, within 1.3 % in the highest period (section 6.9).
- **Prediction.** The first fits (K <= 1.15e6), with the exponent held at 1 + d_H and the constant at its predicted value, give the mean density of resonances between K = 1.2e6 and 1.2e7 (24 values of K; T1 and T2 at d/R = 6: 15 values up to 4.85e6; median of the 18 fits) in all four sectors within 0.5 % at d/R = 6, 0.6 % at 8 and 1.4 % at 10. For A2 at d/R = 8 and 10 the same fits also give the mean density one decade further, between K = 1.2e7 and 1.2e8, within 1.6 % and 0.5 %. Single windows scatter by 3 to 5 %. An exponent that is off by 0.02 misses the mean by about 10 % in the first decade and by 12 to 17 % in the second, or by 4 to 7 % and 8 to 12 % if the constant is free (section 6.6).

*What the statement depends on.*
- **Semiclassical and exact resonances.** For k <= 200 and near k = 500 the two correspond one to one, in all four sectors at all three distances: 8416 of the 8444 exact poles have a partner, the others have k < 2 or lie on the edge of the strip (sections 4.3 and 6.5). In short windows near k = 1000 all 160 exact poles and all 160 semiclassical zeros have a partner (section 4.4). At larger k their distance was computed to first order in 1/k for samples of zeros. It is typically 0.18/k, 0.12/k and 0.09/k at d/R = 6, 8 and 10, without growth up to k = 1.15e6 (in A2: 1.15e7), and shifts of this size do not affect the exponents (section 4.4). That neither these shifts nor what lies beyond the first order (higher orders, diffraction) changes the number of resonances is assumed (section 4.4).
- **Strips.** The errors hold for the strips named in the table. In other strips the same fits (constant at the prediction) give 1.467 to 1.476 for 0.50 <= C <= 0.95 at d/R = 6, 1.410 to 1.417 for 0.40 <= C <= 0.56 at 8 and 1.376 to 1.381 for 0.335 <= C <= 0.47 at 10. At d/R = 6 the narrowest and the widest of these strips give the lowest values, and an error that covers all of them would be 0.006 instead of 0.003 (section 6.8). The deviation of the widest strip becomes smaller as K grows. Strips close to gamma_0/2, one half of the classical escape rate, are excluded; there the exponents are lower in this range of K.
- **The constant b in A2.** With no constant at all the fits of the table give 1.480, 1.422, 1.388 for A2 at d/R = 6, 8, 10 (with K <= 1.15e6: 1.483, 1.427, 1.396). E needs no constant, and T1 and T2 change by 0.003 to 0.004 (0.003 to 0.006). In the sums T1 + T2 and A2 + T2 the constant cancels whatever its size; their exponents are 1.473, 1.414 and 1.377-1.378 (table in section 6.2).

*Excluded values.* The posing paper's 1.2354, 1.2063 and 1.1888 are excluded in every sector, by more than ten quoted errors, and at d/R = 6 also 1.45 and 1.50, by 4.7 or more (section 6.7 applies a more cautious criterion).

*Three further results.*

1. **Dimension.** At d/R = 6, 0.4698 <= d_H <= 0.4726 (the proved inequalities s_2 <= d_H <= s_1 of section 2.2, with s_1 and s_2 evaluated in floating point and checked by two independent codes); a rigorous computation in ball arithmetic gives 0.46121 <= dim_H <= upper box dimension <= 0.48254. The expected value is the upper end, s_1 = 0.4726.
   The value 0.2354 printed in the posing paper is the exponent s for which the sum of (AREA of the regions)^s is stationary. Areas scale like diameter squared, so that number is one half of the dimension (up to 0.4 %). The same holds for the other six distances in the paper's table (up to 0.9 %; for d/R < 6, where the theorem is not proved, the comparison is with the numbers s_1 and s_2, section 2.1).
2. **Agreement between the sectors.** With the predicted constants the exponent of each sector agrees with the mean of the other three within 0.0012, 0.005 and 0.003 at d/R = 6, 8, 10 (K > 300, section 6.6; for K <= 1.15e6 within 0.0016, 0.008 and 0.004), and the densities are proportional to the dimensions of the sectors within 0.7 %, 1.6 % and 0.8 % (sections 6.3 and 6.5). The reason is that all sectors contain the same bands of zeros. Their densities also deviate from the fits together (section 6.6). The four values in a row of the table are therefore not four independent measurements of 1 + d_H.
3. **Why A2 looked too high.** The posing paper fits a power law to N(k) on 0 < k <= k_max. At d/R = 6 (k_max = 2000) this gives 1.30-1.40 for A2 and 1.22-1.31 for A1. All these values lie *below* 1 + d_H = 1.473; A2 looked too high because it was compared with 1.2354. At d/R = 8 and 10 (k_max = 2000 to 6000) the published values are 1.22-2.20 and 1.18-2.33 for A2, 1.18-1.63 and 1.14-1.69 for A1, depending on the strip and on k_max. They lie on both sides of 1.414 and 1.379. The same fits to the lists used here give the same values (all 17 published curves, section 3.3). So the published spectra are right; fits of this kind on such short ranges do not measure the exponent.
   Two effects shape them. The density of resonances has a log-periodic modulation of 20-30 % with a period of one decade or more in K. On a short range it shifts the fitted exponent of every sector by the same amount, which depends on the range: by -0.2 for k <= 2000 at d/R = 6, by up to +0.4 for k <= 2000 and down to -0.2 for k <= 5000 at d/R = 10. The constant b then separates the sectors: it is negative in A2 and T1 and positive in A1 and T2, so it moves A2 up and A1 down, at d/R = 6 by 0.04 and 0.03, at 8 and 10 by up to 0.3 and 0.2. It comes from the only trapped ray that is fixed point by point by a symmetry, the two-sphere orbit in a mirror plane, and relative to the leading term it decays only like K^(-d_H).
   With the exponent 1 + d_H built in, a model with these two effects reproduces the fits within 0.03 at d/R = 6 and within 0.05 at 8 and 10 (`fig6_model.py`, C~ = 1.2 and 1.4). A longer range alone does not help: between k_max = 2000 and 10000 each of these fits changes by 0.27 to 0.97 (C~ = 1.2 to 1.6, `kmax_scan.py`). The posing paper notes that for wide strips and larger intervals the exponents of A2 "seem to approach the correct value" (1.1888 at d/R = 10). In the widest strips at this distance (C~ = 1.55 and 1.6) they reach the value and leave it again. At C~ = 1.55, where the published curves end, the same fit gives 1.42, 1.27, 1.21, 1.18 for k <= 2000, 3000, 4000, 5000 and then 1.20, 1.30, 1.39, 1.54 for k <= 6000, 7000, 8000, 10000.

What is proved, what is numerical and what is heuristic is listed in section 8.

*Where to find what.* Dimension: theorem and proof 2.2, numbers 2.3, upper bound for every sector 2.4. Semiclassical spectra: operator 3.1, completeness 3.2. Comparison with exact resonances: 4.3 (d/R = 6), 6.5 (8 and 10), 4.4 (larger k). Exponents: model and rule 6.1, results at d/R = 6 in 6.2, at 8 and 10 in 6.5, larger K in 6.6, excluded values in 6.7, dependence on the strip in 6.8, exponents without a fit in 6.9. Sources: section 7. Commands: section 9.

## 1. Conventions

* Words w = (w_1,...,w_n), w_j in {0,1,2,3}, w_j != w_{j+1}, label sequences of reflections. The no-eclipse (Ikawa) condition holds: the
  centre of a third sphere has distance d*sqrt(3)/2 > 2R from the axis through two others, for all d/R considered here.
* Irreps of T_d (order 24): A1, A2, E, T1, T2, dimensions 1,1,2,3,3. T_d acts as the permutation group S4 of the spheres.
  Characters on the mirror sigma_d (a transposition of two spheres): A1 +1, A2 -1, E 0, T1 -1, T2 +1.
* gamma_0 is the classical escape rate. C~ = 2C/gamma_0 is the rescaled strip width used in the posing paper.
* Some letters have different meanings in different sections: m is the number of past letters of the operator L_k (3.1), the angular momentum (4.1) and the level, that is the number of resolved bounces (5, 6.9); n is the degree of the polynomials in (m,q,n) and a number of reflections elsewhere; b is the additive constant of the density (5, 6) and the block length in 2.2.
* *Reviews.* "Review 1" to "review 14" are internal checks (folder `reviews/` of the run, not part of these materials; each reviewer's session, ending with its report, is in `trace/subagents/`). Separate AI agents of the same model as the author (Claude Opus 5.6), not independent, started by the author with a fresh context, read the written files and tested them with programs of their own. They are not external referee reports. All 14 ended with the overall verdict "pass with fixes", and the fixes are made. The first ones found real errors in the first versions, not only wording. Review 1: an estimate in the first proof of the bounds for d_H was false, and s_1 was wrong in the fourth digit because of a programming error. The theorem of section 2.2 and its proof were written after that and checked by review 3. Review 2: one pole was missing in the first exact list of E, and the argument why exact and semiclassical zeros stay together at large k was wrong (see sections 4.3 and 4.4 for what replaced it). Review 4: three zeros were listed twice at joints of windows (appendix A, with the errors of this kind that were found later). `log.md` is the author's own record; all its times are UTC.

## 2. The dimension d_H

### 2.1 What the posing paper computes
arXiv:1008.0718v1 defines (its Eq. "HausdorffSums") K^(i)(s) = sum_n (A_n^(i))^s, where A_n^(i) "denotes the area of the n-th region of
initial conditions with T >= i reflections in the surface of section", and takes as d_H the s at which these sums become stationary.
The Hausdorff dimension is defined with diam^s, not area^s. All seven entries of the paper's table are exponents of area sums (`table_posing_paper.py`, area exponent s_A with memory m = 4 against the printed value; the paper cuts digits):

| d/R | 2.5 | 3 | 4 | 5 | 6 | 8 | 10 |
|---|---|---|---|---|---|---|---|
| s_A, here | 0.47748 | 0.38181 | 0.29929 | 0.25967 | 0.23545 | 0.20634 | 0.18884 |
| "d_H", printed | 0.4774 | 0.3818 | 0.2992 | 0.2596 | 0.2354 | 0.2063 | 0.1888 |
| s_2 | 0.9524 | 0.7617 | 0.5972 | 0.5182 | 0.4699 | 0.4118 | 0.3769 |
| s_1 | 0.9630 | 0.7681 | 0.6012 | 0.5213 | 0.4726 | 0.4140 | 0.3788 |

An area is the product of two diameters. The regions are elongated (aspect ratios up to 90 in this section), but the aspect ratio grows only by a few per cent per reflection. The last two rows give the numbers s_2 and s_1 of 2.2 and 2.3. For d/R >= 6 they are proved bounds, s_2 <= d_H <= s_1; for smaller d/R the proof does not apply, and they are the expected bounds. The printed number is one half of the dimension, up to 0.4 % for d/R >= 5 and up to 0.9 % at d/R = 2.5.
The paper then uses s_A in N ~ K^(1+d_H), "with d_H the Hausdorff dimension of the chaotic repeller's stable manifold". The definition in words is the right one for the fractal Weyl law, the number is not. A check without any computation: if no ray escaped, the area sums would be stationary at s = 1
and the law with s_A would give K^2, but Weyl's law in three dimensions is K^3; the dimension of the section would be 2 and gives K^3.

### 2.2 Theorem: two-sided bounds from finitely many words

**Notation in this section.** The balls are called O_1, ..., O_4, the trapped set Omega. The letter k numbers blocks and K is a number of blocks; wave numbers do not occur here.

**Setting.** d >= 6, unit balls O_1..O_4, S_i the boundary of O_i, c_i its centre. Sigma is the plane orthogonal to the direction e of the parallel incoming rays; e is such that the four balls project on disjoint discs of Sigma (true for the section of the posing paper: distances d/sqrt3 and d of the
projected centres). T_+ in Sigma is the set of rays with infinitely many reflections. The itinerary of a ray is the sequence w_1 w_2 ... of the balls it hits. The posing paper looks only at the rays that hit the uppermost ball first; the bounds below hold for this part of T_+ as well (for the lower bound see V_0 in the proof of (ii)). Distances on spheres are geodesic.

**Geometry.** Let beta = arcsin(2/d) <= 19.48 degrees.
(G1) For x in S_a, y in S_b the direction y - x deviates from c_b - c_a by at most beta, because y - x = (c_b - c_a) + z with |z| <= 2.
(G2) A ray that comes from S_a, is reflected on S_b and goes to S_c has an angle of incidence phi <= beta if a = c and phi <= 30 deg + beta if a != c. (2 phi is the angle between the directions to the two neighbours.)
(G3) Its reflection point y has angular distance at most phi + beta <= 30 deg + 2 beta from the axis c_b -> c_a. Every point y of S_b at angular distance eta < 90 deg - beta from this axis is hit from outside by any ray from S_a, with angle of incidence <= eta + beta. Since 3 beta < 60 deg, the reflection points
lie in the interior of a spherical cap of radius < 90 deg that is lit completely; put delta_0 = 60 deg - 3 beta > 0 (distance between the two caps).
(G4) No third ball meets the convex hull of two balls (d sqrt3/2 > 2).
(G5) First reflection (incoming direction e): a ray that only touches S_a goes straight on and hits no other ball, because the discs are disjoint. By compactness the angles of incidence of all rays that are reflected on S_a and then reach another ball are at most some phi* < 90 deg.

**Rays with a given itinerary.** Let w = w_1...w_N be admissible and y a point of the ball O_{w_N}. The function e.y_1 + |y_2-y_1| + ... + |y - y_{N-1}| of y_j in O_{w_j} is convex and has a minimum. At a minimum no y_j is an interior point of O_{w_j} and no path passes straight through a ball, by (G4) and the disjointness of the discs.
Two different minima would be joined by a segment of minima, whose inner points contain an interior point of some ball; so the minimum is unique. The stationarity condition is u_j - u_{j-1} = lambda_j n_j with lambda_j > 0 (u_j directions of flight, n_j outward normals): the law of reflection with incidence from outside. The second
variation is positive definite (convex mirrors), so the ray depends smoothly on y. For y on the sphere let psi_w(y) be its starting point in Sigma, defined on the lit part of S_{w_N}, and F_N its inverse (map to the N-th reflection point). psi_w is injective, because the ray is determined by its starting point.

**Expansion.** For a diverging front with curvature operator B >= 0 (after a reflection) the expansion on a flight of length tau is E = 1 + tau B on the plane orthogonal to the ray. At a reflection B+ = rho B- rho + 2 cos(phi) P^T P (rho the reflection, P the projection along the ray on the tangent plane, P^T P >= 1), after a flight B- = B(1 + tau B)^-1.
Hence E >= 1 + 2 tau cos(phi) after every reflection, all expansions are bounded for the angles in (G2) and (G5), and D F_N is the product of the expansions and reflections along the ray, followed by the projection on the tangent plane of S_{w_N}, whose norm is 1/cos(phi_N) and whose inverse has norm 1.

**Theorem.** Fix m >= 2, b >= 1, q >= 0. For every admissible word W = (W_-m, ..., W_{b+q}) consider the rays y_-m -> ... -> y_{b+q} with y_j in S_{W_j}; the two end points are arbitrary points of their spheres, the points between them obey the law of reflection. Let G be the product of the expansions over the b flights y_0 -> ... -> y_b, and sigma_1 >= sigma_2 its singular values. Let hi(W), lo(W) be numbers with

    hi(W) >= sup 1/sigma_2(G),       lo(W) <= inf 1/sigma_1(G),

sup and inf over all such rays and over all diverging incoming fronts. Let M_hi(s) and M_lo(s) be the matrices between words of length m+q+1 with entries hi(W)^s, lo(W)^s from the first m+q+1 symbols of W to the last m+q+1 symbols (summed over W if b > m+q+1, where W is not determined by them). Then

* (i) if the spectral radius of M_hi(s) is < 1, the upper box dimension of T_+ is <= s;
* (ii) if the spectral radius of M_lo(s) is >= 1, the Hausdorff dimension of T_+ is >= s.

*Proof of (i).* Let x, x' in T_+ have the same first N symbols. F_N(x) and F_N(x') lie in the cap of (G3), and so does the geodesic arc between them. psi_w maps the arc to a curve from x to x'. All rays of this curve have reflection points on S_{w_1}, ..., S_{w_N}, so the inverse of D F_N along the curve has norm at most the product of hi(W_k) over the complete
blocks W_0, W_1, ... of the itinerary contained in w; the other flights (at most m+b+q+1 at the beginning and the end) and the projection contribute factors <= 1. Hence |x - x'| <= c prod_k hi(W_k). For s as in (i) the sum of prod_k hi(W_k)^s over all words converges. Given eps > 0, stop every itinerary at the first block where the product is <= eps.
The stopped words give sets of diameter <= c eps that cover T_+; their number times (eps min hi)^s is at most the convergent sum. So T_+ is covered by O(eps^-s) sets of diameter O(eps).

*Proof of (ii).* Let rho >= 1 be the spectral radius of M = M_lo(s) and v > 0 its right eigenvector (M is primitive). p(V,V') = M(V,V') v(V')/(rho v(V)) are transition probabilities; started from one fixed word V_0, chosen freely, they define a probability measure on itineraries with nu([W_0...W_{K-1}]) <= c prod_{k<K} lo(W_k)^s.
Every itinerary belongs to exactly one point of T_+ (existence: the rays through w_1...w_N towards c_{w_{N+1}} have a limit point, and no grazing occurs; uniqueness: as in (i), every flight after the second reflection contracts by a factor <= 1/(1 + 2(d-2)cos(30 deg + beta)) < 1, the earlier ones by a factor <= 1), so nu is a measure on T_+.
*Distance of two cylinders.* Let the itineraries of x, x' start with V_0, have the blocks W_0...W_{K-1} in common and differ in the block W_K, and let n be the last index up to which all symbols agree. V_0 is common, so n >= m+q+1 >= 3; the blocks W_0...W_{K-1} end at or before n, and n exceeds the end of the last common block (of V_0 if K = 0) by less than b symbols. y = F_n(x) and y' = F_n(x') are points of the same front on S_{w_n}
whose rays go on to different balls. Then |y - y'| >= delta with delta > 0 independent of w: otherwise there are such pairs with y - y' -> 0, the directions of a front depend on the point with a Lipschitz constant <= 1/(d-2), so in the limit one reflected ray from a point of S_{w_n} would meet two other balls, contrary to (G4).
Let delta_1 be half the minimum of delta and delta_0 and U the closed delta_1-neighbourhood of y in S_{w_n}; by (G3) it is lit, with angles of incidence <= 60 deg + 1.5 beta < 90 deg. psi_w is a diffeomorphism from a neighbourhood of U, and x' = psi_w(y') is not in psi_w(U). So the straight segment from x to x' leaves psi_w(U), at a point whose image has distance delta_1 from y. On psi_w(U) the norm of D F_n is at most c prod_{k<K} 1/lo(W_k), since the remaining flights, at most m+b+q+1, have bounded expansion (G2, G5) and the projection at y_n has norm 1/cos(phi_n), bounded on U. Hence delta_1 <= |x-x'| c prod_{k<K} 1/lo(W_k), i.e. |x - x'| >= c' prod_{k<K} lo(W_k).
*Mass distribution.* Let B be a disc of radius r in Sigma. Stop every itinerary that starts with V_0 at the first K with prod_{k<K} lo(W_k) <= r. Two different stopped cylinders have a common part with product > r, so points of T_+ in them have distance >= c' r. Hence at most N_0 stopped cylinders meet B, with N_0 independent of r, and nu(B) <= N_0 c r^s. The mass distribution principle gives dim_H T_+ >= s. QED

**Corollary (trapped set).** For s as in (i), the upper box dimension of the trapped set Omega in the unit sphere bundle is <= 1 + 2s. *Proof.* Take two trapped rays leaving S_i whose next symbols agree up to the point where the product of the hi(W_k) is <= eps, and whose previous symbols agree up to the corresponding point in the past. Let r be the trapped ray with the past of the first
and the future of the second one. The first ray and r have the same past. Let y_-M be a reflection point of the first ray in the past and compare the first ray with the ray that starts at y_-M, has the same symbols and ends at the N-th future reflection point of r: both belong to the spherical front from y_-M, so by the proof of (i) their points at S_i have distance O(eps), and their directions too, since the front has bounded curvature. The constants do not depend on M, and for M -> infinity the second ray tends to r. By time reversal the same holds for r and the second ray. There are O(eps^-s) pasts and O(eps^-s) futures; the flow direction adds 1.

**Long blocks: the limits s_1 and s_2.** The theorem uses blocks of fixed length. For b -> infinity its bounds become the zeros of two pressures. This needs the following uniform estimate.

**Lemma (bounded distortion).** Let W = (W_0, ..., W_b) be admissible. Take two rays that come from some ball to S_{W_0}, are reflected on S_{W_0}, ..., S_{W_b} and go on to some ball, each with any diverging front, and let G, G' be the products of their expansions over the b flights. Then sigma_i(G') <= C sigma_i(G), i = 1, 2, with C independent of W, b, the rays and the fronts (d = 6, 8, 10).

*Proof.* (a) *One step.* Write c = cos(30 deg + beta). After a reflection 2c <= B <= 1/(d-2) + 2/c, because an incoming front that has made a flight has B- <= 1/(d-2), and 1 <= P^T P <= 1/cos^2(phi). Let A_j be the reflection at y_j followed by the flight to y_{j+1}, a map between the planes orthogonal to the incoming and the outgoing flight; G has the singular values of A_{b-1}...A_0. Since d-2 <= tau <= d (by G3 the reflection points lie on the sides of the spheres that face each other),

    |A_j^-1| <= theta = 1/(1 + 2(d-2)c),      |A_j| |A_j^-1| <= kappa = max over tau in [d-2,d] of (1 + tau/(d-2) + 2 tau/c)/(1 + 2 tau c),

and kappa theta = 0.385, 0.209, 0.140 for d = 6, 8, 10; this is < 1.
(b) *Two rays with the same word are close in the middle:* |y_j - y'_j| <= C (theta^j + theta^(b-j)). Let y'' be the ray with the word W from y_0 to y'_b. Move the end point along the straight segment from y_b to y'_b, which lies in the ball O_{W_b}; to each of its points belongs exactly one ray with the word W from y_0 (see "Rays with a given itinerary", with y_0 in the place of the plane), and these rays belong to the spherical front from y_0. By (a), moving the end point by a small amount moves y_j by at most C theta^(b-j) times this amount. So |y_j - y''_j| <= C theta^(b-j). By time reversal |y''_j - y'_j| <= C theta^j.
(c) *Curvatures.* B -> B(1 + tau B)^-1 has the derivative X -> (1 + tau B)^-1 X (1 + tau B)^-1, of norm <= theta^2; all other dependences on the points are Lipschitz, as the angles are bounded by (G2). With (b), |B_j - B'_j| <= theta^2 |B_{j-1} - B'_{j-1}| + C (theta^j + theta^(b-j)), so |B_j - B'_j| <= C (theta^j + theta^(b-j)) (up to a rotation of the planes, which is also Lipschitz in the points).
(d) *Products.* Use orthonormal frames of the planes orthogonal to the flights that depend smoothly on the direction of flight (the directions from O_a to O_b fill a small cap). Then A'_j = A_j (1 + X_j) = (1 + Y_j) A_j with |X_j|, |Y_j| <= C theta^min(j, b-1-j). Let h be the integer part of b/2, P_j = A_{j-1}...A_0 and Q_j = A_{b-1}...A_{j+1}. Moving the factors 1 + X_j (j < h) to the right end and 1 + Y_j (j >= h) to the left end gives

    A'_{b-1}...A'_0 = [prod_{j=b-1..h} (1 + Q_j Y_j Q_j^-1)] A_{b-1}...A_0 [prod_{j=h-1..0} (1 + P_j^-1 X_j P_j)],

with |P_j^-1 X_j P_j| <= kappa^j |X_j| <= C (kappa theta)^j and |Q_j Y_j Q_j^-1| <= C (kappa theta)^(b-1-j). Both brackets are bounded by prod_i (1 + C (kappa theta)^i) < infinity. QED

By the lemma alpha_1(W) = 1/sigma_2(G) and alpha_2(W) = 1/sigma_1(G) are defined by the word up to a bounded factor. (These are, again up to a bounded factor, the singular values of D psi_w.) Let WW' be the word with b + b' flights that is formed from W and a word W' that begins with the last letter of W. Then alpha_1(WW') <= C alpha_1(W) alpha_1(W') and alpha_2(WW') >= alpha_2(W) alpha_2(W')/C.
Let Z_i(b;s) be the sum of alpha_i(W)^s over all admissible words with b flights. By the symmetry of the tetrahedron the words with a given first letter carry 1/4 of this sum, so Z_1(b+b';s) <= (1/4) C^s Z_1(b;s) Z_1(b';s) and Z_2(b+b';s) >= (1/4) C^-s Z_2(b;s) Z_2(b';s).
Therefore the pressures P_i(s) = lim (1/b) ln Z_i(b;s) exist. P_i(0) = ln 3, and since the expansion of one step is between 1/theta and a finite constant Lambda, P_i(s) - t ln Lambda <= P_i(s+t) <= P_i(s) - t ln(1/theta) for t > 0. So P_i is continuous and strictly decreasing to -infinity and has exactly one zero s_i > 0.

**Proposition.** s_2 <= dim_H T_+ <= upper box dimension of T_+ <= s_1, and the upper box dimension of the trapped set is <= 1 + 2 s_1.
*Proof.* Keep m >= 2 and q >= 1 fixed and take hi(W) = sup 1/sigma_2, lo(W) = inf 1/sigma_1 in the theorem. By the lemma hi(W) <= C alpha_1(W) and lo(W) >= alpha_2(W)/C. If s > s_1, all row sums of M_hi(s) are at most 3^q C^s Z_1(b;s) (3^q choices of the symbols after W_b), which tends to 0 for b -> infinity; so its spectral radius is < 1 for large b, and (i) applies. If s < s_2, consider the row sum of M_lo(s) for a given first part V = (W_-m, ..., W_q). It is at least C^-s times the sum of alpha_2(W_0...W_b)^s over the free symbols, and alpha_2(W_0...W_b) >= alpha_2(W_0...W_q) alpha_2(W_q...W_b)/C. The first factor is bounded below, and the sum of alpha_2(W_q...W_b)^s is Z_2(b-q;s)/4, which tends to infinity. So all row sums and with them the spectral radius are >= 1 for large b, and (ii) applies. The last statement follows from the corollary. QED

### 2.3 Numbers

**Proved enclosure** (`dimension_rigorous.py`, ball arithmetic with Arb). All reflection points of all rays with itinerary W are confined to balls by iterating the law of reflection, starting from the whole spheres; the curvature operators are propagated as a centre matrix and an operator-norm radius, starting from 0 <= B-;
spectral radii are bounded by Collatz-Wielandt quotients. Words are counted modulo permutations of the balls, with multiplicities.
`test_dimension_rigorous.py` compares the enclosures with random real rays and random incoming fronts: 600 rays with words of the row (4,1,4), and 600, 300, 300 rays with words of the rows (4,3,4) at d/R = 6, 8, 10. All lie inside. The optimisation over rays and fronts made for review 3 found no violation in any of the 29525 classes of the row (4,3,4) at d/R = 6.

| d/R | m, b, q | words (classes) | lower bound of dim_H | upper bound of the box dimension |
|---|---|---|---|---|
| 6 | 4, 1, 4 | 3281 | 0.45104 | 0.49335 |
| 6 | 4, 3, 4 | 29525 | 0.45799 | 0.48553 |
| 6 | 4, 6, 4 | 797162 | **0.46121** | **0.48254** |
| 8 | 4, 3, 4 | 29525 | **0.40352** | **0.42253** |
| 10 | 4, 3, 4 | 29525 | **0.37000** | **0.38585** |

Longer blocks narrow the interval further: at d/R = 6 the floating-point limits are 0.46989 and 0.47256.

**The limits s_1 and s_2, floating-point values without error control beyond convergence tests.** They are computed from transfer operators on functions of the point and of a
direction (`classical.py`, route A; memory m = 2, 3, 4, patches with q = 1, 2 future symbols, polynomial degrees 3, 4; the last digit is uncertain).

| d/R | area exponent s_A | s_2 (lower bound of dim_H) | 2 s_A | s_1 (upper bound of the box dimension) | gamma_0 (posing paper) |
|---|---|---|---|---|---|
| 6 | 0.235453 | **0.469892** | 0.470905 | **0.472555** | 0.849742 (0.84974) |
| 8 | 0.206344 | **0.411850** | 0.412687 | **0.413969** | 0.682295 (0.68230) |
| 10 | 0.188838 | **0.376943** | 0.377676 | **0.378757** | 0.576185 (0.57619) |

So **0.4698 <= d_H <= 0.4726 at d/R = 6**, 0.4118 <= d_H <= 0.4140 at 8 and 0.3769 <= d_H <= 0.3788 at 10. An independent code written for review 1 (word sums up to 12 reflections, periodic orbits) gives the same s_A, s_1, s_2 and gamma_0 (its session: `trace/subagents/review1_dimension-a57743b4ab2161411/`).
A second independent code, written for review 3 (word sums up to 13 reflections), gives s_1 = 0.472555, 0.413970, 0.378758, s_2 = 0.469892, 0.411849, 0.376943 and the same 2 s_A and gamma_0. The distortion constant of the lemma is close to 1 in practice: in a sample of 60 words for each b, sigma_1 and sigma_2 vary inside a cylinder by at most 5, 3, 2 % for d = 6, 8, 10, without growth from b = 1 to 12 (review 3).
How the bounds approach the limits can be seen with blocks for the derivative between the points on the spheres (`dimension_bounds.py`, d/R = 6, b = 1..6 flights; this is G multiplied by the projections at both ends, which cancel in a product of consecutive blocks, so for q >= 1 the theorem holds for it too): lower 0.45610, 0.45815, 0.46023, 0.46152, 0.46237, 0.46302; upper 0.48686, 0.48459, 0.48235, 0.48097, 0.48005, 0.47935 (floating point, last digit uncertain by 2).

**Direct checks.**
* Route B (`dimension_direct.py`): true boundaries of the regions with up to 9 reflections in the section of the posing paper. Stationary exponents of the area sums 0.23545, 0.20634, 0.18884, of the diameter sums 0.47249, 0.41393, 0.37873; the latter still increase slowly with the number of reflections towards s_1 (review 1). It uses the same covers as route A, so it is no
  independent evidence for d_H = s_1.
* Route C (`box_counting.py d T`): box counting with one point for each of the 3^(T-1) itineraries of T reflections; slopes over whole periods of the log-periodic factor, averaged over the phase (scatter over the phase in brackets).

  | d/R | points | box sizes | slope over the whole range | slope over the period with the smallest boxes | s_2 - s_1 |
  |---|---|---|---|---|---|
  | 6 | 1594323 | 1.7e-11 - 1.7e-3 | 0.4683(12) | 0.4704(4) | 0.4698 - 0.4726 |
  | 8 | 531441 | 1.7e-11 - 1.7e-3 | 0.4099(14) | 0.4122(7) | 0.4118 - 0.4140 |
  | 10 | 531441 | 1.7e-13 - 1.7e-3 | 0.3761(13) | 0.3782(6) | 0.3769 - 0.3788 |

  The slopes rise slowly towards small boxes and end inside the intervals; they cannot separate the two ends. The counts made for review 1 with other points and scales give 0.4719(8), 0.4133(7), 0.3782(5).

**Which value is used.** I use s_1 as the value of d_H in the comparison with the counts: 1 + d_H = 1.4726, 1.4140, 1.3788. That d_H = s_1 is an expectation, not a result: it holds for planar self-affine sets under irreducibility conditions (Barany, Hochman, Rapaport, arXiv:1712.07353), but the maps here are not affine. The uncertainty of 1 + d_H from this source is at most 0.0027 (6), 0.0022 (8), 0.0019 (10), downwards.

### 2.4 Consequence: a proved upper bound for every sector
Nonnenmacher, Sjostrand and Zworski (arXiv:1105.3128, Theorem 1; published in Ann. of Math. 179 (2014) 179-251, doi:10.4007/annals.2014.179.1.3, of which I read only the arXiv version) prove for strictly convex obstacles with the Ikawa condition (here G4) that the number of resonances (with multiplicity)
with r <= |k| <= r+1 and Im k > -C is O(r^(mu+0)), where 2 mu + 1 is the upper box dimension of the trapped set. With the corollary, mu <= s for every s as in (i). A resonance of sector α has multiplicity >= dim α, so for every C > 0 and every sector

    N_α(K;C) = O(K^(1+s))   for every s > s_1 .

With the enclosure of 2.3 this is proved, including the number, for s = 0.4826 at d/R = 6; with the floating-point value of s_1 it holds for every s > 0.4726.
This is a statement about the resonances of the Dirichlet problem. The exponents of section 6 are measured on zeros of the Gutzwiller-Voros zeta function, to which the theorem does not apply; the link between the two is numerical (sections 4.3 and 4.4).

No lower bound with an exponent above 1 is known to me. arXiv:2201.00683 (Theorem 3) gives for the total count, for every delta < 1, that it is not O(r^delta) in a strip that is wide enough, C > C_delta.

## 3. Semiclassical spectra (Gutzwiller-Voros), sector by sector

### 3.1 The operator
A wave on sphere s_0 that arrived through the spheres s_-m,...,s_-1 is written f(y) = a(y) exp(ik S_P(y)), where P = (s_-m,...,s_0) and S_P(y) is the length of the ray that starts at a
fixed source point inside s_-m, is reflected at s_-m+1,...,s_-1 and ends at y. One bounce maps the amplitudes by

    a_P'(x) <- - sum_t exp(ik [S_(t,P')(x) - S_P'(x)]) F(x)^(-1/2) a_P(y(x)),        P = (t,P') without its last letter,

where y(x) is the last reflection point on the ray to x with past (t,P') and F the factor by which the cross section of a thin ray tube grows on the last leg. Amplitudes are polynomials of total degree n on small patches labelled by
m past and q future symbols. The matrix L_k has size (number of words) x (n+1)(n+2)/2.

*Trace.* L_k is a sum of weighted composition operators with contractions y(x). The trace of such an operator is the sum over fixed points of weight/det(1 - Dy). For a periodic orbit of length L with n
reflections and stability eigenvalues L1, L2 this is (for m -> infinity)

    (-1)^n e^(ikL) |L1 L2|^(-1/2) / [(1-1/L1)(1-1/L2)]  =  (-1)^n e^(ikL) / |det(M-1)|^(1/2),

the Gutzwiller-Voros weight used in the posing paper. So det(1 - L_k) is the Gutzwiller-Voros zeta function, and its zeros are the
semiclassical resonances. This holds where the limit m -> infinity exists, that is for Im k not too deep: one more symbol of memory changes the phases by O(k L0^-2m), and the sum of the weights over the words
grows like 3^m L0^-m exp(m |Im k| l0). Here l0 = d - 2 is the length of a flight on the axis of two spheres and L0 = d - 1 + sqrt((d-1)^2 - 1) the stability eigenvalue of the two-sphere orbit per flight. With l0 = 4 and L0 = 9.9 at d/R = 6 the limit exists down to Im k of about -(3 ln L0 - ln 3)/l0 = -1.4 (rough estimate; all strips used here end above -1). No cycle expansion is truncated; the parameters are m, q, n. The phase error of finite m is of order k * (patch size)^2 and falls by a factor ~100 (~200 at d/R = 8) per unit of m.

*Sectors.* Equivariant amplitudes a_{gW}(g y) = D_α(g) a_W(y) are fixed by one representative word per S4 orbit; L_k then acts on (words/24) x polynomials x dim α unknowns.
This handles the orbits on symmetry planes correctly without special weights. The zeta function of the full system is the product of the Z_α^(dim α) over the sectors (for the general form of such factorizations see Borthwick and Weich, arXiv:1407.6134); a zero of Z_α is counted once here, although its multiplicity in the full system is dim α.

### 3.2 Zeros and completeness of the lists
*One window.* In a window |Re(k-k0)| <= h, -C <= Im k < 0, the dominant invariant subspace of L_k0 (all eigenvalues that can reach 1 inside the window) is computed by two-sided block iteration and accepted only if all its right and left residuals are < 1e-4. L_k is expanded to third order in k - k0 on it. The zeros of this reduced problem are found by Newton iteration from the eigenvalues at a grid of expansion points in the window. Every pair of positions closer than 4e-3 is tested with the whole reduced matrix: the first position is iterated to its zero, this zero is divided out of the determinant, and the iteration is repeated from the second position. If it ends in another zero nearby, both are listed; otherwise the second position was a double entry. At the end the number of zeros must equal the winding number of the *reduced* determinant around the window; otherwise the window is reported as failed. No stored list contains a failed window.
(This is the final form of the root search. Most lists were computed with a first form, without the test of close pairs. It failed in two windows, which were then repaired. Appendix A describes them and the tests of the final form.)

*What the count does not see.* It finds every single error of the root search inside a window. Two errors that compensate each other, one zero listed twice and another one missed, would pass. A double entry would be a very close pair, because the positions of one zero agree within about 1e-4, in windows with about 1000 significant eigenvalues within 1e-3. Therefore all pairs of listed zeros closer than 1e-3 were computed again, each with a reduced problem of its own that is centred on the pair (`close_pairs.py`). All 77 pairs are two different zeros (winding number 2 around the pair), and the listed positions are right within 9e-6. The number of pairs closer than s in all lists (61 lists with 5.25 million zeros: 7, 19, 77 and 323 pairs for s = 5e-4, 7e-4, 1e-3 and 1.5e-3, `list_summary.py`) grows like s^4 (from the last number: 4, 15, 64), as for zeros that repel each other. Double entries would be an excess at small s.
The count would also not notice an eigenvalue that is missing in the invariant subspace. Two tests look for this. (a) On 345 stretches with 1.1 million zeros the number of zeros can be calculated independently (section 5, test 4). No stretch differs by more than 4 zeros, and the sum of all differences is zero within its error. (b) Samples were counted with the full determinant det(1 - L_k): 926 zeros in 11 intervals (3.3), and, with operators programmed independently, 599 zeros in 44 windows by review 2 (A2, E at d/R = 6), 2412 zeros in 159 windows by review 4 (T1, T2 at d/R = 6, all sectors at 8 and 10), 529 zeros in 25 windows by review 7 (K > 1.2e6 and wide strips), 377 zeros in 6 windows by review 8 (all at d/R = 6: A2, K = 1.15e5 and 4.85e6; T1, 1.27e6 and 4.85e6; T2, 1.04e6 and 4.85e6) and 1014 zeros in 30 windows by review 9 (A2 at d/R = 8 and 10, K = 1.5e7 to 1.15e8: 678 zeros in 20 windows; T1 and T2 at d/R = 6, K = 2.2e6 to 4.85e6: 336 in 10). The five reviews together counted 4931 zeros in 264 windows. No count was wrong. Reviews 7 and 9 found their zeros before they looked at the lists (contour integrals with the full matrix or with an exact reduction of it).

*Joints.* Two neighbouring windows give slightly different positions for a zero near their joint. A zero that close to the joint can be listed by both windows or by neither. The driver therefore compares what two neighbouring windows find near their joint, matches the zeros one to one within 2e-3 and keeps every zero once (`zeros.joints`; `test_joints.py` puts joints on listed zeros, also on deep ones, and finds every zero once). This tolerance is large enough: among the zeros of the table below, which were computed in two different windows, only 34 in 3.51 million have positions that differ by more than 1e-3, and two by more than 2e-3. Both are far from a joint. Within 0.02 of a joint the largest difference is 1.6e-3 (complete lists).
Some lists are older than this comparison: all lists of the four sectors with K <= 1.2e6, the lists of A2, E and T1 at d/R = 8 with K > 1.2e6, and the windows of A2 (K <= 1.2e6) in the wide strip. (The lists of the control sector A1 are older too. They were not computed twice.) The three double entries that review 4 found among their 3.0 million zeros are removed (appendix A). The older lists were tested for further errors in two ways.

(i) *Second determination.* They were computed once more, now with the comparison at the joints and with windows of another width, so that nearly all joints lie at other places. Every older list was compared one to one with the new one (`compare_lists.py`: all zeros of both lists that are closer than 4e-3 are joined to clusters, and every cluster must contain equally many zeros of both lists). Zeros within 4e-3 of the lower edge are left out, because their partner can lie outside the strip: 1.1 % of the complete lists. Review 11 compared them as well. All have a partner except 44, and these lie within 6e-4 of the edge. The lists in the wide strip (C = 0.95) were compared with the same new lists, for Im k > -0.70. Both determinations use the same operator and nearly the same root search, so this tests the windows, not the operator.

<!-- S3-SECOND -->
| d/R | sector | first list | zeros compared: k <= 1e4 / windows, K = 1.15e4 to 1.15e6 / above | missing in the second list | missing in the first list | groups of zeros closer than 4e-3 | median distance | largest distance | zeros with distance > 1e-3 / > 2e-3 |
|---|---|---|---|---|---|---|---|---|---|
| 6 | A2 | C = 0.70 | 77310 / 99374 / . | 0 | 0 | 40 | 9e-7 | 2e-3 | 7 / 1 |
| 6 | E | C = 0.70 | 161130 / 101678 / . | 0 | 0 | 177 | 1e-6 | 1e-3 | 9 / 0 |
| 6 | T1 | C = 0.70 | 238154 / 102261 / . | 0 | 0 | 389 | 9e-7 | 1e-3 | 2 / 0 |
| 6 | T2 | C = 0.70 | 244453 / 102926 / . | 0 | 0 | 362 | 9e-7 | 2e-3 | 4 / 1 |
| 6 | A2 | C = 0.95 (not in the sum) | 77311 / 99374 / . | 0 | 0 | 40 | 9e-7 | 1e-3 | 2 / 0 |
| 6 | E | C = 0.95 (not in the sum) | 161129 / 101678 / . | 0 | 0 | 177 | 1e-6 | 2e-3 | 6 / 0 |
| 8 | A2 | C = 0.56 | 94924 / 64778 / 30906 | 0 | 0 | 115 | 5e-7 | 1e-3 | 2 / 0 |
| 8 | E | C = 0.56 | 199817 / 66985 / 30961 | 0 | 0 | 453 | 6e-7 | 2e-3 | 2 / 0 |
| 8 | T1 | C = 0.56 | 294572 / 67874 / 30918 | 0 | 0 | 953 | 5e-7 | 5e-4 | 0 / 0 |
| 8 | T2 | C = 0.56 | 302956 / 68635 / . | 0 | 0 | 226 | 5e-7 | 1e-3 | 3 / 0 |
| 10 | A2 | C = 0.47 | 91461 / 61251 / . | 0 | 0 | 24 | 4e-7 | 8e-4 | 0 / 0 |
| 10 | E | C = 0.47 | 195067 / 63553 / . | 0 | 0 | 129 | 4e-7 | 2e-3 | 2 / 0 |
| 10 | T1 | C = 0.47 | 287131 / 64103 / . | 0 | 0 | 311 | 3e-7 | 1e-3 | 1 / 0 |
| 10 | T2 | C = 0.47 | 296983 / 65152 / . | 0 | 0 | 297 | 4e-7 | 1e-3 | 2 / 0 |
| all | | | 3505313 | 0 | 0 | 3476 | | | 34 / 2 |
<!-- /S3-SECOND -->

(".": no second determination, because this list was already made with the comparison at the joints. For K > 1.2e6 this was an earlier form with a smaller tolerance: A2 and E at d/R = 6, T2 at 8, all sectors at 10. The positions are more accurate there: in the three lists of this range that were computed twice the two positions of a zero differ by at most 1.5e-4, and only two of 94136 differ by more than 1e-4, the tolerance used then. With differences of this size 0.002 lost or doubled zeros are expected at the 1232 joints of the seven lists, and 0.04 if the differences are three times as large (`joint_risk.py`). Test (ii) below includes all these lists.)

The comparison found one error in the first lists. One zero of T1 at d/R = 6, k = 94927.4812 - 0.6794i, was missing. It lies 8e-5 from a joint. It has been added, and the results that use this list were computed again; their central values and errors did not change in the printed digits (appendix A). Only the sample at k = 1.14e6 in section 4.4 was not repeated; it uses no zeros near the added one. Apart from it the lists agree zero by zero: in 3.51 million zeros none is missing in one of them, and none is listed twice. The table shows the state after the repair. In a test with artificial errors the comparison found every removed zero, also next to a close neighbour, and every added double entry. The two positions of a zero differ by 1e-6 or less in the median and by at most 2.3e-3. For the zeros with the largest differences in each of the twelve complete lists the full matrix shows errors of up to 1.7e-3 in the first lists and up to 2.0e-3 in the second ones, whose windows are wider (`test_position_errors.py`). In the wide windows of A2 (K = 1.15e4 to 1.15e6) the zeros below Im k = -0.70 have no second determination. There the zeros around every one of the 1892 joints were computed again, in windows centred on the joint (`shared_joints.py --all`): 37913 zeros, one third of them below -0.70. They agree one to one with the list. These deep zeros are used only where a strip with C > 0.70 is named, not in the main result.
Some joints are common to both determinations. In the complete lists, with windows of width 1.5 and 2.2, this happens every 33 units of k, at 303 of 6666 joints. A zero lost there could be missing in both lists. The zeros around all 3933 common joints were therefore computed a third time, in windows centred on the joint (`shared_joints.py`): 39678 zeros, 387 of them within 2e-3 of a joint (409 expected from the density). They agree one to one with both lists.

(ii) *Zeros near the joints.* Review 7 compared the number of listed zeros near the joints with the number expected from the density. A lost zero gives a deficit, a double one an excess. In the lists with K > 1.2e6 (1779 joints) there are 91 zeros within 1e-4 of a joint (98.9 expected), 294 (296.8) within 3e-4 and 1004 (989.3) within 1e-3; in the older lists 616 (614.7), 1860 (1844.2) and 6145 (6147.3). This is a test of the average. It cannot show single errors.

*Parameters.* (m,q,n) at d/R = 6: (3,1,6) for k <= 300, (3,1,4) to 1.2e4, (4,1,4) to 1.2e5, (5,1,4) to 1.2e6; above, (6,1,4) in A2 and E and (5,1,4) in T1 and T2, which end at K = 4.85e6. At d/R = 8 and 10, where the contraction is stronger: (3,1,6) for k <= 300, (3,1,4) to 1.15e5, (4,1,4) to 1.15e6, (5,1,4) to 1.15e7, (6,1,4) to 1.15e8 (A2 only). The truncation errors are measured in section 6.4.

### 3.3 Checks
All tests in this list were made at d/R = 6, except where another distance is given. For d/R = 8 and 10 see also the independent counts by review 4 in 3.2.
* `po.py`, `test_orbits.py`: independent periodic-orbit code; the 14 orbits with up to 3 symbols agree with the table of nlin/0209032 (d/R = 6) in every printed digit (length, stability eigenvalues, symmetry class).
* `test_traces.py`: tr L_k^n, n = 1..5, against the periodic-orbit sums in all five sectors at k = 10, 100, 1000; worst relative error at k = 1000: 4.6e-2 (m=2), 4.9e-4 (m=3), 9.6e-6 (m=4). (At k = 10 one small trace, A2 with n = 3, has the larger relative errors 2.7e-3 for m = 3 and 1.2e-3 for m = 4.)
* `test_count_full.py`: winding number of the full determinant det(1-L_k) (no spectral reduction, no expansion in k) against the number of zeros in the lists (C = 0.69):
  A2 [1000,1003] 8/8, [5000,5030] 261/261, [9000,9001.5] 13/13, [29972,29976] 109/109, [104455,104457] 62/62; E [1000,1001.5] 9/9, [5000,5006] 109/109; T1 [1000,1001.5] 15/15, [5000,5006] 160/160; T2 [1000,1001.5] 16/16, [5000,5006] 164/164.
* `test_polish.py`: random zeros of the production lists, polished by Newton iteration on the full matrix (no reduction, no expansion in k). Shifts: A2 300 < k < 1e4 (300 zeros) median 2e-7, largest 2.5e-4; E (150) 3e-7, 2.2e-5; T1 (60) 3e-7, 2e-6;
  T2 (60) 1e-7, 3e-6; A2 k < 300 (100) 2e-6, 1.4e-4; A2 1.1e4-1.2e5 (60) 2e-7, 2.3e-4; A2 near 1e6 (8) 4e-7, 2e-6.
* `test_solver2.py`: a window of width 1.5 solved in one piece and in three pieces (own invariant subspaces and expansions): the same zeros, 136 at k = 1e6 (A2), 94 at 1e5 (E), 40 at 9000 (T1), 178 at 1.2e5 (T1, d/R = 8), 53 at 5000 (E, d/R = 10); median distance 6e-8 to 2e-7, largest 1.3e-4.
* `convergence.py`: production parameters against larger m and n at the upper end of each regime (table in section 6.4).
* `repro_fig6.py`: the published exponents of Fig. 6 of the posing paper (k <= 2000, digitized from the vector figure) are reproduced:
  A2: C~ = 1.2: 1.316 (published) / 1.320 (here); 1.3: 1.317 / 1.319; 1.4: 1.316 / 1.317; 1.5: 1.358 / 1.360. A1: 1.241 / 1.243; 1.232 / 1.235; 1.217 / 1.219; 1.266 / 1.262.
* `repro_fig678.py`: the same for all 17 curves of its Figs. 6 to 8 (A1 and A2 at d/R = 6, 8, 10; k <= 2000 to 6000), at each of their 2852 points. The median difference of the exponents is 0.002. In 16 curves the largest difference is 0.007; in A1 at d/R = 6 it grows from 0.007 at C~ = 1.51 to 0.018 at 1.55 (the paper warns that wide strips may contain resonances that have not converged).
* `kmax_scan.py`: the same fits continued to k_max = 10000, for A1 and A2 at the three distances and C~ = 1.2, 1.4, 1.6. They do not settle: between k_max = 2000 and 10000 each of the 18 series varies by 0.27 to 0.97, and at k_max = 10000 the values lie between 1.09 and 1.78. (Also C~ = 1.55 for A2 at d/R = 10, see section 0.)

## 4. Exact scattering, sector by sector

### 4.1 Equations
Outside the spheres psi = sum_i sum_lm b^i_lm h_l(k r_i) Y_lm(r_i), with outgoing spherical Hankel functions around the four centres. The Dirichlet condition on sphere j reads
b^j_lm h_l(k) + j_l(k) sum_{i != j} sum_l'm' G^{ji}_{lm,l'm'} b^i_l'm' = 0, G the translation coefficients. Resonances are the k (Im k < 0) with a non-trivial solution.

I use the *directed-pair* form. Let beta^{(i->j)} be b^i expressed in a frame whose z axis points from i to j. Translation along z conserves m. After hitting j the wave travels on to i (back-scattering, a reversal of z) or to
one of the two other spheres (a rotation by 120 degrees). In sector α equivariance leaves one pair, (0->1), with values in the representation space, and beta = T(k) beta with

    T = -[ D(g1)(-1)^(l+m) + 2 P D(g2) U(Q2) ] A^m(k),     A^m_{l'l}(k) = sum_q w_q P_l'm(x_q) P_lm(c_q) h_l(k r_q)/h_l(k),
    r_q = sqrt(1+d^2+2 d x_q),  c_q = (x_q+d)/r_q ,

g1 = (0 1), g2 the 3-cycle 0->2, 1->0, U(Q2) the Wigner rotation, P the projector on functions invariant under the mirror (2 3) acting on the representation space and on y -> -y. A^m is the projection of
the wave emitted by the source sphere on the surface harmonics of the target sphere, done by Gauss-Legendre quadrature (w_q, x_q). l <= k + 4.5 k^(1/3) + 4, |m| <= k/d + 3 k^(1/3) + 3.
Resonances are the k at which T(k) has the eigenvalue 1.

*Finding them* (`run_exact.py`). For k < 12: all zeros of the full determinant det(1 - T(k)), by subdivision of the strip with winding numbers and Newton iteration (`low_k.py`). For k > 12: windows as in 3.2 (invariant subspace at the
window centre, Taylor expansion in k, winding-number check), after which every pole is polished on the operator evaluated at the pole itself (`Exact.polish`; not all poles near k = 1000, see 4.4). The tests of the subspace described in 3.2 are not built into this program; in the stored lists the relative residual of the kept eigenvectors is below 1e-4 throughout. Polished poles agree with the zeros of the full determinant to 1e-7 or better.

### 4.2 Checks
All tests in this list were made at d/R = 6. The programs are the same at all distances; the exact poles at d/R = 8 and 10 were checked by review 4 with two programs of its own (all 212 poles with Re k < 17.4, for A2 with Re k < 26.5: largest difference 2.7e-10, none missing; 24 further poles with 45 < Re k < 60: 2.6e-11). It also recomputed the 54 poles of T1 and T2 at d/R = 6 with Re k < 17.5 (2.2e-9, none missing).
* `test_exact.py`, `test_translation.py`: Bessel functions 8e-16, rotations 4e-15 (orthogonality 1.4e-12 up to l = 240), translation by the addition theorem inside the target sphere 9e-14 (k = 12) and 6e-12 (k = 60), and against 40-140 digit arithmetic 3e-13 (k = 60, 300).
* `test_bc.py` (definition-level test): psi rebuilt from the four outgoing expansions vanishes on all four spheres: max|psi| = 1.1e-10 (A2, k = 20.14321-0.64074i), 2.7e-11 (E, 14.67193-0.42874i),
  1.9e-11 (T1, 12.49347-0.39607i), 1.2e-11 (T2, 12.83859-0.49012i), against 0.2-0.6 at distance 1.12 from the centres.
* `test_exact2.py`: winding number of the full matrix determinant equals the number of poles (A2 1, E 2, T1 2, T2 2 in unit intervals at k = 20, 14.3, 12.1, 12.3).
* `test_full_matrix.py` (no symmetry reduction): characteristic matrix of all four spheres in one frame, programmed from the addition theorem with 3j symbols, nothing shared with `exact.py`. For 0.1 < Re k < 4.9, Im k > -0.69 the winding number of its
  determinant is 55.0000; the lists give 1*5 (A1) + 1*0 (A2) + 2*4 (E) + 3*5 (T1) + 3*9 (T2) = 55. At every listed pole the number of vanishing singular values is the dimension of the sector (1, 2, 3, 3; largest vanishing one 2e-14, smallest other one 3e-2).
* `test_henseler.py`: the matrix printed by Henseler, Wirzba and Guhr (arXiv:chao-dyn/9701018, section "Four Spheres") for A1 and A2, programmed independently. A2: its zeros and the polished poles agree in all 8 decimals printed
  (15.68930248-0.68156108i, 17.17670968-0.66335229i, 18.66147513-0.65003265i), and the winding numbers agree. A1: the 7 poles with 0.1 < k < 8 agree to 4e-15. (For A1 the weight of m = 0 must be g_0 = 1/sqrt2 instead of the printed sqrt2; this misprint was noted by Main et al., arXiv:nlin/0209032. For A2 the weight does not enter.)
* `cmp_henseler.py`: all 67 exact A1 resonances with 0 < Re k < 20 and Im k > -1.44 shown in Fig. 8 of that paper (read from the vector file, unit 0.0035 in Re k and 0.0004 in Im k) are reproduced within half a unit. For Im k > -1.04 the two sets coincide; 47 further poles that I find with -1.45 < Im k < -1.04 are not in the figure.
* `cmp_main2002.py`: Main, Wunner, Atilgan, Taylor and Dando (arXiv:nlin/0209032, Fig. 1a) compared exact and semiclassical A1 resonances of this system before, for 0 < Re k < 50. Their poles were read from the vector file (unit 0.009 in Re k, 0.0003 in Im k). For Im k > -0.69 all 55 exact and all 53 semiclassical poles of the figure are in the lists used here, within 0.006 and 0.0005, and the lists have no other pole in this range. The same holds for Im k > -0.94 (90 exact and 82 semiclassical poles) and for the 102 exact poles with Im k > -1.03.

### 4.3 Exact against semiclassical poles (d/R = 6, Im k > -0.7)

<!-- S4-EXACT -->
| sector | list | exact poles | matched one-to-one | median k*abs(diff) | exact poles without partner | semiclassical zeros without partner |
|---|---|---|---|---|---|---|
| A2 | 0-200 | 212 | 212 | 0.187 | none | none |
| E | 0-200 | 543 | 541 | 0.178 | 0.29-0.571i, 1.097-0.552i | none |
| T1 | 0-200 | 755 | 750 | 0.179 | 0.537-0.608i, 1.409-0.674i, 1.914-0.637i, 12.318-0.699i, 141.124-0.7i | none |
| T2 | 0-200 | 883 | 878 | 0.176 | 0.275-0.534i, 0.893-0.49i, 1.346-0.688i, 18.635-0.7i, 148.163-0.7i | none |
| A2 | near 500 | 10 | 10 | 0.179 | none | none |
| E | near 500 | 13 | 13 | 0.175 | none | none |
| T1 | near 500 | 17 | 17 | 0.179 | none | none |
| T2 | near 500 | 19 | 19 | 0.175 | none | none |
| A1 | 0-60 | 68 | 66 | 0.170 | 0.708-0.592i, 1.365-0.68i | none |
| all | | 2520 | 2506 | | | |
<!-- /S4-EXACT -->

(`exact_vs_sc.py 6`; matching tolerance 0.25 in the long lists and 0.05 near k = 500.) In the four nontrivial sectors together, without A1, 2440 of 2452 exact poles are matched. The exact poles without partner are of two kinds: poles with k < 2, and poles within 0.002 of the line Im k = -0.7, whose partner lies just outside the strip. Main et al. (arXiv:nlin/0209032) had found exact A1 poles without a semiclassical partner at small k and attribute them to diffraction at the spheres, which the Gutzwiller-Voros zeta function does not contain. In a deeper strip there are more of them: in their figure 1a (A1, Im k > -0.95) the last one has Re k = 5.2 (review 5).

The difference is mainly a shift along the real axis. Exact minus semiclassical position, times k, medians over the matched poles in each range of Re k (number of poles in brackets):

<!-- S4-SHIFT -->
| sector | 0-5 | 5-20 | 20-50 | 50-100 | 100-200 | near 500 and above |
|---|---|---|---|---|---|---|
| A2, k*Re(diff) | . | -0.163 (3) | -0.184 (21) | -0.188 (34) | -0.178 (154) | -0.179 (10) |
| E, k*Re(diff) | -0.141 (2) | -0.157 (17) | -0.174 (60) | -0.179 (102) | -0.179 (360) | -0.175 (13) |
| T1, k*Re(diff) | -0.111 (2) | -0.161 (18) | -0.180 (80) | -0.182 (134) | -0.178 (516) | -0.179 (17) |
| T2, k*Re(diff) | -0.122 (6) | -0.166 (30) | -0.170 (97) | -0.174 (175) | -0.176 (570) | -0.174 (19) |
| A1, k*Re(diff) | -0.112 (3) | -0.165 (14) | -0.169 (36) | -0.183 (13) | . | . |
| A2, k*Im(diff) | . | +0.043 (3) | +0.030 (21) | +0.011 (34) | +0.006 (154) | +0.002 (10) |
| E, k*Im(diff) | +0.062 (2) | +0.035 (17) | +0.022 (60) | +0.006 (102) | +0.002 (360) | +0.001 (13) |
| T1, k*Im(diff) | +0.093 (2) | +0.042 (18) | +0.023 (80) | +0.008 (134) | +0.005 (516) | +0.001 (17) |
| T2, k*Im(diff) | +0.045 (6) | +0.039 (30) | +0.018 (97) | +0.005 (175) | +0.006 (570) | -0.001 (19) |
| A1, k*Im(diff) | +0.055 (3) | +0.033 (14) | +0.014 (36) | -0.001 (13) | . | . |
<!-- /S4-SHIFT -->

So k_exact = k_GV - 0.18/k on average. The imaginary part of the shift is much smaller. The median of k|Im(diff)| falls from 0.006-0.011 (50 < k <= 200) to 0.002-0.003 near k = 500, but single poles reach 0.07 for k <= 200 and 0.05 near 500.
The shift is small compared with the mean distance of neighbouring poles, and the ratio of the two decreases like K^(-(1-d_H)).

### 4.4 Larger k: the first correction to the semiclassical spectrum
*(The derivation is the usual formal short-wave expansion; the rest is numerical.)*

Exact poles are known only up to the k of the tables above, and in short windows near k = 1000 (table near the end of this section). At larger k the distance between the exact resonances and the zeros of det(1 - L_k) can be estimated from the next order of the short-wave expansion. This section derives it, tests it on every exact pole with k > 2, and then applies it at large k. (For discs in the plane Vattay and Rosenqvist, arXiv:chao-dyn/9509015, worked out this order along single periodic orbits and applied it to the resonances of three discs; Weibert, Main and Wunner, arXiv:nlin/0203009, did the same by harmonic inversion. Both papers name an earlier calculation of this kind, which I have not opened. Weibert et al. found a disagreement of about 20 % between this order and the exact spectrum for one orbit, could not explain it, and wrote that the theory "still contains unanswered questions". In the tests below, which compare complete spectra of the four spheres pole by pole, no such disagreement appears.)

**The operator.** Fix the word of past reflections. It selects one wave front, so that one ray passes through every point z. Let psi = exp(ikS) [a_0 + a_1/(ik) + ...] with |grad S| = 1. The Helmholtz equation gives, order by order,

    2 grad S . grad a_j + a_j Lap S = - Lap a_(j-1),        a_(-1) = 0,

and on a Dirichlet sphere the reflected amplitude is minus the incoming one at every order. Let y(z) be the last reflection point of the ray through z and g = J^(-1/2), where J(z) is the factor by which the cross section of the ray tube has grown since y(z); then 2 grad S . grad g + g Lap S = 0. Between the spheres a_0(z) = g(z) a_0(y(z)), and one bounce y -> x of length l maps

    a_0(x) <- - g(x) a_0(y),        a_1(x) <- - g(x) [ a_1(y) - (1/2) int_0^l (Lap a_0)(z(s)) / g(z(s)) ds ],        z(s) = y + s (x-y)/l.

So the operator of one bounce is L_k + L^(1)_k/(ik) + O(1/k^2). L^(1)_k has the same phases and factors as L_k, but every basis polynomial p(y(x)) is replaced by -(1/2) int Lap[g p(y(.))]/g ds. `first_correction.py` takes the Laplacian by differences of fourth order with a separate ray for every point (13 points around each of 12 points of a flight; 20 points and half the step give the same five digits). A simple zero k of det(1 - L_k) with left and right null vectors u, v moves by

    delta k = - <u, L^(1)_k v> / (ik <u, (dL_k/dk) v>) + O(1/k^2),

where <u, v> is the bilinear product, without complex conjugation.

**Test on one orbit.** For the two-sphere orbit alone (`first_correction.py two d`, (3,1,6), k = 100) k*Re(delta k) = -0.1248, -0.0833, -0.0625 at d/R = 6, 8, 10. The exact resonances of two spheres that belong to the lowest transverse state of this orbit (`two_sphere_shift.py`) give -0.1250, -0.0833, -0.0625, that is -1/(2 l0) with l0 = d - 2. What remains is 0.20/k^2, 0.12/k^2, 0.09/k^2.

**Test on the exact poles, one by one** (`first_correction.py exact d sector ..`). Observed is the exact minus the semiclassical position, where the semiclassical zero is computed with the same operator as the prediction ((4,1,4) in A2, (3,1,6) in E, T1 and T2); predicted is delta k. The test covers all exact poles with k > 2 of the lists; for some poles at the edge of the strip the semiclassical partner lies just below it. The table gives k^2*abs(observed - predicted) by ranges of k, median and in brackets the largest value:

<!-- S4-FIRST -->
| d/R | sector | poles | 2-10 | 10-20 | 20-50 | 50-100 | 100-200 | near 500 |
|---|---|---|---|---|---|---|---|---|
| 6 | A2 | 222 | . | 0.43 (0.48) | 0.57 (0.58) | 0.60 (0.63) | 0.57 (0.68) | 0.54 (0.66) |
| 6 | E | 554 | 0.33 (0.38) | 0.43 (0.62) | 0.50 (0.60) | 0.55 (0.62) | 0.54 (0.86) | 0.53 (0.61) |
| 6 | T1 | 769 | 0.34 (0.49) | 0.48 (0.73) | 0.54 (0.64) | 0.57 (0.61) | 0.55 (0.96) | 0.55 (0.69) |
| 6 | T2 | 897 | 0.38 (0.77) | 0.49 (0.83) | 0.49 (0.77) | 0.53 (0.71) | 0.53 (1.04) | 0.53 (0.61) |
| 8 | A2 | 220 | . | 0.33 (0.37) | 0.36 (0.43) | 0.38 (0.39) | 0.38 (0.40) | 0.33 (0.41) |
| 8 | E | 615 | 0.22 (0.24) | 0.32 (0.48) | 0.30 (0.40) | 0.32 (0.37) | 0.34 (0.45) | 0.33 (0.49) |
| 8 | T1 | 793 | 0.21 (0.28) | 0.30 (0.42) | 0.34 (0.49) | 0.34 (0.39) | 0.36 (0.50) | 0.34 (0.41) |
| 8 | T2 | 1043 | 0.22 (0.33) | 0.30 (0.45) | 0.30 (0.75) | 0.31 (0.39) | 0.33 (0.48) | 0.32 (0.38) |
| 10 | A2 | 254 | . | 0.23 (0.25) | 0.26 (0.29) | 0.27 (0.28) | 0.28 (0.28) | 0.26 (0.27) |
| 10 | E | 765 | 0.15 (0.19) | 0.23 (0.33) | 0.22 (0.30) | 0.22 (0.27) | 0.24 (0.27) | 0.23 (0.29) |
| 10 | T1 | 1005 | 0.15 (0.19) | 0.20 (0.31) | 0.25 (0.32) | 0.24 (0.29) | 0.25 (0.28) | 0.23 (0.27) |
| 10 | T2 | 1277 | 0.16 (0.24) | 0.23 (0.31) | 0.21 (0.46) | 0.22 (0.33) | 0.23 (0.34) | 0.22 (0.43) |
<!-- /S4-FIRST -->

The shifts themselves, in the two highest ranges:

<!-- S4-FIRST2 -->
| d/R | sector | range of k | poles | observed k*Re(shift): median (range) | predicted | observed k*Im(shift): range | predicted |
|---|---|---|---|---|---|---|---|
| 6 | A2 | 100-200 | 154 | -0.181 (-0.199 to -0.166) | -0.181 (-0.199 to -0.167) | -0.007 to +0.021 | -0.011 to +0.017 |
| 6 | A2 | near 500 | 10 | -0.179 (-0.195 to -0.175) | -0.179 (-0.195 to -0.175) | -0.000 to +0.008 | -0.002 to +0.007 |
| 6 | E | 100-200 | 360 | -0.179 (-0.225 to -0.121) | -0.179 (-0.225 to -0.122) | -0.032 to +0.053 | -0.035 to +0.048 |
| 6 | E | near 500 | 13 | -0.176 (-0.187 to -0.159) | -0.175 (-0.187 to -0.159) | -0.006 to +0.015 | -0.007 to +0.014 |
| 6 | T1 | 100-200 | 517 | -0.178 (-0.222 to -0.138) | -0.178 (-0.220 to -0.137) | -0.052 to +0.072 | -0.056 to +0.067 |
| 6 | T1 | near 500 | 17 | -0.179 (-0.199 to -0.159) | -0.179 (-0.199 to -0.159) | -0.026 to +0.047 | -0.028 to +0.046 |
| 6 | T2 | 100-200 | 571 | -0.176 (-0.246 to -0.090) | -0.177 (-0.248 to -0.088) | -0.066 to +0.054 | -0.072 to +0.050 |
| 6 | T2 | near 500 | 19 | -0.174 (-0.188 to -0.166) | -0.174 (-0.188 to -0.166) | -0.008 to +0.022 | -0.009 to +0.021 |
| 8 | A2 | 100-200 | 120 | -0.127 (-0.131 to -0.109) | -0.127 (-0.131 to -0.110) | -0.004 to +0.012 | -0.006 to +0.010 |
| 8 | A2 | near 500 | 16 | -0.117 (-0.132 to -0.113) | -0.118 (-0.132 to -0.113) | -0.002 to +0.005 | -0.003 to +0.004 |
| 8 | E | 100-200 | 336 | -0.119 (-0.137 to -0.088) | -0.119 (-0.138 to -0.088) | -0.016 to +0.025 | -0.017 to +0.024 |
| 8 | E | near 500 | 18 | -0.119 (-0.155 to -0.076) | -0.119 (-0.155 to -0.076) | -0.018 to +0.037 | -0.019 to +0.036 |
| 8 | T1 | 100-200 | 425 | -0.122 (-0.141 to -0.095) | -0.122 (-0.141 to -0.095) | -0.016 to +0.017 | -0.018 to +0.016 |
| 8 | T1 | near 500 | 26 | -0.119 (-0.132 to -0.087) | -0.119 (-0.132 to -0.087) | -0.007 to +0.026 | -0.008 to +0.025 |
| 8 | T2 | 100-200 | 590 | -0.117 (-0.136 to -0.088) | -0.117 (-0.137 to -0.086) | -0.039 to +0.040 | -0.040 to +0.038 |
| 8 | T2 | near 500 | 28 | -0.115 (-0.127 to -0.100) | -0.115 (-0.127 to -0.100) | -0.009 to +0.012 | -0.009 to +0.011 |
| 10 | A2 | 100-200 | 132 | -0.096 (-0.097 to -0.095) | -0.096 (-0.097 to -0.095) | -0.000 to +0.006 | -0.002 to +0.003 |
| 10 | A2 | near 500 | 15 | -0.093 (-0.094 to -0.086) | -0.093 (-0.094 to -0.086) | -0.003 to +0.004 | -0.003 to +0.004 |
| 10 | E | 100-200 | 398 | -0.088 (-0.094 to -0.074) | -0.088 (-0.094 to -0.075) | -0.006 to +0.015 | -0.007 to +0.014 |
| 10 | E | near 500 | 23 | -0.088 (-0.097 to -0.071) | -0.088 (-0.097 to -0.071) | -0.007 to +0.007 | -0.008 to +0.006 |
| 10 | T1 | 100-200 | 522 | -0.091 (-0.095 to -0.076) | -0.091 (-0.095 to -0.076) | -0.006 to +0.010 | -0.007 to +0.009 |
| 10 | T1 | near 500 | 34 | -0.088 (-0.093 to -0.079) | -0.088 (-0.093 to -0.079) | -0.004 to +0.008 | -0.005 to +0.008 |
| 10 | T2 | 100-200 | 682 | -0.086 (-0.102 to -0.074) | -0.086 (-0.102 to -0.074) | -0.014 to +0.019 | -0.015 to +0.018 |
| 10 | T2 | near 500 | 37 | -0.085 (-0.115 to -0.060) | -0.085 (-0.115 to -0.060) | -0.016 to +0.019 | -0.016 to +0.019 |
<!-- /S4-FIRST2 -->

![Distance between exact and semiclassical resonances, before and after the first correction](figures/fig_first_correction.png)

*Figure 1.* Distance of every exact pole from its semiclassical partner (k <= 200 and near k = 500 and 1000, all four sectors). Gray: the semiclassical zero as it is; blue: after the predicted first correction has been added. The dashed lines are c/k and c'/k^2 with the constants written next to them. Near k = 1000 most poles of E, T1 and T2 are not polished (see the last table of this section), which widens the blue group there.

The shift differs from pole to pole, and the prediction follows it for every pole. Without the correction the distance is typically 0.18/k at d/R = 6, 0.12/k at 8 and 0.09/k at 10. With it, about 0.5/k^2, 0.3/k^2 and 0.2/k^2 remain, with nearly the same coefficient from k = 20 to the largest k. This is about 2.7 times what remains for the two-sphere orbit, at each of the three distances, and so of the size expected of the next order. The largest differences (up to 1.0/k^2) occur at poles whose first shift is also large (k*abs(delta k) = 0.20 to 0.25), often with a second pole nearby. They come from the next order of the operator and not from the formula for a single zero: solving det(1 - L_k - L^(1)_k/(ik)) = 0 directly changes these positions by less than 0.2/k^2 (review 6). So wherever both spectra are known, their difference is understood up to O(1/k^2). Review 6 reproduced the shifts at d/R = 6 with a program of its own that sums over periodic orbits and has neither a finite memory nor finite differences.

**Large k** (`first_correction.py large ..`). The same prediction for the zeros of the lists that follow a given k:

<!-- S4-LARGE -->
| d/R | sector | Im k | k | (m,q,n) | zeros (interval of k) | predicted k*Re(shift): median (range) | k*Im(shift): rms, range | finite-memory term |
|---|---|---|---|---|---|---|---|---|
| 6 | A2 | -0.47 to -0.39 | 1.00e3 | (4,1,4) | 30 (11) | -0.182 (-0.193 to -0.169) | 0.004, -0.009 to +0.010 | < 1e-3 |
| 6 | A2 | -0.47 to -0.40 | 9.00e3 | (5,1,4) | 20 (2.2) | -0.176 (-0.189 to -0.165) | 0.003, -0.004 to +0.004 | < 1e-3 |
| 6 | A2 | -0.70 to -0.41 | 1.15e5 | (6,1,4) | 20 (0.49) | -0.180 (-0.190 to -0.159) | 0.006, -0.013 to +0.015 | < 1e-3 |
| 6 | A2 | -0.67 to -0.43 | 1.15e6 | (7,1,4) | 12 (0.088) | -0.176 (-0.192 to -0.159) | 0.011, -0.026 to +0.017 | < 1e-3 |
| 6 | A2 | -0.64 to -0.43 | 1.15e7 | (8,1,4) | 6 (0.012) | -0.174 (-0.182 to -0.169) | 0.013, -0.017 to +0.025 | < 1e-3 |
| 6 | A2 | -0.89 to -0.75 | 1.00e3 | (4,1,4) | 20 (3.1) | -0.172 (-0.188 to -0.151) | 0.012, -0.015 to +0.039 | < 1e-3 |
| 6 | A2 | -0.84 to -0.73 | 1.15e5 | (6,1,4) | 8 (0.13) | -0.173 (-0.180 to -0.157) | 0.006, -0.015 to +0.008 | < 1e-3 |
| 6 | E | -0.69 to -0.40 | 1.00e3 | (4,1,4) | 20 (3) | -0.180 (-0.189 to -0.149) | 0.009, -0.022 to +0.024 | < 1e-3 |
| 6 | E | -0.64 to -0.40 | 1.15e5 | (6,1,4) | 8 (0.12) | -0.175 (-0.190 to -0.171) | 0.007, -0.015 to +0.005 | < 1e-3 |
| 6 | E | -0.67 to -0.42 | 1.15e6 | (7,1,4) | 6 (0.02) | -0.177 (-0.180 to -0.165) | 0.004, -0.006 to +0.008 | < 1e-3 |
| 6 | E | -0.94 to -0.70 | 1.00e3 | (4,1,4) | 20 (1.8) | -0.172 (-0.199 to -0.143) | 0.011, -0.018 to +0.031 | < 1e-3 |
| 6 | T1 | -0.70 to -0.41 | 1.00e3 | (4,1,4) | 20 (1.9) | -0.178 (-0.190 to -0.158) | 0.005, -0.010 to +0.007 | < 1e-3 |
| 6 | T1 | -0.70 to -0.42 | 1.15e5 | (6,1,4) | 8 (0.084) | -0.176 (-0.198 to -0.135) | 0.018, -0.033 to +0.031 | < 1e-3 |
| 6 | T1 | -0.67 to -0.47 | 1.15e6 | (7,1,4) | 6 (0.017) | -0.175 (-0.181 to -0.143) | 0.013, -0.029 to +0.009 | < 1e-3 |
| 6 | T2 | -0.69 to -0.40 | 1.00e3 | (4,1,4) | 20 (1.7) | -0.176 (-0.188 to -0.166) | 0.006, -0.012 to +0.010 | < 1e-3 |
| 6 | T2 | -0.54 to -0.41 | 1.15e5 | (6,1,4) | 8 (0.052) | -0.177 (-0.183 to -0.161) | 0.005, -0.008 to +0.004 | < 1e-3 |
| 6 | T2 | -0.60 to -0.45 | 1.15e6 | (7,1,4) | 6 (0.016) | -0.173 (-0.180 to -0.168) | 0.002, -0.005 to +0.002 | < 1e-3 |
| 8 | A2 | -0.41 to -0.30 | 1.00e3 | (4,1,4) | 20 (4.8) | -0.120 (-0.126 to -0.114) | 0.001, -0.002 to +0.002 | < 1e-3 |
| 8 | A2 | -0.50 to -0.32 | 1.15e5 | (5,1,4) | 12 (0.29) | -0.116 (-0.131 to -0.106) | 0.003, -0.004 to +0.005 | < 1e-3 |
| 8 | A2 | -0.53 to -0.33 | 1.15e6 | (6,1,4) | 12 (0.11) | -0.115 (-0.123 to -0.109) | 0.003, -0.005 to +0.008 | < 1e-3 |
| 8 | A2 | -0.56 to -0.39 | 1.15e7 | (7,1,4) | 6 (0.015) | -0.117 (-0.128 to -0.114) | 0.006, -0.007 to +0.008 | < 1e-3 |
| 8 | E | -0.51 to -0.35 | 1.15e6 | (6,1,4) | 8 (0.033) | -0.115 (-0.121 to -0.108) | 0.009, -0.011 to +0.022 | < 1e-3 |
| 8 | T1 | -0.51 to -0.33 | 1.15e6 | (6,1,4) | 8 (0.019) | -0.115 (-0.127 to -0.102) | 0.011, -0.022 to +0.022 | < 1e-3 |
| 8 | T2 | -0.51 to -0.35 | 1.15e6 | (6,1,4) | 8 (0.014) | -0.115 (-0.120 to -0.102) | 0.005, -0.009 to +0.008 | < 1e-3 |
| 10 | A2 | -0.39 to -0.29 | 1.00e3 | (4,1,4) | 20 (3.5) | -0.087 (-0.099 to -0.085) | 0.002, -0.003 to +0.004 | < 1e-3 |
| 10 | A2 | -0.39 to -0.28 | 1.15e6 | (6,1,4) | 12 (0.18) | -0.088 (-0.095 to -0.078) | 0.003, -0.004 to +0.006 | < 1e-3 |
| 10 | A2 | -0.31 to -0.29 | 1.15e7 | (7,1,4) | 6 (0.039) | -0.087 (-0.091 to -0.084) | 0.001, -0.002 to +0.002 | < 1e-3 |
| 10 | E | -0.39 to -0.29 | 1.15e6 | (6,1,4) | 8 (0.07) | -0.086 (-0.098 to -0.077) | 0.002, -0.001 to +0.003 | < 1e-3 |
| 10 | T1 | -0.42 to -0.28 | 1.15e6 | (6,1,4) | 8 (0.031) | -0.086 (-0.098 to -0.078) | 0.003, -0.007 to +0.004 | < 1e-3 |
| 10 | T2 | -0.46 to -0.29 | 1.15e6 | (6,1,4) | 8 (0.023) | -0.088 (-0.092 to -0.081) | 0.004, -0.008 to +0.005 | < 1e-3 |
<!-- /S4-LARGE -->

The medians do not grow with k, in A2 up to k = 1.15e7 and in E, T1 and T2 up to 1.15e6, at all three distances. The spread of k*Re(shift) does not grow either. The rms of k*Im(shift) is larger in some rows at high k (A2 at d/R = 6: 0.004, 0.003, 0.006, 0.011, 0.013 from k = 1e3 to 1.15e7); the samples are too small to decide whether it grows. Each row has only 6 to 30 zeros from one short interval. So the table shows the typical shift and its spread, but not the rare large values (among the 878 poles of T2 at d/R = 6 with k < 200 the largest k*abs(delta k) is 0.25). The rows with Im k < -0.70 belong to the wide strip of section 6.2; deep in the strip the shifts have the same size.

The last column concerns the finite memory. With m past letters the zeros of L_k are displaced by the phase error of the truncated past, of order k L0^(-2m). L^(1)_k returns the opposite displacement, because its amplitudes carry the phase difference. The corrected position k + delta k therefore does not depend on m, but delta k alone is the physical shift only if the displacement is small. `first_correction.py memory` measures it with three values of m:

<!-- S4-MEMORY -->
| d/R | sector | k | zeros | median of k*Re(delta k) with m = 4 | m = 5 | m = 6 | factor per letter: median (range) | k*abs(difference of the corrected positions, m = 5 and 6): largest |
|---|---|---|---|---|---|---|---|---|
| 6 | A2 | 1.15e5 | 12 | +2.454 | -0.156 | -0.180 | 107 (61 to 156) | 1.4e-3 |
| 8 | A2 | 1.15e6 | 8 | +12.575 | -0.059 | -0.114 | 225 (203 to 249) | 5.3e-3 |
| 10 | A2 | 1.15e6 | 6 | +1.278 | -0.084 | -0.087 | 337 (269 to 357) | 1.3e-2 |
<!-- /S4-MEMORY -->

The table for large k uses an m for which the displacement is negligible, and the last column estimates it from these factors. (An earlier version of this section used smaller m and removed the displacement with the factor L0^2 of the two-sphere orbit. Review 6 showed that this was wrong by up to 10 %.)

**Number of zeros.** Small shifts of known zeros do not by themselves give equal counts, because the corrected determinant could have additional zeros. The condition is one on the boundary of the counting region: if the correction changes det(1 - L_k) there by a relative amount below 1, both determinants have the same number of zeros inside (Rouche's theorem). For the first correction this was tested in the following windows (`first_correction.py count ..`; the numbers of zeros are winding numbers of the two determinants):

<!-- S4-COUNT -->
| d/R | sector | window | (m,q,n) | zeros in the list | zeros of det(1 - L) | zeros of det(1 - L - L^(1)/(ik)) | largest relative change of the determinant on the boundary |
|---|---|---|---|---|---|---|---|
| 6 | A2 | [1000, 1003], Im k > -0.69 | (4,1,4) | 8 | 8.0000 | 8.0000 | 5.3e-3 |
| 6 | E | [1000, 1001.5], Im k > -0.69 | (4,1,4) | 9 | 9.0000 | 9.0000 | 4.6e-2 |
| 6 | T1 | [1000, 1000.6], Im k > -0.69 | (4,1,4) | 4 | 4.0000 | 4.0000 | 2.4e-2 |
| 6 | T2 | [1000, 1000.6], Im k > -0.69 | (4,1,4) | 5 | 5.0000 | 5.0000 | 4.5e-2 |
| 6 | A2 | [9000, 9001], Im k > -0.69 | (4,1,4) | 8 | 8.0000 | 8.0000 | 2.2e-3 |
| 6 | E | [9000, 9000.6], Im k > -0.69 | (4,1,4) | 10 | 10.0000 | 10.0000 | 2.3e-3 |
| 6 | A2 | [114976, 114976.5], Im k > -0.69 | (5,1,4) | 19 | 19.0000 | 19.0000 | 9.0e-4 |
| 8 | A2 | [1000, 1003], Im k > -0.55 | (4,1,4) | 12 | 12.0000 | 12.0000 | 3.5e-3 |
| 8 | E | [1000, 1001.5], Im k > -0.55 | (4,1,4) | 14 | 14.0000 | 14.0000 | 1.8e-2 |
| 8 | T1 | [1000, 1000.6], Im k > -0.55 | (4,1,4) | 8 | 8.0000 | 8.0000 | 8.9e-2 |
| 8 | T2 | [1000, 1000.6], Im k > -0.55 | (4,1,4) | 9 | 9.0000 | 9.0000 | 1.8e-2 |
| 10 | A2 | [1000, 1003], Im k > -0.46 | (4,1,4) | 16 | 16.0000 | 16.0000 | 4.2e-3 |
| 10 | E | [1000, 1001.5], Im k > -0.46 | (4,1,4) | 17 | 17.0000 | 17.0000 | 9.8e-3 |
| 10 | T1 | [1000, 1000.6], Im k > -0.46 | (4,1,4) | 10 | 10.0000 | 10.0000 | 2.1e-2 |
| 10 | T2 | [1000, 1000.6], Im k > -0.46 | (4,1,4) | 11 | 11.0000 | 11.0000 | 7.7e-2 |
<!-- /S4-COUNT -->

**Exact poles near k = 1000.** What lies beyond the first correction is not contained in these winding numbers. So the exact poles themselves were computed there too (`run_exact.py`, lists in `data/k1000`), in all sectors at all three distances, for Im k > -0.7, -0.56 and -0.47 at d/R = 6, 8 and 10. The semiclassical zeros were computed in the same windows independently of the exact ones (`sc_ref.py`, (4,1,5)):

<!-- S4-K1000 -->
| d/R | sector | Re k | exact poles | matched one-to-one | exact / semiclassical without partner | observed k*Re(shift): median (range) | predicted | k^2*abs(observed - predicted): median (largest) |
|---|---|---|---|---|---|---|---|---|
| 6 | A2 | 1000-1003 | 8 | 8 | none / none | -0.181 (-0.193 to -0.169) | -0.181 (-0.193 to -0.169) | 0.57 (0.63) |
| 6 | E | 1000-1001.5 | 10 | 10 | none / none | -0.180 (-0.189 to -0.149) | -0.180 (-0.189 to -0.149) | 0.56 (0.69) |
| 6 | T1 | 1000-1001 | 10 | 10 | none / none | -0.177 (-0.190 to -0.157) | -0.177 (-0.190 to -0.158) | 0.56 (0.68) |
| 6 | T2 | 1000-1001 | 10 | 10 | none / none | -0.176 (-0.188 to -0.165) | -0.176 (-0.188 to -0.165) | 0.54 (0.91) |
| 8 | A2 | 1000-1003 | 12 | 12 | none / none | -0.120 (-0.125 to -0.114) | -0.120 (-0.125 to -0.114) | 0.34 (0.38) |
| 8 | E | 1000-1001.5 | 14 | 14 | none / none | -0.118 (-0.127 to -0.096) | -0.118 (-0.127 to -0.096) | 0.36 (0.43) |
| 8 | T1 | 1000-1001 | 13 | 13 | none / none | -0.120 (-0.125 to -0.103) | -0.120 (-0.125 to -0.103) | 0.34 (0.38) |
| 8 | T2 | 1000-1001 | 14 | 14 | none / none | -0.114 (-0.128 to -0.102) | -0.114 (-0.128 to -0.102) | 0.33 (0.53) |
| 10 | A2 | 1000-1003 | 16 | 16 | none / none | -0.087 (-0.099 to -0.085) | -0.087 (-0.099 to -0.085) | 0.23 (0.29) |
| 10 | E | 1000-1001.5 | 17 | 17 | none / none | -0.089 (-0.094 to -0.075) | -0.089 (-0.094 to -0.074) | 0.29 (0.75) |
| 10 | T1 | 1000-1001 | 17 | 17 | none / none | -0.088 (-0.099 to -0.075) | -0.088 (-0.099 to -0.075) | 0.27 (0.80) |
| 10 | T2 | 1000-1001 | 19 | 19 | none / none | -0.088 (-0.097 to -0.074) | -0.088 (-0.098 to -0.074) | 0.23 (0.59) |
| all | | | 160 | 160 | | | | |
<!-- /S4-K1000 -->

(Matching: `exact_vs_sc.py d ../data/k1000`, tolerance 0.05. Shifts: `first_correction.py exact .. --folder ../data/k1000`; they refer to the zeros of (4,1,4), polished by Newton's method, from which the unpolished zeros of `sc_ref.py` differ by up to 4e-5. All poles of A2 and those of E at d/R = 6 were polished as described in section 4.1. In T1 and T2 at d/R = 6 only the three poles with Im k < -0.6, next to the edge of the strip, were polished (`polish_poles.py`); they moved by 1e-6 to 3e-6. The others are not polished. Their positions can be wrong by up to about 1e-6, that is 1/k^2, and this explains the largest values in the last column: as a test the pole with the largest value was polished in E, T1 and T2 at d/R = 10 and in T2 at 8. These four poles moved by 2e-7 to 8e-7, and their values fell from 0.53-0.80 to 0.22-0.32, `test_polish_worst.py`.)

Every exact pole has a semiclassical partner and every semiclassical zero an exact one. The shifts are the predicted ones, and the remainder has the size found for k = 20 to 500. In the twelve windows near k = 1000 of the table under "Number of zeros" (lower edge 0.01 higher, T1 and T2 only up to 1000.6) the exact lists contain exactly the numbers of zeros given there. So both determinants have the same number of zeros in these windows, as far as the lists are complete (next paragraph). The exact poles contain all higher orders and diffraction, and therefore this comparison goes beyond the test of the first correction; but it covers only 1 to 3 units of k at one value of k.

*Are the exact lists complete?* In each of the 39 windows of width 0.5 the number of poles equals the winding number of the reduced determinant (section 4.1). This does not show that the invariant subspace contains every eigenvalue that leads to a pole. For this question review 13 programmed the operator T(k) in another way and computed its eigenvalues with another solver (ARPACK). No code is shared with `exact.py`; the equations and, nearly, the cut-offs are the same. Let k_0 be a point in the middle of the strip and l the mean length of a flight. Each of the leading eigenvalues mu of T(k_0) predicts poles near k_0 + (i ln mu + 2 pi n)/l. The review compared such predictions with 102 poles in ten of the lists; `test_complete_k1000.py` does it with the same operator for all twelve lists and over their whole length (23 points k_0). Each of the 160 stored poles has its own prediction, at a distance of at most 0.015. A prediction without a stored pole counts as a disagreement only if it is more than 0.03 away from the lower edge of the strip and from the ends of the list; there is none. 14 more predictions without a stored pole lie closer to an edge, one of them just inside (E at d/R = 6, 1000.727 - 0.696i). All 14 were identified one by one, by review 14 and with `edge_predictions.py`: each belongs to a zero that lies outside, by at least 0.0049. Seven of them belong to zeros beyond the ends of the lists in Re k, the other seven, all at d/R = 6, to zeros below Im k = -0.70, for example 1000.728 - 0.705i in E and 1000.130 - 0.709i in T1. So this test finds no missing pole. It would notice: if any one of the stored poles is taken out of its list, the program reports it in 149 of 160 cases; the other 11 lie within 0.03 of an edge and would appear among the predictions listed there. At seven stored poles the operator of the review has the eigenvalue 1 within 2e-6. With 12 more degrees l and 8 more orders m than in the runs of `run_exact.py` for the stored lists (L = 1060, and M = 202 or 135 at d/R = 6 or 10) the poles of A2 in 1000.5 < k <= 1001 move by less than 2e-12.

**A weaker test without the true operator** (`shift_sensitivity.py`): every amplitude is multiplied by 1 + ic/k with four real *functions* c of order one of the flight length and the amplitude, and the zeros are computed again. In all sectors, at all three distances and for k = 1e2 to 1.2e6 the zeros move by k*abs(delta k) <= 0.53, again without growth. Reviews 2 and 4 found the same with operators of their own.

**Consequence for the exponents.** If every zero of the lists is moved by (-0.18 + i b)/k with b = 0, 0.25 or -0.25, the central values of section 6.2 (K <= 1.2e6) change by at most 6e-5 at d/R = 6, 2.8e-4 at 8 and 1.5e-4 at 10 (`shift_effect.py`). Moving all zeros by ib/k is the same as moving the edge of the strip by b/k in the opposite direction, so this includes the choice of the edge. The exact and the semiclassical counts therefore have the same growth exponents over the computed range under one assumption: the first correction and everything beyond it (higher orders and diffraction) together change det(1 - L_k) by a relative amount below 1 on the boundaries of the counting regions, where a boundary may be moved by up to 0.25/k to avoid zeros that lie on it. This is supported by the complete lists for k <= 200 and the short windows near k = 500 and k = 1000, which match in both directions, by the winding numbers in the table under "Number of zeros" (up to k = 1.15e5), and by a remainder of 0.2/k^2 to 0.5/k^2 that does not depend on k where it can be measured. It is not proved: the first correction was tested with winding numbers only in the windows of that table, the remainder is not bounded, and exact poles far from every semiclassical zero are not excluded outside the stretches of k for which there are exact lists. (For discs in the plane Wirzba, arXiv:chao-dyn/9712015, points out that the limit of long cycles and the limit k -> infinity do not commute in general; Nonnenmacher, Sjostrand and Zworski, arXiv:1105.3128, remark on the posing paper that counting with the zeta function "does not have a rigorous justification and may well be inaccurate".)

## 5. The sector correction

*(Heuristic. The coefficient has no free parameter and is tested numerically. Section 6.2 also gives the exponents that follow without any use of this section.)*

**Counting cells.** The resonant states at wave number k live close to the trapped set. They can be counted by quantum cells: the cylinders of all words of a length n(k) at which the cylinders have the size that a wave of this length can resolve. T_d permutes the cells in the same way as the words. A word is mapped to itself by g only if g fixes
every letter. The identity fixes all words. A mirror sigma_d exchanges two spheres and fixes the other two, so it fixes exactly two words of each length, 0101... and 1010...: the two-sphere orbit in its plane. C3, C2 and S4 fix no admissible word. The permutation representation on M cells therefore contains the sector α

    (1/24) [dim α M + 6 * 2 chi_α(sigma_d)]  =  (dim α/24) M + chi_α(sigma_d)/2

times. One state per cell means l/(2 pi) states per unit of k, l being the length of a flight, and l = l0 = d - 2 for the two fixed words. Hence, with the total count N_e (each multiplet with its multiplicity),

    N_α(K) = (dim α/24) N_e(K) + chi_α(sigma_d) K l0/(4 pi) + ...

This is half a state more per bounce in the sectors that are even under the mirror and half a state less in the odd ones. The argument assumes that a strip contains about one state per cell. It cannot hold for very narrow strips, and it says nothing about wide ones.
(The same number results from the two-sphere orbit alone: its resonances k = (pi n - i ln L0)/l0 have the density l0/pi and are even under sigma_d. This does not mean that the term appears only when C exceeds the depth ln(L0)/l0 = 0.573 of this chain; the data below show no such threshold.)

**Test 1: complete lists, 5e3 < k <= 1e4** (`sector_correction.py 6`, d/R = 6). In the differences below the leading term cancels; they are given in units of the predicted value, so 1 means exact agreement. c = l0/(4 pi) = 0.3183.

<!-- S5-CORR -->
| C | N_E/2 - N_A2 (pred. c) | N_T2 - N_T1 (2c) | N_E/2 - N_T1/3 (c/3) | N_T2/3 - N_E/2 (c/3) | N_A1 - N_A2 (2c) | trace C3 | trace C2 | trace S4 |
|---|---|---|---|---|---|---|---|---|
| 0.45 | 0.422 | -0.242 | -1.337 | 0.853 | -0.057 | -0.305 | -1.002 | +0.117 |
| 0.5 | 1.110 | 0.705 | 0.121 | 1.289 | 0.705 | -0.258 | -0.630 | -0.000 |
| 0.54 | 0.985 | 0.991 | 0.898 | 1.083 | 0.877 | -0.069 | -0.128 | -0.073 |
| 0.56 | 0.991 | 0.999 | 0.968 | 1.031 | 0.962 | -0.019 | -0.039 | -0.024 |
| 0.58 | 0.996 | 1.000 | 0.994 | 1.006 | 0.986 | -0.007 | -0.010 | -0.009 |
| 0.6 | 0.989 | 1.000 | 1.002 | 0.998 | 0.997 | +0.005 | +0.007 | -0.002 |
| 0.62 | 0.971 | 0.999 | 1.013 | 0.985 | 1.012 | +0.026 | +0.035 | +0.008 |
| 0.65 | 0.950 | 1.042 | 1.072 | 1.013 | 1.036 | +0.055 | +0.074 | -0.004 |
| 0.68 | 0.915 | 1.058 | 1.101 | 1.014 | 1.057 | +0.090 | +0.118 | -0.001 |
| 0.7 | 0.926 | 1.047 | 1.210 | 0.885 | 1.104 | +0.114 | +0.217 | +0.036 |
<!-- /S5-CORR -->

The last three columns are the traces over the classes that fix no word, N_A1+N_A2-N_E, N_A1+N_A2+2N_E-N_T1-N_T2 and N_A1-N_A2-N_T2+N_T1, per unit of k (not divided by anything; prediction 0). For comparison, the leading term is 9.0-9.2 per unit of k and per dimension of the sector for C >= 0.54.
In this range the predicted numbers are found within 4 % for C from 0.56 to 0.62 (within 12 % at 0.54). This is a favourable case, because almost no zeros lie between Im k = -0.62 and -0.56 there.

**Test 2: the whole range 300 < K < 1.2e6** (`mirror_trace.py 6`). The mirror trace N_A1 - N_A2 - N_T1 + N_T2 isolates the term. The table gives it per unit of k in units of the prediction l0/pi, as a mean over the grid points of the fits with its standard error; then the constant that each sector alone shows against N_E/2 (prediction 1), and the traces of the other classes in units of l0/pi (prediction 0), for all K > 300.

<!-- S5-MIRROR -->
| C | mirror trace, K = 300 - 3.2e3 | 3.2e3 - 1.05e4 | 1.05e4 - 1.1e5 | 1.1e5 - 1.2e6 | 300 - 1.2e6 | A1 alone | A2 alone | T1 alone | T2 alone | trace C3 | trace C2 | trace S4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.44 | 0.53(21) | 0.24(29) | 0.07(27) | -0.01(55) | 0.20(19) | 1.55(21) | -0.86(19) | 1.00(36) | -0.90(40) | 0.60(6) | 1.08(14) | 0.15(10) |
| 0.46 | 0.67(19) | 0.57(23) | 0.83(32) | 1.63(36) | 0.98(16) | 0.69(24) | 0.92(21) | 0.44(31) | 1.88(37) | -0.06(8) | -0.42(16) | -0.18(8) |
| 0.48 | 0.74(16) | 0.80(21) | 0.86(28) | 0.68(45) | 0.77(16) | 0.36(23) | 1.05(15) | -0.16(32) | 1.80(33) | -0.17(6) | -0.66(13) | -0.06(8) |
| 0.5 | 0.88(11) | 0.85(15) | 0.81(15) | 0.43(33) | 0.72(11) | 0.33(16) | 1.18(17) | 0.10(33) | 1.29(31) | -0.21(6) | -0.51(13) | 0.03(5) |
| 0.52 | 1.04(7) | 0.96(8) | 0.85(15) | 0.55(23) | 0.83(8) | 0.41(14) | 1.36(11) | 0.72(26) | 0.84(23) | -0.24(4) | -0.27(10) | 0.05(7) |
| 0.54 | 1.15(9) | 1.01(3) | 1.07(18) | 1.07(17) | 1.09(7) | 0.86(12) | 1.45(12) | 0.70(23) | 1.33(23) | -0.15(5) | -0.31(10) | 0.07(6) |
| 0.56 | 1.17(12) | 1.01(2) | 1.24(12) | 1.32(27) | 1.21(9) | 1.02(14) | 1.39(11) | 0.69(24) | 1.75(22) | -0.09(5) | -0.36(9) | -0.01(5) |
| 0.58 | 1.08(14) | 0.99(1) | 1.33(17) | 1.45(25) | 1.25(10) | 1.06(11) | 1.40(11) | 1.01(17) | 1.53(24) | -0.08(3) | -0.21(8) | -0.02(6) |
| 0.6 | 1.05(12) | 0.99(1) | 1.35(18) | 1.29(22) | 1.20(9) | 1.02(13) | 1.37(11) | 1.16(19) | 1.23(19) | -0.09(4) | -0.10(9) | 0.00(4) |
| 0.62 | 0.99(9) | 1.00(0) | 1.03(16) | 1.16(23) | 1.05(9) | 0.97(11) | 1.24(14) | 1.24(23) | 0.76(20) | -0.07(5) | 0.05(7) | 0.05(4) |
| 0.65 | 0.93(9) | 1.02(2) | 0.92(15) | 0.95(25) | 0.94(9) | 1.00(11) | 1.06(14) | 0.87(17) | 0.85(14) | -0.02(5) | -0.01(5) | 0.08(4) |
| 0.68 | 0.96(12) | 1.03(2) | 0.88(11) | 0.86(19) | 0.92(7) | 1.04(11) | 0.93(10) | 1.01(18) | 0.70(23) | 0.03(4) | 0.11(9) | 0.07(4) |
| 0.7 | 1.07(13) | 1.04(3) | 1.05(15) | 0.92(17) | 1.01(8) | 0.85(16) | 1.07(9) | 1.35(17) | 0.79(17) | -0.06(5) | 0.09(9) | -0.05(5) |
<!-- /S5-MIRROR -->

For C >= 0.54 the mirror trace agrees with the prediction within 25 %, on average over these strips within 10 %. It rises gradually from narrower strips and has no step at C = 0.573; the additional states are spread over the spectrum. A single sector can see a larger constant: A2 alone gives 1.4(1) times the prediction for C = 0.54-0.60 and 1.0(1) for 0.65-0.70.
For C >= 0.60 the other class traces vanish within about two standard errors. For narrower strips C3 and C2 deviate clearly, for example by -0.24(4) and -0.27(10) at C = 0.52; there the picture of one state per cell is too simple.

The same averages (300 < K < 1.2e6) at the other two distances (`mirror_trace.py 8`, `mirror_trace.py 10`):

<!-- S5-MIRROR2 -->
| d/R | C | mirror trace | A1 alone | A2 alone | T1 alone | T2 alone | trace C3 | trace C2 | trace S4 |
|---|---|---|---|---|---|---|---|---|---|
| 8 | 0.34 | 0.37(15) | 1.84(19) | -1.09(20) | 2.32(34) | -1.58(37) | 0.73(7) | 1.71(17) | 0.00(7) |
| 8 | 0.36 | 0.66(16) | 1.00(22) | 0.27(16) | 0.46(38) | 0.91(39) | 0.18(6) | 0.07(14) | -0.02(7) |
| 8 | 0.38 | 0.81(14) | 0.56(14) | 1.04(16) | 0.29(34) | 1.34(26) | -0.12(4) | -0.38(11) | -0.01(5) |
| 8 | 0.4 | 0.96(11) | 0.57(13) | 1.19(14) | 0.72(28) | 1.36(26) | -0.15(4) | -0.32(10) | -0.08(7) |
| 8 | 0.42 | 0.98(9) | 0.74(11) | 1.38(11) | 0.70(21) | 1.11(21) | -0.16(4) | -0.27(8) | 0.08(5) |
| 8 | 0.44 | 1.11(8) | 1.02(11) | 1.34(10) | 1.03(18) | 1.07(19) | -0.08(4) | -0.09(7) | 0.07(5) |
| 8 | 0.46 | 1.28(10) | 1.03(13) | 1.46(12) | 1.26(18) | 1.35(15) | -0.11(3) | -0.13(7) | -0.03(5) |
| 8 | 0.48 | 1.23(14) | 1.07(13) | 1.16(14) | 1.11(19) | 1.58(27) | -0.02(4) | -0.14(6) | -0.11(6) |
| 8 | 0.5 | 0.97(12) | 0.99(9) | 1.02(13) | 0.79(20) | 1.08(20) | -0.01(3) | -0.08(7) | 0.04(4) |
| 8 | 0.52 | 0.90(10) | 0.91(12) | 1.02(16) | 1.00(16) | 0.66(21) | -0.03(6) | 0.06(8) | 0.07(6) |
| 8 | 0.54 | 1.03(9) | 0.92(11) | 1.14(15) | 1.19(24) | 0.85(19) | -0.06(5) | 0.03(9) | 0.00(5) |
| 8 | 0.56 | 1.01(10) | 0.94(12) | 1.08(9) | 1.26(23) | 0.77(17) | -0.04(4) | 0.09(8) | 0.00(5) |
| 10 | 0.29 | 0.38(12) | 1.47(15) | -0.70(16) | 1.69(34) | -0.95(37) | 0.54(6) | 1.20(15) | 0.01(6) |
| 10 | 0.31 | 0.90(13) | 0.84(18) | 0.99(14) | 0.48(31) | 1.29(29) | -0.04(5) | -0.24(13) | 0.01(7) |
| 10 | 0.33 | 1.04(9) | 0.73(11) | 1.31(12) | 0.58(21) | 1.56(21) | -0.14(4) | -0.39(8) | -0.02(5) |
| 10 | 0.345 | 1.02(8) | 0.69(11) | 1.30(12) | 0.73(22) | 1.35(18) | -0.15(4) | -0.31(7) | -0.02(5) |
| 10 | 0.36 | 0.93(7) | 0.67(10) | 1.18(9) | 0.76(16) | 1.12(17) | -0.13(3) | -0.22(7) | -0.01(4) |
| 10 | 0.38 | 0.97(6) | 0.84(8) | 1.13(8) | 1.00(16) | 0.90(14) | -0.07(3) | -0.05(6) | 0.02(3) |
| 10 | 0.405 | 1.08(5) | 0.98(8) | 1.14(8) | 1.07(16) | 1.13(14) | -0.04(3) | -0.05(6) | -0.02(2) |
| 10 | 0.42 | 1.10(8) | 1.04(8) | 1.10(9) | 1.07(17) | 1.19(15) | -0.01(2) | -0.04(6) | -0.03(3) |
| 10 | 0.44 | 0.96(7) | 1.01(8) | 1.08(9) | 0.86(9) | 0.88(13) | -0.02(2) | -0.02(5) | 0.09(3) |
| 10 | 0.455 | 0.97(6) | 1.00(10) | 1.08(9) | 0.92(13) | 0.88(13) | -0.02(3) | -0.01(6) | 0.07(3) |
| 10 | 0.47 | 0.94(7) | 0.94(9) | 0.94(8) | 1.01(14) | 0.87(13) | 0.00(3) | 0.04(5) | 0.00(4) |
<!-- /S5-MIRROR2 -->

The result is the same: for C >= 0.40 at d/R = 8 and C >= 0.33 at d/R = 10 the mirror trace has the predicted size (0.90-1.28 and 0.93-1.10, standard errors 0.05-0.14), again without a step at the depth ln(L0)/l0 of the two-sphere orbit (0.439 and 0.361). In the narrowest strips, close to gamma_0/2 = 0.341 and 0.288, only about 40 % of it are found, the single sectors scatter widely and C3 and C2 do not vanish.

**Test 3: all three distances, without the sector A1** (`sector_constant.py`). Differences of two sectors in which the leading term cancels, averaged over the grid points with 300 < K < 1.2e6, in units of the predicted value, c = l0/(4 pi) = 0.318, 0.477, 0.637 for d/R = 6, 8, 10. The prediction is 1 in every column; the standard errors in brackets treat the grid points as independent.

<!-- S5-CONST -->
| d/R | C | (N_E/2-N_A2)/c | (N_T2-N_T1)/2c | (N_E/2-N_T1/3)/(c/3) | (N_T2/3-N_E/2)/(c/3) |
|---|---|---|---|---|---|
| 6 | 0.6 | 1.37(11) | 1.20(11) | 1.16(19) | 1.23(19) |
| 6 | 0.65 | 1.06(14) | 0.86(12) | 0.87(17) | 0.85(14) |
| 6 | 0.7 | 1.07(9) | 1.07(10) | 1.35(17) | 0.79(17) |
| 8 | 0.48 | 1.16(14) | 1.34(18) | 1.11(19) | 1.58(27) |
| 8 | 0.52 | 1.02(16) | 0.83(13) | 1.00(16) | 0.66(21) |
| 8 | 0.56 | 1.08(9) | 1.01(14) | 1.26(23) | 0.77(17) |
| 10 | 0.405 | 1.14(8) | 1.10(6) | 1.07(16) | 1.13(14) |
| 10 | 0.44 | 1.08(9) | 0.87(8) | 0.86(9) | 0.88(13) |
| 10 | 0.47 | 0.94(8) | 0.94(9) | 1.01(14) | 0.87(13) |
<!-- /S5-CONST -->

The constant is confirmed at all three distances, on average within 20 %. On a short range the scatter is larger: from the complete lists with 5e3 < k <= 1e4 the same four numbers are 1.90, 1.47, 1.44, 1.49 at d/R = 8, C = 0.48 and 1.01, 0.60, 0.76, 0.44 at d/R = 10, C = 0.47 (`sector_correction.py 8`, `sector_correction.py 10`).

**Test 4: absolute numbers, without a fit** (`absolute_count.py`; the idea and the first calculation are from review 7). The argument also gives the leading term. The 4*3^m admissible words with m + 1 letters contribute one flight each, so the number of zeros per unit of k should be

    rho_α = dim α * 3^m <l>/(12 pi) + chi_α(sigma_d) l0/(4 pi),        m = 1, 2, 3, ...,

with the mean flight length <l> in which all symbol sequences have equal weight. The closed sequences of 11 letters of the fundamental domain (three letters) give <l> = 4.1966669, 6.1915949 and 8.1887540 for d/R = 6, 8, 10; those of 7 to 10 letters give the same digits. An integer m can be expected only if the strip holds complete bands of zeros (section 6.8), that is at values of K where no band crosses its lower edge. The test therefore uses every stretch of the lists without a zero in the lowest 0.06 of the strip. A stretch is a run of windows, or an interval of a complete list that is longer than 15 %. The number m is the integer nearest to the measured density.

<!-- S5-ABS -->
| d/R | sector | stretches | m | zeros listed | zeros calculated | largest difference in one stretch | constant from complete lists | constant from windows | predicted constant |
|---|---|---|---|---|---|---|---|---|---|
| 6 | A2 | 25 | 2-7 | 84418 | 84420.9 | 2.5 | -0.3185(2) | -0.3203(59) | -0.3183 |
| 6 | E | 25 | 3-7 | 145295 | 145292.1 | 3.3 | -0.0003(3) | +0.0109(126) | +0.0000 |
| 6 | T1 | 21 | 2-7 | 191106 | 191098.9 | 2.8 | -0.3185(2) | -0.2893(189) | -0.3183 |
| 6 | T2 | 20 | 3-7 | 191044 | 191046.0 | 3.6 | +0.3181(1) | +0.3153(223) | +0.3183 |
| 6 | A1 | 20 | 3-6 | 79022 | 79019.5 | 2.3 | +0.3177(4) | +0.3256(60) | +0.3183 |
| 8 | A2 | 30 | 2-6 | 40804 | 40801.2 | 3.0 | -0.4782(6) | -0.4744(47) | -0.4775 |
| 8 | E | 32 | 2-6 | 97358 | 97358.4 | 2.7 | -0.0005(5) | +0.0019(104) | +0.0000 |
| 8 | T1 | 31 | 2-6 | 54024 | 54031.0 | 2.2 | -0.4782(9) | -0.4910(139) | -0.4775 |
| 8 | T2 | 31 | 2-6 | 55284 | 55294.6 | 4.0 | +0.4769(4) | +0.4542(187) | +0.4775 |
| 8 | A1 | 19 | 3-5 | 28646 | 28646.3 | 1.9 | +0.4768(6) | +0.4778(30) | +0.4775 |
| 10 | A2 | 32 | 2-6 | 51684 | 51686.4 | 2.0 | -0.6365(3) | -0.6388(46) | -0.6366 |
| 10 | E | 34 | 2-6 | 72365 | 72368.3 | 2.2 | +0.0003(3) | -0.0057(82) | +0.0000 |
| 10 | T1 | 32 | 2-6 | 80727 | 80726.6 | 3.6 | -0.6370(3) | -0.6333(150) | -0.6366 |
| 10 | T2 | 32 | 2-6 | 85307 | 85312.1 | 1.9 | +0.6366(0) | +0.6250(112) | +0.6366 |
| 10 | A1 | 24 | 2-5 | 38995 | 38992.0 | 1.6 | +0.6365(4) | +0.6397(38) | +0.6366 |
| all | A2, E, T1, T2 (sum without A1) | 345 | | 1149416 | 1149436.4 | | | | |
| 6, C = 0.95 | A2 | 26 | 3-7 | 75261 | 75257.6 | 4.4 | -0.3184(2) | -0.3154(62) | -0.3183 |
| 6, C = 0.95 | E | 21 | 3-6 | 94196 | 94203.1 | 2.9 | -0.0011(8) | -0.0065(68) | +0.0000 |
<!-- /S5-ABS -->

(Constant: listed number minus leading term, divided by the length of the stretches; in brackets its standard error in the last digits.) Nothing is fitted here except the integer. In every stretch the density belongs to an integer m within 0.02, and the listed number differs from the calculated one by at most 4.0 (4.4 in the wide strip of A2). This has three consequences.

* (i) The sector constant has the predicted value. The complete lists with the strips of the rule (K <= 1e4) confirm it within 0.2 % of l_0/(4 pi) in every sector and at every distance; the wide list of E deviates by 0.35 %. The windows above K = 1e4, where the leading term is much larger, confirm it within 1.5 standard errors, which are 1 to 7 %. The scatter of 10 to 30 % in tests 1 to 3 comes from those K where a band crosses the edge of the strip.
* (ii) If the formula is exact, the lists are complete on these stretches, up to about 50 zeros in 1.1 million: the sum of all differences is -20 with a standard error of 21.
* (iii) The number of zeros on a stretch does not fluctuate like the number of independent events. Its deviation is about one zero, not the square root of the number.

Between the stretches, where a band crosses the edge (more than half of the grid points), the formula does not apply. An empty layer makes it likely that the strip holds complete bands, it does not guarantee it. For layers between 0.02 and 0.15 no stretch differs by more than 5, with one exception: with a layer of 0.045 or less, a stretch of A2 at d/R = 10 (K = 5.9e4, 986 zeros) contains 70 zeros more than calculated. There the head of the next band is already inside the strip and the layer below it is still empty (`absolute_count.py d --layers ..`; found by review 8). The lists of the additional decade for A2 (section 6.6) are not contained in the table: there 6 of 24 runs at d/R = 8 and 2 of 24 at 10 have no crossing band, with 6453 and 2206 zeros listed and 6456.8 and 2208.0 calculated.

**Test 5: integers in the spectrum of L_k** (`operator_levels.py`). The argument counts states by words, and this can be seen in the operator itself, before any zero is computed. If words with m + 1 letters are just resolved at k, the sector α should have

    n_α = [dim α * 4*3^m + 12 chi_α(sigma_d)]/24

states. For m = 3, 4, 5 all eigenvalues mu of L_k were computed at seven values of k spread over 0.72 of a period, at every distance and in every sector, on the line Im k = -C/2 with the widest strip of the rule. Between the steps the ordered moduli |mu| have one wide gap; next to a step there are two gaps of similar width. (Moduli below 0.03 were left out.) The table gives the number of eigenvalues above the widest gap, at that one of the seven k where it is widest, for d/R = 6, 8, 10. For larger m, where a full diagonalization takes too long, it gives the same number at one value of k, from the eigenvalues with |mu| > 0.07.

<!-- S5-LEVELS -->
| sector | predicted number | m = 3 | m = 4 | m = 5 | m = 6 | m = 7 |
|---|---|---|---|---|---|---|
| A2 | (3^m - 3)/6 | 4: found 4, 4, 4 | 13: found 13, 13, 13 | 40: found 40, 40, 40 | 121: found 121, 121, 121 | 364: found 364 (d/R = 6) |
| E | 3^m/3 | 9: found 9, 9, 9 | 27: found 27, 27, 27 | 81: found 81, 81, 81 | 243: found 243, 243, 243 | 729: found 729 (d/R = 6) |
| T1 | (3^m - 1)/2 | 13: found 13, 13, 13 | 40: found 40, 40, 40 | 121: found 121, 121, 121 | 364: found 364, 364, 364 | 1093: found 1093 (d/R = 6) |
| T2 | (3^m + 1)/2 | 14: found 14, 14, 14 | 41: found 41, 41, 41 | 122: found 122, 122, 122 | 365: found 365, 365, 365 | 1094: found 1094 (d/R = 6) |
| A1 | (3^m + 3)/6 | 5: found 5, 5, 5 | 14: found 14, 14, 14 | 41: found 41, 41, 41 | 122: found 122, 122, 122 | 365: found 365 (d/R = 6) |
<!-- /S5-LEVELS -->

Every number is the predicted integer. For m = 3, 4, 5 the smallest modulus above the gap is 3.8 to 11.6 times the largest one below it, for m = 6 and 7 at least 2.0 times. In all 315 cases (sector, distance, k) for m = 3, 4, 5 the widest gap comes after one of the predicted integers. Review 8 found the same without exception in 976 further cases with an operator of its own, on the lines Im k = -C/2 and -C. (On the real axis, where all moduli are smaller, the statement fails in 104 of them if the limit 0.03 is kept.) When k passes a step, the number jumps from one integer to the next one of the same sector, for example from 13 to 40 in A2.
So the resolved part of L_k has exactly the size of the permutation representation of T_d on the words, sector by sector. An eigenvalue mu(k) turns once around the origin when k grows by 2 pi/l, where l is a mean flight length; it therefore gives l/(2 pi) zeros of 1 - mu(k) per unit of k. The sum over all of them is the formula of test 4. This step can be tested directly, without any zero (suggested by review 8). The phase velocities d arg(mu)/dk of the n_α largest eigenvalues must add up to

    2 pi rho_α = dim α 3^m <l>/6 + chi_α(sigma_d) l0/2 .

On the lower edge of the strip and in the middle of a level (mean of five k, `operator_levels.py d --phase 2,3,4`) the operator gives

<!-- S5-PHASE -->
| d/R | m | A2 | E | T1 | T2 | largest relative difference |
|---|---|---|---|---|---|---|
| 6 | 2 | 4.279 (4.295) | 12.584 (12.590) | 16.862 (16.885) | 20.886 (20.885) | 3.7e-3 |
| 6 | 3 | 16.883 (16.885) | 37.767 (37.770) | 54.650 (54.655) | 58.654 (58.655) | 1.4e-4 |
| 6 | 4 | 54.655 (54.655) | 113.310 (113.310) | 167.964 (167.965) | 171.964 (171.965) | 8.4e-6 |
| 8 | 2 | 6.277 (6.287) | 18.570 (18.575) | 24.848 (24.862) | 30.861 (30.862) | 1.6e-3 |
| 8 | 3 | 24.861 (24.862) | 55.724 (55.724) | 80.584 (80.587) | 86.585 (86.587) | 6.3e-5 |
| 8 | 4 | 80.586 (80.587) | 167.173 (167.173) | 247.759 (247.760) | 253.759 (253.760) | 1.7e-6 |
| 10 | 2 | 8.278 (8.283) | 24.561 (24.566) | 32.838 (32.849) | 40.846 (40.849) | 6.7e-4 |
| 10 | 3 | 32.849 (32.849) | 73.698 (73.699) | 106.547 (106.548) | 114.547 (114.548) | 1.3e-5 |
| 10 | 4 | 106.548 (106.548) | 221.096 (221.096) | 327.644 (327.645) | 335.644 (335.645) | 1.5e-6 |
<!-- /S5-PHASE -->

The relative difference is at most 4e-3 for m = 2, 1.4e-4 for m = 3 and 8.4e-6 for m = 4. At m = 4 the constant chi l0/2 alone comes out within 0.05 % in every sector. The missing or additional half state per level, -1/2 in A2 and T1 and +1/2 in A1 and T2, is the origin of the constant.

*Consequence.* Relative to the leading term the correction is 3.5 % (A2) and 1.2 % (T1, T2) at k = 7e3 and d/R = 6, and it decreases like K^(-d_H). Where the strip holds complete bands its coefficient is known within 1 %; averaged over all K, a single sector in a single strip shows deviations of 10 to 30 %. Section 6 therefore gives the exponents twice, with the predicted constant and with a free constant, and the quoted errors are the total errors of the fits with the free constant.

## 6. Exponents

### 6.1 Data and model
All counts in this section are counts of semiclassical (Gutzwiller-Voros) resonances. The lists are complete for 0 < k <= 1e4. Above that they consist of windows around 49 values of K from 1.15e4 to 1.15e6 (24 per decade) with about 800 to 3000 zeros each; there the density of resonances is measured, not N_α(K) itself. From them the density rho_α(K;C) = dN_α/dK on a grid of 24 points per decade, fitted (ln rho, least squares, equal weights) by

    rho_α = c K^s [1 + sum_{j<=J} (A_j cos(2 pi j ln K/P) + B_j sin(2 pi j ln K/P))] + chi_α(sigma_d) l0/(4 pi),    P = ln 3/D_H .

D_H is the number used for d_H, that is s_1 of section 2.3 (0.47256, 0.41397, 0.37876). N_α then grows like K^(1+s). The modulation is expected because all contraction rates of the repeller are nearly equal: k -> 10.2 k together with one more bounce reproduces the same picture (10.2 = 3^(1/D_H)). The spread is small: after seven reflections the logarithms of the contraction of all words have a standard deviation of at most 0.16, against a period of 2.3 in ln K (`mean_contraction.py`). (The posing paper asks in its outlook for the origin of the modulations of N(k); this is an answer in terms of the classical repeller.) The period P is the only place where the predicted dimension enters the fits. It does not decide the result: with P as a free parameter the exponents change by at most 0.002 and P comes out within 1.5 % of ln 3/D_H (row "free period" of `robustness.py`, table in 6.2 for d/R = 6), and `selfsim.py` uses no D_H at all. On the longer ranges of section 6.6, fits in which the period and the constant are both free stay within 0.0028 of 1 + d_H (`tied_period.py --free`).

*When the rule was fixed.* It was written down on 2026-12-31 at 08:11 (log.md). At d/R = 6 it is not blind: preliminary fits of the older lists, which contain more than 98 % of the same zeros, had been seen before (A1 and A2 to K = 1.15e6, T1 and T2 to 1.15e5, and the new E list to 1e4), and they
already gave values near 1.47. It was not changed after the new lists were evaluated. For d/R = 8 and 10 no exponent had been computed before the rule was fixed; there it is applied blind.

*The rule:* 18 fits, C in {0.60, 0.65, 0.70}, K_min in {300, 1000, 3000}, J in {2, 3}, with the constant fixed at b_α = chi_α(sigma_d) l0/(4 pi). Central value = median of the 18 exponents; statistical error = median bootstrap error; systematic error = standard deviation of the 18 values; total error = quadrature sum. The bootstrap resamples the residuals in circular blocks of half a period (200 samples, residuals rescaled by the square root of (number of points)/(degrees of freedom)), so it allows for correlated residuals.

*The quoted errors.* The errors of the rule ignore the uncertainty of b_α. The same 18 fits are therefore repeated with b_α as a free parameter. **The quoted result is the central value of the rule with the total error (statistical and systematic) of the fits with a free constant, rounded up to three decimals.** (This definition was adopted after reviews 4 and 5, when all fits were known. Before, only the statistical part was quoted; the change makes the errors larger.)

### 6.2 Results
**A first look with two counts only** (`one_period.py 6`). The modulation cancels when two counts are compared that lie one period (a factor f = 3^(1/D_H) = 10.22) apart. With the complete lists, K1 = 978 and K2 = 1e4, the exponent ln[N(K2)/N(K1)]/ln f at d/R = 6 is

<!-- T6-ONEP -->
| sector | raw counts, C = 0.6 / 0.65 / 0.7 | sector correction removed, C = 0.6 / 0.65 / 0.7 |
|---|---|---|
| A2 | 1.519 / 1.512 / 1.516 | 1.478 / 1.473 / 1.478 |
| E | 1.471 / 1.474 / 1.473 | the same |
| T1 | 1.485 / 1.484 / 1.488 | 1.473 / 1.472 / 1.476 |
| T2 | 1.461 / 1.462 / 1.460 | 1.473 / 1.473 / 1.471 |
<!-- /T6-ONEP -->

(for example A2, C = 0.70: N = 2289 and 77600). The raw values show the pattern that made the question open: A2 is too high, T1 less so, T2 is too low. After the subtraction all sectors give 1.471-1.478, near 1 + d_H = 1.473. For other choices of K2 the values scatter more, because the modulation has not exactly the same form in every period:

<!-- T6-ONEPMEAN -->
| sector | sector correction removed: mean over all K2 between 978 and 1e4 (range), C = 0.6 / 0.65 / 0.7 |
|---|---|
| A2 | 1.484 (1.452-1.507) / 1.470 (1.451-1.491) / 1.475 (1.468-1.487) |
| E | 1.467 (1.460-1.471) / 1.476 (1.462-1.487) / 1.479 (1.472-1.491) |
| T1 | 1.475 (1.466-1.485) / 1.473 (1.467-1.488) / 1.480 (1.474-1.500) |
| T2 | 1.472 (1.464-1.479) / 1.470 (1.456-1.486) / 1.474 (1.454-1.486) |
<!-- /T6-ONEPMEAN -->

The fits below use the whole range and give error bars.

**d/R = 6.** Prediction 1 + d_H = 1.4726 (s_1; the lower bound s_2 for d_H would give 1.4698); value printed in the posing paper 1.2354.

<!-- T6-MAIN -->
| sector | exponent 1+s | stat | syst | total | range of the 18 fits | deviation from 1.4726 | period averages, C = 0.6 / 0.65 / 0.7 | zeros used (C = 0.7), K range |
|---|---|---|---|---|---|---|---|---|
| A2 | **1.4736** | 0.0015 | 0.0021 | **0.0026** | 1.4704-1.4772 | +0.4 sigma | 1.4708 / 1.4704 / 1.4775 | 177964, 332-1.15e6 |
| E | **1.4729** | 0.0014 | 0.0014 | **0.0020** | 1.4710-1.4758 | +0.2 sigma | 1.4706 / 1.4717 / 1.4747 | 264309, 332-1.15e6 |
| T1 | **1.4732** | 0.0013 | 0.0018 | **0.0023** | 1.4701-1.4764 | +0.3 sigma | 1.4697 / 1.4719 / 1.4763 | 342094, 332-1.15e6 |
| T2 | **1.4735** | 0.0014 | 0.0013 | **0.0019** | 1.4707-1.4756 | +0.5 sigma | 1.4703 / 1.4731 / 1.4750 | 349016, 332-1.15e6 |
| A1 (control) | **1.4731** | 0.0015 | 0.0013 | **0.0020** | 1.4697-1.4748 | +0.3 sigma | 1.4717 / 1.4698 / 1.4738 | 186059, 332-1.15e6 |
<!-- /T6-MAIN -->

(`final_exponents.py 6`. In the column of the deviation, sigma is the total error, here and in 6.5.) A1, the trivial sector, is not part of the question; it is listed as a control of the method. "Period averages" come from averages of ln(rho - b) over whole periods, without a fit of the modulation; the two averages compared are two periods apart (at d/R = 10, where the range of K contains fewer periods, one period).

*Dependence on the additive constant* (`final_exponents.py 6 --freeb`, `--nocorr`):

<!-- T6-FREE -->
| sector | constant fixed (the rule) | constant free: exponent (stat, syst, total) | range of the 18 fits | fitted constant, median (range) | predicted constant | no constant | **result** |
|---|---|---|---|---|---|---|---|
| A2 | 1.4736 +- 0.0026 | 1.4753 (0.0038, 0.0029, 0.0047) | 1.4702-1.4801 | -0.28 (-0.51 to -0.09) | -0.318 | 1.4830 | **1.474 +- 0.005** |
| E | 1.4729 +- 0.0020 | 1.4730 (0.0033, 0.0030, 0.0044) | 1.4706-1.4802 | +0.07 (-0.41 to +0.39) | +0.000 | 1.4729 | **1.473 +- 0.005** |
| T1 | 1.4732 +- 0.0023 | 1.4731 (0.0037, 0.0023, 0.0043) | 1.4705-1.4791 | -0.28 (-0.93 to +0.20) | -0.318 | 1.4766 | **1.473 +- 0.005** |
| T2 | 1.4735 +- 0.0019 | 1.4717 (0.0035, 0.0037, 0.0051) | 1.4689-1.4807 | +0.21 (-0.29 to +0.95) | +0.318 | 1.4702 | **1.474 +- 0.006** |
| A1 (control) | 1.4731 +- 0.0020 | 1.4751 (0.0039, 0.0045, 0.0060) | 1.4683-1.4841 | +0.41 (+0.09 to +0.70) | +0.318 | 1.4616 | **1.473 +- 0.007** |
<!-- /T6-FREE -->

The fits with a free constant use nothing from section 5. They give the same exponents within the errors, and the fitted constants have the predicted signs and roughly the predicted sizes. The constant matters most for A2: without any constant the exponent would be 1.483. E needs no constant.
The values 1.2354 (posing paper), 1.45 and 1.50 are 3.9 or more quoted errors away in every sector. The distance to 1.46 is 2.3 to 2.8 quoted errors and to 1.48 only 1.0 to 1.4; for A2 the wider strips in (b) below separate both values better. Section 6.7 gives a more cautious criterion.

*Without any assumption on the sector constant* (`sector_sums.py`). In the sums T1 + T2 and A2 + T2 the characters on the mirror cancel, so that the sector constants drop out whatever their size. The 18 fits of the rule, without a constant, give (total error; range of the 18 fits in brackets)

<!-- T6-SUMS -->
| d/R | range of K | T1 + T2 | A2 + T2 | 1 + d_H |
|---|---|---|---|---|
| 6 | 332-1.15e6 | 1.4731 +- 0.0020 (1.4704-1.4757) | 1.4732 +- 0.0019 (1.4709-1.4756) | 1.4726 |
| 6 | 332-4.85e6 | 1.4734 +- 0.0020 (1.4699-1.4752) | 1.4733 +- 0.0018 (1.4703-1.4750) | 1.4726 |
| 8 | 332-1.15e6 | 1.4121 +- 0.0041 (1.4049-1.4179) | 1.4125 +- 0.0042 (1.4050-1.4180) | 1.4140 |
| 8 | 332-1.15e7 | 1.4137 +- 0.0023 (1.4108-1.4173) | 1.4141 +- 0.0024 (1.4108-1.4173) | 1.4140 |
| 10 | 332-1.15e6 | 1.3785 +- 0.0024 (1.3764-1.3802) | 1.3785 +- 0.0024 (1.3761-1.3804) | 1.3788 |
| 10 | 332-1.15e7 | 1.3777 +- 0.0017 (1.3760-1.3792) | 1.3774 +- 0.0017 (1.3758-1.3792) | 1.3788 |
<!-- /T6-SUMS -->

These errors assume that there is no constant common to all sectors.

![Resonance density divided by K^0.4726 in the four sectors, d/R = 6](figures/fig1_density_d6.png)

*Figure 2.* Density of resonances (C = 0.70) per dimension of the sector, sector correction removed, divided by the predicted power of K. Nearly the same waveform repeats in every sector over five decades of K (T1 and T2: to 4.85e6), with a period of a factor 10.2 and without drift. (Its shape changes slowly, by a few per cent per period at some phases; section 6.6.) An exponent of 1.2354 would give the dashed curve.

![Fitted exponents of the four sectors at d/R = 6, 8 and 10](figures/fig2_exponents.png)

*Figure 3.* Fitted exponents, one panel for each distance (K <= 1.15e7, section 6.6; T1 and T2 at d/R = 6: K <= 4.85e6; A2 at 8 and 10: K <= 1.15e8), and the same 18 fits without the sector correction (`final_exponents.py d 1.2e7 --ext --nocorr`; at d/R = 6: A2 1.4798(29), E 1.4733(16), T1 1.4756(21), T2 1.4706(23)). Without the correction A2 lies too high by 2.5 errors of the rule at d/R = 6. The thin bars are the quoted errors.

*Without a model of the modulation* (`selfsim.py`: the shift P of ln K that best maps the curve ln(rho - b) onto itself, and the vertical offset per unit of ln K; D_H is not used, the predicted constant b is subtracted):

<!-- T6-SELF -->
| sector | 1+s, C = 0.6 / 0.65 / 0.7 | period factor e^P (expected 10.22) | growth of the density per period, exponent of 3 |
|---|---|---|---|
| A2 | 1.4725(29) / 1.4708(24) / 1.4778(13) | 10.28 / 10.40 / 9.99 | 1.002 / 1.004 / 1.001 |
| E | 1.4702(12) / 1.4718(14) / 1.4746(8) | 10.40 / 10.34 / 10.11 | 1.002 / 1.004 / 0.999 |
| T1 | 1.4701(21) / 1.4721(19) / 1.4765(8) | 10.40 / 10.34 / 10.05 | 1.002 / 1.004 / 1.001 |
| T2 | 1.4699(18) / 1.4731(15) / 1.4746(10) | 10.47 / 10.28 / 10.11 | 1.004 / 1.004 / 0.999 |
<!-- /T6-SELF -->

*Variations that were not used for the central values* (`robustness.py`, J = 2, K_min = 300, C = 0.65 / 0.70, residual errors in units of 1e-4):

<!-- T6-ROB -->
| variation | A2 | E | T1 | T2 |
|---|---|---|---|---|
| reference (J=2) | 1.4725(17) / 1.4767(12) | 1.4732(18) / 1.4744(15) | 1.4734(18) / 1.4758(14) | 1.4740(18) / 1.4745(16) |
| J=1 | 1.4744(28) / 1.4772(18) | 1.4753(32) / 1.4750(19) | 1.4756(31) / 1.4764(20) | 1.4763(33) / 1.4751(20) |
| J=4 | 1.4722(12) / 1.4765(10) | 1.4728(7) / 1.4740(7) | 1.4731(9) / 1.4755(7) | 1.4737(7) / 1.4740(7) |
| no modulation (J=0) | 1.4700(84) / 1.4744(82) | 1.4710(90) / 1.4716(83) | 1.4712(89) / 1.4731(85) | 1.4719(91) / 1.4714(83) |
| free period [ln(P/P0)] | 1.4704(18) [0.011] / 1.4778(12) [-0.009] | 1.4722(19) [0.005] / 1.4751(15) [-0.005] | 1.4720(19) [0.007] / 1.4769(14) [-0.008] | 1.4735(19) [0.003] / 1.4751(17) [-0.005] |
| modulation ~ K^-delta [delta] | 1.4724(18) [0.004] / 1.4760(13) [0.009] | 1.4729(18) [0.006] / 1.4748(16) [-0.004] | 1.4730(18) [0.011] / 1.4752(15) [0.007] | 1.4736(18) [0.011] / 1.4752(18) [-0.010] |
| no sector correction | 1.4867(20) / 1.4902(15) | 1.4732(18) / 1.4744(15) | 1.4780(19) / 1.4802(14) | 1.4695(18) / 1.4703(16) |
| free sector term [b; predicted 0.318*chi] | 1.4720(44) [-0.330] / 1.4771(30) [-0.309] | 1.4724(44) [-0.034] / 1.4779(35) [0.172] | 1.4716(45) [-0.449] / 1.4768(33) [-0.247] | 1.4717(44) [0.157] / 1.4782(38) [0.600] |
| without the top factor 10 in K | 1.4718(27) / 1.4769(19) | 1.4717(29) / 1.4732(24) | 1.4724(29) / 1.4755(22) | 1.4732(29) / 1.4734(27) |
| K_min=1e4 | 1.4704(49) / 1.4764(36) | 1.4722(51) / 1.4763(44) | 1.4716(51) / 1.4761(42) | 1.4719(51) / 1.4757(45) |
| low C=0.5, full correction | 1.4735(37) | 1.4690(26) | 1.4694(29) | 1.4699(23) |
| low C=0.5, no correction | 1.4951(44) | 1.4690(26) | 1.4761(30) | 1.4634(23) |
<!-- /T6-ROB -->

*Binning and weights* (`binning.py`): with 12 or 48 bins per decade instead of 24, and with weights proportional to the counts instead of equal weights, the four central values change by at most 0.0005.

*Dependence on the strip width.* (a) The fits give slightly larger exponents at C = 0.70 than at 0.60. The exponent at C = 0.70 minus the exponent at C = 0.60, from the ratio of the two densities (`strip_ratio.py 6 0.6,0.7`), is

<!-- T6-STRIP -->
| sector | K > 300 | K > 3000 | K > 30000 | period averages of the log ratio, low to high K |
|---|---|---|---|---|
| A2 | +0.0029(21) | -0.0003(21) | -0.0012(34) | 0.209, 0.229, 0.233 |
| E | +0.0020(15) | +0.0020(20) | -0.0003(33) | 0.210, 0.218, 0.230 |
| T1 | +0.0036(14) | +0.0013(18) | -0.0004(34) | 0.202, 0.223, 0.229 |
| T2 | +0.0015(16) | +0.0017(20) | -0.0003(36) | 0.206, 0.219, 0.229 |
<!-- /T6-STRIP -->

Most of the difference comes from the lower part of the range. Above K = 3e4 it is not significant, but the last column shows that the ratio of the two densities still rises slightly in the last period. The dependence on the strip between 0.60 and 0.70 is contained in the systematic error (the 18 fits include the three strips and three lower ends of the range). Section 6.8 collects the results for all strips and distances.

(b) *Wider strips.* Lists with C = 0.95 (`data/wide`, computed after the results above; A2: 139474 zeros with k <= 1e4 and 151517 in the windows, E: 286559 and 155649; no failed window), fitted with the same rule for C = 0.80, 0.875, 0.95:

<!-- T6-WIDE -->
| sector | constant fixed (stat, syst, total) | range of the 18 fits | period averages, C = 0.8 / 0.875 / 0.95 | constant free (stat, syst, total); range of the 18 fits | fitted constant, median (range); predicted | no constant | zeros (C = 0.95), K range |
|---|---|---|---|---|---|---|---|
| A2 | **1.4707** (0.0009, 0.0020, 0.0022) | 1.4674-1.4740 | 1.4735 / 1.4726 / 1.4696 | 1.4701 (0.0022, 0.0014, 0.0026); 1.4675-1.4726 | -0.38 (-0.48 to +0.03); -0.318 | 1.4775 | 290289, 332-1.15e6 |
| E | **1.4694** (0.0010, 0.0011, 0.0015) | 1.4676-1.4712 | 1.4702 / 1.4701 / 1.4696 | 1.4690 (0.0024, 0.0021, 0.0032); 1.4667-1.4732 | -0.03 (-0.53 to +0.40); +0.000 | 1.4694 | 440575, 332-1.15e6 |
<!-- /T6-WIDE -->

Both exponents are lower than in the strips of the rule, by 0.003, and lie near the lower end 1.4698 of the interval for 1 + d_H. For E the distance to 1.4726 is 2.1 errors of the rule (1.1 total errors with a free constant). This is the largest deviation from the prediction found with the rule at d/R = 6. It is about as large as the quoted error 0.003 of section 0, which therefore holds for the strips 0.60 <= C <= 0.70 only.
For A2 the wide strip was later continued to K = 1.15e7 (24 grid points, 34099 zeros, no failed window; `final_exponents.py 6 1.2e7 --ext`). There the rule gives 1.4708 +- 0.0015, and 1.4705 +- 0.0014 with a free constant (median -0.39, predicted -0.32). How the difference between the strips changes with K is shown in section 6.8.
The production parameters are converged in the wide strip too: at k = 1.2e4 the reference with more memory and higher degree gives the same 27 (A2) and 56 (E) zeros, with shifts up to 3.1e-4 (`convergence.py 6 A2 12000 3,1,4 4,1,6 1.0 0.95`). Review 2 computed lists of its own with C = 0.90 (A2 to K = 1.15e6, E to 3.3e5) and found, with J = 2 and K > 315, for C = 0.75 / 0.80 / 0.85 / 0.90: A2 1.4747(12) / 1.4743(7) / 1.4730(8) / 1.4732(14), E 1.4712(9) / 1.4698(14) / 1.4706(9) / 1.4683(16) (residual errors). All these values lie within 0.005 of 1.4726. The period averages of A2 decrease slowly from 1.4775 at C = 0.70 to 1.4696 at 0.95, that is from 1.6 quoted errors above the prediction to 1.0 below it.

(c) *Narrow strips near gamma_0/2 = 0.425* give lower exponents in this range of K (`final_exponents.py 6 1.2e6 --C 0.44,0.46,0.48`; period averages for C = 0.44 / 0.46 / 0.48):

<!-- T6-LOW -->
| sector | period averages of 1+s, C = 0.44 / 0.46 / 0.48 |
|---|---|
| A2 | 1.3898 / 1.4435 / 1.4643 |
| E | 1.4223 / 1.4616 / 1.4684 |
| T1 | 1.4157 / 1.4560 / 1.4657 |
| T2 | 1.4198 / 1.4605 / 1.4701 |
<!-- /T6-LOW -->

In these strips the share of the resonances still changes with K: at C = 0.44 it falls from 29-33 % of the resonances with C = 0.70 (300 < K < 3000) to 21-23 % (3e4 < K < 3e5), while at C = 0.60 it stays at 81-83 % (`strip_share.py 6 0.44,0.46,0.48,0.50,0.60`; its last range, 3e5 < K < 1.2e6, is only 0.6 of a period and cannot be compared with the others: 23-25 % and 96 %). The exponent of a narrow strip has not converged in this range. The statement of this work is therefore about strips that are not close to gamma_0/2: 0.60 <= C <= 0.70 and, with the additional tests, 0.5 <= C <= 0.95 for A2 and E and 0.5 <= C <= 0.70 for T1 and T2.

### 6.3 Ratios between sectors
The modulation is common to all sectors and cancels in the ratio of the densities per dimension, (rho_α - b_α)/dim α with b_α = chi_α(sigma_d) l0/(4 pi) (`fit_ratio.py`). Each sector is compared with the mean of the other three; the table gives the difference of the exponents (residual error in units of 1e-4) and the mean ratio of the densities per dimension.

<!-- T6-RATIO -->
| C | K range | A2 | E | T1 | T2 | without the correction: A2, E, T1, T2 |
|---|---|---|---|---|---|---|
| 0.6 | 332-1.15e6 | +0.0011(14), 0.9935 | -0.0003(4), 1.0009 | -0.0006(5), 0.9995 | +0.0006(7), 1.0009 | +0.0163(15), -0.0011(5), +0.0063(6), -0.0082(7) |
| 0.6 | 3320-1.15e6 | +0.0011(12), 0.9950 | -0.0007(5), 1.0014 | +0.0003(6), 0.9982 | -0.0001(7), 1.0018 | +0.0080(12), -0.0011(5), +0.0035(6), -0.0042(6) |
| 0.6 | 3e4-1.15e6 | +0.0016(15), 0.9966 | +0.0003(7), 0.9997 | +0.0003(7), 0.9993 | -0.0008(8), 1.0015 | +0.0049(14), +0.0002(7), +0.0018(7), -0.0027(8) |
| 0.65 | 332-1.15e6 | -0.0013(9), 1.0030 | -0.0005(3), 1.0007 | -0.0003(6), 1.0018 | +0.0008(7), 0.9972 | +0.0129(11), -0.0012(3), +0.0062(7), -0.0076(8) |
| 0.65 | 3320-1.15e6 | -0.0006(9), 1.0008 | +0.0001(3), 0.9996 | -0.0000(8), 1.0010 | +0.0001(8), 0.9991 | +0.0059(9), -0.0002(3), +0.0031(8), -0.0039(8) |
| 0.65 | 3e4-1.15e6 | -0.0001(13), 0.9998 | -0.0004(4), 1.0001 | +0.0002(8), 1.0007 | +0.0000(9), 0.9992 | +0.0031(12), -0.0005(4), +0.0017(8), -0.0019(9) |
| 0.7 | 332-1.15e6 | +0.0015(9), 0.9980 | -0.0007(3), 1.0020 | +0.0011(7), 0.9975 | -0.0009(7), 1.0016 | +0.0149(13), -0.0013(3), +0.0072(9), -0.0087(10) |
| 0.7 | 3320-1.15e6 | -0.0002(7), 1.0010 | +0.0003(2), 1.0005 | -0.0000(4), 0.9994 | -0.0001(5), 1.0001 | +0.0061(8), -0.0000(2), +0.0029(5), -0.0039(5) |
| 0.7 | 3e4-1.15e6 | +0.0003(9), 1.0008 | +0.0004(4), 1.0008 | +0.0001(6), 0.9993 | -0.0004(7), 1.0001 | +0.0034(9), +0.0002(4), +0.0016(6), -0.0023(7) |
<!-- /T6-RATIO -->

With the parameter-free correction each exponent agrees with the mean of the others within 0.0016 for all strips and all three ranges of K and, for C = 0.70 and K > 3e3, within 0.0003(7). The densities are proportional to the dimensions of the sectors within 0.7 % for all three strips, and within 0.1 % for C = 0.70 and K > 3e3. Without the correction the differences have the signs of -chi_α(sigma_d), A2 being highest and T2 lowest, and they shrink as the range moves up, as expected for a term that falls off relative to the leading one.

### 6.4 Convergence of the spectra
Production parameters against more memory and higher polynomial degree at the upper (worst) end of each regime (`convergence.py`; all zeros with Im k > -C, C = 0.70, 0.56, 0.47 at d/R = 6, 8, 10, in windows of width 0.5 to 1.5):

<!-- S6-CONV -->
| d/R | sector | k | production (m,q,n) | reference | zeros | matched | median shift | largest shift |
|---|---|---|---|---|---|---|---|---|
| 6 | E | 1.2e4 | (3,1,4) | (4,1,6) | 37 / 37 | 37 | 2.5e-4 | 3.1e-4 |
| 6 | T1 | 1.2e4 | (3,1,4) | (4,1,5) | 56 / 56 | 56 | 2.4e-4 | 3.4e-4 |
| 6 | T1 | 1.2e5 | (4,1,4) | (5,1,4) | 57 / 57 | 57 | 2.3e-5 | 5.3e-5 |
| 6 | A2 | 1.15e6 | (5,1,4) | (6,1,5) | 52 / 52 | 52 | 3.8e-6 | 3.5e-5 |
| 6 | E | 1.15e6 | (5,1,4) | (5,1,6) | 105 / 105 | 105 | 4.2e-6 | 2.5e-5 |
| 6 | T2 | 1.15e6 | (5,1,4) | (6,1,4) | 161 / 161 | 161 | 3.4e-6 | 4.5e-5 |
| 6 | A2 | 4.85e6 | (5,1,4) | (6,1,4) | 121 / 121 | 121 | 1.3e-3 | 3.3e-3 |
| 6 | T2 | 4.85e6 | (5,1,4) | (6,1,4) | 365 / 366 | 365 | 1.3e-3 | 5.9e-3 |
| 6 | A2 | 1.15e7 | (6,1,4) | (7,1,4) | 157 / 157 | 157 | 3.2e-6 | 4.2e-5 |
| 6 | E | 1.15e7 | (6,1,4) | (7,1,4) | 311 / 311 | 311 | 3.9e-6 | 7.5e-5 |
| 8 | A2 | 1.15e5 | (3,1,4) | (4,1,5) | 61 / 61 | 61 | 2.9e-4 | 4.3e-4 |
| 8 | E | 1.15e5 | (3,1,4) | (4,1,5) | 80 / 80 | 80 | 2.8e-4 | 5.2e-4 |
| 8 | T1 | 1.15e5 | (3,1,4) | (4,1,4) | 61 / 61 | 61 | 2.6e-4 | 4.6e-4 |
| 8 | A2 | 1.15e6 | (4,1,4) | (5,1,5) | 61 / 61 | 61 | 4.6e-5 | 2.0e-4 |
| 8 | E | 1.15e6 | (4,1,4) | (5,1,4) | 119 / 119 | 119 | 4.7e-5 | 1.8e-4 |
| 8 | T2 | 1.15e6 | (4,1,4) | (5,1,4) | 178 / 178 | 178 | 4.6e-5 | 2.5e-4 |
| 8 | A2 | 1.15e7 | (5,1,4) | (6,1,4) | 149 / 149 | 149 | 1.1e-5 | 5.3e-5 |
| 8 | E | 1.15e7 | (5,1,4) | (6,1,4) | 296 / 295 | 295 | 1.2e-5 | 6.8e-5 |
| 8 | A2 | 1.15e8 | (6,1,4) | (7,1,4) | 269 / 269 | 269 | 1.4e-6 | 1.6e-5 |
| 10 | A2 | 1.15e5 | (3,1,4) | (4,1,5) | 48 / 48 | 48 | 3.9e-5 | 6.1e-5 |
| 10 | E | 1.15e5 | (3,1,4) | (4,1,5) | 67 / 67 | 67 | 3.8e-5 | 5.4e-5 |
| 10 | T2 | 1.15e5 | (3,1,4) | (4,1,4) | 50 / 50 | 50 | 3.9e-5 | 5.5e-5 |
| 10 | A2 | 1.15e6 | (4,1,4) | (5,1,5) | 31 / 31 | 31 | 1.2e-6 | 5.7e-6 |
| 10 | E | 1.15e6 | (4,1,4) | (5,1,4) | 63 / 63 | 63 | 1.1e-6 | 2.2e-6 |
| 10 | A2 | 1.15e7 | (5,1,4) | (6,1,4) | 80 / 80 | 80 | 3.4e-8 | 4.3e-8 |
| 10 | E | 1.15e7 | (5,1,4) | (6,1,4) | 156 / 156 | 156 | 3.4e-8 | 4.0e-8 |
| 10 | A2 | 1.15e8 | (6,1,4) | (7,1,4) | 239 / 239 | 239 | 5.7e-8 | 5.3e-7 |
<!-- /S6-CONV -->

For the wide strip C = 0.95 at d/R = 6 the audits are given in 6.2 (b).
At d/R = 8, k = 1.15e7 (E) one zero has no partner because it crosses the edge of the strip C = 0.56 (Im k = -0.559998 with (5,1,4), -0.560016 with (6,1,4)).

*Which cases are covered.* At K = 1.15e7 the table contains A2 and E. T1 and T2 were recounted there at d/R = 8 and 10 by review 7 (78 zeros in four windows, all found). At d/R = 10 and K = 1.15e7 the strip is empty below Im k = -0.34 (figure 6), so that this audit does not test deep zeros; the recounts of review 7 at K = 2.5e6 to 4e6, where deep zeros exist, do (largest distance 2.3e-6). At K = 1.15e8 the strip contains deep zeros at both distances (90 of 269 below Im k = -0.478 at d/R = 8, 86 of 239 below -0.346 at 10).

*Effect on the counts* (`strip_derivative.py`). For the complete lists (K <= 1e4) d ln N/dC lies between 0.6 and 1.2 at d/R = 6, between 1.7 and 5.2 at 8 and between 5.1 and 7.9 at 10; for the sum of all windows above between 2.0 and 3.5. In single windows it varies much more, because the zeros lie in bands that enter the strip once per period (section 6.8): from 0 to 11 at d/R = 6, 16 at 8 and 19 at 10, and in single bins of the complete lists up to 11, 25 and 26. Even if all zeros moved by the largest shift in the same direction, the density of a single window would change by at most 0.4 % at d/R = 6, 0.8 % at 8 and 0.15 % at 10, much less than the scatter of the windows about the fits (3 to 5 %). Only the range K = 1.2e6 to 4.85e6 of T1 and T2 at d/R = 6 has larger shifts (section 6.6).

### 6.5 d/R = 8 and 10: the rule applied blind
The rule of 6.1 was written down before any exponent at these distances had been computed, so the central values and the errors of the rule are blind. The definition of the quoted error is not: until 13:19 on the same day (log.md) only the statistical part of the fits with a free constant was quoted (at d/R = 8: 0.009, 0.007, 0.008, 0.007), which reviews 4 and 5 rightly called too small. Only the strips are adapted to the escape rate: C in {0.48, 0.52, 0.56} (d/R = 8) and {0.405, 0.44, 0.47} (10), fixed together with the rule. In the rescaled units of the posing paper, C~ = 2C/gamma_0, the strips are the same at all distances: 1.41-1.65, 1.41-1.64 and 1.41-1.63. This section uses K <= 1.15e6 as in 6.2; section 6.6 extends the range.

**d/R = 8**, prediction 1 + d_H = 1.4140 (range 1.4118-1.4140), posing paper's value 1.2063. The period of the modulation is a factor 14.2 in K.

<!-- T8-MAIN -->
| sector | exponent 1+s | stat | syst | total | range of the 18 fits | deviation from 1.4140 | period averages, C = 0.48 / 0.52 / 0.56 | zeros used (C = 0.56), K range |
|---|---|---|---|---|---|---|---|---|
| A2 | **1.4142** | 0.0026 | 0.0044 | **0.0051** | 1.4043-1.4186 | +0.1 sigma | 1.4170 / 1.4142 / 1.4153 | 161091, 332-1.15e6 |
| E | **1.4126** | 0.0021 | 0.0032 | **0.0039** | 1.4046-1.4166 | -0.4 sigma | 1.4134 / 1.4126 / 1.4152 | 268606, 332-1.15e6 |
| T1 | **1.4121** | 0.0023 | 0.0035 | **0.0042** | 1.4044-1.4174 | -0.4 sigma | 1.4141 / 1.4120 / 1.4158 | 364696, 332-1.15e6 |
| T2 | **1.4126** | 0.0019 | 0.0040 | **0.0044** | 1.4053-1.4185 | -0.3 sigma | 1.4120 / 1.4133 / 1.4165 | 373487, 332-1.15e6 |
| A1 (control) | **1.4123** | 0.0023 | 0.0045 | **0.0050** | 1.4036-1.4209 | -0.3 sigma | 1.4129 / 1.4127 / 1.4146 | 172196, 332-1.15e6 |
<!-- /T8-MAIN -->

<!-- T8-FREE -->
| sector | constant fixed (the rule) | constant free: exponent (stat, syst, total) | range of the 18 fits | fitted constant, median (range) | predicted constant | no constant | **result** |
|---|---|---|---|---|---|---|---|
| A2 | 1.4142 +- 0.0051 | 1.4139 (0.0082, 0.0149, 0.0170) | 1.3941-1.4447 | -0.53 (-1.08 to +1.27) | -0.477 | 1.4268 | **1.414 +- 0.018** |
| E | 1.4126 +- 0.0039 | 1.4158 (0.0062, 0.0085, 0.0105) | 1.3991-1.4304 | +0.07 (-0.71 to +2.01) | +0.000 | 1.4126 | **1.413 +- 0.011** |
| T1 | 1.4121 +- 0.0042 | 1.4151 (0.0071, 0.0105, 0.0127) | 1.3954-1.4369 | -0.54 (-1.93 to +3.59) | -0.477 | 1.4171 | **1.412 +- 0.013** |
| T2 | 1.4126 +- 0.0044 | 1.4143 (0.0063, 0.0071, 0.0095) | 1.4015-1.4284 | +0.66 (-0.68 to +3.25) | +0.477 | 1.4074 | **1.413 +- 0.010** |
| A1 (control) | 1.4123 +- 0.0050 | 1.4108 (0.0069, 0.0083, 0.0108) | 1.3974-1.4269 | +0.57 (-0.54 to +0.88) | +0.477 | 1.3985 | **1.412 +- 0.011** |
<!-- /T8-FREE -->

![Resonance density divided by K^0.4140 in the four sectors, d/R = 8](figures/fig1_density_d8.png)

*Figure 4.* As figure 2, for d/R = 8 (C = 0.56), including the points above K = 1.15e6 of section 6.6. The period is now a factor 14.2.

Two counts one period apart, complete lists (K1 = 704, K2 = 1e4):

<!-- T8-ONEP -->
| sector | raw counts, C = 0.48 / 0.52 / 0.56 | sector correction removed, C = 0.48 / 0.52 / 0.56 |
|---|---|---|
| A2 | 1.484 / 1.466 / 1.451 | 1.428 / 1.421 / 1.411 |
| E | 1.413 / 1.413 / 1.417 | the same |
| T1 | 1.433 / 1.425 / 1.426 | 1.417 / 1.411 / 1.414 |
| T2 | 1.397 / 1.403 / 1.404 | 1.411 / 1.415 / 1.416 |
<!-- /T8-ONEP -->

<!-- T8-ONEPMEAN -->
| sector | sector correction removed: mean over all K2 between 704 and 1e4 (range), C = 0.48 / 0.52 / 0.56 |
|---|---|
| A2 | 1.425 (1.402-1.453) / 1.428 (1.394-1.473) / 1.410 (1.399-1.432) |
| E | 1.410 (1.396-1.418) / 1.410 (1.401-1.415) / 1.415 (1.404-1.428) |
| T1 | 1.414 (1.407-1.430) / 1.419 (1.405-1.436) / 1.417 (1.414-1.431) |
| T2 | 1.411 (1.400-1.418) / 1.418 (1.409-1.432) / 1.419 (1.405-1.434) |
<!-- /T8-ONEPMEAN -->

Without a model of the modulation (as in 6.2):

<!-- T8-SELF -->
| sector | 1+s, C = 0.48 / 0.52 / 0.56 | period factor e^P (expected 14.21) | growth of the density per period, exponent of 3 |
|---|---|---|---|
| A2 | 1.4158(42) / 1.4157(30) / 1.4154(9) | 13.65 / 14.30 / 14.21 | 0.989 / 1.007 / 1.003 |
| E | 1.4130(23) / 1.4129(7) / 1.4150(6) | 14.11 / 14.49 / 14.11 | 0.995 / 1.005 / 1.000 |
| T1 | 1.4135(27) / 1.4122(9) / 1.4156(11) | 13.93 / 14.59 / 14.21 | 0.991 / 1.006 / 1.004 |
| T2 | 1.4113(15) / 1.4135(10) / 1.4163(7) | 14.59 / 14.59 / 14.02 | 1.004 / 1.009 / 1.001 |
<!-- /T8-SELF -->

**d/R = 10**, prediction 1 + d_H = 1.3788 (range 1.3769-1.3788), posing paper's value 1.1888. The period is a factor 18.2.

<!-- T10-MAIN -->
| sector | exponent 1+s | stat | syst | total | range of the 18 fits | deviation from 1.3788 | period averages, C = 0.405 / 0.44 / 0.47 | zeros used (C = 0.47), K range |
|---|---|---|---|---|---|---|---|---|
| A2 | **1.3787** | 0.0029 | 0.0010 | **0.0030** | 1.3760-1.3801 | -0.0 sigma | 1.3777 / 1.3771 / 1.3780 | 154991, 332-1.15e6 |
| E | **1.3784** | 0.0021 | 0.0013 | **0.0025** | 1.3757-1.3800 | -0.2 sigma | 1.3752 / 1.3767 / 1.3779 | 262551, 332-1.15e6 |
| T1 | **1.3786** | 0.0022 | 0.0012 | **0.0025** | 1.3765-1.3803 | -0.1 sigma | 1.3771 / 1.3763 / 1.3773 | 356368, 332-1.15e6 |
| T2 | **1.3785** | 0.0019 | 0.0014 | **0.0024** | 1.3762-1.3806 | -0.1 sigma | 1.3764 / 1.3757 / 1.3795 | 366945, 332-1.15e6 |
| A1 (control) | **1.3776** | 0.0020 | 0.0015 | **0.0025** | 1.3751-1.3803 | -0.5 sigma | 1.3745 / 1.3765 / 1.3780 | 168371, 332-1.15e6 |
<!-- /T10-MAIN -->

<!-- T10-FREE -->
| sector | constant fixed (the rule) | constant free: exponent (stat, syst, total) | range of the 18 fits | fitted constant, median (range) | predicted constant | no constant | **result** |
|---|---|---|---|---|---|---|---|
| A2 | 1.3787 +- 0.0030 | 1.3870 (0.0076, 0.0075, 0.0107) | 1.3789-1.4058 | -0.27 (-0.68 to +0.18) | -0.637 | 1.3963 | **1.379 +- 0.011** |
| E | 1.3784 +- 0.0025 | 1.3832 (0.0055, 0.0039, 0.0067) | 1.3767-1.3930 | +0.50 (-0.24 to +0.98) | +0.000 | 1.3784 | **1.378 +- 0.007** |
| T1 | 1.3786 +- 0.0025 | 1.3837 (0.0062, 0.0056, 0.0083) | 1.3769-1.3976 | -0.03 (-0.92 to +1.32) | -0.637 | 1.3835 | **1.379 +- 0.009** |
| T2 | 1.3785 +- 0.0024 | 1.3808 (0.0058, 0.0034, 0.0067) | 1.3784-1.3908 | +0.95 (+0.61 to +2.03) | +0.637 | 1.3730 | **1.378 +- 0.007** |
| A1 (control) | 1.3776 +- 0.0025 | 1.3826 (0.0054, 0.0065, 0.0084) | 1.3685-1.3928 | +0.82 (+0.23 to +1.50) | +0.637 | 1.3629 | **1.378 +- 0.009** |
<!-- /T10-FREE -->

![Resonance density divided by K^0.3788 in the four sectors, d/R = 10](figures/fig1_density_d10.png)

*Figure 5.* As figure 2, for d/R = 10 (C = 0.47), including the points above K = 1.15e6 of section 6.6. The period is a factor 18.2, so that the range shows four periods (five in A2).

Two counts one period apart, complete lists (K1 = 550, K2 = 1e4):

<!-- T10-ONEP -->
| sector | raw counts, C = 0.405 / 0.44 / 0.47 | sector correction removed, C = 0.405 / 0.44 / 0.47 |
|---|---|---|
| A2 | 1.469 / 1.444 / 1.429 | 1.383 / 1.380 / 1.379 |
| E | 1.377 / 1.372 / 1.383 | the same |
| T1 | 1.422 / 1.396 / 1.389 | 1.396 / 1.377 / 1.375 |
| T2 | 1.362 / 1.355 / 1.366 | 1.383 / 1.371 / 1.380 |
<!-- /T10-ONEP -->

<!-- T10-ONEPMEAN -->
| sector | sector correction removed: mean over all K2 between 550 and 1e4 (range), C = 0.405 / 0.44 / 0.47 |
|---|---|
| A2 | 1.389 (1.367-1.462) / 1.403 (1.359-1.515) / 1.377 (1.363-1.395) |
| E | 1.368 (1.298-1.378) / 1.371 (1.342-1.379) / 1.373 (1.345-1.387) |
| T1 | 1.385 (1.371-1.400) / 1.385 (1.372-1.404) / 1.379 (1.372-1.392) |
| T2 | 1.375 (1.344-1.387) / 1.382 (1.366-1.411) / 1.389 (1.373-1.429) |
<!-- /T10-ONEPMEAN -->

Without a model of the modulation:

<!-- T10-SELF -->
| sector | 1+s, C = 0.405 / 0.44 / 0.47 | period factor e^P (expected 18.18) | growth of the density per period, exponent of 3 |
|---|---|---|---|
| A2 | 1.3803(44) / 1.3802(42) / 1.3794(20) | 17.41 / 17.66 / 18.45 | 0.989 / 0.994 / 1.007 |
| E | 1.3768(30) / 1.3775(16) / 1.3806(13) | 17.92 / 18.58 / 17.92 | 0.990 / 1.004 / 1.000 |
| T1 | 1.3807(22) / 1.3771(22) / 1.3771(20) | 17.92 / 18.45 / 18.58 | 1.000 / 1.001 / 1.003 |
| T2 | 1.3791(18) / 1.3757(20) / 1.3802(16) | 18.18 / 18.99 / 18.05 | 1.001 / 1.007 / 1.001 |
<!-- /T10-SELF -->

Differences between the sectors (as in 6.3), d/R = 8:

<!-- T8-RATIO -->
| C | K range | A2 | E | T1 | T2 | without the correction: A2, E, T1, T2 |
|---|---|---|---|---|---|---|
| 0.48 | 332-1.15e6 | +0.0079(25), 0.9846 | +0.0010(7), 0.9973 | +0.0035(18), 0.9924 | -0.0051(22), 1.0113 | +0.0293(34), +0.0001(6), +0.0125(21), -0.0164(25) |
| 0.48 | 3320-1.15e6 | +0.0012(29), 0.9954 | -0.0003(7), 0.9988 | +0.0000(16), 0.9972 | +0.0000(19), 1.0041 | +0.0123(28), -0.0008(7), +0.0052(16), -0.0066(19) |
| 0.48 | 3e4-1.15e6 | +0.0042(39), 0.9961 | -0.0000(14), 0.9983 | -0.0009(25), 0.9974 | +0.0002(29), 1.0042 | +0.0117(38), -0.0004(14), +0.0026(26), -0.0043(29) |
| 0.52 | 332-1.15e6 | +0.0067(25), 0.9961 | +0.0001(3), 1.0010 | -0.0011(8), 1.0026 | -0.0000(9), 0.9972 | +0.0245(29), -0.0008(4), +0.0065(8), -0.0098(9) |
| 0.52 | 3320-1.15e6 | +0.0004(29), 1.0050 | +0.0009(5), 1.0003 | -0.0007(11), 1.0015 | +0.0002(14), 0.9972 | +0.0093(27), +0.0005(5), +0.0034(11), -0.0052(13) |
| 0.52 | 3e4-1.15e6 | -0.0068(47), 1.0091 | -0.0009(10), 1.0018 | +0.0021(21), 1.0005 | -0.0002(25), 0.9967 | -0.0005(44), -0.0013(10), +0.0052(22), -0.0043(25) |
| 0.56 | 332-1.15e6 | +0.0005(9), 1.0008 | -0.0006(4), 1.0029 | -0.0003(7), 0.9996 | +0.0005(8), 0.9984 | +0.0165(12), -0.0014(4), +0.0069(9), -0.0087(9) |
| 0.56 | 3320-1.15e6 | -0.0008(12), 1.0016 | -0.0004(5), 1.0017 | -0.0022(10), 1.0012 | +0.0027(11), 0.9975 | +0.0070(11), -0.0008(5), +0.0014(10), -0.0021(10) |
| 0.56 | 3e4-1.15e6 | -0.0031(21), 1.0020 | +0.0000(12), 1.0013 | -0.0011(19), 0.9993 | +0.0017(18), 0.9995 | +0.0020(19), -0.0003(12), +0.0014(19), -0.0015(18) |
<!-- /T8-RATIO -->

d/R = 10:

<!-- T10-RATIO -->
| C | K range | A2 | E | T1 | T2 | without the correction: A2, E, T1, T2 |
|---|---|---|---|---|---|---|
| 0.405 | 332-1.15e6 | +0.0001(31), 0.9951 | -0.0035(12), 1.0044 | +0.0032(15), 0.9938 | -0.0006(18), 1.0036 | +0.0264(38), -0.0047(12), +0.0148(20), -0.0152(21) |
| 0.405 | 3320-1.15e6 | -0.0010(25), 0.9969 | -0.0006(8), 0.9996 | +0.0010(12), 0.9978 | -0.0004(13), 1.0028 | +0.0154(27), -0.0014(8), +0.0085(13), -0.0100(14) |
| 0.405 | 3e4-1.15e6 | -0.0017(30), 0.9972 | +0.0009(14), 0.9983 | +0.0002(13), 0.9995 | -0.0005(12), 1.0020 | +0.0079(30), +0.0004(15), +0.0048(14), -0.0063(12) |
| 0.44 | 332-1.15e6 | +0.0028(30), 0.9966 | +0.0014(6), 0.9981 | -0.0001(12), 1.0029 | -0.0009(16), 0.9983 | +0.0235(34), +0.0004(6), +0.0089(13), -0.0124(16) |
| 0.44 | 3320-1.15e6 | -0.0025(29), 1.0031 | +0.0009(5), 0.9996 | -0.0008(12), 1.0034 | +0.0009(16), 0.9961 | +0.0116(28), +0.0002(5), +0.0057(12), -0.0076(16) |
| 0.44 | 3e4-1.15e6 | -0.0035(33), 1.0027 | +0.0006(7), 1.0008 | -0.0015(16), 1.0031 | +0.0018(23), 0.9959 | +0.0057(31), +0.0001(7), +0.0028(17), -0.0038(22) |
| 0.47 | 332-1.15e6 | +0.0005(17), 1.0043 | +0.0018(8), 0.9991 | -0.0032(11), 1.0043 | +0.0021(10), 0.9952 | +0.0185(18), +0.0009(8), +0.0049(11), -0.0083(10) |
| 0.47 | 3320-1.15e6 | -0.0035(22), 1.0077 | -0.0017(6), 1.0028 | -0.0009(14), 1.0002 | +0.0026(16), 0.9966 | +0.0085(22), -0.0024(7), +0.0048(15), -0.0047(16) |
| 0.47 | 3e4-1.15e6 | -0.0038(39), 1.0054 | -0.0013(13), 1.0015 | +0.0007(26), 0.9986 | +0.0008(25), 0.9995 | +0.0046(38), -0.0017(13), +0.0047(27), -0.0043(26) |
<!-- /T10-RATIO -->

At both distances each exponent agrees with the mean of the other three within 0.008 (d/R = 8) and 0.004 (d/R = 10), at most about three standard errors; the largest difference between two single sectors is 0.010 (A2 and T2 at d/R = 8, C = 0.48) and 0.006. The densities are proportional to the dimensions of the sectors within 1.6 % and 0.8 %.

Exact and semiclassical poles at these distances, 0 < k <= 200, Im k > -0.56 and -0.47 (`exact_vs_sc.py 8`, `exact_vs_sc.py 10`), d/R = 8:

<!-- S4-EXACT8 -->
| sector | list | exact poles | matched one-to-one | median k*abs(diff) | exact poles without partner | semiclassical zeros without partner |
|---|---|---|---|---|---|---|
| A2 | 0-200 | 204 | 204 | 0.127 | none | none |
| E | 0-200 | 600 | 598 | 0.118 | 0.239-0.5i, 0.845-0.449i | none |
| T1 | 0-200 | 769 | 766 | 0.122 | 0.444-0.523i, 1.152-0.481i, 14.409-0.56i | none |
| T2 | 0-200 | 1019 | 1018 | 0.116 | 0.226-0.464i | none |
| A2 | near 500 | 16 | 16 | 0.117 | none | none |
| E | near 500 | 18 | 18 | 0.119 | none | none |
| T1 | near 500 | 26 | 26 | 0.119 | none | none |
| T2 | near 500 | 28 | 28 | 0.115 | none | none |
| all | | 2680 | 2674 | | | |
<!-- /S4-EXACT8 -->

d/R = 10:

<!-- S4-EXACT10 -->
| sector | list | exact poles | matched one-to-one | median k*abs(diff) | exact poles without partner | semiclassical zeros without partner |
|---|---|---|---|---|---|---|
| A2 | 0-200 | 239 | 238 | 0.096 | 18.771-0.47i | none |
| E | 0-200 | 745 | 743 | 0.088 | 0.203-0.447i, 0.689-0.395i | none |
| T1 | 0-200 | 974 | 971 | 0.091 | 0.379-0.463i, 0.937-0.394i, 16.622-0.468i | none |
| T2 | 0-200 | 1245 | 1241 | 0.085 | 0.192-0.414i, 17.819-0.47i, 24.893-0.469i, 26.087-0.47i | none |
| A2 | near 500 | 15 | 15 | 0.093 | none | none |
| E | near 500 | 23 | 23 | 0.088 | none | none |
| T1 | near 500 | 34 | 34 | 0.088 | none | none |
| T2 | near 500 | 37 | 37 | 0.085 | none | none |
| all | | 3312 | 3302 | | | |
<!-- /S4-EXACT10 -->

The exact poles without partner have k < 1.2 or lie within 0.002 of the edge of the strip. The median shift is -0.12/k at d/R = 8 and -0.09/k at 10 (section 4.4).

*Less favourable checks at these distances.*
* (i) *Free constant.* At d/R = 10 the fitted constants are shifted upwards in all four sectors alike, by 0.3 to 0.6 against the prediction (in the control sector A1 by 0.2), and all free exponents are higher than the fixed ones, by 0.002 to 0.008. In the direct test of section 5 the sector constant is right at this distance. So the shift points to a further correction common to all sectors, or to an imperfect model of the modulation, and not to a wrong sector constant. Per dimension of the sector the median shift is 0.13 to 0.50 for K_min = 300, 0.07 to 0.26 for 1000 and 0.16 to 0.43 for 3000, where the errors are larger. In a joint fit of the four sectors with one common constant (review 4) it is significant only at C = 0.44 and K_min = 300 (0.59 per dimension, 2.9 standard errors), and it falls to 0.15 for K_min = 1000. This is the reason for the larger quoted errors. With the larger range of K in section 6.6 the shift is about half as large.
* (ii) *Strips* (see also 6.8). The exponent at C = 0.56 minus the exponent at 0.48 (d/R = 8) for K > 3000 is +0.0062(42), +0.0080(28), +0.0073(32), +0.0108(27) in A2, E, T1, T2; for K > 3e4 it is +0.0012(73), +0.0072(60), +0.0058(64), +0.0077(55). At d/R = 10 (0.47 against 0.405, K > 3000): +0.0040(40), +0.0037(26), +0.0029(29), +0.0048(30) (`strip_ratio.py`).
* (iii) *Weights.* If the points are weighted by their counts, the central values at d/R = 8 fall by 0.0012 to 0.0023; at 6 and 10 they change by at most 0.0007 (`binning.py`).
* (iv) *No modulation.* Fits without the log-periodic term lie below 1 + d_H, at d/R = 8 by up to 0.021 and at 10 by up to 0.022, which is up to 2.3 of their own errors (`robustness.py`).

The effects (i) to (iii) are of the size of the quoted errors or smaller. Point (iv) leaves out a term that is clearly present in the data.

*Other strips.* With C = 0.40 at d/R = 8 and C = 0.335 at d/R = 10 (rows "low C" of `robustness.py`, constant fixed) the exponents are 1.4135-1.4169 (residual errors 0.0034-0.0047) and 1.3763-1.3831 (0.0037-0.0069). Together with the strips of the rule this covers 0.40 <= C <= 0.56 at d/R = 8 and 0.335 <= C <= 0.47 at 10.

### 6.6 Larger K
The quoted errors are dominated by the unknown additive constant, whose weight falls like K^(-d_H). After the results of 6.2 and 6.5 were known, the range was therefore extended by 24 points between K = 1.27e6 and 1.15e7: at d/R = 8 and 10 in all four sectors, with (m,q,n) = (5,1,4) and 1000 to 1800 zeros per point at d/R = 8 (C = 0.56), 1500 to 2800 at 10 (C = 0.47); at d/R = 6 in A2 and E, with (6,1,4), 1100 to 1900 zeros per point in A2 and 970 to 1900 in E. In T1 and T2 at d/R = 6 the operator is three times as large as in A2, and one window can take an hour. There the range was extended by 15 points only, to K = 4.85e6, with the smaller operator (5,1,4) and 940 to 1830 zeros per point. Two windows failed the count test at first and were repaired (E and T2 at d/R = 6, appendix A). The rule is unchanged.
The audits are in the table of section 6.4. At d/R = 6 the operator (5,1,4) loses accuracy as K grows: against (6,1,4) the largest shift of a zero of A2 is 4.4e-4 at K = 2.2e6 and 3.3e-3 at 4.85e6, and at 1.15e7 it finds only 126 of 157 zeros. This is why T1 and T2 end at 4.85e6. There it still finds the right number of zeros. In T2 it lists 365 zeros in the audit window, and (6,1,4) lists 366. The additional zero lies 0.0003 inside the side of the window; (5,1,4) puts it 0.0011 outside (`test_audit_edge.py`). In T1 review 8 counted 95 of 95 zeros with one bounce more. Nearly all zeros of (5,1,4) lie too high, because polynomials of degree 4 are no longer accurate enough (found by review 8). In A2 the mean of Im k changes by -5.7e-5 at K = 2.2e6 and by -1.1e-3 at 4.85e6 if (6,1,4) is used instead; the zeros of (5,1,6) agree with those of (6,1,4) at 4.85e6 within 8.3e-5, with a mean difference of -1.1e-5 (`shift_sign.py`). If all zeros of T1 and T2 with K > 1.2e6 are moved down by 1.1e-3 (K/4.85e6)^4, no density changes by more than 0.3 %, and the exponents change by 1e-5 with the predicted constant and by at most 1e-4 with a free one. With 5.9e-3 instead of 1.1e-3, the largest shift found in T2, the three numbers are 0.7 %, 8e-5 and 3.5e-4, still less than a tenth of the quoted errors (`truncation_effect.py`). Review 9 measured the shifts in T1 and T2 directly, with operators of its own (m = 5, polynomials of degree 6; 336 zeros in 10 windows, all of them in the lists). The mean of Im k changes by -6.9e-5 (T1) and -5.9e-5 (T2) at K = 2.25e6, by -2.5e-4 (T2) at 3.3e6, and by -9.3e-4 (T1) and -1.03e-3 (T2) at 4.85e6, as in A2. With these values the exponents change by at most 3e-5 with the predicted constant and by at most 1.5e-4 with a free one.

*Out-of-sample test* (`extrapolate.py`). The model is fitted to K <= 1.15e6 only and then compared with the counts in the new decade. The tables give observed/predicted density (mean over the new windows; median over the 18 fits, range in brackets). In the first column the exponent is fitted, in the others it is held fixed and only the amplitude and the harmonics are fitted. (At a fixed exponent the relative deviations are minimized, because this problem is linear. With the residuals of ln rho, as in 6.1, the ratios for 1 + d_H change by at most 0.003 and those for exponents off by 0.02 by at most 0.004 in all tables of this section. The posing paper's exponent then misses the data by more, in the next three tables by a factor 2.4 to 3.1 instead of 2.3 to 2.8; `extrapolate.py d --log`.) d/R = 6:

<!-- T6-OOS -->
| sector | exponent fitted | 1+s = 1.4726 (1+d_H) | 1.453 | 1.493 | 1.2354 (posing paper) | scatter of the single points | new points, zeros, largest K |
|---|---|---|---|---|---|---|---|
| A2 | 0.998 (0.989-1.014) | 1.004 (0.996-1.013) | 1.102 (1.086-1.127) | 0.911 (0.894-0.927) | 2.768 (2.470-3.071) | 3.1 % | 24, 35866, 1.15e7 |
| E | 0.999 (0.994-1.009) | 1.005 (0.991-1.009) | 1.100 (1.077-1.120) | 0.914 (0.891-0.927) | 2.743 (2.439-3.030) | 2.8 % | 24, 31913, 1.15e7 |
| T1 | 0.997 (0.990-1.005) | 1.003 (0.985-1.012) | 1.089 (1.071-1.116) | 0.914 (0.891-0.933) | 2.718 (2.298-2.879) | 3.2 % | 15, 23276, 4.85e6 |
| T2 | 0.998 (0.986-1.005) | 1.004 (0.983-1.011) | 1.086 (1.066-1.113) | 0.916 (0.892-0.933) | 2.700 (2.281-2.854) | 3.5 % | 15, 21424, 4.85e6 |
| T1+T2 | 0.997 (0.988-1.005) | 1.004 (0.984-1.012) | 1.087 (1.068-1.115) | 0.915 (0.892-0.933) | 2.709 (2.290-2.866) | 3.3 % | 15, 44700, 4.85e6 |
| A2+T2 | 0.997 (0.987-1.005) | 1.003 (0.985-1.011) | 1.089 (1.068-1.114) | 0.915 (0.893-0.933) | 2.707 (2.289-2.862) | 3.4 % | 15, 45763, 4.85e6 |
<!-- /T6-OOS -->

d/R = 8:

<!-- T8-OOS -->
| sector | exponent fitted | 1+s = 1.4140 (1+d_H) | 1.394 | 1.434 | 1.2063 (posing paper) | scatter of the single points | new points, zeros, largest K |
|---|---|---|---|---|---|---|---|
| A2 | 1.007 (0.983-1.044) | 1.005 (0.997-1.014) | 1.106 (1.082-1.130) | 0.909 (0.898-0.930) | 2.526 (2.228-2.790) | 3.8 % | 24, 31630, 1.15e7 |
| E | 1.012 (0.997-1.042) | 1.006 (0.999-1.014) | 1.106 (1.084-1.126) | 0.914 (0.900-0.932) | 2.489 (2.214-2.737) | 2.9 % | 24, 31708, 1.15e7 |
| T1 | 1.015 (0.996-1.043) | 1.006 (0.998-1.016) | 1.107 (1.084-1.129) | 0.914 (0.898-0.932) | 2.501 (2.222-2.758) | 3.2 % | 24, 32210, 1.15e7 |
| T2 | 1.018 (0.990-1.038) | 1.006 (1.000-1.016) | 1.105 (1.084-1.127) | 0.917 (0.902-0.934) | 2.475 (2.209-2.725) | 2.7 % | 24, 32286, 1.15e7 |
| T1+T2 | 1.017 (0.993-1.041) | 1.006 (0.999-1.016) | 1.106 (1.084-1.128) | 0.915 (0.900-0.933) | 2.488 (2.215-2.741) | 2.9 % | 24, 64496, 1.15e7 |
| A2+T2 | 1.014 (0.992-1.040) | 1.005 (0.999-1.016) | 1.106 (1.084-1.128) | 0.915 (0.901-0.933) | 2.487 (2.214-2.740) | 2.8 % | 24, 63916, 1.15e7 |
<!-- /T8-OOS -->

d/R = 10:

<!-- T10-OOS -->
| sector | exponent fitted | 1+s = 1.3788 (1+d_H) | 1.359 | 1.399 | 1.1888 (posing paper) | scatter of the single points | new points, zeros, largest K |
|---|---|---|---|---|---|---|---|
| A2 | 0.987 (0.981-1.004) | 0.986 (0.977-0.990) | 1.087 (1.073-1.109) | 0.894 (0.867-0.906) | 2.326 (2.157-2.653) | 5.3 % | 24, 48953, 1.15e7 |
| E | 0.992 (0.986-1.001) | 0.988 (0.978-0.997) | 1.087 (1.071-1.112) | 0.899 (0.875-0.913) | 2.298 (2.127-2.587) | 4.2 % | 24, 50046, 1.15e7 |
| T1 | 0.990 (0.983-0.999) | 0.988 (0.980-0.995) | 1.087 (1.073-1.108) | 0.897 (0.875-0.912) | 2.310 (2.138-2.598) | 4.5 % | 24, 49080, 1.15e7 |
| T2 | 0.993 (0.986-1.004) | 0.992 (0.982-1.000) | 1.091 (1.069-1.113) | 0.902 (0.883-0.917) | 2.297 (2.114-2.576) | 4.3 % | 24, 49273, 1.15e7 |
| T1+T2 | 0.992 (0.985-1.000) | 0.989 (0.983-0.998) | 1.088 (1.071-1.110) | 0.900 (0.881-0.915) | 2.302 (2.126-2.587) | 4.4 % | 24, 98353, 1.15e7 |
| A2+T2 | 0.991 (0.986-1.001) | 0.990 (0.983-0.997) | 1.089 (1.070-1.111) | 0.901 (0.880-0.914) | 2.304 (2.124-2.587) | 4.5 % | 24, 98226, 1.15e7 |
<!-- /T10-OOS -->

With the exponent 1 + d_H the *mean* density of the new decade is predicted within 0.5 % at d/R = 6 (T1 and T2: up to K = 4.85e6), 0.6 % at 8 and 1.4 % at 10. These are medians of the 18 fits; single fits miss it by up to 1.7 %, 1.6 % and 2.3 %. An exponent that is off by 0.02 misses it by about 10 %, the posing paper's value by a factor 2.3 to 2.8. Single windows scatter around the prediction by 3 to 5 %; the extremes are -2.9 and +5.0 % at d/R = 6, -4.6 and +8.8 % at 8, -10.7 and +9.3 % at 10. At d/R = 10 the mean lies below the prediction in all four sectors, which corresponds to an exponent that is lower by 0.002 to 0.003, near 1 + s_2 = 1.3769. The deficit comes from the lower half of the new range (-1.7 to -3.7 %), where a new band of zeros enters the strip (section 6.8); the upper half agrees (0.0 to +0.4 %).

*The same test without the predicted constant* (`extrapolate.py d --freeb`). With the exponent held at 1 + d_H and a free constant the ratios are 1.000 to 1.004 at d/R = 6, 1.007 to 1.011 at 8 and 0.989 to 0.995 at 10; an exponent that is off by 0.02 then gives 1.04 to 1.07 or 0.94 to 0.96. If the exponent is fitted too, the fits to K <= 1.15e6 miss the mean of the new decade by at most 1.0 % at d/R = 6 and 8; at 10 the ratios are 0.968 (0.920-0.986), 0.981, 0.980 and 0.986 in A2, E, T1 and T2. This is the least favourable variant. The deviations are of the size expected from the errors of these fits (0.007 to 0.011 in the exponent).

*One more decade for A2.* A2 is the sector that made the question open, and at d/R = 8 and 10 it had the largest quoted errors, 0.009 and 0.006 with K <= 1.15e7. They come from the unknown constant. The range was therefore extended once more for this sector, by 24 points between K = 1.27e7 and 1.15e8 at both distances, with (6,1,4): 26490 zeros at d/R = 8 and 33015 at 10, no failed window. The rule is unchanged. The decision was logged on 2026-12-31 at 23:05, half a minute after the start of the run and before its first window was finished. Only one test window had been computed before (K = 1.15e8 at d/R = 10, to choose the operator). So the new counts test predictions one and two decades beyond the fitted range (`extrapolate.py`, observed/predicted density as above):

<!-- T6-FAR -->
| d/R | fits on | constant | exponent fitted | exponent 1 + d_H | exponent too low by 0.02 | too high by 0.02 | posing paper's exponent | scatter of the single points | points, zeros |
|---|---|---|---|---|---|---|---|---|---|
| 8 | K <= 1.15e7 | predicted | 1.007 (0.990-1.028) | 1.012 (1.001-1.018) | 1.137 (1.112-1.163) | 0.894 (0.882-0.911) | 2.995 (2.712-3.340) | 3.7 % | 24, 26490 |
| 8 | K <= 1.15e7 | free | 1.002 (0.970-1.039) | 1.010 (0.996-1.021) | 1.090 (1.072-1.097) | 0.935 (0.915-0.957) | 2.070 (1.782-2.210) | 3.6 % | 24, 26490 |
| 8 | K <= 1.15e6 | predicted | 1.015 (0.982-1.070) | 1.016 (1.004-1.021) | 1.165 (1.143-1.195) | 0.875 (0.867-0.893) | 4.077 (3.658-4.604) | 4.0 % | 24, 26490 |
| 8 | K <= 1.15e6 | free | 1.014 (0.902-1.111) | 1.015 (0.997-1.031) | 1.120 (1.100-1.130) | 0.918 (0.894-0.945) | 2.593 (2.157-2.831) | 4.0 % | 24, 26490 |
| 10 | K <= 1.15e7 | predicted | 1.010 (0.999-1.015) | 0.999 (0.990-1.007) | 1.124 (1.108-1.149) | 0.885 (0.859-0.898) | 2.752 (2.593-3.077) | 4.7 % | 24, 33015 |
| 10 | K <= 1.15e7 | free | 0.998 (0.963-1.017) | 1.007 (0.998-1.017) | 1.076 (1.066-1.104) | 0.935 (0.923-0.949) | 1.812 (1.694-1.948) | 4.8 % | 24, 33015 |
| 10 | K <= 1.15e6 | predicted | 0.997 (0.991-1.009) | 0.995 (0.987-1.003) | 1.145 (1.129-1.170) | 0.864 (0.840-0.877) | 3.535 (3.338-4.004) | 5.3 % | 24, 33015 |
| 10 | K <= 1.15e6 | free | 0.964 (0.881-0.999) | 1.000 (0.994-1.015) | 1.090 (1.083-1.125) | 0.911 (0.901-0.924) | 2.190 (2.031-2.385) | 5.3 % | 24, 33015 |
<!-- /T6-FAR -->

With the exponent 1 + d_H the fits on K <= 1.15e7 give the mean density of the new decade within 1.2 % at d/R = 8 and 0.1 % at 10. The fits on K <= 1.15e6 give it within 1.6 % and 0.5 %, although it begins one decade above their range; an exponent that is off by 0.02 then misses it by 12 to 17 % (8 to 12 % if the constant is free). If the exponent and the constant are both fitted to K <= 1.15e6, the prediction is less sharp: the 18 fits give ratios from 0.90 to 1.11 at d/R = 8 and from 0.88 to 1.00 at 10. Single windows deviate more than the mean. At d/R = 10 they do so in both directions. The fits on K <= 1.15e7 are off by +4 to +10 % at K = 1.9e7 to 2.3e7 and by -4 to -6 % at K = 2.7e7 to 4.4e7, those on K <= 1.15e6 by +4 to +10 % and by -5 to -8 %. At d/R = 8 the counts are higher than predicted. The following numbers belong to the fits on K <= 1.15e7. The excess comes from the upper half of the new decade (+2.2 %, lower half -0.2 %; with the fits on K <= 1.15e6 +2.7 and 0.0 %), namely from five windows between K = 7.1e7 and 1.04e8 (+2 to +8 %), where the next band of zeros enters the strip. It is larger in wide strips (+0.6, +1.0, +1.6 % for C = 0.48, 0.52, 0.56). It is not an effect of the harmonics or of the incomplete period: an exactly self-similar density with the measured waveform gives 0.999 in the same test (review 9). The excess of the mean (1.2 %, or 1.6 % with the fits on K <= 1.15e6) corresponds to 0.002 in the exponent.

*The excess is not new* (`same_phase.py`; found by reviews 11 and 12). The five windows lie near the minimum of the modulation, where the first zeros of the next band enter the strip. At the same phase one and two periods earlier, at K/14.2 and K/14.2^2, the same fits are also too low, but by less. From three periods earlier to now observed/fitted is 0.998, 1.014, 1.028, 1.043 (means of the logarithm over these five places and the three strips). The other two distances show the same near the minimum: 0.995, 1.016, 1.044, 1.061 at d/R = 10 (K = 1.9e7 to 2.3e7) and 0.991, 1.002, 1.018, 1.028 at 6 (K = 9.5e6 to 1.15e7, fits on K <= 1.15e6).
*How the modulation changes* (`phase_cycle.py`). This can be followed through the whole period without any fit. If the density repeated itself exactly, rho(K) - b would be 3 times rho(K/f) - b, with the period factor f = 10.2, 14.2 or 18.2. For A2 and E at the three distances each period was compared with the one before (means over the three strips).
* *Falling side.* No band crosses the edge of the strip, and rho is constant. Here the density repeats itself within 0.3 %.
* *Near the minimum.* The density is higher than one period earlier, on average by 1 to 2 %: in the windows named above by 1.0 and 1.2 % (A2 and E) at d/R = 6, by 1.3 and 1.4 % at 8 and by 1.7 % (A2) at 10.
* *Rising side behind the minimum.* Here the density was lower than one period earlier, by up to 12 % at lower K. For A2 at d/R = 8 and 10 this has ended in the last period (at most 0.7 %).
* *Mean over a whole period.* It changes by -0.6 to +0.4 % in the last two periods, which corresponds to at most 0.002 in the exponent.

So the shape of the modulation changes slowly with K, and its mean hardly. The fits leave this out, because their waveform is the same in every period.

*The excess is the same in A2 and E* (`common_excess.py`). To see whether it belongs to A2 alone, E was computed at the same five places (6809 zeros). The question and the test were logged before, and these points enter no fit. On average over the five places and the three strips the density lies above the prediction by 4.4 % in A2 and by 4.3 % in E. At the same phase in earlier periods the two sectors agree as well (E: 1.000, 1.011, 1.027, 1.042, as above for A2). The ratio of rho_E/2 to rho_A2 - b, which needs no fit, is 1.000 with a scatter of 0.007. For two independent counts of this size the ratio would scatter by 0.046.
T1 and T2 were not computed there. One decade lower, for K = 1.27e6 to 1.15e7 (T1 and T2 at d/R = 6: to 4.85e6), all four sectors can be compared. The table gives the ratio of (rho - b)/dim to that of A2 at the same K, mean and scatter over all places and strips, and the largest deviation of a single density from the fits on K <= 1.15e6:

<!-- T6-COMMON -->
| d/R | E | T1 | T2 | scatter expected for independent counts | largest deviation of a single density from the fits |
|---|---|---|---|---|---|
| 6 | 0.999, 0.007 | 1.002, 0.010 | 1.000, 0.010 | 0.041 | 10 % |
| 8 | 0.999, 0.007 | 0.999, 0.007 | 0.999, 0.007 | 0.042 | 13 % |
| 10 | 1.000, 0.012 | 1.000, 0.010 | 1.001, 0.015 | 0.034 | 13 % |
<!-- /T6-COMMON -->

So single windows deviate from the fitted curves in the same way in all sectors. The deviations come from the bands of zeros, which cross the edge of the strip at the same K in every sector (sections 6.3 and 6.9), not from counting noise and not from the exponent of one sector. (The lists of two sectors that are compared here were computed with the same operator (m,q,n), except T1 and T2 at d/R = 6. An error of the operator that is common to both would not show. It is tested in section 6.4 and was tested by review 9.)

In the tables below the fits on K = 332 to 1.15e8 are the second row for A2. The results are 1.416 +- 0.005 at d/R = 8 (with K <= 1.15e7: 1.415 +- 0.009) and 1.378 +- 0.004 at 10 (1.377 +- 0.006).

*Fits on the whole range* (`final_exponents.py d 1.2e7 --ext`, additional decade: `1.2e8`), d/R = 6:

<!-- T6-EXT -->
| sector | constant fixed (stat, syst, total) | range of the 18 fits | period averages, C = 0.6 / 0.65 / 0.7 | constant free (stat, syst, total); range of the 18 fits | fitted constant, median (range); predicted | no constant | zeros (C = 0.7), K range |
|---|---|---|---|---|---|---|---|
| A2 | **1.4734** (0.0010, 0.0014, 0.0017) | 1.4717-1.4759 | 1.4716 / 1.4723 / 1.4760 | 1.4737 (0.0019, 0.0011, 0.0022); 1.4726-1.4760 | -0.30 (-0.48 to -0.15); -0.318 | 1.4798 | 213830, 332-1.15e7 |
| E | **1.4733** (0.0009, 0.0014, 0.0016) | 1.4708-1.4750 | 1.4708 / 1.4728 / 1.4742 | 1.4730 (0.0019, 0.0019, 0.0026); 1.4707-1.4764 | +0.02 (-0.36 to +0.18); +0.000 | 1.4733 | 296222, 332-1.15e7 |
| T1 | **1.4730** (0.0012, 0.0018, 0.0021) | 1.4699-1.4756 | 1.4706 / 1.4731 / 1.4756 | 1.4716 (0.0025, 0.0018, 0.0031); 1.4702-1.4755 | -0.42 (-1.03 to -0.06); -0.318 | 1.4756 | 365370, 332-4.85e6 |
| T2 | **1.4736** (0.0012, 0.0015, 0.0020) | 1.4700-1.4748 | 1.4708 / 1.4739 / 1.4742 | 1.4709 (0.0026, 0.0033, 0.0042); 1.4677-1.4771 | +0.12 (-0.51 to +0.67); +0.318 | 1.4706 | 370440, 332-4.85e6 |
<!-- /T6-EXT -->

d/R = 8:

<!-- T8-EXT -->
| sector | constant fixed (stat, syst, total) | range of the 18 fits | period averages, C = 0.48 / 0.52 / 0.56 | constant free (stat, syst, total); range of the 18 fits | fitted constant, median (range); predicted | no constant | zeros (C = 0.56), K range |
|---|---|---|---|---|---|---|---|
| A2 | **1.4154** (0.0014, 0.0025, 0.0029) | 1.4102-1.4176 | 1.4133 / 1.4128 / 1.4156 | 1.4162 (0.0039, 0.0073, 0.0082); 1.4049-1.4291 | -0.46 (-0.89 to +0.75); -0.477 | 1.4241 | 192721, 332-1.15e7 |
| E | **1.4140** (0.0012, 0.0017, 0.0021) | 1.4108-1.4165 | 1.4118 / 1.4128 / 1.4155 | 1.4169 (0.0027, 0.0039, 0.0048); 1.4100-1.4250 | +0.16 (-0.28 to +1.67); +0.000 | 1.4140 | 300314, 332-1.15e7 |
| T1 | **1.4141** (0.0014, 0.0019, 0.0024) | 1.4106-1.4172 | 1.4121 / 1.4125 / 1.4160 | 1.4163 (0.0030, 0.0050, 0.0058); 1.4077-1.4283 | -0.25 (-1.22 to +2.75); -0.477 | 1.4175 | 396906, 332-1.15e7 |
| T2 | **1.4140** (0.0012, 0.0022, 0.0025) | 1.4110-1.4176 | 1.4117 / 1.4128 / 1.4167 | 1.4176 (0.0029, 0.0030, 0.0042); 1.4127-1.4251 | +0.67 (-0.02 to +2.95); +0.477 | 1.4105 | 405773, 332-1.15e7 |
| A2 | **1.4160** (0.0011, 0.0016, 0.0020) | 1.4124-1.4170 | 1.4137 / 1.4135 / 1.4162 | 1.4164 (0.0023, 0.0039, 0.0045); 1.4095-1.4232 | -0.43 (-0.79 to +0.49); -0.477 | 1.4224 | 219211, 332-1.15e8 |
<!-- /T8-EXT -->

d/R = 10:

<!-- T10-EXT -->
| sector | constant fixed (stat, syst, total) | range of the 18 fits | period averages, C = 0.405 / 0.44 / 0.47 | constant free (stat, syst, total); range of the 18 fits | fitted constant, median (range); predicted | no constant | zeros (C = 0.47), K range |
|---|---|---|---|---|---|---|---|
| A2 | **1.3773** (0.0017, 0.0006, 0.0018) | 1.3763-1.3783 | 1.3784 / 1.3776 / 1.3781 | 1.3814 (0.0038, 0.0045, 0.0059); 1.3760-1.3918 | -0.46 (-0.76 to -0.04); -0.637 | 1.3898 | 203944, 332-1.15e7 |
| E | **1.3773** (0.0013, 0.0010, 0.0017) | 1.3757-1.3790 | 1.3765 / 1.3777 / 1.3788 | 1.3788 (0.0028, 0.0023, 0.0037); 1.3766-1.3843 | +0.21 (-0.24 to +0.66); +0.000 | 1.3773 | 312597, 332-1.15e7 |
| T1 | **1.3775** (0.0014, 0.0009, 0.0017) | 1.3759-1.3790 | 1.3776 / 1.3772 / 1.3787 | 1.3789 (0.0032, 0.0029, 0.0043); 1.3767-1.3866 | -0.41 (-1.01 to +0.72); -0.637 | 1.3813 | 405448, 332-1.15e7 |
| T2 | **1.3775** (0.0014, 0.0012, 0.0018) | 1.3756-1.3796 | 1.3766 / 1.3777 / 1.3798 | 1.3784 (0.0030, 0.0021, 0.0037); 1.3768-1.3843 | +0.69 (+0.22 to +1.65); +0.637 | 1.3743 | 416218, 332-1.15e7 |
| A2 | **1.3780** (0.0011, 0.0005, 0.0012) | 1.3770-1.3791 | 1.3792 / 1.3789 / 1.3793 | 1.3812 (0.0023, 0.0029, 0.0037); 1.3779-1.3874 | -0.46 (-0.70 to -0.13); -0.637 | 1.3875 | 236959, 332-1.15e8 |
<!-- /T10-EXT -->

(T1 and T2 at d/R = 6 end at K = 4.85e6. "Period averages" here compare averages three periods apart at d/R = 6 and two at 8 and 10.) What the tables show:
* *Stability.* The central values move by at most 0.0020 and stay within the errors of the rule. The errors with a free constant are about half as large as before.
* *Free constants.* They lie within 0.23 of the predicted ones in all twelve cases (size of the predicted ones in A2, T1 and T2: 0.32, 0.48 and 0.64 at d/R = 6, 8 and 10). For A2 at d/R = 6, the case that made the question open, the constant is now well determined, -0.30 against the predicted -0.318.
* *Sums without a sector constant.* T1 + T2 and A2 + T2 give 1.4734(20) and 1.4733(18) at d/R = 6, 1.4137(23) and 1.4141(24) at 8, 1.3777(17) and 1.3774(17) at 10 (table in 6.2).
* *Agreement between the sectors.* For K > 300 each exponent agrees with the mean of the other three within 0.0012 (d/R = 6, K <= 4.85e6), 0.005 (8) and 0.003 (10) (`fit_ratio.py d .. --ext`).
* *Size of the sector constant* from the differences E/2 - A2 and T2 - T1, in units of the prediction (`sector_constant.py d 1.2e7 --ext`). At d/R = 10 it is 0.96 to 1.12. At d/R = 8 it is 1.3, 0.8 and 1.0 for C = 0.48, 0.52 and 0.56. At d/R = 6 (K <= 4.85e6; C = 0.60, 0.65, 0.70) E/2 - A2 gives 1.22(15), 1.03(20), 1.19(17) and T2 - T1 gives 1.14(16), 0.59(19), 0.75(20). In the windows at large K one zero more or less changes such a constant by 0.2 to 0.8 times the prediction, so these values are less accurate than those in section 5.

*Fits without the predicted dimension* (`tied_period.py`). The fits above use the predicted dimension once, for the period P = ln 3/D_H. Here the same 18 fits are repeated without it, in two ways.
(1) The period is a free parameter. If the constant is free as well, no predicted number enters the fits. (Every fit starts from eleven periods between 1.6 and 3.6, that is from period factors 5 to 37, and keeps the best result. Errors as in the rule.)
(2) The period is tied to the fitted exponent, P = ln 3/s, so that s sets both the growth and the period. The input is then the number 3, the number of spheres that a ray can reach next, and the relation between period and exponent. (A second program, which scans s on a grid and solves a linear problem at every point, gives the same medians and ranges within 1e-4: `test_tied_period.py`.)

<!-- T6-TIED -->
| d/R | sector | 1+s, period and constant free | period factor e^P in these fits (range of the 18) | 3^(1/d_H) | 1 + ln 3/P from these periods | 1+s, P = ln 3/s, constant free | 1+d_H |
|---|---|---|---|---|---|---|---|
| 6 | A2 | 1.4737 +- 0.0022 | 10.27 (10.08-10.40) | 10.22 | 1.4716 +- 0.0024 | 1.4719 +- 0.0021 | 1.4726 |
| 6 | E | 1.4728 +- 0.0027 | 10.29 (10.06-10.40) | 10.22 | 1.4713 +- 0.0025 | 1.4715 +- 0.0025 | 1.4726 |
| 6 | T1 | 1.4728 +- 0.0026 | 10.29 (10.09-10.42) | 10.22 | 1.4712 +- 0.0026 | 1.4713 +- 0.0023 | 1.4726 |
| 6 | T2 | 1.4711 +- 0.0035 | 10.24 (10.07-10.45) | 10.22 | 1.4723 +- 0.0028 | 1.4721 +- 0.0027 | 1.4726 |
| 8 | A2 | 1.4164 +- 0.0040 | 14.14 (13.85-14.59) | 14.21 | 1.4148 +- 0.0026 | 1.4151 +- 0.0026 | 1.4140 |
| 8 | E | 1.4163 +- 0.0043 | 14.24 (14.09-14.61) | 14.21 | 1.4137 +- 0.0021 | 1.4137 +- 0.0021 | 1.4140 |
| 8 | T1 | 1.4168 +- 0.0052 | 14.26 (14.08-14.68) | 14.21 | 1.4134 +- 0.0026 | 1.4139 +- 0.0025 | 1.4140 |
| 8 | T2 | 1.4161 +- 0.0035 | 14.42 (13.99-14.60) | 14.21 | 1.4116 +- 0.0025 | 1.4117 +- 0.0024 | 1.4140 |
| 10 | A2 | 1.3813 +- 0.0035 | 18.43 (17.37-18.63) | 18.18 | 1.3770 +- 0.0028 | 1.3776 +- 0.0025 | 1.3788 |
| 10 | E | 1.3789 +- 0.0031 | 18.40 (17.99-18.69) | 18.18 | 1.3772 +- 0.0018 | 1.3774 +- 0.0017 | 1.3788 |
| 10 | T1 | 1.3788 +- 0.0032 | 18.50 (17.82-18.78) | 18.18 | 1.3766 +- 0.0023 | 1.3765 +- 0.0022 | 1.3788 |
| 10 | T2 | 1.3783 +- 0.0027 | 18.47 (18.10-18.77) | 18.18 | 1.3768 +- 0.0018 | 1.3770 +- 0.0017 | 1.3788 |
<!-- /T6-TIED -->

With the period and the constant free, all twelve exponents lie within 0.0028 of 1 + d_H, with errors of 0.002 to 0.005. So the agreement does not come from the period or the constant that was put in. The periods found by these fits are a second measurement. They give 1 + ln 3/P = 1.471 to 1.472, 1.412 to 1.415 and 1.377, with errors of 0.002 to 0.003, also in agreement with 1 + d_H. The errors of growth and period are only weakly correlated (-0.3 to +0.2). So growth and period agree with the same dimension separately.
In the fits of kind (2) s is fixed by the period, hardly by the growth. To see this, all densities were multiplied by K^0.02. This changes the growth by 0.02 and leaves the period as it is. The exponents of the tied fits with a free constant then move by only 0.001 to 0.004, those with a free period by 0.020 (`--tilt 0.02`; pointed out by review 11). The small errors of the tied fits are therefore mainly errors of ln 3/P, not of a growth exponent. Eleven of their twelve values in the table lie below 1 + d_H, at d/R = 10 by 0.0012 to 0.0023, because the fitted periods are slightly longer than predicted.

*Less favourable points.*
* (i) *Free constant at d/R = 8.* The fits that start at K_min = 3000 give 1.415 to 1.429 (medians of the sectors 1.420 to 1.425). They lie above the prediction, by about two and in single fits by up to 3.2 of their bootstrap errors, and their constants are 0.5 to 0.9 per dimension above the predicted ones. With K_min = 300 and 1000 the medians are 1.406 to 1.418. In A2 the additional decade reduces the deviation but does not remove it: from K_min = 3000 on the exponents are 1.419 to 1.423 (before 1.419 to 1.429), up to 3.0 of their bootstrap errors above the prediction.
* (ii) *Widest strip at d/R = 8.* With the predicted constant the six fits of A2 at C = 0.56 (with the additional decade) also lie above the prediction, 1.4160 to 1.4170, by 1.6 to 3.8 of their bootstrap errors. The additional decade has moved the central value of A2 from +0.0014 to +0.0020 above the prediction.
* (iii) *Dependence on the strip* (`strip_ratio.py d .. --ext`; tables in 6.8). At d/R = 8 the exponent at C = 0.56 is larger than the one at C = 0.48 by 0.005 to 0.007 for K > 3000 (errors about 0.002), and the ratio of the two densities still rises in the last period. In A2 with the additional decade this difference is 0.003 for K > 3000 and 0.006(2) for K > 3e5; between C = 0.44 and 0.56 it is 0.009(3) for K > 3e5. In the last period the density ratio of the strips 0.56 and 0.48 is nearly constant; the ratio of 0.56 and 0.44 still rises by 1.0 %. At d/R = 10 the corresponding difference is 0.001 to 0.004. It is not significant for K > 3e4, although the ratio still rises in the last period in E, T1 and T2.
* (iv) *Errors.* Review 7 repeated all these fits with a jackknife over half periods in place of the bootstrap. For K <= 1.15e7 its total errors are up to 1.5 times the quoted ones: 0.003, 0.003 (d/R = 6, A2 and E), 0.011, 0.007, 0.009, 0.007 (8) and 0.008, 0.005, 0.005, 0.005 (10). With a free periodic waveform in place of the two or three harmonics it finds the same exponents (within 0.0005 with the predicted constant, within 0.006 with a free one) and total errors of at most 1.3 times the quoted ones. For the fits with the additional decade the jackknife of review 9 gives total errors of 0.006 at d/R = 8 and 0.005 at 10.

### 6.7 Which values are excluded
The quoted errors are one standard error. A more cautious criterion: a value is excluded only if every single one of the 18 fits rejects it at three standard errors (block bootstrap). The table gives the values that are *not* excluded in this sense (union of the intervals exponent +- 3 errors), for the predicted and for a free constant:

<!-- EXCL -->
| d/R | range of K | constant | A2 | E | T1 | T2 | 1 + d_H |
|---|---|---|---|---|---|---|---|
| 6 | 332-1.15e6 | predicted | 1.463-1.481 | 1.465-1.482 | 1.465-1.482 | 1.466-1.482 | 1.4726 |
| 6 | 332-1.15e6 | free | 1.449-1.496 | 1.449-1.499 | 1.449-1.497 | 1.449-1.498 | 1.4726 |
| 6 | 332-1.15e7 (T1, T2: 4.85e6) | predicted | 1.468-1.479 | 1.468-1.479 | 1.466-1.480 | 1.466-1.480 | 1.4726 |
| 6 | 332-1.15e7 (T1, T2: 4.85e6) | free | 1.462-1.483 | 1.461-1.485 | 1.456-1.485 | 1.455-1.486 | 1.4726 |
| 8 | 332-1.15e6 | predicted | 1.391-1.434 | 1.394-1.423 | 1.393-1.424 | 1.397-1.426 | 1.4140 |
| 8 | 332-1.15e6 | free | 1.366-1.482 | 1.377-1.469 | 1.374-1.478 | 1.373-1.471 | 1.4140 |
| 8 | 332-1.15e7 | predicted | 1.403-1.427 | 1.405-1.420 | 1.404-1.421 | 1.405-1.421 | 1.4140 |
| 8 | 332-1.15e7 | free | 1.390-1.445 | 1.402-1.437 | 1.398-1.442 | 1.398-1.439 | 1.4140 |
| 8 | 332-1.15e8 | predicted | 1.407-1.423 | . | . | . | 1.4140 |
| 8 | 332-1.15e8 | free | 1.400-1.432 | . | . | . | 1.4140 |
| 10 | 332-1.15e6 | predicted | 1.365-1.391 | 1.366-1.390 | 1.368-1.391 | 1.367-1.391 | 1.3788 |
| 10 | 332-1.15e6 | free | 1.357-1.437 | 1.356-1.411 | 1.354-1.419 | 1.354-1.412 | 1.3788 |
| 10 | 332-1.15e7 | predicted | 1.369-1.386 | 1.371-1.383 | 1.371-1.384 | 1.371-1.384 | 1.3788 |
| 10 | 332-1.15e7 | free | 1.367-1.410 | 1.367-1.394 | 1.367-1.399 | 1.366-1.396 | 1.3788 |
| 10 | 332-1.15e8 | predicted | 1.372-1.384 | . | . | . | 1.3788 |
| 10 | 332-1.15e8 | free | 1.371-1.400 | . | . | . | 1.3788 |
<!-- /EXCL -->

The posing paper's values 1.2354, 1.2063 and 1.1888 are far outside in every case. At d/R = 6, 1.45 and 1.50 are excluded in every sector if the constant has the predicted value. If it is free, both lie at the edges of the intervals for K <= 1.15e6; with the larger range they are excluded in this case too, in all four sectors. Review 4 used the same criterion with fits of its own (jackknife errors, further strips and periods, K_min = 300 and 1000, K <= 1.15e6). Its intervals are somewhat wider: 1.460-1.488 (T1 and T2 at d/R = 6), 1.389-1.437 (all sectors at 8) and 1.344-1.406 (at 10) for a constant within 20 % of the prediction, and 1.443-1.518, 1.352-1.472 and 1.309-1.471 for an arbitrary one. With the jackknife errors of review 7 the intervals for K <= 1.15e7 are 1.465-1.481 (A2, E at 6), 1.394-1.436 (8) and 1.366-1.389 (10) with the predicted constant, and 1.458-1.487 (A2) and 1.454-1.490 (E) at d/R = 6 with a free one. So 1.45 and 1.50 remain excluded in A2 and E. (T1 and T2 with K <= 4.85e6 were not part of that review.)

### 6.8 Dependence on the strip
![Zeros in the plane of K and Im k](figures/fig_bands.png)

*Figure 6.* Density of the zeros in the plane (K, Im k), all four sectors together, per unit of K, of Im k and of dimension, divided by the predicted power K^D_H and by its mean. Columns: 24 per decade of K (K <= 1e4: complete lists, above: windows; gray: no data). The marks at the right are the three strips of the rule.

*Bands.* Most zeros lie in a narrow ridge just below Im k = -gamma_0/2. Once per period a band of zeros enters the strip from below, moves up while K grows, and joins the ridge. The picture repeats with the period 3^(1/D_H) of section 6.1, a factor 10.2, 14.2 and 18.2 in K. This is the log-periodic modulation seen in the plane, and it explains three observations. (i) The number of zeros near the edge of a strip changes strongly with K, from none to a large share (section 6.4). (ii) Different strips see the same band at different K. In a finite range of K the fits therefore give slightly different exponents. (iii) The scatter of single windows about the fits (3 to 5 %) is not counting noise; it is nearly the same in all sectors (section 6.6). Where no band crosses the edge, the number of zeros is fixed within a few units (section 5, test 4). The scatter comes from the windows in which a band crosses the edge, and from the shape of the modulation, which two or three harmonics describe only approximately. For the same reason the three strips of the rule are not independent data: at those K where no band lies between them they contain the same zeros.

*Exponents of single strips* (`strip_scan.py`): median of the six fits of the rule with this strip (three lower ends, two numbers of harmonics, constant at the prediction), in brackets the median bootstrap error in units of 1e-4. K <= 1.15e7 where nothing else is given (A2 to K = 1.15e8: below). d/R = 6 (1 + d_H = 1.4726):

<!-- S68-6 -->
| C | A2 | E | T1 | T2 |
|---|---|---|---|---|
| 0.5 | 1.4693(20) | 1.4665(12) | 1.4670(17), K <= 4.85e6 | 1.4678(17), K <= 4.85e6 |
| 0.55 | 1.4727(13) | 1.4703(11) | 1.4704(10), K <= 4.85e6 | 1.4693(10), K <= 4.85e6 |
| 0.6 | 1.4731(11) | 1.4716(8) | 1.4712(11), K <= 4.85e6 | 1.4713(13), K <= 4.85e6 |
| 0.65 | 1.4729(12) | 1.4733(10) | 1.4730(13), K <= 4.85e6 | 1.4736(13), K <= 4.85e6 |
| 0.7 | 1.4757(9) | 1.4745(9) | 1.4752(9), K <= 4.85e6 | 1.4743(7), K <= 4.85e6 |
| 0.75 | 1.4734(6) | 1.4731(7), K <= 1.15e6 | . | . |
| 0.8 | 1.4723(5) | 1.4709(11), K <= 1.15e6 | . | . |
| 0.85 | 1.4716(5) | 1.4699(8), K <= 1.15e6 | . | . |
| 0.9 | 1.4706(5) | 1.4690(12), K <= 1.15e6 | . | . |
| 0.95 | 1.4695(7) | 1.4682(12), K <= 1.15e6 | . | . |
<!-- /S68-6 -->

d/R = 8 (1.4140):

<!-- S68-8 -->
| C | A2 | E | T1 | T2 |
|---|---|---|---|---|
| 0.4 | 1.4136(27) | 1.4115(20) | 1.4104(22) | 1.4113(21) |
| 0.44 | 1.4134(15) | 1.4104(13) | 1.4108(13) | 1.4103(10) |
| 0.48 | 1.4124(23) | 1.4126(12) | 1.4125(17) | 1.4120(13) |
| 0.52 | 1.4132(21) | 1.4136(15) | 1.4133(17) | 1.4140(17) |
| 0.56 | 1.4161(9) | 1.4160(10) | 1.4161(11) | 1.4170(10) |
<!-- /S68-8 -->

d/R = 10 (1.3788):

<!-- S68-10 -->
| C | A2 | E | T1 | T2 |
|---|---|---|---|---|
| 0.335 | 1.3813(33) | 1.3783(15) | 1.3765(27) | 1.3767(17) |
| 0.37 | 1.3802(19) | 1.3772(11) | 1.3777(13) | 1.3771(9) |
| 0.405 | 1.3774(21) | 1.3759(16) | 1.3777(14) | 1.3771(13) |
| 0.44 | 1.3770(20) | 1.3772(13) | 1.3766(16) | 1.3775(16) |
| 0.47 | 1.3777(10) | 1.3786(11) | 1.3781(13) | 1.3791(11) |
<!-- /S68-10 -->

*Paired comparison* (`strip_ratio.py`). The ratio of the densities in two strips contains the same zeros in numerator and denominator, so that much of the modulation and of the noise cancels. Exponent of the wide strip minus exponent of the narrow one (residual error, units of 1e-4):

<!-- S68-PAIRS -->
| d/R | strips | range of K | sector | K > 300 | K > 3000 | K > 3e4 | log ratio, averages over whole periods, low to high K |
|---|---|---|---|---|---|---|---|
| 6 | 0.6 -> 0.7 | 332-1.15e7 | A2 | +0.0025(14) | +0.0003(12) | +0.0002(16) | 0.209, 0.229, 0.233, 0.235 |
| 6 | 0.6 -> 0.7 | 332-1.15e7 | E | +0.0025(10) | +0.0024(12) | +0.0014(16) | 0.210, 0.218, 0.231, 0.237 |
| 6 | 0.6 -> 0.7 | 332-4.85e6 | T1 | +0.0039(12) | +0.0021(13) | +0.0014(22) | 0.198, 0.221, 0.229, 0.234 |
| 6 | 0.6 -> 0.7 | 332-4.85e6 | T2 | +0.0027(13) | +0.0026(15) | +0.0014(23) | 0.208, 0.218, 0.230, 0.232 |
| 6 | 0.7 -> 0.95 | 332-1.15e7 | A2 | -0.0061(10) | -0.0050(13) | -0.0042(20) | 0.425, 0.409, 0.391, 0.389 |
| 6 | 0.7 -> 0.95 | 332-1.15e6 | E | -0.0061(15) | -0.0068(26) | -0.0063(51) | 0.421, 0.408, 0.393 |
| 8 | 0.48 -> 0.56 | 332-1.15e7 | A2 | -0.0001(20) | +0.0046(23) | +0.0038(30) | 0.214, 0.219, 0.230 |
| 8 | 0.48 -> 0.56 | 332-1.15e7 | E | +0.0021(12) | +0.0052(17) | +0.0046(26) | 0.207, 0.213, 0.228 |
| 8 | 0.48 -> 0.56 | 332-1.15e7 | T1 | +0.0019(14) | +0.0050(18) | +0.0046(27) | 0.207, 0.212, 0.228 |
| 8 | 0.48 -> 0.56 | 332-1.15e7 | T2 | +0.0049(13) | +0.0067(16) | +0.0052(24) | 0.198, 0.212, 0.223 |
| 8 | 0.44 -> 0.56 | 332-1.15e7 | A2 | +0.0012(19) | +0.0027(19) | +0.0056(31) | 0.358, 0.354, 0.373 |
| 8 | 0.44 -> 0.56 | 332-1.15e7 | E | +0.0040(14) | +0.0072(19) | +0.0100(32) | 0.336, 0.348, 0.369 |
| 8 | 0.44 -> 0.56 | 332-1.15e7 | T1 | +0.0042(14) | +0.0061(19) | +0.0094(32) | 0.338, 0.348, 0.369 |
| 8 | 0.44 -> 0.56 | 332-1.15e7 | T2 | +0.0061(15) | +0.0089(20) | +0.0100(34) | 0.333, 0.347, 0.369 |
| 8 | 0.48 -> 0.56 | 332-1.15e8 | A2 | -0.0001(14) | +0.0029(15) | +0.0027(17) | 0.210, 0.214, 0.227, 0.229 |
| 8 | 0.44 -> 0.56 | 332-1.15e8 | A2 | +0.0020(13) | +0.0033(13) | +0.0053(18) | 0.359, 0.355, 0.369, 0.379 |
| 10 | 0.405 -> 0.47 | 332-1.15e7 | A2 | -0.0004(21) | +0.0012(22) | -0.0005(29) | 0.202, 0.208, 0.208 |
| 10 | 0.405 -> 0.47 | 332-1.15e7 | E | +0.0031(15) | +0.0027(15) | +0.0007(24) | 0.192, 0.203, 0.207 |
| 10 | 0.405 -> 0.47 | 332-1.15e7 | T1 | -0.0015(14) | +0.0022(17) | +0.0017(27) | 0.195, 0.198, 0.205 |
| 10 | 0.405 -> 0.47 | 332-1.15e7 | T2 | +0.0017(12) | +0.0042(17) | +0.0021(28) | 0.184, 0.196, 0.206 |
| 10 | 0.37 -> 0.47 | 332-1.15e7 | A2 | -0.0065(27) | -0.0013(26) | +0.0017(37) | 0.349, 0.338, 0.344 |
| 10 | 0.37 -> 0.47 | 332-1.15e7 | E | +0.0008(16) | +0.0019(20) | +0.0027(34) | 0.331, 0.333, 0.343 |
| 10 | 0.37 -> 0.47 | 332-1.15e7 | T1 | -0.0026(18) | +0.0012(24) | +0.0036(37) | 0.333, 0.327, 0.340 |
| 10 | 0.37 -> 0.47 | 332-1.15e7 | T2 | +0.0019(15) | +0.0029(22) | +0.0027(36) | 0.327, 0.332, 0.342 |
| 10 | 0.405 -> 0.47 | 332-1.15e8 | A2 | +0.0004(15) | +0.0018(14) | +0.0013(16) | 0.202, 0.208, 0.208, 0.214 |
| 10 | 0.37 -> 0.47 | 332-1.15e8 | A2 | -0.0032(20) | +0.0018(18) | +0.0047(23) | 0.354, 0.337, 0.346, 0.363 |
<!-- /S68-PAIRS -->

*The same question without a fit* (`strip_steps.py`). The positions K_m of the steps of the density (section 6.9) give a sharper test. If two strips C and C0 have the same exponent, the distance ln K_m(C) - ln K_m(C0) of their steps is the same at every level m. A difference of 0.001 between the exponents would change it by about 0.005, 0.006 and 0.008 per level at d/R = 6, 8 and 10. The table gives this distance in units of 1e-3, as a mean over the sectors with the standard error from their scatter (*: one sector only):

<!-- S68-STEPS -->
| d/R | strips C, C0 | sectors | step 2 to 3 | 3 to 4 | 4 to 5 | 5 to 6 | 6 to 7 | difference of the exponents that follows |
|---|---|---|---|---|---|---|---|---|
| 6 | 0.5, 0.65 | A2, E, T1, T2 | . | +972(12) | +968(5) | +984(3) | . | -0.0022(12) |
| 6 | 0.55, 0.65 | A2, E, T1, T2 | . | +485(18) | +494(10) | +504(3) | +536(5) | -0.0045(14) |
| 6 | 0.6, 0.65 | A2, E, T1, T2 | . | +202(8) | +211(6) | +217(3) | +234(3) | -0.0024(5) |
| 6 | 0.7, 0.65 | A2, E, T1, T2 | . | -231(12) | -256(3) | -272(3) | -261(3) | +0.0008(12) |
| 6 | 0.75, 0.65 | A2, E | . | -461(23) | -484(8) | -480(3) | -463(10)* | -0.0010(14) |
| 6 | 0.8, 0.65 | A2, E | . | -640(29) | -655(9) | -645(3) | -629(10)* | -0.0021(12) |
| 6 | 0.875, 0.65 | A2, E | . | -877(31) | -892(6) | -884(3) | -853(10)* | -0.0028(15) |
| 6 | 0.95, 0.65 | A2, E | . | -1137(13) | -1137(4) | -1123(3) | -1086(10)* | -0.0033(13) |
| 8 | 0.4, 0.52 | A2, E, T1, T2 | +1106(13) | +1141(17) | +1115(9) | +1121(6) | . | -0.0004(8) |
| 8 | 0.44, 0.52 | A2, E, T1, T2 | +591(24) | +582(15) | +569(12) | +589(5) | . | -0.0006(9) |
| 8 | 0.48, 0.52 | A2, E, T1, T2 | +263(18) | +257(7) | +250(9) | +262(3) | . | -0.0003(5) |
| 8 | 0.56, 0.52 | A2, E, T1, T2 | -206(11) | -222(4) | -257(3) | -265(3) | . | +0.0032(8) |
| 10 | 0.335, 0.44 | A2, E, T1, T2 | +1257(25) | +1301(18) | +1285(18) | . | . | -0.0013(25) |
| 10 | 0.37, 0.44 | A2, E, T1, T2 | +694(28) | +661(9) | +641(3) | +658(3) | . | -0.0009(12) |
| 10 | 0.405, 0.44 | A2, E, T1, T2 | +326(14) | +287(7) | +294(6) | +299(3) | . | -0.0002(7) |
| 10 | 0.47, 0.44 | A2, E, T1, T2 | -205(8) | -223(6) | -237(4) | -246(3) | . | +0.0016(3) |
<!-- /S68-STEPS -->

The distances are large, up to a factor 3.7 in K, but they hardly change from level to level. The differences of the exponents that follow are at most 0.0045 at d/R = 6, 0.0032 at 8 and 0.0016 at 10. Most of them are not significant; four of the 16 exceed three standard errors (C = 0.55 and 0.60 at d/R = 6, 0.56 at 8, 0.47 at 10). In the last two of these the change per level becomes smaller with m. (In A2 at d/R = 8 the additional decade does not continue this trend: for C = 0.56 the distances are -226, -218, -247, -258, -275, `strip_steps.py 8 .. --irr A2 --kmax 1.2e8`.) The strip C = 0.95 at d/R = 6 differs from C = 0.65 by -0.0033(13).

*What follows.* In every strip of the first tables the exponent lies within 0.006 of 1 + d_H at d/R = 6, within 0.004 at 8 and within 0.003 at 10. Some of the differences between the strips are significant.
* *d/R = 6.* The strip C = 0.95 gives an exponent that is lower by 0.006 than the strip C = 0.70. For A2 and E this is more than the quoted error 0.003; an error that covers all strips would be 0.006. The difference becomes smaller with K. In A2, where the wide list reaches K = 1.15e7, it is 0.0061(10) for K > 300, 0.0050(13) for K > 3000 and 0.0042(20) for K > 3e4. From the third to the fourth period the density ratio changes only by 0.2 %, which corresponds to 0.001 in the exponent.
* *d/R = 8.* Wider strips give higher exponents, by 0.005 to 0.007 between 0.48 and 0.56 for K > 3000. Here the difference grows with the lower end of the range: between C = 0.44 and 0.56 it is 0.006 to 0.010 for K > 3e4. This is the least favourable comparison. (Ranges that begin at K = 3e5 contain only 1.3 to 1.6 periods and are not in the table. They give larger differences at d/R = 8, +0.006 to +0.011 between C = 0.48 and 0.56 and +0.017 to +0.019 between 0.44 and 0.56, with residual errors of 0.005 to 0.007. Review 7 found that the errors of such short fits are too small by a factor of 2 to 4.)
* *d/R = 10.* Nearly all differences are below 0.004 and not significant.

For A2 the additional decade gives a longer range (`strip_scan.py d .. 1.2e8 --ext --irr A2`, `strip_ratio.py`):

| d/R | exponent in the strip C | growth of the density ratio of two strips in the last period (in the period before) |
|---|---|---|
| 8 | 1.4113 (C = 0.40), 1.4128 (0.44), 1.4135 (0.48), 1.4145 (0.52), 1.4163 (0.56) | 0.48 -> 0.56: 0.1 % (1.3 %); 0.44 -> 0.56: 1.0 % (1.4 %) |
| 10 | 1.3790 (C = 0.335), 1.3787 (0.37), 1.3779 (0.405), 1.3776 (0.44), 1.3786 (0.47) | 0.405 -> 0.47: 0.6 % (0.0 %); 0.37 -> 0.47: 1.7 % (0.9 %) |

At d/R = 8 the exponents still rise with C. A growth of 1 % per period corresponds to a difference of 0.004 between the exponents. In the lists to K = 1.15e7 the density ratio of two strips grows by 1 to 2 % in the last period at d/R = 8 and by up to 1.3 % at 10. So this ratio has not reached its limit.
The dependence on C is not the same at the three distances. At d/R = 6 the exponent is largest at C = 0.70 and smaller in narrower and in wider strips; at 8 it is largest in the widest strip, C = 0.56; at 10 there is no clear trend. That all strips have the same limiting exponent is plausible from the repeating picture, and the data at d/R = 6 point to it, but it is not shown.

### 6.9 The exponents without a fit
On the stretches of section 5, test 4, the density is given by an integer: (rho_α - b_α)/dim α = 3^m <l>/(12 pi). From one such level to the next it grows by the factor 3. The exponent then follows from the positions K_m of the steps alone: if M periods lie between the first and the last step, 3^M = (K_last/K_first)^s. `absolute_count.py` defines the position of a step by equal areas in the plane of ln K and m. No least-squares fit, no form of the modulation and no period enter; the constant b_α has its predicted value. Growth exponents 1 + s:

<!-- S69-STEPS -->
| d/R | strip | A2 | E | T1 | T2 |
|---|---|---|---|---|---|
| 6 | 0.6 | 1.4716 | 1.4708 | 1.4708 | 1.4708 |
| 6 | 0.65 | 1.4723 | 1.4728 | 1.4731 | 1.4739 |
| 6 | 0.7 | 1.4761 | 1.4742 | 1.4756 | 1.4742 |
| 6 | mean (prediction 1.4726) | 1.4733 | 1.4726 | 1.4732 | 1.4730 |
| 6 | mean, steps at the level m + 1/2 | 1.4710 | 1.4712 | 1.4699 | 1.4723 |
| 8 | 0.48 | 1.4149 | 1.4115 | 1.4137 | 1.4119 |
| 8 | 0.52 | 1.4132 | 1.4130 | 1.4125 | 1.4129 |
| 8 | 0.56 | 1.4149 | 1.4167 | 1.4168 | 1.4156 |
| 8 | mean (prediction 1.4140) | 1.4143 | 1.4137 | 1.4143 | 1.4135 |
| 8 | mean, steps at the level m + 1/2 | 1.4102 | 1.4142 | 1.4119 | 1.4110 |
| 10 | 0.405 | 1.3795 | 1.3769 | 1.3795 | 1.3783 |
| 10 | 0.44 | 1.3773 | 1.3773 | 1.3775 | 1.3775 |
| 10 | 0.47 | 1.3782 | 1.3798 | 1.3794 | 1.3793 |
| 10 | mean (prediction 1.3788) | 1.3784 | 1.3780 | 1.3788 | 1.3783 |
| 10 | mean, steps at the level m + 1/2 | 1.3787 | 1.3783 | 1.3753 | 1.3768 |
<!-- /S69-STEPS -->

The mean over the three strips agrees with 1 + d_H within 0.0007 at d/R = 6, 0.0005 at 8 and 0.0008 at 10, in every sector. This is closer than the method can claim. Single strips deviate by up to 0.004, 0.003 and 0.002, and nearly in the same way in all four sectors. These deviations are therefore not noise but an effect of the strip in a finite range of K (section 6.8): at d/R = 6 the exponent rises from 1.471 at C = 0.60 to 1.475 at C = 0.70 and crosses the prediction near C = 0.65. The definition of the step matters too. If it is the K at which the density crosses the level m + 1/2, the means lie between 1.4699 and 1.4723, 1.4102 and 1.4142, 1.3753 and 1.3787. The error of the exponents in this section is therefore about 0.003. (Reviews 7 and 8 obtained the means of the first definition with programs of their own, equal within 0.0012 and 0.0003.)
For A2 the additional decade gives one more step in each strip (none at d/R = 10, C = 0.405): up to K = 1.15e8 the exponents of the three strips are 1.4147, 1.4137, 1.4156 (mean 1.4147) at d/R = 8 and 1.3795, 1.3782, 1.3790 (mean 1.3789) at 10. With the second definition of a step (level m + 1/2) they are 1.4192, 1.4050, 1.4096 (mean 1.4113) and 1.3799, 1.3834, 1.3735 (mean 1.3789).
In the wide strips at d/R = 6 the same evaluation gives 1.4735, 1.4727 and 1.4698 for A2 (K <= 1.15e7) and 1.4692, 1.4691 and 1.4688 for E (K <= 1.15e6) at C = 0.80, 0.875 and 0.95.
Strictly, the steps do not measure the dimension. If all words of a level have equal weight, their positions grow by exp(lambda) from level to level, where lambda is the mean logarithm of the contraction per reflection, and the exponent that follows is ln 3/lambda. The dimension is the zero of the pressure, which cannot be smaller. At the distances used here the two differ by less than 0.0002 (`mean_contraction.py`: 0.0002, 0.0001 and 0.0001 at d/R = 6, 8, 10), because all words contract at nearly the same rate.

*The sectors grow in step.* The steps lie at the same K in all four sectors:

<!-- S69-POS -->
| d/R | strip | K of the steps: mean of the four sectors (largest/smallest - 1) | ratio of neighbouring steps, 3^(1/D_H) |
|---|---|---|---|
| 6 | 0.6 | 2236 (1.7 %), 2.33e4 (2.0 %), 2.39e5 (0.8 %), 2.45e6 (0.4 %) | 10.41, 10.27, 10.25; 10.22 |
| 6 | 0.65 | 1826 (2.7 %), 1.88e4 (0.7 %), 1.92e5 (0.3 %), 1.94e6 (0.5 %) | 10.32, 10.22, 10.08; 10.22 |
| 6 | 0.7 | 1449 (3.0 %), 1.46e4 (0.3 %), 1.47e5 (0.3 %), 1.49e6 (0.3 %) | 10.06, 10.05, 10.19; 10.22 |
| 8 | 0.48 | 363 (6.4 %), 5131 (1.6 %), 7.38e4 (2.1 %), 1.06e6 (0.7 %) | 14.12, 14.38, 14.40; 14.21 |
| 8 | 0.52 | 279 (1.5 %), 3969 (1.6 %), 5.75e4 (2.2 %), 8.18e5 (1.3 %) | 14.21, 14.48, 14.23; 14.21 |
| 8 | 0.56 | 227 (4.0 %), 3180 (1.9 %), 4.45e4 (0.8 %), 6.27e5 (0.5 %) | 13.99, 13.98, 14.11; 14.21 |
| 10 | 0.405 | 539 (6.2 %), 9506 (1.8 %), 1.78e5 (1.2 %), 3.26e6 (0.2 %) | 17.64, 18.67, 18.34; 18.18 |
| 10 | 0.44 | 389 (0.2 %), 7138 (1.0 %), 1.32e5 (1.6 %), 2.41e6 (0.4 %) | 18.35, 18.53, 18.25; 18.18 |
| 10 | 0.47 | 317 (3.7 %), 5712 (3.1 %), 1.04e5 (1.9 %), 1.89e6 (0.5 %) | 18.02, 18.27, 18.08; 18.18 |
<!-- /S69-POS -->

From K = 1e4 on the positions in the four sectors differ by at most 2.2 %, and in the highest period by at most 1.3 %. For comparison: a difference of 0.005 between two exponents would shift their steps against each other by 7 to 12 % over three periods. The ratio of neighbouring steps is the factor 3^(1/D_H) within a few per cent.

This is also the simplest description of the growth. Whenever K grows by the factor 3^(1/d_H), that is 10.2, 14.2 or 18.2, waves of this length resolve one more bounce, and the number of resonances per unit of k grows by the factor 3 in every sector.

## 7. Relation to the sources
*Opened (arXiv source):*
* **arXiv:1008.0718v1**, the posing paper (doi:10.1103/PhysRevE.82.046201; the publisher's page answered HTTP 403, so everything said here refers to the arXiv version). Its fits are confirmed: the A1 and A2 exponents of its Figs. 6 to 8 (d/R = 6, 8, 10) are reproduced (section 3.3). Its comparison value 1.2354 is not 1 + (Hausdorff dimension), section 2.1. The good agreement of its A1 fits with 1.2354 is a coincidence of the range (section 0, item 3).
* **arXiv:1105.3128** (Nonnenmacher, Sjostrand, Zworski): Theorem 1 is the upper bound used in 2.4. It does not treat symmetry sectors and gives no lower bound. The introduction mentions the posing paper, finds "a reasonable agreement" with the fractal Weyl law, and warns that counting with the zeta function has no rigorous justification (section 4.4).
* **arXiv:2201.00683**: Theorem 3 (Dirichlet, analytic boundaries): infinitely many resonances in some strip; for every delta < 1 their number in a sufficiently wide strip (width depending on delta) is not O(r^delta). No sectors, no fractal exponent.
* **arXiv:2308.12783** (Schmidt, Ketzmerick): three-disk billiard in the plane. It confirms the fractal Weyl law with *exact* resonances up to ka = 1e5, from the density of resonances in intervals as here: exponent 0.85 of the density against a partial box-counting dimension of 0.84. It is the closest precedent for section 6. It works in one nontrivial sector, the antisymmetric representation A2 of C3v, and does not compare sectors.
* **arXiv:nlin/0209032** (Main, Wunner, Atilgan, Taylor, Dando): direct predecessor of section 4. It compares exact and semiclassical A1 resonances of the four-sphere system at d/R = 6 for Re k < 50, notes the misprint in the matrix of the next paper and explains exact poles without semiclassical partner by diffraction. Its table of periodic orbits is used in 3.3, its figure 1a in 4.2. It has no counting function and no other sector than A1.
* **arXiv:chao-dyn/9701018** (Henseler, Wirzba, Guhr): exact quantization of N spheres, with the A1 resonances of the four-sphere system at d/R = 6 and the reduced matrix for A1 and A2. Used as a check of the exact spectra in 4.2. It has no counting function and no spectra for A2, E, T1, T2.
* **arXiv:chao-dyn/9509015** (Vattay, Rosenqvist, Phys. Rev. Lett. 76, 335) and **arXiv:nlin/0203009** (Weibert, Main, Wunner, Eur. Phys. J. D 19, 379), read in part: corrections of higher order in 1/k to the Gutzwiller-Voros zeta function for discs in the plane, orbit by orbit, applied in both papers to the resonances of three discs. The second paper reports an unexplained disagreement of about 20 % with the exact spectrum for one orbit. Section 4.4 does the same to first order for spheres, with an operator instead of single orbits, in every symmetry sector, and compares it with the exact spectrum pole by pole. Both papers cite an earlier calculation of this kind, which I have not opened.
* **arXiv:2301.11077** (Vacossin): improved fractal Weyl upper bound for obstacles in the plane, in the band 0 <= gamma < gamma_cl/2 only. The strips used here have C > gamma_0/2 (0.425 at d/R = 6), where no improvement over arXiv:1105.3128 is claimed.
* **arXiv:2512.03773**: counter-examples to the fractal Weyl law for specially built operators with non-recurrent trapped sets; not obstacles.

*Abstract only:*
* **arXiv:nlin/0208019** (Lu, Sridhar, Zworski, Phys. Rev. Lett. 91, 154101): first numerical test of the fractal Weyl law, n disks in the plane.
* **arXiv:chao-dyn/9712015** (Wirzba, Phys. Rep. 309, 1): exact determinants against the Gutzwiller-Voros zeta function for n disks (section 4.4).
* **arXiv:chao-dyn/9406005** (Vattay): the systematic short-wave expansion around periodic orbits behind the first entry of section 4.4.
* **arXiv:1407.6134** (Borthwick, Weich): factorization of dynamical zeta functions of symmetric systems by irreducible representations (section 3.1).
* **arXiv:1712.07353** (Barany, Hochman, Rapaport): Hausdorff dimension of planar self-affine sets (section 2.3).

## 8. Status of the statements
**Proved** (theorem 2.2, the ball-arithmetic computation of 2.3 and the cited theorem of Nonnenmacher, Sjostrand and Zworski): 0.46121 <= dim_H <= upper box dimension <= 0.48254 at d/R = 6; the number of exact resonances in every sector is O(K^1.4826).
**Proved inequalities with constants evaluated in floating point**: s_2 <= dim_H <= upper box dimension <= s_1 (proposition in 2.2), s_2 = 0.46989, s_1 = 0.47256 at d/R = 6 (convergence 1e-6, two independent codes, no enclosure); the number of exact resonances in every sector is O(K^(1+s)) for every s > s_1.
**Numerically supported**: the growth exponents of the semiclassical counts in section 6 and their equality in all sectors, for the strips and the range of K given there; the one-to-one correspondence of exact and semiclassical resonances up to a shift of about 0.18/k at d/R = 6, 0.12/k at 8 and 0.09/k at 10 (checked for k <= 200 and in windows near k = 500 and k = 1000); the formula of section 5, test 4, for the number of zeros at those K where no band crosses the lower edge of the strip (345 stretches, 1.1 million zeros, no stretch differs by more than 4); the integers in the spectrum of L_k on which it rests, and the sum of the phase velocities of these eigenvalues, which gives the same density within 4e-3, 1.4e-4 and 1e-5 at m = 2, 3 and 4 (section 5, test 5).
**Numerically supported, to first order**: that this correspondence continues to larger k. The correction of relative order 1/k, computed with the true operator, predicts every tested exact pole up to O(1/k^2). In samples of 6 to 30 zeros per sector (up to k = 1.15e7 in A2 and 1.15e6 in E, T1 and T2; strips C = 0.70, 0.56, 0.47) it does not grow with k, and it changes no number of zeros in the tested windows (section 4.4). The additional decade of A2, K = 1.2e7 to 1.15e8, lies above the range of these samples.
**Assumed**: that the first correction and everything beyond it (higher orders and diffraction) together change det(1 - L_k) by a relative amount below 1 on the boundaries of the counting regions, where a boundary may be moved by up to 0.25/k. Then exact and semiclassical counts are equal by Rouche's theorem, up to this displacement of the boundary, and the exponents of section 6 are those of the exact resonances.
**Expected, not shown**: d_H = s_1 = 0.4726 (the upper end of the interval).
**Heuristic**: the derivation of the sector constant and of the leading term in section 5, and the log-periodic form of the modulation. The quoted errors are the total errors of fits in which the constant is free.
**Not shown**: a lower bound for any sector; anything about the limit K -> infinity beyond the computed range; that all strips have the same limiting exponent (at d/R = 6 the difference between C = 0.95 and 0.70 becomes smaller with K, at d/R = 8 the one between 0.44 and 0.56 does not); strips outside the tested ranges (d/R = 6: 0.5 <= C <= 0.95 for A2 and E, where C > 0.70 was tested for K <= 1.15e7 in A2 and K <= 1.15e6 in E, and 0.5 <= C <= 0.70 for T1 and T2; d/R = 8: 0.40-0.56; d/R = 10: 0.335-0.47), in particular narrow strips near gamma_0/2.

## 9. Reproduction
Programs: `solution/code` (overview in its README.md). Lists: `solution/data`. Raw output of every check and analysis: `solution/data/out`. Python 3.12 with numpy, scipy, numba, python-flint, mpmath.
All commands are run from `solution/code`.

**0. Short test of the whole chain** (d/R = 6; about 2 min with 8 cores). In a fresh copy of the folder `solution/` these commands gave the stored results: the outputs are identical apart from the run times, the poles and zeros agree one to one (largest difference 3e-15).

    python3 dimension_bounds.py 6                                      # s_1, s_2 from words: ../data/out/s2_bounds_d6.txt
    python3 dimension_direct.py 6 9 11                                 # second determination, from the regions themselves: s2_direct_d6.txt
    python3 run_exact.py 6 A2 0 60 exact_A2.npz --np 3                 # exact poles: the 31 poles with k <= 60 in ../data/exact_d6_A2_0_200.npz
    python3 run_windows.py 6 A2 semi_A2.npz --full 0 200 --np 2        # semiclassical zeros: the 214 zeros with k <= 201 in ../data/d6_A2_full_1e4.npz
    python3 exact_vs_sc.py 6                                           # exact against semiclassical, stored lists: s4_exact_vs_semiclassical_d6.txt
    python3 final_exponents.py 6 1.2e7 --ext --irr A2,E,T1,T2          # the exponents: s6_ext_d6.txt

**1. From the stored lists** (all numbers of sections 2-6; about 510 runs. Their run times add up to 27 h, so count on about 4 h with 8 processes. Seven of them take 50 min to 2.6 h each and make up one half of this time; they are the samples at large k in 4.4, the rigorous dimension in 2.3 and two audits in 6.4):

    python3 run_all_checks.py --np 8 --force          # writes ../data/out/<name>.txt ; --list shows the commands ; --only '^s6_ext' a part of them (regular expression)
    python3 make_tables.py 6 main                     # tables of this text from these outputs (main, free, wide, ext, ...)
    python3 make_figures.py 6,8,10 ../figures

The names start with the section: s2 dimension, s3 semiclassical spectra, s4 exact spectra, s5 sector correction, s6 exponents and convergence.

**2. Semiclassical lists** (wall times with 14 processes: at d/R = 6 between 2 and 11 min for a complete list and between 10 min (A2) and 1 h (T1, T2) for the windows). For every sector, here A2:

    # d/R = 6 (C = 0.7 is the default)
    python3 run_windows.py 6 A2 ../data/d6_A2_full_1e4.npz --full 0 10000 --np 14                                                  # complete list, k <= 1e4
    python3 run_windows.py 6 A2 ../data/d6_A2_log_4_6.npz --log 1.15e4 1.15e6 24 1500 --np 14                                      # windows
    # d/R = 8; the same for d/R = 10 with --C 0.47
    python3 run_windows.py 8 A2 ../data/d8_A2_full_1e4.npz --full 0 10000 --C 0.56 --np 14
    python3 run_windows.py 8 A2 ../data/d8_A2_log_4_5.npz --log 1.15e4 1.15e5 24 1500 --dens 0.16 --C 0.56 --mqn 3,1,4 --np 14
    python3 run_windows.py 8 A2 ../data/d8_A2_log_5_6.npz --log 1.265726e5 1.15e6 24 1500 --dens 0.16 --C 0.56 --mqn 4,1,4 --np 14
    # wider strip at d/R = 6 (A2 and E; the last line for A2 only)
    python3 run_windows.py 6 A2 ../data/wide/d6_A2_full_1e4.npz --full 0 10000 --C 0.95 --np 14
    python3 run_windows.py 6 A2 ../data/wide/d6_A2_log_4_6.npz --log 1.15e4 1.15e6 24 1500 --C 0.95 --np 14
    python3 run_windows.py 6 A2 ../data/wide/d6_A2_ext_6_7.npz --log 1.265726e6 1.15e7 24 1300 --C 0.95 --dens 0.33 --half 1.0 --nwmin 1 --mqn 6,1,4 --np 13
    python3 run_windows.py 6 A1 ../data/wide/d6_A1_0_60.npz --full 0 60 --C 0.95 --np 2                                             # A1, only for section 4.2
    # larger K (--dens and --half only set the size of the windows: --half 0.5 for A2, 0.25 for E, T1, T2; at d/R = 10 --dens 0.08, --half 0.75, 0.5, 0.25, 0.25)
    python3 run_windows.py 8 A2 ../data/d8_A2_ext_6_7.npz --log 1.265726e6 1.15e7 24 1500 --dens 0.14 --C 0.56 --half 0.5 --mqn 5,1,4 --np 14
    python3 run_windows.py 6 A2 ../data/d6_A2_ext_6_7.npz --log 1.265726e6 1.15e7 24 1000 --half 0.5 --mqn 6,1,4 --np 14
    python3 run_windows.py 6 E ../data/d6_E_ext_6_7.npz --log 1.265726e6 1.15e7 24 800 --half 0.5 --nwmin 1 --mqn 6,1,4 --np 8
    python3 run_windows.py 6 E ../data/d6_E_ext_6_7.npz --repair --mqn 6,1,4                                                       # the window that failed (appendix A)
    # one more decade for A2 at d/R = 8 and 10
    python3 run_windows.py 8 A2 ../data/d8_A2_far_7_8.npz --log 1.265726e7 1.15e8 24 1200 --dens 0.14 --C 0.56 --half 0.5 --mqn 6,1,4 --np 10
    python3 run_windows.py 10 A2 ../data/d10_A2_far_7_8.npz --log 1.265726e7 1.15e8 24 1200 --dens 0.08 --C 0.47 --half 0.5 --mqn 6,1,4 --np 8
    # E at five of these points, only for the comparison with A2 in section 6.6
    python3 run_windows.py 8 E ../data/check/d8_E_far_five_points.npz --log 1.265726e7 1.15e8 24 1200 --dens 0.14 --C 0.56 --half 0.25 --nwmin 3 --mqn 6,1,4 --from 7e7 --to 1.06e8 --np 5
    # T1 and T2 at d/R = 6 to K = 4.85e6
    python3 run_windows.py 6 T1 ../data/d6_T1_ext_61_67.npz --log 1.265726e6 4.849233e6 24 700 --half 1.25 --nwmin 1 --mqn 5,1,4 --np 5
    python3 run_windows.py 6 T2 ../data/d6_T2_ext_61_65.npz --log 1.265726e6 4.849233e6 24 700 --half 1.25 --nwmin 1 --mqn 5,1,4 --to 3.2e6 --np 5
    python3 run_windows.py 6 T2 ../data/d6_T2_ext_65_67.npz --log 1.265726e6 4.849233e6 24 900 --half 0.5 --nwmin 1 --mqn 5,1,4 --from 3.2e6 --np 5
    # second determination of a list with other windows, for the search for lost zeros (section 3.2)
    python3 run_windows.py 8 A2 ../data/second/d8_A2_full_1e4.npz --full 0 10000 --C 0.56 --half 1.1 --np 13                        # other lists: same command as above with --half 1.1
    python3 run_windows.py 8 A2 ../data/second/d8_A2_ext_6_7.npz --log 1.265726e6 1.15e7 24 1500 --dens 0.14 --C 0.56 --half 0.6 --mqn 5,1,4 --np 12   # E, T1: --half 0.3

The driver compares the number of zeros in every window with the winding number of the reduced determinant (section 3.2) and prints the number of failed windows (`list_summary.py` lists all windows; none of the stored lists contains a failed one).

**3. Exact lists** (k <= 200: between 5 min (A2) and 40 min (T2) with 6 processes):

    python3 run_exact.py 6 A2 0 200 ../data/exact_d6_A2_0_200.npz --np 8                                                           # the same for E, T1, T2; A1 to 60
    python3 run_exact.py 6 T2 500 502 ../data/exact_d6_T2_500.npz --np 2                                                           # A2: 500 504
    python3 run_exact.py 8 T2 500 502 ../data/exact_d8_T2_500.npz --C 0.56 --np 2 --thr 3 --r 40                                   # d/R = 10: --C 0.47
    python3 sc_ref.py T2 500 502 4,1,5 6                                                                                          # semiclassical reference there (last argument: d)
    python3 run_exact.py 8 A2 0 200 ../data/exact_d8_A2_0_200.npz --C 0.56 --np 6                                                  # d/R = 10: --C 0.47
    # windows near k = 1000 (A2 to 1003, E to 1001.5, T1 and T2 to 1001; 4 to 34 min each; up to 9 GB for every process in T1 and T2 at d/R = 6)
    python3 run_exact.py 6 A2 1000 1003 ../data/k1000/exact_d6_A2_1000.npz --np 6 --thr 2 --r 24 --rp 24 --s 4 --stall 1e-7
    python3 run_exact.py 6 E 1000 1001.5 ../data/k1000/exact_d6_E_1000.npz --np 3 --thr 2 --r 38 --rp 30 --s 4 --stall 1e-7
    python3 run_exact.py 6 T2 1000 1001 ../data/k1000/exact_d6_T2_1000.npz --np 2 --thr 4 --r 58 --s 4 --stall 1e-7 --nopolish      # T1: --r 54
    python3 polish_poles.py ../data/k1000/exact_d6_T2_1000.npz 0.6                                                                 # T1 in the same way
    python3 run_exact.py 8 A2 1000 1003 ../data/k1000/exact_d8_A2_1000.npz --np 6 --C 0.56 --r 18 --rp 16 --s 4 --stall 1e-7        # d/R = 10: --C 0.47 --r 16 --rp 14
    python3 run_exact.py 8 T2 1000 1001 ../data/k1000/exact_d8_T2_1000.npz --np 2 --thr 3 --C 0.56 --r 48 --s 4 --stall 1e-7 --nopolish   # E, T1: --r 32, 46; d/R = 10: --C 0.47, --r 26, 34, 40 (E, T1, T2)
    python3 sc_ref.py T2 1000 1001 4,1,5 6 ../data/k1000                                                                           # semiclassical zeros there
    python3 run_exact.py 6 A1 0 20 ../data/henseler_check_A1_0_20.npz --C 1.45 --np 8                                              # deep strips, only for section 4.2
    python3 run_exact.py 6 A1 0 50 ../data/wide/exact_d6_A1_0_50.npz --C 1.05 --np 2

## Appendix A. Errors found in the lists, and the tests of the root search
*Two refused windows.* The count refused two windows of the first form of the root search. (1) E at d/R = 6, k = 3303826.9: 490 to 493 zeros, depending on the grid of expansion points, winding number 489. (2) T2 at d/R = 6, k = 4849232.5: 748 zeros, winding number 731. The cause was the same. Newton iteration from different expansion points treats the distant eigenvalues approximately. If about 1000 eigenvalues are significant, the positions found for one zero can differ by 1e-4 to 1e-3. This is more than the tolerance of the list, 1e-4, and such zeros were listed twice. The first window was repaired by a rule added for this purpose: pairs closer than 5e-4 are merged if the total then agrees with the winding number. It was used in this window only, for one pair (1.06e-4 apart), and review 7 finds exactly one zero at this place with a program of its own.
For the second window the test of close pairs was introduced (section 3.2); zeros next to the boundary of the window are iterated too. In this window the second, finer grid of expansion points then gives 731 zeros, equal to the winding number. Review 8 iterated them once more with a routine of its own and finds 731 different zeros.

*Tests of the final form.* Sixteen stored windows of all kinds, computed again, gave the same zeros (`test_recompute.py`: 2342 zeros, largest difference of a position 1.5e-4). In a second test the positions of four of the closest real pairs (distances 2.8e-4 to 1.0e-3) received random errors of up to 1e-3 (`test_pairs.py`). With errors of up to 3e-4 both zeros were found in all 480 trials. With errors of up to 1e-3 this failed in 22 of 240 trials, each time with a wrong number of zeros, which the winding number shows. The final form also looks for eigenvalues with |mu| above the threshold outside the invariant subspace, by a power iteration of the deflated operator, and found none. It was used for the lists of A2 with K > 1.2e7 and for the last of the second determinations.
Twelve of the 20 windows of T2 at d/R = 6 with K > 1.2e6 were computed with an intermediate form of the pair test, without the division. Review 8 showed that this form could lose one zero of a real pair and keep a wrong entry, with the right number of zeros, if the position errors exceeded half of the distance of the pair. The numbers of zeros are not affected.

*Joints.* Review 4 found three double entries among the 3.0 million zeros of the first lists (T2 at d/R = 6, k = 2077.5000 and 139322.6807; E at d/R = 8, k = 9514.5000). They are removed, and the comparison of neighbouring windows was introduced after this. The first version of the wide lists for k <= 1e4 contained three errors at joints, which `close_pairs.py` showed and review 7 confirmed with its own operator: two zeros of A2 were listed twice (k = 4977.0000 - 0.9440i and 9020.9995 - 0.9329i) and one zero of E was lost (k = 5124.0002 - 0.9472i). At this depth the positions from neighbouring windows differ by up to 9e-4, more than the comparison then allowed. It now matches the zeros one to one within 2e-3, and these two lists were computed again. In the lists with K > 1.2e6 that were made with the comparison it found no double and no lost zero. In the second determinations the comparison at the joints removed one double entry (T2 at d/R = 8, k = 5464.8000 - 0.5444i) and added one zero that neither of the two windows had listed (T2 at d/R = 6, k = 104479.5212 - 0.6890i). In both places the first list is right. The comparison of the two determinations also found one zero that a first list had lost: T1 at d/R = 6, k = 94927.4812 - 0.6794i, 7.9e-5 from a joint. The full matrix confirms it. With the operators (4,1,4) and (5,1,4) Newton iteration converges 1.2e-4 and 1.3e-4 from this position (`test_one_zero.py`). For 94927.40 < Re k < 94927.56 and Im k > -0.69 the winding number of the full determinant is 13 (`test_count_full.py`), and the first list had 12 zeros there. The zero was added to the list. So seven errors were found in the first versions of the lists, all at joints: two zeros were missing and five were listed twice.
The program that compares two determinations first used the tolerance 2e-3 as well. One zero of A2 at d/R = 6 (k = 1097.9305 - 0.6448i) then appeared as lost and as additional, because its two positions lie 2.3e-3 apart. The full matrix shows that it is one zero, with an error of 1.0e-3 in the first list and 1.3e-3 in the second. The tolerance is 4e-3 since then. One more zero needs it, in T2 at d/R = 6 (k = 101.1753 - 0.6930i, 2.2e-3).
