# Sharp maximum of two for a mirror tree with two primitive blocks

**Theorem.** Consider a common pure-Dirichlet mirror transplantation of connected embedded plane drums. Use one connected reference tile, ordinary mirror ports and disjoint tile interiors. The common colors may be arbitrarily numerous. Suppose the crossed edges on one drum, counted with multiplicity, form a tree, and its action on the tiles preserves two blocks of size $d\ge2$. Suppose the subgroup stabilizing one block acts primitively on its $d$ tiles. The sharp uniform maximum is **two**. A noncongruent pair in this class must have **14, 26 or 30 tiles**. The 14-tile polygons below attain two.

The obstruction already holds for the unsigned permutation diagrams of the trees up to color-preserving bijection. The two-block action on the actual tiles is imprimitive. The result applies at every degree and includes ordinary mirror trees with holes in their reference tiles. Its direct use for PC-011581 is to exclude producing a third drum by using different primitive transplantations on the two blocks. [Dirichlet criterion](../../criterion.md) · [Sharpness witness](../result.md#attainment-by-polygonal-dirichlet-drums)

## The index-two stabilizer

Let $F$ be the free product of one group of order two per color. The orientation of the Euclidean charts converts a signed Dirichlet intertwiner into an intertwiner of ordinary side permutations. Equality of their characters fixes the number of transpositions of each color. In every connected partner their sum is one less than the common number of tiles, so its crossed edges also form a tree. In any fixed order the product $C$ of the colors is a full cycle. Indeed, expand each color into its disjoint transpositions. Each successive edge joins two components of the preceding forest and merges the corresponding two cycles.

Number the tiles along $C$. If there are $b$ invariant blocks, they are the residue classes modulo $b$ and their indicator span is $\operatorname{Fix}(C^b)$. Conversely a permutation preserving that subspace permutes the individual blocks, since the image of each indicator is an indicator of the same cardinality. Thus the set of possible block counts is identical across the family. A partition within one of the two blocks invariant under its stabilizer transports to the other block and defines an $F$-invariant refinement. A proper refinement of the two-block partition has $2e$ blocks for some $1<e<d$, and every such invariant partition refines it by the residue description. Hence the primitive-fiber hypothesis passes to all partners. [Full-cycle and block argument](../result.md)

The two blocks are interchanged by just one color $s$. If two colors interchanged them they would already contribute $2d$ edges. Connectivity requires at least one. The character on $\operatorname{Fix}(C^2)$ identifies $s$ on every diagram. Denote by $H$ the common index-two subgroup of $F$ preserving each block. For each other color $t$, the elements $t$ and $sts$ generate $H$ as $t$ ranges over the other letters. This follows by tracking parity of the number of $s$ letters in a returning word. Identify the two blocks by the perfect matching $s$. Contracting these $d$ disjoint edges in the fine tree gives a tree on $d$ vertices. Its side permutations are precisely the restrictions of $t$ and $sts$ to the chosen block. The first keeps the edges on that side of the matching, and the second brings back those on the other side. Consequently their product in any order is a full $d$-cycle. Contracting the matching in an actual drum groups each pair of tiles into one copy of their union along the $s$ mirror. The argument below only needs the colored tree and applies before this geometric interpretation.

The two $H$-actions in a single fine diagram are transitive and exchanged by conjugation by $s$. An $H$-set isomorphism from one chosen block of a fine diagram to either block of a second extends across $s$ to an $F$-set isomorphism. For $h\in H$ this follows on the other block using $shs\in H$; it also commutes with $s$. Thus equivalent choices of anchored blocks cannot account for two different fine diagrams.

## Matching one primitive action in every drum

Write $M$ for the permutation image on one block. If its action is doubly transitive, its complex permutation module is $1\oplus V$ with $V$ irreducible of dimension $d-1$. Indeed the number of orbits on ordered pairs is two, so the squared character norm is two and the trivial constituent has multiplicity one. All the representations in the comparison factor through a common finite quotient of $H$. Equivalence of the full fine modules makes their restrictions to $H$ equivalent. Each such restriction is a direct sum of the modules on its two blocks. Fix $V$ from any doubly transitive member. In every partner one of the two block modules contains $V$. Its dimension and transitivity force that module to be $1\oplus V$. In particular a single, common permutation character can be chosen on one block in *every* member. Equality identifies the kernels because an element fixing all $d$ symbols is detected by trace $d$. We may use the same effective group $M$ for these anchored actions. If the character has at most two transitive $M$-set realizations, the extension across $s$ gives the same bound for the fine diagrams.

For the remaining primitive possibilities we use the classification of primitive permutation groups containing a full cycle, as stated in Müller, Theorem 3.1 (attributed there to Feit). It lists subgroups of $\mathrm{AGL}_1(p)$ of prime degree, the natural alternating and symmetric groups, the natural point groups between $\mathrm{PSL}_k(q)$ and $\mathrm{P}\Gamma\mathrm L_k(q)$, and exceptional actions of $\mathrm{PSL}_2(11),M_{11},M_{23}$ of degrees 11 or 23. The projective groups are doubly transitive because an ordered pair of distinct points has independent representatives, and rescaling a target representative adjusts the determinant to one. The exceptional actions also have rank two. The small check below computes the orbit of a point stabilizer for each. Natural $A_d,S_d$ in degree at least four are doubly transitive. The cyclic action of $A_3$ cannot be generated by involutions. [Müller, Theorem 3.1](https://arxiv.org/abs/math/0110060) · [Exceptional rank check](cases.g)

If no block action is doubly transitive, it follows that $d=p$ is an odd prime. An affine involution is $x\mapsto -x+b$. A transitive group generated by such maps contains two different ones, their nonzero translation product, and therefore the full dihedral group of order $2p$. In every block this group has a faithful irreducible two-dimensional constituent spanned by the rotation Fourier characters with exponents $1,-1$. A reflection exchanges the two characters. Their span is irreducible and no nonidentity rotation or reflection acts identically. This constituent from one block must occur in a block of each partner. Its kernel as an $H$-module contains the partner block kernel and has index $2p$. All the block kernels have this index, so they are equal after the block choice. All index-$p$ subgroups of the resulting dihedral group are conjugate reflections for odd $p$. This gives just one fine diagram in this case.

## Which doubly transitive primitive trees can vary?

Natural symmetric groups contain a single transposition and alternating groups of degree at least four contain a single 3-cycle. Either cycle type makes an equal permutation character solitary by Kammeyer–Kionke, Theorem 1(iii). We use their result on the faithful common finite image. An affine group of odd prime degree generated by involutions is dihedral by the calculation above. Its order $2p$ permits double transitivity only for $p\le3$. Degree two and the other small degrees through five are also checked directly below. [Kammeyer–Kionke](https://arxiv.org/abs/2309.10715)

It remains to bound projective point actions. Discard identities among the return ports. If at most two active involutions generate a transitive group with a $d$-cycle, then it is cyclic or dihedral of order at most $2d$ (for two generators their product is the full cycle by the tree). For a doubly transitive group of degree $d>3$ this is too small since its order is divisible by $d(d-1)$. Assume $r\ge3$ active involutions. With $f_i$ the numbers of their fixed points, the tree edge count gives
$$
\sum_{i=1}^r f_i=(r-2)d+2.
$$
In particular at least one fixes at least $(d+2)/3$ points.

On $d=(q^k-1)/(q-1)$ projective points a nonscalar linear map fixes at most $(d-1)/q+1$. The fixed lines lie in rational eigenspaces and their dimensions sum to at most $k$. Concentrating them in dimensions $k-1,1$ maximizes the sum of their point counts, and a single eigenspace of dimension at most $k-1$ satisfies the same bound. For $q>3$ this is strictly below $(d+2)/3$.

An involution with nonidentity field part requires $q=u^2$ and acts semilinearly with field automorphism $x\mapsto x^u$. From its fixed projective points choose a maximal linearly independent list of representatives. In their span its operator is diagonal followed by this field automorphism. Normalize the first nonzero coordinate of another fixed point to one. Each remaining coordinate then admits at most $u$ choices, since its nonzero values solve a prescribed $(u-1)$st-power equation. Thus the fixed-point fraction is at most
$$
\frac{1+u+\cdots+u^{k-1}}{1+u^2+\cdots+u^{2(k-1)}}=\frac{u+1}{u^k+1}.
$$
For $k\ge3,u\ge2$ this is at most $1/3$. For $k=2$ the required inequality $u+1\ge(u^2+3)/3$ forces $u\le3$. Therefore the projective cases with $q>3$ have only the possible degrees 5 and 10.

For $q=3$ all involutions are linear and the maximum is exactly $(d+2)/3$. The edge count forces $r=3$, with equality for all three. For $k\ge4$ each then fixes an eigenspace of dimension $k-1$ pointwise in projective space. Three such subspaces have a common nonzero vector, contradicting transitivity. Thus $k=2,3$ suffice. For $q=2$, each involution has form $I+N$, $N^2=0$, and fixes $2^{k-\operatorname{rank}N}-1$ points. This is below $d/2$, so $r=3$. The edge count now reads
$$
\sum_{i=1}^3 2^{k-\operatorname{rank}N_i}=2^k+4.
$$
Since $\operatorname{rank}N_i\le\lfloor k/2\rfloor$, the left side is divisible by eight for $k\ge5$ and the right side is not. Only $k=2,3,4$ remain.

## Small degrees and sharpness

The possible remaining degrees including the exceptions are $2,3,4,5,7,10,11,13,15,23$. We used the two separately implemented exhaustive subgroup-action comparisons of the [small-degree proof](../../small_degree/result.md), regenerating just these degrees. Within its lists of nonisomorphic actions of equal character, transitivity on ordered unequal pairs selects exactly the following model identifiers. Both procedures compare the color-preserving canonical actions as well as counting them. GAP class representatives and direct multiplication of permutations separately test the presence of a full cycle and count the transpositions of each involution. The rank computations for the three exceptional primitive groups use the original generators in Python and a point stabilizer in GAP. [TransGrp catalogue](https://github.com/hulpke/transgrp) · [Driver](verify.py) · [Transcript](verification.txt)

| Degree | Catalogue model | Order | Actions with the character | Full cycle | Possible transposition counts |
|---:|---:|---:|---:|:---:|:---|
| 7 | 5 | 168 | 2 | yes | 2 |
| 11 | 5 | 660 | 2 | yes | 4 |
| 13 | 7 | 5,616 | 2 | yes | 4 |
| 15 | 47 | 2,520 | 2 | no | 6 |
| 15 | 72 | 20,160 | 2 | yes | 4, 6 |

At degree 11 at least three contributing involutions cost at least 12 transpositions, more than the ten tree edges. The first degree-15 model lacks the full cycle. This leaves only the stated fine degrees $2d=14,26,30$, with at most two realizations of each anchored character. The [14-triangle pair](../result.md#attainment-by-polygonal-dirichlet-drums) has the displayed two parity blocks. The index-two stabilizer acts transitively on seven points, so the action on a block is primitive. Exact signed matrices and the two different squared diameters certify isospectrality and noncongruence. This proves sharpness.

Run from the package root with a C++17 compiler, GAP with TransGrp, Python and SymPy.

~~~sh
python solution/imprimitive_trees/two_blocks/verify.py
# witness.py (the 14-tile attaining pair) is not included in this package
~~~

The proof uses the published full-cycle classification and the explicit small-degree catalogue, together with the index-two reduction. [Submission note: the December 2026 Zenodo note (S. Bouchebaba, "Isospectral drums with four-sided tiles", doi:10.5281/zenodo.25591479), read after the run, proves (its Theorem 2) that the sixteen tree-like BCDS pairs are the only transplantable pairs in which one pattern is tree-like with a primitive gluing group. It treats pairs only and says nothing about three drums; for imprimitive gluing groups it only cites Herbrich's pairs obtained by substitution.] The two-block result above does not require that note. Search and sources (not included)
