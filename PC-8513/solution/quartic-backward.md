# Checking an order-nineteen chromatic polynomial in 32-bit arithmetic

> **Note added for this submission.** This is the run's text, with the editorial edits listed in `../EDITS.md`. Links to files that are not in this folder are marked [not included]. Scripts named in the text without a link (for example `audit.py` or `census.py`) and shell commands that use the run's workspace (`work/…`, `work/bin/cc`) refer to the run's working directory and are not included either. The commands that run from this folder are in `../README.md` and `../verify.sh`. Bracketed words such as [separately written] replace the run's "independent" or "independently" where it described a check written by the same model (listed in `../EDITS.md`).

The order-nineteen quartic search requires both disk tests on the ordinary signed chromatic polynomial of every generated graph. The backward coloring transfer computes the coefficient vector modulo $M=2^{32}$. Two small integer evaluations determine its exact lift. The argument below applies to a single input. The completion of an entire order requires a separate generator and exception audit.

## Conditional colorings

Fix an ordering of the vertices. After visiting $i$ vertices retain the already visited vertices that have a neighbor among those still unvisited. A state is a partition of this frontier into color classes, with adjacent vertices in different classes. Prescribe distinct named colors for its classes. Let $F_i(q)$ count extensions to the remaining vertices, including every edge among them or from them to a prescribed frontier vertex. The count for large positive integers $q$ depends only on the partition, by relabeling colors. The last frontier is empty, with $F_n=1$.

Let $v$ be the next vertex, $B$ the set of frontier colors forbidden by its earlier neighbors, and $S$ the colors still present on older vertices in the next frontier. If $v$ has no later neighbor, its color can be forgotten immediately. In this case $F_i=(q-|B|)F_{i+1}^{0}$, with superscript 0 indicating the projection to the surviving older vertices. Otherwise put $d=|B\cup S|$. Coloring $v$ with any color outside this union gives the same next partition, denoted by $*$. Each surviving color $a\in S\setminus B$ gives its own successor labeled $a$. A color carried solely by forgotten vertices belongs to the first group whenever it is allowed. Therefore

\[
 F_i(q)=(q-d)F_{i+1}^{*}(q)+\sum_{a\in S\setminus B} F_{i+1}^{a}(q).
\]

All successors are proper because $B$ includes every earlier neighbor color of $v$. These identities extend polynomially and prove by induction that the rows are monic of degree $n-i$. The initial empty-frontier polynomial is $P_G$. For $H_i(x)=(-1)^{n-i}F_i(-x)$ the last recurrence becomes $(x+d)H_{i+1}^{*}-\sum_a H_{i+1}^a$. The immediate-forgetting case becomes $(x+|B|)H_{i+1}^{0}$. Ring operations give the coefficients of these polynomials modulo $M$ even if intermediary subtractions wrap around.

The program ranks frontier patterns in restricted-growth order. Its transition cache compares the full key containing the internal frontier edges, width, surviving positions, neighbor positions and whether $v$ stays active. Its vector implementation shifts by one coefficient using a permanent zero preceding each row. It retains the entries through the required degree and explicitly sets the next leading coefficient to 1. Above-degree scratch lanes cannot feed into a lower coefficient. A heuristic chooses the order. Each graph with a chosen width above eight or outside the supported lifting range goes to the signed vertex-elimination routine. [Order and rank maps](quartic_frontier.c) · [Backward transfer](quartic_backward.hpp) · [Fallback](chromatic.c)

## Recovering the integer coefficients

Write $P_G(q)=\sum_{i=0}^{19}s_i a_i q^i$ with $s_i=(-1)^{19-i}$. For a simple graph with $m$ edges, $0\le a_i\le\binom{m}{19-i}$, where a binomial coefficient outside range is zero. This follows by deletion–contraction. In the polynomial $(-1)^n P_G(-x)$ both terms have positive sign, and the contracted, simplified graph has at most $m-1$ edges and one fewer vertex. Pascal's identity gives the upper bound from the edgeless base case. For $m\le34$ the largest bound is $\binom{34}{17}=2,333,606,220<M$, so the residues already give the magnitudes.

A simple 4-regular graph of order nineteen has $m=38$ and at most three components, each of order at least five. A spanning forest gives $0\le P_G(q)\le q^b(q-1)^{19-b}$ at positive integer $q$, where $b$ is the component count. The coloring count at 4 is at most $4^3 3^{16}=2,754,990,144<M$, and that at 3 is no greater. Thus the low unsigned 32 bits of the signed polynomial evaluation provide the **exact** coloring counts at 3 and 4. The implementation checks the forest bound from the actual component count for its denser nonregular control inputs.

Let $u_i\in[0,M)$ be the output residues. Since $\binom{38}{19}=35,345,263,800<9M$, write $a_i=u_i+Mt_i$ with $0\le t_i\le8$. For $h=3,4$ initialize

\[
 T_h=\frac{P_G(h)-\sum_i s_i u_i h^i}{M}=\sum_i s_i t_i h^i.
\]

At stage $i$ the invariant is $T_h=\sum_{j\ge i}s_jt_j h^{j-i}$. Hence $s_i t_i\equiv T_3\pmod3$ and $s_i t_i\equiv T_4\pmod4$. Coprimality determines $t_i$ uniquely in $0,\ldots,11$, a range containing every possible digit. Replace $T_h$ by $(T_h-s_it_i)/h$ and continue. If both remainders are zero at a stage, zero is the unique current digit, and the same update leaves both zero. The final remainders must vanish. Signed 128-bit arithmetic suffices since each unsigned residue is below $2^{32}$ and $\sum_{i=0}^{19}4^i<4^{20}$, while each lifted coefficient fits in signed 64 bits. The output can now use the previously reviewed integer disk tests at both centers. [Lifting code](quartic_magnitude_lift.hpp) · [Disk calculation](arithmetic.md)

## Reproduction

Run from the workspace root with the nauty generators `genquarticg` and `geng` in `work/bin`. The control uses the previously documented signed and falling-factorial reference builds. Build the three new variants sequentially because the build script shares two object-file names.

~~~sh
CC=work/bin/cc sh solution/build_quartic_backward.sh 19 bags
CC=work/bin/cc sh solution/build_quartic_backward.sh 19 backward
CC=work/bin/cc sh solution/build_quartic_backward.sh 19 vector
OPENBLAS_NUM_THREADS=1 python solution/check_quartic_backward.py --full
OPENBLAS_NUM_THREADS=1 python solution/check_quartic_backward.py --full --path-kernel quartic-vector-19.so --output solution/data/quartic-vector-controls.json
~~~

The vector transfer agreed with the small-bag transfer, the falling-factorial program and the signed neighborhood recurrence on 32 records in each of the generator's 1,024 residues. A Python coloring frontier checked 48 of these polynomials. Additional controls cover all 266 possible eleven-vertex quartic companions of a biclique. Both integer disk tests on each companion passed. Among 270 constructed graphs the vector kernel used the signed fallback on 269 at width cap zero, on one at cap six, and on none at cap eight. A separate lift test performs 94 trials on 66 distinct bounded polynomial vectors. It covers all nine possible missing digits. In 47 trials both palette counts are nonzero. These synthetic vectors exercise the integer reconstruction and need not be graph polynomials. [Vector controls](data/quartic-vector-controls.json) [not included] · [Digit controls](data/quartic-lift-controls.json) [not included]

~~~sh
OPENBLAS_NUM_THREADS=1 python solution/check_quartic_lift.py
~~~
