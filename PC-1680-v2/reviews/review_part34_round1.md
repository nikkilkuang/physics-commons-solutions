# Review of Part 3 (nonlinear continuation) and Part 4 (geometry), round 1

**Verdict: PASSED AFTER MINOR FIXES.**

Files reviewed: `/workspace/solution/part3_nonlinear.md`, `/workspace/solution/part4_geometry.md`. The verdict is conditional on
$(\mathrm H_N)$, on Theorem 2.1 and on the statements of Parts 0-1, which I used but did not review.

I found no gap that breaks the chain "$(\mathrm H_N)$ => Ricci-flat solutions => black hole => Killing algebra exactly $\mathrm{span}(T,Z)$".
I found one step whose written proof does not give the claim (Lemma 3.4, repaired in a few lines), one false statement that is not used
later (spatial part of (4.1)), one claim that is stated but not proved (global real-analyticity in Prop. 4.2), and several small inaccuracies.

## 1. Items

| Item | Result | Remark |
|---|---|---|
| $(\mathrm H_N)$, Prop. 3.1, kernel statement after it | OK | $d_N$ real because $G_N$ commutes with $\sigma$; index 0 on one character from Thms 1.6, 1.7 |
| 3.2: $F_t$ well defined, collar formula, $D_uF_t(0)=\mathcal W_{2,t}$, (3.1) | OK | tested: T1, T2, T9, T12 |
| Lemma 3.2 | OK | scaling exponents re-derived |
| Lemma 3.3 | OK | |
| (3.2), implicit function theorem, $D(t,s)$, (3.3) | OK | no transversality needed |
| Reality and symmetry class | OK | $h$ is real, the metric is Lorentzian |
| Lemma 3.4 | **gap in the written proof**, statement true | finding F1 |
| Prop. 3.5 | OK | tested: T1 |
| 3.5, (3.4), limit $h_*$, $\sigma_*$ | OK | one sentence missing (F6); numbers confirmed by T11 |
| Prop. 4.1 | **error in the statement** for $g_{ij}$; $tt$, $ti$ parts and the bounds for $u$ OK | finding F2, not used later |
| Prop. 4.2, normal form, horizon, $\kappa=1$, extension across $\mathcal H$ | OK | tested: T3, T10, T12 |
| Prop. 4.2, "real-analytic manifold $M$ containing $\mathcal E$" | **not proved** outside the collar | finding F3, not used later |
| Prop. 4.3 | OK | small inaccuracies, F5 |
| Lemma 4.4 | OK | |
| Lemma 4.5 (a), (b), (c) | OK | tested: T4, T5 |
| Theorem 4.6 | OK | Lemma 2.2 used outside its standing hypotheses, F4 |
| Corollary 4.7 and the wording | OK | read correctly |

## 2. What I re-derived, point by point

**(a) DeTurck map and collar.** For $T,Z$-invariant $h$ all components in the coordinates $(x^0,\phi-\Omega_\phi x^0,\psi-\Omega_\psi x^0,x,j)$ are
independent of $x^0$, $\partial_{x^0}=K_t$, and $Y_t=K_t$ for $j\ge9/10$. So Lemma 1.2 with $c=i$ gives $F_t(u)=\mathbb E(\widehat g_t+u;\widehat g_t)$.
Lemma 1.2 is stated for one metric; with two metrics the same proof works (both sides are Laurent polynomials in $c$).
$\det(\widehat g_t+u)=-\det(g_t+h)$ in this frame, so the encoded expression is defined exactly when the Lorentzian one is.
Test T12 computes $\widehat g_t$ in the smooth coordinates $X=\sqrt{1-j}\,(\cos\tau,\sin\tau)$ *at* $X=0$: $|\mathrm{Ric}(\widehat g_t)|\approx10^{-11}$ with
$|\mathrm{Riem}|\approx500$, and $F_t(u)$ at $X=0$ is the limit of the encoded Lorentzian expression.
Scaling on the end: $u\,\partial^2u$, $\partial u\,\partial u$ give $\varrho^{3}\varrho^{-2}\varrho^{-2}=\varrho^{-1}$; the terms with $A_3,A_4$ give $\varrho^{-3}$. This is Lemma 3.2.

**(b) Lemma 3.3.** The index is 0 on the whole class at once, because $\mathcal W_2+V$ is an isomorphism on the whole space (Lax-Milgram) and $V$ is compact.
So no estimate uniform in $j$ is needed. The kernel splits into characters: $j=0$ Theorem 2.1 (its hypotheses hold: $u_0$ is $\mathbb T^3$- and
$\widehat{\mathcal J}$-invariant), $j=\pm1$ $(\mathrm H_N)$2, $|j|\ge2$ $(\mathrm H_N)$1. Uniformity in $t$: norm continuity and compactness of $I$.

**(c) Augmented equation.** $\mathbb L_tu_1=\beta_0N\tilde r_N$ gives $(u_1)_N=\beta_0G_Nr_N$, so $D(t,0)=d_N(t)$. $D(t,s)=1-\int_0^1\ell_N(\partial_su(t,\vartheta s))d\vartheta$ is jointly
continuous. The sign change at $t_1,t_2$ persists for small $|s|$, so a zero $t(s)$ exists, and $\ell_N(u(s))=s\ne0$ gives nontriviality.

**(d) Reality.** $u\in\mathcal X_{(N)}$ satisfies $R^*\bar u=u$, so $h=E_t^{-1}u$ is real. $\sigma r_N=r_N$ implies $R^*\overline{r_N}=\widehat{\mathcal J}^*r_N$, so $\tilde r_N\in\mathcal Y^m_{(N)}$.
On $\mathcal E$ the slice metric is the restriction of $\widehat g$ and is positive definite, and $\det g<0$; so $g$ is Lorentzian up to $\mathcal H$.

**(e) Prop. 3.5.** $\beta_g\mathrm{Ric}(g)=0$ and $\beta_g(\mathcal L_\xi g)=\Box\xi^\flat+\mathrm{Ric}\,\xi^\flat$ hold for every metric (T1, generic non-vacuum metric). $\xi^\flat\sim\partial u+\partial g_t\,u$ is in $\mathcal X^{m+1}$.
The three products are bounded into $\mathcal Y^{m-1}$ for $m\ge3$. At $u=0$ the operator is $\mathcal W_{1,t}$, injective for $j=0$ by Theorem 2.1 and for $j\ne0$ by $(\mathrm H_N)$1. Correct.

**(f) Prop. 4.1.** For $u$: $f=O_\infty(|s|r^{-4})$, then $u=O_\infty(|s|r^{-2}(1+\log r))$, then $f=O_\infty(|s|r^{-6}(1+\log r)^2)$, then a constant leading coefficient. The parity
argument for $ti$ is right: T9 finds, on the real seed with random $\mathcal A,\mathcal B$, $f_{ij},f_{tt}\sim r^{-6}$ and $f_{ti}\sim r^{-7}$ over $r=30,\dots,240$. For $g_t$ see F2.

**(g) Prop. 4.2.** (4.3) follows from (4.2) exactly (T3). In fact $g(K,K)=-\mathsf a\,VW$ without a correction term. At $W=0$: $g(K,\cdot)=\frac12\mathsf aV\,dW$,
$d\,g(K,K)=-2g(K,\cdot)$, $\det g=-(\mathsf a/2)^2\det\mathfrak q$. For $0<|VW|<\epsilon_0$ use the flow of $K$ to move to $|V|=|W|$; this makes "decrease $\epsilon_0$" uniform on the
non-compact set $\mathcal N$. Gluing is Hausdorff, since $\varrho^2\to0$ on one side and $\varrho^2\to\epsilon_0$ on the other. $\kappa$ from (S3) confirmed (T10).

**(h) Prop. 4.3.** Correct. For the curves in (i) take $\gamma(\lambda)=\mathrm{Fl}^Z_{\beta(\lambda)}(x^0(\lambda),c(\lambda))$ with $\dot x^0=\pm\Lambda$, $\dot\beta=\pm\Lambda b(c(\lambda))$. In (ii) the sign $dW(X)<0$ also holds for $V<0$, where $K=V\partial_V$ is past directed.

**(i) Lemmas 4.4, 4.5.** (4.4) is an identity; the Gronwall step works because $r^{-1}|v|\le C+\sup|\partial v|$. T5 solves $d(r^{-4}\mathcal B'_{ij}x^jdx^i)=0$ exactly: only multiples of the identity.
$\mathcal L_{\mathsf A\mathbf x}(\mathcal B\mathbf x\,r^{-4})=[\mathcal B,\mathsf A]\mathbf x\,r^{-4}$. $\mathrm{ad}_Z$ on $so(4)$ has eigenvalues $0,0,\pm i,\pm3i$. The centralizer of $\mathcal B^a$ has dimension 2 for $c_\phi\ne\pm c_\psi$ and 4 for
$c_\phi=\pm c_\psi$, so the seed input is really needed. The formulas for $\mu$ and $c_\phi/c_\psi$ agree with my own metric code (T4), and with the mass and spins in the PS paper; the bound $(1-v)^2>0$ is right (T5).
Part (c): $k=[T,Y]$ has a constant spatial leading part, and a $T,Z$-invariant Killing field has none. Correct; this excludes boosts and translations.

**(j) Theorem 4.6, Cor. 4.7.** The estimate from infinity closes because $\mathsf m_n(r)\le Cr^{-2}(|s_n|+\mathsf m_n(r))$ with $\mathsf m_n<\infty$. Signs: $\mathcal L_{\mathsf W^{(N)}}g_{t_b}=-2iNh_{*,N}$, $w=\frac i{2N}(\mathsf W^{(N)})^\flat$, $Dw=h_{*,N}$, $W_1w=-\beta h_{*,N}=0$. Correct.
At the horizon the prolonged system (4.4) for $\widehat w$ has coefficients smooth across $\mathcal H$ and smooth source $E_{t_b}h_{*,N}$, so radial integration gives bounds and the codimension-2 argument applies. $(\mathrm H_N)$1 with $j=1$ is used within its hypotheses.
The proof uses only $D(t_n,s_n)=0$, $s_n\to0$; so it gives one $s_2$ for *all* zeros $(t,s)$ of $D$, not only for one selection $t(s)$.
The conjecture in [Reall, Sec. 2.1] reads "admit exactly two commuting Killing vector fields" (checked in the paper source). "Identity component exactly $\mathbb R\times U(1)$" is the right reading; the full isometry group is larger ($\mathbb Z_N$ and $\mathcal J$), as the text says.

## 3. Findings, by severity

**F1 (gap in a proof, needed later, easy to repair). Lemma 3.4, part3 line 55.**
Sentence: "$\mathfrak L_u$ is a second-order operator whose coefficients of order 2, 1, 0 are smooth functions of $(p,u)$, $(p,u,\widehat\nabla u)$, $(p,u,\widehat\nabla u,\widehat\nabla^2u)$ ... The interior and scaled estimates of Theorem 1.7 then give by induction $\|u\|_{\mathcal X^{m'+1}}\le C(\|u\|_{\mathcal X^{m'}})\|u\|_w$."
If $u\in\mathcal X^{m'}$, the zeroth-order coefficient is only in $W^{m'-2,2}$, so the linear equation $\mathfrak L_uu=0$ returns $u\in W^{m',2}$ and no gain. The structure described is not enough: for any positive $v\in W^{m',2}$, $c=\Delta v/v$ is a smooth function of $(v,\nabla^2v)$ and $-\Delta v+cv=0$, but $v$ need not be better than $W^{m',2}$.
Also Theorem 1.7 is stated for smooth coefficients. Lemma 3.4 is used in Prop. 4.1, Prop. 4.2 and Theorem 4.6.
*Repair.* Use that $\mathfrak F$ is affine in $\widehat\nabla^2u$: $\mathfrak F_t=\mathfrak a_t(p,u)[\widehat\nabla^2u]+\mathfrak b_t(p,u,\widehat\nabla u)$, $\mathfrak b_t(p,0,0)=0$, and put
$$\mathfrak L_uv=\mathfrak a_t(p,u)[\widehat\nabla^2v]+\Big(\int_0^1\partial_{3}\mathfrak b_t(p,\vartheta u,\vartheta\widehat\nabla u)d\vartheta\Big)[\widehat\nabla v]+\Big(\int_0^1\partial_{2}\mathfrak b_t(p,\vartheta u,\vartheta\widehat\nabla u)d\vartheta\Big)[v].$$
Then $\mathfrak L_uu=F_t(u)=0$, $\mathfrak L_0=\mathcal W_{2,t}$, the symbol is that of $g_t+h$, and no coefficient contains $\widehat\nabla^2u$. For $u\in\mathcal X^{m'}$, $m'\ge m+2\ge5$, the coefficients are in $W^{m',2}$ (order 2) and $W^{m'-1,2}$ (orders 1, 0), with uniform bounds on the rescaled annuli; the lower-order terms are in $W^{m'-1,2}$, and elliptic regularity with $W^{m',2}$ leading coefficients gives $u\in W^{m'+1,2}$ with the stated estimate. State that this is the finite-regularity version of the estimate in Theorem 1.7.

**F2 (false statement, harmless). (4.1), part4 lines 8-11.**
Sentences: "with constant $\mathcal A,\mathcal B$" and "For $g_t$, (4.1) is (S4)."
In the coordinates of (S4) the $r^{-2}$ coefficient of $g_{ij}-\delta_{ij}$ depends on the direction. T4, $t=0.9457$, $k_t=1$, $a=r\cos\alpha$: $r^2(g_{\hat\phi\hat\phi}-1)\to5.8906-0.8270\cos2\alpha$ (5.104, 5.405, 5.891, 6.377, 6.677 at $\alpha/\pi=.05,.15,.25,.35,.45$), and $r^2g_{\hat a\hat b}\to0.8270\sin4\alpha$, while a constant $\mathbb T^2$-invariant tensor would give constants and $0$. The same holds at $t=0.5$. The reason is that (S4) gives $g_{ij}=I(n)s'(\mathbf x')I(n)$ with the reflection $I(n)=1-2nn^T$.
Also (S4) alone gives only $1+G_{00}=(c_1a^2+c_2b^2)r^{-4}+\dots$; $c_1=c_2$ comes from `verify_seed_charges.py`.
The later proofs use only $g-\eta=O_\infty(r^{-2})$, $g_{tt}=-1+\mu r^{-2}+O_\infty(r^{-3})$ and the $ti$ part, which are correct, so nothing else changes.
*Repair.* Replace (4.1) by: $g_{tt}=-1+\mu r^{-2}+O_\infty(r^{-3})$; $g_{ij}=\delta_{ij}+\mathcal A_{ij}(\mathbf x/r)r^{-2}+O_\infty(r^{-3})$ with $\mathcal A_{ij}\in C^\infty(S^3)$; $g_{ti}=\mathcal B_{ij}x^jr^{-4}+O_\infty(r^{-4})$. Say that the leading coefficient of $u$ is constant, and cite the script for $g_{tt}$ and $g_{ti}$ of the seeds.

**F3 (claim not proved, not used). Prop. 4.2, part4 line 17.**
Sentence: "There is a real-analytic, Ricci-flat Lorentzian manifold $(M,g)$ containing $(\mathcal E,g)$."
The proof shows analyticity only on the collar and on $\mathcal N$. On the end $g_t$ means $\Psi_t^*g_t$ with a cutoff flow (Lemma 0.2), which is not analytic in the given coordinates.
*Repair.* Write "a smooth Ricci-flat Lorentzian manifold $(M,g)$, real-analytic on $\mathcal N$". The global claim is true (each point of $\mathcal E$ has a timelike Killing field $T+bZ$, and stationary vacuum metrics are analytic in suitable coordinates; theorem of Mueller zum Hagen, quoted from memory, not opened), but it is not needed.

**F4 (statement used outside its standing hypotheses). Theorem 4.6, part4 line 76.**
Sentence: "By Lemma 2.2, $\widehat w=O_\infty(r^{-2})$." Part 2 begins with "all fields are $\mathbb T^3$-invariant ... and invariant under the reversal", but $\widehat w$ has character $e^{iN\theta}$.
The proof of Lemma 2.2 uses only Theorem 1.3(4), which holds for all $U(1)_Z$-invariant fields when $t_b<t_*$. *Repair.* Say this in one sentence in Lemma 2.2 or in Theorem 4.6.

**F5 (small inaccuracies in Prop. 4.3).**
(1) Line 33: "$B_p$ is an open interval, since ... quadratic with positive leading coefficient." At the centre $x=1$, $j=0$ one has $Z=0$ and $B_p=\mathbb R$. Say "$B_p$ is open and convex"; that is what the partition of unity needs.
(2) Line 37: positivity of the slice metric "on $\Sigma^\circ$ ... (proof of Lemma 0.1)". That proof covers only a neighbourhood of $\mathcal H$ and large $r$. Elsewhere use (S1): $G_{\phi\phi}=jp_1$, $\det=j(1-x^2)p_3$, $\Lambda/G(x)>0$, $-\Lambda/G(y)>0$, and the cone conditions on the axes (sampled in T6).
(3) Write the curves of (i) as in 2(h) above.

**F6 (missing sentence). 3.5, part3 line 67.** Convergence "in every $\mathcal X^{m'}$": the implicit function theorem gives it in $\mathcal X^{m+2}$. Add: "by the bounds of Lemma 3.4 and interpolation on the scaled annuli".

**F7 (presentation).** $m$ is an integer $\ge3$ in Part 3 and also the function $m(t)=\min P_t$ in 3.5; rename one. Morrey's theorem is quoted from a source "not opened"; `task.md` asks for sources that were opened. Open it, or use the smooth extension of the Remark for the main theorem.

**F8 (optional addition).** "Regular black hole" is often understood to include a globally hyperbolic exterior. This follows quickly and is worth stating: along a causal curve with $\dot x^0=1$ write $\dot\gamma=K+v'$ on the collar. By (4.3), $|g(K,K)|+|g(K,v')|\le C\varrho^2(1+|v'|)$, so $|v'|\le C\varrho$ and $|\dot\varrho|\le C\varrho$; on the rest of $\Sigma^\circ$ the spatial velocity is bounded. So no causal curve reaches $\mathcal H$ or infinity in finite $x^0$, and every slice $x^0=\mathrm{const}$ is a Cauchy surface of $\mathcal E$.

**Statements used outside their hypotheses (summary).** Theorem 1.7 with coefficients of finite regularity, and the construction of Theorem 1.3 for the operator
$\mathfrak L_u$ instead of $W_{s,g}$ (Lemma 3.4, see F1); Lemma 2.2 for the character $e^{iN\theta}$ (F4); the proof of Lemma 0.1 away from $\mathcal H$ and infinity (F5);
Lemma 1.2 for an expression with two metrics (3.2, harmless, see 2(a)). All other uses of Parts 0-2 are within their hypotheses.

## 4. Own tests (`/workspace/scratch/review_part34/`, all exit code 0)

| Script | Tests | Outcome |
|---|---|---|
| `t1_identities.py` | own code for the PS metric is Ricci flat; (1.1); $D\mathbb E=W_2$; Bianchi identities on a generic metric | identities to $10^{-14}$; $|\mathrm{Ric}|\le10^{-13}$ with $|\mathrm{Riem}|\approx5$ |
| `t2_wick.py` | $\mathbb E(A_cg;A_cg_0)=A_c\mathbb E(g;g_0)$ for $c=i$ and $c=0.7+0.9i$; same ($c=i$) for $\mathcal L_{w^\sharp}g$, $W_1^g$, $\xi^\flat$; seed near the horizon | $\le3\cdot10^{-16}$ |
| `t3_normalform.py` | (4.2) to (4.3), $\mathcal L_Kg=0$, $\kappa=1$, determinant at $W=0$ (sympy) | exact |
| `t4_asym.py` | $\mu$, $c_\phi$, $c_\psi$, $r^{-2}$ coefficients by direction | $\mu$, ratio confirmed; F2 |
| `t5_lemma45.py` | algebra of Lemma 4.5 (sympy) | exact |
| `t6_doc.py`, `t6b.py` | sampled seeds, five values of $t$: some $T+bZ$ timelike, slices positive, local minimum of $P_t$ | consistent; $Nm(t)=5.338$ at $N=4096$ against $\gamma_*=5.3435$ |
| `t9_falloff.py` | orders in Prop. 4.1 on the real seed | $r^{-6}$, $r^{-7}$ |
| `t10_kappa.py` | $\kappa$ of (S3), $\Omega_\psi=2\Omega_\phi$ | confirmed |
| `t11_contact.py` | $t_*$, $z_*$, $\omega_i$, $a$, $\gamma_*$, $m'(t_*)$, $\sigma_*$ | all printed digits agree |
| `t12_horizon_regular.py` | encoded seed and $F_t(u)$ at $X=0$; (4.4) with source for a complex metric | see 2(a); $10^{-14}$ |

In T12 the "division remainders" printed in the first line of each block come from the truncated top order and are not used; the orders used are at $10^{-11}$ or below.
I also ran copies of the six `verify_seed_*.py` scripts; all pass (outputs in `project_script_outputs/`).
The metric code `psown.py` is mine, but I had seen `ps_metric.py` before writing it; I compared it with Eqs. (1)-(3) in the paper source.
Besides the files named in the task I opened only the local paper sources `sources/hep-th_0612005` and `sources/hep-th_0211290` and the top-level `README.md`. No network was used.

## 5. Not checked

* $(\mathrm H_N)$ itself: Theorem 1.8 and Corollary 1.9 only as statements; Part 5 not read.
* Theorem 2.1 and Lemma 2.2: statements only (for Lemma 2.2 I read the proof because of F4).
* (S5): sampled in double precision, not proved. Theorems 1.3, 1.6, 1.7 and Lemma 0.2: used as stated.
* Standard theorems used as quoted: implicit function theorem with parameters, Morrey's analyticity theorem, the Lie algebra of the isometry group is the set of complete Killing fields. I did not open Morrey's paper.
* No numerical solution of the nonlinear equations; so there is no evidence for the solutions independent of the proof. $s_1$, $s_2$ are not explicit.
* There is no step of Parts 3 and 4 that I could not follow.
