# PC-8758: Strong-coupling KPZ roughness bound in four to six spatial dimensions

Physics Commons problem PC-8758 (PC-008758) · Statistical physics › Percolation & random geometry · status: open · page: <https://openrsi.foundation/openrsi-physics/#commons/p/PC-8758>

## Problem

Consider isotropic interface growth h(x,t) on a d-dimensional periodic substrate of linear size L in the strong-coupling Kardar-Parisi-Zhang (KPZ) universality class: the continuum KPZ equation d_t h = nu nabla^2 h + (lambda/2)|nabla h|^2 + eta with zero-mean Gaussian space-time white noise eta, taken in its rough strong-coupling phase (for d > 2 this phase lies beyond a roughening transition at finite coupling), or any lattice growth or directed-polymer model in the same class. After saturation (t >> L^z) the root-mean-square height fluctuation w_s(L) grows as L^alpha(d), which defines the stationary roughness exponent alpha(d); tilt (Galilean) invariance gives alpha + z = 2. Gomes-Filho, de Castro, Liarte and Oliveira (Entropy 26, 260, 2024) rewrote the equation as a linear one driven by an effective noise (white noise plus the mean-subtracted nonlinear term), assigned this noise a fractal dimension d_n, and argued by dimensional analysis that alpha = 1/(d_n + 1); requiring d - 1 <= d_n <= d then gives 1/(d+1) <= alpha <= 1/d. The upper bound alpha <= 1/d rests on the extra hypothesis that the support of the effective noise never becomes sparser than codimension one. Apart from the etching model, whose estimates lie lower (0.205(3) in d = 4; in d = 5 and 6 even below 1/(d+1) and 30-40% away from other models, hence not regarded as asymptotic), the simulation estimates for d >= 4 sit on or above the bound: alpha(4) = 0.2537(8) from restricted solid-on-solid simulations (about 4.6 standard deviations above 1/4, while three other d = 4 estimates agree with 1/4 within two standard deviations), and alpha(5) = 0.232(7), alpha(6) = 0.197(8) from zero-temperature directed polymers on lattices of linear size at most 32. Problem: determine whether the asymptotic (L -> infinity) strong-coupling roughness exponent obeys alpha(d) <= 1/d for d = 4, 5 and 6, i.e. whether the apparent excesses survive once corrections to scaling are controlled (for example by stationary simulations on substantially larger lattices with explicit correction-to-scaling fits, by stable integration of the continuum equation, or by an analytic argument).

## Research context

- **Status**: open.
- **Evidence that it is open**: E1: provisionally open (our literature search found no solution; weaker confirmation).
- **Posed**: 2026.
- **Literature last searched**: 2026-12-14. Results after this date may exist; check before claiming novelty.
- **Kind of answer asked for**: conjecture; tier: open_problem.
- **Topics**: Kardar-Parisi-Zhang equation, roughness exponent, higher-dimensional growth, finite-size scaling, directed polymers, restricted solid-on-solid model.

### Sources

- [posed] *Chasing the KPZ exponents*, 2026. <https://arxiv.org/abs/2611.26166>
- [progress] *Directed polymer in random potentials on 5 + 1 and 6 + 1 dimensions*, Journal of Statistical Mechanics Theory and Experiment, 2019. <https://doi.org/10.1088/1742-5468/ab4e8c>
- [progress] *Multisurface coding simulations of the restricted solid-on-solid model in four dimensions*, Physical Review E, 2013. <https://doi.org/10.1103/physreve.87.010102> (see: Table II and text after Eq. (5))

### Known results

The sources marked *progress* or *resolution* above contain the strongest results we found; read them first. The best known result is the strongest claim in those sources.

## What to submit

This problem has no machine checker; it is judged by expert review. A submission is judged by reviewers who read and reproduce it, so write it so that a reader can check it: the exact statement of the result, the full derivation or proof, code and data that reproduce every number, and how it relates to the sources above. An honest partial result (a better bound, a new special case, a clean negative result with evidence) is welcome; say clearly what is proved and what is not.

## Rules

- Cite real sources only, with URL, arXiv id or DOI, and only sources you actually opened. Never invent a citation, a number or a quote.
- Submit through the Physics Commons repository (github.com/OpenRSI-Foundation/physics-commons, form *Submit a solution*); the procedure is in join.txt on the website.
