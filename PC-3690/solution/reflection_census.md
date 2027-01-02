# From the ten-dimensional comparison to the two marked orientations

Let \(F\) be either objective, \(v\) its value at the proposed orbit, and \(r_0=3/10\). Consider a putative global minimizer \(H\) outside that orbit, including a second global minimizer of equal value. All the hypotheses on such a competitor are necessary at equality. The full comparison on the nonsplit reflection locus gives a necessary strict displacement from every primitive pairing-two mirror at such a minimizer.

## Integral normal form

Choose primitive \(u\in\mathbb Z^5\), \(v'\in(\mathbb Z^5)^*\) with \(|v'u|=2\), and choose the sign of \(u\) to make the pairing positive. The congruence by \(R=I-u v'\) is induced by \(-R\in SL(5,\mathbb Z)\). Take \(v'x=1\) and put \(K=\ker(v')\cap\mathbb Z^5\). The vector \(u-2x\in K\) has nonzero residue in \(K/2K\) by primitivity. Choose an integral basis \(k_1,\ldots,k_4\) in which that residue is \(k_4\). Swapping an odd coordinate into position four, then adding multiples of the first three basis vectors to the fourth, suffices. Now take \(y=(u-k_4)/2\). As \(v'y=1\), the vector \(y\) complements \(K\) integrally. In the basis \(k_1,k_2,k_3,y,y+k_4\), the reflection fixes the first three vectors and sends the last two to their exchanged negatives. Either sign of the determinant of the basis is allowed in this odd rank because multiplying the basis by \(-I\) preserves congruences. This gives the nonsplit reflection directly. The matrix has an eleven-dimensional linear fixed space of symmetric forms, which is checked to be exactly the catalogue span. At determinant one the fixed space is ten-dimensional. The integral chart changes for the \(4+1\) real blocks give fifteen representatives. [Integral ledger](audit_reflection_ledger.py) · [Chart proof](real_block_comparisons.md)

## Why there are precisely fifteen encompassing charts

Here is a direct description independent of the catalogue classification. In the integral normal form above, use coordinates
\[
 (z,t)=(x_4-x_5,x_1,x_2,x_3,\ x_4+x_5)\in\mathbb Z^4\times\mathbb Z .
\]
Reflection acts as \((z,t)\mapsto(z,-t)\). The image of the original integral lattice has index two and is given by \(t\equiv z_1\pmod2\). A fixed metric in these coordinates is block diagonal, with an arbitrary positive quaternary block and a positive scalar. Reduce the quaternary metric in the coordinate lattice \(\mathbb Z^4\), taking a shortest projected basis recursively and size reducing it, including ties. This integral basis change turns the parity condition into \(t\equiv b^tz\pmod2\) for some nonzero \(b\in\mathbb F_2^4\). Upper triangular reduction leaves six shears, with three adjacent ones nonnegative after sign choices. The parity condition survives all sign choices. There are fifteen possible nonzero rows \(b\). For each actual chart matrix \(B\) the calculation verifies \(|\det B|=2\) and the row \((b^t,1)\) annihilates its columns modulo two. The two index-two lattices are therefore equal. The fifteen actual rows are pairwise distinct and exhaust the list. Two bases of the same lattice differ by an integral unimodular matrix. This proves surjectivity onto the desired locus, including reduction walls.

Independently check each numerical root as follows. Let \(I\) consist of an initial segment of the quaternary block and optionally the scalar. For nonempty, proper \(I\), its index in the coordinate plane is \(k_I=2\) if the row \((b,1)\) is nonzero on \(I\), and \(1\) otherwise. The squared covolume of the section is \(4^{-|I|/5} k_I^2\prod_{i\in I}p_i\), since each such prefix is invariant under the unit triangular shear. For ranks one through four the weak squared covolume floors are \(q,3q^2/4,3q^2/4,q\), where \(q=19/16\). At ranks three and four this uses the complementary covolume in the reciprocal unimodular lattice. These floors follow from a squared systole at least \(q\) in both orientations and binary Gauss reduction.

Write \(x_i=\log p_i\) and eliminate \(x_5=-\sum_{i<5}x_i\) with one-based indexing. The eight section inequalities and the three adjacent-pivot bounds \(x_{i+1}-x_i\ge\log(3/4)\) give an outer polytope after rounding every right side down to a multiple of \(2^{-48}\). Its recession cone is zero. Indeed the first quaternary log variation is nonnegative by its prefix inequality, the others are no smaller by the three adjacent inequalities, and the scalar variation is nonnegative by the scalar prefix test. The total variation vanishes. Thus every linear extremum occurs at a vertex. The checker solves all nonsingular four-row intersections over the rationals, keeps every feasible one and bounds the five exponentials there using Arb. The 196 vertices across the fifteen polytopes are within the five input pivot intervals of their respective charts. All ninety shear intervals also agree. For each of the 120 product rows the fifth power of the binary64 threshold is compared over the rationals with the fifth power of the required product, before any log rounding. [Parity and root checker](check_reflection_parities.py) · [All fifteen results](data/pivot_charts/radius300_input_checks/parities.json)

## Necessary conditions on the midpoint

Put \(P=H\#(R^t H R)\), the Riemannian geodesic midpoint. Reflection reverses the segment, fixing \(P\). Suppose \(s=d(H,P)\le r_0\). There are two stationary endpoints at the same value. All their squared lengths exceed \(39/32\) and all their plane areas exceed \(151/128\) in both orientations. The two-eigenvalue segment bound and the fourth-derivative estimate give
\[
 q_P\ge \frac{39/32}{\cosh(r_0/\sqrt2)}>19/16,\qquad
 A_P\ge \frac{151/128}{\sqrt{\cosh(r_0/\sqrt2)}}>\frac{19\sqrt3}{32}>1,\qquad
 F(P)\le v+M r_0^4/24
\]
with \(M=399\) for the third weight and \(149\) for Wilson. Here \(q_P,A_P\) denote the smaller squared systole and smaller least plane area across both orientations. The root and every projected reduction inequality of the chart require only the displayed length and area floors, determinant one and the chosen reduced coordinate convention. In particular \(P\) need not be stationary. The paired trace to each integral D center must satisfy
\[
 J(P)\ge6+(119/25)/\cosh(r_0/\sqrt2).
\]
Indeed both endpoint traces exceed \(10+19/25\). In the three unchanged physical directions \(C+C^{-1}\succeq2I\). Averaging the two traces therefore gives at most \(6+(J(P)-6)\cosh(s/\sqrt2)\). [Segment estimate](reflection_transport.md) · [Fourth-derivative correction](interval_filter_audit.md) · [Trace calculation](pivot_comparison.md)

The concerted tests in one chart exclude the above three simultaneous conditions: a discarded box may have impossible geometry, too small a trace to a particular D center, or a rigorous energy lower bound exceeding the appropriate raised threshold. These alternatives are objective-specific when the physical energies differ. Any unresolved box retains both objective tests on reentry. The algebra of the original physical kernels and of their binary trace supports is in the pivot proof. On the additional heat route every omitted residual is nonnegative for \(q_P,A_P\ge1\), and the scalar table includes both orientations' physical slots. Its two base constants are lower endpoints for the transformed scalar constant minus \(v\). The same binary trace construction works for each convex decreasing transformed kernel. The first line of the packet subtracts \(10773/80000\) or \(4023/80000\), respectively, rounded further downward. These are exactly \(M r_0^4/24\). The packet bodies retain their geometric charge labels, weights and tensors. All active base inputs have zero precomputed energy supports. The reduced-domain input is the original midpoint input in this route. [Convex residuals and table proof](marked_convex_heat.md) · [Exact scalar and coordinate audit](check_reflection_coordinates.py) · [Input identification](reflection_heat_input.py)

A complete exclusion on the fifteen charts therefore implies \(s>r_0\) for every primitive pairing-two reflection at a competing global minimizer. In particular
\[
 H[u] H^{-1}[v']>4\cosh^2(r_0/\sqrt2),\qquad
 H[u]+\lambda^2 H^{-1}[v']>4\lambda\cosh(r_0/\sqrt2)
\]
for every \(\lambda>0\), by the exact distance formula and the arithmetic-geometric mean inequality. For the distance identity, conjugate \(R\) to an orthonormal frame at \(H\). The resulting reflection is \(I-ab^t\), where \(a\cdot b=2\), \(|a|^2=H[u]\), and \(|b|^2=H^{-1}[v']\). On the orthogonal complement of their span it is the identity. Its two potentially nonunit singular values are \(\sigma,\sigma^{-1}\) with \(\sigma\ge1\). Their squared sum is \(|a|^2|b|^2-2\), from the trace of the full product with its transpose. Consequently \(|a|\,|b|=\sigma+\sigma^{-1}\), and half the log-Frobenius geodesic distance is \(s=\sqrt2\log\sigma\). The same identity gives zero at a fixed point. This also applies when the coordinate chart marks the inverse lattice. The input bank contains 161 primitive probes in each orientation and 5,940 eligible pairs, all checked by explicit determinant-one-up-to-sign conjugacies to the same integral involution. The maximum absolute entry of the exhibited bases is two. The positive scalar \(4.09033749999\) used by the unrestricted comparisons lies strictly below \(4(1+r_0^2/4+r_0^4/96)\), which is below the exact cosh threshold. [Audit output](data/pivot_charts/radius300_input_checks/reflection_transfer.json) · [Unrestricted rows](marked_arithmetic.md)

The same closed trees also give a pointwise comparison on the entire reflection-fixed locus. A minimum of the restriction exists by properness and closedness, and its ambient gradient is fixed by the group and hence tangent, forcing stationarity. Such a point at energy at most \(v\) outside the target orbit obeys the squared-length floor \(19/16\), the corresponding Gauss and dual plane floors, and \(J>10+19/25\). These follow from the stationary sublevel estimates, without applying a global-minimizer estimate to this point. It obeys the weaker trace and energy tests actually used by the radius-\(r_0\) chart. For closedness, lift a convergent sequence of quotient points to a compact neighborhood of a representative of its limit. A sequence of integral conjugates of the fixed involution stabilizes the lifted metrics. Their columns have bounded Euclidean length by the common lower and upper eigenvalue bounds on this neighborhood, so a subsequence has constant involution. Its limit is fixed by the same integral conjugate. The other ten-dimensional locus splits integrally and is already excluded by the primitive-covolume bound. [Stationary sublevel estimates](sublevel_lengths.md) · [Center traces](stationary_centers.md) · [Split case](stability.md)

## Completed reflection comparison

The first two graph traversals closed all fifteen roots. Their 2,369 records contain 566,827,887 visits. Subtracting the 2,577,476 resumed boxes gives 564,250,411 distinct tree nodes and 282,125,213 terminal boxes. The input ledger matches 40 folders to these same fifteen roots. The four freshly compiled arithmetic programs reproduced all 2,369 production records and all 566,827,887 visits. Each resumed rectangle is re-read in exactly one child range. Following the ranges to the terminal boxes accounts for both objectives on all fifteen initial charts. The final join checks the digests of the compiled programs, scalar tables, packets, initial domains, reports and frontiers against the parent graph and the 40 verified physical inputs.

Consequently the simultaneous midpoint conditions are impossible in every chart. For each objective any competing global minimizer, including one tied with the reference value, obeys the strict primitive-pair displacement bound above. The same comparison gives the stated pointwise inequality on the reflection locus. The subsequent marked-plane comparisons use this result for the full fourteen-dimensional question. [Completed arithmetic replay](data/pivot_charts/full_replay_10_300.json) · [Final reflection join](data/pivot_charts/reflection_conclusion.json) · [Parent and containment checks](check_reflection_graph.py) · [Rooted chart census](data/pivot_charts/reflection_graph.json) · [Input ledger](data/pivot_charts/radius300_input_checks/complete.json)

| Reduced chart | Records | Visits | Resumed boxes | Terminal boxes |
|---:|---:|---:|---:|---:|
| 0 | 43 | 3,703,160 | 2,077 | 1,850,542 |
| 1 | 154 | 35,286,754 | 73,109 | 17,606,823 |
| 2 | 1 | 465,601 | 0 | 232,801 |
| 3 | 223 | 25,842,338 | 466,493 | 12,687,923 |
| 4 | 1 | 273,755 | 0 | 136,878 |
| 5 | 192 | 21,377,129 | 409,612 | 10,483,759 |
| 6 | 1 | 92,683 | 0 | 46,342 |
| 7 | 222 | 93,959,098 | 103,409 | 46,927,845 |
| 8 | 1 | 651,681 | 0 | 325,841 |
| 9 | 464 | 87,542,152 | 292,267 | 43,624,943 |
| 10 | 1 | 921,587 | 0 | 460,794 |
| 11 | 433 | 68,177,210 | 977,431 | 33,599,890 |
| 12 | 1 | 597,631 | 0 | 298,816 |
| 13 | 631 | 226,989,983 | 253,078 | 113,368,453 |
| 14 | 1 | 947,125 | 0 | 473,563 |
