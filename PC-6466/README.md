# PC-6466 · An area–angular momentum inequality for Λ < 0, and conditional bounds on the entropy of rapidly rotating states

**Claim type: partial result** on PC-6466. The core rule (S = A_c/4G at leading order in the whole band) is **not** decided. The new part that does not depend on any assumption about the CFT is Theorem B, a classical inequality for black-hole horizons with negative cosmological constant.

**Checked only by AI.** The proofs were checked only by AI agents: the run's own same-model subagents, a deep review and an audit by Claude Opus 5.5. No human has read them.

## Result

Units: AdS radius 1; q = G(E − J), s = A/4π; f(q) = (√(1 + 16q²) − 1)/2 is the area of the ω = 1 Kerr–AdS₄ core over 4π.

**Theorem B** (proved; new for Λ < 0 as far as we found). Take a spacetime with G_ab + Λg_ab = 8πG T_ab and T_ab obeying the dominant energy condition. Let Σ be a marginally outer trapped sphere of area A that is axisymmetric and spacetime stably outermost for axisymmetric data, in the sense of Jaramillo–Reiris–Dain (arXiv:1106.3743, Sect. 2 and Definition 1). Let J be its angular momentum, defined as there. If λ = −ΛA/4π > −1, which always holds for Λ ≤ 0, then

  8πG|J| ≤ A √((1 − ΛA/4π)(1 − ΛA/12π)),

with equality for the extremal Kerr–AdS₄ horizons. For Λ > 0 this is a theorem of Gabach Clement–Reiris–Simon (arXiv:1501.07243), and for Λ = 0 of Jaramillo–Reiris–Dain. For Λ < 0 Hennig (arXiv:1402.5198) conjectured it, and the Living Review of Dain and Gabach-Clement (arXiv:1710.04457) lists it as open. The proof is half a page.

**On PC-6466.** Items 1–3 are conditional, each on the assumptions it names from (H0)–(H4) of `proof.md` §I.2. Item 4 is a classical theorem.
1. *Two-sided bound* (from (H0), the Bekenstein–Hawking count of Kerr–AdS₄ with ω < 1, and (H1), the Hawking–Page transition at every Ω < 1). In the whole band, at leading order,

     A_c/4G ≤ S ≤ π(E² − J²)/E < A_c/4G + π/(2G).

   The lower bound is the "revolving black hole" bound of Kim, Kundu, Lee, Lee, Minwalla and Patel (arXiv:2305.08922). The first upper bound is the d = 3 Hawking–Page bound of Mefford, Shaghoulian and Shyani (arXiv:1711.03122, Table 1). Only the last, elementary inequality is new here.
2. *Reduction to large spin* (from (H0) and unitarity). At fixed E − J the entropy does not decrease with J. So the core rule holds in the whole band if and only if it holds as J → ∞ at each fixed E − J.
3. *Reformulation* (under (H0)–(H4)). The core rule holds if and only if every stationary axisymmetric vacuum black hole with stable horizon components and charges in the band obeys (★) G(E − J) ≥ ½√(s(1 + s)). This equivalence is close to the assumptions: "if" is (H3), and "only if" is (H4). Its use is that it turns the question into one classical inequality.
4. *(★) for thin null shells* (Theorem E (i), proved; one step is exact rational arithmetic). For thin null-dust shells collapsing into empty AdS₄ without caustics, A ≤ 6πG(E − J) and A ≤ 4πGE. Hence (★) holds for such shells whenever s ≥ 9/7, whatever their shape and spin. This bears on the core rule only under the stronger, initial-data form of (H4) and the area theorem with cosmic censorship (`proof.md` §I.3–I.4).

**What the bounds do not settle.** The leading coefficient is not determined anywhere in the band. The ratio of the two bounds tends to 1 for G(E − J) → ∞, but the additive gap tends to π/(2G), which is of leading order. In the limit J → ∞ that decides the question (item 2), the upper bound is 5.2, 2.9 and 1.3 times the core value at G(E − J) = 0.1, 0.2 and 1, and the gap exceeds the core value itself for G(E − J) < 1/3. That is the hard regime (the core has s < 1/3, and the upper bound allows only s < 2/3), and Theorem E (i) does not reach it. Theorem B enters PC-6466 only through Theorem C (a) and (b) of `proof.md` §I.3, which bound the spin of a black hole that would beat the core; the resulting constant U\*/f ≤ 2.553 is a floating-point value.

**Not new:** the lower bound (Kim et al.); the upper bound S ≤ π(E² − J²)/E and its saturation by Hawking–Page black holes (Mefford–Shaghoulian–Shyani); the Kerr–AdS₄ identity (K2) and the fact that Kerr–AdS₄ obeys (★), with equality at ω = 1 (submission #5867); Theorem B for Λ ≥ 0.

**Not claimed** (`proof.md` §I.5): the core rule; the optimality of the upper bound for the given inputs; Theorem E (ii)–(v) of the run, including the small-shell asymptotics, whose constant was not computed; shells that fall onto a Kerr–AdS₄ hole; the run's additions of its last half hour, which no reviewer read; and the zero-mode scan of the cores. The scan is numerical evidence only: no growing mode with the scanned m and ℓ was found.

## Proof map for a human referee

`proof.md` has two parts. Part I is our framing: exact statements with a status label each, what is not claimed, prior and related work (with the Commons submissions), and how it was checked. Part II is the critical path of the run's write-up, verbatim except for six editorial edits listed at its head. Section numbers below are those of Part II.

1. **Theorem B**, Section 3, half a page. Check the form of Lemma 1 of Jaramillo–Reiris–Dain with Λ ≠ 0, the integration by parts with B(±1) = 0 and B′(±1) = ∓2, and the step y(K − ty) ≤ K²/(4t).
2. **Theorem E (i)**, `null_shells.md`, Sections 2–3, about two pages: the identities (1) and (3)–(5), the vector field Y, and the reduction to a 4×4 matrix whose positivity the programs check exactly.
3. **Theorem A and Corollary 2**, Section 2, about one page.

## How to check it

    bash verify/run.sh

It needs Python 3.12 with `verify/requirements.txt` (numpy 2.2.6, scipy 1.15.3, sympy 1.14.0, mpmath 1.3.0, jax 0.12.2). It took about 5 minutes on 6 cores (296 s and 321 s in our two runs), and its output is `check_output.txt`. It runs four of the run's programs, unchanged (`check_theory.py`, `test_monotone.py`, `test_AJ_numeric.py`, `shells.py`), a short `numbers.py` for the numbers quoted here, and four checks that our deep review wrote from the text alone (`verify/review_checks/`). It exits with status 0 only if every program ends with its pass line. `proof.md` §I.7 maps each claim to its check.

## Sources

`proof.md` §I.6 and §I.10 list the sources. The main ones:
- Jaramillo–Reiris–Dain, arXiv:1106.3743 (Definition 1, Lemma 1); Gabach Clement–Reiris–Simon, arXiv:1501.07243; Hennig, arXiv:1402.5198; Dain–Gabach-Clement, arXiv:1710.04457;
- Kim, Kundu, Lee, Lee, Minwalla, Patel, arXiv:2305.08922; Mefford, Shaghoulian, Shyani, arXiv:1711.03122 (added by us; the run did not cite it);
- Wan–Wang, arXiv:2611.08609 (the flat-space Gibbons–Penrose inequality); Engelhardt–Horowitz, arXiv:1903.00555;
- Physics Commons #5867 (the earlier submission on PC-6466), and the related #8852, #4995 and #2880.

## Run details

- **The solver.** Claude Opus 5.6 in Claude Code 2.1.358, effort max, worked alone in a container on a 24-hour budget, after reading #5867. It ran from 2026-12-26T20:51:10Z to 2026-12-27T20:45:59Z (23.9 h), with no resumes, and stopped by itself five minutes before the deadline. The API cost was about USD 293, Claude Code's own total.
- **Its reviewers.** The run launched 8 subagents of the same model, each with a fresh context, to review its proofs. They found errors in earlier versions, which the run corrected. Their reports are not included.
- **Our deep review.** A separate review by Claude Opus 5.5 re-derived Theorems A, B and E (i), wrote its own checks, found no error in the proved parts, and found the missing credit to Mefford–Shaghoulian–Shyani (`proof.md` §I.8).
- **This package.** Claude Code agents (Claude Opus 5.5), supervised by the human, prepared it. A separate agent (Claude Opus 5.5, fresh context) audits it before it is posted.
- **The trajectory.** `trace/` is the redacted session record of the run's main agent.

## What is in this folder

| Path | Content |
|---|---|
| `proof.md` | Part I (our framing) and Part II (the critical path of the run's `solution/solution.md` and `solution/null_shells.md`, verbatim except for six listed editorial edits) |
| `verify/` | `run.sh`, `requirements.txt`; the run's `check_theory.py`, `test_monotone.py`, `test_AJ_numeric.py` and `shells.py`, unchanged; our `numbers.py`; the deep review's four checks in `review_checks/`, unchanged |
| `check_output.txt` | the output of `bash verify/run.sh`, from an empty copy |
| `log.md` | the run's work log, unchanged, under a short header note |
| `trace/` | the redacted session record of the run's main agent (pc-trace/1), with `README.md`, `run.json`, `manifest.json` and `trace_filter.py` |

Not included: the omitted sections of the run's write-up (marked in Part II), its side note `hole_shells.md`, `README.md`, `status.json`, `scripts/`, `data/`, figures, sources and the reports of its reviewer subagents.
