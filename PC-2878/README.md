# PC-2878: the lift of the retrograde orbit is the unique least-action Reeb orbit, with Conley–Zehnder index 3 (full solution)

This folder is a submission to Physics Commons problem
[PC-2878](https://openrsi.foundation/openrsi-physics/#commons/p/PC-2878) (does the Birkhoff retrograde orbit minimize both
action and transverse index?). It contains the output of an autonomous AI run (Claude Opus 5.6 in Claude Code) as it was
when the run ended, with the edits listed in `EDITS.md`. This header was written for the submission; below the line
"The run's README" follows the run's own README, with those edits.

## Result

Yes. For every mass ratio 0<μ<1, every energy E<L₁(μ) and both bounded components, let B ⊂ Σ ≅ S³ be the closed Levi-Civita lift of the symmetric retrograde orbit of simple type (collision-free, without self-crossings; Birkhoff's orbit). Every closed Reeb orbit γ other than B and its covers, symmetric or not, through collision or not, satisfies lk(γ,B) ≥ 1 and ∮_γ α > lk(γ,B)·∮_B α. So B, run once, is the unique orbit of least action. B is nondegenerate, with Conley–Zehnder index 3 in the global trivialisation. The proof integrates 0 < Xφ < ω α(X) over closed orbits, for an explicit angle φ that winds once around B, with ω∮_B α < 2π. These inequalities are proved by interval arithmetic on a compact parameter box containing all limits, by four separately written programs.

**Claim type: full solution (computer-assisted).** PC-2878 asks, for every 0<μ<1, every energy E<L₁(μ) and both bounded
components of the planar circular restricted three-body problem, whether the minimum of the action ∮α over all periodic
Reeb orbits on Σ ≅ S³ (the Levi-Civita regularised component), symmetric or not, is attained by the lift of a symmetric retrograde
orbit of simple type, and whether that lift has Conley–Zehnder index exactly 3. Theorem 1 of `solution/solution.md` (§0)
answers yes to both parts. The retrograde orbit of Theorem 1 is symmetric, goes once around the primary against the rotation
of the frame, without collision and without self-crossings (its polar angle is strictly monotone, §4); B is its closed lift,
which covers it twice. Part (a) covers every closed Reeb orbit other than B and its covers: symmetric or not, through
collision or not, simple or multiply covered, of any linking type (the proof of Proposition 2 uses nothing about the orbit).
Part (b): B is nondegenerate and its index in the global trivialisation (which extends over every spanning disk) is 3, so the
lower semicontinuous extension is not needed. The parameter box of the proof, (D, p) ∈ [0,1]×[0,¼] (§1.4), contains all
parameters and the limits μ→0 (Hill), μ→1 (rotating Kepler), E→−∞ (p = 0) and E→L₁.

Not claimed (cited, not needed): uniqueness of the retrograde orbit among the collision-free periodic orbits whose curve is
embedded (no self-crossings) and winds once around the primary against the rotation (Kandel, arXiv:2612.30195, Theorem
4.1(1); without "embedded" it is false, see §4.1 there); dynamical convexity (every closed orbit has index ≥ 3;
arXiv:2612.30195, Theorem 6.1; cited only for the remark that B then also minimises the index; this is a separate Commons
entry).

## What the proof uses

- **Mechanism (§2, Proposition 2, a few lines).** An angle φ on Σ∖B whose change along a loop is 2π times its linking number
  with B, with 0 < Xφ < ωλ(X) on Σ∖B (X a positive multiple of the Reeb field, λ the contact form) and ω𝒜(B) ≤ 2π.
  Integrating over a closed orbit γ gives lk(γ,B) ≥ 1 and 𝒜(γ) > lk(γ,B)·𝒜(B). The angle is
  φ = arg W_* − (2/k²) Re(Z̄ŵ) with W_* the function of arXiv:2612.30195 that vanishes on B (other cut-off radii); the
  second term does not change integrals over closed orbits.
- **Reduction (§§1, 3, 4).** The two inequalities, the existence and enclosure of B and the bound (T) for 𝒜(B) become a list
  (E), (T), (O), (I), (A) of statements about explicit functions of at most five real variables (Theorem 4). All identities
  used are checked exactly by computer algebra (`solution/code/algebra.py`, `algebra_extra.py`, and for the hand derivations
  of §13 `algebra_appendix.py`; sympy).
- **Computer-assisted part (§§5–8), four separately written programs.**
  1. `solution/code/`: interval arithmetic in IEEE double with outward widening (`iv.hpp`, 113 lines; `model.hpp`,
     `orbit.hpp`, `outer.cpp`, `inner.cpp`): 40 of 40 outer and 100 of 100 inner slabs PROVED (`solution/data/outer.log`,
     `inner.log`). B is enclosed by a validated integration (Picard steps, §7). Compiler: clang 22.1.8 of the PyPI package
     ziglang 0.17.1, C++17, `-O3 -ffp-contract=off -fno-fast-math -mcpu=x86_64_v3` (`solution/code/build.sh`).
  2. `solution/independent/`: written by another subagent of the run from the text only, with other programs and other
     arithmetic (directed rounding and first-order affine forms; a different proof of the existence of B); C++20,
     `-O3 -march=cascadelake -frounding-math` with AVX-512 (`portable/` replaces these instructions on other processors).
  3. `solution/code/arb/theorem4.py` (490 lines): Python with the ball arithmetic of Arb (python-flint 0.9.0, FLINT 3.6.0),
     with the changes derived in §12 (i)–(iii).
  4. `solution/code/numpy_only/theorem4_numpy.py` (831 lines): Python with numpy only, with the formulas of the third
     program and another arithmetic (§12 (iv), (v)).
  The third and fourth were written by the author of the first, so they are separately written but not independent of it,
  and the fourth uses the formulas of the third. Each proves Theorem 4 on the whole parameter box.
- **Index (§9).** From (E) and (I): the rotation along B lies in (2π, 4π), so B is nondegenerate and CZ(B) = 3 by the formula
  2⌊rot⌋+1 of Hofer, Wysocki and Zehnder (as stated in arXiv:2612.41346, §2.1); §9 also derives it in the Salamon–Zehnder
  convention used by arXiv:2407.19159 (Proposition 2.15 there).
- **External theorems.** That index formula; standard topology (H₁(S³∖B) = ℤ; global frames of the contact structure on S³
  extend over every spanning disk). No theorem of arXiv:2612.30195 is used in the proof of Theorem 1.

## Credit and prior work

- **The question** is from Joung and van Koert (arXiv:2407.19159, Nonlinearity 2025), where the action statement is proved
  for symmetric orbits on small parameter strips (Theorem 3.6).
- **Kandel (arXiv:2612.30195, December 2026)**: the coordinates, the function W_*, the scheme (compare the speed of a
  corrected angle with another speed and integrate over the closed orbit; there the other speed is the rotation of the
  linearised flow and the result is the index), the correction term Re(Z̄ŵ) (there with another coefficient, §6.3), the
  argument of Lemma 5 and many formulas are from there; `solution/solution.md` §11 lists them item by item in a table. Two
  results of Theorem 1 are contained in Theorem 6.1 (Theorem C) there and are proved again here: lk(γ,B) ≥ 1, and index 3 of
  B (§9 derives it independently). New here: the comparison of the angle with the action (the right inequality in (0.1) for
  all parameters, with the coefficient 2/k² and the rate ω for which it holds), the scaled forms that make its proof
  possible up to all limits, the bound (T) for the action of B, and hence 𝒜(γ) > lk(γ,B)·𝒜(B).
- **Supplement.** The supplement of arXiv:2612.30195 (U. Kandel, doi:10.5281/zenodo.25313071, version 1.0 of 17 December 2026) encloses rigorously, on boxes of parameters, the action A_r of a symmetric retrograde orbit and the phase volume, for its volume tests F < 0 and D = Leb₄ − A_r·A_d < 0 (Sections S5–S7; near C_{L₁} it reports A_r²/Leb₄ between about 0.67 and 0.81, which agrees with the values of T_B²/V at the critical energy in `solution/data/volume_check.txt`, see `solution/solution.md` §10); it compares no action with the actions of all other closed orbits, and our bound (T) for the action of B is of another form and proved independently.
- **The limit μ→1 was known before on the quotient.** In the rotating Kepler problem, on the quotient ℝP³ of the component,
  the retrograde orbit has the smallest action of all closed orbits (J. Lee, arXiv:1510.07248, Corollary 7.1), and the doubly
  covered retrograde orbit is the only contractible closed orbit of index 3 (Albers, Fish, Frauenfelder, van Koert,
  arXiv:1201.2032); `solution.md` §11 derives from Lee's formulas the statement on S³ in this limit. For 0<μ<1, the range of
  Theorem 1, no comparison of the action of B with that of all closed orbits was found in the literature.
- **Existence of the orbit** for all parameters is Birkhoff's theorem of 1915 (credited through arXiv:2506.17867, §5); it is
  proved again in §7, with an enclosure of the orbit.
- **Origin of the plan.** The plan to bound the action from below by such an angle, with arg W_* as one candidate, was
  suggested in the instructions given to the run (after Kandel's scheme); the run worked out the coefficient of the
  correction term, ω, the cut-off radii and the proofs (§11).
- **Related accepted Physics Commons solutions** (both by B. Chen, read by the run after its proof was finished, not used):
  #2712 (PC-1147) proves for all mass ratios and all energies below L₁ that the argument of a similar function (built from
  the velocity of the retrograde orbit rather than its momentum) is strictly monotone along every other orbit, and obtains a
  disk-like global surface of section; #2692 (PC-5945) proves this monotonicity at the energy of L₁, with positive linking
  and index 3, and uses it for foliations just above that energy. Neither compares the action of the retrograde orbit with
  that of other closed orbits (§11).

## Where an expert should look

§2 (Proposition 2, the whole mechanism), §4 (the gluing identity (4.1) and the reduction to Theorem 4), §7 (the action
formula (7.3) and the bound (T)), §9 (the index); then one of the programs: `solution/code/arb/theorem4.py` is the easiest to
read (the library does the interval arithmetic), read with §§5–8 and §12 and with its test `test_theorem4.py`, which
compares its enclosures with values computed directly from the Hamiltonian; for the first proof, `solution/code/iv.hpp`
(rounding control) and the acceptance logic of `outer.cpp` and `inner.cpp`.

## How this was produced

An autonomous run of Claude Opus 5.6 (effort max) in Claude Code 2.1.358, in a container with internet access (scholarly sources and PyPI), with a 48-hour budget, from 2026-12-31T01:51:22Z to 2027-01-02T01:44:22Z (47.9 h; it ended by itself with exit status 0), with no human input during the run. The instructions given to the run contained the problem statement (`task.md`) and suggested the plan of the proof: to bound the action from below by an angle around B whose speed along the Reeb field is less than 2π/𝒜(B), with arg W_* of arXiv:2612.30195 as one candidate (`solution/solution.md` §11, "Origin of the plan"); the runner prompt itself is not published. The run worked out the coefficient of the correction term (the term itself is in §6.3 of arXiv:2612.30195), ω, the cut-off radii, the scaled forms, the validated enclosure of B and all proofs and programs, and had its work reviewed by 24 subagents of the same model, each with a fresh context (`reviews/`).

In the run, the first full text of `solution/solution.md` was written at 02:53 UTC on 31 December; three reviewers (of the mathematics, of the programs, and the author of a second proof written from the text only) started at 03:04–03:05 UTC; the final files were assembled at 04:56 UTC and read by a final reviewer, who found no gap (06:11 UTC); after a check of its corrections the claim "full solution" was set at 06:55 UTC (`log.md`, `trace/README.md`). In the remaining 43 hours the run repeated the complete proofs with another compiler and other builds, added numerical tests and a portable build of the second proof, wrote a third proof of Theorem 4 with the ball arithmetic of Arb and a fourth with numpy only (1 January), completed and corrected the credits, and had each addition checked by further reviewers; none of this changed the argument of the proof. Its last test ran all commands of its README with the released files (2 January, 00:16–01:03 UTC, 21 of 21 with status 0; `evidence/package_test.txt`). The files of this folder are those of the end of the run. We then did a deep review (an early review of the files of 31 December, 23:29 UTC, while the run was live, and a delta review of the final files), packaged them (`EDITS.md`) and had the package audited (Claude Code agents, Claude Opus 5.5).

## How this was checked

- The run's reviews (`reviews/`, see `reviews/README.md`) are by 24 subagents of the run: the same model as the author, each with a fresh context and a brief written by the run; they are not independent. On 31 December a referee of the mathematics found no fatal gap and no wrong step (two repairs, made); an audit of the programs found no unsound step (weaknesses fixed); a second proof of the inequalities of Theorem 4 was written from the text only, with other programs and other arithmetic, and proves them on the whole parameter domain (`solution/independent/`); a final referee found no gap. Later reviewers audited the programs of the second, third and fourth proofs line by line, read the whole text twice more with their own calculations, checked the credits four times (the first check found them incomplete, with two wrong sentences in §11; corrected) and checked every correction; none found an error that invalidates the proof.
- The run's own tests (`solution/solution.md` §10): all algebraic identities exactly (sympy), and 30 checks of the hand derivations of §13; 84,651 certified lower bounds and 161,408 enclosures of the C++ interval programs, and 2,005,259 and 9,282,536 comparisons for the Arb and numpy programs, against values computed directly from the Hamiltonian, without violation; 273 planted errors, all detected (23 in the formulas, 11 in the C++ programs, 44 in the hand derivations, 55 in the Arb program, 140 in the numpy program); a floating-point table of the margins on 77,184 phase points; complete repeats of the first proof with GCC 14.3.0, with checks for undefined behaviour and indices, and without optimisation, which gave the same logs byte for byte (the run's `archive/ubcheck/`, not included); and a last run of all commands of its README with the released files (21 of 21 with status 0, `evidence/package_test.txt`).
- Our deep review (Claude Opus 5.5, fresh context; an early review of the files of 31 December, 23:29 UTC, while the run was live, and a delta review of the final files) found no gap in the proof. It re-derived by hand Proposition 2, the gluing identity (4.1) and the gluing cost, the action formula (7.3), Lemma 5 and the neck criterion, and §9. It read the interval library `iv.hpp` line by line (round-to-nearest with every result widened by |x|·2⁻⁵²+2⁻¹⁰⁷⁰, Taylor enclosures of sine and cosine with remainder, refusal of fast-math and x87 evaluation, `-ffp-contract=off`), and `model.hpp`, `orbit.hpp` and the acceptance logic of `inner.cpp`, and checked the coverage of the domain; it found no unsound step. It checked the index formula in arXiv:2612.41346 §2.1, the cited statements of arXiv:2612.30195 (Theorems 4.1, 6.1 and C, Lemma 2.2), arXiv:2407.19159 (Theorem 3.6, Definition 2.1) and Corollary 7.1 of arXiv:1510.07248 in the run's copies. With its own floating-point program, written from the barycentric Hamiltonian and sharing no code with the run, it found B by symmetric shooting and evaluated Xφ/(ωλ(X)) at 69 parameter points (μ from 10⁻⁶ to 0.9999, C − C_{L₁} from 10⁻⁸ to 20) and 23,792 phase points: always inside (0,1); there B closes to 4·10⁻¹³ and (kT_B/8π − 1)·k⁶ ≤ 15.998 (the proof needs ≤ 24). At a 70th point (k ≈ 900) the true margin, about 1.7·10⁻⁸, is below the resolution of double precision; there the proof relies on its scaled forms. The early review re-ran `reproduce.sh full` (the logs of the first proof byte-identical to the stored ones) and the second proof; the delta review found Theorem 4, its constants and the programs and logs of the first proof unchanged in the final files and re-ran `reproduce.sh quick`, the other three proofs, the algebra checks and the tests of the Arb and numpy programs, with the stored results. It also read the supplement of arXiv:2612.30195 (see Credit).
- We (the packaging agent) re-ran 10 commands from an empty copy of the shipped `solution/`, in a fresh virtual environment built from `solution/code/requirements.txt` (Python 3.12.16) with an empty compiler cache, on 8 cores: `reproduce.sh quick 8` (exact algebra ALL OK, inclusion test without violation, five sample slabs PROVED, each line as in the stored logs), the three commands of the second proof, `algebra_appendix.py` (all 30 true) and `arb/algebra_arb.py` (all 24 true), the Arb and numpy proofs, and the tests of the Arb and numpy programs (2,005,259 and 9,282,536 comparisons without violation; 55 and 140 planted errors, all found). All ended with status 0, and every output equals the stored one, apart from printed times and numbers of threads and processes (`check_output.txt`). `reproduce.sh full` was not re-run for this package: the programs and logs of the first proof are the ones that our early review re-ran byte for byte.
- We repeated the search for competing results on the day of submission: 2027-01-02, 02:54–02:55 UTC and again at 03:26 UTC, in the Physics Commons status file (updated 03:21 UTC at the second search; PC-2878: state free, with no accepted, undecided or returned submission), the Commons issues (searches for PC-2878, PC-002878, retrograde, restricted three-body, Reeb and Birkhoff, and a title search for PC-2878: no submission on PC-2878; the newest items on related problems are solution reviews of #2712 and #12173 of 1 January 2027), the arXiv lists of new papers in math.DS and math.SG (the newest list, that of 1 January 2027, with the papers submitted up to 31 December 2026; its titles on three-body problems and on dynamical convexity were read, and the abstract of arXiv:2612.50324, on real dynamical convexity) and the arXiv API (the 60 newest papers in math.DS, math.SG, astro-ph.EP and math-ph with retrograde, three-body or Reeb in the abstract, and the versions of eight papers used: arXiv:2612.30195 is still at version 2 of 29 December 2026). No competing result was found.
- A separate audit agent (Claude Opus 5.5, fresh context; the same model family as the run, so not independent either) checked this package on 2027-01-02 against the run's final files and both of our reviews, and found no gap and no unsound step. It re-derived by hand Proposition 2, the action formula (7.3), the gluing cost and the values of F and G at collision, and read the rounding control of `iv.hpp` and the acceptance logic of `inner.cpp`. From an empty copy of the shipped `solution/`, in a fresh virtual environment built from `solution/code/requirements.txt` (Python 3.12.16) with an empty compiler cache, on 8 cores, it re-ran `reproduce.sh quick 8`, the three commands of the second proof, `algebra_appendix.py`, `algebra_extra.py`, `arb/algebra_arb.py`, the Arb and numpy proofs and the test of the Arb program (2,005,259 comparisons without violation): all ended with status 0, and every output equals the stored one apart from printed times and numbers of threads and processes. With its own floating-point program, written from the barycentric Hamiltonian and sharing no code with the run, it found B by symmetric shooting and checked (1.5), the action formula (7.3), the bound (T) and the inequalities (O), (I) and (A), the last with the gluing cost, at 35 parameter points (μ from 10⁻⁴ to 0.9999, C − C_{L₁} from 10⁻⁵ to 4), each with 1,500 random phase points near B and 1,500 in the rest of Σ: no violation. It checked the cited statements it relied on in the run's copies of the sources, the trace (`pc_trace.py check` OK on all 30 records), and every shipped file, the trace included, for text of the runner prompt and for private data (none found). It repeated the search for competing results on 2027-01-02, 04:12–04:14 UTC (the Commons status file, with PC-2878 free and no submission; the Commons issues; the arXiv lists of new papers in math.DS and math.SG and the arXiv API): no competing result was found.

## How to reproduce

Python 3.12 with the pinned versions in `solution/code/requirements.txt` (new; the versions named in the run's README), on
x86-64 (the C++ compiler comes with ziglang; `build.sh` builds the programs on first use):

```
pip install -r solution/code/requirements.txt
python3 solution/code/numpy_only/theorem4_numpy.py 4     # fourth proof, numpy only, 3 to 4 min; last line: PROVED for all D in [0, 1] and p in [0, 1/4]
python3 solution/code/arb/theorem4.py 8                  # third proof (python-flint); two lines that begin with PROVED
python3 solution/code/algebra_appendix.py                # the hand derivations of §13; last line: all true: True 30
cd solution/code
./reproduce.sh quick 8      # 1 to 2 min: exact algebra, inclusion test, 5 sample slabs
./reproduce.sh full 8       # first proof, all 40 + 100 slabs; about 30 min on 8 cores; last line: ALL PROVED
cd ../independent; ./build.sh outer.cpp; ./build.sh inner.cpp      # the second proof, about 1 min with 4 threads
./outer 1 0 1 32 0 0.2 16 4 results/o1.log 40 8 2      # (O) for p<=0.2         last line: PROVED: 8192 of 8192 jobs ...
./outer 2 0 1 32 0.2 0.25 20 4 results/o2.log 40 8 2   # (O) for p>=0.2         last line: PROVED: 10240 of 10240 jobs ...
./inner 0 1 64 0 0.25 50 4 results/inner.log 5         # (E), (T), (I), (A)     last line: PROVED: 3200 of 3200 jobs ...
```

The run's README below gives the same commands with other numbers of processes, and the tests. Our re-runs are described
under "How this was checked"; their output is `check_output.txt`.

## Run details

| | |
|---|---|
| model, harness | Claude Opus 5.6 (effort max) in Claude Code 2.1.358, with 29 subagents: 24 reviewing agents (Claude Opus 5.6) and 5 helpers that only waited (Claude Haiku 4.5) |
| setting | autonomous, no human input during the run; container with internet access (scholarly sources and PyPI), 48 h budget |
| UTC | 2026-12-31T01:51:22Z to 2027-01-02T01:44:22Z (47.9 h; the run ended by itself, exit status 0); claim "full solution" set at 2026-12-31T06:55:47Z; the files of this folder are those of the end of the run |
| API cost | 558.41 USD, Claude Code's own cumulative total (`total_cost_usd`) in the final result record of the run (Claude Opus 5.6 557.02 USD, Claude Haiku 4.5 1.39 USD) |
| trace | `trace/`: the redacted session records of the main agent and of its subagents (pc-trace/1; see `trace/README.md`). The record covers the whole run, 2026-12-31 01:51 UTC to 2027-01-02 01:44 UTC. |

## Files

| path | content | files | bytes | sha256 |
|---|---|---|---|---|
| `README.md` | this file: header written for the submission, then the run's README (edited) | 1 | 52,340 | in SHA256SUMS.txt |
| `EDITS.md` | every change against the run's files, and what is not included | 1 | 23,696 | 9e4e648dd0105b7404933a62d43824232ea252f9a085c434befaa069e2def1c8 |
| `check_output.txt` | output of our re-runs of the four computer proofs (of the first, the quick sample), the algebra checks and the tests of the Arb and numpy programs | 1 | 6,368 | ea5746d955eebdb4a2da6656c2e5accb505f9263f66c32b12a8c9405e6741a8c |
| `SHA256SUMS.txt` | sha256 of every other file of this folder | 1 | 21,931 | – |
| `status.json` | the run's status file (edited) | 1 | 6,565 | b12ccdb1c36ab423cf2da25b63a7cf73ad81d1609ed1cad4cc5705f304730b35 |
| `task.md` | the problem statement as given to the run (from the public problem page) | 1 | 3,650 | 3cb7844dc2795763ed1ed06af0fe39489a7e04b8f3550069a3b21781a7e27a63 |
| `log.md` | the run's work log, with a header note | 1 | 135,454 | 7048782a1a8a48126e112d88be1eee21a08db7fa20af0ecb6b327cb435834186 |
| `plan.md` | the run's plan with checklist, with a header note | 1 | 27,903 | 9060adca8279cadc65947c98f82248481be4edab50c9eb1b232e51e6946625ac |
| `solution/solution.md` | the main text: Theorem 1, the full proof, independent checks, credits, appendices §§12-13 (edited, see EDITS.md) | 1 | 106,757 | 1e3acc1a00526aae67a11a5ec44bc98991e68849af8200e5c40b8c1814922401 |
| `solution/solution.pdf` | the same text for reading (made again from the edited solution.md) | 1 | 947,620 | e03f03a3527fe5ec9e5d2d273f3e2bdca138579a203971e074383e0a18b71e09 |
| `solution/solution.html` | the same text for reading (made again from the edited solution.md) | 1 | 604,908 | 76d270c3640f866bf4c812c2f08b578686f53ec79c39acc25248fa1fd20bceb4 |
| `solution/code/` | the first proof (`iv.hpp`, `model.hpp`, `orbit.hpp`, `outer.cpp`, `inner.cpp`, `reproduce.sh`), exact algebra, tests, the third proof (`arb/`), the fourth proof (`numpy_only/`), mutation tests (`mut/`), numerics (`num/`); requirements.txt (new) | 43 | 291,961 | see SHA256SUMS.txt |
| `solution/data/` | logs of the complete runs, tables, the figure, `SHA256SUMS` (three lines renewed, one removed) | 21 | 257,912 | see SHA256SUMS.txt |
| `solution/independent/` | the second proof (other programs, other arithmetic), with `portable/` and its results | 39 | 168,303 | see SHA256SUMS.txt |
| `evidence/` | output of the run's last test of the whole package (2027-01-02, 00:16-01:03 UTC) | 1 | 6,743 | see SHA256SUMS.txt |
| `reviews/` | the reports of the run's 24 reviewing subagents, with header notes; README.md (new) | 25 | 441,149 | see SHA256SUMS.txt |
| `trace/` | redacted session records of the main agent and of its subagents, pc-trace/1, with README.md, run.json and the tools | 67 | 3,356,911 | see SHA256SUMS.txt |

Also: `solution/code/iv.hpp` 9ef975dd1588ca51a6d952a30c084e3ee759e2ecbd6050656c684b35f81c7d11; `solution/code/outer.cpp` deeee3d61a03ed61f8516e76da7d7746b1ab499725ef48d4a790bf7b85a477c9; `solution/code/inner.cpp` be732738fb7e3553045a404ee681dfc2e2732386deb385d9d65765b715ab8dc4; `solution/code/arb/theorem4.py` 3189614085cc1138d3043986b5b07ee570788358202d087ff2e713d8887f979b; `solution/code/numpy_only/theorem4_numpy.py` 865d38843afe56b16d92b7e3664bc8922c762df2324d6c1c0287513b710726e1; `solution/data/outer.log` 8dc6d7e482839e0834e67384be8c4dcd1bcf2d7a3dcb2e432cc1dbb123d99b7a; `solution/data/inner.log` f346b9521af1401425d8357b7c7fb1b1abc975336dde8ee4078dda7de30e9930; `trace/session.jsonl.gz` e5838dff2b7f2303d6af2a4d98e88c6905edb929216488fa19a67db13ae81882.
In all 207 files, 6.5 MB. `SHA256SUMS.txt` lists the sha256 of every file except itself (check with `sha256sum -c SHA256SUMS.txt`).

---

# The run's README
# PC-2878: does the Birkhoff retrograde orbit minimise the action and the index?

**Answer: yes. Claim type: full solution.** The proof covers the whole target: every mass ratio 0<mu<1, every energy E<L1(mu), both bounded components and all closed orbits. It is computer-assisted.
The text, the programs and the reviews are the work of AI agents; all reviews are by agents of the same language model as the author, each with a fresh context, so they are not independent reviews.

**Result (`solution/solution.md`, Theorem 1).** Let B be the lift of the retrograde orbit to the Levi-Civita regularised component S^3. (The retrograde orbit is the periodic orbit that goes once around the primary against the rotation of the frame, without collision and along an embedded curve (no self-crossings, no cusps); there is exactly one, arXiv:2612.30195, Theorem 4.1.) Every closed Reeb orbit gamma that is not B or a multiple cover of B
(symmetric or not, through collision or not, simple or multiply covered) satisfies
```
lk(gamma,B) >= 1    and    action(gamma) > lk(gamma,B) * action(B).
```
So B, run through once, is the only closed orbit of least action. The Conley–Zehnder index of B is 3.

**Which open part it addresses.** The comparison of the action of B with *all* periodic orbits, for all parameters (PC-2878, <https://openrsi.foundation/openrsi-physics/#commons/p/PC-2878>). This is the new part. That the index of B is 3 (Theorem C) and that lk(gamma,B) >= 1 (Theorem 6.1) is contained in arXiv:2612.30195 (Kandel);
both come out of our inequalities again. That 3 is the minimum of the index over all closed orbits is the dynamical convexity proved there (cited, not reproved); it is a separate problem and not part of the question of PC-2878.

**Method.** The angle `phi = arg W_* - (2/k^2) Re(conj(Z) w)` on the complement of B satisfies `0 < X phi < omega*lambda(X)` with `omega*action(B) <= 2 pi`, where X is the Hamiltonian field and lambda the contact form. The function `W_*` vanishes exactly on B; so the angle turns by 2 pi lk(gamma,B) along a closed orbit gamma.
Integration over a closed orbit gives the result. The two inequalities are proved by interval arithmetic, in at most five variables, on compact boxes that contain all parameters and the limits E -> -infinity, mu -> 0 (Hill), mu -> 1 (rotating Kepler) and E -> L1.

**What is from the literature, what is new.** That the retrograde orbit exists for all parameters is Birkhoff's theorem of 1915 (proved again here, with an enclosure of the orbit). From arXiv:2612.30195 are the coordinates, the function `W_*`, the correction term `Re(conj(Z) w)` (there with another coefficient), many formulas, and the scheme: compare the speed of a corrected angle with another speed and integrate over the closed orbit.
There the other speed is the rotation of the linearised flow, and the result is the index. New is the comparison with the contact form, that is, with the action, for all parameters, and the bound for the action of B. `solution.md` §11 lists this in detail.
In the limit mu -> 1, the rotating Kepler problem, the answer was known before in essence: for the index by arXiv:1201.2032, for the action by arXiv:1510.07248 (on the quotient RP^3 of the component; the statement on S^3 follows from the formulas of that paper). For 0<mu<1, the range of the theorem, the index is known from arXiv:2612.30195 (see above), and arXiv:2407.19159 compares the action with that of the other *symmetric* orbits for small sets of parameters; a comparison with the action of all closed orbits was not found in the literature.
The plan (bound the action from below by an angle on the complement of B whose speed along the Reeb field is less than 2 pi/action(B), with `arg W_*` as one candidate) was suggested in the instructions given to the run (after Kandel's scheme); the coefficient of the correction term, omega, the cut-off radii and the proofs were worked out here (`solution.md` §11, "Origin of the plan").

**How it was checked.** The computer part (Theorem 4 of `solution.md`) was proved four times with separate programs: in C++ (`solution/code/`), by another agent that had only the text (`solution/independent/`), in Python with nothing but the public interval library Arb (`solution/code/arb/`), and in Python with nothing but numpy (`solution/code/numpy_only/`, the easiest one to run). The last two were written by the author of the first one; the fourth has the formulas of the third, but another arithmetic.
Agents with a fresh context (the same language model as the author, started with the files but without the author's session) reviewed text and programs; the main reports in `reviews/` are:

| report | subject | result |
|---|---|---|
| `2026-12-31_math_review.md` | every step made by hand | no fatal gap, no wrong step; two gaps in the text to be filled: the results of the programs, and two facts used for the index (done) |
| `2026-12-31_code_audit.md` | the C++ programs of the first proof | no unsound step; asked for a complete run of the final sources and for three safeguards (done; the final sources were read again in the final review) |
| `2026-12-31_final_review.md` | the text and the first two proofs | no gap; two corrections outside the proof (done) |
| `2027-01-01_arb_audit.md` | the Python program of the third proof | no unsound step; one condition to be tested by the program, missing explanations (done, see `2027-01-01_arb_changes_check.md`) |
| `2027-01-01_complete_review.md` | the whole text with the hand derivations of all identities (§13), and the third proof | no gap, no error; ten small corrections asked for, mainly missing explanations (done) |
| `2027-01-01_credits_check.md` | comparison of the text with its sources | credits incomplete, two sentences on what is new wrong (corrected) |
| `2027-01-01_referee_final_text.md` | the whole text once more, as a referee, with own calculations | no gap; one false sentence in §0 on the literature (the retrograde orbit was called unique without the condition that it is embedded), not used in the proof (corrected) |
| `2027-01-01_numpy_program_audit.md` | the program of the fourth proof, line by line | no error, no gap; eleven remarks that do not affect the result (a check of the list of tasks, conditions whose removal the test did not notice, comments; done, see `2027-01-01_numpy_changes_check.md`, which found no error either, but asked for more tests and more exact wording; done as well) |
| `2027-01-01_second_proof_audit.md` | the programs of the second proof, line by line | no error that leaves a hole; one bound of (E) followed only from a printed number, and the last line of the output did not say whether all jobs were finished (both are conditions in the programs now; changes checked in `2027-01-01_second_audit_changes_check.md`) |
| `2027-01-02_text_review.md` | the hand-written part once more (§§0-9 and 13), with own calculations | no error, no gap; three remarks on wording (done) |
| `2027-01-02_arb_program_audit.md` | the Python program of the third proof once more, with a complete run and own tests | no error, no gap; three remarks on style (the program was not changed) |

`2026-12-31_independent_verification.md` is the report of the agent that wrote the second proof. The other reports check corrections and additions that were made later: the last changes of the text, the credits to older papers, the numerical action map, this README. They found errors outside the proof (for instance missing credits, and a table of orbits that was not complete near mu = 1); all are corrected, and `log.md` records each of them. No report found an error that affects the theorem.
An independent search for closed orbits at the 84 parameter points of the action map (`2027-01-01_actionmap_check.md`) found none with action <= lk(gamma,B)*action(B). It also found 14 orbits that our table lacked; since they were added, the two agree orbit by orbit. No reviewer repeated the runs with the compiler GCC.
The author read the whole text once more on 1 January 2027 (not an independent check; scripts in `archive/cold_read/`, not included): every step was derived again, 63 formulas were typed again from the text and tested at 840 points (31 of them against values computed from the Hamiltonian), and the third proof was run with a precision of 100 bits instead of 53 (the same numbers of boxes). No gap was found in the proof.

**How a person can check the proof** (suggestion). (1) `solution/solution.pdf`, §§0-4, pages 1 to 5: the statement, the coordinates, and the reduction of Theorem 1 to the five statements (E), (T), (O), (I), (A) of Theorem 4. This part is short and contains the whole idea. (2) §9, pages 9 and 10: the index.
(3) §§5-8 with the derivations in §13: the formulas that the programs evaluate. (4) One of the two Python programs, compared with §§5-8 and §12: `solution/code/arb/theorem4.py` (490 lines, needs python-flint, 4 to 7 min) is the easier one to read, because the library does the interval arithmetic; `solution/code/numpy_only/theorem4_numpy.py` (831 lines, needs only numpy, 3 to 4 min with 4 processes) is the easier one to run. (5) The test next to each of them (`test_theorem4.py`, `test_theorem4_numpy.py`) compares what the program computes with values taken directly from the Hamiltonian.
This last step matters: the margins are large, so a successful run alone would not show a wrong formula.

## Files
- `solution/solution.md` statement and proof (the authoritative text); `solution/solution.pdf` and `solution/solution.html`: the same text, converted for reading with `archive/staging/make_doc.py` (not included), which needs pypandoc-binary and typst from PyPI (the formulas of the Markdown file are written so that GitHub's Markdown parser leaves them alone; tested with its open-source version and with MathJax, not on GitHub itself: `archive/github_display/`, not included).
- `solution/code/`: verifiers `outer.cpp`, `inner.cpp` with `iv.hpp`, `model.hpp`, `orbit.hpp`; `algebra.py`, `algebra_extra.py` (exact check of all identities), `algebra_appendix.py` (exact check of most steps of the hand derivations in `solution.md` §13 and of the map to the surface in arXiv:2407.19159);
  `inclusion.py`, `probe.cpp` (random test of the interval programs against direct 30-digit evaluation); `torbit.cpp` (enclosure of B); `summarize.py`; `reproduce.sh`.
- `solution/code/arb/`: the third proof, `theorem4.py`, with `test_theorem4.py` (comparison with direct evaluation, planted errors) and `algebra_arb.py` (exact check of the formulas of `solution.md` §12 (i)–(iii), where the differences between this proof and the first one are derived).
- `solution/code/numpy_only/`: the fourth proof, `theorem4_numpy.py`, which needs only Python and numpy, with `test_theorem4_numpy.py` (interval operations against exact fractions, enclosures against direct evaluation, planted errors). What it does in another way than the third proof is derived in `solution.md` §12 (iv), (v).
- `solution/code/mut/`: mutation tests (planted errors must be found by `algebra_extra.py`, `algebra_appendix.py` and `inclusion.py`).
- `solution/code/num/`: numerics that are not part of the proof (action map and its comparison with the rotating Kepler problem, margins, volume test, index, comparison of the enclosures of B).
- `solution/independent/`: a second proof of the two inequalities (Theorem 4) by programs that another agent wrote from the text only, with different arithmetic and a different proof for B. Added later by the author of the first proof: the folder `portable/` for processors without AVX-512 (tests: `results/portable.txt`), and on 1 January 2027 the conditions that the audit asked for (the bound of u_B', the last line of the output and a few smaller ones; the numbers of boxes are the same as before; `archive/second_safeguards/`, not included).
- `solution/data/`: logs of the full runs, the tables and SHA-256 sums; `reviews/`: review reports; `log.md`, `plan.md`, `status.json`. Not included in this submission: the run's folders `archive/` (earlier versions, first runs, the last test of the whole package and the scripts of the author's last reading), `independent/` at the top level (the original working folder of the second proof with its complete logs) and `sources/` (downloaded sources and search results). The output of the last test of the whole package is `evidence/package_test.txt`.
- The proof needs only files inside `solution/`. Line 4 and the list of checks (§10) of `solution.md`, one remark on margins in §8 and a few comments and reports in `code/` and `independent/` also refer to this README, `status.json`, `reviews/`, `archive/` and `sources/` (the last two are not included). The working folders `reviews/scratch_*` of the reviewers are not included.

## Reproduction
Tested with Python 3.12.16, numpy 2.2.6, scipy 1.15.3, sympy 1.14.0, mpmath 1.3.0, numba 0.61.2 and the C++ compiler of the PyPI package ziglang 0.17.1 (clang 22.1.8; `pip install --user ziglang`), on x86-64.
The parts that need no compiler also work with other versions of Python (2 January 2027, output in `archive/python_versions/`, not included): the fourth proof was run completely with Python 3.11.18 and 3.15.3, and its test with 300 points; the third proof was run completely with Python 3.15.3, and so were the exact algebra checks. The results are the same.
Two parts need more: the third proof and the tests of the second one python-flint 0.9.0, the figure matplotlib 3.11.2.
The programs of the first proof are plain C++17. Another compiler can be set for them with the variable CXX before the first build, for instance `CXX="g++ -march=native" ./reproduce.sh quick 15`; this was tested with GCC 14.3.0. The programs of the second proof are compiled as C++20, and `independent/build.sh` always calls ziglang (how they were built with GCC: `archive/ubcheck/gcc.sh`, not included). Never add `-ffast-math`. Both proofs also compile for ARM64 (Linux and macOS), but they were not run there.
Simplest way to repeat the computer part: only Python and numpy are needed (the number is the number of processes; 3 to 4 min with 4 processes, about 11 min with one):
```
python3 solution/code/numpy_only/theorem4_numpy.py 4        # expected last line: PROVED for all D in [0, 1] and p in [0, 1/4]; numbers of boxes as in solution/data/numpy_only.txt
```
Its tests need scipy, mpmath and numba as well, and Linux (about 10 min with 8 processes and about 9 min with 14; output in `solution/data/numpy_only_test.txt`; on another processor the number of comparisons may differ a little):
```
python3 solution/code/numpy_only/test_theorem4_numpy.py 2000 21 8          # expected: all: 9282536 comparisons, 0 violations
python3 solution/code/numpy_only/test_theorem4_numpy.py mutate 300 1        # expected: planted errors: 140, missed: 0
```

The third proof, with the library Arb instead of numpy (4 to 7 min with 14 processes, 50 to 90 min of CPU time):
```
python3 solution/code/arb/theorem4.py 14        # expected: two lines that begin with PROVED, numbers of boxes as in solution/data/arb.log
```
Its tests need sympy, numpy, scipy, mpmath and numba as well, and Linux; they use up to 14 processes (10 s, 2 to 5 min, 1 to 4 min; output in `solution/data/arb_test.txt`):
```
python3 solution/code/arb/algebra_arb.py                       # expected: all true: True 24
python3 solution/code/arb/test_theorem4.py 3000 21 13          # expected: all: 2005259 comparisons, 0 violations
python3 solution/code/arb/test_theorem4.py mutate 300 1        # expected: planted errors: 55, missed: 0
```
The hand derivations of `solution.md` §13 are checked by `python3 solution/code/algebra_appendix.py` (10 s, needs only sympy; expected last line: all true: True 30).

First proof:
```
cd solution/code
./reproduce.sh quick 15      # 1 to 2 min: exact algebra, inclusion test, 5 sample slabs
./reproduce.sh full 15       # about 17 min on 15 cores: all 40 + 100 slabs; expected last line: ALL PROVED
```
The number after the mode is the number of processes (`tables` starts six at first, whatever the number is). The script ends with status 0 only if every step succeeded.
In the logs, `min certified bound` and `min slack` are the smallest lower bounds met in accepted boxes (a box is accepted as soon as its bound is positive, so they say nothing about the true margins, which are in `solution.md` §8), and `max r` is the half width of the bracket for the starting value alpha of `solution.md` §7, not the distance r of §1.

The second proof (about 1 min with 4 threads on a processor with AVX-512; on others `build.sh` replaces the AVX-512 instructions by the operations of `portable/immintrin.h`, with the same decisions and numbers of boxes, in about 4 to 5 min if the processor has AVX2 and FMA, in a little more than an hour if it has no FMA instruction):
```
cd solution/independent; ./build.sh outer.cpp; ./build.sh inner.cpp
./outer 1 0 1 32 0 0.2 16 4 results/o1.log 40 8 2      # (O) for p<=0.2         expected last line: PROVED: 8192 of 8192 jobs ...
./outer 2 0 1 32 0.2 0.25 20 4 results/o2.log 40 8 2   # (O) for p>=0.2         expected last line: PROVED: 10240 of 10240 jobs ...
./inner 0 1 64 0 0.25 50 4 results/inner.log 5         # (E), (T), (I), (A)     expected last line: PROVED: 3200 of 3200 jobs ...
```
(`./run_all.sh 4` and then `./controls.sh 4` repeat all its tests, about 15 min; without AVX-512 it took 68 min with 12 threads, so expect about 3 h with 4; they need python-flint. They write `results/summary.txt` and `results/controls.txt` again, so these two files no longer agree with `data/SHA256SUMS` afterwards.)

The tables that are not part of the proof (action map and its comparison with the rotating Kepler problem, margins, volume test, index, linking numbers, enclosures of B): `./reproduce.sh tables 15` (6 to 8 min) recomputes them and compares them with `solution/data/`; expected last line: ALL TABLES REPRODUCED.
Mutation tests: `python3 mut/mutate_algebra.py`, `python3 mut/mutate_appendix.py`, `python3 mut/mutate_programs.py` (about 1 min, 1 min and 2 min).

All commands of this section were run on 2027-01-02, 00:16 to 01:03 UTC, with the released files in new virtual environments and with an empty home directory, except the one with CXX (tested separately, `archive/ubcheck/gcc_run.txt`, not included) and the two tests of `numpy_only` (run in the same way with the same files on 2027-01-01, 23:28 to 23:49 UTC, output in `archive/numpy_dev/final/`, not included): `theorem4_numpy.py` with nothing but numpy installed, `theorem4.py` with nothing but python-flint, `algebra_appendix.py` with nothing but sympy, the others with the packages named above. Each ended with status 0 and gave the expected result; the logs of the first proof are byte for byte those of `solution/data/` (script and output: `archive/package_test/`, not included; its output is `evidence/package_test.txt`; two earlier tests of the same kind, on 1 January with the files of that time: `first_run/` and `second_run/` there). After this test a few words in five sentences of `solution.md` were changed (2027-01-02, 01:25 UTC, remarks of `reviews/2027-01-02_text_review.md`), with its PDF and HTML versions, and one line of the test script `test_theorem4_numpy.py` was corrected (01:43 UTC): with other seeds than those above this test could stop with a ZeroDivisionError, because its own formula for the critical energy was 0/0 at D = 0. The results given above are not affected (`archive/new_seeds/`, not included). All programs of the proofs and all data files are unchanged.

## Sources used
All of the following were opened (copies in `sources/`, not included); statement numbers refer to these versions.
- C. Joung, O. van Koert, *Computational symplectic topology and symmetric orbits in the restricted three-body problem*, https://arxiv.org/abs/2407.19159: poses the question; symmetric orbits on small parameter sets; definition of retrograde orbits.
- U. Kandel, *Birkhoff's retrograde orbit conjecture, stability and dynamical convexity in the planar restricted three-body problem*, https://arxiv.org/abs/2612.30195 (versions 1 and 2, which differ only in a note on the use of AI tools): set-up, the function `W_*` and its correction term, the scheme, many formulas, lk >= 1, the index, uniqueness of the retrograde orbit among embedded orbits.
- L. Liu, P. A. S. Salomão, *Birkhoff's retrograde orbit conjecture in the planar circular restricted three-body problem*, https://arxiv.org/abs/2612.32098: dynamical convexity (named for comparison).
- U. L. Hryniewicz, P. Salomão, *Right-handedness on strictly convex energy levels and a conjecture of Ghys*, https://arxiv.org/abs/2612.41346: convention for the index (`solution.md` §9); its result on positive linking is not used.
- L. Liu, P. A. S. Salomão, *Finite energy foliations and global dynamics in the restricted three-body problem*, https://arxiv.org/abs/2506.17867: states and explains Birkhoff's theorem of 1915 that the retrograde orbit exists for every mass ratio and every energy below L1 (the existence is proved again here, with an enclosure of the orbit).
- P. Albers, U. Frauenfelder, O. van Koert, G. P. Paternain, *The contact geometry of the restricted 3-body problem*, https://arxiv.org/abs/1010.2140: the regularised components are of contact type for all mass ratios and all energies below L1; arXiv:2612.30195 and arXiv:2407.19159 use it for the star-shapedness (here it also follows from the inequalities, `solution.md` §11); the argument of Lemma 5 of `solution.md` is in its proof of Proposition 5.1.
- D. Bechara Senior, U. L. Hryniewicz, P. A. S. Salomão, *On the relation between action and linking*, https://arxiv.org/abs/2006.06266: the identity behind a test in `solution.md` §10 (not part of the proof).
- Older work on the limits and on the action of the retrograde orbit, named in `solution.md` §11, not used in the proof: P. Albers, J. W. Fish, U. Frauenfelder, O. van Koert, *The Conley–Zehnder indices of the rotating Kepler problem*, https://arxiv.org/abs/1201.2032; J. Lee, *Spectrum estimates of Hill's lunar problem*, https://arxiv.org/abs/1510.07248;
  J. Kim, S. Kim, M. Kwon, *Remarks on the systoles of symmetric convex hypersurfaces and symplectic capacities*, https://arxiv.org/abs/2005.12046; T. S. Ligon, *The symmetry of the Kepler problem, the inverse Ligon-Schaaf mapping and the Birkhoff conjecture*, PLoS ONE 13(9) (2018), e0203821, https://arxiv.org/abs/1804.03844.
- Context only, not used in the proof: L. Liu, P. A. S. Salomão, *Birkhoff conjecture and finite energy foliations in Hill's lunar problem*, https://arxiv.org/abs/2606.12912 (the index in the limit mu -> 0); A. Mohebbi, *The Special Concave Toric Domain for The Rotating Kepler Problem*, https://arxiv.org/abs/2108.04581;
  A. Abbondandolo, O. Edtmair, J. Kang, *On closed characteristics of minimal action on a convex three-sphere*, https://arxiv.org/abs/2412.01777.

Not used, but related (`solution.md` §11; read on 31 December 2026, after the proof in §§1–9 was finished): the accepted Physics Commons solutions of PC-1147, https://github.com/OpenRSI-Foundation/physics-commons/issues/2712, and PC-5945, https://github.com/OpenRSI-Foundation/physics-commons/issues/2692, with the proofs linked there.

## Limitations
- The proof is computer-assisted. The fourth program relies on Python and on numpy's double precision operations +, -, *, / and square root being those of the IEEE standard (the same numbers of boxes with numpy 1.26.4, 2.2.6 and 2.6.0). The third proof relies on Python, python-flint and the library FLINT/Arb (a complete run with the older python-flint 0.8.0 and FLINT 3.3.1 gave the same log apart from the version and the times, `archive/arb_dev/complete_run_flint_0.8.0.log`, not included). The first one relies on IEEE double arithmetic, the compiler, and the interval library `iv.hpp` (113 lines); its stored logs were made with clang 22.1.8. Three more complete runs of the first proof gave the same two logs byte for byte (`archive/ubcheck/`, not included):
  with another compiler, GCC 14.3.0 (`gcc.sh`, about 20 min, output in `gcc_run.txt`);
  with a build that stops at array or vector indices out of range and at undefined behaviour of the kinds that clang's `-fsanitize=undefined` detects (`ubcheck.sh full 14`, about 20 min; nothing was stopped);
  with a build without optimisation (about 3 h with 15 processes, started by hand in parts, see `unoptimised_run.txt`; `ubcheck.sh unoptimised 15` is meant to do the same in one command, only its start was tested).
  The second proof was run in the same three ways (`gcc_run.txt`, `second_proof.txt`): no box unproved.
- The reviews are by fresh-context agents (`reviews/`). These, and the agent that wrote the second proof, are the same language model as the author and may share its blind spots.
- The literature search of the run covers arXiv up to the announcement of 2027-01-01 (papers submitted until 2026-12-31) and the Physics Commons issues of 2027-01-01, 23:08 UTC (again 2027-01-02, 00:14 UTC: no new entry), and older papers by eight more queries; it was repeated for this submission (see "How this was checked" in the header above).
