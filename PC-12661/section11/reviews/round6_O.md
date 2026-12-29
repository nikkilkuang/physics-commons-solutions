# Round 6, reviewer O: Section B.R of `section11/carryover.md` and the sentences on standard results

Started 2026-12-29 09:49 UTC (`date -u`). Line numbers are those of `carryover.md` and of `prior/package/proof.md` ([A]) as copied at 09:49; the three reviewed files had not changed at 10:00.

**Result.** FATAL 0, GAP 0, MINOR 3, COSMETIC 2. Every short proof in (b) and every statement in (c) is correct and sufficient for the use named there. No verdict on A1–A7 is touched.

## Findings

**M1 (MINOR). The list in the second paragraph of B.R (l. 366) is not complete, and two of its entries can be removed.**

Missing, although B0–B7 use them, A.R lists them, and (a) does not mention them:
* *uniqueness for (5.2) by the maximum principle* (A.R, l. 481). Used in B6, Step 4 (l. 301: "and the uniqueness (the zero-order coefficient in (5.2) is negative)"). Fix: add it to the list. Or give the proof: the difference $h$ of two solutions vanishes on the boundary and satisfies $a^{ij}D_{ij}h+b^iD_ih+c_0h=0$ with $c_0<0$; at a positive maximum the left side is negative; the same for $-h$. Or cite the article *Hopf lemma*, which is in (a) and states the weak maximum principle for $c\le0$.
* *Meyers' estimate* [Me, Theorem 2]. Used in B5, Step 2 (l. 281). A.R has it under "Opened sources" (l. 471), not among the results quoted from memory, but the sentence in B.R speaks of all results of A.R that do not occur in (a). A.R also says that the displayed estimate was not legible. Fix: name it, with "opened, according to A.R".

Can be removed:
* *The coordinate formula for the scalar curvature.* The article *Scalar curvature*, which is in (a), contains the formula for the scalar curvature in terms of the Christoffel symbols (raw text `wiki2/a21.txt`, l. 17–21). This is the formula from which A2 derives (A2.2).
* *The Hölder continuity of the inverse of a quasiconformal map.* It follows from (a) in two lines. $F^{-1}$ is quasiconformal, so it is conformal for a measurable, uniformly elliptic metric. By Theorem 2.2 of arXiv:1903.11301, applied to $F^{-1}$ and polarized, its components are weak solutions of the corresponding equation $\mathrm{div}(A'\nabla\cdot)=0$. De Giorgi's theorem gives the Hölder continuity.

The other entries are right: maximum principle on unbounded domains (B1a, Step 2; Proposition B.6, Step 3), difference quotients (B5, Step 1), Arzelà–Ascoli and Schauder (B6, Steps 3 and 4), the inputs of A7 (B7). The remaining results of A.R are either covered by (a) and (b) (Poisson integral, unique continuation, weak solutions, transmission regularity, interior regularity, Sobolev embeddings) or not used in B0–B7 (strong maximum principle for weak solutions, boundary regularity for the Dirichlet problem for $\bar z$).

**M2 (MINOR). Item arXiv:1903.11301 (l. 372): the hypothesis $F\in W^{1,2}_{loc}$ is missing.** For a metric that is only measurable, "a homeomorphism that is conformal for $\bar q$" can be read as "conformal almost everywhere", and then the consequences are false. Example: $F(x,y)=(x+c(x),y)$ on $(0,1)^2$, $c$ the Cantor function. $F$ is a homeomorphism onto $(0,2)\times(0,1)$ with $DF=1$ almost everywhere, but $\int\mathrm{Jac}(F)=1$, the area of the image is $2$, and $F$ maps a null set to a set of area $1$. The paper has the hypothesis in its definition of a quasiconformal mapping (Section 2, before (2.1)), and A.R states it (l. 475, "a $W^{1,2}_{loc}$ homeomorphism that is conformal …"). All maps to which the text applies the item come from the measurable Riemann mapping theorem, so nothing else changes. Fix: "$F:\Omega\to\Omega'$ a homeomorphism in $W^{1,2}_{loc}$ that is conformal for $\bar q$". In the same item, $u=\mathrm{Re}\,w$ has finite Dirichlet integral only if $\Omega'$ has finite area; say "for open subsets with bounded image".

**M3 (MINOR). `carryover.md`, paragraph after the table "Outcome" (l. 21), last sentences.** "The others are listed in B.R, with a source, of which I read only the statement, or with a short proof." This is not true for (c), whose facts have neither. `short_version.md` and `README.md` state this exception. Also, "The others" can be read as "the other results of A.R". Fix: "The additional ones are listed in B.R, with a source, of which I read only the statement, or with a short proof; a few elementary facts are only named."

**C1 (COSMETIC). L. 366, "The following results of A.R, which B0–B7 use as well, do not occur in (a), apart from the divergence theorem: …".** This says that the divergence theorem does occur in (a), or that it is in the list. Neither is the case. Fix: "Besides the divergence theorem, B0–B7 use the following results of A.R that do not occur in (a): …".

**C2 (COSMETIC). Three details.**
* L. 371: Alessandrini and Nesi assume that the plane domain is simply connected (they need the stream function $v$). Write "in a simply connected plane domain". Lemma B.1 uses it on a disc.
* L. 394, (b6): in "Lemmas B.1, B.7, B5" the last one is the section on A5, not Lemma B.5. Write "Lemmas B.1 and B.7; B5, Step 2".
* *Hilbert's nineteenth problem*, for De Giorgi's theorem: the article calls the theorem an a priori estimate, but it states only that $u$ is Hölder continuous, not on what the constants depend. Proposition B.6′(d) (convergence of $v_j$) needs the uniform estimate. One clause would do.

Not counted, because it is outside the passages: l. 3 names [Wa], [Ki] and Alessandrini–Nesi as the sources that are not in the reference list of the package. The paper arXiv:1903.11301 is a fourth one.

## What I checked

**1. Mathematics of (b) and (c).** I re-derived every item. Formulas marked * were also checked with computer algebra or numerically (my script, not the one in `checks/`).
* (b1), (b2), (b4), (b14): correct. In (b1) the fixed subspace is a line because the action is not trivial.
* (b3)*: correct, including $\mathrm{Re}(\mathsf k\,y^2d\bar y^2)=\mathrm{Re}\,\mathsf k\,(t^2dt^2-t^4d\phi^2)+2\,\mathrm{Im}\,\mathsf k\,t^3dt\,d\phi$, which gives the three components in B0, and the formula for the 1-form.
* (b5)*, (b6), (b7), (b8): correct and sufficient for Lemmas B.1 and B.7, B5, and Step 3. In (b8) the Hopf lemma in the form of the cited article applies to $\log\lvert\mathsf f\rvert$.
* (b9): correct. The step "By the Jordan curve theorem the complement … consists of $k$ disjoint connected open sets" needs this short argument, which I filled in: the image minus $J_j$, the image of the $j$-th boundary circle, is connected, so it lies on one side of $J_j$; let $U_j$ be the other side. The image of a two-sided collar of $J_j$ has one half in the image of the rest and the other half in $U_j$. Hence every component of the complement, whose boundary meets some $J_j$, is $U_j$. This is enough for the use in B1b.
* (b10): correct; $\bar Z\to\infty$ at the end gives the compactness.
* (b11): correct; "1/4R" means $1/(4R)$. With $w_0=0$ it gives $\lvert k_n\rvert\le4R$ in Step 3.
* (b12)*: correct; the norm of $\Delta\tilde v$ is even $\le2^{1/6}\lVert\Delta v\rVert_{L^6}$.
* (b13)*: correct, with the sign of the kernel in Lemma B.4.
* (c): all five facts are true as stated.

**2. Places.** I looked up every place named in (a), (b), (c). Each of them uses the result (for B3, item 3, and B6 the use of (b5) is at the $e_l$ and only implicit). I found no wrong place.

**3. Sources.**
* arXiv:1903.11301, against `arxiv_p1/p.txt`: Theorem 2.2 is quoted correctly up to M2 (the write-up uses one direction of an equivalence). (1.6) and (1.8) are inverse to each other*. A map with the dilatation (1.6) is conformal for the metric with the matrix $A^{-1}$, and $\sqrt{\det\bar q}\,\bar q^{-1}=A$ for it*. The metric with the matrix $A$ has the dilatation $-\mu$*. The introduction does name the metric with the matrix $A$ ("induced by the matrix A") and calls the map conformal in it. So the remark in parentheses is right. The inverse is stated as known in the proof of Lemma 2.1. The consequence on null sets and on the change of variables is right: $E\mapsto\lvert F(E)\rvert$ and $E\mapsto\int_E\mathrm{Jac}(F)$ agree on open sets with bounded image, hence on Borel sets; the same for $F^{-1}$.
* arXiv:1810.03003, 2206.07884, 1111.5888, 0710.3680 (I opened the arXiv versions): the statements in l. 370, 371, 373 and 374 are right, up to C2. For [Ki]: $\gamma\in(0,\frac14]$, the interface is $C^{m+1,\gamma}$ (1.13), $u,F\in C^{m,\gamma}$ on each side is assumed (1.15), Section 3 assumes $m\ge1$, and the abstract attributes $m=0$ to Li–Vogelius and Li–Nirenberg. The induction from the Hölder estimate works (with a smaller $\gamma$, which is harmless). It also covers the use in Proposition B.6′: $v_j\to v$ uniformly with bounded Hölder norm, so $v_j-v\to0$ in a weaker Hölder norm.
* All 29 Wikipedia articles named in (a) are among the saved raw texts, and each of them states what (a) says (for De Giorgi's theorem see C2). The remarks on Rellich's theorem ($p<n$) and on the uniformization theorem in Step 1 are correct.
* Quotations: B.R contains no passage in quotation marks. The titles, authors and arXiv numbers are right.

**4. Second paragraph.** See M1. I compared A.R item by item with the text of B0–B7.

**5. Style and claims.** Apart from M3, C1 and C2 I found nothing unclear or contradictory, and nothing that should be cut. The passages in `short_version.md` and `README.md` are correct and agree with B.R.

**Not checked.** The proofs in the sources; the papers that B.R says were not opened (Li–Vogelius, Li–Nirenberg, Savin); [Me]; the inputs of A7. B0–B9 only as far as needed to look up the uses. I did not run `checks/check_br_facts.py`.

## Verdicts

| Item | Verdict |
|---|---|
| (a), statements about the sources | NOT REFUTED BUT INCOMPLETE (M2: one hypothesis; C2) |
| (b1)–(b14) | NOT REFUTED |
| (c) | NOT REFUTED |
| places named in B.R | NOT REFUTED |
| second paragraph of B.R (results of A.R without a source in (a)) | NOT REFUTED BUT INCOMPLETE (M1, C1) |
| `carryover.md`, paragraph after "Outcome" | NOT REFUTED BUT INCOMPLETE (M3) |
| last paragraph of `short_version.md`; paragraph in `README.md` | NOT REFUTED |
| verdicts on A1–A7 | not affected by any finding |

Finished 2026-12-29 10:00 UTC.

END OF REPORT
