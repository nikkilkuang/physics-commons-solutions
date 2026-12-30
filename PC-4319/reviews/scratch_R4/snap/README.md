# PC-004319: static vacuum black holes in de Sitter space without an axial Killing field

**Claim type: full solution of the target**, that is of the existence question named in the problem text ("whether solutions
without an axial Killing field exist (for example, equal small black holes at the vertices of a regular polygon)"). The answer
is yes. With respect to the whole problem PC-004319 (classify all static triples) this settles one of the listed questions;
the classification itself remains open.

## Result

Let P be the vertex set of a regular n-gon (n >= 3) or of a Platonic solid, inscribed in the unit sphere. For every
sufficiently small m > 0 there is a smooth static vacuum triple (M,h,N) with Lambda = 3 (any Lambda > 0 after scaling)
such that

- M is a closed 3-ball minus n open balls; its boundary is one cosmological horizon and n black-hole horizons;
- every horizon is nondegenerate: |dN| = 1 on the cosmological horizon and |dN| = 1/(4m) on each black-hole horizon;
- the symmetry group of the configuration (dihedral, or the rotation group of the solid) acts by isometries and permutes
  the n black holes transitively;
- h has **no Killing field at all** (tangent to the boundary or not), in particular no axial one; the isometry group of
  (M,h) is finite, and the static spacetime -N^2 dt^2 + h has only the constant multiples of d/dt as Killing fields.

The holes sit near the points R p, p in P, with R^3 = sigma m to leading order, sigma = sum over the other vertices q of
1/(2|p-q|). The exact statement is Theorem 1.2 in `solution/solution.md`; it covers every finite orbit P of a finite group
G in O(3) whose point stabilisers fix only a line.

## Method

Gluing. Write the triple as the 4-dimensional metric N^2 dtau^2 + h, which must satisfy Ric = 3g. Glue n rescaled
Euclidean Schwarzschild metrics into de Sitter space by an explicit formula, solve the Einstein equation in divergence
gauge in weighted Hoelder spaces of tensors invariant under the finite symmetry group, up to one scalar obstruction, and
remove the obstruction by choosing the distance R (intermediate value theorem). A lemma on horizons with Gauss curvature
above 3 shows that every Killing field is tangent to the boundary, and a blow-up argument then excludes Killing fields.

The strategy is that of McCormick (arXiv:2612.13691), who treats black holes on a line and remarks, without proof, that
polygons should work. What is new here is listed in Section 12 of `solution/solution.md`: finite symmetry in place of
axial symmetry, the kernel on Schwarzschild without axial symmetry (all modes, both parities), an explicit approximate
solution, and the proof that there is no Killing field.

## How it was checked

- **Reviews.** Three reviews by AI agents with a fresh context, who saw only the written text: R1 (linear theory), R2 (nonlinear
  part, balancing, symmetry), R3 (the whole revised proof). R2 found one real gap (a Killing field need not be tangent to the
  boundary); it was closed by Lemma 10.1. R3: "Theorem 1.2 is proved as stated", no fatal or major problem, five minor
  points, all repaired afterwards. Reports: `reviews/`. No human expert has read the proof yet.
- **Computer algebra** for the mode equations and the algebraic identities (`solution/code/run_all.sh`, all checks pass).
- **Numerics, support only.** A finite-element solution of the full nonlinear projected problem reproduces the balancing
  formula for the square (deviation about 0.05, 0.012, 0.003 at m = 1e-3, 1e-4, 1e-5) and gives balanced solutions for the
  square and the octahedron at m = 1e-3. No error bounds; not part of the proof.

## Files

- `solution/solution.md`: statement and complete proof. `solution/solution.html`: the same text with rendered formulas (opens
  in a browser, no network needed). `solution/novelty.md`: novelty check.
- `solution/code/` (`code` is a link to it): `kernel/` computer algebra for the mode equations on Schwarzschild; `balance/`
  checks of the balancing formula, of the error of the approximate solution, and of the configurations; `killing/` identities
  of Lemma 10.1; `fem/` finite-element test of the whole scheme; `novelty/` arXiv and INSPIRE queries. Outputs are next to the
  scripts (`out_*.txt`, `fem/out/`).
- `reviews/`: reports of the reviewers, the versions they read (`solution_v1_reviewed.md`, `solution_v2_reviewed.md`), their scripts.
- `plan.md`, `log.md`, `status.json`: plan with status marks, chronological log, current state. `sources/`: papers opened.

## Reproduction

Quick checks (Python 3.12 with sympy, numpy, scipy), all in parallel, about 90 s on 8 cores:

```
solution/code/run_all.sh
```

Single checks are listed in Section 11 of `solution/solution.md`. The finite-element test needs netgen, jax and pypardiso;
set-up and commands are in `solution/code/fem/README.txt`, outputs in `solution/code/fem/out/`.

## Sources used

- S. McCormick, arXiv:2612.13691, https://arxiv.org/abs/2612.13691 (read in full; method).
- LeFloch and Rozoy, arXiv:2610.34555, https://arxiv.org/abs/2610.34555 (introduction; two-hole balance d^3 = 2m used as
  a consistency check), and arXiv:2611.31019, https://arxiv.org/abs/2611.31019 (abstract and list of theorems).
- Tian, arXiv:2612.29932, https://arxiv.org/abs/2612.29932 (introduction).
- Ozuch, arXiv:2610.08052, https://arxiv.org/abs/2610.08052 (abstract and statements on static metrics).
- Katona and Lucietti, arXiv:2309.04238, https://arxiv.org/abs/2309.04238 (abstract).
- Lucietti, "Intrinsic rigidity of extremal horizons and black hole uniqueness", Gen. Relativ. Gravit. 58, 79 (2026),
  https://doi.org/10.1007/s10714-026-03584-5 (web page, passages on static black holes in de Sitter space): says that their
  classification is incomplete; not used in the proof.
- Dias, Gibbons, Santos and Way, arXiv:2303.07361, https://arxiv.org/abs/2303.07361 (sections on Newton-Hooke theory and
  conclusions): the balance condition for static "central configurations"; numerical binaries; N > 2 mentioned as possible.
- Alexakis, arXiv:2612.32747, https://arxiv.org/abs/2612.32747, and Huang, Li, Li and Zhu, arXiv:2612.44998,
  https://arxiv.org/abs/2612.44998 (hypotheses of the main theorems): no conflict, see `solution/novelty.md`.
- For the novelty check, parts of arXiv:2612.46732, 2612.45148, 2612.45232, 2610.10425, 2610.18219, 2610.29882, 2406.10333
  (see `solution/novelty.md`).

Textbook facts used without proof, and without opening a source, are listed in Section 12 of `solution/solution.md`.

## Limitations

- m_0 is not explicit; only small, equal black holes in symmetric positions are covered. Areas and surface gravities in
  general, and the rest of the classification, are not addressed.
- The mode equations on Schwarzschild (Appendix A) are verified by computer algebra; their derivation is not written out.
- The numerical work carries no error bounds and uses values of m larger than those admitted in the proof.
- That polygons should work was expected in the literature (McCormick's remark; Dias et al.); the novelty is the proof.
  Newer work was searched on arXiv (submissions up to 2026-12-30) and, through citations, on INSPIRE-HEP only.
