# Review 7: Lemma 7.6, small perturbations on all Cauchy surfaces, the last changes, README and status
Thu Dec 31 18:47:52 UTC 2026

**Version reviewed:** `solution_v9_1810Z.md` (`reviews/versions/solution_v9_1810Z.md`), sha256 `61d9f782277eab2dbede32cb8fa9d92361d5e080db3d5c71cf534242dc854a9f`.

Also reviewed: `scratch/final/preview/README.md` (sha256 `97c075dc3a3b0b4481796be12ff81ed941d3ea9ad225888e529a90cacab5a395`), `scratch/final/preview/status.json` (sha256 `554b2256bd850b040866a9eeaa98cfe979c61663f23d4e4bae17d6a8dbd18f06`), and the two diffs v6 to v9 and v8draft to v9 (I recomputed both; they are complete).

"l. n" is line n of the reviewed file. DR is Dafermos-Rendall, gr-qc/0411075. The reviewer is an AI instance with a fresh context whose task was to find a gap. No human took part.

## Overall verdict

There is no gap: Lemma 7.6 is correct, and together with Lemma 7.5 and Theorem C it proves the statement in italics at the end of 7.1 for every spherically symmetric, asymptotically flat Cauchy surface of the maximally extended shell spacetime, once two small repairs of the wording are made; all other changes are correct, and README and status agree with the text apart from their placeholders.

| Point | Verdict |
|---|---|
| 1. Lemma 7.6 and its proof | **correct after a small repair** (base sphere of the arclength) |
| 2. "Small perturbations" (l. 588) and the end of 7.1 (l. 480, 482) | **correct after a small repair** (domain of the matter integral in the definition of "small"; meaning of "asymptotically flat"); no Cauchy surface is left out |
| 3. All other changes | **correct as written** |
| 4. README and status | **correct as written**, once the placeholders are filled |

Neither repair touches Theorems A and B and Corollaries 1.2 and 1.3, which answer the problem. They concern only Section 7.6 and the definition of "small" in 7.1.

## Point 1. Lemma 7.6 and its proof: correct after a small repair

**Repair (l. 564, 568).** Write "measured from a fixed sphere *in $\Sigma_c$*". The functions $r$ and $r_0$ are compared at equal $(u,v)$, that is at equal $s$. If the base sphere is outside $\Sigma_c$, the hypotheses, which concern only $\Sigma_c$, do not control the arclength between it and $\Sigma_c$. Then $s$ can be shifted by an amount that is not $O(\sigma)$, and $|r-r_0|\le C\sigma$ can fail. In the application (l. 588) the base sphere can be chosen in $\Sigma_c$, so nothing else changes.

**Data (l. 572-574).** Correct. $g(\partial_u,\partial_v)=-\frac12\Omega^2$, so for $\Omega=1$ the two vectors are the unit tangent and the unit normal. $\mathsf g$ gives $r$ and $\partial_vr-\partial_ur$. The angular part of $\mathsf k$ gives $\partial_ur+\partial_vr$. The tangential derivative of $\ln\Omega$ is $0$, and its normal derivative is the radial component of $\mathsf k$. Equations (7.7) give only the mixed derivative $\partial_u\partial_v$. The other second derivatives come from differentiating these first derivatives along $\Sigma$, and this is where $C^2$ of $\mathsf g$ and $C^1$ of $\mathsf k$ are used. The text does not say so (item 2). (7.7) is identical to (evol1), (evol2) in DR, Section 5. I also derived it from the Einstein tensor.

**Particles (l. 576-578).** Correct. I derived (7.8) from the geodesic Lagrangian (both components). The weights are $T_{uv}=\frac{\pi\Omega^2}{4r^2}\iint\nu^2f\,d\vartheta\,dL$ and $\gamma^{AB}T_{AB}=\frac\pi{r^2}\iint Lf\,d\vartheta\,dL$. On $\Sigma$ the energy is $\nu\cosh\vartheta$ and the radial momentum $\nu\sinh\vartheta$, so momenta at most $P$ give $|\vartheta|\le\mathrm{arsinh}\,P$ and $L\le P^2\max r^2$.

**Causal curves (l. 580).** Correct. Towards the past $u$ and $v$ do not increase, so the conditions $u\le-s_-$, $v\le s_+$ are preserved until $u+v=0$.

**First derivatives (l. 582).** Correct. $|d\vartheta/d\tau|\le\max_a|\partial_a\ln(\Omega\nu)|$ and $|\partial_a\ln\nu|\le|\partial_ar|/r$ for all $L$, so the momentum bound depends only on $c$. The estimate at $u+v=\tau'$ uses only the past of the point. Gronwall gives a constant $C_1$ that does not depend on $\sigma_0$. $G_1$ is continuous and $G_1(0)\le C\sigma$, so the set of $\tau$ with $G_1(\tau)\le c$ is open and closed.

**Second derivatives (l. 584).** Correct; nothing uncontrolled is used. The right sides of (7.8) contain first derivatives of $r$ and $\ln\Omega$ only, so their first derivatives need $G_2$ and nothing more. *Near $L=0$:* $\nu$ is smooth in $\sqrt L$, and $\sqrt L=r|p_\perp|$, so a $C^1$ bound for $f$ on the mass shell bounds $\partial_{\sqrt L}f$. The derivative $\partial_Lf$, which may behave like $L^{-1/2}$, never occurs, because $T_{uv}$ and $\gamma^{AB}T_{AB}$ are differentiated with respect to $u$ and $v$ at fixed $(\vartheta,L)$. The differentiated equations (7.7) are linear in the second derivatives, with coefficients bounded by $G_1$.

**DR, Proposition 2 (l. 586).** It says what is needed, and its hypotheses are met.

* The constraints on the two segments and the compatibility condition at the corner hold because the data are induced by a smooth solution near the segments.
* DR's norm contains only derivatives of $r,\Omega$ tangential to the segments, $f$, its first derivatives, and the size $S$ of the momenta. So the proof controls more than is needed. The change from $(\vartheta,\sqrt L)$ to DR's $(p^u,p^A)$ is bounded on the support of $f$.
* DR's $\delta$ depends only on the norm, not on $k$, and the solution is unique among $C^2$ functions. So smooth data give a smooth solution.
* DR state the result for two segments of the *same* length and the square over them. The text says "the whole rectangle". Here both segments have the length $d'+d''<2d'<d_*$, so the proposition applies (item 3).
* "Norm at most $2\mathsf N$" for small $d''$ is not only continuity where the momenta are concerned. If $u_*=-s_-$ or $v_*=s_+$, the segments leave $\mathcal V$, and just outside $\Sigma_c$ the momenta are not bounded by $P$. The claim is true: particles are slower than light, so those over the end of a segment come from the interior of $\Sigma_c$, and for small $d''$ so do those over the added piece (item 4).

**Contradiction with maximality.** Correct. Let $E$ be the square. Its lowest corner has $u+v=\tau_*-2d'>0$, so $E$ lies above $\Sigma$. If $z\in E\cap\mathcal Q$, all points of $E$ in the past of $z$ are in $\mathcal Q$. So $E\cap\mathcal Q$ is a past set in $E$ that contains both segments, and by uniqueness the two solutions agree on it. A point on or above $\Sigma$ in the past of a point of $E$ is in $E$ or in the past of an end point of one of the segments, hence in $E\cup\mathcal Q$. So $\mathcal Q\cup E$ is a globally hyperbolic development of the same data. The null coordinates are fixed by $\Sigma$, and maximality gives $(u_*,v_*)\in\mathcal Q$.

## Point 2. "Small perturbations" and the end of 7.1: correct after a small repair

**Repair (a): the matter integral (l. 480, used in 482 and 588).** The definition of "small" contains the integral of $E_S|f-f_0|\,dr\,dq_S\,dL$ over the part of $\Sigma$ outside $p_0$, with $q_S=p(\partial_r)$. If $p_s$ is the momentum along the unit tangent and $r'=dr/ds$, then $q_S=p_s/r'$ and $dr\,dq_S=ds\,dp_s$, so $E_S\ge|p_s|/r'$. On a slice through the bifurcation sphere $r'$ vanishes there for the shell. For a time-symmetric perturbation it still vanishes at $p_0$, and then the integral is $+\infty$ (it diverges logarithmically) as soon as there is matter with $p_s\ne0$ at the neck, however little. So the definition excludes perturbations that 7.6 is meant to cover. On slices through the past horizon (H1) does not hold for the shell, so "outside $p_0$" is not defined by 7.1 there. This makes the statement weaker than intended, not false. The proof does not need the inner part. Suggested text for l. 480:

> The integral of $E_S|f-f_0|\,dr\,dq_S\,dL$ over the part of $\Sigma$ outside the sphere $Y_0$ (where $r\ge r_b$) is small. [...] As $E_S\ge1$ and $r_b<a_L$, this gives the claim for $N_g$; and $0\le\omega_0\le M_b-M_0$.

The bound "local energy at most $CE_S$" is then not needed. The masses are Hawking masses, and $\mathfrak D$ involves only good particles, which have $r>a_L>r_b$.

**Repair (b): asymptotically flat (l. 468, 480, 482).** L. 468 explains it as "goes to spatial infinity". This suffices for Theorem C. It does not suffice for "the Hawking masses on $\Sigma$ change by $O(\sigma)$, uniformly in $r$" (l. 480). On the spacelike slice $t=r_*-\ln r$, for example, $r'\approx\sqrt{r/2}$, and the stated weights allow a change of $m$ of order $\sigma r$. Say in l. 480 that $\Sigma$ is asymptotically flat in the usual sense ($r'\to1$, $\mathsf k=O(r^{-2})$). It is enough that $r'$ and the derivative of $r$ along the unit normal are bounded on $\Sigma$.

**With these repairs the lemmas and Theorem C prove the statement in italics.** I checked:

* *Zeros.* Where $\partial_vr=0$ its derivative along $a\partial_v-b\partial_u$ is $b\Omega^2/4r$; where $\partial_ur=0$ that of $\partial_ur$ is $-a\Omega^2/4r$. Both are right, so the zeros are simple and move by $O(\sigma)$. Far out, the weights at infinity keep $\partial_ur<0<\partial_vr$.
* *The two cases.* Either the zero of $\partial_vr$ is not inside that of $\partial_ur$, and (H1) holds, or Lemma 7.5 applies. Both occur for slices through the bifurcation sphere (see below).
* *Hypothesis of Lemma 7.5.* For the shell $\mathcal T$ is compact, with $r>0$, in the closed white hole region. A slightly larger triangle $\mathcal V$ is still in the vacuum region. The new $\mathcal T$ lies in $\mathcal V$, and $\mathcal V\subset\mathcal Q$ by Lemma 7.6.
* *The new slice.* $M_0'$ is close to $M$, because $r$ is close to $2M$ on $\mathcal T\cap\{v=v(p_0)\}$. $\Sigma$ and $\Sigma'$ agree in $r\ge r_b$, so $M_b,M_{ADM},N_g,\mathfrak D,t_1$ are the same, and $\omega_0'\le M_b-M_0'$ is small.
* *Hypotheses of Theorem C.* They hold with a margin: $M^\delta\le\frac12\eta_0$ in the first condition of (A), and $M^\delta\le E^0N^\delta<(E^0+\frac g4)N^\delta$ in the second.

I also derived the proof of Lemma 7.5 again; it is correct.

**No surface is left out.** In Kruskal coordinates with the exterior at $U<0<V$, the null line $U=0$ consists of the future horizon ($V>0$), the bifurcation sphere ($V=0$) and the past horizon of the second exterior ($V<0$). A Cauchy surface meets this line exactly once. If $V>0$ there, the slice enters the black hole through the future horizon (treated in 7.1). If $V=0$, it contains the bifurcation sphere. If $V<0$, it leaves the exterior through the past horizon, crosses the white hole and enters the second exterior. The last two cases are those of 7.6.

## Point 3. All other changes: correct as written

| l. | Change | Check |
|---|---|---|
| 6, 10 | header, cited results | agree with (1.3a), Theorem C and 7.6; I found no further cited result in 7.6 |
| 32, 50 | item (d): $f^\delta\in\mathcal A(M)$ | $\Psi_{L_0}\ge E^0$ on $[s_{L_0},R^0_{\min}]$, so (b) gives $E\ge E^\delta$ there; $\Phi$ is Lipschitz on $(-\infty,\alpha_*]$; $X(L)=C\delta(L-L_0)_+^l$ is integrable on the bounded range of $L$; $R^0_{\min}>4M\ge2M'$; the condition $2\mathring m<r$ is stated separately, as it must be |
| 110 | pointer to (d) | correct |
| 133-153 | characteristics, $d\to d_0$, constants, "partners", formula for $\partial_tj$ | $\partial_w(w\dot w)$ and (2.2) derived again by hand; $d_0$ occurs only in l. 139 and 149, so it does not clash with other uses of $d$ |
| 163, 165 | constants in (2.4) | the list is complete, and $\lambda$ is bounded on $[0,T]\times[r_1,\infty)$ by (a) and (c) |
| 171 | GRS (1.10) is equivalent to (2.2) | correct, checked by hand and by computer algebra: the left side of (1.10) is $G_{\theta\theta}/r^2$, and the law (2.2) with the geometric tangential pressure is the contracted Bianchi identity |
| 186 | Lipschitz vector field, Liouville | correct |
| 218 | area formula | correct, see below |
| 341, 344, 345 | $d\to\mathfrak q$ | constants unchanged and correct |
| 360, 377 | $\rho_0+p_0\to\rho^\delta+p^\delta$ | correct |
| 460, 482, 488 | Section 7 | correct, see point 2 |
| 596, 625 | list of checks, run "small" | agree with script, code and stored output |
| 658, 659 | Section 10, items 4 and 5 | agree with 7.1 and 7.6 |
| 706, 707 | Appendix B | correct (item 13) |

*The remark after (3.7).* For fixed $L$ the map $(s,q)\mapsto\Theta(s,q)$ is locally Lipschitz because the vector field is. The flow preserves area, so the image under $\Theta$ of a small rectangle at $(s_0,q_0)$ has the same area as the image under $(s,q)\mapsto$ (position at time $s_0$ of the particle that is at $(R,q)$ at time $s$). The vector field is continuous, so this area is $|\dot r|\,ds\,dq+o(ds\,dq)$, also where $\dot r=0$. So the Jacobian is $|\dot r|$ wherever $\Theta$ is differentiable, that is almost everywhere. The area formula applied to the set $\{\dot r=0\}$ gives "almost no particle touches the sphere".

I found no inconsistency introduced by the changes.

## Point 4. README and status: correct as written, once the placeholders are filled

I compared every sentence with the text. The statements of Theorems A, B and C and of the two corollaries, their constants, the list of sections needed for the answer, the limitations, the example value $4\cdot10^{-5}M$, the counts of checks and runs, and the citation counts all agree with the text and the stored output. Nothing is claimed that is not proved there. All scripts named in the README exist. Three remarks:

* status.json, "verified", still contains "(REVIEW6 pending)" and "(this review)".
* README l. 3 says that the reviews "of all later changes found no gap". This review found none. Whether the sentence is true also depends on review 6, which I did not read.
* README l. 9 says that $t_1$ "depends on the slice". By the definition in Theorem C it also depends on $R_f$, that is on the support of the matter (item 14).

## Smaller points

1. l. 564, 568: "from a fixed sphere" should be "from a fixed sphere in $\Sigma_c$" (repair of point 1).
2. l. 574: replace "give the second derivatives" by "give $\partial_u\partial_vr$ and $\partial_u\partial_v\ln\Omega$; together with the derivatives of the first derivatives along $\Sigma$ they determine all second derivatives".
3. l. 586: DR's proposition is for two segments of the same length. Write "two null segments of the same length, at most $d_*$" and "on the whole square".
4. l. 586, "norm at most $2\mathsf N$": add "(for small $d''$ the particles over the added pieces also come from $\Sigma_c$, because they are slower than light)".
5. l. 480 (used in 482, 588): take the integral of $E_S|f-f_0|$ only over $r\ge r_b$ (repair (a) of point 2).
6. l. 480 (also 468, 482): asymptotically flat in the usual sense (repair (b) of point 2).
7. l. 482: in the statement in italics write "every smooth, spacelike, spherically symmetric, asymptotically flat Cauchy surface".
8. l. 566, 568: "that lies in the vacuum region" can be read as referring to $\Sigma_c$ only. Say that the closed triangle $\mathcal V$ lies in the vacuum region. In l. 568 say that $\sigma_0$ and $C$ depend on the shell, $\Sigma$, $\mathcal V$ and $P$.
9. l. 28: "(GRS (1.10) follows from these.)" should be "(GRS (1.10) follows from these and the Vlasov equation, see the end of Section 2.)". Equations (1.2) and (1.3) alone do not imply it, as l. 171 shows.
10. l. 218 (optional): one half-sentence on why the Jacobian is $|\dot r|$, for example "because the particles that cross during $ds$ fill the area $|\dot r|\,ds\,dq+o(ds\,dq)$ at time $s$".
11. l. 34, 112 and the title in l. 458 (optional): mention that 7.6 treats the slices that do not enter through the future horizon.
12. l. 586 (optional): note that bounds for the derivatives of $f$ with respect to $\vartheta$ and $\sqrt L$ give bounds with respect to DR's $p^u$ and $p^A$.
13. l. 705-709, Appendix B: $P$ is a region in Lemma 7.1(c) and a momentum bound in Lemma 7.6; $\sigma$ is the size of the perturbation in 7.1 and Lemma 7.6 and a tolerance for the radius in Lemma 7.5 (both are used in l. 588). $\mathsf g$, $\mathsf k$, $\mathsf N$ and the renamed $\mathfrak q$ (l. 341) and $d_0$ (l. 139) are not listed; the last three are local. $r_0$ has another meaning in Appendix A (l. 668-672).
14. README l. 9: write "a finite time $t_1$ that depends on the slice and on the support of the matter". Optionally add that for Theorem C "small" also refers to the induced metric (with its first derivatives) and the second fundamental form, with weights at infinity. Fill the placeholders in status.json.

## What I checked myself, and how

All scripts and outputs are in `scratch/review_J/`. I changed no other file apart from this report.

1. **By hand:** every step in points 1 and 2; (2.2), $\partial_w(w\dot w)$, the equivalence of (1.10) and (2.2), (7.1), (7.2), (7.7), (7.8); Lemma 7.5; all changed lines.
2. **Computer algebra, independent of the project's scripts** (`j1_symbolic.py`): 12 of 12 identities hold. They are (7.1), (7.2), (7.7), (7.8), the $u$-component of $\nabla\cdot T=0$ with the weights above, $G_{\theta\theta}/r^2$ = left side of (1.10), (1.3), and the Bianchi identity for (2.2). A copy of `check_identities.py` gives 46 PASS and the same output as the stored file.
3. **Lemma 7.6, numerically** (`j2_lemma76.py`, `j6_second.py`, `j7_conv.py`): I solved (7.7), (7.8) on $\mathcal V$ over two slices of the Kruskal spacetime, with data that satisfy the constraints and matter *on* the bifurcation sphere or the past horizon.

   | slice through | $\sup(\lvert\varpi\rvert,\lvert\partial\varpi\rvert)/\sigma$ for $\sigma=4,2,1\cdot10^{-3}$ | $\sup\lvert\partial^2\varpi\rvert/\sigma$ |
   |---|---|---|
   | bifurcation sphere | 20.79, 20.64, 20.57 | 13.2, 13.4, 13.5 |
   | past horizon | 26.59, 26.39, 26.30 | 11.8, 11.8, 11.8 |

   So both scale linearly in $\sigma$, as the lemma says. The equations (7.1) are not used in the evolution. Their residual falls from $6.2\cdot10^{-4}$ to $1.9\cdot10^{-4}$ and $0.95\cdot10^{-4}$ for 16, 32 and 48 grid intervals.
4. **Lemma 7.5 and the two cases of l. 588, numerically** (`j3_lemma75.py`, $\sigma=2\cdot10^{-3}$): of 10 random perturbations on the slice through the bifurcation sphere, 4 lead to Lemma 7.5 and 6 satisfy (H1) directly. All 4 on the slice through the past horizon lead to Lemma 7.5. In all 8 cases of Lemma 7.5 the signs in its proof hold up to the discretisation error, and the slice $\Sigma'$ has $\partial_ur<0$ and a zero of $\partial_vr$. $M_0$ or $M_0'$ is between 0.994 and 1.001 for $M=1$.
5. **Repair (a)** (`j5_smallness.py`): for time-symmetric data with matter at the neck, the integral of $E_S|f|$ over the points at distance more than $\epsilon$ from $p_0$ is 0.32, 0.67, 1.02, 1.38 for $\epsilon=10^{-2},10^{-4},10^{-6},10^{-8}$. It grows without bound, while the integral of the energy in the rest frame of $\Sigma$ converges to 0.043.
6. **Repair (b)** (`j8_af.py`): the bound for the change of the Hawking mass divided by $\sigma$ stays below 3.1 for $t=0$ and $t=r/2$. For $t=r_*-\ln r$ it grows like $r$.
7. **DR** (TeX source): Sections 1 to 12 and both appendices read; Proposition 2 compared word by word with l. 586; the section numbers cited are right.
8. **GRS** (TeX source): setting and equation numbers (1.4) to (1.19). **arXiv:2609.13394** (TeX source): $T_f$, and the slice cited at the end of l. 480 ($t=0$ for $r\ge3M$, crosses the future horizon).
9. **Consistency:** labels, equation tags and section references (`j4_text.py`), use of the renamed and new symbols (`j9_symbols.py`), README and status against the text and the project's files (`j10_readme.py`, `j11_formulas.py`, and by reading), the numbers in Section 8 and the citation counts against the stored output.

## What I did not check

* The contents of the other review reports. So I cannot confirm what README and status say about them.
* The core of the proof (Sections 3 to 6), Theorem C (7.1 to 7.5) and the unchanged parts of Section 2, beyond the changed places and what point 2 needs. I read them once.
* The a priori estimates in DR (Sections 8 to 10), and Rein-Rendall-Schaeffer. DR only sketch the proof of Proposition 2. I read the sketch and see no problem, but did not work it out.
* I did not repeat the long particle runs or the novelty search; I compared the text with the stored output only.
* While I was working, a later version of the text appeared (`solution_v10_1826Z.md`). I have not read it. All verdicts and line numbers are for v9.
