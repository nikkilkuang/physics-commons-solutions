# A competing global minimizer must have a shorter plane than either D form

In either of the two global-minimum problems put \(A=\min(d_2(H),d_2(H^{-1}))\), where here \(d_2\) denotes the **covolume**, in length-squared units, of a least-area integral plane. If a global minimizer is inequivalent to the proposed orbit for its objective, then
\[
                      151/128<A<327/250=1.308 .
\]
The left endpoint is the earlier area estimate. At both D orbits \(A=\sqrt3\,4^{-1/5}>327/250\). Thus the upper area cutoff separates every possible additional global minimizer from both D forms. It uses stationarity and comparison with the D value through the hypotheses retrieved below. [Lower endpoint](least_plane.md) · [Existing all-minimizer upper bound](projected_phase.md)

Let \(L\) be the determinant-one lattice and \(L^*\) its dual in the common Euclidean space. Choose shortest vectors \(u\in L,w\in L^*\) of squared lengths \(q,r\). At an additional global minimizer,
\[
 39/32<q,r<11313/8000,\qquad p=qr<49/25.
\]
The choice of tied shortest vectors is arbitrary. Their signed integer pairing is 0 or, after a sign change, 1 since \(p<4\). Assume \(A\ge A_0=327/250\). A primitive dual vector of squared length \(r\) cuts out a rank-four section \(S=L\cap w^\perp\) of covolume \(\sqrt r\). One can complete a basis of its kernel by a vector pairing to one, at perpendicular height \(1/\sqrt r\). Every integral two-plane in \(S\) has area at least \(A_0\). Put \(G\) for a Gram matrix of \(S\), so \(G/r^{1/4}\) has determinant one and its least area is at least \(A_0/r^{1/4}\). Use the known four-dimensional binary Rankin bound \(\gamma_{4,2}=3/2\) on **squared** area at determinant one. It gives \(r\ge4A_0^4/9\). Exchanging the two lattices gives the same bound for \(q\). The value and normalization of this classical constant are taken from (1.2)–(1.4) and Table 1 of the cited article. [Rankin constants](https://arxiv.org/abs/2501.08105) · [Systole limits](opposite_trace.md) · [Product limit](product_exclusion.md)

## Orthogonal shortest vectors

If \(u\cdot w=0\), project \(S\) perpendicular to \(u\), obtaining a ternary lattice \(T\) of covolume \(\sqrt{r/q}\). Project \(L^*\cap u^\perp\) perpendicular to \(w\). The result is \(T^*\). Indeed complete \(u\) to a basis \((u,z_1,z_2,z_3)\) of \(S\) and append a lift of pairing one with \(w\). The middle vectors of the dual basis lie in \(u^\perp\). Their projections pair as the identity with the projections of the three \(z_i\), and these are bases on both sides. Wedging a lift of any nonzero projected vector with the shortest vector shows that the squared systoles of \(T,T^*\) are at least \(A_0^2/q,A_0^2/r\). After normalization to determinant one the respective lower bounds are
\[
      \frac{A_0^2}{q^{2/3}r^{1/3}},\qquad
      \frac{A_0^2}{q^{1/3}r^{2/3}} .
\]
Both exceed \(121/100\) since \(A_0^6>(121/100)^3(49/25)(11313/8000)\).

To exclude this ternary possibility use its triangular projected-shortest basis. The form is
\[
 a(i+xj+yk)^2+b(j+zk)^2+k^2/(ab)
\]
with \(0\le x,z\le1/2,\ |y|\le1/2\). Its inverse has value \(i^2/a+(j-xi)^2/b+ab(k-zj+(xz-y)i)^2\). Projected length reduction gives \(b\ge3a/4\) and \(1/(ab)\ge3b/4\). Thus \(121/100\le a\le4/3\), \(3(121/100)/4\le b\le9/8\). On each box, use the thirteen unoriented nonzero vectors in \(\{-1,0,1\}^3\). If any primal upper norm is below the lower endpoint of \(a\), or either side has an upper norm below the required floor, exclude the box. Include the two nearest-lift tests for the second and third projected pivots. The first calculation uses unbounded integers with endpoints at denominator \(2^{24}\). The second uses Arb, enlarges the initial rectangle and changes the split order. Both cover it, including ties. [Integer ternary tree](check_orthogonal_pair.py) · [Arb replay and exact join](check_paired_sections.py)

## Sections at a pairing of one

Now \(L=\mathbb Zu+S\). Let \(K\) be the form on the **same integral coordinate group** as \(G\), obtained by orthogonally projecting \(S\) into \(u^\perp\). Thus \(K=G-aa^t/q\), with \(a_i=\langle u,s_i\rangle\) in the chosen basis. The dual projected lattice is \(S'=L^*\cap u^\perp\), so \(\det K=1/q\). The generalized eigenvalues of \((K,G)\) are \(1,1,1,1/(qr)\), by the rank-one difference and determinant. Use the affine-invariant distance \(d(J,M)^2=\sum_i\log^2\lambda_i(J^{-1}M)\), invariant under congruence and inversion. Its triangle inequality follows from the trace metric on the positive symmetric space. The normalized forms \(G_0=G/r^{1/4}\) and \(K_0=q^{1/4}K\) therefore satisfy
\[
                     d(G_0,K_0)=\frac{\sqrt3}{2}\log(qr).
\]

The table provides balls about integral copies of the normalized \(D_4\) form for the two applicable sections. In a row with parameter \(h\) standing for \(r\) or \(q\), the normalized section has least area at least \(A_0/h^{1/4}\), which is at least the tabulated lower endpoint. The upper distance bound in each row is strictly less than \((\sqrt3/2)\log h\) throughout that row. Details of the finite check follow.

| Squared length \(h\) | Lower area used | Distance bound | Integer tree nodes | Alternate nodes |
|---|---:|---:|---:|---:|
| \([4A_0^4/9,1.35]\) | 1.21345 | 0.226 | 14,879 | 18,825 |
| \([1.35,1.38]\) | 1.20680 | 0.258 | 47,723 | 56,839 |
| \([1.38,1.40]\) | 1.20247 | 0.277 | 117,451 | 138,241 |
| \([1.40,11313/8000]\) | 1.19946 | 0.290 | 275,221 | 322,947 |

The normalized dual of \(D_4\) is isometric to \(D_4\), as directly verified below. The table applied to \(S,S'\), with inversion of the second distance, places \(G_0,K_0\) in balls about copies \(P_1,P_2\) in the same integral coordinates. If \(P_1=P_2\), the two radius bounds sum to strictly less than \((\sqrt3/2)\log(qr)\), which contradicts the distance equality. If the centers differ, their distance is at least \(\operatorname{arcosh}2\). In fact the unscaled Gram \(J\) displayed below is integral and \(J^{-1}\) has integer diagonal and half-integer off-diagonal entries. For an integral congruence \(J'\), both \(\operatorname{tr}(J^{-1}J')\) and its inverse-direction trace are integers. Unless the two forms coincide, determinant one for the relative operator and strict AM–GM give traces at least five. For relative log eigenvalues \(z_i\), the resulting lower bound on \(\sum_i(\cosh z_i-1)\) is one. But this sum is at most \(\cosh(\sqrt{\sum z_i^2})-1\), term by term in the even series. On the other hand the two ball radii and the known section distance would give \(d(P_1,P_2)<2(0.290)+(\sqrt3/2)\log(49/25)<\operatorname{arcosh}2\). This excludes the second case as well. [Arithmetic and census](data/paired_sections_census.json)

## Binary-plane coordinates in the four-dimensional checks

Mark a least plane of a unimodular rank-four section, of area \(a\). It is saturated. In a basis extending a reduced plane basis, reduce the binary orthogonal projection independently and translate the shear by integers. The metric is
\[
 N_X^t\operatorname{diag}(a B,M/a)N_X,\qquad
 B=F(k,x),\quad M=F(l,y),\qquad
 F(k,x)=\begin{pmatrix}k&kx\\kx&1/k+kx^2\end{pmatrix}.
\]
Here \(0\le x,y\le1/2\), \(k,l\le2/\sqrt3\), each second diagonal is at least its first, and the four entries of \(X\) lie in \([-1/2,1/2]\). A common sign change on the first block lets one take \(X_{11}\ge0\). All four area intervals run from the tabulated endpoint to \(a_* =\sqrt{3/2}\).

For primitive binary \(v,z\), a mixed plane built from horizontal \(v\) and a lift of \(z\) has squared area \(B[v]M[z]+a^2(\det(v,Xz)+j)^2\), where every integer \(j\) is possible. Hence the circle distance of \(\det(v,Xz)\) from zero is at least \(\sqrt{\max(0,1-B[v]M[z]/a^2)}\). With the shortest basis vectors this implies \(kl\ge3a^2/4\), justifying the initial lower coordinate endpoints. For each of \(v,z\) use the four rows \((1,0),(0,1),(1,1),(1,-1)\). Each corresponding phase is linear in the four entries of \(X\), with coefficients \(0,\pm1\). If its distance must be at least \(d\), intersect its range with \(\bigcup_m[m+d,m+1-d]\). Use the hull of this intersection to contract each shear-coordinate interval. The sum of the three distance lower bounds for any three circle sites is at most one; apply this to the sum and difference rows as well. Finally a plane projecting to the full binary group with lift \(X+N=Z\), for an integral matrix \(N\), has squared area
\[
 a^{-2}+\operatorname{tr}(M^{-1}Z^tBZ)+a^2\det(Z)^2 .
\]
Testing any finite list of lifts is sufficient for an exclusion. The tests use lifts with entries of \(N\) in \(\{-1,0,1\}\). They may omit costly or long lifts. An upper bound below \(a^2\) contradicts the marked minimum.

The center has \(k=l=k_*=2/\sqrt3\), \(x=y=1/2\), \(a=a_*\), and
\[
 X_* =\pm\tfrac13\begin{pmatrix}1&-1\\1&-1\end{pmatrix}.
\]
The determinant-one Gram there with the plus sign, after multiplication by \(\sqrt2\), is
\[
 J=\begin{pmatrix}2&1&1&-1\\1&2&1&-1\\1&1&2&0\\-1&-1&0&2\end{pmatrix}.
\]
It is the Gram of \(e_1+e_2,e_1+e_3,e_1+e_4,-e_1+e_4\), an index-two even-coordinate-sum basis in \(\mathbb Z^4\). The block sign realizes the minus choice. If \(V\) is this Euclidean column basis, \(V^{-1}\operatorname{diag}(D,D)V^{-t}\) with \(D=\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)\) is integral unimodular and takes \(J\) to \(2J^{-1}\) by congruence.

For a box-to-center distance use the symmetric trace minus eight, an upper bound for squared log distance by \(2(\cosh z-1)\ge z^2\). Set \(e(k,x)=(k-k_*)^2/(kk_*)+kk_*(x-1/2)^2\) and \(v=(a-a_*)^2/(aa_*)\). With \(Z=X-X_*-N\) for any integral matrix \(N\), the symmetric trace is the sum of the block contribution, including the subtraction of eight,
\[
       4v+(2+v)(e(k,x)+e(l,y)),
\]
and the positive shear contribution
\[
   aa_*\left[\operatorname{tr}(M_*^{-1}Z^tBZ)
          +\operatorname{tr}(M^{-1}Z^tB_*Z)\right].
\]
Both the block formula and the lift determinant are also checked symbolically.

The decisive tree uses fixed-point outer intervals at denominator \(2^{32}\), with signed floor and ceiling in 128-bit integer products, and integer-corrected square roots. Every constructed interval endpoint is checked to have magnitude below \(2^{47}\). Thus raw sums in 64 bits and endpoint products in 128 bits fit their respective signed types. At each node it contracts by the mixed-plane constraints, tests both ball centers, tests index-one lifts and bisects a surviving interval. Every exit needs a strict comparison or an empty intersection. Its separate Python implementation uses a different split order, contraction count and shear rounding. The two trees have 455,274 and 536,852 nodes over the four rows. Their split choices and termination are independent. They share the mathematical identities and were implemented and reviewed by the same author. [Exact integer code](check_four_sections.cpp) · [Alternate tree](paired_four_sections.py) · [Interval and algebraic join](check_paired_sections.py)

For comparison in five dimensions, the least area in unscaled \(D_5\) is \(\sqrt3\), by the Gauss inequality at shortest squared length two, with equality for adjacent roots. In \(D_5^*\) it is one. A reduced binary basis with shortest squared length at least \(5/4\) has larger area. Otherwise the first basis vector is a unit coordinate vector; every independent vector has projection of length at least one on the four remaining coordinates, whether integral or all half-integral. Two distinct coordinate vectors give equality. The determinant-one area scale factors are \(4^{-1/5}\) and \(4^{1/5}\), respectively. This gives the comparison value in the statement.

## Area separation for a third-weight local minimum at arbitrary height

Let \(H\) be an ambient local minimum of \(\widehat E_3\) outside the two D orbits. Its least plane area across both orientations obeys
\[
             A<21/16<\sqrt3\,4^{-1/5}=A(D_5)=A(D_5^*).
\]
The hypotheses needed here are the local bounds \(q,r<h_*=7267/5000\) and \(qr<p_*=199/100\) on the two shortest squared lengths. [Systole caps](local_density.md) · [Product at arbitrary local-minimum height](product_exclusion.md)

Assume \(A\ge a=21/16\) and select any pair of shortest vectors in the two lattices. Their integral pairing has modulus less than two by Cauchy–Schwarz and the product bound. Their quaternary orthogonal sections give \(r,q\ge 4a^4/9\) by the rank-four Rankin bound as above. At pairing zero, the two determinant-normalized ternary projections in the orthogonal-pair construction have squared systoles at least \(a^2/(q^2r)^{1/3}\) and \(a^2/(qr^2)^{1/3}\). Since \(a^6>(1209/1000)^3h_*p_*\), both bounds exceed \(1209/1000\). The integer and Arb reductions at this threshold exclude every ternary form in 2,557 and 3,103 nodes, respectively.

For pairing of modulus one, change the sign of a shortest vector if necessary. The two normalized quaternary matrices on the same integral coordinate group have distance exactly \(s=(\sqrt3/2)\log(qr)\). Use the 28 intervals partitioning \([4a^4/9,h_*]\) at the interior multiples of \(1/200\). For an interval \([l,h]\), the relevant fourth-rank section has normalized plane area at least \(a/h^{1/4}\), rounded downward to an integer number of millionths. All 28 pairs of independent quaternary reductions prove inclusion in a ball of the indicated radius about an integral copy of normalized \(D_4\). The integer comparisons total 1,862,790 visits and the alternate comparisons total 2,277,040. Inversion of the second section preserves distances and the integral orbit of that form. [Individual ball certificates and alternate reductions](data/plane_local_sections/)

It is important to use the **pair** of length intervals. If their lower endpoints have product greater than \(p_*\), the pair is impossible. Otherwise let their respective upper endpoints be \(h_1,h_2\), lower endpoints \(l_1,l_2\), and radii \(R_1,R_2\). Each of the 334 remaining unordered pairs satisfies
\[
 R_1+R_2 < (\sqrt3/2)\log(l_1l_2)\le s
 \quad\text{and}\quad
 s+R_1+R_2\le (\sqrt3/2)\log\min(h_1h_2,p_*)+R_1+R_2
       <\operatorname{arcosh}2 .
\]
The margins exceed 0.0210 and 0.1470. Coincident D₄ centers violate the first inequality by the triangle inequality. Distinct centers violate the second by their integral trace separation. This exhausts both possible pairings and proves the strict upper bound at arbitrary local-minimum height. The inequality at the D values follows also by taking tenth powers, \((21/16)^{10}<3^5/4^2\). [Direct joined calculation](local_area_sections.py) · [Join and margins](data/plane_local_sections/join.json)
