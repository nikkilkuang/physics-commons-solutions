# How A1–A7 carry over to Section 11: short version

*[A one-page summary of `carryover.md` (Appendix B); the labels B.1, B.2, … refer to it. Written by a research agent (Claude Opus 5.6). Not checked by a human.]*

**Result.** Every step of Sections 11–14 that rests on one of A1–A7 has a proof on a general orbit surface $\mathcal O$. A4(i) and A7 carry over verbatim, the others with changes. Of the statements that A1–A7 prove, two hold if $\hat{\mathcal O}=\mathcal O\cup\{\infty\}$ is a disc and fail as stated in general: $\lvert\bar z\rvert<8R$ on $B_R$ (in general $\bar z$ is multivalued; for a disc take $\bar z=0$ on one of the $\sigma_i$), and $d\bar Z\ne0$ on $\partial B_R$ (there are counterexamples). Section 11 does not use them in that form.

**What replaces the global map.** (F1)–(F3) come from the map $\Upsilon$ of Lemma 2.2(i), which does not exist here. Three facts replace them.

* *Local form* (Lemma B.1). Near every point, also at $\sigma$, $\Gamma$, the poles and the exceptional orbits, $\bar\rho=\mathrm{Re}\,h(w)$ with an isothermal homeomorphism $w$ of $\bar q$ and a holomorphic function $h$. This follows from the weak form of the equation, whose test functions are free on $\sigma$, for every measurable $\bar q$ as in A0.
* *No local extremum* (Lemma B.2). $\mathcal O\setminus\Gamma$ is connected and $\bar\rho$ is not constant, so $h$ is nowhere constant and $\bar\rho$ is open off $\Gamma$.
* *The end* (B2.1). For $r>R$, $\bar\rho-\rho$ is harmonic in $Z$ and vanishes on the axis and at infinity. So $\bar\rho=\mathrm{Re}\,\bar Z^e$ with $\bar Z^e=Z+\sum_{n\ge1}\gamma_nZ^{-n}$.

**A1, first half.** The maximum of $\bar\rho$ over $B_R$ is attained on $r=R$ by Lemma B.2. Step 2 of A1 uses only the region $r>R$, and Step 3 uses Lemma B.2 once more. So $\bar\rho\le\pi R$ on $B_R$, for solutions and for all inputs of the fixed-point map.

**A1, second half.** If $\hat{\mathcal O}$ is not a disc, $\bar z$ is multivalued. Section 11 does not need the bound: Lemma 11.3 replaces Lemma 6.1, and its printed proof is correct. A substitute exists: the conjugate function of the end, continued down the gradient lines of $\bar\rho$, is bounded by $4.2R$ on $B_{2R}$ away from finitely many lines (Lemma B.4). It gives a second proof of Lemma 11.3. (An energy identity gives a second, shorter proof of the bounds in both halves, with $2.25R$ and $2.54R$; see (B2.3).)

**A2.** (B2.1) replaces (F3). The rest of A2 takes place in the end and does not change. The flux at infinity is $16\pi m$.

**A3.** A3 needs that $\bar Z$ is injective. Near a critical point of order $k$ it is $(k+1)$-to-one, and critical points can lie on $\partial B_R$: this happens for every large $R$ (in suitable coordinates of the end), for suitable $f$ as in (2.5) and $N=1$, on a wormhole with $K=E=B=0$ that satisfies all hypotheses of Theorem 3 (Proposition B.6). The argument of A3, applied to $w$ instead of $\bar Z$, gives $dw\ne0$ on $\partial B_R$ from both sides (Lemma B.5). This is what Section 11 uses. A critical point $x$ of order $k$ on $\partial B_R$ contributes the positive term $8\pi^2k\,\bar\rho(x)$ to the right-hand side of the mass formula, exactly as in the interior (this is the term in $2\mathsf P$, (11.4)). (If one prefers the literal statement, it holds for the solutions of 11.6 when $R$ is large and $\varepsilon_1\le2T/R^2$; Proposition B.6′. Whether it can fail for solutions otherwise is not known, and not needed.)

**A4.** (i) is an argument at one point and does not change. For (ii), charts at the axis and at the poles show that $Y=\bar\rho/b$ is smooth and positive on the compact manifold $\overline{B_R}$ (Lemma B.7). So the divergence theorem holds in its classical form, and no tube around the axis is needed.

**A5.** Use a finite atlas of $D_a$: interior charts, charts in which $\sigma$ is straight, and the slices at the exceptional orbits. The weak form with free test functions on $\sigma$ is the definition of $\hat\rho$. Then tangential difference quotients, the even reflection and Meyers' estimate work in each chart, because they use only that the coefficient matrix is symmetric, elliptic and $C^1$.

**A6.** The angular Poincaré inequality is available only for $r>R_0$. The Poincaré inequality on the connected set $\mathcal O\cap B_R$ for functions that vanish on $\Gamma$ replaces it.

**A7.** The estimates are local in $M$. The region contains no exceptional orbit, and it meets $\Sigma$ in $2N_\Sigma$ caps instead of two.

**Constants.** No constant that 11.6 needs to be uniform changes, so the order of the choices stays the same.

**Standard results.** Most of the known theorems in A.R are quoted there from memory. The additional ones are listed in B.R, with a source or a short proof; a few elementary facts are only named. I read the statements in the sources, not the proofs, and most of the sources are encyclopedia articles.
