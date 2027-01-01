# Appendix to solution.md: details, tables and all tests

Physics Commons problem PC-008758. Version of 2027-01-01 06:23 UTC. The result, the reasoning and the limits are in `solution.md`. This file keeps the complete record: derivations, unedited fit outputs, all variations and all tests, including those that failed or did not decide anything. Sections 6 to 9 were written while form (a) was the main form; the conclusions of `solution.md` use form (b2), which contains an additional k^0.5 term.

## 1. The question

For the Kardar-Parisi-Zhang (KPZ) universality class with strong coupling, let alpha(d) be the stationary roughness exponent: the squared width of a surface of linear size L in d transverse dimensions grows as w^2 ~ L^(2 alpha). arXiv:2611.26166 collects the numerical estimates and the conjectured bounds 1/(d+1) <= alpha(d) <= 1/d. The question names three published values above 1/d. They are not the only ones; the full list of published values is in section 11.0.

| d | 1/d | published value | source and method (as quoted in arXiv:2611.26166, Table 1; the d=4 value also read in arXiv:1210.2512) |
|---|---|---|---|
| 4 | 0.2500 | 0.2537(8) | restricted solid-on-solid (RSOS) widths, L <= 128 (three samples at 256), fit w^2 = A L^(2 alpha)(1 + B L^(-omega)) |
| 5 | 0.2000 | 0.232(7) | zero-temperature directed polymer, L <= 32 |
| 6 | 0.1667 | 0.197(8) | zero-temperature directed polymer, L <= 32 |

For the RSOS model at d = 5, footnote [31] of arXiv:cond-mat/0105158 gives chi = 0.205 +- 0.015 and omega = 1.07 +- 0.14 for the stationary RSOS model at d = 5 (L <= 15), from a fit w^2 = A L^(2 chi)(1 + B L^(-omega)). It agrees with 1/5. Its omega lies between 2 alpha = 0.4 (constant in w^2, section 4d) and 2 - 2 alpha = 1.6, as expected for a fit that has one term for both.

The d-mer model, a single-step growth model, gives alpha(4) = 0.245(5) and alpha(5) = 0.22(1) (arXiv:0907.3297; saturated widths for L = 16 to 128 at d = 4 and 8 to 64 at d = 5: "The finite size scaling was done for systems of linear sizes in between Lmax ... and Lmin", with Lmax = 2^8 at d = 4, where no saturation was reached above L = 128, and 2^6 at d = 5). An earlier version of this text said that these sizes are not stated; that was wrong (found by a referee). The value for d = 5 is 2 standard errors above 1/5. Section 11b applies this analysis to the data of this work.

The question is whether these excesses survive when the corrections to scaling are controlled.

## 2. Models and simulations

Growth models on the periodic lattice of L^d sites, all with the same update scheme: one sweep = all even sites, then all odd sites; every site of the active sublattice is attempted with probability p = 1/2 (other values in the variants), all attempts of one half sweep at once.

- **m=1 (RSOS):** an attempt raises h by 1 if |h_i - h_j| <= 1 still holds for all 2d neighbours.
- **m=0 (single step):** |h_i - h_j| = 1 for all neighbours; an attempt at a local minimum raises h by 2.
- **m=2, m=3:** as m=1 with |h_i - h_j| <= 2 or 3.
- **Variants with p = 1/4, 3/4, 7/8** (tags p1, p3, p7).

m=0 and m=1 are the two models of the primary fits. The others are used to limit how much slow corrections differ between models (section 9a).

Code: `src/rsos.c` (bit-sliced, 512 sites per machine vector, 1-3 bits per site, temporal tiles; up to 1.1e11 site updates per second on 16 threads). The start is a flat surface; the first 4.7-5 L^z sweeps (z = 2 - 1/d) are discarded. The slowest mode power decorrelates within 1.9 L^z.

Checks of the simulator: section 12.

## 3. Observable: power of the low modes at fixed integer wave vector

h_n = L^(-d) sum_x h(x) exp(-2 pi i n.x/L), P_n(L) = <|h_n|^2>, averaged over all permutations and signs of the integer vector n (its orbit). The squared width is w^2 = sum_(n != 0) P_n.

In w^2 the short-wavelength modes add a constant C, so w^2 = A L^(2 alpha) + C + ...; for alpha near 0.2 the ratio C/(A L^(2 alpha)) falls only as L^(-0.4) (d=5), which is much slower than any other correction and imitates a larger exponent when it is left out. At fixed n there is no such term: with k = 2 pi |n|/L -> 0,

P_n(L) = A_m L^(2 alpha) S_n [1 + corrections that vanish with L],

where S_n is a universal finite-size function and A_m depends on the model m.

On large lattices (L >= 48 at d=5, L >= 96 at d=4, L >= 24 at d=6) the powers are computed from averages over blocks of (L/M)^d sites. The block form factor is divided out exactly, modes with a component above M/5 (M/4 for blocks of 4 and more) are not used, and the remaining aliasing (0.01-0.02 % for the modes used in the d=5 fit, up to 0.2 % for higher modes) is corrected with full-spectrum structure factors (`src/aliascorr.py`; tested on identical configurations, section 12).

## 4. Corrections to scaling

**4a. A correction exponent that follows from tilt invariance.** Let v(u) be the mean growth velocity of a surface with imposed mean slope u. Slope and velocity are macroscopic, so under coarse graining by a factor b (x = b x', h = b^alpha h', t = b^z t') the function changes only by the change of units:

v_b(u) - v_b(0) = b^(z - alpha) [v(b^(alpha - 1) u) - v(0)].

The u^2 term keeps its coefficient, which gives alpha + z = 2. A u^4 term is multiplied by b^(2 alpha - 2). So a lattice model with an analytic v(u) and non-zero fourth-order coefficients approaches the fixed point with a correction of exponent exactly

omega = 2 - 2 alpha (1.5, 1.6, 1.67 for alpha = 1/4, 1/5, 1/6),

both for the isotropic term |u|^4 and for the cubic term sum_i u_i^4. The same relation says that a slower correction field with exponent omega_x that acts on v(u) would show up as a non-analytic term |u|^(2 + omega_x/(1 - alpha)). This is an argument from scaling, not a rigorous proof; it shows that a correction with omega = 2 - 2 alpha exists, not that no slower one exists.

**Measured exponent (independent of all roughness data), d=5.** v(u) was measured for 11-14 slopes per model on L=16 with relative errors of 0.5-2 x 10^-4 (`src/tilt_omega.py`, data/tilt). Fit: v/v(0) = 1 - a u^2 - [b + c K4(u)] |u|^p + analytic invariants up to order 8 (weak priors); omega = (p - 2)(1 - alpha). Result: omega = 1.55(12) for m=1 and 1.55(31) for m=0; order 10: 1.43(18) and 1.56(32). Expected: 2 - 2 alpha = 1.6. For m=1 the leading power omega = 1.0 is disfavoured by Delta chi^2 = 18 (order 8) or 5 (order 10). The fourth-order term is mostly cubic: b/a = 0.10(9), c/a = 1.30(21) for m=1; b/a = 0.13(18), c/a = 1.30(26) for m=0 (order 8). So the measured exponent is that of the cubic term. A slow isotropic term u^2 |u|^(omega_x/(1-alpha)) next to the analytic series is not needed, but the limit on its amplitude is weak: for omega_x = 1, relative to a, 0.0(0.14) (m=1, order 8), -0.22(0.25) (m=1, order 10), +0.11(0.59) (m=0).

**What this does and does not show.** A correction with exponent 2 - 2 alpha exists if v(u) has a fourth-order term. That it is also the leading *isotropic* correction is an assumption. It is supported by the test at d = 2 (section 10) and agrees with exact results at d = 1, where the first correction beyond a non-random shift of the height is of relative order t^(-2/3) = L^(-1) = L^(-(2 - 2 alpha)) (arXiv:1104.2129, PNG model and exclusion processes).

**A second isotropic source (found at 21:30 UTC, after form (a) and form (b2) had been fixed).** v(u) is not the only macroscopic function of the slope. The strength of the fluctuations depends on the slope as well, and by the same scaling argument its u^2 term can give a correction with the exponent 2 - 2 alpha (power counting: the variance of the slopes on scales above 1/k is proportional to k^(2 - 2 alpha)). It need not do so with a visible amplitude: at d = 1 the single-step model has a response of -1.00 and no such term. In a cubic lattice this term is isotropic, and v(u) does not show it. The table gives the response of the mode powers to an imposed mean slope u (`src/naive_tilt.c`, `src/rsos_tilt.c`; L = 64, 32, 32, 32, 16 for d = 1 to 5; average over the four lowest orbits that are not affected by the ramp), and the amplitude of the isotropic k^(2 - 2 alpha) term where alpha is known (`src/tiltresp.py`). The new program agrees with the production runs at d = 2, L = 32 (seven orbits, chi^2 = 3.1 for m = 1 and 2.5 for m = 0) and with the exact slope variance 1 - u^2 at d = 1, m = 0:

| d | model | d ln P/d u^2 for small slopes | alpha used | amplitude of k^(2 - 2 alpha), no slow term | the same with one slow term b k^q for both models (prior width 0.3) | with one slow term per model (prior width 0.3 each) |
|---|---|---|---|---|---|---|
| 1 | m = 1 | -1.47(0.02) | 1/2 (exact) | -0.220(0.011) | - | - |
| 1 | m = 0 | -1.00(0.03) | 1/2 (exact) | -0.002(0.010) | - | - |
| 2 | m = 1 | -0.86(0.07) | 0.3869(4) | -0.086(0.011) | -0.148(0.060) | -0.264(0.072) |
| 2 | m = 0 | -0.65(0.06) | 0.3869(4) | +0.051(0.011) | -0.011(0.060) | +0.104(0.072) |
| 3 | m = 1 | -0.83(0.03) | 0.3135(15), published | +0.013(0.020) | -0.345(0.060) | -0.343(0.072) |
| 3 | m = 0 | -0.62(0.03) | 0.3135(15), published | +0.093(0.020) | -0.266(0.060) | -0.258(0.067) |
| 4 | m = 1 | -0.91(0.17) | - | - | - | - |
| 4 | m = 0 | -0.26(0.14) | - | - | - | - |
| 5 | m = 1 | -0.41(0.09) | - | - | - | - |
| 5 | m = 0 | -0.52(0.08) | - | - | - | - |

- The powers fall when the surface is tilted, for both models and all dimensions 1 to 5, by an amount of the order of one half to one times u^2 (short runs at d = 4 and 5; at d = 4, m = 0 the effect is 1.9 standard errors). For d = 3 the isotropic part of v(u) would explain only -0.24 (m = 1) and -0.07 (m = 0), by the power counting P ~ (D/lambda)^(2/3). So the argument with v(u) alone, from which the prior of width 0.1 had been derived at 08:55 UTC, is incomplete.
- The size of the resulting amplitude is not known from theory, but it can be measured where alpha is known. At d = 1 (alpha = 1/2 exactly, L = 256) the RSOS model has a clear isotropic k^1 term, -0.220(11), and the single-step model has none, -0.002(10), although its powers respond to the slope as well. But at d = 1 the exponents 2 - 2 alpha and 2 alpha are both 1. So this shows that an isotropic term of size 0.2 occurs, not which operator causes it; it may as well be the continuation of the slow term. At d = 2 the amplitudes are -0.09(1) and +0.05(1) if there is no slow term, -0.15(6) and -0.01(6) with one slow amplitude for both models, and -0.26(7) and +0.10(7) with one slow amplitude per model, as in form (b2). So amplitudes up to about 0.25 occur. A width of 0.1 is the right order of magnitude, but narrow. (The last column of the table and the remark on d = 1 were added after the full review.)
- Consequences for alpha: rows with prior width 0.3 and without prior are given in sections 5 to 7 of the main text. A prior centre of -0.2 instead of 0 in both models raises form (b2) to 0.2653 +- 0.0065 at d = 4 and 0.2094 +- 0.0191 at d = 5, and lowers it to 0.170 +- 0.028 at d = 6 (`src/iwcentre.py`); form (a) changes by -0.003, -0.006 and -0.009 at d = 4, 5 and 6. At d = 4 this variation of (b2) lies 2.4 errors above 1/4, at d = 5 0.5 above 1/5. With this centre for one of the two models only, it lies 1.6 (m = 1) or 1.9 (m = 0) errors above 1/4 at d = 4, and 0.4 or 0.5 above 1/5 at d = 5 (added at 01:08 UTC on 1 January). So at d = 4 the statement "consistent with alpha <= 1/d" holds with a prior centred at zero or without prior, only just with such a negative amplitude in one model, and not if it were known to exist in both.

**4b. Form factor.** The lattice height is not exactly the scaling field; it may differ from it by local terms. A term proportional to the Laplacian of h changes P_n by a factor 1 + r k^2 + ... A term c (grad h)^2 is also allowed, because KPZ has no up-down symmetry; by power counting it would give k^(2 - alpha). But by the growth equation the leading part of (grad h)^2 is proportional to the time derivative of h, and h + c dh/dt is h at a shifted time. Equal-time averages in the stationary state do not change under a time shift: <h_k dh_(-k)/dt> + c.c. = d<|h_k|^2>/dt = 0. So this term does not appear at first order, and the remaining isotropic form factor starts with k^2. These terms are not finite-size corrections of the scaling theory but must be fitted.

**4c. General form.** To first order in the correction couplings g of the omega-multiplet, and with the notation K4(n) = sum_i n_i^4/|n|^4 - 3/(d+2) (cubic harmonic, zero average over directions),

ln P_mn(L) = 2 alpha ln L + A_m + s_n + (i2_m k^2 + i4_m k^4) + (iw_m + cw_m K4(n)) k^omega + c4_m K4(n) k^4 + g_m d_n (16/L)^omega.

s_n is free for every orbit and common to the models. The response of mode n to the correction operator is a universal function e_n L^(-omega), which for large |n| must turn into a function of k and direction; the terms with k^omega are this limit and d_n is the deviation of the low modes from it, treated as an independent Gaussian random effect of width sd, with sd estimated from the data (restricted maximum likelihood). To first order this deviation is proportional to the coupling of the model; g_m is its relative size. In the fits of m = 0 and m = 1 g_m = 1, because the cubic amplitudes of these two models are nearly equal (0.76 and 0.72 at d = 5; with g_m proportional to them alpha changes by 0.0001). In the fits of many models g_m is proportional to the measured cubic amplitude.

**4d. What is known about the constant.** The additive term in w^2 is the "intrinsic width"; arXiv:1603.08457 (Eq. 8) uses w^2 = L^(2 alpha) f(t/L^z) + w_i^2 for ballistic deposition in d=3 and 4 and shows that no KPZ exponent can be read off without it. The d=4 RSOS analysis behind 0.2537(8) (arXiv:1210.2512) fits w^2 = A L^(2 alpha)(1 + B L^(-omega)) without this term and finds omega = 1.11(9), between 2 alpha = 0.5 (the constant) and 2 - 2 alpha = 1.5. The authors state that this fit has "a chi-squared root mean square deviation of 2.05" (chi^2/ndf or its square root; the paper does not say). The table caption calls the quoted error 0.0008 statistical; whether it was enlarged because of the misfit is not stated. The text of the same paper also gives chi = 0.2532(5), omega = 1.14(5), in the discussion of the local slopes, and a figure caption 0.2538; the paper does not say why these numbers differ.

**4e. The growth models used here are zero-temperature directed polymers.** Let t(x,h) be the half sweep in which site x reaches height h. In the RSOS model a site can pass from h to h+1 when all neighbours y have at least the height h+1-m. It is attempted in every second half sweep, a neighbour in the half sweeps between. Therefore the first possible attempt is at max[t(x,h) + 2, max_y t(y,h+1-m) + 1], every attempt succeeds with probability p, and

t(x,h+1) = max[ t(x,h) + 2, max_y t(y,h+1-m) + 1 ] + 2 g(x,h),

with independent geometric numbers g (number of failed attempts). The single-step model obeys the same equation with h+2 in place of h+1 on the left and t(y,h+1) for the neighbours. This is checked in simulations event by event (`src/maxplus_check.py`: d = 1 to 4, m = 0 to 3, p = 1/4, 1/2, 3/4; 45 000 growth events, no deviation).

The recursion only contains maxima and sums. So t(x,h) is the largest total weight of all directed paths that end at (x,h): the ground-state energy (with a minus sign) of a directed polymer in a random medium, with h as the direction of the path. No configuration other than the best path contributes, so the temperature of this polymer is exactly zero.

This matters for the corrections to scaling. In the strong-coupling phase the polymer is governed by a zero-temperature fixed point; temperature is irrelevant there (droplet theory; stated for example in arXiv:cond-mat/0606132, which refers to Fisher and Huse 1991). Energy differences on the scale l grow as l^alpha, so the relative weight of a temperature T falls only as T/l^alpha. This is the slowest correction that is known for this fixed point, and it could act on P_n as an isotropic term with a small power of k (k^(2 alpha) if it enters as (T k^alpha)^2; for the single-step model at d = 1 the effect of evaporation is exactly zero). It is absent in all pure growth models, because their temperature is zero by construction, and it does not matter how the update probabilities or the local rules are chosen.

The argument does not show that no other slow correction exists. It removes the known one. The third referee confirmed the recursion with separate code (d = 1, 2, 3, 5, 228 842 events). A test whether weak evaporation acts like a temperature remained undecided (section 10c). The skewness of block averages gives no significant slow term in the pure models (1.4 standard errors at d = 3, section 10c). If they contain one, it needs another origin.

**4f. An independent estimate of the correction exponents: the zero-temperature polymer on the hierarchical lattice.** On the hierarchical (Migdal-Kadanoff) lattice the zero-temperature polymer has an exact recursion. One step doubles the length; the new energy is the minimum over K parallel branches of the sum of two independent energies,

E' = min_(i=1..K) (E_i1 + E_i2).

The width of the distribution grows by 2^theta per step, with theta = alpha/z. With z = 2 - alpha this gives alpha = 2 theta/(1 + theta). The number of branches K plays the role of the dimension; it can be chosen so that alpha has the value of interest. The fixed distribution was computed on a grid, and the recursion was linearised around it. After the shift and the scale of the energy are removed, the leading eigenvalue e < 1 gives the correction to scaling from the shape of the disorder distribution, omega = -z log2 e (`src/mk_eig.py`). Check: a Monte Carlo population of 10^7 energies, started from a uniform distribution (`src/pool_hier.py`, K = 10), approaches the fixed skewness by factors 0.589, 0.578, 0.579 per step; the eigenvalue is 0.588.

| K | alpha | omega, leading | omega, next | 2 - 2 alpha |
|---|---|---|---|---|
| 1.7 | 0.499 | 0.96 | 1.90 | 1.00 |
| 2.95 | 0.385 | 1.14 | 2.24 | 1.23 |
| 5 | 0.314 | 1.25 | 2.44 | 1.37 |
| 10 | 0.252 | 1.34 | 2.61 | 1.50 |
| 25 | 0.201 | 1.41 | - | 1.60 |

At alpha = 1/2 the exact exponent of the one-dimensional KPZ class is 1 (section 4a); the hierarchical value is 0.96. For the exponents of d = 4 and 5 the leading correction has omega = 1.3 to 1.4, somewhat below 2 - 2 alpha and far from the slow values 0.4 to 1.

Temperature can be added to the same recursion (soft minimum instead of minimum). Starting from the zero-temperature fixed distribution, one step changes the logarithm of the width by -c T^2: a near degeneracy of two branches has a probability proportional to T, and its effect is proportional to T (`src/mk_temp.py`: local exponents 1.97 and 1.93 for K = 8). Since T decreases by the factor 2^theta per step relative to the energies, the correction decays as L^(-2 alpha). This is the slow correction named in section 4e. In this approximation, for alpha between 0.20 and 0.25, the leading correction from the shape of the disorder has omega = 1.3 to 1.4. The lattice does not contain other perturbations: it has no transverse space, so gradient terms, anisotropy and correlated disorder cannot occur, and z = 2 - alpha is put in by hand. So this is a hint and not a limit. At d = 2 (alpha = 0.387) the approximation gives 1.14, while the simulations prefer 1.5 to 1.8 for the second isotropic term (section 10).

For K = 25 the numerical eigenvalue problem also returns negative and complex eigenvalues of larger modulus. They change with the grid (for example -0.62 +- 0.36i with 2048 points, -0.66 and -0.50 +- 0.35i with 4096 points) and vanish when the range of the grid is reduced, so they are artefacts. The real eigenvalue 0.580 is the same on both grids (0.576 on the reduced range). The third referee obtained the same five exponents with a different method.

**4g. The published theoretical estimate of the correction exponent.** The functional (nonperturbative) renormalization group gives the exponent omega of the leading correction to scaling of the KPZ equation at strong coupling (arXiv:1107.2289, Table I and II). It is the only theoretical estimate I found; the authors also write that they know of no other. In the simplest approximation

| d | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| omega, functional renormalization group | 0.817 | 0.70 | 0.63 | 0.54 |
| roughness exponent of the same approximation | 0.50 | 0.33 | 0.17 | 0.075 |
| 2 alpha with the numerical alpha (0.5, 0.387, 0.313, 0.25) | 1.0 | 0.77 | 0.63 | 0.50 |
| 2 - 2 alpha | 1.0 | 1.23 | 1.37 | 1.50 |

With a better approximation the same paper finds omega = 1.0(1) at d = 1. The roughness exponents of this approximation are poor for d >= 2, so the values of omega may be wrong as well. If they are right for the models used here, an isotropic correction k^0.5 to k^0.7 exists, and the error (a) is too small. This is the case covered by the rows with k^0.5 and k^1 in the result tables.

The values are close to 2 alpha, the exponent of temperature in section 4e, if the numerical values of alpha are used. This may be accidental: with the roughness exponents of the approximation itself 2 alpha would be 1.0, 0.66, 0.34 and 0.15, which does not agree with its omega for d = 2 to 4.

**What the simulations say about it.** If the fast terms are limited by the priors of form (a), models with weak evaporation need a term with a small exponent at d = 3, 4 and 5 (sections 9b and 10c). At d = 3 and 4 the exponents 0.2 to 0.3 then fit best; the published omega = 0.63 at d = 3 is worse by 11 and 13 in -2 ln L (m = 0 and 1), omega = 0.54 at d = 4 by about 4 and 6. With free amplitudes of the fast terms the support for a slow term is 3 to 4 standard errors at d = 3, 0 to 3 at d = 4 and none at d = 5 (section 10c). At d = 2 such a term (k^0.7) is not found with the known alpha (section 9g).

## 5. Fit protocol

The protocol was written down in `plan.md` at 08:59 UTC on 2026-12-31, before any data at L >= 48 (d=5), L >= 32 (d=6) or L >= 96 (d=4) had been looked at. The form of the fit was chosen after fits with other forms at d=5, L <= 32, had given values between 0.18 and 0.24 (log.md 07:33, 08:43). So at d=5 the protocol is blind only with respect to L = 48 and 64. Later changes are listed at the end of this section.

- Data: P_n(L) of the models m=0 and m=1 together, relative error < 5 %, orbits measured at two sizes or more.
- Model: the form of section 4c with omega = 2 - 2 alpha, self-consistently. No prior on alpha, A_m, s_n, i2_m, cw_m. Gaussian priors of zero mean on i4_m (0.05), c4_m (0.3) and iw_m (0.1); d_n of width sd, sd from the restricted likelihood on the grid 0.005, 0.01, 0.015, 0.02, 0.03 (extended by 0.04, 0.05, 0.07 on 2026-12-31 at 13:30 UTC, because at d = 4 the best value was the largest of the grid; alpha(4) changes by at most 0.0004, d = 5 is not affected).
- Window: k <= 0.8; L >= 16 (d=5), L >= 12 (d=6), L >= 24 (d=4).
- Covariance: powers of different modes from the same run are correlated (0.4-0.6 for |n|^2 <= 3, about 0.1 for |n|^2 = 10-16, below 0.08 above). The correlation matrix averaged over all runs is used, shrunk towards its average over classes of |n|^2 (150 pseudo-blocks). Eigenvalues of the matrix below 0.05 are raised to 0.05. Until 10:02 UTC it was shrunk by 20 % towards the unit matrix instead; for L=48 (101 modes, 28-47 blocks) that version is mostly noise. alpha changes by 0.0004, the error does not change.
- Independence: runs that share random streams (a seeding error of the first production runs, log.md 09:34) are averaged at equal times and counted as one unit; time blocks are at least 20 L^z long, or between 5 and 20 L^z when a run set would otherwise have fewer than 120 blocks.
- Error: total posterior standard deviation, i.e. statistics plus the uncertainty of the correction terms in the fit, within their priors. The statistical part alone (bootstrap over run blocks) is quoted as "stat".
- Variations: windows k <= 0.6 and k <= 1.0; smallest size dropped; one smaller size added; largest size dropped; each model alone; only the terms i2 and cw; omega = 2; extra angular terms K4^2 k^(2 omega) and K6 k^4; prior of iw halved and doubled; an additional slow term proportional to k; |n| >= 2 and |n| >= 2.4 only; sd fixed at 0.005 and 0.03.
- Decision rule: "alpha > 1/d" is claimed only if alpha - 1/d is more than 3 total errors in the primary fit and has the same sign in all variations with an acceptable chi^2. "alpha <= 1/d is consistent" if alpha - 1/d is less than 2 total errors.

**Three versions of the fit.** The error of the protocol fit is conditional on the assumed form of the isotropic corrections, including the prior of width 0.1 on the amplitude of k^(2 - 2 alpha). If a slower correction existed, it would be too small. Therefore three versions are given for every dimension:

- **(a) protocol:** the fit described above. The value with a free amplitude of the k^(2 - 2 alpha) term is given next to it.
- **(b) slow term allowed:** the same fit with an additional isotropic term i1_m k in every model, Gaussian prior of width 0.3 per model. This was the cautious version until 17:55 UTC. The width 0.3 is an arbitrary choice; it is about twice the largest isotropic correction that is seen at all in the simulations with d = 5 (k^2 coefficient 0.15 for m = 0). Variations: no prior; k^0.5 in place of k; windows k <= 0.6 and k <= 1.0.

- **(b2) main form since 17:55 UTC:** the same fit with an additional isotropic term i05_m k^0.5 in every model, Gaussian prior of width 0.3 per model. Variations: windows k <= 0.6 and k <= 1.0; smallest and largest size left out; one smaller size added; prior width 0.15, 0.6 and none; one common amplitude; k^0.35, k^0.7 and k in place of k^0.5; each model alone; free amplitude of the k^(2 - 2 alpha) term (`src/headline.py`).

An earlier version quoted a third error (c), with the size of the slow term learned from many models. The third review showed that it rests on an assumption about the part that is common to all models. It is no longer used (section 9a).

**Later changes and additions**, all made after the first fits and marked here for that reason:

1. Aliasing correction (09:10 UTC, before the sizes L >= 48 were analysed; at most 0.3 %) and its repair for m=0 at small k (10:43 UTC, an error found by the first reviewer).
2. Covariance shrunk towards classes of |n|^2 (10:02 UTC), see above.
3. Tables of other isotropic forms (after the first review), omega on a grid, widths of d_n that fall with |n|, nearly free d_n.
4. Error (b) (between 10:01 and 11:03 UTC), after the first L = 48 data and before L = 64 at d=5. Error (c) was added at 11:03 UTC and withdrawn at 13:44 UTC.
5. Shorter time blocks for run sets with few blocks (12:08 UTC, after the first L = 64 data at d=5: alpha changed from 0.2028(45) to 0.2011(47), chi^2 from 300 to 289 for 253 degrees of freedom).

6. **Form (b2) became the main form** (17:55 UTC; plan.md, Amendment 9), after form (a) had failed at d = 3 (15:43 UTC) and after models with weak evaporation had seemed to show a slow term (later this evidence turned out to be weak, section 10c). At that time the data at d = 4 up to L = 96 and at d = 5 up to L = 64 had been seen. The runs at d = 6 and those at d = 4 with L = 128 and 192 were not finished.
7. The grid for the width of d_n was extended by 0.1 and 0.14 (19:12 UTC for the numbers of the statement, 19:39 UTC for all tables; proposed by the fourth referee), because at d = 3 the best value was the largest of the grid. alpha(3) changes by 0.0001, chi^2 from 1693 to 1497; nothing changes in the main fits at d = 2, 4 and 5.
8. Rows of the tables that were added after the data at d = 4 (L <= 96) and d = 5 had been seen: one slow amplitude for both models with prior width 0.1 (21:02 UTC), prior width 0.3 for the k^(2 - 2 alpha) amplitude and no prior on either amplitude (21:40 UTC), k^1.07 alone in shrinking windows (22:47 UTC, after the full review).
9. Limit on the modes at d = 4 (23:27 UTC, when the first model at L = 128 was complete): only modes that lie in the window at L = 64, |n| <= 64 k_max/(2 pi). For L <= 96 this is the old selection in every window. Without the limit L = 128 would bring in more modes than the number of independent blocks can support; synthetic data show too small errors in that case (section 6c). The values for three limits had been seen before the decision. With all modes form (b2) gives an alpha(4) that lies 1.6 to 2.2 errors above 1/4, closer to the limit of the rule than the main fit (section 6c).
10. Until 03:06 UTC on 1 January the programs for "all modes" cut the list at |n|^2 = 149, the limit for L = 96. With L = 192 the rule fixed in advance gives 16 more modes, |n|^2 = 150 to 160. The last check found this, and the cut was removed; alpha(4) with all modes changed by at most 0.0011.
11. Variations added on 1 January: a prior for the k^(2 - 2 alpha) amplitude that is centred at -0.2 in only one of the two models (01:08 UTC), and all modes in smaller windows (01:23 UTC, after the second check), a slow term k^0.35 with the exponent of the fast terms tied to alpha, single powers with a k^4 term, and all modes together with a shifted prior (03:07 to 03:10 UTC, after the last check).

Code: `src/gls.py` (fit), `src/protocol.py D` (all of the above), `src/omega_scan.py D` (omega free). A second, separately written implementation (`src/fitr.py`, marginal covariance instead of mixed-model equations) gives identical numbers.

## 6. Result for d = 4

### 6a. Data

The published value 0.2537(8) rests on RSOS widths for L <= 128 (three samples at L = 256). Here the same model (m = 1) and the single-step model (m = 0) were simulated, L = 16 to 192 (m = 1 up to L = 128). "Total length" is the length of all stationary time series together in units of L^z.

The published runs contain more statistics for the width at equal size: with the numbers of their Table I and the second half of every run used, about 23 000 L^z at L = 64 and 3400 L^z at L = 128. The present work does not improve on that. What is new is the analysis of the low modes, for which the short-wavelength constant plays no role, and a second model with the same limit but other corrections.

| L | model | files | replicas | sites per block | total length / L^z | w^2 | P(1,0,..) rel. error | P(2,1,1,0..) | rel. error |
|---|---|---|---|---|---|---|---|---|---|
| 8 | m=1 | 1 | 64 | 1 | 2572638 | 0.51038(0.00007) | 0.06 % | 2.82805e-04 | 0.01 % |
| 8 | m=0 | 1 | 64 | 1 | 2651094 | 0.79407(0.00009) | 0.06 % | 4.10333e-04 | 0.01 % |
| 12 | m=1 | 1 | 64 | 1 | 686198 | 0.61853(0.00017) | 0.12 % | 2.81452e-04 | 0.02 % |
| 12 | m=0 | 1 | 64 | 1 | 774200 | 0.91539(0.00016) | 0.11 % | 3.63643e-04 | 0.02 % |
| 16 | m=1 | 2 | 64 | 1 | 611817 | 0.71130(0.00023) | 0.14 % | 3.06517e-04 | 0.03 % |
| 16 | m=0 | 2 | 64 | 1 | 580572 | 1.01821(0.00028) | 0.16 % | 3.73395e-04 | 0.03 % |
| 24 | m=1 | 2 | 64 | 1 | 70342 | 0.86777(0.00087) | 0.44 % | 3.62598e-04 | 0.08 % |
| 24 | m=0 | 2 | 64 | 1 | 80357 | 1.19069(0.00083) | 0.39 % | 4.18870e-04 | 0.08 % |
| 32 | m=1 | 4 | 32 | 1 | 31853 | 1.00105(0.00138) | 0.63 % | 4.14636e-04 | 0.10 % |
| 32 | m=0 | 4 | 32 | 1 | 40370 | 1.33742(0.00127) | 0.53 % | 4.66889e-04 | 0.09 % |
| 48 | m=1 | 8 | 32 | 1 | 13519 | 1.22431(0.00247) | 0.93 % | 5.02733e-04 | 0.13 % |
| 48 | m=0 | 8 | 32 | 1 | 26820 | 1.58106(0.00173) | 0.60 % | 5.56210e-04 | 0.09 % |
| 64 | m=1 | 16 | 16 | 1 | 8708 | 1.42043(0.00370) | 1.19 % | 5.78500e-04 | 0.15 % |
| 64 | m=0 | 16 | 16 | 1 | 10242 | 1.78675(0.00327) | 0.96 % | 6.34266e-04 | 0.14 % |
| 96 | m=1 | 16 | 16 | 16 | 1943 | 1.73971(0.00963) | 2.53 % | 7.04330e-04 | 0.26 % |
| 96 | m=0 | 16 | 16 | 16 | 3204 | 2.11293(0.00726) | 1.85 % | 7.67995e-04 | 0.22 % |
| 128 | m=1 | 16 | 16 | 16 | 824 | 2.00030(0.01486) | 3.50 % | 8.16528e-04 | 0.40 % |
| 128 | m=0 | 16 | 16 | 16 | 1617 | 2.43461(0.01077) | 2.33 % | 8.83866e-04 | 0.29 % |
| 192 | m=0 | 4 | 4 | 256 | 172 | 2.89521(0.04266) | 7.05 % | 1.07842e-03 | 0.96 % |

### 6b. Effective exponents without any fit

alpha_eff = ln[P_n(b L)/P_n(L)] / (2 ln b), k = 2 pi |n|/L at the smaller size. A cell gives the measured value with its error and, after the slash, the value of the protocol fit (section 6c) for the same pair; cells without a second value lie outside the fit window:

| n | K4 | model | 24->48 | 32->64 | 48->96 | 64->128 | 96->192 |
|---|---|---|---|---|---|---|---|
| 1000 | +0.500 | m=1 | 0.225(0.007) / 0.229, k=0.26 | 0.248(0.010) / 0.235, k=0.20 | 0.261(0.019) / 0.240, k=0.13 | 0.222(0.027) / 0.242, k=0.10 | - |
| 1000 | +0.500 | m=0 | 0.221(0.005) / 0.222, k=0.26 | 0.226(0.008) / 0.230, k=0.20 | 0.205(0.014) / 0.238, k=0.13 | 0.258(0.018) / 0.240, k=0.10 | 0.233(0.053), k=0.07 |
| 2000 | +0.500 | m=1 | 0.195(0.004) / 0.190, k=0.52 | 0.216(0.005) / 0.210, k=0.39 | 0.232(0.009) / 0.226, k=0.26 | 0.230(0.013) / 0.233, k=0.20 | - |
| 2000 | +0.500 | m=0 | 0.166(0.003) / 0.168, k=0.52 | 0.196(0.004) / 0.195, k=0.39 | 0.208(0.006) / 0.219, k=0.26 | 0.224(0.008) / 0.228, k=0.20 | 0.243(0.029) / 0.236, k=0.13 |
| 3000 | +0.500 | m=1 | 0.130(0.003) / 0.127, k=0.79 | 0.169(0.004) / 0.169, k=0.59 | 0.200(0.006) / 0.204, k=0.39 | 0.211(0.008) / 0.218, k=0.29 | - |
| 3000 | +0.500 | m=0 | 0.082(0.003) / 0.086, k=0.79 | 0.137(0.003) / 0.141, k=0.59 | 0.192(0.005) / 0.189, k=0.39 | 0.217(0.007) / 0.209, k=0.29 | 0.231(0.018) / 0.226, k=0.20 |
| 2100 | +0.180 | m=1 | 0.215(0.002) / 0.215, k=0.59 | 0.227(0.002) / 0.226, k=0.44 | 0.235(0.003) / 0.235, k=0.29 | 0.238(0.004) / 0.239, k=0.22 | - |
| 2100 | +0.180 | m=0 | 0.189(0.001) / 0.189, k=0.59 | 0.209(0.002) / 0.210, k=0.44 | 0.226(0.003) / 0.227, k=0.29 | 0.231(0.003) / 0.234, k=0.22 | 0.237(0.010) / 0.239, k=0.15 |
| 1100 | +0.000 | m=1 | 0.238(0.003) / 0.238, k=0.37 | 0.244(0.004) / 0.241, k=0.28 | 0.243(0.007) / 0.243, k=0.19 | 0.256(0.011) / 0.244, k=0.14 | - |
| 1100 | +0.000 | m=0 | 0.227(0.002) / 0.226, k=0.37 | 0.235(0.003) / 0.234, k=0.28 | 0.229(0.005) / 0.239, k=0.19 | 0.246(0.007) / 0.242, k=0.14 | 0.286(0.026) / 0.244, k=0.09 |
| 2200 | +0.000 | m=1 | 0.229(0.002) / 0.229, k=0.74 | 0.238(0.002) / 0.237, k=0.56 | 0.245(0.003) / 0.241, k=0.37 | 0.241(0.005) / 0.243, k=0.28 | - |
| 2200 | +0.000 | m=0 | 0.192(0.001) / 0.192, k=0.74 | 0.212(0.002) / 0.213, k=0.56 | 0.227(0.003) / 0.230, k=0.37 | 0.232(0.004) / 0.236, k=0.28 | 0.235(0.011) / 0.241, k=0.19 |
| 2110 | +0.000 | m=1 | 0.236(0.001) / 0.235, k=0.64 | 0.240(0.001) / 0.240, k=0.48 | 0.243(0.002) / 0.243, k=0.32 | 0.249(0.003) / 0.244, k=0.24 | - |
| 2110 | +0.000 | m=0 | 0.205(0.001) / 0.205, k=0.64 | 0.221(0.001) / 0.221, k=0.48 | 0.233(0.002) / 0.234, k=0.32 | 0.239(0.002) / 0.238, k=0.24 | 0.245(0.007) / 0.242, k=0.16 |
| 2210 | -0.093 | m=1 | 0.245(0.001) / 0.244, k=0.79 | 0.247(0.001) / 0.247, k=0.59 | 0.247(0.002) / 0.247, k=0.39 | 0.245(0.003) / 0.247, k=0.29 | - |
| 2210 | -0.093 | m=0 | 0.203(0.001) / 0.203, k=0.79 | 0.224(0.001) / 0.222, k=0.59 | 0.234(0.001) / 0.235, k=0.39 | 0.235(0.002) / 0.239, k=0.29 | 0.239(0.005) / 0.243, k=0.20 |
| 2111 | -0.112 | m=1 | 0.252(0.001) / 0.251, k=0.69 | 0.249(0.001) / 0.251, k=0.52 | 0.250(0.002) / 0.249, k=0.35 | 0.250(0.003) / 0.248, k=0.26 | - |
| 2111 | -0.112 | m=0 | 0.215(0.001) / 0.217, k=0.69 | 0.229(0.001) / 0.230, k=0.52 | 0.240(0.002) / 0.239, k=0.35 | 0.245(0.002) / 0.242, k=0.26 | 0.239(0.007) / 0.244, k=0.17 |
| 1110 | -0.167 | m=1 | 0.253(0.002) / 0.252, k=0.45 | 0.255(0.002) / 0.250, k=0.34 | 0.253(0.005) / 0.248, k=0.23 | 0.247(0.007) / 0.247, k=0.17 | - |
| 1110 | -0.167 | m=0 | 0.235(0.002) / 0.236, k=0.45 | 0.237(0.002) / 0.240, k=0.34 | 0.239(0.003) / 0.243, k=0.23 | 0.255(0.004) / 0.244, k=0.17 | 0.258(0.016) / 0.245, k=0.11 |
| 1111 | -0.250 | m=1 | 0.264(0.002) / 0.265, k=0.52 | 0.261(0.003) / 0.259, k=0.39 | 0.253(0.005) / 0.253, k=0.26 | 0.255(0.008) / 0.250, k=0.20 | - |
| 1111 | -0.250 | m=0 | 0.244(0.002) / 0.245, k=0.52 | 0.247(0.002) / 0.246, k=0.39 | 0.248(0.004) / 0.247, k=0.26 | 0.255(0.005) / 0.247, k=0.20 | 0.247(0.015) / 0.246, k=0.13 |

Between L = 64 and 128 the modes with K4 near zero (|K4| < 0.12) have alpha_eff = 0.23 to 0.26, and the values of m = 1 lie above those of m = 0. For m = 1 they rise when k decreases if K4 >= 0, and they stay constant or fall if K4 < 0; for m = 0 they rise for every direction.

### 6c. Protocol fit

Unedited output of `python3 src/protocol.py 4 1,0`:

```
sets {'1:8': 64, '1:12': 64, '1:16': 128, '1:24': 128, '1:32': 256, '1:48': 660, '1:64': 428, '1:96': 131, '1:128': 155, '0:8': 64, '0:12': 64, '0:16': 128, '0:24': 128, '0:32': 256, '0:48': 1296, '0:64': 504, '0:96': 151, '0:128': 155, '0:192': 32}
PRIMARY                            alpha=0.2458 +- 0.0016 (stat 0.0012) (alpha-1/d)/err=-2.7 chi2/ndf=1397/1211 sd=0.05 w=1.508 rows=1385
    A[0]=0.084(0.002) i2[1]=-0.019(0.055) i2[0]=0.057(0.055) i4[1]=0.033(0.014) i4[0]=0.018(0.013) cw[1]=0.615(0.009) cw[0]=0.647(0.009) c4[1]=-0.061(0.011) c4[0]=-0.099(0.011) iw[1]=0.044(0.051) iw[0]=0.104(0.051)
k<=0.6                             alpha=0.2456 +- 0.0017 (alpha-1/d)/err=-2.6 chi2/ndf=565/525 sd=0.02 w=1.509 rows=603
k<=1.0                             alpha=0.2459 +- 0.0013 (alpha-1/d)/err=-3.1 chi2/ndf=2769/2037 sd=0.07 w=1.508 rows=2354
smallest size dropped              alpha=0.2452 +- 0.0016 (alpha-1/d)/err=-2.9 chi2/ndf=1369/1189 sd=0.05 w=1.510 rows=1363
L>=16                              alpha=0.2461 +- 0.0015 (alpha-1/d)/err=-2.6 chi2/ndf=1408/1221 sd=0.05 w=1.508 rows=1395
largest size dropped               alpha=0.2459 +- 0.0017 (alpha-1/d)/err=-2.4 chi2/ndf=1202/1044 sd=0.05 w=1.508 rows=1218
model 1 alone                      alpha=0.2469 +- 0.0026 (alpha-1/d)/err=-1.2 chi2/ndf=461/438 sd=0.05 w=1.506 rows=609
model 0 alone                      alpha=0.2455 +- 0.0020 (alpha-1/d)/err=-2.3 chi2/ndf=721/605 sd=0.05 w=1.509 rows=776
terms i2,cw only                   alpha=0.2438 +- 0.0003 (alpha-1/d)/err=-19.4 chi2/ndf=1652/1211 sd=0.05 w=1.512 rows=1385
k^w,cubic,d_n: w=2 (k^2 kept)      alpha=0.2435 +- 0.0006 (alpha-1/d)/err=-11.1 chi2/ndf=1411/1211 sd=0.1 w=2.000 rows=1385
extra terms q,h                    alpha=0.2458 +- 0.0015 (alpha-1/d)/err=-2.7 chi2/ndf=1252/1211 sd=0.01 w=1.508 rows=1385
iw prior .05                       alpha=0.2445 +- 0.0011 (alpha-1/d)/err=-5.0 chi2/ndf=1399/1211 sd=0.05 w=1.511 rows=1385
iw prior .2                        alpha=0.2471 +- 0.0019 (alpha-1/d)/err=-1.5 chi2/ndf=1394/1211 sd=0.05 w=1.506 rows=1385
slow term k^1 prior .05            alpha=0.2472 +- 0.0021 (alpha-1/d)/err=-1.3 chi2/ndf=1395/1211 sd=0.05 w=1.506 rows=1385
|n|>=2                             alpha=0.2454 +- 0.0016 (alpha-1/d)/err=-2.8 chi2/ndf=1358/1176 sd=0.05 w=1.509 rows=1347
|n|>=2.4                           alpha=0.2452 +- 0.0017 (alpha-1/d)/err=-2.9 chi2/ndf=1336/1140 sd=0.05 w=1.510 rows=1308
sd=0.03 fixed                      alpha=0.2464 +- 0.0016 (alpha-1/d)/err=-2.3 chi2/ndf=1662/1211 sd=0.03 w=1.507 rows=1385
sd=0.005 fixed                     alpha=0.2484 +- 0.0015 (alpha-1/d)/err=-1.1 chi2/ndf=3461/1211 sd=0.005 w=1.503 rows=1385
--- additional variations, not part of the protocol fixed at 08:59
d_n width ~ (2/|n|)^1              alpha=0.2476 +- 0.0016 (alpha-1/d)/err=-1.6 chi2/ndf=2285/1211 sd=0.05 w=1.505 rows=1385
d_n width ~ (2/|n|)^2              alpha=0.2491 +- 0.0016 (alpha-1/d)/err=-0.6 chi2/ndf=3264/1211 sd=0.05 w=1.502 rows=1385
d_n nearly free (sd=0.1)           alpha=0.2454 +- 0.0016 (alpha-1/d)/err=-2.9 chi2/ndf=1240/1211 sd=0.1 w=1.509 rows=1385
no d_n (sd=0)                      alpha=0.2487 +- 0.0015 (alpha-1/d)/err=-0.9 chi2/ndf=4084/1211 sd=1e-06 w=1.503 rows=1385
k^w,cubic,d_n: w=1.0 (k^2 kept)    alpha=0.2469 +- 0.0027 (alpha-1/d)/err=-1.2 chi2/ndf=1392/1211 sd=0.04 w=1.000 rows=1385
k^w,cubic,d_n: w=1.3 (k^2 kept)    alpha=0.2463 +- 0.0020 (alpha-1/d)/err=-1.8 chi2/ndf=1341/1211 sd=0.05 w=1.300 rows=1385
k<=0.8, |n|<=4                     alpha=0.2454 +- 0.0017 (alpha-1/d)/err=-2.7 chi2/ndf=243/235 sd=0.02 w=1.509 rows=263
```

![Local exponents of the low modes at d = 4, 5 and 6](fig_local.png)

Points: local exponents between neighbouring sizes, averaged over shells in |n|^2 with fixed weights for which the cubic terms K4 and K6 cancel; no fit enters (numbers: `tables/fig_local.txt`, program: `src/figure_local.py`). Curves: the main form (b2) and the protocol form (a). Both describe the points equally well. **At d = 4 and 5 all points of the figure lie below 1/d.** Groups of modes with an error above 0.012 and points with an error above 0.006 are left out of it. Of all 72 groups at d = 4 4 lie above 1/4, by 1.6 errors or less, and of all 34 at d = 5 1 lies above 1/5, by 0.2 errors (at d = 6 the largest one, 0.174 +- 0.017, cannot be distinguished from 1/6). For these averages values of alpha at or above 1/d come only from the extrapolation to k = 0, and the two forms extrapolate differently. Single modes near a diagonal direction and the width of the surface behave differently: some of their local exponents lie above 1/d (`src/widthexp.py`; second table: production runs only).

| d | model | L1 -> L2: local exponent of the width |
|---|---|---|
| 4 | m = 1 | 24 -> 48: 0.2468(11); 32 -> 64: 0.2517(17); 48 -> 96: 0.2544(41); 64 -> 96: 0.2509(74); 64 -> 128: 0.2474(56); 96 -> 128: 0.2426(161) |
| 4 | m = 0 | 24 -> 48: 0.2045(9); 32 -> 64: 0.2089(15); 48 -> 96: 0.2092(26); 64 -> 96: 0.2068(48); 64 -> 128: 0.2232(35); 96 -> 128: 0.2463(97); 96 -> 192: 0.2272(109) |
| 5 | m = 1 | 16 -> 32: 0.1997(24); 24 -> 48: 0.2004(48); 32 -> 64: 0.1860(87); 48 -> 64: 0.1667(231) |
| 5 | m = 0 | 16 -> 32: 0.1491(16); 24 -> 48: 0.1557(28); 32 -> 64: 0.1600(50); 48 -> 64: 0.1591(132) |
| 6 | m = 1 | 12 -> 24: 0.1614(35); 16 -> 32: 0.1699(54); 24 -> 32: 0.1823(151) |
| 6 | m = 0 | 12 -> 24: 0.1144(20); 16 -> 32: 0.1199(37); 24 -> 32: 0.1243(97); 24 -> 48: 0.1150(63); 32 -> 48: 0.1083(119) |

| d | model | number | above 1/d | by more than 2 errors | largest one: mode n, sizes, value |
|---|---|---|---|---|---|
| 4 | m = 1 | 873 | 295 | 136 | (4,4,4,3), 64 -> 96: 0.2740(37) |
| 4 | m = 0 | 1305 | 20 | 1 | (1,1,1,1), 48 -> 96: 0.2484(36) |
| 5 | m = 1 | 130 | 45 | 22 | (3,3,2,2,2), 48 -> 64: 0.2349(62) |
| 5 | m = 0 | 130 | 5 | 0 | (1,1,1,1,1), 24 -> 48: 0.2073(43) |
| 6 | m = 1 | 21 | 9 | 4 | (1,1,1,1,1,1), 24 -> 32: 0.2203(122) |
| 6 | m = 0 | 67 | 9 | 3 | (1,1,1,1,1,1), 24 -> 32: 0.2137(99) |

**Number of modes in the fit.** The window k <= 0.8 contains 432 modes at L = 96, but the sets with L = 96 and 128 have only 130 to 160 independent blocks each. As long as L = 96 was the largest size, the modes with |n|^2 > 66 were not used, because they existed at one size only. With L = 128 they enter, and chi^2 of form (a) rose to 1970 for 1404 degrees of freedom. The tables show what the same analysis does with synthetic block data and known alpha = 1/4, without a slow term (`src/covtest.py`, 48 data sets each, L = 24 to 128 in both models; first made at 23:20 UTC with m = 1 up to L = 96, repeated with the sizes given here and the same outcome; "n0" is the weight, in blocks, of averages over classes of |n|^2 in the correlation matrix; all other fits of this work use n0 = 150). First table: the true correlations are smooth class averages; second table: they are the matrix estimated from the real data.

| n2max | n0 | ndf | (a): mean deviation | scatter | quoted error | within 1 / 2 errors | chi^2/ndf | (b2): mean deviation | scatter | quoted error | within 1 / 2 errors | chi^2/ndf |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1000 | 150 | 1836 | +0.0000(0.0003) | 0.0019 | 0.0015 | 0.60 / 0.90 | 1.40 | +0.0006(0.0009) | 0.0060 | 0.0060 | 0.67 / 0.96 | 1.39 |
| 1000 | 1000 | 1836 | -0.0000(0.0002) | 0.0016 | 0.0015 | 0.67 / 0.96 | 1.07 | +0.0006(0.0007) | 0.0051 | 0.0061 | 0.73 / 0.98 | 1.07 |
| 1000 | 1000000 | 1836 | +0.0000(0.0002) | 0.0015 | 0.0015 | 0.65 / 0.98 | 1.00 | +0.0007(0.0007) | 0.0049 | 0.0061 | 0.81 / 0.98 | 1.00 |
| 66 | 150 | 1044 | -0.0000(0.0002) | 0.0015 | 0.0016 | 0.62 / 0.98 | 1.04 | +0.0006(0.0008) | 0.0052 | 0.0063 | 0.81 / 0.98 | 1.04 |
| 66 | 1000 | 1044 | -0.0000(0.0002) | 0.0015 | 0.0016 | 0.67 / 0.98 | 1.02 | +0.0007(0.0007) | 0.0052 | 0.0064 | 0.83 / 0.98 | 1.02 |
| 66 | 1000000 | 1044 | +0.0000(0.0002) | 0.0015 | 0.0016 | 0.67 / 0.98 | 1.00 | +0.0009(0.0007) | 0.0051 | 0.0064 | 0.83 / 0.98 | 1.00 |
| 36 | 150 | 543 | -0.0000(0.0002) | 0.0016 | 0.0016 | 0.65 / 1.00 | 1.01 | +0.0004(0.0008) | 0.0058 | 0.0067 | 0.75 / 0.96 | 1.00 |

| n2max | n0 | ndf | (a): mean deviation | scatter | quoted error | within 1 / 2 errors | chi^2/ndf | (b2): mean deviation | scatter | quoted error | within 1 / 2 errors | chi^2/ndf |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1000 | 150 | 1836 | +0.0003(0.0003) | 0.0017 | 0.0015 | 0.58 / 0.94 | 1.37 | +0.0023(0.0009) | 0.0062 | 0.0059 | 0.58 / 0.94 | 1.37 |
| 1000 | 1000 | 1836 | +0.0001(0.0002) | 0.0015 | 0.0016 | 0.65 / 0.98 | 1.02 | +0.0010(0.0008) | 0.0053 | 0.0062 | 0.79 / 0.98 | 1.02 |
| 1000 | 1000000 | 1836 | +0.0001(0.0002) | 0.0016 | 0.0016 | 0.67 / 0.96 | 1.02 | +0.0009(0.0008) | 0.0055 | 0.0062 | 0.73 / 0.98 | 1.02 |
| 66 | 150 | 1044 | -0.0000(0.0002) | 0.0016 | 0.0016 | 0.67 / 0.98 | 1.05 | +0.0005(0.0008) | 0.0052 | 0.0065 | 0.79 / 0.98 | 1.05 |
| 66 | 1000 | 1044 | -0.0000(0.0002) | 0.0016 | 0.0016 | 0.67 / 0.98 | 1.02 | +0.0004(0.0008) | 0.0052 | 0.0065 | 0.79 / 0.98 | 1.02 |
| 66 | 1000000 | 1044 | -0.0000(0.0002) | 0.0016 | 0.0016 | 0.67 / 0.98 | 1.01 | +0.0005(0.0008) | 0.0053 | 0.0064 | 0.81 / 0.98 | 1.01 |
| 36 | 150 | 543 | -0.0001(0.0002) | 0.0016 | 0.0017 | 0.65 / 1.00 | 1.01 | +0.0002(0.0008) | 0.0054 | 0.0069 | 0.81 / 1.00 | 1.01 |

With all modes and n0 = 150 chi^2 comes out too large by a factor of 1.3 to 1.4, and the scatter of alpha is larger than the quoted error. The mean values deviate from 1/4 by at most 0.001, with one exception: with all modes and n0 = 150 form (b2) comes out 0.0023(0.0009) too high in the second table. With |n|^2 <= 66, or with n0 = 1000, chi^2 and errors are right. The fits of this work keep |n|^2 <= 66, the modes used before L = 128 was added; for another window k <= K the limit is |n| <= 64 K/(2 pi), which gives the same modes as before in every window. This was decided at 23:27 UTC, after the values of form (b2) for |n|^2 <= 36, 66 and 149 with n0 = 150 had been seen. The real data give (`src/modesel.py`; L up to 192 (m = 1 up to L = 128)):

| modes | n0 | number of modes, at most | (a) | chi^2/ndf | (b2) | chi^2/ndf | (a) with two higher cubic terms | chi^2/ndf | (b2) with the same | chi^2/ndf |
|---|---|---|---|---|---|---|---|---|---|---|
| \|n\|^2 <= 36 | 150 | 69 | 0.2452(16) | 658/611 | 0.2545(67) | 654/611 | 0.2450(16) | 634/611 | 0.2543(65) | 630/611 |
| \|n\|^2 <= 66 | 150 | 168 | 0.2458(16) | 1397/1211 | 0.2568(64) | 1385/1211 | 0.2456(15) | 1286/1211 | 0.2569(60) | 1277/1211 |
| all | 150 | 448 | 0.2466(15) | 3599/2299 | 0.2604(61) | 3567/2299 | 0.2472(14) | 3636/2299 | 0.2624(57) | 3610/2299 |
| \|n\|^2 <= 36 | 1000 | 69 | 0.2452(16) | 654/611 | 0.2544(67) | 649/611 | 0.2450(16) | 629/611 | 0.2541(65) | 625/611 |
| \|n\|^2 <= 66 | 1000 | 168 | 0.2457(16) | 1357/1211 | 0.2565(64) | 1346/1211 | 0.2456(15) | 1245/1211 | 0.2566(61) | 1237/1211 |
| all | 1000 | 448 | 0.2463(15) | 2693/2299 | 0.2606(62) | 2666/2299 | 0.2460(14) | 2679/2299 | 0.2594(58) | 2665/2299 |

**With all modes alpha(4) lies close to 2 errors above 1/4 in form (b2).** With L <= 128 it was beyond 2 errors, and the second check (`reviews/review_delta.md`) pointed out that the text did not say so. The next tables give the distances, also for smaller windows, and one slow amplitude b for both models without prior (`src/modesel2.py`). With L = 192:

| window | modes | n0 | number of modes | (a), free amplitude of k^(2 - 2 alpha) | published value is higher by | (b2) | errors above 1/4 | (b2) with two higher cubic terms | errors above 1/4 | one slow amplitude b for both models, no prior | errors from zero | the same with two higher cubic terms | errors from zero |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| k <= 0.8 | of the main fits | 150 | 168 | 0.2479(21) | +2.6 | 0.2568(64) | +1.1 | 0.2569(60) | +1.1 | +0.140(79) | 1.8 | +0.145(75) | 1.9 |
| k <= 0.8 | all | 150 | 448 | 0.2491(19) | +2.2 | 0.2604(61) | +1.7 | 0.2624(57) | +2.2 | +0.156(75) | 2.1 | +0.178(72) | 2.5 |
| k <= 0.8 | all | 1000 | 448 | 0.2489(20) | +2.2 | 0.2606(62) | +1.7 | 0.2594(58) | +1.6 | +0.173(77) | 2.2 | +0.163(73) | 2.2 |
| k <= 0.6 | of the main fits | 150 | 72 | 0.2472(24) | +2.6 | 0.2552(73) | +0.7 | 0.2555(72) | +0.8 | +0.121(93) | 1.3 | +0.129(92) | 1.4 |
| k <= 0.6 | all | 1000 | 432 | 0.2476(23) | +2.6 | 0.2540(72) | +0.6 | 0.2553(70) | +0.8 | +0.095(90) | 1.1 | +0.124(89) | 1.4 |
| k <= 0.5 | of the main fits | 150 | 40 | 0.2484(31) | +1.7 | 0.2567(81) | +0.8 | 0.2559(81) | +0.7 | +0.143(100) | 1.4 | +0.134(100) | 1.3 |
| k <= 0.5 | all | 1000 | 311 | 0.2472(26) | +2.4 | 0.2549(73) | +0.7 | 0.2539(73) | +0.5 | +0.122(92) | 1.3 | +0.112(91) | 1.2 |

The same with L <= 128 only:

| window | modes | n0 | number of modes | (a), free amplitude of k^(2 - 2 alpha) | published value is higher by | (b2) | errors above 1/4 | (b2) with two higher cubic terms | errors above 1/4 | one slow amplitude b for both models, no prior | errors from zero | the same with two higher cubic terms | errors from zero |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| k <= 0.8 | of the main fits | 150 | 168 | 0.2484(23) | +2.2 | 0.2588(68) | +1.3 | 0.2584(64) | +1.3 | +0.168(84) | 2.0 | +0.168(79) | 2.1 |
| k <= 0.8 | all | 150 | 432 | 0.2510(22) | +1.2 | 0.2660(67) | +2.4 | 0.2687(61) | +3.1 | +0.242(83) | 2.9 | +0.265(78) | 3.4 |
| k <= 0.8 | all | 1000 | 432 | 0.2503(22) | +1.4 | 0.2643(67) | +2.1 | 0.2624(61) | +2.0 | +0.228(83) | 2.7 | +0.205(77) | 2.7 |
| k <= 0.6 | of the main fits | 150 | 72 | 0.2480(26) | +2.1 | 0.2572(77) | +0.9 | 0.2571(76) | +0.9 | +0.151(98) | 1.5 | +0.155(96) | 1.6 |
| k <= 0.6 | all | 1000 | 241 | 0.2488(25) | +1.9 | 0.2572(77) | +0.9 | 0.2577(74) | +1.0 | +0.143(97) | 1.5 | +0.162(94) | 1.7 |
| k <= 0.5 | of the main fits | 150 | 40 | 0.2494(33) | +1.2 | 0.2585(85) | +1.0 | 0.2575(85) | +0.9 | +0.172(106) | 1.6 | +0.161(106) | 1.5 |
| k <= 0.5 | all | 1000 | 139 | 0.2489(29) | +1.6 | 0.2591(79) | +1.2 | 0.2581(79) | +1.0 | +0.177(98) | 1.8 | +0.167(98) | 1.7 |

- For k <= 0.8 all modes give a larger alpha and a larger slow amplitude than the limited selection. For k <= 0.6 and k <= 0.5 both selections agree. So the difference comes from modes with |n|^2 > 66 and k between 0.6 and 0.8.
- With n0 = 1000 both selections pass the test with synthetic data. The test for the design of the final data, both selections applied to the same 160 synthetic data sets (`DIFF=1 python3 src/covtest.py ...`):

| n2max | n0 | ndf | (a): mean deviation | scatter | quoted error | within 1 / 2 errors | chi^2/ndf | (b2): mean deviation | scatter | quoted error | within 1 / 2 errors | chi^2/ndf |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 66 | 150 | 1211 | +0.0002(0.0001) | 0.0014 | 0.0015 | 0.72 / 0.97 | 1.06 | +0.0010(0.0004) | 0.0053 | 0.0061 | 0.71 / 0.98 | 1.06 |
| 1000 | 1000 | 2299 | +0.0001(0.0001) | 0.0014 | 0.0015 | 0.67 / 0.98 | 1.02 | +0.0008(0.0004) | 0.0050 | 0.0058 | 0.74 / 0.99 | 1.02 |

- **The two selections differ more than they should.** In one synthetic data set, where the form is right, the values of (b2) for all modes and for the limited selection differ by -0.0002 on average with a scatter of 0.0022. In the real data they differ by +0.0037, 1.8 times the scatter away from the mean (+0.0025 with the two higher cubic terms). So the additional modes do not fit into the form as well as the others, or they fluctuate more than their errors say. Further terms of higher order (k^6 and cubic terms up to k^6) do not explain it: with all modes alpha(4) in form (b2) stays at 0.259 to 0.261 and chi^2 falls by at most 28 (`src/morecubic.py`). The excess of chi^2 sits mostly in m = 1 between L = 96 and 128 (|n|^2 = 67 to 125) and shows no clear dependence on the direction (`src/residmodes.py`). It is therefore not known whether the form fails for these modes or whether this is a fluctuation. The comparison speaks for the limited selection, but only weakly, and it was made on 1 January, after the choice.
- The comparison "published value with a slow term" against "no slow term" (T, section 4 of the main text) with all modes, n0 = 1000 (`src/tallmodes.py`):

| amplitude of the k^(2 - 2 alpha) term | T, w = 2 - 2 alpha | T, w free | w |
|---|---|---|---|
| prior of width 0.1 | -6.7 | -3.2 | 1.35 |
| free | -2.8 | -0.8 | 1.35 |

### 6d. Other forms of the isotropic correction

The rows differ only in the isotropic terms. The left half has the cubic terms of the protocol. The right half has two higher cubic terms in addition, K4^2 k^(2 omega) and K6 k^4 (K6 is the next cubic harmonic, sum_i n_i^6/|n|^6 minus its mean), each with prior width 0.3; this variation was listed in the protocol before any large lattice was analysed (`src/qhforms.py`):

| isotropic terms | cubic terms as in the protocol: alpha | chi^2/ndf, width of d_n | with K4^2 k^(2w) and K6 k^4: alpha | chi^2/ndf, width of d_n |
|---|---|---|---|---|
| protocol | 0.2458(0.0016) | 1397/1211, 0.05 | 0.2456(0.0015) | 1286/1211, 0.0075 |
| k^w amplitude free | 0.2479(0.0021) | 1393/1209, 0.05 | 0.2475(0.0019) | 1282/1209, 0.0075 |
| protocol + k^1 (.3) | 0.2502(0.0031) | 1390/1211, 0.05 | 0.2499(0.0029) | 1281/1211, 0.0075 |
| protocol + k^0.5 (.3) | 0.2568(0.0064) | 1385/1211, 0.05 | 0.2569(0.0060) | 1277/1211, 0.0075 |
| k^2 only | 0.2436(0.0003) | 1552/1211, 0.05 | 0.2427(0.0003) | 1432/1211, 0.0075 |
| k^w only | 0.2519(0.0004) | 1471/1211, 0.05 | 0.2503(0.0003) | 1311/1211, 0.01 |
| k^1.07 only | 0.2647(0.0005) | 1960/1211, 0.05 | 0.2619(0.0005) | 1783/1211, 0.01 |
| one power k^q | 0.2484(0.0006), q = 1.67(0.03) | 1430/1211, 0.05 | 0.2472(0.0006), q = 1.67(0.03) | 1311/1211, 0.0075 |

- At the precision reached here the data need the two higher cubic terms: chi^2 of the protocol form falls from 1397 to 1286, and the width of the random mode term from 0.05 to 0.0075. The number quoted as error (a) is still the protocol fit without them, 0.2458 against 0.2456 with them.
- The forms with k^2 and a second isotropic term (first four rows) give 0.2456 to 0.2569 with the higher cubic terms. The largest difference, form (b2) minus form (a), is 1.9 errors of this difference (the two fits share the data). This is the weak sign of a slow term of section 6i.
- Single isotropic powers, with the higher cubic terms: k^2 alone (chi^2 = 1432) and k^1.07 alone (1783) are rejected against 1286 for the protocol form. k^(2 - 2 alpha) alone has 1311 and gives 0.2503. One free power has 1311 and gives 0.2472 +- 0.0006. These chi^2 values cannot be compared directly, because every form has its own width of the random mode term, and some single powers take a larger one. With the width of the protocol form their chi^2 is larger by 65 (k^(2 - 2 alpha) alone) and 26 (one free power). This was found by the fourth referee and confirmed with own code (`src/n2qh.py`); an earlier version said that a free power fits as well as the protocol form. At d = 2, where alpha is known, the last two forms give values that are too high by 0.007 and 0.006 in the same kind of fit (`tables/d2_val.txt`, `src/qhforms.py 2 1,0 32 0.8`).
- So among the forms that fit the data those without a slow term, and the one with k^1, lie below the published 0.2537(8), and the one with k^0.5 lies above it, within its error. The published exponent omega = 1.07 to 1.11 as the only isotropic correction is rejected for the low modes.

The second isotropic term can also be given any exponent p and any prior width (k^2 and k^4 stay in the fit, `src/slowp.py`):

| second isotropic term | prior width 0.1 | prior width 0.2 | prior width 0.3 | prior width 1.0 | -2lnREML at .1, .3 | chi2 at .3 |
|---|---|---|---|---|---|---|
| k^0.5 | 0.2523(0.0045) | 0.2556(0.0053) | 0.2565(0.0055) | 0.2572(0.0056) | -12772.9, -12771.8 | 1385/1211 |
| k^1.0 | 0.2488(0.0027) | 0.2499(0.0029) | 0.2502(0.0030) | 0.2504(0.0030) | -12772.5, -12769.8 | 1390/1211 |
| k^1.2 | 0.2476(0.0022) | 0.2487(0.0025) | 0.2489(0.0025) | 0.2491(0.0026) | -12772.4, -12769.9 | 1392/1211 |
| k^1.3 | 0.2470(0.0020) | 0.2481(0.0023) | 0.2484(0.0023) | 0.2486(0.0024) | -12772.4, -12770.1 | 1392/1211 |
| k^1.4 | 0.2465(0.0018) | 0.2476(0.0021) | 0.2479(0.0022) | 0.2482(0.0022) | -12772.4, -12770.4 | 1393/1211 |
| k^1.5 | 0.2459(0.0016) | 0.2471(0.0019) | 0.2475(0.0020) | 0.2478(0.0021) | -12772.4, -12770.8 | 1393/1211 |
| k^1.6 | 0.2453(0.0014) | 0.2465(0.0017) | 0.2470(0.0019) | 0.2475(0.0020) | -12772.2, -12771.2 | 1394/1211 |
| k^1.8 | 0.2440(0.0009) | 0.2450(0.0012) | 0.2456(0.0015) | 0.2468(0.0017) | -12771.6, -12772.1 | 1397/1211 |

### 6e. Exponent of the isotropic correction from the comparison of models

**Ratio of the two main models.** ln P_0 - ln P_1 contains neither alpha nor the functions s_n. The fit A + c k^q + cubic terms + k^4 (prior 0.05) gives the exponent q of the isotropic correction in which the two models differ (`src/ratq.py`; other pairs: `tables/d4_ratq.txt`):

| d | window | points | best q (1 sigma range) | -2 ln(likelihood) above the minimum at q = 0.5; 1; 1.5; 2 | chi^2/ndf at the best q |
|---|---|---|---|---|---|
| 4 | k <= 0.6 | 268 | 1.55 (1.30 to 1.80) | 13.4; 3.9; 0.1; 3.0 | 261/264, sd 0 |
| 4 | k <= 0.8 | 614 | 1.75 (1.65 to 1.85) | 131.8; 41.6; 3.9; 4.9 | 678/610, sd 0 |
| 4 | k <= 1.0 | 1057 | 1.75 (1.75 to 1.80) | 530.8; 180.3; 19.6; 13.2 | 1355/1053, sd 0.003 |

The best value lies between the two exponents of the protocol, 1.5 and 2, in all windows. A term k^1 alone is disfavoured, and a slower one more strongly. This supports the form used in the fit at d = 4. The ratio does not show a term that is equal in both models.

**Ten models.** Eight further models were simulated with L = 24 to 48 (m = 2, m = 3 and variants with p = 1/4, 3/4, 7/8). Joint fits with a single isotropic power, one amplitude per model and a common alpha (`src/isoamp.py`, 2225 points):

| isotropic power | alpha(4) | chi^2/ndf | amplitude m = 0 | m = 1 | m = 2 | m = 3 | m = 1, p = 1/4 |
|---|---|---|---|---|---|---|---|
| k^2 | 0.2433(0.0006) | 2212/2027 | +0.171(0.005) | +0.018(0.005) | +0.016(0.010) | +0.030(0.011) | +0.008(0.009) |
| k^1.4 | 0.2477(0.0007) | 2214/2027 | +0.153(0.005) | +0.038(0.005) | +0.033(0.008) | +0.045(0.009) | +0.027(0.007) |
| k^1 | 0.2535(0.0010) | 2255/2027 | +0.172(0.006) | +0.067(0.006) | +0.059(0.008) | +0.070(0.009) | +0.052(0.008) |

In the k^2 form the correction nearly vanishes for m = 1 and m = 2 and for m = 1 with p = 1/4, and it is large for m = 0. The errors of the amplitudes are strongly correlated with alpha: a common shift of all amplitudes is a change of alpha.

### 6f. Forecast tests

**First test: L = 96.** Every form was fitted to L = 24 to 64, and its prediction for the larger sizes was written down at 14:10 UTC, before the complete runs with L = 96 were analysed (`log.md`). Trial fits at 14:01 and 14:03 UTC, which contained the first minutes of the runs with L = 96 and m = 0, had been seen before. The predicted number is an effective exponent between L = 64 and the larger size, alpha_eff = ln[P_n(L)/P_n(64)] / (2 ln(L/64)), averaged over the 14 orbits with 3 <= |n|^2 <= 12 with fixed weights for which the cubic term cancels (`src/predsave.py`):

| form | alpha of the fit | predicted alpha_eff, m=1 | predicted alpha_eff, m=0 |
|---|---|---|---|
| protocol | 0.2448(31) | 0.2431(15) | 0.2331(14) |
| protocol, k^w free | 0.2485(57) | 0.2439(18) | 0.2338(17) |
| protocol + k^1 (.3) | 0.2509(78) | 0.2440(18) | 0.2338(17) |
| protocol + k^0.5 (.3), form (b2) | 0.2561(138) | 0.2439(18) | 0.2337(17) |
| k^2 only | 0.2451(11) | 0.2420(8) | 0.2350(8) |
| k^w only | 0.2546(14) | 0.2475(9) | 0.2364(9) |
| k^1.6 only | 0.2521(13) | 0.2462(9) | 0.2362(9) |
| k^1.07 only | 0.2690(17) | 0.2534(10) | 0.2373(10) |
| **measured** | | 0.2413(20) | 0.2317(16) |

(The row of form (b2) was calculated later from the same sizes; it was not among the forecasts of 14:10 UTC, because form (b2) was introduced at 17:55 UTC.)

In this table forecast and measurement share the data at L = 64, so their errors are not independent. The next table avoids this: each form, fitted to the same sizes, forecasts ln P_n(96) itself, and the measurement at L = 96 is independent of the fit (`src/predtest.py`, written at 23:06 UTC after a remark of Referee A; it reproduces the distances that this referee found with an own program). "z" is the difference divided by its error. The last column compares the forecasts for all modes with k <= 0.8 together: it is the logarithm of the probability density that the fit of the smaller sizes gave to the new data, relative to form (a). The last row takes the published exponent together with a slow term of free amplitude b:

| form | alpha of the fit | m=1: 100 x (measured - predicted), z | m=0: 100 x (measured - predicted), z | chi^2 of these averages | all orbits: chi^2/number | ln of the predictive density, relative to form (a) |
|---|---|---|---|---|---|---|
| (a) k^2 + k^w (.1) | 0.2448(31) | -0.14(0.21), -0.6 | -0.13(0.19), -0.7 | 0.6 for 2 | 136/144 | +0.0 |
| k^2 + k^w free | 0.2485(57) | -0.21(0.23), -0.9 | -0.19(0.21), -0.9 | 1.1 for 2 | 137/144 | -0.5 |
| (b) = (a) + k^1 (.3) | 0.2509(78) | -0.22(0.23), -1.0 | -0.19(0.21), -0.9 | 1.2 for 2 | 136/144 | -0.4 |
| (b2) = (a) + k^0.5 (.3) | 0.2561(138) | -0.21(0.23), -0.9 | -0.19(0.21), -0.9 | 1.1 for 2 | 136/144 | -0.4 |
| k^2 only | 0.2451(11) | +0.18(0.17), +1.0 | -0.46(0.15), -3.2 | 16.5 for 2 | 154/144 | -7.7 |
| k^w only | 0.2546(14) | -0.61(0.17), -3.5 | -0.42(0.15), -2.8 | 14.4 for 2 | 165/144 | -13.4 |
| k^1.6 only | 0.2521(13) | -0.43(0.17), -2.5 | -0.43(0.15), -2.9 | 10.3 for 2 | 153/144 | -7.3 |
| k^1.07 only | 0.2690(17) | -1.38(0.18), -7.8 | -0.33(0.16), -2.1 | 63.2 for 2 | 270/144 | -66.4 |
| published alpha 0.2537 +- 0.0008 with a common slow term, b = +0.089 | 0.2537 | -0.18(0.20), -0.9 | -0.17(0.18), -1.0 | 1.3 for 2 | 137/144 | -0.5 |

The forms with k^2 and a second isotropic term forecast the new data within their errors, with and without a slow term. k^2 alone, k^1.6 alone, k^(2 - 2 alpha) alone and k^1.07 alone fail. **The published exponent with a common slow term forecasts the data as well as form (a)**, so this test decides between the forms of the fast terms but says nothing about the slow term.

**Second test: L = 128.** The forecasts from L = 24 to 96 were saved at 19:04 UTC, before the first run with L = 128 had started (`data/an/pred_d4_64_128_1904.txt`); form (b2) is among them. The table repeats this calculation and adds the measured values:

| form | alpha of the fit | predicted alpha_eff, m=1 | predicted alpha_eff, m=0 |
|---|---|---|---|
| protocol | 0.2441(21) | 0.2428(9) | 0.2347(8) |
| protocol, k^w free | 0.2455(34) | 0.2432(11) | 0.2350(10) |
| protocol + k^1 (.3) | 0.2466(48) | 0.2434(11) | 0.2349(11) |
| protocol + k^0.5 (.3), form (b2) | 0.2489(92) | 0.2435(12) | 0.2348(11) |
| k^2 only | 0.2442(5) | 0.2417(4) | 0.2362(4) |
| k^w only | 0.2528(7) | 0.2472(5) | 0.2381(5) |
| k^1.6 only | 0.2505(6) | 0.2459(5) | 0.2377(5) |
| k^1.07 only | 0.2659(8) | 0.2533(5) | 0.2394(5) |
| **measured** | | 0.2434(16) | 0.2360(11) |

The test of ln P_n(128) itself:

| form | alpha of the fit | m=1: 100 x (measured - predicted), z | m=0: 100 x (measured - predicted), z | chi^2 of these averages | all orbits: chi^2/number | ln of the predictive density, relative to form (a) |
|---|---|---|---|---|---|---|
| (a) k^2 + k^w (.1) | 0.2441(21) | +0.14(0.24), +0.6 | +0.18(0.18), +1.0 | 1.1 for 2 | 416/336 | +0.0 |
| k^2 + k^w free | 0.2455(34) | +0.09(0.25), +0.4 | +0.14(0.20), +0.7 | 0.5 for 2 | 414/336 | +0.9 |
| (b) = (a) + k^1 (.3) | 0.2466(48) | +0.06(0.25), +0.2 | +0.15(0.20), +0.8 | 0.6 for 2 | 413/336 | +1.3 |
| (b2) = (a) + k^0.5 (.3) | 0.2489(92) | +0.04(0.26), +0.2 | +0.17(0.21), +0.8 | 0.7 for 2 | 412/336 | +1.5 |
| k^2 only | 0.2442(5) | +0.52(0.21), +2.5 | -0.19(0.15), -1.3 | 9.3 for 2 | 435/336 | -8.8 |
| k^w only | 0.2528(7) | -0.51(0.21), -2.4 | -0.26(0.15), -1.7 | 7.5 for 2 | 452/336 | -17.4 |
| k^1.6 only | 0.2505(6) | -0.27(0.21), -1.3 | -0.25(0.15), -1.6 | 3.7 for 2 | 431/336 | -7.0 |
| k^1.07 only | 0.2659(8) | -1.60(0.21), -7.6 | -0.25(0.16), -1.6 | 57.8 for 2 | 645/336 | -114.7 |
| published alpha 0.2537 +- 0.0008 with a common slow term, b = +0.100 | 0.2537 | +0.04(0.23), +0.2 | +0.08(0.17), +0.5 | 0.2 for 2 | 412/336 | +2.0 |

Both models agree with the forecasts of the forms that contain k^2 and a second isotropic term (z between +0.2 and +1.0). k^2 alone and k^(2 - 2 alpha) alone deviate by +2.5 and -2.4 errors for m = 1, in opposite directions, and k^1.07 alone by -7.6. For all modes together chi^2 is larger than the number of values for every form (416 for 336 with form (a)); part of this comes from the errors and correlations that are estimated from 155 blocks, and part from the two higher cubic terms, which these forms leave out (section 6d). The forecasts with a slow term are slightly better than those without (by 1.5 for form (b2) and 2.0 for the published exponent with a common slow term, in units of the logarithm of the probability). This is no significant difference.

**Third test: L = 192, m = 0 only.** Two sets of forecasts were saved before anything of these runs had been read: from L = 24 to 96 at 19:04 UTC on 31 December, before the runs had started (`data/an/pred_d4_96_192_1904.txt`), and from L = 24 to 128 at 00:21 UTC, while they were under way (`data/an/pred_d4_128_192_0022.txt`, `data/an/pred_d4_96_192_0022.txt`). The test of ln P_n(192) with the fits of L = 24 to 128:

| form | alpha of the fit | m=0: 100 x (measured - predicted), z | chi^2 of these averages | all orbits: chi^2/number | ln of the predictive density, relative to form (a) |
|---|---|---|---|---|---|
| (a) k^2 + k^w (.1) | 0.2459(17) | -0.23(0.48), -0.5 | 0.2 for 1 | 194/167 | +0.0 |
| k^2 + k^w free | 0.2484(23) | -0.39(0.49), -0.8 | 0.6 for 1 | 195/167 | -0.3 |
| (b) = (a) + k^1 (.3) | 0.2512(34) | -0.42(0.50), -0.8 | 0.7 for 1 | 195/167 | -0.3 |
| (b2) = (a) + k^0.5 (.3) | 0.2588(68) | -0.44(0.50), -0.9 | 0.8 for 1 | 195/167 | -0.4 |
| k^2 only | 0.2438(3) | -0.39(0.46), -0.8 | 0.7 for 1 | 196/167 | -0.6 |
| k^w only | 0.2520(4) | -0.80(0.46), -1.7 | 3.0 for 1 | 199/167 | -2.1 |
| k^1.6 only | 0.2499(4) | -0.72(0.46), -1.5 | 2.4 for 1 | 197/167 | -1.3 |
| k^1.07 only | 0.2646(5) | -1.16(0.47), -2.5 | 6.2 for 1 | 212/167 | -8.6 |
| published alpha 0.2537 +- 0.0008 with a common slow term, b = +0.096 | 0.2538 | -0.37(0.47), -0.8 | 0.6 for 1 | 195/167 | -0.2 |

and with the fits of L = 24 to 96:

| form | alpha of the fit | m=0: 100 x (measured - predicted), z | chi^2 of these averages | all orbits: chi^2/number | ln of the predictive density, relative to form (a) |
|---|---|---|---|---|---|
| (a) k^2 + k^w (.1) | 0.2441(21) | -0.02(0.51), -0.0 | 0.0 for 1 | 191/167 | +0.0 |
| k^2 + k^w free | 0.2455(34) | -0.12(0.54), -0.2 | 0.0 for 1 | 191/167 | -0.2 |
| (b) = (a) + k^1 (.3) | 0.2466(48) | -0.10(0.56), -0.2 | 0.0 for 1 | 191/167 | -0.2 |
| (b2) = (a) + k^0.5 (.3) | 0.2489(92) | -0.06(0.57), -0.1 | 0.0 for 1 | 191/167 | -0.3 |
| k^2 only | 0.2442(5) | -0.47(0.47), -1.0 | 1.0 for 1 | 194/167 | -1.2 |
| k^w only | 0.2528(7) | -0.93(0.47), -2.0 | 3.9 for 1 | 200/167 | -4.4 |
| k^1.6 only | 0.2505(6) | -0.83(0.47), -1.8 | 3.1 for 1 | 197/167 | -3.0 |
| k^1.07 only | 0.2659(8) | -1.33(0.47), -2.8 | 7.9 for 1 | 224/167 | -16.4 |
| published alpha 0.2537 +- 0.0008 with a common slow term, b = +0.100 | 0.2537 | -0.29(0.49), -0.6 | 0.3 for 1 | 192/167 | -0.3 |

- The forms that contain k^2 and a second isotropic term agree with the new data in both tests, which use the same new data and are therefore not independent (z between -0.9 and -0.0). The forecasts saved at 19:04 UTC for the effective exponent between L = 96 and 192 were 0.2394(12) for form (a), 0.2398(20) for form (b2), 0.2406(5) for k^2 alone, 0.2448(6) for k^(2 - 2 alpha) alone and 0.2488(6) for k^1.07 alone. The measured value is 0.2398(36).
- k^1.07 alone deviates by -2.5 and -2.8 errors, k^(2 - 2 alpha) alone by -1.7 and -2.0. This is the same direction as for m = 1 at L = 128.
- The test does not distinguish form (a), form (b2) and "published value with a common slow term" (-0.8 and -0.6), because their forecasts differ by less than the error of the measurement.
- chi^2 of all 167 values is 194 for form (a). The errors come from only 32 blocks, which alone raises the expected value to 179 +- 21.

### 6g. Result

| isotropic terms besides k^2 and k^4 (prior 0.05) | window | alpha(4) | (alpha - 1/4)/error | upper limit, 95 % | distance to the published 0.2537(8) |
|---|---|---|---|---|---|
| **(a) protocol:** k^(2 - 2 alpha), prior width 0.1 | k <= 0.8 | 0.2458 +- 0.0016 | -2.6 | 0.248 | 4.5 errors |
| the same | k <= 0.6 | 0.2456 +- 0.0017 | -2.6 | 0.248 | 4.4 errors |
| the same | k <= 1.0 | 0.2459 +- 0.0013 | -3.1 | 0.248 | 5.1 errors |
| k^(2 - 2 alpha), free amplitude | k <= 0.8 | 0.2478 +- 0.0021 | -1.0 | 0.251 | 2.6 errors |
| **(b)** protocol + k^1, prior width 0.3 | k <= 0.8 | 0.2502 +- 0.0031 | +0.1 | 0.255 | 1.1 errors |
| the same | k <= 0.6 | 0.2493 +- 0.0036 | -0.2 | 0.255 | 1.2 errors |
| the same | k <= 1.0 | 0.2492 +- 0.0023 | -0.3 | 0.253 | 1.8 errors |
| the same with prior width 0.1 (size allowed by the data at d = 2 and 4, section 9g) | k <= 0.8 | 0.2487 +- 0.0027 | -0.5 | 0.253 | 1.8 errors |
| protocol + k^1, free amplitude | k <= 0.8 | 0.2505 +- 0.0032 | +0.2 | 0.256 | 1.0 errors |
| protocol + k^0.5, prior width 0.3 | k <= 0.8 | 0.2568 +- 0.0064 | +1.1 | 0.267 | -0.5 errors |
| k^1.4, prior width 0.3 | k <= 0.8 | 0.2479 +- 0.0022 | -0.9 | 0.252 | 2.5 errors |
| (a) with two higher cubic terms, K4^2 k^(2 omega) and K6 k^4 | k <= 0.8 | 0.2456 +- 0.0015 | -2.9 | 0.248 | 4.7 errors |
| (b) with the same two terms | k <= 0.8 | 0.2499 +- 0.0029 | -0.0 | 0.255 | 1.3 errors |
| one power k^q in place of all isotropic terms, q = 1.68(0.03) | k <= 0.8 | 0.2484 +- 0.0006 | -2.6 | 0.249 | 5.2 errors |
| k^(2 - 2 alpha) only | k <= 0.8 | 0.2519 +- 0.0004 | +5.0 | 0.253 | 2.0 errors |
| k^2 only | k <= 0.8 | 0.2436 +- 0.0003 | -20.1 | 0.244 | 11.7 errors |

The first row is the result of the protocol. alpha(4) <= 1/4 is consistent with it, and the published value is 4.5 combined errors higher. With a free amplitude of the second term the distance is 2.6 errors, with an additional slow term k^1 (prior width 0.3) 1.1 errors. The single powers in the last three rows contradict each other within their small errors, so these errors do not contain the choice of the form. They are worse than the protocol form, with and without the two higher cubic terms (section 6d), and their values depend on the window (section 6h).

These values contain sizes up to L = 192.

### 6h. Single correction powers in shrinking windows

Test proposed by the fourth referee, repeated with own code (`src/onepw.py`; all forms of a row have the width of the random mode term that is best for form (a)). A form that describes the corrections gives the same alpha in every window:

| d | window | form (a) | k^(2 - 2 alpha) alone; chi^2 minus that of (a) | k^1.07 alone; chi^2 minus that of (a) | one free power alone; chi^2 minus that of (a) | its exponent |
|---|---|---|---|---|---|---|
| 6 | k <= 1 | 0.1789(74) | 0.1814(35); +2 | 0.2139(50); +13 | 0.1826(76); +1 | 1.61(17) |
| 6 | k <= 0.8 | 0.1753(91) | 0.1824(60); +0 | 0.2068(85); +4 | 0.1748(117); +0 | 1.95(51) |
| 6 | k <= 0.65 | 0.1728(111) | 0.1769(115); -0 | 0.1922(166); -0 | 0.1848(354); -0 | 1.29(116) |
| 5 | k <= 1 | 0.1994(34) | 0.2124(12); +19 | 0.2365(18); +170 | 0.2067(19); +8 | 1.77(6) |
| 5 | k <= 0.8 | 0.2006(40) | 0.2073(19); -0 | 0.2252(26); +17 | 0.2076(36); -0 | 1.57(13) |
| 5 | k <= 0.65 | 0.1983(45) | 0.2024(29); +1 | 0.2146(40); +0 | 0.2090(77); -0 | 1.26(27) |
| 5 | k <= 0.5 | 0.1997(54) | 0.2036(58); +0 | 0.2123(80); +2 | 0.1989(76); -0 | 2.16(95) |
| 4 | k <= 0.8 | 0.2458(16) | 0.2519(4); +75 | 0.2647(5); +564 | 0.2484(6); +33 | 1.67(3) |
| 4 | k <= 0.6 | 0.2456(17) | 0.2483(7); +5 | 0.2561(9); +62 | 0.2461(11); -1 | 1.70(9) |
| 4 | k <= 0.5 | 0.2453(18) | 0.2471(9); +1 | 0.2527(12); +13 | 0.2454(16); -0 | 1.71(19) |
| 3 | k <= 0.8 | 0.3052(9) | 0.3155(2); +882 | 0.3241(3); +3113 | 0.3117(3); +524 | 1.56(1) |
| 3 | k <= 0.5 | 0.3060(11) | 0.3074(5); +10 | 0.3109(5); +110 | 0.3062(5); -1 | 1.54(5) |
| 2 | k <= 0.8 | 0.3865(7) | 0.3977(3); +943 | 0.4002(3); +1690 | 0.3950(3); +587 | 1.39(1) |
| 2 | k <= 0.5 | 0.3862(9) | 0.3904(4); +68 | 0.3915(4); +157 | 0.3892(4); +22 | 1.44(3) |
| 2 | k <= 0.3 | 0.3864(12) | 0.3882(6); +9 | 0.3887(7); +20 | 0.3875(6); +1 | 1.56(12) |

Form (a) moves by at most 0.0023 at d = 4 and 5, by 0.0008 at d = 2 and 3, and by 0.006 at d = 6, within its error there. The value of k^(2 - 2 alpha) alone falls in the dimensions 2 to 5 when the window shrinks (at d = 6 there is no clear trend), at d = 2 towards the known 0.3869(4). At d = 3 the single powers agree with the published 0.3135(15) only for k <= 0.8, where chi^2 rejects them; for k <= 0.5 they give almost the same value as form (a).

The single powers in this table have no k^4 term, while form (a) has one with a prior of width 0.05. With this term in addition (`src/onepw4.py`, added after the last check):

| d | window | form (a); chi^2/ndf | k^(2 - 2 alpha) and k^4; errors above 1/d; chi^2 minus that of (a) | k^1.07 and k^4; errors above 1/d; chi^2 minus that of (a) |
|---|---|---|---|---|
| 4 | k <= 0.8 | 0.2458(16); 1397/1211 | 0.2468(7); -4.4; +1 | 0.2524(9); +2.6; +29 |
| 4 | k <= 0.6 | 0.2456(17); 565/525 | 0.2472(12); -2.3; -2 | 0.2516(16); +1.0; -0 |
| 5 | k <= 1 | 0.1994(34); 403/365 | 0.2032(26); +1.2; -0 | 0.2134(36); +3.7; +2 |
| 5 | k <= 0.8 | 0.2006(40); 366/337 | 0.2041(39); +1.0; -1 | 0.2131(55); +2.4; -2 |
| 5 | k <= 0.65 | 0.1983(45); 212/196 | 0.2021(47); +0.4; -1 | 0.2103(72); +1.4; -0 |
| 6 | k <= 1 | 0.1789(74); 167/165 | 0.1870(78); +2.6; +1 | 0.2063(113); +3.5; +3 |
| 6 | k <= 0.8 | 0.1753(91); 90/97 | 0.1818(108); +1.4; -0 | 0.1987(170); +1.9; +0 |

At d = 5 the excess of k^(2 - 2 alpha) alone over 1/5 falls from 3.9 to 1.0 errors and that of k^1.07 from 9.7 to 2.4 (k <= 0.8; for k <= 1 1.2 and 3.7 errors remain), and chi^2 no longer speaks against k^1.07. At d = 4 k^(2 - 2 alpha) then agrees with form (a), and k^1.07 is still rejected for k <= 0.8.

### 6i. Sign of a slow term in the powers

With the data up to L = 96 the powers at d = 4 showed no slow term. With L = 128 a weak sign of one appeared, and with L = 192 it became slightly weaker. The first table gives the amplitude b of a term b k^0.5 that is equal in both models and has no prior, for different windows (`src/winscan.py`; the window k <= 1 has a bad chi^2 for every form):

| window | form (a); chi^2/ndf | (a) with free k^(2 - 2 alpha) amplitude | form (b2) | (a) + b k^0.5, one free b for both models: alpha; chi^2/ndf | b | b in units of its error |
|---|---|---|---|---|---|---|
| k <= 0.4 | 0.2456(19); 141/161 | 0.2522(52) | 0.2589(111) | 0.2639(137); 138/160 | +0.21(0.16) | +1.3 |
| k <= 0.5 | 0.2453(18); 255/291 | 0.2484(31) | 0.2567(81) | 0.2576(88); 251/290 | +0.14(0.10) | +1.4 |
| k <= 0.6 | 0.2456(17); 565/525 | 0.2472(24) | 0.2552(73) | 0.2556(79); 561/524 | +0.12(0.09) | +1.3 |
| k <= 0.7 | 0.2453(16); 834/799 | 0.2470(23) | 0.2555(71) | 0.2563(76); 828/798 | +0.13(0.09) | +1.5 |
| k <= 0.8 | 0.2458(16); 1397/1211 | 0.2479(21) | 0.2568(64) | 0.2574(67); 1385/1210 | +0.14(0.08) | +1.8 |
| k <= 1 | 0.2459(13); 2769/2037 | 0.2467(15) | 0.2559(56) | 0.2550(57); 2757/2036 | +0.12(0.07) | +1.6 |

b is positive in all windows, by 1.3 to 1.8 standard errors (2.1 to 2.5 for k <= 0.8 if all modes are used, section 6c; with L <= 128 1.5 to 2.1, and 2.7 to 3.4 with all modes). The windows overlap, so these are not independent signs. alpha(4) grows with b along the line given in section 4 of the main text, and the published value needs b = 0.097 +- 0.022, which agrees with the values of all windows within their errors. At d = 2, where the first reference value needs no slow term, the same fit gives b = -0.004 +- 0.059; at d = 3 it gives 0.078 +- 0.062, at d = 5 0.09 +- 0.25 (term k^0.5 in all dimensions). The same windows at d = 5, where the powers show no sign of a slow term:

| window | form (a); chi^2/ndf | (a) with free k^(2 - 2 alpha) amplitude | form (b2) | (a) + b k^0.5, one free b for both models: alpha; chi^2/ndf | b | b in units of its error |
|---|---|---|---|---|---|---|
| k <= 0.5 | 0.1997(54); 101/89 | 0.1774(220) | 0.1925(222) | 0.1387(607); 101/88 | -0.56(0.56) | -1.0 |
| k <= 0.65 | 0.1983(45); 212/196 | 0.1981(114) | 0.1974(202) | 0.1919(325); 212/195 | -0.05(0.28) | -0.2 |
| k <= 0.8 | 0.2006(40); 366/337 | 0.2035(88) | 0.2063(190) | 0.2106(292); 365/336 | +0.09(0.25) | +0.3 |
| k <= 1 | 0.1994(34); 403/365 | 0.1993(83) | 0.2010(181) | 0.2001(252); 403/364 | +0.01(0.21) | +0.0 |

From form (a) with a free k^(2 - 2 alpha) amplitude the published value lies 1.7 to 2.8 errors away at d = 4 for k <= 0.5 to 0.8, 0.3 for k <= 0.4 and 4.1 for k <= 1, and 2.4 to 3.0 at d = 5.

The second table compares "published value with a slow term" and "no slow term" for fixed exponents w of the fast terms, the same in both. T is twice the logarithm of the likelihood ratio, negative in favour of the first (`src/s1s2.py`, with the two higher cubic terms):

| prior width of the k^w amplitude | w | -2 ln L without slow term, above its minimum | alpha without slow term | T | alpha with one free slow amplitude b | b | fall of -2 ln L by the slow term |
|---|---|---|---|---|---|---|---|
| 0.1 | 1.1 | 31.8 | 0.2468(23) | -1.3 | 0.2543(71) | +0.12 | 1.3 |
| 0.1 | 1.2 | 11.5 | 0.2465(21) | -1.6 | 0.2553(71) | +0.13 | 1.7 |
| 0.1 | 1.3 | 1.2 | 0.2463(19) | -2.1 | 0.2561(69) | +0.14 | 2.2 |
| 0.1 | 1.4 | 0.0 | 0.2461(17) | -2.7 | 0.2571(66) | +0.14 | 3.0 |
| 0.1 | 1.5 | 7.1 | 0.2457(16) | -3.5 | 0.2577(63) | +0.14 | 3.9 |
| 0.1 | 1.6 | 22.4 | 0.2452(13) | -4.5 | 0.2582(59) | +0.15 | 5.0 |
| 0.1 | 1.7 | 44.8 | 0.2447(11) | -5.8 | 0.2588(56) | +0.16 | 6.6 |
| none | 1.1 | 32.9 | 0.2477(26) | -0.6 | 0.2768(228) | +0.55 | 1.6 |
| none | 1.2 | 12.4 | 0.2476(24) | -0.8 | 0.2768(209) | +0.52 | 2.0 |
| none | 1.3 | 1.7 | 0.2475(23) | -0.9 | 0.2768(192) | +0.49 | 2.3 |
| none | 1.4 | 0.0 | 0.2476(21) | -1.0 | 0.2770(179) | +0.46 | 2.7 |
| none | 1.5 | 6.4 | 0.2476(20) | -1.2 | 0.2769(166) | +0.45 | 3.2 |
| none | 1.6 | 20.7 | 0.2475(19) | -1.4 | 0.2767(155) | +0.42 | 3.6 |
| none | 1.7 | 41.5 | 0.2475(18) | -1.6 | 0.2766(145) | +0.41 | 4.1 |

The exponents that the data prefer, w = 1.3 to 1.5, give T = -2.1 to -3.5 with the prior of width 0.1 on the amplitude of the k^w term, and -0.9 to -1.2 without it. The largest values belong to w = 1.6 and 1.7, which fit worse by 22 and 44 in -2 ln L. Without the prior the best fit is not the published value: it has b = +0.46 and alpha(4) = 0.2770(179) at w = 1.4. The same happens at d = 3 (main text, section 4). So the sign of a slow term does not fix its size.

**How often does such a sign occur by chance?** Synthetic block data with the design of the real data (L = 24 to 192) and a known b were fitted in the same way (`src/slowcal.py`, 300 sets per row; true alpha = 1/4; the amplitudes of the k^(2 - 2 alpha) terms are random: a part common to both models with the width in the first column and a part of half this width for each model):

| width of the true k^(2 - 2 alpha) amplitudes | true b (both models) | fitted b: mean | scatter | quoted error | b/error > 1 | > 2 | < -2 | >= 1.77 | alpha with free b: mean deviation | scatter | quoted error | form (b2): mean deviation | scatter | quoted error | within 1 / 2 errors |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | +0.00 | +0.001(0.004) | 0.064 | 0.075 | 0.13 | 0.00 | 0.01 | 0.01 | +0.0003(0.0003) | 0.0058 | 0.0063 | +0.0003(0.0003) | 0.0052 | 0.0061 | 0.76 / 0.99 |
| 0.05 | +0.10 | +0.101(0.004) | 0.064 | 0.075 | 0.68 | 0.18 | 0.00 | 0.29 | +0.0003(0.0003) | 0.0058 | 0.0063 | -0.0007(0.0003) | 0.0052 | 0.0061 | 0.73 / 0.98 |
| 0.1 | +0.00 | -0.002(0.006) | 0.095 | 0.075 | 0.19 | 0.07 | 0.07 | 0.09 | +0.0001(0.0004) | 0.0073 | 0.0063 | +0.0001(0.0004) | 0.0065 | 0.0061 | 0.68 / 0.93 |
| 0.1 | +0.10 | +0.098(0.006) | 0.095 | 0.075 | 0.62 | 0.26 | 0.01 | 0.34 | +0.0001(0.0004) | 0.0073 | 0.0063 | -0.0008(0.0004) | 0.0065 | 0.0061 | 0.66 / 0.94 |

Without a slow term b lies more than 2 errors above zero in 0 to 7 % of the sets and at least 1.77 errors above it, as in the real data, in 1 to 9 %. With a true b = 0.1, about what the published alpha(4) needs, the numbers are 18 to 26 % and 29 to 34 %. So the sign in the real data is unusual without a slow term, but not rare enough to establish one, and with b = 0.1 it would be normal. If the k^(2 - 2 alpha) amplitudes are as large as their prior allows (width 0.1), b scatters by 1.3 times its quoted error, so this error is then too small. In the same sets form (b2) has no bias (at most 0.0008), and 66 to 76 % of its values lie within 1 error, 93 to 99 % within 2.

## 7. Result for d = 5

### 7a. Data

The published value 0.232(7) rests on polymers with L <= 32. The largest size here is L = 64 (both models). (The widths behind the d-mer value 0.22(1), arXiv:0907.3297, cover L = 8 to 64, so against that value the lattices here are not larger.) "Total length" is the length of all stationary time series together in units of L^z.

| L | model | files | replicas | sites per block | total length / L^z | w^2 | P(1,0,..) rel. error | P(2,1,1,0..) | rel. error |
|---|---|---|---|---|---|---|---|---|---|
| 8 | m=1 | 1 | 32 | 1 | 282796 | 0.46234(0.00021) | 0.26 % | 8.04522e-05 | 0.02 % |
| 8 | m=0 | 1 | 32 | 1 | 288447 | 0.73922(0.00022) | 0.22 % | 1.10536e-04 | 0.02 % |
| 12 | m=1 | 1 | 32 | 1 | 53731 | 0.54004(0.00050) | 0.54 % | 7.41469e-05 | 0.04 % |
| 12 | m=0 | 1 | 32 | 1 | 56319 | 0.82362(0.00050) | 0.49 % | 9.17514e-05 | 0.06 % |
| 16 | m=1 | 2 | 16 | 1 | 29742 | 0.60601(0.00077) | 0.78 % | 7.72499e-05 | 0.06 % |
| 16 | m=0 | 2 | 16 | 1 | 32352 | 0.89459(0.00083) | 0.76 % | 9.07528e-05 | 0.06 % |
| 24 | m=1 | 8 | 8 | 1 | 20639 | 0.71185(0.00129) | 1.07 % | 8.66270e-05 | 0.08 % |
| 24 | m=0 | 8 | 8 | 1 | 25867 | 1.00982(0.00109) | 0.84 % | 9.71637e-05 | 0.08 % |
| 32 | m=1 | 16 | 16 | 1 | 9255 | 0.79925(0.00244) | 1.81 % | 9.54887e-05 | 0.18 % |
| 32 | m=0 | 16 | 16 | 1 | 11445 | 1.10007(0.00229) | 1.57 % | 1.05503e-04 | 0.15 % |
| 48 | m=1 | 8 | 8 | 32 | 1028 | 0.93978(0.00596) | 3.88 % | 1.11322e-04 | 0.27 % |
| 48 | m=0 | 16 | 16 | 32 | 2150 | 1.25308(0.00462) | 2.71 % | 1.20373e-04 | 0.28 % |
| 64 | m=1 | 16 | 16 | 32 | 162 | 1.03435(0.01209) | 7.51 % | 1.22510e-04 | 0.76 % |
| 64 | m=0 | 16 | 16 | 32 | 477 | 1.37321(0.00909) | 4.86 % | 1.33818e-04 | 0.45 % |

The errors come from the scatter of time blocks of 20 L^z. Run sets with fewer than 120 such blocks (L = 64) use shorter blocks (section 5). This rule was changed after the first L = 64 runs had been analysed: with the old rule the protocol fit gave 0.2028(45), chi^2 = 300, with the new one 0.2011(47), chi^2 = 289 (253 degrees of freedom). The third referee merged the new blocks by 2, 3 and 4 and obtained 0.2013(47), 0.2039(46) and 0.2022(47), so the choice does not matter at the level of the error.

The L = 64 runs have no visible drift in time: the first sixth of the recorded series deviates from the mean by -0.15(33) % (m = 0) and -0.23(88) % (m = 1), the last sixth by -0.60(43) % and +0.49(59) % (modes with |n|^2 <= 12, `src/burncheck.py`). The m = 1 set is short: 16 runs of 7 to 13 L^z each, 32 time blocks in total. The fits of L = 16 to 48 predict its powers and those of m = 0 at L = 64 (167 low modes) with a mean deviation of +0.0004(8) in ln P and chi^2 = 186 (`src/predict.py`).

### 7b. Effective exponents without any fit

alpha_eff = ln[P_n(b L)/P_n(L)] / (2 ln b) for pairs of sizes, with k = 2 pi |n|/L at the smaller size. A cell gives the measured value with its error and, after the slash, the value that the protocol fit of section 7c has for the same pair. Cells without a second value lie outside the fit window (k > 0.8 at the smaller size) or belong to modes that are excluded because of their large error:

| n | K4 | model | 16->32 | 24->48 | 32->64 |
|---|---|---|---|---|---|
| 10000 | +0.571 | m=1 | 0.162(0.014) / 0.155, k=0.39 | 0.169(0.029) / 0.177, k=0.26 | 0.067(0.056), k=0.20 |
| 10000 | +0.571 | m=0 | 0.139(0.013) / 0.143, k=0.39 | 0.154(0.021) / 0.171, k=0.26 | 0.162(0.037) / 0.182, k=0.20 |
| 20000 | +0.571 | m=1 | 0.078(0.007) / 0.073, k=0.79 | 0.140(0.014) / 0.132, k=0.52 | 0.100(0.022) / 0.158, k=0.39 |
| 20000 | +0.571 | m=0 | 0.040(0.007) / 0.039, k=0.79 | 0.100(0.011) / 0.112, k=0.52 | 0.136(0.016) / 0.145, k=0.39 |
| 30000 | +0.571 | m=1 | -0.109(0.005), k=1.18 | 0.052(0.009) / 0.052, k=0.79 | 0.103(0.019) / 0.105, k=0.59 |
| 30000 | +0.571 | m=0 | -0.157(0.004), k=1.18 | 0.007(0.007) / 0.018, k=0.79 | 0.056(0.010) / 0.082, k=0.59 |
| 21000 | +0.251 | m=1 | 0.113(0.002), k=0.88 | 0.162(0.004) / 0.158, k=0.59 | 0.165(0.011) / 0.175, k=0.44 |
| 21000 | +0.251 | m=0 | 0.075(0.002), k=0.88 | 0.134(0.003) / 0.136, k=0.59 | 0.165(0.006) / 0.161, k=0.44 |
| 11000 | +0.071 | m=1 | 0.179(0.005) / 0.177, k=0.56 | 0.178(0.011) / 0.189, k=0.37 | 0.179(0.022) / 0.194, k=0.28 |
| 11000 | +0.071 | m=0 | 0.153(0.004) / 0.158, k=0.56 | 0.187(0.010) / 0.179, k=0.37 | 0.194(0.016) / 0.188, k=0.28 |
| 22000 | +0.071 | m=1 | 0.129(0.002), k=1.11 | 0.170(0.004) / 0.169, k=0.74 | 0.171(0.009) / 0.182, k=0.56 |
| 22000 | +0.071 | m=0 | 0.068(0.002), k=1.11 | 0.140(0.003) / 0.139, k=0.74 | 0.167(0.005) / 0.163, k=0.56 |
| 21100 | +0.071 | m=1 | 0.153(0.001), k=0.96 | 0.181(0.002) / 0.180, k=0.64 | 0.180(0.006) / 0.189, k=0.48 |
| 21100 | +0.071 | m=0 | 0.109(0.001), k=0.96 | 0.155(0.002) / 0.156, k=0.64 | 0.171(0.003) / 0.173, k=0.48 |
| 22100 | -0.021 | m=1 | 0.156(0.001), k=1.18 | 0.189(0.002) / 0.186, k=0.79 | 0.192(0.004) / 0.194, k=0.59 |
| 22100 | -0.021 | m=0 | 0.091(0.001), k=1.18 | 0.153(0.002) / 0.154, k=0.79 | 0.174(0.003) / 0.173, k=0.59 |
| 21110 | -0.041 | m=1 | 0.180(0.001), k=1.04 | 0.196(0.002) / 0.196, k=0.69 | 0.197(0.005) / 0.200, k=0.52 |
| 21110 | -0.041 | m=0 | 0.128(0.001), k=1.04 | 0.171(0.002) / 0.169, k=0.69 | 0.181(0.003) / 0.183, k=0.52 |
| 11100 | -0.095 | m=1 | 0.199(0.003) / 0.199, k=0.68 | 0.211(0.006) / 0.202, k=0.45 | 0.212(0.015) / 0.202, k=0.34 |
| 11100 | -0.095 | m=0 | 0.171(0.002) / 0.173, k=0.68 | 0.183(0.004) / 0.189, k=0.45 | 0.198(0.008) / 0.194, k=0.34 |
| 11110 | -0.179 | m=1 | 0.219(0.002) / 0.219, k=0.79 | 0.220(0.004) / 0.214, k=0.52 | 0.206(0.011) / 0.210, k=0.39 |
| 11110 | -0.179 | m=0 | 0.189(0.002) / 0.187, k=0.79 | 0.194(0.003) / 0.198, k=0.52 | 0.198(0.005) / 0.200, k=0.39 |
| 11111 | -0.229 | m=1 | 0.232(0.003), k=0.88 | 0.232(0.005) / 0.223, k=0.59 | 0.210(0.011) / 0.217, k=0.44 |
| 11111 | -0.229 | m=0 | 0.192(0.002), k=0.88 | 0.207(0.004) / 0.204, k=0.59 | 0.202(0.008) / 0.204, k=0.44 |

At the same k, modes along the axes (K4 > 0) have a smaller alpha_eff than modes along diagonals (K4 < 0). This is the cubic correction of section 4a. The axis modes are still at 0.14 to 0.17 at the largest sizes, and some diagonal modes stay at 0.21 to 0.23. The fit, whose limit is alpha = 0.201, has nearly the same values at these sizes. So the table alone does not show the limit; the fit does.

### 7c. Protocol fit

Unedited output of `python3 src/protocol.py 5 1,0`:

```
sets {'1:8': 64, '1:12': 64, '1:16': 128, '1:24': 252, '1:32': 121, '1:48': 140, '1:64': 32, '0:8': 64, '0:12': 64, '0:16': 128, '0:24': 255, '0:32': 138, '0:48': 107, '0:64': 87}
PRIMARY                            alpha=0.2006 +- 0.0040 (stat 0.0031) (alpha-1/d)/err=+0.2 chi2/ndf=366/337 sd=0.015 w=1.599 rows=427
    A[0]=0.065(0.005) i2[1]=0.097(0.091) i2[0]=0.094(0.089) i4[1]=-0.000(0.023) i4[0]=-0.001(0.022) cw[1]=0.723(0.027) cw[0]=0.756(0.027) c4[1]=-0.086(0.036) c4[0]=-0.121(0.036) iw[1]=-0.046(0.083) iw[0]=0.057(0.084)
k<=0.6                             alpha=0.1988 +- 0.0045 (alpha-1/d)/err=-0.3 chi2/ndf=185/169 sd=0.01 w=1.602 rows=219
k<=1.0                             alpha=0.1994 +- 0.0034 (alpha-1/d)/err=-0.2 chi2/ndf=403/365 sd=0.015 w=1.601 rows=455
smallest size dropped              alpha=0.1982 +- 0.0042 (alpha-1/d)/err=-0.4 chi2/ndf=354/327 sd=0.015 w=1.604 rows=417
L>=12                              alpha=0.1999 +- 0.0040 (alpha-1/d)/err=-0.0 chi2/ndf=378/341 sd=0.015 w=1.600 rows=431
largest size dropped               alpha=0.1997 +- 0.0054 (alpha-1/d)/err=-0.1 chi2/ndf=120/114 sd=0.015 w=1.601 rows=148
model 1 alone                      alpha=0.2050 +- 0.0060 (alpha-1/d)/err=+0.8 chi2/ndf=157/126 sd=0.005 w=1.590 rows=213
model 0 alone                      alpha=0.1972 +- 0.0050 (alpha-1/d)/err=-0.6 chi2/ndf=140/127 sd=0.015 w=1.606 rows=214
terms i2,cw only                   alpha=0.2006 +- 0.0016 (alpha-1/d)/err=+0.4 chi2/ndf=388/337 sd=0.015 w=1.599 rows=427
k^w,cubic,d_n: w=2 (k^2 kept)      alpha=0.2006 +- 0.0032 (alpha-1/d)/err=+0.2 chi2/ndf=367/337 sd=0.02 w=2.000 rows=427
extra terms q,h                    alpha=0.2007 +- 0.0040 (alpha-1/d)/err=+0.2 chi2/ndf=342/337 sd=0.015 w=1.599 rows=427
iw prior .05                       alpha=0.2002 +- 0.0034 (alpha-1/d)/err=+0.1 chi2/ndf=367/337 sd=0.015 w=1.600 rows=427
iw prior .2                        alpha=0.2014 +- 0.0054 (alpha-1/d)/err=+0.3 chi2/ndf=365/337 sd=0.015 w=1.597 rows=427
slow term k^1 prior .05            alpha=0.2012 +- 0.0051 (alpha-1/d)/err=+0.2 chi2/ndf=365/337 sd=0.015 w=1.598 rows=427
|n|>=2                             alpha=0.2012 +- 0.0043 (alpha-1/d)/err=+0.3 chi2/ndf=341/311 sd=0.015 w=1.598 rows=398
|n|>=2.4                           alpha=0.1988 +- 0.0047 (alpha-1/d)/err=-0.2 chi2/ndf=309/279 sd=0.015 w=1.602 rows=362
sd=0.03 fixed                      alpha=0.1995 +- 0.0042 (alpha-1/d)/err=-0.1 chi2/ndf=322/337 sd=0.03 w=1.601 rows=427
sd=0.005 fixed                     alpha=0.2002 +- 0.0038 (alpha-1/d)/err=+0.0 chi2/ndf=445/337 sd=0.005 w=1.600 rows=427
--- additional variations, not part of the protocol fixed at 08:59
d_n width ~ (2/|n|)^1              alpha=0.2014 +- 0.0040 (alpha-1/d)/err=+0.3 chi2/ndf=387/337 sd=0.02 w=1.597 rows=427
d_n width ~ (2/|n|)^2              alpha=0.2017 +- 0.0040 (alpha-1/d)/err=+0.4 chi2/ndf=396/337 sd=0.03 w=1.597 rows=427
d_n nearly free (sd=0.1)           alpha=0.1973 +- 0.0045 (alpha-1/d)/err=-0.6 chi2/ndf=284/337 sd=0.1 w=1.605 rows=427
no d_n (sd=0)                      alpha=0.1975 +- 0.0036 (alpha-1/d)/err=-0.7 chi2/ndf=515/337 sd=1e-06 w=1.605 rows=427
k^w,cubic,d_n: w=1.0 (k^2 kept)    alpha=0.2013 +- 0.0070 (alpha-1/d)/err=+0.2 chi2/ndf=358/337 sd=0.015 w=1.000 rows=427
k^w,cubic,d_n: w=1.3 (k^2 kept)    alpha=0.2008 +- 0.0054 (alpha-1/d)/err=+0.1 chi2/ndf=358/337 sd=0.015 w=1.300 rows=427
k<=0.8, |n|<=4                     alpha=0.1982 +- 0.0044 (alpha-1/d)/err=-0.4 chi2/ndf=194/169 sd=0.015 w=1.604 rows=203
```

### 7d. Other forms of the isotropic correction

In the next table only the isotropic part of the correction is changed; cubic terms, d_n and window are those of the protocol. Numbers in brackets after a term are prior widths; terms without a number are free. dREML is -2 ln(restricted likelihood) relative to the protocol form (`src/forms.py`; the amplitudes of all terms are in `tables/d5_forms.txt`). For forms with a different number of free powers it depends on the unit of k, so differences of a few units between such forms mean nothing; chi^2 is the safer guide.

| isotropic part | alpha | chi2/ndf (p) | dREML | alpha - 1/d in errors |
|---|---|---|---|---|
| protocol: k^2, k^4 (.05), k^w (.1) | 0.2006(0.0040) | 366/337 (0.13) | +0.0 | +0.2 |
| k^2, k^4 (.05), k^w free | 0.2035(0.0088) | 365/335 (0.13) | +8.6 | +0.4 |
| protocol + k^1 (prior .1) | 0.2020(0.0072) | 365/337 (0.14) | +0.9 | +0.3 |
| protocol + k^1 (prior .3) | 0.2047(0.0120) | 365/337 (0.14) | +3.5 | +0.4 |
| protocol + k^1 (.3) + k^.5 (.3) | 0.2065(0.0192) | 364/337 (0.15) | +4.8 | +0.3 |
| k^2 only | 0.1994(0.0016) | 376/337 (0.07) | +3.5 | -0.3 |
| k^w only, w=2-2alpha | 0.2073(0.0019) | 366/337 (0.13) | -7.6 | +3.9 |
| k^1.07 only (published omega) | 0.2252(0.0026) | 383/337 (0.04) | +8.2 | +9.7 |
| w=1.07 in every term, no k^2 | 0.2254(0.0026) | 378/337 (0.06) | +8.6 | +9.6 |
| one power k^q, q free: q=1.56(0.13), best 1.6 | 0.2082(0.0037) | 366/337 (0.13) | -7.5 | +2.2 |
| one power k^q, q free, + k^4 (.05): q=0.94(0.41), best 0.5 | 0.2218(0.0153) | 365/337 (0.14) | -5.7 | +1.4 |

The forms with k^2 and at least one other isotropic term give values between 0.20 and 0.21. The forms with a single isotropic power give more when the power is slow: k^1.07, the published omega, gives 0.225. chi^2 disfavours it by 17 against form (a), but does not reject a single power near 1.6. The reasons not to use them are:

- A k^2 form factor must be present (section 4b). A single power can only be an effective description of k^2 and a second term.
- Their values depend on the fit window, those of form (a) do not (section 6h).
- At d = 2, where alpha is known, the forms with one slow power give a too large alpha, also when the data are weighted as at d = 5; the protocol form agrees within its error (section 10).

The tests of section 9 do not exclude such a slow term. They limit the differences between models, not a term that all models share.

The second isotropic term can also be given any exponent p and any prior width (k^2 and k^4 stay in the fit, `src/slowp.py`):

| second isotropic term | prior width 0.1 | prior width 0.2 | prior width 0.3 | prior width 1.0 | -2lnREML at .1, .3 | chi2 at .3 |
|---|---|---|---|---|---|---|
| k^0.5 | 0.2019(0.0086) | 0.2041(0.0147) | 0.2064(0.0190) | 0.2123(0.0272) | -3473.4, -3471.1 | 365/337 |
| k^1.0 | 0.2019(0.0070) | 0.2036(0.0103) | 0.2047(0.0120) | 0.2062(0.0140) | -3473.6, -3470.9 | 365/337 |
| k^1.2 | 0.2015(0.0059) | 0.2029(0.0085) | 0.2037(0.0099) | 0.2050(0.0116) | -3473.9, -3471.4 | 365/337 |
| k^1.3 | 0.2013(0.0054) | 0.2025(0.0077) | 0.2033(0.0090) | 0.2045(0.0107) | -3474.0, -3471.7 | 365/337 |
| k^1.4 | 0.2011(0.0049) | 0.2021(0.0069) | 0.2028(0.0081) | 0.2040(0.0098) | -3474.2, -3472.1 | 365/337 |
| k^1.5 | 0.2009(0.0044) | 0.2017(0.0061) | 0.2024(0.0073) | 0.2036(0.0091) | -3474.3, -3472.5 | 365/337 |
| k^1.6 | 0.2006(0.0040) | 0.2014(0.0053) | 0.2019(0.0064) | 0.2032(0.0084) | -3474.3, -3473.1 | 365/337 |
| k^1.8 | 0.2002(0.0034) | 0.2006(0.0039) | 0.2009(0.0045) | 0.2023(0.0068) | -3474.2, -3474.1 | 366/337 |

### 7e. Result

| isotropic terms besides k^2 and k^4 (prior 0.05) | window | alpha(5) | (alpha - 1/5)/error | upper limit, 95 % | distance to the published 0.232(7) |
|---|---|---|---|---|---|
| **(a) protocol:** k^(2 - 2 alpha), prior width 0.1 | k <= 0.8 | 0.2006 +- 0.0040 | +0.2 | 0.207 | 3.9 errors |
| the same | k <= 0.6 | 0.1988 +- 0.0045 | -0.3 | 0.206 | 4.0 errors |
| the same | k <= 1.0 | 0.1994 +- 0.0034 | -0.2 | 0.205 | 4.2 errors |
| k^(2 - 2 alpha), free amplitude | k <= 0.8 | 0.2035 +- 0.0088 | +0.4 | 0.218 | 2.5 errors |
| **(b)** protocol + k^1, prior width 0.3 | k <= 0.8 | 0.2047 +- 0.0120 | +0.4 | 0.224 | 2.0 errors |
| the same | k <= 0.6 | 0.1994 +- 0.0147 | -0.0 | 0.224 | 2.0 errors |
| the same | k <= 1.0 | 0.2000 +- 0.0113 | +0.0 | 0.219 | 2.4 errors |
| the same with prior width 0.1 (size allowed by the data at d = 2 and 4, section 9g) | k <= 0.8 | 0.2020 +- 0.0072 | +0.3 | 0.214 | 3.0 errors |
| protocol + k^1, free amplitude | k <= 0.8 | 0.2064 +- 0.0144 | +0.5 | 0.230 | 1.6 errors |
| **(b2)** protocol + k^0.5, prior width 0.3 (main form since 17:55 UTC; all variations in solution.md, section 6) | k <= 0.8 | 0.2064 +- 0.0191 | +0.3 | 0.238 | 1.3 errors |
| k^1.4, prior width 0.3 | k <= 0.8 | 0.2028 +- 0.0081 | +0.3 | 0.216 | 2.7 errors |
| (a) with two higher cubic terms, K4^2 k^(2 omega) and K6 k^4 | k <= 0.8 | 0.2007 +- 0.0040 | +0.2 | 0.207 | 3.9 errors |
| (b) with the same two terms | k <= 0.8 | 0.2020 +- 0.0120 | +0.2 | 0.222 | 2.1 errors |
| one power k^q in place of all isotropic terms, q = 1.57(0.13) | k <= 0.8 | 0.2076 +- 0.0036 | +2.1 | 0.213 | 3.1 errors |

The last column uses the combined error of both values. "Free" means without a prior. The last row is a form without a separate k^2 term and is not used for the reasons given in 7d.

## 8. Result for d = 6

### 8a. Data

The published value 0.197(8) rests on polymers with L <= 32. The sizes here are L = 12 to 48 (m = 1 up to L = 32); m = 2 and 3 were run at L = 12, 16 and 24 for the ratio tests only. "Total length" is the length of all stationary time series together in units of L^z.

| L | model | files | replicas | sites per block | total length / L^z | w^2 | P(1,0,..) rel. error | P(2,1,1,0..) | rel. error |
|---|---|---|---|---|---|---|---|---|---|
| 8 | m=1 | 1 | 16 | 1 | 50753 | 0.42122(0.00047) | 0.81 % | 2.53826e-05 | 0.04 % |
| 12 | m=1 | 2 | 16 | 1 | 13085 | 0.47796(0.00087) | 1.34 % | 2.18535e-05 | 0.09 % |
| 12 | m=0 | 2 | 16 | 1 | 15800 | 0.75285(0.00072) | 1.07 % | 2.61603e-05 | 0.09 % |
| 16 | m=1 | 6 | 6 | 1 | 8491 | 0.52340(0.00117) | 1.68 % | 2.18940e-05 | 0.16 % |
| 16 | m=0 | 6 | 6 | 1 | 11972 | 0.80255(0.00113) | 1.51 % | 2.50275e-05 | 0.13 % |
| 24 | m=1 | 16 | 16 | 64 | 1758 | 0.59784(0.00277) | 3.65 % | 2.36200e-05 | 0.22 % |
| 24 | m=0 | 16 | 16 | 64 | 3204 | 0.88223(0.00234) | 2.89 % | 2.58729e-05 | 0.16 % |
| 32 | m=1 | 4 | 4 | 64 | 609 | 0.66359(0.00489) | 5.52 % | 2.53642e-05 | 0.32 % |
| 32 | m=0 | 4 | 4 | 64 | 750 | 0.94762(0.00468) | 5.17 % | 2.74176e-05 | 0.33 % |
| 48 | m=0 | 2 | 2 | 729 | 96 | 1.03464(0.00880) | 8.88 % | 3.02160e-05 | 0.82 % |

### 8b. Effective exponents without any fit

As in section 7b: measured value with its error and, after the slash, the value of the protocol fit for the same pair of sizes.

| n | K4 | model | 12->24 | 16->32 | 24->48 |
|---|---|---|---|---|---|
| 100000 | +0.625 | m=1 | 0.096(0.028) / 0.083, k=0.52 | 0.165(0.042), k=0.39 | - |
| 100000 | +0.625 | m=0 | 0.098(0.022) / 0.069, k=0.52 | 0.127(0.039), k=0.39 | 0.042(0.067), k=0.26 |
| 200000 | +0.625 | m=1 | -0.049(0.015), k=1.05 | 0.052(0.030) / 0.016, k=0.79 | - |
| 200000 | +0.625 | m=0 | -0.096(0.011), k=1.05 | 0.036(0.023) / -0.007, k=0.79 | 0.034(0.031) / 0.065, k=0.52 |
| 300000 | +0.625 | m=1 | - | -0.178(0.019), k=1.18 | - |
| 300000 | +0.625 | m=0 | - | -0.249(0.013), k=1.18 | - |
| 210000 | +0.305 | m=1 | 0.003(0.004), k=1.17 | 0.072(0.007), k=0.88 | - |
| 210000 | +0.305 | m=0 | -0.053(0.003), k=1.17 | 0.035(0.006), k=0.88 | 0.088(0.009) / 0.097, k=0.59 |
| 110000 | +0.125 | m=1 | 0.124(0.010) / 0.121, k=0.74 | 0.161(0.016) / 0.140, k=0.56 | - |
| 110000 | +0.125 | m=0 | 0.103(0.007) / 0.099, k=0.74 | 0.133(0.014) / 0.127, k=0.56 | 0.110(0.033) / 0.151, k=0.37 |
| 220000 | +0.125 | m=1 | -0.010(0.003), k=1.48 | 0.071(0.005), k=1.11 | - |
| 220000 | +0.125 | m=0 | -0.087(0.002), k=1.48 | 0.021(0.004), k=1.11 | 0.117(0.010) / 0.106, k=0.74 |
| 211000 | +0.125 | m=1 | 0.056(0.002), k=1.28 | 0.106(0.003), k=0.96 | - |
| 211000 | +0.125 | m=0 | -0.008(0.001), k=1.28 | 0.066(0.003), k=0.96 | 0.112(0.006) / 0.118, k=0.64 |
| 221000 | +0.032 | m=1 | - | 0.106(0.002), k=1.18 | - |
| 221000 | +0.032 | m=0 | - | 0.051(0.002), k=1.18 | 0.119(0.004) / 0.118, k=0.79 |
| 211100 | +0.013 | m=1 | 0.097(0.001), k=1.39 | 0.136(0.002), k=1.04 | - |
| 211100 | +0.013 | m=0 | 0.024(0.001), k=1.39 | 0.090(0.002), k=1.04 | 0.134(0.004) / 0.135, k=0.69 |
| 111000 | -0.042 | m=1 | 0.154(0.004), k=0.91 | 0.171(0.008) / 0.164, k=0.68 | - |
| 111000 | -0.042 | m=0 | 0.114(0.003), k=0.91 | 0.143(0.006) / 0.144, k=0.68 | 0.160(0.014) / 0.162, k=0.45 |
| 111100 | -0.125 | m=1 | 0.180(0.003), k=1.05 | 0.188(0.004) / 0.184, k=0.79 | - |
| 111100 | -0.125 | m=0 | 0.128(0.002), k=1.05 | 0.157(0.004) / 0.157, k=0.79 | 0.169(0.009) / 0.173, k=0.52 |
| 111110 | -0.175 | m=1 | 0.199(0.002), k=1.17 | 0.197(0.003), k=0.88 | - |
| 111110 | -0.175 | m=0 | 0.138(0.002), k=1.17 | 0.171(0.003), k=0.88 | 0.179(0.006) / 0.179, k=0.59 |

As at d = 4 and 5, axis modes (K4 > 0) have small and diagonal modes (K4 < 0) larger effective exponents, and within the errors all of them rise with L. The cubic amplitude is of the same size as at d = 5 or somewhat larger (0.94 +- 0.07 and 0.99 +- 0.08 for m = 1 and 0, against 0.72 +- 0.03 and 0.76 +- 0.03). It matters at these sizes: between L = 16 and 32 the lowest axis mode grows with an effective exponent of only 0.17(4) (m = 1) and 0.13(4) (m = 0).

**Comparison with forecasts.** Before any run with L = 32 or 48 was analysed, the fits to L = 12 to 24 were used to forecast the effective exponents between L = 24 and the larger size, averaged over directions such that the cubic term cancels (19:36 UTC, data/an/pred_d6_24_32_1936.txt and pred_d6_24_48_1936.txt). The first table repeats this calculation and adds the measured values:

| form | alpha of the fit | predicted alpha_eff, m=1 | predicted alpha_eff, m=0 |
|---|---|---|---|
| protocol | 0.1591(204) | 0.1575(110) | 0.1409(105) |
| protocol, k^w free | 0.1568(1098) | 0.1552(139) | 0.1421(127) |
| protocol + k^1 (.3) | 0.1580(349) | 0.1552(125) | 0.1423(111) |
| protocol + k^0.5 (.3), form (b2) | 0.1579(355) | 0.1549(126) | 0.1425(112) |
| k^2 only | 0.1593(188) | 0.1581(103) | 0.1405(103) |
| k^w only | 0.1632(215) | 0.1599(105) | 0.1399(104) |
| k^1.6 only | 0.1644(223) | 0.1603(105) | 0.1397(104) |
| k^1.07 only | 0.1770(312) | 0.1635(108) | 0.1383(107) |
| **measured** | | 0.1693(173) | 0.1596(140) |

The measured values are higher than the forecasts of form (a) by 0.6 combined errors for m = 1 and 1.1 for m = 0. The forms differ by much less than the errors, so this comparison tests the runs and not the forms. Forecast and measurement share the data at L = 24 in this table. The next one compares ln P_n(32) itself with its forecast, so that nothing is shared (explained in section 6f):

| form | alpha of the fit | m=1: 100 x (measured - predicted), z | m=0: 100 x (measured - predicted), z | chi^2 of these averages | all orbits: chi^2/number | ln of the predictive density, relative to form (a) |
|---|---|---|---|---|---|---|
| (a) k^2 + k^w (.1) | 0.1591(204) | +0.88(1.21), +0.7 | +1.01(1.05), +1.0 | 1.1 for 2 | 3/8 | +0.0 |
| k^2 + k^w free | 0.1568(1098) | +1.03(1.33), +0.8 | +0.93(1.14), +0.8 | 0.9 for 2 | 4/8 | -0.6 |
| (b) = (a) + k^1 (.3) | 0.1580(349) | +1.02(1.27), +0.8 | +0.92(1.08), +0.9 | 1.1 for 2 | 4/8 | -0.2 |
| (b2) = (a) + k^0.5 (.3) | 0.1579(355) | +1.05(1.27), +0.8 | +0.90(1.08), +0.8 | 1.1 for 2 | 4/8 | -0.3 |
| k^2 only | 0.1593(188) | +0.83(1.18), +0.7 | +1.04(1.04), +1.0 | 1.1 for 2 | 3/8 | +0.1 |
| k^w only | 0.1632(215) | +0.72(1.19), +0.6 | +1.09(1.04), +1.0 | 1.1 for 2 | 4/8 | +0.1 |
| k^1.6 only | 0.1644(223) | +0.69(1.19), +0.6 | +1.10(1.05), +1.1 | 1.1 for 2 | 4/8 | +0.0 |
| k^1.07 only | 0.1770(312) | +0.49(1.20), +0.4 | +1.19(1.06), +1.1 | 1.3 for 2 | 4/8 | -0.1 |
| published alpha 0.197 +- 0.008 with a common slow term, b = +0.270 | 0.1970 | +0.82(1.20), +0.7 | +0.95(1.04), +0.9 | 1.0 for 2 | 3/8 | +0.0 |

**Second test: L = 48, m = 0 only.** These forecasts were saved at 22:16 UTC on 31 December from the fits to L = 12 to 32 (`data/an/pred_d6_32_48_2216.txt`, `data/an/pred_d6_24_48_2216.txt`), before the runs with L = 48 started (01:35 UTC on 1 January). The test of ln P_n(48):

| form | alpha of the fit | m=0: 100 x (measured - predicted), z | chi^2 of these averages | all orbits: chi^2/number | ln of the predictive density, relative to form (a) |
|---|---|---|---|---|---|
| (a) k^2 + k^w (.1) | 0.1871(127) | -1.02(0.74), -1.4 | 1.9 for 1 | 12/13 | +0.0 |
| k^2 + k^w free | 0.1689(595) | -0.85(0.86), -1.0 | 1.0 for 1 | 12/13 | -0.7 |
| (b) = (a) + k^1 (.3) | 0.1848(295) | -0.97(0.77), -1.3 | 1.6 for 1 | 12/13 | +0.1 |
| (b2) = (a) + k^0.5 (.3) | 0.1859(311) | -0.97(0.77), -1.3 | 1.6 for 1 | 12/13 | +0.1 |
| k^2 only | 0.1876(98) | -1.05(0.71), -1.5 | 2.2 for 1 | 13/13 | -0.1 |
| k^w only | 0.1975(115) | -1.00(0.72), -1.4 | 1.9 for 1 | 13/13 | -0.2 |
| k^1.6 only | 0.1977(115) | -1.00(0.72), -1.4 | 1.9 for 1 | 13/13 | -0.2 |
| k^1.07 only | 0.2217(174) | -0.86(0.77), -1.1 | 1.3 for 1 | 14/13 | -1.2 |
| published alpha 0.197 +- 0.008 with a common slow term, b = +0.069 | 0.1969 | -1.05(0.72), -1.5 | 2.1 for 1 | 13/13 | -0.2 |

The effective exponents between L = 32 and 48, averaged as above (first column: alpha of the fit to L = 12 to 32):

| form | alpha of the fit | predicted alpha_eff, m=1 | predicted alpha_eff, m=0 |
|---|---|---|---|
| protocol | 0.1871(127) | 0.1709(61) | 0.1560(60) |
| protocol, k^w free | 0.1689(595) | 0.1700(80) | 0.1542(78) |
| protocol + k^1 (.3) | 0.1848(295) | 0.1713(68) | 0.1554(64) |
| protocol + k^0.5 (.3), form (b2) | 0.1859(311) | 0.1715(68) | 0.1554(64) |
| k^2 only | 0.1876(98) | 0.1707(56) | 0.1563(56) |
| k^w only | 0.1975(115) | 0.1728(58) | 0.1559(58) |
| k^1.6 only | 0.1977(115) | 0.1729(58) | 0.1559(58) |
| k^1.07 only | 0.2217(174) | 0.1758(64) | 0.1547(64) |
| **measured** | | - | 0.1434(63) |

- The measured effective exponent between L = 32 and 48 is 0.1434(63). The saved forecasts are 0.1560(60) for form (a), 0.1554(64) for form (b2), 0.1563(56) for k^2 alone, 0.1559(58) for k^(2 - 2 alpha) alone and 0.1547(64) for k^1.07 alone. The measured value is lower than all of them, by 1.3 to 1.5 combined errors. The forecasts differ from each other by much less than their errors, so this test checks the runs and the forecast as a whole and cannot choose between the forms. The other saved forecast, between L = 24 and 48 (`tables/d6_pred48.txt`), is 0.1433(43) in form (a) and 0.1429(46) in form (b2); measured is 0.1364(34), lower by 1.3 and 1.1 combined errors. In both comparisons forecast and measurement share the data at the smaller size; the test of ln P_n(48) above shares nothing.
- ln P_n(48), averaged over directions, deviates by z = -1.4 from the forecast of form (a) and by -1.3 from that of form (b2). For all 13 modes with k <= 0.8 chi^2 is 12 in form (a) and 12 in form (b2); the errors come from few blocks.

### 8c. Protocol fit

Unedited output of `python3 src/protocol.py 6 1,0`:

```
sets {'1:8': 64, '1:12': 128, '1:16': 363, '1:24': 167, '1:32': 115, '0:12': 128, '0:16': 374, '0:24': 152, '0:32': 142, '0:48': 26}
PRIMARY                            alpha=0.1753 +- 0.0091 (stat 0.0061) (alpha-1/d)/err=+0.9 chi2/ndf=90/97 sd=0.01 w=1.649 rows=135
    A[0]=0.061(0.009) i2[1]=0.070(0.106) i2[0]=0.141(0.104) i4[1]=-0.008(0.035) i4[0]=-0.005(0.034) cw[1]=0.938(0.075) cw[0]=0.989(0.076) c4[1]=-0.297(0.098) c4[0]=-0.377(0.097) iw[1]=-0.001(0.095) iw[0]=0.005(0.096)
k<=0.6                             alpha=0.1698 +- 0.0134 (alpha-1/d)/err=+0.2 chi2/ndf=28/41 sd=0.005 w=1.660 rows=62
k<=1.0                             alpha=0.1789 +- 0.0074 (alpha-1/d)/err=+1.7 chi2/ndf=167/165 sd=0.01 w=1.642 rows=226
smallest size dropped              alpha=0.1686 +- 0.0091 (alpha-1/d)/err=+0.2 chi2/ndf=91/93 sd=0.005 w=1.663 rows=131
L>=8                               alpha=0.1741 +- 0.0093 (alpha-1/d)/err=+0.8 chi2/ndf=83/98 sd=0.015 w=1.652 rows=136
largest size dropped               alpha=0.1871 +- 0.0127 (alpha-1/d)/err=+1.6 chi2/ndf=36/48 sd=0.02 w=1.626 rows=68
model 1 alone                      alpha=0.1786 +- 0.0161 (alpha-1/d)/err=+0.7 chi2/ndf=18/17 sd=0.005 w=1.643 rows=34
model 0 alone                      alpha=0.1737 +- 0.0110 (alpha-1/d)/err=+0.6 chi2/ndf=55/48 sd=0.01 w=1.653 rows=83
terms i2,cw only                   alpha=0.1767 +- 0.0055 (alpha-1/d)/err=+1.8 chi2/ndf=93/97 sd=0.015 w=1.647 rows=135
k^w,cubic,d_n: w=2 (k^2 kept)      alpha=0.1749 +- 0.0085 (alpha-1/d)/err=+1.0 chi2/ndf=92/97 sd=0.01 w=2.000 rows=135
extra terms q,h                    alpha=0.1769 +- 0.0089 (alpha-1/d)/err=+1.1 chi2/ndf=83/97 sd=0.005 w=1.646 rows=135
iw prior .05                       alpha=0.1752 +- 0.0086 (alpha-1/d)/err=+1.0 chi2/ndf=90/97 sd=0.01 w=1.650 rows=135
iw prior .2                        alpha=0.1756 +- 0.0108 (alpha-1/d)/err=+0.8 chi2/ndf=90/97 sd=0.01 w=1.649 rows=135
slow term k^1 prior .05            alpha=0.1754 +- 0.0102 (alpha-1/d)/err=+0.9 chi2/ndf=90/97 sd=0.01 w=1.649 rows=135
|n|>=2                             alpha=0.1739 +- 0.0099 (alpha-1/d)/err=+0.7 chi2/ndf=80/78 sd=0.005 w=1.652 rows=113
|n|>=2.4                           alpha=0.1703 +- 0.0110 (alpha-1/d)/err=+0.3 chi2/ndf=57/58 sd=0.005 w=1.659 rows=89
sd=0.03 fixed                      alpha=0.1743 +- 0.0097 (alpha-1/d)/err=+0.8 chi2/ndf=66/97 sd=0.03 w=1.651 rows=135
sd=0.005 fixed                     alpha=0.1737 +- 0.0089 (alpha-1/d)/err=+0.8 chi2/ndf=103/97 sd=0.005 w=1.653 rows=135
--- additional variations, not part of the protocol fixed at 08:59
d_n width ~ (2/|n|)^1              alpha=0.1735 +- 0.0094 (alpha-1/d)/err=+0.7 chi2/ndf=83/97 sd=0.015 w=1.653 rows=135
d_n width ~ (2/|n|)^2              alpha=0.1723 +- 0.0096 (alpha-1/d)/err=+0.6 chi2/ndf=81/97 sd=0.02 w=1.655 rows=135
d_n nearly free (sd=0.1)           alpha=0.1722 +- 0.0100 (alpha-1/d)/err=+0.5 chi2/ndf=52/97 sd=0.1 w=1.656 rows=135
no d_n (sd=0)                      alpha=0.1714 +- 0.0087 (alpha-1/d)/err=+0.5 chi2/ndf=115/97 sd=1e-06 w=1.657 rows=135
k^w,cubic,d_n: w=1.0 (k^2 kept)    alpha=0.1772 +- 0.0124 (alpha-1/d)/err=+0.8 chi2/ndf=87/97 sd=0.015 w=1.000 rows=135
k^w,cubic,d_n: w=1.3 (k^2 kept)    alpha=0.1759 +- 0.0108 (alpha-1/d)/err=+0.9 chi2/ndf=92/97 sd=0.01 w=1.300 rows=135
k<=0.8, |n|<=4                     alpha=0.1753 +- 0.0091 (alpha-1/d)/err=+0.9 chi2/ndf=90/97 sd=0.01 w=1.649 rows=135
```

The largest excess over 1/6 is 1.8 errors, in the row with the terms i2 and cw only. It is 1.7 errors with the window k <= 1.0, 1.6 without the largest size and 1.1 or less in all other rows.

### 8d. Other forms of the isotropic correction

The tables are explained in section 7d.

| isotropic part | alpha | chi2/ndf (p) | dREML | alpha - 1/d in errors |
|---|---|---|---|---|
| protocol: k^2, k^4 (.05), k^w (.1) | 0.1753(0.0091) | 90/97 (0.69) | +0.0 | +0.9 |
| k^2, k^4 (.05), k^w free | 0.1814(0.0274) | 90/95 (0.64) | +6.6 | +0.5 |
| protocol + k^1 (prior .1) | 0.1757(0.0127) | 90/97 (0.69) | +0.8 | +0.7 |
| protocol + k^1 (prior .3) | 0.1777(0.0245) | 90/97 (0.69) | +2.7 | +0.5 |
| protocol + k^1 (.3) + k^.5 (.3) | 0.1785(0.0338) | 90/97 (0.69) | +3.5 | +0.3 |
| k^2 only | 0.1738(0.0051) | 90/97 (0.69) | -2.5 | +1.4 |
| k^w only, w=2-2alpha | 0.1824(0.0060) | 90/97 (0.68) | -3.2 | +2.6 |
| k^1.07 only (published omega) | 0.2068(0.0085) | 93/97 (0.59) | -2.6 | +4.7 |
| w=1.07 in every term, no k^2 | 0.2074(0.0084) | 99/97 (0.43) | +1.0 | +4.8 |
| one power k^q, q free: q=1.58(0.51), best 1.5 | 0.1904(0.0233) | 91/97 (0.66) | -3.3 | +1.0 |
| one power k^q, q free, + k^4 (.05): q=1.03(0.59), best 0.5 | 0.2133(0.0365) | 91/97 (0.66) | -5.5 | +1.3 |

| second isotropic term | prior width 0.1 | prior width 0.2 | prior width 0.3 | prior width 1.0 | -2lnREML at .1, .3 | chi2 at .3 |
|---|---|---|---|---|---|---|
| k^0.5 | 0.1755(0.0128) | 0.1760(0.0204) | 0.1767(0.0283) | 0.1823(0.0631) | -927.1, -925.3 | 90/97 |
| k^1.0 | 0.1756(0.0123) | 0.1766(0.0187) | 0.1777(0.0244) | 0.1819(0.0392) | -927.2, -925.2 | 90/97 |
| k^1.2 | 0.1756(0.0113) | 0.1764(0.0164) | 0.1775(0.0210) | 0.1813(0.0331) | -927.3, -925.5 | 90/97 |
| k^1.3 | 0.1755(0.0108) | 0.1763(0.0152) | 0.1772(0.0192) | 0.1809(0.0306) | -927.4, -925.7 | 90/97 |
| k^1.4 | 0.1754(0.0103) | 0.1761(0.0139) | 0.1770(0.0174) | 0.1806(0.0283) | -927.5, -926.0 | 90/97 |
| k^1.5 | 0.1754(0.0098) | 0.1759(0.0126) | 0.1766(0.0156) | 0.1801(0.0260) | -927.7, -926.3 | 90/97 |
| k^1.6 | 0.1753(0.0093) | 0.1757(0.0114) | 0.1763(0.0137) | 0.1795(0.0236) | -927.8, -926.7 | 90/97 |
| k^1.8 | 0.1752(0.0087) | 0.1753(0.0093) | 0.1755(0.0102) | 0.1776(0.0172) | -927.9, -927.5 | 90/97 |

At d = 6 the data do not distinguish the forms: chi^2 is between 90 and 99 for 95 to 97 degrees of freedom in all rows. The forms with one slow power (k^1.07, or a free power) give values of 0.19 to 0.21, as at d = 5, and are not used for the reasons given in section 7d. The slow terms are determined by their priors: with a prior width of 1 the error of alpha(6) is between 0.02 (k^1.8) and 0.06 (k^0.5).

**One isotropic power alone, with a given exponent** (`src/powprof.py`; the last number of each cell is -2 ln L minus its minimum over all exponents):

| d | k^0.5: alpha; -2 ln L minus its minimum | k^1: alpha; -2 ln L minus its minimum | k^1.5: alpha; -2 ln L minus its minimum | k^2: alpha; -2 ln L minus its minimum | k^2.5: alpha; -2 ln L minus its minimum |
|---|---|---|---|---|---|
| 4 | 0.3142(10); 2335.9 | 0.2678(5); 679.6 | 0.2518(4); 40.7 | 0.2436(3); 119.5 | 0.2386(3); 694.3 |
| 5 | 0.2868(51); 87.4 | 0.2290(28); 22.3 | 0.2095(20); 0.2 | 0.1994(16); 10.3 | 0.1933(14); 43.9 |
| 6 | 0.2857(169); 6.5 | 0.2117(91); 2.2 | 0.1866(65); 0.3 | 0.1738(51); 0.2 | 0.1659(44); 1.6 |

At d = 4 and 5 the data determine the exponent (1.5 to 1.7). At d = 6 they determine it only weakly: k^0.5 alone is disfavoured (-2 ln L higher by 6.5), but the exponents 1 to 2.5 differ by at most 2.2, while alpha(6) goes from 0.2117(91) to 0.1659(44). A free single power therefore gives no useful value of alpha(6).

**Ratio of the two main models** (section 6e):

| d | window | points | best q (1 sigma range) | -2 ln(likelihood) above the minimum at q = 0.5; 1; 1.5; 2 | chi^2/ndf at the best q |
|---|---|---|---|---|---|
| 6 | k <= 0.6 | 23 | 2.00 (0.10 to 4.50) | 0.3; 0.1; 0.0; 0.0 | 12/19, sd 0 |
| 6 | k <= 0.8 | 51 | 2.30 (0.65 to 3.10) | 1.1; 0.7; 0.3; 0.1 | 31/47, sd 0 |
| 6 | k <= 1.0 | 85 | 2.50 (1.90 to 2.90) | 8.2; 4.8; 2.4; 0.7 | 81/81, sd 0 |

For k <= 0.8 the ratio of the two main models contains nearly no information on the exponent of the isotropic correction at d = 6: all exponents between 0.65 and 3.10 fit within one standard error. For k <= 1.0 the best exponent is 2.50 (1.90 to 2.90), so there the difference of the two models behaves like a k^2 term and not like a slow one. The models m = 2 and 3 were compared in the same way (`tables/d6_ratq.txt`).

### 8e. Result

| isotropic terms besides k^2 and k^4 (prior 0.05) | window | alpha(6) | (alpha - 1/6)/error | upper limit, 95 % | distance to the published 0.197(8) |
|---|---|---|---|---|---|
| **(a) protocol:** k^(2 - 2 alpha), prior width 0.1 | k <= 0.8 | 0.1753 +- 0.0091 | +0.9 | 0.190 | 1.8 errors |
| the same | k <= 0.6 | 0.1698 +- 0.0134 | +0.2 | 0.192 | 1.7 errors |
| the same | k <= 1.0 | 0.1789 +- 0.0074 | +1.7 | 0.191 | 1.7 errors |
| k^(2 - 2 alpha), free amplitude | k <= 0.8 | 0.1815 +- 0.0274 | +0.5 | 0.227 | 0.6 errors |
| **(b)** protocol + k^1, prior width 0.3 | k <= 0.8 | 0.1777 +- 0.0245 | +0.5 | 0.218 | 0.8 errors |
| the same | k <= 0.6 | 0.1732 +- 0.0264 | +0.2 | 0.217 | 0.9 errors |
| the same | k <= 1.0 | 0.1786 +- 0.0219 | +0.5 | 0.215 | 0.8 errors |
| the same with prior width 0.1 (size allowed by the data at d = 2 and 4, section 9g) | k <= 0.8 | 0.1757 +- 0.0127 | +0.7 | 0.197 | 1.4 errors |
| protocol + k^1, free amplitude | k <= 0.8 | 0.1834 +- 0.0431 | +0.4 | 0.254 | 0.3 errors |
| **(b2)** protocol + k^0.5, prior width 0.3 | k <= 0.8 | 0.1767 +- 0.0284 | +0.4 | 0.223 | 0.7 errors |
| the same | k <= 0.6 | 0.1732 +- 0.0296 | +0.2 | 0.222 | 0.8 errors |
| the same | k <= 1.0 | 0.1774 +- 0.0271 | +0.4 | 0.222 | 0.7 errors |
| the same, one common amplitude, prior width 0.1 | k <= 0.8 | 0.1755 +- 0.0159 | +0.6 | 0.202 | 1.2 errors |
| k^1.4, prior width 0.3 | k <= 0.8 | 0.1770 +- 0.0174 | +0.6 | 0.206 | 1.0 errors |
| (a) with two higher cubic terms, K4^2 k^(2 omega) and K6 k^4 | k <= 0.8 | 0.1764 +- 0.0088 | +1.1 | 0.191 | 1.7 errors |
| (b) with the same two terms | k <= 0.8 | 0.1904 +- 0.0238 | +1.0 | 0.230 | 0.3 errors |
| one power k^q in place of all isotropic terms, q = 1.95(0.51) | k <= 0.8 | 0.1748 +- 0.0118 | +0.7 | 0.194 | 1.6 errors |

The errors are 0.027 with a free k^(2 - 2 alpha) amplitude, 0.043 with a free k^1 amplitude and 0.084 with a free k^0.5 amplitude: with L <= 48 and errors of the lowest modes of 1 to 9 %, the data alone do not fix two isotropic terms at the same time. So at d = 6 the size of the corrections is set by the priors, which were derived at d = 5 (section 5) and not at d = 6. This is the main weakness of the result.

## 9. Is there a slower isotropic correction? What the tests limit and what they do not

The error (a) assumes that the isotropic corrections start with k^2 and k^(2 - 2 alpha). A slower term k^q with q <= 1.4 would change alpha more than anything else (section 7d). This section collects the tests for such a term. Most of them use d = 5, where the published excess is largest relative to its error and the simulations are cheap.

Summary: a large difference between models in such a term is excluded at d = 5. **A slow term that is common to all models is not limited at the size that matters (amplitude 0.15 to 0.3) by the tests of this section.** The tests made later (section 10c) support a slow term in models with weak evaporation by 3 to 4 standard errors at d = 3 and by 0 to 3 at d = 4, and as strongly at d = 2, where the known alpha needs no slow term. In the models without evaporation they find a weak sign of one at d = 4 (2.1 standard errors) and nothing significant elsewhere, and they cannot exclude one of the size that matters. Because form (a) failed at d = 3 (section 10b), the main form (b2) contains a slow term. Sections 9a to 9h were written before that change, when (a) was the main form.

### 9a. Fourteen models

The amplitude of a correction depends on the lattice rule. Fourteen growth models were simulated at d = 5: |dh| = 1 (m = 0), |dh| <= 1, 2, 3 (m = 1, 2, 3) at p = 1/2; variants with p = 1/4, 3/4, 7/8 (tag 1p3 means m = 1 with p = 3/4); and four models with strong disorder (section 9c). Sizes are L = 16 to 64 for m = 0, L = 16 to 32 or 48 for m = 1, 2, 3, and L = 16 and 24 for the variants. A joint fit with common alpha and s_n, and with one isotropic term per model, k^2, k^1.4 or k, gives (`src/isoamp.py`; second lines: amplitudes of the cubic term; d_n proportional to the cubic amplitude of the model, section 4c):

```
d=5, 14 models, L >= 16, k <= 0.8, 679 points
k^2: alpha = 0.1985(0.0027), chi2/ndf = 571/553, mean amplitude +0.075, standard deviation 0.050
  iso:  0:+0.148(0.017) 1:+0.026(0.017) 2:+0.076(0.022) 3:+0.080(0.022) 0p3:+0.126(0.026) 1p1:+0.048(0.035) 1p3:+0.054(0.026)
        1p7:+0.043(0.026) 2p3:+0.092(0.032) 2p7:+0.087(0.034) 0f2q8:+0.164(0.027) 1f2q8:-0.012(0.030) 0f3q16:+0.102(0.031) 1f3q16:+0.016(0.035)
  cubic: 0:+0.747(0.025) 1:+0.710(0.024) 2:+0.672(0.026) 3:+0.667(0.025) 0p3:+0.765(0.031) 1p1:+0.658(0.041) 1p3:+0.725(0.030)
        1p7:+0.733(0.031) 2p3:+0.706(0.039) 2p7:+0.630(0.040) 0f2q8:+0.958(0.033) 1f2q8:+0.945(0.035) 0f3q16:+1.078(0.038) 1f3q16:+0.993(0.041)
k^1.4: alpha = 0.2053(0.0038), chi2/ndf = 568/553, mean amplitude +0.095, standard deviation 0.044
  iso:  0:+0.152(0.019) 1:+0.054(0.019) 2:+0.097(0.022) 3:+0.098(0.022) 0p3:+0.138(0.025) 1p1:+0.071(0.034) 1p3:+0.075(0.025)
        1p7:+0.067(0.025) 2p3:+0.117(0.031) 2p7:+0.112(0.033) 0f2q8:+0.175(0.027) 1f2q8:+0.017(0.030) 0f3q16:+0.120(0.031) 1f3q16:+0.043(0.034)
  cubic: 0:+0.741(0.024) 1:+0.706(0.024) 2:+0.666(0.025) 3:+0.662(0.025) 0p3:+0.760(0.031) 1p1:+0.655(0.041) 1p3:+0.720(0.030)
        1p7:+0.728(0.031) 2p3:+0.704(0.039) 2p7:+0.628(0.040) 0f2q8:+0.947(0.033) 1f2q8:+0.941(0.035) 0f3q16:+1.068(0.038) 1f3q16:+0.987(0.041)
k^1: alpha = 0.2136(0.0052), chi2/ndf = 569/553, mean amplitude +0.134, standard deviation 0.044
  iso:  0:+0.187(0.026) 1:+0.092(0.025) 2:+0.135(0.027) 3:+0.134(0.027) 0p3:+0.175(0.030) 1p1:+0.111(0.039) 1p3:+0.112(0.030)
        1p7:+0.104(0.030) 2p3:+0.159(0.036) 2p7:+0.154(0.037) 0f2q8:+0.213(0.032) 1f2q8:+0.054(0.034) 0f3q16:+0.160(0.035) 1f3q16:+0.081(0.039)
  cubic: 0:+0.735(0.024) 1:+0.701(0.024) 2:+0.662(0.025) 3:+0.658(0.025) 0p3:+0.754(0.030) 1p1:+0.652(0.041) 1p3:+0.716(0.030)
        1p7:+0.724(0.031) 2p3:+0.700(0.039) 2p7:+0.625(0.039) 0f2q8:+0.937(0.033) 1f2q8:+0.935(0.035) 0f3q16:+1.058(0.037) 1f3q16:+0.980(0.040)
```

The three forms fit equally well, so these data do not choose between them. In the fit with k^1 all amplitudes are positive, with a mean of about 0.15.

**What the comparison of models can limit.** Let the amplitude of a slow term in model m be b_m = b_0 + g_m. Comparisons of models measure only the differences g_m. The common part b_0 drops out. The table shows alpha(5) from all 14 models when the size of the differences is learned from the data (width s of g_m, average over s with its likelihood) and the common part b_0 has a prior of the given width (`src/manyfit.py`):

| slow term | width of the common part b_0 | alpha(5) | 95 % limit | published value higher by | -2 ln(evidence) | mean width of the differences | b_0 |
|---|---|---|---|---|---|---|---|
| k^1 | 0 | 0.1987(0.0050) | 0.207 | 3.9 errors | +0.0 | 0.031 | +0.000(0.000) |
| k^1 | s | 0.1990(0.0058) | 0.209 | 3.6 errors | +0.1 | 0.030 | +0.003(0.034) |
| k^1 | 2 s | 0.1995(0.0068) | 0.211 | 3.3 errors | +0.2 | 0.027 | +0.007(0.053) |
| k^1 | 10 s | 0.2008(0.0088) | 0.215 | 2.8 errors | +1.3 | 0.018 | +0.020(0.084) |
| k^1 | 0.1 | 0.2002(0.0084) | 0.214 | 2.9 errors | +0.5 | 0.031 | +0.017(0.076) |
| k^1 | 0.3 | 0.2018(0.0109) | 0.220 | 2.3 errors | +1.9 | 0.031 | +0.034(0.109) |
| k^1 | 1.0 | 0.2022(0.0115) | 0.221 | 2.2 errors | +4.1 | 0.031 | +0.039(0.117) |
| k^0.5 | 0 | 0.1985(0.0052) | 0.207 | 3.8 errors | +0.0 | 0.030 | +0.000(0.000) |
| k^0.5 | s | 0.1987(0.0067) | 0.210 | 3.4 errors | +0.0 | 0.029 | +0.002(0.037) |
| k^0.5 | 2 s | 0.1992(0.0089) | 0.214 | 2.9 errors | +0.1 | 0.028 | +0.006(0.064) |
| k^0.5 | 10 s | 0.2025(0.0161) | 0.229 | 1.7 errors | +0.7 | 0.021 | +0.034(0.136) |
| k^0.5 | 0.1 | 0.2002(0.0114) | 0.219 | 2.4 errors | +0.1 | 0.030 | +0.016(0.090) |
| k^0.5 | 0.3 | 0.2046(0.0199) | 0.237 | 1.3 errors | +0.9 | 0.030 | +0.055(0.171) |
| k^0.5 | 1.0 | 0.2071(0.0235) | 0.246 | 1.0 errors | +2.9 | 0.030 | +0.078(0.204) |

The data prefer small differences (s of about 0.03 to 0.04), but they do not choose the width of b_0: the evidence changes by less than 4 units of -2 ln L. With a common part of width 0.3 the result is 0.202(11), practically the error (b) of the two-model fit. An earlier version of this document used the width s for b_0 as well and quoted an error of 0.0065; the third referee showed that this is an assumption and not a measurement. The one correction that is measured well, the cubic one, is nearly equal in all ordinary models (relative spread 6 %), so a nearly common slow term would not be unusual.

### 9b. Weak evaporation: how the powers respond

Section 4e names one slow correction that is known for the strong-coupling fixed point: temperature, in the language of the directed polymer. It is absent in all growth models without evaporation. A small probability p- of removal attempts destroys the max-plus structure, so it can switch on corrections that the pure models do not have. Models with p- = 1/64 were simulated at d = 5.

ln P_a - ln P_b of two models is free of alpha and of the unknown functions s_n. It is fitted with ln R + i2 k^2 + i4 k^4 + cubic terms + a random mode-dependent term d_n (16/L)^1.6, without and with one more free term c k^0.4. Every cell gives c, chi^2 without -> with this term / degrees of freedom without it (`src/respwin.py`). Tags: 0e6 is m = 0 with p- = 2^-6; 0f2q8 and similar are the models of section 9c.

| models (d=5, term k^0.4) | prior width of k^4 | k <= 0.6 | k <= 0.8 | k <= 1 |
|---|---|---|---|---|
| 0e6 / 0 | 0.05 | -0.385(0.094); 32 -> 15 / 19 | -0.390(0.074); 64 -> 36 / 43 | -0.362(0.055); 95 -> 52 / 57 |
| 0e6 / 0 | 0.5 | -0.320(0.218); 17 -> 15 / 19 | -0.414(0.100); 53 -> 36 / 43 | -0.368(0.058); 93 -> 52 / 57 |
| 1e6 / 1 | 0.05 | -0.275(0.110); 30 -> 24 / 19 | -0.346(0.079); 63 -> 44 / 43 | -0.297(0.060); 76 -> 52 / 57 |
| 1e6 / 1 | 0.5 | +0.023(0.245); 23 -> 23 / 19 | -0.387(0.113); 55 -> 43 / 43 | -0.289(0.063); 72 -> 51 / 57 |
| 1 / 0 | 0.05 | -0.082(0.051); 175 -> 172 / 168 | -0.046(0.039); 483 -> 482 / 370 | -0.036(0.025); 497 -> 495 / 384 |
| 1 / 0 | 0.5 | -0.025(0.106); 172 -> 172 / 168 | -0.046(0.043); 483 -> 482 / 370 | -0.036(0.025); 497 -> 495 / 384 |
| 2 / 0 | 0.05 | +0.095(0.142); 18 -> 17 / 19 | +0.155(0.093); 52 -> 50 / 41 | +0.155(0.085); 46 -> 42 / 47 |
| 2 / 0 | 0.5 | +0.338(0.297); 18 -> 17 / 19 | +0.243(0.136); 52 -> 49 / 41 | +0.174(0.096); 46 -> 42 / 47 |
| 3 / 0 | 0.05 | -0.101(0.130); 20 -> 20 / 19 | -0.003(0.088); 58 -> 58 / 43 | +0.056(0.072); 55 -> 55 / 57 |
| 3 / 0 | 0.5 | -0.145(0.284); 20 -> 20 / 19 | -0.069(0.125); 57 -> 57 / 43 | +0.057(0.076); 55 -> 55 / 57 |
| 3 / 1 | 0.05 | +0.122(0.134); 15 -> 14 / 19 | +0.091(0.089); 43 -> 42 / 43 | +0.104(0.067); 64 -> 62 / 57 |
| 3 / 1 | 0.5 | +0.102(0.289); 14 -> 14 / 19 | +0.029(0.129); 42 -> 42 / 43 | +0.106(0.070); 64 -> 62 / 57 |
| 0f2q8 / 0 | 0.05 | -0.142(0.210); 5 -> 5 / 6 | +0.045(0.122); 15 -> 15 / 15 | +0.045(0.110); 26 -> 26 / 29 |
| 0f2q8 / 0 | 0.5 | -0.069(0.379); 5 -> 5 / 6 | -0.059(0.261); 15 -> 15 / 15 | +0.029(0.131); 26 -> 26 / 29 |
| 1f2q8 / 1 | 0.05 | +0.175(0.269); 6 -> 5 / 6 | +0.112(0.135); 17 -> 17 / 15 | +0.041(0.124); 26 -> 26 / 29 |
| 1f2q8 / 1 | 0.5 | +0.206(0.429); 4 -> 4 / 6 | +0.504(0.298); 17 -> 14 / 15 | +0.066(0.151); 26 -> 26 / 29 |
| 0f3q16 / 0 | 0.05 | +0.470(0.247); 9 -> 5 / 6 | +0.101(0.142); 13 -> 13 / 15 | +0.005(0.130); 29 -> 29 / 29 |
| 0f3q16 / 0 | 0.5 | +0.551(0.408); 7 -> 5 / 6 | +0.576(0.333); 13 -> 10 / 15 | +0.045(0.169); 29 -> 29 / 29 |
| 1f3q16 / 1 | 0.05 | +0.582(0.372); 6 -> 4 / 6 | +0.130(0.159); 16 -> 15 / 15 | +0.067(0.145); 31 -> 31 / 29 |
| 1f3q16 / 1 | 0.5 | +0.595(0.486); 5 -> 4 / 6 | +0.615(0.373); 16 -> 13 / 15 | +0.059(0.196); 31 -> 31 / 29 |

- **Evaporation** changes the amplitude by only ln R = -0.14 (m = 0) and -0.17 (m = 1), but its k dependence needs one more isotropic term besides k^2 and a small k^4 term: c = -0.29 to -0.41 for windows up to k = 0.8 or 1.0, in both models and for both priors of the k^4 term. For k <= 0.6 the result depends on this prior. The exponent of the additional term is not resolved; everything between 0.4 and 1.6 fits (`tables/d5_resp.txt`).
- **Pure pairs** differ much more in amplitude (ln R up to 2.0), but for k <= 0.8 and k <= 1.0 with prior width 0.05 c is between -0.05 and +0.16 with errors of 0.03 to 0.16, nowhere more than 1.8 errors from zero. For k <= 0.6 the errors are 0.05 to 0.4. The pair 1/0, the two models of the main fit, has c = -0.08(5), -0.05(4) and -0.04(3) for the three windows, 1.2 to 1.6 errors. The pairs 2/0 and 3/1 have +0.16(9) and +0.09(9), the pair 3/0 has 0.00(9) for k <= 0.8.

**Exponent of the isotropic correction from the ratio m = 0 / m = 1.** The two main models differ in their isotropic correction. A fit of ln P_0 - ln P_1 with ln R + c k^q + cubic terms + k^4 (prior 0.05) gives the exponent q without alpha and without s_n (`src/ratq.py`):

| d | window | points | best q (1 sigma range) | -2 ln(likelihood) above the minimum at q = 0.5; 1; 1.5; 2 | chi^2/ndf at the best q |
|---|---|---|---|---|---|
| 3 | k <= 0.6 | 434 | 1.55 (1.50 to 1.65) | 171.8; 43.1; 0.5; 22.3 | 444/430, sd 0.003 |
| 3 | k <= 0.8 | 909 | 1.65 (1.65 to 1.70) | 1259.2; 359.4; 18.5; 71.8 | 1130/905, sd 0.0075 |
| 3 | k <= 1.0 | 1194 | 1.60 (1.60 to 1.60) | 3712.5; 1000.8; 32.0; 285.3 | 1550/1190, sd 0.01 |
| 4 | k <= 0.6 | 268 | 1.55 (1.30 to 1.80) | 13.4; 3.9; 0.1; 3.0 | 261/264, sd 0 |
| 4 | k <= 0.8 | 614 | 1.75 (1.65 to 1.85) | 131.8; 41.6; 3.9; 4.9 | 678/610, sd 0 |
| 4 | k <= 1.0 | 1057 | 1.75 (1.75 to 1.80) | 530.8; 180.3; 19.6; 13.2 | 1355/1053, sd 0.003 |
| 5 | k <= 0.6 | 171 | 1.15 (0.60 to 1.65) | 1.3; 0.1; 0.4; 2.9 | 172/167, sd 0 |
| 5 | k <= 0.8 | 373 | 1.45 (1.00 to 1.90) | 4.2; 0.8; 0.0; 1.4 | 482/369, sd 0 |
| 5 | k <= 1.0 | 387 | 1.60 (1.40 to 1.85) | 22.4; 6.1; 0.2; 1.8 | 495/383, sd 0 |
| 6 | k <= 0.6 | 23 | 2.00 (0.10 to 4.50) | 0.3; 0.1; 0.0; 0.0 | 12/19, sd 0 |
| 6 | k <= 0.8 | 51 | 2.30 (0.65 to 3.10) | 1.1; 0.7; 0.3; 0.1 | 31/47, sd 0 |
| 6 | k <= 1.0 | 85 | 2.50 (1.90 to 2.90) | 8.2; 4.8; 2.4; 0.7 | 81/81, sd 0 |

At d = 5 the best value lies between 1.15 and 1.6, with errors of about 0.2 to 0.5, compatible with the expected range 1.6 to 2; k^0.5 is worse by 1 to 22 and k^1 by 0 to 6 in -2 ln L, more in the larger windows. At d = 3 and 4 the errors are smaller and the exponent is close to the expected values; k^1 is clearly worse. A ratio shows only corrections in which the two models differ.

So a difference of 0.3 to 0.4 between two models would be seen. A difference of 0.1 would not be seen clearly, and a common term cannot be seen at all.

**The same experiment at d = 2** (p- = 1/32, L = 32 to 256, and p- = 1/16, L = 32 to 128), with the exponent 2 alpha = 0.77 for the additional term:

| models (d=2, term k^0.77) | prior width of k^4 | k <= 0.2 | k <= 0.3 | k <= 0.4 | k <= 0.6 |
|---|---|---|---|---|---|
| 0e5 / 0 | 0.05 | -0.126(0.037); 100 -> 89 / 71 | -0.050(0.016); 160 -> 150 / 129 | -0.005(0.010); 197 -> 197 / 164 | +0.006(0.008); 313 -> 313 / 219 |
| 0e5 / 0 | 5 | -0.175(0.058); 96 -> 87 / 71 | -0.155(0.040); 157 -> 142 / 129 | -0.090(0.022); 195 -> 178 / 164 | -0.023(0.010); 282 -> 276 / 219 |
| 1e5 / 1 | 0.05 | -0.164(0.040); 86 -> 69 / 71 | -0.114(0.017); 175 -> 129 / 129 | -0.053(0.011); 212 -> 187 / 164 | -0.030(0.009); 281 -> 269 / 219 |
| 1e5 / 1 | 5 | -0.194(0.059); 80 -> 69 / 71 | -0.147(0.042); 147 -> 134 / 129 | -0.151(0.023); 207 -> 164 / 164 | -0.066(0.010); 267 -> 226 / 219 |
| 0e4 / 0 | 0.05 | -0.097(0.096); 14 -> 13 / 10 | +0.050(0.038); 28 -> 27 / 25 | +0.132(0.021); 91 -> 49 / 42 | +0.241(0.013); 467 -> 145 / 71 |
| 0e4 / 0 | 5 | -0.110(0.105); 14 -> 13 / 10 | -0.121(0.082); 30 -> 27 / 25 | -0.028(0.045); 53 -> 53 / 42 | +0.105(0.021); 123 -> 98 / 71 |
| 1 / 0 | 0.05 | -0.005(0.031); 49 -> 49 / 71 | -0.039(0.013); 131 -> 122 / 129 | -0.061(0.008); 218 -> 165 / 164 | -0.066(0.007); 316 -> 228 / 219 |
| 1 / 0 | 5 | -0.017(0.053); 47 -> 47 / 71 | -0.040(0.032); 123 -> 122 / 129 | -0.019(0.018); 159 -> 158 / 164 | -0.061(0.008); 286 -> 225 / 219 |
| 3 / 0 | 0.05 | -0.060(0.044); 49 -> 47 / 38 | -0.054(0.017); 91 -> 81 / 81 | -0.082(0.010); 190 -> 125 / 116 | -0.098(0.009); 308 -> 179 / 171 |
| 3 / 0 | 5 | -0.058(0.066); 48 -> 47 / 38 | -0.088(0.044); 84 -> 80 / 81 | -0.034(0.023); 121 -> 119 / 116 | -0.088(0.010); 254 -> 175 / 171 |

The errors are ten times smaller here, and the result depends on the window and on the prior of the k^4 term. For p- = 1/32 the additional term is negative as at d = 5 in small windows or with a free k^4 term (-0.05 to -0.19), and close to zero for m = 0 in larger windows with the narrow prior. For p- = 1/16 it is not twice as large, and in the larger windows it has the opposite sign, partly with a bad chi^2. The pure pairs 1/0 and 3/0 need terms of -0.04 to -0.10 for k >= 0.4 as well, which is the normal k^(2 - 2 alpha) correction at d = 2. In d = 1 the response of the single-step model is exactly zero, because its stationary measure does not depend on p-. So at d = 2 a slow term in the response is not established; without a fit none is visible (section 10c).

**At d = 3 and 4** (p- = 1/32 and 1/64), with the priors of form (a) for the fast terms, the additional term is needed in both models and is negative as at d = 5: with k^0.63 at d = 3 -0.285(34) and -0.353(36) for m = 0 and 1 (k <= 0.5), with k^0.5 at d = 4 -0.197(43) and -0.257(51) (`src/resp3.py`, prior of width 0.1 for the k^(2 - 2 alpha) term). The exponent of the term is best known at d = 3: the best value is 0.3 or less in both models; 0.63 is worse by 11 and 13 and 1.0 by 28 and 32 in -2 ln L than 0.2 (`src/slowq.py`, k <= 0.5). With free amplitudes of the fast terms the evidence is much weaker (section 10c). That section also gives the exponents that the fits find for the models with evaporation. Whether evaporation acts like a temperature was tested with polymers at finite temperature; this remained undecided (section 10c).

### 9c. Strong disorder

The second possible source of a slow term is the distribution of the disorder. In the hierarchical approximation of section 4f this direction has an exponent of 1.3 to 1.4. It can be tested by a large change of the disorder at zero temperature. In the models with the tags f2q8 and f3q16 every growth event also decides whether the next waiting time of the site is normal or long: with probability 1/4 (f2) or 1/8 (f3) the site is then attempted only in every 8th (q8) or 16th (q16) sweep, until it grows again (`src/rsos.c`, compiled with -DFLG=2 or 3). The recursion of section 4e still contains only maxima and additions (the added waiting time now depends on the time modulo q), so the temperature remains zero, but the waiting times have a much broader distribution.

The rows 0f2q8, 1f2q8, 0f3q16, 1f3q16 of the table in section 9b show the result (L = 16 and 24). The powers P_n change by factors of 1.8 to 2.5 (ln R = 0.6 to 0.9), much more than between m = 0 and m = 1 or under evaporation. No additional term is needed: chi^2 without it is normal in all windows. For k <= 0.8 and 1.0 with the narrow k^4 prior the slow term is zero within its error of 0.11 to 0.16. With a wide k^4 prior or in the smallest window the errors are 0.2 to 0.5, and some values are 1 to 2 errors above zero. So this test limits the change of a slow term to about 0.15 to 0.3, for a change of the amplitude ln R of 0.6 to 0.9.

### 9d. Relaxation times: a test inside one model

Comparisons of models cannot see a term that is equal in all of them. The relation alpha + z = 2 gives a test inside one model. Let tau_n(L) be the time after which the normalised correlation of the mode, <h_n(t) h_n*(0)>/P_n, has fallen to a fixed value C. Then tau_n ~ L^z and tau_n P_n^(1/2) ~ L^(alpha + z) = L^2 for every alpha. The k and L dependence of ln tau_n + (1/2) ln P_n - 2 ln L is a pure correction to scaling. Runs at d = 5, L = 8 to 32, and at d = 2, L = 8 to 128, both models (`src/rsos_dyn.c`, `src/dynfit.py`; k <= 0.8, terms k^2, k^4, k^(2 - 2 alpha) (prior width 0.1), cubic, d_n):

| d | L | C | alpha + z, both models | chi^2/ndf | m = 0 | m = 1 | without the k^(2 - 2 alpha) term | chi^2/ndf |
|---|---|---|---|---|---|---|---|---|
| 5 | 8-32 | 0.7 | 2.0267(0.0141) | 48/49 | 2.0168(0.0195) | 2.0385(0.0200) | 2.0286(0.0124) | 48/49 |
| 5 | 8-32 | 0.5 | 2.0180(0.0144) | 43/49 | 2.0081(0.0198) | 2.0276(0.0204) | 2.0192(0.0128) | 44/49 |
| 5 | 8-32 | 0.3 | 2.0097(0.0154) | 50/49 | 2.0003(0.0213) | 2.0177(0.0219) | 2.0108(0.0139) | 50/49 |
| 2 | 32-128 | 0.7 | 2.0101(0.0020) | 4691/48 | 2.0251(0.0028) | 1.9999(0.0028) | 2.0204(0.0014) | 4777/48 |
| 2 | 32-128 | 0.5 | 1.9988(0.0020) | 149/48 | 1.9980(0.0028) | 1.9998(0.0029) | 2.0108(0.0014) | 225/48 |
| 2 | 32-128 | 0.3 | 1.9979(0.0022) | 115/48 | 1.9965(0.0031) | 1.9998(0.0033) | 2.0097(0.0015) | 172/48 |

The prior of width 0.1 for the k^(2 - 2 alpha) term is too narrow for the times: with free amplitudes at d = 3 the relation holds as alpha + z = 2.002(7), with the prior it is missed (section 10c). At d = 5 the relation holds within 1.9 standard errors for every C. At d = 2, with errors ten times smaller, it holds within 0.002 for C = 0.5 and 0.3, with a poor chi^2; without the k^(2 - 2 alpha) term it is missed by 0.010. For C = 0.7 the fits at d = 2 fail completely (chi^2 = 4691 for 48 degrees of freedom), presumably because the short-time part of the correlation has corrections that are not in the fit.

An additional term c k at d = 5, with alpha + z = 2 (prior 0.3), is -0.14(6), -0.11(7), -0.07(7) for m = 0 and -0.12(7), -0.07(7), -0.03(7) for m = 1 (C = 0.7, 0.5, 0.3): all negative, between 0.5 and 2.2 standard errors.

The times alone, with alpha = 2 - z, give alpha(5) = 0.185(12) for C = 0.5 (0.177(11) and 0.193(14) for C = 0.7 and 0.3) with the correction terms of the protocol, and 0.214(36) with a free k^1 term. Powers and times together give 0.199(4) and 0.206(13). So the times agree with alpha <= 1/5, but they do not reduce the error (b).

This test has a large blind spot. A coupling that decays slowly changes P_n by a factor A(L) that is nearly the same for all n. By tilt invariance tau_n then changes by A^(-1/2), and the product tau_n P_n^(1/2) does not change. Only the part that depends on n is seen. From the size of the errors I expect a sensitivity of about 0.2 for the amplitude of a k^1 term, not better than the differences between models.

### 9e. Growth velocity

The mean growth velocity depends on the size as v(L) = v + a L^(-(2 - 2 alpha)) [1 + b k1^(2 - 2 alpha) + ...] with k1 = 2 pi/L. The leading shift contains no form factor. Dedicated runs (L = 6-20) and the production runs give v(L) at d = 5 with relative errors of 1.4e-5 (L = 6, 8) to 6e-5 (L = 48). Joint fit of both models with common alpha (`src/vjoint.py`; a, b, v free, prior 0.1 on a second-order term c, prior 0.3 on a slow term):

```
d=5 models ['1', '0'] L>=6, 19 values
   pure power               alpha=0.1129(0.0010) chi2/ndf=336.3/14  chi2(alpha=1/d)=5692.4  [1]  [0] 
   b (flat)                 alpha=0.2105(0.0075) chi2/ndf=10.4/12  chi2(alpha=1/d)=12.3  [1] b=+0.126 [0] b=+0.167
   b flat, c prior .1       alpha=0.1891(0.0205) chi2/ndf=4.9/12  chi2(alpha=1/d)=5.2  [1] b=+0.083 c=+0.004 [0] b=+0.067 c=+0.033
   b, slow k^1 prior .3     alpha=0.1800(0.0307) chi2/ndf=4.8/12  chi2(alpha=1/d)=5.2  [1] b=+0.110 s1.0=-0.056 [0] b=+0.228 s1.0=-0.196
   b, c .1, slow k^1 .3     alpha=0.1802(0.0318) chi2/ndf=4.4/12  chi2(alpha=1/d)=4.7  [1] b=-0.017 c=+0.027 s1.0=+0.073 [0] b=+0.180 c=+0.011 s1.0=-0.146
   slow k^1 only (flat)     alpha=0.2882(0.0187) chi2/ndf=21.8/12  chi2(alpha=1/d)=61.6  [1] s1.0=+0.476 [0] s1.0=+0.582
   slow k^.5 only (flat)    alpha=0.2384(0.0125) chi2/ndf=154.7/12  chi2(alpha=1/d)=164.0  [1] s0.5=+0.798 [0] s0.5=+1.125
d=5 models ['1', '0'] L>=8, 17 values
   pure power               alpha=0.1442(0.0023) chi2/ndf=26.7/12  chi2(alpha=1/d)=620.6  [1]  [0] 
   b (flat)                 alpha=0.1996(0.0150) chi2/ndf=6.1/10  chi2(alpha=1/d)=6.1  [1] b=+0.111 [0] b=+0.130
   b flat, c prior .1       alpha=0.1795(0.0262) chi2/ndf=4.0/10  chi2(alpha=1/d)=4.6  [1] b=+0.077 c=-0.011 [0] b=-0.005 c=+0.078
   b, slow k^1 prior .3     alpha=0.1814(0.0338) chi2/ndf=4.3/10  chi2(alpha=1/d)=4.6  [1] b=+0.025 s1.0=+0.059 [0] b=+0.229 s1.0=-0.192
   b, c .1, slow k^1 .3     alpha=0.1725(0.0365) chi2/ndf=3.8/10  chi2(alpha=1/d)=4.3  [1] b=+0.025 c=+0.007 s1.0=+0.023 [0] b=+0.084 c=+0.057 s1.0=-0.108
   slow k^1 only (flat)     alpha=0.2334(0.0265) chi2/ndf=7.2/10  chi2(alpha=1/d)=9.0  [1] s1.0=+0.268 [0] s1.0=+0.299
   slow k^.5 only (flat)    alpha=0.2678(0.0430) chi2/ndf=12.9/10  chi2(alpha=1/d)=15.6  [1] s0.5=+1.016 [0] s0.5=+1.145
```

With one correction term of the expected exponent alpha(5) = 0.211(8) (L >= 6) and 0.200(15) (L >= 8), with a second-order term 0.189(21) and 0.180(26). This agrees with section 7 and with 1/5. It does not exclude 0.232 when higher terms are allowed. The velocity contains the cubic term, which is about 14 times larger here than the isotropic one (`src/epstein.py`), so it does not test the exponent of the isotropic correction.

### 9f. Skewness of block averages: size and exponent of the corrections in quantities without alpha

All runs of `rsos.c` also contain the moments of the height averaged over blocks, with a fixed number q of blocks per side. The skewness S_q = <x^3>/<x^2>^(3/2) of these block heights x (relative to the mean height) and the excess kurtosis K_q = <x^4>/<x^2>^2 - 3 are universal numbers for L -> infinity and do not contain alpha. Their approach to the limit is a pure correction to scaling, seen inside a single model. This test was added on 2026-12-31 at 13:07 UTC, after the other tests. The fits are

S_q(m, L) = S*_q + a_(q,m) (q/L)^p [+ b_(q,m) (q/L)^4],

with one exponent p for all q and models, free amplitudes, b with prior width 5 (10 for K_q), and the full covariance between different q of the same run (`src/skewtab.py`). Ranges in brackets are Delta chi^2 = 1:

| data | quantity | blocks | exponent p, one power | chi2/ndf | p with a quartic term | chi2/ndf | chi2 at p = 1.6; 1.07; 0.4 (one power) | the same with a quartic term |
|---|---|---|---|---|---|---|---|---|
| d=5, m=0,1,2,3, L=8-64 | skewness | >= 2 | 1.63 (1.58-1.68) | 48.6/30 | 1.23 (1.00-1.45) | 11.3/30 | 49; 178; 1053 | 14; 12; 24 |
| d=5, m=0,1,2,3, L=8-64 | skewness | >= 4 | 1.25 (1.05-1.48) | 19.6/19 | 1.18 (0.95-1.40) | 8.8/19 | 22; 20; 45 | 12; 9; 19 |
| d=5, change by evaporation (0e6, 1e6), L=16-32 | skewness | >= 2 | 0.15 (0.10-0.20) | 42.4/5 | 0.95 (0.58-1.28) | 0.4/5 | 265; 163; 55 | 5; 0; 2 |
| d=5, change by evaporation (0e6, 1e6), L=16-32 | skewness | >= 4 | 0.93 (0.75-1.10) | 0.4/3 | 0.95 (0.58-1.28) | 0.3/3 | 10; 1; 12 | 4; 0; 2 |
| d=5, m=0,1,2,3, L=8-64 | kurtosis | >= 2 | 1.95 (1.83-2.10) | 41.3/30 | 2.18 (1.70-2.55) | 28.5/30 | 48; 100; 332 | 30; 34; 46 |
| d=5, m=0,1,2,3, L=8-64 | kurtosis | >= 4 | 3.80 (2.30-4.00) | 27.0/19 | 3.70 (2.08-4.00) | 27.0/19 | 31; 36; 51 | 29; 33; 44 |
| d=5, change by evaporation (0e6, 1e6), L=16-32 | kurtosis | >= 2 | 0.13 (0.05-0.25) | 10.9/5 | 0.90 (0.55-1.30) | 0.7/5 | 68; 43; 15 | 3; 1; 3 |
| d=5, change by evaporation (0e6, 1e6), L=16-32 | kurtosis | >= 4 | 0.90 (0.60-1.30) | 0.6/3 | 0.93 (0.55-1.33) | 0.6/3 | 3; 1; 3 | 3; 1; 3 |

| data | quantity | blocks | exponent p, one power | chi2/ndf | p with a quartic term | chi2/ndf | chi2 at p = 1.5; 1.07; 0.5 (one power) | the same with a quartic term |
|---|---|---|---|---|---|---|---|---|
| d=4, m=0,1, L=8-192 | skewness | >= 2 | 1.48 (1.48-1.50) | 77.5/28 | 1.30 (1.20-1.40) | 10.9/28 | 78; 469; 3417 | 14; 15; 60 |
| d=4, m=0,1, L=8-192 | skewness | >= 4 | 1.30 (1.25-1.35) | 12.9/22 | 1.30 (1.15-1.43) | 6.5/22 | 21; 25; 253 | 9; 9; 27 |
| d=4, m=0,1, L=8-192 | kurtosis | >= 2 | 1.40 (1.38-1.43) | 33.8/28 | 1.28 (1.10-1.45) | 14.7/28 | 38; 96; 749 | 16; 16; 38 |
| d=4, m=0,1, L=8-192 | kurtosis | >= 4 | 1.28 (1.15-1.43) | 14.8/22 | 1.25 (1.10-1.43) | 12.4/22 | 17; 17; 60 | 14; 14; 34 |

- With a single power the exponent for the skewness is 1.63 (blocks >= 2) and 1.25 (blocks >= 4) at d = 5 and 1.48 and 1.30 at d = 4; with a quartic term it is about 1.2 at d = 5 and 1.3 at d = 4. The expected values are 1.6 and 1.5; the hierarchical approximation of section 4f gives 1.4 and 1.34. The kurtosis at d = 5 has a bad chi^2 in all forms.
- A leading power 1.07 is clearly worse when blocks of 2 sites are included. For blocks of at least 4 sites, or with a quartic term, it fits as well as the expected power. So these data do not decide between the forms either.
- A leading power as slow as 2 alpha is disfavoured in all fits of the skewness.
- The change by evaporation decays with an exponent of about 0.9 (0.6 to 1.3), more slowly than the corrections of the pure models, but the difference is less than 2 standard errors. The value 2 alpha expected for a temperature is not confirmed.

**Universality.** The limits agree between the models. With p = 2 - 2 alpha and a quartic term, separately for each model (`src/skewuni.py`):

| d | models | q | S*_q | S*_q | difference | K*_q | K*_q | difference |
|---|---|---|---|---|---|---|---|---|
| 5 | 0, 1 | 2 | -0.6676(0.0079) | -0.6856(0.0082) | +0.0181(0.0114) | +1.883(0.056) | +2.005(0.058) | -0.122(0.081) |
| 5 | 0, 1 | 3 | -0.8074(0.0076) | -0.8144(0.0081) | +0.0070(0.0111) | +1.960(0.038) | +2.042(0.045) | -0.082(0.059) |
| 5 | 0, 1 | 4 | -0.8395(0.0043) | -0.8383(0.0051) | -0.0012(0.0067) | +1.784(0.033) | +1.812(0.047) | -0.028(0.057) |
| 5 | 0, 1 | 6 | -0.8359(0.0074) | -0.8389(0.0081) | +0.0030(0.0110) | +1.629(0.043) | +1.671(0.052) | -0.042(0.067) |
| 4 | 0, 1 | 2 | -0.5767(0.0046) | -0.5795(0.0033) | +0.0028(0.0057) | +1.406(0.020) | +1.410(0.016) | -0.004(0.026) |
| 4 | 0, 1 | 4 | -0.7075(0.0020) | -0.7038(0.0013) | -0.0036(0.0024) | +1.326(0.013) | +1.309(0.009) | +0.016(0.016) |
| 4 | 0, 1 | 8 | -0.6846(0.0016) | -0.6834(0.0014) | -0.0012(0.0021) | +1.047(0.010) | +1.046(0.010) | +0.001(0.014) |

### 9g. The total size of a slow term in the dimensions where it can be measured

Sections 9a to 9c compare models and cannot see a common part. The low modes of one model can: their dependence on L and n contains the total amplitude c_m of a term c_m k^p, but at d = 5 with a large error, because alpha is free. At d = 2 alpha is known and the data are much more precise. The table gives c_m next to the protocol terms, without a prior (`src/slowdim.py`). Exponents: p = 1, and the functional renormalization group value (section 4g) p = 0.70 (d = 2), 0.63 (d = 3), 0.54 (d = 4), and p = 0.5 for d = 5 and 6. Where alpha is known, the fit is repeated with this value. The errors of the two models are almost fully correlated.

| d | L | alpha | extra term | c, m = 0 | c, m = 1 | c k^p at k = 0.5, m = 0; m = 1 | alpha of the fit | chi^2 with; without the term |
|---|---|---|---|---|---|---|---|---|
| 2 | 32-256 | free | k^1 | -0.070(0.088) | +0.044(0.088) | -0.035(0.044); +0.022(0.044) | 0.3864(0.0013) | 735; 737 (454 d.o.f.) |
| 2 | 32-256 | free | k^0.7 | -0.047(0.069) | +0.034(0.069) | -0.029(0.042); +0.021(0.042) | 0.3863(0.0024) | 730; 737 (454 d.o.f.) |
| 2 | 32-256 | 0.3869(4) | k^1 | -0.053(0.075) | +0.061(0.075) | -0.026(0.037); +0.031(0.038) | 0.3868(0.0005) | 735; 737 (455 d.o.f.) |
| 2 | 32-256 | 0.3869(4) | k^0.7 | -0.033(0.035) | +0.049(0.035) | -0.020(0.022); +0.030(0.022) | 0.3869(0.0005) | 730; 737 (455 d.o.f.) |
| 3 | 24-128 | free | k^1 | +0.039(0.071) | +0.053(0.069) | +0.019(0.035); +0.027(0.035) | 0.3062(0.0019) | 1495; 1497 (1016 d.o.f.) |
| 3 | 24-128 | free | k^0.63 | +0.055(0.066) | +0.067(0.065) | +0.035(0.043); +0.043(0.042) | 0.3084(0.0036) | 1491; 1497 (1016 d.o.f.) |
| 3 | 24-128 | 0.3135(15) | k^1 | +0.140(0.063) | +0.147(0.062) | +0.070(0.031); +0.074(0.031) | 0.3099(0.0013) | 1498; 1509 (1017 d.o.f.) |
| 3 | 24-128 | 0.3135(15) | k^0.63 | +0.124(0.037) | +0.135(0.038) | +0.080(0.024); +0.087(0.025) | 0.3125(0.0016) | 1488; 1509 (1017 d.o.f.) |
| 4 | 24-192 | free | k^1 | +0.114(0.071) | +0.079(0.067) | +0.057(0.035); +0.040(0.033) | 0.2506(0.0034) | 1390; 1397 (1211 d.o.f.) |
| 4 | 24-192 | free | k^0.54 | +0.150(0.084) | +0.123(0.079) | +0.103(0.058); +0.084(0.054) | 0.2572(0.0067) | 1384; 1397 (1211 d.o.f.) |
| 5 | 16-64 | free | k^1 | +0.095(0.163) | +0.020(0.158) | +0.047(0.082); +0.010(0.079) | 0.2064(0.0150) | 364; 366 (337 d.o.f.) |
| 5 | 16-64 | free | k^0.5 | +0.139(0.271) | +0.079(0.265) | +0.099(0.192); +0.056(0.188) | 0.2137(0.0306) | 364; 366 (337 d.o.f.) |
| 6 | 12-48 | free | k^1 | +0.071(0.352) | +0.052(0.330) | +0.036(0.176); +0.026(0.165) | 0.1834(0.0431) | 90; 90 (97 d.o.f.) |
| 6 | 12-48 | free | k^0.5 | +0.099(0.647) | +0.081(0.620) | +0.070(0.458); +0.057(0.438) | 0.1876(0.0843) | 90; 90 (97 d.o.f.) |

- At d = 2 no slow term is seen if the first reference value, 0.3869(4), is right (0.3889(3) would need b = 0.09(3) for k^0.77): with this alpha a term k^0.7 changes ln P at k = 0.5 by -0.02(2) (m = 0) and +0.03(2) (m = 1), a term k^1 by -0.03(4) and +0.03(4). A k^1 term with the prior width 0.3 used for the error (b) would change it by 0.15.
- At d = 3 the result depends on which alpha(3) is right: with the published 0.3135(15) the data need a slow term of 0.12 to 0.15 in both models (0.15 to 0.18 if alpha is fixed at exactly 0.3135 and higher cubic terms are included, section 10b), with a free alpha none.
- At d = 4 the amplitudes of a k^1 term are compatible with zero with an error of about 0.1 (for k^0.5 see section 6i).
- At d = 5 the errors are too large to say anything. The rows "prior width 0.1" in sections 6g and 7e show the effect of a smaller prior width; the statement uses the width 0.3.

### 9h. The correction measured where alpha is known, used at d = 4 and 5: this approach failed its test

Added on 2026-12-31 after 14:45 UTC. Idea: at d = 2 alpha is known, so the isotropic correction I_m(k) of each model can be measured there without an assumed exponent. If it changes little with the dimension, it can be used at d = 4 and 5. The test at d = 3, with criteria written down before the runs (`log.md`, 14:47 to 14:52 UTC), gave alpha(3) = 0.3046(14) (`src/transfer2.py`) and 0.3034 to 0.3039 (`src/transfer.py`), 3 to 6 combined errors below the two published values. **By the rule fixed before the runs the approach is not used for any statement.** Its tables remain in `tables/d4_tr3.txt`, `tables/d5_tr3.txt` and `tables/d3_tr3.txt`, with the data of that afternoon (at d = 4 sizes up to 96).

The figure shows the raw material without any fit: local exponents of the low modes (as in the figure of section 6c: neighbouring sizes, shells in |n|^2, fixed weights for which the cubic terms cancel) minus alpha(d). What remains is the isotropic correction, (I(k_2) - I(k_1))/(2 ln(L_2/L_1)). It must go to zero for k -> 0.

![Local exponents minus alpha(d) in several dimensions](fig_collapse.png)

With the published alpha(3) = 0.3135 the d = 3 points of m = 1 stay at -0.010 from k = 0.13 to 0.43 and do not approach zero. At d = 2 they are at zero for k < 0.45. If the published alpha(3) is right, a slow correction must be present at d = 3 in both models that is absent at d = 2 (explanation S1 of section 10b). If a curve through the points of one dimension is taken as the correction, and alpha(d) is the constant that shifts the points of another dimension onto it, the result depends on the reference (`src/figure_collapse.py`):

| d | reference d | k below | alpha(d) from m = 0; chi^2/ndf | alpha(d) from m = 1; chi^2/ndf | mean (statistical error) | half difference of the models | published |
|---|---|---|---|---|---|---|---|
| 3 | 2 | 0.8 | 0.3094(0.0003), 82/13 | 0.2996(0.0003), 55/13 | 0.3045(0.0005) | 0.0049 | 0.3135(0.0015) |
| 3 | 2 | 0.5 | 0.3086(0.0005), 30/8 | 0.2995(0.0004), 15/8 | 0.3041(0.0005) | 0.0046 | 0.3135(0.0015) |
| 4 | 2 | 0.8 | 0.2552(0.0004), 101/13 | 0.2364(0.0004), 17/12 | 0.2458(0.0005) | 0.0094 | 0.2537(0.0008) |
| 4 | 2 | 0.5 | 0.2530(0.0005), 46/8 | 0.2360(0.0005), 7/7 | 0.2445(0.0005) | 0.0085 | 0.2537(0.0008) |
| 5 | 2 | 0.8 | 0.2169(0.0006), 45/7 | 0.1894(0.0007), 9/7 | 0.2032(0.0006) | 0.0137 | 0.232(0.007) |
| 5 | 2 | 0.5 | 0.2118(0.0011), 6/3 | 0.1901(0.0013), 1/3 | 0.2009(0.0009) | 0.0108 | 0.232(0.007) |
| 4 | 3 | 0.8 | 0.2593(0.0002), 100/13 | 0.2503(0.0003), 22/12 | 0.2548(0.0015) | 0.0045 | 0.2537(0.0008) |
| 4 | 3 | 0.5 | 0.2574(0.0003), 15/8 | 0.2496(0.0004), 9/7 | 0.2535(0.0015) | 0.0039 | 0.2537(0.0008) |
| 5 | 3 | 0.8 | 0.2205(0.0006), 37/7 | 0.2032(0.0006), 7/7 | 0.2118(0.0016) | 0.0087 | 0.232(0.007) |
| 5 | 3 | 0.5 | 0.2157(0.0010), 2/3 | 0.2038(0.0013), 0/3 | 0.2097(0.0017) | 0.0060 | 0.232(0.007) |

**This table shows what is at stake: with d = 2 as reference alpha(4) is 0.244 to 0.246 and alpha(5) 0.201 to 0.203; with d = 3 and its published exponent as reference alpha(4) is 0.253 to 0.255, as published, and alpha(5) 0.210 to 0.212.** The second value of alpha(5) lies 1.3 to 1.6 errors above 1/5 (errors: statistical and half the difference of the models, each combined with the error of the reference), and below the published 0.232(7).

## 10. Validation where alpha is known

### 10a. d = 2

The same two models were simulated at d = 2 for L = 16 to 256 with an independent simulator (`src/vecsim.c`). The settings of the fit (L >= 32, k <= 0.8, same terms and priors) were fixed at 09:42 UTC, before the first d = 2 run. References named in the plan before the runs: alpha(2) = 0.3869(4) (arXiv:1611.08445, stationary widths) and 0.3889(3) (from beta = 0.2414(2), quoted in arXiv:2212.03847). The planned criterion was agreement within 2 combined errors.

**Result: alpha(2) = 0.3865(7).** It agrees with the first reference (-0.0004(8)). It is 3 combined errors below the second one (-0.0024(8)), so for that reference the criterion is missed. The two references themselves differ by 4 of their combined errors. The deviation 0.0024 is small compared with the errors at d = 5 and 6 and of the size of the error at d = 4.

The same forms as in the result tables of sections 6g and 7e, applied to all sizes from L = 32 to 256 (`src/headline.py 2 1,0 32`, `src/valtab.py`; the complete output of the protocol script is in `tables/d2_protocol.txt`):

| isotropic terms (besides k^4) | window | alpha(2) | difference from 0.3869(4) | in combined errors | chi^2/ndf |
|---|---|---|---|---|---|
| **(a) protocol:** k^2 and k^(2 - 2 alpha), prior width 0.1 | k <= 0.8 | 0.3865 +- 0.0007 | -0.0004 | -0.4 | 737/454 |
| the same | k <= 0.6 | 0.3862 +- 0.0008 | -0.0007 | -0.7 | 466/390 |
| the same | k <= 1.0 | 0.3852 +- 0.0006 | -0.0017 | -2.4 | 1163/512 |
| k^(2 - 2 alpha), free amplitude | k <= 0.8 | 0.3865 +- 0.0008 | -0.0004 | -0.5 | 736/452 |
| **(b)** protocol + k^1, prior width 0.3 | k <= 0.8 | 0.3864 +- 0.0010 | -0.0005 | -0.5 | 735/454 |
| the same | k <= 0.6 | 0.3860 +- 0.0011 | -0.0009 | -0.8 | 466/390 |
| the same | k <= 1.0 | 0.3849 +- 0.0009 | -0.0020 | -2.0 | 1153/512 |
| protocol + k^1, free amplitude | k <= 0.8 | 0.3864 +- 0.0010 | -0.0005 | -0.5 | 735/452 |
| protocol + k^0.5, prior width 0.3 | k <= 0.8 | 0.3863 +- 0.0029 | -0.0006 | -0.2 | 729/454 |
| k^2 and k^1.4, prior width 0.3 | k <= 0.8 | 0.3866 +- 0.0007 | -0.0003 | -0.4 | 732/454 |
| (a) with two higher cubic terms | k <= 0.8 | 0.3862 +- 0.0007 | -0.0007 | -0.9 | 616/454 |
| (b) with two higher cubic terms | k <= 0.8 | 0.3860 +- 0.0010 | -0.0009 | -0.9 | 615/454 |
| one power k^q in place of all isotropic terms, q = 1.39(0.01) | k <= 0.8 | 0.3950 +- 0.0003 | +0.0081 | +16.7 | 1324/454 |
| k^(2 - 2 alpha) only | k <= 0.8 | 0.3977 +- 0.0003 | +0.0108 | +22.7 | 1654/454 |
| k^2 only | k <= 0.8 | 0.3892 +- 0.0002 | +0.0023 | +5.0 | 4313/454 |

All forms with k^2 and a second isotropic term agree with the known value within 0.001 (0.002 for k <= 1.0). The forms with a single isotropic power are wrong by many errors: one free power by +0.008, k^(2 - 2 alpha) alone by +0.011, k^2 alone by +0.002 with a very bad chi^2. chi^2 is large in all fits because the errors go down to 0.03 %, so that terms of higher order become visible; this does not change alpha at the level of 0.002. A third model, RSOS with |dh| <= 3, was simulated afterwards; the protocol fit of the three models together gives 0.3864(7) (`tables/d2_protocol3.txt`).

With the smaller sizes L = 16 to 48 (those of d = 5 without L = 64) the same pattern is found (`tables/d2_formsa.txt`): the protocol form gives 0.3851(18), the forms with one slow power are too high by 0.008 to 0.018. "k^2 only" gives a nearly right alpha with a very bad chi^2, so a right alpha alone does not prove a form.

**The same with the errors of the d = 5 data.** The d = 2 errors are 25 times smaller than those at d = 5 for L = 16, but only 5 times smaller for L = 48, so the fits above lean more on the smallest size. In the following table (proposed by the second referee; `src/errlike.py`) every d = 2 point has the error of the d = 5 point with the same L, model and |n| (L = 16 to 48). The actual noise of these data is much smaller, so the deviations show the bias of each form in a fit like the one at d = 5.

| isotropic part | alpha | chi2/ndf (p) | dREML | deviation from 0.3869 |
|---|---|---|---|---|
| protocol: k^2, k^4 (.05), k^w (.1) | 0.3812(0.0078) | 13/39 (1.00) | +0.0 | -0.0057(0.0078) |
| k^2, k^4 (.05), k^w free | 0.3567(0.0174) | 14/37 (1.00) | +7.4 | -0.0302(0.0174) |
| protocol + k^1 (prior .1) | 0.3792(0.0102) | 13/39 (1.00) | +0.2 | -0.0077(0.0102) |
| protocol + k^1 (prior .3) | 0.3706(0.0168) | 12/39 (1.00) | +1.5 | -0.0163(0.0168) |
| protocol + k^1 (.3) + k^.5 (.3) | 0.3663(0.0243) | 12/39 (1.00) | +2.5 | -0.0206(0.0243) |
| k^2 only | 0.3856(0.0036) | 24/39 (0.97) | +7.2 | -0.0013(0.0036) |
| k^w only, w=2-2alpha | 0.4055(0.0058) | 14/39 (1.00) | -2.0 | +0.0186(0.0058) |
| k^1.07 only (published omega) | 0.4110(0.0063) | 16/39 (1.00) | -0.2 | +0.0241(0.0063) |
| w=1.07 in every term, no k^2 | 0.4110(0.0063) | 16/39 (1.00) | -0.4 | +0.0241(0.0063) |
| one power k^q, q free: q=1.38(0.19), best 1.4 | 0.3996(0.0081) | 12/39 (1.00) | -2.9 | +0.0127(0.0081) |
| one power k^q, q free, + k^4 (.05): q=1.07(0.45), best 0.5 | 0.3967(0.0166) | 17/39 (1.00) | -3.4 | +0.0098(0.0166) |

The protocol form is low by 0.006 (by 0.008 for the second reference); its quoted error is 0.008. The forms with one slow power are high by 0.013 to 0.024. The pattern of the deviations is the same as at d = 5. The forms with an additional slow term are low by 0.008 to 0.030, one to two of their (large) errors.

**Exponent of the second isotropic term at d = 2** (three models, L = 32-256, as `d5_slowp` in section 7d):

| second isotropic term | prior width 0.1 | prior width 0.2 | prior width 0.3 | prior width 1.0 | -2lnREML at .1, .3 | chi2 at .3 |
|---|---|---|---|---|---|---|
| k^0.5 | 0.3843(0.0014) | 0.3840(0.0014) | 0.3839(0.0014) | 0.3839(0.0014) | -6410.0, -6404.7 | 1832/657 |
| k^1.0 | 0.3860(0.0008) | 0.3859(0.0008) | 0.3859(0.0008) | 0.3859(0.0008) | -6450.1, -6445.4 | 1793/657 |
| k^1.2 | 0.3864(0.0007) | 0.3863(0.0007) | 0.3862(0.0007) | 0.3862(0.0007) | -6461.9, -6458.4 | 1781/657 |
| k^1.3 | 0.3866(0.0006) | 0.3864(0.0007) | 0.3864(0.0007) | 0.3863(0.0007) | -6466.5, -6464.2 | 1776/657 |
| k^1.4 | 0.3868(0.0006) | 0.3866(0.0006) | 0.3865(0.0006) | 0.3865(0.0006) | -6469.9, -6469.7 | 1772/657 |
| k^1.5 | 0.3870(0.0006) | 0.3867(0.0006) | 0.3866(0.0006) | 0.3866(0.0006) | -6471.3, -6474.6 | 1768/657 |
| k^1.6 | 0.3873(0.0005) | 0.3869(0.0006) | 0.3868(0.0006) | 0.3867(0.0006) | -6468.8, -6479.0 | 1766/657 |
| k^1.8 | 0.3883(0.0004) | 0.3875(0.0005) | 0.3872(0.0005) | 0.3869(0.0005) | -6419.0, -6480.6 | 1769/657 |

The likelihood is best for exponents between 1.6 and 1.8 and clearly worse for k^1 and slower terms, and alpha(2) depends little on the choice. The exponent 1.14 of the hierarchical approximation (section 4f, alpha = 0.387) is not favoured: for prior width 0.3 chi^2 is 1781 for k^1.2 and 1766 for k^1.6. When the errors are enlarged for the bad overall chi^2 (chi^2/ndf = 2.7), this is a difference of about 2.4 standard errors.

At d = 2 the method gives the known value within 0.003. This does not prove that the corrections in higher dimensions have the same structure. At d = 3 the same test fails:

### 10b. d = 3: the validation fails

The same two models were simulated at d = 3 for L = 16 to 128 with the production code (`src/rsos.c`). The settings (L >= 24, k <= 0.8, same terms and priors) and the references alpha(3) = 0.3135(15) (RSOS, arXiv:cond-mat/0005105) and 0.312(2) (ballistic deposition), both also quoted in arXiv:2611.26166, were fixed at 09:42 UTC, before any run at d = 3. Criterion: agreement within 2 combined errors.

| isotropic terms (besides k^4) | window | alpha(3) | difference from 0.3135(15) | in combined errors | chi^2/ndf |
|---|---|---|---|---|---|
| **(a) protocol:** k^2 and k^(2 - 2 alpha), prior width 0.1 | k <= 0.8 | 0.3052 +- 0.0009 | -0.0083 | -4.7 | 1497/1016 |
| the same | k <= 0.6 | 0.3052 +- 0.0011 | -0.0083 | -4.5 | 640/492 |
| the same | k <= 1.0 | 0.3019 +- 0.0007 | -0.0116 | -7.0 | 3018/1493 |
| k^(2 - 2 alpha), free amplitude | k <= 0.8 | 0.3054 +- 0.0010 | -0.0081 | -4.5 | 1496/1014 |
| **(b)** protocol + k^1, prior width 0.3 | k <= 0.8 | 0.3062 +- 0.0015 | -0.0073 | -3.5 | 1495/1016 |
| the same | k <= 0.6 | 0.3068 +- 0.0018 | -0.0067 | -2.8 | 638/492 |
| the same | k <= 1.0 | 0.3025 +- 0.0013 | -0.0110 | -5.5 | 3017/1493 |
| protocol + k^1, free amplitude | k <= 0.8 | 0.3062 +- 0.0015 | -0.0073 | -3.4 | 1495/1014 |
| protocol + k^0.5, prior width 0.3 | k <= 0.8 | 0.3096 +- 0.0039 | -0.0039 | -0.9 | 1490/1016 |
| k^2 and k^1.4, prior width 0.3 | k <= 0.8 | 0.3053 +- 0.0010 | -0.0082 | -4.6 | 1496/1016 |
| (a) with two higher cubic terms | k <= 0.8 | 0.3035 +- 0.0009 | -0.0100 | -5.8 | 1129/1016 |
| (b) with two higher cubic terms | k <= 0.8 | 0.3041 +- 0.0014 | -0.0094 | -4.5 | 1128/1016 |
| one power k^q in place of all isotropic terms, q = 1.56(0.01) | k <= 0.8 | 0.3117 +- 0.0003 | -0.0018 | -1.2 | 2021/1016 |
| k^(2 - 2 alpha) only | k <= 0.8 | 0.3155 +- 0.0002 | +0.0020 | +1.3 | 2379/1016 |
| k^2 only | k <= 0.8 | 0.3055 +- 0.0002 | -0.0080 | -5.3 | 3618/1016 |

**Result: failed.** The protocol fit is 4.7 combined errors below 0.3135(15) and 3.1 below 0.312(2). An additional k^1 term does not change this. Only the form with a k^0.5 term has an error large enough to cover the difference. A k^0.63 term with free amplitudes (no prior, two higher cubic terms included, `src/flex.py`) gives

| slow term | alpha | chi^2/ndf | amplitudes, m = 1; 0 | chi^2 with alpha = 0.3135 fixed | amplitudes then |
|---|---|---|---|---|---|
| none | 0.3035(0.0009) | 1129/1016 | - | 1244 | - |
| k^0.5 | 0.3093(0.0040) | 1121/1014 | +0.088(0.062); +0.093(0.063) | 1117 | +0.152; +0.158 |
| k^0.63 | 0.3070(0.0029) | 1124/1014 | +0.063(0.053); +0.068(0.054) | 1122 | +0.173; +0.182 |
| k^0.8 | 0.3053(0.0021) | 1126/1014 | +0.041(0.050); +0.050(0.052) | 1133 | +0.214; +0.231 |
| k^1.0 | 0.3042(0.0014) | 1128/1014 | +0.020(0.056); +0.037(0.057) | 1160 | +0.269; +0.309 |
| k^1.1 | 0.3038(0.0012) | 1129/1014 | +0.008(0.063); +0.033(0.064) | 1179 | +0.285; +0.344 |
| k^1.25 | 0.3036(0.0010) | 1129/1014 | -0.018(0.079); +0.029(0.080) | 1212 | +0.264; +0.348 |

So the low modes at d = 3 do not decide: with alpha fixed at 0.3135 and a k^0.63 term of amplitude 0.17 to 0.18 in both models, chi^2 is as good as without such a term. The comparison also depends on the exponent w of the fast terms (`src/s1s2.py`, section 4 of the main text). With w free, w = 1.15, -2 ln L is lower by 57 (no slow term) and 48 (published value with a slow term), so the data clearly do not want w = 2 - 2 alpha at d = 3. This matters for the tied version: the two explanations then have w = 1.37 and 1.39, and because -2 ln L rises by about 400 per unit of w there, the small difference alone gives the published value an advantage of about 8. With the same w in both explanations T is +2.4 to +8.5 for w = 1.1 to 1.7 with the prior on the k^w amplitude, and -11.1 to -6.7 without it (table `s1s2`; at fixed w and fixed width of d_n the same numbers follow from two separate fits, `src/s1s2_check.py`). The comparison was therefore repeated for several windows, with w tied to alpha or free and with the prior width 0.1 for the k^w amplitude or no prior. "Gain" is the decrease of -2 ln L by one common slow term b k^q; T > 0 means that the data prefer no slow term to the published value 0.3135(15) with a slow term:

| L >= | k <= | q | amplitude of k^w | w = 2 - 2 alpha: alpha, no slow term | gain by b k^q | alpha, b | T | w free: alpha, no slow term | gain by b k^q | alpha, b | T |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 24 | 0.5 | 0.63 | prior 0.1 | 0.3056(12) | 1.0 | 0.3088(35), +0.06 | +0.5 (w = 1.38) | 0.3058(18) | 0.9 | 0.3088(36), +0.06 | +0.7 (w = 1.30) |
| 24 | 0.65 | 0.63 | prior 0.1 | 0.3050(11) | 3.5 | 0.3106(32), +0.10 | -2.9 (w = 1.38) | 0.3054(17) | 1.9 | 0.3097(34), +0.08 | -0.8 (w = 1.20) |
| 24 | 0.8 | 0.63 | prior 0.1 | 0.3037(9) | 5.8 | 0.3105(29), +0.13 | -5.0 (w = 1.38) | 0.3033(13) | 1.1 | 0.3064(32), +0.06 | +3.1 (w = 1.15) |
| 24 | 1.0 | 0.63 | prior 0.1 | 0.3039(7) | 32.1 | 0.3203(28), +0.31 | -28.0 (w = 1.36) | 0.3027(9) | 1.2 | 0.3060(31), +0.08 | +3.6 (w = 1.10) |
| 32 | 0.5 | 0.63 | prior 0.1 | 0.3043(13) | 0.3 | 0.3062(36), +0.03 | +3.3 (w = 1.39) | 0.3044(19) | 0.2 | 0.3058(37), +0.03 | +3.6 (w = 1.25) |
| 32 | 0.65 | 0.63 | prior 0.1 | 0.3035(12) | 1.0 | 0.3066(33), +0.05 | +2.7 (w = 1.39) | 0.3036(18) | 0.6 | 0.3060(35), +0.05 | +3.4 (w = 1.25) |
| 32 | 0.8 | 0.63 | prior 0.1 | 0.3024(10) | 1.8 | 0.3062(31), +0.07 | +2.8 (w = 1.39) | 0.3019(14) | 0.2 | 0.3033(32), +0.03 | +8.1 (w = 1.15) |
| 32 | 1.0 | 0.63 | prior 0.1 | 0.3029(8) | 17.2 | 0.3153(30), +0.22 | -16.9 (w = 1.37) | 0.3018(10) | 0.2 | 0.3032(32), +0.03 | +8.5 (w = 1.10) |
| 48 | 0.5 | 0.63 | prior 0.1 | 0.3034(16) | 0.5 | 0.3059(37), +0.05 | +3.3 (w = 1.39) | 0.3035(22) | 0.3 | 0.3056(38), +0.05 | +3.6 (w = 1.25) |
| 48 | 0.65 | 0.63 | prior 0.1 | 0.3028(14) | 1.5 | 0.3065(33), +0.06 | +2.3 (w = 1.39) | 0.3027(19) | 0.8 | 0.3056(34), +0.06 | +3.7 (w = 1.25) |
| 48 | 0.8 | 0.63 | prior 0.1 | 0.3016(13) | 2.6 | 0.3063(31), +0.08 | +1.9 (w = 1.39) | 0.3009(17) | 0.5 | 0.3029(32), +0.05 | +8.7 (w = 1.15) |
| 48 | 1.0 | 0.63 | prior 0.1 | 0.3021(10) | 16.9 | 0.3143(30), +0.23 | -16.8 (w = 1.37) | 0.3005(13) | 0.4 | 0.3024(32), +0.06 | +9.7 (w = 1.10) |
| 24 | 0.8 | 0.5 | free | 0.3037(10) | 40.3 | 0.3450(70), +0.67 | -16.9 (w = 1.32) | 0.3033(13) | 10.4 | 0.3329(93), +0.57 | -6.1 (w = 1.15) |
| 24 | 0.5 | 0.63 | free | 0.3061(13) | 0.3 | 0.3113(91), +0.13 | -0.3 (w = 1.38) | 0.3062(19) | 0.3 | 0.3115(96), +0.13 | -0.3 (w = 1.30) |
| 24 | 0.65 | 0.63 | free | 0.3055(13) | 8.3 | 0.3252(68), +0.44 | -5.6 (w = 1.35) | 0.3058(17) | 4.8 | 0.3232(81), +0.42 | -3.5 (w = 1.20) |
| 24 | 0.8 | 0.63 | free | 0.3037(10) | 35.0 | 0.3404(59), +0.79 | -18.1 (w = 1.32) | 0.3033(13) | 10.3 | 0.3270(75), +0.59 | -7.2 (w = 1.15) |
| 24 | 1.0 | 0.63 | free | 0.3038(7) | 87.1 | 0.3450(42), +0.75 | -43.1 (w = 1.32) | 0.3026(9) | 7.2 | 0.3174(56), +0.36 | -6.7 (w = 1.10) |
| 32 | 0.5 | 0.63 | free | 0.3046(15) | 0.1 | 0.3077(93), +0.06 | +0.3 (w = 1.39) | 0.3046(21) | 0.0 | 0.3063(102), +0.03 | +0.5 (w = 1.30) |
| 32 | 0.65 | 0.63 | free | 0.3037(14) | 3.6 | 0.3173(71), +0.31 | -3.3 (w = 1.36) | 0.3037(19) | 2.4 | 0.3158(80), +0.31 | -2.3 (w = 1.25) |
| 32 | 0.8 | 0.63 | free | 0.3022(11) | 21.6 | 0.3317(64), +0.62 | -13.5 (w = 1.34) | 0.3018(14) | 6.0 | 0.3207(78), +0.48 | -5.2 (w = 1.15) |
| 32 | 1.0 | 0.63 | free | 0.3029(8) | 57.4 | 0.3393(46), +0.70 | -32.5 (w = 1.32) | 0.3018(10) | 2.9 | 0.3118(59), +0.24 | -2.9 (w = 1.10) |
| 48 | 0.5 | 0.63 | free | 0.3037(18) | 1.2 | 0.3141(98), +0.22 | -1.2 (w = 1.37) | 0.3038(24) | 0.9 | 0.3137(109), +0.24 | -0.9 (w = 1.25) |
| 48 | 0.65 | 0.63 | free | 0.3029(16) | 7.2 | 0.3225(73), +0.43 | -5.8 (w = 1.35) | 0.3028(21) | 4.9 | 0.3202(81), +0.40 | -4.2 (w = 1.25) |
| 48 | 0.8 | 0.63 | free | 0.3014(14) | 28.1 | 0.3355(65), +0.74 | -17.3 (w = 1.33) | 0.3007(17) | 10.6 | 0.3253(77), +0.62 | -8.3 (w = 1.15) |
| 48 | 1.0 | 0.63 | free | 0.3020(10) | 61.5 | 0.3409(48), +0.75 | -35.3 (w = 1.32) | 0.3004(13) | 5.5 | 0.3141(59), +0.31 | -5.5 (w = 1.10) |
| 24 | 0.8 | 0.8 | free | 0.3037(10) | 29.9 | 0.3299(48), +0.84 | -19.2 (w = 1.34) | 0.3033(13) | 10.2 | 0.3221(60), +0.81 | -8.3 (w = 1.15) |
| 24 | 0.8 | 1.0 | free | 0.3037(10) | 26.1 | 0.3244(40), +1.26 | -19.9 (w = 1.35) | 0.3033(13) | 10.0 | 0.3184(49), +1.84 | -9.1 (w = 1.15) |

- For k <= 0.5 a slow term gains at most 1.2, and T lies between -1.2 and +3.6. The preference for a slow term grows with the upper end of the window, where the fast terms are largest and the expansion in k is least reliable. A true slow term would be seen first at small k.
- The large gains come with alpha above all published values and with a slow and a fast term of opposite sign that nearly compensate each other.
- With the narrow prior and w free the absence of a slow term is preferred in every window with k <= 0.8 or 1.0 (T = +3.1 to +9.7). Without this prior the published value is preferred in every window with k <= 0.65 or larger (T = -2.3 to -43).
- Without a slow term alpha is 0.300 to 0.306 in all variants.

*Is the prior of the k^w amplitude right at d = 3?* The comparison hinges on it. Its width 0.1 had been derived from the slope dependence of the growth velocity at d = 5, where the fourth order of v(u) is mostly cubic (section 4a). The same measurement at d = 3 (L = 32, 18 slopes per model; `src/q_tilt3.py`, `src/tilt_fit2.py`, tables/d3_tilt.txt; criterion written before the evaluation: ratio r of the isotropic to the cubic part at most 0.3) gives r = 0.095(10) to 0.120(28) for m = 1 and 0.029(9) to 0.073(25) for m = 0, for expansions to order 8 and 10. The criterion is met. But the criterion was too narrow: the powers at d = 3 also respond to the slope, by d ln P/d u^2 = -0.83(3) (m = 1) and -0.62(3) (m = 0), and this is a second source of an isotropic k^w term that v(u) does not show (table in section 4a). With the published alpha(3) and a slow term the amplitudes would be -0.35(6) and -0.27(6). For comparison, where alpha is known they are -0.22(1) and 0.00(1) at d = 1 (where the term cannot be assigned to one operator, section 4a), and at d = 2 -0.15(6) and -0.01(6) with one slow amplitude for both models or -0.26(7) and +0.10(7) with one per model. So for m = 0 the published value needs a larger amplitude at d = 3 than those seen at d = 1 and 2; for m = 1 it does not. This speaks against it, but it is no proof, because nothing fixes how the amplitude changes with d. The comparison at d = 3 stays open.

*An intermediate slow term.* If the k^w amplitudes of the two models are tied to the measured fourth-order coefficients of v(u), iw_m = E r_m cw_m with one free number E (`src/emodel.py`), the fit prefers a common slow term between the two explanations: b = 0.046(19) to 0.144(24) and alpha(3) = 0.3055(18) to 0.3105(19), depending on r and w. The skewness in section 10c gives a similar value, b = 0.071 +- 0.040. This analysis assumes that v(u) is the only source of the k^w term, which is not true (section 4a). It is not used for any conclusion.

**Explanation S1: a slow isotropic correction common to the models.** Then the published value is right, and form (a) gives values that are too low at d = 4, 5 and 6 as well. **Explanation S2: the published value is too high.** The evidence is mixed.

*For S1:*

- Other published values, found after the test, lie close to 0.3135(15): 0.3115(6) from beta(3) = 0.1845(4) (doi:10.1103/PhysRevE.111.014147, abstract only) and 0.314(6) from growth exponents (arXiv:2212.03847, as converted in arXiv:2611.26166); see section 11.0.
- Models with weak evaporation favour a slow term by 3 to 4 standard errors at d = 3 and by 0 to 3 at d = 4, but as strongly at d = 2, where the first of the two reference values needs no slow term (section 10c), and form (a) gives larger exponents for them. So form (a) may fail in this class.
- The L dependence of the skewness, calibrated with evaporation, gives a slow term of 0.079 +- 0.055 in the pure models (1.4 standard errors, not significant), and together with the powers 0.071 +- 0.040 and alpha(3) = 0.3094 +- 0.0025 (section 10c).

*For S2:*

- *The powers with the prior of form (a) on the k^w amplitude:* T = +2.4 to +8.5 if both explanations use the same w. Without this prior the sign is the opposite (above).
- *The widths.* The published procedure is a fit of w^2 = A L^(2 alpha) (1 + B L^(-omega)) and the same form for the third and fourth moments, for the RSOS model (m = 1). Applied to my widths of this model with L >= 16 it reproduces the published numbers: 0.3123(6), omega = 0.96(4), against 0.3135(15), 0.98(8). When small sizes are left out it falls to 0.3114(12) (L >= 24) and 0.3100(21) (L >= 32). Applied to the second model (m = 0) it gives 0.3001(5), 0.3031(10) and 0.3013(17). Two models of one class must give one exponent. Here they differ by 0.008 to 0.012, so at least one of the two values has a systematic error of 0.004 or more, which the quoted errors do not show. A fit of both models with common alpha and omega has chi^2 = 33 for 18 degrees of freedom for L >= 32 and gives 0.3059(8). With a constant term in w^2, which must be present, both models together give 0.3087(25) (L >= 16) and 0.3003(45) (L >= 24).

| d | model | sizes | form of w_n(L) | alpha | chi2/ndf | omega | C |
|---|---|---|---|---|---|---|---|
| 3 | m=1 | 16-128 | published, no constant | 0.3123(0.0006) | 14.1/13 | 0.96(0.04) | - |
| 3 | m=1 | 16-128 | with short-scale part | 0.3089(0.0039) | 13.0/11 | 2-2 alpha | -0.022(0.031) |
| 3 | m=1 | 24-128 | published, no constant | 0.3114(0.0012) | 12.8/10 | 0.97(0.09) | - |
| 3 | m=1 | 24-128 | with short-scale part | 0.3101(0.0078) | 12.7/8 | 2-2 alpha | -0.012(0.075) |
| 3 | m=1 | 32-128 | published, no constant | 0.3100(0.0021) | 9.3/7 | 0.80(0.17) | - |
| 3 | m=1 | 32-128 | with short-scale part | 0.3312(0.0053) | 3.5/5 | 2-2 alpha | 0.219(0.052) |
| 3 | m=1 | 48-128 | published, no constant | 0.3163(0.0248) | 1.8/4 | 0.14(0.32) | - |
| 3 | m=1 | 48-128 | with short-scale part | 0.3362(0.0069) | 0.7/2 | 2-2 alpha | 0.291(0.081) |
| 3 | m=0 | 16-128 | published, no constant | 0.3001(0.0005) | 23.8/13 | 0.72(0.01) | - |
| 3 | m=0 | 16-128 | with short-scale part | 0.3085(0.0033) | 13.2/11 | 2-2 alpha | 0.232(0.030) |
| 3 | m=0 | 24-128 | published, no constant | 0.3031(0.0010) | 9.4/10 | 0.71(0.01) | - |
| 3 | m=0 | 24-128 | with short-scale part | 0.2946(0.0056) | 6.0/8 | 2-2 alpha | 0.069(0.064) |
| 3 | m=0 | 32-128 | published, no constant | 0.3013(0.0017) | 4.9/7 | 0.71(0.02) | - |
| 3 | m=0 | 32-128 | with short-scale part | 0.3118(0.0178) | 4.6/5 | 2-2 alpha | 0.291(0.223) |
| 3 | m=0 | 48-128 | published, no constant | 0.3035(0.0040) | 3.8/4 | 0.67(0.06) | - |
| 3 | m=0 | 48-128 | with short-scale part | 0.2419(0.0339) | 0.5/2 | 2-2 alpha | -0.849(0.646) |

| d | models | sizes | form of w_n(L), common alpha and amplitude ratios | alpha | chi2/ndf | omega | C, m = 1; 0 |
|---|---|---|---|---|---|---|---|
| 3 | 1, 0 | 16-128 | published, no constant | 0.3054(0.0003) | 472.6/30 | 0.65(0.00) | - |
| 3 | 1, 0 | 16-128 | with short-scale part | 0.3087(0.0025) | 26.4/25 | 2-2 alpha | -0.024(0.020); 0.233(0.023) |
| 3 | 1, 0 | 24-128 | published, no constant | 0.3064(0.0005) | 94.6/24 | 0.64(0.00) | - |
| 3 | 1, 0 | 24-128 | with short-scale part | 0.3003(0.0045) | 21.4/19 | 2-2 alpha | -0.105(0.045); 0.132(0.051) |
| 3 | 1, 0 | 32-128 | published, no constant | 0.3059(0.0008) | 32.9/18 | 0.63(0.01) | - |
| 3 | 1, 0 | 32-128 | with short-scale part | 0.3245(0.0140) | 10.6/13 | 2-2 alpha | 0.148(0.152); 0.449(0.173) |

- *Differences between models.* A k^0.63 term in ln(P_m/P_m') is -0.032(4) for m = 1/0, -0.027(16) for 3/0 and +0.016(16) for 3/1, and four models with strong disorder have the same slow term as well (section 10c). Amplitudes of irrelevant terms are not universal. S1 with alpha(3) = 0.3135 needs 0.13 to 0.18 in every model.
- *Skewness of block averages with one power* (section 9f): the exponent at d = 3 is 1.13 (1.05 to 1.20); 0.67 alone fits badly. A sum of a slow and a fast power is not excluded by this; it is the form used in section 10c.
- *d = 2.* With the first reference value, alpha(2) = 0.3869(4), no slow term is present (section 9g). The second one, 0.3889(3), needs b = 0.09(3).
- *Lower published values at d = 3.* 0.308(2) (restricted solid-on-solid model, 1993, quoted in arXiv:0907.3297) and 0.29(1) (d-mers, stationary widths, arXiv:0907.3297) lie 2.2 and 2.3 combined errors below 0.3135(15) and agree with form (a) (1.3 and 1.5 combined errors).

**Weight of the evidence.** None of these points is a proof, and all of them were looked at after the failed test. The points for S1 weigh more here: they concern the assumption behind form (a), while the points for S2 concern the size of the published error and not the correctness of form (a). Neither side is established. The value of this work for d = 3 is therefore the one with a slow term, 0.3096 +- 0.0039, and the main form for d = 4, 5 and 6 is (b2).

Exponent of the isotropic correction from the ratio of the two models (section 6e):

| d | window | points | best q (1 sigma range) | -2 ln(likelihood) above the minimum at q = 0.5; 1; 1.5; 2 | chi^2/ndf at the best q |
|---|---|---|---|---|---|
| 3 | k <= 0.6 | 434 | 1.55 (1.50 to 1.65) | 171.8; 43.1; 0.5; 22.3 | 444/430, sd 0.003 |
| 3 | k <= 0.8 | 909 | 1.65 (1.65 to 1.70) | 1259.2; 359.4; 18.5; 71.8 | 1130/905, sd 0.0075 |
| 3 | k <= 1.0 | 1194 | 1.60 (1.60 to 1.60) | 3712.5; 1000.8; 32.0; 285.3 | 1550/1190, sd 0.01 |

### 10c. Tests made after the failure at d = 3

All tests of this section were designed after the validation at d = 3 had failed (15:43 UTC). Where a criterion existed before the runs, it is given.

**What cannot decide.** Let S1 be "slow common term, alpha(3) = 0.3135" and S2 "no slow term, alpha(3) = 0.305". The difference of the two predictions for ln P_1(L) relative to L = 16 is -0.023, -0.033, -0.036, -0.033, -0.027, -0.019 for L = 32, 64, 128, 256, 512, 1024. Between L = 64 and 512 it is constant to within 0.009, so it looks like a change of the amplitude. The same holds for the width in the growth regime: with b = 0.18 and an exponent of 0.63, a fit of w^2(t) without the slow term returns 0.3051, the value of S2 (`src/fc_growth4.py`). A planned growth simulation was therefore cancelled before it started. (My first argument for it was wrong: I had claimed that a term k^(2 alpha) in the spectrum is the additive constant of w^2(t). It is a logarithm.) Only quantities without alpha can decide.

**Velocity shift (existing data).** v(L) = v_0 + a L^(-2(1 - alpha)) (1 + b k^(2 - 2 alpha)) with L = 16 to 128 gives alpha(3) = 0.3052(60) for both models together (chi^2 = 6.8 for 7 degrees of freedom; `src/vjoint.py`). It agrees with 0.3052(9) and is 1.4 errors below 0.3135. It has the same blind spot as the powers.

**Relaxation times (step K5).** For every mode the combination G_n = ln tau_n + (1/2) ln P_n - 2 ln L contains no exponent, because alpha + z = 2. A slow term must appear in it. With the amplitudes of the k^(2 - 2 alpha) terms free, alpha + z = 2.002(7) at d = 3, and the slow term in G is -0.013(73) and -0.003(80) for m = 0 and 1. Weak evaporation changes G by 0.34(13) of the change in ln P, so S1 predicts +0.06(2). Not decided. (An earlier statement that the sign is opposite was an artefact of a prior and is withdrawn.)

**Strong disorder at zero temperature (step K1).** After every growth event the next waiting time of the site is slow with probability 1/4 (f2) or 1/8 (f3); a slow site is attempted only in every 8th (q8) or 16th (q16) sweep. These models are exact zero-temperature polymers with a broad distribution of the disorder. L = 16 to 64.

| models | change of ln P | cubic amplitude (base 0.517, 0.474) | change of the k^0.63 term, k <= 0.5 | k <= 0.8 |
|---|---|---|---|---|
| 0f2q8 / 0 | +0.69 | 0.710(20) | +0.025(42) | -0.007(38) |
| 0f3q16 / 0 | +1.03 | 0.864(19) | +0.003(41) | -0.065(37) |
| 1f2q8 / 1 | +0.67 | 0.639(19) | -0.018(41) | -0.019(38) |
| 1f3q16 / 1 | +1.00 | 0.767(21) | -0.033(44) | -0.060(40) |

(`src/resp3.py`, prior of width 0.1 for the k^(2 - 2 alpha) term.) Evaporation changes the same term by -0.29(3) (m = 0) and -0.35(4) (m = 1). The mean of the four values is -0.006(21) (k <= 0.5) and -0.038(19) (k <= 0.8). If all these models were on one trajectory towards the fixed point, their slow amplitude would grow with the microscopic length, which the cubic amplitudes give; the expected mean change is then +0.035. Fit (a) applied to these four models alone gives alpha(3) = 0.3054(18), to the pairs 0.3017(25) and 0.3091(26), but with a very bad chi^2 (2393 for 394 degrees of freedom for all four), so these values have no weight.

**Skewness with a calibrated response (step R).** Definitions: the slow operator has the amplitude b_pure in ln P_n of the models without evaporation and b_pure + Delta in those with evaporation; rho = b_pure/Delta. Delta follows from the ratio of the powers. The skewness is fitted with S_q(m,L) = S*_q + A_q beta x^ws + c_qm x^(2 - 2 alpha) + d_qm x^4, x = q/L, beta = rho without and 1 + rho with evaporation. This gives chi^2_S(rho) without any use of alpha. The powers of the models without evaporation, fitted with form (a), the two higher cubic terms and the term rho Delta k^ws, give chi^2_P(rho) and alpha(rho). The table shows averages over the likelihoods (`src/rhojoint.py`, all rows with `src/stepR.py`; q = 2, 3, 4, 6, 8, 12; two evaporating models with the relative strengths 0.89 and 1.11 found in the powers, 0.96 and 1.04 at d = 4; Delta = -0.32 at d = 3, -0.19 at d = 2 and, with p- = 1/32, -0.49 at d = 4; Delta refitted for other slow exponents). These Delta come from fits with the narrow priors of form (a) for the fast terms. **b scales with Delta**, and with free fast terms Delta is larger (-0.59(18) and -0.85(21) at d = 3, -0.55(21) and -0.99(33) at d = 4, -0.44(16) and -0.61(16) at d = 2; table of the ratios with free fast terms below in this section). The rows "evaporation amplitude" use the weighted means of these values (third look, finding A4): the significance of b from the skewness does not change, its error grows by a factor of 1.4 to 2.7, and alpha changes by less than 0.001. "1.39 +- 0.15" means an average over the fast exponent with this Gaussian weight.

*Correction of 19:08 UTC.* chi^2_P(rho) is now taken at a fixed exponent w = 2 - 2 alpha that is self-consistent with the final alpha, as in all other fits. Before, w moved with rho and the determinant terms of the likelihood were missing. The fourth referee found this with synthetic data: it shifted b by +0.05 and alpha by +0.004 at d = 4. The value quoted until then was alpha(4) = 0.2511(62). The last column uses the full likelihood with moving w and gives nearly the same values.

| d | blocks | slow exponent | fast exponent | b_pure from the skewness | from skewness and powers | alpha | alpha, full likelihood with moving exponent |
|---|---|---|---|---|---|---|---|
| 3 | >= 2 | 0.63 | 1.39 +- 0.15 | +0.079(55) | +0.071(40) | 0.3094(25) | 0.3095(25) |
| 3 | >= 4 | 0.63 | 1.39 +- 0.15 | +0.110(76) | +0.081(47) | 0.3099(29) | 0.3101(29) |
| 3 | >= 6 | 0.63 | 1.39 +- 0.15 | +0.174(80) | +0.098(50) | 0.3109(30) | 0.3111(30) |
| 3 | >= 2 | 0.63 | 1.39 | +0.083(45) | +0.074(36) | 0.3096(23) | 0.3096(23) |
| 3 | >= 2 | 0.63 | 1.2 | +0.006(56) | +0.031(40) | 0.3071(25) | 0.3073(25) |
| 3 | >= 2 | 0.63 | 1.6 | +0.136(38) | +0.113(32) | 0.3117(21) | 0.3118(21) |
| 3 | >= 2 | 0.31 | 1.39 +- 0.15 | +0.116(106) | +0.121(77) | 0.3137(54) | 0.3143(53) |
| 3 | >= 2 | 1.0 | 1.39 +- 0.15 | +0.087(51) | +0.073(38) | 0.3074(15) | 0.3074(15) |
| 3, k^(2 - 2 alpha) without prior | >= 2 | 0.63 | 1.39 +- 0.15 | +0.079(55) | +0.082(52) | 0.3097(27) | 0.3098(27) |
| 3, with kurtosis | >= 2 | 0.63 | 1.39 +- 0.15 | +0.037(46) | +0.046(35) | 0.3080(23) | 0.3081(23) |
| 3, evaporation amplitude -0.70 | >= 2 | 0.63 | 1.39 +- 0.15 | +0.173(119) | +0.081(53) | 0.3099(32) | 0.3102(32) |
| 3, seven models | >= 2 | 0.63 | 1.39 +- 0.15 | +0.118(49) | +0.042(32) | 0.3081(22) | 0.3086(22) |
| 4 | >= 2 | 0.5 | 1.51 +- 0.15 | +0.074(83) | +0.113(53) | 0.2549(46) | 0.2567(44) |
| 4 | >= 4 | 0.5 | 1.51 +- 0.15 | +0.037(141) | +0.123(61) | 0.2557(52) | 0.2580(50) |
| 4, k <= 0.6 | >= 2 | 0.5 | 1.51 +- 0.15 | +0.074(83) | +0.100(59) | 0.2537(51) | 0.2538(51) |
| 4 | >= 2 | 0.2 | 1.51 +- 0.15 | +0.265(276) | +0.399(183) | 0.2715(118) | 0.2797(105) |
| 4 | >= 2 | 0.35 | 1.51 +- 0.15 | +0.115(123) | +0.174(80) | 0.2597(66) | 0.2633(63) |
| 4 | >= 2 | 0.7 | 1.51 +- 0.15 | +0.055(64) | +0.085(41) | 0.2516(32) | 0.2525(32) |
| 4 | >= 2 | 1.0 | 1.51 +- 0.15 | +0.042(50) | +0.067(35) | 0.2487(22) | 0.2490(22) |
| 4, k^(2 - 2 alpha) prior 0.3 | >= 2 | 0.5 | 1.51 +- 0.15 | +0.074(83) | +0.110(68) | 0.2547(50) | 0.2568(48) |
| 4, k^(2 - 2 alpha) without prior | >= 2 | 0.5 | 1.51 +- 0.15 | +0.074(83) | +0.109(73) | 0.2546(52) | 0.2568(49) |
| 4, with p- = 1/64 in addition | >= 2 | 0.5 | 1.51 +- 0.15 | +0.074(91) | +0.117(55) | 0.2552(48) | 0.2572(46) |
| 4, p- = 1/64 only | >= 2 | 0.5 | 1.51 +- 0.15 | +0.097(201) | +0.145(68) | 0.2575(57) | 0.2603(56) |
| 4, evaporation amplitude -0.68 | >= 2 | 0.5 | 1.51 +- 0.15 | +0.103(115) | +0.135(61) | 0.2566(52) | 0.2590(50) |
| 4 | >= 2 | 0.5 | 1.51 | +0.105(64) | +0.121(49) | 0.2556(42) | 0.2571(42) |
| 4 | >= 4 | 0.5 | 1.51 | +0.108(94) | +0.132(58) | 0.2564(49) | 0.2585(48) |
| 2 | >= 2 | 0.77 | 1.226 +- 0.15 | -0.051(45) | -0.033(32) | 0.3853(11) | 0.3854(11) |
| 2 | >= 4 | 0.77 | 1.226 +- 0.15 | -0.030(103) | -0.009(45) | 0.3859(14) | 0.3861(14) |
| 2, evaporation amplitude -0.52 | >= 2 | 0.77 | 1.226 +- 0.15 | -0.140(123) | -0.030(46) | 0.3854(15) | 0.3855(15) |

- *The assumption of one operator is supported.* The response of m = 1 relative to m = 0 is 1.18(7) (blocks >= 2) or 1.20(11) (blocks >= 4) in the skewness and 1.24(19) in ln P_n (`src/n2ratio.py`; an equal response of both models is disfavoured by 7.6 in chi^2). These runs were made for this comparison. At d = 4 the two values are 1.3 combined errors apart:

| d | blocks | slow exponent | fast exponent | response of m = 1 relative to m = 0 in the skewness | in ln P_n |
|---|---|---|---|---|---|
| 3 | >= 2 | 0.63 | 1.39 | 1.18(0.07) | 1.24(0.19) |
| 3 | >= 4 | 0.63 | 1.39 | 1.20(0.11) | 1.24(0.19) |
| 4 | >= 2 | 0.5 | 1.51 | 1.47(0.26) | 1.08(0.15) |

- *The fast exponent* that fits the skewness best at d = 3 is 1.39 to 1.5 (chi^2 = 28.8 at 1.39, 32.1 at 1.2 and at 1.6), in agreement with 2 - 2 alpha. At d = 2 it is 1.10 to 1.15 (expected 1.226). b_pure depends on it (d = 3: +0.006(56) for 1.2 and +0.136(38) for 1.6), so the rows with the average are the careful ones. With an additional x^2 term for every model the skewness gives no information (error of rho 0.6 and more).
- *Result.* The skewness alone is the independent part. In the first row of each dimension it gives b = +0.079(55) at d = 3 (1.4 standard errors), +0.074 +- 0.083 at d = 4 (runs with p- = 1/32, L = 16 to 48, made for this purpose; the settings with the fast exponent 1.51 were fixed at 17:36 UTC before the runs) and -0.051(45) at d = 2, where the known alpha requires none. The other averaged rows at d = 3 give 0.8 to 2.4 standard errors. **None of this is significant.** In the referee's synthetic data without a slow term 5.5 % of the sets give a value at least as high as at d = 3. But the errors are too large to exclude a slow term of the size that matters (0.1). At d = 5 the skewness data are too noisy: even nine times the present statistics at L <= 32 would give b only within 0.17.
- *The powers* that enter the joint value are the data of the main fit, so they are no independent evidence for a slow term. Their preference for b > 0 at d = 3 is an effect of the prior of width 0.1 on the k^(2 - 2 alpha) term: the referee's synthetic data with b = 0 give +0.04 on average with this prior and about zero without it. The rows without this prior give the same alpha within 0.001.
- *Correlations.* The skewness and the powers come from the same runs. The joint likelihood treats them as independent; the referee found correlations of -0.1 to -0.45 between S_4 and ln P_n for |n|^2 <= 4.
- The first version of this analysis used one evaporating model and a fixed fast exponent and gave +0.094(44) and alpha(3) = 0.3102(22). The test at d = 2 had the criterion "rho within 0.15 of zero for blocks >= 2 and >= 4 and slow exponents 0.39 to 0.77". It was not met, because the errors were larger than forecast; all values were compatible with zero.

**The response to evaporation.** ln P(ev)/P(pure), averaged over the direction and over all sizes in shells of k (`src/shelltab.py`; the mean k of the shells is given in the first line; errors above 0.03 are left out; bold: minimum with a later rise by more than 3 standard errors):

| d | models | p- | k = 0.90 | 0.73 | 0.59 | 0.48 | 0.38 | 0.29 | 0.21 | 0.14 | 0.10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0e5 / 0 | 1/32 | -0.0384(1) | -0.0570(1) | -0.0741(1) | -0.0892(2) | -0.1045(2) | -0.1172(2) | -0.1278(2) | -0.1328(3) | -0.1353(5) |
| 2 | 1e5 / 1 | 1/32 | -0.0773(1) | -0.1054(1) | -0.1286(1) | -0.1469(2) | -0.1655(2) | -0.1788(2) | -0.1892(2) | -0.1935(3) | -0.1943(5) |
| 3 | 0e5 / 0 | 1/32 | -0.1416(1) | -0.1763(1) | -0.2057(1) | -0.2261(2) | -0.2423(2) | **-0.2494(3)** | -0.2483(5) | -0.2391(10) | -0.2291(19) |
| 3 | 1e5 / 1 | 1/32 | -0.2114(1) | -0.2518(1) | -0.2841(1) | -0.3058(2) | -0.3226(2) | **-0.3277(3)** | -0.3233(5) | -0.3108(11) | -0.2940(22) |
| 4 | 0e5 / 0 | 1/32 | -0.2785(1) | -0.3126(2) | -0.3391(3) | -0.3500(4) | **-0.3529(6)** | -0.3450(11) | -0.3216(24) | -0.296(11) | - |
| 4 | 1e5 / 1 | 1/32 | -0.3668(2) | -0.4047(2) | -0.4340(4) | -0.4442(6) | **-0.4512(9)** | -0.4399(17) | -0.4131(40) | -0.371(19) | - |
| 4 | 0e6 / 0 | 1/64 | -0.1276(1) | -0.1392(2) | -0.1456(3) | **-0.1457(4)** | -0.1430(7) | -0.1356(11) | -0.1251(24) | -0.105(11) | - |
| 4 | 1e6 / 1 | 1/64 | -0.1625(2) | -0.1723(2) | **-0.1773(4)** | -0.1740(6) | -0.1701(9) | -0.1594(16) | -0.1407(37) | -0.096(17) | - |
| 5 | 0e6 / 0 | 1/64 | -0.1748(3) | **-0.1789(3)** | -0.1769(6) | -0.1694(11) | -0.1560(24) | -0.1354(72) | -0.112(21) | - | - |
| 5 | 1e6 / 1 | 1/64 | -0.2098(3) | **-0.2106(4)** | -0.2051(7) | -0.1941(13) | -0.1773(27) | -0.1617(88) | -0.192(26) | - | - |
| 2 | 1 / 0 | 0 | -0.3006(1) | -0.2614(1) | -0.2274(1) | -0.2050(2) | -0.1873(2) | -0.1695(2) | -0.1573(2) | -0.1484(3) | -0.1430(4) |
| 3 | 1 / 0 | 0 | -0.2315(1) | -0.1999(1) | -0.1732(1) | -0.1529(1) | -0.1396(1) | -0.1265(2) | -0.1179(3) | -0.1124(5) | -0.1077(11) |
| 4 | 1 / 0 | 0 | -0.1797(1) | -0.1564(1) | -0.1354(1) | -0.1197(1) | -0.1089(2) | -0.0997(3) | -0.0925(6) | -0.0879(14) | -0.0780(40) |
| 5 | 1 / 0 | 0 | -0.1543(2) | -0.1253(2) | -0.1089(2) | -0.0971(4) | -0.0874(8) | -0.0778(17) | -0.0716(60) | -0.077(29) | - |
| 3 | 0f2q8 / 0 | 0 | +0.6116(1) | +0.6414(1) | +0.6598(2) | +0.6683(3) | +0.6791(4) | +0.6855(5) | +0.6893(9) | +0.6886(23) | +0.6983(53) |
| 3 | 0f3q16 / 0 | 0 | +0.8836(1) | +0.9406(1) | +0.9712(1) | +0.9856(2) | +1.0040(3) | +1.0133(4) | +1.0204(7) | +1.0254(19) | +1.0310(49) |
| 3 | 1f2q8 / 1 | 0 | +0.6055(1) | +0.6261(1) | +0.6394(2) | +0.6470(2) | +0.6564(3) | +0.6604(4) | +0.6658(8) | +0.6654(21) | +0.6733(51) |
| 3 | 1f3q16 / 1 | 0 | +0.8846(1) | +0.9204(1) | +0.9423(2) | +0.9531(3) | +0.9697(4) | +0.9766(5) | +0.9854(11) | +0.9905(29) | +0.9927(71) |

At d = 3, 4 and 5 the ratio for evaporation passes through a minimum and then rises towards small k. The minimum moves to larger k with the dimension. At d = 2 there is no minimum, and the ratio settles to a constant. The ratios between models without evaporation (p- = 0) have no minimum in any dimension.

A slow term gives such a minimum, but fast terms of opposite sign do so as well. An earlier version called this "the slow term, seen without a fit". The fourth referee showed that this is too strong. The table gives the maximum likelihood fits of ln P(ev)/P(pure) for three sets of fast isotropic terms, without and with a slow term b k^q, and with ln k in its place (`src/slowev.py`; cubic terms and the random mode term in all fits):

| d | p- | m | window | slow exponent q | narrow priors as in form (a): chi^2/ndf without b, change of -2 ln L with b, b | fast terms free: chi^2/ndf without b, change with b, b | the same with k^3 and k^(4 - 4 alpha) allowed | fast terms free, ln k in place of k^q |
|---|---|---|---|---|---|---|---|---|
| 3 | 1/32 | 0 | k <= 0.5 | 0.63 | 193/119, -69.7, b = -0.28(3) | 120/117, -10.1, b = -0.59(18) | 117/118, -6.6, b = -0.57(22) | -9.7 |
| 3 | 1/32 | 1 | k <= 0.5 | 0.63 | 210/119, -98.2, b = -0.35(4) | 117/117, -16.4, b = -0.85(21) | 112/118, -12.1, b = -0.85(25) | -16.2 |
| 4 | 1/32 | 0 | k <= 0.8 | 0.5 | 199/107, -115.4, b = -0.47(4) | 92/105, -6.7, b = -0.55(21) | 88/106, -1.9, b = -0.47(34) | -6.4 |
| 4 | 1/32 | 1 | k <= 0.8 | 0.5 | 182/107, -91.6, b = -0.51(5) | 97/105, -9.2, b = -0.99(33) | 93/106, -5.6, b = -1.04(44) | -9.4 |
| 4 | 1/64 | 0 | k <= 0.8 | 0.5 | 110/107, -20.7, b = -0.20(4) | 90/105, -0.0, b = -0.04(20) | 90/106, -0.0, b = -0.03(34) | -0.0 |
| 4 | 1/64 | 1 | k <= 0.8 | 0.5 | 161/107, -25.6, b = -0.26(5) | 141/105, -5.0, b = -0.64(29) | 138/106, -3.5, b = -0.77(41) | -5.4 |
| 5 | 1/64 | 0 | k <= 0.8 | 0.4 | 58/43, -18.7, b = -0.36(8) | 40/41, -0.3, b = -0.36(70) | 40/42, -0.2, b = -0.33(77) | -0.2 |
| 5 | 1/64 | 1 | k <= 0.8 | 0.4 | 57/43, -13.7, b = -0.34(9) | 45/41, -1.4, b = +0.99(83) | 44/42, -1.3, b = +1.05(90) | -1.6 |
| 2 | 1/32 | 0 | k <= 0.5 | 0.77 | 277/196, -15.3, b = -0.16(4) | 236/194, -7.5, b = -0.44(16) | 233/195, -6.0, b = -0.54(22) | -9.5 |
| 2 | 1/32 | 1 | k <= 0.5 | 0.77 | 254/196, -20.7, b = -0.19(4) | 212/194, -14.2, b = -0.61(16) | 205/195, -6.8, b = -0.58(22) | -12.7 |

With the narrow priors of form (a) for the fast terms a slow term improves the fits very much, most of all at d = 3 and at d = 4 with p- = 1/32. With free fast terms the fits are acceptable without it, and the gain in -2 ln L corresponds to 3 to 4 standard errors at d = 3, 2.5 to 3 at d = 4 with p- = 1/32, at most 2.2 with p- = 1/64, and nothing at d = 5. It is smaller when k^3 and k^(4 - 4 alpha) are allowed as well. A logarithm is as good as the slow power in all cases. At d = 2, where no slow term is needed in the pure models, the gain is of the same size as at d = 3.

**Exponents of the models with evaporation.** Fits of these models alone (k <= 0.8; chi^2 and degrees of freedom after the semicolon; `src/evtab.py`):

| d | p- | (a), without evaporation | (a), with evaporation | (b2), without | (b2), with evaporation | fast terms free, with evaporation | known or published |
|---|---|---|---|---|---|---|---|
| 2 | 1/32 | 0.3865(7) | 0.3981(10); 623/454 | 0.3863(29) | 0.4086(34); 610/454 | 0.3992(11); 542/450 | 0.3869(4) |
| 3 | 1/32 | 0.3052(9) | 0.3367(20); 599/381 | 0.3096(39) | 0.3527(66); 584/381 | 0.3380(23); 437/377 | 0.3135(15) |
| 4 | 1/64 | 0.2458(16) | 0.2712(46); 105/92 | 0.2568(64) | 0.2790(180); 104/92 | 0.3004(165); 95/88 |  |
| 4 | 1/32 | 0.2458(16) | 0.2986(49); 103/92 | 0.2568(64) | 0.3248(182); 100/92 | 0.3121(175); 85/88 |  |
| 5 | 1/64 | 0.2006(40) | 0.2414(87); 44/43 | 0.2064(191) | 0.2297(263); 43/43 | 0.1953(565); 32/39 |  |

At d = 2 every form misses the known value by 0.012 to 0.022. Form (b2) is further away than form (a) at d = 2, 3 and 4. So no form used here describes these models, and including a slow term with the prior of (b2) does not repair the fit.

**Distance from the transition to the smooth phase** (runs of 1 January 2027, 00:49 to 00:59 UTC, made after all other tests of this section). For d > 2 the KPZ equation has a smooth phase with alpha = (2 - d)/2 at weak coupling, and evaporation can drive a growth model into it. For the restricted solid-on-solid model at d = 4 a transition was reported at a deposition probability of 0.88, a share of 0.12 of evaporation attempts (J. M. Kim 2020, doi:10.3938/jkps.77.1; only the abstract was read). In the programs used here growth is attempted with probability 1/2 and removal with probability p-. Short runs with p- = 1/4, 1/8 and 1/16 (12 to 80 s each) show where the models of this section stand. The exponents are ln(ratio)/(2 ln 2) for w^2 and for the power of one low mode (`src/evtrans.py`):

| d | model | p- | share of removal attempts | w^2, L = 16 | w^2, L = 32 | w^2, L = 64 | exponent of w, L = 16 to 32 | exponent of w, L = 32 to 64 | exponent of the mode (2,1,1), L = 16 to 32 | exponent of the mode (2,1,1), L = 32 to 64 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | m = 1 | 0 | 0.000 | 0.8486(1) | 1.3019(5) | 2.0026(11) | +0.309(1) | +0.311(1) | +0.296(1) | +0.310(1) |
| 3 | m = 1 | 1/32 | 0.059 | 0.7102(1) | 1.0394(4) | 1.5639(12) | +0.275(1) | +0.295(1) | +0.214(1) | +0.294(1) |
| 3 | m = 1 | 1/16 | 0.111 | 0.5774(4) | 0.7390(10) | 0.9652(26) | +0.178(1) | +0.193(2) | +0.042(2) | +0.131(3) |
| 3 | m = 1 | 1/8 | 0.200 | 0.4375(1) | 0.4638(1) | 0.4782(1) | +0.042(1) | +0.022(1) | -0.337(1) | -0.393(3) |
| 3 | m = 1 | 1/4 | 0.333 | 0.3796(1) | 0.3919(1) | 0.3982(1) | +0.023(1) | +0.011(1) | -0.500(2) | -0.505(3) |
| 3 | m = 0 | 0 | 0.000 | 1.1824(1) | 1.6906(5) | 2.4717(10) | +0.258(1) | +0.274(1) | +0.229(1) | +0.286(1) |
| 3 | m = 0 | 1/32 | 0.059 | 1.0629(2) | 1.4612(5) | 2.0832(12) | +0.230(1) | +0.256(1) | +0.157(1) | +0.267(1) |
| 3 | m = 0 | 1/16 | 0.111 | 0.9442(4) | 1.1984(11) | 1.5798(40) | +0.172(1) | +0.199(2) | +0.036(1) | +0.169(3) |
| 3 | m = 0 | 1/8 | 0.200 | 0.7851(2) | 0.8451(3) | 0.8823(3) | +0.053(1) | +0.031(1) | -0.261(1) | -0.278(3) |

| d | model | p- | share of removal attempts | w^2, L = 8 | w^2, L = 16 | w^2, L = 32 | exponent of w, L = 8 to 16 | exponent of w, L = 16 to 32 | exponent of the mode (2,1,1,0), L = 8 to 16 | exponent of the mode (2,1,1,0), L = 16 to 32 |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | m = 1 | 0 | 0.000 | 0.5104(1) | 0.7113(2) | 1.0011(14) | +0.239(1) | +0.246(1) | +0.058(1) | +0.218(1) |
| 4 | m = 1 | 1/64 | 0.030 | - | 0.6435(3) | 0.8926(15) | - | +0.236(1) | - | +0.205(1) |
| 4 | m = 1 | 1/32 | 0.059 | - | 0.5659(2) | 0.7614(13) | - | +0.214(1) | - | +0.150(1) |
| 4 | m = 1 | 1/16 | 0.111 | 0.3757(1) | 0.4212(3) | 0.4563(10) | +0.082(1) | +0.058(2) | -0.388(1) | -0.219(3) |
| 4 | m = 1 | 1/8 | 0.200 | 0.3213(1) | 0.3283(1) | 0.3302(1) | +0.016(1) | +0.004(1) | -0.828(1) | -0.881(2) |
| 4 | m = 1 | 1/4 | 0.333 | 0.3003(1) | 0.3044(1) | 0.3057(2) | +0.010(1) | +0.003(1) | -0.962(1) | -0.974(4) |
| 4 | m = 0 | 0 | 0.000 | 0.7941(1) | 1.0182(3) | 1.3374(13) | +0.179(1) | +0.197(1) | -0.068(1) | +0.161(1) |
| 4 | m = 0 | 1/64 | 0.030 | - | 0.9557(3) | 1.2397(18) | - | +0.188(1) | - | +0.144(1) |
| 4 | m = 0 | 1/32 | 0.059 | - | 0.8870(2) | 1.1188(13) | - | +0.167(1) | - | +0.097(1) |
| 4 | m = 0 | 1/16 | 0.111 | 0.6707(2) | 0.7475(4) | 0.8321(16) | +0.078(1) | +0.077(1) | -0.411(1) | -0.149(3) |
| 4 | m = 0 | 1/8 | 0.200 | 0.6066(1) | 0.6209(1) | 0.6253(1) | +0.017(1) | +0.005(1) | -0.782(1) | -0.804(2) |

- With p- = 1/8 both models are smooth at d = 3 and 4: the width stops growing, and the exponent of the mode falls towards the value of the smooth phase, -0.5 and -1.
- With p- = 1/16 the width grows at d = 4 with an exponent of only 0.06 to 0.08, so the models are close to the transition. At d = 3 they are in the rough phase, but the exponent of the mode is still lower by 0.12 to 0.18 than without evaporation between L = 32 and 64.
- With p- = 1/32, the rate used most in this work, the exponent of the mode is lower by 0.06 to 0.08 between L = 16 and 32 at d = 3 and 4, and by 0.02 between L = 32 and 64 at d = 3.

So at the sizes used here the models with p- = 1/32 still show large effects of the transition, and this limits what their fits can say about the models without evaporation. It does not explain the slow term found in them. In a simple crossover from the transition the effective exponent approaches its limit from below, the ratio of the powers falls steadily towards a constant, and a fit without a slow term gives an alpha that is too small. Observed are a ratio that rises again for k below 0.3 to 0.5 (table above) and an alpha that is too large. With p- = 1/16 the ratio falls down to the smallest k of these runs, from -0.39 to -0.99 in ln P at d = 3 (m = 1, mode (2,1,1), L = 16 to 64) and from -0.82 to -1.43 at d = 4 (L = 16 to 32). (The first version of this paragraph took the crossover for the origin of the slow term. That was wrong, for the reason given.) The calibration of the skewness above assumes that the response to evaporation is linear. So near the transition this is not guaranteed.

**Is weak evaporation a temperature? (step T).** The models without evaporation are polymers at temperature zero (section 4e). If evaporation switched on the temperature and nothing else, the slow term would be exactly absent in the pure models, and the failure of the fit form for evaporating models would say nothing about them. Test: polymers h'(x) = T ln[sum over the neighbours y of exp(h(y)/T)] + ln U(x) with uniform U, at T = 0 and three small temperatures, with the same random numbers (`src/tpoly.c`; d = 3: T = 0.04, 0.07, 0.10, L = 16 to 48; d = 2: T = 0.05, 0.10, 0.15, L = 16 to 64). One operator has one ratio of its amplitudes in the skewness S_q and in ln P_n. The criterion was written before the runs: "same" if this ratio agrees with evaporation within 2 combined errors for q = 2, 4, 8 with compatible exponents, "different" if it deviates by more than 3, otherwise "undecided".

| polymers, ln P(T)/P(0) | k = 0.9 | 0.6 | 0.38 | 0.29 | 0.20 | 0.13 | 0.10 |
|---|---|---|---|---|---|---|---|
| d = 3, T = 0.04 | -0.0040 | -0.0084 | -0.0130(2) | -0.0141(4) | -0.0115(10) | -0.013(4) | - |
| d = 3, T = 0.07 | -0.0105 | -0.0243(1) | -0.0412(4) | -0.0468(7) | -0.0444(17) | -0.047(7) | - |
| d = 3, T = 0.10 | -0.0162 | -0.0421(2) | -0.0797(6) | -0.0990(10) | -0.1058(24) | -0.097(10) | - |
| d = 2, T = 0.10 | -0.0030 | -0.0002 | +0.0023(1) | +0.0040(2) | +0.0077(3) | +0.0135(7) | +0.0149(14) |
| d = 2, T = 0.15 | -0.0031 | +0.0049(1) | +0.0122(1) | +0.0167(2) | +0.0254(5) | +0.0367(10) | +0.0407(20) |

**Result: undecided.** At d = 3 the ratio of the amplitudes is -1.9(9), -2.9(8), -3.1(9) for q = 2, 3, 4 at T = 0.10 (k <= 0.5, L >= 24, blocks of at least 8 sites) and -0.9(6), -1.1(5), -0.6(6) at T = 0.07, against about -0.65 for evaporation; the amplitude in ln P changes sign with the window of k. Two reasons: the skewness of small blocks is dominated by the skewness of the local noise ln U, so that only few blocks can be used, and the runs reach only k >= 0.13, while the slow part of the response to evaporation shows only below k = 0.3. What can be read off directly: at d = 3 temperature lowers the power by a factor that is constant for k < 0.3 within the errors; at d = 2 it raises the power, evaporation lowers it. So the statement "evaporation acts like a temperature" (section 4e) has no support from these data, and it is not used.

## 11. Where the published excesses come from

### 11.0 Published values, for and against

The posing paper (arXiv:2611.26166) lists the values marked with a star. The other values were found during this work, some of them only in the evening. The growth exponent of the restricted solid-on-solid model with an optimized restriction in 4 + 1 dimensions is quoted from arXiv:1603.08457. Values of beta are converted with alpha + z = 2, that is alpha = 2 beta/(1 + beta); these rows ("growth") are conversions and no quoted values of alpha. The rows "growth exponents" are averages over several models (arXiv:2212.03847), converted in the posing paper; they were missing here until the fourth review.

| d | alpha | model and method | source |
|---|---|---|---|
| 3 | 0.3135(15) * | RSOS, stationary widths | arXiv:cond-mat/0005105 |
| 3 | 0.312(2) * | ballistic deposition, intrinsic width | arXiv:1603.08457 |
| 3 | 0.3115(6) | KPZ equation (Euler) and a polymer, growth, beta = 0.1845(4) | doi:10.1103/PhysRevE.111.014147, abstract |
| 3 | 0.314(6) * | growth exponents | arXiv:2212.03847 |
| 3 | 0.3087(21) | RSOS, stationary temporal correlation; my conversion of an effective slope 2 beta = 0.365(3); the paper itself quotes a plateau at beta = 0.1838, which gives 0.3105 | arXiv:2607.28106 |
| 3 | 0.308(2) | RSOS (1993) | doi:10.1007/BF01048047, value quoted in arXiv:0907.3297 |
| 3 | 0.29(1) * | d-mer (single step) | arXiv:0907.3297 |
| 3 | 0.280(7) * | etching model | quoted in arXiv:2611.26166 |
| 4 | 0.2537(8) * | RSOS, stationary widths | arXiv:1210.2512 |
| 4 | 0.255(3) | RSOS, stationary widths, L <= 28 | arXiv:cond-mat/0005105 |
| 4 | 0.251(5) * | ballistic deposition | arXiv:1603.08457 |
| 4 | 0.273(9) | RSOS with an optimized restriction parameter, growth, beta = 0.158(6) | quoted in arXiv:1603.08457 |
| 4 | 0.264(9) * | growth exponents, average over models (contains the value of the line above) | arXiv:2212.03847 |
| 4 | 0.245(5) * | d-mer, stationary widths, L = 16 to 128 | arXiv:0907.3297 |
| 4 | 0.261(15) | d-mer, growth, beta = 0.15(1) | arXiv:0907.3297 |
| 4 | **0.245(1)** | RSOS (1993) | doi:10.1007/BF01048047, value quoted in arXiv:0907.3297 |
| 4 | 0.205(3) * | etching model | quoted in arXiv:2611.26166 |
| 5 | 0.232(7) * | zero-temperature polymer, L <= 32 | doi:10.1088/1742-5468/ab4e8c |
| 5 | 0.225(8) * | growth exponents | arXiv:2212.03847 |
| 5 | 0.22(1) * | d-mer, stationary widths, L = 8 to 64 | arXiv:0907.3297 |
| 5 | 0.206(8) | d-mer, growth, beta = 0.115(5) | arXiv:0907.3297 |
| 5 | 0.205(15) | RSOS, L <= 15 | arXiv:cond-mat/0105158 |
| 5 | 0.198(16) | RSOS (1993), growth, beta = 0.11(1) | value quoted in arXiv:0907.3297 |
| 5 | 0.154(2) * | etching model | quoted in arXiv:2611.26166 |
| 6 | 0.197(8) * | zero-temperature polymer, L <= 32 | doi:10.1088/1742-5468/ab4e8c |
| 6 | 0.197(8) * | growth exponents | arXiv:2212.03847 |
| 6 | 0.117(1) * | etching model | quoted in arXiv:2611.26166 |

So the literature was divided before this work. At d = 5 the values 0.232(7) and 0.225(8) lie more than 3 of their errors above 1/5, and at d = 6 both listed values of this kind, 0.197(8), lie 3.8 errors above 1/6. They are not independent: the averages of arXiv:2212.03847 (Table I there) contain the growth exponents of the same polymer study (0.130(6) as one of five values at d = 5, 0.110(7) as one of four at d = 6). Converted one by one, the growth exponents of that table give 0.253 to 0.273 at d = 4, 0.206 to 0.231 at d = 5 and 0.190 to 0.204 at d = 6. The etching values for d = 4 to 6 lie close to or below the lower bound 1/(d + 1). At d = 4 the value 0.273(9) lies 2.5 of its errors above 1/4. The value 0.245(1) of 1993 is 5 of its errors below 1/4 and 6.8 combined errors below 0.2537(8). The posing paper does not list it. At d = 3 the values between 0.3115 and 0.3135 come from three groups and three methods.

### 11a. d = 4: the fit form and the smallest sizes

The published value alpha(4) = 0.2537(8) (arXiv:1210.2512) comes from a simultaneous fit of the second, third and fourth cumulants of the height, w_n = A_n L^(n alpha) (1 + B_n L^(-omega)), with one common omega. The paper gives omega = 1.11(9) and A_2 = 0.171(1). The same fit was repeated with the widths measured here for the same model (m = 1). The second form contains in addition the short-scale part of the height, i.e. independent constants C, c_3, c_4 in the cumulants, and omega = 2 - 2 alpha (`src/pubfit4.py`).

| d | model | sizes | form of w_n(L) | alpha | chi2/ndf | omega | C |
|---|---|---|---|---|---|---|---|
| 4 | m=1 | 8-128 | published, no constant | 0.2540(0.0005) | 44.2/19 | 0.99(0.01) | - |
| 4 | m=1 | 8-128 | with short-scale part | 0.2547(0.0033) | 15.5/17 | 2-2 alpha | 0.018(0.014) |
| 4 | m=1 | 12-128 | published, no constant | 0.2538(0.0011) | 14.1/16 | 0.87(0.02) | - |
| 4 | m=1 | 12-128 | with short-scale part | 0.2569(0.0060) | 9.6/14 | 2-2 alpha | 0.032(0.029) |
| 4 | m=1 | 16-128 | published, no constant | 0.2539(0.0018) | 9.1/13 | 0.80(0.04) | - |
| 4 | m=1 | 16-128 | with short-scale part | 0.2636(0.0125) | 7.8/11 | 2-2 alpha | 0.073(0.069) |
| 4 | m=1 | 24-128 | published, no constant | 0.2549(0.0040) | 7.9/10 | 0.72(0.10) | - |
| 4 | m=1 | 24-128 | with short-scale part | 0.2706(0.0274) | 7.0/8 | 2-2 alpha | 0.115(0.170) |

The published fit uses all its sizes from L = 8 upwards. The same form fitted to the widths of this work for the same model (m = 1) reproduces the published value, for every choice of the smallest size: 0.2540(0.0005), 0.2538(0.0011), 0.2539(0.0018) and 0.2549(0.0040) for L >= 8, 12, 16 and 24. For L >= 8 chi^2 is about twice the number of degrees of freedom; the paper reports a misfit as well (section 4d). The fitted omega falls from 1.0 to 0.75 when small sizes are left out. With the short-scale part chi^2 is normal and alpha is 0.2547(0.0033) (L >= 8) and 0.2569(0.0060) (L >= 12); the constant C is not significant, but the error is seven times larger. So the data of this model alone do **not** show that a missing constant causes the excess. They show that the error 0.0008 holds only within the assumed form.

**Update scheme.** The paper of 2013 describes the model with randomly selected sites. Its program for the largest sizes updates all even and then all odd sites with probability 1/2, as the program used here does; for the program behind the small sizes (L = 8 to 33; for L = 64 text and table of the paper name different programs) the scheme is not stated. The fit that the same group published in 2000 (arXiv:cond-mat/0005105: alpha(4) = 0.255(3), sizes L = 10 to 28) rests on randomly selected sites. Two schemes in one fit would bias alpha if their widths differ. The model was therefore also simulated with random sites, with a separate program (`src/rsq.c`; checked against a plain program at L = 8, 12 and 16, end of section 11c), and compared with the widths of this work and with both published fits (a number above 1 in the columns "fit" means that the measured width is larger):

| L | w2, random sites | w2, sublattices | ratio of w2 | random sites / fit of 2000 | random sites / fit of 2013 | sublattices / fit of 2000 | sublattices / fit of 2013 |
|---|---|---|---|---|---|---|---|
| 8 | 0.51635(18) | 0.51038(7) | 1.0117(4) | 1.0034(3) | 1.0140(4) | 0.9918(1) | 1.0023(1) |
| 12 | 0.62516(53) | 0.61853(17) | 1.0107(9) | 1.0030(9) | 1.0124(9) | 0.9924(3) | 1.0017(3) |
| 16 | 0.71755(121) | 0.71127(19) | 1.0088(17) | 1.0019(17) | 1.0105(17) | 0.9931(3) | 1.0017(3) |
| 24 | 0.87688(285) | 0.86834(38) | 1.0098(33) | 1.0035(33) | 1.0114(33) | 0.9937(4) | 1.0016(4) |
| 32 | 1.01405(640) | 1.00136(67) | 1.0127(64) | 1.0061(64) | 1.0138(64) | 0.9935(7) | 1.0011(7) |

The published parameters are rounded; this alone allows deviations of up to 0.7 % (fit of 2000) and 0.4 % (fit of 2013) in w2.

- Random sites give values of w2 that are about 1 % larger at all sizes; the ratio is constant within its errors (1.0114(3)). The ratio of w_3 is 1.0268(7) at L = 8 and 1.0175(34), 1.0168(66) and 1.0189(129) at L = 16, 24 and 32, so at the smallest sizes the scheme changes w_3 by more than the amplitude. A difference of the exponents is not seen.
- The fit of 2000 agrees with the widths for random sites, the fit of 2013 with those for sublattices; the same holds for w_3 and w_4 (`reviews/review_delta3.md`). So two published fits are reproduced, each with its own scheme. The paper of 2013 prints no widths, so the scheme of its small sizes is inferred from its fit: for L = 8 to 32 the fit has the amplitude of the sublattice scheme, which the paper states for its largest sizes, although its description of the model and the paper of 2000 suggest random sites for the small ones.
- Would a mixture have mattered? With the widths of this work for L <= 128, and those of the small sizes multiplied by the ratio above (w_3 and w_4 by its powers 3/2 and 2), the published form gives:

| small sizes | changed up to | alpha, L = 8 to 128 | alpha, L = 12 to 128 |
|---|---|---|---|
| sublattices, as measured | - | 0.2540(5), chi^2 44.2/19 | 0.2538(11), chi^2 14.1/16 |
| amplitude of random sites | L = 32 | 0.2500(5), chi^2 189.6/19 | 0.2450(11), chi^2 90.1/16 |
| amplitude of random sites | L = 64 | 0.2534(5), chi^2 64.8/19 | 0.2522(11), chi^2 26.2/16 |
| amplitude smaller by the same factor | L = 32 | 0.2579(5), chi^2 63.0/19 | 0.2615(10), chi^2 42.0/16 |
| amplitude smaller by the same factor | L = 64 | 0.2546(5), chi^2 45.2/19 | 0.2553(11), chi^2 20.5/16 |

A step of 1 % between L = 32 and the next size moves alpha by 0.004, five times the published error and as much as the whole excess over 1/4; a step after L = 64 moves it by less than 0.001 for L >= 8. Random sites at the small sizes lower alpha in this test. With the measured widths for random sites at L <= 32 in place of the scaled ones the referee finds 0.2501(9) and 0.2546(9) for the two positions of the step, so alpha falls by 0.004 or stays the same. So a mixture with random sites at the small sizes would not explain a value that is too high.
- The published form fitted to the widths for random sites alone gives 0.2547(35) for L >= 8 and 0.2592(94) for L >= 12, in agreement with 0.255(3).

**Both models together.** The exponent and the ratios A_3/A_2^1.5 and A_4/A_2^2 (skewness and kurtosis of the height in the limit) are universal. They must be the same for m = 1 and m = 0. This is a much stronger test of the form (`src/pubjoint.py`; the fits of m = 0 alone are in `tables/d4_pubtab.txt`):

| d | models | sizes | form of w_n(L), common alpha and amplitude ratios | alpha | chi2/ndf | omega | C, m = 1; 0 |
|---|---|---|---|---|---|---|---|
| 4 | 1, 0 | 8-192 | published, no constant | 0.2371(0.0003) | 6496.1/45 | 0.51(0.00) | - |
| 4 | 1, 0 | 8-192 | with short-scale part | 0.2515(0.0023) | 61.0/40 | 2-2 alpha | 0.006(0.010); 0.254(0.012) |
| 4 | 1, 0 | 12-192 | published, no constant | 0.2406(0.0005) | 742.6/39 | 0.49(0.00) | - |
| 4 | 1, 0 | 12-192 | with short-scale part | 0.2514(0.0041) | 38.4/34 | 2-2 alpha | 0.005(0.021); 0.259(0.024) |
| 4 | 1, 0 | 16-192 | published, no constant | 0.2419(0.0007) | 201.1/33 | 0.50(0.00) | - |
| 4 | 1, 0 | 16-192 | with short-scale part | 0.2553(0.0081) | 33.8/28 | 2-2 alpha | 0.028(0.046); 0.295(0.055) |
| 4 | 1, 0 | 24-192 | published, no constant | 0.2431(0.0014) | 56.5/27 | 0.49(0.01) | - |
| 4 | 1, 0 | 24-192 | with short-scale part | 0.2744(0.0199) | 29.7/22 | 2-2 alpha | 0.149(0.120); 0.463(0.144) |

The form without a constant fails for the pair of models (chi^2 far above the number of degrees of freedom for every smallest size). The form with a constant fits for L >= 12 and gives 0.2515(0.0023) for L >= 8 and 0.2514(0.0041) for L >= 12. The constant is compatible with zero for m = 1 and about 0.24 for m = 0. These values lie between the result of the low modes (section 6) and the published one and agree with both: the published value is 1.3 and 1.2 combined errors higher, the protocol value 1.8 and 0.6 errors lower. So the widths alone do not decide between them. The low modes have smaller errors, because no constant has to be fitted, but with a slow term allowed they do not decide either (section 6g). The widths come from the same runs, so they are not an independent measurement.

### 11b. d = 5: widths of the growth models

The same two fits for d = 5, first for m = 1 alone, then for both models together with a common alpha and common ratios A_3/A_2^1.5 and A_4/A_2^2 (section 11a; m = 0 alone: `tables/d5_pubtab.txt`):

| d | model | sizes | form of w_n(L) | alpha | chi2/ndf | omega | C |
|---|---|---|---|---|---|---|---|
| 5 | m=1 | 8-64 | published, no constant | 0.2089(0.0025) | 68.4/13 | 0.86(0.03) | - |
| 5 | m=1 | 8-64 | with short-scale part | 0.2085(0.0187) | 31.6/11 | 2-2 alpha | 0.036(0.069) |
| 5 | m=1 | 12-64 | published, no constant | 0.1565(0.0044) | 22.1/10 | 0.29(0.07) | - |
| 5 | m=1 | 12-64 | with short-scale part | 0.1792(0.0303) | 12.1/8 | 2-2 alpha | -0.072(0.159) |
| 5 | m=1 | 16-64 | published, no constant | 0.1518(0.0075) | 13.5/7 | 0.32(0.13) | - |
| 5 | m=1 | 16-64 | with short-scale part | 0.2069(0.1224) | 8.1/5 | 2-2 alpha | 0.087(0.560) |

| d | models | sizes | form of w_n(L), common alpha and amplitude ratios | alpha | chi2/ndf | omega | C, m = 1; 0 |
|---|---|---|---|---|---|---|---|
| 5 | 1, 0 | 8-64 | published, no constant | 0.1858(0.0006) | 813.2/30 | 0.39(0.00) | - |
| 5 | 1, 0 | 8-64 | with short-scale part | 0.2018(0.0113) | 48.7/25 | 2-2 alpha | 0.006(0.044); 0.253(0.048) |
| 5 | 1, 0 | 12-64 | published, no constant | 0.1899(0.0011) | 98.6/24 | 0.39(0.00) | - |
| 5 | 1, 0 | 12-64 | with short-scale part | 0.1951(0.0220) | 24.5/19 | 2-2 alpha | -0.008(0.101); 0.252(0.111) |
| 5 | 1, 0 | 16-64 | published, no constant | 0.1914(0.0019) | 43.9/18 | 0.39(0.01) | - |
| 5 | 1, 0 | 16-64 | with short-scale part | 0.2086(0.0702) | 15.7/13 | 2-2 alpha | 0.081(0.320); 0.324(0.350) |

For m = 1 alone both forms give 0.209 for L >= 8, with a bad chi^2. Without the smallest sizes the form without a constant moves to 0.15 to 0.16, still with a poor chi^2, and the form with a constant has errors of 0.03 and more. So the widths of one model do not determine alpha(5). For the two models together the form without a constant fails. The form with a constant gives 0.202(11) for L >= 8, 2.3 combined errors below the published 0.232(7), but with chi^2 = 49 for 25 degrees of freedom, and 0.195(22) with a good chi^2 for L >= 12. The widths agree with the result of section 7, but they are less precise than the low modes.

**The constant and the d-mer estimates.** arXiv:0907.3297 gives alpha(4) = 0.245(5) and alpha(5) = 0.22(1) for the d-mer model, which is a single-step growth model. There the constant W^2 = 1/4 of the flat zigzag surface is subtracted and the local slopes of the width are extrapolated linearly in 1/L. The same procedure applied to the single-step widths measured here (m = 0, d = 5), for several constants C (`src/dmer.py`):

| C | 8->16 | 12->24 | 16->32 | 24->48 | 32->64 | fit alpha + a/L to neighbouring sizes: alpha, chi2/ndf |
|---|---|---|---|---|---|---|
| 0 | 0.1376(0.0007) | 0.1470(0.0009) | 0.1491(0.0016) | 0.1557(0.0028) | 0.1600(0.0050) | 0.1645(0.0017), 1.7/4 |
| 0.1 | 0.1569(0.0008) | 0.1652(0.0010) | 0.1659(0.0018) | 0.1709(0.0030) | 0.1742(0.0054) | 0.1791(0.0019), 2.3/4 |
| 0.2 | 0.1826(0.0009) | 0.1885(0.0011) | 0.1869(0.0020) | 0.1895(0.0033) | 0.1912(0.0059) | 0.1958(0.0022), 3.7/4 |
| 0.25 | 0.1989(0.0010) | 0.2028(0.0012) | 0.1996(0.0022) | 0.2004(0.0035) | 0.2010(0.0062) | 0.2050(0.0023), 4.7/4 |
| 0.3 | 0.2185(0.0011) | 0.2195(0.0013) | 0.2141(0.0023) | 0.2126(0.0037) | 0.2119(0.0064) | 0.2147(0.0025), 5.9/4 |

With C = 1/4 the effective exponents are 0.198 to 0.203 at all sizes, and the extrapolation gives 0.205(2). A change of C by 0.05 changes alpha by 0.01. So a width analysis needs the constant from elsewhere, or a measurement that does not contain it. The published value 0.22(1) is not reproduced. The d-mer model uses random sequential updates and is therefore a different model; the reason for its larger value is not found here.

### 11c. d = 5 and 6: zero-temperature polymers

The published alpha(5) = 0.232(7) comes from the ground-state energy of a directed polymer on L <= 32. A model of this kind was simulated here as well (`src/dp.c`: E(x,t+1) = min over neighbours of E(y,t) + eps(x,t+1); L = 8 to 32). Its width grows very slowly: w^2 = 25.947(2), 26.205(2), 26.371(2), 26.633(5), 26.835(9) for L = 8, 12, 16, 24, 32. Of this, 21.25 is the variance of the last site energy, which is added independently and does not depend on L. Three simple forms were fitted (last table of this section). For L >= 8 a power law with a constant or with one correction factor does not fit (chi^2 about 20 for 2 degrees of freedom), and with both alpha is 0.27 with chi^2 = 7.4 for 1 (p = 0.006). For L >= 12 a power law plus a constant gives alpha = 0.14(3), and a power law with one correction factor but without a constant gives 0.01 or 0.50, two minima of equal quality. (The second form, A L^(2 alpha) (1 + B L^-(2 - 2 alpha)), can describe a nearly constant width with alpha near 0, or with alpha near 1/2, where its two terms are L and 1.) The low modes of this polymer have very strong corrections as well (the ratio of its mode power to that of m = 1 still changes by a factor 1.3 between L = 24 and 32 for n = (2,1,1,1,0)). It was therefore not used in the fits of section 7. It shows that for a polymer of this type the sizes L <= 32 do not determine alpha at the level of 0.03. It is not a repetition of the published analysis, whose details were not accessible.

**Another distribution of the energies, and d = 6.** In the polymer above one site in 16 has the energy zero, and at d = 6 a path can choose among 12 neighbours in every step. So the number of levels may matter, and it does: at d = 6 distributions with P(0) = 1/8 or 1/2 give a width that does not grow at all, because the sites with energy zero percolate, and with 32 levels in place of 16 the width grows, relative to the variance of a site energy, 1.4(2) times as much between L = 8 and 12 (short test runs, `log.md`, 1 January, 05:27). Therefore a second polymer was simulated, whose site energy is the sum of two such numbers, so that P(0) = 1/256. The runs for d = 6 and for the second polymer were made on 1 January between 05:02 and 05:38 UTC (commands in `src/rsq_jobs.sh`; plain code for 16 levels at d = 6, L = 8 gives w^2 = 24.473(4)):

| d | site energies | variance of one site energy | w^2, L = 8 | L = 12 | L = 16 | L = 24 | L = 32 | growth from L = 8 to the largest size |
|---|---|---|---|---|---|---|---|---|
| 5 | uniform on 0 to 15 | 21.25 | 25.947(2) | 26.205(2) | 26.371(2) | 26.633(5) | 26.835(9) | 0.888(9) |
| 5 | sum of two, each uniform on 0 to 15 | 42.5 | 69.693(8) | 72.843(12) | 75.200(26) | 78.857(99) | 81.746(162) | 12.05(16) |
| 6 | uniform on 0 to 15 | 21.25 | 24.4673(9) | 24.5537(14) | 24.613(2) | 24.701(7) | - | 0.234(7) |
| 6 | sum of two, each uniform on 0 to 15 | 42.5 | 64.697(15) | 66.500(24) | 67.695(53) | 69.649(111) | - | 4.95(11) |

The next table shows which values of alpha three simple forms allow (`src/dpprof.py`; for every fixed alpha, in steps of 0.00002, chi^2 is minimised over the amplitudes): C + A L^(2 alpha) ("constant"), A L^(2 alpha) (1 + B L^-(2 - 2 alpha)) ("correction factor"), and both together. All minima with chi^2 within 4 of the lowest value are listed; a single number in the last two columns stands for an interval narrower than 0.004.

| d | site energies | sizes | form of w^2(L) | alpha at the minima of chi^2 (chi^2) | degrees of freedom | alpha with chi^2 within 1 of the lowest value | within 4 |
|---|---|---|---|---|---|---|---|
| 5 | uniform, 16 levels | 8-32 | constant | 0.018 (20.6) | 2 | 0.01 to 0.03 | below 0.01 to 0.04 |
| 5 | uniform, 16 levels | 8-32 | correction factor | 0.012 (20.7), 0.506 (19.9) | 2 | 0.012, 0.506 | 0.012, 0.506 |
| 5 | uniform, 16 levels | 8-32 | constant and correction factor | 0.267 (7.4) | 1 | 0.19 to 0.35 | 0.12 to 0.42 |
| 5 | uniform, 16 levels | 12-32 | constant | 0.144 (0.1) | 1 | 0.11 to 0.17 | 0.08 to 0.20 |
| 5 | uniform, 16 levels | 12-32 | correction factor | 0.014 (0.1), 0.504 (0.3) | 1 | 0.014, 0.504 | 0.014, 0.504 |
| 5 | sum of two | 8-32 | constant | 0.103 (2.2) | 2 | 0.09 to 0.11 | 0.08 to 0.12 |
| 5 | sum of two | 8-32 | correction factor | 0.059 (4.8), 0.525 (1.0) | 2 | 0.525 | 0.059, 0.525 |
| 5 | sum of two | 8-32 | constant and correction factor | 0.223 (0.0), 0.451 (0.0) | 1 | 0.14 to 0.52 | 0.07 to 0.58 |
| 5 | sum of two | 12-32 | constant | 0.142 (0.0) | 1 | 0.11 to 0.17 | 0.09 to 0.20 |
| 5 | sum of two | 12-32 | correction factor | 0.063 (0.1), 0.524 (0.0) | 1 | 0.061 to 0.065, 0.524 | 0.059 to 0.068, 0.520 to 0.527 |
| 6 | uniform, 16 levels | 8-24 | constant | below 0.01 (0.4) | 1 | below 0.01 to 0.04 | below 0.01 to 0.09 |
| 6 | uniform, 16 levels | 8-24 | correction factor | 0.004 (0.3), 0.502 (0.4) | 1 | 0.004, 0.502 | 0.004, 0.502 |
| 6 | sum of two | 8-24 | constant | 0.009 (2.4) | 1 | below 0.01 to 0.05 | below 0.01 to 0.08 |
| 6 | sum of two | 8-24 | correction factor | 0.032 (2.2), 0.517 (2.5) | 1 | 0.032, 0.517 | 0.028 to 0.036, 0.515 to 0.519 |

For the second polymer at d = 5 (L = 8 to 32) all three forms have an acceptable chi^2, but alpha is 0.103 with a constant, 0.525 with a correction factor and 0.223 with both; with both, chi^2 stays within 4 of its minimum for alpha from 0.07 to 0.58. At d = 6 (L = 8 to 24) a constant gives alpha below 0.1 for both polymers, and the correction factor has two narrow minima, one near 0 and one near 1/2. So at these sizes the form of the fit decides the value of alpha. At d = 5 an error of 0.007 from the widths of such polymers on L <= 32 can hold only within one form. At d = 6 the runs end at L = 24; a run with L = 32 was stopped after two minutes, because its expected error was too large to help. None of this shows that the published values are wrong: the published polymers may have other energies and a smaller constant, and their analysis may control the constant in a way that the abstract does not tell. (Sizes up to 32 are stated for d = 5 in arXiv:2611.26166; that they hold for d = 6 as well is taken from the task of this work.)

**Checks of these runs.** Plain programs without any optimisation (`src/naive.c`, `src/naive_dp.c`) were run for the random sites of section 11a and for the second polymer (table below, `src/chkplain.py`; for random sites at L = 8 three plain runs gave 0.5159(3), 0.5164(4) and 0.516(1), the fast program 0.5164(2)):

| width w2 of | plain program, first runs (number) | plain program, later runs (number) | plain program, all | chi^2 of all plain runs | fast program, data used | fast program, later runs | plain minus data used, in errors |
|---|---|---|---|---|---|---|---|
| random sites, d = 4, L = 12 | 0.6253(19) (4) | - | 0.6253(19) | 14.6/3 | 0.6252(5) | - | +0.1 |
| random sites, d = 4, L = 16 | 0.7257(22) (5) | 0.7163(19) (16) | 0.7200(18) | 39.6/20 | 0.7175(12) | 0.7170(10) | +1.2 |
| polymer, sum of two energies, d = 5, L = 8 | 69.694(11) (3) | - | 69.694(11) | 2.0/2 | 69.693(8) | - | +0.0 |
| polymer, sum of two energies, d = 6, L = 8 | 64.621(23) (4) | 64.728(17) (12) | 64.690(19) | 26.4/15 | 64.697(15) | 64.701(8) | -0.3 |

The averages of the plain runs carry the larger one of two errors, the one from the blocks inside the runs and the one from the scatter of the runs. At first the plain runs were 3.2 errors above the fast program for L = 16 and 2.9 errors below it for d = 6. Both tests were therefore repeated with new seeds and with both programs. The later plain runs differ from the first ones by 3.4 and 3.8 errors; they agree with the data used, and so do the averages over all plain runs. So the fast programs pass this check, with an accuracy of about 0.3 % for random sites and 0.03 % for the polymers. But in three of the four cases the plain runs scatter more than their block errors allow (p = 0.002, 0.006 and 0.034). No error was found in the programs, and this scatter is not explained. The data used in the tables of this section and of section 11a were not changed. The four runs with random sites at L = 16 that are used scatter more than their errors allow as well (chi^2 = 12.7 for 3 degrees of freedom; with the scatter of the runs as error the value is 0.7175(24)); the 16 later runs of the same program do not (20.1 for 15) and give the same mean.

The polymer runs start from a flat surface, and the first 3 L^z are left out. Many short runs from a flat start show that this is enough (`src/dpstart.py`):

| d | L | samples | time since the flat start / L^z | w2 | minus the stationary value | in errors |
|---|---|---|---|---|---|---|
| 5 | 16 | 1280 | 0.19 to 0.19 | 73.30(6) | -1.90(6) | -30.7 |
| 5 | 16 | 1280 | 0.48 to 0.48 | 75.25(10) | +0.05(10) | +0.5 |
| 5 | 16 | 1280 | 0.95 to 1.05 | 75.07(7) | -0.13(8) | -1.7 |
| 5 | 16 | 1280 | 1.43 to 1.52 | 75.29(8) | +0.09(8) | +1.1 |
| 5 | 16 | 1280 | 1.81 to 2.19 | 75.29(6) | +0.09(7) | +1.4 |
| 5 | 16 | 1280 | 2.48 to 2.57 | 75.30(8) | +0.10(9) | +1.2 |
| 5 | 16 | 1280 | 2.76 to 3.24 | 75.22(5) | +0.02(6) | +0.3 |
| 5 | 16 | 1280 | 3.33 to 4.09 | 75.25(5) | +0.05(5) | +0.9 |
| 5 | 16 | 1280 | 4.19 to 4.76 | 75.13(5) | -0.08(6) | -1.4 |
| 6 | 12 | 640 | 0.21 to 0.21 | 64.87(3) | -1.63(4) | -40.9 |
| 6 | 12 | 640 | 0.53 to 0.53 | 66.48(8) | -0.02(8) | -0.2 |
| 6 | 12 | 640 | 0.95 to 1.05 | 66.57(7) | +0.07(7) | +0.9 |
| 6 | 12 | 640 | 1.47 to 1.58 | 66.34(5) | -0.16(6) | -2.7 |
| 6 | 12 | 640 | 1.89 to 2.10 | 66.49(6) | -0.01(6) | -0.2 |
| 6 | 12 | 640 | 2.42 to 2.52 | 66.54(8) | +0.04(8) | +0.5 |
| 6 | 12 | 640 | 2.73 to 3.26 | 66.52(5) | +0.02(5) | +0.4 |
| 6 | 12 | 640 | 3.36 to 4.10 | 66.51(5) | +0.01(5) | +0.3 |
| 6 | 12 | 640 | 4.20 to 5.25 | 66.49(4) | -0.01(4) | -0.3 |

The width reaches its final value within about one L^z. Larger sizes were not tested in this way.

## 12. Checks of the codes and of the estimator

| check | result |
|---|---|
| bit-sliced code against a plain integer code (`src/naive_p.c`), L=8; w^2, third and fourth moments, lowest mode (`src/check_plain2.py`, 12 plain runs each) | d=4, m=1: +0.3, -0.3, 0.0, -0.2 sigma; d=5, m=0: +0.1, +0.2, +0.2, -0.3 sigma |
| the same, w^2 only, m=0-3 at d=5, m=0,1 at d=4, polymer at d=4,5 | agree within errors (log.md) |
| the same, d=6, L=8 | m=0: 0.6929(15) / 0.6905(27); m=1: 0.4212(6), 0.4216(11) / 0.4203(11) |
| the same, d=3, L=32, m=1 | w^2 1.282(7) / 1.291(24), velocity 0.183389 / 0.183377 |
| temporal tiles against plain sweeps with site-indexed random numbers | bit-identical |
| lattice splits (assignment of the lattice to the 512 bit lanes) of the largest runs against splits validated on small lattices; growth from a flat surface at the full size, 10-40 seeds each (`src/splitcheck.sh`) | d=5 L=64; d=4 L=64, 96, 128, 192; d=6 L=32 (both models), 48: mean height, three moments and mode powers in shells agree; largest deviation 1.4 to 2.5 standard errors among about 45 correlated numbers per case |
| published value at published sizes: d=4 RSOS, w^2 divided by the fit function of arXiv:1210.2512 | 1.0023(2) to 0.9998(48) for L = 8-64 |
| aliasing correction: identical configurations analysed with blocks of 1 and 2^d sites | m=1, d=5, L=24: 22 modes with predicted bias > 0.02 %: chi^2 = 15.8 after, 308 before the correction. m=0, d=5, L=24: 21.7 for 23 modes (532 before); m=0, d=4, L=48: 58.4 for 51 modes (263 before). An error of this correction for the lowest m=0 modes, found by the referee, was repaired at 10:30 UTC (alpha(5) changed by 0.0001). Blocks of 4^d sites as in the runs with L = 192 (d=4, L=48, M=12 against 48): chi^2 = 9.5 (m=0) and 6.4 (m=1) for 8 modes after, 214 and 137 before the correction |
| independence of the runs (`src/crosscorr.py`): correlation of low-mode powers at equal times between different runs | runs with overlapping seeds (difference 4, 8, 12): 0.13-0.44, merged into clusters; all others 0.00 within noise; replicas inside one run 0.000(1) |
| length of the time blocks (`src/blocktest.py`): errors of ln P_n for blocks of 40 to 1.25 L^z | |n|^2 >= 2: no change down to 2.5 L^z; |n| = 1: 5-10 % smaller at 5 L^z, 10-17 % smaller at 2.5 L^z. Blocks of 5 to 20 L^z are used. At d = 6, L = 32 (blocks of 5 L^z) Referee A of the full review finds errors that are too small by 12-18 % for |n| = 1, 7-10 % for |n|^2 = 2 and 5 % for |n|^2 = 3; with enlarged errors alpha(6) stays the same (0.1850(137) and 0.1838(317) against 0.1850(134) and 0.1838(315) with this referee's program) |
| ratio P(m=1)/P(m=0) as a function of k and direction only (universality of s_n), d=5, L=16-48, k <= 0.8, 130 points | chi^2/ndf = 135/127 with ln R + i2 k^2 + i4 k^4 + K4 (cw k^1.6 + c4 k^4) (section 9b) |
| complete estimator (block means, errors, correlation matrix, fit) on 400-500 synthetic data sets per case with the design of the real d=5 data (L=16-48) and known alpha (`src/synth2.py`) | correction amplitudes of half the prior width, with and without high-order shapes missing in the fit: bias <= 0.0003, scatter 0.0050 at a quoted 0.0052, 70-72 % within 1 sigma, 96-97 % within 2 sigma. Amplitudes as wide as the priors and correlated between the models: scatter 0.0061, 58 % / 92 %. Unmodelled k^1 term of size 0.07: scatter 0.0079, 50 % / 80 %. **Truth = one isotropic power k^1.07 with alpha = 0.2324:** the protocol returns 0.212 with a good chi^2, so the error (a) does not cover this case |
| the same with the design of the d=4 data (L=24-96, both models), true alpha 0.25, 100 data sets per case (`src/synth2.py 4 1,0 24,32,48,64,96 24 0.8 100 4 0.25`) | correction amplitudes of half the prior width: bias 0.0000(2), scatter 0.0023 at a quoted 0.0023, 66 % within 1 sigma, 97 % within 2 sigma; with high-order shapes missing in the fit 64 % and 96 %; amplitudes as wide as the priors: scatter 0.0032, 51 % and 83 %. If a slow term k^1 of amplitude 0.05 is present, the error (a) is too small: scatter 0.0042, 34 % and 67 % |
| slow amplitude from skewness and powers (section 10c) on synthetic data with b = 0 (by the fourth referee, `reviews/review_R4.md`) | old version of `src/rhojoint.py`: b too high by 0.054(7) and alpha by 0.0041(7) at d = 4; with w at the self-consistent point, as used now: b too high by 0.006(7). Skewness alone: 73 % / 96 % of the sets within 1 / 2 errors |
| complete fits of alpha by the fourth referee, own program | (a) and (b2): 0.2439(21), 0.2478(91) at d = 4 (L <= 96); 0.2007(39), 0.2060(190) at d = 5; 0.3051(9), 0.3094(38) at d = 3; 0.3865(7), 0.3863(29) at d = 2; all within 0.001 of the values here for the same sizes |
| complete fits of alpha by Referee A of the full review, own program | (a) and (b2): 0.2440(21), 0.2500(91) at d = 4 (L <= 96); 0.2015(40), 0.2070(192) at d = 5; 0.1850(134), 0.1838(315) at d = 6 (L <= 32). The differences to the values here come from the treatment of the correlation matrices and, at d = 6, from the grid for the width of d_n. All variations of sections 5 to 7 of the main text were repeated as well |
| raw data at d = 6, by Referee A of the full review (`reviews/review_full_A.md`) | block means and errors reproduced from the raw files; 5 or 10 L^z more discarded at the start: alpha(6) changes by at most 0.002; 64 chi^2 tests of parallel runs, smallest p = 0.021; first against second half of all runs: chi^2 = 19.9 for 8 sets (p = 0.011), with both signs, alpha(6) from the two halves 0.183(14) and 0.188(15) in form (a); lattice split against another one in the stationary state, L = 16: +0.02(15) % and -0.03(19) % for all 32 orbits |
| do parallel runs agree? All sets of runs of the main fits (`src/runscatter.py`, `tables/runscatter.txt`; done at the end, on 1 January) | variance of the run means for the modes with k <= 0.8 and n^2 <= 16, divided by the value expected from the blocks inside the runs (1 = errors right): 1.02 +- 0.03 at d = 4, 1.09 +- 0.06 at d = 5, 0.98 +- 0.09 at d = 6. Smallest p of one set: 0.003 (d = 4, m = 1, L = 32), 0.114 and 0.108; with 32 sets a smallest p near 0.03 is expected, and 0.003 or less has a chance of 9 %. Largest p: 0.998 (d = 4, m = 0, L = 48, ratio 0.70; a scatter that is too small). Without the set with p = 0.003 form (b2) gives alpha(4) = 0.2563 in place of 0.2568, with its errors multiplied by 1.3 0.2566 (`tables/d4_top32.txt`). So the errors taken from blocks are right within a few percent **on average over the modes**. For the lowest modes at d = 5 they are not (found by a referee, `reviews/review_delta4.md`): pooled over the sets, the ratio is 1.67 for n^2 = 1 (p = 0.017) and 1.58 for n^2 = 2 (p = 0.021), against 1.18 and 1.08 at d = 4 and 0.88 and 0.99 at d = 6. So at d = 5 the errors of these modes are probably too small by 20 to 30 %. Blocks that are too short explain only a part of this: blocks of 20 L^z inside the runs give 1.151 (n^2 = 1) and 1.028 (n^2 = 2) times the variance of blocks of 5 L^z, the length used at L = 64 (`src/blocklen.py`, `tables/blocklen.txt`). The rest, about 2 standard errors, is a fluctuation or not understood. With the errors of both groups multiplied by 1.3 in all sets form (b2) gives alpha(5) = 0.2083(196) in place of 0.2063(190) (main table: 0.2064 +- 0.0191; the same fit, 0.20635 +- 0.01905, rounded twice there), alpha(4) = 0.2568(65) and alpha(6) = 0.1756(287) (`tables/lowerr.txt`) |
| main form (b2) on synthetic data with a known slow term (`src/synth3.py`; design of the d = 5 data to L = 64 and of the d = 4 data to L = 96; 200 and 150 data sets per case) | tables below this table |
| comparison (`src/predict.py`), made after data with L = 64 had been seen: fits of L = 16-48 at d=5 describe the 167 low modes of both models at L = 64 | mean deviation +0.0004(8) in ln P, chi^2 = 186. All forms of section 7d predict the same values, so this test checks the data and not the form |
| time correlations (`src/rsos_dyn.c`) against a plain numpy program (`src/dyn_check.py`), d=5, L=8, m=0,1, 12 lags | agree within errors |
| polymer form of the growth rules (section 4e), event by event | 45 000 events in 24 cases, no deviation; third referee, own code, d = 1, 2, 3, 5: 228 842 events in 33 cases, no deviation |
| independent simulator (`src/vecsim.c`) against the bit-sliced code, d = 5 and 6, 15 minutes per case (`src/cmpvec_hot.py`) | mode powers with their correlations, Hotelling test with 64 independent replicas: d = 5, 19 powers, p = 0.85 and 0.10 (m = 0, L = 12 and 16), 0.51 and 0.08 (m = 1); d = 6, L = 12, 12 powers, p = 0.65 (m = 0) and 0.61 (m = 1). With w^2 and the third and fourth moments p = 0.14 to 0.93. The smallest of all 18 p-values, 0.01, belongs to the three moments alone at d = 6, m = 1. An earlier version of this test (`src/cmpvec_cov.py`) combined the correlations of one program with the errors of the other and is not reliable for nearly degenerate quantities; it had given p = 0.04 to 0.52 for the powers at d = 5. At d = 5 w^2 agrees within 0.1 to 0.7 % (at most 1.2 errors), the short-wave part of w^2 (all modes that are not listed) within 0.04 % (at most 2.0 errors). A first short run had given 37.5 for 22 correlated numbers (m = 0, L = 12) |
| models with evaporation (`src/rsos_ev.c`) against a plain program (`src/naive_ev.c`) and the independent simulator (`src/vecsim_ev.c`) | d=5, L=8, p- = 1/4, 1/8, 1/16, and d=4, L=8, p- = 1/8: w^2, third and fourth moments and lowest mode agree within errors |
| code for d=2 with block averages (`src/rsos_d2.c`, `src/rsos_ev_d2.c`) against the independent simulator, L=32, four models | chi^2 = 28.0, 15.8, 10.8, 6.2 for 17 correlated observables; all within 0.4 % |
| polymers at finite temperature (`src/tpoly.c`) against a numpy program (`src/tp_naive.py`), d=3, L=8 | T = 0: w^2 1.07369(37) / 1.07463(43); T = 0.1: 1.06892(36) / 1.06942(53); third moment, two mode powers and the block variance agree within 1.7 errors |
| update kernels, mode powers, block form factor, seeds (by the referee, `reviews/review_M2.md`) | an independent plain-integer code driven by the same random bits reproduces all measured columns to 4e-7 or better in 14 cases (L = 8, 12, 16, all lattice splits used) |

**Synthetic data with a slow term** ("within 1 / 2 errors": fraction of the data sets whose deviation from the true alpha is smaller than 1 or 2 quoted errors; expected 0.68 / 0.95):

| slow term in the synthetic data | (a): mean deviation | scatter | quoted error | within 1 / 2 errors | (b2): mean deviation | scatter | quoted error | within 1 / 2 errors | chi^2/ndf |
|---|---|---|---|---|---|---|---|---|---|
| no slow term | +0.0002 | 0.0042 | 0.0039 | 0.69 / 0.94 | +0.0011 | 0.0126 | 0.0189 | 0.85 / 0.99 | 1.07 |
| k^0.5, +0.1 in both models | -0.0112 | 0.0042 | 0.0038 | 0.03 / 0.19 | -0.0056 | 0.0126 | 0.0189 | 0.81 / 0.99 | 1.07 |
| k^0.5, random per model, width 0.3 | -0.0019 | 0.0255 | 0.0039 | 0.10 / 0.23 | -0.0002 | 0.0201 | 0.0189 | 0.62 / 0.95 | 1.06 |
| k^0.5, random, width 0.3, equal in both | -0.0023 | 0.0340 | 0.0039 | 0.12 / 0.22 | -0.0001 | 0.0229 | 0.0189 | 0.62 / 0.89 | 1.06 |
| k^0.3, +0.1 in both | -0.0093 | 0.0042 | 0.0038 | 0.09 / 0.41 | -0.0060 | 0.0126 | 0.0189 | 0.80 / 0.99 | 1.07 |
| k^0.3, -0.3 in both (as with evaporation) | +0.0284 | 0.0042 | 0.0041 | 0.00 / 0.00 | +0.0224 | 0.0126 | 0.0189 | 0.39 / 0.88 | 1.07 |
| k^0.5, +0.3 in both | -0.0342 | 0.0043 | 0.0037 | 0.00 / 0.00 | -0.0188 | 0.0126 | 0.0189 | 0.54 / 0.94 | 1.07 |

| slow term in the synthetic data | (a): mean deviation | scatter | quoted error | within 1 / 2 errors | (b2): mean deviation | scatter | quoted error | within 1 / 2 errors | chi^2/ndf |
|---|---|---|---|---|---|---|---|---|---|
| no slow term | +0.0000 | 0.0015 | 0.0015 | 0.67 / 0.96 | +0.0002 | 0.0050 | 0.0061 | 0.79 / 0.97 | 1.06 |
| k^0.5, +0.1 in both models | -0.0082 | 0.0015 | 0.0015 | 0.00 / 0.00 | -0.0008 | 0.0050 | 0.0061 | 0.79 / 0.98 | 1.06 |
| k^0.5, random per model, width 0.3 | +0.0012 | 0.0192 | 0.0015 | 0.07 / 0.12 | +0.0003 | 0.0051 | 0.0061 | 0.75 / 0.99 | 1.06 |
| k^0.5, random, width 0.3, equal in both | +0.0007 | 0.0240 | 0.0015 | 0.04 / 0.07 | -0.0001 | 0.0059 | 0.0061 | 0.69 / 0.95 | 1.06 |
| k^0.3, +0.1 in both | -0.0078 | 0.0015 | 0.0015 | 0.00 / 0.00 | -0.0037 | 0.0050 | 0.0061 | 0.67 / 0.95 | 1.06 |
| k^0.3, -0.3 in both (as with evaporation) | +0.0229 | 0.0015 | 0.0016 | 0.00 / 0.00 | +0.0117 | 0.0050 | 0.0061 | 0.13 / 0.53 | 1.06 |
| k^0.5, +0.3 in both | -0.0252 | 0.0016 | 0.0014 | 0.00 / 0.00 | -0.0026 | 0.0050 | 0.0061 | 0.69 / 0.97 | 1.06 |

| slow term in the synthetic data | (a): mean deviation | scatter | quoted error | within 1 / 2 errors | (b2): mean deviation | scatter | quoted error | within 1 / 2 errors | chi^2/ndf |
|---|---|---|---|---|---|---|---|---|---|
| no slow term | +0.0016 | 0.0084 | 0.0089 | 0.69 / 0.98 | +0.0018 | 0.0123 | 0.0282 | 0.98 / 1.00 | 0.98 |
| k^0.5, +0.1 in both models | -0.0116 | 0.0084 | 0.0089 | 0.38 / 0.79 | -0.0101 | 0.0123 | 0.0282 | 0.95 / 1.00 | 0.98 |
| k^0.5, random per model, width 0.3 | +0.0003 | 0.0280 | 0.0089 | 0.23 / 0.51 | -0.0019 | 0.0270 | 0.0282 | 0.76 / 0.96 | 0.98 |
| k^0.5, random, width 0.3, equal in both | -0.0035 | 0.0369 | 0.0089 | 0.24 / 0.40 | -0.0036 | 0.0337 | 0.0282 | 0.61 / 0.86 | 0.96 |
| k^0.3, +0.1 in both | -0.0087 | 0.0084 | 0.0089 | 0.51 / 0.86 | -0.0079 | 0.0123 | 0.0282 | 0.96 / 1.00 | 0.98 |
| k^0.3, -0.3 in both (as with evaporation) | +0.0325 | 0.0083 | 0.0092 | 0.00 / 0.06 | +0.0310 | 0.0124 | 0.0283 | 0.39 / 0.97 | 0.97 |
| k^0.5, +0.3 in both | -0.0380 | 0.0083 | 0.0087 | 0.00 / 0.00 | -0.0339 | 0.0123 | 0.0282 | 0.32 / 0.97 | 0.98 |

The error of form (b2) is right or slightly too large when the slow amplitudes are of the size that the prior allows. It is too small for a slow term k^0.3 of amplitude -0.3 in both models, as the fits of the models with evaporation suggest. The error of form (a) is right only without a slow term.

**Power of the decision rule** (`src/rulepower.py`, `tables/headline_pw.json`). If the published alpha is right, these data require b = 0.097 (d = 4) and 0.277 (d = 5). Form (b2) then returns 0.2527 and 0.2133 on average, with a scatter of 0.0050 and 0.0099, and the rule says "consistent" with probability 0.978 and 0.994. With bias and scatter from the synthetic data above, the probability is 0.97 to 0.98 and 0.97 to 0.98. With those of section 6i, where b = 0.1 and the k^(2 - 2 alpha) amplitudes have the width 0.05 or 0.1, it is 0.96 or 0.92 at d = 4. Averaged over the prior of the slow amplitude it is 0.923 and 0.625. At d = 6 (b = 0.16) the probability is 1.00, averaged over the prior 0.82.

**The exponent of the fast terms.** In the main procedure w = 2 - 2 alpha is fixed at the self-consistent value, and the data have no influence on it. Two alternatives (`src/wfree.py`; flat priors for w or alpha, summed over the width of the random mode term):

| d | form | alpha, w = 2 - 2 alpha self-consistent (main procedure) | that w | w as a free parameter | alpha with w free | alpha with w tied to alpha in the likelihood |
|---|---|---|---|---|---|---|
| 2 | (a) | 0.3865(7) | 1.23 | 1.031(68) | 0.3866(9) | 0.3866(7) |
| 2 | (b2) | 0.3863(29) | 1.23 | 0.972(63) | 0.3872(30) | 0.3873(29) |
| 2 | (a) with two higher cubic terms | 0.3862(7) | 1.23 | 1.028(62) | 0.3860(9) | 0.3862(7) |
| 2 | (b2) with two higher cubic terms | 0.3860(29) | 1.23 | 0.979(59) | 0.3865(30) | 0.3870(29) |
| 3 | (a) | 0.3052(9) | 1.39 | 1.298(59) | 0.3054(10) | 0.3053(10) |
| 3 | (b2) | 0.3096(39) | 1.38 | 1.291(62) | 0.3095(41) | 0.3114(37) |
| 3 | (a) with two higher cubic terms | 0.3035(9) | 1.39 | 1.151(31) | 0.3034(10) | 0.3037(9) |
| 3 | (b2) with two higher cubic terms | 0.3085(38) | 1.38 | 1.150(31) | 0.3083(42) | 0.3150(38) |
| 4 | (a) | 0.2458(16) | 1.51 | 1.375(49) | 0.2462(19) | 0.2462(16) |
| 4 | (b2) | 0.2568(64) | 1.49 | 1.378(49) | 0.2556(67) | 0.2606(61) |
| 4 | (a) with two higher cubic terms | 0.2456(15) | 1.51 | 1.363(48) | 0.2462(18) | 0.2460(15) |
| 4 | (b2) with two higher cubic terms | 0.2569(60) | 1.49 | 1.366(48) | 0.2560(63) | 0.2604(58) |
| 5 | (a) | 0.2006(40) | 1.60 | 1.365(195) | 0.2007(52) | 0.2008(40) |
| 5 | (b2) | 0.2063(190) | 1.59 | 1.348(200) | 0.2053(191) | 0.2098(187) |
| 5 | (a) with two higher cubic terms | 0.2007(40) | 1.60 | 1.696(189) | 0.2007(38) | 0.2006(40) |
| 5 | (b2) with two higher cubic terms | 0.2018(191) | 1.60 | 1.680(194) | 0.2028(190) | 0.2005(185) |
| 6 | (a) | 0.1753(91) | 1.65 | 1.688(262) | 0.1751(94) | 0.1750(92) |
| 6 | (b2) | 0.1767(284) | 1.65 | 1.665(270) | 0.1762(285) | 0.1749(279) |
| 6 | (a) with two higher cubic terms | 0.1764(88) | 1.65 | 1.873(250) | 0.1765(87) | 0.1762(90) |
| 6 | (b2) with two higher cubic terms | 0.1866(280) | 1.63 | 1.860(260) | 0.1858(282) | 0.1801(278) |

With w as a free parameter alpha moves by at most 0.4 of its error. The free w itself is not reliable. At d = 2, where 2 - 2 alpha = 1.23 is known, it comes out as 0.97 to 1.03, 3 to 4 errors too low. At d = 3 it is 1.5 errors too low, and with the two higher cubic terms, where it is 1.15(3), 7 to 8 errors. At d = 4 it is 2.7 errors too low (3.0 with the higher cubic terms), at d = 5 1.2 errors too low (0.5 too high), at d = 6 it agrees within its large error (1.69 +- 0.26, expected 1.65). It is measured mainly by the large cubic term, which contains higher corrections as well. If w is tied to alpha inside the likelihood, this information enters alpha and shifts form (b2) by +0.0038 at d = 4 (+0.0035 with the higher cubic terms) and by +0.0035 at d = 5 (-0.0013). Form (a) moves by at most 0.0004.

The self-consistent choice is kept, because the tied fit uses a measurement of the exponent that is wrong at d = 2. But the tied fit itself gives the right alpha at d = 2 and a value within the published range at d = 3 (last column), so the validation does not refute it. In the tied version the conclusions are the same: the upper limits at 95 % are 0.271 at d = 4, where alpha - 1/4 is +1.7 errors, and 0.241 at d = 5. (The grid of w runs from 0.5 to 2.5. An earlier version started at 0.9 and cut the distribution at d = 2; this changed w by at most 0.01 and no value of alpha.)

**Dependence on the largest size.** Form (a) and form (b2) with the smallest size, window and priors of the main fits and with one size after the other added (`src/lmaxdep.py`). The standard error of a change is sqrt(e_old^2 - e_new^2), because the larger set contains the smaller one:

| d | largest size (m = 1 / m = 0) | form (a): alpha | (alpha - 1/d)/error | change, in its standard error | form (b2): alpha | (alpha - 1/d)/error | change, in its standard error |
|---|---|---|---|---|---|---|---|
| 4 | 64 / 64 | 0.2447 +- 0.0031 | -1.7 | - | 0.2557 +- 0.0138 | +0.4 | - |
| 4 | 96 / 96 | 0.2441 +- 0.0021 | -2.8 | -0.0006, -0.2 | 0.2487 +- 0.0092 | -0.1 | -0.0070, -0.7 |
| 4 | 128 / 128 | 0.2459 +- 0.0017 | -2.4 | +0.0018, +1.4 | 0.2588 +- 0.0068 | +1.3 | +0.0101, +1.6 |
| 4 | 128 / 192 | 0.2458 +- 0.0016 | -2.7 | -0.0001, -0.2 | 0.2568 +- 0.0064 | +1.1 | -0.0020, -0.8 |
| 5 | 32 / 32 | 0.2015 +- 0.0085 | +0.2 | - | 0.1933 +- 0.0266 | -0.3 | - |
| 5 | 48 / 48 | 0.1997 +- 0.0054 | -0.1 | -0.0018, -0.3 | 0.1938 +- 0.0217 | -0.3 | +0.0005, +0.0 |
| 5 | 64 / 64 | 0.2006 +- 0.0040 | +0.2 | +0.0009, +0.3 | 0.2063 +- 0.0190 | +0.3 | +0.0126, +1.2 |
| 6 | 24 / 24 | 0.1590 +- 0.0204 | -0.4 | - | 0.1577 +- 0.0355 | -0.3 | - |
| 6 | 32 / 32 | 0.1871 +- 0.0127 | +1.6 | +0.0282, +1.8 | 0.1859 +- 0.0311 | +0.6 | +0.0282, +1.6 |
| 6 | 32 / 48 | 0.1753 +- 0.0091 | +0.9 | -0.0119, -1.4 | 0.1767 +- 0.0284 | +0.4 | -0.0092, -0.7 |

At d = 4 and 5 the values show no trend with the largest size: the last step changes form (a) by -0.2 (d = 4) and +0.3 (d = 5) of its standard error, and form (b2) by -0.8 and +1.2. At d = 6 the step to L = 32 raised form (a) by 1.8 and form (b2) by 1.6; the step to L = 48 changed them by -1.4 and -0.7. Form (b2) stays below 2 errors above 1/d in every row; its value at d = 4 moves between 0.249 and 0.259, within its error. The step to L = 128 at d = 4 raised form (a) by 1.4 and form (b2) by 1.6 of these errors, about as much as the step to L = 32 at d = 6; the step to L = 192 did not continue this. The change of form (b2) from L <= 96 to L <= 192 is known only to about +-0.007, more than the 0.0037 between 1/4 and the published value. So the table shows no trend, but it does not exclude one of the size in question.

**All variations near the limit of the rule or beyond it.** The table lists every fit with a k^2 term in the tables of this work whose alpha lies 1.7 or more errors above 1/d. It is made by a program from all tables (`src/above.py`), because two versions of the text had named too few of them. Left out are fits with one correction power other than k^2 alone (section 6h), other observables, the transfer estimates of section 9h, which failed their test, the fits to the models with weak evaporation, which these forms do not describe (up to 4.1 errors above 1/4 in form (b2), 10 in form (a); main text, section 4), and synthetic data. "All modes" are the 448 modes of section 6c; the rows with two changes at once (`src/combo4.py`) were calculated after the last check and only for this pair. Two rows of the same fit in different tables are listed once.

| d | errors above 1/d | alpha | variation | section |
|---|---|---|---|---|
| 4 | +3.1 | 0.2692(61) | (b2); all modes, n0 = 150, and prior of k^(2 - 2 alpha) centred at -0.2 in both models | only here |
| 4 | +3.1 | 0.2694(63) | (b2); all modes, n0 = 1000, and prior of k^(2 - 2 alpha) centred at -0.2 in both models | only here |
| 4 | +2.8 | 0.2797(105) | slow term k^0.2, amplitude from skewness and powers (full likelihood); fast exponent 1.51 +- 0.15, blocks >= 2 | appendix 9 |
| 4 | +2.6 | 0.2542(16) | form (a), slow term 0.1 k^0.5 fixed in both models | main text 4 |
| 4 | +2.5 | 0.2540(16) | form (a), slow term 0.1 k^0.35 fixed in both models | main text 4 |
| 4 | +2.4 | 0.2648(61) | (b2); all modes, n0 = 150, and prior of k^(2 - 2 alpha) centred at -0.1 in both models | only here |
| 4 | +2.4 | 0.2649(63) | (b2); all modes, n0 = 1000, and prior of k^(2 - 2 alpha) centred at -0.1 in both models | only here |
| 4 | +2.4 | 0.2653(65) | (b2), prior of k^(2 - 2 alpha) centred at -0.2 in both models | main text 5 |
| 4 | +2.2 | 0.2624(57) | form (b2), two higher cubic terms; all modes, k <= 0.8, n0 = 150 | appendix 6c |
| 4 | +2.1 | 0.2633(63) | slow term k^0.35, amplitude from skewness and powers (full likelihood); fast exponent 1.51 +- 0.15, blocks >= 2 | appendix 9 |
| 4 | +2.0 | 0.2664(81) | (b2) with k^0.35, w tied to alpha in the likelihood | only here |
| 4 | +1.9 | 0.2613(59) | common b, no prior, two higher cubic terms; all modes, k <= 0.8, n0 = 150 | appendix 6c |
| 4 | +1.9 | 0.2531(16) | form (a), slow term 0.1 k^0.7 fixed in both models | main text 4 |
| 4 | +1.9 | 0.2621(64) | (b2), prior of k^(2 - 2 alpha) centred at -0.2 for m = 0 only | main text 5 |
| 4 | +1.8 | 0.2603(56) | slow term k^0.5, amplitude from skewness and powers (full likelihood); fast exponent 1.51 +- 0.15, blocks >= 2, p- = 1/64 only | appendix 9 |
| 4 | +1.8 | 0.2623(67) | (b2), d4m0_L192_b0 alone, blocks of 1.5 L^z | appendix 12 |
| 4 | +1.8 | 0.2766(145) | alpha with one free slow amplitude b, w = 1.7 fixed, prior of k^w none | appendix 6i |
| 4 | +1.8 | 0.2715(118) | slow term k^0.2, amplitude from skewness and powers (simple calculation); fast exponent 1.51 +- 0.15, blocks >= 2 | appendix 9 |
| 4 | +1.8 | 0.2590(50) | slow term k^0.5, amplitude from skewness and powers (full likelihood); fast exponent 1.51 +- 0.15, blocks >= 2, evaporation amplitude -0.68 | appendix 9 |
| 4 | +1.8 | 0.2604(58) | form (b2), two higher cubic terms, w tied to alpha in the likelihood | main text 5 |
| 4 | +1.8 | 0.2585(48) | slow term k^0.5, amplitude from skewness and powers (full likelihood); fast exponent 1.51, blocks >= 4 | appendix 9 |
| 4 | +1.7 | 0.2606(61) | form (b2), w tied to alpha in the likelihood | main text 5 |
| 4 | +1.7 | 0.2767(155) | alpha with one free slow amplitude b, w = 1.6 fixed, prior of k^w none | appendix 6i |
| 4 | +1.7 | 0.2604(61) | form (b2); all modes, k <= 0.8, n0 = 150 | appendix 6c |
| 4 | +1.7 | 0.2610(64) | (b2), prior of k^(2 - 2 alpha) centred at -0.1 in both models | main text 5 |
| 4 | +1.7 | 0.2606(62) | form (b2); all modes, k <= 0.8, n0 = 1000 | appendix 6c |
| 4 | +1.7 | 0.2571(42) | slow term k^0.5, amplitude from skewness and powers (full likelihood); fast exponent 1.51, blocks >= 2 | appendix 9 |
| 5 | +2.9 | 0.2120(41) | form (a), slow term 0.1 k^0.5 fixed in both models | main text 4 |
| 5 | +2.9 | 0.2119(41) | form (a), slow term 0.1 k^0.7 fixed in both models | main text 4 |
| 5 | +2.6 | 0.2108(41) | form (a), slow term 0.1 k^0.35 fixed in both models | main text 4 |
| 5 | +2.0 | 0.2049(25) | k^2 only, only sizes up to 48 (fit behind a forecast) | appendix 7 |
| 6 | +3.0 | 0.1748(27) | k^2 and one cubic term, k <= 1 | main text 7 |
| 6 | +2.4 | 0.1893(92) | form (a), slow term 0.1 k^0.7 fixed in both models | main text 4 |
| 6 | +2.4 | 0.1885(92) | form (a), slow term 0.1 k^0.5 fixed in both models | main text 4 |
| 6 | +2.2 | 0.1866(92) | form (a), slow term 0.1 k^0.35 fixed in both models | main text 4 |
| 6 | +2.1 | 0.1876(98) | k^2 only, only sizes up to 32 (fit behind a forecast) | appendix 8 |
| 6 | +1.8 | 0.1767(55) | k^2 and one cubic term, k <= 0.8 | main text 7 |
| 6 | +1.7 | 0.1789(74) | form (a), k <= 1 | main text 7 |

With the modes of the main fits, 6 variations at d = 4 with one change lie 2 or more errors above 1/4, and the largest distance is 2.8 errors; with all modes it is 2.2, and with all modes and a shifted prior together 3.1. At d = 5 only form (a) with a fixed slow term b = 0.1 goes beyond 2 errors (2.6 to 2.9; k^2 alone with L <= 48 reaches 2.0). At d = 6 form (a) with such a term lies 2.2 to 2.4 errors above 1/6, k^2 alone with L <= 32 2.1, and k^2 with only one cubic term 3.0 for k <= 1.0, where the second cubic term is needed (main text, section 7). The opposite side is not listed: form (a) lies 2.6 errors below 1/4 at d = 4.

**Treatment of the sets with the fewest blocks.** The runs at the largest sizes give only few independent blocks. The tables show alpha when such a set is read again from the raw time series with other block lengths, with more of the start left out, with one run alone, or with larger errors, while all other sets stay the same (`src/topcheck.py`; it needs the raw time series). d = 4, m = 0, L = 192:

| d = 4, m = 0, L = 192: treatment | blocks | points in the fit | (a) | chi^2/ndf | (b2) | chi^2/ndf |
|---|---|---|---|---|---|---|
| as used (data/red) | 32 | 1385 | 0.2458(0.0016) | 1397/1211 | 0.2568(0.0064) | 1385/1211 |
| without this set | - | 1218 | 0.2459(0.0017) | 1205/1044 | 0.2588(0.0068) | 1191/1044 |
| blocks of 2.0 L^z | 75 | 1385 | 0.2458(0.0016) | 1385/1211 | 0.2573(0.0064) | 1373/1211 |
| blocks of 4.0 L^z | 39 | 1385 | 0.2457(0.0016) | 1392/1211 | 0.2570(0.0065) | 1380/1211 |
| first 10 % of every run left out as well | 46 | 1385 | 0.2458(0.0016) | 1396/1211 | 0.2568(0.0064) | 1385/1211 |
| first 20 % of every run left out as well | 43 | 1385 | 0.2460(0.0016) | 1386/1211 | 0.2585(0.0065) | 1373/1211 |
| d4m0_L192_b0 alone, blocks of 1.5 L^z | 28 | 1379 | 0.2467(0.0016) | 1410/1205 | 0.2623(0.0067) | 1393/1205 |
| d4m0_L192_b1 alone, blocks of 1.6 L^z | 27 | 1383 | 0.2459(0.0016) | 1422/1209 | 0.2585(0.0067) | 1409/1209 |
| d4m0_L192_b2 alone, blocks of 1.6 L^z | 28 | 1382 | 0.2456(0.0016) | 1366/1208 | 0.2565(0.0067) | 1355/1208 |
| d4m0_L192_b3 alone, blocks of 1.5 L^z | 28 | 1383 | 0.2457(0.0016) | 1435/1209 | 0.2577(0.0067) | 1423/1209 |
| errors of this set times 1.3 | 32 | 1384 | 0.2459(0.0016) | 1319/1210 | 0.2575(0.0066) | 1306/1210 |
| errors of this set times 1.6 | 32 | 1383 | 0.2459(0.0016) | 1279/1209 | 0.2579(0.0067) | 1267/1209 |

d = 5, m = 1, L = 64:

| d = 5, m = 1, L = 64: treatment | blocks | points in the fit | (a) | chi^2/ndf | (b2) | chi^2/ndf |
|---|---|---|---|---|---|---|
| as used (data/red) | 32 | 427 | 0.2006(0.0040) | 366/337 | 0.2063(0.0190) | 365/337 |
| without this set | - | 344 | 0.2021(0.0043) | 265/254 | 0.2107(0.0197) | 263/254 |
| blocks of 2.0 L^z | 72 | 427 | 0.2003(0.0040) | 363/337 | 0.2058(0.0190) | 362/337 |
| blocks of 4.0 L^z | 40 | 427 | 0.2004(0.0040) | 368/337 | 0.2060(0.0190) | 367/337 |
| first 10 % of every run left out as well | 41 | 427 | 0.2005(0.0040) | 360/337 | 0.2063(0.0191) | 359/337 |
| first 20 % of every run left out as well | 40 | 427 | 0.2007(0.0040) | 362/337 | 0.2071(0.0191) | 361/337 |
| errors of this set times 1.3 | 32 | 427 | 0.2010(0.0041) | 329/337 | 0.2076(0.0193) | 327/337 |
| errors of this set times 1.6 | 32 | 427 | 0.2012(0.0042) | 309/337 | 0.2083(0.0194) | 307/337 |

d = 6, m = 0, L = 48 (two runs):

| d = 6, m = 0, L = 48: treatment | blocks | points in the fit | (a) | chi^2/ndf | (b2) | chi^2/ndf |
|---|---|---|---|---|---|---|
| as used (data/red) | 26 | 135 | 0.1753(0.0091) | 90/97 | 0.1767(0.0284) | 90/97 |
| without this set | - | 68 | 0.1871(0.0127) | 36/48 | 0.1859(0.0311) | 36/48 |
| blocks of 2.0 L^z | 45 | 135 | 0.1765(0.0094) | 92/97 | 0.1776(0.0285) | 92/97 |
| blocks of 4.0 L^z | 23 | 135 | 0.1747(0.0092) | 90/97 | 0.1765(0.0285) | 90/97 |
| blocks of 5.0 L^z | 18 | 135 | 0.1748(0.0093) | 90/97 | 0.1767(0.0286) | 90/97 |
| first 10 % of every run left out as well | 28 | 135 | 0.1765(0.0093) | 85/97 | 0.1806(0.0285) | 85/97 |
| first 20 % of every run left out as well | 25 | 134 | 0.1771(0.0097) | 73/96 | 0.1783(0.0289) | 73/96 |
| d6m0_L48_b0 alone, blocks of 1.5 L^z | 30 | 133 | 0.1748(0.0103) | 96/95 | 0.1773(0.0296) | 96/95 |
| d6m0_L48_b1 alone, blocks of 1.5 L^z | 29 | 134 | 0.1805(0.0104) | 81/96 | 0.1766(0.0296) | 81/96 |
| errors of this set times 1.3 | 26 | 133 | 0.1771(0.0100) | 73/95 | 0.1783(0.0292) | 73/95 |
| errors of this set times 1.6 | 26 | 133 | 0.1784(0.0104) | 68/95 | 0.1792(0.0296) | 68/95 |

At d = 4 form (b2) moves by at most 0.0055 (one run alone) and form (a) by at most 0.0009, at d = 5 by 0.0020 and 0.0006. At d = 6 the changes are at most 0.0039 and 0.0052. All these changes are smaller than the errors. Without the set form (b2) gives 0.2588 (d = 4), 0.2107 (d = 5) and 0.1859 (d = 6), and form (a) 0.2459, 0.2021 and 0.1871. At d = 6 this change of form (a), 0.012, is larger than its error with all data, 0.009.

**Length of the discarded start-up phase.** If 5 L^z sweeps were too short, the first part of the recorded series would be low. Every production run was cut into six equal parts. The tables give the deviation of the first, the second and the last part from the mean, averaged over all modes with |n|^2 <= 12 (d = 6: 9); the errors come from the scatter between the runs (`src/burntab.sh`; it needs the raw time series). d = 4:

| set | runs x replicas | part / L^z | first part, % | second part, % | last part, % | first part of w2, % |
|---|---|---|---|---|---|---|
| 4:0:48 | 8 x 4 | 139.4 | -0.06(0.09) | -0.04(0.10) | +0.18(0.16) | -0.18(0.23) |
| 4:1:48 | 8 x 4 | 70.1 | -0.05(0.11) | +0.01(0.16) | -0.10(0.20) | -0.39(0.35) |
| 4:0:64 | 16 x 1 | 106.5 | +0.19(0.19) | -0.11(0.16) | -0.04(0.18) | +0.97(0.62) |
| 4:1:64 | 16 x 1 | 90.5 | +0.24(0.19) | -0.21(0.21) | +0.13(0.17) | +0.15(0.42) |
| 4:0:96 | 16 x 1 | 33.3 | -0.40(0.30) | +0.59(0.35) | -0.06(0.23) | -0.36(0.82) |
| 4:1:96 | 16 x 1 | 20.1 | -0.13(0.26) | -0.18(0.33) | +0.50(0.31) | +0.88(1.32) |
| 4:0:128 | 16 x 1 | 16.7 | +0.06(0.46) | -0.52(0.39) | -0.17(0.28) | +0.03(1.72) |
| 4:1:128 | 16 x 1 | 8.5 | -0.39(0.39) | -0.17(0.52) | +0.03(0.37) | -1.07(1.64) |
| 4:0:192 | 4 x 1 | 7.0 | -0.58(1.58) | -0.00(1.21) | +0.80(0.87) | +0.96(3.98) |

d = 5:

| set | runs x replicas | part / L^z | first part, % | second part, % | last part, % | first part of w2, % |
|---|---|---|---|---|---|---|
| 5:0:24 | 8 x 1 | 538.6 | -0.02(0.07) | +0.06(0.05) | -0.03(0.09) | +0.00(0.27) |
| 5:1:24 | 8 x 1 | 429.6 | -0.07(0.07) | -0.10(0.08) | +0.18(0.06) | -0.85(0.45) |
| 5:0:32 | 16 x 1 | 118.9 | -0.03(0.11) | -0.05(0.10) | -0.14(0.12) | +0.32(0.41) |
| 5:1:32 | 16 x 1 | 96.1 | -0.31(0.17) | -0.09(0.14) | +0.05(0.11) | -0.92(0.56) |
| 5:0:48 | 16 x 1 | 22.2 | -0.68(0.27) | +0.35(0.21) | -0.06(0.22) | -0.66(0.79) |
| 5:1:48 | 8 x 1 | 21.3 | -0.06(0.30) | +0.15(0.29) | -0.15(0.17) | +0.63(1.45) |
| 5:0:64 | 16 x 1 | 4.8 | -0.15(0.33) | -0.26(0.46) | -0.60(0.43) | -2.04(1.36) |
| 5:1:64 | 16 x 1 | 1.5 | -0.23(0.88) | +0.46(0.78) | +0.49(0.59) | -1.43(1.91) |

d = 6:

| set | runs x replicas | part / L^z | first part, % | second part, % | last part, % | first part of w2, % |
|---|---|---|---|---|---|---|
| 6:0:16 | 6 x 1 | 331.6 | +0.03(0.14) | -0.08(0.21) | -0.03(0.08) | +0.31(0.45) |
| 6:1:16 | 6 x 1 | 235.2 | +0.40(0.20) | -0.31(0.19) | +0.01(0.08) | +0.78(0.76) |
| 6:0:24 | 16 x 1 | 33.2 | -0.28(0.20) | -0.07(0.22) | +0.21(0.19) | -0.71(0.35) |
| 6:1:24 | 16 x 1 | 18.0 | +0.04(0.28) | -0.30(0.23) | +0.56(0.21) | +0.31(1.03) |
| 6:0:32 | 4 x 1 | 31.1 | +0.77(0.29) | -0.45(0.27) | -0.32(0.23) | +0.86(1.76) |
| 6:1:32 | 4 x 1 | 25.2 | -0.26(0.43) | -0.01(0.49) | +0.58(0.26) | +0.24(1.77) |
| 6:0:48 | 2 x 1 | 7.9 | -0.77(1.38) | +0.03(0.16) | -0.11(0.89) | -2.82(0.64) |

In units of its error the mean deviation of the first part is -0.21 +- 0.33 at d = 4, -0.85 +- 0.35 at d = 5, +0.35 +- 0.38 at d = 6 and -0.26 +- 0.20 for all 24 sets. The low value at d = 5 comes as much from the sets with the longest parts (hundreds of L^z), where a slow start-up cannot matter, as from the short ones. If the whole average at d = 4 or 5 were caused by a slow start-up, the powers used in the fits would be low by at most 0.12 % (d = 5, L = 64, m = 1), about a third of their statistical error, and by less than 0.06 % for the other sets.

## 13. What is proved, supported, assumed; limitations

**Proved.** Only elementary statements: the exact max-plus recursion of the growth models (section 4e) and the change-of-units argument for omega = 2 - 2 alpha (section 4a, a scaling argument). The bound alpha(d) <= 1/d is not proved here, and no counterexample is claimed.

**Supported by simulations.** The values of alpha in the statement, for two models at L up to the sizes listed there, with the form (b2) of the corrections (k^2, k^(2 - 2 alpha) and k^0.5). A slow correction is favoured in models with weak evaporation by 3 to 4 standard errors at d = 3 and by 0 to 3 at d = 4, and as strongly at d = 2, where the first of the two reference values needs no slow term, but a different effective exponent of these models fits as well, and at d = 3 and 4 they are not far from a transition to a smooth phase (section 10c). In the models without evaporation a slow term is not established: in the main analysis the strongest sign is at d = 4, 2.1 standard errors from the skewness and the powers together (sections 6i and 10c); at d = 5 there is no measurement of useful precision.

**Assumed.**

1. All lattice models used belong to one universality class with one exponent alpha(d), and the sizes used are in its scaling regime.
2. The isotropic corrections are described by k^2, k^(2 - 2 alpha) with an amplitude not much larger than 0.1, and one slow term k^0.5 with an amplitude not much larger than 0.3. The exponent and the size of the slow term follow the fits of the models with evaporation with the priors of form (a), and the only theoretical estimate of the correction exponent I found (section 4g: 0.54 at d = 4). The variations with k^0.35, k^0.7 and k and with other widths show how much this matters.
3. A correction with a still smaller exponent, or a crossover at sizes much larger than those simulated, cannot be excluded by any finite-size study.

**The main limitations.**

- **The form fixed before the runs at the large sizes failed at d = 3.** Form (a) gives 0.3052 +- 0.0009 and form (b) 0.3062 +- 0.0015; the published value is 0.3135(15). The main form (b2), 0.3096 +- 0.0039, was chosen after this failure and after the data at d = 4 (L <= 96) and d = 5 had been seen. It is not a blind analysis. Only its application to d = 6 and to the sizes L = 128 and 192 at d = 4 was fixed before those data existed.
- **No form describes the models with evaporation at d = 2.** There alpha is known, and every fit form misses it by 0.01 or more. The models without evaporation are fitted correctly. So the results rest on the assumption that the slow term of the models without evaporation is not larger than the prior of (b2) allows.
- **All conclusions rest on fits with a k^2 term.** At d = 5 the data alone do not exclude a single correction power, which would give a value above 1/5 (section 6 of the main text).
- **The error of (b2) is dominated by the slow term.** At d = 6 it is the assumed prior. More statistics at the same sizes hardly reduce it; larger sizes or a measurement of the slow amplitude do.

**Other limitations.**

- The errors depend on Gaussian priors for some correction amplitudes. The variations show how much.
- The confidence levels are those of Gaussian errors. The systematic part comes from a choice of forms, not from repeated sampling.
- d = 4, 5 and 6 are treated with the same form of the fit. Its fast terms were chosen on d = 5 data with L <= 32.
- The published directed-polymer analysis (doi:10.1088/1742-5468/ab4e8c) could be read only in its abstract. Its values and sizes are quoted from arXiv:2611.26166.
- The polymer model of section 11 was written for this work. It may differ from the one in the paper.
- The droplet theory of the zero-temperature fixed point (section 4e) is quoted from arXiv:cond-mat/0606132.

## 14. Reproduction

All programs are in `code/`, the reduced data (block means of the mode powers, one file per dimension, model and size) in `data/red/` next to this file, the unedited outputs quoted in the text in `tables/`; `tables/INDEX.md` gives for every table the command and the place where it is used. Raw run files (about 90 GB at the end of the run) were kept in the run's folder `data/`; they are not included. Python 3.12 with numpy and scipy is enough for the analysis.

```
python3 src/tables.py                  # recomputes the tables in tables/ (one command per table: solution/tables/spec.txt)
python3 src/headline.py 5 1,0 16 0.8   # numbers of the statement and of section 7e (d = 4: '4 1,0 24', d = 6: '6 1,0 12')
python3 src/derived.py                 # ratios and distances that the text derives from several tables (tables/headline_der.json)
python3 src/build_solution.py          # fills tables and numbers into the text (solution/template.md -> solution/solution.md)
```

The following numbers are quoted in the text and are not in `tables/`; their commands are

```
python3 src/tilt_omega.py 5 1 A+B 16                                   # section 4a (model 0: '5 0 A+B 16')
python3 src/evtrans.py 4 8,16,32                                        # section 10c, distance from the transition to the smooth phase (d = 3: '3 16,32,64')
python3 src/mk_eig.py 1.7,2.95,5,10,25 4096; python3 src/mk_temp.py 1,2,3,4; python3 src/pool_hier.py 10 10000000 u 7 1   # section 4f
python3 src/maxplus_check.py                                           # section 4e
python3 src/iwcentre.py 4 24 .8                                        # prior centred at -0.2 (sections 4a and 6c, tables/headline_iwc.json; d = 5: '5 16 .8', d = 6: '6 12 .8')
python3 src/morecubic.py 192; python3 src/residmodes.py 192            # section 6c, why all modes give a larger alpha(4)
python3 src/fcjoint.py 5 .5 16 .8 .02 '' '0:96=64:1,1:96=64:1'          # forecast for L = 96 at d = 5 (main text, section 9)
python3 src/jointfit.py 5 0,1 16 0.8 --Lp=16,24,32,48,64 --Lmint=8     # powers and times together, section 9d
python3 src/synth2.py 5 1,0 16,24,32,48 16 0.8 400 4                   # synthetic data, section 12
python3 src/check_plain2.py 5 0 12 20000 4; python3 src/blocktest.py 5 0 24; bash src/splitcheck.sh; python3 src/predict.py 5 1,0 16 0.8 64   # section 12
```

Simulations: `src/build3.sh` compiles `src/rsos.c` (needs AVX-512; compiler used: `python3 -m ziglang cc -O3 -march=cascadelake`). The run commands with seeds are in `data/jobs.txt`, start and end times in `data/jobs.log`. `src/reduce.py D` turns raw runs into block means.

Main programs: `rsos.c` (growth models m = 0-3, d = 3-6), `rsos_ev.c` (with evaporation), `rsos_dyn.c` (time correlations), `vecsim.c` (independent simulator, all d), `dp.c` (zero-temperature polymer), `naive_p.c` (plain reference code); `gls.py` (fit), `protocol.py`, `forms.py`, `slowp.py`, `hier.py`, `headline.py` (sections 5-8), `resptab.py`, `isoamp.py`, `dynfit.py` (section 9), `pubfit4.py` (section 11), `synth2.py` (section 12), `mk_eig.py`, `mk_temp.py` (section 4f), `maxplus_check.py` (section 4e); for the slow term `resp3.py`, `slowq.py`, `rhojoint.py` with `stepR.py` (all rows), `n2ratio.py`, `shelltab.py`, `slowev.py`, `evtab.py` (section 10c), `bslopetab.py`, `s1s2.py`, `s1s2_amp.py` and `s1s2_check.py` (section 4 of solution.md), `slowscan.sh`, `q_tilt3.py`, `tilt_fit2.py`, `emodel.py` (section 10b), `synth3.py` (section 12); for the single powers `onepw.py`, `onepwtab.py`, `n2qh.py` (sections 6d and 6h); for the exponent of the fast terms `wfree.py`, `wtab.py`, `tiedw.py` (section 12); forecasts of errors `fcjoint.py`, `skewfc2.py` ("What a decision would need", section 9 of solution.md).

**Test of this folder.** On 1 January (03:51 to 04:46 UTC) the analysis was repeated from a copy of this folder with replaced paths (`code/pkgtest.sh`), without the raw run files. Of 123 tables that take less than a minute each, 106 came out identical; the other 17 need the raw time series, or belong to steps that were given up and were made with the data of 31 December (`tables/INDEX.md` names both groups), or have no stored counterpart, or differ only in progress lines (`s1s2`). The long tables on synthetic data (`synth3.py`, `covtest.py`) and the intermediate files behind sections 6d and 12 (`onepw.py`, `wfree.py`) were recomputed as well. The test found three faults, which are corrected: the folder lacked one set of data and some intermediate files, one program had a fixed path, and the stored tables of `covtest.py`, `slowev.py` and `shelltab.py` came from an earlier stage of the data or of the program (new numbers, same conclusions). After that a complete rebuild from the copy gave the same solution.md, appendix.md, README.md, tables and figures, apart from the time stamps. The rebuild was repeated with the final version, after the additions to sections 11a and 11c, with the same outcome (05:51 UTC).
