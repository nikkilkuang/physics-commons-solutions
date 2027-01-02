# A shortest-root section of type A₄

An additional global minimizer of either objective cannot contain, in the lattice or its reciprocal, a copy of the four-dimensional root lattice \(A_4\) whose roots attain the shortest squared length. This includes every orientation of the fifth vector and permits every integral embedding. We use the reviewed bounds \(a=39/32<q<11313/8000=b\) for both shortest squared lengths, and the exclusion of paired trace excess at most \(19/25\) about every integral D or dual-D center. [Lower bound](polarized.md) · [Upper bound](opposite_trace.md) · [Center comparison](stationary_centers.md)

Write \(A_4=\{u\in\mathbb Z^5:\sum u_i=0\}\) with metric \(q I/2\) on its span. This copy is saturated in the five-dimensional lattice. In fact, for a real zero-sum vector, the five fractional parts sum to an integer \(k\). Round up the largest \(k\), round down the rest. The resulting integral vector has sum zero; the five errors have mean zero and range at most one. For numbers of mean zero in \([m,M]\), averaging \((M-x)(x-m)\ge0\) bounds their mean square by \(-mM\le(M-m)^2/4\). The squared distance to the section lattice is therefore at most \(5q/8<q\). Any extra lattice vector in the span would produce a nonzero shorter vector.

Let \(P\) be the \(5\times4\) integer matrix with columns \(e_j-e_5\) and \(M=P^tP/2\). Then \(\det M=5/16\). Extend this primitive section to a lattice basis by one column, with projection \(z=Px\) into the zero-sum hyperplane. Its shift \(z\) is defined modulo \(A_4\). In this basis the unimodular Gram is
\[
 U(x)^t\operatorname{diag}(qM,h)U(x),\qquad
 U(x)=\begin{pmatrix} I_4&x\\0&1\end{pmatrix},\qquad h=16/(5q^4).
\]
The perpendicular dual vector has squared length \(h^{-1}>a\). Hence \(q>281/200\) by an exact fourth-power comparison. The five coordinate functionals on the hyperplane correspond in the four coordinates to \(e_1,\ldots,e_4,-\mathbf1\); each has \(M^{-1}\)-norm squared \(8/5\). Extend any one to an integral dual vector using an arbitrary integral fifth coordinate. Minimizing over that integer gives
\[
   \frac8{5q}+h^{-1}\operatorname{dist}(z_i,\mathbb Z)^2>a .
\]
Since \(b^4<4\) and \((4/5)(a-8/(5\cdot281/200))>1/16\), each fractional part \(t_i\) belongs to \([1/4,3/4]\). Their sum is \(n=2\) or 3. Set \(z_0=z-(t-(n/5)\mathbf1)\), a zero-sum vector whose fractional parts all equal \(n/5\), and write \(z-z_0=P\delta\). Applying \((3/4-t_i)(t_i-1/4)\ge0\) with mean \(n/5\) gives
\[
  M[\delta]=\tfrac12\sum_i(t_i-n/5)^2
  \le\tfrac52(n/5-1/4)(3/4-n/5)=21/160.
\]

At \(q_D=8^{1/5}\), take for the comparison lattice the same block construction using \(z_0\). To identify it, adjoin \(d=e_1+e_2\) to the columns of \(P\) in Euclidean five-space. They generate precisely the even-coordinate-sum lattice, as the first four generate the sum-zero integers and the new column has sum two. With metric \(I/2\), the fifth column has projection \(d-(2/5)\mathbf1\) and perpendicular squared height \(2/5\). Scaling the Gram by \(q_D\) gives determinant one and the height \(16/(5q_D^4)\). The projected coset has fractional parts \(3/5\); reversing its generator gives the \(2/5\) coset. In either case the chosen \(z_0\) differs from that representative by an \(A_4\) vector. Thus the center is an integral copy of the normalized D₅ lattice in the tested orientation. In the reciprocal orientation distance and paired trace agree with comparison to its inverse.

Put \(\lambda=q/q_D\). Multiplying the two triangular block Grams and their inverses gives the paired trace excess from this center as
\[
  4(\lambda+\lambda^{-1})+\lambda^4+\lambda^{-4}-10
      +\tfrac52(\lambda+\lambda^4)M[\delta].
\]
The fifth-power inequalities give \(37/40<\lambda<15/16\). The first three terms as a group decrease on \((0,1)\); the shear coefficient increases. At the lower and upper endpoints respectively, with \(M[\delta]\le21/160\), the complete expression is at most
\[
     3357785121026229/4913000611840000 < 19/25.
\]
This contradicts the stationary center exclusion. [Exact arithmetic and direct matrix comparison](check_a4_section.py) · [Numerical cross-check and rational bound](data/minimal_faces/a4_section.json)

For the shortest-line atlas at the ten-line cutoff, the two residual rank-four representatives have mask 1023 at the D and A vertices. The checker exhibits four independent signed vectors in each list in whose coordinates all ten lines are precisely the four coordinate lines and six difference lines. If their common squared length is \(q\), their diagonal entries are \(q\) and their mutual inner products are \(q/2\) by the differences. This is exactly the section Gram above. The argument uses the vanishing of the inner-product constraints throughout the marked face and works independently of the fifth vector. [Integer lists](data/minimal_faces/a4_section.json) · [Atlas check](data/minimal_faces/atlas_check_10.json)
