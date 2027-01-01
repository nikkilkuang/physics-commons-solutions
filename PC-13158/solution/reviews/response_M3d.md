# Response to review M3d (derivation of the constants of the flow, test on the XXZ chain)

All findings were accepted. The reviewer's second derivation of the constants and the test with the isotropic six-vertex model are quoted in Sections 4.2 and 4.6.

| finding | change |
|---|---|
| 1 (MAJOR), pole r₁/(w−1) of Q^T, Q^W | Section 4.3 now states it, with the complete term. It is implemented in `at7.py` (function `R1`; finite at w = 1, the subtracted ℓ⁻⁴ part belongs to w₅₁, w₅₁′) and was computed as a variation, "pole at w=1 of g^2 b", at all fugacities, with four and with seven free deviations. It enters the error budget. Effect on x_t/4x_p: −0.4·10⁻⁵ at ξ = .001 (error 8·10⁻⁵), −0.3·10⁻⁵ at .05, at most 0.1·10⁻⁵ elsewhere for ξ ≤ 1.8, 0.3·10⁻⁵ at 3.2. The reference fits were not changed |
| 2 (MAJOR), range of the test; k₈, k₉, r₁₀ | the three constants were checked with the method of `ttbar7.py` (now part of it) and are used in a variation, "flow: one order more": +2.3·10⁻⁵ at ξ = .001, +1.1·10⁻⁵ at .005, at most 0.1·10⁻⁵ for ξ ≥ .02. Section 4.6 says that the chain tests g ≤ .17 only |
| 3, what supports the evenness in s | paragraph "Status" in 4.2 rewritten; the independence of G₀ is no longer used as an argument; the conditions at n = 9–24 and the direct fit of k₅, k₆ to the chain (new part (e) of `xxz7.py`) are |
| 4, first table of 4.6 | rows are labelled x_j − c/12; the "at most" is restricted to the listed w |
| 5, second table | the text says that the pole disappears by construction, and that four amplitudes per level are fitted there; W₄ is hardly tested |
| 6, scheme | the three conditions are stated at the beginning of "Constants of the flow of V" |
| 7, k₅ from the Potts point | the range of all versions (.39–.68) is given |

The complete analysis was not repeated with the two refinements as reference, because their effect is small compared with the errors everywhere.
