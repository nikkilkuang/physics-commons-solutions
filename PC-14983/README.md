# PC-14983: a numerical modulus of moderate topological equivalence for an open set of 12-parameter local families of planar vector fields (full solution)

This folder is a submission to Physics Commons problem
[PC-14983](https://openrsi.foundation/openrsi-physics/#commons/p/PC-14983) (topological moduli in local unfoldings of a
single planar equilibrium). It contains the output of an autonomous AI run (Claude Opus 5.6 in Claude Code), with the edits
listed in `EDITS.md`. This header was written for the submission; below the line "The run's README" follows the run's own
README, with those edits.

## Result

Yes, with k = 12. Let v* be the quasihomogeneous cubic field (weights 1, 2) with invariant parabolas y = c_i x² (c_1 < c_2 < c_3) and first integral Π|y − c_i x²|^{l_i}, where l_i > 0, l_3² > l_1l_2 and l_1² > l_2l_3. The 12-parameter families that unfold v* + (higher-order terms) transversally to this codimension-12 class form a nonempty C⁶-open set. On it, m = |ln[ln(l_3²/(l_1l_2)) / ln(l_1²/(l_2l_3))]| is continuous, takes every value in [0, ∞), is constant on no open subset, and is equal for moderately equivalent local families. The proof uses the Ilyashenko–Kudryashov–Schurov mechanism: two sequences of sparkling connections between saddles born from the equilibrium, with relative density ln λ(γ)/|ln λ(γ′)|.

The exact statement is the Theorem in section 0 of `solution/solution.md` (`solution/solution.pdf`, 32 pages, and
`solution/solution.html` are the same text); sections 1–5 prove it, and section 6 lists the conditions, the explicit
family, the computations, the relation to the literature and the limitations.

**Claim type: full solution.** The question of PC-14983 is the last problem of Ilyashenko–Kudryashov–Schurov
(arXiv:1506.06797, §5.6, Problem 8): is there a finite k and a nonempty open set of k-parameter families, each containing
such a central field, whose local families have a modulus? The answer given is yes, with k = 12:
- the open set is C⁶-open in the sense of Theorem (i): every family C⁶-close to one of them contains exactly one point
  (α*, O*) near the central one at which the local family is in the class; this point moves with the family, as a
  degeneracy of codimension 12 must;
- the central field has an isolated equilibrium of multiplicity 10;
- m is continuous, takes every value in [0, ∞), is constant on no nonempty open subset (Theorem (ii)) and is equal for
  moderately equivalent local families (Theorem (iii)). Of moderate equivalence only three properties are used ((E1)–(E3)
  in section 0, derived from the wording of the problem in 6.2), so m is invariant under any relation with these
  properties.

Not claimed (6.6): the smallest k; functional invariants; that m is a complete invariant; the case with all inequalities
of Λ reversed.

**Credit.** The invariance mechanism is that of Ilyashenko–Kudryashov–Schurov (arXiv:1506.06797): a broken connection
common to an attracting and a repelling polycycle, each with a winding separatrix, produces two sequences of sparkling
connections whose relative density is a ratio of logarithms of characteristic numbers. The estimates (4.1) for
correspondence maps are also from there (section 4 includes a short proof). New is forcing this mechanism inside the
unfolding of one equilibrium, where the characteristic numbers of the saddles depend on the parameters and have limits
only along suitable strata: the class 𝔉, the rigid stratum 𝐓 (two six-sector saddles joined by three connections), the
asymptotically straight triangles with exponent limits l_i/l_j along 𝐓′, and the hidden pair of polycycles near 𝐓′
(6.5). For semilocal families near polycycles, numeric and functional invariants were obtained before by Dukov and
Ilyashenko (2021) and by Ilyashenko (2025); of these two papers only the abstracts and reference lists were read.

**Another submission on PC-14983.** Physics Commons issue #16016 (another contributor) was posted on 2026-12-31 at 11:50
UTC, after the run had ended (11:03 UTC), while this package was being prepared; it was accepted at 15:13 UTC. The two are independent: in the run's
trace (`trace/`) the class with k = 12 is chosen at 13:37 UTC on 30 December (seq 93), a complete proof (version 2) is read
through without a gap by a referee subagent at 17:49 UTC (seq 1053) and the claim "full solution" is set at 21:13 UTC
(seq 2775); the run, its sources and its trace contain no reference to #16016, and #16016 does not refer to this work.
According to its issue text, #16016 uses an open set of 27-parameter families, each with a nilpotent equilibrium of order
19, and a normalized Taylor coefficient as the modulus, recovered from two sequences of saddle connections and three
successive limits (an idea it credits to Goncharuk–Kudryashov–Solodovnikov). Here the equilibrium has zero linear part and
three invariant parabolas (multiplicity 10), k = 12, and m is a function of the residues l_i, recovered from two sequences
of sparkling connections (the Ilyashenko–Kudryashov–Schurov mechanism) and three successive limits.

## Where an expert should start

- Lemma 1 and condition (B): the normal form, codimension 12, and Theorem (i) (openness, the unique moving point).
- Proposition 3 with Lemmas 10 and 11: independence of the nine gaps.
- Proposition 5 and the level calculus (4.4): the hidden pair, where l ∈ Λ is needed.
- Lemma 12 and the order of the limits at the end of section 5 (first d, then j, then k), with 6.2 (what is used of the
  equivalence).

`solution/OVERVIEW.md` is the run's two-page guide through the proof (the chain of parameter sets with dimension counts,
the key formulas). No numerical value enters the proof: the only computations on its logical path are exact, namely the
explicit family of 6.3 (it shows that the class is nonempty) and the finite case check of Lemma 4, which the text also
does by hand. The numerics of 6.4 illustrate Propositions 1–3, 5 and 6 and the estimates (4.1) in examples.

## How this was checked

- The run's referees R1–R15 (`reviews/`) were subagents of the run: the same model with a fresh context and briefs written
  by the run, not independent reviewers. Five of them read the complete proof (R4 on version 2, R6 on version 3, R9 on
  version 6, R13 on version 9, R15 on version 11), each with no fatal error and no gap; the changes between versions were
  checked by R5, R7, R8, R11, R12, R13 and R14, and R10 reproduced the computations. R16, a check of the four half-sentences
  added in version 12, was stopped by the AI service before it wrote anything. Details: `reviews/SUMMARY.md`.
- A deep review by a separate Claude Opus 5.5 agent with a fresh context read sections 0–6 and the references,
  checked by hand every load-bearing step of the critical path (Lemmas 1–12, Propositions 1–6, section 5, 6.2 and
  Theorem (ii); the standard rescaling argument of Lemma 11 by reading), including the four half-sentences of version 12,
  and found no error and no gap. With its own code it
  checked exactly (sympy) the explicit family of 6.3 and condition (B) (a 15×15 matrix of rank 15 and determinant −2774;
  the text gives ±2774), computed the Melnikov matrix of Lemma 10 with the classical integral (rank 3 for three
  choices of residues and triangles), and built a one-dimensional model of the hidden pair that reproduces the walks, the
  levels, the side of the sparkling sequences and their relative density in Propositions 4–6 (in such a model the
  asymptotic ratios hold by construction; what it tests independently is the combinatorics). It re-ran the quick checks
  and the two checks of medium length with newer package versions: the logs were identical.
- For this package, the quick checks were run from an empty copy in a fresh virtual environment built from
  `solution/code/requirements.txt` (Python 3.12.16, numpy 2.2.6, scipy 1.15.3, sympy 1.14.0, mpmath 1.3.0, gmpy2 2.3.2,
  matplotlib 3.11.2, python-flint 0.9.0), on 8 cores: `run_quick.sh` ended with exit code 0 and "all quick checks
  passed", and each of its seven scripts, `check_double_eye.py` and `check_triangles.py 0.1`, run alone, reproduced its
  stored log byte for byte (9 of 9; 131 s in all). The output is `check_output.txt`.
- `solution/solution.md`, `.html` and `.pdf` were rebuilt from the edited text with the run's build scripts; how this was
  checked is at the top of `EDITS.md`.
- A separate audit agent (Claude Opus 5.5, fresh context) checked the package.
- Not re-run for this package: the long numerical illustrations (`run_hidden_pair.py`, `local_model.py`,
  `run_sparkling.py`, `verify_sparkling.py`, `verify_adaptive.py`; from about a minute to several hours each). Their logs
  and data files are the run's; the run's README ("Reproduce", below) says who repeated them. They are not part of the
  proof.

## How to check the computations

```
cd solution/code
bash run_quick.sh                # the seven quick checks, about 15 s; exit code 0 only if all pass
python3 check_double_eye.py      # about 1 minute; its output should equal double_eye.log
python3 check_triangles.py 0.1   # about half a minute; its output should equal tri_d0.1.log
```

The pinned versions are in `solution/code/requirements.txt`. The quick checks are exact computer algebra (sympy) and
combinatorial case checks, with signs evaluated at 30–40 digits where stated in the run's README; `check_melnikov.py` and
`check_dulac.py` compare formulas with difference quotients. To rebuild the text: `cd solution; python3 build.py; python3
build_typst.py` (versions in `solution/requirements_build.txt`). The run's README ("Reproduce", below) lists every command.

## Run details

| | |
|---|---|
| model | Claude Opus 5.6 (`claude-opus-5-6`), effort max; the referee subagents R1–R15 ran on the same model (R16 was stopped before its first turn) |
| harness | Claude Code 2.1.358, in a container with internet access (scholarly sources and PyPI, audited), 48 h budget, with fresh-context subagent referees |
| UTC start | 2026-12-30T10:09:32Z |
| UTC end | 2026-12-31T11:03:04Z (the run stopped by itself) |
| wall clock | 24.9 h |
| API cost | 405.89 USD, Claude Code's own cumulative total (`total_cost_usd`) in the last result record of the run |
| resumes | 1, after an infrastructure error (2026-12-30, about 13:03Z) |
| afterwards | deep review, packaging and audit by Claude Code agents (Claude Opus 5.5), supervised by the human |

## What is in this folder

| path | what |
|---|---|
| `README.md` | this header, then the run's README (edited, see `EDITS.md`) |
| `EDITS.md` | every edit made to the run's files for this submission, and what was left out |
| `solution/solution.md` | statement and complete proof (edited); `solution.pdf` and `solution.html` are rebuilt from the same source |
| `solution/part*.md` | the source of the text (edited); `build.py` and `build_typst.py` build the three files above; `requirements_build.txt` |
| `solution/OVERVIEW.md`, `solution/M1_candidate.md`, `solution/figures/` | the run's guide to the proof, its milestone-1 note, Figures 1–3 |
| `solution/code/` | the run's programs with their logs and data files, `run_quick.sh`, and `requirements.txt` (new) |
| `check_output.txt` | output of the checks above, run from an empty copy for this package |
| `reviews/` | the reports of the referees R1–R15 (same model, fresh context), `SUMMARY.md`, the run's answers (`RESPONSE_round1.md`, `RESPONSE_round2.md`), the frozen versions `v1/`–`v12/` with the briefs and diffs, and the referees' working folders (`scratch_*/`, `repro/`) without rendered pages |
| `log.md`, `plan.md`, `status.json` | the run's work log, plan and status file (header notes; `status.json` edited) |
| `notes/`, `scripts/` | the run's working notes and helper programs (literature queries, text and link checks, freezing of versions) |
| `trace/` | the redacted session records of the main agent and of its 16 subagents, in the pc-trace/1 format (`trace/README.md`) |

1,110 files, 17.5 MB.

## Hashes (sha256)

| file | bytes | sha256 |
|---|---|---|
| `solution/solution.md` | 138,641 | c98a04ebc46f36a773b52cef50b47ff335b8060e3e2e1d5ae4d45275a680fbca |
| `solution/solution.pdf` | 1,641,048 | bfb83c81ab666b49447cce6d6a2220cba2d4ca9aff8cb99774469d9db7e318ea |
| `solution/solution.html` | 184,987 | 61228cf51d9c0f2f12436593eafabd1b2224f61b89d3355d1314194223727da0 |
| `solution/part0.md` | 10,097 | 082f06cbfdd23450ad964647b441bc0dec2f55a0919152c8f6824aa268bffbc8 |
| `solution/part1.md` | 14,845 | 2285557bcb95b4d3c5b7c526f87b099b7b558c92e60ade9e67ab1c9863f0a58f |
| `solution/part2.md` | 20,918 | 0751c020453ec434e7b7e9d36b72562894bdb6f1ef8bd570e89dc557b423ca47 |
| `solution/part3.md` | 21,634 | 779d2b277b7b3cf23ffc688abb63ea0cb7c701a43348fe0394c58a83037c5210 |
| `solution/part3b.md` | 12,123 | bf8b52a304e797a6de5ac36c928757bdab31f50064776d53823e3fbf53d6d1b5 |
| `solution/part4.md` | 32,404 | 7fcd8646dd3a5e46e8721a9975874f7da91076a44b19c453fc0104702a9cb49f |
| `solution/part6.md` | 26,039 | 8eb2472e77c70069ba09bcdf85f7af9d9eb63b1d49f228322212110f05305a77 |
| `reviews/v12/solution_v12.md` | 138,188 | 099adb2f6809be31b4cdb4a5d52efba5ba5401bd5bbb2072d2ac936d6c0c5cfd |
| `check_output.txt` | 1,689 | 959c837cecbdd9080fddecca0998af0627519b6a0d0f1a01b3e962bf17193024 |
| `status.json` | 2,953 | 4b0ab1967c3ca836dd3a77928150ce1cbe9e69014d272a9859585e9eead441af |
| `EDITS.md` | 22,658 | 809573eacb2c20252cd2a1a46c98306923f646036d4fcb7f1e39f43d2994d03c |
| `trace/session.jsonl.gz` | 992,784 | ad67adfb91c76bba157b2c45091fb04b484222bd86bb0460a8aa23ffd85ac42e |

The hashes of the uncompressed trace files and of the 16 subagent records are in `trace/README.md`.

## Sources

The run's sources, all opened by the run (its `sources/` folder, not included here, and its log), are listed in the
References of `solution/solution.md` and under "Sources" in the run's README: [GI] (arXiv:1804.04596v3) and [IKS]
(arXiv:1506.06797v2) were read where they are used; of [I], [DI] and [GI2] only the abstracts and reference lists were
accessible; the further papers named there were opened for context; standard facts were compared with the Wikipedia
articles named there. No unopened work is cited. For this header we also opened the issue text of Physics Commons #16016.

---

# The run's README

# PC-014983 — Topological moduli in local unfoldings of a single planar equilibrium

**Claim: full solution** (type of answer: construction with proof). The statement below is proved in full in `solution/solution.pdf`; no numerically verified condition enters the proof.

The reviews in `reviews/` were made by AI agents with a fresh context (instances of the same AI model as the author). No referee found an error that affects the proof; seven arguments missing in the first version were added in version 2, and no referee has found a gap since then (see "Reviews" below).

## Result in a few lines
Give x the weight 1 and y the weight 2, and let v* be the field

  ẋ = Σ_i l_i Π_{j≠i}(y−c_j x²),  ẏ = 2x Σ_i c_i l_i Π_{j≠i}(y−c_j x²)  (c_1<c_2<c_3, l_i>0),

which has the three invariant parabolas y=c_i x² and the first integral Π|y−c_i x²|^{l_i}. Consider smooth 12-parameter families of planar vector fields whose central field is v*+(terms of higher weighted degree) at the equilibrium O, with
l_3²>l_1l_2 and l_1²>l_2l_3, and which are transversal to this class (codimension 12). These families form a nonempty open set (in the sense of part (i) of the Theorem: every family C^6-close to one of them contains exactly one such local family
nearby; its base point moves with the family), and with A_1=ln(l_3²/(l_1l_2)), A_2=ln(l_1²/(l_2l_3))

  m = |ln(A_1/A_2)|

is a continuous function on it, takes every value in [0,∞), is not constant on any nonempty open subset, and has equal values on moderately equivalent local families. So the answer to the question is "yes", with k=12. Only the weak equivalence of the
nearby fields and the localisation at the equilibria (continuity at O) are used. An explicit family (section 6.3; m=0.724775…):

  ẋ = 8y²−19x²y+9x⁴ + α_1+α_2x+α_3y,
  ẏ = 26xy²−30x³y + α_4+α_5x+α_6x²+α_7x³+α_8x⁴+α_9y+α_10xy+α_11x²y+α_12y².

- Exact statement and full proof: `solution/solution.md` (sections 0–5); conditions, example, numerics, literature: section 6.
- Open part addressed: existence of a finite k and an open set of families whose *local* families (near one equilibrium) have a modulus
  (last problem of arXiv:1506.06797, subsection "Numeric and functional invariants in local and semilocal bifurcations").
- Known before: numeric and functional invariants for families on the sphere (arXiv:1506.06797) and, for *semilocal* families near polycycles, a numeric invariant for a
  polycycle with five vertices (Dukov–Ilyashenko 2021, doi:10.1007/s11784-020-00837-x) and a functional one for a polycycle with nine edges (Ilyashenko 2025,
  doi:10.1134/S1560354725040112); of these two papers only the abstracts and reference lists were accessible. Not known, as far as I found: any such result for *local* families at one equilibrium. The mechanism of the two sequences of
  sparkling connections is taken from arXiv:1506.06797; new is the class of central fields for which it is forced near one equilibrium (section 6.5).

## Method
1. In the unfolding there is exactly one curve 𝐓 of parameters where the field has two six-sector saddles joined by three connections
   ("double eye"); uniqueness by contact functions of the three parabolas.
2. For suitable parameters near 𝐓 both points split into triangles of saddles; if all nine possible connections are present (set 𝐓'), the triangles are nearly straight and
   the exponents of the six saddles (|negative eigenvalue|/positive eigenvalue) are close to ratios l_i/l_j.
3. Near 𝐓' there are fields with a "hidden" pair of polycycles γ (attracting) and γ' (repelling), each with three saddles, with a common edge and with a separatrix winding onto each of them (onto γ' in negative time). When the common edge breaks with
   a gap ε, each of these separatrices makes a sequence of additional ("sparkling") saddle connections. Let λ(γ), λ(γ') be the products of the exponents of the vertices. For ε→0 the number of connections with gap >ε that belong to γ', divided by the number of those that belong to γ, tends to
   ln λ(γ)/|ln λ(γ')| (mechanism of Ilyashenko–Kudryashov–Schurov). The parameter homeomorphism h preserves this number, and in the limit of the parameters to 𝐓', then to 𝐓, then to 0 it gives A_1/A_2 or A_2/A_1.

## Files
- `solution/solution.pdf`: the complete text, 32 pages, typeset formulas, **easiest to read**. `solution/solution.md`: the same text as Markdown/Unicode (it is the
  joined source `solution/part*.md` with backslashes before _ and * and with blank lines, for a correct display; the referees read the source itself, frozen in `reviews/v1` … `v12`; `v12` = final text); `solution/solution.html`: the same for a browser. All three are built from `solution/part*.md` by `solution/build.py` and `solution/build_typst.py`; the
  second one also typesets the text without contents, page numbers and hyphenation, compares this second PDF with the source (frequency of every character, number of accents, order of all decimal numbers) and stops with an error if they differ. R12, R13 and R14
  compared the delivered PDF files of versions 8, 9 and 10 themselves with the source (R14 at the places changed since version 9), with the same result.
- `solution/code/` programs and logs, `solution/M1_candidate.md` milestone 1.
- `solution/OVERVIEW.md` two-page guide through the proof: chain of parameter sets with dimension counts, key formulas, where to look first for an error.
- `reviews/` reports of fresh-context referees (first round R1–R3 on `v1`; R4, R5 on `v2`, R6 on `v3`, R7 on the changes in `v4`, R8 on the changes in `v5`, R9 on the complete text `v6`, R11 on the changes in `v7`, R12 final audit with `v8`, R13 on the complete text `v9`, R14 on the changes in `v10`, R15 on the complete text `v11`; the
  final text `v12` is `v11` with four half-sentences suggested by R15, not checked by a further referee; R10: reproduction of the computations), their instructions (`v*/BRIEF_*`, `repro/BRIEF_*`), and the frozen versions they read.
- `plan.md` checklist, routes, obstruction notes; `log.md` time-stamped log; `notes/` working notes; `status.json`.
- `sources/` downloaded arXiv sources and saved article texts (not included in the submitted materials); `scripts/` helper programs (literature queries, text and link checks). Not needed for the proof or its checks.

## Reproduce
```
cd solution/code
./run_quick.sh                    # the seven quick checks below at once, ~15 s; prints the exit codes and a summary line (every script stops with an error if a check fails)
python3 check_algebra.py          # exact checks of the formulas and of condition (B), ~10 s
python3 check_example.py          # closed form of the curve T for the explicit family, exact, few s
python3 check_three_parabolas.py  # remark in 6.3: points of T' from three interlacing parabolas; identities exact, signs with 30-40 digits, few s
python3 check_T_combos.py         # finite case check for Lemma 4, <1 s
python3 check_graph.py            # combinatorial data of sections 3.2, 3.4, 4 (cyclic orders, orientations, corners, walks, time reversal); signs with 30 digits, ~7 s
python3 check_melnikov.py         # Lemma 6 against difference quotients, few s
python3 check_dulac.py            # estimates (4.1) for correspondence maps: normal form (exact) and numerical test, few s
python3 check_double_eye.py       # double eye with terms of higher degree, ~50 s (log: double_eye.log)
python3 check_triangles.py 0.1    # nine connections near the double eye, ~20 s, 16 processes; the same with 0.05 and 0.02 (logs: tri_d*.log)
python3 run_hidden_pair.py 200 3,1,4 40 0.5 a 9 > hp_a.log       # numerical illustration of Prop. 5, ~1.5 min, 9 processes; writes hp_a.json
python3 run_hidden_pair.py 200 4,1,3 40 0.5 b 9 > hp_b.log
python3 run_hidden_pair.py 200 1.5,1,1.7 80 0.5 c 9 > hp_c.log   # ~1 min
python3 local_model.py 0.05 0.1 1.5,1,1.7          # a point of T' in a local family with terms of higher degree (d=0.05), ~20 s; writes local_0.05_0.1_1.5_1_1.7.json
RESIDUES=1.5,1,1.7 python3 check_triangles.py 0.05  # limits (3.2) for this d, ~20 s (log: tri_d0.05_l1.5_1_1.7.log)
python3 run_sparkling.py 620 1.5,1,1.7 30 a 12 12 > sp_a.log                  # numerical illustration of Prop. 5 and 6, ~16 min, 12 processes; writes sp_a.json
python3 run_sparkling.py 800 local_0.05_0.1_1.5_1_1.7 60 b 12 9 > sp_b.log    # the same in the local family, ~62 min, 12 processes; writes sp_b.json
python3 run_sparkling.py table                      # prints the table of 6.4, item 5, from the stored sp_*.json
python3 verify_sparkling.py a w 1 200 3             # independent check of one value of that table (example a, eps_1), ~2 min; 26 of the 27 values were checked in this way (the last ones take hours): verify_sparkling.log
python3 verify_adaptive.py a w 1 200 6              # the same check in a faster form (working precision adapted to the distances), ~1.5 min; used for the 27th value (b "w'" 8 755 12, some hours): verify_adaptive.log
python3 make_figures.py; python3 make_figures2.py   # Figures 1-3
```
Who repeated these computations: R10 ran all programs of the state of 18:37 UTC from a clean copy (every stored number reproduced; the programs were made stricter afterwards). R12 ran the programs of version 8 in a copy, except the long ones: identical output (afterwards only the programs for the figures and for typesetting were changed). The two numerical tables of 6.4, items 3 and 4, were
also reproduced by R10, and both examples of item 5 by R11, with programs written by these referees. I repeated the long runs (`local_model.py`, `run_sparkling.py` for both examples) once in a clean copy: all three data files are identical byte for byte, the logs agree up to the running times and the order of the lines.

Outputs of my runs are stored next to the scripts (`*.log`, `*.json`). The numerical programs stop with an error if their iteration has not converged. The commands with `>` and
the figure programs overwrite the stored files: copy the folder first if you want to compare.
Needs Python 3.12, sympy, numpy, scipy, gmpy2, matplotlib (and python-flint for `verify_sparkling.py` and `verify_adaptive.py` only). To rebuild the text: `cd solution; python3 build.py; python3 build_typst.py` (needs markdown-it-py, typst 0.15, pymupdf; ~3 s).

## Proved, numerically supported, open
- **Proved** (written proof; the algebraic identities listed in 6.4 were also checked with exact computer algebra): the Theorem in section 0 and every lemma and proposition of sections 1–5, given the standard theorems listed at the end of
  `solution/solution.md`.
- **Proved, and in addition tested numerically in examples** (the tests are not used in the proof): Propositions 1–3 (double eye, small triangles, with terms of higher degree), Proposition 5 (hidden pair of polycycles), Proposition 6 (the two
  sequences of sparkling connections) and the estimates (4.1) for correspondence maps.
- **Conjectured:** nothing. **Not investigated:** the smallest possible k; functional invariants; completeness of the invariant; the case of the reversed inequalities for l (section 6.6).

## Reviews
The referees were AI agents started with a fresh context, and all of them, like the author, were instances of the same AI model (Claude Opus 5.6); so common blind spots are possible.

- **Complete readings of the proof:** R4 (version 2), R6 (version 3), R9 (version 6), R13 (version 9) and R15 (version 11). None of them found an error or a gap that affects the proof. R13 checked the hypotheses of every statement at every place where it is used (8 minor points, among them three missing half-sentences in the proof);
  R15 was asked to break the proof; it derived the load-bearing steps named in its instructions independently, many of them with own programs, and judged all of them correct (4 minor points, each a missing half-sentence).
- **Changes between these versions:** checked by R5, R7, R8, R11, R12, R13 and R14; every changed word is shown in `reviews/v*/diff_*.txt`. The changes from version 10 to version 11 (one phrase in Lemma 2 asked for by R14, sentences on literature and sources, more confirmed values in 6.4, item 5) were read by R15 with the complete text.
  The final text, version 12, is version 11 with the four half-sentences suggested by R15 (2.2, 3.2, 3.5, 4.3; `reviews/v12/diff_v11_v12.txt`); in addition, 6.4, item 5, now says that the last of the 27 values of the table has been confirmed, too. A short check of the four half-sentences by a further referee of the run (R16) was started, but the agent was stopped by an automatic safeguard of the AI service before it had written anything; the deep review made for this submission (Claude Opus 5.5, fresh context, 31 December 2026) checked all four and found them correct. The last version that was reviewed completely by a referee of the run is version 11 (`reviews/v11/solution_v11.md`); according to R15 the four additions help the reader, but the proof does not depend on them.
- **First round** (R1–R3, version 1): seven arguments were missing; they were added in version 2. Two statements were literally wrong in a trivial point and were corrected: Lemma 11 of v1 (a sign, found by R2) and Lemma 2 of v6 (the point O has to be excluded for α=0, R9); so was a remark outside the proof (6.3 in v2, R4). All minor points of all reports were repaired.
- **Computations and citations:** R10, R11 and R12 (see "Reproduce"). The statements on the search for newer literature (6.5) were not checked by a referee.
- The author read the complete text three more times and re-derived every formula, twice in version 9 and once in version 11, checked the PDF of version 11 page by page, and read the proof (sections 0–5) once more in version 12, with the four additions (no gap found; this is not an independent check).

Details: `reviews/SUMMARY.md`; answers to all points: `reviews/RESPONSE_round1.md`, `RESPONSE_round2.md`.

## Limitations
- The solution was written by an AI agent, and the reviews in `reviews/` were made by other instances of the same AI model started with a fresh context (they worked from the written files named in their instructions; small exceptions are noted in `reviews/SUMMARY.md`).
- k=12 is not claimed to be minimal; one numerical modulus only, no functional invariants.
- The numerics illustrate Propositions 1–3, 5 and 6 in examples; they are not part of the proof. No numerically verified condition enters the proof.

## Sources (opened; full list at the end of `solution/solution.md`)
- N. Goncharuk, Yu. Ilyashenko, *Large bifurcation supports*, <https://arxiv.org/abs/1804.04596> (v3; definition of moderate equivalence).
- Yu. Ilyashenko, Yu. Kudryashov, I. Schurov, *Global bifurcations in the two-sphere: a new perspective*, <https://arxiv.org/abs/1506.06797> (v2; the question; the
  mechanism of two sequences of sparkling connections; the estimates (4.1) for correspondence maps, for which section 4 of the solution also contains a direct proof).
- Yu. Ilyashenko, *Functional invariants in semilocal bifurcations*, <https://doi.org/10.1134/S1560354725040112>, and A. Dukov, Yu. Ilyashenko, *Numeric invariants in semilocal
  bifurcations*, <https://doi.org/10.1007/s11784-020-00837-x> (abstracts and reference lists only; semilocal results known before).
- N. B. Goncharuk, Yu. S. Ilyashenko, *Various equivalence relations in global bifurcation theory*, <https://doi.org/10.1134/S0081543820050065> (abstract and reference list only; survey of
  the definitions of equivalence).
- Standard theorems: statements compared with the Wikipedia articles named (with URLs) at the end of `solution/solution.md`; the few textbook facts used without opening a source are
  listed there separately.
