# A two-sided area interval at a minimizing lattice

For a unimodular five-dimensional lattice, let \(A\) be the least area of a primitive binary sublattice of the lattice or its dual, whichever is smaller. At **each global minimizer of either objective**, and at **each ambient local minimum of the third-weight objective**, respectively, the intervals are
\[
             151/128<A<4/3,\qquad 1<A<4/3.
\]
By complementary minors these are statements about the smallest covolume among ranks two and three of the physical lattice. The lower endpoints are the [earlier energy and stationarity bounds](least_plane.md). The upper endpoint follows from the shear constraints of a least plane. Its proof uses lengths and phases and requires no evaluation of an Eisenstein series.

## Geometry of a least plane

Choose the side attaining \(A\) and an integral basis extending its saturated plane. Let its binary Gram matrix be \(B=AK\), with \(\det K=1\). In the coordinates of the three remaining basis vectors let \(M\) be the Gram matrix of their projections perpendicular to the binary plane. Thus \(\det M=A^{-2}\). The binary components of their lifts are the columns of a real \(2\times3\) shear matrix \(X\), modulo integers. Every \(v\ne0\) in the ternary coordinates has \(M[v]\ge1\): wedging one lift with the marked binary basis gives a rank-three sublattice of covolume \(A\sqrt{M[v]}\). Its saturation is paired with a binary sublattice in the opposite metric, of area at least \(A\). Taking the saturation can only decrease covolume.

Suppose \(A\ge A_0=4/3\), and set \(M_0=(A/A_0)^{2/3}M\). Its determinant is \(D=A_0^{-2}\), and its squared systole is at least one. Fix a primitive binary coordinate vector \(u\). The plane spanned by \(u\) and a lift of a nonzero \(v\) has squared area
\[
          A K[u] M[v]+A^2\det(u,Xv+n)^2,
          \qquad n\in\mathbb Z^2 .
\]
The first term is the squared norm of the mixed component of the bivector. The remaining component lies in the pure binary exterior square. Primitivity gives \(\det(u,\mathbb Z^2)=\mathbb Z\). Minimizing over lifts and using minimality of \(A\), the circle distance obeys
\[
 \|\det(u,Xv)\|_{\mathbb R/\mathbb Z}
 \ \ge\ d(K[u],M_0[v]),\qquad
 d(g,s)=\sqrt{\max(0,1-gs/A_0)} . \tag{1}
\]
Indeed \(K[u]M[v]/A=(A_0/A)^{5/3}K[u]M_0[v]/A_0\). Formula (1) is a weaker inequality at the fixed scale, so proving it impossible suffices. It applies even if a particular mixed plane is imprimitive.

Reduce \(K\) to binary Gauss coordinates so the squared lengths of \(u_1=e_1,u_2=e_2,u_1-u_2\) satisfy
\[
 b,\quad 1/b+b x^2,\quad 1/b+b(1-x)^2,
 \qquad 0\le x\le1/2,\quad b\le 1/b+b x^2,\quad b\le2/\sqrt3 .
\]
For any fixed projected vector, the three phases in (1) are the pairwise distances of the three circle points zero, \(\det(u_1,Xv)\), \(\det(u_2,Xv)\). Each is at most \(1/2\); their sum is at most one, by taking the circle arcs in cyclic order. Apply this to a shortest projected vector with \(M_0[v]=a\). Given an upper bound on \(a\), and upper bounds on the three binary arguments, (1) gives three *lower* distances. If any exceeds one-half or their sum exceeds one, the binary-shape cell is impossible. The surviving bins give an upper bound on \(b\), counting every \(b\le1\) as potentially feasible. For \(b\ge1\) the third squared length is at most \(2b-2\sqrt{b^2-1}\) by the stated constraint on \(x\). This upper bound decreases with \(b\), including its limiting value at one.

Now fix \(u=u_1\). The map \(v\mapsto\det(u_1,Xv)\pmod1\) is additive. Map the eight integer sites \(\{0,1\}^3\) to the circle. For every three sites, the three lower bounds (1) on their pair differences must sum to at most one. For any four sites, *at least one* of the three undirected cyclic orderings has the sum of its four lower bounds at most one. This holds for repeated circle images as well, by listing the points in their actual cyclic order. There is no assumption about the shear in these constraints.

## Finite exact check

Take a shortest ternary basis vector and reduce the projected binary quotient in the same way. Adjust lifts by nearest integral multiples of earlier generators. By sign changes the ternary matrix has
\[
 M_0[v]=a(v_1+xv_2+yv_3)^2+b'(v_2+zv_3)^2+c v_3^2,
 \quad c=D/(ab'),\quad 0\le x,z\le1/2,\quad |y|\le1/2 .
\]
Here \(b'\) is the shortest squared length in the projected binary quotient. The vector chosen for its first lift has length at least \(a\). The second projected basis vector has squared length at least \(b'\). Thus \(b'+a x^2\ge a\), \(c+b'z^2\ge b'\). In particular \(b'\ge3a/4\), \(c\ge3b'/4\). From the determinant, \(1\le a\le(4/3)D^{1/3}<9/8\) and \(3/4\le b'\le\sqrt{4D/3}<7/8\). These are the full starting rectangles, regardless of repeated shortest lengths.

The decisive check uses unbounded Python integers at common denominator \(2^{24}\). All endpoints of the initial rectangle are represented exactly. It rounds the upper determinant up, obtains an upper \(c\) from the lower \(a b'\), and bounds each linear factor in the displayed quadratic form by its absolute midpoint plus the sum of the absolute half-widths. This gives a simultaneous upper \(s_v\) at every one of the thirteen unoriented differences of cube sites. A value below the cell's lower \(a\) is impossible. An upper bound \(b_{\max}\) follows from the binary inequalities at the upper grid endpoint for \(a\). The code rounds \(b_{\max}s_v/A_0\) up and takes an integer square root downward in (1). Strict integer comparisons test the single distances and every required cyclic ordering. Remaining boxes are bisected. At 9,503 nodes the complete tree has **3,300 reduction leaves, 797 triangle leaves and 655 four-site leaves**. No ternary inverse-systole cut is needed in this integer proof. [Exact checker](check_projected_phase.py) · [Exact proof record](data/phase_area_1333_integer.json)

The other implementation subdivides the binary shear as well as its shortest-length parameter, and uses different ternary splits and fixed-point or floating bounds. Its 8,445-node cover terminates at depth 36. All 4,223 leaves are reductions or circle tests. The exact-integer proof above supplies the strict endpoint independently. Mesh pilots at \(53/40\) and \(33/25\) left open boxes; no smaller upper endpoint is claimed here. [Second calculation](plane_phase_cover.py) · [Second record](data/phase_area_1333.json)
