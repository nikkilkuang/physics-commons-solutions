# Heat identities and convex lower bounds in the marked coordinates

The full-space comparisons use both orientations of four scalar kernels. This replacement gives a lower support for the same physical energy on the set where both shortest squared lengths and both minimum plane areas are at least one. These hypotheses hold at the possible additional global minimizer and along each admitted two-eigenvalue displacement. It can be used alongside the original support in a rooted proof tree. [Marked domain](marked_domain.md) · [Displacement bounds](marked_displacements.md)

Let \(s=0,1,2,3\) denote primal and reciprocal vectors and primal and reciprocal planes, respectively. Write \(p=1+\lfloor s/2\rfloor,\ m=p-1,\ t=\|v\|^2\) for a vector and \(t=A\) for a plane. Put \(x=p\pi t\) and \(S_a(x)=e^x x^{-a}\Gamma(a,x)\). The vector measures count signs once and the plane measures count all sublattices with their index multiplicities. For each of the two objectives choose the rational coefficients \(a_j,b_j\), \(0\le j\le7\), in the linked certificates. Subtract \(a_j\) times the vector identity (J) and \(b_j\) times the plane identity (K). This yields the exact relation
\[
 F(H)=B+\sum_{s}\sum_{z\in s}\frac{e^{-x}}{t^m}\bigg(P_s(x)+\sum_h c_{sh}S_h(x)\bigg) .
\tag{1}
\]
Here \(B=C-\sum_{j\ {\rm odd}}a_j+\sum_{j\ {\rm odd}}b_j[5/6-(\pi/6)(1+2j/3)]\). The physical normalization and the scalar term \(C\) are those of (A),(C). Each finite linear combination is justified by absolute normal convergence. The functions of \(H^{-1}\) use the slots in inverse order within each rank. [Heat identities and right sides](global_bound.md) · [Third-weight multipliers](data/marked_tree/convex_heat/E3_7_m1.000_p1.060_c2.70_certified.json) · [Wilson multipliers](data/marked_tree/convex_heat/Wilson_7_m1.000_p1.060_c2.70_certified.json)

The vector polynomials \(P_s\) are the negative sums of the \(a_j{}_1F_1(-j;5/2;2x)\), with the additional factor \(-(-1)^j\) on the reciprocal side. The plane polynomials are their counterparts with \(b_j\) and parameter 3. The signed gamma coefficients in the two vector slots start from those of (A),(C). On the primal side subtract \(b_j(S_1-(-1)^jS_{3/2})/2\) and on the reciprocal side subtract \(b_j(S_{3/2}-(-1)^jS_1)/2\). The plane gamma coefficients stay at the original \(2c_2 S_{-1},2c_2 S_4\), where \(c_2=1/(\xi(4)\xi(5))\) for the third weight or \(\pi\zeta(5)/(15\xi(4)\xi(5))\) for Wilson. For the chosen multipliers the new constant is between 65.63370138726 and 65.63370138727 for the third weight, and between 25.07553745838 and 25.07553745839 for Wilson. [Finite construction](check_convex_heat.py)

## Signs on four complete half-lines

Denote a single residual kernel in (1) by \(R(t)\). For \(k=0,1,2\) define \(K_k=e^xt^m x^k(-\partial_x)^k R(t)\), with \(t=x/(p\pi)\). Its recurrence is
\[
 K_{k+1}=(x+m+k)K_k-xK_k' .
\]
The polynomial update sends \(x^j\) to \(x^{j+1}+(m+k-j)x^j\). Since \(S_a'=S_a-S_{a+1}\) and \(x S_{a+1}=1+a S_a\), the same update on \(S_a\) gives \(1+(a+m+k)S_a\). Thus every \(K_k\) is a polynomial plus the original orders of scaled gamma integrals. All three functions are strictly positive for \(x\ge p\pi\). This means \(R>0,R'<0,R''>0\) on \(t\ge1\).

The first verifier uses polynomial translation on each finite cell, with the gamma terms enclosed by their monotone endpoints. For a tail \(x=T+y\) all positive-degree polynomial coefficients are nonnegative and its constant plus all negative gamma terms evaluated at \(T\) is positive. The second verifier builds the Laguerre polynomials by their three-term recurrence. It differentiates the full expression for each kernel in orders one and two, using the two separate formulas for \(x^k(-\partial_x)^k\) acting on \(e^{-x}x^{-m}P\). It bounds curvature of each scaled function between direct upper-incomplete-gamma values at the cell endpoints. Indeed \(S_a''=S_{a+2}-2S_{a+1}+S_a\) decreases and is positive by its Laplace integral. The polynomial second derivative evaluated at \(M+ht\), \(|t|\le1\), has modulus at most the sum of its absolute coefficients. Linear interpolation on a cell of width \(d\) loses at most \(d^2\sup|K_k''|/8\). All endpoint, derivative and polynomial operations in the two verifiers use Arb. Each initial lower endpoint rounds down the physical half-line endpoint. [Independent sign and table checker](audit_convex_heat.py)

## Integer tables and use on a box

At each selected squared norm knot \(i/256\), take \(t_0=\max(1,i/256)\) for vectors and its square root for planes. The exact tangent is
\[
 R(t)\ \ge\ R(t_0)-t_0R'(t_0)+R'(t_0)t,\qquad t\ge1.
\]
With \(U=2^{25}\), store integers \(\alpha\le U e^{-x}(K_0+K_1)/t_0^m\) and \(\beta\ge U e^{-x}K_1/(p t_0^p)\), evaluated at \(x=p\pi t_0\). The resulting bound is \((\alpha-p\beta t)/U\). For vectors the trace representation is exact, and for planes the established positive binary trace majorant bounds \(2t\) from above. Every omitted charge has nonnegative residual by the sign proof. The pair of fixed constants used by the code is rounded below \(B-v_D\) with the original outward comparison endpoints for \(v_D\). This proves the same trace inequality for all nodes in either orientation. [Binary trace support and arithmetic](marked_energy_supports.md)

The independent table calculation evaluates \(x^{-a}\Gamma(a,x)\) and \(x^{-a-1}\Gamma(a+1,x)\) directly. It differentiates \(R\) in \(t\), then checks \(\alpha\le U(R-tR')\) and \(\beta\ge -UR'/p\) at every reachable knot. These checks include the clamped knots. The scalar lookup, exact integer bounds, matrix rounding and final vertex test are the reviewed implementations. In particular every chosen tangent remains valid on a displaced form: the length and area floors along a displacement of length at most \(1/4\) exceed one by the two-eigenvalue argument. A mixture that includes a displacement still carries its box restriction. In the frozen convex7 executable the canonical table is compared entry by entry, including its header values, to the table embedded in the archived source. The two scalar intercepts are embedded as exact hexadecimal binary64 constants. [Table and checks](data/marked_tree/convex_heat/table7/) · [Build manifest](data/marked_tree/builds/convex7.json)
