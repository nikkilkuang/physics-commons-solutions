# PC-980 · Maxwell fields on exactly extremal Kerr: bounded energy and inverse-time decay on r ≥ M+δ for all azimuthal modes

**Claim type: full solution.**

## Result

The setting:
- exactly extremal Kerr, |a| = M;
- smooth constrained Maxwell data on a stationary spacelike slice that crosses the future horizon and agrees with Boyer–Lindquist t near infinity;
- the stationary field with the data's electric and magnetic charges subtracted;
- the data norm W₂₉(f) = Σ_{h≤29} M^h ‖(1+r/M)^h ∇^h f‖_{L²}.

For every δ > 0, on X_τ = S_τ ∩ {r ≥ M+δ},

  sup_τ [ E_{X_τ}(PF)^{1/2} + (1+τ/M) ‖PF‖_{L^∞(X_τ)} ] ≤ C_{M,δ} k⁻² W₂₉(f).

Here P = I with k = 1 gives the full field, and P = P_{|m|≥k} keeps the azimuthal modes |m| ≥ k. All azimuthal modes are allowed, with an explicit k⁻² tail.

The decay statements:
- The slice-normal energy is bounded. It does not decay on these slices, because outgoing radiation keeps its energy at growing radii.
- The field decays pointwise like (1+τ/M)⁻¹.
- The local energy, with weight (1+r/M)⁻⁴, decays like (1+τ/M)⁻².

This is estimate (R15) of the run.

## Scope

- **Nothing is claimed on or near the horizon.**
- The constants are not explicit. They depend on δ and on the foliation, and may blow up as δ → 0.
- There is no uniformity as |a| → M.
- The derivative order 29 suffices; it is not claimed to be optimal.
- No sharpness of the rate is claimed.

## How to check it

- **The proof.** Read `proof.md`, starting with its proof map (§I.0).
  - Part I states the result and its limits, and compares with prior work. Its proof map gives the status of each step. It names the three steps that carry the main difficulty: the mode-uniform real Green bound (R3), the threshold matching, and the causal identification. A targeted audit agent found these three steps proved with routine gaps, which Part I lists; it did not cover §§4–7. In revision 1 these gaps are written out in Appendix A at the end of Part I (checked afterwards by a separate audit agent). The result also rests on §§4–7.
  - Part II is the run's proof, verbatim: §§0–7 of its manuscript and the eleven linked sections of its supporting notes.
- **The programs.** `bash verify/run.sh` runs the quick mode, in about 4 minutes. Its output is `check_output.txt`.
  - A. It runs the run's own checks on the critical path and compares them with the run's stored transcripts.
  - B. It runs independent checks written by a separate review agent: the algebraic identities of §§2–3, and a numerical test of (R3) at m = 2 and 8.
  - C. It runs the numerical test of (R3) written by the targeted audit agent, at m = 1, 2, 4, 8.
  - D. (revision 1) It runs the checks of Appendix A: identities, constants and examples.
  - `bash verify/run.sh full` also runs test B at m = 32 and 64 and test C on all 1290 cases. It took 15 minutes on 16 cores (`NPROC=12`); with 4 cores expect about 25 minutes.
- **What the programs do not do.** They check identities and finite examples. They do not prove the theorem; the proof is analytic.
- **The run.** The run's work log is `log.md`, unchanged, with a header note. `trace/session.jsonl.gz` is the complete redacted Codex event stream of the run (without the task prompt and the 19 automated Stop-hook prompts; pc-trace/1, 16,325 events, long outputs shortened); `trace/README.md` points to the events in which the result is obtained and first checked.

## Sources

- Posing paper: Benomio and Teixeira da Costa, Theorem 1.2 and Remark 7.3. https://arxiv.org/abs/2512.08917
- Oberwolfach Reports 36/2024, p. 2094, Conjecture 1. https://ems.press/content/serial-article-files/50049
- Inputs:
  - Teukolsky 1973, §§IV–V. https://articles.adsabs.harvard.edu/pdf/1973ApJ...185..635T
  - Teixeira da Costa, mode stability, Definition 2.1 and Theorems 4.1–4.2. https://arxiv.org/abs/1910.02854
  - DLMF §§13.14, 13.19, 5.5. https://dlmf.nist.gov/13.14 · https://dlmf.nist.gov/13.19 · https://dlmf.nist.gov/5.5
- Related work, including the earlier Physics Commons submissions #2643 and #2672 on scalar waves: `proof.md` §I.4.

## Run details

- Solver: GPT-6.2 Astra, reasoning effort max, in Codex CLI 0.177.3 (`codex exec --json`), alone in a container. There was no human input during the run.
- Time: 2026-12-24T09:23:23Z to 2026-12-25T09:11:32Z (23.80 h wall clock).
- Cost: about $846 of API usage. This is estimated from the run's token counts at list prices; Codex reports no dollar total.
- Afterwards: the write-up was trimmed into this package and audited by Claude Code agents (Claude Opus 5.5), supervised by the human. In revision 1 a further Claude Code agent wrote Appendix A of `proof.md`.
