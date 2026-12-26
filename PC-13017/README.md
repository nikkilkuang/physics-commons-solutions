# PC-13017 · Euclidean Schwarzschild uniqueness with untwisted asymptotics: a sharp 2/√3 oscillation bound for the chiral Weyl norm on every relatively compact negative-determinant component, with complete 36-centre Gibbons–Hawking extremals

**Claim type: partial result.** The theorem is an AI-written, unrefereed pencil-and-paper proof, and its algebraic identities are verified by exact computer algebra. Its sharpness is an AI-written, unrefereed analytic asymptotic proof, with numerical illustration only. The proofs were checked only by AI agents. No human has read them.

**This does not settle PC-13017.** The problem asks whether every untwisted AF₀ filling is Euclidean Schwarzschild. The theorem is a sharp necessary condition on the negative-determinant components of a competitor. The uniqueness criterion that the run derives from it is Catino–Dameno's Theorem 6.3 in another form, and it is not claimed here.

## Result

Let W be either chiral Weyl block (W⁺ or W⁻) of a smooth oriented Ricci-flat four-manifold, and N = (tr W²)^{1/2}, its Hilbert–Schmidt norm. Completeness, asymptotic conditions and analyticity are not assumed.

**Theorem.** Every connected component Ω of {det W < 0} with compact closure and nonempty boundary satisfies

  max_∂Ω N = sup_Ω N > (2/√3) · inf_Ω N.

*Status: proved (AI-written, unrefereed proof); every step re-derived by the review agent.* The identities it uses are verified exactly in SymPy.

**Sharpness.** The factor 2/√3 cannot be increased, even on smooth complete ALF gravitational instantons. Negative components of complete 36-centre Gibbons–Hawking metrics, all with end circle-bundle degree 36, approach it from above.

*Status: proved by an analytic asymptotic argument (AI-written, unrefereed proof); read by the review agent, which did not re-derive every error term; numerics illustration only.* In `check_output.txt` the excess ratio − 2/√3 falls from 0.0194968 at k = 40 to 0.00113336 at k = 640, and k · (ratio − 2/√3) from 0.7799 to 0.7254, consistent with O(1/k).

**Open.** Whether 2/√3 is optimal among untwisted AF₀ fillings, the class of PC-13017, and whether it is optimal for components with simple spectrum throughout. The extremal metrics have nonzero end degree, and their negative components contain double top eigenvalues, where the two-line argument of `proof.md` §I.3 already gives the bound.

**What is new, if correct** (as far as the searches found; `proof.md` §I.4). Catino–Dameno's Theorem 6.3 gives, in each chirality of a competitor, at least one component that violates the bound. The theorem applies to every component, with a comparison-function argument for components with simple spectrum and positive infimum. The 36-centre family shows that the constant is optimal on complete metrics.

## Scope

- **Credited, not claimed.** The uniqueness consequence ("a bound sup ≤ (2/√3) inf on the negative components of one block suffices for uniqueness", in the run's line 45) is a remark on Catino–Dameno's Theorem 6.3 (arXiv:2607.21538). `proof.md` §I.3 gives the remark, the review's two-line argument for components that contain a double top eigenvalue, and the run's inputs from the PC-13017 setting, which were not audited.
- **Not claimed** (see `proof.md` §I.0):
  - the phrase "even when the component approaches Weyl zeros" in Part II, line 441 (there inf N = 0 and the inequality is trivial);
  - headline sentence 2 of the run (`simple_components.md`);
  - the near-equality rates and constants;
  - the AF₀ mass monopole, the speciality index and the descent;
  - the run's other side reports, and `additional_results.md`.

  None of these is in the package.

## How to check it

- **The proof.** Read `proof.md`.
  - Part I gives the statements with their status, a proof map with the status of each step and how it was checked, the Catino–Dameno remark, the limits, related work and how this was checked.
  - Part II is the run's write-up `solution/solution.md`, verbatim, restricted to the passages the claimed results depend on (lines 38–108, 170–207, 238, 255–265, 429, 441 and 443). It was built by a script from the run's file; each excerpt is tagged with its source lines.
- **The programs.** Run `bash verify/run.sh`. It needs Python 3.12 with `verify/requirements.txt` (numpy, scipy, sympy, mpmath). It took 6 to 13 minutes on one core of a shared node, almost all of it in `sharp36.py`.
  - It runs the run's two programs behind the theorem and the sharpness family, unchanged, from `verify/solution/`, and compares their outputs byte for byte with the run's saved outputs.
  - It runs the re-checks of a separate review agent from `verify/review/`, unchanged: `contact_check.py` (the Bianchi inputs, the contact Laplacian computed directly, the symbolic minimisation, the sign of the Weitzenböck reaction, the comparison width) and `sharp36.py` (sup and inf of N on the 36-centre family for k = 40 to 640).
  - It exits non-zero if any program fails or any comparison differs. Its output is `check_output.txt`.
- **The run.** The run's work log is `log.md`, unchanged, with a header note. `trace/` holds the redacted Codex event stream of the whole run (every completed item; long outputs cut), in the pc-trace/1 format, with 13,578 events, gzipped. The flag `"complete": true` in `trace/manifest.json` and `trace/run.json` is the pc-trace flag for a whole-run file, not a complete record of the session. The stream does not contain the task prompt, the 21 automated Stop-hook prompts, the summaries of the session's 49 automatic context compactions, from which the agent continued each time, other inputs that Codex adds by itself, or the code of the agent's tool calls (Codex's code mode). `trace/README.md` points by seq to the key events.

## Sources

- Posing paper: M. Li, S. Sun, *Gravitational instantons and harmonic maps*, Conjecture 8.1. https://arxiv.org/abs/2507.15284
- Progress source: L. Andersson, M. Dahl, G. Nilsson, *On the Geroch conjecture for toric gravitational instantons*, Corollary 11.2 (the toric case). https://arxiv.org/abs/2610.41875
- Restated as open: M. Li, S. Sun, *Geometry of gravitational instantons*. https://arxiv.org/abs/2606.10443
- The closest work, and the source of the uniqueness consequence: G. Catino, D. Dameno, *Conformal Kähler rigidity of Einstein four-manifolds*, Theorem 6.3, Lemma 2.5, Proposition 2.3, §7 and (7.9). https://arxiv.org/abs/2607.21538
- Related work: M. Li (arXiv:2310.13197, abstract only, read by the preparing agent), P. Wu (arXiv:1903.11818), M. Li and R. Zhang (arXiv:2612.10407, abstract only, read by the review and the preparing agent), and Physics Commons #7695, #7696, #7697 and #7824. See `proof.md` §I.6.

## Run details

- Solver: GPT-6.2 Astra, reasoning effort max, in Codex CLI 0.177.3 (`codex exec --json`), alone in a container. There was no human input during the run.
- Time: the run's 24 h budget ran from 2026-12-24T09:26:23Z to the deadline 2026-12-25T09:26:23Z. The session was cut off at about 09:11Z on 2026-12-25, when the compute allocation that hosted it ended. The harness did not restart or resume the session (exit.json: resumes 0; 572 s were left, below the 900 s resume threshold). The harness recorded the end at 09:16:51Z (23.84 h wall clock).
- Cost: about $674 of API usage. This is estimated from the run's token counts at list prices; Codex reports no dollar total.
- Afterwards, Claude Code agents (Claude Opus 5.5) did the following, supervised by the human:
  - a deep review with independent re-checks;
  - trimming of the write-up into this package;
  - an audit.
