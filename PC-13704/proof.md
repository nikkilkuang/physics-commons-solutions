# PC-13704: continuing the Di Tucci–Heller–Lehners AdS black-hole lapse integral to $\Lambda>0$ on $S^1\times S^2$ (minisuperspace)

# Part I. Result, statements, prior work, checks

- **The primary document of the submission.** It is a partial result in a minisuperspace model. The proofs are by pencil and paper, with one computer-assisted step done in exact arithmetic. **Not peer reviewed; no human has read the proofs.**
- **Structure of this document.** Part I gives the result, the exact statements of the claimed results with a status label each, what is not claimed, prior work and how the results were checked. Part II contains the proofs. It copies verbatim every section of the run's write-up on which a claimed result depends, with the run's own section, theorem and equation numbers. Part I cites Part II as [A §…]; a bare "§" refers to Part I.
- **Origin.** An autonomous AI run produced the results: Claude Code 2.1.357 with Claude Opus 5.6, effort max, 24 h, no human input. Further AI agents (Claude Opus 5.5) restricted and checked the write-up for submission.
- **Added text.** Part I was written during the preparation of this submission. Its statements are those of [A §2], restricted to the claim, with labels and proof pointers added. Where the wording differs, the run's text in Part II is the original. The comparison with Commons submission #6428 (§5.1) and the script `verify/compare_6428.py` were *added during preparation of this submission*.

Labels used:
- *proved*: pencil and paper;
- *computer-assisted proof*: pencil and paper, with one step done by exact computer algebra;
- *derived to leading order*: an asymptotic derivation whose error terms are not bounded;
- *numerical evidence*: floating point or high-precision numerics, not part of any proof.

---

## 0. Result

**Model.** We use the minisuperspace lapse-integral model of Di Tucci, Heller and Lehners (DHL, arXiv:2007.04872) with $S^1\times S^2$ boundary: circle length $R_1$, sphere radius $R_2$, $b=R_1/R_2$, $b_c=2\pi/\sqrt3\approx3.63$. We continue DHL's AdS cycle from $\Lambda=-3/l^2<0$ to $\Lambda=3/L^2>0$ at fixed $R_1,R_2,G,\hbar$. There are two continuations, along $l\to iL$ and along $l\to-iL$. They end above and below the positive $\Lambda$ axis, at $\Lambda\pm i0$.

1. **One path.** Along one path the result is complex. For $R_2>2L/\sqrt3$ and $b\ge2\pi/\sqrt3$ it contains the positive-mass saddle $N_+$ with coefficient 1. It also contains the negative-mass saddle $N_-$ and its time reverse $\bar N_-$, with coefficient ½ each (Theorem 3(c), §2 C4). The same holds for all $b>b_*(R_2)$, a length below $2\pi/\sqrt3$ (Theorem 3(f), C7).
   - For $b\ge b_c$ and finite $R_2$, $N_-$ is the heavier of the two saddles. This is derived to leading order in $L/R_2$, and checked numerically at all 24000 points of a grid in this region (C11).
   - Commons submission #6428 proved this one-path content at one point, $(R_2,R_1/R_2,\Lambda)=(10,5,3)$ in units with $L=1$, with interval arithmetic. Our saddles agree with its certified values at that point (`verify/compare_6428.py`). Here the one-path content is proved on the whole region, by a different method, which is analytic up to one exact computer-assisted step (§5.1).
2. **The difference of the two paths.** The two continuations differ by exactly the closed-contour no-boundary integral $\Psi_{NB}$ of Fanaras and Vilenkin (FV, arXiv:2112.00919), that is, the closed contour around $n=0$ that FV select near $R_2=1/\sqrt\Lambda$, continued to all $R_2$ (§1):
   $$Z(\Lambda+i0)-Z(\Lambda-i0)=\Psi_{NB}$$
   (Theorem 1(b), C2). It is an exact monodromy identity. For an $S^3$ boundary it reduces to the Airy connection formula (Proposition 5, C9).
   - The identity needs the same measure on both sides.
   - With DHL's own measure $\mu=1$ it holds only for $R_2>2L/\sqrt3$. For smaller spheres the difference is a different function.
   - It holds for every $R_2$ only if the AdS integral is taken with the measure of FV, or with a Gaussian measure that the run infers from lattices of 4 to 16 cells without a continuum limit. This changes the defining AdS integral.
   - For $R_2>2L/\sqrt3$ and every $b>0$ the difference contains only $N_+$ and its time reverse $\bar N_+$, each with coefficient 1, and never $N_-$ (Theorem 3(c), (e), C4, C6). At smaller spheres, with the measures above, it again contains exactly one black hole, and its time reverse if the black hole is complex (Theorem 3(d), (e), C5, C6).
   - #6428 has a no-go: on one fixed branch no combination of the continued contours isolates $N_+$. The difference combines the two branches, so it is not covered by that no-go. #6428's own certified decompositions give a difference with the same saddle content at its benchmark point (§5.1).
3. **A prescription.** Taking the difference is a prescription. It is motivated, not derived. For $\mu=1$, up to a factor it is the only combination of continuations that does not depend on the path and is regular at $\Lambda=0$ (Theorem 1(c), C3). This is a property of the combination. It does not derive the wave function of the full theory.

**Claim type: partial result.** Everything is in minisuperspace and concerns the integrals defined in §1. The selection of the difference is assumed. The physical conclusion, $N_+$ without $N_-$, is what Maldacena–Turiaci–Yang (arXiv:1904.01911) and Turiaci–Wu (arXiv:2503.14639) expected or assumed. It is derived here in this model, given the prescription.

---

## 1. Setting and notation (from [A §0], [A §1])

- **Integral.** $Z_{\mathcal C}(u)=\int_{\mathcal C}dn\,\mu(n)\,e^{\kappa F(n)}$, with $F$ of [A (1)], $u=R_2^2/l^2$, and in dS $u=-|u|=-R_2^2/L^2$. Further, $\kappa=R_2^2/(8G\hbar)$, $K=L^2/(G\hbar)$, $8\kappa=K|u|$, $S_{dS}=\pi K$. $F$ is singular at $n=0$ and at $n_p=2\pi i/(ub)$.
- **Sizes.** $R_2>2L/\sqrt3$ is $|u|>\frac43$. $R_2=L$ is $|u|=1$. $R_2=1/\sqrt\Lambda$ is $|u|=\frac13$.
- **Measures.** $\mu=1$ (DHL). The *Gaussian measure* $n^{-1}(1-n/n_p)^{-1/2}$ is inferred from lattices of 4 to 16 cells; the continuum limit is not taken ([A §1], "Measure"; `verify/check_measure.py`). The *measure of arXiv:2112.00919* is a constant times $R_1(1+un^2)n^{-2}(1-n/n_p)^{-3/2}$ ([A §3.1], "Map to arXiv:2112.00919").
- **Contours.** $\mathcal C_L$ and $\mathcal C_R$ run from $0_-$, the approach to $n=0$ along $-i$, to $+i\infty$. They pass $n_p$ on the side $\mathrm{Re}\,n<0$ and $\mathrm{Re}\,n>0$ respectively. DHL's real cycle is $\frac12(\mathcal C_L+\mathcal C_R)$, and $Z$ is its integral. $Z_{AdS}=iZ$ for $\mu=1$, and $Z_{AdS}=Z$ for the Gaussian measure.
- **Paths.** $l\to iL$ is $u=|u|e^{-i\varphi}$, $\varphi:0\to\pi$, ending at $\Lambda+i0$. $l\to-iL$ ends at $\Lambda-i0$.
- **Closed contours.** $\Psi_{NB}=\oint_{\mathcal C_0}dn\,\mu\,e^{\kappa F}$, where $\mathcal C_0$ runs counter-clockwise around $n=0$ and does not enclose $n_p$ ([A (2g)]). It is the closed contour that FV select near $R_2=1/\sqrt\Lambda$, continued to all sizes. For $|u|>\frac43$ FV's infinite contour is no longer equivalent to it: it then runs around $n_p$ and contains $N_-$, $\bar N_-$ ([A §3.1], "Map to arXiv:2112.00919"). $\Psi_p$ is the integral over a closed counter-clockwise contour around $n_p$ that does not enclose $n=0$.
- **Saddles.** The saddles are the roots $\zeta=r_+/L$ of [A (2a)]. $N_+$ and $N_-$ are the roots in the open first and second quadrants. $\bar N_\pm$ are their complex conjugates, the time reverses. The fifth saddle is real.
- **Coefficient of a saddle.** The number, up to a sign or phase, with which its steepest-descent contour enters the integral. It equals the intersection number of the contour with the ascent curve of the saddle.

---

## 2. Claimed statements

### C1. Theorem 1(a): the end contours of one path — *proved*

Let $b,\kappa>0$ and $|u|>\frac43$. Along $l\to iL$, $Z_{\mathcal C_L}$ and $Z_{\mathcal C_R}$ continue analytically. At $u=-|u|$ they are the integrals over the following contours:
- $\mathcal C_L\to$ from $0_-$ to $-i\infty$, passing $n_p$ on the side $\mathrm{Re}\,n>0$;
- $\mathcal C_R\to$ from $0_-$ once counter-clockwise around $n=0$, then to $-i\infty$, passing $n_p$ on the side $\mathrm{Re}\,n<0$.

*Proof:* [A §3.1], Theorem 1(a).

### C2. Theorem 1(b): the difference of the two continuations — *proved*

1. *$\mu=1$, $|u|>\frac43$.* Let $\Gamma$ be any AdS contour whose ends lie at $0_-$, at $0_+$ or in the valley at $+i\infty$. Let $w$ be the total weight with which it ends at $+i\infty$; $w=1$ for $\mathcal C_L$, $\mathcal C_R$ and DHL's real cycle. Then
   $$Z_\Gamma(l\to iL)-Z_\Gamma(l\to-iL)=w\,\Psi_{NB}.\qquad\text{[A (1b)]}$$
   For DHL's real cycle this is $\Psi_{NB}=2\,\mathrm{Im}\,Z_{AdS}(\Lambda+i0)$.
2. *Other measures.* For $\mathcal C_L$, $\mathcal C_R$ and the real cycle, (1b) also holds with the Gaussian measure. It also holds with any other measure that is single-valued around $n=0$ and whose continuations along the two paths agree near $n=0$. The measure of arXiv:2112.00919 is of this kind. $\Psi_{NB}$ is always the integral with the same measure.
3. *Every size.* Take the measure of arXiv:2112.00919 or the Gaussian one. Then DHL's real cycle obeys, for every $|u|>0$, that is for all $R_1,R_2>0$,
   $$Z(l\to iL)-Z(l\to-iL)=\Psi_{NB}.\qquad\text{[A (1e)]}$$
   For this cycle $\Lambda=4/R_2^2$ is not a singular point. The only branch point is $\Lambda=0$. Each clockwise turn around it adds $\Psi_{NB}$, which is an entire function of $\Lambda$. So up to a factor, $\Psi_{NB}$ is the only combination $\sum_ia_iZ(\gamma_i)$ of continuations along paths $\gamma_i$ that stays the same when one closed path is added to all $\gamma_i$.
4. *$\mu=1$, $|u|<\frac43$.* The right side of (1b) is instead $-w\Psi_p$, minus $w$ times the integral around $n_p$.

All of this is exact in $\hbar$ and holds for every $b>0$.

*Proof:* [A §3.1], Theorem 1(b), with the paragraph *Every size*. It uses C1 and the mirror map $n\to-\bar n$.

### C3. Theorem 1(c): all paths, $\mu=1$ — *proved*, with one asymptotic estimate

Let $\mu=1$ and fix $R_1,R_2,G,\hbar$. As a function of $\Lambda$, $Z_\Gamma$ ($\Gamma$ as in C2) can be singular only at $\Lambda=0$ and at $\Lambda=4/R_2^2$.
- **The two closed contours.** $\Psi_{NB}$ is an entire function of $\Lambda$. $\Psi_p$ is single-valued and analytic for $\Lambda\ne0$ and has an essential singularity at $\Lambda=0$. For $\Lambda\to0^+$ it grows like $e^{S_{dS}}$, up to a factor $e^{O(\sqrt{S_{dS}})}$.
- **Closed paths.** Take a closed path from AdS that runs clockwise $m_0$ times around $\Lambda=0$ and $m_1$ times around $\Lambda=4/R_2^2$. It changes $Z_\Gamma$ by $w[m_1\Psi_{NB}+(m_1-m_0)\Psi_p]$ [A (1c)]. For DHL's real cycle this gives [A (1d)].
- **Combinations.** Let $w\ne0$, and let $\gamma_i$ be paths from AdS to the same $\Lambda>0$. Call $\sum_ia_iZ_\Gamma(\gamma_i)$ path-independent if it stays the same whenever one closed path is added to all $\gamma_i$.
  - It is path-independent if and only if $\sum_ia_i=0$. It is then $\alpha\Psi_{NB}+\beta\Psi_p$, and it is regular at $\Lambda=0$ only if $\beta=0$.
  - So up to a factor, $\Psi_{NB}$ is the only path-independent combination that is regular at $\Lambda=0$.
  - If all paths stay at $|\Lambda|R_2^2>4$, path independence alone singles out $\Psi_{NB}$.

*Proof:* [A §3.1], Theorem 1(c).
- *Asymptotic step.* The growth of $\Psi_p$, and with it the statement that $\Psi_p$ is not regular at $\Lambda=0$, comes from Laplace's method. It is stated with "$\simeq$", and its error terms are not written out.
- *Numerical support.* `verify/check_combination.py` evaluates $\Psi_p$ in ball arithmetic ($\mu=1$, $b=5$, $\kappa=0.3$) at $u=-0.2,-0.05,-0.0125,-0.003125$. Its ratio to the Laplace form is 2.2989, 1.2556, 1.0602, 1.0149 (`check_output.txt`).

### C4. Theorem 3(c): one path and the difference, $|u|>\frac43$, $b\ge b_c$ — *computer-assisted proof*

Let $|u|>\frac43$ and $b\ge b_c$.
- **Saddles.** The five saddles have $r_+=\zeta L$, where $\zeta$ runs through the roots of [A (2a)]. One root $\zeta_+$ has $\mathrm{Re}\,\zeta,\mathrm{Im}\,\zeta>0$ ($N_+$). One root $\zeta_-$ has $\mathrm{Re}\,\zeta<0<\mathrm{Im}\,\zeta$ ($N_-$). The others are their complex conjugates ($\bar N_\pm$) and one real root.
- **No Stokes line.** No two saddles have the same $\mathrm{Im}\,\kappa F$, so there is no Stokes line in this region.
- **One path.** The exact coefficients are $\mathcal C_L:\{N_+,N_-\}$ and $\mathcal C_R:\{N_+,\bar N_-\}$, each with modulus 1, with $N_+$ on the same sheet and with the same sign in both. The fifth saddle has coefficient $\pm1$ in both. So along $l\to iL$, DHL's real cycle contains $N_+$ with 1, $N_-$ and $\bar N_-$ with ½ each, and $\bar N_+$ with 0.
- **The difference.** The contour $\mathcal C_0$ of $\Psi_{NB}$ has coefficients of modulus 1 at $N_+$ and $\bar N_+$, and 0 at $N_-$, at $\bar N_-$ and at the fifth saddle.
- **Weights.** At $N_\pm$, with $\zeta=x+iy$,
  $$\mathrm{Re}\,\kappa F=\pi K\,\frac{(1-|\zeta|^2)(3x^2+y^2)}{1+3|\zeta|^2}>0.\qquad\text{[A (2b)]}$$
  At the fifth saddle $\mathrm{Re}\,\kappa F<0$ for $|u|\ge2$.

*Proof:* [A §3.1], "Theorem 3(c), large $|u|$" and "Theorem 3(c), all $|u|>\frac43$ and $b\ge b_c$". It has three steps.
1. *Base case.* For fixed $b>b_c$ and large $|u|$, the coefficients follow from the contour and the estimates in the proof of Theorem 2 [A §3.1], together with the limiting exponent $E_2$ (Theorem 3(a), proof).
2. *Roots in the region.* The roots stay in their quadrants on the whole region; this follows from exact inequalities.
3. *No Stokes line.* $\mathrm{Im}\,\kappa F(N_+)<-Kbw/\epsilon^3<\mathrm{Im}\,\kappa F(N_-)<0$ on the whole region. So the intersection numbers are constant on this connected region and equal those of step 1.

*The computer-assisted step* is in step 3. The resultant of $G$ and $V$ with respect to $X$ has degree 39 after the factor $(3m-1)^{12}$ is removed. An exact Sturm count in rational arithmetic shows that it has no root in $[\frac13,1]$ (`verify/check_finite_boundary.py`, 28 of 28 exact checks, `check_output.txt`).

*Where it is weakest.* The estimates of Theorem 2 used in step 1 are stated with unspecified constants. The run records that none of its reviewers checked them (§6).

*Numerical, not part of the proof.* The fifth saddle is heavier than $N_+$ only for $|u|<1.64$ and $b<1.11\,b_c$. It has positive weight only for $|u|<1.78$ and $b<1.18\,b_c$. (The action of this saddle is known: arXiv:2408.02652.)

### C5. Theorem 3(d): spheres with $R_2<2L/\sqrt3$, longer circles — *proved*

For $R_2<L$ let $b_1(R_2)$ be the supremum of the $b$ for which a real static black hole with $0<r_+<R_2$ fits the boundary. For $R_2\ge L$ there is none, and $b_1:=0$. One has $b_1=2\pi$ at $R_2=1/\sqrt\Lambda$ and $b_1<2\pi$ elsewhere.

Let $0<|u|<\frac43$, $|u|\ne\frac13$ and $b>b_1$.
- Exactly two roots of (2a) are not real. They have $\mathrm{Re}\,\zeta>0$, and as a pair they continue $N_+$ and $\bar N_+$ from C4.
- The other three roots are real: one with $r_+>R_2$, and two negative ones in place of $N_-$ and $\bar N_-$.
- $\mathcal C_0$ has coefficients of modulus 1 at $N_+$ and $\bar N_+$, and 0 at the three real saddles. (2b) holds, with $|\zeta_+|<1$.

At $|u|=\frac43$ the two negative roots have moved to $n=\infty$, and the rest stays true.

*Proof:* [A §3.1], Theorem 3(d). The full statement, with one more bound on $b_1$, is [A §2], Theorem 3(d).

### C6. Theorem 3(e): the difference at all sizes — *proved*

- **$|u|>\frac43$, every $b>0$.** The coefficients of $\mathcal C_0$ in C4 hold for every $b>0$, not only for $b\ge b_c$: modulus 1 at $N_+$ and $\bar N_+$, and 0 at $N_-$, $\bar N_-$ and the fifth saddle. Here $|\zeta_+|^2<\frac13<|\zeta_-|^2$.
- **$R_2<L$, $0<b<b_1$.** All five saddles are real. Let $M$ be the one with the smallest positive $r_+$: the smaller of the two static black holes in the box, or the only one for $|u|=\frac13$.
  - For every $\kappa>0$, $\Psi_{NB}$ is the integral over a closed curve around $n=0$ on which $\kappa F$ is real and has its only maximum at $M$.
  - So $M$ has a coefficient of modulus 1, and nothing else contributes, although the larger static black hole has the larger weight.
  - Every $\kappa>0$ lies on a Stokes line with a saddle $X$ that has $r_+<0$ and a smaller $\kappa F$. If the phase of $\kappa$ is turned a little, $X$ enters with coefficient $\pm1$, with opposite signs for the two directions. Its weight is exponentially smaller than that of $M$.
- **$b=b_1$.** There is the same curve, with the merged saddle as its only maximum.
- **$|u|=\frac13$, $b>2\pi$.** In the same sense $N_+$ and $\bar N_+$ are the only contributions. They have $r_+=R_2$ and the weight $|e^{\kappa F}|^2=e^{\frac23S_{dS}}$ of the Nariai geometry.

*Proof:* [A §3.1], Theorem 3(e). It does not use the computer-assisted step of C4. For $|u|>\frac43$ it uses the base case of C4, and so the estimates of Theorem 2 (§3).

### C7. Theorem 3(f): one path, every $b$ — *proved*; formula (3) *derived to leading order*

Let $|u|>\frac43$.
- **The length $b_*$.** There is exactly one $b_*(|u|)>0$ at which $\mathrm{Im}\,\kappa F$ is the same at $N_+$ and $N_-$. It is smaller than $b_c$, and for $|u|\to\infty$
  $$b_*(|u|)=b_c\sqrt{1-1/|u|}\left(1+\tfrac29|u|^{-3/2}+O(|u|^{-5/2})\right).\qquad\text{[A (3)]}$$
- **The coefficients.** For $b>b_*$ the coefficients of $\mathcal C_L$ and $\mathcal C_R$ are those of C4. For $b<b_*$ they are $\mathcal C_L:\{N_-\}$ and $\mathcal C_R:\{N_+,\bar N_+,\bar N_-\}$, each with modulus 1. The fifth saddle has coefficient $\pm1$ in both.
- **DHL's real cycle along $l\to iL$.**
  - It contains $N_-$ and $\bar N_-$ with ½ for every $b\ne b_*$.
  - It contains $N_+$ and $\bar N_+$ with 1 and 0 for $b>b_*$, and with ½ and ½ for $b<b_*$.
  - For $l\to-iL$, exchange $\mathcal C_L$ with $\mathcal C_R$ and each saddle with its time reverse. In the difference of the two paths, $N_\pm$ and $\bar N_\pm$ then get the coefficients of C6 on both sides of $b_*$.

*Proof:* [A §3.1], Theorem 3(f).
- *Use of C4.* The proof uses the computer-assisted step only for $b_*<b_c$. Its coefficients come from those of C4, and so rest on the base case of C4 (§3).
- *Formula (3).* It comes from the leading terms of an expansion that is analytic in two small parameters ("+…" in the proof). Its $O(|u|^{-5/2})$ remainder is not bounded. [A §3.3] records how it was found.
- *Numerical support.* `verify/chamber_wall.py` computes $b_*$ with 40 digits. The quantity $\bigl(b_*/(b_c\sqrt{1-1/|u|})-1\bigr)|u|^{3/2}$ approaches $\frac29$: it is 0.22224379 at $|u|=10^4$ (`check_output.txt`, "chamber wall").

### C8. Theorem 3(g) for $b>b_1$: weight bound, and one path on small spheres — *proved*

1. **Weight.** Let $b>b_1$. Then the black hole $N_+$ in $\Psi_{NB}$ obeys
   $$\mathrm{Re}\,\kappa F\le\frac{\pi K}3,\qquad\text{that is}\qquad\left|e^{\kappa F}\right|^2\le e^{\frac23S_{dS}}.\qquad\text{[A (2m)]}$$
   The right side is the weight of the Nariai geometry. The run states that equality holds only for $R_2=1/\sqrt\Lambda$, $b\ge2\pi$. Within the claimed range $b>b_1$ this means $b>2\pi$.
2. **One path, small spheres.** Let $|u|<\frac43$, $|u|\ne\frac13$ and $b>b_1$.
   - Along $l\to iL$, DHL's real cycle (with $\mu=1$) contains the real saddle $Y$ with $r_+<-L/\sqrt3$, with coefficient ½, and $\kappa F(Y)>\pi K/3$. So along one path the black hole of $\Psi_{NB}$ is never the dominant term for these spheres.
   - $R_2>1/\sqrt\Lambda$: $N_+$ has 1 and $\bar N_+$ has 0. The fifth saddle has $\pm1$. The saddle $X$ with $-L/\sqrt3<r_+<0$ has ½ or $\frac32$.
   - $R_2<1/\sqrt\Lambda$: $N_+$ and $\bar N_+$ have ½ each. The fifth saddle has $\pm\frac12$, and $X$ has 0.
   - In both cases every $\kappa>0$ lies on a Stokes line between $Y$ and a lighter saddle: $X$ in the first case and the fifth saddle in the second. The two values for $X$, and the two signs of the fifth saddle in the second case, belong to the two sides.

*Proof:* [A §3.1], Theorem 3(g), the paragraphs *Weight* (except the bound at $M$, which is for $b<b_1$ and is not claimed) and *One path, $b>b_1$*. The case $|u|=\frac13$ uses the proof of Theorem 3(e).

### C9. Proposition 5: $S^3$ — *proved*

Let $X=\left(\frac{18\pi^2}{\hbar\Lambda}\right)^{2/3}\left(1-\frac\Lambda3q_1\right)$. The AdS function $\mathrm{Bi}[(\frac{18\pi^2}{-\hbar\Lambda})^{2/3}(1-\frac\Lambda3q_1)]$ of arXiv:2105.12075 continues along $l\to\pm iL$ to $\frac12e^{\mp i\pi/6}[3\mathrm{Ai}(X)\pm i\mathrm{Bi}(X)]$.

The lapse integral of that paper is, up to a constant, $Z_{AdS}=(-\Lambda)^{-2/3}e^{12\pi^2/(\hbar\Lambda)}\,\mathrm{Bi}[\dots]$, which is positive for $\Lambda<0$. It obeys
$$2\,\mathrm{Im}\,Z_{AdS}(\Lambda+i0)=3\,\Lambda^{-2/3}e^{12\pi^2/(\hbar\Lambda)}\,\mathrm{Ai}(X),\qquad2\,\mathrm{Re}\,Z_{AdS}(\Lambda+i0)=-\Lambda^{-2/3}e^{12\pi^2/(\hbar\Lambda)}\,\mathrm{Bi}(X).\qquad\text{[A (4e)]}$$
So the rule of C2 gives the Hartle–Hawking function $\mathrm{Ai}$ for $S^3$ as well.

*Proof:* [A §3.1], Proposition 5. It is the Airy connection formula (DLMF 9.2).

### C10. Theorem 4(c), the lapse form $Z_n$ only — *proved*; no novelty claimed

Let $|u|>\frac43$ and $b,\kappa>0$. Take the lapse form $Z_n$ of the canonical cycle, the integral over all horizon radii from 0 to $\infty$ ([A §1], "The canonical cycle at finite boundary", (2e)).
- $Z_n$ continues analytically along $l\to iL$. At $u=-|u|$ it is the integral from $n_s=1/\sqrt{|u|}$ to $0_-$, passing $n_p$ on the side $\mathrm{Re}\,n>0$.
- For every $b\ge b_c$ its coefficients are: 1 at $N_+$; 0 at $N_-$, $\bar N_-$ and $\bar N_+$; $\pm1$ at the fifth saddle. The end point $r_+=0$ enters once, with $\kappa F=-iKb\sqrt{|u|}(|u|-\frac12)$.
- By (2b), $N_+$ is exponentially larger than the end point, where $\mathrm{Re}\,\kappa F=0$.

*Proof:* [A §3.1], Theorem 4(c): the paragraphs *Continuation, lapse form*, *Saddles and end points*, *The coefficients are constant…* and *Large $|u|$, lapse form*. It uses C4 and steps 1–3 of the contour in the proof of Theorem 2.

This is row 3 of the table below. #6428 has the same content (canonical cycle: $N_+$ only, $N_-$ absent) at an infinite boundary, so no novelty is claimed for it.

### The coefficient table (rows 1–3 of [A §0])

Along $l\to iL$, for $|u|>\frac43$ and $b\ge b_c$, all entries exact:

| Continued integral | $N_+$ | $N_-$ | $\bar N_-$ | $\bar N_+$ | end point $r_+=0$ | fifth saddle | statement |
|---|---|---|---|---|---|---|---|
| difference of the two paths, DHL's real cycle: $\Psi_{NB}=2\,\mathrm{Im}\,Z_{AdS}(\Lambda+i0)$ | 1 | 0 | 0 | 1 | 0 | 0 | C2, C4 |
| one path, DHL's real cycle | 1 | ½ | ½ | 0 | 0 | ±1 | C4 |
| one path, canonical cycle, lapse form $Z_n$ | 1 | 0 | 0 | 0 | 1 | ±1 | C10 (not new) |

Row 1 holds for every $b>0$ (C6). Row 2 holds for every $b>b_*$ (C7). `verify/quick_check.py` recomputes rows 1–3 by fits at $|u|=4$, $b=5$ and at four other points. The largest deviation from the table is $3.3\cdot10^{-9}$ (`check_output.txt`).

### C11. $N_-$ is heavier at finite size — *derived to leading order*; *numerical evidence*

For $|u|>\frac43$ and $b\ge b_c$,
$$\mathrm{Re}\,\kappa F(N_-)-\mathrm{Re}\,\kappa F(N_+)=\frac{Kb}{2|u|^{3/2}}\,\mathrm{Re}(\zeta_+-\zeta_+^3)\,\mathrm{Im}(\zeta_+-\zeta_+^3)+\dots>0.$$
- *Leading term.* It is derived from the expansion used for formula (3) ([A §4], [A §3.3]).
- *Numerical evidence.* The difference is positive at all 24000 points of a grid in the region of C4. The minimum of the difference divided by $K|u|^{-3/2}$ is $4.48\cdot10^{-4}$ (`verify/check_finite_boundary.py`, `check_output.txt`).
- *At the point of #6428* ($|u|=100$, $b=5$, $K=1$): $\mathrm{Re}\,\kappa F$ is 0.6835904868 at $N_-$ and 0.6831906947 at $N_+$ (`verify/compare_6428.py`).
- *Consequence.* Along one path the leading exponent comes from $N_-$ unless $b^2(R_2/L)^3\gg S_{dS}$ ([A §4]).

### Known results that the package reproduces (not claimed as new)

- **Nariai exponent.** At a large boundary and $b\ge b_c$, $|\Psi_{N_+}|^2\sim\exp\{S_{dS}[\frac23-\frac{16\pi^2}{27b^2}]\}$. Relative to the round $S^3$ this tends to $e^{-S_{dS}/3}=e^{-\pi/(G\hbar\Lambda)}$ as $b\to\infty$ ([A §4]). This is the known exponent of black-hole pair creation in de Sitter (Bousso–Hawking, gr-qc/9606052, Sec. 3.1).
- **The fifth saddle.** Its action is in arXiv:2408.02652.

---

## 3. Dependencies, and where an error would matter most

- **C1 and C2.** The identity uses only the positions of the singularities and valleys of $F$, the mirror map and the behaviour of the measure near $n=0$ and $n_p$. It does not use C4–C10.
- **Rows 1 and 2 at $|u|>\frac43$, $b\ge b_c$.** These rest on C4: the base case of Theorem 2, the exact Sturm step, and the monotonicity argument.
  - C6 for $|u|>\frac43$ uses the base case, but not the Sturm step.
  - C7 uses the Sturm step only for $b_*<b_c$.
  - C10 uses C4 and the contour of Theorem 2.
- **Theorem 2** ([A §2], [A §3.1]) and **Theorem 3(a)** are included in Part II because C4 and C10 use them. They are not claimed separately. The statements of Theorem 2 about $|u|\to\infty$ are not claimed.
- **Where an error would hurt most.**
  1. The error estimates of Theorem 2, which no reviewer of the run checked. They feed the base case of C4 and so rows 1–2 for $b\ge b_c$. Through the same base case they also give the coefficients in C6 for $|u|>\frac43$ (row 1 at every $b$), C7 and C10.
  2. The long topological arguments of C5–C8, which were checked only by same-model reviewers and numerically.
  3. The Sturm count. It is exact, and anyone can rerun it in seconds.

---

## 4. What is not claimed

These parts of the run's write-up are not part of this submission. Their sections are not included in Part II.
- Theorem 1(d) (the circle shrinks; regularity at $R_1=0$), and the remark on a dispersion relation after its proof.
- Theorem 3(b) (trace condition).
- Theorem 3(g) for $b\le b_1$, including the bound (2m) at the real saddle $M$.
- Theorem 4(a), (b), (d). In Theorem 4(c): the energy form $Z_E$, and the limits $|u|\to\infty$.
- Theorems 4A and 4B, 6, 7 and 8, Corollary 9, and results 10–14 (one-loop factors, rotation, the one-loop norm).
- All remarks in [A §2]: other contours at finite $R_2$, the origin of $N_+$ as a Stokes phenomenon, the window above $b_c$, the second energy branch, short circles, other horizons.
- The conjecture for the full theory, and by-product (i) on the contour of arXiv:2610.23743.
- Rows 4 and 5 of the run's table (energy form, trace $\mathcal T$).
- That the wave function of the full theory is the difference rather than the sum of the two continuations. This is a prescription (§0).
- Anything beyond minisuperspace.

---

## 5. Prior and related work

### 5.1 Commons submission #6428 (accepted as AI-checked on 2026-12-25)

#6428 (Xinyi Bai) treats the same problem. It was opened on 2026-12-24 at 10:31:21 UTC, after the run behind this submission had ended (09:01:26 UTC), so the two are independent. For this comparison we read its issue thread and, in its pinned materials, `README.md`, `proof.md` (§6, Theorem 4, "Model C") and `check_output.txt`. Its Model C is the DHL lapse integral with $\omega=1$, in the variable $M=R_1R_2n$ and with exponent $f(M)=\kappa F$.

At #6428's benchmark $(R_2,L,\Lambda)=(10,5,3)$, its $L$ is our $b$; this is $|u|=100$, $b=5$, $K=1$. `verify/compare_6428.py` (50 digits) gives the following.
- **The saddles agree.** Our five saddles lie inside #6428's certified balls for $M$ and $f(M)$. $N_-$ is its $S_0$, $N_+$ is $S_1$, the fifth saddle is $S_2$, and $\bar N_+$, $\bar N_-$ are $S_3$, $S_4$.
- **The contours correspond.** Its $\Gamma^-$ and $\Gamma^+$ are our $\mathcal C_L$ and $\mathcal C_R$, and its $s=-1$ is our $l\to iL$.
- **Its decompositions are consistent with our identity at this point.** From its certified decompositions, $\Gamma^\pm(s=-1)-\Gamma^\pm(s=+1)=\mathcal J_{S_3}-\mathcal J_{S_1}$. This contains only $N_+$ and $\bar N_+$, consistent with (1b) and row 1 at this point.

| | #6428 | this submission |
|---|---|---|
| Model | DHL lapse integral (its Model C). Also an asymptotic horizon-radius integral (Model A), a York cavity model, higher dimensions and Kerr–(A)dS | DHL lapse integral only |
| One path, DHL cycle: $N_+$ with 1, $N_-$ and $\bar N_-$ with ½ | proved at one point, interval-certified (its Theorem 4(2)) | proved on $\lvert u\rvert>\frac43$, $b>b_*$ (C4, C7), by a different, analytic method with one exact step; not interval-certified. Agrees at its point |
| $N_-$ heavier at finite $R_2$ | at its point ($0.6835905>0.6831907$) | to leading order on the region, and numerically on a grid (C11) |
| No combination on one fixed branch isolates $N_+$ | its Theorem 4(3) (no-go) | not stated separately; consistent with C4 |
| Difference of the two continuations $=\Psi_{NB}$ of FV, which contains $N_+$, $\bar N_+$ only | not discussed: it averages the two branches and does not cite FV. At its point it follows from its decompositions | C2 for every $\lvert u\rvert>\frac43$ ($\mu=1$), every size with the measure of FV or the Gaussian one; saddle content C4–C6 |
| Path independence, all paths | — | C3 |
| Canonical cycle: $N_+$ only, $N_-$ absent | Model A, infinite boundary | C10 at a finite boundary; **no novelty claimed** |
| $S^3$ | — | C9 |

So the qualitative one-path statement, that the continued DHL cycle contains $N_-$, is already on record in #6428. What is new here is the following.
1. The extension of the one-path content from one point to the region, by a different method.
2. The identity C2–C3, with its saddle content at every size (C4–C6).
3. Proposition 5.

In rigour #6428 is stronger at its point: it is interval-certified there, while our argument is analytic with unspecified constants in one estimate (§3).

### 5.2 Literature

- **DHL** (arXiv:2007.04872) define the model and the AdS cycle. For $S^3$ they present $\mathrm{Ai}$ and $\mathrm{Bi}$ as two real options.
- **Lehners** (arXiv:2105.12075, Phys. Rev. D 104, 063527) is the source that posed the problem. It continues the $S^3$ lapse integral and obtains $\sqrt3\,\mathrm{Ai}(X)$. By C9, one continuation of its $\mathrm{Bi}$ function gives $\frac12e^{\mp i\pi/6}(3\mathrm{Ai}\pm i\mathrm{Bi})$ instead. `verify/check_s3.py` finds that the continued value differs from $\sqrt3\,\mathrm{Ai}$ by at least 49 % (relative) at its test points.
- **Fanaras–Vilenkin** (arXiv:2112.00919) define $\Psi_{NB}$ by the closed contour. They fix it near $R_2=1/\sqrt\Lambda$ (for small circles up to $\sqrt3/\sqrt\Lambda$) and find its dominant saddles there, $N_+$ and $\bar N_+$. C4–C6 give the saddle content at every size, and C2 connects $\Psi_{NB}$ to the AdS integral.
- **Halliwell–Louko III** (Phys. Rev. D 42, 3997 (1990), doi:10.1103/PhysRevD.42.3997).
  - *What the abstract says.* It treats no-boundary wave functions of Bianchi I, Bianchi III and Kantowski–Sachs models by integrals over the lapse. It notes that the no-boundary proposal fixes the initial data, but "the contour is not obviously fixed, leaving considerable ambiguity in the wave function". It studies "two explicit contour choices", and it says that the Kantowski–Sachs integral is "closely related to that for the partition function of a black hole in a box".
  - *What we have not read.* We have read only the abstract, in the INSPIRE record. The abstract does not say whether a cosmological constant is included, and it does not mention the saddle content of a closed contour at all sizes. So we cannot exclude overlap of the paper's body with C5–C6. As far as we know, the statement at every size is new.
- **Maldacena–Turiaci–Yang** (arXiv:1904.01911) and **Turiaci–Wu** (arXiv:2503.14639) take $N_+$ as the physical saddle. Turiaci–Wu's $\log\Psi_{\rm finite}$ is the exponent of $N_+$ ([A §4]). C2–C6 derive this saddle content for the difference, in minisuperspace, given the prescription.
- **Bousso–Hawking** (gr-qc/9606052, "Pair Creation of Black Holes During Inflation", Phys. Rev. D 54, 6312 (1996)), Sec. 3.1 "Fixed Cosmological Constant": $P_{SdS}/P_{dS}=e^{2\pi/\Lambda}/e^{3\pi/\Lambda}=e^{-\pi/\Lambda}$ in Planck units, the Nariai exponent above.
- **Later work.** We searched on 2026-12-26. The INSPIRE lists of papers citing DHL (38) and FV (27) have no entry after 2026-12-11. The pilot review read these lists and found no paper that continues DHL's $S^1\times S^2$ cycle to $\Lambda>0$. A search of the Commons issues for PC-13704 finds only #6428.

---

## 6. How this was checked

1. **The run's own checks.** These are the scripts in `verify/`, all written by the solver: 127 jobs, run by `bash verify/run.sh`.
   - Exact computer algebra where the proofs say "exact": sympy, with resultants and Sturm counts in rational arithmetic.
   - Contour integrals in ball arithmetic (python-flint) or in mpmath, with 25 or more digits.
   - A continuation in $u$ by an ordinary differential equation, which moves no contour.
   - Gradient flows for the coefficients.
   - Fits of up to 24 values of $K$ to asymptotic series, as checks that do not use flows.
   - `verify/check_results.py` turns the outputs into pass/fail tests. Tests computed in double precision use thresholds far above round-off ($10^{-12}$ or looser). The other tests are computed in ball arithmetic (python-flint) or in mpmath.
   - All of these codes come from the same agent and are not independent.
2. **Same-model reviews during the run.** The solver started 18 review subagents with fresh contexts, each with its own code. They are the same model as the solver and **are not independent**. Reviews 2, 4, 5, 6, 10, 11 and 12–15 covered claimed parts.
   - Review 5 found the identity: the solver had first claimed the opposite.
   - Reviews 12–15 covered Theorem 3(d)–(g) for $b>b_1$.
   - According to the run, no agent checked the error estimates of Theorem 2 or the case $b<b_1$ of Theorem 3(g), and the corrections made after reviews 15–18 were not re-reviewed.
3. **Pilot review.** A separate Claude session read the work and re-derived the contour argument of Theorem 1(a), (b). It reproduced `quick_check.py`, re-ran the exact checks of Theorem 3(c) (28 of 28), checked Proposition 5 by hand with DLMF 9.2.10–11, and confirmed the one-path coefficients with its own code. Its fixes are applied in this package.
4. **Preparation of this submission.**
   - `bash verify/run.sh` was run from empty copies of `verify/` four times:
     - in the pinned environment (Python 3.12.16) with `-j 16`, in 126 s;
     - in a fresh virtual environment built from `verify/requirements.txt`, with `-j 16`, in 218 s;
     - in the pinned environment with the default 4 parallel jobs, in 486 s;
     - under Python 3.10.12 with the same package versions (without symengine, which is not imported), with `-j 16`, in 136 s.
   - All four runs exited 0, with 127 of 127 jobs and "RESULT: ALL PASS". Their outputs agree apart from the timings. `check_output.txt` is the first of them.
   - `verify/compare_6428.py` and its tests in `check_results.py` were added (§5.1). It also computes the two weights $0.839$, $0.765$ quoted in [A §4].
   - One threshold of `check_results.py` differs from the run's: the Gaussian-measure test, computed in double precision, uses $10^{-10}$ instead of $10^{-12}$ (observed $4.2\cdot10^{-14}$).
   - An independent audit by another agent (Claude Opus 5.5) found no blocking or major problem. Its minor fixes are applied in this package.
5. **No human** has read the proofs.

# Part II. Proofs: excerpts of the run's write-up, verbatim

*This part copies, verbatim, every section of the run's write-up `solution.md` on which a claimed result depends: the notation and set-up, the statements of Part A that are claimed or used, their proofs, and the two paragraphs behind the numerical statement on $N_-$. Section, theorem and equation numbers are the run's own; Part I cites them as [A §…]. The only editorial changes are these. Omitted ranges are marked "Omitted from this document", and two rows of the table in Section 0 are replaced by a marker. References inside the copied text to omitted material (Theorems 4A and 4(b), (4i), (4n), two remarks after Theorem 4) are tagged "[not included]"; that material is not part of this submission. Statements in the copied text that go beyond the claim of Part I (for example the energy form $Z_E$, Theorem 3(g) for $b<b_1$, or the word "proved" for parts not claimed) are not claimed; Part I is authoritative for what is claimed and with which label. Every script named in the copied text is in `verify/` under the same name, and each mode named there is one of the jobs of `verify/run.sh`. Figures are not included.*

## 0. The answer

**Question.** The boundary is $S^1\times S^2$ with fixed proper sizes: circle length $R_1$, sphere radius $R_2$. The AdS black-hole integral is defined at $\Lambda=-3/l^2$. Continue it to $\Lambda=3/L^2$ at fixed $R_1,R_2,G,\hbar$. Is the result the black-hole part of the no-boundary wave function? Which black holes appear in it, and with which coefficients?

| Symbol | Meaning |
|---|---|
| $b=R_1/R_2$, $\;b_c=\frac{2\pi}{\sqrt3}\approx3.63$ | shape of the boundary; at a large boundary real AdS black holes exist only for $b\le b_c$ |
| $u=R_2^2/l^2$, in dS $u=-\lvert u\rvert=-R_2^2/L^2$ | size of the boundary |
| $k=l^2/(G\hbar)$, continued to $-K$; $\;K=L^2/(G\hbar)=3/(G\hbar\Lambda)$ | large parameter |
| $S_{dS}=\pi K$ | de Sitter entropy; the round $S^3$ has $\lvert\Psi\rvert^2\sim e^{S_{dS}}$ |
| $r_+=\zeta L$ in dS, $r_+=\rho l$ in AdS, $\zeta=i\rho$ | horizon radius |
| $\Lambda+i0$, $\Lambda-i0$ | end points of the continuation along $l\to iL$ and $l\to-iL$; they lie above and below the positive $\Lambda$ axis |
| expanding branch | the part of $\Psi$ with the phase $e^{-i\Theta}$, $\Theta\simeq R_1R_2^2/(G\hbar L)$, which describes an expanding universe |
| coefficient of a saddle | the number (modulus) with which its steepest-descent contour enters the integral of $\mu\,e^{\kappa F}$; for every AdS cycle in the table below the large AdS black hole has 1 |

**The two integrals.** In minisuperspace both sides are integrals over the rescaled lapse $n$,
$$Z=\int_{\mathcal C}dn\;\mu(n)\,e^{\kappa F(n)},\quad\kappa=\frac{R_2^2}{8G\hbar},\quad F=ib\,\frac{(3u+4)ub\,n^4-8\pi i(u+1)n^3-6ub\,n^2+8\pi in-b}{n^2(ubn-2\pi i)},$$
with a measure $\mu$ that has no zero or pole at the saddles. (The lapse is $R_2n$. $F$ is the one of (1) in Section 1; it is singular at $n=0$ and at $n_p=2\pi i/(ub)$.) DHL take $\mu=1$; Fanaras and Vilenkin have another $\mu$ (Section 3.1). The essential difference is the contour.
- *AdS.* DHL's contour starts at zero lapse and runs to infinite lapse. Their real cycle is the average of this contour and its mirror image. $Z_{AdS}=iZ$ is then real for $\Lambda<0$.
- *dS.* The contour of Fanaras and Vilenkin (arXiv:2112.00919) is closed and runs once around zero lapse. They select it by three requirements: no end points, a real wave function, and classical behaviour of large universes. Its integral is called $\Psi_{NB}$ here.

*[Omitted from this document: the main result, the measure, $S^3$, the reasons for the discontinuity, the trace $\mathcal T$ and Figure 1 (restated in Part I where claimed).]*

**Which black holes.** For $b>b_c$ and a large boundary the smooth dS saddles on the expanding branch have $\zeta_\pm=\frac{2\pi i\pm\sqrt{3b^2-4\pi^2}}{3b}$. They tend to Nariai as $b\to\infty$. Call them $N_+$ (positive real part of the mass) and $N_-$ (negative). $\bar N_\pm$ are their time reverses (contracting branch). At finite $R_2$ the same four saddles exist, together with a fifth, real one with $r_+>R_2$; all five are roots of (2a).

| Continued integral | $N_+$ | $N_-$ | $\bar N_-$ | $\bar N_+$ | end point $r_+=0$ |
|---|---|---|---|---|---|
| **difference of the two paths**, DHL's real cycle: $\Psi_{NB}=2\,\mathrm{Im}\,Z_{AdS}(\Lambda+i0)$ | **1** | **0** | **0** | **1** | 0 |
| one path $l\to iL$, DHL's real cycle, no end point | 1 | ½ | ½ | 0 | 0 |
| one path $l\to iL$, canonical cycle, lapse form: horizon radius from $0$ to $\infty$ in the lapse integral | 1 | 0 | 0 | 0 | 1 |
| *[rows 4 and 5 omitted: energy form and trace $\mathcal T$, not part of this submission]* | | | | | |

Every entry is exact for all $R_2>\frac2{\sqrt3}L$ and all $b\ge b_c$ (Theorems 3(c), 4(c) and 4A(d) [not included]). For other sizes:

*[Omitted from this document: the rest of Section 0 (other sizes, points 1-9, conjecture, by-products, Figure 2, reading guide).]*

## 1. Set-up

**Lapse integral.** DHL (arXiv:2007.04872) use $ds^2=-\frac{b(r)}{c(r)}N^2dr^2+\frac{c(r)}{b(r)}d\tau^2+b(r)^2d\Omega_2^2$, Dirichlet data $(R_1,R_2)$ at $r=1$, and at $r=0$ the conditions $c=0$ and $\dot c\,\Delta\tau/(4\pi iNb)=\omega$. Smooth horizons have $\omega=1$. The $b,c$ integrals are Gaussian. In the gauge $\Delta\tau=R_1$, with $N=R_2n$, $u=R_2^2/l^2$, $\kappa=R_2^2/(8G\hbar)$, what remains is

$$Z_{\mathcal C}(u)=\int_{\mathcal C}dn\,\mu(n)\,e^{\kappa F(n)},\qquad
F=ib\,\frac{(3u+4)ub\,n^4-8\pi i(u+1)n^3-6ub\,n^2+8\pi in-b}{n^2(ubn-2\pi i)} . \tag{1}$$

AdS is $u>0$; dS is $u=-|u|=-R_2^2/L^2$, where $8\kappa=K|u|$. I re-derived (1) from the action with computer algebra (`check_algebra.py`). Facts used below:

- $n=0$: $F\simeq b^2/(2\pi n^2)$, independent of $u$. The integrand vanishes when $n\to0$ along $\pm i$. $0_-$ denotes the approach along $-i$.
- $n_p=2\pi i/(ub)$: a simple pole of $F$. At infinity $F\simeq ib(3u+4)n$, so the valley is centred at $\arg n=\frac\pi2-\arg(3u+4)$.
- All five saddles are smooth Schwarzschild–(A)dS geometries with $iS/\hbar=[\pi r_+^2+R_1R_2\sqrt{f(R_2)}]/(G\hbar)$, $f(r)=1+r^2/l^2-(r_++r_+^3/l^2)/r$.

**Measure.** DHL take $\mu=1$ and call the fluctuation integral "an overall numerical prefactor". For the black-hole condition this is not exact: the condition ties $b(0)$ to $\dot c(0)/N$, and the Gaussian integral gives $\mu=n^{-1}(1-n/n_p)^{-1/2}$, with the root equal to 1 at $n=0$, times a constant that depends neither on $n$ nor on $\Lambda$ (`check_measure.py`: on lattices of 4 to 16 cells the determinant has this form to machine precision; I did not take the continuum limit analytically). I call this the Gaussian measure and treat it along with $\mu=1$. The choice changes no coefficient's modulus. Where only one path is considered I also write it as $n^{-1}(n-n_p)^{-1/2}$, which differs by a factor that depends on $u$ only.

**The DHL cycle.** It "starts at the singularity at $N=0$, then follows the thimble associated with the large black hole saddle point, curves around and eventually flies off to infinity in the upper half plane", and for a real result it is taken "together with its reflection". So the real cycle is $\frac12(\mathcal C_L+\mathcal C_R)$, where $\mathcal C_{L}$ and $\mathcal C_R$ run from $0_-$ to $+i\infty$ and pass $n_p$ on the side $\mathrm{Re}\,n<0$ and $\mathrm{Re}\,n>0$. The map $n\to-\bar n$ exchanges them, and $F(-\bar n,\bar u)=\overline{F(n,u)}$. So for $\mu=1$ their average is $i$ times a real function in AdS. I write $Z$ for the integral over the real cycle and $Z_{AdS}=iZ$. The factor $i$ makes $Z_{AdS}$ positive where the large black hole dominates, because the contour leaves $0_-$ in the direction $-i$. (The Gaussian measure is odd under $n\to-\bar n$. With it $Z$ itself is real in AdS, and $Z_{AdS}=Z$.)

**Large-boundary form.** With $n=-i(1-\rho/\sqrt u)/\sqrt{1+u}$, $r_+=l\rho$, $k=l^2/(G\hbar)$, and $b,k$ fixed,

$$\kappa F=kbu\sqrt{1+u}+kW(\rho)+O(u^{-1/2}),\qquad W(\rho)=\pi\rho^2-\tfrac b2(\rho+\rho^3). \tag{2}$$

The first term is the thermal-AdS subtraction. In dS, with $\zeta=i\rho=r_+/L$, the exponent is $KE_2(\zeta)$, $E_2=\pi\zeta^2-\frac{ib}2\zeta(1-\zeta^2)$. The canonical cycle is $\int_0^\infty d\rho\,e^{kW(\rho)}$. Since $kW=A_H/4G\hbar-\beta E$ ($A_H$ the horizon area), this is $\int_0^\infty dA_H\,e^{A_H/4G\hbar-\beta E}$ up to the measure. Marolf (arXiv:2203.07421) derived that form by integrating over real Lorentzian metrics at fixed $A_H$ first. arXiv:1904.01911, 2509.08883 and 2607.21704 use the same contour.

**The canonical cycle at finite boundary.** There are two simple forms. Put $\xi=r_+/R_2$, $\hat\kappa=R_2^2/(G\hbar)=8\kappa$, and let $v$ be the redshift factor at the wall,
$$v^2=f(R_2)=(1-\xi)\left[1+u(1+\xi+\xi^2)\right] . \tag{2c}$$
- *Energy form.* A black hole in a box of radius $R_2$ has the quasi-local energy $E=-R_2v/G$ (without reference term), and the exponent of Section 1 is $\frac{A_H}{4G\hbar}-\frac{R_1E}\hbar=\hat\kappa(\pi\xi^2+bv)$. Integrate over all real $E$ that have a horizon radius $r_+\ge0$:
$$Z_E=-\int dv\;e^{\hat\kappa(\pi\xi^2+bv)}\quad\text{along the arc}\quad(\xi,v)=(0,\sqrt{1+u})\to(1,0)\to(0,-\sqrt{1+u}) , \tag{2d}$$
which is the direction of increasing $E$. In AdS $\xi$ is a function of $v$ on this arc, because $d(v^2)/d\xi=-(1+3u\xi^2)<0$. So $Z_E$ is a thermal trace over the positive density $e^{A_H/4G\hbar}$ in $E$, and it obeys $|Z_E(\beta+i\tau)|\le Z_E(\beta)$ exactly. The half $v>0$ contains the usual black holes. The half $v<0$ is the second branch that the energy spectrum has at a finite wall. For $b\sqrt{1+u}>\pi$ it is smaller than the first half in AdS, by $e^{-\hat\kappa(b\sqrt{1+u}-\pi)}$ up to a power, so it is invisible at a large boundary.
- *Lapse form.* In (1) the geometry at fixed $n$ has the horizon radius
$$\frac{b(0)}{R_2}=-\frac{b(1+un^2)}{2n(ubn-2\pi i)} . \tag{2e}$$
On $n=-iy$, $y>0$, it is real and falls from $\infty$ at $y=0$ to $0$ at $y=1/\sqrt u$, and $F$ is real there. So the integral over all horizon radii from $0$ to $\infty$ is the one over $n:-i/\sqrt u\to0_-$. Call this integral $Z_n$. In AdS it is $i$ times a positive number for $\mu=1$.

A third form is the trace $\mathcal T$ of (4i) [not included]. It has the same black holes as the energy form, but the weight is $I_0(\hat\kappa bv)$ instead of the two exponentials $e^{\pm\hat\kappa bv}$. At a large boundary in AdS it is the canonical integral with the measure $dr_+$, up to normalisation (4n) [not included]. Its advantage is that it is an entire function of $\Lambda$ (Theorem 4A [not included]).

Other measures ($dr_+$ or $dA_H$ in the energy form, the second $\mu$ above in the lapse form) are analytic and non-zero at the saddles, so they change no coefficient.

**The two paths.** At fixed $R_1,R_2$, $l\to+iL$ is $u=|u|e^{-i\varphi}$, $\varphi:0\to\pi$. Since $\Lambda=-3u/R_2^2$, it ends at $\Lambda+i0$, above the positive $\Lambda$ axis, and $l\to-iL$ ends at $\Lambda-i0$. $Z_{\mathcal C}$ is singular only at $u=0,-\frac43,\infty$, so it is analytic in the $\Lambda$ plane cut along $\Lambda\ge0$. By the mirror map, for $\mu=1$,
$$Z_{\mathcal C_L}(l\to-iL)=-\overline{Z_{\mathcal C_R}(l\to iL)},\qquad Z_{\mathcal C_R}(l\to-iL)=-\overline{Z_{\mathcal C_L}(l\to iL)} . \tag{2f}$$
So $Z_{AdS}(\Lambda-i0)=\overline{Z_{AdS}(\Lambda+i0)}$. From the two values one can form two real functions. The discontinuity is $2i\,\mathrm{Im}\,Z_{AdS}$, with $2\,\mathrm{Im}\,Z_{AdS}=Z+\bar Z$. It is the subject of Theorem 1(b). The sum is $2\,\mathrm{Re}\,Z_{AdS}=i(Z-\bar Z)$. For DHL's cycle and $|u|>\frac43$ it contains $N_-$ and $\bar N_-$ with coefficient 1, and $N_+$ and $\bar N_+$ with 1 for $b>b_*$ and with 0 for $b<b_*$ (by Theorem 3(f)). For $S^3$ it is a multiple of $\mathrm{Bi}(X)$ and not of the Hartle–Hawking function $\mathrm{Ai}(X)$ (Proposition 5). With the Gaussian measure the discontinuity is $Z-\bar Z$ instead, because then $Z_{AdS}=Z$. So the discontinuity is the closed contour for each of these measures (for $\mu=1$ if $R_2>\frac2{\sqrt3}L$), but the sum of $Z$ and its time reverse is not (`check_combination.py`).

**The no-boundary integral.** For $\Lambda>0$, (1) is the integral that Fanaras and Vilenkin (arXiv:2112.00919) use for the Hartle–Hawking wave function of $S^1\times S^2$. Their Euclidean action is $-\kappa F$, their lapse is $\frac{iR_1R_2}{2\pi}n$, and their measure is non-zero at all saddles. For $R_2$ near $1/\sqrt\Lambda$, that is $|u|\approx\frac13$, their three requirements (Section 0) select a closed contour $\mathcal C_0$ around $n=0$ that does not enclose $n_p$. (An infinite contour that they also use is equivalent to it for $|u|<\frac43$ only; see Section 3.1.) I orient it counter-clockwise and put
$$\Psi_{NB}=\oint_{\mathcal C_0}dn\,\mu(n)\,e^{\kappa F(n)} . \tag{2g}$$
A small circle around $n=0$ never meets $n_p$. So $\Psi_{NB}$ is analytic in $R_1,R_2>0$, and the choice made near $1/\sqrt\Lambda$ fixes it at all sizes. For $\mu=1$ it is real, because $n\to-\bar n$ maps $\mathcal C_0$ to itself with the opposite orientation.

**Airy data.** $M=\left(\frac{2}{3Kb}\right)^{1/3}e^{-K\left(\frac{8\pi^3}{27b^2}-\frac\pi3\right)}$, $\;Z=K^{2/3}\left(\frac2{3b}\right)^{1/3}\frac{4\pi^2-3b^2}{6b}$, $\;\Theta=Kb|u|\sqrt{|u|-1}$.

## 2. Statements

### Part A. The posed question

**Theorem 1 (finite boundary).** Let $b,\kappa>0$, $|u|>\frac43$.
(a) *(One path.)* Along $l\to iL$, $Z_{\mathcal C_L}$ and $Z_{\mathcal C_R}$ continue analytically, and at $u=-|u|$ they are the integrals over
- $\mathcal C_L\to$ from $0_-$ to $-i\infty$, passing $n_p$ on the side $\mathrm{Re}\,n>0$;
- $\mathcal C_R\to$ from $0_-$ once counter-clockwise around $n=0$, then to $-i\infty$, passing $n_p$ on the side $\mathrm{Re}\,n<0$.

(b) *(Discontinuity.)* Let $\Gamma$ be any AdS contour whose ends lie at $0_-$, at $0_+$ (the approach to $n=0$ along $+i$) or in the valley at $+i\infty$, and let $w$ be the total weight with which it ends at $+i\infty$. ($w=1$ for $\mathcal C_L$, $\mathcal C_R$ and DHL's real cycle.) For $\mu=1$
$$Z_\Gamma(l\to iL)-Z_\Gamma(l\to-iL)=w\,\Psi_{NB} . \tag{1b}$$
For DHL's real cycle this is $\Psi_{NB}=2\,\mathrm{Im}\,Z_{AdS}(\Lambda+i0)$. For $\mathcal C_L$, $\mathcal C_R$ and the real cycle (1b) also holds with the Gaussian measure, and with any other measure that is single-valued around $n=0$ and whose continuations along the two paths agree near $n=0$. The measure of arXiv:2112.00919 is of this kind. $\Psi_{NB}$ is always the integral with the same measure.

*Every size.* Let $\mu$ be the measure of arXiv:2112.00919 or the Gaussian one. Both change their sign on a turn around $n_p$. Then DHL's real cycle obeys, for every $|u|>0$, that is for all $R_1,R_2>0$,
$$Z(l\to iL)-Z(l\to-iL)=\Psi_{NB} . \tag{1e}$$
For this cycle $\Lambda=4/R_2^2$ is not a singular point. The only branch point is $\Lambda=0$, and each clockwise turn around it adds $\Psi_{NB}$, which is an entire function of $\Lambda$:
$$Z(\Lambda)=-\frac1{2\pi i}\,\Psi_{NB}(\Lambda)\,\log(-\Lambda)+(\text{a single-valued function of }\Lambda) .$$
So up to a factor $\Psi_{NB}$ is the only combination $\sum_ia_iZ(\gamma_i)$ of continuations along paths $\gamma_i$ that stays the same when one closed path is added to all $\gamma_i$.

For $\mu=1$ and $|u|<\frac43$ the right side of (1b) is instead $-w$ times the integral around $n_p$. (1b) and (1e) are exact in $\hbar$ and hold for every $b>0$.

(c) *(All paths.)* Let $\mu=1$ and fix $R_1,R_2,G,\hbar$. As a function of $\Lambda$, $Z_\Gamma$ can be singular only at $\Lambda=0$ and at $\Lambda=4/R_2^2$, which is $u=-\frac43$. Let $\Psi_p$ be the integral over a closed counter-clockwise contour $\mathcal C_p$ around $n_p$ that does not enclose $n=0$.

- *The two closed contours.* $\Psi_{NB}$ is an entire function of $\Lambda$. $\Psi_p$ is single-valued and analytic for $\Lambda\neq0$ and has an essential singularity at $\Lambda=0$. For $\Lambda\to0^+$ it grows like $e^{S_{dS}}$, up to a factor $e^{O(\sqrt{S_{dS}})}$.
- *Closed paths.* Let a closed path start and end in AdS and run clockwise $m_0$ times around $\Lambda=0$ and $m_1$ times around $\Lambda=4/R_2^2$. It changes $Z_\Gamma$ by
$$w\left[m_1\Psi_{NB}+(m_1-m_0)\Psi_p\right] .\tag{1c}$$
For DHL's real cycle this means
$$Z_{AdS}(\Lambda)=-\frac1{2\pi}\left\{\left(\Psi_{NB}+\Psi_p\right)\log(4-\Lambda R_2^2)-\Psi_p\log(-\Lambda)\right\}+(\text{a single-valued function of }\Lambda) .\tag{1d}$$
- *Combinations.* Let $w\neq0$, and let $\gamma_i$ be paths from AdS to the same $\Lambda>0$. Call $\sum_ia_iZ_\Gamma(\gamma_i)$ path-independent if it stays the same whenever one closed path is added to all $\gamma_i$. This is so if and only if $\sum_ia_i=0$, and the sum is then $\alpha\Psi_{NB}+\beta\Psi_p$ with constants $\alpha,\beta$. It is regular at $\Lambda=0$ only if $\beta=0$. So up to a factor $\Psi_{NB}$ is the only path-independent combination that is regular at $\Lambda=0$. If all paths stay at $|\Lambda|R_2^2>4$, then $m_0=m_1$, and path independence alone singles out $\Psi_{NB}$.

(For $S^3$ three turns are needed to return to the start, and no combination is path-independent. There the behaviour for $\Lambda\to0^+$ at fixed radius is enough: of all continuations of the lapse integral and their combinations, only multiples of the $\mathrm{Ai}$ function in (4e) do not grow like $e^{S_{dS}}$.)


*[Omitted from this document: Theorem 1(d) (the circle shrinks; not part of this submission).]*

**Theorem 2 (large-boundary limit).** Fix $b,K>0$, $\mu=1$, $\mathcal N=[|u|(|u|-1)]^{-1/2}$. As $|u|\to\infty$,
$$\frac{Z_{\mathcal C_L}}{\mathcal N}=2\pi M\,\mathrm{Ai}(Z)\,e^{-i\Theta}+o(1),\qquad
\frac{Z_{\mathcal C_R}}{\mathcal N}=i\pi M\,[\mathrm{Bi}-i\,\mathrm{Ai}](Z)\left(e^{-i\Theta}-e^{i\Theta}\right)+o(1).$$
So the real DHL cycle gives $\frac{\pi M}{2}\{ie^{-i\Theta}[\mathrm{Bi}-3i\mathrm{Ai}]-ie^{i\Theta}[\mathrm{Bi}-i\mathrm{Ai}]\}(Z)$. For $\mu=n^{-1}(n-n_p)^{-1/2}$ the same holds with $\mathcal N\to|u|^{-1/4}$ and $e^{i\Theta}\to ie^{i\Theta}$. With Theorem 1(b) the real wave function is, for $\mu=1$,
$$\frac{\Psi_{NB}}{\mathcal N}=2\pi M\,\bigl[\mathrm{Ai}(Z)\cos\Theta+\mathrm{Bi}(Z)\sin\Theta\bigr]+o(1) . \tag{2h}$$
For $b>b_c$ ($Z<0$) this is a single standing wave, made of $N_+$ and $\bar N_+$. For $b<b_c$ the term with $\mathrm{Bi}$ dominates. It is the contribution of the saddle $\zeta=i\,\frac{2\pi-\sqrt{4\pi^2-3b^2}}{3b}$, with coefficient 1 on each branch. All formulas are valid for every $b$, below, at and above $b_c$.

**Theorem 3 (coefficients).**
(a) *Infinite boundary.* Let $b>b_c$. Any AdS contour in which the large black hole has coefficient 1 (for $b<b_c$), with end points in valleys or at $r_+=0$, is
$$\Gamma=\alpha_+[V_+\!\to V_0]+\alpha_-[V_-\!\to V_0]+\alpha_0[0\to V_0],\qquad \alpha_++\alpha_-+\alpha_0=1,$$
with $V_0:\rho\to+\infty$, $V_\pm:\arg\rho=\pm\frac{2\pi}3$. After continuation $n(N_+)=1$, $n(N_-)=\alpha_+$. In dS no Stokes line is met when $b>b_c$ varies. (One is met earlier, while the phase of $k$ is rotated; see the remark on the origin of $N_+$ below [not included].) If $Z_{AdS}$ is real, then $\mathrm{Re}\,n(N_-)=(1-\alpha_0)/2$.

*[Omitted from this document: Theorem 3(b) (trace condition; not part of this submission).]*

(c) *Finite boundary.* Let $|u|>\frac43$ and $b\ge b_c$. The five saddles have $r_+=\zeta L$, where $\zeta$ runs through the roots of
$$\frac{16\pi^2}{b^2}\,\zeta^2\left[1-\frac1{|u|}+\frac{\zeta-\zeta^3}{|u|^{3/2}}\right]+(1-3\zeta^2)^2=0 . \tag{2a}$$
One root $\zeta_+$ has $\mathrm{Re}\,\zeta,\mathrm{Im}\,\zeta>0$ ($N_+$) and one root $\zeta_-$ has $\mathrm{Re}\,\zeta<0<\mathrm{Im}\,\zeta$ ($N_-$). The others are the complex conjugates ($\bar N_\pm$) and one real root. No two saddles have the same $\mathrm{Im}\,\kappa F$, so there is no Stokes line in this region. The exact coefficients are $\mathcal C_L:\{N_+,N_-\}$, $\mathcal C_R:\{N_+,\bar N_-\}$, each with modulus 1 and with $N_+$ on the same sheet and with the same sign in both. The fifth saddle also has coefficient $\pm1$ in both. The contour $\mathcal C_0$ of $\Psi_{NB}$ has coefficients of modulus 1 at $N_+$ and $\bar N_+$, and 0 at $N_-$, at $\bar N_-$ and at the fifth saddle. At $N_\pm$, with $\zeta=x+iy$,
$$\mathrm{Re}\,\kappa F=\pi K\,\frac{(1-|\zeta|^2)(3x^2+y^2)}{1+3|\zeta|^2}>0 . \tag{2b}$$
At the fifth saddle $\mathrm{Re}\,\kappa F<0$ for $|u|\ge2$, so it is exponentially smaller than $N_\pm$ there. (Numerically: it is heavier than $N_+$ only for $|u|<1.64$ and $b<1.11\,b_c$, and $\mathrm{Re}\,\kappa F>0$ only for $|u|<1.78$ and $b<1.18\,b_c$.) For large $|u|$ its weight is $\mathrm{Re}\,\kappa F\simeq-\frac{27Kb^4|u|^3}{256\pi^3}$. (This saddle is known: arXiv:2408.02652 finds the same action.)

(d) *Spheres with $R_2<\frac2{\sqrt3}L$, longer circles.* For $R_2<L$ let $b_1(R_2)$ be the supremum of the $b$ for which a real static black hole with $0<r_+<R_2$ fits the boundary. For $R_2\ge L$ there is none, and $b_1:=0$. One has $b_1=2\pi$ at $R_2=1/\sqrt\Lambda$ and $b_1<2\pi$ elsewhere, and $b_1<b_c$ for $R_2\ge0.66\,L=1.14/\sqrt\Lambda$. Let $0<|u|<\frac43$, $|u|\ne\frac13$ and $b>b_1$. Then exactly two roots of (2a) are not real. They have $\mathrm{Re}\,\zeta>0$, and as a pair they continue $N_+$ and $\bar N_+$ from (c). The other three are real, one with $r_+>R_2$ and two negative ones in place of $N_-$ and $\bar N_-$. $\mathcal C_0$ has coefficients of modulus 1 at $N_+$ and $\bar N_+$, and 0 at the three real saddles. (2b) holds, with $|\zeta_+|<1$. At $|u|=\frac43$ the two negative roots have moved to $n=\infty$, and the rest stays true.

(e) *All sizes.* For $|u|>\frac43$ the coefficients of $\mathcal C_0$ in (c) hold for every $b>0$, not only for $b\ge b_c$: modulus 1 at $N_+$ and $\bar N_+$, and 0 at $N_-$, $\bar N_-$ and the fifth saddle. Here $|\zeta_+|^2<\frac13<|\zeta_-|^2$. Now let $R_2<L$ and $0<b<b_1$. Then all five saddles are real. Let $M$ be the one with the smallest positive $r_+$, the smaller of the two static black holes in the box (the only one for $|u|=\frac13$). For every $\kappa>0$, $\Psi_{NB}$ is the integral over a closed curve around $n=0$ on which $\kappa F$ is real and has its only maximum at $M$. So $M$ has a coefficient of modulus 1, and nothing else contributes, although the larger static black hole has the larger weight. (The curve consists of the steepest-descent curves of $M$. They end at a saddle $X$ with $r_+<0$ and a smaller $\kappa F$. So every $\kappa>0$ lies on a Stokes line. If the phase of $\kappa$ is turned a little, $X$ enters with coefficient $\pm1$, with opposite signs for the two directions. Its weight is exponentially smaller than that of $M$.) For $b=b_1$ there is the same curve, with the merged saddle as its only maximum. In the same sense $N_+$ and $\bar N_+$ are the only contributions for $|u|=\frac13$, $b>2\pi$, where they have $r_+=R_2$ and the weight $|e^{\kappa F}|^2=e^{\frac23S_{dS}}$ of the Nariai geometry.

(f) *One path, every $b$.* Let $|u|>\frac43$. There is exactly one $b_*(|u|)>0$ at which $\mathrm{Im}\,\kappa F$ is the same at $N_+$ and $N_-$. It is smaller than $b_c$, and for $|u|\to\infty$
$$b_*(|u|)=b_c\sqrt{1-1/|u|}\left(1+\tfrac29|u|^{-3/2}+O(|u|^{-5/2})\right). \tag{3}$$
For $b>b_*$ the coefficients of $\mathcal C_L$ and $\mathcal C_R$ are those of (c). For $b<b_*$ they are $\mathcal C_L:\{N_-\}$, $\mathcal C_R:\{N_+,\bar N_+,\bar N_-\}$, each with modulus 1. The fifth saddle has coefficient $\pm1$ in both cycles. So along one path DHL's real cycle contains $N_-$ and $\bar N_-$ with coefficient ½ for every $b\ne b_*$, and $N_+,\bar N_+$ with $1,0$ for $b>b_*$ and with ½, ½ for $b<b_*$. (This is for $l\to iL$. For $l\to-iL$ exchange $\mathcal C_L$ with $\mathcal C_R$ and each saddle with its time reverse. In the difference of the two paths $N_\pm$ and $\bar N_\pm$ then get the coefficients of (e) on both sides of $b_*$.)

(g) *Weight, and one path for small spheres.* For all $R_1,R_2>0$ the black hole in $\Psi_{NB}$ obeys
$$\mathrm{Re}\,\kappa F\le\frac{\pi K}3,\qquad\text{that is}\qquad\left|e^{\kappa F}\right|^2\le e^{\frac23S_{dS}} . \tag{2m}$$
The right side is the weight of the Nariai geometry. Equality holds only for $R_2=1/\sqrt\Lambda$, $b\ge2\pi$. Now let $|u|<\frac43$, $|u|\ne\frac13$ and $b\ne b_1$. Along $l\to iL$, DHL's real cycle (with $\mu=1$) contains the real saddle $Y$ with $r_+<-\frac L{\sqrt3}$, with coefficient ½, and $\kappa F(Y)>\frac{\pi K}3$. So along one path the black hole of $\Psi_{NB}$ is never the dominant term for these spheres. The other coefficients are:
- *$b>b_1$, $R_2>1/\sqrt\Lambda$.* $N_+$ has 1 and $\bar N_+$ has 0. The fifth saddle has $\pm1$, and the saddle $X$ with $-\frac L{\sqrt3}<r_+<0$ has ½ or $\frac32$.
- *$b>b_1$, $R_2<1/\sqrt\Lambda$.* $N_+$ and $\bar N_+$ have ½ each, the fifth saddle $\pm\frac12$, and $X$ has 0. (In both cases every $\kappa>0$ lies on a Stokes line between $Y$ and a lighter saddle, $X$ in the first and the fifth in the second. The two values for $X$, and the two signs of the fifth in the second case, belong to the two sides.)

*[Omitted from this document: the case $R_2<L$, $b<b_1$ of Theorem 3(g) (not part of this submission).]*


*Summary.* For all $R_1,R_2>0$, $\Psi_{NB}$ contains exactly one black hole, and its time reverse if it is complex. It is $N_+$ for $b>b_1$ and $M$ for $b<b_1$, with a coefficient of modulus 1, and for $b=b_1$ the saddle in which these merge. The real part of its exponent is positive. By Theorem 1(b) the same is true of the discontinuity of the AdS integral, with the measure of arXiv:2112.00919 or the Gaussian one at every size, and with $\mu=1$ for $R_2>\frac2{\sqrt3}L$. (Near $R_2=1/\sqrt\Lambda$, and for small circles with $R_2<L$, these are the saddles that arXiv:2112.00919 finds. For $R_2\to\infty$ and $b<b_c$, $N_+$ is the continuation of the small AdS black hole and $N_-$ that of the large one.)


*[Omitted from this document: the heading and parts (a), (b) of Theorem 4 (canonical cycle at an infinite boundary in $D=q+2$ dimensions and its Airy form; not part of this submission). The statement continues with part (c).]*

(c) *Finite boundary.* Let $|u|>\frac43$ and $b,\kappa>0$. The energy form $Z_E$ and the lapse form $Z_n$ of Section 1 continue analytically along the path. At $u=-|u|$:
- $Z_E$ is the integral over the same black holes, $0\le r_+\le R_2$, with $v=-i\sigma$ on the first half of the arc and $v=+i\sigma$ on the second, $\sigma=\sqrt{|f(R_2)|}$. It is a constant times the real integral
$$\Psi_E=\int_0^{R_2}dr_+\left(-\frac{d\sigma}{dr_+}\right)e^{\pi r_+^2/(G\hbar)}\cos\frac{R_1R_2\,\sigma}{G\hbar} . \tag{4c}$$
- $Z_n$ is the integral from $n_s=1/\sqrt{|u|}$ to $0_-$, passing $n_p$ on the side $\mathrm{Re}\,n>0$.

For every $b\ge b_c$ the coefficients are

| | $N_+$ | $N_-$ | $\bar N_-$ | $\bar N_+$ | fifth saddle | end point $r_+=0$ |
|---|---|---|---|---|---|---|
| $Z_E$ | 1 | 0 | 0 | 1 | $\pm1$ | on each branch, $\kappa F=\mp i\Theta$ |
| $Z_n$ | 1 | 0 | 0 | 0 | $\pm1$ | once, $\kappa F=-iKb\sqrt{\lvert u\rvert}\left(\lvert u\rvert-\frac12\right)$ |

$N_\pm$, $\bar N_\pm$ and the fifth saddle are those of Theorem 3(c). By (2b) $N_+$ is exponentially larger than the end points, where $\mathrm{Re}\,\kappa F=0$. For $|u|\to\infty$ both forms reproduce (b) [not included]. $Z_n$ with $\mu=1$, divided by $-|u|^{-1}e^{-i\Theta}$, tends to $\int_{\mathcal C_+}d\zeta\,e^{KE_2}$ with a relative error $O(|u|^{-1/2})$. For the energy form take the integral over the path $P$ of the proof: the first half of the arc, continued past $\xi=1$ to a point $\xi_1>1$. (This removes the end point $r_+=R_2$, which cancels between the two halves.) With measure $d\xi$, divided by $|u|^{-1/2}e^{-i\Theta}$, it has the same limit with a relative error $O(|u|^{-1})$.


*[Omitted from this document: Theorem 4(d), the remarks after Theorem 4, Theorems 4A and 4B with their remarks (not part of this submission).]*

**Proposition 5 ($S^3$).** For $X=\left(\frac{18\pi^2}{\hbar\Lambda}\right)^{2/3}\left(1-\frac\Lambda3q_1\right)$, the AdS function $\mathrm{Bi}[(\frac{18\pi^2}{-\hbar\Lambda})^{2/3}(1-\frac\Lambda3q_1)]$ of arXiv:2105.12075 continues along $l\to\pm iL$ to $\frac12e^{\mp i\pi/6}[3\mathrm{Ai}(X)\pm i\mathrm{Bi}(X)]$. The lapse integral of that paper is, up to a constant, $Z_{AdS}=(-\Lambda)^{-2/3}e^{12\pi^2/(\hbar\Lambda)}\,\mathrm{Bi}[\dots]$, which is positive for $\Lambda<0$. It obeys
$$2\,\mathrm{Im}\,Z_{AdS}(\Lambda+i0)=3\,\Lambda^{-2/3}e^{12\pi^2/(\hbar\Lambda)}\,\mathrm{Ai}(X),\qquad 2\,\mathrm{Re}\,Z_{AdS}(\Lambda+i0)=-\Lambda^{-2/3}e^{12\pi^2/(\hbar\Lambda)}\,\mathrm{Bi}(X) . \tag{4e}$$
So the rule of Theorem 1(b) gives the Hartle–Hawking function $\mathrm{Ai}$ for $S^3$ as well.


*[Omitted from this document: Parts B, C, D and the side results of Section 2 (Theorems 6-8, Corollary 9, results 10-14; not part of this submission).]*

## 3. Proofs

### 3.1 Theorems 1–4, Proposition 5 and Theorem 6

**Theorem 1(a).** On the path $\arg n_p=\frac\pi2+\varphi$, and $\arg(3u+4)=-\psi(\varphi)$ with $\psi$ continuous, $\psi(0)=0$, $\psi(\pi)=\pi$ since $3|u|>4$. The end valley is centred at $\frac\pi2+\psi$. The valley at $0_-$ does not move. In polar coordinates take $\mathcal C_L(\varphi)$: angle $\frac{3\pi}2$ for small $|n|$, $\frac\pi2+\varphi+g$ at $|n|=|n_p|$, $\frac\pi2+\psi$ for large $|n|$, with $0<g<\pi$. Take $\mathcal C_R(\varphi)$: angles $-\frac\pi2$, $\frac\pi2+\varphi-g$, $\frac\pi2+\psi$. These avoid $n_p$ and end in valleys for all $\varphi$, vary continuously, and at $\varphi=0$ are DHL's contours. (Only the angle at $|n|=|n_p|$ matters: any value strictly between two neighbouring images of $\arg n_p$ mod $2\pi$ gives the same class.) The integrals converge locally uniformly in $u$, so they are the continuation. At $\varphi=\pi$ the angles of $\mathcal C_L$ are $\frac{3\pi}2,\frac{3\pi}2+g,\frac{3\pi}2$: no winding, and $n_p$ is passed on the side $\mathrm{Re}\,n>0$. Those of $\mathcal C_R$ are $-\frac\pi2,\frac{3\pi}2-g,\frac{3\pi}2$: one counter-clockwise turn, and $n_p$ is passed on the side $\mathrm{Re}\,n<0$. ∎

**Theorem 1(b).** *$\mathcal C_L$ and $\mathcal C_R$.* The map $n\to-\bar n$ fixes $0_\pm$ and $+i\infty$ and exchanges the AdS contours $\mathcal C_L$ and $\mathcal C_R$. Since $F(-\bar n,\bar u)=\overline{F(n,u)}$, it also exchanges the two paths. So the end forms on the path $l\to-iL$ are the mirror images of those in (a), with $\mathcal C_L$ and $\mathcal C_R$ exchanged:

| | end form for $l\to iL$ | end form for $l\to-iL$ |
|---|---|---|
| $\mathcal C_L$ | $0_-\to-i\infty$, $n_p$ passed at $\mathrm{Re}\,n>0$ | one clockwise turn around $0$, then as on the left |
| $\mathcal C_R$ | one counter-clockwise turn around $0$, then as on the right | $0_-\to-i\infty$, $n_p$ passed at $\mathrm{Re}\,n<0$ |

The turns run inside $|n|<|n_p|$. In both rows the difference of the two columns is one counter-clockwise turn around $n=0$, which is $\mathcal C_0$. (It starts and ends at $0_-$, where the integrand vanishes.) For $\mu=1$ the integrand is a single-valued function of $u$, so it is the same at the end of both paths, and (1b) follows with $w=1$. For another measure this has to hold near $n=0$ only. From there $\mu$ is continued along the contour, and it returns to its value after a turn around $n=0$. (For the Gaussian measure and that of arXiv:2112.00919 it holds because $1-n/n_p$ is analytic in $u$ and equal to 1 at $n=0$.)

*All contours $\Gamma$.* There are three valleys at which $\Gamma$ may end, $0_-$, $0_+$ and $+i\infty$, and two singular points, $0$ and $n_p$. So $\Gamma$ is a combination of $\mathcal C_R$, of the contour $\mathcal D$ from $0_-$ through $\mathrm{Re}\,n>0$ to $0_+$ inside $|n|<|n_p|$, and of closed curves $\mathcal C_0$ and $\mathcal C_p$ around $0$ and $n_p$. The weight of $\mathcal C_R$ is $w$. $\mathcal D$ and $\mathcal C_0$ are not deformed at all, because the valleys $0_\pm$ do not depend on $u$ and $|n_p|$ is constant. $\mathcal C_p$ moves with $n_p$ and is the same curve at the end of both paths. So only $\mathcal C_R$ has a discontinuity.

*$|u|<\frac43$.* Now $\psi(\pi)=0$, and the end valley comes back to $+i\infty$. For $l\to iL$ the angles of $\mathcal C_R$ are $-\frac\pi2,\frac{3\pi}2-g,\frac\pi2$; for $l\to-iL$, by the mirror map, $-\frac\pi2,-\frac\pi2-g,\frac\pi2$. The first contour makes one more counter-clockwise turn inside $|n|<|n_p|$ and one more clockwise turn outside. The difference is $\mathcal C_0-(\mathcal C_0+\mathcal C_p)=-\mathcal C_p$.

*Every size.* Let $\mu$ be one of the two measures. It is fixed by its values near $n=0$, which are analytic in $u$, and it changes its sign on a turn around $n_p$. In AdS, $\mathcal C_R$ and $\mathcal C_L$ run to infinity on the two sides of the half line above $n_p$, and there $\mu$ has opposite values on them. So beyond $n_p$ their contributions to $\mathcal C_L+\mathcal C_R$ cancel. What remains is a loop: from $0_-$ once counter-clockwise around both $n=0$ and $n_p$ and back to $0_-$, with $\mu$ continued along it. The real cycle is half of this loop. It does not reach infinity, so the valley there does not matter. Take as the loop a leg from $0_-$ to the circle $|n|=2|n_p|$, the circle counter-clockwise, and the same leg back. Call it $\ell_+$ if the leg lies at $\arg n=-\frac\pi2+\delta$ outside a neighbourhood of $0$, and $\ell_-$ if it lies at $-\frac\pi2-\delta$. In AdS both represent the real cycle. For $l\to iL$, $n_p$ turns through $\mathrm{Re}\,n<0$ to the negative imaginary axis and never meets $\ell_+$. For $l\to-iL$ it turns through $\mathrm{Re}\,n>0$ and never meets $\ell_-$. So the two continuations are the integrals over half of the fixed loops $\ell_+$ and $\ell_-$. After the circle $\mu$ has the opposite sign, so the way back along the leg contributes the same as the way out. Half of a loop therefore gives the whole leg and half of the circle. At the end the legs of $\ell_+$ and $\ell_-$ pass $n_p$ on different sides, so $\mu$ has opposite values on the two circles. In the difference the two halves add up to one circle, except on the short arc between the legs, where they cancel. What remains is one closed curve with $\mu$ continuous on it: out along the leg of $\ell_+$, around the circle, back along the leg of $\ell_-$. The point $n_p$ lies between the two legs. So the curve surrounds $n=0$ once counter-clockwise and does not surround $n_p$; it is $\mathcal C_0$. This proves (1e). For complex $u\neq0$ off the negative axis the loop can be chosen to avoid $n_p$, and it depends on nothing else. So $Z$ is analytic there, and (1e) holds on the whole negative $u$ axis, also at $u=-\frac43$. The rest follows, because $\Psi_{NB}$ is entire in $u$: $F$ and $\mu$ are analytic in $u$ on a small circle around $n=0$. ∎

**Theorem 1(c).** *$\Psi_{NB}$ and $\Psi_p$.* Take for $\mathcal C_0$ a circle of radius $r$. $F$ is analytic in $u$ on it as long as $|n_p|=\frac{2\pi}{|u|b}>r$, and $r$ can be as small as one likes. So $\Psi_{NB}$ is an entire function of $u$. For $\mathcal C_p$ take the circle $|n-n_p|=\frac12|n_p|$. It moves with $n_p$, and $F$ is single-valued in $u$. So $\Psi_p$ is single-valued and analytic for $u\neq0$. Put $n=n_p(1+t)$. Then, exactly,
$$F=\frac{2\pi}t-4\pi-\frac{8\pi}u-\left(6\pi+\frac{8\pi}u\right)t-\frac{ub^2(1+3t)}{\pi\,t(1+t)}+\frac{u^2b^4}{8\pi^3\,t(1+t)^2} .$$
For $u\to0^-$ put $A=\frac{8\pi\kappa}{|u|}-6\pi\kappa$, $B=2\pi\kappa$, and integrate over $|t|=\sqrt{B/A}$. There the last two terms are $O(\sqrt{|u|})$. With $\oint dt\,e^{At+B/t}=2\pi i\sqrt{B/A}\,I_1(2\sqrt{AB})$ and Laplace's method (the maximum is at $t=\sqrt{B/A}$)
$$\Psi_p\simeq\frac{4\pi^2}{|u|b}\sqrt{\frac BA}\;I_1(2\sqrt{AB})\;e^{8\pi\kappa/|u|-4\pi\kappa},\qquad\frac{8\pi\kappa}{|u|}=S_{dS},\qquad 2\sqrt{AB}=O(\sqrt{S_{dS}}) .$$
This grows faster than any power of $1/|u|$, so the singularity is essential.

*Closed paths.* By the proof of (b), $\Gamma$ is $w\,\mathcal C_R$ plus multiples of $\mathcal D$, $\mathcal C_0$ and $\mathcal C_p$. The integrals over the last three are single-valued ($\mathcal D$ by the argument for $\mathcal C_0$), so only $\mathcal C_R$ changes. Every closed path in the $u$ plane without $0$ and $-\frac43$ is a product of two loops and their inverses, both run through with $\varphi:0\to2\pi$ and joined to the starting point along the positive axis: a circle with $|u|>\frac43$ and one with $|u|<\frac43$. The curves of (a) give the continuation along them.
- $|u|>\frac43$: $\psi$ increases by $2\pi$. The angles of $\mathcal C_R$ at $|n|\ge|n_p|$ increase by $2\pi$, and the one near $0$ stays. That is one more counter-clockwise turn inside $|n|<|n_p|$ and adds $\mathcal C_0$.
- $|u|<\frac43$: $\psi$ returns to its value. Only the angle at $|n|=|n_p|$ increases by $2\pi$. That is one more counter-clockwise turn inside $|n|<|n_p|$ and one more clockwise turn outside. The change is $\mathcal C_0-(\mathcal C_0+\mathcal C_p)=-\mathcal C_p$.

$\Psi_{NB}$ and $\Psi_p$ do not change on any closed path, so the changes add up. A path with the numbers $m_0,m_1$ contains the first loop $m_1$ times and the second $m_0-m_1$ times. This is (1c). Since $-\Lambda=3u/R_2^2$ and $4-\Lambda R_2^2=4+3u$, the path changes $\log(-\Lambda)$ by $-2\pi im_0$ and $\log(4-\Lambda R_2^2)$ by $-2\pi im_1$. So $Z_{AdS}=iZ$ minus the first term of (1d) does not change. (Across the positive axis (1d) has the discontinuity $i\Psi_{NB}$ for $\Lambda R_2^2>4$ and $-i\Psi_p$ for $\Lambda R_2^2<4$, in agreement with (b).)

*Combinations.* A closed path added to all $\gamma_i$ changes $\sum_ia_iZ_\Gamma(\gamma_i)$ by $\sum_ia_i$ times (1c). $\Psi_{NB}\not\equiv0$, so this vanishes for all $m_0,m_1$ only if $\sum_ia_i=0$. Then the sum is $\sum_ia_i[Z_\Gamma(\gamma_i)-Z_\Gamma(\gamma_1)]$, which by (1c) is a combination of $\Psi_{NB}$ and $\Psi_p$. The first is regular at $\Lambda=0$ and the second is not.

*$S^3$.* One turn maps $f_0=\Lambda^{-2/3}\mathrm{Ai}(X)$ to $f_1=\omega\Lambda^{-2/3}\mathrm{Ai}(\omega X)$, $\omega=e^{2\pi i/3}$, then to $f_2$ with $\omega^2$, and back. Since $f_0+f_1+f_2=0$ (DLMF 9.2.12), no combination other than 0 is invariant. For $\Lambda\to0^+$ at fixed $q_1$, $X\to+\infty$ and $\frac23X^{3/2}=\frac{12\pi^2}{\hbar\Lambda}+O(1)$. So $e^{12\pi^2/(\hbar\Lambda)}\mathrm{Ai}(X)$ grows at most like a power of $1/\Lambda$, and every other solution of the Airy equation gives $e^{24\pi^2/(\hbar\Lambda)}$, which is $e^{S_{dS}}$ in the units of arXiv:2105.12075. ∎


*[Omitted from this document: the proof of Theorem 1(d) and the remark on a dispersion relation after it (not part of this submission).]*

**Theorem 2.** Put $\epsilon=|u|^{-1/2}$, $n=\epsilon\nu$, $a=2\pi\epsilon/b$. Then exactly
$$\kappa F=-\frac{iKb}{8\epsilon^3}R(\nu,\epsilon),\quad R=\frac{P(\nu)}{\nu^2(\nu+ia)},\quad P=(3-4\epsilon^2)\nu^4+4ia(1-\epsilon^2)\nu^3+6\nu^2+4ia\nu-1,$$
so $\mathrm{Re}\,\kappa F=\frac{Kb}{8\epsilon^3}\mathrm{Im}\,R$. For $\epsilon\to0$, $R_0=3\nu+6/\nu-1/\nu^3$ and $R_0'=3(1-\nu^{-2})^2$: there are two degenerate points, $\nu=1$ (expanding) and $\nu=-1$ (contracting).

*Contour.* All identities here are exact (`check_proof_steps.py`).

1. $\nu=-iy$, $0<y\le\frac{2a}3$, then the branch with $\mathrm{Re}\,\nu>0$ of $\nu^2(\nu+ia)=-i\tau$, $\tau\ge\frac{4a^3}{27}$, up to $|\nu|=r_0=\frac14$. On both pieces $\kappa F=\frac{Kb}{8\epsilon^3\tau}P$ with $0<\tau\le2r_0^3$, and $\mathrm{Re}\,P\le-\frac12$ for small $\epsilon$. Hence $\mathrm{Re}\,\kappa F\le-Kb/(32r_0^3\epsilon^3)$. This piece leaves the axis above $n_p$ (at $\nu=-ia$) and passes it on the side $\mathrm{Re}\,\nu>0$.
2. The ray $\arg\nu=-\frac\pi6$ from $|\nu|=r_0$ to $1/\sqrt3$. There $\mathrm{Im}\,R_0=-(\frac32r^4-3r^2+1)/r^3<0$, because the bracket is at least $\frac16$ for $r^2\le\frac13$. An arc of length $O(\epsilon)$ at $|\nu|=r_0$ joins it to step 1.
3. The segment $\nu=1-\frac t2(\sqrt3+i)$, $t$ from $1/\sqrt3$ to 0. With $s=\sqrt3t\in[0,1]$, $|\nu|^6\mathrm{Im}\,R_0=-t^3p(s)$, $p=\frac{s^4}6-\frac{3s^3}2+5s^2-\frac{15s}2+4$. Here $p''=(2s-5)(s-2)>0$ and $p'(1)=-\frac43$, so $p$ decreases and $p\ge p(1)=\frac16$.
4. For $\mathcal C_L$: the ray $\nu=1+\frac t2(\sqrt3-i)$, $t\ge0$. $|\nu|^6\mathrm{Im}\,R_0$ is $-t^3$ times a polynomial with positive coefficients.
5. For $\mathcal C_R$: the upper unit semicircle $\nu=e^{i\theta}$, $\theta:0\to\pi$, where $\mathrm{Im}\,R_0=-4\sin^3\theta$. Then the mirror image of the ray in step 4.

By Theorem 1 these are the continued classes. The semicircle over $n=0$ supplies the turn for $\mathcal C_R$, and both contours cross $|n|=|n_p|$ at an angle just above $-\frac\pi2$, in the interval that Theorem 1 requires.

*Estimates.* Off fixed $\delta$-neighbourhoods of $\nu=\pm1$, steps 2–5 give $\mathrm{Im}\,R_0\le-c(1+|\nu|)$, and $|R-R_0|\le C\epsilon(1+|\nu|)$ for $|\nu|\ge r_0$. Together with step 1 these parts contribute $O(\epsilon^{-3/2}e^{-c/\epsilon^3})$.

Near $\nu=1$ put $\nu=1-\epsilon\zeta$. The Taylor expansion of $R-8\sqrt{1-\epsilon^2}$ in $\epsilon$ at fixed $\zeta$ starts at order $\epsilon^3$, so
$$\kappa F=-i\Theta+KE_2(\zeta)+\varrho,\qquad|\varrho|\le C\epsilon(1+|\zeta|)^4\quad\text{for }\epsilon(1+|\zeta|)\le\delta .$$
The bound follows from analyticity of $R$ at $(\nu,\epsilon)=(1,0)$. On the three directions used, $\arg\zeta=\frac\pi6,\frac{5\pi}6,-\frac\pi2$, one has $\mathrm{Re}\,\frac{iKb}2\zeta^3=-\frac{Kb}2|\zeta|^3$. (The semicircle is tangent to the last one, with relative deviation $O(\delta)$.) For small $\delta$ the integrand is therefore bounded by $\exp\{-\frac{Kb}4|\zeta|^3+C(1+|\zeta|^2)\}$, and dominated convergence applies with $dn=-\epsilon^2d\zeta$.

*Integrals.* With $\zeta=i\rho$ and $\rho=\frac{2\pi}{3b}+\left(\frac2{3Kb}\right)^{1/3}t$, $\int d\rho\,e^{-KW}=M\int dt\,e^{t^3/3-Zt}$. DLMF 9.5.4 and 9.5.5 give
$$\int_{-i\infty}^{e^{i\pi/6}\infty}d\zeta\,e^{KE_2}=i\pi M(\mathrm{Bi}-i\mathrm{Ai}),\qquad\int_{e^{i\pi/6}\infty}^{e^{5i\pi/6}\infty}d\zeta\,e^{KE_2}=-2\pi M\,\mathrm{Ai}. \tag{4}$$
$\mathcal C_L$ runs through $\nu=1$ from $\zeta=e^{i\pi/6}\infty$ to $e^{5i\pi/6}\infty$. $\mathcal C_R$ runs from $e^{i\pi/6}\infty$ to $-i\infty$ and then through $\nu=-1$. That last piece follows from $F(-\bar n)=\overline{F(n)}$ and the conjugate of (4). For the second measure, $\nu^{-1}(\nu+ia)^{-1/2}\to1$ at $\nu=1$ and $\to(-1)(e^{i\pi})^{-1/2}=i$ at $\nu=-1$. By (1b) and (2f), $\Psi_{NB}=Z_{\mathcal C_L}+\overline{Z_{\mathcal C_R}}$, both at $l\to iL$, which gives (2h). For $Z>0$ large, $\pi\mathrm{Bi}(Z)\simeq\sqrt\pi Z^{-1/4}e^{\frac23Z^{3/2}}$ is the Gaussian integral over the maximum of $t^3/3-Zt$ at $t=-\sqrt Z$, that is $\zeta=i\,\frac{2\pi-\sqrt{4\pi^2-3b^2}}{3b}$. ∎

**Theorem 3(a).** *AdS side.* For $b<b_c$ the large black hole is a maximum of $W$ on the real axis. Its ascent curve crosses that axis and ends in the hills at $\arg\rho=\pm\frac\pi3$, so it separates $V_0$ from $V_\pm$ and from $\rho=0$. Coefficient 1 therefore means total weight 1 entering $V_0$.

*Continuation.* $k\to Ke^{i\varphi}$ rotates valleys by $-\varphi/3$. In the $\zeta$ plane at $\varphi=\pi$: $V_0\to e^{i\pi/6}\infty$, $V_+\to e^{5i\pi/6}\infty$, $V_-\to-i\infty$, and $\rho=0$ stays.

*dS side.* $E_2(-\bar\zeta)=\overline{E_2(\zeta)}$, so $E_2$ is real on the imaginary axis. The saddles are $\zeta_\pm=\pm s+\frac{2\pi i}{3b}$, $s=\frac{\sqrt{3b^2-4\pi^2}}{3b}>0$. For a cubic with leading coefficient $\frac{ib}2$, $E_2(\zeta_+)-E_2(\zeta_-)=-\frac{ib}4(2s)^3$, so $\mathrm{Im}\,E_2(\zeta_\pm)=\mp bs^3\ne0$. Ascent and descent curves keep $\mathrm{Im}\,E_2$, so those of $\zeta_\pm$ never cross the imaginary axis, never meet each other, and never reach $\zeta=0$: there is no Stokes line. The ascent curve of $\zeta_+$ stays in $\mathrm{Re}\,\zeta>0$ and its two ends lie in different hills. The only hills that meet this half plane are centred at $\arg\zeta=\frac\pi2$ and $-\frac\pi6$. So it separates the valley $e^{i\pi/6}\infty$ from the imaginary axis, hence from $\zeta=0$ and from the other two valleys. A contour that ends at $e^{i\pi/6}\infty$ and starts at $0$, $-i\infty$ or $e^{5i\pi/6}\infty$ crosses it algebraically once: $n(N_+)=\alpha_++\alpha_-+\alpha_0=1$. By reflection, the ascent curve of $\zeta_-$ is crossed only by the contour from $e^{5i\pi/6}\infty$: $n(N_-)=\alpha_+$.

*Reality.* Complex conjugation exchanges $V_\pm$, so a real $Z_{AdS}$ has $\alpha_-=\bar\alpha_+$ and $\alpha_0$ real. ∎


*[Omitted from this document: the proof of Theorem 3(b) (not part of this submission).]*

**Theorem 3(c), large $|u|$.** First let $b>b_c$ be fixed and $|u|$ larger than some $U(b)$. Saddles and flows depend only on $F$, so set $K=1$. Let $e_0=\mathrm{Re}\,E_2(\zeta_\pm)$. By the estimates above there is a radius $Y$, independent of $\epsilon$, such that on the contour outside $|\zeta|<Y$ (around $\nu=1$ or $\nu=-1$) $\mathrm{Re}\,\kappa F<e_0-1$. An ascent curve from one of the four saddles has $\mathrm{Re}\,\kappa F\ge e_0-o(1)$, so it can meet the contour only inside these discs. There $\kappa F\pm i\Theta\to E_2$ (or its conjugate) uniformly with derivatives. Let $m_0$ bound $\mathrm{Re}\,\kappa F$ on the contour. After a finite flow time $T$ both ends of each limiting ascent curve have $\mathrm{Re}\,E_2>m_0+1$. By continuous dependence the true curve is close to the limiting one up to time $T$ and has $\mathrm{Re}\,\kappa F>m_0+\frac12$ afterwards, so it does not meet the contour again. The intersection numbers are those of part (a), applied to the $\zeta$-paths listed in the proof of Theorem 2. The two contours coincide until after $N_+$, so $N_+$ is reached on the same sheet and with the same orientation in both.

*The contour $\mathcal C_0$.* By Theorem 1(b) it is the difference of the end forms of $\mathcal C_R$ on the two paths, and also that of $\mathcal C_L$. The mirror map exchanges $N_\pm$ with $\bar N_\pm$. So the end forms contain
$$\mathcal C_L:\ \{N_+,N_-\},\ \{\bar N_+,N_-\};\qquad\mathcal C_R:\ \{N_+,\bar N_-\},\ \{\bar N_+,\bar N_-\}\qquad\text{for }l\to iL,\ l\to-iL .$$
From $\mathcal C_R$, $\mathcal C_0$ has coefficient 0 at $N_-$; from $\mathcal C_L$ it has 0 at $\bar N_-$. At $N_+$ and $\bar N_+$ only one of the two end forms contributes, with modulus 1.

*Fifth saddle.* It lies at $\nu\simeq-\frac{2ia}3$ on the imaginary axis, where $F$ is real. Its ascent curve is mirror symmetric with $\mathrm{Im}\,F=0$. Follow the right half. For $|\nu|\sim a$, $w=\nu/a$, it is $w^2(w+i)\in-i\mathbb R_+$ and leaves along $\arg w=-\frac\pi6$. For $|\nu|\gg a$ it is the curve $\mathrm{Re}\,R_0=0$, i.e. $3r^4+6r^2=1-4\sin^2\theta$, which turns back at $r\simeq0.393$ and returns along $\theta=+\frac\pi6$. Then it is $w^2(w+i)\in i\mathbb R_+$, which ends at $w=0$ along the positive real direction, a hill. Together with its mirror image and the point 0 it forms a closed curve. The curve reaches 0 along the real directions and passes below it at $-\frac{2ia}3$, so $0_-$ is inside and $-i\infty$ outside. Any contour between them crosses it algebraically once. For $\mathcal C_0$ the number is 0, for every $|u|>\frac43$: the mirror map reverses the orientation of the plane, of $\mathcal C_0$ and of the ascent curve, which crosses the axis transversely. So the intersection number equals minus itself. (The crossing stays transverse because the saddle stays simple and $\kappa F$ is real on the axis.)

**Theorem 3(c), all $|u|>\frac43$ and $b\ge b_c$.** Put $\epsilon=|u|^{-1/2}$, $w=\sqrt{1-\epsilon^2}$, $p=2\pi/b$, $Q=p^2\epsilon^3$, $\zeta=x+iy$, $m=|\zeta|^2$. The region is $0<\epsilon<\frac{\sqrt3}2$, $0<p\le\sqrt3$, so $Q\le3\left(\frac{\sqrt3}2\right)^3<2$. All identities are exact (`check_finite_boundary.py`).

*Saddles.* A smooth saddle has $R_1=\frac{4\pi r_+}{1+3r_+^2/l^2}\sqrt{f(R_2)}$. With $q=i\epsilon\sqrt{f(R_2)}$ and the action of Section 1 this reads
$$q^2=w^2+\epsilon^3(\zeta-\zeta^3),\qquad q=\frac{i(1-3\zeta^2)}{2p\,\zeta},\qquad\kappa F=K\left[\pi\zeta^2-\frac{ib}{\epsilon^3}\,q\right]. \tag{4a}$$
Eliminating $q$ gives (2a). All five zeros of $dF/dn$ satisfy it.

*Position of the roots.* At $\zeta=i\eta$ the left side of (2a) has imaginary part $-4Q\eta^3(1+\eta^2)$, and at $\zeta=0$ it equals 1. For real $\zeta\le1$ it is positive, because $\zeta-\zeta^3\ge-\frac2{3\sqrt3}$ and $1-\epsilon^2-\frac{2\epsilon^3}{3\sqrt3}>0$ for $\epsilon<\frac{\sqrt3}2$. At $\zeta=e^{i\varphi}$, after division by $\zeta^2$, its imaginary part is $8\sin\varphi\,(2\cos\varphi-Q\cos2\varphi)$.
- For $0<\varphi<\frac\pi2$ this is positive, since $\cos2\varphi<\cos\varphi$ and $Q<2$.
- For $\frac\pi2<\varphi<\pi$ put $k=-\cos\varphi$. It vanishes only if $Q(1-2k^2)=2k$, which needs $k<\frac12$. The real part then vanishes only if $p^2w^2=\frac{4(1-k^2)}{1-2k^2}-k^2>3$, but $p^2w^2<3$.

So no root crosses these lines when $(\epsilon,p)$ varies. For $\epsilon\to0$ and $b>b_c$ four roots tend to $\pm s\pm it$ and one goes to $+\infty$. Hence in the whole region $\zeta_+$ lies in the open first quadrant, $\zeta_-$ in the open second quadrant, both have $|\zeta_\pm|<1$, and the fifth root is real and larger than 1. In particular all saddles are simple.

*A threshold between $N_+$ and $N_-$.* By (4a), $\mathrm{Re}\,q=\frac{y(1+3m)}{2pm}$ and $\mathrm{Im}\,q=\frac{x(1-3m)}{2pm}$. Let
$$U=\frac{\mathrm{Im}\,\kappa F}K+\frac{bw}{\epsilon^3}=2\pi xy+\frac b{\epsilon^3}(w-\mathrm{Re}\,q).$$
I claim $U(\zeta_+)<0<U(\zeta_-)$. For $\epsilon\to0$ and $b>b_c$, $U\to\mathrm{Im}\,E_2(\zeta_\pm)=\mp bs^3$. The region is connected, so it suffices that $U\ne0$. Suppose $U=0$, i.e. $w=\mathrm{Re}\,q-p\epsilon^3xy$. Then the real part of the first equation in (4a) becomes
$$x^2\left[\frac{(1-3m)^2}{4p^2m^2}+\frac{\epsilon^3x(1-m)}m+p^2\epsilon^6y^2\right]=0 . \tag{4b}$$
At $\zeta_+$, where $x>0$ and $m<1$, the bracket is positive. This is a contradiction. At $\zeta_-$ let $X=x^2/m$ and $W=1+m-4mX$. The imaginary part of the same equation is $\frac{|x|(9m^2-1)}{2p^2m^2}=\epsilon^3W$. Since $W>1-3m$, this forces $m>\frac13$ and $W>0$. So $Q=\frac{|x|(9m^2-1)}{2m^2W}$, and the two conditions become
$$V:=(3m-1)\left[W^2+X(1-X)(3m+1)^2\right]-2(1-m)(3m+1)XW=0,\qquad p^2w^2=Y:=\frac{(1-X)^3(1+m)^2(3m+1)^2}{4mW^2}.$$
On the other hand $p^2\le3$ gives $\epsilon^3=Q/p^2\ge Q/3$. Hence $Y=p^2(1-\epsilon^2)\le3-3(Q/3)^{2/3}$, i.e. $(3-Y)^3\ge3Q^2$. But
$$3Q^2-(3-Y)^3=\frac G{64m^3W^6},\qquad G=48X(9m^2-1)^2W^4-\left[12mW^2-(1-X)^3(1+m)^2(3m+1)^2\right]^3,$$
and $G>0$ on the curve $V=0$, $\frac13<m<1$. To see this, note that the resultant of $G$ and $V$ with respect to $X$ has no zero in this interval (exact Sturm count). The curve is connected, because $V$ is quadratic in $X$ with the positive leading coefficient $(1-m)(3m^2+12m+1)$, and its discriminant has exactly one zero there. And $G>0$ at the two points with $m=\frac25$. This contradiction proves the claim.

*No Stokes line.* At $\zeta_-$ one has $x<0<y$ and $\mathrm{Re}\,q>0$, so $\mathrm{Im}\,\kappa F<0$. Hence
$$\mathrm{Im}\,\kappa F(N_+)<-\frac{Kbw}{\epsilon^3}<\mathrm{Im}\,\kappa F(N_-)<0 .$$
$\bar N_\pm$ have the opposite values, and the fifth saddle has 0. All five values differ. Ascent curves keep $\mathrm{Im}\,\kappa F$, so none of them connects two saddles, and the intersection numbers are constant in the region. They equal those found for large $|u|$.

*Weights.* The imaginary part of the first equation in (4a) gives $\mathrm{Im}\,q=\frac{\epsilon^3pm(1-3x^2+y^2)}{1+3m}$. Inserting this in $\kappa F$ gives (2b). Suppose $\kappa F=0$ at the real root. Then (4a) and (2a) give $4p^2w^2=(3-\zeta^{-2})(\zeta^2-3)$ and $\frac{\epsilon^3}{w^2}=\frac4{\zeta(\zeta^2-3)}$. With $p^2\le3$ the first equation gives $\zeta^2-3\le\frac92w^2$, and the second then gives $\epsilon^6\left(3+\frac92w^2\right)\ge\frac{64}{81}$. This fails for $\epsilon^2\le\frac12$. Since $\kappa F\to-\infty$ there for $\epsilon\to0$, $\kappa F<0$ for $|u|\ge2$. ∎

**Theorem 3(d).** Put $s=R_2/L$, $B=b^2s^3$ and $q(\zeta)=s-s^3-\zeta+\zeta^3=(\zeta-s)(\zeta^2+s\zeta+s^2-1)$. Then (2a) reads
$$B\left(\tfrac1\zeta-3\zeta\right)^2=16\pi^2q(\zeta),\qquad\text{and at its roots}\qquad\kappa F=K\left[\pi\zeta^2+\tfrac B{4\pi}\left(\tfrac1\zeta-3\zeta\right)\right] . \tag{2i}$$
All identities below are exact (`check_small_saddles.py exact`).

*A saddle with non-real $r_+$ never has a real exponent.* Let $\zeta=x+iy$ be a root with $y\ne0$, $m=|\zeta|^2$, and suppose $\mathrm{Im}\,\kappa F=0$. Then $B=\frac{8\pi^2xm}{1+3m}$. With this $B$ the imaginary part of the first equation in (2i) is $16\pi^2y^3\frac{1+m}m=0$, a contradiction. This holds for all $b$ and $R_2$.

*Real roots.* For real $\zeta$ (2i) is $b^2=G(\zeta)$ with $G=\frac{16\pi^2\zeta^2q}{s^3(1-3\zeta^2)^2}$. ($\zeta^2=\frac13$ is a root only for $|u|=\frac13$ and $|u|=\frac43$.) Since $s-s^3\le\frac2{3\sqrt3}$, one has $q\le(\zeta-\frac1{\sqrt3})^2(\zeta+\frac2{\sqrt3})$ for $\zeta>0$. For $s<1$, $s\ne\frac1{\sqrt3}$, $q$ has two positive zeros, on different sides of $\frac1{\sqrt3}$, and is negative between them. For $s\ge1$ the only positive zero is $s$.
- *Above the largest zero of $q$.* With $Z=\sqrt3\,\zeta>1$ the bound on $q$ gives $(\log G)'\ge\frac{\sqrt3\,(Z^2+3Z+4)}{Z(Z+1)(Z+2)}>0$. So $G$ increases from 0 to $\infty$, and there is one root for every $b$. It has $\zeta>s$.
- *Below the smaller positive zero ($s<1$).* These roots are the real black holes with $r_+<R_2$, so $b_1^2=\sup G$. Let $\mathcal D=s^3(1-3\zeta^2)^2-4\zeta^2q$. If $\mathcal D>0$, then $G<4\pi^2$. For $s=\frac1{\sqrt3}$, $9\sqrt3\,\mathcal D=(1-Z)^3(3+9Z+4Z^2)$. For $s>\frac1{\sqrt3}$ and fixed $\zeta$, $\partial_s\mathcal D=(3s^2-1)(1-2\zeta^2+9\zeta^4)+(1-3\zeta^2)^2>0$. For $s<\frac1{\sqrt3}$ and fixed $t=\zeta/s<1$, $\mathcal D/s^3$ is a convex function of $s^2$ whose derivative at $s^2=\frac13$ is $-2t^2(1-t)^2(1+2t)<0$, so it falls. In all cases $Z<1$ at $s=\frac1{\sqrt3}$. So $\mathcal D>0$, and $b_1<2\pi$ for $s\ne\frac1{\sqrt3}$. (At $s=\frac1{\sqrt3}$, $G$ tends to its supremum $4\pi^2$ for $\zeta\to\frac1{\sqrt3}$.) For $s>\frac1{\sqrt3}$ and $q\ge0$, $\partial_s(q/s^3)=s^{-4}[3(\zeta-\zeta^3)-2s]\le s^{-3}(1-3s^2)<0$. So $b_1$ falls when $s$ grows. It equals $b_c$ at $s=0.652$.
- *Negative roots, $\zeta=-y$.* For $s<\frac2{\sqrt3}$, $q(-\frac1{\sqrt3})=(\frac2{\sqrt3}-s)(s+\frac1{\sqrt3})^2>0$. Where $q>0$, $(\log G)'=\frac2y+\frac{1-3y^2}q+\frac{12y}{1-3y^2}$ (derivative with respect to $y$). For $y<\frac1{\sqrt3}$ this is positive, and $G$ rises from 0 to $\infty$. For $y>\frac1{\sqrt3}$ it is $-\frac{6y^2+2}{y(3y^2-1)}-\frac{3y^2-1}q<0$, and $G$ falls from $\infty$ to 0. So there are exactly two negative roots.

(2a) has five roots. So for $|u|<\frac43$ and $b>b_1$ three are real and simple, and two are not real.

*Position.* No root lies on the imaginary axis, for any $b$ and $R_2$ (proof of (c)), and the leading coefficient of (2a) does not vanish. So the number of roots with $\mathrm{Re}\,\zeta>0$ is always 3, as in (c). The two that are not real are therefore on this side. The region $b>b_1$ is connected with that of (c), where the two roots on the other side are $\zeta_-,\bar\zeta_-$. So as a pair they continue $\zeta_+$ and $\bar\zeta_+$. (At $|u|=\frac13$ the two are equal and real, and in the $n$ plane $N_+$ and $\bar N_+$ change places there.) At $\zeta=e^{i\varphi}$, $c=\cos\varphi>0$, $\sin\varphi\ne0$, (2i) gives $2c^4-5c^2+4=2c(s-s^3)$. The left side is $1+(1-c^2)(3-2c^2)\ge1$, and the right side is at most $\frac4{3\sqrt3}<1$. So $|\zeta_+|$ is never 1, and $|\zeta_+|<1$ as in (c). (2b) uses only the imaginary part of (2a).

*Coefficients.* The saddle with horizon radius $\zeta$ has $n=-i\frac{1-\xi}v$ with $\xi=\frac\zeta s$ and $v=\frac{b(1-3\zeta^2)}{4\pi\xi}$. So the real roots are saddles on the imaginary $n$ axis, and by (2e) the other two do not lie on it. On $n=i\nu$ the function $F$ is real. It behaves like $-\frac{b^2}{2\pi\nu^2}$ at 0 and like $-b(4-3|u|)\nu$ at infinity, and at $n_p=i\nu_p$, $\nu_p<0$, it has a simple pole with $F\to-\infty$ for $\nu\downarrow\nu_p$ and $F\to+\infty$ for $\nu\uparrow\nu_p$. So each of the intervals $\nu>0$ and $\nu_p<\nu<0$ contains a maximum of $F$ and $\nu<\nu_p$ a minimum. These are the three saddles on the axis.
- The ascent curve of the minimum runs along the axis to $n_p$ and to $-i\infty$. It does not meet $\mathcal C_0$.
- The ascent curves of the two maxima cross the axis at a right angle and are mirror symmetric. So their intersection number with $\mathcal C_0$ is 0, as for the fifth saddle in (c). (One of the two runs into the minimum, see the proof of (e). Turn the phase of $\kappa$ a little. It then ends at $n_p$ or $-i\infty$, and the number stays 0.)
- $N_+$ and $\bar N_+$ have $\mathrm{Im}\,\kappa F\ne0$ with opposite signs, and the saddles on the axis have $\mathrm{Im}\,\kappa F=0$. So the ascent curves of $N_+$ and $\bar N_+$ meet no other saddle. $\mathcal C_0$ is a small circle around $n=0$, and each half of an ascent curve ends at $n=0$ or elsewhere. So the coefficient is 0 or $\pm1$, and by the mirror symmetry its modulus is the same for both. If it were 0, all five would vanish, and $\oint_{\mathcal C_0}\frac{dn}n\,e^{\kappa F}$ would be 0 for every $\kappa>0$. But this integral tends to $2\pi i$ for $\kappa\to0$. So the modulus is 1.

At $|u|=\frac43$ the two negative roots coincide and lie at $n=\infty$, where $F$ is finite. The coefficients of the other three saddles are the limits from $|u|<\frac43$: $\mathrm{Im}\,\kappa F$ is not zero at $N_+$ and $\bar N_+$, and it is zero at the fifth saddle and at $n=\infty$. ∎

**Theorem 3(e).** The identities are exact (`check_all_sizes.py exact`).

*Difference of two exponents.* Put $a=\frac{b^2s^3}{16\pi^2}$ and $c=s-s^3$. By (2i) every root obeys $a\left(\frac1\zeta-3\zeta\right)^2=\zeta^3-\zeta+c$, and there $\kappa F=\pi K\left[\zeta^2+4a\left(\frac1\zeta-3\zeta\right)\right]$. Take two different roots $\zeta_1,\zeta_2$, and put $P=\zeta_1\zeta_2$, $S=\zeta_1+\zeta_2$. Eliminating $c$ gives
$$a\,S(1-9P^2)=P^2(1+P-S^2),\qquad\kappa F_1-\kappa F_2=\pi K\,\frac{(\zeta_1-\zeta_2)^3(1+P)}{S(1-3P)}\quad\text{if }S(1-9P^2)\ne0 . \tag{2j}$$
For two conjugate roots $x\pm iy$ with $y>0$ and $m=x^2+y^2$ one has $S=2x\ne0$. $9P^2=1$ would mean $m=\frac13$ and $4x^2=1+m$, so $y=0$. Hence $m$ is never $\frac13$, and
$$\mathrm{Im}\,\kappa F(x+iy)=-2\pi K\,\frac{y^3(1+m)}{x(1-3m)} . \tag{2k}$$

*The roots for $|u|>\frac43$ and every $b>0$.* Here $c<-\frac2{3\sqrt3}$, so $\zeta^3-\zeta+c<0$ for $\zeta<0$, and there is no negative root. As in (d) there is one positive root $\varrho$. No root lies on the imaginary axis, so the numbers of roots on its two sides are 3 and 2 for every $b$, as in (c). The four roots other than $\varrho$ are therefore $\zeta_+=x_1+iy_1$ and $\zeta_-=-x_2+iy_2$ with $x_i,y_i>0$, and their conjugates. Put $m_1=|\zeta_+|^2$ and $m_2=|\zeta_-|^2$. The roots are the zeros of $\zeta^5-9a\zeta^4-\zeta^3+(6a+c)\zeta^2-a$. Their sum, the sum of the products of four, and their product give
$$2x_1-2x_2+\varrho=9a,\qquad m_1m_2=2\varrho\,(x_2m_1-x_1m_2),\qquad m_1m_2\varrho=a . \tag{2l}$$
From here on $P$ and $S$ belong to $\zeta_+$ and $\zeta_-$.
1. $m_1<\frac13<m_2$. Neither is ever $\frac13$. For $b\to0$ two roots tend to 0 and the other three to the zeros $s$ and $\frac12\left(-s\pm i\sqrt{3s^2-4}\right)$ of $\zeta^3-\zeta+c$. So $m_1\to0$ and $m_2\to s^2-1>\frac13$.
2. $x_1<x_2$, by the second equation in (2l) and point 1. The other two equations give $\varrho\,(9m_1m_2-1)=2(x_1-x_2)<0$, so $|P|<\frac13$.
3. $\mathrm{Re}\,P<0$ and $\mathrm{Im}\,P<0$. The first is clear. If $P$ were real, then by (2j) $\frac{1+P}S-S$ would be real, too. But its imaginary part is $-\mathrm{Im}\,S\left(1+\frac{1+P}{|S|^2}\right)<0$. So $\mathrm{Im}\,P$ has a fixed sign. For $b\to0$, where $\zeta_+\simeq i\sqrt{a/|c|}$, it is negative.

*$\kappa F(N_+)-\kappa F(N_-)$ is never a positive number.* Let $\theta=\arg(\zeta_+-\zeta_-)\in(-\frac\pi2,\frac\pi2)$, $\lambda=\arg S\in(0,\pi)$, $p_1=-\arg(1+P)$ and $p_2=\arg(1-3P)$. By points 2 and 3, $p_1$ and $p_2$ lie in $(0,\frac\pi2)$. (2j) applies, because $\mathrm{Im}\,S>0$ and $|P|<\frac13$, and gives the difference the argument $3\theta-\lambda-p_1-p_2$. I show that this number lies strictly between $-2\pi$ and 0. The product $S\,\overline{(\zeta_+-\zeta_-)}$ has the real part $m_1-m_2<0$ and the imaginary part $2(x_1y_2+x_2y_1)>0$. So $\frac\pi2<\lambda-\theta<\pi$.
- *Upper bound.* For $\theta\le0$ it is clear. For $\theta>0$ one has $y_2<y_1<\frac1{\sqrt3}$ and $(y_1-y_2)^2<\left(\frac1{\sqrt3}-y_2\right)^2<\frac13-y_2^2<x_2^2$. So $\theta<\frac\pi4$, and $3\theta<\theta+\frac\pi2<\lambda$.
- *Lower bound.* Put $\theta'=\theta+\frac\pi2$. Then $3\theta-\lambda>2\theta-\pi=2\theta'-2\pi$, and it remains to show $p_1+p_2<2\theta'$. Let $g=-\mathrm{Re}\,P=x_1x_2+y_1y_2$ and $j=-\mathrm{Im}\,P=x_2y_1-x_1y_2$. Since $|P|<\frac13$,
$$\tan(p_1+p_2)=\frac{4j}{1+2g-3|P|^2}<\frac{6j}{1+3g}<\frac{6x_2y_1}{1+3y_1y_2}<\frac{2x_2}{y_2} ,$$
and $p_1+p_2<\frac\pi2$ because the first denominator is positive. If $\theta'\ge\frac\pi4$, this is enough. If $\theta'<\frac\pi4$, then $y_2>y_1$ and $\tan2\theta'>2\tan\theta'=\frac{2(x_1+x_2)}{y_2-y_1}>\frac{2x_2}{y_2}$.

*Coefficients for $|u|>\frac43$.* The coefficient of a saddle is the intersection number of $\mathcal C_0$ with its ascent curve. It can change only where this curve runs into another saddle. That saddle then has the same $\mathrm{Im}\,\kappa F$ and a larger $\mathrm{Re}\,\kappa F$, and the change is a multiple of its coefficient. By (2k) and point 1, $\mathrm{Im}\,\kappa F$ is negative at $N_+$ and $N_-$ and positive at $\bar N_+$ and $\bar N_-$. At the fifth saddle it is 0. So the ascent curve of $N_-$ could run only into $N_+$, and what was just shown excludes this. The coefficient of $N_-$ is therefore the same for all $|u|>\frac43$ and $b>0$. By (c) it is 0. (The part of (c) for large $|u|$ is enough. The resultant and the Sturm count are not needed.) The ascent curve of $N_+$ runs into $N_-$ at $b=b_*(|u|)$ (see (f)), but then the coefficient of $N_+$ changes by a multiple of 0. So it keeps the modulus 1. $\bar N_\pm$ follow by the mirror symmetry $n\to-\bar n$, and the fifth saddle has coefficient 0 as in (c).

*Short circles: the saddles on the axis.* Let $R_2<L$ and $0<b<b_1$, and first $|u|\ne\frac13$. By (d) there are now two roots below the smaller positive zero $\zeta_0$ of $q$, and all five roots are real and simple. So the five saddles lie on the axis $n=i\nu$. For the two roots below $\zeta_0$, the static black holes, $\frac\nu{\nu_p}=\frac{2\zeta(s-\zeta)}{1-3\zeta^2}<1$. This is the same as $\zeta^2+2s\zeta<1$, and at $\zeta_0$ the left side is $3s^2<1$ if $\zeta_0=s$, and $1-s(s-\zeta_0)<1$ otherwise. So both lie in $\nu_p<\nu<0$. By the behaviour of $F$ given in (d), each of the three intervals of the axis contains an odd number of saddles. So $F(i\nu)$ has one maximum $X$ at $\nu>0$, one minimum $Y$ at $\nu<\nu_p$, and between $\nu_p$ and 0 a maximum, a minimum and a maximum. The one in the middle is $M$. For $b\to0$ the three are at $\nu\simeq-\mathrm{const}/b$, at $\nu\to-(1-s^2)^{-1/2}$ (this is $M$, $\zeta\to0$) and at $\nu\simeq-\frac b{4\pi}$ (this has $\zeta\to s$), and simple zeros keep their order. At $|u|=\frac13$ two saddles have $r_+=R_2$ and $n=-\frac{2\pi i}b\pm\sqrt{1-\frac{4\pi^2}{b^2}}$, by (2e). For $b<2\pi$ they lie on the axis on both sides of $M$, and everything is as before.

*Short circles: the curves $\mathrm{Im}\,F=0$.* Let $\Gamma$ be the set where $\mathrm{Im}\,F=0$ in the half plane $\mathrm{Re}\,n>0$. Near a point of the axis with $F'\ne0$, near $n_p$ and near infinity, where $F$ has simple poles, $\mathrm{Im}\,F=0$ holds only on the axis. From each simple saddle on the axis one curve of $\Gamma$ starts. One more ends at $n=0$, where $F$ has a double pole, and on it $F\to+\infty$. There is no saddle off the axis. So $\Gamma$ consists of disjoint arcs between these six points, and $F$ is strictly monotonic on each. (A closed curve is impossible, because $\mathrm{Im}\,F$ would vanish inside it.) $F$ increases along the arc that starts at a maximum of $F(i\nu)$, and decreases along one that starts at a minimum or at $n=0$. So each arc joins a maximum to a minimum or to $n=0$, and $F$ is smaller at the maximum. $M$ is lower than its two neighbours on the axis. So its arc ends at $X$. The arc and its mirror image form a closed curve that crosses the axis only at $M$ and $X$. It has $n=0$ inside and $n_p$ outside, so $\mathcal C_0$ can be deformed into it. On it $F$ is real and has its only maximum at $M$. (For $\arg\kappa\ne0$ the two descent curves of $M$ pass $X$ and end in the two valleys next to $X$ on the axis, $0_+$ and $+i\infty$. Then $\mathcal C_0$ is the sum of the curves of $M$ and $X$ with suitable signs. At the phases $\pm0.05$, $\pm0.3$ and two pairs $(|u|,b)$ this holds to $1.1\times10^{-16}$ at finite $K$, `check_all_sizes.py finite`.)

*The line $b=b_1$.* Here $M$ has merged with the larger static black hole, and for $|u|=\frac13$ with both neighbours. Two or three curves of $\Gamma$ start at the merged saddle, because $F$ minus its value there starts with a cubic or a quartic term. $F$ decreases along exactly one of them. A maximum between $\nu_p$ and 0 that has not merged is still higher than $M$. So this curve, too, ends at $X$, and the rest is as before.

*The case $|u|=\frac13$, $b>2\pi$.* Now the two saddles with $r_+=R_2$ are off the axis, $\zeta^2=\frac13$ and $\kappa F=\frac{\pi K}3$ there. The other three roots of (2a) are real, and as in (d) $F(i\nu)$ has two maxima, one on each side of $n=0$, and a minimum at $\nu<\nu_p$. From the saddle in $\mathrm{Re}\,n>0$ two arcs of $\Gamma$ go down and two go up. An arc that goes down can end only at a maximum of $F(i\nu)$. So the two end at the two maxima. With their mirror images they form a closed curve around $n=0$, not around $n_p$, on which $F$ is real and has its maxima only at $N_+$ and $\bar N_+$. This is the curve that arXiv:2112.00919 describes.

*Sign of the exponent.* At $N_+$ it is (2b), with $|\zeta_+|<1$. At $M$, $\kappa F=\pi K\left[\zeta^2+4a\left(\frac1\zeta-3\zeta\right)\right]>0$, because $0<\zeta<\frac1{\sqrt3}$. ∎

**Theorem 3(f).** The notation is that of the proof of (e), with $|u|>\frac43$ throughout.

*The length $b_*$.* Keep $|u|$ fixed. At every saddle $\frac{d\,\kappa F}{d\log b}=4\pi aK\left(\frac1\zeta-3\zeta\right)=\kappa F-\pi K\zeta^2$ (`check_all_sizes.py exact`; this is the first law). So $\delta(b)=\mathrm{Im}\,\kappa F(N_+)-\mathrm{Im}\,\kappa F(N_-)$ obeys
$$\frac{d\delta}{d\log b}=\delta-2\pi K\,(x_1y_1+x_2y_2) .$$
This is negative wherever $\delta\le0$. So $\delta$ has at most one zero, and it is positive before and negative after it. For $b\to0$, $\mathrm{Im}\,\kappa F$ tends to 0 at $N_+$ and to $-\frac{\pi K}2s\sqrt{3s^2-4}$ at $N_-$, by (2k), (2l) and point 1 of the proof of (e). So $\delta>0$ there. For $b\ge b_c$, $\delta<0$ by (c). Hence there is exactly one zero $b_*$, and $b_*<b_c$. (For $b\to\infty$ (2i) gives $\zeta_\pm\to\pm\frac1{\sqrt3}$ and $\mathrm{Im}\,\kappa F(N_\pm)\simeq-4\pi K\sqrt a\,\bigl(|c|\pm\frac2{3\sqrt3}\bigr)^{1/2}$. So $\delta<0$ for large $b$ without the Sturm count of (c), and only $b_*<b_c$ needs it.)

*Formula (3).* Put $w^2=1-\frac1{|u|}$, $p=\frac{2\pi}b$, $Q=p^2|u|^{-3/2}$ and $p^2w^2=3-d$. Then (2a) reads $(1-3\zeta^2)^2+4\zeta^2\left[3-d+Q(\zeta-\zeta^3)\right]=0$. At $d=Q=0$ the roots $\zeta_+$ and $\zeta_-$ coincide at $\frac i{\sqrt3}$. Near this point $P$, $S$ and $(\zeta_+-\zeta_-)^2$ are analytic in $d$ and $Q$, with
$$(\zeta_+-\zeta_-)^2=\tfrac49\left(d-\tfrac{4i}{3\sqrt3}Q\right)+\dots,\qquad\frac{1+P}{S(1-3P)}=-\frac i{2\sqrt3}+\dots .$$
The difference (2j) is a negative number if $d-\frac{4i}{3\sqrt3}Q$ has the argument $-\frac\pi3$ up to $O(Q)$, that is for $d=\frac49Q+O(Q^2)$. With $Q=3w^{-2}|u|^{-3/2}+O(|u|^{-3})$ this is a zero of $\delta$ at (3). There is only one, so it is $b_*$.

*$F$ as a covering.* On the axis $n=i\nu$ the fifth saddle is the only saddle. It is a maximum of $F$ and lies between $\nu_p$ and 0. As in the proof of (e), the set $\mathrm{Im}\,F=0$ in the half plane $H=\{\mathrm{Re}\,n>0\}$ is one arc. It joins the fifth saddle to $n=0$, where it arrives along the positive real direction. It divides $H$ into a region $A$ next to $0_-$, where $\mathrm{Im}\,F>0$, and the rest $B$, where $\mathrm{Im}\,F<0$. On the boundaries $F$ is real or infinite. So $F$ maps $A$ onto the upper and $B$ onto the lower half plane as proper maps. The poles on the boundary give their degrees. For $A$ there is only $n=0$, with a sector of opening $\frac\pi2$, and the degree is 1. For $B$ there are $n=0$, again with opening $\frac\pi2$, $n_p$ and infinity, and the degree is 3. By the Riemann–Hurwitz formula $A$ contains no saddle and $B$ contains two. These are $N_+$ and $N_-$, because $\mathrm{Im}\,\kappa F<0$ there.

*Hills and valleys.* The ascent curves of $N_\pm$ stay in $B$, because $\mathrm{Im}\,F$ is constant on them and not 0. $B$ has three hills, where $\mathrm{Re}\,F\to+\infty$: $h_\infty$ at $+i\infty$, $h_0$ at $n=0$ along the positive real direction, and $h_p$ just below $n_p$. It has three valleys: $v_0$ at $0_+$, $v_p$ just above $n_p$, and $v_\infty$ at $-i\infty$. Along the boundary of $B$ the order is $h_\infty,v_0,h_0,v_p,h_p,v_\infty$. For $\eta>0$, unless there is a saddle on it, the set $\mathrm{Im}\,F=-\eta$ in $B$ consists of three curves, each from one valley to one hill. For small $\eta$ they run along the boundary and pair $v_0h_\infty$, $v_ph_0$, $v_\infty h_p$. For large $\eta$ they stay close to the poles and pair $v_0h_0$, $v_ph_p$, $v_\infty h_\infty$. The pairing changes only at the two saddles, where two of the curves meet and exchange their hills. These two hills are the ends of the ascent curve of the saddle. All three pairs have to change. So there are three possibilities for the hills at the saddle with the smaller $\eta$ and at the one with the larger $\eta$:
$$\text{(i) }h_0h_\infty,\ \text{then }h_ph_\infty;\qquad\text{(ii) }h_ph_\infty,\ \text{then }h_0h_p;\qquad\text{(iii) }h_0h_p,\ \text{then }h_0h_\infty .$$
In $H$ the contour $\mathcal C_0$ runs from $0_+$ to the axis between $n_p$ and 0 and separates $h_0$ from the other two hills. By (e) it has intersection number $\pm1$ with the ascent curve of $N_+$ and 0 with that of $N_-$. So one end of the first is $h_0$, and $N_-$ has the hills $h_p$ and $h_\infty$. For $b<b_*$, $\eta$ is smaller at $N_+$. This is case (i), and $N_+$ has the hills $h_0$ and $h_\infty$. For $b>b_*$ it is case (ii), and $N_+$ has $h_0$ and $h_p$.

*The cycles.* By Theorem 1(a), and because $F(i\nu)$ has no saddle at $\nu>0$, $\mathcal C_L$ runs in $H$ from $0_-$ to $v_\infty$. It separates $v_p$ and $h_p$ from the other hills and valleys. $\mathcal C_R$ runs in $H$ from $0_-$ to $v_0$ and separates $h_0$ from the others. Then it runs in $\mathrm{Re}\,n<0$ from $0_+$ to $-i\infty$. The mirror image of this part runs in $H$ from $v_0$ to $v_\infty$ and separates $h_\infty$ from the other hills. A curve that separates the two ends of an ascent curve has intersection number $\pm1$ with it, and otherwise 0. So $\mathcal C_L$ contains the saddles in $H$ that have $h_p$, which are $N_-$ and, for $b>b_*$, $N_+$. $\mathcal C_R$ contains those with $h_0$, which is $N_+$ alone, and the mirror images of those with $h_\infty$, which are $\bar N_-$ and, for $b<b_*$, $\bar N_+$. For $b>b_*$ both cycles cross the ascent curve of $N_+$ from the side of $v_p$ to the other side within $H$, where $\mu$ is single-valued. So $N_+$ has the same sign in both. The ascent curve of the fifth saddle is the arc above together with its mirror image. It has $0_-$ on its inner side and $-i\infty$ on its outer side, so both cycles cross it once.

*Another way to see it.* The descent curves join the valleys. That of the fifth saddle runs on the axis from $0_-$ to $v_p$. By the same pairings, that of $N_+$ joins $v_0$ with $v_p$, and that of $N_-$ joins $v_\infty$ with $v_p$ for $b<b_*$ and with $v_0$ for $b>b_*$. So for $b<b_*$, $\mathcal C_L$ is the chain $0_-\to v_p\to v_\infty$ of the curves of the fifth saddle and $N_-$. For $b>b_*$ it is the chain $0_-\to v_p\to v_0\to v_\infty$ of the fifth saddle, $N_+$ and $N_-$. $\mathcal C_R$ starts with $0_-\to v_p\to v_0$, that is with the fifth saddle and $N_+$. Then it follows the mirror image of $v_0\to v_p\to v_\infty$ or of $v_0\to v_\infty$. ∎

**Theorem 3(g).** *Weight.* At a saddle with non-real $r_+$ put $m=|\zeta|^2$. In (2b) $3x^2+y^2<3m$. So for $m<1$
$$\frac{\mathrm{Re}\,\kappa F}{\pi K}<\frac{3m(1-m)}{1+3m}=\frac13-\frac{(1-3m)^2}{3(1+3m)}\le\frac13 ,$$
and for $m\ge1$ the left side is not positive. This holds for $N_+$, and for $N_-$ as well. At $M$ put $Z=\sqrt3\,\zeta\in(0,1)$. By (2i) $4a\left(\frac1\zeta-3\zeta\right)=\frac{4\zeta q}{1-3\zeta^2}$, and the bound on $q$ in the proof of (d) gives
$$\frac{\kappa F}{\pi K}\le\frac{Z^2}3+\frac49\,\frac{Z(1-Z)(2+Z)}{1+Z}=\frac13-\frac{(1-Z)^2(3+Z)}{9(1+Z)} .$$
For $b=b_1$ this holds by continuity, and $\zeta=\frac1{\sqrt3}$ only for $|u|=\frac13$. For $|u|=\frac13$, $b>2\pi$, $\kappa F=\frac{\pi K}3$ (proof of (e)). At $Y$, $\zeta=-y$ with $y>\frac1{\sqrt3}$, and $\frac{\kappa F}{\pi K}=y^2+4a\left(3y-\frac1y\right)>\frac13$.

*One path, $b>b_1$.* Let $|u|<\frac43$ and $|u|\ne\frac13$. Along $l\to iL$, $n_p$ moves by half a turn through $\mathrm{Re}\,n<0$, and the valley at infinity returns to $+i\infty$. So $\mathcal C_R$ remains the path from $0_-$ through $H=\{\mathrm{Re}\,n>0\}$ to $+i\infty$. $\mathcal C_L$ is pushed along by $n_p$. It becomes the path from $0_-$ through $H$ to a point of the axis below $n_p$ and then through $\mathrm{Re}\,n<0$ to $+i\infty$. By (d), $F(i\nu)$ has a maximum at a saddle $X$ with $\nu>0$, a maximum between $\nu_p$ and 0, and a minimum at $\nu<\nu_p$. $X$ is the root with $-\frac1{\sqrt3}<\zeta<0$; there $\nu>0$, and $\nu<0$ at the other two real roots. The fifth saddle is the maximum between $\nu_p$ and 0. There $\frac\nu{\nu_p}=\frac{2\zeta(\zeta-s)}{3\zeta^2-1}<1$, since $\zeta^2+2s\zeta>1$ above the largest zero of $q$. So the minimum is $Y$. As in the proof of (e), $\Gamma$ consists of two disjoint arcs, which join these two maxima to $Y$ and to $n=0$. They divide $H$ into three regions. In $H$, $\mathrm{Im}\,F<0$ near $0_+$ and near $n_p$, and $\mathrm{Im}\,F>0$ near $0_-$ and near infinity. Count degrees as in the proof of (f): the region between the two arcs touches two of these four places, has degree 2 and contains the one saddle in $H$. The other two regions have degree 1 and contain none.
- *$|u|>\frac13$.* $N_+$ lies in $H$, as for $|u|>\frac43$, because it never meets the axis. $\mathrm{Im}\,F<0$ there, by (2k) and because $m\ne\frac13$. So the region between the arcs touches $0_+$ and $n_p$, and the arcs are $X$–$Y$ and fifth saddle–0. The descent curve of $N_+$ joins the two valleys of this region, just above $n_p$ and at $0_+$. Hence $\mathcal C_R$ is the chain of the descent curves of the fifth saddle ($0_-$ to $n_p$, on the axis), of $N_+$ ($n_p$ to $0_+$) and of $X$ ($0_+$ to $+i\infty$, on the axis). $\mathcal C_L$ differs from it by a closed curve around $0$ and $n_p$. This can be deformed into the arc $X$–$Y$ and its mirror image, where $F$ is real and has its only maximum at $Y$. If the phase of $\kappa$ is turned a little, the descent curves of $Y$ pass $X$ and end in the two valleys next to it on the axis, as those of $M$ do in the proof of (e). So $\mathcal C_L$ contains $X$ with $1\pm1$.
- *$|u|<\frac13$.* $\bar N_+$ lies in $H$, since the two change places at $|u|=\frac13$ (proof of (d)). The roots of (2a) depend only on $a$ and $c=s-s^3$, and each such pair with $|u|<\frac13$ also occurs with $\frac13<|u|<1$. So $m<\frac13$ here, too, and $\mathrm{Im}\,F>0$ at $\bar N_+$. So the region between the arcs touches $0_-$ and infinity, and the arcs are $X$–$0$ and fifth saddle–$Y$. The descent curve of $\bar N_+$ joins $0_-$ with $+i\infty$. It is all of $\mathcal C_R$. $\mathcal C_L$ is a closed curve around $n_p$, followed by the descent curve of $N_+$ in $\mathrm{Re}\,n<0$. The closed curve can be deformed into the arc from the fifth saddle to $Y$ and its mirror image, again with the only maximum at $Y$. In the same way it is the curve of $Y$ plus or minus that of the fifth saddle, if the phase of $\kappa$ is turned a little.

The real cycle is half the sum. For $|u|>\frac13$ both cycles contain $N_+$ within $H$, before $\mathcal C_L$ turns around $n_p$, so with the same sign. (If $\mu$ changes its sign on a turn around $n_p$, the pieces on the two sides of $X$ for $|u|>\frac13$, or of the fifth saddle for $|u|<\frac13$, no longer combine as for $\mu=1$. That saddle is lighter than $Y$, because $F$ increases along the arc from it to $Y$. The other coefficients keep their moduli.)


*[Omitted from this document: the proofs for $R_2<L$, $b<b_1$ in Theorem 3(g), and of Theorem 4(a), (b) (not part of this submission).]*

**Theorem 4(c).** All identities are exact (`check_canonical_finite.py exact`). $\epsilon,w$ and (4a) are as in the proof of Theorem 3(c).

*Continuation, energy form.* On the path $|u(1+\xi+\xi^2)|\ge|u|>1$ for $0\le\xi\le1$. So on this interval $v^2$ of (2c) vanishes only at $\xi=1$, where it has a simple zero. The interval, run through once with each sign of $v$, therefore stays a smooth compact arc on the curve $v^2=f(R_2)$ for all $\varphi$, and the integral over it is analytic in $u$. Since $1+u$ reaches $1-|u|$ from below the real axis, $\sqrt{1+u}\to-i\sqrt{|u|-1}$. This gives $v=\mp i\sigma$. With $dv=\mp i\,d\sigma$ the two halves add up to $Z_E=-2i\Psi_E$ with (4c).

*Continuation, lapse form.* On the path $-i/\sqrt u=|u|^{-1/2}e^{i(\varphi-\pi)/2}$ moves from $-i|u|^{-1/2}$ to $n_s=|u|^{-1/2}$ in the right half plane, and $\arg n_p=\frac\pi2+\varphi$, so $\mathrm{Re}\,n_p\le0$. A path from $-i/\sqrt u$ to $0_-$ whose interior lies in $\mathrm{Re}\,n>0$ never meets $n_p$. The integral over it is the continuation, and at $\varphi=\pi$ it passes $n_p$ on the side $\mathrm{Re}\,n>0$.

*Saddles and end points.* On the curve $v^2=f(R_2)$ let $h=\pi\xi^2+bv$. The curve is smooth for $|u|>\frac43$: the discriminant of (2c) in $\xi$ vanishes only at $u=0,-\frac13,-\frac43$. Its branch points other than $\xi=1$ have $\mathrm{Re}\,\xi=-\frac12$. Away from $v=0$, $dh=0$ means $4\pi\xi v=b(1+3u\xi^2)$. At $v=0$, where $v$ is the good coordinate, $dh=b\,dv\ne0$. With $\xi=\epsilon\zeta$, $v=-iq/\epsilon$ this is (2a) with (4a), and $\hat\kappa h=\kappa F$ there. So both forms have the five saddles of Theorem 3(c), with the same exponents. At the end points $\hat\kappa h=\mp i\Theta$ and $\kappa F(n_s)=-iKb\sqrt{|u|}(|u|-\frac12)$. Their real parts vanish and their imaginary parts do not.

*The coefficients are constant in the region $|u|>\frac43$, $b\ge b_c$.* The coefficient of a saddle is the intersection number of the contour with its ascent curve. It can change only if this curve meets another saddle or an end point of the contour. The first is impossible, because all five values of $\mathrm{Im}\,\kappa F$ differ (Theorem 3(c)). At $N_\pm,\bar N_\pm$ one has $\mathrm{Re}\,\kappa F>0$ by (2b), and it only grows along the ascent curve, so this curve cannot reach an end point, where $\mathrm{Re}\,\kappa F=0$. The ascent curve of the fifth saddle has $\mathrm{Im}\,\kappa F=0$, so it cannot reach an end point either. It remains to find the coefficients for one fixed $b>b_c$ and large $|u|$.

*Large $|u|$, lapse form.* Take steps 1–3 of the proof of Theorem 2 in the opposite direction, from $\nu=1$, which is $n_s$, to $0_-$. By step 1 this path passes $n_p$ on the required side. In the variable $\zeta=(1-\nu)/\epsilon$ it starts at $\zeta=0$, the end point $r_+=0$, and leaves along $\arg\zeta=\frac\pi6$. By the argument given for Theorem 3(c) at large $|u|$, the numbers for $N_\pm$ are those of Theorem 3(a) with $\alpha_0=1$, $\alpha_\pm=0$, that is 1 and 0. The path does not come near $\nu=-1$, so $\bar N_\pm$ have coefficient 0. The ascent curve of the fifth saddle closes up around $0_-$ within $|\nu|\le0.393$ (proof of Theorem 3(c)), and $\nu=1$ is outside. So the path crosses it algebraically once.

*Large $|u|$, energy form.* The second half of the arc is the mirror image of the first under $(\xi,v)\to(\bar\xi,\bar v)$, run through backwards. Replace the first half by a path $P$ from $\xi=0$ along $\arg\xi=\frac\pi6$ and then inside $0<\arg\xi<\frac\pi3$ to a real point $\xi_1>1$, and the second half by the mirror image of $P$. At $\xi_1$ both have the same real $v<0$. The new path differs from the arc by a deformation of a loop around the branch point $\xi=1$ in $\mathrm{Re}\,\xi>0$, where there is no other branch point. On $P$ the root with $v=-i\sqrt{|u|}\sqrt{1-\xi^3}\,[1+O(\epsilon^2)]$ has $\mathrm{Im}\,\sqrt{1-\xi^3}<0$, because $\mathrm{Im}(1-\xi^3)=-|\xi|^3\sin(3\arg\xi)<0$ for $0<\arg\xi<\frac\pi3$. So
$$\mathrm{Re}\,\hat\kappa h=\frac{Kb}{\epsilon^3}\left[\mathrm{Im}\sqrt{1-\xi^3}+O(\epsilon)\right],$$
which is at most $-c/\epsilon^3$ on the part of $P$ with $|\xi|\ge\delta$, and at most $-cK|\zeta|^3+C(1+|\zeta|^2)$ on the part $\xi=\epsilon\zeta$, $|\xi|\le\delta$. For bounded $\zeta$, $\hat\kappa h=-i\Theta+KE_2(\zeta)+O(\epsilon^2)$. As before, the numbers for $N_\pm$ are those of the path from $\zeta=0$ to $e^{i\pi/6}\infty$: 1 and 0. The mirror image gives 1 for $\bar N_+$ and 0 for $\bar N_-$. The estimates also give the limit $|u|\to\infty$ by dominated convergence, with the stated errors.

*Fifth saddle, energy form.* The real points with $\xi\ge1$ form one line on the curve, through $(1,0)$, on which $h$ is real and tends to $+\infty$ at both ends. Its only critical point is the fifth saddle, at $v<0$. So the line is the ascent curve of this saddle, for every $|u|>\frac43$ and $b\ge b_c$. The arc crosses it once, at $(1,0)$. ∎

**Map to arXiv:2112.00919.** With $H^2=\Lambda$, radius $R_1/2\pi$ of the circle and $G=\hbar=1$, the Euclidean action of that paper (end of its Section 4.1) at $B'=0$, $P_A'=-\frac12$ equals $-\kappa F$ identically, and its second singularity $N=3/H^2$ is $n_p$ (`check_no_boundary.py exact`). At $R_2=1/\sqrt\Lambda$ and $R_1>2\pi/\sqrt\Lambda$ their two dominant saddles have $r_+=R_2>0$ and $\kappa F=\pi/\Lambda$: they are $N_+$ and $\bar N_+$. Their measure is a constant times $R_1(1+un^2)\,n^{-2}(1-n/n_p)^{-3/2}$. (The factor $R_1$ matters only for the Wheeler–DeWitt equation.) It is single-valued around $n=0$ and analytic in $u$ there, so Theorem 1(b) covers it. Like $\mu=1$ it is even under $n\to-\bar n$.
Their infinite contour crosses the imaginary $n$ axis between $0$ and $n_p$, and both ends lie in the valley at infinity. The paper works at $|u|=\frac13$. There, and for all $|u|<\frac43$, the valley is at $+i\infty$, and the contour is equivalent to $\mathcal C_0$, as the paper says. For $|u|>\frac43$ the valley is at $-i\infty$. A convergent contour of this shape then runs around $n_p$ (for $\mu=1$ it is equivalent to $\mathcal C_p$) and contains $N_-$ and $\bar N_-$ as well (remark after Theorem 4 [not included]). $\Psi_{NB}$ is the closed contour, continued to all sizes.


*[Omitted from this document: the proofs of Theorem 4(d), Theorems 4A, 4B and the remarks (not part of this submission).]*

**Proposition 5.** $(-\Lambda)^{-2/3}\to e^{\pm2\pi i/3}\Lambda^{-2/3}$ for $l\to\pm iL$, so the function becomes $\mathrm{Bi}(e^{\pm2\pi i/3}X)$; use DLMF 9.2.10 and 9.2.11. The prefactor $(-\Lambda)^{-2/3}$ of the lapse integral adds the phase $e^{\pm2\pi i/3}$, and $e^{2\pi i/3}\cdot\frac12e^{-i\pi/6}(3\mathrm{Ai}+i\mathrm{Bi})=\frac12(3i\,\mathrm{Ai}-\mathrm{Bi})$. This is (4e). (`check_s3.py` continues the lapse integral itself; $Z(l\to iL)-Z(l\to-iL)=3i\,\mathrm{Ai}(X)$ in units of the prefactor.) The posed source writes $\mathrm{Bi}(z)=e^{i\pi/6}\mathrm{Ai}(e^{2\pi i/3}z)+e^{-i\pi/6}\mathrm{Ai}(e^{-2\pi i/3}z)$ and sets both arguments equal to $X$. That needs $(-1)^{-2/3}=e^{-2\pi i/3}$ in the first term and $e^{+2\pi i/3}$ in the second, so it is not a continuation along one path. The average of $\mathrm{Bi}$ over the two paths is $\frac14(3\sqrt3\,\mathrm{Ai}+\mathrm{Bi})(X)$, also different. ∎


*[Omitted from this document: the proof of Theorem 6, Section 3.2 (Theorem 7) and the proofs of Theorem 8 and Corollary 9 in Section 3.3 (not part of this submission). Section 3.3 ends with the following paragraph on formula (3), which Section 4 uses.]*

**Formula (3).** At the next order the exponent on the expanding branch is $KE_2$ with $b\to b/\sqrt{1-1/|u|}$, plus $\frac{iKb}8|u|^{-3/2}(\zeta-\zeta^3)^2$. This moves the merger of $N_\pm$ to $b_m=b_c\sqrt{1-1/|u|}\,(1+\frac{2i}{3\sqrt3}|u|^{-3/2})$, which is also the continuation of DHL's $R_{1,limit}$. A Stokes line leaves $b_m$ at $60^\circ$ and meets the real axis at (3). This is how I found (3). The proof is that of Theorem 3(f).


*[Omitted from this document: Section 3.4 (result 14; not part of this submission).]*

## 4. Pair creation

For $N_+$ (and $N_-$), $KE_2(\zeta_\pm)=K\left(\frac\pi3-\frac{8\pi^3}{27b^2}\right)\mp iK\frac{(3b^2-4\pi^2)^{3/2}}{27b^2}$. For $N_+$ this is $\log\Psi_{\rm finite}$ of Turiaci–Wu, real part and phase, with their $L=b$. So

$$|\Psi_{N_+}|^2\sim\exp\left\{S_{dS}\left[\tfrac23-\tfrac{16\pi^2}{27b^2}\right]\right\},\qquad
\frac{|\Psi_{S^1\times S^2}|^2}{|\Psi_{S^3}|^2}\sim\exp\left\{-S_{dS}\left[\tfrac13+\tfrac{16\pi^2}{27b^2}\right]\right\}\xrightarrow{b\to\infty}e^{-\pi/(G\hbar\Lambda)} .$$

This is $\exp[-(I_{\rm Nariai}-I_{dS})]$. The nucleation rate of arXiv:2605.03015 has the same exponent, but it is a different quantity: that paper computes a rate with an observer and says that without one the Nariai path integral "naturally fits a norm interpretation". What follows is about the norm, that is, about the weight of $S^1\times S^2$ in the no-boundary state.


*[Omitted from this document: the bullets of Section 4 on the coefficient of the $S^3$ saddle, the two definitions of the state, the canonical cycle, the prefactor, the norm, rotating black holes, small circles and the DHL cycle at a large boundary.]*

- **Finite size.** For $|u|>\frac43$ and $b\ge b_c$ the exact weight of $N_+$ is $|\Psi_{N_+}|^2\sim\exp\left\{2S_{dS}\frac{(1-|\zeta_+|^2)(3x^2+y^2)}{1+3|\zeta_+|^2}\right\}$ with $\zeta_+=x+iy$ from (2a). As $b\to\infty$, (2a) gives $\zeta_+\to\frac1{\sqrt3}$ and the exponent tends to $\frac23S_{dS}$ at every such $|u|$. So the Nariai weight does not need the late-time limit.
- **DHL cycle along one path, finite size.** For finite $|u|$ the negative-mass saddle has the larger weight:
$$\mathrm{Re}\,\kappa F(N_-)-\mathrm{Re}\,\kappa F(N_+)=\frac{Kb}{2|u|^{3/2}}\,\mathrm{Re}(\zeta_+-\zeta_+^3)\,\mathrm{Im}(\zeta_+-\zeta_+^3)+\dots>0 .$$
The leading term is derived from the expansion used for (3), with $\zeta_+$ of Section 0. Numerically the difference is positive at all 24000 points of a grid in the region of Theorem 3(c). For large $b$ the leading term is $\frac{32\pi^3K}{81\sqrt3\,|u|^{3/2}b^2}$. So along one path DHL's result is dominated by $N_-$ unless $b^2(R_2/L)^3\gg S_{dS}$, and there the choice of the AdS cycle matters even for the leading exponent. For example $\mathrm{Re}\,\kappa F/K=0.839$ at $N_-$ and $0.765$ at $N_+$ for $|u|=3$, $b=5$. (Exception: for $|u|<1.54$ and $b<1.07\,b_c$ the fifth saddle can be heavier than both.)

*[Omitted from this document: the bullet on the thermal filling, the paragraph "What the exclusion of $N_-$ rests on", Sections 5 (checks), 6 (relation to the sources), 7 (what is and is not established; see Part I) and the References of the write-up (see the References of Part I).]*


---

# References (for Parts I and II)

- DHL: A. Di Tucci, M. P. Heller, J.-L. Lehners, Lessons for quantum cosmology from anti-de Sitter black holes, Phys. Rev. D 102, 086011 (2020), arXiv:2007.04872, https://arxiv.org/abs/2007.04872
- Posed source: J.-L. Lehners, arXiv:2105.12075 = Phys. Rev. D 104, 063527, https://doi.org/10.1103/physrevd.104.063527
- Fanaras–Vilenkin: arXiv:2112.00919, https://arxiv.org/abs/2112.00919
- Halliwell–Louko III: Phys. Rev. D 42, 3997 (1990), https://doi.org/10.1103/PhysRevD.42.3997 (abstract only, INSPIRE)
- Bousso–Hawking: R. Bousso, S. W. Hawking, Pair Creation of Black Holes During Inflation, Phys. Rev. D 54, 6312 (1996), gr-qc/9606052, https://arxiv.org/abs/gr-qc/9606052
- Maldacena–Turiaci–Yang (MTY): arXiv:1904.01911, https://arxiv.org/abs/1904.01911
- Turiaci–Wu: arXiv:2503.14639, https://arxiv.org/abs/2503.14639
- Nucleated black holes in de Sitter: arXiv:2605.03015, https://arxiv.org/abs/2605.03015
- Marolf: arXiv:2203.07421, https://arxiv.org/abs/2203.07421
- Mahajan–Singhi: arXiv:2509.08883, https://arxiv.org/abs/2509.08883
- Barbón–Velasco-Aja: arXiv:2607.21704, https://arxiv.org/abs/2607.21704
- Hertog–Janssen–Karlsson: arXiv:2408.02652, https://arxiv.org/abs/2408.02652
- NIST DLMF §9.2 and §9.5 (Airy functions), https://dlmf.nist.gov/9.2, https://dlmf.nist.gov/9.5
- Physics Commons submission #6428 (X. Bai), PC-13704, accepted 2026-12-25.
