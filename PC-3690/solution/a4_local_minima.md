# All-height third-weight test on a shortest A₄ section

If ten shortest lines in the primal or reciprocal lattice form the roots of a scaled A₄, an ambient local minimum of the third-weight function belongs to a D orbit. The four components of the complementary shear and the scale of the section are unrestricted.

Put \(J=\{n\in\mathbb Z^5:\sum n_i=0\}\) and let the metric of its span be \(aI\) with \(a=q/2\), where \(q\) is the shortest squared length on the marked side. Rounding the largest fractional parts up gives covering radius squared at most \(5q/8\), so the section is saturated. The complementary basis vector has the form \((\sqrt a\,z,h)\) in the horizontal and vertical spaces, with \(z\in\mathbf1^\perp/J\), \(h=1/(\sqrt5\,a^2)\), and \(h^2=16/(5q^4)\). Moving \(z\) horizontally preserves the determinant. At an additional ambient minimum both squared systoles exceed \(73/64\) and are below 1.4523. The vertical reciprocal vector gives \(5q^4/16>73/64\), so \(q>1.38\). [Saturation and coordinates](a4_shortest_section.md) · [All-height bounds](local_density.md)

Let \(t_i\in[0,1)\) be the fractional parts of \(z_i\), taken in increasing order by coordinate permutations. The sum \(n=\sum t_i\) is integral. At sum zero all phases are equal. Negating the complementary vector takes any sum three or four to a sum at most two, since the new sum is the number of nonzero phases minus the old sum. Thus it suffices to consider \(n=1,2\). At every candidate,
\[
 h^2 + a\left(\sum_{j\le5-n} t_j^2 + \sum_{j>5-n}(1-t_j)^2\right)\ge q,\qquad
 \frac{8}{5q} + h^{-2}\min(t_i,1-t_i)^2>73/64 \quad(1\le i\le5).
\]
The first test uses one explicit translate of the complementary vector in \(J\). The second extends each of the five coordinate functionals by its best fifth integer component. [Coordinate functionals](a4_shortest_section.md)

## Fourier coefficients and their derivatives

Use rank \(p=3\) for the marked metric \(H\), and rank \(p=2\) for the marked metric \(H^{-1}\). In the rank-four section expansion put \(k=p-1,\ d=4-k\), and represent a dual frequency by \(m=u-\bar u\mathbf1\), \(u\in\mathbb Z^5/\mathbb Z\mathbf1\). Put \(r=|m|\), \(c=\gcd_i(u_i-u_5)\), and \(T=J\cap m^\perp\). Formula (1) of the four-coordinate derivation applies with its prefactor 4 replaced by \(2/\sqrt5\). Indeed the projected horizontal covolume is \(a^{d/2}\sqrt5/\operatorname{vol}(D)\) for a saturated horizontal intersection \(D\). The same Poisson transform and divisor cancellation give the coefficient of \(e^{2\pi i u\cdot z}\),
\[
 C_u=\frac{2\pi^{5/2}}{\sqrt5\,\Gamma(5/2)\zeta(5)}
 a^{-(5k+d)/2}\left(\frac{r}{\sqrt a\,h}\right)^{p/2}
 K_{p/2}\!\left(\frac{2\pi h}{\sqrt a}r\right)
 \left(\sum_{e\mid c}e^{-p}\right)
 \sum_{\substack{D\subset T\ {\rm primitive}\\\operatorname{rank} D=k}}
                \operatorname{vol}(D)^{-4}.
\]
The arithmetic factor is positive and invariant under permutations and negation. The ternary sum converges absolutely. For rank two it is the primitive line sum for the adjugate of the ternary Gram. [Poisson derivation](d4_local_minima.md) · [A₄ coefficients](a4_local_fourier.py)

For indices \(i,j\), put \(D_{ij}=\partial_{t_i}-\partial_{t_j}\) on real lifts of the zero-sum shifts. Pair a frequency \(u\) with its coordinate transposition \(u'\), writing \(b=u_i-u_j>0\) in the chosen representative. The derivative of their two cosine terms is the difference of two sines. If \(C_0\) denotes the coefficient of one shortest *nonzero* frequency (radius \(r_0=\sqrt{4/5}\)), the identity is
\[
 D_{ij}\widehat E_3=-4\pi C_0\sin(\pi(t_i-t_j))R_{ij},\qquad
 R_{ij}=\sum_{u_i>u_j}\frac{C_u}{C_0} b\cos\big(\pi(u+u')\cdot t\big)
       \sum_{v=1-b,3-b,\ldots,b-1}\cos\big(\pi v(t_i-t_j)\big).
\]
Representatives of the two permuted frequencies must use the same additive constant. The inner sum extends the sine ratio continuously to all boundaries. Terms from opposite frequencies are included in the sum. At tied phases \(D_{ij}^2\widehat E_3=-8\pi^2 C_0R_{ij}\). At different phases in the half-open unit interval the sine is nonzero. Consequently \(R_{ij}<0\) forces a tie at a stationary point, and \(R_{ij}>0\) excludes an ambient minimum whether the phases tie or differ. These conclusions use derivatives on the whole shift torus, also at a boundary of the ordered chamber.

If four phases are equal, their permutations extend to integral isometries of the full lattice. Indeed they preserve \(J\) and change \(z\) by an element of \(J\). Their physical representation is the standard three-dimensional real representation of \(S_4\) plus two trivial factors. Its invariant symmetric forms therefore have dimension \(1+3=4\), including the scale. Multiplication of an orientation-reversing matrix by \(-I\) preserves its action on forms. Such a point lies in a catalogue fixed locus of determinant-one dimension at most three, covered by the all-height critical census. This also handles the constant zero shift. [Critical-point census](critical_three.md)

## Finite certificate

For each permutation class through \(r=5\), integer kernel bases give its content and its ternary mass. One calculation uses the directed ternary theta method. The second uses simple roots for \(J\), two successive one-dimensional Poisson formulas for the ternary line sum, and a geometric bound on the omitted terms. The two lists contain 155 classes and 6,750 frequencies. With \(b_*=2\pi/(\sqrt5 (q_1/2)^{5/2})\) for a scale bin with upper endpoint \(q_1\), the ratio of the radial factors in \(C_u/C_0\) is at most
\[
 (r/r_0)^{(p-1)/2}(1+1/(b_*r))e^{-b_*(r-r_0)} .
\]
This follows by bounding \(K_{p/2}\) between orders \(1/2,3/2\) at the *same* scale before maximizing. Packing in the ternary normal lattice bounds the mass by \(32/\ell^4\) with \(\ell=\sqrt2\) on lines or \(\sqrt3\) on plane normals by Gauss reduction. The divisor sum is below two. A divided trigonometric term costs at most \((u_i-u_j)^2\le2r^2\). Up to radius \(R\), the four integer differences from the fifth entry each have magnitude at most \(\sqrt2R\). Bounding each shell \(j<r\le j+1\) by the corresponding fourth-degree count and using the last exponential at \(j\) gives ratio at most \(((j+2)/(j+1))^7e^{-b_*}<1\) for \(j\ge5\). The second check enumerates squared differences explicitly through radius eleven and then uses the four-dimensional packing count \((1+2R/r_0)^4\). These estimates bound both derivatives and the divided limit. [Coefficient and gradient checks](check_a4_local_fourier.py) · [Outer and integer angular bounds](a4_local_cover.py)

The first cover uses 20 scale bins of width \(1/256\), both integer sums and both orientations. It combines the product of the two cosines using the paired \(v,-v\) terms, subtracts an integral median of the five angular coefficients and multiplies the sign by \((-1)^{n\,\mathrm{median}}\). All finite terms beyond \(5r^2=20\) are charged at absolute size. Length tests, integer-sum contraction and permutation ordering enclose continuous intervals. If a divided derivative forces two sorted phases to tie, every intervening phase ties as well. The calculation visits 10,775 boxes or constrained descendants, with zero open inputs. A second cover fixes each of the 16 compositions of five as the ordered multiplicities of the *distinct* phases, uses 15 scale bins of width \(1/200\), and retains each product of cosines separately through \(5r^2=24\). It visits 25,094 nodes in 960 cases with zero open inputs. Strict signs apply to the interior of each multiplicity case; every lower multiplicity boundary is also included as its own case. Both programs bound each coefficient with Arb and evaluate their final range tests by scaled integers with checked headroom. The six full five-dimensional theta-gradient comparisons have maximum absolute discrepancy below \(1.74\times10^{-9}\). The two interval covers, including the omitted terms, establish the assertion. [Alternative cover](check_a4_local_chamber.py) · [Joined counts](data/a4_local_shears/joined.json) · [Checks of the two domains and sine identity](audit_a4_local.py)
