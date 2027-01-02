# A fourth-order comparison with a reflection-fixed form

Let \(F\) be one of the two objectives. Take nonzero integral vectors \(u,v\) with \(v^tu=2\), put \(R=I-uv^t\), and let \(P\) be the geodesic midpoint of \(H\) and \(R^t H R\). If \(H\) is a global minimizer and \(d(H,P)=r\le1/2\), then
\[
 F(P)-F(H)\le \frac{r^4}{24}
  \begin{cases}149,&F=\mathcal E_{(1,0)},\\399,&F=\widehat E_3.\end{cases}
 \qquad r=\sqrt2\,\operatorname{arcosh}\!\left(\frac{\sqrt{H[u]H^{-1}[v]}}{2}\right).
\tag{1}
\]
The result tests all four directions normal to the fixed locus, at any fixed shape. It gives the full-dimensional exclusion below. A uniform half-radius reflection cover of the unrestricted comparison sublevel has not been proved.

## Midpoint and the charge along a normal geodesic

The map \(R\) is an involution. Its determinant is minus one and \(-R\in SL(5,\mathbb Z)\) gives the identical congruence. In an orthonormal frame for \(H\), the reflection is \(I-ab^t\) with \(a\cdot b=2\), \(|a|^2=H[u]\), \(|b|^2=H^{-1}[v]\). It is the identity off their span. On their two-dimensional span (or any containing two-space if the vectors are collinear), the squared singular values have product one and sum \(|a|^2|b|^2-2\). They are \(e^{\pm2t}\), with \(\cosh t=|a||b|/2\). The unique geodesic to the other endpoint has length \(2\sqrt2\,t\) by the trace norm of the log relative Gram matrix. Reflection reverses this geodesic and fixes its midpoint. For \(r>0\) the unit normal generator has eigenvalues \(1/\sqrt2,-1/\sqrt2,0,0,0\). At zero distance (1) follows from equality. [Distance convention](hessians.md)

For a charge of exterior rank \(p=1,2\), the squared norm divided by its value at any origin on this line is
\[
             h(z)=A e^{z/\sqrt2}+B e^{-z/\sqrt2}+1-A-B,
             \qquad A,B\ge0,\quad A+B\le1.
\]
In exterior degree two, products of two metric eigenvalues again have just these three rates. The inverse slots exchange the rates. Put \(\sigma=A+B\), \(\eta=(A-B)/\sigma\), taking zero when \(\sigma=0\). The kernel depends on \(h\) through the charge size \(t_0 h^{1/p}\), with \(t_0\) its squared vector length or unsquared plane area. Write \(f_j\) for the \(j\)-th ordinary derivative in \(h\) at 1 of one weighted radial kernel, divided by its original positive weight \(w=e^{-x}/t_0^{p-1}\), \(x=p\pi t_0\). From \(h^{(j)}(0)=2^{-j/2}\sigma\eta^{j\bmod2}\), the second and fourth derivatives along the geodesic, in units of \(w\), are
\[
 \tfrac12 f_1\sigma+\tfrac12 f_2\sigma^2\eta^2,\qquad
 \tfrac14 f_1\sigma+f_2\sigma^2(\eta^2+\tfrac34)
    +\tfrac32 f_3\sigma^3\eta^2+\tfrac14 f_4\sigma^4\eta^4 .
\tag{2}
\]
The independent check expands a fourth-degree polynomial in \(h-1\) with symbolic coefficients and verifies both identities. [Symbolic and isometry checks](check_reflection_transport.py)

## Directed bounds for the fourth variation

The heat identities (J),(K) and their second and fourth derivatives hold along the geodesic. All derivative right sides vanish. Subtract linear combinations of their kernels from minus the fourth variation in (2). If a bound \(F\le L\) is supplied, one additional row uses minus the physical kernel with a nonnegative multiplier and lower sum bound \(C-L\), where \(C\) is the constant of the split formula. Thus a lower bound on the four residual sums, together with the scalar right sides, is an upper bound on the physical fourth derivative. Termwise differentiation follows from local normal convergence of the vector and binary heat sums. The columns, their signs and their exact decimal rational multipliers are in the four records. [Heat equations](global_bound.md) · [Physical normalization](shear_displacement.md) · [Four witnesses and check files](data/reflection_quartic/)

| Objective | Lower squared lengths, lower plane areas | Energy ceiling | First upper bound | Second upper bound |
|---|---|---:|---:|---:|
| Wilson | 1, 1 | none | 199.081339 | 199.023426 |
| Third weight | 1, 1 | none | 530.214420 | 530.057016 |
| Wilson | 8/7, 8/7 | 26.77 | 148.006570 | 148.003108 |
| Third weight | 8/7, 8/7 | 70.3 | 398.051190 | 398.015451 |

These are outward upper roundings of the corrected calculations. Both verifiers keep every interval coefficient other than the exact zero ball. The chord calculation uses the upper incomplete gamma function for shifted orders outside its explicit recurrences. [Correction, scope, and rerun](interval_filter_audit.md)

All four slots use \((\sigma,\eta^2)\in[0,1]^2\). On four rectangles, the degree-(4,2) Bernstein coefficients are radial polynomials plus scaled incomplete gamma functions \(S_j(x)=e^x x^{-j}\Gamma(j,x)\). A pointwise lower bound on these coefficients bounds the residual. The first calculation uses \(f_h=\prod_{i=0}^{h-1}(D_p/p-i)f\), with \(D_pf=x(f'-f)-(p-1)f\). It covers the radial axis to 68 by chord interpolation and a bound on the second derivative of the residual, then pays the absolute tail unless its translated coefficients already prove positivity. The second calculation separately expands the coefficient of \(z^h\) in the radial kernel at size \(t_0(1+z)^{1/p}\), forms the derivatives in (2) by partitions, and uses midpoint Taylor estimates to 73. Both compute the loss from every adverse radial bin. In a finite bin one may use the worst control uniformly for every charge. For the infinite tail, each control has already been summed against the counting bound, so the proof adds the separate adverse-control upper bounds. Each stored fourth-variation bound includes its finite and infinite losses. The cutoffs, scaled kernels and geometric majorants for the tail are those of the directional Hessian calculation. [First replay](check_reflection_quartic.py) · [Independent expansion and replay](audit_reflection_quartic.py)

For clarity, the improved count used for the **finite** adverse plane bins is as follows. With shortest length and least plane area at least one, a reduced first vector of a sublattice of area at most \(y\) has length at most \(d=(2y/\sqrt3)^{1/2}\). There are at most \((1+2d)^5/2\) choices up to sign. If it is \(k b\) with \(b\) primitive, the projected rank-four lattice perpendicular to \(b\) has separation at least \(1/|b|\) by wedging with \(b\). A second vector modulo \(k b\) has projection of length at most \(y/(k|b|)\), with \(k\) possible lifts modulo \(k b\) for each projected vector. One may choose the sign of the nonzero projection, giving at most \(k(1+2y/k)^4/2\) choices. As \(1\le k\le d<6y\), its maximum is at \(k=1\). The product is an upper count even with ties in the first reduced vector. The second checker counts by residues instead: in a rank-\(n\) lattice of minimum separation \(a\), points of norm at most \(s\) inject into residues modulo \(\lfloor2s/a\rfloor+1\), since distinct congruent points would be farther than \(2s\) apart. Remove the zero vector and pair signs. Both counts apply to sublattices, including multiplicities at nonsaturated planes. For vectors use the rank-five packing bound. The tails use the coarser reduced-basis packing bound and the exponential over each whole bin, as in the earlier proof. [Tail derivation](shear_displacement.md)

## Bounds along the entire reflected segment

Both endpoints have the same shortest lengths and plane areas. If the minimum of \(h\) on the closed segment is in its interior, its derivative there is zero. Measured from that minimum, \(h\) is a nonnegative constant plus a nonnegative multiple of \(\cosh(z/\sqrt2)\). Its value at the nearer endpoint is at most its minimum times \(\cosh(r/\sqrt2)\). A minimum at an endpoint already has the endpoint bound. Applying this to every nonzero vector and plane in both orientations gives squared-length and area floors along the segment of
\[
       (39/32)/\cosh(r/\sqrt2),\qquad
       (151/128)/\sqrt{\cosh(r/\sqrt2)}.
\]
At \(r=1/2\) these exceed 1.1463534677 and 1.1441130461, respectively, both above \(8/7\). [Endpoint length floors](polarized.md) · [Endpoint plane floors](least_plane.md)

At either endpoint the first derivative of \(F\) vanishes. The cubic Hermite interpolant through the two equal values and zero derivatives is constant. By the repeated-node interpolation remainder, at any \(z\in[-r,r]\) the excess is at most \(U(r^2-z^2)^2/24\) if the fourth derivative is at most \(U\). For instance subtract a multiple of \((z^2-r^2)^2\) to match the specified interior value and apply Rolle's theorem four times, counting the double endpoint zeros. The two unconditional bounds \(200,531\) give ceilings \(26.231529092+200/384<26.77\) and \(68.831070127+531/384<70.3\) on the full segment. The two conditional rows now apply everywhere. Setting \(z=0\) proves (1).

## A fixed neighborhood and its normal directions

Let \(u=v=e_3-e_4\), let \(P_0=K/(\det K)^{1/5}\), and put
\[
 K=\begin{pmatrix}38&-8&-13&-13&-2\\-8&38&-5&-5&-14\\-13&-5&37&-6&-5\\-13&-5&-6&37&-5\\-2&-14&-5&-5&40\end{pmatrix}.
\]
Reflection interchanges coordinates three and four. For every fixed \(P\) with \(e^{-1/128}P_0\preceq P\preceq e^{1/128}P_0\), follow any geodesic normal to the fixed locus to distance at most **1/2**. Neither objective has an unrestricted global minimum at any such endpoint. Indeed the directed metric-ball evaluation gives \(\widehat E_3(P)>69.92576\) and \(\mathcal E_{(1,0)}(P)>26.67472\). These exceed the comparison values plus \(399/384\) and \(149/384\), respectively. The independent finite sum checks the weaker sufficient lower bounds 69.91688 and 26.67217 when both squared lengths are above one, as required at a candidate midpoint. It uses primitive Plücker vectors from an independently chosen list of 64 short vectors, counts a plane once up to sign, and drops the remaining positive combined kernels. The vector sums bound their positive and negative gamma pieces at opposite ends of each norm bin. In an orthogonal frame for \(P\) a normal direction interchanges the one-dimensional negative eigenspace of \(R\) with its four-dimensional complement. Reflection reverses the full geodesic, so (1) applies to its endpoint. The fixed matrices vary in ten dimensions and the normal directions in four. [Metric-ball record](data/reflection_quartic/transport.json) · [Direct finite-sum replay](audit_reflection_patch.py) · [Replay values](data/reflection_quartic/patch_audit.json)
