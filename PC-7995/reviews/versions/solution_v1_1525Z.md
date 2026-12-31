# Small collisionless shells around a Schwarzschild black hole persist for all time

**Problem.** PC-7995 (PC-007995), *Nonlinear persistence of collisionless shells outside Schwarzschild black holes*.
Spherically symmetric, asymptotically flat Einstein–Vlasov (EV) system, massive particles, units $G=c=1$, particle rest mass $1$.

**Answer.** The first alternative holds. For the shells $f^\delta$ of Günther–Rein–Straub (arXiv:2204.10620, "GRS" below) with small $\delta$, *every* sufficiently small spherically symmetric perturbation of matter and metric keeps a bound exterior matter component for all $t\ge 0$. The matter mass in a fixed radial interval away from the horizon stays above a positive constant for all $t\ge0$ (Theorem A). If the perturbation is smaller than a fixed fraction of the shell, the mass in the original shell interval stays above one half of the shell mass, and the exterior matter stays close to the shell for all time (Theorem B, Corollary 1.3). Hence no sequence of perturbations converging to a nonzero small shell can tend to vacuum Schwarzschild on bounded radial intervals.

**Idea in four sentences.** (1) Inside the centrifugal barrier a particle that moves inward can never turn around, so the barrier acts as a one-way membrane. (2) A particle that crosses the barrier exchanges only $O(\eta)$ energy with the rest of the matter while it falls to $r=\tfrac52M$ ($\eta$ = size of the matter), so it carries local energy at least $E^0+g/2$, where $E^0$ is the cut-off energy of the shell and $g>0$ is the height of the barrier above $E^0$. (3) The shell has average local energy at most $E^0$, and total energy and particle number are conserved, so a fixed fraction of the particles cannot leave the well. (4) With the Casimir functionals as additional conserved quantities the same bookkeeping gives full nonlinear (Lyapunov) stability, because each lost particle costs a fixed positive amount of energy–Casimir.

What is cited and not reproved: the construction of the shells (GRS), the global existence theorem for the exterior problem of Rein–Rendall–Schaeffer (gr-qc/9306020, used in Proposition 2.1), and, only for the extension to initial slices that cross the horizon (Theorem C, Section 7), the results of Dafermos–Rendall (gr-qc/0411075) and Dafermos (gr-qc/0403032). Everything else is proved below. Section 8 lists the numerical and computer-algebra checks; no step of the proofs depends on them.

---

## 1. Setting and results

### 1.1 The system

Metric in Schwarzschild (polar-areal) coordinates, GRS (1.4):
$$ds^2=-e^{2\mu(t,r)}dt^2+e^{2\lambda(t,r)}dr^2+r^2d\Omega^2 .$$
By spherical symmetry $f=f(t,r,w,L)\ge0$ with radial momentum $w\in\mathbb R$ and squared angular momentum $L\ge0$; $dv=\frac{\pi}{r^2}\,dw\,dL$, $dx\,dv=4\pi^2dr\,dw\,dL$. Put
$$\langle v\rangle=\sqrt{1+w^2+L/r^2},\qquad u=\frac{w}{\langle v\rangle}\in(-1,1),$$
$$\rho=\int\langle v\rangle f\,dv,\quad p=\int\frac{w^2}{\langle v\rangle}f\,dv,\quad j=\int wf\,dv .$$
The Vlasov equation says that $f$ is constant along the characteristics
$$\dot r=e^{\mu-\lambda}\frac{w}{\langle v\rangle},\qquad \dot w=-\dot\lambda w-e^{\mu-\lambda}\mu'\langle v\rangle+e^{\mu-\lambda}\frac{L}{r^3\langle v\rangle},\qquad \dot L=0, \tag{1.1}$$
and the field equations GRS (1.7)–(1.9) with a central black hole of mass $M'>0$ (GRS (1.15), (1.19)) are equivalent to
$$e^{-2\lambda}=1-\frac{2m}{r},\qquad m(t,r)=M'+4\pi\int_{2M'}^{r}s^2\rho(t,s)\,ds,\qquad \mu'=e^{2\lambda}\Big(\frac m{r^2}+4\pi rp\Big),\quad \lim_{r\to\infty}\mu=0, \tag{1.2}$$
$$\lambda'=e^{2\lambda}\Big(4\pi r\rho-\frac m{r^2}\Big),\qquad \dot\lambda=-4\pi re^{\lambda+\mu}j . \tag{1.3}$$
(GRS (1.10) follows from these.) GRS call this the *EV system with Schwarzschild-singularity of mass $M'$*.

**Perturbation class.** For $M'>0$ let $\mathcal A(M')$ be the set of spherically symmetric $\mathring f\in C^1_c(\{r>2M'\}\times\mathbb R^3)$, $\mathring f\ge0$, with $2\mathring m(r)<r$ for all $r>2M'$ (GRS (1.18)). In this gauge the constraints are solved exactly by (1.2), so *all* perturbations of matter and metric that satisfy the Einstein constraints are parametrised by the pair $(M',\mathring f)$: the black hole mass may change, and matter may be added, removed, displaced or kicked anywhere outside the black hole. Data on other slices, including slices through the horizon with matter on both sides of it, are treated in Section 7.

### 1.2 The shells

Fix the parameters as in GRS Section 2.2. For $L\ge0$ let
$$\Psi_L(r)=\sqrt{1-\tfrac{2M}r}\,\sqrt{1+\tfrac L{r^2}}\qquad\text{(GRS (2.10), there }\Psi^0_L).$$
For $L>12M^2$ it has exactly two critical points, the barrier top $s_L$ and the bottom of the well $r_L>s_L$ (GRS Lemma 2.1; explicitly $s_L,r_L=\frac{L\mp\sqrt{L^2-12M^2L}}{2M}$). Let
$$M>0,\quad L_0>12M^2,\quad l>-\tfrac12,\quad e_{\min}:=\Psi_{L_0}(r_{L_0})<E^0<\min\{1,\Psi_{L_0}(s_{L_0})\},$$
and let $\Phi:\mathbb R\to[0,\infty)$ satisfy GRS's ($\Phi$1) ($\Phi\in L^\infty_{loc}$, $\Phi=0$ on $(-\infty,0]$) and ($\Phi$3) ($\Phi>0$ on $(0,\alpha_0)$ for some $\alpha_0>0$). For $\delta>0$ GRS construct a cut-off energy $E^\delta\in(0,1)$ and the static solution (GRS (2.6)–(2.20), Prop. 2.3)
$$f^\delta=\delta\,\Phi\Big(1-\frac{E}{E^\delta}\Big)(L-L_0)_+^l\ \text{ for } r>s_{L_0},\qquad f^\delta=0\ \text{ for } r\le s_{L_0},\qquad E=e^{\mu^\delta}\langle v\rangle , \tag{1.4}$$
with black hole mass $M$, shell mass $M^\delta=4\pi\int r^2\rho^\delta dr>0$ and support in $[R^0_{\min},R^0_{\max}]$, where $R^0_{\min}=r_-(E^0,L_0)>\max\{4M,s_{L_0}\}$ and $R^0_{\max}=r_+(E^0,L_0)$ are the two radii beyond the barrier where $\Psi_{L_0}=E^0$ (GRS (2.17), (2.18)). GRS Theorem 7.1: if $\Phi\in C^1(\mathbb R)$ (and $\partial_E\varphi<0$ on the support, their condition (S3)), then $f^\delta$ is linearly stable for $0<\delta\le\delta_0$.

We write $f_0=f^\delta$, $m_0(r)=M+m^\delta(r)$, $\mu_0,\lambda_0$ for the shell, $N^\delta$ for its particle number, and use these exact facts from GRS. With $y^\delta=\ln E^\delta-\mu^\delta$ and $y^0=\ln E^0-\frac12\ln(1-\frac{2M}r)$,
$$y^\delta\le y^0,\qquad y^\delta=y^0\ \text{ on }(2M,R^0_{\min}]\qquad\text{(GRS (2.15), (2.16))}. \tag{1.5}$$
Consequences. (a) $E^\delta\le E^0$ (let $r\to\infty$). (b) $e^{\mu_0}\sqrt{1+L/r^2}=E^\delta e^{-y^\delta}\sqrt{1+L/r^2}\ge\frac{E^\delta}{E^0}\Psi_L(r)$, with equality for $r\le R^0_{\min}$. (c) The function
$$\kappa(r):=e^{\mu_0(r)+\lambda_0(r)}$$
is nondecreasing (since $\mu_0'+\lambda_0'=4\pi re^{2\lambda_0}(\rho_0+p_0)\ge0$), tends to $1$ at infinity, and equals $\kappa_b:=E^\delta/E^0$ on $(2M,R^0_{\min}]$ (there $e^{\lambda_0}=(1-\frac{2M}r)^{-1/2}$). 

### 1.3 The well, the barrier, and good particles

Let
$$g:=\min\{1,\Psi_{L_0}(s_{L_0})\}-E^0>0,\qquad K:=[L_0,L_1],\quad L_1\text{ defined by }\Psi_{L_1}(r_{L_1})=E^0 .$$
($L\mapsto\Psi_L(r_L)$ is continuous and strictly increasing from $e_{\min}$ at $L_0$ to $1$, so $L_1>L_0$ exists.) If $f^\delta(r,w,L)>0$ then $L>L_0$, $r>s_{L_0}\geq s_L$ and, by (b), $\Psi_L(r)<E^0$, hence $\Psi_L(r_L)<E^0$ and $L<L_1$: **the shell has $L\in K$.**

For $L\in K$: $s_L=6M/(1+\sqrt{1-12M^2/L})\in(3M,6M)$ is nonincreasing in $L$, and $\Psi_L(s_L)\ge\Psi_{L_0}(s_{L_0})\ge E^0+g$ (because $\Psi_L$ increases with $L$ pointwise, $\Psi_L(s_L)\ge\Psi_L(s_{L_0})\ge\Psi_{L_0}(s_{L_0})$ if $s_{L_0}\le r_L$, which is true since $s_{L_0}<r_{L_0}\le r_L$ and $s_L$ is the maximum point of $\Psi_L$ on $(2M,r_L]$). By compactness of $K$ there is $c_1\in(0,M/4]$, depending only on $(M,L_0,E^0)$, such that
$$a_L:=s_L-c_1\ \ (>\tfrac{11}4M)\quad\text{satisfies}\quad \Psi_L(a_L)\ge E^0+\tfrac34g\quad\text{for all }L\in K. \tag{1.6}$$
Set $r_b:=\frac52M$. So $r_b<a_L<s_L$.

**Good and foreign particles.** For data $\mathring f\in\mathcal A(M')$ a particle (characteristic) is *good* if $L\in K$ and $r>a_L$ at $t=0$; all other particles are *foreign*. All particles of the shell are good. $N_g$ is the number of good particles, where the number of particles in a set is $\iint f\,4\pi^2e^{\lambda}dr\,dw\,dL$.

**Size of the data.** Let $F(L)=\sup_{r,w}\mathring f(r,w,L)$, $M_{ADM}=\lim_{r\to\infty}\mathring m(r)$, and
$$\eta=\eta[\mathring f]:=\max\Big\{M_{ADM}-M',\ M\int_0^\infty\Big(1+\frac L{M^2}\Big)F(L)\,dL\Big\}. \tag{1.7}$$
For the shell $\eta[f^\delta]\le C\delta$ (Lemma 6.1).

### 1.4 Results

**Theorem A (persistence).** Let $M,L_0,E^0$ be as in 1.2. There are $\eta_0>0$ and $R_*<\infty$, depending only on $(M,L_0,E^0)$, such that the following holds with
$$I_*:=[\tfrac{11}4M,R_*],\qquad \theta_0:=\frac{g}{8(E^0-e_{\min}+g/2)}\in(0,\tfrac14].$$
Let $|M'-M|\le\eta_0$, $\mathring f\in\mathcal A(M')$, $\eta[\mathring f]\le\eta_0$ and
$$M_{ADM}-M'\ \le\ \big(E^0+\tfrac g4\big)N_g . \tag{1.8}$$
Then the solution is global in $t$, and for every $t\ge0$ at least $\theta_0N_g$ of the good particles are in $I_*$ at time $t$. In particular
$$4\pi\int_{I_*}r^2\rho(t,r)\,dr\ \ge\ \tfrac12\theta_0N_g\qquad\text{for all }t\ge0 .$$
Moreover there is a set of good particles, of total number at least $\theta_0N_g$, none of which ever enters $\{r\le\frac52M\}$ and each of which is in $I_*$ at arbitrarily late times.

Condition (1.8) is open, and every shell satisfies it with room to spare: $N_g=N^\delta$ and $M^\delta\le E^0N^\delta$ (Section 5). So Theorem A applies to all shells with $\delta\le\delta_A$ and to all their sufficiently small perturbations. It does not use linear stability.

**Theorem B (Lyapunov stability of the exterior matter).** Assume in addition

($\Phi$4) $\Phi$ is Lipschitz and strictly increasing on $[0,\alpha_*]$, $\alpha_*:=1-e_{\min}/E^0$.

(This contains GRS's linearly stable family: $\Phi\in C^1(\mathbb R)$ with $\partial_E\varphi<0$ on the support.) There are $\delta_B,c_0>0$ and $C<\infty$, depending only on $(M,L_0,E^0,l,\Phi)$, such that for $0<\delta\le\delta_B$ and all $M'$, $\mathring f\in\mathcal A(M')$ with $|M'-M|+\eta[\mathring f]+D(0)\le c_0$ the following holds. Let $D(t)\ge0$ be the energy–Casimir distance (6.6) to $f_0=f^\delta$, let $N_{lost}(t)$ be the number of good particles with $r\le r_b$ at time $t$, and
$$\mathfrak d:=D(0)+\big[\mathring m(r_b)-M'\big]+\big(M_{ADM}-M-M^\delta\big)^2 .$$
Then for all $t\ge0$:

1. $D(t)+N_{lost}(t)\le C\,\mathfrak d$;
2. $\displaystyle\iint_{r>r_b}h_0\,|f(t)-f_0|\,dz\le C(\sqrt{\delta\mathfrak d}+\mathfrak d)$, where $h_0$ is the particle energy in the shell metric and $f(t)$, $f_0$ are compared at equal canonical coordinates $(r,q,L)$, $q=e^\lambda w$;
3. $\displaystyle\sup_{r\ge r_b}|m(t,r)-m_0(r)|\le C(|M_{ADM}-M-M^\delta|+\sqrt{\delta\mathfrak d}+\mathfrak d)$;
4. the matter mass in $J:=[R^0_{\min},R^0_{\max}]$ is at least $M^\delta-C(|M_{ADM}-M-M^\delta|+\sqrt{\delta\mathfrak d}+\mathfrak d)$.

**Corollary 1.3 (answer to the question).** Let ($\Phi$1), ($\Phi$3), ($\Phi$4) hold and fix $R,W,\Lambda<\infty$ such that all shells $f^\delta$, $\delta\le1$, are supported in $\{r\le R,|w|\le W,L\le\Lambda\}$. There are $\delta_1,c_1'>0$ such that for all $0<\delta\le\delta_1$ and all $(M',\mathring f)$, $\mathring f\in\mathcal A(M')$, supported in the same set, with
$$|M'-M|\le c_1'\delta,\qquad \sup|\mathring f-f^\delta|\le c_1'\delta ,$$
the matter mass in the fixed interval $J=[R^0_{\min},R^0_{\max}]\subset(4M,\infty)$ is at least $\frac12M^\delta$ for all $t\ge0$. As $|M'-M|+\sup|\mathring f-f^\delta|\to0$ with $\delta$ fixed, the bounds in Theorem B tend to $0$ uniformly in $t\ge0$.

So the allowed perturbation is a fixed fraction of the shell, uniformly in $\delta$; and the solution never comes close to vacuum Schwarzschild on $J$.

---

## 2. Global existence

**Proposition 2.1.** For $M'>0$ and $\mathring f\in\mathcal A(M')$ the system (1.1)–(1.3) has a unique $C^1$ solution for all $t\ge0$ with $f(0)=\mathring f$; $f(t)$ has compact support in $\{r>2M'\}$ for each $t$.

GRS (after (1.19)) state that the methods of Rein–Rendall–Schaeffer (RRS, gr-qc/9306020) give this. Here is the argument. RRS consider the *exterior problem*: data on $r\ge r_1>0$, the region $W(T,r_1)=\{0\le t<T,\ r\ge r_1+t\}$, and $m(t,r)=m_\infty-4\pi\int_r^\infty s^2\rho\,ds$ with a prescribed $m_\infty$. Their Theorems 3.1, 3.2 and the paragraph after Theorem 3.2 give a unique global $C^1$ solution on $W(\infty,r_1)$ whenever $\mathring f\in C^1_c$, $2\mathring m(r)<r$ on $r\ge r_1$ and $\int_{|x|\ge r_1}\int\langle v\rangle\mathring f\,dv\,dx<m_\infty$.

Given $\mathring f\in\mathcal A(M')$ let $r_{\min}(0)>2M'$ be the infimum of $r$ on its support, $d=r_{\min}(0)-2M'$, $r_1=2M'+d/2$, $m_\infty=M_{ADM}$. Solve the exterior problem. Since $|\dot r|\le e^{\mu-\lambda}\le1$ (see (3.1)), for $0\le t\le d/4$ the matter stays in $r\ge r_{\min}(0)-t\ge r_1+t$. Hence no matter crosses the inner boundary, $m=M'$ near it, and the solution extends to $2M'<r<r_1+t$ by the Schwarzschild metric of mass $M'$ ($f=0$, $m=M'$, $\mu(t,r)=\mu(t,r_1+t)+\frac12\ln\frac{1-2M'/r}{1-2M'/(r_1+t)}$). This solves (1.1)–(1.3) on $[0,d/4]$. Repeat from time $d/4$. As long as the solution exists,
$$\dot r\ge-e^{\mu-\lambda}\ge-e^{-2\lambda}\geq-\Big(1-\frac{2M'}r\Big)\ge-\frac{r-2M'}{2M'}\ \Longrightarrow\ r_{\min}(t)-2M'\ge(r_{\min}(0)-2M')e^{-t/2M'} ,$$
so the step lengths $\frac14(r_{\min}(t_k)-2M')$ are bounded below on bounded time intervals and the $t_k$ tend to infinity. $\square$

*Remark (momentum bound, for completeness).* The only quantity that must be controlled is $P(t)=\sup\{|w|\}$ on the support. From (1.1)–(1.3), $\dot w=4\pi re^{\lambda+\mu}(jw-p\langle v\rangle)-e^{\lambda+\mu}\frac m{r^2}\langle v\rangle+e^{\mu-\lambda}\frac{L}{r^3\langle v\rangle}$. For $w>0$ one has $jw-p\langle v\rangle=\int\tilde f\tilde w\frac{w\langle\tilde v\rangle-\tilde w\langle v\rangle}{\langle\tilde v\rangle}d\tilde v$, and the positive part of the integrand is at most $\tilde f\,\tilde w\,w(1+\tilde L/r^2)\langle\tilde v\rangle^{-2}$ on $0<\tilde w\le C(1+w)$, so the largest outgoing momentum satisfies $\dot P_+\le C(1+P_+)\ln(2+P_+)$. For $w<0$ the same algebra gives $\frac{d}{dt}w^2\le C(P_+)(1+w^2+P_-^2)$, so $P_-$ is bounded on bounded time intervals too. This is the estimate of RRS Section 2 in the present notation.

---

## 3. Conserved quantities, energy exchange, energy budget

### 3.1 Elementary consequences of the field equations

From (1.2), (1.3): $(\mu+\lambda)'=4\pi re^{2\lambda}(\rho+p)\ge0$ and $\mu+\lambda\to0$ at infinity, so
$$\mu+\lambda\le0,\qquad e^{\mu-\lambda}=e^{\mu+\lambda}e^{-2\lambda}\le1-\frac{2m}r\le1. \tag{3.1}$$
Also $\mu\le0$, $m$ is nondecreasing in $r$, $M'\le m\le M_{ADM}$. Differentiating $e^{-2\lambda}=1-2m/r$ in $t$ and using (1.3),
$$\partial_tm=-4\pi r^2e^{\mu-\lambda}j. \tag{3.2}$$

### 3.2 Canonical variables

Let $q=e^{\lambda}w$ (the canonical momentum $p_r$) and $H(t,r,q,L)=e^\mu\sqrt{1+e^{-2\lambda}q^2+L/r^2}$. Then (1.1) is $\dot r=\partial_qH$, $\dot q=-\partial_rH$ (check I1). Therefore the flow preserves
$$dz:=4\pi^2\,dr\,dq\,dL=4\pi^2e^{\lambda}dr\,dw\,dL ,$$
and $f$ is constant along it. Consequences, for all $t$:

* **$L$ is conserved** along each characteristic.
* **Number and Casimirs:** $\iint C(f,L)\,dz$ is conserved for every measurable $C$ with $C(0,L)=0$ for which the integral exists; the bound $f(t,r,w,L)\le F(L)$ is conserved.
* **ADM mass:** $M_{ADM}=\lim_{r\to\infty}m$ is conserved by (3.2), as $j$ has compact support.

### 3.3 Local energy and the exchange law

The particle energy $e^\mu\langle v\rangle$ is *not* conserved, since $\mu$ depends on $t$. We use the **local energy**
$$\varepsilon:=e^{-\lambda}\langle v\rangle=\sqrt{1-\tfrac{2m}r}\,\langle v\rangle ,$$
which has two advantages. First, $m'=4\pi r^2\rho=4\pi^2\iint\varepsilon f\,dq\,dL$, so
$$m(t,r_2)-m(t,r_1)=\iint_{r_1<r<r_2}\varepsilon f\,dz,\qquad M_{ADM}-M'=\iint\varepsilon f\,dz; \tag{3.3}$$
by (3.2), with $4\pi r^2e^{\mu-\lambda}j=4\pi^2\iint\dot r\,\varepsilon f\,dq\,dL$,
$$\partial_tm(t,r)=-4\pi^2\iint\dot r\,\varepsilon f\,dq\,dL\Big|_{r}: \tag{3.4}$$
*a particle that crosses the sphere of radius $r$ changes $m(t,r)$ by exactly its local energy.* Second, its rate of change is an exact pair exchange.

**Lemma 3.1.** Along a characteristic, with $u=w/\langle v\rangle$, $\tilde u=\tilde w/\langle\tilde v\rangle$, $\tilde f=f(t,r,\tilde w,\tilde L)$, $d\tilde v=\frac\pi{r^2}d\tilde w\,d\tilde L$,
$$\frac{d\varepsilon}{dt}=4\pi re^\mu\int\tilde f\,\langle v\rangle\langle\tilde v\rangle(\tilde u-u)(1-u\tilde u)\,d\tilde v , \tag{3.5}$$
$$\frac{dq}{dt}=4\pi re^{\mu+2\lambda}\int\tilde f\,\langle v\rangle\langle\tilde v\rangle(u^2-\tilde u^2)\,d\tilde v+S,\qquad S=-e^{\mu+2\lambda}\frac m{r^2}\Big(\langle v\rangle+\frac{w^2}{\langle v\rangle}\Big)+e^\mu\frac L{r^3\langle v\rangle}. \tag{3.6}$$

*Proof.* By (1.1) the $L$-terms cancel in $\frac{d}{dt}\langle v\rangle$ and
$$\dot\varepsilon=-e^{-\lambda}\Big[\dot\lambda\Big(\langle v\rangle+\frac{w^2}{\langle v\rangle}\Big)+e^{\mu-\lambda}(\lambda'+\mu')w\Big]=4\pi re^\mu\Big[j\Big(\langle v\rangle+\frac{w^2}{\langle v\rangle}\Big)-(\rho+p)w\Big].$$
Insert the integrals for $j,\rho,p$. For $q$: $\dot q=e^\lambda[(\dot\lambda+\lambda'\dot r)w+\dot w]=e^\mu\big[\lambda'\frac{w^2}{\langle v\rangle}-\mu'\langle v\rangle+\frac L{r^3\langle v\rangle}\big]$; insert (1.2), (1.3). (Checks I2, I3, I7.) $\square$

The kernels in (3.5) and (3.6) are antisymmetric under exchange of the two particles. Hence for any two sets of particles the total energy (momentum $q$) that the first gains from the second equals what the second loses to the first, at each time and radius; and **in each encounter at equal radius the particle with the smaller $u$ (moving inward relative to the other) gains local energy.** In particular the total self-exchange within any set of particles is zero.

### 3.4 Flux through a sphere and the energy budget

By (3.4), for fixed $R>2M'$,
$$m(t,R)=\mathring m(R)+\mathrm{In}_R(t)-\mathrm{Out}_R(t), \tag{3.7}$$
where $\mathrm{In}_R$ ($\mathrm{Out}_R$) is the sum of the local energies, at the moment of crossing, of all inward (outward) crossings of $r=R$ up to time $t$. Lemma 4.2 below shows that for $R\le3M'$ the outflow is at most the energy of the matter that was initially inside $R$ and moving outward. So if there is no matter initially inside $R\le 3M'$, then $m(t,R)$ is nondecreasing in $t$; this is the form in which "the black hole mass does not decrease" appears in this gauge.

**The energy budget alone does not prevent total infall.** *For small $\delta$ there are data $(M,\mathring f)$ with the same $M_{ADM}$, particle number, distribution of $L$ and values of all Casimirs as the shell $f^\delta$, and with no matter at all in $r>r_b=\frac52M$.* Indeed, close to $r=2M$ particles of any $L$ can have arbitrarily small local energy: in canonical variables $\varepsilon^2=x(1+L/r^2)+x^2q^2$ with $x=1-2m/r$. For given $\epsilon_1>0$ the set $\{2M+\sqrt\delta M<r<r_b,\ \varepsilon<\epsilon_1\}$ in the $(r,q)$ plane contains $\{x(1+L/r^2)<\frac12\epsilon_1^2,\ |q|<\epsilon_1/(2x)\}$, whose area is at least $c(\epsilon_1)M\ln(1/\delta)-C(\epsilon_1)M$; the self-gravity of the matter changes $x\ge c\sqrt\delta$ only by $O(\delta)$. So for small $\delta$ this area exceeds the $(r,q)$-area of the support of $f^\delta(\cdot,\cdot,L)$ for every $L$, and $f^\delta$ can be rearranged, at fixed $L$ and with preserved $dr\,dq$, into $\{2M<r<r_b\}$ with all local energies below $\epsilon_1$. Other rearrangements into the same region have energies as large as we like, and by continuity one of them has $\iint\varepsilon\mathring f\,dz=M^\delta$. (The script `check_budget.py` constructs such a state explicitly.) So no argument that uses only conserved quantities can work. What prevents this evolution is dynamics: a particle can reach the inner region only over the barrier, and it must arrive there with a large local energy. This is the content of Section 4.

---

## 4. The barrier as a one-way membrane

**Standing assumption in Sections 4–6:** $|M'-M|\le M/100$ and $\eta\le M/100$. $C$ denotes constants that depend only on the fixed parameters $(M,L_0,E^0)$ (in Section 6 also on $l,\Phi$), never on $\delta$, $t$, the data or the particle. The system is invariant under $r\to\sigma r$, $t\to\sigma t$, $M\to\sigma M$, $L\to\sigma^2L$, $f\to\sigma^{-2}f$ ($w,\langle v\rangle,\varepsilon,\mu,\lambda$ unchanged), so in Sections 4–6 we may and do take $M=1$ whenever a constant would otherwise carry a dimension.

For $r\ge r_b=\frac52M$ and all $t\ge0$: $0.99M\le M'\le m\le M'+\eta\le1.02M$, so $1-\frac{2m}r\ge0.184$. Moreover $\mu(t,r)=-\int_r^\infty e^{2\lambda}(\frac m{s^2}+4\pi sp)ds\ge\frac12\ln\big(1-\frac{2.04M}r\big)-\frac{6}{r_b}\eta$, because $p\le\rho$ and $4\pi\int s^2\rho\,ds\le\eta$. Hence
$$e^{2\lambda}\le6,\qquad e^\mu\ge\tfrac25,\qquad e^{\mu-\lambda}\ge\tfrac16\qquad\text{for }r\ge r_b,\ t\ge0. \tag{4.1}$$

### 4.1 No turning back

**Lemma 4.1.** (a) Let a particle with any $L\ge0$ have $r\le3M'$ and $w\le0$ at some time $t_*$. Then $w<0$ and $r$ is strictly decreasing for all $t>t_*$.
(b) There is $\eta_1>0$ such that if $|M'-M|\le\eta_1$ the same is true for $L\in K$ and $r(t_*)\le a_L$. Moreover there is $c_2>0$ with
$$e^{\mu-\lambda}\Big[\frac{m}{r(r-2m)}-\frac L{r(r^2+L)}\Big]\ge2c_2\qquad\text{for }L\in K,\ r_b\le r\le a_L,\ t\ge0. \tag{4.2}$$

*Proof.* If $w=0$ then $\langle v\rangle^2=1+L/r^2$ and (1.1) gives $\dot w=-e^{\mu-\lambda}\langle v\rangle\big[\mu'-\frac L{r(r^2+L)}\big]$. By (1.2), $p\ge0$, and because $m\mapsto\frac m{r(r-2m)}$ is increasing, $\mu'\ge\frac m{r(r-2m)}\ge\frac{M'}{r(r-2M')}$. Now
$$\frac{M'}{r(r-2M')}-\frac{L}{r(r^2+L)}=\frac{3M'-r}{r(r-2M')}+\frac r{r^2+L}>0\qquad(r\le3M'). \tag{4.3}$$
So $\dot w<0$ whenever $w=0$ and $r\le3M'$. Hence $w<0$ immediately after $t_*$; $r$ then decreases; and $w$ cannot return to $0$, because at the first such time $\dot w\ge0$, a contradiction. This is (a). For (b) note that $\frac{M}{r(r-2M)}-\frac L{r(r^2+L)}=\frac d{dr}\ln\Psi_L(r)=\frac{M(s_L-r)(r_L-r)}{r(r-2M)(r^2+L)}$, which is bounded below by a positive constant on the compact set $\{L\in K,\ r_b\le r\le a_L\}$. By continuity in the mass, by monotonicity in $m\ge M'$ and by (4.1), (4.2) follows for small $|M'-M|$. With (4.2) for $r\ge r_b$ and (4.3) for $r\le r_b<3M'$ the argument of (a) applies. $\square$

**Consequence.** A good particle either stays in $r>a_L$ for all time, or it reaches $r=a_L$ at a first time $t_0>0$, with $w(t_0)<0$, and then moves inward for ever. ($w(t_0)\le0$ as $r>a_L$ before; and $w(t_0)=0$ would give $\dot w(t_0)<0$, so $w>0$ just before $t_0$, which is impossible.)

### 4.2 The matter that starts close to the black hole can bring out only its own energy

**Lemma 4.2.** Let $0<R\le3M'$, $R>2M'$. The total local energy carried outward through $r=R$ during $[0,\infty)$ is at most $\iint_{r<R,\,w>0}\mathring\varepsilon\mathring f\,dz\le\mathring m(R)-M'$. Every particle crosses $r=R$ inward at most once. Consequently, for all $t\ge0$,
$$m(t,R)-M'\ \ge\ \mathrm{In}_R(t). \tag{4.4}$$

*Proof.* Let a particle have $r(s)<R$ (or $r(s)=R$) and $w(s)>0$ at time $s$. Then $w>0$ on all of $[0,s]$ and $r<R$ on $[0,s)$: otherwise let $s_1\in[0,s)$ be the last time with $w(s_1)\le0$; on $(s_1,s]$ $r$ increases, so $r(s_1)\le R\le3M'$ and Lemma 4.1(a) gives $w<0$ after $s_1$, a contradiction. Let $\mathcal G(s)$ be the set of particles that have $r<R$, $w>0$ during all of $[0,s]$. We have shown: at time $s$ and at every radius $r<R$ the particles with $w>0$ are exactly those of $\mathcal G(s)$; and every particle that crosses $R$ outward at time $s$ was in $\mathcal G(s')$ for all $s'<s$. For a particle in $\mathcal G(0)$ let $\tau$ be the time when it leaves $\mathcal G$ (by crossing $R$ or by $w=0$), $\tau=\infty$ if it never does. Then, integrating over the particles of $\mathcal G(0)$,
$$\iint_{\mathcal G(0)}\varepsilon(\min\{\tau,T\})\mathring f\,dz=\iint_{\mathcal G(0)}\mathring\varepsilon\mathring f\,dz+\int_0^T\iint_{\mathcal G(s)}\frac{d\varepsilon}{ds}f\,dz\,ds .$$
In the last integral insert (3.5). Pairs with both particles in $\mathcal G(s)$ cancel by antisymmetry. In the remaining pairs the partner has the same $r<R$ and $\tilde w\le0$, so $\tilde u\le0<u$ and the integrand of (3.5) is $\leq 0$. So the last term is $\le0$. As $\varepsilon>0$, the energy that has crossed $R$ outward before time $T$ is at most the left side, hence at most $\iint_{\mathcal G(0)}\mathring\varepsilon\mathring f\,dz$. After an inward crossing of $R\le3M'$ the particle moves inward for ever by Lemma 4.1(a). (4.4) follows from (3.7). $\square$

### 4.3 Energy exchange along one trajectory in bounded time

A single particle can meet other particles at arbitrarily large relative momentum, and the density $\rho$ is not bounded pointwise by the conserved quantities uniformly in time. The next lemma nevertheless bounds the total exchange along any trajectory in bounded time by $C\eta$.

Use the rapidity $\theta$: with $N=\sqrt{1+L/r^2}$ write $w=N\sinh\theta$, so $\langle v\rangle=N\cosh\theta$, $u=\tanh\theta$, $dw=\langle v\rangle d\theta$ at fixed $r,L$. From (1.1)–(1.3) (check I4)
$$\dot\theta=4\pi re^{\mu+\lambda}\int\tilde f\,\langle\tilde v\rangle\,\tilde u\,(u-\tilde u)\,d\tilde v-e^{\mu-\lambda}\Big[\frac{m}{r(r-2m)}-\frac L{r(r^2+L)}\Big]. \tag{4.5}$$
For a trajectory $(r(t),\theta(t),L)$ let
$$\mathcal X(t):=\int f(t,r(t),\tilde w,\tilde L)\,\langle\tilde v\rangle\,|\tilde u-u(t)|\,d\tilde v .$$

**Lemma 4.3.** For all $\Theta,T\ge1$ there are $\eta_2(\Theta,T)>0$ and $C(\Theta,T)$ (depending also on $M,L_1$) such that: if $\eta\le\eta_2$ and a characteristic with $L\le L_1$ satisfies $r_b\le r(t)\le6M$ and $|\theta(t)|\le\Theta$ on a time interval $I$ of length at most $T$, then
$$\int_I\mathcal X(t)\,dt\le C(\Theta,T)\,\eta .$$

*Proof.* $C_\Theta$ denotes constants depending on $\Theta$ (and $M$, $L_1$).

*Near part.* The partners with $|\tilde\theta-\theta|\le1$ contribute at most
$$\frac\pi{r^2}\int_0^\infty\!\!F(\tilde L)\int_{|\tilde\theta-\theta|\le1}\tilde N^2\cosh^2\tilde\theta\cdot2\,d\tilde\theta\,d\tilde L\le C_\Theta\int(1+\tilde L/M^2)F(\tilde L)\,d\tilde L\le C_\Theta\eta .$$

*Far part.* Define
$$\mathcal Y(t):=4\pi r^2e^\mu\int f\,\tilde N\sinh(\tilde\theta-\theta)\,(\tilde u-u)\,d\tilde v\quad\text{at }r=r(t).$$
The integrand is nonnegative because $\tilde u-u=\tanh\tilde\theta-\tanh\theta$ has the sign of $\tilde\theta-\theta$. If $|\tilde\theta-\theta|\ge1$ then $\langle\tilde v\rangle=\tilde N\cosh\tilde\theta\le\tilde Ne^{|\theta|}\cosh(\tilde\theta-\theta)\le2e^{\Theta}\tilde N|\sinh(\tilde\theta-\theta)|$. With $e^\mu\ge\frac25$ the far part of $\mathcal X$ is at most $C_\Theta\mathcal Y$. Altogether
$$\mathcal X\le C_\Theta(\eta+\mathcal Y). \tag{4.6}$$

*$\mathcal Y$ is a flux.* Consider the canonical momentum and the energy of the matter outside the moving radius $r(t)$,
$$\mathcal Q(t)=\iint_{\tilde r>r(t)}\tilde q\tilde f\,d\tilde z,\qquad \mathcal E(t)=\iint_{\tilde r>r(t)}\tilde\varepsilon\tilde f\,d\tilde z=M_{ADM}-m(t,r(t)),$$
and, with $\lambda_*(t)=\lambda(t,r(t))$,
$$G:=a\,\mathcal Q-b\,\mathcal E,\qquad a=e^{-\lambda_*}\cosh\theta,\quad b=e^{\lambda_*}\sinh\theta .$$
A particle at radius $r(t)$ enters $\{\tilde r>r(t)\}$ with relative velocity $e^{\mu-\lambda}(\tilde u-u)$. At $\tilde r=r(t)$ we have $\tilde q=e^{\lambda_*}\tilde N\sinh\tilde\theta$, $\tilde\varepsilon=e^{-\lambda_*}\tilde N\cosh\tilde\theta$, so $a\tilde q-b\tilde\varepsilon=\tilde N\sinh(\tilde\theta-\theta)$. By (3.5), (3.6) and antisymmetry, the exchange among the particles in $\{\tilde r>r(t)\}$ does not change $\mathcal E$ and changes $\mathcal Q$ only through $S$. Therefore, using $4\pi^2e^{\mu-\lambda}d\tilde q\,d\tilde L=4\pi r^2e^{\mu}d\tilde v$ on the sphere $\tilde r=r(t)$,
$$\dot G=\mathcal Y+\dot a\,\mathcal Q-\dot b\,\mathcal E+a\iint_{\tilde r>r(t)}\tilde S\tilde f\,d\tilde z. \tag{4.7}$$
(The differentiation is justified because $f$ is $C^1$ with compact support and satisfies $\partial_tf+\partial_r(\partial_qHf)-\partial_q(\partial_rHf)=0$.)

*Bounds.* By (4.1), for $\tilde r\ge r_b$: $|\tilde q|\le e^\lambda\langle\tilde v\rangle=e^{2\lambda}\tilde\varepsilon\le6\tilde\varepsilon$ and, as $\tilde L/\tilde r^2\le\langle\tilde v\rangle^2$, $|\tilde S|\le C\langle\tilde v\rangle\le C\tilde\varepsilon$. By (3.3) $\iint\tilde\varepsilon\tilde f\,d\tilde z\le\eta$. So $|\mathcal Q|,\mathcal E,\iint|\tilde S|\tilde f\,d\tilde z\le C\eta$ and $|G|\le C_\Theta\eta$. Next, along the trajectory
$$\dot\lambda_*=\dot\lambda+\lambda'\dot r=-4\pi re^{\lambda+\mu}(j-u\rho)-e^{\mu+\lambda}\frac{um}{r^2},\qquad |j-u\rho|=\Big|\int\tilde f\langle\tilde v\rangle(\tilde u-u)d\tilde v\Big|\le\mathcal X ,$$
so $|\dot\lambda_*|\le C(1+\mathcal X)$, and by (4.5) $|\dot\theta|\le C(1+\mathcal X)$. Hence $|\dot a|+|\dot b|\le C_\Theta(1+\mathcal X)$, and (4.7) gives
$$\mathcal Y\le\dot G+C_\Theta\eta(1+\mathcal X).$$
Integrate over $I$: $\int_I\mathcal Y\,dt\le C_\Theta\eta(1+T)+C_\Theta\eta\int_I\mathcal X\,dt$. With (4.6): $\int_I\mathcal X\,dt\le C_\Theta(1+T)\eta+C_\Theta\eta\int_I\mathcal X\,dt$. The integral on the right is finite, so for $C_\Theta\eta\le\frac12$ the claim follows. $\square$

### 4.4 Transit from the barrier to $r=\frac52M$

**Lemma 4.4.** There are $\eta_3>0$, $T_1<\infty$ such that, if $\eta,|M'-M|\le\eta_3$, every good particle that reaches $r=a_L$, at time $t_0$, reaches $r=r_b$ at some time $t_b\le t_0+T_1$, and
$$\varepsilon(t)\ \ge\ E^0+\tfrac58g\qquad\text{for all }t\in[t_0,t_b]. \tag{4.8}$$

*Proof.* By Lemma 4.1, $w<0$ and $r$ decreases after $t_0$; let $t_b\le\infty$ be the time when $r=r_b$. On $[t_0,t_b)$ we have $r_b\le r\le a_L\le6M$, $\theta<0$, and by (4.5), (4.2)
$$\theta(t)\le\theta(t')-2c_2(t-t')+C\int_{t'}^t\mathcal X\,ds\qquad(t_0\le t'\le t<t_b). \tag{4.9}$$
Take $\Theta:=4$ and $T:=(\Theta+1)/c_2$ (we may assume $c_2\le1$), and let $\eta$ be so small that Lemma 4.3 applies with $(\Theta,T)$ and that $C\cdot C(\Theta,T)\eta\le\frac12$ in (4.9).

*Phase 1.* Suppose $\theta(t_0)\ge-\Theta$ and let $[t_0,t_1]$ be the largest interval in $[t_0,t_b]$ on which $\theta\ge-\Theta$. If its length exceeded $T$, then (4.9) and Lemma 4.3 on $[t_0,t_0+T]$ would give $\theta(t_0+T)\le0-2(\Theta+1)+\frac12<-\Theta$, a contradiction. So $t_1-t_0\le T$ and $\int_{t_0}^{t_1}\mathcal X\le C\eta$. In (3.5), $|1-u\tilde u|\le2$ and $\langle v\rangle\le N\cosh\Theta\le C$, so $|\dot\varepsilon|\le C\mathcal X$ and
$$|\varepsilon(t)-\varepsilon(t_0)|\le C\eta\quad\text{on }[t_0,t_1].$$
At $t_0$, by $m\le M'+\eta$ and (1.6), $\varepsilon(t_0)\ge\sqrt{1-\frac{2m}{a_L}}\sqrt{1+\frac L{a_L^2}}\ge\Psi_L(a_L)-C(\eta+|M'-M|)\ge E^0+\frac34g-C(\eta+|M'-M|)$. So (4.8) holds on $[t_0,t_1]$ for small $\eta_3$. Either $t_1=t_b$, and we are done, or $\theta(t_1)=-\Theta$.

*Phase 2.* Let $\theta(t_1)\le-\Theta$ at some $t_1\in[t_0,t_b)$ (the end of phase 1, or $t_1=t_0$ if $\theta(t_0)<-\Theta$). Claim: $\theta\le-\Theta+1$ on $[t_1,t_b)$. If not, let $t_2$ be the first time after $t_1$ with $\theta(t_2)=-\Theta+1$ and $t_1'\in[t_1,t_2)$ the last time before $t_2$ with $\theta=-\Theta$. On $[t_1',t_2]$, $|\theta|\le\Theta$. If $t_2-t_1'\le T$, (4.9) and Lemma 4.3 give $\theta(t_2)\le-\Theta+\frac12$, a contradiction. If $t_2-t_1'>T$, they give $\theta(t_1'+T)\le-\Theta-2(\Theta+1)+\frac12<-\Theta$, a contradiction. This proves the claim. So on $[t_1,t_b)$, by (4.1), $\dot r=e^{\mu-\lambda}\tanh\theta\le-\frac16\tanh3$, and $r_b$ is reached within the time $6(6M-r_b)/\tanh3$; and
$$\varepsilon\ge\sqrt{0.184}\,\cosh3\ge4>E^0+g . \qquad\square$$

---

## 5. Proof of Theorem A

*Energy of the shell.* On the support of $f^\delta$, $\varepsilon=e^{-\lambda_0}\langle v\rangle=E/\kappa(r)\le E^\delta/\kappa_b=E^0$. By (3.3) $M^\delta=\iint\varepsilon f^\delta dz\le E^0N^\delta$. All particles are good. So (1.8) holds for the shell with margin $\frac g4N^\delta$.

*Choice of constants.* $E^0+\frac g2<1$. Choose $R_*\geq 6M$ with $\big(1-\frac{2.04M}{R_*}\big)^{1/2}\ge E^0+\frac g2$. Let $\eta_0\le\min\{\eta_1,\eta_3,M/100\}$, to be decreased once more below.

*Partition.* Fix $t\ge0$. By the consequence of Lemma 4.1 and Lemma 4.4, each good particle is at time $t$ in exactly one of the following states.

1. **Lost:** $r(t)\le r_b$. It crossed $r_b$ inward, exactly once, with crossing energy $\varepsilon\ge E^0+\frac g2$ (Lemma 4.4), and contributes this energy to $\mathrm{In}_{r_b}(t)$.
2. **In transit:** $r_b<r(t)\le a_L$. Then $\varepsilon(t)\ge E^0+\frac g2$ (Lemma 4.4).
3. **Far:** $r(t)>R_*$. Then $\varepsilon(t)\ge\sqrt{1-2m/r}\ge E^0+\frac g2$.
4. **In the well:** $a_L<r(t)\le R_*$. Then $\varepsilon(t)\ge\sqrt{1-\frac{2(M'+\eta)}r}\sqrt{1+\frac L{r^2}}\ge\Psi_L(r)-C(\eta+|M'-M|)\ge e_{\min}-C(\eta+|M'-M|)$. The last step: on $[a_L,\infty)$ $\Psi_L\ge\min\{\Psi_L(a_L),\Psi_L(r_L)\}\geq e_{\min}$ by (1.6) and $\Psi_L(r_L)\ge\Psi_{L_0}(r_{L_0})$.

Let $N_{in}$ be the number of good particles in state 4. By (3.3) and Lemma 4.2 (with $R=r_b<3M'$)
$$M_{ADM}-M'=[m(t,r_b)-M']+\iint_{r>r_b}\varepsilon f\,dz\ \ge\ \mathrm{In}_{r_b}(t)+\iint_{r>r_b,\ good}\varepsilon f\,dz$$
$$\ge\big(E^0+\tfrac g2\big)(N_g-N_{in})+\big(e_{\min}-C(\eta+|M'-M|)\big)N_{in}. \tag{5.1}$$
Hence
$$N_{in}(t)\ \ge\ \frac{(E^0+\frac g2)N_g-(M_{ADM}-M')}{E^0+\frac g2-e_{\min}+C(\eta+|M'-M|)}\qquad\text{for all }t\ge0. \tag{5.2}$$
By (1.8) the numerator is at least $\frac g4N_g$. Decrease $\eta_0$ so that $2C\eta_0\le E^0+\frac g2-e_{\min}$ and $2C\eta_0\le e_{\min}-\frac12$ (recall $e_{\min}>\sqrt{8/9}$, the value at the innermost stable circular orbit $L=12M^2$). Then $N_{in}(t)\ge\theta_0N_g$, each of these particles has $\varepsilon\ge\frac12$, and the mass statement follows from (3.3), since $a_L>\frac{11}4M$.

*A fixed set of bound particles.* Let $A_n$ be the set of good particles that are in $I_*$ at time $t=n$ (state 4), $n\in\mathbb N$. All $A_n$ lie in a set of finite measure (number) and have measure at least $\theta_0N_g$, so $\limsup_nA_n=\bigcap_k\bigcup_{n\ge k}A_n$ has measure at least $\theta_0N_g$. A particle in this set is in $I_*$ at arbitrarily late times; so it is never lost, i.e. never enters $\{r\le r_b\}$. $\square$

---

## 6. Proof of Theorem B

### 6.1 Preliminaries on the shell

Let $\varphi_\delta(E,L)=\delta\Phi(1-E/E^\delta)(L-L_0)_+^l$, and let
$$h_0(r,q,L):=e^{\mu_0(r)}\sqrt{1+e^{-2\lambda_0(r)}q^2+L/r^2}$$
be the particle energy in the shell metric as a function of canonical coordinates, so $f_0=\varphi_\delta(h_0,L)$ for $r>s_{L_0}$. In this section all distribution functions are regarded as functions of $z=(r,q,L)$ with the fixed measure $dz=4\pi^2dr\,dq\,dL$.

**Lemma 6.1.** For $0<\delta\le\delta_2$, with constants independent of $\delta$: $c\,\delta\le M^\delta\le C\delta$, $\eta[f^\delta]\le C\delta$, $\frac12\le1-C\delta\le\kappa_b\le1$. On the support of $f_0$, $1-h_0/E^\delta\in[0,\alpha_*]$. For $L\in K$, $L>L_0$ and $r>a_L$:
$$f_0(z)=0\ \Longrightarrow\ h_0(z)\ge E^\delta. \tag{6.1}$$

*Proof.* $\rho^\delta=\delta G(r,y^\delta)$ on $r>s_{L_0}$ (GRS (2.13)) and $G$ is nondecreasing in $y$ (GRS (2.3)), so by (1.5) $M^\delta\le\delta\,4\pi\int_J r^2G(r,y^0(r))dr$. Then $|y^\delta-y^0|\le C\delta$ on $J$ from the integral form of GRS (2.11), and $M^\delta/\delta\to4\pi\int_J r^2G(r,y^0)dr>0$. $F(L)\le\delta\sup_{[0,\alpha_*]}\Phi\,(L-L_0)^l$ on $K$, which is integrable. $-\ln\kappa_b=\int4\pi re^{2\lambda_0}(\rho_0+p_0)dr\le CM^\delta$. For $r>s_{L_0}$, $L>L_0$, (b) in 1.2 gives $h_0/E^\delta\ge\Psi_{L_0}(r)/E^0\ge e_{\min}/E^0$. For (6.1): if $r>s_{L_0}$ then $f_0=0$ means $\Phi(1-h_0/E^\delta)=0$, and since $1-h_0/E^\delta\le\alpha_*$ and $\Phi>0$ on $(0,\alpha_*]$ this means $h_0\ge E^\delta$. If $a_L<r\le s_{L_0}$ then $f_0=0$ and $h_0\ge\frac{E^\delta}{E^0}\Psi_L(r)$; on $[a_L,s_L]$ $\Psi_L\ge\Psi_L(a_L)>E^0$ by (1.6), and on $[s_L,s_{L_0}]$, where $\Psi_L$ is decreasing, $\Psi_L(r)\ge\Psi_L(s_{L_0})\ge\Psi_{L_0}(s_{L_0})>E^0$. $\square$

### 6.2 The exact energy identity

Write the local energy as a function of canonical coordinates and of the mass,
$$e(r,q,L;m)=\sqrt x\,\sqrt{1+xq^2+L/r^2},\qquad x=1-\frac{2m}r ,$$
so $\varepsilon=e(r,q,L;m(t,r))$ and $h_0=\kappa(r)\,e(r,q,L;m_0(r))$. With $N^2=1+L/r^2$ (checks I6)
$$\partial_me=-\frac{N^2+2xq^2}{r\,e},\qquad \partial_m^2e=-\frac{N^4}{r^2e^3}, \tag{6.2}$$
$$|\partial_m\ln e|=\frac{N^2+2xq^2}{rx(N^2+xq^2)}\le\frac2{rx},\qquad |\partial_m^2e|\le\frac{e}{r^2x^2} . \tag{6.3}$$

**Lemma 6.2.** Let $\Delta(t,r)=m(t,r)-m_0(r)$ and $\Delta_\infty=M_{ADM}-M-M^\delta$. For all $t\ge0$ and $r_1\ge r_b$
$$\Delta_\infty-\kappa(r_1)\Delta(t,r_1)=\iint_{r>r_1}h_0\,(f-f_0)\,dz+\mathrm{Rem}(t;r_1), \tag{6.4}$$
$$\mathrm{Rem}(t;r_1)=\iint_{r>r_1}\kappa\Big[\Delta\,(f-f_0)\,\partial_me(m_0)+\tfrac12\Delta^2f\,\partial_m^2e(\xi)\Big]dz ,$$
with $\xi=\xi(z)$ between $m_0(r)$ and $m(t,r)$.

*Proof.* $m'=4\pi^2\iint e(m)f\,dq\,dL$ and $m_0'=4\pi^2\iint e(m_0)f_0\,dq\,dL$. By Taylor's formula
$$\Delta'=4\pi^2\iint\Big[e(m_0)(f-f_0)+\Delta\,\partial_me(m_0)f_0+\Delta\,\partial_me(m_0)(f-f_0)+\tfrac12\Delta^2\partial^2_me(\xi)f\Big]dq\,dL .$$
By (6.2) with $e=\sqrt x\langle v\rangle$, $xq^2=w^2$, $dq=e^{\lambda_0}dw$: $4\pi^2\iint\partial_me(m_0)f_0\,dq\,dL=-4\pi re^{2\lambda_0}(\rho_0+p_0)=-(\mu_0+\lambda_0)'=-\kappa'/\kappa$. So $(\kappa\Delta)'$ equals $\kappa$ times the sum of the first, third and fourth terms. Integrate from $r_1$ to $\infty$, where $\kappa\to1$, $\Delta\to\Delta_\infty$, and use $\kappa e(m_0)=h_0$. $\square$

**Remainder estimate.** Let
$$\mathcal N(t):=\iint_{r>r_b}h_0|f-f_0|\,dz,\qquad |\Delta|_\infty:=\sup_{r\ge r_b}|\Delta(t,r)| .$$
For $r\ge r_b$ and for all masses between $m_0$ and $m$ we have $x\ge0.18$ (small $\delta$, $\eta$). By (6.3), $\kappa|\partial_me(m_0)|\le Ch_0$ and $|\partial_m^2e(\xi)|\le Ce(m)$, so by (3.3)
$$|\mathrm{Rem}(t;r_1)|\le C\big(|\Delta|_\infty\mathcal N+|\Delta|^2_\infty\eta\big). \tag{6.5}$$
Since $\kappa\ge\frac12$, (6.4) gives $|\Delta|_\infty\le2|\Delta_\infty|+2\mathcal N+C|\Delta|_\infty(\mathcal N+|\Delta|_\infty\eta)$. As $\mathcal N\le C(\eta+M^\delta)$ and $|\Delta|_\infty\le|M'-M|+\eta+M^\delta$ are small, the last term is absorbed:
$$|\Delta|_\infty\le C(|\Delta_\infty|+\mathcal N),\qquad|\mathrm{Rem}(t;r_1)|\le C(|\Delta_\infty|+\mathcal N)^2. \tag{6.5'}$$

### 6.3 The Casimir function and the distance

For $L\in K$, $L>L_0$, let $E_m(L)=\min\{E^\delta,\min_{r\ge s_L}e^{\mu_0(r)}\sqrt{1+L/r^2}\}$ and $f_{\max}(L)=\varphi_\delta(E_m(L),L)$. As in Lemma 6.1, $1-E_m(L)/E^\delta\in[0,\alpha_*]$. By ($\Phi$4) $\varphi_\delta(\cdot,L)$ is a continuous strictly decreasing bijection from $[E_m(L),E^\delta]$ onto $[0,f_{\max}(L)]$, with Lipschitz constant at most
$$A(L):=\delta K_2\max\{1,(L-L_0)^l\},\qquad K_2:=\frac{2}{E^0}\,\mathrm{Lip}(\Phi|_{[0,\alpha_*]}).$$
Define $\mathcal C(\cdot,L)\in C^1([0,\infty))$ by $\mathcal C(0,L)=0$ and
$$\partial_f\mathcal C(f,L)=\begin{cases}-\big(\varphi_\delta(\cdot,L)\big)^{-1}(f),&0\le f\le f_{\max}(L),\\-E_m(L)+\dfrac{f-f_{\max}(L)}{A(L)},&f>f_{\max}(L).\end{cases}$$
Set $\mathcal C(\cdot,L)=0$ for $L\notin K$ (or $L=L_0$). Then $\partial_f\mathcal C(0,L)=-E^\delta$ and $\partial_f\mathcal C(b,L)-\partial_f\mathcal C(a,L)\ge(b-a)/A(L)$ for $b>a\ge0$, so
$$\mathcal C(b,L)\ge\mathcal C(a,L)+\partial_f\mathcal C(a,L)(b-a)+\frac{(b-a)^2}{2A(L)},\qquad \mathcal C(f,L)\ge-E^\delta f . \tag{6.6a}$$

Split $f(t)=f^g(t)+f^b(t)$ into good and foreign particles (disjoint supports, each transported by the flow). The **energy–Casimir distance** is
$$D(t):=\iint_{r>r_b}\Big[\mathcal C(f^g,L)-\mathcal C(f_0,L)+h_0\,(f-f_0)\Big]dz . \tag{6.6}$$

**Lemma 6.3 (coercivity).** For small $\delta$, $\eta$, $|M'-M|$ the integrand of (6.6) is, at every time and for almost every $z$ with $r>r_b$, at least
$$\frac{(f^g-f_0)^2}{2A(L)}\mathbf 1_{L\in K}+(h_0-E^\delta)_+f^g+h_0f^b\ \ge0,\qquad\text{and }h_0-E^\delta\ge\tfrac12\kappa_bg\ \text{ where } f^g>0,\ r\le a_L. \tag{6.7}$$
Moreover
$$\mathcal N(t)\le C\big(\sqrt{\delta D(t)}+D(t)\big). \tag{6.8}$$

*Proof.* If $L\notin K$ then $f_0=f^g=0$ and the integrand is $h_0f^b$. Let $L\in K$.

*$r>a_L$, $f_0>0$.* Then $r>s_{L_0}$, $h_0\in[E_m(L),E^\delta)$ and $\partial_f\mathcal C(f_0,L)=-h_0$. (6.6a) with $a=f_0$, $b=f^g$ gives the bound, as $f=f^g+f^b$.

*$r>a_L$, $f_0=0$.* Then $h_0\ge E^\delta$ by (6.1), and (6.6a) with $a=0$, $b=f^g$ gives $\mathcal C(f^g)+h_0f^g\ge(h_0-E^\delta)f^g+\frac{(f^g)^2}{2A}$.

*$r_b<r\le a_L$.* Here $f_0=0$. If $f^g(t,z)>0$, the particle at $z$ is in transit, and $\varepsilon(t)=e(z;m(t,r))\ge E^0+\frac58g$ by Lemma 4.4. By (6.3), $e(z;m_0)\ge e^{-C|\Delta|_\infty}e(z;m)\ge E^0+\frac12g$ for small $\delta,\eta,|M'-M|$. So $h_0=\kappa e(m_0)\ge\kappa_b(E^0+\frac12g)=E^\delta+\frac12\kappa_bg$. Conclude as before.

*(6.8).* Let $\gamma=g/4$, so $E^\delta+\gamma\le E^0+\frac g4\leq 1-\frac34 g$. Where $h_0\ge E^\delta+\gamma$ and $L\in K$, $f_0=0$ and $h_0f^g\le(1+\frac{1}\gamma)(h_0-E^\delta)f^g$. Where $r\le a_L$ and $f^g>0$, the same holds with $\gamma$ replaced by $\frac12\kappa_bg$. The remaining set $\mathcal S=\{L\in K,\ r>a_L,\ h_0<E^\delta+\gamma\}$ is bounded uniformly in $\delta$: $e^{\mu_0(r)}<1-\frac34g$ bounds $r$, and then $q$ is bounded. As $l>-1$, $\iint_{\mathcal S}A(L)\,dz\le C\delta$. By the Cauchy–Schwarz inequality
$$\iint_{\mathcal S}h_0|f^g-f_0|\,dz\le C\Big(\iint_{\mathcal S}A\,dz\Big)^{1/2}\Big(\iint\frac{(f^g-f_0)^2}{A}dz\Big)^{1/2}\le C\sqrt{\delta D}.$$
Finally $\iint_{r>r_b}h_0f^b\,dz\le D$. $\square$

### 6.4 The main inequality

**Lemma 6.4.** Let $\omega$ be the total local energy that leaves $\{r<r_b\}$ outward during $[0,\infty)$; $\omega\le\mathring m(r_b)-M'$ by Lemma 4.2. For all $t\ge0$
$$D(t)+\tfrac12\kappa_bg\,N_{lost}(t)\ \le\ D(0)+\kappa_b\omega+\mathrm{Rem}(0;r_b)-\mathrm{Rem}(t;r_b). \tag{6.9}$$

*Proof.* The integral of $\mathcal C(f^g,L)$ over the whole phase space is conserved, and at $t=0$ all good particles are in $r>a_L>r_b$. By (6.6a)
$$\iint_{r>r_b}\mathcal C(f^g(t),L)dz-\iint_{r>r_b}\mathcal C(\mathring f^g,L)dz=-\iint_{r\le r_b}\mathcal C(f^g(t),L)dz\le E^\delta N_{lost}(t):$$
*each lost particle releases at most $E^\delta$.* Subtract (6.4) at time $0$ from (6.4) at time $t$, $r_1=r_b$; $\Delta_\infty$ cancels:
$$\iint_{r>r_b}h_0(f(t)-\mathring f)\,dz=-\kappa_b\big[m(t,r_b)-\mathring m(r_b)\big]+\mathrm{Rem}(0;r_b)-\mathrm{Rem}(t;r_b).$$
By (3.7), $m(t,r_b)-\mathring m(r_b)\ge\mathrm{In}_{r_b}(t)-\omega\ge(E^0+\frac g2)N_{lost}(t)-\omega$, since every lost good particle has crossed $r_b$ with energy at least $E^0+\frac g2$ (Lemma 4.4): *each lost particle costs at least $\kappa_b(E^0+\frac g2)=E^\delta+\frac12\kappa_bg$.* Add the two. $\square$

So the flux of matter into the black hole enters the energy–Casimir balance with a sign that only helps: every particle that falls in *lowers* the distance of the remaining matter from the shell by at least $\frac12\kappa_bg$. This is the point where the barrier is used, and it is what fails if one only looks at conserved quantities (Section 3.4).

### 6.5 Conclusion

By (6.5') and (6.8), $|\mathrm{Rem}(t;r_b)|\le C_3\big(\Delta_\infty^2+\delta D(t)+D(t)^2\big)$ for all $t\ge0$.

*Rough bound.* By (6.5), $|\mathrm{Rem}(t;r_b)|\le C(|M'-M|+\eta+\delta)$ for all $t$, so (6.9) gives $D(t)\le D(0)+C(|M'-M|+\eta+\delta)$. For $\delta_B$ and $c_0$ small, $C_3\delta+C_3D(t)\le\frac12$ for all $t\ge0$. (No continuity argument is needed.)

*Final bound.* Then $|\mathrm{Rem}(t;r_b)|\le C_3\Delta_\infty^2+\frac12D(t)$, also at $t=0$, and (6.9) yields
$$\tfrac12D(t)+\tfrac12\kappa_bg\,N_{lost}(t)\le\tfrac32D(0)+\omega+2C_3\Delta_\infty^2\le C\,\mathfrak d .$$
This is part 1. Part 2 is (6.8). Part 3 is (6.5'). Part 4: the mass in $J$ is $m(t,R^0_{\max})-m(t,R^0_{\min})=M^\delta+\Delta(t,R^0_{\max})-\Delta(t,R^0_{\min})$. $\square$

### 6.6 Proof of Corollary 1.3

Let $|M'-M|\le\epsilon$, $\sup|\mathring f-f_0|\le\epsilon\le\delta$, where here $\mathring f,f_0$ are compared at equal $(r,w,L)$, with supports in $\{r\le R,|w|\le W,L\le\Lambda\}$. $C$ may now depend on $R,W,\Lambda$.

* $\mathring m(r)-M'=4\pi^2\iiint\langle v\rangle\mathring f\,dr\,dw\,dL$ over radii below $r$, and $f_0=0$ for $r\le r_b$. So $\mathring m(r_b)-M'\le C\epsilon$, $|\Delta_\infty|\le C\epsilon$, $\sup_{r\ge r_b}|\mathring m-m_0|\le C\epsilon$, hence $|\mathring\lambda-\lambda_0|\le C\epsilon$ on $r\ge r_b$. Also $\eta[\mathring f]\le C(\delta+\epsilon)$.
* *$L^1$ distance in canonical coordinates.* At equal $(r,q,L)$ the difference is $\mathring f(r,e^{-\mathring\lambda}q,L)-f_0(r,e^{-\lambda_0}q,L)$. The first part, $\mathring f-f_0$ at $w=e^{-\mathring\lambda}q$, is at most $\epsilon$. For fixed $(r,L)$ $f_0$ is an even function of $w$, nonincreasing in $|w|$, so $\int|f_0(r,e^{-\mathring\lambda}q,L)-f_0(r,e^{-\lambda_0}q,L)|dq\le C|\mathring\lambda-\lambda_0|\sup_wf_0(r,\cdot,L)\le C\epsilon\,\delta(L-L_0)_+^l$. Thus $\iint_{r>r_b}h_0|\mathring f-f_0|dz\le C\epsilon$.
* *$D(0)\le C\epsilon$.* Let $L\in K$, $r>a_L$. The integrand of (6.6) is $\int_{f_0}^{\mathring f^g}(\partial_f\mathcal C(s,L)+h_0)ds+h_0f^b$. For $s$ between $f_0$ and $\mathring f^g$, $|\partial_f\mathcal C(s,L)|\le1+(s-f_{\max}(L))_+/A(L)\le1+C\epsilon'/\delta$ with $\epsilon'=(\mathring f-f_{\max}(L))_+$. At a point with canonical coordinates $z$, $\mathring f(z)\le f_0(r,e^{-\mathring\lambda}q,L)+\epsilon$, and $f_0\le f_{\max}(L)$ everywhere. So $\epsilon'\le\epsilon\le\delta$ and the integrand is at most $C|\mathring f-f_0|$. For other $z$ it is $\mathcal C(\mathring f^g)+h_0\mathring f$ with $\mathring f^g=0$. Hence $D(0)\le C\epsilon$.

So $\mathfrak d\le C\epsilon$ for $\epsilon\le\delta$. With $\epsilon=c_1'\delta$: $|\Delta_\infty|+\sqrt{\delta\mathfrak d}+\mathfrak d\le C(c_1'+\sqrt{c_1'})\delta$, which is at most a small multiple of $M^\delta\ge c\delta$ if $c_1'$ is small. Theorem B, part 4, gives the mass bound $\frac12M^\delta$. For fixed $\delta$ and $\epsilon\to0$, $\mathfrak d\to0$. $\square$

*Remark (regularity of the background).* Theorems A and B need $\mathring f\in C^1_c$ only for existence of the solution; the shell itself need not be $C^1$. If $l\le0$ or $\Phi$ is not $C^1$, sup-norm closeness of $C^1$ data to $f^\delta$ may be impossible, but data with arbitrarily small $\mathfrak d$ exist (mollify $f^\delta$), and Theorems A and B apply to all data with small $\mathfrak d$.

---

## 7. Initial data on other slices, in particular through the horizon

Theorems A and B are stated for data on a slice $t=0$ of the Schwarzschild gauge, as in GRS. Such a slice does not enter the black hole. This section shows that matter near, on and behind the horizon does not change the result.

### 7.1 What the proofs use from $\{r<r_b\}$

Sections 4.3, 4.4, 5 and 6 use the solution only on $\{t\ge0,\ r\ge r_b\}$, together with:

* (N1) a lower bound $m(t,r)\ge M_-$ on $\{t\ge0,\ r\ge r_b\}$ with $|M_--M|$ small;
* (N2) a small bound $\omega$ for the total local energy that comes out of $\{r<r_b\}$ through $r=r_b$ during $[0,\infty)$;
* (N3) $f(t,r,w,L)\le F(L)$ on $\{t\geq 0, r\ge r_b\}$ with $M\int(1+L/M^2)F\,dL$ small.

Let $M_b:=m(0,r_b)$. By (3.7), $m(t,r_b)\ge M_b-\omega+\mathrm{In}_{r_b}(t)$. So (N1) holds with $M_-=M_b-\omega$, and all statements and proofs of Sections 4.3–6 remain valid word for word with
$$M'\ \text{ replaced by }\ M_-=M_b-\omega,\qquad \mathring m(r_b)-M'\ \text{ replaced by }\ \omega,\qquad \eta:=\max\{M_{ADM}-M_-,\ M\!\int(1+L/M^2)F\,dL\}, \tag{7.1}$$
if "lost" means "has crossed $r_b$ inward before time $t$" and a particle that comes out of $\{r<r_b\}$ is counted as foreign from then on (its energy is part of $\omega$).

### 7.2 The one-way membrane without coordinates

Let $(\mathcal M,g,f)$ be a smooth spherically symmetric solution of EV, $\mathcal Q^+$ the quotient of the future of the initial slice, with metric $-\Omega^2du\,dv$, area radius $r$, Hawking mass $m$, $1-\frac{2m}r=-4\Omega^{-2}\partial_ur\,\partial_vr$. We use the assumptions and notation of Dafermos (gr-qc/0403032, "D" below): $\mathcal Q^+$ is the future development of a spacelike curve $S$ with an asymptotically flat end and either a regular centre $\Gamma$ (assumption $A'$ of D) or an ingoing null inner boundary $\Gamma$ (assumption $\tilde A'$ of D, which covers data with two ends); $\partial_ur<0$ on $S$ (no antitrapped spheres). Then $\partial_ur<0$ everywhere, and in the regular region $\mathcal R=\{\partial_vr>0\}$ one has $\partial_vm\ge0\ge\partial_um$; if $(u,v)\in\mathcal R$ then $(u,v')\in\mathcal R$ for $v'\le v$ (D, Proposition 1).

**Lemma 7.1.** Let $q\in\mathcal R$ with $r(q)\le r_b$, and suppose $m\ge m_*$ on $(S\cup\Gamma)\cap J^-(q)\cap\mathcal R$ with $r_b\le3m_*$.
(a) If a particle is at some time at a point of $J^-(q)$ with $r\le r_b$ and $\dot r\le0$, then $\dot r<0$ at all later times inside $J^-(q)$. Here the dot is the derivative with respect to proper time.
(b) A particle that passes $q$ with $\dot r>0$ was in $\mathcal R\cap\{r<r(q)\}$ with $\dot r>0$ at all earlier times back to $S\cup\Gamma$.

*Proof.* In spherical symmetry the Einstein equations give, on the quotient, $\nabla_a\nabla_br=\frac m{r^2}g_{ab}-4\pi r(T_{ab}-g_{ab}T^c{}_c)$, and geodesics satisfy $p^b\nabla_bp^a=\frac L{r^3}\nabla^ar$, $g_{ab}p^ap^b=-(1+\frac L{r^2})=:-N^2$. (In null coordinates the first identity is equivalent to the equations for $\partial_u\partial_vr$, $\partial_u(\Omega^{-2}\partial_ur)$, $\partial_v(\Omega^{-2}\partial_vr)$ in gr-qc/0411075, Section 5; check I9.) Hence
$$\ddot r=-\frac m{r^2}+\frac L{r^4}(r-3m)-4\pi r\big(T(p,p)+N^2T^c{}_c\big). \tag{7.2}$$
At a point of $\mathcal R$ with $\dot r=0$, $p=Ne_0$ with $e_0$ a unit timelike vector tangent to $\{r=const\}$; with $e_1$ the unit vector along $\nabla r$, $T(p,p)+N^2T^c{}_c=N^2T(e_1,e_1)\ge0$. So $\ddot r<0$ there if $r\le3m$, $m>0$. For $(u,v)\in\mathcal R\cap J^-(q)$, integrating $\partial_vm\ge0$ along the outgoing ray, which stays in $\mathcal R$ down to $S\cup\Gamma$, gives $m\ge m_*$, so $r\le r_b\le3m$ holds at all points of $\mathcal R\cap J^-(q)$ with $r\le r_b$. Outside $\mathcal R$, $\dot r=p^u\partial_ur+p^v\partial_vr<0$ because $p^u>0$, $p^v\geq 0$ and $\partial_vr\le0$. So $\dot r$ cannot change from $\leq 0$ to positive values. This is (a). For (b), (a) shows $\dot r>0$ at all earlier times (as $r$ then was smaller than $r(q)$), and hence the particle was in $\mathcal R$. $\square$

**Lemma 7.2.** Let $\gamma\subset\mathcal R$ be a connected part of the timelike curve $\{r=r_b\}$ starting at $S$, and let the assumption of Lemma 7.1 hold for all $q\in\gamma$. Then the local energy carried outward through $\gamma$ is at most
$$\omega_0:=\text{the local energy of the particles with }\dot r>0\text{ that start on }(S\cup\Gamma)\cap\mathcal R\cap\{r<r_b\}\cap J^-(\gamma). $$

*Proof.* The local energy is $\varepsilon=-g(p,\mathcal K)$ with the Kodama vector $\mathcal K$ (in polar coordinates $\mathcal K=e^{-\mu-\lambda}\partial_t$); it is positive in $\mathcal R$. Near each point of $\mathcal R$ there are polar-areal coordinates, unique up to $t\to\tau(t)$, and (3.5) is invariant under this change. By Lemma 7.1(b), at each point of $\mathcal R\cap\{r<r_b\}\cap J^-(\gamma)$ the particles with $\dot r>0$ are exactly those that started with $\dot r>0$ on $S\cup\Gamma$ and have had $\dot r>0$ since then. Sum $d\varepsilon$ along all these particles, up to the time when they cross $\gamma$, or stop having $\dot r>0$, or leave $J^-(q)$ for a given $q\in\gamma$ ($J^-(q)\cap J^+(S\cup\Gamma)$ is compact). At each spacetime point the exchange among them cancels, and the exchange with particles with $\dot r\le0$ is $\le0$ by (3.5), as in Lemma 4.2. $\square$

### 7.3 Data that cross the horizon

**Theorem C.** Let smooth spherically symmetric data for EV be given on $S$ as in 7.2, with $f$ compactly supported, such that

* $\mathcal Q^+$ contains a trapped or marginally trapped sphere;
* the part of $S$ with $r\ge r_b$ (outside the sphere $r=r_b$ closest to infinity) is a slice $t=0$ of a polar-areal chart; let $M_b$ be the Hawking mass at $r=r_b$ and $\mathring f$ the data on $r\ge r_b$;
* $m\ge m_*:=\frac{99}{100}M$ on the part of $(S\cup\Gamma)\cap\mathcal R\cap\{r<r_b\}$ from which $\{r=r_b\}$ can be reached by future causal curves; $M_{ADM}\leq 1.02 M$.

Let $\omega_0$ be as in Lemma 7.2 and use (7.1) with $\omega=\omega_0$, $F(L)=\sup f(\cdot,L)$ over all data. Then the development contains $\{r\ge r_b\}$ for all $t\ge0$, where $t$ is the polar time normalised at infinity, and Theorems A and B hold on this region with the replacements (7.1).

*Proof.* The extension principle $\Sigma T'$ of D holds for EV by Dafermos–Rendall (gr-qc/0411075, Theorem 1). $\mathcal I^+\ne\emptyset$ since the matter has compact support. So by D (Theorem 1, its proof, and Lemma 3 there; with the remark on $\tilde A'$ at the end of D) the event horizon $\mathcal H=\{u=\tilde U\}$ lies in $\mathcal Q^+$ and does not end before $i^+$, $r\le2M_f\le2M_{ADM}<r_b$ on $\mathcal H$, and $\{u<\tilde U\}\cap J^+(S\cup\Gamma)$ lies in $\mathcal R$, with $r\to\infty$ along every outgoing ray $u=const<\tilde U$. Since $\partial_ur<0<\partial_vr$ there, every ingoing ray that starts on $S\cap\{r>r_b\}$ meets $\{r=r_b\}$ exactly once before $\mathcal H$. So $\gamma_b=\{r=r_b\}\cap\{u<\tilde U\}$, starting at $S$, is a connected timelike curve on which $v$ takes all values up to its value $V$ at $\mathcal I^+$. Consider the integral curves of $\nabla r$ starting on $\gamma_b$ in the direction of increasing $r$. $S\cap\{r\ge r_b\}$ is one of them. They are spacelike, $u$ decreases and $v$ increases along them, they do not cross $S$ or $\gamma_b$, and at finite $r$ they stay away from $v=V$ because $r(u,v)\geq r(u_1,v)\to\infty$ as $v\to V$, for $u\le u_1<\tilde U$. So each of them reaches $r=\infty$, and together they cover $\{r\ge r_b\}\cap\{u<\tilde U\}\cap J^+(S)$. They are the slices $t=const$ of a polar-areal chart in which (1.1)–(1.3) hold for $r\ge r_b$, $0\le t<T_{\max}$, with $\mu\to0$ at infinity and $m(t,r_b)$ given by the Hawking mass. Suppose $T_{\max}<\infty$. Follow the ingoing null ray through a point $(t,r_b)$ of $\gamma_b$ backwards to $t=0$; since $|dr/dt|=e^{\mu-\lambda}\le1$ it starts at $r\le r_b+T_{\max}$. So $v$ is bounded on $\gamma_b$ by a value less than $V$, a contradiction. Hence $T_{\max}=\infty$. By Lemma 7.2 the outflow through $r=r_b$ is at most $\omega_0$. (N3) holds because $f$ is constant along characteristics. Now apply 7.1. $\square$

So a perturbation may put matter anywhere, also on and behind the horizon; only the (small) energy of the initially outgoing matter between the horizon and $r_b$ enters the estimates, through $\omega_0$.

*Remark (slices that are not polar for $r\ge r_b$, e.g. isotropic gauge with prescribed mean curvature as in arXiv:2609.13394).* If data are given on another asymptotically flat slice and are close to the data that the shell spacetime induces on it, then by the standard continuous dependence of solutions on the data in compact regions (not reproved here), and by Birkhoff's theorem outside the matter, the development contains a slice of the type required in Theorem C (or, if there is no matter near the horizon, a slice $t=0$ of 1.1) on which the data are as close to the shell as we like. The constants of the theorems then apply from that slice on.

---

## 8. Checks (computer algebra and numerics)

No step of the proofs depends on this section. All scripts are in `solution/code/`, run from that directory with `python3 <script>`; the outputs are in `solution/data/`. The example shell is $M=1$, $L_0=15$, $E^0=0.98$, $l=1$, $\Phi(\alpha)=\alpha_+$.

**Algebra** (`check_identities.py`, sympy, 22 symbolic checks, all pass). Hamiltonian form of (1.1) (I1), (3.5) (I2, I3), (3.6) with its smooth part $S$ (I7), (4.5) (I4), (3.2) (I5), (6.2), (6.3) and the source term in the proof of Lemma 6.2 (I6), (4.3) and the factorised form of $(\ln\Psi_L)'$ (I8), the identity $a\tilde q-b\tilde\varepsilon=\tilde N\sinh(\tilde\theta-\theta)$ and the flux measure in Lemma 4.3 (I10), and the covariant formulas behind (7.2) (I9).

**The constants for the example** (`check_constants.py`). $R^0_{\min}=4.9749$, $R^0_{\max}=41.895$, $s_{L_0}=4.1459$, $r_{L_0}=10.854$, $\Psi_{L_0}(s_{L_0})=0.984525$, $e_{\min}=0.958957$, $g=0.004525$, $L_1=27.4805$. $c_1=0.25$ is admissible in (1.6), so $a_L\in[3.177,3.896]$. The bracket in (4.2) is at least $0.0078$. $R_*=58.0$, $\theta_0=0.0243$. For small $\eta$ the bound (5.2) guarantees that $37\%$ ($\delta=10^{-5}$) to $43\%$ ($\delta=10^{-3}$) of the particles of the unperturbed shell stay in the well; $\theta_0$ is this bound weakened by the allowance (1.8). The mean local energy of the shell is $0.9736,0.9734,0.9723$ for $\delta=10^{-5},10^{-4},10^{-3}$, below $E^0$ as shown in Section 5.

**The energy identity and coercivity** (`check_energy_identity.py`). (6.4) holds to $2\cdot10^{-11}$ for three perturbed states, one of them with $M'\ne M$. The integrand bound (6.7) holds in all cases. The quadratic part of $D+\mathrm{Rem}$ agrees with the second variation of the energy–Casimir functional in arXiv:2305.02098, eq. (5.3), to 14 digits; its negative (gravitational) part is $0.34\%$ of the positive part at $\delta=10^{-4}$ and $4.4\%$ at $\delta=10^{-3}$.

**The energy budget** (`check_budget.py`, $\delta=10^{-4}$). An explicit state with all matter in $2.02<r<2.5$, $\min(1-2m/r)=0.0099$, and with the ADM mass ($1.00334821$), the particle number and $\iint f^2dz$ of the shell (the latter two up to the quadrature error of $0.1$–$0.2\%$). This confirms Section 3.4: conserved quantities alone do not exclude total infall.

**The transit lemma** (`check_exchange.py`, 400 particles released at $a_L$ and followed to $r_b$ in the field of the shell plus a beam of foreign matter from close to the black hole or from outside, or both, each beam with energy up to 30% of the shell). No particle turned around; transit times were between $2.5$ and $21.3$; $\int\mathcal X\,dt\le0.003\,\eta$ and $|\varepsilon(t)-\varepsilon(t_0)|\le0.85\,\eta$; the smallest $\varepsilon$ in transit was $0.98575$, above $E^0+\frac58g=0.98283$.

**Evolution of the full nonlinear system** (`evolve.py`, `run_tests.py CASE 3000`). A particle code based on the Hamiltonian form of Section 3.2, $1.3$–$1.4\cdot10^4$ macro-particles, $0\le t\le3000M$ (3 to 9 radial periods; the periods in the shell range from $341M$ to $889M$, `check_period.py`), $\delta=10^{-4}$ except in the last line. $N_{lost}$, $N_{in}$ as in Section 5 and Theorem B, $m_J$ the mass in $J$.

| case | perturbation | $N_{lost}/N_g$ | $\min\varepsilon$ at $r_b$ | $\min_tN_{in}/N_g$ | $\min_t m_J/M^\delta$ | $D(0)\to D(3000)$ |
|---|---|---|---|---|---|---|
| rest | none | 0 | – | 1.000 | 1.000 | $0\to5\cdot10^{-13}$ |
| deform | $f$ deformed by up to 50%, $M'=1.001$ | 0 | – | 1.000 | 1.006 | $2.56\to2.56\cdot10^{-7}$ |
| kick | $q\to q-0.08$ | 0.0002 | 0.98698 | 0.960 | 0.843 | $8.82\to8.55\cdot10^{-6}$ |
| bigkick | $q\to q-0.25e^{-((r-15)/12)^2}$ | 0.0254 | 0.98698 | 0.454 | 0.320 | $5.50\to1.76\cdot10^{-5}$ |
| beam | fast matter coming out of $2.31<r<2.49$, energy $0.3M^\delta$ | 0 | – | 1.000 | 1.000 | $0\to5\cdot10^{-11}$ |
| infall | matter with $L<11$ falling through the shell, energy $0.3M^\delta$; $q\to q-0.03$ | 0 | – | 1.000 | 0.992 | $1.01\cdot10^{-3}\to1.2\cdot10^{-6}$ |
| heavy | as bigkick, $\delta=10^{-3}$ | 0.0299 | 0.98643 | 0.435 | 0.289 | $5.08\to1.75\cdot10^{-4}$ |

In all runs: no particle came out of $\{r<r_b\}$ after it had crossed $r_b$ inward (Lemma 4.1); every lost good particle crossed $r_b$ with $\varepsilon$ above the threshold $E^0+\frac g2=0.98226$ of Section 5, and above $E^0+\frac58g=0.98283$ (Lemma 4.4); the outflow through $r_b$ was at most the initial energy of the outgoing matter inside (Lemma 4.2; beam: $9.976\cdot10^{-4}\le9.998\cdot10^{-4}$); (4.4) holds; and (6.9) holds up to the discretisation error, which is measured by the residual of (6.4) ($\le2\cdot10^{-6}$, except $1.1\cdot10^{-4}$ in the beam run at $t=0$, when the beam is within one kernel width of $r_b$). The ADM mass drifted by at most $2\cdot10^{-8}$. The two strong kicks move the state far outside the range of the theorems; they were included because weak kicks cause no losses at all.

---

## 9. Relation to the sources, and novelty

* **arXiv:2204.10620** (GRS) constructs the shells and proves *linear* stability for small $\delta$ (Theorems 1.2, 7.1). After Theorem 1.2 the authors say that this "suggests" that solutions which start close to Schwarzschild but do not converge to a new vacuum Schwarzschild spacetime are not pathological. Theorems A and B prove this at the nonlinear level in spherical symmetry. Neither the Birman–Schwinger principle nor linear stability is used here; for small shells coercivity follows directly from convexity, because the negative gravitational part of the second variation is $O(\delta)$ relative to the positive part. (Numerically: 0.3% at $\delta=10^{-4}$, 4% at $\delta=10^{-3}$ for the example in Section 8, with my quadratic form equal to formula (5.3) of arXiv:2305.02098 to 14 digits.)
* **arXiv:2609.13394** proves nonlinear phase mixing near Schwarzschild for matter on bounded geodesics up to $T_f=\epsilon^{-1}(\log1/\epsilon)^{-2}$ (Theorem 1.4 there), in an isotropic gauge with prescribed mean curvature. It gives detailed information on the density up to $T_f$ and none after $T_f$. The present result holds for all times, but says nothing about mixing or convergence.
* **arXiv:2305.02098** (review), Section 9: "nonlinear stability for (EV) is open, and we believe that new types of (conserved) functionals, [...] or/and new types of barrier conditions which are respected by time-dependent solutions are needed." Lemmas 4.1 and 4.4 are such a barrier condition: in the presence of a black hole the set $\{r\le a_L,\ w\le0\}$ is invariant under the nonlinear flow, and leaving the well costs a fixed amount of local energy.
* **arXiv:2411.05124** proves decay for *test* Vlasov fields on Schwarzschild supported on the closure of the set of orbits that fall in or escape. It excludes bound orbits, and so does not concern the shell.
* **arXiv:2612.26846** studies regular stars (binding energy and radial stability). It cites the linear result of GRS for shells and describes 2609.13394 as "a nonlinear estimate on a time interval whose length depends on the size of the initial data". It contains no nonlinear statement about shells around black holes.
* **arXiv:2612.29428** (Andréasson, Martinson, 17 December 2026, after the literature date of the task sheet) shows that small isotropic static solutions with a regular centre are minimisers of the particle number–Casimir functional. It says that for the Einstein–Vlasov system "*non-linear* stability, or even non-linear instability, remains open", and that the minimising property does not give stability there "due to the obstacle formulation required". It has no black hole.
* **Physics Commons.** #2442 (PC-2442): nonlinear stability of regular isotropic stars at small central redshift, by an energy–Casimir argument. The common element is the energy–Casimir functional. New here are the black hole, the flux term, and the barrier. (#2442 has no horizon. Its nonlinear closure needs a time-uniform bound on the momentum support, obtained by a continuity argument from the smallness of the redshift. Here no momentum bound is needed, since the remainder in (6.4) is controlled by the energy itself.) #11133 (PC-7996): an isolated positive eigenvalue for small shells; linear, not needed here. #7230, #2362, #8911: instability and counterexample results. Their mechanisms need, respectively, two wells of a regular isotropic state, an exponentially growing linear mode, and the binding-energy conjecture; small shells have a single well and no growing mode, and Theorem B excludes instability for them. #2777, #2829, #4226, #2441: static or stationary constructions without dynamics. I read the proof of #2442 in its repository and the issue texts of the others.
* **Vlasov–Poisson analogue (arXiv:0803.1775, Schulze; cited by GRS).** Theorem 6.1 there gives nonlinear stability, by an energy–Casimir argument, for static shells of the Vlasov–Poisson system with a fixed central point mass, for spherically symmetric perturbations with $L\ge L_0$. In that problem the centrifugal barrier is infinitely high and the matter stays outside a fixed ball around the centre for all time. In the relativistic problem the barrier has finite height, matter can be lost, and the energy–Casimir functional is not bounded below by the shell value once matter is near the horizon (Section 3.4). The control of the losses (Section 4) is what is new here.

* **Tools.** Replacing matter terms along a characteristic by integrals over the region outside it is an idea of Andréasson (arXiv:1006.2248, Section 4: Green's formula and a curl identity, used to bound the momentum support; also used in #2442). Lemma 4.3 uses a different combination, $a\mathcal Q-b\mathcal E$. Its flux through the moving sphere is sign-definite, so it bounds the absolute exchange, for partners of arbitrarily large momentum and with a factor $\eta$.

**Novelty search.** On 2026-12-31 (14:35–14:41 UTC and again from 15:23 UTC, see `log.md`) I checked the citing papers of 2204.10620 and 2609.13394 in INSPIRE and Semantic Scholar and ran arXiv searches on Einstein–Vlasov stability, Vlasov matter around black holes, energy–Casimir methods and collisionless shells. I found no paper that answers the question. (The task sheet mentions two Zenodo records among the citing works listed by OpenAlex. I did not open them, and list them only as unverified.)

---

## 10. What is proved, what is not

**Proved** (with the citations named at the top): Theorems A, B, C and Corollary 1.3.

**Not proved / limits.**

1. The shells must be small: $\delta\le\delta_A$ (Theorem A), $\delta\le\delta_B$ (Theorem B). The constants are explicit in principle but were not computed; those that come out of Lemma 4.3 are very small. The numerical runs suggest that the statements hold for much larger shells and perturbations; this is not proved.
2. Spherical symmetry is used throughout. Nothing is claimed without it.
3. No statement is made on convergence to a stationary state, on phase mixing, or on the final black hole mass, beyond the bounds stated.
4. Theorems A and B use $C^1_c$ data in the Schwarzschild gauge. Theorem C treats slices through the horizon that are polar for $r\ge r_b$; for other slices I use standard continuous dependence on compact regions without proof (remark at the end of Section 7).
5. Global existence relies on RRS (gr-qc/9306020), and the exterior structure in Theorem C on gr-qc/0411075 and gr-qc/0403032. I read the statements and the proofs of the parts used, but did not re-derive those papers.

---

## Appendix. The shell family in the notation of GRS (arXiv:2204.10620), with its equation numbers

* (2.1) with $E_0$ replaced by $E^\delta$: $\varphi(E,L)=\Phi\big(1-\frac E{E^\delta}\big)(L-L_0)^l_+$, $l>-\frac12$. Conditions: ($\Phi$1) $\Phi:\mathbb R\to[0,\infty[$, $\Phi\in L^\infty_{loc}$, $\Phi(\alpha)=0$ for $\alpha\le0$; ($\Phi$3) there is $\alpha_0>0$ with $\Phi>0$ on $]0,\alpha_0[$.
* (2.6) $f^\delta(x,v)=\delta\,\chi(r-r_0)\,\varphi(E,L)$, $\chi\in C^\infty$, $\chi(s)=0$ for $s\le0$, $\chi(s)=1$ for $s\ge\eta_0$. The static solution does not depend on $r_0$, $\eta_0$ as long as they are chosen as below.
* (2.7) $(\mu^\delta)'=\frac{1}{1-\frac2r(M+m^\delta)}\big(\frac{M+m^\delta}{r^2}+4\pi rp^\delta\big)$, $\mu^\delta(\infty)=0$; (2.8) $m^\delta(r)=4\pi\int_{2M}^rs^2\rho^\delta ds$; (2.9) $\mu^0=\frac12\ln(1-\frac{2M}r)$; (2.10) $\Psi^0_L=\sqrt{1-\frac{2M}r}\sqrt{1+\frac L{r^2}}$.
* Lemma 2.1: for $L>12M^2$, $\Psi_L^0$ has a strict maximum at $s_L^0$ and a strict minimum at $r_L^0>s^0_L>2M$; $\Psi_L^0(s_L^0)>1$ iff $L>16M^2$; for $E\in]\Psi_L^0(r_L^0),\min\{1,\Psi_L^0(s_L^0)\}[$ there are exactly three radii $r_0^0<s_L^0<r_-^0<r_L^0<r_+^0$ with $\Psi^0_L=E$, and $r_-^0>4M$.
* Parameters: $L_0>12M^2$; $E^0\in]\Psi^0_{L_0}(r^0_{L_0}),\min\{1,\Psi^0_{L_0}(s^0_{L_0})\}[$; $r_0:=s^0_{L_0}$; $\eta_0>0$ with $r_0+\eta_0<r_-^0(E^0,L_0)$.
* (2.11) for $y^\delta=\ln E^\delta-\mu^\delta$: $(y^\delta)'=-\frac{1}{1-\frac2r(M+m^\delta)}\big(\frac{M+m^\delta}{r^2}+4\pi rp^\delta\big)$, $y^\delta(4M)=y_0$; (2.12) $y_0=\ln(\sqrt2E^0)$; (2.13) $\rho^\delta=\delta\chi(r-r_0)G(r,y^\delta)$, $p^\delta=\delta\chi(r-r_0)H(r,y^\delta)$ with
 (2.3) $G(r,y)=2\pi c_l\,r^{2l}e^{3y}\int_0^{1-e^{-y}\sqrt{1+L_0/r^2}}\Phi(\alpha)(1-\alpha)^2\big(e^{2y}(1-\alpha)^2-1-\frac{L_0}{r^2}\big)^{l+\frac12}d\alpha$,
 (2.4) $H(r,y)=2\pi d_l\,r^{2l}e^{y}\int_0^{1-e^{-y}\sqrt{1+L_0/r^2}}\Phi(\alpha)\big(e^{2y}(1-\alpha)^2-1-\frac{L_0}{r^2}\big)^{l+\frac32}d\alpha$,
 $c_l=\int_0^1s^l(1-s)^{-1/2}ds$, $d_l=\int_0^1s^l(1-s)^{1/2}ds$, and $G=H=0$ if $e^{-y}\sqrt{1+L_0/r^2}\ge1$.
* (2.14) $y^0=\ln E^0-\mu^0$; Lemma 2.2: (2.15) $y^\delta\le y^0$; (2.16) $y^\delta=y^0$ on $]2M,R^0_{\min}]$; (2.17) $R^0_{\min}=r^0_-(E^0,L_0)>4M$, $R^0_{\max}=r^0_+(E^0,L_0)$; (2.18) $\rho^\delta=p^\delta=0$ outside $]R^0_{\min},R^0_{\max}[$; (2.19), (2.20) $y^\delta(\infty)=y^\delta(R^0_{\max})+\frac12\ln\big(1-\frac{2(M+M^\delta)}{R^0_{\max}}\big)$, $M^\delta=4\pi\int s^2\rho^\delta ds$.
* Proposition 2.3: $E^\delta=e^{y^\delta(\infty)}$, $\mu^\delta=\ln E^\delta-y^\delta$, $e^{-2\lambda^\delta}=1-\frac2r(M+m^\delta)$. (The arXiv text prints $\frac{8\pi}r$ instead of $\frac2r$ in $\lambda^\delta$; by (2.7), (2.8) the factor must be $\frac2r$.)
* Theorem 7.1: if $\Phi\in C^1(\mathbb R)$ there is $\delta_0>0$ such that $f^\delta$ is linearly stable for $0<\delta\le\delta_0$. (Standing condition (S3) of GRS Section 4.1: $\partial_E\varphi<0$ on the support.)
