# Cusp expansion and compactness

## Constant terms

Use k short coordinates and l=5−k long coordinates. With A,B positive unimodular of sizes k,l, set
$$
H=U_X^t\operatorname{diag}(t^{-l}A,t^kB)U_X,\qquad
U_X=\begin{pmatrix}I&X\\0&I\end{pmatrix}.
$$
The constant term is the average over X modulo integral matrices. Here t→∞ is the cusp direction. Use Eᵖₙ as in solution.md and abbreviate Eᵖ(M,s) when the dimension follows from M. Hats on Levi functions use the same subtraction as (2.12), with n equal to the Levi block dimension. Interpret the dimension-one hatted vector function as zero.

For p=1 or 3 take all j with 0≤j≤k and 0≤h=p−j≤l. The j-th term in the constant term of Eᵖ₅(H,s) is
$$
 t^{(5j-kp)s+5(k-j)h/2}\,
 \prod_{i=0}^{h-1}\frac{\xi(2s-k+j-i)}{\xi(2s-i)}\,
 E^j(A,s-h/2)E^h(B,s-(k-j)/2). \tag{D}
$$
To see this, first sum over *all* rank-p sublattices, multiplying the primitive series by ∏ᵢ₌₀ᵖ⁻¹ζ(2s−i), by Hermite normal form. A sublattice has an intersection M with the first block, of rank j, and an image N in the second, of rank h. After a basis of N is fixed, all lifts are maps from that basis to ℤᵏ/M. Sum and integrate X. Modulo the real span of M, the lattice of lifts has covolume 1/vol(sat M) for metric A, since det A=1. It has [sat M:M] choices of torsion per column. The product of the density and torsion factors is therefore vol(M)ʰ. The torus homomorphism induced by the integer columns of N onto the h column tori of the quotient is surjective: its real linear map is surjective. Its pushforward of normalized Haar measure is normalized Haar measure. This justifies replacing the remaining lattice sum and X integral by the Euclidean integral with that density even when N is nonprimitive.

Put a=t⁻ˡ, b=tᵏ. The determinant splits by orthogonal projection along M. Its negative s-th power supplies a⁻ʲˢ vol(M)⁻²ˢ times det(b B[N]+a YᵀY)⁻ˢ, Y of size (k−j)×h in orthonormal coordinates. The Y integral contributes
$$
a^{-(k-j)h/2}(b^h\det B[N])^{-s+(k-j)/2}
\prod_{i=0}^{h-1}\pi^{(k-j)/2}
\frac{\Gamma(s-(k-j+i)/2)}{\Gamma(s-i/2)}.
$$
For a proof reduce b B[N] to the identity by changing all rows of Y. Integrate one row at a time using det(C+yyᵀ)=det(C)(1+yᵀC⁻¹y). The ordinary h-dimensional beta integral gives πʰᐟ²Γ(s−h/2)/Γ(s) and changes s to s−1/2 for the remaining rows. Telescoping gives the displayed rectangular product (also when k=j or h=0). The remaining sums over M,N give their all-sublattice zeta factors. The ζ factors from M cancel the i=h,...,p−1 denominators, and those from N complete the displayed Γ factors to ξ ratios. This proves (D) first for real s sufficiently large. Continuation to the pole follows either by uniqueness of meromorphic continuation of the constant term or from the locally uniformly split formulas (A),(B) on the compact X torus; the same derivation of (A),(B) applies in dimension four.

Set R₁=1/(2ξ(5)), R₃=ξ(2)/(2ξ(5)ξ(4)) and write ξᵢ=ξ(i). For the vector series the result in all four cases is
$$
 C_k\widehat E_1=t^{5l/2}E^1(A,5/2)
 + (\xi_l/\xi_5)\widehat E^1(B)-kR_1\log t. \tag{E}
$$
For l=1 the entire Levi term is defined as zero. In that case the unregularized zero-orbit coefficient is exactly the subtracted factor. For l>1 the coefficient of the lower-dimensional subtraction times that subtraction again equals the full subtracted factor before ε→0.

Here are all the terms for the second series. A subscript in parentheses on a hatted function is unnecessary when its matrix is specified.
$$
\begin{aligned}
 C_1\widehat E_3={}&t^5E^2(B,5/2)
  +(\xi_2/\xi_5)\widehat E^1(B^{-1})-3R_3\log t,\\
 C_2\widehat E_3={}&t^{10}E^1(B,5/2)
 +t^{5/2}(\xi_3/\xi_5)E^1(A,3/2)E^2(B,2)-6R_3\log t,\\
 C_3\widehat E_3={}&t^{15}
 +t^5(\xi_4/\xi_5)E^2(A,2)E^1(B,2)
 +(\xi_3\xi_2/(\xi_5\xi_4))\widehat E^1(A)-4R_3\log t,\\
 C_4\widehat E_3={}&t^{15/2}E^3(A,5/2)
 +(\xi_3/\xi_5)\widehat E^2(A)-2R_3\log t .
\end{aligned}\tag{F}
$$
For example in the third row the j=1 term has a dimension-three vector pole at s−1=3/2. Its coefficient times ξ(1+2ε)/ξ(3+2ε) equals the full rank-two subtraction. The zero-power terms in the four rows have exponents with s-derivatives −3,−6,−4,−2. All other terms are absolutely convergent. The Wilson constant term is ζ(5) times (E) plus πζ(5)/15 times (F). With fixed Levis the leading powers for (Ê₁,Ê₃,Wilson) are respectively (10,5,10), (15/2,10,10), (5,15,15), (5/2,15/2,15/2), with their positive coefficients as given above. The estimate below also proves exponential suppression of the nonconstant terms for fixed Levis.

## A uniform estimate at intersections of cusps

Fixed-Levi asymptotics alone would leave open simultaneous degeneration. The following coarse bounds give an explicit compact part containing **all stationary points** of each of the three functions.

Choose an upper triangular length basis V=DN for the lattice, D=diag(dᵢ)>0, N unit upper triangular with |Nᵢⱼ|≤1/2. At stage i take a shortest nonzero vector of the projected lattice after the first i−1 basis vectors, then size-reduce. The shortest vector in a lattice is primitive, so the recursion extends to a basis. Minimality and size reduction give dᵢ₊₁≥√3 dᵢ/2≥dᵢ/2. Put
$$R=\max(1,\max_i d_{i+1}/d_i).$$
When R>1 split at an index k attaining it. The scales of the two blocks give t^(5/2)=(∏_{i>k}dᵢ)^(1/l)/(∏_{i≤k}dᵢ)^(1/k)≥R/8. In fact every ratio dⱼ/dᵢ with i≤k<j is ≥R/2³. The triangular factors V_A,V_B below include the scales t⁻ˡᐟ² and tᵏᐟ².

Write V(X)=diag(V_A,V_B)U_X. Changing X by an integral matrix gives an equivalent form. On the real unit cube, both V(X) and V(X)⁻¹ have spectral norm ≤L=2¹⁰R⁴. Indeed all dᵢ and their reciprocals are ≤(2R)⁴ by det V=1 and the consecutive ratio bounds. Both unipotent diagonal block factors and their inverses have norm at most 16, from their finite triangular series (the absolute inverse entries at distance j≥1 are ≤(1/2)(3/2)ʲ⁻¹). The unit rectangular shear and its inverse have norm ≤4. Also
$$\|V_A\|\,\|V_B^{-1}\|\le 16^2\,2^{k-1+l-1}/R=2048/R.$$
These estimates are independent of both Levi shapes.

Complexify X by an imaginary matrix of maximum entry ≤η=R/2²⁰. In the physical frame this is the factor I+iT on the left, with top-right block V_A Im(X) V_B⁻¹ and other blocks zero, so ‖T‖≤3·2048/2²⁰<1/128. In addition replace t by t exp z, |z|≤1/512, holding A,B fixed. Its factor on the left is diag(exp(−lz/2)I,exp(kz/2)I). The total complex factor and its inverse transpose differ from I in operator norm <1/64 (use T²=0). Thus for every real vector and every real Plücker vector the complexified squared norm differs relatively from its real value by less than 1/8. For the exterior square this follows from ‖∧²(I+P)−I‖≤2‖P‖+‖P‖² and then from ‖WᵀW−I‖≤2‖W−I‖+‖W−I‖². The square root for areas is taken on the right half-plane.

Here is an explicit majorant for (A),(C) throughout this tube. Both lattices have shortest length ≥1/L. A packing argument gives at most (1+2L√u)⁵ vectors of squared length ≤u. A reduced binary basis at area ≤u has |v₁|≤2√u, |v₂|≤Lu+√u. Hence at most (1+4L√u)⁵(1+2L²u+2L√u)⁵ sublattices occur. Both counting arguments count even imprimitive choices. Every plane has area ≥(√3/2)L⁻². For x with positive real part a and weight b≤4, |J_b(x)|≤6(2/a)⁴exp(−a/2) by integrating t³exp(−at/2). For a vector Re x≥2Q, Q its real squared length. For a plane Re x≥4A, A its real area, and |2/A_complex|≤3/A. Thus one vector kernel is ≤6L⁸exp(−Q); a complete plane summand is ≤576L¹⁰exp(−A). Integrating the counting bounds against exp(−u) gives
$$
\sum e^{-Q}\le (3L)^5 e\,5!<10^5L^5,\quad
\sum e^{-A}\le (25L^3)^5 e\,10!<10^{14}L^{15}.
$$
For the last estimate bound the two brackets by 5L(1+u) and 5L²(1+u). The numerical normalization factors in (A),(C) then give the common generous bound B(R)=10²⁵L²⁵ on |Ê₁|, |Ê₃|, including the finite constants. For instance ξ(5)>0.07, ξ(4)>0.1, |c|,|ξ′(2)|<2. The estimates also give normal convergence for complex parameters in the tube.

Shift the contour of each torus coordinate towards the sign giving decay in its Fourier coefficient. The function is holomorphic and periodic, so the sum of nonconstant terms is bounded in absolute value by
$$ B(R)\left[\left(\frac{1+q}{1-q}\right)^{kl}-1\right],\qquad q=\exp(-2\pi\eta). \tag{G}$$
The real estimate applies uniformly on |z|≤1/512 as well. Cauchy's estimate bounds the log-t derivative of the nonconstant part by 512 times (G). For R≥10¹², q<1/100 and the bracket is ≤30q (kl≤6). Even 512·30 B(R)q<1: take logarithms at 10¹², then differentiate, obtaining 100/R−2π/2²⁰<0. For fixed Levis the same argument with ‖V_A‖‖V_B⁻¹‖=O(t⁻⁵ᐟ²) gives O(poly(t) exp(−c t⁵ᐟ²)) with c>0 depending on A,B. This supplies the error for the actual functions, beyond the constant terms.

For unimodular Levi dimension m≤4, all absolutely convergent leading coefficients Eᵖ(M,5/2) in (E),(F) are ≥2⁻¹⁵. Indeed the first p projected basis lengths in that Levi have product ≤2^{(m−1)p(m−p)/m}≤8: each of the first p is at most 2ᵐ⁻¹ times each of the remaining lengths. The first p basis vectors span a primitive plane of that covolume. Use 1 for the boundary cases. All intermediate positive-power terms in (F) are positive. The renormalized vector Levi terms are bounded below by (−1/m−c)/ξ(m) by (A). The dimension-four renormalized rank-two term also has a uniform lower bound. In (B) at n=4 and s=2, F(M,1)=F(M⁻¹,1)≥−1 from (A). Their combined coefficient is 1−1/3. The two remaining plane sums are positive, giving the lower bound [−ξ(2)(1/4+c)−ξ′(2)−2/3]/[ξ(4)ξ(3)]. Thus (E),(F),(G) imply growth to +∞ along every escaping sequence. If R is bounded then the size-reduced triangular representatives lie in a compact set, and t⁵ᐟ²≥R/8 when R grows. In the lower bounds a power ≥t⁵ᐟ² dominates each fixed multiple of log t.

More specifically, for R≥10¹² the derivative in log t at the given H is strictly positive for each series. The leading derivative is ≥(5/2)2⁻¹⁵t⁵ᐟ², the negative logarithmic derivative has magnitude ≤max(4R₁,6R₃)<183 and the nonconstant derivative has magnitude <1. The positive linear combination shares this property. This excludes even high-lying local minima there.

An explicit, deliberately large compact set in any Minkowski-reduced domain is
$$ \det H=1,\qquad H_{ii}\le 10^{102}\quad (1\le i\le5). \tag{H}$$
For a critical lattice R<10¹². Its above size-reduced basis has all lengths ≤16(2·10¹²)⁴=:K. To transfer the bound to a Minkowski basis, use the defining shortest-extendible-vector rule. At any primitive prefix, project the bounded basis onto its orthogonal complement. Its projections span, so the shortest nonzero projected vector has length ≤K. It is primitive there. Lift it and reduce its coefficients by nearest planes in the prefix. If the earlier vectors have lengths bᵢ, this gives the next Minkowski vector squared length ≤K²+Σ bᵢ²/4. Induction gives bⱼ²≤(5/4)ʲ⁻¹ K²<10¹⁰². The set is intersected with the positive-definite closed reduced domain. The determinant and diagonal bounds imply an eigenvalue bound away from zero. The elementary numerical inequalities used in the cutoff are verified by check_bounds.py. In particular each function attains a global minimum. The bound (H) does not enumerate the interior critical points.
