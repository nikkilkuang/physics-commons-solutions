# PC-7554 · Every equal-angular-velocity 5D Evslin–Krishnan black di-ring has negative Hollands–Wald canonical energy at fixed spin and area of each horizon (computer-assisted sign; no growth claimed)

**Claim type: partial result.** It concerns part (i) of the problem (does dynamical stability force the Myers–Perry family?) for one explicit two-parameter family (modulo scale) of black holes with two concentric horizons, in D = 5. It says nothing about part (ii), the bound α_D. The proofs are AI-generated and have not been refereed. No human has read them.

**No growth is claimed.** The run's own theorem says that these di-rings have growing linear modes and are linearly unstable. That is not claimed here: no growing mode, no exponential growth, no linear instability (`proof.md`, §I.0).

## Result

Take a regular, nondegenerate, balanced five-dimensional vacuum black di-ring of Evslin–Krishnan (di-ring II of Iguchi–Mishima) whose two concentric S¹×S² horizons have equal angular velocities. Sizes, separation and the two temperatures are arbitrary. Let l, k be the Weyl lengths of the outer and inner horizon rods and g that of the axis between them, and put s = (l+k)/g, f = l/(l+k).

- **A.** There are smooth biaxisymmetric linearized vacuum perturbations that keep each horizon's angular momentum and area fixed to first order and have strictly negative Hollands–Wald canonical energy, summed over the two horizon components.
- **B.** The negative space is at least two-dimensional when s ≥ s_*, where 3.180049098411043 < s_* < 3.180049098411044 is the positive root of 3s³ − 6s² − 10s − 4. More precisely, this holds for s > s_c(f), where s_c(f) < s_* is a transition curve with minimum between 2.57236479282975110852 and 2.57236479282975110854. s_* is the least uniform threshold for the finite-dimensional trial form used.
- **C.** So this whole non-Myers–Perry family fails the Hollands–Wald stability criterion.

**Status.**
- The sign comes from Arb interval certificates (python-flint) over the whole two-parameter shape space.
- The passage from weak to smooth trial data is a sketched density argument.
- The canonical-energy identity for two horizon components with different surface gravities is argued; Hollands–Wald state it for one.
- In odd D, Hollands–Wald do not set up their step from negative energy to instability. Even in even D they call it closer to a plausibility argument than a proof. So C is a statement about the criterion, not a proof of dynamical instability (`proof.md`, §I.4).

## Scope

- **Not claimed:**
  - growing modes and their multiplicity;
  - exponential growth and linear instability;
  - persistence when the two angular velocities differ;
  - exact lower-mass nonlinear data with the same charges;
  - the classification of regular exteriors with these rods;
  - the opposite-speed and counterrotating di-rings;
  - the eight-dimensional and other-dimension results;
  - the run's other side results.

  See `proof.md` §I.6.
- Results A–C concern the explicit equal-angular-velocity Evslin–Krishnan family only.

## How to check it

- **The proof.** Read `proof.md`.
  - Part I gives the claims and what is not claimed (§I.0), the statements, a proof map with the status of each step, the Hollands–Wald hypotheses one by one, the limits (the thin limit among them), related work and how this was checked. It also records a sign error in the printed Komar angular momentum of Iguchi–Mishima's Appendix B, which the run corrects and the review's own recomputation confirms.
  - Part II is the run's write-up, verbatim, restricted to the critical path. It was built by a script from the run's files; every excerpt is tagged with its source lines.
- **The programs.** Run `bash verify/run.sh` from the package root. It needs Python 3.12 with `verify/requirements.txt` and takes about 6 minutes; the interval programs use up to 4 worker processes.
  - It runs 12 of the run's programs, unchanged, from `verify/`. They regenerate the 14 certificate tables, which are checked against the run's sha256 sums in `verify/csv.sha256`.
  - It runs the re-checks of a separate review agent from `verify/review/`. They recompute the Iguchi–Mishima charges and the first law independently, confirm the sign fix, and cross-check the run's chart formulas.
  - `verify/check.py` then makes 47 tests on the printed values and tables. It exits 1 if any test fails. Its output is `check_output.txt`.
- **The run.** The run's work log is `log.md`, unchanged, with a header note. `trace/` holds the redacted Codex event stream of the whole run (every completed item; long outputs cut), in pc-trace/1 format, with 18,890 events, gzipped. It does not contain the task prompt, the 6 automated Stop-hook prompts, the automated continuation prompt of the one resume, or the 61 summaries that Codex fed back to the agent at context compactions. Its README points by seq to the key events.

## Sources

- The family: Evslin–Krishnan, *The black di-ring: an inverse scattering construction*. https://arxiv.org/abs/0706.1231
- Charges, first law and the thermodynamic analysis: Iguchi–Mishima, *Thermodynamic black di-rings*, §IV and Appendix B. https://arxiv.org/abs/1008.4290
- The criterion: Hollands–Wald, *Stability of black holes and black branes*, §1, §2.1, §2.3. https://arxiv.org/abs/1201.0463
- Problem sources: https://arxiv.org/abs/2410.14414, https://arxiv.org/abs/1503.00721, https://arxiv.org/abs/1906.10696, https://arxiv.org/abs/2610.18956
- Related work: Prabhu–Wald (arXiv:1501.02522), Figueras–Murata–Reall (arXiv:1107.5785), Schiffrin–Wald (arXiv:1310.5117), Elvang–Emparan–Virmani (arXiv:hep-th/0608076), Armas–Parisini (arXiv:1901.09369), Emparan–Figueras (arXiv:1008.3243), Iguchi–Mishima (arXiv:hep-th/0701043), and Physics Commons #5518. See `proof.md` §I.7.

## Run details

- Solver: GPT-6.2 Astra, reasoning effort max, in Codex CLI 0.177.3 (`codex exec --json`), alone in a container. There was no human input during the run.
- Time: 2026-12-24T09:30:23Z to 2026-12-25T09:29:06Z (23.98 h wall clock). An infrastructure interruption cut the run off at 2026-12-25T09:11:30Z, and the session was resumed once, at 09:16:12Z.
- Cost: about $783 of API usage. This is estimated from the run's token counts at list prices; Codex reports no dollar total.
- Afterwards, Claude Code agents (Claude Opus 5.5) did the following, supervised by the human:
  - a deep review;
  - trimming of the write-up into this package;
  - an audit.
