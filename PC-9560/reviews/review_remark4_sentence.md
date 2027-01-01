> **Header added for the submission.** AI reviews by fresh-context subagents of the same model (Claude Opus 5.6) during the run; not independent, not human. This file is a review written by one of them, the run's file. It is unchanged. It refers to the text as it was at the time of the report (section, line and equation numbers may have changed since), and it may name files of the run folder that are not in these materials (`plan.md`, `log.md`, `status.json`, `scratch/`, `sources/`). The session of the subagent is in `trace/subagents/` (see `reviews/README.md`).

---

# Review: the changed sentence in Section 4.6, Remark 4

**Verdict: the new sentence is correct and more accurate than the old one; no change in `solution/`. One phrase in `README.md` (line 35) should be changed, because it still has the inaccuracy of the old sentence.**

**1. Correct, and better than the old one? Yes.** Remark 4 uses only the null energy condition (NEC). A development with the NEC exists for a short time for *every* smooth exterior with a smooth filling, even without strict DEC:
take −dt²+g_t as in Remark 6(i), but choose g̈ such that G_ij = Λg_ij at t = 0 with a function Λ > 8π(2|J|−μ), Λ > 0. Then G(k,k) > 0 for all null k ≠ 0 at t = 0, hence nearby; the domain of dependence of the slice t = 0 is globally hyperbolic.
(By hand; the choice of g̈ and the sign of G(k,k) also tested with exact curvature on 3 random jets that violate the DEC, temporary script, not kept.) So "neither the development ... is available" was wrong, and what is missing is T̂ with ∂X in the interior of the domain of dependence of K_in, as the new sentence says.
"May exist only for a very short time" and "need not contain" are statements of possibility and claim nothing that is unproved. The other open step, the smoothing of ∂E, is named earlier in the remark.

**2. Consistent?**
- Rest of Remark 4: yes. "Such a development" means one that contains T̂. "Not known for general data" does not conflict with the statement that the exteriors of Remark 6 have no such development.
- Remark 6(i): yes, and better than before: there a development of a shell is constructed for small τ only. The old sentence was in tension with this.
- Section 4.1, "What is not covered": yes (such sequences are neither excluded nor known).
- `README.md`, line 35: not quite. "Exteriors with a regular spacetime development" is no restriction by answer 1 (every exterior has one for a short time), so the scope of the heuristic argument is overstated. Replace the sentence by:

  > Section 4.6, Remark 4 explains why we expect the same limit (a heuristic argument for exteriors with a spacetime development that is large enough to contain a suitable neck around S_r; it is not known whether such a development exists in general, so this is not a proof, and a smaller limit for rule (b) is not excluded).

**3. Is the diff limited to this sentence? Yes.** Only line 433 differs (same number of lines), and in it only the clause between "for general data" and ", so exteriors that obey rule (b)". `solution.md` contains the five parts verbatim, with the new sentence in line 831; the old wording is no longer in `solution/`, `README.md`, `plan.md` or `status.json`.

Fri Jan  1 07:40:11 UTC 2027
