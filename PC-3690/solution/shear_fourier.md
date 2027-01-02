# Pointwise comparisons on a full six-dimensional shear torus

Let the binary and ternary positive forms be \(B,C\), with \(\det B=\det C=D\). For a real \(2\times3\) matrix \(X\), put
\[
 H(X)=N_X^t\operatorname{diag}(B,C^{-1})N_X,\qquad
 N_X=\begin{pmatrix}I&X\\0&I\end{pmatrix}.
\]
The statements below are uniform in all six entries of \(X\) modulo integers. The scale and both shapes may also vary in the specified neighborhoods. A general shear breaks the finite symmetries of the diagonal blocks.

## Nonzero Fourier coefficients

Write \(F(X)=T+\sum_{W/\pm} c_W\cos(2\pi\operatorname{tr}(W^tX))\), summing over nonzero integral \(2\times3\) matrices up to one common sign. The constant \(T\) is the \(k=2\) entry of (E),(F) in cusps.md with \(t=D^{-1/6},A=B/D^{1/2},L=C^{-1}D^{1/3}\) in place of the two unimodular Levis. Write \(Z_j=\zeta(j)\). In each rank-one frequency write \(W=cba^t\) with \(c\ge1\) and \(a\in\mathbb Z^3,b\in\mathbb Z^2\) primitive. Set \(U=B^{-1}[b],V=C^{-1}[a],z=2\pi c\sqrt{UV}\) and
\[
 P=\frac{8\pi^2}{3Z_5\sqrt D}e^{-z}(1+1/z)
       \sum_{d\mid c}(c/d)d^{-2},\qquad
 L_a=\sum_{u\in\mathbb Z^3_{\rm prim}/\pm,\ a\cdot u=0}C[u]^{-2}.
\]
The two cosine coefficients are
\[
 c_{1,W}=P\frac{\sqrt U}{V},\qquad
 c_{3,W}=P\frac{\sqrt V}{U}L_a+
     \frac{8\pi^3 Z_2}{3 Z_5 Z_4}e^{-z}\sum_{d\mid c}d^{-1}.
 \tag{1}
\]
For rank two let the columns generate a sublattice of \(\mathbb Z^2\) of Smith type \((c,d)\), \(c\mid d\). Let \(x,y\) be the singular values of \(2\pi B^{-1/2} W C^{-1/2}\). Then
\[
 c_{1,W}=0,\quad
 c_{3,W}=\frac{8\pi^3}{3Z_5Z_4}
   \sum_{i\mid c,\,j\mid d}\frac{\gcd(i,d/j)}{(ij)^2}\,
   \chi(x,y),\quad
 \chi(x,y)=\frac{xy}{\pi}\int_{\mathbb R}
 K_1(x\sqrt{1+t^2})K_1(y\sqrt{1+t^2})\,dt . \tag{2}
\]
The Wilson coefficient has the same positive linear combination of the two coefficients as its defining series. In particular every coefficient of both objectives is positive.

For the vector series, group the lower nonzero coordinate in \(\mathbb Z^3\) into multiples of a primitive \(a\), then sum the translates of \(\mathbb Z^2\) by Poisson summation. For the plane series use the dual norm \(B^{-1}[l]+C[u-X^t l]\) on \((l,u)\). Initially at large real \(s\), sum over all binary sublattices and divide by \(\zeta(2s)\zeta(2s-1)\). Separate by the rank of the projection to \(l\). Projection rank zero contributes solely to the constant term.

At projection rank one, write the horizontal intersection as \(\mathbb Z h u\) for primitive \(u\in\mathbb Z^3\) modulo sign, and the image as \(\mathbb Z e b\) for primitive \(b\in\mathbb Z^2\) modulo sign. Each lift of \(eb\) differs by \(n\in\mathbb Z^3/\mathbb Z hu\). Its squared area is
\[
 h^2 C[u]\big(e^2U+C_{\perp u}[n-eX^t b]\big).
\]
Passing from the quotient by \(hu\) to the quotient by \(u\) gives multiplicity \(h\). Summing \(h^{1-2s}\) cancels the second zeta. The projected metric has squared covolume \(D/C[u]\); its dual frequencies are the integral vectors perpendicular to \(u\) in the integer pairing, measured by \(C^{-1}\). In two Euclidean dimensions the transform of \((H^2+|v|^2)^{-s}\) at frequency \(k\ne0\), in cycles per unit, is
\[
 \frac{2\pi^s}{\Gamma(s)}(|k|/H)^{s-1}K_{s-1}(2\pi H|k|).
\]
This follows by inserting the gamma integral and integrating the Gaussian. Apply it at \(s=5/2\) with \(H=e\sqrt U,\ |k|=(c/e)\sqrt V\). The covolume, the two Fourier signs and \(K_{3/2}(z)=\sqrt{\pi/(2z)}e^{-z}(1+1/z)\) give the first term of \(c_{3,W}\) in (1). The same transform with the horizontal block binary gives \(c_{1,W}\). The horizontal lattice then has covolume \(\sqrt D\), the projected component has squared length \(e^2 V\), and the rank-one Fourier mass comes from the dual binary frequency.

At projection rank two choose an integral column basis \(A_0\) of the image lattice \(N\subseteq\mathbb Z^2\). Each lift is uniquely represented by \(M\in\mathbb Z^{3\times2}\) in that basis. Its squared area is
\[
 \det\big(A_0^tB^{-1}A_0+(M-X^t A_0)^t C(M-X^t A_0)\big).
\]
Write \(V_0=A_0^t B^{-1} A_0\). In Poisson summation set \(Y=C^{1/2}(M-X^t A_0)V_0^{-1/2}\). The determinant weight and the six-dimensional Jacobian give \(D^{s-5/2}|\det A_0|^{3-2s}\). A frequency \(K\in\mathbb Z^{3\times2}\) produces \(W=A_0 K^t\). Its physical singular values are as in (2), since \(V_0=A_0^tB^{-1}A_0\). Thus the arithmetic factor sums \([\mathbb Z^2:N]^{-2}\) over lattices containing all the columns of \(W\). In Smith coordinates a column HNF \((i,0),(h,j)\), \(0\le h<i\), contains \((c,0),(0,d)\) exactly when \(i\mid c, j\mid d, i\mid h(d/j)\). This gives (2). If the image of \(W\) has rank one, the only condition is \(i\mid c\), yielding \(Z_2\sum_{i\mid c}1/i\).

It remains to compute the Fourier transform of \(\det(I+Y^tY)^{-5/2}\). Write its columns as \(u,v\). By orthogonal invariance the two frequency vectors can be taken to be \(xe_1,ye_2\) in angular units. The determinant is \((1+|v|^2)(1+u^t(I+vv^t)^{-1}u)\). After the linear change of \(u\), its transform is \((4\pi/3)pK_1(p)\), \(p=x\sqrt{1+v_1^2}\), with a remaining factor \((1+|v|^2)^{-2}\). At \(v_1=t\) the remaining two-dimensional transform in \((v_2,v_3)\) is \(\pi y K_1(y\sqrt{1+t^2})/\sqrt{1+t^2}\). Both formulas follow from the same gamma integral. The complete transform is \((4\pi^3/3)\chi(x,y)\). At rank one integrate the zero-frequency column first. The residual transform of \((1+|u|^2)^{-2}\) in three dimensions is \(\pi^2 e^{-x}\), giving \((4\pi^3/3)e^{-x}\). Two Fourier signs give the numerator in (1),(2).

For each fixed nonzero coefficient these formulas continue to a neighborhood of \(5/2\). In the projection-rank-two term the matrix integral converges locally uniformly for \(\Re s>2\) by successive column integration. The compatible projection-lattice sum is finite at rank two; at rank one its unbounded diagonal index has exponent \(3-2s<-1\) for real \(s>2\). In the projection-rank-one Fourier coefficient the primitive intersection vectors form a binary lattice, with weight \(C[u]^{1/2-s}\) and finitely many divisors of the fixed content. This also converges locally uniformly near \(5/2\). No shape-independent subtraction changes a nonzero coefficient. For fixed \(B,C\) the reviewed split sum is analytic on a complex neighborhood of the real compact shear torus. Its Fourier series is absolutely convergent there on the real torus. Thus regrouping the coefficients at the origin is legitimate.

## A finite lower bound at every shear

For either objective positivity gives, for any finite set and any \(0\le l_W\le c_W\),
\[
 F(X)\ge 2T-F(0)+\sum_W l_W(1+\cos(2\pi W\cdot X)). \tag{3}
\]
The mass of all omitted coefficients has been accounted for by \(F(0)-T\). In (2), \(xK_1(tx)\) decreases in \(x>0\) by its derivative \(-txK_0(tx)\). The positive right Riemann sum on \([0,2]\) and its reflection produce a lower bound for \(\chi\). A shorter optional estimate is \(\chi\ge\sqrt{xy}K_0(x+y)\) by \(K_1(z)\ge K_{1/2}(z)\) in the hyperbolic-cosine integral for \(K_\nu\), followed by \(t=\sinh v\).

Write \(z_P=\exp(2\pi iP\cdot X)\). Subtract positive rational multiples of \(|\sum_j v_j z_{P_j}|^2\) from the right side of (3). The constant decreases by the corresponding \(\sum_j v_j^2\), and for every pair \(j<k\) subtract \(2v_jv_k\) times its multiplier from the coefficient of the difference character. All differences modulo a common sign occur among the finite coefficients. Bound residual rank-two cosines below by minus their absolute coefficient. At rank one split each remaining coefficient into two signed rational allocations. For a fixed \(a\), all frequencies \(c b a^t\) depend only on the two coordinates of \(Xa\). For fixed \(b\) they depend only on the three coordinates of \(X^t b\). A lower bound for the sum of these marginal trigonometric polynomials is the sum of their separate minima.

On the periodic grid of spacing \(1/N\), a polynomial \(g=\sum_j w_j\cos(2\pi v_j\cdot z)\) has global minimum bounded below by its grid minimum minus
\[
 \pi^2\sum_j |w_j|\,\|v_j\|^2/(2N^2).
\]
In one coordinate this follows from the linear interpolation error at most \(\|g''\|_\infty/(8N^2)\). The positive contraction property of linear interpolation and telescoping give the sum of the coordinate errors in higher dimension. The cosine table consists of integers within one unit of \(2^{28}\cos(2\pi j/N)\), checked with Arb. The verifier pays the weight rounding error pointwise and uses integer grid sums below its overflow cap. The square multipliers and vectors, retained coefficients and allocations yield a single denominator \(2^{40}\) before the grid test.

## Variation in the Levi factors

From the tabulated proposed binary and ternary matrices, symmetrize and round the entries to multiples of \(2^{-20}\), giving \(B_*,C_0\). Put \(C_*=(\det B_*/\det C_0)^{1/3}C_0\). The integer inputs are saved in the check records. At radius \(r\) assume
\[
 e^{-r}B_*\preceq B\preceq e^r B_* ,\qquad
 e^{-r}C_*\preceq C\preceq e^r C_*,\qquad \det B=\det C .
\]
The Loewner bounds hold for the inverses too with their own inverse centers. The ratio of \(D\) to its central value is between \(e^{-2r}\) and \(e^{2r}\), and the log of \(t\) changes by at most \(r/3\). The normalized binary and ternary Levis vary by factors \(e^{2r}\) and \(e^{5r/3}\) in both directions. In each vector Levi series use (A) in its own dimension and retain an arbitrary finite set of distinct unoriented rows with their direct and dual positive kernels at their largest permitted squared lengths. This gives a lower endpoint even at a renormalized pole. In products use positive lower endpoints for both factors. A similar binary evaluation on a saturated basis of the plane \(a^\perp\), with its scale restored, bounds \(L_a\) from below; decreasing it by \(e^{-2r}\) handles the variation of \(C\). Each nonzero singular value used in (2) increases by at most \(e^r\), by the two-sided singular-value inequality under left and right multiplication. The same bound applies to the rank-one Bessel argument. Each power of \(U,V,D\) is bounded in the adverse direction in (1).

At zero shear the full physical Gram matrix lies between \(e^{-r}\) and \(e^r\) times its block-diagonal center. In the validated Ewald evaluation enumerate centered vectors up to squared length \(e^r V\) and centered planes up to area \(e^r R\). These sets contain every term up to the physical cutoffs \(V,R\). Bound each retained squared norm in exterior degree \(p\) within factors \(e^{\pm p r}\) of its central value. The existing positive Dirichlet tail proof applies using the physical cutoffs and the lower squared norms in its finite negative-power sums. This yields the necessary upper endpoint for \(F(0)\) even for signed kernels.

[Fourier calculation](parabolic23.py) · [Directed coefficient and torus verifier](shear_certificate.py) · [Split evaluator](validated_value.py)

## One binary/ternary neighborhood for both objectives

The following bounds hold at every shear and throughout the indicated eight shape and scale variables. The tabulated central integer matrices have common entry denominator \(2^{20}\) before the ternary normalization above. Each radius is a bound on the block log distortion in both directions.

| Integer center record | Radius | Objective | Strict lower bound |
|---|---:|---|---:|
| [First center](data/shear_final29.json) | \(1/32768\) | Wilson | 26.2360 |
| [First center](data/shear_final29_E3fine.json) | \(1/32768\) | Third weight | 68.8505 |
| [Second center](data/shear_final54.json) | \(1/16384\) | Wilson | 26.2478 |

In particular the entire first neighborhood is above both proposed global values. This comparison applies to arbitrary points, including nonstationary ones. The shape labels in the records identify the inputs to a coefficient search; they impose no restriction on the shear. The two neighborhoods do not cover all admissible Levi shapes.

The second verification uses different primitive rows in the binary planes, evaluating the direct positive \(C[u]^{-2}\) sums. It reconstructs the two singular frequencies from their sum of squares and the norm of the integer cross product of the frequency rows. In place of Bessel quadrature it uses
\[
 K_1(z)\ge \sqrt{\pi/(2z)}e^{-z}
 \max\{1,1+3/(8z)-15/(128z^2)\}.
\]
To verify this lower bound, write the factor multiplying \(\sqrt{\pi/(2z)}e^{-z}\) as the mean of \(\sqrt{1+u/(2z)}\) with density \(u^{1/2}e^{-u}/\Gamma(3/2)\). This follows from the Laplace representation of \(K_1\), or from the substitution \(t=1+u/z\) in its integral of \(e^{-zt}\sqrt{t^2-1}\) over \(t>1\). The bound \(\sqrt{1+v}\ge1+v/2-v^2/8\) and the first two gamma moments give the displayed coefficients. The audit uses 144 subintervals after \(t=\sinh v\) in (2) and discards the positive part at \(v>2\). On each subinterval it takes the upper argument for the positive reciprocal term and the lower one for the subtracted square. It sums both orders of every character pair with rational arithmetic. All marginal grid ordinates are bounded below by integer cosine tables with separately rounded upper and lower endpoints.

At zero shear the audit uses squared-norm bins of width \(2^{-17}\), directs each signed term separately, evaluates the unscaled incomplete gamma functions in Arb and takes cutoffs 14 and 6. The constant-term audit takes all nonzero integer vectors modulo sign in coordinate cubes of radius four in the normalized Levi split sums. Its resulting bounds are 26.2362028961, 68.8505579371 and 26.2481446233 in the order of the table. The first implementation's respective bounds are 26.2360302825, 68.8510791533 and 26.2478886896. [Second implementation](check_shear.py) · [First Wilson replay](data/shear_check29.json) · [Third-weight replay](data/shear_check29_E3.json) · [Second Wilson replay](data/shear_check54.json)

For an independent numerical normalization check, evaluate the original Ewald sum on the cyclic subgroup of order 257 generated by the six-vector in the data record. Accumulate the predicted Fourier coefficients into all residue classes of its integer pairing with each frequency, including the negative frequencies. The maximum discrepancies over the 257 discrete Fourier coefficients were \(6.1\times10^{-12}\), \(7.5\times10^{-9}\) and \(1.7\times10^{-9}\) for the first weight, third weight and Wilson coefficient. A second calculation starts with the matrix gamma integral for the rank-two transform. In triangular coordinates of its positive binary integration matrix, integrating out the off-diagonal coordinate gives
\[
 \frac4{\sqrt\pi}\int_{h,k>0}\frac{h\,e^{-h^2-k^2-x^2/(4h^2)-y^2/(4k^2)}}{\sqrt{1+x^2/(4h^2k^2)}}\,dh\,dk .
\]
Five numerical comparisons with the Bessel integral agreed to relative error below \(1.3\times10^{-14}\). These cross-checks are separate from the directed torus bounds. [Discrete-mode and integral checks](data/shear_mode_check.json) · [Reproduction](check_fourier_modes.py)
