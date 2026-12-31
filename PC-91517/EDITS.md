# Edits made for this submission

The files of this folder are the run's files (GPT-6.2 Astra in the Codex CLI 0.177.3, 2026-12-31) with the edits below
and nothing else. They were made by the packaging agent (Claude Opus 5.5) following a deep review of the run ("review
fix" numbers refer to it). `reviews/solution_reviewed.md` is the run's final `solution/solution.md`, unchanged, so
`diff reviews/solution_reviewed.md solution/solution.md` shows the edits of the proof.

The additions to `solution/solution.md` are marked *Added for this submission* (or "added for this submission") in the
text. They write out what the run's text already states: the scope of the result and the condition that the end of §6
uses (edit 1), the block computation behind the (Z,T) form of a pure seed and its source (edit 3), the hybrid bound for
homodyne limits (edit 4), the terms decision, centre list and hit (edit 5), and the factor b(D) of the path density
(edit 6). They add no step to the proof.

New files: the header of `README.md` (above its line), `EDITS.md`, `solution/requirements.txt`, `reviews/solution_reviewed.md`
(a copy of the run's final proof), `trace/`, and the header notes of `log.md`, `plan.md`, `reviews/01-key-inequality.md`,
`reviews/02-full-proof.md` and `sources/milestone1.md`. Not included from the run: `task.md` (the problem statement on the
Physics Commons site), and in `sources/` the downloaded papers, their extracted texts, two saved abstract pages, the saved
arXiv search responses and the script `check_search.py` that re-screens them.

One edit outside the text: in `solution/check_numeric.py`, spaces were added around one `@` (numpy matrix product), so
that a privacy scanner does not read the expression as an e-mail address; the Python expression and the output are
unchanged.

Each `old` text below occurred exactly once in its file. Line breaks inside `old` and `new` are shown as spaces.

## `solution/solution.md`
1. (review fixes 1, 2, 3; decisions 2 and 4) Scope sentence (mixed hard inputs, pure inputs not addressed), regime remark and attribution sentence, placed right after the theorem. The regime remark restates the closing argument of section 6 and (17) as a condition; it is not a new claim.
   - old: «eventually. The input family used below consists of centered, generally mixed Gaussian states.»
   - new: «eventually. The input family used below consists of centered, generally mixed Gaussian states.  **Scope (added for this submission).** The hard inputs are mixed (centred Gaussian states with a single squeezed quadrature); whether the factor $n$ is needed for pure inputs is not addressed. The proof uses only $n\ge6$, $0<\epsilon\le1/12$ and the inequality $2^{-j}\log\lambda\ge28\log K+\log20$ at $j=\lfloor nB/(12m)\rfloor$, with $\lambda$, $m$ and $K$ as in §§1 and 4 for the budget $S=\lfloor nB/12\rfloor$ (a smaller budget only makes $K$ and $j$ smaller); see (17) and the end of §6. The sequence conditions $B/n^2\to\infty$ and $\log B=o(n)$ serve only to make this inequality hold eventually and to compare with the upper bound. The proof does not use the single-mode theorem of Chen, Gong, Ye and Zhang; it is self-contained.»
2. (review fix 6 (BMEM v2)) Pin the upper-bound reference to the version read by the run and by the deep review.
   - old: «[Upper bound, Theorem 3](https://arxiv.org/abs/2508.14979)»
   - new: «[Upper bound, Theorem 3](https://arxiv.org/abs/2508.14979v2)»
3. (review fix 4 (source of the (Z,T) form); decision 4) Writes out the block multiplication that the run names, and gives the source of the parametrisation (CGYZ section 4.4, opened in the run's copy). Checked numerically in the drafter's scratch (tools/check_zt.py).
   - old: «This follows by block multiplication in $W\Omega W=\Omega/4$.»
   - new: «This follows by block multiplication in $W\Omega W=\Omega/4$. *Added for this submission:* with $Z=W_{qq}$, which is positive definite, and $T=Z^{-1}W_{qp}$, the position–position block of $W\Omega W=\Omega/4$ reads $ZW_{pq}=W_{qp}Z$, so $T=T^T$, and the position–momentum block reads $ZW_{pp}-W_{qp}W_{qp}=I/4$, so $W_{pp}=TZT+Z^{-1}/4$. This is the covariance form of the Siegel upper half-plane parametrisation of pure centred Gaussian states; §4.4 of [Chen, Gong, Ye and Zhang](https://arxiv.org/abs/2607.12983v1) recalls this parametrisation in its equivalent Siegel disk form.»
4. (review fix 4 (homodyne hybrid in three lines); decision 4) Displays the hybrid bound that the two preceding sentences of the run state in words.
   - old: «Dominated convergence, also averaged over the prior, gives vanishing error regardless of discontinuous choices at later stages.»
   - new: «Dominated convergence, also averaged over the prior, gives vanishing error regardless of discontinuous choices at later stages. *Added for this submission, the same in formulas:* let $K_i$ and $K_i^\tau$ be the exact and the approximating kernels of stage $i$ given the history $h_{<i}$ before it, and let $H_i$ be the law of the transcript when stages $1,\ldots,i$ use the exact kernels and stages $i+1,\ldots,S$ the approximating ones, so that $H_S$ is the exact law and $H_0$ the approximating one. Consecutive hybrids have the same exact law of the first $i-1$ stages and the same kernels after stage $i$, so $$ \|H_S-H_0\|_{\rm TV}\le\sum_{i=1}^{S}\|H_i-H_{i-1}\|_{\rm TV} \le\sum_{i=1}^{S}\mathbb E_{h\sim H_S}\big\|K_i(\cdot\mid h_{<i})-K_i^\tau(\cdot\mid h_{<i})\big\|_{\rm TV} \ \longrightarrow\ 0\qquad(\tau\downarrow0), $$ because each expectand is at most one and tends to zero at every fixed history. This is for fixed parameters; the same holds after averaging over the prior.»
5. (review fix 4 (formal definitions of decision and centre list); decision 4) Collects in one place the meaning of "decision", "count", "centre list" and "hit/miss its width" that the run uses in sections 4-5 (from its sentences on epochs, on the list of centres in (6), on the terminal singleton list and on "missed its width").
   - old: «starting above its positive fixed point $K^{-28}$.»
   - new: «starting above its positive fixed point $K^{-28}$.  *Added for this submission (the terms used in §§4–5).* A *decision* is a point of a run at which the protocol, having consumed $s$ copies in total (the *count* of the decision), either chooses the next batch, that is its size $k\ge1$ and its seed $W$ in (4), or stops and outputs $\widehat\theta$ (the terminal decision). After null stages are removed a run has at most one decision at each count. The *centre list* $L$ of a decision is the list $c_1,\ldots,c_k$ of (6) for the chosen seed at a nonterminal decision and the singleton $\{\widehat\theta\}$ at the terminal decision; it is a function of the data seen before the decision and of the private randomness. A decision of epoch $j$ *hits its width* if $\operatorname{dist}(\theta,L)\le h_j$ and *misses* it otherwise.»
6. (review fix 4 (component density with its indicators); decision 4) Writes out the factor b(D) that the run describes in words ("the design densities, the recent position and seed-noise densities, and the indicators of the decisions on this path").
   - old: «The factor $b(D)$ contains the design densities, the recent position and seed-noise densities, and the indicators of the decisions on this path. It is parameter independent.»
   - new: «The factor $b(D)$ contains the design densities, the recent position and seed-noise densities, and the indicators of the decisions on this path. It is parameter independent. *Added for this submission, written out:* on the component with batch sizes $k_1,\ldots,k_N$, $k_1+\cdots+k_N=s$, and fixed coins, $$ b(D)=\prod_{i=1}^{N}\mathbf 1\{\kappa_i(D_{<i})=k_i\}\ \prod_{i=1}^{N}\phi_{\lambda I_{k_id}}(X_i)\prod_{i\ {\rm recent}}\phi_{\lambda I_{k_i}}(Q_i)\,\phi_{I_{2k_i}}(\zeta_i), $$ where $D_{<i}$ is the part of $D$ before batch $i$, $\kappa_i(D_{<i})$ is the size of batch $i$ chosen at the decision at count $k_1+\cdots+k_{i-1}$ (a function of the outcomes seen there, which are functions of $D_{<i}$), $X_i$ is read as the vector of its $k_id$ entries, and $\zeta_i$ is the standard seed noise of (4) of a recent batch. The seeds, chosen as functions of $D_{<i}$, enter $g_D$ only through $D_{\theta,i}$ for old batches and through the outcomes $Y_i$ that (4) computes from $Q_i,P_i,\zeta_i$ for recent ones.»

## `solution/check_numeric.py`
7. (privacy scan) Spaces around the numpy matrix-product operator, so that the expression is not read as an e-mail address by the redaction scanner. Same Python expression; the output is unchanged.
   - old: «the same line with the operator written without the two spaces around it»
   - new: «from_marginal = 1/(1 + q @ la.solve(marginal_cov, q, assume_a="pos"))»

## `README.md`
8. (review fixes 3 and 6) Attribution wording of the link text (the proof does not use the single-mode proof), BMEM pinned to v2.
   - old: «[Single-mode proof and open question](https://arxiv.org/abs/2607.12983v1) · [Adaptive upper bound](https://arxiv.org/abs/2508.14979)»
   - new: «[Single-mode lower bound and open question](https://arxiv.org/abs/2607.12983v1) · [Adaptive upper bound](https://arxiv.org/abs/2508.14979v2)»
9. (review fix 6; decision 8) Relative paths and pinned versions; the search re-screen needs the Atom files, which are not shipped, so its command is dropped.
   - old: «Run the following from /workspace with Python, NumPy, SciPy, SymPy and mpmath available. The scripts operate offline.  ```sh ./solution/verify.sh python sources/check_search.py ```»
   - new: «Run the following from this folder with Python 3.12 and the pinned versions of NumPy, SciPy, SymPy and mpmath in `solution/requirements.txt`. The scripts operate offline.  ```sh ./solution/verify.sh ```»
10. (review fix 6; decision 8) Remove the internal milestone sentence.
   - old: « Both milestones were completed before their deadlines.»
   - new: «(deleted)»
11. (review fix 1; decision 2) Scope sentence also in the run's own Scope section.
   - old: «The proof uses mixed inputs and the general-dyne measurement model of the problem, including homodyne limits.»
   - new: «The proof uses mixed inputs and the general-dyne measurement model of the problem, including homodyne limits. The hard inputs are mixed (centred Gaussian states with a single squeezed quadrature); whether the factor $n$ is needed for pure inputs is not addressed.»

## `status.json`
12. (decision 8) Header note for the status file.
   - old: «{   "updated"»
   - new: «{   "note": "Added for this submission: the run's status file, with the edits listed in EDITS.md (scope sentence in the headline; reviews 01-02 labelled as self-reviews by the authoring model; novelty wording). Otherwise it records the state of the run at the time of updated. After the run the checks were reproduced and the package audited; see README.md.",   "updated"»
13. (review fix 1) Scope sentence in the headline.
   - old: «is eventually at least n log(log E)/12 in the requested regime."»
   - new: «is eventually at least n log(log E)/12 in the requested regime. The hard inputs are mixed (centred Gaussian states with a single squeezed quadrature); whether the factor n is needed for pure inputs is not addressed."»
14. (review fix 5; decision 8) Label the two reviews as self-reviews by the authoring model.
   - old: «"Written referee passes in reviews/01-key-inequality.md and reviews/02-full-proof.md checked»
   - new: «"Written referee passes in reviews/01-key-inequality.md and reviews/02-full-proof.md, both self-reviews by the authoring model (not independent), checked»
15. (review fix 3) Attribution wording: the proof does not use the single-mode theorem.
   - old: «The result multiplies the single-mode energy lower bound by n.»
   - new: «The result is a self-contained proof, by a pointwise resolvent bound and a translation argument, of an n-fold analogue of the single-mode Omega(log log E) bound of Chen, Gong, Ye and Zhang; it does not use their theorem.»

## `log.md`
16. (decision 8 (no /workspace paths)) Container path prefix removed.
   - old: «Read `cat /workspace/task.md` before opening sources.»
   - new: «Read `cat task.md` before opening sources.»

## `sources/milestone1.md`
17. (review fix 6 (BMEM v2)) Pin the upper-bound reference to v2.
   - old: «Lemmas 12–13 and Theorem 14](https://arxiv.org/abs/2508.14979)»
   - new: «Lemmas 12–13 and Theorem 14](https://arxiv.org/abs/2508.14979v2)»
