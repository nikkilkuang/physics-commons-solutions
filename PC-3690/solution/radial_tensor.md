# Isolation of both D orbits and recognition at high systole

Let \(r=\|\log(H_0^{-1/2}HH_0^{-1/2})\|_F\) about either determinant-one D form, in a basis giving that representative. In the following balls every outward unit-speed geodesic from the center has strictly positive radial derivative at every positive radius.

| Center | Radius for \(\widehat E_3\) | Lower bound on \(F'(r)/r\) | Radius for Wilson | Lower bound on \(F'(r)/r\) |
|---|---:|---:|---:|---:|
| \(D_5\) | 51/256 | 0.07616 | 52/256 | 0.04093 |
| \(D_5^*\) | 53/256 | 0.04039 | 51/256 | 0.03262 |

On the entire region \(\max(q_H,q_{H^{-1}})\ge1.4884\), these two orbits are the only ambient local minima, for either objective. The global comparison on this region holds with equality only at the proposed orbit. Its proof first recognizes all forms there as belonging to the balls. The inequality on the systole is closed.

## Directional Taylor polynomials

Write the geodesic as \(V^t e^{rS}V\), \(\operatorname{tr}S=0\), \(\operatorname{tr}S^2=1\). For a physical charge in exterior degree \(p\), \(Q(z)=u^t e^{zT}u\), where \(T\) is the infinitesimal action of \(S\) on \(\wedge^p\); the dual has its negative. Each \(Q^{(j)}(0)=u^t T^j u\). Use the order-two and order-three coefficients in hessians.md and d_balls.md, including their full tails. For orders \(4\le n\le8\) truncate to the complete integer norm shells specified in radial_polynomials.py (cutoffs 12 for squared vector length and 5 for area, rounded upwards in integer norm). These particular finite shell sums are invariant under signed coordinate permutations.

Use 15 coordinates of a symmetric matrix \(Y\), and set \(S=Y-I\operatorname{tr}Y/5\) in the polynomial. Sign changes annul every monomial whose edge-incidence parity is odd at some coordinate index. The permutations act on the remaining monomials. There are respectively 16, 34, 79, 170 and 381 orbits at the five degrees. For a representative multi-index \(\alpha\), its coefficient in the homogeneous degree-\(n\) derivative polynomial \(P_n\) is
\[
 \frac{1}{\prod_i\alpha_i!}\sum_{0\le\beta\le\alpha}
 (-1)^{n-|\beta|}\prod_i{\alpha_i\choose\beta_i}\,P_n(\beta).
\]
This follows by finite differences, since no distinct monomial of the same total degree dominates \(\alpha\) coordinatewise. The test tangents are the integral matrices \(5Y-I\operatorname{tr}Y\). Divide the result by \(5^n\). The directional derivative of a kernel \(f(Q)\) is the sum over partitions with \(m_j\) parts of size \(j\), with factor
\[
 \frac{n!}{\prod_j m_j!(j!)^{m_j}} f^{(\sum m_j)}(Q)\prod_j (Q^{(j)})^{m_j}.
\]
Use the complete-monotone kernel derivatives in d_balls.py, with their actual parity signs, and the divisor weight of each binary charge. All repeated integer matrix-vector products have checked 64-bit bounds, also for the partial dot products. The final products and shell sums of integer moments are enclosed in floating point. If \(N\) is the number of retained rows in the entire slot, the radius \(2(N+n+4)2^{-52}\) times the computed sum of absolute products covers the conversions, at most \(n\) multiplications, the signed additions and the error in the absolute sum itself. This follows from the product bound \((1+u)^k\), \(u=2^{-53}\), or the corresponding lower bound; here \(N<2^{36}\). Nonzero integer products do not underflow and the finite magnitudes fit binary64 under the explicit integer bounds. Arb combines these intervals with the scalar kernels and the finite-difference coefficients.

Set \(w=(Y_{ii},\sqrt2 Y_{ij})\) in the specified triangular coordinate order and use \(Y=S\) at a unit tangent. Replace each coefficient by \(c_\alpha 2^{-k/2}\) if its monomial has \(k\) off-diagonal entries counted with multiplicity. Write \(a=\lfloor n/2\rfloor,b=n-a\), and let \(M_{j,\beta}=j!/\prod_i\beta_i!\) for \(|\beta|=j\). The derivative polynomial equals the bilinear form on the two unit symmetric tensors \(w^{\otimes a},w^{\otimes b}\) with matrix
\[
 C_{\beta\delta}=\sqrt{M_{a,\beta}M_{b,\delta}}\,
             \frac{c_{\beta+\delta}2^{-k/2}}{M_{n,\beta+\delta}}.
\]
Indeed the tensor entry for \(w^{\otimes j}\) is \(\sqrt{M_{j,\beta}} w^\beta\); summing over splits recovers the coefficient by the multinomial identity. Blocks of different sign characters do not couple. For equal tensor degrees one lower eigenvalue of each symmetric block suffices. For a rectangular block use the least eigenvalue of its symmetric dilation (minus the largest singular value). A floating Cholesky matrix \(L\) and dyadic shift \(t\) propose a lower certificate for a midpoint \(C_0\). Compute the maximum absolute row sum of \(C_0-tI-LL^t\), including all entry radii, with Arb. Subtracting that norm from \(t\) gives a valid lower bound regardless of the accuracy of the factorization. A second bound splits the tensors according to their number \(k\) of diagonal coordinates, whose squared norms are \({j\choose k}\|\operatorname{diag} S\|^{2k}\|S-\operatorname{diag}S\|^{2(j-k)}\). Sum the separately bounded contractions of these components. Either tensor lower estimate can be used. The implementation splits the squared diagonal norm into 128 closed intervals when also including the quadratic and cubic estimates.

## Remainders on the complex disk

The largest absolute eigenvalue of \(T\) is at most \(b_p=\sqrt{p(5-p)/5}\), by projection to trace zero. For \(|z|\le R\), each \(\operatorname{Re}(e^{zt_j})\) is at least the minimum real part of \(e^u\) on \(|u|=R b_p\), by the harmonic minimum principle. At \(R b_p\le1\) this minimum is \(e^{-R b_p}\), by differentiating \(e^{a\cos t}\cos(a\sin t)\). At larger radii, interval evaluation on 512 equal angular bins over \([0,\pi]\) gives a positive lower bound \(c\). Hence \(\operatorname{Re}Q(z)\ge c Q(0)\). All scalar kernels used before their signed combination have a positive Laplace measure in squared norm. For the plane kernel this follows, for instance, by integrating
\[
 e^{-t\sqrt Q}/\sqrt Q=\pi^{-1/2}\int_0^\infty u^{-1/2}e^{-u Q-t^2/(4u)}du
\]
over the positive Mellin kernel. Thus the complex absolute value of each unsigned scalar kernel is bounded by its value at \(cQ(0)\). Sum these bounds with absolute physical coefficients, omitting the metric-independent constants. radial_mass.py counts both reference spectra through squared length 30 and area 14 by Gauss bases. Beyond those cutoffs the packing bounds of hessians.md with exponential rates \(\pi c\) or \(2\pi\sqrt c\) sum the geometric majorants. The resulting full and omitted suprema are in data/radial_tensor_8.json.

Bound orders \(k\ge9\) in \(F'(r)/r\) by Cauchy's formula using the full supremum \(M(R)\); their summed absolute bound is
\[
 \frac{M(R)}{R^2}(r/R)^7\frac{9-8r/R}{(1-r/R)^2}.
\]
For clarity, the exponent for the first omitted order \(k=9\) is \(k-2=7\). On a separate disk use the omitted-shell supremum times \(\sum_{k=4}^8 k(r/R)^{k-2}/R^2\) to cover the omitted pieces of the retained higher derivatives. These disks may be chosen separately for each objective. Drop positive higher-order lower coefficients when taking the minimum over an entire radial interval. The numbers in the table then hold throughout each ball. The independent complex-circle test in check_radial.py uses Gauss pairs, diagonalizes the tangent, and extracts the derivatives of the finite sums by a discrete Fourier integral. Its largest discrepancy in a directional derivative at orders 4 through 8 was below \(1.8\cdot10^{-7}\). This is a numerical check of the polynomial implementation.

## Recognizing the high-systole region

Apply perfect_comparison.md to the cone of \(M^{-1}\), where \(M\) is the metric with the large squared systole \(q\). It gives \(\operatorname{tr}(P M^{-1})\le5/q\). By the determinant inequality \(q\le\det(P)^{-1/5}\). The two non-D representatives have this upper bound below 1.45. Thus the chart is the one for \(D_5\). Write \(\gamma=8^{1/5}\) and let \(X\) be the physical deformation of the normalized reference Gram \(\gamma P\) into \(M\). Then \(\det X=1\), \(\operatorname{tr}(X^{-1})\le5\gamma/q\); the D root unit vectors are \(u=(e_i\pm e_j)/\sqrt2\).

For any symmetric traceless \(T\),
\[
 \min_u u^tTu\le -\|T\|_F/\sqrt{70}.
\]
To see this, normalize the lower constraint to minus one and order the diagonal \(d_i\). Feasibility requires \(d_1+d_2\ge-2\) and \( |T_{ij}|\le1+(d_i+d_j)/2\). The sorted trace-zero diagonal cone has four rays, with equal entries on either side of a single jump. The pair inequality truncates the rays to a simplex with the origin as its other vertex. The squared Frobenius norm is bounded by \(\sum d_i^2+2\sum_{i<j}(1+(d_i+d_j)/2)^2\), a convex function. Its values at the vertices are \(20,380/9,85/3,155/4,70\). Apply the inequality to \(X-(\operatorname{tr}X/5)I\).

Write \(x_i\) for the log eigenvalues of \(X\) and \(r^2=\sum x_i^2\). Set \(b=\sqrt{4/5},\ c_3=3/\sqrt{20}\), so \(|x_i|\le b r\) and \(|\sum x_i^3|\le c_3 r^3\) as in d_balls.md. The scalar exponential remainder gives \(\operatorname{tr}(X)/5\le1+(e^{br}-1-br)/(5b^2)\). Moreover
\[
 \|X-(\operatorname{tr}X/5)I\|_F^2
 =\tfrac15\sum_{i<j}(e^{x_i}-e^{x_j})^2\ge r^2 e^{-c_3r}.
\]
Indeed \((e^v-e^w)^2\ge(v-w)^2e^{v+w}\). Jensen's inequality with weights \((x_i-x_j)^2/(5r^2)\) gives exponent \(\sum x_i^3/r^2\). Testing the root vectors yields the upper bound
\[
 q\le \gamma\left(1+\frac{e^{br}-1-br}{5b^2}
                     -\frac{r e^{-c_3r/2}}{\sqrt{70}}\right).
\]
To bound the range, use \(e^{-x_i}+4e^{x_i/4}\le5\gamma/q\) to obtain \(|x_i|<1/2\) at the stated threshold. Then \(r^2\le10e^{1/2}(\gamma/q-1)\). Four refinements use \(5+r^2/2-c_3r^3/6\le\operatorname{tr}X^{-1}\), from the cubic Taylor inequality for the exponential. On the resulting interval the displayed upper bound for \(q\) is convex; its endpoints suffice. high_systole.py checks that beyond each isolating radius both endpoints lie strictly below the input threshold. The separate thresholds for primal-D third weight, primal-D Wilson, dual-D third weight and dual-D Wilson are 1.4884, 1.4880, 1.4877 and 1.4884. Inversion preserves the Frobenius log distance, so either orientation is covered. [Density certificate](data/high_systole_8.json)

