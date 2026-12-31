# Review 5: the enlarged class of data (Section 2 and everything that depends on it)

Text reviewed: `reviews/versions/solution_v6_1733Z.md` (675 lines, sha256 `7b63711033c08df459800c409db2e782c3bca8b75177231d52eb4bdcd3a2aad1`), with the diff `scratch/dataclass/diff_v4_v6.txt`. All line numbers refer to this file. I had not seen the project before and did not read the earlier review reports. My scripts are in `scratch/review_H/`.

## Verdicts

| | Part | Proved as written |
|---|---|---|
| (i) | **Lemma 2.3** | **yes.** Every step was re-derived; (2.1), (2.2), (2.3) are correct, and the constants depend only on the listed quantities. |
| (ii) | **Proposition 2.2** | **yes.** Comparison estimate, approximation, passage to the limit and uniqueness in the class (a)–(d) are all correct. |
| (iii) | **Sections 3–6 in the enlarged class** | **yes.** (a)–(d) suffice at every place. One step, the reading of (3.4) as the crossing formula (3.7), is only sketched for a flow that is no longer $C^1$. It is true and follows from (a)–(d); the missing sentence is given below. |
| (iv) | **Scope statements** | **yes, after small corrections of wording.** No theorem is claimed that is not proved. Three sentences are literally too broad or too narrow (lines 32, 50, 624), and the header omits a part of the hypothesis (integrability in $L$). |

I found no serious error. Theorem A, Corollary 1.2, Theorem B and Corollary 1.3 hold for all data in $\mathcal A(M')$ as defined by (1.3a).

---

## 1. Lemma 2.3 (lines 139–157)

**(2.1), line 144.** Correct. Insert $\dot\lambda=-4\pi re^{\lambda+\mu}j$ and $\mu'=e^{2\lambda}(m/r^2+4\pi rp)$ in (1.1). The kernel and the same-sign identity (line 146) follow by multiplying out; the terms $w^2\tilde w^2$ cancel.

**Momentum bound, $w>0$ (line 147).** For $\tilde w\le0$ the kernel is $\le0$. For $\tilde w>0$ drop the negative term in the numerator and $\tilde w\langle v\rangle$ in the denominator; this gives $\tilde w\,w(1+\Lambda/r^2)\langle\tilde v\rangle^{-2}$. The kernel is positive only for $\tilde w<(1+\Lambda/r^2)^{1/2}w$. With $\tilde f\le X(\tilde L)$ the integral is at most $\frac\pi{r^2}\|X\|_1(1+\Lambda/r^2)\,w\cdot\frac12\ln\!\big(1+(1+\Lambda/r^2)w^2\big)$. The remaining terms of (2.1) are $\le0$ and $\le\Lambda/r^3$. Going back to the last zero of $w$, or to $t=0$, and comparing with $\dot y=C_T(1+y)\ln(2+y)$ gives the bound. The bound on $\tilde w$ makes any a priori bound of the support unnecessary here.

**Momentum bound, $w<0$.** $\frac d{dt}w^2=2w\dot w$; the $L$-term has the good sign and the $m$-term is $\le C_T(1+w^2)$ because $m\le M_{ADM}<\frac12R_0$. Partners with $\tilde w>0$: $\frac{\tilde w}{\langle\tilde v\rangle}(\tilde w\langle v\rangle+|w|\langle\tilde v\rangle)\le\tilde w(\langle v\rangle+|w|)$, and $\tilde w\le C_T$ was just shown. Partners with $\tilde w<0$: at most $(1+\Lambda/r^2)|\tilde w|/\langle v\rangle$, whose integral is $\le C_TP_-^2/\langle v\rangle$; multiplied by $|w|$ this is $\le C_TP_-^2$. Gronwall applies as in RRS.

**Metric (line 149).** $\rho,p,|j|\le C_T$ uses only $\int X\,dL$ and the bounds on $r,w,L$. For $r_T\le r<2M'+d$ one has $\mathring m=M'$, so $e^{-2\mathring\lambda}\ge1-2M'/r_T$; for $r\ge2M'+d$ it is $\ge k_0$. With $|\dot\lambda|\le C_T$ at fixed $r$ this gives $\lambda\le C_T$ for $r\ge r_T$, and then $\lambda',\mu'$ are bounded.

**(2.2), line 152.** Correct, including the factor $\frac12$ in $p_T$ (which is $q$ in GRS (1.14)) and the term $-2\dot\lambda j$ outside the bracket. By hand: $\partial_tj=-\frac\pi{r^2}\iint w\dot r\,\partial_rf+\frac\pi{r^2}\iint\partial_w(w\dot w)f$ with
$$\partial_w(w\dot w)=-2\dot\lambda w-e^{\mu-\lambda}\mu'\Big(\langle v\rangle+\frac{w^2}{\langle v\rangle}\Big)+e^{\mu-\lambda}\frac L{r^3}\Big(\frac1{\langle v\rangle}-\frac{w^2}{\langle v\rangle^3}\Big),$$
$$\frac\pi{r^2}\iint\frac{w^2}{\langle v\rangle}\partial_rf=p'+\frac2rp-\frac\pi{r^2}\iint\frac{w^2L}{r^3\langle v\rangle^3}f .$$
The $w^2L/\langle v\rangle^3$ terms cancel and $\frac\pi{r^2}\iint\frac L{r^3\langle v\rangle}f=\frac2rp_T$.

**(2.3), line 154.** Correct: $\frac d{dt}j=\partial_tj+\dot rj'=\frac{e^{\mu-\lambda}}{\langle v\rangle}(j'w-p'\langle v\rangle)+\Xi$.

**All other coefficients bounded (line 155).** True. With $a=\dot r$, $b=\dot w$ as functions of $(r,w)$: $a_r$, $a_w$, $b_w$ contain only $\mu',\lambda',\dot\lambda$. $b_r$ minus the left side of (2.3) contains only $\mu',\lambda'$ and $m'=4\pi r^2\rho$, no $j'$ or $p'$. In $\frac d{dt}\widehat{\delta w}$ the derivative $\frac{dj}{dt}$ cancels, and what remains are the time derivatives of $r,\lambda,\langle v\rangle$ along the characteristic, which are bounded.

**Derivatives of $f$ (line 157).** Correct. $f(t,\cdot,\cdot,L)$ is $\mathring f(\cdot,\cdot,L)$ composed with a flow whose first derivatives are $\le C_T$ on the support, so the gradient is $\le C_TX(L)$ there and zero elsewhere; $\{r>2M'\}\times\mathbb R$ is convex, so this is a Lipschitz constant. $\partial_tf$ follows from the Vlasov equation because $\dot r,\dot w$ are bounded on the support. Only $\|X\|_1$ enters the bounds of $\rho,p,j$; $\sup X$ never appears. This is what makes $l<0$ possible.

*How checked:* by hand; symbolically with my own code (`h1_sec2_formulas.py`: (2.1), (2.2) as an exact $w$-derivative, (2.3), the linearised system, the cancellation in $\widehat{\delta w}$); the kernel inequalities at $4\cdot10^6$ random points for all sign combinations (`h2_momentum.py`, no violation); (2.2) numerically for a density with kinks in $(r,w)$ and the singular factor $(L-15)^{-0.4}$, with $\eta=0.67M'$ (`h6_lipschitz_identities.py`, relative error $4\cdot10^{-16}$).

## 2. Proof of Proposition 2.2 (lines 159–167)

**(2.4), (2.5).** Correct.
* *Near $r=2M'$.* In the form (2.1) the force contains $\lambda$ only through $e^{\mu\pm\lambda}$. For $r<r_1$ one has $j=p=0$, $m=M'$, $e^{\mu+\lambda}$ constant in $r$, and $e^{\mu-\lambda}=e^{\mu+\lambda}(1-2M'/r)$. So both right sides are Lipschitz, and their difference is $\le C(1+|w|)\|f_1-f_2\|_*$, up to $r=2M'$.
* *Characteristics outside the support of the other solution.* This is covered: the estimates hold for all $r>2M'$, $|w|\le C$, and the characteristics stay there because $|\dot r|\le1-2M'/r$ and $|\dot w|\le C(1+|w|)$. Only $L\le\Lambda$ occurs, since $z$ lies in one of the supports.
* *Supremum for a.e. $L$.* By (b) the null set of $L$ does not depend on $t$. The supremum of a function continuous in $(r,w)$ is a countable supremum, so it is measurable in $L$. $t\mapsto\|f_1(t)-f_2(t)\|_*$ is Lipschitz by (b), so Gronwall applies. The constant contains $\|X_2\|_1$.

**Mollification.** $\mathring f_n$ is smooth on all of $\mathbb R^3$, so its composition with $r=|x|$, $w=x\cdot v/|x|$, $L=|x\times v|^2$ is smooth for $x\ne0$ and has compact support in $(x,v)$. Extension by $0$ to $L<0$ does no harm, since convergence is only needed in $L^1$ in $L$. (1.3a) holds with $X_n=X*\bar k_n$, where $\bar k_n$ is the $L$-marginal of the kernel. The convergence $\|\mathring f_n-\mathring f\|_*\to0$ is right: for a.e. $L$ the values lie in the separable space of continuous functions supported in one fixed compact set, so $L\mapsto\mathring f(\cdot,\cdot,L)$ is Bochner integrable and translations are continuous. $2\mathring m_n<r$ holds for large $n$ because $1-2\mathring m/r$ has a positive minimum outside a neighbourhood of $2M'$ and $\mathring m_n=M'$ inside it. So $d,R_0,P_0,\Lambda,k_0,\|X_n\|_1$ are uniform in $n$.

**Limit in (a)–(d).** Correct. The a.e. convergence of a subsequence uses $X_n\to X$ in $L^1$, which is why that statement is needed and proved. $\lambda\in C^1$ follows from (1.2) for $\lambda'$ and from the integrated form of (1.3) with a continuous integrand for $\dot\lambda$.

**Uniqueness.** Proved in the stated class. The two solutions may even have different functions $X$ in (b). That the $C^1$ solution and, for locally Lipschitz $\Phi$, the shell itself are "the" solution (lines 135, 169) is also correct. For the shell, (c) follows from (b) by integration, and $f^\delta$ is constant along characteristics because $E\ge E^\delta$ for $L\ge L_0$, $r\in[s_{L_0},R^0_{\min}]$.

## 3. Proposition 2.1 and RRS (lines 118–124)

Quoted correctly. In the source: definition of $W(T,r_1)$; $m=m_\infty-4\pi\int_r^\infty$; Theorem 3.1 with the conditions $m_\infty-\int_{|x|\ge r}\!\int<r/2$ for $r\ge r_1$ and $\int_{|x|\ge r_1}\!\int<m_\infty$; Theorem 3.2 (continuation as long as the momenta are bounded); and the paragraph after it (global existence). Uniqueness is asserted in Theorem 3.1 for "regular" solutions ($\lambda\ge0$; $\lambda,\mu,\lambda',\mu'\in C^1$), and every $C^1$ solution as in line 122 is of this kind.

The restart works. $r_{\min}(0)-t\ge r_1+t$ holds exactly for $t\le d/4$, with strict distance of the matter because $|\dot r|<1$. $m=M'$ in the vacuum layer, so the Schwarzschild extension fits. $f(d/4)$ is again an admissible datum. The chain in line 123 bounds the step lengths from below on bounded time intervals. RRS only sketch the proof of their Theorem 3.1; I checked the statement, not that proof.

## 4. Item (d) in 1.2, and the data of GRS (lines 30–32, 50)

* **Shells with $\Phi$ locally Lipschitz or with ($\Phi$4), every $l>-\frac12$: yes, all in $\mathcal A(M)$.** For $r\ge R^0_{\min}$, $L>L_0$ the argument of $\Phi$ is $\le\alpha_*$ by (b), and $\Phi$ is Lipschitz on $(-\infty,\alpha_*]$ in both cases, since $\Phi=0$ on $(-\infty,0]$. $E\in C^1$ in $(r,w)$ with bounded derivatives on the bounded set $\{E\le E^\delta,\ r\ge R^0_{\min}\}$. $X(L)=C\delta(L-L_0)_+^l\mathbf 1_{L\le\Lambda}$ is integrable. One half-sentence is missing: the function must also be continuous across $r=R^0_{\min}$. It is, because by (b) $E\ge\frac{E^\delta}{E^0}\Psi_L(R^0_{\min})\ge E^\delta$ there for $L\ge L_0$, so $f^\delta(R^0_{\min},\cdot,L)=0$.
* **Data of GRS: yes.** The conditions around their (1.18) (label `eq:sing_2mr`) are exactly $\mathring f\ge0$, spherically symmetric, $C^1_c(\{r>2M\}\times\mathbb R^3)$, (1.18). Invariance under $SO(3)$ means dependence on $(r,w,L)$ only. $\partial_r$ at fixed $(w,L)$ is $\partial_{x_1}\mathring f-\frac{\sqrt L}{r^2}\partial_{v_2}\mathring f$, bounded on the support, so $X=C\mathbf 1_{L\le\Lambda}$ works. The remark after GRS Prop. 2.3 is quoted correctly ("e.g., $\Phi\in C^1(\mathbb R)$ and $l>1$").
* **The last sentence of (d) needs a condition:** $f^\delta+h$ is supported in $\{r>2M'\}$ only if $2M'<R^0_{\min}$ (automatic for $M'\le2M$, since $R^0_{\min}>4M$).

I recomputed the example with my own shell solver (`h4_constants.py`). For $l=-0.4$, $\delta=10^{-4}$ the $(r,w)$-gradient divided by $\delta(L-L_0)^l$ is bounded uniformly in $L$ (by $0.01$ in $r$ and $0.2$ in $w$), and $E=E^\delta$ at $r=R^0_{\min}$, $w=0$, $L=L_0$.

## 5. Do Sections 3–6 use only (a)–(d)? (claim in line 135)

Yes. The list:

| Lines | What is used | Do (a)–(d) suffice? |
|---|---|---|
| 177–178, (3.1) | $\mu',\lambda'$ exist, $\rho,p\ge0$, limits at infinity | yes, (c) |
| 179–180, (3.2) | $\partial_t$ of $1-2m/r$ | yes, $\lambda\in C^1$ (c) |
| 184 | $\dot q$ along a characteristic; right sides Lipschitz in $(r,q)$ | yes. $\lambda\in C^1$; $-\partial_rH$ contains $\lambda',\mu'$, which are Lipschitz in $r$ by (1.2), (1.3) and (c). (The reason is (c); (d) speaks of $(r,w)$.) |
| 184–186 | the flow preserves $dz$ | yes. $\partial_r\partial_qH$ and $\partial_q\partial_rH$ exist, are continuous and equal; Liouville's theorem holds for Lipschitz divergence-free fields |
| 189 | Casimirs, any measurable $C$ | yes. Only measure preservation and constancy of $f$; needs that characteristics can also be followed backwards inside $r>2M'$ (true, line 163) |
| 190 | $M_{ADM}$ | yes, (3.2) and (a) |
| 195–199, (3.3), (3.4) | change of variables at fixed $(t,r)$, $j(t,R)$ pointwise | yes, no derivative of $f$ |
| 202–208, Lemma 3.1 | $\frac d{dt}$ of $e^{\mp\lambda}$ and $\langle v\rangle$ along a characteristic | yes, (c), (d) |
| 210 | antisymmetry (Fubini at one $(t,r)$) | yes. Kernel bounded on the support, $f\le X(L)\in L^1$ |
| 214–216, (3.7) | time integral of (3.4); its two parts as sums over crossing particles | yes, but the reason must be given, see below |
| 216, remark in parentheses on the event horizon | maximal development, Section 7 | no; it uses more. It is only a remark and is used nowhere |
| 218–220 | data, not solutions; $f_1$ is again in $\mathcal A(M)$ if $f^\delta$ is | not applicable / yes |
| 228–231, (4.1) | integral of $(\mu+\lambda)'$ | yes, (c) |
| 235–244, Lemma 4.1 and consequence | $w(t)$ is $C^1$ in $t$; sign of $\dot w$ at zeros | yes, right sides continuous (c), (d) |
| 248–253, Lemma 4.2 | exit time measurable ($\mathcal G(s)$ is open), Fubini in $(s,z)$, change of variables by the flow, pair cancellation | yes. $\frac{d\varepsilon}{ds}$ is bounded on the support; (4.4) through (3.7) |
| 259–263, (4.5) and definitions | pointwise; finite integrals | yes |
| 272–275, (4.8) | $\frac d{dt}$ of integrals over $\tilde r>r(t)$; trace of $f$ on the sphere | yes. The new sentence in line 274 is correct. Independent proof below |
| 266–279, (4.6), (4.7) | chain rule for $\hat\theta$, $\beta$ | yes, all are $C^1$ in $t$; valid for every $L$ |
| 285–311, Lemma 4.4 | integration in $t$, total variation of $\tanh\hat\theta$ | yes |
| 319–335, Theorem A | measures of sets of particles at time $t$, $\limsup A_n$ | yes. The sets are Borel because the flow is continuous |
| 337–343, Corollary 1.2 | data only | yes. No constant depends on $X$ |
| 351–358, 384–392 | the shell only | – |
| 362–380, (6.4)–(6.5') | $m,m_0,\kappa\in C^1$ in $r$; Fubini | yes |
| 394–414, Lemma 6.3 | $f^g$ is only measurable; everything is pointwise a.e. | yes |
| 418–425, Lemma 6.4 | conservation of $\iint\mathcal C(f^g,L)dz$, (3.7), (6.4) | yes |
| 431–452 | inequalities at each $t$, no continuity argument; Lemma 6.5 uses only monotonicity of the shell | yes |

**(3.7) for Lipschitz flows.** For fixed $L$ let $\Theta(s,q)$ be the position at time $0$ of the particle that is at $(R,q)$ at time $s$. $\Theta$ is locally Lipschitz. If $\Theta$ is differentiable at $(s_0,q_0)$, follow the flow to time $s_0$: there the map is $(s,q)\mapsto(R,q)-(s-s_0)(\dot r,\dot q)+o(\cdot)$, with Jacobian of modulus $|\dot r|$. The flow from $0$ to $s_0$ preserves area, so comparing the areas of the images of small squares around $(s_0,q_0)$ gives $|\det D\Theta|=|\dot r|$ as well. The area formula applied to $\varepsilon f\mathbf 1_{\dot r<0}$ and $\varepsilon f\mathbf 1_{\dot r>0}$ gives (3.7), and shows that almost no particle touches the sphere with $\dot r=0$. Only (c) and (d) are used. (The classical change of variables is not available: the flow need not be differentiable on the null set $r=R$.) Numerical test with a force that has its kink exactly at $r=R$: `h8_flux_lipschitz.py`, agreement within the grid error $10^{-3}$.

**(4.8) from (2.2).** In moments, $\Pi=\int_{r(t)}^\infty4\pi s^2e^{2\lambda}j\,ds$. By (2.2), $\partial_t(e^{2\lambda}j)=-e^{\mu+\lambda}\big[p'+\frac2s(p-p_T)+\mu'(\rho+p)\big]$ almost everywhere. One integration by parts in $s$ ($p$ is Lipschitz) with $\mu'+\lambda'=4\pi se^{2\lambda}(\rho+p)$ gives $\dot\Pi=\mathcal F+4\pi r^2e^{\mu+\lambda}(p-uj)$. This confirms the first formula in (4.8) without antisymmetry, in exactly the regularity of the class. `h6_lipschitz_identities.py` confirms (4.8) and (4.6) numerically for the density of Section 1 above that is singular in $L$ (absolute error below $3\cdot10^{-16}$, terms of size $6\cdot10^{-4}$ to $3\cdot10^{-2}$).

**The theorems.** Theorem A, Corollary 1.2, Theorem B and Corollary 1.3 hold for all data in $\mathcal A(M')$. None of their constants depends on $X$, on the support or on $\sup f$.

## 6. Scope statements

* **Header, line 6.** Correct in substance. (1) "for fixed $L$, $f$ is Lipschitz continuous in $(r,w)$" leaves out that the bound and the Lipschitz constant must be integrable in $L$. That is a real part of (1.3a). (2) For $f^\delta+h$ one needs $f^\delta+h\ge0$. (3) Theorem C needs smooth data and gives its conclusions for $t\ge t_1$; the header does not say so (Section 10, item 4 does).
* **1.1, line 32.** "with (1.3a) the shells and their perturbations $f^\delta+h$ are included" is true only for $\Phi$ locally Lipschitz or ($\Phi$4). The reference to (d) repairs this only for a reader who looks it up.
* **Comment after Corollary 1.2, line 87.** Correct, also the density statement for other $\Phi$ (mollify; $\mathring f\ge0$ and $2\mathring m<r$ survive for a small enough change).
* **Section 10.** Items 1, 2, 3, 5 are accurate; I recomputed the numbers in item 1. Item 4: "A shell with a profile $\Phi$ that is not locally Lipschitz is not in this class" is not true as it stands. $\Phi$ may fail to be Lipschitz only outside the values its argument takes (e.g. at $\alpha=2$), and then the shell is in the class. Say "in general not".
* Nothing is claimed that is not proved.

## 7. Other remarks

* **Remaining Einstein equation.** Line 28 says that GRS (1.10) follows from (1.1)–(1.3). In the enlarged class $\mu''$ and $\ddot\lambda$ exist only almost everywhere, so a sentence is needed to show that Proposition 2.2 gives solutions of the Einstein equations. It is easy: after inserting (1.2), (1.3), GRS (1.10) is equivalent to (2.2), and $\dot\mu$ drops out (`h5_field4.py`); (2.2) holds a.e. by (b) and (d).
* **Small changes elsewhere in the diff.** All correct: the remark on the event horizon (216), "$\delta_B\le1$" (431), the norms for $\mathsf g,\mathsf k$ (478), "outgoing null matter of energy $\eta$" and $2\eta/(r-2m)$ (578, follows from (4.6)), "last two lines" (580), the author name Kumar (604), the remark on GRS Prop. 2.3 (643), Appendix B. The numbers in the new row "small" and in line 593 agree with `solution/data/summary_small.txt`.
* **Line 591, "chosen at random".** According to `run_tests.py` the kicked particles are drawn from the third of the macro-particles with the smallest weights: 53 of 12960 macro-particles, which carry $8\cdot10^{-5}$ of the particle number.
* **Undefined at first use.** $\tilde f$, $\tilde w$, $\tilde L$, $d\tilde v$ and the word "partner" appear in Section 2 (lines 144–147) but are defined only in Lemma 3.1 (line 202).
* **Notation used twice.** $d$: distance (122), lower bound of it (139), integral in (1.9) (339). $p_0$: pressure of the shell (50, 358, 375) and marginally trapped sphere (464 ff.). $r_1$: 120–122, 163 and 368.
* All equation tags and references to lemmas and sections resolve; all GRS numbers quoted agree with the source (`h3_grs_numbering.py`, `h7_refs.py`).

---

## Required corrections

**Serious:** none.

**Minor**

1. *Line 216, (3.7).* Add the reason in the present regularity, e.g.: "For fixed $L$ the map from $(s,q)$ to the position at time $0$ of the particle that is at $(R,q)$ at time $s$ is locally Lipschitz, and since the flow preserves $dr\,dq$ its Jacobian has modulus $|\dot r|$ almost everywhere; so (3.7) follows from (3.4) by the area formula."
2. *Line 169 (or 28).* Add: "By (b) and (d) (2.2) also holds almost everywhere. It is equivalent to GRS (1.10), so this equation holds almost everywhere too."
3. *Line 50, last sentence.* Add the condition $2M'<R^0_{\min}$ (e.g. $M'\le2M$).
4. *Line 50, proof of (d).* Add that $E\ge E^\delta$ at $r=R^0_{\min}$ for $L\ge L_0$ by (b), so $f^\delta$ is continuous, hence Lipschitz, across $r=R^0_{\min}$.

**Wording**

5. *Line 6.* "… Lipschitz continuous in $(r,w)$, with a bound and a constant that are integrable in $L$ (condition (1.3a))"; add $f^\delta+h\ge0$; say that Theorem C is for smooth data. Mention the integrability in line 624 as well.
6. *Line 32.* "… the shells with locally Lipschitz $\Phi$ (or with ($\Phi$4)) and their perturbations …".
7. *Line 624.* "… is in general not in this class".
8. *Line 184.* Refer to (c): $\lambda',\mu'$ are Lipschitz in $r$. Name Liouville's theorem for Lipschitz divergence-free fields.
9. *Line 133, (d).* "Characteristics through every point exist, forwards and backwards, for all $t\ge0$ …"; the backward direction is used in lines 163, 189, 251.
10. *Line 161.* The constants also depend on a bound for $\lambda$ on $r\ge r_1$. (c) contains no such number; uniformity in $n$ comes from Lemma 2.3.
11. *Line 137.* The bounds depend on the data also through $k_0$. *Line 141:* only the lower bound for $r$ was shown above; $r\le R_0+T$ follows from $|\dot r|\le1$.
12. *Lines 144–152.* Define $\tilde f,\tilde w,\tilde L,d\tilde v$ and "partner" here. Give the one-line formula for $\partial_w(w\dot w)$, so that (2.2) can be followed without the script.
13. *Line 591.* Replace "chosen at random" by "drawn at random from the lightest third of the macro-particles".
14. *Notation.* Rename one of the uses of $d$ and of $p_0$.

---

## What I checked, and how

* By hand: all of Section 2; item (d) in 1.2; the comment after Corollary 1.2; every step of Sections 3–6 with respect to the regularity used (table in Section 5); the constants in Lemma 4.4 and Section 5; the reworded passages in 3.4, 7.1, 8, 9, 10 and the appendices.
* With my own code (`scratch/review_H/`): (2.1)–(2.3) and the linearised system (`h1`), kernel inequalities (`h2`), GRS numbering (`h3`), constants, shell masses and class membership for $l=-0.4$ (`h4`), GRS (1.10) (`h5`), (2.2), (4.6), (4.8) for a Lipschitz density singular in $L$ (`h6`), references (`h7`), flux formula for a Lipschitz flow (`h8`), delimiters and repeated words (`h9`).
* A copy of `check_identities.py`: 34 checks, all pass, as stated in line 562.
* Sources: GRS Sections 1.1, 2.1, 2.2, 4.1 and Theorem 7.1; RRS completely; the quotations from 2305.02098, 2612.26846, 2612.29428, 2609.14755.

**Not checked:** the proofs in RRS and GRS; the proofs in Sections 7.2–7.5 (unchanged since the last version; read, not re-derived); the evolution runs (I compared the text with the stored output and did not rerun them); the novelty search.
