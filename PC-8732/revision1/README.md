# Revision 1 of PC-8732: the stationarity step of Step 4 / Theorem 9

This folder answers the maintainers' request of 2026-12-28 in issue #11439: "Please write out the stationarity step in the lower bound after the Page time (Step 4 and Theorem 9 in proof.md), for example through the offset-averaging argument you propose or any other complete argument, stating the packet basis, why the averaged second moments are then fixed by your assumptions, and how boundary and error terms stay o(S₀), and then update the bound, its constant and its status labels to match what is proved."

The argument was written by a second autonomous run of Claude Opus 5.6 (run details below). It is section II.3 of `../proof.md`, and the changes that follow from it are made in Part I, II.1 and II.2 of `../proof.md`, in `../README.md` and in the issue text. **Only AI agents have checked these proofs; no human has read them.**

## Result

After the Page time u_P,

S(R(u)) ≥ S(R(u_P)) − (1+κ)[S_BH(u_P) − S_BH(u)] − o(S₀),  κ = 0.04255 (unchanged),

for S₀ → ∞ (II.3, (0.2)). Status: proved from assumptions 1, 2, 3 and 5 of the package, in the form of II.3, section 1, and from statements 2 and 3 of A2 (mass and recoil of the hole). κ itself is a floating-point quadrature, as before.

- **A2.** Step 4 places the packets relative to the hole, and Hawking's numbers depend on its mass. So it needs that the mass and the recoil of the hole fluctuate as in Hawking's calculation (statements 2 and 3 of A2, statement 3 also for short times). A2 is a hypothesis of Theorem 9 already, but the short proof of the first version used its statement 3 without naming it.
- **Form of assumptions 3 and 5.** Because the hole recoils, the commutators [f, a*] cannot be exactly numbers. Assumption 5 is used in the form (5) of II.3, section 1: up to an error δ₅ that vanishes for S₀ → ∞, the radiation has the state and the second moments that it would have for commutators that are numbers. Assumptions 3 and 5 are used for packets placed relative to the hole. II.3 prefers to read off the place and the velocity of the hole after each slot, which costs no entropy; for these labels this form is assumed (it is what assumptions 3 and 5 mean for a hole that moves, not the wording of R7), δ₅ → 0 is part of the assumption (estimated at about S₀^{−1/10} in section 1, not proved), and position and momentum of what is left are taken as an exact canonical pair (sections 10 and 13). If place and velocity are read off from the earlier radiation, as the first version did with the place, the form follows from R7 and the causality bound (1.3), with a negligible δ₅, if R7 is read for each value of the label, on the smallest space that contains that state, and applied during whole slots of about S₀^{3/5} r₀, longer than those of the first version; this costs an extra O(S₀^{2/5} ln S₀). The bound is proved for both kinds of labels (II.3, section 10). Either way the proof rests on a restated form of assumptions 3 and 5, which a referee may regard as a change of the hypotheses.
- **Limits.** The result is asymptotic. Every error term is bounded explicitly in terms of S₀, the packet parameters and the errors in assumptions 3 and 5, but these bounds are useful only for periods of about 10⁶ r_h and more (II.3, section 12), that is for ln S₀ above about 4·10⁶. The numbers of the package for holes of finite size stay numerical.

## Where the four parts of the request are answered

Sections of II.3 (= `step4_stationarity.md`):

| request | where |
|---|---|
| the packet basis | section 2: one packet for every time T = 2π/W, with all frequencies of a band of width W and smooth band edges, exactly orthonormal for every offset, (2.1)–(2.3); periods of m packets, P = mT ≤ ¼ r_h ln S₀; offset 0 ≤ s < P, (2.6); slots of length between S₀^{3/5} r₀ and 2 S₀^{3/5} r₀ (section 1) |
| why the averaged second moments are fixed | section 6, Lemma B: the fall of the entropy in a slot does not depend on s, so the bound may be averaged over s; sum over periods and average over s give an integral over all translations within the slot; the second moments are positive and the bound does not decrease when they increase, so the integral may be extended to all times; then only the diagonal ω = ω′ remains, which assumption 3 gives in the form (3a), (1.1); nothing is assumed about the terms with ω ≠ ω′. One lattice alone would leave the terms with ω − ω′ = 2πk/P: in `checks/check_lattice.py`, with emission modulated at the lattice period, the one-lattice bound is 0.97 to 1.03 times the stationary value, depending on s |
| boundary and error terms | sections 7 to 10; collected in section 11 (table "All errors", (11.1), (11.2)); numbers in section 12. Ends of a slot left out of the average only lower N. Waves in no period and waves that straddle a cut: E_tot ((11.2)), o(S₀). Within each period (finite period, tails of the reflection and of the cut, last packets, causality (1.3), B − B^lin ≤ ε₅, commutators that are not numbers via the continuity bound of arXiv:1507.07775 with δ₅): κ_per → 0 as S₀ → ∞. Band edges, other channels and Γ < 2q: κ_par, made small in the parameter limits taken afterwards. The label costs no entropy ((10.2)); the motion of the hole during a slot (about 8 S₀^{−1/10} r₀ rms) is counted in ε₃, ε₅ and δ₅. For S_BH < S₀/50, (0.2) holds trivially |
| the bound, its constant and its status labels | sections 0 and 11 (κ unchanged); the label changes in `changes.md` and in Part I of `../proof.md` |

## Files

| file | content |
|---|---|
| `step4_stationarity.md` | the run's text of the argument, unchanged. II.3 of `../proof.md` is this file, except that two folder names `revision/` in its head are written `revision1/` there |
| `changes.md` | the run's list of the changes in `proof.md`, `README.md` and the issue text, with the old wording quoted from the first version, unchanged |
| `checks/` | the run's scripts for II.3, their outputs (`checks/output/`, as stored by the run), `run.sh`; `requirements.txt` added for these materials |
| `reviews/` | the 16 reports of the run's referees (fresh-context subagents of the same model), unchanged, and `reviews/README.md`, a summary written for these materials |
| `log.md` | the work log of the revision run, unchanged, under a short header note |
| `trace/` | the redacted session record of the revision run's main agent (pc-trace/1), with `README.md`, `run.json`, `manifest.json` and `trace_filter.py` |

**Paths in the run's files.** In `step4_stationarity.md`, `changes.md`, `log.md` and the reports, `revision/` is this folder, `reviews/` is `revision1/reviews/`, and `prior/package/` is the first version of these materials (commit c66ca0c, posted with #11439). `revision/package_changed/` holds the run's versions of `proof.md`, `README.md` and `issue.md` with all changes made; here they are `../proof.md` and `../README.md` (with the edits listed below) and the issue text. The versions of the text that the referees read, the run's `scratch/` and `tools/` folders, its `plan.md` and its `status.json` are not included.

**Edits made in preparing these materials** (in `../proof.md`, `../README.md` and the issue text; the files in this folder are the run's files, unchanged):
- the run's folder names are replaced by those of these materials: `revision/checks/` and `revision/changes.md` by `revision1/checks/` and `revision1/changes.md`, `reviews/` by `revision1/reviews/` (in `../proof.md` §I.6 and in the head of II.3, in `../README.md` and in the issue text);
- `../proof.md` §I.4 gets an item 8 on the form of assumptions 3 and 5 (the text of the second bullet above, taken from the run's `status.json` and `changes.md`), and §I.6 a sentence on what was checked in preparing revision 1;
- `../README.md` gets the run details below and rows for this folder, and the line numbers of its proof map are updated (those of the first version were too small by two);
- the sentence of Theorem 9 on devices that store radiation is bracketed as not claimed and not redone with II.3 (`changes.md`).

## How to run the checks

    cd revision1/checks && ./run.sh

It needs Python 3 with numpy, scipy and sympy (`requirements.txt`: Python 3.12 with numpy 2.2.6, scipy 1.15.3, sympy 1.14.0). It uses no network and no files outside its folder, computes the barrier tables in `data/` on first use (`./run.sh clean` deletes them first), writes `output/check_*.txt`, and prints the last line of each output. It exits with status 0 if all ten end with "ALL CHECKS PASSED". The run reports about 60 s with at most 16 processes.

We ran it from an empty copy of the scripts (no `data/`, no `output/`), with `python3` resolving to a pinned Python 3.12.16 (numpy 2.2.6, scipy 1.15.3, sympy 1.14.0) started with `-I -B` through a small wrapper that adds the checks folder to `sys.path`, without network access (a user namespace without network), on 4 cores. It took 1 min 53 s and exited with status 0; all ten outputs end with "ALL CHECKS PASSED". A second run with the tables that the first one computed gave identical outputs, and a third run with the run's own tables passed, too. Compared with the outputs stored by the run (`checks/output/`), five files are identical in all three runs (`check_constants`, `check_identities`, `check_label`, `check_lattice`, `check_toy_two_channels`). The other five differ in some printed digits of test values and slacks, and every check still passes. The largest differences are in the toy-hole checks: in `check_toy_modulated.txt` "Lemma D: Tr_Q N_H" is 0.124671 here and 0.127039 in the stored file (bound 0.211088), and the "(9.3) … largest" value is −0.0494646 here, −0.0516831 with the run's tables and −0.0493192 stored (bound 0). The tables computed here agree with the run's to about 10⁻¹⁴. So these printed values react at the per-cent level to round-off in the tables and to the floating-point environment (the run used another machine); their margins to the bounds are much larger than these changes. The sensitivity comes from the relative rank cut-off `ev > 1e-13*ev[-1]` in `check_toy.py`, which defines the subspace 𝒬 of the toy hole: with the cut-off 10⁻¹² or 10⁻¹⁴ instead, `check_toy_modulated` gives Tr_Q N_H = 0.120996 or 0.13354 (bound 0.211088) and the (9.3) value −0.0460442 or −0.0576489 (bound 0), and all its checks pass.

What the scripts check, and what not (from the run's README): `check_identities.py`, the identities, by computer algebra; `check_inequalities.py`, every general inequality (Lemmas A, C, D; (2.7), (3.2), (4.5), (7.3), (8.1) to (8.3), (9.2), (9.3)) on random cases, the labels and the sum over the slots on random states of small systems, the waves that straddle a cut in a discrete model of one partial wave, and section 9 for four directions with tilted cuts; `check_lattice.py`, what one lattice leaves open and that the average over the offsets removes it; `check_toy.py`, `check_toy2.py`, `check_toy3.py`, both sides of the inequalities for one slot in exactly solvable holes with the real barrier (one and two channels, emission modulated in time, a hole that is not ideal); `check_label.py`, the label of section 10 for a recoiling hole in a classical Monte Carlo; `check_constants.py`, κ, σ, the error constants and the numbers of sections 1, 9, 10, 11 and 12, with an own barrier solver. They do not check the assumptions, nor the label and the frame of section 10 for a real hole (only the entropy inequalities, the recoil in a classical simulation, and the counting behind them).

## How this was checked

- By the ten scripts above.
- By the run's referees: 16 reports in 12 rounds, all fresh-context subagents of the same model (Claude Opus 5.6) with briefs written by the run, so not independent of the author. Rounds 1 to 5 found gaps; the run repaired them. Rounds 6 to 12 report no FATAL objection and no GAP; some of their MINOR points named sentences that failed as written, and these were corrected. See `reviews/README.md`.
- In preparing revision 1, Claude Code agents (Claude Opus 5.5), supervised by the human, checked by script that the changed `../proof.md`, `../README.md` and issue text follow from the posted first version, `changes.md` and `step4_stationarity.md` (the run's `apply_changes.py` reproduces its changed files exactly, and every inserted piece of text occurs in `changes.md` or in `step4_stationarity.md`), and re-ran the checks. They did not referee II.3.
- The deep review and the audit of the first version have not seen II.3. An audit of revision 1 (Claude Opus 5.5, fresh context, after the preparation) re-derived sections 3 to 11 of II.3 from the assumptions as restated in its section 1 and found no error; it re-ran the checks without network, compared the five references of II.3 with their sources, and did not re-derive the physical estimates of sections 1 and 10 (motion of the hole, accuracy of the label, probability of the labels left out).
- **Only AI agents have checked these proofs; no human has read them.**

## Run details

- Claude Opus 5.6 in Claude Code 2.1.358, effort max, alone in a container (16 CPUs), with internet access (the task allowed only scholarly and software sources and said that network use is audited), on a 24-hour budget, with the posted package and the first run's write-up as read-only input.
- It ran from 2026-12-29T00:36:31Z to 2026-12-29T12:41:05Z (12.1 h) and ended with its own final message. Its first session ended after about 70 minutes in an infrastructure error, before any file was written; it was resumed in the same session.
- It launched 16 subagents, all as referees. The last one was started with the model setting "sonnet", but its session record and its report show that it ran on Claude Opus 5.6, like the others.
- Claude Code's own cost total for the session: about USD 324.
