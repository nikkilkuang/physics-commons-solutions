# An upper bound at every ambient local minimum of the third-weight series

Put \(F=\widehat E_3\) in the subtraction convention (2.12), and let \(q\) be the smaller of the shortest squared lengths of the determinant-one metric and its inverse. At every ambient local minimum,
\[
                         q>9/8,\qquad 68.2850622743<F<73.5.
\]
The upper bound applies to possible minima of arbitrarily large a priori energy. The strict lower endpoint is the previously reviewed unrestricted lower bound. [Lower endpoint](polarized.md)

Fix a shortest line on the side attaining \(q\), with unit direction \(e\). Consider a closed bin \(l\le q\le h\). On the opposite side the shortest squared length is at least \(l\). On either side a Gauss-reduced basis \(u,v\) of any binary sublattice satisfies \(a=\lVert u\rVert^2\le\lVert v\rVert^2\) and \(|u\cdot v|\le a/2\). Its area is at least \(\sqrt3 a/2\ge\sqrt3 l/2\). This bound is unconditional in energy and covers imprimitive sublattices.

Let \(w_s\) denote the positive exponential and area weights of the four charge sums, \(f_s\) their scaled kernels for positive \(F\), and \(C\) its scalar offset. Write \(I_i\) for the heat identities, their polarized derivatives, and the stationarity identity in the marked direction. Their charge kernels \(g_{is}\) have sums \(b_i\) as derived in the polarized proof. The three trace kernels \(h_{js}\) sum to real values \(T_j\ge0\) at the assumed ambient minimum. They are traces of the Hessian of \(F\) in the axial, shear and transverse subspaces. With rational multipliers \(d_i\) and \(v_j\ge0\), set
\[
 B=-C+\sum_i d_i b_i,\qquad
 R_s=-f_s-\sum_i d_i g_{is}-\sum_j v_j h_{js}.
\]
The exact relation \(B+\sum_s\sum w_s R_s=-F-\sum_j v_j T_j\le-F\) proves the needed direction of the inequality. The code constructs the stationary and Hessian kernels before negating the energy kernels and the scalar term. [Trace formulas](axis_derivation.md) · [Polarized identities and projection ranges](polarized.md) · [Construction](polar_heat.py)

Remove the first three positive multiples of the marked vector modulo sign. The remaining same-side parallel vectors have squared length at least \(16q\). Every scalar and angular nonnegativity check uses the binary floor just derived. In particular, for a nonparallel vector of squared length \(t\), \(e^t P e\le1-(\sqrt3 l/2)^2/(qt)\). For a same-side plane not containing the mark, wedging its bivector with the marked vector gives the corresponding opposite-area constraint. Opposite vectors have the integral pairing restriction and opposite planes have the contraction restriction as in the cited derivation. Once the four remaining residual sums have nonnegative kernels, minus the energy is bounded below by
\[
 B+\sum_{n=1}^3 e^{-\pi n^2 q}R_o(\pi n^2 q,1).
\]
The preliminary verifier proves this on the whole bin and checks the four half-lines by tensor Bernstein bounds. The separate replay uses incomplete-gamma endpoint values, the curvature of each angular ordinate, and separate radial and angular subdivisions. The two implementations share the formal kernels. [Primary driver](cover_local_ceiling.py) · [Replay](check_polar_survey.py)

The existing axial proof gives \(q>69/64\) for every ambient local minimum. At the other end the rank-five Bergé–Martinet inequality gives \(q\le\sqrt2<91/64\); this upper bound also follows from the earlier perfect-cone calculations. For each orientation and each \(i=69,70,71\), the closed bin \([i/64,(i+1)/64]\) gives an upper bound below 68.28. Since every value of \(F\) exceeds 68.2850622743, these six certificates exclude \(q\le9/8\). For each orientation all nineteen subsequent closed bins \(72\le i\le90\) have upper bound below 73.5. Their opposite floor is always their own lower endpoint, so the enumeration also covers a tie. Some broad bins failed the tighter target of 73. The successful witnesses for the affected bins are in the 73.5 directory. [Previous systole bounds](axis_derivation.md) · [Product endpoint](dual_peak.md) · [Rational coverage check](check_local_ceiling.py) · [Certificate census](data/local_ceiling_census.json)
