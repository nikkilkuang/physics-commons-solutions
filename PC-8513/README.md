# PC-8513: chromatic roots at maximum degree four, an exhaustive census of all graphs on at most 16 vertices (partial result)

*This README was written for this submission. It replaces the run's README, which also states side results that are
not part of this submission.* The rest of the folder is the run's material, trimmed to the claim below, with the
editorial edits listed in `EDITS.md`, plus our checks.

## Result

Maximum degree Δ = 4 only; computer-assisted. R₀ and R₁ are the largest distances of a chromatic root of K₄,₄ from
0 and from 1:
R₀ = 4.17709271783879… ∈ (4.1770927178, 4.1770927179) and R₁ = 3.58373063552511… ∈ (3.5837306355, 3.5837306356).
Both are attained by the same conjugate pair of roots of the sextic factor of P_{K₄,₄}.

1. **Census through 16 vertices.** For every finite loopless graph G of maximum degree at most four (parallel edges
   allowed, degree counted with multiplicity) on at most 16 vertices, every chromatic root z satisfies |z| ≤ R₀ and
   |z − 1| ≤ R₁. Equality at either centre holds if and only if G has a K₄,₄ component. If G has no K₄,₄ component,
   every root satisfies |z| < 25/6 and |z − 1| < 25/7.
2. **Blocks.** The same holds at any order when every block of the simplification of G has at most 16 vertices.
3. **Simple 4-regular graphs through 19 vertices** (a second, separate census). The same conclusions hold for every
   simple 4-regular graph on at most 19 vertices.

Status: computer-assisted proofs (exhaustive generation with nauty, exact integer chromatic polynomials, exact
integer disk tests). Only AI agents have checked these computations; no human has read them.

**Scope.** This is a census of bounded order. It settles neither Royle's conjecture (for r ≥ 4, K_{r,r} is the graph of
maximum degree r with the largest chromatic roots in modulus) nor the shifted conjecture of Brown, Hickman, Sokal and
Wagner (the same for |z − 1|) at Δ = 4, and it says nothing about Δ ≥ 5 or about graphs of unbounded order. The
rational radii 25/6 < R₀ and 25/7 < R₁ give a strict gap between K₄,₄ and every other graph of the census, but no
structural explanation of it.

## The proof in brief

The critical path, with the place of each step (all in `solution/`):

| Step | What | Where |
|---|---|---|
| Reduction | Simplifying parallel edges leaves P_G unchanged and can only lower degrees; deleting an isolated vertex or a leaf removes a factor q or q − 1. What remains is empty or a simple core with all degrees in {2, 3, 4} on at most as many vertices. A K₄,₄ component of the core has four distinct neighbours at each of its 8 vertices, so it is already a component of G. The roots 0 and 1 of the removed factors lie strictly inside both test disks. | `solution.md`, "Reduction and census"; `finite-sixteen.md`, "Induction from order fifteen" |
| Comparator | P_{K₄,₄}(q) = Σₖ S(4,k)(q)ₖ(q − k)⁴ = q(q − 1)f(q) with f = q⁶ − 15q⁵ + 105q⁴ − 419q³ + 981q² − 1255q + 675. Rational Rouché disks isolate all six roots of f; the extremal pair at 2.802489152710318 ± 3.097443804552857i gives both radii; 25/6 < R₀ and 25/7 < R₁. Sturm certificates for R₀² and R₁². | `comparator.md`; `finite_reference.py` (function `comparator`), `baseline.py`, `radius_poly.py`, `data/baseline.txt`, `data/radius-polynomials.json` |
| Enumeration | `geng -qd2D4 n` of nauty 2.8.8 gives one graph per isomorphism class of simple graphs with degrees 2 to 4, disconnected ones included, split into residues i/m with every i. The class counts agree, for every order 3 to 16 and every edge count, with a separate Burnside count. | `solution.md`, "Reduction and census" and the enumeration checks after it; `burnside.py`, `data/burnside-edges.json`, `data/census/` |
| Polynomials | Exact integer chromatic polynomials by the neighbourhood recurrence P_H = (q − d)P_{H−v} + Σ_S (−1)^{\|S\|} P_{(H−v)/S}, with coefficient bounds C(m, j), in a signed reference and in optimised production kernels. | `solution.md`, "Chromatic polynomial calculation"; `arithmetic.md`; `chromatic.c` and the production sources |
| Disk tests | After scaling to the unit disk: integer root squaring with enclosed errors and strict leading-term dominance (Rouché), and exact integer Schur–Cohn reduction for every undecided case. No floating-point number enters a decision. | `solution.md`, "Strict disk certificates"; `arithmetic.md`; `disks.c`, `packed_disks.c`, `quickdisks.c`, `certify.py`, `finite_reference.py` (function `strict_disk`) |
| Order-16 reductions | Simplicial vertex (factor q − d, d ≤ 4), disconnected graphs, clique separators of an adjacent pair, with (q)_{\|S\|}P_G = P_{H₁}P_{H₂}, using orders up to 15. The production shortcut for cores with at most nine vertices of degree 3 or 4 is replaced in the proof by a complete separate replay of all 399,666,407 such cores. | `finite-sixteen.md`; `census_reductions.c`, `prune_branch_count.c`, `data/finite-branch-replay/` |
| Exceptions | Exactly 1,122 cores (orders 8 to 16) fail the strict tests. Each is K₄,₄ plus a core of order n − 8 (one case for every such core, and K₄,₄ itself); after division by P_{K₄,₄} to its full multiplicity the rest of the roots are strictly inside both disks. | `finite-sixteen.md`; `finite_reference.py` recomputes every one |
| Blocks | At a cut vertex qP_G = P_{H₁}P_{H₂}; a K₄,₄ block saturates all its vertices and is a component. | `finite-sixteen.md`, last paragraph before "Reproduction" |
| 4-regular graphs | `genquarticg -g n` for n = 17, 18, 19 (n ≤ 16 is inside the census above), with their own kernels; the 6, 16, 60 and 266 exceptions at n = 16 to 19 are the unions of K₄,₄ with a simple 4-regular graph on n − 8 vertices. | `regular-search.md` (orders 16 to 18), `quartic-nineteen.md`, `quartic-backward.md`, `quartic-factored.md`, `arithmetic.md` (last three subsections) |

Why 4-regular graphs: § 1 of `regular-search.md` (the run's argument, which inserts chains of copies of K₅ minus an edge and applies Rouché's theorem; our reviewer read it and found it correct, but did not run its algebra checks) shows that a graph
violating either comparison at Δ = 4 yields a connected simple 4-regular graph violating it, possibly of larger
order. It explains the choice of the second census; it is not part of the claim, and it does not transfer a census
of fixed order.

## Counts

| n | Cores (degrees 2 to 4) | K₄,₄ cases |
|--:|--:|--:|
| 3 to 7 | 1, 3, 11, 39 and 166 | 0 |
| 8 | 901 | 1 |
| 9 | 5,693 | 0 |
| 10 | 42,317 | 0 |
| 11 | 357,631 | 1 |
| 12 | 3,371,683 | 3 |
| 13 | 34,809,694 | 11 |
| 14 | 388,929,807 | 39 |
| 15 | 4,661,459,442 | 166 |
| 16 | 59,552,897,285 | 901 |
| 3 to 16 | 64,641,874,673 | 1,122 |

| n | Simple 4-regular graphs | K₄,₄ cases |
|--:|--:|--:|
| 16 | 8,037,796 | 6 |
| 17 | 86,223,660 | 16 |
| 18 | 985,883,873 | 60 |
| 19 | 11,946,592,242 | 266 |

At order 16 the production run used a whole polynomial for 44,305,625,213 cores, a simplicial vertex for
14,181,346,510, the low-branch shortcut for 129,354,499 (covered in the proof by the replay), a product of components
for 2,764,302 and a clique separator for 933,806,761. The order-16 residues were computed by several builds of the
production kernel; each receipt records its build:

| Kernel build recorded in the receipt | Residues | Graphs |
|---|---:|---:|
| `census-siblings.so` | 1,314 | 35,260,453,604 |
| `census-packed-disks.so` | 371 | 12,777,246,398 |
| `census-base9.so` | 187 | 5,268,782,160 |
| `census-fold.so` | 146 | 5,109,447,690 |
| `census-quick-tested.so` | 29 | 1,096,406,144 |
| `pilot (residue 0, before the metadata fields)` | 1 | 40,561,289 |
| Total | 2,048 | 59,552,897,285 |

The weakest link is the correctness of these optimised kernels on the graphs that nobody replayed (about
5.9 × 10¹⁰), and likewise at order 15, which the run computed with builds of `census_kernel.c` (91 of the 128
receipts record `census-fold.so`, the other 37 record no build; about 4.5 × 10⁹ graphs not replayed). It is mitigated by the run's controls, by its replays of residue 0 and of 131,072 sampled records with
unmodified code, by the low-branch replay, and by the separate checks described under "How this was checked".

## How to check

From this folder, with Python 3.12 (standard library only) and a C compiler (`cc`, or set `CC`):

```sh
sh verify.sh            # about 10 minutes on one core; expected output: verify_output.txt
```

It (1) checks `MANIFEST.sha256`; (2) downloads the pynauty source distribution `pynauty-2.8.8.1.tar.gz` from PyPI into
`sources/` if it is not there, and checks its SHA-256
(`454d3b0e605d649d13478afb090daef4a152f15c4a337a391fe69fded7e683f2`,
https://pypi.org/project/pynauty/); it contains the nauty 2.8.8 source (`src/nauty2_8_8/`), which is all
that is used; (3) runs `solution/finite_reference.py audit --quartic 19`; (4) runs `solution/finite_branch_reference.py`;
(5) builds `geng`, `genbg`, `genquarticg` and the signed reference (`chromatic.c`, `disks.c`) from source; (6)
regenerates the order-16 residue 1103/2048 from source, with a polynomial and both disk tests for every one of its
14,921,760 graphs, and compares its edge counts and its K₄,₄ case with the receipt. Residue 1103 was drawn at random
by us among the residues with a K₄,₄ case that our reviewer had not replayed; `sh verify.sh <i>` regenerates any
other residue i.

What steps 3 and 4 do: they reconstruct the Burnside inventories of every order and edge count (and, at order 16,
of every degree profile), check that the 128 residue receipts of order 15, the 2,048 of order 16 and the quartic
receipts of orders 16 to 19 are complete and add up to them, reconcile the order-16 dispositions and the low-branch
replay, and recompute the polynomial of every exceptional graph by a separate algorithm. They do not recompute the
polynomials of the ordinary graphs, which passed both disks in the production run; step 6 does that for one residue,
with code that bypasses every production kernel and shortcut.

The scripts need `-S` (no site packages) rather than `-I`, because they import their sibling modules; no module of
`solution/` has the name of a standard-library module. Further commands, run from this folder:

```sh
python3 -S solution/portable_census.py build                                   # once (verify.sh does it)
python3 -S solution/portable_census.py residue all 16 <i> --out work/r16-<i>   # any order-16 residue, 0..2047
python3 -S solution/portable_census.py residue all 15 <i> --out work/r15-<i>   # order 15, 0..127 (about 10 min)
python3 -S solution/portable_census.py residue quartic 19 <i> --out work/q19-<i>   # 4-regular, order 19, 0..1023 (about 3 h)
python3 -S solution/portable_census.py run all 3 11 --workers 2 --out work/small-all    # every core through 11
```

`run all 3 11` regenerates all 406,762 cores through 11 vertices from source. A full regeneration is
`python3 -S solution/portable_census.py run all 3 16 --parts 2048 --workers <k> --out work/general-full`. On our
machines the signed reference takes about 36 µs per order-16 graph (eight residues of our reviewer: 221.3 million
graphs in 7,919 s), so order 16 alone costs about 600 core-hours; our reviewer's separate checker takes about
130 µs per graph, about 2,200 core-hours.

`verify.sh` and the commands above need no package outside the standard library. `requirements.txt` pins the
versions for the other scripts: python-flint 0.9.0 for `baseline.py`, `certify.py`, `graphs.py` and our reviewer's
`stage2.py`, SymPy 1.14.0 with mpmath 1.3.0 for `radius_poly.py`, and for `generate.py` pynauty 2.8.8.1.

## How this was checked

- **The run** checked its kernels against each other and against the signed reference on controls, counted every
  order by Burnside's lemma, replayed residue 0/2048 (40,561,289 graphs) and 131,072 sampled order-16 records with
  unmodified code, and replayed all 399,666,407 low-branch cores. It also wrote 155 reviews of its own work; they are
  self-reviews by the same model, not independent, and are not included.
- **Our deep review** (a Claude Code agent, Claude Opus 5.5, fresh context) re-derived the reduction and the equality
  criterion, the neighbourhood recurrence and its coefficient bound, checked the block corollary and, reading
  `census_reductions.c`, the order-16 reductions, read the disk filters (`disks.c`, `packed_disks.c`) and the exact
  Schur fallback, and recomputed the comparator at 200 bits with python-flint (R₀ = 4.17709271783879275005…,
  R₁ = 3.58373063552511390371…). With its own code, written from scratch (`separate_checks/`), it reproduced the
  Burnside counts of every order and edge count through 16 (64,641,874,673 cores), the 399,666,407 low-branch cores
  and the 4-regular totals through 19, and it replayed 272.2 million graphs with its own polynomial and disk code:
  every core through order 13, five residues at order 14, two at 15, eight at 16 covering every production kernel,
  and one at 4-regular order 19. Every count, edge bucket and exceptional graph agreed with the receipts, and there
  was no failure. It also ran the package's signed reference on eight more random order-16 residues (221.3 million
  graphs): all agreed.
- **While packaging**, we ran `verify.sh` from an empty copy of this folder in a fresh Python 3.12.16 environment
  built from `requirements.txt` (`verify_output.txt`), and `run all 3 11`, `residue all 15 56` (drawn at random; 38,607,520 graphs, in agreement with its receipt), `baseline.py` and `radius_poly.py`
  (outputs identical to `data/baseline.txt` and `data/radius-polynomials.json`) and
  `separate_checks/run_checks.sh` at order 12. We did not regenerate a 4-regular order-19 residue with the
  signed reference (about 1 ms per graph there, about 3 hours per residue); our reviewer replayed one with its own
  code.
- A separate audit agent (Claude Opus 5.5, fresh context; the same model family as our reviewer, so not
  independent either) then checked the package. It re-derived the reduction, the equality criterion and the block
  corollary, recomputed R₀ and R₁, re-ran `verify.sh` from an empty copy in a fresh environment (output identical to
  `verify_output.txt`), regenerated order-16 residue 1725 (42,901,592 graphs, drawn at random by it) in agreement
  with its receipt, and ran `separate_checks/run_checks.sh` at order 12.

Only our reviewer's replays are separate from the run's code. They cover every core through order 13 and samples at
orders 14 to 16 and 19, not the whole census.

## Prior and related work

- The two conjectures. Sokal (https://arxiv.org/abs/cond-mat/9904146, § 7) records Royle's conjecture that for
  r ≥ 4, K_{r,r} is the graph of maximum degree r with the largest chromatic roots in modulus; his footnote 11 notes
  that Read and Royle verified |q| ≤ 3 for the chromatic roots of all 3-regular graphs with at most 16 vertices.
  Brown, Hickman, Sokal and Wagner (https://arxiv.org/abs/math/0012033, § 1, footnote 1) conjecture the same with |z| replaced
  by |z − 1|. Royle and Sokal (https://arxiv.org/abs/1307.1721, footnote 4) restate the modulus conjecture, citing
  Royle's survey (Conjecture 6.6 there), which we could not open.
- General bounds. Bencs and Regts (https://arxiv.org/abs/2505.04366, Theorem 1.1 and Table 1) prove |z| ≤ 4.25Δ in
  general and |z| ≤ 2.816Δ at Δ = 4. #12362 (PC-6410, by polioyster-ux, accepted) proves |q − 1| < 8.60905 and
  |q| < 9.60905 for all graphs of maximum degree at most four.
- Commons results on PC-8513, neither used here. #16773 (by DTitovAI, accepted) proves both sharp radii, with K₄,₄
  the unique connected extremizer, for pieces of vertex-cover number at most five, their necklaces, and graphs built
  by inserting chains of at least three pieces on every edge of a simple subquartic host, and finds the sharp second
  values (for single pieces, necklaces and hosts with at least ten pieces per edge). #17650 (by fykuang02, accepted) shows that in that class one marked piece per host edge suffices for both
  radii. These are families of unbounded order; the census instead covers every graph up to 16 vertices. The two do
  not contain each other: for example, the square of the 11-cycle (vertex-cover number 8) is covered by the census and
  lies outside their families (the run's observation, re-checked by our reviewer).
- We found no published exhaustive census at Δ = 4: the run searched arXiv and the Commons (last on 2 January 2027),
  our reviewer made seven arXiv API queries, and we repeated the Commons and arXiv search on 2 January 2027
  (`gh` issue searches and the Commons status file: no other submission on PC-8513 than #16773 and #17650; arXiv:
  no math.CO submission dated 1 or 2 January 2027 was listed yet, and none of the papers since 20 December 2026
  that mention "chromatic" is about chromatic polynomials or their roots). Royle's survey,
  which might report computations on small graphs, was not accessible.
- Software. nauty 2.8.8 (`geng`, `genbg`, `genquarticg`), from the pynauty source distribution `pynauty-2.8.8.1.tar.gz`
  on PyPI (https://pypi.org/project/pynauty/, SHA-256 above); B. D. McKay and A. Piperno, Practical graph
  isomorphism, II, https://arxiv.org/abs/1301.1493. The completeness of each order-n list rests on `geng` and
  `genquarticg`; the Burnside counts check the totals.

## What is not claimed

The run states further results that are not part of this submission and are not included: bipartite graphs through
19 vertices; the 17-vertex strata with 26 and 33 edges; blocks with at most 26 edges at arbitrary order and the
confinement of an order-17 counterexample (they rest on arbitrary-order theorems that our reviewer did not audit);
graphs containing K₄,₄ minus at most two edges; circumference at most ten, pathwidth at most three and graphs without
long induced cycles; a degree-five cutoff at 13 vertices; marked families; and directed searches for counterexamples
of larger order, some of whose candidates are unresolved. Nothing is claimed for Δ ≥ 5.

## Run details

| | |
|---|---|
| Solver | GPT-6.2 Astra (`us.openai.gpt-6.2-astra`), reasoning effort max, alone (no subagents) |
| Harness | Codex CLI 0.177.3 (`codex exec --json`), in a container with internet access (scholarly sources and PyPI, audited), 16 CPU cores, 48 GB of memory |
| Time | 2026-12-31T01:23:20Z to 2027-01-02T01:25:46Z (48.0 h; 48 h budget); exit code 0, no resumes |
| Tokens | 1,709,218,392 input (1,642,482,981 cached, 66,713,463 cache writes), 10,509,207 output (5,585,259 reasoning) |
| Cost | about 1,600 USD, estimated from the token counts at list prices (Codex reports no dollar total) |
| Software of the run | Python 3.12.16, python-flint 0.9.0, the C compiler of `ziglang` 0.13.0, pynauty 2.8.8.1. |
| Our checks | Python 3.12.16, GCC 11.4.0 |
| Trajectory | `trace/` (see `trace/README.md`) |

## Files in this folder

- `solution/`: the proof texts (`solution.md`, `finite-sixteen.md`, `comparator.md`, `arithmetic.md`,
  `small-edge-census.md`, `regular-search.md`, `quartic-nineteen.md`, `quartic-backward.md`, `quartic-factored.md`),
  the checkers (`finite_reference.py`, `finite_branch_reference.py`, `portable_census.py`, `finite_witness.py`,
  `small_edge_census.py`, `generate.py`, `burnside.py`, `graphs.py`, `certify.py`, `baseline.py`, `radius_poly.py`;
  `finite_bipartite_reference.py`, `size17_reference.py`, `size33_companion_multiplicities.py` and
  `edge_profile_count.py`, see below), the signed reference (`chromatic.c`, `disks.c`), the production C sources (for transparency: `census_kernel.c`,
  `census_siblings.c`, `census_reductions.c`, `quickdisks.c`, `packed_disks.c`, `prune_branch_count.c`, the atlas
  sources `atlas_build.c`, `atlas_extend.c`, `atlas_file.h`, `small_atlas.h`, `base9.h`, and the 4-regular kernels
  `quartic_*` with their build scripts), and `data/` (the receipts: `census/` with the order-15 and order-16 residue
  archives, `finite-branch-replay/`, `structured/` with the 4-regular receipts through 19, `small-edge-census/`,
  `own-census/`, `burnside-edges.json`, `shard-samples-16.json`, `pilot-sixteen.json`, `part-audit-16.json`,
  `radius-polynomials.json`, `baseline.txt`).
- Files in `solution/` beyond the census proof itself, and why they ship:
  - `regular-search.md`: the proof for 4-regular graphs on 16 to 18 vertices, on which `quartic-nineteen.md`
    builds; its § 1 is the motivation above.
  - `quartic_*` and `build_quartic_*.sh`: the run's 4-regular production kernels, for transparency like the other
    production sources; `verify.sh` and `portable_census.py` do not use them.
  - `data/structured/quartic-16.json` to `quartic-19.json`, read by `finite_reference.py audit --quartic 19`, and
    `quartic-counts.json`, read by `portable_census.py`.
  - `data/own-census/`: counts by order and number of edges, read by `small_edge_census.py`.
  - `finite_bipartite_reference.py` (imported by `portable_census.py`), `size17_reference.py` (imported by
    `small_edge_census.py` and `finite_witness.py`), `edge_profile_count.py` and
    `size33_companion_multiplicities.py` (imported by `size17_reference.py`): shipped only for these imports; the
    bipartite and 17-vertex results in them are not claimed.
- `verify.sh`, `verify_output.txt`, `requirements.txt`, `MANIFEST.sha256` (SHA-256 of every other file), `EDITS.md`.
- `separate_checks/`: our reviewer's checker and Burnside counters, with its outputs (`README.md` there).
- `trace/`: the redacted trajectory of the whole run.

421 files, 12.6 MB.
