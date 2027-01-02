# PC-11581 · No Dirichlet triple from one common whole-side mirror transplantation on a tree or on at most 47 tiles

**Partial result.** We do not construct three pairwise noncongruent connected planar Dirichlet-isospectral domains,
and we do not bound the general problem. We prove that the construction the problem names, isospectral
transplantation, in its standard form (one common tilewise mirror transplantation) cannot give such a triple in two
classes: when one drum's gluing graph is a tree, at any number of tiles (Theorem A), and when each drum has at most
47 tiles, with any gluing graph (Theorem B). Both statements allow imprimitive gluing groups. The seven-tile
Buser–Conway–Doyle–Semmler (BCDS) pair shows that two drums occur in both classes.

All links below are to files of this package. The proofs are the run's documents, copied with the editorial edits
listed in [`../EDITS.md`](../EDITS.md); this file and [`../README.md`](../README.md) were written for the submission.

## 1. The construction class

Fix a bounded connected open reference tile $T$ in the plane with piecewise smooth boundary and finitely many *named
sides*: straight boundary segments $\sigma_c$ of positive length, with $r_c$ the reflection in the line of $\sigma_c$.
A drum in the class consists of $n$ copies $g_1(T),\dots,g_n(T)$ ($g_i$ Euclidean isometries, the *charts*) such that

1. the copies have pairwise disjoint interiors;
2. for every copy $i$ and name $c$, the segment $g_i(\sigma_c)$ is either glued to exactly one other copy $j$ with
   $g_j=g_i r_c$ (reflection across the whole named segment), or exposed and carries the Dirichlet condition;
3. every physical contact along a named segment is such a gluing ("all physical seams"), and any further boundary is
   Dirichlet;
4. the glued copies form a connected graph, and the drum is the interior of the union of the closed copies.

For each name $c$ the side permutation $p_c$ of $\{1,\dots,n\}$ swaps glued pairs and fixes exposed copies. The
*gluing graph* has one edge for every transposition of every $p_c$; edges of different names between the same two
copies count separately. The signed matrix $A_c$ has entry $+1$ for each glued pair and $-1$ at each exposed copy.
Drums $\Omega,\Omega'$ built from the same $T$ and names (possibly with different $n$ a priori) admit a *common
transplantation* if an invertible real matrix $Q$ satisfies $QA_c=A'_cQ$ for every $c$. Then they are Dirichlet
isospectral, with multiplicities, by the form-domain argument of [criterion.md](criterion.md) (the transplantation
method of BCDS, arXiv:1005.1839, in the matrix form of Herbrich, arXiv:1111.6789). A family admits one common
transplantation if every two members do, with the same $T$ and names.

## 2. Results

**Theorem A (trees, every number of tiles).** Let finitely many named involutions act transitively on finite sets
with the same permutation character on every word, and suppose their transpositions on one of the sets form a tree
(edges of different names counted separately). Then at most two of the named sets are pairwise non-isomorphic.
Consequently, a family of drums in the class of §1 admitting one common transplantation, in which one member's gluing
graph is a tree, contains at most two congruence classes. There is no restriction on the number of tiles, of names or
on the gluing group, which may be imprimitive. The bound is attained by the BCDS seven-tile pair.

*Status:* proved, conditional on Feit's classification of the primitive permutation groups containing a full cycle, as
stated in Müller, arXiv:math/0110060, Theorem 3.1 (this classification uses the classification of finite simple
groups), and on Kammeyer–Kionke, arXiv:2309.10715, Theorem 1(iii). Several finite steps are computer checks (listed in
§4).

**Theorem B (at most 47 tiles).** In the class of §1, a family admitting one common transplantation, with at most 47
tiles per drum, contains at most two congruence classes. Any number of names, cycles in the gluing graph and holes is
allowed. The bound is attained by the BCDS seven-tile pair. Equivalently: a triple in this construction needs at least
48 tiles per drum.

*Status:* computer-assisted proof, conditional on the completeness of the GAP TransGrp catalogue of transitive
permutation groups in degrees at most 47 (TransGrp 3.6.5, with the degree-32 data of hulpke/transgrp at commit
165fc21ff497b24b7a5975582b331e6692ba04f1), and on the auxiliary lemmas listed in §5 with their status.

The number 48 is where the catalogue stops (the degree-48 data are a separate download of about 30 GB), not a
threshold found by the argument. At 49 tiles the purely group-theoretic part of the method no longer excludes
triples: Herbrich's crossings (arXiv:1111.6789, Definition 24 and §5.2, defined for graphs without Dirichlet loops)
turn a transplantable pair of seven-vertex graphs into four pairwise transplantable graphs on 49 vertices. For the
ordinary (permutation) form of the BCDS pair these are four pairwise non-isomorphic transitive actions, with one
permutation character, of one group of order 28,224 on nine named involutions (our check: [`../checks/crossing49.g`](../checks/crossing49.g), output in
[`../checks/crossing49.txt`](../checks/crossing49.txt)). Whether such actions satisfy the plane conditions of §5 is
not addressed here.

## 3. The common reduction (proved)

This is the run's reduction, stated in [criterion.md](criterion.md),
[small_degree/result.md](small_degree/result.md#from-sheets-to-the-complete-list-of-possible-partners) and
[small_degree/through47/result.md](small_degree/through47/result.md#reduction-to-equal-permutation-characters).

- Every genuine crossing reverses the orientation of the chart, so with $D$ the diagonal of chart orientations one
  has $A_c=-DP_cD$, where $P_c$ is the permutation matrix of $p_c$. A common transplantation $Q$ therefore gives
  $D'QD\,P_c=P'_c\,D'QD$: the ordinary permutation representations are equivalent on all words in the names.
- Equal characters give equal kernels (a permutation of $n$ symbols has trace $n$ only if it is the identity), so all
  members are transitive faithful actions of one group $G$ generated by the named involutions, with one permutation
  character.
- An isomorphism of the labeled $G$-sets gives a congruence: match one chart by an isometry and propagate it across
  the genuine seams of the connected gluing graph.

So a triple needs three pairwise non-isomorphic transitive labeled $G$-sets with one permutation character and one
involution generating set, and in addition the plane conditions of §5 on each of them.

## 4. Theorem A: structure of the proof

Main document: [imprimitive_trees/all_degrees/result.md](imprimitive_trees/all_degrees/result.md). On any tree the
product $C$ of the names, each used once, is a full cycle, so block systems are unique at each size and are detected
by the invariant subspaces $\operatorname{Fix}(C^t)$; hence the block structure is common to all partners.

**The primitive case is close to classical.** If the action is primitive, it contains the full cycle $C$, and Feit's
list (Müller, Theorem 3.1) leaves: subgroups of $\mathrm{AGL}_1(p)$ of prime degree, natural $A_n$ and $S_n$,
groups between $\mathrm{PSL}_k(q)$ and $\mathrm{P\Gamma L}_k(q)$ on projective points, and $\mathrm{PSL}_2(11)$,
$M_{11}$ (degree 11), $M_{23}$ (degree 23). Equal-character partners are then the point stabilizers only, except for
the point/hyperplane pair of the projective groups and the two classes of $\mathrm{PSL}_2(11)$; so at most two. The
case analysis is in [wheel_trees/primitive/result.md](wheel_trees/primitive/result.md#counting-the-sector-actions)
(Kammeyer–Kionke Theorem 1(iii) for $A_n,S_n$; a Sylow argument for the projective groups; GAP tables of marks for
the three exceptional groups). This is the point–hyperplane picture behind the BCDS pairs, and it overlaps the prior
work in §6.

**The new content is the imprimitive case**, at every number of tiles and every depth of imprimitivity:

1. Block quotients of a tree are trees; contracting the lifted quotient tree gives the *return letters* on one block,
   which form a tree whose product is $C^t$; an isomorphism of the block-stabilizer sets induces one of the full sets
   ([imprimitive_trees/result.md](imprimitive_trees/result.md#every-case-has-two-smaller-colored-trees),
   [primitive_fibers/result.md](imprimitive_trees/primitive_fibers/result.md#tree-quotients-and-return-generators)).
2. If a minimal block has size greater than two (so the block stabilizer acts primitively on it), there are at most
   two realizations ([primitive_fibers/result.md](imprimitive_trees/primitive_fibers/result.md), using the primitive
   case above and [two_blocks/result.md](imprimitive_trees/two_blocks/result.md#which-doubly-transitive-primitive-trees-can-vary)
   for the doubly transitive projective trees).
3. If the minimal blocks are pairs and the induced action on the pairs has an odd primitive block (possibly all
   pairs), there are at most two ([odd_half/result.md](imprimitive_trees/odd_half/result.md), which uses
   [paired_characters/result.md](paired_characters/result.md) for a normal subgroup acting on pairs).
4. If the pairs lie in four-sheet blocks ($d=2$), the normal closure of $\rho=C^{n/4}$ is abelian, a fixed-port
   count with the tree budget leaves exactly two inverting return names, and the return tree is an alternating path:
   at most two ([all_degrees/result.md](imprimitive_trees/all_degrees/result.md#four-sheet-blocks)).
5. If the pair quotient has an even primitive block of size $d\ge4$, the signed $d$-dimensional module of a block is
   irreducible with a unique signed frame, which forces at most one extension
   ([all_degrees/result.md](imprimitive_trees/all_degrees/result.md#the-local-signed-representation-for-even-primitive-degree-at-least-four)
   and the two following sections; single-edge doubles in
   [edge_doubles/result.md](imprimitive_trees/edge_doubles/result.md)).

Computer checks used by Theorem A (all re-run for this submission, outputs matching the stored ones; commands and
comparison modes in the README): the degree-ten projective case and the four-axis case (`all_degrees/ten.g`, `finite.py`, `four.g`,
`check.py`, `actual.g`); the primitive-fiber examples (`primitive_fibers/check.py`, `check.g`, `physical.g`,
`geometry.py`); `odd_half/small.g`, `check.py`, `actual.g`; the exhaustive TransGrp comparison of subgroup actions in
degrees 2, 3, 4, 5, 7, 10, 11, 13, 15, 23 (`two_blocks/verify.py`); `edge_doubles/check.py`; the class counts for
$\mathrm{PSL}_2(11)$, $M_{11}$, $M_{23}$ (`wheel_trees/primitive/check.g`, GAP TomLib); `paired_characters/check.py`,
`weights.g`, `attaining.g`. The geometric realization of the BCDS pair: `benchmark.py` (exact signed intertwiner,
$\det T=24$), `propeller_geometry.py` (exact coordinates, disjoint interiors, all seams, unequal squared diameters),
`propeller_fem.py` (a finite-element check of the first eigenvalues; numerical only).

## 5. Theorem B: structure of the proof

Main document: [small_degree/through47/result.md](small_degree/through47/result.md).

| Tiles per drum | Method | Document | Status |
|---|---|---|---|
| at most 31 | two separately written enumerations of all equal-character partners of every TransGrp group, GAP low-index check of the 28 models with three or more partners, orientation cuts for the last three | [small_degree/result.md](small_degree/result.md) | computer-assisted |
| 32, gluing group a 2-group | every embedded drum folds along whole supporting lines; exhaustive enumeration of the five-fold doubling lists | [small_degree/binary/result.md](small_degree/binary/result.md) | proof + computer-assisted enumeration |
| 32 with an odd prime dividing the group order (63,789 models), 33–39, 41–47 | two character enumerations over TransGrp, leaving 252 triples of actions at degree 32 and 46 at degree 36 | [small_degree/through47/result.md](small_degree/through47/result.md#exhaustive-range) | computer-assisted |
| 40 | involution generation alone | [small_degree/forty/result.md](small_degree/forty/result.md) | computer-assisted |
| the 252 + 46 triples | the four exclusions below | [through47/result.md](small_degree/through47/result.md#geometry-of-the-remaining-action-triples) | see below |

Auxiliary lemmas and their status:

1. *Plane conditions* (for every selected involution the two sheets of each transposition have opposite
   orientations; two distinct selected involutions share no transposition; the total number of transpositions is at
   most $2n-4$, by planarity of the simple bipartite contact graph; at most two selected involutions are
   fixed-point-free). Proved: [small_groups/result.md](small_groups/result.md#plane-conditions-used-by-the-enumeration).
2. *Degree-32 2-group folding.* Proved, then a computer enumeration of the doubling lists (with the two-mirror angle
   bounds of [cartesian_products/result.md](cartesian_products/result.md#euclidean-and-combinatorial-facts-about-two-colors)).
3. *Degree 40.* A finite group generated by involutions has at most two transitive 40-point sets with a given
   character. Computer-assisted (closure of the involutions in every equal-character family).
4. *Typed tiles* (116 triples at degree 32): a type-preserving transplantation with a common two-type decomposition
   forces the gcd of the type multiplicities to be at least 32. Proved: [typed_tiles/result.md](typed_tiles/result.md);
   the explicit equivariant maps and return actions are checked by computer.
5. *Involution generation* (68 triples at degree 32, 39 at degree 36): the involutions generate a proper subgroup.
   Computer-assisted.
6. *Central rotations* (8 triples at degree 32): a central subgroup acting by rotations with at most 31 orbits
   allows at most two drums. Proved from the 31-tile result: [central_rotations/result.md](central_rotations/result.md).
7. *Simultaneous generating sets* (60 triples at degree 32, 7 at degree 36): no involution set satisfying the plane
   conditions and the axis-side equations generates $G$ in all three actions. Computer-assisted, by two separately
   written searches (Z3, and a direct branch search in C++ without SMT).

## 6. Prior and related work

Classifications and enumerations of transplantable drums exist, and the primitive part of Theorem A overlaps them.
Schillewaert and Thas (arXiv:1108.3650) prove that if the operator group acts 2-transitively on the associated module,
no new transplantable counterexamples occur. Thas (arXiv:1507.01968) classifies Gassmann–Sunada pairs of length
equivalent manifolds with four properties (FF, MAX, PAIR, INV) satisfied by the known planar examples. Giraud and Thas
(arXiv:1101.1239, §IV) survey the construction from finite projective spaces, including the count showing that
tree-like pairs from the point–line incidence of PG(2, q) occur only with three-sided tiles and q = 2 or 3 (7 and 13
tiles). Okada and Shudo (nlin/0105068, §5 and Table 2) enumerated all transplantable pairs with a three-sided building
block and cycle-free gluing up to 13 blocks (7 pairs at 7 blocks, 26 at 13, none at the other sizes) and found that
they coincide with the pairs from Sunada's method; their procedure groups graphs by character spectra, so it would
also find triples ("pairs (or triplets if possible)"), and they report pairs only. Herbrich (arXiv:1111.6789)
expresses transplantability through monomial relations in finite groups, builds new transplantable pairs and tuples
(crossings and substitutions, §5.2; tree-like pairs on 14 tiles with an imprimitive
$\mathrm{PSL}_3(2)\times\mathrm{PSL}_3(2)$ action, against a conjecture of Schillewaert–Thas) and counts by computer
the transplantable pairs with three edge colours up to 15 vertices with uniform loop signs (§5.5, Table 5; Table 4,
with mixed loop signs, stops at 9 vertices). Doyle (arXiv:2006.08736)
reproduces Conway's catalogue of transplantable pairs from small projective groups (sizes 7, 11, 13, 15 and 21).
BCDS (arXiv:1005.1839) list the planar pairs. None of these, as far as we read them, states a bound on the number of
pairwise noncongruent drums in one common transplantation for imprimitive tree gluings at every size, or by tile
count for any number of named sides.

Read after the run (on 2 January 2027): S. Bouchebaba, "Isospectral drums with four-sided tiles", Zenodo,
24 December 2026, doi:10.5281/zenodo.25591479. It constructs two new noncongruent pairs, each made of 15 quadrilaterals
glued along all four sides (from PG(3,2)), and proves (Theorem 2, proof in its Section 5) that a transplantable pair in
which one pattern is tree-like with a primitive gluing group is one of the sixteen tree-like BCDS pairs; it credits the
group theory to Fried, Feit and Müller. With the point/hyperplane duality of §4 (each member of these pairs has only
one partner), that classification gives the primitive case of Theorem A. The note treats pairs only: it
says nothing about three drums and leaves open whether all tree-like transplantable pairs arise from the sixteen by
substitution. For imprimitive gluing groups it only cites Herbrich's examples. Its only search by tile count
(tree-like patterns with at most 8 to 11 tiles, depending on the number of glued sides; not part of its proofs) finds
just the 7-tile pairs.

## 7. What is not claimed

- No triple is constructed, and no bound for the general problem is obtained; the sharp maximum stays open.
- Only one common tilewise mirror transplantation is treated (one tile, whole-side reflection gluings of equally named
  sides). Triples from different dissections or chains of dissections, from non-mirror gluings (half-turns,
  cross-side pairings), from mixed boundary conditions, or from any other mechanism are not addressed.
- Nothing is claimed for gluing graphs with cycles at 48 or more tiles.
- The run's other results are not part of this submission, and their files are not included.

## 8. How this was checked

- The proofs, programs and stored outputs were written by the solving agent (GPT-6.2 Astra in Codex CLI), which also
  wrote self-reviews with the same model; these are not shipped and are not independent checks.
- A fresh-context review by a Claude Code agent (Claude Opus 5.5) re-derived the common reduction, the structure of
  the tree proof (full cycle, block systems, return letters, the cases $d=2$ and even $d\ge4$), the plane conditions
  and the key lemma of the 2-group folding, and compared Müller's Theorem 3.1 with the quoted list. It did not
  re-derive every case of the four sub-documents of the imprimitive proof; the typed-tile and central-rotation lemmas
  were read, not re-derived line by line.
- Replays (Claude Code agents, fresh GAP 4.16.1 with TransGrp 3.6.5 from PyPI, the degree-32 data from the public
  repository, system g++): all commands in the README, from an empty copy of this package; all outputs match the stored
  ones (byte for byte, or up to line breaks, GAP's order of conjugacy classes or the order of parallel output; see the
  README). The review also recounted the family
  sizes of degrees 2–13 with its own GAP program.

## 9. Reproduction

See [`../README.md`](../README.md) for requirements and commands, and [`../verify.sh`](../verify.sh), which runs them
from an empty copy and compares the outputs.
