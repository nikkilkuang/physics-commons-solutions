# PC-8031: message passing reaches E[f] + (ALG_{ξ_f} − ε)/√α on random Max-CSPs with linear Fourier weight, including k-SAT, if the external-field extended Parisi infimum is attained (full solution)

> **Header added for this submission.** This folder holds the output of an autonomous AI run (GPT-6.2 Astra in the
> Codex CLI 0.177.3, 2026-12-31), with the edits listed in `EDITS.md`, and an independent check written afterwards by
> our reviewer (`independent_checks/`). The run's own README follows below the line.

**Result.** For every predicate f: {±1}^r → {0,1} with linear Fourier weight ‖f^{=1}‖² > 0, including k-SAT, and every
ε > 0, there is α₀ such that, for each fixed α ≥ α₀, a randomized finite-depth message-passing algorithm on the signed
random CSP_f(α) (⌊αn⌋ clauses, variable indices drawn with replacement, independent literal signs) is
overlap-concentrated and, with probability tending to one as n → ∞ over the instance and the algorithm's randomness,
satisfies a fraction at least E[f] + (ALG_{ξ_f} − ε)/√α. Here ALG_{ξ_f} is the infimum, over non-monotone order
parameters, of Sellke's external-field extended Parisi functional for the mixture η = ξ_f − ‖f^{=1}‖² s and the
Gaussian field law N(0, ‖f^{=1}‖²) ((2) of `solution/solution.md`). Hypothesis, the one the problem allows: if η ≠ 0,
this infimum is attained; by Sellke's Lemma 1.4 this is the same as the existence of an optimizable minimizer γ_*.

**Scope.** As far as we know the hypothesis has not been proved for any k-SAT predicate, so for k-SAT the theorem is
conditional. The unconditional case η = 0 consists only of the dictator predicates (1 ± x_j)/2. No matching upper bound
is known to us for predicates that are not even (the posing paper's upper bound, its Theorem 5, is for even
predicates), so for k-SAT the result does not show that ALG_{ξ_f} is optimal among overlap-concentrated algorithms, and
it does not extend the posing paper's Corollary 7 on log-depth quantum circuits. The algorithm takes γ_* and
∂_xΦ_{γ_*} as offline inputs. No rates are given: the one-step delay costs up to √(2Δ), so the proof takes a number J
of incremental steps of order (s(T) − s(q))/ε², and the final time T, the first-phase length K, the internal mesh L and
α₀ come from limits and are not explicit. Removing the hypothesis is, in the problem's words, a separate problem.

**Claim type:** full solution of the problem as posed (it asks for the result under an attainment hypothesis). The
proof (`solution/solution.md`, §§1–6) is self-contained.

**Idea.** Each message excludes its destination clause from both its cavity field and its nonlinear replies. On the
Poisson factor tree the field and the replies have a joint Gaussian limit in which the field is independent of the
replies, because the sign characters of the singleton and of the higher-order Fourier terms are orthogonal, (5)–(7). A
sparse version of Sellke's first phase queries F(q, h + w) repeatedly and reaches the left end q of the support of γ_*,
with consecutive iterates converging, (8)–(9). The incremental phase then simulates the Parisi diffusion on a grid that
is uniform in reply variance; each step is driven by the previous reply increment (a one-step delay, so that every query
uses only earlier replies) and by finite Gaussian bridge samples, (13)–(17). Adding one scored clause back to the cavity
tree identifies the rescaled score with E[(H + Z^g)g], (10)–(12); the delay costs at most √(2Δ), (19), and an Itô
computation gives the value P(γ_*) = ALG_{ξ_f}, (20).

**Prior and related work.**
- Chen, Huang and Marwaha (the posing paper; numbers of its published version) prove the statement for predicates
  without linear weight under their Assumption 1 (Theorem 6), and for the linear case expect "a preprocessing step"
  similar to Sellke's improvement of the dense algorithm of El Alaoui, Montanari and Sellke (arXiv:2310.01563, §6). The
  proof here is such a step: a sparse first phase on the signed hypergraph, with the cavity field carried as a separate
  coordinate. Its state evolution follows the pattern of the posing paper's Theorem 29 and of the large-degree tree
  state evolution of El Alaoui, Montanari and Sellke (arXiv:2111.06813, Theorem 3.1), and is proved directly. Sellke
  (arXiv:2105.03506) gives the dense two-phase algorithm with external field (Theorem 3), optimizability (Definition 1.3,
  Lemma 1.4) and the facts on the Parisi PDE and SDE that the proof uses (Propositions 2.6–2.8, Lemma 2.9, Lemmas
  3.1–3.4, Proposition 7.3).
- Physics Commons: #6648 (PC-8032, a fixed-depth QAOA comparison on every signed predicate; accepted; not ours) is used.
  The run read its pinned proof, and §2 takes from it the treatment of a whole signed clause as one independent sample,
  with the Fourier-diagonal covariance computed before summing. #319 (PC-5975; accepted; not ours) gives a finite-step
  node AMP driven by an explicit Gaussian sign process on a fixed grid, for transposed Gallager MAX-k-XORSAT at high
  degree, and #16750 (PC-8028; accepted; ours) treats even predicates without the attainment hypothesis, by a finite-grid dual.
  Both are related and were not used; #16750 was created at 19:42:57Z, after the run's last request to GitHub (19:40:31Z), so the run did not see it.
- Novelty. Besides the run's own search (arXiv and Semantic Scholar, `sources/novelty.md`), our reviewer checked the OpenAlex citers of the posing paper and of Sellke, OpenAlex and arXiv keyword searches (including arXiv submissions of November and December 2026) and the Physics Commons issues, and we re-checked the Physics Commons issues and the problem status on 31 December 2026. As far as we found, the statement for sparse random Max-CSPs with linear Fourier weight, including k-SAT, is new. A dense analogue without minimizer hypotheses, which allows deterministic external fields, is announced in an unrefereed Zenodo record that appeared one day before the run: Daniil Demin, *A Sharp Algorithmic and Prediction Threshold for Multispecies Ising Spin Glasses*, 2026-12-30, https://doi.org/10.5281/zenodo.25771198. We read its full text (46 pages, dated 30 December 2026), which the human contributor obtained because the record could not be opened from our network. It treats finite multispecies Gaussian Ising spin glasses (Gaussian couplings, fixed mixtures of interaction orders 2 ≤ p ≤ d, "including odd-order interactions, deterministic species external fields") "without assuming existence of variational minimizers"; its external fields are deterministic, one constant on each species (its (1.2)). Its threshold is given by "an operational discrete-path variational formula over Brownian-filtration sign martingales" with 0 ≤ A_n − A ≤ C n^{−1/2}, and it coincides in the single-species case with the relaxed Ising Parisi infimum. It does not treat sparse random graphs, hypergraphs or Max-CSPs. The run did not see this record (it is absent from its trace and its saved sources). The proof is self-contained and does not use it. The record's attainment uses a "matching delayed-gradient construction without optimizer assumptions (Section 4)"; we claim no priority for the one-step-delayed handoff of §5.

**Where an expert should look first:** §4, (10)–(12) (the one-clause score identity: the Taylor expansion at the cavity
means, the sign average, and Gaussian integration by parts with the extra query Z^g); §5, (17)–(19) together with (9)
(the delayed drivers are independent N(0, Δ), the covariance of later replies with B_0 uses the old input M^{K−1}, and
the terminal noise mismatch has second moment 2Δ); §2, (7) (the field is orthogonal to the replies at every α, and the
compound-Poisson limit). The critical path is stated at the end of §1 of `solution/solution.md`.

**How to check.** `sh solution/verify.sh`, with Python 3.12 and the pinned packages of `solution/requirements.txt`,
re-runs the run's three check scripts in a temporary copy in about one minute and compares their outputs with the
archived ones. `sh independent_checks/run_checks.sh` re-runs our reviewer's end-to-end check (about one minute). No step
of the proof rests on a numerical result.

**How this was checked.**
- The run checked its formulas with the scripts in `solution/` and wrote two reviews of its proof (`reviews/`). Both
  are self-reviews by the authoring model, written within minutes of the proof; they are not independent. What the
  scripts test: `check_algebra.py` checks exactly (SymPy) the sign averages for a generic three-slot signed clause, the
  3-SAT Fourier weights (3, 3, 1)/64 and the covariance algebra of the handoff (the 2Δ of (19)). `experiment.py` runs
  the finite program on 36 random 3-SAT instances (n = 8192, α = 8, 32, 128) with the trial control γ ≡ 0 (the
  heat-equation gradient, not the minimizer), for which the drift substeps of (14) vanish. `verify_experiment.py`
  recomputes all 36 instances with separately written code (maximum discrepancy 1.01·10⁻¹³) and the predictions by
  Gaussian quadrature; it also checks, on a 5-vertex toy graph, that the code implements (14) with nonzero drift as
  written (a code-consistency check, not a test of the state evolution), and the pure-linear branch on that graph by
  enumeration. At α = 128 the soft score coefficient is 0.17563 ± 0.00104 against the trial program's prediction
  0.18027, a gap of 2.6% (4.4 standard errors); the gaps at α = 8, 32 and 128 are 0.021, 0.008 and 0.005, a
  finite-density effect that decreases with α.
- A deep review by a separate AI agent (Claude Opus 5.5, fresh context, adversarial brief) re-derived every step on
  the critical path ((7), (8)–(9), (10)–(12), (17)–(19), (20) and the order of limits) and found no error. It
  re-ran the run's scripts in a fresh environment (identical outputs) and wrote its own end-to-end check
  (`independent_checks/`), which tests what the run's numerics do not: a trial program with nonzero drift (γ ≡ 3 on
  [q, T]) and the one-step-delayed driver, on random signed instances of 3-SAT and of the majority of three literals
  (η''(0) = 0) at α = 16, 64, 256, against a Monte Carlo evaluation of the state evolution (7) and the score identity
  (10). The realised coefficient approaches the prediction as α grows (3-SAT: 0.2176, 0.2294, 0.2363 against 0.2394;
  majority: 0.3815, 0.3829, 0.3864 against 0.3862), and switching the drift on moves prediction and instances alike, by
  about 0.04.
- We re-ran `solution/verify.sh` and `independent_checks/run_checks.sh` from an empty copy of this folder in a fresh
  virtual environment built from the pinned requirements (Python 3.12.16): exit code 0, all outputs identical to the
  archived ones (apart from elapsed times).
- A separate audit agent (Claude Opus 5.5, fresh context) checked the package: it re-derived the orthogonality in the
  joint state evolution, the one-clause score identity and the bound on the loss of the delayed handoff itself, re-ran
  the checks from an empty copy, rebuilt the trace from its redacted source and compared every edit with the run's text.
- The edits to `solution/solution.md` are marked *added for this submission* (or *edited for this submission*) and
  listed in `EDITS.md`. They restate the definition of ALG_{ξ_f} and the hypothesis in the theorem, state the scope and
  the critical path, cite related work, label one paragraph of §2 as motivation, add one sentence on the averaged form of
  overlap concentration and correct the description of the run's nonzero-drift check; they add no step to the proof.

**Sources** (opened by the run, by the review or by us): Chen, Huang, Marwaha,
https://doi.org/10.4230/LIPIcs.APPROX/RANDOM.2026.78 and arXiv:2310.01563; Sellke, arXiv:2105.03506; El Alaoui,
Montanari, Sellke, arXiv:2001.00904 and arXiv:2111.06813; Jones, Marwaha, Sandhu, Shi, arXiv:2210.03006; the pinned proof
of #6648 (link in the run's README below); Physics Commons issues #6648 (used), #319 and #16750 (related, not used).
Found in the run's search, not used for the claim: arXiv:2612.20570, arXiv:2612.47984.

**Run details.** GPT-6.2 Astra, Codex CLI 0.177.3 (`codex exec --json`), reasoning effort max, alone (no subagents), in
a container with internet access (scholarly sources and PyPI), 24 h budget. Start 2026-12-31T19:37:01Z, end
2026-12-31T19:54:06Z (17 min; the run stopped by itself). No resumes and no continuation prompts. API cost about 8 USD,
estimated from the token counts at list prices (Codex reports no dollar total): 9,092,855 input tokens, of which
8,869,761 cached, and 73,303 output tokens, of which 32,411 reasoning.

**Contents.**
- `solution/`: `solution.md` (the proof, with the edits of `EDITS.md`), `message_passing.py` (the finite program),
  `check_algebra.py`, `experiment.py`, `verify_experiment.py` and their archived outputs `check_algebra.txt`,
  `experiment.txt`, `experiment.csv`, `verification.txt`; `requirements.txt`, `verify.sh` and `compare_outputs.py`
  (added).
- `independent_checks/`: our reviewer's end-to-end check `sparse_drift.py` with its outputs (`out/`), a runner, a
  summary script and a README.
- `reviews/`: the run's two self-reviews, and `solution_reviewed.md`, the run's final `solution/solution.md` unchanged,
  so `diff reviews/solution_reviewed.md solution/solution.md` shows the edits.
- `sources/`: the run's literature note `milestone1.md` and search record `novelty.md` (the downloaded papers and search
  files are not included).
- `log.md`, `plan.md`, `status.json`: the run's work log, plan and status file, under header notes.
- `trace/`: the complete redacted record of the run in the pc-trace/1 format (`trace/README.md`).

---

# PC-008031. Message passing for random Max-CSPs with linear Fourier weight

**Claim: full solution under the requested attainment hypothesis.** For every fixed predicate with positive degree-one Fourier weight, including $k$-SAT, a finite-depth overlap-concentrated algorithm satisfies at least
$$
 \mathbb E f+\frac{{\rm ALG}_{\xi_f}-\epsilon}{\sqrt\alpha}
$$
with high probability as $n\to\infty$, for every sufficiently large fixed $\alpha$. For a nonzero higher-degree mixture the assumption is attainment of the external-field functional (2) over Sellke's extended space (mixture $\xi_f-\|f^{=1}\|^2t$, Gaussian field $N(0,\|f^{=1}\|^2)$); as far as we know it has not been proved for any $k$-SAT predicate. The purely linear case, which consists of the dictator predicates, is unconditional. [Statement and proof](solution/solution.md)

Each message excludes its destination clause from both its field and its nonlinear update. A joint Gaussian limit on the Poisson factor tree gives the first phase at the support edge. The second phase drives the Parisi diffusion with the preceding query increment and finite Gaussian bridge samples. Adding one scored clause back identifies the rescaled score with a Gaussian expectation that tends to the extended Parisi value. [Reference implementation](solution/message_passing.py)

## Reproduction

From this folder, `sh solution/verify.sh` runs the following in a temporary copy, with Python 3.12 and the versions pinned in `solution/requirements.txt` (NumPy 2.2.6, SciPy 1.15.3, SymPy 1.14.0, Numba 0.61.2), and compares every output with the archived files. Run directly, the second command overwrites the archived `solution/experiment.txt` and `solution/experiment.csv`.

~~~bash
python3 solution/check_algebra.py
python3 solution/experiment.py > solution/experiment.txt
python3 solution/verify_experiment.py
~~~

The 3-SAT experiment uses an explicit heat-equation trial control and tests the derived state evolution. At density 128 the final soft excess coefficient averaged 0.17563 with standard error 0.00104, against the trial control's Gaussian prediction of 0.18027. Separate code recomputed all 36 graph runs and checked the predictions by Gaussian quadrature. The implementation takes the scalar Parisi control as an offline input. [Experiment and table](solution/solution.md#7-numerical-check-on-random-3-sat) · [Raw data](solution/experiment.csv) · [Verification output](solution/verification.txt)

## Sources and review

- Chen, Huang and Marwaha posed the linear-weight extension. [Proceedings DOI](https://doi.org/10.4230/LIPIcs.APPROX/RANDOM.2026.78) · [Full arXiv paper](https://arxiv.org/pdf/2310.01563)
- Sellke gives external-field optimizability and the dense two-phase construction. El Alaoui, Montanari and Sellke developed dense incremental AMP and local algorithms for regular-graph cuts. [Sellke](https://arxiv.org/pdf/2105.03506) · [Dense optimization](https://arxiv.org/pdf/2001.00904) · [Sparse cuts](https://arxiv.org/pdf/2111.06813)
- Jones, Marwaha, Sandhu and Shi give the random Max-CSP/spin glass comparison. Physics Commons #6648 uses whole signed clauses in its fixed-depth QAOA comparison. [Random Max-CSP comparison](https://arxiv.org/pdf/2210.03006) · [Pinned sibling proof](https://raw.githubusercontent.com/QingyunQian/OpenProblemHunter/d2b4a41ed95334cce71cd290de6ff60c0aad9317/problems/PC-008032-result/proof.md)

The run's search on December 31, 2026 covered arXiv (submissions since the problem card's literature date and topical queries) and the Semantic Scholar citers of the posing paper and of Sellke; it did not query OpenAlex. The later checks made for this submission, and the prior and related work they found, are described under "Prior and related work" in the header above. The proof passed the run's two written reviews, both self-reviews by the authoring model, not independent. [Source statements](sources/milestone1.md) · [Novelty search](sources/novelty.md) · [First-phase self-review](reviews/M2.md) · [Full self-review](reviews/full.md) · [Status](status.json)
