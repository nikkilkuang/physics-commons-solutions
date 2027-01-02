# Local certificates

Use the metric convention H(u)=Vᵀexp(uS)V, S real symmetric, tr S=0, tr S²=1. At a critical point the eigenvalues below are those of the Hessian with this inner product. Changing the tangent convention rescales them.

## Exact arithmetic in the finite sum

Represent an integral basis by columns of B in Euclidean dimension five (Z₅,D₅) or in the sum-zero subspace of dimension six (the A lattices). Normalize BᵀB by its determinant. In the D case B generates the integer vectors of even coordinate sum, using columns eᵢ−e₅ for i<5 and 2e₅. The A basis is eᵢ−e₆. For A₅⁺² replace its last column by (2,2,−1,−1,−1,−1)/3, the second fundamental weight. Its last coefficient in the A basis is −1/3, so this gives precisely the index-three extension. Use B(BᵀB)⁻¹ for each dual; multiply a whole basis by a positive rational to clear denominators as needed. Scalar normalization then gives the same lattice metric. Dual geodesics have tangent −S in the dual physical frame.

For a chosen S let C,C′,C″ be BᵀB,BᵀSB,BᵀS²B, all with a common scale removed. Let c=det(C)⁻¹ᐟ⁵. For vectors accumulate integer norm Q, (Q′)² and Q″ before multiplying the squared norms and their derivatives by c. For a plane the squared norm uses c² and Q=ab−d², with a,b the squared lengths and d the inner product. Its derivatives are a′b+ab′−2dd′ and a″b+2a′b′+ab″−2(d′)²−2dd″. Formula Σ[f″(Q)(Q′)²+f′(Q)Q″] at the physical squared norms gives the directional Hessian. For f(Q)=2J_m(y)/√Q, y=2π√Q, the derivatives are
$$f'=-\frac{J_m+yJ_{m+1}}{Q^{3/2}},\qquad
 f''=\frac{3J_m+3yJ_{m+1}+y^2J_{m+2}}{2Q^{5/2}}.$$
For a vector kernel J_a(πQ) they are −πJ_{a+1} and π²J_{a+2}.

certify.py uses integer comparisons for every included vector and plane. A coordinate satisfies |xᵢ|≤√(K(C⁻¹)ᵢᵢ) when C[x]≤K. In a suffix of the enumeration the Schur complement gives the exact minimum over the omitted real coordinates, so every pruning test is safe. The minimum length is computed first, using the shortest coordinate column as an upper bound. The Gauss inequalities in solution.md bound both basis columns at the chosen area cutoff, since D/a+a/4 decreases for a≤2√(D/3). Determinant and length cutoffs are rounded upwards in the integer norm. Every sign-reduced generator pair is processed in order of length. Tied lengths are processed only in one order, with the two orderings combined in the integer weight. Each sublattice therefore contributes total weight six before division by six. Shells of equal integer Q have their counts and derivative moments added exactly. Computation uses checked integer bounds and Arb balls for scalar factors and kernels. The moment bounds use ‖S‖≤12, |Q′|≤p‖S‖Q and |Q″|≤p²‖S‖²Q, the latter two from the induced infinitesimal action on the p-th exterior power. The sums of accumulated moments are checked for overflow. No roundoff assumption about the double-precision optimizer is used in these enclosures.

## Truncation bounds

Let ℓ be a certified lower bound on the shortest physical length in the metric being summed. For squared vector norm ≤u and plane area ≤r use respectively
$$N_v(u)=(1+2\sqrt u/\ell)^5,\qquad
 N_P(r)=(1+4\sqrt r/\ell)^5(1+2r/\ell^2+2\sqrt r/\ell)^5.$$
The first bound packs disjoint balls of radius ℓ/2. For the second use |u₁|≤2√r, |u₂|≤r/ℓ+√r and count the ordered pair. At vector cutoff V≥4 and area cutoff R≥3, one omitted vector series in absolute value is bounded by v=2N_v(V+1)exp(−πV); a plane series by p=2N_P(R+1)exp(−2πR). Second derivatives along a unit tangent are bounded instead by 2(π(V+1)+1)v and 50p. To see this, J_a(x)≤exp(−x)/(x−max(a−1,0)), since log t≤t−1. For the range needed this is ≤2exp(−x)/x, including the kernels from two derivatives. For vectors use |Q′|≤Q, |Q″|≤Q. For plane area A=√Q use |A′|≤A, |A″|≤3A. Differentiating 2J_m(2πA)/A twice and inserting these bounds gives at most 4(5/y+5+y)exp(−y)/A≤50exp(−y). The values alone are bounded by exp(−πQ) and exp(−2πA). Sum by successive width-one bins above the cutoff. The ratios of the bin majorants are at most exp(−π)((V+2)/(V+1))^(7/2) and exp(−2π)((R+2)/(R+1))^(15/2), both below 1/2. The factor two covers the series. The certificate adds separate error balls for each metric, each signed term of (C), and each normalization. The same tail estimates apply at generic metrics to a complete finite enumeration.

## From two directions to fourteen

Signed coordinate permutations on Z₅,D₅ and their duals leave only scalar fixed symmetric matrices. Restriction to determinant plus one gives the same conjugation action since dimension five is odd. The fixed traceless tangent thus vanishes, proving exact stationarity. The diagonal traceless part is the four-dimensional standard irreducible of S₅. The ten off-diagonal lines have distinct sign characters and are permuted transitively, so this summand is irreducible as well. Test S=diag(1,−1,0,0,0) and S=E₁₂+E₂₁, each divided by its Frobenius norm.

On the A lattices, S₆ permutes the six coordinates of its sum-zero standard representation; the extended lattices are invariant since permuting the weight changes it by a root. Symmetric operators on this representation are symmetric six-by-six matrices with row sums zero. They are parametrized by the 15 off-diagonal entries, a permutation representation on unordered pairs. Its real commutant has dimension three, since ordered pairs of such pairs have three orbits, indexed by their intersection size. The scalars and the five-dimensional standard summand are inequivalent irreducibles, the latter given by P diag(a) P with Σaᵢ=0, P=I−11ᵀ/6. Their orthogonal complement is irreducible: a nontrivial orthogonal splitting would give at least four linearly independent commuting projections. The summands have dimensions 1,5,9. This proves zero gradient, and the Hessian is scalar on each of the last two summands. Test 6P diag(1,−1,0,0,0,0)P, then (e₁−e₂)(e₃−e₄)ᵀ plus its transpose. The latter has zero diagonal and row sums and is orthogonal to the first summand family. Divide each directional second derivative by tr S².

The entries below are rounded midpoints. Every displayed eigenvalue lies within 0.00001 of its listed number; the tighter Arb enclosures and exact enumeration counts are in data/certificates.json. The first and second columns within each pair have multiplicities 4,10 for the first three rows and 5,9 for the last four rows.

| L | Ê₃ first | Ê₃ second | Wilson first | Wilson second |
|---|---:|---:|---:|---:|
| Z₅ | 50.41147 | −11.07545 | 18.15483 | −3.97206 |
| D₅ | 13.13114 | 3.83668 | 4.56762 | 1.46282 |
| D₅* | 12.44796 | 4.10995 | 4.72085 | 1.40153 |
| A₅ | 21.31389 | −1.74201 | 7.38616 | −0.44801 |
| A₅* | 20.17779 | −1.11084 | 7.62675 | −0.58167 |
| A₅⁺² | −0.50913 | 10.38189 | −0.12439 | 3.72452 |
| A₅⁺³ | −0.30587 | 10.26897 | −0.17210 | 3.75102 |

Both D points are strict ambient local minima for both functions. The isolating value comparisons give Ê₃(D₅*)<Ê₃(D₅) and Wilson(D₅)<Wilson(D₅*). For example the certified Wilson values are 26.2315290918 ± 0.00000000004 and 26.2386146874 ± 0.00000000006. These local results do not settle either unrestricted classification question.
