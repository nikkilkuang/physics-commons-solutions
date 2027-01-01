# Edits against the run's files

The run's files are in the run folder of the autonomous run (read-only); this folder was built from a copy of its
deliverables frozen when we stopped the run (2026-12-31 23:02 UTC). All 112 files of that copy are included, with the
changes listed here. Every other included file is byte-identical to the run's file (`SHA256SUMS.txt`). Edits of a
file in `solution/parts/` were made in the same way in `solution/solution.md`, which is still exactly the output of
`solution/build.py` on `solution/parts/`.

## 1. Text edits

Each edit replaces one passage that occurs exactly once in the run's file. "Fix" numbers refer to our deep review of
the run (its delta review of the final files is "delta"), "decision" numbers to our instructions for the packaging.

### 1. `README.md` (Fix 1 (#16581))
Before:
```text
static ones occur for λ=0 only (Theorem D and the remark in D.1).
```
After:
```text
static ones occur for λ=0 only (Theorem D and the remark in D.1). Part 1 of Theorem D and its converse for λ≠0 coincide with Results 1–2 of the accepted Physics Commons submission #16581 (another contributor) and are not claimed as new (D.1).
```

### 2. `README.md` (delta §5 (point to the problem page instead of task.md))
Before:
```text
The conjecture in the last paragraph of arXiv:1808.02727 (task.md).
```
After:
```text
The conjecture in the last paragraph of arXiv:1808.02727 (problem page: https://openrsi.foundation/openrsi-physics/#commons/p/PC-4321).
```

### 3. `README.md` (Fix 6 (the referees are same-model AI subagents); delta §5 (scratch/ is not shipped))
Before:
```text
* `reviews/`: reports of fresh-context referees. `log.md`, `plan.md`, `status.json`: work log, plan with failed routes, status. `scratch/`: exploratory work, not needed for the results.
```
After:
```text
* `reviews/`: reports of fresh-context referees, subagents of the run (AI instances of the same model, not independent). `log.md`, `plan.md`, `status.json`: work log, plan with failed routes, status.
```

### 4. `README.md` (Fix 6 (commands as python3 script.py inside solution/code/, sibling imports))
Before:
```text
`cd solution/code`, then the commands at the end of `solution/solution.md` (Python 3.12,
```
After:
```text
`cd solution/code`, then the commands at the end of `solution/solution.md`, each as `python3 script.py` inside this folder (several scripts import sibling modules, so `python3 -I script.py` fails) (Python 3.12,
```

### 5. `README.md` (Fix 2 (arXiv:2106.12632 in the Limitations))
Before:
```text
extremal limits of magnetic dipole rings in AdS5, if they exist, are probably of this kind (K.8).
```
After:
```text
extremal limits of magnetic dipole rings in AdS5, if they exist, are probably of this kind (K.8). The degenerate black rings of arXiv:2106.12632 (minimal gauged supergravity, asymptotic to global AdS5) are an example: the circle of the ring collapses at the horizon, and they are not regular (K.8).
```

### 6. `README.md` (Fix 7 / decision 3 (no opened textbook source among the run's sources: the Wikipedia citation is dropped))
Before:
```text
the conjugacy of maximal compact subgroups (used in K.3), quoted from Wikipedia, https://en.wikipedia.org/wiki/Maximal_compact_subgroup.
```
After:
```text
the conjugacy of maximal compact subgroups (used in K.3), a standard fact of Lie theory, quoted without a checked textbook or primary source.
```

### 7. `README.md` (Fix 6 (the 29 reports are same-model AI reviews; "by an AI referee with an independent program"))
Before:
```text
* Reviews: twenty-nine fresh-context reports in `reviews/`, all "correct" or "correct after minor fixes"; Theorem B2 was certified a second time with an independent program.
```
After:
```text
* Reviews: twenty-nine reports in `reviews/`, all by fresh-context referees that are subagents of the run, i.e. AI instances of the same model (Claude Opus 5.6), so not independent reviews; all "correct" or "correct after minor fixes"; Theorem B2 was certified a second time by an AI referee with an independent program.
```

### 8. `solution/parts/00_header.md` and `solution/solution.md` (Fix 6 (the referees are same-model AI subagents))
Before:
```text
Reviews by fresh-context referees: `../reviews/`.)*
```
After:
```text
Reviews by fresh-context referees, subagents of the run (AI instances of the same model, not independent): `../reviews/`.)*
```

### 9. `solution/parts/00_header.md` and `solution/solution.md` (Fixes 3 and 5, decision 4 (scope first, with the quotes; checker path; supplementary parts incl. M))
Before:
```text
## 0. Statement of the result
```
After:
```text
**Scope and checker path** *(added for the submission to Physics Commons)*. Claim type: negative result. The conjecture is refuted for locally AdS5 asymptotics at zero Chern–Simons coupling (λ=0), by Theorem A; rings in global AdS5 remain open in general, apart from the exclusions listed below. The problem statement defines stationary anti-de Sitter black rings as "black hole solutions whose event horizon admits compact spatial cross-sections of ring topology S^1 x S^2" and does not fix the asymptotics; the vacuum theorem that the conjecture generalises "is valid for both asymptotically AdS and locally AdS spacetimes" (footnote in arXiv:1808.02727), and spacetimes with the boundary ℝ×S²×S¹ are called "locally asymptotically AdS₅" in arXiv:0708.2402 (introduction). The counterexample is a black string wrapped on a circle, with a conformal boundary ℝ×S¹×S² that is not conformally flat; it is not a ring in global AdS5, and it does not address minimal gauged supergravity (|λ|=1). *Checker path:* part A (Theorem A; self-contained; `code/thmA_cas.py`, `code/thmA_flow.py`); part E (Theorem E and Corollary E2: λ≠0 with SO(3)×U(1) symmetry; it uses D.1, A.0 and A.3); part K (Theorem K), which uses part D, the list of homogeneous throats in C.1, the definition and Lemma F6 in F.6, Lemma F4 and Step 3 of the proof of Proposition F2; part L (Theorem L), which uses Theorem K. Parts B and D are about near-horizon geometries only (Theorem B2 is computer-assisted); part 1 of Theorem D and the remark after it coincide with Results 1–2 of the accepted Physics Commons submission #16581 and are not claimed as new (D.1). *Supplementary*, not needed for the statements above: parts C (except C.1), F (except F.6, Lemma F4 and Step 3 of the proof of Proposition F2), G, H, J, M (computer-assisted) and N (numerical). The referees of the run (reports in `../reviews/`) are subagents of the run, AI instances of the same model, and not independent; no human has read the proofs.

## 0. Statement of the result
```

### 10. `solution/parts/00_header.md` and `solution/solution.md` (Fix 1 (#16581))
Before:
```text
Zero dipole charge implies that the near-horizon rotation vector k is non-zero and parallel to ∂₁. (For λ≠0 also conversely.)
```
After:
```text
Zero dipole charge implies that the near-horizon rotation vector k is non-zero and parallel to ∂₁. (For λ≠0 also conversely.) (Part 1 and the converse coincide with Results 1–2 of Physics Commons #16581 and are not claimed as new; see D.1.)
```

### 11. `solution/parts/00_header.md` and `solution/solution.md` (Fix 6 (the referees are same-model AI subagents))
Before:
```text
* *Reviews* by referees with a fresh context (reports in `../reviews/`): see the table.
```
After:
```text
* *Reviews* by referees with a fresh context, subagents of the run (AI instances of the same model, not independent; reports in `../reviews/`): see the table.
```

### 12. `solution/parts/D_zero_dipole_nogo.md` and `solution/solution.md` (Fix 1 (#16581: D part 1 and the converse not claimed as new; independent earlier derivation; D part 2 stronger))
Before:
```text
AdS2×S²×S¹ of Theorem A has k=0, q≠0.
```
After:
```text
AdS2×S²×S¹ of Theorem A has k=0, q≠0.

*Relation to Physics Commons #16581* *(added for the submission to Physics Commons)*. Part 1 of Theorem D and the remark (converse for λ≠0) below coincide with Results 1 and 2 of the accepted Physics Commons submission #16581 (another contributor, posted on 2026-12-31): a near-horizon rotation vector transverse to the collapsing axis forces a signed magnetic dipole product larger than (3/4)|Λ|∫Γdx (the inequality of part 1, which reads (3/4)|Λ|∫Γdx < c q), and for a non-zero Chern–Simons coupling the converse holds. They are not claimed here as new. They were derived here independently; the referee report on part D, `../reviews/review_BD_1.md`, is of 2026-12-30, and the two works do not refer to each other. Part 2 (k=0 ⇒ λ=0 and q≠0) also excludes zero dipole charge with k=0, which the statement of #16581 allows.
```

### 13. `solution/parts/K_magnetic_rings.md` and `solution/solution.md` (Fix 7 / decision 3 (Wikipedia citation dropped; no opened textbook source))
Before:
```text
(theorem of Cartan, Iwasawa and Mal'cev; a standard fact, see the article "Maximal compact subgroup" in Wikipedia)
```
After:
```text
(theorem of Cartan, Iwasawa and Mal'cev; a standard fact, quoted here without a checked textbook or primary source)
```

### 14. `solution/parts/K_magnetic_rings.md` and `solution/solution.md` (Fix 2 (arXiv:2106.12632 in K.8))
Before:
```text
Rings without a near-horizon geometry in the sense of (R1′) are not covered either.
```
After:
```text
Rings without a near-horizon geometry in the sense of (R1′) are not covered either. The degenerate black rings of arXiv:2106.12632 *(added for the submission to Physics Commons)* are an example of such objects: extremal solutions of minimal gauged supergravity with two equal angular momenta, asymptotic to global AdS5, whose near-horizon geometry is locally AdS3×S², with the circle of the ring collapsing at the horizon; its authors state that these solutions are not regular (a curvature singularity that can be reached, or an orbifold singularity on the horizon). So they are not counterexamples either.
```

### 15. `solution/novelty.md` (Fix 1 (#16581 in the literature table))
Before:
```text
The conjecture addressed here. INSPIRE lists 4 citing papers; none settles it. |
```
After:
```text
The conjecture addressed here. INSPIRE lists 4 citing papers; none settles it. |
| Physics Commons #16581 (another contributor, accepted on 2026-12-31; issue text and materials read by our review; row added for the submission) | Near-horizon necessary conditions for biaxial ring horizons with Λ<0 and any Chern–Simons coupling: a rotation vector transverse to the collapsing axis forces a signed magnetic dipole product larger than (3/4)\|Λ\|∫Γdx, so a dipole-free ring horizon has its rotation vector along the collapsing axis or zero; for a non-zero coupling the converse; a Page-charge identity in the aligned dipole-free sector; for λ=0 a bound on the electric field. No existence statement and no statement on the exterior. | Its Results 1–2 coincide with Theorem D part 1 and the remark (converse for λ≠0) in D.1, which were derived here independently (`../reviews/review_BD_1.md`, 2026-12-30); they are not claimed as new. Part 2 of Theorem D also excludes k=0 with zero dipole charge. The Page-charge identity and the bound are not in this work; our review found no contradiction. |
```

### 16. `solution/novelty.md` (Fix 2 (arXiv:2106.12632))
Before:
```text
which is not visible at leading order. |
```
After:
```text
which is not visible at leading order. |
| Guo, Lü, Pang, arXiv:2106.12632 (TeX source read by our review; row added for the submission) | "Degenerate black rings" in minimal supergravity, gauged and ungauged, with two equal angular momenta, asymptotic to Minkowski space or to global AdS5; the near-horizon geometry is locally AdS3×S², the circle of the ring collapsing at the horizon. The authors state that these solutions are not regular (a curvature singularity that can be reached, or an orbifold singularity on the horizon). | Not a counterexample: the horizon is not smooth and has no near-horizon geometry (D1) with sections S¹×S². An example of the extremal ring-like objects in global AdS5 without a near-horizon geometry in the sense of (R1′), which Theorems K and L do not cover (K.8). |
```

### 17. `solution/novelty.md` (Fix 2 (hep-th/0703046, with the reason why its extremal limit is not a smooth S¹×S² horizon))
Before:
```text
an S² that grows away from the horizon is incompatible with g∈C², F∈C¹ at the horizon. |
```
After:
```text
an S² that grows away from the horizon is incompatible with g∈C², F∈C¹ at the horizon. |
| Brihaye, Radu, Stelea, arXiv:hep-th/0703046 (source downloaded by the run; row added for the submission) | Static electrically charged black strings with Λ<0 (A=V(r)dt) and boundary ℝ×S^{d−3}×S¹ or ℝ×H^{d−3}×S¹, numerical; if their horizon condition holds with equality, the horizon "is degenerate and it corresponds to an extremal electrically charged black string". | The Maxwell field is purely electric. By the remark on purely electric data in D.1 there is no near-horizon geometry (D1) with sections S¹×S², Λ<0 and a purely electric Maxwell field, so in five dimensions such an extremal string does not have a smooth degenerate horizon S¹×S². |
```

### 18. `solution/novelty.md` (decision 5, delta §5 (first-person process remark))
Before:
```text
; we had not taken them into account before)
```
After:
```text
)
```

### 19. `log.md` (decision 5, delta §5 (a clause that names a message of the run's harness))
In the entry of 2026-12-31 14:42:25 UTC, the clause of eight words before "item N22 opened (plan.md):", which names a message of the run's harness, was removed; the entry now begins "- 2026-12-31 14:42:25 UTC: item N22 opened (plan.md):".

### 20. `reviews/review_H_1.md` (decision 5 (container path; a plain relative path would contradict "absolute path"))
The container path of `solution/code` was replaced by a description; the passage now reads "contains the absolute path of `solution/code` in the run folder".

## 2. `status.json`

Edited as JSON and written in the run's format (`json.dumps(indent=1)`, no final newline, ASCII only).

- `verified` (Fix 6 (same-model AI referees), decision 5 (internal scratch folder names)). Before:
```text
Theorems A, B, C, D, E, F, G, H, J, K, L: the field equations and main identities by exact computer algebra, the proofs by fresh-context reviews; Theorem B2 (near-horizon geometries with zero dipole charge at |lambda|=1): computer-assisted proof in Arb ball arithmetic, certified a second time by a referee with an independent program; Theorem M (|lambda|=1: all but countably many horizons of a curve through those of Theorem B2 belong to no smooth ring in global AdS5): computer-assisted (exact algebra and Arb ball arithmetic), reviewed by three referees (mathematics; programs; the final version). For the four horizons of Theorem B2 themselves only the odd modes of the orders n<=59 are excluded. Twenty-nine review reports (reviews/), all 'correct' or 'correct after minor fixes'; all changes they asked for are made; section 0 of solution/solution.md has a table part -> reports. Latest: review_M_1.md, review_M_2.md and review_M_3.md (Theorem M; the last one also the integration into the document and the literature statements of 2026-12-31 18:34 UTC). Every published command was rerun on a fresh copy (2026-12-31: scratch/final/rerun_K_1, all 24 command lines of that time; the programs changed afterwards again, scratch/final/rerun_v4 (parts F, K, L) and, on the final files, rerun_v5 (parts K, L); all programs of part M, scratch/final/rerun_M_1, and a sample on the adopted files, rerun_M_2): all exit 0, numbers as in the text; the only lines with 'False' are the three announced in solution.md (control with the wrong orientation). Numerical only, not proved: part N (locally AdS5 solutions for lambda != 0), the exponents in F.5 and G.5, the test in H.8.
```
- `novelty` (Fix 1 (#16581)). Before:
```text
Not found in the literature searched (solution/novelty.md, last search 2026-12-31 18:33 UTC): the smooth dyonic S1xS2 black hole in locally AdS5 (Theorem A) (supersymmetric strings with horizon S1xS2 and a locally AdS5 end are known in a different theory, with three gauge fields and scalars and unequal charges, arXiv:1302.4451, 1909.08000); zero-dipole S1xS2 near-horizon geometries with Lambda<0; all-orders rigidity of the homogeneous S1xS2 horizons in this theory, outside a countable set of parameters; nonexistence theorems for non-supersymmetric extremal rings in global AdS5: no ring with F^F=0 (Theorem K), no static ring and none without the rotations named in Theorem L, none with a generic homogeneous near-horizon geometry (Theorem F), none, up to countably many parameter values, on certain curves of inhomogeneous ones, among them zero-dipole horizons in minimal gauged supergravity (Theorems G, H, M); curves of inhomogeneous S1xS2 near-horizon geometries with dipole charge and Lambda<0; the shifts of all odd exponents of the extreme Kerr string under an electric charge with Lambda<0, in closed form for every order; local uniqueness of BTZxS2 among near-horizon geometries S1xS2 with Lambda<0 (outside a discrete set of parameters; uniformly for Lambda -> 0 unless |lambda|=1/2, 4, 8, 13, ...). Known and not claimed: BTZxS2 and AdS2xS2xS1 as local solutions (arXiv:1308.6461), absence of supersymmetric AdS5 rings (as quoted in arXiv:1808.02727), non-integer exponents at extremal AdS4 horizons (arXiv:2210.02473) and at the horizons of planar charged magnetic branes in AdS5 (arXiv:0911.4518: the mechanism of Theorem E in the planar, linearised case), the method of transverse deformations (arXiv:1509.03469 and later), integer exponents of the extreme Kerr throat and their first-order shifts by higher-derivative terms (arXiv:2303.07358).
```

In `verified`: "fresh-context reviews" is followed by "(subagents of the run: AI instances of the same model, not independent)"; "a referee with an independent program" became "an AI referee with an independent program"; the names of the run's working folders of its re-runs were removed from the sentence on the re-runs. In `novelty`: Theorem D part 1 and its converse were added to "Known and not claimed", with a reference to Physics Commons #16581.

## 3. Container path

The absolute path of the run's working directory in its container was removed from the shipped text files: the
prefix before relative paths is dropped, so that the paths are relative to the run folder, and the path itself, where
it stands alone, is written "the run folder". Files and numbers of occurrences (prefix dropped, path replaced; the
passage of `reviews/review_H_1.md` in section 1 is one more):

- `log.md`: 0, 1
- `reviews/review_A_1.md`: 3, 1
- `reviews/review_BD_1.md`: 2, 1
- `reviews/review_C_1.md`: 2, 0
- `reviews/review_E2_1.md`: 2, 0
- `reviews/review_E_1.md`: 1, 0
- `reviews/review_F_1.md`: 1, 0
- `reviews/review_G2_1.md`: 4, 0
- `reviews/review_G_1.md`: 3, 0
- `reviews/review_H_1.md`: 6, 0
- `reviews/review_K_1.md`: 1, 0
- `reviews/review_K_2.md`: 2, 0
- `reviews/review_L_1.md`: 1, 0
- `reviews/review_L_2.md`: 1, 0
- `reviews/review_M_1.md`: 1, 0
- `reviews/review_M_2.md`: 3, 0
- `reviews/review_M_3.md`: 2, 0
- `reviews/review_claims_repro.md`: 1, 0
- `reviews/review_final_1.md`: 2, 0
- `reviews/review_final_2.md`: 5, 0
- `reviews/review_final_3.md`: 2, 0
- `reviews/review_rest_1.md`: 2, 0

No file in `solution/` and neither `README.md` nor `status.json` contained the path.

## 4. Header notes and new files

- `log.md`, `plan.md`: a header note above the run's text (separated by a line).
- `README.md`: a header written for the submission above the run's README (which has the edits of section 1).
- New: `reviews/README.md` (the run wrote no index of its reports), `EDITS.md`, `SHA256SUMS.txt`, `check_output.txt`,
  `solution/code/requirements.txt` (the package versions of the run, from `log.md` and the trace), `trace/`.

## 5. Not included

- `scratch/`: working files of the run (drafts, edit and book-keeping scripts, exploratory computations, frozen copies
  for its referees, logs of its re-runs) and of its referees (their own scripts and outputs), 2.5 GB. The reports are
  in `reviews/`; the referees' sessions are in `trace/subagents/`.
- `papers/`: the run's downloads of published sources (arXiv source files, abstracts, INSPIRE lists), 25 MB. The
  sources are listed in the run's README and in `solution/novelty.md`.
- `src/`: the run's four small download scripts for the arXiv and INSPIRE APIs, not part of the frozen deliverables.
- The runner prompt of the run and the focus note of its stop hook (see `trace/README.md`).
