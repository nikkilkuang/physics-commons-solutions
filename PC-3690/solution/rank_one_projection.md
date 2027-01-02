# Four free shears over the projections of the seven isolated lattices

Let \(H\) be a global minimizer of either objective outside its proposed orbit. Mark any shortest vector of \(G=H^{-1}\) and project its lattice orthogonally off this line. Normalize the projected rank-four metric \(B\) to determinant one. Then its trace-metric distance from each integral copy of the seven quaternary shapes in the table is **greater than \(1/25\)**. All four shear coordinates are unrestricted. Each reference is obtained by the same marked projection from the **inverse** of the indicated rank-five metric. The seven explicit integral matrices and all marked basis changes are in the shape file. This exclusion concerns possible additional global minimizers. [Shapes and marks](data/rank_one_torus/shapes.json) · [Directed comparisons and replays](data/rank_one_torus/census.json)

| Parent metric | Scale intervals | Lower bound for \(\widehat E_3\) | Lower bound for Wilson |
|---|---:|---:|---:|
| \(\mathbb Z^5\) | 1 | 69.8312 | 26.5374 |
| \(D_5\) | 8 | 69.0198 | 26.2704 |
| \(D_5^*\) | 12 | 68.9685 | 26.2564 |
| \(A_5\) | 35 | 68.9139 | 26.2479 |
| \(A_5^*\) | 2 | 69.4681 | 26.4021 |
| \(A_5^{+2}\) | 14 | 68.9537 | 26.2571 |
| \(A_5^{+3}\) | 14 | 68.9237 | 26.2501 |

Each row covers \(39/32\le q\le11313/8000\), where \(q\) is the squared length of the marked vector. At the two D shapes, a point instead qualifies if its paired trace to an integral D center is strictly less than \(10+21/32\). In the other five rows the energy bounds hold for every shear. The table rounds down the lesser of the two computations.

## Constant term and coefficients

In an integral marked basis, write the reciprocal norm as
\[
 G[(k,y)] = q(k+x^ty)^2+q^{-1/4}B[y],
 \qquad x\in\mathbb R^4/\mathbb Z^4 .
\]
Primitivity gives such a basis. The shape table uses each shortest unoriented mark in the seven inverse reference lattices. In a basis \((v,W)\), the raw quaternary form is proportional to \(q_{\rm raw}W^tG_{\rm raw}W-W^tG_{\rm raw}vv^tG_{\rm raw}W\). The checker enumerates the shortest vectors by the integral coordinate bounds from \(G_{\rm raw}^{-1}\), then verifies every claimed proportionality and integral unimodular change of basis. There are \(5,5,20,6,15,10,15\) marks in table order. Conjugation of determinant minus one gives the same rank-five congruence as its negative.

Use the notation and subtraction of (A)–(C). With \(R_1=1/(2\xi(5))\) and \(R_3=\xi(2)/(2\xi(4)\xi(5))\), the two constant coefficients are
\[
 T_1=q^{-5/8}E_4^1(B^{-1},5/2)+R_1\log q,\qquad
 T_3=q^{-15/8}E_4^1(B,5/2)+{\xi(3)\over\xi(5)}\widehat E_4^2(B)
       +{R_3\over2}\log q .
\]
Indeed \(H\) has the \(k=4\) block split after reversing the two blocks, with \(t=q^{-1/4}\) and \(A=B^{-1}\). In rank four the binary series agrees on a determinant-one form and its inverse by the primitive annihilator bijection. This also verifies the additive constants against the specified renormalization. [Constant terms (E),(F)](cusps.md) · [Bossard–Loty (2.12),(2.13)](https://arxiv.org/abs/2504.17840)

Set \(W_0=8\pi^2/(3\zeta(5))\). For a nonzero unoriented integral frequency \(v=gu\), where \(u\) is primitive, put \(z=2\pi q^{-5/8}\sqrt{B[v]}\). Let \(S_u\) sum \(\|u\wedge b\|_B^{-4}\) over primitive unoriented lines \(b\) of \(\mathbb Z^4/\mathbb Z u\). Adding a multiple of \(u\) to a lift of \(b\) preserves its area. The coefficients of the single cosine at \(v\) are
\[
 c_{1,v}=W_0\sigma_{-1}(g)e^{-z},\qquad
 c_{3,v}={W_0\over2\pi}\sigma_{-3}(g)S_u(1+z)e^{-z}.                 \tag{1}
\]
The positivity of every coefficient matters for the comparison. To see the vector formula, the direct norm in \(H\) is \(q^{-1}m^2+q^{1/4}B^{-1}[n-mx]\). Poisson sum over \(n\in\mathbb Z^4\) for \(m\ne0\). At \(s=5/2\), rescaling by \(|m|q^{-5/8}\) and the determinant-one shape produces the prefactor \(1/|m|\). The transform of \((1+|y|^2)^{-5/2}\) in four dimensions at angular frequency of norm \(z\) is \(4\pi^2 e^{-z}/3\). Sum over \(m\mid g\) with both signs, divide by \(2\zeta(5)\), and pair the two exponential frequencies.

For the plane formula use all rank-two sublattices in \(G\) and divide by \(\zeta(2s)\zeta(2s-1)\). Planes meeting the marked line in rank one give a shear-independent term. Otherwise a plane projects isomorphically to a rank-two integral sublattice \(L\subset\mathbb Z^4\), with lifts all homomorphisms \(L\to\mathbb Z\). If \(P\) is a basis of \(L\) and \(D=P^tBP\), its squared area is \(q^{-1/2}\det D\,(1+q^{5/4}y^t D^{-1}y)\) with \(y=a+P^tx\). Poisson sum over \(a\in\mathbb Z^2\). The resulting frequencies have \(v=Pm\). The two-dimensional transform of the same radial function is \(2\pi(1+z)e^{-z}/3\). The rescaling and the original area factor give \((\det D)^{-2}\). Both Fourier integrals follow by the Laplace representation and Gaussian integration, giving \(2\pi^{d/2}(z/2)^{(5-d)/2}K_{(5-d)/2}(z)/\Gamma(5/2)\).

The saturated planes containing \(u\) are exactly the primitive lines defining \(S_u\). In a basis \((u,b)\) of such a saturation, any sublattice containing \(gu\) has intersection \(\mathbb Z a u\), \(a\mid g\), and image \(\mathbb Z h b\), \(h\ge1\), with \(a\) choices for the lift modulo \(au\). Its area is \(ah\|u\wedge b\|\). Summing gives \(\sigma_{-3}(g)\zeta(4)S_u\), and the factor \(\zeta(4)\) cancels. Pair the signs of \(v\) to get (1). These computations start in absolute convergence. At fixed nonzero frequency the two-dimensional transform is holomorphic near \(s=5/2\), the \(h\) series is absolutely convergent there, and the ternary line sum has radial power \(2s-1>3\) on a real neighborhood. The coefficients therefore pass to \(s=5/2\). The hat subtraction has zero projection to every nonconstant character. The tail estimate below gives absolute convergence of the resultant Fourier series. [Symbolic transform and determinant checks](rank_one_summary.py)

## Finite coefficient bounds

For a primitive \(u\) use any integral complement \(V\) and form the ternary Gram matrix
\[
 M=B[u]V^tBV-V^tBu u^tBV .
\]
Then \(S_u=(\det M)^{-2/3}E_3^1(M/(\det M)^{1/3},2)\), with the subscript denoting dimension here. The checks verify every integral complement, isometry used to share a ternary computation, and frequency length. The two programs compute vector Epstein sums by (A) with independently counted shells. The rank-four hatted binary numerator is
\[
 -\xi(2)(1/4+c)-\xi'(2)-2/3
 +\tfrac23\sum_{\pm B}\sum_{v/\pm} J_1(\pi Q_v)
 +\sum_{P\subset B}{2\over a_P}J_3(2\pi a_P)
 +\sum_{P\subset B^{-1}}{2\over a_P}J_{-1}(2\pi a_P).
\]
Here \(\sum_{\pm B}\) uses \(B,B^{-1}\), \(c\) is the Laurent constant of \(\xi\) at 1, \(P\) includes every sublattice, and the divisor of the numerator is \(\xi(4)\xi(3)\). The vector correction is \(2F(B,1)/3\) in dimension four, using self-duality at \(s=1\); this gives the constant \(-2/3\). Finite positive subsets suffice for its lower bound. The alternate enumeration solves \(p_{01}p_{23}-p_{02}p_{13}+p_{03}p_{12}=0\) at a largest-magnitude pivot, sign fixed, attaching multiplicity \(\sigma_1(\gcd p)\) to each Plücker vector. The two shell counts agree exactly for each of the fourteen orientations.

For the omitted Fourier mass take \(t=28\) and let \(s_0\) be a lower bound on \(z\) at any nonzero integral frequency throughout the scale interval. All frequencies with \(z\le t\) are present. Packing in dimension four bounds their unoriented counting function by \(((1+2y/s_0)^4-1)/2\) at radius \(y\). If \(m\) is the least squared vector length of \(B\), every \(u\wedge b\ne0\) has norm at least \(p=\sqrt3\,m/2\), by binary reduction. The ternary lattice \(u\wedge\mathbb Z^4\) therefore has separation at least \(p\). Integration of the packing bound gives \(S_u\le(65/2)p^{-4}\), since \(2\int_1^\infty(1+2v)^3 v^{-5}\,dv=65/2\). Moreover \(\sigma_{-1}(g)\le g\le z/s_0\) and \(\sigma_{-3}(g)\le\zeta(3)\). One implementation sums the exponential majorant on unit bins beginning at \(t\), bounding the geometric ratio by \(e^{-1}(1+1/t)^5<1/2\). The other uses
\[
 I=\tfrac12\sum_{k=1}^4 {4\choose k}(2/s_0)^k\Gamma(k+2,t).
\]
Both \(-[y e^{-y}]'\) and \(-[(1+y)e^{-y}]'\) are at most \(ye^{-y}\) there. Integration against the counting bound gives omitted masses at most \(W_0 I/s_0\) and \(W_0\zeta(3)(65/2)p^{-4}I/(2\pi)\). Extra entries in the finite enumeration only increase the upper bound when the entire tail is added.

On a closed scale interval the functions \(e^{-z},(1+z)e^{-z}\) decrease in \(z\). Each constant scale term \(b e^{-h y}+d y\) is convex in \(y=\log q\); use its analytic minimum or a lower tangent at the log midpoint. For each objective, let \(\overline M\) bound the entire Fourier mass, let \(T_-\) bound the constant term from below, and retain coefficient floors \(0\le b_v\le c_v\). Then for every \(x\),
\[
 F(x)\ \ge\ T_--\overline M+\sum b_v+\sum b_v\cos(2\pi v^tx).         \tag{2}
\]
All unretained coefficients and all differences \(c_v-b_v\) have been charged at their negative extreme.

## The two periodic grid comparisons

For the five rows without a geometric exit use \(\|v\|_\infty\le K\), an \(N\)-point grid in each direction and \(d=N-K-1\). Put \(w_j=\sqrt{2/(d+2)}\sin(\pi(j+1)/(d+2))\), \(0\le j\le d\), and \(\rho_h=\sum_j w_jw_{j+h}\) with zero extension. The positive kernel \(P(y)=|\sum_jw_j e^{2\pi i j y}|^2\) has Fourier coefficients \(\rho_{|h|}\) and \(\rho_0=1\). On the grid the translated kernels \(P(y-k/N)/N\) sum to one. Convolution against these grid weights recovers every \(|h|\le K\) mode after dividing its grid coefficient by \(\rho_{|h|}\): the other congruent frequencies have magnitudes at least \(N-K>d\). Tensor multiplication gives positive convex weights in four dimensions. Thus the least grid value of the polynomial with coefficients \(b_v/\prod_j \rho_{|v_j|}\) bounds the final cosine sum in (2) from below.

The two D rows use cubes of side \(1/N\). Linear interpolation of the finite cosine sum in one coordinate has error bounded by its second-derivative supremum divided by \(8N^2\). Telescoping the four positive interpolation operators gives a lower bound from the smallest corner value minus \(\pi^2\sum b_v\|v\|^2/(2N^2)\). The integral D center positions \(x_0\bmod\mathbb Z^4\) follow from the projected reference basis and its verified isometries. There are three such phases for the root projection and one for the dual. At fixed \(B\), the paired trace of the form at \((q,x)\) to one of these centers \((q_0,x_0)\) is
\[
 y+y^{-1}+4(y^{1/4}+y^{-1/4})
 +(q q_0^{1/4}+q_0 q^{1/4})B^{-1}[x-x_0],\qquad y=q/q_0 .
\]
This follows by multiplying the two block Gram matrices and their inverses. The shear-independent part is convex in \(\log q\), and the positive quadratic coefficient increases in \(q\). A fixed integral translate of \(x_0\) suffices in a cube. The maximum quadratic value is at a corner. For an integer center offset \(w=2N(x_{\rm mid}-x_0)\) and \(C=\operatorname{adj}(B_{\rm raw})\), one upper bound in integer units is \(w^tCw+2\|Cw\|_1+\max_{e_i=\pm1}e^tCe\). The second checker chooses a candidate translate by its center distance and computes \(\max_e(w+e)^t C(w+e)\) directly. A cube passing the paired-trace test is covered at every point, including its faces. The other cubes pass the energy bound.

One grid implementation uses an explicit radix-two transform in binary64. Each input has its interval-to-center error charged in full. The rounded twiddle has error less than \(2^{-50}\), checked with Arb. Each butterfly has absolute error below \(2^{-47}\) times the sum of its two input magnitudes, including its complex products. There are at most 24 stages, with disjoint exact input supports feeding any output at each stage. Telescoping pays less than \(2^{-41}(1+\sum |c|)\) in total, where \(c\) are the grid coefficients. All finite coefficients here are normal binary64 numbers, and the additive allowance also covers subnormal intermediates. The second implementation evaluates four dense one-dimensional sums by integer matrix multiplication. It rounds cosine and sine components on mesh \(2^{-23}\), inserts each signed frequency on mesh \(2^{-31}\) with coefficient divided by two, and floors each transformed component on that latter mesh. All products and accumulations are checked to fit signed 64-bit integers before multiplication. If \(b=2K+1\), \(\epsilon=2/2^{23}\), the final error is bounded by the coefficient mass times \((1+\epsilon)^4-1\), the total initial coefficient error times \((1+\epsilon)^4\), and \(2^{-30}\sum_{j=0}^3[b(1+\epsilon)]^j\) for the four rounds. This checks every value needed for the global grid bound. It also compares the reconstructed series to the independent rank-five Plücker evaluator at two scales and shears per shape. [First calculation](rank_one_torus.py) · [D cubes](rank_one_d_fibres.py) · [Second sum](check_rank_one_torus.py) · [Second cube calculation](check_rank_one_d_fibres.py)

## Passage to the shape neighborhoods

Take an additional global minimizer and fix its marked dual shortest vector. The proven length bounds put \(q\) in the scale interval of the table. From any \(B\) at distance \(r\le1/25\) of a listed shape, change just \(B\) to that shape along its determinant-one geodesic. The marked Gram is a fixed congruence of a direct sum; the entire path is a rank-five geodesic of the same length, also after inversion. If the central endpoint lies in a D paired-trace cube, then its distance to the indicated integral D center is smaller than \(\sqrt{21/32}\), because \((\log t)^2\le t+t^{-1}-2\) on every positive eigenvalue. The original minimizer would lie within \(\sqrt{21/32}+1/25<0.8510813677153\), contradicting the reviewed stationary exclusion. [Distance exclusion](stationary_centers.md)

In the energy alternative use the reviewed curvature comparison. Along this path the two squared systoles exceed \((39/32)e^{-\sqrt{4/5}r}>37/32\) and both least plane areas exceed \((151/128)e^{-\sqrt{6/5}r/2}>73/64\). The Hessian in the unit tangent is at most \(56.001\) for the third weight up to level \(68.94\), or \(18.001\) for Wilson up to \(26.27\). The initial derivative vanishes. Double integration at \(r=1/25\) gives upper endpoints \(68.831070127+56.001/(2\cdot25^2)\) and \(26.231529092+18.001/(2\cdot25^2)\). Each is below its level, ruling out a first crossing, and below every corresponding central energy bound in the table. This excludes the proposed neighborhood of \(B\) at all four unrestricted shear values simultaneously. [Curvature theorem](shear_displacement.md) · [Scale joins, exact transforms and numerical margin check](rank_one_summary.py)
