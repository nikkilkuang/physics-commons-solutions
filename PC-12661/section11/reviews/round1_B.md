# Referee report, round 1, part B: B0 (as a tool), B3, B4, and B.R as far as it concerns them

*Written by an AI referee agent. Started 2026-12-29 01:48 UTC, written 2026-12-29 02:58 UTC. Object: `/workspace/section11/carryover.md`, version of 2026-12-29 01:47 UTC. "[A §x]" is Section x of `prior/package/proof.md`. I did not read the other reports of this round.*

**Result.** No FATAL finding. One GAP, which concerns the statement of Proposition B.6 and not the verdict on A3. Three MINOR findings, four COSMETIC ones.

## Findings

### 1. GAP. Proposition B.6 is stated for more than its proof gives

**Where.** Proposition B.6 ("There are an orbit surface as in [A §10.3] …"); Step 4 ("a manifold $M$ as in [A §10.3]"); Outcome ("Two *statements* of Appendix A are false on a general orbit surface").

**Why.** [A §10.3] takes $M$ from Theorem 3, after the reduction in 10.2. So $\mathcal O$ comes with $K,E,B$, with $\mathrm{tr}K=0$, $\mu_{em}\ge|J_{em}|$ and $\theta_+\le0$ on every $\Sigma_i$. The proof constructs only $(\mathcal O,q,b)$ and never mentions these conditions. They cannot simply be added. The example is flat for $r\ge R_0$, so $m=0$. If $K=0$, the hypotheses give $R(g)\ge0$ and $H_\Sigma\le0$, and Lemma 11.2 with $f=0$ gives $0=16\pi m\ge2\mathsf P\ge4\pi^2\sum_jk'_j\bar\rho(y_j)>0$, because each $\sigma_i$ contains a critical point. (For $K\ne0$ I would expect the rigidity case of the positive mass theorem to exclude it; I did not check this.)

So the text proves that the literal A3 fails for the geometric set-up. It leaves open whether the constraint equations could save it.

**They do not.** The verdict is true in the stronger sense as well.

**Proposition B.6′.** *Let $(M,g)$ be as in 10.3, and let the function $\bar\rho_0$ that belongs to $f=0$ have a critical point $x_1$ in the interior of $\mathcal O$, not one of the $e_l$. Then there are coordinates $Z$ in the end as in 1.2, numbers $R_0$, $R>4R_0$, and $f$ as in 2.3 with $N=1$, for which $\bar\rho$ has a critical point on $\partial B_R$.*

*Proof.*

(1) *Coordinates.* Choose $\Omega\ni x_1$ as in Step 1 of B.6, now in $\mathcal O$ and away from $\sigma$ and the $e_l$. Let $Z$ map the doubled $\Omega$ conformally onto $\{|Z|\ge a\}$, with $Z=Z_{old}+ib+O(1/Z_{old})$, $b\in\mathbb R$. This is a coordinate as in 1.2 with the same fall-off. There $q=e^{2\lambda}|dZ|^2$, and $|Z(x_1)|=(1+\eta)a$ with $\eta>0$. Let $0<w<\eta$, $R_0=(1+w)a$, and let $R$ be larger than $4R_0$ and than $|Z|$ at all critical points of $\bar\rho_0$ in $\Omega$. Take $f_m$ as in Step 2 (scaled by $a$), and $f_m=1$ on $\mathcal O\setminus\Omega$.

(2) *The ring collapses.* Let $\Upsilon_m$ be the normalized homeomorphism of $\{|Z|\ge a\}$ onto itself that is conformal for $q+df_m^2$, and $k_m=c_m\Upsilon_m=Z+O(1)$ at $\infty$. By the area theorem $k_m$ maps $\{|Z|<R\}$ into a set of area $\le\pi R^2$. By Cauchy–Schwarz, as in (B3.2),
$$\int_0^{2\pi}|k_m(Re^{i\varphi})-k_m(R_0e^{i\varphi})|\,d\varphi\le(2\pi R^2)^{1/2}\Big(\iint_{R_0<r<R}\frac{1+e^{-2\lambda}r^{-2}(\partial_sf_m)^2}{C_S}\,ds\,d\varphi\Big)^{1/2}\to0 .$$
$k_m$ is bounded by $4R$ on $\{|Z|\le R\}$ and has bounded Dirichlet integral. So limits $k$ of subsequences exist on $\{a<|Z|<R_0\}$ and on $\{|Z|>R\}$, with traces, and the traces on $|Z|=R_0$ and $|Z|=R$ agree. Hence $F(Z)=k(Z)$ for $|Z|<R_0$, $F(Z)=k(RZ/R_0)$ for $|Z|>R_0$, is holomorphic in $\{|Z|>a\}$. $F\sim\frac R{R_0}Z$ at $\infty$, and $|F|$ is constant on $|Z|=a$, not $0$, where $F$ winds once around $0$. So $\log|F/Z|$ is harmonic up to $\infty$ and constant on the boundary, and $F=\frac R{R_0}Z$. Therefore $\Upsilon_m\to Z$ on $\{a\le|Z|<R_0\}$ and $\Upsilon_m\to\frac{R_0}RZ$ on $\{|Z|>R\}$, locally uniformly, and $\limsup\max_{|Z|=R}|\Upsilon_m|\le R_0$.

(3) *A critical point outside.* In the coordinate $\Upsilon=\Upsilon_m(Z)$, the structure $q+df_m^2$ is that of $q$, glued along $\{a\le|Z|<R_0\}$ by a map that tends to the identity. By the energy estimate of [A §5.1], $\bar\rho$ for $f_m$, times a constant, converges near $\Upsilon=Z(x_1)$ to $\bar\rho_0$, with derivatives. By Hurwitz' theorem it has, for large $m$, a critical point with $\Upsilon$ close to $Z(x_1)$. As $|Z(x_1)|>R_0$, (2) shows that this point has $r>R$.

(4) *Crossing.* Fix such an $m$ and let $f=\tau f_m$, $0\le\tau\le1$. For $r>R$, $\bar\rho=\mathrm{Re}\,h_\tau(Z)$, $h_\tau'\to1$ at $\infty$, and $h'_\tau$ is continuous in $(\tau,Z)$ up to $|Z|=R$. It has no zero in $\{|Z|\ge R\}$ for $\tau=0$ and one in $\{|Z|>R\}$ for $\tau=1$. By the argument principle some $h'_\tau$ vanishes on $|Z|=R$. $\square$

*Data that satisfy all hypotheses of Theorem 3.* Take $K=E=B=0$ and Misner's wormhole with a second end: $\mu$ modulo $2\mu_0$, $0\le\nu\le\pi$,
$$g=\Phi^4(d\mu^2+d\nu^2+\sin^2\!\nu\,d\phi^2),\qquad\Phi=\sum_{k\in\mathbb Z}\Big[(\cosh(\mu+2k\mu_0)-\cos\nu)^{-1/2}+c_2(\cosh(\mu+2k\mu_0)+\cos\nu)^{-1/2}\Big],\quad c_2>0 .$$
Then $R(g)=0$. The end of Theorem 3 is $(\mu,\nu)=(0,0)$. Cut the other end at $(0,\pi)$ along a large sphere, as in Corollary 10.1(a), so that $\theta_+=H<0$. By the symmetry $\mu\mapsto-\mu$, $\bar\rho_0$ has a critical point on $\{\mu=\mu_0\}$, between the two components of $\Gamma$.

*Numerical test (own finite element code, not part of the proof; the small arc $\sigma$ is neglected).* $\mu_0=3$, $c_2=0.5$, $Z=2i/\zeta+const$ on the disc $|\zeta-1.7|<2.9$, $\zeta=\mu+i\nu$; $a=1.0507$, $R_0=1.0822$, $R=4.1R_0$, $N=1$, a $C^\infty$ profile, $m=960$. $\bar\rho_0$ has its critical point at $0.267R$. In $\{r>R\}$ there is no critical point for $T=0.5,\,1$ and exactly one for $T=2,\,4,\,6$, at $1.004R$, $1.022R$, $1.028R$ (at $T=6$: $1.0285$ and $1.0283$ on two grids). For $m=240$ this profile gives no crossing up to $T=6$; with piecewise linear profiles there is one between $T=3$ and $T=6$.

**Fix.** Either say in Proposition B.6 and in the Outcome that the example has the geometric properties of 10.3 only (no constraint equations, no condition on $\theta_+$). Or replace B.6 by B.6′. Its step (2) also makes the symmetry $Z\mapsto\mathsf eZ$, (B3.1) and the explicit constants unnecessary.

### 2. MINOR. The verdict "fails as stated" on A3 is not precise: A3 is true whenever $\hat{\mathcal O}$ is a disc

**Where.** Outcome, row A3; B3, "Verdict" and "Where the argument of A3 breaks".

**Why.** Let $\hat{\mathcal O}_d$ be the double across $\sigma$ and $X$ the closed double of $\hat{\mathcal O}_d$ across its boundary. $d\bar Z$ extends to $X$ as a meromorphic 1-form with exactly two double poles, so it has $4-\chi(X)$ zeros, half of them in $\hat{\mathcal O}_d$. Hence
$$2\sum_ik_i+\sum_jk'_j=2-\chi(\hat{\mathcal O}_d)=2-2\chi(\hat{\mathcal O})+N_\Sigma .$$
If $\hat{\mathcal O}$ is a disc, this is $N_\Sigma$. Each $\sigma_i$ contains a critical point, so there is none in the interior, and $d\bar Z\ne0$ on $\partial B_R$, for any number of components $\Sigma_i$ and of exceptional orbits. (The injectivity noted in B1b gives the same: the proof of A3 then works word for word.)

**Fix.** Write "holds verbatim if $\hat{\mathcal O}$ is a disc; fails in general otherwise", as the table does for the second half of A1.

*Check:* for the surface $\mathcal O'$ of B.6 (annulus, $N_\Sigma=2$) I computed $\bar\rho'$ with boundary residual $3\cdot10^{-14}$. The critical points are $x_1=0.549209$ (nondegenerate) and one simple one on each $\sigma_i$, as the formula requires.

### 3. MINOR. Lemma B.7, "$x$ a pole": "As before, $Y>0$" does not follow from what was used before

**Where.** B4, Lemma B.7, last sentence of the paragraph "$x$ a pole"; also "At the poles it is smooth … by the same argument" in "The other uses".

**Why.** "As before" is Lemma B.3(a), i.e. $h'(0)\ne0$ in the chart $w$ of Lemma B.1. This gives $\partial_t\bar\rho\ne0$ only if $w$ is differentiable at $x$ with $dw\ne0$. At a point of $\Gamma$ that is not a pole this is clear: after the reflection $\bar q$ is smooth on a full disc, so $w$ is a smooth isothermal coordinate. At a pole, $w$ comes from a structure that is also reflected across $\sigma$ and is not smooth there. The proof says nothing about $dw$.

Lemma B.3(a) alone is not enough. It holds for every $\bar q$ allowed in B0. If $\bar q$ has constant coefficients near the pole and the $\bar q$-angle between $\sigma$ and $\Gamma$ is $\beta\ne\frac\pi2$, then $h'(0)\ne0$, but $\bar\rho\sim\mathrm{dist}^{\pi/(2\beta)}$, and $Y$ is $0$ or $\infty$ at the pole. (In the smooth case $\partial_tf=0$ on $\Gamma$, so $\beta=\frac\pi2$ and the assertion is true. But the proof has to use this.)

**Fix.** One sentence. After the reflection $t\mapsto-t$, $\bar q$ is smooth on the half disc $\{d\ge0\}$, so there is a smooth isothermal coordinate $W$, up to $d=0$, that maps $\sigma$ into $\mathbb R$; by Schwarz reflection $w$ is an injective holomorphic function of $W$, so $dw\ne0$ at the pole. Or cite Lemma 11.1(iii), where the Hopf lemma gives $d\bar\rho\ne0$ at the poles.

### 4. MINOR. Boundedness of $X$ near $\Gamma\cap\partial B_R$ is not shown from outside

**Where.** B4, "The other uses": "at $\Gamma\cap\partial B_R$ it is Lipschitz by B3, item 4. So … $X$ of Lemma 11.2 is bounded there".

**Why.** A thin tube around $\Gamma$ contains points with $r>R$ near $\Gamma\cap\partial B_R$. Item 4 refers to the paragraph "$\partial B_R$" of Lemma 2.3, which does not treat $U=\log(\bar\rho/b)$ where $\bar\rho$ and $b$ both vanish. Lemma B.7 covers $r\le R$ only. Its argument is not available outside, because the segment from $(0,z)$ to $(\rho,z)$ leaves $\{r\ge R\}$ when $|z|<R$.

**Fix.** Use polar coordinates. Then $\{r\ge R\}$ is a product, $\bar\rho$ is smooth up to $r=R$ from outside and odd in $\theta$, so $\bar\rho/\sin\theta$ is smooth up to $r=R$, and it is positive on $\Gamma$ by B.3(a) and B.5. This also works from inside.

### 5. COSMETIC. (B0.2) omits a relation that Step 4 of B.6 uses

(B0.2) should include $Q(0,d)=\tilde\beta(0,d)^2$ (both are $\mathsf a(0,d)$ in the proof). In Step 4 the normal forms are used in the converse direction, and $dd^2+Q\,dt^2+t^2\tilde\beta^2d\phi^2$ is smooth at $t=0$ only with this relation. It follows by continuity from $\tilde\beta(0,s)=1$ in (B0.1), so nothing is wrong. Say it, and say that such a $b$ exists (local choices, patched with cut-off functions that are even under the reflections).

### 6. COSMETIC. "Used in" is incomplete

- **A3:** add [A §11.5], Step 1. The Sobolev inequality on $\{\bar\rho>\Lambda\}\cong\{\rho>\Lambda\}\subset\mathbb R^3$ is applied to a function that is Lipschitz on $M$, so $\bar Z$ must be bi-Lipschitz, or at least quasiconformal, across $\partial B_R$. Add also 12.4 ($\Psi'\in\mathcal W$), which item 6 treats.
- **A4 / Lemma B.7:** add [A §11.6], (11.13), where Lemma 6.2(i) is applied with $\zeta=\zeta'(\bar\rho)\zeta''(r)$, so $\bar\rho$ must be Lipschitz on $\overline{B_R}$; and [A §11.3], second item ("$Y=\bar\rho/b$ is smooth and positive there", at the zeros of $d\bar\rho$).

Lemmas B.5 and B.7 cover all of these. The divergence theorem in 11.4 and the boundedness of $Y$ in (2.9) are also missing from the B4 list, but B1b and B2 treat them. I found no other unlisted use in Sections 11–14.

### 7. COSMETIC. B.R

Not listed there or in A.R: smooth isothermal coordinates for a smooth metric, up to a smooth boundary (Lemma B.5 for $w_{in}$; Lemma B.7 for the step from $h'(0)\ne0$ to $\partial_t\bar\rho\ne0$); and what finding 3 needs at the poles. ([A §17] lists isothermal coordinates for 9.2(a) only, at interior points, and the Hopf lemma.) The results that are listed for B0, B3 and B4 are quoted in a correct form.

### 8. COSMETIC. Notation in B.6

$w$ is a number in B.6 and the isothermal coordinate in the rest of B3. $\eta$, $\xi$, $\tau$, $m$ already denote the Killing field, $-N^2\nabla f$, $S/C_S$ and the mass.

## Re-derived and found correct

- **B0.** (B0.1), (B0.2) with the cross terms, and the parity statements. Lemma B.1 in all cases ($|\lambda|=1$, compatibility of the two reflections at a pole, $F^p$ at $e_l$, symmetrized test functions, the constants of $h$). Lemma B.2. Lemma B.3(a), including $k$ odd at a pole. The parts of B.3(b) that item 3 uses.
- **Lemma B.5.** Both cases $k\ge3$ and $k=2$; finite order from the Hölder continuity of the inverse; the points of $\Gamma\cap\partial B_R$.
- **Items 1–6 of B3.** In item 5: continuity of $\bar\sigma$, the constant $8\pi^2k$, its sign, and boundedness of the interface density. I tested the integrated identity on a disc with a critical point of order $k=1,2,3$ on a curved interface, with $\bar\sigma$ and $b$ only piecewise smooth: both sides agree to 9 decimals, with the term $-8\pi^2k\bar\rho(x_i)$ and the interface term of (2.8). Item 6 against Section 12: only the complex structure enters.
- **Proposition B.6, all four steps, for the geometric set-up.**
  - Step 1: the critical point and the existence of $\Omega$.
  - Step 2: $\gamma_n=0$ unless $2m\mid n+1$; the area theorem; (B3.1) (even with $(3m)^{-1/2}$); the Dirichlet integral $2\pi/\mathsf L$; $(A^{-1})_{ss}$; (B3.2); the limit; the case $\mathsf L\le0$.
  - Step 3: winding numbers 1 and 0.
  - Step 4: gluing; smoothness at the axis, the poles, $r=R_0$ and up to $r=R$; (2.5) with $T=\tau$; $R>4R_0$; $\bar\rho=\bar\rho'/const$ with the right normalization.
  - My own solver, with another profile and amplitude, confirms (B3.1), (B3.2) and the final bound for $m=2,\dots,80$.
- **A4(i).** The density at $\nabla f=0$, (2.7) at zeros of $d\bar\rho$, and the frame in (11.10), (11.11).
- **A4(ii), Lemma B.7** in all cases except the sentence in finding 3. The field $X$ of Proposition 3.1 is smooth on the compact $\overline{B_R}$, so the classical divergence theorem applies; (6.3); Stokes' theorem in (11.10), (11.12).
- **"This is all that Sections 11 and 12 need":** I found no use of the literal A3 in Sections 11–14.
- **Scripts.** I re-ran `check_b6_exterior.py`, `check_local.py`, `check_constants.py`, `check_crossing_value.py` and `cross_interface.py B`. The results agree with the saved outputs and with the numbers in the text.

## Not checked

- B1a, B1b, B2, B5–B9, except where B3 and B4 use them.
- The standard results themselves (quoted from memory in the text and here).
- [A] outside the sections named in the task.
- `cross_interface.py A` and the `check_a1_*` scripts were not re-run.
- Whether critical points on $\partial B_R$ occur for *solutions* of (S1)–(S3); the text says that this is open.
- Proposition B.6′ has been checked by nobody but me.

My scripts are in `/tmp/refB` (outside the workspace).

## Verdicts

- **A3** (literal statement false; the argument carries over with changes; this is all that is needed): **NOT REFUTED BUT INCOMPLETE** (findings 1, 2).
- **A4(i)** (carries over verbatim): **NOT REFUTED**.
- **A4(ii)** (carries over with changes, Lemma B.7; the other uses): **NOT REFUTED BUT INCOMPLETE** (findings 3, 4; one sentence each).
