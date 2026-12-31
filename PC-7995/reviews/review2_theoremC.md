# Referee report on Section 7 (Theorem C, Lemmas 7.1–7.4, proof in 7.5)

**Text refereed:** `scratch/review2_input/solution.md`, sha256 `45e9bd0df0f2a594b5bfe651214d33fd235f4409425a0357e23e9dffb90e5ef5` (554 lines; checked again at the end, unchanged).
**Cited source read:** `sources/gr-qc_0411075/x/evbh2.tex` (Dafermos–Rendall, "DR"), sha256 `d8dd37911c8dd61fb7de269bc463df9e3b16c59b8a782dc1979e8ea89d862249`; read completely, including Appendix B.
**My scripts:** `scratch/review_D/` (`d1`–`d8`, `shell.py`, `nullpic.py`; none of the author's code was used).
Other reports in `reviews/` were not read.

## 0. Overall verdict

**Is Theorem C proved as written, given Sections 3–6 and the cited theorem? Yes.** I found no fatal and no serious gap in Theorem C, Lemmas 7.1–7.4 or 7.5. I derived every formula of Section 7 independently and tried to break the argument analytically and numerically without success.

Two qualifications.

* What is used from DR is not Theorem 1 as stated but a local version of it, which their proof establishes. The author says so in a parenthesis; I checked it against the DR proof and it is correct. The header and Section 10 should say it too (Problem 2).
* The paragraph *after* the theorem, "Small perturbations of the shell on any slice", contains a claim that is **false for one class of slices that (H1) explicitly admits**, namely those through the bifurcation sphere (Problem 1). This does not touch the theorem, only its advertised range of application. It must be corrected.

## 1. Verdict per statement

| Statement | Verdict |
|---|---|
| 7.1 setting, (H1), $M_0,M_b,N_g,F,\eta,\omega_0,\mathfrak D,t_1$ | Well defined and sufficient (cosmetic: $R_f\ge r_b$, see 5) |
| $\omega_0\le M_b-M_0$ | Correct |
| $\mathfrak D$ is the right quantity on a non-polar slice | Correct, including the factor $\kappa_b$ (tested, see 3.5) |
| "Small perturbations of the shell on any slice" | Correct if $\Sigma$ crosses the future horizon away from the bifurcation sphere; **false as written otherwise** (Problem 1). The continuity claim is true at the shell data but unproved (Problem 4) |
| "$\mathfrak D=D(0)+\mathrm{Rem}(0;r_b)$, (B) reduces to Theorem B" | Correct (for smooth data) |
| (7.1), (7.2), (7.3) | Correct, signs and factors |
| Lemma 7.1(a) | Correct; Step 2 uses the DR proof, legitimately |
| Lemma 7.1(b), (c), (d) | Correct |
| (7.4), (7.5), Lemma 7.2 | Correct |
| Lemma 7.3 | Correct; needs no smallness beyond $2M_{ADM}<r_b\le3M_0$ |
| Lemma 7.4 | Correct, including $T_{\max}=\infty$ |
| 7.5, part (A) | Correct |
| (7.6) and 7.5, part (B) | Correct |
| Text around Theorem C (header, 1.1, start of 7) | Overstated in places (Problem 3) |

## 2. Problems, most serious first

### Problem 1 (minor for the theorem, but a false sentence): (H1) is not stable for slices through the bifurcation sphere

*Location.* 7.1, "Small perturbations of the shell on any slice": "For the shell itself, on any slice of its spacetime that satisfies (H1) … Now take smooth data on **such a slice** $\Sigma$ that are close to the data induced by the shell … So for $\delta\le\delta_1$ the hypotheses of (A) and (B) hold for **all sufficiently small perturbations**".

*What is wrong.* A slice of the shell spacetime that satisfies (H1) crosses the future horizon or passes through the bifurcation sphere. The text itself lists the second case ("or a minimal sphere, … as for the time-symmetric slice of Schwarzschild"). The persistence of (H1) is argued only under "If $\Sigma$ crosses the future horizon transversally". In the other case it is false.

*Counterexample.* In Kruskal coordinates $(T,X)$ of the vacuum region of the shell spacetime take the slices $T=-\tau b(X)$, $\tau\downarrow0$, with a smooth bump $b$ that is $1$ near $X=0$ and is supported in the vacuum region. The data differ from those of the time-symmetric slice by $O(\tau)$ in every $C^k$. Going inwards one meets first $V=T+X=0$ (at $X=\tau$), where $\partial_ur=0$ while $\partial_vr>0$. So (H1) fails for every $\tau>0$. Here even the spacetime is unperturbed. Numbers from `d7_H1.py` (Schwarzschild, $M=1$, $b=e^{-X^2/2}$): at $\tau=10^{-3}$ the sup differences of $\sqrt{g_{XX}}$, $r$ and of the tangential and normal derivatives of $r$ are $9\cdot10^{-7},7\cdot10^{-7},3\cdot10^{-7},6\cdot10^{-4}$, and the first zero is that of $\partial_ur$.

*Why it matters.* The completed slice $t=0$, the natural slice of GRS, is of exactly this type, and the paragraph is headed "on any slice".

*Smallest fix.* Begin the second half with "Let $\Sigma$ cross the future horizon away from the bifurcation sphere". Add there and in Section 10, item 4: "For a slice through the bifurcation sphere (H1) is not an open condition. If the perturbed data are vacuum near that sphere, deform the slice as described above; otherwise Theorem C applies only to perturbations that satisfy (H1)." (Pushing the slice slightly to the future also works, but in the stated $C^1/C^0/L^1$ topology that needs a stability argument, which is not in the text.)

### Problem 2 (minor): what is cited is the proof of DR Theorem 1, not the theorem

*Location.* Start of 7: "The only cited result is the extension principle of Dafermos–Rendall (gr-qc/0411075, "DR", Theorem 1)"; 7.1(c): "So DR, Theorem 1, gives $(u_*,\underline v)\in\mathcal Q$, a contradiction"; header; 10.5.

*What is wrong.* DR assume $\partial_ur<0$ on the whole initial slice (their Section 2, item 1, and the displayed condition $\nu<0$ in Section 3). In (a) this excludes all two-ended data. In (c) it excludes **every** datum satisfying (H1), because after time reversal the new $\nu$ is $-\partial_vr$, which vanishes at $p_0$. So in (c) the literal theorem never applies. The parenthesis in (a) repairs this, and it is right (see 3.2), but the header, 7.1(c) and 10.5 present it as an application of the theorem.

*Smallest fix.* State once, as a lemma with proof "DR, Sections 7–11", and cite it in (a) and (c): *Let $\mathcal D=[u_1,u_2]\times[v_1,v_2]\setminus\{(u_2,v_2)\}\subset\mathcal Q$ with $\partial_ur<0\le\partial_vr$, $m\ge0$ and $\inf r>0$ on $\mathcal D$. Then $(u_2,v_2)\in\mathcal Q$. The time-reversed statement holds as well.* Say in the header and in 10.5 that the proof is what is used.

### Problem 3 (minor): overstatements around Theorem C

* Header: "only for the extension to **arbitrary** initial slices, including slices through the horizon".
* 1.1: "Data on **arbitrary other slices**, including slices through the horizon with matter on both sides of it, are treated in Section 7".
* Start of 7: "This section shows that **the answer does not depend on this choice**."

What is proved concerns smooth data on asymptotically flat slices with (H1), and times $t\ge t_1$. Slices that leave through the past horizon are not covered, as Section 10, item 4 correctly says; the three sentences contradict it.
*Fix.* Replace "arbitrary" by "asymptotically flat slices that leave the exterior through the future horizon (assumption (H1))", and weaken the third sentence in the same way.
In the last paragraph of 7, "nothing is assumed about the data inside $p_0$" should read "nothing beyond smoothness and compact support of $f$".

### Problem 4 (minor): continuity of $\mathfrak D$ etc. is asserted, not shown

*Location.* "In this topology $M_0,M_b,M_{ADM},N_g,\omega_0,\mathfrak D$ are continuous".

*What is missing.* (i) It is true at the shell data, not in general: $M_0$ can jump when a new outermost marginal sphere appears. (ii) "$f$ close in $L^1$" needs a statement of the coordinates in which the two distribution functions are compared, since $L$ and the volume element depend on the metric. This matters for $l\le0$, where the shell is unbounded or jumps at $L=L_0$.

*Fix, two lines.* On $S$, $r$ is strictly monotone, so $(r,q_S,L)$ with $q_S=p(\partial_r)$ along $S$ are canonical coordinates. Compare there. For $L\in K$ the bound $|\partial_f\mathcal C|\le1+2B/K_2$ from the third bullet of 6.6 gives $|\iint\mathcal C(f^g)dz-\iint\mathcal C(f_0)dz|\le(1+2B/K_2)\|f-f_0\|_{L^1(dz)}$. The remaining terms are differences of Hawking masses, which are continuous under $C^0$ convergence of the two expansions. Say "continuous at the data of the shell".

### 5. Cosmetic

1. *$R_f$.* "Let $f=0$ on $S\cap\{r\ge R_f\}$": add $R_f\ge r_b$. Otherwise $S\cap\{r_b\le r\le R_f\}$ can be empty and $t_1$ is undefined.
2. *Lemma 7.3, exchange law.* "Near each point of $D_q$ there are polar-areal coordinates, unique up to $t\to\tau(t)$, and (3.5) is invariant" is correct, but a covariant formula removes the detour: with proper time $s$ and invariant measure $d\mu$ on the mass shell,
 $$\frac{d\varepsilon}{ds}=4\pi r\int\tilde f\,(-p\cdot\tilde p)\,(p\wedge\tilde p)\,d\mu(\tilde p),\qquad p\wedge\tilde p=\tfrac12\Omega^2(p^u\tilde p^v-p^v\tilde p^u),$$
 where the products are taken in the quotient. It follows from the Hessian formula for $r$ in Lemma 7.2, is manifestly antisymmetric, and has the sign of $\tilde u-u$ (velocities). I verified it symbolically (`d1`).
3. *Compact momentum support on the two edges* is used but not justified. One sentence suffices: over a compact subset of $\mathcal Q$ the support of $f$ is the image of a compact set under the geodesic flow (global hyperbolicity).
4. *Inner boundary.* The maximal development is that of the interior of $\Sigma$, and $p_0$ must be an interior sphere, because the case $u_*=u(p_0)$ of Step 2 needs a neighbourhood of the ray $u=u(p_0)$.
5. *Notation.* In 7.3 $u$ is both a null coordinate and $\dot r/\varepsilon$; $q$ is a point of $\gamma_b$ and the canonical momentum; $\mathcal Q$ is the quotient and the outer momentum of 4.3; $\rho(t)$ is a curve and $\rho$ the density; $t_1$ occurs with another meaning in 4.4; $M_0$ and $m_0$ are unrelated.
6. *Constants.* $\delta_1$ in the applicability paragraph depends also on $B$ and the fixed compact set; "$c_0$" in (B) is "$c_0$ of Theorem B, decreased if necessary".
7. *Reference.* In the arXiv source of gr-qc/0403032 the equations are in the first numbered section ("First assumptions", 1.2), not in Section 2. Its final remarks treat two-ended data and could be cited as support in 7.1.
8. *arXiv:2609.13394.* The slices do enter through the future horizon. As printed there, with $C=-\log(m/4)$, the slice is not spacelike for $m=1$ ($\Delta v=-2.27$ over $[\frac52m,3m]$). With $C=+\log(m/4)$ it can be. This is a misprint in the source and harmless here.

## 3. What I checked, and how

### 3.1 Formulas (item 3 of the brief)

`d1_null_identities.py` starts from $-\Omega^2du\,dv+r^2d\Omega^2$, computes the Einstein tensor, and confirms: both equations (7.1), both equations (7.2), $\varkappa,\tilde\varkappa$ and the equalities in (7.3), the Hessian of $r$, $\nabla r$, the reduced geodesic equation, (7.5), (7.4), and $\varepsilon=-g(p,\mathcal K)$. The inequalities in (7.3) hold because the two sides differ by $4\pi rT_{uv}/\partial_vr\ge0$ and $4\pi rT_{uv}/|\partial_ur|\ge0$.
For a single stream, $dm(X)=2\pi r^2\Omega^2\,n\,\varepsilon\,(p^uX^v-p^vX^u)$, which is number flux times $\varepsilon$. This gives both "difference of $m$ = sum of local energies" on spacelike curves (hence $\omega_0\le M_b-M_0$) and the sign of the flux through the timelike curve $\gamma_b$.

### 3.2 Lemma 7.1(a) and the DR proof (item 4)

*Geometry of the corner.* For $u<u_*$ the points $(u,v_1)$ lie in $\mathcal Q$, hence so does everything on or above $\Sigma$ with $u<u_*,v\le v_1$. The ray $u=u_*$ starts on $S\cup\{p_0\}$ and leaves $\mathcal Q$ at $\bar v\le v_1$. So the set is exactly DR's $\mathcal D$ with closed past edges in $\mathcal Q$. The case $u_*=u(p_0)$ is covered: there $\partial_vr=0$ on the edge, and DR allow $\mathcal D\subset\mathcal R\cup\mathcal A$. The regular centre, if any, is not reached, since $r\ge2M_0$ in this region.

*What the DR proof uses.* I went through Sections 7–11 of DR estimate by estimate:

* Bounds $r_0\le r\le R$, $m_0\le m\le M$: signs of $\partial_ur,\partial_vr$ in the rectangle, values on the edges.
* $0<\kappa\le1$ and the lower bound for $\nu$: $\nu<0$ in the rectangle, $m\ge0$, $r\ge r_0$.
* Flux estimates (EE1)–(EE4); then $\partial_v\log\Omega^2$, $\Omega^2$, $p^v$, $T_{uu}$, $\partial_u\log\Omega^2$, $p^u$, $T_{vv}$: these use $\sup f$, bounded $L$ and momentum support on the two edges, and $\partial_vr\ge0$. Nowhere is there a division by $\partial_vr$.
* $C^2$ bounds: regularity on the edges.
* Last step: local existence from an earlier point, uniqueness, maximality. This needs only that $\mathcal D\subset\mathcal Q$.

"No antitrapped surfaces" enters only as $\nu<0$ in the rectangle. One end or a centre is never used. So the parenthesis in the text is correct, for two ends, for an inner boundary inside $p_0$, and after time reversal. In (c) the reversed coordinates $(-v,-u)$ preserve $\partial_ur<0<\partial_vr$, and the missing corner becomes the future corner, as required.

### 3.3 Lemma 7.1(b)–(d), 7.4 (items 5, 7)

* *(c), open–closed argument.* Closedness: points of $J^+(y)\cap J^-(\Sigma)$ off the two null rays from $y$ lie in $J^+(y_n)$ for large $n$. On the rays the weak signs suffice for $r\ge r_b$, $M_0\le m\le M_{ADM}$, and then $1-\frac{2m}r>0$ gives the strict signs. Openness: $J^+(y)\cap J^-(\Sigma)$ is compact and depends continuously on $y$. Connectedness: ingoing rays to $S$. Both future rays from $P$ end on $S\cap\{r\ge r_b\}$ because $S$ goes to spatial infinity. All correct.
* *(d).* The factor $e^c$, $c=2M_{ADM}/(r_b-2M_{ADM})$, is right. The restriction $u\le u_1$ for $\partial_ur$ is needed and is respected in 7.4, where $u\le u(z)\le u_b(v(z))$ along $c_z$.
* *7.4.* The integral curves stay in $\mathcal O$ and reach the vacuum region. $t$ is smooth, separates the curves, and increases to the future. $\mathcal O=\{r\ge\rho(t)\}$ is correct, also for $t<0$. $T_{\max}=\infty$: the ingoing ray from $(t,r_b)$ meets $t=0$ at $r\le r_b+T_{\max}$ by (3.1), so $v$ would be bounded on $\gamma_b$, against (a).

### 3.4 7.5 line by line (item 8)

| Used | Needs | On $\mathcal O$ with $M'=M_0$ |
|---|---|---|
| (3.1), (4.1) | slice $[r,\infty)$, $M_0\le m\le M_0+\eta$ | holds, also for $t<0$ and below $S$ |
| Lemma 4.1(b), (4.2) | local, $m\ge M_0$ | holds for $r_b\le r\le a_L$; below $r_b$ replaced by Lemma 7.2 |
| Lemma 4.2, (4.4) | – | replaced by Lemma 7.3 |
| Lemma 4.3 | $f\le F(L)$; outer energy $M_{ADM}-m\le\eta$; compact support on slices, locally uniformly in $t$ | holds; matter below $S$ also obeys $f\le F$ because it crosses $S$ |
| Lemma 4.4 | trajectory stays in the chart until $r=r_b$ | holds: above $S$, $v$ increases, so $\gamma_b$ is the only exit; the entry time at $a_L$ may be negative |
| Section 5, states 1–4, (5.1), (5.2), the sets $A_n$ | all good particles have crossed $S$; inflow $\le m(t,r_b)-M_0$ | holds for $t\ge t_1$ |
| Lemma 6.2, (6.5), (6.5'), Lemma 6.3 | slice $r\ge r_b$, $\iint_{r>r_b}\varepsilon f\le\eta$ | holds for $t\ge t_1\ge0$ |
| (7.6) | (6.4) at time $t$, (6.6a), Lemmas 4.4 and 7.3, $\kappa_bE^0=E^\delta$ | re-derived, correct |
| 6.5, rough bound | $D(t)\le\lvert\mathfrak D\rvert+\kappa_b\omega_0+C(\lvert M_0-M\rvert+\eta+\delta)$, $\omega_0\le\eta$ | holds |
| 6.5, final bound | $\frac12D+\frac12\kappa_bgN_{lost}\le\mathfrak D+\omega_0+C_3\Delta_\infty^2$ | holds |

The statement that there is no matter where the slice $t=const\ge t_1$ runs below $S$ is correct.
By (6.4), (7.6) is equivalent to $\kappa_b(m(t,r_b)-M_b+\omega_0)\ge\sum_{lost}(-\mathcal C/f)+\frac12\kappa_bgN_{lost}$. I used this form in the tests.

### 3.5 Numerical experiments

I wrote a particle code in ingoing null coordinates $(v,r)$, which are regular across the horizon, integrated from infinity inwards (`nullpic.py`; field equations derived in `d2`). It is independent of the polar gauge. I used the example shell of Section 8, with kicks and with additional matter just outside, on and behind the horizon and falling in from outside.

* *Data on a null cone through the horizon* (`d3`; $\delta=10^{-3},10^{-4}$; energy between $p_0$ and $r_b$ equal to 40% of the shell; $v\le600$). Outflow through $r_b$ was 0.92–0.93 of $\omega_0$; no inward particle turned; no particle returned; $m(q)-M_0-\mathrm{In}(q)>0$ always. The smallest $\varepsilon$ in transit was 0.98692, above $E^0+\frac58g=0.98283$. The reduced (7.6) holds. Halving the time step changed nothing visible. These runs violate (1.8), so they test the lemmas and (7.6), not the conclusion of (A).
* *Two runs that satisfy (1.8)*, again with some matter near, on and behind the horizon ($\delta=10^{-3}$, $v\le1000$): $\min N_{in}/N_g=0.999$ and $0.80$, above the bounds 0.26 and 0.07 of (5.2) (evaluated on the cones $v=const$, where (5.1) holds in the same way). In the second run 0.5% of the good particles were lost, and the reduced (7.6) reads $1.51\cdot10^{-4}\le1.75\cdot10^{-4}$.
* *Strong interaction* (`d4`; no shell, $M_{ADM}$ up to 1.21, $2M_{ADM}<r_b$). The outflow fell from $0.78\,\omega_0$ in the test-particle limit to $0.01\,\omega_0$. So the exchange has the sign claimed in Lemma 7.3, and the bound holds far outside the small regime. One turning event was flagged; it was a time-step failure of a single particle at $r=1.86$ and disappeared with a smaller step (`d5`).
* *A spacelike, non-polar slice through the horizon* (`d6`), with $t$ on $S$ between $-3.0$ and $t_1=5.93$. The mass identity on $S$ holds to about 1% (deposition error); $\omega_0=5.1\cdot10^{-4}\le M_b-M_0=1.44\cdot10^{-3}$; Lemma 7.3 and the reduced (7.6) relative to $S$ hold. The latest time at which any particle in $r>r_b$ was still below $S$ was 5.929, not above $t_1$.
* *First variation of $\mathfrak D$* (`d8`). On a null cone, i.e. as far from polar as possible, the first variation of $\mathfrak D$ at the shell vanishes for changes of $M_b$, for kicks and for changes of $f$. With 1 in place of $\kappa_b$ it does not. So the definition of $\mathfrak D$ is right, and $\mathfrak D$ is second order for perturbations inside the support.

### 3.6 Attempted counterexamples

* *Trapped region, second end with matter, singular or antitrapped interior:* cannot influence $u\le u(p_0)$, by domain of dependence.
* *Matter streaming out from near the horizon:* controlled by $\omega_0$ (tested).
* *Slices far from polar outside:* only make $t_1$ large.
* *Slices through the bifurcation sphere:* (H1) unstable; this is Problem 1.
* *Slices through the past horizon:* (H1) fails; correctly excluded in Section 10.

## 4. What I did not check

* The proofs in Sections 3–6 and the facts quoted from GRS and RRS (taken as given). My covariant derivation does confirm (3.5).
* DR's Appendix B (local existence, only sketched there): read, not re-derived.
* The author's scripts and the numbers in Section 8, Section 9, and the novelty claims.
* A stability argument for slices through the bifurcation sphere in the $C^1/C^0/L^1$ topology.
