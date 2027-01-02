# Excluding the entire A₅ perfect cone at a global minimum

Suppose that either objective achieves its unrestricted minimum at a determinant-one form H. Neither H nor its inverse belongs to any integral translate of the closed A₅ perfect cone, with the cone restricted to positive definite matrices. Thus the two remaining possible cone types for each metric are D₅ and A₅⁺². [Squared-systole floor](polarized.md) · [Upper cutoff in the A₅ chart](perfect_single.md)

## The terminal pair

Let L be the metric in the A₅ cone, let q be its squared systole and let r be the squared systole of its inverse. The A₅ root basis B has columns e_i−e_6, 1≤i≤5. The minimal vectors for P=BᵀB/2 are the preimages v_ij of e_i−e_j. Write L as the sum of c_ij v_ij v_ijᵀ over the fifteen edges of the complete graph on six vertices, with c_ij≥0. Positive definiteness says that the subgraph of positive edges is connected. Changing integral basis in the original lattice transports this whole construction. In these coordinates, an integral potential modulo constants is specified by u=Bᵀa, with a chosen integral and a_6=0. Its squared length is
$$
  L[u]=\sum_{i<j}c_{ij}(a_i-a_j)^2 .
$$
In particular the squared lengths of the six singleton potentials are the weighted degrees z_i. Each is at least q. On the dual side w corresponds to an integral injection b=Bw of sum zero. For example, by Cauchy–Schwarz in the mutually dual metrics,
$$
      |a^t b|^2=|u^t w|^2\le L[u]L^{-1}[w].
$$
Choose w to attain r. Testing the singleton indicators gives |b_i|²≤r z_i. More strongly, for any subset S test its indicator. The resulting inequality is
$$
      \left|\sum_{i\in S}b_i\right|^2\le r\,\mathrm{cut}(S) .
$$
The trace identity 5=tr(L⁻¹L)=Σ c_ij L⁻¹[v_ij] bounds the total conductance by 5/r. Hence Σ z_i≤10/r. If s is the sum of the positive entries of b, take both the positive and negative supports as cuts. Each cut capacity is bounded by the sum of the degrees on its own support. These supports are disjoint, so 2s²≤10. If s=2, the entire support has at most four vertices. At least two other vertices then have degrees at least q, giving 8/r+2q≤10/r. But both squared systoles exceed 39/32 at a putative competing minimizer. It follows that s=1 and b=e_i−e_j for some distinct pair of terminals. The six singleton directions are primitive and distinct modulo sign in the quotient by constant potentials. Two pair with this mark with absolute pairing one, and the other four pair to zero. Zero edge weights do not alter this conclusion.

## Six compulsory residual sums

Use orientation o=0 when the marked inverse of the chart metric is H, and o=1 when it is H⁻¹. Let r∈[l,h], let q₀=39/32, and denote the residual polynomials in the projected square m by R_s(x,m), with the physical exponential divided out as in the polarized bound. The positive weights for the vector slots are exp(−x), x=π times the squared length. Write C for the functional's exact scalar term. At a qualifying minimum the objective is at least the scalar plus the four residual sums. The sign certificates apply to all charges except the three explicit multiples of the chosen marked vector. Its known contribution, including the scalar, is
$$
  M(r)=C+\sum_{n=1}^3 e^{-\pi n^2r}R_o(\pi n^2r,1).
$$
For a singleton of squared length z put
$$
  V_k(z,r)=\sum_{n=1}^3 e^{-\pi n^2z}
            R_{1-o}(\pi n^2z,k^2/(rz)),\qquad k=0,1.
$$
The squared angular projection is unchanged by multiplication by n. These eighteen vector contributions lie in the other counting measure, on six different lines. All remaining charges, including all planes, can be discarded by their verified signs. There are no assumed multiplicities for additional shortest vectors.

Choose two slopes b_1,b_0 and intercepts a_1,a_0 on each closed r-interval such that V_k(z,r)≥a_k+b_k z on the admissible singleton range. This range is contained in [q₀,10/l−5q₀]. Since Σ(z_i−q₀)≤10/l−6q₀, one obtains
$$
 F\ge \inf_{l\le r\le h}M(r)+2(a_1+b_1q₀)+4(a_0+b_0q₀)
           +\min(0,b_1,b_0)(10/l-6q₀).
$$
The optimizer proposes the two slopes and the multipliers of the heat identities, the stationary first derivative and the three Hessian traces. Every lower intercept and scalar comparison is checked on closed intervals. The chart-side vector floor is q₀. Its plane-area floor uses both the previously proved comparison-sublevel floor 513/512 and binary reduction with q≥q₀. [Residual derivation](polarized.md) · [Primary verifier](graph_singletons.py)

Six adjacent original intervals cover [39/32,21/16] for each objective and orientation. For each interval the primary computation verifies the signs out to infinity in all four slots and splits r into sixteen parts. For V₁ it takes Bernstein controls in 1/r, after incorporating z to the negative angular power. In z a linear chord loses at most its supremum second derivative times the squared cell width divided by eight. The table uses an outward bound on this loss at each angular power. The marked terms use the same interpolation remainder. Exact rational summation then gives the four lower endpoints in the second column of the table. The directed replay rebuilds all four unbounded sign tests, checks V_k≥a_k+b_k z after lowering each intercept by 1/64000, and bounds M by direct interval evaluation. The replay bisects z independently of the first mesh and uses upper incomplete gamma functions. [Implementation](graph_certificate.py) · [Replay](check_graph_minima.py)

| Objective and marked metric | Primary lower bound | Replay lower bound |
|---|---:|---:|
| Ê₃, H | 68.8347160 | 68.8345165 |
| Ê₃, H⁻¹ | 68.8417532 | 68.8415707 |
| Wilson, H | 26.2325098 | 26.2323936 |
| Wilson, H⁻¹ | 26.2322915 | 26.2321795 |

All entries are rounded down. Each exceeds its reference upper endpoint, respectively 68.831070127 and 26.231529092. For r≥21/16 the earlier chart estimate already gives the strict value comparison, and the systole floor excludes r≤39/32 for a competitor. This proves the exclusion. The lower bounds in the table apply under the conditional hypotheses of their intervals. [Complete census](data/graph_six_review/census.json)
