# A stationary-point test using a determinant-one shear

Suppose \(H\) is an unrestricted global minimizer of the objective \(F\). For a Frobenius-unit geodesic direction with eigenvalues \((1/\sqrt2,-1/\sqrt2,0,0,0)\), let \(f(z)\) be the energy at signed distance \(z\) from \(H\). Use the constants in this order.

| Objective | \(m\) | \(b\) | \(U\) |
|---|---:|---:|---:|
| Wilson | 10 | 133 | 200 |
| Third weight | 30 | 394 | 531 |

Then for \(|z|\le1/4\),
\[
 f(z)\le f(0)+m z^2/2+b|z|^3/6+U z^4/24.                       \tag{1}
\]
The minimum gives \(f'(0)=0\) and the reviewed full-sphere Hessian bound gives \(f''(0)\le m\). Along *either* orientation of the line, the operator in exterior rank one or two has eigenvalues in \([e^{-|z|/\sqrt2},e^{|z|/\sqrt2}]\). Both squared vector lengths at the minimum exceed \(39/32\), and both least unsquared plane areas exceed \(151/128\). On the segment the squared lengths therefore exceed \((39/32)e^{-1/(4\sqrt2)}>1\), while the areas exceed \((151/128)e^{-1/(8\sqrt2)}>1\). These are precisely the size hypotheses of the unconditional fourth-variation bounds for this two-eigenvalue direction. Their proof depends on the generator spectrum and charge sizes and applies to arbitrary such directions. Hence \(f^{(4)}\le U\) on the entire segment. Set \(L=1/4\) and apply Taylor at zero on the side opposite in sign to \(f'''(0)\). Since that endpoint has energy at least \(f(0)\),
\[
  0\le mL^2/2-|f'''(0)|L^3/6+U L^4/24,
\]
so \(|f'''(0)|\le3m/L+UL/4<b\). Taylor on each side gives (1). A lower bound on the fourth derivative is unnecessary because the fourth power is nonnegative in both remainders. [Hessian constants](shear_displacement.md) · [Fourth-derivative proof and independent bounds](reflection_transport.md)

## Transforming a finite energy bound

Choose real columns \(u,v\) with \(v^tu=0\), and put \(W=I+tuv^t\). Then \(\det W=1\) and \(W^{-t}=I-tv u^t\). Write \(G\) for the minimizing metric in the marked coordinates, allowing the physical function to be evaluated in either orientation. In an orthonormal frame of \(G\), the relative change is \(I+t a b^t\) with \(a\cdot b=0\) and \(|a|^2|b|^2=G[u]G^{-1}[v]\). Its restriction to their span is an ordinary two-dimensional shear of size \(|t||a||b|\). Thus the squared singular values on this span have product one and sum \(2+t^2|a|^2|b|^2\). The distance to the transformed metric is
\[
 z=2\sqrt2\,\operatorname{arsinh}(|t||a||b|/2)\le |t|\sqrt{2G[u]G^{-1}[v]} .
\]
For a nonzero displacement the unit direction to that endpoint has the spectrum required in (1). Inversion preserves the distance and changes the sign of the generator. This proves the same energy increase bound in the reciprocal orientation.

For a box, use the reviewed upper bounds on both vector norms to obtain \(d\ge\sqrt{2G[u]G^{-1}[v]}\). Choose a dyadic \(t\) for which the upward-rounded \(r=d|t|\le1/4\), and let \(P(r)\) be the right side of (1) after subtracting \(f(0)\). Each retained support gives
\[
 F(W^tGW)-v_D\ \ge\ c-\operatorname{tr}(T_+ W^t G W)-\operatorname{tr}(T_- W^{-1}G^{-1}W^{-t}),
\]
where \(F\) denotes the objective in the selected physical orientation and \(v_D\) its proposed minimum. The subtracted reference may be rounded upward. All vector lengths of the displaced metric are in the certified support range by the segment bounds above. Since \(F(G)\le v_D\), (1) imposes the necessary inequality
\[
 \operatorname{tr}(W T_+ W^t G)+\operatorname{tr}(W^{-t} T_- W^{-1}G^{-1})\ \ge\ c-P(r).
\]
The code proposes \(u,v,t\) from a physical tensor or a convex mixture at the node. Only orthogonality, the directed displacement bound and the final guarded congruence enter the test. [Implementation](pivot_stationary_shift.hpp) · [Frozen build](data/marked_tree/builds/shifted.json)

## Arithmetic and scope of reuse

Both columns have at most two unit entries in modulus. At a possible minimizing lattice both of their squared physical lengths exceed \(39/32\), so every admitted \(|t|<0.15\). Put \(M=1+\sum_{s,i,j}|(T_s)_{ij}|\). The computed nonnegative sum differs from \(M\) by at most \(((1+2^{-53})^{51}-1)M\). For each sign of the shear, with \(A=I+h ab^t\), the code forms
\[
  A T A^t=T+h\{a(Tb)^t+(Tb)a^t\}+h^2(b^tTb)aa^t.
\]
Each product \(Tb\) has entrywise absolute error at most \(5u_0 M(1+6u_0)\), \(u_0=2^{-53}\). The scalar product with \(b\) adds at most \(20u_0 M\) including the accumulated input errors. The remaining evaluation has absolute gross size at most \((1+2|h|+h^2)M\) in each entry. Including its products and additions, an entry error of \(50u_0 M\) suffices. The computed diagonal bump is \(2^{-37}\) times the computed mass. Its actual lower increment after rounding exceeds \(5\cdot50 u_0 M\). Thus the returned symmetric matrix dominates the ideal congruence, and remains positive semidefinite. Each positive operation in \(P(r)\) is rounded up. The final downward scalar guard of \(10^{-9}(1+|c|+P(r))\) exceeds the rounding error of the subtraction. Subnormal absolute errors are below these guards. [Parent arithmetic](marked_arithmetic.md)

The norm bound depends on the box. Descendants inherit it, while arbitrary unrelated boxes may have a larger displacement. The build tags a mixture containing such a row with positive weight and excludes it from the bank of transferable certificates. The objective and orientation stay attached to its inherited inequality. Its type also prevents treating the extra row as a purely geometric contradiction. The linear-program solution chooses nonnegative combinations, and the final geometric maximum test or upper affine contraction is the one checked previously. [Storage and eligibility](pivot_marked_engine.hpp) · [Mixture handling](pivot_marked_hull.hpp)

The independent check sampled 18 boxes in both orientations for both functions. It recomputed the two projected norms by the triangular recurrence on every shear corner for each distinct selected pair and box. Each squared norm is separately convex in each shear, since the inverse unit triangular entries are multi-affine. In each slot the independent pivot upper endpoints bound the corresponding positive diagonal terms. The resulting radius and the exact two-dimensional distance bound pass at every sample. Arb multiplication and Cholesky check the two returned congruences and the scalar penalty for every choice. [Checker](check_marked_shift.py) · [Results](data/pivot_charts/14_0_0_least/shift_audit.json)
