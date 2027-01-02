# A single-edge reflection double of a primitive mirror tree is determined by its transplantation character

**Theorem.** Let a finite connected diagram have one involution per named color. Count every transposition as an edge with its multiplicity. Suppose the edges form a tree on $2b$ tiles, $b\ge2$, and the color action preserves a system of $b$ two-element blocks. Suppose its induced action on the $b$ blocks is primitive. Every transitive diagram with the same permutation character on all color words is color-preservingly isomorphic to it. The number of colors and $b$ are unrestricted.

Consequently an embedded pure-Dirichlet plane drum of this kind has **only congruent partners** in a common ordinary mirror transplantation. This includes doubling a primitive tree of tiles across one exposed tile side when it is the sole joining edge. The theorem concerns the prescribed transplantation. Additional symmetries or spectral coincidences outside that setting are allowed by PC-011581. The two-element blocks here are the pairs of tiles exchanged by reflection of the whole double. The complementary case of two blocks of arbitrary primitive size can have distinct partners. [Two-block theorem](../two_blocks/result.md) · [Signed plane criterion](../../criterion.md)

The proof also gives a test for imprimitive quotients. Fix the marked color $c$ determined below. If the subsets of quotient tiles fixed by conjugates of colors other than $c$ distinguish all quotient tiles, the same uniqueness conclusion holds.

## Recovering the quotient and the one changed port

Let $F$ be the free product of the order-two color groups. The character determines the tile count and the transposition count of every generator. Every connected partner is therefore a tree. The product $C$ of all colors in any fixed order is a full cycle. Indeed, expanding each color into its disjoint transpositions gives the edges of a tree in a linear order. Each new transposition joins distinct previous components, merging their two permutation cycles.

In the cyclic numbering along $C$, a $C$-invariant partition into $b$ pairs is the partition into residues modulo $b$. Its block-indicator span is $\operatorname{Fix}(C^b)$. A permutation preserves this span exactly when it permutes the pairs, since their indicators are its minimal nonempty indicator vectors. A common character supplies an invertible intertwiner for the ordinary permutation representations of the common finite image of $F$. It takes this fixed subspace onto its counterpart. The pairs are therefore blocks for every partner, and their quotient diagrams have equal characters.

A nonloop quotient edge requires two fine edges, a matching between its two blocks. Connectedness requires at least $b-1$ quotient edges. More would exceed the $2b-1$ fine edges. Therefore the quotient $Q$ is a tree. Label the two tiles in each block consistently along its unique quotient paths. All crossed quotient edges now act without changing the sheet. Precisely one fine edge remains. It exchanges the two sheets at one quotient tile $x$ fixed by a color $c$. All other fixed ports stay fixed. Thus the fine diagram is determined by the labeled $Q$ and the marked port $(c,x)$. The difference between the fine transposition count and twice the quotient count recovers $c$ in every member, even when $c$ acts as the identity on $Q$.

On sheet sums the fine permutation representation is the ordinary quotient representation. On sheet differences it is a signed quotient representation $V_x$. Every quotient crossing has positive sign. Among all fixed generator entries the only negative one is the $c$ entry at $x$. These two spaces are respectively the $+1$ and $-1$ eigenspaces of $C^b$. The product acts as a $b$-cycle on the quotient and changes sheets once around that cycle. Thus all partners have equivalent signed difference representations as well.

## Recovering fixed-point observations from the two characters

Write $P$ for the quotient permutation representation and $V$ for the signed difference representation. On quotient symbols both have the same underlying action. If a color $j$ differs from $c$, every fixed entry of $V(j)$ has positive sign. Conjugating by any signed permutation transports fixed entries with the same sign. Thus for $t=h j h^{-1}$ every fixed entry of $V(t)$ is positive. For $s=g c g^{-1}$ there is precisely one negative fixed entry, at $g x$.

The two ordinary permutations $P(s)$ and $P(t)$ are involutions, including the possibility of an identity. A symbol $a$ is fixed by their product exactly when $s a=t a$. The integer
$$
D(s,t)=\frac{\operatorname{tr}P(st)-\operatorname{tr}V(st)}{2}
$$
counts the symbols fixed by $P(st)$ where the sign of the product is negative. If $s a=t a=d\ne a$, then $s d=t d=a$. The signs of a signed involution in the two directions of a transposition agree. Thus $a,d$ contribute either zero or two to $D$. Among the remaining symbols both involutions fix the individual symbol. Their sign product is negative only at $g x$, and only if $t$ fixes it. We obtain the integer parity identity
$$
D(gcg^{-1},h j h^{-1})\equiv
\mathbf1_{h j h^{-1}\,g x=g x}\pmod 2,\qquad j\ne c.
$$
Equivalently $2D(s,t)$ is the fine permutation trace of $C^b st$, because the sheet exchange fixes sheet sums and negates sheet differences. This is the signed version of the paired-fixed-point count used for point involutions in Kammeyer and Kionke, Proposition 6. It uses both characters supplied by the complete diagram. [Kammeyer–Kionke](https://arxiv.org/abs/2309.10715)

Associate to each tile $a$ the list of truth values for all observations $t a=a$, where $t$ ranges over the $F$-conjugates of the colors different from $c$. Equality of lists gives an invariant partition since acting by $u$ conjugates each test to $u^{-1}t u$, another test. If the quotient has an unmarked color that fixes some tiles and moves others, its own fixed set separates at least two lists. Primitivity therefore makes every list distinct. More generally, distinct lists alone suffice.

For every $g\in F$ the parity identity gives the same list at $gx$ in the source and at $gx'$ in the partner. Both actions are transitive. If the source has $b$ distinct lists, the partner must realize every one and has exactly $b$ tiles, so its lists are also all distinct. It follows that $gx\mapsto gx'$ is a well-defined bijection and is $F$-equivariant by construction. It maps the marked port to the marked port and therefore lifts to a color-preserving isomorphism of the two doubles.

## The case without a partial unmarked color

An unmarked quotient color which moves tiles then moves all $b$ of them, consuming $b/2$ transpositions. At most one such color occurs in a quotient tree of $b-1$ edges. For odd $b$ there are no fixed-point-free involutions at all. In that case $c$ alone would have to connect the quotient, impossible for $b>2$.

For even $b>2$, at most two colors act nontrivially, including $c$. A connected tree with at most two active involutions is an alternating path. Their product is a $b$-cycle and each inverts this cycle under conjugation, since both are involutions. The actions preserve the residue classes modulo every divisor of $b$ in cyclic numbering. An even $b>2$ therefore contradicts primitivity. A single active involution cannot connect more than two tiles. For $b=2$ the quotient has just one transposition. The marked color fixes a tile and hence is a different color acting as the identity. Both choices of the marked tile are exchanged by the automorphism swapping the two quotient tiles. The transposition color and the marked color are recovered from the two transposition counts, so the double is again unique.

Finally, on an embedded plane mirror tree the chart orientations conjugate each signed Dirichlet gluing matrix to minus its ordinary permutation matrix. A common transplantation gives the character equality used above. Once a color-preserving bijection has been found, the isometry matching one tile chart must match all the others by following their genuine shared reflections. It carries the whole domain onto its partner. This proves the geometric assertion, including a partner not initially specified as a double. [Dirichlet form argument](../../criterion.md)

## Verification and scope

The proof uses integer traces and primitivity and has no finite-group catalogue dependency. The accompanying check constructs signed and ordinary matrices on the quotient. A separate check acts on the actual doubled tiles and extracts positive and negative characters using the central sheet exchange. It checks the fixed-point parity formula on conjugates from both the published seven-tile propellers and sampled imprimitive donors. The numerical counts in its transcript concern these checks only. [Verification](check.py) · [Output](verification.txt)

~~~sh
python solution/imprimitive_trees/edge_doubles/check.py
~~~

Multiple joining edges and arbitrary isospectralities outside the common transplantation are still possible routes for PC-011581. An additional arXiv query on reflection doubles and Neumann windows returned zero records. [Submission note: the December 2026 Zenodo note (S. Bouchebaba, "Isospectral drums with four-sided tiles", doi:10.5281/zenodo.25591479), read after the run, proves (its Theorem 2) that the sixteen tree-like BCDS pairs are the only transplantable pairs in which one pattern is tree-like with a primitive gluing group. It treats pairs only and says nothing about three drums; for imprimitive gluing groups it only cites Herbrich's pairs obtained by substitution.] The doubled diagram here has an imprimitive action on its tiles. Saved query (not included) · Literature record (not included)
