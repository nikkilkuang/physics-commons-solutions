# Shortest-vector choices in the 23 reciprocal positions

At an additional global minimizer of either objective, choose the two charts in the reviewed 23-position cover. In each metric mark any shortest vector, up to its own sign. There are at most **1,192** simultaneous marked representatives, with the orientation convention in the table. The `remaining` arrays in the three exact files index the explicit vector pairs in the corresponding `_marks.json` files. A remaining pair is a necessary possibility. [Chart conventions and the 23 positions](reciprocal_cones.md) · [Twenty possible pairs in a single chart](shortest_flags.md)

| Ordered chart types | Positions | Representatives before the product test | Excluded | Remaining | Ordered pairs before symmetry | Ordered pairs excluded |
|---|---:|---:|---:|---:|---:|---:|
| D, D | 13 | 1,654 | 847 | 807 | 4,169 | 1,716 |
| D, extension | 6 | 663 | 387 | 276 | 2,358 | 1,103 |
| Extension, extension | 4 | 310 | 201 | 109 | 1,902 | 1,058 |

Here D is the minimum-one perfect chart of type \(D_5\) and extension means \(A_5^{+2}\). The mixed row allows either lattice as the first member. The inequalities used are invariant under exchanging the physical objectives and depend on their previously proved common necessary conditions.

## Integral orbits

Use the column vectors of [the single-chart list](shortest_flags.md), with \(x\) shortest for \(H\) and \(y\) shortest for \(G=H^{-1}\). In the standard coordinates of a chart the reference group sends \((x,y)\) to \((U^{-t}x,Uy)\). Expand each single-chart representative under the full reference group, allowing independent overall signs on the two marks. In the opposite reference, with relative matrix \(W\) as in [the chart census](simultaneous_charts.md), the native coordinates of the reversed pair are \((W^{-t}y,Wx)\). Keep a pair in the first list precisely when this reversed pair occurs in the second. The subgroup preserving both charts is represented by the first reference transformations satisfying \(U(W^tP_2W)U^t=W^tP_2W\). Even if only a subgroup were used, taking its orbits would still give a cover. For each recorded representative the independent calculation enumerates its entire orbit, verifies disjointness, and verifies exact equality of their union with the intersection just specified. It starts with the physical half-coordinate and third-coordinate representatives of the single-chart audit, separately conjugating the signed permutations into integral coordinates. Ties of shortest vectors are allowed throughout. [Orbit generator](joint_marks.py) · [Separate physical-coordinate census](check_marked_products.py)

## Incompatibility test

Write \(H=\sum_i c_i v_i v_i^t, G=\sum_j d_j z_j z_j^t\) and \(g_{ij}=c_i d_j\). All coefficients are nonnegative. Put \(R_i=(v_i^t x)^2, S_j=(z_j^t y)^2\), \(a=39/32\), \(b=49/25\). The two marked lengths are \(q=\sum c_iR_i\) and \(r=\sum d_j S_j\). The reviewed bounds imply \(a^2<qr<b\). Since \(5=\operatorname{tr}(HG)=\sum_i c_iG[v_i]=\sum_j d_jH[z_j]\), the inequalities \(r\sum_i c_i\le5\) and \(q\sum_j d_j\le5\) hold. Each rank-one positive summand of \(H\) is bounded by \(H\), so \(c_iG[v_i]\le1\). Likewise \(d_jH[z_j]\le1\), giving \(g_{ij}\le1/a^2\). Finally there are 25 scalar equalities in
\[
            \sum_{ij}g_{ij}(v_i^tz_j)v_i z_j^t=I.
\]

For any integral vector \(w\ne0\), \(H[w]-q\) and \(G[w]-r\) are nonnegative. Multiplying the former by any \(d_j\), the latter by any \(c_i\), or one primal difference by one dual difference gives necessary linear inequalities in the products. Cauchy–Schwarz for the inverse metrics gives \(rH[w]\ge(w^ty)^2\) and \(qG[w]\ge(w^tx)^2\), also linear in the products. These facts supply every inequality used in the files. In particular the stored large integer test directions for Cauchy–Schwarz are allowed without a length or primitivity restriction.

Take a nonnegative integer linear combination of the recorded inequalities and any signed integer combination of the equalities. Write its left-hand side as \(C+\sum_{ij} T_{ij}g_{ij}\) with the right side zero. Its upper bound throughout the containing coordinate box is
\[
               C+a^{-2}\sum_{ij}\max(T_{ij},0).
\]
A strictly negative value excludes the pair. The replay uses arbitrary-size integers after scaling the two product thresholds by 25,600, and exact rational arithmetic at the final box bound. It checks the ray indices against physically enumerated root directions and the exact unimodular opposite change of basis. Altogether 105,520 positive multipliers enter the exclusions. The least decisive normalized upper endpoint across the three families is less than \(-1.1459\times10^{-6}\), with normalization by the sum of the integer inequality weights. Five initial dyadic certificates were inconclusive after rounding. They were regenerated with more precision and the same full rational test. Both third-weight and Wilson global questions retain interior possibilities in this list. [Root/root records](data/simultaneous/D5_D5_marked_check.json) · [Mixed records](data/simultaneous/D5_A5plus2_marked_check.json) · [Extension records](data/simultaneous/A5plus2_A5plus2_marked_check.json)
