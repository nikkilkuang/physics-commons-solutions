# Simple quartic graphs through nineteen vertices

> **Note added for this submission.** This is the run's text, with the editorial edits listed in `../EDITS.md`. Links to files that are not in this folder are marked [not included]. Scripts named in the text without a link (for example `audit.py` or `census.py`) and shell commands that use the run's workspace (`work/…`, `work/bin/cc`) refer to the run's working directory and are not included either. The commands that run from this folder are in `../README.md` and `../verify.sh`. Bracketed words such as [separately written] replace the run's "independent" or "independently" where it described a check written by the same model (listed in `../EDITS.md`).

For every nonempty simple 4-regular graph $G$ through nineteen vertices, the two largest distances of chromatic roots from $0$ and $1$ are bounded by the corresponding distances for $K_{4,4}$. Equality at either center holds exactly when $G$ has a $K_{4,4}$ component. Without such a component every root satisfies $|q|<25/6$ and $|q-1|<25/7$. The previous regular comparison covers orders through eighteen. [Earlier cutoff](regular-search.md) · [Exact comparator](comparator.md)

A simple 4-regular graph on nineteen vertices has exactly 38 edges. Enumerate all its isomorphism classes using `genquarticg -g 19 i/1024` for every residue $0\le i<1024$. Disconnected graphs are included. All graph6 records have 31 bytes including their newline. Each residue records its count, edge histogram, polynomial checker, number of calls to the final comparison and the adjacency and coefficient vector of each exception to the strict rational disks. The [separately written] Burnside recurrence sets all lower and upper degree bounds to four and averages the number of invariant edge-orbit selections over the symmetric group. It gives 11,946,592,242 classes. Agreement of the total checks the generator output. Completeness of the residue partition also uses the documented generator. [Burnside recurrence](solution.md#separately-written-enumeration-checks) · [Archived incidence bound and generator](regular-search.md)

The 1,024 archived residue reports account for 11,946,592,242 ordinary graphs at nineteen vertices. They store all 266 final referrals with their full adjacencies and polynomials. Each referred graph consists of a biclique and an eleven-vertex remainder. The three implementations contributed the following counts. Each generator residue used one implementation.

| Coefficient calculation and disk filter | Residues | Graphs | Final referrals |
|---|---:|---:|---:|
| Forward count of color classes | 7 | 83,878,454 | 0 |
| Backward named-color transfer | 21 | 247,334,554 | 0 |
| Backward transfer with separate partition and transition caches | 996 | 11,615,379,234 | 266 |
| Total | 1,024 | 11,946,592,242 | 266 |

[Archive](data/structured/quartic-residues-through-19.zip) · [Merged output](data/structured/quartic-19.json)

## Arithmetic on each graph

All three production kernels recover the full signed integer polynomial. The general reference eliminates one vertex and groups equal colors on independent subsets of its neighbors. The earliest production checker counts proper partitions into independent color classes as it exposes each vertex. Multiplying the count with $k$ classes by the falling factorial $(q)_k$ restores the names of those classes. [Forward counting and integer bounds](arithmetic.md#counting-proper-color-partitions-at-quartic-order-nineteen) 

The two backward coloring transfers prescribe distinct names for the classes of a proper partition of the frontier. At a backward step the new vertex either receives an allowed retained color or one of $q-d$ colors producing the same new class, where $d$ is the size of the union of the retained and forbidden color sets. The implementation falls back to ordinary elimination when its preferred frontier width is exceeded. The fastest kernel caches admissible partitions and their transition maps separately, comparing full keys.

Let $M=2^{32}$. The coefficient of $q^{19-j}$ has absolute value at most $\binom{38}{j}$, with $\binom{38}{19}=35,345,263,800<9M$. For residue-based transfers the high digits of the coefficients are in $\{0,\ldots,8\}$. Counts at three and four integer colors give exact evaluations because a spanning forest with at most three components has at most $4^3 3^{16}<M$ four-colorings. The two evaluations identify the successive high digits modulo three and four, and hence uniquely in this nine-element range. The other kernels can retain the full-width coefficients directly. The scalar and packed disk tests use integer enclosures. Every polynomial for which strict containment remains undecided goes to the exact comparison. [Polynomial reconstruction](quartic-backward.md) · [Packed bounds](quartic-factored.md) · [Strict Schur test](solution.md)

A supplementary replay built the quartic generator separately and checked two segments in every generator residue. The second segment in residue $i$ starts at $1536+((8513+104729i)\bmod 7937)$. The two streams agreed exactly. Signed elimination and independent-set color partitions agreed with each other and with all three production kernels on the full coefficient vectors of the 8,192 sampled graphs. A separate rational quadrant calculation supplied all 16,384 center-specific certificates. The full generator run supplies the class coverage. [Two-segment replay](audit_quartic_nineteen_samples.py) [not included] · [Per-residue digests](data/quartic-19-shard-samples.json) [not included]

## Companion and equality audit

A graph with a $K_{4,4}$ component has as remainder a simple quartic graph on eleven vertices, and every such remainder occurs in this way. There are 266 such remainders. The archive audit decodes each exceptional 19-vertex adjacency, checks quartic degrees, identifies and removes the complete bipartite component, and compares the full set of eleven-vertex remainder certificates with a separate `geng -qd4D4 11` enumeration and Burnside count. It calculates each entire exceptional polynomial both by vertex elimination and by a separate color-frontier algorithm. The product with the remainder agrees exactly. After division by the full biclique polynomial to its entire multiplicity the two integer Schur tests place all remaining roots in the open rational disks. The stored comparison is checked at both centers. [Archive auditor](audit_quartic.py) [not included] · [Reference comparator](comparator.md)

The source-only regeneration can use a single ordinary signed coefficient kernel for every graph, [separately from] the three production kernels. Build nauty as in the previous cutoff and the signed library as below. The first two commands recompute the inventories and all exceptional polynomials from the supplied records. For unflagged graphs these short audits use the original disk decisions. The final command regenerates the 19-vertex graph stream into a fresh directory using signed vertex elimination on every graph. The stand-alone build and regeneration with only Python and a C compiler are in [../README.md](../README.md) *(edited for this submission: the run's guide is not included)*.

~~~sh
export OPENBLAS_NUM_THREADS=1
python solution/audit_quartic.py 19 --archive solution/data/structured/quartic-residues-through-19.zip
python -S solution/finite_reference.py audit --quartic 19
work/bin/cc -O3 -std=c11 -fPIC -shared solution/chromatic.c solution/disks.c -o work/quartic-reference-reproduction.so
python solution/quartic.py 19 19 --parts 1024 --workers 8 --library work/quartic-reference-reproduction.so --checkpoint work/quartic-nineteen-signed --out work/quartic-nineteen-signed-aggregate
~~~

As an additional whole-residue check, the wide backward coloring recursion regenerated all **9,547,506** ordinary graphs at residue 497 of 1,024. Every input had its full polynomial computed. The edge histogram and the exact coefficient vector of the single biclique-component case match the original residue. The report preserves the ordered graph6 digest. A replay of the signed neighborhood kernel on the same full residue has its own completion status. [Whole-residue receipt](data/structured/quartic-whole-replays/order19-r497-wide.json) [not included] · [Portable checker](portable_quartic_control.py) [not included]
