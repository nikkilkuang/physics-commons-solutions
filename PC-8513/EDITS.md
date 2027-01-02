# Edits to the run's files (written for this submission)

Every file of this folder that comes from the run is byte-identical to the run's copy, except the nine texts below. In those, a note was added after the first heading, links to files that are not in this folder were marked " [not included]", the numbered editorial edits were made, and the word replacements listed at the end were made. Removed passages of more than 260 characters are identified by their beginning, length and SHA-256; their full text is in the run's archive.

Files from the run: `solution/` (texts, code and data) and the production C sources. New files, written for this submission: `README.md`, `EDITS.md`, `MANIFEST.sha256`, `verify.sh`, `verify_output.txt`, `requirements.txt`, `separate_checks/README.md`, `separate_checks/run_checks.sh`. `separate_checks/` holds our reviewer's code and outputs, unchanged except for the three path lines of `compare.py` (now arguments) and the first comment line of `chk.c` ("Separate" for the reviewer's "Independent"). The run's code files are unchanged, so a few of their comments still call the run's own second methods "independent". `trace/` is described in `trace/README.md`.

## Numbered edits

1. `solution/solution.md` (a side result (bipartite graphs through 19 vertices) that is not part of this submission).

   Old: For bipartite graphs the same comparisons and equality criterion hold through **nineteen vertices**. The nine-by-ten census covers 4,607,125,695 distinguished-shore core classes and identifies 1,372 biclique-component cases. [Proof and reproduction]\(bipartite- … [329 characters, sha256 24c89de0adc86550…]

   New: *[Omitted for this submission: a paragraph on bipartite graphs through nineteen vertices. It is not part of the claim.]*

2. `solution/solution.md` (link to a self-review by the run's own model, not included).

   Old:  · [Written review]\(../reviews/139-quartic-nineteen.md)

   New: (nothing; the text is deleted)

3. `solution/solution.md` (a side result (17 vertices, 33 edges) that is not part of this submission).

   Old: For seventeen vertices and exactly **33 edges** the complete census contains 3,646,733,213 simple subquartic graphs. Precisely 154 have a biclique component. A reversible construction from deficient and quartic parents checks all 3,719,668,594 marked presentat … [373 characters, sha256 373a5ec0873e0849…]

   New: *[Omitted for this submission: a paragraph on the seventeen-vertex, 33-edge stratum. It is not part of the claim.]*

4. `solution/solution.md` (side results (blocks with at most 26 edges, the 17-vertex 26-edge stratum) that are not part of this submission).

   Old: The comparison and equality criterion also hold at arbitrary order when every block of the simplification has at most **26 edges**. The additional seventeen-vertex, 26-edge census has **35,994,401,325** minimum-degree-two classes, with exactly 25 biclique-comp … [630 characters, sha256 dea7555271038121…]

   New: *[Omitted for this submission: a paragraph on blocks with at most 26 edges at arbitrary order and on the seventeen-vertex, 26-edge stratum. It is not part of the claim.]*

5. `solution/solution.md` (link to a self-review by the run's own model, not included).

   Old:  · [Separate written review]\(../reviews/86-finite-16.md)

   New: (nothing; the text is deleted)

6. `solution/solution.md` (link to a self-review by the run's own model, not included).

   Old:  · [Written review]\(../reviews/24-order14-winding.md)

   New: (nothing; the text is deleted)

7. `solution/solution.md` (link to a self-review by the run's own model, not included).

   Old:  · [Written review]\(../reviews/152-individual-small-nine.md)

   New: (nothing; the text is deleted)

8. `solution/solution.md` (side results and unresolved searches that are not part of this submission).

   Old: ## Scope beyond the census ⏎  ⏎ The unrestricted questions at maximum degree four remain open. The documented searches found no certified counterexample. A separate search that identifies paired terminals produced 896 distinct candidates. Of these, 849 passed both … [1925 characters, sha256 880f9273badab3e5…]

   New: ## Scope beyond the census ⏎  ⏎ The unrestricted questions at maximum degree four remain open. *[The rest of this section is omitted for this submission: it reports the run's directed searches for counterexamples of larger order, some of them unresolved, and comparisons for further classes of graphs (no long induced cycles, circumference at most ten, pathwidth at most three). None of it is claimed her … [404 characters, sha256 bde65f5ffab151ba…]

9. `solution/finite-sixteen.md` (the run linked a self-review by its own model as the proof through order fifteen; the sentence now points to the proof).

   Old: The previously reviewed census applies to every proper induced subgraph needed below. [Proof through order fifteen]\(../reviews/16-finite-15.md) · [Core data]\(data/census/)

   New: The census through order fifteen ([solution.md]\(solution.md), its table and proof) applies to every proper induced subgraph needed below. [Core data]\(data/census/)

10. `solution/finite-sixteen.md` (link to a self-review by the run's own model, not included).

   Old:  · [Common-parent review]\(../reviews/38-census-siblings.md)

   New: (nothing; the text is deleted)

11. `solution/finite-sixteen.md` (commands that used the run's workspace and scripts that are not in this folder).

   Old: ## Reproduction ⏎  ⏎ The following commands use the signed polynomials, exception records, raw residues and restricted replay supplied in `solution/data`. Run them from the workspace root in Bash with Python 3.12, NumPy, SymPy, python-flint and pynauty. The first … [5260 characters, sha256 47126b10aca4f434…]

   New: ## Reproduction ⏎  ⏎ *[Edited for this submission. The run's commands in this section used its workspace: a compiler wrapper (`work/bin/cc`) and scripts that are not in this folder (`audit.py`, `audit_sixteen.py`, `census.py`, `finite_branch_replay.py`, `audit_shard_samples.py`, `class_polynomial.c`, `angle_disks.c`). They are replaced by the commands in [../README.md]\(../README.md) and by `../verify. … [1510 characters, sha256 af58e43b0015c4fd…]

12. `solution/arithmetic.md` (the branch-vertex theorem is an arbitrary-order side result of the run ("reviewed" meant reviewed by its own model); the finite proof uses the complete replay instead).

   Old: The last reduction sends graphs with at most nine vertices of degree at least three to the reviewed branch-vertex theorem.

   New: The last reduction sends graphs with at most nine vertices of degree at least three to the branch-vertex theorem of the run. *[Edited for this submission: that theorem is not part of this submission; the finite proof covers these cores instead by the complete replay of all 399,666,407 of them in [finite-sixteen.md]\(finite-sixteen.md).]*

13. `solution/arithmetic.md` (link into the run's workspace, which is not included).

   Old:  · [Control counts]\(../work/census-siblings-controls.txt)

   New: (nothing; the text is deleted)

14. `solution/arithmetic.md` (a side result (degree five, 13 vertices) that is not part of this submission).

   Old: ### Degree-five graphs on thirteen vertices with the same generator parent ⏎  ⏎ A simple graph on thirteen vertices of maximum degree five has at most 32 edges. The positive vertex recurrence above applies at a vertex of any degree. All monomial coefficient accumu … [2223 characters, sha256 a773dcb5b76c3f7e…]

   New: *[Omitted for this submission: a section on degree-five graphs on thirteen vertices. It is not part of the claim.]*

15. `solution/quartic-nineteen.md` (the run's guide also covers side results and is not included; README.md has the commands).

   Old: The portable guide gives the stand-alone build and regeneration with only Python and a C compiler. [Portable guide]\(../finite-review-guide.md)

   New: The stand-alone build and regeneration with only Python and a C compiler are in [../README.md]\(../README.md) *(edited for this submission: the run's guide is not included)*.

16. `solution/regular-search.md` (link into the run's workspace, which is not included).

   Old:  · [Generator handoff]\(../work/quartic_top_handoff.py)

   New: (nothing; the text is deleted)

17. `solution/regular-search.md` (the order-18 archive is not included; its 432 records are byte-identical members of the through-19 archive).

   Old: [Archived residues]\(data/structured/quartic-residues-through-18.zip)

   New: [Archived residues]\(data/structured/quartic-residues-through-19.zip) *(edited for this submission: this archive also holds the 432 residue records of orders 16 to 18, byte-identical to those of the run's order-18 archive, which is not included)*

18. `solution/regular-search.md` (link to a self-review by the run's own model, not included).

   Old:  · [Written review]\(../reviews/139-quartic-nineteen.md)

   New: (nothing; the text is deleted)

## Links marked [not included]

- `solution/solution.md`: `independent.md`, `angle-audit.md`
- `solution/finite-sixteen.md`: `audit_sixteen.py`, `finite_branch_replay.py`, `audit_shard_samples.py`
- `solution/comparator.md`: none
- `solution/arithmetic.md`: `verify_census_reductions.py`, `reduced_census.py`, `check_census_siblings.py`, `quartic_top.c`, `check_quartic_top.py`, `data/quartic-top-controls.json`, `check_quartic_frontier.py`, `check_quartic_projection.c`, `data/quartic-frontier-controls.json`, `check_quartic_dormant.cpp`, `check_quartic_falling.py`
- `solution/small-edge-census.md`: none
- `solution/quartic-nineteen.md`: `audit_quartic_nineteen_samples.py`, `data/quartic-19-shard-samples.json`, `audit_quartic.py`, `data/structured/quartic-whole-replays/order19-r497-wide.json`, `portable_quartic_control.py`
- `solution/quartic-backward.md`: `data/quartic-vector-controls.json`, `data/quartic-lift-controls.json`
- `solution/quartic-factored.md`: `check_quartic_factored_disks.py`
- `solution/regular-search.md`: `regular_wires.py`, `audit_quartic.py`, `audit_quartic.py`, `data/quartic-top-controls.json`, `data/quartic-frontier-controls.json`

## Header note (added to each of the nine texts, after the first heading)

> **Note added for this submission.** This is the run's text, with the editorial edits listed in `../EDITS.md`. Links to files that are not in this folder are marked [not included]. Scripts named in the text without a link (for example `audit.py` or `census.py`) and shell commands that use the run's workspace (`work/…`, `work/bin/cc`) refer to the run's working directory and are not included either. The commands that run from this folder are in `../README.md` and `../verify.sh`. Bracketed words such as [separately written] replace the run's "independent" or "independently" where it described a check written by the same model (listed in `../EDITS.md`).

## Word replacements

Where the run called one of its own checks "independent" or "independently" (a second method written by the same model in the same run), the word is replaced by a bracketed "separately written", "separately", "separately from" or, for results, "separately computed"; one link to a renamed heading follows. Mathematical uses (independent sets, color classes, subsets) are unchanged.

- `solution/arithmetic.md`: "the full independently generated class" → "the full [separately] generated class"
- `solution/arithmetic.md`: "independent frontier polynomials" → "[separately computed] frontier polynomials"
- `solution/arithmetic.md`: "168 independent frontier checks" → "168 [separately written] frontier checks"
- `solution/arithmetic.md`: "The Python replay independently finds" → "The Python replay [separately] finds"
- `solution/arithmetic.md`: "The independent frontier-color and exact Schur checks" → "The [separately written] frontier-color and exact Schur checks"
- `solution/arithmetic.md`: "Independently, the small-table checker" → "[Separately], the small-table checker"
- `solution/comparator.md`: "computes all roots independently with Arb" → "computes all roots [separately] with Arb"
- `solution/comparator.md`: "As an independent check the script" → "As a [separately written] check the script"
- `solution/finite-sixteen.md`: "An independent Burnside average" → "A [separately written] Burnside average"
- `solution/finite-sixteen.md`: "the independent eight-vertex generator" → "the [separately written] eight-vertex generator"
- `solution/finite-sixteen.md`: "Independently, the whole graph's polynomial" → "[Separately], the whole graph's polynomial"
- `solution/finite-sixteen.md`: "## Independent finite replay of the branch-vertex shortcut" → "## [Separately written] finite replay of the branch-vertex shortcut"
- `solution/finite-sixteen.md`: "filtered independently by degree" → "filtered [separately] by degree"
- `solution/finite-sixteen.md`: "[Independent finite replay]\(finite_branch_replay.py)" → "[[Separately written] finite replay]\(finite_branch_replay.py)"
- `solution/quartic-nineteen.md`: "The independent Burnside recurrence" → "The [separately written] Burnside recurrence"
- `solution/quartic-nineteen.md`: "(solution.md#independent-enumeration-checks)" → "(solution.md#separately-written-enumeration-checks)"
- `solution/quartic-nineteen.md`: "for every graph, independently of the three production kernels" → "for every graph, [separately from] the three production kernels"
- `solution/regular-search.md`: "sum to the independent Burnside average" → "sum to the [separately computed] Burnside average"
- `solution/small-edge-census.md`: "## Independent edge addition" → "## [Separately written] edge addition"
- `solution/small-edge-census.md`: "Independent receipts from the minimum-degree" → "[Separately computed] receipts from the minimum-degree"
- `solution/small-edge-census.md`: "[Independent order and edge counts]\(data/own-census/)" → "[[Separately computed] order and edge counts]\(data/own-census/)"
- `solution/solution.md`: "An independent calculation in transfer.py" → "A [separately written] calculation in transfer.py"
- `solution/solution.md`: "regenerate the same table independently of the path optimization" → "regenerate the same table [separately from] the path optimization"
- `solution/solution.md`: "recurrence independently reproduces" → "recurrence [separately] reproduces"
- `solution/solution.md`: "### Independent enumeration checks" → "### [Separately written] enumeration checks"
- `solution/solution.md`: "generate.py independently builds" → "generate.py [separately] builds"
