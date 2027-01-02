# The shortest squared lengths on the two comparison sublevels

Let \(F\) denote either \(\widehat E_3\) or the Wilson coefficient, and let \(v\) denote its value at \(D_5^*\) or \(D_5\), respectively. Then
\[
 F(H)\le v \quad\Longrightarrow\quad
 \min(q_H,q_{H^{-1}})>33/32 .
\]
If also \(dF(H)=0\), the lower bound improves to **19/16**. Both conclusions refer to the whole fourteen-dimensional quotient. The stationary assertion includes a minimum on any whole finite-group fixed locus. The ambient gradient is fixed by the group, so a vanishing restricted derivative gives a vanishing ambient gradient. [Attainment and the fixed tangent](stationary_centers.md)

Write \(q=\min(q_H,q_{H^{-1}})\). The closed comparison sublevel already forces every proper primitive covolume to exceed \(513/512\), hence \(q>1\). Mark a vector of squared length \(q\) in one of the lattices attaining this minimum. On a closed bin \([l,h]\) containing \(q\), the other lattice has squared systole at least \(l\). In particular each squared vector length is at least \(l\), and each plane area in either lattice is at least \(\max(513/512,\sqrt3\,l/2)\). Indeed a Gauss-reduced shortest pair in a binary lattice of squared minimum at least \(l\) has lengths squared \(a,b\ge l\) and inner product of magnitude at most \(a/2\), giving squared area at least \(3ab/4\). The primitive floor also applies to every multiple. [Sublevel stability](stability.md)

Use the scalar and polarized heat identities of the earlier full-space bound, with finite rational coefficients. Every projected derivative of a *heat identity* is still an identity at every metric. The last four coefficient slots multiply the axial first derivative of the objective and three second-derivative traces. In the pointwise records all four coefficients vanish exactly. In the stationary records the last three vanish exactly and the axial first derivative is zero at the point under consideration. The remaining terms give the original energy as the scalar offset plus four residual sums. Projection of a charge on the mark is restricted by the integral pairing, Gauss length, wedging and contraction as derived in the polarized calculation. Remove the first three multiples of the marked vector, up to sign, and bound their contribution on the entire closed bin. Every other summand is nonnegative by the radial and angular certificate. This gives the numerical lower bounds below while imposing only the hypotheses just stated. [Projection formula and full sign argument](polarized.md)

Both orientations are retained for every objective on every interval \([i/64,(i+1)/64]\). The pointwise cover uses \(64\le i<66\) and the stationary cover uses \(64\le i<76\). Each opposite-length input equals \(i/64\). Reading the saved coefficients as exact decimal rationals checks the zeros in the final slots. The primary verifier encloses each radial coefficient before angular Bernstein subdivision. The second verifier transforms the entire angular ordinate first and takes its two direct incomplete-gamma values and a radial second-derivative allowance. Both also certify the full infinite residual tails. The table gives the number of independently replayed witnesses and the least lower endpoint rounded down.

| Hypothesis | Objective | Witnesses | Independent radial cells | Independent angular cells | Energy lower endpoint |
|---|---|---:|---:|---:|---:|
| Pointwise | Third weight | 4 | 1,831 | 4,139 | 68.8313188124 |
| Pointwise | Wilson | 4 | 1,750 | 3,970 | 26.2316849492 |
| Stationary | Third weight | 24 | 13,223 | 30,442 | 68.8310829026 |
| Stationary | Wilson | 24 | 11,820 | 27,545 | 26.2316454075 |

These lower endpoints exceed the corresponding upper enclosures 68.831070127 and 26.231529092. Hence no point satisfying the specified hypothesis can have its smaller squared systole in the corresponding closed union of bins. [Certificates and census driver](stationary_systoles.py) · [Pointwise census](data/pointwise_systole_66.json) · [Stationary census](data/stationary_systole_76.json) · [Values at the D orbits](hessians.md)
