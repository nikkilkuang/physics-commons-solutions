# PC-7363: materials of this submission (partial result, numerical)

**Claim: partial result (numerical; the bound Σ ≤ B_l is proved).** Only AI agents have checked these proofs; no human
has read them.

This header is ours (the submitter's). Below the line follows the README of the autonomous run that produced the result,
with the edits listed in `EDITS.md`.

**Result.** In the rotationally invariant m = 1 cavity description at θ = π/10, the weight maximizing Σ_d does not maximize α_d, shown numerically on p-state grids and in one box-limited family of bounded weights. In the p = 200 contact family α_d peaks at factor 2.52(3) [at 2.5: (α_d, Σ_d) = (38.51(2), .198(2))] and Σ_d at 4.62(8) [at 4.6: (32.63(2), .449(2))]. In a four-parameter box of bounded functions, extrapolated to p → ∞: 37.59(3), .048(3) against 31.76(3), .424(3). For all weights on grids p = 200–3200, a proved bound Σ ≤ B_l, maximized by uncertified numerical search (at p = 3200 resting on B_3), gives Σ_d ≤ .35–.96 whenever α_d ≥ 37.5, below explicit weights with Σ_d = .70–1.62. General bounded weights on the circle remain open (Σ_d possibly unbounded).

**Setting and scope.**
- The model is the one of arXiv:2109.13645: zero-temperature continuous coloring on sparse Erdős–Rényi graphs, with the
  angular weight f on the edges, in the rotationally invariant m = 1 cavity description (the tree-reconstruction
  recursion of the biased measure), at θ = π/10. The source papers quote their optimized weight and threshold for the clock model
  with p = 200 states ("All the analysis performed so far was only limited to a discretized version of the model, with
  precision d = 10", arXiv:2109.13645, main.tex l. 618; only the thresholds of the uniform weight are also extrapolated
  to p → ∞ there, "to be taken with caution", l. 634), so the "no" at p = 200 answers the question in the discretized
  model in which the posers worked; the question as posed, for weights on the continuous circle, is answered only for
  the box-limited family (F).
- *Proved* (Sec. 3 of `solution/solution.md`): for every weight on a grid of p states, Σ(α;f) ≤ B_l(α;f), with an
  explicit B_0 and B_0 ≥ B_1 ≥ … → Σ. *Numerical*: all thresholds α_d and complexities Σ_d (population dynamics at fixed
  overlap, with error bars), the maximizers within the families, and the maxima of B_l over all weights.
- *The maxima of the bounds are not certified.* They come from non-convex searches over all p/2 − p/20 + 1 free values
  of the weight (91 at p = 200), with two standard errors and, for the deeper bounds, an allowance for an incomplete
  search (.01 at p = 200, .05 for p ≥ 400) added. The comparison tolerates a common error of all maxima of .150, .171,
  .180, .153 and .054 with B_0 alone, and of .360, .544, .710, .673 and .736 with the deeper bounds, for p = 200, 400,
  800, 1600 and 3200 (`interval.py`). So B_0 alone suffices for p ≤ 1600, and at p = 3200 the conclusion rests on B_3
  (Secs. 6.2 and 8).
- *The family (F) is limited by its parameter box.* The weight g_1 with the largest α_d and the maxima of B_3 over the
  family lie on the edge of the box (Sec. 6.1); "the maximizers in (F)" are maximizers within this box, and a wider
  family may contain larger thresholds.
- *p → ∞ is an extrapolation* of the values of g_1 and g_2, and of the maxima of B_3 over (F), from p = 800, 1600 and
  3200 (Sec. 6.1).
- *Open:* general bounded weights on the continuous circle. There the complexity of explicit weights grows with p (that
  of the diluted weight h from .700 at p = 200 to 1.622 at p = 3200), and the run conjectures that Σ_d is unbounded, so
  that a maximizer of Σ_d may not exist (Secs. 6.2 and 8). The same comparison at two other angles (θ = 2π/16 and 2π/30, Sec. 7) is in
  `solution/solution.md`; its runs were not repeated by anybody else, and it is not part of the Result above.

**A side observation, not part of the claim.** arXiv:2109.13645 calls its optimized threshold α_d^opt = 37.71(1) "a
lower bound to the actual optimal threshold" (main.tex l. 289); arXiv:2303.14879 estimates 37.71(1) "as the maximum for
α_d in the space of functions f(x)" (main.tex l. 150). In the same p = 200 model the run reproduces the published weight
(α_d = 37.705(7)) and finds α_d = 38.505(9) (statistical error; 38.51(2) with the total error) for the contact weight
f_1 (α_KS/α_d = 1.75), which our deep review recomputed with separately written code as 38.503(4), and 39.010(6) for the
four-parameter weight fa4, which lies on the constraint α_KS ≥ 1.05 α_d imposed in that family's search (Secs. 5.1 and
5.3).

**What is new here, and what is not.** The comparison is the one left open in arXiv:2109.13645: "we lack a physical
intuition (not to mention a rigorous proof) supporting the fact that the interaction f […] for which α_d(f) has its
maximum should coincide with the function f for which also Σ(α_d(f);f) has its maximum" (main.tex l. 652). The same
passage allows the possibility found here ("there is no reason to exclude the existence of particular functions f for
which the complexity curve is still postponed, but it is also lowered"). We found no work that makes the comparison
(run's searches: arXiv and the Semantic Scholar citers of arXiv:2109.13645 and arXiv:2303.14879; our deep review's:
the Physics Commons issues and status file, the 10 citing works of arXiv:2109.13645 and the 7 of arXiv:2303.14879 that
OpenAlex lists, and arXiv queries sorted by date; see the issue). New in this submission: (i) the two maximizers
compared, with error bars, in the contact family and a four-parameter family at p = 200 and in a box-limited family of
bounded functions up to p = 3200; (ii) the bound Σ ≤ B_l for every weight, whose monotonicity argument follows the
degradation and directional-derivative technique for binary codes of arXiv:1309.7543; its version for Z_p-valued
variables with a general weight, and its use as a bound over all weights, are worked out here; (iii) its numerical
maximization over all weights on five grids.

**Where to start.** `solution/solution.md`: Sec. 0 (result, status and a short path), Sec. 3 (the theorem and its
proof), Sec. 5.1 (the key weights; one command, `quick_check.py`), Secs. 5.4 and 6.2 (all weights), Sec. 6.1 (the family
(F)), Sec. 8 (what is proved, what is numerical, what is open; what each conclusion rests on).

**How to check.** In a folder that holds a copy of `solution/` (Python 3.12 and a C compiler; about 3 min on 8
cores with the installation):
```
cd solution/code
python3.12 -m venv venv && venv/bin/pip install -r requirements.txt
export PATH=$PWD/venv/bin:$PATH
for k in pd bl blx; do cc -O3 -ffast-math -march=native -shared -fPIC -o lib$k.so $k.c -lm; done
python3 check_bound.py ; python3 check_identity.py ; python3 check_fullgrad.py ; python3 check_convex.py
python3 bound0.py 39.0 1 16384 60 0.4 1 out_bound0.jsonl
python3 quick_check.py 16384 8
python3 interval.py ../runs
python3 soltables.py ../runs tables_out
python3 contactmax.py ../runs
python3 famb.py report ../runs/famb.jsonl ; python3 famd.py ../runs
```
The first line of checks tests the theorem and the identities by exact enumeration; `bound0.py` maximizes B_0 over all
weights at α = 39.0; `quick_check.py` recomputes α_d and Σ_d of the key weights of Sec. 5.1 with a smaller population;
the last four lines recompute the bounds, all tables of `solution.md`, the maxima in the contact family and the bounds
for (F) from the stored raw data. Our re-run of exactly these commands (`check_output.txt`): all 15 commands exit 0 (3 min with the installation); the exact-enumeration checks print the conditions they test as satisfied; `bound0.py` gives the largest B_0 at α = 39.0 as 0.4120(19) (`solution.md`: .4112(10)); `quick_check.py` agrees with table 5.1 within 1.8 combined standard errors (largest difference: α_d of f_1, 38.535(14) against 38.505(9)); all 277 table rows written by `soltables.py` appear verbatim in `solution.md`; `interval.py`, `contactmax.py`, `famb.py` and `famd.py` print the bounds, margins and positions quoted in the text; no file of the copy changed. The run's own
"Reproduce" block below installs unpinned packages; the commands above are the ones we tested. The long campaigns (the
searches for the maxima of the bounds, the ascents of B_3 and the folds on the finer grids) are described in Sec. 10 of
`solution/solution.md` and were not re-run.

**Left out of these materials.** From the run's `reviews/`: two of its 16 reports and responses (`review_M2.md` and
`response_final.md`; see `reviews/README.md`), the frozen copies given to the reviewers and their working folders. Not
included at all: the run's `log.md`, `plan.md` and `status.json`, its working copies (`code/`, `runs/`, `draft/`) and the downloaded sources (`sources/`). Files of the run that name these refer to the run's folder; what
the run wrote to them is in `trace/`.

**How this was checked.** Only by AI agents:
- The run's reviewers: fresh-context subagents of the same model as the author (Claude Opus 5.6), not independent. Eight
  wrote reports (`reviews/README.md`); between them they re-derived the theorem and the inequalities, checked parts of
  them by exact enumeration, computed with their own code the explicit weights and the maximum of B_0 at p = 200 (three
  densities), the complexity of the diluted weight h on all five grids and some values of B_3, and re-analysed the stored
  data of the searches. A planned numerical review during the run
  did not complete.
- Our deep review (a Claude Code agent, Claude Opus 5.5, fresh context) wrote its own population dynamics from the
  equations and recomputed the folds of five weights (f_1 and f_2 at p = 200, g_1 and g_2 of (F) at p = 400, and the flat
  weight at p = 200, the last also against the published 34.63(2)): all agree with the run's values within its errors
  (at most .017 in α_d and .0014 in Σ_d). It re-derived the theorem and the gradient of B_0, maximized B_0 with its own
  code at p = 200 (maxima at or slightly below the run's), evaluated the run's stored best weights of B_0 at p = 400 to
  3200 (values at or slightly below the run's), found no further gain from its own ascent from them at p = 400 to 1600,
  and re-ran the pipeline above from a clean copy (all 277 regenerated table rows appear verbatim in `solution.md`). It did not repeat the searches for the maxima of B_3 at p ≥ 400, the runs at the other angles, or the
  folds at p ≥ 800.
- An audit of the package (a Claude Code agent, Claude Opus 5.5, fresh context) re-derived the key steps of the theorem, recomputed the fold of f_1 at p = 200 with separately written population dynamics (α_d = 38.514(5), Σ_d = .1980(4); the run: 38.505(9), .1982(7)), re-ran the commands above from an empty copy of `solution/` (outputs as in `check_output.txt`), and checked the quotes of the two source papers and the numbers of the Result against the stored outputs.

**Run details.** Claude Code 2.1.358 with Claude Opus 5.6 (`claude-opus-5-6`), effort max, autonomous, with fresh-context
reviewer subagents of the same model, in a container with internet access (scholarly sources and PyPI, audited), 24 h
budget, from 2026-12-31T06:39:23Z to 2027-01-01T05:54:22Z, when it stopped by itself (23 h 15 min). API cost $285.68, as
recorded by Claude Code in the session's cost record; tokens: 89,705 input, 4,589,378 output (of them 2,458,038 thinking), 555,422,997 cache-read and 16,490,272 cache-write tokens. These materials are made from a copy of the run's files
taken after its end. Software: Python 3.12 with numpy 2.2.6 and scipy 1.15.3; C kernels (the run compiled them with
`python3 -m ziglang cc`, our re-run with the system C compiler); matplotlib 3.11.2 for the figure.

**Files.** `solution/solution.md` (statement, derivations, tables), `solution/tradeoff.png` and `.pdf` (the figure),
`solution/code/` (programs; `INDEX.md`, `requirements.txt`), `solution/runs/` (raw data; `INDEX.md`), `solution/data/`,
`reviews/` (14 reports and responses of the run's reviewers; `README.md`), `task.md` (the problem statement given to the
run), `EDITS.md` (every change we made to the run's files), `check_output.txt` (our re-run), `trace/` (the redacted
session records; `trace/README.md`), `SHA256SUMS.txt`. 727 files in all; 27.0 MB without this README and SHA256SUMS.txt (trace/: 27 files, 2.0 MB).

---

# PC-007363: does maximizing cluster complexity maximize the continuous-coloring transition density?

**Result: no, claimed as a partial result** (theta = pi/10, rotationally invariant m = 1 cavity description). Shown numerically for the clock models with p = 200 to 3200 states and for one family of bounded functions of a continuous angle, within its parameter box; open for the class of all bounded functions of a continuous angle. The thresholds and complexities come from population dynamics, and the statement for all weights on a grid rests on a proved bound whose maxima over the weights were found by numerical search, not certified (see claim type below). The angular weights f with the largest complexity at the threshold, Sigma_d(f), have low clustering thresholds alpha_d(f), and the weights with the largest thresholds have a small complexity.

* **Explicit families (clock model with p = 200 states, as in the source papers).** Contact bins multiplied by 2.5 (next to the maximum of alpha_d in this family): alpha_d = 38.51(2), Sigma_d = .198(2). Multiplied by 4.6 (next to the maximum of Sigma_d): alpha_d = 32.63(2), Sigma_d = .449(2). The two maximizers of a four-parameter family differ in the same way (alpha_d = 39.01(2), Sigma_d = .091(2) against 32.64(2), .451(2)); a search over its whole parameter box, with 615 weights simulated, finds no value that is larger by more than about .1 in alpha_d or .01 in Sigma_d.
* **Bounded functions on the circle.** In a four-parameter family of bounded functions f(x) on the circle, the weights with the largest alpha_d and with the largest Sigma_d within its parameter box (located at p = 800 by fits; a search over the whole parameter range, with 540 weights simulated, finds no value that is larger by more than about .1 in alpha_d or .01 in Sigma_d, the largest Sigma_d found being .004 above that of the second weight, and the 20 weights that were run directly at p = 800 and 1600 keep their order in alpha_d within the errors; then kept fixed and refined up to p = 3200 states) converge to alpha_d = 37.59(3), Sigma_d = .048(3) and to alpha_d = 31.76(3), Sigma_d = .424(3). Planted runs at fixed alpha (same code, grids and population sizes, one seed, but without the control of the overlap) bracket the two thresholds at p = 800, 1600 and 3200. Moreover the upper bound described in the next item, maximized numerically over this family, shows that every member with alpha_d >= 37.5 has Sigma_d <= .35 on the grids p = 800, 1600, 3200, and <= .37 after extrapolation to p -> infinity. So no maximizer of Sigma_d in the family (within its parameter box) is a maximizer of alpha_d. (Weights with a finite share of edges exactly at contact, like the published optimum, exist only in the clock model.)
* **All weights on a grid.** We prove that the complexity of every weight is bounded by an explicit functional without fixed point, Sigma(alpha;f) <= B_0(alpha;f) = log p - alpha D(f) - E H(x | positions of its neighbours), where D(f) = sum_a f_a log(f_a) / p is the relative entropy of f with respect to the uniform law and the last term is the entropy of a vertex whose neighbours are all fixed, and by a decreasing sequence B_0 >= B_1 >= B_2 ... that converges to Sigma. The maxima of these bounds over all weights, determined by numerical search (not certified; at p = 3200 the comparison rests on the deeper bound), show that every weight with alpha_d >= 37.5 has Sigma_d <= .35, .41, .50, .71, .96 for p = 200, 400, 800, 1600, 3200 (from B_0 alone: .55, .72, .96, 1.25, 1.56).
  An explicit weight h on the same grid, flat with a random 15 to 20 % of the allowed distances emptied (f = 0), has Sigma_d = .700, .892, 1.147, 1.406, 1.622 (+-.005) at alpha_d = 16.7, 15.3, 16.6, 17.9, 19.4. With a small positive weight (.001 of the other values) at the distances emptied in this way, so that f > 0 at every allowed distance as in arXiv:2109.13645, the result is almost the same: .685, .873, 1.123, 1.381, 1.596 at alpha_d = 16.8, 15.5, 16.8, 18.1, 19.6. So no maximizer of Sigma_d over all weights has a threshold near the maximum, although weights with alpha_d > 37.5 exist on every grid.
* **Other angles.** theta = 2 pi/16 (p = 160): the contact factor 2.6 gives alpha_d = 28.81(2), Sigma_d = .137(2), the factor 4.8 gives 24.30(2), .368(3); every weight with alpha_d >= 28.7 has Sigma_d <= .52, but a diluted weight has .628(5) at alpha_d = 10.22(2). theta = 2 pi/30 (p = 300): 63.86(3), .332(2) against 54.17(3), .609(3); every weight with alpha_d >= 63.7 has Sigma_d <= .74, but a diluted weight has .940(5) at 27.36(2). With f > 0 at every allowed distance the two diluted weights have .616(5) and .922(5), at alpha_d = 10.31(2) and 27.60(2).

**Claim type:** partial result, for two reasons. First, for the class of all bounded functions of a continuous angle nothing is established. Second, the statement for all weights on a grid rests on maxima of a proved bound that were found by numerical search, not certified. Fresh-context reviews during the run by AI agents of the same model (Claude Opus 5.6; not independent): reviews/review_M2.md [not included] (own code; explicit weights and the bound B_0 at p = 200, before the search over the parameter boxes was made), reviews/review_final_T.md (theory, logic and text of the complete statement; own code for the complexity of the explicit weight h on all grids and for some values of the bounds), reviews/review_corrections.md (theorem, comparison logic and documents after these corrections; re-analysis of the stored data, no new simulations) and two checks of what changed after the third one, reviews/review_last_changes.md and reviews/review_final_text.md (no new simulations). The searches over the two parameter boxes, the runs of the other candidates at p = 800, 1600 and 3200 and the planted runs were checked in three steps by own analyses of the stored data without new simulations (reviews/review_box_search.md, reviews/review_finer_grid.md, reviews/review_last_runs.md). All passed with corrections, which are made (response_M2.md, response_final.md [not included], response_corrections.md, response_last_changes.md, response_final_text.md, response_box_search.md, response_finer_grid.md, response_last_runs.md in reviews/). Nobody else has repeated (a) the search for the maxima of the bounds over all weights, on which the statement for all weights rests (except for B_0 at p = 200 and three densities, first review), (b) the threshold runs of the two bounded functions on the finer grids, those of the other candidates at p = 800, 1600 and 3200, and the planted runs, (c) the runs at the two other angles, (d) the threshold runs of h for p >= 400 (the second reviewer computed its complexity just above the threshold on every grid, which is enough for the comparison), (e) runs and scripts made after the second review, among them the runs of the searches over the parameter boxes (list in Sec. 8 of solution.md). A planned numerical review during the run did not complete. (Note added in the preparation of this submission: after the run, our deep review (a fresh-context AI agent, Claude Opus 5.5) recomputed with separately written code the folds of f_1 and f_2 at p = 200 and of g_1 and g_2 at p = 400, the maxima of B_0 at p = 200, the values of the stored best weights of B_0 at p = 400 to 3200 and their local stationarity at p = 400 to 1600, and it re-ran the pipeline of Sec. 10 from a clean copy; it did not repeat the searches for the maxima of B_3 at p >= 400, the runs at the other angles, or the folds at p >= 800; see the header of this README.) Therefore no full solution is claimed.

**Open part addressed:** the comparison left open in arXiv:2109.13645 (is the weight that maximizes Sigma_d also the one that maximizes alpha_d?).

**Method.** Population dynamics for the cavity recursion at fixed overlap (locates the fold without critical slowing down); an upper bound of the complexity for every weight from a monotonicity theorem, maximized over smooth and rough weights; response surfaces for explicit families; exact gradient identities; p = 160...3200 and populations 1.6 x 10^4 ... 10^6.

**Files.** `solution/solution.md` (statement, derivations, tables), `solution/code` (list of the scripts: INDEX.md), `solution/runs`, `solution/data`, `reviews/` (14 of the run's 16 review reports and responses; index in `reviews/README.md`). The run's `plan.md`, `log.md` and `status.json` and its working directories are not part of these materials (see the header of this README).

## Reproduce

    cd solution/code
    python3 -m pip install numpy scipy matplotlib ziglang
    python3 -m ziglang cc -O3 -ffast-math -march=native -shared -fPIC -o libpd.so pd.c -lm        # or any C compiler
    python3 bound0.py 39.0 1 16384 60 0.4 1 out_bound0.jsonl      # < 1 min: maximum of the explicit bound over all weights, ~ .41 (numpy only)
    python3 quick_check.py 16384 8                         # about 1 minute on 8 cores: alpha_d and Sigma_d of the flat weight, f_1, f_2, fa4, fS and the diluted weight h_.85 (names: solution.md 5.1)
    python3 check_bound.py                                 # exact-enumeration checks of the theorem
    python3 interval.py ../runs                            # bounds for all weights from the stored maxima
    python3 soltables.py ../runs tables_out                # the tables of solution.md from the stored raw data (fitted maximizers: surffit.py, csurffit.py, see Sec. 10)

## Limitations

* Part of the numerics was not repeated by anybody else: the search for the maxima over all weights (apart from B_0 at p = 200), the thresholds of the two bounded functions on the finer grids, and the other angles (see claim type).
* The maxima of the bounds over all weights are numerical maximizations, not proofs. The bounds quoted contain two standard errors and, for the deeper bounds, an allowance for the incomplete search (.01 at p = 200, .05 on the finer grids). The comparison holds as long as no maximum is too small by more than .35, .54, .71, .67, .73 (p = 200, 400, 800, 1600, 3200). At p = 200 the margin of the comparison is .15 with B_0 alone (294 ascents, more than 300 patterns of empty bins) and .35 with the deeper bounds. On the finer grids the margins are between .15 and .19 for p <= 1600 and .06 at p = 3200 with B_0 alone and between .48 and .70 with the deeper bound B_3.
* An interim version stated a bound for all weights on the finer grids that was wrong, because weights with empty bins had not been tried. It was found by an own test, withdrawn (log.md, 2026-12-31 10:46 UTC) and replaced.
* The largest complexity found grows with the number p of states (.71 at p = 200, 1.65 at p = 3200); over all bounded functions on the circle there is probably no maximizer (a conjecture), and for this class nothing is established. The answer "no" refers to the p-state models, including the p = 200 model of the source papers, and to the explicit family of bounded functions.
* In the one-parameter contact family the positions of both maxima are determined (contact factors 2.52(3) and 4.62(8)). In the two four-parameter families the largest values are known within about .1 in alpha_d and .01 in Sigma_d, but not which weight is the exact maximizer: several weights come equally close. The conclusion does not depend on this: in the tables of solution.md 5.3 and 6.1 (p = 200, 800, 1600, 3200) every weight within .1 of the largest alpha_d has a threshold at least 4.9 above, and a complexity at least .30 below, those of every weight within .01 of the largest Sigma_d.
* The exact maximizers over the whole class are not determined; better ones would only strengthen the conclusion.
* The singular limit of contact spikes (p -> infinity at fixed spike weight) is not covered.

## Sources (all opened)

* arXiv:2109.13645, A. G. Cavaliere, T. Lesieur, F. Ricci-Tersenghi, https://arxiv.org/abs/2109.13645
* arXiv:2303.14879, A. G. Cavaliere, F. Ricci-Tersenghi, https://arxiv.org/abs/2303.14879
* arXiv:1309.7543, S. Kumar, A. J. Young, N. Macris, H. D. Pfister, https://arxiv.org/abs/1309.7543 (monotonicity technique)
* arXiv:2504.11174 (citing passage only), https://arxiv.org/abs/2504.11174
* Related work on biases that raise alpha_d in other models (relevant passages only): arXiv:1811.01680 (L. Budzynski, F. Ricci-Tersenghi, G. Semerjian), https://arxiv.org/abs/1811.01680 ; arXiv:2007.10303 (L. Budzynski, G. Semerjian), https://arxiv.org/abs/2007.10303 ; arXiv:1802.05349 (T. Maimbourg, M. Sellitto, G. Semerjian, F. Zamponi), https://arxiv.org/abs/1802.05349
