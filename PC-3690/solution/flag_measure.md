# Fourteen-dimensional volume of the remaining global comparison sets

We bound the invariant probability measure of the sublevel through D₅* for the third-weight series and through D₅ for Wilson. A second use of the same calculation is a lower bound for each unrestricted minimum. A volume upper bound leaves open the existence of individual competing points.

## Normalized measure and projected lengths

Write a projected-shortest, size-reduced length basis as \(V=\operatorname{diag}(e^{l_i/2})N\), with \(N\) unit upper triangular and \(\sum l_i=0\). The invariant measure in these coordinates is proportional to
\[
 d\mu_n=\exp\!\left(\tfrac12\sum_{i<j}(l_i-l_j)\right)
 dl_1\cdots dl_{n-1}\prod_{i<j}dN_{ij}.
\]
For instance the invariant trace metric at a diagonal form gives length factor proportional to \(e^{(l_i-l_j)/2}\) in shear coordinate \(ij\); the trace-zero diagonal metric has constant determinant. Right translation on the unit upper triangular group preserves its coordinate Lebesgue measure. This fixes the displayed factor up to the constant, which is set to one in every dimension. Integral changes of basis of either determinant act on positive forms. In dimension five this quotient equals that by determinant-plus-one transformations because \(-I\) acts trivially.

Here is the total in this normalization. Let \(V_n\) denote the volume modulo integral congruence and set \(V_1=1\). Unfold the sum over primitive unoriented vectors against any nonnegative test of squared length. The stabilizer of the first unoriented coordinate vector consists, up to a scalar sign, of integral block upper triangular matrices with first diagonal entry one, last block in \(\mathrm{GL}(n-1,\mathbb Z)\) and integral translations in the first row. Integration over the last normalized block gives \(V_{n-1}\). On its generic fiber the remaining central sign of that block reflects the shear torus, giving volume \(1/2\). This holds also for a one-dimensional last block. The set with a noncentral stabilizer has measure zero, by the countable union of proper linear fixed-form subspaces. Coordinates on this torus have unit translation volume. Setting \(l_1=v\) and normalizing the remaining logs by adding \(v/(n-1)\) has Jacobian one in the independent logs and gives density \(e^{nv/2}dv\) times the lower-dimensional measure. Thus unfolding gives \((V_{n-1}/2)\int e^{nv/2} f(e^v)dv\).

The volumes are finite inductively: a unit-covolume lattice always has a primitive vector below a uniform length, by the projected-shortest argument in cusps.md. The integral of its counting function is finite by this unfolding. For the ordinary Gaussian theta series, summing both signs and positive multiples in the unfolded formula gives
\[
 \int\theta_H(t)\,d\mu_n=V_n+\xi(n)V_{n-1}t^{-n/2}.
\]
Integrating the ordinary Poisson identity with any \(t\ne1\), and using the isometry \(H\mapsto H^{-1}\) of the trace metric, gives \(V_n=\xi(n)V_{n-1}\). Consequently the dimension-five normalization is \(V_5=\prod_{n=2}^5\xi(n)\). These measure factors enter only the coverage estimate.

Each lattice admits a projected-shortest triangular basis. Signs can be chosen to give \(0\le N_{i,i+1}\le 1/2\) in all four adjacent positions, with the other six shears in \([-1/2,1/2]\). Taking a union of parameter boxes containing a representative for every competitor gives a volume upper bound on its image in the quotient; counting more than one representative only enlarges the bound. Define \(t_j=l_j-l_{j+1}\), \(1\le j\le4\), and \(s_k=\sum_{i\le k}l_i\). Then
\[
 s_k=\sum_{j=1}^4 C_{kj}t_j,\qquad
 C_{kj}=\min(k,j)-kj/5.
\]
The Jacobian from the gaps to the first four logs is \(1/5\), since the inverse linear map has determinant five. The density in the four gaps becomes \(\exp(2t_1+3t_2+3t_3+2t_4)/5\). Stability gives \(s_k>2\log(513/512)\) for each prefix. The projected-shortest condition on each consecutive section of length \(p\) gives
\[
 (p-1)t_i+(p-2)t_{i+1}+\cdots+t_{i+p-2}\le\log(\gamma_p^p).
\]
Indeed the first projected vector is still shortest in that section, whose determinant is the product of its squared projected lengths. We use the classical lattice Hermite constants in dimensions 2 through 5, where \(\gamma_p^p=4/3,2,4,8\). These follow from the known densest root lattices \(A_2,A_3,D_4,D_5\) listed in the vector-series predecessor, with shortest squared length two and Cartan determinants 3,4,4,4. We use that lattice packing classification as a checked external result. In particular \(t_j\le\log(4/3)\). The positive entries of \(C\) and the four prefix inequalities imply \(t_j>-1/2\); the code checks the lower endpoint for each coordinate. [Bossard and Loty, arXiv:2308.02847, §4](https://arxiv.org/abs/2308.02847)

## Shears that can satisfy the projected-shortest tests

Set \(h(t)=\sqrt{(1-e^{-t})_+}\). The adjacent shear \(u=N_{i,i+1}\) must be in \([h(t_i),1/2]\), by testing the next basis vector in the projected lattice. These four intervals alone give a product measure bound in shear coordinates. Three further conditional tests are inexpensive.

On three consecutive axes let \(u=N_{i,i+1},\ v=N_{i+1,i+2},\ x=N_{i,i+2}\). Test the two projected vectors whose last two entries are \((0,1)\) and \((-1,1)\), with the first entry free in \(\mathbb Z\). The circle coordinate \(x\) must avoid open arcs of radii
\[
 R_0=\sqrt{[1-e^{-t_i-t_{i+1}}-e^{-t_i}v^2]_+},\quad
 R_1=\sqrt{[1-e^{-t_i-t_{i+1}}-e^{-t_i}(1-v)^2]_+}
\]
centered at zero and at \(u\), respectively. With lower bounds \(r_0,r_1\) for the radii, its allowed measure is at most each of \(1-2r_0,1-2r_1\) and
\[
 (u-r_0-r_1)_++(1-u-r_0-r_1)_+.
\]
Negative final length bounds mean the allowed set has zero measure. To see the last inequality, cut the circle along the two center points. On each arc between centers, a length at least the minimum of its length and \(r_0+r_1\) is eliminated by the two ends. The displayed expression decreases on \([0,1/2]\), so the adverse choice for an upper bound is the lower endpoint for \(u\).

Parameterize \(v=h(t_{i+1})+(1/2-h(t_{i+1}))y\), \(0\le y\le1\). After bounding \(u\) below in each test, each of the three extra shear factors depends only on its own \(y\). Thus their upper integrals multiply, conditionally on the gaps. The change of variables contributes the original four adjacent shear lengths. pair_factor in flag_measure.py divides each unit \(y\) interval into 16 boxes and uses Arb to bound both radii from below on the whole gap box. Cubes that extend past \(\log(4/3)\) are used only on their feasible portion. The three more distant shear entries each contribute their full unit length.

## Two binary sections and the sign certificates

Use either of the two verified nonnegative functionals for each objective, the degree-19 certificate and the conditioned certificate from stability.md. Their constant is \(B\). A vector of squared length \(q\) contributes its unscaled residual \(r(q)\) including \(e^{-\pi q}\); a sublattice of area \(A\) contributes the plane residual including \(e^{-2\pi A}/A\). For a table on the physical argument interval \([1,6]\), use the interval polynomial verifier on each cell of size 1/1024 and lower the nonnegative result by the adverse Gaussian, including the area denominator for planes. Cumulative minima give a nonincreasing lower function of any upper argument. Its value beyond six is zero. If a test cell extends outside the half-line of a functional, positivity is used only at the arguments of actual competitors, which satisfy the earlier half-line restrictions.

In the first primal binary section, all vectors with integer coordinates \((m,n)\) have squared lengths \(e^{s_1}[(m+nu)^2+n^2e^{-t_1}]\). The last dual binary section has the same formula with \((s_4,t_4)\), after reversing the coordinates and changing a sign. The absolute shear uses the same interval; the chosen symmetric integer list in \(m\) accounts for the sign. Sum the three positive axial multiples and all \(1\le n\le3,\ -5\le m\le5\). Each is a distinct unoriented vector. For an upper \(s\) grid point and a lower \(t\) grid point, subdivide the allowed adjacent-shear range into 32 cells within \([0,1/2]\). In each, use an upper bound for every squared length, sum the nonincreasing residual lower bounds, then take the minimum over cells. This yields a lower sum \(L(s,t)\). Increasing \(s\) enlarges the upper lengths; decreasing \(t\) does the same and enlarges the allowed shear range. The table is made nonincreasing in \(s\) and nondecreasing in \(t\) by adverse cumulative minima.

The two saturated binary planes have areas \(e^{s_2/2}\) and \(e^{s_3/2}\). The sublattices of index \(1\le j\le5\) contribute at \(j e^{s_k/2}\) with exact multiplicity \(\sigma_1(j)\). These give two nonincreasing lower sums \(P\). For each function the tested lower bound on a gap box is the maximum over its two functionals of
\[
 B + L_H(s_1^+,t_1^-) + L_G(s_4^+,t_4^-)
 + P_H(s_2^+)+P_G(s_3^+).
\]
The sub- and superscripts denote orientation and adverse box endpoints. These inclusions use two whole explicit binary sections in different measures. They do not assume independence of the primal and dual spectra.

## Finite integration

flag_measure.py covers all gaps from \(-1/2\) to the first grid boundary at or above \(\log(4/3)\). For each box it checks the integer forms of the four prefix tests and the ten short-section Hermite tests, using relaxed outward endpoints. It excludes a comparison sublevel if its lower bound exceeds the certified D comparison. The least lower bound over the boxes not geometrically excluded applies to the entire global minimum, since the true minimizer belongs to its comparison sublevel. For the remaining volume, the integral of each \(e^{wt}(1/2-h(t))_+\) is bounded on 64 subdivisions per gap cell by integrating the exponential exactly at the adverse left shear length. The three conditional factors use coarser gap boxes of width at most 1/64 when running a finer grid. The volume of each accepted box is multiplied by \(1/(5V_5)\), rounded upward to an integer multiple of \(2^{-62}\), and summed in integer arithmetic. The estimates use normalized invariant measure on the entire rank-five quotient. They apply to global competitors; high-lying local minima need not belong to either comparison sublevel.

On the mesh of width 1/512 exactly 2,062,111,723 closed gap boxes survive the elementary prefix and short-section tests. The certified lower bounds on them are at least 68.0450410868681 and 25.94382909259229 in the stored directed arithmetic. For the two comparison sublevels the upper sums in probability units are respectively
\[
 8910883340559602\,2^{-62}<0.00193224,\qquad
 8910315635502891\,2^{-62}<0.00193212.
\]
Consequently the corresponding true global minima lie above 68.04504108686 and 25.94382909259. Each comparison sublevel occupies less than **0.194% of invariant measure**. The counts and unrounded bounds are in data/flag_measure_512.json. On the 1/32 mesh the calculation can be checked by a second enumeration in check_flag_measure.py, including 64 direct circle integrations and 256 independent finite residual sums.
