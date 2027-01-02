# Variational constraints from a shortest vector

Choose the shorter of the shortest squared lengths of \(H\) and \(G=H^{-1}\), denoted by \(q\). Write \(L\) for the corresponding unit-covolume lattice, \(L^*\) for the other one, and \(u\in L\) for a shortest vector. This vector is primitive. Set \(e=u/\sqrt q\). There are two possible orientations relative to the primal lattice in (A)–(C). The certificates treat them separately.

## Axial derivatives

For a vector or plane charge let \(P\) be the Euclidean orthogonal projector on its real span, \(p=\operatorname{rank}P\in\{1,2\}\), and \(m=e^tPe\). Use the variables of (J),(K), namely \(x=\pi Q\) for a vector of squared length \(Q\), and \(x=2\pi A\) for a plane of area \(A\). A summand consists of \(e^{-x}f(x)\) for a vector and \(e^{-x}f(x)/A\) for a plane. Each radial function \(f\) is a polynomial or a linear combination of the scaled kernels \(S_b=e^xJ_b\).

Deform the metric of \(L\) by \(\exp(tS)\) in its physical orthonormal frame, with \(S=S^t\), \(\operatorname{tr}S=0\), and its dual by \(\exp(-tS)\). Use \(\sigma=+1\) for \(L\) and \(-1\) for \(L^*\). The squared charge volume changes by the determinant of the compression of \(\exp(\sigma tS)\) to the range of \(P\). Its first and second logarithmic derivatives at zero are \(\sigma\operatorname{tr}(PS)\) and \(\operatorname{tr}(PS(I-P)S)\), by differentiation of the log determinant at identity. The variable \(x\) is proportional to the squared volume to the power \(1/p\). Put
\[
 D_pf=x(f'-f)-(p-1)f .
\]
The first and second variations of a summand, divided by its positive measure weight at the base point, are
\[
 \frac{\sigma\operatorname{tr}(PS)}pD_pf,\qquad
 \frac{(\operatorname{tr}(PS))^2}{p^2}D_p^2f+
 \frac{\operatorname{tr}(PS(I-P)S)}pD_pf .
\]
The recurrences \(D_pS_b=-1-(b+p-1)S_b\) and \(D_px^h=(h-p+1)x^h-x^{h+1}\) follow by integration by parts and direct differentiation. The packing majorants in hessians.md justify termwise variation of these exponentially decaying sums on a neighborhood of every positive metric.

Apply the first variation with \(S=ee^t-I/5\) to each of (J),(K). This gives equalities with zero constant and common multiplier \(\sigma(m-p/5)/p\) on \(D_pf\). At a stationary point the same first variation of the objective vanishes. At a local minimum each restriction of its Hessian is positive semidefinite. Use three orthogonal subspaces of the fourteen-dimensional tangent, consisting of the normalized axial matrix \(\sqrt{5/4}(ee^t-I/5)\), the four shears \((ev_i^t+v_i e^t)/\sqrt2\) for an orthonormal basis of its perpendicular, and the nine remaining trace-free symmetric matrices. Over an orthonormal basis of each subspace form the sums \(T=\sum(\operatorname{tr}(PS))^2,\ U=\sum\operatorname{tr}(PS(I-P)S)\). The first two pairs equal
\[
 (T_a,U_a)=\tfrac54\big((m-p/5)^2,m(1-m)\big),\qquad
 (T_b,U_b)=\big(2m(1-m),p/2+(1/2-p)m+2m^2\big).
\]
The third pair is \((p-p^2/5,p(5-p)/2)\) minus the first two. For the shear sum, \(\sum_i(v_i^tPe)^2=m-m^2\), \(\sum_i\operatorname{tr}(PS_i^2)=(p+3m)/2\), and \(\sum_i\operatorname{tr}(PS_iPS_i)=m(p+1)-2m^2\). The total for \(T\) is the squared norm of the trace-free part of \(P\). In a basis diagonalizing \(P\), exactly \(p(5-p)\) of the standard off-diagonal generators cross the plane, each contributing \(1/2\) to \(U\).

## A projected theta identity

The projection \(M=\operatorname{pr}_{u^\perp}L\) has rank four and covolume \(1/\sqrt q\), by extension of \(u\) to a basis. Its dual inside its real span is \(L^*\cap u^\perp\). Each nonzero vector \(v\in M\) up to sign gives exactly one rank-two sublattice containing \(u\) as an **integral member**. Take the integer span of \(u\) and any lift of \(v\). Conversely the projection of any such sublattice is cyclic, with two choices of generator, and its kernel is \(\mathbb Zu\). Its area is \(A=\sqrt q\,|v|\).

Poisson summation on \(M\), differentiated by the polynomial \(P_{j,2}\) of (J), gives
\[
 \sum_{P_{\mathbb Z}\ni u}e^{-z}P_{j,2}(z)-
 \sqrt q\,(-1)^j\sum_{0\ne w\in (L^*\cap u^\perp)/\{\pm1\}}e^{-x}P_{j,2}(x)
 =\tfrac12(\sqrt q\,(-1)^j-1),\qquad z=\pi A^2/q.
\]
In the first sum \(P_{\mathbb Z}\) is an integral rank-two sublattice. In its ambient plane measure the extra kernel is \(A\exp(x-z)P_{j,2}(z)\). The opposite vector measure uses the ordinary \(x=\pi|w|^2\). A zero coefficient omits this projected identity.

## Allowed angles

In a parameter interval \(q\in[l,h]\), let \(b\) be a lower bound on the opposite squared systole. One may always take \(b=l\). Let \(A_L,A_*\) be lower bounds on the two minimum areas. Gauss reduction permits \(A_L=\sqrt3\,l/2,\ A_*=\sqrt3\,b/2\). On a global comparison sublevel the larger area floor from stability.md is also available.

* Single out the first \(N\) positive multiples of \(u\), with \(Q=j^2q,\ m=1\). Any nonparallel \(v\in L\) satisfies \(m\le Q/(4l)\), since both \(v+u\) and \(v-u\) have squared length at least \(q\). Also \(qQ(1-m)=|u\wedge v|^2\ge A_L^2\), giving \(m\le1-A_L^2/(hQ)\). The remaining parallel vectors require \(Q\ge(N+1)^2l\).
* An opposite vector perpendicular to \(u\) has \(m=0\). On every remaining vector, \(k=|\langle u,w\rangle|\) is a positive integer. Thus \(Q\ge1/h\), and \(1/(hQ)\le m\le\min(1,\lfloor\sqrt{hQ}\rfloor^2/(lQ))\).
* A marked-side plane containing \(u\) has \(m=1\). If its real span contains \(u\) but its sublattice omits \(u\), its saturation index is at least two, so its area is at least \(2A_L\). If its real span misses \(u\), the squared norm of the wedge of \(u\) with its integral bivector is \(qA^2(1-m)\ge A_*^2\), by the complementary minor identity on the dual. Thus the measure of sublattices omitting \(u\) starts at \(\max(A_L,\min(2A_L,A_*/\sqrt h))\). Below \(2A_L\) it also has \(m\le1-A_*^2/(hA^2)\).
* In the opposite lattice, contraction of the integral bivector of an area-\(A\) sublattice with \(u\) is an integral opposite vector of squared norm \(qA^2m\). Hence \(m=0\) when \(A<\sqrt{b/h}\).

## Certificate logic

Subtract arbitrary rational combinations of (J), (K), their first axial variations, the stationary first variation of the objective, and the projected identities. Subtract nonnegative rational multiples of the three nonnegative Hessian traces. Apply this either to the objective, to bound its value at a minimizing metric, or to the constant zero, to rule out a parameter interval for any local minimum. Regrouping gives a constant \(B(q)\) and six residual measures on the distinguished sectors above. The constant equals the original one plus the combination of the right-hand sides of the equalities. If the six residuals are nonnegative after removal of the \(N\) marked multiples, \(B(q)\) plus the \(N\) residuals bounds the left-hand side from below. In the zero case a positive bound contradicts existence of a local minimum.

The residuals have degree at most two in \(m\). For coefficients \(b_0,b_1,b_2\), the middle degree-two Bernstein ordinate on \([a,b]\) is \(b_0+(a+b)b_1/2+ab b_2\), and the outside ordinates are the endpoint values. Check all three with outward interval arithmetic on \((x,q)\), subdividing as needed. Each ordinary radial residual is a polynomial in \(x\) plus a sum of \(S_j(x)\). A centered Taylor enclosure handles the polynomial. Each \(S_j\) decreases on \(x>0\).

For the special plane term use \(z=x^2/(4\pi q)\). On a finite interval one can use interval Taylor evaluation of its polynomial times the positive exponential. The sharper verification bounds \(\exp(-z)P(z)\) by evaluating at both endpoints and enclosing every intervening real root of the rational polynomial \(P'-P\), isolated exactly over \(\mathbb Q\). The factor \(x\exp(x)/(2\pi)\) remains positive. For the special opposite-vector term keep the one factor \(\sqrt q\) outside the whole polynomial. On \(x\ge T\) each absolute monomial \(x^{2i+1}\exp(x-x^2/(4\pi h))\) decreases if \(2T^2/(4\pi h)>T+2i+1\). Its endpoint bound, with \(l\) in the upper polynomial factor, applies on the entire tail. For each angular tail ordinate, check that the ordinary polynomial translated by \(T\) has nonnegative coefficients of all positive degrees and that its constant dominates the special tail and all negative scaled kernels. The sign proof is independent of the sampling grid used for the linear program.

## Unrestricted exclusion for local minima

Let \(q_0,q_1\) be the shortest squared lengths of \(H,H^{-1}\). The inequalities above remain valid with the *longer* of the two shortest vectors marked, whenever the lower bound on the opposite squared length is justified. Each certificate gives one rectangle
\[
 l\le q_o\le h,\qquad q_{1-o}\ge b.
\]
Its strict lower bound on zero excludes a local minimum throughout that rectangle. The lower cusp cutoff for both variables is \(3/32\) by frequency_bound.md. Both variables are below two, since the consecutive projected length ratios in rank five give a shortest squared length at most \((2/\sqrt3)^4\).

In data/local_minimum_domain.json, 81 parameter pieces for the third-weight series and 73 for Wilson suffice. Every coefficient is interpreted as the rational represented by its stored decimal string. The fresh six-sector branch replays at precision 192 used respectively 537,868 and 309,522 radial leaves. The least lower bounds after adding the marked multiples were 0.52835 and 0.76841. None of the retained certificates uses the experimental additional fiber identity. They use (J), (K), stationary differentiation, the three nonnegative Hessian traces and optionally the projected identity proved above.

Divide each squared-systole axis at the endpoints and opposite thresholds of the certificates and at the target. A closed rectangle with either upper endpoint at most the target is excluded if one of its intervals is contained in a certified marked interval and the opposite lower endpoint is at least the specified floor. The union of these closed rectangles contains the whole set with smaller squared systole at most the target, including equality. The two-dimensional check covered 2,115 rectangles for the third weight, 92 of which required marking the longer shortest vector. For Wilson it covered 1,443. This gives the following necessary conditions on the whole moduli space, including local minima of any energy:
\[
 \min(q_0,q_1)>69/64\quad\text{at every local minimum of }\widehat E_3,
 \qquad
 \min(q_0,q_1)>71/64\quad\text{at every local minimum of }\mathcal E_{(1,0)}.
\]
[Certificate manifest](data/local_minimum_domain.json) · [Two-coordinate interval check](data/local_minimum_domain_check.json)

In particular every Minkowski-reduced diagonal at a local minimum of either objective is strictly less than **3**. To see this, let \(\tau\) be the corresponding lower squared length and let \(k\) be the dimension of a primitive prefix, \(m=5-k\). The rank-\(k\) prefix has covolume at least \((\tau/\gamma_k)^{k/2}\) by the Hermite inequality. The projected quotient has reciprocal covolume, and its dual is contained in the full dual lattice. Applying the Hermite inequality both to it and to its dual gives a bound on its shortest squared length of
\[
 M_k=\min\{\gamma_m^2/\tau,\;\gamma_m(\gamma_k/\tau)^{k/m}\}.
\]
In rank zero the second factor is one. The classical values \(\gamma_m^m=1,4/3,2,4,8\) in ranks one through five were checked in flag_measure.md. Size reduction along a Minkowski prefix lifts a shortest primitive projected vector to an extendible vector with squared length at most \(M_k+\tfrac14\sum_{j\le k}H_{jj}\). Successive application bounds the five diagonals as recorded by local_diagonals.py. This condition holds also for the dual Gram matrix because the length bounds hold on both sides.
