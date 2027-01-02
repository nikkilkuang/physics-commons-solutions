# Exact arithmetic for the larger census

> **Note added for this submission.** This is the run's text, with the editorial edits listed in `../EDITS.md`. Links to files that are not in this folder are marked [not included]. Scripts named in the text without a link (for example `audit.py` or `census.py`) and shell commands that use the run's workspace (`work/…`, `work/bin/cc`) refer to the run's working directory and are not included either. The commands that run from this folder are in `../README.md` and `../verify.sh`. Bracketed words such as [separately written] replace the run's "independent" or "independently" where it described a check written by the same model (listed in `../EDITS.md`).

The original checker in `chromatic.c` and `disks.c` produced the finite certificate through 14 vertices. The larger search also uses the specialization in `census_kernel.c` and `quickdisks.c`. It admits simple graphs with at most 16 vertices and 32 edges.

## Polynomial coefficients

Put $R_H(x)=(-1)^{|V(H)|}P_H(-x)$. For a vertex $v$ of degree $d$, the neighborhood recurrence in the main proof becomes

$$
R_H=(x+d)R_{H-v}+
\sum_{\substack{S\subseteq N(v),\ |S|\ge2\\ S\ \mathrm{independent}}}R_{(H-v)/S}.
$$

The quotient has $|V(H)|-|S|$ vertices, so both signs in each summand cancel. The initial polynomial is 1. Each summand has nonnegative integer coefficients.

For any simple graph with $n$ vertices and $m$ edges, the coefficient of $x^{n-j}$ in $R_H$ is at most $\binom{m}{j}$. To prove this, delete and contract an edge. The chromatic recurrence gives $R_H=R_{H-e}+R_{H/e}$. The two terms contributing to the stated coefficient have indices $j$ and $j-1$ relative to their leading degrees. Each minor has at most $m-1$ edges after suppressing parallel edges. Induction from the edgeless graph and Pascal's identity give the bound. Every minor in the neighborhood recurrence has at most the input edge count. The largest permitted bound is $\binom{32}{16}=601080390<2^{30}$. It bounds partial sums in the positive recurrence as well. The specialized kernel uses 32-bit unsigned coefficients and restores the signs when returning the polynomial. It also checks the leading coefficient and the edge coefficient of each input. Small memo entries are keyed by the full ordered adjacency on the active vertices. A hash collision can evict an entry.

When built with `-DCHROM_FOLD`, the kernel evaluates a chain of degree-two vertices together. On a path of length $l$, the extension counts for a fixed equal and a fixed distinct pair of endpoint colors are

$$
A_l=\frac{(q-1)^l+(q-1)(-1)^l}{q},\qquad
B_l=\frac{(q-1)^l-(-1)^l}{q}.
$$

The $q$-by-$q$ matrix with off-diagonal 1 and diagonal 0 has eigenvalue $q-1$ on constants and $-1$ on their complement. Its $l$th power gives the displayed fixed-color entries for positive integral $q$. Polynomial identity gives all $q$.

Delete the $l-1$ internal vertices to obtain $J$. For distinct endpoint vertices $u,v$, the polynomial is $B_l P_J+(-1)^l P_{J/uv}$, with the second term zero if $uv$ is an edge. In the $R$ convention the multipliers are $((x+1)^l-1)/x$ and 1. When both ends are the same surviving vertex, the multiplier is $((x+1)^l-(x+1))/x$. A whole cycle component has multiplier $(x+1)^l-(x+1)$. All coefficients of these multipliers are nonnegative. Traversing a maximal chain stops at two branch endpoints, which may coincide, or returns to the starting degree-two vertex in a pure cycle. This proves the three code branches. The original recurrence also applies to every input.

## One-sided inner-disk filter

The filter removes exact integer roots among 0, 1, 2, 3 and 4. All five satisfy the two strict rational tests of the main proof. The common sufficient condition $|q-1|<19/6$ yields $|q|<1+19/6=25/6$ and $|q-1|<25/7$. If the filter cannot prove this condition it invokes `disks.c`.

Translate the residual polynomial at 1 and scale coefficient $i$ by $19^i6^{d-i}$. Divide all coefficients by a common power of two so the absolute integer centers have at most 24 bits. Truncation adds an absolute error of at most 1 in normalized units. If the current common error bound is $E$ and the largest absolute center is $M$, the error in a product of two coefficients is at most $2ME+E^2$. A coefficient of the Graeffe polynomial is a signed sum of at most $d+1$ such products, counting symmetric pairs twice. The next error bound is $(d+1)(2ME+E^2)$. When rescaling by $2^k$, rounding the scaled error upward and adding one covers center truncation. The code requires $E<M<2^{24}$ before a squaring. Since $d\le16$, the largest new error is less than $51\cdot2^{48}$, and center products and signed sums also fit in 64 bits. The exact input translation, division and scaling use overflow checks or fixed input-range bounds.

If the stored leading magnitude exceeds the sum of the other stored magnitudes plus $(d+1)E$, the true polynomial has strict leading monomial dominance on the unit circle. Rouché gives strict containment. Graeffe squares roots at each step, so the conclusion transfers to the input polynomial. Undecided cases use the higher-precision filter and exact fallback of the main proof.

## Reproduction and checks

~~~sh
cc -O3 -std=c11 -fPIC -shared solution/census_kernel.c solution/quickdisks.c -o work/census-quick.so
cc -O3 -std=c11 -DCHROM_FOLD -fPIC -shared solution/census_kernel.c solution/quickdisks.c -o work/census-fold.so
python solution/validate_kernel.py --quick work/census-quick.so
python solution/validate_kernel.py --quick work/census-fold.so
python solution/census.py 12 12 --library work/census-quick.so --workers 4 --parts 20 --out work/kernel-census
python solution/census.py 12 12 --library work/census-fold.so --workers 3 --parts 15 --out work/fold-census
~~~

The controls include the full [separately] generated class through ten vertices, sparse and dense generator samples through sixteen, [separately computed] frontier polynomials, arbitrary-precision Schur recursion, and polynomials with prescribed roots. Each build produced 379,378 identical polynomial vectors, passed 168 [separately written] frontier checks, 28,795 distinct exact Schur controls and 432 explicit-root controls. Each also reproduced the entire original order-12 JSON, including the three exceptional graphs.

## Optional lookup for minors on seven through nine vertices

At seven vertices, a 21-bit number encodes the lower triangle of the labeled adjacency matrix. For each such number, a table stores an index into a list of representatives and a permutation carrying the graph to that representative. For each seven-vertex representative and each of 128 neighbor sets, the second table stores the analogous pair for the graph formed by adjoining vertex 7. The last table has one eight-to-nine transition for every eight-vertex representative and each of 256 neighbor sets. At order nine only the final index is needed. In the seven-vertex permutation the appended vertex has image 7. Thus the neighbor mask of vertex 8 must pass through the seven-vertex permutation followed by the eight-vertex permutation. The table lookup in the positive recurrence restores the sign of coefficient \(i\) by multiplying the stored ordinary coefficient by \((-1)^{n-i}\).

The constructor partitions vertices into independent color classes and converts their counts from the falling-factorial basis. The verifier checks that each stored permutation is bijective and carries the actual input matrix to the indicated representative, entry by entry. This check does not need the choice of representative to be canonical. There are 2,097,152 seven-vertex inputs, 133,632 eight-vertex transitions and 3,160,576 nine-vertex transitions. A separate program recomputes every one of the 288,058 representative polynomials with the ordinary signed vertex recurrence. The full order-12 JSON agreed with the original, including the polynomials and graph6 strings of the three exceptional cases. The cross-kernel controls reproduced all 379,378 vectors, 168 frontier checks, 28,795 distinct Schur controls and 432 prescribed-root controls. The ordinary and folded implementations suffice to reproduce the finite theorem through order 15.

From the workspace root, the following commands use the included atlas constructor and its full-size transition files. The constructor can also be built from atlas_build.c with the same nauty library used for geng.

~~~sh
mkdir -p work/atlas
(cd work/atlas && ../bin/atlas_build)
cc -O3 -std=c11 solution/verify_base9.c -o work/bin/verify-base9
(cd work/atlas && ../bin/verify-base9)
python solution/verify_base_polys.py
cc -O3 -std=c11 -DCHROM_FOLD -DCHROM_BASE9 -fPIC -shared solution/census_kernel.c solution/quickdisks.c -o work/census-base9.so
python solution/validate_kernel.py --quick work/census-base9.so
python solution/census.py 12 12 --library work/census-base9.so --workers 3 --parts 12 --out work/base9-census12
cmp work/base9-census12/12.json solution/data/census/12.json
~~~

## Optional smaller-order reductions for the order-16 stream

These reductions apply to a simple subquartic graph of order at most 16 after the finite result through order 15. If the graph contains a component isomorphic to the biclique, send it to the full polynomial checker. To recognize the component, find a vertex having four neighbors whose four adjacency lists are the same set of four vertices. Simplicity forces the two sets to be disjoint and all eight vertices have saturated degree. Every biclique component has this form.

For a vertex with a clique neighborhood of size d, deleting that vertex removes the factor q−d. All d from 0 through 4 pass the strict rational disks. For a disconnected graph or a clique cutset S, split the graph into proper induced subgraphs on S and one or more components of G−S on each side. The identity (q)_{|S|} P_G=P_1 P_2 follows by first assigning the distinct colors of S; an empty S is allowed. Any root of G must be a root of a smaller piece. A biclique component in a piece would already use all four incidences at each of its vertices in G. The smaller-order theorem therefore proves both strict tests in each of these cases. The last reduction sends graphs with at most nine vertices of degree at least three to the branch-vertex theorem of the run. *[Edited for this submission: that theorem is not part of this submission; the finite proof covers these cores instead by the complete replay of all 399,666,407 of them in [finite-sixteen.md](finite-sixteen.md).]* A graph for which none of these sufficient tests succeed receives the ordinary polynomial and root checks.

The native code recognizes simplicial vertices, disconnected graphs, clique neighborhoods of an adjacent pair, and separators consisting of one vertex, an adjacent pair, or a triangle. It returns the reason for any skipped polynomial. The Python replay [separately] finds a graph witness for each positive reason on a stratified sample and checks that 1,121 graphs with a biclique component go to the polynomial routine. The complete order-12 comparison of all 3,371,683 graphs matches all thirteen edge buckets and the full exceptional records, including each polynomial and graph6 string. The cutoff through 15 used the original exact polynomial kernels. [Classifier](census_reductions.c) · [Reference witness checks](verify_census_reductions.py) [not included] · [Stream driver](reduced_census.py) [not included]

~~~sh
cc -O3 -std=c11 -fPIC -shared solution/census_reductions.c -o work/census-reductions.so
python solution/verify_census_reductions.py
python solution/reduced_census.py 12 --parts 16 --workers 2 --level 2 --branch 9 --checkpoint work/reduced12
python solution/check_reduced_census.py 12 --parts 16 --checkpoint work/reduced12
~~~

### Eight polynomials tested together

The optional `packed_disks.c` handles degree at most 16 and otherwise calls the previous checker. Its first test disk has center 1 and radius 19/6. Unsuccessful lanes try the two rational disks of the main proof. A positive result on the first disk, or positive results on both individual disks, suffices. Every other input goes back to the previous checker with its full original coefficient vector.

The input checks require a monic polynomial with coefficients bounded by $2^{32}$. Exact division by $q(q-1)$ checks both remainders. The cumulative sums in that division are bounded by $16\cdot 2^{32}=2^{36}$. The code also tries to remove factors $q-2$ and $q-3$. At every such division it checks the arithmetic and the $2^{36}$ bound on quotient coefficients. It retains the preceding polynomial if any check fails. All removed roots lie in the first disk and both target disks.

Let $d=n-2\le14$, let $D$ be the degree of the final quotient $Q$, and write $r=a/b$ for the test radius. The vector positions represent the coefficients of
$$
       a^{d-D} w^{d-D} b^D Q(c+rw).
$$
Indeed at index $j=d-D+i$ the translation coefficient $[x^i]Q(c+x)$ is multiplied by $a^jb^{d-j}$. The added roots at zero preserve strict containment. The translation sum, and each partial sum in its evaluation, have magnitude at most $2^{36}\sum_{i=0}^{14}3^i<2^{59}$ for every center used. Even the largest scale factor $25^{14}$ is below $2^{66}$, so the signed 128-bit multiplication is safe.

The bottom $d-D$ coefficients are exactly zero, including their stored centers after truncation. For a Graeffe step, every term at index $i$ is a product of coefficients with indices summing to $2i$. For $i<d-D$, every term has a factor in the exact zero region. For other $i$, there are at most $D+1$ potentially nonzero ordered terms, since each index must lie between $d-D$ and $d$. Thus the same zero region persists after root squaring and rescaling. A common error $E$ is needed only on the $D+1$ remaining coefficients. Before every dominance test, the code discards any lane with $M\le E$, with $M$ the largest absolute stored center. With $M<2^{28}$ and $E<M$, the test uses an error margin of $(D+1)E$. For root squaring the new error before normalization is $(D+1)(2ME+E^2)<45\cdot2^{56}<2^{62}$. The sums of signed center products, counting each pair twice where appropriate, have magnitude below $15\cdot2^{56}$. Common binary scaling truncates centers and rounds the rescaled error upward, adding one whenever truncated units were possible. A disabled lane's error is zeroed before multiplication by the term count and before products. Its centers are still normalized. The compiler uses 64-bit signed vector lanes and arithmetic right shifts on the specified Linux target. Every active lane that passes therefore proves strict leading monomial dominance for an exactly scaled Graeffe iterate. The count of iterates only limits the ability to certify early.

~~~sh
work/bin/cc -O3 -march=native -std=c11 -DCHROM_FOLD -DCHROM_BASE9 -fPIC -shared solution/census_kernel.c solution/packed_disks.c -o work/census-packed-disks.so
OPENBLAS_NUM_THREADS=1 python solution/check_packed_disks.py --out work/packed-disk-reviewed-controls.json
~~~

## Consecutive graphs with the same vertex deletion

For a run of at least sixteen graph6 records with the same adjacency on the first $n-1$ vertices, the batch checker pivots on the last vertex $v$. It parses the common graph $H=G-v$ once. For an independent subset $S$ of the new neighbors, its contribution to the positive recurrence is $R_{H/S}$. This polynomial depends only on $H$ and the full subset of its labeled vertices. The empty subset indexes $R_H$. Thus two extensions with completely different new neighborhoods may reuse a quotient whenever the same independent subset occurs in both. Every extension still adds its own $(x+d)R_H$ and one term for every independent neighbor subset of size at least two. All other recursive evaluations use the ordinary pivot and the degree-two path formula above.

The graph6 prefix has exactly $\binom{n-1}{2}$ significant bits. The comparison checks all complete characters and just the significant high bits in the next character. It validates and parses the suffix for each graph. To form a quotient the program keeps one representative of $S$, replaces its neighborhood by the union of the old neighborhoods of $S$, symmetrizes those edges and removes the other vertices of $S$ from the active set. Since $S$ is independent, the union contains no vertex of $S$. Every recursive graph operation restricts to the active vertices. A 15-bit table indexed directly by $S$ stores the result together with the epoch of the common parent. Every parsed parent starts a fresh epoch. On unsigned epoch wraparound the program clears the table of stamps before starting with epoch one. Each worker is a separate process. Runs shorter than sixteen go to the original batched recurrence. The coefficient bound above applies to every positive summand, and this build checks the leading two coefficients of every output.

The controls compared both the proposed threshold and forced reuse from the first record with the original batched code. All coefficient vectors and disk flags agreed on 3,778,445 complete-order cores through twelve, 384,000 new order-sixteen prefix records, 271,215 structurally filtered prefix records, 7,200 reordered records and every one of the 901 eight-vertex companions of the biclique at order sixteen. Ordinary frontier coloring reproduced 111 selected vectors. [Batch implementation](census_siblings.c) · [Controls](check_census_siblings.py) [not included]

~~~sh
work/bin/cc -O3 -march=native -std=c11 -DCHROM_FOLD -DCHROM_BASE9 -fPIC -shared solution/census_siblings.c solution/packed_disks.c -o work/census-siblings.so
work/bin/cc -O3 -march=native -std=c11 -DCHROM_FOLD -DCHROM_BASE9 -DSIBLING_MIN=1 -fPIC -shared solution/census_siblings.c solution/packed_disks.c -o work/census-siblings-forced.so
OPENBLAS_NUM_THREADS=1 python solution/check_census_siblings.py
~~~

### A narrow recurrence below the first pivot at quartic order eighteen

For a simple quartic graph on eighteen vertices there are 36 edges. Deleting the last vertex leaves 32. In the neighborhood-subset recurrence, every further summand identifies an independent subset of its neighbors in this deleted graph. Identification and simplification do not increase the edge count. Every recursive call after the first pivot consequently has at most 17 vertices and 32 edges. The implementation checks the more generous cutoff of 34 edges for these minors. Its 32-bit positive coefficients and the intermediate nonnegative summands are bounded by \(\binom{34}{17}=2,333,606,220\). The order-eighteen accumulator uses signed 64-bit integers, and the complete positive recurrence is bounded by \(\binom{36}{18}=9,075,135,300\). Odd powers are negated on return since the order is even. The equality transformations and the base-nine table use the preceding constructions.

The control run compares the entire coefficient array and both disk flags with the full-width and signed recurrences. It reads prefixes of all 192 production residues, then inserts two labelings of every union of a biclique with a ten-vertex quartic graph. Other controls relabel graphs and vary the degree of the last vertex. The [separately written] frontier-color and exact Schur checks are in the output. [Top elimination](quartic_top.c) [not included] · [Controls](check_quartic_top.py) [not included] · [Control outcome](data/quartic-top-controls.json) [not included]

~~~sh
work/bin/cc -O3 -march=native -std=c11 -fPIC -shared solution/quartic_top.c solution/disks.c -o work/quartic18-top32.so
OPENBLAS_NUM_THREADS=1 python solution/check_quartic_top.py
~~~

### A bounded-frontier calculation for quartic order eighteen

The alternative order-18 kernel computes the full ordinary chromatic polynomial in the ring of integers modulo \(2^{64}\). Let a frontier consist of the visited vertices having an unvisited neighbor. For each partition of that frontier, store the polynomial counting partial proper colorings with precisely its specified equalities, summed over the actual names of the colors. Initialize the empty frontier with 1. At the new vertex let \(F\) be the classes of its visited neighbors, \(S\) the classes retained on previously visited vertices after this step, and \(k\) the total number of classes before the step. Visited neighbors all belong to the old frontier. If the new vertex stays active, choosing a surviving class outside \(F\) contributes one copy to the corresponding equal-color state. The \(q-k\) unused colors and the \(k-|F\cup S|\) allowed classes that disappear all produce the same additional class in the new frontier, so contribute \(q-|F\cup S|\) copies there. If the vertex immediately disappears, all \(q-|F|\) choices contribute to the same projected partition. This argument at positive integer palettes \(q\ge18\) gives polynomial identities. The final frontier is empty and its value is \(P_G\).

The class table lists restricted-growth strings lexicographically, starting with digit zero and allowing the next digit to equal any current class or the next class. With \(k\) classes already seen, the numbers of completions are \(T(0,k)=1\) and \(T(r,k)=kT(r-1,k)+T(r-1,k+1)\). A digit \(a\le k\) skips \(aT(r-1,k)\) strings in a suffix of length \(r\). This gives ranks for projected partitions and for appending a class. [Separately], the small-table checker compares each proposed target's complete pairwise equality relation with that of the physical projected colors.

Inputs to this branch are simple subquartic graph6 records at order 18, hence \(m\le36\). Expansion over the \(m\) edges bounds every coefficient of \(P_G\) in absolute value by \(2^{36}\). Its coefficient of \(q^j\) has sign \((-1)^{18-j}\) or is zero, by deletion–contraction. Consequently each final residue uniquely determines the exact signed integer. Unsigned 64-bit additions, products and subtractions give the correct residues even if a partial frontier polynomial exceeds that bound. The leading coefficients \(1,-m\) and every recovered magnitude are checked separately. For every input the program tries three orders, copying only a complete order whose width is at most the cap of eight. It recomputes each next width before any table access for that transition. If none fits, it calls the preceding top elimination with that graph's original bytes. Each layer uses unsigned stamps that are cleared on both planes before a batch of 18 increments would wrap. One process uses the tables serially.

The control run tested the normal entry, the signed recurrence and the narrow top recurrence on 19,545 records, including all 192 generator residue prefixes, 768 relabelings and all 60 possible ten-vertex quartic companions of the biclique. The production cap used every width from zero through eight and required a fallback on one input. Deliberately reducing the cap exercised 1,171 fallbacks at zero, 1,104 at four, and 12 at six. There were 1,305 additional constructed or ordinary polynomial checks and 370 pairs of rational winding checks. On the lookup tables, all 1,187,043 class masks and 7,173,049 target equality relations matched. [Entry and transfer](quartic_frontier.c) · [Graph controls](check_quartic_frontier.py) [not included] · [Equality-relation checker](check_quartic_projection.c) [not included] · [Results](data/quartic-frontier-controls.json) [not included]

~~~sh
work/bin/cc -O3 -march=native -std=c11 -fPIC -DQUARTIC_ENTRY=quartic_reference_batch -c solution/quartic_top.c -o work/quartic-reference.o
work/bin/cc -O3 -march=native -std=c11 -fPIC -shared solution/quartic_frontier.c solution/disks.c work/quartic-reference.o -o work/quartic-frontier.so
work/bin/cc -O3 -std=c11 solution/check_quartic_projection.c -o work/bin/check-quartic-projection
OPENBLAS_NUM_THREADS=1 python solution/check_quartic_frontier.py
~~~

### Counting proper color partitions at quartic order nineteen

After visiting \(i\) vertices, let \(b\) be the number still adjacent to an unvisited vertex. Keep their equality partition, with \(k\) classes, and the number \(t\) of other classes used by the visited vertices. The entry counts proper partitions into these \(k+t\) unlabeled classes. Each of the other classes contains a vertex outside the frontier, so \(0\le t\le i-b\). Initially there is one empty partition. This representation computes the coefficients of the falling factorials at the final, empty frontier.

When the next vertex is visited let \(F\) be the old classes it sees among its neighbors. Let \(S\) be the classes present on the old frontier vertices that survive the move, and \(r=|S|\). The already inactive \(t\) classes have no neighbor at the new vertex. Every possible partition extension uses one permitted old class or creates one new class.

* If the new vertex remains active, each of the classes in \(S\setminus F\) gives its own projected equality pattern with \(t+k-r\) inactive classes. All \(t+k-|S\cup F|\) other permitted old choices give the same projected pattern, with a new frontier class and \(t+k-r-1\) inactive classes. Creating a genuinely new class gives that same pattern with \(t+k-r\) inactive classes.
* If the new vertex immediately leaves, all choices give the old projection. The \(t+k-|F|\) permitted old choices give \(t+k-r\) inactive classes. Creating a new class gives \(t+k-r+1\).

These rules count extensions with multiplicity including each possible reuse of a previously inactive class. After the last site the entries \(s_j\) therefore give \(P(q)=\sum_j s_j(q)_j\). Horner evaluation starting with \(s_{19}\) and then multiplying by \(q-j\) and adding \(s_j\) for \(j=18,\dots,0\) gives the ordinary coefficient vector.

Every nonnegative entry at level \(i\) is bounded by the Stirling number \(S(i,k+t)\) since dropping the edge and frontier conditions admits all partitions into \(k+t\) classes. The greatest such number at level 16 is 3,281,882,604. At levels 17, 18 and 19 the maxima are 25,708,104,786, 197,462,483,400 and 1,709,751,003,480. These integers follow from \(S(i+1,j)=jS(i,j)+S(i,j-1)\). The program uses unsigned 32-bit entries through level 16 and unsigned 64-bit entries thereafter. When the shift \(k-r-1\) is negative, \(k=r\) and its constant multiplier at \(t=0\) is zero. An extra left cell accommodates that zero. There are \(i-b+1\) input cells. Since \(k-r\) is at most the number of removed frontier vertices, the last target fits in its \(i+2-b'\) cells for new width \(b'\).

Unsigned arithmetic modulo \(2^{64}\) suffices in the final Horner conversion. Every coefficient has magnitude at most \(2^{38}\) since a simple subquartic graph on nineteen vertices has at most 38 edges. Its sign follows by deletion–contraction. The program checks the recovered magnitudes and the two leading coefficients. As at order eighteen, it recalculates the frontier widths for the chosen ordering and clears every stamp before the counter could wrap. The production build calls the signed elimination in chromatic.c when no complete order of width at most eight was found.

The controls compare individual coefficient vectors from four calculations on the first 32 records of every one of 1,024 distinct generator residues. They include physical frontier replays, an edgeless graph, and all 266 labeled-by-canonical-representative biclique companions of order eleven. Reducing the cap forces fallbacks. A separate compiled check starts from a single old proper partition, tries each separately named old class and one new class, reconstructs the projected equality pattern, and compares the entire resulting histogram with the implementation. It checked **221,934 moves and 1,404,562 allowed choices**, including the switch of integer widths. The polynomial controls concern individual graphs. A completed order requires a separate inventory. [Transfer](quartic_falling.hpp) · [Named-class check](check_quartic_dormant.cpp) [not included] · [Four polynomial calculations](check_quartic_falling.py) [not included]

~~~sh
CC=work/bin/cc sh solution/build_quartic_falling.sh
work/bin/cc -O3 -std=c++17 -fno-exceptions -fno-rtti solution/check_quartic_dormant.cpp -o work/bin/check-quartic-dormant
work/bin/check-quartic-dormant
OPENBLAS_NUM_THREADS=1 python solution/check_quartic_falling.py --production --full-residues
~~~

*[Omitted for this submission: a section on degree-five graphs on thirteen vertices. It is not part of the claim.]*
