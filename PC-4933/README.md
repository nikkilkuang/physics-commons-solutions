# PC-4933: materials of this submission (partial result)

**Claim: partial result.** Only AI agents have checked these proofs; no human has read them.

This header is ours (the submitter's). Below the line follows the README of the autonomous run that produced the result,
with the edits listed in `EDITS.md`.

**Result.** For every planon-modular fracton order in three dimensions described by a nondegenerate braided fusion complex (arXiv:2610.40596), C ≅ Hom(W₁, ℚ/ℤ), hence C ≅ W₁, at every fusion order and for any number of orientations: the sector module is proved self-dual, and a duality found independently in #17750 applies. The class contains all planon-modular Pauli codes with a unique ground state (found independently in #17788). For CSS codes, C_X ≅ Hom(W₁^Z, ℚ/ℤ) and C_Z ≅ Hom(W₁^X, ℚ/ℤ). In every planon-modular theory, C ≅ W₁ holds exactly when S/Σ_a S_a ≅ S⋆/Σ_a (S⋆)_a, with S⋆ the local functionals on S; outside the classes above this is derived only from stated locality assumptions. The core theorems are proved in Lean 4.

**What is new here, and what is not.** Two other contributors' submissions for PC-4933 were accepted on 1 January 2027, and
both cover the Pauli-code case:
- #17750 (Q. Qian, posted 2027-01-01 03:27:56 UTC) proves Theorem 5 of `solution/solution.md` (C ≅ Hom(W₁, ℚ/ℤ) when
  S ≅ Ext²(S̄, R_n) and Ext³(S, R_n) = 0) by long exact Ext sequences, contains (4.4) in substance, and verifies its hypothesis
  for Pauli codes whose stabilizer module is free.
- #17788 (Y. Sultan Abylkairov, posted 2027-01-01 05:02:22 UTC) proves Corollary A1, C ≅ Hom(W₁, ℚ/ℤ) for every
  planon-modular Pauli code with a unique ground state and any qudit dimensions, with an explicit pairing by periodic planon
  stacks; it derives the relation for general Hamiltonians from a form of the excitation-detector principle and gives an
  abstract p-theory for which it fails. Its planon braiding of a code is defined through detector values and is not matched
  formally with the form of arXiv:2412.14320; this matters little, because K_a depends only on the module S (Lemma 1).

Both were found independently of this work: the run's session record shows Theorem 5, Theorem A and Corollaries A1 and A2
written on 2026-12-31 at 09:16:53 UTC (`trace/session.jsonl.gz`, seq 208). Both were public first. Not in either, and the
content of this submission:
1. Theorem A for every planon-modular theory of a nondegenerate braided fusion complex (arXiv:2610.40596), at every fusion
   order, stated and proved. It also follows from the theorem of #17750 together with [B, Cor. 7.23], and #17788 remarks that, by [B, Thm. 8.17], the excitation-detector principle from which it derives the
   relation for general Hamiltonians is equivalent to nondegeneracy for point-like braided fusion complexes; but neither #17750 nor
   #17788 states it.
2. The crosswise form for CSS codes, C_X ≅ Hom(W₁^Z, ℚ/ℤ) and C_Z ≅ Hom(W₁^X, ℚ/ℤ) (Corollary A2).
3. An elementary proof of (4.4) and the exact criterion it gives: in every planon-modular theory C ≅ W₁ if and only if
   S/Σ_a S_a ≅ S⋆/Σ_a (S⋆)_a.
4. Propositions 13 and 15, which derive W₁ = W₁^⊥ (hence C ≅ Hom(W₁, ℚ/ℤ)) from stated assumptions on the compactified
   system or on the line-like excitations; and the form δ of Theorem B with Proposition 12, which are another form of the
   condition of #17788 on periodic planon stacks and of its proof for Pauli codes.
5. Lean 4 proofs of Theorem 5 with its explicit form (4.3), Theorem A, Corollaries A1 and A2, the equivalence of L = L^⊥ with
   a unique frustration-free ground state, and Propositions 13 and 15.
6. Computations at composite and mixed fusion orders, for non-CSS codes and for the seven-planar and FCC models.

**Scope.** Unconditional: every planon-modular theory of a nondegenerate braided fusion complex; this class contains every
translation-invariant planon-modular Pauli stabilizer code with L = L^⊥ (a unique frustration-free ground state), CSS or
not, any qudit dimensions, at every fusion order and for any number of orientations. Not covered: gapped Hamiltonians not
known to be described by a nondegenerate braided fusion complex (arXiv:2610.40596 expects such a description, Question 1.2
and Conjecture 1.1, but does not prove it); there the result is conditional (Theorem B, Propositions 13 and 15). Pauli codes
with L ≠ L^⊥ are excluded. C ≅ W₁ is an isomorphism of abelian groups, not of modules over the translations (Section 4).

**Where to start.** `solution/solution.md`: Section 0 (statements), Sections 1-6 (the complete proof of Theorem A and its
corollaries, about a third of the text), Section 11 (what is proved, what is conditional, and the comparison with #17750
and #17788). `solution/lean/README.md` lists the Lean definitions that have to be read to trust the formal statements.

**How to check.**
- *Lean.* The Lean files were checked on the solver's machine (the run's last check of a fresh copy of the package, finished
  2027-01-01 05:15:53 UTC: `check.sh` "OK: 22 theorems, standard axioms only", `tests/check.sh` 98 theorems, `kernel.sh`
  leanchecker OK and nanoda "Checked 41881 declarations with no errors"; output in `trace/session.jsonl.gz`, seq 4227); we did not rebuild them.
  They need Lean 4.37.1 and a built mathlib v4.37.1 (commit 58f6e1abecd1dd1ec62c854c5c1d0aa266502bcf), given by the variable
  `MATHLIB`: `MATHLIB=/path/to/mathlib4 solution/lean/check.sh OUT`, then `solution/lean/kernel.sh OUT` and
  `solution/lean/tests/check.sh OUT` (the default paths of these three scripts were changed by us to paths relative to the
  script; the Lean sources are the run's).
- *Programs, quick part* (about a minute on 8 cores; Python 3.12), in a copy of `solution/code` without `results/`:
  ```
  cd solution/code
  python3.12 -m venv venv && venv/bin/pip install -r requirements.txt
  PATH=$PWD/venv/bin:$PATH M2=$PWD/venv/lib/python3.12/site-packages/sage_wheels/bin/M2 J=8 ./run_all.sh models
  ```
  then compare the new `results/` with the shipped one. Our re-run of exactly this (`check_output.txt`; python in isolated
  mode): all 67 jobs exit 0; of the 68 files written, 41 are byte-identical to the shipped ones (all 13 outputs of the Python programs among them) and 27 differ only in the printed timings of Macaulay2; none differs otherwise.
- *Programs, everything:* the run's "Reproduction" section below (about 25 min on 16 cores; it also needs Singular, in the
  PyPI package passagemath-singular). We did not re-run it. Our deep review re-ran 13 Python and 8 Macaulay2 jobs, the
  reviewer R5's braiding program and the programs of the reviewers R8 and R9 (97 jobs) from clean copies: all outputs equal
  to the stored ones apart from timings and from how many random cases finish within a time limit (machine-dependent, as the
  run's README says).

**Left out of these materials.** 13 raw Macaulay2 output files of `solution/code/results/delta/` over 100 kB (9.3 MB in
all; `./run_all.sh delta` writes them again; names and sha256 in `EDITS.md`). The run's `reviews/` (the referees' reports),
`log.md`, `plan.md`, downloaded `sources/`, scratch `tools/` and the Lean installation. Files of the run that refer to
`reviews/`, `log.md` or `plan.md` refer to the run's folder; the referees' sessions, each ending with its report, are in
`trace/subagents/`.

**How this was checked.** Only by AI agents:
- The run's referees: 26 subagents started by the run, fresh-context instances of the same model as the author (Claude Opus
  5.6), not independent. Those named R1-R19 and R21-R25 checked the proofs step by step, the Lean definitions and statements
  against the sources, and the programs, with their own programs in part; one more was stopped before it gave a result, and
  R26 was still running at the cut.
- Our deep review (a Claude Code agent, Claude Opus 5.5, fresh context) re-derived the critical path by hand (Lemmas 1-4,
  Theorem 5, Lemmas 6-8, Propositions 9 and 10, Theorem A, Corollaries A1 and A2), checked the cited passages of the sources
  and the comparison with #17750 and #17788, and re-ran the programs as above. It found no gap in the mathematics.
- An audit (a separate Claude Code agent, Claude Opus 5.5, fresh context) re-derived Lemmas 1, 3 and 4, Theorem 5, Lemmas 6-8,
  Propositions 9 and 10, Corollary A2 and (4.4) by hand, checked the comparison with #17750 and #17788 and the dates, re-ran the
  quick part of the programs from an empty copy in its own fresh virtual environment (no value differs; 28 files byte-identical,
  40 differ only in the printed timings of Macaulay2), rebuilt the trace from the redacted session files byte for byte, and
  checked the files for private data and for wording of the run's instructions. It did not rebuild the Lean files.

**Run details.** Claude Code 2.1.358 with Claude Opus 5.6 (`claude-opus-5-6`), effort max, autonomous, with fresh-context
referee subagents of the same model, in a container with internet access (scholarly sources and PyPI, audited), 24 h budget,
started 2026-12-31T08:34:09Z. The run was still going when this record was cut (2027-01-01 05:41:51 UTC). These materials are
made from a frozen copy of its files taken at that time (21 h 08 min after the start). API cost up to the cut: about $449
(448.97 USD), estimated from token counts at list prices; the run was still going (main session and its 26 subagents;
$4/M input, $20/M output, $0.20/M cache read, $5/M 5-minute cache writes; the same method ran a few per cent low on a finished
run). Software: Lean 4.37.1 with mathlib v4.37.1; Python 3.12 with numpy and python-flint 0.9.0; Macaulay2 1.26.11 and
Singular 4.4.1 (PyPI packages passagemath-macaulay2 and passagemath-singular 10.8.17).

**Files.** `solution/solution.md` (statements, definitions with their places in the sources, proofs, tables),
`solution/lean/` (Lean 4 proofs and tests), `solution/code/` (programs, `requirements.txt`, stored outputs in `results/`,
summary in `results/summary.txt`), `status.json` (the run's status file), `task.md` (the problem statement given to the run),
`EDITS.md` (every change we made to the run's files), `check_output.txt` (our re-run), `trace/` (the redacted session
records, cut at 05:41:51 UTC; see `trace/README.md`), `SHA256SUMS.txt`. 2,610 files, 5.7 MB without this README and SHA256SUMS.txt (trace/: 61 files, 3.1 MB).

---

# PC-004933: is the constraint group C always isomorphic to the planon quotient W₁?

**Claim type: partial result** for the question as posed in `task.md` (PC-4933).
- *Proved.* Theorem A and Corollaries A1 and A2 of `solution/solution.md` (see "Result" below). The proof passed fresh-context reviews by AI agents (subagents of the same model as the author, not independent). Theorem A and Corollaries A1 and A2 are also proved in the proof assistant Lean 4 (`solution/lean/`). No human expert has checked the text or the formal definitions.
- *Question in `task.md`.* It asks about all planon-modular fracton orders of local, gapped, translation-invariant three-dimensional bosonic Hamiltonians with abelian fusion of finite exponent
  and no nontrivial fully mobile point-like sectors. It is answered (yes) for class 1 below, which contains class 2. For all other such orders it is enough to show one property of the planons (given a physical locality argument), or the assumptions on line-like excitations
  that are named under "What stays open" (those of Proposition 15 if these excitations are abelian, those of Proposition 13 in general). We expect these properties for physical reasons, but they are not proved.
- *Parallel submissions.* On 1 January 2027 two other contributors opened Physics Commons issues for the same problem, both accepted (claim there: partial result). #17750 (Q. Qian, 03:27 UTC) proves, in a different way, the algebraic core of this solution, Theorem 5: C ≅ Hom(W₁, ℚ/ℤ) for every planon-modular S with S ≅ Ext²(S̄, R_n) (R_n = ℤ_n[translations]; in S̄ translations act by their inverses); with Corollary 7.23 of arXiv:2610.40596 this implies Theorem A. #17788 (Y. Sultan Abylkairov, 05:02 UTC) proves Corollary A1, C ≅ Hom(W₁, ℚ/ℤ) for every planon-modular Pauli code with a unique ground state and any qudit dimensions, with an explicit pairing by periodic planon stacks; it derives the relation for general Hamiltonians from a form of the excitation-detector principle, and gives an abstract p-theory for which it fails. The works are independent: Theorem 5, Theorem A and Corollaries A1 and A2 were written here on 31 December 2026, 09:16 UTC (`trace/`, seq 208). Both were public first. Not in either: Theorem A as a stated and proved theorem on braided fusion complexes, the crosswise form for CSS codes (Corollary A2), the elementary proof of (4.4), the form δ of Theorem B with Proposition 12 (another form of the condition of #17788 and of its proof for Pauli codes), Propositions 13 and 15, the computations, and the Lean proofs. Details: `solution.md`, Section 11.

**Result.** Let C = Q/π(S) and W₁ = S/Σ_a S_a be the constraint group and the planon quotient of a planon-modular fracton order in three dimensions
(arXiv:2412.14320; the definition excludes nontrivial fully mobile point-like sectors). Here S is the group of point-like sectors, S_a the planons of orientation a, K_a the sectors that braid trivially with S_a, Q = ⊕_a S/K_a, and π: S → Q the projection. Then, as abelian groups,

    C ≅ Hom(W₁, ℚ/ℤ) ≅ W₁        at every fusion order n, prime or composite,

1. for every planon-modular theory whose module of point-like sectors (possibly after coarsening) is the fusion module H₋₁ of a nondegenerate braided fusion complex in d = 3 in the
   sense of arXiv:2610.40596;
2. for every planon-modular translation-invariant three-dimensional Pauli stabilizer code with L = L^⊥ (every Pauli operator of finite support that commutes with all stabilizers is a stabilizer up to a phase), i.e. with
   a unique frustration-free ground state on the infinite lattice; CSS or not, with qudits of any finite dimensions. (This is a special case of 1.; `solution.md` also gives a direct proof.)

For CSS codes: C_X ≅ Hom(W₁^Z, ℚ/ℤ) and C_Z ≅ Hom(W₁^X, ℚ/ℤ). In general C_X ≇ W₁^X.

**Which open part it addresses.** The open question on p. 18 of arXiv:2412.14320 ("At present, we do not have an explanation for this phenomenon"), which is the question of `task.md`. It is
answered for class 1 above, which contains class 2, not for all gapped Hamiltonians.

**What stays open.** Gapped Hamiltonians that are not known to be described by a nondegenerate braided fusion complex. (arXiv:2610.40596 expects such a description for all gapped abelian phases, Question 1.2, but does
not prove it.) In every planon-modular theory the axioms of arXiv:2412.14320 give C ≅ Hom(S*/Σ_a (S*)_a, ℚ/ℤ), where S* is the module of functionals on S that are local along a direction t transverse to all planes, and (S*)_a its part fixed by the translations along a
(`solution/solution.md`, (4.4); in substance also in #17750). So for every such Hamiltonian C ≅ W₁ holds if and only if the groups S/Σ_a S_a and S*/Σ_a (S*)_a are isomorphic. An isomorphism S ≅ S* of modules over the translation group is enough. In terms of planons, Section 8 locates the gap:
- W₁ is a subgroup of the finite group D = Q/π(Σ_a S_a) with D/W₁ ≅ C (D and W₁ ⊂ D are already in arXiv:2412.14320, App. A). The planon braiding defines an alternating form δ on D. If W₁ is equal to its orthogonal complement W₁^⊥, then C ≅ Hom(W₁, ℚ/ℤ). If W₁ ⊂ W₁^⊥ and δ is
  nondegenerate, this condition is also necessary, and |C|/|W₁| = |W₁^⊥/W₁| (Theorem B).
- W₁ ⊂ W₁^⊥ follows from locality, by a physical argument. For planon-modular Pauli codes with L = L^⊥, W₁ = W₁^⊥ is proved (Proposition 12).
- W₁^⊥ ⊂ W₁ says that certain periodic arrays of planons (called neutral) are trivial if no point-like sector detects them. This is a case of the excitation-detector principle of arXiv:2506.21773 (up to a physical argument
  that identifies two meanings of "trivial"). The principle is expected for gapped phases, but we know no general proof in the form that is needed here. This is the gap. A Hamiltonian with C ≇ W₁ would have to violate it (or the locality argument).
- W₁ = W₁^⊥, and with it C ≅ Hom(W₁, ℚ/ℤ), also follows from two assumptions (L1), (L2) on the line-like excitations along a direction t transverse to all planes, if these are abelian (Proposition 15). The assumptions are stated in Section 0 of `solution.md`; roughly, such an excitation is determined locally, and made periodic along t with one suitable period the system is a
  two-dimensional topological order with nondegenerate braiding whose anyons are the line-like excitations with this period. If there are non-abelian ones, Proposition 13 gives the same conclusion from nondegenerate braiding and two expected consequences of their locality, again for one suitable period. Nondegenerate braiding is generally expected; for the rest there are physical arguments only.
  For planon-modular Pauli codes with L = L^⊥ all assumptions of Proposition 15 are proved.

The axioms of arXiv:2412.14320 alone do not imply C ≅ W₁, not even together with W₁ ⊂ W₁^⊥ and a nondegenerate δ (Section 9). No counterexample with a Hamiltonian was found.

## Method
1. In a planon-modular theory S_a is the part of S fixed by the translations 𝒯_a, and K_a is the kernel of an explicit element α_a of the translation group ring. So C and W₁ depend
   only on the module S (Lemma 1; most of it is already in arXiv:2412.14320, App. A).
2. For the module S* of functionals that are local along a direction t transverse to all planes, a telescoping sum gives two injective homomorphisms, W₁(S*) → Hom(C(S), ℚ/ℤ) and
   C(S*) → Hom(W₁(S), ℚ/ℤ) (Lemmas 3, 4).
3. Nondegenerate braiding gives S ≅ Ext²(S̄, R_n) ≅ S* as modules over the translation group (Section 5). Then both injections are isomorphisms by counting (Theorem 5). The group structure is kept at composite n, because
   the maps are homomorphisms.

## What was checked
- **Proof:** checked by AI reviewers with a fresh context (subagents of the same model as the author, not independent); no gap was found in a proof. The complete proof was re-derived step by step by R4, R6, R10 and R23 (R4, R6 and R10 at earlier stages of the text). Single parts: the first version (R1-R3), the changes after R6 and the wording of the claim (R7), Theorem B (R8), Proposition 12 (R9), Proposition 13 (R14, R15),
  two-dimensional codes (R16), Lemma 14 and Proposition 15 (R17), the summaries of Propositions 13 and 15 (R18, R19), the last Lean proofs (R21, R22), the comparison with #17750 and the changes after R23 (R24), formula (4.4) and its uses (R25), and code, numbers and prior work (R5; R6 also reran all programs). R15 and R23 also compared all files with each other. The reviewers corrected the physical discussion, the wording, some credits, and several short versions of Propositions 13 and 15 that left out assumptions;
  R22 found that the text did not say why a frustration-free ground state exists (one sentence, added). All fixes are merged. (The reports are not part of these materials; the reviewers' sessions, with their reports, are in `trace/subagents/`.) (What R3, R4, R6 and R7 say about "Theorem B" and the hypothesis (M_N) refers to an earlier, weaker version. Theorem A and its corollaries did not change.)
- **Machine-checked proofs** (`solution/lean/`, Lean 4 with mathlib): Theorem 5 with the explicit formula (4.3) for the isomorphism, Theorem A as stated in `solution.md`, Corollary A1 for every planon-modular Pauli code with L = L^⊥ (that the planon braiding of the code satisfies the axioms of a p-theory is proved as well), that L = L^⊥ is equivalent to a unique frustration-free ground state, Corollary A2 (the crosswise isomorphisms for CSS codes), and Propositions 13 and 15 (with the conclusion C ≅ Hom(W₁, ℚ/ℤ); W₁ = W₁^⊥ for Propositions 13(1) and 15 in `solution/lean/tests/`), from the
  definitions and with the three standard axioms of Lean only. The self-duality S ≅ S* is proved there in a different, elementary way. Lean's kernel and the independent checker `nanoda` accept the proofs. Eight fresh-context AI reviewers compared the formal definitions and
  statements with the sources and the text: R11 (Theorem 5), R12 (codes and complexes), R13 (the braiding of planons, tests, package without Propositions 13 and 15), R14 (first version of Proposition 13), R15 (its present version; it repeated all checks of the package), R17 (Lemma 14 and Proposition 15), R21 (Corollary A2, formula (4.3)), R22 (ground states). As a test of the definitions, the X-cube code, given by its stabilizers, is proved to satisfy the formal hypotheses, with C ≅ W₁ ≅ ℤₙ³, C_X ≅ W₁^Z ≅ ℤₙ² and C_Z ≅ W₁^X ≅ ℤₙ.
  Not machine-checked, in particular: Theorem B and Proposition 12 (`solution.md`, Section 8), (4.4) and the two examples of Section 4, and the examples of Section 9 except one (the X-cube lineon sector, n = 2).
- **Label of the claim:** partial result, measured against the question in `task.md`, as reviewer R6 recommended. The reviewers agree on what is proved and on what stays open.
- **Computations** (support the theorem, not part of the proof). C ≅ W₁ was found
  - for all models of arXiv:2412.14320, Tables II and III (among them the four color cube, FCC), at n = 2, 3, 4, 6, 8, 9 (FCC at n = 8, 9: one CSS sector only), and for 7Xc and 7PT at n = 2. Seven-planar sector ranks (C, W₁): (1,6), (6,1), (5,8), (8,5),
    so there C of one CSS sector matches W₁ of the other;
  - for 18 twisted non-CSS codes at n = 4, 8, 9 (eight of X-cube type; ten anisotropic ones, where C ≅ W₁ is elementary because there are only two orientations);
  - for 10 non-CSS codes in which C can have cyclic factors of different orders (for example C ≅ W₁ ≅ ℤ₂⁵×ℤ₄×ℤ₈³);
  - for 480 random CSS cases at n = 4, 6, 8, 9: 240 sectors that are self-dual up to inversion of the translations, with C ≅ W₁ (126 of them have only two orientations, where this is elementary) and 240 pairs of sectors with C_X ≅ W₁^Z and C_Z ≅ W₁^X
    (in 69 of them C_X ≇ W₁^X; in 65 all groups are 0). No mismatch. (The general program did not finish 3 of the 480 cases within 2 hours; a second program with closed formulas finished them.)
- The program of reviewer R5 computes K_a from the braiding of string operators and does not use Lemma 1 or any duality. It finds C ≅ W₁ in all 62 runs with L = L^⊥ (at most 60 different codes; 21 runs have only two
  orientations, where C ≅ W₁ is elementary), with the same groups as our programs where both were run.
- An extension of this program computes the form δ of Theorem B from the stabilizers: in all 62 runs δ is alternating and nondegenerate and W₁ = W₁^⊥. The pairing of all sectors from which Proposition 12 constructs the isomorphism S ≅ S* was
  computed from the stabilizers in 53 of these runs (seven others need more than 400 s or 5.5 GB; the two codes of the part `verylong` were not tried): it has the properties used in the proof, and on planons it agrees with the measured braiding.
- Reviewers R8 and R9 tested the new parts with separate programs: Theorem B on 2400 random abstract theories, W₁ = W₁^⊥ on 360 random non-CSS codes, Proposition 12 on 92 random codes (R8; 13 more were not finished) and in 65
  further cases, some of them with C not free (R9). No failure. (`solution/code/reviewers/`)

## Files
- `solution/solution.md`: exact statements, definitions with their places in the sources, full proofs, tables.
- `solution/code/`: three programs of our own (Python; Macaulay2; Python with Singular), the program of reviewer R5, and the test programs of reviewers R8, R9 and R16; see `solution/code/README.md`. Outputs in `solution/code/results/`,
  summary in `solution/code/results/summary.txt`.
- `solution/lean/`: the machine-checked proofs. Its README says which definitions have to be read, what is not formalized, and how to check the proofs. `solution/lean/tests/`: tests of the formal definitions on known models, most of them written by the reviewers R11 to R15, R17, R21 and R22.
- `status.json`: the run's status file. Not part of these materials: the reports of the reviewers (`reviews/`; their sessions are in `trace/subagents/`), the run's `plan.md` and `log.md`, the downloaded sources, the scratch files and the Lean installation with the built library.

## Reproduction
```
cd solution/code
./run_all.sh                                  # everything except verylong, about 25 min on 16 cores
./run_all.sh models                           # single parts: models, twisted, compact, braiding, delta, phi, A, B, closed, long, report
./run_all.sh verylong                         # afterwards: cases that need up to 2 h each, about 2 h in total
reviewers/run.sh                              # programs of the reviewers R8 and R9, about 10 min with 5 processes
./run_all.sh report > results/summary.txt     # summary of all outputs
```
From the top directory:
```
solution/lean/check.sh OUT                    # machine-checked proofs, 1 to 2 min; OUT = an empty directory for the compiled files
solution/lean/kernel.sh OUT                   # replay by Lean's kernel and by the independent checker nanoda, about 1 min
solution/lean/tests/check.sh OUT              # tests of the formal definitions, about 1 min
```
All these commands except `verylong` were last run on a fresh copy of the files on 2027-01-01, 04:40 to 05:16 UTC. No value differs from the published ones; which random cases finish within the time limits depends on the machine.

The Lean files need Lean 4.37.1 and a built copy of mathlib v4.37.1 (`MATHLIB`; see `solution/lean/README.md`). The programs need Python 3.12 with numpy and python-flint, Macaulay2 and Singular (set M2 and SINGULAR if they are not in PATH; both are in the PyPI packages passagemath-macaulay2 and
passagemath-singular).

## Prior work closest to this result
- arXiv:2412.14320 defines C and W₁, proves that both are finite and that C = 0 if and only if W₁ = 0, and observes C ≅ W₁ in its examples without explanation.
- Physics Commons #1593 (Sec. 5, Eq. (4)) and its review #1620: for untwisted gauged plane-profile CSS codes, W₁ of the magnetic sector is the dual of a group that is the constraint group of the
  electric sector (#1620 calls it that). This is one of the two isomorphisms of the CSS corollary, for this class. For one family #1620 computes enough to read off C ≅ W₁, without remarking it.
- The repository behind Physics Commons #886 lists C next to the weighted quotients for five CSS codes or families of CSS codes; C ≅ W₁ in every row, not remarked.
- arXiv:2612.19382, App. B, contains the numbers for the seven-planar sectors from which the crosswise equality can be read off; not remarked.
- The self-duality S ≅ Ext²(S̄, R_{ℚ/ℤ}) for point-like nondegenerate complexes is Corollary 7.23 of arXiv:2610.40596 (`solution.md` gives a direct proof).
- Compactification of gapped three-dimensional stabilizer models to two-dimensional topological orders, and the operators that wrap the compact direction, are studied in arXiv:1903.12246. It does not discuss C and W₁.
- Local functionals, perfectness (S ≅ S*) and compactification along t^N were introduced for planon-only orders in arXiv:2506.21773; there C = W₁ = 0. The excitation-detector principle is from the same paper;
  arXiv:2610.40596, Theorem 8.17, proves it for nondegenerate braided fusion complexes. Neither paper relates it to C and W₁.
- Physics Commons #15689 (31 December 2026; review #17186) treats a version of this principle for general gapped Hamiltonians; it is not used here, and whether it gives the property needed here has not been checked.
- Parallel work: Physics Commons #17750 (1 January 2027, same problem), see the top of this file. It does not mention braided fusion complexes, and it verifies its hypothesis for Pauli codes with L = L^⊥ whose stabilizer module is free. (If n is square-free, for instance prime, these are all planon-modular codes with L = L^⊥ on ℤ_n qudits; if a square divides n, there can be others.
  Its theorem applies to those as well, but this is not said there.) Not in #17750: the proof that the hypothesis holds for these other codes and for braided fusion complexes, the crosswise isomorphisms for CSS codes (Corollary A2), the explicit isomorphism (4.3) and its relation to the planon braiding (Theorem B, Proposition 12), p-theories for which the conclusion fails (Section 9),
  the conditional results for other Hamiltonians (Propositions 13 and 15), computations, and machine-checked proofs.
- Parallel work: Physics Commons #17788 (1 January 2027, same problem; accepted), see the top of this file. It proves Corollary A1 with an explicit pairing; there the planon braiding of a code is defined as the value of a large planon loop on an excitation, not matched formally with the form of arXiv:2412.14320 (this matters little, because K_a depends only on the module S, Lemma 1). Its condition on periodic planon stacks is, in substance, property (B) of Section 8 with its converse. Not in #17788: Theorem A (braided fusion complexes appear there only in a remark on [B, Thm. 8.17]), the crosswise isomorphisms for CSS codes (Corollary A2), (4.4), the form δ of Theorem B, Propositions 13 and 15, the computations at composite and mixed n and for non-CSS codes, and machine-checked proofs.

Apart from #17750 and #17788, which appeared during this work, we found no source that states or proves C ≅ W₁, or a duality between C and W₁, in general.

## Sources used
- https://arxiv.org/abs/2412.14320 (v2), https://arxiv.org/abs/2610.40596 (v2), https://arxiv.org/abs/2612.19382 (v1), https://arxiv.org/abs/2506.21773 (v1),
  https://arxiv.org/abs/2204.06023 (v3), https://arxiv.org/abs/1903.12246 (v1), https://arxiv.org/abs/1911.01470 (v3), https://arxiv.org/abs/1807.01951 (v3)
- https://github.com/OpenRSI-Foundation/physics-commons issues 886, 1593, 1620, 15689, 17186, 17750, 17788, https://github.com/xiaohuang-6/pc-4935-k-planar-xcube, https://github.com/QingyunQian/OpenProblemHunter and, for #17788 (added in the preparation of this submission), https://github.com/sultan11th/physics-commons-research (commit 87eb358, `pc-4933/proof.md`)
- Read for background and the novelty check only: https://arxiv.org/abs/2609.25767, https://arxiv.org/abs/2509.10418, Physics Commons issues 1626, 4935, 4939, 10722 and the files behind them

## Limitations
- No human expert has checked the proofs. Theorem 5 with formula (4.3), Theorem A, Corollaries A1 and A2, the equivalence of L = L^⊥ with a unique frustration-free ground state, Lemma 14 and Propositions 13 and 15 also have proofs that were checked by a proof assistant; for S ≅ S* this is a different proof than the one in the text. There it remains to compare the formal definitions and statements
  with the sources, which only AI reviewers have done. All other statements were checked only by the author, an AI agent, and by fresh-context AI reviewers of the same model.
- The result is about abelian groups. C ≅ Hom(W₁, ℚ/ℤ) also holds as modules over the translation group, C ≅ W₁ in general does not (Section 4).
- Novelty search: arXiv API, INSPIRE-HEP, Semantic Scholar, OpenAlex (two queries at the start of the run: a title search for the word "planon" and the works that cite arXiv:2412.14320) and Physics Commons, several passes from 2026-12-31 08:40 UTC to 2027-01-01 04:37 UTC (times and queries in `trace/`). The pass at 04:08 UTC found #17750 (opened at 03:27 UTC); Physics Commons at 04:37 UTC, nothing further; #17788 (opened at 05:02 UTC) appeared after that. Full texts of recent citing papers were searched by keyword, not read in full.
- Macaulay2 1.26.11 has a fault: `mingens` and `trim` can return sets that do not generate, over rings built as ZZ[..]/(n,..) (`solution/code/m2/bug_mingens.m2`). A first version of our
  Macaulay2 program used them; everything was recomputed without them, with the same values.

