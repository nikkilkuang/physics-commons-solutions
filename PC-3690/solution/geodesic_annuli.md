# Full-dimensional tests on geodesic annuli

Write \(F\) for either objective. At a global minimizer \(F\) is at most its corresponding D comparison, and both squared systoles exceed \(q=37/32\) for the third weight or \(75/64\) for Wilson. The area in either metric is at least \(\max(513/512,\sqrt3 q/2)\). These inputs come from [the global systole proof](global_systoles.md) and [the sublattice-volume bound](stability.md). The question in this calculation is whether a **global minimizer** can have a specified positive log distance from a specified reference. A stationary functional in the calculation can contain a multiple of the radial derivative of \(F\).

## Checked D intervals

A global minimizer in either closed Frobenius log ball of radius **9/16** about a D lattice must be its center. The center values then identify D₅* as the only possible third-weight global minimizer in the union of the balls, and D₅ as the only possible Wilson global minimizer there. This statement restricts unrestricted minimizers, using their stationarity and established systole floors.

The interval computation covers every positive direction on each closed band \([i/32,(i+1)/32]\), \(6\le i<18\). In the table the last two columns are the least lower endpoint of the stationary functional and the total node count across the all-directed replays. The [existing radial isolation](radial_tensor.md) covers every radius through 3/16.

| Objective | Center | Least lower endpoint, rounded down | Directed nodes |
|---|---|---:|---:|
| Ê₃ | D₅* | 68.83116654 | 3,231,097 |
| Ê₃ | D₅ | 68.83210425 | 2,832,292 |
| Wilson | D₅* | 26.23260221 | 2,154,082 |
| Wilson | D₅ | 26.23266373 | 2,119,394 |

Files in data/annular/proposals, checked and outward have the form D5_objective_reverse_i_j_32_0.json. The reverse flag is zero at the dual D center and one at the root D center. Higher bands can be included only after checking both endpoints and each strict comparison. The proof of this table uses the outward files. For the third weight about D₅*, split the last band at 35/64. The unsplit proposal missed the comparison; both children pass. [Exact endpoint census](data/annular_balls.json)

Consequently, at any global minimizer distinct from its proposed D orbit, **both squared systoles are strictly below 1.47422**. In a perfect cone for the opposite metric the normalized deformation \(X\) satisfies \(\operatorname{tr}X/5\le\gamma_P/q\) where \(q\) is the tested squared systole and \(\gamma_P=\det(P)^{-1/5}\) in minimum-one normalization. For \(q\ge1.47422\) only the D cone is possible, by the determinants in perfect_comparison.md, and \(\gamma_P=8^{1/5}\). At any log radius \(r>0\), minimizing the trace on the sphere \(\sum x_i=0,\sum x_i^2=r^2\) gives at most two log eigenvalues. The Lagrange equation \(e^{x_i}=a+b x_i\) and strict convexity prove this, and the two constraints have independent gradients. If the negative value repeats \(k\) times the trace divided by five is
\[
 m_k(r)=\frac{k e^{-r\sqrt{(5-k)/(5k)}}+(5-k)e^{r\sqrt{k/(5(5-k))}}}{5}.
\]
Each \(m_k\) increases strictly with positive radius. At 9/16 the interval computations in annular_consequence.py give \(8^{1/5}/\min_k m_k<1.47422\). Such a global minimizer is therefore in one of the reviewed balls. The [endpoint and density calculation](data/annular_balls.json) uses all four integer multiplicities.

## Shell and derivative variables

About a reference with basis \(V\) write the physical metric as \(V^t\exp(rS)V\), where \(S=S^t\), \(\operatorname{tr}S=0\), and \(\operatorname{tr}S^2=1\). Inversion gives the opposite generator in the corresponding dual frame. For a charge of exterior degree \(p=1,2\), let \(u\) be its unit vector in the reference exterior space, \(b\) its reference squared norm, and \(T\) the signed infinitesimal exterior action of \(S\). The sum of any \(p\) eigenvalues of \(S\) has absolute value at most \(b_p=\sqrt{p(5-p)/5}\) by orthogonal projection of the indicator vector perpendicular to the all-ones vector. The spectral measure of \(T/b_p\) in \(u\) is a probability measure on \([-1,1]\). Denote expectation in this measure by brackets. With \(\rho=rb_p\), set
\[
 h=\langle x\rangle,\quad k=\langle x^2\rangle,\quad m=\langle x^3\rangle,\qquad
 y=\langle e^{\rho x}\rangle,\quad d=\langle x e^{\rho x}\rangle.
\]
The physical squared norm is \(b y\) and its radial derivative is \(b b_p d\). For vectors the natural argument is the squared length, for planes it is area, so let \(t=(b y)^{1/p}\), \(z=p\pi t\) and \(w=e^{-z}/t^{p-1}\). The four counting slots have the unaltered multiplicities of (A)–(C), including the index weights of binary sublattices.

Subtract arbitrary rational combinations of the identities (J),(K) of [the lower-bound derivation](global_bound.md) from the physical objective. Add arbitrary rational combinations of their radial first derivatives, together with \(\tau F'(r)\). At a stationary point the result equals \(F\). The scalar offset \(B\) is the original constant plus the constants in (J),(K) times the multipliers as specified in verify_spectral.py. Differentiating the weight and kernel gives \(D_p g=z(g'-g)-(p-1)g\). After putting the factor \(1/p\) of this differentiation in the derivative kernel, the physical contribution from a charge is
\[
 w\,[f(z)+(b_p d/y)g(z)] . \tag{R}
\]
Here geodesic_verify.config reconstructs \(f,g,B\) from the saved rational multipliers. Both positive and negative derivative multipliers are allowed. The termwise differentiations are justified by the local exponential packing estimates in [the Hessian proof](hessians.md).

For the first marked reference shells use cardinality \(N\) and a separate polynomial \(P(h,k,m)\) of weighted degree at most four, the weights being \(1,2,3\). The sum of these polynomials will be taken over shell *averages*. Find a lower bound \(e\) on \(N\,(R)-P(h,k,m)\) for every permitted charge of that shell, at all radii of the closed interval. Every remaining charge has \(b\) at least the next complete reference norm and \(y\ge e^{-r b_p}\). Intersect this bound with the physical norm floor. Check separately the two real half-line inequalities \(f\pm b_p g\ge0\) using the procedure in [the axial proof](axis_derivation.md). They apply because \(|d|\le y\). This omits only nonnegative terms.

## The angular domain

For \(v=k-h^2\), \(\alpha=1+h,\ \beta=1-h\), one has \(0\le v\le\alpha\beta\). If \(v>0\) and \(Y=x-h\), positivity of \(\langle(\alpha+Y)(Y-a)^2\rangle\) for all real \(a\) and its version with \(\beta-Y\) implies
\[
 v/\alpha-\alpha\le \langle Y^3\rangle/v\le\beta-v/\beta.
\]
Accordingly set \(h=2u-1,\ v=t_0(1-h^2),\ k=h^2+v\),
\[
 m=h^3+3hv+v\,[t_0(1-h)-1-h+2w_0(1-t_0)]
\]
on the closed cube \(0\le u,t_0,w_0\le1\). The cases \(v=0\) have \(m=h^3\). This cube contains all physical angular moments, including point masses.

For \(0<\rho<4\), both \(e^{\rho x}\) and \(xe^{\rho x}\) have nonnegative fourth derivative on \([-1,1]\). Their cubic Hermite polynomials interpolating with multiplicity two at two distinct sites are lower bounds. Those interpolating at \(-1,+1\) and with multiplicity two at an interior site are upper bounds. The sign follows from the product of the four nodal differences in the interpolation remainder. Integrating an interpolant uses only \((1,h,k,m)\). The interpolation sites can be chosen anew in each subdivision box, since both signs hold throughout the entire support. At the two endpoints of any radial slice in \(\rho\), combine the resulting bounds by linear interpolation. The absolute interpolation errors for both means are at most \(\epsilon=(\Delta\rho)^2 e^{\rho_{\max}}/8\) from the second derivative in \(\rho\). When lower bounding \(a y+b' d\) both endpoint contributions use the same interpolation parameter, with error \((|a|+|b'|)\epsilon\).

The first verifier encloses each residual using Bernstein control coefficients and a Taylor bound for \(A(y)+dB_1(y)\), where \(A=Nwf,\ B_1=Nw b_p g/y\). The second verifier geodesic_outward.py makes all endpoint operations outward, and subdivides **integer** Bernstein coefficients. At the root every coefficient is rounded down after scaling by \(2^{38}\). After one de Casteljau split the lower integer error grows by at most four units, since the separate degree of the polynomials is at most four and all averages have positive weights. Thus at level \(j\) a stored integer \(n\) encloses the true coefficient in \([n,n+1+4j]/2^{38}\). The initial integer bound and the depth cap make the two-integer sums and the subsequent dyadic conversions exact within their stated numerical types. Apply the convex hull property to each scalar polynomial assembled on the box.

In detail, choose a dyadic \(y_c\) near the midpoint of the allowed range and a binary64 \(d_c\). The tables in radial_tables give intervals for \(A,B_1,A',B_1'\) at \(y_c\), and upper bounds \(M_0,M_1,M_2\) on \(|A''|,|B_1''|,|B_1'|\) throughout the hull of the range and \(y_c\). These use \((D_p^2-pD_p)/(p^2 y^2)\) on the first weighted kernel, and \((D_p-2p)(D_p-p)/(p^2 y^2)\) on the second (which already has its \(1/y\) factor). Let \(a,b'\) approximate \(A'_c+d_c B'_{1,c}, B_{1,c}\) with enclosing absolute errors \(e_1,e_2\). With \(U\ge|y-y_c|,\ W\ge|d-d_c|\), the affine expansion has absolute remainder at most
\[
 Ue_1+We_2+\tfrac12 U^2(M_0+\sup|d|M_1)+UW M_2.
\]
Subtract the actual support polynomial together with the linear interpolants before taking Bernstein minima. Every bisection uses both children. An empty intersection of certified norm or angular bounds can be ignored. Remaining terminal leaves always contribute their computed lower endpoints, including those reaching the requested depth.

## Summing the angular polynomials

Each physical shell is invariant under the reference point group. Its linear mean in \(h\) vanishes by its scalar second moment and \(\operatorname{tr}T=0\). The exact higher averages of each monomial \(h^a k^b m^c\) are homogeneous polynomials of degree \(a+2b+3c\) in the entries of \(S\). Take fifteen upper-triangular coordinates for a symmetric matrix in five physical dimensions, projecting off its trace. In the six-coordinate realization of an A form take its fifteen off-diagonal entries, fill the diagonal to give row sums zero and subtract the trace multiple of the orthogonal projection onto the sum-zero space. Values for the generators \(T,T^2,T^3\) and the reference charge rows are accumulated with integer arithmetic. Finite differences recover the tensor coefficients in geodesic_tensors.py; their rational tables use unscaled \(T\), so divide by \(b_p^{a+2b+3c}\) in the normalized moments. The comparison matrix_shells.py independently enumerates Gauss pairs and interpolates the invariant polynomials at an exact full-rank matrix of integer test directions for each degree. Its comparisons include all retained charges and both frame orientations, without a sampled approximation to the polynomial identity.

A first type of coefficient file cancels all homogeneous angular polynomials to a constant plus a multiple of the squared norm in one tangent representation at unit norm. Sum the absolute residual coefficients over full monomial orbits to account for the small rationalization error. A second type uses a sum of squares. For the latter use the actual entries \(x_i\) of the normalized generator with \(|x_i|\le1\). Let \(m_\alpha\) now denote the average of \(x^\alpha\) over the finite reference group, one variable per nonvanishing monomial orbit of total degree at most four. All \(|m_\alpha|\le1\). The equalities \(Em=e\) come from the constant one, the trace constraint times monomials of degree at most three and \(\|S\|_F^2=1\) times monomials of degree at most two. In the six-coordinate frame the squared norm is twice the sum of squared off-diagonal entries plus the sum of the squared row sums of these entries. For each chosen list of polynomials of degree at most two the orbit average of their Gram matrix \(M_j(m)\) is positive semidefinite. Signed parity splits these lists in the D frame. All such Gram constraints are necessary even if some rows or blocks are dropped.

If the shell-average polynomial is \(c\cdot m\), take the saved integer factors \(L_j\) and equality multipliers \(b\), divided by their exact dyadic denominators. Put
\[
 d=c+E^t b-\sum M_j^*(L_jL_j^t).
\]
Then \(c\cdot m\ge d_0-b\cdot e-\sum_{\alpha\ne0}|d_\alpha|\). This follows by inserting the equalities, the exact constant moment and the nonnegative trace products. The products of integer factors are computed exactly in certified_average; Arb encloses the analytic normalizations. Feasibility or optimality reports from the conic solver are unnecessary for this certificate. Finally add the scalar offset, this angular lower bound, and all the shell residual lower bounds. If their sum is above the D comparison, the annulus contains no global minimizer. The argument is uniform in the fourteen-dimensional tangent before quotienting. The finite arithmetic is reviewed separately in reviews/.
