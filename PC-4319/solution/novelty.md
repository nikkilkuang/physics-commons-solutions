# Novelty check

Done on 2026-12-30: items 1, 2 and 5 before the claim, items 3 and 4 after review R4, item 6 after review R7, item 7 later. Corrected
after reviews R9 and R10, which compared the statements below with the papers.

**What was searched** (all on 2026-12-30). Titles of all hits were read; abstracts or sources of the relevant ones were opened.

1. arXiv API, submissions from 2026-11-20 on, 34 queries in two passes (`code/novelty/arxiv_search.py`,
   `code/novelty/arxiv_retry.py`; results in `sources/novelty_202612.tsv`, `sources/novelty_retry.tsv`). One query of the
   first pass ("without axial symmetry" etc.) failed with HTTP 429 and was replaced by two reworded queries in the second.
2. arXiv API, submissions from 2026-12-25 on, 7 queries, 09:31 UTC (`code/novelty/arxiv_final.py`,
   `sources/novelty_final1.tsv`): one paper not seen before, unrelated.
3. arXiv API without a date limit, 15 queries (`code/novelty/older_papers.py arxiv`; `sources/novelty_older_arxiv.tsv`,
   `sources/novelty_older_arxiv2.tsv`): static solutions with several black holes and a cosmological constant, static
   triples, vacuum static spaces, gluing of Einstein metrics, black holes with polygonal, polyhedral or dihedral symmetry,
   static black holes without axial symmetry. (In the first run one query was too broad, 539 hits; it was replaced by the
   five precise ones in the second file.)
4. INSPIRE-HEP without a date limit, 6 queries in the abstracts (`code/novelty/older_papers.py inspire`;
   `sources/inspire/abstracts.tsv`, 104 records).
5. INSPIRE-HEP, citations (`code/novelty/inspire_citations.py`, results in `sources/inspire/`): all papers citing the four
   key sources with an INSPIRE record. McCormick 2612.13691 is cited only by Tian 2612.29932; LeFloch-Rozoy 2610.34555 by
   Tian, McCormick and LeFloch-Rozoy 2611.31019; the latter by Tian and McCormick; Katona-Lucietti 2309.04238 by 16 records,
   none of which constructs a static solution with three or more horizons judging from the titles. Ozuch 2610.08052 has no
   INSPIRE record.
   (Not usable: the citation queries of the first script `inspire_search.py` and the four queries with the word `abstract` in
   `inspire_citations.py` had a wrong syntax. Item 4 replaces them.)
6. Semantic Scholar without a date limit, 10 queries in titles and abstracts (`code/novelty/semantic_scholar.py`;
   `sources/novelty_s2.tsv`, 76 records), because it also covers journals that are not on arXiv. It contains the papers of
   December 2026 (for example McCormick and Tian). No further construction with Lambda > 0; the other hits on static spaces with
   Lambda > 0 are uniqueness and rigidity theorems, area bounds and spectral results.
7. arXiv API, complete listing instead of queries: all 4015 submissions in gr-qc or math.DG (primary or cross-listed) from
   2026-10-25, the date of LeFloch-Rozoy 2610.34555, to 2026-12-29 (`code/novelty/arxiv_listing.py`, 17:07 to 17:12 UTC;
   `sources/novelty_listing0.tsv`, `sources/novelty_listing1.tsv`). Eleven filters on titles and abstracts
   (`code/novelty/listing_filters.py`) select 396 papers. The titles of these and of all 207 papers from 26 December on were
   read (581 titles), the abstracts of the nine that could be relevant, and the source of arXiv:2611.32478 (see below). No further
   construction with Lambda > 0. The nine cited arXiv papers looked up in the same run had no new version.
8. Papers that cite Masood-ul-Alam and Yu (2015), see "Possible conflicts" below: Semantic Scholar lists seven
   (`code/novelty/s2_citations.py`, 18:31 UTC; `sources/masood/s2_citations.tsv`), among them McCormick, Dias et al. and the journal
   version of Borghini-Chrusciel-Mazzieri. INSPIRE has no record of that paper (`code/novelty/masood_yu_citations.py`).

**Limits of the search.** Only arXiv, INSPIRE and Semantic Scholar were searched, by words in titles and abstracts and by
citations. A paper that cites none of the key sources and whose title and abstract use none of the query terms would be
missed; for submissions to gr-qc and math.DG since 25 October 2026 this gap is smaller because of item 7. MathSciNet, zbMATH and
unpublished work were not searched.

**Result.** No paper found constructs a static vacuum solution with Lambda > 0, three or more horizons and no axial
Killing field.

Closest items, all opened:

- McCormick, arXiv:2612.13691 (8 Dec 2026): any number of small black holes on a line in de Sitter or
  Schwarzschild-de Sitter space, O(2)-symmetric. Remark 5.18: "We expect the same ideas to give more general static
  solutions. For example, placing small black holes of equal mass at the vertices of a regular polygon of the appropriate size, centred
  at the centre of de Sitter space, should give further solutions, with the axial symmetry used here replaced by a dihedral symmetry.
  However, we do not pursue this further here." So the result was expected, and is not proved there. The present proof
  is an adaptation of the one in that paper (4-dimensional lift, divergence gauge with the Einstein tensor, weighted
  Hoelder spaces, Lyapunov-Schmidt reduction); Section 12 of `solution.md` has a table of the counterparts.
- LeFloch-Rozoy, arXiv:2610.34555 (25 Oct 2026) and arXiv:2611.31019 (23 Nov 2026): two small black holes in de Sitter, two in
  Schwarzschild-de Sitter; axisymmetric. Read closely on 2026-12-30, 16:40 to 16:55 UTC, after the proof was written. They use the same
  scheme as McCormick and the present proof: gluing, weighted Hoelder spaces, one scalar unknown for the displacement of a hole,
  choice of the positions. The first paper has an explicit approximate solution, shows without any symmetry that the kernel on de
  Sitter space is zero (Lemma 4.4, another gauge), and shows that the displacement tensor spans the decaying kernel on Schwarzschild
  for axisymmetric tensors without odd modes (Proposition 4.7). Neither paper mentions configurations that are not on a line
  (text search for polygon, polyhedron, Platonic, dihedral, non-axisymmetric and similar words). So the present result does not
  follow from them. New here: finite symmetry group, holes that are not on a line, no Killing field. Section 12 of `solution.md` lists
  the common parts.
- Kernel on Schwarzschild without axial symmetry (Proposition 4.6): **the result is known**; until review R9 this file said only that
  the facts are known in physics.
  Haefner-Hintz-Vasy, arXiv:1906.00860v2: without any symmetry, a stationary solution of the linearised vacuum equation on
  Schwarzschild that is smooth across the future horizon and decays at a rate between r^0 and r^-1 is up to gauge a variation of the mass or
  a rotation (Theorem 8.1); in the gauge
  div k = (1/2) d tr k the kernel is 7-dimensional (Propositions 1.3 and 9.1), and the static tensors in it are the T^(v) of the present
  proof ((6.7), (7.33), (9.3b); checked by R9 with sympy, `reviews/scratch_R9/check_hhv.py`).
  Kodama, arXiv:hep-th/0403239v2, Theorem 1 and Proposition 1: the result up to gauge, in all dimensions and for every Lambda.
  Andersson-Araneda, arXiv:2601.17206v1, Theorem 1.1: infinitesimal rigidity of Hermitian non-Kaehler ALF gravitational instantons.
  arXiv:2612.45148 (Proposition 5.1), 2612.45232 (Proposition 2.3) and 2612.46732 (Proposition 5.1): decaying kernel in a fixed gauge on
  one Riemannian Kerr space (a = +-m/sqrt 3; the third also on a Chen-Teo space), for tensors invariant under the Killing field that
  corresponds to d/dtau, without axial symmetry.
  Hui-Joyce-Penco-Santoni-Solomon, arXiv:2010.00593, Section 4.3: in four dimensions an even static perturbation of type l >= 2 that is
  regular at the horizon and not pure gauge grows at infinity (part of the computation of the Love numbers, which vanish in four
  dimensions; earlier Binnington-Poisson, arXiv:0906.1366, abstract). Sen, arXiv:1205.0971, Section 2.4 and Appendix A: three
  normalisable translational zero modes.
  So only an elementary proof for static tensors, in the gauge and the function spaces used here, is added.
- Ozuch, arXiv:2610.08052 (Wick rotation of toric Einstein metrics): static, axisymmetric, equal surface gravities.
  Li-Sun arXiv:2610.10425, Broder-Lafuente arXiv:2610.18219, Chu-Stern arXiv:2610.29882: Einstein metrics on closed
  4-manifolds with torus symmetry.
- Tian, arXiv:2612.29932 (18 Dec 2026): uniqueness for axisymmetric static triples on S^2 x I. Its introduction lists the
  known multi-horizon solutions; all are axisymmetric.
- Liu-Tan-Yan arXiv:2612.46732 (29 Dec 2026) and Liu-Tan-Yan-Zhang arXiv:2612.45148, Li-Sun arXiv:2612.45232: positive Einstein
  metrics on closed 4-manifolds (2612.45148 also on S^n, n >= 10), the first two with identity component of the isometry group equal
  to S^1. These are glued from Riemannian Kerr spaces (a = +-1/sqrt 3 in 2612.46732, which also uses Chen-Teo spaces). For their
  statements on the kernel on Kerr spaces see above. The papers make no statement about static metrics; the circle action converges
  near each filling to the rotating Kerr or Chen-Teo one, which is not hypersurface-orthogonal, so they do not give static triples.
  Two of these papers exclude further Killing fields by a compactness argument (2612.45148, Proposition 6.4; 2612.46732, p. 51). Section 10
  of `solution.md` uses this method too; its limit is flat space, so the distances to the horizons are needed in addition.
- Dias-Gibbons-Santos-Way, arXiv:2303.07361 (2023), "Static Black Binaries in de Sitter": numerical construction of two equal static
  black holes in de Sitter space, axisymmetric. It derives the condition for static "central configurations" of N black holes from
  Newton-Hooke theory, x_a/l^2 = sum_{b != a} m_b (x_a-x_b)/|x_a-x_b|^3, and says in the conclusions: "We could also consider
  central configurations containing N>2 static black holes in the static patch of de Sitter", mentioning that for N >= 13 minimal
  energy central configurations do not lie on a regular polyhedron and that they expect "the equivalent property within general
  relativity". So the existence of such solutions was expected; no solution with N>2 is constructed there. For equal masses at the
  points R p_a their condition reads R^3 = sigma M, which is exactly the leading-order balance of the present proof: since |p_a| =
  |p_b| = 1, p_a.(p_a - p_b) = |p_a - p_b|^2/2, so the component of the sum along p_a is M/(2R^2) sum_{b != a} 1/|p_a - p_b| = sigma
  M/R^2, and the other components vanish by symmetry.
- Lucietti, "Intrinsic rigidity of extremal horizons and black hole uniqueness", Gen. Relativ. Gravit. 58, 79 (2026),
  https://doi.org/10.1007/s10714-026-03584-5 (survey, July 2026; opened as a web page): "even the classification of static black
  holes in de Sitter is incomplete", with reference to the numerical binaries above. No construction for Lambda > 0.
- Dias-Santos-Way, arXiv:2406.10333, "Spinning Black Binaries in de Sitter space": numerical, axisymmetric, rotating.
- Ridgway-Weinberg, arXiv:gr-qc/9503035 (1995), "Static Black Hole Solutions without Rotational Symmetry" (abstract read):
  static black holes without any rotational symmetry, but with matter (charged vector mesons), one horizon, perturbative.
  Not vacuum, so no overlap.

**Possible conflicts with nonexistence, uniqueness or rigidity theorems (one published claim, refuted in print; no other).**

- **Masood-ul-Alam and Yu**, "Uniqueness of de Sitter and Schwarzschild-de Sitter spacetimes", Comm. Anal. Geom. 23 (2015) 377-387,
  doi:10.4310/CAG.2015.v23.n2.a7 (read in full, 17:51 to 18:08 UTC): Theorem 2.3 says that a static solution with Lambda > 0 whose boundary
  has more than one component, each a 2-sphere, is a Schwarzschild-de Sitter solution, "In particular, the V=0 set has only two connected
  components." This contradicts Theorem 1.2, and also the results of McCormick, LeFloch-Rozoy and Dias et al. The argument: let G be the
  Green function of the conformal Laplacian on the double of M with pole q on the horizon; two expansions at q are said to force the mass m
  of G^4 g to be zero; so G^4 g is Euclidean by the positive mass theorem. This argument would apply to Schwarzschild-de Sitter space
  itself, whose double is S^2 x S^1; but S^2 x S^1 minus a point is not R^3. **This objection is published**: by Borghini, Chrusciel and Mazzieri
  (Arch. Ration. Mech. Anal. 247 (2023), article 22, https://doi.org/10.1007/s00205-023-01860-1, in the introduction, just before the summary
  of the paper: "The claims in [45] are based on calculational mistakes"; this is not in arXiv:1909.05941v1) and by Dias et al.
  (arXiv:2303.07361, p. 4; on p. 5 they thank Borghini, Mazzieri and Unger for correspondence on the paper). McCormick, p. 2: the claimed proof "is now
  understood to be incorrect"; p. 3: "these results contradict the uniqueness claimed" there. The Crossref record of the paper
  (data of 2025-10-07, `sources/masood/doi_a7.json`) names no erratum.
- Two uniqueness theorems for Schwarzschild-de Sitter space have a hypothesis on the set where N is maximal: it is a regular surface
  (LeFloch-Rozoy, C. R. Math. Acad. Sci. Paris 348 (2010) 1129-1132, arXiv:1009.0936, Theorem 1), or it separates M into an outer and an
  inner region with the same virtual mass (Borghini-Chrusciel-Mazzieri, Arch. Ration. Mech. Anal. 247 (2023), no. 2, 22, arXiv:1909.05941,
  Theorem 1.1). McCormick shows in Section 5.9 that small holes added to Schwarzschild-de Sitter space violate this. It fails here too: to
  leading order N = 1 - D^2 W(x/D), D^3 = sigma m, W(y) = |y|^2/2 + (1/sigma) sum_b 1/|y-p_b|, and W has its minimum at isolated points
  only: 2 points on the axis for the regular n-gons with 3 <= n <= 8, and 4, 8, 6, 1, 1 points for the tetrahedron, octahedron, cube,
  icosahedron and dodecahedron, with positive definite Hessian (numerical: `code/novelty/max_set.py`, output `max_set.out`; the same
  result with R9's own program; R10, own program: also two points on the axis for n = 9 to 30 and ten larger n up to 472, and only the centre
  for n = 473 to 475, 500, 700, 1000). This is a test of examples, not a proof for all admissible P. Statements read, not the proofs.
- Huang-Li-Li-Zhu, arXiv:2612.44998 (28 Dec 2026), "Nonexistence of smooth stationary vacuum multi-black-hole
  configurations": asymptotically flat, so Lambda = 0.
- Alexakis, arXiv:2612.32747 (Dec 2026), "Extension of symmetry and the uniqueness of black holes": constructs a rotational
  Killing field, with a sketch for Lambda != 0. All horizons are assumed to be rotating, i.e. the stationary field T does
  not vanish identically on the bifurcation sphere. For static triples T vanishes there, so the theorem does not apply.
- Rocha de Farias, arXiv:2611.32478 (24 Nov 2026), "Area-minimizing surfaces and the rigidity of three-dimensional
  electrostatic systems" (Theorems C and D and final remarks read in the source): necessary conditions for compact static systems
  with several horizons and Lambda > 0. An unstable horizon has larger area than all others together, every other horizon S is
  stable with Lambda |S| <= 4 pi, and M is a spherical space form minus balls. The solutions here satisfy this for small m: M is
  S^3 minus balls, and by part 5 of Theorem 1.2 and Gauss-Bonnet the black-hole horizons have area 16 pi m^2 (1 + o(1)) and the
  area of the cosmological horizon tends to 4 pi. For the vacuum case the paper attributes the uniqueness of the unstable horizon, the
  topology if one horizon is unstable (a ball minus balls) and the finiteness of pi_1(M) to Ambrozio (next item).
  For more than two horizons the final remarks name only the speculation of Boucher, Gibbons and Horowitz and the solutions of
  Dias et al., found "numerically, without a rigorous proof". (Ambrozio, arXiv:1503.03803, p. 3, also says that examples with more than two
  boundary components were speculated on by Boucher, Gibbons and Horowitz.)
- Two more necessary conditions, both satisfied here for small m. Ambrozio, J. Differential Geom. 107 (2017) 1-45, arXiv:1503.03803,
  Theorem C: sum_i kappa_i (Lambda |S_i| - 4 pi) < 0 for compact simply connected static triples other than the hemisphere and the
  cylinder; here the left side is 8 pi - pi n/m + o(1). Borghini-Mazzieri, Commun. Math. Phys. 377 (2020) 2079-2158, arXiv:1711.07024,
  Theorem 1.4(ii): |S_a| <= 4 pi r_-(mu)^2, where mu is the mass of the Schwarzschild-de Sitter space whose black-hole horizon has the
  normalised surface gravity 1/(4m max N); equality holds for Schwarzschild-de Sitter space, so this is a sharp test. To leading order it
  says min W <= 5/2 + (3/2) sigma^(-2/3), which holds: compare min W with the mean of W over the sphere of radius sigma^(-1/3) about p_a
  (found by R9, `reviews/scratch_R9/check_penrose.py`; checked by me).
- Rigidity theorems for vacuum static spaces found in Semantic Scholar (abstracts read, for example arXiv:2101.05621,
  arXiv:2307.05989, and arXiv:2610.11726 for dimension >= 4): these three assume nonnegative Ricci or sectional curvature, or a
  constant norm of the Ricci tensor. The solutions here satisfy none of this: Ric(n,n) = 3 - K_S < 0 at the black-hole
  horizons, and |Ric| is of order 1/m^2 there but bounded far from the holes. Other theorems in that list assume harmonic curvature or
  conditions on the Bach or Weyl tensor; for the uniqueness theorems see the first two items.
