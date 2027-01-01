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
at T_c(ξ) for {{NXI}} fugacities {{XMIN}} ≤ ξ ≤ 3.5, conformal finite-size scaling, extrapolation ℓ → ∞. The diagonal cylinders are used with even N and with odd N ≤ {{NODD}}. For odd N the columnar order changes sign around the cylinder, and the spectrum contains a *partner* of each of the levels x_p, x_t, x_plaq:
same dimension on the AT line, but opposite sign of the most important corrections to scaling (Section 2.2). No Monte Carlo and no corner transfer matrix are used. T_c is a parameter of the fits.

**Result [N].** At the {{NLINE}} fugacities {{XMIN}} ≤ ξ ≤ 3.4 and at ξ = 3.5, which lies slightly beyond the end point if the AT description holds, the data are compatible with (A)–(D). How precisely the relations are tested depends on how much is assumed about the corrections to scaling, so three levels of input are given:

1. *exponents only*: a free amplitude for every correction exponent, level and geometry (odd N counts as a third geometry); the exponents are those of the AT line, their amplitudes are unknown. In addition the two irrelevant operators that exist in every conformal field theory on a square lattice, T T̄ and T²+T̄², with one free coupling each (Section 3);
2. *low-parameter fits*: corrections computed from conformal perturbation theory around the AT line; true least squares, no priors, {{NLMIN}}–{{NLMAX}} parameters (couplings, T_c, x_p, four free deviations from (A)–(D), and the lowest-order amplitudes that are not computed); error from the scatter of the residuals and from the spread between the versions of the fit (Section 5.2);
3. *reference fits*: as 2, plus every omitted higher-order term with a free amplitude of natural size (Section 5.1).

**What is measured.** At level 1 x_p and x_t are extrapolated to ℓ → ∞ separately, with powers of ℓ. At levels 2 and 3 they are not: x_t(ℓ) is described by 4x_p(ℓ) of the AT flow, the computed corrections and a constant offset δ_t, and x_t/4x_p stands for 1 + δ_t/4x_p(∞), where x_p(∞) is the end of the AT flow. (A), (C) and (D) are tested in the same way with constants δ_σ, δ_plaq, δ_c (Section 5). These levels therefore test whether there is an offset that does not depend on the size for 16 ≤ ℓ ≤ 31, if x_p(ℓ) follows the AT flow. They do not test this flow beyond ℓ = 31. {{FLOWTEXT}}; this part is taken from the theory.

**A further assumption enters all three levels: a level and its partner have the same dimension** (level 1), or the same deviation from the AT value (levels 2 and 3: x_t and its partner share δ_t, x_plaq and its partner share δ_plaq, and the partner of x_p has dimension x_p). This is a property of the AT line, not an independent fact. The results are therefore also given without it, i.e. with a dimension or deviation of its own for every partner level. Error of x_t/4x_p:

| input | equal dimensions of level and partner: 0.1 ≤ ξ ≤ 1.8 | 3.0 ≤ ξ ≤ 3.4 | not assumed: 0.1 ≤ ξ ≤ 1.8 | 3.0 ≤ ξ ≤ 3.4 | ratio of pair means: 0.15 ≤ ξ ≤ 1.8 | 3.0 ≤ ξ ≤ 3.4 |
|---|---|---|---|---|---|---|
| 1: exponents only | {{RNG1}} | {{RNP1}} | {{RNG4}} | {{RNP4}} | {{RNG10}} | {{RNP10}} |
| 2: computed corrections, no priors | {{RNG2}} | {{RNP2}} | {{RNG5}} | {{RNP5}} | {{RNG9}} | {{RNP9}} |
| 3: with omitted terms of natural size | {{RNG3}} | {{RNP3}} | {{RNG7}} | {{RNP7}} | {{RNG8}} | {{RNP8}} |

The last two columns are the errors of (x_t+x̃_t)/4(x_p+x̃_p), x̃ = partner level. This ratio is 1 on the AT line. It does not need equal dimensions of level and partner; levels 2 and 3 still use the AT form of the splitting between the two, which matters for ξ ≥ 3 (Section 5.6). For 0.1 ≤ ξ ≤ 1.8 the largest deviations of x_t/4x_p from 1 are {{DEV1}} errors at level 1 (ξ = {{DEVX1}}, on the side where powers alone are a poor description of the corrections), {{DEV2}} at level 2 (ξ = {{DEVX2}}) and {{DEV3}} at level 3 (ξ = {{DEVX3}}). Near the Potts end the statement is weaker for a second reason: the relations pass, with one prior widened, also at ξ = 4.0, beyond the end point, so that agreement there does not show that the points are critical (“Potts end” and “Beyond the end point” below).

All results with the assumption:

{{TIERS}}

The same quantity without the assumption, and the ratio of the pair means (–: x̃_t is not used for ξ ≤ .1, or the central fit of level 2 did not converge):

{{TIERS7}}

(x_σ′ is the second level with the momentum of the order parameter; AT value 9/8. Error of level 1: posterior and spread over prior scales and exponents. Error of level 2: scatter and largest difference to the other versions of the fit, in quadrature, see 5.2; – = the central version (“+”, ℓ ≥ 16) did not converge. x_p and x_t at level 1: T2.)
(† the flow of this fit runs away, there is no asymptotic x_p, and the ratios are formed with the running x_p(20). ‡ no useful result at this level: the fit returns x_p < 1/8, outside the AT line, see Section 3.) {{LIGHTLOW}}

![Extrapolated x_σ and x_t/4x_p at {{NXI}} fugacities for the three levels of input](fig/test.png)

(Open symbols: values marked † in the first table. Values marked ‡ are not shown. All three levels: common dimension or deviation of a level and its partner.)

**Without any fit.** {{NOFITSHORT}} (Section 3, T24).

Deviations from (A)–(D) in units of the quoted error:

{{MAXDEV}}

(The errors of levels 1 and 3 are mainly allowances for unknown terms in the size dependence, not standard deviations of random errors; that is why the deviations are mostly well below one error.)

Values from the reference fits (error = posterior width ⊕ largest shift among the variations of Section 5.3):

{{MAIN}}

(ξ = 3.5: the flow runs away at a very large length, see “Potts end” below, so there is no asymptotic x_p or x_t. The running x_p at ℓ = 20 is in T5; x_t/4x_p stands for 1 + δ_t/4x_p(20) with the constant deviation δ_t of Section 5.)

{{CHIAT}}

**What this does and does not settle.**

- {{PARTNERSHORT}}
- **Blind spots.** The data would not reveal certain small violations that decay slowly with the size; see the table below the list.
- The precision of levels 2 and 3 is conditional: it holds if the corrections to scaling are those of the AT line. It is not independent of the hypothesis; what is tested is whether one set of couplings describes all levels in both geometries and in both sectors (even and odd N).
- **Close-packed end.** {{KTEND}}
- **Potts end.** {{POTTSEND}}
- A finite-size study with ℓ ≤ 31 cannot exclude a crossover at a much larger length, e.g. a weakly first-order transition.

**Blind spots.** {{BLIND}}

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
the curvature in T comes from temperature scans of the same size (N, L ≤ 18, some with 20); for larger sizes curvature and higher derivatives are extrapolated in the size from the two largest scans. This matters for the slopes of Section 6.4 and, at ξ = .02 where |T₁−T_c| is largest, for x_t (6·10⁻⁶ at N = 20); elsewhere its effect on the levels is ≤ 2·10⁻⁸. For odd N only the value and the first derivative are used; the distance from T_c is ≤ 1.2·10⁻⁵, the error ≤ 10⁻⁸.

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

Without any extrapolation the largest sizes give {{RAWRANGE}} over the {{NXI}} fugacities (T1; for ξ ≤ .1 x_t contains the shift S of Section 4.3). The deviations have a pattern: for ξ ≥ 0.6 the diagonal geometry has x_σ < 1/8, c < 1 and the row geometry x_σ > 1/8, c > 1, growing with ξ. This is the sign of the second-order γ² terms of Section 4. For ξ ≤ 0.4 x_σ > 1/8 in both geometries, because the marginal operator of the KT point adds +√2·4^{−1/x_p}g > 0.

![Transfer-matrix levels at T_c for three fugacities and the computed corrections](fig/finite_size.png)

(Lines: computed corrections of Section 4 with (A)–(D) imposed, {{NCMIN}}–{{NCMAX}} parameters fitted to all levels for ℓ ≥ 14; Section 5.2, first column. The lines are drawn up to ℓ = 10⁵; at ξ = 2.2 the limits are not reached there, because the slowest correction decays only as ℓ^{−2x_p} = ℓ^{−.33}.)

**A level against its partner.** The difference of the energies x − c/12 of a level (even N, interpolated to odd N) and its partner contains neither x, if the two dimensions are equal, nor c, but only the corrections that change sign. No fit is needed (`checks7.py pairs`; f∞ from six sizes; all values in T19):

{{PAIRS}}

{{PAIRTEXT}}

![Difference of a level and its partner level](fig/pairs.png)

**A test without a fit** (`crossing7.py`). When T changes, x_p (even N) and x̃_p (odd N) move in opposite directions. Let T_×(N) be the temperature where they are equal (even-N levels interpolated in 1/N² to odd N; odd-N levels interpolated between two temperatures with values and derivatives, for N = 21 continued from one temperature with the curvature extrapolated from N = 17 and 19). At T_× we form the ratio of the pair means R = (x_t + x̃_t)/4(x_p + x̃_p), from which the first-order shift ±g/√2 by the marginal coupling cancels. On the AT line R → 1:

{{NOFIT}}

{{NOFITTEXT}}

![Ratio of the pair means at the temperature where x_p equals its partner level](fig/nofit.png)

(Left: points from the transfer matrix at T_×; lines: calculated corrections of Section 4 at T_c with (A)–(D) imposed, no free amplitude; their limit for 1/N² → 0 is 1. At the smallest N terms ℓ⁻⁴ and higher, which are not calculated, are visible. Right: limits obtained from the points alone; markers shifted by ∓.055 in ξ; grey bars: range of the limits with the additional term N^(−2x_p).)

**Level 1 fits** (`checks7.py light`). Each quantity in each geometry is x + Σ_w A_w ℓ^{−w} with independent amplitudes A_w; x is common to the geometries and to a level and its partner, T_c is common to all. The partner levels (odd N) are treated as a third geometry with amplitudes of their own; they enter as x − c/12, and the amplitudes of c are those of the diagonal geometry. The exponents are 2x_p, 4x_p, 6x_p, n(16x_p−2) and n(1/x_p−2) for n = 1…4, 2x_p+1/x_p−2, 2, 2+2x_p, 4, 6 (those between .05 and 5.5; exponents closer than .02 are represented by one), with the x_p that the fit itself returns (iterated). {{LIGHTITER}}
Two corrections that every conformal theory has are added with one free coupling each: T T̄, which shifts a level by U(x−c/12)²/(4ℓ²) (exactly, with the measured x, and with ℓ replaced by the effective length ℓ_e), and T²+T̄², which shifts it by ±2B(h²−h/4)/ℓ², h = x/2, with opposite sign in the two geometries.
No other relation between levels, geometries or amplitudes is used; the AT input is the list of exponents and the equal dimensions of a level and its partner. In a second version of the fit every partner level has a dimension of its own (second table of Section 1). (A relation between the amplitudes of a level and its partner, from charge conservation, was tried and dropped: `history.md`, item 16.) There are more amplitudes than data, so the result depends on the prior size of the amplitudes: their scale, and the ratio of the scale for x_t, x_plaq, x_σ′ to that for x_p, are chosen by the evidence, and the error includes the spread over all choices whose log-evidence is within 10 of the best, for ℓ ≥ 11 and ℓ ≥ 14, and shifts of x_p in the exponents. Full results: T2.
{{LEVEL1TEXT}}

The level x_σ′ = 9/8, independent of ξ, is a further prediction of the AT line. {{S2TEXT}}

## 4. Finite-size theory of the AT line

### 4.1 Operators [P, given the orbifold description, which is C]

The AT line is the S¹/Z₂ orbifold of a free boson. Vertex operators (n,m) have chiral momenta k_{L,R} = n√x_p ± m/(2√x_p), weights k²/2, i.e. dimension n²x_p + m²/(4x_p) and spin nm; the twist fields have dimensions 1/8 and 9/8. In the Ising language D_x ∝ s₁+s₂, D_y ∝ s₁−s₂, so polarization = s₁s₂ = (1,0), energy ε₁+ε₂ = (2,0), D_xD_y = ε₁−ε₂ = (0,1).
x_p = 1/2 at the KT point, 1/4 for two decoupled Ising models, 1/8 at the four-state Potts point.

Translations and rotations of the lattice allow the following terms in the action at T_c (a rotation by 90° changes the sign of (n,m) with n odd and multiplies spin s by i^s):

| operator | dimension | coupling | role |
|---|---|---|---|
| V = (4,0) for ξ ≥ 0.8 (x_p < 1/4), V = (0,2) for ξ ≤ 0.6 (x_p ≥ .249) | 2+w, w = 16x_p−2 or 1/x_p−2 | g | marginal at the Potts / KT point |
| the other of the two, Ṽ | D̃ = 16x_p or 1/x_p | g̃₀ | first order; splits x_plaq (Potts side) or x_t (KT side) from its partner |
| O: spin-2 quasi-primary descendant of the polarization | 2+x_p | γ | correction ℓ^{−x_p} (σ, row geometry), ℓ^{−2x_p} (all levels) |
| (1,2), spin 2 | x_p+1/x_p | g₁₂ | as O; important for ξ ≤ 1 |
| T T̄ | 4 | u | |
| T²+T̄² and the second spin-4 current W₄+W̄₄ | 4 | b_T, b_W | opposite sign in the two geometries |
| J³J̄³ of weight (3,3); two fields (5,1)+(1,5) of spin 4 | 6 | w₃₃; w₅₁, w₅₁′ | first order; the leading ℓ⁻⁴ terms |
| (3,0) descendant, (2,2), descendants of ε and V | 2+9x_p, 4x_p+1/x_p, 4+4x_p, 6+w | c₃, … | small, first order |

The rule is: n, m, spin s with m even (translations) and (−1)ⁿ i^s = 1 (rotation), only quasi-primary fields, only fields that are even under the Z₂ of the orbifold (products of two odd chiral fields are even: J J̄, J³J̄³, …). Up to dimension 6 the list is complete except for (3,2), the spin-2 descendant of (5,0) and, for ξ ≥ 2.2, (6,0) (dimensions 9x_p+1/x_p ≥ 6, 2+25x_p, 36x_p = 5.9–4.6); their effect is small ((6,0) with natural size: ≤ 3·10⁻⁵ in x_t/4x_p, second reviewer) and similar in shape to the free amplitudes of Section 4.5.

O is allowed although its spin is 2: the rotation by 90° changes the sign of the polarization and of e^{2iθ}. It is present with a coefficient of order one, and ℓ^{−2x_p} is the slowest correction for most of the line (ℓ^{−w} is slower near the ends: w = 16x_p−2 < 2x_p for x_p < 1/7, w = 1/x_p−2 < 2x_p for x_p > .366).
O = [c₁₁∂J + c₂J² − b/12]e^{iqφ} on the cylinder, q² = x_p, a = 3/(2(x_p+1)), c₁₁ = q(1−a), c₂ = ½−ax_p, b = 2x_p+½−3ax_p (from L₁O = 0; `check_algebra.py`). γ is the coupling of this un-normalised O, whose norm is N(x_p) = (1−2x_p)²/(2(1+x_p)).

### 4.2 Running couplings [N, given the CFT]

Normalisation ⟨VV⟩ = 1; the variable y = x_p on the Potts side (V = (4,0)) and y = 1/(16x_p) on the KT side (V = (0,2)) gives the same equations for y and g on both sides, w = 16y−2. With t = ln ℓ:

  dy/dt = −g²/8 + g⁴/8 + k₆g⁶, dg/dt = −wg − (3/2)g³ + k₅g⁵ + k₇g⁷, du/dt = −2u − (9/2)g² + r₄g⁴ + r₆g⁶ + r₈g⁸,
  db_T/dt = −2b_T − (5/4)g₁₂², db_W/dt = −(2+(3/2)g²)b_W − (5/24)g₁₂²,
  dγ/dt = −(x_p + d g²)γ − ½(ln N)′(dx_p/dt)γ, dg₁₂/dt = −(x_p+1/x_p−2)g₁₂,

with k₅ = 3/8, k₆ = −3ζ(3)/32 − 33/512 = −.17715, k₇ = 3/16 + 4k₆ = −.52108, r₄ = 8.00998, r₆ = −17.1002, r₈ = 37.804 (derivation below), and with the following additions. (The next order, k₈g⁸ in dy/dt, k₉g⁹ in dg/dt and r₁₀g¹⁰ in du/dt with k₈ = .36893, k₉ = .82280, r₁₀ = −85.27, is a variation in Section 5.3.)

*Potts side* (d = −.66634). O² renormalises V: with the coupling g̃ = g·e^{hγ²}, h = 2.540, the flow of x_p has no term of order γ²g², so g is replaced by g̃ (and is called g in all tables); dg̃/dt contains 2hγ(dγ/dt)g̃ and −3.57·10⁻⁴γ⁴ (h, r_u, r_T, r_W were determined from the untwisted levels; the γ²g² coefficient of σ, computed later, has the same residues, Section 4.4). Further additions of order γ²g²: (r_u+9h)γ²g² in du/dt, r_Tγ²g² in db_T/dt, r_Wγ²g² in db_W/dt, with r_u = −24.04, r_T = −.816, r_W = .287.

*KT side* (d = 13/24). V couples O and the (1,2) operator, which become degenerate at the KT point: −Mgg₁₂/√N in dγ/dt, −M√N gγ − (15/8)g²g₁₂ in dg₁₂/dt, M = √(1+x_p)/(2x_p).

Origin of the coefficients: −1/8 and −9/2 are residues of the second-order energies at w = 0 and w = 1; −3/2 follows from the third order (numerically −1.500003), +1/8 from the fourth order of four levels; r₄ from the poles of the fourth order at w = 1/2 ({{R4TABLE}}; exact value below). −5/4 and −5/24 are the residues of the (1,2) second-order sums at x_p+1/x_p = 3, and −3.57·10⁻⁴ is the residue of the fourth-order γ⁴ term at x_p = 1/6. h, r_u, r_T, r_W are the residues of the γ²g² coefficients at 2w+2x_p = 0 and 2 (Section 4.4); d and 15/8 are second-order energies of the states O and (1,2) at w = 0 (`hpt/dO.py`).

*Constants of the flow of V.* The scheme is fixed by three conditions: the first-order shift of the resonant level is g/√2 at every w, the coefficients of the flow do not depend on w, and the coefficients of the levels are regular at w = 0 and w = 1/n. The orders of g beyond those of the perturbative calculation are fixed by exact results for a lattice model on the same critical line, the XXZ chain H = Σ S^xS^x + S^yS^y + cos(πs)S^zS^z with s = w/(2+w). Its leading irrelevant operator is V with the same dimension 2+w. Lukyanov (cond-mat/9712314) gives the exact amplitudes of V and of T T̄ in its low-energy Hamiltonian (his λ and λ₊, β² = 1−s). In the normalisation used here they are, for N sites,

  g → g_a = (|λ|/√2)(2π/N)^w, λ = 4Γ(1+w/2)/Γ(−w/2) · [Γ(½+1/(2s)) / (2√π Γ(1+1/(2s)))]^w, and u_a = 2π cot(π/w)/N².

(1) *T T̄ coupling.* The solution of the third equation is u_a plus the particular solution Σ_n S_n g_a^{2n}/(2−2nw), where S_n is the coefficient of g_a^{2n} in r₂g² + r₄g⁴ + … . It is finite at w = 1/n only if S_n g_a^{2n} = −4/n there. For n = 1, g_a² = 8/9 and r₂ = −9/2, the value found before by perturbation theory. For n = 2, r₄ = 63/2 − 2/g_a⁴ = 8.00998, in agreement with the poles of the calculated fourth order. For n = 3 and 4 the same condition gives r₆ and r₈.
(2) *k₅ and k₇.* At imaginary coupling (g² < 0) the flow connects a fixed point w_UV < 0 with one at w_IR > 0. In the all-order flow quoted by Lukyanov (couplings g_∥, g_⊥) g_∥² − g_⊥² is constant and w = 2g_∥/(2−g_∥) at the fixed points, so 1/|w_UV| = 1/w_IR + 1. The flow written above satisfies this at relative order w² only for k₅ = 3/8, and at order w⁴ only for k₇ = 3/16 + 4k₆. The SU(2) symmetry of the KT point gives {{K5SYM}}, in agreement with 3/8; the corresponding test with S₄ at the Potts point is not precise enough to decide (.39–.68, depending on the interpolation; Section 4.4).
(3) *k₆.* The levels of a finite chain are analytic in cos(πs), so the couplings at fixed N are even functions of s. Put t = 0 at g² = G₀ on the trajectory that ends at w, and let D(s) be the difference between ln g_a of Lukyanov and ln g_a obtained by following the flow from there. D must be w times a shift of t that is even in s, i.e. D/(s(1+s)) must be even. Its coefficient of s vanishes (to {{K4NUM}}) with the 1/8 in dy/dt; its coefficient of s³ is −(4/3)ζ(3) − 11/12 − (128/9)k₆ and does not depend on G₀.

The same three steps one order higher give k₈ = (11 + 88ζ(3) + 24ζ(5))/384, k₉ = (7 + 128ζ(3) + 48ζ(5))/256 and r₁₀ = −85.268. All this is computed in `ttbar7.py` (`data/record7/ttbar.txt`).

*Status.* The amplitudes and the all-order flow are Lukyanov's results, not rederived here. That the couplings are even in s is an argument (the chain is analytic in cos(πs)), not a proof. It is supported by the vanishing of the first coefficient in (3), which tests the order s only, and by three further results: a reviewer derived all constants in a different way, by a regular change of variables that maps Lukyanov's flow onto the flow above, to 50 digits, with the same assumption (`reviews/review_M3d.md`); the same reviewer found that the conditions on S_n at n = 9–24, which are not used here, are satisfied better and better when the flow is extended to higher orders (deviation 5·10⁻⁹ with the constants up to k₁₃) and are not if an odd term is added; and the levels of the chain give k₅ and k₆ directly, but only to about .05 (Section 4.6). The closed forms were identified from the digits. No dimer data enter. The constants matter only for ξ ≤ .05 (Section 5.3).

The asymptotic x_p is the value of the flow after 80 e-folds of length. If the flow has then left the range of validity (x_p outside .1–.55) or lies beyond the separatrix w = √2g − g²/2 of the Potts side, an asymptotic x_p does not exist (“runaway”), and ratios such as x_t/4x_p are formed with the running x_p(ℓ = 20).

### 4.3 Levels

Let e_j = x_j − c/12 in units 2π/ℓ (j = 0 ground state). Put s = +1 (row), −1 (diagonal), x_p(ℓ), g, γ,… at length ℓ. Without T T̄

  E_j = E₀ + X_j + C_jg + D_jg² + F_jg³ + H_jg⁴ − γ²(S_j−S₀) + E3_jγ²g + E4_jγ⁴ + R_jγ²g²
    + s[b_T(T_j + g²Q^T_j + γ²Q^{OT}_j + c_jg K_T) + b_W(W_j + g²Q^W_j + γ²Q^{OW}_j + c_jg K_W)] + ½(b_T²TT_j + 2b_Tb_W TW_j + b_W²WW_j)
    − g₁₂²S¹²_j − γg₁₂X¹²_j + first-order terms of g̃₀, c₃ and the descendants,

X_j = 1/8, x_p, 4x_p, 1/(4x_p) (the partner levels are treated below). First order: C = 1/√2 for the *resonant* level (x_t on the Potts side, x_plaq on the KT side), C_σ = √2·4^{−(2+w)}, zero otherwise. (Sign convention: g is defined by x_res = X + g/√2.) On the Potts side the term linear in g of x_t is used in the form (g̃/√2)·exp[(√2E3−h)γ² + (√2E5−E3²)γ⁴], which contains the computed orders γ²g and γ⁴g exactly; the linear form is one of the variations of Section 5.3. The γ⁴g coefficient E5 is known at x_p = .14 only (2.189 diagonal, −.008 row; exponentiation of the γ²g term alone, E3²/√2, would give 1.756 and .370). For ξ ≥ 2.2 the difference E5 − E3²/√2 is taken as independent of x_p, with a free amplitude of width .25 for the error; for ξ ≤ 1.8 (x_p > .17, and a pole of E5 at x_p = 1/5) E5 = E3²/√2 is used with a free amplitude of width 1. R_j is what remains of the γ²g² coefficient after everything that the running couplings, x_p(ℓ) and the T T̄ dressing already contain has been removed; it is computed for the ground state and all levels on the Potts side. For σ on the Potts side the term linear in g is used as C_σg̃·exp[(E3_σ/C_σ−h)γ²], as for x_t. The spin-4 currents have the exact eigenvalues, with h the chiral weight of the level,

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

*Dual operator.* To first order Ṽ shifts x_plaq and its partner on the Potts side (x_t and its partner on the KT side) by ±g̃₀/√2 times a function that would be ℓ^{−(D̃−2)} at constant x_p. D̃ = 1/x_p (16x_p) follows the running x_p, including the shift cγ² = (hx_p/8)γ² of x_p by the second order of O, so the function used is exp(−∫(D̃−2)dln ℓ). Its further dressing is not computed: it is multiplied by 1 + Σ_k a_k(γ²−γ²(20))^k, k ≤ 3 (KT side: (g²−g²(20))^k, k ≤ 2), plus a relative ℓ⁻² term, with free a_k. {{DUALTEXT}} For σ the pure power is used.

*Terms g² at ξ = .6.* There w = 2.01, and D_jg² has a pole at w = 2, where g² feeds J³J̄³. It is replaced by the finite combination [D_j(w)g² − R_jg²(20)(ℓ/20)⁻⁴]/(w−2) with the known residue R_j; the subtracted power belongs to the free coupling w₃₃.

*Dimension 6.* With the chiral momenta k_L, k_R of a level (h = k²/2) and Z₃(k) = k³ − k/4, Z₅(k) = k⁵ − (5/6)k³,

  E_j ∋ ℓ⁻⁴ { w₃₃ Z₃(k_L)Z₃(k_R) + s [w₅₁(Z₅(k_L)k_R + k_LZ₅(k_R)) + 2w₅₁′k_Lk_R] }, and zero for σ and the ground state.

These are the exact zero modes (J³ is quasi-primary; on the cylinder J³ → k³ + 3(−1/12)k). There are three couplings for all levels and both geometries.

*Pole of Q^T, Q^W at w = 1.* There g²b_T and g²b_W feed the two spin-4 operators of dimension 6. The tables of Q^T_j and Q^W_j used in the reference fits do not contain this pole, r₁/(w−1) with r₁ proportional to the zero modes above ((r₁^T, r₁^W) = (.055, −2.73) for x_t on the KT side): the term is left to the free amplitudes w₅₁, w₅₁′. That is right near w = 1 only; elsewhere the term varies as g²b and not as ℓ⁻⁴, which an earlier version of this text did not say. It was pointed out in `reviews/review_M3d.md`. The complete term is

  r₁ [g²b − (g²b)(20)·(ℓ/20)⁻⁴]/(w−1) = −2r₁ ∫₂₀^ℓ (ℓ′/ℓ)⁴ g²b d ln ℓ′,

finite at w = 1; the subtracted power belongs to w₅₁, w₅₁′. It is one of the variations of Section 5.3. {{R1TEXT}}

*Poles of S¹²_j* (corrected in version 11). The second-order coefficient of the (1,2) operator has three poles in the range used: at x_p+1/x_p = 3, where g₁₂² feeds the two spin-4 operators of dimension 4 (couplings b_T, b_W); at x_p+1/x_p = 4, where it feeds the two spin-4 operators of dimension 6 (w₅₁, w₅₁′); and at 2/x_p−2x_p = 6, where it feeds a scalar descendant of the energy operator (only x_p, x̃_p and σ). The flow of Section 4.2 contains the first one and returns +s·g₁₂²ρ_j(x_p)/(x_p+1/x_p−3) with ρ_j = (5/8)T_j+(5/48)W_j taken at the actual x_p. So what has to be added to it is

  −s·g₁₂² [S¹²_j + ρ_j(x_p)/(x_p+1/x_p−3)],

which is finite at the pole (S¹²_j: complete spin-4 coefficient). The couplings of the operators at the other two poles are free amplitudes of ℓ⁻⁴ and ℓ^{−2−4x_p} in the fits, but g₁₂² is a source of them as well. So the pole terms r₄g₁₂²/(x_p+1/x_p−4) and r₅g₁₂²/(2/x_p−2x_p−6) of the coefficient are replaced by

  −2r₄ ∫₂₀^ℓ (ℓ′/ℓ)⁴ g₁₂(ℓ′)² d ln ℓ′, −r₅ ∫₂₀^ℓ (ℓ′/ℓ)^{2+4x_p} g₁₂(ℓ′)² d ln ℓ′

along the calculated flow; the homogeneous solutions belong to the free amplitudes. (If g₁₂² were exactly proportional to ℓ^{−2(x_p+1/x_p−2)}, the first expression would be r₄[g₁₂² − g₁₂(20)²(ℓ/20)⁻⁴]/(x_p+1/x_p−4).) r₄ is proportional to the zero modes above. {{P12RES}} There is no free parameter in this term. Up to version 10 S¹²_j was used with constant residues subtracted at all three poles: then ρ_j(x_p) of the flow does not cancel the constant ρ_j at the pole, and the other two pole terms are missing where g₁₂² does not decay like the free amplitudes. {{P12MISS}} At ξ = .6 (x_p < .262) the coefficient was left out altogether, although the flow returns its own part there, too. The first form of the correction used the power law in brackets instead of the integral. That is wrong next to the pole, at ξ = .4, because there g₁₂² falls with the power 3.67 between ℓ = 16 and 31 and not with 2(x_p+1/x_p−2) = 3.83 (χ² 11.0 instead of 5.2). A reviewer found this and the omission at ξ = .6 (`reviews/review_M3g.md`). Three small defects found in the same review were not corrected: the interpolation of the table between 11 values of x_p (S¹² of x_plaq at ξ = .4 is wrong by .03); a coefficient of c₃γ that is interpolated across its pole at x_p = 1/3 (ξ = .15; the ratios change by less than .05·10⁻⁵); and on the Potts side the pole of γ³g at x_p = 1/5, which is still treated with a power law instead of the integral (in fits of the reviewer with the integral and the reference priors x_t/4x_p and 4x_p·x_plaq change by at most 0.15·10⁻⁵ at ξ = 1, 1.4, 1.8 and 0.43·10⁻⁵ at ξ = 2.2, about 1 % of their posterior errors or less, and χ² by at most 1.4; `reviews/review_M3g.md`). {{P12EXACT}}

*T T̄* is treated exactly: e_j(ℓ) = E_j(1+uE_j/4), ℓ = ℓ_e(1+uE_j/4), couplings and E_j taken at ℓ_e (Burgers equation for constant uℓ²; for running u the form is confirmed by the cancellation of the fourth-order poles at w = 1).

*Second order.* For a perturbation Φ (zero-momentum mode)

  S_j(Φ) = Σ_k |⟨k|Φ|j⟩|²/(E_k−E_j) = (1/4π)∫d²z/|z|² ⟨j|Φ(1)Φ(z)|j⟩, analytically continued in the exponents (power divergences only shift T_c, x_p and f∞).

For V these are sums of products of Pochhammer ratios, for O the correlator is e^{iqφ}-exchange times polynomials from c₁₁∂J+c₂J²−b/12, and all integrals are Gamma functions (untwisted) or products of ₂F₁ at ½ (twisted sector). With O the geometry enters as S = s·S^{same chirality} + S^{mixed}: rotation by 45° multiplies O by i and Ō by −i. D_j = −(S_j(V)−S₀(V)) − X_j′(y)/(16w) − (9/4)(h²−h/12)/(w−1): the poles at w = 0 (running of x_p) and w = 1 (T T̄) are already contained in the flow.
Terms with one spin-4 zero mode B: Σ_{k,l}⟨j|Φ|k⟩(B_{kl}−B_jδ_{kl})⟨l|Φ|j⟩/(E_k−E_j)² = same integral with B inserted and weight −ln|z|, plus a contact term (the double pole of B(w)Φ(z)), because ∫d²w (w−z)^{−2} differs between time-ordered and rotation-invariant regularisation.

*Third to fifth order* (F, H for V³, V⁴; E3 for O²V; E4 for O⁴; R for O²V²; E5 for O⁴V; for the splitting of σ G₃ for O³, G₃₁ for O³V) are 2-, 3- and 4-fold complex integrals. They are factorised into ordered real integrals (Kawai–Lewellen–Tye), done by sector decomposition with an infrared regulator r (`hpt/kjs.py`, `hpt/kjs2.py`). The coefficients of 1/r, 1/r², … must cancel. This is a test of the bookkeeping, not of the numerical accuracy: with too few contour points the poles still cancel to 10⁻¹⁰ while the finite part is wrong by .1; the accuracy is judged by changing the number of points. For the levels |n⟩ ± |−n⟩ (x_p, x_t) all assignments of the charges to the operators have to be summed, because single terms depend on the direction in which the regulator is removed. In the twisted sector (`hpt/ktw.py`, `hpt/ktw4.py`, `hpt/v4s.py`) the correlators are products of powers of s_i ± s_k, s = √z; the change of sign of s_i is the change of sign of the charge i, so the sum over charges turns the integral into one over the whole s plane, which is factorised in the same way.
*Range of the tables of F and H.* F and H were computed for w ≤ 1.3 (those of σ for w ≤ 1.7). {{BEYOND}}

*Level crossing at the close-packed end (ξ ≤ 0.1).* At the KT point the energy level (4x_p → 2) and the lower of the two levels formed by the marginal operators ∂φ∂̄φ and V (→ 2; called the marginal-operator level, E_m) belong to one SU(2) multiplet, so their distance vanishes there up to lattice corrections ∝ ℓ⁻². They have the same lattice symmetry, and the same corrections mix them. The two levels are separated before the fits (`twolevel7.py`). At every size

  E₁,₂ = (E_t + E_m)/2 ∓ ½(δ² + 4M²)^{1/2}, δ = E_m − E_t = [D₁c + D₂c² + D₃c³](1 + r/ℓ²) + u/ℓ + v/ℓ², M = (A + B ln(ℓ/20))ℓ⁻²(1 + μ(1/x_p − 2)),

where c = (1/x_p − 2)² is the distance from the KT separatrix, D₁, D₂, D₃ are polynomials in ln ℓ common to the two geometries, and r, u, v, A, B are different for them. x_p only labels the curves; no relation for x_t is used. {{TWOTEXT}}

{{TWOTAB}}

(ξ = .001. The measured ratio is (dE₁/dT − dE₂/dT)/(dx_p/dT); it is not used in the fit.)

![Level crossing at ξ = 0.001](fig/crossing.png)

(Levels relative to the mean of the two; different vertical scales.)

{{TWO0TEXT}}

{{EFSCAN}}

### 4.4 Tests of the coefficients

| test | result | output |
|---|---|---|
| S_j(O) from mode sums, from closed forms, from explicit Fock-space sums (first reviewer) | equal to 2·10⁻⁸; 6 decimals (Fock) | `data/tests/crossb_test.txt`, review M2-1 |
| B = L₀ inserted: must reproduce the second-order sum | equal to 10⁻¹² | `data/tests/crossb_test.txt` |
| κ of dg/dt (exact −3/2 by self-consistency of the flow) | −1.500003 | `data/tests/kappa.txt` |
| fourth-order integrals: scalar perturbation of dimension 1 = free massive Dirac fermion, two boundary conditions | .5258945, 1.2766453 (exact .5258951, 1.2766685) | `data/tests/ff4.txt` |
| residues at w = 0 of Q^T, Q^W = running of x_p and b_W, six levels | agree (all digits shown) | `hpt/crossb.py test`, `data/tests/crossb_test.txt` |
{{E345TESTS}}
| separatrix of the flow, w = √2g + a₂g² + a₃g³ + a₄g⁴: x_p = lower x_plaq at the KT point (SU(2)) and x_p = x_σ at the Potts point (S₄), from the g¹–g⁴ tables; invariance of the line under the flow requires a₂ = −1/2, a₃ = −√2/8, a₄ = k₅/5 + 1/20 | {{SYMTEXT}} | `sym7.py`, `data/record7/sym.txt` |
| exact constants of the flow of V (Section 4.2): r₂, r₄ from the poles of the exact T T̄ amplitude against the perturbative values | −4.500000 (−9/2); 8.00998 ({{R4TABLE}}) | `ttbar7.py`, `data/record7/ttbar.txt`; `hpt/r4fit.py` |
| the same constants k₄–k₉ from a regular change of variables that maps Lukyanov's all-order flow onto the flow of Section 4.2 (reviewer's derivation) | 50 digits | review M3d |
| k₈, k₉ with the method of Section 4.2 against the closed forms of the reviewer | .36891, .82274 against .368925, .822796 | `ttbar7.py` |
| (1,2) sums: twisted routine against S(V), S(O) | agree | `data/tests/cross12_test.txt` |
| residues of S¹²_j at x_p+1/x_p = 3 against (5/8)T_j+(5/48)W_j, five levels; residue for x_plaq at x_p+1/x_p = 4 against the zero modes of the dimension-6 operators fitted to x_p and x_t | {{P12CHK}} | `data/record7/pole12.txt` |
| σ, twisted sector: second order O², V² by the routine for the higher orders against the closed forms | equal to 10⁻⁹ | `data/tests/ktw.txt` |
| σ: scalar perturbation of dimension 1 = free massive Dirac fermion with twisted boundary condition: third order, fourth order | 1·10⁻⁸ (exact 0); .3005132 (exact ζ(3)/4 = .3005142) | `data/tests/ktw.txt` |
| σ: γ²g² in both geometries, 11 values of x_p: after subtraction of the terms contained in the flow (constants from the other levels) no pole is left at x_p = 1/8, 2/17, 3/17; residue at 3/17 fitted / predicted | row .0067 / .0069, diagonal −.0280 / −.0277 | `data/tests/rs.txt` |
| σ: second order in g (six values of w), in γ (five values of x_p, both geometries), and the terms X^V (gγ) and Z^V (gg₁₂) of the splitting (three values each) from a separate program, the one used for the levels of Section 5.7, against the tables of the fits | equal to 1.3·10⁻⁷, 3·10⁻⁸, 1.5·10⁻⁷, 5·10⁻⁷ | `data/record7/twist58.txt` |
| σ: g³ at the Potts point from S₄ symmetry (x_σ = x_p) against the integrals; poles at w = 0, 1/2, 1 | −.0431, −.0429; cancel | `data/tests/v4s.txt` |
{{COEFFTEST}}
| partner levels: off-diagonal part of S_p from the closed form and from the routine for the spin-4 cross terms; direct + off-diagonal part of the γ⁴ and γ²g² integrals against the tables of the even levels | {{ODDTEST}} | `hpt/odd2.py`, `data/tests/oddp.txt` |
| zero modes of the dimension-6 fields: residue of the g² coefficient at w = 2 against (4/9)Z₃(k_L)Z₃(k_R), four levels, σ and ground state; residues of Q^T, Q^W at w = 1 against the two spin-4 zero modes (2 numbers for 4 levels) | equal to 10⁻⁴; exact | `data/tests/w6.txt` |

These coefficients are numbers from convergent expansions with such checks, not proofs: label **[N]**. Section 4.6 tests the coefficients of the KT side (flow, g², g⁴, T T̄, spin-4 currents) on exact levels of another model. The third-order coefficients on the Potts side have been confirmed by an independent calculation (table), those of fourth and fifth order only by the tests listed, those of the KT side by these tests and by the comparison of Section 4.6. The error budget covers mistakes in the latter: each group (F and H; E4; E5; R_j; the σ coefficients in γ) is removed and replaced by free amplitudes in one of the variations of Section 5.3. Errors found late in this work (E3 wrong by up to 7 %, E4 by up to 60 %, the exponent of the Ṽ term in x_plaq; `history.md`, items 11 and 16) show that agreement of the fits with the data does not test every coefficient.

### 4.5 What is not computed

The g³ and g⁴ coefficients at ξ = .3 and .4 (w = 1.41, 1.64; the tables end at w = 1.3, Section 4.3); g⁵ and higher powers of g in the levels (in the flow: k₈g⁸, k₉g⁹, r₁₀g¹⁰ and higher; these three are a variation of Section 5.3); γ⁶ and higher powers; on the KT side also γ²g, γ²g² and γ⁴ of σ; γ²g² for x_p > .17; γ⁴g of σ and γ⁶g, γ⁸g; γ⁴g of x_p, x_plaq and c (a free amplitude of width .1 for it changes x_t/4x_p by less than 10⁻⁴ at ξ = 1.8, 2.6, 3.2; it is not part of the reference fits); γ⁴g²; products of three couplings with g₁₂ or b_T (g₁₂²g, γg₁₂g, g₁₂³, b_Tγg₁₂, b_Tg₁₂², b_Tg³, b_Tγ²g, b_Tγ⁴); γ⁵, γg², g₁₂g² in the row splitting of σ, on the KT side also γ³; the remaining ℓ⁻⁴ terms (products of the dimension-6 couplings, b_T² or the descendants with g or γ²) and all terms ℓ⁻⁶, ℓ⁻⁸, ℓ⁻¹⁰.
In the reference fits each of them has a free amplitude per level (and per geometry, except for pure g^n and b_Tg³, whose geometry dependence is fixed by symmetry) with a Gaussian prior "coefficient of order one times the product of the couplings" (Section 5.1). Exception: g⁷ and higher powers have none; they matter only next to the close-packed end, where g ≈ {{G16}} at ℓ = 16, and are one of the variations of Section 5.3. The g⁶ amplitude of x_t on the KT side has a wider prior than that of the other levels (10 instead of 2): the g⁴ coefficient of this level grows from −.5 at w = 0 to −3.0 at w = 1.2 (pole at w = 3/2), and the g⁶ coefficient must be expected to grow as well; by power counting it has a pole at w = 4/3 (g⁶ ∝ ℓ⁻⁸), next to ξ = .3 (w = 1.41). At small w it is small (Section 4.6), and the first reason for the wider prior, a coefficient of −5 to −9 in a first comparison with the chain, no longer holds (`history.md`, item 26 (h)). {{SIXTEXT}} Terms that vanish by charge conservation are left out: an odd number of factors g without γ occurs only in the resonant level and σ; γ²g and b_Tγ²g on the Potts side only in x_p, x_t and σ, on the KT side only in x_plaq and σ; g₁₂³ only in σ.
For a partner level the amplitude is that of the level itself with the same or the opposite sign when charge conservation allows only one kind of contribution, and an independent amplitude with the same prior when both kinds occur (e.g. γ⁶ and γ⁴g² of x_p and x_t). The terms γ⁴g, γ⁶g, γ⁸g of x_t belong to the first kind except for the contribution of four O of equal charge; for the latter there is an additional independent amplitude of .05 times the natural width (the corresponding part of the γ⁴ coefficient of x_t is .003–.007, and .001–.002 next to its pole at x_p = 1/6). All relations are switched off in one of the variations of Section 5.3.

### 4.6 Test on the XXZ chain

The theory of the KT side can be tested on a model in which everything is known. In the periodic XXZ chain the lowest levels with S^z = 0, 1, 2 correspond to the ground state, x_p = 1/(2+w) and x_t = 4x_p; the last relation is exact there. The levels follow from the Bethe ansatz for chains of up to 2048 sites with about 13 digits. The amplitudes of V, T T̄ and the spin-4 currents are known exactly (Lukyanov; λ₋ for the currents), so the comparison has **no free parameter**: g(N) and x_p(N) are obtained by following the flow of Section 4.2 from N = ∞ to finite N, u from the same equation, and the levels from the tables of Section 4.3 (`xxz7.py`, `data/record7/xxz.txt`).

Exact level minus theory for the levels e_j = x_j − c/12 (w: value at N = ∞; the coupling g decreases with N as given):

{{XXZ}}

{{XXZTEXT}}

Coefficient h of g⁶ in "exact minus theory" (here four amplitudes per level are fitted: h g⁶ + h₈g⁸ + c g²/N² + a/N⁴, N = 48–1024), with r₆ = 0 and with the exact value:

{{XXZPOLE}}

{{XXZPOLETEXT}}

## 5. Fits with the theory

Data at one ξ: x_σ, x_p, x_t, x_plaq and c_eff for all sizes and both geometries, the row splitting of σ, and x̃_p, x̃_t, x̃_plaq for odd N; {{NDMIN}}–{{NDMAX}} numbers for ℓ ≥ 16. (x̃_t is not used for ξ ≤ .1, where it is mixed with the partner of the marginal-operator level.) Assumed error of each: 3·10⁻⁷ (interpolation in T; the eigenvalues are more accurate).
Parameters: y, g, γ, u, b_T, b_W, g₁₂ at ℓ = 20, T_c, f∞, g̃₀, c₃, w₃₃, w₅₁, w₅₁′, three amplitudes of ε-descendants (for ξ ≤ 0.1 also the amplitudes for the error of S, Section 4.3), **and the four deviations δ_σ = x_σ−1/8, δ_t = x_t−4x_p, δ_plaq = x_plaq−1/(4x_p), δ_c = c−1**, which are constants added to the levels with prior ±0.3, i.e. free. δ_t is also added to x̃_t, δ_plaq to x̃_plaq; x̃_p = x_p, and −δ_c/12 enters the energies of all partner levels. (Other choices: Section 5.6.) Some exponents and shapes of small terms and the prior widths of the omitted terms (products of couplings) are evaluated at the starting values of the parameters (in the control of Section 6.5 also the length l₀ of Section 5.1). Every fit is therefore repeated with its result as the new start until it reproduces itself: x_p, g, γ at ℓ = 20 to 5·10⁻⁵, 3·10⁻⁴, 3·10⁻⁴, b_T to 1 %, χ² to .3 or 1 %. A fit that does not reach this within 30 repetitions counts as not converged. (Earlier versions repeated a fit at most four times; on the critical line this makes no difference, but it did for the control of Section 6.5, as a reviewer found.) Linear parameters are eliminated exactly, the others by Levenberg–Marquardt (`at7.py`). Priors of the main couplings: y ±.05, g ±.5, u ±.1, T_c ±.01 around the values of earlier fits (10 to 1000 times wider than the results), γ = 0 ± .7 (±.1 for ξ ≤ .2; {{GAMW}}), b_T = 0 ± 30, b_W = 0 ± 8, g₁₂ = 0 ± (1/5)^{x_p+1/x_p−2}.

### 5.1 Reference fits (level 3)

ℓ ≥ 16, all omitted terms of 4.5 with free amplitudes: {{NPMIN}}–{{NPMAX}} parameters for {{NDMIN}}–{{NDMAX}} data. This is not an over-parametrised fit in the usual sense but a fit with a theory error: the prior widths say how large the omitted terms may be. χ²/data ≤ 1 is therefore no evidence for the theory; the evidence is in 5.2 and 6.
Prior widths (k_G = 2, k₃ = 1, s = .3 in the reference; l₀ = 4·√(|b_T|/10) in lattice units with b_T from an earlier fit, i.e. {{L0TEXT}}: the scale of the ℓ^{−n} terms follows the size of the leading lattice correction b_Tℓ⁻². With the former choice l₀ = 4 everywhere the free energy at L = 22 and 24 was not predicted correctly near the Potts end, see Section 5.5):

| term | width of the coefficient |
|---|---|
| g³, g⁴ of σ (remainder) | .001k₃, .005k₃ |
| g⁵ (resonant level, σ), g⁶ | k₃, 2k₃ (σ: .1k₃; x_t on the KT side, x_plaq on the Potts side: 10k₃) |
| γ⁴ (remainder; σ on the KT side: not computed), γ⁶ | .002k_G (.015k_G), max(.01, abs(E4))k_G |
| γ²g: Potts side (remainder); KT side resonant level, σ, others | .01k_G; k_G, 2C_σk_G, .02k_G |
| γ²g² | k_G (x_plaq: 3k_G); ×.05 where R_j is computed |
| γ⁴g of x_t: ξ ≥ 2.2 (remainder), otherwise; of σ (Potts side) | .125k_G, .5k_G; 2C_σk_G |
| for x_p < .2: γ⁸, γ¹⁰; γ⁴g²; γ⁶g, γ⁸g of x_t | .01k_G; k_G; .5k_G |
| eight products with g₁₂, b_T | k_G × (1 resonant level and x_plaq, .3 σ and c, .5 others) |
| ℓ⁻⁴, ℓ⁻⁶, ℓ⁻⁸, ℓ⁻¹⁰ | s·l₀⁴ (σ, c: ×.3), s·l₀⁶, s·l₀⁸, s·l₀¹⁰ |
| b_Tg² at ξ = .6 (the computed coefficient has a pole at w = 2 and is not used there) | 5k_G |
| all of these for c | ×12 |
| half row splitting of σ: γ³ (Potts side: remainder), γ⁵; γ³g (Potts side, remainder); γg²; g₁₂g²; ℓ^{−2−x_p}, ℓ^{−4−x_p}; ℓ^{−(x_p+1/x_p)} | .025k_G (.001k_G), .025k_G; .01k_G; .05k_G; 3√2·4^{−(x_p+1/x_p)}; .075s, .025s·l₀⁴; 3√2s·4^{−(x_p+1/x_p)}l₀^{x_p+1/x_p−2} |
| Ṽ on x_plaq (Potts side): amplitudes of the functions 1, (γ²−γ²(20))^k, k = 1, 2, 3, and ℓ⁻² relative to them; on x_t (KT side): 1, (g²−g²(20))^k, k = 1, 2, and ℓ⁻². Separate for the two geometries | (1, 10, 50, 170; 3l₀²)·W̃, (1, 5, 12; 3l₀²)·W̃, where W̃ makes the term equal to 1/√2 at ℓ = l₀ |
| other first-order terms: g̃₀ of σ (dual operator, dimension 2+w̃); c₃; descendants of ε (ℓ^{−2−4x_p}; σ: spin-4 part × .3); descendants of V (ℓ^{−4−w}, times the first-order coefficient); (2,2) operator, σ only | 7.5·max(1, 2^{w̃}); 2^{9x_p}; 100s; s·l₀^{4+w}; √2·4^{−(4x_p+1/x_p)}l₀^{4x_p+1/x_p−2} |
| w₃₃, w₅₁, w₅₁′ | 1000 |

*Why ℓ ≥ 16.* {{LMINTEXT}}

{{EVTEXT}}, i.e. the data prefer priors narrower than the ones used. This holds for the sum over all fugacities and also for ξ ≤ .3 alone (Section 1). The reference widths, which give larger errors, were kept. (A)–(D) pass with the narrowest widths as well (Section 1).

{{MINIMA}}

### 5.2 Low-parameter fits (level 2)

These are least-squares fits without priors: the assumed error of the data is set to 10⁻⁹, far below the residuals, so that the prior widths have no influence, and the errors follow from the scatter, σ = (formal error)·(rms residual)·√(n/(n−p))/10⁻⁹. Versions with fewer than 8 degrees of freedom are not made. The omitted terms are zero ("computed only"), or ("+") zero except the lowest one of each quantity, which is free:

- KT side (ξ ≤ 0.6): b_Tg³ and g⁵ of x_plaq and σ, and γ⁵ of the row splitting — 5 amplitudes;
- Potts side (ξ ≥ 0.8): γ⁶ of all levels and c (per geometry; x̃_p and x̃_t have their own), γ⁴g of σ (per geometry), g⁵ of x_t and σ, γ⁵ of the row splitting — 17 amplitudes.

These are the first orders in g and γ that are not computed.

*AT imposed.* The four deviations are fixed to zero. Root-mean-square residuals of all levels, the splitting and the central charges in both geometries (T4):

{{MINIMAL}}

(* = optimiser not converged.) The finite-size deviations that are being described are 10⁻²–10⁻¹. The residuals decrease rapidly with ℓ, as they must for omitted higher orders. Replacing one ingredient by a wrong one, or one relation by a wrong one (x_t = 1.01·4x_p, x_σ = .126, c = 1.01), changes the residual as follows (T10; ℓ ≥ 16, lowest omitted terms free; – = the fit gave no finite result):

{{WRONGMIN}}

{{WRONGMINTEXT}} {{E3TEXT}}

*Deviations free.* All values are in T3. The level-2 columns of Section 1 give the version "+", ℓ ≥ 16; the error is its scatter error and the largest difference to the other versions ("+", ℓ ≥ 14 and ℓ ≥ 17; computed only, ℓ ≥ 16 and ℓ ≥ 17; for ξ ≤ .1 also "+" with the shift S from three other versions of the two-level model of Section 4.3) that converged, in quadrature. The values without the assumption of equal deviations of a level and its partner (second table of Section 1) come from the same fits with seven free deviations. {{LEVEL2TEXT}}

{{LEVEL2LIST}}

As a cross check the four deviations were fixed in the *reference* fit of Section 5.1, either to zero or to the central values of the low-parameter fits (χ²; * = not converged):

{{CROSS}}

{{CROSSTEXT}}

**Size of the omitted terms.** {{NATURAL}} The high precision of level 3 rests on the assumption that the omitted terms have natural size; level 2 shows what is left without it.

### 5.3 Error budget of the reference fits

{{NVAR}}: ℓ ≥ 14, ℓ ≥ 17; s = .1, 1; k_G = 1, 4; l₀ × .8, × 1.25; no terms ℓ⁻⁸, ℓ⁻¹⁰; k₃ = 3; the flow of V cut one order lower (k₆ = k₇ = r₈ = 0) or continued by one order (k₈, k₉, r₁₀); the g²b terms with their pole at w = 1 (Section 4.3); on the KT side free amplitudes also for g⁷, g⁸, g⁹, g¹⁰ (prior widths 4, 8, 16, 32, continuing 1 and 2 for g⁵ and g⁶; x_t: 40, 160 for g⁸, g¹⁰; .2, .4, .8, 1.6 for σ); at ξ = .3 and .4 free amplitudes for the g³ and g⁴ coefficients beyond the end of their tables (Section 4.3; prior widths for g⁴ 20 for x_t, 5 for x_plaq, .5 for x_p, 1.2 for c, for g³ of x_plaq 1); assumed data error 10⁻⁶, 10⁻⁷; ℓ⁻⁴ width of σ and c ×3; g₁₂ prior ×3; prior of the dimension-6 couplings 200 instead of 1000; opposite sign of the γg₁₂ term of x_plaq; computed F, H set to zero; computed E4 set to zero (k_G = 4); amplitudes of the partner levels unrelated to those of the levels (all relations of Section 4.5 switched off); prior widths of the Ṽ term ×3; data for c not used (f∞ and c free; the partner levels then enter through their differences and their dependence on N); x_plaq and its partner not used; for ξ ≤ .1: S (Section 4.3) from the two-level model that is also fitted to the temperature derivatives, error of S × 3, and for ξ ≥ .02 the second-order form with free amplitudes instead of S; and on the Potts side: E5 not used (free amplitude of natural size instead); R_j not used (free amplitude); the third- and fourth-order coefficients of σ in γ not used (free amplitudes); the γ-dependence of the first-order term of x_t linear instead of exponentiated; scheme constant h = 1.5 or 3.5 instead of 2.54 (this changes the terms of order γ⁴g² and γ⁶g that are neglected); widths of the highest orders in γ ×3.
A variation enters the budget if the fit converged and χ²/data < 2. Excluded by this rule: {{EXCLUDED}}. The quoted error is the posterior width and the largest shift, in quadrature. All shifts are in T7, the budget in T6. {{DOMINANT}}

{{KTPOST}}

Data subsets are in T8: diagonal only; row only; N, L ≤ 20; sizes 0 mod 4 (odd N: 1 mod 4); sizes 2 mod 4 (odd N: 3 mod 4), all with ℓ ≥ 14; without partner levels; without the partner of x_p, of x_t, of x_plaq. {{PULLS}} The row geometry alone does not fix the couplings (errors 5–10 times larger). The subsets are not independent of the reference and are not part of the error.

### 5.4 One set of couplings

γ is fixed mainly by the first-order splitting of σ in the row geometry and then determines the second-order shifts of eleven level sequences (four in the row geometry, four and three partner levels in the diagonal geometry) and c_eff in both geometries. The fits at different ξ are independent, but the couplings they return are smooth functions of ξ (T5): {{COUPLINGTEXT}} The separate values of w₃₃, w₅₁, w₅₁′ near ξ = .6 have no meaning: at x_p = 1/4 the zero mode of J³ vanishes for x_p and is the same for x_t and x_plaq, so only a combination is determined there.

### 5.5 Prediction of sizes that were not fitted

{{BLIND24TEXT}}

{{BLIND21TEXT}}

*From the smaller sizes.* {{GHOSTTEXT}}

### 5.6 Partner levels with deviations of their own

That a level and its partner have equal dimensions is a property of the AT line. If (A)–(D) fail there is no reason why they should deviate by the same amount. The table shows the reference fit with all seven deviations free (x̃_p, x̃_t, x̃_plaq have their own), and in the last column the opposite choice, in which the partner levels are fixed to their AT values and only the four deviations of (A)–(D) are free (all versions in T20):

{{SEVEN}}

{{SEVENTEXT}}

*Which part of the assumption matters?* Posterior errors of x_t/4x_p [10⁻⁴] and of T_c [10⁻⁶]:

{{PARTNERERR}}

{{PARTNERTEXT}}

### 5.7 Test of the sector with odd N: levels of dimension 5/8

That the boundary condition ψ → −ψ gives the Z₂-odd sector of the orbifold is an assumption. If it is right, the sector also contains the Z₂-odd descendants of the twist fields, with weights (9/16, 1/16) and (1/16, 9/16): dimension 5/8 at every ξ, spin ±1/2, i.e. momentum K = π ± π/N, two states each. (At x_p = 1/4 they are the products of a fermion of one Ising model and the disorder operator of the other.)
These levels were computed at {{TWN}} fugacities for N = 5–{{TWMAX}} with a separate program written from the model definition (`twist58.py`); they are not used in any fit. The two leading eigenvalues at K = π + π/N have equal modulus. With the couplings of the reference fits their size dependence follows without a new parameter (`twist58_theory.py`):

- *modulus*: orders g, g², γ², the spin-4 currents and T T̄; the coefficients of g² and γ² come from power series of the twisted correlators, and the same program reproduces the coefficients of σ used in the fits (Section 4.4). Third and higher orders and products of couplings are not included;
- *phase*: in the diagonal geometry O and the (1,2) operator give the two states opposite imaginary energies ±I (units 2π/ℓ) already in first order, I = √2·4^{−x_p}(½−x_p)γ − 8√2·4^{−(x_p+1/x_p)}g₁₂; the terms of order gγ and gg₁₂ are included as well. All other levels of this geometry depend on γ only in second order; in the fits γ is determined mainly by the row geometry (Section 5.4).

{{TWIST}}

![Levels of dimension 5/8: transfer matrix and calculation without a free parameter](fig/twist58.png)

{{TWISTTEXT}} All sizes: T22.

## 6. What the test can and cannot see

### 6.1 Wrong theories

χ² when one computed ingredient is replaced by a wrong one, *keeping all free amplitudes of the reference fit* (* = not converged, – = no finite result):

{{WRONG}}

{{WRONGTEXT}}

### 6.2 Constant violations

{{CONSTTEXT}}

*One relation violated, the other three valid.* If three of the deviations are fixed to zero, the fourth is determined better (posterior errors):

{{SINGLE}}

{{SINGLETEXT}} Near the Potts end the error of x_t/4x_p is smaller than in the reference fits, because x_σ = 1/8 and 4x_p·x_plaq = 1 then help to fix the marginal coupling g.

### 6.3 Slowly decaying violations

A violation ∝ (ℓ/20)^{−0.3} is a harder test. The table gives the shift of the result in units of its quoted error and, in parentheses, the rise of χ², for the signs + / − of the violation; bold: neither χ² (rise < 9) nor the result (shift < 3 quoted errors) shows it. x̃_p·(1 ± .003): shift of x_t/4x_p. (* = fit not converged; – = the fit gave no finite result. For ξ ≤ .1 x̃_t is not used in the fits, so the columns for x_t with common deviations coincide, and likewise those with seven free deviations. x_plaq and constant violations: T11.)

{{INJECT}}

{{INJECTTEXT}}

### 6.4 The energy level is the thermal operator

ln(dx_σ/dT) and ln(dx_p/dT) at T_c in the diagonal geometry, fitted with a common exponent 2−x_ε and correction exponents only:

{{SLOPES}}

{{SLOPETEXT}}

### 6.5 Control beyond the end point

(“Beyond the end point” is a result of the AT description: ξ* = {{XISTAR}}, Section 7.2; ξ = 3.5 is only {{XI35}} errors above it. T_c(4.0) = .29702 is compatible with the published T* = 0.29(2) of the end point.)

Spectra for ξ = 4.0 (N ≤ 20, L ≤ 18) had been computed early in this work, but the earlier versions of this text did not mention them; the third reviewer found them in the data and asked for this section. A later reviewer (`reviews/review_M3.md`) found that the numbers given for ξ = 4.0 were those of a fit that did not reproduce itself when it was repeated; the numbers here are those of the converged fits (posterior errors only; ξ = 3.2, 3.4, 3.5 are shown for comparison):

{{CONTROL}}

{{CONTROLTEXT}}. {{CONTROLCHI}} {{CONTROLMINIMA}} (Part of the larger errors comes from the missing sizes: {{CONTROLCUT}}.)

{{CONTROL14}}

So at ξ = 4.0 the relations pass for ℓ ≥ 16 if one prior is widened that concerns only x_plaq and its partner. This is expected if the end point is a four-state Potts point and ξ = 4.0 lies on the weakly first-order side: the correlation length is then finite but much larger than 31, the running couplings of the AT description still apply, and constant deviations from (A)–(D) are not generated. It means that *compatibility with (A)–(D) does not show that a point is critical*. In the AT description the difference between ξ = 3.4 and ξ = 4.0 is in the running couplings, in their distance from the separatrix.

*Distance from the separatrix.* The table gives the amount by which w(20) could be lower before the flow runs away (`margin7.py`; fits with (A)–(D) imposed, the other couplings at ℓ = 20 unchanged, posterior errors; w = 1/x_p − 2 for ξ ≤ .6, 16x_p − 2 for ξ ≥ .8):

{{MARGIN}}

{{MARGINTEXT}}

{{CONTROL2}}

## 7. The two ends

### 7.1 Close-packed end

*Test of the extrapolation.* T_c and x_p at ξ = .005 and .001 were predicted from the reference fits at .02 ≤ ξ ≤ .6 and stored at {{KTPREDTIME}} UTC, before the first spectrum at these fugacities was computed (`predkt.py`, `data/blind/pred_kt.json`; series in √ξ with x_p(0) = 1/2, error = half the range of five or four versions):

{{KTPRED}}

{{KTPREDTEXT}}

{{KT0TEXT}}

{{KT0FIT}}

*Extrapolation to ξ = 0* with three fit functions (ξ ≤ .6): T_c(0) = {{KTTC}}; {{KTTCOK}}. At the KT point the monomer fugacity and the lattice potential are both marginal, and the product of the two couplings is an invariant of the one-loop flow; this gives 1/x_p − 2 ∝ √ξ for small ξ. The values of (1/x_p−2)²/ξ from the reference fits vary from {{KTRATIO}}, while (1/x_p−2)² itself changes by a factor of {{KTFAC}}: {{KTW2}} (`ends7.py`; χ² is not used here, because the errors of x_p are far smaller than the accuracy of such truncated series). So x_p → 1/2 at close packing is compatible with the data. ξ = {{XMIN}} is {{KTDT}} below that end in T.

### 7.2 Potts end

At the four-state Potts point V = (4,0) is marginal and γ decays only as ℓ^{−1/8}. Two difficulties follow. (i) g decreases only logarithmically, and in x_t alone a constant δ_t is hard to distinguish from g/√2 for ℓ ≤ 31; no other level with even N depends on g strongly enough to fix it (σ: C_σ = .088). This was the main weakness of the earlier versions of this work. The partner levels reduce it in two ways: x̃_p = x_p fixes T_c, whose error is otherwise correlated with those of x_t, x_p and g, and x̃_t is shifted by −g/√2. The first matters more (Section 5.6). Both rest on the assumption that a level and its partner have equal dimensions or deviations; without it the errors are nearly as large as without the partner levels, except for the ratio of the pair means. (ii) γ²(20) ≈ .5, so the expansion in γ converges slowly and many orders have to be computed or allowed for. {{POTTSTEXT}} The relations pass in a similar way at ξ = 4.0, beyond the end point (Section 6.5): in this region the result is “no contradiction”, not a confirmation.

*Location of the end point.* With (A)–(D) *imposed* the running couplings at ξ = 3.0, 3.2, 3.4, 3.5 are interpolated in ξ; the end point is where the trajectory meets the separatrix of the flow. The flow is followed for 60 e-folds of length; γ has then decayed below 10⁻³, and the point is compared with the SU(2)-symmetric line w = √2g − g²/2, the separatrix for γ = 0. A trajectory that leaves the range g < .4, w > −.4 on the way has run away. (The second draft made no such comparison after 60 e-folds and gave a value .015 too high; second review.)

{{ENDPOINT}}

{{ENDTEXT}}

## 8. Comparison with published work

**Critical temperatures**, Alet et al. (2006), two-size estimates from strips L ≤ 16, error "of the order ±0.0002":

{{ALET}}

At ξ = .2, .4, 1.0 the two determinations differ by somewhat more than ±.0002; our values are parameters of fits to all levels, theirs maxima of the effective central charge without corrections to scaling. At ξ = 0 their table gives T = .6635, which is .0036 above our extrapolation .6599 (Section 7.1), i.e. 18 times ±.0002; at the KT point the maximum of the effective central charge converges only logarithmically. The direct calculation at ξ = 0 confirms our value and explains the third published one, .6566 of Otsuka (Section 7.1). For the end point they give T* = 0.29(2); ours is {{TSTAR}}.

**arXiv:2401.14830** (Chatelain 2024, corner transfer matrix) uses ξ = e^{μ₁/T}. The table solves ln ξ = μ₁/T_c(ξ) on our line and compares T_c, x_p = 2−y_h and y_t/y_h (AT: (2−4x_p)/(2−x_p)). The chemical potentials are given in the caption of their 13th figure (Fig11.eps in the arXiv source), the results only in figures; they are read from the vector graphics (T_c to ±.0001). Between our fugacities T_c and x_p are interpolated (cubic splines in √ξ, with T_c(0) of Section 7.1 and x_p = 1/2 at ξ = 0); the first row lies far below our smallest fugacity and only repeats these end values.

{{COMPARE}}

![Polarization and thermal exponents along the line, this work and arXiv:2401.14830](fig/literature.png)

Their T_c is higher by {{LITDT}} for μ₁ ≥ 0 (from {{LITDT0}}) and by up to .08 towards close packing. For μ₁ ≥ 0 their x_p differs from ours by up to {{LITDX}} without a clear trend; their y_t/y_h is always lower than on our line ({{LITY}}). They plot y_h against y_t/y_h and state that the points "follow the expected trend, even though they are systematically slightly above the curve" of the AT relation. The present fits lie on that curve within the errors of Section 1, so the offset is not a property of the model; presumably it is due to the finite bond dimension or to the offset in T_c. Their end point is μ₁* ≃ 0.36, T* = 0.34(1); ours is T* = {{TSTAR}}, i.e. μ₁* = T*ln ξ* ≈ {{MUSTAR}}. On our line μ₁ = .36 corresponds to ξ ≈ {{XI36}}, so the fugacities {{XBEYOND}} lie beyond the end point of that paper, in its first-order region. The present data do not decide between the two locations by themselves: our value assumes the AT flow (Section 7.2), and at these fugacities the relations (A)–(D) pass with the errors of Section 1, but passing does not show criticality there (Section 6.5).

**Morita et al.** (2023), Monte Carlo and matrix product states with a further interaction v; the present model is v = 0. Their fig. 9 contains one common point, fugacity .2: x_col = .150(4), x_nem = .308(7), x_t = 1.212(7) and 1.252(11) (read from the figure). Here: .1250, .3196, 1.2786. Our finite-size x_σ at ℓ = 28 is .1266 in the diagonal geometry, so part of the difference in x_col is a finite-size effect. Their x_col lies 6 of their errors above 1/8, their two values of x_t lie 9.5 and 2.4 of their errors below ours and 3 errors from each other. They come from data collapses without correction terms (the first with the columnar, the second with the nematic order parameter); we take the differences as corrections to scaling that are not contained in the stated errors. Along v at fixed fugacity they find x_t/4 = x_nem within errors except for v ≥ .8. They doubt that strips of accessible width are sufficient; the answer given here is to compute the corrections.

**Papanikolaou, Luijten, Fradkin** (2006): field theory and Monte Carlo for the same type of model, the AT scenario from KT to a tricritical point.

New here: symmetric-sector transfer matrices in two geometries, the use of cylinders with odd circumference and of the partner levels that they contain, the identification and calculation of the corrections (spin-2 descendant of the polarization, marginal operator to fourth order, all cross terms up to γ²g² and γ⁴g, the corresponding terms of x_σ in the twisted sector, spin-4 currents, dimension-6 operators), and a test of all four relations with an error budget at {{NXI}} fugacities from {{XMIN}} to 3.5.

## 9. Choices made after seeing results

The analysis was not blind. The complete chronological list, with all errors that were found, is in `history.md`. The decisions that matter most for the results are these:

1. *Range of sizes.* The reference uses ℓ ≥ 16. Until the second draft it was ℓ ≥ 14; the change was made after x_t/4x_p had been seen to drift to .984(5) at ξ = 3.5 with ℓ ≥ 14. The cause of that drift was found later: the prior widths of the ℓ^{−n} terms were too narrow near the Potts end. With the present widths ℓ ≥ 14 and ℓ ≥ 16 agree (Section 5.1).
2. *Prior widths.* The length scale l₀ of the ℓ^{−n} terms was tied to b_T after stored predictions for c at L = 24 had failed at ξ = 3.4 and 3.2 (Section 5.5). With the former widths the new data would have moved x_t/4x_p at ξ = 3.4 to .990(5).
3. *Computed terms.* Coefficients were calculated in the order in which the fits (χ², failed predictions, outliers, residues that did not agree) showed that they were needed. Nothing was adjusted in a calculated coefficient. Several errors in such calculations were found by internal checks or by disagreement with the data and corrected (`history.md`, items 1, 4, 7, 11, 12, 15, 16, 20, 26, 27, 29; the last three were found in the last hours).
4. *Partner levels.* The spectra with odd N were added after the fourth review (`reviews/review_M2_3b.md`), at 18:57 UTC, because the marginal coupling near the Potts end was not fixed by the existing data. Their form (common deviations in the reference, relations between amplitudes) was fixed before the complete analysis was run, but after a first look at ξ = 3.4–.02. The first fits with them were bad for x_plaq (χ² 102 for 72 data at ξ = 3.4), which led to the correction of the Ṽ term (Section 4.3).
5. *Definition of level 2.* Which omitted terms are free in the low-parameter fits was changed twice; now it is the first order in every coupling that is not computed.
6. *Two points next to the close-packed end* (ξ = .005, .001) were added after the previous version had been given to its reviewer (`reviews/review_M3.md`). The first fits there were bad (χ², x_t too low), which led to the two-level analysis of Section 4.3. It replaced the former mixing term at all ξ ≤ .1.
7. *Close packing (ξ = 0)* was computed last, because the published values of the KT temperature disagree with each other and with our extrapolation; the first criterion tried disagreed with it, too (`history.md`, item 22).
8. *After the review of version 7* (`reviews/review_M3.md`) the results without the assumption “level and partner have equal dimensions”, unshared injected violations and the ratio of the pair means were added, and the control at ξ = 4.0 was corrected. The reference fits did not change.
9. *The test without a fit* (Section 3), the two-level analysis and the calculation at ξ = 0 were examined by another reviewer after they had been written. The claims made from the test without a fit were reduced, and the check of the two-level analysis without a parameter was added (`history.md`, item 23).
10. *Orders g⁷–g¹⁰ on the KT side* were added as a variation after the rise of χ² at ξ = .001 and .005 had been examined. The comparison with arXiv:2401.14830, the test with violations of opposite sign in a level and its partner, and several statements were corrected after the review of version 8 (`history.md`, item 24).
11. *Constants of the flow near close packing.* Until version 9 k₅ was treated as unknown (0 ± 3), r₄ was rounded to 8, and r₆ was missing. x_t/4x_p was then 3.0 and 3.4 posterior errors below 1 at ξ = .001 and .005, and the error budget covered this only through the variation of k₅. A reviewer (`reviews/review_M3c.md`, finding 4) pointed out that the quoted error was the shift by k₅ = +3, which leads away from 1, and that at ξ = .005 the shifts towards 1 were smaller than the deviation: the deviation was covered by the error, but not explained. k₅ turned out to be fixed by symmetry, and with the right k₅ and r₄ the deviation was even larger: −2.7(8), −2.3(6) and −.9(3)·10⁻⁴ at ξ = .001, .005, .02. (These are the numbers of the first test; in the final set-up, Section 5.3, they are {{CUTA}}·10⁻⁴.) Exact levels of the XXZ chain, where x_t = 4x_p holds, then showed that the theory lacked a term of order g⁶ that acts mainly on x_t. A trial with the dimer data showed that a term r₆g⁶ in du/dt with r₆ between −10 and −30 would remove the deviation. That value was not used. r₆ was then calculated from the exact T T̄ amplitude of the XXZ chain, without dimer data, which gave −17.10; the other constants followed in the same way. So the *search* was triggered by the disagreement with relation (B), but the *values* do not depend on it. At the same time the prior width of the g⁶ amplitude of x_t was increased from 2 to 10. In version 10 this lowered the largest rise of χ² when (A)–(D) are imposed, at ξ = .3, from 18 to 9; with the correction of item 12 the width hardly matters (Section 4.5). For ξ ≥ .05 the two ratios changed by about 10⁻⁵ or less (`history.md`, item 26).
12. *The second order in g₁₂.* In version 10 the largest remaining disagreements were rises of χ² of 9.2 and 9.5 at ξ = .2 and .3 when (A)–(D) are imposed (26 and 30 with the narrowest priors) and a deviation of 4x_p·x_plaq by 3.0 posterior errors at ξ = .2. Two reviewers asked for a clearer account of them (`reviews/review_M3e.md`, `reviews/review_M3f.md`). In the last hours of the work a term of x_t with a free exponent was added to the fits; it removed the misfit and had the properties of the g₁₂² term. The program then turned out to use that term with the wrong treatment of its poles (Section 4.3). The correction follows from coefficients that had been calculated long before, and it has no parameter. It was introduced because of a disagreement with the expected result, as most changes were, but at ξ = .2–.4 the improvement is much larger than what the relations need: χ² with free deviations falls from 22, 30, 29 to {{P12NEW}} at ξ = .2, .3, .4. At ξ = .6, where the calculated coefficient had been left out and only the part returned by the flow was present, it falls from 14 to {{P12NEW6}}. A reviewer confirmed the correction and improved its form (`reviews/review_M3g.md`). Not everything improved; Section 1 lists what did not. The fits at ξ ≤ .6 were all repeated; nothing else was changed (`history.md`, item 29).

Most changes were triggered by fits that disagreed with the expected result, and none by fits that agreed. This is a bias that the reader should keep in mind; the level-1 fits and the raw data do not depend on it.

## 10. Status of the statements

- **[P]** the transfer matrices, their symmetries, the symmetry sector of each operator, the sign change of the order parameter for odd N, the algebra of O, the eigenvalues and contact terms of the spin-4 currents, given the CFT.
- **[N]** the assignment of levels to operators inside a sector, for ξ ≤ .1 with the two-level model of Section 4.3; the coefficients of Sections 4.2–4.3, including the constants k₅, k₆, k₇, r₄, r₆, r₈, which use Lukyanov's amplitudes of the XXZ chain as a quoted result and an analyticity argument (Section 4.2), and which are tested on exact levels of that chain (Section 4.6); compatibility with (A)–(D) at {{NLINE}} fugacities of the line, {{XMIN}} ≤ ξ ≤ 3.4, and at ξ = 3.5 (slightly beyond the end point if AT holds), within the errors of Section 1, which depend on the level of input and on the assumption about the partner levels; that the points ξ ≥ 3.0 and ξ ≤ .02, which are close to the separatrix, are critical rests on the AT description, for ξ ≤ .02 supported by the KT temperature found at ξ = 0 (Section 6.5); the end point ξ* = {{XISTAR}} conditional on AT.
- **[C]** that the AT orbifold with the listed operators describes the corrections, and that the levels with odd N are the Z₂-odd partners with equal dimensions (both tested, not proved; Sections 5 and 6, 5.7); that nothing new happens for ℓ > 31 or between the {{NXI}} points; everything at the end point itself and beyond it (ξ = 3.5 lies slightly beyond ξ*, the statement there is about ℓ ≤ 31 only).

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
