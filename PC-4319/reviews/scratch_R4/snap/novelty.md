# Novelty check (done 2026-12-30, before any claim)

**What was searched.** arXiv API, submission dates 2026-11-20 to 2026-12-31, 34 queries in two passes
(`code/novelty/arxiv_search.py`, `code/novelty/arxiv_retry.py`; raw results in `sources/novelty_202612.tsv`,
`sources/novelty_retry.tsv`). One query of the first pass ("without axial symmetry" etc.) failed with HTTP 429 and was
replaced by two reworded queries in the second pass. Titles of all hits were read; abstracts or sources of the relevant
ones were opened.

INSPIRE-HEP, 2026-12-30 (`code/novelty/inspire_citations.py`, results in `sources/inspire/`): all papers citing the four
key sources with an INSPIRE record. McCormick 2612.13691 is cited only by Tian 2612.29932; LeFloch-Rozoy 2610.34555 by
Tian, McCormick and LeFloch-Rozoy 2611.31019; the latter by Tian and McCormick; Katona-Lucietti 2309.04238 by 16 records,
none of which constructs a static solution with three or more horizons judging from the titles. Ozuch 2610.08052 has no
INSPIRE record. (A first script, `inspire_search.py`, used a wrong syntax for its citation queries; its last three result
blocks are unrelated papers and were ignored.) A paper that cites none of these and whose title and abstract use none of
the query terms would be missed.

**Result.** No paper found constructs a static vacuum solution with Lambda > 0, three or more horizons and no axial
Killing field.

Closest items, all opened:

- McCormick, arXiv:2612.13691 (8 Dec 2026): any number of small black holes on a line in de Sitter or
  Schwarzschild-de Sitter space, O(2)-symmetric. Its last remark in the section on the balancing formula says: "placing
  small black holes of equal mass at the vertices of a regular polygon of the appropriate size, centred at the centre of
  de Sitter space, should give further solutions, with the axial symmetry used here replaced by a dihedral symmetry.
  However, we do not pursue this further here." So the result was expected, and is not proved there. The present proof
  follows the same strategy (4-dimensional lift, divergence gauge with the Einstein tensor, weighted Hoelder spaces,
  Lyapunov-Schmidt reduction).
- LeFloch-Rozoy, arXiv:2610.34555 and arXiv:2611.31019: two small black holes in de Sitter, two in
  Schwarzschild-de Sitter; axisymmetric.
- Ozuch, arXiv:2610.08052 (Wick rotation of toric Einstein metrics): static, axisymmetric, equal surface gravities.
  Li-Sun arXiv:2610.10425, Broder-Lafuente arXiv:2610.18219, Chu-Stern arXiv:2610.29882: Einstein metrics on closed
  4-manifolds with torus symmetry.
- Tian, arXiv:2612.29932 (18 Dec 2026): uniqueness for axisymmetric static triples on S^2 x I. Its introduction lists the
  known multi-horizon solutions; all are axisymmetric.
- Liu-Tan-Yan arXiv:2612.46732 (29 Dec 2026) and Liu-Tan-Yan-Zhang arXiv:2612.45148, Li-Sun arXiv:2612.45232: positive
  Einstein metrics on closed 4-manifolds, the first two with identity component of the isometry group equal to S^1. These
  are glued from Riemannian Kerr (a = +-1/sqrt 3 in 2612.46732) and Chen-Teo spaces. The papers make no statement about
  static metrics; the circle action converges near each filling to the rotating Kerr or Chen-Teo one, which is not
  hypersurface-orthogonal, so they do not give static triples.
- Dias-Gibbons-Santos-Way, arXiv:2303.07361 (2023), "Static Black Binaries in de Sitter": numerical construction of two
  equal static black holes in de Sitter space, axisymmetric. It derives the condition for static "central configurations"
  of N black holes from Newton-Hooke theory, x_a/l^2 = sum_{b != a} m_b (x_a-x_b)/|x_a-x_b|^3, and says in the conclusions:
  "We could also consider central configurations containing N>2 static black holes in the static patch of de Sitter",
  mentioning that for N >= 13 minimal energy central configurations do not lie on a regular polyhedron. So the existence
  of such solutions was expected; no solution with N>2 is constructed there. For equal masses at the points R p_a their
  condition reads R^3 = sigma M, which is exactly the leading-order balance of the present proof (checked numerically for
  polygons and Platonic solids).
- Lucietti, "Intrinsic rigidity of extremal horizons and black hole uniqueness", Gen. Relativ. Gravit. 58, 79 (2026),
  https://doi.org/10.1007/s10714-026-03584-5 (survey, July 2026; opened as a web page): "even the classification of static black
  holes in de Sitter is incomplete", with reference to the numerical binaries above. No construction for Lambda > 0.
- Dias-Santos-Way, arXiv:2406.10333, "Spinning Black Binaries in de Sitter space": numerical, axisymmetric, rotating.

**Possible conflicts with nonexistence or rigidity theorems (none).**

- Huang-Li-Li-Zhu, arXiv:2612.44998 (28 Dec 2026), "Nonexistence of smooth stationary vacuum multi-black-hole
  configurations": asymptotically flat, so Lambda = 0.
- Alexakis, arXiv:2612.32747 (Dec 2026), "Extension of symmetry and the uniqueness of black holes": constructs a rotational
  Killing field, with a sketch for Lambda != 0. All horizons are assumed to be rotating, i.e. the stationary field T does
  not vanish identically on the bifurcation sphere. For static triples T vanishes there, so the theorem does not apply.
