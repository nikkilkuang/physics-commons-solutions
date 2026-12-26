# PC-4671: No supersymmetric AdS₅ black lens with the three-rod L(q,1) rod structure of Lucietti–Ntokos–Ovchinnikov, for every q ≥ 2 and every rod length, without assuming a separable base

# Part I. Statements, status of each step, limits, related work, checks

> **What is claimed.** One theorem, stated in full in §I.1. Work in 5D minimal gauged supergravity. Take the three-rod toric diagram P = {x₁ ≥ 0, x₂ ≥ 0, x₁ + q x₂ ≥ a} of Lucietti–Ntokos–Ovchinnikov (LNO), with an L(q,1) horizon at the corner (0, a/q) and a regular nut at (a, 0). For any integer q ≥ 2 and any a > 0 there is no regular, causal, supersymmetric exterior with V timelike and a standard global AdS₅ end on this diagram. The hypotheses are (H1)–(H6) of §I.1.
> - **Main version.** The horizon remainder is real-analytic at the horizon corner (H4). In this version the corner steps are exact computer algebra. The global steps are written out in full in Part II.
> - **C^∞ extension.** The same holds for a C^∞ remainder, which is the hypothesis of LNO's (80) and of the task. This extension rests on the corner unique-continuation argument (23)–(29), which is **argued, not independently verified**.
> - **q = 2** depends on the scaled spinor inequality (91). It is **new**, the run's own. q ≥ 3 uses the energy inequality ℓE ≥ |J_i|, which the run proves by two arguments of its own, (19) and (56) (§I.2).
>
> The run's own statements are reproduced verbatim in Part II: the theorem at `solution.md` line 5 and again at line 738, the proof outline at lines 19–30, and the proofs at the lines listed in §I.0.
>
> **What is not claimed** (names only, §I.5):
> - the two-sphere diagram x₁ + x₂ ≥ a, which remains open. This includes the run's bound on its rod length and the bound for the mixed-order (1,2) double horizon;
> - all other rod diagrams;
> - the run's side results, for example the Hawking-mass drop, the Dirac index, the IIB-uplift Chern number, the "order ≥ 519" lens and the 30 surviving lens data;
> - the run's floating-point stress tests, which are numerical evidence only.

**Claim type: partial result.** The task asks whether *any* admissible rod configuration admits a lens or multi-horizon exterior. This submission settles one of its two named examples, negatively.

**The proofs are AI-generated and have not been refereed.** They were written by GPT-6.2 Astra in a single autonomous 24-hour run in the Codex CLI. No human has read them.

Part I was written for this submission by the preparing agent (Claude Opus 5.5 in Claude Code). It follows the deep review of the run, written by a separate Claude review agent. Part II copies the run's write-up verbatim (see its header). The notation is the run's.

## I.0 Proof map and the status of each step

**Notation (the run's).**
- At the horizon, y₁ = x₁ and y₂ = x₁ + q x₂ − a are the incident facet functions. α = A², β = B² are LNO's near-horizon parameters.
- In the equal case α = β = k, put b = 1/k − 1, G = b(b+6) and d = 2b² + 4b³/9.
- The charges are normalized as Q′, L′₁, L′₂ and M′ = 16πG₅E/(√3 S), with S = π²ℓ²/(3√3) (`solution.md` L23).

**Route.**
1. The corner expansion of the eighth-order equation (2) forces equal parameters α = β = k and an odd resonance of the corner operator. This gives k ≥ k_o, where 0.287854226376 < k_o < 0.287854226377, and hence b < 5/2.
2. Stokes identities on the horizon and the finite rod fix the charges: Q′ = G/q − 2q, L′₂ = 2G/(3q) − 4q/9 and L′₁ = −4q²/9 − d/q.
3. Supersymmetry at the round end gives M′ = 2Q′ − L′₁ − L′₂ (18).
4. The energy inequality ℓE ≥ |J_i| then gives G ≥ 8q²/3 (20). Since G < G(5/2) = 85/4 < 24, this excludes q ≥ 3.
5. For q = 2, the scaled spinor inequality (91) requires 90F_{4/5} = (b − 4)(4b² + 25b + 46) ≥ 0 (91a), and in fact b > 4. This contradicts b < 5/2.

Line numbers below refer to the run's `solution.md`. Part II reproduces each of them with its source lines.

| # | Step | Where (Part II) | Computation (in `verify/`) | Status |
|---|---|---|---|---|
| 1 | Toric master equation (2) | L66–83 | review `s1` | proved; independently verified (exact rational jets of a random non-symmetric potential, against a direct 4D Riemannian computation) |
| 2 | The radial family (3) solves (2) | L85–100 | `indicial.py`; review `s2 a` | verified exactly |
| 3 | Unequal parameters α ≠ β: the corner Taylor series is that of (3), via (4)–(5) | L102–159 | `indicial.py`; review `s2 c` | proved, exact algebra. This is also #6431's Class I result (§I.8) |
| 4 | Equal parameters: the eigenvalues (6) | L161–173 | `indicial.py`; review `s2 b` (63 cases, 2 ≤ m ≤ 10, 0 ≤ l ≤ m) | verified exactly |
| 5 | Nonlinear degree condition (7)–(8): no top-degree term at any order | L175–220 | `resonance.py`; review `s3`, `s3b` | computer-assisted, exact; independently reproduced with a different algorithm (Res_k = 13824 (m+1)² P20(m), P20 irreducible of degree 20, P20(0..6) mod 7 = (5,1,3,1,3,3,3); no common root for 2 ≤ m ≤ 60) |
| 6 | Reflection and the third rod: an odd resonance is needed, (9) | L222–234 | (none) | proved; the geometry was checked by the review |
| 7 | Least odd resonance k_o, mode (m,l) = (4,3); b < 2.474 < 5/2 | L236–250 | `resonance.py`; review `s4` | exact rational bisection and sign changes; the n ≥ 4 positivity argument was checked by hand by the review |
| 8 | Collar reconstruction (10)–(11) and the canonical spin-c bundle (L316) | L252–289, L316 | (the run's `reconstruction_check.py` is not included) | the run's derivation from LNO and Gauntlett–Gutowski; read by the review, not re-derived |
| 9 | Interior real-analyticity | L320–335 | (none) | proved by the run's own analytic implicit-function argument; no external theorem is cited |
| 10 | **C^∞ only:** unique continuation from the jet, (23)–(29) | L337–437, L471–475, L486–501 | `corner_check.py`, `characteristic_jet.py`; review `s5`, `s6` | **argued in detail, not independently verified** (see below) |
| 11 | Charges from horizon and rod data, (14)–(17), and their evaluation (15) | L521–595 | `global_charges.py`, `lens_horizon_flux.py`; review `s4` | proved by the run with computer checks. The review checked the algebra and the reference charges. The rod (Stokes) term of (15) and the M⁻¹ transport were not derived independently |
| 12 | BPS relation (18) and its normalization | L597–612 | `energy_check.py`; review `s4` | standard; the normalization was re-checked on the reference solution |
| 13 | ℓE ≥ \|J_i\|, hence (20) G ≥ 8q²/3, hence q ≥ 3 is excluded | (19): L614–650; (56): L710–734; (20): L656–670 | `energy_check.py`, `charged_bound_core.py`; review `s4` | the run's own argument, by two independent routes; not a citable theorem (§I.2) |
| 14 | q = 2: the scaled spinor inequality (91)–(93), and (91a) | L738–792 | `mixed_energy_core.py`, `lens_horizon_flux.py`; review `s4` | **new**; a complete argument in the run. The review checked the matrix (92), the square identity behind (93) and the reduction (91a) |
| 15 | Ordinary spin structure for even q | L654 | (none) | standard toric criterion |
| 16 | The stationary slice: spacelike, maximal (tr K = 0), complete | L629–640, L719 | (none) | argued; plausible; not re-derived by the review |

**What was and was not checked in step 10.** The review reproduced the following exactly, from its own linearization of (2):
- the full unequal cone operator table (L426–437, the cone part of the four-units structure (24); `s5`);
- the equal-cone band symbol used in (26) (`s6`).

The run's `corner_check.py` and `characteristic_jet.py` check further exact identities of (24)–(26). The following were not checked by anyone other than the solver:
- the variable-coefficient part of (24);
- the compactness and limit argument (26)–(27);
- the absorption and iteration (28)–(29).

In the main version none of step 10 is needed: for a real-analytic remainder, equality of the corner Taylor series already gives equality on a collar (`solution.md` L30).

**Points for expert checking.**
1. The rod (Stokes) term of (15) and the M⁻¹ transport (L544–577). A sign error here would invalidate the theorem. Two computer routes of the run agree: polygon tests in `global_charges.py`, and an independent horizon-section Hodge calculation in `lens_horizon_flux.py`.
2. The scaled spinor inequality (91) and the matrix (92) (L740–777). q = 2 depends on it alone.
3. The density argument for the Witten operator on the slice with cylindrical horizon ends (L732–734). It is used by (56) and, through L773, by (91).
4. For the C^∞ extension only: the four-units structure (24) and the uniform large-weight estimate (26) with its limit (27) (L341–437).

## I.1 The claimed theorem

**Theorem (three-rod lens no-go).** Work in 5D minimal gauged supergravity with AdS radius ℓ. Suppose that a stationary solution has all of the following properties.
- (H1) It is supersymmetric, its Killing vector V is timelike on the whole exterior (no evanescent ergosurface), and it has an ℝ×U(1)² isometry with V among the generators.
- (H2) The orbit space of the Kähler base is covered by one global symplectic chart and equals P = {x₁ ≥ 0, x₂ ≥ 0, x₁ + q x₂ ≥ a}, with integer q ≥ 2 and a > 0.
- (H3) The rods are as follows.
  - x₁ = 0 and x₂ = 0 are regular semi-infinite axes with normals (1,0) and (0,1).
  - The finite rod x₁ + q x₂ = a is a regular axis with normal (1,q).
  - The corner (a,0) is a regular nut.
  - The corner (0,a/q) is a smooth degenerate horizon with compact cross-section, of topology L(q,1).
- (H4) The symplectic potential has LNO's form (80). Its remainder g̃ is smooth at all axes and at the nut, and real-analytic in the moment coordinates at the horizon corner.
- (H5) The exterior is regular and causal (no closed timelike curves) up to the horizon.
- (H6) The end is standard global AdS₅: normalizable Fefferman–Graham falloff, a round Einstein-cylinder boundary, and a smooth real boundary gauge field. Supersymmetry forces that field to be flat (`solution.md` L523–527).

Then no such solution exists.

*Status:* a computer-assisted proof whose computer steps are all exact. Its global steps are the run's own analytic arguments, written out in full in Part II:
- the flux identities (14)–(17);
- the energy inequality ℓE ≥ |J_i| for q ≥ 3;
- the new inequality (91) for q = 2.

A review agent found no error in them. No human expert has checked them.

**Extension (C^∞ remainder; argued, not independently verified).** The same conclusion holds when g̃ is only C^∞ at the horizon corner. This is the hypothesis of LNO's (80) and of the task. The extension uses, in addition, the unique-continuation argument (23)–(29) (step 10 of §I.0).

**Remarks.**
- No separability of the base, no Killing–Yano form and no SU(2) symmetry is assumed. The conclusion holds for every rod length a > 0, because the charges in step 2 of the route depend only on the horizon data and the rods.
- The margins of the final inequalities are large:
  - for q ≥ 3, G < 85/4 against G ≥ 24;
  - for q = 2, b < 2.474 against b > 4.

  As a floating-point illustration (review `s4`), on 0 < b ≤ 5/2 the defect in (91) with c = 1/2 is at most −2.86 (grid maximum −2.868), and (91) with c = 1/2 excludes every b below about 5.858.
- The run's own theorem statements (`solution.md` L5 and L738) assume "the prescribed smooth remainder in the affine moments". The claimed versions are the two above. L738 also asserts results for two-horizon diagrams and for other single-lens diagrams, which are not claimed (§I.5).

## I.2 Energy inputs per q

Besides the flux identities (14)–(17) and the BPS relation (18), the global step needs one energy inequality. Which one depends on q.

**q ≥ 3, odd or even.** The component ℓE ≥ −J₁ of ℓE ≥ |J_i| gives (20), G ≥ 8q²/3 (L656–662). This excludes q ≥ 3, since G < 85/4 < 24 ≤ 8q²/3. The run proves ℓE ≥ |J_i| twice, by two arguments of its own. Neither needs a spin structure.
- **(19)** (L614–650). The vacuum-subtracted energy is positive in every conformal frame of the boundary. This comes from boundary time delay, using the mass-positivity argument of Page–Surya–Woolgar [PSW] and a weak form of Gao–Wald's time-delay theorem [GW], in which the null generic condition is replaced by a measure-zero argument (L650). Two commuting conformal boosts then give ℓE ≥ |J_i|.
  - The review re-derived the boost algebra.
  - Its remaining concern is that [PSW] is a physics-level argument. Applying it to the boosted generator, under which the state is not stationary, needs conservation of that charge (no boundary flux), which the run states only briefly.
- **(56)** (L710–734). A Witten–Nester argument on the complete maximal stationary slice, on the canonical spin-c bundle (L316). This bundle exists for every q, including odd q, where the slice is not spin.
  - It uses Rallabhandi's local Lichnerowicz identity [R, (2.10)] and his round-end computation [R, Cor. 5.2.1, Eq. (5.43)].
  - It replaces his global hypothesis (below) by the density argument of L732–734. That argument needs neither a solution of the Dirac equation nor finite total matter energy.

**q = 2.** (20) does not exclude q = 2, since 8q²/3 < 85/4 there. The run excludes q = 2 with (91) at c = 1/2 (L738–777), in the form (91a) (L779–792).
- With t = 4/5 < √3/2, the expression 90F_{4/5} = (b − 4)(4b² + 25b + 46) must be nonnegative. Since dF_t/dt = −2(b+1)²(b+4)/9 < 0, in fact b > 4 is needed. This contradicts b < 5/2.
- (91) is **new**. It uses only the ordinary spin structure, which exists for even q (L654). With v = 0 it uses neither a gauge potential nor spin-c.
- The review notes that (91) is an instance of Rallabhandi's Lichnerowicz identity with a deformed connection, and that its pointwise positivity is an exact identity (93), which it re-checked.
- The proof of (91) re-uses the slice and the density argument of (56) (L773), but not the inequality (56).

So, among the energy inequalities, q = 2 depends on (91) alone. It does not use (19) or (56). For even q ≥ 4 the slice is also spin and (91) is available as well, but (20) already suffices.

**Why the published theorems are not cited for these steps.**
- **Chruściel–Maerten–Tod** [CMT, Thms 2.1 and 3.1] give the stronger ℓE ≥ |J₁| + |J₂|. They assume two things: a spin structure that extends to the interior, and finite total matter energy, ρ ∈ L¹(S). Neither holds here in general:
  - odd q is not spin;
  - on the stationary slice used by (56) and (91), which has a cylindrical end at the degenerate horizon, the Maxwell energy density tends to a nonzero constant over infinite volume, so ρ ∉ L¹ (review).

  In the manuscript, CMT is applied at L652 (omitted from Part II), on a different, horizon-penetrating slice. That use serves only the spin bound (21), which the theorem does not use. CMT is therefore not cited for any step that is used.
- **Rallabhandi** [R] proves the BPS inequalities of 5D minimal gauged supergravity "provided the Maxwell field is exact" (abstract). Here (33) gives F a nonzero period on the two-cycle of the finite rod with normal (1,q), so F is not exact (`horizon_germs.md` L143–148, copied in Part II). The run therefore uses only [R]'s local identity and end computation, and supplies the global step itself (L732–734).

ℓE ≥ |J_i| and (91) are therefore not citable theorems for this slice. They are the run's arguments, built from cited ingredients. That is why they are on the list of points for expert checking (§I.0).

## I.3 What Part II contains

Part II reproduces 14 excerpts of the run's `solution.md` and one excerpt of its note `horizon_germs.md` (the magnetic periods (33) and the homology statement that follows). Each excerpt is preceded by a source line that gives the file and line range. Part II was built by a script from the run's files. The editorial changes are listed in its header:
- omitted ranges are marked;
- references to material outside the package are tagged " [not included]";
- links to the run's scripts point to their byte-identical copies in `verify/solution/`;
- links to files that are not in the package are unlinked.

Some passages of Part II mention results that are not claimed:
- L7, L9 and L32 are omitted. They state weaker-hypothesis versions and the single-lens classification.
- The second half of the theorem at L738 asserts results for two-horizon and other single-lens diagrams.
- L656–670 contain the spin bound (21) and its consequence for q = 2. They rest on CMT at the omitted L652. The theorem uses (20) from that passage, not (21).
- L30 states the bound k < 0.145850032655 for an ordinarily smooth equal-parameter q = 2 horizon, and L717 mentions a two-sphere result (57).

None of these is claimed (§I.5).

## I.4 The computer-assisted steps and their arithmetic

All computations on the path of the theorem are exact: sympy rationals and polynomials, exact resultants, and exact rational bisection for k_o, confirmed by exact sign changes of the cubic 23 − 135k + 213k² − 75k³ (positive at k = 2/7, where it equals 23/343). No floating point enters a proof step.

| Step | Program | Arithmetic |
|---|---|---|
| (2) against geometry | review `s1_master_eq_vs_geometry.py` | exact rational jets |
| (3), (5), (6) | `indicial.py`; review `s2_corner_operator.py` (`a`, `b 10`, `c`) | sympy, exact |
| (7)–(8), k_o | `resonance.py`; review `s3_degree_certificate.py`, `s3b_resultant.py`, `s4_charges_energy.py` | sympy; exact resultant and factorization; exact rational bisection |
| (14)–(17) | `global_charges.py`, `lens_horizon_flux.py`; review `s4` | sympy, exact |
| (18), (19) boost algebra, (20) | `energy_check.py`; review `s4` | sympy, exact |
| (56) Clifford matrices | `charged_bound_core.py` (calls `charged_bound.clifford_checks()`) | explicit Clifford matrices, exact |
| (92)–(93), (91a) | `mixed_energy_core.py` (calls three functions of `mixed_energy.py`), `lens_horizon_flux.py`; review `s4` | explicit Clifford matrices and exact algebra. One point-jet test is floating-point, with a largest matrix error asserted below 2e-12 |
| (24)–(26), C^∞ only | `corner_check.py`, `characteristic_jet.py`; review `s5_cone_units.py`, `s6_equal_cone_limit.py` | sympy, exact rational brackets. Two phase comparisons in `corner_check.py` agree within 2e-11 in floating point; they concern the omitted (27a) and are numerical evidence only |

The review's grid evaluation of the (91) margin (§I.1) is floating-point. It only illustrates a margin that is proved exactly by the factorization (91a).

The run also has floating-point and singular-value "stress tests" of (26). They are in `cone_stress.py`, `unequal_collision.py`, `polar_flat.py` and `polar_weights.py`, at `solution.md` L460–470, L477–484 and L503–519. They are numerical evidence only, as the run itself says. They are omitted from Part II and are not part of this submission.

## I.5 What is not claimed

Names only. None of these is part of the claim. Apart from passing mentions in Part II (§I.3), none is in the package, and none was audited by the review.
- The two-sphere diagram x₁ + x₂ ≥ a, which remains open. This includes:
  - the run's bound on its rod length a ((125)–(131)), and the bound (22) on its horizon parameters;
  - the mixed-order (1,2) two-horizon bound (94);
  - the reflection-odd and nonaffine weaker hypotheses at the spherical vertices.
- All other rod diagrams. This includes the run's single-lens classification on other finite diagrams and the 30 surviving lens data (L32, L738, the note `rod_diagrams.md`).
- The weaker-hypothesis versions of the lens theorem:
  - only the reflection-odd remainder (L7, L794–901);
  - nonaffine odd coefficients and the quantitative angular-grade theorem (L9, `lens_angular_grades.md`);
  - the bound k < 0.145850032655 for an ordinarily smooth equal-parameter q = 2 horizon (L30).
- The spin bound (21), the q = 2 charge point (L670–680) and the positivity of the radial scale (22a).
- The run's side results:
  - the IIB uplift, its Hopf Chern number and the "order ≥ 519" lens;
  - optical depth and focusing;
  - the charged Hawking-mass drop;
  - the Dirac index;
  - initial data and BPS rigidity;
  - magnetic alignment, rotation balance, circle reduction and rational cuts;
  - the other side documents of the run.
- The floating-point stress tests of the run (§I.4), which are numerical evidence only.

## I.6 Limits

These points answer the limits that the review expects a checker to raise.
1. **Scope.** Only the three-rod lens of LNO is excluded. The two-sphere diagram x₁ + x₂ ≥ a and all other rod diagrams remain open.
2. **Regularity at the horizon corner.** The main theorem assumes a remainder that is real-analytic in the moment coordinates at the horizon corner. For LNO's C^∞ remainder, the proof also needs the new corner unique-continuation argument (23)–(29). The run supports it with numerical stress tests. It has not been independently verified (§I.0, step 10). The hypothesis is on the remainder in moment coordinates (LNO's (80)). The run itself found that smoothness of the spacetime at the horizon does not imply it ("Smoothness of the spacetime alone permits nonaffine horizon jets", run README; horizon_germs.md, "Smooth spacetime horizons and affine differentiability"), so exteriors that are smooth only as spacetimes are not covered.
3. **Energy inputs.** The global step uses two energy inequalities. The spinor arguments, (56) and (91), run on a stationary slice with a cylindrical degenerate-horizon end; (19) uses boundary causality:
   - ℓE ≥ |J_i|, by boundary causality (19) or by a spin-c Witten argument (56);
   - for q = 2, the new scaled spinor inequality (91).

   These go beyond the hypotheses of the published theorems of Chruściel–Maerten–Tod and Rallabhandi, which assume spin, finite matter energy or an exact Maxwell field (§I.2).
4. **Hypotheses.** The theorem assumes (H1)–(H6). In particular it assumes:
   - one global symplectic chart;
   - V timelike on the whole exterior;
   - LNO's smoothness of the remainder at the axes;
   - standard global AdS₅ asymptotics without boundary sources.

   Solutions with an evanescent ergosurface, or with a boundary source, are not covered.
5. **Overlap.** The generic-parameter part is contained in Commons #6431 and #7104 (§I.8). The new content is narrower: the closure of the resonant set for this diagram, the lens charges and (91).
6. **Checked only by AI** (§I.7).

## I.7 How this was checked

- **By the solver.** The run's own checks are second implementations by the same agent. Where the run says "independent", it means this. Its final offline suite (`reproduce.py`, not included) ran 170 commands with exit status 0 (`log.md`, 2026-12-25T09:04:54Z).
- **Replay.** A triage replay of that suite ran the same 170 commands with exit status 0 in 280 s.
- **By a deep review.** A separate review agent (Claude Opus 5.5 in Claude Code) wrote the review. It is of the same model family as the preparing agent and a different model from the solver. Its seven scripts (s1–s6 and s3b) import nothing from the run, and they are copied into `verify/review/` unchanged. The review:
  - checked (2) against a direct 4D Riemannian computation;
  - re-derived the corner algebra (3)–(8) with its own code: the radial family, the unequal elimination, the equal spectrum, the degree condition with an independent resultant factorization, and k_o;
  - checked the reflection argument and the n ≥ 4 positivity argument by hand;
  - reproduced the lens charges from (14)–(15) and the reference relation 16πG E + 2L_R = 2√3 Q_R;
  - compared (14) at equal parameters with the Gutowski–Reall solution, with R₀² = (1−k)/(3k), that is b = 3R₀²/ℓ². The ratio J/E and the horizon area match exactly. The Gutowski–Reall formulas used in this comparison were recalled from memory, not opened. That paper is therefore not cited;
  - re-derived the boost algebra of (19), the matrix (92) and the identity behind (93);
  - reproduced (91a) and dF_t/dt;
  - reproduced the cone table and the equal-cone band symbol of the C^∞ extension (`s5`, `s6`).

  It found no arithmetic or logical error on the critical path. It did not re-derive the rod term of (15) from scratch, the slice properties (step 16), or steps (24)–(29) beyond `s5` and `s6`.
- **Reproduction for this submission.** `bash verify/run.sh` runs 18 programs:
  - the run's programs behind the theorem, unchanged, from `verify/solution/`;
  - two thin wrappers written for this submission (`mixed_energy_core.py`, `charged_bound_core.py`), which call only the needed functions of two of the run's programs;
  - the review's scripts, from `verify/review/`.

  `verify/check.py` then makes 122 tests on the printed outputs:
  - every program exits 0;
  - the printed statements are the ones this document uses;
  - every number quoted in Part I, README.md and the issue is printed.

  Its floating-point tests have margins far above double-precision round-off. The script was run from an empty copy, with the pinned Python 3.12.16 environment and again in a fresh virtual environment built from `verify/requirements.txt`. All tests passed both times, and the program outputs were identical. A run takes about 2 minutes on one core. The output is in `check_output.txt`.
- **No human** has checked the proofs.

## I.8 Prior and related work

Searches made for this submission on 2026-12-26:
- Physics Commons issues on PC-4671 and on related problems (read-only);
- INSPIRE citations of LNO 2022 [LNO22]. There are 15 citing records. The latest is arXiv:2612.21238.

The review also searched arXiv for AdS₅ black lenses after August 2026.

| Work | What it does | Relation to this submission |
|---|---|---|
| LNO 2022 [LNO22], Sec. 2.5.2 | Derives the three-rod diagrams and their symplectic potentials (79)–(81). It calls the existence of a black lens or multi-black hole in AdS₅ "a central open problem". | This is the problem. Case (a) with p = 1 is the diagram of the theorem. |
| LNO 2023 [LNO23] | Classifies supersymmetric AdS₅ black holes with a separable base. | Excludes separable lenses. No separability is assumed here. |
| Ovchinnikov [O] (December 2026) | Uniqueness of toric supersymmetric AdS₅ black holes with hidden symmetry (a conformal Killing–Yano 2-form). | No such hypothesis is made here. |
| Cassani–Turetta [CT] | Localization of the action on toric geometries, conditional on the existence of a lens. | No overlap. Physics Commons #6685 corrected that paper's title on the problem page. |
| Armas [A] (December 2026) | A non-extremal asymptotically flat black lens in minimal supergravity. | Asymptotically flat; no overlap. |
| Physics Commons **#6431** (PC-3465, accepted 2026-12-24) | Removes horizon analyticity for SU(2) and A² = B² Calabi/separable uniqueness. Proves all-orders and real-analytic local CCLP uniqueness for A² ≠ B² (Class I), the A² = B² spectrum with generic rigidity outside a measure-zero set, and global linearized rigidity of Gutowski–Reall. | Contains our step 3, and the generic part of the equal-parameter analysis. It leaves "large-amplitude multi-black-hole or black-lens exteriors" open. |
| Physics Commons **#7104** (PC-3465, accepted 2026-12-25; an earlier submission of the same contributor) | The exterior is CCLP if one horizon component has parameters outside an exceptional set ℰ (measure zero, dense), for any number and topology of horizons, without separability. The C^∞ case is a "detailed sketch". | Contains the exclusion of the lens for parameters outside ℰ. |
| Physics Commons #7092 (PC-9212, accepted) | Obstructions to candidate AdS₅ lens saddles in the 4D N=1 superconformal index. | A different, Euclidean question. No overlap. |

**Overlap with #6431 and #7104, ingredient by ingredient.** The comparison follows the review.

| Ingredient | #6431 | #7104 | this submission |
|---|---|---|---|
| α ≠ β: the corner jet is CCLP's (Class I) | yes (formal and real-analytic local) | yes (with ℰ) | yes, steps 3–5 |
| Non-resonant α = β | generic rigidity outside a measure-zero set | yes, outside ℰ | yes, steps 4–6 |
| C^∞ unique continuation at the corner | no (analytic) | "detailed sketch" | (23)–(29): argued in detail, not independently verified |
| Global identification, third-rod contradiction | no | yes, for any topology, if one component is outside ℰ | yes, for this diagram (step 6) |
| Resonant α = β for this diagram: the reflection argument, k ≥ k_o, then energy | no | no | **new** |
| Lens charges from Stokes identities (Q′ = G/q − 2q, …) | no | no | **new** |
| ℓE ≥ \|J_i\| on a slice with a degenerate-horizon end; the scaled inequality (91) | no | no | **new** (the run's own arguments) |

**New here, if correct.** The generic-parameter rigidity is contained in #6431 and #7104. What this submission adds:
- the closure of the remaining resonant equal-parameter set for the LNO three-rod lens, which completes its exclusion for every q ≥ 2 and a > 0:
  - the reflection and third-rod argument removes the even and non-resonant cases;
  - the lens charge identities and the energy inequalities remove k ≥ k_o;
- the lens charge identities Q′ = G/q − 2q, L′₂ = 2G/(3q) − 4q/9, L′₁ = −4q²/9 − d/q;
- the scaled spinor inequality (91);
- a self-contained proof of the whole statement.

We found no earlier lens no-go for this diagram that does not assume separability or a Killing–Yano form. Both #6431 and #7104 were posted during the run (2026-12-24T10:37Z and 2026-12-25T00:09Z). The run did not use them.

## I.9 Timing and history (from `log.md`)

The run lasted from 2026-12-24T09:06:03Z to 2026-12-25T09:05:12Z. The log entries carry `date -u` stamps written by the agent.
- 09:17Z–09:23Z: the equal-parameter eigenvalues, the reflection obstruction and the odd cubic. The exact bracket of k_o is recorded at 09:22:46Z.
- 09:50:26Z: the flux identities (14)–(17).
- 09:54:33Z: ℓE ≥ |J_i| by boundary time delay in two boosted frames, which excludes q ≥ 3.
- 10:06:07Z: the smooth-corner continuation estimate, the start of (23)–(29).
- 11:02:54Z: the spin-c density argument (56), after the agent opened Rallabhandi's paper and found its exactness hypothesis.
- 12:09:57Z: the scaled inequality (91). It first excluded q = 2 through the algebraic charge point of the q = 2 candidate (L672–680), which is not used here.
- 12:56:45Z: the shorter q = 2 proof (91a), 90F = (b − 4)(4b² + 25b + 46).
- The remaining 20 hours went to the two-sphere diagram, the C^∞ argument, many side results and repeated verification runs. None of the side results is claimed.
- The run's README and status file present the lens theorem together with the two-sphere bound and a dozen side results. This submission does not adopt that headline.

Several log entries say "resumed" or "final" long before the end. These are the agent's own words. The run was a single Codex session, but Codex compacted the agent's context automatically 65 times, each time replacing it by a summary the model had written; the "resumed" entries follow these compactions (`trace/README.md`).

The harness's Stop hook refused 22 attempts to stop, from 2026-12-24T09:36:03Z to 2026-12-25T07:22:13Z. Each time it sent an automated prompt that gave the time remaining and asked for an adversarial review of the result and a new attack on the main open part. It allowed the stop at 09:05:09Z, at the deadline. The Codex event stream in `trace/` contains neither these prompts, nor the task prompt, nor the 65 context-compaction summaries, nor the other inputs listed in `trace/README.md` (2 environment-context messages, system instructions, 3 developer messages at the start, 1,754 command-session status notes).

## References (Part I)

All of these were opened, as local copies in the run's sources, by the run, by the review or by the preparing agent.

- [LNO22] J. Lucietti, P. Ntokos, S. G. Ovchinnikov, *On the uniqueness of supersymmetric AdS5 black holes with toric symmetry*, arXiv:2208.00896, Sec. 2.5.2 and Eqs. (79)–(81).
- [LNO23] J. Lucietti, P. Ntokos, S. G. Ovchinnikov, *All separable supersymmetric AdS5 black holes*, arXiv:2311.06124.
- [O] S. G. Ovchinnikov, *Uniqueness of toric supersymmetric AdS5 black holes with hidden symmetry*, arXiv:2612.21238.
- [CT] D. Cassani, E. Turetta, *The black hole at the end of the cone: localizing the anomaly polynomial on toric geometries*, arXiv:2606.16986.
- [A] J. Armas, *A non-extremal Black Lens in Minimal Supergravity*, arXiv:2612.22142.
- [R] V. Rallabhandi, *On energy bounds in asymptotically locally AdS spacetimes*, arXiv:2508.19108v2. Used: the abstract, Sections 2 and 5, Eqs. (2.10) and (5.43), Corollary 5.2.1.
- [CMT] P. T. Chruściel, D. Maerten, P. Tod, *Rigid upper bounds for the angular momentum and centre of mass of non-singular asymptotically anti-de Sitter space-times*, arXiv:gr-qc/0606064, Theorems 2.1 and 3.1.
- [PSW] D. N. Page, S. Surya, E. Woolgar, *Positive mass from holographic causality*, arXiv:hep-th/0204198.
- [GW] S. Gao, R. M. Wald, *Theorems on gravitational time delay and related issues*, arXiv:gr-qc/0007021.
- Physics Commons issues #6431, #7104, #7092 and #6685 (github.com/OpenRSI-Foundation/physics-commons).

Part II cites further sources, by link, for conventions and standard steps: Gauntlett–Gutowski (hep-th/0304064), Chong–Cvetič–Lü–Pope (hep-th/0506029), Cassani–Klare–Martelli–Tomasiello–Zaffaroni (1207.2181), Cassani–Martelli (1307.6567), Papadimitriou (1703.04299) and Hollands–Ishibashi–Marolf (hep-th/0503045). All are in the run's sources and were opened by the run. The review checked their titles and topics. It did not check the equation numbers that the run quotes from Cassani–Martelli, Papadimitriou and Hollands–Ishibashi–Marolf. These works are relied on for standard steps (the boundary spinor, the Ward identity and the comparison of charges) that were not re-checked against the papers for this submission.

---

# Part II. The proof: verbatim excerpts of the run's write-up

*This part copies, verbatim, the parts of the run's write-up on which the theorem of Part I (§I.1) depends:*

- *II.1: excerpts of the run's main manuscript `solution.md`, in their original order. They cover:*
  - *the results section, with the proof outline;*
  - *the toric form (2)–(3), the linearization (4)–(6), the degree condition (7)–(8), the third-rod argument (9) and k_o;*
  - *the collar reconstruction (10)–(11), the canonical spin-c bundle and interior analyticity;*
  - *the C^∞ extension (23)–(29), without its stress tests;*
  - *the charges (14)–(17), the BPS relation (18), the energy inequality (19) and its consequence (20);*
  - *the spin-c inequality (56), the scaled spinor inequality (91)–(93) and (91a);*
  - *the literature and verification section.*
- *II.2: the paragraph of the run's note `horizon_germs.md` that derives the magnetic periods (33), which (56) and (91) cite, with the homology statement that follows it.*

*Equation numbers are the run's own and are global across its documents. Lines "L…" in Part I refer to `solution.md`.*

*Editorial changes are only these:*

- *Omitted ranges are marked "Omitted from this document".*
- *A reference to an equation or document that is not in this document is followed by the tag “[not included]”, or, where only part of a range is missing, by a tag that names that part, such as “[(19a) not included]”.*
- *A link to a file that is not in the package is unlinked. It is written as `[text] [not included: target]`, with the original target in code font.*
- *A link to one of the run's scripts points to its byte-identical copy in `verify/solution/`: `(x.py)` becomes `(verify/solution/x.py)`. The link to the run's log, `(../log.md)`, becomes `(log.md)`.*
- *A line in square brackets before each excerpt gives its source file and line range.*

*Some excerpts state or mention results that are not claimed (Part I, §I.3 and §I.5):*
- *the second half of the theorem at line 738 (two-horizon diagrams, the single-lens classification);*
- *the spin bound (21) and its q = 2 consequence (lines 666–670);*
- *the ordinarily smooth q = 2 bound at line 30;*
- *the two-sphere result (57) mentioned at line 717.*

*The theorem statements at lines 5 and 738 assume a smooth affine remainder. The claimed versions are those of Part I, §I.1: real-analytic as the main version, and C^∞ as an extension resting on (23)–(29).*

*Where the run says "independent", it means a second implementation by the same agent. The rest of the run's write-up is not part of this submission: the lines of `solution.md` not reproduced here, the rest of `horizon_germs.md`, and the 23 other Markdown notes in its `solution/` directory. It is available on request.*

## II.1 The main manuscript (`solution.md`), excerpts

*[solution.md, lines 1–5]*

# Supersymmetric AdS₅ black lenses and multiple horizons · PC-004671

## Results

**Theorem.** The polygon $x_1,x_2\ge0$, $x_1+q x_2\ge a>0$ cannot carry the single $L(q,1)$ horizon and regular nut in the question, for any $q\ge2$. Assume the prescribed smooth remainder in the affine moments, a regular causal exterior with the supersymmetric generator timelike, regular primitive axes, and the usual asymptotically AdS$_5$ end with round Lorentzian Einstein-cylinder conformal boundary and a smooth real boundary gauge connection. Boundary supersymmetry forces that connection to be flat, as shown before (14). The existence of other lens configurations or of a solution with multiple horizons remains open. The proof uses the full toric PDE and spacetime fluxes. It allows nonseparable potentials.

*[Omitted from this document: solution.md lines 6–10: two paragraphs on weaker hypotheses for the lens exclusion (only the reflection-odd part of the remainder; nonaffine odd coefficients and the quantitative angular-grade theorem). They are not claimed.]*

*[solution.md, lines 11–30]*

Let $y_1,y_2$ be the inward primitive facet functions at a horizon, used as moment coordinates on its angular cover. Write $\alpha=A^2$, $\beta=B^2$ and $J(t)=t\log t$. In affine coordinates $r=(\alpha y_1+\beta y_2)/2$, $w=(-\alpha y_1+\beta y_2)/2$, and latitude $z=w/r$, the prescribed singular potential is
$$
 g_0=\tfrac12[J(y_1)+J(y_2)-J(y_1+y_2)+J(\alpha y_1+\beta y_2)] .
$$
The remainder is smooth at the corner in $(r,w)$ and potentials are defined up to affine functions. Smoothness in $(r,z)$ at $r=0$ is a weaker hypothesis. The logarithms, lattice conventions and two requested diagrams are those of Lucietti, Ntokos and Ovchinnikov (LNO), Eqs. (52)–(66), (79)–(81). [Toric classification](https://arxiv.org/abs/2208.00896)

### Proof of the specified lens exclusion

1. At $\alpha\ne\beta$ the affine Taylor equations force the radial reference (3). At $\alpha=\beta=k$, a difference between the germ and its reflection in $y_1,y_2$ must first excite an odd Legendre harmonic. Equations (23)–(29) exclude a nonzero difference flat to all orders, so both statements apply to a smooth remainder. Interior analytic continuation of the radial or reflection-invariant germ would contradict a primitive open facet: the radial inverse Hessian has strictly positive determinant there, and the reflection in the incident coordinates takes the third facet into the interior. Hence $\alpha=\beta=k$ and an odd nonradial mode is required. [Unequal calculation](#unequal-horizon-parameters) · [Nonlinear degree condition](#a-nonlinear-angular-degree-condition) · [Reflection](#the-third-rod-singles-out-odd-modes) · [Smooth uniqueness](#unique-continuation-at-the-smooth-affine-corner)

2. Every such odd mode has $k>2/7$. In fact suppose $0<k\le2/7$. At $n=m-1\ge4$ and $l\le n$, the variable $X$ in (6) satisfies $X/n\ge n-(2/7)(n+1)\ge18/7$. Thus $3X^2>10(1+2k)n^2$ and all remaining terms in (6) are nonnegative after grouping those two terms, with a strictly positive last term. At $n\le3$ the four odd Legendre eigenvalues have positive prefactors multiplying $k^2$, $4k^2-30k+9$, $46-20k+k^2$ and $23-135k+213k^2-75k^3$. The last three decrease on this interval and are positive at $2/7$. This excludes every odd mode there. Put $b=1/k-1<5/2$, $G=b(b+6)<85/4$, and $d=2b^2+4b^3/9$. The sharper least odd value is $k_{\rm o}=0.287854226376\ldots$; the exclusion needs only the rational bound. [Four eigenvalues and the high-grade sign](#the-third-rod-singles-out-odd-modes)

3. Let $S=\pi^2\ell^2/(3\sqrt3)$, $Q'=\int_\infty\star F/S$, $L'_i=\int_\infty\star dm_i^\flat/(\sqrt3\ell S)$ and $M'=16\pi G_5 E/(\sqrt3 S)$, with the orientation in (14). The Maxwell and Komar flux identities give $Q'=G/q-2q$ and $L'_2=2G/(3q)-4q/9$. Supersymmetry at the round end gives $M'=2Q'-L'_1-L'_2$. The AdS energy inequality $2Q'\ge L'_2$ follows from (19) or independently from (56). Thus $G\ge8q^2/3$, excluding $q\ge3$. For $q=2$ the slice is spin and $L'_1=-d/2-16/9$. At $c=1/2$, (91) gives $M'\ge |Q'|+(\sqrt3/2)(|L'_1|+|L'_2|)$. Since $L'_2-L'_1>0$ and $4/5<\sqrt3/2$, this requires
   $$
   0<90\big[Q'-L'_1-L'_2-\tfrac45(L'_2-L'_1)\big]
        =(b-4)(4b^2+25b+46).
   $$
   This contradicts $b<5/2$ and finishes the proof for every $a>0$. [Horizon and rod fluxes](#electric-charge-and-angular-momenta-at-global-ads-infinity) · [Spin energy derivation](#the-three-rod-lens-is-excluded-at-every-order) · [Independent horizon-section calculation](verify/solution/lens_horizon_flux.py)

For a real-analytic affine remainder, equality of its corner Taylor series already gives equality on a collar. In this subclass steps 1–3 prove the same exclusion directly from (2)–(9), the interior facet argument and the global flux bounds. For a smooth affine remainder the additional analytical input is (23)–(29), which treats angular frequencies outside the polynomial Taylor space. Independently, (91a) constrains an ordinarily spacetime-smooth equal-parameter $q=2$ horizon before imposing any affine differentiability. The sharper necessary bound in that case is $k<0.145850032655$. [Angular high-frequency estimate](#a-uniform-large-weight-estimate-for-the-cone) · [Order-two flux interval] [not included: `rod_diagrams.md#refined-spin-bounds-and-other-horizon-assignments`]

*[Omitted from this document: solution.md lines 31–59: the single-lens classification on other diagrams, and the section "Other configurations" (the two-sphere diagram and further results). They are not claimed.]*

*[solution.md, line 60]*

The primary lens proof uses (2)–(9), smooth corner continuation (23)–(29), the flux identities and the energy bounds (56), (91) and (91a). The constructions and further necessary bounds retain their original equation numbers throughout the appendices. [Additional results] [not included: `results_index.md`] · [Reproduction instructions] [not included: `../README.md#reproduction`]

*[Omitted from this document: solution.md lines 61–64: two paragraphs on the two-sphere diagram and on saturation at candidate charges.]*

*[solution.md, lines 65–289]*


## Toric form of the equation

In any affine moment coordinates let $H=g''$, $U=H^{-1}$. Use ordinary coordinate gradients and divergences below. Define a column $p$, a matrix $B$, and a scalar $\Lambda$ by

$$
 p_i=-\tfrac12\partial_j U_{ij},\qquad B_{ij}=\partial_j p_i,\qquad
 R=2\operatorname{tr}B,\qquad
 \Lambda=\tfrac12\operatorname{div}(U\nabla R)-\tfrac83\det B .
$$

Then the master equation is

$$
 {\cal E}(g)=\operatorname{div}{\cal J}=0,\qquad
 {\cal J}=U\nabla\Lambda+BU\nabla R .                              \tag{2}
$$

Indeed, the Ricci form is $d(p_i\,d\phi^i)$. Its mixed block with the angle index first is $B$. Multiplication by the complex structure gives Ricci metric blocks $B^t H,\ BU$, so $BU=UB^t$, $R_{ab}R^{ab}=2\operatorname{tr}(B^2)$, and the contravariant moment block is $BU$. The volume density in the affine moment-angle chart equals one. The determinant term follows from $\operatorname{tr}(B^2)-(\operatorname{tr}B)^2=-2\det B$. These identities prove (2) with the source's sign of $R$. [LNO, Eqs. (9), (12)–(19)](https://arxiv.org/abs/2208.00896)

Put $v=(1,z)^t,\ b=(0,1)^t,\ a_0=(\alpha+\beta)/2,\ d=(\alpha-\beta)/2$, and

$$
 G(z)=(1-z^2)(a_0+dz).
$$

In the affine $(r,w)$ chart the inverse Hessian of $g_0$ is $U_0=r(vv^t+Gbb^t)$. This follows by inverting the Hessian of the four logarithms, using $y_1=(r-w)/\alpha,\ y_2=(r+w)/\beta$. The known radial comparison solutions have

$$
 \begin{split}
 g_s&=g_0+q_s(r),\qquad q_s''(r)=-s/(1+sr),\quad q_s(0)=q_s'(0)=0,\\
 U_s&=r(1+sr)vv^t+rGbb^t .
 \end{split}                                                        \tag{3}
$$

Equivalently $q_s=r-(r+1/s)\log(1+sr)$ for $s\ne0$, and $q_0=0$. The second line follows by a rank-one inverse update. Locally take $1+sr>0$. LNO's Calabi calculation with $F(r)=r^2+sr^3$ gives ${\cal E}(g_s)=0$ as an identity for arbitrary $s$. For a direct substitution put $K=-1-G^{\prime\prime}/2,\ T=(GK^\prime)^\prime$. The eigenvalues of $B_s$ on $v,b$ are $-3s/2,\ K/r-3s/2$. Equation (2) gives $\Lambda_s=T/r^2+3sK/r-6s^2$ and $\mathcal J_s=-2[(1+sr)T v+GK^\prime b]/r^2$. Its radial and angular divergences are $2T/r^3$ and $-2T/r^3$. In particular $s$ need not be assigned the value fixed by an asymptotic normalization when comparing local Taylor coefficients. [LNO, Eqs. (98), (112)–(118), (135)–(137)](https://arxiv.org/abs/2208.00896)

## Linearization on homogeneous terms

For $m\ge2$, define $I_m$ by

$$
 {\cal E}'_{g_0}[r^m p(z)]=r^{m-4}I_m p(z).
$$

The following formulas specify the operator, including its lower derivatives. Primes in this section differentiate in $z$. Let

$$
 \begin{gathered}
 D_j f=j(j+1)f+(Gf')',\quad K=-1-G''/2,\quad T=(GK')',\\
 M=m(m-1)p,\quad N=(m-1)Gp',\quad O=G^2p'',\\
 h=(m+1)M+N',\quad j=(m+2)N+O',\quad S=mh+j',\\
 V_1=KM-K'N,\quad V_2=KN-K'O,\\
 L=\tfrac12D_{m-2}S+(m-1)V_1+V_2'-\tfrac43K(m-1)h,\\
 Y=2TM-T'N-K(m-1)h+GK'h',\\
 Z=2TN-T'O-K(m-1)j+GK'(h+j')+2K V_2+KGS' .
 \end{gathered}
$$

Then

$$
                     I_m p=D_{m-3}L+(m-2)Y+Z'.                    \tag{4}
$$

To derive this, decompose affine vectors along $v,b$. The divergence of $r^j(A v+C b)$ is $r^{j-1}[(j+1)A+C']$. The Hessian of $r^m p$ evaluated on $vv,vb,bb$ is $r^{m-2}$ times $m(m-1)p,(m-1)p',p''$, respectively. Thus $\delta U=-r^m[Mvv^t+N(vb^t+bv^t)+Obb^t]$. Taking its divergence gives $\delta p_i$ as the vector $r^{m-1}(h v+j b)/2$. In the $v,b$ frame this implies

$$
 \delta B=\tfrac12 r^{m-2}
 \begin{pmatrix}(m-1)h&h'\\ (m-1)j&h+j'\end{pmatrix},
 \qquad \delta R=r^{m-2}S.
$$

On the background $B_0v=0,\ B_0b=K b/r,\ R_0=2K/r,\ \Lambda_0=T/r^2$. Consequently $\delta(\det B)=r^{m-3}K(m-1)h/2$. Varying $\Lambda$ gives $r^{m-3}L$. In the flux, the terms beyond $U_0\nabla\delta\Lambda$ are $\delta U\nabla\Lambda_0+\delta B\,U_0\nabla R_0+B_0\delta U\nabla R_0+B_0U_0\nabla\delta R$. Their radial and angular components are $r^{m-3}(Y,Z)$, which proves (4).

**Why a first different Taylor coefficient satisfies (4).** Under dilation the potential scales as $g_\tau(X)=g(\tau X)/\tau$, the inverse Hessian as $U(\tau X)/\tau$ and the equation as $\tau^3{\cal E}(g)(\tau X)$. The logarithms in $g_0$ add only an affine function under this rescaling. If two solutions agree below degree $m$, their difference after dilation starts at $\tau^{m-1}r^m p(z)$. Both rescaled Hessians tend to the same horizon Hessian on each compact interior subcone away from its tip. Taylor expansion through sufficiently many derivatives in (2) shows that the coefficient of $\tau^{m-1}$ in the difference of equations is ${\cal E}'_{g_0}[r^m p]$. This argument uses only finite jets at each step. Ordinary two-variable Taylor polynomials give $\deg p\le m$.

### Unequal horizon parameters

Take $d\ne0$. For $l\ge2$, $I_m z^l$ has degree $l+4$ and

$$
 [z^{l+4}]I_m z^l=\tfrac12 d^4(l-1)l(l+1)(l+2)(l+3)(l+4)(l+5)(l+6).       \tag{5}
$$

For example, write the top monomial of $G$ as $g_3 z^3$. The leading terms of $O,j,S$ from $p=z^l$ have coefficients $g_3^2l(l-1)$, $g_3^2l(l-1)(l+4)$, $g_3^2l(l-1)(l+4)(l+3)$ in degrees $l+4,l+3,l+2$. In (4) the coefficient after dividing by $g_3^4l(l-1)(l+4)(l+3)(l+5)$ is $(l+3)(l+2)(l+4)/2+3-3(l+3)$. This gives (5). The low degrees, also by (4), obey

$$
 [z^4]I_m z=-360d^3(m-1)^2,\qquad
 [z^2]I_m1=12d^2m(m-2)(m-1)^2 ,
$$

with no higher coefficients in either case. Also $I_2 1=0$, from (3) or (4). The different leading degrees give a triangular elimination. A polynomial in the kernel is constant for $m=2$, and is zero at every $m\ge3$. The quadratic term of $q_s$ is $-sr^2/2$, so exactly one $s$ matches the quadratic jet. Comparing to that solution at every higher degree proves the unequal-parameter smooth Taylor claim.

Uniqueness from the smooth jet, proved in (23)–(29), gives equality to (3) on a collar up to affine gauge. The interior inverse Hessians are real analytic wherever $H>0$, as proved below. The displayed expression for $U_s$ is analytic on the entire candidate interior since $r>0$, even if $s<0$. The identity theorem gives $U=U_s$ there. The ray $y_1=y_2\to\infty$ forces $s\ge0$ by positivity of $\det U_s=r^2(1+sr)G$. At an open point of the third rod with $y_1,y_2>0$ this determinant stays positive. A regular open rod has $\det U\to0$. This proves the unequal-parameter exclusion. The same argument applies whenever a connected unbounded convex fan has a third open facet with both incident functions positive. Some unbounded ray has $r\to\infty$ since the two incident normals are independent. Thus an unequal-parameter smooth horizon excludes additional rods anywhere on such a global chart, beyond the examples in the question. With only its two incident rods and normalized global AdS infinity the base is CCLP ($s=4/\ell^2$ from (3)); the two rod rotation constants fix the reconstruction as in LNO Lemma 9.

### Equal horizon parameters

Set $\alpha=\beta=k$, $0<k<1$. With $n=m-1,\ \lambda=l(l+1),\ X=n^2-k\lambda,\ V=1+2k$,

$$
 \begin{split}
 I_mP_l&=E_{m,l}(k)P_l,\\
 6E_{m,l}(k)&=3X^4+12kX^3+(12k^2-10Vn^2)X^2\\
 &\hspace{9mm}+4V(2-3k)n^2 X+Vn^2(3Vn^2-4).
 \end{split}                                                        \tag{6}
$$

Indeed $G=k(1-z^2)$, $K=k-1$, $T=0$. For $p=P_l$, put $t=1-z^2$. Then $(tp')'=-\lambda p$, $(t^2p'')'=(2-\lambda)tp'$. In (4), $h=(m-1)[m(m+1)-k\lambda]p$ and $j=k[(m-1)(m+2)+k(2-\lambda)]tp'$. Substitution yields (6). Direct evaluation using ordinary affine Christoffel symbols is included in the verification.

## A nonlinear angular-degree condition

At equal parameters the unconstrained top angular term $r^m z^m=w^m$ can lie in a linearized kernel, for instance at $m=2,\ k=1/6$. The following argument excludes it from an actual smooth solution. It also establishes the degree bound needed for the global parameter bound.

Give the two affine indices weights $e_1=0,\ e_2=1$, counting degree in $w$ with Laurent powers of $r$ allowed. Then $(U_0)_{ij}$ has $w$-degree at most $e_i+e_j$ and $\partial_i$ lowers the degree bound by $e_i$. A term of degree $m_i$ in the smooth remainder has radial grade $n_i=m_i-1$ after dilation. If its angular degree is $l_i$, its Hessian has degree bound $l_i-e_a-e_b$ in entry $ab$. In the inverse expansion

$$
 U=U_0-U_0 u''U_0+U_0u''U_0u''U_0-\cdots,\qquad u=g-g_0 ,
$$

a product with the given inputs has degree bound $e_i+e_j+\sum l_i$. In (2) all free matrix indices are eventually contracted against derivatives. The scalar coefficient of radial grade $\sum n_i$ therefore has degree at most $\sum l_i$ after stripping the common radial power. This holds at the level of finite jets.

Suppose $m$ is the first index with a nonzero $w^m$ coefficient $c_m$. Earlier inputs have $l_i\le n_i$, and any input whatsoever has $l_i\le n_i+1$. At grade $m-1$, the coefficient of $z^m$ can only come from the linear operator on $c_m w^m$. At grade $2(m-1)$, the coefficient of $z^{2m}$ requires two inputs each exceeding its grade by one. Both must be the degree-$m$ top term. In particular a new, freely chosen coefficient at degree $2m-1$ cannot affect this condition.

Here is an exact two-coefficient calculation proving that the two necessary equations for $c_m\ne0$ are incompatible. It supplies a short reproducible polynomial certificate for all integers $m\ge2$. To keep the highest $w$-degree, replace $U_0$ by $D A D/r$, with

$$
 D=\operatorname{diag}(r,w),\quad
 A=\begin{pmatrix}1&1\\1&1-k\end{pmatrix},\quad
 H_1=\operatorname{diag}(0,m(m-1)).
$$

For input $\epsilon w^m$ put $Y=\epsilon w^m/r$. The matrix between the factors $D$ in $U$ is $r^{-1}\sum_{j=0}^2 C_jY^j+O(Y^3)/r$, where $C_0=A,\ C_1=-A H_1 A,\ C_2=A H_1 A H_1 A$. Write $b_{h,j}=(-h-j,jm)^t,\ {\bf1}=(1,1)^t$. These are the monomial differentiation rules for $r^{-h}Y^j$. Compute

$$
 p_j=-\tfrac12[C_j(b_{1,j}+{\bf1})+\operatorname{diagvec} C_j],\quad
 B_j=p_j b_{1,j}^t+\operatorname{diag}(p_j),\quad S_j=2\operatorname{tr}B_j .
$$

For a scalar list $f$, set $(Q_h f)_j=\sum_{i=0}^j C_i b_{h,j-i} f_{j-i}$. For a vector list $v$, let $(D_h v)_j=(b_{h,j}+{\bf1})^t v_j$. These strip the monomial weights off the gradient flux and the divergence. Using truncated series convolution for products, compute

$$
 L=\tfrac12 D_2 Q_1 S-\tfrac83\det\Big(\sum B_jY^j\Big),\qquad
 (e_0,e_1,e_2)=D_3(Q_2 L+B Q_1 S),
 \tag{7}
$$

where the determinant on the right is read coefficientwise. Thus $e_0=0,\ e_1=E_{m,m}$, and $e_2$ is the coefficient required at second order.

For clarity, an integer certificate uses $C=m^2(m-1)^2(k-1)$. Form the resultant in $k$ of $6e_1/C$ and $3e_2/(2C)$, integer polynomials of respective degrees 3 and 4 in $k$ over $\mathbb Z[m]$. Divide the resultant by $(m+1)^2$, take its primitive part, and choose positive leading coefficient. The resulting polynomial $P(m)$ has degree 20 and

$$
 (P(0),P(1),\ldots,P(6))\bmod 7=(5,1,3,1,3,3,3).                 \tag{8}
$$

All the operations from the two $2\times2$ matrices to (8) are implemented verbatim in the companion script. Thus $P$ has no integer root, and neither the removed $m+1$ factor nor $C$ can vanish in the case under consideration. This contradicts $e_1=e_2=0$. It proves $\deg p_m\le m-1$ to every order, including at resonances. [Exact resultant and separate full-angular checks](verify/solution/resonance.py)

## The third rod singles out odd modes

At the lens horizon take $y_1=x_1,\ y_2=x_1+qx_2-a$. The remaining facet inequality is exactly $y_1-y_2\le a$. At the double spherical configuration the same change works with $q=1$, and exchanging the two original axes gives the same description at the other horizon. In particular both open incident facets have the singular coefficients used in $g_0$. A determinant of a change of angular lattice is a fixed nonzero factor in $\det U$, which has no effect on its vanishing.

Consider an equal-parameter horizon and normalize the affine freedom in its smooth remainder. Pulling back under $y_1\leftrightarrow y_2$ gives another solution on the overlapping domain, with $(r,w)\mapsto(r,-w)$. Any first Taylor coefficient differing between the two solutions is odd in $z$. By the linearization argument and the nonlinear degree restriction, such a first difference requires

$$
 k\in{\cal S}_{\mathrm{odd}}=
 \{\,0<k<1:\ E_{m,l}(k)=0\ \text{for some }m\ge2,\
                   l\text{ odd},\ 1\le l\le m-1\,\}.                 \tag{9}
$$

If the corner remainder is smooth and $k\notin{\cal S}_{\mathrm{odd}}$, the determinant is reflection invariant on a neighborhood of the corner by smooth uniqueness from the jet. Interior analyticity propagates the equality on the connected overlap $y_1,y_2>0,\ |y_1-y_2|<a$. Let $y_1-y_2\to a$ with $y_2>0$ fixed. The determinant tends to zero on the third open rod. Its reflected point is strictly interior, where the determinant is positive. This proves (9) as a necessary condition. The reflection is used on a scalar function of moment coordinates, so it need not act on the angular lattice of the lens.

On every compact parameter interval bounded away from 1, the indicial eigenvalues in (6) are positive for all sufficiently large $n$, uniformly for $l\le n$. Indeed $X\ge (1-k)n^2-kn$, and the $3X^4$ term dominates the lower powers uniformly. For each fixed pair the polynomial has at least one nonzero coefficient. At $k=0$, $6E=n^2(n^2-1)^2(3n^2-4)$ for $n\ge2$, and $E_{2,1}=16k^2(1-k)/3$. This proves the local finiteness assertion. The same reasoning, keeping all $l\ge1$ in place of the odd indices, gives full Taylor agreement with (3) at each equal-parameter horizon outside the corresponding locally finite resonance set. Radial modes have $E_{m,0}>0$ for $m\ge3,\ 0<k<1$, as follows from (6), or from $6E_{m,0}=m^2(m-2)^2(m-1)^2[3(m-1)^2-4-8k]$.

The least element of (9) can be certified with very few low modes. If $k\le3/10,\ n\ge4,\ l\le n$, then $X/n\ge n-k(n+1)\ge5/2$. In (6), $3X^2>10Vn^2$ and all the remaining terms after grouping $3X^4-10Vn^2X^2$ are nonnegative, with a strictly positive last term. The low odd eigenvalues, with their positive factors on $0<k\le3/10$, are

$$
\begin{array}{c|l}
 (m,l)& E_{m,l}\\ \hline
 (2,1)&16 k^2(1-k)/3\\
 (3,1)&16(1-k)(4k^2-30k+9)/3\\
 (4,1)&48(1-k)(46-20k+k^2)\\
 (4,3)&96(1-k)(23-135k+213k^2-75k^3).
\end{array}
$$

The last cubic strictly decreases on $[0,3/10]$ and takes values $23/343,-71/200$ at $2/7,3/10$. The other three rows stay positive. This proves the lower bound and identifies its unique odd mode. Rational bisection and an independent exact polynomial root count give $0.287854226376<k_{\rm o}<0.287854226377$. [Root isolation and bisection](verify/solution/resonance.py)

## Reconstructing a regular horizon collar

We give the reconstruction because a solution to the scalar equation can have a singular rotation one-form. Here all calculations use the orientation $J_B=dx_i\wedge d\phi^i$ and the timelike ansatz of LNO. Let $\ell>0$ be the AdS radius and $E=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$. On a simply connected interior orbit patch, (2) implies the existence of a stream function $\tau$ satisfying

$$
 \nabla\tau=-E{\cal J},\qquad
 \partial_j\omega_i=\frac{\ell^3}{48}
 \left[ R B-(R^2/4+\Lambda)1+\tau E H\right]_{ij},\qquad
 f^{-1}=-\ell^2 R/24 .                                              \tag{10}
$$

The additive constant in $\tau$ matters. To derive these equations, the mixed components of $d\omega=f^{-1}(G^++G^-)$ include the Ricci and Kähler contributions $RB-(R^2/4+\Lambda)1$ in the displayed units. Of the other anti-self-dual forms only the mixed one can occur, since $\omega=\omega_i d\phi^i$. Its coefficient can be written as $\tau E H$, using $U E/\det U=EH$. To require closure of each row, put $C=R^2/4+\Lambda$. The row curls of $RB-C1$ give $B E\nabla R-E\nabla C$. Those of $(\tau/\det U)U E$ give the negative divergence of $(\tau/\det U)U$. Since $\operatorname{div}U=U\nabla\log\det U$ for an inverse Hessian, closure reduces to

$$
 \nabla\tau=\operatorname{adj}(U)(B E\nabla R-E\nabla C)
           =-E(BU\nabla R+U\nabla\Lambda).
$$

Here $\operatorname{adj}(U)BE=E[(\operatorname{tr}B)U-BU]$. This proves the quadratures and checks their integrability. With the electrovac potential ${\cal A}=(\sqrt3/2)f(dt+\omega)+\ell\,p_i d\phi^i/(2\sqrt3)$ in local gauge, the timelike reconstruction gives a locally supersymmetric solution. [LNO, Eqs. (1)–(9), (15)–(21)](https://arxiv.org/abs/2208.00896)

For the equal-parameter reference (3), let $V_r=r(1+sr)$ and use the angles $\psi,\varphi$ dual to $r,w$. Set $\sigma=d\psi+z\,d\varphi$. Then

$$
 \begin{split}
 h_s&=dr^2/V_r+V_r\sigma^2+r(dz^2/G+G\,d\varphi^2),\\
 R_s&=2(k-1)/r-6s,\qquad \Lambda_s=3(k-1)s/r-6s^2,\qquad {\cal J}_s=0,\\
 \omega_s&=W\sigma,\quad
 W=\ell^3\left(s^2 r/8+s(1-k)/8+(1-k)^2/(48r)\right).
 \end{split}                                                       \tag{11}
$$

These satisfy (10) with $\tau_s=0$. Define $A=V_r/f_s-f_s^2W^2$. At $r=0$,

$$
                         A(0)=\ell^2(1-k)(1+3k)/48>0 .
$$

All these relations can be checked by ordinary differentiation. [Symbolic reconstruction checks] [not included: `reconstruction_check.py`]

*[Omitted from this document: solution.md lines 290–307: the end of the collar construction (the first nonradial degree of a constructed branch, the horizon-penetrating chart (12) and the time-function criterion).]*

*[solution.md, line 308 (heading)]*

### Angular quotient and Killing spinor

*[Omitted from this document: solution.md lines 309–315: the angular quotient of the horizon collar and the descent of the Killing spinor.]*

*[solution.md, line 316]*

One may pass to the axis-regular Ricci gauge $(p_i+1)d\theta_i$ for the horizon extension. It is globally smooth on each exterior collar, since $p_i=-1$ on the corresponding collapsing circle, and invariant under the quotient. Its difference from the volume gauge is a closed real one-form on the exterior base. It is exact there because $S^3$ and its lens quotient have vanishing real first cohomology. In (12) [not included] the reference Maxwell potential in this gauge acquires a purely radial singular term depending only on $r$, removable by a radial primitive. Indeed the axis-regular reference Ricci potential is $(k-1-3sr/2)\sigma$. The differences already estimated are regular. In the resulting regular gauge, parallel transport for the spacetime supercovariant connection along $r$ extends the spinor from positive $r$ through zero. On each regular polar patch the connection coefficients are analytic, so the other parallel-transport equations extend by the identity theorem. The extensions agree on overlaps by uniqueness of radial transport. The following bundle observation also treats the other local quotients used in (34) [not included]. On any timelike Kähler base the canonical spin-$c$ bundle has the exterior-algebra model $\Lambda^{0,*}$, with the globally defined scalar section $1$. Locally it is the spin bundle tensored with the compensating half-determinant character, in precisely the line selected by (3.25), with complex conjugation if required by conventions. To see the gluing directly, let a unitary change of frame have determinant $e^{i\gamma}$. Its local spin lift acts on the projected line by $e^{\pm i\gamma/2}$. Pair the lift with the opposite half phase in $\mathrm{Spin}^c$, where the two minus signs give the identity. This is independent of the chosen square root, respects products, and fixes the scalar section. The determinant connection is the trace of the unitary connection, of curvature $\pm\mathcal R$ in real conventions. Its half is the $P/2$ in Gauntlett–Gutowski (3.29). The remaining gauge term is the global timelike term in (10). Thus for any smooth global bosonic timelike reconstruction with a global Kähler form one can choose this charged spinor bundle. The source-free round boundary has $H^2(S^3;\mathbb Z)=H^1(S^3;\mathbb R/\mathbb Z)=0$, so there is no spatial flat character left to match there. This resolves the bundle identification conditional on the bosonic construction; the normalizable falloff of that construction is still required.

*[Omitted from this document: solution.md lines 317–319: an example at other cone orders.]*

*[solution.md, lines 320–437]*

## Interior analytic continuation used in the rod tests

For completeness, here is a local proof specialized to (2). This avoids an assumption of interior analyticity in the statement of the rod obstruction. The principal symbol of the linearization in $g$ is $\tfrac12(\xi^t U\xi)^4$. Indeed $\delta R=\partial_i\partial_j(U\,\delta g''\,U)_{ij}$, and only the two Laplacians on this expression contribute at order eight. The coefficients of (2) are analytic functions of the finite jet on $H>0$.

Affine-normalize $H=1$ at an arbitrary interior point, translate it to zero, and on a fixed ball set $g_b(x)=b^{-2}[g(bx)-g(0)-b\,dg(0)x]$, where $b>0$ is small. This normalization preserves the zero equation, by homogeneity of the derivatives or by (2). In every fixed finite $C^j$ norm on the ball, $g_b$ tends to $|x|^2/2$. Choose smooth cutoffs supported in this ball, inside a flat two-torus chart. Let $\chi=1$ on a neighborhood of the support of a smaller cutoff $\eta$, where $\eta=1$ near zero. Extend $g_b$ smoothly to the torus, keeping it unchanged on a neighborhood of $\operatorname{supp}\chi$. Where $\chi=0$ outside that neighborhood the following localized nonlinear expression is set to zero without evaluating an inverse Hessian.

For a small real vector $p$, let $\varphi_p(x)=x+p\eta(x)$. Denote by ${\cal E}_p(f)$ the pullback of ${\cal E}(f\circ\varphi_p^{-1})$ by $\varphi_p$. At a fixed $x$ it involves only derivatives of $f$ at $x$ and derivatives of $\varphi_p$ there, with inversions of nonsingular matrices. Thus its localized coefficients depend real analytically on $p$ for any fixed finite Sobolev order, even for a smooth cutoff. With $\Pi$ subtracting the torus mean, consider

$$
 \Pi\left(\chi[{\cal E}_p(g_b+u)-{\cal E}(g_b)]
        +(1-\chi)\tfrac12\Delta^4 u\right).
$$

This is an analytic map on small $p$ and small mean-zero periodic $u\in H^{10}$, into mean-zero $H^2$. The Sobolev algebra property for $H^2$ in dimension two justifies the products and local inversions. The $u$-derivative at zero converges in operator norm $H^{10}\to H^2$ to $\Delta^4/2$ as $b\downarrow0$. At the quadratic background only the constant eighth-order term survives, and the localized coefficient derivatives converge uniformly by scaled smooth convergence. On mean-zero functions the limit has a bounded inverse by Fourier series. For small fixed $b$ the analytic implicit function theorem gives a locally unique mean-zero solution $u(p)$ of the zero equation depending analytically on $p$.

For real $p$, the mean-subtracted $g_b\circ\varphi_p-g_b$ is exactly this small solution. The geometric term vanishes on $\operatorname{supp}\chi$ by construction, and derivatives of the translated difference are supported where $\chi=1$. For a point $x_*$ outside $\operatorname{supp}\eta$, evaluation of $u(p)(0)-u(p)(x_*)$ gives $g_b(p)-g_b(0)$. Evaluation is a bounded linear functional on $H^{10}$. Hence $g$, and then $U$, are real analytic in the open interior. This proof uses no ellipticity estimate at the singular horizon corner.

## Unique continuation at the smooth affine corner

All smoothness in this theorem is ordinary $C^\infty$ smoothness of the remainder in the two affine moment variables up to the closed corner. **If two such solutions have identical jets at a horizon corner, they agree on a smaller collar, up to the common affine normalization.** The comparison in the lens proof uses the explicit radial solution or the reflection of the putative solution. The estimate below includes angular frequencies outside the space of Taylor polynomials.

### The cylindrical operator and its derivatives

Work on the spherical angular cover. Put $t=-\log r$. Write the solutions as $g_A$ and $g_A+r v$, where $v$ and all its cylindrical derivatives vanish faster than every $e^{-Nt}$. Indeed their difference is flat in $(r,w)$ and $w=rz$. Put $L_Av=r^3\mathcal E'_{g_A}[r v]$. On far strips the equation is $L_Av=N(v)$, where
$$
 |N(v)|\le C\left(\max_{i+j\le8}|\partial_t^i\partial_z^j v|\right)^2 .       \tag{23}
$$
For this estimate insert the normalized inverse Hessian in (2). The rational inversion is near the identity and all coefficient jets involved are uniformly bounded on the closed angular interval. Subtraction of the constant and linear terms gives (23). This estimate persists under a cylindrical change of $t,z$ with bounded derivatives and bounded inverse derivatives through order eight.

The metric $h_A/r$ is a smooth uniformly nondegenerate metric on large-$t$ strips of $\mathbb R\times S^3$. Its coefficients in smooth sphere frames, and all their derivatives of each fixed order, approach those of
$$
 dt^2+dz^2/G+\sigma^2+G\,d\chi^2
$$
with error $O(e^{-t})$. Here $\sigma=d\psi+z\,d\chi$ and the angular periods are as in (14). This follows by writing $g_A''=g_0''+O(1)$, scaling the moment differentials by $r$, and using the inverse update in the angular metric. The rows of $U_0d\phi/r$ in the $r,w$ angular basis are $\sigma$ and $z\sigma+G\,d\chi$, smooth at the axes. The cone has smooth polar axes by its primitive logarithms, and the perturbations of the moment and angle blocks are products of smooth forms. Derivatives satisfy the same bounds by smoothness of the affine jets. The complex structure has the same convergence since $J_B/r$ is smooth in this frame.

Change $t,z$ so that the principal part of the invariant scalar Laplacian has constant radial-to-angular ratio. For the limiting cone set
$$
 \theta=\sqrt\kappa\int_z^1 G(u)^{-1/2}\,du,\qquad
 \sqrt\kappa=\pi\left/\int_{-1}^{1}G(u)^{-1/2}\,du\right. .
$$
Here $\kappa>0$ denotes this angular normalization, distinct from LNO's near-horizon discriminant. The range is $0\le\theta\le\pi$, and $z$ is a smooth function of $\cos\theta$ whose derivative is bounded above and below by positive constants. The simple zeros of $G$ give this assertion at the endpoints by inversion of an odd smooth function of the polar radius. For $x=\theta/\sqrt\kappa$ the limiting principal matrix of $r\Delta_{h_A}$ on invariant scalars is the identity in $t,x$. Reflect across both axes to make $x$ periodic of period $2\pi/\sqrt\kappa$. Its actual principal matrix $a$ is smooth there, with diagonal entries even and mixed entry odd under reflection. This follows either from the moment metric or by using the polar radius. All derivatives of $a-1$ of each fixed order are $O(e^{-t})$.

Let $D=a/\sqrt{\det a}$. Seek $s=t+b$ satisfying $\operatorname{div}(D\nabla s)=0$ on the far cylinder. Smoothly cut $a-1$ to zero below a large $T$ before normalizing. The flat Laplacian on the whole cylinder is invertible $H^{j+2}_\epsilon\to H^j_\epsilon$ where the norm is the Sobolev norm after multiplication by $e^{\epsilon t}$. Choose $0<\epsilon<\min(1,\sqrt\kappa)$ so the coefficient error is integrable in the weighted norm. Its Fourier symbol is $(i\xi-\epsilon)^2-\kappa n^2$, $n\in\mathbb Z$, with modulus bounded below by a positive constant times $1+\xi^2+n^2$. For any required finite $j$, the perturbation $\operatorname{div}((D-1)\nabla)$ has small operator norm when $T$ is large. Solve for $b$ with right side $-\operatorname{div}(D\nabla t)$ in the weighted space by the Neumann series. It is even in $x$, and its required finitely many derivatives decay exponentially by taking $j$ large. Define the conjugate coordinate by
$$
 dx'=-D^{xb}\partial_b s\,dt+D^{tb}\partial_b s\,dx .
$$
The form is closed. Its period equals its limiting period $2\pi/\sqrt\kappa$. Choose $x'=0$ on $x=0$. The reflection fixes both axes and gives an odd local coordinate about each. Since $ds-dt,dx'-dx$ decay, this is a diffeomorphism of far ends, and $x'-x$ decays with its required derivatives. In $(s,x')$ the principal matrix is a scalar multiple of the identity by $\det D=1$. Put $\theta'=\sqrt\kappa x'$ and $Z=\cos\theta'$. The change between $t,z$ and $s,Z$ is uniformly smooth to any required finite order at the endpoints, by the polar parity and taking sufficiently many derivatives before passing to the squared polar radius. Leaving both torus angles fixed lifts it to a smooth change on the spherical cover. Use $Z,\theta'$ as the standard latitude variables from here on.

Let $P=\partial_s^2+(\kappa/4)\Delta_{S^3}$ for the unit round metric in these latitude coordinates with nonpositive Laplacian. On invariant scalars $\Delta_{S^3}/4=\partial_Z[(1-Z^2)\partial_Z]$. On such scalars $r\Delta_{h_A}$ is $a_1P$ plus a smooth bounded first-order operator. Indeed the volume density is a positive smooth factor times $r^2\sin\theta'$ in the polar variables, with uniformly controlled logarithmic derivatives after extracting $r^2$. The $\cot\theta'\,\partial_{\theta'}$ term from divergence has precisely the round coefficient $a_1\kappa$. The remaining angular derivative has a coefficient smooth and odd in polar radius about either endpoint, so it lifts smoothly to the sphere. These coefficients converge with derivatives to their cone counterparts and $a_1\to1$. The original $r=e^{-t}$ satisfies $r/e^{-s}\to1$ with bounded derivatives.

In the linearization count one unit for an ordinary first derivative and also one unit for an application of the invariant scalar Laplacian after extracting its radial scaling. **Every term costs at most four units.** To verify this without singular polar frames, vary in fixed toric complex coordinates, using the Legendre transform in LNO Appendix A. The complex potential variation is $-r v$ composed with the reference moment maps. The coordinate variation of the final scalar equation contributes a Lie derivative of $\mathcal E(g_A)=0$, hence vanishes. The Kähler metric variation is a complex Hessian, of order two in $r v$. The Ricci-form variation is a complex Hessian of the metric trace variation, from $-i\partial\bar\partial\log\det h$, so is a complex Hessian of a constant multiple of $\Delta_h(r v)$. Its cost is at most three. The scalar curvature variation is a constant multiple of $\Delta_h^2(r v)$ plus contractions of the background Ricci tensor with second derivatives of $r v$, of cost at most two. These follow by tracing the complex Hessians, including the variation of the inverse metric. Varying a Laplacian on a fixed scalar just varies the inverse metric in $2h^{a\bar b}\partial_a\partial_{\bar b}$. It costs two. In the master equation $\Delta_h^2\delta R$ therefore costs at most four, as does $\Delta_h\delta(|\operatorname{Ric}|^2)$. The other variations of these terms cost at most four as well. Use $\nabla^a(R_{ab}\nabla^bR)=R^{ab}\nabla_a\nabla_bR+|\nabla R|^2/2$ for the last term. A connection variation on a fixed gradient costs at most three. All Laplacians counted in this argument are applied to invariant scalar expressions. The prefactor $r^3$ and input factor $r$ balance the radial powers: the metric is $r$ times a bounded metric in cylinder frames, its covariant Ricci tensor has order one, its scalar curvature has order $r^{-1}$, and the master scalar has order $r^{-3}$. Cylinder derivatives of a fixed power of $r$ preserve its order.

Express first derivatives in $\partial_s$ and a global frame of round Killing fields on $S^3$ (unit quaternions give such a frame). Replace each invariant scalar Laplacian as above. Commute coefficients to the left and powers of $P$ to the right. The Killing fields and $\partial_s$ commute with $P$, and $[P,b]$ for a coefficient $b$ costs at most one ordinary derivative of the input. Thus the resulting operators are sums of
$$
      b(s,\cdot)\,\partial_s^i X_{j_1}\cdots X_{j_h} P^p,
                        \qquad i+h+p\le4 .                          \tag{24}
$$
Individual frame components need not preserve invariance; replacement of the Laplacian on each contracted invariant scalar precedes this expansion. The coefficients, and the finite number of derivatives used to compute them, tend to those for the cone in its limiting $t,\theta$ coordinates. In particular $L_A-L_0$ has a representation (24) with coefficients tending uniformly to zero. Here $L_0=r^3\mathcal E'_{g_0}[r\,\cdot]$ is evaluated in the limiting cylindrical variables, now identified with $s,Z$. Its coefficients are independent of $s$. Its $P^4$ coefficient is $1/2$ by the eighth-order principal symbol. All its other terms have $p\le3$. One can average the angular differential operators in the cone representation over the two rotations since the full operator and $P$ are invariant. This produces invariant angular operators of the same orders with smooth coefficients.

A direct test of (24) uses two positive Hessians with independent mixed affine jets through degree eight. In affine coordinates solve $S_y=(H_{xy}+i\sqrt{\det H})S_x/H_{xx}$ by Taylor recursion to degree eight with $S(0)=0$. The original inverse metric gives $U_{ij}S_iS_j=0$ through degree seven. In the linearized four-dimensional Christoffel and Ricci expression on $e^{\lambda S}$, the coefficients of $\lambda^5,\ldots,\lambda^8$ at the origin vanish exactly at both jets, while the fourth coefficient is nonzero. Replacing $S$ by its linear part preserves the null covector there. The fifth and sixth coefficients then survive at the first metric, with sixth coefficient $-499928/1323+20320i/147$. This test uses a variable principal matrix off shell and does not use the Kähler variation formulas. [Exact mixed-jet calculation](verify/solution/characteristic_jet.py)

### A uniform large-weight estimate for the cone

This estimate includes the unequal-parameter cone, where the operator need not preserve individual Legendre modes. Orthonormal invariant harmonics on the round $S^3$ are the normalized Legendre polynomials $e_l(Z)$, $l\ge0$, with $\Delta_{S^3}e_l=-4l(l+1)e_l$. The round volume on invariant functions is a constant times $dZ$, and the latitude Laplacian gives the eigenfunctions. After weighting by $e^{\lambda s}$ and Fourier transformation in $s$, put $n=\lambda-i\xi$, so $-\partial_s$ has multiplier $n$. Define
$$
 p_l(n)=n^2-\kappa l(l+1),\qquad w_l(n)=1+|n|+l+|p_l(n)| .
$$
Write $W$ for multiplication by $w_l(n)$. On each frequency the cone linearization is
$$
 L(n)=\tfrac12 P(n)^4+\sum n^i B_h P(n)^p,\qquad
             P(n)e_l=p_l(n)e_l,\quad p\le3,\quad i+h+p\le4,         \tag{25}
$$
where each $B_h$ is an invariant smooth differential operator on $S^3$ of order at most $h$. Constants and signs have been included in $B_h$. For some fixed real $b$, all sufficiently large integers $N$ give weights
$$
 \lambda_N=\sqrt\kappa(N+1/2)+b,\qquad
            \|W^4 u\|_2\le C\|L(\lambda_N-i\xi)u\|_2
                      \quad(\xi\in\mathbb R).                      \tag{26}
$$

Here are the angular matrix details. The bound $\|B_h u\|_2\le C\|(1+l)^h u_l\|_{\ell^2}$ follows by expansion in round Killing derivatives. A single generator has norm $O(1+l)$ on the full round harmonic eigenspace of degree $2l$, since its gradient norm is given by the Laplace eigenvalue, and it preserves that eigenspace. Approximate the smooth coefficients of the expansion uniformly by restrictions of polynomials in the four real sphere coordinates (real Stone–Weierstrass, or smooth extension and polynomial approximation). The Killing fields are linear in these coordinates. Average over the linear torus action. The resulting invariant polynomial differential operators approximate $B_h$ in $H^h\to L^2$.

A polynomial operator of this form has finite bandwidth in $l$. Round rotations preserve harmonic degree and multiplication by a polynomial increases it by at most its degree. The adjoint has the same property, bounding its decrease as well. For a polynomial operator, along each band $(B_h)_{l+a,l}/l^h$ has a finite limit as $l\to\infty$. In fact on $f(Z)$ the operator takes the form $\sum_{j=0}^h b_j(Z)f^{(j)}(Z)$ with polynomial $b_j$. The chain rule and torus averaging give this since an invariant polynomial on the unit sphere is a polynomial in the squared moduli of its two complex coordinates, whose sum is one. For fixed $a$, the coefficient of $P_{l+a}$ in $B_hP_l$ is determined by triangular subtraction of finitely many highest monomials starting at degree $l+d_0$, where $d_0$ is a bandwidth bound. The coefficient of $Z^{l-2d}$ in $P_l$ divided by its leading coefficient is rational in $l$ for each fixed $d$, by Rodrigues' formula. Ratios of the leading coefficients $2^{-l}\binom{2l}{l}$ at a fixed shift are rational in $l$. Normalization to $e_l$ multiplies by the square root of a ratio of two linear polynomials tending to one. The $O(l^h)$ norm bound now proves existence of the limit. Thus upon shifting to indices $N+j$, the limiting scaled band matrix is a convolution on $\ell^2(\mathbb Z)$, a trigonometric polynomial multiplier on the dual circle. For smooth coefficients the limit of each fixed entry follows by approximation. The limiting multiplier is a continuous function: the operator-norm error of the limiting convolutions is bounded by the $H^h\to L^2$ approximation error up to a fixed factor, by testing finitely supported shifted sequences and taking the limit. This gives a uniform limit of trigonometric polynomial symbols.

To prove (26), $L(n)W^{-4}$ is uniformly bounded by the preceding round derivative estimate. On inputs supported where $|p_l|>R(1+l+|n|)$, the sum after the leading term in (25) times $W^{-4}$ has norm $O(1/R)$, while the leading diagonal has modulus bounded below uniformly for $R\ge1$. This follows term by term using $p\le3$. Since $\operatorname{Re} n>0$, $|n+\sqrt{\kappa l(l+1)}|$ is bounded below by a constant times $|n|+l$ for large $|n|$. Consequently the far-region estimate applies on all inputs if $|\xi|$ tends to infinity. If $|\xi|$ is bounded, it applies away from $|l-N|\le C R+C$ for the proposed weights and each fixed $b$.

Suppose the estimate fails along $N\to\infty$ for a value of $b$ to be selected. Take inputs with $\|W^4u\|_2=1$ and $\|Lu\|_2\to0$. The far estimate makes $\xi$ bounded. Pass to a converging subsequence and put $\zeta=\lim(b-i\xi)$. For large fixed $R$ the norm of $W^4u$ in the remaining finite band about $N$ is bounded below. Otherwise the far diagonal dominates and the near input has uniformly bounded operator norm. Shift $W^4u$ to indices $j=l-N$, set it to zero below $-N$, and take a weak $\ell^2(\mathbb Z)$ subsequential limit $v_*$, nonzero on that finite band. For each fixed $j$,
$$
  p_{N+j}/N\longrightarrow d_j=2\sqrt\kappa(\zeta-\sqrt\kappa j),\qquad
  w_{N+j}/N\longrightarrow 1+\sqrt\kappa+|d_j|.
$$
Let the periodic $H^4$ function $f_*$ have Fourier coefficients $(v_*)_j/(1+\sqrt\kappa+|d_j|)^4$. For polynomial angular operators passage to the limit against a fixed output index uses only finitely many input indices. For each smooth angular operator the approximation error after multiplication by $n^iP(n)^pW^{-4}$ is uniformly small by the derivative bound. Thus
$$
  0=\tfrac12 D_\zeta^4 f_*+\sum_{p=0}^3 a_p(\vartheta)D_\zeta^p f_*,
 \qquad D_\zeta=2\sqrt\kappa(\zeta-\sqrt\kappa(-i\partial_\vartheta)) .    \tag{27}
$$
Only terms $i+h+p=4$ survive. Their $n^i/N^i$ tends to $(\sqrt\kappa)^i$ and the angular multipliers are the continuous limits just proved. In particular the $a_p$ are independent of $b$ and $\xi$. This derivation allows a non-reflection-symmetric cone.

Substitute $f_*(\vartheta)=e^{i\zeta\vartheta/\sqrt\kappa}h(\vartheta)$. The equation for $h$ is a fixed fourth-order linear ODE with continuous periodic coefficients and nonzero constant leading coefficient. Its one-period fundamental matrix is invertible. Periodicity of the nonzero $f_*$ and its first three derivatives requires $e^{-2\pi i\zeta/\sqrt\kappa}$ to be an eigenvalue of that matrix. Choose $b$ so that $e^{-2\pi i b/\sqrt\kappa}$ differs from the phases of its at most four eigenvalues. This contradicts (27) for every possible $\lim\xi$, proving (26). In the equal case one can check the calculation explicitly: substituting $n=\sqrt{k}(l+1/2)+b$ in $6E_{n+1,l}/l^4$ gives the limit $k^2(4b^2-3V)(12b^2-V)$ with $V=1+2k$. For each irrational $k$ one can take $b=0$. For bounded $j=l-N$ and $\xi$, the effective argument in the limit is $-\sqrt k\,j-i\xi$. A zero requires $\xi=0$ and $j^2=3(1+2k)/(4k)$ or $j^2=(1+2k)/(12k)$, either of which gives a rational $k$. The quartic grows as the fourth power of its complex argument at infinity. After division by $(1+|j|+|\xi|)^4$ its modulus thus has a positive infimum over all integer offsets and real frequencies. The far-diagonal estimate above controls unbounded offsets or Fourier frequencies before passage to the limit. At the cubic, dipole and quadrupole values in (86) [not included] the exact intervals in the companion script place all four real roots at least $1/50$ of an angular spacing from every integer.

There is a direct root proof of (26) at **every equal cone**. Put $V=1+2k$, $s=\sqrt k$, $t_j=s(j+1/2)$ and let $B$ consist of $\pm\sqrt{V/12},\ \pm3\sqrt{V/12}$. On each fixed bounded interval of real $b'$, $6E_{t_j+b'+1,j}/j^4$ converges uniformly to $k^2(4b'^2-3V)(12b'^2-V)$ by polynomial expansion. Choose $b$ away from $B+s\mathbb Z$. At the endpoints of each sufficiently small fixed bracket about the four distinct roots the limiting signs are opposite. For all large $j$ there is therefore one root in each translated bracket $t_j+B+(-\delta,\delta)$, taking the brackets individually. Evenness gives four negative roots. These exhaust the degree-eight polynomial, and shrinking $\delta$ shows the offsets converge. Choose $\delta<\operatorname{dist}(b,B+s\mathbb Z)/3$. At $n=t_N+b-i\xi$ each positive-root factor has modulus bounded below by $c(1+|N-j|+|\xi|)$ and each negative-root factor by $c(1+j+|n|)$, for large $N,j$. Meanwhile
$$
 1+j+|n|+|n^2-k j(j+1)|
       \le C(1+j+|n|)(1+|N-j|+|\xi|).
$$
The eight factors give (26) for every imaginary frequency at once. Finitely many low $j$ are controlled by their leading $n^8/2$ term as $N\to\infty$. As a uniform arithmetic check, at $k=1/4$ the four positive-root offsets are in $\pm[7/20,9/25]$ and $\pm[21/20,27/25]$ for **all** $j\ge4096$. Substitution $j=4096+y$ in the four pairs of endpoint polynomials gives coefficients of opposite uniform signs. [Bracket certificates](verify/solution/corner_check.py) At $k=1/10$ all four offsets coincide modulo the spacing. Independent sign certificates locate the four positive roots within $1/16$ of a spacing from shifts $-3,-1,1,3$ for every $l\ge1024$. The real half-spacing weight stays separated from these brackets, including after any imaginary shift. Direct scans through $N=16384$ check the contrast with the exceptional weight against a second, 70-digit operator. [Collision test] [not included: `cone_collision.py`]

One can also check the derivative count in the *entire unequal cone operator*, including the polar axes, without a characteristic approximation. In the original latitude put $d=G'$, $h=G''$, $c=G'''$, $Y=G\partial_z$, $P=n^2+\partial_z G\partial_z$. These letters apply only to this calculation. Right ordering (4) gives $I_{n+1}=\sum a_{jp}Y^jP^p$, with the following nonzero rows:
$$
\begin{array}{c|ccccc}
 j\backslash p &0&1&2&3&4\\ \hline
0&
 n^4[(h-1)^2/2-cd]+2n^2(h-1-cd)/3&
 n^2(14cd-3h^2-h+4)/3&
 h^2/2-3cd+5n^2(h-1)/3 & -h & 1/2\\
1&-cn^2/3&10cn^2/3&-3c&0&0
\end{array}
$$
For the calculation, $\partial_z(aP^p)=a'P^p+(a/G)YP^p$ and $\partial_z(aYP^p)=a'YP^p+a(P-n^2)P^p$. Apply these identities in (4), differentiating $G,G',G'',G'''$ by the jet rule with $G^{(4)}=0$. All denominators involving $G$ cancel. In particular $\deg_n a_{jp}+j+p\le4$, and $Y$ is a smooth invariant vector field at both ends. Changing to the normalized angle used in (25) adds a smooth first-order operator to $P$. This exact formula retains both unequal parameters throughout. A second evaluation compares the table to the unabridged angular derivatives at a nonreal frequency on a mixed Legendre test function. The compactness and monodromy argument (27) supplies the unequal-cone inverse estimate. [Full operator and separate angular test](verify/solution/corner_check.py)

*[Omitted from this document: solution.md lines 438–470: the limiting phases (27a) and the floating-point stress tests of (26) (numerical evidence only).]*

*[solution.md, lines 471–475]*

By Plancherel (26) controls every term $\partial_s^i X_{j_1}\cdots X_{j_h}P^p$ in (24) in weighted $L^2$ by $C\|e^{\lambda_N s}L_0u\|_2$ for invariant $u$. A product of round Killing derivatives has the stated bound also when its output is not invariant. Since $L_A-L_0$ has coefficients tending uniformly to zero in this representation, it can be absorbed on a sufficiently far tail independently of $N$. In particular for invariant functions supported on that tail
$$
              \|e^{\lambda_N s} u\|_2\le C\|e^{\lambda_N s} L_Au\|_2 .     \tag{28}
$$
First take compact support, then truncate functions flat with all their derivatives as $s\to\infty$. Angular integrals in these scalar norms can equally be taken with $dZ$ on $[-1,1]$.

*[Omitted from this document: solution.md lines 476–485: a test on a nonradial solution germ, with (617) (numerical evidence only).]*

*[solution.md, lines 486–501]*

### The nonlinear remainder cannot be flat and nonzero

Take a smooth cutoff $\chi$ on the tail, equal to one for $s\ge T_1$, and write $u=\chi v$. Choose $T_1>0$ and support at $s>0$. For every $\lambda\ge1$ subdivide $[T_1,\infty)$ into disjoint intervals $I$ of length $1/\lambda$. On each rectangle $I\times[-1,1]$ rescale the first variable to a unit interval. Derivatives through order 40 of $v$ on the rescaled rectangles are bounded independently of $I,\lambda$, by affine smoothness and flatness (take sufficiently many derivatives in the coordinate change). On the fixed rectangle $H^{10}$ bounds the $C^8$ norm and $\|v\|_{H^{10}}\le C\|v\|_{L^2}^{3/4}\|v\|_{H^{40}}^{1/4}$. For instance extend from the rectangle by bounded integer-order Sobolev extensions and use Fourier interpolation and embedding in dimension two. Undoing the rescaling costs only fixed powers of $\lambda$, including the Jacobian. By (23),
$$
  \|N(v)\|_{L^2(I\times[-1,1])}\le C\lambda^A\|v\|_{L^2(I\times[-1,1])}^{p},
                         \qquad p=3/2
$$
for fixed finite $A$. The weight $e^{\lambda s}$ varies by only a factor $e$ on each interval. Squaring and summing uses $\sum a_j^p\le(\sum a_j)^p$ for $a_j\ge0$. The finite cutoff strip for $L_Au$ contributes at most $Ce^{\lambda T_1}$. With $B(\lambda)=\max\{e^{\lambda(T_1+1)},\|e^{\lambda s}u\|_2\}$, (28) gives for all large allowed weights
$$
                        B(\lambda)\le C\lambda^A B(\lambda/p)^p .          \tag{29}
$$
It is finite by flatness and nondecreasing since the support lies at positive $s$. Start at a sufficiently large allowed weight $\mu_0$. Take $\mu_j$ to be the largest allowed weight at most $p\mu_{j-1}$. The arithmetic progression in (26) has bounded gap, so $c p^j\le\mu_j\le C'p^j$ for some $c>0$ (choose $\mu_0$ larger than the gap divided by $p-1$). Iterating the logarithm of (29) gives $\log B(\mu_j)\le C''p^j$, since the added terms are bounded by $p^j\sum_{h\ge1}p^{-h}(C+A h\log p)$. Thus $\log B(\mu_j)/\mu_j$ stays bounded. If $u$ were nonzero on sets at arbitrarily large $s$, its weighted norm on one such bounded set would violate this bound as $j\to\infty$. Hence $v=0$ on a collar.

This proves uniqueness from the entire jet. Together with analytic realization of the jets it proves that every smooth affine remainder in the question is real analytic at the horizon it adjoins. The argument uses the repeated Laplacians in the field equation and the invariant spherical harmonic space for the two rotations.

The high-frequency calculations have separate exact checks. The full unequal indicial expression applied to two characteristic oscillatory phases loses all powers from eight down through five; the order-four coefficient survives. A polynomial angular differential operator also gives the predicted limiting convolution along all its bands. [Corner checks](verify/solution/corner_check.py)

*[Omitted from this document: solution.md lines 502–520: the subsection "An affine-flat profile concentrated at a polar axis", with (570) (tests, numerical evidence only).]*

*[solution.md, lines 521–622]*

## Electric charge and angular momenta at global AdS infinity

**What the standard end requires.** One may initially allow an arbitrary smooth real boundary Maxwell source in the usual asymptotically locally AdS expansion. The round conformal metric and bulk supersymmetry already force its field strength to vanish. This implication of charged conformal Killing spinor integrability is known. In detail, Cassani, Klare, Martelli, Tomasiello and Zaffaroni, Eqs. (2.5)–(2.12), derive a charged chiral twistor spinor $\zeta$ on the Lorentzian conformal boundary from the radial and tangential bulk Killing spinor equations. Its null bilinear is the leading boundary vector of $V$. The leading spinor cannot vanish identically: (2.9) would also set its first opposite-weight coefficient to zero. On a radial ray the remaining $O(r_\infty^{-3/2})$ would contradict the radial equation (2.7) with its subleading corrections, since the connection in a radial orthonormal frame has norm at most $1/(2r_\infty)+O(r_\infty^{-2})$ in radial gauge. Radial integration bounds a nonzero spinor norm from below by a positive multiple of $r_\infty^{-1/2}$. [Boundary reduction, Section 2](https://arxiv.org/abs/1207.2181)

The bilinear is nowhere zero here. In the round representative $-dt^2+\ell^2(d\vartheta^2+\sin^2\vartheta\,d\phi_1^2+\cos^2\vartheta\,d\phi_2^2)$, its components depend only on $t,\vartheta$ by torus invariance. In the conformal Killing equation with multiplier $\sigma$, the angular diagonal components give $V^\vartheta\cot\vartheta=\sigma=-V^\vartheta\tan\vartheta$. Hence $V^\vartheta=\sigma=0$ on the interior latitude interval. The mixed equations set both angular coefficients constant and $\partial_\vartheta V^t=0$, and the $tt$ equation gives $\partial_t V^t=0$. Nullness at the two axes gives $|V^{\phi_i}|=|V^t|/\ell$. A nontrivial bilinear therefore has a nonzero constant time component throughout. The inward-axis conventions and future normalization give the Hopf generator used in (18), with angular signs fixed equivalently by (65)–(66) [not included].

The boundary Weyl tensor vanishes for this cylinder. For a nonzero charged chiral twistor spinor, Cassani and Martelli, Eqs. (2.18)–(2.20), give the three complex coefficients of the anti-self-dual boundary gauge curvature as $\Phi_\theta=3\Psi_1$, $\Phi_j=-3\Psi_2$, $\Phi_\omega=\Psi_3$, in terms of its adapted Weyl scalars. All three vanish. The physical real two-form has conjugate self-dual part and consequently vanishes. This argument uses the linear spinor integrability condition, which also excludes a real null electromagnetic field with vanishing quadratic invariants. The flat boundary connection on $\mathbb R\times S^3$ is pure gauge. In the Fefferman–Graham expansion the order-$\rho^2\log\rho$ gauge coefficient is proportional to the divergence of the boundary curvature, and the metric coefficients below its free order and its logarithm are local in the sources. They equal the vacuum coefficients in this representative, with zero metric logarithm, leaving the normalizable data used below. The standard expansion is still required. An independent Clifford check commutes the four first-order twistor equations in a local flat conformal frame, keeping all derivatives of the opposite-chirality spinor free. For real Maxwell fields its matrix has full column rank; allowing a complex field gives a kernel of complex dimension three. [Integrability, Eq. (2.20)](https://arxiv.org/abs/1307.6567) · [Asymptotic coefficients, Eq. (4.25)](https://arxiv.org/abs/1703.04299) · [Weyl and real-curvature checks](verify/solution/energy_check.py)

There is an additional, global test on the examples in the question. It applies to smooth corner data and uses the reconstructed field equations. Take the normalizable, source-free global AdS end (round spatial sphere, boundary gauge field flat) in the angular convention of LNO Sec. 2.5.2. Use the spacetime orientation $dt\wedge dx_1\wedge dx_2\wedge d\phi^1\wedge d\phi^2$. Write
$$
 Q=\int_{S^3_\infty}\star F,\qquad L_i=\int_{S^3_\infty}\star d m_i^\flat,
 \qquad c=\frac{\ell}{2\sqrt3},\qquad K_0=\frac{16\pi^2}{\sqrt3}.
$$
These are raw fluxes. The surfaces are oriented outwards on a spatial slice. Let $Q_R,\boldsymbol L_R$ be the corresponding fluxes at infinity of the spherical CCLP solution with the given horizon parameters, using its two incident primitive rotations in their listed order. Put $u=(\alpha+\beta)/2,\ d=(\alpha-\beta)/2$ and
$$
\begin{split}
 Q_R&=\frac{\pi^2\ell^2}{3\sqrt3}\left[\frac{(1+\alpha+\beta)^2}{\alpha\beta}-9\right],\\
 (L_R)_1&=\frac{2\pi^2\ell^3}{27\alpha^2\beta}
 [27d^3+27d^2u+9du^2+36du+9d-7u^3+12u^2-3u-2],\\
 (L_R)_2(\alpha,\beta)&=(L_R)_1(\beta,\alpha).
\end{split}                                                        \tag{14}
$$

For the lens with middle rod $(1,q)$ define $B=(0,c)^t$, $C=(qc,0)^t$, $D=(B+C)/3$ and $M_1=\left(\begin{smallmatrix}1&0\\1&q\end{smallmatrix}\right)$. Let $Q_T=-2q\pi^2\ell^2/(3\sqrt3)$. Then
$$
 Q=Q_T+\frac{Q_R}{q},\qquad
 \boldsymbol L=4D Q_T+\frac{M_1^{-1}\boldsymbol L_R+4B Q_R}{q}.       \tag{15}
$$
For the two spherical horizons use $q=1$ in these definitions. Sum the reference terms in (15) over both horizons, inserting $M_2=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$ and $C$ for $M_1$ and $B$ at the second one. Include $Q_T,4D Q_T$ once. The rod size $a$ drops out.

**Stokes argument.** With $(p_i)$ from (2), the two magnetic potentials in the interior are
$$
 \Psi_i=\tfrac{\sqrt3}{2}f\omega_i+c(p_i+1),\qquad d\Psi_i=-\iota_{m_i}F.
$$
For an open rod with inward primitive vector $v$, $v\cdot p=-1$ follows by taking a facet coordinate and using $U_{11}=2x_1+O(x_1^2),\ U_{12}=O(x_1)$. Regularity gives $v\cdot\omega=0$. Thus $v\cdot\Psi=c(v_1+v_2-1)$. At infinity $\Psi$ tends to a constant because the leading tangential field strength vanishes. Its two components are zero on the respective semi-infinite rods, hence $\Psi_\infty=0$. The normalizable falloff gives the same limit with tangential derivatives and finite electric flux density. This construction uses smooth scalar potentials on the orbit interior and their boundary limits. It requires no global vector potential on the slice.

Pull back to a torus-invariant section of the stationary orbits. On $t=\mathrm{const}$ the magnetic field is $d\Psi_i\wedge d\phi^i$. On a tilted section it can also have a moment-plane component, which leaves its wedge square unchanged. Maxwell's equation gives
$$
 d\star F=-\tfrac{2}{\sqrt3}F\wedge F,\qquad
 Q-\sum_H Q_H=K_0\int_{\mathcal P}d\Psi_1\wedge d\Psi_2.           \tag{16}
$$
Here $\mathcal P$ is the oriented orbit region with small horizon arcs cut out and a large outer arc inserted, followed by the boundary limits. Axis tubes give zero as spacetime flux surfaces, by smoothness. The oriented boundary order in the moment plane goes from the first semi-infinite rod towards the horizons. The line integral of $\Psi_1d\Psi_2$ is the signed area including multiplicity even if the image overlaps.

For a rotational Killing field the Killing identity is $\nabla_\mu(dm_i^\flat)^{\mu\nu}=-2R^\nu{}_{\lambda}m_i^\lambda$. On a stationary slice the Einstein equation therefore gives
$$
 d\star dm_i^\flat=-4 d\Psi_i\wedge\star F.
$$
For example, in coordinates adapted to the section the spatial four-form on the left has coefficient $2\sqrt{|g|}R^t{}_i$ and $R^t{}_i=-2 F^{ta}\partial_a\Psi_i$. The cosmological and metric-trace terms vanish since $dt(m_i)=0$. Consequently
$$
 L_i-\sum_H\int_H(\star dm_i^\flat+4\Psi_i\star F)
 =4K_0\int_{\mathcal P}\Psi_i\,d\Psi_1\wedge d\Psi_2 .            \tag{17}
$$
The integration at infinity of $\Psi_i\star F$ tends to zero. As for (16), the right side reduces by Stokes to a boundary line integral in the magnetic plane, now computing its first moment. For example one can use $\Psi_1^2 d\Psi_2/2$ and $-\Psi_2^2 d\Psi_1/2$ for the two primitives.

The three rod lines in that plane are $\Psi_1=0$, $\Psi_1+q\Psi_2=qc$, $\Psi_2=0$. Replace each horizon momentarily by the intersection of its two lines. The closed boundary path is then $0,B,C,0$, of signed area $-qc^2/2$ and centroid $D$. Traversing a straight rod line with backtracking leaves these integrals unchanged. To restore a horizon, replace its virtual vertex by its actual arc and the two connecting straight segments along the rod lines. The difference is a closed loop. On the spherical angular cover it is precisely the magnetic loop for the reference black hole, translated by the vertex and transformed linearly by $M^{-1}$. Indeed $m^{\rm incident}=M m$ and the differential of each incident potential is $-\iota_{m^{\rm incident}}F$. The pullbacks of $F,\star F,\star dm^\flat$ to the horizon cross-section are determined by the near-horizon limit. To see this, use Gaussian null coordinates and the scaling $(v,\lambda,y)\mapsto(v/\epsilon,\epsilon\lambda,y)$. It fixes $(v,\lambda)=(0,0)$ pointwise with identity tangential derivative on the section, preserves each rotation, and its metric and field converge smoothly there. Exterior differentiation and Hodge duality commute with this limit. The two constants in the magnetic potentials are then fixed by the values on the two rods, giving $\Psi=P+M^{-1}\Psi_R$ with $P=B$ or $C$. Limits using a stationary section at fixed radius agree with regular cross-sections: $\star F(V,m_1,m_2)=\star dm_i^\flat(V,m_1,m_2)=0$ in the circular chart, and the scalars are invariant under time and angular translations. Equivalently one can use a section meeting the horizon in Gaussian null coordinates from the start. [Near-horizon data and reference metric, LNO Sections 2.3–2.4 and App. B](https://arxiv.org/abs/2208.00896)

The horizon fluxes on the original lattice are divided by $\det M$ relative to the cover. Areas have the same Jacobian. Their first moments transform as a vector by $M^{-1}$ and acquire the vertex times the area. In (17) the horizon term $4\int_H\Psi_i\star F$ supplies the translation of the *horizon* electric charge as well. Adding the two terms gives $4P Q_R/\det M$. This proves (15) for both configurations with arbitrary smooth near-horizon parameters.

**Evaluation and independent checks.** Here are details for reproducing (14). Set $\ell=1$ in the evaluation and take $r$ to be one quarter the squared radial coordinate in LNO Appendix B, $z=\cos\vartheta$. Use the coframe $dt,dr,dz,\sigma=d\psi+z\,d\chi,d\chi$ with $d\psi=d\theta_1/\alpha+d\theta_2/\beta$, $d\chi=-d\theta_1/\alpha+d\theta_2/\beta$. Put $\delta=u+dz$ (the product $d\,z$ here), $G=(1-z^2)\delta$, $V=r+4r^2$. In (1) of LNO one has
$$
\begin{split}
 h&=dr^2/V+r\,dz^2/G+V\sigma^2+rG\,d\chi^2,\quad
 f^{-1}=1+(1-u-3d\,z)/(12r),\quad \omega=W\sigma+Y\,d\chi,\\
 W&=2r+(1-\delta)/2-(6\delta-\alpha^2-\beta^2+\alpha\beta-4u-1)/(48r),\\
 Y&=d(1-z^2)(1-\delta/(4r))/2 .
\end{split}
$$
For a one-form with coefficients $b_t,b_\sigma,b_\chi$ in those three slots, $\star db$ on $r,t$ constant has $dz\,d\psi\,d\chi$ coefficient
$$
 r\left[\left(V/f^2-fW^2-fVY^2/(rG)\right)\partial_r b_t
       +fW\partial_r b_\sigma+fVY\partial_r b_\chi/(rG)\right].
$$
This follows from $\sqrt{|g|}=r/f$ and the inverse time row. Substitute the axis-regular Maxwell potential, namely $\sqrt3 f(dt+\omega)/2+c[(u-1-6r)\sigma-3d(1-z^2)d\chi/2]$, or $b=g(m_i,\cdot)$. At infinity the electric density is $\sqrt3[(1+2u)^2-9\alpha\beta]/144$. The first rotational density is $(1-z)/(216\alpha)$ times the square bracket in $(L_R)_1$ in (14). The second follows by $d,z\mapsto-d,-z$. Integrate $-1\le z\le1$ and multiply by $8\pi^2/(\alpha\beta)$. Dimensions restore the factors $\ell^2$ and $\ell^3$. The companion code extracts the Laurent coefficients, including all potentially divergent terms.

In particular when $\alpha=\beta=k$, set $g(k)=(1-k)(5k+1)/k^2$. Then $Q_R=\pi^2\ell^2g(k)/(3\sqrt3)$ and each $L_R=-2\pi^2\ell^3(1-k)^2(7k+2)/(27k^3)$. A second calculation directly inverts the GR time-angular metric block. At *every* radius the magnetic arc traverses $(0,2h)$ to $(2h,0)$ where $h$ is the axis-regular $\sigma$ coefficient of the gauge potential divided by $k$. The exact differences of the fluxes from their values at infinity obey (16)–(17) with signed area $-2h^2$ and centroid $(2h/3,2h/3)$. Separate explicit polygon tests use two lens orders and two different spherical horizons. A further check uses an independent five-dimensional coordinate metric and numerical quadrature of the actual magnetic arcs and inner-surface fluxes at unequal rotation. [Exact flux and polygon calculations](verify/solution/global_charges.py) · [Independent unequal-rotation shell integrals] [not included: `flux_crosscheck.py`]

## Exclusions from boundary time delay and positive energy

In this section the standard global AdS boundary condition includes normalizable smooth falloff relative to vacuum with a round Einstein cylinder and vanishing leading Maxwell field. Use the vacuum-subtracted Hamiltonian mass $E$, $J_i=L_i/(16\pi G_5)$ and the nonrotating boundary time $T$. For the causality result it suffices to have **no bulk time advance** between boundary points. Below we give the justification for a regular causal toric exterior with a smooth conformal end and smooth degenerate horizons. Equivalently, the argument can use strong causality and compact causal diamonds of the conformal exterior with its timelike boundary. The spin inequality has the usual additional hypotheses of an asymptotically AdS spin initial data set with a weakly trapped horizon boundary. These qualifications specify the global regularity entering the bounds.

**Boundary charge normalization.** In the convention of (14)–(15) the supersymmetric relation is
$$
        16\pi G_5 E=2\sqrt3\,Q-(L_1+L_2)/\ell.                    \tag{18}
$$
Here the timelike supersymmetric generator is normalized as $V=T-(m_1+m_2)/\ell$. One can fix this sign already in the vacuum in the chart of LNO Eq. (70): $U=2\operatorname{diag}(x)+4xx^t/\ell^2$, $f=1$, and $F=0$ gives $\omega_i=2x_i/\ell$ after fixing its rod constants. Thus the static angles are $\phi^i-t/\ell$. The generator and its boundary spinor are those of this standard AdS end. The supersymmetric Ward identity gives a state-independent linear relation between the Hamiltonian of this spinor bilinear and the Maxwell charge. In detail, in Papadimitriou Eqs. (6.35)–(6.41) subtract the pure AdS identity with the same boundary metric, flat connection and boundary spinor. The source terms cancel, the antisymmetric divergence integrates to zero on $S^3$, and the current bilinear multiplying the charge is constant on the round Hopf background. The charge for a rotation is the angular momentum with the usual relative minus sign to time in the Hamiltonian. The vacuum-subtracted boundary stress charge agrees with the electric-Weyl and Hamiltonian charges: the counterterm difference is a state-independent boundary term, and a normalizable Maxwell field has no leading stress contribution to this comparison. [Supersymmetric Ward identity](https://arxiv.org/abs/1703.04299) · [Comparison of asymptotically AdS charges](https://arxiv.org/abs/hep-th/0503045) · [CCLP BPS relation, Eq. (13)](https://arxiv.org/abs/hep-th/0506029)

To fix the remaining coefficient and its sign without a gauge normalization ambiguity, one spherical charged solution suffices. In (11) put $\ell=1$, $s=4$, $h_0=(1-k)/12$, $\mathcal R^2=4(r+h_0)/k$. For $T=V+m_1+m_2$ one has
$$
 g(T,T)=-f^2(1+2W/k)^2+4V_r/(k^2 f),\qquad
 g^{\mathcal R\mathcal R}=r^2(1+4r)/[k(r+h_0)^2] .
$$
Write these as $-1-\mathcal R^2+\mu/\mathcal R^2+O(\mathcal R^{-4})$ and $1+\mathcal R^2+b/\mathcal R^2+O(\mathcal R^{-4})$. Integration to Fefferman–Graham radius $\rho$ gives $\mathcal R=1/\rho-\rho/4-b\rho^3/8+O(\rho^5)$. The order-four change of the conformal time-time metric coefficient from the vacuum is $\mu+b/4$. The vacuum-subtracted stress tensor in boundary dimension four is $4/(16\pi G_5)$ times that change. Hence $16\pi G_5E=8\pi^2(\mu+b/4)$. Substitution gives $16\pi G_5 E=2\pi^2(1-k)(31k^2+19k+4)/(27k^3)$, and (14) gives exactly $16\pi G_5 E+2 L_R=2\sqrt3 Q_R$. Restoring units proves (18) in the chosen conventions. [Exact normalization check](verify/solution/energy_check.py)

**A spin-independent angular bound.** No bulk time advance implies
$$
                     \ell E\ \ge\ \max(|J_1|,|J_2|).               \tag{19}
$$
Page, Surya and Woolgar's near-boundary null-curve calculation gives positivity of the Ashtekar–Magnon mass in a round conformal frame from nonnegative time delay. Their Eqs. (7)–(12) use a weighted mean over null geodesics up to boundary time $\pi\ell$. Vanishing matter flux makes the mass constant on the cuts. Here $F_{\rho i}=O(\rho)$, $F_{ij}=O(\rho^2)$ in smooth conformal coordinates and the physical Maxwell stress is $O(\rho^4)$, adequate for their boundary condition in five dimensions. Boundary causality, the Weyl-charge prescription and the zero matter flux apply in every global AdS conformal frame. In particular, take the time generator in $\mathfrak{so}(2,4)$ to be the oriented negative two-plane, with the angular generators in the spatial 12 and 34 planes. Apply two boosts of rapidity $s$, one to the first time direction and axis 1, the other to the second time direction and axis 2. The resulting charge is
$$
              \cosh^2(s)\ell E\ \pm\ \sinh^2(s)J_1 .
$$
The mixed boost charges vanish by invariance under the two rotations, since their spatial indices transform as vectors. The relative sign can be chosen by reversing a boost. This is the exterior product of the two boosted unit time directions, so it is an ordinary time translation in the new conformal frame, with the same normalization. Divide its nonnegative charge by $\cosh^2(s)$ and take $s\to\infty$. Repeat in plane 34. This proves (19). [Boundary time delay and mass](https://arxiv.org/abs/hep-th/0204198)

*[Omitted from this document: solution.md lines 623–628: the averaged angular bound (19a), not used.]*

*[solution.md, lines 629–650]*

**Temporal stationary slices.** In this circular timelike chart, absence of closed timelike curves already forces $dt$ to be temporal everywhere in the exterior. This rules out a possible irrational null direction of a torus with positive semidefinite Gram matrix. In the free region the rotational Gram matrix is nonnegative: a negative direction would be approximated by a rational timelike direction on the same torus. Hence $u=-g^{tt}=\det g(m_i,m_j)/\det U\ge0$, and $u\ge0$ at regular axes by continuity of stationary time. It is positive near infinity. We verify the strong minimum principle needed to exclude zeros of $u$.

Set $K=\nabla t$, so $g(K,V)=1$. In circular coordinates $\Box t=0$ by the block form and Killing invariance. Its Hessian has only mixed moment/Killing blocks, by the same block form. For two orthonormal moment directions $e_a$ set $B_a=\nabla_{e_a}K$ in the Lorentzian Killing block. Then $(\nabla^2t)_{\mu\nu}(\nabla^2t)^{\mu\nu}=2\sum_a g(B_a,B_a)$. Near any point with $u=0$ choose a bounded null vector $l$ in the plane of $V,K$, normalized by $g(l,K)=-1$. It can be taken smoothly since $g(K,V)=1$ and $V$ is timelike. Write $B_a=B_a^\perp+b_aK+c_a l$ with $B_a^\perp$ perpendicular to that plane. The coefficient $b_a=-g(B_a,l)$ is locally bounded, and
$$
 g(B_a,B_a)=|B_a^\perp|^2+u b_a^2+2 b_a g(B_a,K),
 \qquad 2g(B_a,K)=-e_a(u).
$$
These bounds are uniform up to a regular axis, since unit moment directions belong to the positive definite $V^\perp$ and the Hessian of the smooth stationary time is bounded there. The electrovac Ricci tensor has $R(K,K)\ge0$ for causal $K$: in a frame of a unit timelike vector it gives $4/\ell^2+4|\mathbf E|^2/3+2|\mathbf B|^2/3$ with the two-form norm for the spatial magnetic field, and one takes a limit for null vectors. The Bochner identity gives
$$
                    \Box u=-2(\nabla^2t)^2-2R(K,K)\le C|du|
$$
near a zero, first in the free region and then by continuity. On stationary scalars $\Box$ is uniformly elliptic locally on the four-dimensional quotient by the timelike $V$ (principal metric $f h^{-1}$), including in regular Cartesian polar charts. The norm on the right can be any smooth auxiliary norm there. A nonnegative solution of this inequality cannot touch zero at the boundary of its positive set inside the quotient. Indeed take an interior positive ball tangent to that zero set in a coordinate neighborhood. On its outer annulus $w=e^{-A|x-x_0|^2}-e^{-A R^2}$ has $\Box w>C|dw|$ for large $A$ by uniform ellipticity. Comparison with a small positive multiple of $w$ gives a nonzero inward derivative at the contact, contradicting $du=0$ there. Connectedness now gives $u>0$ throughout. This argument only uses a regular nonperiodic stationary time in the toric chart, timelikeness of $V$ and absence of closed timelike curves.

We next justify the weak time-delay hypothesis in this setting. Near a smooth horizon, Gaussian null data (LNO Eqs. (47),(50),(61)) give $-g^{tt}\asymp r^{-2}$ and $g^{rr}=O(r^2)$, uniformly on the horizon angle. For the first estimate the ratio of the two angular determinants remains strictly positive at each polar axis by regularity: equivalently $\det(\gamma+hh^t/\Delta^2)/\det\gamma=1+|h_{\mathrm{ang}}|^2/\Delta^2$ in (50), bounded on the section. The second follows from $g^{rr}=f U^{rr}_{\rm moment}$, where the radial component of the inverse Hessian is $O(r)$ and $f=O(r)$. There is no radial shift. Thus $|dr/dt|\le\sqrt{g^{rr}/(-g^{tt})}\le C r^2$ for causal curves. No curve from a compact set approaches a horizon in a bounded interval of $t$. With a smooth timelike conformal infinity included, finite strips away from the finitely many horizon ends are spatially compact. The temporal coordinate implies strong causality and gives closed causal diamonds by the limit-curve argument on these compact sets (causal velocities in any auxiliary metric are bounded on each compact strip when parametrized by $t$).

Suppose a strict shortcut existed in this completed exterior. There would be an open set of pairs $(p,y)$ of a starting boundary event and a spatial end point on $S^3$ for which the earliest arrival precedes the boundary light cone. Indeed a slightly later arrival still beating the boundary light cone is timelike accessible, an open condition. Compact diamonds give an earliest causal curve for each such pair. Its endpoints are achronally related. The timelike conformal boundary is totally geodesic in a geodesic defining function (the first normal derivative of the tangential metric is zero). A fastest curve beating the boundary light cone is therefore an interior null geodesic except for its endpoints, transverse there. One local justification is to reflect the conformal metric across the boundary. The reflection is $C^2$ in this gauge and folds any timelike deformation back into the allowed side. An achronal segment in the half-neighborhood is thus a null geodesic also in the double, since a timelike relation in the double folds to a timelike relation in the half. An interior contact tangent to the boundary would make the geodesic remain there by uniqueness. The same observation excludes glancing departure or return.

This geodesic is complete in physical affine parameter at both conformal endpoints. Along any such achronal geodesic $R_{ab}k^ak^b$ must vanish everywhere. For completeness, take parallel orthonormal screen fields on any long segment, multiply all by the same compactly supported cutoff $b$, and sum their null index forms. Absence of conjugate points gives $0\le\int [3(b')^2-b^2 R_{ab}k^ak^b]$ in affine parameter. Take $b=1$ on a fixed segment and let its two transitions have length tending to infinity. The curvature term is nonnegative by the Maxwell null energy condition. This forces its integral to vanish on every fixed segment. This is the weak focusing part of the gravitational time-delay argument. [Gao and Wald, Sec. 4](https://arxiv.org/abs/gr-qc/0007021)

At almost every bulk point $F\ne0$. Indeed the previously proved interior analyticity of $g$ in moment coordinates, followed by (10), gives analytic electrovac fields on the free orbit region; $F$ is nonzero somewhere since $d(\iota_V {\cal A})=(\sqrt3/2)df$ and $f$ approaches zero at the horizon and is positive outside. The axes have measure zero. At a point with $F\ne0$, the null directions with $R_{ab}k^ak^b=0$ have measure zero on the sphere of directions. This is the zero set of a nonidentically zero real polynomial restricted to the sphere: if the Maxwell quadratic $F_{ac}F_b{}^c k^ak^b$ vanished on the whole null cone, its symmetric matrix would be proportional to the metric (test $k=(1,n)$ for every spatial unit $n$). Its rank is at most four because a skew five-dimensional matrix is singular. Proportionality therefore forces the quadratic to vanish identically, whence first the electric and then the spatial components of $F$ vanish. By Fubini, the exceptional set in the eight-dimensional bulk bundle of projective future null directions has measure zero.

The incoming boundary data $(p,[k])$ for transverse rays form a seven-dimensional section of the null geodesic flow. Smooth local flow boxes carry these data times a small positive parameter interval diffeomorphically into the interior direction bundle. The boundary data of rays on which the null Ricci contraction is identically zero have measure zero: in each flow box their product with the interval lies in the exceptional bulk set (one can equivalently intersect the closed zero conditions at countably many rational times). On transverse first-return charts, the map from this section to $(p,y)$ is smooth by the implicit function theorem. Its image of a null set is null in dimension seven, also after covering the return charts countably. It cannot cover an open set of $(p,y)$. This contradicts the putative shortcuts. This argument establishes the weak time delay needed for (19) without postulating generic curvature on *every* null ray.

*[Omitted from this document: solution.md lines 651–653: the paragraph "The spin bound", which applies Chruściel–Maerten–Tod to obtain the spin bound used only for (21). (21) is not used by the claimed theorem (Part I, §I.2).]*

*[solution.md, lines 654–670]*

For the lens diagram an ordinary spin structure exists for **even $q$**. On the free torus the base of the orbit fibration is contractible. Use the two angle-coordinate vector fields and a trivialization of the orbital normal plane to frame this region. A spin structure there has two monodromy signs. In this frame extension across a regular axis requires sign $-1$ along its collapsing primitive circle: the polar frame makes one full rotation in the normal disk. Conversely that sign fills the polar disk, the other circle being a spectator. The two semi-infinite axes force both signs negative. The middle vector $(1,q)$ then has sign $(-1)^{1+q}$, as required exactly for even $q$. At a smooth corner the two rod circles form an integral basis and the two polar extensions give the smooth bidisk structure; equivalently a deleted point in real dimension four adds no spin obstruction. The horizon is an end or a collar boundary. Ordinary spin is used only for this stronger inequality. The bosonic charge identities and the causal inequality (19) allow a charged spinor on a spin-$c$ spacetime.

**Parameter consequences.** At an equal-parameter lens set $S=\pi^2\ell^2/(3\sqrt3)$, $g(k)=(1-k)(5k+1)/k^2$. Equations (15) and (18) yield
$$
 Q/S=g(k)/q-2q,\qquad L_2=4cS\,[g(k)/q-2q/3].
$$
The component $\ell E\ge -J_1$ of (19) is equivalent to $2\sqrt3\,\ell Q\ge L_2$. Therefore
$$
              g(k)\ge \tfrac83 q^2.                                \tag{20}
$$
On a spin slice $\ell E\ge -J_1+J_2$ similarly gives $\sqrt3\,\ell Q\ge L_2$, hence
$$
              g(k)\ge \tfrac{14}3 q^2.                              \tag{21}
$$
These conditions hold on equal near-horizon data even if the remainder is only smooth, under the respective global hypotheses. For unequal data, (14)–(19) supply the corresponding explicit test.

For a smooth affine lens horizon remainder the corner uniqueness, indicial and reflection results force equality of the two parameters and $k\ge k_{\rm o}>2/7$. Since $g$ strictly decreases and $g(2/7)=85/4<24$, (20) excludes **all $q\ge3$** on this three-rod family. For $q=2$, (21) forces $71k^2-12k-3\le0$, hence $k<31/100$. The only odd resonance below $31/100$ is $k_{\rm o}$. In fact for $n\ge4$, $l\le n$, $X/n\ge4-5(31/100)$ in (6), so $3X^2>10Vn^2$ and the remaining terms have positive total as before. At $n=1,2,3$ the four low polynomials already listed have only the one root in $[2/7,31/100]$ by exact root counting. Thus a completed $L(2,1)$ with smooth affine remainder in this configuration would have precisely the near-horizon parameter of the local odd branch (1) [not included], nonzero odd amplitude by the reflection argument, and positive radial scale by (22a) [not included].

*[Omitted from this document: solution.md lines 671–709: the q=2 charge point, the double spherical bound (22), and the subsection "The radial Taylor coefficient at an event horizon" with (22a). They are not claimed.]*

*[solution.md, lines 710–792]*

## Charged energy on the complete stationary spin-$c$ slice

There is a stronger constraint on the two requested exteriors, including the nonspin double horizon. On the regular causal stationary slices considered here the two charged AdS inequalities hold:
$$
 16\pi G_5 E-2\sqrt3\,Q\ \ge\ |L_1+L_2|/\ell,\qquad
 16\pi G_5 E+2\sqrt3\,Q\ \ge\ |L_1-L_2|/\ell .                     \tag{56}
$$
In particular supersymmetry (18) forces $L_1+L_2\le0$ and $2Q\,\sqrt3\,\ell\ge\max(L_1,L_2)$. For the three-rod lens this gives (20) directly. Thus the exclusion of $q\ge3$ and the sharper two-sphere result (57) [not included] also have a proof independent of the boundary time-delay estimates (19)–(19a) [(19a) not included]. Rallabhandi derives the local Nester identity and the round-end matrix for these inequalities, with a global exact-Maxwell hypothesis. The periods (33) violate that hypothesis. The following argument uses the canonical charged bundle, triviality at the round end, and maximality and completeness of the stationary slice to justify (56). It uses the adjoint connection discussed in that paper after Eq. (A.16). [Rallabhandi, Sections 2, 5 and Appendix A](https://arxiv.org/abs/2508.19108)

**Slice and boundary spinors.** Set $\ell=1$ temporarily. Take the stationary $t=\mathrm{constant}$ slice. Its positive definite metric follows from the temporal-slice proof after (19a) [not included]. Its ADM shift is a sum of the two angular Killing fields with orbit-space coefficients, hence has zero spatial divergence. Stationarity of the spatial volume therefore gives $\operatorname{tr}K=0$ for its second fundamental form. The slice is complete. At a horizon its inverse radial metric is $fU_{rr}=O(r^2)$ since the shift has zero radial component, so length to the horizon diverges at least logarithmically. The AdS end is complete and the open rods and nuts are regular interior sets in their polar charts. Finite spatial strips away from these ends have compact closure. At the round end a stationary, torus-invariant geodesic defining function has normal flow in the moment directions by circularity. Thus the constant-time slice there agrees with the one defined using nonrotating boundary time and this normal flow. Its extrinsic curvature decays faster than $e^{-x}$ in the proper radial coordinate $x=-\log\rho_{\rm FG}$, since it agrees with the time-symmetric vacuum to normalizable order.

On the timelike exterior the determinant of the canonical spin-$c$ bundle or its conjugate has real curvature $2\sqrt3 F$ in these units after the exact timelike term in (10) is added to the Ricci connection. Indeed $2\sqrt3 F=\mathcal R+3d[f(dt+\omega)]$. The discussion at (33) identifies this class on every two-cycle. The spin-$c$ covariant derivative has gauge term $i\sqrt3\mathcal A$ up to the choice of conjugation and orientation. The positive definite slice spinor bundle uses the same lift, with its normal furnishing the time Clifford matrix. The determinant is trivial on the end $(x_0,\infty)\times S^3$. Fix there the spin structure of $S^3$ and a spatial gauge with zero boundary value. Closed leading gauge differences are exact there. Every background AdS Killing spinor in that end trivialization is consequently an admissible *end section*. Multiplying by a cutoff supported in the end extends it by zero as a smooth section $\Phi$ of the global charged bundle. This extension need not be nonvanishing. All integrated currents below are invariant under the phases relating local gauges. Spatial flux through an interior two-cycle creates no global potential in this proof.

**Density for the Witten operator.** In Rallabhandi's Clifford convention $(\gamma^0)^\dagger=\gamma^0$, $(\gamma^i)^\dagger=-\gamma^i$, take $\gamma^4=\gamma^0\gamma^1\gamma^2\gamma^3$. Write $\nabla$ for the supercovariant connection (5.9) there including $i\gamma_a/2$, and $\mathscr D=\gamma^i\nabla_i$. The gauge-invariant pointwise Lichnerowicz identity (2.10) has zeroth-order matrix zero by the source-free Einstein–Maxwell–Chern–Simons equations, as in Eqs. (5.23)–(5.26) of that paper. In particular for compactly supported spin-$c$ sections the integrated identity is $\|\mathscr D u\|_2^2=\|\nabla u\|_2^2$. It is local in a unitary trivialization, so applies on this bundle.

Here are details of the adjoint needed for a slice with cylindrical horizon ends. Denote its orthonormal electric and magnetic components by $E_i^{\rm em}=F_{i0}$ and $B_{ij}^{\rm em}=F_{ij}$. The contracted spatial Maxwell term in $\mathscr D$ is
$$
 \frac{1}{2\sqrt3}E_i^{\rm em}\gamma^i\gamma^0
 -\frac{1}{2\sqrt3}B_{ij}^{\rm em}\gamma^{ij}.
$$
The first part is Hermitian and the second skew-Hermitian. The intrinsic spin-$c$ Dirac operator is formally self-adjoint, and the extrinsic contraction is proportional to $\operatorname{tr}K=0$. The constant from the cosmological term in the contraction is $-2i$. It follows that $\mathscr D^*=\gamma^i\nabla'_i$ with data $(-K,E^{\rm em},-B^{\rm em})$, cosmological spinor term $-i\gamma_i/2$, and the **same** spin-$c$ gauge connection. Locally the latter can be viewed as simultaneous reversal of the gauging sign and of the spatial potential of the primed Maxwell field. All constraint equations needed by the local identity hold for the primed data. The Hamiltonian constraint is even in the changed fields, both the momentum constraint and Poynting vector reverse sign, and the Gauss constraint contains a magnetic wedge square, invariant under this reversal. The spatial Bianchi identity is preserved. In the Lichnerowicz matrix the gauge curvature and the term linear in the gauging still cancel. Thus $\|\mathscr D^* u\|_2^2=\|\nabla' u\|_2^2$ for compact sections. The companion Clifford calculation checks both zero matrices and the formal adjoint for arbitrary symbolic electric and magnetic components. The connection acts on the same bundle in every gauge. [Clifford and charge certificates](verify/solution/charged_bound.py)

The range of $\mathscr D$ on compactly supported smooth sections is dense in $L^2$. Indeed an $L^2$ element $\xi$ orthogonal to this range is a weak solution of $\mathscr D^*\xi=0$, hence smooth by interior Dirac ellipticity. Completeness gives compactly supported distance cutoffs $\chi_R$ equal to one on the radius-$R$ ball and with $|d\chi_R|\le 2/R$. Lipschitz cutoffs suffice by compact Sobolev approximation. The primed identity gives $\|\nabla'(\chi_R\xi)\|_2=\|\gamma(d\chi_R)\xi\|_2\le 2\|\xi\|_2/R$. Hence $\nabla'\xi=0$. On the round end the norm of the nonunitary part of the primed radial connection in a unitary spatial frame is bounded by $1/2+o(1)$, from the cosmological term, decaying extrinsic curvature and orthonormal Maxwell components. A nonzero parallel section would therefore have norm bounded below by $c e^{-3x/4}$ on an angular patch for all large $x$, by radial integration. The end volume grows as $e^{3x}dx$ times the round angular measure, contradicting $L^2$. Parallel transport gives $\xi=0$ globally, which proves density. Equivalently the primed constraint data arise by a local reversal of stationary time orientation accompanied by reversal of the Maxwell two-form, preserving the Chern–Simons equation under orientation reversal. This density proof uses no finite-horizon boundary condition.

For the section $\Phi$ just constructed, $\nabla\Phi$ is in $L^2$. Its asymptotic growth before differentiation is $O(e^{x/2})$. Normalizable Maxwell field and metric data give connection differences of order $O(e^{-3x})$ or smaller from the AdS Killing spinor connection on the end in the chosen gauge. Choose compact sections $\psi_j$ with $\mathscr D\psi_j\to\mathscr D\Phi$ in $L^2$. Integrating the unprimed identity on $\Phi-\psi_j$ gives exactly the same Nester flux at infinity for every $j$ and zero horizon-end flux. Its lower bound is $-2\|\mathscr D(\Phi-\psi_j)\|_2^2\to0$. This proves nonnegativity for **every** external AdS Killing spinor. The end calculation is that of Rallabhandi's Corollary 5.2.1 and Eq. (5.43). Integration by parts cancelling the boundary magnetic and gauge terms uses only the end trivialization. The orthonormal magnetic and gauge fields decay faster than $e^{-2x}$ as required there. Both linear and boost vector charges vanish by the two rotations. With $\ell=G_5=1$ the electric contribution in that normalization is $\sqrt3 q_e/2$ with $q_e=Q/(4\pi)$. The two commuting angular Clifford matrices correlate the relative rotational signs with the electric sign. Equivalently one can fix the orientation of the sum entry by the spherical supersymmetric reference with $Q>0$, $L_1=L_2<0$ in (18): its parallel spinor has zero flux. Restoring units gives (56).

## The three-rod lens is excluded at every order

**Theorem.** Under the smooth affine remainder, regular causal exterior and round source-free AdS end of the problem, there is no solution on $x_1,x_2\ge0$, $x_1+q x_2\ge a>0$ with an $L(q,1)$ horizon at $x_1=0$ and a regular nut at the other vertex, for any $q\ge2$. This includes nonrational potentials and every amplitude and rod size. For two horizons on a primitive three-rod diagram, only orders $(1,1)$ and $(1,2)$ remain up to axis exchange. In the latter case both horizon parameters are fixed in (94) [not included]. For the general single-lens problem the earlier 33 combinations in (78) [not included] reduce to 32, and each remaining order-two diagram is nonspin. The time-delay estimate (302) [not included] below excludes both nonspin order-two diagrams and leaves 30 combinations.

**A scaled spinor test.** Let $\mathcal M=16\pi G_5 E$, with $Q,L_i$ as in (14). On an ordinarily spin, complete maximal stationary slice of (56), for every $0\le c\le 1/2$ one has
$$
 \mathcal M\ \ge\ 2\sqrt3\,c\,|Q|
          +\sqrt{1-c^2}\,\frac{|L_1|+|L_2|}{\ell}.                  \tag{91}
$$
The physical Maxwell field can have nonzero magnetic periods. The test spinor in (91) uses only the electric part of this field and the ordinary spin structure. A spin-$c$ variant below is needed for the order-three mixed pair.

In the local calculation set $\ell=1$. Write $K$ for the physical second fundamental form, $e$ for the physical electric one-form and $B$ for the spatial Maxwell two-form in an oriented orthonormal frame, with $|B|^2=\sum_{i<j}B_{ij}^2$. Let $p_i=B_{ij}e_j$, $P=B_{12}B_{34}-B_{13}B_{24}+B_{14}B_{23}$. Use auxiliary data $(tK,ue,vB)$ in the spatial spinor connection of (56). Use a spin-$c$ determinant connection with curvature $2i\sqrt3\,vB$ in these units. For $v=0$ this uses the ordinary spin bundle with flat determinant. More generally this lift exists provided $v(a_i+b_i-1)$ is integral and congruent to $a_i+b_i-1$ modulo two on every finite rod. Indeed (33) is the full period lattice and $H_1=0$, so integral second cohomology is torsion-free. The difference of the desired determinant class from the canonical one is twice an integral class under this condition. Tensor the canonical spin-$c$ bundle by the associated line bundle, and change the determinant connection by a global one-form to give the prescribed curvature. On the simply connected round end a spatial gauge can be chosen with the normalized falloff of the scaled physical connection.

The local Lichnerowicz matrix on the right of the spinor identity is
$$
 \begin{split}
 \mathbf M={}&\left[\frac{1-t^2}{4}|K|^2+
           \frac{(1-u^2)|e|^2+(1-v^2)|B|^2}{2}\right]\mathbf1\\
 &-(t-uv)p_i\gamma^0\gamma^i-2(u-v^2)P\gamma^0 .                  \tag{92}
 \end{split}
$$
Here $\operatorname{tr}K=0$. To verify (92), use $R_\Sigma+12-|K|^2=2(|e|^2+|B|^2)$ in the intrinsic Schrödinger–Lichnerowicz formula. The contracted derivative of the Sen term uses the momentum constraint, giving $-t p_i\gamma^0\gamma^i$. Its algebraic square subtracts $t^2|K|^2/4$. The electric derivative uses the physical Gauss law $-\sqrt3\,\operatorname{div}e/2=-2P$ in the orientation of (56), and the magnetic exterior derivative is zero. The cosmological term gives $+3$ in the scalar part and its cross term with $vB$ cancels the spin-$c$ curvature. The remaining Maxwell quadratic terms are $-(u^2|e|^2+v^2|B|^2)\mathbf1/2+uv p_i\gamma^0\gamma^i+2v^2P\gamma^0$. Cross terms between $K$ and either Maxwell field vanish. These formulas follow also by substituting the test connection in Rallabhandi's local identity (2.7), (2.10), (5.16)–(5.26), keeping the *physical* constraint sources. [Local identity and round-end flux](https://arxiv.org/abs/2508.19108)

For an intrinsic algebraic check, write the connection as the intrinsic spin-$c$ connection plus matrices $C_i$ and put $T=\sum\gamma^iC_i$, with skew-Hermitian spatial Clifford matrices. In $\|\mathscr D\psi\|^2-\|\nabla\psi\|^2$ the derivative of the test terms is $\sum\gamma^{ij}D_i C_j$ and the algebraic term is $T^\dagger T-\sum C_i^\dagger C_i$. The first derivatives of $\psi$ cancel since $\gamma^iT+T^\dagger\gamma^i+C_i-C_i^\dagger=0$. Apply these identities to the Sen term $tK_{ij}\gamma^j\gamma^0/2$, the cosmological term $i\gamma^i/2$ and the electromagnetic term (5.9) of that paper. The companion script checks the matrix coefficients for arbitrary symmetric $K$ and arbitrary $e,B$, including first derivative cancellation, the Gauss and Bianchi contractions and the boundary electric coefficient. The relative signs give $\mathbf M=0$ for $u=v=t=1$. A separate point-jet calculation builds $\mathscr D^*\mathscr D-\nabla^*\nabla$ from the pure-electric connection in another Clifford representation. It imposes the Hamiltonian, momentum and Chern–Simons Gauss constraints before evaluating the operator. At $u=\pm1/2$, $t=\sqrt3/2$ it checks the operator and its adjoint at 27 nonzero magnetic Pfaffians, including two mixed-field examples with a two-dimensional nullspace. [Independent Clifford computation](verify/solution/mixed_energy.py)

Sufficient conditions for (92) to be nonnegative are
$$
 |u|,|v|,|t|\le1,\qquad
 (t-uv)^2\le(1-u^2)(1-v^2),\qquad 2|u-v^2|\le1-v^2.               \tag{93}
$$
Indeed the four $\gamma^0\gamma^i$ and $\gamma^0$ are Hermitian, square to one and pairwise anticommute. Write $A=1-u^2$, $D=1-v^2$, and use orthogonal normal form for the magnetic field with squared strengths $h\ge j\ge0$ in two orthogonal planes. Let $x,y$ be the squared electric norms in these planes. Then $P^2=hj$, $|p|^2=hx+jy$. The identity
$$
 \frac{[A(x+y)+D(h+j)]^2}{4}-AD(hx+jy)-D^2hj
   =\frac{[A(x+y)-D(h-j)]^2}{4}+AD(h-j)y
$$
proves the required norm bound, including null Maxwell fields, non-simple magnetic fields and the degenerate coefficient endpoints.

The compact-section density argument following (56) still applies with $\mathbf M\ge0$. The test Dirac formal adjoint on the same bundle uses $-tK,ue,-vB$ and the opposite cosmological term. The spatial gauge connection stays the same, as in the proof of (56). The change reverses the momentum and Poynting terms together and preserves the Pfaffian. Therefore the adjoint matrix is nonnegative by the same square bound. For a compact section the adjoint identity gives $\|\nabla'\psi\|_2\le\|\mathscr D^*\psi\|_2$. The complete-slice cutoffs and radial AdS volume estimate at (56) exclude an $L^2$ adjoint zero mode, which would be parallel and whose radial norm could not decay fast enough. The compactly supported test Dirac images are dense. Apply the direct identity to end Killing spinors cut to zero at the horizon ends and subtract compactly supported sections, as at (56). The nonnegative matrix supplies the same lower bound on the Nester flux. The matrix term is integrable against the end spinors by normalizable falloff of $K,e,B$.

For the angular normalization, the boundary matrix linear in $C^K_i=tK_{ij}\gamma^j\gamma^0/2$ in the outward direction $i$ is twice the Hermitian matrix $\gamma^i\sum_j\gamma^j C^K_j+C^K_i=t(K_{ij}-\delta_{ij}\operatorname{tr}K)\gamma^j\gamma^0/2$. It is precisely $t$ times the physical ADM momentum surface term. The intrinsic time term is independent of the auxiliary data. At $\ell=G_5=1$ the electric boundary integrand from (5.28) is $-\sqrt3\,u e_1\bar\epsilon_k\epsilon_k$, with $\bar\epsilon_k\epsilon_k$ constant. Its integral is $-4\pi\sqrt3\,u q_e\bar\epsilon_k\epsilon_k$ with $4\pi q_e=Q$. Dividing by the $8\pi$ multiplying the mass in (5.41) gives $-\sqrt3\,u q_e/2$, or $-2\sqrt3\,uQ$ in the units of (91). This check uses the physical electric flux of (14). In this orientation the two unit angular sign matrices $i\gamma^0\gamma^1\gamma^2$ and $i\gamma^0\gamma^3\gamma^4$ commute and their product is $\gamma^0$. Their four joint eigenlines give the electric sign as the product of the two angular signs. [Clifford projectors and boundary coefficients](verify/solution/mixed_energy.py) · [Round-boundary charge matrix, Eqs. (5.39)–(5.43)](https://arxiv.org/abs/2508.19108)

At the round end the flux matrix for these data has the mass $\mathcal M$, angular components $tL_i/\ell$ and electric component $2\sqrt3\,uQ$. The spatial intrinsic metric is unchanged, the vacuum slice has $K=0$, and its gravitational shift term is linear in $K$. Thus the energy for boundary time is unchanged and each rotation is scaled by $t$. The other linear and boost charges vanish by the two rotations. The electric term is linear in the electric field by Rallabhandi (5.28). The spatial magnetic and determinant-gauge boundary terms enter with the same factor $v$ and cancel in the trivial round-end gauge as in (56). Both are absent for $v=0$. The resulting two inequalities are (56) with $Q\mapsto uQ$, $L_i\mapsto tL_i$ in their charge terms. On a spin slice take $v=0$, $u=\pm c$, $t=\sqrt{1-c^2}$. Both choices satisfy (93). Maximizing the permitted signs gives (91), since $\max(|L_1+L_2|,|L_1-L_2|)=|L_1|+|L_2|$.

**A continuous exclusion for the order-two lens.** This application of (91) already works before isolating any charge point. On the specified single-horizon, single-nut diagram with $q=2$, suppose only that the spacetime horizon is smooth and its two near-horizon parameters are equal to $k$. Put $b=1/k-1$, $D_0=2b^2+4b^3/9$, $G=b(b+6)$. The horizon fluxes, rod constants, topological spin criterion and complete maximal-slice estimate do not use affine differentiability of the remainder: the field pullbacks are fixed by the Gaussian null limit and the slice is complete by (50) of LNO as in (56). In units (30) [not included],
$$
 Q'=G/2-4,\qquad L'_1=-D_0/2-16/9,\qquad L'_2=G/3-8/9 .
$$
The direct horizon-section calculation gives the same expressions independently of the reference decomposition (15). Take $c=1/2$ in (91) and use (18). Since $L'_2-L'_1>0$, the following expression must be nonnegative at every $0\le t\le\sqrt3/2$:
$$
 F_t=Q'-L'_1-L'_2-t(L'_2-L'_1)
   =\frac{1-2t}{6}G+\frac{1-t}{2}D_0-\frac43-\frac89t .
$$
This uses $|Q'|\ge Q'$ and $|L'_1|+|L'_2|\ge L'_2-L'_1$, so no individual charge-sign assumption is required. At the rational choice $t=4/5$ one obtains
$$
       90F_{4/5}=(b-4)(4b^2+25b+46).                               \tag{91a}
$$
In fact $b>4$ is necessary, since $F_t$ strictly decreases with $t$ and $4/5<\sqrt3/2$. The requested affine-smooth corner needs $k\ge k_{\rm o}>2/7$ by (9), hence $b<5/2$. This is a contradiction on the whole interval. For $q\ge3$, (20) already contradicts $G<G(5/2)=85/4<24$. These two steps prove the full three-rod single-lens exclusion without evaluating any algebraic charge point or invoking the fine resonance table (32) [not included].

*[Omitted from this document: solution.md lines 793–1109: the sections on the reflection-odd remainder, the rod-length bound of the two-sphere diagram (125)–(131), the weighted volume inequality and the variation of Ricci curvature along the joining rod. They are not claimed.]*

*[solution.md, lines 1110–1114 (end of file)]*

## Literature and verification

Lucietti, Ntokos and Ovchinnikov prescribe the rod logarithms and exhibit both three-rod examples. The separable classification assumes an additional condition on the base. Cassani and Turetta compute the action conditional on the existence of a lens. Searches since December 1, 2026 retrieved a uniqueness theorem assuming a conformal Killing–Yano form, a non-extremal asymptotically flat lens, and a revision treating AdS lenses as putative. Those works leave the nonseparable, round-boundary matching problem open. [Toric problem](https://arxiv.org/abs/2208.00896) · [Separable classification](https://arxiv.org/abs/2311.06124) · [Localization](https://arxiv.org/abs/2606.16986) · [Hidden-symmetry theorem](https://arxiv.org/abs/2612.21238) · [Flat lens](https://arxiv.org/abs/2612.22142) · [Revision-sorted search] [not included: `../sources/final_axis_end_search.xml`]

The polynomial identities, Hodge signs, charge normalizations and interval endpoints have symbolic and independent numerical checks. The smooth unique-continuation and spinor-density estimates are analytical. The conclusions are necessary conditions for the specified round-end exterior; global existence for the surviving diagrams remains open. [Offline suite] [not included: `reproduce.py`] · [Recorded output] [not included: `verification.txt`] · [Work log](log.md)

## II.2 The magnetic periods (33) (`horizon_germs.md`, lines 143–150)

*[horizon_germs.md, lines 143–150, from its subsection "Reflection and magnetic periods". Lines 1–142 and 151–end of that note are omitted]*

The topology also fixes the magnetic periods. In a torus-invariant section of the stationary flow, sweep the positive circle $v_i$ along a path from the $i$th axis to a common free orbit, obtaining a disk $B_i$ oriented so its boundary is the positive circle in that orbit. For $v_i=(a_i,b_i)$ finite, cap $B_i-a_i B_0-b_i B_{m+1}$ by a singular chain in the common orbit, obtaining a two-cycle $\Sigma_i$. Such a cap exists since its boundary has zero homology class in the torus. The fiber contributes zero to the integral of $F$. The axial values of $\Psi$ preceding (16) then give
$$
 \frac{1}{2\pi}\int_{\Sigma_i}F=-c(a_i+b_i-1),\qquad
 \frac{\sqrt3}{2\pi\ell}\int_{\Sigma_i}F=-\frac{a_i+b_i-1}{2}.    \tag{33}
$$
Indeed $B_i$ contributes $2\pi v_i\cdot(\Psi_{\rm free}-\Psi_{\rm rod})$ and the free terms cancel. In particular a single globally defined Maxwell one-form on the exterior is impossible when there is a finite rod.

These cycles generate the full integral $H_2$ of the exterior section. Temporarily omit its regular corner fixed points. Omitting isolated points from a smooth four-manifold preserves $H_2$, by the relative homology of a four-ball and its punctured ball. The free-orbit region retracts to $T^2$. Each open-rod collar retracts to its uncollapsed circle and its intersection with the free region retracts to $T^2$. Choose the collars disjoint, narrowing them toward their missing endpoints. The orbit bundle over the open polygon is trivial because that polygon is contractible. In Mayer–Vietoris the map from the sum of the intersection $H_2$ groups onto the free region's $H_2$ is surjective. The next kernel consists of multiples $n_i v_i$ in the intersection $H_1$ groups with $\sum_i n_i v_i=0$: the map to each collar kills just the primitive collapsed circle. Hence $H_2$ is the integral relation lattice of the normals, with the displayed disk combinations as a basis since the end normals are the standard basis. The same cover and van Kampen kill both generators of the free torus's fundamental group. In particular (33) gives the full period data independently of the horizon parameters.
