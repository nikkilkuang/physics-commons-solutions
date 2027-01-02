# Global comparisons on the four-shear fibres of a scaled D₄ section

Let \(L\) be the lattice of the metric \(H\) or of its inverse. Suppose five successively shortest independent vectors of \(L\) generate an index-two sublattice and the nonzero glue class uses four of them. A global minimizer of the third weight with this property must be the \(D_5^*\) orbit. For the Wilson coefficient it must be the \(D_5\) orbit. This restriction permits arbitrary shear of the fifth vector. A full-dimensional neighborhood of the same section family also excludes any additional global minimizer, with transverse log distance at most \(1/18\) as specified below.

## The integral section and the domain of the test

Choose \(v_j\) of least squared length \(a_j\) outside the real span of the first \(j-1\) choices. The five squared lengths are ordered. The successive-length bound gives \(\prod_j a_j\le8\). Hadamard's determinant inequality bounds the square of the frame index by this product, since \(L\) has covolume one. Thus the index is one or two. In the latter case the glue class has a representative \(\tfrac12\sum_{i\in I}v_i\) for a nonempty set \(I\). Every signed half-sum on \(I\) also belongs to \(L\) and lies outside the preceding span at \(j=\max I\). Its squared length is at least \(a_j\). Averaging over the signs gives \(4a_j\le\sum_{i\in I}a_i\le |I|a_j\). In the case \(|I|=4\), all four squared lengths equal the same \(a\) and every signed half-sum has that squared length. Multiplication by the sign character \(s_i s_k\) and averaging shows \(v_i\cdot v_k=0\) for distinct indices in the support. Ties in the successive minima cause no change in these inequalities. [Successive-length bound](successive.md)

In units of these four orthogonal coordinates the saturated section is
\[
 J=\mathbb Z^4+\mathbb Z(1,1,1,1)/2.
\]
Indeed the two frame cosets exhaust \(L\), and in the four-coordinate span their coefficient of the remaining frame vector must vanish. The complementary frame vector generates the quotient by the section. The linear map with two diagonal blocks \(\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)\) multiplies lengths by \(\sqrt2\) and maps \(J\) onto the integer vectors with even coordinate sum, by inclusion and covolume two. The physical section has covolume \(a^2/2\). Unimodularity makes the squared height of its complementary vector \(4/a^4\). Its horizontal shift \(x\) varies modulo \(J\). With \(B\) equal to the identity except that its fourth column is \((1/2,1/2,1/2,1/2,0)^t\), set \(N_x=I+\sum_{i=1}^4 x_i e_i e_5^t\). The Gram matrix in a lattice basis is
\[
 G(a,x)=B^tN_x^t\operatorname{diag}(a,a,a,a,4/a^4)N_x B.
\]
The complementary primitive dual vector has squared length \(a^4/4\). At a global minimum both squared systoles exceed \(39/32\). In particular \(a>1\), and \(a^4(39/32)<8\) gives \(a<2\). The computation uses the whole closed scale interval \([1,2]\). [Unrestricted systole floor](polarized.md)

Translate the shift to a nearest section lattice point, choosing either representative on a tie. Sign changes and permutations of the first four coordinates preserve \(J\). Comparisons with the unit translates and with the all-half translate then imply
\[
 0\le x_1\le x_2\le x_3\le x_4\le 1/2,\qquad \sum_i x_i\le1 .
\]
All transformed matrices represent the original lattice. These necessary domain conditions suffice. All integer basis changes of determinant minus one can be negated in rank five.

## A lower support depending only on the two ordinary matrices

At squared vector lengths at least one, the four split kernels for each objective are positive, decreasing and convex as functions of squared vector length or **unsquared** plane area. The vector assertion for the single signed kernel follows by bounding \(J_{j+3/2}/J_{j+1}\) for \(j=0,1,2\), as in the real-chart comparison. Each plane kernel is a positive multiple of \(J_m(2\pi u)/u\) with \(u\) its area. Differentiating under its Laplace integral proves alternating derivatives there for all \(u>0\). [Split identity](solution.md) · [Vector positivity](higher_comparisons.md)

For columns \(v,w\) spanning a plane put \(Z=vw^t-wv^t\) and let \(Q_K\) be their squared area in a positive reference metric \(K\). Compress a second metric \(M\) and \(K\) to these same two columns. The geometric mean of the generalized eigenvalues is at most their arithmetic mean. In full coordinates the resulting upper bound is
\[
 \sqrt{Q_M}\ \le\ \frac{\operatorname{tr}(ZKZ^t M)}{2\sqrt{Q_K}} .
\]
In fact \(ZKZ^t\) is the two-column matrix times the adjugate of the compressed \(K\) times its transpose. This bound is invariant under scalar rescaling of \(K\). Write \(f(q)\) for the plane kernel in the **squared** area variable. A tangent to the kernel in the unsquared variable at \(\sqrt{q_0}\) has intercept \(f(q_0)+2q_0 b\) and decreasing slope of magnitude \(2\sqrt{q_0} b\), with \(b=-f'(q_0)>0\). Substituting the area upper bound gives the ordinary-matrix lower support with intercept above and matrix coefficient \(b\sqrt{q_0/Q_K}\,ZKZ^t\). The vector analogue has intercept \(f(q_0)+q_0 b\) and coefficient \(bvv^t\). Any positive area tangent point and any vector tangent point \(q_0\ge1\) can be used. These choices and \(K\) need not equal the metric in the box.

Sum over finite subsets of unoriented nonzero vectors and decomposable integer Plücker vectors on both sides. Include plane weight \(\sigma_1(\gcd Z)\) for the multiplicity of binary sublattices. The remaining energy summands are nonnegative on the stated vector-length domain. Thus each objective in each orientation is bounded below by \(C-\operatorname{tr}(T_+G)-\operatorname{tr}(T_-G^{-1})\) with two positive semidefinite matrix coefficients in integral Gram coordinates. Rounding a positive scalar slope upward before multiplying by its positive semidefinite matrix preserves this bound; each intercept is rounded down. [Coefficient construction](area_affine.py)

In physical coordinates each subtracted trace sum is convex in \(x\) at fixed \(a\): it is a sum of squares of affine functions of \(x\), because both \(N_x\) and \(N_x^{-t}\) are affine in \(x\). At fixed \(x\) it is a linear combination of \(a,4/a^4,1/a,a^4/4\) with nonnegative coefficients, hence convex in \(a>0\). Its maximum on a rectangle is attained at one of the 32 vertices, by applying the two convexity assertions successively. The same argument holds for the sum of the two relative traces against a proposed D center. If those traces sum to \(10+h\), squared geodesic distance is at most \(h\) because \(y^2\le e^y+e^{-y}-2\) on every log generalized eigenvalue.

## Finite covers and crossing to a deformed section

For the pointwise comparison, suppose an objective is at most the value at its proposed orbit. Both squared systoles then exceed one by the stability of the comparison sublevel. The pointwise tree shows for each such point either a strict lower bound above that value, or squared distance less than \((51/256)^2\) to an integrally identified D center. In that ball both energies increase strictly on all rays from the center. The certified center orderings yield the pointwise comparison, with equality possible only for the proposed orbit. This holds on the entire displayed scale interval, including shears with no imposed stabilizer. [Sublevel stability](stability.md) · [Radial comparison](radial_tensor.md) · [Center orderings](hessians.md)

Allow a positive physical rank-four block \(A\) in place of \(aI_4\), with \(\det A=a^4\), and keep the scale and shear arbitrary in the family. Its block distance to the central section is \(\|\log(A/a)\|_F\). The exactly same common-shear distance is obtained for the two determinant-one Grams by congruence, and for their inverses by isometry. Suppose a global minimizer distinct from its proposed orbit has this distance at most \(1/18\) with \(1\le a\le2\). Follow the geodesic to the central endpoint with the same shear; a change of integral coordinates used to reduce that endpoint preserves all comparisons. The global length and area floors and the eigenvalue variation bound along this path imply, throughout,
\[
 q > (39/32)e^{-\sqrt{4/5}/18}>1.15966>37/32,\qquad
 A_{\min}>(151/128)e^{-\sqrt{6/5}/36}>1.14433>73/64 .
\]
Both inequalities concern both orientations and \(A_{\min}\) is an unsquared area. Until a first crossing of 68.94 (third weight) or 26.27 (Wilson), the reviewed unit-speed Hessian bounds are 56.001 and 18.001, respectively. With zero initial derivative, double integration bounds the endpoint or any first crossing by
\[
 68.831070127+56.001/(2\cdot18^2)<68.91750,\qquad
 26.231529092+18.001/(2\cdot18^2)<26.25931 .
\]
This precludes either first crossing and gives the same bound at the central point. Its lengths exceed one, so the strengthened tree there applies. Every eligible central point either has the relevant energy greater than 68.919 or 26.260 respectively, or is within distance \(1/2\) of a D center. The first alternative contradicts the endpoint estimate. In the second, the starting global minimizer lies within \(1/18+1/2<9/16\) of a D center, which also excludes an additional global minimizer. The stronger thresholds are tested only when the central lengths satisfy the hypothesis on the kernels. [Curvature and geodesics](shear_displacement.md) · [D annuli](geodesic_annuli.md)

Each tree splits the longest coordinate after weighting the scale width by \(9/4\). All bounds start at dyadic endpoints. Two separate sets of sixteen depth-four subtrees exhaust the initial scale and four-shear box. Order and sum leaves are discarded only for strict violation, leaving ties in the cover. Every D mark comes with an integral unimodular basis change checked against the exact root Gram. The alternative program traverses both children of every internal node and checks the initial recorded corner inequalities with rational arithmetic. For every strict energy leaf it also builds fresh supports, with Plücker-coordinate enumeration in place of Gauss bases, a different positive proxy matrix and a fresh table computed directly by Arb incomplete gamma functions. It evaluates the resulting rational inequalities on the whole original rectangle or on a complete subdivision. Thus the second set of strict tests can stand on its own. Its largest further depth is recorded per prefix. [Trees](four_section_torus.py) · [Second verifier](check_four_torus.py) · [Census and endpoint arithmetic](four_section_census.py)

| Cover | Order and sum leaves | Strict energy leaves | D leaves | Separately enclosed energy boxes |
|---|---:|---:|---:|---:|
| Pointwise | 864 | 1,754 | 52 | 1,946 |
| Strengthened | 1,026 | 1,629 | 88 | 1,838 |

The weakest alternate lower endpoints across both orientations exceed 68.8311272 and 26.2317086 in the first row, and 68.9195966 and 26.2635526 in the second. Index-one frames and index-two frames supported on all five coordinates still occur in the unrestricted candidate problem. [Exact rational endpoints and counts](data/four_section_census.json)
