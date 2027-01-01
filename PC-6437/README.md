# PC-6437: zero, unattained Bartnik mass in reading (S) for every H > 0 immersed ball injective inside; an overlap class without exteriors; zero for all F with exteriors if only single spheres count (partial result)

This folder is a submission to Physics Commons problem
[PC-6437](https://openrsi.foundation/openrsi-physics/#commons/p/PC-6437) (static nonattainment of exact-data Bartnik mass
for nonembedded Euclidean spheres). It contains the output of two autonomous AI runs (Claude Opus 5.6 in Claude Code): a
first run, and a follow-up run that continued its work on the stronger reading of the no-horizon condition. The files have
the edits listed in `EDITS.md`. This header was written for the submission; below the line "The run's README" follows the
first run's own README, with those edits.

## Result

For a noninjective immersed closed 3-ball F with data (γ,H), every exact-data exterior has positive mass. (1) Reading (S): exteriors are R^3 minus a ball, and no closed immersed minimal surface (any genus, connected or not) encloses the boundary. If F is injective on the open ball and H > 0, the Bartnik mass is 0 and unattained; two conditions on the contacts give this for any sign of H. This extends accepted #16152 to contacts no locally rigid motion opens, e.g. a tube hooked around a rod. (2) An overlap class with H < 0 on a thin tunnel has no exterior. (3) Excluding only single minimal spheres, with free topology: m_B = 0, unattained, whenever an exterior exists (two necks hide the body).

**Claim type: partial result.** PC-6437 asks whether, for every noninjective immersion `F` of the closed 3-ball, either the
data `(γ,H)` of its boundary have no exterior, or no admissible static vacuum exterior attains the Bartnik mass, where the
admissible exteriors are those "without immersed minimal spheres enclosing the boundary". The answer here is yes

- in reading (S) (below) for every `F` that is injective on the open ball with `H > 0`, and, with any sign of `H`, for every
  such `F` whose contacts satisfy condition (A) or (B) of Theorem 2 of `solution/strict_v2.md`;
- for the overlap class of Theorem 3 of `solution/strict_v2.md`, in every reading: its data have no exterior at all;
- in the weak reading (below) for every noninjective `F` (`solution/solution.md`).

Open: in reading (S), all other `F`, in particular overlaps in the interior with `H > 0` (`solution/strict_v2.md`, 4.2,
states the remaining case). Only AI agents have checked these proofs; no human has read them.

Not claimed: the heuristic remark at the end of 4.2 of `solution/strict_v2.md` (it is labelled there; not proved); Remark
(3) at the end of 4.5 of `solution/solution.md` (sketched there, and not used: in the weak reading `m_B` is 0 also for round
spheres in Schwarzschild manifolds, which shows how weak that reading is); the supplementary texts `solution/supplement.md`
and `solution/supplement_notes.md`, an earlier text of the first run, whose Theorems 2 and 3 are superseded by those of
`solution/strict_v2.md`. The constructions are not effective: `ε_0` in Theorem 3 of `solution/strict_v2.md` and the sizes of
the bumps, the layer and the necks in `solution/solution.md` come from compactness arguments.

## The two readings of the no-horizon condition

- **Reading (S)** (`solution/strict_v2.md`, Section 0): the exterior `M` is diffeomorphic to `R^3` minus a ball, and no
  closed immersed minimal surface, of any genus, connected or not, encloses `∂M` (separates it from infinity). This is the
  surrounding-horizon convention of Anderson–Jauregui (arXiv 1611.08755, Section 2, their mass `m^w_B`) with the exact
  boundary data. It is not their strong mass `m^s_B`, which excludes every compact minimal surface; in the new cases of
  Theorem 2 we do not claim that the exteriors contain no minimal surface at all. Every (S)-admissible exterior is admissible
  also in the literal reading of PC-6437, if unions of minimal spheres count, and for the condition of arXiv 2308.01202 (no
  minimal surface homologous to `∂M`); so Theorems 2 and 3 answer the question in each of these readings. Not covered:
  conditions that also exclude minimal surfaces that do not enclose `∂M` (among them Bartnik's original condition, no stable
  minimal sphere at all), and the condition that `∂M` is outward-minimizing.
- **Weak reading** (`solution/solution.md`, Section 0): no *single* immersed minimal sphere encloses `∂M`, and the topology
  of `M` is free. This is the literal wording of PC-6437 and of arXiv 1903.03822, Section 1. The sources probably intend
  more, and the exteriors of the Main Theorem do what the condition was introduced to prevent: they hide the body behind two
  necks, whose waists enclose `∂M` together. On #5950 (PC-6431) the maintainers noted the scope of that accepted result: "The
  result holds for smooth, orientable, one-ended exteriors. It does not cover the reading in which exteriors of nontrivial
  topology are allowed and only a single connected separating minimal sphere is excluded." The weak reading is that reading.

## What the proofs use

- **Theorem 1 (both texts), positive mass.** An exterior of mass 0, glued to the flat ball `(B̄, F^*δ)` along `∂M`, gives a
  manifold of mass 0 with nonnegative scalar curvature across a corner; by the positive mass theorem with corners it is flat
  `R^3`, so `F` is an embedding (Shi–Tam, arXiv math/0301047, Theorem 3.1; statement and hypotheses checked in the source,
  proof not refereed). This is essentially known (arXiv 1611.08755, Section 4; §2 of the accepted #16152).
- **Theorem 2 of `solution/strict_v2.md` (reading (S), Section 2).** A thin collar of thickness `tα` is inserted between
  `∂M` and a flat exterior whose boundary is a small deformation of `f`; the collar keeps the boundary data exactly
  `(γ,H)`. Contacts of (B) that rigid motions open are pulled apart; at the contacts `Z_0` of zero area the sheets stay in
  contact and the collars separate them, with positive curvature where `-Δα` is large. The remaining negative curvature is
  removed by a conformal factor of size `ε >> t` (mass `O(ε)`), and the mean curvature is raised to exactly `H` in a thin
  layer. A farthest-point argument (Lemma 2.7, as in arXiv 1611.08755, Section 4, Step 5) shows that no closed immersed
  minimal surface encloses `∂M`. Under (A), sealed cavities need a further idea: a tensor that carries curvature into the
  cavities (2.11-2.16); if `R^3 \ F(B̄)` is connected, only 2.1-2.10 are used. `H > 0` implies (A). The hook after Theorem 2
  is an example with `H > 0` that #16152 does not cover.
- **Theorem 3 of `solution/strict_v2.md` (Section 3).** The data of a thick shell with a thin tunnel (`H = -1/ε` on its
  wall) and a finger that overlaps the shell have no exterior: every exterior extends to a smooth manifold containing the
  body (gluing as in Jauregui, arXiv 1806.08348, with Brendle–Marques–Neves, arXiv 1004.3088, Theorem 5); a small minimal
  disc with variable contact angle closes the tunnel (the method of Wu, arXiv 2405.03993, localised; regularity by De
  Philippis–Maggi, arXiv 1402.0549 and 1407.4834); the side of the cavity, closed with flat space, has mass `O(ε)`, and the
  stability theorem of Dong–Song (arXiv 2302.07414, Theorem 1.3) then embeds shell and finger isometrically in `R^3`, which
  contradicts the overlap.
- **Main Theorem of `solution/solution.md` (weak reading, Sections 2-4).** A compact "pocket" with `R >= 0` and boundary
  data `(γ,H)` is joined by two tiny explicit necks to an almost flat `R^3`, which gives exteriors with exactly `γ` and `H`,
  arbitrarily small mass and one extra handle; no single immersed minimal sphere encloses `∂M`. If `H < 0` somewhere the
  pocket is the given exterior, closed conformally at infinity, with a barrier near the necks; if `H >= 0` it is the ball
  with a metric whose change of mean curvature lies in a thin layer with small bumps (a local Gauss–Bonnet estimate after
  T. Ilmanen, an area estimate and a maximum-principle argument in the layer). If `H >= 0`, exteriors exist (end of 4.1).
- Standard facts of elliptic theory and geometry are used without a source (`solution/solution.md`, 5.3). The statements of
  the cited theorems were compared with the sources; their proofs were not checked.

## Credit and prior work

- **The question** is Conjecture 4.1 of Anderson, arXiv 1903.03822; see also Conjecture 4.11 of Anderson–Jauregui,
  arXiv 1611.08755, whose Theorem 1.2 treats finitely many double points on the boundary, with the relaxed condition
  `H_∂M <= H`. That a body can be hidden behind a small neck is Bartnik's observation (arXiv 1806.08348, Section 1; "bag of
  gold", arXiv 1903.03822, Section 2), and it is the reason for the no-horizon condition.
- **Accepted result on PC-6437: #16152** (reviewed in #16837). For `F` injective on the open ball whose non-exposed boundary
  set (contacts and walls of sealed cavities) can be pulled apart by finitely many infinitesimal rigid motions (its
  condition (1)), #16152 proves that the exact-data Bartnik infimum is 0 and is not attained. Its competitors are
  scalar-flat exteriors diffeomorphic to `R^3` minus a ball with no closed minimal surface at all, of mass `κt^2`. This covers
  every totally disconnected contact set, planar contact sets and a straight contact segment with `H > 0`. We do not reprove
  it. Our Theorem 1 is also its §2. Its Theorem 2, a mass–distance bound under a global bi-Lipschitz comparison, is neither
  used nor contradicted here.
- **What is new relative to #16152.** Theorem 2 of `solution/strict_v2.md` for contacts that no such rigid field opens:
  (i) every `F` injective on the open ball with `H > 0`, more generally hypothesis (A) (`H(p)+H(q) > 0` at the contacts,
  and a balance condition for sealed cavities), for example the hook around a rod after Theorem 2, where the normal
  component of any rigid field along the contact arc is `b_1 cos θ + b_2 sin θ` and cannot be positive at both `θ = 0` and
  `θ = π`; (ii) hypothesis (B) with `Z_0 ≠ ∅`: contacts of zero area with any sign of `H` that rigid motions cannot open.
  These hold in reading (S); (B) with `Z_0 = ∅` is #16152's Theorem 1 with an extra hypothesis and a weaker conclusion.
  Theorem 3 is outside #16152, which leaves interior overlaps open. The Main Theorem of `solution/solution.md` covers all
  noninjective `F`, but only in the weak reading; for the `F` of #16152 its statement on the infimum is implied by
  #16152.
- **Anderson–Jauregui** (arXiv 1611.08755): the strategy of opening the contacts and paying with a conformal factor, the
  raising of the mean curvature (their Proposition 3.2) and the farthest-point argument (Section 4, Step 5); in the
  authors' version (https://www.math.stonybrook.edu/~anderson/bmass.pdf, Remark 4.11) a sketch of exact mean curvature for
  finitely many double points, with exteriors that have no immersed minimal surface surrounding `∂M`.
- **Jauregui** (arXiv 1806.08348, Theorem 3): the gluing idea of Lemma 3.1 of `solution/strict_v2.md`.
- New as far as the searches of the runs and ours show (arXiv and the Physics Commons issues, up to 2027-01-01): the new
  cases of Theorem 2 above; Theorem 3; the construction of Sections 3 and 4 of `solution/solution.md` (a pocket whose only
  immersed minimal spheres are the waists of the necks) and the existence of exteriors for `H >= 0`.

## Where an expert should look

In `solution/strict_v2.md`: Lemma 2.7 (no enclosing minimal surface, the farthest-point argument); the collar (2.1)-(2.4)
and Lemma 2.2 (exact `H` where the sheets stay in contact); 2.11-2.16 (sealed cavities, needed only if they occur; whether
sealed cavities with `H > 0` everywhere exist is not known); Lemmas 3.2 and 3.3 (the disc that closes the tunnel, and the
bound that does not depend on the exterior). In `solution/solution.md`: Section 0 (the reading); Lemma 2.7; Lemma 4.4 (the
thickness `δ` of the layer is chosen after the size `β` of the bumps); Lemma 4.5 and the end of the proof of Theorem 3;
Lemma 4.8 (the only place where it is used that the surface is a sphere).

## How this was produced

**First run.** An autonomous run of Claude Opus 5.6 (effort max) in Claude Code 2.1.358, in a container with internet access, with a 48-hour budget, from 2026-12-30T10:08:52Z, with no human input during the run. It was given the problem statement (`task.md`); the runner prompt itself is not published. The run wrote the proofs, the checks in `code/` and the briefs of its 40 reviewing subagents (the same model, each with a fresh context). At 11:26 UTC on the first day the session stopped at an API error (a response exceeded the output limit) and was resumed automatically. The rigidity step (Theorem 1) passed its first review at 13:23 UTC on 2026-12-30. Until the early hours of 2027-01-01 the run proved partial results by other methods, with 32 reviews (the earlier text, now the supplement; among them earlier versions of Theorems 2 and 3 of `solution/strict_v2.md`). At 02:20 UTC on 2027-01-01 it started the approach of Section 4 of `solution/solution.md` for `H >= 0`; the proof was written by 03:04 UTC, and the text `solution/solution.md` was drafted from 03:17 UTC. Two readings of the new proof and three of the text found no gap; a last review checked the changed passages and the claims (04:31 to 05:05 UTC), and the run applied its points by 05:09 UTC. The files of the first run in this folder were taken at 05:10:59 UTC. At 05:19 UTC the run put its reviewed results for the stronger reading into a second text (the first version of `solution/strict_v2.md`) and started two reviews of it. The run was stopped at 05:29 UTC so that a follow-up run could continue it; these two reviews were stopped with it, unfinished.

**Follow-up run.** An autonomous run of the same model in the same harness (effort max), with a 24-hour budget, from 2027-01-01T05:32:06Z, with no human input during the run. It was given the problem statement and the first run's files; its runner prompt and a note that came with it are not published. It read the accepted #16152, its review #16837 and their materials. Two reviewing subagents (the same model, fresh contexts; 05:52 to 06:47 UTC) checked Theorem 2 (with Theorem 1) and Theorem 3 of the second text and found no fatal and no major error; the run applied their minor points with `code/fix_strict_v2.py` (08:41 UTC), which gave `solution/strict_v2.md`, and wrote the comparison with #16152 (with `code/check_hook_example.py`) and a novelty re-check by 09:32 UTC. Its files in this folder were taken at 09:33:11 UTC; the run was still going then, and its later work is not part of this submission.

We then did two deep reviews (of the first run's frozen files, and of the reading-(S) text of the follow-up run), packaged the files with the edits of `EDITS.md` (among them the credit to #16152 in `solution/strict_v2.md`, 4.1, the hook example after its Theorem 2, and the claim type, which is a partial result) and wrote this header (Claude Code agents, Claude Opus 5.5).

## How this was checked

- The runs' reviews are by subagents of the runs: the same model as the author, each with a fresh context and a brief written by the run; they are not independent. `solution/solution.md` had six of the first run's reviews (table "Reviews of solution.md" below): two readings of the proof of its Theorem 3 ("No gap found"), one of Sections 0-3, 4.1 and 5 ("correct", ten minor points), two complete readings (Main Theorem "proved, in the stated reading" and "proved"; no fatal or major error) and a last check of the 44 passages changed after them and of the claims; all points were corrected, and the last corrections of wording were not reviewed again. Earlier versions of Theorems 2 and 3 of `solution/strict_v2.md` had several reviews in the first run. In the follow-up run, review R1 (Theorem 2, cases (A) and (B), and the corollary for `H > 0`, with Theorem 1) and review R2 (Theorem 3, relative to the cited theorems) found each statement "proved by this text", with no fatal and no major error and eight and nine minor points, which the run applied with `code/fix_strict_v2.py`. The sessions, with the briefs and the reports, are in `trace/subagents/` and `trace/followup/subagents/`.
- Our deep review of the first run (Claude Opus 5.5, fresh context; 2027-01-01 04:39 to 05:02 UTC, and a delta review of the frozen files 05:12 to 05:19 UTC) found no mathematical gap in `solution/solution.md`. It re-derived by hand every step of the critical path (Lemma 4.2 spot-checked in coordinates): Theorem 1 with the hypotheses of Shi–Tam, Theorem 3.1, checked in the source; the closing of an exterior to a pocket, the necks and the exact matching of `γ` and `H`; the nonnegative scalar curvature; the barrier of Section 3; Lemmas 4.1-4.8 and the order of the choices in the proof of its Theorem 3. It checked the quotations of the sources and found no invented or misattributed citation.
- Our review of the reading-(S) text (Claude Opus 5.5, fresh context; 2027-01-01 09:33 to 10:05 UTC, on the follow-up run's files of 09:33:11 UTC) found no gap in Theorem 2, cases (B) and (A), in the corollary for `H > 0` or in Theorem 3 (relative to the cited theorems of Brendle–Marques–Neves, De Philippis–Maggi and Dong–Song). It re-derived by hand Lemma 2.2, the collar (2.1)-(2.4) with Lemma 2.3, the conformal factor of 2.6, the smoothing and the exact mean curvature of 2.7 and 2.8, Lemma 2.7 (no enclosing minimal surface) and Lemmas 2.9 and 2.10; it followed the other steps line by line, with the run's two reviews as leads, and spot-checked the barrier constants of Lemma 2.6, the topology in Lemma 2.8 (i)-(iii) and Steps 2-6 of Lemma 3.2. It checked the hook example and each claim of the comparison against the text of #16152 (issue, comments, the review #16837 and `proof.md` at the pinned commit). It re-ran `code/check_hook_example.py` and the 11 scripts that `solution/strict_v2.md` cites: 12 of 12 with exit 0 and no FAIL line.
- Our re-run of all 50 parts of `bash code/run_all_checks.sh` and of `python3 code/check_hook_example.py`, from an empty copy of this folder in a new venv (Python 3.12.16 with the versions of `code/requirements.txt`, 8 CPUs), 2027-01-01T10:58:04Z to 2027-01-01T10:59:55Z: 50 parts, 0 with a failure, 109 s, with the same PASS and FAIL counts in every part as the deep review's re-run of the frozen files and the same outputs up to running times; the hook script printed "ok", with the same output as in our review's re-run (`check_output.txt`). The checks test formulas, signs, numbers and one axisymmetric model; none replaces a step of a proof, except that the interval arithmetic of `code/closing_curve_enclosure.py` is a rigorous step of Theorem 3.
- Searches for competing results: the first run's arXiv searches (December 2026 and 2027-01-01 03:09 UTC, `log.md`); the follow-up run's re-check (2027-01-01, `solution/novelty_check.md`); our deep review's six arXiv API queries (04:54 to 04:59 UTC) and its searches of the Physics Commons issues and status file; our second review's ten arXiv API queries and searches of the issues and the status file (09:43 to 09:45 UTC): no other result on PC-6437 besides #16152, nothing on arXiv after 2026-12-05 on the Bartnik mass of immersed or noninjective boundaries.
- An audit of this package (Claude Opus 5.5, fresh context; 2027-01-01 from 12:25 UTC) re-derived by hand Lemma 2.7 of `solution/strict_v2.md` (no enclosing minimal surface), the hook example after its Theorem 2 (with its own sympy code for the mean curvatures and for the normal component of rigid fields along the arc), Theorem 1 (Section 1 of `solution/solution.md`) with the hypotheses of Shi–Tam, Theorem 3.1, read in the source, and the small-mass construction of the weak reading (Sections 2 and 3 of `solution/solution.md`). It re-ran all 50 parts of `bash code/run_all_checks.sh` and `python3 code/check_hook_example.py` from an empty copy in a new venv: the same PASS and FAIL counts in every part and the same outputs up to running times. It ran `pc_trace.py check` on all 44 trace records (all OK), checked the sha256 values, the redactions and the cost figures against the runs' own records, checked each statement about #16152 against its text, and repeated the search for competing results (2027-01-01 12:44 UTC): no other submission on PC-6437. It found one wrong parameter in the hook example and, in the credit to #16152, a wrong description of its admissibility condition and an incomplete one of its planar contact sets; these are corrected in this version.

## How to reproduce

Python 3.12 with the pinned versions in `code/requirements.txt` (new; the packages named in the run's README), from this
folder:

```
python3 -m venv venv && . venv/bin/activate
pip install -r code/requirements.txt
bash code/run_all_checks.sh           # 50 parts, about 2 min (12 jobs); last line: "50 parts, 0 with a failure, ..."
python3 code/check_hook_example.py    # a few seconds; last line: "ok"
```

`run_all_checks.sh` includes the checks that `solution/strict_v2.md` cites (collar, sealed cavity, neck and capillary
checks, and the interval arithmetic of `code/closing_curve_enclosure.py` in Theorem 3). The run's README below lists the
checks of `solution/solution.md`. None of them replaces a step of a proof; they test formulas, signs, numbers and one
axisymmetric model. Our re-run is described under "How this was checked"; its output is `check_output.txt`.

## Run details

| | |
|---|---|
| model, harness | Claude Opus 5.6 (effort max) in Claude Code 2.1.358; reviewing subagents of the same model (fresh contexts) |
| setting | autonomous, no human input during the runs; containers with internet access |
| first run, UTC | from 2026-12-30T10:08:52Z (48 h budget); resumed automatically after an API error at 11:27:57Z; final state of its main text stated at 2027-01-01T05:09:29Z; its files in this folder are those of 05:10:59Z; stopped at 05:29:08Z |
| follow-up run, UTC | from 2027-01-01T05:32:06Z (24 h budget), given the first run's files; its files in this folder are those of 09:33:11Z; the run was still going then |
| API cost | About 930 USD in all. First run: 864.83 USD, Claude Code's own cost record of the run (its final cost state, written when the run was stopped at 2027-01-01 05:29:08 UTC; cumulative over the whole run, from its start, with its 40 subagents). Follow-up run: about 65 USD, estimated from token counts at list prices up to the cut; the follow-up run was still going (65.41 USD up to the cut of its record at 2027-01-01 09:33:11 UTC: main agent 44.61, its 2 subagents 20.80; Claude Opus 5.6, assistant records deduplicated by message id, 1,967,565 output, 17,135,634 cache-read, 4,526,273 cache-write (all 5-minute) and 264 other input tokens, at $20/M output, $0.20/M cache read, $5/M cache write and $4/M input; probably a few per cent low, since the session files do not record every API call). |
| trace | `trace/` (pc-trace/1; see `trace/README.md`): the redacted session records of the first run and its subagents, to the end of the run; the run was stopped at 05:29 UTC so that a follow-up run could continue it. `trace/followup/`: those of the follow-up run and its subagents; the follow-up run was still going when this record was cut (09:33 UTC); it covers the review of Theorems 2 and 3, the minor fixes and the comparison with #16152. |

## Files

| path | content | files | bytes | sha256 |
|---|---|---|---|---|
| `README.md` | this file: header written for the submission, then the first run's README (edited) | 1 | 42,995 | in SHA256SUMS.txt |
| `EDITS.md` | every change against the runs' files, and what is not included | 1 | 42,756 | f2eac14ce1875c8a190321e83b2b540159ea46e37b6bc706ec5227f7c23dfe40 |
| `check_output.txt` | output of our re-run of the checks (`bash code/run_all_checks.sh`, `python3 code/check_hook_example.py`) | 1 | 5,716 | 0d4b7d37d7f3e8248424be87b97d19abf9e97bc55915d7a3fa6d6e01f6449845 |
| `SHA256SUMS.txt` | sha256 of every other file of this folder | 1 | 18,500 | – |
| `status.json` | the first run's status file (edited) | 1 | 6,815 | 0f1c4556700f358180c2756630e8e734a937429b582183a15794bcbc348faf01 |
| `task.md` | the problem statement as given to the first run (from the public problem page) | 1 | 2,864 | 642b6de8689c6301fb2f6b88907bb0a5e82fdac6b6fbdf6098dc1242b4bfd500 |
| `log.md` | the first run's work log, with a header note | 1 | 77,362 | 4c96d0a41e789a06f32e3a18d8e9faafe4c7051a30dd14910e3914847882ffd2 |
| `plan.md` | the first run's plan with checklist and obstruction notes, with a header note | 1 | 62,724 | cb588c8abffe3ad8d774f5d588394b85f7d410d1f2f0958cec54c0433ca54a19 |
| `solution/strict_v2.md` | main text, reading (S): Theorems 1-3 (positive mass; the contact case with the hook example; an overlap class without exteriors), proofs, relation to the sources and to #16152 (follow-up run, edited, with a header note; see EDITS.md) | 1 | 137,146 | f898ec58cd720c577f08ff76e8b5cfff83a3758df2d4d1b6a3219d7ec0b81656 |
| `solution/solution.md` | main text, weak reading: the Main Theorem (its Theorems 1-3), the full proofs, relation to the sources, references (first run, edited; see EDITS.md) | 1 | 96,995 | 2a7de13be00f6c31a9a2b1d577ec2e248d1b4f6071c95de7c32436005120c45d |
| `solution/comparison_16152.md` | the follow-up run's comparison of Theorem 2 of strict_v2.md with #16152, with a header note | 1 | 6,910 | c62ef3e2a733ad285aec406df8a448349651e44a9a6627004efcd357e6d62a63 |
| `solution/novelty_check.md` | the follow-up run's novelty re-check of 2027-01-01, with a header note | 1 | 2,694 | fed9c48b2a4f8d488ca4dda24992033654c93be28058c9484265fafb1f6fdcc9 |
| `solution/supplement.md` | supplementary: an earlier text of the first run (its Theorems 2 and 3 are superseded by strict_v2.md), with a header note (not part of the claim) | 1 | 438,143 | aea63d7a8969b0fb7b72a137b94624e346d0534d4822fb5ec0af08cbc0f65c58 |
| `solution/supplement_notes.md` | supplementary: the first run's notes on the supplement (sources, scripts, reviews), with a header note | 1 | 12,243 | 7d55b9fb6f3fe48233a0c9619bdc1b0d36ce84e64e7d42564400c5c934b73442 |
| `code/` | the checks of the runs (30 Python scripts, among them the helper module `jets.py`, and `run_all_checks.sh`), the follow-up run's edit script `fix_strict_v2.py` (not a check) and `requirements.txt` (new) | 33 | 228,304 | see SHA256SUMS.txt |
| `reviews/` | four reports of the runs' reviewing subagents (two of the follow-up run on strict_v2.md, two of the first run that the texts cite), with header notes; the scripts of one of them (`scratch9/`); README.md (new) | 18 | 148,717 | see SHA256SUMS.txt |
| `trace/` | redacted session records, pc-trace/1: the first run (main agent and its 40 subagents) and, in `trace/followup/`, the follow-up run (main agent and its 2 subagents), with README.md, run.json and the tools | 96 | 3,276,849 | see SHA256SUMS.txt |

Also: `code/run_all_checks.sh` 7bad532b66e61f1083915496614c2689fe5643cfe5bf06c5885653c2926cfb09; `code/check_hook_example.py` a839687c0fad3b75c0322ee8860b244ef9cbd8577f2db0a658166ee0a65d7113; `trace/session.jsonl.gz` 31ac8f27cfa65782856b3b63a77b0c5c7e4e0c378e094bfb341da8c7c39d14f4; `trace/followup/session.jsonl.gz` 692a50754f13b6ea3d31925bd8b00f9ee74efd058d5e3ade423fb9eca5796f26.
In all 161 files, 4.6 MB. `SHA256SUMS.txt` lists the sha256 of every file except itself (check with `sha256sum -c SHA256SUMS.txt`).

---

# The run's README

# PC-006437: static nonattainment of the exact-data Bartnik mass for nonembedded Euclidean spheres

## The problem
`F: closed 3-ball -> R^3` is a smooth immersion that is not injective; `γ`, `H` are the induced metric and the outward mean curvature of its boundary sphere. An *exterior* of `(γ,H)` is a complete asymptotically flat 3-manifold `M` with `R >= 0`, `R ∈ L^1` and boundary `∂M = S^2`, which induces on `∂M` exactly `γ` and exactly `H`.
It is *admissible* if no single immersed minimal sphere encloses `∂M`, i.e. separates it from infinity (our reading of the condition in the problem, see below). The Bartnik mass `m_B(γ,H)` is the infimum of the ADM mass over the admissible exteriors.
**Question:** is it true that for every such `F` either there is no exterior, or no admissible exterior that is static vacuum attains the infimum?

## Answer and claim type
**Claim type: partial result** for the question of PC-006437: it is answered for every noninjective `F` with its no-horizon condition read sphere by sphere (see below); for stronger conditions this text proves only the positivity of the mass (`solution/strict_v2.md`, a text of the follow-up run, proves more in reading (S); see the header above). In this reading the answer is **yes** for every noninjective `F`. The proof in `solution/solution.md` is complete. Two complete and three partial readings, fresh-context reviews by other instances of the same AI model, found no fatal and no major error. Minor points were corrected, among them two missing half-sentences in the proofs of Lemmas 4.6 and 4.8; the passages that were changed were checked once more (list below). Only AI agents have checked these proofs; no human has read them.

**Main Theorem** (solution/solution.md). *For every noninjective `F`, without any condition on `H`: every exterior has positive mass; and if there is an exterior, there are admissible exteriors of arbitrarily small mass. In this case `m_B(γ,H) = 0`, and no exterior, static or not, attains it. If `H >= 0`, exteriors always exist.* So the answer is **yes**.

**Please check first how the no-horizon condition is read** (solution.md, Section 0). The problem speaks of "exteriors without immersed minimal spheres enclosing the boundary". We read this sphere by sphere: an exterior is excluded if one immersed minimal sphere alone separates `∂M` from infinity. The topology of `M` is free, because the problem does not restrict it. **The sources probably intend a stronger condition** (solution.md, Section 0): 1806.08348, Section 5 (iv), and 2308.01202 count all minimal surfaces that surround `∂M`, and the condition was introduced to rule out that a body is hidden behind a small neck (1806.08348, Section 1). This is why the claim is a partial result: for the stronger condition `solution/solution.md` proves only the positivity of the mass, and `solution/strict_v2.md` proves the answer only for the classes of its Theorems 2 and 3 (see the header above).

Our exteriors have an extra handle; they contain two small minimal spheres, and only *both together* separate `∂M` from infinity. So the theorem shows that the condition in this form does not prevent hiding the body behind small necks. (It is a weak condition: with it `m_B` is 0 also for some data of positive mass, for example for round spheres in Schwarzschild manifolds; this is sketched in solution.md, Remark (3) in 4.5.)
For **stronger conditions** (if `M` has to be `R^3` minus a ball, as in 1611.08755, or if families of minimal spheres count) only the positivity of the mass applies, not the statement on the infimum. For these the question stays open in general. `solution/strict_v2.md`, a text of the follow-up run, proves the answer in reading (S) (`M ≅ R^3 \ B`, and no closed immersed minimal surface encloses `∂M`) for every `F` that is injective on the open ball with `H > 0`, or under its conditions (A), (B), and for an overlap class without exteriors (see the header above; for contacts that local rigid motions can separate this is contained in the accepted result #16152, under "What is new"). The supplement is an earlier text; its Theorems 2 and 3 were not reviewed for this submission and are not part of the claim; `solution/strict_v2.md` supersedes them.

## Files
- `solution/solution.md`: the complete proof (about 600 lines). Section 1: every exterior has positive mass (essentially known). Section 2: necks, main sheet, closing an exterior. Section 3: data with `H < 0` somewhere. Section 4: data with `H >= 0` (the new core). Section 5: relation to the sources, stronger conditions, references.
- `solution/supplement.md`, `solution/supplement_notes.md`: an earlier text with partial results by other methods, and notes on its sources, scripts and reviews. Supplementary material: its Theorems 2 and 3 were not reviewed for this submission and are not part of the claim (revised versions, which were reviewed, are Theorems 2 and 3 of `solution/strict_v2.md`); nothing in solution.md depends on it.
- `plan.md` (plan, failed steps, obstruction notes), `log.md` (time log), `reviews/` (reports of fresh-context reviews by other instances of the same AI model: two of the follow-up run on `solution/strict_v2.md`, and two of this run that the texts cite, with the scripts of one of them; the sessions of all reviews, with their reports, are in `trace/`; see `reviews/README.md`), `status.json`.
- `code/`: numerical and computer algebra checks. The run's folders `drafts/` (the parts from which the two texts were built, and old versions) and `sources/` (lists of search results), and its build scripts, are not included.

## Idea of the proof
1. *Mass zero is impossible.* Glue the flat ball `(B̄, F^*δ)` into an exterior of mass 0. The result is a manifold of mass 0 with a corner, hence flat `R^3` (positive mass theorem with corners, Shi-Tam), and `F` is injective.
2. *Hiding the body.* If a compact "pocket" with `R >= 0` has the boundary data `(γ,H)`, join it by two tiny explicit necks to an almost flat `R^3`. This is an exterior of tiny mass. It remains to show that no single minimal sphere encloses `∂M`.
3. *`H < 0` at some point.* The pocket is the given exterior, closed conformally at infinity. The necks are attached next to points with `H < 0`, where a barrier keeps all closed minimal surfaces away; so a connected one cannot pass between `∂M` and a neck.
4. *`H >= 0`.* The pocket is the ball with a metric `v^4g'`, where `g'` is almost flat and its boundary has mean curvature `H' < 0` (normal into the pocket). The change from `H'` to `H` takes place in a layer of thickness `δ` at the boundary, and the layer has many small "bumps". Then the pocket, also with the two necks, contains no immersed minimal sphere except the waists of the necks:
   - with respect to `g'` the minimal surfaces have bounded mean curvature, independently of `δ`; so for a *sphere* Gauss-Bonnet bounds `∫|A|²` by a constant times the area;
   - a closed minimal surface has a definite fraction of its area in the layer; an area estimate for the set of points with much curvature nearby gives a point in the layer at which the surface has a flat sheet of definite size along `∂M`;
   - such a sheet is a graph `w >= 0` over `∂M` with a point in the layer. Above the layer, and away from the bumps, it is strictly superharmonic; so, in the limit of thin layers, it would lie completely in the layer or completely above it. The first is impossible because of the bumps, the second because the sheet has a point in the layer.

*Where to look first.* The reading of the no-horizon condition (Section 0); Lemma 2.7 (no closed minimal surface reaches the main sheet); Lemma 4.4 (no minimal sheet along `∂M`; the thickness `δ` of the layer is chosen after the size `β` of the bumps); Lemma 4.5 and the end of the proof of Theorem 3 (why arbitrarily large area and arbitrarily many sheets do no harm); Lemma 4.8 (the only place where it is used that the surface is a sphere).

## What is new
The question is Conjecture 4.1 of arXiv 1903.03822 (Anderson), which is proved here only for the sphere-by-sphere form of its no-horizon condition; see also Conjecture 4.11 of arXiv 1611.08755 (Anderson-Jauregui). Theorem 1.2 of 1611.08755 treats finitely many double points on the boundary, with the relaxed condition `H_∂M <= H` and the stronger no-horizon condition. Parts 2-4 above are new as far as our searches show (arXiv, last search 2027-01-01); that a body can be hidden behind a horizon is a known idea (1903.03822, Section 2), and the individual tools are standard (solution.md, 5.1).

Related accepted result on PC-6437: the Physics Commons submission #16152 (reviewed in #16837) proves, for `F` that are injective on the open ball and whose contacts on the boundary can be pulled apart by local rigid motions, that the exact-data infimum of the mass is 0 and not attained. Its exteriors contain no closed minimal surface at all, so they are admissible, and its result holds, in every reading of the no-horizon condition. Theorem 1 (positive mass) overlaps its §2. The Main Theorem here covers all noninjective `F`, including overlaps in the interior, but only in the sphere-by-sphere reading (solution.md, 5.1). `solution/strict_v2.md`, 4.1, and `solution/comparison_16152.md` compare Theorem 2 of the follow-up run with #16152.

## Sources used in solution.md (https://arxiv.org/abs/<id>, all opened)
- Problem and definitions: 1903.03822 and 2308.01202 (Anderson), 1611.08755 (Anderson-Jauregui), 1806.08348 (Jauregui).
- The only theorem from the literature that is used in a proof, besides textbook facts: math/0301047 (Shi-Tam, Theorem 3.1). Its statement and hypotheses were checked in the source, its proof was not refereed.
- Comparison of methods and results: 2601.21133 (Ilmanen), 2302.07414 (Dong-Song), 1104.2258 (McFeron-Székelyhidi), math-ph/0212025 (Miao). Textbook facts (elliptic estimates, maximum principles, Gauss-Bonnet, Fenchel) are used without a source; they are listed in solution.md, 5.3.
- Sources of the supplement and of the novelty searches: `solution/supplement_notes.md`.

## Reproduction (Python 3.12, numpy, scipy, sympy, mpmath, numba)
None of the checks replaces a step of the proof; they test formulas, signs and numbers. "Passed" means exit code 0 and no FAIL line; some scripts of the supplement print differences that have to be 0, and no PASS line.

| command | time | checks |
|---|---|---|
| `python3 code/check_4h_formulas.py` | 3 s | Section 4: the equation (4.11) for minimal graphs against an independent computation of the mean curvature, the conformal relation (4.2), the Gauss equation in (4.1), the numbers in (4.5) and in the proofs (60 digits) |
| `python3 code/check_4h_bump.py` | 2 s | Lemma 4.2: the error of the half-space potential in the coordinates at a boundary point of the unit ball, uniformly in `β` |
| `python3 code/check_4h_tube.py` | 30 s | Lemma 4.5(a): area of the `s`-neighbourhood of `m` points, for random metrics |
| `python3 code/check_4h_axisym.py` | 35 s (12 processes, or the number in the environment variable `POOL`) | Section 4 for the unit ball: axisymmetric minimal surfaces that start on the axis; without bumps some follow the boundary layer, with bumps (and `δ` small compared with `β²`) all leave the ball |
| `python3 code/check_4h_necks.py` | 10 s (12 processes, or `POOL`) | Section 4 in a complete axisymmetric model (unit ball, layer, bumps at the poles, two mouths on the axis): a search for all closed axisymmetric minimal spheres finds exactly the two waists; in two control cases, where more spheres are expected (no bumps; large mouths close to each other), the search finds them |
| `python3 code/negative_H_check.py` | 5 s | Sections 2, 3: curvature formulas (exact), an explicit neck, examples for the closing and the barrier |
| `python3 code/check_references.py solution/solution.md` | 1 s | cross-references in the text |
| `bash code/run_all_checks.sh` | 2 min | all checks at once, also those of the supplement |

## Reviews of solution.md (fresh-context reviews by other instances of the same AI model)
The reviewers were fresh instances of the same AI model as the author. Each of them started without knowledge of the earlier reports on this text (the first looked at two older reports on other theorems, for the format only; the last was given the reports of the two complete readings) and wrote a report. The reports and their frozen input files are not included as files; the session of each review, with its brief and its report, is in `trace/subagents/` (folder in the last column).

| reading | part | result | session in `trace/subagents/` |
|---|---|---|---|
| 1 | Section 4.2-4.5 (proof of Theorem 3), emphasis analysis | "No gap found"; seven minor points, all corrected | `review29a_theorem10-acfaceebee2c7062b` |
| 2 | the same proof, emphasis geometry and counterexamples | "No gap found"; minor points, all corrected; proposed Remark (3) in 4.5 on the weakness of the sphere-by-sphere condition | `review29b_theorem10-a2beab2310e1b28da` |
| 3 | Sections 0-3, 4.1, 5 | Theorems 1, 2 and Lemmas 2.1-4.1 "correct"; ten minor points (wording of the reading, comments on the sources), all corrected | `review30a_sections0-3-ab415281a0ed56181` |
| 4 | complete text after these corrections, emphasis 2.3, 4.1-4.3 | every lemma and theorem "correct" (Lemma 4.8 "after a minor addition"), Main Theorem "proved, in the stated reading"; no fatal or major error; eleven minor points (two missing half-sentences in the proofs of Lemmas 4.6 and 4.8, wording, notation), all corrected | `review31a_complete-a62078de2289fd37b` |
| 5 | complete text after these corrections, emphasis 1-3, 4.4-4.5, 5.2 | Main Theorem "proved"; "I found no gap in the chain of proofs"; eight minor points (wording, notation, lower bound of the mass in Remark (3)), all corrected | `review31b_complete-a8ce16739c3704181` |
| 6 | the 44 passages changed after readings 4 and 5, and the claims in README, status.json and the supplement | the changed passages are correct (one comment in 5.2 was wrong, now corrected); "full solution" is fair only together with the stated reading; 17 points on wording, all corrected; these last corrections were not reviewed again | `review32_changes_and_claims-a378160daef9c576d` |

Theorems 1 and 2 had been reviewed before in an earlier text (four earlier reviews, whose sessions are also in `trace/subagents/`: `review1_rigidity-af338148cdcd38cbb`, `review3_full_text-ad32967817b318f32`, `review8_theorem4-aadb7c99c60ed371f`, `review10_latest_changes-a66d5bc7a8b663ebb`). In readings 1 and 2 the lemmas have the numbers 4.28-4.34 and the equations (4.58)-(4.73) of an earlier version; they are now 4.2-4.8 and (4.1)-(4.16).

## Limitations
- The result depends on the reading of the no-horizon condition (see above). For `M ≅ R^3` minus a ball, and if families of minimal spheres count, the question is open in general; `solution/strict_v2.md` settles it in reading (S) for the classes of its Theorems 2 and 3.
- The proof for `H >= 0` is not effective: the sizes of the bumps, of the layer and of the necks come from compactness arguments.
- The run's folder `explore/` (numerical searches and working notes on ideas that are not proved; nothing there is part of a proof) is not included.
