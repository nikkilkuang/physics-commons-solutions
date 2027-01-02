# The smaller squared systole at a third-weight local minimum

Let \(q=\min(\lambda_1(H)^2,\lambda_1(H^{-1})^2)\). At every ambient local minimum of the third-weight objective, \(q>73/64\). The argument has no upper-height hypothesis on the local minimum.

Write \(F=\widehat E_3\). At a local minimum the three marked Hessian traces for \(+F\) are nonnegative and its marked gradient is zero. Apply the signed objective construction to \(-F\), retaining the signs of the Hessian-trace multipliers for \(+F\). Add the two marked rank-four heat identities at scales \(1,5/4\). They are identities at every metric, in either choice of marked side. The sum of the constant and all resulting charge contributions is at most \(-F\). A lower enclosure for that sum therefore gives an upper bound on \(F\). The marked squared length ranges over the asserted closed bin. The opposite systole floor is its left endpoint. Use the larger of one and the Gauss binary-area floor on either side, since every ambient third-weight minimum is strictly stable. These hypotheses are valid regardless of whether the two systoles tie. [Signed objective and trace signs](local_energies.md) · [Strict stability](least_plane.md) · [Rank-four identities, weights and adverse sums](quotient_heat.md)

## Counting finite adverse charge contributions

Normalize a rank-\(d\) lattice, \(d=4,5\), by a lower bound for its shortest length. Choose a successive shortest projected basis, so every Gram–Schmidt square at row \(i\) is at least \((3/4)^i\), indexing from zero. Indeed a shortest vector in the next projection lifts to a vector in the previous projection with its component on the previous shortest line of magnitude at most half that line length. Its unprojected squared length is at least the previous squared pivot. This gives the adjacent factor \(3/4\) and iterates.

For a squared radius \(r^2\) use the upper integer budget \(m=\lceil G r^2\rceil\). The last triangular coordinate has zero shift. For any preceding coordinate condition on all following integers. Its shift is a real number, reducible modulo one and, on summing over all integers on this row, up to sign into \([0,1/2]\). Subdivide this interval into phases \([a/P,b/P]\), with \(b=a+1\); use \(a=b=0\) on the last coordinate. For the integer \(n\) charge only the lower row cost
\[
 c_i(n,a,b)=\left\lfloor {G 3^i\over 4^i P^2}
       \max(0,nP+a,-nP-b)^2\right\rfloor .
\]
A prefix with no coordinates has bound one at nonnegative budget and zero otherwise. For each additional row sum the preceding prefix bound at \(m-c_i(n,a,b)\) over all \(n\), and maximize over the allowed phase cells. Induction gives an upper count for any actual suffix-dependent shifts. Every summand is nonnegative. After processing the centered last row, an integer upper count \(C\) gives at most \(\lfloor(C-1)/2\rfloor\) nonzero lines counting multiples, since the origin occurs and every nonzero vector has its negative. Below radius one use zero and above radius fourteen use the usual packing envelope. The first version tabulates all budgets with \(G=128,P=12\); the second uses recursive integer counts with \(G=64,P=16\). For the former, the maximum integer magnitude in a contributing row is less than 27 (the last allowed index is four). The loose bound 100 choices per coordinate gives fewer than \(100^5\) in every integer table entry. The second implementation uses Python integers. [Tabulation](local_section_counts.py) · [Recursive calculation](audit_local_section_counts.py)

Insert this line count in the finite radial losses. An ordinary vector slot uses dimension five, and the vectors perpendicular to the opposite mark use dimension four. For marked-side planes containing the line, the area is a multiple of its saturated-plane area. Primitive projected lines correspond to those saturated planes, with \(\sigma_1(j)\) sublattices of index \(j\). Write \(a\) for the area floor, \(q_0\) for the squared systole floor and \(B_d(R)\) for the new upper line count in dimension \(d\). The distinguished count at area \(A\) uses
\[
 \sum_{j\le A/a}\sigma_1(j) B_4(A/(ja)).
\]
The ordinary count, allowing all planes, uses
\[
 \sum_{j\le R} j B_5(R/j)B_4(A/(ja)),\qquad
 R=\sqrt{2A/(\sqrt3 q_0)} .
\]
For the latter take the first reduced basis vector to be \(jv\) with \(v\) primitive. Orthogonal projection off \(v\) has minimum at least \(a/|v|\). There are at most \(j\) inequivalent lifts modulo \(jv\) for a projected vector, with the two independent sign choices already identified. Each count is an upper bound, so its minimum with the previously proved envelopes is available. The infinite radial remainder retains the original analytic bound. The elementary rank-four Poisson relations, their Möbius weights, the Bernstein rectangle losses and the incomplete-gamma replay are those of the marked-line proof. [Counting proof and radial remainder](quotient_heat.md) · [Scaled calculation](quotient_heat_loss.py) · [Unscaled calculation](audit_quotient_heat.py)

## Closed interval join

The previously established local bound gives \(q>9/8\), and the unconditional lower bound gives \(F>68.3100654568\). Mark the side attaining \(q\). On the entire interval \([9/8,73/64]\), the primary and second upper bounds on \(F\), rounded upwards, are respectively **67.919681 and 68.102725** for the primal mark and **67.935704 and 66.496317** for the reciprocal mark. The latter use the original packing counts. The independent primal half-bin cover also gives upper bounds below 68.116 on \([9/8,145/128]\) and below 68.090 on \([145/128,73/64]\) in both implementations. The right endpoint is included in each argument. All contradict the unrestricted lower bound. [Rational join and exact triangular sample checks](check_local_height_join.py) · [Certificate files and exact recorded upper bounds](data/quotient_heat/local_height/join_73.json) · [Unrestricted strict lower endpoint](quotient_heat.md)

## Separate bound on the reciprocal squared systole

Let \(q=\lambda_1(H)^2\) and \(q^*=\lambda_1(H^{-1})^2\) in the physical orientation of (1.9). At every ambient local minimum of \(\widehat E_3\),
\[
                   q>73/64,\qquad q^*>37/32.
\]
The earlier closed comparison gives \(q,q^*>73/64\). If \(q^*\le37/32\), mark a shortest line in the reciprocal lattice. For this mark the signed heat functional above requires its squared length in \([73/64,37/32]\), the opposite squared systole at least \(73/64\), and both plane areas at least one. The hypotheses are simultaneous even if the primal shortest squared length is smaller than the marked one. Indeed angular constraints on other vectors on the marked side use shortestness within that side. Cross-lattice constraints use integral pairing and the separate opposite floor.

The primary calculation gives \(F\le68.299966\) and the independently assembled residuals give \(F\le67.744289\), both rounded outward. Even the larger bound contradicts the unrestricted lower bound \(F>68.3100654568\). This argument uses the degree-ten heat and degree-seven rank-four terms at scales 1 and 5/4. Their coefficients multiply the original Hessian traces with the minimum sign. Only the scalar objective has sign reversed. The code checks the full closed reciprocal bin and the opposite physical slot explicitly. [Oriented checker](check_oriented_local_systoles.py) · [Both calculations](data/quotient_heat/local_height/oriented/reciprocal.json) · [Independent global lower bound](quotient_heat.md)
