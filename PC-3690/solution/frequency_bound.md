# A sharper Fourier bound in the four gap coordinates

The compact stationary-point cube in compact_stationary.md includes forms with very different physical periods on the shear torus. Fix a split of dimensions \(k,l=5-k\), its scaled upper triangular Levi bases \(V_S=D_SN_S,V_L=D_LN_L\), and a frequency \(F\in\mathbb Z^{k\times l}\) for the rectangular shear \(X\). Its character is \(\exp(2\pi i\operatorname{tr} F^t X)\). For real \(Y\), its imaginary translation is a physical shear \(T=V_SYV_L^{-1}\). Among real rank-one \(T\) with operator norm at most \(\theta\), the largest possible modulus of \(\operatorname{tr}F^tY\) is
\[
 \theta\|W\|_{\rm op},\qquad W=V_S^{-t} F V_L^t.
\]
This follows by inserting the two unit singular vectors of the largest singular value of \(W\) into the rank-one outer product. The sign is chosen separately for each frequency. Inside the contour integral the translation is constant in the real shear. The integrand is periodic, so the integral on the translated torus computes the same coefficient with the character multiplier. Torus translation can be applied simultaneously along the real vector \(Y\) by differentiating its integral along the path of translates, using periodicity to annul every spatial derivative. Hence this argument requires holomorphy only along a neighborhood of that path. At a given real parabolic height hold its selected translation fixed when differentiating the coefficient in the height.

Each shift in this construction has rank one. The bounds on the complexified exterior norm and the differentiated split kernels in compact_stationary.md therefore apply throughout the path and give the nonconstant-mode absolute derivative estimates in that file with scalar multiplier
\[
 3\alpha_k(1+\theta^2)(1-\theta^2)^{-4}
 \sum_{F\ne0}e^{-2\pi\theta\|W\|_{\rm op}}.                 \tag{P}
\]
The positive scalar constant-term majorants are integrated over the real torus before summing the bound over frequencies. They are independent of the contour direction. Rank-one exterior control alone would not justify taking a general full-rank physical shift.

For \(k=1\) or \(l=1\), the operator norm equals the Frobenius norm. For \(k=2\), choose two positive row weights summing to one. The squared operator norm is at least the weighted sum of squared row norms since every row is obtained by multiplying by a unit coordinate vector on the left. For \(l=2\), use a weighted sum of the two squared column norms. Let \(a_{ij}\) be \(d_j/d_i\) times the square root of that row or column weight, or just \(d_j/d_i\) in the one-row and one-column cases. Here \(1\le i\le k<j\le5\) are ambient indices. In increasing row and decreasing column order the entries of \(N_S^{-t}FN_L^t\) take the form
\[
 n_b+\sum_{c<b}t_{bc}n_c,\qquad (n_b)_b\in\mathbb Z^{kl}.
\]
Both factors are lower triangular with unit diagonal. The weighted bound for \(\|W\|_{\rm op}^2\) is the sum of the squares of these expressions multiplied by \(a_b^2\).

For every \(s>0\), the Gaussian sum of that triangular form is at most the Gaussian sum for the diagonal \(a_b^2\). Sum over the last integer first. The shifted one-dimensional Gaussian theta is maximal at zero shift, by its Fourier series with positive Gaussian coefficients. Iterate, including the common zero summand on each side. Integrate this comparison against the nonnegative Gaussian-mixture measure for \(e^{-z\sqrt u}\), with density \(z(2\sqrt\pi)^{-1}s^{-3/2}e^{-z^2/(4s)}ds\). Its Laplace transform follows by substituting \(x=z/(2\sqrt s)\), then differentiating the integral of \(e^{-x^2-c^2/x^2}\) in \(c>0\) and changing variable to \(c/x\). This proves the sum comparison also after subtraction of the common zero frequency.

Use lower bounds for \(a_b\) across the entire gap rectangle. In the sum over the diagonal integer lattice, group nonzero choices by their support \(J\). Set \(r_J=(\sum_{b\in J} a_b^2)^{1/2}\). Cauchy–Schwarz gives
\[
 \Big(\sum_{b\in J}a_b^2 n_b^2\Big)^{1/2}
 \ge r_J^{-1}\sum_{b\in J}a_b^2 |n_b|.
\]
Summing each geometric progression starting at one bounds the sum in (P) by
\[
 \sum_{J\ne\varnothing}
 \frac{2^{|J|}e^{-2\pi\theta r_J}}
 {\prod_{b\in J}(1-e^{-2\pi\theta a_b^2/r_J})}.               \tag{Q}
\]
Replacing the true lengths by lower bounds is done in the original diagonal lattice sum, before applying (Q). Monotonicity of each individual factor of (Q) in all lengths is unnecessary.

The floating subdivision in cover_frequency.py proposes one split, shear weight and \(\theta\) per terminal box. The independent arithmetic path in its checker reconstructs the gap rectangle from a dyadic branch string, the exact row or column weights, all positive constant terms, and (Q) using Arb. An interior leaf passes only when both original derivatives have positive lower bounds or its systoles are already strictly above the requested threshold. The primal squared systole equals \(d_1^2\), and the dual squared systole is at least \((\max_j d_j^2)^{-1}\). No count of sampled gaps substitutes for an exhaustive tiling.

The corrected cover at threshold \(3/32\) has 1,840 terminal boxes. Of these, 510 are inside the two strict systole bounds. The other 253, 438, 316 and 323 use the respective splits of ranks one through four. All 64 prefix trees were reconstructed and checked. The smallest exterior lower derivative in the replay exceeds 0.08979. Therefore every stationary point of each of the three functions has both squared systoles strictly greater than **3/32**. The logarithmic diagonal cube used here is the already bounded one in compact_stationary.md. [Certified trees and replay](data/frequency_cover/0.09375/replay.json)
