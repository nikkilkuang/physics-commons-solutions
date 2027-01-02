# Excluding further third-weight minima near the two A-extension saddles

Write the physical sum-zero space as \(V=\mathbf1^\perp\subset\mathbb R^6\), with orthogonal projection \(P\). Let \(B\) be the physical, unimodular basis of either A extension. Use coordinates \(H=B^t e^S B\) with \(S\) symmetric trace-free on \(V\). The distance to the center is \(\|S\|_F\). Write \(f(S)=\widehat E_3(H)\). The function is invariant under coordinate permutations, which act integrally on each lattice. The same physical tangent acts with the opposite sign on the reciprocal lattice. All tests below are in this one chart on the full fourteen-dimensional space. [Physical bases, normalization and central Hessians](hessians.md)

## A necessary Hessian trace

For \(i=1,\ldots,6\) let \(v_i=Pe_i\) and \(T_i=(18v_iv_i^t-3P)/\sqrt{180}\). These are unit trace-free directions in the five-dimensional standard summand. Set
\[
 L(S)=\tfrac16\sum_i D^2 f(S)[T_i,T_i].
\]
A local minimum must have \(L(S)\ge0\), because the six straight segments in log coordinates are smooth physical variations through that point. This statement includes degenerate local minima. At the center \(L(0)\) is the strictly negative standard eigenvalue. \(L\) is invariant under \(S_6\), so its linear term vanishes: the only permutation-invariant symmetric operator on \(V\) is scalar.

For an edge \(a=ij\) of the complete graph on six vertices put \(B_a=(e_i-e_j)(e_i-e_j)^t-2P/5\). Every tangent can be written \(S=\sum_a x_a B_a\) with \(\sum x_a=0\). Indeed the unprojected edge Laplacians have 15 independent off-diagonal entries, and the sum of the projected matrices vanishes. Their Gram matrix \(G\) has entries \(16/5,1/5,-4/5\) for equal, incident, disjoint edges. Its Moore–Penrose inverse \(D\) has the corresponding entries \(64,-11,4\) divided by 180. Multiplication gives \(GD=I-\mathbf1\mathbf1^t/15\). The directions \(T_i\) have edge coefficients \(X_{ia}/\sqrt{180}\), with \(X_{ia}=2\) for an incident vertex and \(-1\) otherwise.

## Finite Taylor polynomials

Split off the metric-independent scalar and retain the complete shells through the integer cutoffs associated to squared vector length 12 and plane area 5. For \(n\ge2\) let \(P_n(S)\) be the coefficient of \(t^n\) of this finite function at \(tS\), including the division by the Taylor factorial. The tensors are on the 15 unconstrained edge variables, with the trace-free projection already built into \(B_a\). Coefficients are constant on multisets of edges related by permutations of the six sites. To recover the coefficient at edge counts \(\alpha\) of total degree \(n\), apply the forward difference \(\prod_i\Delta_i^{\alpha_i}\) at zero to the homogeneous polynomial, then divide by \(\prod_i\alpha_i!\). Only the monomial with all exponents at least \(\alpha_i\) can contribute, and at total degree \(n\) there is only one.

The norm jets of a vector or two-vector \(y\) in a direction \(S\) are \(y^t S_p^j y\) times its physical squared-norm scale, where \(S_1=S\) and \(S_2\) is the infinitesimal exterior-square action. Faà di Bruno's formula with partitions of \(n\) supplies the scalar derivatives. The integer moment program removes the gcd from an owning copy of \(15S_p\); its products use 64- or 128-bit integers with an explicit check \(d\max|y_i|^2 \max(1,\|15S_p/g\|_\infty)^n\) before every call. The partition products, weights and shell sums use binary64 without contraction. With \(b\) charges and \(b<2^{36}\), their sum of absolute terms multiplied by \(2(b+n+4)2^{-52}\) encloses the signed error, including the rounding of the absolute sum. Integer partition products that are nonzero have magnitude at least one before weighting. The upper bound against overflow is checked before the dot products and conversions. All subsequent coefficients and finite differences use Arb. The independent calculation uses Gauss-reduced pairs and integral matrix powers instead of Plücker boxes, then composes the upper incomplete gamma expansion with the matrix-exponential power series. It checks the shell weights and both polarities in three trace-free integer directions for every degree. [Tensor calculation](extension_local_tensors.py) · [Integer moments](radial_high_moments.cpp) · [Gauss and gamma check](check_extension_local.py)

Let \(U_m(x)=\frac16\sum_i D^2P_{m+2}(S)[T_i,T_i]\). To find its coefficient at a multiset \(k\) of size \(m\), add the terms from \(k+e_a+e_b\). For \(a\ne b\) multiply by \(2(k_a+1)(k_b+1)(X^tX)_{ab}/1080\) and sum over unordered pairs. For \(a=b\) use \((k_a+1)(k_a+2)(X^tX)_{aa}/1080\). At \(m=2\), write \(a,b,d\) for the three monomial coefficients at equal, incident and disjoint edges. The incident-edge adjacency matrix on the mean-zero subspace has eigenvalues 2 and \(-2\) of multiplicities 5 and 9. This follows by multiplying the unsigned vertex-edge incidence matrix in both orders. The Gram eigenvalues there are 6 and 2. Thus \(U_2\) on a unit tangent has upper bound
\[
 \max\big((a+b-3d/2)/6,\ (a-b+d/2)/2\big).
\]
For higher \(m\), bound the polynomial by the Hilbert norm of its representing symmetric tensor on the physical tangent space. The Gram entry between coordinate monomials \(x^u,x^v\), indexed by words including repetitions, is \(\operatorname{per} D[u,v]/m!\). This follows by symmetrizing the product of their physical dual vectors in the two tensor slots. Any coordinate component along the all-ones vector disappears under \(D\). Summing the exact integer monomial Gram entries over the permutation orbits and evaluating the quadratic form on the interval coefficients bounds the squared norm. One construction collects powers after polynomial substitution. The second computes every orbit sum of permanents by signed subset expansion before contracting the interval coefficients. [Primary curvature computation](extension_local_curvature.py) · [Second contraction and mass computation](check_extension_curvature.py)

## Mixed-derivative remainder

For a real symmetric multilinear form on a finite-dimensional real Hilbert space, the largest absolute value on products of unit vectors is attained with all factors equal. To see this, among maximizing tuples choose one with maximum squared norm of the sum of its vectors. Hold all but a pair \(x,y\) fixed. The symmetric bilinear form \(b\) obtained has operator norm at most the multilinear maximum \(M\), and \(|b(x,y)|=M\). Unless \(M=0\), equality in Cauchy–Schwarz gives \(Bx=\pm My, By=\pm Mx\) with the same sign. If \(x+y\ne0\), its unit normalization \(u\) realizes \(|b(u,u)|=M\). Replacing the pair by \(u,u\) or \(-u,-u\) increases the maximum squared sum strictly when \(\|x+y\|<2\): for the remaining sum \(s\) the new maximum is \(\|s\|^2+4+4|s\cdot u|\). If \(x=-y\), use the repeated vector \(x\) with the favorable common sign. Thus the maximizing tuple has all its factors equal.

For every real unit generator \(S\), every eigenvalue of \(S_p\) has modulus bounded by \(b_p=\sqrt{p(5-p)/5}\), by projecting the sum of \(p\) eigenvalues onto the trace-free hyperplane. On the complex circle \(|z|=R\) the real part of the squared norm of \(e^{zS_p/2}y\), taken with the bilinear extension, is at least \(c_p\|y\|^2\), where
\[
 c_p=\min_{0\le\theta\le\pi/2}e^{-Rb_p\cos\theta}\cos(Rb_p\sin\theta)>0 .
\]
The same bound holds on the whole disk. The unsigned vector kernels are Laplace integrals at \(\pi Q\). For planes the factors are \(2J_s(2\pi\sqrt Q)/\sqrt Q\). If \(\Re Q\ge c_p Q_0\) then \(\Re\sqrt Q\ge\sqrt{c_p Q_0}\), which justifies the same absolute majorization. Summing the unsigned kernels at the lowered arguments gives a mass bound \(M_R\). Through physical cutoffs 30 and 14 the sums use the exact shell counts. Above them count vectors by disjoint balls of radius half the shortest length \(\ell\). For area at most \(y\) a reduced two-vector basis has first length at most \(2\sqrt y\), second length at most \(y/\ell+\sqrt y\). Their two packing counts bound the number of all sublattices including index multiplicities. The exponential kernels at successive unit bins then give geometric tails. The second evaluator checks each of 22 extra bins before taking its geometric bound. For a unit bin beginning at squared vector length or unsquared plane area \(k\), use the count at \(k+1\) and bound each kernel by the exponential at \(k\). The physical inequalities \(\pi c_1k-3>1\) for the vector tail and \((2\pi\sqrt{c_2}k-3)\sqrt{c_2}k>2\) for the plane tail imply this bound from the Laplace integral. The two constructions subdivide the circle into 64 and 192 arcs per quadrant.

Consequently the homogeneous coefficient of degree \(k\) has absolute diagonal norm at most \(M_R/R^k\) by Cauchy's integral formula. The multilinear argument applies to this real coefficient and permits two arbitrary real directions \(T_i\) in it. At \(\|S\|_F\le r<R\) its second derivative is bounded by \(k(k-1)M_R r^{k-2}/R^k\). For the omitted shells at degrees four through \(n\) use only their omitted mass on a separately chosen circle \(W\). Degree two uses the full central Hessian. The full and finite cubic contractions vanish separately by invariance. For degrees \(k\ge n+1\), use the full mass times the second derivative of \(x^{n+1}/(1-x)\) at \(x=r/R\), divided by \(R^2\). Uniform convergence on the disk follows from the same positive summable majorants. This proves an upper bound throughout each closed ball, including its center.

## Closed balls

At truncation degree eight, the common upper bounds for \(L(S)\) throughout the indicated closed balls are strictly negative. The entries in the last two columns are rounded up separately.

| Center | Full log Frobenius radius | Integer shell moments and circle majorant | Gauss jets, permanent contraction and second majorant |
|---|---:|---:|---:|
| \(A_5^{+2}\) | \(173/1024\) | −0.00069477 | −0.00655961 |
| \(A_5^{+3}\) | \(151/1024\) | −0.00188719 | −0.00409020 |

Both estimates use radius \(19/16\) for the full series and \(5/16\) for the omitted shells. The finite tensor has 741 permutation orbits in degree eight. Thus every integral translate of either ball excludes every ambient third-weight local minimum, at any height. [Primary bounds](data/extension_local/curvature_8.json) · [Independent bounds](data/extension_local/audit_8.json) · [Three full directional comparisons](data/extension_local/jets_independent_8.json)

From the workspace root the computation is reproduced by

```sh
.build/compiler/ziglang/zig c++ -O3 -std=c++17 -fPIC -shared -ffp-contract=off -UNDEBUG -DSHELL_MOMENT_DIM=15 solution/radial_high_moments.cpp -o .build/extension_moments.so
OPENBLAS_NUM_THREADS=1 python solution/extension_local_tensors.py 2 3 4 5 6 7 8
OPENBLAS_NUM_THREADS=1 python solution/extension_local_curvature.py 8
OPENBLAS_NUM_THREADS=1 python solution/check_extension_local.py 8
OPENBLAS_NUM_THREADS=1 python solution/check_extension_curvature.py 8
```
