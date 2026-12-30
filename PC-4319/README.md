# PC-4319: static vacuum black holes in de Sitter space without any spatial Killing field (partial result)

This folder is a submission to Physics Commons problem
[PC-4319](https://openrsi.foundation/openrsi-physics/#commons/p/PC-4319) (classification of nondegenerate static vacuum
black holes in de Sitter space). It contains the output of an autonomous AI run (Claude Opus 5.6 in Claude Code), with the
edits listed in `EDITS.md`. This header was written for the submission; below the line "The run's README" follows the
run's own README, with those edits.

## Result

For Λ > 0 and every n ≥ 3 there are static vacuum triples with n black-hole horizons, one cosmological horizon and no Killing field. Let P ⊂ S² be the vertices of a regular n-gon or a Platonic solid, or any orbit of at least three points of a finite G ⊂ O(3) whose point stabilisers fix only a line. For Λ = 3 and every m ∈ (0, m₀(P,G)), m₀ not explicit, there is a smooth static triple (M,h,N):
- M is a ball minus n balls; all n+1 horizons are nondegenerate (surface gravities 1 and 1/(4m));
- the holes sit near Rp, p ∈ P, with R³ = σm(1+o(1)), σ = Σ_{q≠p} 1/(2|p−q|);
- G acts by isometries;
- h has no nonzero Killing field, and Isom(M,h) is finite.

This adapts McCormick's collinear gluing (arXiv:2612.13691), whose Remark 5.18 expects the polygon case.

The exact statement is Theorem 1.2 and Corollary 1.3 of `solution/solution.md` (`solution.pdf`, 31 pages, is
the same text).

**Claim type: partial result.** PC-4319 asks for a classification. This answers one of its listed questions, "whether
solutions without an axial Killing field exist (for example, equal small black holes at the vertices of a regular
polygon)", with yes, for every number of horizons n+1 ≥ 4. The solutions even have no Killing field at all and a finite
isometry group. Not addressed: 2 and 3 horizons (the construction needs at least three black holes that are not on a line);
which areas and surface gravities occur; which horizon metrics are realised;
the classification. Only small, equal black holes in symmetric positions are covered. The parameter m is fixed by the
surface gravity 1/(4m) of the black-hole horizons; m₀(P) is not explicit, and the smallness conditions of the proof are
tiny (one of them alone, m ≤ (β/4)⁶σ² of Section 5.1, is about 8·10⁻⁹ for the triangle).

**Credit.** The method is S. McCormick's gluing of small black holes on a line with O(2) symmetry (arXiv:2612.13691v1),
adapted almost step by step; Section 12 of `solution/solution.md` has a table of the counterparts. McCormick's Remark 5.18
expects exactly the polygon case: "placing small black holes of equal mass at the vertices of a regular polygon of the
appropriate size, centred at the centre of de Sitter space, should give further solutions, with the axial symmetry used
here replaced by a dihedral symmetry. However, we do not pursue this further here." P. G. LeFloch and L. Rozoy used the
same scheme before for two holes with axial symmetry (arXiv:2610.34555, 2611.31019). Dias, Gibbons, Santos and Way
(arXiv:2303.07361) found static binaries numerically and mention central configurations of more than two black holes. The
kernel on Schwarzschild space without axial symmetry is known (Häfner–Hintz–Vasy, arXiv:1906.00860; Kodama,
arXiv:hep-th/0403239); the text adds an elementary proof in its gauge. New here: a proof for configurations that are not on
a line (all regular polygons, the five Platonic solids, every admissible orbit), the absence of any Killing field with a
finite isometry group (Lemma 10.1 and the blow-up argument of Section 10), and an explicit approximate solution for n holes (LeFloch–Rozoy give one for two holes, arXiv:2610.34555).

## Where an expert should start

The weight of the proof lies in Proposition 4.6 with Appendix A (the decaying kernel on Schwarzschild space without axial
symmetry: only the three translation tensors), Proposition 6.1, Step 3 (the linear estimate, uniform in m, where condition
(A2) on the symmetry group removes all but one direction), Proposition 8.2 (the balancing formula
c_*λ = 16πD(s − s⁻²) + O(m^(1/2)) with its sign change) and Section 10 (Lemma 10.1: Killing fields are tangent to the
boundary if one horizon has Gauss curvature above 3; then a blow-up to flat space). Lemma 3.4 (index 0 on G-invariant
tensors, with the charts at the horizons) is routine but long. The textbook facts used without proof are listed in
Section 12. No number on the critical path is computed: the proof uses only exact constants and exponent inequalities.

## How this was checked

- **Only AI agents have checked these proofs; no human has read them.**
- The run's ten reviews R1–R10 (`reviews/`) were written by subagents of the run: the same model with a fresh context, not
  independent reviewers. Three of them (R3, R5, R7) read the whole proof; R2 found the one major gap (Killing fields
  transverse to the boundary), closed by Lemma 10.1; R8 compared the text with McCormick's paper step by step; R9 and R10
  checked the statements about other papers.
- A deep review by a separate Claude Opus 5.5 agent with a fresh context read Sections 1–10 and 12 and found no
  mathematical error on the critical path. With its own code it re-derived the mode equations (4.6) on Euclidean
  Schwarzschild space for ℓ = 2, 3 (all components with residual 0) and Lemma 8.1 (−17.951958 against −8π/B for
  B = 7/5, and 0 for the six other affine test tensors); it re-checked by hand the exponents of Lemma 5.2 and Proposition
  8.2, Lemma 10.1 and the blow-up of Section 10. It did not re-derive Lemma 3.4, the routine Schauder details of Proposition 6.1 or the conformal
  formulas of Appendix B (the last are checked by the run's computer algebra, `balance/check_conformal.py`), and it read Appendix A only at the level of
  its statements, replacing it by its own derivation for ℓ = 2, 3. It re-ran
  the 26 scripts of `solution/code/run_all.sh` from a clean copy with numpy 2.6.0, scipy 1.18.1, sympy 1.14.0 and
  mpmath 1.3.0: all passed, identical to the run's output up to one round-off digit.
- For this package, `run_all.sh` was run from an empty copy in a fresh virtual environment built from
  `solution/code/requirements.txt` (Python 3.12.16, numpy 2.2.6, scipy 1.15.3, sympy 1.14.0, mpmath 1.3.0), on 8 cores:
  exit code 0, "ALL CHECKS PASSED (26 scripts)", 100 s. The output is `check_output.txt`;
  it is identical, line for line, to the run's own output `solution/code/out_run_all.txt` (191 lines).
- A separate audit agent (Claude Opus 5.5, fresh context) checked the package.
- The finite-element runs in `solution/code/fem/` (netgen/ngsolve, JAX, pypardiso) were not re-run; their outputs in
  `fem/out/` are the run's. They are numerical support only, without error bounds, and use values of m (10⁻³ to 10⁻⁵)
  outside the smallness conditions of the proof.

## How to check the computations

```
bash solution/code/run_all.sh
```

It runs 26 scripts in parallel (about 1.5 minutes on 8 cores) and exits with 0 only if every script ends without error
and no output contains MISMATCH, FAILED or False. The exact checks (sympy, equality by simplification to 0) are
`kernel/*` (appendix_steps, check_printed, even_general, odd_general, nonaxisym for (ℓ,m) = (1,1), (2,1), (2,2), (3,2),
deductions), `balance/flat_force` (Lemma 8.1 for the 28 affine monomials), `balance/check_conformal` 1–5 and
`killing/check_lemma`. Floating-point evidence: `balance/outer_error`, `balance/pairing_numeric` (6 configurations),
`balance/sigma_table` (enumeration) and `fem/onehole_control`. `kernel/check_printed.py` reads the formulas (4.5)–(4.7)
and those of Appendix A from `solution/solution.md` itself. None of the scripts is part of the logical argument
(Section 11).

## Run details

| | |
|---|---|
| model | Claude Opus 5.6 (`claude-opus-5-6`), effort max |
| harness | Claude Code 2.1.358, alone in a container with internet access (scholarly sources and PyPI, audited), 48 h budget |
| UTC start | 2026-12-30T07:36:43Z |
| UTC end | 2026-12-30T22:36:01Z (stopped by us; the last work-log entry is at 19:07:56Z, version 15 of the text; afterwards the agent only waited) |
| wall clock | 15.0 h |
| API cost | about 228 USD (228.34 USD, Claude Code's own total including subagents, in the last record of the session file, written when we stopped the session) |
| resumes | 0 |
| afterwards | deep review, packaging and audit by Claude Code agents (Claude Opus 5.5), supervised by the human |

## What is in this folder

| path | what |
|---|---|
| `README.md` | this header, then the run's README (edited, see `EDITS.md`) |
| `EDITS.md` | every edit made to the run's files for this submission, and what was left out |
| `solution/solution.md` | statement and complete proof (edited); `solution.pdf`, `solution.html` rebuilt from it |
| `solution/novelty.md` | the run's literature search (edited) |
| `solution/code/` | `run_all.sh` and its 26 scripts (`kernel/`, `balance/`, `killing/`, `fem/onehole_control.py`), `requirements.txt`, the run's outputs (`out_*.txt`, `out_run_all.txt`), the finite-element code with its outputs (`fem/`, `fem/out/`), the literature queries (`novelty/`), the document tools (`make_pdf.py`, `make_html.py`, `check_document.py`, `check_latex.py`) |
| `check_output.txt` | output of `run_all.sh` from an empty copy, for this package |
| `reviews/` | the run's ten reviews (same model, fresh context), their scratch files and the frozen versions of the text |
| `log.md`, `plan.md`, `status.json` | the run's work log, plan and status file, under header notes |
| `trace/` | the redacted session record of the main agent of the run, in the pc-trace/1 format (`trace/README.md`) |

568 files, 6.1 MB.

## Sources

The run's sources, all opened by the run (its `sources/` folder, not included here, and its log), are listed below under
"Sources used" in the run's README and in the references of `solution/solution.md`; unopened works are not cited. For this
submission we also opened the Physics Commons issues #8579 and #12875 (accepted, on PC-3935, for exactly two horizons;
consistent with this result, which has n+1 ≥ 4 horizons and a finite isometry group).

---

# The run's README

# PC-004319: static vacuum black holes in de Sitter space without an axial Killing field

**Claim type: partial result.** It answers, for every number of horizons ≥ 4, the question of PC-4319 whether static triples
without an axial Killing field exist ("whether solutions without an axial Killing field exist (for example, equal small black
holes at the vertices of a regular polygon)"). The answer is yes. The cases of 2 and 3 horizons, the sets of areas and surface
gravities, the horizon metrics and the classification itself are not addressed.

## Result

Let P be the vertex set of a regular n-gon (n >= 3) or of a Platonic solid, inscribed in the unit sphere. For every m in
(0, m_0), with m_0 > 0 depending on P and not explicit, there is a smooth static vacuum triple (M,h,N) with Lambda = 3 (any Lambda > 0 after scaling)
such that

- M is a closed 3-ball minus n open balls; its boundary is one cosmological horizon and n black-hole horizons;
- every horizon is nondegenerate: |dN| = 1 on the cosmological horizon and |dN| = 1/(4m) on each black-hole horizon, and
  N^2 dtau^2 + h extends smoothly across them (tau of period 2 pi and 8 pi m, respectively);
- the symmetry group of the configuration (dihedral, or the rotation group of the solid) acts by isometries and permutes
  the n black holes transitively;
- h has **no Killing field at all** (tangent to the boundary or not), in particular no axial one; the isometry group of
  (M,h) is finite, and the static spacetime -N^2 dt^2 + h has only the constant multiples of d/dt as Killing fields.

The holes sit near the points R p, p in P, with R^3 = sigma m to leading order, sigma = sum over the other vertices q of
1/(2|p-q|). The exact statement is Theorem 1.2 in `solution/solution.md`; it covers every orbit P, with at least three
points on the unit sphere, of a finite group G in O(3) whose point stabilisers fix only a line.

## Method

Gluing. Write the triple as the 4-dimensional metric N^2 dtau^2 + h, which must satisfy Ric = 3g. Glue n rescaled
Euclidean Schwarzschild metrics into de Sitter space by an explicit formula, solve the Einstein equation in divergence
gauge in weighted Hoelder spaces of tensors invariant under the finite symmetry group, up to one scalar obstruction, and
remove the obstruction by choosing the distance R (intermediate value theorem). A lemma on horizons with Gauss curvature
above 3 shows that every Killing field is tangent to the boundary, and a blow-up argument then excludes Killing fields.

**The proof is an adaptation of the one by S. McCormick (arXiv:2612.13691)**, who treats black holes on a line and expects, without
proof (Remark 5.18 there), that the same ideas give more general static solutions, for example with equal holes at the vertices of a regular polygon of
suitable size and a dihedral symmetry in place of the axial one. Most lemmas have a counterpart there, often with essentially the
same proof, and the even-parity mode equations are the ones given there (Appendix A derives what is needed of them again, in another
way). Section 12 of `solution/solution.md` has a table of the counterparts.

New compared with that paper: a finite symmetry group in place of axial symmetry; an explicit approximate solution with its error
estimates; the Platonic solids; and the proof that there is no Killing field.

Not new in substance: the kernel on Schwarzschild without axial symmetry (Proposition 4.6). It goes beyond McCormick's paper, but
Haefner, Hintz and Vasy (arXiv:1906.00860) and, up to gauge, Kodama (arXiv:hep-th/0403239) had determined it before. The text adds an
elementary proof in the gauge used here.

**P. G. LeFloch and L. Rozoy used the same scheme before**, for two small holes and with axial symmetry (arXiv:2610.34555 in de
Sitter space, also with an explicit approximate solution; arXiv:2611.31019 in Schwarzschild-de Sitter space). (McCormick says
that the results of 2612.13691 were found independently of these papers.) Section 12 lists what their papers have in common with
this proof. New also compared with them: the finite symmetry group with holes that are not on a line, and the proof that there is no
Killing field.

## Relation to the sources listed in task.md and to a published claim

- **A published claim contradicts the theorem.** Masood-ul-Alam and Yu (Comm. Anal. Geom. 23 (2015) 377-387, Theorem 2.3) claim that
  for Lambda > 0 a static solution with more than one horizon is a Schwarzschild-de Sitter solution. Their argument cannot be right,
  because it would apply to Schwarzschild-de Sitter space itself and show that S^2 x S^1 minus a point is R^3 (published objection of
  Borghini, Chrusciel and Mazzieri, Arch. Ration. Mech. Anal. 247 (2023), article 22, and of Dias et al., 2303.07361, p. 4; checked
  here). McCormick writes that it "is now understood to be incorrect". See Section 12 and `solution/novelty.md`.
- Known solutions with three or more horizons, constructed with proof: McCormick (2612.13691, any number of small holes on a line),
  LeFloch and Rozoy (2610.34555, two holes in de Sitter; 2611.31019, two further holes in Schwarzschild-de Sitter) and Ozuch
  (2610.08052, Wick rotation of toric Einstein metrics, equal surface gravities). Numerical: Dias et al. (2303.07361, two holes in
  de Sitter; rotating: 2406.10333). All of them are axisymmetric. The solutions here have n + 1 >= 4 horizons and no Killing field.
- Tian (2612.29932): uniqueness for axisymmetric triples on S^2 x [0,1], that is for two horizons. No conflict.
- Katona and Lucietti (2309.04238): uniqueness for extremal horizons. All horizons here are nondegenerate. No conflict.
- Lucietti (Gen. Relativ. Gravit. 58, 79): survey that calls the classification of static black holes in de Sitter incomplete.

## How it was checked

- **Origin.** Proof, programs and text were written by an AI agent (Claude). **No human expert has read the proof yet.**
- **Reviews**, all by AI agents with a fresh context; reports in `reviews/`.
  - R1 (linear theory) and R2 (nonlinear part, balancing, symmetry) worked from the written text with their own checks, and
    also read or ran some of the scripts in `solution/code/`. R1 found no gap. R2 found one real gap (a Killing field need
    not be tangent to the boundary) and proposed the repair, Lemma 10.1.
  - R3 saw only the written text of the whole revised proof. Its verdict: "Theorem 1.2 is proved as stated", up to the
    textbook facts that the file names; no fatal or major problem, five minor points and two typos, all repaired afterwards.
  - R4 checked the changes made after R3, the numbers, the statements about sources and the claims, but not the unchanged
    parts of the proof again. It confirmed the changes and the numbers. It asked for a complete credit to McCormick and for
    corrections in this README and other texts around the proof. These were made afterwards.
  - R5 again saw only the written text of the whole proof, after the mode equations on Schwarzschild, until then checked by
    computer algebra only, had been derived by hand (Appendix A) and some textbook facts had been replaced by short proofs.
    Its verdict: "Theorem 1.2 and Corollary 1.3 are proved as stated, up to standard textbook facts"; no fatal or major problem,
    four minor omissions and three points of wording, all repaired as the reviewer proposed.
  - R6 read only what was changed after R5, the list of textbook facts and the new numbers in Section 11. Its verdict: "Every
    changed sentence that belongs to the proof is true and does its job"; the list of textbook facts was not complete; the
    numbers were confirmed with other code. No fatal or major problem, seven minor omissions, three typos, all repaired.
  - R7 read the complete text after these repairs (`reviews/solution_v7.md`), with the instruction to look for an error, and used
    only its own programs. Its verdict: "Theorem 1.2 and Corollary 1.3 are proved as stated, up to the facts listed in Section 12
    and three elementary standard facts that are missing in that list". No other finding.
  - R8 compared the text (`reviews/solution_v9.md`) with McCormick's paper, step by step. It found 27 places where the proof
    deviates from that paper: "The text justifies all of them"; "no step uses something that is proved only in [McC]". No fatal or
    major problem; seven minor points and two typos, above all credits that were incomplete. All repaired afterwards.
  - R9 did not read the proof. It compared every statement about other papers, and every claim of novelty, with the papers.
    All numbers and quotations were right and one sentence was wrong as worded, but the text did not mention the published claim that
    contradicts the theorem, presented the kernel on Schwarzschild as new although it is known, and gave incomplete credit to LeFloch
    and Rozoy. All repaired after I had checked each point in the papers (version 14); the proof was not changed.
  - R10 checked only the sentences that were new in version 14. One credit was wrong (the refutation of the contradicting claim is due
    to Borghini, Chrusciel and Mazzieri too), three statements were incomplete, one claimed too much, two were outdated and five loosely
    worded; none concerns the theorem or the proof. All repaired in version 15, mostly in the words of the reviewer.
  - The final version differs from the text read by R7 only in the three facts named there, in two short explanations that R7
    suggested, in credits and remarks on the sources (checked by R8, R9 and R10; two remarks that are new in
    version 15, on the compactness argument in Section 10 and on a speculation of 1984, were checked by me only), in the
    definition of "nondegenerate" with one more
    sentence in the theorem, which Lemma 3.2 gives directly (N^2 dtau^2 + h extends smoothly across the horizons), and in the
    description of numerical tests in Section 11.
- **Computer algebra** as a second check of the formulas, all of which are derived in the text (`solution/code/run_all.sh`,
  26 checks, all pass).
- **Numerics, support only.** A finite-element solution of the full nonlinear projected problem reproduces the balancing
  formula c_* lambda/(16 pi D) = s - s^(-2) for the square, 0.7 <= s <= 1.5, up to 0.07-0.18 at m = 1e-3, 0.014-0.045 at
  1e-4 and 0.003-0.010 at 1e-5, and gives balanced solutions for the square and the octahedron at m = 1e-3. The constant of
  the linear estimate stays bounded with the parameter lambda and grows like m^(-2) without it, as expected, for several holes and
  for one. R7 solved the nonlinear problem for two opposite holes with its own program at m = 1e-9, where the smallness conditions of
  the text hold: there the balancing formula is reproduced up to 3e-5. No error bounds; not part of the proof.

## Where an expert should look first

The weight of the proof lies in four places of `solution/solution.md`; the rest is standard or an explicit computation.

1. Proposition 4.6 with Appendix A: without any axial symmetry, the only decaying regular kernel elements on Schwarzschild are
   the three translation tensors.
2. Proposition 6.1, Step 3: the linear estimate is uniform in m; this is where condition (A2) on the symmetry group is used.
3. Proposition 8.2: the balancing formula with its sign and its error terms.
4. Section 10: Lemma 10.1 (Killing fields are tangent to the boundary) and the blow-up argument after it.

In addition, Lemma 3.4 (the index of the linearised operator on G-invariant tensors, with the charts at the horizons) is a
routine step, but the longest of them.

## Files

- `solution/solution.md`: statement and complete proof. **`solution/solution.pdf`: the same text for reading** (31 pages, made
  from the Markdown file by `code/make_pdf.py`; I looked at the pages). `solution/solution.html`: the same with MathML formulas
  (all formulas compile, but no browser was available here to look at the page). `solution/novelty.md`: novelty check.
- `solution/code/` (`code` is a link to it): `kernel/` computer algebra for the mode equations on Schwarzschild; `balance/`
  checks of the balancing formula, of the error of the approximate solution, and of the configurations; `killing/` identities
  of Lemma 10.1; `fem/` finite-element test of the whole scheme; `novelty/` literature queries, and a
  small computation for a remark on other papers (`max_set.py`). Outputs are next to the
  scripts (`out_*.txt`, `fem/out/`).
- `reviews/`: overview (`README.md`), reports of the reviewers and their own scripts, and all frozen versions of the text
  (`solution_v*.md`; the overview says who read which one and what changed; the last one is identical to `solution/solution.md`).
- `plan.md`, `log.md`, `status.json`: plan with status marks, chronological log, current state. (`sources/`, the run's copies of
  the papers it opened, is not included in these materials.)
- Not included in these materials: the run's `tmp_pip/` (scratch and backups), `venv/`, `venv_katex/` and `venv_pdf/` (Python
  environments).

## Reproduction

Quick checks (Python 3.12 with the versions pinned in `solution/code/requirements.txt`: numpy 2.2.6, scipy 1.15.3, sympy 1.14.0,
mpmath 1.3.0), all in parallel, about 1.5 minutes on 8 cores; exit code 0 if all pass. They pass with these versions from an
empty copy (`check_output.txt`) and also with numpy 2.6.0, scipy 1.18.1, sympy 1.14.0 and mpmath 1.3.0 (rerun of the deep review):

```
solution/code/run_all.sh
```

Single checks are listed in Section 11 of `solution/solution.md`. The finite-element test needs netgen, jax and pypardiso;
set-up and commands are in `solution/code/fem/README.txt`, outputs in `solution/code/fem/out/`.

## Sources used

- S. McCormick, arXiv:2612.13691, https://arxiv.org/abs/2612.13691 (read in full; method and many lemmas, see above).
- LeFloch and Rozoy, arXiv:2610.34555, https://arxiv.org/abs/2610.34555 (introduction, approximate solution, kernels, balance,
  main theorem), and arXiv:2611.31019, https://arxiv.org/abs/2611.31019 (introduction, operator on Schwarzschild, Green tensor,
  force). Read closely only after the proof was written; not used in it. Their balance d^3 = 2m for two equal holes agrees.
- Haefner, Hintz and Vasy, arXiv:1906.00860, https://arxiv.org/abs/1906.00860 (Propositions 1.3, 7.8 and 9.1, Theorem 8.1); Kodama,
  arXiv:hep-th/0403239, https://arxiv.org/abs/hep-th/0403239 (introduction and Section 4); Andersson and Araneda, arXiv:2601.17206,
  https://arxiv.org/abs/2601.17206 (introduction): theorems on stationary perturbations of Schwarzschild and on deformations of
  gravitational instantons without axial symmetry. Read after the proof was written; not used in it.
- Masood-ul-Alam and Yu, Comm. Anal. Geom. 23 (2015) 377-387, https://doi.org/10.4310/CAG.2015.v23.n2.a7 (read in full): the claim
  that contradicts the theorem, see above.
- LeFloch and Rozoy, arXiv:1009.0936, https://arxiv.org/abs/1009.0936 (Theorem 1), and Borghini, Chrusciel and Mazzieri,
  arXiv:1909.05941, https://arxiv.org/abs/1909.05941 (Theorem 1.1): uniqueness theorems with a hypothesis that fails here. The journal
  version of the second paper, Arch. Ration. Mech. Anal. 247 (2023), article 22, https://doi.org/10.1007/s00205-023-01860-1 (introduction),
  refutes the claim of Masood-ul-Alam and Yu.
- Borghini and Mazzieri, arXiv:1711.07024, https://arxiv.org/abs/1711.07024 (definition of the horizon types, area bounds), and
  Ambrozio, arXiv:1503.03803, https://arxiv.org/abs/1503.03803 (introduction, Theorems B and C): necessary conditions, satisfied here.
- Hui, Joyce, Penco, Santoni and Solomon, arXiv:2010.00593, https://arxiv.org/abs/2010.00593 (Section 4.3), and Sen,
  arXiv:1205.0971, https://arxiv.org/abs/1205.0971 (Section 2.4, Appendix A): what is known in physics about static perturbations and
  translational zero modes of Schwarzschild. Read after the proof was written; not used in it.
- Tian, arXiv:2612.29932, https://arxiv.org/abs/2612.29932 (introduction).
- Ozuch, arXiv:2610.08052, https://arxiv.org/abs/2610.08052 (abstract and statements on static metrics).
- Katona and Lucietti, arXiv:2309.04238, https://arxiv.org/abs/2309.04238 (abstract).
- Lucietti, "Intrinsic rigidity of extremal horizons and black hole uniqueness", Gen. Relativ. Gravit. 58, 79 (2026),
  https://doi.org/10.1007/s10714-026-03584-5 (web page, passages on static black holes in de Sitter space): says that their
  classification is incomplete; not used in the proof.
- Dias, Gibbons, Santos and Way, arXiv:2303.07361, https://arxiv.org/abs/2303.07361 (sections on Newton-Hooke theory and
  conclusions): the balance condition for static "central configurations"; numerical binaries; N > 2 and regular polyhedra
  mentioned; objection to the uniqueness claim.
- Alexakis, arXiv:2612.32747, https://arxiv.org/abs/2612.32747, and Huang, Li, Li and Zhu, arXiv:2612.44998,
  https://arxiv.org/abs/2612.44998 (hypotheses of the main theorems): no conflict, see `solution/novelty.md`.
- Rocha de Farias, arXiv:2611.32478, https://arxiv.org/abs/2611.32478 (theorems on several horizons, final remarks): necessary
  conditions for static systems with several horizons; the solutions here satisfy them, see `solution/novelty.md`.
- For the novelty check, parts of arXiv:2612.46732, 2612.45148, 2612.45232, 2610.10425, 2610.18219, 2610.29882, 2406.10333, and
  the abstract of gr-qc/9503035 (see `solution/novelty.md`).
- Wikipedia, for the statements of textbook facts: https://en.wikipedia.org/wiki/Myers%E2%80%93Steenrod_theorem,
  https://en.wikipedia.org/wiki/Gauss%E2%80%93Codazzi_equations, https://en.wikipedia.org/wiki/Peter%E2%80%93Weyl_theorem,
  https://en.wikipedia.org/wiki/Bochner%27s_formula.

Textbook facts used without proof are listed in Section 12 of `solution/solution.md`; the primary sources were not opened.

## Limitations

- m_0 is not explicit; only small, equal black holes in symmetric positions are covered. Areas and surface gravities in
  general, and the rest of the classification, are not addressed.
- The numerical work carries no error bounds and uses values of m larger than those admitted in the proof.
- The result was expected: static solutions with more than two horizons were speculated on already in 1984 (Boucher, Gibbons and Horowitz,
  according to Ambrozio), McCormick expects more general static solutions and names regular polygons, and Dias et al. mention
  central configurations of more than two black holes, also in connection with regular polyhedra. The novelty is the proof. Other
  work was searched only on arXiv, INSPIRE-HEP and Semantic Scholar, by words in titles and abstracts and by citations; see
  `solution/novelty.md` for the limits of this search.
