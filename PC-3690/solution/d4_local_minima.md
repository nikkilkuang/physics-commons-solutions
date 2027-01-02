# Four-coordinate glue at an arbitrary third-weight local minimum

Suppose five successively shortest independent vectors in the lattice of \(H\) or \(H^{-1}\) span a sublattice of index two, with the nonzero glue class supported on four frame coordinates. No such frame can occur at an ambient local minimum of \(\widehat E_3\) outside the two D orbits.

## Geometry and the shortest complementary vector

In the four glued coordinates the squared lengths are all the same \(a\), and distinct frame vectors there are orthogonal. This follows by averaging all signed half-sums of the glued vectors, each of which is at least as long as the last of the four in the successive construction. Equality holds for every sign. Its coefficient in each nonconstant sign character gives the orthogonality. Let \(J=\mathbb Z^4+\mathbb Z(1,1,1,1)/2\). Write the lattice in these axes as \((\sqrt a J,0)+\mathbb Z(\sqrt a x,h)\) with \(h=2/a^2\). The two-coset description gives the full section and makes the fifth vector a generator of the remaining quotient. The complementary primitive reciprocal vector has squared length \(a^4/4\). The product of the successive squared lengths is at most eight. With the squared systole floor on both sides, and the floor on the fifth length in particular, this gives
\[
 (4\cdot73/64)^{1/4}<a<(8\cdot64/73)^{1/4},\qquad 1.46<a<1.63 .
\]
At an additional local minimum the squared systole \(q\) on this marked side is below \(1.4534\). It must be the complementary vector's squared length. Otherwise the first frame length would be \(a\). All vectors independent of the complementary vector then have squared length at least \(a\), by the second successive minimum. [Frame and product proof](four_section_tori.md) · [Local systole bounds](local_density.md) · [Lower floor](local_height_section.md)

Translate to a nearest representative of \(x\bmod J\), which keeps a complementary vector of squared length \(q\). The orthogonal group of \(J\) is finite because it permutes its finite, spanning set of vectors of length one. Maximize the last component over this orbit. Permuting and signing the first three coordinates, and using sign changes and permutations in the full group, gives \(0\le x_1\le x_2\le x_3\le x_4\). Reflection in the unit vector \((1,1,1,-1)/2\) preserves \(J\), since twice its scalar product with any element is integral. If \(x_1+x_2+x_3>x_4\), this reflection further increases \(x_4\). Thus
\[
 x_1+x_2+x_3\le x_4,\qquad 2x_4\le q/a<1 .
\]
The second estimate tests the translate by \(-e_4\). It is independent of the complementary vector and has squared length \(q+a(1-2x_4)\ge a\). The entire calculation below uses the closed chamber up to \(x_4=1/2\).

## Nonconstant Fourier coefficients in the four shifts

Use rank \(p=3\) if the marked metric is \(H\), and \(p=2\) if it is \(H^{-1}\). In either case \(\widehat E_3\) is the renormalized sum over primitive unoriented rank-\(p\) sublattices, by complementary covolumes. Write \(k=p-1\), \(d=4-k\), \(r=|m|\), for \(0\ne m\in J^*=\{m\in\mathbb Z^4:\sum m_i\equiv0\bmod 2\}\). Let \(c\) be the content of \(m\) in \(J^*\), and \(T=J\cap m^\perp\). In the expansion with characters \(\exp(2\pi i m\cdot x)\) its coefficient is
\[
 C_m=\frac{4\pi^{5/2}}{\Gamma(5/2)\zeta(5)}a^{-(5k+d)/2}
       \left(\frac{r}{\sqrt a\,h}\right)^{p/2}
       K_{p/2}(2\pi h r/\sqrt a)\,
       \sum_{e\mid c} e^{-p}
       \sum_{\substack{D\subset T\ {\rm primitive}\\ {\rm rk}\,D=k}}
                        \operatorname{vol}(D)^{-4} . \tag{1}
\]
The inner volume uses the unscaled Euclidean section. All nonzero coefficients are positive.

To derive (1), first sum over all rank-\(p\) sublattices at real \(s>5/2\), dividing by \(\prod_{j=0}^{p-1}\zeta(2s-j)\). This denominator follows directly from triangular integral normal form in a fixed primitive sublattice. Sublattices within the section have zero nonconstant Fourier coefficients. For the other sublattices put \(e>0\) for the image index in the outer \(\mathbb Z\) and \(D\) for the saturated horizontal intersection. If the actual intersection has index \(j\) in \(D\), the last vector has \(j\) choices of its lift for each member of \(J/D\). The area weight contributes \(j^{-2s}\). Summing over all indices and their sublattices cancels \(\prod_{i=1}^{k}\zeta(2s-i)\). The remaining projected lattice is \(\sqrt a\,\mathrm{pr}_{D^\perp}J\) of covolume \(a^{d/2}/(2\operatorname{vol}D)\). Its translate has vertical height \(eh\). Its frequency giving the character \(m\) has magnitude \(r/(e\sqrt a)\), and occurs exactly when \(e\mid c\) and \(D\subset T\). Primitivity in \(T\) is equivalent here to primitivity in \(J\) because \(T\) is saturated. A Gaussian transform under the gamma integral gives the Fourier transform of \((|y|^2+H_0^2)^{-s}\) at nonzero frequency \(\xi\) as
\[
 \frac{2\pi^s}{\Gamma(s)}
       (|\xi|/H_0)^{s-d/2}K_{s-d/2}(2\pi H_0|\xi|).
\]
Including the horizontal weight \(a^{-ks}(\operatorname{vol}D)^{-2s}\) and the reciprocal of the projection covolume proves (1). For a fixed nonzero frequency the remaining \(D\)-sum converges locally uniformly at \(5/2\). For \(k=1\) it is a line sum in a ternary lattice and for \(k=2\) it is its integral plane-normal line sum. In either case the power at \(s\) is \(1-2s\), with real part below \(-3\) for \(\Re s>2\). The subtraction is spatially constant. The exponential and counting bounds below give absolute convergence after two shear derivatives. Uniqueness of Fourier coefficients on the shift torus therefore identifies these derivatives of the finite part. [Series, continuation and smooth split](solution.md) · [Ternary coefficient evaluation](d4_local_fourier.py)

## Sign of the fourth shear derivative

Set \(\theta_i=2\pi x_i\), \(r_0=\sqrt2\), and \(C_0=C_{(0,0,1,1)}\) in this paragraph. At \(0<x_4<1/2\), divide \(-\partial_{x_4}\widehat E_3\) by \(4\pi C_0\sin\theta_4>0\). For each nonnegative ordered tuple of absolute coordinates \(f\), use every distinct permutation \(g\) with \(g_4>0\). The corresponding summand is
\[
 \frac{C_f}{C_0}\,2^{\#\{j:g_j\ne0\}-1}g_4
        U_{g_4-1}(\cos\theta_4)\prod_{j<4}\cos(g_j\theta_j).
\]
Here \(U_{n-1}(\cos t)=\sin(nt)/\sin t\) with its endpoint limits. Coefficients on the sign and permutation orbit are identical by (1). The shortest shell alone gives \(2\sum_{j<4}\cos\theta_j\ge2\). For \(u,v\ge0,\ u+v\le\pi\), one has \(\cos u+\cos v\ge1+\cos(u+v)\) by the sum and difference formula. Apply it twice and use \(\sum_{j<4}\theta_j\le\pi\).

For the outer coefficients put \(b=4\pi/a^{5/2}\), \(b_*=4\pi/(1.63)^{5/2}\). From \(K_{1/2}(z)\le K_{p/2}(z)\le K_{3/2}(z)\), the coefficient ratio is bounded above by the ratio of its two arithmetic factors times
\[
        (r/r_0)^{(p-1)/2} e^{-b_*(r-r_0)}(1+1/(b_*r)).
\]
The order comparison follows from the positive \(\cosh(\nu t)\) integral. The half-integral formulas follow from the Gaussian integral and the Bessel recurrence. The reciprocal bound using the adverse endpoints gives the lower enclosure in the primary check. For any frequency the volume sum in (1) is at most \(32/\ell^4\), with \(\ell=1\) on lines and \(\ell=\sqrt3/2\) on plane normals. The latter is the Gauss area bound using the unit minimum of \(J\). Indeed the unoriented count is at most \(((1+2t/\ell)^3-1)/2\) by disjoint packing in the ternary lattice, and integration against \(4t^{-5}\) from \(\ell\) gives the bound. The divisor sum is less than two.

In the shell \(n<r\le n+1\), its contribution after division by \(\sin\theta_4\) is bounded in absolute value by the maximal coefficient estimate times \((n+1)^2(2n+3)^4/2\), using \(|\sin(ht)|\le h|\sin t|\) and pairing opposite frequencies. Bounding the exponential using \(r\ge n\) gives successive upper envelopes in ratio at most \(e^{-b_*}((n+2)/(n+1))^7\). For \(n\ge7\) this is less than one. Thus the outer sums for ranks two and three cost less than 0.03942 and 0.10493, respectively. Through \(r=7\) the actual arithmetic factors are computed on the 52 signed-permutation representatives by an integral kernel basis and the directed ternary theta split. The primary traversal retains the signed angular contributions at \(r^2=2,4,6\), pays the absolute loss of every other term, and bisects \([0,\pi]^4\) with the chamber inequalities. In each interval it evaluates \(U_{h-1}\) as the sum of \(\cos(jt)\) for \(j=1-h,3-h,\ldots,h-1\). All surviving terminal lower bounds exceed 0.01357 and 0.01541, respectively. [Tree and tail proof](d4_local_certificate.py) · [Tree counts and interval bounds](data/d4_local_shears/derivative_6.json)

A second calculation recovers \(T\) by unimodular column Bézout operations and enumerates its primitive lines, or the primitive lines of its adjugate Gram matrix, through radius 36. For either ternary sum beyond \(R\) the packing integral gives at most \(4/(\ell R^3)+12/(\ell^2R^2)+16/(\ell^3R)\). It bounds Bessel values with Arb at the endpoints of twelve scale bins, and counts the individual integer frequencies with \(7<r\le16\) before taking its geometric tail. It enumerates the 4,200 ordered phase cells of side \(\pi/24\) allowed by the necessary lower-corner chamber inequalities. Signed terms through squared shell six use \(T_2(z)=2z^2-1\) and \(U_1(z)=2z\), with outward integer rounding at denominator \(2^{22}\). Its strict normalized bounds are 0.40513 and 0.71251. Six comparisons of the absolute gradient in (1) with the full five-dimensional theta implementation, across both orientations and three scales, agree to \(8.74\cdot10^{-8}\) with Fourier radius seven. These comparisons check the normalization separately from both sign proofs. [Direct sums and integer grid](check_d4_local.py) · [Direct certificate](data/d4_local_shears/check_36_24_12.json) · [Gradient comparisons](data/d4_local_shears/ewald_gradients.json)

The strict derivative contradicts stationarity throughout \(0<x_4<1/2\). At \(x_4=0\) all four shifts vanish, and (1) gives a strictly negative fourth-coordinate second derivative by summing \(-(2\pi m_4)^2 C_m\). This excludes an ambient local minimum there as well. The strict upper endpoint \(2x_4<1\) was established from the successive-minimum condition. This proves the stated exclusion, including for a degenerate hypothetical minimum.
