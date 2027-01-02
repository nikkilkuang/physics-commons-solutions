# Short bases and the pair of least planes at a possible further local minimum

Suppose that \(H\) is an ambient local minimum of the third-weight finite part, outside the two D orbits. Use the physical Euclidean realization of the corresponding lattice \(L\) and its dual \(L^*\). In each orientation separately there is a full integral basis whose five squared lengths satisfy the componentwise upper bounds
\[
 (1.4523,\ 53/32,\ 7/4,\ 29/16,\ 11/6).
\]
The same bounds hold for the five successive squared minima. Every vector of squared length at most \(24/11\) has coordinates in \(\{-1,0,1\}\) in the basis dual to the indicated opposite short basis. In particular every pairing between any two successive-minimal frames is ternary, including when a frame has index two. [All-height systole interval](local_density.md) · [All-height area interval](least_plane.md)

## Integral bases in the two orientations

Take an integral projected-shortest basis with squared pivots \(p_i\) numbered from one. The lowest and highest pivot obey \(73/64<p_1<1.4523\) and \(p_5<64/73\), since the last coordinate dual vector has squared length \(1/p_5\). Each adjacent pair satisfies \(4p_{i+1}\ge3p_i\). The first two and first three prefix covolumes both exceed \(17/16\), the latter by unimodular duality. The tail starting at \(i\) has first squared minimum \(p_i\) and squared covolume \(1/(p_1\cdots p_{i-1})\). The rank-four, rank-three and rank-two Hermite inequalities give \(p_i^{6-i}p_1\cdots p_{i-1}\le4,2,4/3\) at \(i=2,3,4\), respectively. These are necessary at every height under the present local-minimum hypothesis. [Hermite constants and lift geometry](frame_lengths.md)

For two preceding adjacent projected coordinates with squared pivots \(p,y\), the second basis vector has shear \(0\le x\le1/2\) after a sign choice. Size reduction and the shortest first vector give \(x^2\ge (1-y/p)_+\). The triangle made from the two basis vectors and zero has squared circumradius
\[
 \frac{p+(y-px(1-x))^2/y}{4}.
\]
The fundamental parallelogram is tiled by this triangle and its half-turn. Its vertices supply nearest-lift cost at most this squared circumradius. A single preceding pivot costs at most its quarter by rounding. For each column, partition the earlier coordinates into consecutive blocks of size one or two. Round from the last block towards the first. Earlier basis vectors preserve the already fixed projected components. Taking the least upper bound over these partitions gives an integral lift with squared length at most its own pivot plus the accumulated costs. The lift of each column differs from its original by an integer combination of earlier basis vectors. Choosing one independently in each column therefore still gives an integral basis.

The primary enclosure places the five pivots on a \(2^{-28}\) mesh. A product contractor, the determinant equality, the three Hermite bounds and \(4p_{i+1}\ge3p_i\) retain the whole feasible subset. The independent one uses four pivots and their reciprocal product for the fifth. It upper bounds the two-coordinate circumradius through a lower endpoint for \(p x(1-x)\) and enumerates the block partitions directly. The two traversals close in 6,789 and 4,171 nodes. The length of the first vector itself has the previous strict upper bound 1.4523. All indices attain their displayed bound strictly from the side below. Successive minima are bounded by the prefix maxima since the first \(j\) columns are independent. The integrality and Cauchy–Schwarz claims now follow from \((24/11)(11/6)=4\). [Integer traversal](local_frame_lengths.py) · [Second traversal](audit_frame_lengths.py) · [Integer result](data/local_frames/integer_lift.json) · [Arb result](data/local_frames/arb_lift.json)

## Both least binary planes at once

Mark any least-area plane \(P\) on the primal side and any least-area plane \(Q\) on the reciprocal side. Both are saturated because dividing out a nonsaturated index would lower area. Choose a Gauss basis in each, with squared lengths \(a\le b\) and inner product \(c\in[0,a/2]\). Their areas will be denoted \(A,D\). If \(q\) is the squared systole on the side with area \(A\), project off a shortest primitive line. The resulting rank-four lattice has squared covolume \(1/q\) and shortest squared length at most \(\sqrt2 q^{-1/4}\). Lifting a shortest projection gives a plane, hence \(A^2\le\sqrt2 q^{3/4}\). The product ceiling \(q q^*<199/100\) gives
\[
       1< A D < \sqrt2 (199/100)^{3/8}<1831/1000 .
\]
The first bound uses both area floors. For each reduced binary basis one has \(b\le A^2/a+a/4\). This function decreases on \(q\le a\le2A/\sqrt3\), so \(b\le\sqrt2 q^{-1/4}+q/4<53/32\). The last function is convex and both endpoints of the allowed closed systole interval pass the strict upper test. Its normalized upper half-plane coordinate \(x+iy=(c+iA)/a\) has \(0\le x\le1/2\), \(x^2+y^2\ge1\), and \(\sqrt3/2\le y\le2^{1/4}q^{-5/8}<281/256\). [Local product ceiling](product_exclusion.md) · [Scalar upper endpoints](data/local_frames/plane_pairings.json)

Write \(B\) for the two-by-two pairing matrix in those bases. Its entries are ternary and its determinant has absolute value at most one, the latter by Cauchy–Schwarz for the two bivectors. Reverse both vectors in one basis if necessary and take the first nonzero entry of \(B\) positive. Put
\[
 T(x,y)=\frac{1}{y}\begin{pmatrix}x^2+y^2&-x\\-x&1\end{pmatrix}.
\]
The two normalized Gram inverses are \(T(x,y),T(z,w)\). The matrix of inner products of the two orthonormalized frames has both singular values at most one because it is an orthogonal projection between subspaces. If \(M=T(x,y)^{1/2}B T(z,w)^{1/2}\), its squared singular values thus lie in \([0,AD]\), and their product is \((\det B)^2\). Therefore
\[
 \operatorname{tr}\bigl(T(x,y)B T(z,w)B^t\bigr)
 \le AD+\frac{(\det B)^2}{AD}
 <\frac{1831}{1000}+\frac{1000(\det B)^2}{1831}.
\]
For rank two use monotonicity of \(s+1/s\) when the larger squared singular value \(s\ge1\). For rank at most one use its single nonzero value or zero.

Of 41 sign-normalized ternary matrices, four fail the determinant test and nine further matrices fail this trace inequality on the two normalized Gauss regions. There remain **28 necessary positions**, twelve with zero determinant and sixteen unimodular. The zero matrix is included. At each of the nine excluded matrices the integer test expands the trace numerator, after multiplication by \(yw\), as the sum of squares of
\[
 y w B_{11},\quad y(zB_{11}-B_{12}),\quad
 w(xB_{11}-B_{21}),\quad xzB_{11}-xB_{12}-zB_{21}+B_{22}.
\]
The last expression attains both extrema at vertices on a rectangle. The integer cells, divided by 256 in each coordinate, enclose both complete Gauss regions. The second traversal directly multiplies interval matrices on a different rational subdivision. For every surviving matrix there is a saved rational point satisfying the relaxed binary-shape and trace inequalities. Realizability by an ambient local minimum is open. [All matrices and witnesses](data/local_frames/plane_pairings.json) · [Interval matrix replay](data/local_frames/plane_pairings_recheck.json)

For these positions the integral relative placement of the two **unbased** planes depends only on the rank \(r\) of \(B\). In fact their restriction pairing has every nonzero Smith invariant one. For rank one this follows from any nonzero entry being a unit, and for rank two from the unimodular determinant. Choose a basis of \(P\) and one of \(Q\) putting this restriction in Smith form. Extend the first to an integral basis of \(L\) and subtract appropriate combinations of its first \(r\) vectors from the three complementary basis vectors so that the first \(r\) covectors in \(Q\) vanish on that complement. The rest of \(Q\) lies entirely in the dual of the complement and is saturated there by saturation of \(Q\). An integral basis change among the complementary three vectors now makes it a coordinate sublattice. Thus in suitable coordinates \(P=\langle e_1,e_2\rangle\) and \(Q\) is generated by \(e_1^*,\ldots,e_r^*\) and the first \(2-r\) covectors from \(e_3^*,e_4^*,e_5^*\). Determinant minus one gives the same Gram congruence after multiplying all five basis vectors by minus one. The 28 positions preserve the reduced binary markings as additional information.
