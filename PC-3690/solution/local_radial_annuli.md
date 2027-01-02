# Third-weight stationarity near both D lattices

Let \(L_0\) be either normalized D lattice. In physical orthonormal coordinates write a geodesic as \(e^{rS}\), where \(S\) is symmetric, traceless, and \(\operatorname{tr}S^2=1\). Take \(F(r)=\widehat E_3(e^{rS})\) in these coordinates. Subtract its metric-independent scalar before complexification. The radial test concerns \(F'(r)/r\) at positive \(r\) and runs over the entire tangent sphere. The centered D gradient vanishes. The reviewed inner radii are 51/256 and 53/256 at the root and dual center. [Inner balls](radial_tensor.md)

## Finite derivatives and the angular bound

Use the full second and third directional derivatives at zero and the complete finite shells of squared vector cutoff 12 and area cutoff 5 at orders four and up. An integer shell cut is rounded as in the coefficient calculation. The lower-degree term to bound at order six is
\[
 P(r,S)=\sum_{k=2}^6 D_k(S)r^{k-2}/(k-1)!.
\]
On each closed radial bin use the five Bernstein ordinates of this quartic in \(r\). For \([l,h]\) the ordinate at index \(j\) of \(r^a\) is \(\sum_{i\le\min(a,j)} {j\choose i}{a\choose i}l^{a-i}(h-l)^i/{4\choose i}\). At each ordinate average the monomials over signed permutations. Since the physical shells are invariant, this leaves the polynomial value unchanged after replacing every monomial by its orbit average and adding the corresponding coefficients. Averaged multiples of \(\operatorname{tr}S\) and \(\operatorname{tr}S^2-1\) vanish. Averaged squares of polynomials in the entries of \(S\) are nonnegative. The saved integer Gram factors subtract a sum of these squares and add multiples of the two identities. Every averaged positive-degree monomial has absolute value at most one. Thus the remaining constant minus the sum of absolute nonconstant coefficients is a valid lower bound. The audit reconstructs the Gram products and the identities from integer monomials and recomputes all five ordinates. The minimum of the five holds at every radius of the bin. [Primary calculation](local_radial_six.py) · [Separate Gram multiplication](audit_radial_angular.py)

For \(7\le k\le n\) use the reviewed flattening estimates at orders seven and eight. Higher finite coefficients, when included, are enclosed by the Frobenius norm of the symmetric tensor. If the polynomial coefficient of coordinate monomial \(\alpha\) is \(a_\alpha\), its contribution to the squared tensor norm is \(|a_\alpha|^2/[{k\choose\alpha}2^{o(\alpha)}]\). Here \(o(\alpha)\) counts off-diagonal factors, since normalized physical coordinates use \(\sqrt2 S_{ij}\) there. Include every distinct monomial in the orbit. Discard favorable lower bounds at these orders. For omitted shells at orders four through \(n\), an independent circle of radius \(R\) incurs the loss \(M_{\rm omit}(R)\sum_{k=4}^n k h^{k-2}/R^k\). The same formula bounds a contribution multiplied by any number in \([0,1]\). [Finite tensors and omitted-shell mass](radial_tensor.md)

## Spectral average on an ellipse

Put \(b_p=\sqrt{p(5-p)/5}\) for exterior degree \(p=1,2\), and denote by \(T\) the infinitesimal exterior action of \(S\). Its eigenvalues \(t_i\) are sums of \(p\) eigenvalues of \(S\). Their normalized values \(w_i=t_i/b_p\) satisfy
\[
 |w_i|\le1,\qquad \overline w=0,\qquad \overline{w^2}=1/4 .
\]
Indeed the upper bound is the length of the trace-free projection of a coordinate indicator. Sampling \(p\) of the five entries of a mean-zero unit vector without replacement gives variance \(p(5-p)/20\) for their sum. Both physical orientations use the same list with opposite signs.

Take the ellipse \(z=a\cos\theta+ib\sin\theta\), \(a=2, b=9/8\). The real parts of all \(e^{\pm z t_i}\) are positive throughout its closed interior, since \(b b_2<\pi/2\). For a charge of unperturbed squared norm \(Q\), write its squared norm at \(z\) as \(Q\sum_i\omega_i e^{\pm zt_i}\) with \(\omega_i\ge0\) and \(\sum\omega_i=1\). Each unsigned scalar kernel \(f\) is the Laplace transform of a positive measure in squared norm. The plane case follows by the subordination integral in the disk proof. Hence
\[
 |f(Q\sum_i\omega_i e^{\pm zt_i})|
 \le f(Q\sum_i\omega_i\operatorname{Re} e^{\pm zt_i})
 \le \sum_i\omega_i f(Q\operatorname{Re}e^{\pm zt_i}).
\]
On each complete unsigned shell the weighted projectors of physical unit charges have scalar average. Distinct exterior basis vectors carry different sign characters, and coordinate permutations are transitive on the basis. Every eigenspace coordinate therefore has average weight \(1/{5\choose p}\). This permits taking a uniform spectral average *after* bounding the individual kernels. Primal and reciprocal masses must be added at opposite arguments before applying the two moment conditions. Changing the sign of the real part of \(z\) changes \(w\) to \(-w\) in the combined bound. Reflection in the real axis preserves it. Both changes preserve the moment conditions.

For each of 64 quadrant arcs divide \([-1,1]\) into 48 intervals. Enclose \(e^{\pm a\cos\theta\, b_p w}\cos(b\sin\theta\, b_p w)\) below by the stored positive integer divided by 512. Evaluate the unsigned scalar mass at the corresponding lower argument including all absolute physical coefficients. At fixed \(p\), let \(m_j\) be the sum of the two orientations' mass bounds on phase interval \(I_j\). From any rational \(B,C\) a uniform quadratic majorant has constant \(A=\max_j(m_j-\min_{w\in I_j}(Bw+Cw^2))\). The spectral mean is thus at most \(A+C/4\). The checker re-derives the two arguments by monotonicity on smaller rectangles, and computes the quadratic minima over rational endpoints and every interior extremum.

The finite mass uses the complete Gauss counts through squared length 30 and area 14. For the tail let \(y\) bound the squared length or area, respectively. With shortest length \(\ell\ge1\) and least area \(A_0\ge1\), the vector count is at most \((1+2\sqrt y/\ell)^5/2\). For a reduced plane basis take its first vector \(jv\), \(v\) primitive, of length at most \(\sqrt{2y/\sqrt3}\). Projection off \(v\) has shortest length at least \(A_0/|v|\). A projected second vector of length at most \(y/(j|v|)\) allows at most \(j\) lifts modulo the first vector once the primitive projection and its multiple are specified. Count all nonzero projected vectors modulo sign. The resulting \(j(1+2y/(jA_0))^4\) is decreasing on \(1\le j\le6y/A_0\). Here \(j\le\sqrt{2y/\sqrt3}/\ell\le6y/A_0\) at \(y\ge14\) for the two D spectra as checked at 14. Counting first vectors including their multiples and choosing their signs gives the upper count \((1+2\sqrt{2y/\sqrt3}/\ell)^5(1+2y/A_0)^4/4\). An absolute scalar tail at phase lower factor \(c\) is bounded by a sum of these counts at \(y+1\) times \(e^{-\pi c y}\) or \(e^{-2\pi\sqrt c\,y}\), respectively. This uses \(J_s(x)\le e^{-x}/(x-(s-1)_+)\) and the explicit lower-end tests including the plane prefactor. The direct incomplete-gamma checker uses the actual shortest lengths and areas and twenty extra bins before the geometric tail. Uniform absolute convergence provides the analytic function throughout the ellipse. [Mass and signs](radial_contour.py) · [Second computation](check_local_contour.py)

## Weighted Cauchy remainder

Let \(T_0(z)=(1+d z^2)^m\), \(d\ge0\), \(m\ge0\), \(n\ge6+2m\). Take the ordinary Taylor polynomial through order \(n\) of \(G=T_0 F\), divide by \(T_0(r)\), differentiate at \(r\), then divide by \(r\). For an original Taylor term \(a_k r^k\) with \(k\le n\), the multiplier of \(k a_k r^{k-2}\) is
\[
 H_k(s)+(2s/k)H_k'(s),\qquad
 H_k(s)=(1+s)^{-m}\!\sum_{j=0}^{\min(m,\lfloor(n-k)/2\rfloor)}
 {m\choose j}s^j,\quad s=dr^2 .
\]
All terms through degree six retain multiplier one, including the constant before differentiation. For higher \(k\), \(0\le H_k\le1\) and \(H'_k\le0\) by differentiating the partial binomial sum. Differentiating its denominator gives \(H_k'\ge-mH_k/(1+s)\). Hence the multiplier lies in \([0,1]\) when \(2ms/(1+s)\le7\) as checked on the entire bin. This proves the validity of the finite negative-only bounds.

For all higher terms the complex Cauchy formula, summed before taking an absolute value, gives the upper loss
\[
 \frac{r^{n-1}}{2\pi T_0(r)}
 \oint |F(z)|\,|T_0(z)|\,
 \frac{|n+1-\delta-(n-\delta)r/z|}{|z|^{n+2}|1-r/z|^2}|dz|,
 \qquad \delta=\frac{2mdr^2}{1+dr^2}.
\]
In fact the discarded series is the sum of \((j-\delta) r^{j-2} [z^j]G /T_0(r)\) for \(j\ge n+1\). Every ellipse radius exceeds \(r\), justifying summation. The complex checker splits each quadrant arc and the radial interval again. A positive result may choose any single \((n,d,m)\) valid throughout the bin. [Quadrature with interval arcs](check_local_contour.py)

## Closed derivative-only intervals

The outward radial derivative of the third-weight function is positive on the punctured closed ball of radius **25/64 around D₅** and **13/32 around D₅***, for every tangent direction. Every other ambient critical point therefore lies outside these balls. In both centers the first band starts at 3/16, strictly inside the already checked inner ball. At order eight the choice \(T_0(z)=1+z^2/4\) gives 13 and 14 consecutive positive bands. On these bands the lower bounds for \(F'(r)/r\) are greater than 0.27818 and 0.16428 respectively. The independent real-modulus quadrature evaluates \(|1+d z^2|^2=(1+d(x^2-y^2))^2+4d^2x^2y^2\) and the numerator and denominator as real sums of squares. Its angular and radial subdivisions differ from the complex quadrature. Both include arc speed and the factor for complex conjugacy. The lower bound used on a band is the lesser of the two results. The original order-nine data in the rejected shared-matrix directory enter neither calculation. [Actual joined bins](data/local_d_annuli/joined_independent_contour_8_30.json) · [Real-modulus quadrature](radial_weighted_replay.py)

## A necessary sign at a local minimum

The radial test can also use the second derivative along the same physical geodesic. At an ambient local minimum at \(r>0\),
\[
 D_nF(r):=F'(r)/r-F''(r)/n\le0
\]
for every positive integer \(n\). This test allows radial stationary points with negative radial curvature in an annulus. To rule out an ambient minimum it suffices to prove \(D_nF>0\). A degree-\(k\) derivative term in the previous polynomial acquires the factor \((n+1-k)/n\). Thus all retained factors through \(n\) are nonnegative, and the order \(n+1\) term vanishes exactly. Multiply all five Bernstein target vectors by these factors degree by degree before finding any Gram witness. The finite-shell bounds and omitted-shell allowances at the remaining controlled orders have their respective factors. No sign of a third or higher derivative at a candidate minimum is assumed.

For \(g=r/z\), the summed ordinary Taylor tail of this differential functional has geometric factor
\[
 \sum_{j=0}^{\infty} (n+1+j)(1-(n+j)/n)g^j
 = -\frac{g[(n+2)-n g]}{n(1-g)^3}.
\]
Consequently its absolute bound on each ellipse arc is the integral, divided by \(2\pi\), of
\[
 |F(z)|\,\frac{r^n\,|(n+2)z-nr|}{n |z|^{n+1}|z-r|^3}\,|dz|.
\]
The mass bounds and phase moments above apply unchanged. The original derivative-only and this derivative-and-curvature test give different conclusions on their respective annuli. [Curvature calculation](local_radial_curvature.py)

## Exclusion of additional ambient minima through radius 17/32

Take \(n=9\). For each center the five closed intervals \([j/32,(j+1)/32]\), \(j=12,\ldots,16\), cover from 3/8 through 17/32. Their lower bounds on \(D_9F\), taking the smaller of the two directed calculations and rounding down, are as follows.

| Center | \(j=12\) | 13 | 14 | 15 | 16 |
|---|---:|---:|---:|---:|---:|
| \(D_5\) | 0.66538 | 0.69265 | 0.51385 | 0.35864 | 0.06888 |
| \(D_5^*\) | 1.06909 | 0.87955 | 0.63187 | 0.07294 | 0.21534 |

Since 3/8 lies inside both derivative-only balls, every ambient local minimum in either closed ball of radius **17/32** is its center. The argument at a candidate minimum uses only its vanishing first variation and nonnegative second variation along the geodesic from the center. Both apply to a degenerate local minimum as well. At radii covered solely by the table a stationary saddle can still occur. [All intervals and both estimates](data/local_d_annuli/curvature_check_9_32.json)

For the ninth order the coefficient generator evaluates the polarization formula on integer tangents. In each exterior slot it takes an owning copy of the tangent, divides by the gcd of its entries, evaluates the integer moments, and restores that gcd to power nine after forming each partition product. The integer infinity-norm bound on all partial dot products is \(du^2 K^9\), with \(u\) the largest charge coordinate modulus, \(d\) the exterior dimension and \(K\) the maximum absolute row sum after division (increased to at least one). The implementation tests this against \(2^{62}\) or \(2^{125}\) before choosing its signed integer type. The partition moment products and their absolute sums use the floating guards in the earlier finite-tensor argument, with their maximum checked below \(2^{900}\). The second calculation generates weighted Gauss pairs, builds matrix-exponential and upper-incomplete-gamma power series and compares the resulting directional derivatives in three rational directions after unit normalization. A parity generating-function count and disjoint orbit enumeration give 57,860 monomials in 807 orbits. The Frobenius bound uses the interval coefficients of all these orbits. [Finite-difference generator](radial_high_polynomials.py) · [Integer moment implementation](radial_high_moments.cpp) · [Independent ninth-order check](data/local_d_annuli/gamma_jet_9.json)

The first contour calculation bounds the real and imaginary parts in the closed-form rational kernel. The second sums the two generating functions for \(j\) and \(j^2\) in the complex variable \(r/z\), uses three subdivisions per ellipse arc and four per radius bin, and recomputes the maximum mass by the independent gamma construction. Both subtract the finite-shell omissions and the ordinary Cauchy tail. The degree-ten term vanishes in this differential functional. [Second checker](check_curvature_annuli.py) · [Independent arc masses](data/local_d_annuli/paired_arc_recheck.json)

## Larger balls from the eighth-degree angular polynomial

For a unit trace-free generator put \(D_{10}F=F'/r-F''/10\). Its contribution of order \(k\ge2\) is \((11-k)F^{(k)}(0)r^{k-2}/[10(k-1)!]\). In the sum through degree eight use the full tensors at orders two and three and the same finite shells as above at orders four through eight. Call the resulting polynomial \(P(r,S)\). At either endpoint subtract the symmetrizations of the saved polynomial squares of degree at most eight and add the saved multiples of the trace and unit-norm identities. For each monomial with multiplicities \(m_i\) in the independent entries of \(S\), write \(d=\sum m_i\), and \(c_i=1\) for a diagonal entry and 2 for an off-diagonal entry. Weighted AM–GM applied to \(c_iS_i^2/(m_i/d)\) with weights \(m_i/d\) bounds its magnitude by \(\prod_i(m_i/(d c_i))^{m_i/2}\). This holds separately for all members of the orbit. The constant term minus the sum of these bounds times the absolute residual coefficients gives a lower bound on \(P\). The two calculations reconstruct the integer squares separately. [Endpoint witnesses](data/local_d_annuli/eight_angular/) · [Second construction](check_eighth_angular.py)

For fixed \(S\), the loss relative to the linear interpolant of \(P\) on \([l,h]\) is at most \((h-l)^2\sup|P''|/8\), by the interpolation remainder. In this bound the coefficient of \(|F^{(k)}_{\rm finite}(0)|\) in \(\sup |P''|\) is \((k-2)(k-3)(11-k)h^{k-4}/[10(k-1)!]\) for \(4\le k\le8\). One traversal uses block operator norms, the second uses full Frobenius norms. Positive majorants also pay for the finite terms at orders nine and ten. In orthonormal coordinates flatten the symmetric degree-\(k\) tensor into degrees \(\lfloor k/2\rfloor\) and \(\lceil k/2\rceil\). Each symmetric monomial in either factor has the square root of its multinomial multiplicity in its coordinate. The two unit tensor powers have norm one. The matrix has blocks indexed by parity of the five coordinate signs, equivalent under permutations at each of zero, two and four odd signs. The independent calculation encloses each block by a dyadic midpoint matrix and a remainder with norm at most the square root of the product of its maximum absolute row and column sums. For the midpoint use the row-sum norm of powers of its Gram matrix, with a rescaling and arithmetic error bound at each product. The first calculation instead upper bounds the largest Gram eigenvalue by integer positive-semidefinite factors and a residual row sum. The previous omitted-shell circle bound applies through degree ten with the individual factors \((11-k)/10\). [Integer blocks](local_high_operator.py) · [Gram powers](check_local_operator.py) · [Interval join](join_eighth_annuli.py)

The ellipse with real and imaginary semiaxes 2 and \(3/2\) requires a different plane bound. For an orthonormal two-frame \(U\) in a physical plane, let \(U^te^{zS}U=X+iY\). The real matrix \(X\) is positive definite throughout the closed ellipse since \(|\operatorname{Im}z|\max|s_i|\le(3/2)\sqrt{4/5}<\pi/2\), where \(s_i\) are the eigenvalues of \(S\). Diagonalize \(X^{-1/2}YX^{-1/2}\) with eigenvalues \(a,b\). The principal square root of \((1+ia)(1+ib)\) has squared real part \((\sqrt{(1+a^2)(1+b^2)}+1-ab)/2\ge1\). The factors have arguments strictly between \(-\pi/2\) and \(\pi/2\), fixing the analytic branch from the real geodesic. Thus the real part of the complex area divided by its original area is at least \(\sqrt{\det X}\). In the integral for \(2J_s(2\pi A)/A\) one can replace complex \(A\) by \(\operatorname{Re}A>0\) in the absolute upper bound. This real upper kernel is decreasing and convex as a function of squared area, as follows by the positive Laplace representation above.

Writing \(z=x+iy\), Cauchy–Binet expands \(\det X\) as an average of \(e^{x(s_i+s_j)}\cos(ys_i)\cos(ys_j)\) with nonnegative squared Plücker weights of sum one. Apply scalar convexity and average over each complete shell as before. Set \(t=(s_i+s_j)/\sqrt{6/5}\), \(w=|s_i-s_j|/\sqrt2\). The sum and difference are paired with orthogonal unit vectors after trace projection, hence \(t^2+w^2\le1\). Over the ten choices \(i<j\), \(\overline t=0\), \(\overline{t^2}=\overline{w^2}=1/4\) by \(\sum s_i=0,\sum s_i^2=1\). The cosine product equals \([\cos(y\sqrt{6/5}\,t)+\cos(y\sqrt2\,w)]/2\) and is also at least \(\cos^2(y\sqrt{4/5})\). A common cell for the primal and reciprocal masses uses opposite signs of \(x\). Subtracting the minimum of \(Bt+Ct^2+Dw^2\) on each cell from the paired upper mass, taking the maximum over cells and adding \((C+D)/4\) provides the arc majorant. Vectors use the one-phase bound above. The lower bound on \(X\) throughout the compact ellipse and the polynomial charge counts imply uniform absolute convergence there for the analytic series. [Ellipse calculation](local_blade_contour.py) · [Incomplete-gamma and moment replay](check_blade_contour.py)

The order-eleven term cancels exactly. Apply the differential Cauchy remainder above with \(n=10\) to the remaining orders. Two complex quadratures sum the elementary series for \(j,j^2\) with different subdivisions. A third computes the real modulus of the simplified rational kernel and gives a smallest complete lower bound above 0.01538. [Real-modulus verification](check_eighth_radial_join.py) The certified lower bounds below are rounded down from the smaller of the two complete estimates. Every listed interval is closed and starts at the preceding endpoint, beginning at 17/32.

| Center | Upper endpoints, in order | Lower bounds for \(D_{10}F\) in the same order |
|---|---|---|
| \(D_5\) | 35/64, 9/16, 37/64, 75/128, 19/32 | 0.24116, 0.16356, 0.08461, 0.05793, 0.01704 |
| \(D_5^*\) | 35/64, 9/16, 37/64, 19/32, 39/64, 79/128, 5/8 | 0.39044, 0.30926, 0.22602, 0.14096, 0.07815, 0.05284, 0.01232 |

At an ambient minimum the first radial derivative is zero and the second nonnegative. The strict positive lower bounds rule out an ambient minimum at any point of these annuli. Together with the inner calculation they leave the center as the unique ambient minimum of each closed ball, of radius **19/32 at the root lattice** and **5/8 at its dual**. Integral changes of basis give the same conclusion around every image. [Joined intervals and losses](data/local_d_annuli/eighth_radial_join.json)
