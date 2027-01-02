# Twenty-three pairs of perfect cones cover the remaining global competitors

At a global minimizer of either objective distinct from its proposed \(D\) orbit, one can choose perfect charts for the form and its inverse from the following list. Each entry is a zero-based index in the corresponding ordered file of relative Gram keys and unimodular matrices. The \(D,T\) row allows either metric as the \(D\) member. For equal types both orders have been retained. The matrices determine cones in the original fourteen-dimensional space.

| Pair | Relative positions needed in a cover |
|---|---|
| \(D_5,D_5\) | 0, 1, 2, 3, 4, 6, 9, 16, 38, 40, 45, 89, 161 |
| \(D_5,A_5^{+2}\) | 0, 1, 3, 6, 19, 22 |
| \(A_5^{+2},A_5^{+2}\) | 0, 3, 30, 54 |

The first step in the proof leaves 202, 133 and 128 positions respectively. We eliminate 174, 120 and 121 impossible positions by testing the matrix \(HG=I\) in common coordinates, and then remove 15, 7 and 3 further positions from the required *cover*. The latter positions can contain boundary points already covered by the retained positions. [Initial enumeration](simultaneous_charts.md) · [Full relative matrices and records](data/simultaneous/)

## Inequalities for two decompositions

Use \(a=39/32\) and the notation \(H=\sum_i c_i v_iv_i^t,\ G=\sum_j d_j z_jz_j^t\), with integral rays and \(H^{-1}=G\). Introduce \(\gamma_{ij}=c_i d_j\). Then
\[
     \sum_{ij}\gamma_{ij}(v_i^tz_j)v_i z_j^t=I,\qquad
     0\le c_i,d_j\le 1/a,\qquad 0\le\gamma_{ij}\le 1/a^2 .
\]
For the individual bound, \(c_i vv^t\preceq H\) implies \(c_i G[v_i]\le1\), using \(v=v_i\) and conjugation by \(G^{1/2}\). Each nonzero integral vector has squared length greater than \(a\) in both metrics. The same argument applies on reversal. Every genuine decomposition satisfies each of the following polynomial inequalities, whose terms become affine in the entries of \(c,d,\gamma\).

* Let \(T_c=\sum c_i\), \(T_d=\sum d_j\). Then \(T_c,T_d\le5/a\) and \(T_cT_d\le25/a^2\). Multiply \(5/a-T_c\) by any \(d_j\), or \(5/a-T_d\) by any \(c_i\), to get further nonnegative expressions.
* For any tested nonzero integer vectors \(u,w\), the lengths \(U=H[u]\), \(V=G[w]\) satisfy \(U-a\ge0\), \(V-a\ge0\). Multiply the former by any \(d_j\), the latter by any \(c_i\), or take \((U-a)(V-a)\ge0\).
* For real vectors \(x,y\), \(H[x]+2x^ty+G[y]\ge0\), by expanding \(\|H^{1/2}x+H^{-1/2}y\|^2\).
* For any real square matrix \(L\), \(\sum_{ij}\gamma_{ij}(v_i^tLz_j)^2\ge \pm\operatorname{tr}(L^2)\). The sum is the Frobenius square of \(H^{1/2}LH^{-1/2}\). Pairing this matrix with its transpose proves both signs by Cauchy–Schwarz.

For each case the certificate stores nonnegative integer weights on these inequalities and an arbitrary signed integer matrix on the identity. Add the weighted expressions, and add \(\langle N,HG-I\rangle\). The result is nonnegative at any compatible decomposition. If its affine coefficients are \(k,x_i,y_j,b_{ij}\), its exact maximum on the independent boxes is
\[
 k+a^{-1}\big(\sum_i(x_i)_+ +\sum_j(y_j)_+\big)+a^{-2}\sum_{ij}(b_{ij})_+ .
\]
Every reported maximum is strictly negative. All arithmetic in this test is integral after giving the coefficients common denominator \(39^2 2^{40}\). The terminal division uses exact fractions. In 41 instances the signed matrix on \(HG-I\) alone suffices (12, 8 and 21, respectively). The LP proposals use geometric trial constraints too; the final 415 certificates use only the inequalities displayed above. [Proposal](joint_chart_relax.py) · [Exact reconstruction and sign test](check_joint_charts.py)

## Passing to charts with simultaneous interior points

Every positive matrix lies in the closure of the interior of some perfect cone, and the same holds for its inverse. A pair of arbitrary boundary choices need not arise as a limit of a *single* sequence with simultaneous interiors. Such a choice is also unnecessary. Take a sufficiently small relatively compact neighborhood in the positive determinant-one cone around the candidate \(H\). Only finitely many source references can occur. Indeed the smallest eigenvalues of matrices in the neighborhood and the squared systoles of their inverses have positive uniform lower bounds. The trace inequality \(\operatorname{tr}(P H')\le5/q_{(H')^{-1}}\) thus bounds the entries of every possible \(P\), which are rational with a fixed common denominator for all translates of the three reference types. Apply the same argument in the inverse neighborhood. The walls of these finitely many cones and the inverse images of the opposite walls have empty interior and are closed locally. Cone facets are genuine homogeneous hyperplanes and inversion is a diffeomorphism. Choose a sequence in the complement converging to \(H\), and pass to a subsequence in one fixed pair of cones. The limit satisfies their closed inequalities. Because every \(A_5\) chart is excluded at the limiting candidate, the selected pair has the two types in the enumeration.

At a point of the interior of a full-dimensional finite ray cone, its ray coefficients may all be chosen strictly positive. Subtract a sufficiently small multiple of the sum of all ray generators, express the remaining interior point with nonnegative coefficients and add that multiple back. Thus at a simultaneous interior point \(\gamma_{ij}>0\) for all \(i,j\). If an integer matrix \(N\) has
\[
 \operatorname{tr}N=0,\qquad (v_i^tz_j)(v_i^tNz_j)\ge0\quad\hbox{for every pair},
\]
with at least one strict inequality, pairing \(HG=I\) with \(N\) gives a contradiction. The perturbations for this argument must satisfy only the cone and inverse equations. The energy and minimum conditions are tested at the limiting metric.

The 25 such matrices are small integers. Their signs were tested on independently generated physical root rays with the exact unimodular inverse in the opposite coordinates. This gives the three rows of the stated cover. The theorem supplies explicit remaining domains. Optimization on their interiors and boundaries is still required for an unrestricted global comparison. [Interior matrices and replay](interior_charts.py)
