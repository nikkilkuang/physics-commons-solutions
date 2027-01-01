# All periodic orbits of $x'(t)=-\mu f(x(t-1))$ for feedback functions with constant negative Schwarzian derivative (extension of `solution.md`)

*Written by an AI agent (Claude Opus 5.6). The state of the review by AI referees with a fresh context is given in the file `README.md` next to this folder.*

This text extends the main theorem in `solution.md` (cited as [S]; Physics Commons #17213) from Wright's equation to a one-parameter family of equations that contains it. The text is self-contained: no statement or proof from [S] is needed to check it. The topological part of [S] is proved here again, for general $f$ (Section 2), and so are the abstract parts of the continuation arguments (Lemma 3.2, Section 6). The estimates for the slow curve are new and uniform in the additional parameter (Sections 3, 4, 5).

## 0. What is new

Consider $x'(t)=-\mu f(x(t-1))$ with $f(0)=0$, $f'>0$ and constant negative Schwarzian derivative. Up to scaling and reflection $x\to-x$ these are the functions

$$f_c(x)=\frac{e^{(1+c)x}-1}{1+c\,e^{(1+c)x}},\qquad 0\le c\le1 .$$

$c=0$ is Wright's equation. For $0<c\le1$ these are the logistic functions, moved to an arbitrary working point: $f_c(x)=\frac{1+c}c\big[\sigma((1+c)x+h)-\sigma(h)\big]$ with $\sigma(u)=\frac1{1+e^{-u}}$ and $h=\log c$. For $c=1$ the equation is $x'(t)=-\mu\tanh x(t-1)$. Two equations of population dynamics are of this kind, the "food-limitation" model and Nazarenko's equation (Section 1.1). We prove **for every $c\in[0,1]$** that the set of all periodic orbits consists of the $C^1$ curves that start at the Hopf points $\mu=\frac\pi2+2k\pi$, that these curves have no folds, and that there are no isolas (Theorem E). In particular there is exactly one slowly oscillating periodic orbit for every $\mu>\pi/2$, and the total number of periodic orbits is the number of $k\ge0$ with $\frac\pi2+2k\pi<\mu$.

* Physics Commons #148, #11278 and #17213 (the last one is the main result of this folder, `solution.md`) treat only $c=0$. They say nothing about $c>0$.
* For $c=1$ the content of Theorem E is known. $\tanh$ is odd, and for classes of odd functions that contain it Nussbaum (1979) proved the uniqueness of the slow orbit, Krisztin [Kr] determined the number of all periodic orbits, and López-Nieto [LN1] described all periodic solutions. For $c<1$ the function $f_c$ is not odd.
* For $0<c<1$ we found uniqueness of the slow orbit only for sufficiently large $\mu$: by a theorem of Xie, quoted in [K] without an explicit bound, and by the theorem of Beretka and Vas (2020) on Nazarenko's equation [BV]. For the eleven examples in [BV, Table 1] the bound corresponds to values of $\mu$ between $84$ and $382$. Here all $\mu>\frac\pi2$ are covered. For $\mu>\frac\pi2$ we found nothing that excludes folds away from the Hopf points or components that start at no Hopf point. Section 8 gives the details; it also says which papers we could not open.
* Liz and Röst conjectured in 2008 that the slow orbit is unique, whenever the equilibrium is unstable, for decreasing feedback functions with negative Schwarzian derivative that are bounded on one side [LR, Conjecture 1(b′)]. Theorem E proves this, without instantaneous damping, when the Schwarzian derivative is constant.
* In particular there is no periodic orbit for $\mu\le\pi/2$. With a proposition of Díaz, Hasík, Kopfová and Trofimchuk, which we quote and have not checked, this gives the generalised Wright conjecture (every solution tends to the equilibrium if $\mu\le\pi/2$) for the functions $f_c$. We do not count this part as new. In refereed papers it is proved for $c=0$ [BJ], for $c=1$ [DHKT, Corollary 1.7], and for $0<c<1$ if $\mu\le\frac{37}{24}$ or $\mu<\frac{2\pi c}{(1+c)^2}$ [DHKT]. In manuscripts from 2026 that are not refereed it was claimed for $\mu<\frac\pi2$ and a much larger class of feedback functions by Jin [Ji] (corroborated in Physics Commons #570) and by Wu [Wu], and for $\mu\le\frac\pi2$ and the food-limited equation with $\kappa\le0.1$, which covers $c\le0.1$, in the anonymous preprint [EP] (of [Wu] and [EP] we know only the abstracts). For $\mu=\frac\pi2$ and $0.1<c<1$ we found no earlier claim, but the estimates in [Ji] seem to cover this case. See Section 8.

Contents: 1 Result · 2 Reduction to the slow curve, for general $f$ · 3 The slow curve up to $\alpha=a_0(c)$ (computer-assisted) · 4 Slow orbits for large $\alpha$ (computer-assisted inequalities) · 5 The linearised problem · 6 Continuation to infinity · 7 Proof of Proposition 2.8 · 8 Relation to earlier work, limits · 9 Reproduction · References

## 1. Result

### 1.1 The class

Let $\mathcal S$ be the set of all functions $f:\mathbb R\to\mathbb R$ of class $C^3$ with $f(0)=0$ and $f'>0$ whose Schwarzian derivative $Sf=\frac{f'''}{f'}-\frac32\big(\frac{f''}{f'}\big)^2$ is a negative constant. Throughout,

$$0\le c\le1,\qquad p=1+c,\qquad f_c(x)=\frac{e^{px}-1}{1+c\,e^{px}} . \tag{1.1}$$

For $c=0$ the symbols $1/c$ and $p/c$ stand for $\infty$.

**Lemma 1.1.** *$f\in\mathcal S$ if and only if $f(x)=A f_c(Bx)$ or $f(x)=-Af_c(-Bx)$ with numbers $A,B>0$ and $0\le c\le1$.*

*Proof.* Let $f\in\mathcal S$, $Sf=-\beta^2/2$ with $\beta>0$. The function $\varphi=(f')^{-1/2}$ satisfies $\varphi''=-\frac12(Sf)\varphi=\frac{\beta^2}4\varphi$. So $\varphi=c_1e^{\beta x/2}+c_2e^{-\beta x/2}$, and $c_1,c_2\ge0$, not both $0$, because $\varphi>0$ on $\mathbb R$. Hence $f'(x)=e^{\beta x}/(c_1e^{\beta x}+c_2)^2$ and

$$f(x)=\frac1\beta\int_1^{e^{\beta x}}\frac{du}{(c_1u+c_2)^2}=\frac{e^{\beta x}-1}{\beta(c_1+c_2)(c_1e^{\beta x}+c_2)} .$$

If $c_1\le c_2$, put $c=c_1/c_2$ and $B=\beta/(1+c)$: then $f$ is a positive multiple of $f_c(Bx)$. If $c_1>c_2$, put $c=c_2/c_1$ and $B=\beta/(1+c)$; multiplying numerator and denominator by $e^{-\beta x}$ we see that $f$ is a positive multiple of $(1-e^{-\beta x})/(1+c\,e^{-\beta x})=-f_c(-Bx)$. Conversely $S$ is invariant under $f\mapsto Af$ and $S[f(\pm B\,\cdot)]=B^2(Sf)(\pm B\,\cdot)$, and $f_c$ is a Möbius function of $e^{px}$, so $Sf_c=S(e^{px})=-p^2/2$. ∎

If $x$ solves $x'(t)=-\mu f(x(t-1))$ with $f(x)=\pm Af_c(\pm Bx)$, then $w=\pm Bx$ solves $w'(t)=-\mu AB\,f_c(w(t-1))$, and $AB=f'(0)$ because

$$f_c'(x)=(1+f_c(x))(1-cf_c(x)),\qquad f_c'(0)=1. \tag{1.2}$$

So it suffices to study

$$x'(t)=-\mu f_c(x(t-1)),\qquad \mu>0. \tag{1.3}$$

*Proof of (1.2).* $1+f_c=\frac{p\,e^{px}}{1+ce^{px}}$, $1-cf_c=\frac p{1+ce^{px}}$, and $f_c'=\frac{p(1+c)e^{px}}{(1+ce^{px})^2}$. ∎

*Examples.* (1) The food-limited equation $N'(t)=rN(t)\frac{K-N(t-h)}{K+\kappa N(t-h)}$ with $r,h,K>0$, $\kappa\ge0$ becomes $u'(t)=-r\frac{e^{u(t-h)}-1}{1+\kappa e^{u(t-h)}}$ for $u=\log(N/K)$. (In [LPRTT, (1.5)] it is written for $N/K-1$, with $cr$ in place of our $\kappa$; that this leads to the constant Schwarzian derivative $-\frac12$ is noted there.) The function $\frac{e^u-1}{1+\kappa e^u}$ belongs to $\mathcal S$ and has the derivative $\frac1{1+\kappa}$ at $0$. In units of the delay, and after the substitution $w=\pm Bu$ from above, this is (1.3) with $\mu=\frac{rh}{1+\kappa}$ and $c=\min(\kappa,1/\kappa)$.

(2) Nazarenko's equation $y'(t)=-a\,y(t)+\frac{b\,y(t)}{r+y(t-h)^n}$ with $a,b,r,h,n>0$ and $b>ar$ is a model for a population of cells; [BV] studies it for $n\in\mathbb N$. Its positive equilibrium is $K=(\frac ba-r)^{1/n}$. For positive solutions put $u=\log(y/K)$ and $\kappa=\frac b{ar}-1$, so that $K^n=r\kappa$ and $b=ar(1+\kappa)$. Then
$$u'(t)=-a+\frac{1+\kappa}{1+\kappa e^{nu(t-h)}}\,a=-a\kappa\,\frac{e^{nu(t-h)}-1}{1+\kappa\,e^{nu(t-h)}} .$$
As in (1), this is (1.3) with $\mu=\frac{ahn\kappa}{1+\kappa}=ahn\big(1-\frac{ar}b\big)$ and $c=\min(\kappa,1/\kappa)$.

### 1.2 The theorem

The only constant solution of (1.3) is $0$. We use the following terms.

* A **periodic solution** is a *nonconstant* periodic function $x\in C^1(\mathbb R)$ that solves (1.3) on $\mathbb R$. It is determined by $\mu$ and its history $x|_{[-1,0]}\in C([-1,0])$: if $x$ and $y$ are periodic solutions for the same $\mu$ with the same history, then $x=y$ on $[-1,\infty)$ (integrate (1.3) over $[0,1],[1,2],\dots$). So a period $T$ of $x$ satisfies $y(t+T)=y(t)$ for $t\ge-1$, hence for all $t$, because $y$ is periodic; and $x(t)=x(t+nT)=y(t+nT)=y(t)$ for every $t$, with a large integer $n$.
* $\Pi\subset(0,\infty)\times C([-1,0])$ is the set of all $(\mu,x|_{[-1,0]})$ for periodic solutions $x$ of (1.3) with this $\mu$, with the topology of $\mathbb R\times C([-1,0])$ (maximum norm).
* An **orbit** is the set of the points $(\mu,x(\sigma+\cdot)|_{[-1,0]})$, $\sigma\in\mathbb R$, of $\Pi$ that belong to all time shifts of one periodic solution. It is connected, so every connected component of $\Pi$ is a union of orbits.
* $\mu_k^*=\frac\pi2+2k\pi$, $k\ge0$, are the **Hopf points**: for these $\mu$ the linearised equation $x'(t)=-\mu x(t-1)$, which is the same for all $c$ by (1.2), has the solutions $e^{\pm i\mu t}$. A component of $\Pi$ **starts at the Hopf point** $(\mu_k^*,0)$ if its closure in $\mathbb R\times C([-1,0])$ contains this point.
* A **SOPS** (slowly oscillating periodic solution) at $\alpha>0$ is a periodic solution $X$ of (1.3) with $\mu=\alpha$ which, after a time shift, satisfies $X>0$ on $(0,t_+)$, $X<0$ on $(t_+,t_++t_-)$ with $t_\pm>1$ and $X(t+t_++t_-)=X(t)$. Its least period is $L=t_++t_->2$, because $X$ changes from negative to positive only at the multiples of $t_++t_-$.

All these objects depend on $c$; we do not show this in the notation.

**Theorem E.** *Let $0\le c\le1$.*

*(a) The set $\Pi$ of all points on periodic orbits of (1.3) has the connected components $\mathcal C_0,\mathcal C_1,\mathcal C_2,\dots$ and no others. For every $k\ge0$, $\mathcal C_k$ is the only component that starts at the Hopf point $(\mu_k^*,0)$, and it contains all points of $\Pi$ in some neighbourhood of $(\mu_k^*,0)$.*

*(b) For every $\mu>\mu_k^*$ the component $\mathcal C_k$ contains exactly one orbit, and for $0<\mu\le\mu_k^*$ none. Let $x_{k,\mu}$ be the solution on this orbit with $x_{k,\mu}(0)=0<x_{k,\mu}'(0)$, and let $T_k(\mu)$ be its least period. Then $\mu\mapsto\big(T_k(\mu),x_{k,\mu}(T_k(\mu)\,\cdot)\big)\in\mathbb R\times C^1(\mathbb R/\mathbb Z)$ is continuously differentiable on $(\mu_k^*,\infty)$. As $\mu$ decreases to $\mu_k^*$, $T_k(\mu)\to\frac4{4k+1}$ and $\sup|x_{k,\mu}|\to0$.*

*(c) For every $\alpha>\pi/2$ there is exactly one SOPS $X_\alpha$ of (1.3) at $\mu=\alpha$ with $X_\alpha(0)=0<X_\alpha'(0)$. Let $L(\alpha)$ be its least period. Then $P(\alpha)=\alpha L(\alpha)$ is a $C^1$ function with $P'(\alpha)>0$. On $\mathcal C_k$ we have $kT_k(\mu)<1$, and $\alpha=\mu(1-kT_k(\mu))$ is an increasing $C^1$ function of $\mu$ that maps $(\mu_k^*,\infty)$ onto $(\pi/2,\infty)$ and has a $C^1$ inverse, with*

$$\frac{d\mu}{d\alpha}=1+kP'(\alpha)\ \ (>1\text{ for }k\ge1),\qquad x_{k,\mu}(t)=X_\alpha\big(t/(1-kT_k(\mu))\big).$$

So every $\mathcal C_k$ is one $C^1$ curve of orbits with the global regular parameter $\mu$. A *fold* would be a point of the curve where $\mu$ has the derivative $0$ with respect to a regular parameter of the curve; $\alpha$ is such a parameter, and $d\mu/d\alpha>0$, so there is no fold. An *isola* would be a component that starts at no Hopf point; by (a) there is none. For every $\mu>0$ equation (1.3) has exactly $\#\{k\ge0:\mu_k^*<\mu\}$ periodic orbits. By Lemma 1.1 the same holds for every $f\in\mathcal S$, with $\mu f'(0)$ in place of $\mu$.

*Examples, continued.* For the food-limited equation the theorem says: if $rh\le\frac\pi2(1+\kappa)$, there is no positive nonconstant periodic solution. If $rh>\frac\pi2(1+\kappa)$, there is exactly one (up to time shifts) that oscillates slowly about $K$, and the number of all positive nonconstant periodic solutions is $\#\{k\ge0:(\frac\pi2+2k\pi)(1+\kappa)<rh\}$. For Nazarenko's equation the same is true with $ahn(1-\frac{ar}b)$ in place of $\frac{rh}{1+\kappa}$: there is no positive nonconstant periodic solution if this number is at most $\frac\pi2$, otherwise exactly one that oscillates slowly about $K$, and $\#\{k\ge0:\mu_k^*<ahn(1-\frac{ar}b)\}$ in total.

For $c=0$ this is the theorem of `solution.md`, except that the bound $d\mu/d\alpha\ge4k+1$ there is stronger. For $c=1$ it is known that $L(\alpha)=4$ for all $\alpha$, so $d\mu/d\alpha=4k+1$ (this follows from Theorem E, because the symmetric solution with $x(t+2)=-x(t)$ that Kaplan and Yorke construct for odd $f$ is a SOPS with period $4$ [KS, Section 2]). For all $0\le c<1$ the inequality $P'(\alpha)>4$, that is, $d\mu/d\alpha>4k+1$ for $k\ge1$, is proved in the supplement `slope_bound.md` (Theorem S there). The supplement uses Theorem E and has its own programs; nothing in the present text depends on it.

![Branches of periodic orbits for c = 0, 0.3, 1](figures/branches.png)

*Figure 1* (numerical illustration, not part of the proof). The maximum of $x$ on the orbits of $\mathcal C_0,\dots,\mathcal C_4$ for three values of $c$. The branches start at the same Hopf points for all $c$.

**What the proof uses.** No theorem on (1.3) from the literature enters. The external inputs are standard: existence, uniqueness, smooth and analytic dependence for ordinary differential equations, the contraction principle, the bounded inverse theorem and the implicit function theorem, the theorem of Arzelà and Ascoli, invariance of the Fredholm index under compact perturbations, and the Jordan curve theorem (including the fact that a Jordan curve has winding number $0$ about the points of its exterior and $\pm1$ about those of its interior). The proof is computer-assisted: Proposition 3.3 is proved by the program `certify_family.py`, and the scalar inequalities of Sections 4 and 5 (Lemma 4.1) by the program `check_tail_family.py`. Both use ball arithmetic (Arb), the first one also matrices in double precision with error bounds.

### 1.3 What transfers from Wright's equation, and what is new

| Step | Wright's equation [S] | Here |
|---|---|---|
| zeros, classification, Cooke's rescaling, nesting, continuity of the least period | [S, Sections 2, 3] | **transfers** to all real-analytic $f$ with $f(0)=0$, $f'>0$: in the proofs $e^\xi$ is replaced by $f'(\xi)$; only the proof of analyticity is a different one (Section 2.1) |
| every slow orbit lies on the slow curve; components | [S, Sections 7, 8] | **transfers** to the same $f$, given a slow curve with the properties (i)–(iii) of Theorem 2.6; $P'>0$ takes the place of $P'>4$ (Section 2.2) |
| contraction argument, enclosure of the tangent | [S, Lemmas 4.2–4.4] | **transfers** with two parameters instead of one (Lemma 3.2) |
| slow curve near the Hopf point | contraction in Fourier space, one parameter, quadratic equation, frequency as path parameter, $\alpha\le3.0076$ | **new**: cubic equation; the cells depend on the path parameter and on $c$; the path parameter is the frequency for $c\le0.34$ and $\alpha$ for $c\ge0.34$; up to $\alpha=a_0(c)$ between $3.6$ and $4.8$ (Section 3) |
| slow orbits for large $\alpha$ | coordinate $u=e^{s-a}$, explicit pulse for $e^x$; $P\sim e^\alpha$ | **new** for $c>0$: $f_c$ is bounded on both sides, $P\approx(2+c+\frac1c)\alpha$ for $c>0$, and the negative phase is long or short depending on $c$; the constants have to be uniform as $c\to0$ (Section 4) |
| no second multiplier $1$, and $P'\ne0$ | [S, Lemma 5.2] | **new** estimates with the same structure (Section 5) |
| continuation to infinity | [S, Propositions 5.3, 5.4, Lemma 5.5] | the **same structure**; compactness and the growth of the orbits are proved with the new estimates (Section 6) |

*Where the hypotheses on $f$ are used.* $f(0)=0$ and $f'>0$: in Section 2 and in all sign arguments. $f'(0)=1$: normalisation, it gives the position of the Hopf points. Analyticity: in Lemma 2.2. The constant Schwarzian derivative: through (1.2), which makes the equation for $y=f_c(x)$ polynomial (Section 3), and through the explicit primitive (4.3) (Sections 4 and 5).

## 2. Reduction to the slow curve, for general $f$

In this section $f:\mathbb R\to\mathbb R$ is any real-analytic function with $f(0)=0$, $f'>0$ and $f'(0)=1$. By (1.2) all $f_c$ are of this kind. We consider

$$x'(t)=-\mu f(x(t-1)),\qquad\mu>0, \tag{2.1}$$

and use the terms of Section 1.2 with $f$ in place of $f_c$. The aim is Theorem 2.6: a curve of slow orbits with three properties implies everything that Theorem E says. The proofs are those of [S, Sections 2, 3, 7, 8], written for general $f$; the reader does not need [S].

The facts of Section 2.1 are known. Analyticity is due to Nussbaum (1973), quoted in [BJ, Lemma 1.6]. The number $V$ in the proof of Lemma 2.2 is the discrete Lyapunov functional of Mallet-Paret and Sell [Kr, Proposition 2]. Lemma 2.3(a) and the nesting property, Lemma 2.4, belong to their Poincaré–Bendixson theory [LN2, (1.5)–(1.7)]. For slow orbits the planar curves $\Gamma(x)$ were introduced by Kaplan and Yorke (1975), and Nussbaum (1979) and Cao (1996) used them to prove uniqueness under concavity conditions; we quote this from [KS, p. 5]. Cooke's rescaling is classical [BR2, Section 4]; that every periodic solution is a rescaled slowly oscillating one, Lemma 2.3(b) and (c), is [J, Theorem 1.2], stated there for $x'(t)=-\alpha f(x(t-1))$ with $xf(x)>0$ for $x\ne0$. We prove everything from scratch.

### 2.1 Zeros, classification, nesting

**Lemma 2.1.** *Every periodic solution $x$ of (2.1) is real-analytic on $\mathbb R$.*

*Proof.* By (2.1) $x\in C^\infty$, and $M_n=\sup_{\mathbb R}|x^{(n)}|/n!$ is finite. The range $K$ of $x$ is compact and $f$ is analytic, so there are $C,R>0$ with $|f^{(j)}(\xi)|/j!\le CR^{-j}$ for all $\xi\in K$, $j\ge0$. For every $t$ the Taylor coefficients of $h\mapsto x(t-1+h)-x(t-1)$ are bounded by $0,M_1,M_2,\dots$ Hence $|(f\circ x)^{(n)}(t-1)|/n!$ is at most the $n$-th Taylor coefficient of

$$\sum_{j\ge0}CR^{-j}\Big(\sum_{m=1}^nM_mh^m\Big)^j,$$

and by (2.1) $(n+1)M_{n+1}$ is at most $\mu$ times this coefficient. Let $u$ be the solution of $u'=\mu C\big(1-\frac{u-M_0}R\big)^{-1}$, $u(0)=M_0$. It is analytic near $0$, and its Taylor coefficients $u_n$ are determined by the same relation with equality; they are nonnegative. By induction $M_n\le u_n$. So $\sum M_nr^n<\infty$ for some $r>0$, and for every $t$, $x$ is given on $(t-r,t+r)$ by its Taylor series about $t$. ∎

**Lemma 2.2 (zeros).** *Let $w:\mathbb R\to\mathbb R$ be real-analytic, $w\not\equiv0$, and*

$$w'(t)=-g(t)\,w(t-1)\qquad\text{with a continuous }g>0. \tag{2.2}$$

*Suppose that there are $\tau_j\to\infty$ with $w(t+\tau_j)\to w(t)$ for every $t\in\mathbb R$. Then*

*(a) there is no $t$ with $w(t)=w(t-1)=0$; in particular all zeros of $w$ are simple;*

*(b) there is an even integer $q\ge0$ such that for every zero $t$ of $w$ the interval $(t-1,t)$ contains exactly $q$ zeros of $w$.*

*Proof.* The zeros of $w$ are isolated and have finite order. Call $t$ *regular* if $w(t)\ne0\ne w(t-1)$; this holds for all $t$ outside a discrete set. For regular $t$ let $N(t)<\infty$ be the number of points in $(t-1,t)$ at which $w$ changes its sign. $N(t)$ is odd if and only if $w(t)w(t-1)<0$. Let $V(t)=N(t)$ if $N(t)$ is odd and $V(t)=N(t)+1$ if $N(t)$ is even.

*Claim: $V$ does not increase with $t$, and if $w(t_1)=w(t_1-1)=0$, then $V$ drops by $2$ at the time $t_1$ or at the time $t_1-1$.* $N$ can change only at a time $t_1$ that is not regular. Let $t^-<t_1<t^+$ be close to $t_1$ and write $N^\pm=N(t^\pm)$, $V^\pm=V(t^\pm)$.

Case 1: $w(t_1)=0$. As $t_1$ is a zero of finite order, $w(t^-)w'(t^-)<0$, so $w(t^-)w(t^--1)>0$ by (2.2). Hence $N^-$ is even and $V^-=N^-+1$. Let $m\ge0$ be the order of the zero of $w$ at $t_1-1$ ($m=0$ if $w(t_1-1)\neq0$). By (2.2) $w'$ behaves near $t_1$ like a nonzero multiple of $(t-t_1)^m$, so $w$ has a zero of order $m+1$ at $t_1$. If $m$ is even, $w$ changes its sign at $t_1$ but not at $t_1-1$. Then $N^+=N^-+1$ is odd and $V^+=V^-$. If $m$ is odd, $w$ changes its sign at $t_1-1$ but not at $t_1$. Then $N^+=N^--1$ is odd and $V^+=V^--2$.

Case 2: $w(t_1)\neq0=w(t_1-1)$. If $w$ does not change its sign at $t_1-1$, then $N^+=N^-$ and $V^+=V^-$. If it does, then $N^+=N^--1$, so $V^+=V^-$ if $N^-$ is odd, and $V^+=V^--2$ if $N^-$ is even.

So $V$ does not increase. Let $w(t_1)=w(t_1-1)=0$ and let $m\ge1$ be the order of the zero at $t_1-1$. If $m$ is odd, $V$ drops by $2$ at $t_1$ (Case 1). If $m$ is even, then $m\ge2$, so $w'(t_1-1)=0$ and $w(t_1-2)=0$. By Case 1, applied at the time $t_1-1$, the order of the zero at $t_1-2$ is $m-1$. This is odd, so $V$ drops by $2$ at $t_1-1$. This proves the claim.

*$V$ is constant.* Suppose $V(t')<V(t)$ for some regular $t<t'$. There are points $t-1=r_0<r_1<\dots<r_l=t$ with $w(r_i)\ne0$ such that the sequence $w(r_0),\dots,w(r_l)$ changes its sign $N(t)$ times. For large $j$, $w(r_i+\tau_j)$ has the sign of $w(r_i)$ for all $i$. So $t+\tau_j$ is not a zero, nor is $t+\tau_j-1$, that is, $t+\tau_j$ is regular; $N(t+\tau_j)\ge N(t)$, and both numbers have the same parity. Hence $V(t+\tau_j)\ge V(t)$. But $t+\tau_j>t'$ for large $j$, so $V(t+\tau_j)\le V(t')<V(t)$, a contradiction.

So $V$ is constant, and (a) follows from the claim. (b) Let $t_1$ be a zero of $w$. By (a) $w(t_1-1)\neq0$, and all zeros are simple. So the number of zeros in $(t_1-1,t_1)$ is $N^-$ in the notation of Case 1. It is even and equal to $V-1$, so it does not depend on $t_1$. ∎

For a periodic solution $x$ of (2.1) let $\Gamma(x)=\{(x(t),x(t-1)):t\in\mathbb R\}\subset\mathbb R^2$.

**Lemma 2.3 (classification).** *Let $\mu>0$ and let $x$ be a periodic solution of (2.1) with least period $T$. Then:*

*(a) $x$ has exactly two zeros per least period, both simple (one upward, one downward). $\Gamma(x)$ is a Jordan curve with winding number $1$ about $0$, and $t\mapsto(x(t),x(t-1))$ is injective on $\mathbb R/T\mathbb Z$;*

*(b) there is a unique integer $k\ge0$ with $k<1/T<k+\frac12$;*

*(c) with $r=1-kT>0$, the function $X(t)=x(rt)$ is a SOPS at $\alpha=r\mu$, with least period $L=T/r$. Moreover $1/r=1+kL$, so $\mu=\alpha(1+kL)$ and $x(t)=X((1+kL)t)$.*

*Conversely, if $X$ is a SOPS at $\alpha>0$ with least period $L$ and $k\ge0$ is an integer, then $x(t)=X((1+kL)t)$ solves (2.1) with $\mu=\alpha(1+kL)$, and its least period $T=L/(1+kL)$ satisfies $k<1/T<k+\frac12$ (Cooke's rescaling). In this situation $\Gamma(x)=\Gamma(X)$.*

*Proof.* Since $f(\xi)=\xi\int_0^1f'(\sigma\xi)d\sigma$, $x$ itself satisfies (2.2) with $g(t)=\mu\int_0^1f'(\sigma x(t-1))d\sigma>0$. For $0<\eta<T$ let $w_\eta(t)=x(t)-x(t+\eta)$. Then $w_\eta\not\equiv0$ and

$$w_\eta'(t)=-\mu\Big(\int_0^1f'\big(\sigma x(t-1)+(1-\sigma)x(t+\eta-1)\big)d\sigma\Big)\,w_\eta(t-1). \tag{2.3}$$

These functions are real-analytic (Lemma 2.1) and $T$-periodic, so Lemma 2.2 applies to them with $\tau_j=jT$. For $w_\eta$, part (a) says that the points $(x(t),x(t-1))$ and $(x(t+\eta),x(t+\eta-1))$ are different for all $t$. So $t\mapsto(x(t),x(t-1))$ is injective on $\mathbb R/T\mathbb Z$, and $\Gamma(x)$ is a Jordan curve. For $x$, part (a) says that $\Gamma(x)$ does not contain $0$ and that the zeros of $x$ are simple. $\Gamma(x)$ meets the half-axis $\{(0,v):v<0\}$ exactly where $x(t)=0<x'(t)$, and it crosses it there from left to right, that is, counterclockwise. So the winding number of $\Gamma(x)$ about $0$ is the number $m$ of upward zeros of $x$ per period. If $x$ had no zero, $x'$ would have none, which is impossible for a periodic function. So $x$ has zeros; they are simple, so upward and downward zeros alternate, and $m\ge1$. A Jordan curve has winding number $0$ or $\pm1$ about a point off the curve. Hence $m=1$, which proves (a).

Let $(t_i)_{i\in\mathbb Z}$ be the increasing sequence of zeros of $x$, so $t_{i+2}=t_i+T$. Let $q=2k$ be the number from Lemma 2.2(b) for $w=x$. The zeros in $(t_i-1,t_i)$ are $t_{i-1},\dots,t_{i-2k}$, and $t_i-1$ is not a zero. So $t_{i-2k-1}<t_i-1<t_{i-2k}$, that is, $t_{i-1}-kT<t_i-1<t_i-kT$, or

$$0<1-kT<t_i-t_{i-1}\qquad\text{for every }i. \tag{2.4}$$

Adding this for two consecutive $i$ gives $0<2(1-kT)<T$, which is (b); $k$ is unique because the intervals $(k,k+\frac12)$ are disjoint. For (c), $r=1-kT>0$. Since $x(rt-1)=x(rt-1+kT)=x(r(t-1))$, we get $X'(t)=-r\mu f(X(t-1))$. The gaps between consecutive zeros of $X$ are $(t_i-t_{i-1})/r>1$ by (2.4). So $X$ is a SOPS with least period $L=T/r$, and $1+kL=(r+kT)/r=1/r$.

The converse is the same computation read backwards: $x'(t)=-\alpha(1+kL)f(X((1+kL)t-1))$ and $X((1+kL)t-1)=X((1+kL)t-1-kL)=x(t-1)$. The last identity also shows $\Gamma(x)=\Gamma(X)$. Finally $1/T=k+1/L$ with $L>2$. ∎

**Lemma 2.4 (nesting at equal parameters).** *Let $x$ and $y$ be periodic solutions of (2.1) with the same $\mu$. If $\Gamma(x)\cap\Gamma(y)\neq\emptyset$, then $y$ is a time shift of $x$, and $\Gamma(x)=\Gamma(y)$.*

*Proof.* Let $x(t_1)=y(t_2)$ and $x(t_1-1)=y(t_2-1)$, put $\eta=t_2-t_1$ and $w(t)=x(t)-y(t+\eta)$. Then $w(t_1)=w(t_1-1)=0$. The function $w$ is real-analytic, and as in (2.3) it satisfies (2.2) with $g(t)=\mu\int_0^1f'(\sigma x(t-1)+(1-\sigma)y(t+\eta-1))d\sigma$. Let $T_x,T_y$ be the least periods of $x$, $y$. By the pigeonhole principle, applied to the numbers $0,jT_x,2jT_x,\dots$ modulo $T_y$, there is for every $j\ge1$ an integer $n_j\ge j$ such that $n_jT_x$ has distance at most $1/j$ from $T_y\mathbb Z$. With $\tau_j=n_jT_x$ we get $w(t+\tau_j)-w(t)=y(t+\eta)-y(t+\eta+\tau_j)\to0$ and $\tau_j\to\infty$. If $w\not\equiv0$, this contradicts Lemma 2.2(a). So $w\equiv0$. ∎

**Lemma 2.5 (the least period is continuous).** *The least period is a continuous function on $\Pi$.*

*Proof.* Let $(\mu_n,\varphi_n)\to(\mu,\varphi)$ in $\Pi$, let $x_n,x$ be the periodic solutions and $T_n,T$ their least periods. Integrating (2.1) successively over $[0,1],[1,2],\dots$ shows that $x_n\to x$ uniformly on $[0,R]$ for every $R$, and by (2.1) $x_n'\to x'$ uniformly on $[0,R]$. By Lemma 2.3(a) $x$ has an upward zero $\vartheta\in(1,1+T]$, a downward zero $\eta\in(\vartheta,\vartheta+T)$, and no other zeros in $[\vartheta,\vartheta+T)$. Let $J\subset(1,\infty)$ be a compact interval that contains $[\vartheta,\vartheta+T]$ in its interior and no zeros of $x$ except $\vartheta,\eta,\vartheta+T$. These zeros are simple and $x_n\to x$ in $C^1(J)$. So for large $n$ the function $x_n$ has exactly three zeros in $J$; they are simple, have the same directions, and converge to $\vartheta,\eta,\vartheta+T$. The first and the third are consecutive upward zeros of $x_n$, so by Lemma 2.3(a) their distance is $T_n$. Hence $T_n\to T$. ∎

For $k\ge0$ let $\Pi^k$ be the set of the points of $\Pi$ whose least period $T$ satisfies $k<1/T<k+\frac12$. By Lemma 2.3(b) $\Pi$ is the disjoint union of the sets $\Pi^k$, and by Lemma 2.5 each of them is open in $\Pi$, hence also closed in $\Pi$. $\Pi^0$ consists of the SOPS.

### 2.2 The criterion

**Theorem 2.6.** *Suppose that for every $\alpha>\pi/2$ there is a SOPS $X_\alpha$ of (2.1) at $\alpha$ with $X_\alpha(0)=0<X_\alpha'(0)$ such that, with its least period $L(\alpha)$ and its profile $\psi_\alpha=X_\alpha(L(\alpha)\,\cdot)$, the following holds.*

*(i) $\alpha\mapsto(L(\alpha),\psi_\alpha)\in\mathbb R\times C^1(\mathbb R/\mathbb Z)$ is $C^1$ on $(\pi/2,\infty)$, and $P(\alpha)=\alpha L(\alpha)$ satisfies $P'(\alpha)>0$ for all $\alpha>\pi/2$.*

*(ii) $L(\alpha)\to4$ and $\sup|X_\alpha|\to0$ as $\alpha\downarrow\pi/2$.*

*(iii) The distance of $\Gamma(X_\alpha)$ from the origin tends to $\infty$ as $\alpha\to\infty$.*

*Then every SOPS of (2.1), at any $\hat\alpha>0$, is a time shift of $X_{\hat\alpha}$, and $\hat\alpha>\pi/2$. Moreover all statements (a), (b), (c) of Theorem E hold with $f$ in place of $f_c$.*

*Sources of the proof.* Steps 1 and 3 of part 1 follow López-Nieto. The proof of [LN2, Lemma 5.2] brings two orbits to a common parameter by rescaling them $m$ and $n$ times and then uses nesting; [LN2, Lemma 5.1] treats two orbits with the same planar curve. For odd $f$ the idea is already in [LN1, proof of Theorem 1.3]. Here $P$ is strictly increasing, and this makes the argument short. Part 1 would also follow from the theorems of [LN2], see Section 8; we do not use them.

*Proof, part 1: every SOPS is one of the $X_\alpha$.* Let $\hat X$ be a SOPS at $\hat\alpha>0$, let $\hat L$ be its least period, $\hat P=\hat\alpha\hat L$, $\hat\Gamma=\Gamma(\hat X)$ and $\Gamma_\alpha=\Gamma(X_\alpha)$. By Lemma 2.3(a) these are Jordan curves with winding number $1$ about $0$. For a Jordan curve $\Gamma$ we write $\mathrm{int}\,\Gamma$ and $\mathrm{ext}\,\Gamma$ for the bounded and the unbounded component of $\mathbb R^2\setminus\Gamma$. So $0\in\mathrm{int}\,\hat\Gamma$ and $0\in\mathrm{int}\,\Gamma_\alpha$, and all these curves have winding number $1$ about the points of their interiors.

*Step 1: there is a dense set $D\subset(\pi/2,\infty)$ such that for $\alpha\in D$ either $\Gamma_\alpha\cap\hat\Gamma=\emptyset$ or $\Gamma_\alpha=\hat\Gamma$.* Let $\pi/2<\alpha_1<\alpha_2$. For an integer $m\ge0$ the continuous function $\alpha+mP(\alpha)$ takes on $[\alpha_1,\alpha_2]$ all values between $\alpha_1+mP(\alpha_1)$ and $\alpha_2+mP(\alpha_2)$. The length of this interval is greater than $m(P(\alpha_2)-P(\alpha_1))$, and $P(\alpha_2)>P(\alpha_1)$ by (i). So for large $m$ the interval lies to the right of $\hat\alpha$ and is longer than $\hat P$. Hence it contains a number $\hat\alpha+n\hat P$ with an integer $n\ge0$, and there is $\alpha\in[\alpha_1,\alpha_2]$ with

$$\alpha\,(1+mL(\alpha))=\hat\alpha\,(1+n\hat L)=:\mu .$$

By Lemma 2.3 $x(t)=X_\alpha((1+mL(\alpha))t)$ and $\hat x(t)=\hat X((1+n\hat L)t)$ are periodic solutions of (2.1) with this $\mu$, and $\Gamma(x)=\Gamma_\alpha$, $\Gamma(\hat x)=\hat\Gamma$. By Lemma 2.4 $\Gamma_\alpha$ and $\hat\Gamma$ are disjoint or equal.

*Step 2: $\Gamma_\alpha=\hat\Gamma$ for some $\alpha>\pi/2$.* Suppose not. Let $\alpha\in D$. Then $\Gamma_\alpha$ and $\hat\Gamma$ are disjoint, and we have one of the following cases.

$(-)$ $\Gamma_\alpha\subset\mathrm{int}\,\hat\Gamma$.

$(+)$ $\hat\Gamma\subset\mathrm{int}\,\Gamma_\alpha$.

Indeed, if $(-)$ does not hold, then the connected set $\Gamma_\alpha$ lies in $\mathrm{ext}\,\hat\Gamma$. So the connected set $\hat\Gamma\cup\mathrm{int}\,\hat\Gamma$ does not meet $\Gamma_\alpha$. It contains $0$, so it lies in $\mathrm{int}\,\Gamma_\alpha$, which gives $(+)$. The two cases exclude each other, because $(-)$ implies that $\mathrm{ext}\,\hat\Gamma\cup\hat\Gamma$, an unbounded connected set that does not meet $\Gamma_\alpha$, lies in $\mathrm{ext}\,\Gamma_\alpha$.

For $\alpha$ near $\pi/2$, $(-)$ holds, because $\mathrm{int}\,\hat\Gamma$ is a neighbourhood of $0$ and $\sup|X_\alpha|\to0$. For large $\alpha$, $(+)$ holds: by (iii) a disc about $0$ that contains $\hat\Gamma$ does not meet $\Gamma_\alpha$, so it lies in $\mathrm{int}\,\Gamma_\alpha$. Let $\alpha_0$ be the supremum of all $\alpha\in D$ with $(-)$. Then $\pi/2<\alpha_0<\infty$, and, since $D$ is dense, there are sequences in $D$ that converge to $\alpha_0$, one with $(-)$ and one with $(+)$.

The parametrised curves $\theta\mapsto(\psi_\alpha(\theta),\psi_\alpha(\theta-1/L(\alpha)))$ depend continuously on $\alpha$, uniformly in $\theta$. The sequence with $(-)$ therefore gives $\Gamma_{\alpha_0}\subset\hat\Gamma\cup\mathrm{int}\,\hat\Gamma$. Now let $q\in\hat\Gamma\setminus\Gamma_{\alpha_0}$. For the $\alpha$ of the sequence with $(+)$, $\Gamma_\alpha$ has the winding number $1$ about $q$. By continuity $\Gamma_{\alpha_0}$ has the winding number $1$ about $q$ too, so $q\in\mathrm{int}\,\Gamma_{\alpha_0}$. Hence $\hat\Gamma\subset\Gamma_{\alpha_0}\cup\mathrm{int}\,\Gamma_{\alpha_0}$.

The first inclusion says that $\mathrm{ext}\,\hat\Gamma$ does not meet $\Gamma_{\alpha_0}$. As it is connected and unbounded, $\mathrm{ext}\,\hat\Gamma\subset\mathrm{ext}\,\Gamma_{\alpha_0}$. In the same way the second inclusion gives $\mathrm{ext}\,\Gamma_{\alpha_0}\subset\mathrm{ext}\,\hat\Gamma$. So the exteriors are equal. A Jordan curve is the boundary of its exterior, so $\hat\Gamma=\Gamma_{\alpha_0}$, a contradiction.

*Step 3: the orbits are equal.* Let $\Gamma_\alpha=\hat\Gamma$. We use the time $s=\mu t$, that is, $x(s)=X_\alpha(s/\alpha)$ and $\hat x(s)=\hat X(s/\hat\alpha)$. Then

$$x'(s)=-f(x(s-\alpha)),\qquad\hat x'(s)=-f(\hat x(s-\hat\alpha)),$$

with the least periods $P=\alpha L(\alpha)$ and $\hat P$. By Lemma 2.3(a) $p(s)=(x(s),x(s-\alpha))$ and $\hat p(s)=(\hat x(s),\hat x(s-\hat\alpha))$ are injective on $\mathbb R/P\mathbb Z$ and $\mathbb R/\hat P\mathbb Z$, and both have the image $\hat\Gamma$. So $p^{-1}\circ\hat p$ is a homeomorphism of circles, and there is a continuous function $\sigma:\mathbb R\to\mathbb R$ with $\hat p(s)=p(\sigma(s))$. Let $s$ be such that $\hat x(s-\hat\alpha)\ne0$; this excludes only a discrete set. Comparing the second components, we get $x(\sigma(s)-\alpha)=\hat x(s-\hat\alpha)$, and so $x'(\sigma(s))=\hat x'(s)\neq0$, because $f(u)\neq0$ for $u\neq0$. The first components give $\hat x(s)=x(\sigma(s))$. As $x$ has a $C^1$ inverse near $\sigma(s)$, $\sigma$ is differentiable at $s$ and $\sigma'(s)=\hat x'(s)/x'(\sigma(s))=1$. So the continuous function $\sigma(s)-s$ is locally constant outside a discrete set, hence constant: $\sigma(s)=s+\sigma_0$.

So $\hat x(s)=x(s+\sigma_0)$ for all $s$, and $\hat P=P$. The second components give $x(s+\sigma_0-\alpha)=\hat x(s-\hat\alpha)=x(s+\sigma_0-\hat\alpha)$ for all $s$, so $\hat\alpha-\alpha\in P\mathbb Z$. Since $L(\alpha)>2$ and $\hat L>2$, both $\alpha$ and $\hat\alpha$ lie in $(0,P/2)$. Hence $\hat\alpha=\alpha>\pi/2$, and $\hat X(t)=\hat x(\alpha t)=X_\alpha(t+\sigma_0/\alpha)$.

*Proof, part 2: the components.* Let $k\ge0$ and

$$\mu_k(\alpha)=\alpha\,(1+kL(\alpha))=\alpha+kP(\alpha),\qquad\mu_k'(\alpha)=1+kP'(\alpha)>0\qquad(\alpha>\pi/2). \tag{2.5}$$

By (i) $\mu_k$ is $C^1$; by (ii) $P(\alpha)\to2\pi$ and $\mu_k(\alpha)\to\frac\pi2+2k\pi=\mu_k^*$ as $\alpha\downarrow\pi/2$; and $\mu_k(\alpha)\ge\alpha\to\infty$ as $\alpha\to\infty$. So $\mu_k$ is an increasing $C^1$ bijection of $(\pi/2,\infty)$ onto $(\mu_k^*,\infty)$ with a $C^1$ inverse.

Let $\mathcal C_k=\Pi^k$. By Lemma 2.3 and part 1 $\mathcal C_k$ consists exactly of the orbits of the solutions

$$x(t)=X_\alpha\big((1+kL(\alpha))\,t\big)\quad\text{at}\quad\mu=\mu_k(\alpha),\qquad\alpha>\pi/2, \tag{2.6}$$

with the least period $L(\alpha)/(1+kL(\alpha))$. So $\mathcal C_k$ is the image of the connected set $(\pi/2,\infty)\times\mathbb R$ under the map that sends $(\alpha,\sigma)$ to $\big(\mu_k(\alpha),\,X_\alpha((1+kL(\alpha))(\sigma+\cdot))|_{[-1,0]}\big)$. This map is continuous by (i). Hence $\mathcal C_k$ is connected. It is open and closed in $\Pi$ (Section 2.1), and the disjoint sets $\mathcal C_k$, $k\ge0$, cover $\Pi$. So they are the connected components of $\Pi$.

*(b)* By (2.6) the orbits of $\mathcal C_k$ at $\mu$ correspond to the $\alpha>\pi/2$ with $\mu_k(\alpha)=\mu$. So there is exactly one for $\mu>\mu_k^*$ and none for $\mu\le\mu_k^*$. For $\mu=\mu_k(\alpha)$, $x_{k,\mu}(t)=X_\alpha((1+kL(\alpha))t)$ satisfies $x_{k,\mu}(0)=0<x_{k,\mu}'(0)$, its least period is $T_k(\mu)=L(\alpha)/(1+kL(\alpha))$, and its profile is $x_{k,\mu}(T_k(\mu)\,\cdot)=X_\alpha(L(\alpha)\,\cdot)=\psi_\alpha$. By (i) and since $\alpha$ is a $C^1$ function of $\mu$, $(T_k(\mu),\psi_\alpha)$ depends on $\mu$ in a $C^1$ way. As $\mu\downarrow\mu_k^*$, $\alpha\downarrow\pi/2$, so $T_k(\mu)\to\frac4{4k+1}$ and $\sup|x_{k,\mu}|=\sup|X_\alpha|\to0$.

*(c)* The first statement is part 1, together with the hypothesis that $X_\alpha$ exists for every $\alpha>\pi/2$. Further $1-kT_k(\mu)=1/(1+kL(\alpha))>0$, so $\mu(1-kT_k(\mu))=\alpha$. The rest is (2.5) and (2.6).

*(a)* It remains to consider the Hopf points. By (b) the closure of $\mathcal C_k$ contains $(\mu_k^*,0)$. We show: if $(\mu_n,\varphi_n)\in\Pi$ converge to $(\mu_k^*,0)$, then $(\mu_n,\varphi_n)\in\mathcal C_k$ for all large $n$. Then $\mathcal C_k$ contains all points of $\Pi$ in some neighbourhood of $(\mu_k^*,0)$, and no other component starts there. Let $(\mu_n,\varphi_n)$ belong to $\mathcal C_{j_n}$ and to $\alpha_n$ in (2.6). Since $\mu_n=\alpha_n+j_nP(\alpha_n)$ with $P>2\pi$ (by (i) and (ii)), the sequences $(\alpha_n)$ and $(j_n)$ are bounded. So every subsequence has a further subsequence along which $j_n=j$ is constant and $\alpha_n\to\alpha_\infty\in[\pi/2,\infty)$. If $\alpha_\infty>\pi/2$, then along a further subsequence $\varphi_n$ converges to a history of a time shift of the solution (2.6) for $\alpha_\infty$ and $j$, because the time shifts can be taken in a bounded interval. So this history is $0$, and by (2.1) the solution vanishes for all later times. This contradicts the fact that it is periodic and not constant. So $\alpha_\infty=\pi/2$ and $\mu_n\to\frac\pi2+2j\pi=\mu_j^*$, that is, $j=k$. ∎

**Remark 2.7 (odd functions; a proof for $c=1$ without a computer).** *Let $f$ in addition be odd, and let $g(u)=f(u)/u$ be strictly decreasing for $u>0$ with $g(u)\to0$ as $u\to\infty$. Then the hypotheses of Theorem 2.6 hold with $L(\alpha)=4$ for all $\alpha$.* This applies to $f_1=\tanh$. The solutions are those of Kaplan and Yorke, and for such $f$ the conclusion is known [LN1, Theorem 1.3, Section 1.6]. Our proof follows [LN1] (the plane system below, its increasing period, comparison of rescaled branches); what differs is the elementary argument for the monotonicity of the period, for which [LN1] quotes Nussbaum.

*Proof.* Consider the plane system $u'=-f(v)$, $v'=f(u)$ with the first integral $\mathbb F(u)+\mathbb F(v)$, $\mathbb F(u)=\int_0^uf$. As $f$ is odd and increasing, $\mathbb F$ is even, convex and unbounded. So for $r>0$ the level set $\mathbb F(u)+\mathbb F(v)=r$ is a closed curve $\rho=\rho(\theta;r)$ in polar coordinates, where $\rho$ is $C^1$ with $\partial_r\rho>0$, and $\rho\to0$ ($\rho\to\infty$), uniformly in $\theta$, as $r\to0$ ($r\to\infty$). On it $\theta'=\frac{uf(u)+vf(v)}{\rho^2}=\cos^2\theta\,g(\rho\cos\theta)+\sin^2\theta\,g(\rho\sin\theta)>0$ with the even function $g$, $g(0)=1$. So the solution is periodic with the period $P(r)=\int_0^{2\pi}d\theta/\theta'$. As $\theta'$ decreases in $\rho$, $P$ increases; $P'(r)>0$, because $g'$ has only isolated zeros; $P\to2\pi$ as $r\to0$ and $P\to\infty$ as $r\to\infty$. The system is invariant under the quarter turn $(u,v)\mapsto(-v,u)$. So the solution passes through a quarter of the curve in the time $P/4$, and $(u,v)(s+\frac P4)=(-v,u)(s)$. Hence $v(s)=u(s-\frac P4)$ and $u'(s)=-f(u(s-\frac P4))$. So $X_\alpha(t)=u(\alpha t)$, with $\alpha=P(r)/4$ and $u(0)=0<u'(0)$, is a SOPS at $\alpha$ with least period $4$ (its phases have the length $2$). By the above $r$ is a $C^1$ function of $\alpha\in(\pi/2,\infty)$, and so (i) holds with $P(\alpha)=4\alpha$; (ii) and (iii) hold because $\Gamma(X_\alpha)$ is the level curve. ∎

### 2.3 What remains to be shown

**Proposition 2.8 (the slow curve).** *For every $c\in[0,1]$ the hypotheses (i), (ii), (iii) of Theorem 2.6 hold for $f=f_c$.*

Sections 3 to 7 prove this proposition. With Theorem 2.6 it gives Theorem E.

## 3. The slow curve up to $\alpha=a_0(c)$

The interval $0\le c\le1$ is divided into seven parts with a number $a_0(c)$ each. Above $a_0(c)$ the estimates of Sections 4 and 5 hold.

| $c$ from – to | 0 – 0.28 | 0.28 – 0.34 | 0.34 – 0.4 | 0.4 – 0.7 | 0.7 – 0.8 | 0.8 – 0.9 | 0.9 – 1 |
|---|---|---|---|---|---|---|---|
| $a_0(c)$ | 3.6 | 3.8 | 3.8 | 3.7 | 4.0 | 4.4 | 4.8 |
| path parameter | $\omega$ | $\omega$ | $\alpha$ | $\alpha$ | $\alpha$ | $\alpha$ | $\alpha$ |

(3.1) At a common end point of two parts $a_0(c)$ and the path parameter are those of the left part. (The decimals stand for the nearest double-precision numbers.)

### 3.1 Equations for the Fourier coefficients

If $X$ is a periodic solution of (1.3) at $\mu=\alpha$ with period $2\pi/\omega$, then $y(\theta)=f_c(X(\theta/\omega))$ satisfies, by (1.2), the differential equation in (3.2) with $\tau=\omega/\alpha$. We look for solutions of the form

$$\tau y'(\theta)=-y(\theta-\omega)\,(1+y(\theta))\,(1-c\,y(\theta)),\qquad y(\theta)=\sqrt s\sum_{k\ \mathrm{odd}}z_ke^{ik\theta}+s\sum_{k\ \mathrm{even},\,k\ne0}z_ke^{ik\theta},\qquad z_{-k}=\overline{z_k},\quad z_{\pm1}=1. \tag{3.2}$$

We always put $z_0=0$. For $x=(\tau,s,(z_k)_{|k|\ge2})$ and $k\ne0$ let $p_j=e^{-ij\omega}z_j$ (this sequence has nothing to do with the number $p=1+c$) and

$$H_k=ik\tau z_k+p_k+(1-c)\sum_{j+l=k}c_{jl}\,p_jz_l-c\sum_{j+l+m=k}d_{jlm}\,p_jz_lz_m, \tag{3.3}$$

where $c_{jl}=1$ if $j,l$ are both odd and $c_{jl}=s$ otherwise; $d_{jlm}=s$ if at most one of $j,l,m$ is even and $d_{jlm}=s^2$ otherwise. For $s>0$, $H_k$ is the $k$-th Fourier coefficient of $\tau y'+y(\cdot-\omega)(1+y)(1-cy)$, divided by $\sqrt s$ ($k$ odd) or by $s$ ($k$ even). For $c=0$ this is [S, (4.2)].

*Two path parameters.* We use (3.3) in two ways: in the **mode $\omega$** the frequency $\omega$ is the path parameter $\sigma$; in the **mode $\alpha$** the path parameter is $\sigma=\alpha$, and $\omega=\alpha\tau$ in (3.3). In both cases we write $H(x;\sigma,c)$. (Near $c=0$ and for large $\alpha$ the orbit depends very sensitively on $c$ at fixed $\alpha$, but not at fixed $\omega$; near $c=1$ the frequency is almost constant along the curve.)

*Spaces.* Let

$$\|x\|=16|\tau|+8|s|+\sum_{|k|\ge2}|k||z_k|,\qquad\|h\|=\sum_{k\ne0}|h_k|, \tag{3.4}$$

and let $\mathcal X_{\mathbb C}$, $\mathcal Y_{\mathbb C}$ be the spaces of all complex $x$, $h$ with finite norm. The *mirror map* $(\tau,s,z_k)\mapsto(\bar\tau,\bar s,\overline{z_{-k}})$, $(h_k)\mapsto(\overline{h_{-k}})$ is an isometry of both spaces. $\mathcal X$ and $\mathcal Y$ are the real Banach spaces of its fixed points, the *symmetric* elements ($\tau,s\in\mathbb R$, $z_{-k}=\overline{z_k}$, $h_{-k}=\overline{h_k}$); $H$ maps symmetric $x$ to symmetric $H$. A bounded linear operator $B$ from $\mathcal Y_{\mathbb C}$ or $\mathcal X_{\mathbb C}$ to $\mathcal X_{\mathbb C}$ has the norm $\sup_i\|Be_i\|/w_i$, where $e_i$ are the unit vectors of the coordinates and $w_i$ their norms. If $B$ commutes with the mirror maps, then it maps symmetric elements to symmetric elements, there with at most this norm, and its columns $j$ and $-j$ have the same norm.

**Lemma 3.1.** *(a) Let $\omega>0$, and let $x=(\tau,s,z)\in\mathcal X$ satisfy $\tau>0$, $s>0$ and $H=0$. Then $-1<y<1/c$ for the function $y$ in (3.2), and $X(t)=f_c^{-1}(y(\omega t))$ is a periodic solution of (1.3) at $\mu=\omega/\tau$ with least period $2\pi/\omega$.*

*(b) For fixed $c$, $H:\mathcal X\times\mathbb R\to\mathcal Y$, $(x,\sigma)\mapsto H(x;\sigma,c)$, is continuously differentiable.*

*Proof.* (a) As $\sum|k||z_k|<\infty$, $y\in C^1$. The equations say that $\tau y'(\theta)=-y(\theta-\omega)(1+y)(1-cy)+C$ with a real constant $C$. Suppose $C\ne0$. Wherever $y$ has the value $-1$ or $1/c$, $\tau y'=C$; so $y$ passes each of these values in one direction only, which is impossible for a periodic function that takes the value at all. So $y$ takes neither value, and since it has mean zero, $-1<y<1/c$. Divide by $(1+y)(1-cy)>0$ and integrate over a period. The left-hand side is the derivative of a periodic function and $y$ has mean zero, so $0=C\int\frac{d\theta}{(1+y)(1-cy)}$, a contradiction. So $C=0$. The constants $-1$ and $1/c$ solve the differential equation $\tau\eta'=-y(\theta-\omega)(1+\eta)(1-c\eta)$, which $y$ solves too. By uniqueness $y$ does not take these values (it is not constant because $s>0$). As it has mean zero, $-1<y<1/c$. By (1.2) $X'(t)=\frac{\omega y'(\omega t)}{(1+y)(1-cy)}=-\frac\omega\tau y(\omega t-\omega)=-\frac\omega\tau f_c(X(t-1))$. The first Fourier coefficient $\sqrt s$ of $y$ is not zero, so the least period of $y$ is $2\pi$.

(b) Let $\mathcal Z$ be the space of the sequences $z$ with $\sum|k||z_k|<\infty$, and $V_\omega z=(e^{-ik\omega}z_k)$. $H$ is a polynomial in $\tau$, $s$, $z$ and $V_\omega z$ composed of bounded multilinear maps: $(\tau,z)\mapsto(ik\tau z_k)$ is bounded from $\mathbb C\times\mathcal Z$ to $\ell^1$, and the convolutions, also when restricted to indices of given parities, are bounded on $\ell^1$. So it suffices that $(z,\omega)\mapsto V_\omega z$ is $C^1$ from $\mathcal Z\times\mathbb R$ to $\ell^1$. Its partial derivative with respect to $z$ is $V_\omega$, and $\omega\mapsto V_\omega$ is continuous in the operator norm because $|e^{-ik\omega}-e^{-ik\omega'}|\le|k||\omega-\omega'|$. For fixed $z\in\mathcal Z$ the difference quotients in $\omega$ converge in $\ell^1$ to $(-ike^{-ik\omega}z_k)$ by dominated convergence with the majorant $|k||z_k|$, and this limit is a continuous function of $(z,\omega)$ with values in $\ell^1$. A map with continuous partial derivatives is $C^1$. In the mode $\alpha$ the map is composed with $\omega=\alpha\tau$. In the same way $H$ depends on $(x,\sigma,c)$ in a $C^1$ way. ∎

*Derivatives.* Let $p^1_j=-ijp_j$, and let $c'_{jl},d'_{jlm}$ be the derivatives of $c_{jl},d_{jlm}$ with respect to $s$ (so $c'=0$ or $1$, $d'=1$ or $2s$). Then

$$\partial_\omega H_k=p^1_k+(1-c)\sum c_{jl}p^1_jz_l-c\sum d_{jlm}p^1_jz_lz_m, \tag{3.5}$$

and the columns of $D_xH$ are

$$D_{k\tau}=ikz_k+\alpha\,\partial_\omega H_k\ \text{(mode }\alpha),\quad D_{k\tau}=ikz_k\ \text{(mode }\omega),\qquad D_{ks}=(1-c)\sum c'_{jl}p_jz_l-c\sum d'_{jlm}p_jz_lz_m,$$
$$D_{kj}=\delta_{kj}(ij\tau+e^{-ij\omega})+e^{-ij\omega}\mathcal A_{k-j}+\mathcal B_{k-j},\qquad \mathcal A_l=(1-c)c_{jl}z_l-c\!\!\sum_{l'+m=l}\!\!d_{jl'm}z_{l'}z_m,\quad \mathcal B_l=(1-c)c_{lj}p_l-2c\!\!\sum_{l'+m=l}\!\!d_{l'mj}p_{l'}z_m . \tag{3.6}$$

$\mathcal A$ and $\mathcal B$ depend on $j$ only through its parity.

*The Hopf point.* For $\omega=\pi/2$ (in the mode $\alpha$: for $\alpha=\pi/2$) $H=0$ has the solution

$$x^*(c):\qquad\tau=1,\quad s=0,\quad z_{\pm2}=(1-c)\,\tfrac{2\mp i}5,\quad z_k=0\ \ (|k|\ge3). \tag{3.7}$$

Indeed $H_1=i+e^{-i\pi/2}=0$; $H_2=(2i-1)z_2-i(1-c)=0$; all other terms contain the factor $s=0$ or a factor $z_k$ with $|k|\geq3$.

### 3.2 Strips, cells and the contraction argument

Every part of the table (3.1) is divided into **strips** $[c_-,c_+]$. For each strip there is a finite sequence $\sigma_0=\frac\pi2,\sigma_1,\dots,\sigma_n$ of values of the path parameter, decreasing in the mode $\omega$ and increasing in the mode $\alpha$. A **cell** is the set of the $(\sigma,c)$ with $\sigma$ between two consecutive values $\sigma_i,\sigma_{i+1}$ and $c_-\le c\le c_+$. We write it as

$$\sigma=\sigma_m+Td,\quad c=c_m+Re,\qquad(T,R)\in Q=[-\tfrac12,\tfrac12]^2,\qquad d=\sigma_{i+1}-\sigma_i,\quad e=c_+-c_- .$$

*Centres.* Let $t_1,\dots,t_4=-\frac12,-\frac16,\frac16,\frac12$ and let $\ell_a$ be the cubic Lagrange polynomials for these nodes. For each cell the program chooses 16 finite elements $\bar x_{ab}\in\mathcal X$ (floating-point numbers; the program checks that they are symmetric with $z_0=0$, $z_{\pm1}=1$) and defines

$$\bar x(T,R)=\sum_{a,b=1}^4\ell_a(T)\,\ell_b(R)\,\bar x_{ab}. \tag{3.8}$$

In two consecutive cells of a strip the elements $\bar x_{4b}$ of the first and $\bar x_{1b}$ of the second cell are the same. So the centres of the two cells agree on the common edge.

*Approximate inverse.* Let $\bar z_k=0$ for $|k|>n$ on the cell, $N\ge n$ and $\tau_m=\bar\tau(0,0)>0$ (rounded). $A:\mathcal Y_{\mathbb C}\to\mathcal X_{\mathbb C}$ acts on the modes $|k|\le N$ as a $2N\times2N$ matrix $A_N$ of double-precision numbers that commutes exactly with the mirror map, and on the modes $|k|>N$ as multiplication by $1/(ik\tau_m)$. Let $M\ge\|A\|$.

*Criterion.* For a number $E>0$ suppose

$$\sup_{Q}\|AH(\bar x;\sigma,c)\|\le Y_0,\qquad\sup_{Q}\ \sup_{x\in\mathcal X,\|x-\bar x\|\le E}\|I-AD_xH(x;\sigma,c)\|\le Z<1,\qquad Y_0+ZE<E. \tag{3.9}$$

**Lemma 3.2.** *(a) Let (3.9) hold on a cell. For every $(T,R)\in Q$ there is exactly one zero $x(T,R)$ of $H(\cdot\,;\sigma,c)$ in the ball $\{x\in\mathcal X:\|x-\bar x(T,R)\|\le E\}$, and for every fixed $R$ the map $T\mapsto x(T,R)\in\mathcal X$ is $C^1$.*

*(b) If (3.9) holds on all cells of a strip (with $E$ depending on the cell), then for every $c\in[c_-,c_+]$ these zeros form one $C^1$ curve $\sigma\mapsto x$ on the interval between $\sigma_0$ and $\sigma_n$.*

*(c) Let $\bar v=\partial_T\bar x(T,R)$ and let $\varrho\geq0$ be such that*

$$\big\|A\big[\partial_TH(x)+D_xH(x)\bar v\big]\big\|\le(1-Z)\varrho\qquad\text{for all }(T,R)\in Q,\ x\in\mathcal X,\ \|x-\bar x(T,R)\|\le E, \tag{3.10}$$

*where $\partial_TH=d\,\partial_\sigma H$. Then $\|\partial_Tx(T,R)-\bar v\|\le\varrho$.*

*Proof.* We fix $R$ and write $x(T)$, $\bar x(T)$, $H(x;T)$ for $x(T,R)$, $\bar x(T,R)$, $H(x;\sigma_m+Td,c_m+Re)$.

*$A$ is bijective.* By (3.9) $\|I-AD_xH(\bar x(T);T)\|<1$. So $AD_xH(\bar x(T);T)$ is invertible, and $A$ is onto. $A$ is the direct sum of $A_N$ and of the multiplication by $1/(ik\tau_m)$ on the modes $|k|>N$; the latter is bijective between the corresponding subspaces. So the square matrix $A_N$ is onto, hence invertible, and $A:\mathcal Y_{\mathbb C}\to\mathcal X_{\mathbb C}$ is bijective. As $A$ commutes with the mirror maps, it also maps $\mathcal Y$ onto $\mathcal X$.

*(a)* The map $\mathcal T_T(x)=x-AH(x;T)$ has the derivative $I-AD_xH$. So it is a $Z$-contraction on the (convex) ball, and it maps the ball into itself because $\|\mathcal T_T(x)-\bar x(T)\|\le ZE+Y_0<E$. Its fixed points are the zeros of $H(\cdot\,;T)$, because $A$ is injective. So there is exactly one zero $x(T)$ in the ball. As $\|I-AD_xH(x(T);T)\|<1$ and $A$ is bijective, $D_xH(x(T);T):\mathcal X\to\mathcal Y$ is an isomorphism.

Let $T'\to T$. The point $u'=x(T)+\bar x(T')-\bar x(T)$ lies in the ball about $\bar x(T')$, and $\|u'-\mathcal T_{T'}(u')\|=\|AH(u';T')\|\to\|AH(x(T);T)\|=0$. The contraction gives $\|u'-x(T')\|\le\|u'-\mathcal T_{T'}(u')\|/(1-Z)\to0$. So $x(T')\to x(T)$. By the implicit function theorem and Lemma 3.1(b) all zeros $(x,T')$ of $H$ near $(x(T),T)$ form a $C^1$ curve parametrised by $T'$; by continuity $x(\cdot)$ coincides with it. So $x(\cdot)$ is $C^1$.

*(b)* At a common edge the two balls have the same centre and the same norm, so one of them contains the other. The zero in the smaller ball lies in the larger one too, where there is only one zero. So the two zeros coincide, $x$ is a continuous function of $\sigma$ near the edge, and again it coincides there with the $C^1$ curve from the implicit function theorem.

*(c)* Let $v=\partial_Tx$. Differentiating $H(x(T);T)=0$ gives $D_xH\,v=-\partial_TH$, so $AD_xH(v-\bar v)=-A[\partial_TH+D_xH\,\bar v]$ at $x(T)$. Hence $\|v-\bar v\|\le\|(I-AD_xH)(v-\bar v)\|+\|AD_xH(v-\bar v)\|\le Z\|v-\bar v\|+(1-Z)\varrho$. ∎

### 3.3 The computer-assisted proposition

Let $\eta=0.03$ and

$$\ell(u)=\tfrac1c\log(1+cu)\quad(u\ge0),\qquad\ell(u)=u\ \text{ for }c=0. \tag{3.11}$$

**Proposition 3.3** (computer-assisted). *Let $0\le c\le1$, and let the mode be that of (3.1). There are a number $\sigma_e$ ($<\frac\pi2$ in the mode $\omega$, $>\frac\pi2$ in the mode $\alpha$) and a $C^1$ map $\sigma\mapsto x(\sigma)=(\tau,s,z)\in\mathcal X$ on the closed interval $\mathcal I$ with the end points $\frac\pi2$ and $\sigma_e>0$ such that*

*(i) $H(x(\sigma);\sigma,c)=0$ on $\mathcal I$, and $x(\frac\pi2)=x^*(c)$;*

*(ii) $\tau>0$ on $\mathcal I$, and $s>0$ on $\mathcal I\setminus\{\frac\pi2\}$;*

*(iii) in the mode $\omega$: $\omega\,\tau'(\omega)>\tau(\omega)$ on $\mathcal I$; in the mode $\alpha$: $\tau'(\alpha)<0$ on $\mathcal I$;*

*(iv) at $\sigma_e$ let $a_*=\omega/\tau$ (so $a_*=\sigma_e$ in the mode $\alpha$). Then $a_*\ge a_0(c)$ and*

$$\max_\theta y(\theta)>f_c\big(a_*-\ell(1)+\ell(e^{-pa_*})-\eta\big) . \tag{3.12}$$

**Corollary 3.4.** *For $\frac\pi2<\alpha\le a_*$ there is a SOPS $X_\alpha$ of (1.3) at $\alpha$ with $X_\alpha(0)=0<X_\alpha'(0)$ such that (i) and (ii) of Theorem 2.6 hold on $(\frac\pi2,a_*]$, and $\max X_{a_*}>a_*-\ell(1)+\ell(e^{-pa_*})-\eta$.*

*Proof.* On $\mathcal I$ we have $\omega>0$ in both modes. In the mode $\omega$ the function $\alpha(\omega)=\omega/\tau(\omega)$ has the derivative $(\tau-\omega\tau')/\tau^2<0$. So in both modes $\alpha$ is a regular parameter of the curve, it increases from $\frac\pi2$ to $a_*$, and $\omega,\tau,s,z$ are $C^1$ functions of $\alpha$. By Lemma 3.1, for $\alpha>\frac\pi2$ there is a periodic solution $X$ at $\alpha$ with least period $L=2\pi/\omega$. By Lemma 2.3(b) $1/L$ lies in one of the intervals $(k,k+\frac12)$; it depends continuously on $\alpha$ and tends to $\frac14$ as $\alpha\to\frac\pi2$. So $0<1/L<\frac12$, and $X$ is a SOPS by Lemma 2.3(c). Let $X_\alpha$ be its time shift with $X_\alpha(0)=0<X_\alpha'(0)$, which is unique by Lemma 2.3(a).

*The profile.* The norm of $\mathcal X$ controls $\sum|k||z_k|$, and $s>0$ for $\alpha>\frac\pi2$. So the function $y(\cdot\,;\alpha)$ from (3.2) is a $C^1$ function of $\alpha$ with values in $C^1(\mathbb R/2\pi\mathbb Z)$. By the differential equation in (3.2) $y(\cdot\,;\alpha)\in C^2$, and it depends continuously on $\alpha$ in $C^2$. The upward zero $\theta_0(\alpha)$ of $y(\cdot\,;\alpha)$ is simple and unique modulo $2\pi$, so by the implicit function theorem it can be chosen as a $C^1$ function of $\alpha$. We claim that $Y(\alpha)=y(\theta_0(\alpha)+\cdot\,;\alpha)\in C^1(\mathbb R/2\pi\mathbb Z)$ is a $C^1$ function of $\alpha$ with the derivative $\partial_\alpha y(\theta_0+\cdot\,;\alpha)+\theta_0'\,y'(\theta_0+\cdot\,;\alpha)$. To see this, write $Y(\alpha')-Y(\alpha)$ as the sum of $[y(\cdot\,;\alpha')-y(\cdot\,;\alpha)](\theta_0(\alpha')+\cdot)$ and $y(\theta_0(\alpha')+\cdot\,;\alpha)-y(\theta_0(\alpha)+\cdot\,;\alpha)$. The first term divided by $\alpha'-\alpha$ converges in $C^1$ because translations are isometries of $C^1(\mathbb R/2\pi\mathbb Z)$ that depend strongly continuously on the shift, and the second because $y(\cdot\,;\alpha)\in C^2$. The derivative is continuous in $\alpha$ with values in $C^1$, because $\partial_\alpha y$ and $y'$ are. As $\psi_\alpha(\theta)=f_c^{-1}\big(Y(\alpha)(2\pi\theta)\big)$, $\alpha\mapsto\psi_\alpha\in C^1(\mathbb R/\mathbb Z)$ is $C^1$ on $(\frac\pi2,a_*]$.

*The period.* We have $P=\alpha L=2\pi\alpha/\omega=2\pi/\tau$. In the mode $\alpha$, $P'=-2\pi\tau'/\tau^2>0$. In the mode $\omega$, $L=2\pi/\omega$ increases with $\alpha$ because $d\omega/d\alpha<0$, and so $P'=L+\alpha L'>0$.

*Limits.* As $\alpha\to\frac\pi2$, $x\to x^*(c)$ in $\mathcal X$, so $s\to0$, $\sup|y|\le(\sqrt s+s)\sum|z_k|\to0$ and $L\to4$. The last claim is (3.12), because $f_c$ increases. ∎

### 3.4 The bounds evaluated by the program

We fix a cell. For $i=0,1,2$ let

$$O_i=\sup_Q\sum_{k\ \mathrm{odd}}|k|^i|\bar z_k|,\qquad V_i=\sup_Q\sum_{k\ \mathrm{even}}|k|^i|\bar z_k|,\qquad S=\sup_Q|\bar s|,\qquad c^+=\sup_Qc,\quad d^+=\sup_Q(1-c)$$

(the sums include $\bar z_{\pm1}=1$), and let $\kappa=0$ in the mode $\omega$, $\kappa=\sup_Q\alpha$ in the mode $\alpha$. For $x$ in the ball about $\bar x$ write $x-\bar x=(\hat\tau,\hat s,u)$. As $u_{\pm1}=0$,

$$|\hat\tau|\le\tfrac E{16},\quad|\hat s|\le\tfrac E8,\quad\sum_{k\ \mathrm{odd}}|u_k|\le\tfrac E3,\quad\sum_{k\ \mathrm{even}}|u_k|\le\tfrac E2,\quad\sum|k||u_k|\le E,\quad|\omega-\bar\omega|\le\delta:=\tfrac{\kappa E}{16},\quad|p_j-\bar p_j|\le|u_j|+|j|\,\delta\,|\bar z_j| . \tag{3.13}$$

**(i) $Y_0$.** Let $h(T,R)=AH(\bar x(T,R);\sigma,c)$, and let $h_*$ be the largest norm of $h$ at the 16 nodes, $T_4=\sup_Q\|\partial_T^4h\|$, $R_4=\sup_Q\|\partial_R^4h\|$. Let $I_T$, $I_R$ be the cubic interpolation at the four nodes in $T$ and in $R$. The error of cubic interpolation is at most $\frac1{24}\max|(T^2-\frac14)(T^2-\frac1{36})|\,T_4=\frac{T_4}{24\cdot81}$, and $\sum_a|\ell_a(T)|\le1.6312$ on $[-\frac12,\frac12]$. Since $h=(h-I_Th)+I_T(h-I_Rh)+I_TI_Rh$, we can take

$$Y_0=2.69\,h_*+0.000515\,(T_4+1.64\,R_4). \tag{3.14}$$

(For functions with values in a normed space the error bound follows from that for real-valued functions by applying real parts of linear functionals of norm $1$.)

**(ii) The columns $\tau$, $s$ and $2\le|j|\le J$, $J=N+\lceil n/2\rceil$.** With $D(T,R)=D_xH(\bar x;\sigma,c)$,

$$\|(I-AD(T,R))e_i\|\le\|(I-AD(0,0))e_i\|+\tfrac12\sup_Q\|A\,\partial_TD\,e_i\|+\tfrac12\sup_Q\|A\,\partial_RD\,e_i\| .$$

By the mirror symmetry the columns $j$ and $-j$ have the same norm.

**(iii) The columns $|j|>J$.** The program checks $S\le1$. By (3.6) $\sum_l(|\mathcal A_l|+|\mathcal B_l|)$ is at most

$$\Sigma=2d^+(O_0+SV_0)+3c^+S\,(O_0^2+2O_0V_0+SV_0^2)$$

for odd $j$, and at most $2d^+S(O_0+V_0)+3c^+(SO_0^2+2S^2O_0V_0+S^2V_0^2)\le\Sigma$ for even $j$. In the rows $|k|>N$ the factor $|k|$ of the norm cancels the factor $1/|k|$ of $A$, so they contribute at most $\frac1{\tau_m}\big(|j||\bar\tau-\tau_m|+1+\Sigma\big)$ to $\|(I-AD)e_j\|$. In the rows $0<|k|\le N$ there are only entries with $|k-j|>J-N$. So

$$\frac{\|(I-AD)e_j\|}{|j|}\le\frac1{\tau_m}\Big[\sup_Q|\bar\tau-\tau_m|+\frac{1+\Sigma}{J+1}\Big]+\frac M{J+1}\,\max_{j\text{ odd},\,j\text{ even}}\ \sup_Q\sum_{|l|>J-N}(|\mathcal A_l|+|\mathcal B_l|). \tag{3.15}$$

Let $Z_0$ be the largest of (3.15) and of the bounds (ii), divided by the weights.

**(iv) The change of $D_xH$ in the ball.** For a sequence $u$ let $|u|=(\sum_{k\ \mathrm{odd}}|u_k|,\sum_{k\ \mathrm{even}}|u_k|)$. For pairs $U=(U_1,U_0)$, $V$, $W$ of nonnegative numbers and $s\geq0$ let

$$q(s;U,V)=U_1V_1+s\,(U_1V_0+U_0V_1+U_0V_0),$$
$$t(s;U,V,W)=s\,(U_1V_1W_1+U_0V_1W_1+U_1V_0W_1+U_1V_1W_0)+s^2(U_1V_0W_0+U_0V_1W_0+U_0V_0W_1+U_0V_0W_0),$$

and $q'$, $t'$ their derivatives with respect to $s$. Then $q(|s|;|u|,|v|)$ bounds the $\ell^1$-norm of the sequence $\sum_{j+l=k}c_{jl}u_jv_l$, and $t,q',t'$ do the same for the sums with $d_{jlm}$, $c'_{jl}$, $d'_{jlm}$. Each of the quantities $z,p,p^1$ has a pair that bounds its value at $\bar x$, and a larger pair that bounds (value at $\bar x$) + (change in the ball), by (3.13):

$$z:\ (O_0,V_0),\ \ (O_0+\tfrac E3,V_0+\tfrac E2);\qquad p:\ (O_0,V_0),\ \ (O_0+\tfrac E3+\delta O_1,V_0+\tfrac E2+\delta V_1);\qquad p^1:\ (O_1,V_1),\ \ (O_1+E+\delta O_2,V_1+E+\delta V_2).$$

For $f\in\{q,t,q',t'\}$ let $\mathrm{Inc}f(\cdot)$ be the value of $f$ at $S+\frac E8$ and the larger pairs minus the value of $f$ at $S$ and the first pairs. *$\mathrm{Inc}f$ bounds the change of the sum with the majorant $f$:* expand the sum at $x$ as a polynomial in $\bar x$ and the changes; every term except the value at $\bar x$ contains at least one change, and it is bounded by the corresponding term in the expansion of $f$, which has nonnegative coefficients. Fixed sequences have equal pairs; the unit sequence at an odd (even) index has the pair $(1,0)$ ($(0,1)$). By (3.6) the change of the column $i$ of $D_xH$, divided by $w_i$, is at most

$$K_\tau=\tfrac1{16}\big[E+\kappa\big(E+\delta(O_2+V_2)+d^+\mathrm{Inc}q(p^1,z)+c^+\mathrm{Inc}t(p^1,z,z)\big)\big],\qquad K_s=\tfrac18\big[d^+\mathrm{Inc}q'(p,z)+c^+\mathrm{Inc}t'(p,z,z)\big],$$
$$K_{\epsilon}=\tfrac E{16}+\delta\big[1+d^+q(S;\epsilon,z)+c^+t(S;\epsilon,z,z)\big]+\tfrac1{j_\epsilon}\big\{d^+[\mathrm{Inc}q(\epsilon,z)+\mathrm{Inc}q(p,\epsilon)]+c^+[\mathrm{Inc}t(\epsilon,z,z)+2\,\mathrm{Inc}t(p,\epsilon,z)]\big\} \tag{3.16}$$

with $\epsilon=(1,0)$, $j_\epsilon=3$ for odd $j$ and $\epsilon=(0,1)$, $j_\epsilon=2$ for even $j$. (In the column $j$ the diagonal term changes by at most $|j|(\frac E{16}+\delta)$, and the factor $e^{-ij\omega}$ by at most $|j|\delta$.) With $K=\max(K_\tau,K_s,K_{(1,0)},K_{(0,1)})$ the number $Z=Z_0+MK$ satisfies (3.9). The program takes $E=\frac32Y_0/(1-Z_0)$ and checks $Z<1$ and $Y_0+ZE<E$.

**(v) Signs.** The program checks $\bar\tau-\frac E{16}>0$ on $Q$, and $\bar s-\frac E8>0$ on $Q$ except in the first cell of a strip.

**(vi) The derivative along the curve.** Let $\bar v=\partial_T\bar x=(\bar v_\tau,\bar v_s,(\bar v_k))$ and $v_i=\sup_Q\big(\sum_{\mathrm{odd}}|k|^i|\bar v_k|,\sum_{\mathrm{even}}|k|^i|\bar v_k|\big)$, $i=0,1$. The expression in (3.10) is the derivative of $H$ at $x$ in the direction in which $x$ changes by $\bar v$ and $\sigma$ by $d$. In this direction $\omega$ changes by $w=d$ (mode $\omega$) or $w=d\,\tau+\alpha\bar v_\tau$ (mode $\alpha$), and $p_k$ by $g_k=e^{-ik\omega}(\bar v_k-ikw\,z_k)$. So

$$[\partial_TH+D_xH\bar v]_k=ik\bar v_\tau z_k+ik\tau\bar v_k+g_k+(1-c)\sum\big[c_{jl}(g_jz_l+p_j\bar v_l)+\bar v_sc'_{jl}p_jz_l\big]-c\sum\big[d_{jlm}(g_jz_lz_m+2p_j\bar v_lz_m)+\bar v_sd'_{jlm}p_jz_lz_m\big].$$

Let $W=|d|$, $\Delta W=0$ in the mode $\omega$ and $W=|d|\sup_Q\bar\tau+\kappa\sup_Q|\bar v_\tau|$, $\Delta W=|d|\frac E{16}$ in the mode $\alpha$. Then $|w|\le W$ at $\bar x$, $w$ changes by at most $\Delta W$, and $g$ has the pairs

$$g=v_0+W(O_1,V_1),\qquad g^+=g+\delta\big(v_1+W(O_2,V_2)\big)+(W+\Delta W)(E,E)+\Delta W(O_1,V_1).$$

With these pairs and with the principle of (iv) the change of the expression in the ball is at most

$$K_T=|\bar v_\tau|E+\tfrac E{16}|v_1|_1+|g^+-g|_1+d^+\big[\mathrm{Inc}q(g,z)+\mathrm{Inc}q(p,v_0)+|\bar v_s|\mathrm{Inc}q'(p,z)\big]+c^+\big[\mathrm{Inc}t(g,z,z)+2\mathrm{Inc}t(p,v_0,z)+|\bar v_s|\mathrm{Inc}t'(p,z,z)\big], \tag{3.17}$$

where $|\cdot|_1$ is the sum of the two components and $|\bar v_\tau|$, $|\bar v_s|$ stand for the suprema over $Q$. At $x=\bar x$ the expression $A[\partial_TH+D_xH\bar v]$ is $\partial_Th$. For a real-valued function $h-I_Th$ vanishes at the four nodes, so its derivative vanishes at three points $\xi_1,\xi_2,\xi_3$ between them, $(I_Th)'$ is the quadratic interpolation of $h'$ at these points, and $|(h-I_Th)'|\le\frac16\max|(T-\xi_1)(T-\xi_2)(T-\xi_3)|\,T_4\le\frac16\cdot\frac29\,T_4$; for the values in $\mathcal X$ we apply this to real parts of functionals again. Moreover $\sum_a|\ell_a'(T)|\le20$ on $[-\frac12,\frac12]$. So $\|\partial_Th\|\le\frac{T_4}{27}+20\,(1.6312\,h_*+\frac{R_4}{24\cdot81})$, and (3.10) holds with

$$\varrho=\frac{0.0371\,T_4+33\,h_*+0.0104\,R_4+MK_T}{1-Z}. \tag{3.18}$$

So $\partial_T\tau\in\bar v_\tau\pm\frac\varrho{16}$ and $\partial_Ts\in\bar v_s\pm\frac\varrho8$. The program checks for all these values, for $\tau\in\bar\tau\pm\frac E{16}$ and on all of $Q$: in the mode $\omega$ (where $d<0$) $\ d\,\tau-\omega\,\partial_T\tau>0$; in the mode $\alpha$ (where $d>0$) $\ \partial_T\tau<0$. This is (iii) of Proposition 3.3.

**(vii) The first cell.** Here $\sigma=\frac\pi2$ for $T=-\frac12$. As $x^*(c)$ is affine in $c$, $\bar x(-\frac12,R)-x^*(c)=\sum_b\ell_b(R)(\bar x_{1b}-x^*(c_b))$ with the values $c_b$ of $c$ at the nodes. The program checks $1.64\max_b\|\bar x_{1b}-x^*(c_b)\|<E$. So $x^*(c)$ lies in the ball, and $x(-\frac12,R)=x^*(c)$ by uniqueness. It also checks $\partial_Ts>0$. So $s>0$ for $T>-\frac12$.

### 3.5 The end of the curve

In the last cell of a strip let $T=\frac12$. For a fixed angle $\theta_*$ (chosen by the program) let $\bar o,\bar e$ be the sums of $\bar z_ke^{ik\theta_*}$ over the odd and over the even $k$, $\bar y=\sqrt{\bar s}\,\bar o+\bar s\,\bar e$, $\bar a=\omega/\bar\tau$ (mode $\omega$) or $\bar a=\alpha$ (mode $\alpha$), and $\bar X=\bar a-\ell(1)+\ell(e^{-p\bar a})-\eta$. By (3.13) the numbers $y(\theta_*)$ and $a_*$ of the orbit satisfy

$$|y(\theta_*)-\bar y|\le\sqrt{\bar s+\tfrac E8}\,\tfrac E3+\frac{|\bar o|\,E}{16\sqrt{\bar s-E/8}}+\big(\bar s+\tfrac E8\big)\tfrac E2+|\bar e|\tfrac E8=:\Delta_y,\qquad|a_*-\bar a|\le\Delta_a:=\frac{\bar aE}{16\bar\tau-E}\ \text{ or }\ 0 ,$$

because $|\sqrt s-\sqrt{\bar s}|\le|s-\bar s|/(2\sqrt{\bar s-E/8})$. The function $a\mapsto a-\ell(1)+\ell(e^{-pa})-\eta$ has a derivative in $(0,1)$, and $|(\log f_c')'|=|1-c-2cf_c|\le p\le2$. So if $\Delta_a\le0.04$, $f_c$ at the number in (3.12) is at most $f_c(\bar X)+1.1f_c'(\bar X)\Delta_a$. The program checks

$$\bar y-f_c(\bar X)-\Delta_y-1.1f_c'(\bar X)\Delta_a>0,\qquad\bar a-\Delta_a\ge a_0(c),\qquad\Delta_a\leq0.04 \tag{3.19}$$

for all $R\in[-\frac12,\frac12]$, and $\sigma_e>0$: it divides the interval into 16 pieces and uses the centred form $\phi(R)\in\phi(R_0)+\phi'(\text{piece})(R-R_0)$ for $\phi=\bar y-f_c(\bar X)$ and for $\bar a$. This gives (iv) of Proposition 3.3.

### 3.6 Evaluation, rounding, and the result of the program

*Ball arithmetic.* All numbers are computed in ball arithmetic (Arb through python-flint, 64 bits), except the matrices and norms described in the next two paragraphs, which are computed in double precision with error bounds. A supremum over $Q$ is obtained by inserting the ball $[-\frac12,\frac12]$ for $T$ and for $R$, and $[0,\frac14]$ for $T^2$ and $R^2$. The derivatives $\partial_T,\partial_R$ and $\partial_T^4,\partial_R^4$ are coefficients of power series in one additional variable, truncated after the order 1 or 4, whose coefficients are balls that contain the values on all of $Q$; the numbers $e^{-ik\omega}$ for a power series $\omega$ come from the recursion that belongs to $E'=-ik\omega'E$. All sums are finite, because $\bar z_k=0$ for $|k|>n$: $H(\bar x)$ has only modes $|k|\le3n$.

*Matrices.* $A_N$ is a floating-point inverse $B$ of the block $0<|k|\le N$ of $D(0,0)$, replaced by $\frac12(B+B')$ where $B'$ is the image of $B$ under the mirror map; the program checks that the result commutes with the mirror map exactly. The entries of $D(0,0)$, $\partial_TD$, $\partial_RD$ in the rows $0<|k|\le N$ and the columns $\tau$, $s$, $2\le j\le J$ are converted into double-precision numbers $m_{ki}$ and radii $r_{ki}$ such that the entry differs from $m_{ki}$ by at most $r_{ki}$ on $Q$. For the columns $j$ they are formed by (3.6) as products $e^{-ij\omega}\cdot\mathcal A_{k-j}$ plus $\mathcal B_{k-j}$ in double precision; $r$ contains the radii of the factors and $2^{-48}$ times the sum of the absolute values of the terms. The product $X=A_Nm$ is computed in double precision as four products of real matrices. Let $u=2^{-53}$. In a sum of $n'=2N$ products that is computed in any order, each term carries at most $n'$ factors $1+\delta$ with $|\delta|\le u$ (a fused multiply-add only removes factors; we assume that the BLAS library forms every entry as the sum of its $n'$ products, as OpenBLAS does, and not by a fast matrix multiplication of Strassen type). So each entry of a real product has an error of at most $1.01\,n'u$ times the same entry of the product of the absolute values, and as $|\mathrm{Re}\,a|+|\mathrm{Im}\,a|\le\sqrt2|a|$,

$$|(A_ND)_{ki}-X_{ki}|\le\big(|A_N|\,r\big)_{ki}+4(n'+8)u\,\big(|A_N||m|\big)_{ki}+2^{-50}|X_{ki}|\,, \tag{3.20}$$

with the additional term $2^{-50}$ if the identity is subtracted. The norms of the columns, $M$ and $\|Au\|$ are sums of nonnegative double-precision numbers (always fewer than $10^6$ terms); they are multiplied by $1+2^{-30}$, and $10^{-280}$ is added for underflow (not for $M$, where the factor suffices because $M\ge1/\tau_m$).

*Rows $|k|>N$.* There $A$ divides by $ik\tau_m$, and the weight $|k|$ cancels. So only $\frac1{\tau_m}\sum_{|k|>N}|D_{ki}|$ is needed: for $D(0,0)$ with the absolute values of the entries, for the derivatives with the triangle inequality. These sums are computed in double precision too, some of them as differences $C-C'$ of a sum $C$ over all $k$ and a part $C'$ of it. Such a sum has at most $4n+1$ terms, so the error of the difference is at most $3(4n+1)uC<2^{-40}C$ (in all cells $n\le103$), and at least $2^{-40}C$ is added. In the columns $N<j\le J$ the identity is taken into account by replacing $ij\tau$ on the diagonal with $ij(\tau-\tau_m)$. The same method gives $\|Au\|$ for the sequences $u$ in (3.14), and $M=\max\{\frac1{\tau_m},\max_k\sum_iw_i|A_{ik}|\}$.

*What the program chooses without proof:* the centres $\bar x_{ab}$ (Newton's method in double precision at the 16 nodes, made exactly symmetric, which is checked), the sequence $\sigma_i$, the numbers $n$, $N$, and the angle $\theta_*$. If a cell fails, a shorter cell is tried; if a strip fails, it is divided. As a test of the programming (not a step of the proof) every cell compares $D_xH(\bar x)v$ for a random $v$, computed from (3.6), with the derivative of (3.3) computed by power series.

**Result.** `certify_family.py` verifies all conditions of Sections 3.2 to 3.5 for the strips and cells in the following table. So Proposition 3.3 is proved. In the table, $Z$ is the largest value of the number in (3.9), $E$ the largest radius, $N$ the largest cutoff, and "margin" is the smallest lower bound for the first expression in (3.19) divided by $f_c'(\bar X)$, that is, in units of $x$.

| $c$ from – to | strips | cells | max $Z$ | max $E$ | max $\|A\|$ | max $N$ | min margin | time (1 process) |
|---|---|---|---|---|---|---|---|---|
| 0 – 0.28 | 88 | 10256 | 0.959 | 1.3e-04 | 365 | 243 | 0.0167 | 6.6 h |
| 0.28 – 0.34 | 42 | 2703 | 0.923 | 3.8e-05 | 216 | 90 | 0.0253 | 0.7 h |
| 0.34 – 0.4 | 41 | 2923 | 0.972 | 4.2e-04 | 97 | 77 | 0.0262 | 1.1 h |
| 0.4 – 0.7 | 91 | 4022 | 0.970 | 7.7e-04 | 123 | 68 | 0.0264 | 1.2 h |
| 0.7 – 0.8 | 32 | 1249 | 0.937 | 3.1e-04 | 259 | 51 | 0.0276 | 0.3 h |
| 0.8 – 0.9 | 67 | 3747 | 0.789 | 2.3e-04 | 639 | 52 | 0.0278 | 0.9 h |
| 0.9 – 1 | 118 | 10131 | 0.703 | 1.5e-04 | 1336 | 52 | 0.0277 | 2.6 h |
| all | 479 | 35031 | 0.972 | 7.7e-04 | 1336 | 243 | 0.0167 | 13.3 h |

∎

*A second verification (not needed for the proof).* The referee of this section wrote a certificate program of their own for (3.3): own cells and centres, Taylor polynomials in $T$ and $R$ with remainders, ball arithmetic for all matrices, no BLAS. Another referee derived its bounds and confirmed that it proves Proposition 3.3, after one formal correction (`reviews/review5_second_program.md`). With the corrections recommended there, which the author of this text made and which are checked in `reviews/review9_last_check.md`, it verified all 479 strips of the partition in `strips.json` (21618 cells of its own, largest $Z$ 0.948; finished on 2027-01-01 12:04 UTC). Programs and output are in `reviews/ext_B_all/`.

## 4. Slow orbits for large $\alpha$

### 4.1 Notation

Let $0\le c\le1$. We write $a=\alpha$ and use the time $s=at$ (this $s$ has nothing to do with the $s$ of Section 3). In this time (1.3) with $\mu=a$ becomes

$$x'(s)=1-F(s-a),\qquad F=\Phi(x),\qquad\Phi(x):=1+f_c(x)=\frac p{c+e^{-px}} . \tag{4.1}$$

A SOPS has phases longer than $a$ and the least period $P=aL$. We use the following properties of $\Phi$; for $c=0$, $1/c$ and $p/c$ stand for $\infty$.

* $\Phi$ increases from $0$ to $p/c$, $\Phi(0)=1$, $-1<f_c<1/c$, and $x\ge0$ if and only if $F\ge1$.
* $\Phi'=\Phi\,(p-c\Phi)=p^2e^{-px}/(c+e^{-px})^2$, so $0<\Phi'\le p\Phi$. $(\log\Phi)'=p-c\Phi$ decreases in $x$; it is at most $p$, and at least $p-c=1$ for $x\le0$. $(\log\Phi')'=p-2c\Phi\ge1-c$ for $x\le0$. So $\Phi'$ increases on $(-\infty,0]$, where it is at most $\Phi'(0)=1$. $\hfill(4.2)$
* With $\ell$ from (3.11), $\frac d{dx}\ell(e^{px})=\Phi(x)$. So
$$\int_u^v\Phi=\ell(e^{pv})-\ell(e^{pu}),\qquad\int_{-\infty}^v\Phi=\ell(e^{pv});\qquad0\le\ell(u)\le u,\quad0<\ell'\le1. \tag{4.3}$$
* $\mathbb F(x):=\int_0^xf_c=\ell(e^{px})-\ell(1)-x$ is convex with $\mathbb F(0)=0$. For $c>0$, with $\Lambda(x):=\log\Phi(x)$,
$$\mathbb F(x)=\frac{x-\Lambda(x)}c,\qquad\Lambda'=p-c\Phi=1-cf_c . \tag{4.4}$$
(The derivatives of both sides agree, and both sides vanish at $0$.)

For fixed $x\ne0$, $f_c(x)$ decreases in $c$: with $u=e^{px}$, $\partial_cf_c(x)=\frac{u(px+1-u)}{(1+cu)^2}<0$. So $\Phi(x)$ for all $x$, $\mathbb F(x)$ for $x\ge0$ and (by concavity of the logarithm) $\ell(u)$ for $u\ge0$ decrease in $c$ too. The program uses this to enclose them for all $c$ in an interval.

### 4.2 Good orbits

Let $\eta=0.03$. For $a>0$ let $\varepsilon=\varepsilon(a)=e^{-pa}$.

**Definition.** A **good orbit** at $a$ is a periodic solution $x$ of (4.1) that is slowly oscillating, that is, $x>0$ on $(0,z)$, $x<0$ on $(z,P)$, $x(s+P)=x(s)$ with $z>a$ and $P-z>a$, normalised by $x(0)=0<x'(0)$, and that satisfies

$$x(a)\ge a-\ell(1)+\ell(\varepsilon)-\eta . \tag{4.5}$$

*Meaning of (4.5).* By (4.1) $x(-t)=-t+\int_0^tF(-a-t')dt'\ge-t$ for $t\ge0$, so $F(s)\ge\Phi(s)$ for $s\le0$. With $x(a)=a-\int_{-a}^0F$ and (4.3),

$$\mathfrak e:=\int_{-a}^0\big(F(s)-\Phi(s)\big)ds=a-\ell(1)+\ell(\varepsilon)-x(a)\ \ge0 . \tag{4.6}$$

So (4.5) says $\mathfrak e\le\eta$: on $[-a,0]$ the orbit is close to the straight line $x=s$. Since $x<0$ on $(-a,0)$ and $x>0$ on $(0,z)$, (4.1) shows that $x$ increases on $[0,a]$, decreases on $[a,z+a]$ and increases on $[z+a,P+a]$. So $x(a)=\max x$, and by (3.12) **the orbit at $a_*$ in Corollary 3.4 is a good orbit**, in the time $s=a_*t$.

### 4.3 The numbers of a window

We give bounds that hold for all good orbits with $a\ge a_0$. There are seven **windows** for $c$, each with its number $a_0$. Every $c\in[0,1]$ lies in a window with $a_0=a_0(c)$, see (3.1):

| window | I | II | III | IV | V | VI | VII |
|---|---|---|---|---|---|---|---|
| $c$ from – to | 0 – 0.28 | 0.28 – 0.32 | 0.32 – 0.4 | 0.4 – 0.7 | 0.7 – 0.8 | 0.8 – 0.9 | 0.9 – 1 |
| $a_0$ | 3.6 | 3.8 | 3.8 | 3.7 | 4.0 | 4.4 | 4.8 |

Fix a window and a number $c$ in it. We define numbers that depend only on $c$, on $a_0$ and on a few numbers that the program chooses ($\rho$ below, $d_0$, $N$, $v_0$ in Section 5). The inequalities marked with ▸ are checked by the program `check_tail_family.py` for all $c$ of the window (Lemma 4.1). Let

$$\varepsilon_0=e^{-pa_0},\quad y_0=a_0-\ell(1)-\eta,\quad q=e^{p\eta},\quad\mathcal K=e^{p\ell(1)},\quad\varsigma_0=e^{-py_0}=q\mathcal K\varepsilon_0,\quad\tilde c=c+q(\mathcal K-1)\varepsilon_0;\qquad▸\ y_0>2; \tag{4.7}$$

$$\lambda=\mathbb F(y_0)/y_0,\qquad t_0>0\ \text{ with }\ \mathbb F(t_0)=y_0; \tag{4.8}$$

$$X_2=\frac1{\tilde c}\log\frac{q+\tilde c/\varepsilon_0}{q+\tilde c}-2a_0+\ell(1)-\ell(\varepsilon_0)-\begin{cases}0&\text{if }2\varsigma_0\le1-c,\\2\varsigma_0/(cp)&\text{otherwise;}\end{cases} \tag{4.9}$$

$$\delta_z=\frac{(-X_2)^+}\lambda,\qquad A_0=X_2+\lambda t_0,\qquad m=\min\Big\{f_c\big(\underline x(t_0)\big),\ \lambda-\frac{(-X_2)^+}{a_0}\Big\};\qquad▸\ A_0>0,\ m>0, \tag{4.10}$$

where $\underline x$ is the function (4.14) for $a=a_0$;

$$g_1=(1+\lambda)t_0-2a_0+X_2+c\big[\ell(1)-\ell(e^{-pA_0/c})\big]\ \ (\text{without the last term if }c=0);\qquad▸\ g_1>-a_0; \tag{4.11}$$

$$\rho\ \text{ any number with }\quad▸\ \ell(1)/m+\ell(\varepsilon_0e^{p\rho})<\rho<a_0 . \tag{4.12}$$

Finally one of the following two conditions is checked:

$$▸\ c-3+\frac{p(1-\varsigma_0)}{c+\varsigma_0}>0\qquad\text{or}\qquad▸\ \frac{y_0^2(1-c)^2}c+\frac{\Lambda(t_0)\,[\Lambda(y_0)-y_0\Lambda'(y_0)]}c-\frac{p^2y_0^2\varsigma_0}{c^2}>0,\ \ \Lambda(y_0)-y_0\Lambda'(y_0)>0. \tag{4.13}$$

**Lemma 4.1** (computer-assisted). *For all seven windows and all $c$ in them there are numbers $\rho$, $d_0$, $N$, $v_0$, and bounds for the other numbers in the sense of the next paragraph, such that all inequalities marked with ▸ in Sections 4 and 5 are true.*

*Rounding.* All statements and proofs below remain true if

* $\lambda$, $t_0$, $X_2$, $A_0$, $m$, $g_1$, $v_5$, $\mu_-$, $\Phi(y_0)$ (where it serves as a lower bound of $F(a)$) and the values $D(v)=v/c$ for $v<0$ in Section 4.5 (the program divides by the left end of the interval of $c$) are replaced by smaller numbers, with $\lambda,t_0>0$, and
* $\delta_z$, $\bar h$, $H_*$, $\mathfrak e_*$, $w$, $\varphi$, $j_0$, $\delta(t)$, $W_+(t)$, $\mathcal R(t)$, $q_a$, $r$, $q_z$, $\mu_+$, $k_1$, $b$, $\beta$, $\frac1m$, $1+\frac{\delta_zp^2}{4c}$, $\Phi(\rho-a_0)$, $\Phi(\rho-2a_0)$, $\gamma_2$, $\gamma_3$, $F_3$, $\hat F$, $\nu_1$, $n_a$, $n_b$, $\mathcal J$, $\Psi$, $\kappa$ by larger ones,

each time in the order of the definitions, because they are used only as lower or as upper bounds. There is one exception, the first condition in (4.19): it is checked for the replaced numbers $X_2$ and $g_1$, and the proof of Lemma 4.4 uses it only for them. The program makes use of all this.

*Evaluation.* The program divides each window into intervals of $c$ and calculates with balls that contain the values for all $c$ of an interval; $\Phi$, $\mathbb F$ and $\ell$ are enclosed by means of their monotonicity (end of Section 4.1). An inequality counts as true only if it is true for all points of the balls. If it is undecided which case of a definition applies, the less favourable one is taken. An interval of $c$ for which an inequality is not verified is divided further.

The integrals over $[0,a_0]$ in (4.21), (4.23) and (5.5) are bounded by upper sums with $300$ equal steps. On each step the first entry of the maximum in (4.21) is largest at the left end and the second one at the right end; $\bar h$ and $W_+$ increase, $\delta$ decreases, and the factor in front of the bracket in (4.23) has the primitive $-\ell(e^{-pt})$. So in (5.5) the program takes $-t$ and $\delta$ at the left end and $\bar h$ and $W_+$ at the right end of a step. The other integrals are given in closed form.

*The case $c=0$.* Here $D(v)$ in Section 4.5 is defined only for $v\ge0$, and factors $1+\frac{\delta_zp^2}{4c}$ are to be read as $1$. For intervals that contain $c=0$ the program therefore requires $2\varsigma_0\le1-c$ in (4.9), the first of the two conditions in (4.13), $g_1\ge0$ in (4.19), $\delta_z=0$ in (5.13), $v_5\ge0$ in (5.20) and the conditions for $\nu_1=1$ in Step 5. For these intervals it omits the last term in (4.11), which is nonnegative for $c>0$, and if $2\delta(t)<1$ it uses $\frac p{4(1-\delta(t))}$ for $\mathcal R(t)$, which is not smaller than $\delta(t)$, the value for $c=0$.

For $a\ge a_0$ let $y=a-\ell(1)-\eta$, $\varsigma=e^{-py}$, $\lambda(a)=\mathbb F(y)/y$, $\mathbb F(t_0(a))=y$, let $X_2(a)$ be the expression (4.9) with $a$ in place of $a_0$ and *without* the last term, $A_0(a)=X_2(a)+\lambda(a)t_0(a)$, $g_1(a)$ the expression (4.11) with these functions, and

$$\underline x(v)=v-\ell(\varepsilon e^{pv})+\ell(\varepsilon)-\eta . \tag{4.14}$$

**Lemma 4.2 (monotonicity in $a$).** *For all $a\ge a_0$: $\lambda(a)\ge\lambda$, $t_0\le t_0(a)\le a$, $X_2(a)\ge X_2$, $A_0(a)\ge A_0$, $g_1(a)\ge g_1$; $\underline x(v)$ increases in $a$ (for fixed $v\ge0$) and in $v\in[0,a]$; (4.12) holds with $\varepsilon$, $a$ in place of $\varepsilon_0$, $a_0$.*

*Proof.* $y$ increases, so $\lambda(a)$ (convexity of $\mathbb F$) and $t_0(a)$ do. Since $\mathbb F$ and $\ell(1)$ decrease in $c$, $\mathbb F(a)\ge\int_0^a\tanh=\log\cosh a\ge a-\log2\ge a-\ell(1)>y$, so $t_0(a)\le a$. We have $\partial_\varepsilon[\ell(\varepsilon)-\ell(\varepsilon e^{pv})]=\frac1{1+c\varepsilon}-\frac{e^{pv}}{1+c\varepsilon e^{pv}}\le0$ for $v\ge0$, and $\partial_v\underline x(v)=1-\Phi(v-a)\ge0$ for $v\le a$. (4.12) is clear.

*$X_2(a)$.* Put $\tilde c(a)=c+q(\mathcal K-1)\varepsilon$. Since $\frac d{dv}\log(q+\tilde ce^{pv})=\frac{\tilde cp}{\tilde c+qe^{-pv}}$, the first term of (4.9) is

$$\int_0^a\frac{p\,dv}{\tilde c(a)+q\,e^{-pv}} . \tag{4.15}$$

$\tilde c(a)$ and $\ell(\varepsilon)$ decrease in $a$, and $\tilde c(a)+q\varepsilon=c+\varsigma$. So

$$X_2'(a)\ge\frac p{c+\varsigma}-2=\frac{1-c-2\varsigma}{c+\varsigma} . \tag{4.16}$$

If $2\varsigma_0\le1-c$, this is nonnegative for all $a\ge a_0$. Otherwise it is at least $-2\varsigma/c$, and $\int_{a_0}^\infty\varsigma\,da=\varsigma_0/p$.

*$g_1(a)$ and $A_0(a)$.* By the definitions $t_0'(a)=1/f_c(t_0(a))\ge c$ and $\lambda'(a)=\frac{f_c(y)-\lambda(a)}y\ge0$. So

$$A_0'(a)\ge\frac p{c+\varsigma}-2+c\lambda(a)+(f_c(y)-\lambda(a))\frac{t_0(a)}y=\frac p{c+\varsigma}-2+cf_c(y)+(f_c(y)-\lambda(a))\Big(\frac{t_0(a)}y-c\Big).$$

Since $cf_c(y)=c\Phi(y)-c=\frac{c(1-\varsigma)}{c+\varsigma}=1-\frac{p\varsigma}{c+\varsigma}$, the right-hand side is $2-c+\mathfrak d(a)$ with

$$\mathfrak d(a)=c-3+\frac{p(1-\varsigma)}{c+\varsigma}+(f_c(y)-\lambda(a))\Big(\frac{t_0(a)}y-c\Big). \tag{4.17}$$

Here $f_c(y)\ge\lambda(a)$ by convexity, and $t_0(a)\ge cy$ because $\mathbb F(cy)\le cy\sup f_c\le y$. We show $\mathfrak d(a)>0$. If the first condition in (4.13) holds, this is clear, because $\varsigma$ decreases in $a$. Otherwise $c>0$, and by (4.4) $f_c(y)-\lambda(a)=\frac{yf_c(y)-\mathbb F(y)}y=\frac{\Lambda(y)-y\Lambda'(y)}{cy}$ and $t_0(a)-cy=t_0(a)-c\,\mathbb F(t_0(a))=\Lambda(t_0(a))$. With $c-3+\frac pc=\frac{(1-c)^2}c$ and $\frac pc-\frac{p(1-\varsigma)}{c+\varsigma}=\frac{p^2\varsigma}{c(c+\varsigma)}$,

$$y^2\,\mathfrak d(a)=\frac{y^2(1-c)^2}c-\frac{p^2y^2\varsigma}{c(c+\varsigma)}+\frac{\Lambda(t_0(a))[\Lambda(y)-y\Lambda'(y)]}c .$$

The first term increases in $a$; $y^2\varsigma=y^2e^{-py}$ decreases for $y\ge2$; $\Lambda(t_0(a))>0$ increases, and $\Lambda(y)-y\Lambda'(y)$ has the derivative $-y\Lambda''(y)\ge0$ in $y$. So the second condition in (4.13) gives $\mathfrak d(a)>0$ for all $a\ge a_0$.

Hence $A_0'(a)>0$, and $A_0(a)\ge A_0(a_0)\ge A_0$. In the same way $g_1'(a)=t_0'(a)+A_0'(a)-2+\Phi(-A_0(a)/c)A_0'(a)\ge c+A_0'(a)-2\ge\mathfrak d(a)>0$, where the term with $\Phi$ is the derivative of the last term in (4.11) (absent for $c=0$). So $g_1(a)\ge g_1(a_0)\ge g_1$. ∎

### 4.4 Bounds for the pulse and the negative phase

From now on $x$ is a good orbit at some $a\ge a_0$, for a number $c$ of the window, with the zeros $0,z,P$.

**Lemma 4.3.** *(a) $\underline x(v)\le x(v)\le v$ for $0\le v\le a$, and $y\le x(a)\le a-\ell(1)+\ell(\varepsilon)$.*

*(b) $x(a+v)\ge y-\mathbb F(v)$ for $0\le v\le a$, and $z-a\ge t_0(a)\geq t_0$.*

*(c) $x(2a)\le-X_2(a)$, and $x(2a+v)\le-X_2(a)-\lambda(a)\min(v,a)$ for $0\le v\le z-a$.*

*(d) $z\le2a+\delta_z$ and $z<3a$, and $A:=-x(z+a)\ge X_2(a)+\lambda(a)\min(z-a,a)\ge A_0$.*

*(e) $-\frac vc\le x(z+v)\le-mv$ for $0\le v\le a$; the left inequality holds for all $v\ge0$ with $z+v\le P$.*

*(f) $\int_z^{P-a}F\le\rho$; $\;x(s)\le-(P-s)+\rho$ for $z+a\le s\le P$; $\;P-4a\ge g_1$; $\;P\ge z+a+A$.*

*Proof.* (a) For $0\le v\le a$, $x(v)=v-\int_{-a}^{v-a}F$. By (4.6) and (4.3) $\int_{-a}^{v-a}F$ lies between $\int_{-a}^{v-a}\Phi(s)ds=\ell(\varepsilon e^{pv})-\ell(\varepsilon)\ge0$ and this number plus $\eta$.

(b) $x(a+v)=x(a)-\int_0^vf_c(x(\sigma))d\sigma\ge y-\int_0^vf_c(\sigma)d\sigma$ by (a). This is positive for $v<t_0(a)$.

(c) $-x(2a)=-x(a)+\int_0^a(F-1)\ge-2a+\ell(1)-\ell(\varepsilon)+\int_0^a\Phi(\underline x(v))dv$. The function $u\mapsto e^{p\ell(u)}=(1+cu)^{p/c}$ ($e^u$ for $c=0$) is convex, $1$ at $u=0$ and $\mathcal K$ at $u=1$. So $e^{p\ell(u)}\le1+(\mathcal K-1)u$ on $[0,1]$, and with $u=\varepsilon e^{pv}$, $e^{-p\underline x(v)}\le qe^{-pv}(1+(\mathcal K-1)\varepsilon e^{pv})=qe^{-pv}+q(\mathcal K-1)\varepsilon$. So $\int_0^a\Phi(\underline x)\ge$ (4.15), which proves the first claim.

Next, $x(2a+v)=x(2a)-\int_0^vf_c(x(a+\sigma))d\sigma$. Let $b=\min(z-a,a)$. On $[0,b]$ the function $\sigma\mapsto f_c(x(a+\sigma))$ decreases and is nonnegative, and $\sigma\mapsto f_c(x(\sigma))=-\frac d{d\sigma}x(a+\sigma)$ increases. By Chebyshev's inequality for monotone functions

$$\frac1b\int_0^bf_c(x(a+\sigma))d\sigma\ \ge\ \frac{\int_0^bf_c(x(a+\sigma))f_c(x(\sigma))d\sigma}{\int_0^bf_c(x(\sigma))d\sigma}=\frac{\mathbb F(x(a))-\mathbb F(x(a+b))}{x(a)-x(a+b)}\ \ge\ \frac{\mathbb F(x(a))}{x(a)}\ \ge\ \lambda(a),$$

because $x(a+b)\ge0$, $\mathbb F$ is convex with $\mathbb F(0)=0$, and $x(a)\ge y$. As $f_c(x(a+\cdot))$ decreases, its mean value over $[0,v]$, $v\le b$, is not smaller than that over $[0,b]$. So $\int_0^vf_c(x(a+\sigma))d\sigma\ge\lambda(a)v$ for $v\le b$. If $z-a>a$ and $a\le v\le z-a$, the integral is at least its value at $v=a$.

(d) If $z>2a$, then $0=x(z)\le-X_2(a)-\lambda(a)\min(z-2a,a)$ by (c). Since $X_2(a)+\lambda(a)a\ge A_0(a)>0$, the minimum is not $a$. So $z-2a\le-X_2(a)/\lambda(a)$. This is at most $\delta_z$; it is also less than $t_0(a)\le a$, because $A_0(a)>0$. The claim about $A$ is (c) with $v=z-a$, together with $\min(z-a,a)\ge t_0(a)$.

(e) $x(z+v)=-\int_{z-a}^{z-a+v}f_c(x(\sigma))d\sigma$ for $0\le v\le a$, and $f_c<1/c$; for $v>a$, $x(z+v)\ge x(z+a)$. This gives the left inequality. For the right one let first $z\le2a$. On $[z-a,a]$, $x$ increases, so $f_c(x(\sigma))\ge f_c(x(t_0))\ge f_c(\underline x(t_0))\ge m$ (by (b), (a) and Lemma 4.2). On $[a,z]$ the mean value of $f_c(x(\sigma))$ over $[a,a+v']$ is at least $\lambda(a)\ge m$ by the proof of (c). Together the integral is at least $mv$. If $z>2a$, then $f_c(x(\sigma))$ decreases on $[z-a,z]\subset[a,z]$, so its mean value over $[z-a,z-a+v]$ is at least that over $[z-a,z]$, which is $A/a\ge\lambda(a)+X_2(a)/a\ge\lambda-(-X_2)^+/a_0\ge m$.

(f) On $(z,P)$ we have $F<1$. Suppose $\int_z^{s_1}F=\rho$ for some $s_1\in(z,P-a]$. By (e) and (4.3) $\int_z^{\min(s_1,z+a)}F\le\int_0^\infty\Phi(-mv)dv=\ell(1)/m<\rho$. So $s_1>z+a$. For $z+a\le s\le s_1$,

$$x(s)=x(s_1+a)-(s_1+a-s)+\int_{s-a}^{s_1}F\le-(s_1+a-s)+\rho,$$

because $s_1+a\le P$ and $s-a\ge z$. So $\int_{z+a}^{s_1}F\le\int_{-\infty}^{\rho-a}\Phi=\ell(\varepsilon e^{p\rho})$, and $\rho\le\ell(1)/m+\ell(\varepsilon e^{p\rho})<\rho$ by (4.12), a contradiction. So $\int_z^{P-a}F<\rho$. The same formula with $s_1+a$ replaced by $P$ gives the bound for $x(s)$. Further $0=x(P)=-A+(P-z-a)-\int_z^{P-a}F$, that is,

$$P=z+a+A+\int_z^{P-a}F . \tag{4.18}$$

So $P-a-z\ge A\ge A_0(a)$, and by (e) $\int_z^{P-a}F\ge\int_0^{A_0(a)}\Phi(-v/c)dv=c[\ell(1)-\ell(e^{-pA_0(a)/c})]$. With (b) and (d), $P-4a\ge(t_0(a)+a)+a+A_0(a)+\int_z^{P-a}F-4a\ge g_1(a)\ge g_1$. ∎

### 4.5 The past of the pulse

By periodicity the values of $x$ on $[-2a,-a]$ are those on $[P-2a,P-a]$. Put $D(v)=\lambda v$ for $v\ge0$ and $D(v)=v/c$ for $v<0$ (if $c>0$). The program checks

$$▸\ X_2\ge0\ \text{ or }\ g_1\le0;\qquad▸\ g_1\ge0\ \text{ if }c=0 . \tag{4.19}$$

**Lemma 4.4.** *For $0\le t\le a$*

$$x(-a-t)\le\max\{-a-t+\rho,\ -X_2-D(g_1+a-t)\} . \tag{4.20}$$

*Proof.* Let $s^*=P-a-t$. If $s^*\ge z+a$, Lemma 4.3(f) gives $x(s^*)\le-(a+t)+\rho$. Let $s^*<z+a$ and $s^*=2a+v$; so $v<z-a$ and $v=P-4a+a-t\ge g_1+a-t$. If $v\ge0$, then $x(s^*)\le-X_2-\lambda\min(v,a)$ by Lemma 4.3(c) and Lemma 4.2. If $v<0$, then $x(s^*)\le x(2a)+|v|/c\le-X_2-D(v)$, because $|x'|=|f_c(x(\cdot-a))|\le1/c$. Since $D$ increases, both are at most $-X_2-D(g_1+a-t)$ if $v\le a$. Let $v>a$. Then $z>2a$, so $X_2\le X_2(a)<0$ by the proof of Lemma 4.3(d), and $g_1\le0$ by (4.19). So $\min(v,a)=a\ge g_1+a-t$, and the bound holds too. ∎

For $0\le t\le a$ let $h(t)=x(-t)+t=\int_0^tF(-a-t')dt'$, an increasing function, and $H=h(a)$. Let

$$B(t)=\Phi\big(\max\{-a_0-t+\rho,\ -X_2-D(g_1+a_0-t)\}\big),\qquad\bar h(t)=\int_0^tB\qquad(0\le t\le a_0), \tag{4.21}$$

$$H_*=\max\Big\{\bar h(a_0),\ \ell(\varepsilon_0e^{p\rho})+\int_{g_1}^\infty\Phi(-X_2-D(v))dv\Big\}. \tag{4.22}$$

The last integral is $\frac1\lambda\ell(e^{-p(X_2+\lambda g_1)})$ for $g_1\ge0$, and at most $|g_1|\Phi(-X_2+|g_1|/c)+\frac1\lambda\ell(e^{-pX_2})$ for $g_1<0$. Further let

$$\mathfrak e_*=\int_0^{a_0}\frac{p\,e^{-pt}}{1+ce^{-pt}}\big(e^{p\bar h(t)}-1\big)dt+\varepsilon_0(e^{pH_*}-1),\qquad▸\ \mathfrak e_*<\eta, \tag{4.23}$$

$$w=\mathfrak e_*+\varepsilon_0(e^{pH_*}-1),\qquad\varphi=\Phi(-a_0+H_*),\quad▸\ \varphi<1,\qquad j_0=(\delta_z-g_1)^+\big(f_c(-X_2-D(g_1))\big)^+ . \tag{4.24}$$

**Lemma 4.5.** *(a) $h(t)\le\bar h(t)$ for $0\le t\le a_0$, $H\le H_*$, $F(-a)\le\varphi$, and $F(-t)\le\Phi(-t+\bar h(t))$ for $0\leq t\leq a_0$.*

*(b) $\mathfrak e\le\mathfrak e_*<\eta$. So every good orbit satisfies (4.5) with strict inequality.*

*(c) $\int_{-a}^0F(s)F(s-a)ds\le w$.*

*(d) On $[-a,0]$ the function $F$ first decreases (on an interval that may be empty) and then increases. So $\sup_{[-a,s]}F=\max(F(-a),F(s))$ for $-a\leq s\leq0$. Moreover $F(s)\ge e^{-pj_0}F(-a)$ on $[-a,0]$.*

*Proof.* (a) (4.20) and $a\ge a_0$ give $F(-a-t)\le B(t)$ for $0\le t\le a_0$. Integrating $F(-a-t)\le\Phi(-a-t+\rho)+\Phi(-X_2-D(g_1+a-t))$ over $[0,a]$ gives $H\le\ell(\varepsilon e^{p\rho})+\int_{g_1}^{g_1+a}\Phi(-X_2-D(v))dv\le H_*$. So $x(-a)=-a+H\le-a_0+H_*$, and $x(-t)=-t+h(t)$.

(b) For $h\ge0$, $\Phi(-t+h)-\Phi(-t)=\frac{p\,e^{-pt}(e^{ph}-1)}{(1+ce^{-pt})(1+ce^{p(h-t)})}\le\frac{p\,e^{-pt}(e^{ph}-1)}{1+ce^{-pt}}$. So by (4.6) $\mathfrak e=\int_0^a(\Phi(-t+h(t))-\Phi(-t))dt$ is at most the integral in (4.23) plus $\int_{a_0}^\infty pe^{-pt}(e^{pH_*}-1)dt$.

(c) By (4.1) $F(s)F(s-a)=F(s)-\Phi(x(s))x'(s)$. So by (4.3) and (4.6) the integral is $\int_{-a}^0F-\ell(1)+\ell(e^{px(-a)})=\mathfrak e-\ell(\varepsilon)+\ell(\varepsilon e^{pH})\le\mathfrak e+\varepsilon(e^{pH}-1)$.

(d) For $s=-a+t'$, $0\le t'\le a$, $x'(s)=-f_c(x(-2a+t'))$, and $-2a+t'$ corresponds to the point $P-2a+t'>0$ of the period. So $x'(s)<0$ if and only if $P-2a+t'<z$, that is, $t'<z+2a-P$, and $z+2a-P\le\delta_z-g_1$ by Lemma 4.3(d),(f). Hence $x$ decreases at most on $[-a,-a+(\delta_z-g_1)^+]$ and increases afterwards. On this interval $|x'|=f_c(x(-a-t))$ with $t=a-t'$, and by (4.20), where the first entry of the maximum is negative, and the monotonicity of $D$, it is at most $f_c(-X_2-D(g_1))$. So $x(s)\ge x(-a)-j_0$, and $(\log\Phi)'\le p$ gives the last claim. ∎

## 5. The linearised problem

Let $x$ be a good orbit at some $a\ge a_0$, for a number $c$ of a window, with least period $P$, and $G(s)=\Phi'(x(s))$. By (4.2) $0<G\le pF$, and $F'=Gx'=G\,(1-F(\cdot-a))$. So for $u<v$

$$\int_u^vG=F(v)-F(u)+\int_u^vG(\sigma)F(\sigma-a)\,d\sigma . \tag{5.1}$$

**Proposition 5.1.** *Let $0\le c\le1$, $a\ge a_0(c)$, let $x$ be a good orbit at $a$ with least period $P$, and $\vartheta\in\{0,1\}$. Let $\xi\in C(\mathbb R)$ and $\Pi_1\in\mathbb R$ satisfy, for all $s\in\mathbb R$,*

$$\xi(s)=\vartheta\,[F(s-a)-F(-a)]-\int_{-a}^{s-a}G\xi,\qquad\xi(s+P)=\xi(s)-\Pi_1x'(s). \tag{5.2}$$

*If $\vartheta=0$, then $\xi\equiv0$ and $\Pi_1=0$. If $\vartheta=1$, then $\Pi_1\ne0$.*

(For $\vartheta=1$ the solution is the derivative of the orbit with respect to $a$, and $\Pi_1=P'(a)$, see Section 6. For $\vartheta=0$, (5.2) is the boundary value problem for a second Floquet multiplier $1$.) The rest of this section is the proof. Subtracting the first equation at $s+P$ from that at $s$ gives

$$\Pi_1x'(s)=\int_{s-a}^{s+P-a}G\xi . \tag{5.3}$$

The symbols without the argument $a$ are the numbers of the window from Section 4. Put $V=\min(z-a,a)$. So $t_0\le V$.

### 5.1 Two weighted integrals

For $0\le v\le a$ let $Q(v)=\int_0^vG(\sigma)F(\sigma-a)d\sigma$, and let

$$\mathcal M=\int_a^{a+V}G(\sigma)F(\sigma-a)\,d\sigma=\int_0^VG(a+v)F(v)\,dv .$$

The program checks

$$▸\ j_0=0\ \text{ or }\ e^{pj_0}\le p(1-\varphi). \tag{5.4}$$

**Lemma 5.2.** *(a) For $0\le v<a$, $Q(v)\le\frac{F(v)F(v-a)}{1-F(v-a)}$; and $Q/F$ increases on $[0,a]$.*

*(b) $Q\le q_aF$ on $[0,a]$ and $Q\le q_zF$ on $[0,V]$, with the numbers $q_a$, $q_z$ of (5.5) and (5.8).*

*(c) $\mu_-F(a)\le\mathcal M\le\mu_+F(a)$ with the numbers $\mu_\pm$ of (5.9).*

*Proof of (a).* Let $0\le v<a$ and $\Theta=\sup_{[-a,v-a]}F=\max(F(-a),F(v-a))<1$ (Lemma 4.5(d)). By (5.1), and since $F(0)=1$, $Q(v)\le\Theta\int_0^vG=\Theta\,(F(v)-1+Q(v))$, so $Q(v)\le\frac\Theta{1-\Theta}(F(v)-1)$. If $\Theta=F(v-a)$, the first claim follows. Otherwise $\Theta=F(-a)>F(v-a)$; then $j_0>0$, and with Lemma 4.5(d), $\frac{F(v)-1}{F(v)}\le1-\frac cp=\frac1p$ and (5.4)

$$Q(v)\le\frac{F(-a)}{1-\varphi}\cdot\frac{F(v)}p\le\frac{e^{pj_0}}{p(1-\varphi)}F(v-a)F(v)\le F(v)F(v-a).$$

Finally $(Q/F)'=\frac G{F^2}\big[F\,F(\cdot-a)-Q\,(1-F(\cdot-a))\big]\ge0$ by the first claim.

*(b), the number $q_a$.* For $0\le t\le a_0$ let

$$d(t)=t-\ell(1)+\ell(e^{-pt}),\quad W_+(t)=e^{-p(y_0-d(t))},\quad\delta(t)=\min\{1,q\,e^{-pd(t)}\},\quad\mathcal R(t)=\sup_{0<W\le W_+(t)}\frac{pW(c+W\delta(t))}{(c+W)^2},$$
$$q_a=\frac\varphi{1-\varphi}+\int_0^{a_0}\min\{1,\Phi(-t+\bar h(t))\}\,\mathcal R(t)\,dt,\qquad▸\ q_a<1. \tag{5.5}$$

By (a) it suffices to bound $Q(a)/F(a)=\int_0^a\frac{G(a-t)}{F(a)}F(-t)\,dt$. The part with $t\ge a_0$ is $Q(a-a_0)/F(a)\le Q(a-a_0)/F(a-a_0)\le\frac{F(-a_0)}{1-F(-a_0)}$ by (a), and $F(-a_0)\le\Phi(-a_0+\bar h(a_0))\le\varphi$. Let $t\le a_0$. By (4.6) and (4.3) $x(a)-x(a-t)=t-\int_{-t}^0F$ lies between $d(t)-\eta$ and $d(t)$, and it is nonnegative. Put $W=e^{-px(a-t)}$ and $\delta'=e^{-p(x(a)-x(a-t))}$. Then $\delta'\le\delta(t)$, $W\le e^{-p(x(a)-d(t))}\le W_+(t)$, and by (4.2), (4.1)

$$\frac{G(a-t)}{F(a)}=\frac{p^2W}{(c+W)^2}\cdot\frac{c+W\delta'}p\le\mathcal R(t).$$

*Value of $\mathcal R$.* The function of $W$ in (5.5) has the derivative $pc\,\frac{c-W(1-2\delta)}{(c+W)^3}$. So

$$\mathcal R(t)=\text{its value at }W=W_+\text{ if }W_+(1-2\delta)\le c,\qquad\mathcal R(t)=\frac p{4(1-\delta)}\ \text{ otherwise (for }c>0);\qquad\mathcal R=\delta\text{ for }c=0. \tag{5.6}$$

*(b), the number $q_z$.* In the windows III–VII let $q_z=q_a$. In the windows I and II the program chooses $d_0\in(0,a_0)$ and checks with $U(v)=a_0-\ell(1)+\ell(\varepsilon_0)+v-\frac1{\tilde c}\log\frac{q+\tilde ce^{pv}}{q+\tilde c}$

$$▸\ U(a_0-d_0)\le0,\qquad▸\ \frac p{\tilde c+q\,e^{-p(a_0-d_0)}}\ge2,\qquad r:=\max\{\varphi,\Phi(-d_0+\bar h(d_0))\},\quad▸\ r<1, \tag{5.7}$$
$$q_z=\min\Big\{q_a,\frac r{1-r}\Big\}. \tag{5.8}$$

By Lemma 4.3(a) and the proof of Lemma 4.3(c), $x(a+v)=x(a)+v-\int_0^vF\le U_a(v):=a-\ell(1)+\ell(\varepsilon)+v-\int_0^v\frac{p\,dv'}{\tilde c(a)+qe^{-pv'}}$ for $0\le v\le a$, and $U_{a_0}=U$. As $\tilde c(a)$ and $\ell(\varepsilon)$ decrease in $a$, $\frac d{da}U_a(a-d_0)\le2-\frac p{\tilde c(a)+qe^{-p(a-d_0)}}\le0$ by (5.7). So $x(2a-d_0)\le U_a(a-d_0)\le0$ and $z\le2a-d_0$. By (a), for $0\le v\le V=z-a$, $\frac{Q(v)}{F(v)}\le\frac{Q(V)}{F(V)}\le\frac{F(z-2a)}{1-F(z-2a)}$, and $F(z-2a)\le\sup_{[-a,-d_0]}F=\max(F(-a),F(-d_0))\le r$ by Lemma 4.5.

*(c)* Let

$$\mu_-=p\Big(1-\frac{\Phi((-X_2)^+)}{\Phi(y_0)}\Big),\qquad\mu_+=\frac1p+\min_v\Big[\frac{p\,v}{1+c\,e^{p(y_0-\mathbb F(v))}}+\frac1{p\,f_c(\underline x(v))}\Big], \tag{5.9}$$

where $\underline x$ is (4.14) for $a=a_0$ and the minimum is taken over some numbers $v\in(0,a_0)$ with $f_c(\underline x(v))>0$. For $0<v<V$ we have $1<F(v)<\frac pc$ and $F'(a+v)=-G(a+v)(F(v)-1)$. So $G(a+v)F(v)=-F'(a+v)\frac{F(v)}{F(v)-1}\ge-pF'(a+v)$ and $\mathcal M\ge p(F(a)-F(a+V))$. Here $F(a+V)=F(z)=1$ if $z\le2a$, and $F(a+V)=F(2a)\le\Phi(-X_2)$ if $z>2a$; and $F(a)\ge\Phi(y_0)$. This is the lower bound. For the upper bound,

$$\mathcal M=\int_0^VG(a+v)(F(v)-1)dv+\int_0^VG(a+v)dv=F(a)-F(a+V)+\int_0^VG(a+v)dv ,$$

and $F(a)-F(a+V)\le F(a)-1\le\frac1pF(a)$. Fix $v_1\in(0,a_0)$. For $v\le\min(v_1,V)$, $\frac{G(a+v)}{F(a)}\le p-cF(a+v)\le p-c\,\Phi(y_0-\mathbb F(v_1))=\frac p{1+ce^{p(y_0-\mathbb F(v_1))}}$ by Lemma 4.3(b). For $v_1\le v\le V$, $G(a+v)=\frac{-F'(a+v)}{f_c(x(v))}\le\frac{-F'(a+v)}{f_c(\underline x(v_1))}$, and the integral of $-F'(a+v)$ is at most $F(a)-1\le\frac1pF(a)$. ∎

### 5.2 Estimates for $\xi$

Let $N_2=\sup_{[-2a,-a]}|\xi|$, $b=\int_{-a}^0G|\xi|$ and $\beta=\vartheta\varphi+b$.

**Step 1 (before the pulse).**

$$b\le\vartheta\,[\,pw+\varphi(1+pw)\,]+k_1N_2,\qquad k_1=pw(1+pH_*). \tag{5.10}$$

*Proof.* For $-a\le s\le0$, (5.2) reads $\xi(s)=\vartheta[F(s-a)-F(-a)]+\int_{s-a}^{-a}G\xi$. So $b\le\vartheta\int_{-a}^0G(s)[F(s-a)+F(-a)]ds+N_2\int_{-a}^0G(s)\int_{s-a}^{-a}G(\sigma)d\sigma\,ds$. By Lemma 4.5(c) $\int_{-a}^0G(s)F(s-a)ds\le pw$, and by (5.1) $\int_{-a}^sG\le F(s)+\int_{-a}^sG(\sigma)F(\sigma-a)d\sigma$, in particular $\int_{-a}^0G\le1+pw$. In the last term $\int_{s-a}^{-a}G\le p\int_{s-a}^{-a}F$; exchanging the order of integration, the double integral is at most

$$p\int_{-a}^0F(s-a)\Big[\int_{-a}^sG\Big]ds\le p\int_{-a}^0F(s-a)F(s)ds+p\int_{-a}^0G(\sigma)F(\sigma-a)\Big[\int_\sigma^0F(s-a)ds\Big]d\sigma\le pw+p\cdot pw\cdot H_*,$$

because $\int_\sigma^0F(s-a)ds=h(-\sigma)\le H_*$. ∎

**Step 2 (pulse).** *For $0\le v\le a$*

$$|\xi(v)-\vartheta F(v-a)|\le\beta,\qquad|\xi(a+v)-\vartheta(F(v)-Q(v))|\le\beta\,(F(v)+Q(v)). \tag{5.11}$$

*Proof.* The first inequality is (5.2) with $F(-a)\le\varphi$. Insert it into $\xi(a+v)=\vartheta[F(v)-F(-a)]-\int_{-a}^0G\xi-\int_0^vG\xi$: the last integral differs from $\vartheta Q(v)$ by at most $\beta\int_0^vG=\beta(F(v)-1+Q(v))$, see (5.1), and $\vartheta F(-a)+b\le\beta$. ∎

**Step 3 (positive phase, delayed).** *$|\xi|\le F(a)\,n_a$ on $[a,z+a]$ with*

$$n_a=\Big[\max\big\{1+\big((1+\beta)q_z-(1-\beta)\big)^+\mu_+,\ q_a+(1+\beta)\mu_+-\tfrac cp+(\beta-1)^+q_z\mu_+\big\}+\beta(1+q_a)\Big]\Big(1+\frac{\delta_zp^2}{4c}\Big)\quad(\vartheta=1), \tag{5.12}$$
$$n_a=\beta\,\big[1+q_a+(1+q_z)\mu_+\big]\Big(1+\frac{\delta_zp^2}{4c}\Big)\quad(\vartheta=0);\qquad▸\ \delta_z=0\text{ if }c=0\text{ (then the last factors are }1). \tag{5.13}$$

*Proof.* On $[a,2a]$ this is (5.11), since $0\le Q\le q_aF\le F$ and $F(v)\le F(a)$ there. Let $s=2a+v$ with $0\le v\le V$. By (5.2)

$$\xi(2a+v)=\xi(2a)+\vartheta[F(a+v)-F(a)]-\int_0^vG(a+\sigma)\,\xi(a+\sigma)\,d\sigma . \tag{5.14}$$

Insert (5.11). For $\vartheta=1$ this gives

$$\xi(2a+v)=F(a+v)-Q(a)+r_1-\int_0^vG(a+\sigma)\big[F(\sigma)-Q(\sigma)+r_2(\sigma)\big]d\sigma,\qquad|r_1|\le\beta(1+q_a)F(a),\ |r_2|\le\beta(F+Q). \tag{5.15}$$

As $Q\le q_zF$ on $[0,V]$, $-(F-Q+r_2)\le\big((1+\beta)q_z-(1-\beta)\big)F$ and $F-Q+r_2\le\big((1+\beta)+(\beta-1)^+q_z\big)F$. With $\int_0^vG(a+\sigma)F(\sigma)d\sigma\le\mathcal M\le\mu_+F(a)$, $Q(a)\le q_aF(a)$ and $\frac cpF(a)\le1\le F(a+v)\le F(a)$ we get the upper and the lower bound for $\xi$ that are expressed by the first factor in (5.12). For $\vartheta=0$ the same computation without the terms $F(a+v)$, $Q(a)$, $F$, $Q$ gives $|\xi(2a+v)|\le\beta(1+q_a)F(a)+\beta(1+q_z)\mu_+F(a)$.

If $z\le2a$, this covers $[2a,z+a]$. If $z>2a$ and $a\le v\le z-a$, split the integral in (5.14) at $\sigma=a$. The first part with the other terms satisfies the same bounds (only $1\le F(a+v)\le F(a)$ was used), and the second part is at most $\delta_z\cdot\sup G\cdot\sup_{[2a,z]}|\xi|$ with $\sup G\le\max_{\Phi}\Phi(p-c\Phi)=\frac{p^2}{4c}$ and $[2a,z]\subset[2a,3a]$, where the bound is already proved. ∎

**Step 4 (negative phase).** *$|\xi|\le F(a)\,n_b$ on $[a,P-a]$ with*

$$n_b=\frac{\big(1+\frac1m\big)n_a+\vartheta/\Phi(y_0)}{1-\Phi(\rho-2a_0)} . \tag{5.16}$$

*Proof.* We first show that for $j\in\{1,2\}$

$$\int_z^{z+a}G\le\frac1m,\qquad\int_{z+a}^{P-ja}G\le\Phi(\rho-ja)\le\Phi(\rho-ja_0)\quad\text{if }P-ja\ge z+a . \tag{5.17}$$

On $[z,z+a]$ we have $x(s)\le-m(s-z)\le0$, so $G(s)\le\Phi'(-m(s-z))$ by (4.2), and the first integral is at most $\frac1m\Phi(0)=\frac1m$. On $[z+a,P-ja]$ we have $x(s)\le-(P-s)+\rho\le-a+\rho<0$, so $G(s)\le\Phi'(-(P-s)+\rho)$, which gives the second bound.

By (4.11) and Lemma 4.3(f) $P-4a\ge g_1>-a_0$, so $P-a>2a$. As $n_b\ge n_a$, only $s\in[z+a,P-a]$ has to be considered (there are no such $s$ if $P-a<z+a$). For them (5.2) gives

$$\xi(s)=\xi(z+a)+\vartheta[F(s-a)-1]-\int_z^{s-a}G\xi .$$

Here $|\xi(z+a)|\le F(a)n_a$ and $|F(s-a)-1|\le1\le\frac{F(a)}{\Phi(y_0)}$. In the integral $|\xi|\le F(a)n_a$ on $[z,z+a]$ and $|\xi|\le\hat\xi:=\sup_{[z+a,P-a]}|\xi|$ on the rest, which is contained in $[z+a,P-2a]$. So $\hat\xi\le F(a)\big[n_a+\frac\vartheta{\Phi(y_0)}+\frac{n_a}m\big]+\hat\xi\,\Phi(\rho-2a_0)$ by (5.17), and $\Phi(\rho-2a_0)<1$ by (4.12). ∎

**Step 5 (bound for $N_2$).** *If $\vartheta=1$ and $\Pi_1=0$, or if $\vartheta=0$, then $N_2\le\Psi$ with the following numbers.* Let

$$\mathcal J=0\ \ (\vartheta=1),\qquad\mathcal J=\frac{\nu_1}{1-\varphi}\Big[n_a\Big(1+\frac1m\Big)+\Phi(\rho-a_0)\,n_b\Big]\ \ (\vartheta=0). \tag{5.18}$$

*In the windows III–VII: $\nu_1=\frac1c$ and $\Psi=\frac pc\,(n_b+\mathcal J)$.*

*In the windows I and II* let $v_5=g_1-a_0$ and

$$\gamma_2=\Phi(\rho-a_0)+\tfrac1\lambda\Phi(-X_2-\lambda g_1),\qquad\gamma_3=\Phi(\rho-2a_0)+\int_{v_5}^\infty\Phi'(-X_2-D(v))dv,$$
$$F_3=\max\{\varphi,\Phi(\rho-2a_0),\Phi(-X_2-D(v_5))\},\qquad\hat F=\Phi(a_0-\ell(1)+\ell(\varepsilon_0)),\qquad\Psi=\frac{\vartheta F_3+\gamma_3\hat F\,(n_b+\mathcal J)}{1-\gamma_2}, \tag{5.19}$$

*with $\nu_1=1$ if $\frac p{c+\varsigma_0}\ge5$ and $A_0\ge3a_0$, and $\nu_1=\frac1c$ otherwise (for $c=0$ the former is required). Here the program checks*

$$▸\ X_2>0,\ g_1>0,\ -X_2-D(v_5)<0\ (\text{and }v_5\ge0\text{ if }c=0),\ \gamma_2<1,\quad c-4+\frac{p(1-\varsigma_0)}{c+\varsigma_0}\ge0,\quad(1-c)\Big(\frac p{c+\varsigma_0}-2\Big)\ge1. \tag{5.20}$$

(The integral in $\gamma_3$ is $\frac1\lambda\Phi(-X_2-\lambda v_5)$ for $v_5\ge0$ and $c[\Phi(-X_2+|v_5|/c)-\Phi(-X_2)]+\frac1\lambda\Phi(-X_2)$ for $v_5<0$.)

*Proof.* *$\Pi_1$ for $\vartheta=0$.* By (5.3) at $s=0$, $\Pi_1(1-F(-a))=\int_{-a}^{P-a}G\xi$. Here $\int_{-a}^zG\xi=-\xi(z+a)$ by (5.2), and the integral over $[z,P-a]$ is bounded by (5.17), Step 3 and Step 4. (Note $P-a\ge z+A>z$ by Lemma 4.3(f). If $P-a<z+a$, only a part of the first integral in (5.17) occurs.) With $F(-a)\le\varphi$ this gives $|\Pi_1|\,\nu_1\le F(a)\mathcal J$.

*Windows III–VII.* Let $s\in[-2a,-a]$. Then $s+P\in[P-2a,P-a]\subset[a,P-a]$, because $P-4a\ge g_1>-a_0$. By (5.2) $|\xi(s)|\le|\xi(s+P)|+|\Pi_1||x'(s)|\le F(a)(n_b+\mathcal J)$ with $|x'|=|f_c|\le\frac1c$, and $F(a)<\frac pc$.

*Windows I and II.* For $s\in[-2a,-a]$, (5.2) reads $\xi(s)=\vartheta[F(s-a)-F(-a)]+\int_{s-a}^{-a}G\xi$. So

$$N_2\le\vartheta\max\big\{F(-a),\sup_{[-3a,-2a]}F\big\}+N_2\int_{-2a}^{-a}G+\int_{-3a}^{-2a}G|\xi| . \tag{5.21}$$

Since $X_2>0$ we have $z\le2a$, and $-X_2-\lambda g_1<0$. By (4.20) and (4.2) $\int_{-2a}^{-a}G\le\int_0^a\Phi'(-a-t+\rho)dt+\int_{g_1}^\infty\Phi'(-X_2-\lambda v)dv\le\gamma_2$. The proof of Lemma 4.4, with $s^*=P-2a-t$ and with the functions of $a$ from Lemma 4.2, gives

$$x(-2a-t)\le\max\{-2a-t+\rho,\ -X_2(a)-D(g_1(a)-t)\}\qquad(0\le t\le a). \tag{5.22}$$

The fifth inequality in (5.20) says $\mathfrak d(a)\ge1$ for all $a\ge a_0$, see (4.17). So $g_1(a)-a\ge v_5$ by the proof of Lemma 4.2, and both entries of the maximum are negative. So $\sup_{[-3a,-2a]}F\le F_3$ and

$$\int_{-3a}^{-2a}G\le\Phi(\rho-2a)+\int_{v_5}^\infty\Phi'(-X_2(a)-D(v))dv . \tag{5.23}$$

*The product of (5.23) and $F(a)$ is at most $\gamma_3\hat F$.* By Lemma 4.3(a) $F(a)\le\Phi(a-\ell(1)+\ell(\varepsilon))$, and $(\log\Phi)'=p-c\Phi\le1$ for positive arguments; so $F(a)\le e^{a-a_0}\hat F$. By (4.16) and (5.20) $(1-c)(X_2(a)-X_2)\ge a-a_0$, and since $(\log\Phi')'\ge1-c$ for negative arguments, $\Phi'(-X_2(a)-D(v))\le e^{-(a-a_0)}\Phi'(-X_2-D(v))$. By $(\log\Phi)'\ge1$ for negative arguments, $\Phi(\rho-2a)\le e^{-2(a-a_0)}\Phi(\rho-2a_0)$.

Finally, for $s\in[-3a,-2a]$ we have $s+P\in[P-3a,P-2a]\subset[a,P-a]$ because $g_1>0$, so $|\xi(s)|\le F(a)n_b+|\Pi_1||x'(s)|$. We show $|x'|\le\nu_1$ there. We have $|x'|\le\frac1c$. If $\frac p{c+\varsigma_0}\ge5$ and $A_0\ge3a_0$, then $A_0'(a)\ge X_2'(a)\ge3$ by (4.16), so $A\geq A_0(a)\ge3a$ and $P-4a\ge z$ by (4.18); then $F(s-a)\le1$ and $0\le x'(s)\le1$ for $s\in[-3a,-2a]$. So $|\xi|\le F(a)(n_b+\mathcal J)$ on $[-3a,-2a]$, and (5.21) gives $N_2\le\Psi$. ∎

### 5.3 Conclusion

Let $\Psi_\vartheta(N)$ be the number $\Psi$ of Step 5 that results if $b$ is replaced by the right-hand side of (5.10) with $N$ in place of $N_2$ (and $\beta$, $n_a$, $n_b$, $\mathcal J$ accordingly). These functions increase with $N$, so Steps 1 to 5 give $N_2\le\Psi_\vartheta(N_2)$.

**Case $\vartheta=0$.** $\Psi_0(N)=\Psi_0(1)\,N$. The program checks

$$▸\ \Psi_0(1)<1 . \tag{5.24}$$

So $N_2=0$, hence $b=\beta=0$, $n_a=n_b=0$, and $\xi=0$ on $[0,P-a]$ by (5.11) and Steps 3 and 4. On $[-a,0]$, $\xi(s)=\int_{s-a}^{-a}G\xi=0$. So $\Pi_1=0$ by (5.3), $\xi$ is $P$-periodic and $\xi\equiv0$.

**Case $\vartheta=1$.** Suppose $\Pi_1=0$. The program determines a number $N$ and checks (in this case the two positive parts in (5.12) are zero)

$$▸\ \Psi_1(N)\le N,\qquad\beta<1,\quad1-\beta-(1+\beta)q_z>0\quad\text{for the }\beta\text{ that belongs to }N. \tag{5.25}$$

*Then $N_2\le N$.* As functions of $\beta$, the two entries of the maximum in (5.12), with $\beta(1+q_a)$ added, have slopes of at most $(1+q_z)\mu_++1+q_a$, which is the factor in (5.13). So $\Psi_1(N')-\Psi_1(N)\le\Psi_0(1)(N'-N)$ for $N'\ge N$. If $N_2>N$, then $N_2\le\Psi_1(N_2)\le N+\Psi_0(1)(N_2-N)<N_2$, a contradiction.

So all estimates hold with the numbers $b,\beta,n_a,n_b$ that belong to $N$. We now show $\int_{-a}^{P-a}G\xi>0$, which contradicts (5.3) at $s=0$. Let $v_0\in[0,t_0]$ be such that

$$▸\ -X_2-\lambda v_0\le0\quad\text{and, if }v_0>0,\quad▸\ r_0-\beta(1+q_a)-q_a-(1+\beta)\min\{1-r_0+v_0s_0,\ \Phi(v_0)v_0s_0\}\ge0, \tag{5.26}$$
$$r_0=\frac{c+e^{-py_0}}{c+e^{-p(y_0-\mathbb F(v_0))}},\qquad s_0=\frac{p\,e^{-p(y_0-\mathbb F(v_0))}}{c+e^{-p(y_0-\mathbb F(v_0))}} .$$

*$\xi\ge0$ on $[2a,2a+v_0]$.* Let $0\le v\le v_0\leq V$. By (5.15) and since $\beta<1$,

$$\frac{\xi(2a+v)}{F(a)}\ge\frac{F(a+v)}{F(a)}-q_a-\beta(1+q_a)-(1+\beta)\frac1{F(a)}\int_0^vG(a+\sigma)F(\sigma)d\sigma .$$

Let $\hat r=F(a+v)/F(a)$. By Lemma 4.3(b) $x(a+\sigma)\ge x(a)-\mathbb F(v)$ and $\ge y_0-\mathbb F(v)$ for $\sigma\le v$. So $\hat r\ge\frac{c+Y}{c+Ye^{p\mathbb F(v)}}$ with $Y=e^{-px(a)}\le e^{-py_0}$; this fraction decreases in $Y$, so it is at least its value for $Y=e^{-py_0}$. Moreover $\frac{G(a+\sigma)}{F(a)}\le p-cF(a+\sigma)\le p-c\,\Phi(y_0-\mathbb F(v))=:s_v$. So the last integral, divided by $F(a)$, is at most $\Phi(v)\,v\,s_v$ (as $F(\sigma)\le\Phi(v)$), and by (5.1) it is also at most $1-\hat r+v\,s_v$. The resulting lower bound increases in $\hat r$; so we may insert the lower bound for $\hat r$. What we get is the left-hand side of (5.26) with $v$ in place of $v_0$; it decreases in $v$, so it is nonnegative by (5.26).

*The integral.* We split $[-a,P-a]$ and divide by $F(a)\ge\Phi(y_0)$.

* $[-a,0]$: at least $-b/\Phi(y_0)$.
* $[0,a]$: $\int_0^aG\xi\ge\int_0^aG(\sigma)(F(\sigma-a)-\beta)d\sigma=(1-\beta)Q(a)-\beta(F(a)-1)\ge-\beta F(a)$.
* $[a,a+V]$: $\xi(a+v)\ge(1-\beta)F(v)-(1+\beta)Q(v)\ge[1-\beta-(1+\beta)q_z]F(v)$, so at least $\mu_-[1-\beta-(1+\beta)q_z]$.
* $[z,2a]$ if $z<2a$: $\xi(a+v)\ge-\big((1+\beta)q_a-(1-\beta)\big)^+F(a)$ and $\int_z^{2a}G\le\frac1m$.
* $[2a,2a+v_0]$: at least $0$. (If $z>2a$, this and the next item also cover $[2a,z]$. Note $v_0\leq t_0\le z-a$.)
* $[2a+v_0,z+a]$: $\xi\ge-F(a)n_a$. For $v_0\le v\le a$, $G(2a+v)\le\Phi'(-X_2-\lambda v)$ by Lemma 4.3(c), (4.2) and (5.26), with an integral of at most $\frac1\lambda\Phi(-X_2-\lambda v_0)$. If $z>2a$, the interval $[3a,z+a]$ has at most the length $\delta_z$, and there $G\le pF\le p\,\Phi(-X_2-\lambda a_0)$. So at least $-n_a\kappa$ with $\kappa=\frac1\lambda\Phi(-X_2-\lambda v_0)+\delta_z\,p\,\Phi(-X_2-\lambda a_0)$.
* $[z+a,P-a]$: at least $-n_b\,\Phi(\rho-a_0)$ by (5.17).

If $P-a<z+a$, the last item is absent and $P-a\in(2a,z+a)$ is a point of one of the intervals before it. Then the bounds remain true, because in $[2a,z+a]$ they are bounds for $\int G|\xi|$ over the whole interval, or the integrand is nonnegative.

Together $\frac1{F(a)}\int_{-a}^{P-a}G\xi$ is at least the left-hand side of

$$▸\ -\frac b{\Phi(y_0)}-\beta+\mu_-\,[1-\beta-(1+\beta)q_z]-n_a\kappa-n_b\,\Phi(\rho-a_0)-\frac1m\big((1+\beta)q_a-(1-\beta)\big)^+>0. \tag{5.27}$$

This contradiction proves Proposition 5.1. ∎

## 6. Continuation to infinity

For $X\in C^1(\mathbb R/\mathbb Z)$, $P>0$ and $a>0$ let

$$\mathcal G(X,P;a)=\Big(X'-P\big(1-\Phi(X(\cdot-a/P))\big),\ X(0)\Big)\in C(\mathbb R/\mathbb Z)\times\mathbb R . \tag{6.1}$$

$\mathcal G(X,P;a)=0$ holds if and only if $x(s)=X(s/P)$ is a $P$-periodic solution of (4.1) with $x(0)=0$.

**Proposition 6.1.** *Let $\hat a\ge a_0(c)$, let $\hat x$ be a good orbit at $\hat a$ with least period $\hat P$, and $\hat X=\hat x(\hat P\,\cdot)$. There are an open interval $\mathcal I$ around $\hat a$, a neighbourhood $\mathcal N$ of $(\hat X,\hat P)$ in $C^1(\mathbb R/\mathbb Z)\times(0,\infty)$ and a $C^1$ map $\mathcal I\to\mathcal N$, $a\mapsto(X_a,P(a))$, such that for every $a\in\mathcal I$:*

*(a) $(X_a,P(a))$ is the only zero of $\mathcal G(\cdot,\cdot;a)$ in $\mathcal N$;*

*(b) $x(s)=X_a(s/P(a))$ is a good orbit at $a$ with least period $P(a)$;*

*(c) if $a\ge a_0(c)$, then $P'(a)\ne0$.*

*Proof.* *$\mathcal G$ is $C^1$.* The map $(X,r)\mapsto X(\cdot-r)$ from $C^1(\mathbb R/\mathbb Z)\times\mathbb R$ to $C(\mathbb R/\mathbb Z)$ has the derivative $(\dot X,\dot r)\mapsto\dot X(\cdot-r)-\dot rX'(\cdot-r)$, which depends continuously on $(X,r)$ in the operator norm, because $\|\dot X(\cdot-r)-\dot X(\cdot-r')\|_\infty\le|r-r'|\,\|\dot X'\|_\infty$ and $X'$ is uniformly continuous. The map $X\mapsto\Phi(X)$ is smooth on $C(\mathbb R/\mathbb Z)$.

*The derivative of $\mathcal G$ in $(X,P)$ at $(\hat X,\hat P;\hat a)$* is, with $\hat r=\hat a/\hat P$,

$$(\dot X,\dot P)\mapsto\Big(\dot X'-\dot P\big(1-\Phi(\hat X(\cdot-\hat r))\big)+\hat P\,\Phi'(\hat X(\cdot-\hat r))\Big[\dot X(\cdot-\hat r)+\tfrac{\hat a\dot P}{\hat P^2}\hat X'(\cdot-\hat r)\Big],\ \dot X(0)\Big). \tag{6.2}$$

It differs from $(\dot X,\dot P)\mapsto(\dot X',\dot X(0))$ by a compact operator from $C^1\times\mathbb R$ to $C\times\mathbb R$. The latter map has the kernel $\{(0,\dot P)\}$, of dimension one, and the range $\{g:\int_0^1g=0\}\times\mathbb R$, of codimension one. So (6.2) is a Fredholm operator of index $0$.

*It is injective.* Let $(\dot X,\dot P)$ be in the kernel and $\xi(s)=\dot X(s/\hat P)-\frac{\dot P}{\hat P}s\,\hat x'(s)$. Divide the first component of (6.2) at the point $s/\hat P$ by $\hat P$ and use $\hat X'(s/\hat P)=\hat P\hat x'(s)$, $1-\Phi(\hat x(s-\hat a))=\hat x'(s)$ and $\hat x''(s)=-G(s-\hat a)\hat x'(s-\hat a)$, where $G=\Phi'(\hat x)$. The result is

$$\xi'(s)=-G(s-\hat a)\,\xi(s-\hat a),\qquad\xi(0)=0,\qquad\xi(s+\hat P)=\xi(s)-\dot P\,\hat x'(s).$$

Integrating the first equation gives (5.2) with $\vartheta=0$ and $\Pi_1=\dot P$. By Proposition 5.1 $\xi\equiv0$ and $\dot P=0$, so $\dot X=0$.

So the derivative is bijective, hence an isomorphism (bounded inverse theorem), and the implicit function theorem gives $\mathcal I$, $\mathcal N$ and the $C^1$ map with (a). We may shrink $\mathcal I$ and $\mathcal N$ in what follows.

(b) $\hat X$ has exactly two zeros per period, both simple, at $0$ (upward) and at $\hat z/\hat P$ (downward), where $\hat z$ is the zero $z$ of $\hat x$; this is Lemma 2.3(a). For $a$ close to $\hat a$, $X_a$ is close to $\hat X$ in $C^1$, and $X_a(0)=0$. So $X_a$ too has exactly two zeros per period, both simple, at $0$ (upward) and near $\hat z/\hat P$ (downward). Hence $P(a)$ is the least period of $x(s)=X_a(s/P(a))$, and its phases are longer than $a$, because this is a strict inequality that holds at $\hat a$. The inequality (4.5) is strict at $\hat a$ by Lemma 4.5(b), so it remains true. So $x$ is a good orbit.

(c) Let $x(s;a)=X_a(s/P(a))$ and $F(s;a)=\Phi(x(s;a))$. Since $(X,\theta)\mapsto X(\theta)$ is $C^1$ on $C^1(\mathbb R/\mathbb Z)\times\mathbb R$, $x$ is a $C^1$ function of $(s,a)$. Let $\xi=\partial_ax(\cdot;a)$; it is continuous in $s$. By (4.1) and $x(0;a)=0$, $x(s;a)=s-\int_0^sF(\sigma-a;a)d\sigma$. Since $\frac d{da}F(\sigma-a;a)=G(\sigma-a)\xi(\sigma-a)-\partial_\sigma[F(\sigma-a)]$, differentiation with respect to $a$ gives the first equation in (5.2) with $\vartheta=1$. Differentiating $x(s+P(a);a)=x(s;a)$ gives the second one with $\Pi_1=P'(a)$. So $P'(a)\ne0$ by Proposition 5.1. ∎

**Proposition 6.2.** *Let a good orbit at some $a_*\ge a_0(c)$ be given. There is a $C^1$ map $a\mapsto(X_a,P(a))\in C^1(\mathbb R/\mathbb Z)\times(0,\infty)$ on $[a_*,\infty)$ such that $X_{a_*}(\cdot/P(a_*))$ is the given orbit and, for every $a\ge a_*$, $X_a(\cdot/P(a))$ is a good orbit at $a$ with least period $P(a)$, and $P'(a)\ne0$.*

*Proof.* Let $\mathcal Z$ be the set of all $(a,X,P)$ such that $a\ge a_0(c)$ and $X(\cdot/P)$ is a good orbit at $a$ with least period $P$, with the topology of $\mathbb R\times C^1(\mathbb R/\mathbb Z)\times\mathbb R$.

*Compactness. Let $(a_n,X_n,P_n)\in\mathcal Z$, $a_n\to a_\infty<\infty$. Then a subsequence converges to a point of $\mathcal Z$.* Let $x_n=X_n(\cdot/P_n)$, and let $z_n$, $A_n$ be its numbers $z$, $A$. By Lemma 4.3, $z_n<3a_n$ and $x_n\le a_n$. By (4.1)

$$A_n=-x_n(z_n+a_n)=-x_n(2a_n)+\int_{a_n}^{z_n}f_c(x_n),\qquad-x_n(2a_n)=-x_n(a_n)+\int_0^{a_n}f_c(x_n)\le\mathbb F(a_n),$$

because $x_n(a_n)>0$ and $0\le x_n(v)\le v$ on $[0,a_n]$. So $A_n\le\mathbb F(a_n)+2a_nf_c(a_n)$, and $2a_n<P_n\le z_n+a_n+A_n+\rho$ by (4.18). So $P_n$ and $x_n$ are bounded, by (4.1) $x_n'$ is bounded, and so is $x_n''(s)=-G_n(s-a_n)x_n'(s-a_n)$. So $X_n$ is bounded in $C^2(\mathbb R/\mathbb Z)$, and by the theorem of Arzelà and Ascoli along a subsequence $X_n\to X$ in $C^1(\mathbb R/\mathbb Z)$ and $P_n\to P>0$. The limit $x(s)=X(s/P)$ is a $P$-periodic solution of (4.1) for $a_\infty$ with $x(0)=0$, and it satisfies (4.5). In particular $x(a_\infty)\geq a_\infty-\ell(1)-\eta>0$, so it is not constant. In the time $t=s/a$, $x_n$ and $x$ define points of $\Pi$ at $\mu=a_n$ and $\mu=a_\infty$, and these points converge. The former lie in $\Pi^0$, which is closed in $\Pi$ (Section 2.1). So $x$ is slowly oscillating, and by Lemma 2.5 its least period is the limit of the least periods, that is, $P$. Its zeros are simple and $x'(0)=\lim x_n'(0)\ge0$, so $x'(0)>0$. So $(a_\infty,X,P)\in\mathcal Z$.

*Continuation.* By Proposition 6.1 every point of $\mathcal Z$ over some $\hat a$ has a neighbourhood in $\mathcal Z$ that consists of the points $(a,X_a,P(a))$, $a\in\mathcal I$, $a\ge a_0(c)$, of one $C^1$ curve. A *section* over an interval $\mathcal L\subset[a_0(c),\infty)$ is a continuous map $\gamma:\mathcal L\to\mathcal Z$ with $\gamma(a)=(a,\cdot,\cdot)$. So every section is $C^1$, and two sections over the same interval that agree at one point agree everywhere, because the set where they agree is open and closed. Let $b$ be the supremum of all $a>a_*$ such that there is a section over $[a_*,a]$ that starts at the given orbit; $b>a_*$ by Proposition 6.1. These sections fit together to a section $\gamma$ over $[a_*,b)$. Suppose $b<\infty$ and let $a_n\uparrow b$. By compactness a subsequence of $\gamma(a_n)$ converges to a point of $\mathcal Z$ over $b$. Near this point $\mathcal Z$ consists of the values of one section $\tilde\gamma$ over an interval around $b$. So $\gamma(a_n)=\tilde\gamma(a_n)$ for some large $n$, hence $\gamma=\tilde\gamma$ on $[a_n,b)$, and $\gamma$ can be continued beyond $b$, a contradiction. So $b=\infty$. By Proposition 6.1(c) $P'(a)\ne0$. ∎

**Lemma 6.3.** *Let $0\le c\le1$ be fixed and let $x$ be a good orbit at $a\ge a_0(c)$. Then $\min_s\max\big(|x(s)|,|x(s-a)|\big)\ge\varrho(a)$ with a function $\varrho$ that does not depend on the orbit and tends to $\infty$ as $a\to\infty$.*

*Proof.* Fix $R>0$. We show that for all sufficiently large $a$ and all $s\in[0,P]$ at least one of the numbers $|x(s)|$, $|x(s-a)|$ is greater than $R$. We use the numbers of a window that contains $c$ and has $a_0=a_0(c)$, and Lemmas 4.2 to 4.5. Note that $y=a-\ell(1)-\eta$, $t_0(a)$ and $\mathbb F^{-1}(y-R)$ tend to $\infty$.

*$0\le s\le a$.* $x(s)\ge\underline x(s)\ge s-\ell(1)-\eta$ and $x(s-a)=-(a-s)+h(a-s)\le s-a+H_*$. If $x(s-a)\ge-R$, then $s\ge a-R-H_*$ and $x(s)\ge a-R-H_*-\ell(1)-\eta>R$ for large $a$.

*$s=a+v$, $0\le v\le a$.* If $x(s-a)=x(v)\le R$, then $v\le R+\ell(1)+\eta$ and $x(s)\ge y-\mathbb F(R+\ell(1)+\eta)>R$ for large $a$ by Lemma 4.3(b).

*$s=2a+v$, $0\le v\le z-a$.* If $x(s-a)=x(a+v)\le R$, then $v>a$ or $y-\mathbb F(v)\le R$, so $\min(v,a)\ge\min(a,\mathbb F^{-1}(y-R))$, and $x(s)\le-X_2-\lambda\min(v,a)<-R$ for large $a$ by Lemma 4.3(c).

*$z+a\le s\le P$.* If $s-a\ge z+a$, then $x(s-a)\le-(P-s+a)+\rho\le-a+\rho<-R$ for large $a$. Let $s-a=z+v$, $0\le v\le a$. If $x(s-a)\ge-R$, then $v\le R/m$ by Lemma 4.3(e), and since $x'\le1$ on $[z+a,P]$, $x(s)\le-A+v\le-X_2-\lambda t_0(a)+R/m<-R$ for large $a$. ∎

## 7. Proof of Proposition 2.8

*Step 1.* Corollary 3.4 gives $X_\alpha$ for $\frac\pi2<\alpha\le a_*$ with (i) and (ii).

*Step 2.* By (3.12) and Section 4.2 the orbit at $a_*\ge a_0(c)$ is a good orbit in the time $s=a_*t$. Proposition 6.2 gives good orbits for all $a\ge a_*$. In the time $t=s/a$ they are SOPS $X_\alpha$ at $\alpha=a$ with least period $L(\alpha)=P(\alpha)/\alpha$ and the profile $\psi_\alpha=X_a$ (in Section 6 $X_a$ denotes the profile). The points of $\Gamma(X_\alpha)$ are the points $(x(s),x(s-a))$, so Lemma 6.3 gives (iii).

*Step 3.* Apply Proposition 6.1 at $\hat a=a_*$. For $\alpha$ near $a_*$ the pairs $(\psi_\alpha,P(\alpha))$ of Step 1 ($\alpha\le a_*$) and of Step 2 ($\alpha\ge a_*$) are zeros of $\mathcal G(\cdot,\cdot;\alpha)$ and lie in $\mathcal N$. So they coincide with the $C^1$ curve of Proposition 6.1, and $\alpha\mapsto(\psi_\alpha,P(\alpha))$ is $C^1$ on $(\frac\pi2,\infty)$. The continuous function $P'$ is positive at $a_*$ by Corollary 3.4 and has no zero on $[a_*,\infty)$ by Proposition 6.2. So $P'>0$ on $(\frac\pi2,\infty)$. ∎

With Theorem 2.6 this proves Theorem E.

## 8. Relation to earlier work, limits

**Sources of the methods.** The comparison of orbits with different parameters in the proof of Theorem 2.6 follows [LN2, Lemmas 5.1 and 5.2] and [LN1, proof of Theorem 1.3], see Section 2.2. Validated continuation of the slow branch of Wright's equation in Fourier space goes back to Lessard [Le]. The unknown $\tau=\omega/\alpha$ at fixed frequency and the separate scaling of the odd and the even modes in (3.2) are taken from Physics Commons #148. That a large slow orbit is close to the line $x=s$ on $[-a,0]$, and that the integral of $F$ over the following pulse is the leading term of the period, is used for $c=0$ in #11278. The main text [S, Section 9] says more about the sources for $c=0$.

**The conjecture of Liz and Röst.** [LR] studies $x'(t)=-ax(t)+f(x(t-\tau))$, $a\ge0$, $\tau>0$, for *S-maps* $f$: $f$ is three times differentiable, $f'<0$, $Sf<0$, and at least one of the limits $f(\pm\infty)$ is finite. [LR, Conjecture 1] says (there (1.1) is the equation just written): "(a) The equilibrium $K$ is a global attractor of (1.1) whenever it is asymptotically stable. (b) If $K$ is unstable, then there exists a unique stable periodic orbit of (1.1), which attracts an open and dense subset of the phase space." By results of Walther and of Mallet-Paret and Walther, quoted there, (b) is equivalent to "(b') If $K$ is unstable, then Eq. (1.1) has a unique slowly oscillating periodic solution (up to translations in phase)." Generalising a conjecture of Krisztin for Wright's equation, the authors also guess, for unstable $K$, that the global attractor consists of $K$, $N$ periodic orbits and connecting orbits, where $N$ is the number of roots of the characteristic equation with positive real and imaginary part. They note, with reference to Krisztin, that the conjecture is true for a class of odd functions with a convexity property, with $-a\tanh(bx)$ as an example [LR, p. 13].

Our functions $-\mu f_c$ are S-maps. So for $a=0$ and constant Schwarzian derivative Theorem E proves (b'), and it shows that there are exactly $N$ periodic orbits. By the equivalence just quoted, which we have not checked, also (b) is true in this case: for $\mu>\frac\pi2$ the slow orbit attracts an open and dense set of initial functions. (For $a=0$, $\tau=1$ the characteristic equation is $\lambda+\mu e^{-\lambda}=0$. A root with $\mathrm{Re}\,\lambda\ge0$ satisfies $|\lambda|=\mu e^{-\mathrm{Re}\,\lambda}\le\mu$. So for $\mu<\frac\pi2$ it would have $|\mathrm{Im}\,\lambda|<\frac\pi2$ and $\mathrm{Re}\,\lambda=-\mu e^{-\mathrm{Re}\,\lambda}\cos(\mathrm{Im}\,\lambda)<0$, a contradiction; hence $N=0$ there. As $\mu$ grows, the number of roots in the right half-plane can change only when roots cross the imaginary axis, because these roots stay bounded. Purely imaginary roots exist only for $\mu=\mu_k^*$, namely $\pm i\mu_k^*$; they are simple, and $\frac{d\lambda}{d\mu}=\frac\lambda{\mu(1+\lambda)}$ has a positive real part there. So $N=\#\{k\ge0:\mu_k^*<\mu\}$.)

**The generalised Wright conjecture.** *This paragraph uses a quoted proposition that we have not checked; nothing else in this text depends on it.* [LPRTT, Conjecture 1.2] says: if $f\in C^3$, $xf(x)<0$ for $x\ne0$, $f'(0)<0$, $f$ is bounded below and has at most one critical point, which is a local extremum, $Sf<0$ elsewhere, and $-f'(0)<\frac\pi2$, then every solution of $x'(t)=f(x(t-1))$ tends to $0$. In [DHKT, Conjecture 1] the case $-f'(0)=\frac\pi2$ is included. For decreasing $f$ of this kind it is proved in refereed papers (the numbers are those of the arXiv versions)

* for $-f'(0)\le\frac{37}{24}$ [DHKT, Theorem 1.4], and for $-f'(0)\le\frac\pi2$ if $f''(0)=0$ [DHKT, Corollary 1.7]; for $-\mu\tanh$ and $\mu<\frac\pi2$ it was known before from Krisztin's results [Kr], see [LPRTT, p. 3];
* for $-\frac\pi2<f'(x)<0$ for all $x\ne0$: this follows from [DHKT, Propositions 1.5 and 1.6] (Proposition 1.6 is a theorem of Bánhelyi, Csendes, Krisztin and Neumaier (2014), quoted there). Since $\max f_c'=\frac{(1+c)^2}{4c}$ by (1.2), it gives $\mu<\frac{2\pi c}{(1+c)^2}$ for $f=-\mu f_c$, which is more than $\frac{37}{24}$ if $c\ge0.7603$;
* for $f(x)=\mu(e^{-x}-1)$ and all $\mu\le\frac\pi2$: this is Wright's conjecture, proved in [BJ].

In 2026 further results were claimed in manuscripts that are not refereed. [Ji] and [EP] are computer-assisted, and the abstract of [Wu] mentions interval estimates. We have read [Ji] without checking the proof; of [Wu] and [EP] we have read only the abstracts.

* K. Jin [Ji, Theorem 1] and H.-Y. Wu [Wu] claim [LPRTT, Conjecture 1.2] as it is stated above, that is, for $-f'(0)<\frac\pi2$ and also for $f$ with a critical point. Jin's manuscript was submitted on 2026-12-03 to the collection MColbrook/AIM on GitHub ("AI for Mathematical Problems"; not the American Institute of Mathematics) and merged there on 2026-12-24 (problem 322, pull request #218). The collection now lists the problem as solved and refers to an audit by an AI system. Physics Commons #570 went through Jin's argument, repeated the computations with independent programs, and was accepted on 2026-12-12 with the status "AI-checked"; its author classifies it as a partial result.
* The anonymous preprint [EP] claims the conjecture with the end point $-f'(0)=\frac\pi2$ for a "band" of feedback functions. For the food-limited equation it states that every solution tends to the equilibrium if and only if $rh\le\frac\pi2(1+\kappa)$, for $0\le\kappa\le0.1$.

[DHKT, Proposition 1.5] says that for decreasing $f$ every solution tends to $0$ if and only if there is no slowly oscillating periodic solution. It is stated there, for $f$ with the hypotheses above, with a reference to the proof of a theorem of Bánhelyi, Csendes, Krisztin and Neumaier (2014). With this proposition Theorem E gives the conjecture, with the end point, for all $f$ with $-f\in\mathcal S$ that are bounded below. By the reflection $x\to-x$ the conclusion is then true for all $f$ with $-f\in\mathcal S$: for $0\le c\le1$ and $0<\mu\le\frac\pi2$ every solution of (1.3) tends to $0$. For the food-limited equation this means that every positive solution tends to $K$ if $rh\le\frac\pi2(1+\kappa)$. ([LPRTT, Example 1.4] has $\frac32$, and [DHKT, Theorem 1.4] gives $\frac{37}{24}$, in place of $\frac\pi2$.) We do not count the range $\mu\le\frac\pi2$ as new. For $\mu<\frac\pi2$ the conclusion was claimed in [Ji] and [Wu], and Theorem E is another way to it, by a different method. For the end point $\mu=\frac\pi2$ we found no claim if $0.1<c<1$. But this case seems to be contained in the argument of [Ji], although the end point is excluded from [Ji, Theorem 1] and from #570: for $f''(0)\ne0$, that is, for $c<1$, the estimates in [Ji, Sections 4 and 5] are made with comparison slopes that are at least $\frac\pi2$, and $-f'(0)<\frac\pi2$ is used only in Section 2.1 there, for $f''(0)=0$. We have not checked this proof. Conversely, if [Ji] and [Wu] are correct, they contain independent proofs that there is no periodic orbit for $\mu<\frac\pi2$. Their theorems say nothing about $\mu>\frac\pi2$.

**Uniqueness of the slow orbit, number of periodic orbits.**

* *$c=1$.* For odd decreasing $f$ uniqueness of the slow orbit is a theorem of Nussbaum (1979) under a concavity condition. By [KS, p. 5] it is sufficient that $f$ is smooth and that, for the equation $x'(t)=f(x(t-1))$, $f'(x)$ and $f(x)/x$ increase for $x>0$. This holds for $-\mu\tanh$. Krisztin [Kr] considers $x'(t)=-ax(t)+f(x(t-1))$, $a\ge0$, with odd decreasing bounded $f$ for which $xf'(x)/f(x)$ decreases strictly for $x>0$; $-\mu\tanh$ is an example there. [Kr, Proposition 4] states that there is at most one periodic orbit for every oscillation frequency, and [Kr, Theorem 7] gives the number of periodic orbits and the structure of the global attractor. [LN1, Theorem 1.3] describes all periodic solutions, also the rapidly oscillating ones, for strictly monotone feedback with an even-odd symmetry, if the period map of a plane system is not constant on any interval. If $|f(x)|/x$ decreases, this map increases, by a theorem of Nussbaum quoted in [LN1, Section 1.6]. So for $c=1$ the content of Theorem E is known. Remark 2.7 proves this case without a computer, along the lines of [LN1]. All these results need the symmetry; $f_c$ is not odd for $c<1$.
* *$0<c<1$, large $\mu$.* Xie's results, quoted in [K, p. 14], give uniqueness for sufficiently large $\alpha$ if $f$ has finite nonzero limits at $\pm\infty$, $f'$ is integrable and $xf'(x)\to0$; this applies for $0<c\le1$, without an explicit bound for $\alpha$. Beretka and Vas [BV] study Nazarenko's equation, that is, (1.3) with $0<c\le1$ in other variables (Section 1.1). They prove that the positive periodic solution that oscillates slowly about $K$ is unique, and asymptotically stable, if the delay or the exponent $n$ is sufficiently large. [BV, Table 1] gives a bound for the delay for eleven parameter sets; in our variables they have $0.28<c<0.78$, and the bounds are values of $\mu$ between $84$ and $382$. (We could read only the abstract, the table and the list of references, and through Semantic Scholar the sentences in which the paper cites others.) Theorem E gives uniqueness for all $\mu>\frac\pi2$.
* *$0<c<1$, the theorem of Cao (1996).* It gives uniqueness of the slow orbit without oddness. We could not open the paper. The central condition is quoted in [K, p. 14] and, according to the citation data of Semantic Scholar, in the same way in [BV]: $h(x)=xf'(x)/f(x)$ is less than $1$, decreasing for $x>0$ and increasing for $x<0$ (in [BV]: on an interval $(-a,b)$ that contains $0$). This is not true for $f_c$ with $c<1$, nor after the reflection $x\to-x$: we have $f_c(x)=x+\frac{1-c}2x^2+O(x^3)$, so $h(x)=1+\frac{1-c}2x+O(x^2)>1$ for small $x>0$, and after the reflection $h(x)>1$ for small $x<0$. ([K] calls its statement simplified and names further conditions, so this should be compared with the original.)
* We found no uniqueness theorem that covers all $\alpha>\frac\pi2$ for a $c\in(0,1)$. That there are *at least* $\#\{k\ge0:\mu_k^*<\mu\}$ periodic orbits is known for a large class of $f$ that contains all $f_c$ (Mallet-Paret 1988, quoted in [K, Theorem 1.3.2]).
* *$c=0$.* See [S, Section 9].
* For general decreasing $f$ with $xf(x)<0$ the slow orbit is not unique: [KS, p. 6] mentions monotone examples of Cao (1995) with many slowly oscillating periodic solutions.

**Folds and isolas.** Uniqueness of the slow orbit for every $\alpha$ does not exclude folds for $k\ge1$; one needs $1+kP'(\alpha)\ne0$, that is, information on the period.

* By [BR2, Corollary 5.1] all Hopf bifurcations are supercritical if $Sf<0$. This is a local statement at the Hopf points. A later version of this paper [BR] also has a theorem on folds, but only for $c=0$ and only for $\mu\le\mu_k^*+6.83\cdot10^{-3}(4k+1)$ [BR, Theorem 14]. For $0<c<1$ we found nothing that excludes folds away from the Hopf points. (For $x'(t)=-ax(t)+f(x(t-\tau))$ with $a>0$ and a class of monotone $f$ for which uniqueness at every oscillation frequency was known, Garab and Krisztin prove that the period is a nondecreasing function of $\tau$; we read only the abstract [GK].)
* [LN2] studies $x'(t)=rf(x(t),x(t-1))$ with monotone delayed feedback; this contains (1.3). By [LN2, Theorem 2.2] every component of the set of periodic orbits is an annulus with time and amplitude as coordinates. So there are no closed loops of orbits, and this is what [LN2, p. 6] calls isolas. Not excluded there are folds, which are the critical points of $r$ as a function of the amplitude [LN2, p. 11], and components that start at no Hopf point, that is, isolas in the sense of Section 1.2.
* [LN2, Theorem 2.5] says that the planar images of two components are disjoint or equal, and that in the second case the components correspond to each other under Cooke's rescaling. Together with [LN2, Theorem 2.1] this implies: if there is a continuous curve of slow orbits with the properties (ii) and (iii) of Theorem 2.6, then its rescaled copies are the only components (the planar curves $\Gamma(X_\alpha)$ then cover $\mathbb R^2\setminus\{0\}$). So, given these theorems, neither the exclusion of isolas nor the uniqueness of the slow orbit needs $P'>0$. It is needed for the branches $k\ge1$: $1+kP'>0$ gives the uniqueness at fixed $\mu$ and the absence of folds. A connected set of slow orbits that starts at the Hopf point and contains orbits for all $\alpha>\frac\pi2$ is known for Wright's equation from Nussbaum's global bifurcation theorem of 1975, see [J, p. 2]. So for $0<c<1$ the absence of isolas may be accessible without the estimates of Sections 3 to 5; we did not find such a statement in the literature. Our proof does not use [LN2].
* Physics Commons #148 and #11278 prove $L'>0$ for the slow orbit of Wright's equation. #17213 is the text `solution.md` of this folder; it was submitted on 2026-12-31 and accepted on 2027-01-01 with the status "AI-checked". All three treat only $c=0$.

**Limits.**

* This text proves only $P'(\alpha)>0$ for $0<c<1$, so its bound $\frac{d\mu}{d\alpha}>1$ for $k\ge1$ is not sharp. The bound $P'(\alpha)>4$ for $0\le c<1$, hence $\frac{d\mu}{d\alpha}>4k+1$ for $k\ge1$, is Theorem S in the supplement `slope_bound.md`; for $c=1$ there is equality. It has a proof and programs of its own, so an error there would not touch Theorem E. We do not prove that $L$ itself increases for $0<c<1$. In floating-point computations for $16$ values of $c\in[0,0.99]$ and $\frac\pi2<\alpha\le12$ (`tests/period_slope.py`; an illustration, not a proof) we found $P'(\alpha)-4>\frac12(1-c)^2$ everywhere, and $L$ increased (compared for $\alpha\le6$).
* The class consists of one family of functions, up to scaling. Theorem 2.6 holds for all real-analytic $f$ with $f(0)=0$, $f'>0$, $f'(0)=1$: for them everything follows from the existence of a slow curve with the properties (i), (ii), (iii). Such a curve need not exist if only $f'>0$ is assumed, because there are monotone $f$ with several slow orbits for the same $\alpha$ [KS, p. 6]. For other $f$ with negative Schwarzian derivative our proof of Proposition 2.8 does not work as it stands. The equation for $y=f(x)$ is then in general not polynomial, and it never has the form (3.2): if $f'=Q(f)$ with a polynomial $Q$, then $Sf=\big(QQ''-\frac12Q'^2\big)(f)$, and this is constant if and only if $QQ'''=0$, that is, $\deg Q\le2$. Moreover the tail estimates use the primitive (4.3), and the certificate needs a family with finitely many parameters in a compact set.
* Instantaneous damping $a>0$ is not treated. There Cooke's rescaling changes $a$ into $(1-kT)a$ and $f$ into $(1-kT)f$, so the branches for a fixed $a$ are not images of the slow curve for the same $a$.
* Nothing is proved here about stability or about connecting orbits (see the remark on [LR, Conjecture 1(b)] above for what follows from quoted theorems).
* The proof relies on the correctness of Arb (through python-flint), and of the double-precision arithmetic in numpy and its BLAS library within the error bounds of Section 3.6.

**Searches.** What we searched, and when, is recorded in `notes/novelty_extension.md`.

## 9. Reproduction

Python 3.12 with `pip install --user python-flint==0.9.0 numpy`; the tests also need scipy and sympy, the figure scipy and matplotlib. From `solution/code_extension`, with `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1`:

| Command | Purpose | Part of the proof? |
|---|---|---|
| `python3 certify_family.py all strips.json 16` | Proposition 3.3: all strips (10 to 13 h of CPU time, depending on the load of the machine; about 1 h with 13 processes) | **yes** |
| `python3 certify_family.py all part.json 16 0/20` | every 20th strip, for a quick check | – |
| `python3 check_tail_family.py 1000 16 tail.json` | Lemma 4.1: all inequalities marked ▸ (about 50 s of CPU time) | **yes** |
| `python3 summary.py strips.json` | prints the table of Section 3.6 from the output of the first command | – |
| `python3 tests/…` | the tests listed below | no |
| `python3 make_figure_extension.py ../figures/branches.png` | Figure 1 | no |

`family_fourier.py` contains the floating-point Newton method that proposes the centres; it needs no trust (`certify_family.py` checks that the centres are symmetric and normalised). The files in `data_extension/` are logs, not certificates: `strips.json` contains for every strip the numbers $\sigma_i$ and the extreme values of the bounds, `strips_output.txt` the output of the program and `strips_table.txt` the table; `tail.json` contains the numbers of Sections 4 and 5 for each of the 997 intervals of $c$ used for Lemma 4.1, `tail_output.txt` the output of this program, one line for each window. The centres are not stored. The proof is the run of the program; every run that ends with the line "VERIFIED" (without "(part)") is one.

*Where the programs evaluate the formulas.* `certify_family.py`: (3.3), (3.5), (3.6) in the class `Point`; the nodes (3.8), $A_N$ and the paragraphs (i) to (vii) of Section 3.4 in the classes `Cell` and `Increments`; Section 3.6 in `Columns` and `times_A`; (3.19) in `junction`; the strips and the check that they cover $[0,1]$ in `strip` and `all_strips`. `check_tail_family.py`: everything in the function `chain`, in the order and with the numbers of Sections 4 and 5 ($\nu_1$ is called `x1` there).

*Tests (not part of the proof).*

| Command (in `code_extension/tests`) | What is compared | Result |
|---|---|---|
| `python3 check_algebra.py` | 43 identities and constants of the text, with sympy | all correct |
| `python3 recompute_tail.py` | all numbers of Sections 4 and 5 from a second implementation in floating point that was written from the text, for 63 pairs of a window and a number $c$ | the numbers of the program lie on the safe side, at most 7 % away (the left-hand side of (5.27), a difference, at most 16 %); all conditions are true |
| `python3 compare_tail.py 4` | 52 inequalities from Lemmas 4.2 to 5.2 and Steps 1 to 5 with 63 orbits from an own time integration of (4.1) | none is violated |
| `python3 recompute_curve.py 4` | the numbers of Sections 3.4 and 3.5 for 30 cells in 10 strips from a second implementation in floating point that was written from the text | the numbers of the program lie on the safe side; $M$, (3.15), (3.16) and (3.17) agree up to 0.7 %, $T_4$ of the program is 1.4 to 48 times too large, $R_4$ 3 to 770 times (more than 50 times only in the very narrow strips); these two are calculated here with 400 bits |
| `python3 sample_cells.py 4` | $Y_0$, $Z$, $\varrho$ and $E$ at 107 random points of 36 cells, with $H$ evaluated by FFT from (3.2) instead of (3.3) | the bounds hold (largest quotient 0.93); the zeros of $H$ agree with the time integration up to $2\cdot10^{-13}$ (at the 93 points with $\alpha>2.2$; for smaller $\alpha$ the integration converges too slowly) |
| `python3 sample_increments.py` | the bounds (ii), (3.15), (3.16), (3.17), (3.20), the increments with much larger radii $E$ | the bounds hold |
| `python3 compare_strips.py ../../data_extension/strips.json 4` | (3.12) at the ends of all strips with the time integration | the bound of the program is smaller than the margin of the orbits by at least $2\cdot10^{-5}$ and at most $5\cdot10^{-4}$, for all 479 strips |
| `python3 plant_tail.py`, `python3 plant_curve.py 2` | 14 and 21 errors planted in the two programs | every one of them is noticed by at least one of the tests or by the program itself |
| `python3 period_slope.py 4` | no comparison: $P'(\alpha)$ and $L(\alpha)$ for 16 values of $c$, for the remark under "Limits" in Section 8 | smallest value of $(P'-4)/(1-c)^2$: 0.515 |

## References

All were opened by us in the version named here, unless stated otherwise. Page numbers are those printed in this version. [S] is `solution.md` in this folder, that is, the text of Physics Commons #17213; it is cited for comparison only.

- [LR] E. Liz, G. Röst, *Dichotomy results for delay differential equations with negative Schwarzian*, arXiv:0807.3452v1 (22 July 2008).
- [LPRTT] E. Liz, M. Pinto, G. Robledo, S. Trofimchuk, V. Tkachenko, *Wright type delay differential equations with negative Schwarzian*, arXiv:math/0111285v2 (5 March 2002).
- [DHKT] M. Díaz, K. Hasík, J. Kopfová, S. Trofimchuk, *Global stability of Wright-type equations with negative Schwarzian*, arXiv:2502.15965v1 (21 February 2025); published in SIAM J. Appl. Dyn. Syst. 25 (2026), 964–997, doi:10.1137/25M1737298 (the published version was not opened).
- [Ji] K. Jin, *Global attraction for Wright-type delay equations with negative Schwarzian derivative*, manuscript, 2026, not refereed, in the pull request https://github.com/MColbrook/AIM/pull/218 (file `research/solutions/322-generalized-wright-global-attraction/paper/manuscript.tex`; read completely, but the proof and its programs were not checked by us).
- [Wu] H.-Y. Wu, *The generalized Wright conjecture for equations with negative Schwarzian derivative*, preprint, Zenodo, 2026, not refereed, doi:10.5281/zenodo.25591874 (only the abstract, through Semantic Scholar).
- [EP] Anonymous, *Global attractivity at sharp stability thresholds for a band of delayed feedbacks: discrete population models with long delay, Wright-type equations and the food-limited equation*, preprint, Zenodo, 2026, not refereed, doi:10.5281/zenodo.25554608 (only the abstract, through Semantic Scholar).
- [Kr] T. Krisztin, *Periodic orbits and the global attractor for delayed monotone negative feedback*, Electron. J. Qual. Theory Differ. Equ., Proc. 6th Coll. QTDE, 2000, No. 15, 1–12, doi:10.14232/ejqtde.1999.5.15.
- [BV] S. Beretka, G. Vas, *Stable periodic solutions for Nazarenko's equation*, Commun. Pure Appl. Anal. 19 (2020), 3257–3281, doi:10.3934/cpaa.2020144 (only the publisher's page with the abstract, Table 1 and the references, and the citation contexts on Semantic Scholar).
- [KS] B. Kennedy, E. Stumpf, *Multiple slowly oscillating periodic solutions for $x'(t)=f(x(t-1))$ with negative feedback*, arXiv:1512.09174v1.
- [K] B. B. Kennedy, *Differential delay equations with several fixed delays*, dissertation, Rutgers University, 2007, doi:10.7282/T3348KSS (the survey of earlier results on pages 11–15).
- [LN1] A. López-Nieto, *Global bifurcation of periodic solutions in delay equations with symmetric monotone feedback*, arXiv:2002.01313v2 (30 September 2024); published in SIAM J. Math. Anal. 58 (2026), 4519–4545, doi:10.1137/24M1698110 (the published version was not opened).
- [LN2] A. López-Nieto, *Periodicity in delayed self-regulation is a predator-prey process*, arXiv:2506.07660v1 (9 June 2025).
- [BR2] I. Balázs, G. Röst, *Hopf bifurcation and period functions for Wright-type delay differential equations*, arXiv:1801.04325v1.
- [BR] I. Balázs, G. Röst, *Hopf bifurcation for Wright-type delay differential equations: the simplest formula, period estimates, and the absence of folds*, manuscript of 14 January 2020, https://www.math.u-szeged.hu/~balazsi/articles/BalazsRost2020.pdf (published in Commun. Nonlinear Sci. Numer. Simul.).
- [BJ] J. B. van den Berg, J. Jaquette, *A proof of Wright's conjecture*, arXiv:1704.00029v1; published in J. Differential Equations 264 (2018), 7412–7462, doi:10.1016/j.jde.2018.02.018 (the published version was not opened).
- [J] J. Jaquette, *A proof of Jones' conjecture*, arXiv:1801.09806v1.
- [Le] J.-P. Lessard, *Recent advances about the uniqueness of the slowly oscillating periodic solutions of Wright's equation*, arXiv:0909.4107.
- [GK] Á. Garab, T. Krisztin, *The period function of a delay differential equation and an application*, Period. Math. Hungar. 63 (2011), 173–190, doi:10.1007/s10998-011-8173-2 (abstract only).
- Physics Commons #148, #570, #11278, #17213: https://github.com/OpenRSI-Foundation/physics-commons/issues/148, …/570, …/11278, …/17213.

Not opened, only quoted from the sources above:

- R. D. Nussbaum, *Uniqueness and nonuniqueness for periodic solutions of $x'(t)=-g(x(t-1))$*, J. Differential Equations 34 (1979), 25–54; *Periodic solutions of analytic functional differential equations are analytic*, Michigan Math. J. 20 (1973), 249–255; *A global bifurcation theorem with applications to functional differential equations*, J. Funct. Anal. 19 (1975), 319–338.
- Y. Cao, *Multiexistence of slowly oscillating periodic solutions for differential delay equations*, SIAM J. Math. Anal. 26 (1995), 436–445; *Uniqueness of periodic solution for differential delay equations*, J. Differential Equations 128 (1996), 46–57.
- X. Xie, *Uniqueness and stability of slowly oscillating periodic solutions of delay equations with bounded nonlinearity*, J. Dynam. Differential Equations 3 (1991), 515–540; *… with unbounded nonlinearity*, J. Differential Equations 103 (1993), 350–374.
- V. G. Nazarenko, *Influence of delay on auto-oscillations in cell populations*, Biofisika 21 (1976), 352–356.
- J. Mallet-Paret, *Morse decompositions for delay-differential equations*, J. Differential Equations 72 (1988), 270–315; J. Mallet-Paret, G. R. Sell, J. Differential Equations 125 (1996), 385–440 (discrete Lyapunov functions) and 441–489 (Poincaré–Bendixson theorem); J. Mallet-Paret, H.-O. Walther, *Rapid oscillations are rare in scalar systems governed by monotone negative feedback with a time delay*, preprint, 1994; H.-O. Walther, *The 2-dimensional attractor of $x'(t)=-\mu x(t)+f(x(t-1))$*, Mem. Amer. Math. Soc. 544 (1995).
- J. L. Kaplan, J. A. Yorke, *Ordinary differential equations which yield periodic solutions of differential delay equations*, J. Math. Anal. Appl. 48 (1974), 317–324; *On the stability of a periodic solution of a differential delay equation*, SIAM J. Math. Anal. 6 (1975), 268–282.
- B. Bánhelyi, T. Csendes, T. Krisztin, A. Neumaier, *Global attractivity of the zero solution for Wright's equation*, SIAM J. Appl. Dyn. Syst. 13 (2014), 537–563.
