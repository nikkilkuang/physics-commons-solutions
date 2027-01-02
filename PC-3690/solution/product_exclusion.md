# A product bound at any additional global minimizer

Let the reference orbit be \(D_5^*\) for the third-weight series and \(D_5\) for the Wilson coefficient. At any other global minimizer the product of the primal and dual **squared** systoles satisfies
\[
                           q_H q_{H^{-1}} < 49/25 .
\]
The comparison here uses necessary conditions at a global minimum. The earlier, smaller high-product region has a separate pointwise and local-minimum theorem. [Earlier region and chart geometry](dual_peak.md)

## Physical matrix and vertex sets

Put \(p_0=49/25, h=11313/8000, l=p_0/h\). Assume an additional global minimum with product at least \(p_0\). By the reviewed opposite-systole cutoff its primal squared systole \(q\) belongs to \([l,h]\). Use a perfect chart for the primal metric. The A-root chart has product at most \(5/3\). In the other two charts write \(A\) for the *coordinate matrix* in the vertex computation. For D this is the Euclidean physical matrix. For the extension it is the bilinear form compressed by the rank-five matrix \(K=(e_1-e_6,\ldots,e_5-e_6)\). If \(B\) is the Euclidean basis for the reference perfect lattice, put \(D=B\) in the D chart and \(D=K^tB\) in the extension chart. The basis \(B\) in the latter formula includes the rational factor \(1/3\) from the second fundamental weight. Put \(J=D^{-t}\). Then
\[
                 H=q J^t A J,\qquad H^{-1}=q^{-1}D^t A^{-1}D,
                 \qquad \det A=4/q^5 .
\]
Indeed in the extension chart \(KJ\) is the physical dual basis to \(B\) in the sum-zero space. In either case \(|\det D|=2\). Both rational coordinate matrices are in the verification code. [Opposite-systole bound](opposite_trace.md) · [Bases](product_geometry.py)

The relevant portion of the D chart is contained in the image of a product of two polytopes. The matrix \(M\) has diagonal one and its ten off-diagonal entries obey \(-\sum_{i<j}s_i s_j M_{ij}\le1/2\) for sixteen row signs up to the common sign. Its 56 vertices were enumerated from all nonsingular ten-constraint systems in the earlier proof. The second factor is the simplex \(d\ge0,\ \Delta=\sum_i d_i\le 5(2-p_0)/p_0\). Their image is
\[
                 A=(1+\Delta)M-\Delta I+\operatorname{diag}(d).
\]
The ten off-diagonal signs reduce to seven orbits under signed coordinate permutations, of sizes 16, 160, 240, 160, 240, 192 and 16. Closed orthants include every coordinate tie.

In the extension chart \(m\) belongs to the six-vertex ordered simplex of diagonal parameters in the earlier proof. Its sum is four. Write \(v_i\) for the ten unoriented half-sign triples, and \(e\ge0,\ \Xi=\sum_i e_i\le10(2-p_0)/p_0\). In coordinates,
\[
 A=K^t\left[(1+\Xi)\operatorname{diag}(m)
                +\tfrac12\sum_i e_i v_i v_i^t-\tfrac34\Xi I\right]K .
\]
This follows by reversing the definitions of the two corrections to the diagonal form in the extension chart. Each displayed matrix is bi-affine in the two polytope factors. On a product cell it is a convex combination of all matrices at pairs of vertices, using products of any two barycentric representations. The tabulated matrices are positive definite by their exact leading principal minors. Their convex hull therefore lies in the positive definite cone. [Prior derivation of both polytopes](dual_peak.md)

## Convex inequalities

At the hypothetical minimum each expression below is nonnegative when its specified row is used.

1. For integral nonzero \(z\), \(w=Dz\), the dual systole gives \(w^t A^{-1}w\ge p_0\). Use the convex row \(1/p_0-1/(w^tA^{-1}w)\). The reciprocal is the minimum of \(y^t A y\) over \(w^t y=1\).
2. The determinant upper bound gives \((4/l^5)^{1/5}-(\det A)^{1/5}\). Concavity of the determinant root follows by taking the infimum of \(\operatorname{tr}(ZA)/5\) over positive \(Z\) of determinant one, with equality at \(Z=(\det A)^{1/5}A^{-1}\).
3. At each D center take projective radius \(R=9/16\), and at each of the two A extensions take \(R=1/2\). Denote the actual coordinate form of a center by \(C\), where its overall scale is free. The reviewed annuli and endpoint maps give log distance at least \(R\) there. For the logs \(x_i\) of the eigenvalues of \(C^{-1/2}AC^{-1/2}\), \(\sum(x_i-\bar x)^2\ge R^2\). Since \(2\cosh t\ge2+t^2\), every scalar shift satisfies \(\sum_i 2\cosh(x_i+a)\ge10+R^2\). Minimizing the left side in \(a\) gives the convex row
\[
        \operatorname{tr}(C^{-1}A)-
        \frac{(5+R^2/2)^2}{\operatorname{tr}(C A^{-1})}.
\]
For concavity of the reciprocal take the infimum of \(\operatorname{tr}(Y^t A Y)\) subject to \(\operatorname{tr}(C^{1/2}Y)=1\), by matrix Cauchy–Schwarz. The centers in the D chart are its identity, signed triangles and signed pentagons. In the extension chart use the vertices with indices 0, 1 and 5, starting from the equal-entry vertex. Their integral equivalences are proved in the earlier product calculation. [D and extension annuli](opposite_trace.md) · [Endpoint maps](dual_peak.md)
4. In the D chart the normalized physical deformation is \(X=q A/4^{1/5}\). The paired-matrix certificate forces \(\operatorname{tr}(X+X^{-1})>10+17/25\). Use \(h\operatorname{tr}(A)/4^{1/5}+4^{1/5}\operatorname{tr}(A^{-1})/l-267/25\). The trace of the inverse is convex by its variational quadratic forms. [Paired-matrix result](paired_matrix.md)
5. For any supplied rational positive definite \(Z\) and \(T=A\) or \(A^{-1}\), AM–GM gives the row \(\operatorname{tr}(ZT)-5(b\det Z)^{1/5}\), with \(b=4/h^5\) or \(l^5/4\), respectively. The inverse-slot row is convex by positivity of \(Z\). Every supplied matrix is checked for symmetry and positive principal minors.

A nonnegative combination of these rows is convex in \(A\). If the combination is strictly negative at every pair of vertices, Jensen's inequality excludes the entire product cell. The integer multipliers and the identities of their rows are part of each leaf. The choice of the multipliers by floating-point linear optimization has no effect on the replay.

## Finite cover

The proof uses midpoint subdivisions of simplex edges and rational coordinate cuts of the D polytope. A cut retains the inside vertices and intersects each crossing edge with the hyperplane. For the proposal, a pair is an edge precisely when there is no third vertex in its smallest common face. The independent clipping routine instead computes the exact rank of the normals active at both endpoints. Rank at least nine detects a common edge or vertex in the ten-dimensional coordinate space, and distinct crossing endpoints rule out a vertex. Both halves of every split are replayed from the root.

The A-extension tree has 14 leaves. The seven D trees have 6, 17, 22, 59, 44, 26 and 181. The 369 leaves contain 1,743 positive integer multipliers. The replay checked **350,676** weighted vertex inequalities by rational arithmetic and 168-bit Arb enclosures for the determinant roots. The largest upper endpoint divided by the leaf's sum of multipliers was below \(-1.79\,10^{-6}\). This excludes the assumed additional global minimizer. [Certificate trees](data/product_exact196) · [Replay](check_product_cover.py) · [Checked counts](data/product196_check.json)

## The product at an arbitrary additional third-weight local minimum

Suppose that \(H\) is an ambient local minimum of \(\widehat E_3\) outside both D orbits. Then
\[
                  q_H q_{H^{-1}} < 199/100.
\]
This conclusion includes degenerate local minima. For its proof put \(p=199/100,\ h=7267/5000,\ l=p/h\). Assuming the opposite inequality gives \(l\le q_H\le h\) because the two squared systoles are strictly below \(h\). The radius-\(17/32\) exclusion applies to both D centers. The radius-\(1/8\) exclusion applies to both A extensions since \(1/8<151/1024<173/1024\). Each exclusion holds on a full-dimensional ball. [Local D and systole proof](local_density.md) · [D annuli](local_radial_annuli.md) · [Local A-extension proof](extension_local.md)

The perfect-cone cover above applies with this \(p\). Its A-root chart is impossible since \(5/3<p\). For the D and extension charts use the same physical identity \(H=q_HJ^tAJ\) and vertex sets with this new product threshold. Four kinds of necessary inequalities suffice. For any nonzero integral \(z\) the primal inequality is \((Jz)^t A(Jz)-1\ge0\). The dual inequality is \(1/p-1/((Dz)^tA^{-1}(Dz))\ge0\). Since \(\det A=4/q_H^5\), the volume inequality is \(4^{1/5}/l-(\det A)^{1/5}\ge0\). At a listed center with coordinate matrix \(C\), use
\[
 \operatorname{tr}(C^{-1}A)-(5+R^2/2)^2/\operatorname{tr}(CA^{-1})\ge0
\]
with precisely the applicable local radius \(R\). The center identification is invariant under the coordinate change and scalar determinant normalization. These four expressions are convex by the variational formulas above. They involve only local hypotheses. In particular, no upper bound by a D energy occurs.

At every leaf the stored positive integer combination of these necessary quantities has strictly negative maximum over all product vertices. The embedding into the positive cone is bi-affine, so taking arbitrary barycentric combinations of both factors and applying Jensen proves impossibility at every point of the leaf. The same rational cutting rules cover closed faces and simplex boundaries. The extension tree has 41 leaves, and the seven D trees have 8, 14, 17, 31, 25, 21 and 639. In total the replay checks 796 leaves, 2,098 positive multipliers and 606,402 vertex inequalities. The largest normalized upper endpoint is less than \(-1.59\,10^{-5}\). This contradicts \(q_H q_{H^{-1}}\ge p\) on all possible charts. [Eight trees](data/extension_local/product199/) · [Exact clipping and directed vertex replay](check_local_product.py) · [Replay output](data/extension_local/product199_audit.json)
