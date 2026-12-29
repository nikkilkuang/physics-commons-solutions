# PC-5102 · Low-mode gauge stabilization of time-domain Lorenz-gauge perturbations on Kerr

**Claim type: full solution (construction)** of PC-5102, with the regime and the conditions stated below. The problem asks for four things: a scheme, its regime, regular boundary behaviour, and checks against frequency-domain benchmarks. It does not ask for a proof that the discretisation is stable, and none is claimed: discrete stability is tested, not proved.

## Result

**The gauge.** For Kerr with |a| < M, evolve h_ab in the linearised harmonic gauge of the Cook–Scheel harmonic chart (HCG). Its equations are the Lorenz-gauge equations plus three lower-order terms. Gauge modes and constraint violations then obey decoupled scalar wave equations, and they decay.

**The growing solution.** The only growing solution is a boost of the hole: m = ±1, and for inclined orbits also the odd part of m = 0. Its velocity is P/M in closed form, where P is the momentum that the switch-on deposits. Three things remove it:
- a switch-on that deposits no momentum;
- subtraction of the closed form;
- one projection.

**Settling.** That everything else settles is proved for every bound geodesic, given two unrefereed preprints.

**The Lorenz-gauge field.** One more wave equation gives the retarded Lorenz-gauge field. Its m = 0 part grows linearly at a rate c > 0 in closed form, and a known homogeneous solution cancels this growth.

**Benchmarks.** Free evolutions reproduce published Kerr redshifts and the Lorenz-gauge F^r.

**Conditions** (`proof.md` §I.1). Every statement holds only under these:
1. **Conditional inputs.**
   - Theorem 8 (settling), Theorems 5(b), 6(b), 6(d) and Corollary 12(b) use two results of unrefereed preprints:
     - (B1), Theorem 8.1 of Häfner–Hintz–Vasy, arXiv:2506.21183;
     - (B2), **Remark** 13.22 of Hintz, arXiv:2606.28008. This input is a remark, justified there by the arguments of the proof of a theorem.
   - Theorems 5(b), 6(d) and Corollary 12(b) also use (B5), Proposition 14.8 of arXiv:2606.28008.
2. **Discrete stability is tested only** (§I.3).
   - The semi-discrete system has growing grid modes (up to 0.16/M in the HCG; 0.14/M at a = 0.6M, m = 2, J ≤ 4). The L-stable step damps them only above a step threshold.
   - That threshold is known only in the cases tested. Near the innermost stable orbit the step must exceed 0.21M; the runs use at least 0.3M. At m = 24 the threshold was not determined.
   - At |a| ≥ 0.8M, modes at the edge of the angular truncation grow. The cure Δτ ≥ 24M/J_max was used only at a = 0.9M for m ≥ 18. The other runs at these spins end after 500M–600M where one of their modes can grow.
3. **"Retarded Lorenz-gauge field"** means the form LGc: ∇^b h̄_ab = 0, with the constraint propagated by four scalar wave equations. The usual form LG propagates the violation from the switch-on with the one-form wave operator, and by the run's Proposition 6 (not claimed or included here) that leaves the hole with a wrong mass.
4. **Orbits and spins.**
   - The theorems hold for |a| < M and every bound geodesic, except orbits that approach an unstable circular or spherical orbit asymptotically.
   - The source is switched on in finite time, from zero data.
   - The numerics are for circular equatorial orbits only: r0 = 8M with a/M ∈ {0, ±0.6, ±0.8, 0.9}, and r0 = 6M with a = 0.6M.
5. **Benchmark precision is the spread of the tail fits.**
   - Δz: the 4- and 5-term fits differ from arXiv:2611.05259 and 2611.03888 by 4·10⁻⁹ to 3·10⁻⁷. All six fits agree to 8·10⁻⁶ or better.
   - F^r: the 5-term fits lie within the published uncertainties of arXiv:2611.03888 (4·10⁻⁷ to 1.1·10⁻⁶). The four fits span −2.5·10⁻⁷ to +1.6·10⁻⁶.

**What is not claimed** (§I.4):
- Theorem 4;
- the gauge drivers and their computer-assisted proofs (Theorems 11, 13–16);
- eccentric and inclined orbits, for which only orbit averages were computed;
- the second code (2D puncture, finite differences in (τ, r, θ)), which reaches only 5·10⁻⁴ in Δz.

All accurate numbers come from the first code, whose source is a δ function on an element boundary. No step of the claimed results is computer-assisted.

## Proof map for a human referee

`proof.md` has two parts:
- **Part I** is ours. It gives the claim, the conditions, the status of each step, discrete stability, what is not claimed, prior work and how this was checked.
- **Part II** is the run's write-up, cut to the critical path and verbatim except for the edits listed at its head: omission markers, "[not included]" tags, and one sentence that our review asked for.

Numbers are those of Part II; "l." is a line of `proof.md`.

1. **The chart** (Sec. 1, (1.3) at l. 187). The functions T, X, Y, Z are harmonic for the ingoing Kerr metric. The slices cross the horizon and reach 𝓘⁺, so no boundary condition is needed (check C2).
2. **The gauge** (Sec. 2.1, l. 216).
   - Proposition 1, l. 236: Υ^b[L_ξ g] = □ξ^b.
   - Proposition 2, l. 241: □Υ_b = −16π∇^aT_ab.
   - The Corollary in Sec. 2.3 (l. 253): constraint violations and decaying gauge vectors decay. It uses Dafermos–Rodnianski–Shlapentokh-Rothman, arXiv:1402.7034.
3. **Mode stability** (Sec. 3, Theorem 1, l. 278). It uses Andersson–Häfner–Whiting, arXiv:2207.12952, Theorems 4.7 and 6.1, and for a = 0 HHV, arXiv:1906.00860.
4. **Only boosts grow** (Theorem 2, l. 330).
5. **The final state in closed form** (Theorem 3, l. 342). It contains the recoil β = P/M and the flux term −(11/3)M²β (check C5).
6. **Settling** (Sec. 4.6, Theorem 8, l. 376). The cited results (B1)–(B5) are at l. 384. The steps are:
   - Lemma 3 (l. 401), the transfer to the gauge of (B1);
   - Proposition 5 (l. 408);
   - Lemma 9 (l. 448);
   - Steps 3–5 (l. 472–503): the telescoping (4.17) at l. 483, and the momentum of each harmonic proportional to its frequency, (4.19) at l. 493.
7. **The cures** (Sec. 5.2, l. 507).
8. **Recovery of the Lorenz-gauge field** (Theorem 5, l. 523).
9. **The m = 0 growth.**
   - Lemma 12 (l. 553) and Theorem 6 (l. 563), with the closed form of c, (6.4).
   - The proof that c > 0 (l. 588).
   - Theorem 7 (l. 609) and Corollary 12 (l. 617): the cancellation.
10. **The scheme and its instabilities** (Secs. 7.1–7.5, l. 636–689; Sec. 7.2 at l. 647).
11. **Numerics** (Sec. 8, l. 690–847).
    - The m = 0 runs (Table 2) and the m = 1 closed form against the evolutions (Sec. 8.4, l. 746).
    - The three cures, the recovery (Sec. 8.5) and the m = 0 Lorenz-gauge growth (Sec. 8.6).
    - The benchmarks (Sec. 8.7, l. 811): Table 3, the F^r table and the comparison with Akcay, arXiv:1012.5860.

**Where an expert should look first:**
1. Proposition 5, where a logarithm at infinity is compensated by a wave.
2. Lemma 3, the transfer of (B1) to this gauge.
3. Steps 3–5 of Sec. 4.6, which also cover resonant and near-resonant orbits without small divisors. Our deep review did not re-derive these steps or Proposition 5.
4. The use of (B2), a remark in a 2026 preprint, and of (B5).
5. Lemma 12 and the sign of c.
6. Discrete stability (`proof.md` §I.3).

## How to check it

    bash verify/run.sh

It needs Python 3.12 with `verify/requirements.txt`: numpy 2.2.6, scipy 1.15.3, sympy 1.14.0, mpmath 1.3.0 and threadpoolctl 3.6.0. It runs 37 jobs of the run's scripts, which are unchanged in `verify/code/`. They use the arguments of the run's `reproduce.sh`, except where `verify/jobs.txt` notes otherwise:
- exact computer algebra C1–C10, and the identities in 40-digit arithmetic;
- the sign of c on 2·10⁵ random bound orbits, and the stationary m = 0 Lorenz problem for seven orbits;
- the closed-form m = 1 final state against evolutions, for the four rows of the table in Sec. 8.4;
- the three cures, and the Lorenz-gauge recovery against a direct LGc evolution;
- the periodic solutions and Δz for the seven orbits of Table 3;
- three production modes (a = 0.6M, r0 = 8M, m = 1, 2, 12) evolved from zero data and compared with the periodic solutions;
- F^r for the five orbits of the F^r table;
- the growing grid modes of the semi-discrete generator at a = 0.6M, m = 2, J ≤ 3, 4, and the growth rate of the time-stepping scheme for small and large steps (supplement Sec. S18).

Then `verify/check.py` tests each claim against a pass criterion with a margin far above round-off. The exit status is 0 only if every job ends with its expected exit status and every criterion holds. The two runs of `step_generator.py` are expected to stop with status 1 after printing the spectrum, because no dissipative quadratic form exists when the generator has growing modes; all other jobs must exit with 0. `verify/compare.py` then compares the outputs with the run's stored outputs (`verify/expected/`), for information only.

Not repeated:
- the m = 0 evolutions to 1.03·10⁵M, the other 21 modes m ≥ 1 at a = 0.6M, r0 = 8M, and all modes of the other six orbits, which take many hours;
- F^r from the evolved modes. It is computed from the periodic solutions; the evolved modes agree with these to 3.3·10⁻⁹ or better (Sec. 8.7).

**Result.** We ran it from an empty copy of `verify/` twice, on 6 cores: in a pinned Python 3.12.16 environment, and in a fresh virtual environment built from `verify/requirements.txt`. Both exited with status 0: every job ended with its expected exit status and all 12 criteria held. The jobs took 2276 s and 2346 s, and the outputs of the two runs are identical apart from timings. `check_output.txt` is the output of the run in the pinned environment.

`compare.py` finds the text of every stored output unchanged. The values printed with 6 or more digits agree with the stored ones to 1.7·10⁻⁶ relative or better; the largest difference is in a secular amplitude of the projection with random data. The numbers that differ more are residuals at the level of round-off, for example |H_td − H_fd| for m = 1: 3.4·10⁻¹⁰, against 1.0·10⁻¹⁰ in the run (criterion 10⁻⁸).

## Sources

Earlier results used in the proofs:
- Dafermos–Rodnianski–Shlapentokh-Rothman, arXiv:1402.7034 (decay of scalar waves on Kerr);
- Andersson–Häfner–Whiting, arXiv:2207.12952 (mode stability, Theorems 4.7, 5.1, 6.1);
- Häfner–Hintz–Vasy, arXiv:1906.00860 (a = 0);
- Hintz, arXiv:2004.01664 (Theorem 4.5, (B3)).

Unrefereed 2025–26 preprints used in the proofs:
- Häfner–Hintz–Vasy, arXiv:2506.21183 (Theorem 8.1, (B1));
- Hintz, arXiv:2606.28008 (Remark 13.22, (B2); Proposition 14.8, (B5)).

Benchmarks:
- arXiv:2611.05259 (Kerr redshift);
- arXiv:2611.03888 (Kerr redshift and Lorenz-gauge F^r);
- Akcay, arXiv:1012.5860 (a = 0).

The problem and related work:
- Dolan–Barack, arXiv:1211.4586: the low-mode growth, and the call for a gauge that stabilises m = 1; it also gives Berndtson's static a = 0 Lorenz-gauge monopole with the wrong mass, which Part II (Sec. 6.2) credits through this paper;
- Thornburg, arXiv:2606.27016: ℓ = m = 1 on Schwarzschild by projection;
- Dolan–Durkan–Kavanagh–Wardell, arXiv:2306.16459: frequency-domain Kerr results and filtered time-domain data;
- Cunningham–Dolan–Wardell, arXiv:2612.31488: frequency-domain Lorenz-gauge values on Kerr;
- Barack–Lousto, arXiv:gr-qc/0510019: the a = 0 monopole constant of Theorem 7;
- Le Tiec, arXiv:1311.3836: relation (3.4), used in Theorem 6;
- gauge drivers in nonlinear stability: Hintz, arXiv:2606.28253 and 2606.27658;
- the damped-wave gauge of numerical relativity: Lindblom–Szilágyi, arXiv:0904.4873;
- linear stability of Schwarzschild in a generalised wave gauge (Johnson, arXiv:1810.01337) and in the harmonic gauge (Hung, arXiv:1909.06733);
- covariant harmonic gauge for Kerr quasinormal modes: Chung, arXiv:2612.35641.

The chart (1.3) is that of Cook–Scheel, Phys. Rev. D 56, 4775 (1997). Of that paper only the bibliographic record and the abstract were read (INSPIRE), by the run and by us. The properties used are verified directly: check C2, and the deep review's own sympy computation.

Software: `pybhpt` 1.1.1 (Teukolsky fluxes for the run's reference files).

Physics Commons:
- There is no other submission on PC-5102.
- #12264 (PC-5103, another contributor) treats the conditioning of frequency-domain Kerr Lorenz-gauge m-mode solves, a different problem.
- #11459 (PC-33) is unrelated.

An arXiv search on 2026-12-28 found nothing newer than arXiv:2612.31488 on time-domain Lorenz-gauge stabilisation on Kerr.

## Run details

| Field | Value |
|---|---|
| Model | Claude Opus 5.6 (`claude-opus-5-6`), effort max |
| Harness | Claude Code 2.1.358, alone in a container |
| Budget | 48 h |
| UTC window | 2026-12-26T20:54:46Z to 2026-12-28T20:51:24Z |
| Wall clock | 47.9 h |
| API cost | USD 1,031 (Claude Code's own total) |
| Resumes | 2, after infrastructure errors: about 12-27 15:38Z and 12-28 02:29Z |

**The run's checks.** The run launched 35 subagents of the same model, each with a fresh context. Where its files speak of "referees", "separate agents", "independent" reviews or "review rounds", these are such subagents. Their reports are not included, and none of them is cited for a claimed result.

**Our deep review.** Claude Opus 5.5 in Claude Code did the following:
- It re-derived the harmonic property of the chart with its own sympy script, and re-derived Propositions 1 and 2, Theorem 5(a), c = 2μΩL and the a = 0 constant of Theorem 7.
- It read the proofs of Theorems 1–3, and checked (B1), (B2) and (B5) in the TeX sources.
- It re-ran the run's checks and re-evolved four production modes; these were identical to the stored arrays.
- It checked the published benchmark values in the TeX sources of arXiv:2611.05259 and 2611.03888.

**This package.** Claude Code agents (Claude Opus 5.5), supervised by the human, prepared this package. A separate agent with a fresh context (Claude Opus 5.5) audited it: it followed the proofs of Lemma 3, Proposition 5, Lemma 9, Steps 3–5 of Sec. 4.6, Lemma 12, Theorem 6(a) and c > 0 step by step (the bounds "with derivatives" only in outline), re-checked the chart, the functions of Sec. 4.2 and the bound in Proposition 5 with its own scripts, checked (B1)–(B5) in the sources, re-ran `verify/` from an empty copy in a fresh environment with the same output, and rebuilt the trace from the redacted source.

**The trajectory.** `trace/` is the redacted session record of the run's main agent.

## What is in this folder

| Path | Content |
|---|---|
| `proof.md` | Part I (ours) and Part II (the run's write-up on the critical path, verbatim except for the edits listed at its head) |
| `verify/` | `code/` (31 of the run's scripts, unchanged), `expected/` (19 of the run's stored outputs, unchanged), `jobs.txt`, `run.sh`, `run_one.sh`, `check.py` (pass criteria), `compare.py`, `requirements.txt` |
| `check_output.txt` | the output of `bash verify/run.sh`, from an empty copy |
| `log.md` | the run's work log, unchanged, under a short header note |
| `trace/` | the redacted session record of the run's main agent (pc-trace/1), with `README.md`, `run.json`, `manifest.json` and `trace_filter.py` |

Not included:
- the parts of the run's `solution.md` off the critical path (Part II lists them), and its `supplement.md`;
- the run's other scripts, its evolution data (92 MB) and its figures;
- `status.json`, `sources/`, and the run's own `README.md`.
