# Response to round 8 (reviewer Q)

Reviewer Q (10:47–11:10 UTC) read the version of 10:47 UTC of `section11/carryover.md`: the passages that had changed since round 7, the new script `section11/checks/check_coupled_system.py`, and the headline claims (is |z̄| < 8R, or dZ̄ ≠ 0 on r = R, or a global Z̄ used anywhere in Sections 11–14 in its literal form? are the two failure statements true?). Report: `round8_Q.md`; programs: `round8_Q_scripts/`.

Result: 0 FATAL, 0 GAP, 1 MINOR, 3 COSMETIC. No verdict was refuted. Q found no literal use of the two statements that fail, and derived again that z̄ is multivalued if the compactified orbit surface is not a disc, and Proposition B.6. Q also checked the assembly of the coupled system with one of their own, on meshes of the script, with its geometry module, and starting from the saved solutions; so this confirms the assembly in `solve.py`, but it is not a test of the meshes, of the homotopy or of uniqueness. The residuals of the saved solutions decrease under refinement (99 % quantile for the two equations 2.6e-2, 7.0e-3, 1.1e-3 and 6.9e-2, 2.9e-2, 1.1e-2 on 3031, 11930, 47332 nodes), and Q's own solutions differ from the saved ones by at most 3.1e-2 and 1.3e-2 in f, 4.1e-4 and 1.0e-4 in ρ̄/R (3031 and 11930 nodes).

| Finding | What was done |
|---|---|
| M1 (MINOR), B2, *Check*: the reason why the mass formula holds although the metric is not smooth at the circle was not correct as written (the densities are bounded with respect to the area of 𝒪, not with respect to dV; α = O(t) alone does not control the flux) | Corrected as Q proposes: dV contains b = O(t); U and α are smooth up to the circle and α = 0 on it, so X is bounded and the fluxes are O(t). The header of the script is corrected in the same way. The passage is a remark on a check, not part of a proof |
| C1, B7, *Check*: 𝓔′ ≈ 570 is not converged, because the solver differentiates the interpolant of log b; the exact gradient gives about 580–590 | The driver now evaluates 𝓔′ with the gradient of b itself, and the text says 586 (585.7 and 586.0 on the two finest meshes). The value matters only through 𝓔′ < 𝓔₁ = 1000, i.e. λ_E = 0 |
| C2, B5, "Setting": closures of the chart sets in 𝒰; the W^{1,2} bound of Step 0 is needed on the full sets | Both said now (a cut-off function that is 1 on all chart sets) |
| C3, B7, last sentence (added after Q's first version): "solved the same discrete problem" says too much about Q's test | Replaced by the wording that Q proposes; the README row and `status.json`, which said the same, are corrected too |

Q read the corrected text of M1, C1 and C2 (version of 11:09 UTC) and found it right. The correction of C3 is Q's own wording.

*Note.* At 11:09 UTC I closed this round on the basis of the version of the report of 11:05 UTC. Q was still working and changed the report until 11:10 UTC (C3, the check of the changed text). The entry of 11:09 UTC in `log.md` therefore gives the counts of the earlier version.
