# PC-3690: computer-assisted proof that D5 is the unique global minimum of the 7D ∇⁴R⁴ coefficient E_(1,0), and D5* the unique global minimum of Ê_3, on the full SL(5) moduli space (partial result)

> **Header added for this submission.** This folder holds the output of an autonomous AI run (GPT-6.2 Astra in the
> Codex CLI 0.177.3, 2026-12-31 19:37 UTC to 2027-01-01 19:37 UTC), with the edits listed in `EDITS.md`, tools and
> checks written afterwards by us (`tools/`, `verify.sh`, `replay.sh`, `check_output/`, `separate_checks/`) and the
> trace (`trace/`). The two global theorems are computer-assisted. Their branch-and-bound trees (two marked-plane
> forests and fifteen reflection charts) are proofs carried out in binary64 round-to-nearest arithmetic with a priori
> rounding-error guards (`solution/marked_arithmetic.md`), **not in interval arithmetic**. The theorems also rest on 20
> computer-assisted antecedent files per objective, 27 distinct files in all, listed with their sha256 in
> `solution/data/marked_tree/hypotheses_Wilson.json` and `solution/data/marked_tree/hypotheses_E3.json`. The anchor
> values, the Hessians at the two D points, the cusp bounds and the root inequalities use exact rational arithmetic or
> Arb ball arithmetic (python-flint). The run's own README follows below the line.

**Result.** Use the finite parts of (2.12) of Bossard–Loty (arXiv:2504.17840). For every positive definite 5×5 matrix
H of determinant one, E_(1,0)(H) ≥ E_(1,0)(H_D5), whose value is 26.231529091807763 (to within 2·10⁻¹⁴), with equality exactly on
the SL(5,ℤ)-orbit of H_D5; this answers the second question. Also Ê₃(H) ≥ Ê₃(H_D5*) = 68.83107012601807 (to within
2·10⁻¹⁴), with equality exactly on the orbit of H_D5*. H_D5 is a strict local minimum of Ê₃, with the higher value
68.86280533090045. So for the first question the ordering and the global minimality of D5* are proved, and both D
points are strict local minima; **whether Ê₃ has further local minima, at higher values, is not decided.** The run's
partial results on that question (below the line and in `solution/solution.md`) restrict where such a minimum could
be.

**How the proof goes** (`solution/absolute_comparison.md`, steps 1–7; the section "Critical path" at the top of
`solution/solution.md` lists what each step rests on, P0–P6, with the files):
1. Both functions tend to +∞ at every cusp (`solution/cusps.md`), so if the claim fails there is a global minimizer
   outside the reference orbit, with value at most the reference value; it is stationary with positive semidefinite
   Hessian.
2. At such a competitor, separately proved necessary conditions hold: systole floors, bounds on the least plane area,
   integral successive-minimal bases, the paired-trace bound against every integral D centre, the reflection-mirror
   inequality (from the fifteen reflection charts) and bounds on the Hessian and fourth variation. These are the
   antecedent files.
3. A marked least plane gives a chart with 15 coordinate intervals that contains every competitor, in both physical
   orientations.
4. Branch and bound over this chart (the Wilson forest: 4,980 records, 38,496,809 visits, 19,232,879 terminal boxes,
   depth ≤ 102; the Ê₃ forest: 4,133 records, 29,952,399 visits, 14,963,727 terminal boxes, depth ≤ 62) closes every
   box, by a geometric contradiction or by a strict trace inequality from a lower bound on the energy. The join of
   the records to the single root is checked.
5. The value ordering at the two D points (`solution/comparison_levels.md`: the Ê₃ values differ by 0.0317 and the
   Wilson values by 0.0071) keeps the other D orbit out, and equality is handled in the same way.

**Prior work.** The posing paper (Bossard and Loty, arXiv:2504.17840) already reports, from numerical evaluation, that
H_D5 and H_D5* are local minima of Ê₃ on SO(5)\SL(5), with the lower value at H_D5* (about 68.8311), and that E_(1,0)
is lowest at H_D5 (about 26.2315) along the one-dimensional stratum joining the two points; it evaluates the functions
on the surface H(r,x) of dimension two and leaves the study of the entire moduli space open. What is new here is the
proof over the whole fourteen-dimensional space and its certification (and the further digits of the values). We found
no earlier proof of either statement (see "Notes" in the issue for the searches).

**How this was checked, and by whom.** Only AI agents have checked these computations; no human has read them.
- *The run* checked its own computations with its scripts and wrote 93 reviews of its own work. These are
  self-reviews by the authoring model, not independent reviews; they are not included here (links to `../reviews/` in
  the text files do not resolve).
- *Quick checks* (`verify.sh`, written for this submission, about 6 minutes on one core; output of our run in
  `check_output/verify/`): they unpack the record archives and check every file against the run's hash list; they
  re-check the joins of both forests with our own code (`tools/join_check.py`: every record, report and frontier
  digest, every frontier consumed exactly once, one root, the totals against the run's join records); and they re-run
  the run's scripts that regenerate the root inequalities (the hypotheses files, from the antecedent files), the
  reflection parities, the anchor values and shells, the audit of the 13,877 integral D centres, the certified local
  values, a validated value at a generic point, the 1,024 Haar-search endpoints and the cusp and bound checks, and
  compare the regenerated files with the shipped ones. These checks cover the bookkeeping of the trees and the Arb or
  exact computations; they do not re-run the trees.
- *Replays* (`replay.sh`, written for this submission): the trees are regenerated from the run's frozen C++ sources
  (`solution/data/marked_tree/builds/*.tar.gz`, `solution/pivot_batch.cpp`) with the run's compiler (Zig 0.14.1, from
  PyPI) and compared byte for byte with the stored records. Replaying everything takes about 16 h (Wilson forest), 22 h
  (Ê₃ forest) and 25 h (reflection charts) of single-core time, by the records' own `elapsed` and `seconds` fields; a
  sample takes about 0.7 core-hours. Our sample replay is in `check_output/replay_sample/`. We also ran the full replays
  once from an empty copy (`check_output/full_replay_*.txt`): all 4,980 Wilson, 4,133 Ê₃ and 2,369 reflection records
  matched byte for byte, in about 47 core-hours (13.3, 10.7 and 23.0) and 1.8 h of wall time on 32 to 40 cores. A
  replay re-executes the same binary64 arithmetic: it shows that the records are reproducible, not that the arithmetic
  is rigorous.
- *A deep review* by our reviewer (Claude Opus 5.5, fresh context) recomputed the four anchor values with its own code
  and partly different methods (agreement to 4·10⁻¹⁴), the Hessians at D5 and D5* by finite differences, and 162 random
  knots of the tangent-support table in mpmath, and replayed 202 marked and 31 reflection records with g++
  (`separate_checks/deep_review/`).
- *A separate sample check by our reviewer* (Claude Opus 5.5; `separate_checks/iv_sample/`, about 29 core-hours):
  for a random sample of 799 marked-tree terminal boxes (seed 20270102) and 120 boxes with the smallest recorded
  margins or nearest the D5/D5* orbits, every final floating-point inequality (1,289 in all) was re-evaluated in Arb
  ball arithmetic, and all hold; the guarded binary64 margins lie below the true margins by 2·10⁻¹⁰ to 2·10⁻⁸, and the
  smallest recorded margin, 7.2·10⁻¹¹ in binary64, is 3.4·10⁻⁹ in Arb. A separately written Arb re-derivation from the split
  formulas closed all 210 sampled reflection-chart boxes and 644 of the 919 marked boxes (549 of the 799 uniform ones),
  and found no counterexample in the others. On the path of the trace tests the a priori guards were checked against
  the code and bound the rounding error with two to three orders of magnitude to spare. The frozen sources, built with
  g++, reproduced 804 of the 805 sampled records byte for byte; one record produced a different, also complete, tree.
  With the run's compiler (Zig 0.14.1) that record replays byte for byte (`check_output/zig_record/`).
- *Not checked by anyone outside the run:* most of the 27 antecedent computations themselves. The quick checks verify
  their digests and regenerate the root inequalities from them; of the antecedents, the anchor values and shells are
  regenerated by the quick checks and were recomputed by the deep review, and the sample check re-derived the final
  arithmetic and the spectral certificate of the stationary-centre bands (margin about 2·10⁻⁵). Also not checked: the
  geometric contractors of the tree engine, and the a priori error analysis line by line off the trace-test path.

**Contents.**
- `solution/`: the run's text files (85, with the edits of `EDITS.md`) and the sources of all its programs (622 Python,
  27 C++ and 27 header files), unchanged; `solution/data/`: the run's data files needed by the quick checks and the
  replays and the files linked from the text (3,455 files). The frozen build archives of the trees are in
  `solution/data/marked_tree/builds/`.
- `records/`: the records of the two forests (reports and frontiers, 27,339 files) and of the reflection charts
  (2,369 records with their logs and pinned replay proofs), as deterministic tar.gz archives; `verify.sh` and
  `replay.sh` unpack them into a work copy. Also the 56 reflection-chart input files that are not in `solution/data/`
  (559 MB: the `tube_300` inputs and packets of 25 chart folders and 6 physical-charge tables), as one xz-compressed
  tar archive (106 MB) in three parts of at most 44 MB (`reflection_inputs.tar.xz.part*`; the sha256 of the parts, of the
  joined archive and of every member are in `reflection_inputs.sha256`), which `replay.sh reflection-all` unpacks.
- `run_files.sha256.gz`: the sha256 of all 151,157 files of the run's `solution/` folder (10.8 GB). The files not
  shipped are intermediate products of the computations (most of the volume is the frontiers of the reflection
  charts, which `replay.sh` regenerates).
- `tools/`: our join check, replay drivers, unpacker and comparison script; `requirements.txt` (pinned versions);
  `check_output/`: the output of our runs of the checks; `separate_checks/`: our reviewer's code and outputs;
  `trace/`: the run's trace.
- Not included: the run's self-reviews, work log, plan and status file, its downloaded sources and search responses,
  scratch files, build products and virtual environments.

**Running the checks.** With Python 3.12 and `pip install -r requirements.txt`:
`bash verify.sh <new empty folder>` (about 6 minutes) and `bash replay.sh sample <new empty folder> [jobs]`; the other
modes of `replay.sh` are listed in its header.

---

# PC-003690 · Partial result

In the subtraction convention of Bossard–Loty (2.12), \(D_5\) and \(D_5^*\) are strict local minima of \(\widehat E_3\) on the full 14-dimensional space. Their values are approximately 68.86280533090045 and 68.83107012601807, respectively. The dual orbit is the **unique global minimum** of the third weight. Whether any higher local minimum exists outside these two orbits remains open. The answer to question 2 is **yes**. The Wilson coefficient has its unique global minimum at \(D_5\), with value 26.231529091807763 to within \(2\times10^{-14}\). The computer-assisted proof covers both physical orientations of the full moduli space. The completed comparison trees have 14,963,727 third-weight and 19,232,879 Wilson terminal boxes. *Added for this submission:* these trees and the fifteen reflection charts are computer-assisted proofs in binary64 round-to-nearest arithmetic with the a priori rounding-error guards of `solution/marked_arithmetic.md`, not interval arithmetic; the theorems also rest on the 20 computer-assisted antecedent files per objective (27 distinct files) listed in `solution/data/marked_tree/hypotheses_Wilson.json` and `solution/data/marked_tree/hypotheses_E3.json`. Replaying the trees takes about 16 h (Wilson forest), 22 h (third-weight forest) and 25 h (reflection charts) of single-core time. [Solution](solution/solution.md) · [Comparison levels](solution/comparison_levels.md) · [Local Hessians](solution/hessians.md) · [Full-space comparison proof and ledgers](solution/absolute_comparison.md)

A binary theta integral and a vector theta split give both renormalized values in 0.1963 seconds at the generic benchmark point under replay load, using integer blade weights near Gauss-reduction walls. The directed evaluator takes 0.798 seconds at its finer reported cutoff, with a third-weight enclosure radius of \(8.52\times10^{-8}\). Constant terms at all four maximal parabolics and a uniform bound at their intersections prove that both series and their Wilson combination tend to positive infinity at every cusp. [Evaluator](solution/validated_value.py) · [Error and timing](solution/data/validated_generic_high.json) · [Cusp proof](solution/cusps.md)

On the union of all catalogue fixed loci through dimension three, each objective has 41 inequivalent critical points. The two D orbits are strict minima and the other 39 are ambient saddles. The full-space Hessian is nonsingular at every listed point. On all 37 four-dimensional catalogue fixed loci every ambient third-weight local minimum is also a D orbit. A further local minimum of \(\widehat E_3\) must belong to an explicit set of invariant probability less than 0.0554%. Its squared systoles exceed 73/64 on the primal side and 37/32 on the reciprocal side, and each lattice has at most 24 shortest vectors. Its determinant-one integral stabilizer has order at most eight. In 1,024 searches per objective with integral reduction, every endpoint reached a D orbit. Among 1,024 further third-weight searches started in the localized region, 486 reached \(D_5\) and 538 reached \(D_5^*\). A further 128-start search gave 127 certified negative-curvature neighborhoods and one positive candidate at the dual. Its 255 descents also reached D neighborhoods. With corrected integer weights, another 254 trajectories from the same 127 neighborhoods reached 101 root and 153 dual representatives, all within a verified distance of 5.45 × 10⁻⁸. The floating wall correction and the original search weights are documented. [Numerical checks](reviews/86-floating-wall-and-stationary-neighborhoods.md) · [Corrected descents](reviews/90-mixed-unstable-descents.md) · [Four-dimensional checks](reviews/93-complete-four-dimensional-local-minima.md) · [Critical-point table](solution/critical_three_table.md) · [Proof](solution/critical_three.md) · [Measure bound](solution/local_measure.md) · [Search and seeds](solution/strata.md)

The arXiv and INSPIRE searches found no later resolution. *Added for this submission:* the posing paper (arXiv:2504.17840) already reports, from numerical evaluation, that H_D5 and H_D5* are local minima of the third weight with the lower value at H_D5*, and that the Wilson coefficient is lowest at H_D5 along the stratum joining them; what is new here is the proof over the whole moduli space and its certification. The computations and written reviews are the work of one research agent. [Posing paper](https://arxiv.org/abs/2504.17840) · [Vector-series predecessor](https://arxiv.org/abs/2308.02847) · [CARAT catalogue](https://github.com/lbfm-rwth/carat) · [Literature check](solution/literature.md) · [Reviews](reviews/)

Run the following in `/workspace`. *(Note added for this submission: `/workspace` was the run's folder inside its container. `check_final_minimum.py` works only there, because it looks up records by their recorded absolute paths; the commands below check the value at one point, the cusps, the Haar-search endpoints and the backward counts of the trees; they do not re-run the trees. `verify.sh` in the header above runs the same joins with path-independent tools, and `replay.sh` replays the trees, with its cost.)* The reproduction guide includes the full-space tree checks, the charge enumerations, and the search seeds. [Reproduction guide](solution/reproduction.md) *(edited for this submission: a link to the run's status file, which is not included, was removed)*

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python solution/benchmark.py
python solution/validated_value.py --vector 15 --area 6.5 --out /workspace/reproduced-value.json
python solution/check_cusps.py
python solution/check_haar_local.py ends
python solution/check_final_minimum.py Wilson
python solution/check_final_minimum.py E3
~~~
