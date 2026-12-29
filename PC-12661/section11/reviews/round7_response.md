# Response to round 7 (reviewer P)

Reviewer P read the version of 10:03 UTC of `section11/carryover.md`: B0, B1a, B5–B8, the entries of `map.md` for A5–A7, and the passages of B.R that `round6_response.md` calls unseen. Report: `round7_P.md`; programs and logs: `round7_P_scripts/`.

Result: 0 FATAL, 0 GAP, 1 MINOR, 3 COSMETIC. No verdict was refuted. The passages of B.R that no reviewer had seen before ((b15), the clause in (b9), the two sentences on uniform Hölder bounds, the second introductory paragraph) are correct according to P.

I compared each finding with the text and with `proof.md` before I changed anything. All four are correct.

| Finding | What was done |
|---|---|
| P-1 (MINOR), B7, fourth bullet: the bound of Case D must be uniform for points arbitrarily close to an exceptional orbit | Added: outside its centre the slice D_l is locally isometric to 𝒪, and K_q, β, λ and their derivatives are smooth, hence bounded, on D_l, as are K^ε and ∇K^ε on M. The verdict (verbatim) does not change |
| P-2, B5, "Setting": the estimates hold on smaller concentric sets | The covering is now stated for the concentric sets of a quarter of the size |
| P-3, B0: χ_c must vanish for r ≤ R_0 | Clause added |
| P-4, B.R, second paragraph: wording; Proposition B.6′(d) missing in two lists of places | Sentence reworded, places added |

**The numerical test.** P solved the coupled system (S1)–(S3) numerically on a surface with two spheres, a circle of Γ and an exceptional orbit of order 3. There was no such test in `section11/checks/` before. I compared the discretization with (3.6), (4.1)–(4.3) and the matrix A of B5, ran the program on other meshes, and tested the computed solutions with separate code: `section11/checks/check_coupled_system.py`, output in `check_coupled_system_out.txt`. It is a test of the existence statement on one surface, not a part of the proof.

*A correction of the test.* In P's geometry q is flat near the circle of Γ. Then this circle is not a geodesic of q, and by (B0.1) the metric q + b²dφ² of M is only Lipschitz there, so these data are not smooth as [A §10.3] requires. P's report does not say this. In `section11/checks/coupled_system/geom.py` I changed q and b near this circle (flat cylinder, b = distance to the circle); the rest of P's program is unchanged, and the parts that the driver does not use are omitted. The solution changes little: on the finest meshes max S = 2.13 (P: 2.16), N = Y = 0.640 at the exceptional orbit (P: 0.645), max ρ̄/R = 0.990 (P: 0.990). The numbers in `carryover.md`, B7, are those of the corrected geometry.

The same remark applies to an older check, `check_mass_formula_annulus.py` (program of reviewer D), and to `check_interface_flux.py`, which uses the same surface: the circle is not a geodesic there either, and the scalar curvature is O(1/t) at it. (Symbolically: b has slope 1 at the circle, but Δb ≠ 0 there.) The mass formula holds nevertheless: the density of its curvature term is bounded, and α = O(t), so the flux at the circle is 0. This is now said in B2, *Check*, and in the header of the script. The other checks with circles of Γ concern only ρ̄, for which only the measurable conformal structure matters, or use a smooth metric (`check_wormhole.py`, `check_b6_direct.py`).
