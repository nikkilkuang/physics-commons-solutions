# Transfer-matrix test of Ashkin–Teller criticality for monomer-doped aligning dimers (PC-013158)

**Claim type: partial result (numerical evidence, no proof).** Labels used below: **[P]** proved or exact, **[N]** numerically supported with a stated error, **[C]** assumed or conjectured.

All tables with fit results are generated from the stored fits by `code/build_solution.py`; long tables are in `tables.md` (T1–T24).

## 1. Question and answer

Square lattice, hard-core dimers, fugacity ξ for uncovered sites, energy −1 for every elementary square with two parallel dimers:

  Z = Σ ξ^{#monomers} W^{#squares with two parallel dimers}, W = e^{1/T}.

T_c(ξ) is the continuous transition between the columnar crystal and the monomer–dimer fluid, from the close-packed Kosterlitz–Thouless (KT) point ξ = 0 to the end point ξ*.
The question is whether all of it lies on the Ashkin–Teller (AT) critical line. With x_σ, x_p, x_t, x_plaq the scaling dimensions of the columnar order parameter, of the polarization (horizontal minus vertical dimers),
of the thermal operator and of the momentum-(π,π) operator, and c the central charge, this means

  (A) x_σ = 1/8, (B) x_t = 4x_p, (C) 4x_p·x_plaq = 1, (D) c = 1.

**Method.** Exact leading eigenvalues of the transfer matrix on infinite cylinders in two geometries (rows along a lattice axis, circumference ℓ = L ≤ 24; rows along the diagonal, N ≤ 22 sites, ℓ = N√2 ≤ 31.1)
at T_c(ξ) for 20 fugacities 0.001 ≤ ξ ≤ 3.5, conformal finite-size scaling, extrapolation ℓ → ∞. The diagonal cylinders are used with even N and with odd N ≤ 21. For odd N the columnar order changes sign around the cylinder, and the spectrum contains a *partner* of each of the levels x_p, x_t, x_plaq:
same dimension on the AT line, but opposite sign of the most important corrections to scaling (Section 2.2). No Monte Carlo and no corner transfer matrix are used. T_c is a parameter of the fits.

**Result [N].** At the 19 fugacities 0.001 ≤ ξ ≤ 3.4 and at ξ = 3.5, which lies slightly beyond the end point if the AT description holds, the data are compatible with (A)–(D). How precisely the relations are tested depends on how much is assumed about the corrections to scaling, so three levels of input are given:

1. *exponents only*: a free amplitude for every correction exponent, level and geometry (odd N counts as a third geometry); the exponents are those of the AT line, their amplitudes are unknown. In addition the two irrelevant operators that exist in every conformal field theory on a square lattice, T T̄ and T²+T̄², with one free coupling each (Section 3);
2. *low-parameter fits*: corrections computed from conformal perturbation theory around the AT line; true least squares, no priors, 32–48 parameters (couplings, T_c, x_p, four free deviations from (A)–(D), and the lowest-order amplitudes that are not computed); error from the scatter of the residuals and from the spread between the versions of the fit (Section 5.2);
3. *reference fits*: as 2, plus every omitted higher-order term with a free amplitude of natural size (Section 5.1).

**What is measured.** At level 1 x_p and x_t are extrapolated to ℓ → ∞ separately, with powers of ℓ. At levels 2 and 3 they are not: x_t(ℓ) is described by 4x_p(ℓ) of the AT flow, the computed corrections and a constant offset δ_t, and x_t/4x_p stands for 1 + δ_t/4x_p(∞), where x_p(∞) is the end of the AT flow. (A), (C) and (D) are tested in the same way with constants δ_σ, δ_plaq, δ_c (Section 5). These levels therefore test whether there is an offset that does not depend on the size for 16 ≤ ℓ ≤ 31, if x_p(ℓ) follows the AT flow. They do not test this flow beyond ℓ = 31. Between ℓ = 31 and ∞ the flow still changes x_p by 14, 10, 5.8, 2.7, 1.0 % at ξ = 0.001, 0.005, 0.02, 0.05, 0.1, by at most 0.4 % for 0.15 ≤ ξ ≤ 2.6 and by 0.3, 0.4, 0.7 % at ξ = 3, 3.2, 3.4; this part is taken from the theory.

**A further assumption enters all three levels: a level and its partner have the same dimension** (level 1), or the same deviation from the AT value (levels 2 and 3: x_t and its partner share δ_t, x_plaq and its partner share δ_plaq, and the partner of x_p has dimension x_p). This is a property of the AT line, not an independent fact. The results are therefore also given without it, i.e. with a dimension or deviation of its own for every partner level. Error of x_t/4x_p:

| input | equal dimensions of level and partner: 0.1 ≤ ξ ≤ 1.8 | 3.0 ≤ ξ ≤ 3.4 | not assumed: 0.1 ≤ ξ ≤ 1.8 | 3.0 ≤ ξ ≤ 3.4 | ratio of pair means: 0.15 ≤ ξ ≤ 1.8 | 3.0 ≤ ξ ≤ 3.4 |
|---|---|---|---|---|---|---|
| 1: exponents only | 0.08–0.8 % | 7 % at ξ = 3 (no useful result at ξ = 3.2, 3.4) | 0.09–1.3 % | 7 % at ξ = 3 (no useful result at ξ = 3.2, 3.4) | 0.08–1.0 % | 8 % at ξ = 3 (no useful result at ξ = 3.2, 3.4) |
| 2: computed corrections, no priors | 0.003–0.04 % | 0.3–0.4 % | 0.03–0.1 % | 1.0–2.8 % | 0.001–0.04 % | 0.3–0.5 % |
| 3: with omitted terms of natural size | 0.001–0.02 % | 0.1–0.2 % | 0.004–0.06 % | 0.4–0.6 % | 0.001–0.02 % | 0.1–0.2 % |

The last two columns are the errors of (x_t+x̃_t)/4(x_p+x̃_p), x̃ = partner level. This ratio is 1 on the AT line. It does not need equal dimensions of level and partner; levels 2 and 3 still use the AT form of the splitting between the two, which matters for ξ ≥ 3 (Section 5.6). For 0.1 ≤ ξ ≤ 1.8 the largest deviations of x_t/4x_p from 1 are 2.8 errors at level 1 (ξ = 0.3, on the side where powers alone are a poor description of the corrections), 1.7 at level 2 (ξ = 0.6) and 0.6 at level 3 (ξ = 0.15). Near the Potts end the statement is weaker for a second reason: the relations pass, with one prior widened, also at ξ = 4.0, beyond the end point, so that agreement there does not show that the points are critical (“Potts end” and “Beyond the end point” below).

All results with the assumption:

| ξ | (1) x_σ | (1) x_σ′ | (1) x_t/4x_p | (1) c | (2) x_σ | (2) x_t/4x_p | (2) c | (3) x_σ | (3) x_t/4x_p | (3) c |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.001 | 0.130(7) | 1.6(5) | 0.70(26) | 1.03(27) | 0.12491(20) | 0.9990(13) | 1.0004(4) | 0.12501(19) | 0.99996(10) | 1.0000(8) |
| 0.005 | 0.126(5) | 1.29(22) | 0.85(17) | 1.07(16) | 0.12490(19) | 0.9988(14) | 1.0003(4) | 0.12501(15) | 0.99993(9) | 1.0000(6) |
| 0.02 | 0.1253(25) | 1.13(9) | 0.96(4) | 1.01(5) | 0.12499(10) | 0.9992(10) | 1.0002(4) | 0.12500(5) | 0.99998(13) | 1.00001(12) |
| 0.05 | 0.1254(6) | 1.123(11) | 0.985(14) | 1.002(17) | 0.12501(11) | 0.9999(4) | 1.00013(26) | 0.124996(24) | 1.00001(22) | 1.00000(10) |
| 0.1 | 0.1248(4) | 1.121(5) | 1.001(8) | 1.001(3) | 0.125004(14) | 1.0000(4) | 1.00003(21) | 0.125000(12) | 0.99999(7) | 1.00000(5) |
| 0.15 | 0.12475(19) | 1.119(4) | 0.9947(25) | 1.001(4) | 0.125004(9) | 0.99996(5) | 1.00003(11) | 0.125001(3) | 0.999991(15) | 1.00000(5) |
| 0.2 | 0.1251(3) | 1.121(3) | 0.9947(21) | 1.001(3) | 0.125004(6) | 0.99997(3) | 1.00000(8) | 0.1250006(16) | 0.999999(13) | 1.000000(19) |
| 0.3 | 0.12508(15) | 1.1233(19) | 0.9968(12) | 1.0001(15) | 0.125002(11) | 0.99992(6) | 1.000004(21) | 0.1250008(27) | 1.000000(20) | 0.999999(18) |
| 0.4 | 0.12507(7) | 1.1251(18) | 0.9975(16) | 1.0000(16) | 0.124998(10) | 0.99999(3) | 1.000024(15) | 0.1250007(27) | 0.999999(15) | 1.000000(12) |
| 0.6 | 0.12507(13) | 1.1255(10) | 0.9992(9) | 1.0000(11) | 0.124995(14) | 1.00011(6) | 1.00001(3) | 0.125000(5) | 0.999994(16) | 0.999999(18) |
| 0.8 | 0.12508(8) | 1.1256(8) | 0.9994(8) | 1.0001(19) | 0.12501(6) | 1.00003(6) | 0.99997(6) | 0.125001(4) | 0.999999(16) | 1.00000(3) |
| 1.0 | 0.12493(21) | 1.1255(8) | 1.0004(15) | 1.000(4) | 0.12502(9) | 0.99996(6) | 1.000008(21) | 0.125000(6) | 0.999998(21) | 0.99999(8) |
| 1.4 | 0.12475(27) | 1.1254(10) | 1.0017(23) | 1.000(7) | 0.12505(11) | 0.99990(11) | 1.00011(17) | 0.124999(20) | 1.00000(9) | 1.0000(3) |
| 1.8 | 0.1241(9) | 1.1235(26) | 1.004(7) | 0.998(17) | 0.12509(27) | 0.99990(17) | 1.0005(6) | 0.12500(5) | 1.00000(22) | 0.9999(8) |
| 2.2 | 0.1234(9) | 1.120(4) | 1.007(9) | 0.990(22) | 0.1251(5) | 0.9999(7) | 1.0015(17) | 0.12501(9) | 1.0000(4) | 0.9998(14) |
| 2.6 | 0.123(4) | 1.115(6) | 1.009(17) | 0.98(5) | 0.1253(9) | 1.0000(13) | 1.003(4) | 0.12505(16) | 0.9999(7) | 0.9995(23) |
| 3.0 | 0.122(7) | 1.15(3) | 1.04(7) | 0.94(12) | 0.1255(18) | 1.0000(26) | 1.007(7) | 0.12514(27) | 0.9998(13) | 0.999(4) |
| 3.2 | ‡ | ‡ | ‡ | ‡ | 0.1256(23) | 1.000(3) | 1.009(10) | 0.1252(3) | 0.9998(17) | 0.999(4) |
| 3.4 | ‡ | ‡ | ‡ | ‡ | 0.1257(27) | 1.000(4) | 1.011(13) | 0.1253(4) | 0.9998(20) | 0.998(5) |
| 3.5 | ‡ | ‡ | ‡ | ‡ | 0.1257(25) | 1.000(4) † | 1.012(16) | 0.1253(5) | 0.9998(22) † | 0.998(6) |

The same quantity without the assumption, and the ratio of the pair means (–: x̃_t is not used for ξ ≤ 0.1, or the central fit of level 2 did not converge):

| ξ | (1) x_t/4x_p | (2) x_t/4x_p | (3) x_t/4x_p | (1) pair means | (2) pair means | (3) pair means |
|---|---|---|---|---|---|---|
| 0.001 | 0.74(22) | 0.9992(14) | 1.0000(6) | – | – | – |
| 0.005 | 0.9(3) | 1.0027(26) | 0.9999(5) | – | – | – |
| 0.02 | 0.97(7) | 1.0026(24) | 1.0002(6) | – | – | – |
| 0.05 | 0.979(15) | 1.0001(17) | 1.0001(3) | – | – | – |
| 0.1 | 0.998(8) | 0.9999(11) | 1.00007(13) | – | – | – |
| 0.15 | 0.994(11) | 1.0002(5) | 1.00003(6) | 0.9945(25) | 0.99995(4) | 0.999992(22) |
| 0.2 | 0.994(6) | 1.0001(3) | 1.00002(5) | 0.9949(21) | 0.999979(12) | 1.000000(13) |
| 0.3 | 0.9976(25) | 1.0005(8) | 1.00001(4) | 0.9967(12) | 0.99991(5) | 1.000001(15) |
| 0.4 | 0.9987(17) | 1.00016(25) | 1.00001(6) | 0.9974(15) | 0.99997(4) | 0.999997(15) |
| 0.6 | 1.0000(9) | 0.9999(4) | 1.00001(8) | 0.9989(8) | 1.00003(4) | 0.999993(15) |
| 0.8 | 0.9997(12) | 1.0001(4) | 0.99998(5) | 0.9996(9) | 1.00001(5) | 0.999997(21) |
| 1.0 | 1.001(3) | 1.0001(4) | 0.99999(7) | 1.0018(27) | 0.99996(6) | 1.00000(3) |
| 1.4 | 1.000(4) | 1.0001(7) | 0.99999(22) | 1.004(4) | 0.99989(16) | 1.00000(9) |
| 1.8 | 1.002(13) | 1.0012(11) | 1.0000(6) | 1.008(10) | 0.9998(4) | 1.00000(22) |
| 2.2 | 0.998(13) | 1.0044(27) | 0.9999(11) | 1.012(13) | 0.9997(8) | 1.0000(4) |
| 2.6 | 0.987(25) | 1.010(5) | 0.9996(22) | 1.014(18) | 0.9997(14) | 1.0000(7) |
| 3.0 | 1.04(7) | 1.019(10) | 0.999(4) | 1.04(8) | 0.9996(27) | 1.0000(13) |
| 3.2 | ‡ | 1.025(13) | 0.998(5) | ‡ | 1.000(4) | 1.0000(17) |
| 3.4 | ‡ | 1.045(28) | 0.996(6) | ‡ | 0.999(5) | 0.9999(21) |
| 3.5 | ‡ | 1.04(4) † | 0.995(6) † | ‡ | 1.000(4) † | 0.9998(22) † |

(x_σ′ is the second level with the momentum of the order parameter; AT value 9/8. Error of level 1: posterior and spread over prior scales and exponents. Error of level 2: scatter and largest difference to the other versions of the fit, in quadrature, see 5.2; – = the central version (“+”, ℓ ≥ 16) did not converge. x_p and x_t at level 1: T2.)
(† the flow of this fit runs away, there is no asymptotic x_p, and the ratios are formed with the running x_p(20). ‡ no useful result at this level: the fit returns x_p < 1/8, outside the AT line, see Section 3.) On the close-packed side x_t/4x_p is below 1 at 9 of the 10 fugacities ξ ≤ 0.6 (-1.2, -0.9, -1.2, -1.1, +0.1, -2.1, -2.6, -2.8, -1.6, -0.9 errors): fits with powers only have a common bias there, the logarithms of the KT point.

![Extrapolated x_σ and x_t/4x_p at 20 fugacities for the three levels of input](fig/test.png)

(Open symbols: values marked † in the first table. Values marked ‡ are not shown. All three levels: common dimension or deviation of a level and its partner.)

**Without any fit.** At the temperature where x_p (even N) equals its partner level (odd N), the ratio of the pair means R = (x_t+x̃_t)/4(x_p+x̃_p) of the raw levels approaches 1 like N⁻² for 0.6 ≤ ξ ≤ 2.6; extrapolated with that power it is 0.9999–1.0002, with a free power 1.0000–1.0004. If a slower term N^(−2x_p) is allowed in addition, the limits differ from 1 by up to 2·10⁻³ (4·10⁻⁴ at ξ = 1.0). This is a statement about the mean of a level and its partner: a violation with opposite signs in the two would not be seen, and the single level x_t/4x_p still is 1.008 (ξ = 1) to 1.081 (ξ = 3.4) at N = 21. x_σ and c, averaged over the two lattice orientations and extrapolated with ℓ⁻², are 0.1250–0.1253 and 0.9997–1.0003 for 0.3 ≤ ξ ≤ 1. Towards both ends the corrections decay more slowly, and the simple extrapolation of R misses 1 (by up to 0.3 % for ξ > 2.6 and 1.1 % at ξ = 0.15); the calculated corrections, without a free amplitude, reproduce R at N = 21 to 3.3·10⁻⁴ at all ξ ≥ 0.15 (Section 3, T24).

Deviations from (A)–(D) in units of the quoted error:

| level | dimension or deviation | values | more than one error | more than two | largest |
|---|---|---|---|---|---|
| 1 | the same for level and partner | 68 | 12 | 3 | -2.8 (x_t/4x_p, ξ = 0.3) |
| 2 | the same for level and partner | 80 | 7 | 0 | +1.9 (4x_p·x_plaq, ξ = 0.6) |
| 3 | the same for level and partner | 80 | 0 | 0 | -0.7 (x_t/4x_p, ξ = 0.005) |
| 1 | free for every partner | 68 | 4 | 0 | -1.4 (x_t/4x_p, ξ = 0.05) |
| 2 | free for every partner | 80 | 15 | 0 | +2.0 (x_t/4x_p, ξ = 2.6) |
| 3 | free for every partner | 135 | 0 | 0 | +1.0 (x̃_t/4x_p, ξ = 3.5) |

(The errors of levels 1 and 3 are mainly allowances for unknown terms in the size dependence, not standard deviations of random errors; that is why the deviations are mostly well below one error.)

Values from the reference fits (error = posterior width ⊕ largest shift among the variations of Section 5.3):

| ξ | T_c | x_p | x_σ | x_t | x_t/4x_p | 4x_p·x_plaq | c | χ² / data | χ² with (A)–(D) imposed |
|---|---|---|---|---|---|---|---|---|---|
| 0.001 | 0.659640(23) | 0.4848(4) | 0.12501(19) | 1.9390(15) | 0.99996(10) | 1.0000(16) | 1.0000(8) | 7/70 | 8 |
| 0.005 | 0.6586100(28) | 0.46616(12) | 0.12501(15) | 1.8645(6) | 0.99993(9) | 1.0000(13) | 1.0000(6) | 7/70 | 9 |
| 0.02 | 0.654775(7) | 0.43337(10) | 0.12500(5) | 1.7334(6) | 0.99998(13) | 1.00001(17) | 1.00001(12) | 13/70 | 11 |
| 0.05 | 0.647243(16) | 0.39776(8) | 0.124996(24) | 1.59104(28) | 1.00001(22) | 1.00000(29) | 1.00000(10) | 9/70 | 9 |
| 0.1 | 0.6350784(15) | 0.361881(13) | 0.125000(12) | 1.44750(15) | 0.99999(7) | 1.00000(8) | 1.00000(5) | 5/70 | 5 |
| 0.15 | 0.6233837(8) | 0.337740(4) | 0.125001(3) | 1.350947(14) | 0.999991(15) | 1.000006(14) | 1.00000(5) | 5/75 | 6 |
| 0.2 | 0.6121365(3) | 0.319635(3) | 0.1250006(16) | 1.278540(9) | 0.999999(13) | 1.000003(13) | 1.000000(19) | 2/75 | 3 |
| 0.3 | 0.59091020(13) | 0.293487(5) | 0.1250008(27) | 1.173947(12) | 1.000000(20) | 1.000003(22) | 0.999999(18) | 6/75 | 6 |
| 0.4 | 0.5712500(3) | 0.274965(4) | 0.1250007(27) | 1.099859(4) | 0.999999(15) | 1.000000(18) | 1.000000(12) | 5/75 | 5 |
| 0.6 | 0.5360857(4) | 0.249409(5) | 0.125000(5) | 0.997629(7) | 0.999994(16) | 1.000009(26) | 0.999999(18) | 6/75 | 7 |
| 0.8 | 0.50567278(21) | 0.231632(4) | 0.125001(4) | 0.926526(6) | 0.999999(16) | 1.000005(18) | 1.00000(3) | 13/75 | 14 |
| 1.0 | 0.47920869(21) | 0.217814(4) | 0.125000(6) | 0.871254(5) | 0.999998(21) | 1.000003(22) | 0.99999(8) | 5/75 | 5 |
| 1.4 | 0.43562055(29) | 0.196250(17) | 0.124999(20) | 0.784998(19) | 1.00000(9) | 0.99999(8) | 1.0000(3) | 4/75 | 5 |
| 1.8 | 0.4013930(4) | 0.17898(4) | 0.12500(5) | 0.71592(5) | 1.00000(22) | 0.99997(22) | 0.9999(8) | 4/75 | 4 |
| 2.2 | 0.3739073(5) | 0.16419(7) | 0.12501(9) | 0.65674(8) | 1.0000(4) | 1.0000(4) | 0.9998(14) | 5/75 | 5 |
| 2.6 | 0.3513925(6) | 0.15112(12) | 0.12505(16) | 0.60444(17) | 0.9999(7) | 1.0000(7) | 0.9995(23) | 6/75 | 7 |
| 3.0 | 0.3326264(7) | 0.13936(21) | 0.12514(27) | 0.5573(3) | 0.9998(13) | 1.0001(13) | 0.999(4) | 8/75 | 9 |
| 3.2 | 0.3243691(8) | 0.13384(27) | 0.1252(3) | 0.5353(4) | 0.9998(17) | 1.0003(17) | 0.999(4) | 11/75 | 12 |
| 3.4 | 0.3167464(9) | 0.1284(3) | 0.1253(4) | 0.5134(6) | 0.9998(20) | 1.0004(20) | 0.998(5) | 14/75 | 15 |
| 3.5 | 0.3131504(10) | – | 0.1253(5) | – | 0.9998(22) | 1.0004(22) | 0.998(6) | 17/75 | 18 |

(ξ = 3.5: the flow runs away at a very large length, see “Potts end” below, so there is no asymptotic x_p or x_t. The running x_p at ℓ = 20 is in T5; x_t/4x_p stands for 1 + δ_t/4x_p(20) with the constant deviation δ_t of Section 5.)

Imposing the four relations raises χ² by at most 1.8 (ξ = 0.005) at one fugacity (four constraints), together by 11 for 80 constraints (17 with ℓ ≥ 14, 9 with ℓ ≥ 17); 5 of it belong to the 32 constraints at ξ ≤ 0.3. So no fugacity shows a significant violation, and the assumed errors of the omitted terms are on average larger than needed. In units of the posterior error alone, without the allowance for the variations, 1 of the 80 values deviates by more than one error (for independent Gaussian errors 25 would be expected); the largest deviation is 1.1 errors (x_t/4x_p at ξ = 0.005). One prior width was changed in version 10: 10 instead of 2 for the g⁶ amplitude of x_t at ξ ≤ 0.6 (Section 4.5). With the former width the rise changes by less than 1 at every fugacity (not counted: ξ = 0.02, where the free fit has two minima). (At ξ = 0.02 the free fit has two minima with nearly the same evidence. The table gives the one with the higher evidence; for the rise the lower χ² was used, 10.9.)

*Narrower and wider priors.* That no violation is significant does not depend on the assumed size of the terms that are not computed; the numbers do. At ξ ≤ 0.3 the sum for the 32 constraints is 3 (s = 1), 3 (l₀ × 1.25), 4 (k_G = 4) or 3 (free amplitudes for g⁷–g¹⁰) with wider priors and 11 (s = 0.1) or 16 (s = 0.1, k_G = 1) with narrower ones. The evidence of the data prefers the narrow ones: relative to the reference ln E is −129, −109 and −100 for the first three choices, +66 and +146 for the last two. The narrowest choice, which the evidence prefers at every one of the 20 fugacities, gives larger numbers: the sum over all fugacities is 44 for the 80 constraints, the largest rises are 5.6, 4.8 and 4.7 at ξ = 3.5, 0.8 and 3.4 (at ξ ≤ 0.3: 4.3 and 4.3 at ξ = 0.15 and 0.005), and x_t/4x_p at ξ = 0.15 is 2.0 posterior errors below 1. None of this is significant (the 5 % limit for four constraints is 9.5). With every one of these priors the evidence is higher with the relations than with free deviations, at every fugacity (by 20 or more in ln E; the size of this number depends on the prior range of the deviations, Section 6.2). The terms in question are small: with the relations imposed each of the 1475 numbers at the 20 fugacities is still reproduced to 2·10⁻⁷ or better (largest misfit at ξ = 3.5), and no omitted amplitude exceeds 1.7 prior widths (ξ = 0.8).

*An error of the theory that these fits revealed.* In version 10 the rise of χ² was 9.2 and 9.5 at ξ = 0.2 and 0.3 (26 and 30 with the narrowest priors), and 4x_p·x_plaq at ξ = 0.2 deviated from 1 by 3.0 posterior errors. We had read this as omitted terms of unusual size. The reason was a calculated term that was used wrongly: the second order in the coupling g₁₂ of the (1,2) operator. Its coefficient has poles where g₁₂² is resonant with other operators. The pole terms had been subtracted with constant residues, whereas the flow equations return one of them with the residue at the actual x_p and the other two had been left to free amplitudes of a fixed power of ℓ, which is right at the poles only (Section 4.3). The remainder follows from the calculated coefficients and contains no free parameter. Its effect (`pole12.py`, `data/record7/pole12.txt`; four constraints for the rise):

| ξ | χ² free / imposed, version 10 | now | rise with the narrowest priors, version 10 | now | x_t/4x_p − 1 [10⁻⁵], version 10 | now | 4x_p·x_plaq − 1 [10⁻⁵], version 10 | now | δ, version 10 | δ now |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 11.5 / 12.1 | 9.2 / 9.4 | 1.3 | 0.6 | +1.31(2.06) | +0.63(2.08) | −0.18(1.59) | −0.01(1.67) | – | – |
| 0.1 | 6.1 / 6.1 | 4.6 / 5.3 | 0.5 | 1.1 | −0.40(1.62) | −1.36(1.63) | +0.01(1.01) | −0.01(1.01) | −1.76(1.42) | −0.10(1.41) |
| 0.15 | 8.1 / 10.3 | 5.0 / 5.9 | 4.3 | 4.3 | +0.27(1.08) | −0.88(1.09) | +1.00(0.84) | +0.57(0.84) | −1.07(0.38) | +0.54(0.37) |
| 0.2 | 21.7 / 30.9 | 2.4 / 2.8 | 26.1 | 0.7 | −0.82(0.85) | −0.08(0.80) | +2.06(0.69) | +0.29(0.71) | −2.14(0.25) | −0.07(0.23) |
| 0.3 | 30.3 / 39.8 | 6.2 / 6.5 | 29.8 | 2.1 | +0.65(0.76) | −0.02(0.76) | +1.26(0.75) | +0.25(0.79) | −2.00(0.29) | −0.39(0.23) |
| 0.4 | 28.5 / 31.4 | 5.2 / 5.3 | 4.7 | 0.2 | +0.69(0.85) | −0.08(0.86) | +0.11(0.91) | −0.01(0.94) | −2.03(0.36) | −0.26(0.34) |
| 0.6 | 13.6 / 15.2 | 6.1 / 7.1 | 2.9 | 2.3 | −0.50(0.87) | −0.60(0.88) | +1.02(0.91) | +0.91(0.92) | – | +0.43(0.81) |

The last two columns are a test: δ is a shift of the coefficient of x_t, opposite in the two geometries, fitted to the data with (A)–(D) imposed and the narrowest priors; it should be zero if nothing is missing in this term. The largest values are now 1.7 errors (ξ = 0.3) and 1.5 errors (ξ = 0.15). The prediction of the largest sizes from the smaller ones (Section 5.5) improves, too: the root mean square of (data − prediction)/error falls from 0.45, 0.75, 0.86, 0.85 to 0.30, 0.17, 0.26, 0.38 at ξ = 0.15, 0.2, 0.3, 0.4. The low-parameter fits (level 2), which have no priors, profit less. The scatter of their residuals in the six versions with four free deviations falls by 7–23 % at ξ = 0.15 and by 13–32 % at ξ = 0.2, and falls by up to 13 % at ξ = 0.3 and 0.4. At ξ = 0.6 the result is mixed: it falls by 12–20 % in the three versions with the calculated terms alone, but rises by 7–48 % in the three with additional free terms, and x_t/4x_p of level 2 changes from 1.000054(27) to 1.00011(6). The term is used there because it is calculated, not because all fits prefer it (values of version 10: `data/record7/minfree_v10.json`). Not everything improved. At ξ = 0.15 the rise with the narrowest priors stays 4.3, and x_t/4x_p − 1 with these priors is −1.5(0.8)·10⁻⁵, 2.0 posterior errors, instead of −0.1(0.8)·10⁻⁵. At ξ = 0.6 two level-2 values are farther from 1 than before, in units of the scatter error: x_t/4x_p by 5.3 instead of 3.2, 4x_p·x_plaq by 5.0 instead of 2.7 (the scatter alone is no error estimate at this level, Section 5.2). At ξ = 0.001, 0.005 and 0.02, which are not in the table, the term makes little difference: ln E is lower by 0.1, 0.5, 0.7, and at ξ = 0.02 the free fit with the higher evidence has χ² = 12.8 instead of 11.6. The error was noticed because one additional term of x_t with a free exponent removed the misfit at ξ = 0.15–0.4; it preferred exponents of 2.5–3.5 and opposite signs in the two geometries, the properties of g₁₂². For ξ ≤ 0.6 the term is now calculated; at ξ = 0.6 the calculated coefficient had been left out, and only the part returned by the flow was present (found by the reviewer of the correction, who also found that the first form of the new term was wrong next to a pole, at ξ = 0.4; `reviews/review_M3g.md`, Section 4.3). For ξ ≥ 0.8, where the term is left to free amplitudes, g₁₂ is 1.2 errors or less from zero. The correction was made after the deviations had been seen (Section 9, item 12), but it is fixed by the calculated coefficients; no number in it was adjusted. Its form was changed once, after the first version had failed the test with δ at ξ = 0.4 (+1.5(0.5)); the change follows from the reviewer's derivation (`history.md`, item 29 (f)).

**What this does and does not settle.**

- **Partner levels.** All three levels of input use that a level and its partner have the same dimension (level 1) or the same deviation from the AT value, with x̃_p = x_p (levels 2 and 3). This is part of the AT description, not an independent fact, and it matters at every ξ: compare the two tables above. The decisive part is x̃_p = x_p, which fixes T_c (Section 5.6). The ratio of the pair means, (x_t + x̃_t)/4(x_p + x̃_p), does not need equal dimensions, only the AT form of the splitting of a pair (Section 5.6), and has errors of 0.001–0.02 % for 0.15 ≤ ξ ≤ 1.8 and 0.1–0.2 % for 3.0 ≤ ξ ≤ 3.4. The relations x̃_p = x_p, x̃_t = 4x_p, 4x_p·x̃_plaq = 1 themselves are satisfied within the errors of the fits with seven free deviations (Section 5.6).
- **Blind spots.** The data would not reveal certain small violations that decay slowly with the size; see the table below the list.
- The precision of levels 2 and 3 is conditional: it holds if the corrections to scaling are those of the AT line. It is not independent of the hypothesis; what is tested is whether one set of couplings describes all levels in both geometries and in both sectors (even and odd N).
- **Close-packed end.** The points ξ = 0.001 and 0.005 (x_p = 0.4848(4) and 0.46616(12); 1/2 at the end point) were added at the end of this work. There the energy level crosses the level of the marginal operator within the range of sizes, and it has to be separated from it by a two-level analysis (Section 4.3), an additional input. Result of level 3: x_t/4x_p = 0.99996(10) and 0.99993(9); level 2: 0.9990(13) and 0.9988(14). For all ξ ≤ 0.05 the errors are 0.009–0.02 % at level 3, 0.044–0.14 % at level 2 and 1.4–26.3 % at level 1; correction exponents alone give no useful test here, because the logarithms of the KT point are not described by them. The level-3 result needs the flow of the marginal coupling beyond the orders found by perturbation theory. The further constants follow from Lukyanov's exact results for the XXZ chain by an argument given in Section 4.2, and the theory with them reproduces exact levels of that chain without a free parameter (Section 4.6). Without one of them x_t/4x_p would seem to be 2.6 and 2.2·10⁻⁴ too low, 3–4 posterior errors, as in the earlier versions of this text (Sections 5.3 and 9). The close-packed point itself (ξ = 0) was computed as well: the KT temperature from a level crossing without any fit, T = 0.6599, is the end of the line extrapolated from ξ > 0 (0.6599; note added in the preparation of this submission: this value of T_KT is not part of the claim; it disagrees with published values and was not examined for this submission), and the theory of the corrections describes the levels there with x_σ = 0.12503(12), 4x_p·x_plaq = 1.0003(8), c = 1.0001(6) (Section 7.1; (B) is not tested at this point).
- **Potts end.** Towards the end point the errors grow: x_t/4x_p = 1.0000(4), 0.9999(7), 0.9998(13), 0.9998(17), 0.9998(20), 0.9998(22) at ξ = 2.2, 2.6, 3, 3.2, 3.4, 3.5. With (A)–(D) imposed the end point is at ξ* = 3.484(10), T* = 0.3137(5) (Section 7.2). Then ξ = 3.4 is the last of the 20 fugacities on the critical line, and ξ = 3.5 lies slightly beyond the end point: the marginal coupling runs away, but only after about 145 e-folds of length, so that for ℓ ≤ 31 the system cannot be distinguished from a critical one. (At level 2 no fit with the four free deviations runs away at ξ ≤ 3.4; of the six versions with seven free deviations 3 at ξ = 3.4 do, so that without the assumption about the partners level 2 does not decide whether this point is critical.)
- **Beyond the end point.** As a control ξ = 4.0 was analysed in the same way (N ≤ 20, L ≤ 18; not one of the 20 points). If the AT description holds, this point lies beyond the end point, and the flow runs away after only 15 e-folds. The reference fit is poor there (χ² = 70 for 49 data, against 17 for 75 at ξ = 3.5), but most of the misfit (46) belongs to one uncomputed term of x_plaq. With three times wider priors for this term χ² is 6, 9 with (A)–(D) imposed, and x_t/4x_p = 0.999(4): **(A)–(D) pass the test beyond the end point as well**. Near the Potts end, passing the test is therefore no evidence that a point is critical, and the test cannot tell the critical line from a weakly first-order transition with a large correlation length. This information comes only from the running couplings relative to the separatrix, i.e. from assuming the AT description (Section 6.5). The test without a fit does not see the end point either: at ξ = 4 the ratio R behaves as on the critical line; it moves away from 1 with increasing size only at ξ = 6 and 8. What excludes ξ = 4, 6 and 8 from the Ashkin–Teller line without a fit is x_p itself: at the crossing temperature it is 0.116, 0.082, 0.061, below 1/8 (at ξ = 3.4 it is 0.129).
- A finite-size study with ℓ ≤ 31 cannot exclude a crossover at a much larger length, e.g. a weakly first-order transition.

**Blind spots.** Some small violations that decay slowly with the size would not be seen. Each violation of the table, multiplied by (ℓ/20)^−0.3, was added to the data and the fits were repeated (Section 6.3). “Unnoticed” means: for at least one of the two signs χ² rises by less than 9 and the fit returns a deviation below three quoted errors.

| violation at ℓ = 20 | unnoticed at ξ = | unnoticed by the fits with seven free deviations at ξ = | not seen in χ², but the fit returns a deviation above three quoted errors, at ξ = |
|---|---|---|---|
| x_t ± 0.01, partner x̃_t ± 0.01 | nowhere | – | 0.001, 3.4, 3.5 |
| x_t ± 0.01, partner unchanged | 3.2–3.5 | 3–3.5 | 0.001, 3 |
| x_t ± 0.01, partner x̃_t ∓ 0.01 (mean of the pair unchanged) | 3.2–3.5 | 2.6–3.5 | 0.001 |
| x_plaq ± 0.01, partner ± 0.01 | 3–3.5 | – | nowhere |
| x_plaq ± 0.01, partner unchanged | nowhere | – | nowhere |
| x_σ ± 0.001 | 3–3.5 | – | 0.001, 0.005, 1.8–2.6 |
| c ± 0.01 | 2.6–3.5 | – | 0.001–0.05, 1.8, 2.2 |
| partner x̃_p·(1 ± 0.003), x_p unchanged | 2.2–3.5 | – | 0.005, 0.02, 1.8 |

In the real data no deviation exceeds three quoted errors, which speaks against the cases of the last column; but they show that the quoted errors do not cover slowly decaying terms that are not part of the theory. In the last line the result that is compared is x_t/4x_p; where χ² does not show the violation it is shifted by up to 14.3 quoted errors. For at least one sign the fit gave no finite result in these cases, which are not listed as unnoticed: opposite signs in x_t and x̃_t at ξ = 0.15, 0.2; x_plaq alone at ξ = 1.4–2.2.

## 2. Transfer matrices

### 2.1 Definition [P]

**Row geometry** (`code/tm.c`). Let h_b ∈ {0,1} mark the horizontal dimers of a row and v_x the vertical dimers between two rows. A plaquette contributes W if v_x = v_{x+1} = 1, or if h_b = 1 in both adjacent rows.
Write the second factor as W^{hh'} = 1 + (W−1)hh' and mark the second term by a *link* on the cut between the rows. A cut is then a cyclic word of the letters 0, v (one site) and the pair LR (a link). With weight (W−1)^{1/2} per link in each adjacent row,
W^{1/2} per neighbouring pair vv in each adjacent row and ξ per uncovered site, the row-to-row matrix is T = D^{1/2}AD^{1/2}, real symmetric, and Tr T^M = Z on the L×M torus. The number of words is (1+√2)^L + (1−√2)^L.
T commutes with translations and reflections; the sectors K = 0, π with even reflection parity are used.

**Diagonal geometry** (`code/tmd.c`). Rows of N sites at distance √2, row distance 1/√2. A cut crosses 2N bonds in a zigzag; neighbouring bonds share a site, so a state is a subset of the 2N bonds without neighbours; there are ((3+√5)/2)^N + ((3−√5)/2)^N of them.
Every elementary square has its two pairs of opposite edges in consecutive cuts. The matrix is Q = SV: V is real symmetric (each site has at most one dimer on its four bonds, weight ξ if none, W per square with two parallel dimers), S is the shift by one bond. S² is the translation by one site.
The reflection P at an axis along the transfer direction exchanges horizontal and vertical dimers. For K = π (S² = −1) the two-row matrix M = (SVS⁻¹)V = −Q² is used; its relevant eigenvalues are negative, i.e. the eigenvalues of Q are real, in pairs ±|q|.

**Odd N** (`code/specd_odd.py`). The same matrix. The step from one site of a row to the next is (1,−1) in lattice units; it changes the sign of the columnar order parameter ψ = (D_x, D_y). For odd N, ψ therefore changes sign after one turn around the cylinder, while everything even in ψ is periodic. Used are the sectors K = 0, P = ±1.

**Scaling dimensions.** An eigenvalue decays as e^{−2πx/ℓ} per unit length:

- row: x = (L/2π) ln(Λ₀/|Λ|), ln Λ₀/L = f∞ + πc/(6L²);
- diagonal: x = (N/π) ln(q₀/|q|), ln q₀/N = f∞ + πc/(12N²) (circumference N√2, row distance 1/√2);
- diagonal, odd N: the state with the largest eigenvalue is not the ground state of the theory, so there is no q₀ to compare with; the eigenvalue itself gives x − c/12 = (N/π)(N f∞ − ln|q|).

f∞ (per site) is the same number in all cases and is one common parameter.

### 2.2 Levels

ψ = (D_x, D_y) is the columnar order parameter. Translation by one site along x changes the sign of D_x, rotation by 90° exchanges the components. This fixes the symmetry sector of each operator **[P]**:

| operator | row geometry | diagonal geometry, even N | partner level, odd N |
|---|---|---|---|
| D_x, D_y (x_σ) | (K=π, Λ>0) and (K=0, Λ<0) | K=π, exactly degenerate pair | – |
| polarization D_x² − D_y² (x_p) | K=0, Λ>0 | K=0, P=−1 | K=0, P=+1, q>0 |
| thermal (x_t) | K=0, Λ>0 | K=0, P=+1, q>0 | K=0, P=−1, q>0 |
| D_xD_y (x_plaq) | K=π, Λ<0 | K=0, P=+1, q<0 | K=0, P=+1, q<0 |
| twist-field states with a half-integer mode (dimension 5/8, spin ±1/2; only used in Section 5.7) | – | – | K=π±π/N, two each |

*Which* level of a sector belongs to the operator is a numerical identification **[N]**: the lowest gap, except that in the row geometry polarization and thermal operator share a sector and are the first and second gap. In the diagonal geometry they are in different sectors.
That the P-even level is the thermal operator is checked by its definition: the T-derivatives of the σ and p levels must grow as ℓ^{2−x_t}. Section 6.4 gives this test for all ξ. Close to the close-packed end the energy level crosses the level of the marginal operator, and the lowest level of the sector is not the energy level at all sizes (Section 4.3).

**Partner levels.** In the orbifold description of the AT line (Section 4.1) the spin-0 levels with even N are the combinations (|n,m⟩ + |−n,−m⟩)/√2: x_p, x_t, x_plaq for (n,m) = (1,0), (2,0), (0,1). The boundary condition ψ → −ψ is the twist by the symmetry that changes the sign of the twist fields.
Its spin-0 levels with K = 0 are the combinations (|n,m⟩ − |−n,−m⟩)/√2, which are absent for even N **[C]** (tested in Section 5.7 with levels that are not used in the fits). (At x_p = 1/4 this is the known spectrum of two Ising models with antiperiodic boundary conditions: μ₁μ₂ with dimension 1/4, and ψ₁ψ̄₂ ± ψ̄₁ψ₂, both with dimension 1.) They are called x̃_p, x̃_t, x̃_plaq here (the lowest levels of the three sectors in the last column). The parities follow from P|n,m⟩ = (−1)ⁿ|−n,m⟩: P exchanges D_x and D_y, i.e. it maps the angle θ of ψ to π/2 − θ, and |n,m⟩ carries e^{2inθ} and m vortices; so (|1⟩ + |−1⟩) is odd and (|1⟩ − |−1⟩) even, for n = 2 it is the other way round, and both combinations of |0,±1⟩ are even. On the AT line x̃_p = x_p, x̃_t = 4x_p, x̃_plaq = 1/(4x_p).
A coupling that turns |n,m⟩ into |−n,−m⟩ shifts a level and its partner in opposite directions; all other corrections are the same. This is useful near the Potts end, where the marginal coupling g gives x_t = 4x_p + g/√2 + …, x̃_t = 4x_p − g/√2 + …: the pair measures g and 4x_p separately, which no level with even N does.

### 2.3 Numerics and tests

Lanczos (row) and Arnoldi with two-sided Rayleigh quotients (diagonal). Temperature derivatives are exact (Hellmann–Feynman with left and right eigenvectors). For each ξ all sizes were run at one temperature T₁ within 1·10⁻³ of T_c (mostly within 5·10⁻⁶) with derivatives;
the curvature in T comes from temperature scans of the same size (N, L ≤ 18, some with 20); for larger sizes curvature and higher derivatives are extrapolated in the size from the two largest scans. This matters for the slopes of Section 6.4 and, at ξ = 0.02 where |T₁−T_c| is largest, for x_t (6·10⁻⁶ at N = 20); elsewhere its effect on the levels is ≤ 2·10⁻⁸. For odd N only the value and the first derivative are used; the distance from T_c is ≤ 1.2·10⁻⁵, the error ≤ 10⁻⁸.

| test | result | file |
|---|---|---|
| Tr T^M, Tr Q^M against enumeration of all configurations on small tori, (ξ,W) = (0.7,3.3) | relative difference ≤ 6·10⁻¹⁴ | `data/test_tmd_brute.txt` |
| symmetry-reduced against projected full matrices, L = 4–8, N = 2–6 | ≤ 6·10⁻¹² | `data/tests/test_tm.txt`, `data/tests/test_tmd_sectors.txt` |
| ξ = 0, W = 1 (free fermions), L = 4–18 | ≤ 2·10⁻¹⁵ | `data/test_free.txt` |
| odd N: torus with N = 3 (first line), full matrices N = 3, 5 (second line); stored levels N = 7, 9 against dense matrices written from the model definition; they are the two largest positive and the largest negative eigenvalue of the sector K = 0 | ≤ 4·10⁻¹⁵ | `data/tests/odd.txt` |
| independent matrices written by the two reviewers: N, L = 4–8; L = 8, 10, 14 and N = 8, 10, 14 | ≤ 1.1·10⁻¹⁴; all levels equal to ≤ 10⁻⁹ | `reviews/review_M2_1.md` (c), `reviews/review_M2_2.md` |
| independent matrix for odd N written by a reviewer: partner levels N = 7, 9, 11 at 19, 7, 4 fugacities; levels of Section 5.7, N = 5, 7, 9 | ln abs(q) equal to 8·10⁻¹⁵; all printed digits | `reviews/review_M3.md` (c) |
| f∞ from the two geometries at ξ = 1 | 1.0719434 / 1.0719428 (raw) | same |

## 3. Data without theory, and fits without AT input (level 1)

Without any extrapolation the largest sizes give x_t/4x_p 0.939–1.019 (diagonal), 0.910–1.007 (row); x_σ 0.112–0.140, 0.126–0.162; c 0.88–1.01, 1.01–1.28 over the 20 fugacities (T1; for ξ ≤ 0.1 x_t contains the shift S of Section 4.3). The deviations have a pattern: for ξ ≥ 0.6 the diagonal geometry has x_σ < 1/8, c < 1 and the row geometry x_σ > 1/8, c > 1, growing with ξ. This is the sign of the second-order γ² terms of Section 4. For ξ ≤ 0.4 x_σ > 1/8 in both geometries, because the marginal operator of the KT point adds +√2·4^{−1/x_p}g > 0.

![Transfer-matrix levels at T_c for three fugacities and the computed corrections](fig/finite_size.png)

(Lines: computed corrections of Section 4 with (A)–(D) imposed, 23–27 parameters fitted to all levels for ℓ ≥ 14; Section 5.2, first column. The lines are drawn up to ℓ = 10⁵; at ξ = 2.2 the limits are not reached there, because the slowest correction decays only as ℓ^{−2x_p} = ℓ^{−0.33}.)

**A level against its partner.** The difference of the energies x − c/12 of a level (even N, interpolated to odd N) and its partner contains neither x, if the two dimensions are equal, nor c, but only the corrections that change sign. No fit is needed (`checks7.py pairs`; f∞ from six sizes; all values in T19):

| ξ | N | x_t − x̃_t | local exponent | 16x_p − 2 | x_plaq − x̃_plaq | local exponent | 1/x_p − 2 |
|---|---|---|---|---|---|---|---|
| 0.005 | 21 | – | – | 5.46 | 0.34123 | 0.37 | 0.15 |
| 0.05 | 21 | – | – | 4.36 | 0.26587 | 0.54 | 0.51 |
| 0.2 | 21 | 0.00096 | 2.89 | 3.11 | 0.11660 | 1.06 | 1.13 |
| 0.6 | 21 | 0.00408 | 1.94 | 1.99 | 0.01782 | 1.97 | 2.01 |
| 1.0 | 21 | 0.00992 | 1.48 | 1.49 | 0.00507 | 2.48 | 2.59 |
| 1.8 | 21 | 0.02861 | 0.95 | 0.86 | 0.00147 | 3.08 | 3.59 |
| 2.6 | 21 | 0.05257 | 0.62 | 0.42 | 0.00098 | 3.45 | 4.62 |
| 3.0 | 21 | 0.06503 | 0.49 | 0.23 | 0.00097 | 3.59 | 5.18 |
| 3.4 | 21 | 0.07724 | 0.37 | 0.05 | 0.00103 | 3.70 | 5.79 |

(The local exponent is that between the two largest N. For ξ ≤ 0.1 x_t and x̃_t are mixed with other levels, Section 4.3; the measured values are in T19.) x_t − x̃_t is √2g on the Potts side and x_plaq − x̃_plaq is √2g on the KT side, up to higher orders. Where γ is small the exponents are those of the two vertex operators: for ξ ≤ 0.6 the exponent of x_plaq − x̃_plaq differs from 1/x_p − 2 by -0.07 to +0.29, for 0.6 ≤ ξ ≤ 1.4 that of x_t − x̃_t differs from 16x_p − 2 by -0.05 to +0.04. The exponent of x_t − x̃_t decreases monotonically towards the Potts end, where the coupling is nearly marginal, and stays above 16x_p − 2 because γ² reduces g (Section 4.2). The much faster decay of x_plaq − x̃_plaq near the Potts end is that of Ṽ, also changed by γ² (Section 4.3). At ξ = 3.4 the marginal coupling separates x_t = 0.566 and x̃_t = 0.489 (N = 21) by 15 %; 4x_p = 0.514 lies between them.

![Difference of a level and its partner level](fig/pairs.png)

**A test without a fit** (`crossing7.py`). When T changes, x_p (even N) and x̃_p (odd N) move in opposite directions. Let T_×(N) be the temperature where they are equal (even-N levels interpolated in 1/N² to odd N; odd-N levels interpolated between two temperatures with values and derivatives, for N = 21 continued from one temperature with the curvature extrapolated from N = 17 and 19). At T_× we form the ratio of the pair means R = (x_t + x̃_t)/4(x_p + x̃_p), from which the first-order shift ±g/√2 by the marginal coupling cancels. On the AT line R → 1:

| ξ | R(N) at T_×, N = 9 / 15 / 21 | limit, power N⁻² | limit, free power (power) | limit, N⁻² and N^(−2x_p), N ≥ 11 / 13 / 15 | x_t/4x_p of the level / of its partner, N = 21 | R(21) − 1 at T_c [10⁻⁴]: measured / calculated |
|---|---|---|---|---|---|---|
| 0.15 | 0.95493 / 0.97156 / 0.98081 | 0.99215 | 1.01096 (0.8) | – | 0.9811 / 0.9805 | -191.9 / -191.0 |
| 0.2 | 0.96649 / 0.97975 / 0.98686 | 0.99544 | 1.00648 (0.9) | – | 0.9872 / 0.9865 | -131.4 / -130.4 |
| 0.3 | 0.98297 / 0.99010 / 0.99387 | 0.99834 | 1.00264 (1.1) | – | 0.9945 / 0.9932 | -61.3 / -59.7 |
| 0.4 | 0.99347 / 0.99585 / 0.99743 | 0.99934 | 1.00147 (1.0) | – | 0.9984 / 0.9964 | -25.7 / -23.4 |
| 0.6 | 1.00469 / 1.00123 / 1.00054 | 0.99987 | 1.00004 (2.6) | 1.0018 / 1.0014 / 1.0011 | 1.0026 / 0.9985 | +5.4 / +4.7 |
| 0.8 | 1.00956 / 1.00330 / 1.00166 | 0.99997 | 1.00004 (2.1) | 1.0006 / 1.0005 / 1.0004 | 1.0053 / 0.9981 | +16.6 / +16.1 |
| 1 | 1.01169 / 1.00412 / 1.00208 | 0.99997 | 1.00003 (2.1) | 1.0004 / 1.0003 / 1.0003 | 1.0078 / 0.9964 | +20.8 / +20.8 |
| 1.4 | 1.01279 / 1.00446 / 1.00223 | 0.99993 | 1.00005 (2.1) | 1.0006 / 1.0005 / 1.0005 | 1.0139 / 0.9905 | +22.1 / +22.8 |
| 1.8 | 1.01269 / 1.00437 / 1.00215 | 0.99987 | 1.00006 (2.2) | 1.0007 / 1.0007 / 1.0008 | 1.0222 / 0.9821 | +21.0 / +22.8 |
| 2.2 | 1.01261 / 1.00444 / 1.00220 | 0.99990 | 1.00011 (2.2) | 1.0002 / 1.0004 / 1.0007 | 1.0330 / 0.9714 | +20.8 / +23.4 |
| 2.6 | 1.01296 / 1.00492 / 1.00260 | 1.00020 | 1.00035 (2.1) | 0.9989 / 0.9994 / 1.0001 | 1.0464 / 0.9588 | +23.3 / +26.7 |
| 3 | 1.01383 / 1.00597 / 1.00355 | 1.00099 | 1.00101 (2.0) | 0.9971 / 0.9980 / 0.9991 | 1.0623 / 0.9448 | +30.2 / +33.5 |
| 3.2 | 1.01447 / 1.00674 / 1.00427 | 1.00165 | 1.00161 (2.0) | 0.9962 / 0.9973 / 0.9987 | 1.0712 / 0.9373 | +35.7 / +39.0 |
| 3.4 | 1.01523 / 1.00769 / 1.00520 | 1.00254 | 1.00244 (1.9) | 0.9956 / 0.9969 / 0.9986 | 1.0808 / 0.9296 | +42.7 / +45.4 |
| 3.5 | 1.01566 / 1.00823 / 1.00574 | 1.00307 | 1.00294 (1.9) | 0.9955 / 0.9968 / 0.9987 | 1.0857 / 0.9257 | +46.8 / +48.5 |

For ξ ≤ 0.1 x̃_t is mixed with other levels and R is not formed. All numbers: T24. (Check of the extrapolated curvature: spectra with N = 21 computed at T_× for ξ = 2.6 and 3.4 change R(21) by at most 1.9·10⁻⁶.)

*What R tests.* Only the mean of each pair. If x_t = 4x_p + d and x̃_t = 4x̃_p − d, R is 1 for every d. At these sizes such a d exists: the single levels differ from 4x_p by up to 2 % at ξ = 1.8 and 8 % at ξ = 3.4 (N = 21, sixth column). The difference decays with the local exponents 1.48, 0.95, 0.62 at ξ = 1.0, 1.8, 2.6, where the AT line has 16x_p − 2 = 1.49, 0.86, 0.42 (T19). x_t/4x_p of the level alone, extrapolated with a free power, gives 1.0001, 1.0001, 1.0002, 1.0011, 1.0028 at ξ = 0.6, 0.8, 1, 1.4, 1.8; at larger ξ the decay is too slow for this (1.012, 1.040 at ξ = 2.6, 3.4). That d → 0 there is a result of the theory and of the fits, not of this test.

*Limits.* For 0.6 ≤ ξ ≤ 2.6 R approaches its limit with a power between 2.1 and 2.6, close to the N⁻² of T T̄ and the spin-4 currents, and the limits are 0.99987 to 1.00020 (N⁻²) and 1.00003 to 1.00035 (free power). Both assume a single power. The form R₀ + aN⁻² + bN^(−2x_p), which contains the slowest correction of the single levels, describes the same numbers as well (root mean square deviation at most 7·10⁻⁶), and its limits differ from 1 by up to 2·10⁻³ (4·10⁻⁴ at ξ = 1.0) (fifth column). **So on this part of the line (B) can be read off the raw spectra for the pair means, without a coupling, a computed coefficient or a prior, with this resolution; if the slow term is absent from R, as the calculation below says, the resolution is 4·10⁻⁴.** A violation of x_t = 4x_p in the pair mean that decays slowly would be seen as well: 0.01·(ℓ/20)^−0.3 in the mean of x_t and x̃_t (Section 6.3) would make R − 1 larger by 0.010 at ξ = 1.0, N = 21, where it is 0.002. What begins only at lengths well above 30 is not seen. For ξ ≤ 0.4 the local powers are smaller (0.8–1.1) and the two limits lie on the two sides of 1; for ξ ≥ 3 the limits with N⁻² are 1.0010, 1.0017, 1.0025, 1.0031, with a free power 1.0010, 1.0016, 1.0024, 1.0029 (ξ = 3, 3.2, 3.4, 3.5).

*Temperature.* T_× tends to the T_c of the reference fits: the difference at N = 21 lies between +11·10⁻⁶ (ξ = 0.001) and -162·10⁻⁶ (ξ = 3.5). This is no test of the AT line, because T_× → T_c follows from every difference x̃_p − x_p that vanishes for N → ∞; at T_c x̃_p is smaller than x_p by 0.4 %, 6.0 %, 11.9 % at ξ = 1.0, 2.6, 3.5 (N = 21). With a free power the limit of T_× agrees with the T_c of the fits to 13·10⁻⁶ or better for ξ ≥ 0.1 (no extrapolation at ξ = 0.6, where the sequence has an extremum); at ξ = 0.001, 0.005, 0.02 it misses it by -93, -57, -16·10⁻⁶, because there the local power still changes with N. R hardly depends on this choice of T: with T_c of the fit instead of T_× it changes by at most 0.0011 at N = 21. 

*Why this works, and why not at the ends.* The corrections calculated in Section 4, with the couplings of the fits in which (A)–(D) are imposed and without any free amplitude, give R(21) − 1 to within 3.3·10⁻⁴ at every ξ (last column of the table and lines in the figure; the couplings come from fits to the same levels, so this is an explanation and not a further test). The slowest correction of the single levels, γ² ∝ ℓ^(−2x_p), cancels in R: its larger part shifts x_p and x̃_p in opposite directions, and the rest satisfies S_t − S₀ = 4(S_p − S₀) to within 1.6 % for ξ ≥ 0.6 (4 % for all ξ), i.e. it acts like a change of x_p itself. For 0.6 ≤ ξ ≤ 1.8 the spin-4 currents (+29 to +45, in units 10⁻⁴ at N = 21) and T T̄ (-8 to -41) remain, both ∝ N⁻². For ξ ≤ 0.4 the coupling of T T̄ is large, because g² feeds it (-226 at ξ = 0.15); it decays as N⁻² ln N or N^(−2w), w = 1/x_p − 2, and no single power describes it. For ξ ≥ 2.6 the contributions of g (+15 to +48) and of γ (-16 to -51; orders γ²g² and γ⁴) are large, cancel only in part and decay slowly. At ξ = 3.4 the calculated R − 1, whose limit is 0, is still 13·10⁻⁴ at N = 101 and 6·10⁻⁴ at N = 1001. So the distance of the simple limits from 1 near the ends is what a theory with x_t = 4x_p gives at N ≤ 21.

*The other relations.* The analogous product (x_p + x̃_p)(x_plaq + x̃_plaq) for (C) has larger slow corrections of order γ² and reaches 1 in this simple way only near ξ = 0.6 (0.9998, 1.0000; T24). x_σ and c have no partner, but their corrections of spin 2 and 4 have opposite signs in the two lattice orientations. Averaged over the two orientations at equal circumference, at the limit of T_×, and extrapolated with ℓ⁻² from the two largest rows, they are x_σ = 0.1253, 0.1251, 0.1250, 0.1251, 0.1252 and c = 0.9999, 0.9997, 0.9997, 0.9999, 1.0003 at ξ = 0.3, 0.4, 0.6, 0.8, 1. So in the middle of the line (A), (D) and, for the pair means, (B) are visible nearly without analysis. Away from it this simple average is not enough: at ξ = 3.4 it gives x_σ = 0.134 and c = 1.049, because the corrections of order γ² that do not change sign decay only as ℓ^(−2x_p), and at small ξ the logarithms of the KT end remain. There the theory of Section 4 is needed.

![Ratio of the pair means at the temperature where x_p equals its partner level](fig/nofit.png)

(Left: points from the transfer matrix at T_×; lines: calculated corrections of Section 4 at T_c with (A)–(D) imposed, no free amplitude; their limit for 1/N² → 0 is 1. At the smallest N terms ℓ⁻⁴ and higher, which are not calculated, are visible. Right: limits obtained from the points alone; markers shifted by ∓0.055 in ξ; grey bars: range of the limits with the additional term N^(−2x_p).)

**Level 1 fits** (`checks7.py light`). Each quantity in each geometry is x + Σ_w A_w ℓ^{−w} with independent amplitudes A_w; x is common to the geometries and to a level and its partner, T_c is common to all. The partner levels (odd N) are treated as a third geometry with amplitudes of their own; they enter as x − c/12, and the amplitudes of c are those of the diagonal geometry. The exponents are 2x_p, 4x_p, 6x_p, n(16x_p−2) and n(1/x_p−2) for n = 1…4, 2x_p+1/x_p−2, 2, 2+2x_p, 4, 6 (those between 0.05 and 5.5; exponents closer than 0.02 are represented by one), with the x_p that the fit itself returns (iterated). At ξ = 3.2–3.5 the fit returns x_p = 0.121(16), 0.114(15), 0.11(4), and an x_p below 1/8 is not on the AT line: 16x_p − 2 would be negative and the slowest correction would drop out of the list (this happened in the previous version and made the errors far too small; third review). There x_p = 0.1285 is used in the exponents. **With it the level-1 fit gives no useful result at these fugacities** (x_t/4x_p = 1.08(13), 1.10(14), 1.1(4), c = 0.90(19), 0.87(19), 0.8(5); by the rule stated below these errors do not contain the widths of other priors with nearly the same evidence: for the previous version, without odd N, the reviewer found that such priors give 0.45 and 0.47 for the error of x_t/4x_p at ξ = 3.4 and 3.5, `reviews/review_M2_3b.md`), and the table of Section 1 contains no values (‡). At ξ = 0.005 it does not settle, because the set of distinct exponents changes with x_p; there the x_p used in the exponents differs from the returned one by up to 0.0068.
Two corrections that every conformal theory has are added with one free coupling each: T T̄, which shifts a level by U(x−c/12)²/(4ℓ²) (exactly, with the measured x, and with ℓ replaced by the effective length ℓ_e), and T²+T̄², which shifts it by ±2B(h²−h/4)/ℓ², h = x/2, with opposite sign in the two geometries.
No other relation between levels, geometries or amplitudes is used; the AT input is the list of exponents and the equal dimensions of a level and its partner. In a second version of the fit every partner level has a dimension of its own (second table of Section 1). (A relation between the amplitudes of a level and its partner, from charge conservation, was tried and dropped: `history.md`, item 16.) There are more amplitudes than data, so the result depends on the prior size of the amplitudes: their scale, and the ratio of the scale for x_t, x_plaq, x_σ′ to that for x_p, are chosen by the evidence, and the error includes the spread over all choices whose log-evidence is within 10 of the best, for ℓ ≥ 11 and ℓ ≥ 14, and shifts of x_p in the exponents. Full results: T2.
The coupling B is returned with an error below 4 at ξ = 0.3, 0.4, 0.8–3.4; there it is -3 to -10, against b_T = -8 to -20 in the reference fits (T5), although nothing in the level-1 fits enforces this. x_t itself lies between -1.4 (ξ = 0.15) and +0.5 (ξ = 0.8) level-1 errors from the reference fits; for ξ ≤ 0.4 it is lower at 9 of 9 fugacities (-1.2, -1.0, -0.8, -0.5, -0.0, -1.4, -1.0, -1.0, -0.9): powers alone do not describe the logarithms of the KT point well.

The level x_σ′ = 9/8, independent of ξ, is a further prediction of the AT line. The largest deviation of the fits from it is -1.7 errors (ξ = 0.15, -0.6 %); for 0.3 ≤ ξ ≤ 3.0 all values agree within 1.6 errors and 2.1 %. For ξ ≤ 0.2, where the logarithms of the KT point are strongest and a fit with powers only is least adequate, the deviations are +41.1 % (+1.0 errors), +14.5 % (+0.8 errors), +0.4 % (+0.1 errors), -0.2 % (-0.2 errors), -0.4 % (-0.9 errors), -0.6 % (-1.7 errors), -0.3 % (-1.2 errors).

## 4. Finite-size theory of the AT line

### 4.1 Operators [P, given the orbifold description, which is C]

The AT line is the S¹/Z₂ orbifold of a free boson. Vertex operators (n,m) have chiral momenta k_{L,R} = n√x_p ± m/(2√x_p), weights k²/2, i.e. dimension n²x_p + m²/(4x_p) and spin nm; the twist fields have dimensions 1/8 and 9/8. In the Ising language D_x ∝ s₁+s₂, D_y ∝ s₁−s₂, so polarization = s₁s₂ = (1,0), energy ε₁+ε₂ = (2,0), D_xD_y = ε₁−ε₂ = (0,1).
x_p = 1/2 at the KT point, 1/4 for two decoupled Ising models, 1/8 at the four-state Potts point.

Translations and rotations of the lattice allow the following terms in the action at T_c (a rotation by 90° changes the sign of (n,m) with n odd and multiplies spin s by i^s):

| operator | dimension | coupling | role |
|---|---|---|---|
| V = (4,0) for ξ ≥ 0.8 (x_p < 1/4), V = (0,2) for ξ ≤ 0.6 (x_p ≥ 0.249) | 2+w, w = 16x_p−2 or 1/x_p−2 | g | marginal at the Potts / KT point |
| the other of the two, Ṽ | D̃ = 16x_p or 1/x_p | g̃₀ | first order; splits x_plaq (Potts side) or x_t (KT side) from its partner |
| O: spin-2 quasi-primary descendant of the polarization | 2+x_p | γ | correction ℓ^{−x_p} (σ, row geometry), ℓ^{−2x_p} (all levels) |
| (1,2), spin 2 | x_p+1/x_p | g₁₂ | as O; important for ξ ≤ 1 |
| T T̄ | 4 | u | |
| T²+T̄² and the second spin-4 current W₄+W̄₄ | 4 | b_T, b_W | opposite sign in the two geometries |
| J³J̄³ of weight (3,3); two fields (5,1)+(1,5) of spin 4 | 6 | w₃₃; w₅₁, w₅₁′ | first order; the leading ℓ⁻⁴ terms |
| (3,0) descendant, (2,2), descendants of ε and V | 2+9x_p, 4x_p+1/x_p, 4+4x_p, 6+w | c₃, … | small, first order |

The rule is: n, m, spin s with m even (translations) and (−1)ⁿ i^s = 1 (rotation), only quasi-primary fields, only fields that are even under the Z₂ of the orbifold (products of two odd chiral fields are even: J J̄, J³J̄³, …). Up to dimension 6 the list is complete except for (3,2), the spin-2 descendant of (5,0) and, for ξ ≥ 2.2, (6,0) (dimensions 9x_p+1/x_p ≥ 6, 2+25x_p, 36x_p = 5.9–4.6); their effect is small ((6,0) with natural size: ≤ 3·10⁻⁵ in x_t/4x_p, second reviewer) and similar in shape to the free amplitudes of Section 4.5.

O is allowed although its spin is 2: the rotation by 90° changes the sign of the polarization and of e^{2iθ}. It is present with a coefficient of order one, and ℓ^{−2x_p} is the slowest correction for most of the line (ℓ^{−w} is slower near the ends: w = 16x_p−2 < 2x_p for x_p < 1/7, w = 1/x_p−2 < 2x_p for x_p > 0.366).
O = [c₁₁∂J + c₂J² − b/12]e^{iqφ} on the cylinder, q² = x_p, a = 3/(2(x_p+1)), c₁₁ = q(1−a), c₂ = ½−ax_p, b = 2x_p+½−3ax_p (from L₁O = 0; `check_algebra.py`). γ is the coupling of this un-normalised O, whose norm is N(x_p) = (1−2x_p)²/(2(1+x_p)).

### 4.2 Running couplings [N, given the CFT]

Normalisation ⟨VV⟩ = 1; the variable y = x_p on the Potts side (V = (4,0)) and y = 1/(16x_p) on the KT side (V = (0,2)) gives the same equations for y and g on both sides, w = 16y−2. With t = ln ℓ:

  dy/dt = −g²/8 + g⁴/8 + k₆g⁶, dg/dt = −wg − (3/2)g³ + k₅g⁵ + k₇g⁷, du/dt = −2u − (9/2)g² + r₄g⁴ + r₆g⁶ + r₈g⁸,
  db_T/dt = −2b_T − (5/4)g₁₂², db_W/dt = −(2+(3/2)g²)b_W − (5/24)g₁₂²,
  dγ/dt = −(x_p + d g²)γ − ½(ln N)′(dx_p/dt)γ, dg₁₂/dt = −(x_p+1/x_p−2)g₁₂,

with k₅ = 3/8, k₆ = −3ζ(3)/32 − 33/512 = −0.17715, k₇ = 3/16 + 4k₆ = −0.52108, r₄ = 8.00998, r₆ = −17.1002, r₈ = 37.804 (derivation below), and with the following additions. (The next order, k₈g⁸ in dy/dt, k₉g⁹ in dg/dt and r₁₀g¹⁰ in du/dt with k₈ = 0.36893, k₉ = 0.82280, r₁₀ = −85.27, is a variation in Section 5.3.)

*Potts side* (d = −0.66634). O² renormalises V: with the coupling g̃ = g·e^{hγ²}, h = 2.540, the flow of x_p has no term of order γ²g², so g is replaced by g̃ (and is called g in all tables); dg̃/dt contains 2hγ(dγ/dt)g̃ and −3.57·10⁻⁴γ⁴ (h, r_u, r_T, r_W were determined from the untwisted levels; the γ²g² coefficient of σ, computed later, has the same residues, Section 4.4). Further additions of order γ²g²: (r_u+9h)γ²g² in du/dt, r_Tγ²g² in db_T/dt, r_Wγ²g² in db_W/dt, with r_u = −24.04, r_T = −0.816, r_W = 0.287.

*KT side* (d = 13/24). V couples O and the (1,2) operator, which become degenerate at the KT point: −Mgg₁₂/√N in dγ/dt, −M√N gγ − (15/8)g²g₁₂ in dg₁₂/dt, M = √(1+x_p)/(2x_p).

Origin of the coefficients: −1/8 and −9/2 are residues of the second-order energies at w = 0 and w = 1; −3/2 follows from the third order (numerically −1.500003), +1/8 from the fourth order of four levels; r₄ from the poles of the fourth order at w = 1/2 (8.00998, weighted mean over four levels, single levels 8.00973–8.00998; exact value below). −5/4 and −5/24 are the residues of the (1,2) second-order sums at x_p+1/x_p = 3, and −3.57·10⁻⁴ is the residue of the fourth-order γ⁴ term at x_p = 1/6. h, r_u, r_T, r_W are the residues of the γ²g² coefficients at 2w+2x_p = 0 and 2 (Section 4.4); d and 15/8 are second-order energies of the states O and (1,2) at w = 0 (`hpt/dO.py`).

*Constants of the flow of V.* The scheme is fixed by three conditions: the first-order shift of the resonant level is g/√2 at every w, the coefficients of the flow do not depend on w, and the coefficients of the levels are regular at w = 0 and w = 1/n. The orders of g beyond those of the perturbative calculation are fixed by exact results for a lattice model on the same critical line, the XXZ chain H = Σ S^xS^x + S^yS^y + cos(πs)S^zS^z with s = w/(2+w). Its leading irrelevant operator is V with the same dimension 2+w. Lukyanov (cond-mat/9712314) gives the exact amplitudes of V and of T T̄ in its low-energy Hamiltonian (his λ and λ₊, β² = 1−s). In the normalisation used here they are, for N sites,

  g → g_a = (|λ|/√2)(2π/N)^w, λ = 4Γ(1+w/2)/Γ(−w/2) · [Γ(½+1/(2s)) / (2√π Γ(1+1/(2s)))]^w, and u_a = 2π cot(π/w)/N².

(1) *T T̄ coupling.* The solution of the third equation is u_a plus the particular solution Σ_n S_n g_a^{2n}/(2−2nw), where S_n is the coefficient of g_a^{2n} in r₂g² + r₄g⁴ + … . It is finite at w = 1/n only if S_n g_a^{2n} = −4/n there. For n = 1, g_a² = 8/9 and r₂ = −9/2, the value found before by perturbation theory. For n = 2, r₄ = 63/2 − 2/g_a⁴ = 8.00998, in agreement with the poles of the calculated fourth order. For n = 3 and 4 the same condition gives r₆ and r₈.
(2) *k₅ and k₇.* At imaginary coupling (g² < 0) the flow connects a fixed point w_UV < 0 with one at w_IR > 0. In the all-order flow quoted by Lukyanov (couplings g_∥, g_⊥) g_∥² − g_⊥² is constant and w = 2g_∥/(2−g_∥) at the fixed points, so 1/|w_UV| = 1/w_IR + 1. The flow written above satisfies this at relative order w² only for k₅ = 3/8, and at order w⁴ only for k₇ = 3/16 + 4k₆. The SU(2) symmetry of the KT point gives 0.366–0.378, in agreement with 3/8; the corresponding test with S₄ at the Potts point is not precise enough to decide (0.39–0.68, depending on the interpolation; Section 4.4).
(3) *k₆.* The levels of a finite chain are analytic in cos(πs), so the couplings at fixed N are even functions of s. Put t = 0 at g² = G₀ on the trajectory that ends at w, and let D(s) be the difference between ln g_a of Lukyanov and ln g_a obtained by following the flow from there. D must be w times a shift of t that is even in s, i.e. D/(s(1+s)) must be even. Its coefficient of s vanishes (to 5·10⁻¹²) with the 1/8 in dy/dt; its coefficient of s³ is −(4/3)ζ(3) − 11/12 − (128/9)k₆ and does not depend on G₀.

The same three steps one order higher give k₈ = (11 + 88ζ(3) + 24ζ(5))/384, k₉ = (7 + 128ζ(3) + 48ζ(5))/256 and r₁₀ = −85.268. All this is computed in `ttbar7.py` (`data/record7/ttbar.txt`).

*Status.* The amplitudes and the all-order flow are Lukyanov's results, not rederived here. That the couplings are even in s is an argument (the chain is analytic in cos(πs)), not a proof. It is supported by the vanishing of the first coefficient in (3), which tests the order s only, and by three further results: a reviewer derived all constants in a different way, by a regular change of variables that maps Lukyanov's flow onto the flow above, to 50 digits, with the same assumption (`reviews/review_M3d.md`); the same reviewer found that the conditions on S_n at n = 9–24, which are not used here, are satisfied better and better when the flow is extended to higher orders (deviation 5·10⁻⁹ with the constants up to k₁₃) and are not if an odd term is added; and the levels of the chain give k₅ and k₆ directly, but only to about 0.05 (Section 4.6). The closed forms were identified from the digits. No dimer data enter. The constants matter only for ξ ≤ 0.05 (Section 5.3).

The asymptotic x_p is the value of the flow after 80 e-folds of length. If the flow has then left the range of validity (x_p outside 0.1–0.55) or lies beyond the separatrix w = √2g − g²/2 of the Potts side, an asymptotic x_p does not exist (“runaway”), and ratios such as x_t/4x_p are formed with the running x_p(ℓ = 20).

### 4.3 Levels

Let e_j = x_j − c/12 in units 2π/ℓ (j = 0 ground state). Put s = +1 (row), −1 (diagonal), x_p(ℓ), g, γ,… at length ℓ. Without T T̄

  E_j = E₀ + X_j + C_jg + D_jg² + F_jg³ + H_jg⁴ − γ²(S_j−S₀) + E3_jγ²g + E4_jγ⁴ + R_jγ²g²
    + s[b_T(T_j + g²Q^T_j + γ²Q^{OT}_j + c_jg K_T) + b_W(W_j + g²Q^W_j + γ²Q^{OW}_j + c_jg K_W)] + ½(b_T²TT_j + 2b_Tb_W TW_j + b_W²WW_j)
    − g₁₂²S¹²_j − γg₁₂X¹²_j + first-order terms of g̃₀, c₃ and the descendants,

X_j = 1/8, x_p, 4x_p, 1/(4x_p) (the partner levels are treated below). First order: C = 1/√2 for the *resonant* level (x_t on the Potts side, x_plaq on the KT side), C_σ = √2·4^{−(2+w)}, zero otherwise. (Sign convention: g is defined by x_res = X + g/√2.) On the Potts side the term linear in g of x_t is used in the form (g̃/√2)·exp[(√2E3−h)γ² + (√2E5−E3²)γ⁴], which contains the computed orders γ²g and γ⁴g exactly; the linear form is one of the variations of Section 5.3. The γ⁴g coefficient E5 is known at x_p = 0.14 only (2.189 diagonal, −0.008 row; exponentiation of the γ²g term alone, E3²/√2, would give 1.756 and 0.370). For ξ ≥ 2.2 the difference E5 − E3²/√2 is taken as independent of x_p, with a free amplitude of width 0.25 for the error; for ξ ≤ 1.8 (x_p > 0.17, and a pole of E5 at x_p = 1/5) E5 = E3²/√2 is used with a free amplitude of width 1. R_j is what remains of the γ²g² coefficient after everything that the running couplings, x_p(ℓ) and the T T̄ dressing already contain has been removed; it is computed for the ground state and all levels on the Potts side. For σ on the Potts side the term linear in g is used as C_σg̃·exp[(E3_σ/C_σ−h)γ²], as for x_t. The spin-4 currents have the exact eigenvalues, with h the chiral weight of the level,

  T_j = 2(h² − h/4 + 27/2880), W_j = 2(4h² − h) (σ: 3/64),

and exact contact terms K_T = a⁴/12 − a²/24, K_W = a⁴/3 − 11a²/12 (a² = 2+w; c_j = 1/√2 resonant level, −½C_σ for σ), TT = 8h³−5h²+(39/40)h−81/2240, TW = 32h³−20h²+3h, WW = 128h³−80h²+(42/5)h−27/70 (σ: 129/17920, −15/256, 1569/4480).
In the row geometry the two components of σ are split in first order in γ and g₁₂,

  x_σ^± = x_σ ± [2γ(u₁ + b_TK^O_T + b_WK^O_W) + 2√2·4^{−(x_p+1/x_p)}g₁₂(1+…) − 2gγX^V − 2gg₁₂Z^V + G₃γ³ + G₃₁γ³g], u₁ = √2·4^{−x_p}[3c₁₁q/8 + c₂(q²/4+1/8) − b/12],

in the diagonal geometry the splitting vanishes by the reflection P. G₃ and G₃₁ are used on the Potts side. G₃₁ has a pole at x_p = 1/5, where the (3,0) descendant (coupling c₃) is resonant with γ³g; it is replaced by the finite combination r₃₁[γ³g − (γ³g)(20)(ℓ/20)^{−9x_p}]/(x_p−1/5), and the subtracted power belongs to the free amplitude c₃.

*Partner levels.* The couplings and all terms that leave |n⟩ in |n⟩ are the same as for the level itself; every contribution that turns |n⟩ into |−n⟩ changes its sign: E(partner) = E(level) − 2E^{off}. Which terms these are follows from charge conservation (O carries n = ±1, (4,0) n = ±4, (0,2) m = ±2, (1,2) n = ±1 and m = ±2). In detail:

- resonant level (x_t on the Potts side, x_plaq on the KT side): all computed terms with an odd number of factors g change sign (g/√2, g³, γ²g, γ⁴g, the contact terms c_jg), those with an even number do not;
- γ²: S_p has an off-diagonal part (two O of equal charge), computed with the same routine; the same holds for Q^{OT}_p, Q^{OW}_p and S¹²_p (`hpt/odd2.py`). γ⁴: x_p and x_t have off-diagonal parts, γ²g²: x_p (`hpt/oddp.py`);
- x̃_p: γ²g changes sign (E3 of x_p is purely off-diagonal). x̃_plaq on the Potts side: only the terms γg₁₂ and Ṽ change sign.

There is no ground state in the sector; the fitted quantity is E_j itself with E₀ from the same formulas, and c, f∞ common to even N. The ℓ⁻⁴, ℓ⁻⁶, … terms of the ground state and of the level are the same as for even N.

*Dual operator.* To first order Ṽ shifts x_plaq and its partner on the Potts side (x_t and its partner on the KT side) by ±g̃₀/√2 times a function that would be ℓ^{−(D̃−2)} at constant x_p. D̃ = 1/x_p (16x_p) follows the running x_p, including the shift cγ² = (hx_p/8)γ² of x_p by the second order of O, so the function used is exp(−∫(D̃−2)dln ℓ). Its further dressing is not computed: it is multiplied by 1 + Σ_k a_k(γ²−γ²(20))^k, k ≤ 3 (KT side: (g²−g²(20))^k, k ≤ 2), plus a relative ℓ⁻² term, with free a_k. At ξ = 3.4 the local exponent of x_plaq − x̃_plaq is 3.70, against 1/x_p − 2 = 5.79 (Section 3). The calculated function alone has the local exponent 4.72 there, i.e. it explains 51 % of the difference; the rest is supplied by the free polynomial in γ². So the size dependence of this term near the Potts end is fitted, not predicted. It hardly matters for x_t/4x_p (fit without the partner of x_plaq: T8). For σ the pure power is used.

*Terms g² at ξ = 0.6.* There w = 2.01, and D_jg² has a pole at w = 2, where g² feeds J³J̄³. It is replaced by the finite combination [D_j(w)g² − R_jg²(20)(ℓ/20)⁻⁴]/(w−2) with the known residue R_j; the subtracted power belongs to the free coupling w₃₃.

*Dimension 6.* With the chiral momenta k_L, k_R of a level (h = k²/2) and Z₃(k) = k³ − k/4, Z₅(k) = k⁵ − (5/6)k³,

  E_j ∋ ℓ⁻⁴ { w₃₃ Z₃(k_L)Z₃(k_R) + s [w₅₁(Z₅(k_L)k_R + k_LZ₅(k_R)) + 2w₅₁′k_Lk_R] }, and zero for σ and the ground state.

These are the exact zero modes (J³ is quasi-primary; on the cylinder J³ → k³ + 3(−1/12)k). There are three couplings for all levels and both geometries.

*Pole of Q^T, Q^W at w = 1.* There g²b_T and g²b_W feed the two spin-4 operators of dimension 6. The tables of Q^T_j and Q^W_j used in the reference fits do not contain this pole, r₁/(w−1) with r₁ proportional to the zero modes above ((r₁^T, r₁^W) = (0.055, −2.73) for x_t on the KT side): the term is left to the free amplitudes w₅₁, w₅₁′. That is right near w = 1 only; elsewhere the term varies as g²b and not as ℓ⁻⁴, which an earlier version of this text did not say. It was pointed out in `reviews/review_M3d.md`. The complete term is

  r₁ [g²b − (g²b)(20)·(ℓ/20)⁻⁴]/(w−1) = −2r₁ ∫₂₀^ℓ (ℓ′/ℓ)⁴ g²b d ln ℓ′,

finite at w = 1; the subtracted power belongs to w₅₁, w₅₁′. It is one of the variations of Section 5.3. It changes x_t/4x_p by at most 3.2·10⁻⁶ for ξ ≤ 0.05, 7.7·10⁻⁷ for 0.1 ≤ ξ ≤ 1.8 and 2.3·10⁻⁶ for larger ξ, always less than 6 % of the quoted error.

*Poles of S¹²_j* (corrected in version 11). The second-order coefficient of the (1,2) operator has three poles in the range used: at x_p+1/x_p = 3, where g₁₂² feeds the two spin-4 operators of dimension 4 (couplings b_T, b_W); at x_p+1/x_p = 4, where it feeds the two spin-4 operators of dimension 6 (w₅₁, w₅₁′); and at 2/x_p−2x_p = 6, where it feeds a scalar descendant of the energy operator (only x_p, x̃_p and σ). The flow of Section 4.2 contains the first one and returns +s·g₁₂²ρ_j(x_p)/(x_p+1/x_p−3) with ρ_j = (5/8)T_j+(5/48)W_j taken at the actual x_p. So what has to be added to it is

  −s·g₁₂² [S¹²_j + ρ_j(x_p)/(x_p+1/x_p−3)],

which is finite at the pole (S¹²_j: complete spin-4 coefficient). The couplings of the operators at the other two poles are free amplitudes of ℓ⁻⁴ and ℓ^{−2−4x_p} in the fits, but g₁₂² is a source of them as well. So the pole terms r₄g₁₂²/(x_p+1/x_p−4) and r₅g₁₂²/(2/x_p−2x_p−6) of the coefficient are replaced by

  −2r₄ ∫₂₀^ℓ (ℓ′/ℓ)⁴ g₁₂(ℓ′)² d ln ℓ′, −r₅ ∫₂₀^ℓ (ℓ′/ℓ)^{2+4x_p} g₁₂(ℓ′)² d ln ℓ′

along the calculated flow; the homogeneous solutions belong to the free amplitudes. (If g₁₂² were exactly proportional to ℓ^{−2(x_p+1/x_p−2)}, the first expression would be r₄[g₁₂² − g₁₂(20)²(ℓ/20)⁻⁴]/(x_p+1/x_p−4).) r₄ is proportional to the zero modes above. (For x_p, x_t, x_plaq in the row geometry r₄ = −0.0056, +0.2042, −0.0981: two couplings, fitted to x_p and x_t, reproduce the third to 1 %. For x_p r₅ = −0.0078, for σ −0.0007.) There is no free parameter in this term. Up to version 10 S¹²_j was used with constant residues subtracted at all three poles: then ρ_j(x_p) of the flow does not cancel the constant ρ_j at the pole, and the other two pole terms are missing where g₁₂² does not decay like the free amplitudes. In the coefficient of x_t (row geometry; the table without its pole terms is 0.56–0.38) the first part was −0.72, −0.66, −0.58, −0.52 at ξ = 0.15, 0.2, 0.3, 0.4, the second, before the ℓ⁻⁴ term is subtracted, −0.30, −0.38, −0.69, −2.37. At ξ = 0.6 (x_p < 0.262) the coefficient was left out altogether, although the flow returns its own part there, too. The first form of the correction used the power law in brackets instead of the integral. That is wrong next to the pole, at ξ = 0.4, because there g₁₂² falls with the power 3.67 between ℓ = 16 and 31 and not with 2(x_p+1/x_p−2) = 3.83 (χ² 11.0 instead of 5.2). A reviewer found this and the omission at ξ = 0.6 (`reviews/review_M3g.md`). Three small defects found in the same review were not corrected: the interpolation of the table between 11 values of x_p (S¹² of x_plaq at ξ = 0.4 is wrong by 0.03); a coefficient of c₃γ that is interpolated across its pole at x_p = 1/3 (ξ = 0.15; the ratios change by less than 0.05·10⁻⁵); and on the Potts side the pole of γ³g at x_p = 1/5, which is still treated with a power law instead of the integral (in fits of the reviewer with the integral and the reference priors x_t/4x_p and 4x_p·x_plaq change by at most 0.15·10⁻⁵ at ξ = 1, 1.4, 1.8 and 0.43·10⁻⁵ at ξ = 2.2, about 1 % of their posterior errors or less, and χ² by at most 1.4; `reviews/review_M3g.md`). With the closed formulas instead of the table, in the reviewer's own program, x_t/4x_p and 4x_p·x_plaq differ from the reference fits by at most 2.4·10⁻⁷ at ξ = 0.15–0.6.

*T T̄* is treated exactly: e_j(ℓ) = E_j(1+uE_j/4), ℓ = ℓ_e(1+uE_j/4), couplings and E_j taken at ℓ_e (Burgers equation for constant uℓ²; for running u the form is confirmed by the cancellation of the fourth-order poles at w = 1).

*Second order.* For a perturbation Φ (zero-momentum mode)

  S_j(Φ) = Σ_k |⟨k|Φ|j⟩|²/(E_k−E_j) = (1/4π)∫d²z/|z|² ⟨j|Φ(1)Φ(z)|j⟩, analytically continued in the exponents (power divergences only shift T_c, x_p and f∞).

For V these are sums of products of Pochhammer ratios, for O the correlator is e^{iqφ}-exchange times polynomials from c₁₁∂J+c₂J²−b/12, and all integrals are Gamma functions (untwisted) or products of ₂F₁ at ½ (twisted sector). With O the geometry enters as S = s·S^{same chirality} + S^{mixed}: rotation by 45° multiplies O by i and Ō by −i. D_j = −(S_j(V)−S₀(V)) − X_j′(y)/(16w) − (9/4)(h²−h/12)/(w−1): the poles at w = 0 (running of x_p) and w = 1 (T T̄) are already contained in the flow.
Terms with one spin-4 zero mode B: Σ_{k,l}⟨j|Φ|k⟩(B_{kl}−B_jδ_{kl})⟨l|Φ|j⟩/(E_k−E_j)² = same integral with B inserted and weight −ln|z|, plus a contact term (the double pole of B(w)Φ(z)), because ∫d²w (w−z)^{−2} differs between time-ordered and rotation-invariant regularisation.

*Third to fifth order* (F, H for V³, V⁴; E3 for O²V; E4 for O⁴; R for O²V²; E5 for O⁴V; for the splitting of σ G₃ for O³, G₃₁ for O³V) are 2-, 3- and 4-fold complex integrals. They are factorised into ordered real integrals (Kawai–Lewellen–Tye), done by sector decomposition with an infrared regulator r (`hpt/kjs.py`, `hpt/kjs2.py`). The coefficients of 1/r, 1/r², … must cancel. This is a test of the bookkeeping, not of the numerical accuracy: with too few contour points the poles still cancel to 10⁻¹⁰ while the finite part is wrong by 0.1; the accuracy is judged by changing the number of points. For the levels |n⟩ ± |−n⟩ (x_p, x_t) all assignments of the charges to the operators have to be summed, because single terms depend on the direction in which the regulator is removed. In the twisted sector (`hpt/ktw.py`, `hpt/ktw4.py`, `hpt/v4s.py`) the correlators are products of powers of s_i ± s_k, s = √z; the change of sign of s_i is the change of sign of the charge i, so the sum over charges turns the integral into one over the whole s plane, which is factorised in the same way.
*Range of the tables of F and H.* F and H were computed for w ≤ 1.3 (those of σ for w ≤ 1.7). For 1.3 < w < 1.8 the programs use the last value, for w > 1.8 (ξ = 0.6) these terms are left to the free amplitudes. Two fugacities lie between: ξ = 0.3 and 0.4 with w(20) = 1.41 and 1.64. There the value used is not a computed coefficient. H of x_t has a pole at w = 3/2, where g⁴ ∝ ℓ⁻⁶ (four operators V produce operators of dimension 8). Extrapolated from the tables, its residue is 1.6–1.7, that of x_plaq 0.2–0.3, those of x_p and of the ground state are below 0.01 (`pole32.py`). Near the pole g⁴ and ℓ⁻⁶ are almost the same function and only their sum is finite, so the tables cannot simply be continued. A variation of Section 5.3 therefore leaves the difference free. It changes x_t/4x_p by 2.9·10⁻⁶ and 1.3·10⁻⁷ and 4x_p·x_plaq by 8.8·10⁻⁷ and 2.2·10⁻⁶, at most 14 % of the quoted error. χ² falls by 4 and 3, and imposing (A)–(D) raises it by 0.5 and 0.1 instead of 0.3 and 0.1. (Earlier versions did not mention this gap; it was pointed out in `reviews/review_M3e.md`. The low-parameter fits at these two fugacities use the last value, too. There a free g⁴ coefficient of x_t moved x_t/4x_p by 6.1 and 2.4·10⁻⁵ towards 1, 1.2 and 1.0 quoted errors of level 2, in a test with version 10, `reviews/review_M3f.md`.)

*Level crossing at the close-packed end (ξ ≤ 0.1).* At the KT point the energy level (4x_p → 2) and the lower of the two levels formed by the marginal operators ∂φ∂̄φ and V (→ 2; called the marginal-operator level, E_m) belong to one SU(2) multiplet, so their distance vanishes there up to lattice corrections ∝ ℓ⁻². They have the same lattice symmetry, and the same corrections mix them. The two levels are separated before the fits (`twolevel7.py`). At every size

  E₁,₂ = (E_t + E_m)/2 ∓ ½(δ² + 4M²)^{1/2}, δ = E_m − E_t = [D₁c + D₂c² + D₃c³](1 + r/ℓ²) + u/ℓ + v/ℓ², M = (A + B ln(ℓ/20))ℓ⁻²(1 + μ(1/x_p − 2)),

where c = (1/x_p − 2)² is the distance from the KT separatrix, D₁, D₂, D₃ are polynomials in ln ℓ common to the two geometries, and r, u, v, A, B are different for them. x_p only labels the curves; no relation for x_t is used. The model has 18 parameters and is fitted to the 60 measured distances E₂ − E₁ for ℓ ≥ 11 at ξ = 0.001, 0.005, 0.02, 0.05 (between 0.0032 and 0.24): root mean square deviation 0.7 %, largest 2.7 %. At ξ = 0.001 (table) δ is negative for N ≤ 16 (diagonal) and L ≤ 12 (row): there the lowest level is mainly the marginal-operator level. M is much larger in the diagonal geometry (at ξ = 0.001 0.0048 against 0.0001 at ℓ ≈ 22); in the row geometry it changes sign near L = 22. *Check with data that are not fitted:* by the Hellmann–Feynman theorem (dE₁/dT − dE₂/dT)/(dx_p/dT) = a cos ψ − c sin ψ, cos ψ = δ/(E₂−E₁), with slowly varying a and c. With ψ from the distances, 7 parameters for a and c describe 60 values between -2.62 and 1.60 with a root mean square difference of 0.065 (largest 0.17). The ratio follows the angle ψ through the crossing. S = E_t − E₁ is added to the measured lowest level; for ℓ ≥ 16 it is at most 1.3·10⁻² at ξ = 0.001, 5.7·10⁻³ at 0.005, 1.2·10⁻³ at 0.02 and 4.3·10⁻⁴ at 0.05. Its error consists of the posterior error of the model and the differences to 14 variations of it. It enters the fits as a covariance between the sizes: 5–10 functions of the size (singular vectors), each with a free amplitude of width one. At ξ = 0.1 M is extrapolated and 30 % of S are added to the error. All sizes: T23. The earlier versions of this work used the second-order form S = M²/Δ with a common free amplitude for both geometries; at ξ = 0.02, 0.05 and 0.1 this changes x_t/4x_p by only +0.3, +0.6, +0.1·10⁻⁵ (variation “mixing amplitudes free”), at ξ ≤ 0.005 it is wrong.

| ξ | geometry | N or L | E₂ − E₁ | δ = E_m − E_t | M | cos ψ | S = E_t − E₁ [10⁻⁵] | ratio of derivatives, measured | from ψ |
|---|---|---|---|---|---|---|---|---|---|
| 0.001 | diagonal | 12 | 0.01942 | -0.00642 | +0.00910 | -0.332 | 1294(57) | -2.622 | -2.618 |
| 0.001 | diagonal | 14 | 0.01328 | -0.00311 | +0.00644 | -0.235 | 820(34) | -2.623 | -2.618 |
| 0.001 | diagonal | 16 | 0.00956 | -0.00090 | +0.00477 | -0.094 | 523(24) | -2.535 | -2.537 |
| 0.001 | diagonal | 18 | 0.00731 | +0.00067 | +0.00365 | +0.091 | 332(21) | -2.310 | -2.327 |
| 0.001 | diagonal | 20 | 0.00602 | +0.00184 | +0.00288 | +0.304 | 210(18) | -1.920 | -1.957 |
| 0.001 | diagonal | 22 | 0.00539 | +0.00274 | +0.00232 | +0.509 | 132(17) | -1.408 | -1.462 |
| 0.001 | row | 12 | 0.00711 | -0.00111 | +0.00358 | -0.153 | 410(46) | -2.181 | -2.343 |
| 0.001 | row | 14 | 0.00424 | +0.00091 | +0.00201 | +0.221 | 165(21) | -1.859 | -1.891 |
| 0.001 | row | 16 | 0.00315 | +0.00224 | +0.00113 | +0.704 | 47(11) | -0.765 | -0.695 |
| 0.001 | row | 18 | 0.00333 | +0.00318 | +0.00061 | +0.934 | 11(7) | +0.451 | +0.414 |
| 0.001 | row | 20 | 0.00390 | +0.00387 | +0.00029 | +0.989 | 2.1(24) | +1.108 | +0.991 |
| 0.001 | row | 22 | 0.00446 | +0.00440 | +0.00008 | +0.999 | 0.2(25) | +1.429 | +1.277 |
| 0.001 | row | 24 | 0.00493 | +0.00483 | -0.00005 | +1.000 | 0(6) | +1.599 | +1.431 |

(ξ = 0.001. The measured ratio is (dE₁/dT − dE₂/dT)/(dx_p/dT); it is not used in the fit.)

![Level crossing at ξ = 0.001](fig/crossing.png)

(Levels relative to the mean of the two; different vertical scales.)

*Check without a fit* (`twolevel0.py`; the idea is that of the reviewer of this section, `reviews/review_M3b1.md`). At ξ = 0 the winding number is conserved and the two lowest levels of this sector do not mix. Their distance at T_KT is the splitting of the multiplet by the lattice. The basis (E_t, E_m) of the AT line and the basis at ξ = 0 differ by a permutation of the three SU(2) axes, i.e. by a rotation of the two-dimensional space by 120°. To leading order in ξ the lattice therefore contributes −½ of this distance to δ and √3/2 of it to 2M; there is no free parameter. With this M the measured distances E₂ − E₁ at ξ = 0.001 and 0.005 give δ and S directly:

| ξ | geometry | N or L | distance at ξ = 0, T_KT [10⁻⁵] | M from it [10⁻⁵] | M of the two-level model | S from it [10⁻⁵] | S of the two-level model |
|---|---|---|---|---|---|---|---|
| 0.001 | diagonal | 12 | 2105 | 911 | 910 | 1305.9 | 1294(57) |
| 0.001 | diagonal | 14 | 1489 | 645 | 644 | 823.6 | 820(34) |
| 0.001 | diagonal | 16 | 1100 | 476 | 477 | 517.3 | 523(24) |
| 0.001 | diagonal | 18 | 842 | 364 | 365 | 339.4 | 332(21) |
| 0.001 | diagonal | 20 | 663 | 287 | 288 | 209.6 | 210(18) |
| 0.001 | row | 16 | 268 | 116 | 113 | 51.1 | 47(11) |
| 0.001 | row | 18 | 129 | 56 | 61 | 9.7 | 11(7) |
| 0.001 | row | 20 | 37 | 16 | 29 | 0.7 | 2.1(24) |
| 0.005 | diagonal | 12 | 2105 | 911 | 900 | 586.5 | 568(36) |
| 0.005 | diagonal | 14 | 1489 | 645 | 637 | 259.5 | 252(19) |
| 0.005 | diagonal | 16 | 1100 | 476 | 471 | 123.3 | 121(11) |
| 0.005 | diagonal | 18 | 842 | 364 | 361 | 64.2 | 63(7) |
| 0.005 | diagonal | 20 | 663 | 287 | 284 | 36.2 | 36(5) |
| 0.005 | row | 16 | 268 | 116 | 112 | 8.5 | 7.7(19) |
| 0.005 | row | 18 | 129 | 56 | 60 | 1.7 | 2.0(11) |
| 0.005 | row | 20 | 37 | 16 | 28 | 0.1 | 0.4(5) |

All 16 values of S for 16 ≤ ℓ ≤ 28 (N, L ≤ 20, where spectra at ξ = 0 exist) agree with the two-level model within 0.6 of its errors. The only assumption about x_t in this analysis is that δ vanishes at the KT point up to lattice terms, i.e. that x_t = 2 there; the reviewer left an offset free, found 0.0006(6) to 0.0015(8) depending on the form of the fit, and S changed by less than 10⁻⁴.

*How much depends on this analysis?* If the error of S is multiplied by 100, the energy levels at the sizes near the crossing have practically no weight in the fits of Section 5. Then x_t/4x_p = 1.0000(5), 0.99996(12), 0.99998(5) at ξ = 0.001, 0.005, 0.02, against 0.99996(8), 0.99993(6), 0.999977(26) in the reference fits (posterior errors; `efscan7.py`). So the two-level analysis improves the precision, but the result does not rest on it.

### 4.4 Tests of the coefficients

| test | result | output |
|---|---|---|
| S_j(O) from mode sums, from closed forms, from explicit Fock-space sums (first reviewer) | equal to 2·10⁻⁸; 6 decimals (Fock) | `data/tests/crossb_test.txt`, review M2-1 |
| B = L₀ inserted: must reproduce the second-order sum | equal to 10⁻¹² | `data/tests/crossb_test.txt` |
| κ of dg/dt (exact −3/2 by self-consistency of the flow) | −1.500003 | `data/tests/kappa.txt` |
| fourth-order integrals: scalar perturbation of dimension 1 = free massive Dirac fermion, two boundary conditions | 0.5258945, 1.2766453 (exact 0.5258951, 1.2766685) | `data/tests/ff4.txt` |
| residues at w = 0 of Q^T, Q^W = running of x_p and b_W, six levels | agree (all digits shown) | `hpt/crossb.py test`, `data/tests/crossb_test.txt` |
| flow at the KT point, SU(2): on w = √2g − g²/2 the operators O and (1,2) form a multiplet that splits into J = 2 and J = 1; ratio of the first-order anomalous dimensions; commutator of the first- and second-order matrices | −0.60000 (exact −3/5); 9·10⁻⁹ | `data/tests/flow.txt` |
| flow at the Potts point, S₄: x_σ = x_p on the same line, second order in g | −0.144967, −0.144964 | `data/tests/flow.txt` |
| E3: change when the regulator is removed in another direction; largest coefficient of 1/r | 4·10⁻¹⁰; 6·10⁻¹² | `data/tests/tables.txt` |
| E4: two different quadratures at x_p = 0.145 | ground state 2·10⁻⁵, x_t 3·10⁻⁸ (x_p itself: 1.3·10⁻⁴ between two settings) | `data/tests/tables.txt` |
| γ²g² of four levels in two geometries (112 values): poles at x_p = 1/8, 2/17, 3/17 and w = 1 described by one set of numbers h, r_u, r_T, r_W; h from single levels | weighted rms 0.75; 2.5437 (x_p), 2.5402 (x_plaq), 2.5402 (x_t) | `data/tests/taboovv.txt` |
| E5 (four-fold integral, x_p = 0.14): coefficients of 1/r³, 1/r², 1/r and the imaginary part, which must vanish | 4·10⁻¹¹, 3·10⁻⁵, 2·10⁻⁵; 2·10⁻³ (comparison of three quadratures: `history.md`, item 14 (d)) | `data/tests/tables.txt` |
| separatrix of the flow, w = √2g + a₂g² + a₃g³ + a₄g⁴: x_p = lower x_plaq at the KT point (SU(2)) and x_p = x_σ at the Potts point (S₄), from the g¹–g⁴ tables; invariance of the line under the flow requires a₂ = −1/2, a₃ = −√2/8, a₄ = k₅/5 + 1/20 | a₂ = −0.500000 at both ends; a₃ = −0.17679 (KT), −0.176775 (Potts), exact −0.176777; k₅ = 0.366–0.378 from the KT point, from the Potts point 0.39–0.41 with the highest degree of the interpolation and 0.39–0.68 in all versions (not precise), exact 3/8 | `sym7.py`, `data/record7/sym.txt` |
| exact constants of the flow of V (Section 4.2): r₂, r₄ from the poles of the exact T T̄ amplitude against the perturbative values | −4.500000 (−9/2); 8.00998 (8.00998, weighted mean over four levels, single levels 8.00973–8.00998) | `ttbar7.py`, `data/record7/ttbar.txt`; `hpt/r4fit.py` |
| the same constants k₄–k₉ from a regular change of variables that maps Lukyanov's all-order flow onto the flow of Section 4.2 (reviewer's derivation) | 50 digits | review M3d |
| k₈, k₉ with the method of Section 4.2 against the closed forms of the reviewer | 0.36891, 0.82274 against 0.368925, 0.822796 | `ttbar7.py` |
| (1,2) sums: twisted routine against S(V), S(O) | agree | `data/tests/cross12_test.txt` |
| residues of S¹²_j at x_p+1/x_p = 3 against (5/8)T_j+(5/48)W_j, five levels; residue for x_plaq at x_p+1/x_p = 4 against the zero modes of the dimension-6 operators fitted to x_p and x_t | equal to 8·10⁻⁶; to 1 % with the interpolated table (equal with the closed formula, `reviews/review_M3g.md`) | `data/record7/pole12.txt` |
| σ, twisted sector: second order O², V² by the routine for the higher orders against the closed forms | equal to 10⁻⁹ | `data/tests/ktw.txt` |
| σ: scalar perturbation of dimension 1 = free massive Dirac fermion with twisted boundary condition: third order, fourth order | 1·10⁻⁸ (exact 0); 0.3005132 (exact ζ(3)/4 = 0.3005142) | `data/tests/ktw.txt` |
| σ: γ²g² in both geometries, 11 values of x_p: after subtraction of the terms contained in the flow (constants from the other levels) no pole is left at x_p = 1/8, 2/17, 3/17; residue at 3/17 fitted / predicted | row 0.0067 / 0.0069, diagonal −0.0280 / −0.0277 | `data/tests/rs.txt` |
| σ: second order in g (six values of w), in γ (five values of x_p, both geometries), and the terms X^V (gγ) and Z^V (gg₁₂) of the splitting (three values each) from a separate program, the one used for the levels of Section 5.7, against the tables of the fits | equal to 1.3·10⁻⁷, 3·10⁻⁸, 1.5·10⁻⁷, 5·10⁻⁷ | `data/record7/twist58.txt` |
| σ: g³ at the Potts point from S₄ symmetry (x_σ = x_p) against the integrals; poles at w = 0, 1/2, 1 | −0.0431, −0.0429; cancel | `data/tests/v4s.txt` |
| third order, x_p = 0.14: γ²g of x_t, x_p, x_σ in both geometries and γ³ of the splitting of σ, calculated independently from the definitions by a second program with other methods (written by a fresh-context AI agent of the same model, Claude Opus 5.6, that was given only the definitions, not the code or the values) | all 7 numbers agree to 5·10⁻⁷ or better (relative) | `reviews/coeff_check.md` |
| partner levels: off-diagonal part of S_p from the closed form and from the routine for the spin-4 cross terms; direct + off-diagonal part of the γ⁴ and γ²g² integrals against the tables of the even levels | S_p: 7·10⁻⁶ (closed form interpolated in x_p); γ⁴ of x_t at x_p = 0.145 and of x_p at 0.16: ≤ 1·10⁻⁹; γ²g² of x_p at 0.15: 5·10⁻⁸ | `hpt/odd2.py`, `data/tests/oddp.txt` |
| zero modes of the dimension-6 fields: residue of the g² coefficient at w = 2 against (4/9)Z₃(k_L)Z₃(k_R), four levels, σ and ground state; residues of Q^T, Q^W at w = 1 against the two spin-4 zero modes (2 numbers for 4 levels) | equal to 10⁻⁴; exact | `data/tests/w6.txt` |

These coefficients are numbers from convergent expansions with such checks, not proofs: label **[N]**. Section 4.6 tests the coefficients of the KT side (flow, g², g⁴, T T̄, spin-4 currents) on exact levels of another model. The third-order coefficients on the Potts side have been confirmed by an independent calculation (table), those of fourth and fifth order only by the tests listed, those of the KT side by these tests and by the comparison of Section 4.6. The error budget covers mistakes in the latter: each group (F and H; E4; E5; R_j; the σ coefficients in γ) is removed and replaced by free amplitudes in one of the variations of Section 5.3. Errors found late in this work (E3 wrong by up to 7 %, E4 by up to 60 %, the exponent of the Ṽ term in x_plaq; `history.md`, items 11 and 16) show that agreement of the fits with the data does not test every coefficient.

### 4.5 What is not computed

The g³ and g⁴ coefficients at ξ = 0.3 and 0.4 (w = 1.41, 1.64; the tables end at w = 1.3, Section 4.3); g⁵ and higher powers of g in the levels (in the flow: k₈g⁸, k₉g⁹, r₁₀g¹⁰ and higher; these three are a variation of Section 5.3); γ⁶ and higher powers; on the KT side also γ²g, γ²g² and γ⁴ of σ; γ²g² for x_p > 0.17; γ⁴g of σ and γ⁶g, γ⁸g; γ⁴g of x_p, x_plaq and c (a free amplitude of width 0.1 for it changes x_t/4x_p by less than 10⁻⁴ at ξ = 1.8, 2.6, 3.2; it is not part of the reference fits); γ⁴g²; products of three couplings with g₁₂ or b_T (g₁₂²g, γg₁₂g, g₁₂³, b_Tγg₁₂, b_Tg₁₂², b_Tg³, b_Tγ²g, b_Tγ⁴); γ⁵, γg², g₁₂g² in the row splitting of σ, on the KT side also γ³; the remaining ℓ⁻⁴ terms (products of the dimension-6 couplings, b_T² or the descendants with g or γ²) and all terms ℓ⁻⁶, ℓ⁻⁸, ℓ⁻¹⁰.
In the reference fits each of them has a free amplitude per level (and per geometry, except for pure g^n and b_Tg³, whose geometry dependence is fixed by symmetry) with a Gaussian prior "coefficient of order one times the product of the couplings" (Section 5.1). Exception: g⁷ and higher powers have none; they matter only next to the close-packed end, where g ≈ 0.38 at ℓ = 16, and are one of the variations of Section 5.3. The g⁶ amplitude of x_t on the KT side has a wider prior than that of the other levels (10 instead of 2): the g⁴ coefficient of this level grows from −0.5 at w = 0 to −3.0 at w = 1.2 (pole at w = 3/2), and the g⁶ coefficient must be expected to grow as well; by power counting it has a pole at w = 4/3 (g⁶ ∝ ℓ⁻⁸), next to ξ = 0.3 (w = 1.41). At small w it is small (Section 4.6), and the first reason for the wider prior, a coefficient of −5 to −9 in a first comparison with the chain, no longer holds (`history.md`, item 26 (h)). With width 2 x_t/4x_p changes by at most 1.1·10⁻⁶ for ξ ≤ 0.1 and 4.6·10⁻⁶ for 0.15 ≤ ξ ≤ 0.6. The rise of χ² with (A)–(D) imposed changes most at ξ = 0.15, from 0.9 to 1.4 (not counted: ξ = 0.02, where the free fit has two minima). ln E with width 2, relative to width 10, is −0.0 … +1.4 with free deviations and +0.0 … +1.4 with (A)–(D) imposed; the data hardly distinguish the two widths (`kside7.py`). Terms that vanish by charge conservation are left out: an odd number of factors g without γ occurs only in the resonant level and σ; γ²g and b_Tγ²g on the Potts side only in x_p, x_t and σ, on the KT side only in x_plaq and σ; g₁₂³ only in σ.
For a partner level the amplitude is that of the level itself with the same or the opposite sign when charge conservation allows only one kind of contribution, and an independent amplitude with the same prior when both kinds occur (e.g. γ⁶ and γ⁴g² of x_p and x_t). The terms γ⁴g, γ⁶g, γ⁸g of x_t belong to the first kind except for the contribution of four O of equal charge; for the latter there is an additional independent amplitude of 0.05 times the natural width (the corresponding part of the γ⁴ coefficient of x_t is 0.003–0.007, and 0.001–0.002 next to its pole at x_p = 1/6). All relations are switched off in one of the variations of Section 5.3.

### 4.6 Test on the XXZ chain

The theory of the KT side can be tested on a model in which everything is known. In the periodic XXZ chain the lowest levels with S^z = 0, 1, 2 correspond to the ground state, x_p = 1/(2+w) and x_t = 4x_p; the last relation is exact there. The levels follow from the Bethe ansatz for chains of up to 2048 sites with about 13 digits. The amplitudes of V, T T̄ and the spin-4 currents are known exactly (Lukyanov; λ₋ for the currents), so the comparison has **no free parameter**: g(N) and x_p(N) are obtained by following the flow of Section 4.2 from N = ∞ to finite N, u from the same equation, and the levels from the tables of Section 4.3 (`xxz7.py`, `data/record7/xxz.txt`).

Exact level minus theory for the levels e_j = x_j − c/12 (w: value at N = ∞; the coupling g decreases with N as given):

| w | g at these N | level | N = 32 | N = 128 | N = 512 | N = 2048 |
|---|---|---|---|---|---|---|
| 0.09 | 0.169; 0.120; 0.093; 0.075 | x_t − c/12 | −2.4·10⁻⁴ | −6.9·10⁻⁶ | −2.0·10⁻⁷ | +1.4·10⁻⁸ |
|  |  | x_p − c/12 | −3.2·10⁻⁶ | −1.5·10⁻⁸ | +3.5·10⁻⁸ | +1.4·10⁻⁸ |
|  |  | −c/12 | −3.2·10⁻⁷ | −1.2·10⁻⁷ | −1.6·10⁻⁸ | −2.5·10⁻⁹ |
| 0.22 | 0.152; 0.100; 0.070; 0.050 | x_t − c/12 | −2.1·10⁻⁴ | −5.0·10⁻⁶ | −1.6·10⁻⁷ | −7.0·10⁻⁹ |
|  |  | x_p − c/12 | −2.6·10⁻⁶ | −5.1·10⁻⁸ | +6.9·10⁻¹⁰ | +1.8·10⁻¹⁰ |
|  |  | −c/12 | +1.2·10⁻⁷ | −3.2·10⁻⁸ | −4.5·10⁻⁹ | −7.3·10⁻¹⁰ |
| 0.42 | 0.114; 0.061; 0.034; 0.019 | x_t − c/12 | −1.4·10⁻⁴ | −2.3·10⁻⁶ | −4.1·10⁻⁸ | −7.8·10⁻¹⁰ |
|  |  | x_p − c/12 | −1.3·10⁻⁶ | −2.1·10⁻⁸ | −4.0·10⁻¹⁰ | +1.2·10⁻¹¹ |
|  |  | −c/12 | +4.7·10⁻⁷ | +1.9·10⁻⁹ | −6.2·10⁻¹² | +2.2·10⁻¹¹ |
| 0.6 | 0.081; 0.035; 0.015; 0.007 | x_t − c/12 | −8.9·10⁻⁵ | −9.7·10⁻⁷ | −1.1·10⁻⁸ | −1.6·10⁻¹⁰ |
|  |  | x_p − c/12 | −5.6·10⁻⁷ | −4.4·10⁻⁹ | −4.5·10⁻¹¹ | −1.2·10⁻¹² |
|  |  | −c/12 | +5.2·10⁻⁷ | +2.9·10⁻⁹ | +2.1·10⁻¹¹ | +1.3·10⁻¹¹ |

(Bethe ansatz against exact diagonalisation for N = 10: all differences below 2·10⁻¹³.) At N = 2048 the theory is wrong by at most 1.4·10⁻⁸ for x_t − c/12, 1.4·10⁻⁸ for x_p − c/12 and 2.5·10⁻⁹ for the ground state in these examples (6 values of w from 0.09 to 0.6), although x_p and the couplings still run there. (Closer to w = 0 the difference grows slowly: 2.7·10⁻⁸ at w = 0.03, `reviews/review_M3f.md`; the smallest w of the dimer fits is 0.06.) The difference is largest for x_t at small N. It is described by a term c g²/N² with c ≈ −8 to −20. Such a term is allowed for the chain, whose Hamiltonian is not isotropic (operators of spin 2, e.g. a descendant of V), and forbidden on the square lattice by the fourfold rotation symmetry. The reviewer of this section tested this explanation with the isotropic six-vertex model, which has the same Bethe roots, g_a and u_a but no operators of spin 2 (`reviews/review_M3d.md`): there the coefficient is about −0.5 instead of −10 to −19 (w = 0.42–0.75, N = 128), and below 0.2 in absolute value when the pole of Q^T and Q^W at w = 1 (Section 4.3) is restored.

*Range of the test.* g is at most 0.17 for N ≥ 32, while in the dimer fits at ξ ≤ 0.05 g is 0.32–0.38 at ℓ = 16. There the orders beyond the ones used are less negligible; they are covered by variations (Section 5.3). The second spin-4 current is hardly tested, because its amplitude is small in the chain.

Coefficient h of g⁶ in "exact minus theory" (here four amplitudes per level are fitted: h g⁶ + h₈g⁸ + c g²/N² + a/N⁴, N = 48–1024), with r₆ = 0 and with the exact value:

| w | 0.24 | 0.26 | 0.28 | 0.3 | 0.315 | 0.35 | 0.36 | 0.37 | 0.38 |
|---|---|---|---|---|---|---|---|---|---|
| x_t, r₆ = 0 | −22.0 | −31.1 | −40.4 | −62.2 | −95.4 | +110.7 | +67.8 | +47.8 | +36.7 |
| x_t, r₆ = −17.10 | −0.3 | −0.4 | −0.5 | −0.7 | −1.0 | −0.8 | −0.9 | −1.2 | −1.3 |
| x_p, r₆ = 0 | −0.86 | −1.26 | −1.64 | −2.54 | −4.07 | +4.76 | +2.96 | +2.13 | +1.67 |
| x_p, r₆ = −17.10 | +0.07 | +0.07 | +0.07 | +0.07 | +0.05 | +0.05 | +0.05 | +0.04 | +0.05 |
| ground state, r₆ = 0 | −0.09 | −0.10 | −0.12 | −0.16 | −0.30 | +0.26 | +0.15 | +0.09 | +0.07 |
| ground state, r₆ = −17.10 | −0.04 | −0.02 | −0.02 | −0.00 | −0.05 | −0.03 | −0.04 | −0.04 | −0.04 |

Without r₆ the coefficients of all three levels have a pole at w = 1/3 and change sign there; with the exact value the pole is gone. (This checks the calculation; it is no independent evidence for r₆, which was determined from this pole.) What is left is small: at most 1.3 for x_t, 0.07 for x_p and 0.05 for the ground state. For 0.03 ≤ w ≤ 0.22 and N up to 2048 (fit without the last term) h = −0.59 … +0.17 for x_t, +0.05 … +0.11 for x_p and −0.04 … +0.03 for the ground state. So the g⁶ terms that the theory leaves out are well inside the prior widths of Section 5.1 (2 and 10).

*k₅ and k₆ from the chain.* The levels of the chain also test these two constants without the evenness argument of Section 4.2. One of them is fitted to x_p at w = 0.03, 0.07, 0.09, 0.12 together with terms that the theory leaves out (for k₆ with k₇ = 3/16 + 4k₆). The result depends on the choice of these terms. With h g⁶ and c g²/N² (N ≥ 256) k₅ = 0.37 to 0.41 and k₆ = −0.16 to −0.18; with h₈g⁸ in addition (N ≥ 128) k₅ = 0.35 to 0.42 and k₆ = −0.12 to −0.21; with a further term g⁴/N² (N ≥ 64) k₅ = 0.35 to 0.39 and k₆ = −0.16 to −0.21. So the chain confirms the exact values 0.375 and −0.177 to about 0.05 and 0.06, not better; k₆ = 0 is excluded. (With the exact values x_p − c/12 of the chain at N = 2048 is reproduced to 1.4·10⁻⁸ without a free term, table above. An earlier version of this paragraph gave only the third set and explained the shift of k₆ by the neglected term k₈g⁸. That was wrong: its effect has the opposite sign and is at least four times smaller, `reviews/review_M3e.md`.)

## 5. Fits with the theory

Data at one ξ: x_σ, x_p, x_t, x_plaq and c_eff for all sizes and both geometries, the row splitting of σ, and x̃_p, x̃_t, x̃_plaq for odd N; 70–75 numbers for ℓ ≥ 16. (x̃_t is not used for ξ ≤ 0.1, where it is mixed with the partner of the marginal-operator level.) Assumed error of each: 3·10⁻⁷ (interpolation in T; the eigenvalues are more accurate).
Parameters: y, g, γ, u, b_T, b_W, g₁₂ at ℓ = 20, T_c, f∞, g̃₀, c₃, w₃₃, w₅₁, w₅₁′, three amplitudes of ε-descendants (for ξ ≤ 0.1 also the amplitudes for the error of S, Section 4.3), **and the four deviations δ_σ = x_σ−1/8, δ_t = x_t−4x_p, δ_plaq = x_plaq−1/(4x_p), δ_c = c−1**, which are constants added to the levels with prior ±0.3, i.e. free. δ_t is also added to x̃_t, δ_plaq to x̃_plaq; x̃_p = x_p, and −δ_c/12 enters the energies of all partner levels. (Other choices: Section 5.6.) Some exponents and shapes of small terms and the prior widths of the omitted terms (products of couplings) are evaluated at the starting values of the parameters (in the control of Section 6.5 also the length l₀ of Section 5.1). Every fit is therefore repeated with its result as the new start until it reproduces itself: x_p, g, γ at ℓ = 20 to 5·10⁻⁵, 3·10⁻⁴, 3·10⁻⁴, b_T to 1 %, χ² to 0.3 or 1 %. A fit that does not reach this within 30 repetitions counts as not converged. (Earlier versions repeated a fit at most four times; on the critical line this makes no difference, but it did for the control of Section 6.5, as a reviewer found.) Linear parameters are eliminated exactly, the others by Levenberg–Marquardt (`at7.py`). Priors of the main couplings: y ±0.05, g ±0.5, u ±0.1, T_c ±0.01 around the values of earlier fits (10 to 1000 times wider than the results), γ = 0 ± 0.7 (±0.1 for ξ ≤ 0.2; with 0.3 or 1 instead of 0.1 x_t/4x_p and 4x_p·x_plaq change by at most 3.3·10⁻⁶, γ by 0.2 posterior errors, `kside7.py`), b_T = 0 ± 30, b_W = 0 ± 8, g₁₂ = 0 ± (1/5)^{x_p+1/x_p−2}.

### 5.1 Reference fits (level 3)

ℓ ≥ 16, all omitted terms of 4.5 with free amplitudes: 181–226 parameters for 70–75 data. This is not an over-parametrised fit in the usual sense but a fit with a theory error: the prior widths say how large the omitted terms may be. χ²/data ≤ 1 is therefore no evidence for the theory; the evidence is in 5.2 and 6.
Prior widths (k_G = 2, k₃ = 1, s = 0.3 in the reference; l₀ = 4·√(|b_T|/10) in lattice units with b_T from an earlier fit, i.e. 3.9–4.2 for ξ ≤ 1.4 and 4.4, 4.7, 4.9, 5.1, 5.1, 5.3, 5.4 at ξ = 1.8, 2.2, 2.6, 3, 3.2, 3.4, 3.5: the scale of the ℓ^{−n} terms follows the size of the leading lattice correction b_Tℓ⁻². With the former choice l₀ = 4 everywhere the free energy at L = 22 and 24 was not predicted correctly near the Potts end, see Section 5.5):

| term | width of the coefficient |
|---|---|
| g³, g⁴ of σ (remainder) | 0.001k₃, 0.005k₃ |
| g⁵ (resonant level, σ), g⁶ | k₃, 2k₃ (σ: 0.1k₃; x_t on the KT side, x_plaq on the Potts side: 10k₃) |
| γ⁴ (remainder; σ on the KT side: not computed), γ⁶ | 0.002k_G (0.015k_G), max(0.01, abs(E4))k_G |
| γ²g: Potts side (remainder); KT side resonant level, σ, others | 0.01k_G; k_G, 2C_σk_G, 0.02k_G |
| γ²g² | k_G (x_plaq: 3k_G); ×0.05 where R_j is computed |
| γ⁴g of x_t: ξ ≥ 2.2 (remainder), otherwise; of σ (Potts side) | 0.125k_G, 0.5k_G; 2C_σk_G |
| for x_p < 0.2: γ⁸, γ¹⁰; γ⁴g²; γ⁶g, γ⁸g of x_t | 0.01k_G; k_G; 0.5k_G |
| eight products with g₁₂, b_T | k_G × (1 resonant level and x_plaq, 0.3 σ and c, 0.5 others) |
| ℓ⁻⁴, ℓ⁻⁶, ℓ⁻⁸, ℓ⁻¹⁰ | s·l₀⁴ (σ, c: ×0.3), s·l₀⁶, s·l₀⁸, s·l₀¹⁰ |
| b_Tg² at ξ = 0.6 (the computed coefficient has a pole at w = 2 and is not used there) | 5k_G |
| all of these for c | ×12 |
| half row splitting of σ: γ³ (Potts side: remainder), γ⁵; γ³g (Potts side, remainder); γg²; g₁₂g²; ℓ^{−2−x_p}, ℓ^{−4−x_p}; ℓ^{−(x_p+1/x_p)} | 0.025k_G (0.001k_G), 0.025k_G; 0.01k_G; 0.05k_G; 3√2·4^{−(x_p+1/x_p)}; 0.075s, 0.025s·l₀⁴; 3√2s·4^{−(x_p+1/x_p)}l₀^{x_p+1/x_p−2} |
| Ṽ on x_plaq (Potts side): amplitudes of the functions 1, (γ²−γ²(20))^k, k = 1, 2, 3, and ℓ⁻² relative to them; on x_t (KT side): 1, (g²−g²(20))^k, k = 1, 2, and ℓ⁻². Separate for the two geometries | (1, 10, 50, 170; 3l₀²)·W̃, (1, 5, 12; 3l₀²)·W̃, where W̃ makes the term equal to 1/√2 at ℓ = l₀ |
| other first-order terms: g̃₀ of σ (dual operator, dimension 2+w̃); c₃; descendants of ε (ℓ^{−2−4x_p}; σ: spin-4 part × 0.3); descendants of V (ℓ^{−4−w}, times the first-order coefficient); (2,2) operator, σ only | 7.5·max(1, 2^{w̃}); 2^{9x_p}; 100s; s·l₀^{4+w}; √2·4^{−(4x_p+1/x_p)}l₀^{4x_p+1/x_p−2} |
| w₃₃, w₅₁, w₅₁′ | 1000 |

*Why ℓ ≥ 16.* The choice was made in an earlier version, in which l₀ = 4 at all fugacities: there the fits with ℓ ≥ 14 (which contain the two further sizes N = 10, ℓ = 14.1, and L = 14) had χ² up to 73 near the Potts end, failed to predict c at L = 22 and drifted away from (B) (`history.md`, item 13). With the present widths both choices work: for ℓ ≥ 14 χ² is 8, 15, 23, 34, 42 for 89 data at ξ = 2.6, 3, 3.2, 3.4, 3.5, and x_t/4x_p differs from the values for ℓ ≥ 16 by at most 0.5 posterior errors at all fugacities. If all sizes above 20 are left out (Section 5.5), c at L = 24 is predicted with (data − prediction)/error = -1.1, -1.0, -1.2, -1.5, -1.7, -1.6, -1.6 (ℓ ≥ 14) and -0.3, -0.0, -0.1, -0.1, -0.1, -0.1, -0.0 (ℓ ≥ 16) at ξ = 1.8, 2.2, 2.6, 3, 3.2, 3.4, 3.5. ℓ ≥ 16 was kept for the reference; ℓ ≥ 14 and ℓ ≥ 17 are variations in the error budget.

The total evidence of the 20 fugacities was computed for 16 choices of (s, factor of l₀, k_G) (T15). It is highest for (0.1, 1, 1), 396 units of ln E above the reference, i.e. the data prefer priors narrower than the ones used. This holds for the sum over all fugacities and also for ξ ≤ 0.3 alone (Section 1). The reference widths, which give larger errors, were kept. (A)–(D) pass with the narrowest widths as well (Section 1).

*Other minima.* The reference fit was started from 8 further points per fugacity (γ(20) = ±0.2, ±0.6, ±1.2; g(20) = 0.01, 0.1). Of 160 runs 129 converged, 48 of them to the reference minimum. At ξ = 0.001 five runs end in other minima whose ln E is less than 30 below that of the reference; the best has γ(20) = -0.19 (reference -0.13), χ² = 11 (reference 7), ln E -5.7, x_t/4x_p = 0.99999(7). At ξ = 0.005 five runs end in other minima whose ln E is less than 30 below that of the reference; the best has γ(20) = -0.18 (reference -0.12), χ² = 11 (reference 7), ln E -4.8, x_t/4x_p = 1.00000(5). At ξ = 0.02 one run ends in another minimum whose ln E is less than 30 below that of the reference; it has γ(20) = -0.20 (reference -0.11), χ² = 12 (reference 13), ln E -29.6, x_t/4x_p = 1.00006(15). (At ξ = 0.02 two of the runs that are counted as ending in the reference minimum end in a second one close to it, with γ(20) = -0.135 instead of -0.115, χ² = 10.9 instead of 12.8 and ln E -0.1, see Section 1.) The reference fits at ξ = 0.001, 0.005, 0.02, 0.05, 0.1 have γ(20) = -0.131, -0.120, -0.115, -0.103, -0.066, a smooth function of ξ, so that evidence and continuity select the same minimum. The other 70 runs end in minima with |γ(20)| between 0.03 and 3.48, where large omitted terms cancel each other; their ln E is lower by at least 53 (ξ = 0.02), although their χ² can be lower (by up to 4). They are rejected by the assumption that the omitted terms have natural size, not by χ².

### 5.2 Low-parameter fits (level 2)

These are least-squares fits without priors: the assumed error of the data is set to 10⁻⁹, far below the residuals, so that the prior widths have no influence, and the errors follow from the scatter, σ = (formal error)·(rms residual)·√(n/(n−p))/10⁻⁹. Versions with fewer than 8 degrees of freedom are not made. The omitted terms are zero ("computed only"), or ("+") zero except the lowest one of each quantity, which is free:

- KT side (ξ ≤ 0.6): b_Tg³ and g⁵ of x_plaq and σ, and γ⁵ of the row splitting — 5 amplitudes;
- Potts side (ξ ≥ 0.8): γ⁶ of all levels and c (per geometry; x̃_p and x̃_t have their own), γ⁴g of σ (per geometry), g⁵ of x_t and σ, γ⁵ of the row splitting — 17 amplitudes.

These are the first orders in g and γ that are not computed.

*AT imposed.* The four deviations are fixed to zero. Root-mean-square residuals of all levels, the splitting and the central charges in both geometries (T4):

| ξ | parameters | computed only, ℓ ≥ 14 | ℓ ≥ 17 | parameters | + lowest omitted, ℓ ≥ 14 | ℓ ≥ 17 | data ℓ ≥ 14 / 17 |
|---|---|---|---|---|---|---|---|
| 0.001 | 23 | 2.1e-04 | 5.4e-05 | 28 | 1.0e-04 | 5.5e-05 | 83 / 59 |
| 0.005 | 23 | 1.2e-04 | 4.6e-05 | 28 | 9.9e-05 | 3.8e-05 | 83 / 59 |
| 0.02 | 25 | 1.0e-04 | 3.8e-05 | 30 | 6.6e-05 | 3.3e-05 | 83 / 59 |
| 0.05 | 25 | 1.0e-04 | 2.6e-05 | 30 | 5.9e-05 | 1.9e-05 | 83 / 59 |
| 0.1 | 25 | 7.5e-05 | 1.6e-05 | 30 | 3.0e-05 | 5.9e-06 | 83 / 59 |
| 0.15 | 25 | 6.0e-05 | 1.5e-05 | 30 | 1.6e-05 | 2.6e-06 | 89 / 64 |
| 0.2 | 25 | 3.9e-05 | 9.6e-06 | 30 | 1.1e-05 | 2.2e-06 | 89 / 64 |
| 0.3 | 25 | 2.0e-05 | 8.1e-06 | 30 | 1.8e-05 | 4.6e-06 | 89 / 64 |
| 0.4 | 25 | 2.5e-05 | 9.2e-06 | 30 | 1.3e-05 | 2.9e-06 | 89 / 64 |
| 0.6 | 25 | 5.2e-05 | 1.7e-05 | 30 | 3.1e-05 | 1.6e-05 | 89 / 64 |
| 0.8 | 27 | 1.6e-05 | 4.3e-06 | 44 | 5.0e-06 | 8.4e-07 | 89 / 64 |
| 1.0 | 27 | 1.1e-05 | 2.7e-06 | 44 | 2.9e-06 | 2.9e-07 | 89 / 64 |
| 1.4 | 27 | 2.3e-05 | 8.5e-06 | 44 | 4.7e-06 | 5.1e-07 | 89 / 64 |
| 1.8 | 27 | 4.5e-05 | 1.8e-05 | 44 | 1.2e-05 | 1.9e-06 | 89 / 64 |
| 2.2 | 27 | 1.0e-04 | 5.8e-05 | 44 | 2.6e-05 | 4.6e-06 | 89 / 64 |
| 2.6 | 27 | 1.8e-04 | 1.1e-04 | 44 | 4.5e-05 | 8.9e-06 | 89 / 64 |
| 3.0 | 27 | 3.1e-04 | 2.0e-04 | 44 | 6.8e-05 | 1.5e-05 | 89 / 64 |
| 3.2 | 27 | 4.0e-04 | 2.6e-04 | 44 | 8.1e-05 | 1.9e-05 | 89 / 64 |
| 3.4 | 27 | 5.2e-04 | 3.3e-04 | 44 | 9.4e-05 | 2.3e-05 | 89 / 64 |
| 3.5 | 27 | 5.9e-04 | 3.7e-04 | 44 | 1.0e-04 | 2.5e-05 | 89 / 64 |

(* = optimiser not converged.) The finite-size deviations that are being described are 10⁻²–10⁻¹. The residuals decrease rapidly with ℓ, as they must for omitted higher orders. Replacing one ingredient by a wrong one, or one relation by a wrong one (x_t = 1.01·4x_p, x_σ = 0.126, c = 1.01), changes the residual as follows (T10; ℓ ≥ 16, lowest omitted terms free; – = the fit gave no finite result):

| ξ | correct | γ² terms = 0 | γ² terms × (−1) | γ² terms × 2 | γ² terms: row ↔ diagonal | g² terms = 0 | κ = −1 | no spin-4 cross terms | no (1,2) operator | no dimension-6 operators | no γ²g terms | no γ⁴g term | no γ²g² terms | x_t = 1.01·4x_p | x_σ = 0.126 | c = 1.01 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.001 | 6.2e-05 | 6.1e-05 | 6.1e-05 | 6.3e-05 | 6.0e-05 | 4.7e-03 | 1.4e-04 | 1.6e-04 | 6.4e-05 | 1.2e-04 | 6.2e-05 | 6.2e-05 | 6.2e-05 | 1.1e-04 | 9.1e-05 | 4.6e-04 |
| 0.005 | 5.7e-05 | 5.6e-05 | 6.4e-05 | 5.8e-05 | 6.3e-05 | 4.4e-03 | 1.1e-04 | 1.3e-04 | 7.3e-05 | 1.1e-04 | 5.7e-05 | 5.7e-05 | 5.7e-05 | 1.0e-04 | 8.3e-05 | 4.7e-04 |
| 0.02 | 4.0e-05 | 4.2e-05 | 5.4e-05 | 3.9e-05 | 5.3e-05 | 3.5e-03 | 7.4e-05 | 1.5e-04 | 5.5e-05 | 9.7e-05 | 4.0e-05 | 4.0e-05 | 4.0e-05 | 1.1e-04 | 6.1e-05 | 5.3e-04 |
| 0.05 | 3.2e-05 | 3.4e-05 | 3.5e-05 | 3.1e-05 | 3.4e-05 | – | 7.7e-05 | 8.9e-05 | 3.5e-05 | 6.3e-05 | 3.2e-05 | 3.2e-05 | 3.2e-05 | 7.6e-05 | 3.9e-05 | 9.0e-04 |
| 0.1 | 1.3e-05 | 1.3e-05 | 1.3e-05 | 1.3e-05 | 1.2e-05 | 6.2e-04 | 3.3e-05 | 6.3e-05 | 1.3e-05 | 2.3e-05 | 1.3e-05 | 1.3e-05 | 1.3e-05 | 3.8e-05 | 9.3e-05 | 9.6e-04 |
| 0.15 | 6.1e-06 | 6.3e-06 | 7.1e-06 | 6.7e-06 | 5.6e-06 | 6.4e-04 | 1.6e-05 | 1.5e-04 | 1.0e-05 | 4.0e-05 | 6.1e-06 | 6.1e-06 | 6.1e-06 | 7.3e-04 | 8.0e-05 | 1.2e-03 |
| 0.2 | 4.3e-06 | 4.3e-06 | 4.3e-06 | 4.3e-06 | 3.9e-06 | 4.2e-04 | 9.5e-06 | 1.2e-04 | 6.9e-06 | 4.9e-05 | 4.3e-06 | 4.3e-06 | 4.3e-06 | 8.4e-04 | 7.9e-05 | 1.2e-03 |
| 0.3 | 8.0e-06 | 7.9e-06 | 8.1e-06 | 8.3e-06 | 7.8e-06 | 1.6e-04 | 8.2e-06 | 7.8e-05 | 8.5e-06 | 9.6e-05 | 8.0e-06 | 8.0e-06 | 8.0e-06 | 8.6e-04 | 8.0e-05 | 1.2e-03 |
| 0.4 | 5.2e-06 | 1.4e-05 | 2.2e-05 | 7.2e-06 | 2.2e-05 | 6.5e-05 | 4.9e-06 | 5.6e-05 | 6.6e-06 | 1.4e-04 | 5.2e-06 | 5.2e-06 | 5.2e-06 | 8.6e-04 | 7.8e-05 | 1.2e-03 |
| 0.6 | 1.7e-05 | 1.1e-04 | 1.2e-04 | 1.9e-05 | 1.2e-04 | 1.7e-05 | 1.7e-05 | 4.7e-05 | 1.6e-05 | 1.1e-04 | 1.7e-05 | 1.7e-05 | 1.7e-05 | 8.4e-04 | 7.5e-05 | 1.2e-03 |
| 0.8 | 1.7e-06 | 2.2e-05 | 4.3e-05 | 7.3e-06 | 4.1e-05 | 1.8e-06 | 1.7e-06 | 1.1e-05 | 1.8e-06 | 7.7e-06 | 1.1e-06 | 1.7e-06 | 1.8e-06 | 5.0e-05 | 3.1e-06 | 6.7e-05 |
| 1.0 | 8.6e-07 | 4.2e-05 | 8.9e-05 | 1.4e-05 | 8.6e-05 | 8.9e-07 | 8.6e-07 | 1.3e-05 | 1.0e-06 | 4.5e-06 | 7.7e-07 | 8.6e-07 | 8.9e-07 | 4.7e-05 | 1.7e-06 | 7.4e-05 |
| 1.4 | 1.4e-06 | 1.3e-04 | 2.3e-04 | 6.1e-05 | 2.2e-04 | 1.4e-06 | 1.4e-06 | 2.2e-05 | 1.4e-06 | 4.0e-06 | 3.3e-06 | 1.4e-06 | 1.5e-06 | 3.5e-05 | 2.2e-06 | 3.4e-05 |
| 1.8 | 4.8e-06 | 2.8e-04 | 5.1e-04 | 5.0e-05 | 5.0e-04 | 5.8e-06 | 4.8e-06 | 2.7e-05 | 4.8e-06 | 6.5e-06 | 5.7e-06 | 4.8e-06 | 5.8e-06 | 3.9e-05 | 4.9e-06 | 4.2e-05 |
| 2.2 | 1.1e-05 | 3.0e-04 | 8.3e-04 | 8.6e-05 | 8.2e-04 | 1.5e-05 | 1.1e-05 | 4.9e-05 | 1.1e-05 | 1.4e-05 | 1.2e-05 | 1.1e-05 | 1.2e-05 | 3.9e-05 | 1.1e-05 | 3.2e-05 |
| 2.6 | 2.1e-05 | 4.3e-04 | 1.1e-03 | 8.7e-05 | 1.1e-03 | 2.7e-05 | 2.1e-05 | 7.0e-05 | 2.1e-05 | 2.4e-05 | 2.1e-05 | 2.0e-05 | 2.1e-05 | 3.8e-05 | 2.1e-05 | 2.1e-05 |
| 3.0 | 3.4e-05 | 4.4e-04 | 1.6e-03 | 9.2e-05 | 1.4e-03 | 4.1e-05 | 3.4e-05 | 1.0e-04 | 3.4e-05 | 3.7e-05 | 3.4e-05 | 3.3e-05 | 3.3e-05 | 4.0e-05 | 3.4e-05 | 1.4e-05 |
| 3.2 | 4.1e-05 | 4.7e-04 | 1.6e-03 | 9.3e-05 | 1.6e-03 | 4.8e-05 | 4.1e-05 | 1.2e-04 | 4.1e-05 | 4.4e-05 | 4.3e-05 | 4.0e-05 | 4.0e-05 | 4.3e-05 | 4.1e-05 | 1.2e-05 |
| 3.4 | 4.9e-05 | 5.0e-04 | – | 9.2e-05 | – | 5.4e-05 | 4.9e-05 | 1.4e-04 | 4.9e-05 | 5.3e-05 | 5.4e-05 | 4.9e-05 | 4.8e-05 | 4.8e-05 | 4.9e-05 | 1.4e-05 |
| 3.5 | 5.3e-05 | 5.2e-04 | – | 9.2e-05 | 1.1e-03 | 5.7e-05 | 5.3e-05 | 1.4e-04 | 5.3e-05 | 5.7e-05 | 6.0e-05 | 5.3e-05 | 5.2e-05 | 5.1e-05 | 5.3e-05 | 1.7e-05 |

The residual grows by more than a factor 2 at the following fugacities. γ² terms = 0: ξ = 0.4–3.5 (up to ×92); γ² terms × (−1): ξ = 0.4–3.2 (up to ×160); γ² terms × 2: ξ = 0.8–3.2 (up to ×43); γ² terms: row ↔ diagonal: ξ = 0.4–3.2, 3.5 (up to ×154); g² terms = 0: ξ = 0.001–0.02, 0.1–0.4 (up to ×104); κ = −1: ξ = 0.001, 0.05–0.2 (up to ×3); no spin-4 cross terms: ξ = 0.001–3.5 (up to ×27); no (1,2) operator: nowhere; no dimension-6 operators: ξ = 0.005–0.05, 0.15–1.4 (up to ×26); no γ⁴g term: nowhere; no γ²g² terms: nowhere; x_t = 1.01·4x_p: ξ = 0.02–2.2 (up to ×195); x_σ = 0.126: ξ = 0.1–0.6 (up to ×18); c = 1.01: ξ = 0.001–2.2 (up to ×270). It *decreases* by more than 20 % in these cases: c = 1.01 at ξ = 3–3.5 (down to ×0.3); there the residual is dominated by other omitted terms and the fit does not test the ingredient. Multiplying the γ²g terms by a factor (T10b, ℓ ≥ 16): the residual is larger by more than 20 % than with the computed value at ξ = 1.4, 3.4, 3.5 for the factor 0, at ξ = 1.4 for 0.5 and at ξ = 1–2.2 for 1.5. It is smaller by more than 20 % with one of these factors at ξ = 0.8, 1, where the residual is dominated by omitted terms of other kinds. So these fits do not confirm the value of E3 (the reference fits reject E3 = 0, Section 6.1). The γ⁴g term of x_t is not tested by them either: with the factor 0 or 2 the residual changes by at most a factor 1.06, because the free γ⁶ amplitudes can replace it.

*Deviations free.* All values are in T3. The level-2 columns of Section 1 give the version "+", ℓ ≥ 16; the error is its scatter error and the largest difference to the other versions ("+", ℓ ≥ 14 and ℓ ≥ 17; computed only, ℓ ≥ 16 and ℓ ≥ 17; for ξ ≤ 0.1 also "+" with the shift S from three other versions of the two-level model of Section 4.3) that converged, in quadrature. The values without the assumption of equal deviations of a level and its partner (second table of Section 1) come from the same fits with seven free deviations. Two features need a comment. (i) *Close-packed side.* At ξ = 0.001, 0.005, 0.02, 0.05, 0.1, 0.15 the version “computed only” (ℓ ≥ 16) gives c − 1 = +8.5(1.0), +7.3(0.9), +5.6(0.6), +3.8(0.3), +2.4(0.3), +1.3(0.2) and 4x_p·x_plaq − 1 = +3.1(1.3), +2.1(1.1), +1.0(0.7), -0.8(0.4), -2.5(0.3), -2.3(0.4), in units of 10⁻⁴ with the scatter error in parentheses, i.e. up to 11 scatter errors from zero; the version “+” gives +4.3(1.0), +2.9(1.0), +2.1(0.7), +1.3(0.5), +0.3(0.2), +0.3(0.1) and +9.9(2.1), +8.9(2.0), +6.2(1.4), +3.9(0.9), +1.4(0.4), +0.4(0.2). The orders of g that are omitted are not small there (g(20) = 0.33 at ξ = 0.001), and the scatter does not show their effect; the quoted error does, because it contains the differences between the versions. x_t/4x_p − 1 is -9.4(8.3), -11.0(7.7), -7.1(6.4), -2.2(5.4), -0.2(6.6), -0.8(0.4) and -10.3(5.5), -12.3(5.6), -8.5(5.0), -0.8(4.2), +0.1(3.3), -0.4(0.2). (ii) *Potts side.* c is above 1 by many scatter errors for ξ ≥ 1.8 (up to 1.0123(8) at ξ = 3.5, ℓ ≥ 16), and falls with ℓ at ξ = 1.8, 2.2, 2.6 (1.0009, 1.0005, 1.0004; 1.0022, 1.0015, 1.0012; 1.0046, 1.0034, 1.0025 for ℓ ≥ 14, 16, 17), while “computed only” (ℓ ≥ 16) gives 0.9999, 0.9998, 0.9999. Here too the scatter error alone would be misleading. The error of x_σ at this level grows from 0.0003 (ξ = 1.8) to 0.0027, because the γ⁶ and γ⁴g amplitudes of σ are free.

(iii) *All deviations of the central version above 3 scatter errors*, in units of the scatter error: x_t/4x_p: -5.6 (ξ = 0.3), +5.3 (ξ = 0.6); 4x_p·x_plaq: +4.6 (ξ = 0.001), +4.6 (ξ = 0.005), +4.4 (ξ = 0.02), +4.5 (ξ = 0.05), +3.8 (ξ = 0.1), +3.2 (ξ = 0.2), +5.0 (ξ = 0.6), +5.1 (ξ = 0.8); c: +4.2 (ξ = 0.001), +3.9 (ξ = 1.4), +10.4 (ξ = 1.8), +12.5 (ξ = 2.2), +15.8 (ξ = 2.6), +16.4 (ξ = 3), +16.4 (ξ = 3.2), +16.2 (ξ = 3.4), +16.1 (ξ = 3.5). They are covered by the quoted error only through the spread between the versions; the scatter alone is not an error estimate for these fits.

As a cross check the four deviations were fixed in the *reference* fit of Section 5.1, either to zero or to the central values of the low-parameter fits (χ²; * = not converged):

| ξ | data | reference (deviations free) | deviations = 0 | values of “+”, ℓ ≥ 16 | values of “+”, ℓ ≥ 17 | values of “computed only”, ℓ ≥ 17 |
|---|---|---|---|---|---|---|
| 0.001 | 70 | 7.3 | 7.8 | 221 | 136 | 41 |
| 0.005 | 70 | 6.8 | 8.6 | 53 | 28 | 65 |
| 0.02 | 70 | 12.8 | 11.2 | 112 | 68 | 132 |
| 0.05 | 70 | 9.2 | 9.4 | 89 | 79 | 120 |
| 0.1 | 70 | 4.6 | 5.3 | 180 | 90 | 330 |
| 0.15 | 75 | 5.0 | 5.9 | 22 | 8 | 327 |
| 0.2 | 75 | 2.4 | 2.8 | 44 | 23 | 228 |
| 0.3 | 75 | 6.2 | 6.5 | 102 | 48 | 125 |
| 0.4 | 75 | 5.2 | 5.3 | 16 | 28 | 82 |
| 0.6 | 75 | 6.1 | 7.1 | 556 | 517 | 517 |
| 0.8 | 75 | 13.0 | 13.5 | 493 | 319 | 135 |
| 1.0 | 75 | 5.4 | 5.4 | 23 | 10 | 15 |
| 1.4 | 75 | 4.5 | 4.6 | 17 | 24 | 41 |
| 1.8 | 75 | 4.0 | 4.2 | 24 | 29 | 41 |
| 2.2 | 75 | 4.9 | 5.1 | 9 | 16 | 72 |
| 2.6 | 75 | 6.2 | 6.5 | 14 | 12 | 66 |
| 3.0 | 75 | 8.4 | 8.9 | 19 | 17 | 21 |
| 3.2 | 75 | 11.0 | 11.8 | 22 | 21 | 29 |
| 3.4 | 75 | 14.0 | 15.0 | 24 | 23 | 30 |
| 3.5 | 75 | 16.9 | 18.1 | 27 | 26 | 191 |

With zero deviations χ² rises by at most 1.8 (four constraints), in all by 11 for the 80 constraints at 20 fugacities. At ξ = 0.02 the table seems to show a decrease, because the free fit has two minima and the one with the higher evidence does not have the lower χ²; for the rises the lower χ² is used (Section 1). The largest rises are 1.8 (ξ = 0.005), 1.2 (ξ = 3.5), 1.0 (ξ = 0.6). They depend on the assumed size of the ℓ^{−n} terms: at ξ = 0.005 and 3.5 the rise is 1 and 0 for s = 1, 1 and 0 for l₀ × 1.25, 1 and 1 for a data error of 10⁻⁶, 1 and 1 for k_G = 4 and 4 and 3 for s = 0.1 (`chiat7.py`; sums over all fugacities 7, 7, 9, 7, 25). The evidence does not favour the wider ℓ^{−n} priors (ln E is lower by 7–19 at these two fugacities), because only few levels need them, above all x_plaq and x̃_plaq (Section 5.5). The central values of the low-parameter fits raise it by more than 30 at ξ = 0.001, 0.02–0.1, 0.3, 0.6, 0.8 (“+”, ℓ ≥ 17), at ξ = 0.001–0.1, 0.2, 0.3, 0.6, 0.8 (“+”, ℓ ≥ 16) and at ξ = 0.001–0.8, 1.4–2.6, 3.5 (“computed only”, ℓ ≥ 17). So if the omitted terms have natural size, the AT values are preferred to these central values.

**Size of the omitted terms.** In the reference fits (T16) no amplitude exceeds 2.0 prior widths for ξ ≤ 0.2, 1.5 for 0.3 ≤ ξ ≤ 2.2 and 1.3 for ξ ≥ 2.6; the largest single contribution at the largest sizes is 2·10⁻³ for ξ ≤ 0.05, 2·10⁻⁴ for 0.1 ≤ ξ ≤ 1.4 and 7·10⁻³ for ξ ≥ 1.8. The high precision of level 3 rests on the assumption that the omitted terms have natural size; level 2 shows what is left without it.

### 5.3 Error budget of the reference fits

32 variations at ξ ≥ 0.8 and 26–29 at ξ ≤ 0.6: ℓ ≥ 14, ℓ ≥ 17; s = 0.1, 1; k_G = 1, 4; l₀ × 0.8, × 1.25; no terms ℓ⁻⁸, ℓ⁻¹⁰; k₃ = 3; the flow of V cut one order lower (k₆ = k₇ = r₈ = 0) or continued by one order (k₈, k₉, r₁₀); the g²b terms with their pole at w = 1 (Section 4.3); on the KT side free amplitudes also for g⁷, g⁸, g⁹, g¹⁰ (prior widths 4, 8, 16, 32, continuing 1 and 2 for g⁵ and g⁶; x_t: 40, 160 for g⁸, g¹⁰; 0.2, 0.4, 0.8, 1.6 for σ); at ξ = 0.3 and 0.4 free amplitudes for the g³ and g⁴ coefficients beyond the end of their tables (Section 4.3; prior widths for g⁴ 20 for x_t, 5 for x_plaq, 0.5 for x_p, 1.2 for c, for g³ of x_plaq 1); assumed data error 10⁻⁶, 10⁻⁷; ℓ⁻⁴ width of σ and c ×3; g₁₂ prior ×3; prior of the dimension-6 couplings 200 instead of 1000; opposite sign of the γg₁₂ term of x_plaq; computed F, H set to zero; computed E4 set to zero (k_G = 4); amplitudes of the partner levels unrelated to those of the levels (all relations of Section 4.5 switched off); prior widths of the Ṽ term ×3; data for c not used (f∞ and c free; the partner levels then enter through their differences and their dependence on N); x_plaq and its partner not used; for ξ ≤ 0.1: S (Section 4.3) from the two-level model that is also fitted to the temperature derivatives, error of S × 3, and for ξ ≥ 0.02 the second-order form with free amplitudes instead of S; and on the Potts side: E5 not used (free amplitude of natural size instead); R_j not used (free amplitude); the third- and fourth-order coefficients of σ in γ not used (free amplitudes); the γ-dependence of the first-order term of x_t linear instead of exponentiated; scheme constant h = 1.5 or 3.5 instead of 2.54 (this changes the terms of order γ⁴g² and γ⁶g that are neglected); widths of the highest orders in γ ×3.
A variation enters the budget if the fit converged and χ²/data < 2. Excluded by this rule: ξ = 0.15: “no g^3,g^4” (χ²/n = 2.1); ξ = 0.2: “no g^3,g^4” (χ²/n = 4.3). The quoted error is the posterior width and the largest shift, in quadrature. All shifts are in T7, the budget in T6. The largest shift exceeds the posterior error for x_t/4x_p at ξ = 0.005–0.1, 0.2–0.8, for x_σ at ξ = 0.001–0.1, for c at ξ = 0.001–0.02; elsewhere the posterior error is the larger part. Towards the Potts end (ξ ≥ 2.6) the largest shifts are at most 0.7 posterior errors and come from the following variations. x_t/4x_p: “computed E4 set to zero” (ξ = 2.6, 3.0, 3.2), “h = 3.5” (ξ = 3.4, 3.5); x_σ: “s = 1” (ξ = 2.6), “data error 10⁻⁷” (ξ = 3.0, 3.2), “γ-coefficients of σ not used” (ξ = 3.4, 3.5); c: “computed E4 set to zero” (ξ = 2.6), “ℓ ≥ 17” (ξ = 3.0, 3.2, 3.4, 3.5).

*The constants of the flow at the close-packed end.* At ξ = 0.001 and 0.005 x_t/4x_p − 1 = −4.3(7.7) and −6.6(5.8), in units of 10⁻⁵ with the posterior error in parentheses, and imposing (A)–(D) raises χ² by 0.4 and 1.8. This agreement depends on the higher constants of Section 4.2: g is as large as 0.38 there (ξ = 0.001, ℓ = 16), and the T T̄ coupling, which acts on the levels in proportion to (x_j−1/12)² − 1/144, is felt 20 times more by x_t than by x_p. The fits with the flow cut at lower orders (ξ ≤ 0.1; rise of χ² for the four constraints):

| ξ | k₅, r₄ only: x_t/4x_p − 1 [10⁻⁵] | rise of χ² | with r₆ | rise of χ² | all constants | rise of χ² |
|---|---|---|---|---|---|---|
| 0.001 | −25.8(8.1) | 13.2 | +0.3(8.1) | 0.2 | −4.3(7.7) | 0.4 |
| 0.005 | −22.3(6.3) | 14.8 | −3.9(6.1) | 0.5 | −6.6(5.8) | 1.8 |
| 0.02 | −8.5(2.9) | 13.3 | −1.9(2.6) | −1.3 | −2.3(2.6) | −1.6 |
| 0.05 | +0.5(2.1) | 0.4 | +0.3(2.1) | 0.2 | +0.6(2.1) | 0.3 |
| 0.1 | −1.1(1.6) | 0.5 | −1.3(1.6) | 0.7 | −1.4(1.6) | 0.7 |

Without r₆ the relation x_t = 4x_p would seem to be violated by up to 3.5 posterior errors at these two points. In version 9, which lacked r₆ as well but had k₅ = 0 and r₄ = 8, the deviations were similar (3.0 and 3.4 posterior errors); the quoted error covered them only through the variation of k₅, which was then treated as unknown (Section 9, item 11). At ξ = 0.02 the rise is slightly negative because the free fit has two minima (Section 1). The dimer data alone would lead to a similar value: if r₆ is a free constant common to the 5 fugacities, the evidence is highest for r₆ = −24.9 ± 4.3 with free deviations and for −20.8 ± 1.8 with (A)–(D) imposed. The exact value, −17.10, lies 1.8 and 2.1 of these errors above it. This is no precise test, because a fitted r₆ also absorbs the orders that are omitted (`kside7.py`, `data/record7/kside_r6.txt`).

What remains uncertain here: k₆, k₇ and r₈ together move x_t/4x_p by 4.6·10⁻⁵ and 2.8·10⁻⁵, the next order of the flow (k₈, k₉, r₁₀) by 2.4·10⁻⁵ and 1.0·10⁻⁵, free amplitudes of natural size for g⁷–g¹⁰ by 7.0·10⁻⁵ and 1.3·10⁻⁵ (the posterior error becomes 1.5·10⁻⁴ and 8.2·10⁻⁵), and an error of the shift S of the two-level analysis ten times larger than assumed by 1.9·10⁻⁵ and 1.5·10⁻⁵ (`efscan7.py`).

Data subsets are in T8: diagonal only; row only; N, L ≤ 20; sizes 0 mod 4 (odd N: 1 mod 4); sizes 2 mod 4 (odd N: 3 mod 4), all with ℓ ≥ 14; without partner levels; without the partner of x_p, of x_t, of x_plaq. All of these 180 fits converged. Pulls above 2.5 (of 540): none. The row geometry alone does not fix the couplings (errors 5–10 times larger). The subsets are not independent of the reference and are not part of the error.

### 5.4 One set of couplings

γ is fixed mainly by the first-order splitting of σ in the row geometry and then determines the second-order shifts of eleven level sequences (four in the row geometry, four and three partner levels in the diagonal geometry) and c_eff in both geometries. The fits at different ξ are independent, but the couplings they return are smooth functions of ξ (T5): γ(20) rises monotonically from -0.13 (ξ = 0.001) through zero between ξ = 0.2 and 0.3 to 0.73 (ξ = 3.5); g(20) falls from 0.33 to 0.030 on the KT side and, for the dual operator, rises from 0.010 to 0.068 on the Potts side; b_T is -8 to -11 for ξ ≤ 1.8 and -21 at ξ = 3.5; g₁₂ is -0.035 to -0.018 for ξ ≤ 0.6 and tends to zero on the Potts side. The separate values of w₃₃, w₅₁, w₅₁′ near ξ = 0.6 have no meaning: at x_p = 1/4 the zero mode of J³ vanishes for x_p and is the same for x_t and x_plaq, so only a combination is determined there.

### 5.5 Prediction of sizes that were not fitted

*Predictions made before the data existed.* The spectra L = 24 (17 fugacities) were computed at the end, after two sets of predictions had been stored (`data/blind/`, comparison `blind7.py`, all numbers in T18). The first set was made with the previous version of the theory (l₀ = 4 at all ξ, no ℓ⁻⁸ terms, γ⁴ and γ²g coefficients of σ unknown): 100 numbers, root mean square of (data − prediction)/(predicted error) 0.92. The levels are predicted correctly (without c the root mean square is 0.57, the largest -1.8), **but c failed near the Potts end**: -2.6, -3.3, -4.1, -4.5 predicted errors at ξ = 3, 3.2, 3.4, 3.5. The differences are small (8–16·10⁻⁶ in c), but the prior widths of the ℓ^{−n} terms were too narrow there. After the failure had been seen at ξ = 3.4 and 3.2 the length scale l₀ of these widths was tied to b_T (Section 5.1), and new predictions for the other 15 fugacities were stored before their spectra were computed (for ξ = 3.0 the spectrum existed but had not been looked at). This second set has 88 numbers with root mean square 0.56; the largest is -1.9 (c, ξ = 3.5); c: -0.5, -0.6, -0.9, -1.4, -1.9 at ξ = 1.8, 2.2, 2.6, 3, 3.5. The median error of the predictions is 2·10⁻⁷, that of a polynomial in 1/L through six sizes 5·10⁻⁷. All predictions for c lie above the data for ξ ≥ 0.8: a small systematic effect of the omitted orders remains, inside the predicted errors. **For c the second set is better only because its predicted errors are larger** (1.3–2.4 times for ξ ≥ 2.2), not because the values are closer to the data: the root mean square of data − prediction for c at the 5 common fugacities ξ ≥ 1.8 is 8.0·10⁻⁶ in the first and 8.0·10⁻⁶ in the second set.

*Partner levels with N = 21.* The spectra with odd N were computed up to N = 19 first. The reference fits to all data available then were used to predict the partner levels at N = 21 at all 18 fugacities computed until then; the file was stored at 20:20 UTC, before the first spectrum with N = 21 was computed (`predict7.py`, `data/blind/pred7.json`, T21). The 51 numbers are predicted with errors of 5·10⁻⁷ to 2·10⁻⁶. (data − prediction)/error has root mean square 0.81; 8 exceed 1, 2 exceed 2; the largest is +3.3 (x̃_plaq, ξ = 0.3). (Here the error is the stored posterior error of the prediction. If the assumed error of the data, 3·10⁻⁷, is added, as was done in `log.md`, the root mean square is 0.72 and the two largest are +2.9 and +2.4.) By level: x̃_p 0.38, x̃_t 0.52, x̃_plaq 1.22. The median difference is 2·10⁻⁷, that of a polynomial in 1/N through N = 9–19 1·10⁻⁷. So an extrapolation without theory does about as well here: the agreement shows that the new spectra, the old ones and the fits are consistent and that the predicted errors are not too small, but it does not test the theory beyond that. *Missed:* x̃_plaq at ξ = 0.3 (+3.3 errors, -18·10⁻⁷), x̃_plaq at ξ = 0.4 (+2.8 errors, -15·10⁻⁷). The residuals of x_plaq and x̃_plaq there are one smooth function of N for even and odd N, i.e. the misfit is in the common corrections, not in the relation between the two levels; it is caused by the prior widths of the ℓ^{−n} terms, which are slightly too narrow for this level. If they are widened (s = 1 or l₀ × 1.25, two of the variations of Section 5.3) χ² at ξ = 0.3, 0.4 falls from 6, 5 to 4, 3 and 3, 3, and x_t/4x_p and 4x_p·x_plaq change by at most 1·10⁻⁶. The error budget contains these shifts. The reference was not changed after this comparison.

*From the smaller sizes.* The reference fits (ℓ ≥ 16) were repeated without the largest sizes and used to predict them: N = 22, L = 22, 24 and the partner levels with N = 21 from N, L ≤ 20 (`checks7.py ghost`, T17). The 395 differences, divided by the predicted error, have a root mean square of 0.36; 6 exceed 1 and 1 exceed 2; the largest is -2.0 (x_t, L = 24, ξ = 0.05). This tests the size dependence of the theory and the prior widths, not the relations (A)–(D), and it is not a strong test: a polynomial in 1/size through the last six sizes, without any theory, has a median error of 3·10⁻⁷ for the levels with even N, the fits 3·10⁻⁷. The predicted errors are larger than the differences because the prior widths allow more than what is needed. 

### 5.6 Partner levels with deviations of their own

That a level and its partner have equal dimensions is a property of the AT line. If (A)–(D) fail there is no reason why they should deviate by the same amount. The table shows the reference fit with all seven deviations free (x̃_p, x̃_t, x̃_plaq have their own), and in the last column the opposite choice, in which the partner levels are fixed to their AT values and only the four deviations of (A)–(D) are free (all versions in T20):

| ξ | x_t/4x_p | x̃_t/4x_p | mean of the two | half difference | 4x_p·x_plaq | 4x_p·x̃_plaq | x̃_p/x_p | x_σ | c | χ²/data | partners at AT values: x_t/4x_p |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.001 | 1.0000(6) | – | – | – | 1.0001(10) | 1.000(3) | 1.0003(8) | 0.12501(6) | 1.0000(6) | 7/70 | 0.99995(9) |
| 0.005 | 0.9999(5) | – | – | – | 1.0000(6) | 1.0000(26) | 1.0000(9) | 0.12501(6) | 1.0000(6) | 7/70 | 0.99993(7) |
| 0.02 | 1.0002(6) | – | – | – | 0.9997(5) | 1.0002(9) | 1.0001(12) | 0.12497(6) | 0.99998(12) | 10/70 | 0.999978(29) |
| 0.05 | 1.0001(3) | – | – | – | 0.99978(24) | 1.0001(6) | 1.0001(7) | 0.12498(3) | 0.99999(10) | 8/70 | 1.000008(22) |
| 0.1 | 1.00007(13) | – | – | – | 0.99996(12) | 0.99987(25) | 1.00017(18) | 0.124994(19) | 1.00000(5) | 4/70 | 0.999986(17) |
| 0.15 | 1.00003(6) | 1.00004(5) | 1.00003(5) | -0.000002(4) | 0.99999(19) | 0.99993(15) | 1.00008(9) | 0.124997(6) | 1.00000(5) | 3/75 | 0.999996(3) |
| 0.2 | 1.00002(5) | 1.00002(5) | 1.00002(5) | -0.0000010(29) | 0.99999(21) | 0.99997(25) | 1.00003(8) | 0.124999(10) | 1.000001(26) | 2/75 | 0.999998(4) |
| 0.3 | 1.00001(4) | 1.00001(4) | 1.00001(4) | 0.000001(3) | 1.00000(6) | 0.99999(6) | 1.00001(8) | 0.125000(5) | 1.000000(17) | 6/75 | 1.000001(5) |
| 0.4 | 1.00001(6) | 1.00000(6) | 1.00000(6) | 0.000004(5) | 0.99999(8) | 1.00000(6) | 1.00001(11) | 0.125000(8) | 0.999999(11) | 4/75 | 1.000005(6) |
| 0.6 | 1.00001(8) | 0.99998(7) | 1.00000(7) | 0.000011(12) | 1.00001(9) | 1.00000(7) | 1.00001(13) | 0.125000(10) | 0.999999(18) | 4/75 | 1.000004(11) |
| 0.8 | 0.99998(5) | 0.99999(4) | 0.99999(4) | -0.000006(15) | 1.00002(5) | 1.00001(5) | 0.99998(9) | 0.125002(7) | 1.00000(3) | 12/75 | 0.999994(11) |
| 1.0 | 0.99999(7) | 1.00000(7) | 0.99999(7) | -0.000007(16) | 1.00001(7) | 1.00000(7) | 0.99999(13) | 0.125000(9) | 0.99999(8) | 5/75 | 0.999992(19) |
| 1.4 | 0.99999(22) | 0.99999(21) | 0.99999(21) | -0.00000(5) | 1.00000(21) | 0.99999(21) | 1.0000(4) | 0.12500(3) | 1.0000(3) | 4/75 | 0.99998(5) |
| 1.8 | 1.0000(6) | 0.9999(6) | 0.9999(6) | 0.00001(21) | 1.0000(5) | 1.0000(5) | 0.9999(11) | 0.12500(8) | 0.9999(8) | 4/75 | 0.99995(13) |
| 2.2 | 0.9999(11) | 0.9998(12) | 0.9998(11) | 0.0000(4) | 1.0001(11) | 1.0001(11) | 0.9997(21) | 0.12503(16) | 0.9998(14) | 5/75 | 0.99991(24) |
| 2.6 | 0.9996(22) | 0.9999(23) | 0.9997(21) | -0.0001(9) | 1.0002(20) | 1.0002(20) | 1.000(4) | 0.1251(3) | 0.9996(23) | 6/75 | 0.9998(4) |
| 3.0 | 0.999(4) | 1.001(4) | 1.000(3) | -0.0010(20) | 1.000(3) | 1.000(3) | 1.000(6) | 0.1251(5) | 0.999(4) | 8/75 | 0.9997(8) |
| 3.2 | 0.998(5) | 1.002(5) | 1.000(4) | -0.0022(28) | 1.000(4) | 1.000(4) | 1.000(7) | 0.1251(5) | 0.999(5) | 10/75 | 0.9996(10) |
| 3.4 | 0.996(6) | 1.005(6) | 1.001(5) | -0.004(4) | 0.999(4) | 0.999(4) | 1.001(8) | 0.1250(6) | 0.999(5) | 11/75 | 0.9997(12) |
| 3.5 | 0.995(6) † | 1.007(7) † | 1.001(5) † | -0.006(5) | 0.999(5) | 0.999(5) | 1.002(9) | 0.1249(7) | 0.999(6) | 13/75 | 0.9997(14) |

(All errors are total errors, with the same variations as in Section 5.3, except in the last column (posterior error). x̃_t is not used for ξ ≤ 0.1.) No significant deviation appears: of the 135 numbers 0 deviate by more than one error and 0 by more than two; the largest deviation is +1.0 (x̃_t/4x_p, ξ = 3.5). The errors of x_t/4x_p are 1.5–5.9 times those of the reference, at all fugacities and not only near the Potts end. The evidence prefers the common deviation to seven free ones by 13 to 30 units of ln E (prior ±0.3 for each deviation); against the version with the partners at their AT values the difference is -3.6 to +0.9.

*Which part of the assumption matters?* Posterior errors of x_t/4x_p [10⁻⁴] and of T_c [10⁻⁶]:

| ξ | reference | x̃_t, x̃_plaq with their own | x̃_p with its own | all three with their own | no partner levels |
|---|---|---|---|---|---|
| 0.001 | 0.77; 1.7 | 1.3; 1.7 | 2.1; 28 | 2; 33 | 2.4; 35 |
| 0.02 | 0.26; 1.1 | 0.67; 1.4 | 2.6; 29 | 3.9; 47 | 7.3; 89 |
| 0.15 | 0.11; 0.34 | 0.12; 0.34 | 0.44; 2.7 | 0.44; 2.7 | 1.3; 7.7 |
| 0.4 | 0.086; 0.16 | 0.089; 0.16 | 0.54; 1.6 | 0.55; 1.6 | 0.89; 2.6 |
| 1.0 | 0.2; 0.2 | 0.24; 0.2 | 0.68; 0.6 | 0.72; 0.61 | 1.1; 0.94 |
| 1.8 | 2.2; 0.38 | 2.7; 0.38 | 5.3; 1.1 | 5.5; 1.1 | 6.4; 1.4 |
| 2.2 | 4; 0.44 | 4.7; 0.44 | 11; 1.4 | 11; 1.4 | 12; 1.7 |
| 2.6 | 6.8; 0.58 | 9.6; 0.58 | 18; 1.6 | 18; 1.6 | 21; 1.9 |
| 3.0 | 12; 0.73 | 19; 0.75 | 28; 1.6 | 29; 1.7 | 33; 2 |
| 3.4 | 19; 0.84 | 37; 0.87 | 38; 1.6 | 47; 1.6 | 54; 2.1 |

The decisive assumption is x̃_p = x_p. For ξ ≥ 0.15 the error of x_t/4x_p is 2.0–6.6 times larger than in the reference if x̃_p has a deviation of its own, and only 1.0–2.1 times larger if x̃_t and x̃_plaq have. The reason is T_c: when T changes, x_p and x̃_p move in opposite directions, so their equality fixes T_c; without it the error of T_c is 1.8–16 times larger. With seven free deviations the partner levels improve x_t/4x_p by 11–65 % compared with fits without them. 

*Ratio of the pair means.* In (x_t + x̃_t)/4(x_p + x̃_p) both the first-order shift ±g/√2 and the effect of an error of T_c cancel. It is 1 on the AT line and is obtained from the fits with seven free deviations, i.e. without the assumption that a level and its partner have equal dimensions. Its values are in the last column of the second table of Section 1 (ξ ≥ 0.15): the errors are 0.8–1.5 times those of the reference, the largest deviation from 1 is -0.5 errors (ξ = 0.6). Section 3 extrapolates the pair means directly from the levels, without a fit (suggested by an extrapolation in `reviews/review_M3.md`). **Without equal dimensions of level and partner the precise statement is therefore one about the pair means; that x_t/4x_p itself has this precision needs x̃_p = x_p and equal deviations of x_t and x̃_t.** The pair means are not free of AT input either, except at level 1 and in Section 3: the fits contain the AT form of the splitting of a pair, x_t − x̃_t = √2g + … . If its first-order term in x̃_t alone, g(ℓ)/√2 with the running coupling of the fit, is changed by ±20 % (`checks7.py split`, T20b; pointed out in `reviews/review_M3b.md`), the ratio of the pair means at ξ = 3, 3.2, 3.4 moves by 1.9, 1.9, 2.0 quoted errors, while χ² changes by at most 6.6. (A change that decays more slowly, as the pure power ℓ^(−w(20)), shifts it by 3.7, 3.8, 3.9 errors, with changes of χ² up to 3.9.) At ξ = 0.8–2.6 χ² rises by at least 14 in both cases, so there the data themselves fix the splitting. (x_t/4x_p itself, with seven free deviations, moves by at most 0.2 of its errors at ξ ≥ 3.)

*Level 2 without the assumption.* Here x_t/4x_p is above 1 at all ξ ≥ 1.8: 1.0012(11), 1.0044(27), 1.010(5), 1.019(10), 1.025(13), 1.045(28), 1.04(4) at ξ = 1.8, 2.2, 2.6, 3, 3.2, 3.4, 3.5, that is by 1.1 to 2.0 quoted errors. The ratio of the pair means does not show this (0.9998(4), 0.9997(8), 0.9997(14), 0.9996(27), 1.000(4), 0.999(5), 1.000(4); at most 0.7 errors), so it is a shift between the two members of a pair, not of the pair. We read it as the effect of the orders that are neglected at this level: they act on the splitting of the pairs, and without the assumption nothing else fixes it. At level 3, where these orders have free amplitudes, the values are 1.0000(6), 0.9999(11), 0.9996(22), 0.999(4), 0.998(5), 0.996(6), 0.995(6). The reading is not proved by the data.

### 5.7 Test of the sector with odd N: levels of dimension 5/8

That the boundary condition ψ → −ψ gives the Z₂-odd sector of the orbifold is an assumption. If it is right, the sector also contains the Z₂-odd descendants of the twist fields, with weights (9/16, 1/16) and (1/16, 9/16): dimension 5/8 at every ξ, spin ±1/2, i.e. momentum K = π ± π/N, two states each. (At x_p = 1/4 they are the products of a fermion of one Ising model and the disorder operator of the other.)
These levels were computed at 11 fugacities for N = 5–15 with a separate program written from the model definition (`twist58.py`); they are not used in any fit. The two leading eigenvalues at K = π + π/N have equal modulus. With the couplings of the reference fits their size dependence follows without a new parameter (`twist58_theory.py`):

- *modulus*: orders g, g², γ², the spin-4 currents and T T̄; the coefficients of g² and γ² come from power series of the twisted correlators, and the same program reproduces the coefficients of σ used in the fits (Section 4.4). Third and higher orders and products of couplings are not included;
- *phase*: in the diagonal geometry O and the (1,2) operator give the two states opposite imaginary energies ±I (units 2π/ℓ) already in first order, I = √2·4^{−x_p}(½−x_p)γ − 8√2·4^{−(x_p+1/x_p)}g₁₂; the terms of order gγ and gg₁₂ are included as well. All other levels of this geometry depend on γ only in second order; in the fits γ is determined mainly by the row geometry (Section 5.4).

| ξ | N | γ(ℓ) | g(ℓ) | x from the modulus | calculated | I from the phase | first order | first and second order |
|---|---|---|---|---|---|---|---|---|
| 0.02 | 13 | -0.128 | 0.324 | 0.58287 | 0.57897 | -0.00056 | -0.00299 | +0.00604 |
| 0.1 | 13 | -0.072 | 0.231 | 0.60091 | 0.59956 | -0.00155 | -0.00512 | -0.00065 |
| 0.15 | 13 | -0.045 | 0.187 | 0.60883 | 0.60809 | -0.00100 | -0.00349 | -0.00031 |
| 0.2 | 13 | -0.023 | 0.151 | 0.61458 | 0.61424 | +0.00041 | -0.00131 | +0.00093 |
| 0.3 | 15 | +0.017 | 0.081 | 0.62188 | 0.62189 | +0.00498 | +0.00461 | +0.00531 |
| 0.4 | 13 | +0.051 | 0.068 | 0.62504 | 0.62515 | +0.01238 | +0.01200 | +0.01254 |
| 0.6 | 13 | +0.119 | 0.035 | 0.62710 | 0.62738 | +0.03026 | +0.02992 | +0.03002 |
| 1.0 | 13 | +0.246 | 0.016 | 0.62347 | 0.62332 | +0.07305 | +0.07212 | +0.07354 |
| 1.8 | 13 | +0.457 | 0.038 | 0.59931 | 0.59676 | +0.16281 | +0.16133 | +0.16602 |
| 2.6 | 13 | +0.612 | 0.059 | 0.55945 | 0.55692 | +0.24159 | +0.24345 | +0.25248 |
| 3.4 | 13 | +0.727 | 0.070 | 0.51263 | 0.51045 | +0.30340 | +0.31624 | +0.32786 |

![Levels of dimension 5/8: transfer matrix and calculation without a free parameter](fig/twist58.png)

The levels are up to 0.112 away from 5/8 at these sizes (ξ = 3.4). The calculation reproduces them to 0.0025 or better for ξ ≥ 0.1 and to 0.004 at ξ = 0.02, where g = 0.32; at ξ = 0.3, where γ is smallest, the difference falls as 58.8, 13.8, 4.2, 1.3, 0.3, -0.1 (units 10⁻⁴) for N = 5, 7, 9, 11, 13, 15. For ξ ≥ 1.8 it does not fall in this range (+24, +26, +25 at ξ = 1.8; -16, +11, +25 at ξ = 2.6; -90, -17, +22 at ξ = 3.4, same units, N = 9, 11, 13); it has the order of magnitude of the omitted terms (γ²g, γ⁴, ℓ⁻⁴), which were not calculated for these states. The phase is reproduced to 0.0005 or better for 0.2 ≤ ξ ≤ 1. At larger ξ the difference is -0.034, -0.048, -0.064 times γ³ (ξ = 1.8, 2.6, 3.4), i.e. of the first omitted order with a small coefficient; for ξ < 0.2, where g is large and I nearly vanishes, it is at most 0.0009 (ξ = 0.1, 0.15) and 0.007 (ξ = 0.02). The second-order terms improve the phase at ξ = 0.1, 0.15, 0.2, 0.3, 0.4, 0.6, 1 and make it worse at ξ = 0.02, 1.8, 2.6, 3.4 (measured − calculated without and with them: +0.0024, -0.0066; +0.0015, -0.0032; -0.0019, -0.0109; -0.0128, -0.0245): there the omitted third order is not smaller than the second. So the states of dimension 5/8 are present, with the corrections expected for the orbifold, and the operator O has the coupling γ that the fits assign to it, also near the Potts end. This is a test of the description, not a precise test of (A)–(D). All sizes: T22.

## 6. What the test can and cannot see

### 6.1 Wrong theories

χ² when one computed ingredient is replaced by a wrong one, *keeping all free amplitudes of the reference fit* (* = not converged, – = no finite result):

| ξ | data | correct | γ² terms = 0 | γ² terms × (−1) | γ² terms × 2 | γ² terms: row ↔ diagonal | g² terms = 0 | κ = −1 | no spin-4 cross terms | no (1,2) operator | no dimension-6 operators | no γ²g terms | no γ⁴g term | no γ²g² terms |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.001 | 70 | 7 | 7 | 7 | 7 | 7 | 99 | 40 | 10 | 12 | 10 | 7 | 7 | 7 |
| 0.005 | 70 | 7 | 7 | 7 | 7 | 7 | 121 | 67 | 9 | 13 | 12 | 7 | 7 | 7 |
| 0.02 | 70 | 13 | 13 | 13 | 13 | 13 | 134 | 97 | 18 | 20 | 40 | 13 | 13 | 13 |
| 0.05 | 70 | 9 | 9 | 11 | 10 | 11 | 134 | 113 | 50 | 63 | 18 | 9 | 9 | 9 |
| 0.1 | 70 | 5 | 5 | 7 | 5 | 6 | 226 | 38 | 68 | 153 | 5 | 5 | 5 | 5 |
| 0.15 | 75 | 5 | 5 | 6 | 5 | 6 | 542 | 29 | 100 | 286 | 5 | 5 | 5 | 5 |
| 0.2 | 75 | 2 | 2 | 2 | 2 | 2 | 3063 | 22 | 512 | 360 | 7 | 2 | 2 | 2 |
| 0.3 | 75 | 6 | 8 | 12 | 7 | 11 | 1154 | 4 | 310 | 216 | 29 | 6 | 6 | 6 |
| 0.4 | 75 | 5 | 118 | 451 | 117 | 371 | 1665 | 5 | 105 | 89 | 29 | 5 | 5 | 5 |
| 0.6 | 75 | 6 | 645 | 1257 | 387 | 1196 | 6 | 6 | 19 | 31 | 9 | 6 | 6 | 6 |
| 0.8 | 75 | 13 | 3532 | 10157 | 17517 | 9839 | 9 | 13 | 17 | 14 | 18 | 27 | 13 | 13 |
| 1.0 | 75 | 5 | 608 | 1059 | 9344 | –* | 5 | 5 | 8 | 6 | 7 | 41 | 5 | 5 |
| 1.4 | 75 | 4 | –* | 67 | 11347 | –* | 4 | 4 | 4 | 4 | 5 | 45 | 4 | 4 |
| 1.8 | 75 | 4 | –* | 59 | 5960 | –* | 4 | 4 | 4 | 4 | 4 | 38 | 4 | 4 |
| 2.2 | 75 | 5 | 672* | –* | 4915 | 56 | 5 | 5 | 6 | 5 | 5 | 38 | 5 | 5 |
| 2.6 | 75 | 6 | 62* | –* | 3780 | 53 | 7 | 6 | 9 | 6 | 6 | 37 | 7 | 6 |
| 3.0 | 75 | 8 | 207 | 48 | 49 | 234* | 10 | 8 | 15 | 8 | 8 | 31 | 9 | 8 |
| 3.2 | 75 | 11 | 173 | –* | 276 | 229 | 13 | 11 | 21 | 11 | 11 | 30 | 11 | 11 |
| 3.4 | 75 | 14 | 141 | 157 | 247* | 228 | 17 | 14 | 29 | 14 | 14 | 30 | 14 | 13 |
| 3.5 | 75 | 17 | 128 | 149 | 219 | 226 | 19 | 17 | 35 | 17 | 17 | 31 | 17 | 16 |

A wrong ingredient is rejected (χ² at least doubled and higher by more than 9) at the following fugacities. γ² terms = 0: ξ = 0.4–1, 3–3.5 (not converged at ξ = 1.4–2.6); γ² terms × (−1): ξ = 0.4–1.8, 3, 3.4, 3.5 (not converged at ξ = 2.2, 2.6, 3.2); γ² terms × 2: ξ = 0.4–3.2, 3.5 (not converged at ξ = 3.4); γ² terms: row ↔ diagonal: ξ = 0.4–0.8, 2.2, 2.6, 3.2–3.5 (not converged at ξ = 1–1.8, 3); g² terms = 0: ξ = 0.001–0.4; κ = −1: ξ = 0.001–0.2; no spin-4 cross terms: ξ = 0.05–0.6, 3.4, 3.5; no (1,2) operator: ξ = 0.05–0.6; no dimension-6 operators: ξ = 0.02, 0.3, 0.4; no γ²g terms: ξ = 0.8–3.4; no γ⁴g term: nowhere; no γ²g² terms: nowhere. Where it is not rejected, the free amplitudes of the reference fit can replace the ingredient. The largest change of x_t/4x_p by a wrong ingredient that is not rejected is -0.0004 for ξ ≤ 1.8 (“no (1,2) operator”, ξ = 0.001, χ² 12.1 against 7.3; 4.2 quoted errors) and -0.0015 for ξ ≥ 2.2 (“no γ²g terms”, ξ = 3.5, χ² 31.3 against 16.9; 0.7 quoted errors). Changes of more than one quoted error occur at ξ = 0.001, 0.15: there the result depends on the computed terms. At ξ = 0.8 the wrong theory “g² terms = 0” has even the lower χ² (9.2 against 13.0; it gives x_t/4x_p = 1.000): the data at this fugacity do not confirm these terms, and the value of level 3 relies on them there. At the neighbouring fugacities the data do not test them either (χ² without and with them: 5 and 5 at ξ = 1; 6 and 6 at ξ = 0.6).

### 6.2 Constant violations

A violation that is the same at all sizes, and the same for a level and its partner, is one of the fit parameters; so is a constant shift of x_σ or c. It is returned completely (fractions 1.00–1.00 for x_σ ± 0.001, c ± 0.01, x_t ± 0.01, x_plaq ± 0.01; T11). This only shows that the prior on δ is not restrictive. *If only the level with even N violates the relation*, the reference fit has no parameter for it. For x_t ± 0.01 χ² rises by more than 9 at ξ = 0.15–3. At ξ = 0.001–0.1, 3.2–3.5 it does not (for at least one sign), and only a part of the violation appears in the result (fractions 0.50–1.00; the rest is absorbed by the marginal coupling g). The fits with seven free deviations return it completely, with the larger errors of Section 5.6. *If x̃_p = x_p does not hold*, x_t/4x_p of the reference is shifted: x̃_p = 1.003·x_p (the same at all sizes) changes it by -0.0015, -0.0015, -0.0015, -0.0014, -0.0014, -0.0014 at ξ = 2.2, 2.6, 3, 3.2, 3.4, 3.5, i.e. by 3.7, 2.2, 1.1, 0.9, 0.7, 0.6 quoted errors, while χ² rises by 1.9, 0.5, 0.1, -0.0, -0.1, -0.2 only. It would be noticed in χ² (rise above 9) at ξ = 0.001, 0.05–1.4. The fits with seven free deviations measure x̃_p/x_p and find no difference (Section 5.6), with errors of 0.21, 0.36, 0.59, 0.68, 0.83, 0.90 % at these fugacities.

*One relation violated, the other three valid.* If three of the deviations are fixed to zero, the fourth is determined better (posterior errors):

| ξ | x_σ | x_t/4x_p | 4x_p·x_plaq | c | ln E: all imposed − all free |
|---|---|---|---|---|---|
| 0.001 | 0.125006(22) | 0.99997(6) | 1.00000(7) | 1.00004(25) | +33 |
| 0.005 | 0.125007(20) | 0.99994(5) | 0.99997(5) | 1.00003(20) | +33 |
| 0.02 | 0.124996(9) | 0.999980(21) | 0.999993(22) | 1.00001(7) | +38 |
| 0.05 | 0.124996(10) | 1.000006(19) | 1.000002(15) | 1.00000(9) | +38 |
| 0.1 | 0.125000(5) | 0.999986(16) | 0.999998(10) | 1.00000(5) | +39 |
| 0.15 | 0.1250009(29) | 0.999994(10) | 1.000003(8) | 1.00000(5) | +41 |
| 0.2 | 0.1250006(14) | 1.000000(8) | 1.000003(7) | 1.000000(18) | +43 |
| 0.3 | 0.1250008(22) | 1.000001(6) | 1.000002(6) | 0.999999(17) | +43 |
| 0.4 | 0.1250007(26) | 0.999999(5) | 0.999999(5) | 1.000000(11) | +43 |
| 0.6 | 0.125000(4) | 1.000001(6) | 1.000004(6) | 1.000002(16) | +42 |
| 0.8 | 0.125001(3) | 1.000003(5) | 1.000004(5) | 1.00000(3) | +42 |
| 1.0 | 0.124999(6) | 1.000000(10) | 1.000001(10) | 0.99999(7) | +39 |
| 1.4 | 0.124999(19) | 0.999988(28) | 0.999988(28) | 1.0000(3) | +34 |
| 1.8 | 0.12500(5) | 0.99997(7) | 0.99997(7) | 0.9999(8) | +30 |
| 2.2 | 0.12501(9) | 0.99994(14) | 0.99994(14) | 0.9998(13) | +28 |
| 2.6 | 0.12506(15) | 0.99991(25) | 0.99991(25) | 0.9995(21) | +26 |
| 3.0 | 0.12514(24) | 0.9999(4) | 0.9999(4) | 0.999(3) | +24 |
| 3.2 | 0.1252(3) | 1.0000(5) | 1.0000(5) | 0.999(4) | +23 |
| 3.4 | 0.1253(4) | 1.0001(6) | 1.0001(6) | 0.999(5) | +22 |
| 3.5 | 0.1253(4) † | 1.0002(6) † | 1.0002(6) † | 0.999(5) † | +22 |

The largest of the 80 deviations is -1.3 posterior errors (x_t/4x_p, ξ = 0.005); 1 exceed one. The evidence for all four relations together is higher than for free deviations (prior ±0.3 each) by 22 to 43 units of ln E at every fugacity; the number depends on that prior width (a prior ten times narrower would lower it by up to 9.2). Near the Potts end the error of x_t/4x_p is smaller than in the reference fits, because x_σ = 1/8 and 4x_p·x_plaq = 1 then help to fix the marginal coupling g.

### 6.3 Slowly decaying violations

A violation ∝ (ℓ/20)^{−0.3} is a harder test. The table gives the shift of the result in units of its quoted error and, in parentheses, the rise of χ², for the signs + / − of the violation; bold: neither χ² (rise < 9) nor the result (shift < 3 quoted errors) shows it. x̃_p·(1 ± 0.003): shift of x_t/4x_p. (* = fit not converged; – = the fit gave no finite result. For ξ ≤ 0.1 x̃_t is not used in the fits, so the columns for x_t with common deviations coincide, and likewise those with seven free deviations. x_plaq and constant violations: T11.)

| ξ | x_σ ± 0.001 | x_t and x̃_t ± 0.01 | only x_t ± 0.01 | only x_t ± 0.01, seven free deviations | x_t ± 0.01, x̃_t ∓ 0.01 | x_t ± 0.01, x̃_t ∓ 0.01, seven free deviations | c ± 0.01 | only x̃_p·(1 ± 0.003) |
|---|---|---|---|---|---|---|---|---|
| 0.001 | 3.6 (7.1) / 3.6 (6.2) | 34.3 (3.5) / 34.4 (0.8) | 34.3 (3.5) / 34.4 (0.8) | 5.8 (3.8) / 5.8 (0.3) | 34.3 (3.5) / 34.4 (0.8) | 5.8 (3.8) / 5.8 (0.3) | 10.2 (3.1) / 10.2 (2.9) | 10.8 (29.8) / 8.8 (34.3) |
| 0.005 | 4.7 (8.1) / 4.6 (7.3) | 40.9 (11.7) / 41.0 (14.9) | 40.9 (11.7) / 41.0 (14.9) | 7.4 (9.8) / 7.4 (10.3) | 40.9 (11.7) / 41.0 (14.9) | 7.4 (9.8) / 7.4 (10.3) | 12.9 (3.5) / 12.8 (3.0) | 13.1 (22.9) / 14.3 (6.2) |
| 0.02 | 15.7 (21.0) / 15.6 (20.9) | 30.4 (24.4) / 30.4 (46.0) | 30.4 (24.4) / 30.4 (46.0) | 6.5 (19.5) / 7.4 (31.3) | 30.4 (24.4) / 30.4 (46.0) | 6.5 (19.5) / 7.4 (31.3) | 67.3 (6.6) / 67.4 (5.8) | 8.6 (31.5) / 9.5 (3.7) |
| 0.05 | 29.6 (20.4) / 29.6 (20.3) | 19.5 (52.9) / 19.5 (80.5) | 19.5 (52.9) / 19.5 (80.5) | 14.5 (46.0) / 14.5 (67.9) | 19.5 (52.9) / 19.5 (80.5) | 14.5 (46.0) / 14.5 (67.9) | 86.7 (6.8) / 86.7 (7.5) | 5.2 (65.7) / 5.0 (48.0) |
| 0.1 | 62.1 (63.5) / 62.1 (67.2) | 67.1 (110) / 66.8 (121) | 67.1 (110) / 66.8 (121) | 35.9 (104) / 35.6 (117) | 67.1 (110) / 66.8 (121) | 35.9 (104) / 35.6 (117) | 157.9 (15.2) / 158.0 (14.6) | 16.2 (411) / 16.0 (375) |
| 0.15 | 227.5 (283) / 226.6 (295) | 346.7 (595) / 341.2 (355) | 514.0 (444) / 263.8 (487) | 96.2 (767) / 96.4 (730) | – / – | 102.1 (1623) / 101.7 (1577) | 184.9 (78.4) / 184.9 (78.1) | 81.7 (398) / 65.2 (396) |
| 0.2 | 510.2 (1253) / 510.2 (1268) | 441.1 (4088) / 434.0 (879) | 380.9 (732)* / 965.5 (742) | 123.1 (1937) / 98.1 (352) | – / 2645.3 (1028) | 118.6 (391) / 98.6 (362) | 490.7 (193) / 489.5 (186) | 96.2 (568) / 83.6 (613) |
| 0.3 | 287.4 (425) / 287.3 (421) | 299.5 (7614) / 307.2 (1750) | 19.7 (21.9)* / 134.5 (22.3) | 142.9 (2905) / 145.3 (1165) | 26.5 (22.3)* / 130.2 (22.5) | 146.3 (1220) / 146.2 (1171) | 512.3 (269) / 512.3 (264) | 61.0 (962) / 57.8 (819) |
| 0.4 | 275.3 (92.0) / 275.2 (92.9) | 363.2 (984) / 415.7 (2076) | 155.2 (37.6)* / 901.9 (42.2) | 112.3 (3058) / 108.6 (977) | 497.9 (41.3)* / 1174.1 (38.8) | 111.2 (994) / 110.7 (955) | 809.4 (1065) / 809.0 (1034) | 76.7 (599) / 74.5 (424) |
| 0.6 | 151.1 (32.1) / 151.2 (30.7) | 462.7 (4935) / 438.2 (2718) | 258.2 (53.0) / 412.7 (163)* | 96.5 (1991) / 85.1 (497) | 148.5 (49.9)* / 696.3 (167)* | 91.6 (746) / 80.6 (359) | 498.3 (184) / 496.4 (188) | 68.2 (257) / 71.0 (262) |
| 0.8 | 175.5 (72.9) / 175.9 (68.2) | 521.2 (8143) / 508.5 (8130) | 4026.5 (1374) / 6597.1 (1121) | 162.5 (4404) / 161.2 (4352) | 3973.7 (1429) / 6881.8 (1136) | 148.2 (1556) / 131.2 (1138) | 274.6 (345) / 273.8 (353) | 82.0 (1279) / 83.2 (1332) |
| 1.0 | 127.4 (162) / 130.2 (116) | 410.8 (1826) / 405.5 (2090) | 201.7 (8310) / 1987.4 (551) | 107.9 (1100) / 108.5 (1065) | 1138.2 (773) / 1295.7 (709) | 103.4 (497) / 100.2 (612) | 109.3 (87.7) / 109.0 (89.6) | 53.8 (414) / 53.8 (420) |
| 1.4 | 33.1 (40.2) / 33.4 (43.2) | 106.2 (1423) / 107.3 (1454) | 57.0 (1437) / 48.7 (2866) | 34.1 (334) / 34.8 (427) | 48.2 (1678) / 9.7 (58.7) | 34.9 (78.9) / 34.6 (87.9) | 24.6 (14.8) / 24.6 (12.7) | 11.0 (46.6) / 11.0 (45.2) |
| 1.8 | 12.7 (6.6) / 12.7 (6.2) | 37.8 (553) / 38.6 (745) | 21.7 (180) / 22.2 (664) | 13.0 (119) / 13.8 (216) | 2.6 (413) / 2.5 (1746) | 12.9 (18.3) / 13.4 (27.0) | 8.6 (3.6) / 8.6 (2.2) | 3.8 (5.3) / 3.8 (5.9) |
| 2.2 | 6.2 (1.8) / 6.2 (1.0) | 19.8 (192) / 20.5 (256) | 11.8 (87.4) / 12.3 (189) | 6.3 (50.7) / 6.8 (67.1) | 3.2 (240) / 4.4 (959) | 6.2 (11.7) / 6.5 (14.1) | 4.4 (1.3) / 4.4 (0.4) | **2.0 (0.9)** / **2.0 (1.4)** |
| 2.6 | 3.4 (0.7) / 3.4 (0.1) | 11.7 (61.9) / 12.0 (75.8) | 6.7 (21.5) / 6.7 (33.6) | 2.8 (17.0) / 3.0 (24.7) | 1.2 (61.0) / 1.8 (102) | **2.7 (7.3)** / 2.8 (11.5) | **2.6 (0.6)** / **2.6 (-0.1)** | **1.1 (0.2)** / **1.1 (0.5)** |
| 3.0 | **2.0 (0.3)** / **2.0 (-0.0)** | 6.6 (22.0) / 6.8 (23.9) | 3.5 (5.1) / 3.5 (13.8) | **1.4 (5.7)** / 1.4 (11.4) | 0.3 (11.8) / 0.4 (22.0) | **1.2 (3.4)** / 1.2 (10.0) | **1.6 (0.4)** / **1.6 (-0.2)** | **0.6 (0.0)** / **0.6 (0.2)** |
| 3.2 | **1.5 (0.2)** / **1.5 (-0.0)** | 5.2 (14.3) / 5.3 (14.0) | **2.6 (2.3)** / 2.6 (10.1) | **1.0 (3.2)** / **1.1 (8.3)** | **0.1 (3.6)** / 0.0 (16.9) | **0.9 (2.1)** / 0.8 (9.1) | **1.3 (0.3)** / **1.3 (-0.2)** | **0.4 (-0.0)** / **0.4 (0.2)** |
| 3.4 | **1.2 (0.2)** / **1.2 (-0.0)** | 4.4 (9.3) / 4.5 (7.9) | **2.0 (0.7)** / **2.1 (7.5)** | **0.8 (1.7)** / **0.9 (5.7)** | **0.4 (-0.0)** / 0.3 (13.8) | **0.7 (1.3)** / **0.7 (7.4)** | **1.0 (0.2)** / **1.0 (-0.2)** | **0.3 (-0.1)** / **0.3 (0.2)** |
| 3.5 | **1.0 (0.2)** / **1.0 (-0.1)** | 4.1 (7.6) / 4.1 (6.0) | **1.8 (0.2)** / **1.9 (6.7)** | **0.7 (1.3)** / **0.8 (4.8)** | **0.5 (-1.0)** / 0.4 (13.0) | **0.6 (1.0)** / **0.7 (6.6)** | **1.0 (0.2)** / **1.0 (-0.2)** | **0.3 (-0.1)** / **0.3 (0.2)** |

Such a violation vanishes for ℓ → ∞, so an unchanged result would be the correct extrapolation. A large rise of χ² means that the violation would be noticed; a large shift with a small rise of χ² means that it would be mistaken for a constant one; small numbers for both (bold) mean that it would not be noticed at all. *x_σ ± 0.001:* noticed in χ² at ξ = 0.02–1.4; mistaken for a constant deviation at ξ = 0.001, 0.005, 1.8–2.6; not noticed at ξ = 3–3.5. *x_t and x̃_t ± 0.01:* noticed in χ² at ξ = 0.005–3.2; mistaken for a constant deviation at ξ = 0.001, 3.4, 3.5; missed nowhere. *only x_t ± 0.01:* noticed in χ² at ξ = 0.005–2.6; mistaken for a constant deviation at ξ = 0.001, 3; not noticed at ξ = 3.2–3.5. *only x_t ± 0.01, seven free deviations:* noticed in χ² at ξ = 0.005–2.6; mistaken for a constant deviation at ξ = 0.001; not noticed at ξ = 3–3.5. *x_t ± 0.01, x̃_t ∓ 0.01:* noticed in χ² at ξ = 0.005–3; mistaken for a constant deviation at ξ = 0.001; not noticed at ξ = 3.2–3.5. *x_t ± 0.01, x̃_t ∓ 0.01, seven free deviations:* noticed in χ² at ξ = 0.005–2.2; mistaken for a constant deviation at ξ = 0.001; not noticed at ξ = 2.6–3.5. *c ± 0.01:* noticed in χ² at ξ = 0.1–1.4; mistaken for a constant deviation at ξ = 0.001–0.05, 1.8, 2.2; not noticed at ξ = 2.6–3.5. *only x̃_p·(1 ± 0.003):* noticed in χ² at ξ = 0.001, 0.05–1.4; mistaken for a constant deviation at ξ = 0.005, 0.02, 1.8; not noticed at ξ = 2.2–3.5. *x_plaq and x̃_plaq ± 0.01:* noticed in χ² at ξ = 0.001–2.6; not noticed at ξ = 3–3.5. *only x_plaq ± 0.01:* noticed in χ² at ξ = 0.001–3.5; missed nowhere. **Where χ² does not rise, this analysis cannot distinguish a slowly decaying term of that size from a constant violation or from omitted corrections**; the quoted errors assume that no such term exists outside the theory.

### 6.4 The energy level is the thermal operator

ln(dx_σ/dT) and ln(dx_p/dT) at T_c in the diagonal geometry, fitted with a common exponent 2−x_ε and correction exponents only:

| ξ | x_ε from slopes | level x_t | deviation/error | slope ratio p/σ | 2^(8x_p−1) | deviation/error | χ²/data |
|---|---|---|---|---|---|---|---|
| 0.001 | 1.817(4) | 1.9390 | -27.8 | 5.788(21) | 7.3526 | -73.1 | 1210.6/16 |
| 0.005 | 1.912(19) | 1.8645 | +2.6 | 8.21(29) | 6.6311 | +5.5 | 251.6/16 |
| 0.02 | 1.86(5) | 1.7334 | +2.7 | 6.0(3) | 5.5287 | +1.5 | 152.5/16 |
| 0.05 | 1.633(15) | 1.5910 | +2.8 | 4.86(3) | 4.5380 | +9.3 | 35.8/16 |
| 0.1 | 1.462(9) | 1.4475 | +1.7 | 3.798(11) | 3.7193 | +7.3 | 32.7/16 |
| 0.15 | 1.355(6) | 1.3509 | +0.8 | 3.244(9) | 3.2533 | -1.1 | 13.8/16 |
| 0.2 | 1.280(5) | 1.2785 | +0.2 | 2.925(9) | 2.9426 | -1.9 | 6.8/16 |
| 0.3 | 1.173(5) | 1.1739 | -0.2 | 2.539(6) | 2.5454 | -1.0 | 2.5/16 |
| 0.4 | 1.099(5) | 1.0999 | -0.2 | 2.294(6) | 2.2969 | -0.6 | 0.8/16 |
| 0.6 | 0.997(4) | 0.9976 | -0.1 | 1.994(7) | 1.9935 | +0.0 | 0.1/16 |
| 0.8 | 0.927(6) | 0.9265 | +0.1 | 1.807(9) | 1.8063 | +0.0 | 0.1/16 |
| 1.0 | 0.872(7) | 0.8713 | +0.1 | 1.674(10) | 1.6731 | +0.1 | 0.1/16 |
| 1.4 | 0.786(7) | 0.7850 | +0.1 | 1.484(10) | 1.4845 | -0.1 | 0.3/16 |
| 1.8 | 0.719(8) | 0.7159 | +0.3 | 1.347(11) | 1.3490 | -0.2 | 0.7/16 |
| 2.2 | 0.662(9) | 0.6567 | +0.6 | 1.241(13) | 1.2427 | -0.2 | 1.3/16 |
| 2.6 | 0.609(8) | 0.6044 | +0.6 | 1.156(17) | 1.1559 | +0.0 | 2.1/16 |
| 3.0 | 0.561(12) | 0.5573 | +0.3 | 1.071(22) | 1.0829 | -0.5 | 3.7/16 |
| 3.2 | 0.544(14) | 0.5353 | +0.6 | 1.02(6) | 1.0503 | -0.6 | 5.0/16 |
| 3.4 | 0.534(9) | 0.5134 | +2.2 | 1.010(16) | 1.0189 | -0.5 | 6.4/16 |
| 3.5 | 0.526(11) | 0.5080 | +1.6 | 0.993(16) | 1.0113 | -1.1 | 8.0/16 |

First-order perturbation theory predicts the slope ratio 2^{8x_p−1}. At ξ = 0.15–3.2 the exponent agrees with the energy level within 0.8 errors (errors 0.004–0.014) and the slope ratio with the prediction within 1.9 errors; this is an independent determination of the thermal exponent. At ξ = 0.001–0.1 the fit function, which contains only powers, is not adequate (logarithms of the KT point) and χ² is bad. At ξ = 3.4, 3.5 the exponent from the slopes is 0.534(9), 0.526(11), i.e. +2.2, +1.6 errors away from the level (the level value itself is uncertain at 3.5). There the exponent 16x_p − 2 of the marginal operator is below 0.1; its effect is nearly logarithmic and is not contained in the fit function.

### 6.5 Control beyond the end point

(“Beyond the end point” is a result of the AT description: ξ* = 3.484(10), Section 7.2; ξ = 3.5 is only 1.6 errors above it. T_c(4.0) = 0.29702 is compatible with the published T* = 0.29(2) of the end point.)

Spectra for ξ = 4.0 (N ≤ 20, L ≤ 18) had been computed early in this work, but the earlier versions of this text did not mention them; the third reviewer found them in the data and asked for this section. A later reviewer (`reviews/review_M3.md`) found that the numbers given for ξ = 4.0 were those of a fit that did not reproduce itself when it was repeated; the numbers here are those of the converged fits (posterior errors only; ξ = 3.2, 3.4, 3.5 are shown for comparison):

| ξ | priors | x_σ | x_t/4x_p | 4x_p·x_plaq | c | χ²/data | χ² with (A)–(D) imposed | w(20), imposed | g(20), imposed | runaway after … e-folds |
|---|---|---|---|---|---|---|---|---|---|---|
| 3.2 | reference | 0.1252(3) | 0.9998(15) | 1.0003(15) | 0.999(4) | 11.0/75 | 11.8 | +0.1524(6) | 0.0657(14) | – |
| 3.4 | reference | 0.1253(4) | 0.9998(19) | 1.0003(18) | 0.998(5) | 13.9/75 | 15.0 | +0.0710(7) | 0.0678(16) | – |
| 3.5 | reference | 0.1253(4) | 0.9998(20) | 1.0004(20) | 0.998(5) | 16.9/75 | 18.1 | +0.0317(7) | 0.0686(17) | 145 |
| 3.5 | Ṽ prior × 3 | 0.1254(4) | 0.9998(20) | 1.0004(20) | 0.998(5) | 11.8/75 | 12.8 | +0.0318(8) | 0.0687(17) | 150 |
| 4 | reference | 0.1235(9) | 0.998(3) | 0.999(3) | 1.000(17) | 69.9/49 | 62.7 | -0.1518(14) | 0.0646(27) | 15 |
| 4 | Ṽ prior × 3 | 0.1256(15) | 0.999(4) | 0.999(4) | 1.004(19) | 6.2/49 | 8.9 | -0.1515(19) | 0.0718(42) | 15 |

At ξ = 4.0, which lies beyond the end point if the AT description holds (N ≤ 20, L ≤ 18; not one of the 20 points), the reference fit is poor: χ² = 70 for 49 data (63 with (A)–(D) imposed), against 17 for 75 at ξ = 3.5. 46 of it comes from the uncomputed dressing of the Ṽ term in x_plaq (up to 4.4 prior widths), 1 from the data. The deviations are nevertheless compatible with zero (x_σ = 0.1235(9), x_t/4x_p = 0.998(3), c = 1.000(17)). With three times wider priors for this term χ² is 6, 9 with (A)–(D) imposed, and x_t/4x_p = 0.999(4): the relations pass (χ² can be larger with free deviations than with (A)–(D) imposed: the prior widths depend on the result through b_T, and the fit is repeated until it reproduces itself, which is not the same as the smallest χ²). The high χ² with the unchanged prior is no sign of the transition: it belongs to a term whose size dependence is fitted at ξ ≤ 3.5, too, and χ² grows gradually towards the end point (8, 11, 14, 17 at ξ = 3.0, 3.2, 3.4, 3.5). The free fit at ξ = 4.0 was started from 8 points. 7 of them end in the minimum of the table; 1 did not converge. At ξ = 3.2, 3.4, 3.5 all starting points (3) lead to one minimum. (Part of the larger errors comes from the missing sizes: ξ = 3.4 cut to N ≤ 20, L ≤ 18 gives x_t/4x_p = 0.9997(25), x_σ = 0.1251(8), against 0.9998(19), 0.1253(4) with all sizes.)

*Sizes ℓ ≥ 14.* On the critical line the fits with ℓ ≥ 14 and ℓ ≥ 16 agree. At ξ = 4.0 the reference fit with ℓ ≥ 14 fails (χ² = 81 for 63 data; x_t/4x_p = 0.9714(15); with (A)–(D) imposed χ² = 32), while at ξ = 3.5 χ² is 42 for 89 data. With the wider prior of the Ṽ term it is χ² = 19 for 63 data, x_t/4x_p = 0.999(4), and χ² = 24 with (A)–(D) imposed. 

So at ξ = 4.0 the relations pass for ℓ ≥ 16 if one prior is widened that concerns only x_plaq and its partner. This is expected if the end point is a four-state Potts point and ξ = 4.0 lies on the weakly first-order side: the correlation length is then finite but much larger than 31, the running couplings of the AT description still apply, and constant deviations from (A)–(D) are not generated. It means that *compatibility with (A)–(D) does not show that a point is critical*. In the AT description the difference between ξ = 3.4 and ξ = 4.0 is in the running couplings, in their distance from the separatrix.

*Distance from the separatrix.* The table gives the amount by which w(20) could be lower before the flow runs away (`margin7.py`; fits with (A)–(D) imposed, the other couplings at ℓ = 20 unchanged, posterior errors; w = 1/x_p − 2 for ξ ≤ 0.6, 16x_p − 2 for ξ ≥ 0.8):

| ξ | 0.001 | 0.005 | 0.02 | 0.05 | 0.1 | 0.6 | 1.8 | 2.2 | 2.6 | 3 | 3.2 | 3.4 | 3.5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| w(20) | 0.418 | 0.436 | 0.502 | 0.627 | 0.818 | 2.010 | 0.865 | 0.630 | 0.423 | 0.238 | 0.152 | 0.071 | 0.032 |
| distance | 0.00604(22) | 0.03000(17) | 0.11789(11) | 0.28516(12) | 0.53906(7) | 1.96855(8) | 0.8324(4) | 0.5922(6) | 0.3826(8) | 0.1975(11) | 0.1126(12) | 0.0323(14) | -0.0063(15) |

For 0.05 ≤ ξ ≤ 2.6 the distance is at least 0.28, and the ambiguity does not matter. It goes to zero at the Potts end (ξ* = 3.484(10)) and also at close packing, where the line starts at the KT point; there it is proportional to ξ (distance/ξ = 6.0, 6.0, 5.9, 5.7 at ξ = 0.001, 0.005, 0.02, 0.05). With the constants of the flow cut one order lower (k₆ = k₇ = r₈ = 0) and the fit repeated the distances for ξ ≤ 0.05 change by at most 0.0002. So for ξ ≤ 0.02 as well as for ξ ≥ 3 it follows only from the AT flow that a point lies on the critical side. At small ξ this is supported by the KT temperature that was found directly at ξ = 0 (Section 7.1); at the Potts end there is no such support.

*The test without a fit beyond the end point.* R of Section 3 at T_× for N = 9 / 13 / 17 and for the largest N (`control2.py`):

| ξ | R(N), N = 9 / 13 / 17 | largest N | R | limit, power N⁻² | x_p = x̃_p |
|---|---|---|---|---|---|
| 3 | 1.0138 / 1.0075 / 1.0049 | 21 | 1.0035 | 1.001 | 0.1395 |
| 3.4 | 1.0152 / 1.0092 / 1.0066 | 21 | 1.0052 | 1.003 | 0.1292 |
| 3.5 | 1.0157 / 1.0098 / 1.0071 | 21 | 1.0057 | 1.003 | 0.1267 |
| 4 | 1.0182 / 1.0130 / 1.0106 | 19 | 1.0099 | 1.007 | 0.1156 |
| 6 | 1.0372 / 1.0354 / 1.0379 | 19 | 1.0394 | – | 0.0823 |
| 8 | 1.0579 / 1.0684 / 1.0845 | 19 | 1.0927 | – | 0.0608 |

This test does not see the end point: at ξ = 4.0 R decreases with N as on the critical line, and its simple limits increase smoothly with ξ (1.001, 1.003, 1.003, 1.007 at ξ = 3, 3.4, 3.5, 4). Only at ξ = 6 and 8 R increases with N for the larger sizes, away from 1, as it must where the transition is strongly first order. R itself differs from 1 by only 4 % and 9 % there.

What excludes these three points from the AT line without a fit is x_p itself. On the line it is not smaller than 1/8, and its finite-size corrections are small there (at ξ = 3.4 x_p(T_×) = 0.1292 for N = 21, 0.1284(3) extrapolated). At ξ = 4.0 x_p(T_×) is 0.1160 for N = 9 and 0.1156 for N = 19, at ξ = 6 and 8 0.082 and 0.061. So ξ = 4.0 does not lie on the critical line of the AT description, although (A)–(D) pass there; in the fits this appears as w(20) < 0.

## 7. The two ends

### 7.1 Close-packed end

*Test of the extrapolation.* T_c and x_p at ξ = 0.005 and 0.001 were predicted from the reference fits at 0.02 ≤ ξ ≤ 0.6 and stored at 22:21 UTC, before the first spectrum at these fugacities was computed (`predkt.py`, `data/blind/pred_kt.json`; series in √ξ with x_p(0) = 1/2, error = half the range of five or four versions):

| ξ | T_c predicted | T_c found | x_p predicted | x_p found | running x_p(20) |
|---|---|---|---|---|---|
| 0.001 | 0.659645(13) | 0.659640(23) | 0.48487(13) | 0.4848(4) | 0.4136 |
| 0.005 | 0.658613(8) | 0.6586100(28) | 0.46622(13) | 0.46616(12) | 0.4105 |

The differences found − predicted, in units of the two errors combined, are -0.2 (T_c, ξ = 0.001), -0.3 (T_c, ξ = 0.005), -0.2 (x_p, ξ = 0.001), -0.4 (x_p, ξ = 0.005). The extrapolation is confirmed.

*Direct calculation at ξ = 0.* (Note added in the preparation of this submission: the value of T_KT found in this paragraph is not part of the claim; it disagrees with published values and was not examined for this submission.) The same matrices work for close packing (N ≤ 20; `kt0.py`). There the winding number is conserved; for odd N its smallest values are ±½, and x̃_p and x̃_plaq are exactly degenerate (to 3·10⁻¹⁵ in the numbers). At the KT point these two levels and x_p (even N) form one SU(2) triplet. The marginal coupling shifts all three by the same amount, so the temperature at which x_p(N) = x̃_p(N) has no logarithmic corrections. This is the first criterion of the level spectroscopy of Nomura and Okamoto as described by Otsuka (arXiv:0908.0120), who notes that the half-charge excitations it needs are absent in the dimer model on ordinary periodic strips; the cylinders with odd N contain them. No fit and no computed coefficient is needed. The crossing (even-N levels interpolated to odd N) is at T = 0.65997, 0.65994, 0.65993, 0.65992, 0.65992, 0.65991 for N = 9, 11, 13, 15, 17, 19; the last two values give 0.65989 with a correction ∝ 1/N² and 0.65987 with one ∝ 1/N. So T_KT = 0.65988(5), in agreement with the extrapolation from ξ ≥ 0.001, T_c(0) = 0.6599. The precision of the reference fits rests on x̃_p = x_p (Section 5.6). Here the temperature where this holds is found to be the end of the critical line also if T_c(ξ) is taken from fits without any partner level (T_c = 0.65961(3) at ξ = 0.001, against 0.6596397(17) in the reference fit; posterior errors). (The exponents themselves are far from their limits because of the logarithms: at the crossing for N = 19 x_p = 0.421, x_plaq = 0.784, x_σ = 0.141.) Otsuka used the second criterion, (3x_p + x_plaq)/4 = ½, on strips with L ≤ 20 and found K = 1/T = 1.523, i.e. T = 0.6566 (no error given). It removes only the first order of the marginal coupling: at the crossing temperature the combination is still 0.512 for N = 19. On our strips of even width along a lattice axis, the geometry of that paper, the same criterion gives T = 0.6535, 0.6539, 0.6543, 0.6546 for L = 14, 16, 18, 20; extrapolations with 1/L² from successive pairs give 0.6546, 0.6553, 0.6557, 0.6561, still rising. So the lower value of that paper is explained by the slow convergence of this criterion. A third estimate uses even sizes only: the two lowest levels of the sector of the energy operator have different winding numbers at ξ = 0 and belong to one multiplet at the KT point; they cross at T = 0.65866, 0.65902, 0.65924 (N = 16, 18, 20) and 0.65950, 0.65972, 0.65985 (L = 16, 18, 20), which approaches the same temperature.

*The reference theory at ξ = 0.* The fit of Section 5.1 was repeated at ξ = 0 with x_σ, x_p, x_plaq, c and the partner levels (N ≤ 20, L ≤ 20, odd N ≤ 19; without x_t, which is degenerate with the marginal operators at this point, so that (B) is not tested). Result: T_c = 0.65991(5), x_σ = 0.12503(12), 4x_p·x_plaq = 1.0003(8), c = 1.0001(6), χ² = 3.0 for 43 data; 3.4 with (A), (C), (D) imposed (ln E higher by 20). The errors contain the posterior width and the largest shift among the variations ℓ ≥ 14, s = 1, k_G = 4 and the other minima. The fit was started from 5 values of γ(20); besides the minimum with the highest evidence (γ(20) = -0.08) there are 2 with ln E lower by less than 10, at γ(20) = -0.19 (ln E -4.3), -0.04 (ln E -7.5). So γ is not determined at this point (for ℓ ≥ 14 it is -0.09), but T_c and the deviations are compatible in all of them. Without the partner levels T_c is not determined here (± 0.002), because x_t is not used. The couplings were not told that this is a KT point: w(20) = 0.4131(10), while the separatrix w = √2g − g²/2 is at 0.4175 for the fitted g(20) = 0.3349; x_p after 80 e-folds of length is 0.4977(23) (on the separatrix it would be 0.497, still not 1/2, because w decreases only as 1/ln ℓ).

*Extrapolation to ξ = 0* with three fit functions (ξ ≤ 0.6): T_c(0) = 0.65987 [1,ξ,ξ^2,ξ^3; χ² = 169.7 for 6 degrees of freedom]; 0.65990 [1,ξ,ξ^2,ξ^3,ξ^4; χ² = 0.2 for 5 degrees of freedom]; 0.65990 [1,ξ,ξ^1.5,ξ^2,ξ^3; χ² = 8.0 for 5 degrees of freedom]; the acceptable ones give 0.65990 and 0.65990. At the KT point the monomer fugacity and the lattice potential are both marginal, and the product of the two couplings is an invariant of the one-loop flow; this gives 1/x_p − 2 ∝ √ξ for small ξ. The values of (1/x_p−2)²/ξ from the reference fits vary from 3.94 (ξ = 0.001) to 6.73 (ξ = 0.6), while (1/x_p−2)² itself changes by a factor of 1024: a series ξ(a₀ + a₁ξ^½ + … ) with five terms, i.e. x_p(0) = 1/2, reproduces the 10 values for ξ ≤ 0.6 to 0.06 % (0.03 % for ξ ≤ 0.3); with a constant in addition to three or four terms the fits for ξ ≤ 0.3 and ξ ≤ 0.6 give x_p(0) between 0.498 and 0.498 (`ends7.py`; χ² is not used here, because the errors of x_p are far smaller than the accuracy of such truncated series). So x_p → 1/2 at close packing is compatible with the data. ξ = 0.001 is 0.0003 below that end in T.

### 7.2 Potts end

At the four-state Potts point V = (4,0) is marginal and γ decays only as ℓ^{−1/8}. Two difficulties follow. (i) g decreases only logarithmically, and in x_t alone a constant δ_t is hard to distinguish from g/√2 for ℓ ≤ 31; no other level with even N depends on g strongly enough to fix it (σ: C_σ = 0.088). This was the main weakness of the earlier versions of this work. The partner levels reduce it in two ways: x̃_p = x_p fixes T_c, whose error is otherwise correlated with those of x_t, x_p and g, and x̃_t is shifted by −g/√2. The first matters more (Section 5.6). Both rest on the assumption that a level and its partner have equal dimensions or deviations; without it the errors are nearly as large as without the partner levels, except for the ratio of the pair means. (ii) γ²(20) ≈ 0.5, so the expansion in γ converges slowly and many orders have to be computed or allowed for. With the partner levels the free fits converge at all fugacities up to 3.5. The γ⁴g term of x_t, which was important in the versions without odd N, now has little influence: if the computed coefficient E5 is replaced by a free amplitude of natural size (“no gam^4g” in T7), x_t/4x_p at ξ = 3, 3.2, 3.4, 3.5 is 0.9998(12), 0.9997(15), 0.9997(19), 0.9997(21) (posterior errors), against 0.9998(12), 0.9998(15), 0.9998(19), 0.9998(20) with E5. The value of a coarser quadrature, which is wrong by 1.1 in both geometries (`history.md`, item 14 (d)), raises χ² by 7–10 for ξ ≥ 2.2 and changes x_t/4x_p by at most 0.0006; smaller changes are not resolved: when E5 − E3²/√2 is multiplied by 0 or 1 with the same prior width for the remainder, ln E of the free fits differs by at most 1.1 (T10c). Imposing (A)–(D) raises χ² by 0.5, 0.7, 1.0, 1.2 (four constraints). The relations pass in a similar way at ξ = 4.0, beyond the end point (Section 6.5): in this region the result is “no contradiction”, not a confirmation.

*Location of the end point.* With (A)–(D) *imposed* the running couplings at ξ = 3.0, 3.2, 3.4, 3.5 are interpolated in ξ; the end point is where the trajectory meets the separatrix of the flow. The flow is followed for 60 e-folds of length; γ has then decayed below 10⁻³, and the point is compared with the SU(2)-symmetric line w = √2g − g²/2, the separatrix for γ = 0. A trajectory that leaves the range g < 0.4, w > −0.4 on the way has run away. (The second draft made no such comparison after 60 e-folds and gave a value 0.015 too high; second review.)

| variation | ξ* | T* | ξ = 3.0: w(20), g(20), χ²/data | ξ = 3.2: w(20), g(20), χ²/data | ξ = 3.4: w(20), g(20), χ²/data | ξ = 3.5: w(20), g(20), χ²/data |
|---|---|---|---|---|---|---|
| reference | 3.4836 | 0.31373 | +0.2378(5), 0.0629(12), 9/75 | +0.1524(6), 0.0657(14), 12/75 | +0.0710(7), 0.0678(16), 15/75 | +0.0317(7), 0.0686(17), 18/75 |

20 variations of the fit (T13) give ξ* = 3.483 … 3.486.

The largest changes come from “HS=3.5” (+0.002) and “lmin=14” (+0.002); the statistical and prior errors are of the same size or smaller. This is not the error that is quoted: ξ* = 3.484(10), where 0.010 is a minimum error *set by hand*, because the omitted orders of the flow equations are not varied (except through h). At ξ = 3.4 the trajectory ends on the critical line in all variations. At ξ = 3.5 it runs away, after 140–160 e-folds of length. All of this is a statement about the location of the end point if the line is an Ashkin–Teller line, not a test of that assumption.

## 8. Comparison with published work

**Critical temperatures**, Alet et al. (2006), two-size estimates from strips L ≤ 16, error "of the order ±0.0002":

| ξ | this work | Alet et al. (±0.0002) | difference [1e-4] |
|---|---|---|---|
| 0.2 | 0.6121365(3) | 0.6125 | -3.6 |
| 0.4 | 0.5712500(3) | 0.5710 | +2.5 |
| 0.6 | 0.5360857(4) | 0.5360 | +0.9 |
| 0.8 | 0.50567278(21) | 0.5055 | +1.7 |
| 1.0 | 0.47920869(21) | 0.4795 | -2.9 |
| 1.4 | 0.43562055(29) | 0.4355 | +1.2 |
| 1.8 | 0.4013930(4) | 0.4015 | -1.1 |
| 2.6 | 0.3513925(6) | 0.3515 | -1.1 |

At ξ = 0.2, 0.4, 1.0 the two determinations differ by somewhat more than ±0.0002; our values are parameters of fits to all levels, theirs maxima of the effective central charge without corrections to scaling. At ξ = 0 their table gives T = 0.6635, which is 0.0036 above our extrapolation 0.6599 (Section 7.1), i.e. 18 times ±0.0002; at the KT point the maximum of the effective central charge converges only logarithmically. The direct calculation at ξ = 0 confirms our value and explains the third published one, 0.6566 of Otsuka (Section 7.1). For the end point they give T* = 0.29(2); ours is 0.3137(5).

**arXiv:2401.14830** (Chatelain 2024, corner transfer matrix) uses ξ = e^{μ₁/T}. The table solves ln ξ = μ₁/T_c(ξ) on our line and compares T_c, x_p = 2−y_h and y_t/y_h (AT: (2−4x_p)/(2−x_p)). The chemical potentials are given in the caption of their 13th figure (Fig11.eps in the arXiv source), the results only in figures; they are read from the vector graphics (T_c to ±0.0001). Between our fugacities T_c and x_p are interpolated (cubic splines in √ξ, with T_c(0) of Section 7.1 and x_p = 1/2 at ξ = 0); the first row lies far below our smallest fugacity and only repeats these end values.

| μ₁ | ξ | T_c here | T_c CTMRG (Δμ / Δu) | x_p here | x_p = 2−y_h CTMRG: N,Δμ; P,Δμ; N,Δu; P,Δu | (2−4x_p)/(2−x_p) here | y_t/y_h CTMRG (same order) |
|---|---|---|---|---|---|---|---|
| -10.00 | 2.623e-07 | 0.65990 | 0.7365 / 0.7337 | 0.4998 | 0.689; 0.689; 0.709; 0.707 | 0.001 | 0.094; 0.093; –; – |
| -4.00 | 0.002318 | 0.65930 | 0.7268 / 0.7270 | 0.4769 | 0.756; 0.756; 0.758; 0.757 | 0.061 | 0.035; 0.035; 0.036; 0.034 |
| -2.00 | 0.04573 | 0.64830 | 0.6867 / 0.6867 | 0.4018 | 0.636; 0.636; 0.639; 0.637 | 0.246 | –; –; 0.039; 0.037 |
| -1.00 | 0.1957 | 0.61308 | 0.6299 / 0.6299 | 0.3210 | 0.408; 0.407; 0.408; 0.406 | 0.426 | 0.222; 0.221; 0.053; 0.051 |
| -0.40 | 0.4866 | 0.55538 | 0.5629 / 0.5629 | 0.2625 | 0.296; 0.294; 0.300; 0.296 | 0.547 | 0.360; 0.358; 0.363; 0.359 |
| -0.20 | 0.6822 | 0.52305 | 0.5286 / 0.5286 | 0.2415 | 0.257; 0.255; 0.261; 0.256 | 0.588 | 0.427; 0.424; 0.472; 0.468 |
| 0.00 | 1 | 0.47921 | 0.4830 / 0.4830 | 0.2178 | 0.224; 0.221; 0.230; 0.224 | 0.633 | 0.495; 0.491; 0.516; 0.510 |
| 0.16 | 1.45 | 0.43093 | 0.4338 / 0.4336 | 0.1939 | 0.215; 0.211; 0.220; 0.213 | 0.678 | 0.556; 0.551; 0.564; 0.556 |
| 0.26 | 1.945 | 0.39074 | 0.3928 / 0.3928 | 0.1734 | 0.174; 0.169; 0.179; 0.170 | 0.715 | 0.561; 0.554; 0.658; 0.648 |
| 0.28 | 2.084 | 0.38129 | 0.3833 / 0.3831 | 0.1683 | 0.166; 0.160; 0.172; 0.164 | 0.724 | 0.624; 0.617; 0.629; 0.619 |
| 0.30 | 2.244 | 0.37123 | 0.3731 / 0.3729 | 0.1627 | 0.160; 0.154; 0.168; 0.160 | 0.734 | 0.636; 0.629; 0.652; 0.642 |
| 0.32 | 2.43 | 0.36046 | 0.3622 / 0.3622 | 0.1565 | 0.174; 0.169; 0.181; 0.173 | 0.745 | 0.639; 0.631; 0.653; 0.642 |
| 0.34 | 2.65 | 0.34885 | 0.3507 / 0.3505 | 0.1496 | 0.191; 0.186; 0.195; 0.188 | 0.757 | 0.620; 0.611; 0.614; 0.602 |
| 0.36 | 2.917 | 0.33625 | 0.3379 / 0.3379 | 0.1417 | 0.146; 0.141; 0.151; 0.143 | 0.771 | 0.658; 0.649; 0.686; 0.673 |
| 0.38 | 3.25 | 0.32241 | 0.3236 / 0.3234 | 0.1326 | 0.112; 0.106; 0.119; 0.110 | 0.787 | 0.625; 0.615; 0.630; 0.616 |

![Polarization and thermal exponents along the line, this work and arXiv:2401.14830](fig/literature.png)

Their T_c is higher by 0.001–0.004 for μ₁ ≥ 0 (from 0.0038 at μ₁ = 0 to 0.0012 at μ₁ = 0.38) and by up to 0.08 towards close packing. For μ₁ ≥ 0 their x_p differs from ours by up to 0.045 without a clear trend; their y_t/y_h is always lower than on our line (0.49–0.69 against 0.63–0.79). They plot y_h against y_t/y_h and state that the points "follow the expected trend, even though they are systematically slightly above the curve" of the AT relation. The present fits lie on that curve within the errors of Section 1, so the offset is not a property of the model; presumably it is due to the finite bond dimension or to the offset in T_c. Their end point is μ₁* ≃ 0.36, T* = 0.34(1); ours is T* = 0.3137(5), i.e. μ₁* = T*ln ξ* ≈ 0.39. On our line μ₁ = 0.36 corresponds to ξ ≈ 2.92, so the fugacities 3–3.5 lie beyond the end point of that paper, in its first-order region. The present data do not decide between the two locations by themselves: our value assumes the AT flow (Section 7.2), and at these fugacities the relations (A)–(D) pass with the errors of Section 1, but passing does not show criticality there (Section 6.5).

**Morita et al.** (2023), Monte Carlo and matrix product states with a further interaction v; the present model is v = 0. Their fig. 9 contains one common point, fugacity 0.2: x_col = 0.150(4), x_nem = 0.308(7), x_t = 1.212(7) and 1.252(11) (read from the figure). Here: 0.1250, 0.3196, 1.2786. Our finite-size x_σ at ℓ = 28 is 0.1266 in the diagonal geometry, so part of the difference in x_col is a finite-size effect. Their x_col lies 6 of their errors above 1/8, their two values of x_t lie 9.5 and 2.4 of their errors below ours and 3 errors from each other. They come from data collapses without correction terms (the first with the columnar, the second with the nematic order parameter); we take the differences as corrections to scaling that are not contained in the stated errors. Along v at fixed fugacity they find x_t/4 = x_nem within errors except for v ≥ 0.8. They doubt that strips of accessible width are sufficient; the answer given here is to compute the corrections.

**Papanikolaou, Luijten, Fradkin** (2006): field theory and Monte Carlo for the same type of model, the AT scenario from KT to a tricritical point.

New here: symmetric-sector transfer matrices in two geometries, the use of cylinders with odd circumference and of the partner levels that they contain, the identification and calculation of the corrections (spin-2 descendant of the polarization, marginal operator to fourth order, all cross terms up to γ²g² and γ⁴g, the corresponding terms of x_σ in the twisted sector, spin-4 currents, dimension-6 operators), and a test of all four relations with an error budget at 20 fugacities from 0.001 to 3.5.

## 9. Choices made after seeing results

The analysis was not blind. The complete chronological list, with all errors that were found, is in `history.md`. The decisions that matter most for the results are these:

1. *Range of sizes.* The reference uses ℓ ≥ 16. Until the second draft it was ℓ ≥ 14; the change was made after x_t/4x_p had been seen to drift to 0.984(5) at ξ = 3.5 with ℓ ≥ 14. The cause of that drift was found later: the prior widths of the ℓ^{−n} terms were too narrow near the Potts end. With the present widths ℓ ≥ 14 and ℓ ≥ 16 agree (Section 5.1).
2. *Prior widths.* The length scale l₀ of the ℓ^{−n} terms was tied to b_T after stored predictions for c at L = 24 had failed at ξ = 3.4 and 3.2 (Section 5.5). With the former widths the new data would have moved x_t/4x_p at ξ = 3.4 to 0.990(5).
3. *Computed terms.* Coefficients were calculated in the order in which the fits (χ², failed predictions, outliers, residues that did not agree) showed that they were needed. Nothing was adjusted in a calculated coefficient. Several errors in such calculations were found by internal checks or by disagreement with the data and corrected (`history.md`, items 1, 4, 7, 11, 12, 15, 16, 20, 26, 27, 29; the last three were found in the last hours).
4. *Partner levels.* The spectra with odd N were added after the fourth review (`reviews/review_M2_3b.md`), at 18:57 UTC, because the marginal coupling near the Potts end was not fixed by the existing data. Their form (common deviations in the reference, relations between amplitudes) was fixed before the complete analysis was run, but after a first look at ξ = 3.4–0.02. The first fits with them were bad for x_plaq (χ² 102 for 72 data at ξ = 3.4), which led to the correction of the Ṽ term (Section 4.3).
5. *Definition of level 2.* Which omitted terms are free in the low-parameter fits was changed twice; now it is the first order in every coupling that is not computed.
6. *Two points next to the close-packed end* (ξ = 0.005, 0.001) were added after the previous version had been given to its reviewer (`reviews/review_M3.md`). The first fits there were bad (χ², x_t too low), which led to the two-level analysis of Section 4.3. It replaced the former mixing term at all ξ ≤ 0.1.
7. *Close packing (ξ = 0)* was computed last, because the published values of the KT temperature disagree with each other and with our extrapolation; the first criterion tried disagreed with it, too (`history.md`, item 22).
8. *After the review of version 7* (`reviews/review_M3.md`) the results without the assumption “level and partner have equal dimensions”, unshared injected violations and the ratio of the pair means were added, and the control at ξ = 4.0 was corrected. The reference fits did not change.
9. *The test without a fit* (Section 3), the two-level analysis and the calculation at ξ = 0 were examined by another reviewer after they had been written. The claims made from the test without a fit were reduced, and the check of the two-level analysis without a parameter was added (`history.md`, item 23).
10. *Orders g⁷–g¹⁰ on the KT side* were added as a variation after the rise of χ² at ξ = 0.001 and 0.005 had been examined. The comparison with arXiv:2401.14830, the test with violations of opposite sign in a level and its partner, and several statements were corrected after the review of version 8 (`history.md`, item 24).
11. *Constants of the flow near close packing.* Until version 9 k₅ was treated as unknown (0 ± 3), r₄ was rounded to 8, and r₆ was missing. x_t/4x_p was then 3.0 and 3.4 posterior errors below 1 at ξ = 0.001 and 0.005, and the error budget covered this only through the variation of k₅. A reviewer (`reviews/review_M3c.md`, finding 4) pointed out that the quoted error was the shift by k₅ = +3, which leads away from 1, and that at ξ = 0.005 the shifts towards 1 were smaller than the deviation: the deviation was covered by the error, but not explained. k₅ turned out to be fixed by symmetry, and with the right k₅ and r₄ the deviation was even larger: −2.7(8), −2.3(6) and −0.9(3)·10⁻⁴ at ξ = 0.001, 0.005, 0.02. (These are the numbers of the first test; in the final set-up, Section 5.3, they are −2.6, −2.2 and −0.8·10⁻⁴.) Exact levels of the XXZ chain, where x_t = 4x_p holds, then showed that the theory lacked a term of order g⁶ that acts mainly on x_t. A trial with the dimer data showed that a term r₆g⁶ in du/dt with r₆ between −10 and −30 would remove the deviation. That value was not used. r₆ was then calculated from the exact T T̄ amplitude of the XXZ chain, without dimer data, which gave −17.10; the other constants followed in the same way. So the *search* was triggered by the disagreement with relation (B), but the *values* do not depend on it. At the same time the prior width of the g⁶ amplitude of x_t was increased from 2 to 10. In version 10 this lowered the largest rise of χ² when (A)–(D) are imposed, at ξ = 0.3, from 18 to 9; with the correction of item 12 the width hardly matters (Section 4.5). For ξ ≥ 0.05 the two ratios changed by about 10⁻⁵ or less (`history.md`, item 26).
12. *The second order in g₁₂.* In version 10 the largest remaining disagreements were rises of χ² of 9.2 and 9.5 at ξ = 0.2 and 0.3 when (A)–(D) are imposed (26 and 30 with the narrowest priors) and a deviation of 4x_p·x_plaq by 3.0 posterior errors at ξ = 0.2. Two reviewers asked for a clearer account of them (`reviews/review_M3e.md`, `reviews/review_M3f.md`). In the last hours of the work a term of x_t with a free exponent was added to the fits; it removed the misfit and had the properties of the g₁₂² term. The program then turned out to use that term with the wrong treatment of its poles (Section 4.3). The correction follows from coefficients that had been calculated long before, and it has no parameter. It was introduced because of a disagreement with the expected result, as most changes were, but at ξ = 0.2–0.4 the improvement is much larger than what the relations need: χ² with free deviations falls from 22, 30, 29 to 2, 6, 5 at ξ = 0.2, 0.3, 0.4. At ξ = 0.6, where the calculated coefficient had been left out and only the part returned by the flow was present, it falls from 14 to 6. A reviewer confirmed the correction and improved its form (`reviews/review_M3g.md`). Not everything improved; Section 1 lists what did not. The fits at ξ ≤ 0.6 were all repeated; nothing else was changed (`history.md`, item 29).

Most changes were triggered by fits that disagreed with the expected result, and none by fits that agreed. This is a bias that the reader should keep in mind; the level-1 fits and the raw data do not depend on it.

## 10. Status of the statements

- **[P]** the transfer matrices, their symmetries, the symmetry sector of each operator, the sign change of the order parameter for odd N, the algebra of O, the eigenvalues and contact terms of the spin-4 currents, given the CFT.
- **[N]** the assignment of levels to operators inside a sector, for ξ ≤ 0.1 with the two-level model of Section 4.3; the coefficients of Sections 4.2–4.3, including the constants k₅, k₆, k₇, r₄, r₆, r₈, which use Lukyanov's amplitudes of the XXZ chain as a quoted result and an analyticity argument (Section 4.2), and which are tested on exact levels of that chain (Section 4.6); compatibility with (A)–(D) at 19 fugacities of the line, 0.001 ≤ ξ ≤ 3.4, and at ξ = 3.5 (slightly beyond the end point if AT holds), within the errors of Section 1, which depend on the level of input and on the assumption about the partner levels; that the points ξ ≥ 3.0 and ξ ≤ 0.02, which are close to the separatrix, are critical rests on the AT description, for ξ ≤ 0.02 supported by the KT temperature found at ξ = 0 (Section 6.5); the end point ξ* = 3.484(10) conditional on AT.
- **[C]** that the AT orbifold with the listed operators describes the corrections, and that the levels with odd N are the Z₂-odd partners with equal dimensions (both tested, not proved; Sections 5 and 6, 5.7); that nothing new happens for ℓ > 31 or between the 20 points; everything at the end point itself and beyond it (ξ = 3.5 lies slightly beyond ξ*, the statement there is about ℓ ≤ 31 only).

**Obstruction to a complete answer.** A complete answer needs the identification along the whole segment. Three steps are missing; the first two cannot be closed with larger sizes that are within reach of exact diagonalization. (N = 22 needs 31 GB. Each step N → N+2 multiplies the dimension by ((3+√5)/2)² = 6.9 and lengthens the range of ln ℓ by less than 0.1: N = 24 would need about 210 GB, N = 26 about 1.5 TB.)

1. *Potts end, ξ ≥ 3: that the points are critical at all.* (A)–(D) test constant deviations at 16 ≤ ℓ ≤ 31. In the AT description the same operators and couplings govern these sizes on both sides of the end point, and no constant deviation arises when the marginal coupling runs away; at ξ = 4.0 the relations pass (Section 6.5). What separates a critical point from a weakly first-order one is the sign of the distance of (w, g) from the separatrix, 0.1975(11), 0.1126(12), 0.0323(14), −0.0063(15) at ξ = 3, 3.2, 3.4, 3.5. The sizes cover ln(31/16) = 0.7 e-folds of length, the runaway takes about 145 e-folds at ξ = 3.5 and 15 at ξ = 4.0 (15 e-folds beyond ℓ = 20 are ℓ ≈ 7·10⁷). So the sign cannot be read off the size dependence; it follows from the fitted couplings together with the AT flow, i.e. with the assumption that is to be tested. Without a fit it is only known that ξ = 4.0 does not lie on the AT line, because x_p = 0.116 < 1/8 there. What would be needed is an exact statement about the lattice model at ξ > 0 that fixes the end point; we do not know of one.
2. *A precise test that does not assume the AT form of the corrections.* Level 1 has errors of 0.08–1.3 % for 0.1 ≤ ξ ≤ 1.8, 7 % at ξ = 3 and 1.4–26 % for ξ ≤ 0.05. The leading exponents, 1/x_p − 2 on the close-packed side and 16x_p − 2 on the Potts side, go to zero at the two ends. Over 0.7 e-folds such a correction cannot be separated from a constant, unless its amplitudes in different levels are related by theory, which is what levels 2 and 3 use.
3. *Partner of x_t for ξ ≤ 0.1.* It is mixed with other levels of its sector (Section 4.3) and is not used, so that x̃_t = 4x_p is not tested there.

## 11. Reproduction

`code/README_code.md` lists every program. In short, from `solution/code/`:

```
./build.sh                         # compiles tm.c, tmd.c, hpt/*.c  (cc or: pip install ziglang)
python3 at7.py 1.0                 # reference fit at one fugacity, seconds
./run_analysis.sh 16               # all fits, checks and tables from the stored spectra, about 15 CPU hours
python3 build_solution.py          # solution.md, tables.md from data/record7
python3 figures.py                 # fig/*.png (needs matplotlib)
./run_spectra.sh small|large       # recomputes the spectra (large: N=22, 31 GB, 16 min per point with 13 threads)
```

Python 3 with numpy, scipy, mpmath. Spectra: `data/tc`, `data/prod`, `data/row`, `data/tc_lev`, `data/odd`, `data/odd_tx`; perturbative coefficients: `data/cpt_table.json`, `data/cptv_*.json`, `data/hpt`; fits: `data/record7`.

## Sources (all opened)

- F. Alet, Y. Ikhlef, J. L. Jacobsen, G. Misguich, V. Pasquier, *Classical dimers with aligning interactions on the square lattice*, Phys. Rev. E 74, 041124 (2006), <https://doi.org/10.1103/physreve.74.041124>, arXiv:cond-mat/0607747. (arXiv source read)
- S. Papanikolaou, E. Luijten, E. Fradkin (2006), arXiv:cond-mat/0607316. (arXiv source read)
- S. Morita, H.-Y. Lee, K. Damle, N. Kawashima, *Ashkin-Teller phase transition and multicritical behavior in a classical monomer-dimer model*, Phys. Rev. Research 5, 043061 (2023), arXiv:2306.02578. (arXiv source read)
- C. Chatelain, *CTMRG study of the critical behavior of an interacting-dimer model*, J. Stat. Mech. (2024) 083201, arXiv:2401.14830. (arXiv source read)
- H. Otsuka, *Classical dimer model with anisotropic interactions on the square lattice*, Phys. Rev. E 80, 011140 (2009), <https://doi.org/10.1103/PhysRevE.80.011140>, arXiv:0908.0120. (arXiv source read; only used for the close-packed point, Section 7.1)
- S. Lukyanov, *Low energy effective Hamiltonian for the XXZ spin chain*, arXiv:cond-mat/9712314. (arXiv source read; his amplitudes λ, λ₊, λ₋ and flow equations are used in Sections 4.2 and 4.6)

Standard facts used without a source that was opened: the operator content of the S¹/Z₂ orbifold, the finite-size formulas of conformal field theory, the Burgers equation for the T T̄ deformation, the KLT factorisation. They are textbook results and enter as **[C]** or are tested numerically above.
