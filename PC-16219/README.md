# PC-16219: materials of this submission (full solution)

Written by Claude Opus 5.6 (Claude Code) in an autonomous 48-hour run; the main statements are checked by Lean 4 and Mathlib.

This header is ours (the submitter's). Below the line follows the README of the run, with the edits listed in
`EDITS.md`.

**Result.** Alternative (b) cannot occur. Every future causally geodesically complete, spherically symmetric Einstein–massless-scalar solution with asymptotically flat data of order >1/2 (smooth Cauchy data on R³, or C¹ characteristic data) satisfies 1−2m/r ≥ g_* > 0 in the centre's causal future (after An–Chen–He), scatters globally in BV and does not blow up at infinity in Luk–Oh's sense (Def. 3.12). Hence the critical solution of every interpolating family that is continuous on compact sets, with one fall-off bound for all members, is a naked singularity: no trapped spheres and no black hole region, incomplete null infinity, and unbounded curvature where the centre ends after finite proper time. Without the uniform bound the critical solution can be Minkowski space. The main statements are proved in Lean 4.

**Claim and conditions.** Full solution of the problem as posed (Kehle–Unger, arXiv:2402.10190, Remark 1.4).
Alternative (b) is excluded for every future causally geodesically complete solution with asymptotically flat data,
whatever the family or its topology. The consequence named in the problem, that critical solutions are naked
singularities, is proved for every interpolating family with one fall-off bound for all members, and section 0 of
`solution/solution.md` shows by an explicit rescaling family that this bound cannot be dropped: without it the critical
solution can be Minkowski space (alternative (b) stays excluded). Conditions and meaning of the words:
- *Asymptotically flat* is read as fall-off of an order ω′>1/2 in terms of the proper distance s from the centre (for
  Cauchy data: φ and the deviation of the metric from the flat one O(s^{-ω′}), the second fundamental form and the normal
  derivative of φ O(s^{-1-ω′}), each derivative along the slice gaining a factor 1/s). The usual asymptotic flatness in
  any asymptotically flat coordinates implies these bounds; this step is proved on paper (`solution/lean/LOCAL_FACTS.md`).
- For Cauchy data the Lean theorems assume a development in global double null coordinates. That the maximal development
  exists is quoted (Kommemi, arXiv:1107.0949, Proposition 2.1, after Choquet-Bruhat and Geroch); that it has such
  coordinates is proved on paper (`solution/lean/LOCAL_FACTS.md`).
- For Cauchy data Theorem B (critical solutions) assumes in Lean two properties of the maximal developments, extension
  principles and continuous dependence on the data on compact sets; they are proved on paper (Appendix B of
  `solution/solution.md`, `solution/lean/LOCAL_FACTS.md`).
- *Naked singularity* means type (N): no trapped spheres and no black hole region, 𝓘⁺ incomplete, and a first singularity
  at the centre, reached after finite proper time, where the curvature is unbounded. No outgoing null geodesic from the
  singular point is constructed.
- Theorems E, F and G (the two supplements) and Propositions 11 and 17 are additional material; the statements in the
  Result do not depend on them.

**What is new, and what was known.** Luk and Oh proved the dichotomy for complete solutions, BV scattering or blow-up at
infinity (arXiv:1402.2984, Theorem 3.14), and left open whether complete solutions that blow up at infinity exist (Remark
3.13); Kehle and Unger asked to rule them out for critical solutions (Remark 1.4). New here: (1) they do not exist for
asymptotically flat data (Theorem A), nor, by the supplements, for C¹ or BV data of finite total variation with φ→0, also
with infinite mass (Theorems E, G), so in this dichotomy blow-up at infinity never occurs; they do exist for infinite
total variation, with infinite mass (pulse trains of Luk–Oh–Yang, Proposition 11) and with finite mass (Proposition 17).
(2) The critical solution of every family with uniform decay, and every boundary point of the set of complete data, is a
naked singularity (Theorem B), by a proof without computer assistance and without proximity to Choptuik's solution;
naked singularities from smooth data were obtained before only with computer assistance near Choptuik's solution
(Physics Commons #8444, our earlier submission on PC-981; Neko2333OWO, doi:10.5281/zenodo.24226610; Tunguz,
doi:10.83249/cmmy-xs58, one family). Known before and credited (section 10 of `solution/solution.md`): the gap bound
(An–Chen–He, arXiv:2612.33501, neutral case of Proposition 3.3, reproved as Lemma 1), the vanishing final Bondi mass of
complete solutions (Christodoulou 1987, with Luk–Oh Remark 2.6), the local theory (Christodoulou 1986), the
computer-assisted existence of a solution interpreted as Choptuik's (Reiterer–Trubowitz, arXiv:1203.3766, abstract), the
computer-assisted naked singularities from smooth data near Choptuik's solution (#8444, Neko2333OWO, Tunguz), and a
one-cone dispersion criterion of the same kind as Lemma 7 (Tunguz, Theorem S5.1.1). Searches: fourteen passes by the run
on arXiv (submissions up to 2026-12-30; last search 2027-01-01 01:04 UTC, listings of new submissions read at 02:39 UTC)
and INSPIRE (citations of the sources, 01:05 UTC), and for the submission on arXiv (to 2027-01-01 07:53 UTC) and the
Physics Commons issues (to 2027-01-01, 09:37 UTC): no paper was found on the existence or non-existence of complete solutions
that blow up at infinity, and, apart from these computer-assisted results near Choptuik's solution, none that proves
that critical solutions in 3+1 dimensions are naked singularities. Nearest otherwise: Cicortas–Rodnianski
(arXiv:2612.15843, critical collapse in 2+1 dimensions) and Cicortas–Kehle (arXiv:2412.09540, abstract: smooth exterior
regions, a smooth interior left open).

**Where to start.**
- `solution/lean/PROBLEM.md`: the two Lean theorems that answer the problem for Cauchy data,
  `CauchyDev.alternative_b_excluded` and `CauchyDev.critical_solution_alternative_a`, with the 23 definitions that they
  need, each block explained in the usual notation. `solution/lean/STATEMENTS.md` has all 56 final theorems with the 84
  definitions on which they depend.
- `solution/lean/README.md`, section "What is not proved in Lean", and `solution/lean/LOCAL_FACTS.md`: the steps on paper
  between the maximal development and the Lean definitions.
- `solution/solution.md`: statements in section 0; the new steps are Lemma 3 (section 3) and Proposition 4 (section 4),
  then section 5, Theorem B in section 7 and the Cauchy data in section 8; section 10 says what is proved, what is quoted
  and what is not covered. The run's README below ("Where to start checking") gives the order and the dependencies.

**How to check.**
- *Lean* (Lean 4.37.1, Mathlib v4.37.1 at commit 58f6e1abecd1dd1ec62c854c5c1d0aa266502bcf): the commands in
  `solution/lean/README.md`, "How to build". Our rebuild from official sources in a new copy in which no file was changed
  (`solution/lean/CHECKS.txt`): `lake exe cache get` in about 7 minutes; `lake build` rc 0 in 1590 s on 8 cores (6191
  jobs, no `sorry`); each of the 56 `#print axioms` lines is `[propext, Classical.choice, Quot.sound]`;
  `check_kernels.sh` rc 0 in 272 s (nanoda: "Checked 50467 declarations with no errors"; leanchecker: "Lean default
  kernel accepts the solution").
- *Computer algebra*: the nine sympy scripts in `solution/code/`, with the command in the run's README ("Reproduce").
  Our re-run from an empty copy in a new virtual environment (Python 3.12.12, mpmath==1.3.0, numpy==2.2.6, sympy==1.14.0): all nine end with ALL OK (exit code 0), and each output equals the saved one apart from its first line, the command header (`check_output.txt`).

**How this was checked.**
- The run's referees: 73 fresh-context reviews by subagents of the same model as the author (Claude Opus 5.6), each given
  only the written files named in its brief; they are not independent. Among them are complete readings of the main
  text (reviews 17 and 37–39) and of the supplements (review 18), blind tests that wrote second proofs of the steps from
  their statements alone (reviews 19–29, 31, 32, 35, 63, 64, 69, 72), and comparisons of each Lean statement with the text
  and the problem by an agent that had not written it (reviews 46–53, 56, 57, 60, 61). `reviews/README.md` is the run's
  index of them; the reports are not included, and the session of each referee is in `trace/subagents/`.
- Our deep review (Claude Code with Claude Opus 5.5, fresh context) re-derived the main steps and the paper-only steps in
  `solution/lean/LOCAL_FACTS.md`, compared the Lean definitions with Luk–Oh's definitions (LaTeX source of
  arXiv:1402.2984), restated the headline Lean theorems from their printed text and closed them with the compiled
  constants, and found no gap; the changes it asked for (wording, credit and packaging) are listed in `EDITS.md`.
- Our rebuild of the Lean files and our re-run of the nine scripts (above).
- A separate audit (Claude Code with Claude Opus 5.5, fresh context) built the shipped Lean files again (standard
  axioms only, both kernel checks pass), checked the printed statements and definitions against the compiled ones
  and Luk–Oh's source, re-derived the fall-off step of `solution/lean/LOCAL_FACTS.md`, re-ran the nine scripts from
  an empty copy, and checked the credit wording, the references, the trace and the package files.

**Not included.** The run's working folders (`code/`, `sources/`, `scratch/`), its review reports, `log.md`, `plan.md`,
`status.json` and ten further scripts of `solution/code/` (the checks of the supplements and the numerical evolutions);
see `EDITS.md`. The session records of the run, of its main agent and of its 123 subagents, are in `trace/` (pc-trace/1,
redacted and shortened; `trace/README.md`).

**The run.** Claude Code 2.1.358 with Claude Opus 5.6 (effort max), in a container with internet access (scholarly
sources, PyPI and the Lean and Mathlib release servers; audited), with a budget of 48 h. It ran from 2026-12-30T07:37:30Z
to 2027-01-01T07:33:33Z and ended by itself, without a resume; cost $1,195.00 (Claude Code's own total). It launched 123
subagents: 73 referees and 49 helpers that wrote Lean files, all of the same model, and one one-message test, which the
session records as Claude Haiku 4.5.

**Files.** 458 files, 11.4 MB without this README and SHA256SUMS.txt (trace/: 255 files, 6.7 MB). `SHA256SUMS.txt` lists the sha256 of every other file.

---

# PC-016219: complete, asymptotically flat, spherically symmetric Einstein–scalar solutions scatter, and critical solutions of uniformly asymptotically flat families are naked singularities

**Claim type: full solution** of the problem as posed: alternative (b), a complete critical solution that blows up at infinity, cannot occur, and critical solutions of uniformly asymptotically flat families are naked singularities. Scope: "asymptotically flat" is read as fall-off of an order ω′>1/2; the problem does not fix it, and without a condition of this kind complete solutions that blow up at infinity exist (see "Existence" below). The data are C¹ characteristic data, or smooth Cauchy data on R³. For Cauchy data the fall-off means: φ and the deviation of the metric from the flat one are O(s^{-ω′}), the second fundamental form and the normal derivative of φ are O(s^{-1-ω′}), and each derivative along the slice gains a factor 1/s, where s is the proper distance from the centre. (The usual definition in asymptotically flat coordinates implies these bounds, with the same exponent if it is smaller than 1, otherwise with every ω′<1: `solution/lean/LOCAL_FACTS.md`. Condition (C) in section 8 of `solution/solution.md` is a little weaker and is enough.) The statement on critical solutions is about families that are continuous on compact sets with a uniform decay bound (for example every family that is continuous in a weighted norm that controls the decay).

What supports the proof:

- **Machine-checked proofs (Lean 4).** The main statements have formal proofs. For Cauchy data on R³ these are the exclusion of alternative (b), for every future causally geodesically complete solution of Einstein's equations with asymptotically flat data that is given in global double null coordinates (that the maximal development exists is quoted; that it has such coordinates, and that the usual asymptotic flatness gives the bounds that Lean assumes, is proved on paper), and Theorem B below (critical solutions are naked singularities), given two properties of the maximal developments that are proved on paper (extension principles, and continuous dependence on the data). For characteristic data, set up as in Luk–Oh's paper, both are proved without these assumptions (that the usual maximal development has the form that Lean uses is taken as standard: item 6 of the list in `solution/lean/README.md`); there "complete" means that the radial null geodesics are complete. A reader has to judge whether the definitions in Lean mean what they should, and to check the steps that are not in Lean. For the first, [`solution/lean/PROBLEM.md`](solution/lean/PROBLEM.md) explains the two Lean theorems that answer the problem; for the second, see the section "Machine-checked part".
- **Complete readings** by agents with fresh context (subagents of the same model as the author, not independent), who saw only the written files, derived every step again and tried to construct counterexamples. The last ones (reviews 37–39 for the main text, one part each, and review 18 for both supplements) found no error.
- **Second proofs.** In eighteen further tests agents were given the statements of the steps, but no proofs, and were told to refute or to prove them. They refuted none and wrote proofs of all of them. (The last four, reviews 63, 64, 69 and 72, are about the steps from the maximal development of data on R³ to the Lean definitions; reviews 68, 71 and 73 refereed them.) So Theorems A and B have a second proof, step by step; four further agents refereed it, each of them a different part. Theorems E, F and G of the supplements have a second proof too, but most of it has been read only by the author, and only quickly.
- **Computer algebra** for the field equations, the identities and the constants.

What earlier reviews found in the texts is repaired. The last gap, which the complete readings had missed, was found when the second proofs were refereed: one line was missing in the proof of Lemma 8 (geodesic completeness); it is in the text since version 21. [`reviews/README.md`](reviews/README.md) lists all reports, says which report covers which step and where the second proofs are, and lists the changes since the last complete readings.

## Result

**The question** (Kehle–Unger, Remark 1.4). A continuous family of asymptotically flat data on R³ leads from a complete solution to a black hole. Its critical solution is the development of the data at λ_∗, the supremum of all parameters with a future complete development. Can it be complete without dispersing? By Luk–Oh's dichotomy (their Theorem 3.14) a complete solution with asymptotically flat data either scatters in BV, that is, the mass and the integrals ∫|∂\_v²(rφ)|dv and ∫|∂\_v log ∂\_v r|dv along the outgoing light cones tend to 0 at late times; or it blows up at infinity, that is, at least one of the three quantities in their Def. 3.12 is infinite: the supremum of 1/∂\_v r on the centre, and two integrals over the spacetime. The second case is alternative (b) of the problem.

**The answer for the data of the problem,** that is, for Einstein's equations with a real massless scalar field and smooth, spherically symmetric, asymptotically flat Cauchy data on R³ with a regular centre:

> **1. Alternative (b) cannot occur** (Corollary D in `solution/solution.md`). If the development of such data is future causally geodesically complete, then the solution scatters in BV and does not blow up at infinity. (Luk–Oh define both notions for data on a light cone. Here they are applied to the future of the light cone of the centre of the initial slice.) This is a statement about each single solution, so it does not matter which family is considered, or in which topology it is continuous.
>
> **2. Critical solutions are naked singularities** (Theorem B). Let the data depend continuously on a parameter λ∈[0,1] on compact sets (the metric and φ in C², the second fundamental form and the normal derivative of φ in C¹), with one decay bound for all λ (section 8, "Convergence"). Suppose that the development for λ=0 is future causally geodesically complete and that the one for λ=1 contains a black hole. Then the critical solution is a naked singularity: after finite proper time the centre ends in a first singularity where the curvature is unbounded, there is no black hole region, and future null infinity is incomplete.

**The theorems behind this answer** are about C¹ data on an outgoing cone from a regular centre that are asymptotically flat of order ω′>1/2. (Luk–Oh, Def. 2.9, ask for ω′>1. Order >1/2 is what makes the mass finite.)

> **Theorem A.** (a) If the development is future causally geodesically complete, then 1−2m/r ≥ g_∗ with a universal constant g_∗>0, the solution scatters in BV on whole cones (Luk–Oh, Def. 2.4 (2), (3) with R=∞), and it does not blow up at infinity (Luk–Oh, Def. 3.12). It is enough that the radial null geodesics are complete (their Def. 2.4 (1)).
> (b) If only 1−2m/r ≥ g > 0 is known on the maximal development, then the solution either scatters, or is a naked singularity as described above.

> **Theorem B.** Take a family of data that is continuous in C¹ on compact sets, with a uniform bound on the weighted C¹ norm. If one end is future complete and the other is not, then the critical data develop into a naked singularity. This holds for characteristic data and, with continuity as in result 2 above, for smooth, uniformly asymptotically flat Cauchy data on R³. The initial slice may contain trapped and antitrapped spheres.

> **Supplement (Theorems E and F).** For C¹ characteristic data of finite total variation with φ→0 at infinity it is also true that no complete solution blows up at infinity, without any decay rate and even with infinite mass. These are the C¹ data in the class of Luk–Oh's dichotomy theorem (their Theorem 3.14). If the mass is finite, Theorem A (b) holds for them too, and Theorem B holds for families with bounded mass and uniformly small variation near infinity.

> **Supplement 2 (Theorem G).** The statement about complete solutions does not need C¹ data. It holds for solutions of bounded variation, in the whole class of Luk–Oh's dichotomy theorem: a BV solution (their Def. 2.1) with BV initial data that satisfies their Def. 2.4 (1) does not blow up at infinity, and it is globally BV scattering if its initial mass is finite. Jumps of ∂\_v(rφ) of any size that the solution survives are allowed. Not treated are Theorem A (b) for BV data, families of BV data, and the completeness of all causal geodesics of a BV solution.

Consequences:

- **Existence.** Future complete solutions that blow up at infinity do not exist for asymptotically flat data, nor for characteristic data of finite total variation with φ→0, whether C¹ or only of bounded variation. (For solutions that are only of bounded variation, "future complete" means Luk–Oh's Def. 2.4 (1).) So, by the two supplements, in Luk–Oh's dichotomy theorem blow-up at infinity never occurs. (For infinite initial mass BV scattering, as it is printed there, fails too, because it contains that the final Bondi mass vanishes; see the supplement, section 10, remark 1.) Outside this class complete solutions that blow up at infinity do exist: Luk–Oh–Yang's complete solutions with pulse trains (Proposition 11, infinite mass), and smooth data of finite mass with φ=O(1/r) but infinite total variation (Proposition 17 in the supplement).
- **Naked singularities from smooth data** (Corollary C): for every Φ∈C_c^∞((1,∞)), Φ≢0, there is an a_∗>0 such that the characteristic data ∂\_v(rφ)(1,v)=a_∗Φ(v) develop into a naked singularity. There are also smooth, asymptotically flat Cauchy data on R³ with compactly supported scalar field that develop into a naked singularity. Such data were found before only with computer assistance and near Choptuik's solution (#8444; Neko2333OWO, https://doi.org/10.5281/zenodo.24226610; Tunguz, https://doi.org/10.83249/cmmy-xs58, for one family of Cauchy data). Here they arise for every profile Φ and at the threshold of every family with uniform decay, by an argument without computer assistance.
- **Caveat on the topology.** Without the uniform decay bound the critical solution can be Minkowski space (section 0 of the solution). Alternative (b) stays excluded, but alternative (a) cannot be claimed.

The exact statements and the full proof are in [`solution/solution.md`](solution/solution.md). The case without a decay rate is in [`solution/supplement_finite_variation.md`](solution/supplement_finite_variation.md), and solutions of bounded variation are treated in [`solution/supplement_bv.md`](solution/supplement_bv.md); the main text does not depend on them. Definitions and theorem numbers are in [`solution/definitions.md`](solution/definitions.md).

## Machine-checked part

The folder [`solution/lean/`](solution/lean/README.md) contains proofs in Lean 4 with the library Mathlib (161 files, about 49 300 lines). No proof is omitted, and only Lean's three standard axioms are used. Lean's kernel, its proof checker, accepts all proofs. A second checker, written in Rust (nanoda), accepts the 56 final theorems with everything on which they depend. The two theorems that answer the problem speak of future causal geodesic completeness, like the problem. So does `CauchyDev.alternative_b_excluded_of_einstein` (the first of them for functions that satisfy Einstein's equations). In the other ones "complete", said of a solution, means that the radial null geodesics are complete; for asymptotically flat Cauchy data the two notions are proved to be equivalent.

The theorems are about the functions r, Ω², φ of two null coordinates and the reduced equations for them. That these are Einstein's equations with a massless scalar field for the metric −Ω²du dv+r²dS² is proved in Lean, too, for Cauchy data and functions of class C², at the points off the initial slice, off the centre and off the axis of the angular coordinates (`CauchyDev.of_einstein` and `CauchyDev.einsteinScalar`; the Ricci tensor is defined there by its usual formula in coordinates). Two more facts about this metric are proved in Lean (section 9 of `solution/lean/STATEMENTS.md`). Off the centre, the curves by which Lean describes the causal geodesics are its causal geodesics, up to rotations (these are treated on paper). Off the initial slice, the centre and the axis, its Kretschmann scalar is at least 4(2m/r³)².

| Statement | Assumed |
|---|---|
| **Complete solutions, Cauchy data on R³** (Corollary D for a given development). A future causally geodesically complete development of asymptotically flat data has no trapped spheres, does not blow up at infinity (Luk–Oh, Def. 3.12) and scatters globally in BV (Def. 2.4 (2), (3) with R=∞); it has no black hole region, and 𝓘⁺ is complete. For such data it is enough that the radial null geodesics are complete; then all causal geodesics are complete, too (Lemma 8 for Cauchy data). *With the steps named below this excludes alternative (b).* | nothing; the development is given in global double null coordinates |
| **Complete solutions, characteristic data** (Theorem A (a), except for its conclusion that all causal geodesics are complete). The same, with 1−2m/r ≥ g_∗, for C¹ data of any order ω>1/2. | nothing |
| **Critical solutions, characteristic data** (Theorem B, first part of Corollary C, Proposition A (1), (2) and a part of (3)). C¹ data have a unique maximal solution without trapped spheres (the one on the set 𝒫 in section 0 of the text); r, m and ∂\_r²(rφ), with ∂\_r along the outgoing cones, depend continuously on the data on compact sets. The critical data of every family as in Theorem B have a maximal development, and it is a naked singularity; here trapped spheres are allowed in all developments. For every Φ∈C_c^∞((1,∞)), Φ≢0, there is an amplitude a_∗ for which the solution is such a naked singularity; for C¹ profiles Φ≢0 with fall-off of an order ω>1/2 the same is proved in the class without trapped spheres. | nothing |
| **The same with Kehle–Unger's assumption for the last member of the family.** If the first member has a complete development and the maximal development of the last one contains a black hole region 𝓜∖J⁻(𝓘⁺), then the critical parameter is neither the first nor the last one, and the critical solution is a naked singularity: not complete, without a black hole region, and with an incomplete 𝓘⁺. | characteristic data: nothing (that the usual maximal development has the form that Lean uses is taken as standard: item 6 of the list in `solution/lean/README.md`); Cauchy data: as in the next row |
| **Critical solutions, Cauchy data on R³** (Theorem B). | two properties of the maximal developments: extension principles, and continuous dependence on compact sets (proved on paper: Appendices A and B, and `solution/lean/LOCAL_FACTS.md`); the developments are given in global double null coordinates |

"Naked singularity" means here: the solution exists exactly up to a last light cone; there are no trapped spheres and no black hole region, and 𝓘⁺ is incomplete; every outgoing cone is complete, and the last one reaches infinity; the total Bondi time and the proper time of the centre are finite; 2m/r³ is unbounded near the end of the centre, and the solution cannot be extended to this point (as a solution of the same kind).

What no program can check is whether the statements say what they should. For the problem as posed two of these theorems are enough: [`solution/lean/PROBLEM.md`](solution/lean/PROBLEM.md) contains them with the 23 definitions that they need (319 lines of Lean) and explains each block in the usual notation. [`solution/lean/STATEMENTS.md`](solution/lean/STATEMENTS.md) contains all final theorems with all definitions on which they depend (about 1190 lines, copied from the files; the list of definitions was computed by Lean). Agents with fresh context (subagents of the same model as the author) compared the theorems with the text and with Luk–Oh's definitions, each theorem by an agent who had not written it (reviews 46–53 and 56, review 57 for causal geodesic completeness and the two theorems in `solution/lean/PROBLEM.md` in their present form, review 60 for Einstein's equations and the geodesics of the four-dimensional metric, and review 61 for its curvature and for `CauchyDev.alternative_b_excluded_of_einstein`; `reviews/README.md`, part 5, lists what each reviewer could see).

Not in Lean are, above all:

- what concerns the centre of the spacetime, where the angular coordinates are singular: that Lean describes the causal geodesics through the centre correctly (`solution/lean/LOCAL_FACTS.md`, last section), and, for Theorem B, that a smooth solution of the reduced equations with a regular centre is a smooth spacetime there;
- Lemma 8, the completeness of all causal geodesics, for characteristic data;
- for Cauchy data the existence of the maximal development (quoted), its global null coordinates, the step from the usual asymptotic flatness to the bounds in `CauchyDev.FallOff` (both in `solution/lean/LOCAL_FACTS.md`), and the two properties of the development that Theorem B assumes (last row of the table);
- for characteristic data, that the equations in the definitions of the solutions follow from Einstein's equations (computer algebra); and for Theorem B that a smooth solution of the reduced equations is a part of the maximal development;
- that smooth data give smooth solutions, and the last two sentences of Theorem A in the text (lower bounds for ∂\_r²(rφ) near the singularity);
- Theorem A (b), Corollary C for Cauchy data, section 9, and the two supplements.

The full list is in [`solution/lean/README.md`](solution/lean/README.md), section "What is not proved in Lean"; it says which items the exclusion of (b) needs and which ones Theorem B needs. That file also contains the correspondence between the files and the steps of the proof, and the commands for building.

## Open part addressed

Luk–Oh proved that a complete solution whose data have finite total variation and φ→0 either scatters in BV or blows up at infinity (their Theorem 3.14), and left open whether solutions that blow up at infinity exist (their Remark 3.13). Kehle–Unger (Remark 1.4) asked to rule it out for critical solutions. The problem statement adds that critical solutions would then be naked singularities.

## Method

1. **Gap bound** (An–Chen–He): 1−2m/r ≥ g_∗ wherever the ingoing rays reach a regular centre.
2. **No quiet window** (Lemma 3): mass cannot sit inside a fixed radius for a long time with almost no flux through it. A weighted energy estimate towards the centre would otherwise violate the gap bound.
3. **Halving** (Proposition 4): if the mass is concentrated at scale ℓ, then within a time of order ℓ the same description holds at scale ℓ/2. Inputs are an exact balance law on r=const, the conserved shift current of the scalar field, and step 2.
4. **Summation:** the steps shift an ingoing ray inwards by a bounded total amount, so all of them together take a finite Bondi time. So either the solution lives longer, then r|∂\_r²(rφ)| is small on a whole cone, and an explicit barrier gives decay; or the solution ends after a finite Bondi time.
5. **Criticality:** the gap bound has a universal constant, so it passes to limits of complete solutions. Scattering is stable, so a critical solution does not scatter. By step 4 it is a naked singularity.

**Supplement.** Let ∂\_r be the derivative along the outgoing cones. Without a decay rate, r|∂\_r²(rφ)| need not become small at large r. This second derivative is split as ∂\_r²(rφ)=P+Q. P is transported from the data and small in L¹ on dyadic shells, r|Q| is small pointwise. If the iteration meets a shell on which P is not small, it goes back to a larger scale. Every such step uses up some of the total variation of the data, at least an amount controlled by the ratio of the new scale to the earlier ones, so the scales are still summable.

**Supplement 2.** For BV solutions the same argument runs with measures instead of ∂\_r²(rφ)dr up to a cone on which the variation is small on every dyadic shell. After that cone the solution is the limit of C¹ solutions with mollified data. This is shown by a weighted L¹ comparison at equal area radius, a device of An–Chen–He, and it also gives the uniqueness of the BV solution that is needed. A new estimate is needed where a large jump arrives at the centre: the null structure is linear in two quantities that vanish behind the jump in the exact scale-invariant solution with one jump, and a Gronwall argument with a scale-invariant weight gives the finiteness of Luk–Oh's integrals.

The local theory for C¹ data is proved in Appendix A. So for characteristic data the proofs of Theorems A, B, E, F and G are self-contained. (Proposition 11 rests on two results of Luk–Oh–Yang, which are quoted: their Theorem 1.1 and Proposition 3.18.) For Cauchy data one fact is quoted: smooth data on R³ have a unique maximal globally hyperbolic development (Kommemi, Proposition 2.1, after Choquet-Bruhat and Geroch). That for spherically symmetric data it has global null coordinates of the form used here is proved from this in `solution/lean/LOCAL_FACTS.md`. The extension statement and the continuous dependence on the data that section 8 needs are proved in Appendix B.

## Where to start checking

**The Lean statements.** Because the main statements are machine-checked, the most useful check by a human is to compare the Lean statements with the problem. [`solution/lean/PROBLEM.md`](solution/lean/PROBLEM.md) is made for this: the two theorems on Cauchy data, `CauchyDev.alternative_b_excluded` (alternative (b) is excluded) and `CauchyDev.critical_solution_alternative_a` (critical solutions are naked singularities), with their definitions and with explanations.

**The parts without a machine check.** For the problem as posed (Cauchy data) these are above all:

- that the maximal development has global null coordinates in which the solution has the form that Lean uses, also at the centre (section 8, "Data"; the proof is in `solution/lean/LOCAL_FACTS.md`, and the existence of the development is quoted); that the equations in this form are Einstein's equations is in Lean for the points off the initial slice, off the centre and off the axis of the angular coordinates, which is enough for the exclusion of (b);
- the extension principles and the continuous dependence (Appendices A and B, and `solution/lean/LOCAL_FACTS.md`, which puts them into the form that Lean uses);
- that Lean describes the causal geodesics that run through the centre correctly (`solution/lean/LOCAL_FACTS.md`, last section; reviews 57 and 58 compared the definition with the spacetime, and review 69 is a second proof, written from the statements alone; off the centre this is in Lean, up to rotations);
- that the definitions of "black hole region" and "𝓘⁺ is complete" in Lean are the usual ones (section 0; item 8 of the list in `solution/lean/README.md`), and that the formulas for the Ricci tensor, for the geodesics and for the curvature in `solution/lean/ScalarCollapse/Einstein.lean` and `EinsteinCurv.lean` are the usual ones (two pages).

Of these points the exclusion of alternative (b) needs only the first one and, from the last one, that the formulas in `Einstein.lean` are the usual ones. (It does not need the third one, because it is enough that the radial null geodesics are complete: `CauchyDev.no_blow_up_at_infinity` in `solution/lean/STATEMENTS.md`.) It also needs that asymptotically flat data satisfy the bounds in the Lean definition `CauchyDev.FallOff` (proved in `solution/lean/LOCAL_FACTS.md`; item 2 of the list in `solution/lean/README.md`). Theorem A (b) is not needed if one relies on the Lean proof of Theorem B; the proof in the text uses it. The full list is in `solution/lean/README.md`.

**The proof.** To understand it, or to look for an error in the text, these are the places, in this order (section numbers of `solution/solution.md`). For complete solutions the Lean proofs cover items 1, 2, 3 and 5, and item 4 with a shortcut. For Theorem A (b), Proposition 4, Lemma 3 and Lemma 5 are proved only on paper.

1. **Section 4, Proposition 4 (halving).** The central new step. The order in which the constants are chosen (T₁, ε₃, ε₄, K₀, then A, then K and δ) and the use of Lemma 3 in Step 3 decide whether it works.
2. **Section 3, Lemma 3 (no quiet window).** New, and short. Two independent proofs are given. The second one is about ten lines long and uses a single identity with the weight r^k, so it is the easier one to check. In the first one an energy bound is carried from r=ρ₀ inwards by Gronwall's inequality, under the bootstrap assumption that the fluxes F_u, F_v are at most 1. Then the ingoing ray through the initial point reaches r=2m₀, and there 1−2m/r would be smaller than the gap.
3. **Section 5, Lemmas 5 and 7.** All steps together take a finite Bondi time. This does not follow from the times in Proposition 4 alone, which are measured at smaller and smaller radii; it uses the bound (4.0) for the displacement of ingoing rays. And r|∂\_r²(rφ)| ≤ 1/50 on one cone suffices for global existence and decay.
4. **Section 7, Proposition 9 and Theorem B.** Half a page: the gap passes to limits, and scattering is stable.
5. **Section 2, Lemma 1 (gap bound).** Due to An–Chen–He; the proof is repeated here in a few lines.

Section 6 (decay, completeness, curvature) and Appendices A and B (local theory) are longer but routine. Section 8 (Cauchy data) contains no new idea, but the problem is posed for such data, and versions 1 and 2 had their most serious mistakes there (they are repaired; see `reviews/README.md`, part 3). So its parts without a machine check deserve the same care as sections 3 to 5. The second proofs, which can be read next to the text, are listed in `reviews/README.md`, part 2. Review 17 (`reviews/review17_final_cold_reading.md` of the run; the report is not part of these materials, the referee's session is in `trace/subagents/`), section 2.16, lists seven attempts to find a counterexample or a contradiction, and says why each of them fails.

**What depends on what.** Lemma 1 and Lemma 3 use only the equations (E1)–(E6). Proposition 4 uses Lemma 3, and Lemma 2 for the fact that every cone reaches r=2Aℓ. Lemma 5 uses Proposition 4 and Lemma 2, Lemma 7 uses Lemmas 2 and 6 and the continuation criterion in Proposition A. Theorem A (b) combines Lemmas 2, 5, 6, 7, 8 and section 6; part (a) adds Lemma 1. Proposition 9 uses Theorem A, Lemmas 1, 2, 6, 7 and the continuous dependence in Proposition A. Theorem B follows from Proposition 9 and Theorem A. Cauchy data need in addition Lemma 10 and Appendix B. The order of the text is the logical order; only the local theory in the appendices is used before it appears.

## Reviews

See [`reviews/README.md`](reviews/README.md): the complete readings, what the blind tests cover and what they do not cover, a table of all reports with their outcome, and the changes since the last complete readings. Installed are version 32 of the main text, version 5 of the supplement and version 8 of supplement 2.

## Files

| Path | Content |
|---|---|
| `solution/solution.md` | statements, proof, credit, what is quoted, what is not covered |
| `solution/solution.pdf` | the same text, typeset (made from the Markdown file by `make_pdf.py`) |
| `solution/supplement_finite_variation.md` (`.pdf`) | supplement: data of finite total variation without a decay rate |
| `solution/supplement_bv.md` (`.pdf`) | supplement 2: solutions of bounded variation, with jumps |
| `solution/definitions.md` | definitions and theorem numbers in Luk–Oh and Kehle–Unger |
| `solution/lean/README.md` | the machine-checked proofs: what is proved, what is not, correspondence with the text, how to build |
| `solution/lean/PROBLEM.md` | the two Lean theorems that answer the problem as posed, with the definitions that they need, explained in the usual notation |
| `solution/lean/STATEMENTS.md` | all final Lean statements with all definitions on which they depend |
| `solution/lean/LOCAL_FACTS.md` | the steps on paper from the maximal development of data on R³ to the Lean definitions: its null coordinates, asymptotic flatness, the two properties that the Lean theorems on families assume, and what "complete" means |
| `solution/lean/ScalarCollapse/`, `solution/lean/ScalarCollapse.lean` | the Lean files; the second one lists the final theorems and prints their axioms |
| `solution/lean/CHECKS.txt` | record of the submitter's rebuild from official sources: build, axioms, nanoda and leanchecker (it replaces the run's record) |
| `solution/code/check_solution_identities.py` | sympy check of (E3)–(E8) and of the identities of sections 2–4, with (3.1) |
| `solution/code/check_constants.py` | the numerical constants of Lemmas 1, 3 (first proof) and 7 and of Proposition 4, and an explicit admissible A |
| `solution/code/check_section6.py` | equations in metric form (1.1), (E1) and (E2) from (1.1), geodesic identity (6.2), parallel transport, geodesic equations of the four-dimensional metric |
| `solution/code/check_direct_decay.py` | exponents of section 6 for all decay rates, identities of Appendix A.1 |
| `solution/code/check_persistence.py` | identities for Proposition A (4): smooth data give smooth solutions, also at the centre |
| `solution/code/check_curvature.py` | Kretschmann formula (6.3) and the interpolation used for curvature blow-up |
| `solution/code/check_centre_identities.py` | Taylor expansion at the centre, for Proposition 11 |
| `solution/code/check_cauchy_family.py` | constraint equations (also with K_ss≠0) and the example family of Cauchy data |
| `solution/code/check_cauchy_local.py` | Appendix B: field equations from the Ricci tensor of the metric, and all identities used there |
| `solution/code/make_pdf.py` | makes the PDF files from the Markdown files |
| `solution/code/requirements.txt` | pinned versions of the Python packages (added by the submitter) |
| `solution/code/output/` | saved output of the nine scripts above (the run's outputs) |
| `reviews/README.md` | record of all reviews: coverage, outcome, changes since the last complete readings (the reports themselves are not part of these materials; the session of each referee is in `trace/subagents/`) |

Not part of these materials: the run's working folders (`code/`, with copies of the scripts, the literature searches and helpers; `sources/`, the papers that were opened, as LaTeX source or text; `scratch/`, with drafts, raw outputs, the files of statements for the blind tests and the referees' own check scripts), its review reports with the versions of the texts and the differences between them, the ten other scripts of `solution/code/` with their outputs (the checks of the supplements and the numerical evolutions), and its `log.md`, `plan.md` and `status.json`. The proof needs none of them.

## Reproduce

```
cd solution
python3 -m venv venv && venv/bin/pip install -r code/requirements.txt
for s in check_solution_identities check_constants check_section6 check_direct_decay check_persistence check_curvature check_centre_identities check_cauchy_family check_cauchy_local; do
  venv/bin/python -I code/$s.py    # each ends with ALL OK, or returns an error code
done
```

Each of these commands takes between 1 and 60 seconds. The Lean proofs (they need Lean 4.37.1, which takes 3.3 GB, and about 4 GB for Mathlib and the compiled files; details and times in `solution/lean/README.md`):

```
cd solution
git clone --depth 1 --branch v4.37.1 https://github.com/leanprover-community/mathlib4
(cd mathlib4 && lake exe cache get)   # compiled files of Mathlib (optional; about 7 minutes)
cd lean
LEAN_NUM_THREADS=8 lake build     # without the cache it compiles what it needs of Mathlib first; prints the axioms of the final theorems at the end
./check_kernels.sh                # checks an export of the final theorems with nanoda and leanchecker
```

The saved outputs of the nine scripts are in `solution/code/output/`; the submitter's re-run from an empty copy is `check_output.txt` of these materials. The PDF files are made in `solution/` with `pip install typst==0.15.2 markdown-it-py==4.4.0` and `python3 code/make_pdf.py solution.md solution.pdf` (the same for the two supplements). Tested with Python 3.12, sympy 1.14.0, mpmath 1.3.0, numpy 2.2.6, typst 0.15.2 and markdown-it-py 4.4.0.

The nine scripts check algebra, exponents and constants of the proof. The run also tested identities, the barrier, the bounds of Proposition 12, the behaviour that Theorem E predicts and the picture of the naked singularity in Theorem A (b) on numerical evolutions; these scripts and their outputs are not part of these materials, and the two results below are numerical, not proved. The constants in Proposition 4 are far outside any numerical range, so the evolutions are no evidence for it.

What the near-critical run shows (numerical, not proved): for one family of pulses at h=0.0008, the largest value of r|∂\_r²(rφ)| in r ≤ t_+−t stays above 1.6 for t_+−t from 1 down to 10⁻⁵ (Theorem A (b) in the text gives the lower bound 1/50 for a region that contains this one), and the zeros of the central field are spaced by about 1.73 in −log(t_+−t). Half of Choptuik's period is 1.72.

What the threshold test shows (numerical, not proved): if a critical solution were of type (b), for example a metastable state, then the Bondi time T(a) after which r|∂\_r²(rφ)| ≤ 1/50 holds on whole cones would be unbounded as a→a_∗ from below. For eight different families (one bump, derivative of a bump, narrow bump far out, two bumps of opposite sign, wave packet, smooth step, bump on a slow tail of order 0.6, second bump after a strong fixed one) it converges instead: from a=a_∗(1−10⁻⁷) to a_∗(1−10⁻⁹) it grows by at most 0.008, and the increments over two decades that start at a/a_∗ = 1−10⁻³, 1−10⁻⁵ and 1−10⁻⁷ decrease by a factor between 4 and 7 from one to the next. With half the step size (`threshold_families.py 8 0.001`) T(a) changes by at most 0.007. This agrees with Theorem B, by which the critical solution has finite total Bondi time.

## Sources (all opened; of two of them only the abstract, as marked)

- Kehle, Unger, *Extremal black hole formation as a critical phenomenon*, https://arxiv.org/abs/2402.10190 (the problem)
- Luk, Oh, *Quantitative decay rates for dispersive solutions to the Einstein-scalar field system in spherical symmetry*, https://arxiv.org/abs/1402.2984 (definitions, dichotomy, decay theorems)
- An, Chen, He, *An absolute continuity extension principle for Einstein–Maxwell–charged scalar field system with finite terminal Doppler exponent*, https://arxiv.org/abs/2612.33501 (gap bound; the device for uniqueness used in supplement 2; dated 2026-12-20, after the literature date of the problem page, 2026-12-18)
- Kommemi, *The global structure of spherically symmetric charged scalar field spacetimes*, https://arxiv.org/abs/1107.0949 (Proposition 2.1: maximal development of spherically symmetric Cauchy data; Theorem 1.1: Christodoulou's definition of complete null infinity; Theorem 1.8, the extension principle, is mentioned but not used)
- Christodoulou, *The problem of a self-gravitating scalar field*, Commun. Math. Phys. 105 (1986) 337, https://doi.org/10.1007/BF01205930 (local theory; model for Appendix A)
- Luk, Oh, Yang, *Solutions to the Einstein-scalar-field system in spherical symmetry with large bounded variation norms*, https://arxiv.org/abs/1605.03893 (complete solutions of infinite mass)
- Christodoulou, *A mathematical theory of gravitational collapse*, Commun. Math. Phys. 109 (1987) 613, https://doi.org/10.1007/BF01208960 (final mass zero for complete solutions)
- Angelopoulos, Kehle, Unger, *The moduli space of dynamical spherically symmetric black hole spacetimes and the extremal threshold*, https://arxiv.org/abs/2603.10378 (the survey named in the problem; it calls the critical collapse picture in 3+1 dimensions completely open)
- Cicortas, Rodnianski, *On critical collapse in the (2+1)-dimensional Einstein-scalar field system*, https://arxiv.org/abs/2612.15843 (critical collapse with locally naked singularities in 2+1 dimensions; nearest prior work for Theorem B)
- Cicortas, Kehle, *Discretely self-similar exterior-naked singularities for the Einstein-scalar field system*, https://arxiv.org/abs/2412.09540 (abstract: exterior regions; they call attaching a smooth interior an open problem)
- Reiterer, Trubowitz, *Choptuik's critical spacetime exists*, https://arxiv.org/abs/1203.3766 (abstract: computer-assisted existence of a solution interpreted as Choptuik's)
- Christodoulou, *The instability of naked singularities in the gravitational collapse of a scalar field*, Ann. of Math. 149 (1999) 183–217, https://arxiv.org/abs/math/9901147 (Theorem 4.1: positive codimension of the set of naked singularities; compared with Theorem B in section 10)
- Neko2333OWO, *The exterior of the Choptuik spacetime and a characteristic completion*, Zenodo, https://doi.org/10.5281/zenodo.24226610 (Theorem B: with computer assistance, a naked singularity from one smooth characteristic datum near Choptuik's solution; credited in section 10 of the solution)
- Tunguz, *A spherical threshold for scalar collapse and the final Bondi mass. A computer-assisted proof in four stages*, alphaXiv, https://doi.org/10.83249/cmmy-xs58 (Theorem 1.1 and Proposition 6.4: with computer assistance, one asymptotically flat family of Cauchy data whose critical member has unbounded central curvature; Theorem S5.1.1: a one-cone dispersion criterion of the same kind as Lemma 7; credited in section 10 of the solution)
- Physics Commons #8444 (PC-981), https://github.com/OpenRSI-Foundation/physics-commons/issues/8444 (Theorem 6(c) and Corollary 8: with computer assistance, naked singularities on the threshold hypersurface near Choptuik's solution; an earlier submission of ours, not used here)

## Limitations

- Theorems A, B, E and F need C¹ data (for Cauchy data: smooth). Theorem A needs asymptotic flatness of order ω′>1/2; the supplement needs characteristic data of finite total variation with φ→0, and for infinite mass it covers complete solutions only. For BV data that are not C¹ only solutions with Luk–Oh's Def. 2.4 (1) are covered (supplement 2), not Theorem A (b) and not families of data; completeness of causal geodesics is not claimed for them. For infinite total variation the statement is false, for infinite mass (Proposition 11) and also for finite mass (Proposition 17).
- Families must be continuous on compact sets with a uniform weighted bound (for characteristic data, bounded mass and uniformly small variation near infinity are enough: Theorem F). Without such a bound the critical solution can be Minkowski space.
- For Cauchy data the existence and uniqueness of the maximal globally hyperbolic development is quoted, not proved.
- The Lean proofs cover the statements listed in the section "Machine-checked part", not the whole text. They show that these statements follow from the definitions in the Lean files. That these definitions describe the problem correctly was checked by fresh-context reviews by agents that had not written the part they checked (subagents of the same model as the author; `reviews/README.md`, part 5). The steps between these statements and the problem that are not in Lean are listed in `solution/lean/README.md`.
- The constants are universal but astronomically large (an admissible A is 10^156). Nothing quantitative should be read into them.
- “Scatters” means global BV scattering: Luk–Oh's Def. 2.4 (2), (3) with R=∞, and none of (1)–(3) of their Def. 3.12. Sharp decay rates are not claimed. For ω′>1 they follow from Luk–Oh's Theorems 3.1 and 3.2; for Cauchy data section 8 gives only an order ω′≤2 on the cone C\_0.
- Nothing is proved about self-similarity, universality or mass scaling of critical solutions, nor about the region beyond the light cone of the singularity.
- Novelty rests on searches on arXiv (by the run up to 2027-01-01, 01:04 UTC; for the submission up to 2027-01-01, 07:53 UTC), INSPIRE (up to 2027-01-01, 01:05 UTC), arXiv's listings of new submissions (read on 2027-01-01, 02:39 UTC; the newest submissions they show are of 2026-12-30) and the Physics Commons issues (up to 2027-01-01, 09:37 UTC), and on four preprints supplied by a human, of which two are related and cited (Neko2333OWO, Tunguz); the other two do not overlap with this work.
