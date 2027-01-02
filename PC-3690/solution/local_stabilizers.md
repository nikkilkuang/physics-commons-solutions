# Possible stabilizers of a further third-weight local minimum

> *Note added for this submission:* links to `../reviews/` point to the run's own written review passes. They are self-reviews by the authoring model (GPT-6.2 Astra), not independent reviews, and they are not included in these materials. Links to data files that are not included resolve only in the run's full data; the sha256 of every file of the run's `solution/` folder is in `../run_files.sha256.gz`.

Let \(H\) be an ambient local minimizer of \(\widehat E_3\) outside the two D orbits. The following restricts the entire stabilizer of \(H\) in \(SL(5,\mathbb Z)\). It uses the dimension-five rational form spaces with their integral centerings in the CARAT catalogue. [Catalogue construction and completeness assumption](strata.md) · [Local-minimum classification through dimension three](critical_three.md)

Let \(G=\{U\in GL(5,\mathbb Z):U^tHU=H\}\) and let \(V\) be the real space of its invariant symmetric forms. The group fixing every form in \(V\) equals \(G\). Indeed \(G\) fixes \(V\) pointwise by definition, and \(H\in V\) gives the reverse inclusion. Thus the full stabilizer occurs as the pointwise group of one catalogue form space even at a point of enhanced symmetry. The central element \(-I\) has negative determinant in rank five and supplies a bijection between the two determinant signs. The group computed for the stated quotient is the determinant-one half.

At a local minimum every proper primitive sublattice has covolume strictly above one. For ranks one and four this follows from the primal and reciprocal systole bounds. For ranks two and three it follows from the least-area bound and duality. A nontrivial integral orthogonal splitting of a determinant-one lattice has at least one summand of covolume at most one. Discard the 101 catalogue classes with the exhibited integral splitting witnesses. The critical census through dimension three then leaves no further minimum on those dimensions. For the order calculation retain the last repeated-block class as a separate row. The completed all-height four-dimensional comparison excludes it as well. [Integral splitting witnesses](data/split_classes.json) · [Local area floor](least_plane.md) · [Four-dimensional comparisons](hermitian_local_minima.md)

For every remaining catalogue row, let \(B\) be its positive integral base matrix and let \(F\) run over its integral invariant-form basis together with \(B\). For a simultaneous isometry with columns \(u_i\), one has \(u_i^t F u_j=F_{ij}\). In particular \(|(u_j)_i|^2\le (B^{-1})_{ii}B_{jj}\) by Cauchy–Schwarz. Enumerate each column in this exact finite coordinate box. The diagonal equations filter the candidates before recursively appending columns with all required pairings to earlier columns. A second construction uses a fraction-free completed-square ellipsoid enumeration, extends columns in reverse order using only \(B\), and tests every invariant form on the whole assembled matrix. Both give identical sets of integer matrices in all 24 rows. The determinant is tested exactly. The maximal coordinate range in either sign is two, so the checked integer product bounds suffice. [Both enumerations](local_minimum_stabilizers.py) · [All matrices and element orders](data/additional_minimum_stabilizers.json)

The entries below list determinant-one group orders and the numbers of integral catalogue classes. They are necessary possibilities for an additional minimum.

| Dimension | Group order (number of classes) |
|---|---|
| 4, single class before its all-height test | 12 (1) |
| 5 | 4 (1), 8 (8) |
| 6 | 4 (5), 6 (1), 8 (1) |
| 7 | 4 (3) |
| 8 | 2 (2) |
| 10 | 2 (1) |
| 14 | 1 (1) |

In particular the unconditional order bound from the first 36 four-dimensional results is 12. An order above eight would force the single indicated four-dimensional locus. The completed all-height exclusion of that locus reduces the bound to **eight**, with the 23 candidate classes in the last six rows. [Final four-dimensional review](../reviews/93-complete-four-dimensional-local-minima.md) No assertion of existence follows for any entry of the table.
