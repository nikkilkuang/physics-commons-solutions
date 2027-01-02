# A paired-matrix bound on the location of an unrestricted global minimizer

For either objective, an unrestricted global minimizer distinct from the proposed D orbit has
\[
       \max(q_H,q_{H^{-1}})<1.435642 .
\]
Here each \(q\) is a **squared** shortest-vector length. The proof uses the necessary stationarity condition at a global minimizer. In each D perfect chart for either orientation its deformation satisfies \(\operatorname{tr}(X+X^{-1}-2I)>17/25\). The perfect charts use the cone of the *metric*, whose central lattice in physical coordinates is dual to the reference perfect form. The two global-minimizer lower systole bounds and the compactness theorem in the main solution apply throughout. [Previous localization](geodesic_annuli.md) · [Census](data/matrix_census.json)

## An exact identity at a stationary form

In a D chart let \(X\) be the determinant-one physical positive matrix deforming the normalized dual D lattice. Its inverse deforms the normalized root lattice. Swapping the two metrics is recorded by the orientation flag. The Euclidean bases are dual up to their determinant normalizations. Put \(T=X-I, U=X^{-1}-I\) and \(s=\operatorname{tr}(T+U)\). With \(x_i\) the log eigenvalues, we have \(s=\sum_i2(\cosh x_i-1)\ge\sum_i x_i^2\), and \(\sum x_i=0\). Use the tangent
\[
 \dot X=X^2-I-CX,\qquad
 \dot X^{-1}=X^{-2}-I+CX^{-1},\qquad C=\tfrac15\operatorname{tr}(X-X^{-1}).
\]
Its log-determinant derivative is zero. Both formulas follow by differentiating the inverse. The inequality \(|e^x-e^{-x}-2x|\le e^x+e^{-x}-2\) gives \(|C|\le s/5\).

Use arbitrary decimal-rational heat multipliers \(a,b\) for the vector and binary identities (J),(K), and multipliers for their first derivatives and for the objective's first derivative in this tangent. In the paired calculation the heat terms are *added* to the kernels and their right sides subtracted from the scalar offset. Denote the resulting offset by \(B\). In slot \(i\), of exterior degree \(p=1,2\), the squared norm of a charge is \(b_0y\), with reference norm \(b_0\), and put \(t=(b_0 y)^{1/p}, x=p\pi t, w=e^{-x}/t^{p-1}\). Its contribution is
\[
               w\left[f(x)+g(x)\frac{\dot y}{py}\right].
\]
The radial operator in \(g\) is \(D_p h=x(h'-h)-(p-1)h\). The coefficients of every \(f,g,B\) are reconstructed in matrix_scalar_bound.setup from the explicit rational multipliers and the normalized incomplete gamma functions. At a stationary point this sum plus \(B\) equals the original objective. Local absolute convergence of each differentiated series follows from the exponential bounds in hessians.md. [Heat identities](global_bound.md) · [Scalar verifier](matrix_scalar_bound.py)

On \(s\le s_1\), write \(h_p=\sqrt{p(5-p)s_1/5}\). Every sum of \(p\) log eigenvalues belongs to \([-h_p,h_p]\), by orthogonal projection to the trace-zero hyperplane. Thus \(y\in[e^{-h_p},e^{h_p}]\) and \(|\dot y|/(py)\le 2\sinh h_1+s_1/5\). The latter is a weighted mean of the logarithmic variation rates of eigenvalue products. Also impose the reviewed global-minimizer floors on each vector squared length and plane area. On the unmarked half-lines use the next reference shell as a lower bound for \(b_0\). Both signed endpoint radial functions are positive by the polynomial translation and finite interval tests of geodesic_verify.tail_sign.

For marked charges the following tighter bounds use \(c=s_1/5\). For \(p=1\), writing \(l=e^{-h_1},h=e^{h_1}\),
\[
             y^2-1-cy\le \dot y\le (l+h)y-2+cy .
\]
Indeed the spectral mean of the squared eigenvalue is between the square of its mean and its chord upper bound. For \(p=2\) put \(l=e^{-h_2},h=e^{h_2}, d=\cosh\sqrt{s_1/2}\), \(J(v)=2\sqrt v(v-1)\). A product \(v=\lambda_i\lambda_j\) has derivative \(J(v)\cosh((x_i-x_j)/2)\mp2Cv\), with hyperbolic factor in \([1,d]\). The function \(J\) is convex on the positive line and its minimum is \(-4/(3\sqrt3)\). Applying Jensen's inequality below and the secant of the convex function \(\max(J,dJ)\) above gives
\[
 J(y)-4(d-1)/(3\sqrt3)-2cy
 \ \le\dot y\le
 \{J(l)(h-y)+dJ(h)(y-l)\}/(h-l)+2cy .
\]
These bounds apply to every unit decomposable charge, by its spectral measure in the exterior square.

For each marked shell of multiplicity \(N\) the coefficient file has a polynomial support \(P(y-1)+\dot y\,Q(y-1)\). The degrees of \(P,Q\) are at most \((4,2)\) for vectors or \((2,0)\) for planes. Bound the difference from \(Nw[f+g\dot y/(py)]\) throughout its closed interval. The residual is affine in \(\dot y\), so both printed endpoint functions suffice. On a dyadic subinterval, enclose each endpoint residual at its center and its first derivative throughout by Arb. Subtract the derivative magnitude times the radius. If a terminal box reaches the cap, its actual lower bound enters the sum. The half-lines have separate strict sign checks. This gives the scalar shell residual total \(e\).

## Averaging the polynomial supports

Use the thirty independent upper-triangle entries of \(T,U\). For each signed-permutation orbit of monomials of degree at most four, retain the orbit mean \(m_\alpha\). Sign-odd terms have zero mean; the constant moment is 1. The formulas above are equivariant under the group. The exact coefficient table of the physical shell means \(\langle(y-1)^k\rangle\) is obtained from the integer vector and plane charges in matrix_shells.py. A vector norm is affine in the matrix entries and a plane squared norm is quadratic. The mean of \(\dot y(y-1)^k\) follows by differentiating the next moment and dividing by \(k+1\). In coordinates the derivation acts by \(2T+T^2-C(I+T)\) or \(2U+U^2+C(I+U)\). Thus the complete sum of the supports after dividing each shell contribution by \(N\) per charge is \(a_0\cdot m\), with exact rational coefficients. The sign grouping is valid for the determinant-one arithmetic quotient since multiplying an orientation-reversing change by \(-I\) preserves its action on forms in odd dimension.

The homogeneous right-hand-side equalities \(Em=0\) come from the entries of \(T+U+TU=0\) and their products by monomials through degree two. Two additional identities and their versions with \(T,U\) exchanged are
\[
 6e_1(T)-4e_1(U)+3e_2(T)-e_2(U)+e_3(T)=0,\qquad
 4e_1(T)-e_1(U)+3e_2(T)+2e_3(T)+e_4(T)=0 .
\]
They expand \(e_3(X)=e_2(X^{-1})\) and \(e_4(X)=e_1(X^{-1})\); the first can also be multiplied by linear entries. Row selection may discard identities.

Each Gram inequality has the form \(M(m)=\langle g\,zz^t\rangle\succeq0\). The ungated case uses \(g=1\) and polynomials of degree at most two. Linear gates use \(z\) of degree at most one. The shape bounds, the previously proved trace bound \(\operatorname{tr} X\le5\gamma_D/q_{\rm opp}\), and the global squared-systole bounds on individual vector norms give nonnegative gates. For the D-cone gates write \(X\) as a nonnegative combination of the twenty matrices \((e_i\pm e_j)(e_i\pm e_j)^t\). Then \(X_{11}-\sum_{i>1} X_{1i}\ge0\). For every choice of signs \(\eta_{ij}\) on the six pairs avoiding index 1,
\[
        \operatorname{tr}X-2X_{11}-2\sum_{1<i<j}\eta_{ij}X_{ij}\ge0.
\]
Both inequalities hold on each rank-one generator separately. The entire group preserves the hypotheses. Relaxing a gate by rounding its constant *up* preserves nonnegativity. The arbitrary selected polynomial bases, dyadic row scales, and rational factors \(L_j\) define valid nonnegative trace contributions. The factors are rounded to denominator \(2^{32}\) and products of the integer numerators are computed exactly.

The saved spectral functional \(h\) is a rational linear combination of products of power traces of \(T,U\) of total degree at most four. With \(h\cdot m\) denoting this invariant, form the rational coefficient difference
\[
 R=a_0+E^tb-h-\sum_j M_j^*(L_jL_j^t).
\]
Every physical matrix entry has absolute value at most \(v=e^{h_1}-1\), so \(a_0\cdot m\ge R_0-\sum_{\alpha\ne0}|R_\alpha|v^{|\alpha|}+h\cdot m\). This comparison needs neither a feasible floating conic dual nor a solver status. All selected factors and the entire coefficient difference can be recomputed from the records. [Rational reconstruction](matrix_moment_bound.py)

## Spectral sign and domain covered

On sorted positive eigenvalues \(z_i\) substitute \(z_5=1/(z_1z_2z_3z_4)\) into \(h\cdot m-d\), where \(d\) is the requested spectral lower bound. Add \(\beta(s-s_0)(s-s_1)\) with \(\beta\ge0\), which is nonpositive on the closed band. Clearing the denominator by \((z_1z_2z_3z_4)^4\) gives an exact polynomial of degree at most eight in each variable. Calculate its full rational tensor Bernstein table on the enclosing ordered box. For the \(i\)th ordered log eigenvalue, the bounds are \(-\sqrt{s_1(5-i)/(5i)}\) and \(\sqrt{s_1(i-1)/(5(6-i))}\), from ordering, zero trace and Cauchy–Schwarz. Exponentiate and round outwards to multiples of \(1/1024\). Each control is rounded down at denominator \(2^{40}\). Integer de Casteljau averages with downward division by two preserve lower bounds under arbitrary subdivision. A nonnegative minimum control proves the polynomial sign. The depth and initial coefficient guards cover midpoint exactness and integer addition.

An exterior box can instead be discarded. Bound \(s=\sum(z_i-1)^2/z_i\) by interval arithmetic after enforcing the ordering and product. Its maximum is no greater than its value at the ordered lower corner of the first four coordinates, with the reciprocal fifth. Along the log-linear segment from that corner to any feasible point the fifth remains largest, and each partial log derivative is \(2\sinh x_i-2\sinh x_5\le0\). For a lower bound relax to the four upper bounds \(z_i\le b_i\) without any lower bounds or ordering. Convexity of the sum of hyperbolic cosines on the trace-zero hyperplane gives the unique minimizing vector \(z_i=\min(b_i,t),\ z_5=t\), where \(t\prod_i\min(b_i,t)=1\). This follows directly from the multiplier and complementary slackness equations. Interval bisection encloses this root. Only strict exterior inequalities or nonnegative Bernstein tables close boxes. [Spectral verifier](matrix_spectrum_bound.py)

Summing \(B+e+R_0-\sum|R_\alpha|v^{|\alpha|}+d\) gives a strict comparison on each accepted band. In each of the four objective/orientation cases the bands cover \([0.316,0.38],[0.38,0.46],[0.46,0.53],[0.53,0.60],[0.60,0.68]\). Below the first band, \(\|\log X\|_F\le\sqrt{0.316}<9/16\), so the reviewed ball argument applies. In the Wilson dual-D last band the three certified summands after \(B\) are greater than \(-0.002418,0.588262,-0.003001\); the comparison exceeds 26.23728. The remaining 19 assembled lower bounds are in the census. [Band records](data/matrix_census.json)

## Consequence for both squared systoles

Given either squared systole \(q\), use a perfect chart for the opposite metric. In the D chart \(\operatorname{tr}X/5\le8^{1/5}/q\). At fixed positive \(s\), minimizing \(\operatorname{tr}X\) has at most two distinct eigenvalues. The log-determinant and shape constraints have independent gradients unless all eigenvalues coincide. The multiplier equation \(e^x=a+b(e^x-e^{-x})\) is a nonzero quadratic after multiplication by \(e^x\). Write the logs as \(-(5-k)t/5\) repeated \(k\) times and \(kt/5\) repeated \(5-k\) times. For positive \(t\), both positive and negative exponential means, hence their sum and the shape, increase strictly. For \(s\ge17/25\) the four resulting upper bounds on \(q\), rounded up, are 1.435642, 1.423737, 1.414713 and 1.403151.

In the third perfect chart the full-direction annular tests of geodesic_annuli.md applied to both A-extension centers exclude any global minimizer at log radius through \(3/8\). The twelve outward replays include the origin and both endpoints of every interval. Thus the trace-minimization calculation at fixed log radius in geodesic_annuli.md, with \(\gamma=(512/81)^{1/5}\), bounds \(q<1.427429\). In the A root chart the previous single-chart bound already gives \(q<21/16\). This exhausts the three perfect types and both choices of the metric. [Independent arithmetic and endpoint census](check_matrix_physical.py) · [Perfect-chart conventions](perfect_comparison.md)
