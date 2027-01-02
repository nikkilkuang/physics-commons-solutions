# Simultaneous perfect coordinates at a competing minimum

Put \(a=39/32\). For the third-weight series choose the orbit of \(D_5^*\), and for the Wilson coefficient choose that of \(D_5\). Consider a global minimizer distinct from the chosen orbit. Both \(H\) and \(G=H^{-1}\) have squared systole greater than \(a\). Both lie in translates of the \(D_5\) or \(A_5^{+2}\) perfect cones. These two restrictions were proved using the energy and stationarity of the respective objective. [Systole floor](polarized.md) · [Exclusion of \(A_5\)](graph_minima.md)

The following finite list is a necessary condition in the unrestricted fourteen-dimensional problem. In the table \(D=D_5\), \(T=A_5^{+2}\). One may exchange \(H,G\) when reading the family names. The first two filters apply to both objectives in both orientations.

| Chart types | Finite Gram keys before trace test | After trace test | Ruled out by the two hulls and length or trace inequalities | Still possible after these tests |
|---|---:|---:|---:|---:|
| \(D,D\) | 3,551 | 266 | 64 | 202 |
| \(D,T\) | 2,563 | 282 | 149 | 133 |
| \(T,T\) | 1,419 | 269 | 141 | 128 |

A key specifies a unimodular relative coordinate matrix, modulo source isometries and target equivalence. In the equal-type rows the table retains the order of the two metrics. A surviving key asserts only that the stated tests permit it. The complete keys, relative matrices, and rational inequalities are supplied. [Data](data/simultaneous/) · [Enumeration](simultaneous_charts.py) · [Physical-coordinate replay](check_simultaneous_charts.py) · [Hull verifier](check_chart_intersections.py)

## Two traces

In the first chart let \(P\) have shortest squared length one and use its integral coordinates. In these coordinates the minimum-one reference for the second chart is \(R=W^t Q W\) with \(W\) integral unimodular. Its minimal rays are \(W^{-1}u\) for \(u\) minimal for \(Q\). Write
\[
 H=\sum_i c_i v_iv_i^t,\qquad G=\sum_j d_j z_jz_j^t,\qquad z_j=W^{-1}u_j .
\]
Here \(c_i,d_j\ge0\). Thus \(t=\operatorname{tr}(PH)=\sum_i c_i\le 5/q_G\), since \(5=\sum_i c_iG[v_i]\). Likewise \(s=\operatorname{tr}(RG)\le5/q_H\). By the nuclear-norm Cauchy inequality
\[
 \operatorname{tr}\sqrt{P^{1/2}RP^{1/2}}
 =\|P^{1/2}R^{1/2}\|_*
 \le\|P^{1/2}H^{1/2}\|_F\,\|H^{-1/2}R^{1/2}\|_F
 =\sqrt{ts}<160/39 .
\]
Indeed the nuclear norm maximizes the trace paired with an orthogonal matrix, and each trace satisfies Frobenius Cauchy–Schwarz. Reversing metrics in second-chart coordinates replaces \((P,Q,W)\) by \((Q,P,W^t)\). The sign of \(\det W\) can always be changed by replacing \(W\) by \(-W\).

Write \(u_i>0\) for the singular values in the norm on the left. Their product is \(\sqrt{\det P\det Q}=g^5\). To bound \(\sum u_i^2=\operatorname{tr}(PR)\), maximize it on the compact set with fixed product and sum at most \(160/39\). A nonscalar maximizer uses the sum constraint, since spreading two distinct entries inversely with fixed product increases both sums. At a nonscalar constrained maximum the gradients of the sum and log product are independent. Each \(u_i\) satisfies the same quadratic \(2u_i^2-\lambda u_i-\mu=0\). Thus for some \(k=1,\ldots,4\) the two values are \(g h^{-(5-k)}\) with multiplicity \(k\) and \(g h^k\) with multiplicity \(5-k\). Both sums are increasing for \(h\ge1\). The scalar point is included at \(h=1\). Directed bisection in the first implementation, and rational upper bisections for \(g,h\) in the replay, give the integer trace caps used below. The reference determinants are \(1/8\) and \(81/512\).

## Relative integral positions

Let \(B_D\) have first four rows \([I_4\ \ 0]\) and last row \((-1,-1,-1,-1,2)\). With \(K=(e_1-e_6,\ldots,e_5-e_6)\), let \(B_T\) have first four columns \(3K_{\cdot i}\) and last column \((2,2,-1,-1,-1,-1)^t\). The minimum-one Gram matrices are \(P_D=B_D^tB_D/2\) and \(P_T=B_T^tB_T/12\).

For a \(D\) source take the five columns \(y_i\) of \(W B_D^t\). Twice the Frobenius sum above is \(\sum_i Q[y_i]\). For a \(T\) source take the six centered points with column matrix \(W B_T^t/3\). Set \(\delta_{ij}=Q[x_i-x_j]\). Then \(\sum_{i<j}\delta_{ij}=8\operatorname{tr}(PR)\), since the six points have zero sum. Choose a vertex of smallest incident distance sum as base vertex. Its five differences \(y_i\) have total \(Q\)-norm at most \(\sum_{i<j}\delta_{ij}/3\), the average incident sum. Any vertex permutation preserves the extension lattice, since its physical vectors are the sum-zero integer vectors all of whose coordinates are congruent modulo three.

With \(d_Q=2,4\) for the two targets, enumerate integer columns by weight \(d_Q Q[y]\). The total integer limits for the five columns are respectively \(22,42,53\) in table order. Each individual weight is at most its total limit minus \(4d_Q\). After fixing the base vertex and order, the two template matrices with columns \(y_i\) at \(W=I\) are \(L=B_D^t\) and \(L=B_T^t K/3\). Both have determinant of absolute value two. In these bases \(2L^{-1}\bmod 2\) has five identical nonzero rows, respectively \((0,0,0,0,1)\) and \((1,1,0,0,1)\). Hence a column array \(Y\) equals \(WL\) with \(W\) unimodular exactly when \(|\det Y|=2\) and the sum of its columns is zero modulo two. Signs and column order preserve these tests. The \(D\) source identifies signed permutations of its five columns. The \(T\) source tries all sixteen relative sign assignments and tests the full edge sum and minimal incident condition.

One implementation enumerates sorted unoriented columns, pruning only under the target stabilizer of the chosen prefix. For completeness consider the lexicographically least sorted tuple in its target orbit. An allowed stabilizer moving its next entry to a lower one would produce a smaller sorted tuple. The symbols for a \(D\) source are the fifteen entries of the column Gram matrix times \(d_Q\), canonically ordered under signed permutations. For a \(T\) source use the fifteen edge lengths squared times \(d_Q\), ordered under six-point permutations. The first key determines the column Gram. The second determines the centered Gram by \(-J\delta J/2\), \(J=I-\mathbf1\mathbf1^t/6\). Equal keys give a real target isometry matching the arrays up to source symmetries. This isometry is integral in target coordinates, since both arrays arise from a unimodular \(W\) on the same template. Thus it preserves the target cone. A target isometry or the common sign on all six points preserves the key.

The independent enumeration generates physical target columns directly. For \(D\) they are integer vectors of even coordinate sum. For \(T\) they are sum-zero integer six-vectors in one congruence class modulo three in all entries. In each case the given basis spans that set. For the latter, dividing a vector by three gives the root lattice plus the order-three cosets generated by \(B_{T,\cdot5}/3\), and \(3(B_{T,\cdot5}/3)\) together with the first four roots generates the fifth root as its coefficient there is \(-1\). The replay anchors a least-weight column in each physical symmetry orbit, then loops over all four other columns and uses integer Bareiss elimination. For the \(D\) source the squares \(u_i^2\) are the eigenvalues of the integer Gram divided by \(2d_Q\). For the \(T\) source they are the five nonzero eigenvalues of \(-3J\delta J/8\), with \(\delta\) here in unscaled squared lengths. The replay uses exact characteristic polynomials and sign variation after rational translation to count the roots above each endpoint. Descartes' rule is exact here because the translated polynomial is real rooted and its constant term is nonzero (apply it to positive and negative arguments). The root enclosures decide every comparison strictly.

## Necessary conditions in the two rank-one hulls

Put \(A=H/t\), so that \(\operatorname{tr}(PA)=1\). The first cone puts \(A\) in the convex hull of \(v_iv_i^t\). For the opposite cone the cofactor identity is
\[
 \operatorname{adj}G=\sum_{|I|=4}\Big(\prod_{j\in I}d_j\Big)b_I b_I^t,
 \quad (b_I)_k=(-1)^{k+1}\det (z_I)_{\widehat k},
\]
where the four columns are restricted to the four rows other than \(k\), in fixed order. This follows by Cauchy–Binet on each matrix minor, also when some \(d_j\) vanish. As \(\det G=1\), normalization by \(t\) puts \(A\) in the hull of \(b_I b_I^t/P[b_I]\) for the nonzero normals. Only their lines matter. In the standard opposite chart generate primitive normals \(n\) and use \(W^t n\) in common coordinates.

Every nonzero \(z\in\mathbb Z^5\) gives \(A[z]\ge a^2/5\), and \(\operatorname{tr}(RA^{-1})=ts\le25/a^2\). For each rational symmetric \(J_0\) the positive matrix \((J_0-A^{-1})A(J_0-A^{-1})\) gives
\[
 \langle J_0 R J_0,A\rangle +25/a^2-2\operatorname{tr}(J_0 R)\ge0 .
\]
Use \(\operatorname{tr}(PA)=1\) to absorb constants into the linear forms. Let \(L\) be any nonnegative integer combination of these length and reciprocal-trace forms. For any symmetric \(K_0\), a feasible \(A\) must satisfy
\[
 0\le\langle L,A\rangle\le
 \max_i\langle L+K_0,v_iv_i^t\rangle+
 \max_I \frac{\langle -K_0,b_I b_I^t\rangle}{P[b_I]} .
\]
Each excluded row has a strictly negative right side with exact rational arithmetic in one of the two orientations. The replay regenerates the first rays and opposite normals in physical coordinates. Four \(D\)-root orthogonality equations identify coordinates up to signs or force them to zero. When their rank is four, a null vector therefore has entries \(0,\pm1\) up to a common scalar. In the extension, orthogonality to a minimal direction in the sum-zero space is orthogonality to \(e_i+e_j\). The replay computes all four-equation nullspaces there. Only verified separators enter the table. [Exact arithmetic](check_chart_intersections.py)
