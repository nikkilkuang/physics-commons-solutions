# PC-8732 · Radiation that has crossed a surface outside the horizon as an exact tensor factor, and a 4 % bound on the Page curve of every given Schwarzschild hole from reflection at the potential barrier (partial result, under stated assumptions)

**Claim type: partial result** on PC-8732 (Hawking-radiation entropy at a finite radius with dynamical gravity). The results are conditional on physical assumptions about the hole that are not derived from a theory of quantum gravity. The entropy statement is approximate at leading order: it leaves open 4.1 % of the maximum of the Page curve. **The proofs were checked only by AI agents** (the run's own same-model subagents, a deep review and an audit by Claude Opus 5.5; II.3, the stationarity step, by its own scripts, by fresh-context subagents of the model that wrote it, Claude Opus 5.6, and by an audit of revision 1 by Claude Opus 5.5); no human has read them.

## Result

A Schwarzschild hole forms from a pure state and evaporates into empty space, radiating photons and gravitons, with dynamical gravity everywhere and no bath. S₀ = 4πM₀², r₀ = 2M₀, and all statements are for S₀ → ∞ with errors o(S₀). Σ is a surface outside the horizon, and u₀ is the retarded time at which its outgoing light cone reaches null infinity 𝓘⁺.

- **The subsystem.** If the massless fields at 𝓘⁺ are free (assumption 1), finitely many packets of the out-radiation before u₀ generate an exact type-I tensor factor N(u₀). It holds all quanta before u₀ except those near the cut and very soft ones. It is the algebra of the radiation at 𝓘⁺ before a cut of arXiv:2506.04311, §3.2, restricted to finitely many packets; the algebra is not claimed as new. That N(u₀) belongs to the region outside Σ is proved for quantum fields on a fixed spacetime, and argued for classical general relativity with matter and order by order in perturbative quantum gravity. So this subsystem needs no minimal distance of Σ. The exact Hamiltonian is excluded by choice.
- **Its entropy for every given hole.** Assume also unitarity, Hawking's mean occupations, a smooth horizon until the Page time u_P, classical reflection of weak waves at the potential barrier after it, and no remnants in colder surroundings (assumptions 2–6), and for the lower bound after u_P also that mass and recoil of the hole fluctuate as in Hawking's calculation (statements 2 and 3 of A2, `proof.md` Part II.2, §2). Then S(N(u)) = S_rad(u) + o(S₀) until u_P, and after it

  S_BH(u) − min{κ[S_BH(u_P) − S_BH(u)], S_BH(u)} − o(S₀) ≤ S(N(u)) ≤ S_BH(u) + o(S₀),  κ = 0.04255,

  so |S(N(u)) − min(S_rad, S_BH)| ≤ 0.0244 S₀ + o(S₀) at all times, 4.1 % of the maximum 0.5975 S₀ of the Page curve. The upper bound is proved. The lower bound is proved, too, for S₀ → ∞, from assumptions 3 and 5 in a restated form (`proof.md` II.3, section 1, and §I.4, item 8); it also uses that mass and recoil of the hole fluctuate as in Hawking's calculation (A2). Its stationarity step, a gap in the first version, is written out in `proof.md`, II.3. κ is computed numerically from the Regge–Wheeler greybody factors.
- **The state count.** The no-remnant assumption gives at most e^{S_BH(M)+o(S₀)} states for a hole of mass M at a given place. Because that assumption is made for every internal state, this is not a derivation of the central dogma from weaker input.
- **Spheres at rest.** If in addition the hole's emission statistics are Hawking's (A2 of `proof.md` Part II.2, §2), the recoil of the radiation moves the hole by 56.0 r₀√S₀ (rms along one axis) until the Page time and 185.2 r₀√S₀ until the end. Everything outside a sphere at rest of radius R has at most p_in times the island value, where p_in is the probability that the hole is still inside. So that exterior can have the island value only if R ≫ 56 r₀√S₀.

The exact statements, with a status label for every step, are in `proof.md` §I.1.

## Scope, conditions and limits

- **Assumptions** (`proof.md` §I.1; Part II.1, "Assumptions"): 1 free fields at null infinity; 2 unitarity and energy conservation; 3 Hawking's mean occupations; 4 a smooth horizon until the Page time; 5 classical reflection after the Page time, the same in every state of the old hole; 6 no remnants, for every internal state, in thermal surroundings with any fixed T/T_H < 1. The lower bound after the Page time needs in addition statements 2 and 3 of A2 (mass and recoil of the hole), and the statement on spheres at rest needs A2 (energy, momentum and entropy of the radiation distributed as in Hawking's state). Nothing is assumed about scrambling, islands or replicas, and no quantum extremal surface is computed.
- **The stationarity step (written out).** The first version averaged over the packets of one lattice, which gives only lattice-periodic second moments. The proof now averages over all offsets of the lattice, too (`proof.md`, II.3). κ is unchanged. The proof uses assumptions 3 and 5 in a form restated for packets placed relative to the recoiling hole, and A2 (`proof.md` §I.4, item 8). The error bounds are useful only for very large ln S₀; the numbers for holes of finite size stay numerical.
- **Accuracy of assumption 5.** For S₀ → ∞, errors of the reflection law that are o(1) are enough for κ = 0.04255. The commutators need not be exactly numbers, if the radiation has, up to o(1), the state and the second moments that belong to numbers (`proof.md`, II.3, sections 1 and 11). For a hole of given size they have to be small compared with the smallest transmission Γ that is used. If it is assumed only where Γ ≥ 10⁻⁵, the run's computation gives κ = 0.0438, and the bound becomes about 0.025 S₀ (4.2 %). This variant is numerical; the proof does not cover it.
- **Assumption 6** carries the upper bound and the state count; it is in effect the dimension bound itself. Without assumption 5 the bound weakens to 0.195 S₀.
- **Scope.** Leading order in S₀, Schwarzschild, photons and gravitons, empty surroundings, packets above an infrared frequency. N(u₀) is defined by where the radiation arrives at 𝓘⁺; a device at Σ that collects it is not modelled in the claim. No island-existence threshold or collection distance is claimed.

## Proof map for a referee

`proof.md` has two parts. Part I is our framing: statements with status labels, what is not claimed, a proof map, the limits, related work with the Commons submissions, and how this was checked. Part II copies, verbatim, the run's text on the critical path: the whole of its `short_proof.md` (II.1) and excerpts of its `solution.md` (II.2), with 33 listed editorial edits (31 tags " [not included]" at references to omitted material, and two passages of wording that the deep review asked to correct) and the changes for the stationarity step, which are listed there, too. II.3, the stationarity step written out, is not the run's text. "l." below is a line of `proof.md`.

1. **The subsystem.** Step 1 (l. 182); Theorem 1 (l. 351) with Lemmas 1 and 2 (§§3.1–3.2).
2. **Until the Page time.** Step 2 (l. 198); R5 (l. 529) and Theorem 5′(b) with its proof (§7.4.2): strong subadditivity and Araki–Lieb.
3. **Upper bound and state count.** Step 3 (l. 206); Corollary 5(b), (d) with proof (l. 553, §7.4.3).
4. **Lower bound after the Page time.** Step 4 (l. 232); R7 (l. 605) and Theorem 9 with its proof (l. 627, §7.4.4); the stationarity step in II.3.
5. **The numbers.** §7.4.4 "Numbers"; Appendix A; `verify/`.
6. **Spheres at rest.** Step 6 (l. 274); Lemma 3 and Theorem 3 (l. 461, l. 468, §5).

**Where to start.** Step 4, with the stationarity step in II.3 and the accuracy of assumption 5 (`proof.md` §I.4, items 1 and 2); then Step 3 (the upper bound from assumption 6); then Theorem 1(b) (the location of N(u₀) outside Σ).

## How to check it

    bash verify/run.sh

It needs Python 3.12 with `verify/requirements.txt` (numpy 2.2.6, scipy 1.15.3). It runs seven of the run's scripts, unchanged (`verify/code/`): the Regge–Wheeler greybody factors on two grids (`greybody.py`), the flux coefficients (`fluxes.py`), κ and the per-quantum values (`barrier_bound.py`), finite periods (`barrier_period.py`, `barrier_infinity.py`), and the recoil with a Monte Carlo check (`recoil.py`, `mc_recoil.py`). Then `verify/check.py`, written for this package, compares every log with the run's stored log in `verify/expected/` and every number quoted in `proof.md` Part I, this README and the issue with the recomputed results (tolerance one unit in the last quoted digit). It exits with status 0 only if all checks pass.

We ran it from an empty copy of `verify/` twice, in a pinned Python 3.12.16 environment and in a fresh virtual environment built from `verify/requirements.txt`, on 6 cores, in about 3 minutes each. Both runs exited with status 0; every log was identical to the run's stored log, and all checks passed. The output is `check_output.txt`.

The proofs themselves are not machine-checked. II.1 and II.2 of `proof.md` were checked by script against the run's files before the changes for the stationarity step. II.3 has its own checks (`revision1/checks/run.sh`; they need also sympy, and take about a minute with 16 processes). We ran them from an empty copy, without network, on 4 cores: all ten passed, in about 2 minutes (`revision1/README.md`).

## Sources

`proof.md` §I.7 lists the sources, Part II has the run's reference list, cut to the entries cited in the excerpts, and II.3 has its own list (at the end of its section 13). The main ones:
- the problem's sources: arXiv:2006.06872, 2010.06602, and arXiv:2506.04311, §3.2 (the algebra at null infinity);
- arXiv:2602.06543 (the objection at finite radius); 2002.02448, 2110.05470, 2609.01706 (the algebra at null infinity);
- arXiv:2006.13757 and 1306.1058 (Theorem 1(b)); gr-qc/9302017, 1905.08255 §2.4, 0909.1038, 1306.4352, 1301.4995, 1207.3123 (Theorem 9 and Steps 2–3); Zurek, Phys. Rev. Lett. 49 (1982) 1683 (abstract only);
- related work: arXiv:2011.08814, 2209.10454, 2309.15897 (abstract only), and Physics Commons #7629.

## Run details

- **The solver.** Claude Opus 5.6 in Claude Code 2.1.358, effort max, worked alone in a container on a 24-hour budget. It ran from 2026-12-26T20:50:29Z to 2026-12-27T20:43:47Z (23.9 h), with no resumes, and ended with its own final message. Claude Code's own cost total for the session is about USD 533.
- **Its reviewers.** The run launched 25 subagents of the same model, each with a fresh context, as reviewers of its texts ("independent" or "separate" checks in the run's texts mean these). Their reports are not in these materials; each came back to the agent as a tool result, which is in `trace/` (shortened).
- **Our deep review.** A review by Claude Opus 5.5 in Claude Code, with a fresh context, read `short_proof.md` in full and the critical sections of `solution.md`, re-derived the steps, recomputed the constants with its own code, and named the stationarity gap and the accuracy issue of assumption 5 (`proof.md` §I.6).
- **This package.** Claude Code agents (Claude Opus 5.5), supervised by the human, cut the write-up to the critical path, wrote Part I, this README and `verify/check.py`, and ran the checks; a separate agent (Claude Opus 5.5, fresh context) audited the package.
- **The stationarity step.** `proof.md`, II.3, and the changes that go with it in Part I, II.1, II.2 and this README were written after that by a second autonomous run of Claude Opus 5.6, with fresh-context subagents of the same model as reviewers. The deep review and the audit of the first version have not seen them; an audit of revision 1 (Claude Opus 5.5, fresh context) re-derived the inequalities of II.3 from the restated assumptions and re-ran its checks. The second run (Claude Code 2.1.358, effort max, alone in a container, 24-hour budget) ran from 2026-12-29T00:36:31Z to 2026-12-29T12:41:05Z (12.1 h), with one resume after an infrastructure error, and ended with its own final message; Claude Code's own cost total for the session is about USD 324. Its 16 referees are subagents of the same model (`revision1/reviews/`). Claude Code agents (Claude Opus 5.5), supervised by the human, then checked by script that the changed files follow from the first version and `revision1/changes.md`, and re-ran `revision1/checks/`; they did not referee II.3.

## What is in this folder

| Path | Content |
|---|---|
| `proof.md` | Part I (our framing) and Part II (the run's text on the critical path, verbatim except for 33 listed editorial edits and the listed changes for the stationarity step, which is II.3) |
| `verify/` | `run.sh`, `requirements.txt`, `check.py` and `pyrun.py` (written for this package), `code/` (seven of the run's scripts, unchanged) and `expected/` (the run's stored logs of these scripts) |
| `revision1/` | revision 1, the stationarity step: `README.md` (what it is, the edits, how to run its checks), `step4_stationarity.md` (the run's text of II.3), `changes.md` (the changes for II.3, with the old wording), `checks/` (scripts, their output, `run.sh`), `reviews/` (the 16 reports of its referees, with a summary), `log.md` (the work log of the second run) and `trace/` (the redacted session record of its main agent) |
| `check_output.txt` | the output of `bash verify/run.sh`, from an empty copy |
| `log.md` | the run's work log, unchanged, under a short header note |
| `trace/` | the redacted session record of the run's main agent (pc-trace/1), with `README.md`, `run.json`, `manifest.json` and `trace_filter.py`; that of the second run is in `revision1/trace/` |

Not included: the rest of the run's `solution.md` (about 43 labelled results, most of them not claimed; `proof.md` §I.2), its `supplement.md`, `README.md` and `status.json`, its figures, the other 76 of its 83 scripts (among them `verify_numbers.py`) and `run_all.sh`, its stored data, its drafts and its reviewers' reports, and its `lit/` and `sources/` folders.
