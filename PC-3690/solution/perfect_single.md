# Excluding part of either single A₅ perfect chart

Let \(G=H^{-1}\) and let \(q_M=\min_{v\in\mathbb Z^5\setminus\{0\}}M[v]\). Suppose \(L=H\) or \(G\) belongs, after an integral basis change, to the perfect cone of the minimum-one form \(P\) of type \(A_5\). At a global minimizer of either objective one must have \(q_{L^{-1}}<21/16\). This restriction also applies to any ambient local minimum in the corresponding comparison sublevel.

Assume the opposite. Both metrics have squared systole at least \(a=69/64\) for the third weight or \(a=71/64\) for Wilson by [the axial test](axis_derivation.md). Set the two vector floors to \(a\) on the chart side and \(21/16\) on the opposite side. Each plane-area floor on a side with vector floor \(q\) is \(\max(513/512,\sqrt3 q/2)\) by [sublattice stability](stability.md) and binary Gauss reduction. Each of the four certified rational functionals obtained from (J) and (K) in [the global bound](global_bound.md) writes the objective as a scalar offset and four nonnegative residual sums under these assumptions. The scalar argument \(t\) is squared vector length in degree \(p=1\) and area in degree \(p=2\). If \(R_s(x)\) is its scaled residual, the physical summand is \(f_s(t)=e^{-p\pi t}R_s(p\pi t)/t^{p-1}\).

Take a primitive unoriented shell of reference squared norm \(b\) and cardinality \(N\) in exterior degree \(p\). Its members at the variable metric have arguments \(t_i\). Along each primitive direction retain the contributions
\[
  g_s(t_i)=\sum_{j=1}^4 w_j f_s(k_jt_i),
  \qquad
  (k_j,w_j)=(j^2,1)\ (p=1),\quad (j,\sigma_1(j))\ (p=2).
\]
For planes this counts the index-\(j\) sublattices of the saturation. The directions, their multiples and the four slots are disjoint in the corresponding counting measures. All discarded contributions are nonnegative.

Write \(d=\det P=3/16\), \(X=P^{1/2}LP^{1/2}\) and \(Q=21/16\). The trace of \(X\) is at most \(5/Q\). In a direct slot use the primitive shells of \(\wedge^pP^{-1}\), \(k=p,c=1\); in the opposite slot use those of \(\wedge^pP\), \(k=5-p,c=1/d\). The exact moment identities in [the perfect-domain comparison](perfect_comparison.md) carry over to primitive shells by subtracting the scalar multiples in increasing norm order. They imply **the same mean parameter for every primitive shell in a slot**,
\[
 \frac{1}{N}\sum_i t_i^p=b\mu,
 \qquad
 \mu=c\,\frac{\operatorname{tr}(\wedge^k X)}{\binom5k},
 \qquad m_-=c d^{k/5}\le\mu\le m_+=c/Q^k .
\]
The lower bound is geometric mean, and the upper one is the elementary symmetric mean inequality. For every member \(t_i^p\) lies in \(bc[z_-,z_+]\), where the two outer endpoints enclose all solutions of
\[
  k z^{1/k}+(5-k)(d/z)^{1/(5-k)}\le5/Q .
\]
Intersect this interval with the physical floors above.

For each retained shell choose a (signed) slope \(B\) and a lower intercept \(I\) that verify
\[
   N g_s(t)\ \ge\ I+B\left(\frac{t^p}{b m_+}-1\right)
\]
throughout its interval. Averaging over that shell and summing these lines gives a lower bound affine in the *single* \(\mu\). Evaluate at both endpoints \(m_-,m_+\), take their minimum, and then take the maximum with zero for this slot. Add the four slots and the offset. No matching of two different perfect-domain charts occurs. In the files the selector 01 applies the direct formula to both \(H\) slots and the complementary formula to both \(G\) slots. The selector 10 reverses those roles.

[conditional_perfect.py](conditional_perfect.py) bounds all four summands from below on each dyadic physical cell of width \(1/1024\), with an infinite residual tail certified separately. For \(t\ge8\) the supporting line is compared with zero at both ends of its admissible support. The slopes are exact dyadics from the binary64 proposals. Lower intercepts are rounded outwards. The signed polynomial multipliers suggested by the optimizer are read as decimal rationals and their four half-line signs are certified after repair. The assembled lower values, before rounding down to the displayed precision, are recorded in the [four-chart calculation](data/perfect_single_checks.progress).

| Objective | Chart on \(H\) | Chart on \(G\) | Upper comparison |
|---|---:|---:|---:|
| \(\widehat E_3\) | 69.07569897 | 69.15371582 | 68.831070127 |
| \(\mathcal E_{(1,0)}\) | 26.34259351 | 26.32583080 | 26.231529092 |

An independent replay computes the allowed product endpoints with rational arithmetic. Writing \(z=d^{k/5}u^{k(5-k)}\) changes the endpoint test into \(d(ku^5+5-k)^5\le(5/Q)^5u^{5k}\). It inverts the index weights by Dirichlet convolution, bounds each line directly on its own interval and lowers each intercept by \(2^{-30}\). This gives 69.07569889, 69.15371575, 26.34259344 and 26.32583072 after rounding down. Keeping just the single direct vector slot still suffices in all four cases. All four strict gaps exclude the hypothesized points. [Replay](data/perfect_single_review.json)
