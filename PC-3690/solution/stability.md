# A sublattice-volume exclusion for both global questions

Let \(b=513/512\). If \(H\) has Wilson value at most \(\mathcal E_{(1,0)}(D_5)\), then **every nonzero proper primitive sublattice of \(H\) has covolume strictly greater than \(b\)** in its real span. The same conclusion holds if \(\widehat E_3(H)\le\widehat E_3(D_5^*)\). It holds for the dual of each such lattice as well. In particular both comparison sublevels are strictly inside the stable unimodular lattices, defined by proper sublattice covolumes at least one. Every integral orthogonal direct sum is above both respective comparison values.

## First and fourth exterior powers

Let \(B\) be the constant of any feasible functional of the form (J),(K) in global_bound.md. Write \(r_i(Q)\) for its vector residual *including* the Gaussian weight, with \(Q\) squared length and \(i=0,1\) respectively primal and dual. The cited brackets already restrict the primal and dual vector arguments on the Wilson sublevel to \(Q>1.009,0.995\), and on the third-weight sublevel to \(Q>0.989,1.012\). The squared-area inequality \(A\ge\sqrt3\,q_i/2\) then bounds the binary arguments. These facts allow a new pair of vector and binary Poisson multipliers on these shorter half-lines.

The 24 exact multipliers for each objective are in data/stable_functionals/Wilson.json and E3.json, with the same ordering as in global_bound.md. stable_sublevel.py runs the four pointwise sign covers, including their infinite tails, with starting arguments rounded **down** to multiples of \(1/1024\). If the dual of a Wilson competitor has a vector of squared length \(q\le b^2\), its multiples of orders 1, 2 and 3 give three distinct vector measures at \(q,4q,9q\). Its objective is at least \(B+\sum_{m=1}^3 r_1(m^2q)\). The analogous primal test for the third-weight objective uses \(r_0\). The previous lower bound on \(q\) and the proposed upper bound \(b^2\) are both included in the tested intervals. The smallest certified lower values are above \(26.24139\) and \(68.83165\), respectively. The opposite orientation in each objective already satisfies \(q>b^2\). This proves rank one for both lattices. Primitive rank four is equivalent to primitive dual rank one by equality of complementary covolumes.

For reproducibility the coefficients originate from a finite linear program with the three known residuals added to its lower term at \(q=1\). A raw proposal missed a sign change between grid points. Exchanging the violating abscissas and, in the third-weight case, multiplying the coefficients by \(1999/2000\) produced the rational certificate. The proof uses the interval verifier on the final coefficients.

## Second and third exterior powers

Suppose a primitive rank-two sublattice has area \(A\le b\), in either orientation. Use a Gauss basis \(u,v\) with \(a=|u|^2\le |v|^2\), choosing signs so that \(t=\langle u,v\rangle/a\in[0,1/2]\). Write \(c=|v|^2\). Then
\[
  1<a\le 2b/\sqrt3,\quad
  c=A^2/a+at^2,\qquad |v-u|^2=A^2/a+a(1-t)^2.
\]
These are three distinct vector classes up to sign even if their norms coincide. The annihilator in the opposite lattice has rank three and covolume \(A\), by the complementary-minor formula. In the annihilator choose a shortest vector. Its squared norm is at most \((4/3)A^{2/3}\), from the successive projected lengths \(d_{i+1}\ge\sqrt3 d_i/2\) in rank three and \(d_1 d_2 d_3=A\). Its squared norm is greater than one by the vector result. The four contributions use three vectors in one measure and one in the other. No relation between their counting multiplicities is assumed beyond these explicit inclusions.

Now use the original degree-19 functional of the given objective. For each orientation construct a nonincreasing lower bound \(L_i(z)\le \inf_{1\le q\le z} r_i(q)\) as follows. Divide the squared length interval \([1,5/2]\) into cells with step \(1/2048\). Each cell uses a lower bound on the scaled kernel from verify_spectral.py, multiplied by the lower exponential at its upper endpoint if positive. Zero is always a valid lower bound. Take cumulative minima, rounding a lookup to include the entire final cell. Beyond the table use zero. This allows the three binary upper lengths to be estimated at \(A=b\) throughout. On a box \(a\in[l,r],\,t\in[t_0,t_1]\), discard it if \(b^2/l+rt_1^2<l\). Otherwise the objective is bounded below by
\[
 B+L_i(r)+L_i(b^2/l+rt_1^2)
  +L_i\!\left(b^2/l+r(1-t_0)^2\right)
  +L_{1-i}\!\left((4/3)b^{2/3}\right).
\]
The recursive bisection covers the full rectangle using an upper dyadic endpoint for \(2b/\sqrt3\). It gives 27 and 64 leaves for the two Wilson orientations, 117 and 26 for the third-weight orientations. All retained lower bounds exceed the upper enclosures at the respective D competitors. The least of the four respective finite lower tests exceeds \(26.23220,26.23200,68.83113,68.83471\). Thus rank two has area greater than \(b\), and complementary duality gives rank three. The program recalculates all cells from the exact multipliers. Data are in data/stable_sublevels.json.

An orthogonal splitting into two nontrivial integral summands has complementary covolumes with product one. One summand has covolume at most one, so either comparison inequality is impossible there. The statement for primitive sublattices also covers nonprimitive ones of the same rank by their positive integral index in their saturations.
