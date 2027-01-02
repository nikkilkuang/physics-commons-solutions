# Sharp bound for imprimitive mirror trees on at most 25 tiles

> **Note added for this submission.** This earlier 25-tile document is shipped for two sections used by the all-size tree theorem (Theorem A): "A full cycle detects the block systems" and "Every case has two smaller colored trees". Its 25-tile finite exhaustion is superseded by Theorem A; the programs of that exhaustion are not included. `verify.py` is shipped only because `edge_doubles/check.py` imports functions from it.

**Theorem.** Consider connected embedded plane drums obtained by a common tilewise Dirichlet mirror transplantation on three labeled colors. The family uses the same reference tile and the same reflection in its reference line for each active color. Suppose that on one drum the nonloop edges of its three color permutations, counted with multiplicity, form a tree on at most 25 tiles, and that the permutations preserve a nontrivial partition into blocks. At most two members of the transplantation family can be pairwise noncongruent. Two are attained by explicit Jordan polygons built from 14 filled scalene triangles each. Purely Dirichlet portions of the reference tile need no active color. This result tests imprimitive actions of arbitrary group order in the stated degree range.

The upper bound is computer-assisted and uses no group catalogue. As abstract colored trees, there are 42 pairs at degree 14 and 210 pairs at degree 21 in this range, counting the three colors as labeled and identifying vertex renumberings. The upper bound only requires the absence of a three-member equivalence class. The geometric sharpness example below develops one of the pairs into actual plane domains. Herbrich §4.5 gives the substitution construction, and §5.1 and Table 5 discuss the degree-14 cases. [Submission note: the December 2026 Zenodo note (S. Bouchebaba, "Isospectral drums with four-sided tiles", doi:10.5281/zenodo.25591479), read after the run, proves (its Theorem 2) that the sixteen tree-like BCDS pairs are the only transplantable pairs in which one pattern is tree-like with a primitive gluing group. It treats pairs only and says nothing about three drums; for imprimitive gluing groups it only cites Herbrich's pairs obtained by substitution.] The search here covers trees with a nontrivial block system. [Herbrich](https://arxiv.org/abs/1111.6789) · Source restrictions and search (not included)

## A full cycle detects the block systems

Let p₀,p₁,p₂ be the permutations, each fixing exposed symbols. The [Dirichlet sign argument](../criterion.md) converts a signed transplantation between bipartite mirror graphs to an ordinary permutation intertwiner. In particular the numbers of transpositions of each color are the same in both graphs. For the plane family this sign argument holds on every member by the orientations of its charts. If the first graph is a tree on n vertices, the others are connected on n vertices with n−1 nonloop edges counted with multiplicity. They are trees too. A color-preserving bijection of the graphs propagates a plane rigid motion across every seam, as in the [common-gluing proof](../solution.md#3-the-common-reduction-proved).

Let C act by the colors in order 0,1,2. It is an n-cycle. Expand each involution into its disjoint transpositions. After any prefix of these n−1 transpositions, the used edges form a forest. The permutation at that stage has one cycle for each component. This holds for the empty forest, and the next edge joins two components and merges their cycles. At the end there is a single cycle.

Number the vertices modulo n by successive powers of C starting at any root. A partition into b blocks invariant under a transitive group has equal block size a=n/b. If the partition is also invariant under C, the induced action of C is transitive on the b blocks and so is a b-cycle. The blocks must be the b residue classes modulo b. Their indicators span the b-dimensional subspace Fix(Cᵇ) of functions constant along the Cᵇ-orbits. A permutation preserves this space exactly when it permutes those blocks. Indeed it takes each block indicator to the indicator of a set of a vertices. If that set is a union of whole blocks it is one block. Any simultaneous linear intertwiner carries Fix(Cᵇ) onto the corresponding space for the other action and preserves its invariance. Thus all linearly equivalent actions have the same available block counts, including when a second action is initially given without a block system. An imprimitive case requires n composite and 1 < b < n.

## Every case has two smaller colored trees

Choose such a block system with b blocks of size a. If a color exchanges two blocks, all a points in each are matched bijectively to the other. Form the colored multigraph on the blocks, keeping one edge per such interchange and color. It is connected. If it had b or more edges, the fine graph would already have at least ab edges, exceeding n−1. Thus the block graph Q has exactly b−1 edges and is a tree.

Number the fiber of one block from 0 to a−1, and carry these numbers across the full matchings along Q. Its unique paths make this consistent. The external edges now form a disjoint union of a copies of Q. The remaining edges lie over pairs (block, color) at which the color fixes the block. There are 3b−2(b−1) = b+2 such pairs. Contract each of the a copies of Q. This leaves a connected graph R with exactly (ab−1)−a(b−1) = a−1 edges, hence a tree. Each edge has as its label one of the b+2 pairs just specified. Two edges of the same label cannot meet at a vertex, since they come from disjoint transpositions of an involution on the fiber at that block.

Conversely choose any properly edge-colored Q on b vertices with three available labels and any properly edge-colored R on a vertices using the b+2 available labels. Take a copies of Q and connect the two specified fiber symbols at the chosen block whenever R prescribes a transposition. Each of the three resulting colors acts as an involution. The graph is connected with ab−1 edges, is a tree, and preserves the b blocks. Fixing one numbering of Q and its ports for each color-preserving isomorphism class loses nothing, since every fiber labeling R is tested. This enumeration may present a given fine diagram several times. Only inequivalent fine diagrams count toward a triple.

## Two finite exhaustions

The first program (not included) generates free properly colored trees with d available labels by splitting at a centroid. At a unique centroid all branches have size less than half the total. With two centroids, the edge between them separates two equal halves and they are an unordered pair of branches at that edge color. These are all possibilities. Starting at any vertex, move into a branch containing more than half the tree while one exists. It cannot lead immediately back, and the size strictly decreases on proceeding farther. At the final vertex every branch has at most half. A half-size branch gives the only possible second centroid at its neighbor, while along a smaller branch the component toward the first vertex exceeds half. For a planted branch the incoming color is forbidden at the root, and the other child slots have distinct labels. Enumerating choices recursively gives one representative of each branch. It gives exactly the free colored trees by the centroid construction.

The second program (not included) instead grows a tree from one vertex by adding a leaf in every unused color at every vertex, identifying isomorphic results at each size. Every tree with at least two vertices has a leaf, so no free colored tree is missed. This implementation numbers by a breadth-first traversal in descending color order, recording an occupied/empty bit at every slot except its incoming edge. This determines the whole rooted tree. Leaf peeling singles out one or two diameter centers invariant under isomorphism, so taking the minimum rooted code among those centers identifies precisely the unrooted color-preserving copies. The two programs also order the product vertices and the b+2 ports differently.

There is a separate exact count of the factors in every (a,b) enumeration. If B(x) counts nonempty branches with one specified incoming color, the slots give B=x(1+B)^(d−1), while x(1+B)^d counts vertex-rooted trees. Write Bₖ for its branch coefficients and Vₖ for the vertex-rooted coefficients. A rooted color-preserving automorphism fixes the neighbors by their colors and hence fixes every vertex. An unrooted tree can therefore have a single nonidentity automorphism only by exchanging its two centroids. For even k the number Sₖ with this symmetry is the product of d and the branch coefficient at k/2, by using identical branches on the two sides of the central edge. For odd k put Sₖ=0. Counting inequivalent roots in each free tree gives Uₖ=Vₖ/k+Sₖ/2 for the number of free colored trees. Polynomial convolution checks the counts for Q and R separately at every block size. The table counts their products before identification of repeated fine diagrams.

For comparing characters the first program labels each fine diagram around its n-cycle C. For any word w, the histogram of the displacement of w along C gives the fixed-point counts of Cᵏw for all k, up to the fixed sign convention on k. The second program starts from another order of the three colors, then filters by cycle lengths of words. Cycle lengths are determined by the fixed-point counts of their powers, successively subtracting the contribution from shorter divisors. Equality of full characters implies equality of every tested statistic. The fixed-width hashes only collect possible matches. A collision retains additional diagrams. The programs use exact color-tree encodings for isomorphism. Neither filter can split a true equivalence class. The two programs separately retain exactly the same pairs after relabeling cyclically, with no bucket of size three.

For completeness the [Python verifier](verify.py) checks that each remaining pair really has equal representations. With both cycles labeled as addition by one, an intertwiner of C has the circulant form Tᵢⱼ=f(i−j). For a source generator p and a target generator q the additional equations are f(i−j)=f(q(i)−p(j)). The verifier joins these residue classes by union-find. For its resulting subsets O₀,…,Oᵣ₋₁, set f(d)=tʰ when d∈Oₕ. A circulant is invertible exactly when the polynomial ∑f(d)zᵈ is relatively prime to zⁿ−1, by evaluating on the Fourier vectors of the cycle. Assignments t=1,2,… are tested with exact polynomial gcd. Each reported pair produced an integer invertible matrix; direct entries satisfy the three generator identities. The search bound n(r−1)+1 is sufficient when an intertwiner exists. Each n-th root of unity then has at least one nonzero orbital sum, so the determinant as a polynomial in t is nonzero of degree at most n(r−1).

| Tiles | Presentations | Equivalent pairs |
|---:|---:|---:|
| 4 | 12 | 0 |
| 6 | 33 | 0 |
| 8 | 144 | 0 |
| 9 | 30 | 0 |
| 10 | 399 | 0 |
| 12 | 2,082 | 0 |
| 14 | 7,101 | 42 |
| 15 | 1,233 | 0 |
| 16 | 34,772 | 0 |
| 18 | 169,665 | 0 |
| 20 | 843,348 | 0 |
| 21 | 40,248 | 210 |
| 22 | 4,383,678 | 0 |
| 24 | 24,079,122 | 0 |
| 25 | 25,578 | 0 |
| **Total** | **29,587,445** | **252** |

All three-member counts are zero. The proof uses the tree and the bound on the number of colors and tiles. No conjectural classification of imprimitive groups is used.

## Attainment by polygonal Dirichlet drums

Use the triangle with vertices (0,0), (1,0), (12/25,43/50). Color c is opposite reference vertex c. Use these permutations listed in order of color on symbols 0 through 13. Unlisted symbols are fixed and the corresponding edge is Dirichlet.

```text
First     (0 1)(2 11)(3 10)(4 7)(5 6)(8 9)(12 13)
          (2 12)(8 10)
          (0 2)(3 11)(4 8)(5 7)
Second    (0 1)(2 5)(3 4)(6 13)(7 12)(8 9)(10 11)
          (2 6)(8 10)
          (0 2)(3 5)(7 13)(8 12)
```

Each generator permutes the two parity blocks. Both groups have order 56,448 by GAP and SymPy. The product cycle, computed by applying the colors in the displayed order, maps i to i+1 modulo 14. An unsigned Tᵢⱼ=f(i−j) uses the coefficient vector

```text
(1,2,4,2,4,2,4,2,1,2,1,2,4,2).
```

Gauge by the bipartition of each tree to obtain the signed Dirichlet transplantation. Both the direct integer calculation and GAP give signed determinant 5,612,016,960 and all three signed identities. The [form argument](../criterion.md) gives the full continuum isospectrality with multiplicity.

Develop the two trees by ordinary edge reflection starting with tile zero. Exact rational coordinates show that each pair of triangles is separated in interior by an edge line of one of them. In each development 13 whole sides are paired and the 16 exposed edges traverse one simple polygonal boundary, with nonadjacent boundary segments disjoint. Thus these are connected regular-open Euclidean domains. Their squared diameters are respectively 25123645525568/1211762763625 and 2618775825301657/156154995312500, in the disjoint intervals (20,21) and (16,17). A second calculation by homogeneous reflection matrices agrees. This distinguishes the domains under all plane rigid motions. Exact geometry and signed transplantation (not included) · Separate GAP calculation (not included)

As a numerical check, 32 uniform subdivisions per triangle side gave the first three finite-element eigenvalues 9.76911540, 10.55699498 and 14.42146490 on each polygon. One stiffness assembly used basis-function gradients and the other cotangents. Exact matrix transplantation establishes the continuum result. The degree-14 abstract pairs appear in Herbrich; the role of this polygonal witness is to certify attainment of the bound. [Herbrich, §5.1 and Table 5](https://arxiv.org/abs/1111.6789)

```sh
python solution/imprimitive_trees/verify.py
OPENBLAS_NUM_THREADS=1 python solution/imprimitive_trees/witness.py --fem
gap -A -q solution/imprimitive_trees/witness.g
```

Complete two-program output (not included) · Witness output (not included)
