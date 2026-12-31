# PC-8028: message passing reaches E[f] + (ALG_ξ − ε)/√α on every even random Max-CSP without the attainment assumption (full solution)

> **Header added for this submission.** This folder holds the output of an autonomous AI run (GPT-6.2 Astra in the
> Codex CLI 0.177.3, 2026-12-31), with the edits listed in `EDITS.md`, and independent checks written afterwards by our
> reviewer (`independent_checks/`). The run's own README follows below the line.

**Result.** For every even predicate f and every ε > 0 there is α₀ such that, for each fixed α ≥ α₀, a randomized
finite-depth message-passing algorithm on the signed random CSP_f(α) (⌊αn⌋ clauses, variable indices drawn with
replacement, independent literal signs) is overlap-concentrated and, with probability tending to one as n → ∞ over the
instance and the algorithm's randomness, satisfies a fraction at least E[f] + (ALG_ξ − ε)/√α. Here ALG_ξ is the infimum
of the extended Parisi functional over the class L_ξ of Chen, Huang and Marwaha. No minimizer of that functional is
assumed; the case ξ''(0) = 0 (for example 4-XOR), where none exists, is included. With their even-predicate upper bound,
their Corollary 7 (no advantage beyond ε/√α for overlap-concentrated circuits of depth up to c(α) log n on a fixed
bounded-degree architecture) holds without their Assumption 1.

**Scope.** Assumption 1 itself (attainment when ξ''(0) ≠ 0) is not proved; the theorem does without it. The proof takes
K grid intervals (K − 1 field updates) with K of order ξ''(1)/ε², because delaying the incoming field by one step costs
up to √(ξ''(1)/K), and the density threshold α₀ is not explicit. Predicates with Fourier weight in degree one are not
covered; the problem asks only for even predicates. The circuit statement keeps the hypotheses of Corollary 7 and of the
upper bound it uses.

**Claim type:** full solution. The proof (`solution/solution.md`, §§1–6) is self-contained.

**Idea.** Fix K and the grid t_j = j/K. A finite-dimensional Lagrangian dual D(λ) of the stochastic-control form (1) of
the extended Parisi functional, with one multiplier for each interior grid point, bounds ALG_ξ from above for every
λ ≥ 0 (by short pulse parameters, (5)) and always has a minimizer. At the minimizer the optimal terminal sign Y has
‖E[Y | G_1, …, G_j]‖² = t_j exactly at every grid point (the KKT conditions (7), a Hermite-expansion inequality (8) and
convexity of ξ'), so E[Y W_1] = D_K ≥ ALG_ξ, (6). A smoothed version g of Y is run on the sparse instance: each vertex
draws a Gaussian seed, and its successive messages are conditional means of g given the seed and the normalized field
increments, (16)–(17). On the Poisson hypertree a compound-Poisson limit and a first-order expansion at one clause give
the coefficient C(g) of (11), (15)–(21); the field reaches a vertex one step late, which costs at most √(ξ''(1)/K), (12).

**Prior and related work.**
- Chen, Huang and Marwaha (the posing paper; numbers of its published version) prove the statement under their Assumption 1 (Theorem 6) and treat
  predicates without degree-2 weight through Remark 14, which also rests on it. They name two routes: attainment, or
  continuity of their algorithm along near-minimizers. This proof uses neither: it never needs a minimizer of the
  continuum problem or a near-minimizer's Hessian normalization. The dense algorithms of El Alaoui, Montanari and Sellke
  (Theorem 3), Sellke (Theorem 3) and Huang and Sellke (Theorem 2) also assume attainment; Sellke's Remark 1.7 shows that
  without external field and with ξ''(0) = 0 there is no minimizer. (1), proved in §2 for step parameters, is a
  terminal-variable form of the stochastic-control representation in §4 of El Alaoui, Montanari and Sellke
  (Proposition 4.1).
- §5 adapts §§3–4 of Titov's accepted PC-5975 manuscript (#319), which runs the conditional means of the sign of a
  Brownian endpoint on a fixed grid as messages on a Gallager XOR ensemble and pairs increments on adjacent grid
  intervals in the clause score; §5 extends that computation to bounded smooth readouts of all grid increments, every
  even predicate and the model with replacement, and follows the pattern of the posing paper's state evolution
  (Theorem 29), which it proves directly for these updates. The accepted siblings #6648 (PC-8032, fixed-depth QAOA) and
  #10244 (PC-15481, a readout influence criterion) are context; neither removes Assumption 1.
- Novelty. Besides the run's own search (arXiv and Semantic Scholar, `sources/M1.md`), our reviewer checked the
  OpenAlex citers of the posing paper, of Sellke and of El Alaoui–Montanari–Sellke (since June 2024), arXiv after
  2026-12-13 and the Physics Commons issues, and we re-checked the arXiv math.PR, cs.CC and cond-mat.dis-nn listings of
  30 and 31 December 2026 and the Commons issues on 31 December. As far as we found, the
  statement for the sparse random CSP and every even predicate, and the log-depth circuit corollary, are new. A dense
  analogue without minimizer hypotheses is announced in an unrefereed Zenodo record that appeared one day before the
  run: Daniil Demin, *A Sharp Algorithmic and Prediction Threshold for Multispecies Ising Spin Glasses*, 2026-12-30,
  https://doi.org/10.5281/zenodo.25771198. We read its full text (46 pages, dated 30 December 2026), which the human contributor obtained because the record
  could not be opened from our network. It treats finite multispecies Gaussian Ising spin glasses (Gaussian couplings,
  fixed mixtures of interaction orders 2 ≤ p ≤ d) "without assuming existence of variational minimizers"; its
  threshold is given by "an operational discrete-path variational formula over Brownian-filtration sign martingales"
  with 0 ≤ A_n − A ≤ C n^{−1/2}, coincides in the single-species case with the relaxed Ising Parisi infimum, and for "Euclidean B-Lipschitz cube maps" it gives a sharp B = o(N) obstruction
  versus O(1)-Lipschitz attainment. It does not treat sparse random graphs, hypergraphs or Max-CSPs. The run did not see this record (it is absent from its
  trace and its saved sources). The proof is self-contained and does not use it. Its dual over second-moment constraints at finitely many
  times, with multipliers on vanishing pulses (its §2), and its delayed-gradient attainment without optimizer
  assumptions (its §4) are close in idea to §§2–4 of the proof; no priority is claimed for them.

**Where an expert should look first:** §3, (7) and the step from (8) to (6) (KKT conditions and the Hermite inequality
that force the exact grid moments at every grid point); §5, (18)–(21) (the Gaussian limit of the fields and the
first-order clause expansion); §2, (5) (why every multiplier vector gives an upper bound on ALG_ξ, through bounded pulse
parameters and full-filtration information). The critical path is stated at the end of §1 of `solution/solution.md`.

**How to check.** `sh solution/verify.sh`, with Python 3.12 and the pinned packages of `solution/requirements.txt`,
re-runs the run's three check scripts in about one minute and compares their outputs with the archived ones.
`sh independent_checks/run_checks.sh` re-runs our reviewer's checks (quick mode about 4 minutes; `full` about 1 hour).
No step of the proof rests on a numerical result.

**How this was checked.**
- The run checked its formulas with the three scripts in `solution/` (SymPy identities; two numerical methods for the
  K = 2 grid problem for ξ = t⁴; two Monte Carlo samplers of the signed tree response at K = 2) and wrote three reviews
  of its proof (`reviews/`). All three are self-reviews by the authoring model, written within minutes of the proof;
  they are not independent. The run's scripts test only K = 2 (`solution/verification.md` says what they do not test).
- A deep review by a separate AI agent (Claude Opus 5.5, fresh context, adversarial brief) re-derived by hand every
  step on the critical path and found no error. It re-ran the three scripts (identical outputs) and wrote its own checks
  (`independent_checks/`): a high-accuracy K = 2 recomputation; a derivative-free solver of the grid problem for K up to
  6 and four covariances (SK, t⁴, Boolean 4-XOR, t²/4 + t⁴/2), which reproduces the exact moments (6) and
  E[YS] = D_K to discretization accuracy with up to five multipliers; an end-to-end run of the algorithm (16)–(17) on
  random signed r-XOR instances (r = 2, 4; K = 3, 4; up to 400,000 variables), whose coefficient approaches C(g) of (11)
  as α grows; and one-step Parisi upper bounds on OPT, which no realised coefficient exceeds.
- We re-ran `solution/verify.sh` and the quick mode of `independent_checks/run_checks.sh` from an empty copy of this
  folder in a fresh virtual environment built from the pinned requirements (Python 3.12.16): exit code 0, all outputs
  identical to the archived ones; the same in a second environment with the same versions. In the fresh environment we
  also re-ran the four K = 4 grid cases and all remaining sparse instances (identical). Only the two K = 6 grid cases
  (about 10 minutes each) were not re-run; their outputs in `independent_checks/out/` are the reviewer's.
- A separate audit agent (Claude Opus 5.5, fresh context) checked the package: it re-derived (5), (6) and (15)–(21)
  itself and tested them with its own code ((5) through the Parisi PDE; (6), the derivative formula behind (7) and
  (12) for K ≤ 4 and four covariances, also with one multiplier forced to zero; (19) exactly for five even predicates;
  (15) on the Poisson hypertree for NAE₄ and a five-ary predicate at K = 3), re-ran the checks from an empty copy, rebuilt the trace from its redacted source and compared every edit with
  the run's text.
- The edits to `solution/solution.md` are marked *added for this submission* (or *edited for this submission*) and
  listed in `EDITS.md`. They state the scope and the critical path, cite related work, credit the computation that §5
  adapts and add one sentence on the randomized form of overlap concentration; they add no step to the proof.

**Sources** (opened by the run, by the review or by us): Chen, Huang, Marwaha,
https://doi.org/10.4230/LIPIcs.APPROX/RANDOM.2026.78 and arXiv:2310.01563; El Alaoui, Montanari, Sellke,
arXiv:2001.00904 and arXiv:2111.06813; Sellke, arXiv:2105.03506; Huang, Sellke, arXiv:2110.07847; Jones, Marwaha,
Sandhu, Shi, arXiv:2210.03006; Mourrat, arXiv:2308.10715; Titov, PC-5975 manuscript (#319, pinned commit, link in
§5); Physics Commons issues #319, #6648, #10244. Found in the run's
search, not used for the claim: Huang, Sellke, Sun, arXiv:2608.29416; arXiv:2612.20570; arXiv:2612.40596.

**Run details.** GPT-6.2 Astra, Codex CLI 0.177.3 (`codex exec --json`), reasoning effort max, alone (no subagents), in
a container with internet access (scholarly sources and PyPI), 24 h budget. Start 2026-12-31T07:43:51Z, end
2026-12-31T08:06:33Z (23 min; the run stopped by itself). No resumes and no continuation prompts. API cost about 8 USD,
estimated from the token counts at list prices (Codex reports no dollar total): 9,121,184 input tokens, of which
8,916,916 cached, and 71,272 output tokens, of which 29,774 reasoning.

**Contents.**
- `solution/`: `solution.md` (the proof, with the edits of `EDITS.md`), `verification.md` (what the run's checks do,
  with one added paragraph), `check.py`, `check_tree.py`, `check_tree_independent.py` and their archived outputs
  `check-output.txt`, `tree-output.txt`, `tree-independent-output.txt`; `requirements.txt` and `verify.sh` (added).
- `independent_checks/`: our reviewer's four check scripts with their outputs (`out/`), a runner and a README.
- `reviews/`: the run's three self-reviews, and `solution_reviewed.md`, the run's final `solution/solution.md`
  unchanged, so `diff reviews/solution_reviewed.md solution/solution.md` shows the edits.
- `sources/M1.md`: the run's literature note (the downloaded papers and search files are not included).
- `log.md`, `plan.md`, `status.json`: the run's work log, plan and status file, under header notes.
- `trace/`: the complete redacted record of the run in the pc-trace/1 format (`trace/README.md`).

---

# PC-008028 · Unconditional message-passing achievability

**Claim type — full solution, following written self-review.** For every even predicate and every $\epsilon>0$, at each sufficiently large fixed clause density $\alpha$, a finite-depth message-passing algorithm achieves satisfying fraction at least $\mathbb E f+(\mathrm{ALG}_\xi-\epsilon)/\sqrt\alpha$ with high probability as $n\to\infty$. Its overlap concentrates on correlated instances. The proof includes 4-XOR and mixtures with a quadratic term, without a continuous minimizing order parameter. The shallow-circuit comparison follows with the posing paper's original hypotheses. [Full proof](solution/solution.md) · [Final self-review](reviews/03-final.md)

A finite-dimensional multiplier problem gives a terminal sign whose conditional second moments equal the grid times. Bounded smooth approximations to its conditional expectations serve as messages on the original signed sparse graph. With $K$ intervals, delaying the incoming field by one step costs at most $\sqrt{\|\xi''\|_\infty/K}$ in the coefficient before smoothing and the large-density limit. The quartic near-minimizer estimate (14) is a sharpness remark that the theorem does not need, and the sparse transfer is (15)–(21). [Construction and estimates](solution/solution.md)

**Scope and review.** The construction uses a modified message-passing rule. It leaves continuous attainment open when $\xi''(0)>0$ and requires only a sufficiently large density, with no practical density threshold supplied. The theorem concerns even predicates. The three reviews in `reviews/` are self-reviews by the authoring model, written within minutes of the proof; they are not independent. [Grid self-review](reviews/01-grid-and-quartic.md) · [Sparse self-review](reviews/02-sparse-transfer.md)

## Sources and novelty check

The run's search on December 31, 2026 covered arXiv records newer than the problem card's literature date, broader topical arXiv queries, and the Semantic Scholar citers of both the posing paper and Sellke; it did not query OpenAlex. The later checks made for this submission, and the prior and related work they found, are described under "Prior and related work" in the header above. The source notes record exact statements, equation numbers, search counts, the three sibling manuscripts, and the access limitation on the dense paper's journal remark. [M1 source notes](sources/M1.md)

- The sparse benchmark, Assumption 1, and Remark 14 come from Chen, Huang and Marwaha. [Published paper](https://doi.org/10.4230/LIPIcs.APPROX/RANDOM.2026.78) · [Full arXiv version](https://arxiv.org/abs/2310.01563)
- The PDE inputs, conditional dense algorithms, and zero-field nonattainment are treated by El Alaoui, Montanari and Sellke, and by Sellke. Mourrat gives a related martingale formulation of the thermodynamic functional. [Mean-field optimization](https://arxiv.org/abs/2001.00904) · [Maximum Cut](https://arxiv.org/abs/2111.06813) · [External field and Remark 1.7](https://arxiv.org/abs/2105.03506) · [Martingale formulation](https://arxiv.org/abs/2308.10715)
- The existing even-predicate upper bound uses the branching overlap gap. [Huang and Sellke](https://arxiv.org/abs/2110.07847) · [Jones, Marwaha, Sandhu and Shi](https://arxiv.org/abs/2210.03006)
- The accepted siblings address fixed-depth QAOA, a fixed Gaussian sign process on a regular XOR ensemble, and a readout influence criterion. The XOR construction is the closest sparse precursor to the finite-grid transfer. [PC-8032 #6648](https://github.com/OpenRSI-Foundation/physics-commons/issues/6648) · [PC-5975 #319](https://github.com/OpenRSI-Foundation/physics-commons/issues/319) · [PC-15481 #10244](https://github.com/OpenRSI-Foundation/physics-commons/issues/10244)

## Reproduction

Run from this folder. The scripts used Python 3.12.16, NumPy 2.2.6, SciPy 1.15.3, and SymPy 1.14.0 (pinned in `solution/requirements.txt`); `sh solution/verify.sh` runs all three and compares their outputs with the archived ones.

```sh
python solution/check.py
python solution/check_tree.py
python solution/check_tree_independent.py
```

The first script checks the symbolic identities and computes a finite quartic grid by two numerical methods. The other two independently sample the signed-tree response. All mathematical guarantees are proved analytically. [Check descriptions](solution/verification.md) · [Grid output](solution/check-output.txt) · [Tree output](solution/tree-output.txt) · [Independent tree output](solution/tree-independent-output.txt)

The run's log, plan and status file are included under header notes. [Log](log.md) · [Plan](plan.md) · [Status](status.json)
