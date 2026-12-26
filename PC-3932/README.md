# PC-3932 · Carter–Robinson uniqueness with Λ ≠ 0: Kerr–(A)dS is locally unique at every subextremal spin among circular stationary axisymmetric vacuum black holes; at zero angular momentum, Schwarzschild–AdS (Tian's method) and, on S²×[0,1], Schwarzschild–dS or Nariai (Tian's theorem)

**Claim type: partial result.** The result is local uniqueness near every subextremal Kerr–(A)dS exterior, plus global uniqueness at zero angular momentum. The zero-spin results rest on the method and the theorem of B. Tian (arXiv:2612.29932, posted 18 December 2026, one week before the run). The proofs are AI-generated and have not been refereed. No human has read them.

**This is not the Carter–Robinson theorem.** Global uniqueness of rotating exteriors (J ≠ 0) remains open for both signs of Λ.

## Result

The class is (A1) of `proof.md` with Λ ≠ 0. It consists of smooth circular stationary axisymmetric vacuum exteriors (Ric = Λg) with regular axes, compact core and one nondegenerate black-hole bifurcation sphere. For Λ > 0 the other end is a second nondegenerate (cosmological) bifurcation sphere, so only the block between the horizons is treated. For Λ < 0 it is the round global-AdS conformal end.

- **G (local uniqueness; the run's Theorem G).** Take any subextremal positive-mass Kerr–de Sitter exterior, or any subextremal Kerr–AdS exterior with |a| < L. It has a neighbourhood that contains only Kerr–(A)dS exteriors. They are fixed by horizon area and angular momentum. Status: proved, AI-generated and unrefereed; steps 4 and 6 are compressed (see below).
  - The neighbourhood is in a marked smooth topology: axes, ends and the period of the axial field are marked, up to rigid rotations and time scalings.
  - Its size depends on the reference and is not given.
  - No differentiable-family hypothesis is made.
  - For Λ > 0 near Schwarzschild–dS (small spin) this was known, without symmetry assumptions: Hintz–Vasy (arXiv:1606.04014, §1.2) and Hintz (arXiv:1702.05239, Theorem 1.1 and §1). What G adds in dS, if correct, is the spins outside that range, in the circular class. See "Scope".
  - For Λ < 0 near Schwarzschild–AdS (small spin), except at the critical radius r_b = L/√3, the case is not claimed as new. Chruściel–Delay–Klinger (arXiv:1710.07597, Theorem A; arXiv:1708.04947, Theorem 4.1) prove the non-degeneracy and give the non-rotating case, by the method that G's step 6 uses. See "Scope".
- **B (Λ < 0; the AdS part of the run's Theorem B).** Zero Komar angular momentum forces Schwarzschild–AdS. Status: proved, AI-generated and unrefereed.
  - No spherical symmetry is assumed. There is no bound on the surface gravity and no closeness assumption.
  - The proof adapts Tian's static axisymmetric method for Λ > 0 to the round AdS end.
- **C (Λ > 0; a corollary of Tian's Theorem A).** Suppose the spatial section is S²×[0,1] with the standard axial action. Zero angular momentum gives staticity. Tian's Theorem A then gives Schwarzschild–dS or the static Nariai patch, and unequal horizon areas give Schwarzschild–dS. This is Tian's theorem plus a classical step, and it is not new. Status: conditional on Tian's Theorem A.

The run's Theorems A and F are used in the proofs as dependencies. They are not separate claims.

## Scope

- **Not claimed:**
  - the run's Theorems C, D, E and H–T;
  - the static Nariai neighbourhood;
  - `research_notes.md`, the run's earlier manuscript;
  - the counts in the run's `status.json`.

  See `proof.md` §I.4.
- **Relation to Fang (arXiv:2509.05789).** Fang's Theorem 2.4 gives a rotational Killing field from Mars–Simon smallness near the horizons, and his Remark 2.5 says this does not give Kerr–dS. Result G does not close that gap. Its hypothesis is marked smooth closeness in the class (A1), not Mars–Simon smallness, so G together with Fang's Theorem 2.4 does **not** give Kerr–dS.
- **Relation to Hintz–Vasy (arXiv:1606.04014) and Hintz (arXiv:1702.05239).**
  - Hintz–Vasy, §1.2, state that Kerr–dS spacetimes are the unique stationary solutions near Schwarzschild–dS. Closeness is in the Sobolev norms of their Theorem 1.4, on initial data on a hypersurface extending slightly past both horizons.
  - Hintz, Theorem 1.1, proves the Einstein–Maxwell version near Reissner–Nordström–dS, for solutions C^m-close on a region extending past both future horizons. He remarks in §1 that the argument, with Hintz–Vasy, proves the uniqueness of slowly rotating Kerr–dS.
  - Both assume stationarity only, with no axisymmetry or circularity, and both need small spin. G's closeness is on the exterior closed by its two bifurcation spheres. We have not checked whether either closeness implies the other, and we do not claim the small-spin case on that ground.
  - Both papers are for Λ > 0.
- **Relation to Chruściel–Delay–Klinger (arXiv:1710.07597 and arXiv:1708.04947).**
  - arXiv:1710.07597, Theorem A: the Wick-rotated Schwarzschild–AdS metric is non-degenerate (the TT-gauge-fixed linearized Einstein operator has no L² kernel) at every mass except one critical mass, which corresponds to r_b = L/√3.
  - arXiv:1708.04947, Theorem 4.1: near such a metric, stationary vacuum black holes with the seed's boundary lapse and metric and a small boundary twist exist and are unique among nearby ones, with no symmetry assumption. Their horizons are generated by the Killing field that is timelike at infinity (§5). The method, an implicit-function argument for complex Wick-rotated metrics, is the one step 6 of G uses.
  - Seen from a rotating horizon generator, the round AdS end of G is not of their form, so Kerr–AdS with a ≠ 0 is not among their solutions with a Kottler seed. For a non-rotating horizon they give the uniqueness of Schwarzschild–AdS among nearby black holes with the same boundary data.
  - We expect the small-spin AdS case of G near Schwarzschild–AdS with r_b ≠ L/√3 to follow by their method. They do not state it, and we do not claim it as new. What G adds in AdS, if correct, is the larger spins and the critical radius.

## Where an expert should look

The review found no error. It names two compressed steps of G where a check is most needed:
- **Step 4**: the extension of the gauge field V₀ at the axes, horizons and infinity, and the exchanged-block recursion. These are Part II, lines 826–860 of the run's manuscript.
- **Step 6**: the AdS Fredholm and gauge argument (G7)–(G10), for a Wick-rotated complex metric, at lines 892–961.

The AdS linear step is imported from Graf–Holzegel (arXiv:2205.02801, Theorem 1.8(2a)). `proof.md` §I.0 gives the status of every step.

## How to check it

- **The proof.** Read `proof.md`, starting with its proof map (§I.0).
  - Part I gives the statements, the status of each step, the limits, related work and how this was checked.
  - Part II is the run's manuscript, verbatim, restricted to the critical path. It was rebuilt by a script from the run's file (not included). Every excerpt is tagged with its source lines, and every cut is marked.
- **The programs.** Run `bash verify/run.sh`. It needs Python 3.12 with `verify/requirements.txt` and takes a few minutes on one core.
  - It runs eight of the run's check programs, unchanged, from `verify/solution/`, with their three helper modules.
  - It runs the two independent checks of the review from `verify/review/`. One is the sign of the Λ term in the de Sitter Teukolsky identity; the other is the horizon identity (F4) and the moments (G2).
  - It then makes 31 tests and exits 1 if any fails. The output is `check_output.txt`.
  - The programs check algebraic identities and sampled metrics, not the analytic estimates.
  - If `check_axis_criterion.py` fails on another platform, look first at its last PASS group: it uses double-precision tolerances and concerns the omitted moment test (M1)–(M2), not a claimed result.
- **The run.** The run's work log is `log.md`, unchanged, with a header note. `trace/` holds the redacted Codex event stream of the whole run (every completed item; long outputs cut; pc-trace/1, 14,706 events, gzipped). It does not contain the task prompt or the 19 automated Stop-hook prompts. Its README points by seq to the key events.

## Sources

- Problem sources:
  - A. J. Fang, *On the uniqueness of Kerr–de Sitter spacetimes*, §1.2.2. https://arxiv.org/abs/2509.05789
  - D. Katona, J. Lucietti, *Uniqueness of the extremal Schwarzschild de Sitter spacetime*. https://arxiv.org/abs/2309.04238
- B. Tian, *Uniqueness of axisymmetric static triples on S²×I*, Theorem A. https://arxiv.org/abs/2612.29932
- Related work, in `proof.md` §I.7:
  - McCormick (arXiv:2612.13691), Casals–Teixeira da Costa (arXiv:2105.13329), Hintz–Petersen–Vasy (arXiv:2508.06620), Hintz–Vasy (arXiv:1606.04014), Hintz (arXiv:1702.05239) and Chruściel–Delay–Klinger (arXiv:1710.07597, arXiv:1708.04947);
  - Graf–Holzegel (arXiv:2205.02801), Chruściel–Simon (arXiv:gr-qc/0004032), Harvie–Wang (arXiv:2509.18026) and He–Cao–Fang–Jing–Wu (Class. Quantum Grav. 37 (2020) 245004);
  - Physics Commons #1038, #8579, #8612, #5538 and #1931.

## Run details

- Solver: GPT-6.2 Astra, reasoning effort max, in Codex CLI 0.177.3 (`codex exec --json`), alone in a container. There was no human input during the run.
- Time: 2026-12-24T09:00:32Z to 2026-12-25T08:59:53Z (23.99 h wall clock).
- Cost: about $729 of API usage. This is estimated from the run's token counts at list prices; Codex reports no dollar total.
- Afterwards, Claude Code agents (Claude Opus 5.5) did the following, supervised by the human:
  - a deep review;
  - trimming of the write-up into this package;
  - an audit.
