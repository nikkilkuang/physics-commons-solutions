# Shear critical points on neighborhoods of the two D lattices

Use the binary–ternary coordinates \(H(X)=N_X^t\operatorname{diag}(B,C^{-1})N_X\) of [the shear expansion](shear_fourier.md), with \(\det B=\det C\). Consider **both** the families \(H(X)\) and \(H(X)^{-1}\). Take
\[
  11/8\le\beta\le5/3,\qquad
  e^{-r}\beta I_2\preceq B\preceq e^r\beta I_2,\quad
  e^{-r}\beta^{2/3}I_3\preceq C\preceq e^r\beta^{2/3}I_3,\quad r=1/2048.
\]
At the single scale \(\beta_0=2^{3/5}\) the assertion also holds at the larger radius \(r=1/512\).

For **each objective** on each fixed-block torus, the 64 half-integral shears are its complete critical set in the six shear coordinates modulo one. The Morse index is the number of entries congruent to zero. The unique minimum has all six entries congruent to \(1/2\). These counts are on the parameter torus, before integral isometries can identify points.

Throughout either full-dimensional set the only ambient local minimum is its D center. The objective at any point is at least the value at that center, with equality only at the center up to integral equivalence. The center is \(D_5\) in the first family and \(D_5^*\) in the reciprocal family. Thus these comparisons apply also to each objective's higher D minimum. The sets do not exhaust the arithmetic quotient.

## Complementary Fourier coefficients

For the first family use (1),(2) of [the shear expansion](shear_fourier.md). For the reciprocal family keep the same \(W=cba^t,U=B^{-1}[b],V=C^{-1}[a],z=2\pi c\sqrt{UV}\) at rank one and put \(D=\det B=\det C\). Let \(g\mapsto C[g]\) denote its ternary squared-length form and \(Z_j=\zeta(j)\). The third- and first-weight coefficients use the same convention, one cosine per \(W\) up to overall sign. Put \(K=16\pi^2/(3Z_5\sqrt D)\). The reciprocal first weight has coefficient only at rank one. There
\[
 c_1'=K\sqrt{V/U}\,K_1(z)\sum_{e\mid c} c/e^2 .
\]
The third weight has rank-one coefficient
\[
 c_3'=K\frac{U}{V(DU)^2}K_2(z)\sum_{e\mid c}(c/e^2)^2+
 \frac{4\pi^2\sqrt D\,Z_3}{3Z_5Z_4}
 \sum_{g\perp a,\mathrm{prim}/\pm} C[g]^{-3/2}
 \sum_{e\mid c}e^{-2}\,z K_1(z).
\]
At rank two let the rows of \(W\) span a lattice of Smith type \((c,d)\) in its saturation. Let \(g\) be the primitive ternary normal. With \(x,y\) the singular values of \(2\pi B^{-1/2}WC^{-1/2}\) and \(s_0=x+y\), the coefficient is
\[
 c_3'=\frac{4\pi^2\sqrt D}{3Z_5Z_4 C[g]^{3/2}}
 \sum_{i\mid c,j\mid d}\frac{\gcd(i,d/j)}{(ij)^3}
 \{s_0 K_1(s_0)+xy K_0(s_0)\}.
\]
The constant terms are (E),(F) at \(k=3\) after swapping the blocks, with \(t=D^{-1/6},A=C/D^{1/3},L=B^{-1}D^{1/2}\). The Wilson combination is the one in (1.7).

For the reciprocal vector term sum over the ternary lifts of \(eb\) in the dual norm \(B^{-1}[l]+C[u-X^t l]\), by ternary Poisson summation. A nonzero frequency is \((c/e)a\), and \(e\mid c\). The Gaussian Fourier transform of \((h^2+|u|^2)^{-s}\) in dimension \(m\) is \(2\pi^s(|k|/h)^{s-m/2} K_{s-m/2}(2\pi h|k|)/\Gamma(s)\). The factor two for a cosine gives the stated numerator.

For the plane term sum all binary sublattices of the primal metric and divide by the two zeta factors before continuation. Project to the ternary column coordinates. Projection rank zero contributes only to the constant. At projection rank one with image \(\mathbb Z ea\), the horizontal primitive intersection direction \(u\) is the binary primitive perpendicular to \(b\). Its squared norm is \(B[u]=DU\) by the two-dimensional adjugate identity. For intersection \(\mathbb Z hu\) the \(h\) lifts above each saturated quotient representative cancel \(Z_{2s-1}\) on summing \(h^{1-2s}\). The remaining one-dimensional Poisson transform has height \(e\sqrt V\), covolume \(\sqrt{D/B[u]}\) and Fourier length \((c/e)\sqrt U\). The factor \(B[u]^{-5/2}\sqrt{B[u]}\) gives the first term of \(c_3'\).

For projection rank two use ternary columns \(A_0\) for its image and put \(V_0=A_0^t C^{-1} A_0\). Its two horizontal binary lifts are arbitrary integer columns. Transforming \(Y=B^{1/2}(M+XA_0)V_0^{-1/2}\) gives the multiplier \(D^{-1}(\det V_0)^{-3/2}\) at \(s=5/2\). The saturation normal \(g\) gives \(\det V_0=[\mathrm{sat}:\mathrm{image}]^2 C[g]/D\) by the cross product. The Fourier condition requires the rows of \(W\) to belong to this image. For full-rank \(W\) the HNF count of [the preceding proof](shear_fourier.md) gives the displayed finite sum with exponent three. At rank one the allowed normals are all primitive \(g\perp a\) modulo sign. The compatible index factor on each plane is \(Z_3\sum_{i\mid c}i^{-2}\) since every residue of the upper triangular entry is allowed for a cyclic image.

To transform \(\det(I+Y^tY)^{-5/2}\), rotate the two binary frequency columns to \(xe_1,ye_2\). The transform in the first column after diagonalization is \(2\pi(1+ph)e^{-ph}/3\), where \(p=x\) and \(h=\sqrt{1+v_1^2}\) for second column \(v\). The residual weight is \((1+|v|^2)^{-2}\). At \(t=v_1\), integration in \(v_2\) gives \(\pi(1+yh)e^{-yh}/(2h^3)\). The result is \(\pi^2/3\) times the integral of \((1+xh)(1+yh)e^{-s_0h}/h^3\) over \(t\). Subtract the derivative of \(te^{-s_0h}/h\) to obtain \((s_0+xy/h)e^{-s_0h}\). Integration with \(t=\sinh v\) proves the stated Bessel formula, including its \(y=0\) limit. The matrix integral converges locally uniformly near \(5/2\) by the successive column integrals. At rank one the normal sum has exponent \(s-1>1\) on a binary lattice for real \(s>2\). The HNF index sum and the lift transforms also converge locally uniformly there. Thus the continuation and subtraction leave these nonzero coefficients as stated. Their positivity and the analytic split sum justify the scaled Fourier-mass bounds below. The independent Ewald transform on a generic torus of order 257 agreed within \(8.0\times10^{-9}\) in the third weight and \(1.8\times10^{-9}\) in Wilson. [Code](parabolic32.py) · [Data](data/dual_torus_modes.json)

## A common descending direction

Set \(\theta_i=2\pi(X_i-1/2)\). Write \({\cal D}=\sum_i\sin\theta_i\partial_{\theta_i}\), \(V=\sum_i(1-\cos\theta_i)\). We prove
\[
                 {\cal D}F\ \ge\ \kappa\sum_i\sin^2\theta_i. \tag{1}
\]
A common choice is \(\kappa=1/1000\) on the scale interval. At \(\beta_0,r=1/512\) one can take \(1/5\) for the third weight and \(2/25\) for Wilson in both orientations.

For \(W\) let \(N=\|W\|_*\) be its sum of singular values in integer coordinates. If the rows are \(u,v\), \(N^2=|u|^2+|v|^2+2|u\times v|\). Approximate the coefficients with \(N\le19/4\) by dyadic rationals invariant under signed permutations of the rows and columns. Retain the center-shift sign \((-1)^{\sum W_i}\). To bound the error, for any integers \(w_i\) one has \( |\sin(\sum w_i\theta_i)|\le\sum |w_i| |\sin\theta_i|\) by addition of angles. Cauchy–Schwarz bounds the angular derivative of one error term by
\[
       |\delta c_w|\,\|w\|_1\sum_i |w_i|\sin^2\theta_i .
\]
Use a common upper error on each signed-permutation orbit. By transitivity on the six entries the entire charge is then \(\tfrac16\sum_w |\delta c_w|_{\rm upper}\|w\|_1^2\) times \(\sum\sin^2\theta_i\). Actual perturbed coefficients can be unequal. This relative error bound holds arbitrarily close to every corner.

Average the finite polynomial under the binary row and ternary column sign changes. In the cosine expansion the number of sine factors on every incident row and column must be even. Thus only the empty set and the three four-cycles of \(K_{2,3}\) survive, with the sign of the sine-product term positive before inserting the individual frequency signs \(i^4=1\). The operator \({\cal D}\) commutes with these sign changes. Put \(u_i=(1-\cos\theta_i)/2\). Express the shifted cosines by \(T_k(1-2u_i)\), and the sines by \(\sin\theta_i\,U_{k-1}(1-2u_i)\) and the sign of \(w_i\). The finite derivative is a polynomial plus three polynomials multiplying four-sine products. If \(v_i=\sin^2\theta_i\), the absolute four-sine product is at most \(\sum_{i<j\in C}v_i v_j/6\), by the arithmetic–geometric mean of the six products. Bound each multiplying polynomial above in absolute value by its largest absolute Bernstein ordinate on the unit cube. The resulting lower polynomial for \({\cal D}F\) has separate degree five. Its Bernstein ordinates minus a multiple of the ordinates of \(\sum v_i\) are nonnegative. All 64 corner ordinates vanish exactly. The first calculation performs the two unit shifts \(w\mapsto w\pm e_i\) in differentiating, contracts integer transforms, and compares 46,656 rational ordinates. The second differentiates the averaged original polynomial using \(2u_i(1-u_i)\partial_{u_i}\) and the derivative of each explicit sine factor. It constructs its controls independently from symbolic Chebyshev polynomials.

## Enclosures and frequency tails

Write \(\rho=2\pi\beta^{-5/6}\) and \(\eta=\exp r\). Take \([l,h]\) enclosing \(\rho\) in a scale cell. Singular values of a perturbed frequency lie between \(l/\eta\) and \(h\eta\) times the individual singular values of the integer frequency. Both matrix kernels decrease in each singular argument. For the first orientation this follows from monotonicity of \(xK_1(tx)\) for \(t\ge1\). For the reciprocal matrix kernel the derivative in \(x\) is \(-xK_0(x+y)-xyK_1(x+y)\). In the rank-one first-family formulas the two nonexponential prefactors have cubic scale powers one and two in \(\rho/(2\pi)\), with stretch \(\eta^{\pm5/2}\) and \(\eta^{\pm9/2}\) respectively. These follow from the factors \(D^{-1/2}\sqrt U/V\) and \(D^{-1/2}\sqrt V L_a/U\). The pure exponential term has no prefactor. For the reciprocal family the prefactors in the vector, first plane and section/normal terms have scale powers one, four and zero and stretch exponents \(2,5,5/2\). The primitive binary section uses Euclidean norm power \(-4\) or \(-3\) in the cubic coefficient.

One implementation encloses the primitive section with the determinant-one binary split on a saturated basis. For squared integral Gram \(\left(\begin{smallmatrix}p&b\\b&q\end{smallmatrix}\right)\) of determinant \(d^2\), the two normalized metrics have smallest eigenvalue at least \(d/(p+q)\). Each omitted square ring of index \(k\) has \(4k\) unoriented vectors and both split kernels at argument \(x>2\) are at most \(e^{-x}\). A geometric majorant bounds both tails. The independent check sums primitive ternary vectors in the exact plane inside the Euclidean disk of radius 384. Its omitted inverse-power sum at exponent \(j\) is at most \(\frac j2\int_{384}^\infty (1+2v)^2 v^{-j-1}\,dv\) by plane packing.

For the original \(\chi\) kernel, the first central calculation uses four-point Gauss integration after \(t=\sinh v\), on 24 equal panels of \([0,3]\). The absolute value of the integrand before \(2xy/\pi\) on a complex disk of radius \(1/2\) about any panel center is at most \(17 K_1(7x/8)K_1(7y/8)\) since \(\Re\cosh z>7/8\). The degree-seven Taylor remainder times twice the panel length bounds the quadrature error. The Gauss weights are positive and sum to that length. For the remaining real tail use \(K_1(z)\le \sqrt{\pi/(2z)}e^{-z}(1+3/(8z))\) and the tangent lower bound to \(\cosh v\) at 3. For the scale sweep write \(K_1(z)=\sqrt{\pi/(2z)}e^{-z}R(z)\), and \(\alpha(z)=\max(0,3/(8z)-15/(128z^2))\). From the square-root integral in [the preceding proof](shear_fourier.md), \(1+\alpha(z)/t\le R(zt)\le1+3/(8z)\) at \(t\ge1\). Under the probability density proportional to \(e^{-(x+y)\cosh v}\) on \(v\ge0\), the mean of \(\cosh v\) is \(K_1(x+y)/K_0(x+y)=1/b_0\). Jensen applied to both reciprocal powers gives
\[
 (1+b_0\alpha(x))(1+b_0\alpha(y))\le
 \frac{\chi(x,y)}{\sqrt{xy}K_0(x+y)}\le
 (1+3/(8x))(1+3/(8y)).
\]
The audit encloses \(K_0,K_1\) using the alternating Taylor bounds of orders at most eight for \((1+u/(2z))^{\nu-1/2}\) under the gamma density of shape \(\nu+1/2\). This follows from the same Laplace integral, and the signs of all Taylor remainders hold for every \(u\ge0\).

There are 7,630 frequencies modulo sign in the retained set. In the first check the next 636,196 through \(N=10\) are included with upper coefficients. Radial kernels in the tail use the exponential upper bounds for \(K_0,K_1\), and \(K_2=K_0+2K_1/z\). Outside the core a primitive Euclidean binary section has inverse-cube mass below 10 by disk packing, and inverse-fourth mass below 22 even by ambient cubic rings. For \(N>10\), compare with the exactly cubic expansion at \(\rho'=2\). From the positive hyperbolic-cosine integral for \(K_\nu\), \(K_\nu(az)\le e^{-(a-1)z}K_\nu(z)\) for \(a\ge1\). The coefficient is bounded by the cubic coefficient there times
\[
         (h/2)^j \eta^b \exp[-(l/\eta-2)N],
\]
where \(j=2,b=9/2\) in the root chart and \(j=4,b=5\) in the reciprocal chart. This follows term by term, including the \(xy\) factor of the matrix transform. Use \(\|W\|_1^2/6\le N^2\) and the decreasing maximum of \(N^2e^{-(l/\eta-2)N}\) beyond 10. The total comparison-coefficient mass is the value at zero minus the constant. Both are bounded by the reviewed independent split sums. At the reciprocal reference cube even the full zero-shear value is an upper bound for the mass because the constant is positive in (E),(F), since \(t<1\) and the two hatted vector constants at the identity are positive already from the constant in (A).

The second computation counts **all** 3,836,620 signed frequencies in \(19/4<N\le12\), by the two independent three-vectors. Bins of width \(1/32\) use the exact comparison of \(N^2\) with the squared edge. Each bin records \(\sum\|W\|_1^2\) by rank and, at rank two, the gcd of all entries. The divisor factor at rank two is bounded by \(Z_2\sum_{i\mid c}i^{-1}\) or \(Z_3\sum_{i\mid c}i^{-2}\). With \(p=l/\eta\) the first-family matrix kernel is bounded above by \(\sqrt{\pi pN/8}\,e^{-pN}(1+3N/(8p)+9/(64p^2))\), since \(xy\ge p^2\) and \(x+y=pN\) in that cubic upper bound. In the reciprocal upper transform put \(xy\le(pN)^2/4\) and \(|g|\ge1\). For rank one use \(c|a|,c|b|\le N\) and the packing bounds 8 and 10 for the two section exponents. The signed histogram uses the denominator 12 for both overall signs and six interchangeable coordinates.

For \(N>12\) the audited scale intervals have \(l/\eta>4,h\eta<6,\eta^5<1.1\). The preceding formulas imply \(c_W<3000(1+N)^3 e^{-4N}\) separately for each objective in both charts. Indeed the rank-one divisor sums are bounded by \(cZ_2,cZ_3,c^2 Z_4,Z_2\) or \(c\) as applicable. The section masses are at most 8 and 10. The first-family rank-two factor is at most \(2c(8\pi^3/(3Z_5Z_4))\) times the preceding kernel bound. The reciprocal factor is at most \(1.1Z_2 Z_3(4\pi^2/(3Z_5Z_4))\) times \(s_0 K_1(s_0)+s_0^2 K_0(s_0)/4\). Together with the elementary exponential Bessel bounds these estimates give the stated constant for the positive Wilson combination as well. Count at most \((2k+3)^6/2\) frequencies in \(k\le N<k+1\). Consecutive majorants after multiplication by \(N^2\) have ratio at most \(e^{-4}(15/14)^3(14/13)^2(29/27)^6<1/2\). This second bound uses no zero-shear evaluator.

## From the parameter tori to the quotient

At half-integral \(X\) every individual sine of a frequency angle vanishes. Conversely (1) forces all coordinates to be half-integral at any shear critical point. Centered at a corner, with diagonal sign matrix \(J_{ii}=\cos\theta_i=\pm1\) and shear Hessian \(A\), (1) gives \(z^tJAz\ge\kappa|z|^2\). On the plus and minus coordinate subspaces the compression of \(A\) is respectively at least \(\kappa I\) and at most \(-\kappa I\). By inertia these dimensions exhaust all six signs. Following \(\dot\theta_i=-\sin\theta_i\) to the all-half minimum and integrating (1) yields the stronger value bound \(F(X)-F(\tfrac12\mathbf1)\ge\kappa V\). For an exactly antipodal coordinate, approximate by interior coordinates and pass to the limit.

At the central cube the five columns \(e_1+e_2,e_1-e_2,e_1+e_3,e_1+e_4,e_1+e_5\) are a basis of \(D_5\) with Gram \(4^{1/5}H(\tfrac12\mathbf1)\). They have determinant of absolute value two and all coordinate sums are even. The reciprocal chart gives the dual at that point. At the all-half shears the distance from the D center is at most
\[
  \sqrt{10/3}\,|\log(\beta/\beta_0)|+\sqrt5\,r < 51/256.
\]
The first term is the distance between the two unperturbed diagonal block scales by congruence. The second follows by bounding the five relative log eigenvalues in \([-r,r]\). Inversion is an isometry. The reviewed full-dimensional radial increase on this ball handles the possible ambient minima and the strict value comparison there. Every other shear has the strictly larger value just proved, and every other shear critical point has a negative direction. [D isolation](radial_tensor.md)

[Primary code](cubic_certificate.py) · [Scale census](cubic_bands.py) · [Second arithmetic](cubic_audit.py)

The primary scale covers have 47 and 29 closed intervals in the root and reciprocal charts. The separate covers have 57 and 32. Their weakest independently recomputed derivative multiples are 0.00104397 and 0.0335890 in the root chart and 0.0156142 and 0.00178883 in the reciprocal chart, in third-weight/Wilson order. The center-scale repeat at the larger radius gives 0.207014 and 0.0928649 in the root chart, 0.238931 and 0.0804849 in the reciprocal chart. [Closed-cover check](data/cubic_records_check.json) · [Root audit](data/cubic_audit_root.json) · [Reciprocal audit](data/cubic_audit_dual.json)
