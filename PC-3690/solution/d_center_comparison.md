# Global-minimizer exclusion around every integral D center

Let \(M\) be a global minimizer of either objective that is inequivalent to its proposed orbit. For every determinant-one integral copy \(C\) of either D lattice put
\[
 s_C(M)=\operatorname{tr}(C^{-1}M+CM^{-1})-10 .
\]
Then \(s_C(M)>17/25\). This condition applies across the boundaries of the perfect cones. In particular the log Frobenius distance from such a minimizer to either orbit exceeds \((\sqrt5/2)\operatorname{arcosh}(1+34/125)\). The proof uses the earlier closed-band test **inside** a D perfect chart, together with twelve additional stationary comparisons that allow the closest center to lie in a different perfect chart. [D-chart test](paired_matrix.md) · [Global length floors](polarized.md) · [Global area floor](least_plane.md)

## Inner ball in physical coordinates

Inverting the lattice and the reference together preserves both distance and paired shape. Thus choose the orientation with the central lattice represented by \(L_0=\mathbb Z^5+\tfrac12\mathbb Z\mathbf1\), in metric \(4^{1/5}I\). Let \(X\) be the determinant-one physical deformation from this base point. In these coordinates the D perfect cone consists of nonnegative sums of the twenty root matrices \((e_i\pm e_j)(e_i\pm e_j)^t\), and the paired shape is \(s=\operatorname{tr}(X+X^{-1})-10\). This coordinate convention holds for an arbitrary form before imposing membership in the cone. [Physical chart conventions](dual_peak.md)

For completeness put \(d_i=X_{ii}-\sum_{j\ne i}|X_{ij}|\). To match each off-diagonal use \(|X_{ij}|\) units of the root with its sign. The remaining problem prescribes the vertex degrees \(d_i\) of symmetric nonnegative pair weights with no loops. Its solution exists precisely when \(d_i\ge0\) and \(2d_i\le D=\sum_j d_j\) for all \(i\). Necessity follows by summing weights. For sufficiency, partition a circle of length \(D>0\) into arcs of lengths \(d_i\), apply the shift by a half circumference and use the measure of overlap of arc \(i\) with shifted arc \(j\). This gives symmetric weights with the specified row sums and zero diagonal. For \(D=0\) use zero weights. Split each added pair weight equally across the two relative signs.

These conditions are closed linear halfspaces \(\operatorname{tr}(FX)\ge0\) after enumerating signs. The first family has \(F_{ii}=1\), off-diagonal entries \(\pm1/2\) on its star and zero elsewhere. For the second family \(F\) has diagonal one except for \(-1\) at \(i\), and independently signed unit off-diagonals on the six pairs avoiding \(i\). Indeed \(D-2d_i=\operatorname{tr}X-2X_{ii}-2\sum_{j<k,\,j,k\ne i}|X_{jk}|\).

On a violated halfspace choose \(t>0\) with \(A=I+tF\) positive definite. Then
\[
 s>\operatorname{tr}(AX+X^{-1})-10\ge2\operatorname{tr}\sqrt A-10.
\]
The last difference is the squared Frobenius norm of \(X^{1/2}A^{1/2}-X^{-1/2}\). For the first family the nonzero eigenvalues are \(\phi,-1/\phi\), with \(\phi=(1+\sqrt5)/2\). At \(t=1\) the right side is \(2\sqrt5-4\). For the other family the possible spectra are
\[
 (-2,-1,2,2,2),\quad (1-\sqrt5,-1,0,2,1+\sqrt5),\quad(-1,0,0,0,4).
\]
At \(t=1/3\) the right side exceeds \(0.5336,0.6321,0.6880\), respectively. The exact characteristic polynomials cover all 400 sign choices. Hence \(s\le 2\sqrt5-4\) suffices for membership in the cone. The reviewed stationary D-chart exclusion applies on this entire inner region. [Facet calculation](check_d_cone_radius.py) · [Exact spectra and directed trace bounds](data/d_cone_radius.json)

## Constraints at a nearest D center

Choose a center in the union of the two integral orbits minimizing \(s_C(M)\). Such a center exists. A bounded paired trace bounds both relative matrices between positive scalar limits. In fixed integral coordinates, the unnormalized even Gram matrix of a root center, or the inverse of a dual center up to its known scalar, then has bounded integer entries. Only finitely many centers occur at any bounded paired trace.

Still using the orientation in which the central lattice is \(L_0\), let \(P\) be a positive physical reference and \(C_P=P/(\det P)^{1/5}\). Its paired trace is
\[
 (\det P)^{1/5}\operatorname{tr}(P^{-1}X)
 +(\det P)^{-1/5}\operatorname{tr}(P X^{-1}).
\]
Use three reference matrices. First take \(P=U^tU\) with columns \(e_1+e_2,e_2+e_3,e_1+e_3,e_4+e_5,e_4-e_5\). Their sum divided by two is in the even-coordinate-sum lattice, and \(|\det U|=4\). Thus \(U L_0\) is contained in \(D_5\) with equal covolume two. Second take \(P=V^tV\), where \(V=I+e_1(e_2+e_3)^t\). Both \(V\) and its inverse preserve \(L_0\), so it gives a translate of the same center. For each of these two references the displayed trace is at least \(\operatorname{tr}(X+X^{-1})\), by choice of center. Third take \(P=(3I+\mathbf1\mathbf1^t)/4\), the pentagon endpoint identified with an A extension by an exact integral congruence. The closed log radius \(1/2\) about either A extension excludes global minimizers, so its displayed trace exceeds \(10+1/4\). These three inequalities hold also after conjugation by any signed permutation of the coordinates. [Pentagon identification](dual_peak.md) · [A-extension annulus](opposite_trace.md)

Use the previously derived stationary paired-matrix functional and its four charge slots. Both squared-length floors are \(39/32\), and the area floor is \(151/128\). Keep the two shape gates and the previously validated individual squared-length gates. Replace all perfect-cone and associated trace gates by the three comparison inequalities just proved. To obtain rational linear gates round each of the two positive coefficients of the displayed trace **upward** to denominator \(2^{36}\), before expanding in \(X-I,X^{-1}-I\). The two traces being multiplied are positive. The rounding therefore preserves a necessary inequality. Each polynomial gate times an arbitrary square gives nonnegative orbit average, including for a matrix with trivial stabilizer. The charged derivative, shell errors, rational Gram-factor reconstruction and ordered spectral tests are exactly those specified in the paired-matrix derivation. [New gates](center_matrix.py) · [Functional and verification](paired_matrix.md)

For each objective and orientation the closed bands are \([.47,.54],[.54,.60],[.60,.68]\). The first overlaps the inner region because \(.47<2\sqrt5-4\). The saved strict energy lower endpoints for the stationary comparison exceed 68.831070127 or 26.231529092, as appropriate. Thus a nearest D center cannot have paired shape at most \(17/25\) at an additional global minimizer. All other centers have shape at least as large. [Twelve records](data/center_matrix/certified) · [Full audit](check_center_matrix.py)

For the log-distance consequence let \(r^2=\sum x_i^2\) for the five log eigenvalues. Trace zero gives \(|x_i|\le2r/\sqrt5\). Since \((\cosh t-1)/t^2\) increases with positive \(t\), including its continuous value at zero,
\[
 s_C(M)=2\sum_i(\cosh x_i-1)
 \le \tfrac52(\cosh(2r/\sqrt5)-1).
\]
This gives the claimed distance after inversion of the monotone bound.
