# Comparison near the largest product of the two squared systoles

Write \(q=q_H\), \(q'=q_{H^{-1}}\) for the shortest squared vector lengths. On the closed set \(qq'\ge 2-2^{-19}\), the only **ambient** local minima of either objective are the two D orbits. On this set the third-weight value is at least its value at \(D_5^*\), with equality only there. The Wilson value is at least its value at \(D_5\), with equality only there. The result concerns the original functions and their fourteen-dimensional variations at points of the set. The upper endpoint 2 of the product is the dimension-five Bergé–Martinet bound in the squared-length convention. The estimates below also give this upper bound directly. [Normalization in the literature](literature.md)

## Chart and distance conventions

Use a perfect cone containing \(H\), with minimum-one reference perfect form \(P_0\). The three possible references and the inequality \(\operatorname{tr}(P_0H)\le5/q'\) are derived in [perfect_comparison.md](perfect_comparison.md). In each chart realize the reference lattice by its ordinary Euclidean basis matrix \(B\) before scaling its minimum to one. If its Euclidean squared minimum is \(m\), then \(P_0=B^tB/m\). Use the dual basis \(D=B(B^tB)^{-1}\) in its physical five-space. Define \(A\) by \(H=qD^t A D\). Thus the lattice with basis \(D\) in metric \(A\) has minimum one, its dual in metric \(A^{-1}\) has minimum \(p=qq'\), and
\[
 \operatorname{tr}A\le5m/p. \tag{1}
\]
In the \(A_5\) chart \(m=2\), and its dual frame contains the six signed-pair directions obtained by projecting the coordinate unit vectors to the sum-zero space. The sum of their outer products is the identity there, so \(6\le\operatorname{tr} A\) and \(p\le5/3\). Only the two other charts meet the stated set.

For positive forms \(lM\preceq A\preceq hM\), the distance between their determinant-one normalizations is at most \(\sqrt5\log(h/l)/2\) in the Frobenius log metric of [radial_tensor.md](radial_tensor.md). Indeed the log generalized eigenvalues lie in an interval of length \(\log(h/l)\). Removing their mean changes their sum of squares to five times their variance, at most \(5\log^2(h/l)/4\) by averaging \((x-\min x)(\max x-x)\ge0\). This calculation also applies in a nonorthogonal lattice basis.

## The \(D_5\) cone

Here \(m=2\). The physical dual lattice consists of \(\mathbb Z^5\) and its all-half-integer translate. The five unit directions give \(A_{ii}=1+d_i\), \(d_i\ge0\). Write \(\Delta=\sum d_i\). Equation (1) yields \(p\le2\) and \(\Delta\le5(2-p)/p\). The sixteen unoriented directions \(s/2\) for \(s_i=\pm1\) give
\[
 M=I+\operatorname{offdiag}(A)/(1+\Delta),\qquad
 \sum_{i<j}s_i s_j M_{ij}\ge-1/2. \tag{2}
\]
The matrix of these sixteen linear forms has orthogonal columns of squared length sixteen and zero column sums. Its recession cone is zero, since a nonnegative vector in its column space has sum zero. The origin in off-diagonal coordinates is strictly feasible. Thus each vertex has ten independent active inequalities. Of the 8,008 choices of ten, 4,048 are nonsingular. Solving each such system exactly and testing all sixteen inequalities yields the following complete vertex list. There are forty choices of a triple and row signs, with off-diagonal \(s_is_j/2\) on the triple and zero elsewhere, and sixteen choices with off-diagonal \(s_is_j/4\) on all pairs. All have diagonal one. Sign conjugation reduces their spectra to the two positive-sign cases, giving \(I/2\preceq M\preceq2I\). Since \(A=(1+\Delta)M-\Delta I+\operatorname{diag}(d)\),
\[
 (1-\Delta)M\preceq A\preceq(1+\Delta)M. \tag{3}
\]

Use \(\epsilon=2^{-19}\). Every dual root \(e_i\pm e_j\) has squared length at least \(p\) in \(A^{-1}\), hence at least \((1-\Delta)p\ge2-\eta\) in \(K=M^{-1}\), with \(\eta=6\epsilon\). Let \(z_i=K_{ii}-1\), \(r_i=\sum_{j\ne i}|M_{ij}|\). The vertices give \(r_i\le1\). Testing both signs of each root gives \(2|K_{ij}|\le z_i+z_j+\eta\). The identity \((MK)_{ii}=1\) gives \(z_i=-\sum_{j\ne i}M_{ij}K_{ij}\); summing the preceding absolute bound then yields
\[
 \sum_i z_i(1-r_i)\le5\eta/2,\qquad
 z_i\ge r_i^2/(8-r_i^2). \tag{4}
\]
For the second inequality write the diagonal entry of the inverse as \(1/(1-t)\) by the Schur complement. The other four coordinates have metric at most \(2I\), and the squared row norm is at least \(r_i^2/4\). Hence \(t\ge r_i^2/8\), also proving \(z_i\ge0\).

Call the rows with \(r_i>1/2\) active and let \(k\) be their number. Each active row has \(1-r_i\le80\eta\) by (4), since its \(z_i\ge1/31\). On the other rows (4) first gives \(r_i\le s_0=\sqrt{40\eta}\), then \(\sum_{\rm other}r_i^2\le s_1^2=20\eta/(1-s_0)\). In particular \(\sum_{\rm other}r_i\le\sqrt{(5-k)20\eta/(1-s_1)}=:c_k\) if one applies (4) once more using \(r_i\le s_1\).

Choose any convex vertex representation of \(M\). A good vertex gives signed row sum one in each active row, the signs being those of the corresponding entries of \(M\) (either sign at zero). Any failure reduces at least one such row sum by at least \(1/2\), as seen on the vertex list. With \(a=1-80\eta\), \(z_*=a^2/(8-a^2)\), the total bad weight is therefore at most \(b=5\eta/z_*\) by (4). Across the cut from active to other rows, the good vertices have the given signs and the bad vertices contribute at worst \(-3/2\) each in the signed sum (a triangle crosses with at most one in absolute mass, a pentagon with at most \(3/2\)). The signed sum for \(M\) is at most \(\sum_{\rm other}r_i\le c_k\). For \(k=1,2,4\) every good vertex crosses with mass at least one, but \(c_k+3b/2<1-b\). These cases are impossible.

For \(k=0\) the radius comparison is with \(I\), with relative spectral error \(t=s_1\) by the absolute row-sum bound. For \(k=3\) the only good vertex with zero crossing mass is the triangle on the three active rows with their given signs. A crossing good pentagon has mass \(3/2\), so the total weight away from that triangle is at most \(2c_3/3+2b\). In particular it is less than one and the triangle occurs. Relative to it the spectral error of every other vertex is at most three, giving \(t=3(2c_3/3+2b)\). For \(k=5\) the good vertices consist of a single signed pentagon. Its smallest eigenvalue is \(3/4\). Every other vertex has relative spectral error at most two, giving \(t=2b\). In each case the final factors in the distance estimate are \(l=(1-\Delta)(1-t),\ h=(1+\Delta)(1+t)\), with the adverse bound \(\Delta\le5\epsilon/(2-\epsilon)\).

## The \(A_5^{+2}\) cone

The reference minimum is \(m=4/3\). Its Euclidean dual is the root lattice \(A_5\) extended by the third fundamental weight. Use \(P=I-\mathbf1\mathbf1^t/6\) to project onto its sum-zero space. This lattice contains all roots and the ten unoriented vectors \(v_i\) with three entries \(+1/2\) and three entries \(-1/2\). They satisfy \(\sum v_i v_i^t=3P\), \(((v_i^tv_j)^2)_{ij}=2I+\mathbf1\mathbf1^t/4\). Write \(A[v_i]=1+e_i\). Equation (1) implies \(0\le\Xi=\sum e_i=3\operatorname{tr} A-10\le10(2-p)/p\), giving \(p\le2\). The correction
\[
 C=\tfrac12\sum e_i v_i v_i^t-\tfrac{\Xi}{12}P
\]
satisfies \(C[v_i]=e_i\) and \(-\Xi P/12\preceq C\preceq2\Xi P/3\), since each squared vector norm is \(3/2\). Put \(N=A-C\). The ten tests are independent by their Gram matrix. Hence the affine set \(N[v_i]=1\) has dimension five. All forms \(P\operatorname{diag}(d)P\) with \(\sum d_i=4\) lie in it, and the map from these parameters is injective by the pair sums \(d_i+d_j\) on roots. They give all such \(N\). For each root \(u\), \((u^tv_i)^2\le1\) gives \(C[u]\le\Xi/3\). Consequently \(d_i+d_j\ge1-\Xi/3\).

Let \(M=(N+(2/3)\Xi P)/(1+\Xi)\), and order its six diagonal parameters \(a_i\) increasingly. They sum to four and satisfy \(a_1+a_2\ge1\). The ordering cone in the trace-four plane has five rays from its equal-entry point, indexed by its single strictly positive successive gap. The pair inequality cuts each ray, giving a simplex whose six vertices are the equal point, \((1/4,3/4,\ldots,3/4)\), and \((1/2,\dots,1/2,(4-k/2)/(6-k),\ldots,(4-k/2)/(6-k))\) with \(k=2,3,4,5\) copies of \(1/2\). Write \(M_j\) for the corresponding restrictions. All are at least \(P/3\). For the second vertex the exceptional simple eigenvalue is \((5/4+3/4)/6=1/3\), and for the others the assertion follows entrywise. The bounds on \(C\) give
\[
 (1-5\Xi/4)M\preceq A\preceq(1+\Xi)M. \tag{5}
\]

Test the dual vector \(w=P(e_5+e_6)\), the second weight on the last two coordinates, which belongs to the dual lattice also after the ordering permutation. Put \(s=1/a_5+1/a_6\), \(u=\sum 1/a_i\). Solving on the sum-zero space gives \((M^{-1}w)_i=(\mathbf1_{i\ge5}-s/u)/a_i\), hence \(M^{-1}[w]=s(1-s/u)\). At the six vertices the respective deficits \(2-M_j^{-1}[w]\) are \(0,0,2/21,1/5,2/5,0\). Write \(M=\sum\lambda_j M_j\). For \(y=M^{-1}w,\ y_j=M_j^{-1}w\), expansion of both sides gives the exact convexity gap
\[
 \sum\lambda_j M_j^{-1}[w]-M^{-1}[w]=\sum\lambda_j M_j[y_j-y].
\]
Equation (5) implies \(M^{-1}[w]\ge (1-5\Xi/4)p\ge2-\eta\), now \(\eta=27\epsilon/2\). The total weight of the three positive-deficit vertices is at most \(m_0=21\eta/2\). Among the remaining three, the least squared Euclidean separation of \(y_j\) is exactly \(1/3\) by the displayed inverse formula. The right hand side is at least \(\frac13\sum_{i<j}\lambda_i\lambda_j\|y_i-y_j\|^2\) by the weighted variance identity. In particular the sum of pairwise products of the three zero-deficit weights is at most \(9\eta\). Their largest weight is at least \(L_0=(1-m_0)/3\). Three successive substitutions \(L_{i+1}=1-m_0-9\eta/L_i\) improve this bound, since the sum of the other two weights times the largest is at most \(9\eta\).

If the dominant vertex is \(j=0,1,5\), take its respective least eigenvalue lower bound \(b_j=2/3,1/3,1/2\). Its relative spectral error from \(M\) is at most \(t=(1-L_3)\max_{i,k}|a_{k,i}-a_{j,i}|/b_j\), using the six listed vertices. Use (5) with \(l=(1-5\Xi/4)(1-t),\ h=(1+\Xi)(1+t)\) in the distance formula. Permuting the six coordinates preserves the lattice.

## Endpoint values and the ambient saddle test

The three D-cone endpoints, then the three third-cone endpoints, are integrally equivalent after normalization to the lattices in this table. Each identity is checked as \(U^tG U\,c=B_L^t B_L\), with \(U\) integral unimodular, \(c\) rational and \(G\) the physical form on the chosen lattice basis. The full six matrices and factors are in the [certificate](data/dual_peak_19.json). Sign permutations act integrally on the D dual lattice. All reported distance bounds have been rounded up here.

| Cone | Endpoint | Lattice | Upper distance |
|---|---|---|---:|
| D | identity | \(D_5^*\) | 0.034211 |
| D | triangle | \(D_5\) | 0.101890 |
| D | pentagon | \(A_5^{+2}\) | 0.001806 |
| third | vertex 0 | \(A_5^{+3}\) | 0.001428 |
| third | vertex 1 | \(A_5^{+2}\) | 0.002551 |
| third | vertex 5 | \(D_5\) | 0.001896 |

The D entries are inside the reviewed radial balls. For either A extension fix the unit tangent \(T=(5vv^t-P)/\sqrt{20}\), \(v=(5,-1,-1,-1,-1,-1)/\sqrt{30}\). It belongs to the five-dimensional standard Hessian summand: it is proportional to \(P\operatorname{diag}(5,-1,-1,-1,-1,-1)P\). Its second derivative is strictly negative by [hessians.md](hessians.md). For any trace-free unit \(S\), use the metric \(e^{zS/2}e^{wT}e^{zS/2}\) in the physical space. At real \(z\), varying real \(w\) gives a geodesic through the tested point. Write \(f(z,w)\) for the objective on this family with its metric-independent split constant removed. The quantity \(\partial_z\partial_w^2 f(0,0)\) is linear in \(S\) and invariant under permutations of the last five coordinates. The physical five-space restricts under these permutations as a trivial line and its four-dimensional irreducible standard complement, so its fixed traceless symmetric operators form exactly the span of \(T\). Setting \(S=T\) shows that the mixed cubic is \(F'''(T)\operatorname{tr}(ST)\).

For each exterior degree \(p=1,2\) use the induced generators, of norm at most \(b_p=\sqrt{p(5-p)/5}\). To bound complex arguments write \(e^{zS/2}u=a+ib\) for a real physical charge, and absorb \(e^{\operatorname{Re}(w)T/2}\) into both real vectors, obtaining \(a',b'\). With \(x=b_p|\operatorname{Re}z|, y=b_p|\operatorname{Im}z|, u_0=b_p|\operatorname{Re}w|, v_0=b_p|\operatorname{Im}w|\), one has \(\|b'\|/\|a'\|\le t=e^{u_0}\tan(y/2)\) and \(\|a'\|^2\ge e^{-x-u_0}\cos^2(y/2)\|u\|^2\). Expanding the bilinear square with \(e^{i\operatorname{Im}(w)T}\) shows that the real squared norm of the complex charge argument is bounded below by
\[
 \operatorname{Re}Q(z,w)\ge e^{-x-u_0}\cos^2(y/2)(\cos v_0-t^2-2t\sin v_0)\,Q(0,0).
\]
Here positivity of the parenthesis on the disk used is checked. The inverse metric uses the two negative generators and the same bound. An enclosure on 48 angular intervals in each quadrant, adverse endpoints in all four variables, gives factors greater than 0.5098 and 0.4265 on \(|z|\le R=1/4, |w|\le W=1/2\). By the positive Laplace representations and the shell tail in [radial_tensor.md](radial_tensor.md), summing the unsigned split kernels at these lower squared norms bounds \(|f|\) by \(M\). The sums use the unrounded factors, Gauss counts through vector square 30 and plane area 14, and packing bounds on every omitted bin. The mass bounds are recorded in [data/saddle_cubic.json](data/saddle_cubic.json).

For the signed cubic, the induced uniaxial generator on an exterior \(p\)-charge has eigenvalues \((5-p)/\sqrt{20}\) and \(-p/\sqrt{20}\). The squared projection on the first is \(\|\iota_v u\|^2\). This gives the first three charge moments from the ordinary squared norm and this contraction alone. Apply \(f'''(Q)(Q')^3+3f''(Q)Q'Q''+f'(Q)Q'''\), reversing the sign on dual charges. For the integer sums through square 15 and area 7, [saddle_cubic.py](saddle_cubic.py) groups the three moments by squared norm. The remaining contribution is bounded by \(6M_{\rm omitted}/(3/8)^3\) on the one-variable disk of radius \(3/8\), using \(\operatorname{Re}Q(z)\ge e^{-3b_p/8} Q(0)\) there. For \(A_5^{+2}\) the signed cubics are enclosed within \(10^{-8}\) of \(3.02102357,1.01628571\); for \(A_5^{+3}\) within \(10^{-8}\) of \(-2.74233485,-1.074613897\), in third-weight, Wilson order.

Let \(-h<0\) be an upper bound for the central second derivative. For \(r=|z|<R\) real, Cauchy's estimate in both variables gives
\[
 \partial_w^2 f(z,0)\le-h+|F'''(T)|r+\frac{2M}{W^2}\frac{(r/R)^2}{1-r/R}.
\]
The value including the constant is at least \(F(0)-M(r/R)^2/(1-r/R)\), since stationarity removes its linear coefficient. For \(A_5^{+2}\) the two bounds give strict negative second derivative and values above the proposed minima through radii \(235/65536\) and \(209/65536\), respectively. For \(A_5^{+3}\) the radii are \(182/65536\) and \(246/65536\). Each exceeds the distance required at its endpoint. This finishes both comparisons and the ambient minimum exclusion in the stated region. The proof uses only this fixed rank-five geometry and the two physical coefficient functions.
