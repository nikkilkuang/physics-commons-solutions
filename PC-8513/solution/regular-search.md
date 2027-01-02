# Why searching quartic graphs suffices for a strict counterexample

> **Note added for this submission.** This is the run's text, with the editorial edits listed in `../EDITS.md`. Links to files that are not in this folder are marked [not included]. Scripts named in the text without a link (for example `audit.py` or `census.py`) and shell commands that use the run's workspace (`work/…`, `work/bin/cc`) refer to the run's working directory and are not included either. The commands that run from this folder are in `../README.md` and `../verify.sh`. Bracketed words such as [separately written] replace the run's "independent" or "independently" where it described a check written by the same model (listed in `../EDITS.md`).

For each of the two centers at degree four, there is a counterexample if and only if there is a **connected simple 4-regular** counterexample. This reduction allows graphs of unbounded order. It does not transfer a fixed finite census to the same order.

Suppose a graph violates the comparison at center $c$. Simplifying parallel edges and passing to a connected component gives a connected simple graph $H$ with a root $\alpha$ satisfying $|\alpha-c|>R_c(K_{4,4})$. If every vertex already has degree four the claim follows. Otherwise give each vertex $v$ exactly $4-\deg_H(v)$ free incidences and pair these in any order. The number of incidences is even by the degree sum identity. A pair may belong to the same vertex.

For each pair with ends $a,b$, insert a link consisting of $k\ge1$ fresh copies of $K_5$ with one edge $st$ deleted in each copy. Use a single edge from $a$ to $s$ of the first copy, one from the $t$ of each copy to the $s$ of the next, and one from the last $t$ to $b$. All copies are disjoint, and every new vertex and every old vertex now has degree four. Even for $a=b$ the two new neighbors are distinct. Call the resulting connected simple graph $H_k$.

A copy has conditional extension polynomials for equal and distinct colors at $s,t$ given by
$$
 A=(q-1)(q-2)(q-3),\qquad B=(q-2)(q-3)(q-4).
$$
The other three vertices form a clique and avoid the prescribed colors. The conditional matrix has eigenvalues $L=A+(q-1)B=(q-1)(q-2)(q-3)^2$ on constants and $D=A-B=3(q-2)(q-3)$ on vectors of coordinate sum zero. A single edge has eigenvalues $q-1,-1$. Series composition multiplies the two eigenvalues separately, first at positive integer $q$ and then by polynomial identity. For the whole link put
$$
 L_k=(q-1)^{k+1}L^k,\qquad
 t_k=\frac{1}{L_k}(-1)^{k+1}D^k
     =-\frac{1}{q-1}\left(\frac{-3}{(q-1)^2(q-3)}\right)^k .
$$
When its ends receive colors with equality indicator $\delta$, the extension count is $(L_k/q)(1+t_k(q\delta-1))$.

On the region $|q|>25/6$ we have $|q-1|>19/6$ and $|q-3|>7/6$. On $|q-1|>25/7$ we have $|q-3|>11/7$. In each region $|(q-1)^2(q-3)|>3$ and $qL_k\ne0$. Take a small closed disk about $\alpha$ contained in the strictly violating region for its center, with no zero of $P_H$ on its boundary. On this disk $t_k\to0$ uniformly. If there are $h$ incidence pairs, the normalized function $(q/L_k)^h P_{H_k}$ is holomorphic there. By conditioning on the equality partition of the vertices of $H$, it is a finite sum of $(q)_j$ over proper partitions, each multiplied by $\prod_{a,b}(1+t_k(q\delta_{ab}-1))$. This identity follows at positive integer $q$ and extends rationally. It holds for a pair from one vertex with $\delta_{aa}=1$. Thus the normalized expression converges uniformly to $P_H$. For sufficiently large $k$, Rouché's theorem gives at least one zero inside the disk. The normalization is nonvanishing there, so $H_k$ violates the same comparison. The converse follows because every simple quartic graph is among the graphs in the problem.

The conditional formulas and 15 frontier-polynomial identities for links and their quartic closures, including repeated endpoints, can be checked by running `python solution/regular_wires.py`. [Algebra checks](regular_wires.py) [not included]

## Finite quartic comparison through 17 vertices

For every simple 4-regular graph on at most 17 vertices, the maximum root distances from zero and one are at most those of $K_{4,4}$. A graph attaining either bound has a biclique component. In its absence, all roots satisfy $|q|<25/6$ and $|q-1|<25/7$.

The subquartic census proves this through order 15. At each of the next two orders, `genquarticg -g` generated simple quartic graphs, including disconnected ones. Its residue argument partitions the generated classes. For each record, the vertex elimination recurrence computed its integer chromatic polynomial, and the strict disk tests checked both rational radii. In the positive recurrence the coefficient of degree $n-j$ of $(-1)^n P_G(-x)$ is at most $\binom{m}{j}$ for $m$ edges. Deletion–contraction gives this by Pascal's identity after simplifying each minor. Each partial sum in vertex elimination or degree-two path elimination has nonnegative terms. For these orders $m\le34$ and $\binom{34}{17}=2,333,606,220<2^{32}$. Thus the unsigned 32-bit coefficients fit, including the intermediate partial sums. The optional table for minors through nine vertices and the rational disk arithmetic are documented in [arithmetic.md](arithmetic.md).

| Order | Generator residues | Quartic isomorphism classes | Exceptions to the strict disks |
|---:|---:|---:|---:|
| 16 | 48 | 8,037,796 | 6 |
| 17 | 192 | 86,223,660 | 16 |

The last column consists exactly of the disjoint unions of $K_{4,4}$ with an eight- or nine-vertex quartic graph, respectively. The verifier recomputes the class counts by averaging over permutations with all degrees specified as four. It checks that the residues form a complete set, then finds and removes a biclique component in every exceptional graph. It canonicalizes each remainder and compares the resulting set with a separate unrestricted `geng -qd4D4` enumeration at the complementary order. At order 16 one exception has two biclique components. The verifier recalculates each entire exceptional polynomial by vertex elimination and by a color-partition frontier, checks the product identity with the component polynomial, removes the biclique polynomial to its full multiplicity, and checks both strict disks for the remaining factor by integer Schur tests. Thus none of the exceptional graphs has a larger radius at either center. [Order 16 records](data/structured/quartic-16.json) · [Order 17 records](data/structured/quartic-17.json) · [Audit program](audit_quartic.py) [not included]

The short audit reads the archived output. To regenerate the streams from scratch, build `genquarticg` alongside `geng` from the nauty source in the workspace, put both in `work/bin/`, and run the commands below from the workspace root. The general signed recurrence gives a slower replay of the specialized production calculation. Use a fresh checkpoint directory for that replay. The driver also rewrites the corresponding aggregate JSON after validating it.

~~~sh
python solution/audit_quartic.py 17 --checkpoint work/quartic
work/bin/cc -O3 -std=c11 -fPIC -shared solution/chromatic.c solution/disks.c -o work/regular-replay.so
python solution/quartic.py 16 16 --parts 48 --workers 4 --library work/regular-replay.so --checkpoint work/regular-replay
python solution/quartic.py 17 17 --parts 192 --workers 4 --library work/regular-replay.so --checkpoint work/regular-replay
python solution/audit_quartic.py 17 --checkpoint work/regular-replay
~~~

## Finite quartic comparison through 18 vertices

The two sharp inequalities and the component equality criterion above hold for every simple 4-regular graph through eighteen vertices. In the absence of a biclique component both strict rational tests hold. The eighteen-vertex step covers **985,883,873** isomorphism classes, including disconnected graphs. Each has 36 edges. There were **60** exceptions to the strict rational disks, one for each possible ten-vertex simple quartic companion of a biclique.

The generator ran all 192 residues of `genquarticg -g 18`. Each residue records its index, modulus, order, graph count, edge histogram, fallback count and exceptional graphs. All 192 counts sum to the [separately computed] Burnside average with all degrees specified as four. The same recurrence with the identity permutation gives 5,993,002,310,427,150,494,060,340 labeled graphs. Production used the positive vertex recurrence with its small-minor lookup, its narrow-minor implementation with a full-width first pivot, and the color-partition frontier. The signed recurrence gives a source-level reproduction of the whole search. At 36 edges the coefficient bound is 9,075,135,300. The narrow first-pivot implementation deletes a quartic vertex before narrowing, leaving at most 32 edges in its smaller graph and every quotient. The frontier uses unsigned arithmetic modulo $2^{64}$ with unambiguous final signed coefficients. Bounded integer disk filters certify each strict conclusion and refer undecided cases to full integer calculations. Of the residue records, 38 include the frontier library name and 154 predate the per-residue library field. The run log and the handoff record distinguish the earlier implementations. The archive retains their original records. [Arithmetic and scope of the specialized kernels](arithmetic.md#a-narrow-recurrence-below-the-first-pivot-at-quartic-order-eighteen) · [Archived residues](data/structured/quartic-residues-through-19.zip) *(edited for this submission: this archive also holds the 432 residue records of orders 16 to 18, byte-identical to those of the run's order-18 archive, which is not included)*

The short audit compares the exceptional records with the merged output, locates and removes a saturated biclique from each, and compares the 60 distinct remainders to a separate `geng -qd4D4 10` run. Both ordinary vertex elimination and a color-partition frontier give the full archived exceptional polynomial and its factorization into the biclique and remainder polynomials. After division by the full comparator polynomial to its exact multiplicity, integer Schur reduction puts all the other roots inside both strict rational radii. This establishes the equality criterion at each center. The controls for the narrow first pivot compared 6,584 full vectors and disk flags, including a prefix from each production residue. The frontier controls compared 19,545 full vectors, including every possible component case. [Order-eighteen record](data/structured/quartic-18.json) · [Archive auditor](audit_quartic.py) [not included] · [First-pivot controls](data/quartic-top-controls.json) [not included] · [Frontier controls](data/quartic-frontier-controls.json) [not included]

The first command reads the complete archive. The last two regenerate every order-eighteen polynomial with the general signed recurrence. Use the compiler and nauty build specified in the finite-census instructions, including the `genquarticg` tool in `work/bin`.

~~~sh
export OPENBLAS_NUM_THREADS=1
python solution/audit_quartic.py 18 --archive solution/data/structured/quartic-residues-through-18.zip
work/bin/cc -O3 -std=c11 -fPIC -shared solution/chromatic.c solution/disks.c -o work/quartic-reference-reproduction.so
python solution/quartic.py 18 18 --parts 192 --workers 4 --library work/quartic-reference-reproduction.so --checkpoint work/quartic-eighteen-signed
~~~

The complete simple quartic comparison reaches **nineteen vertices**. Order nineteen has 11,946,592,242 classes and 266 biclique-component cases across all 1,024 generator residues. [Proof and archive](quartic-nineteen.md)
