# Isolating balls in the unrestricted space

Use trace-free symmetric \(S\) with \({\rm tr}\,S^2=1\) and \(H(r)=V^t\exp(rS)V\) about either D lattice. For **every** direction, the radial derivative of \(\widehat E_3\) is positive for \(0<r\le5/128\). For Wilson it is positive for \(0<r\le6/128\). In these balls \(F(H(r))-F(H(0))\ge m r^2/2\). The certified lower bounds on \(m\), in the order \(D_5,D_5^*\), are \(0.9864,1.2669\) for \(\widehat E_3\), and \(0.1369,0.0744\) for Wilson. The result supplies an explicit neighborhood in which a lower point or an additional local minimum is impossible.

## The cubic derivative

Write \(D=\operatorname{diag}S,\ O=S-D\). The signed-coordinate permutations of the two D lattices leave the cubic homogeneous polynomial \(F'''(0;S)\) invariant. It has the form
\[
 a\,{\rm tr}D^3 + b\,{\rm tr}(DO^2)+c\,{\rm tr}O^3.
\]
Indeed each coordinate index in an off-diagonal product must have even degree in the corresponding edge multigraph. Three distinct edges can form a triangle, two identical edges can be accompanied by a diagonal factor, and three diagonals give a symmetric cubic. Trace zero removes the products involving the sum of diagonals. For a repeated edge the sum over diagonals outside the edge is minus the sum over its two vertices. These exhaust the possibilities. The three test directions in d_balls.py isolate the coefficients with divisors 60, 1, 6. Denote by \(T\) the action of \(S\) differentiated on the \(p\)-th exterior power, \(p=1,2\). For a physical charge \(u\) at the base point, \(Q^{(j)}(0)=u^t T^j u\). The dual uses the negative generator. The cubic contribution of a scalar kernel \(f\) is
\[
 f'''(Q)(Q')^3+3 f''(Q)Q'Q''+f'(Q)Q'''.
\]
The program sums the three signed integer moments on complete norm shells up to the rounded cutoffs (vector square 20, plane area 10). It applies the physical scale and evaluates the kernels with Arb. The coordinate basis for either lattice is the explicit integral physical basis in certify.py, with its determinant normalized.

If \(d^2={\rm tr}D^2,\ o^2={\rm tr}O^2\), then \(d^2+o^2=1\). For any trace-free symmetric \(X\) of dimension five, \(|{\rm tr}X^3|\le(3/\sqrt{20})({\rm tr}X^2)^{3/2}\). Extremizing the sum of cubed eigenvalues on the trace-zero unit sphere gives at most two eigenvalues by the multiplier equation. For multiplicities \(k,5-k\) the absolute extremum is \(|5-2k|/\sqrt{5k(5-k)}\), maximized at \(k=1,4\). Also \(|{\rm tr}(DO^2)|\le\sqrt{3/10}\,d o^2\), by bounding \(|D_{ii}+D_{jj}|\le\sqrt{6/5}\,d\) for each edge and using \(o^2=2\sum_{i<j}O_{ij}^2\).

## Fourth derivative envelope

Let \(b_p=\sqrt{p(5-p)/5}\). The eigenvalues of \(T\) are sums of \(p\) distinct eigenvalues of \(S\), so \(\|T\|\le b_p\) by orthogonal projection of an indicator vector to trace zero. Set \(h_p=p(5-p)/20\). For \(z=u/|u|\) and \(\eta=z^tT^2z\), its mean over each complete charge shell is \(h_p\). Signed permutations force the sum of \(zz^t\) on an exterior basis to be scalar: distinct exterior indices have distinct sign characters and permutations act transitively. Taking the trace of \(T^2\) in an eigenbasis of \(S\) gives \({\rm tr}T^2/\binom5p=h_p\).

For \(0\le t\le R\), \(Q(t)\ge Q(0)e^{-b_pR}\). The moment \(|Q'(t)|\) is at most \(Q(0)e^{b_pR}\sqrt\eta\), and \(|Q^{(j)}(t)|\le Q(0)e^{b_pR}b_p^{j-2}\eta\) for \(j\ge2\). In a product of \(k\) derivatives of total order four these bounds give \((Q(0)e^{b_pR})^k b_p^2\eta\), using \(\sqrt\eta\le b_p\). For each positive unsigned scalar kernel, \((-1)^j f^{(j)}\) is positive and decreasing. For the vector kernels this follows from \(J_m\). For plane kernels successive differentiation of \(2J_m(2\pi\sqrt Q)/\sqrt Q\) gives the positive coefficients in radial_coeff, with recurrence \(c'_{h}=(2j+1-h)c_h+c_{h-1}\) at derivative order \(j+1\). The absolute fourth derivative sum over a shell of mass \(N\), squared norm \(Q\), is consequently bounded by
\[
 Nh_p b_p^2\sum_{k=1}^4 {4\brace k} (Qe^{b_p R})^k
     (-1)^k f^{(k)}(Qe^{-b_pR}).
\]
The four Stirling factors \(1,7,6,1\) count the product-rule terms. Absolute coefficient weights handle the signed terms of the target.

For omitted shells, complexify the radial parameter within radius \(\delta=1/4\) of the real segment. The real part of the squared norm is at least \(bQ\), \(b=e^{-(R+\delta)b_p}\cos(\delta b_p)>0\), by diagonalizing \(T\). At cutoffs \(v=20,\rho=10\), the unchecked value kernels are then bounded by \(e^{-\pi bQ}\) and \(e^{-2\pi\sqrt b A}\), using \(J_m(y)\le e^{-{\rm Re} y}/[{\rm Re}y-(m-1)_+]\) in absolute value for positive denominator. The plane prefactor is bounded by \(2/(\sqrt b A)\). The packing functions in hessians.md bound each width-one bin. The ratios of consecutive bin bounds are at most \(e^{-\pi b}[(v+2)/(v+1)]^{5/2}\) or \(e^{-2\pi\sqrt b}[(\rho+2)/(\rho+1)]^{15/2}\). Cauchy's derivative estimate multiplies their geometric totals by \(j!/\delta^j\). For an unnormalized cubic test direction the tail is additionally multiplied by \(({\rm tr}S^2)^{3/2}\).

Finally Taylor's formula gives \(F'(r)/r\ge F''(0)-r|F'''(0)|/2-r^2\sup|F^{(4)}|/6\). The diagonal and off-diagonal parts of \(F''(0)\) are the two certified Hessian eigenvalues times \(d^2,o^2\). The program divides \(d^2\in[0,1]\) into 512 intervals and evaluates this lower bound on them. data/d_balls.json contains the cubic enclosures, fourth-derivative bounds and margins. An independent finite-difference test differentiates the full floating gradient, including four unrestricted test directions for each lattice and objective, in data/d_balls_check.json. The positive radial result needs no convexity assertion for pairs of points away from the center.
