# Transplantation and a known benchmark

Use a bounded Lipschitz polygonal tile with numbered straight sides (or numbered mirror segments). All copies have fixed coordinates from the same reference tile. Across a glued mirror the coordinates agree pointwise on the segment. Every other exposed segment has Dirichlet boundary condition. For each mirror color c let A_c interchange the basis vectors of two glued tiles with coefficient +1, and send the basis vector of an exposed copy to its negative. Thus A_c is symmetric and orthogonal. Segments common to all tiles with Dirichlet conditions can be treated as an additional color with matrix −I.

**Criterion.** An invertible real tilewise constant linear transplantation that intertwines the reflection matching rules exists exactly when there is an invertible real matrix T with B_c T = T A_c for every c. Such a matrix is sufficient for Dirichlet isospectrality, including multiplicities. This criterion concerns tilewise transplantations. Herbrich's Transplantation Theorem, §2, gives the corresponding iff for intertwining transplantations of tiled manifolds, also with mixed conditions. BCDS §2 gives the signed propeller example. [Herbrich, arXiv:1111.6789](https://arxiv.org/abs/1111.6789) · [BCDS, arXiv:1005.1839](https://arxiv.org/abs/1005.1839)

Here is the form argument for the implication used in a polygonal plane realization. In tile coordinates the form domain is the set of vectors of tile H¹ functions whose trace vector h on color c satisfies A_c h = h, almost everywhere on the segment, for every c. This is continuity of the two traces at an internal edge and zero trace at an exposed edge. For a Lipschitz polygonal union this follows by the H¹ gluing lemma (weak derivatives computed by parts have cancelling internal boundary terms) and the zero-trace description of H¹₀. Vertices contribute no line-integral terms. The form is the sum of the tile gradient inner products. From B_c T = T A_c and symmetry, TᵗT commutes with every A_c. Therefore Q = T(TᵗT)^(−1/2) is orthogonal and still intertwines. Acting on the tile index, Q carries the trace conditions onto the new ones, including the reverse inclusion by Qᵗ. It preserves the L² inner product and the gradient form since the chart maps are isometries. The associated self-adjoint Dirichlet Laplacians are unitarily equivalent.

For permutation rather than signed edge data P_c there is an extra point. If the graph of distinct adjacent tiles is bipartite and D gives its two signs on the diagonal, then A_c = −D P_c D. Thus an unsigned intertwiner S between two such graphs gives the signed one D_new S D_old. One must check the bipartitions or verify signed identities directly. Almost conjugacy alone does not certify a plane gluing.

## Reproduction of BCDS pair 7₁

Use the point and line permutations printed in BCDS §4, in the source's labels 0–6. On the point side they are (01)(25), (02)(43), (04)(16). On the line side they are (04)(23), (01)(46), (02)(15). Each omitted letter is fixed with Dirichlet sign −1. The implementation in benchmark.py follows entries simultaneously around row/column orbits and keeps a signed orbital if every return gives consistent signs. Its 0/±1 basis spans the full linear intertwiner space because every generator either equates or negates the two entries. The sparse orbital is

```text
 0  1  1  0  1  0  0
 1 -1  0  1  0  0  0
 1  0 -1  0  0  0  1
 0  1  0  0  0 -1 -1
 1  0  0  0 -1  1  0
 0  0  0 -1  1  0 -1
 0  0  1 -1  0 -1  0
```

Its determinant is 24. Direct exact multiplication gives all three signed identities. Its Gram matrix has eigenvalues 9 (once) and 2 (six times). Stacking the three linear equations after vectorization gives a separate 147-by-49 integer system of rank 47. Run `python solution/benchmark.py`. In BCDS Figures 2–3 the two trees develop on acute scalene triangles sufficiently near equilateral, yielding distinct propellers distinguished by the central triangle formed by their three reflex corners. This is a reproduction of published data.

### A specified scalene tile and an exact congruence invariant

Take vertices (0,0), (1,0), (12/25,43/50). Use colors in the permutation order above, with color c opposite vertex c (numbered from zero). The charts are now specified by reflecting along the edges of the two trees from the central tile 0. The exact check constructs all fourteen triangles. For each pair in either development, a supporting edge of one separates their interiors. After removing the six internal sides in each, the nine remaining sides traverse one simple polygonal boundary, verified by segment intersections, with three reflex corners. Each union therefore has connected regular-open polygonal interior. Its squared diameter is the largest squared distance between two boundary vertices, since the diameter is unchanged on taking the convex hull. The two values in point, line order are

```text
4422819689 / 612312500       4442818473 / 618435625
```

Different diameters exclude every Euclidean congruence, including a reflection. Coordinates, side incidences, inequalities and distances here use exact rational arithmetic. A separate calculation multiplies homogeneous reflection matrices in SymPy and obtains the same diameters from all triangle vertices. [Geometry check](propeller_geometry.py)

### Numerical check on the known pair

Continuous piecewise linear finite elements on the same barycentric subdivision of each reference triangle, with the consistent mass matrix and exterior Dirichlet vertices removed, give the following approximations in the units of the coordinates above. The entries shown round identically on both domains. The point-side stiffness matrix was assembled from gradients of nodal basis functions and the line-side one from cotangents.

| Subdivisions per tile edge | First | Second | Third |
|---:|---:|---:|---:|
| 8 | 10.7157744 | 20.0920512 | 20.2736708 |
| 16 | 10.5482933 | 19.7529394 | 19.9283375 |
| 32 | 10.4980700 | 19.6624652 | 19.8351188 |

The maximum discrepancy within a row was below 2 × 10⁻¹² in this run. These are discrete eigenvalues on the known pair. The matrix and form argument above establishes equality of the full continuum spectra. [Numerical implementation](propeller_fem.py)
