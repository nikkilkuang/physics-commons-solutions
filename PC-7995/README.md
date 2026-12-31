# PC-7995: small collisionless shells around a Schwarzschild black hole persist for all time (full solution)

This folder is a submission to Physics Commons problem
[PC-7995](https://openrsi.foundation/openrsi-physics/#commons/p/PC-7995) (nonlinear persistence of collisionless shells
outside Schwarzschild black holes). It contains the output of an autonomous AI run (Claude Opus 5.6 in Claude Code), with
the edits listed in `EDITS.md`. This header was written for the submission; below the line "The run's README" follows the
run's own README, with those edits.

## Result

Alternative (A) holds. Let f^δ be a Günther–Rein–Straub shell (any profile with (Φ1), (Φ3)) of mass M^δ ≤ η₀/2 around a Schwarzschild black hole of mass M, where η₀ = M·min{1/100, b_*/8, g/56} with explicit constants g, b_* (η₀/2 ≈ 4·10⁻⁵M in an example, possibly below GRS's non-explicit δ₀). For spherically symmetric data on a Schwarzschild-time slice with |M′−M| ≤ η₀/4 and energy-weighted L¹ distance ∬⟨v⟩|f̊−f^δ| ≤ (g/16)M^δ, the solution is global, the matter mass in [11M/4, R_*] stays ≥ 0.8ζ₀M^δ for all t ≥ 0, and ≥ 0.9ζ₀N^δ particles (N^δ: the shell's particle number) never enter r ≤ 5M/2. Additions: Lyapunov stability for strictly increasing Lipschitz profiles (non-explicit constants); smooth data on other slices from a time t₁ on (an extension, via adapted Dafermos–Rendall results).

**Claim type: full solution** (alternative (A) of the problem, persistence), for shells of sufficiently small mass, the
regime that the problem names ("small mass compared with the black hole"). The exact statements are Theorem A and
Corollary 1.2 in section 1.4 of `solution/solution.md`:

- **Data.** Spherically symmetric data on a slice t = 0 of Schwarzschild (polar-areal) time, as in Günther–Rein–Straub
  (arXiv:2204.10620, "GRS"): a black hole mass M′ > 0 and a distribution f̊ in the class 𝒜(M′) of section 1.1 (compact
  support in r > 2M′, no trapped sphere, f̊(·,·,L) bounded and Lipschitz in (r,w) with constants that are integrable in L;
  all C¹_c data are in it). In this gauge the constraints are solved exactly, so every constraint-satisfying perturbation
  of matter and metric on such a slice is a pair (M′, f̊).
- **Shell.** Any profile Φ with GRS's conditions (Φ1), (Φ3), and shell mass M^δ ≤ η₀/2 with
  η₀ = M·min{1/100, b_*/8, g/56}; g, b_*, R_*, ζ₀ are explicit functions of L₀/M² and E⁰ (section 1.3–1.4). The bound never
  exceeds gM/112 < 5.2·10⁻⁴M; in the example of section 8 (L₀ = 15M², E⁰ = 0.98) it is 4.0·10⁻⁵M, i.e. δ ≤ 1.18·10⁻⁶.
  GRS prove linear stability for δ ≤ δ₀ with δ₀ not explicit; the explicit bound may be smaller, and nothing is proved for
  shells in between.
- **Perturbation.** |M′ − M| ≤ η₀/4 and ∬⟨v⟩|f̊ − f^δ| dx dv ≤ (g/16)M^δ (the energy-weighted L¹ norm, which also bounds
  the change of the mass function). No bound on the support, the momenta or the sup norm of the perturbation is needed.
- **Conclusion.** The solution exists for all t ≥ 0 (Schwarzschild time normalised at infinity; for r ≥ 5M/2 this means
  all proper time of static observers); the matter mass in I_* = [11M/4, R_*] is at least 0.8ζ₀M^δ for every t ≥ 0; and a
  set of particles of total number at least ζ₀N_g never enters r ≤ 5M/2 and is in I_* at arbitrarily late times. Linear
  stability and monotonicity of Φ are not used.

**Additions (not part of the answer).**

- **Theorem B and Corollary 1.3** (section 6): if Φ is in addition Lipschitz and strictly increasing on [0, α_*] (this
  contains GRS's linearly stable family) and δ ≤ δ₁, Lyapunov stability in the energy-weighted L¹ norm: for perturbations
  of size 𝔭 ≤ c₁′δ the distance to the shell stays ≤ C(√(δ𝔭) + 𝔭) for all t ≥ 0, and the matter mass in the shell
  interval J stays ≥ M^δ/2. The constants δ₁, c₁′ and C are not computed. No decay or convergence is claimed.
- **Theorem C and Corollary 7.7** (section 7): smooth data close to those of a shell on the other spherically symmetric,
  asymptotically flat Cauchy surfaces, with the same bounds from a time t₁ on, which depends on the slice and on how far out
  the matter reaches. This is an extension: it uses the proof, not the statement, of Theorem 1 of Dafermos–Rendall
  (gr-qc/0411075), applied in a rectangle without their global hypothesis on the slice, and for Corollary 7.7 their
  Proposition 2 (local existence for characteristic data, whose proof is only sketched there) with modified constants. Our
  deep review did not check these adaptations to the depth of the critical path.

**Not claimed** (section 10 of `solution/solution.md`): shells with M^δ above the explicit bound; anything without spherical
symmetry; decay, phase mixing, convergence to a stationary state or the final black hole mass; values of the constants of
Theorem B. The numerical runs of section 8 illustrate the lemmas, mostly for shells and perturbations much larger than the
theorems allow (the run `small` is inside the range of Corollary 1.2); no proof uses them.

## What the proofs use

- Theorem A and Corollary 1.2 need sections 1, 2, 3.1–3.3, formula (3.7), 4 and 5 of `solution/solution.md`, and the first
  estimate of Lemma 6.1 (M^δ ≤ Cδ, from GRS (2.13), (2.3), (2.15), (2.16)), which shows that small δ means small shell mass.
- Cited, not re-proved: the construction of the shells (GRS section 2.2 and Proposition 2.3; Appendix A of
  `solution/solution.md` copies it with the equation numbers), and the global existence theorem for the exterior problem
  with C¹ data of Rein–Rendall–Schaeffer (gr-qc/9306020, section 3), used in Proposition 2.1. Section 2 extends it to the
  class 𝒜(M′).
- Theorem C and Corollary 7.7 use in addition Dafermos–Rendall as described above, the equations (7.1)–(7.2) as in
  Dafermos–Rendall and Dafermos (gr-qc/0403032), and textbook facts (Birkhoff's theorem, the maximal globally hyperbolic
  development).
- No step of a proof depends on numerics. The only numbers in the proofs are elementary integrals that fix the constants of
  Lemma 4.4 (sum 11.6 ≤ 12) and the constants of the example.

## Credit and prior work

- GRS (arXiv:2204.10620) construct the shells and prove their linear stability for small δ (Theorems 1.2 and 7.1); after
  Theorem 1.2 they say that this "suggests" that solutions which start close to Schwarzschild but do not converge to a new
  vacuum Schwarzschild spacetime are not pathological. Corollaries 1.2 and 1.3 prove this at the nonlinear level in
  spherical symmetry, without linear stability.
- Eo (arXiv:2609.13394, Theorem 1.4) proves nonlinear phase mixing near Schwarzschild for matter on bounded geodesics up to
  T_f = ε⁻¹(log 1/ε)⁻² and gives no information after T_f. The result here holds for all times and says nothing about
  mixing. Rein's review (arXiv:2305.02098, section 8) calls nonlinear stability for Einstein–Vlasov open and expects that
  "new types of barrier conditions which are respected by time-dependent solutions are needed"; Lemmas 4.1 and 4.4 are
  such a barrier condition in the presence of a black hole.
- The energy–Casimir functional of Theorem B is also the tool of #2442 (PC-2442, another contributor: nonlinear stability
  of regular isotropic Einstein–Vlasov stars at small central redshift, without horizon), credited in section 9; the
  Vlasov–Poisson analogue with a central point mass is Schulze (arXiv:0803.1775, Theorem 6.1), where the barrier is
  infinitely high. New here are the black hole, the horizon flux and the barrier as a one-way membrane with its counting.
- Replacing matter terms along a characteristic by integrals over the region outside it is an idea of Andréasson
  (arXiv:1006.2248, section 4); #2442 and #2362 use it for regular stars. The exact exchange identity of Lemma 4.3 (for the
  rapidity and the local energy at once), the bound 12η/M and their use in the counting of section 5 are new as far as the
  searches below show. The form of Lemma 4.3 was proposed by one of the run's referee subagents
  (`reviews/review1_theoremA.md`) and then derived again and checked by the run.
- #11133 (PC-7996, another contributor) proves an isolated positive eigenvalue for small shells; it is linear and not used.
- There is no earlier submission on PC-7995 (open and closed issues searched on 2026-12-31). The novelty searches: the run's
  (citing papers of 2204.10620 and 2609.13394 in INSPIRE and Semantic Scholar; arXiv searches on 2026-12-31 up to 19:37 UTC)
  and our deep review's (arXiv searches, the citers of 2204.10620 listed by OpenAlex and Semantic Scholar, judged from their
  metadata, GitHub, the Physics Commons issues). Section 9 of `solution/solution.md` compares with the closest works one by one.

## Where an expert should look

The answer rests on five short computations, named in the run's README: (1) Lemma 4.1, a particle with L in the range of
the shell that is at rest inside its barrier is accelerated inward, also in the time-dependent metric; (2) the pair formula
(3.5) for the change of the local energy; (3) the time derivatives (4.8) and the exchange identity (4.6), (4.7); (4) the
integrals in the proof of Lemma 4.4, which bound the change of ln ε during the fall by 12η/M; (5) the count (5.1), (5.2).
Also Lemma 4.2 (the outflow through r ≤ 3M′ is at most the initial energy of the outgoing matter inside), and for Theorem B
the coercivity Lemma 6.3 and Lemma 6.4.

## How this was checked

- The run's referees (`reviews/`, see `reviews/README.md`) are 15 subagents of the run: the same model as the author, each with a fresh context and a brief written by the run; they are not independent. In the first round one of them found a serious gap in the then Section 7, which the run replaced by the present Theorem C; the form of the exchange identity of Lemma 4.3 was proposed by the referee of Theorem A. The referee of the complete version 12 (`review10_complete.md`) found no error and no gap; two more checked the changes to version 13 and the additions to Section 8 (`review11_changes.md`, `review12_additions.md`). The run worked in all their points; version 14 differs from version 13 in three places of Section 8.
- Our deep review (Claude Opus 5.5, fresh context; an early review of version 12 while the run was live, and a delta review of the final version 14) found no gap on the critical path. It re-derived by hand the pair formula (3.5), Lemmas 4.1–4.4 (barrier, outflow bound, exchange identity, transit bound), the counting of Section 5, Corollary 1.2 and Theorem B (without recomputing the δ-dependence of every constant), checked Proposition 2.1 against Rein–Rendall–Schaeffer §3 and Proposition 2.2 in outline, and checked every change from version 12 to 14 (the mathematical ones by hand). With its own mpmath and sympy code (no code of the run) it confirmed the integrals of Lemma 4.4 (sum 11.52 ≤ 12), the constants of the example (g = 0.004525, b_* = 0.007804, η₀ = 8.08·10⁻⁵M, R_* = 57.45M, ζ₀ = 0.0463) and the first-order loss bound 1.7747η/M of Section 8. Its re-runs of the run's scripts in an environment with newer package versions (the four cases of `cross_check_shells.py`, `run_tests.py` bigkick and beam, five checks) gave the stored outputs apart from wall times, the crossing counts of the second code (at most 158 in about 10⁸) and one digit of an ADM drift of order 10⁻¹⁴, and csv files that agree to 2·10⁻¹⁴. It did not audit Theorem C and Corollary 7.7 to the same depth.
- We re-ran 15 commands of the run's README (12 checks, the transit test `check_exchange.py null 9e-4`, the case `kick` of the second code (`cross_check_shells.py`) and the evolution run `run_tests.py small 3000`) from an empty copy of the scripts in a fresh virtual environment built from `solution/code/requirements.txt` (Python 3.12, the run's package versions): all 15 outputs equal the stored ones, 14 byte for byte and the summary of the evolution run apart from its printed wall time; the csv file it writes is byte-identical to the stored `run_small.csv` (`check_output.txt`). The run's consistency script (names of scripts, reports and versions, number of symbolic checks, final text archived) reports no problem on the run's files; on this folder it reports only that the edited `solution/solution.md` is not one of the archived versions.
- A separate audit agent (Claude Opus 5.5, fresh context) checked the package. It re-derived by hand Lemmas 4.1–4.4 (barrier, outflow bound, exchange identity, transit bound), the count of Section 5 and Corollary 1.2; with its own sympy and mpmath code (no code of the run) it confirmed (3.5), (3.6), (4.5), the step from (4.6) to (4.7), the integrals of Lemma 4.4 (sum 11.52 ≤ 12) and the constants of the example; it re-ran 11 commands of the README of the run from an empty copy in a fresh virtual environment built from `solution/code/requirements.txt`, among them `cross_check_shells.py heavy`, which `check_output.txt` does not cover (all outputs equal the stored ones, that of `run_tests.py small 3000` apart from its printed wall time, and the csv file it writes byte for byte); and it checked the cited papers against the downloads of the run, the trace, `SHA256SUMS.txt` and the files for private data. It did not check Section 2 (global existence), Theorem B or Theorem C.

## How to reproduce

Python 3.12 with the pinned versions in `solution/code/requirements.txt` (`pip install -r solution/code/requirements.txt`).
The commands, with run times on 4 cores, are in the section "Reproduction" of the run's README below; run them in
`solution/code/`; the stored outputs are in `solution/data/`. `check_output.txt` is the output of our re-run from an empty
copy of the scripts in a fresh virtual environment: all 15 outputs (12 checks, the transit test `check_exchange.py null 9e-4`, the case `kick` of the second code (`cross_check_shells.py`) and the evolution run `run_tests.py small 3000`) equal the stored ones, 14 byte for byte and the summary of the evolution run apart from its printed wall time; the csv file it writes is byte-identical to the stored `run_small.csv`. Not re-run (the stored outputs in `solution/data/` are the run's): the other seven evolution runs and the resolution runs of `run_tests.py`, the other cases of `check_exchange.py` and `cross_check_shells.py`, and `mutation_test.py`.

## Run details

| | |
|---|---|
| model, harness | Claude Opus 5.6 (effort max) in Claude Code 2.1.358, with 15 fresh-context referee subagents of the same model |
| setting | autonomous, no human input during the run; container with internet access (scholarly sources and PyPI), 24 h budget |
| UTC | 2026-12-31T14:18:08Z to 21:08:55Z (6.8 h); the run ended by itself, without a resume |
| API cost | 239.72 USD, Claude Code's own cumulative total (`total_cost_usd`) in the only result record of the run |
| trace | `trace/`: the redacted session records of the main agent and of its 15 subagents (pc-trace/1; see `trace/README.md`) |

## Files

| path | content | files | bytes | sha256 |
|---|---|---|---|---|
| `README.md` | this file: header written for the submission, then the run's README (edited) | 1 | 28,698 | in SHA256SUMS.txt |
| `EDITS.md` | every change against the run's files, and what is not included | 1 | 11,467 | c3a891a68d40d996f90c6215a6009de31da775fa2e3621dac18fc70483a31612 |
| `check_output.txt` | output of our re-run of the quick checks | 1 | 2,981 | bc37ff62eda281fbfbaf58de9c649f391bb6451a0c3347a7b3f25296473a5663 |
| `SHA256SUMS.txt` | sha256 of every other file of this folder | 1 | 14,818 | – |
| `status.json` | the run's status file (edited) | 1 | 5,381 | 3727d48feb19f0beb9d5248f5805d6dfcfebafc738a41a083a3b30f860286623 |
| `task.md` | the problem statement as given to the run (from the public problem page) | 1 | 3,344 | 78057545905f6319925ba88f970dd80f83b0ca2bdc46975a911e262561c67f2e |
| `log.md` | the run's work log, with a header note (one container path removed, see EDITS.md) | 1 | 98,734 | 64b26e4a46cc8303b7fce2981729a6f7c0f4de6985f0eff00bbcfa605c35d572 |
| `plan.md` | the run's plan with checklist and routes, with a header note | 1 | 14,786 | d10c538a2b8409c5b63ee9dc315466782ed8ae1009a18a078237cb5b4600ce03 |
| `solution/solution.md` | the main text: statements, proofs, checks, relation to the sources (edited, see EDITS.md) | 1 | 149,078 | 10ee296bec4431e20be0432cd31e689c0692b575a5f458bb276e132d866f3347 |
| `solution/code/` | the run's scripts (unchanged); requirements.txt (new) | 20 | 99,115 | see SHA256SUMS.txt |
| `solution/data/` | the stored outputs of the scripts (unchanged; two stale files left out, see EDITS.md) | 45 | 275,792 | see SHA256SUMS.txt |
| `reviews/` | reports of the run's 15 referee subagents (container path removed in 13, see EDITS.md), the run's index (with a header note) and the 14 versions of the text they read (unchanged) | 30 | 2,002,872 | see SHA256SUMS.txt |
| `trace/` | redacted session records of the main agent and of the 15 subagents, pc-trace/1 | 39 | 1,581,783 | see SHA256SUMS.txt |

Also: `trace/session.jsonl.gz` 08916d468a363736b0d71b3f99347d46d3163971179354ffef1e7a53fcd69b1d.
In all 143 files, 4.3 MB. `SHA256SUMS.txt` lists the sha256 of every file except itself (check with `sha256sum -c SHA256SUMS.txt`).

---

# The run's README

# PC-7995: small collisionless shells around a Schwarzschild black hole persist for all time

**Claim type: full solution** (alternative A, persistence). The proof was reviewed by separate AI instances with a fresh context, subagents of the run of the same model and so not independent (`reviews/`). The last complete review read version 12 from the first line to the last and tried to refute the theorems; it found no error and no gap (`reviews/review10_complete.md`). The final text, version 14, differs from it by small corrections of wording, by corrected data for the evolution runs in Section 8, which no proof uses, and by further checks. Two further reviews checked these changes and found them correct, apart from small points that have been corrected (`reviews/review11_changes.md`, `reviews/review12_additions.md`).

**Result.** Take a Günther–Rein–Straub shell f^δ (arXiv:2204.10620) around a black hole of mass M, with small shell mass M^δ. Then every sufficiently small spherically symmetric perturbation of matter and metric that satisfies the Einstein constraints, given on a slice t = 0 of Schwarzschild (polar-areal) time as in 2204.10620, keeps a bound exterior matter component for all t ≥ 0 (other slices: Theorem C and Corollary 7.7 below, for smooth data and from a time t₁ on). "Small" means: the change of the black hole mass and the L¹ norm of the change of f, weighted with the particle energy, are small. Apart from the usual conditions on the data (compact support in r > 2M', no trapped sphere there, f bounded and Lipschitz in (r,w) for fixed angular momentum L, with constants that are integrable in L) no condition is imposed. This class is larger than the C¹ class of 2204.10620. It contains the linearly stable shells themselves and all perturbations f^δ + h ≥ 0, h ∈ C¹_c, also when the shell is not C¹ in L.

* **Theorem A and Corollary 1.2 (persistence, explicit constants, all sufficiently small shells (M^δ ≤ η₀/2), any profile with (Φ1), (Φ3)).** If M^δ ≤ η₀/2, |M' − M| ≤ η₀/4 and ∬⟨v⟩|f − f^δ| dx dv ≤ (g/16) M^δ at t = 0, then the matter mass in the fixed interval I_* = [11M/4, R_*] is at least 0.8 ζ₀ M^δ for all t ≥ 0. A set of particles of positive total number never enters r ≤ 5M/2 and returns to I_* at arbitrarily late times. (g is the distance from E⁰, an upper bound for the local energies in the shell, to the top of the centrifugal barrier or to the escape energy 1, whichever is smaller; η₀, R_*, ζ₀ are given by explicit formulas.)
* **Theorem B and Corollary 1.3 (Lyapunov stability).** If the profile Φ is Lipschitz and strictly increasing, which includes the family that 2204.10620 proves to be linearly stable, and δ is small enough, then for all t ≥ 0 the solution stays within C(√(δ𝔭) + 𝔭) of the shell in the same norm, where 𝔭 ≤ c₁'δ is the size of the initial perturbation; and the mass in the original shell interval J = [R⁰_min, R⁰_max] is at least half of the shell mass. So no sequence of perturbations converging to a nonzero small shell can tend to vacuum Schwarzschild on bounded radial intervals.
* **Theorem C (an extension, not part of the answer; it uses the proof, not the statement, of Theorem 1 of Dafermos–Rendall, gr-qc/0411075, and for Corollary 7.7 an adapted form of their Proposition 2).** The same holds, from a finite time t₁ on that depends on the slice and on how far out the matter reaches, for smooth data on asymptotically flat slices that enter the black hole through the future horizon, away from the bifurcation sphere, with matter near, on and behind it. Smooth data close to those of a shell on slices through the bifurcation sphere or the past horizon are reduced to this case in Section 7.6 (Corollary 7.7). For data on such slices "small" refers to the induced metric with its first derivatives and to the second fundamental form, with weights at infinity, and to the L¹ norm of the change of f in r ≥ 5M/2; in Section 7.6 also to the sup norm of f near the horizons, with a fixed bound for the momenta there.

**Open part addressed.** The nonlinear question of PC-7995, for all t ≥ 0. Before this, linear stability (2204.10620) and nonlinear phase mixing up to the time ε⁻¹(log 1/ε)⁻² (2609.13394) were known.

**Method.**

1. Inside the centrifugal barrier an ingoing particle can never turn around, also in the nonlinear, time-dependent metric.
2. The energy that a particle exchanges with other matter along its path is a total time derivative up to small terms (an exact identity). So while a particle falls from the barrier to r = 5M/2, the logarithm of its local energy changes by at most 12η/M (η = mass of the exterior matter), for arbitrary momenta. It therefore carries more local energy than the shell average, by a fixed gap.
3. ADM mass and particle number are conserved. Losing too many particles would cost more energy than there is (Theorem A).
4. With Casimir functionals added, each lost particle lowers the energy–Casimir distance of the remaining matter by a fixed amount. The horizon flux therefore enters with a sign that only helps (Theorem B).

The energy budget alone does not suffice: Section 3.4 and `solution/code/check_budget.py` give states with the same conserved quantities as the shell and with all matter inside r < 5M/2.

**Where to start reading.** `solution/solution.md`. The answer to the problem (Theorem A, Corollary 1.2) needs only Sections 1, 2, 3.1–3.3, formula (3.7), 4 and 5 (and the first estimate of Lemma 6.1, M^δ ≤ Cδ, to see that small δ means small shell mass).

**What to check first.** The answer rests on five short computations: (1) a particle with L in the range of the shell that is at rest inside its barrier is accelerated inward, also in the time-dependent metric (Lemma 4.1); (2) the pair formula (3.5) for the change of the local energy, which is antisymmetric in the two particles; (3) the time derivatives (4.8) of the momentum and of the energy of the matter outside a moving sphere; (4) the integrals in the proof of Lemma 4.4, which bound the change of ln ε during the fall by 12η/M; (5) the count (5.1), (5.2).

**Files.** `solution/solution.md` (statements and proofs, checks, relation to the sources, limitations, shell family with the equation numbers of 2204.10620, table of notation), `solution/code`, `solution/data`, `reviews/` (reports and the exact texts reviewed), `plan.md`, `log.md`, `status.json`.

**Reproduction** (Python 3.12, numpy 2.2, scipy 1.15, sympy 1.14, numba 0.61; run in `solution/code`; outputs of the last runs are in `solution/data`; every script was run at least twice, with the same results up to rounding and run times; times on 4 cores):

```
python3 check_base_equations.py     # the equations (1.1)-(1.3) from the metric, 13 symbolic checks; seconds
python3 check_identities.py         # 53 symbolic checks of the identities; seconds
python3 mutation_test.py check_identities.py 4      # would these checks notice an error? (also for check_base_equations.py); 30 s
python3 check_exchange_identity.py  # exact exchange identity (4.6), (4.7): symbolic and with random matter; seconds
python3 check_identity_dynamic.py   # (4.7) along trajectories of the nonlinear system, with a second code; 15 s
python3 check_transit_constants.py  # constants of the transit lemma 4.4; seconds
python3 check_transit_worst_case.py 4  # search for the worst case of the transit lemma to first order in eta; 40 s
python3 check_constants.py          # barrier constants and eta_0, R_*, zeta_0 of the example shell; seconds
python3 check_energy_identity.py    # identity (6.4), comparison with 2305.02098 (5.3); 10 s
python3 check_pointwise.py          # coercivity bound (6.7) at random phase-space points; seconds
python3 check_coercivity.py         # worst case of the second variation, two profiles; 30 s
python3 check_budget.py             # states with all matter inside r < 5M/2; seconds
python3 check_period.py             # radial periods of the example shell; seconds
python3 check_exchange.py null 9e-4 # transit lemma in the full system (null 9e-4 | null 3e-4 | none 0 | in 1e-3 | out 1e-3 | both 3e-3); up to 1 min
python3 run_tests.py small 3000     # full nonlinear run (small rest kick bigkick deform beam infall heavy); 2 to 3 min each; "small" satisfies the hypotheses of Corollary 1.2
python3 run_tests.py bigkick 1000 fine  # test of the resolution: more particles, finer grid and time step (kick bigkick heavy); 2 min each
python3 cross_check_shells.py bigkick  # the runs kick, bigkick, heavy, beam against a second code, whose integrator was written by a referee; 1 min each
```

**Sources used.**

* Günther, Rein, Straub, <https://arxiv.org/abs/2204.10620> (the shells, linear stability; posing paper)
* Rein, Rendall, Schaeffer, <https://arxiv.org/abs/gr-qc/9306020> (global existence for the exterior problem with C¹ data; used in Section 2)
* Dafermos, Rendall, <https://arxiv.org/abs/gr-qc/0411075> (extension principle, proof of Theorem 1, and local existence for characteristic data, Proposition 2; used only for Theorem C and Corollary 7.7); Dafermos, <https://arxiv.org/abs/gr-qc/0403032> (null equations; background reading)
* 2609.13394, <https://arxiv.org/abs/2609.13394> (nonlinear phase mixing up to a finite time)
* Rein, review, <https://arxiv.org/abs/2305.02098> (energy–Casimir; second variation formula used as a check)
* <https://arxiv.org/abs/2411.05124>, <https://arxiv.org/abs/2609.14755>, <https://arxiv.org/abs/2612.26846>, Andréasson–Martinson <https://arxiv.org/abs/2612.29428>, Schulze <https://arxiv.org/abs/0803.1775>, Andréasson <https://arxiv.org/abs/1006.2248> (compared with, not used in the proofs)
* Physics Commons issues #2442, #11133, #7230, #2362, #8911, #2777, #2829, #4226, #2441, at `https://github.com/OpenRSI-Foundation/physics-commons/issues/<number>` (compared with, not used)

**Limitations.** Small shells only. The constants of Theorem A are explicit, but small: for the example shell of Section 8 they cover shell masses up to 4·10⁻⁵ M, although the numbers in Section 8 indicate linear stability for much heavier shells. The constants of Theorem B were not computed. Spherical symmetry throughout. No statement on convergence to a stationary state or on phase mixing. Theorem C is for smooth data that satisfy the condition (H1). It holds automatically for data close to those of a shell on slices that cross the future horizon away from the bifurcation sphere; data close to those of a shell on slices through the bifurcation sphere or the past horizon are reduced to it in Section 7.6 (Corollary 7.7). The construction of the shells (2204.10620), global existence for the exterior problem with C¹ data (gr-qc/9306020) and the extension principle and local existence theorem of gr-qc/0411075 (only for Theorem C and Corollary 7.7) are cited, not reproved. The numerical runs illustrate the lemmas, mostly for shells and perturbations larger than the theorems allow (the run `small` is inside the proved range); they are not part of the proof.
