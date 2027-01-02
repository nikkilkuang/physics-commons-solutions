# Polarized heat identities at a marked shortest direction

This derivation concerns a lower bound for either minimum on the full quotient. The numerical value requires a complete certificate census over the shorter squared systole. A single bin applies only on the domain printed in its record.

## Projection of a metric derivative

Use the four physical slots, their positive weights \(w=e^{-x}/t^{p-1}\) and the exact heat relations (J),(K) in the global bound. Here \(p=1,2\), \(t\) is squared vector length or unsquared plane area, and \(x=p\pi t\). In the primal metric use \(\sigma=+1\) and in the dual use \(\sigma=-1\). A charge determines a rank-\(p\) orthogonal projector \(P\) in the common physical space. For a real unit vector \(e\) set \(m=e^tPe\).

Deform the primal metric in an orthonormal frame by \(\exp[u(ee^t-I/5)]\), and the dual by its inverse. The compression determinant on the charge subspace is
\[
 Q(u)/Q(0)=e^{-p\sigma u/5}[1+m(e^{\sigma u}-1)].
\]
This follows by the determinant lemma on that subspace. Consequently the dilation operator \(D_p f=x(f'-f)-(p-1)f\) is the logarithmic derivative of the entire weighted summand, divided by \(w\). The \(k\)-th metric derivative, divided by \(w\), is a polynomial in \(m\) of degree at most \(k\). Its top coefficient is
\[
          \sigma^k\,\prod_{j=0}^{k-1}(D_p/p-j)f .
\]
Indeed the dependence on \(m\) is the scalar dilation \((1+m(e^{\sigma u}-1))^{D_p/p}\). Only its degree-\(k\) term can contribute to \(m^ku^k\), with \((e^{\sigma u}-1)^k=(\sigma u)^k+O(u^{k+1})\). The independent scalar dilation from \(e^{-\sigma u/5}\) has constant term one. Local normal convergence of the exponentially weighted lattice sums justifies these finite-order differentiations, uniformly in real \(e\).

For each \(p\) let \(Z_{k,p}(m)\) be the monic degree-\(k\) polynomial orthogonal to degrees below \(k\) for the beta distribution with parameters \(p/2,(5-p)/2\). Its moments satisfy \(b_0=1,\ b_{j+1}=b_j(p+2j)/(5+2j)\), so its coefficients are rational. Project the function of \(e\) on the unit four-sphere onto spherical harmonics of degree \(2k\). Lower powers of \(e^tPe\) have zero projection. The projection of \((e^tPe)^k\) equals \(Z_{k,p}(e^tPe)\). To check this description, the subgroup preserving the two orthogonal subspaces preserves the spherical projection. A subgroup-invariant polynomial of degree at most \(2k\) is a polynomial in the two squared component lengths and hence, on the sphere, in \(m\). This follows by transitivity on the two component spheres and evaluating the polynomial on a pair of coordinate axes with independent sign changes. The degree-\(2k\) part is the remainder after subtracting lower spherical degrees. Its top coefficient in \(m\) is one. The distribution of \(m\) under the sphere measure follows by normalizing a standard five-component Gaussian and taking the ratio of the two independent sums of squares. The projection is orthogonal to every lower invariant degree, which determines the stated beta polynomial. Equivalently, the decomposition of polynomial restrictions into spherical harmonics follows by repeatedly subtracting multiples of squared radius from a homogeneous polynomial to make its Laplacian zero.

All heat identities have constant right-hand sides on moduli space. For every \(k\ge1\), every unit \(e\), and either heat identity, their projected derivatives therefore give
\[
 \sum_{s}\sum_{\text{charges}} w\,
 Z_{k,p}(m)\,\sigma^k\prod_{j=0}^{k-1}(D_p/p-j)f_s(x)=0 .
\]
The two slots of exterior degree two and the two vector correction terms of (K) enter with their physical kernels. The implementation rescales the identity with a common rational scalar \((j_0+k+1)^{-k}\), where \(j_0\) is the heat polynomial degree. The same scalar is used across all four slots. [Heat identities](global_bound.md) · [Kernel algebra](polar_heat.py)

## From these identities to a lower bound

Choose either side and mark a shortest vector \(u\) on that side, of squared length \(q\). Set \(e=u/\sqrt q\). Either orientation can occur. Restrict \(q\) to a closed interval \([l,h]\), and write \(r_0\) for a lower bound on the opposite squared systole. On the global comparison sublevel both minimum areas have the floors in the axial proof. Subtract arbitrary rational multiples of the heat and polarized identities, an arbitrary multiple of the stationary first derivative in \(ee^t-I/5\), and nonnegative multiples of the three Hessian traces in the axial proof. This bounds the objective below by a scalar constant and the four residual sums. Read all proposed multipliers as exact decimal rationals. Each residual, after division by its positive weight, is a polynomial in \(m\) with coefficients that are ordinary polynomials and scaled incomplete-gamma kernels in \(x\). [Axial derivatives and traces](axis_derivation.md)

For an opposite vector of squared length \(t\), its possible projections are exactly restricted to \(m=j^2/(qt)\), with \(j\) a nonnegative integer. This is the absolute integral pairing with \(u\). For a nonparallel marked-side vector of squared length \(t\), the area bound gives \(m\le1-A_{\min}^2/(qt)\). Also each vector obtained by adding or subtracting \(i u\) has squared length at least \(q\), so
\[
        m\le\frac{(t+(i^2-1)q)^2}{4i^2qt},\qquad i=1,2,3,4 .
\]
The right side is convex in \(t/q\) since it is a positive multiple of \(t/q+2(i^2-1)+(i^2-1)^2q/t\). The first three positive multiples of \(u\) are removed and evaluated explicitly. Any remaining parallel vector has squared length at least \(16q\).

For a marked-side plane of area \(t\), either \(m=1\), or wedging its integral bivector with \(u\) gives \(qt^2(1-m)\ge A_{\min,*}^2\) by complementary volume. This test uses real span; integral membership of \(u\) in the plane sublattice is immaterial here. For an opposite plane, contraction with \(u\) gives an opposite integral vector. Thus \(m=0\) or \(m\ge r_0/(qt^2)\). These choices include every imprimitive charge with the same index weight as in the physical sum.

In each finite radial interval the verifier encloses the coefficients of \(m^a\) by translating the radial polynomial to the midpoint, and bounding the scaled kernels at both endpoints. Quantized projection indices are enumerated through the outward upper integer bound. For \(m\in[v,w]\subseteq[0,1]\), the degree-\(d\) Bernstein coefficient of the monomial \(m^a\) at index \(i\) is
\[
 \sum_{j=\max(0,a-d+i)}^{\min(a,i)}
 \frac{\binom ij\binom{d-i}{a-j}}{\binom da}\,w^j v^{a-j}.
\]
This follows by elevating the degree and expanding the products of endpoint values. All summands are nonnegative, so the lower endpoint of each radial coefficient suffices. With \(d\le7\), a relative error allowance \(2^{-44}\) times the absolute dot-product sum covers the rounded rational coefficients, at most seven factors, eight positive summands in each coefficient and eight signed terms in the outer sum. The extra absolute allowance \(2^{-800}\) covers underflow. Only strictly positive Bernstein lower bounds close cells. On the infinite tail the computation instead uses exact rational angular subintervals covering all of \([0,1]\), Arb radial translation and nonnegative coefficients of every positive power of \(x-T\). The translated constant pays for all negative scaled kernels at \(T\), since those kernels decrease. The bare scalar offset plus the three removed residuals is then bounded with Arb on closed \(q\) subintervals. [Verifier](polar_proof.py)

## Joint radial and angular sign tests

To check each new witness, fix a radial interval \(x\in[l,h]\) and a covering angular interval \(m\in[a,b]\). For each power \(m^j\), the coefficient has the form \(P_j(x)+\sum_b c_{jb}S_b(x)\) where \(P_j\) is an ordinary polynomial. Affinely transform \(x\) to \(t\in[0,1]\). If \(P_j(l+(h-l)t)=\sum_v p_vt^v\), then its Bernstein control \(i\) in elevated degree \(d\) is \(\sum_{v\le i} {\binom{i}{v}}p_v/\binom{d}{v}\). The monomial identity follows by taking the \(v\)-th factorial moment of a binomial random variable of parameters \(d,t\).

The integral representation \(S_b(x)=\int_0^\infty(1+y)^{b-1}e^{-xy}\,dy\) gives \(0<S_b''(x)\le S_b''(l)\). For the chord interpolant of \(S_b\) on \([l,h]\) its error above the curve is between zero and \((h-l)^2S_b''(l)/8\), by the linear-interpolation remainder. Here \(S_b''=S_{b+2}-2S_{b+1}+S_b\). The recurrence \(S_{b+1}=(1+bS_b)/x\) computes this upper bound. Replace \(c_{jb}S_b\) by its chord minus \(\max(c_{jb},0)(h-l)^2S_b''(l)/8\). The result is a lower polynomial in \(x\) for that coefficient. Multiplication by nonnegative \(m^j\) and summation preserves the bound. Apply the two Bernstein transforms and require strict positivity at all tensor controls. The checked coefficient arithmetic uses Arb. Split radial or angular intervals when needed. Infinite tails use the angular controls on the whole unit interval and translation of the radial polynomials at \(T\). This treats the continuous projection variable, even where its admissible interval varies with \(x\). Each box uses an outer angular interval over its whole radial width. [Directed verifier](polar_cells.py)

A second verifier starts by taking the complete angular Bernstein ordinate \(g_i(x)\) of the residual. It evaluates both radial ends with upper incomplete gamma functions. It bounds \(|g_i''|\) by adding the absolute centered polynomial coefficients of its second derivative on \([-1,1]\) and \(\sum_b |c_b|S_b''(l)\) for the combined kernel coefficients. Therefore
\[
 g_i(x)\ge \min(g_i(l),g_i(h))-\tfrac18(h-l)^2\sup|g_i''|.
\]
It uses its own radial endpoints, angular-moment formula, projection ranges, tail thresholds, and subdivision of the marked-value sum. The direct gamma evaluations also check the kernel recurrence used by the first verifier. [Chord replay](check_polar_survey.py)

## Unrestricted comparison

At any additional global minimizer the two squared systoles are each below \(1.414125\). Both exceed \(37/32\) for the third weight and \(75/64\) for Wilson. Consider the two closed squares with these endpoints. Each witness permits its marked shortest vector to come from *either* side subject to its specified interval, with an independent lower floor on the other side. The proof of the projection inequalities uses only that the mark is shortest in its own lattice. Divide both square axes at every witness interval endpoint and opposite floor internal to the square. Check containment, including the boundaries, in a verified rectangle. If the minimizer is its proposed D orbit, the center-value enclosures already exceed the claimed lower endpoints. [Upper cutoff](opposite_trace.md) · [Lower cutoffs](global_systoles.md) · [Center certificates](hessians.md)

For the third weight, 33 witnesses cover 289 closed systole rectangles. For Wilson, 31 cover 256. In the uppermost square it suffices to mark the dual shortest direction, since both coordinates belong to that interval. The absence of a primal top-bin witness leaves no hole. In the final Wilson witness both scalar, even degree-12 heat coefficients are exactly zero. Nonzero fitted values of opposite signs at that even degree fail the half-line check. The checked replacement sets both to zero and verifies every finite and infinite bound afresh. The two independently replayed smallest lower endpoints are 68.28506227433472 and 26.035038978181014. Thus the unrestricted global minima obey
\[
 68.2850622743<\min_H\widehat E_3(H)<68.831070127,\qquad
 26.0350389781<\min_H\mathcal E_{(1,0)}(H)<26.231529092 .
\]
The upper values come from evaluating the proposed orbits. [Third-weight census](data/polar_verified_E3.json) · [Wilson census](data/polar_verified_Wilson.json)

Fourteen further witnesses use a target strictly above the corresponding D value. Below the new common threshold, eight third-weight witnesses cover 24 closed rectangles and six Wilson witnesses cover 15. The independently re-evaluated marked sums have minima 68.83118591233801 and 26.23204424011764 across the respective covers. The rectangles cover every additional minimizer with at least one squared systole at most \(39/32\), including that boundary. The proposed D lattices themselves have smaller squared systole \(4^{1/5}>39/32\). Therefore both squared systoles exceed **39/32** at any unrestricted global minimum of either objective. [Third-weight floor](data/polar_floor_E3.json) · [Wilson floor](data/polar_floor_Wilson.json)
