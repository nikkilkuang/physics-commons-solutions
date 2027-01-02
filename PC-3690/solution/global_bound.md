# A lower bound on the unrestricted Wilson minimum

On the entire fourteen-dimensional space, in the subtraction scheme (2.12), the global minimum satisfies
$$
  25.94301353498 < \min_H \mathcal E_{(1,0)}(H)
  < 26.231529092. \tag{I}
$$
The upper bound is the certified value at D₅. The lower bound combines two exact Fourier identities with univariate sign certificates. The multipliers in data/lower_Wilson_19.json are rational numbers. They work for each lattice, including lattices without any stabilizer beyond the scalar group. The gap in (I) leaves the identity of the global minimizer undetermined.

Write \(G=H^{-1}\). For each of \(H,G\) use a vector measure counting each nonzero integer vector up to sign, including multiples, at \(x=\pi Q\), and a plane measure counting every rank-two sublattice at \(y=2\pi A\). The latter includes each index-\(j\) plane in a saturation separately. Let \(V_M(f)=\sum_v f(x)e^{-x}\) and \(W_M(f)=\sum_L f(y)e^{-y}/A\). Denote by \(S_b(x)=e^xJ_b(x)\) the scaled kernels, and put
$$
  P_{j,d}(x)=\sum_{h=0}^j\frac{(-2)^h{j\choose h}}{(d)_h}x^h,
  \qquad \epsilon_j=(-1)^j .
$$
Here \((d)_h=d(d+1)\cdots(d+h-1)\). All these polynomial coefficients are rational for the two values of \(d\) used below.

## Two exact linear constraints

Let \(D_P=P(-\partial_t)|_{t=1}\). It sends \(e^{-tx}\) to \(P(x)e^{-x}\). For \(P=P_{j,d}\),
$$D_P\{t^{-d}e^{-x/t}\}=\epsilon_j P(x)e^{-x}.$$
This can be checked for the finite list \(0\le j\le19\) by a rational recurrence. If the polynomial after \(h\) differentiations with \(-\partial_t\) is \(Q_h(X)\), with the factor \(t^{-d-h}e^{-X}\) removed and \(X=x/t\), then \(Q_{h+1}=(d+h-X)Q_h+XQ'_h\), \(Q_0=1\). The exact checks, including constant factors, are in check_functional.py. Each differentiated lattice sum converges uniformly on a neighborhood of one by exponential decay. Applying this identity to vector Poisson summation gives
$$ V_H(P_{j,5/2})-\epsilon_jV_G(P_{j,5/2})=(\epsilon_j-1)/2. \tag{J}$$

For the binary relation, write \(W_M(t)=\sum_L e^{-ty}/A\) in this paragraph only. The small-\(t\) identity above (B), with \(I_M(t)=4W_M(t)/t\), reads
$$ W_H(t)-t^{-3}W_G(1/t)=\frac{\pi}{12}(t^{-4}-t)+\tfrac12t^{-3}F(G,1)-\tfrac12F(H,1).$$
Now use \(D_{P_{j,3}}\). It sends 1 to 1, \(t^{-3}\) to \(\epsilon_j\), \(t\) to \(1+2j/3\) and \(t^{-4}\) to \(\epsilon_j(1+2j/3)\). The last two identities follow by substituting the polynomial coefficients; they too are checked exactly. Since
$$F(H,1)=-5/6+V_H(S_1)+V_G(S_{3/2}),$$
the resulting plane constraint, with vector terms on the left, is
$$
\begin{aligned}
 W_H(P_{j,3})-\epsilon_j W_G(P_{j,3})
 &+\tfrac12 V_H(S_1-\epsilon_j S_{3/2})
 +\tfrac12 V_G(S_{3/2}-\epsilon_j S_1)\\
 &= (1-\epsilon_j)\left[5/12-(\pi/12)(1+2j/3)\right].
\end{aligned}\tag{K}
$$
The vector and plane measures and their weights here agree with (A)–(C), so (J),(K) can be subtracted from the objective without any change depending on the metric.

## Pointwise positivity certificate

Put \(u=\zeta(5)/\xi(5)\), \(w=\pi\zeta(5)/(15\xi(5)\xi(4))\). From (A),(C) the four kernels of the objective in the order \(V_H,V_G,W_H,W_G\) are
$$
uS_{5/2}+w(S_1-S_{3/2}/4),\quad
uS_0+w(S_{3/2}-S_1/4),\quad
2wS_{-1},\quad 2wS_4 .
$$
Its extra constant is \(C=u(-1/5-c)+w[-5/8-\xi(2)(1/5+c)-\xi'(2)]\), with \(c=(\gamma-\log(4\pi))/2\). For each j subtract \(a_j\) times the left of (J) and \(b_j\) times the left of (K) from these kernels. Take the first 20 rational multipliers in the certificate for the \(a_j\) in increasing order and the last 20 for \(b_j\). The value of the objective identically equals the four residual sums plus
$$
 B=C-\sum_{j\text{ odd}}a_j+
 \sum_{j\text{ odd}}b_j\left[5/6-(\pi/6)(1+2j/3)\right].
$$
Arb gives \(B=25.943013534988969595488559865153\) with error below \(3\cdot10^{-31}\). It suffices to prove nonnegativity of the residual kernels for every positive real argument.

Each residual equals a rational polynomial plus a linear combination of \(S_b\), with interval coefficients from the normalizations. Since \(S_b(x)=\int_0^\infty (1+t)^{b-1}e^{-xt}dt\), it decreases with \(x\) and increases with \(b\). On a finite interval, take the endpoint giving the lower value for each signed term. At the first interval abutting zero, absorb a negative lower-order coefficient into a positive coefficient of higher order, then use the upper endpoint. For the polynomial, expand about a dyadic center and bound its variation by the sum of the absolute Taylor coefficients times powers of the larger outward-rounded distance to an endpoint. The code uses synthetic translation with outward-rounded Arb coefficients. It bisects until each interval lower bound is positive. On \([T,\infty)\) translate the rational polynomial by the positive integer \(T\) and check all its positive-degree coefficients nonnegative. Its constant term dominates the possible negative kernel contributions bounded at \(T\). The four degree-19 covers have respectively 187, 173, 193 and 354 accepted finite intervals. The translations, full rational coefficient list and positive minima of the interval lower bounds are reproducible using verify_spectral.py. The floating linear program in spectral_bound.py proposes coefficients; the rational and Arb checks suffice to prove (I).

## A small reduced domain for global competitors

Assume \(\mathcal E_{(1,0)}(H)\le\mathcal E_{(1,0)}(D_5)\). Each individual nonnegative residual contribution is then at most \(26.231529092-B\). The same interval verifier proves that the primal vector residual, including its factor \(e^{-x}\), exceeds this gap whenever \(0<x\le1.009\pi\); the dual one exceeds it for \(0<x\le0.995\pi\). It subtracts the upper bound \((26.231529092-B)e^r\) from the scaled kernel lower bound on each interval \([l,r]\). In particular the shortest squared lengths of a global competitor satisfy \(q_H>1.009\), \(q_G>0.995\).

For completeness the resulting diagonal bound can be derived without a sharp Hermite constant. Write \(c_0=2/\sqrt3\). In a rank-\(m\) lattice of covolume \(D\), successive projected shortest lengths \(d_i\) satisfy \(d_{i+1}\ge d_i/c_0\) by nearest-plane reduction. Their product is \(D\), giving \(\lambda_1^2\le c_0^{m-1}D^{2/m}\), also for the dual. Hence \(\lambda_1\lambda_1^*\le c_0^{m-1}\). For a primitive prefix of length \(k\) in a Minkowski basis, its covolume is at least \(q_H^{k/2} c_0^{-k(k-1)/2}\) by the same inequality applied to its rank-\(k\) lattice; use 1 for \(k=0\). Its orthogonal projection quotient has the reciprocal covolume, and the dual of that quotient is a sublattice of the full dual. With \(m=5-k\), a shortest projected vector thus has squared length at most
$$
 M_k=\min\left( c_0^{2(m-1)}/0.995,\;
 c_0^{m-1}[1.009^{k/2} c_0^{-k(k-1)/2}]^{-2/m}\right).
$$
Lift this primitive vector and size-reduce along the prefix. Its squared length is at most \(M_k+\tfrac14\sum_{i=1}^kH_{ii}\), since preceding projected squared lengths are bounded by their basis lengths squared. By the shortest-extendible-vector property this is also an upper bound for \(H_{k+1,k+1}\). The five-step recurrence in spectral_checks.json gives \(H_{ii}<4\) for all five diagonals of any such Minkowski-reduced competitor. This small cutoff concerns the Wilson sublevel through D₅. The all-stationary-point cutoff (H) also applies to higher critical values.
