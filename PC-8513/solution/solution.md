# Chromatic roots at maximum degree four

> **Note added for this submission.** This is the run's text, with the editorial edits listed in `../EDITS.md`. Links to files that are not in this folder are marked [not included]. Scripts named in the text without a link (for example `audit.py` or `census.py`) and shell commands that use the run's workspace (`work/…`, `work/bin/cc`) refer to the run's working directory and are not included either. The commands that run from this folder are in `../README.md` and `../verify.sh`. Bracketed words such as [separately written] replace the run's "independent" or "independently" where it described a check written by the same model (listed in `../EDITS.md`).

## Finite comparison through 16 vertices

Write R_c(H)=max{|z−c| : P_H(z)=0}. For every nonempty finite loopless graph G on at most 16 vertices with maximum degree at most four, every chromatic root z satisfies |z|≤R₀(K₄,₄) and |z−1|≤R₁(K₄,₄). Equality in either extremal radius holds precisely when a connected component of G is K₄,₄. In fact, if G has no such component, all its roots satisfy the strict bounds |z|<25/6 and |z−1|<25/7. The same conjugate pair attains both maxima. Let $\alpha$ be the unique zero of $q^6-15q^5+105q^4-419q^3+981q^2-1255q+675$ within $10^{-12}$ of $2.802489152710318+3.097443804552857i$. Then $R_0(K_{4,4})=|\alpha|\in(4.1770927178,4.1770927179)$ and $R_1(K_{4,4})=|\alpha-1|\in(3.5837306355,3.5837306356)$. [Exact isolation and comparison of all eight roots](comparator.md)

*[Omitted for this submission: a paragraph on bipartite graphs through nineteen vertices. It is not part of the claim.]*

For simple 4-regular graphs the same conclusions hold through **nineteen vertices**. The additional order has 11,946,592,242 isomorphism classes and 266 exceptional graphs, each a biclique with an eleven-vertex quartic remainder. [Regular proof](quartic-nineteen.md)

*[Omitted for this submission: a paragraph on the seventeen-vertex, 33-edge stratum. It is not part of the claim.]*

*[Omitted for this submission: a paragraph on blocks with at most 26 edges at arbitrary order and on the seventeen-vertex, 26-edge stratum. It is not part of the claim.]*

### Reduction and census

Use ordinary graph degree, counting incident edges with multiplicity. Simplifying parallel edges leaves every proper coloring unchanged and can only decrease degrees. Deleting an isolated vertex removes a factor q. Deleting a vertex of degree one removes a factor q−1, since each coloring of the rest has exactly q−1 extensions. Both facts hold as polynomial identities. Continue until the graph is empty or has all degrees between two and four. The removed factors satisfy both strict rational bounds. If the remaining graph contains a component K₄,₄, its vertices already have four distinct neighbors, so it is a component of the original graph with exactly those edges. The empty graph has polynomial 1.

The class enumerated at order n includes all simple graphs with every degree between 2 and 4, allowing disconnection. The nauty 2.8.8 program geng with flags -d2D4 generates one representative of each such isomorphism class. When splitting a run, every residue 0,…,m−1 is processed with the same modulus m. The table counts 64,641,874,673 core isomorphism classes. Its last column counts those with a root on or outside at least one of the two rational test disks.

| n | core classes checked | exceptions |
|--:|--:|--:|
|3|1|0|
|4|3|0|
|5|11|0|
|6|39|0|
|7|166|0|
|8|901|1|
|9|5,693|0|
|10|42,317|0|
|11|357,631|1|
|12|3,371,683|3|
|13|34,809,694|11|
|14|388,929,807|39|
|15|4,661,459,442|166|
|16|59,552,897,285|901|

Each exception's graph6 adjacency string, full integer coefficient vector, and both comparisons are in data/census. audit.py finds a K₄,₄ component by checking the two four-vertex neighborhoods directly, recomputes each exceptional polynomial by two algorithms, and checks its two extremal radii. Conversely, any graph with a K₄,₄ component has that polynomial as a factor by the product rule for disjoint unions. The lists and the strict tests prove the statement at both centers.

At order sixteen all 2,048 generator residues agree with the seventeen edge-count buckets from Burnside enumeration. The production run computed 44,305,625,213 full polynomials and used the proved reductions on the remaining cores. A separate finite replay checked all 399,666,407 low-branch cores. Across all orders in the table, exactly 1,122 classes have a biclique component. The argument also applies block by block when every block of the simplification has at most sixteen vertices. [Order-sixteen proof, counts and reproduction](finite-sixteen.md)

### Chromatic polynomial calculation

Fix v of degree d and a coloring of G−v. If m vertices of N(v) have the same color, its contribution to the number of forbidden colors is ∑_{j=1}^m (−1)^{j+1} binom(m,j)=1. Thus for a graph H, writing H' = H−v,

    P_H = (q−d) P_{H'} + ∑_{S} (−1)^|S| P_{H'/S},

where S ranges over independent subsets of N(v) of size at least two, and H'/S identifies all vertices of S. Equal colors on S are in bijection with proper colorings of that quotient, after suppressing parallel edges. The empty graph gives 1. Every recursive call has fewer vertices. This proves the exact algorithm in graphs.py and chromatic.c. The C version memoizes small labeled graphs by their whole adjacency, checks overflow on coefficient accumulation, and verifies the leading two coefficients at the root. It uses at most 26 vertices and 56 edges; those restrictions are checked before the recurrence. For the claimed census the edge count is at most 32. Each coefficient of a chromatic polynomial has absolute value at most 2^m for m edges, by expanding the product over the m constraints forbidding equal colors. The recursive minors never increase m.

A [separately written] calculation in transfer.py introduces each vertex in a chosen order. A state records the partition into equal colors of the past vertices that still have a future neighbor. If k colors occur on this frontier, each color absent from the new vertex's neighbors gives one extension among the k, and q−k other colors all give the new-class state. Removing vertices that no longer have future neighbors and summing weights of identical states preserves the partial coloring count. At the end this leaves P_G. The proof applies for arbitrarily large positive integer q and then by polynomial identity.

The order-15 run used the positive-coefficient recurrence and the exact degree-two path formula in [arithmetic.md](arithmetic.md) for its accelerated streams. The arithmetic proof there includes the fixed-point disk enclosure and coefficient limits. The 128 generator residues together returned 4,661,459,442 records. Exactly 166 required the final fallback, all containing the biclique component. Removing it leaves any one of the 166 seven-vertex cores. The ordinary checker in the reproduction commands can regenerate the same table [separately from] the path optimization.

The color-class partition recurrence [separately] reproduces every coefficient on the 38,588,139 cores through order 13. The winding-number calculation checks the disk conclusions on all 427,517,946 cores through order 14, including exact quotient witnesses for its 55 component cases. [Coefficient audit](independent.md) [not included] · [Winding certificate](angle-audit.md) [not included]

### Strict disk certificates

For p with integer coefficients and center c, scale to h(w)=b^d p(c+(a/b)w) for radius a/b, where d=deg p. All coefficients of h are integers. Two exact tests are used.

* **Root squaring.** The polynomial h(√w)h(−√w) has as zeros the squares of the zeros of h. Repeating this operation and proving the leading coefficient exceeds the sum of the absolute values of the other coefficients in magnitude certifies all roots in the open unit disk by Rouché.
* **Schur reduction.** For h with real coefficients, constant B and leading coefficient A, let h*(w)=w^d h(1/w). If |B|≥|A| and d>0, strict containment fails by the product of the roots. Otherwise strict containment is equivalent to that for g=(A h−B h*)/w. On the unit circle |h*|=|h|. For the forward implication Rouché gives the zero count of w g when h is strict. For the reverse, (A²−B²)h=A w g+B g*, and |g|=|g*| on the circle. A nonzero constant terminates the test. The routine inside in certify.py uses exact integers and divides out common factors.

The short-integer filter in disks.c first removes exact integer roots 0,…,4, each strictly in the target disks. It tries the disk centered at 2 of radius 13/6, which is contained in both disks centered at 0 and 1 of radii 25/6 and 25/7. It then tries the two individual disks if needed. For either of the tests above it stores integer centers for scaled coefficients and one common absolute error E. With maximum magnitude M of a stored center, the error in two factors' product is at most 2ME+E². A Schur coefficient uses two such products, and a root-square coefficient at most d+1. Dividing all centers by a common power of two, truncating, and rounding the scaled error upward plus one preserves enclosure. The program certifies monomial dominance only when |a_d|>∑_{j<d}|a_j|+(d+1)E and takes a Schur step only when |a_d|>|a_0|+2E. The normalization makes M<2⁵⁰ and requires E<M before forming products, so these integer products, sums and error bounds fit in 128 bits. The preliminary rational scaling and translations check for overflow and refer any unresolved case to exact Python arithmetic. Hence a failed filter can only require more work. census.py applies the arbitrary-precision Schur check to each unresolved comparison. Exceptional polynomials are factored by the comparator sextic before any remaining roots are compared with Arb. For this census the exceptions all satisfy the equality statement above.

### [Separately written] enumeration checks

generate.py [separately] builds all graphs of maximum degree at most four through order ten, including isolated vertices. Every nonempty graph can be obtained from its deletion of a minimum-degree vertex by adding a new vertex of degree k≤4. All previous vertices of degree k−1 must be its neighbors, lower degrees cannot occur, and any remaining neighbors can be chosen among vertices of degree k through three. The code tries exactly those choices. It then applies a permutation and compares full adjacency rows, so deduplication cannot discard a different isomorphism class. The all-graph run checks both bounds directly and is preserved in data/own-census.

A separate standard-library edge-addition generator produces all **18,745** ordinary graphs on one through nine vertices, including leaves and isolated vertices. A graph6 adjacency and its complete signed polynomial are available for every one. The two polynomial recurrences, the two disk comparisons and the per-edge counts agree on the complete lists. [Individual certificates](small-edge-census.md)

burnside.py counts the degree-constrained isomorphism classes by a separate combinatorial algorithm. For a permutation of cycle lengths l₁,…,lₛ, an invariant graph is a union of edge orbits. Inside an l-cycle each cyclic distance from 1 through floor((l−1)/2) contributes one orbit of degree two at every vertex, and an even cycle also has one diameter orbit of degree one. Between cycles of lengths l and m there are g=gcd(l,m) orbits; each contributes m/g neighbors per vertex of the first cycle and l/g per vertex of the second. Choose any k of these with weight binom(g,k). The recurrence processes one cycle at a time, retaining the degree already used on each remaining cycle and requiring the final degree of the processed cycle to be 2,…,4. This counts F(λ), the fixed graphs of cycle type λ. The unlabeled count is the exact Burnside sum ∑_λ F(λ)/∏_l(l^{m_l}m_l!), where m_l counts l-cycles. The same recurrence can retain total degree. On finishing a cycle of length l and final degree d, multiply its contribution by T^(ld). For orders up to N take T=2^(binom(N,2)+1), so no coefficient in the resulting graph inventory can reach T. After the Burnside average, the digit at place 2m counts exactly the classes with m edges. All edge-count buckets agree individually with the generator. The counts are stored in data/burnside-edges.json. The totals check the enumeration; the generation guarantee for one representative per class uses geng. The supplied PyPI source contains its documented graph classes and the implementation. [pynauty 2.8.8.1 source distribution](https://pypi.org/project/pynauty/2.8.8.1/)

## Scope beyond the census

The unrestricted questions at maximum degree four remain open. *[The rest of this section is omitted for this submission: it reports the run's directed searches for counterexamples of larger order, some of them unresolved, and comparisons for further classes of graphs (no long induced cycles, circumference at most ten, pathwidth at most three). None of it is claimed here.]*
