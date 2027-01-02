# Domain for a possible additional unrestricted global minimum

Suppose that \(F\) attains its absolute minimum at a lattice outside its proposed orbit. Write \(q_0=79/64\) for the third-weight function and \(q_0=159/128\) for Wilson. In both the lattice and the reciprocal lattice the squared systole is greater than \(q_0\). Let \(A\) be the least **unsquared** area found on either side. Then
\[
             151/128<A<327/250,\qquad
             \min(\lambda_1(L)^2,\lambda_1(L^*)^2)\ge 4A^4/9 .
\tag{1}
\]
The last inequality is the rank-four section estimate: the section orthogonal to a shortest line of squared length \(q\) has covolume \(\sqrt q\); its normalized minimum plane area is at most \(\sqrt{3/2}\), whence \(A\le q^{1/4}\sqrt{3/2}\). Both orientations must be tested when the physical energy distinguishes \(H\) from \(H^{-1}\). [Marked shortest-line estimate](quotient_heat.md) · [Area and complementary-section proof](paired_sections.md)

## Choosing the triangular coordinates

Take a saturated least plane in a side that realizes \(A\), reduce its binary basis, and extend it to an integral basis. Independently take a successively shortest projected basis in the ternary quotient. By integral column additions reduce every Gram–Schmidt shear into \([-1/2,1/2]\), processing each new column from its last preceding row to its first. Changing the sign of successive basis vectors makes the four adjacent shears nonnegative. None of these operations changes the chosen plane. An orientation-reversing change of basis can be multiplied by \(-I_5\) with the same congruence. This gives \(G=N^t\operatorname{diag}(p_i)N\), with \(N\) unit upper triangular, \(\prod p_i=1\), and indices \(0,\ldots,4\).

The first two pivots satisfy \(p_0p_1=A^2,\ p_0\ge q_0,\ p_1\ge3p_0/4\). Hence \(p_0\le 2A/\sqrt3\) and \(p_1\le A^2/q_0\). Wedging a lift of any nonzero quotient vector with the marked plane gives an integral three-vector, whose covolume is at least \(A\) by duality. Its norm is \(A\) times the length of the projection. Thus \(p_2\ge1\). The ternary reduction gives \(p_3\ge3p_2/4,\ p_4\ge3p_3/4\). Since \(p_2p_3p_4=A^{-2}\), one has \(p_2\le4/(3A^{2/3})\) and \(p_3\le2/(\sqrt3 A)\). The last dual basis vector has squared length \(1/p_4\ge q_0\). The four product cuts on index sets \(01,234,2,23\) follow from these identities. The original encompassing box used the weaker \(q_0=39/32\); the directed input audit checks all fifteen endpoints and all four product inequalities against these formulas. [Root data and check](check_marked_pivot.py)

## Forward and reverse projected shortest lengths

Project away rows and columns earlier than \(i\) in the primal triangular description. For \(i=0\), every nonzero physical vector has squared length at least \(q_0\). For \(i=1\), wedging any nonzero projected vector with the first column gives an integral plane of area at least \(A\), so its projected squared length is at least \(A^2/p_0=p_1\). For \(i\ge2\) its lower bound is \(p_i\) by the ternary basis choice. In particular the adjacent-column inequality \(p_{i+1}\ge(1-N_{i,i+1}^2)p_i\) applies even at \(i=1\). At \(i=0\) the same adjacent-column inequality concerns the second basis vector of the **binary** reduced plane. It does not require the first column to be shortest in the whole lattice.

In the reciprocal description, project away the last \(4-i\) basis vectors. The resulting rank-\(i+1\) lattice is the reciprocal of the primal prefix, since the respective bases pair to the identity and projection deletes the final coordinates of \(N^{-t}\). Write \(V_i^2=p_0\cdots p_i\). Under Hodge duality a projected dual vector of squared length \(u\) gives an integral primal \(i\)-vector of squared norm \(V_i^2 u\). In the relevant prefix, every nonzero vector of exterior codimension one is a multiple of a primitive sublattice blade. At \(i=1\) the primitive primal line has squared length at least \(p_0\) within the binary plane. At \(i=2,3\) the primitive plane or three-section has covolume at least \(A\). Thus the successive **lower bounds** in the reverse tests for \(i=1,2,3,4\) are
\[
               1/p_1,\quad 1/p_2,\quad 1/(p_2p_3),\quad q_0.
\tag{2}
\]
The third equals \(p_0p_1p_4\) by the determinant. The implementation can take the larger of two separately rounded lower bounds for it. [Flag implementation](pivot_marked_flag.hpp) · [Complementary minor checks](check_marked_algebra.py)

For a nonzero suffix or prefix with entries \(0,\pm1\), minimize the free coefficient of the pivot over the integers. Its squared length is
\[
                  V+w_i\|z\|_{\mathbb R/\mathbb Z}^2.
\]
In the forward flag \(V=\sum_{j>i}p_j(Nv)_j^2,\ w_i=p_i,\ z=\sum_{j>i}N_{ij}v_j\). In the reverse flag put \(y_j=v_j-\sum_{h<j}N_{hj}y_h\) for \(j<i\); then \(V=\sum_{j<i} y_j^2/p_j,\ w_i=1/p_i,\ z=\sum_{j<i}N_{ji}y_j\). The sign of \(z\) in the free component is immaterial. Both formulas are necessary lower-length tests by the forward argument or (2). An interval upper bound \(V_+\) and an upper bound on \(w_i\) give a lower bound on \(\|z\|\) when the pivot's length goal exceeds \(V_+\). Intersect the range of \(z\) with the hull of the corresponding periodic intervals. Each participating shear can be isolated after subtracting an interval for the other terms; in the reverse recurrence its multiplier \(y_j\) is divided out only when its interval avoids zero. The flag code rounds the elementary operations outward.

For clarity, with \(r\) an upper bound on \(\|z\|\), the forward goal \(p_i\) gives \(p_i\le V_+/(1-r^2)\). Reverse goals \(1/p_i\) give \(p_i\ge(1-r^2)/V_+\). The \(i=3\) reverse goal instead gives \(p_3V_+\ge1/p_2-r^2\). A positive residual with \(V_+=0\) is impossible. For the absolute goal \(q_0\) use \(w_i r^2\ge q_0-V_+\). The implementation may relax the common absolute goal to \(79/64\). Finally any positive remainder in \(V\), after paying for the pivot and all other squared components, contracts the one remaining pivot with the sign appropriate to \(p_j\) or \(1/p_j\). This proves all the projected flag contractions including ties.

## Mixed-plane phases and exterior coordinates

For a primitive binary vector \(u\) and nonzero ternary vector \(v\), let \(M[v]\) be the projected squared length and \(b[u]\) the binary squared length. The pure binary phase is \(\phi=\det(u,Xv)\), where \(X=N_{[0,1],[0,1]}^{-1}N_{[0,1],[2,3,4]}\). Minimizing over all binary lifts gives squared area \(b[u]M[v]+A^2\|\phi\|^2\). Hence \(\|\phi\|\ge\sqrt{\max(0,1-b[u]M[v]/A^2)}\). The four binary test vectors \((1,0),(0,1),(1,1),(1,-1)\) are primitive. For each linear relation of three signed vectors or three signed phases the sum of the three circle distances is at most one, as is seen by ordering the three sites on the circle. Lower bounds on two distances therefore give an upper bound on the third. Lifting \(v\) also imposes the vector floor, with both possible nearby choices of its second binary coordinate and a nearest first coordinate. [Mixed-plane formula](projected_phase.md) · [Interval operations](pivot_least.hpp)

For a selected nonzero integral plane or rank-three blade \(z\), its squared covolume divided by \(A^2\) is
\[
             \sum_{|I|=p} ((\wedge^p N)z)_I^2\,
                      \prod_j p_j^{\mathbf1_{j\in I}-\mathbf1_{j<2}} \ \ge 1 .
\]
The signed complement of an integral plane gives a rank-three blade. Norms of nonsaturated blades obey the same lower bound. The code applies the elementary row shears in increasing row index; the resulting left product is precisely \(N\) because each later row's elementary matrix times each earlier one has zero cross term. In the exterior representation each update replaces one index, with the sign from the intervening indices. The interval sum bounds the entire expression from above. Every unmarked pivot occurs with exponent zero or one, and both marked pivots occur with exponent zero or minus one. This permits a one-pivot contraction by collecting the terms that contain it. A shear half-interval is discarded only after the entire expression on that half has upper bound below one. [Exterior implementation](pivot_wedge.hpp)

## Successive ranks over the field of two elements

The already established successive-vector theorem gives integral bases in both orientations for a global minimizer outside its proposed orbit. At the four respective squared-length cutoffs \(11313/8000,53/32,111/64,16/9\) their reductions modulo two have ranks at least \(1,2,4,5\). The first cutoff uses the independent, sharper bound on the systole. For every binary subspace \(S\) of dimension \(d<r\), at least \(r-d\) distinct unoriented integral vectors of length within the cutoff have parity outside \(S\). This follows by taking successive independent vectors of the basis modulo \(S\). The 373 proper binary subspaces in the program have rank counts \(1,31,155,155,31\), independently obtained by row-echelon enumeration. [Successive length bounds](frame_lengths.md) · [First cutoff](opposite_trace.md) · [Basis proof](unequal_frame.md)

The triangular enumeration bounds the previously determined components by intervals. If its partial sum has lower bound \(s\) and the next coefficient has lower weight \(w\), all still possible integers lie in the outwardly rounded interval \(-[\delta] +[-\sqrt{(c-s)/w},\sqrt{(c-s)/w}]\) at cutoff \(c\). Both orientations use their corresponding triangular recurrences. The final sign convention keeps one of \(v,-v\). Direction zero never contributes. Thus the rank inequalities may use any upper bound per listed vector on its length-threshold indicator.

For an upper bound \(U\) on squared length \(Q\) and \(U>c\), one such bound is \((U-Q)/(U-c)\), and the constant one is another. With log pivots and shears written as their centers plus \(\Delta\), the code supplies an affine upper bound on \(-Q\). For every component \(y\) and any proposed dyadic scalar \(b\), \(-w y^2\le b^2/w-2by\). Use the centered linear expansion of the triangular component, paying \(2|b|\) times its remainder. For \(1/w\), the exponential Taylor remainder is bounded above by half its largest value times the square of the log radius. Adding the resulting affine inequalities gives the proposed bound, with the guards discussed in the arithmetic check. If \(U\le c+1/128\), the code uses one directly. A nonnegative sum of enough indicators is necessary for each parity-space quota. Filtering which quota rows to use can only discard necessary tests. [Rank and phase rows](pivot_marked_affine.hpp)
