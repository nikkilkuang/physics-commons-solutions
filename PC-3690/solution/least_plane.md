# The shortest primitive planes at an ambient minimum

Let \(A\) be the smallest covolume of a rank-two sublattice in either of the two unimodular metrics \(H,H^{-1}\). The minimum is attained on a saturated sublattice. At any global minimizer of either objective,
\[
                               A>151/128 .
\]
At **every ambient local minimum of the third-weight series**, \(A>1\). Every nonzero proper primitive sublattice then has covolume greater than one, so the lattice is strictly stable. Ranks one and four follow from the previously proved two squared-systole floors, and ranks two and three from the area inequality and unimodular duality. Neither assertion requires the stabilizer of the lattice to be nontrivial. [Systole and local height](local_energies.md) · [Global-minimizer systoles](polarized.md)

## Projection onto a minimal binary section

Mark a plane attaining \(A\), in a metric of orientation \(o\) (zero for the form, one for its inverse). Write \(B\) for its saturated binary lattice and \(C\) for its orthogonal integer annihilator in the other lattice. Both have covolume \(A\), by the complementary minor identity. Orthogonal projection of the marked-side lattice onto the ternary space equals \(C^*\), and projection of the other lattice onto the binary space equals \(B^*\). This follows by extending a basis of the primitive sublattice to an integral basis, or by taking the integer dual of the projected group. Let \(q\) be a common lower bound on both squared systoles. A binary sublattice of either side has area at least \(\sqrt3 q/2\), by binary Gauss reduction.

Let \(P\) denote orthogonal projection onto the marked real binary plane in a common physical Euclidean frame. For a charge span of rank \(p=1,2\), take the eigenvalues of the compression of its orthogonal projector to the binary space. Denote their sum by \(m\) and product by \(n\). In rank one the product is zero. In rank two these eigenvalues \(\lambda_1,\lambda_2\) are the squared cosines of the principal angles. Write \(t\) for squared length in rank one and area in rank two. The following bounds apply for every shear for which the marked plane realizes the joint minimum and both squared systoles exceed the stated floor.

| Charge | Projection rank outside its pure lattice | Allowed projection parameters |
|---|---:|---|
| Marked-side vector | 1 | \(0\le m\le 1-1/t\) |
| Other-side vector | 1 | \(q/(A^2t)\le m\le1\) |
| Marked-side plane | 1 | \(m=2-u,\ n=1-u,\ q/t^2\le u\le1\) |
| Other-side plane | 1 | \(m=u,\ n=0,\ q^2/(A^2t^2)\le u\le1\) |
| Marked-side plane | 2 | \((1-\lambda_1)(1-\lambda_2)=r^2,\ r\ge\sqrt q/(At)\) |
| Other-side plane | 2 | \(\lambda_1\lambda_2=r^2,\ r=j/(At)\) for an integer \(j\ge1\) |

A nonzero vector projected to the ternary quotient has norm at least one. Wedging any lift with a basis of \(B\) gives a three-vector of norm \(A\) times that projected norm. The opposite rank-two lattice has area floor \(A\), also for multiples. A nonzero projection in \(B^*\) has norm at least \(\sqrt q/A\) by the two-dimensional Hodge identity. At projection rank one, the intersection line belongs to the pure lattice and has length at least \(\sqrt q\). Extend a generator of this intersection in the given sublattice to a basis there. Its length times the norm of the second vector's projection gives \(t\sqrt u\). At full projection rank on the marked side the projected bivector lies in \(\wedge^2 C^*\), isometric to \(C/A\). On the opposite side its projection belongs to \(\wedge^2 B^*\), giving the stated integer. For two numbers in \([0,1]\) of product \(r^2\), their sum ranges from \(2r\) to \(1+r^2\). Thus each full-projection row needs just one further parameter in \([0,1]\). Pure charges have \((m,n)=(1,0),(2,1)\) in the marked vectors and planes, and \((0,0)\) in the opposite vectors and planes.

## The projected heat functional

Use the four radial measures and exact heat identities of the polarized proof. For an axis chosen uniformly on the marked unit circle, its quadratic projection is \(\lambda_1\cos^2\theta+\lambda_2\sin^2\theta\). Each of its powers has an exact polynomial circle average in \(m,n\), obtained by expanding \((m+(\lambda_1-\lambda_2)\cos 2\theta)^k/2^k\) and replacing \(\cos^{2h}2\theta\) by \({2h\choose h}/4^h\). Odd powers of the cosine average to zero. Circle averages of the stationary derivative and of the three restricted Hessian traces are valid for the same reason. [Polar identities](polarized.md) · [Axial traces](axis_derivation.md)

There are additional derivatives in the trace-zero tangent \(P-2I/5\). Use the common physical frame. The primal metric changes by the exponential of this tangent and the dual metric by its inverse, for either choice of marked side. Put \(z=\pm t_0\) with the sign of the physical slot, where \(t_0\) parametrizes the geodesic. For a charge of squared exterior norm \(Q\), the perturbed value divided by \(Q\) is
\[
             e^{-2pz/5}(1+m(e^z-1)+ n(e^z-1)^2).
\]
This follows by taking the determinant on the charge subspace. For \(L=Q\partial_Q\), differentiating any radial kernel \(k\) times therefore gives a finite sum. The coefficient operator of \(m^a n^b\) is
\[
 {L\choose a+b}{a+b\choose b}
 \sum_{i=0}^{a+2b}(-1)^{a+2b-i}{a+2b\choose i}
 (i-2pL/5)^k
\]
times the appropriate sign to power \(k\); only \(a+2b\le k\) contributes. This follows first for \(Q^L\) with scalar exponent, then for smooth kernels by the finite chain rule. The physical weight is included in the Euler operator when applying this formula. All these differentiated heat identities have zero right side. The second block derivative of the physical objective is nonnegative at an ambient minimum. [Symbolic construction](rank23_heat.py)

Write the physical charge weight as \(w=e^{-p\pi t}/t^{p-1}\) and let \(R_s(x,m,n)\), \(x=p\pi t\), be its residual after subtracting the displayed identities, the stationary derivative, and nonnegative multiples of the four Hessian quantities. If \(K\) is the physical scalar plus the chosen heat multipliers times their constant right sides, then at the assumed minimum \(F\ge K+\sum wR_s\). All multipliers are the exact decimal rationals in the witnesses. Separate the pure charges in \(B,C\) with taper \(\max(0,\min(1,(c+e-t)/e))\), for \((c,e)=(4,1)\) on vectors and \((13/5,3/5)\) on planes. Count every nonzero vector up to sign and every binary sublattice with its full multiplicity. The regular residual consists of all nonpure charges and the complementary fractions of the pure ones. In particular the pure angle must be included in its sign checks from the start of the taper.

In each radial and angular box up to \(T\) the first checker uses polynomial Bernstein bounds after inserting the projection table. It bounds the scaled incomplete gamma functions \(S_j(x)=e^xJ_j(x)\) by a linear chord and a second-derivative correction. Monomial coefficients in the angular Bernstein transform of nonnegative coordinates are nonnegative. The second checker reverses the interpolation of the principal-angle trace, evaluates incomplete gamma functions directly and bounds the curvature of the whole angular ordinate. It also checks seven circle moments symbolically and 210 independent block differentiations. Both divide the finite high-radius loss budget among the four slots. [First sign check](plane_angle_check.py) · [Second sign check](check_plane_angles.py)

For \(k\le x\le k+1\), \(k\ge20\), a scaled residual as low as \(-e^k\epsilon_s/(T N_s(k+1))\) costs at most \(\epsilon_s/T\) in the whole integer bin. Here \(N_s(x)\) bounds the number of charges up to \(x\). A systole above one gives the vector count \((1+2\sqrt t)^5\). For planes a reduced basis has lengths at most \(a=(2t/\sqrt3)^{1/2}\) and \(b=(t^2+a^2/4)^{1/2}\). Packing bounds the full number of sublattices by \((1+2a)^5(1+2b)^5\). At these high arguments the area weight is at most one. Negative contributions at \(x\ge T\) are bounded in absolute value, replacing \(|m|,|n|\) by \(2,1\). Each polynomial term is bounded at \(k+1\) by its absolute coefficients and \(S_j\) is positive decreasing. In successive bins the count grows by at most \(((k+2)/(k+1))^{10}\) and the polynomial bound adds its degree to that exponent. The resulting geometric ratio, including \(e^{-1}\), is less than one. These estimates give the losses recorded separately in both censuses.

## Cover of the two pure spectra

In ranks \(d=2,3\) take an obtuse superbase \(b_0+\cdots+b_d=0\). In rank two a Gauss-reduced basis with nonpositive pairing and its negative sum suffice. In rank three a pair \(b_i,b_j\) with positive pairing can be replaced by negating \(b_i\), retaining \(b_j\), and adding \(b_i\) to each other vector. The new list still sums to zero and any three columns are an integral basis, as is checked in the basis omitting \(b_j\). The sum of squared norms goes down by \(2\langle b_i,b_j\rangle\). Finitely many lattice vectors have bounded norm, so this reduction terminates. With one vertex grounded, the Gram matrix is
\[
 G=\sum_{i<j} c_{ij}d_{ij}d_{ij}^{t},\quad c_{ij}=-\langle b_i,b_j\rangle\ge0,
\]
where \(d_{ij}\) are the grounded differences of coordinate unit vectors. Every nontrivial cut has weight at least \(q\), by testing its zero–one vector. Cauchy–Binet gives \(\det G\) as the sum of tree conductance products. Every square minor of a grounded incidence matrix contributing to this sum is \(\pm1\), by leaf deletion, with zero determinant for disconnected edge sets.

The derivative of \(\det G\) in one conductance is the tree sum of the contracted graph. Its cuts still weigh at least \(q\). The derivative is at least \(q\) in rank two and at least \(3q^2/4\) in rank three. Indeed for the three merged edge weights \(a\le b\le c\), \(a+b\ge q\) implies \(ab+ac+bc\ge3q^2/4\), by taking \(c=b\), \(a=\max(0,q-b)\). This bounds every conductance above by the square of the area's upper endpoint divided by the indicated derivative.

All contributing vectors are enumerated. The integral coarea sum over level cuts gives \(z^tGz\ge q(\max z-\min z)\), including the grounded zero. In the binary lattice the plane arguments are \(jA\) of multiplicity \(\sigma_1(j)\). In the ternary lattice a nonzero integer normal \(z\) up to sign gives squared plane area \(z^t\operatorname{adj}(G)z\), weighted by \(\sigma_1(\gcd z)\). This follows by taking the primitive normal and counting sublattices of its plane of the specified index. Each component of \(z\), and its coordinate sum, have absolute value at most \(\sqrt{3c_{\max}}\,t/A\) by matrix Cauchy–Schwarz and the degree bound for the relevant graph vertex. The coefficient of \(c_e c_f\) in a squared plane area is a squared integral minor. All entries of a squared length are linear, and those of a squared plane area and the determinant are multiaffine in the conductances.

The first checker encloses each tapered radial value by a piecewise-linear lower table in squared norm, with the chord curvature correction on each cell and direct enclosures at taper breaks. For a conductance box it chooses affine supports for these tables. Their weighted sum is multiaffine, so its minimum is bounded by its smallest vertex value. The determinant, cut floors and the ternary inequalities \(\det G\le z^t\operatorname{adj}(G)z\) give further nonpositive multiaffine terms admissible with nonnegative multipliers. The latter inequalities use the minimality of the actual marked area in both metrics. The ternary lattice has covolume equal to that area. Feasibility of the original box suffices for the support estimate, even if some vertices violate a necessary cut. The four-vertex group permutes the six edges into 30 representatives of their strict total order, and a closed ordering includes every tie. In dimension two one order suffices. Only a complete box traversal in every order is acceptable. [First compact checker](plane_shape_check.py)

The independent compact checker grounds the opposite vertex, uses uniform constant enclosures from the derivative of the full physical kernel, and builds new interval-minimum tables. Its Gram grid, affine slope choices and branch ordering differ. On each box it may lower an upper edge using \(G^{-1}[z]\ge1\). If \(\det G-z^t\operatorname{adj}(G)z>0\) at any lower corner, that matrix is positive definite and dominates \(zz^t\) strictly. All matrices above it in conductance order do also. Along one edge this test is affine. Thus its first crossing gives an outward upper edge bound. The verifier also tests exact dyadic nonnegative multipliers against all vertices. Its goal for each pure spectral sum is lowered by \(1/1600\) relative to the first check. [Independent compact checker](check_plane_shapes.py)

## Coverage and hypotheses

For global minima set \(q=39/32\). The Gauss bound is strictly greater than 1.0554. Four broad certificates cover \([1.0554,9/8]\), one per objective and orientation. For each of these four choices the seven closed intervals \([i/128,(i+1)/128]\), \(144\le i\le150\), continue the cover through \(151/128\). For local minima of the third weight set \(q=9/8\), using the unconditional local height theorem. Then \(A>124/128\), and the four bins \(124\le i\le127\) in both orientations cover through one. In this local calculation the target contradicted is \(F<73.5\). The global contradiction is with the outward upper endpoint of the relevant D value. Each interval comparison adds the scalar and the two pure lower bounds and subtracts its entire residual loss. [Exact endpoint and record join](check_least_plane.py)

No projected sign claim uses the floating grid on which the witnesses were proposed. The next four extended global bins at this denominator failed their fitting targets. Those computations supply no larger area floor.

The lower bounds rounded down, and the total shape nodes in the primary and separate checks, are as follows. Both checks compare against the same outward reference endpoints.

| Area range and objective | Primary | Second check | Shape nodes, primary | Shape nodes, second |
|---|---:|---:|---:|---:|
| Broad global, third weight | 69.11199999 | 69.11024999 | 8,640 | 7,656 |
| Broad global, Wilson | 26.24199999 | 26.24024999 | 4,328 | 3,988 |
| Extended global, third weight | 68.84099999 | 68.83924999 | 50,058 | 39,686 |
| Extended global, Wilson | 26.23599999 | 26.23424999 | 47,830 | 37,926 |
| Unrestricted local, third weight | 73.53399999 | 73.53224999 | 229,350 | 323,896 |

The two numerical implementations share the symbolic radial kernels. The separate circle and block identity tests, distinct interval samplings, and exact outer cover are recorded in the [census](data/least_plane_census.json).

## Stronger all-height local estimate using four orthogonal traces

At every ambient local minimum of \(\widehat E_3\) the smaller primal or dual least plane area satisfies \(A>17/16\). The marked plane can be realized in either lattice.

The trace-free symmetric tangent space splits orthogonally under its binary and ternary blocks. Use the line of \(P-2I/5\), the two binary traceless directions, the five ternary traceless directions and the six mixed shears. Let \(T=(T_0,T_2,T_3,T_m)\) be the **sums** of the diagonal Hessian entries over unit orthonormal bases in these subspaces. Every entry is nonnegative at a local minimum. The circle-averaged axial, axial shear, remaining transverse, and one quarter of the unnormalized block-direction Hessian used in the projected functional are the components of \(LT\), where
\[
 L=\begin{pmatrix}
 3/8&5/16&0&0\\
 0&1/2&0&1/2\\
 5/8&3/16&1&1/2\\
 3/10&0&0&0
 \end{pmatrix}.
\]
For example the averaged unit axial quadratic form uses \(ee^t-I/5\) divided by its Frobenius norm. The shear space has orthonormal directions \((ew^t+we^t)/\sqrt2\) for an orthonormal basis \(w\perp e\). Their tangent-space outer products have coordinate entries of Fourier degree at most four in the angle of \(e\) and are invariant under \(e\mapsto-e\). This also follows for the shear sum by projecting onto all \(w\perp e\). The four axes of angles \(0,\pi/4,\pi/2,3\pi/4\) therefore integrate each entry exactly. Vectorizing the matrices and summing their rational normalized outer products gives the first two rows. Subtract their sum from the full tangent projector for the third. The last follows from \(\lVert P-2I/5\rVert_F^2/4=3/10\). The symbolic verifier tests the whole \(25\times25\) equality and the four dimensions. Thus a rational vector \(w\) is admissible whenever all four entries of \(w^tL\) are nonnegative. This allows negative entries of \(w\) itself.

Use the projected functional above with squared length floor \(73/64\), an all-height local bound. On the final bin the witnesses also differentiate the scalar Gaussian heat identities twice and trace their Hessians in the three axial spaces before averaging the marked axis over its circle. These terms vanish since the identities hold identically. More explicitly, for a charge of squared exterior norm \(Q\), write \(D=Q\partial_Q\); on each shear or axis the second variation of a scalar kernel is \(D^2 f\) times the squared first log derivative, plus \(Df\) times the second log derivative. For the three traces the two coefficients are the axial projector polynomials in \(|\operatorname{proj}_{\rm charge} e|^2\) of degree at most two from the axis calculation. Average each power by the circle moment in \(m,n\) given above. The implementation uses \(D=(x\partial_x)/p\) on the **entire weighted kernel**, including the derivative of \(e^{-x}/t^{p-1}\), and a common scale factor \((4+j)^{-2}\) for heat order \(j\). The reciprocal sign squares to one. All other ingredients, including the tapered pure spectra and the cap on each negative radial tail, are the projected-plane bounds above. [Axial polynomials](axis_derivation.md) · [Exact projector computation](check_local_plane_traces.py) · [Heat derivatives](rank23_heat.py)

The previous proof gives \(A>1\). In each orientation take all eight closed bins \([i/128,(i+1)/128]\), \(i=128,\ldots,135\). Reconstructing every \(w^tL\) over the rationals and summing the certified scalar, residual and two pure-shape estimates gives the following minima across the sixteen orientation/bin pairs.

| Check | Radial intervals across the four slots | Binary and ternary shape nodes | Strict energy lower bound |
|---|---:|---:|---:|
| First | 4,972 | 1,266,846 | 73.56199999 |
| Second | 5,130 | 2,541,404 | 73.56024999 |

Each bin has a complete binary shape tree and all thirty ternary edge orders in each implementation. The alternate check lowers each individual shape goal by \(1/1600\) and still clears the unconditional upper bound \(\widehat E_3<73.5\) for a local minimum. This contradicts \(A\le17/16\). In particular any **additional** local minimum must have \(17/16<A<21/16\) by the independent two-section bound. [Joined rational inequalities and source records](data/plane_local_traces/join_136.json) · [Join checker](join_local_plane_traces.py) · [Local energy ceiling](local_energies.md) · [Upper area bound](paired_sections.md)
