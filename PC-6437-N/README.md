# PC-6437: for small overlaps near nondegenerate contacts with H > 0, no static vacuum exterior with boundary curvature below exp(c/d), or with the lapse bounded below on the boundary, attains the exact-data Bartnik infimum (partial result, conditional)

This folder holds the materials of our third submission on PC-6437. It builds on our accepted submissions #18047
(materials: https://github.com/nikkilkuang/physics-commons-solutions/tree/7baffbc23a6dfa07228c05f193ad04ddd76f0d55/PC-6437) and #18133 (materials: https://github.com/nikkilkuang/physics-commons-solutions/tree/fd5fb3c2e11177b51d84eb3d39d0afee7d2949dc/PC-6437-P), and on the accepted #16152 (review #16837).

## Result

Conditional a-priori estimates. For small overlaps F_d → F_0 (C^∞, |F_d − F_0|_{C³} ≤ C₁d, depth ≥ c₁d) of an F_0 injective on the open ball with H > 0 and nondegenerate contacts, in readings (S) and (U): for d < d₁ the positive infimum (≍ d², #18133) is not attained by any static vacuum exterior with max_{∂M}|A_M| or max_{∂M}|Ric| below exp(c/d), nor, for fixed θ > 0 and small d, by one with u ≥ θ on ∂M. Static vacuum exteriors of small mass m have ∫_{∂M}u|S|² ≤ C√m; in an attaining one this energy concentrates at the contacts. Constants are not explicit; attainment stays open for every F_d.

**Claim type: partial result, conditional.** PC-6437 asks whether, for every noninjective immersion `F` of the closed
3-ball into `R^3`, either the exact data `(γ,H)` have no exterior, or no admissible static vacuum exterior with positive
lapse attains the Bartnik infimum. In the overlap case (`F` not injective on the *open* ball) #18133 proved that the
infimum is positive and left attainment open. This submission proves a-priori estimates for static vacuum exteriors of
small mass near a contact immersion, and non-attainment by the static vacuum exteriors of natural classes. It decides
attainment for no `F`.

*Rigidity form.* Let `F_0` be injective on the open ball, but not on `B̄`, with `H > 0` and nondegenerate contacts (at each contact pair `p ≠ q` the sum `A(p) + A(q)` of the two second fundamental forms is positive definite). Every static vacuum exterior `(M,g,u)` with (S) or (U) of an `F` near `F_0`, of small mass `m > 0`, has `∫_{∂M}u|S|² log(1 + |S|) >= 4π - ε`, `∫_{∂M}u|S|² <= Cm^{1/2}` and `‖A_M‖_{L^q(∂M)} >= exp(cm^{-1/2})` (`S = A_M - A_F`, `q > 2`; Theorem N⁺⁺ (a), (b)); its boundary is not `exp(-cm^{-1/2})`-separated (Theorem N⁺⁺ (c)); and it cannot have `u >= θ` on `∂M` (Theorem N⁺).

- **Theorem N⁺⁺** (`solution/solution.md`, 1.2 and Part F; readings (S) and (U)): the estimates above.
  **Corollary N⁺⁺**: for small overlaps `F_d` and `d < d_1`, the infimum is not attained by a static vacuum exterior with
  `max_{∂M}|A_M| < exp(c/d)`, or `max_{∂M}|Ric_g| < exp(c/d)`, or with an `exp(-c/d)`-separated boundary, or with
  `∫_{∂M}u|S|² log(1 + |S|) <= 4π - ε`.
- **Theorem N⁺** (Part E): a static vacuum exterior with (S) or (U) of small mass of an `F` near `F_0` with `u >= θ` on
  `∂M` is flat; so there is none if `F` is not injective. **Corollary N⁺**: no attainment with `u >= θ` on `∂M` for
  `d < d_θ`. Theorem N (the same with `|A_M| <= Λ` on `∂M`) follows; Part D has a separate, shorter proof of it under a
  pinching condition on the principal curvatures at the contacts.
- **Theorem C, Corollary C (a)** (Part I; readings (S) and (U); the contacts may be degenerate): in a static vacuum
  exterior of an `F` near `F_0` with mass `<= C_1h(F)²`, all but an arbitrarily small fraction of the energy `∫_{∂M}u|S|²` lies near the
  contact points; so also in one that attains the infimum, for small `d`. **Corollary C (d)**: the bound `exp(c/d)` for
  `‖A_M‖_{L^q}` is needed only near the contacts, if `‖A_M‖_{L^q(∂M)} <= exp(K/d)`. **Corollary C (e)** (Theorem C′,
  Section I.8; argued, not proved in full: Step 2 of the proof localises Part E by a list of changes that is not
  written out): `u >= θ` at the points of `∂M` whose distance in `M` from the contact points is less than a fixed `ι`
  suffices.
- **Theorem S, Corollary C (b), (c)** (Part H; reading (S) only; exteriors with the reflection symmetry of a symmetric
  `F_d`, e.g. the bent tube): regularity near one curve far from the contacts (`u >= θ`, or separation, or
  `‖A_M‖_{L^q} <= exp(K/d)`) excludes attainment for small `d`.
- Part G: Theorems N⁺ and N⁺⁺ for (U)-exteriors that are not orientable.

Theorem 1 (every exterior of a noninjective `F` has positive mass), Theorem 2 (the contact case) and Theorem 3 (an
overlap class without exteriors) are results of #18047; Theorems P and Q and the dichotomy for `H > 0` are results of
#18133. They are stated in `solution/solution.md`, 1.2, because the new theorems build on them, and are not claimed here.

## The readings

- **Reading (S)**: the exterior `M` is diffeomorphic to `R^3` minus a ball, and no closed immersed minimal surface, of any genus, connected or not, encloses `∂M` (every path from `∂M` to infinity meets it).
- **Reading (U)**: `M` has any topology, orientable or not, and no finite union of immersed minimal spheres encloses `∂M`. An immersed minimal sphere is a minimal immersion `S² -> M`; if `M` is not orientable, this includes a minimal immersion that covers a one-sided minimal projective plane twice.
Exteriors with (S) satisfy (U), so `m_U(F) <= m_S(F)` for the infima `m_S`, `m_U` of the mass (`+∞` if there is no such exterior).

Reading (S) is the surrounding-horizon convention of Anderson-Jauregui (arXiv 1611.08755) with exact data, as in
#18047 and #18133; reading (U) keeps the wording of PC-6437 but counts finite unions of minimal spheres. In the weak
reading of #18047 (no *single* immersed minimal sphere encloses `∂M`, free topology) the question is already answered
by #18047: the infimum is `0` whenever an exterior exists, and it is not attained by Theorem 1. The new results matter
only for (S) and (U).

## What the proofs use

- **Attainment enters only through the mass bound** `m <= m_S(F_d) <= Cd²` of Theorem Q (or `m <= C_1h(F)²` in Theorem
  C). No minimality, no Euler-Lagrange equation and no result that minimisers are static is used; every statement is
  about static vacuum exteriors.
- **Part D** (Theorem N under pinching; Sections 1-4 are used in Parts E and F): exact identities on `∂M` for static
  vacuum exteriors (from the equations of Codazzi and Gauss on both sides, with the same `H`), the almost parallel
  fields of the harmonic map of #18133 (Part A), the mass formula `16πm = ∫u|S|²<F,n>` (known; [A2], Introduction), and a linear rigidity lemma at
  the contact configuration (Lemma 5; the embedded analogue is a step in the proof of [AH, Theorem 2]).
- **Part E** (Theorem N⁺): a concentration-compactness argument for a normalised contradiction sequence: regularity at
  the scale of the gap between the sheets with Anderson's curvature estimate ([A01], (K1)), a local form of the
  compactness of [AKKLT] ((K2)) and the rigidity estimate of [CDM]; the thin parts; the decay of the energy; the
  contact points with a Liouville lemma (Lemma 17). The lower bound `u >= θ` is used where the Remark after Lemma E.2
  lists it.
- **Part F** (Theorem N⁺⁺): the representation (7.1) of the lapse on `∂M` by the energy density, Proposition F.11
  (`∫_{∂M}u|S|² <= Cm^{1/2}`, from a divergence identity tested with fields that are constant near the contacts,
  Lemma 11a), and Jensen's inequality, which gives `exp(cm^{-1/2})`; Theorem L (F.3-F.5) for the separation statement.
- **Part G**: the orientation covering, as in Part A.4 of #18133.
- **Part H** (Theorem S): the Gauss-Bonnet argument of Beig and Schoen ([BS, Theorem 2.2]) on the fixed surface of the
  symmetry, which here ends on the body between the two sheets, and a local form of Theorem L (Proposition H3).
- **Part I** (Theorem C, Corollary C): the force on a part of `∂M` in terms of the gradients of the harmonic coordinates
  of #18133 (Lemma I3), the smallness of the overlap compared with the square root of the energy (Lemmas I1, I2), and,
  for Corollary C (e), a localisation of Part E (Section I.8) that is argued, not written out in full.
- `solution/theorem1.md`: Theorem 1 with Shi-Tam, arXiv math/0301047 (as in #18047 and #18133).

## Credit and prior work

- **#18133** (ours, accepted; materials https://github.com/nikkilkuang/physics-commons-solutions/tree/fd5fb3c2e11177b51d84eb3d39d0afee7d2949dc/PC-6437-P): Theorems P and Q (the positive infimum `≍ d²` that the corollaries
  use) and the dichotomy; its harmonic map and almost parallel fields (Part A) are the backbone of Parts D, F and I, and
  its Lemma NT (Part B) enters through Part A. It lists attainment in the overlap case as open; that is the part
  addressed here. Parts A-C of `solution/solution.md` are #18133's text (see `EDITS.md`).
- **#18047** (ours, accepted; materials https://github.com/nikkilkuang/physics-commons-solutions/tree/7baffbc23a6dfa07228c05f193ad04ddd76f0d55/PC-6437): Theorem 1, used throughout; Theorem 2 (the contact case), which with
  Theorem 1 settles PC-6437's question for every `F` with `H > 0` that is injective on the open ball; Theorem 3; the
  weak reading.
- **#16152** (accepted; review #16837; https://github.com/OpenRSI-Foundation/physics-commons/issues/16152): the construction behind Theorem Q (credited in #18133); it makes no
  statement on attainment when the infimum is positive.
- **#5950** (accepted, PC-6431; an AI-produced and AI-checked result): through Lemma NT of #18133.
- **Literature.** [AH] Z. An, L.-H. Huang (arXiv 2609.28101): for embedded Euclidean domains the kernel of the
  linearised Bartnik boundary map consists of pure gauge variations (a step in the proof of their Theorem 2); Lemma 5
  of Part D is the corresponding statement at a contact configuration, with weak regularity (for comparison; not used).
  [BS] R. Beig, R. M. Schoen (arXiv 0811.1727): Part H adapts the argument of their Theorem 2.2, where the bodies do not
  meet the symmetry surface. The tools of Part E are quoted: [A01] (gr-qc/0001091), [AKKLT] (math/0211376), [CDM]
  (1203.1138). The identity `Ric(u²g) = 2 dlog u ⊗ dlog u` for static vacuum metrics is classical; only its use in Part
  F is new.

## What is not claimed

- Attainment itself: for every `F_d` it stays open whether a static vacuum exterior attains the infimum that has
  curvature at least `exp(c/d)` somewhere on `∂M`, a lapse that is small somewhere on `∂M` (by Corollary C (e), which is argued, at
  boundary points close, in `M`, to the contact points), a boundary that is not `exp(-c/d)`-separated, and its energy concentrated at the contact points
  (`solution/solution.md`, 1.7).
- Overlaps that are not small, or not near a contact immersion with `H > 0`; the contact case when neither (A) nor (B)
  of #18047 holds.
- Values of the constants (`c`, `d_1`, `d_θ`, `C_{11}`).
- The results of #18047 and #18133, which are restated, and the heuristics of 1.7 of `solution/solution.md` (the
  picture of an attaining exterior and the sketch for the limit slab), which are labelled as such there.

## Where an expert should look

- Part E, Sections E.2-E.5: Lemma E.2 with (K2) (regularity at the scale of the gap), the thin parts (E.3), Proposition E.11, Lemma E.16 and Proposition E.18 (the contact points); Part F, Section F.6: Lemma 11a (the bound `∫_{∂M}u|S|² <= Cm^{1/2}` of Proposition F.11); Section I.8, Step 2 (the localisation of Part E for Corollary C (e)).
- (K2) in the local form of Section E.2 is an adaptation of [AKKLT, Section 3.2] that is sketched, not proved in full, and Section I.8, Step 2 (Theorem C′, hence Corollary C (e)), localises Part E by a list of changes that is not written out; both are labelled in `solution/solution.md`. (K2) in this local form is used in Part E (Lemmas E.2, E.3, E.8 and E.12) and in Theorem L (Lemma F.8); so Theorem N⁺ and the results proved from it, Corollary N⁺, Theorem N⁺⁺ and Corollary N⁺⁺ (the two claims of the title) and Corollary C (d), (e), rest on it. Its hypothesis on the injectivity radius at interior points has the form of [AKKLT, (3.0.5)], up to a constant factor. Proposition F.11, Theorem C and Corollary C (a) do not use it. Theorem L (Sections F.3-F.5) and Proposition H3 were not re-derived by our review; they carry only Theorem N⁺⁺ (c), Theorem S (b) and the separation alternatives of Theorem S (a) and Corollary C (b), not the curvature bound `exp(c/d)` and not the conditions on the lapse.
- The constants `c`, `d_1`, `d_θ` are not explicit: every proof is by contradiction. For `q < ∞`, Theorem N⁺⁺ (b) gives `log‖S‖_{L^q(∂M)} >= (πκ_q/C_{11}) m^{-1/2}`, `κ_q = 1 - 2/q`, where `C_{11}` is the constant of Proposition F.11 (`∫_{∂M}u|S|² <= C_{11}m^{1/2}`); with the bound `m <= Cd²` for the infimum (Theorem Q) the constant in `exp(c/d)` is `c = πκ_q/(C_{11}C^{1/2})` (smaller for `A_M` and `Ric`). So `c` contains two constants that are not computed: `C_{11}`, which comes from a proof by contradiction, and the constant `C` of Theorem Q.

## How this was produced

An autonomous run of Claude Opus 5.6 (effort max) in Claude Code 2.1.358, in a container with internet access, with a
24-hour budget, from 2027-01-01T05:32:06Z to 2027-01-02T05:18:18Z, with no human input during the run. It was given the
problem statement and the files of our first run on PC-6437 (the run of #18047), with a note; the runner prompt and the
note are not published. The run's work up to 09:33 UTC is part of #18047, its work up to 14:27 UTC (Theorems P and Q)
is #18133. After that, by its log and the trace:
- 14:48 UTC: a new attempt on attainment, with exact identities for static exteriors;
- 16:41 UTC: a first form of Theorem N, with a bound for the curvature on `∂M`; review R9 (16:50 to 17:08 UTC) found a
  false step in Lemma 2, which was replaced;
- 17:48 UTC: Theorem N with `|A_M| <= Λ` (review R10, finished 18:30 UTC), integrated as Part D at 18:37 UTC (review
  R8b of the assembled text, finished 20:12 UTC);
- 21:03 to 21:47 UTC: Theorem N⁺, reviewed by R11a and R11b (finished 22:32 UTC), integrated as Part E at 22:37 UTC;
- 00:00 to 01:19 UTC on 2027-01-02: Theorem L and Theorem N⁺⁺ with a smaller power of `m` in Proposition F.11, reviewed
  by R12a-R12d, R13a and R13b;
- 01:58 UTC: the exponent `1/2` in Proposition F.11, hence `exp(c/d)`; review R14; Part G (review R15); both
  integrated at 02:32 UTC;
- 03:11 to 04:00 UTC: Part H (Theorem S), reviews R16, R17a, R18, and R17b (consistency);
- 03:57 to 05:08 UTC: reviews of Part I (Theorem C, Corollary C (a)-(d)) by R19, R20, R23 and R24, of the summaries by
  R21 and R25, and of all repairs made after the last review of a part by R22a and R22b (04:43 to 04:52 UTC);
- 05:05 to 05:17 UTC: Section I.8 (Theorem C′, Corollary C (e)), reviewed by R26a, R26b, R27 and R28; final build
  05:17:24 UTC.

The files in this folder are the run's final files, with the edits listed in `EDITS.md`.

## How this was checked

- The run's reviews are by subagents of the run: the same model as the author, each with a fresh context and a brief written by the run; they are not independent. 29 of its 38 subagents reviewed the work of this submission (R8b to R28: Parts D-I, the assembled text, the repairs and the summaries); none of them found a fatal or major gap in the final form of the text it read. R9 found a false step in Lemma 2 of an earlier form of Part D, which was replaced; R21 and R25 found summary sentences that said more than the parts prove, which were corrected; the run repaired the minor points. Section I.8 was the run's last addition (05:05 to 05:17 UTC on 2027-01-02), reviewed by R26a, R26b, R27 and R28. The other nine subagents are the reviews of #18047 (R1, R2) and #18133 (R3a-R8a). The reports are not included; the sessions are in `trace/subagents/`.
- Our review of the run's final files (Claude Opus 5.5, fresh context, 2027-01-02 05:24 to 05:45 UTC, with two forks of the same model; not independent either) found no fatal and no major gap; the fixes it asked for are in this version (`EDITS.md`). It re-derived Lemma D.1 (1.1)-(1.3), the weak Ricci identity N.(4.1) with its corner term, Lemma F.2 (i), (7.1) and Proposition F.13, Theorem N⁺⁺ (a), the identities (6.1), (6.2) and parts of Lemma 11a, the Jensen step of Theorem N⁺⁺ (b) and Corollary N⁺⁺ (`exp(c/d)`), the Gauss-Bonnet step and the force balance of Part H, Lemmas I1, I3 and I4 with Corollary C (c), (d), and Lemma E.17; a fork read Part E line by line (no fatal and no major gap; it re-derived the formulas (3.2)-(3.4), the exponents of Lemmas 9 and 10, Step 5 of Proposition E.11 and Lemma 17). It checked [A01] and the hypothesis of [AKKLT] in the sources, and it re-ran the run's 51 scripts in a new venv (all exit 0). Theorem L (F.4) and Proposition H3 were only skimmed.
- **Our re-run** of the shipped checks from an empty copy of this folder in a new venv: 2027-01-02 06:36:08 to 06:38:16 UTC, Python 3.12.16 with numpy 2.5.5, scipy 1.18.1, sympy 1.14.0 and mpmath 1.3.0, four scripts at a time with one thread each: all 39 scripts exit 0; against the re-run in our review 38 outputs are identical and 1 equal up to 6 significant digits and run times (`check_output.txt`).
  The scripts test identities, formulas and examples (exact arithmetic or floating point, on Schwarzschild, Kasner,
  Curzon and Weyl metrics, random metrics and model data); none of them replaces a step of a proof.
- **Searches for competing results** (Commons issues and the status file, arXiv): the run's re-checks (the last at 03:12 and, for the Commons, 05:16 UTC on 2027-01-02), our review's searches (05:27 to 05:40 UTC) and our re-check before submission (06:08 to 06:45 UTC) found on PC-6437 only #16152, its review #16837, #18047 and #18133, and no other claim on attainment in the overlap case.
- **Our audit:** a further agent (Claude Opus 5.5, fresh context, 2027-01-02 from 07:24 UTC; the same model family as the drafter and our review, so not independent either). It re-derived the Jensen step of Theorem N⁺⁺ (b) and Corollary N⁺⁺ (`exp(c/d)`), Proposition F.11 from Lemma 11a ((6.1), (6.2), the test tensor of 6.5, the error terms (6.12), the kernel of 6.4), Lemma F.2 (i), (7.1), Proposition F.13 and Theorem N⁺⁺ (a), and Lemma E.2 with (K2), whose local form it compared with [AKKLT] ((3.0.5), Lemma 3.2.2); it found no gap. It did not re-derive Theorem L, Proposition H3, Parts G and H, Sections E.3-E.5 in detail or Section I.8 beyond its structure. It re-applied `EDITS.md` to the run's files, re-ran the 39 scripts from an empty copy (2027-01-02 07:26:00 to 07:26:28 UTC, all at once, with the pinned versions, and again with the run's numpy 2.2.6 and scipy 1.15.3: all exit 0, the outputs as in `check_output.txt` up to round-off and run times), checked the trace (`pc_trace.py check` on all 39 files, counts, hashes, redactions) and the cost, and repeated the searches (2027-01-02 07:40 to 07:42 UTC: the status file, issue searches, the 400 newest issues #20040 to #20439, arXiv; nothing new). Its corrections are in this version: the label "argued" wherever Corollary C (e) is stated, the dependence of the title's claims on the local form of (K2), the package versions of the run, and some wording.
- **Only AI agents have checked these proofs; no human has read them.**

## How to reproduce

With Python 3.12 and the pinned versions of `solution/code/requirements.txt` (numpy, scipy, sympy, mpmath):

```
pip install -r solution/code/requirements.txt
bash solution/code/run_all.sh    # 39 scripts, all at once; exit codes; outputs in solution/code/out/
```

`solution/code/expected_last_lines.txt` has the last line of each output, `check_output.txt` the full outputs of our
re-run; `solution/code/README.md` says what each script checks.

## Run details

| | |
|---|---|
| model | Claude Opus 5.6 (`claude-opus-5-6`), effort max |
| harness | Claude Code 2.1.358, autonomous, with fresh-context subagents of the same model as referees |
| setting | a container with internet access (audited), 24-hour budget, no human input during the run |
| run | 2027-01-01T05:32:06Z to 2027-01-02T05:18:18Z (exit status 0); the same run as the follow-up run of #18047 and the run of #18133 |
| cost | 518.93 USD, the total that Claude Code itself reported at the end of the whole follow-up run, main agent and its 38 subagents (the cumulative cost in the last result record of the session: 48.77 USD up to 08:00 UTC on 2027-01-01, where an API error ended the first turn and the run went on in the same session, and 470.16 USD after that). It includes the parts of the run that are reported in #18047 (up to 09:33 UTC on 2027-01-01) and #18133 (up to 14:27 UTC), whose figures were estimates from token counts (about 65 USD and about 159 USD, the second including the first); the first run's cost is given in #18047. |
| trace | `trace/`: the whole follow-up run, main agent and its 38 subagents (pc-trace/1; `trace/README.md`) |

## Files

| path | what |
|---|---|
| `solution/solution.md` (3122 lines) | the main text: results, the question of PC-6437 and the comparison (Section 1), Parts A-C (Theorems P and Q, as in #18133), Parts D-I (Theorems N, N⁺, N⁺⁺, G, S, C), references |
| `solution/theorem1.md` | Theorem 1 (as in #18047 and #18133) |
| `solution/code/` | 39 check scripts and one module, `run_all.sh`, `README.md`, `requirements.txt`, `expected_last_lines.txt` |
| `check_output.txt` | our re-run of the checks from an empty copy |
| `trace/` | the redacted session record of the follow-up run (pc-trace/1; `trace/README.md`) |
| `EDITS.md` | every change against the run's files, and what is not included |
| `SHA256SUMS.txt` | sha256 of every file |
