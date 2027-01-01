# Does the strong-coupling KPZ roughness exponent obey alpha(d) <= 1/d for d = 4, 5, 6?

Physics Commons problem PC-008758. Version of 2027-01-01 06:23 UTC. Details, tables and all tests: `appendix.md` (its section numbers are quoted as "appendix, section ..."). Programs: `code/`, data: `data/`.

## Statement

**Claim: partial result for d = 4 and d = 5; none yet for d = 6.** The data do not decide whether alpha(d) <= 1/d holds. The result is which correction decides the question and how large it would have to be. Lattices clearly larger than those behind the published value were reached at d = 5 (L <= 64 against 32). At d = 4 one of the two models reaches L = 192, the other one L = 128, which is the largest size with full statistics in the published work (that work has three samples at 256). At d = 6 one model reaches L = 48 against 32.

**In short**

- *Question:* do the published roughness exponents above 1/d at d = 4, 5 and 6 survive when the corrections to scaling are controlled?
- *Data:* stationary simulations of two growth models of the KPZ class, up to L = 192 at d = 4 (m = 1 up to L = 128), L = 64 at d = 5 and L = 48 at d = 6 (m = 1 up to L = 32). The power of single low Fourier modes is fitted in place of the surface width.
- *d = 4 and 5:* the data do not decide. The published excesses are not reproduced once a slow correction is allowed, and they are not contradicted either; it stays open whether they are real. The published values 0.2537(8) and 0.232(7) both lie 4.6 of their standard errors above 1/d. If a slowly decaying correction to scaling is allowed, the excess in the data of this work is 1.1 (d = 4) and 0.3 (d = 5) standard errors. So alpha(d) <= 1/d is consistent with the data, and so are the published values. This holds for fits that contain a k^2 correction; fits with one correction power alone give larger values. At d = 4 the excess is not reproduced because the error grows (0.0064 against the published 0.0008), not because the value falls (it lies above the published one), and "consistent" is not far from its limit of 2 standard errors: with all modes in the fit window alpha(4) lies 1.6 to 2.2 errors above 1/4, and single variations of the fit go beyond the limit, up to 2.8 errors (point 1).
- *d = 6:* no claim. The values are compatible with 1/6 and with the published 0.197(8), but nearly the whole error is the assumed size of the slow correction (point 6).
- *What is missing:* the size of one slowly decaying correction. Without it the published values at d = 4 and 5 are too high by 1.7 to 4.5 combined errors (fit windows k <= 0.5 to 0.8). With a moderate amount of it the same data give the published values (point 3).

| d | 1/d | published values above 1/d | **this work, slow correction allowed (b2)** | without slow correction (a) | sizes here; published |
|---|---|---|---|---|---|
| 4 | 0.2500 | 0.2537(8), 0.255(3), 0.251(5), 0.273(9)*, 0.264(9)*, 0.261(15)* | **0.2568 +- 0.0064** | 0.2458 +- 0.0016 | L <= 192 (m = 1 up to L = 128); published 128, three samples at 256 |
| 5 | 0.2000 | 0.232(7), 0.225(8)*, 0.22(1), 0.206(8)*, 0.205(15) | **0.2064 +- 0.0191** | 0.2006 +- 0.0040 | L <= 64; published 32 for 0.232(7), 8 to 64 for 0.22(1) |
| 6 (no claim) | 0.1667 | 0.197(8), 0.197(8)* | **0.177 +- 0.028** | 0.175 +- 0.009 | L <= 48 (m = 1 up to L = 32); published 32 |

Joint fits of two growth models. Errors are one standard error and contain the statistics and the freedom of the correction terms within the stated form; a "combined error" is the root of the sum of the squares of two errors. The first value of each row is the one that the question names; sources are in section 1. Values with a star are converted from growth exponents beta, alpha = 2 beta/(1 + beta). At d = 4 the published statistics of the width are higher at equal size; new there are the observable, the second model and, for this model, the size L = 192.

![Roughness exponents: published values and this work](fig_alpha.png)

(Not shown: the values of the etching model, 0.205(3) at d = 4 and 0.154(2) at d = 5; appendix, section 11.0.)

**The two forms.** k = 2 pi |n|/L is the wave number of a Fourier mode of the surface. Form (a) corrects the power of the modes with "fast" terms only: k^2, k^4 and k^(2 - 2 alpha). Form (b2) has in addition a slow term b k^0.5 in each model. Two priors limit the amplitudes: width 0.3 for b, and width 0.1 for the k^(2 - 2 alpha) term. Both widths are choices; the derivation of the second one proved incomplete (section 3). Form (b2) with and without them:

| alpha (one-sided 95 % upper limit) | d = 4 | d = 5 | d = 6 |
|---|---|---|---|
| both priors | 0.257 +- 0.006 (0.267) | 0.206 +- 0.019 (0.238) | 0.177 +- 0.028 (0.223) |
| no prior on b | 0.258 +- 0.007 (0.270) | 0.214 +- 0.029 (0.262) | 0.19 +- 0.08 |
| no prior on the k^(2 - 2 alpha) term | 0.259 +- 0.011 (0.277) | 0.205 +- 0.020 (0.237) | 0.182 +- 0.035 (0.239) |
| neither | 0.274 +- 0.018 (0.304) | 0.24 +- 0.09 (0.38) | no result |

The prior on b supplies 12 %, 58 % and 89 % of 1/error^2 in form (b2) at d = 4, 5 and 6. Removing one prior leaves the conclusions at d = 4 and 5 unchanged. Without both the data hardly restrict alpha.

**What is measured before any extrapolation.** The local exponents of the low modes between neighbouring sizes, averaged over directions so that the cubic terms cancel, lie below 1/d at d = 4 and 5 wherever they are measured with an error below 0.006, and rise towards small k (figure in section 3). Single groups of modes with larger errors scatter above 1/d at the largest sizes, 4 of 72 groups at d = 4 and 1 of 34 at d = 5, by at most 1.6 errors. So these averages show no excess; a value above 1/d can only come from the extrapolation to infinite size. Other observables differ: single modes near a diagonal direction reach 0.274(4) at d = 4 and 0.235(6) at d = 5, and the width of the restricted solid-on-solid model, the observable behind 0.2537(8), has 0.2517(17) between L = 32 and 64, 0.2544(41) between 48 and 96, and 0.2474(56) between 64 and 128.

1. **d = 4 and d = 5: alpha(d) <= 1/d is consistent with the data, and so are values well above 1/d.** "Consistent" means that alpha - 1/d is below 2 standard errors; this rule was fixed before the runs at the large sizes, for form (a). In form (b2) alpha - 1/d is 1.1 (d = 4) and 0.3 (d = 5) standard errors, and the one-sided 95 % upper limits are 0.267 and 0.238. Read as a probability (all values of alpha equally likely beforehand), alpha > 1/d has 0.86 (d = 4) and 0.63 (d = 5) within this form. That decides neither way.
   - *Condition at d = 4: the modes used.* The fits use 168 modes. This limit was set after the data had been seen. With all 448 modes in the window that were measured at two sizes, the selection fixed in advance, form (b2) gives 0.2604 +- 0.0061, 1.7 errors above 1/4 (2.2 with two higher cubic terms), but there the quoted errors are too small (section 3). If the correlations between the modes are tied more strongly to averages over classes of modes, the errors are right in synthetic data, and form (b2) gives 0.2606 +- 0.0062, 1.7 errors above 1/4 (1.6). So with all modes alpha(4) lies close to the limit of the rule, and in one of these four variants beyond it. Before the runs with L = 192 it was at or beyond the limit in all four (2.0 to 3.1 errors). In the smaller windows k <= 0.6 and k <= 0.5 all modes and the limited selection agree, at 0.6 to 0.8 errors above 1/4.
   - *Variations beyond 2 errors at d = 4.* With the modes of the main fits alpha - 1/d stays below 2 standard errors for all windows and all forms with a k^2 term in the tables of sections 5 and 6. Other variations of the fit at d = 4 go beyond this limit, up to 2.8 errors with one change at a time and 3.1 with two (section 5; complete list in the appendix, section 12). They do not make alpha(4) > 1/4 a result: that would need more than 3 errors and the same sign in all acceptable variations, and form (a) gives a value below 1/4. But they show how close d = 4 is to the limit.
   - *Condition: a k^2 term in the fit.* Fits with one correction power and no separate k^2 term give larger values, at d = 5 0.2073 +- 0.0019 for k^(2 - 2 alpha) and 0.2252 +- 0.0026 for k^1.07, the exponent published for the width (arXiv:cond-mat/0105158). These values fall when the window shrinks, those of form (a) do not, and a k^2 term must be present (section 5). Therefore they are not used. But at d = 5 the data alone do not exclude them. If the k^4 term of the other forms is added to them, their excess over 1/5 falls from 3.9 and 9.7 errors to 1.0 and 2.4 (for k <= 1 to 1.2 and 3.7; section 6).
   - *It is a weak statement.* If the published values were exactly right, which with these data requires a slow term with b of about 0.1 (d = 4) and 0.28 (d = 5), the same rule would still say "consistent" with a probability of 0.92 to 0.99; on average over all slow terms that the prior allows, this probability is 0.92 at d = 4 and 0.62 at d = 5 (appendix, section 12).
2. **The published excesses are neither confirmed nor excluded.** Their excess, 4.6 standard errors above 1/d at d = 4 and at d = 5, is not reproduced when a slow correction is allowed (point 1), and it is not contradicted either. The published values differ from those found here by -0.5 (0.2537(8), d = 4) and +1.3 (0.232(7), d = 5) combined standard errors; a positive number means that the published value is higher. The error of alpha in form (b2) is 8 times (d = 4) and 2.7 times (d = 5) the published one. But the published errors hold within one form of the corrections; within form (a) the errors here are 0.0016 and 0.0040.
   - *Direct comparison* of "published value with a slow correction" and "no slow correction": twice the logarithm of the likelihood ratio, positive in favour of the second, is -5.8 to -0.6 at d = 4 and +0.2 to +1.6 at d = 5, depending on the treatment of the fast terms. So the data at d = 4 lean towards the published value with a slow correction (likelihood ratio 4 or 2 if the exponent of the fast terms is left free, with and without a prior on their amplitude; at most 18 in all variants with the modes of the main fits; with all modes 5 or 1.5, and 28 if this exponent is set to 2 - 2 alpha, where the ratio contains a pull of the exponent that is described in section 4), and at d = 5 there is no preference. This is weak evidence: with these data the two explanations are at most 1.0 standard errors apart (section 4).
3. **What decides the question is the size b of an isotropic correction that decays more slowly than k^(2 - 2 alpha),** for example b k^0.5.
   - With b = 0 the published values are too high by 4.5 (d = 4) and 3.9 (d = 5) combined errors in form (a), where the k^(2 - 2 alpha) term is limited by its prior. Without this prior the distance is 2.6 errors at d = 4 (1.7 to 2.8 for windows from k <= 0.5 to 0.8 and both selections of modes; for k <= 0.4 the error is too large to say anything, 0.3) and 2.5 at d = 5 (2.4 to 3.0 for k <= 0.5 to 1).
   - With b = 0.097 +- 0.022 at d = 4 or 0.277 +- 0.071 at d = 5 the same data give the published values (section 4). With b = 0.1, which the measurements at d = 3 and 4 allow, alpha would be 2.6 (d = 4) and 2.9 (d = 5) errors above 1/d.
   - The amplitude needed at d = 5 is 2 to 4 times as large as those measured at d = 3 and 4 from the skewness and the powers (0.071 +- 0.040 and 0.113 +- 0.053). The difference is only 2.5 and 1.9 combined errors, and the amplitudes need not be equal in different dimensions. At d = 5 itself b was not measured. If it is limited there to the order of 0.1 (one common amplitude for both models with a prior of this width; this variation was added after the data had been seen), alpha(5) = 0.202 +- 0.011, and 0.232(7) is 2.2 combined errors higher.
4. **Form (a) failed its test at d = 3**, where it gives 0.3052 +- 0.0009 against the published 0.3135(15). The literature at d = 3 is divided: 0.308(2) and 0.29(1) lie lower and agree with form (a). At d = 2 form (a) agrees with one of the two reference values, 0.3869(4), and misses the other, 0.3889(3), by 3 errors. It is open whether form (a) or the published alpha(3) is wrong (section 4). Form (b2) agrees with the reference values at d = 2 and 3, but this is no independent confirmation: (b2) was chosen for this reason, after the failure at d = 3 and after the data at d = 4 (L <= 96) and d = 5 had been seen, and its error is four times larger.
5. **The size of b is not known well enough, and the evidence for a slow correction is weak.**
   - In the two models of the results above a slow term is not established. The drift of the skewness of block averages with L gives b = 0.079 +- 0.055 at d = 3 and 0.074 +- 0.083 at d = 4; models with evaporation serve as calibration (section 4). The powers at d = 4 show a weak sign: with one free amplitude for both models b = 0.145 +- 0.075 (1.9 standard errors from zero; 2.1 to 2.5 if all modes are used), and 0.113 +- 0.053 together with the skewness, 2.1 standard errors from zero. At d = 3 the distance from zero is 0.1 to 3.6 standard errors in the variations of this analysis, depending mostly on the exponent assumed for the fast term. With the measurement at d = 4 in place of the prior on b, and the exponent 0.5 fixed, alpha(4) = 0.2549 +- 0.0046.
   - Models of the same class with weak evaporation (rare removal of particles, with probability 1/32 or 1/64) prefer a slow term by 3 to 4 standard errors at d = 3 and by 0 to 3 at d = 4; at d = 5 the data are too weak. But a different effective exponent fits as well, at d = 2, where the first of the two reference values needs no slow term, the preference is as strong as at d = 3, and at d = 3 and 4 these models are not far from a transition to a smooth phase, so that their corrections are large and need not be those of the models without evaporation (section 4).
   - Form (b2) does not describe these models with evaporation: it gives 0.409 +- 0.003 at d = 2 (known: 0.387), 0.353 +- 0.007 at d = 3 (published: 0.3135) and 0.325 +- 0.018 at d = 4 (without evaporation: 0.257). If they belong to the class, the error of (b2) is too small for them: they lie 3.5 (d = 4) to 6.3 (d = 2) combined errors too high. Whether it is large enough for the two models used here is not proved.
6. **d = 6: the data do not decide, and no claim is made.** Form (b2) gives 0.177 +- 0.028 (0.4 errors above 1/6, upper limit 0.223 within this form), form (a) 0.175 +- 0.009 (0.9 errors above). By the rule of point 1 alpha(6) <= 1/6 is consistent with the data, and so is the published 0.197(8), which differs by +0.7 and +1.8 combined errors.
   - *This says little:* if 0.197 were exactly right, the rule would give the same answer with a probability of 0.82 on average over the prior of the slow term, and of 1.00 for the amplitude that these data then require.
   - *The error is the prior.* The data at d = 6 contain practically no information on b. Nearly the whole error 0.028 of form (b2) is the assumed prior width 0.3 translated into alpha: of 1/error^2, 89 % comes from this prior. Without this prior the error is 0.08, without any slow term 0.009.
   - *Single powers.* Fits with one fixed correction power lie more errors above 1/6: 1.4 (k^2 alone), 2.6 (k^(2 - 2 alpha) alone) and 4.7 (k^1.07 alone) for k <= 0.8, the last two 0.9 and 1.5 for k <= 0.65. The data at d = 6 do not exclude them by chi^2, also not with a k^4 term in addition (then 1.4 to 3.5 errors above 1/6 for k <= 0.8 and k <= 1.0).
   - *Sizes.* One model reaches L = 48 (m = 1 up to L = 32), one and a half times the largest published size. Adding L = 32 had raised alpha(6) by 0.028 in form (a) and 0.028 in form (b2), 1.8 and 1.6 times the standard error of such a change. Adding L = 48 changed it by -0.012 and -0.009 (-1.4 and -0.7).

This does not prove the bound. No statement "alpha(d) > 1/d" is supported either.

## 1. Question and published values

Let alpha(d) be the stationary roughness exponent of the strong-coupling Kardar-Parisi-Zhang (KPZ) class in d transverse dimensions: the squared width of a surface of linear size L saturates at w^2 ~ L^(2 alpha). An effective-noise argument gives the bounds 1/(d+1) <= alpha(d) <= 1/d (Gomes-Filho, de Castro, Liarte and Oliveira, arXiv:2402.15576). It is no proof: the upper bound rests on a hypothesis about how sparse the support of the effective noise can become (arXiv:2611.26166, which also collects the numerical estimates). The question names three values above the upper bound:

| d | 1/d | value | method | sizes |
|---|---|---|---|---|
| 4 | 0.2500 | 0.2537(8), arXiv:1210.2512 | widths of the restricted solid-on-solid model | up to L = 128 (three samples at 256) |
| 5 | 0.2000 | 0.232(7), doi:10.1088/1742-5468/ab4e8c (only the abstract could be read) | zero-temperature directed polymer | L <= 32 |
| 6 | 0.1667 | 0.197(8), same source | zero-temperature directed polymer | L <= 32 |

(The sizes behind the two polymer values: at most 32 for d = 5 according to arXiv:2611.26166; for d = 6 the same limit is taken from the task of this work.) These values are not the only ones. Values with a star are converted from growth exponents beta with alpha + z = 2, that is alpha = 2 beta/(1 + beta).

- d = 4: 0.273(9)*, restricted solid-on-solid model with an optimized restriction, from beta = 0.158(6) (quoted in arXiv:1603.08457); 0.264(9)*, an average over several models that contains the same growth exponent (arXiv:2212.03847, converted in arXiv:2611.26166); 0.261(15)*, d-mer model (arXiv:0907.3297); 0.255(3) (arXiv:cond-mat/0005105); 0.251(5) (arXiv:1603.08457).
- d = 5: 0.225(8)*, average over several models (arXiv:2212.03847); 0.22(1), widths of the d-mer model for L = 8 to 64, and 0.206(8)* from its growth (both arXiv:0907.3297); 0.205(15) (arXiv:cond-mat/0105158).
- d = 6: 0.197(8)*, average over several models (arXiv:2212.03847). This average and the one at d = 5 contain growth exponents from the same polymer study that gives 0.232(7) and 0.197(8), so the values are not independent.

Other published values lie at or below the bound: 0.245(5) (arXiv:0907.3297) and 0.245(1) from 1993 (quoted there) for d = 4, 0.198(16)* from 1993 for d = 5, and the etching model with 0.205(3), 0.154(2) and 0.117(1) for d = 4, 5 and 6, the last two even below the lower bound. The appendix, section 11.0, lists all values found.

The question is whether the excesses survive when the corrections to scaling are controlled.

## 2. Models and simulations

All models grow on the periodic lattice of L^d sites. One sweep updates all even sites and then all odd sites, each with probability 1/2.

- **m = 1:** restricted solid-on-solid model. A site grows by 1 if all height differences to its 2d neighbours stay at most 1. This is the model behind 0.2537(8).
- **m = 0:** single-step model. All height differences to neighbours are +1 or -1. A local minimum grows by 2.
- **Variants**, used for tests: |difference| <= 2 or 3, other update probabilities, strong disorder in the waiting times, and weak evaporation, where a site also loses height with a small probability p- = 1/32 or 1/64 (section 4).

m = 0 and m = 1 are always fitted together. They have the same alpha but different corrections to scaling.

These models are exactly directed polymers at zero temperature: the time at which site x reaches height h obeys a recursion that contains only maxima and sums (appendix, section 4e). So simulations of zero-temperature polymers and the growth simulations used here describe the same objects.

**Run lengths.** Every run starts from a flat surface and discards the first 4.7 to 5 L^z sweeps (z = 2 - 1/d; the slowest mode decorrelates within 1.9 L^z). The total length measured after that, summed over all replicas, at the largest sizes (all sizes: appendix, sections 6 to 8):

| d | model | total length in units of L^z (replicas) at the two largest sizes |
|---|---|---|
| 4 | m = 1 | L = 96: 1 943 (16); L = 128: 824 (16) |
| 4 | m = 0 | L = 128: 1 617 (16); L = 192: 172 (4) |
| 5 | m = 1 | L = 48: 1 028 (8); L = 64: 162 (16) |
| 5 | m = 0 | L = 48: 2 150 (16); L = 64: 477 (16) |
| 6 | m = 1 | L = 24: 1 758 (16); L = 32: 609 (4) |
| 6 | m = 0 | L = 32: 750 (4); L = 48: 96 (2) |

The program `src/rsos.c` treats 512 sites per machine instruction. It was checked against three independent programs, against exact event-by-event recursions, and between different ways of splitting the lattice (section 8). It reproduces the published widths at d = 4 for L = 8 to 64.

## 3. What is measured and how it is fitted

**Observable.** The width is a poor observable for small alpha. The short waves add a constant, w^2 = A L^(2 alpha) + C + ..., and C/(A L^(2 alpha)) falls only as L^(-0.4) for alpha = 0.2. Left out, it changes the fitted exponent. Therefore single Fourier modes are used:

P_n(L) = <|h_n|^2>, h_n = L^(-d) sum_x h(x) exp(-2 pi i n.x/L), at fixed integer vector n.

At fixed n the wave number k = 2 pi |n|/L goes to zero with growing L, and P_n(L) = A_m S_n L^(2 alpha) times corrections that vanish. A_m depends on the model m, S_n is universal, and there is no constant.

**Corrections.** Three kinds are included:

1. k^2 and k^4, because the lattice height differs from the scaling field by local terms.
2. k^(2 - 2 alpha), isotropic and with cubic symmetry. This exponent follows from tilt invariance (appendix, section 4a) and was measured independently at d = 5: 1.55(12), expected 1.60. In the fits it is set to 2 - 2 alpha with the fitted alpha. If it is a free parameter instead, alpha changes by at most 0.4 of its error, but the free exponent itself comes out too low at d = 2 to 4 (section 8).
3. A finite-size response of the lowest modes with the same exponent, treated as a random effect whose size is estimated from the data.

The terms k^2, k^4 and k^(2 - 2 alpha) are called the *fast terms* below, and w = 2 - 2 alpha stands for the exponent of the last one (not for the width of the surface). The full formula, for model m and mode n, is

ln P_mn(L) = 2 alpha ln L + A_m + s_n + i2_m k^2 + i4_m k^4 + (iw_m + cw_m K4) k^w + c4_m K4 k^4 + g_m d_n (16/L)^w.

- A_m is the amplitude of model m and s_n the universal amplitude of mode n (free parameters).
- i2_m, i4_m and iw_m are the amplitudes of the isotropic fast terms in model m.
- K4(n) = sum_i n_i^4/|n|^4 - 3/(d+2) is the lowest cubic harmonic. cw_m and c4_m are the amplitudes of the cubic terms. In some variations *two higher cubic terms* are added, K4^2 k^(2w) and K6 k^4, where K6 is the next cubic harmonic.
- d_n is a random number for each mode, common to both models, whose standard deviation is estimated from the data. g_m is the relative size of this response in model m; it is 1 for both models (appendix, section 4c).

**Form (a), fixed in advance.** The amplitude iw_m of the isotropic k^(2 - 2 alpha) term has a Gaussian prior of width 0.1, i4_m of width 0.05 and c4_m of width 0.3; the other amplitudes are free. The width 0.1 was derived from the slope dependence of the growth velocity. This argument turned out to be incomplete, because the strength of the fluctuations also depends on the slope (appendix, section 4a). Where alpha is known, the amplitude can be measured: it is -0.09(1) and +0.05(1) at d = 2 for m = 1 and m = 0 (without a slow term). At d = 1 a term k^1 with -0.22(1) and 0.00(1) is found, but there the exponents 2 - 2 alpha and 2 alpha are both 1, so this shows only that isotropic terms of this size occur, not which operator causes them. So 0.1 is the right order of magnitude, but narrow, and the tables of sections 5 to 7 contain rows with the width 0.3 and without prior. The windows are k <= 0.8 and L >= 24 (d = 4), 16 (d = 5), 12 (d = 6), and every mode in the window that was measured at two sizes is used. All this was written down before any data at the large sizes were looked at (appendix, section 5, with all later changes).

**Number of modes at d = 4.** The correlations between the modes are estimated from independent blocks of the runs. At d = 4 the runs with L = 96 and 128 have 130 to 160 blocks each (those with L = 192 only 32), but they share 432 modes with k <= 0.8. With so many modes the estimated correlations are too noisy: in synthetic data with known alpha chi^2 per degree of freedom rises to 1.3 to 1.4 and the errors come out too small, while the values stay right within about 0.002 (`src/covtest.py`; appendix, section 6c). Therefore the fits at d = 4 keep the modes of the analysis with L <= 96. These are the modes that lie in the window at L = 64, |n|^2 <= 66 for k <= 0.8. For them the synthetic test gives the right chi^2 and errors (the chi^2 of the real fits is given in section 5). The synthetic test also gives the right errors for all modes, if the correlations are tied more strongly to averages over classes of modes. So it does not choose between these two, and they do not give the same answer: with all modes alpha(4) is larger, 1.6 to 2.2 errors above 1/4 (section 5). The limit was decided at 23:27 UTC, after fits with three different limits had been seen.

**Forms (b) and (b2).** A slower correction may exist. Form (b) adds a term proportional to k in every model, form (b2) a term proportional to k^0.5, each with a prior of width 0.3 per model. All errors are posterior standard deviations: statistics plus the freedom of the correction terms.

**Decision rule**, fixed before the runs at the large sizes: "alpha > 1/d" only if alpha - 1/d exceeds 3 total errors and has the same sign in all acceptable variations; "alpha <= 1/d is consistent" if alpha - 1/d is below 2 total errors.

**What the data show before any fit.** The figure shows the local roughness exponent ln[P(L')/P(L)] / (2 ln(L'/L)) for neighbouring sizes, averaged over directions such that the cubic terms cancel, against the wave number k:

![Local roughness exponents of the low modes against the wave number](fig_local.png)

Points: data, no fit enters. Lines: forms (a) and (b2); diamonds: their limits at k = 0.

- **At d = 4 and 5 all points of the figure lie below 1/d.** They rise when k falls. The figure leaves out groups of modes and averages with large errors (above 0.012 for a group, above 0.006 for a point). Of all 72 groups at d = 4, 4 lie above 1/4, and of all 34 groups at d = 5, 1 lies above 1/5. They belong to the smallest k and the largest sizes, and the largest distance is 1.6 errors (0.268 +- 0.012, m = 0, L = 96 to 128), no more than scatter of this size gives. The largest ones belong to m = 1: 0.249 +- 0.005 at k = 0.14 for d = 4 and 0.194 +- 0.002 at k = 0.41 for d = 5. For these averages a value of alpha above 1/d can only come from the extrapolation to k = 0. Forms (a) and (b2) describe the points equally well and extrapolate differently. The rest of this text is about this extrapolation.
- At d = 6 (right panel) the errors are larger. The largest local exponent, 0.174 +- 0.017 (m = 1, k = 0.42), cannot be distinguished from 1/6.
- *Single modes differ.* Because of the cubic terms, modes near a diagonal direction have larger local exponents: for m = 1, 295 of 873 values lie above 1/4 at d = 4 and 45 of 130 above 1/5 at d = 5, up to 0.274(4) and 0.235(6); modes along an axis have smaller ones. For m = 0 only 20 of 1305 (d = 4) and 5 of 130 (d = 5) lie above 1/d, 1 and 0 of them by more than 2 errors, which is no more than chance gives.
- *The width differs as well.* Its local exponents between sizes that differ by a factor of 1.3 to 2 contain the short-scale constant, which has a different size and sign in the two models (`src/widthexp.py`):

| d | model | L1 -> L2: local exponent of the width |
|---|---|---|
| 4 | m = 1 | 24 -> 48: 0.2468(11); 32 -> 64: 0.2517(17); 48 -> 96: 0.2544(41); 64 -> 96: 0.2509(74); 64 -> 128: 0.2474(56); 96 -> 128: 0.2426(161) |
| 4 | m = 0 | 24 -> 48: 0.2045(9); 32 -> 64: 0.2089(15); 48 -> 96: 0.2092(26); 64 -> 96: 0.2068(48); 64 -> 128: 0.2232(35); 96 -> 128: 0.2463(97); 96 -> 192: 0.2272(109) |
| 5 | m = 1 | 16 -> 32: 0.1997(24); 24 -> 48: 0.2004(48); 32 -> 64: 0.1860(87); 48 -> 64: 0.1667(231) |
| 5 | m = 0 | 16 -> 32: 0.1491(16); 24 -> 48: 0.1557(28); 32 -> 64: 0.1600(50); 48 -> 64: 0.1591(132) |
| 6 | m = 1 | 12 -> 24: 0.1614(35); 16 -> 32: 0.1699(54); 24 -> 32: 0.1823(151) |
| 6 | m = 0 | 12 -> 24: 0.1144(20); 16 -> 32: 0.1199(37); 24 -> 32: 0.1243(97); 24 -> 48: 0.1150(63); 32 -> 48: 0.1083(119) |

   For m = 1, the model and the observable behind 0.2537(8), they are close to 1/4 at d = 4: the published fit gives 0.2507 between L = 32 and 64. So with this observable the excess comes from the extrapolation only in part. For m = 0 they lie well below 1/d up to L = 96 and are larger with the largest sizes, where their errors are large (d = 4: 0.2232(35) for 64 -> 128). Both models must have the same alpha, so these numbers show how much the width depends on the model at such sizes.

## 4. Test of the method, and the question of a slow correction

**The test at d = 2 and d = 3.** The same two models, terms and priors were applied where alpha is known better. Criteria and references were fixed before the runs (agreement within 2 combined errors).

| d | reference | (a) | (b) | (b2) |
|---|---|---|---|---|
| 2 | 0.3869(4), arXiv:1611.08445; second reference 0.3889(3), converted from the growth exponent beta = 0.2414(2), arXiv:2212.03847 | 0.3865 +- 0.0007 | 0.3864 +- 0.0010 | 0.3863 +- 0.0029 |
| 3 | 0.3135(15), arXiv:cond-mat/0005105; second reference 0.312(2), arXiv:1603.08457; also 0.308(2) and 0.29(1), arXiv:0907.3297 | 0.3052 +- 0.0009 | 0.3062 +- 0.0015 | 0.3096 +- 0.0039 |

- d = 2: form (a) agrees with the first reference and misses the second by 3.0 errors. The two references exclude each other (4 combined errors).
- d = 3: the forms (a) and (b) fail. They lie 4.7 and 3.5 combined errors below the first reference. A value found later, 0.3115(6) from beta = 0.1845(4) (doi:10.1103/PhysRevE.111.014147, only the abstract was read), also lies above (a). But the literature at d = 3 is divided: 0.308(2) (restricted solid-on-solid model, 1993, quoted in arXiv:0907.3297) and 0.29(1) (d-mers, stationary widths, arXiv:0907.3297) lie about 2 combined errors below 0.3135(15) and agree with form (a).
- Form (b2) agrees with all references. It has a four times larger error, and it was chosen after this test. So its agreement shows that its error is wide enough at d = 2 and 3, and no more than that.

Two explanations of the failure at d = 3 are possible (evidence for both in the appendix, section 10b):

- *The models share a slow isotropic correction that form (a) does not contain.* In favour: published values between 0.3115 and 0.3135 come from three groups and different methods, and the models with evaporation below prefer a slow term.
- *The published values are too high.* In favour: the published procedure for 0.3135(15), a fit of the widths with one correction power and no constant, gives 0.3123(6) for my widths of m = 1 with L >= 16, close to the published value, but 0.3001(5) for m = 0. For L >= 32 it gives 0.3100(21) and 0.3013(17). Both models must have the same alpha, so for at least one of them this procedure is wrong by 0.004 or more at these sizes, and the published form does not show it. That m = 1, the model of the published analysis, is affected is not shown. The powers measured here favour this explanation if the k^(2 - 2 alpha) amplitude is limited as in form (a), and the other one if it is free (direct comparison below).

This work does not settle which one is right.

**Models with weak evaporation.** A removal with a small probability p- should not change the universality class, so alpha should stay the same. The fits do not give the same alpha:

| d | p- | (a), without evaporation | (a), with evaporation | (b2), without | (b2), with evaporation | fast terms free, with evaporation | known or published |
|---|---|---|---|---|---|---|---|
| 2 | 1/32 | 0.3865(7) | 0.3981(10); 623/454 | 0.3863(29) | 0.4086(34); 610/454 | 0.3992(11); 542/450 | 0.3869(4) |
| 3 | 1/32 | 0.3052(9) | 0.3367(20); 599/381 | 0.3096(39) | 0.3527(66); 584/381 | 0.3380(23); 437/377 | 0.3135(15) |
| 4 | 1/64 | 0.2458(16) | 0.2712(46); 105/92 | 0.2568(64) | 0.2790(180); 104/92 | 0.3004(165); 95/88 |  |
| 4 | 1/32 | 0.2458(16) | 0.2986(49); 103/92 | 0.2568(64) | 0.3248(182); 100/92 | 0.3121(175); 85/88 |  |
| 5 | 1/64 | 0.2006(40) | 0.2414(87); 44/43 | 0.2064(191) | 0.2297(263); 43/43 | 0.1953(565); 32/39 |  |

(chi^2 and degrees of freedom after the semicolon.) With evaporation, form (a) gives values that are higher by 0.012 at d = 2 and by 0.03 to 0.05 at d = 3 to 5. **Form (b2) does not repair this.** At d = 2, 3 and 4 its values are even higher, and the slow term it finds has the opposite sign of the one that the ratio below suggests. At d = 2, where alpha is known, no form in this table gives the right value. So none of the forms used here describes models with evaporation, and the conclusions of this work rest only on models without evaporation.

The ratio of the powers with and without evaporation does not contain alpha, if both have the same alpha. The figure shows its average over shells of k (table in the appendix, section 10c):

![Ratio of the powers with and without evaporation against k](fig_slow.png)

At d = 3, 4 and 5 the ratio has a minimum and rises again towards small k; at d = 2 it levels off. Such a minimum can come from a slow term, but also from fast terms of opposite sign. The table shows how much a slow term b k^q improves the fit of the ratio when the amplitudes of all fast terms are free (`src/slowev.py`; q = 0.77, 0.63, 0.5, 0.4 for d = 2, 3, 4, 5):

| d | p- | m | fast terms free, no slow term: chi^2/ndf | gain in -2 ln L by b k^q (standard errors) | the same with k^3 and k^(4 - 4 alpha) allowed | gain by ln k in place of b k^q |
|---|---|---|---|---|---|---|
| 3 | 1/32 | 0 | 120/117 | 10.1 (3.2) | 6.6 (2.6) | 9.7 |
| 3 | 1/32 | 1 | 117/117 | 16.4 (4.0) | 12.1 (3.5) | 16.2 |
| 4 | 1/32 | 0 | 92/105 | 6.7 (2.6) | 1.9 (1.4) | 6.4 |
| 4 | 1/32 | 1 | 97/105 | 9.2 (3.0) | 5.6 (2.4) | 9.4 |
| 4 | 1/64 | 0 | 90/105 | 0.0 (0.0) | 0.0 (0.0) | 0.0 |
| 4 | 1/64 | 1 | 141/105 | 5.0 (2.2) | 3.5 (1.9) | 5.4 |
| 5 | 1/64 | 0 | 40/41 | 0.3 (0.5) | 0.2 (0.4) | 0.2 |
| 5 | 1/64 | 1 | 45/41 | 1.4 (1.2) | 1.3 (1.1) | 1.6 |
| 2 | 1/32 | 0 | 236/194 | 7.5 (2.7) | 6.0 (2.4) | 9.5 |
| 2 | 1/32 | 1 | 212/194 | 14.2 (3.8) | 6.8 (2.6) | 12.7 |

- Without a slow term the fits are acceptable as soon as the fast terms are free (worst case: chi^2 = 141 for 105 degrees of freedom). What remains in favour of a slow term is 3 to 4 standard errors at d = 3 and 2.5 to 3 at d = 4 with p- = 1/32, less when further fast terms are allowed, and nothing at d = 5. At d = 2, where the first reference value needs no slow term (the second one needs b = 0.09(3)), the gain is of the same size as at d = 3.
- With the narrow priors of form (a) for the fast terms, a slow term is needed much more strongly (at d = 3, -2 ln L falls by 70 for m = 0 and by 98 for m = 1, with b = -0.28(3) and -0.35(4)). But these priors were chosen for the models without evaporation. The models with evaporation may have larger fast terms.
- A logarithm of k in place of b k^q fits equally well. This would mean that the effective exponent of the models with evaporation differs at these sizes, for instance in a slow crossover. The data do not distinguish the two cases.
- *These models are not far from a phase transition.* Evaporation drives a growth model towards the smooth phase, which exists for d > 2. Short runs with more evaporation show where the models stand (appendix, section 10c). With p- = 1/8 both are smooth at d = 3 and 4. With p- = 1/16 they are close to the transition at d = 4, and at d = 3 they are rough with strongly reduced exponents. A published transition at d = 4 lies at a similar rate (J. M. Kim 2020, doi:10.3938/jkps.77.1; only the abstract was read). So the rate p- = 1/32 is a quarter to one half of the one at the transition, and it lowers the effective exponent of a low mode at the smallest sizes by 0.06 to 0.08. Corrections as large as this need not have the simple form of the fits, and what the fits find here cannot be carried over to the models without evaporation without further evidence. The transition does not explain the slow term itself: in a simple crossover the ratio would fall steadily to its limit, but it has a minimum and rises again. (These runs were made on 1 January, after all other data on evaporation had been seen.)

So the models with evaporation give only weak support for a slow correction in the models without it. Such a correction is possible but not established.

**Do the models without evaporation contain a slow term?** Two tests that do not use alpha:

1. *Strong disorder.* Four further models without evaporation, with powers larger by factors of 2.0 to 2.8, were simulated at d = 3. Their slow amplitude differs from that of the main models by -0.006(21) (mean, k <= 0.5) or -0.038(19) (k <= 0.8). So the models without evaporation have either no slow term or nearly the same one. (Form (a) gives 0.3054(18) for these four models, but with chi^2 = 2393 for 394 degrees of freedom, so this value has no weight.)
2. *Skewness of block averages.* The skewness S_q of the height averaged over blocks of side L/q is universal for L -> infinity and does not contain alpha. If one slow correction acts on the skewness and on the powers, the models with evaporation calibrate how strongly each of them responds. The drift of S_q with L in the models without evaporation then measures their own slow amplitude b (`src/rhojoint.py`; all variations in the appendix, section 10c):

| d | b in the models without evaporation, from the skewness | from the powers alone (alpha free) | from both | alpha with this term |
|---|---|---|---|---|
| 2 (q = 0.77) | -0.051 +- 0.045 | -0.010 +- 0.052 | -0.033 +- 0.032 | 0.3853 +- 0.0011 |
| 3 (q = 0.63) | 0.079 +- 0.055 | 0.057 +- 0.058 | 0.071 +- 0.040 | 0.3094 +- 0.0025 |
| 4 (q = 0.5) | 0.074 +- 0.083 | 0.145 +- 0.075 | 0.113 +- 0.053 | 0.2549 +- 0.0046 |

   (Fits with the two higher cubic terms, which the skewness analysis uses; without them alpha(4) is 0.0002 higher. The points in the figure below lie on the line of form (a) for this reason.)

   **A slow term is not established, but at d = 4 the powers show a weak sign of one.** The skewness alone gives 1.4 standard errors at d = 3 (0.1 to 3.6 in the variations, depending mostly on the exponent assumed for the fast term), 0.9 at d = 4, and 1.1 in the other direction at d = 2. The powers alone give 1.9 standard errors at d = 4 (2.1 to 2.5 if all modes in the window are used, appendix, section 6c), and both together 2.1. In synthetic data without a slow term the powers reach 2 errors or more in 0 to 7 % of the cases (appendix, section 6i). This sign appeared with the data at L = 128 and became slightly weaker with those at L = 192; its size agrees with the one that the published alpha(4) needs (next table). The errors are too large to establish a term of this size or to exclude it. The analysis assumes one slow operator, a response to evaporation that is linear (not guaranteed so near the transition), a fixed slow exponent q and one common amplitude for both models. The first assumption was tested with the two models with evaporation: the second one responds more strongly by a factor of 1.18(7) in the skewness and 1.24(19) in the powers at d = 3, and by 1.47(26) and 1.08(15) at d = 4 (appendix, section 10c). The criterion set for the test at d = 2 before the runs was not met, because the errors came out larger than forecast; no version deviates from zero by more than 1.2 errors. The skewness and the powers are treated as independent, although a referee found correlations of -0.1 to -0.45 between them for the lowest modes.

**What a slow term would do to alpha.** Form (a) was repeated with a given term b k^q, the same b in both models, subtracted from ln P (`src/bslopetab.py`). alpha grows in proportion to b:

| d | exponent of the slow term | alpha for given b | change of -2 ln L for b = 0.05, 0.1, 0.2, 0.3 (w and the width of d_n fixed) | amplitude needed for the published value | amplitude at which alpha = 1/d | measured amplitude (skewness and powers) |
|---|---|---|---|---|---|---|
| 2 | 0.77 | 0.3865 + 0.027 b, error 0.0007 | +1.2, +4.3, +16.0, +35.1 | 0.3869(4): b = +0.014(32) | - | -0.033(32) |
| 3 | 0.63 | 0.3052 + 0.053 b, error 0.0009 | -1.4, -0.9, +5.7, +19.6 | 0.3135(15): b = +0.158(34) | - | +0.071(40) |
| 4 | 0.5 | 0.2458 + 0.082 b, error 0.0016 | -2.0, -3.1, -2.8, +0.9 | 0.2537(8): b = +0.097(22) | b = +0.051(19) | +0.113(53) |
| 5 | 0.5 | 0.2006 + 0.113 b, error 0.0040 | -0.1, -0.1, +0.1, +0.6 | 0.232(7): b = +0.277(71) | b = -0.006(35) | not measured |
| 6 | 0.5 | 0.1753 + 0.132 b, error 0.0091 | -0.0, -0.0, +0.0, +0.1 | 0.197(8): b = +0.164(92) | b = -0.065(69) | not measured |

(-2 ln L is the restricted likelihood; the exponent w and the width of the random mode term are kept at their values for b = 0. An earlier version of this column gave the change of chi^2 without fixing them. It fell by up to 12, but this was an artefact of the moving exponent and of the grid for the width; both referees of the full review found it.)

![alpha against the amplitude of the slow term](fig_bslope.png)

The powers alone do not decide between the cases. At d = 4, -2 ln L changes by -3.1 for b = 0.1 and by -2.8 for b = 0.2, which favours a slow term by almost 2 standard errors; at d = 5 and 6 it changes by less than 1 for b up to 0.3 (direct comparison below). So the answer for d = 4 and 5 rests on the size of b:

- *b = 0:* the published values are too high by 4.5 (d = 4) and 3.9 (d = 5) combined errors in form (a). If the amplitude of the k^(2 - 2 alpha) term is free and not limited by the prior of width 0.1, the distances are only 2.6 and 2.5. For other windows and, at d = 4, for all modes they are 1.7 to 2.8 (d = 4, k <= 0.5 to 0.8) and 2.4 to 3.0 (d = 5, k <= 0.5 to 1). In the smallest window at d = 4, k <= 0.4, the error is too large to say anything (0.3), and in the largest one, k <= 1, the distance is 4.1, but there chi^2 is bad for every form (appendix, section 6i). So a large part of the distance at d = 4 rests on the prior.
- *b = 0.1,* which the measurements at d = 3 and 4 allow: alpha(4) = 0.2542 +- 0.0016, the published value and 2.6 errors above 1/4, and alpha(5) = 0.2120 +- 0.0041, 2.9 errors above 1/5 and 2.5 combined errors below 0.232(7).
- The value 0.232(7) at d = 5 needs b = 0.277 +- 0.071. This is 2 to 4 times the central values measured at d = 3 and 4, but only 2.5 and 1.9 combined errors away from them, and the amplitude at d = 5 itself was not measured. So this does not exclude it. The needed amplitudes depend little on the slow exponent: 0.31 and 0.28 for k^0.35 and k^0.7 at d = 5, 0.10 and 0.11 at d = 4.

**How much form (b2) notices of such a term.** The fit with free slow amplitudes removes a slow term common to both models by itself only as far as the data determine it. The rest is covered by the prior, that is, by an assumption (`src/slowshare.py`; the term is added to the data and the shift of alpha is measured, so the sign is opposite to the table above):

| d | shift of alpha in form (a) | shift of alpha in form (b2) | part of the slow term that form (b2) removes |
|---|---|---|---|
| 2 | -0.027 b | -0.002 b | 94 % |
| 3 | -0.054 b | -0.003 b | 94 % |
| 4 | -0.084 b | -0.010 b | 88 % |
| 5 | -0.114 b | -0.067 b | 41 % |
| 6 | -0.132 b | -0.119 b | 10 % |

At d = 4 the data restrict b, at d = 5 only partly, and at d = 6 not at all: there the error of form (b2) is the assumed prior width 0.3 translated into alpha.

An estimate that transfers the measured correction curves from one dimension to another failed its test at d = 3 and is not used (appendix, section 9h).

**Direct comparison of the two explanations.** S1: the published alpha is right within its error, and both models contain one common slow term b k^q with free b. S2: there is no slow term, and alpha is free. The fast terms are those of form (a) with the two higher cubic terms (section 3). T is twice the logarithm of the ratio of the maximal likelihoods L(S2)/L(S1), so a positive value favours S2 (`src/s1s2.py`; q = 0.77, 0.63 and 0.5 for d = 2, 3 and 4 to 6). This is no Bayes factor: b has no prior in S1, so the large b that S1 needs at d = 5 costs nothing here. The last column says how far apart the two explanations are at all with sizes and errors like these:

| d | published alpha | alpha without slow term | b that the published alpha needs | T, the same w in both (1.1 to 1.7): k^w amplitude with prior 0.1; free | T, w = 2 - 2 alpha: prior 0.1; free | T, w free: prior 0.1; free | possible separation (standard errors) |
|---|---|---|---|---|---|---|---|
| 2 | 0.3869(4) | 0.3860 to 0.3862 | 0.01 to 0.09 | +0.3 to +0.8; -0.4 to +0.3 | +0.2; -0.4 | +0.4; -0.5 | 0.2 to 0.4 |
| 3 | 0.3135(15) | 0.3034 to 0.3038 | 0.17 to 0.27 | +2.4 to +8.5; -11.1 to -6.7 | -5.3; -18.2 | +3.0; -7.1 | 1.4 to 1.8 |
| 4 | 0.2537(8) | 0.2460 to 0.2480 | 0.11 | -5.8 to -1.3; -1.6 to -0.6 | -5.2; -2.4 | -2.6; -1.0 | 0.3 to 1.0 |
| 5 | 0.2320(70) | 0.2006 to 0.2038 | 0.25 to 0.33 | +0.9 to +1.1; +0.2 to +0.5 | +1.6; +1.3 | +1.0; +0.6 | 0.4 to 0.9 |
| 6 | 0.1970(80) | 0.1759 to 0.1998 | -0.10 to 0.18 | -0.5 to -0.4; 0.0 to 0.0 | -0.0; -0.0 | -0.5; -0.0 | 0.0 to 0.4 |

- **At d = 5 and 6 there is no preference** (T between +0.2 and +1.6, and between -0.5 and +0.0). **At d = 4 the data lean towards the published value with a slow term.** With the exponent w left free, T is -2.6 with the prior on the amplitude of the k^w term and -1.0 without it, that is, likelihood ratios of 4 and 2 (with all modes in the window -3.2 and -0.8, and -6.7 for w = 2 - 2 alpha with the prior). The whole range in the table is -5.8 to -0.6. Its largest values belong to fixed exponents w that fit worse (appendix, section 6i) and to w = 2 - 2 alpha with the prior, where T contains the same pull of w that is explained for d = 3 below. With L <= 96 T was between -0.6 and +0.5; the change came with the data at L = 128 (-6.3 to -0.7), and those at L = 192 changed little. This is weak evidence. Referee A of the full review found shifts of T by up to 2 when the correlations of the modes are treated differently, so values of |T| below about 2 mean nothing. And with these data the two explanations are at most 1.0 standard errors apart (last column), so |T| is expected to be below 1, with a scatter of up to about 2, whichever of them is right.
- **At d = 3 the answer depends on the amplitude of the k^w term, so the powers do not decide.** If this amplitude is free, the published value with a slow term is favoured for every w (T = -11.1 to -6.7). It then needs k^w amplitudes of -0.26 to -0.36, against -0.06 to +0.03 without a slow term, and the best fit is not the published value: it has alpha(3) = 0.327(8) with b = 0.60(19). With the prior of width 0.1 such amplitudes are costly, and "no slow term" is favoured for every w (T = +2.4 to +8.5). Whether the prior is right at d = 3 is not known: the slope dependence of the growth velocity supports it, but the fluctuations themselves also depend on the slope, and isotropic terms with amplitudes up to about 0.25 occur at d = 1 and 2, where alpha is known (appendix, sections 4a and 10b). The negative T for w = 2 - 2 alpha with the prior has another origin: the two explanations then use slightly different exponents (1.37 and 1.39), and the data pull w down to 1.15, below both. At d = 2, where alpha is known, the same pull exists and is wrong (free w = 1.03 +- 0.07 instead of 1.23). For k <= 0.5 and L >= 24, where a slow term should stand out most clearly, T is only between -0.3 and +0.7 (-1.2 to +3.6 if the smallest size is raised to 32 or 48; appendix, section 10b).

**Conclusion.** Form (a) assumes b = 0, and nothing measured here justifies this to the accuracy that is needed: even if b is zero, it would have to be known to about +-0.02 at d = 4 and +-0.06 at d = 5 to put the published values 3 combined errors away. **Therefore form (b2), which allows a slow term of either sign with a prior width of 0.3, is used for the conclusions, and form (a) is quoted as the value without a slow term.** The exponent 0.5 is close to the only theoretical estimate of the correction exponent that I found, 0.54 at d = 4 from the functional renormalization group (arXiv:1107.2289; 0.70 and 0.63 at d = 2 and 3). That approximation is rough: it gives alpha = 0.075 at d = 4 (appendix, section 4g). There is a theoretical argument for b = 0 as well, but it is weak. The models without evaporation are polymers at exactly zero temperature, and temperature is the only slow correction to the strong-coupling fixed point named in the literature I read (appendix, section 4e). A direct test whether evaporation acts like a temperature was undecided (appendix, section 10c).

## 5. Result for d = 4

Sizes: L = 24 to 192 (m = 1 up to L = 128). The published analysis used the widths of m = 1 for L <= 128 and three samples at L = 256. Here one of the two models reaches L = 192, the other one 128. The published runs contain more statistics for the width at equal size (appendix, section 6a). New are the observable, the low modes, for which the constant of the width plays no role, and a second model with the same limit but other corrections.

| form of the isotropic corrections | alpha(4) | (alpha - 1/4)/error | one-sided upper limit, 95 % | published 0.2537(8) is higher by |
|---|---|---|---|---|
| **(b2)** k^2, k^(2 - 2 alpha) and k^0.5 | 0.2568 +- 0.0064 | +1.1 | 0.267 | -0.5 errors |
| (b2), window k <= 0.6 | 0.2552 +- 0.0073 | +0.7 | 0.267 | -0.2 errors |
| (b2), window k <= 1.0 | 0.2559 +- 0.0056 | +1.1 | 0.265 | -0.4 errors |
| (b2), smallest size left out | 0.2550 +- 0.0066 | +0.8 | 0.266 | -0.2 errors |
| (b2), one smaller size added | 0.2573 +- 0.0062 | +1.2 | 0.268 | -0.6 errors |
| (b2), largest size left out | 0.2588 +- 0.0069 | +1.3 | 0.270 | -0.7 errors |
| (b2), slow amplitudes without prior | 0.2583 +- 0.0068 | +1.2 | 0.270 | -0.7 errors |
| (b2), one slow amplitude for both models, prior width 0.3 | 0.2567 +- 0.0065 | +1.0 | 0.267 | -0.5 errors |
| (b2), one slow amplitude for both models, prior width 0.1 | 0.2531 +- 0.0054 | +0.6 | 0.262 | 0.1 errors |
| (b2), k^(2 - 2 alpha) amplitude with prior width 0.3 in place of 0.1 | 0.2577 +- 0.0090 | +0.9 | 0.273 | -0.5 errors |
| (b2), k^(2 - 2 alpha) amplitude without prior | 0.2586 +- 0.0112 | +0.8 | 0.277 | -0.4 errors |
| (b2), both amplitudes without prior | 0.2743 +- 0.0180 | +1.4 | 0.304 | -1.1 errors |
| (b2), k^0.35 in place of k^0.5 | 0.2602 +- 0.0088 | +1.2 | 0.275 | -0.7 errors |
| (b2), k^0.7 in place of k^0.5 | 0.2533 +- 0.0046 | +0.7 | 0.261 | 0.1 errors |
| (b2), m = 1 alone | 0.2653 +- 0.0108 | +1.4 | 0.283 | -1.1 errors |
| (b2), m = 0 alone | 0.2541 +- 0.0079 | +0.5 | 0.267 | -0.1 errors |
| (b) k^2, k^(2 - 2 alpha) and k | 0.2502 +- 0.0031 | +0.1 | 0.255 | 1.1 errors |
| (a) k^2 and k^(2 - 2 alpha) | 0.2458 +- 0.0016 | -2.6 | 0.248 | 4.5 errors |
| (a), free amplitude of k^(2 - 2 alpha) | 0.2478 +- 0.0021 | -1.0 | 0.251 | 2.6 errors |

- **alpha(4) <= 1/4 is consistent with the data in every row.** No row gives alpha - 1/4 above 2 errors. All rows contain a k^2 term.
- *Close to the limit of the rule: all modes.* The fits take the modes with k <= 0.8 and |n|^2 <= 66 (section 3). With all 448 modes that have k <= 0.8 at two sizes, form (b2) lies 1.6 to 2.2 errors above 1/4 (2.0 to 3.1 before the runs with L = 192):

| modes, k <= 0.8 | form (b2) | errors above 1/4 | with two higher cubic terms | errors above 1/4 |
|---|---|---|---|---|
| 168 modes (used here) | 0.2568 +- 0.0064 | 1.1 | 0.2569 +- 0.0060 | 1.1 |
| all modes, same treatment of the correlations (fixed in advance; quoted errors too small) | 0.2604 +- 0.0061 | 1.7 | 0.2624 +- 0.0057 | 2.2 |
| all modes, correlations tied to averages over classes (errors right in synthetic data) | 0.2606 +- 0.0062 | 1.7 | 0.2594 +- 0.0058 | 1.6 |

  In the windows k <= 0.6 and k <= 0.5 all modes give 0.2540 +- 0.0072 and 0.2549 +- 0.0073, 0.6 and 0.7 errors above 1/4, the same as the limited selection. So the difference comes from modes with |n|^2 > 66 and k between 0.6 and 0.8. They fit less well: with the two higher cubic terms chi^2 per degree of freedom is 1.05 for the limited selection and 1.16 for all modes. In synthetic data, where the form is right, the two selections differ by 0.0022 (one standard deviation), in the real data by 0.0037. It is not known whether the form fails for these modes or whether this is a fluctuation (appendix, section 6c). I keep the limited selection, but the choice was made after the data had been seen. With all modes and L <= 128 the rule did not give "consistent". With L = 192 it does in three of the four variants, but only just; the fourth one, with 2.2 errors, belongs to the treatment whose quoted errors are too small. With |n|^2 <= 36 form (b2) gives 0.2545 +- 0.0067. (All numbers: appendix, section 6c.)
- *Variations beyond 2 errors.* Outside this table several variations with the modes of the main fits go beyond the limit of the rule, none of them beyond 3 errors if one thing is changed at a time:
  1. a slow term with a smaller exponent whose amplitude is taken from the skewness and the powers in the full likelihood (section 4): 0.2797 +- 0.0105 for k^0.2 (2.8 errors above 1/4) and 0.2633 +- 0.0063 for k^0.35 (2.1); the simpler calculation below gives 1.8 and 1.5 errors;
  2. form (a) with a slow term of the fixed size b = 0.1, which the measurements at d = 3 and 4 allow: 0.2542 +- 0.0016 (2.6);
  3. a prior of -0.2 +- 0.1, not 0 +- 0.1, for the amplitude of the k^(2 - 2 alpha) term in both models: 0.2653 +- 0.0065 (2.4). With this prior in one of the two models only, form (b2) lies 1.6 errors (m = 1) or 1.9 errors (m = 0) above 1/4. The data do not exclude such amplitudes: fitted without prior they are -0.02 +- 0.22 and -0.06 +- 0.22. At d = 1 and 2, where alpha is known, a negative amplitude of this size occurs in one of the two models, the restricted solid-on-solid model, but not in both (appendix, section 4a);
  4. k^0.35 in place of k^0.5 in form (b2), together with the exponent of the fast terms tied to alpha in the likelihood: 0.2664 +- 0.0081 (2.0; with k^0.5 1.7, section 9).

  Two changes at once can go further: all modes together with the prior of case 3 give 0.2694 +- 0.0063, 3.1 errors above 1/4 (chi^2 = 2656 for 2299 degrees of freedom). Other pairs were not calculated. All variations that lie 1.7 or more errors above 1/d are listed in the appendix, section 12.
- *Quality of the fits.* chi^2 is 1385 for 1211 degrees of freedom in form (b2) and 1397 in form (a), a probability of 0.00034 and 0.00015, and more than the 1.06 per degree of freedom found in synthetic data. With the two higher cubic terms it is 1277 (probability 0.09), and alpha is the same, 0.2569 +- 0.0060.
- The rows with one slow amplitude for both models and with another prior of the k^(2 - 2 alpha) term were added after the data (L <= 96) had been seen. Removing one of the two priors changes little. Without both the error grows to 0.018.
- **The published excess is neither confirmed nor excluded.** In form (b2) the data cannot tell 0.2500 from 0.2537: the error is 0.0064. The values 0.264(9) and 0.273(9), converted from growth exponents, are 0.7 and 1.5 combined errors higher.
- Without a slow term the value 0.2537(8) would be too high by 4.5 combined errors in form (a) and by 2.6 if the amplitude of the k^(2 - 2 alpha) term is free (1.7 to 2.8 for windows from k <= 0.5 to 0.8 and both selections of modes, but only 0.3 for k <= 0.4); the older value 0.245(1) agrees with both. This reading depends on an assumption that failed its test at d = 3.
- **The slow amplitude measured instead of limited by a prior.** The analysis of section 4, calibrated with evaporation at p- = 1/32, gives b = 0.074 +- 0.083 from the skewness alone and b = 0.113 +- 0.053 together with the powers, 0.9 and 2.1 standard errors from zero. The result is **alpha(4) = 0.2549 +- 0.0046**, +1.1 errors from 1/4; the published value differs from it by -0.3 combined errors (positive: the published value is higher). This replaces the prior of width 0.3 on the slow term by other assumptions: a fixed slow exponent, one common amplitude for both models, the prior of width 0.1 on the k^(2 - 2 alpha) term, and the slow amplitude -0.49 of the models with evaporation, which comes from the fit with narrow priors. (The fit contains the two higher cubic terms.) The slow exponent matters most: 0.2715 +- 0.0118 for k^0.2, 0.2597 +- 0.0066 for k^0.35, 0.2516 +- 0.0032 for k^0.7. These values hold for a fixed exponent of the fast terms. In the full likelihood, where this exponent follows alpha, they are 0.2797 +- 0.0105, 0.2633 +- 0.0063 and 0.2525 +- 0.0032 (0.2567 +- 0.0044 for k^0.5); the first two lie 2.8 and 2.1 errors above 1/4. The rate of evaporation used for the calibration and the prior of the fast term matter little (0.2575 +- 0.0057 with p- = 1/64 alone, 0.2546 +- 0.0052 without that prior). If the slow amplitude of the models with evaporation is taken from the fits with free fast terms (-0.68), the values are b = 0.103 +- 0.115 (skewness), b = 0.135 +- 0.061 (with the powers) and alpha(4) = 0.2566 +- 0.0052.

**Fits with only one correction power, without a separate k^2 term,** give 0.2519 +- 0.0004 for k^(2 - 2 alpha), 0.2647 +- 0.0005 for k^1.07 (the exponent published for the width at d = 5, arXiv:cond-mat/0105158; at d = 4 it is 1.11(9)) and 0.2484 +- 0.0006 for a free power 1.68 (k <= 0.8). They are not used, for three reasons:

1. *Their values depend on the window,* as the table shows, while form (a) does not move (`src/onepw.py`; all forms of a row with the same width of the random mode term; d = 2 and 3 in the appendix, section 6h; d = 5 and 6 below):

| d | window | form (a) | k^(2 - 2 alpha) alone; chi^2 minus that of (a) | k^1.07 alone; chi^2 minus that of (a) | one free power alone; chi^2 minus that of (a) | its exponent |
|---|---|---|---|---|---|---|
| 4 | k <= 0.8 | 0.2458(16) | 0.2519(4); +75 | 0.2647(5); +564 | 0.2484(6); +33 | 1.67(3) |
| 4 | k <= 0.6 | 0.2456(17) | 0.2483(7); +5 | 0.2561(9); +62 | 0.2461(11); -1 | 1.70(9) |
| 4 | k <= 0.5 | 0.2453(18) | 0.2471(9); +1 | 0.2527(12); +13 | 0.2454(16); -0 | 1.71(19) |

2. *They fit worse where they differ.* For k <= 0.8 their chi^2 is larger than that of form (a) by 75 (k^(2 - 2 alpha)), 564 (k^1.07) and 33 (free power), with one free parameter per model less. With two higher cubic terms the first and the last difference are 65 and 26.
   These fits have no k^4 term, while form (a) has one (prior width 0.05). With this term in addition k^(2 - 2 alpha) gives 0.2468 +- 0.0007 and the chi^2 of form (a), and k^1.07 gives 0.2524 +- 0.0009 with chi^2 larger by 29 (`src/onepw4.py`; appendix, section 6h). So the first one agrees with form (a) once it has this term.
3. *A term of order k^2 must be present,* because the lattice height differs from the scaling field by such a term (appendix, section 4b). At d = 2 its amplitude in form (a) is 0.07(2) for m = 1 and 0.15(2) for m = 0. At d = 4 form (a) gives -0.019 +- 0.055 (m = 1) and +0.057 +- 0.055 (m = 0), at d = 5 +0.097 +- 0.091 and +0.094 +- 0.089, so there the data alone do not prove it. At d = 2, where alpha is known, single powers are too high by 0.008 to 0.013 for k <= 0.8 and approach the right value when the window shrinks.

**Where the published value comes from.** The published analysis fits three moments of the height together, the second, third and fourth cumulant, each with the form A L^(n alpha)(1 + B L^(-omega)), n = 2, 3, 4. This form has no constant and one correction power; the fit has 8 parameters (alpha, omega and two amplitudes per moment). Its result is 0.2537(8) in the table of the paper; the text of the same paper gives 0.2532(5) with omega = 1.14(5) in the discussion of the local slopes, without saying why the two differ. Applied to my moments of the same model for L >= 8 this fit reproduces the published number, 0.2540(5), with chi^2 = 44.2 for 19 degrees of freedom. When a constant is added, this model alone gives 0.2547(33) for L >= 8 and 0.2569(60) for L >= 12. So these data do not show that a missing constant causes the excess, but with a constant the error grows from 0.0005 to 0.004 or 0.007. Both models together with a constant give 0.2515(23) for L >= 8 and 0.2514(41) for L >= 12, compatible with 1/4 and with 0.2537 (appendix, section 11a). The published error 0.0008 holds only within the assumed form. A mixture of update schemes is not the reason for the excess: the paper does not state the scheme for its small sizes, and random sites give a w_2 that is 1 % larger than updates of the even and odd sites in turn. But the published fit has the amplitude of the even/odd scheme at the small sizes too, and a mixture with random sites there would lower alpha by up to 0.004 or leave it unchanged, not raise it (appendix, section 11a).

## 6. Result for d = 5

Sizes: L = 16 to 64. The published value 0.232(7) rests on polymers with L <= 32. The widths behind 0.22(1) (arXiv:0907.3297) cover L = 8 to 64, so against that value the lattices here are not larger.

| form of the isotropic corrections | alpha(5) | (alpha - 1/5)/error | one-sided upper limit, 95 % | published 0.232(7) is higher by |
|---|---|---|---|---|
| **(b2)** k^2, k^(2 - 2 alpha) and k^0.5 | 0.2064 +- 0.0191 | +0.3 | 0.238 | 1.3 errors |
| (b2), window k <= 0.6 | 0.1988 +- 0.0209 | -0.1 | 0.233 | 1.5 errors |
| (b2), window k <= 1.0 | 0.2010 +- 0.0181 | +0.1 | 0.231 | 1.6 errors |
| (b2), smallest size left out | 0.1983 +- 0.0194 | -0.1 | 0.230 | 1.6 errors |
| (b2), one smaller size added | 0.2019 +- 0.0190 | +0.1 | 0.233 | 1.5 errors |
| (b2), largest size left out | 0.1938 +- 0.0217 | -0.3 | 0.229 | 1.7 errors |
| (b2), slow amplitudes without prior | 0.2137 +- 0.0294 | +0.5 | 0.262 | 0.6 errors |
| (b2), one slow amplitude for both models, prior width 0.3 | 0.2064 +- 0.0224 | +0.3 | 0.243 | 1.1 errors |
| (b2), one slow amplitude for both models, prior width 0.1 | 0.2020 +- 0.0113 | +0.2 | 0.221 | 2.2 errors |
| (b2), k^(2 - 2 alpha) amplitude with prior width 0.3 in place of 0.1 | 0.2059 +- 0.0192 | +0.3 | 0.238 | 1.3 errors |
| (b2), k^(2 - 2 alpha) amplitude without prior | 0.2050 +- 0.0197 | +0.3 | 0.237 | 1.3 errors |
| (b2), both amplitudes without prior | 0.2359 +- 0.0886 | +0.4 | 0.382 | -0.0 errors |
| (b2), k^0.35 in place of k^0.5 | 0.2051 +- 0.0197 | +0.3 | 0.237 | 1.3 errors |
| (b2), k^0.7 in place of k^0.5 | 0.2061 +- 0.0161 | +0.4 | 0.233 | 1.5 errors |
| (b2), m = 1 alone | 0.2075 +- 0.0278 | +0.3 | 0.253 | 0.8 errors |
| (b2), m = 0 alone | 0.2130 +- 0.0254 | +0.5 | 0.255 | 0.7 errors |
| (b) k^2, k^(2 - 2 alpha) and k | 0.2047 +- 0.0120 | +0.4 | 0.224 | 2.0 errors |
| (a) k^2 and k^(2 - 2 alpha) | 0.2006 +- 0.0040 | +0.2 | 0.207 | 3.9 errors |
| (a), free amplitude of k^(2 - 2 alpha) | 0.2035 +- 0.0088 | +0.4 | 0.218 | 2.5 errors |

- **alpha(5) <= 1/5 is consistent with the data in every row.** All rows contain a k^2 term. Without this term the picture changes (below).
- The rows with one slow amplitude for both models and with another prior of the k^(2 - 2 alpha) term were added after the data had been seen. If both amplitudes have no prior, the data hardly restrict alpha(5).
- **The published excess is neither confirmed nor excluded.** The value 0.232(7) is 1.3 combined errors higher in form (b2), 2.5 without a slow term but with a free k^(2 - 2 alpha) amplitude, and 3.9 in form (a). The value 0.225(8) from growth exponents is 0.9 and 2.7 combined errors higher.
- At d = 5 the width of the prior of the slow term matters, because the data alone fix its amplitude only to about 0.3: without prior the value is 0.214 +- 0.029. A measurement of the amplitude like the one at d = 4 was not possible, because the skewness data are too noisy. If the slow term at d = 5 is not larger than the ones measured at d = 2 to 4 (|b| of the order of 0.1; row with prior width 0.1), alpha(5) = 0.202 +- 0.011, and 0.232(7) is 2.2 combined errors higher (2.0 if the k^(2 - 2 alpha) amplitude has no prior).

**Fits with only one correction power, without a separate k^2 term, would change the conclusion.** In the window k <= 0.8 they give 0.2073 +- 0.0019 for k^(2 - 2 alpha), 0.2076 +- 0.0036 for a free power 1.57, and 0.2252 +- 0.0026 for k^1.07, the exponent published for the width of the restricted solid-on-solid model at d = 5 (arXiv:cond-mat/0105158). These values lie above 1/5 by 3.9, 2.1 and 9.7 of their errors, and the last one is close to the published 0.232(7). For the first two chi^2 is as good as in form (a); for k^1.07 it is larger by 17, with one free parameter per model less.

| d | window | form (a) | k^(2 - 2 alpha) alone; chi^2 minus that of (a) | k^1.07 alone; chi^2 minus that of (a) | one free power alone; chi^2 minus that of (a) | its exponent |
|---|---|---|---|---|---|---|
| 5 | k <= 1 | 0.1994(34) | 0.2124(12); +19 | 0.2365(18); +170 | 0.2067(19); +8 | 1.77(6) |
| 5 | k <= 0.8 | 0.2006(40) | 0.2073(19); -0 | 0.2252(26); +17 | 0.2076(36); -0 | 1.57(13) |
| 5 | k <= 0.65 | 0.1983(45) | 0.2024(29); +1 | 0.2146(40); +0 | 0.2090(77); -0 | 1.26(27) |
| 5 | k <= 0.5 | 0.1997(54) | 0.2036(58); +0 | 0.2123(80); +2 | 0.1989(76); -0 | 2.16(95) |

- For k^(2 - 2 alpha) and k^1.07 alpha falls when the window shrinks, and for k <= 0.5 the excess is 0.6 and 1.5 errors. The free power shows no clear trend, but its error grows quickly. Form (a) stays between 0.198 and 0.201. A form that is right for k -> 0 must not depend on the window.
- A k^2 term must be present (section 5).
- These fits have no k^4 term, while all other forms have one (prior width 0.05). With it k^(2 - 2 alpha) gives 0.2041 +- 0.0039 and k^1.07 gives 0.2131 +- 0.0055, 1.0 and 2.4 errors above 1/5, both with a chi^2 as good as in form (a) (k <= 0.8). For k <= 1 they lie 1.2 and 3.7 errors above, with a chi^2 that differs from that of form (a) by 2 or less (`src/onepw4.py`; appendix, section 6h). So the excess of the first one goes away with this term; that of k^1.07 stays above 2 errors, and the argument from chi^2 against it goes away as well.
- At d = 2 and 3 the same single powers fail (chi^2 larger by 500 to 3000 for k <= 0.8), and at d = 2 their alpha is too high by 0.008 to 0.013.

For these reasons the single powers are not used. **At d = 5 the data alone do not prove this choice:** for k <= 0.65 the power k^1.07 fits as well as form (a) and lies 3.7 errors above 1/5, and the k^2 amplitudes themselves are not significant (0.10(9) and 0.09(9) in form (a)).

**The published value.** Its analysis could be read only in the abstract, so its error could not be checked. A zero-temperature polymer with uniform disorder, simulated here for L <= 32, has a width that hardly grows, because 21.25 of w^2 = 26 to 27 is the variance of the last site energy. Two simple forms describe this width for L >= 12: a power law plus a constant gives alpha = 0.14(3), and a power law with one correction factor but no constant gives 0.01 or 0.50, two minima of equal quality (appendix, section 11c). A second polymer, whose site energy is the sum of two uniform numbers, gives 0.103 with a constant, 0.525 with a correction factor and 0.223 with both for L = 8 to 32, each with an acceptable chi^2. So for such polymers the sizes up to 32 do not determine alpha at the level of 0.03. The published polymer may be a different one, and its analysis may avoid this problem.

## 7. Result for d = 6

Sizes: L = 12 to 48 (m = 1 up to L = 32). The published value rests on polymers with L <= 32.

| form of the isotropic corrections | alpha(6) | (alpha - 1/6)/error | one-sided upper limit, 95 % | published 0.197(8) is higher by |
|---|---|---|---|---|
| **(b2)** k^2, k^(2 - 2 alpha) and k^0.5 | 0.1767 +- 0.0284 | +0.4 | 0.223 | 0.7 errors |
| (b2), window k <= 0.6 | 0.1732 +- 0.0296 | +0.2 | 0.222 | 0.8 errors |
| (b2), window k <= 1.0 | 0.1774 +- 0.0271 | +0.4 | 0.222 | 0.7 errors |
| (b2), smallest size left out | 0.1671 +- 0.0282 | +0.0 | 0.213 | 1.0 errors |
| (b2), one smaller size added | 0.1734 +- 0.0285 | +0.2 | 0.220 | 0.8 errors |
| (b2), largest size left out | 0.1859 +- 0.0311 | +0.6 | 0.237 | 0.3 errors |
| (b2), slow amplitudes without prior | 0.1876 +- 0.0843 | +0.2 | 0.326 | 0.1 errors |
| (b2), one slow amplitude for both models, prior width 0.3 | 0.1771 +- 0.0368 | +0.3 | 0.238 | 0.5 errors |
| (b2), one slow amplitude for both models, prior width 0.1 | 0.1755 +- 0.0159 | +0.6 | 0.202 | 1.2 errors |
| (b2), k^(2 - 2 alpha) amplitude with prior width 0.3 in place of 0.1 | 0.1772 +- 0.0290 | +0.4 | 0.225 | 0.7 errors |
| (b2), k^(2 - 2 alpha) amplitude without prior | 0.1817 +- 0.0347 | +0.4 | 0.239 | 0.4 errors |
| (b2), both amplitudes without prior | no result (-0.1 +- 0.4) | - | - | - |
| (b2), k^0.35 in place of k^0.5 | 0.1761 +- 0.0254 | +0.4 | 0.218 | 0.8 errors |
| (b2), k^0.7 in place of k^0.5 | 0.1774 +- 0.0283 | +0.4 | 0.224 | 0.7 errors |
| (b2), m = 1 alone | 0.1762 +- 0.0432 | +0.2 | 0.247 | 0.5 errors |
| (b2), m = 0 alone | 0.1752 +- 0.0374 | +0.2 | 0.237 | 0.6 errors |
| (b) k^2, k^(2 - 2 alpha) and k | 0.1777 +- 0.0245 | +0.5 | 0.218 | 0.8 errors |
| (a) k^2 and k^(2 - 2 alpha) | 0.1753 +- 0.0091 | +0.9 | 0.190 | 1.8 errors |
| (a), free amplitude of k^(2 - 2 alpha) | 0.1815 +- 0.0274 | +0.5 | 0.227 | 0.6 errors |

The fit forms, the window, the priors and the variations were fixed before any run at d = 6 had ended (`plan.md`), with three exceptions: the row with one slow amplitude for both models and prior width 0.1 and the two rows with another prior of the k^(2 - 2 alpha) amplitude were added after the data with L <= 24, and for m = 0 those with L = 32, had been seen (the runs with L = 48 started later).

- **alpha(6) <= 1/6 is consistent with the data in every row**: the excess is at most 0.9 errors, in form (a). Among the further variations of form (a) in the appendix (section 8c) the largest excess is 1.8 errors, 0.1767 +- 0.0055 with the k^2 term as the only isotropic correction and only the simplest cubic one (k <= 0.8). For k <= 1.0 this simplest form lies 3.0 errors above 1/6, 0.1748 +- 0.0027; but there the second cubic term is needed (chi^2 falls from 189 to 173 for 165 degrees of freedom), and with it the value is 0.1700 +- 0.0030, 1.1 errors above (`src/k2simple.py`). With a slow term of the fixed size b = 0.1 form (a) would lie 2.4 errors above 1/6. All variations at least 1.7 errors above 1/6 are listed in the appendix, section 12. The central values of the forms (a) and (b2) lie above 1/6. Read as a probability, alpha > 1/6 has 0.64 in form (b2) and 0.83 in form (a).
- **The published excess is neither confirmed nor excluded.** The value 0.197(8) is 0.7 combined errors higher in form (b2) and 1.8 in form (a). It needs b = 0.16 +- 0.09, less than two errors from zero, so the data do not exclude it even without a slow term. If it were exactly right, the rule of section 3 would still say "consistent" in form (b2), with a probability of 0.82 on average over the prior of the slow term, and of 1.00 for the amplitude that these data then require.
- **The error of form (b2) is the assumed prior.** The data contain practically no information on the slow term: the fit removes only 10 % of such a term by itself (section 4). The prior width 0.3 translated into alpha is 0.028, practically the whole error of form (b2); without a slow term, in form (a), the error is 0.009. Without the prior on b the error is 0.08, without the one on the k^(2 - 2 alpha) amplitude 0.035, and without both there is no result.
- **Dependence on the largest size.** With L <= 24 form (a) gives 0.159 +- 0.020 and form (b2) 0.158 +- 0.036. The runs with L = 32 raised both by 0.028, which is 1.8 and 1.6 times the standard error of such a change (appendix, section 12). The runs with L = 48 (m = 0 only) changed them by -0.012 and -0.009, -1.4 and -0.7 times this standard error. So no trend with the size is visible; form (a) gives 0.159, 0.187 and 0.175 one after the other.
- The slow amplitude was not measured at d = 6, and the validation of section 4 applies here as well: form (a) is right only without a slow correction. The relative errors of the lowest modes (|n| = 1) at L = 32 and 48 are above 5 %, and by the rule of the fit these points are left out.

**Fits with only one correction power, without a separate k^2 term,** give 0.182 +- 0.006 for k^(2 - 2 alpha), 0.174 +- 0.005 for k^2 and 0.207 +- 0.009 for k^1.07 (k <= 0.8), that is 2.6, 1.4 and 4.7 errors above 1/6. A free power is only weakly determined by the data: between the exponents 0.5 and 2.5 alpha goes from 0.2857(169) to 0.1659(44); k^0.5 alone is disfavoured (-2 ln L higher by 6.5), and the exponents 1 to 2.5 differ by at most 2.2 (`src/powprof.py`). Two ways to quote one number give 0.175 +- 0.012 (minimum of chi^2 for one fixed width of d_n) and 0.190 +- 0.023 (average over the likelihood; appendix, section 8d). The single powers are not used, for the reasons given in section 5. The data at d = 6 cannot justify this choice by themselves. For k <= 0.8 chi^2 is nearly the same; for k <= 1.0 k^1.07 alone is worse by 13, but with the k^4 term of the other forms only by 3. With this k^4 term the two slower powers lie 1.4 and 1.9 errors above 1/6 for k <= 0.8, but 2.6 and 3.5 for k <= 1.0, with a chi^2 that is higher than that of form (a) by 1 and 3 (`tables/onepw4.txt`). The table contains the fits without the k^4 term:

| d | window | form (a) | k^(2 - 2 alpha) alone; chi^2 minus that of (a) | k^1.07 alone; chi^2 minus that of (a) | one free power alone; chi^2 minus that of (a) | its exponent |
|---|---|---|---|---|---|---|
| 6 | k <= 1 | 0.1789(74) | 0.1814(35); +2 | 0.2139(50); +13 | 0.1826(76); +1 | 1.61(17) |
| 6 | k <= 0.8 | 0.1753(91) | 0.1824(60); +0 | 0.2068(85); +4 | 0.1748(117); +0 | 1.95(51) |
| 6 | k <= 0.65 | 0.1728(111) | 0.1769(115); -0 | 0.1922(166); -0 | 0.1848(354); -0 | 1.29(116) |

**The published value.** Like the one at d = 5 it comes from a zero-temperature polymer on L <= 32, and its analysis could be read only in the abstract. Two polymers of this kind were simulated at d = 6 for L = 8 to 24. Their w^2 grows by only 1.0 % and 7.7 %, because most of it is the variance of the last site energy, and simple forms that describe it give values of alpha from 0 to 0.5, depending on the form (appendix, section 11c). So for these polymers the width at such sizes does not determine alpha(6). The published polymer may be a different one.

## 8. Checks of the simulations and of the fit

| check | result |
|---|---|
| bit-sliced program against a plain integer program, d = 4, 5, 6 | all moments and mode powers agree within 0.3 to 1 standard errors |
| the referee's own program driven by the same random bits | identical in 14 cases |
| growth rules against the zero-temperature polymer recursion, event by event | 45 000 events (own check) and 228 842 events (referee), no deviation |
| lattice splits of all large runs against validated splits at full size | largest deviation 2.5 standard errors among about 45 numbers per case. Referee A of the full review compared the split used at d = 6 with another one in the stationary state (L = 16): the powers of all 32 orbits agree within 0.02(15) % and -0.03(19) % |
| published widths, d = 4, m = 1, L = 8 to 64 | ratio to the published fit 1.0023(2) to 0.9998(48) |
| synthetic data with the design of the real data and known alpha (appendix, section 12) | form (a): bias below 0.0003 and the right error without a slow term; error too small if a slow term exists. Form (b2): error right or slightly too large if the slow amplitudes are of the size that the prior allows (at d = 4 and 5 62 to 85 % of the data sets lie within 1 error and 89 to 99 % within 2; at d = 6 61 to 98 % and 86 to 100 %). **It fails if the slow term is as large as in the models with evaporation:** then only 13 % (d = 4), 39 % (d = 5) and 39 % (d = 6) of the data sets lie within 1 error, 53 %, 88 % and 97 % within 2. For a slow term k^0.5 of amplitude +0.3 in both models at d = 5, which is what 0.232(7) needs, form (b2) returns values that are wrong by -0.019 (54 % within 1 error, 94 % within 2); at d = 6 the same term would make them wrong by -0.034 (32 % and 97 %) |
| fits of the smaller sizes forecast the low modes at the largest size (`src/predtest.py`; z = (measured - forecast)/error for the direction average, m = 1 / m = 0) | d = 4, L = 96 (forecast written down before the complete runs were analysed): form (a) -0.6 / -0.7, form (b2) -0.9 / -0.9; k^(2 - 2 alpha) alone -3.5 / -2.8, k^1.07 alone -7.8 / -2.1. All 144 modes: chi^2 = 136 for (a) and 136 for (b2). The published exponent with a common slow term forecasts equally well (137). d = 4, L = 128 (the forecast of the effective exponents was saved before the runs started, 0.2428(9) and 0.2347(8) in form (a), measured 0.2434(16) and 0.2360(11); the z values were calculated afterwards from the same fits): (a) +0.6 / +1.0, (b2) +0.2 / +0.8; k^(2 - 2 alpha) alone -2.4 / -1.7, k^1.07 alone -7.6 / -1.6; all 336 values: chi^2 = 416 for (a) and 412 for (b2) (appendix, section 6f; in synthetic data of a referee 4 % of the sets reach such a value, because errors and correlations come from about 155 blocks). d = 4, L = 192, m = 0 (forecast of the effective exponent between L = 96 and 192 saved before the runs started: 0.2394(12) in form (a), 0.2398(20) in form (b2); measured 0.2398(36)): (a) -0.5, (b2) -0.9, k^(2 - 2 alpha) alone -1.7, k^1.07 alone -2.5 with the fits of L <= 128, and -0.0, -0.1, -2.0 and -2.8 with those of L <= 96, which are behind the saved forecast; chi^2 = 194 for 167 values in form (a), errors from only 32 blocks. d = 6, L = 32 (forecast written down before the runs): form (a) +0.7 / +1.0; d = 6, L = 48, m = 0 (forecast of the effective exponent between L = 32 and 48 saved before the runs started: 0.1560(60) in form (a), 0.1554(64) in form (b2); measured 0.1434(63)): form (a) -1.4, (b2) -1.3, chi^2 = 12 for 13 values. At d = 6 all forms forecast nearly the same. d = 5, L = 64 was no forecast, because data with L = 64 had been seen before: -1.2 / -0.3, chi^2 = 74 for 55 modes (probability 0.05 when the uncertainty of errors from only 32 blocks for m = 1 is included; the excess lies in this model and is nearly the same for all correction forms) |
| start-up phase and block length at d = 6 (Referee A of the full review) | dropping 5 or 10 L^z more at the start changes alpha(6) by at most 0.002; so do blocks of 20 L^z in place of 5 (L <= 32; other treatments of the runs with L = 48 change it by up to 0.004 in form (b2) and 0.005 in form (a), appendix, section 12). The first and the second half of the runs differ more than expected (chi^2 = 19.9 for 8 sets, p = 0.01), but with both signs, and alpha from the two halves agrees |
| exponent w of the fast terms left free instead of w = 2 - 2 alpha (table in the appendix, section 12) | alpha(4) = 0.2462 +- 0.0019 (a), 0.2556 +- 0.0067 (b2); alpha(5) = 0.2007 +- 0.0052 (a), 0.2053 +- 0.0191 (b2); alpha(6) = 0.175 +- 0.009 (a), 0.176 +- 0.029 (b2): practically the same alpha. The free w is 1.38 +- 0.05 at d = 4 (expected 1.51) and 1.36 +- 0.20 at d = 5 (1.60), so 2.7 and 1.2 errors too low. At d = 3, with two higher cubic terms, it is 1.15 +- 0.03 (expected 1.39): the relation w = 2 - 2 alpha is not confirmed, and alpha changes little (appendix, section 12) |
| start-up phase, block length, seeds, aliasing of block averages | corrected or shown to be negligible (appendix, section 12) |
| independent simulator against the bit-sliced program, d = 5 and 6 | d = 5, L = 12 and 16, 19 mode powers with their correlations: p = 0.85, 0.10 (m = 0), 0.51, 0.08 (m = 1); d = 6, L = 12, 12 mode powers: p = 0.65 (m = 0), 0.61 (m = 1). At d = 5 the short-wave part of the width agrees within 0.04 % |

Five reviews by separate AI agents of the same model family (subagents of the run, each with a fresh context; not independent) checked code, fits and wording, the fifth one with two referees for the complete text. A sixth, shorter one checked the data with L = 128 at d = 4 and the changes made after the fifth, and a seventh, in two parts, those with L = 192 at d = 4 and L = 48 at d = 6 and the later changes (`reviews/`). The sixth and the seventh found that the text named too few of the variations beyond 2 errors; the list in the appendix, section 12, is now made by a program. The seventh kept the claim at d = 6 at "none yet". Most reports contain fits with programs that the referees wrote themselves. Their values of alpha(5) and alpha(4), and in single reports of alpha(2), alpha(3) and alpha(6), agree with those given here for the same data, in the forms (a) and (b2) within about 0.002. The reviews found, among other things, an error in the likelihood of `src/rhojoint.py` (the value with the measured slow amplitude at d = 4 was 0.2511(62) before the correction), a misleading column in the table of section 4, and several statements that were too strong or wrong. All errors found were corrected and are listed in `log.md`.

## 9. What is proved, supported and assumed

**Proved:** only elementary statements, namely that the growth models without evaporation are exact zero-temperature polymers (appendix, section 4e). The bound alpha(d) <= 1/d is neither proved nor disproved here.

**Supported by simulations,** within form (b2): the data are consistent with alpha(d) <= 1/d and also with values up to 0.267 (d = 4), 0.238 (d = 5) and 0.223 (d = 6), the one-sided 95 % upper limits. At d = 6 this only repeats the prior on the slow term. They neither confirm nor exclude the published excesses. At d = 6 the published value lies 0.7 (form (b2)) and 1.8 (form (a)) combined errors higher, so neither of these two forms excludes it. At d = 4 and 5 the published values would be excluded (by 4.5 and 3.9 combined errors) only under two assumptions together, which make up form (a): no isotropic correction slower than k^(2 - 2 alpha), and an amplitude of the k^(2 - 2 alpha) term of the order of 0.1 or less. Form (a) failed its test at d = 3. With the first assumption alone the distances are 2.6 (1.7 to 2.8 for windows from k <= 0.5 to 0.8 and both selections of modes) and 2.5 errors (2.4 to 3.0). **At d = 4 the verdict "consistent" is not far from its limit of 2 errors:** form (b2) lies 1.1 errors above 1/4 in the main fit, 1.6 to 2.2 if all modes in the window are used (1.6 to 1.7 in the variant whose errors are right in synthetic data; section 5), and 1.7 if the exponent w is tied to alpha inside the likelihood. Several variations go beyond 2 errors, up to 2.8 with one change at a time and 3.1 with two (point 1 of the statement; complete list in the appendix, section 12).

**Not established:** a slow correction in this class. Models with weak evaporation favour it by 3 to 4 standard errors at d = 3 and by 0 to 3 at d = 4, but a different effective exponent of these models fits as well, at d = 3 and 4 they are not far from a transition to a smooth phase, and at d = 2 the preference is as strong although the first of the two reference values needs no slow term. In the main analysis of the models without evaporation the strongest sign of one is at d = 4: 2.1 standard errors from the skewness and the powers together. Variations give more: 2.1 to 2.5 from the powers with all modes at d = 4, and up to 3.6 at d = 3.

**Relation to the posing paper.** arXiv:2611.26166 sets two readings against each other: either the estimates for d >= 5 have not reached the asymptotic regime, or they are right and the upper bound fails. It proposes larger lattices at d = 5 (L > 80), because corrections that fall roughly as 1/L should then show whether the excess shrinks. This work went to L = 64 at d = 5, and its result bears on this proposal in two ways:

- In this observable there is no excess at the sizes reached that could shrink. The local exponents of the low modes, averaged over directions, lie below 1/5 (one group of modes with a large error lies 0.2 errors above it) and rise towards it with L (section 3). The excess would have to come from a rise that goes on beyond the largest size.
- A larger size alone will hardly decide. With a slow correction allowed, the error of alpha(5) comes from this correction and not from the statistics. Runs with L = 96 for both models, as accurate as those with L = 64 here, would take about 33 hours on this machine and would reduce the error only from 0.019 to about 0.013 (forecast with `src/fcjoint.py`), so that 1/5 and 0.232 would lie 2.4 errors apart. What is missing is a bound on the amplitude b.

So neither reading is established. The formula alpha = 7/(4d + 10) (arXiv:2212.03847), which describes the second one (the posing paper applies this reading only above four dimensions), gives 0.269, 0.233 and 0.206 for d = 4, 5 and 6. It lies 1.9, 1.4 and 1.0 errors above form (b2), and 15, 8 and 3.4 errors above form (a).

**Assumed:**

1. All models without evaporation belong to one universality class with one exponent alpha(d), and the sizes used are in its scaling regime.
2. The isotropic corrections are described by k^2, k^4, a k^(2 - 2 alpha) term with a prior of width 0.1 on its amplitude (the derivation of this width is incomplete, section 3; with width 0.3 form (b2) gives 0.2577 +- 0.0090 at d = 4 and 0.2059 +- 0.0192 at d = 5, without prior 0.2586 +- 0.0112 and 0.2050 +- 0.0197 (at d = 6 without prior 0.182 +- 0.035); if both amplitudes were -0.2 +- 0.1 instead of 0 +- 0.1, the values of form (b2) would be 0.2653 +- 0.0065 and 0.2094 +- 0.0191, and 0.170 +- 0.028 at d = 6, while those of form (a) would change by -0.003, -0.006 and -0.009 at d = 4, 5 and 6; the value at d = 4 is 2.4 errors above 1/4; with -0.2 +- 0.1 in one model only it is 1.6 or 1.9 errors above) and one slow term with an exponent between about 0.35 and 1 and an amplitude of the order of 0.3 or less. The width 0.3 of the prior is a choice. It is about the size of the slow terms that the models with evaporation need with the priors of form (a) (0.2 to 0.35 at d = 3, for p- = 1/64 at d = 4, and at d = 5). For p- = 1/32 at d = 4 they need more (0.47 and 0.51, and 0.7 to 0.8 with an exponent of 0.2). At d = 4 the width hardly matters (without prior: 0.258 +- 0.007), at d = 5 it does (without prior: 0.214 +- 0.029), and at d = 6 the prior is all that is known about the slow term (without it: 0.19 +- 0.08).
3. No correction with a still smaller exponent and no crossover at much larger sizes. No finite-size study can exclude these.

**Further limitations:**

- The use of (b2) as the main form was decided after the data up to L = 96 (d = 4) and L = 64 (d = 5) had been seen, because form (a) had failed at d = 3.
- All conclusions rest on fits with a k^2 term. At d = 5 the data alone do not exclude a single correction power, which would give a value above 1/5 (by 3.9 errors for k^(2 - 2 alpha), or 1.0 if the k^4 term of the other forms is added, and by 9.7 or 2.4 for k^1.07; section 6). The same holds at d = 6 (section 7). Form (a) was fixed before the runs at the large sizes; at d = 5 it was chosen after data with L <= 32 had been seen.
- The exponent w = 2 - 2 alpha of the fast terms is taken at the fitted alpha. If it is tied to alpha inside the likelihood instead, form (b2) gives 0.2606 +- 0.0061 at d = 4 (0.2604 +- 0.0058 with two higher cubic terms; 1.7 and 1.8 errors above 1/4) and 0.2098 +- 0.0187 at d = 5; the fourth referee obtained 0.2516(85) (with L <= 96) and 0.2107(184). The shift of up to 0.6 errors comes from the exponent of the cubic term. At d = 2, where alpha is known, that exponent comes out wrong when it is measured in the same way (1.03 +- 0.07 instead of 1.23), so its information is not used here. The tied fit itself gives the right alpha at d = 2, 0.3873 +- 0.0029, and at d = 3 (0.3114 +- 0.0037, or 0.3150 +- 0.0038 with the higher cubic terms), so the tests of section 4 do not refute it. The conclusions are the same with the tied values: the upper limits are 0.271 (d = 4) and 0.241 (d = 5).
- At d = 5 parallel runs scatter more in the lowest modes than the errors from blocks inside the runs allow: the variance is 1.67 times (|n|^2 = 1) and 1.58 times (|n|^2 = 2) the expected one, p = 0.017 and 0.021. So these errors are probably too small by 20 to 30 %. The short blocks of 5 L^z at the largest size explain only a part of it (factor 1.151 and 1.028 in the variance); the rest is a fluctuation or not understood. Errors 1.3 times as large give alpha(5) = 0.2083(196) in form (b2), and the conclusions stay the same. At d = 4 and 6 the same ratios are 1.18, 1.08 and 0.88, 0.99, no significant excess, and on average over all modes of the fits the errors are right within a few percent at d = 4, 5 and 6 (appendix, section 12).
- The confidence levels assume Gaussian errors. The systematic part comes from a choice of forms, not from repeated sampling.
- The paper behind 0.232(7) and 0.197(8) could be read only in its abstract; sizes and values are quoted from arXiv:2611.26166. The 1993 values are quoted from arXiv:0907.3297.
- **What a decision would need.** At d = 4 the distance between 0.2537 and 1/4 is 0.0037. With the slow term free, the error must fall below about 0.0015. It is 0.0064 now, with L <= 192 (m = 1 up to L = 128). At d = 5 the powers would be sufficient if the slow amplitude were known from elsewhere: with b known to +-0.07 the error of alpha(5) would be 0.009 (`src/fcjoint.py`), and 1/5 and 0.232 would lie 3.6 errors apart. At d = 6 the published value lies 0.030 above 1/6. Without a slow term the error of alpha is now 0.009, so that 0.197 lies 3.3 of these errors above 1/6 (2.5 if the published error is included); with it the error is 0.028, because the data say nearly nothing about b. More runs at the same sizes do not help: the last referee estimates that L = 48 for both models and runs 16 times as long would still leave an error of 0.021, but a common b known to +-0.07 would reduce it to 0.013 (`reviews/review_delta2b.md`). An indirect way leads over d = 3, where the two explanations of section 4 differ by about 0.008 in alpha: a value of alpha(3) with an error of 0.002 or less that does not rest on an assumed form of the corrections would show whether these models contain a slow term there. At d = 5 the skewness does not give b with the accuracy of +-0.07 named above: its forecast error is 0.17 even with additional runs with weak evaporation and nine times the present data at L <= 32 (`src/skewfc2.py`; a repetition by the last referee, with own assumptions, gave 0.12 to 0.17).

## 10. Reproduction

```
python3 src/headline.py 5 1,0 16 0.8     # alpha(5) for all forms of the corrections (d = 4: '4 1,0 24', d = 6: '6 1,0 12')
python3 src/stepR.py 4                   # slow term from the skewness, all variations (d = 2, 3, 4), about one minute
python3 src/slowev.py                    # how much a slow term improves the ratio of the powers with and without evaporation
python3 src/evtab.py 4                   # alpha of the models with evaporation in all forms
python3 src/onepw.py 5 1,0 16 1.0,.8,.65,.5   # single correction powers in shrinking windows
python3 src/bslopetab.py                 # alpha as a function of a given slow amplitude
python3 src/shelltab.py                  # ratio of the powers with and without evaporation (table and figure)
python3 src/tables.py 'REGEX'            # any table of the appendix (commands: solution/tables/spec.txt)
python3 src/build_solution.py            # numbers and tables -> solution.md, appendix.md, README.md, status.json
```

`code/` contains all programs, `data/red/` the block means of all runs, `tables/` the unedited outputs. The simulations need AVX-512 and are compiled with `src/build3.sh`; the run commands with seeds are in `data/jobs.txt`. More in the appendix, section 14.
