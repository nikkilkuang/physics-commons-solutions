# Ordinary adjacency and polynomial certificates through 9 vertices

> **Note added for this submission.** This is the run's text, with the editorial edits listed in `../EDITS.md`. Links to files that are not in this folder are marked [not included]. Scripts named in the text without a link (for example `audit.py` or `census.py`) and shell commands that use the run's workspace (`work/…`, `work/bin/cc`) refer to the run's working directory and are not included either. The commands that run from this folder are in `../README.md` and `../verify.sh`. Bracketed words such as [separately written] replace the run's "independent" or "independently" where it described a check written by the same model (listed in `../EDITS.md`).

For every simple graph of maximum degree at most four on one through 9 vertices, the archive contains an ordinary graph6 adjacency and its complete signed chromatic coefficient vector in ascending degree. It includes every isolate and leaf. The 18,745 individual graphs satisfy the two comparisons and equality criterion of the [degree-four theorem](solution.md). The checker reconstructs both strict integer disk tests from the stored coefficients for every graph without a biclique component.

| Vertices | Graphs | Biclique-component graphs |
|---:|---:|---:|
| 1 | 1 | 0 |
| 2 | 2 | 0 |
| 3 | 4 | 0 |
| 4 | 11 | 0 |
| 5 | 34 | 0 |
| 6 | 122 | 0 |
| 7 | 510 | 0 |
| 8 | 2,590 | 1 |
| 9 | 15,471 | 1 |

## [Separately written] edge addition

At each fixed order start with the edgeless graph. To obtain the next edge count, add a nonedge between any two vertices whose current degrees are below four. Deleting one edge from any target of positive size preserves the degree constraint. Induction therefore produces its isomorphism class. This generator uses no graph library.

Starting from one cell of vertices, color-refine the ordered partition by the counts of neighbors in each ordered cell. Split each cell in lexicographically ordered signature groups. These steps commute with isomorphism. After stabilizing, select a smallest nonsingleton cell, breaking ties by cell order. Branch on each choice of a vertex to individualize first within it. If two candidates have identical adjacency outside the pair of candidates, their transposition is a graph automorphism preserving all the current cells, so one branch suffices. When every cell is a singleton, relabel all adjacency rows by their cell order. Take the lexicographically least tuple of complete rows among leaves. Isomorphic graphs give the same tuple, and equal tuples give an explicit relabeling between their original graphs. Keeping one copy of each resulting tuple at a fixed edge count thus enumerates the class exactly. [Separately computed] receipts from the minimum-degree vertex-addition generator agree at every order and every edge count.

## Polynomial and disk proof

The signed neighborhood recurrence and the independent-set partition recurrence in the [finite proof](solution.md) evaluate the polynomial on every ordinary adjacency. The latter factors disconnected inputs into their components and uses the separately verified polynomial for a physical biclique component. The signed recurrence computes the full polynomial from the adjacency in that case as well. The two complete vectors agree on every graph. The integer Schur tests certify strict containment at both rational radii for each graph without a biclique component. After a saturated biclique is identified, the remaining polynomial satisfies both strict tests and the comparator supplies the extremal conjugate roots. A separate pass reads each archived row, checks its canonical labeling and uniqueness, reconstructs the full polynomial both ways, compares both disks, and reconciles the counts and all exceptional coefficient vectors with the vertex-addition receipts.

[Edge addition and row checker](small_edge_census.py) · [Individual records](data/small-edge-census/) · [Vertex addition](generate.py) · [[Separately computed] order and edge counts](data/own-census/)

## Reproduction

The following commands use Python 3.12 and its standard library.

~~~sh
python -S solution/small_edge_census.py 1 2 3 4 5 6 7 8 9 --audit --out solution/data/small-edge-census
python -S solution/small_edge_census.py 1 2 3 4 5 6 7 8 9 --out work/small-edge-regeneration
~~~
