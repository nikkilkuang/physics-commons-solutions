> **Header note (added for the submission).** The run's list of its scripts, without the rows of the scripts that are not included (those for Theorems 2 and 3, which are #18047's, and for `comparison_16152.md`, which is in #18133); changes in `EDITS.md`. "Reviewer R..." names a reviewing subagent of the run (same model; its session is in `trace/subagents/`). The scripts test identities, formulas and examples; none of them replaces a step of a proof. `requirements.txt` and `expected_last_lines.txt` are ours; our re-run is in `check_output.txt` of the top folder.

---

# Scripts next to the solution

Requirements: Python 3 with numpy, scipy, sympy, mpmath (the versions of our re-run are pinned in `requirements.txt`). Each script runs in about a minute or less. Run all: `bash run_all.sh` (starts them in parallel, prints the exit codes, writes the outputs to `out/`).

| script | what it checks |
|---|---|
| `check_nt_exponents.py` | Part B: exponents of `ρ` and numerical constants in the proof of Lemma NT (42 checks) |
| `check_theoremQ.py` | Part C: linearised scalar curvature, integrability condition, conformal formula, mass (exact) |
| `check_static_identities.py`, `check_theoremN_identities.py` | Part D: identities (1.1)-(1.5), mass formula, linear rigidity, symbol computation |
| `check_theoremN_example_caps.py` | Part D, 0.2: bent tube with round caps that satisfies (H1)-(H3) (written by reviewer R9) |
| `check_slab.py` | Part E, (3.2), (3.3): exact rational test on a polynomial metric |
| `check_liouville.py` | Part E, Lemma 17: (5.11), (5.12), supersolutions (symbolic) |
| `review_slab_formulas.py`, `review_kasner_slab.py` (written by reviewer R11a) | Part E, (3.1)-(3.4), (3.12), Lemma 4, and the cancellation in (3.11) on an exact static vacuum slab |
| `review_gap_remainder.py`, `review_linearised_contact.py` (written by reviewer R11b) | Part E, Proposition 11: the remainder (4.14) on synthetic geometry; the limit equation from linearised static vacuum metrics |
| `review_liouville_exponents.py` (written by reviewer R11b) | Part E, Lemma 17: sharp exponents, in Fourier space and in physical space |
| `check_lapse_representation.py` | Part F, (7.1), Proposition 13 and the Jensen step: exact solutions of the model equation with concentrated densities; the constant `4π` |
| `check_partF_section6.py` | Part F, Section 6: the identity (6.1) pointwise on a graph; (6.15) on parallel tori; the construction of `ψ` and all boundary terms of (6.11) on the unit sphere; the kernel `k^{ab}`; the powers of `κ` |
| `review_static_signs_schwarzschild.py`, `review_small_radii_sums.py` (written by reviewer R12a) | Part F: the signs in N.(1.1)-(1.3), (2.1) on a non-round surface in Schwarzschild; the sums in Lemma 4 |
| `review_conformal_ricci.py`, `review_gauss_image_schwarzschild.py`, `review_gauss_image_kasner.py`, `review_core_constants.py` (written by reviewer R12b) | Part F, (4.11); Lemma 10 on surfaces in Schwarzschild and Kasner; the constants in 4.1 and 4.6 |
| `review_fourpi_exact.py`, `review_random_densities.py` (written by reviewer R13a) | Part F, Section 7: the constant `4π` in an exact radial model (Bessel function inside, logarithm outside); Proposition 13 for 3000 random densities |
| `review_partF6_identity61.py`, `review_partF6_identity69.py`, `review_partF6_identity41.py`, `review_partF6_gauge.py`, `review_partF6_bookkeeping.py` (written by reviewer R14) | Part F, Section 6: (6.1) in exact arithmetic for a general surface; (6.9); the identity of Section 4.1 with its boundary terms; the gauge invariance of (6.11) and the decay of `ψ`; exponents and the Jensen step of Section 7 |
| `review_partG_orientation.py` (written by reviewer R15) | Part G: orientation of the nearest point map for proper and improper motions; E.(3.3) in both cases |
| `check_partH_identities.py` | Part H: `div X = ½u|S|²e^n`, `div Y`, the boundary terms in (1.3), (1.5); the Gauss-Bonnet identity behind (1.1) on exact static vacuum metrics (Curzon, Schwarzschild, two particles with a strut) |
| `check_ends_T.py` | Part H, H.1 (iii): the formulas for the ends of the fixed surface |
| `check_cone_half_space.py` | `solution.md`, Section 1.7, 1(a): the conical static vacuum half space with a flat boundary plane and `H = 0`; the two equations for `(α,θ_0)`, and a test of the full field equations and of the boundary data by finite differences |
| `review_partH_weyl.py` (written by reviewer R16) | Part H: (1.1) and (1.3) on static vacuum metrics of Weyl type with a boundary that is not a coordinate sphere |
| `check_partI_identities.py`, `check_partI_stokes.py` | Part I, Lemma I3: curvature identity, `dρ∧dκ`, `dρ∧dα` with all quadratic terms, jump of the connection, integrand on `∂M`; orientation in Stokes' theorem |
| `review_partI_bulk_jets.py`, `review_partI_sigma.py`, `review_partI_global.py`, `review_partI_ricci_weak.py` (written by reviewer R19; the last one uses `review_partI_base.py`) | Part I: the linear part of (4.2)-(4.3) for random metrics, and that it vanishes for static vacuum; the algebra on `∂M`; the complete Stokes identity, and N.(4.1), on a manifold with a corner and `S ≠ 0` |
| `review_partI_orientation.py` (written by reviewer R20) | Part I, Section I.6: the integrand of (4.4), (4.5) on `∂M` for both orientations of the ambient space |

The scripts support the proofs; no proof depends on a floating-point computation.
