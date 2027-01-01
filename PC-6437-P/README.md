# PC-6437: interior overlap forces exact-data Bartnik mass, in the readings (S) and (U); the dichotomy for H > 0 with #18047; order d² for small overlaps (partial result)

This folder holds the materials of our second submission on PC-6437. It builds on our accepted submission #18047
(materials: https://github.com/nikkilkuang/physics-commons-solutions/tree/7baffbc23a6dfa07228c05f193ad04ddd76f0d55/PC-6437) and on the accepted #16152 (review #16837).

## Result

For an immersion F of the closed 3-ball not injective on the open ball, every exact-data exterior has m_ADM ≥ ε·h²/(N⁴r) in reading (S) (M ≅ R³ minus a ball; no closed immersed minimal surface encloses the boundary) and in reading (U) (any topology; no finite union of immersed minimal spheres encloses it). h: overlap depth; r: collar width; N: chain number of the core; ε > 0 absolute, not computed. No bi-Lipschitz bound; any sign of H. With #18047: for H > 0 the Bartnik infimum is 0 iff F is injective on the open ball. For overlaps of depth d near a contact immersion with finitely many contacts (e.g. a bent tube, H > 0) it is ≍ d². Attainment stays open.

**Claim type: partial result.** PC-6437 asks whether, for every noninjective immersion `F` of the closed 3-ball into
`R^3`, either the exact data `(γ,H)` have no exterior, or no admissible static vacuum exterior attains the Bartnik
infimum. This submission proves that in the overlap case (`F` not injective on the *open* ball) the infimum is positive
in the readings (S) and (U), with a bound of the right order. Attainment stays open in the overlap case.

- **Theorem P** (`solution/solution.md`, 1.2 and Part A). If `F` is not injective on the open ball, every exterior that
  satisfies (S) or (U) has `m_ADM >= ε_* h_r(F)²/(N_r⁴ r)`. Here `h_r(F)` is the depth of the overlap, `r` the width of
  the inner normal collar of `∂B`, `N_r` the chain number of the core `B^r`, and `ε_* > 0` an absolute constant that is
  not computed. There is no bi-Lipschitz hypothesis and no condition on the sign of `H`. So `m_S(F) >= m_U(F) > 0`;
  "positive" includes `+∞`, since for general overlaps the existence of admissible exteriors is proved only near contact
  immersions (Theorem Q).
- **Theorem Q** (1.2 and Part C). Let `F_0` be injective on the open ball with finitely many contact points, and let
  `|F_d - F_0|_{C³} <= C_1 d`. For small `d` the data of `F_d` have an exterior `≅ R^3 \ B` without any closed immersed
  minimal surface and with mass `<= C_2 d²`. If the overlap of `F_d` has depth `>= c_1 d`, then
  `c d² <= m_U(F_d) <= m_S(F_d) <= C d²` for small `d`. Example: a tube bent so far that its rounded ends overlap
  (`H > 0`). So the exponent 2 of Theorem P is optimal.
- **Dichotomy** (with Theorem 2 of #18047). For noninjective `F` with `H > 0`, in reading (S) and in reading (U): the
  infimum is `0` if and only if `F` is injective on the open ball.

Theorem 1 (every exterior has positive mass; also #16152, §2), Theorem 2 (the contact case) and Theorem 3 (an overlap
class without exteriors) are stated in `solution/solution.md`, 1.2, for completeness; Theorems 2 and 3 are results of
#18047 and are not claimed here.

## The readings

- **Reading (S)**: the exterior `M` is diffeomorphic to `R^3` minus a ball, and no closed immersed minimal surface, of any genus, connected or not, encloses `∂M` (every path from `∂M` to infinity meets it).
- **Reading (U)**: `M` has any topology, orientable or not, and no finite union of immersed minimal spheres encloses `∂M`. An immersed minimal sphere is a minimal immersion `S² -> M`; if `M` is not orientable, this includes a minimal immersion that covers a one-sided minimal projective plane twice. The non-orientable case is proved with this convention.
Exteriors with (S) satisfy (U), so `m_U(F) <= m_S(F)` for the infima `m_S`, `m_U` of the mass (`+∞` if there is no such exterior).

PC-6437 speaks of exteriors "without immersed minimal spheres enclosing the boundary". Reading (S) is the
surrounding-horizon convention of Anderson–Jauregui (arXiv 1611.08755, their `m^w_B`) with exact data, as in #18047.
Reading (U) keeps the wording of PC-6437 (immersed minimal spheres, free topology) but counts finite unions of them. In
the weak reading of #18047 (single spheres only, free topology) the infimum is `0` whenever an exterior exists, so
Theorem P needs more than single spheres.

## What the proofs use

- **Part A (Theorem P).** Smoothing of `B̄ ∪ M` across the corner with `R >= 0`, exactly flat on the core of the body
  (Lemma 1; it uses that the mean curvatures of the two sides agree). "The body is not hidden" (Lemma 2): a small surface of
  least area that encloses the core would be a minimal sphere in the interior of `M`, excluded by (S) or (U); the
  no-touching lemma of Part B excludes that it touches the body. Section 3: the region of C. Dong and A. Song on which
  the harmonic map is injective ([DS, Proposition "regular subregion"], arXiv 2302.07414, applied with `ε = 10^{-8}`; the
  standing assumption `0 < m << 1` of their Section 3 is removed by scaling), which rests on the mass inequality of Bray,
  Kazaras, Khuri and Stern ([BKKS, Theorem 1.2], arXiv 1911.06754). Section 4: non-orientable exteriors, by the
  orientation covering (two ends, two copies of the body).
- **Part B (Lemma NT, Lemma NT′).** A minimal sphere of small area cannot touch a flat ball that it encloses: the method
  of the proof of Theorem 2.1 of the accepted Physics Commons issue #5950 (an AI-produced result), adapted to flat balls;
  its Lemmas 4.3 and 4.5 are quoted. In Section 8 the cutting step uses White's maximum principle (arXiv 0906.0189,
  Theorems 1 and 4), as #5950, Lemma 4.5, does; this citation was added during the preparation of this submission.
- **Part C (Theorem Q).** The method of the proof of Theorem 1 of #16152 (its §3 and §§4.1-4.3): a locally rigid
  separation of the sheets with fixed support, the vanishing of the first-order moments (mass `O(t²)`), the supported
  right inverse of the double divergence of Mao–Oh–Tao (arXiv 2308.13031, Lemmas 2.2 and 2.3), and the `|x|²` test for
  closed minimal surfaces; here applied to `C³`-perturbations that overlap.
- `solution/theorem1.md`: Theorem 1 with Shi–Tam, arXiv math/0301047, Theorem 3.1 (as in #18047).

## Credit and prior work

- **#18047** (ours, accepted; materials https://github.com/nikkilkuang/physics-commons-solutions/tree/7baffbc23a6dfa07228c05f193ad04ddd76f0d55/PC-6437). It proves Theorem 1, Theorem 2 (the contact case in reading (S):
  infimum `0`, not attained, for every `F` injective on the open ball with `H > 0`, and under its conditions (A) or (B)),
  Theorem 3 and the weak-reading result, and it lists interior overlaps with `H > 0` in reading (S) as not addressed.
  New here: Theorems P and Q, and with Theorem 2 of #18047 the dichotomy for `H > 0`; reading (U) for the contact case
  follows from (S).
- **#16152** (accepted; review #16837; https://github.com/OpenRSI-Foundation/physics-commons/issues/16152). Its Theorem 1 gives infimum `0`, not attained, for contact immersions
  that locally rigid motions can open (its condition (1)); its §2 is Theorem 1 (rigidity). Its Theorem 2 bounds the
  distance of two points with the same image by `C_b Λ^{11} √m` when `B̄ ∪ M` has global coordinates in which the metric
  is `Λ`-bi-Lipschitz to `δ`. For an interior overlap this gives only `m >= c_F Λ^{-22}`, and `Λ` is not controlled by
  `(γ,H)`, so it gives no positive lower bound for the infimum. Theorem P removes `Λ` under the no-horizon condition,
  with the same exponent (depth `<= C√m`). It is not a formal generalisation of that theorem, which also allows exteriors
  with horizons when `Λ` is finite and also bounds boundary contact pairs, where Theorem P says nothing. Its §§3-4 give
  the method of the upper bound of Theorem Q.
- **#5950** (accepted, PC-6431; an AI-produced and AI-checked result): the method of Part B (its Theorem 2.1) and its
  Lemmas 4.3 and 4.5.
- **Closest result in the literature:** [DS, Theorem 1.4] (arXiv 2302.07414): the Bartnik capacity of an admissible
  domain is positive unless the domain embeds isometrically in `R^3`; there the extensions are smooth across the
  boundary and contain no closed minimal surface (except possibly their boundary), and the statement is qualitative.
  Theorem P has exact data with a corner, excludes only minimal surfaces that enclose `∂M`, is quantitative, and treats
  the minimal surfaces that pass through the body by Part B.
- M. T. Anderson (arXiv 1903.03822, Section 4) suggests that the mass of a body that arises from a noninjective immersion
  "should still be defined and be zero"; by Theorem P this fails in the readings (S) and (U) for every overlap in the
  interior.

## What is not claimed

- Attainment in the overlap case: whether some static vacuum exterior with positive lapse attains the positive
  infimum is open (`solution/solution.md`, 1.7).
- The existence of (S)- or (U)-admissible exteriors for general overlaps (then the infimum is `+∞`); it is proved only
  near contact immersions (Theorem Q).
- The contact case and Theorem 3 (results of #18047); the contact case when neither (A) nor (B) of #18047 holds.
- A value of `ε_*`: the constants of Lemma 8 of Part B and of [DS] are not explicit.
- The "formal picture for small overlaps" at the end of 1.7 of `solution/solution.md`, a heuristic.

## Where an expert should look

- Part B: Lemma NT (350 lines; Sections 2-7, with Lemma 8 and the flow tubes of Sections 4 and 6) and Lemma NT′ (Section
  8, Step 2: the cutting along minimal spheres and the covering). This is the load-bearing step.
- Part A: Lemma 2, Step 3 (regularity where the surface touches `∂M`; the one-sided derivatives agree because the mean
  curvatures agree) and Step 4 (no touching, through Lemma NT); Section 3.1 (the use of [DS]); Section 4 (non-orientable
  exteriors).
- Part C: Steps 1-5 (the embedding `G_d`, the moment condition, the conformal factor, the mass `O(d²)`, no closed minimal
  surface).

## How this was produced

An autonomous run of Claude Opus 5.6 (effort max) in Claude Code 2.1.358, in a container with internet access, with a
24-hour budget, from 2027-01-01T05:32:06Z, with no human input during the run. It was given the problem statement and the
files of our first run on PC-6437 (the run of #18047), with a note; the runner prompt and the note are not published.
The follow-up run's first part (the reviews R1 and R2 of Theorems 2 and 3, the comparison with #16152, up to 09:33 UTC)
is part of #18047. After that, by its log and the trace: Theorem P in an earlier form and Lemma NT were written by 10:20 UTC and
reviewed by three subagents (R3a, R3b, R4; 10:22 to 11:02 UTC); Lemma NT′ and Theorem P under (U) for orientable
exteriors followed by 12:07 UTC; the present Section 3 of Part A with the bound `ε_* h_r(F)²/(N_r⁴ r)` at 12:40 UTC
(R5, on Lemma NT′ and Sections 0-2, and R6, on Section 3, finished by 13:01 UTC); Theorem Q at 13:25 UTC; the non-orientable case at 13:39 UTC; the reviews R7
(Theorem Q) and R8a (the non-orientable case) finished by 14:01 UTC, and by 14:02 UTC the run had applied their minor
points and rebuilt `solution/solution.md`. The files in this folder were taken at 14:27:56 UTC. The run was still going then; its later
work is not part of this submission.

## How this was checked

- **The run's reviews** are by subagents of the run: the same model as the author, each with a fresh context and a brief
  written by the run; they are not independent. R3a and R3b (Lemma NT, Sections 0-5 and 6-7, before the edits of its
  Section 8 and of Lemma NT′), R4 (an earlier "volume" form of Theorem P), R5 (Lemma NT′ and Sections 0-2 of Part A), R6
  (the statement and Section 3 of Part A, with the source [DS]), R7 (Theorem Q, with the source [MOT]) and R8a (Section
  4 of Part A and Lemma NT′) found no fatal and no major error; the run repaired their minor points. The final texts of
  Parts A-C (unchanged since 14:02 UTC) had no further review by the run. Reports: `reviews/` (see `reviews/README.md`).
- **Our review** of the files of 14:27:56 UTC (Claude Opus 5.5, fresh context, 2027-01-01 14:28 to 15:10 UTC; the same
  model family, so not independent) found no fatal and no major gap in Theorem P, Lemma NT/NT′ and Theorem Q, and 14
  minor points, which are fixed in this version (`EDITS.md`). It re-derived Lemma 1, Lemma 2 (Steps 1-5), Lemmas 4 and 5
  of Part B, Section 3 of Part A with its constants (own script), Section 4 (non-orientable exteriors), Theorem Q with its
  Corollary and the bent tube. It opened [DS] (Section 3), [BKKS] (Theorem 1.2) and [MOT] (Lemmas 2.2 and 2.3) and
  checked the quotations. A fork of it compared Lemma NT/NT′ step by step with #5950 (Sections 3.1-3.6, Lemmas 4.5,
  4.6): "correct as adapted". Sections 6 and 7 of Part B were checked in their structure and exponents against #5950,
  not re-derived line by line. It re-ran the three scripts in a new venv: all with exit 0.
- **Our re-run** of the shipped checks from an empty copy of this folder in a new venv: 2027-01-01 15:25:42 to 15:26:17 UTC, Python 3.12.16 with sympy 1.14.0 and mpmath 1.3.0, 8 CPUs; `check_nt_exponents.py` exit 0, last line "ALL OK 42", `check_theoremQ.py` exit 0, last line "ALL OK 6", `check_hook_example.py` exit 0, last line "ok"; the outputs are identical to those of the re-run in our review (`check_output.txt`).
  The scripts do bookkeeping and check identities (exponents and constants of Lemma NT, the algebra of Theorem Q, the
  hook example of #18047); none of them replaces a step of a proof.
- **An audit** of this package (Claude Opus 5.5, fresh context, 2027-01-01 from 15:40 UTC; the same model family, so not independent either) re-derived Lemma 2 and Sections 3 and 4 of Part A, Lemmas 4 and 5, the exponents of Section 7 and Lemma NT′ of Part B, and Theorem Q with its Corollary and the bent tube (Lemmas 8 and 9 of Part B not line by line). It read the quoted statements in the sources: [DS] (Theorem 1.4 and Proposition "regular subregion"), [BKKS] (Theorem 1.2), [MOT] (Lemmas 2.2 and 2.3), B. White (arXiv 0906.0189, Theorems 1 and 4), #5950 (Lemmas 4.3 and 4.5) and #16152, and checked each statement about #16152 and #18047. It re-ran the three scripts from an empty copy in a new venv (outputs identical to `check_output.txt`), ran `pc_trace.py check` on all 10 trace records (all OK), checked the sha256 values, the sizes, the redactions and the cost figure against the run's records, and repeated the search for competing results (2027-01-01 16:05 UTC): no other submission on PC-6437. It found no gap in the steps it re-derived, and corrected a reference to a file that is not included and the sections of Part A that R5 reviewed.
- **Only AI agents have checked these proofs; no human has read them.**

## How to reproduce

With Python 3.12 and the pinned versions of `code/requirements.txt` (sympy and mpmath; `check_nt_exponents.py` needs
only the standard library):

```
python3 code/check_nt_exponents.py   # exponents and constants of Lemma NT (Part B); last line "ALL OK 42"
python3 code/check_theoremQ.py       # algebra of Theorem Q (Part C); last line "ALL OK 6"
python3 code/check_hook_example.py   # the hook example of comparison_16152.md (#18047); last line "ok"
```

## Run details

| | |
|---|---|
| model | Claude Opus 5.6 (`claude-opus-5-6`), effort max |
| harness | Claude Code 2.1.358, autonomous, with fresh-context subagents of the same model as referees |
| setting | a container with internet access (audited), 24-hour budget, no human input during the run |
| start | 2027-01-01T05:32:06Z (the same run as the follow-up run of #18047, whose materials have its files and record up to 09:33 UTC) |
| files taken | 2027-01-01T14:27:56Z; the run was still going |
| cost | About 159 USD, estimated from token counts at list prices up to the cut; the run was still going (159.26 USD up to the cut of its record at 2027-01-01 14:27:56 UTC: main agent 98.19, its 9 subagents 61.07; Claude Opus 5.6, assistant records deduplicated by message id, 4,860,061 output, 54,224,880 cache-read, 10,241,934 cache-write (all 5-minute) and 712 other input tokens, at $20/M output, $0.20/M cache read, $5/M cache write and $4/M input; probably a few per cent low, since the session files do not record every API call). This includes the run's first part, up to 09:33 UTC, whose cost (about 65 USD) #18047 also reports. |
| trace | `trace/`: the run was still going when this record was cut (14:27 UTC); main agent and its 9 subagents |

## Files

| path | what |
|---|---|
| `solution/solution.md` (800 lines) | the main text: results and comparison (Section 1), Part A (Theorem P), Part B (Lemma NT, NT′), Part C (Theorem Q), references |
| `solution/theorem1.md` | Theorem 1 (the first run's proof, as in #18047) |
| `solution/comparison_16152.md` | the run's comparison with #16152 (Section 5 is about Theorems P and Q) |
| `solution/novelty_check.md` | the run's novelty re-check of 2027-01-01 |
| `code/` | the three check scripts and `requirements.txt` |
| `reviews/` | the seven reports R3a-R8a of the run's reviewing subagents, with `reviews/README.md` |
| `check_output.txt` | our re-run of the checks from an empty copy |
| `trace/` | the redacted session record of the run up to 14:27 UTC (pc-trace/1; `trace/README.md`) |
| `EDITS.md` | every change against the run's files, and what is not included |
| `SHA256SUMS.txt` | sha256 of every file |
