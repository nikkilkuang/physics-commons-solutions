> **Note added for this submission.** This is the run's plan with its status marks, unchanged. M1 and M2 are internal
> checkpoints set by the run's prompt, and "No submission is authorized" refers to the run's instructions. "Review" and
> "hostile review" in it mean the run's self-reviews by the authoring model (`reviews/`), not independent reviews. The
> submitted proof is `solution/solution.md`, with the edits listed in `EDITS.md`.

# Plan for PC-008031

## Target

Write $b_p=\sum_{|S|=p}\widehat f(S)^2$, $b_1>0$, and $\eta(s)=\sum_{p\ge2}b_ps^p$. For each fixed predicate and every $\epsilon>0$, construct finite-depth clause-hypergraph message passing and a finite $\alpha_0$ such that for every fixed $\alpha\ge\alpha_0$, as $n\to\infty$ its rounded assignment has satisfying fraction at least $\widehat f(\varnothing)+(\mathrm{ALG}_{\xi_f}-\epsilon)/\sqrt{\alpha}$ with probability tending to one. Its overlap on each fixed pair-correlation parameter must concentrate. For nonzero $\eta$, the hypothesis is attainment of Sellke's extended Parisi functional for mixture $\eta$ and independent initial Gaussian field law $N(0,b_1)$. Check the equivalence with optimizability under Sellke's conditions. Treat the purely linear case directly.

## Checklist and time boxes

Time boxes below are maximum research time per route before reassessment. Some routes may be unnecessary. The sequence of choices must give the quantifiers in the target.

1. **Done. Source audit and M1.** See sources/milestone1.md and sources/novelty.md. Check official and arXiv versions, exact hypotheses, theorem numbering, and the failed induction. Check Sellke, both El Alaoui–Montanari–Sellke works, Jones et al., and the pinned sibling proof. Search routes are the arXiv API and arXiv HTML search (20 min each), then Semantic Scholar citation lists, with arXiv titles/abstracts to check candidates (40 min). Record service failures and search bounds.
2. **Done. Joint fields and first-phase state evolution, M2.** Primary route (90 min) is a Poisson tree vector central limit theorem with the entire signed clause as one summand and a cavity field excluding the parent. Alternatives are moments indexed by clause labels (90 min) and polynomial comparison against dense AMP using finite graph diagrams (2 h). At fixed system size identify the joint Gaussian polynomial coefficients, without using that limit interchangeably with the tree limit.
3. **Done. Reach the root of the Parisi process.** Use independent vertex Gaussian initialization and the fixed-point covariance recursion with Sellke's scalar map (60 min). Alternatives are a normalized gradient-query initializer (45 min) and direct iteration from the field followed by a scalar variance-matching interpolation (90 min). Check convergence to an approximate fixed point as well as its norm.
4. **Done. Concatenate the incremental phase.** Primary route (2 h) is an independent vertex seed for the first short increment, then one-step delayed clause innovations. Use equal steps in variance time and finite Brownian bridge meshes to drive the Parisi diffusion. Its martingale gives the required Gram matrix at the grid points. In state evolution first pass to the Euler mesh limit at fixed first-phase length and fixed outer grid, then let the first-phase length grow, and finally refine the outer grid on each compact time interval. Alternatives are Sellke's deterministic rescaling and switch (2 h) and transfer of the entire finite dense AMP via energy comparison (3 h).
5. **Done. Recover actual clause energy.** Primary route (90 min) is to add back one signed factor to the cavity histories, expand the final spin function to first order, and identify the result using Gaussian integration by parts and an extra gradient query. Alternatives are a degree-resolved gradient identity with the Onsager terms (2 h) and direct energy increments along the Parisi martingale (2 h). Check diagonal terms, normalization, and the time-one limit.
6. **Done. Finite graph, rounding, overlap, and degenerate cases.** Use smooth bounded final means, independent randomized rounding, and one- and two-root tree convergence (60 min). Alternatives for rounding are a smooth projection plus an error estimate (60 min) and a sign approximation plus terminal norm control (60 min). Prove the purely linear case with the same quantifiers. Check repeated variable positions.
7. **Done. Reproducible verification.** Exact Fourier sums for a signed clause with symbolic and independent enumerative calculations (45 min). Numerical routes are finite sparse 3-SAT message passing (90 min), independent Poisson population dynamics (90 min), and Gaussian quadrature for scalar predictions (45 min). State which numerical coefficients are test inputs.
8. **Done. Written review and delivery.** Write each argument first. Re-read the files in a separate hostile review concentrating on shared signs, leave-one-clause identities, finite-memory indexing, all limit orders and endpoint terms. Record reviews under reviews/, repair and re-review before upgrading the claim. If full proof fails, assess the first-phase or explicit-predicate fallback. Keep status, README, and log current. Review routes were a line-by-line covariance and endpoint audit (90 min), a scalar re-derivation of the implemented handoff (45 min), and independent sign/graph recomputation against the written score identity (60 min).

M1 is due 2027-01-01 01:37 UTC. M2 is due 2027-01-01 07:37 UTC. The deadline is 2027-01-01 19:37 UTC. Work stays local. No submission is authorized.

M2 passed the written review in reviews/M2.md after clarification of moment convergence and query indexing. Equations (5)–(9) are the reviewed first phase.

Finite program and proof are in solution/solution.md §§4–6. Section 7 and the accompanying code report the 36-graph test and its independent recomputation.

## Route decisions and closeout

- **Failed as a transfer proof.** A coefficient CLT at fixed $n$ alone gives no control of an algorithm that adapts to its input as $n$ grows. The marked Poisson-tree proof supplies the ordered limit directly.
- **Failed as an initialization.** An independent Gaussian of variance $s(q)$ gives the correct one-point norm. Its covariance with the first actual reply is zero. Equation (9) is the extra fixed-point property obtained by iterating on the hypergraph.
- **Done.** The equal-variance grid permits a one-query delay with mean-square terminal noise error $2\Delta$. The finite Euler mesh makes the simulated diffusion step a finite local operation. The root-clause Taylor expansion yields (10), including the actual field contribution.
- **Done.** M1 and M2 were completed before their due times. The amended final manuscript passed the separate written review in reviews/full.md. The alternate dense-diagram, scaling-switch and projection routes were unused. No target step is open under the stated hypothesis.
