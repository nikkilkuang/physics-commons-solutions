# PC-46: Slowly, rigidly rotating perfect-fluid stars in Hartle's expansion, with 0 ≤ p ≤ ρ and nonincreasing density, have −MQ₂/J₁² > 51/50, so no such branch has a Kerr exterior at small spin

# Part I. Statement, proof map, limits, related work, checks

**Claim type: partial result.** The theorem below is a no-go result for one natural class: slowly and rigidly rotating perturbations of spherical perfect-fluid stars, at second order in the spin, branch by branch. It does not settle PC-46. Nothing is claimed at finite spin, and nothing about existence.

**Status.** The inequality (23), −MQ₂ > J₁², is *proved* (analytic, with one exact rational Bernstein certificate); its radial comparison is also machine-checked in Lean, given the reduced radial equations as hypotheses. The compactness cap (30d) is *proved*. The quantitative bounds (30a) and (30c), and so the margin 51/50, are a *computer-assisted proof* (exact dyadic-rational interval arithmetic), re-certified independently with ball arithmetic. Two inputs from the literature are used as cited: Bradley–Fodor's Eq. (25) for the Geroch–Hansen quadrupole and Reina–Vera's second-order matching conditions (§I.2, steps 4–5).

**The proofs are AI-generated and have not been refereed.** They were written by GPT-6.2 Astra in one autonomous 24-hour run in the Codex CLI. No human has read them.

**The registered Lean theorem `exists_regularKerrSource` is not addressed.** The run's `Solution.lean` does not contain it and is not part of this submission. The Lean file in `verify/lean/` formalises only the radial comparison behind (23) (§I.4).

Part I was written for this submission by the preparing agent (Claude Opus 5.5 in Claude Code). Part II copies the run's text verbatim (see its header). The notation is the run's.

## I.0 Setting and notation

Units G = c = 1, signature (−+++).

- **Background.** A static spherical perfect-fluid star (a TOV solution) with mass function m(r), energy density ρ(r), pressure p(r), radius R and mass M = m(R). Its metric is −N² dt² + dr²/b + r² dΩ² with b = 1 − 2m/r. The lapse N = e^{ν/2} is normalised so that N² = 1 − 2M/r outside the star.
- **Slow rigid rotation.** The fluid four-velocity is u ∝ ∂_t + εΩ ∂_φ with a constant Ω ≠ 0, where ε is the spin parameter of the branch. In Hartle's gauge ("k gauge") the metric to O(ε²) is

  ds² = −N²(1 + 2ε²(h₀ + h₂P₂)) dt² + (1 + 2ε²(m₀ + m₂P₂)/(r − 2m)) dr²/b + r²(1 + 2ε²k₂P₂)[dθ² + sin²θ (dφ − εω dt)²],

  with P₂ = P₂(cos θ). This is the ansatz from which the review re-derived the equations (§I.6).
- **Frame dragging.** ω(r) is the frame-dragging angular velocity of the rigidly rotating branch, and **ω̄ = Ω − ω**. With j = √b/N it satisfies Hartle's first-order equation (r⁴ j ω̄′)′ + 4r³ j′ ω̄ = 0, regular at the center and with ω = 2J₁/r³ in the exterior. Part II writes this function as ω_u and puts **w = Ω − ω_u = ω̄**. Its pointer "with ω_u as in section 3" refers to a part of the run's longer manuscript that is not included; ω_u is the dragging function just described.
- **Moments.** J(ε) = εJ₁ + o(ε) is the angular momentum and M₂(ε) = ε²Q₂ + o(ε²) the Geroch–Hansen mass quadrupole of the branch. Kerr has M₂ = −J²/M exactly, so −MQ₂/J₁² = 1 for Kerr.
- **Part II variables** (a dot is r d/dr): c = m/r, z = 4πr²p, t = 4πr²ρ, d = c + z, Y = t + z; 𝒥 = r⁴ j w′/6 (so 𝒥(R) = J₁), K = 𝒥²/r⁴, S₂ = j w 𝒥′, S = 6K + S₂, e = r w′/w; h = h₂ and v = −(h₂ + k₂). The surface compactness is c(R) = M/R. Write

  **C = max_{0<r≤R} m(r)/r**,

  the largest local compactness, which can be attained inside the star.

## I.1 The claimed result

**Theorem** (solution.md, Appendix, (23), (30a), (30c), (30d)).

*Hypotheses.*
- **(H1) Background.** A static, spherically symmetric perfect-fluid star of finite radius R (a TOV solution) with a regular smooth center, ρ > 0 and nonincreasing in r, and 0 ≤ p ≤ ρ. Here p(R) = 0 and ρ(R) ≥ 0, so a density jump at the surface is allowed. The exterior is Schwarzschild with mass M = m(R).
- **(H2) Rotating branch (assumed).** A one-parameter family of stationary axisymmetric perfect fluids, rigidly rotating with u ∝ ∂_t + εΩ∂_φ and Ω ≠ 0. It has a regular center and an asymptotically flat vacuum exterior, Darmois-matched across the zero-pressure surface. **It admits Hartle's expansion to O(ε²)** (k gauge, degrees l ≤ 2), so that its degree-two sector obeys Hartle's rigid perfect-fluid equations, with h₂ and k₂ continuous across any interior density discontinuity. This is an assumption: nothing in the package proves that an exact rotating branch has Taylor coefficients in ε that satisfy Hartle's equations up to the surface. The sentence of Part II "This includes a smooth rigidly rotating barotropic branch" is therefore not part of the claim.
- **(H3) Notation.** J(ε) = εJ₁ + o(ε), M₂(ε) = ε²Q₂ + o(ε²), and C = max_{0<r≤R} m(r)/r.

*Conclusions.*
1. (23) −MQ₂ > J₁². *Proved: analytic, with the exact rational Bernstein certificate after (28); the radial comparison is also Lean-checked given the reduced system.*
2. (30d) C ≤ C_* = 7081/17298 ≈ 0.40935, below Buchdahl's 4/9. *Proved (analytic; its identities are checked symbolically).*
3. (30a) −MQ₂/J₁² > 1 + 2(1−2C)²/(25C) > 451/450. *Computer-assisted proof.*
4. (30c) −MQ₂/J₁² > 1 + 9(1+C)(1−2C)²/(50C) ≥ 1 + 29969397248/1471376745225 > 51/50. *Computer-assisted proof.* The middle constant is the excess at C = C_*; it is about 0.02037. At C = 1/4 the bound is 49/40.

*Consequence.* If moreover M(ε) → M, then −M(ε)M₂(ε) − J(ε)² = ε²(−MQ₂ − J₁²) + o(ε²) > 0 for all sufficiently small ε ≠ 0. Kerr makes this expression vanish identically. **So no branch in this class has a Kerr exterior at small nonzero spin.** The statement is per branch, and there is no explicit threshold on ε.

*Which equations of state.* Any equation of state, barotropic or not, that satisfies (H1), with zero or positive surface density. Every causal barotrope (P(ρ_s) = 0 at the surface density ρ_s, 0 ≤ P′ ≤ 1) satisfies the density conditions of (H1): integrating P′ ≤ 1 from the surface gives p ≤ ρ − ρ_s ≤ ρ, and the strict outward decrease of p in TOV with P′ ≥ 0 gives nonincreasing density. The review checked this argument (Part II, first paragraph after (23)).

## I.2 Proof map (critical path)

All locations are in Part II, the run's Appendix "The rigid slow-rotation quadrupole obstruction". "Run" means the solver's own program (`verify/solution/`); "review" means the separate review agent's program (`verify/review/`).

| # | Step | Where in Part II | Status | Checks |
|---|---|---|---|---|
| 1 | Hartle's degree-two system (25) in the run's variables; m₂ eliminated | "Radial system and the Kerr comparison functions", (25) | proved (standard formalism) | **Review: re-derived from scratch.** Einstein tensor of the k-gauge ansatz of §I.0 to O(ε²) with sympy; m₂ eliminated by G^θ_θ − G^φ_φ, p₂* by Hartle's rigid Euler first integral; G^r_θ and the P₂ part of G^r_r then give both equations of (25) with residual 0 (`derive_hartle.py` → `reduce_hartle.py` → `compare25.py`). Run: the route through Bradley–Fodor (8)–(10); a direct 4D co-rotating Ricci test (`check_ricci2.py`). |
| 2 | First-order relations (24) for e, K, K/S₂ | same section, (24) | proved | Review: sympy from (r⁴jω̄′)′ + 4r³j′ω̄ = 0 (`check_sources.py`). |
| 3 | Kerr comparison data h = K(1 + r/M), v = K; decaying vacuum mode h_D = A(c)/r³, v_D = cT(c)/r³ with h_D > 0 > v_D | same section, "Independent exterior identification"; "Vacuum comparison" after (30a) | proved | Run: exact Boyer–Lindquist pullback (`check_kerr_gauge.py`). Review: A, T solve the vacuum equations, and r³h_D = A(c) agrees with the Hartle–Thorne decaying mode Q₂²(r/M − 1), normalised to r⁻³ at infinity, at c = 0.05, 0.2, 0.4 (`check_barrier.py`). |
| 4 | Quadrupole normalisation δ = −Q₂ − J₁²/M | "The contradiction at the regular center", last paragraph | proved, using a cited formula | Uses Bradley–Fodor Eq. (25), Q = −M(a² + (16/5)M⁴c₁), and their Eq. (14). Run: the c₁ mode has r⁻³ coefficient (16/5)M⁵c₁ (`check_rigid.py`, "decaying vacuum normalization passed"). The Geroch–Hansen identification itself is Bradley–Fodor's and was not re-derived; the review checked that their text says this. |
| 5 | Matching: h₂ and k₂ continuous at R, with or without surface density | after (25) | proved, using a cited result | Uses Reina–Vera Eqs. (77), (79) and (96), with (57) in k gauge (f₂ = 0). Their text says (96)–(100) hold "irrespective of whether or not" the surface density vanishes. By (96), h₂ and k₂ themselves are continuous, which is all the proof uses; when the surface density is nonzero, m₀ (l = 0) jumps and, in the l = 2 sector, so do m₂ and the radial derivatives of h₂ and k₂ ((98)–(100), [h̃₂′], [k̃₂′], [m̃₂] in their notation). Not re-derived; the review and the preparing agent checked the cited text. |
| 6 | Sources (26), the coupling L, the quadratic form G/S₂ (28), F_v < 0 | "Bounds supplied by the spherical background"; "Signs in the inward comparison" | proved | Review: sympy from the re-derived (25) (`check_sources.py`); the Riccati supersolution identity behind e ≤ (12/5)d/b (`check_riccati_buchdahl.py`). |
| 7 | G > 0, needed for (23) | (28) and the two Bernstein tables | proved, exact rational certificate | Run: `check_rigid.py` re-expands both 4×4 tables; minima 536/729 and 1058/243. The Lean file checks the same inequality (`table_lo`, `table_hi`). |
| 8 | Local Buchdahl bound (27), d < b + √b | (27) and "Machine-checked radial comparison" | proved | Review: the gap identity for D = b + √b − d (`check_riccati_buchdahl.py`). Lean: `localBuchdahl`. |
| 9 | Cooperative comparison (29) and the contradiction at the regular center, hence (23) | "The contradiction at the regular center" | proved | Review: derivation of (29) from (25) checked by hand; integrating-factor argument and V/r → 0 correct. Lean: `matched_quadrupole`, with the reduced radial system as hypotheses (§I.4). |
| 10 | Trial pair (h_η, v_η), the cleared sources (30b), the κ̂ cone, the L̂ numerator (30e) | "An equation-of-state-independent quadrupole gap"; "A stronger gap from the local pressure profile" | proved | Review: residual 0 against (30b), against the κ̂ sources g + (2c/5)d and against (30e); affinity in η and in β (`check_sources.py`); for c ≤ 1/4 the endpoint polynomials of P_z, P_t have real roots only at 5/12, 5/16, 5/6 and 11/16 ∓ √129/48, all above 1/4 (`check_lhat_endpoints.py`). Run: (30b) derived again by symbolic differentiation inside `check_uniform_gap.py`. |
| 11 | Hydrostatic barrier (30d) and C_* | "A hydrostatic comparison" | proved | Review: the t-coefficient (1 − 2c)(448c³ + 208c² + 140c − 75)/25 < 0 on c ≤ 1/4; the barrier residual 2048c⁵(2c − 1)(24c² + 26c + 31)/625 < 0; the formula for Ḣ; the discriminant 4(1 − 2c)(1 − 4c); H_* = 93√2/56; C_* = 7081/17298; η(C_*) = 29969397248/1471376745225 (`check_barrier.py`). |
| 12 | Positivity of the (30a) and (30c) sources on the whole parameter region | (30b), (30e) and the two certificate paragraphs | **computer-assisted** | §I.3. Run: `check_uniform_gap.py` with `rational_interval.py`. Review: independent arb certificate (`cert_flint.py`). |
| 13 | The branch obeys Hartle's equations up to the surface | theorem statement | **assumed: (H2)** | Not proved anywhere. |

## I.3 The computer-assisted steps

- **(28), for (23).** Two 4×4 tables of Bernstein coefficients, which are integers after multiplication by 2187, all positive (minima 536/729 and 1058/243). No rounding is involved.
- **(30a) and (30c): the run's certificate** (`check_uniform_gap.py`, `rational_interval.py`). Branch and bound over (c, s = d/c) with outward-rounded intervals whose endpoints are integer multiples of 2⁻⁴⁸. Products are formed exactly and then rounded outward. The vacuum integrals I₁, I₂ are enclosed by Horner evaluation through degree 60 with a geometric tail bound; the review checked that the tail bound is valid (the coefficients μ_n and (n+1)μ_n are nonincreasing). The minimum over q ∈ [0, 12/5] is exact (endpoints and vertex of a lower quadratic). Affinity in β is used at the endpoints of its range.
  - (30a), α = 2/25: 2306 accepted boxes and 315 Buchdahl exclusions, depth 26; smallest certified lower endpoints 4935613988·2⁻⁴⁸ and 1217380177935509·2⁻⁴⁸.
  - (30c), α = 9(1+c)/50: 6057 accepted boxes and 1670 pressure exclusions, depth 20; smallest lower endpoints (2846959160, 365392321609, 49417836212174, 711551021741460)·2⁻⁴⁸. The smallest is about 1.011·10⁻⁵.
- **(30c): the review's independent certificate** (`cert_flint.py`). Arb ball arithmetic (python-flint, 96 bits). I₁ and I₂ are enclosed by monotonicity in c and rigorous `acb.integral` at the box endpoints, with no series; q is handled by adaptive subdivision instead of the vertex test. It checks α = 9(1+c)/50 and also α = 0, and P_z, P_t > 0 on c ∈ [1/4, C_*] (on c ≤ 1/4 this follows from the endpoint argument of step 10). Result: CERTIFIED, 6463 accepted and 1742 excluded boxes, depth 20; the smallest lower bounds of the two sources are at least 5.5·10⁻⁶ and 0.0107. Both codes certify a small but strictly positive margin: the smallest certified lower endpoints are 1.011·10⁻⁵ in the run's certificate and 5.5·10⁻⁶ in the review's.

## I.4 Scope and limits

- **Perturbative, per branch, assumed expansion.** The theorem is about the O(ε²) coefficients of Hartle's expansion. It excludes Kerr only for rigidly rotating perturbations of spherical stars, separately on each branch, for sufficiently small ε ≠ 0, with no explicit threshold. It assumes (H2).
- **The compactness cap and the black-hole limit.** "Every compactness" in Part II means every compactness that (H1) allows, and (H1) caps it: monotone density and p ≤ ρ give C ≤ C_* = 7081/17298 ≈ 0.40935 < 4/9 (30d). Without the barrier, (30a) gives only the margin 1/450 near C = 4/9. Both excesses in (30a) and (30c) are positive multiples of (1 − 2C)² and tend to 0 as C → 1/2. So the theorem says nothing about configurations that approach the black-hole limit, and those lie outside (H1). This agrees with Posada (2017) and Pani (2015), where supercompact Schwarzschild stars and gravastars approach Kerr's moment of inertia and quadrupole: their pressure is negative or anisotropic (§I.7).
- **The constant is not sharp.** The bound (30c) gives 1.050124505 on the run's layered causal test star, whose actual value is 2.788393101 (Part II, last paragraph). On the 20 test stars of the review's own integrator (`hartle_numeric.py`: polytropes, a stiff core p = ρ with a constant-density envelope, two-layer models) the bound held every time; the smallest −MQ₂/J₁² was 1.1277, at C ≈ 0.3967, and the smallest ratio (−MQ₂/J₁² − 1)/(bound − 1) was 4.52.
- **The Lean file.** `verify/lean/HartleQuadrupole.lean` formalises the radial comparison for (23) given the reduced ODE system; it does not prove `exists_regularKerrSource`. Its structure `RadialBranch` takes the TOV, frame-dragging and Hartle radial equations (24)–(25), the central limits and 0 ≤ z ≤ t ≤ 3c as hypotheses, with c, z, t continuous on the whole star. So it covers continuous density profiles only (a positive surface density is allowed). Its theorem `HartleQuadrupole.RadialBranch.matched_quadrupole` gives J₁² < −MQ₂ when the surface values of h and v are the exterior ones: the Kerr comparison data plus the decaying vacuum mode with amplitude −Q₂ − J₁²/M. It covers (23), not (30a), (30c) or 51/50. The reduction of the Einstein–Euler equations to this system and its identification with the Geroch–Hansen quadrupole are inputs (steps 1–5), not part of the formalisation. Its header comment refers to "section 4 of the manuscript"; that is the run's full manuscript, not included, and the corresponding text is Part II, "Machine-checked radial comparison".
- **Not covered at all:** finite or large spin (the task allows any a ≠ 0, including |a| > M); differential rotation; meridional circulation; sources that are not perturbations of a TOV star (toroidal or disc-like bodies, ultracompact objects); anisotropic or exotic matter; the existence direction.
- **Independence.** Where Part II says "independent", it means a second implementation by the same agent. The review's re-checks were written by a different agent, which is also an AI (§I.6).

## I.5 What is not claimed

The run's write-up contains much more. None of the following is claimed or included; the names are the run's:
- the headline "certified family" of Kerr matching surfaces with analytic causal collars and no regular analytic perfect-fluid filling (the shape-only exclusion, around a/M = 1/10 and equatorial radius 3M);
- solution.md §§1–72, including §§68–72, and its "Scope and comparisons" section;
- the finite-spin bounds (equatorial Lorentz factor Γ_e < √(10/3) for circular sources on a nonincreasing rotation law, and the "3/10 speed certificate"), the redshift bounds and the density bounds;
- the search narrative (131 dated arXiv queries, 60 distinct papers);
- eq. (30), "A computable lower bound on the excess quadrupole" (omitted from Part II);
- `extended_results.md`;
- the run's `Solution.lean` and its other Lean files; **the registered Lean theorem `exists_regularKerrSource` is not addressed**;
- any existence statement, and any statement at finite spin.

## I.6 How this was checked

- **By the solver.** The run's own checks are in `verify/solution/`, unchanged. Its "independent" checks are second implementations by the same agent. A triage rerun of the run's checks, made before the review, reproduced the box counts of (30a) and (30c) (2306/315 and 6057/1670).
- **By a deep review.** A separate review agent (Claude Opus 5.5 in Claude Code: a different model from the solver, of the same family as the preparing agent) audited the theorem end to end and found it correct within its hypotheses. It wrote its own code, which imports nothing from the run; its ten scripts are in `verify/review/`, unchanged. It:
  - re-derived Hartle's system (25) from the Einstein tensor of the k-gauge ansatz, with residual 0 for both equations (step 1);
  - checked (24), (26), (28), the coupling L, (30b), the κ̂ sources and (30e) symbolically, and the Riccati and Buchdahl identities (steps 2, 6, 8, 10);
  - checked the barrier (30d), C_* and η(C_*) (step 11), and the vacuum functions against the Hartle–Thorne decaying mode (step 3);
  - re-certified the (30c) source positivity with independent arb ball arithmetic (step 12);
  - ran its own TOV + Hartle integrator on test stars (20 in the shipped `hartle_numeric.py`) and on the run's layered benchmark, which it reproduced (M/R = 0.2631891530, −MQ₂/J₁² = 2.788393101);
  - checked the derivation of (29), the integrating-factor argument and the central limit by hand;
  - read the cited passages of Bradley–Fodor, Reina–Vera and Karageorgis–Stalker in the run's cached texts.

  It audited only this theorem. It skimmed §§68–72 only to decide to cut them, and did not read the rest of the run's manuscript.
- **By the preparing agent.** It checked the cited equations of Bradley–Fodor ((7)–(10), (14), (25)–(26)) and Reina–Vera ((57), (77), (79), (96)) in the run's cached texts, and the abstracts of the other references in their INSPIRE records. It built Part II by script and checked that it is verbatim (§II header). It ran `bash verify/run.sh` from an empty copy, in the pinned environment and in a fresh virtual environment from `verify/requirements.txt`: 15 programs, 68 tests, all passed, with identical program outputs (`check_output.txt`). It built `HartleQuadrupole.lean` once, from a clean copy, in the task's Lean image without network: it compiles with no error and no `sorry`, and its four reported theorems, including `matched_quadrupole`, use only `propext`, `Classical.choice` and `Quot.sound` (`check_output_lean.txt`).
- **No human** has checked the proof.

## I.7 Prior and related work

Searches for this submission: Physics Commons issues for PC-46 and for rotating-fluid Kerr sources (the review's 13 search queries, three of them repeated on 2026-12-26), INSPIRE queries for papers since 2026-11-30 on Kerr sources and on slow-rotation quadrupoles (no relevant hit), and the run's own dated arXiv searches up to 2026-12-25.

| Work | What it does | Relation to this submission |
|---|---|---|
| Hartle 1967 [H67]; Hartle–Thorne 1968 [HT68] | The second-order slow-rotation formalism for rigidly rotating relativistic stars, and the exterior solution with the decaying quadrupole mode. | The theorem is stated in this formalism; the review re-derived the equations used (step 1) and checked the decaying mode (step 3). |
| Bradley–Fodor 2009 [BF] | Hartle's equations for slowly, rigidly rotating fluid balls, solved numerically for several classes of equations of state and matched to the general second-order vacuum exterior; finds quadrupoles that differ from Kerr's; a post-Minkowskian analysis. Eqs. (7)–(10), (14), (25)–(26). | Numerical, for chosen equations of state. Used for the exterior and for the quadrupole formula (step 4). New here: a proof for the whole class (H1), at full strong-field Hartle order, with a uniform margin. |
| Martín–Molina–Ruiz 2008 [MMR] | An approximate metric of a rigidly rotating polytrope from the linearized Einstein equations with second-order rotation corrections; proves that if the metric and its first derivatives are continuous on the matching surface at this order, its multipole moments cannot be fitted to Kerr's. | A weak-field analytic exclusion for polytropes. Ours: strong field, any equation of state in (H1). |
| Filter–Kleinwächter 2009 [FK] | From numerical and analytical calculations, a conjecture on the multipole moments of a rigidly rotating fluid body in equilibrium, which implies that its exterior is not Kerr. | Ours proves a version of this in the slow-rotation limit, for the class (H1). |
| Urbanec–Miller–Stuchlík 2013 [UMS] | Hartle–Thorne models with many equations of state: QM/J² decreases with mass, to about 2 or less at maximum mass, and goes to 1 for Kerr. | Numerical. Consistent with the proved bound, which is far from sharp there (§I.4). |
| Yagi–Yunes 2013 [YY13] | Universal I-Love-Q relations for neutron and quark stars. | Numerical context. |
| Yagi–Yunes 2016 [YY16] | Incompressible stars with anisotropic pressure, which approach the black-hole limit; the I-Love-Q relations approach their black-hole values, with the quadrupole changing sign. | Anisotropic pressure violates (H1). |
| Posada 2017 [Po] | Hartle's model for supercompact Schwarzschild stars (R_s < R < (9/8)R_s, beyond the Buchdahl bound, with an interior that becomes one of negative pressure in the gravastar limit); I/MR² and Q approach the Kerr values; states that this provides "a solution to the problem of the source of a slowly rotating Kerr black hole". | Outside (H1): negative pressure and compactness beyond C_*. Our margin vanishes in the same limit C → 1/2 (§I.4), so there is no conflict. |
| Pani 2015 [Pa] | Thin-shell gravastars to second order in spin: I, Q and the Love number approach their Kerr values at maximum compactness. | Outside (H1): vacuum-energy interior and a thin shell. No conflict, as for [Po]. |
| Rutkowski–Rostworowski 2021 [RR] | A rotating gravastar to third order: if the Kretschmann scalar expansion is finite, it cannot be matched continuously to Kerr. | A complementary exclusion for the exotic sources of [Po] and [Pa]. |
| Reina–Vera 2015 [RV] | Hartle's model revisited with second-order perturbed matching theory; m₀ jumps at the surface in proportion to the surface density. Eqs. (57), (77), (79), (96). | Used for the matching of h₂, k₂ (step 5). |
| Karageorgis–Stalker 2008 [KS] | Sharp bounds on 2m/r for static spherical objects under conditions on the Einstein tensor, Theorem 4.1. | Cited in Part II after (30d), as related work that also uses plane curves, without monotone density; not used in the proof. |
| Physics Commons | No issue on PC-46 and none on a rotating-fluid Kerr source. | Nothing to compare. |

**New here, if correct:** an equation-of-state-independent proof, for the whole isotropic class 0 ≤ p ≤ ρ with nonincreasing density, at Hartle's second order in the strong field, that the quadrupole exceeds Kerr's, with an explicit uniform margin (−MQ₂/J₁² > 51/50) and a proved compactness cap. That −MQ₂/J₁² > 1 holds for ordinary stars has long been known from numerics ([BF], [UMS] and the I-Love-Q literature). The review found no earlier proof in INSPIRE title searches or among the 10 INSPIRE citers of [BF]; the Hartle literature is large, and expert checking of the novelty is advised.

## I.8 Timing and history (from `log.md` and `trace/`)

The run lasted from 2026-12-24T09:11:49Z to 2026-12-25T09:11:30Z. The log entries carry `date -u` stamps written by the agent. The seq numbers refer to `trace/session.jsonl.gz`.
- 09:31Z: first sign computations for rigid rotation from Bradley–Fodor's equations (seq 128–133).
- 09:36Z: first `check_rigid.py`, with a compactness cutoff sup m/r ≤ 0.387 (seq 146–152, message at 171).
- 09:39Z: the cutoff removed by continuing the Kerr comparison functions with m(r); the two Bernstein tables with minima 536/729 and 1058/243 (seq 184–188). `check_ricci2.py` follows (seq 192–194).
- 09:47Z: first claim of this theorem as a partial result (seq 251). The exact Kerr gauge check follows at 09:52Z (seq 286–290).
- 10:36Z: (30a) certified (seq 636, message at 639).
- 14:06Z: the barrier (30d), C_* and (30c) (seq 2477–2500); η(C_*) computed in a one-line command (seq 2505–2506; reproduced by the review's `check_barrier.py`).
- 14:10Z: the layered test star (`check_pressure_gap.py`, seq 2526–2527).
- 19:41Z: the Lean proof of the radial comparison (seq 6377–6481, message at 6470).
- The rest of the run went to the results of §I.5, and the run's README and status headline were changed to the "certified family". The last message (seq 15294) states that headline, which this submission does not adopt.
- The harness's Stop hook refused 5 attempts of the agent to stop, from 09:47Z on 2026-12-24 to 01:33Z on 2026-12-25, and allowed the stop at 09:10Z on 2026-12-25, at the deadline. Each time it sent an automated prompt giving the time remaining and asking the agent to review its result adversarially and then to attack the main open part with a new approach. Log entries such as "Continued after the stop hook" (09:50:04Z) and "Resumed at the stop hook" (10:13:20Z) record the agent's responses; they are harness artefacts, not restarts. The Codex stream, and so `trace/`, contains neither these prompts nor the task prompt.

## References (Part I)

Every reference was opened: by the run (cached texts in its `literature/` directory, not included), by the review (INSPIRE records) or by the preparing agent (INSPIRE records and the run's cached texts). For [H67] and [HT68] only the INSPIRE records were opened; the equations taken from that formalism were re-derived by the review, not checked against the papers.

- [H67] J. B. Hartle, Slowly rotating relativistic stars. I. Equations of structure, Astrophys. J. 150 (1967) 1005. https://doi.org/10.1086/149400
- [HT68] J. B. Hartle, K. S. Thorne, Slowly rotating relativistic stars. II. Models for neutron stars and supermassive stars, Astrophys. J. 153 (1968) 807. https://doi.org/10.1086/149707
- [BF] M. Bradley, G. Fodor, The quadrupole moment of slowly rotating fluid balls, Phys. Rev. D 79 (2009) 044018, arXiv:0812.1283, Eqs. (7)–(10), (14), (25)–(26). https://arxiv.org/abs/0812.1283
- [RV] B. Reina, R. Vera, Revisiting Hartle's model using perturbed matching theory to second order: amending the change in mass, Class. Quantum Grav. 32 (2015) 155008, arXiv:1412.7083, Eqs. (57), (77), (79), (96). https://arxiv.org/abs/1412.7083
- [MMR] J. Martín, A. Molina, E. Ruiz, Can rigidly rotating polytropes be sources of the Kerr metric?, Class. Quantum Grav. 25 (2008) 105019, arXiv:0709.1119. https://arxiv.org/abs/0709.1119
- [FK] R. Filter, A. Kleinwächter, On the multipole moments of a rigidly rotating fluid body, Annalen Phys. 18 (2009) 102, arXiv:0902.1859. https://arxiv.org/abs/0902.1859
- [UMS] M. Urbanec, J. C. Miller, Z. Stuchlík, Quadrupole moments of rotating neutron stars and strange stars, Mon. Not. R. Astron. Soc. 433 (2013) 1903, arXiv:1301.5925. https://arxiv.org/abs/1301.5925
- [YY13] K. Yagi, N. Yunes, I-Love-Q, Science 341 (2013) 365, arXiv:1302.4499. https://arxiv.org/abs/1302.4499
- [YY16] K. Yagi, N. Yunes, I-Love-Q relations: from compact stars to black holes, Class. Quantum Grav. 33 (2016) 095005, arXiv:1601.02171. https://arxiv.org/abs/1601.02171
- [Po] C. Posada, Slowly rotating supercompact Schwarzschild stars, Mon. Not. R. Astron. Soc. 468 (2017) 2128, arXiv:1612.05290. https://arxiv.org/abs/1612.05290
- [Pa] P. Pani, I-Love-Q relations for gravastars and the approach to the black-hole limit, Phys. Rev. D 92 (2015) 124030, arXiv:1506.06050. https://arxiv.org/abs/1506.06050
- [RR] M. Rutkowski, A. Rostworowski, Ultracompact rotating gravastars and the problem of matching with Kerr spacetime, Phys. Rev. D 104 (2021) 084041, arXiv:2009.12504. https://arxiv.org/abs/2009.12504
- [KS] P. Karageorgis, J. G. Stalker, Sharp bounds on 2m/r for static spherical objects, Class. Quantum Grav. 25 (2008) 195021, arXiv:0707.3632, Theorem 4.1. https://arxiv.org/abs/0707.3632

---

# Part II. The run's text, verbatim

Part II is copied from the run's `solution/solution.md` (4279 lines; not included): its headline paragraph (line 3) and its Appendix (lines 3986–4279), without lines 4155–4172. The only edits are these. Links to the run's scripts point to their copies in `verify/`. Two bracketed tags were added, after "section 3" and after the sentence on barotropic branches. One bracketed marker replaces the omitted lines, and two give the source line ranges. Everything else is unchanged, including the run's equation numbers, its wording ("independent" means a second implementation by the solver) and its claims. Where Part II says more than Part I, Part I is the claim.

> **[solution.md line 3, the run's headline paragraph.]**

**PC-000046 · Partial result.** A regular circular rigidly rotating branch from a spherical TOV star with positive nonincreasing density and $0\le p\le\rho$ cannot have a Kerr exterior at sufficiently small nonzero spin. At every background compactness in the theorem, the spin-quadratic invariant mass quadrupole exceeds the Kerr magnitude by more than two percent. [Statement, radial proof and exact coefficient bounds](#appendix-the-rigid-slow-rotation-quadrupole-obstruction)

> **[solution.md lines 3986–4279.]**

## Appendix. The rigid slow-rotation quadrupole obstruction

**Relativistic quadrupole theorem.** Let a finite-radius TOV star with a regular smooth center have positive, nonincreasing density and $0\le p\le\rho$. Use $G=c_{\rm light}=1$. Assume a regular, asymptotically flat circular slow-rotation expansion with nonzero rigid first-order angular velocity, governed in its second-order, spin-even degree-two sector by Hartle's rigid perfect-fluid equations. This includes a smooth rigidly rotating barotropic branch. [Not claimed: see Part I, hypothesis (H2).] Write $J=\epsilon J_1+o(\epsilon)$ and $M_2=\epsilon^2 Q_2+o(\epsilon^2)$ for angular momentum and the Geroch–Hansen mass quadrupole. If $M=m(R)$ is the background gravitational mass, then

$$
                              -M Q_2>J_1^2 .                    \tag{23}
$$

For an actual branch with the indicated moment expansions and $M(\epsilon)\to M$, this gives
$-M(\epsilon)M_2(\epsilon)-J(\epsilon)^2=\epsilon^2(-M Q_2-J_1^2)+o(\epsilon^2)>0$
for sufficiently small nonzero $\epsilon$. Kerr makes this expression zero identically. The statement is per branch and holds at every compactness allowed by the hypotheses. The proof allows any regular barotrope with the stated inequalities and any surface density. For a causal barotrope in the question, $p\le\rho$ follows by integrating $P'\le1$ from a surface density where $P=0$, and TOV hydrostatic balance with $P'\ge0$ gives the required density monotonicity. The spin expansion is the only perturbative approximation in this section.

### Radial system and the Kerr comparison functions

In this section use a dot for $r\,d/dr$ and introduce the dimensionless variables

$$
 c=m/r,\quad b=1-2c,\quad t=4\pi r^2\rho,\quad z=4\pi r^2p,\quad
 d=c+z,\quad Y=t+z,\quad j=\sqrt b/N .
$$

Thus $0\le z\le t\le3c$ by the matter hypotheses, $d>0$ for $r>0$, and the TOV equations give
$\dot c=t-c$, $\dot z=2z-Yd/b$, $\dot N/N=d/b$ and $\dot j/j=-Y/b$.
Choose the sense of rotation so the constant $\Omega>0$. Put $w=\Omega-\omega_u$, with $\omega_u$ as in section 3 [not included; see Part I, I.0], and

$$
 {\cal J}=r^4jw'/6,\qquad K={\cal J}^2/r^4,\qquad
 S_2=jw{\cal J}',\qquad S=6K+S_2,\qquad e=rw'/w .
$$

Here $\mathcal J(R)=J_1$. The first-order equation gives $\mathcal J'=(8\pi/3)r^4(\rho+p)w/(N\sqrt b)$. Its regular solution has $w>0$, $w'>0$ for $r>0$ in the fluid by the radial equation and normalization at infinity. In particular $S_2>0$. The first-order equation also gives

$$
 \dot e=(4+e)Y/b-e(e+3),\qquad
 \dot K=S_2e/3-4K,\qquad K/S_2=be^2/(24Y).                    \tag{24}
$$

Let $h=h_2$, $v=-(h_2+k_2)$ in Hartle's $k$ gauge. The lapse perturbation is $h_2 P_2$ and the angular metric perturbation is $2k_2P_2$ times the round metric. The interior second-order equations are

$$
 \begin{split}
 \dot h&=\gamma h+2v/d+(d/b)S+(S-12K)/(2d),\\
 \dot v&=2(d/b)h-(1+d/b)S,\qquad
 \gamma=-2d/b+(Y-2c)/d .
 \end{split}                                                     \tag{25}
$$

These equations follow by eliminating the radial metric perturbation $m_2=S-h$ from Bradley and Fodor's (8)–(10), using their (7). In particular their (8) gives $\dot v=(h-m_2)d/b-h-m_2$, and (10) becomes $2d(-\dot v-\dot h-m_2)-2h(c-t-b)+m_2-4k_2-5h-12K=0$. These two substitutions fix the signs in (25). Their comoving frame frequency can be replaced by $w$ in the squared source terms. Regularity gives $v=O(r^2)$ or better at the center. Darmois matching gives continuity of $h_2,k_2$ at $R$, including for finite surface density. In the perturbative matching formulas one sets $f_2=0$ on both sides in $k$ gauge. No continuity of the radial metric perturbation is assumed. [Bradley and Fodor, Eqs. (7)–(10), (14), (47)–(50)](https://arxiv.org/abs/0812.1283) · [Reina and Vera, Eqs. (77), (79)](https://arxiv.org/abs/1412.7083)

The asymptotically flat vacuum solution with Kerr quadrupole has $h=K(1+r/M)$ and $v=K$, with $\mathcal J=J_1$ there. Continue these *comparison functions* into the fluid using the enclosed mass, $h_*=(1+1/c)K$, $v_*=K$. At the surface $c=M/R$. These functions are used as a trial pair in (25). For $H=h-h_*$, $V=v-v_*$, equation (25) becomes

$$
 \dot H=\gamma H+2V/d+F_h,\qquad \dot V=2(d/b)H+F_v ,
$$

where direct differentiation using (24) gives

$$
 \begin{split}
 F_v &= (2z/c)K-S_2(1+d/b+e/3),\\
 F_h &=K\,\frac{Y(c^2+2c+z)+z[2c-(1+2c)z]}{c^2d}
             +S_2\left[\frac d b+\frac1{2d}-\frac{1+1/c}{3}e\right].
 \end{split}                                                     \tag{26}
$$

**Independent exterior identification.** Pull back the exact Boyer–Lindquist metric with $r_{\rm BL}=r+a^2(A+B P_2)$ and $\theta_{\rm BL}=\theta+a^2 C\sin\theta\cos\theta$, writing $b=1-2M/r$ in vacuum. The choices
$$
 A=-\frac{r+M}{3r^2},\qquad B=\frac{b(r+3M)}{3r^2},\qquad
 C=-\frac{1+2M/r}{2r^2}
$$
make the $r\theta$ component vanish through second order ($r^2 C'=3B/b$), give $g_{\phi\phi}=g_{\theta\theta}\sin^2\theta$, and remove the angular monopole perturbation. Projecting $-g_{tt}+g_{t\phi}^2/g_{\phi\phi}$ and $g_{\theta\theta}$ then gives $h_2/a^2=M(r+M)/r^4$ and $-(h_2+k_2)/a^2=M^2/r^4$. Here $h_2,k_2$ include the quadratic spin amplitude. Substitution of $a=J/M$ reproduces the two surface comparison data. Exact symbolic projection and projection of the unexpanded metric at two finite spins are both implemented. [Exact Kerr gauge check](verify/solution/check_kerr_gauge.py)

### Bounds supplied by the spherical background

First, the local Buchdahl inequality gives

$$
                 d<b+\sqrt b,\qquad c<4/9.                       \tag{27}
$$

For a direct proof, TOV gives $(\sqrt b\,N'/r)'=(N/\sqrt b)(m/r^3)'\le0$ because the mean density is nonincreasing. Integrating the resulting lower bound on $N'$ between $0$ and $r$ yields
$N(r)-N(0)\ge [\sqrt{b(r)}N'(r)/r]\int_0^r s/\sqrt{b(s)}\,ds$.
Monotone mean density also gives $m(s)/s\ge c(r)(s/r)^2$. The integral is at least $r^2/(1+\sqrt{b(r)})$. Using $N(0)>0$ and $rN'/N=d/b$ proves (27). In particular for $c\ge2/5$, $d<1/5+1/\sqrt5<2c$ and $z<c$.

Second, for $\alpha=12/5$, $e\le\alpha d/b$ throughout the fluid. Substitution of $u=\alpha d/b$ in the Riccati equation (24) gives

$$
 \dot u-(4+u)Y/b+u(u+3)
     =\frac{(\alpha-4)Y+2\alpha(d+z)}{b}
                   +\frac{\alpha(\alpha-2)d^2}{b^2}\ \ge 0 .
$$

Indeed $Y\le3c+z=3d-2z$. At a regular center $e=(4/5)Y+o(r^2)$ and $t=3c+o(r^2)$. The leading difference $u-e$ is $(8/5)z+o(r^2)>0$ near the center, since hydrostatic equilibrium with positive density and a free surface gives $p_c>0$. Scalar ODE comparison proves the estimate. Equations (24), (26), $z/Y\le1/2$, and $d/c\le4$ now give the strict sign

$$
 \frac{2zK}{c S_2}\le \frac{be^2}{24c}
 \le\frac{6}{25}\frac{d^2}{cb}\le\frac{24}{25}\frac d b,
 \qquad F_v<0 .
$$

### Signs in the inward comparison

Set $\kappa=b/(2d)$ and

$$
 L=2/d+\kappa\gamma-2\kappa^2d/b-\dot\kappa,\qquad
 G=F_h-\kappa F_v .
$$

For $L$, direct substitution gives
$2d^2L=4c^2-11cz-3z^2+6z+t(2-3c+z)$. Replacing $t$ by its lower bound $z$ gives $2d^2L\ge4c^2+(8-14c)z-2z^2$. For $c\le2/5$, use $z\le3c$ to get $2d^2L\ge4c^2+(8-20c)z\ge0$. For $c\ge2/5$, (27) gives $z\le c$, hence $2d^2L\ge4c^2+(8-16c)z>0$.

To see that $G>0$, (24) and (26) yield $G/S_2=A_0 e^2-B_0 e+C_1$, where

$$
 \begin{split}
 A_0&=\frac{b}{24c^2d}
     \left[c^2+2c+z+(1+2c)(c-z)\frac zY\right],\\
 B_0&=\frac{1+1/c-\kappa}{3},\qquad
 C_1=\frac d b+\frac1{2d}+\kappa(1+d/b)>0 .
 \end{split}                                                     \tag{28}
$$

For $0\le z\le c$ replace $z/Y$ in $A_0$ by zero. For $c\le z\le3c$ replace it by $1/2$. Each replacement gives a lower bound $\underline A$. In both cases $4\underline A C_1-B_0^2>0$. Here is an exact, short certificate that covers the entire parameter range, even at $c=4/9$. Write $c=4u/9$ and use $z=cv_0$ in the first range, $z=c(1+2v_0)$ in the second. In each case the polynomial $36cd^2(4\underline A C_1-B_0^2)$ on the unit square has bidegree $(3,3)$. Its tensor Bernstein coefficients, multiplied by 2187, are respectively

$$
 \begin{pmatrix}
 26244&30618&34992&39366\\
 18144&21114&23976&26730\\
 10188&12090&14256&17550\\
 1608&2138&3912&9522
 \end{pmatrix},\qquad
 \begin{pmatrix}
 39366&43740&48114&52488\\
 26730&27864&27918&26892\\
 17550&19764&22890&30384\\
 9522&13296&18950&27636
 \end{pmatrix}.
$$

Rows index $u$ and columns index $v_0$, starting at zero. The basis at index $i$ is $\binom3i x^i(1-x)^{3-i}$ in each variable, so positivity follows directly. All entries can be checked by expansion. Equivalently if $a_{mn}$ are power coefficients the Bernstein entry at $i,j$ is $\sum_{m\le i,n\le j}a_{mn}\binom im\binom jn/(\binom3m\binom3n)$. The two minimum unscaled entries are $536/729$ and $1058/243$. Since $C_1>0$, the positive discriminant margin proves the required strict positivity for every $e$. [Exact algebra and certificate](verify/solution/check_rigid.py)

### The contradiction at the regular center

Use inward time $\tau=-\log(r/R)$ and $X=-H+\kappa V$. The resulting equations are

$$
 \begin{split}
 X_\tau&=(-\gamma+2\kappa d/b)X+LV+G,\\
 V_\tau&=2(d/b)X-V-F_v .
 \end{split}                                                     \tag{29}
$$

The off-diagonal entries and both forcing terms in (29) are nonnegative. Nonnegative surface values of $X,V$ therefore remain nonnegative down to any $r>0$. This follows, for example, by integrating each equation with its diagonal integrating factor and iterating on finite inward intervals. Moreover

$$
              (e^\tau V)_\tau=e^\tau[2(d/b)X-F_v]>0 .
$$

A regular center requires $V/r\to0$, because $v=O(r^2)$ and $K=O(r^6)$ there. This contradicts the strict increase of $e^\tau V=RV/r$ from a nonnegative value. In particular the Kerr data $X=V=0$ at $R$ are impossible.

For the direction of the quadrupole inequality, normalize the asymptotically flat, decaying homogeneous vacuum perturbation by $h_D\sim r^{-3}$ and call its second component $v_D$. It has $h_D>0$, $v_D<0$ on $r>2M$. Indeed $v_D=-\int_r^\infty 2(\log N)'h_D\,dr$ where $h_D$ stays positive. A first zero of $h_D$ as one moves inwards would have $h_D'=2v_D/M<0$ there by (25), incompatible with positivity immediately to its right. In the exterior write the difference from the Kerr values as $\delta(h_D,v_D)$. In the invariant moment convention $\delta=-Q_2-J_1^2/M$. In detail, the coefficient of the $r^{-3}$ term in $h-h_{\rm Kerr}$ is $(16/5)M^5c_1$ in Bradley and Fodor's Eq. (14), and their Eq. (25) gives $Q_2=-J_1^2/M-(16/5)M^5c_1$. If $\delta\le0$, continuity gives $H\le0$, $V\ge0$, and hence $X\ge0$ on the material side at $R$. The contradiction in (29) proves $\delta>0$ and thus (23). [Bradley and Fodor, Eqs. (14), (25)–(26)](https://arxiv.org/abs/0812.1283)

### Machine-checked radial comparison

The standalone Lean theorem `HartleQuadrupole.RadialBranch.matched_quadrupole` proves $J_1^2<-M Q_2$ from the TOV, frame-dragging and Hartle radial systems (24)–(25), their regular central behavior and their explicit Schwarzschild surface values. It allows $S_2$ and $\rho$ to vanish at the surface. In the record the independent variable is $\tau=-\log(r/R)$. Its central limits are $c\to0$, $z/c\to w_c=3p_c/\rho_c>0$, $e/c\to(4/5)(3+w_c)$, and $e^\tau(v-K)\to0$. These follow from the regular center expansions above. The assumption $0\le z\le t\le3c$ expresses $0\le p\le\rho$ and the local bound by the mean density. The two exterior integrals in the statement are the explicit functions following (30a). The reduction of the spacetime equations to this radial system and its identification with the invariant quadrupole are the physical inputs to the formalization. The stronger numerical gap (30c) uses a separate integer certificate. [Lean theorem and all radial hypotheses](verify/lean/HartleQuadrupole.lean) · [Four-dimensional curvature check](verify/solution/check_ricci2.py) · [Exact Kerr surface values](verify/solution/check_kerr_gauge.py)

There is a short independent way to prove the local compactness inequality used in the comparison. Set $B=b+\sqrt b$, $D=B-d$. Direct use of $\dot c=t-c$ and $\dot z=2z-Yd/b$ gives $\dot D=2(3c-t)+[2-(Y+B)/b]D$. The regular central limit of $D$ is 2 and the inhomogeneous term is nonnegative. A positive integrating factor on each compact radial interval gives $D>0$. The Lean proof uses the same scalar comparison for $12d/(5b)-e$. To verify the vector comparison (29), on each compact interval choose $K_0$ greater than both row sums of the coefficient matrix. A negative minimum of the two components weighted by $e^{-K_0\tau}$ would have strictly positive derivative in its minimizing component, contradicting its left derivative at that minimum. This treats zero initial derivatives without an extra matter assumption.

> **[Omitted here: solution.md lines 4155–4172, the subsection "A computable lower bound on the excess quadrupole" with its equation (30). It is not needed for the theorem, was not audited, and is not claimed. The labels (30a)–(30e) below are the run's own.]**

### An equation-of-state-independent quadrupole gap

Set $C=\max_{0<r\le R}m(r)/r$, a local compactness maximum which can be attained inside the star. Under the hypotheses of (23) there is the stronger bound
$$
       \boxed{\displaystyle
       \frac{-M Q_2}{J_1^2}>1+\frac{2(1-2C)^2}{25C}>
       \frac{451}{450}.}                                           \tag{30a}
$$
It gives a single positive separation for the full class, including sequences whose EOS, central pressure and surface density vary. As $C\to0$ it also grows as $1/C$. The last inequality follows from $C<4/9$ and the strict decrease of $(1-2C)^2/C$ on $(0,1/2)$. The proportionality constant is a proved lower bound. Its optimal value is unknown.

**Vacuum comparison.** For $n=1,2$ put
$$
 I_n(c)=30\int_0^1 \frac{x^2(1-x)^2}{(1-2cx)^n}\,dx,\qquad
 A=I_1/b,\qquad T=-I_2/(2b).
$$
The decaying homogeneous vacuum fields used above are $h_D=r^{-3}A(c)$ and $v_D=r^{-3}cT(c)$ with $c=M/r$. Indeed $I_2=I_1+cI_1'$, and $cbI_1''+(6-10c)I_1'-6I_1=0$. For the differential equation, expand the integral in $2c$. Its moments are $\mu_n=60/[(n+3)(n+4)(n+5)]$ with $(n+6)\mu_{n+1}=(n+3)\mu_n$. The two identities imply
$$
 cA'=(-1+2c/b)A-2T,\qquad cT'=-4T-2A/b .
$$
These are the homogeneous equations (25) in vacuum, with $A(0)=1$. The integral gives $h_D>0$, $v_D<0$ directly.

In the material define new trial fields using **one fixed constant** $\eta=2(1-2C)^2/(25C)$ throughout the star:
$$
 h_\eta=h_*+\eta K A(c)/c,\qquad v_\eta=v_*+\eta K T(c).
$$
At the surface the added pair is $\eta (J_1^2/M)(h_D,v_D)$. If the actual excess $\delta=-Q_2-J_1^2/M$ were at most $\eta J_1^2/M$, the data for (29) relative to this trial pair would still have $X,V\ge0$. The homogeneous coefficients in (29) are unchanged. We verify below that its two source terms $G_\eta$ and $-F_{v,\eta}$ are strictly positive. At the center $v_\eta=O(r^6)$ since $T$ is bounded there, giving the same contradiction $V/r\to0$ as for (29).

**Uniform source certificate.** Write $s=d/c$, $\beta=z/Y$ and $q=be/d$. Their permitted ranges are $1\le s\le4$, $0\le\beta\le1/2$, $0\le q\le12/5$, $cs<b+\sqrt b$. Both sources are affine in the fixed trial coefficient. They are positive at zero by (26)–(28). For each local $c>0$ it suffices to test the endpoint $\eta_c=\alpha b^2/c$, $\alpha=2/25$, because $0<\eta\le\eta_c$. This is a test of the sources evaluated with a constant trial coefficient at that point.

To obtain them directly, set $D=A/c$ and let $B_h,B_v$ be the residuals of the additional pair $(KD,KT)$ alone in the right sides of (25) minus its differentiated values. Subtracting the vacuum equations yields
$$
\begin{split}
 B_h&=K\{[ (Y+2z)/d-2z/b]D-2zT/(dc)-tD'\}-S_2eD/3,\\
 B_v&=K[2zD/b-tT']-S_2eT/3.
\end{split}
$$
Here the primes on $D,T$ denote $c$ derivatives. Thus $G_\eta=G+\eta(B_h-\kappa B_v)$ and $F_{v,\eta}=F_v+\eta B_v$. At $\eta_c$, clearing positive factors gives polynomials
$$
 24bsc\, G_{\eta_c}/S_2=g_2 q^2+g_1q+g_0,\qquad
 -12b\,F_{v,\eta_c}/S_2=d_2 q^2+d_1q+d_0 ,
$$
where
$$
\begin{split}
g_2={}&s^2\big\{c[c+1+s+(1+2c)(2-s)\beta]\\
 &+\alpha[(2b\beta+2bs(1-\beta)-2cs)I_1+
              (b(b+2c\beta)-bs(1-\beta))I_2]\big\},\\
g_1={}&-8cs^2(c+1)+4cbs-\alpha(8bs^2 I_1+2b^2s I_2),\\
g_0={}&24c^2s^2+12b(1+b)+12cbs,\\
d_2={}&-s^2[c\beta+\alpha(I_1-b(1-\beta)I_2)],\\
d_1={}&4cs-2\alpha bs I_2,\qquad d_0=12b+12cs .
\end{split}                                                        \tag{30b}
$$

Here is a finite integer-arithmetic verification of strict positivity in (30b). Start with $[0,4/9]\times[1,4]$ in $(c,s)$ and round its endpoints out to multiples of $2^{-48}$. Use outward rounding to that lattice after each interval operation. For each box discard it only if the lower endpoint $l$ of $cs-b$ is positive and $l^2>\sup b$. Evaluate $I_1,I_2$ by Horner's rule in $2c$ through degree 60 with coefficients $\mu_n,(n+1)\mu_n$. Before the 61 Horner steps, enclose the two tails by $[0,\mu_{61}/(1-2c)]$ and $[0,62\mu_{61}/(1-2c)]$, respectively, using the upper endpoints. Both coefficient sequences are nonincreasing. At $\beta=0,1/2$ evaluate (30b), and take the lower endpoint of each coefficient. Because $q\ge0$, each such lower quadratic bounds its polynomial from below. Minimize it on $[0,12/5]$ by testing the endpoints and its vertex when it is convex with an interior vertex. Round the minimum down. If all four resulting lower bounds are positive, accept the box. Affinity in $\beta$ covers the intervening values. Otherwise bisect the side having the greater fraction of its initial width, choosing $c$ on a tie and rounding the common midpoint down.

The procedure terminates at depth 26, with 2306 accepted boxes and 315 discarded boxes. The smallest certified lower endpoints for the two polynomials are respectively $4935613988/2^{48}$ and $1217380177935509/2^{48}$. The script also derives (30b) independently by symbolic differentiation of the trial fields, and compares the vacuum integral with the logarithmic Schwarzschild solution at three compactnesses. This proves (30a). [Complete integer certificate and independent mode check](verify/solution/check_uniform_gap.py)

### A stronger gap from the local pressure profile

Under the same hypotheses as (23), the rigid-rotation bound improves to
$$
 \boxed{\quad \frac{-M Q_2}{J_1^2}>
 1+\frac{9(1+C)(1-2C)^2}{50C}>\frac{51}{50},\qquad
 C=\max_{0<r\le R}\frac{m(r)}r .\quad}                         \tag{30c}
$$
This applies to positive or vanishing surface density throughout the allowed compactness range. The two-percent statement follows from the more precise local pressure restriction below. At $C=1/4$ the compactness-dependent lower bound is $49/40$. Kerr has $-M Q_2/J_1^2=1$.

**A hydrostatic comparison.** Write $c=m/r$, $z=4\pi r^2p$, $t=4\pi r^2\rho$, $b=1-2c$ as in (24). Regularity, density monotonicity and the dominant bound give $0\le z\le t\le3c$. TOV has $\dot c=t-c$, $\dot z=2z-(t+z)(c+z)/b$. Define
$$
 Z(c)=3c-\tfrac{24}{5}c^2-\tfrac{96}{25}c^3-\tfrac{128}{25}c^4,
 \quad H(c,z)=\frac{3(c+z)}{(3c+z)\sqrt b},\quad H_* =\frac{93\sqrt2}{56}.
$$
The following bounds hold at every material radius, including when $c(r)$ has several local extrema:
$$
 z\le Z(c)\ \ (0<c\le1/4),\qquad H(c,z)\le H_*\ \ (c\ge1/4),
 \qquad C\le C_*:=\frac{7081}{17298}.                           \tag{30d}
$$
On $z=Z(c)$ the coefficient of $t$ in $\dot z-Z'\dot c$ is negative for $0<c\le1/4$, since $bZ'+c+Z=b(75-140c-208c^2-448c^3)/25>0$. Substitution of $t=z=Z$ gives
$$
 b(\dot z-Z'\dot c)=-\frac{2048}{625}\,c^5 b(24c^2+26c+31)<0.
$$
This is an inward-pointing barrier for outward stellar integration. To cover the center even when $p_c=\rho_c$, put $D=z-Z(c)$. For $D\ge0$ sufficiently close to the center the right-hand side is bounded above by its $t=z$ value. That expression is $2z-2z(c+z)/b-Z'(z-c)$ and its $z$ derivative tends to $-1$. Its barrier value is negative, so $\dot D_+\le-D_+/2$ near the center. As $D_+\to0$ there, $D_+=0$ on the initial interval.

For $c\ge1/4$ differentiate the second barrier directly:
$$
 \dot H=\frac{3(3c-t)}{(3c+z)^2\sqrt b}\left(2z-\frac{(c+z)^2}{b}\right)\le0.
$$
Indeed $2zb-(c+z)^2$ is a concave quadratic in $z$ with discriminant $4b(b-2c)\le0$. At $c=1/4$, $Z=37/100$ and $H(1/4,Z)=H_*$. Since $H$ increases strictly with $z$, the two barriers agree there as bounds on $z$. The combined upper graph is continuous and piecewise smooth. On every closed radial interval away from the center the positive part of $z$ minus that graph has outward derivative at most a bounded multiple of itself, almost everywhere, by the displayed inequalities and local Lipschitz continuity. This also handles repeated crossings of $1/4$ or an interval with $c=1/4$. Finally $H(c,z)\ge1/\sqrt b$ for $z\ge0$, giving $C\le(1-H_*^{-2})/2=C_*$. Karageorgis and Stalker also use plane curves for static isotropic matter with dominant energy, without the density-monotonicity hypothesis used in (30d). [Static compactness bounds, Theorem 4.1](https://arxiv.org/abs/0707.3632)

**The inward quadrupole comparison.** Use the same trial pair $(h_\eta,v_\eta)$ as for (30a), now with the fixed coefficient $\eta=9(1+C)(1-2C)^2/(50C)$. In (29) use $\widehat\kappa=(b/2+c/5)/d=\kappa+c/(5d)$, with $d=c+z$. The coefficient coupling $V$ into $X_\tau$ is $\widehat L=2/d+\widehat\kappa\gamma-2\widehat\kappa^2 d/b-\dot{\widehat\kappa}$. Its numerator is
$$
 \begin{split}
 50bd^2\widehat L&=P_z+(t-z)P_t,\\
 P_z&=12c^2(5-12c)+z(576c^2-720c+200)+z^2(80c-60),\\
 P_t&=5[24c^2-33c+10+z(3-8c)].
 \end{split}                                                     \tag{30e}
$$
For $c\le1/4$, $P_z$ is concave and $P_t$ is affine in $z\in[0,3c]$. The two endpoint values of $P_z$ are $12c^2(5-12c)$ and $24c(5-6c)(5-16c)$. Those of $P_t$ are $5(24c^2-33c+10)$ and $10(5-12c)$. All are positive for $0<c\le1/4$. At larger $c$ the rational checks below use (30d).

The material source terms are affine in $\eta$. At zero their signs follow from (26)–(28), since the change in $\kappa$ adds the positive term $c(-F_v)/(5d)$ to $G$. At a local $c>0$ it suffices to verify positivity at $\eta_c=9(1+c)b^2/(50c)$, because this expression decreases in $c$ and $\eta\le\eta_c$. Use (30b) with $\alpha=9(1+c)/50$. Write $g(q),d_0(q)$ for its two quadratic polynomials, with $d_0(q)$ denoting the full second polynomial in this paragraph. For the new cone the two cleared sources are $g(q)+(2c/5)d_0(q)$ and $d_0(q)$. This follows by adding $c(-F_{v,\eta_c})/(5d)$ before clearing the positive factors. At fixed $(c,s=d/c)$ the range of $\beta=z/(t+z)$ satisfies $(s-1)/(s+2)\le\beta\le1/2$ by $z\le t\le3c$.

For the rational check use the dyadic enclosures of $I_1,I_2$ and the exact quadratic minimum test described after (30b). Start with $[0,1/4]\times[1,4]$ and $[1/4,C_*]\times[1,4]$ in $(c,s)$, rounding the endpoints out to the $2^{-48}$ lattice. In the first rectangle discard a box only when $s>4-24c/5-96c^2/25-128c^3/25$ throughout it. In the second discard it only when $1568s^2>961b(s+2)^2$ throughout it. These are the two pressure exclusions (30d). Test both $\beta$ endpoints with intervals, minimize in $0\le q\le12/5$, and in the second rectangle also check $P_z,P_t>0$ by interval evaluation. Bisect a failing box on its longest side relative to the width of its own initial rectangle. There are 6057 accepted boxes and 1670 pressure exclusions, with maximum bisection depth 20. The smallest accepted lower endpoints in the order of the two forces and then $P_z,P_t$ are $(2846959160,365392321609,49417836212174,711551021741460)/2^{48}$. The calculation has strict rational margins. [Exact checker](verify/solution/check_uniform_gap.py)

If the exterior excess were at most $\eta J_1^2/M$, the surface would give $X,V\ge0$ for this trial pair. The inward system preserves both signs since $\widehat L\ge0$. The $V$ diagonal is now $-2\widehat\kappa d/b=-1-2c/(5b)$. Its integrating factor is $\exp[\int_0^\tau(1+2c/(5b))\,du]$, asymptotic to a positive constant times $e^\tau$ because $c=O(r^2)$ at the regular center. Its product with $V$ has strictly positive derivative and starts nonnegative, contradicting $V/r\to0$. This proves the first inequality of (30c). Substituting $C_*$ in its decreasing excess gives $29969397248/1471376745225>1/50$. No stability assumption on the spherical background enters this estimate.

For a numerical test with three crossings of $c=1/4$, use units in which the input density and pressure include $4\pi$. The causal law is $\rho=p+10^{-5}+(1-10^{-5})v/(1+v)$, $v=(p/(5\times10^{-5}))^{16}$, with $p_c=5$. Independent integrations in log radius and log pressure give $M/R=0.2631891530$, $C=0.3637344398$ and $-M Q_2/J_1^2=2.788393101$. Equation (30c) gives $1.050124505$ on this background. The largest relative discrepancy in the radius, compactnesses, three crossing radii and two quadrupole calculations was below $10^{-10}$. These values test the comparison on a dense core with an extended envelope. [Inputs and independent equations](verify/solution/check_pressure_gap.py)
