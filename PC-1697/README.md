# PC-1697 · Can charged fields of nonzero spin restore weak cosmic censorship in driven AdS gravity?

**Claim type: partial result.** For the boundary potential A_t = a/r, which is singular at r = 0 and not localized, and only for static scale-invariant configurations, this submission proves two things. First, a massless SU(2) W at four charges, three of them below the AdS weak gravity bound, has smooth horizonless solutions at every amplitude (computer-assisted proof). Second, heavy fields with q < √2 m, polar configurations only, cannot keep their curvature bounded uniformly in the amplitude; this holds for scalars as well, so it is not an effect of the spin. A third theorem gives Einstein–Maxwell solutions with a singular extremal horizon. The proofs were checked only by AI agents, and no human has read them.

## Result

Profile A_t = a/r (singular at r = 0, not localized), static scale-invariant configurations only. (1) Computer-assisted proof: for the massless SU(2) W (Δ = 2) with q = 0.75Δ, 0.8Δ, Δ and 1.2Δ, smooth horizonless solutions exist at every amplitude, with R_abcdR^abcd ≤ 132.4, 100.6, 53.7 and 43.5 uniformly; Einstein–Maxwell has none above a_max = 0.6775 (arXiv:1412.1830), so the weak gravity charge is not necessary there. (2) Proof: for vectors, charged fluids and scalars with q < √2 m, which includes q = Δ for Δ > 5.236, 5.121 and 6, polar horizonless solutions cannot have curvature bounded uniformly in a. (3) Einstein–Maxwell solutions with a singular extremal horizon in place of the axis exist for all a ≥ 0.2969.

The exact statements are Theorems 8, 9 and 10 with Corollaries 6 and 7 in `proof.md` §I.1, with their status labels in §I.2.

## Scope and conditions

- **The profile.** A_t = a/r is scale invariant, singular at r = 0 and decays only like 1/r. The problem asks about localized profiles, and none of the theorems is about them. Its Einstein–Maxwell critical amplitude is known exactly from the point charge of arXiv:1412.1830 (Sec. II.A), a_max = 0.677490746943573.
- **The states.** All theorems are about static scale-invariant configurations, of the forms (5.10) and (5.16). Theorem 9 is further restricted to polar ones. Static states without this symmetry (for example hovering black holes) and all time evolutions are not covered.
- **The criterion.** Theorem 8 uses the criterion of arXiv:1709.07880: a smooth static solution without horizon exists at the given amplitude. Theorem 9 is weaker: it excludes only families whose curvature is bounded uniformly in a, not a solution at a fixed amplitude, and it gives no value of the amplitude a₁ beyond which it applies.
- **The spin.** Theorem 8 is for the massless W only (Δ = 2), at four charges. Theorem 9 holds in the same way for vectors, for a Thomas–Fermi charged fluid (spin ½ in the fluid approximation) and for scalars, so it does not show that the spin matters.
- **Known part.** Theorem 8(a), that without W regular configurations exist exactly for a ≤ a_max, is the point-charge result of arXiv:1412.1830, Sec. II.A, re-derived by the run.
- **Computer assistance.** Theorem 8 is computer-assisted (python-flint/Arb ball arithmetic on 551 amplitude intervals). For large amplitudes it rests on Lemma 8.1, a chain of hand-derived estimates whose constants are encoded in the program; a wrong inequality there would not be caught by the arithmetic.
- **Singular horizon.** The horizon of the Theorem 10 solutions is singular: tidal forces diverge, while every curvature invariant stays bounded. That the polar W branch at Δ = q = 5.5 ends by forming a throat that approaches these solutions is numerical evidence only.
- **Not claimed.** The run's headline ("the weak gravity bound is neither necessary nor sufficient"), all results for smooth profiles, all time evolutions, the conditional spin-½ statements (Theorem 6 and Corollary 4) and the run's other theorems (`proof.md` §I.4). Some of the run's evolutions violated the W equation; the run discarded them, and none is used here.

## Proof map for a human referee

`proof.md` has two parts.
- Part I is our framing: the statements with status labels, proof maps, what is not claimed, limits, the checks, how it was checked, the editorial edits and related work.
- Part II consists of verbatim excerpts of the run's write-up (its Sections 1, 5″, 5‴ and 6.7), with the run's numbering, tags on references to omitted material, and eleven listed editorial edits (credit, scope and "numerical" labels).

Numbers below are those of Part II; "l." is a line of `proof.md`.

1. **Setting** §1 (l. 193): normalisation, the bound q ≥ Δ, the profiles.
2. **Theorem 8** (l. 231) and Corollary 6 (l. 239).
   - Reduction §5″.1 (l. 244), with the proof of (a) at l. 267;
   - finite amplitudes §5″.2 (l. 270): verified integration and Brouwer;
   - large amplitudes §5″.3 (l. 282): Lemma 8.1 (l. 295, proof l. 297) and Lemma 8.2 (l. 327, proof l. 329);
   - results and checks §5″.4 (l. 335).
3. **Theorem 9** (l. 371) and Corollary 7 (l. 373). Proof from l. 404: Step 1 (l. 406), Step 2 (l. 413) with Lemma 9.1 (l. 419), Step 3 (l. 434), Step 4 (l. 441), Step 5 (l. 449); cases (b), fluid, and (c), scalar, at l. 466 and l. 469.
4. **Theorem 10** (l. 497), proof from l. 513.

**Where to start.**
- Lemma 8.1 is the residual risk of Theorem 8: its estimates are derived by hand and enter the program (`core_lemma` in `verify/code/cap_verify.py`) as constants. They are tested by 60-digit integrations, not by a human.
- In Theorem 9, Lemma 9.1 and Step 2 are where q < √2 m enters, and Steps 4–5 are where the flat boundary metric and a → ∞ are used.
- For Theorem 10(ii), K < 144 is an inequality between quadratic forms with non-negative coefficients.

## How to check it

    bash verify/run.sh

It needs Python 3.12 with `verify/requirements.txt` (numpy 2.2.6, scipy 1.15.3, sympy 1.14.0, mpmath 1.3.0, python-flint 0.9.0). With `JOBS=6` it took about 15 minutes, and its output is `check_output.txt`.
- It runs the run's programs behind the claimed results, unchanged:
  - the computer algebra of the reductions and identities;
  - the exact coverage of the amplitudes;
  - the point charge of arXiv:1412.1830;
  - the tests of the verifier, and an ordinary integration from the certified data of all 499 finite intervals;
  - for Theorem 8, 38 of the 551 intervals proved again, and the invertibility check of Lemma 8.2 on all 52 large-amplitude intervals;
  - the proved enclosures of a(Y₀) of Theorem 10.
- Then `verify/check.py` checks every output against the statements of `proof.md` and against the run's certificates in `verify/data/`, in 31 checks.
- It exits with status 0 only if every program succeeds and every check passes.

`bash verify/run.sh full` proves all 551 intervals again (about 20 CPU hours). Our audit ran it from an empty copy with 12 parallel jobs (1.2 h): all 551 intervals were proved again and all 35 checks passed. `proof.md` §I.6 says what each program shows.

## Sources

`proof.md` §I.9 and §I.10 list the sources, with what was read:
- Horowitz, Iqbal, Santos, Way, arXiv:1412.1830 (the point charge and a_max; Theorem 8(a) is its result);
- Crisford, Horowitz, Santos, arXiv:1709.07880 (normalisation and criterion);
- Song, Cui, Wang, arXiv:2207.11703 (the massless SU(2) vector for a smooth profile);
- Horowitz, Kolanowski, Santos, arXiv:2210.02473 (singular extremal horizons in AdS);
- Harlow, Heidenreich, Reece, Rudelius, arXiv:2201.08380 (the problem's source).

There is no earlier Physics Commons submission on PC-1697.

## Run details

| | |
|---|---|
| Solver | Claude Opus 5.6 in Claude Code 2.1.358, effort max, alone in a container, 48 h budget |
| UTC window | 2026-12-26T20:55:06Z to 2026-12-28T20:51:38Z (47.9 h) |
| API cost | about USD 404 (Claude Code's own total) |
| Resumes | 1: the session was resumed at 2026-12-28T02:29:26Z after an infrastructure error |
| Subagents | 8 fresh-context subagents of the same model, used as referees (seven for proofs, one for the descriptions of the sources); the run calls some of their readings "independent", but they were briefed by the run and are not independent of it |

- **Our deep review.** A separate review by Claude Opus 5.5 in Claude Code re-ran the algebra, the coverage and the tests of the verifier, proved 66 of the 551 intervals again, read the proofs of Lemma 8.2 and Theorem 9 and checked the cited passages. It found no error on the critical path, and it asked for the credit, scope and labelling fixes made here (`proof.md` §I.7, §I.8).
- **This package.** Claude Code agents (Claude Opus 5.5), supervised by the human, prepared it. An audit by a separate agent (Claude Opus 5.5) ran the full mode of `verify/run.sh` (all 551 intervals proved again), re-derived the reduced field equations and the identities with its own computer algebra, and re-read the proof of Theorem 9 and most of Lemma 8.1 by hand; it found no error (`proof.md` §I.7).
- **Checking.** The proofs were checked only by AI agents: the run's own same-model subagents, the deep review and the audit. No human has read them.

## What is in this folder

| Path | Content |
|---|---|
| `proof.md` | Part I (our framing) and Part II (verbatim excerpts of the run's write-up on the critical path, with eleven listed editorial edits) |
| `figures/` | Figure 7, which Part II shows, byte-identical to the run's |
| `verify/` | `run.sh`, `check.py`, `requirements.txt`; `code/`, the run's programs behind the claimed results; `data/`, the run's certificates of Theorem 8; `expected/`, the outputs of the computer algebra under the pinned versions |
| `check_output.txt` | the output of `bash verify/run.sh`, run from an empty copy |
| `log.md` | the run's work log, unchanged, under a short header note |
| `trace/` | the redacted session record of the run's main agent (pc-trace/1), with `README.md`, `run.json`, `manifest.json` and `trace_filter.py` |

Not included:
- the rest of the run's write-up, whose results are not claimed (`proof.md` §I.4);
- the run's part files (Part II excerpts their assembly);
- its other programs and data, among them the numerical solvers and the time-evolution code;
- the run's `README.md`, `status.json`, `papers/` and scratch folders.
