# A full-space bracket for the minimum of the Λ₃ series

The renormalized series in (2.12) satisfies
$$
68.04311611121<\min_H\widehat E_3(H)<68.831070127. \tag{L}
$$
The upper bound is the certified value at D₅*. Every competitor with value at most that of D₅* has shortest squared lengths greater than 0.989 and 1.012 for H and H⁻¹ respectively. The bracket controls the global value; it does not classify all ambient local minima.

## A moving split near a short primal vector

Let \(q=\min_{v\ne0}H[v]\), \(G=H^{-1}\), and \(\Xi=\xi(4)\xi(5)\). Split the binary Mellin integral for M=G at an arbitrary \(T>0\) in place of 1. In the proof of (B) the powers of the two radial lower-rank terms become \(T^{2s-4}/(2s-4)\) and \(-T^{2s-1}/(2s-1)\). The pole term is \(\xi(2)T^{2s-5}/(2s-5)\). Direct integration and the subtraction in (2.12) give
$$
\begin{aligned}
 \Xi\widehat E_3={}&C(T)+
 \sum_{v\in H/\pm}\left[TJ_1(\pi Q)-\tfrac14T^4J_{3/2}(\pi Q)\right]
 +\sum_{v\in G/\pm}\left[TJ_{3/2}(\pi Q)-\tfrac14T^4J_1(\pi Q)\right]\\
 &+\sum_{L\subset G}\frac{2T^4}{A}J_4(2\pi A T)
 +\sum_{L\subset H}\frac{2T}{A}J_{-1}(2\pi A/T),\\
 C(T)={}&-\tfrac56(T-T^4/4)+\xi(2)(\log T-T^5/5-c)-\xi'(2).
\end{aligned}\tag{M}
$$
Here \(Q\) and \(A\) are squared vector length and area in the indicated metric. The vector sums omit zero. The area sums count all binary sublattices. One can choose T after specifying H since (M) is an identity for each positive T.

The elementary bound
$$
\frac{J_{3/2}(\pi Q)}{J_1(\pi Q)}
 =1+\frac{e^{\pi Q}\operatorname{erfc}(\sqrt{\pi Q})}{2\sqrt Q}
 \le 1+\frac1{2\sqrt Q}
$$
follows from the Gaussian integral for the scaled complementary error function. If \(q\le1\), choose \(T=q^{1/6}\). Every primal vector summand is at least \((5/8)T J_1(\pi Q)\). Indeed \(T^3(1+1/(2\sqrt Q))/4\le(\sqrt q+1/2)/4\le3/8\). All dual vector and plane summands are positive. If \(q\le1/16\), let \(w_0=-\log q\), and retain just one shortest vector. This gives
$$
 \Xi\widehat E_3\ge -\tfrac56-\xi(2)(1/5+c)-\xi'(2)
 -\xi(2)w_0/6+\frac{5e^{-\pi/16}}{8\pi}e^{5w_0/6}.\tag{N}
$$
The right side exceeds \(68.831070127\,\Xi\) at \(w_0=\log16\) and has positive, increasing derivative thereafter, as checked in check_e3_bound.py. This also proves coercivity uniformly in a collapsing shortest vector, independently of torus Fourier error estimates.

Once \(q\ge1/16\), take \(T=1\). Every primal vector kernel is positive by the same ratio bound, and every dual kernel is positive since \(J_{3/2}\ge J_1\). On \(1/16\le q\le0.56\), the constant plus one shortest primal contribution exceeds \(68.831070127\,\Xi\). The check subdivides the interval and uses the decreasing functions \(J_1,J_{3/2}\) at their respective adverse endpoints. The dual kernel \(J_{3/2}-J_1/4\) is decreasing by its positive integral density. At dual squared length 0.63 it too already forces the value above the comparison threshold. Thus every competitor for the global minimum has \(q_H>0.56\), \(q_G>0.63\). A Gauss-reduced basis in either metric also gives \(A\ge(\sqrt3/2)q_M\) for every binary sublattice.

## Conditional polynomial certificate

Apply (J),(K) from global_bound.md with objective coefficients \(u=0,w=1/\Xi\). The preceding geometric step puts the four radial arguments respectively above the dyadic numbers 1.75, 1.96875, 3, 3.375. The certificate requires positivity only on those half-lines. Its 40 exact rational multipliers and the finite-cover results are in data/lower_E3_compact_19.json. verify_spectral.py makes the same polynomial, kernel and infinite-tail checks as for (I), now with 252, 257, 347 and 695 finite intervals. The metric-independent lower term is \(68.04311611121979307192834169504\) with error below \(3.2\cdot10^{-30}\). Every point outside the comparison sublevel already exceeds this number; consequently (L) holds on the entire moduli space. Finally, applying the individual residual test as in the Wilson proof, up to \(0.989\pi\) and \(1.012\pi\), proves the stated sharper systoles. Both certificates concern this specific finite-part convention.
