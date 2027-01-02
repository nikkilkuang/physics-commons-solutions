# Unrestricted lower bounds from a marked shortest line

Let \(F\) be the third-weight function or the Wilson coefficient in (2.12). Properness gives a global minimizer. For any minimizing orbit other than the proposed one, mark a shortest vector \(u\) on the side having the smaller squared systole \(q\). Either side may be chosen in a tie. The previous comparison gives \(39/32<q<7/5\), since the product of the two squared systoles is less than \(49/25\). Both minimum plane areas exceed \(151/128\). These are minimizing-point hypotheses. The proposed orbits themselves have independently enclosed energies. [Properness](cusps.md) · [Squared systoles](polarized.md) · [Product bound](product_exclusion.md) · [Plane areas](least_plane.md) · [Center values](hessians.md)

## A rank-four identity in the four physical sums

Write \(L\) for the marked lattice, \(K=\operatorname{proj}_{u^\perp} L\) and \(S=L^*\cap u^\perp\). A shortest vector is primitive. Extending \(u\) to an integral basis shows that \(K\) has covolume \(1/\sqrt q\) and \(S=K^*\). For \(t>0\), put
\[
 g_{j}(x)=e^{-x}P_{j,2}(x),\quad
 P_{j,2}(x)=\sum_{h=0}^j {j\choose h}\frac{(-2x)^h}{(h+1)!},
 \qquad a_j=\frac{(-1)^j}{t^2\sqrt q}.
\]
Poisson summation for the four-dimensional Gaussian followed by the Laguerre differentiation of the scalar heat identity gives
\[
 \sum_{0\ne v\in S/\pm} g_j(\pi t |v|^2)
 -a_j \sum_{0\ne z\in K/\pm} g_j(\pi |z|^2/t)= (a_j-1)/2 . \tag{1}
\]
The notation divides by the action of sign, and includes all positive multiples. Equivalently, the Fourier transform of \(g_j(\pi t|x|^2)\) is \((-1)^jt^{-2}g_j(\pi |y|^2/t)\). The Gaussian power and polynomial recurrence are those of the original scalar identity with half-dimension two. Removing the origin on both sides gives the constant in (1). [Gaussian differentiation](global_bound.md) · [Direct comparison on three metrics](data/quotient_heat/identity_check.json)

A primitive line of \(K\) with generator \(z_0\) corresponds to a unique saturated plane of \(L\) containing \(u\), namely the inverse image of the line's real span intersected with \(L\). Its area is \(A_0=\sqrt q\,|z_0|\). The index-\(k\) sublattices of this saturated plane number \(\sigma_1(k)\), by two-dimensional Hermite normal form, and each has area \(kA_0\). With \(T\) running over all sublattices whose *real spans* contain \(u\), the second sum in (1) therefore equals
\[
 \sum_T\sum_{d\ge1}\mu(d)d\;
          g_j\!\left(\frac{\pi d^2 A(T)^2}{tq}\right).                    \tag{2}
\]
Indeed the coefficient at each \(n^2 A_0^2\) is \(\sum_{d\mid n}\sigma_1(n/d)\mu(d)d=1\). On a prime power \(p^e\) this is \(\sigma_1(p^e)-p\sigma_1(p^{e-1})=1\). Multiplication treats general \(n\). The sums converge absolutely by Gaussian decay and polynomial growth. The equality includes sublattices whose proper finite index intersection with the marked line excludes \(u\) itself.

The four physical slots use radial parameter \(x=\pi |v|^2\) on vectors and \(x=2\pi A\) on rank-two sublattices. The corresponding weights are \(e^{-x}\) and \(e^{-x}/A\). At a minimum, use the scalar, angular and first- and second-variation functionals with the sign conditions of the marked-vector comparison. Subtract each chosen multiple of (1) on its two supported slots, adding the same multiple of \((a_j-1)/2\) to the scalar term. The affected charges are exactly the opposite vectors with projection parameter zero and the marked-side planes with parameter one. For example the extra *physical* plane residual for multiplier \(c\) is
\[
   c\, a_j\sum_{d\ge1}\mu(d)d\,
          g_j\!\left(\frac{d^2 x^2}{4\pi t q}\right).
\]
The three positive multiples of the mark already detached from the original vector sum stay in the scalar term. The prescription yields a scalar-plus-residual lower functional for \(F\). The numerical fit chooses its rational coefficients, interpreted from the saved decimal strings. [Polarized comparison and signs](polarized.md) · [Coefficient proposal](quotient_heat.py) · [Directed arithmetic](quotient_heat_proof.py)

## Controlling residuals of either sign

For each radial interval and each ordinary or distinguished class, bound the physical residual from below by \(-\delta\), uniformly in the angular variables and the allowed \(q\). If \(N(x)\) bounds the number of charges with radial parameter at most \(x\), a bound for the total negative contribution is
\[
   \int_0^\infty N\!\left(\max\{h_i:\delta_i\ge y\}\right)\,dy .          \tag{3}
\]
The integrand is zero for an empty set. Apply the layer-cake formula to nonnegative per-charge losses. Every charge whose loss is at least \(y>0\) has parameter at most the largest relevant right endpoint \(h_i\). Overlapping radial projections of rectangles in \((x,q)\), and boundaries shared between adjacent rectangles, preserve the inequality.

For a rank-\(d\) Euclidean lattice of shortest length at least one, the number of nonzero vectors up to sign in a radius-\(R\) ball is at most
\[
  B_d(R)=\tfrac12\big[\min\{(1+2R)^d,(1+\lfloor 2R\rfloor)^d\}-1\big].
\]
Disjoint open balls of radius one half give the first estimate. Reduction modulo any integer strictly greater than \(2R\) is injective on the vectors in the ball, proving the second. Radii are divided by the available shortest length. Opposite vectors perpendicular to the mark lie in dimension four. For distinguished planes, division by the saturated plane area floor \(a\) gives the upper bound \(\sum_{j\le A/a}\sigma_1(j)B_4(A/(ja))\) on the number with area at most \(A\), using (2)'s bijection before divisor inversion.

For arbitrary rank-two sublattices of area at most \(A\) choose a Gauss-reduced basis with first vector \(jv\), \(v\) primitive. Its length is at most \(R_0=\sqrt{2A/\sqrt3}\). In the projection off \(v\) every nonzero vector has norm at least \(a/|v|\). The second vector's projection has length at most \(A/(j|v|)\), and at most \(j\) different lifts modulo \(jv\) can give a different sublattice. Orienting the first and projected vectors separately, with either sign giving the same count, gives the envelope
\[
 \sum_{j\le R_0/\sqrt{q_0}}
 B_5\!\left(\frac{R_0}{j\sqrt{q_0}}\right)j\,
 B_4\!\left(\frac{A}{ja}\right),                                        \tag{4}
\]
where \(q_0\) is the squared systole floor on that side. The first verification also permits the weaker bound \((1+2R_0)^5(1+2A)^4/4\). In fact \(q_0,a>1\), \(j\le R_0<2A\) on a nonempty range, and \(j(1+2A/j)^4\le(1+2A)^4\) for \(1\le j\le2A\). Count the first vectors \(jv\) together for this weaker estimate. Ties among reduced bases can overcount a sublattice. Both verifications use nonnegative counting bounds, even for the signed Möbius correction.

On a finite rectangle the primary arithmetic uses radial and angular Bernstein lower bounds for the scaled ordinary residual. On a distinguished plane it takes the \(d\le7\) terms, interpolates the additional function at the two radial and scale endpoints, and pays the upper second partial derivative times the squared width divided by eight in each variable. Bilinear interpolation as two successive linear interpolations proves this error estimate. If \(y=d^2x^2/(4\pi t q)\), an omitted term is bounded in magnitude by \(d e^{-y}\) times an absolute polynomial and the positive scale factor. On a rectangle with \(y/d^2\in[b,c]\), the sum for \(d\ge D\) is bounded by its coefficient majorant at \(D\) times \(1/(1-\rho)\), where \(\rho=(1+1/D)^{2k+1}e^{-b(2D+1)}<1\) for polynomial degree \(k\). The geometric bound follows for each positive coefficient separately. The replay uses \(d\le6\), the unscaled physical plane kernels, direct upper incomplete gamma values and a new rectangular mesh. The join symbolically checks the radial and scale second derivatives. [Primary loss calculation](quotient_heat_loss.py) · [Unscaled replay](audit_quotient_heat.py) · [Symbolic and rational join](check_quotient_heat_cover.py)

On each infinite tail the verifiers group \(x\) in unit intervals. The smooth polynomial upper envelopes used for the vector and plane counts grow by at most \((1+1/(T+1))^{10}\) per increment after the first at \(T\). A normalized polynomial of degree \(k\) costs at most \(k\) more powers of this ratio. Scaled gamma kernels \(e^xJ_b(x)=\int_0^\infty e^{-xs}(1+s)^{b-1}ds\) decrease. The primary calculation checks monotone decrease of its additional scaled marked-plane term by \(1+(2k+1)/T<T/(2\pi t q_{\max})\). The replay instead sums its physical Gaussian tail with the squared radial growth \((1+1/(T+1))^{2k}\) and ratio \(e^{-(2T+1)/(4\pi t q_{\max})}\). The recorded tail threshold for each slot must satisfy every required ratio test. Both calculations subtract the sums of all finite adverse masses and infinite tail bounds from the enclosed scalar-plus-three-multiples term. All closure tests use directed arithmetic.

## Joined result

For each objective and marked side there are 24 contiguous closed intervals in \(39/32\le q\le7/5\). The opposite side has the independent lower floor stored in the record, at most the marked interval's lower edge. The pairing of proofs uses exact equality of the coefficient vectors and of the complete parameters. Of 105 paired records, 96 are selected. Their two calculations enclose 564,238 and 369,962 finite radial or radial-scale rectangles. The first common lower value and the rightmost end of the initial chain of bounds above the relevant proposed value are as follows. The displayed lower values are rounded down.

| Function | Side of the smaller squared systole | Lower bound | Initial chain through |
|---|---|---:|---:|
| Third weight | \(H\) | 68.3100654568 | \(79/64\) |
| Third weight | \(H^{-1}\) | 68.3104957990 | \(5/4\) |
| Wilson | \(H\) | 26.0458920279 | \(5/4\) |
| Wilson | \(H^{-1}\) | 26.0442072587 | \(159/128\) |

Consequently the full-space minima in the stated renormalization obey
\[
 68.3100654568<\min_H\widehat E_3(H)<68.831070127,\qquad
 26.0442072587<\min_H\mathcal E_{(1,0)}(H)<26.231529092 .
\]
At a global minimizer both squared systoles exceed \(79/64\) for the third weight and \(159/128\) for Wilson. An additional minimizer in the first part of the corresponding chain would have value strictly above its proposed competitor. The proposed D orbit for each function itself has smaller squared systole \(4^{1/5}>159/128\). In the high-bin calculation the full interval \([11/8,177/128]\) for the reciprocal third-weight mark required (4). Its primary and replay lower endpoints both exceed 68.3133171104. [Closed join and actual witnesses](data/quotient_heat/census.json) · [Primitive-first count and required-bin record](data/quotient_heat/extra/packing_68.31_E3_1_1.375_1.3828125.json) · [Reproduction](reproduction.md)
