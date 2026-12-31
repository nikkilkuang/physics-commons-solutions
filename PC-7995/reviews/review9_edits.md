# Review 9: the last edits (version 10 to version 11), README, status file and list of reviews
Thu Dec 31 19:01:28 UTC 2026

**Version reviewed:** `reviews/versions/solution_v11_1851Z.md`, sha256 `4fc97e2d84af259fcf2d1cbe2fb1069552f02403768bad7379ea87b01b3117f9` (identical to `solution/solution.md`), compared with `solution_v10_1826Z.md`, sha256 `00d59ff7285fa6b4b90446cff9520456d0d6d3d428f64a69d936eda94695c6e0`. I recomputed the diff; the supplied one is complete.
Also: `README.md` (sha256 `50d0af88…`), `status.json` (`6606fca5…`), `reviews/README.md` (`8c11b018…`).

"l. n" is line n of version 11; "R7", "R8" are the reports `review7_final.md`, `review8_sec76.md`; "DR" is gr-qc/0411075. The reviewer is an AI instance with a fresh context.

## Verdicts

| Task | Verdict |
|---|---|
| 1. The changed places | **correct after a small repair**: two new parentheses in the proof of Lemma 7.6 are not true as written (l. 595 "nothing else changes"; l. 593, formula for $\partial_{p^A}f$). Every other change is **correct as written**. |
| 2. The points of R7 and R8 | **all were dealt with, none is missing**. The answers are correct, except that the two parentheses just named (R7 item 12, R8 items 6 and 7) need the repairs below. |
| 3. README, status file, list of reviews | **correct after a small repair**: README l. 9 leaves out a condition of Corollary 7.7 (bound for the momenta); two sentences call version 10 the "final version"; the summary of R8 is incomplete. |

No statement of a theorem, lemma or corollary is affected, and no proof has a gap because of an edit.

## Repairs

**A. l. 595, "nothing else changes": not true.** The remark on $\partial_u\partial_v\Omega$ in the set $B$ is right, and so is the remark on the sign of $\partial_ur$: neither the proposition nor its proof uses it. But DR's sketch needs the same correction in two more places.

* *Derivatives of $f$.* DR claim $|\partial_uf|,|\partial_vf|,\dots\le2N$ for small $\delta$ (label `fderivbound`). On the segment $v=0$ the norm contains $\partial_uf$ but not $\partial_vf$, and the Vlasov equation determines $\partial_vf$ there. For small $f$, $\Omega=1$, nearly flat metric and $p^A=0$ it gives $\partial_vf\approx-(p^u)^2\partial_uf$, which can be almost $N^2$ however short the segment is.
* *$\partial_u\partial_vr$.* The proof needs a bound for it (in $\partial_u^2\tilde r$ and in the derivatives of the Christoffel symbols), but DR's definition of $A$ contains none. The equation for $r$ determines it at each point, as for $\Omega$.

I went through the sketch with constants depending on $N$ in all three places. They enter only in terms that are integrated over the length of the segments, and they can be fixed without circularity. So Proposition 2 and Lemma 7.6 stand. R8 contains the same sentence. Suggested text:

> In the proof, which DR sketch in an appendix, the bounds for $\partial_u\partial_v\Omega$ (in the definition of the set $B$) and for the first derivatives of $f$ have to be larger constants depending on the norm instead of twice the norm, and a bound of this kind for $\partial_u\partial_vr$ has to be added, since the equations determine these derivatives at each point (for $f$: the derivative transversal to a segment). The rest of the argument does not change.

**B. l. 593, $|\partial_{p^A}f|_\gamma=r^2|\partial_{\sqrt L}f|$.** This holds for $\partial_{\sqrt L}$ at fixed $(u,v,p^u)$. The sentence before it uses the variables $(u,v,\vartheta,\sqrt L)$, and at fixed $\vartheta$ the right side is $r^2\big|\partial_{\sqrt L}f+\frac{\sqrt L}{r^2+L}\partial_\vartheta f\big|$. The extra term is bounded, so the conclusion is right. Add "with $\partial_{\sqrt L}$ at fixed $p^u$". (Point 1 of R8 has this qualification; its item 7 does not.)

**C. README l. 9, last sentence.** "in Section 7.6 also to the sup norm of f near the horizons": add "with a fixed bound for the momenta there". By (2) of Corollary 7.7 the momenta are at most $P_{\max}$, and how small $\sigma$ must be depends on $P_{\max}$. Without this the README claims slightly more than is proved.

## Checked and found correct

* *7.1 (l. 468, 480, 482).* The formula for the Hawking mass and its sign; the change by $O(\sigma)$ uniformly in $r$ (with the weights of (i), $r$ changes by $O(\sigma)$ and $\partial_sr,\partial_nr$ by $O(\sigma/r)$); (H1) for the perturbed data out to infinity; (ii) suffices for $N_g$ and, by (6.6a), for the Casimir term. The proof of Theorem C uses of asymptotic flatness only what l. 468 says.
* *Before and in Lemma 7.6 (l. 566–572).* $\Omega=1$ on $\Sigma$; closeness at equal $s$ follows from closeness at equal points, as claimed; a base sphere in $\Sigma_c$ removes the objection of R7 and R8; the constants do not depend on the data.
* *l. 595, the rest.* Both segments have the length $d'+d''<d_*$, so DR's proposition gives the whole square. DR's norm is controlled by the listed quantities ($1/p^u=\Omega^2p^v/\nu^2$ is bounded by the momenta). The remark on the momenta over the added pieces is right: $f$ has compact support, so the speeds are bounded away from that of light.
* *Corollary 7.7 (l. 597–607).* The new wording of (2) is the same case distinction as before; $2\partial_vr$ and $-2\partial_ur$ are the sum and the difference of $\partial_sr$ and $\partial_nr$; the choice of $s_\pm$ is possible, and $\Sigma_c$ stays inside the piece in (2) for data close to the shell.
* *Others.* l. 28 (agrees with l. 171); l. 218 (the area at time $s$ is right, also where $\dot r=0$); l. 34, 112, 670, 687, 707, 717, 726–728. No equation tag occurs twice, and the delimiters in all changed lines are balanced.
* *Status file and list of reviews.* The summaries of reports 5, 6 and 7 agree with the reports; the README is right about the class of data, (H1), $t_1$ and what is cited; `status.json` is valid JSON and no placeholder is left.

## Smaller points

1. `status.json` l. 5 and `reviews/README.md` l. 17: "final version of Lemma 7.6" (and Corollary 7.7). R8 reviewed version 10, and the wording of both statements was changed after it. Write "the version of Lemma 7.6 and Corollary 7.7 in `solution_v10`".
2. Same lines, "one-word repair": R8 says "small repair" and that without it the lemma, read on its own, is not true. R8 also asked for a small repair in "other changes" (Corollary 7.7 missing in Section 10, $P$ used twice), which the summary omits.
3. README l. 3, "the reviews … of all later changes": the changes from version 10 to version 11 are covered only by this report. Add it to `reviews/README.md` and `status.json`.
4. l. 599 (1): condition (ii) uses $S$, which is defined through (H1) or in Lemma 7.5, and here neither is assumed yet. Add "($S$ is the part of $\Sigma$ outside the first sphere with $\partial_ur=0$ or $\partial_vr=0$)".
5. l. 595: "$\partial_ur\ge0$ on a part of $\mathcal V$" is true in the application. For the general $\mathcal V$ of the lemma write "may be $\ge0$".
6. l. 567 (optional): as the base sphere $s=0$ lies in $\Sigma_c$, write $s_-\le0\le s_+$, $s_-<s_+$.
7. l. 728: $s$ is not "used only in Lemma 7.6 and Corollary 7.7", since $\partial_sr$ and $\partial_nr$ occur in 7.1. Add $\partial_s$, $\partial_n$ to l. 726.
8. l. 34 (optional; also l. 460, unchanged): "the remaining Cauchy surfaces": add "spherically symmetric, asymptotically flat".

## How, and what I did not check

By hand: all changed lines, and what they use in 1.1, 2, 3.4, 6.3, 7.1–7.6 and Appendix B; DR Sections 2–7 and 11 and the appendix with the proof of Proposition 2, in the TeX source; reports 5 to 8. Scripts in `scratch/review_L/`: `l1_symbolic.py` (Hawking mass, null derivatives, repairs A and B), `l2_numeric.py` (closeness at equal $s$; $\sup_r|m-m_0|/\sigma\le2.0$ up to $r=10^6M$ for two slices), `l3_text.py` (delimiters, tags).

Not checked: everything outside the diff, in particular the proofs of Theorem C and Lemma 7.5 and the unchanged steps of Lemma 7.6 (read only as far as needed); DR Sections 8–10; the scripts and runs of Section 8 (I only counted the 50 PASS lines in the stored output); the novelty statements; what README and status say about Theorems A and B and about reports 1 to 4.
