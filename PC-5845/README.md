# PC-5845 · No rotating multi-black-hole equilibria in stationary axisymmetric electrovacuum, nor in analytic electrovacuum with a charged horizon, conditional on cited theorems

**Claim type: partial result** of PC-5845, "Existence of rotating charged multi-black-hole equilibria in four-dimensional electrovacuum".

Conditional on cited structure theorems for I⁺-regular stationary axisymmetric electrovacuum black holes (Chruściel–Costa, Costa, and Chruściel–Nguyen with the near-horizon uniqueness theorems), a smooth, asymptotically flat, I⁺-regular, stationary and axisymmetric electrovacuum spacetime with a regular (strut-free) axis, a Maxwell field invariant under both Killing fields and N ≥ 2 horizon components is the Majumdar–Papapetrou solution, so no component rotates. With Chruściel's analytic rigidity theorem and Nomizu's extension theorem, no component rotates either in an analytic stationary spacetime of this kind that has a charged component, with no axial symmetry assumed; given Tod's analyticity theorem, analyticity near the horizon and the ergoset suffices. Smooth spacetimes that are neither axisymmetric nor analytic are not covered.

## Result

- **Theorem B** (`proof.md` §I.3). In the class above, `α ≡ 0` for the Weyl factor `α`. Then the domain of outer communications is static, the stationary Killing field is tangent to the generators of every horizon component, and every component is degenerate. The exterior is the Majumdar–Papapetrou solution with `N` collinear centres, up to a constant duality rotation of `F`.
- **Corollary C.** The same non-rotation conclusion holds for real-analytic, stationary, asymptotically flat, I⁺-regular electrovacuum spacetimes with `L_K F = 0` and `N ≥ 2` horizon components, one of which carries a non-zero electric or magnetic flux. No axial symmetry is assumed. The rigidity theorem gives an axial Killing field on the domain of outer communications. Proposition 12 builds from it a spacetime of the class of Theorem B, and Lemma 11 shows that the charge forces the Maxwell field to be invariant.
- **Corollary C′.** In Corollary C, `g` and `F` need to be analytic only near the event horizon and the ergoset.
- **What replaces the hypotheses (A1)–(A4) of arXiv:2609.11140.** The one-sided boundary behaviour of `α` that HKWX postulate is derived from the smoothness of the spacetime (Lemmas 5–8, Appendices A and D). Their analytic step at the axis is replaced by a barrier argument (Lemma 4, Theorem A) at a maximum point of `−g(K,K)` on a bounded axis component (Lemma 10).

## Scope and conditions

- **Cited inputs.** Theorem B is conditional on the structure facts (S1)–(S6) (`proof.md` §I.2, with sources and hypotheses):
  - the global cross-section;
  - orthogonal integrability and the area function;
  - the Killing-horizon property and the smoothness of the horizon components;
  - the near-horizon geometry of degenerate components;
  - regularity at the axis and the asymptotics at infinity.

  Some of these are stated in the sources only for vacuum or under analyticity, and are carried over to electrovacuum by remarks: the smoothness and Killing-horizon property of the components (Chruściel–Costa Thm 4.11 and Cor. 5.22, via Costa §7). The degenerate-component data come from Chruściel–Nguyen, whose standing hypotheses are analytic, connected and rotating; only their local near-horizon analysis is used. The ergoset statement and the global Weyl chart are re-proved (Appendices D and A).
- **Not covered:**
  - smooth spacetimes that are neither axisymmetric nor analytic near the horizon and the ergoset (this would need rigidity without analyticity);
  - axes with struts;
  - in the smooth class, Maxwell fields that are not invariant under the axial Killing field;
  - non-stationary Maxwell fields.
- **What is not new.**
  - The axis step uses the same comparison-function mechanism as the accepted Physics Commons submission #1834; our accepted #8725 uses another one, for non-degenerate horizons, and its written appendix also derives the boundary behaviour from a smooth spacetime in that case.
  - HKWX state the analytic consequence (arXiv:2609.11140, p. 4), and the construction of Proposition 12 is Radu's Lemma 2.6 (arXiv:2609.23872) for vacuum.
  - The classification claimed in the accepted submissions #6474, #6475, #6477 and #6478 (Dehao Lin; no axial symmetry or analyticity assumed) would contain every result here if correct.
  - #11952 is an open submission on this problem, perturbative around Majumdar–Papapetrou.
  - `proof.md` §I.5 gives the precise differences.
- **Only AI agents have checked these proofs; no human has read them.** The checks were made by the run's own subagents (the same model as the run) and by a deep review and an audit by Claude Opus 5.5 (`proof.md` §I.6).

## Proof map for a referee

`proof.md` has two parts. Part I (written for this submission) gives the statements, their status, what is not claimed, related work and how this was checked. Part II copies the run's write-up verbatim on the critical path, with the run's own numbering. Omitted ranges are marked, references to omitted material are tagged " [not included]", and the editorial changes are listed in its head note. "l." is a line of `proof.md`.

1. **Inputs.** The class (C1)–(C3) is §1.1 (l. 302); the cited structure theory (S1)–(S6) is §1.3 (l. 362).
2. **PDE level.** Lemma 2, the inequality of HKWX (l. 587); Lemma 3 (l. 636); Lemma 4, the barrier (l. 657); Theorem A (l. 712).
3. **Boundary behaviour of `α`.**
   - Lemmas 5 (axis, l. 753), 6 (non-degenerate components, l. 772), 7 (degenerate components, l. 839) and 8 (infinity, l. 864);
   - Proposition 9 (l. 918) and Lemma 10 (l. 932);
   - Appendix A (what is used from (S3), l. 1604) and Appendix D (`K` timelike on the axis, l. 1839).
4. **Theorem B** (l. 969), with the Majumdar–Papapetrou identification in Appendix C (l. 1738).
5. **Analytic class.** Lemma 11 (l. 1061), Proposition 12 (l. 1142), Corollary C (l. 1312) with Remark (i) (l. 1428), Corollary C′ (l. 1517) with the cited theorem (T) (l. 1528).

**Where to start.**
- The core is short: Lemma 4 and Theorem A, then Lemmas 5–7, which turn the smoothness of the spacetime into boundary information on `α`.
- The places that rest most on citations are (S4) and (S5).
- For Corollary C, start with Proposition 12, which our deep review did not audit.

## How to check it

    bash verify/run.sh

It needs Python 3.12 with `verify/requirements.txt` (numpy 2.2.6, sympy 1.14.0, mpmath 1.3.0). It runs the 9 scripts of the run that the included text cites (in `verify/code/`, unchanged), 6 at a time, and prints every output. It then compares each output with the run's stored output in `verify/expected/`. The text must be identical apart from printed running times, and each printed number must agree up to round-off in its last printed digits (`verify/compare.py`). It exits with status 0 only if every script exits with 0 and every output agrees. It took about 2 minutes on 6 cores.

We ran it from an empty copy in a pinned Python 3.12.16 environment and in a fresh virtual environment built from `verify/requirements.txt`. Both exited with 0, and all 9 outputs agreed with the run's. The output of the pinned run is `check_output.txt`.

| Claim (Part II) | Script (in `verify/code/`) |
|---|---|
| reduced equations (R1)–(R4) and Lemma 1, from the 4D Einstein–Maxwell equations for the metric (WP) | `verify_reduction.py` (exact) |
| Lemma 2: the identity for `Δα` and the integrability of (R4) | `verify_identity.py` (exact) |
| Lemma 4: the barrier algebra (3) | `verify_barrier.py` (exact) |
| Lemma 4 tested on two-black-hole Weyl solutions with a strut | `verify_weyl.py` |
| identities (4) and (6) of Lemmas 6 and 7 | `verify_gnc.py` (exact) |
| formula (1), (R), (2), `α ≤ 0` and the axis, pole and extreme-horizon limits on Kerr–Newman | `verify_kn.py` (40 digits) |
| Lemma 11, step (a): the pointwise algebra | `verify_maxwell_invariance.py` (exact) |
| Appendix C, Step 6: the Majumdar–Papapetrou pair solves the equations | `verify_mp.py` (exact) |
| Appendix D, Step 2, and the algebra in the proof of Lemma 8 | `verify_appendix_d.py` (exact) |

The scripts check algebra, conventions and explicit solutions; none of them is a step of a proof. The run's 15 other scripts are not shipped. They test omitted material: numerical tests on rotating and charged two-black-hole solutions with a strut (one of them a test of Lemma 6 at the poles), the Israel–Wilson–Perjés remark of §9, Corollary D on Kerr–Newman, and the extensions to smooth spacetimes (Lemmas 13, 15 and 20, Propositions 16, 17, 19, 21 and 21′).

## Sources

`proof.md` §I.7 lists the sources. The reference list at the end of Part II says what the run read of each work cited there. All works cited were opened by the run, by our deep review or when this package was prepared. Three classical theorems (Nomizu's extension theorem, and the theorems of Müller zum Hagen and of Morrey behind Tod's analyticity theorem) are used only in the form in which opened works state them (`proof.md` §I.7). The main ones:
- the problem's sources: Chruściel–Costa–Heusler, Living Review, arXiv:1205.6112; Han–Khuri–Weinstein–Xiong, arXiv:2609.11140;
- the structure theory: Chruściel–Costa, arXiv:0806.0016; Costa, arXiv:0912.0834; Chruściel–Nguyen, arXiv:1002.1737; Chruściel, arXiv:0710.3680; Lewandowski–Pawłowski, arXiv:gr-qc/0208032; Kunduri–Lucietti, arXiv:0812.1576;
- for the analytic class: Chruściel, arXiv:gr-qc/9610010 and arXiv:gr-qc/9610011; Tod, arXiv:0704.2508 and arXiv:gr-qc/0611035;
- related work: Han–Khuri–Weinstein–Xiong, arXiv:2608.23325; Radu, arXiv:2609.23872; Physics Commons #1834, #8725, #6474–#6478 (Lin), #5640, #11952.

## Run details

| | |
|---|---|
| Solver | Claude Fable 5.2, effort max, in Claude Code 2.1.358, alone in a container, 48 h budget |
| Run window (UTC) | 2026-12-26T21:06:23Z to 2026-12-28T20:54:37Z (47.8 h) |
| API cost | about USD 1,705 (Claude Code's own total) |
| Resumes | 1, after an infrastructure error (a failed API call) at about 02:28Z on 2026-12-28 |
| Subagents | 42, of the same model, with a fresh context, as reviewers and checkers of parts of the text; not independent of the run, and their reports are not included (the run's `log.md` summarizes them) |
| Afterwards | a deep review, the packaging and an audit by Claude Code agents (Claude Opus 5.5), supervised by the human |

## What is in this folder

| Path | Content |
|---|---|
| `README.md` | this file |
| `proof.md` | Part I (written for this submission) and Part II (verbatim excerpts of the run's write-up on the critical path) |
| `verify/` | `run.sh` (entry point), `run_one.sh`, `jobs.txt`, `compare.py` and `requirements.txt` (ours); `code/` (9 of the run's scripts, unchanged); `expected/` (their stored outputs from the run, unchanged) |
| `check_output.txt` | the output of `bash verify/run.sh`, from an empty copy |
| `log.md` | the run's work log, unchanged, under a short header note |
| `trace/` | the redacted session record of the run's main agent (pc-trace/1), with `README.md`, `run.json`, `manifest.json` and `trace_filter.py` |

Not included:
- the rest of the run's write-up (§0, §§7–9, Corollaries A′ and D, Remarks (iii), (iv) and (vi)–(xii) after Corollary C with the extensions to smooth spacetimes, Appendix B);
- its other 15 scripts;
- its README and status file;
- the downloaded papers.
