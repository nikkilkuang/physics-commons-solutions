# Small collisionless shells around a Schwarzschild black hole persist for all time

**Problem.** PC-7995 (PC-007995), *Nonlinear persistence of collisionless shells outside Schwarzschild black holes*.
Spherically symmetric, asymptotically flat Einstein–Vlasov (EV) system, massive particles, units $G=c=1$, particle rest mass $1$.

**Answer.** The first alternative holds. For the shells $f^\delta$ of Günther–Rein–Straub (arXiv:2204.10620, "GRS" below) with small $\delta$, *every* sufficiently small spherically symmetric perturbation of matter and metric keeps a bound exterior matter component for all $t\ge 0$. The matter mass in a fixed radial interval away from the horizon stays above a positive constant for all $t\ge0$ (Theorem A and Corollary 1.2, with explicit constants). "Small" refers to the change of the black hole mass and to the $L^1$ norm of the change of $f$, weighted with the particle energy. Apart from the usual conditions on the data nothing is required: as in GRS, $f$ has compact support in $r>2M'$ and there is no trapped sphere there; and for fixed $L$, $f$ is bounded and Lipschitz continuous in $(r,w)$, with a bound and a Lipschitz constant that are integrable in $L$ (condition (1.3a)). This is weaker than the $C^1$ condition of GRS, and it includes the shells of their linearly stable family themselves, with all perturbations $f^\delta+h\ge0$, $h\in C^1_c$, also when the shells are not $C^1$ in $L$. Smooth data with matter near, on or behind the future horizon are treated in Theorem C; there the bounds hold from a finite time on. If the profile of the shell is Lipschitz and strictly increasing (condition ($\Phi$4), which includes the family for which GRS prove linear stability), there is more, again for small $\delta$: the shells are nonlinearly stable in the sense of Lyapunov in this norm, and the mass in the original shell interval stays above one half of the shell mass (Theorem B, Corollary 1.3). Hence no sequence of perturbations converging to a nonzero small shell can tend to vacuum Schwarzschild on bounded radial intervals. "Small $\delta$" means below a bound that depends only on the parameters of the family. It is explicit in Corollary 1.2 (for the example of Section 8 it allows shell masses up to $4\cdot10^{-5}M$), and it may be smaller than the bound $\delta_0$ of GRS for linear stability, which is not explicit (see Section 10).

**Idea in four sentences.** (1) Inside the centrifugal barrier a particle that moves inward can never turn around, so the barrier acts as a one-way membrane. (2) While a particle falls from the barrier to $r=\tfrac52M$, its local energy changes at most by the factor $e^{\pm12\eta/M}$ ($\eta$ = total mass of the exterior matter), however large the momenta are, because the energy exchange with other matter along a trajectory is a total time derivative up to small terms (Lemma 4.3); so the particle arrives with local energy at least $E^0+g/2$, where no particle of the shell has local energy above $E^0$, and $g>0$ is the distance from $E^0$ to the top of the barrier or to the escape energy $1$, whichever is smaller. (3) The shell has average local energy at most $E^0$, and total energy and particle number are conserved, so a fixed fraction of the particles cannot leave the well. (4) With the Casimir functionals as additional conserved quantities the same bookkeeping gives full nonlinear (Lyapunov) stability, because each lost particle costs a fixed positive amount of energy–Casimir.

What is cited and not reproved: the construction of the shells (GRS), the global existence theorem for the exterior problem with $C^1$ data of Rein–Rendall–Schaeffer (gr-qc/9306020, used in Proposition 2.1), and, only for the extension to initial slices that enter the black hole through the future horizon (Theorem C, Section 7), the extension principle of Dafermos–Rendall (gr-qc/0411075; what is used is the proof of their Theorem 1, see 7.2). Slices through the bifurcation sphere or the past horizon are reduced to this case in 7.6; there the local existence theorem for characteristic data in the same paper (Proposition 2) is used as well. Everything else is proved below; textbook facts (Birkhoff's theorem, existence of the maximal globally hyperbolic development) are used in Section 7 without further comment. Section 8 lists the numerical and computer-algebra checks; no step of the proofs depends on them. Appendix A copies the shell family from GRS with its equation numbers; Appendix B lists the notation.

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
(GRS (1.10) follows from these and the Vlasov equation, see the end of Section 2.) GRS call this the *EV system with Schwarzschild-singularity of mass $M'$*.

**Perturbation class.** A ring denotes values at $t=0$ ($\mathring f$, $\mathring m$, $\mathring\lambda$, $\mathring\varepsilon$). For $M'>0$ let $\mathcal A(M')$ be the set of measurable functions $\mathring f(r,w,L)\ge0$ with compact support in $\{r>2M'\}\times\mathbb R\times[0,\infty)$, with $2\mathring m(r)<r$ for all $r>2M'$ (GRS (1.18)), and with the following regularity: there is a function $X\in L^1(0,\infty)$ such that for almost every $L$
$$\mathring f(\cdot,\cdot,L)\le X(L),\qquad\mathring f(\cdot,\cdot,L)\ \text{ is Lipschitz continuous in }(r,w)\text{ with constant }X(L). \tag{1.3a}$$
This class contains the data of GRS, i.e. all spherically symmetric $\mathring f\in C^1_c(\{r>2M'\}\times\mathbb R^3)$, $\mathring f\ge0$, that satisfy (1.18) there. (Write $\mathring f(r,w,L)=\mathring f(x,v)$ with $x=re_1$, $v=we_1+\frac{\sqrt L}re_2$.) It is larger because the shells themselves are in general not $C^1$: near $L=L_0$ they behave like $(L-L_0)_+^l$ with $l>-\frac12$. (GRS note after their Prop. 2.3 that a shell solves the Vlasov equation in the classical sense if, e.g., $\Phi\in C^1(\mathbb R)$ and $l>1$.) Since $L$ is conserved, no regularity in $L$ is needed. With (1.3a) the shells with a locally Lipschitz profile $\Phi$ (or with ($\Phi$4) below) and their perturbations $f^\delta+h$ are included, see (d) in 1.2.

In this gauge the constraints are solved exactly by (1.2), so *all* perturbations of matter and metric that satisfy the Einstein constraints are parametrised by the pair $(M',\mathring f)$: the black hole mass may change, and matter may be added, removed, displaced or kicked anywhere outside the black hole. Data on slices of a more general form, which enter the black hole through the future horizon and may carry matter near, on and behind it, are treated in Section 7 (Theorem C). Section 7.6 adds small perturbations of a shell on the remaining spherically symmetric, asymptotically flat Cauchy surfaces of its spacetime, which pass through the bifurcation sphere or leave the exterior through the past horizon (Corollary 7.7).

### 1.2 The shells

Fix the parameters as in GRS Section 2.2. For $L\ge0$ let
$$\Psi_L(r)=\sqrt{1-\tfrac{2M}r}\,\sqrt{1+\tfrac L{r^2}}\qquad\text{(GRS (2.10), there }\Psi^0_L).$$
For $L>12M^2$ it has exactly two critical points, the barrier top $s_L$ and the bottom of the well $r_L>s_L$ (GRS Lemma 2.1; explicitly $s_L,r_L=\frac{L\mp\sqrt{L^2-12M^2L}}{2M}$). Let
$$M>0,\quad L_0>12M^2,\quad l>-\tfrac12,\quad e_{\min}:=\Psi_{L_0}(r_{L_0})<E^0<\min\{1,\Psi_{L_0}(s_{L_0})\},$$
and let $\Phi:\mathbb R\to[0,\infty)$ satisfy GRS's ($\Phi$1) ($\Phi\in L^\infty_{loc}$, $\Phi=0$ on $(-\infty,0]$) and ($\Phi$3) ($\Phi>0$ on $(0,\alpha_0)$ for some $\alpha_0>0$). For $\delta>0$ GRS construct a cut-off energy $E^\delta\in(0,1)$ and the static solution (GRS (2.6)–(2.20), Prop. 2.3)
$$f^\delta=\delta\,\Phi\Big(1-\frac{E}{E^\delta}\Big)(L-L_0)_+^l\ \text{ for } r>s_{L_0},\qquad f^\delta=0\ \text{ for } r\le s_{L_0},\qquad E=e^{\mu^\delta}\langle v\rangle , \tag{1.4}$$
where $(L-L_0)_+^l:=0$ for $L\le L_0$, also if $l\le0$. It has black hole mass $M$, shell mass $M^\delta=4\pi\int r^2\rho^\delta dr>0$ and support in $[R^0_{\min},R^0_{\max}]$, where $R^0_{\min}=r_-(E^0,L_0)>\max\{4M,s_{L_0}\}$ and $R^0_{\max}=r_+(E^0,L_0)$ are the two radii beyond the barrier where $\Psi_{L_0}=E^0$ (GRS (2.17), (2.18)). GRS Theorem 7.1: if $\Phi\in C^1(\mathbb R)$ (and $\partial_E\varphi<0$ on the support, their condition (S3)), then $f^\delta$ is linearly stable for $0<\delta\le\delta_0$.

We write $f_0=f^\delta$, $m_0(r)=M+m^\delta(r)$, $\mu_0,\lambda_0$ for the shell, $N^\delta$ for its particle number, and use these exact facts from GRS. With $y^\delta=\ln E^\delta-\mu^\delta$ and $y^0=\ln E^0-\frac12\ln(1-\frac{2M}r)$,
$$y^\delta\le y^0,\qquad y^\delta=y^0\ \text{ on }(2M,R^0_{\min}]\qquad\text{(GRS (2.15), (2.16))}. \tag{1.5}$$
Consequences. (a) $E^\delta\le E^0$ (let $r\to\infty$). (b) $e^{\mu_0}\sqrt{1+L/r^2}=E^\delta e^{-y^\delta}\sqrt{1+L/r^2}\ge\frac{E^\delta}{E^0}\Psi_L(r)$, with equality for $r\le R^0_{\min}$. (c) The function
$$\kappa(r):=e^{\mu_0(r)+\lambda_0(r)}$$
is nondecreasing (since $\mu_0'+\lambda_0'=4\pi re^{2\lambda_0}(\rho^\delta+p^\delta)\ge0$), tends to $1$ at infinity, and equals $\kappa_b:=E^\delta/E^0$ on $(2M,R^0_{\min}]$ (there $e^{\lambda_0}=(1-\frac{2M}r)^{-1/2}$). (d) If $\Phi$ is locally Lipschitz, in particular if $\Phi\in C^1(\mathbb R)$ as in GRS Theorem 7.1, or if ($\Phi$4) below holds, then $f^\delta\in\mathcal A(M)$ for every $l>-\frac12$. Indeed $f^\delta=0$ for $r\le R^0_{\min}$, because for $L\ge L_0$ and $s_{L_0}\le r\le R^0_{\min}$ (b) gives $E\ge\frac{E^\delta}{E^0}\Psi_{L_0}(r)\ge E^\delta$. For $r\ge R^0_{\min}$ and fixed $L$, $f^\delta$ is $\delta(L-L_0)_+^l$ times a Lipschitz function of $E=e^{\mu_0(r)}\langle v\rangle$ that vanishes for $E\ge E^\delta$ (the argument $1-E/E^\delta$ of $\Phi$ is at most $\alpha_*$, see the remark after ($\Phi$4)). As $E^\delta<1$, the set $\{E\le E^\delta,\ r\ge R^0_{\min}\}$ is bounded in $(r,w,L)$, and $E$ is $C^1$ in $(r,w)$ with bounded derivatives there; and $(L-L_0)_+^l$ is locally integrable. So, if $2M'<R^0_{\min}$ (in particular if $M'\le2M$), $\mathcal A(M')$ contains all functions $f^\delta+h\ge0$ with $2\mathring m(r)<r$ for which $h$ has compact support in $\{r>2M'\}$ and satisfies (1.3a) (with $|h|$ in the first inequality), for example $h\in C^1_c$.

### 1.3 The well, the barrier, and good particles

Let
$$g:=\min\{1,\Psi_{L_0}(s_{L_0})\}-E^0>0,\qquad K:=[L_0,L_1],\quad L_1\text{ defined by }\Psi_{L_1}(r_{L_1})=E^0 .$$
($L\mapsto\Psi_L(r_L)$ is continuous and strictly increasing from $e_{\min}$ at $L_0$ to $1$, so $L_1>L_0$ exists.) If $f^\delta(r,w,L)>0$ then $L>L_0$, $r>s_{L_0}\geq s_L$ and, by (b), $\Psi_L(r)<E^0$, hence $\Psi_L(r_L)<E^0$ and $L<L_1$: **the shell has $L\in K$.**

For $L\in K$: $s_L=6M/(1+\sqrt{1-12M^2/L})\in(3M,6M)$ is nonincreasing in $L$, and $\Psi_L(s_L)\ge\Psi_{L_0}(s_{L_0})\ge E^0+g$ (because $\Psi_L$ increases with $L$ pointwise, $\Psi_L(s_L)\ge\Psi_L(s_{L_0})\ge\Psi_{L_0}(s_{L_0})$ if $s_{L_0}\le r_L$, which is true since $s_{L_0}<r_{L_0}\le r_L$ and $s_L$ is the maximum point of $\Psi_L$ on $(2M,r_L]$). By compactness of $K$ there is $c_1\in(0,M/4]$, depending only on $(M,L_0,E^0)$, such that
$$a_L:=s_L-c_1\ \ (>\tfrac{11}4M)\quad\text{satisfies}\quad \Psi_L(a_L)\ge E^0+\tfrac34g\quad\text{for all }L\in K. \tag{1.6}$$
Set $r_b:=\frac52M$. So $r_b<a_L<s_L$. On the compact set $\{L\in K,\ r_b\le r\le a_L\}$ the function
$$(\ln\Psi_L)'(r)=\frac{M}{r(r-2M)}-\frac{L}{r(r^2+L)}=\frac{M(s_L-r)(r_L-r)}{r(r-2M)(r^2+L)}$$
is positive. Let $b_*>0$ be $M$ times its minimum. The numbers $g$, $e_{\min}$, $b_*$ depend only on $L_0/M^2$ and $E^0$ (and on the choice of $c_1$, which is made once and for all).

**Good and foreign particles.** For data $\mathring f\in\mathcal A(M')$ a particle (characteristic) is *good* if $L\in K$ and $r>a_L$ at $t=0$; all other particles are *foreign*. All particles of the shell are good. $N_g$ is the number of good particles, where the number of particles in a set is $\iint f\,4\pi^2e^{\lambda}dr\,dw\,dL$.

**Size of the matter.** Let $M_{ADM}=\lim_{r\to\infty}\mathring m(r)$ and
$$\eta=\eta[\mathring f]:=M_{ADM}-M' , \tag{1.7}$$
the total mass of the matter outside the black hole. For the shell $\eta=M^\delta\le C\delta$ (Lemma 6.1).

### 1.4 Results

**Theorem A (persistence).** Let $M,L_0,E^0$ be as in 1.2, and put
$$\eta_0:=M\min\Big\{\frac1{100},\frac{b_*}8,\frac g{56}\Big\},\quad R_*:=\max\Big\{6M,\frac{2.02\,M}{1-(E^0+g/2)^2}\Big\},\quad \zeta_0:=\frac{g}{4(E^0-e_{\min})+3g},\quad I_*:=[\tfrac{11}4M,R_*].$$
Let $M'>0$ and $\mathring f\in\mathcal A(M')$ satisfy
$$\eta+|M'-M|\le\eta_0\qquad\text{and}\qquad \eta\ \le\ \big(E^0+\tfrac g4\big)N_g . \tag{1.8}$$
Then the solution is global in $t$, and for every $t\ge0$ at least $\zeta_0N_g$ of the good particles are in $I_*$ at time $t$. In particular
$$4\pi\int_{I_*}r^2\rho(t,r)\,dr\ \ge\ 0.9\,\zeta_0N_g\qquad\text{for all }t\ge0 .$$
Moreover there is a set of good particles, of total number at least $\zeta_0N_g$, none of which ever enters $\{r\le\frac52M\}$ and each of which is in $I_*$ at arbitrarily late times.

Here $t$ is Schwarzschild time normalised at infinity. As $e^\mu\ge\frac25$ for $r\ge\frac52M$ (see (4.1)), $t\to\infty$ means that the proper time along every curve $r=const\ge\frac52M$ tends to infinity.

**Corollary 1.2 (all small perturbations of a shell).** Let $f^\delta$ be a shell as in 1.2, where only ($\Phi$1) and ($\Phi$3) are assumed, with $M^\delta\le\frac12\eta_0$; this holds for all sufficiently small $\delta$. Let $M'>0$ and $\mathring f\in\mathcal A(M')$ with
$$|M'-M|\le\tfrac14\eta_0\qquad\text{and}\qquad\iint\langle v\rangle\,|\mathring f-f^\delta|\,dx\,dv\ \le\ \tfrac{g}{16}M^\delta . \tag{1.9}$$
Then (1.8) holds and $N_g\ge0.9\,N^\delta$. Hence the conclusions of Theorem A hold; in particular
$$4\pi\int_{I_*}r^2\rho(t,r)\,dr\ \ge\ 0.8\,\zeta_0\,M^\delta\qquad\text{for all }t\ge0 .$$

In (1.9) the two functions are compared at equal $(r,w,L)$. The integral is the energy of the perturbation; by (1.2), $|\mathring m-m_0|\le|M'-M|+\iint\langle v\rangle|\mathring f-f^\delta|\,dx\,dv$ for all $r$, so (1.9) also measures the perturbation of the metric. Apart from $\mathring f\in\mathcal A(M')$ nothing is assumed; in particular no bound on the support, on the momenta or on the sup norm of the perturbation enters. The perturbation may be a fixed fraction of the shell, and $M'-M$ may be a fixed fraction of $M$. Corollary 1.2 uses neither linear stability nor any monotonicity of $\Phi$. It shows that the first alternative of the problem holds. (If $\Phi$ is locally Lipschitz, or if ($\Phi$4) below holds, the shell itself and its perturbations $f^\delta+h$ belong to the class of data, see (d) in 1.2. For other $\Phi$ there are still data in $\mathcal A(M)$ that satisfy (1.9) with an arbitrarily small integral, because $C^1_c$ functions are dense in the weighted $L^1$ space.)

**Theorem B (Lyapunov stability of the exterior matter).** Assume in addition

($\Phi$4) $\Phi$ is Lipschitz and strictly increasing on $[0,\alpha_*]$, $\alpha_*:=1-e_{\min}/E^0$.

(This contains GRS's linearly stable family. There $\Phi\in C^1(\mathbb R)$, and condition (S3) of GRS requires $\partial_E\varphi<0$ on the support of the steady state. On the support of $f^\delta$ the argument $1-E/E^\delta$ takes all values in an interval $(0,\alpha^\delta)$, and by (1.5) $\alpha^\delta=\sup_{r>s_{L_0}}\big(1-e^{-y^\delta}\sqrt{1+L_0/r^2}\big)\le\alpha_*$, with $\alpha^\delta\to\alpha_*$ as $\delta\to0$ because $y^\delta\to y^0$ (Lemma 6.1). So (S3) for all small $\delta$ means $\Phi'>0$ on $(0,\alpha_*)$.)

There are $\delta_B,c_0>0$ and $C<\infty$, depending only on $(M,L_0,E^0,l,\Phi)$, such that for $0<\delta\le\delta_B$ and all $M'>0$, $\mathring f\in\mathcal A(M')$ with $|M'-M|+\eta\le c_0$ the following holds. We use canonical coordinates $z=(r,q,L)$, $q=e^\lambda w$ (with $\lambda=\lambda(t,r)$ for $f(t)$ and $\lambda=\lambda_0$ for $f_0=f^\delta$), with the invariant measure $dz=4\pi^2dr\,dq\,dL$ (Section 3.2). Let $h_0(z)=e^{\mu_0}\sqrt{1+e^{-2\lambda_0}q^2+L/r^2}$ be the energy of a particle in the metric of the shell, let $N_{lost}(t)$ be the number of good particles with $r\le r_b$ at time $t$, and put
$$\mathcal N(t):=\iint_{r>r_b}h_0\,|f(t)-f_0|\,dz,\qquad\Delta_\infty:=M_{ADM}-M-M^\delta,\qquad \mathfrak d:=\mathcal N(0)+\big[\mathring m(r_b)-M'\big]+\Delta_\infty^2 .$$
Then for all $t\ge0$:

1. $N_{lost}(t)\le C\,\mathfrak d$;
2. $\mathcal N(t)\le C(\sqrt{\delta\mathfrak d}+\mathfrak d)$, and $\iint_{r>r_b}\langle v\rangle\,|f(t)-f_0|\,dx\,dv\le C(\sqrt{\delta\mathfrak d}+\mathfrak d)$ if $f(t)$ and $f_0$ are compared at equal $(r,w,L)$;
3. $\displaystyle\sup_{r\ge r_b}|m(t,r)-m_0(r)|\le C(|\Delta_\infty|+\sqrt{\delta\mathfrak d}+\mathfrak d)$;
4. the matter mass in $J:=[R^0_{\min},R^0_{\max}]$ is at least $M^\delta-C(|\Delta_\infty|+\sqrt{\delta\mathfrak d}+\mathfrak d)$.

**Corollary 1.3 (nonlinear stability in the energy norm).** Let ($\Phi$1), ($\Phi$3), ($\Phi$4) hold. There are $\delta_1,c_1'>0$ and $C<\infty$, depending only on $(M,L_0,E^0,l,\Phi)$, such that the following holds for $0<\delta\le\delta_1$. Let $M'>0$ and $\mathring f\in\mathcal A(M')$ with
$$\mathfrak p:=|M'-M|+\iint\langle v\rangle\,|\mathring f-f^\delta|\,dx\,dv\ \le\ c_1'\delta . \tag{1.10}$$
Then for all $t\ge0$
$$\iint\langle v\rangle\,|f(t)-f^\delta|\,dx\,dv+\sup_{r>2M'}|m(t,r)-m_0(r)|\ \le\ C\big(\sqrt{\delta\,\mathfrak p}+\mathfrak p\big),$$
where the integral extends over the whole region $r>2M'$ (with $f^\delta=0$ and $m_0=M$ for $r\le R^0_{\min}$), and the matter mass in the fixed interval $J=[R^0_{\min},R^0_{\max}]\subset(4M,\infty)$ is at least $\frac12M^\delta$.

So the allowed perturbation is a fixed fraction of the shell, uniformly in $\delta$. For fixed $\delta$ the distance to the shell stays arbitrarily small for all $t\ge0$ if $\mathfrak p$ is small enough. This is stability in the sense of Lyapunov, in the norm in which the initial perturbation is measured (the shell itself is one of the solutions considered, see (d) in 1.2); and the solution never comes close to vacuum Schwarzschild on $J$.

**How the proof is organised.** *Shortest route to the answer of the problem:* Theorem A and Corollary 1.2. Their proof consists of Section 2, Sections 3.1–3.3, formula (3.7), and Sections 4 and 5. Section 6 (stability) and Section 7 (other slices) are not needed for it, except the first estimate of Lemma 6.1, $M^\delta\le C\delta$, which shows that small $\delta$ means small shell mass. Theorem A and Corollary 1.2 use the conservation of $M_{ADM}$ and of the particle number, Lemma 4.1 (no turning back), Lemma 4.2 (flux bound (4.4)) and Lemma 4.4 (energy of the particles that cross the barrier). Lemma 4.4 rests on Lemma 4.3, an exact identity for the exchange of energy with other matter along one trajectory. Theorem B uses in addition the energy identity (6.4), the coercivity in Lemma 6.3 and the conservation of the Casimirs. For Theorem C, Sections 7.2–7.4 replace Section 2 and Lemmas 4.1(a) and 4.2; the rest is as before. Corollary 7.7, for slices that do not enter the black hole through the future horizon, follows from Theorem C with Lemmas 7.5 and 7.6.

---

## 2. Global existence

**Proposition 2.1 ($C^1$ data).** Let $M'>0$, and let $\mathring f\in\mathcal A(M')$ be $C^1$ as a function of $(x,v)$. Then the system (1.1)–(1.3) has a unique $C^1$ solution for all $t\ge0$ with $f(0)=\mathring f$; $f(t)$ has compact support in $\{r>2M'\}$ for each $t$.

GRS (after (1.19)) state that the methods of Rein–Rendall–Schaeffer (RRS, gr-qc/9306020) give this. Here is the argument (for $\mathring f\ne0$). RRS consider the *exterior problem*: data on $r\ge r_1>0$, the region $W(T,r_1)=\{0\le t<T,\ r\ge r_1+t\}$, and $m(t,r)=m_\infty-4\pi\int_r^\infty s^2\rho\,ds$ with a prescribed $m_\infty$. Their Theorems 3.1, 3.2 and the paragraph after Theorem 3.2 give a unique global $C^1$ solution on $W(\infty,r_1)$ whenever $\mathring f\in C^1_c$, $2\mathring m(r)<r$ on $r\ge r_1$ and $\int_{|x|\ge r_1}\int\langle v\rangle\mathring f\,dv\,dx<m_\infty$.

Given such an $\mathring f$ let $r_{\min}(0)>2M'$ be the infimum of $r$ on its support, $d=r_{\min}(0)-2M'$, $r_1=2M'+d/2$, $m_\infty=M_{ADM}$. Solve the exterior problem. Since $|\dot r|\le e^{\mu-\lambda}\le1$ (see (3.1)), for $0\le t\le d/4$ the matter stays in $r\ge r_{\min}(0)-t\ge r_1+t$. Hence no matter crosses the inner boundary, $m=M'$ near it (by (3.2) $m$ is constant in time where $f=0$), and the solution extends to $2M'<r<r_1+t$ by the Schwarzschild metric of mass $M'$ ($f=0$, $m=M'$, $\mu(t,r)=\mu(t,r_1+t)+\frac12\ln\frac{1-2M'/r}{1-2M'/(r_1+t)}$). This solves (1.1)–(1.3) on $[0,d/4]$; the two parts are joined in an open vacuum region. Since $|\dot r|<1$, the matter is still strictly outside $r=r_1+t$ at $t=d/4$, so the construction works on a slightly longer interval. The solution is unique: a second $C^1$ solution with compact support in $\{r>2M'\}$ has the same conserved $M_{ADM}$ (Section 3.2), so on $W(d/4,r_1)$ it solves the same exterior problem, for which RRS have uniqueness, and for $r<r_1+t$ both are vacuum. Repeat from time $d/4$; by uniqueness the pieces fit together. As long as the solution exists,
$$\dot r\ge-e^{\mu-\lambda}\ge-e^{-2\lambda}\geq-\Big(1-\frac{2M'}r\Big)\ge-\frac{r-2M'}{2M'}\ \Longrightarrow\ r_{\min}(t)-2M'\ge(r_{\min}(0)-2M')e^{-t/2M'} ,$$
so the step lengths $\frac14(r_{\min}(t_k)-2M')$ are bounded below on bounded time intervals and the $t_k$ tend to infinity. $\square$

Data that are only in $\mathcal A(M')$ are treated by approximation.

**Proposition 2.2 (all data in $\mathcal A(M')$).** Let $M'>0$ and $\mathring f\in\mathcal A(M')$. The system (1.1)–(1.3) has a solution for all $t\ge0$ with $f(0)=\mathring f$ and with the following properties for every $T>0$, with a constant $C_T$ and with $X$ from (1.3a).

* (a) The supports of $f(t)$, $0\le t\le T$, lie in a fixed compact subset of $\{r>2M'\}\times\mathbb R\times[0,\infty)$.
* (b) For almost every $L$, $f(\cdot,\cdot,\cdot,L)$ is at most $X(L)$ and is Lipschitz continuous in $(t,r,w)$, $0\le t\le T$, with constant $C_TX(L)$.
* (c) On $[0,T]\times(2M',\infty)$, $\rho,p,j$ are Lipschitz continuous in $(t,r)$, $\lambda$ is $C^1$, $\mu$ and $\mu'$ are continuous, and (1.2), (1.3) hold everywhere.
* (d) The right sides of (1.1) are continuous in $t$ and locally Lipschitz continuous in $(r,w)$. Through every point there is exactly one characteristic; it exists for all $t\ge0$ (also backwards, to $t=0$) and stays in $r>2M'$, and $f$ is constant along it.

There is only one solution with these properties. For $C^1$ data it is the solution of Proposition 2.1. Sections 3–6 use no other properties of the solution.

The proof needs bounds for $C^1$ solutions that depend on the data only through $\|X\|_{L^1}$, the support and a lower bound for $1-2\mathring m/r$.

**Lemma 2.3.** Let $\mathring f\ne0$ be as in Proposition 2.1, with support in $\{2M'+d_0\le r\le R_0,\ |w|\le P_0,\ L\le\Lambda\}$, $0<d_0\le M'$, and with $1-\frac{2\mathring m(r)}r\ge k_0>0$ for $r\ge2M'+d_0$. Let $T>0$, and let $C_T$ denote constants that depend only on $T,M',d_0,R_0,P_0,\Lambda,k_0$ and $\|X\|_{L^1}$. Then for $0\le t\le T$: on the support of $f(t)$ we have $r_T\le r\le R_0+T$, where $r_T:=2M'+d_0\,e^{-T/2M'}$, and $|w|\le C_T$; for $r\ge r_T$ we have $\lambda\le C_T$; (b) holds; and $\rho,p,j$ are bounded and Lipschitz continuous in $(t,r)$ with constant $C_T$.

*Proof.* The lower bound for $r$ was shown above, and $r\le R_0+T$ because $|\dot r|\le1$. We have $M_{ADM}<\frac12R_0$ (as $2\mathring m(R_0)<R_0$), and $e^{\mu+\lambda}\le1$, $e^{\mu-\lambda}\le1$ by (3.1). As $f$ is constant along characteristics and $L$ is conserved, $f(t,\cdot,\cdot,L)\le X(L)$.

*Momenta.* By (1.1)–(1.3)
$$\dot w=4\pi re^{\lambda+\mu}(jw-p\langle v\rangle)-e^{\lambda+\mu}\frac m{r^2}\langle v\rangle+e^{\mu-\lambda}\frac{L}{r^3\langle v\rangle},\qquad jw-p\langle v\rangle=\int\tilde f\,\frac{\tilde w}{\langle\tilde v\rangle}\big(w\langle\tilde v\rangle-\tilde w\langle v\rangle\big)\,d\tilde v, \tag{2.1}$$
where $\tilde f=f(t,r,\tilde w,\tilde L)$, $\langle\tilde v\rangle=\sqrt{1+\tilde w^2+\tilde L/r^2}$ and $d\tilde v=\frac\pi{r^2}d\tilde w\,d\tilde L$ belong to the *partners*, i.e. the particles at the same radius over which one integrates; and, if $w$ and $\tilde w$ have the same sign,
$$w\langle\tilde v\rangle-\tilde w\langle v\rangle=\frac{w^2(1+\tilde L/r^2)-\tilde w^2(1+L/r^2)}{w\langle\tilde v\rangle+\tilde w\langle v\rangle} .$$
Let $w>0$. In (2.1) the partners with $\tilde w\le0$ contribute at most $0$ to $jw-p\langle v\rangle$. A partner with $\tilde w>0$ contributes at most $\tilde f\,\tilde w\,w\,(1+\Lambda/r^2)\langle\tilde v\rangle^{-2}$, and a positive amount only if $\tilde w\le(1+\Lambda/r^2)^{1/2}w$. As $\tilde f\le X(\tilde L)$ and $\int_0^y\frac{s\,ds}{1+s^2}=\frac12\ln(1+y^2)$, we get $jw-p\langle v\rangle\le C_Tw\ln(2+w)$. So $\dot w\le C_T(1+w)\ln(2+w)$ as long as $w>0$, and therefore $w\le C_T$ on the support of $f(t)$ for $t\le T$. Now let $w<0$. Then $\frac{d}{dt}w^2\le8\pi r|w|\,(p\langle v\rangle-jw)_++C_T(1+w^2)$. To $p\langle v\rangle-jw$ the partners with $\tilde w>0$ contribute at most $C_T(1+|w|)$ by the bound just shown, and a partner with $\tilde w<0$ contributes at most $\tilde f\,\frac{|\tilde w|}{\langle\tilde v\rangle}\cdot\frac{\tilde w^2(1+\Lambda/r^2)}{|\tilde w|\langle v\rangle}\le C_T\tilde f\,|\tilde w|/\langle v\rangle$. So $\frac d{dt}w^2\le C_T\big(1+w^2+P_-(t)^2\big)$, where $P_-(t)$ is the largest value of $|w|$ on the part $w<0$ of the support of $f(t)$, and Gronwall's inequality bounds $P_-$ on $[0,T]$. (These are the estimates of RRS, Section 2, in the present notation.)

*Metric.* It follows that $\rho,p,|j|\le C_T$. At fixed $r\ge r_T$ we have $|\dot\lambda|\le4\pi r|j|\le C_T$ and $e^{-2\mathring\lambda}\ge\min\{k_0,1-\frac{2M'}{r_T}\}$, because $\mathring m=M'$ for $r<2M'+d_0$. So $\lambda\le C_T$ for $r\ge r_T$, and there $|\lambda'|,|\mu'|\le C_T$ by (1.2), (1.3).

*Derivatives.* By the Vlasov equation, after integration by parts in $w$, $\partial_tj=\frac\pi{r^2}\iint\big[-w\dot r\,\partial_rf+\partial_w(w\dot w)f\big]dw\,dL$ with $w\dot r=e^{\mu-\lambda}w^2/\langle v\rangle$ and
$$\partial_w(w\dot w)=-2\dot\lambda w-e^{\mu-\lambda}\mu'\Big(\langle v\rangle+\frac{w^2}{\langle v\rangle}\Big)+e^{\mu-\lambda}\frac L{r^3}\Big(\frac1{\langle v\rangle}-\frac{w^2}{\langle v\rangle^3}\Big) .$$
Hence (check I11)
$$\partial_tj=-e^{\mu-\lambda}p'+\Xi,\qquad\Xi:=-e^{\mu-\lambda}\Big[\frac2r(p-p_T)+\mu'(\rho+p)\Big]-2\dot\lambda j,\qquad p_T:=\frac12\int\frac{L/r^2}{\langle v\rangle}f\,dv, \tag{2.2}$$
and $|\Xi|\le C_T$. Consider a characteristic in the support of $f$. Since $\dot r=e^{\mu-\lambda}w/\langle v\rangle$, (2.2) gives
$$4\pi re^{\lambda+\mu}\big(j'w-p'\langle v\rangle\big)=4\pi re^{2\lambda}\langle v\rangle\Big[\frac d{dt}\,j(t,r(t))-\Xi\Big]. \tag{2.3}$$
Let $(\delta r,\delta w)$ solve the equations (1.1) linearised at this characteristic, with $L$ fixed. By (2.1) and the bounds above, all coefficients of the linearised equations are bounded by $C_T$ except one: $\partial_r\dot w$ contains the left side of (2.3), which involves derivatives of $f$. By (2.3) this term is a time derivative up to bounded terms. Put $\widehat{\delta w}:=\delta w-4\pi re^{2\lambda}\langle v\rangle j\,\delta r$. The time derivatives of $r$, $\lambda(t,r(t))$ and $\langle v\rangle$ along the characteristic are bounded by $C_T$, so
$$\Big|\frac d{dt}\delta r\Big|+\Big|\frac d{dt}\widehat{\delta w}\Big|\le C_T\big(|\delta r|+|\widehat{\delta w}|\big).$$
Hence on the support of $f$ the first derivatives with respect to $(r,w)$ of the flow of (1.1) between two times in $[0,T]$ are bounded by $C_T$. As $f(t,\cdot,\cdot,L)$ is $\mathring f(\cdot,\cdot,L)$ composed with the flow from $t$ to $0$, $|\partial_rf|+|\partial_wf|\le C_TX(L)$, and then $|\partial_tf|\le C_TX(L)$ by the Vlasov equation. Integration over $w$ and $L$ bounds the derivatives of $\rho,p,j$. $\square$

*Proof of Proposition 2.2.* Let $\|h\|_*:=\int_0^\infty\sup_{r,w}|h(r,w,L)|\,dL$.

*Comparison of two solutions.* Let $f_1,f_2$ be solutions on $[0,T]$ with the same $M'$ and with (a)–(d), and let the supports of both lie in $r\ge r_1>2M'$. Let $C$ denote constants that depend only on $T$, $M'$, the supports, the constants $C_T$ and $\|X\|_{L^1}$ in (b), and a bound for both $\lambda$ on $[0,T]\times[r_1,\infty)$ (it is finite by (a) and (c)). Then
$$\|f_1(t)-f_2(t)\|_*\le C\,\|f_1(0)-f_2(0)\|_*,\qquad0\le t\le T. \tag{2.4}$$
To see this, note that at time $t$ the differences of $\rho,p,j,m$ are at most $C\|f_1(t)-f_2(t)\|_*$. The same is true for the differences of $e^{\mu+\lambda}$ and of $e^{\mu-\lambda}=e^{\mu+\lambda}(1-\frac{2m}r)$ in the whole region $r>2M'$, because $(\mu+\lambda)'=4\pi re^{2\lambda}(\rho+p)$ vanishes for $r<r_1$. So by (2.1) the right sides of (1.1) for the two solutions differ by at most $C(1+|w|)\|f_1(t)-f_2(t)\|_*$, and each of them is Lipschitz continuous in $(r,w)$ on $\{r>2M',\ |w|\le C\}$. Let $z=(r,w)$ be a point where $f_1(t,z,L)\ne0$ or $f_2(t,z,L)\ne0$, and follow the characteristics of both solutions through $z$ from time $t$ back to time $0$. They stay in $r>2M'$, since $|\dot r|\le1-\frac{2M'}r$, and $|w|\le C$ on them, since $|\dot w|\le C(1+|w|)$. By Gronwall's inequality their positions at time $0$ differ by at most $C\int_0^t\|f_1(s)-f_2(s)\|_*ds$. As $f_1$, $f_2$ are constant along their characteristics, and $f_2(0)$ satisfies (1.3a) with a function $X_2$,
$$|f_1(t,z,L)-f_2(t,z,L)|\le\sup_{r,w}\big|(f_1(0)-f_2(0))(r,w,L)\big|+C\,X_2(L)\int_0^t\|f_1(s)-f_2(s)\|_*ds . \tag{2.5}$$
Take the supremum over $z$, integrate over $L$, and use Gronwall's inequality once more. This proves (2.4), and with it uniqueness.

*Existence.* Let $\mathring f\ne0$. Extend $\mathring f$ by $0$ to $L<0$, and let $\mathring f_n$ be the convolution of $\mathring f$ in $(r,w,L)$ with a smooth nonnegative kernel of integral $1$ that is supported in the ball of radius $\frac1n$. For large $n$ this is a $C^1$ function of $(x,v)$ with compact support in $\{r>2M'\}\times\mathbb R^3$, because $r=|x|$, $w=x\cdot v/|x|$ and $L=|x\times v|^2$ are smooth for $x\ne0$. It satisfies (1.3a) with functions $X_n$, $\|X_n\|_{L^1}\le\|X\|_{L^1}$, $X_n\to X$ in $L^1$. And $\|\mathring f_n-\mathring f\|_*\to0$, because translations in $L$ are continuous in $L^1(\mathbb R;C_b(\mathbb R^2))$ (the map $L\mapsto\mathring f(\cdot,\cdot,L)$ is strongly measurable, since $\mathring f$ is measurable and for almost every $L$ the value lies in the separable space of continuous functions with support in one fixed compact set), and translations in $(r,w)$ by at most $\frac1n$ change $\mathring f(\cdot,\cdot,L)$ by at most $\frac1nX(L)$. So $\mathring m_n\to\mathring m$ uniformly, $\mathring f_n\in\mathcal A(M')$ for large $n$, and Lemma 2.3 holds for the solutions $f_n$ of Proposition 2.1 with constants that do not depend on $n$. In particular they have the properties (a)–(d) with uniform constants. By (2.4), for every $T$, $f_n$ converges in the norm $\|\cdot\|_*$ to a function $f$, uniformly for $0\le t\le T$; by (2.5) a subsequence converges uniformly in $(t,r,w)$ for almost every $L$. So $\rho_n,p_n,j_n,m_n$ and $e^{\mu_n\pm\lambda_n}$ converge uniformly on $[0,T]\times(2M',\infty)$, the right sides of (1.1) converge uniformly for bounded $w$ and $L$, and so do the characteristics. The bounds of Lemma 2.3 pass to the limit, $f$ is constant along the limit characteristics, and (1.2) and the integrated form $\lambda(t,r)-\lambda(0,r)=-\int_0^t4\pi re^{\lambda+\mu}j\,ds$ of (1.3) hold in the limit. This gives (a)–(d). $\square$

By (b) and (d) the Vlasov equation holds almost everywhere, and so does (2.2). After inserting (1.2) and (1.3), the remaining field equation GRS (1.10) is equivalent to (2.2) (check I13). So it holds almost everywhere too. If $\Phi$ is locally Lipschitz or ($\Phi$4) holds, the shell $f^\delta$ is the solution with data $f^\delta$ and $M'=M$ in the sense of Proposition 2.2.

---

## 3. Conserved quantities, energy exchange, energy budget

### 3.1 Elementary consequences of the field equations

From (1.2), (1.3): $(\mu+\lambda)'=4\pi re^{2\lambda}(\rho+p)\ge0$ and $\mu+\lambda\to0$ at infinity, so
$$\mu+\lambda\le0,\qquad e^{\mu-\lambda}=e^{\mu+\lambda}e^{-2\lambda}\le1-\frac{2m}r\le1. \tag{3.1}$$
Also $\mu\le0$, $m$ is nondecreasing in $r$, $M'\le m\le M_{ADM}$. Differentiating $e^{-2\lambda}=1-2m/r$ in $t$ and using (1.3),
$$\partial_tm=-4\pi r^2e^{\mu-\lambda}j. \tag{3.2}$$

### 3.2 Canonical variables

Let $q=e^{\lambda}w$ (the canonical momentum $p_r$) and $H(t,r,q,L)=e^\mu\sqrt{1+e^{-2\lambda}q^2+L/r^2}$. Then (1.1) is $\dot r=\partial_qH$, $\dot q=-\partial_rH$ (check I1). The right sides are locally Lipschitz continuous in $(r,q)$, because by (1.2), (1.3) and Proposition 2.2(c) $\lambda'$ and $\mu'$ are so in $r$; and they form a divergence-free vector field. Therefore the flow preserves (Liouville's theorem, which holds for Lipschitz vector fields)
$$dz:=4\pi^2\,dr\,dq\,dL=4\pi^2e^{\lambda}dr\,dw\,dL ,$$
and $f$ is constant along it. Consequences, for all $t$:

* **$L$ is conserved** along each characteristic.
* **Number and Casimirs:** $\iint C(f,L)\,dz$ is conserved for every measurable $C$ with $C(0,L)=0$ for which the integral exists.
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
$$\frac{dq}{dt}=4\pi re^{\mu+2\lambda}\int\tilde f\,\langle v\rangle\langle\tilde v\rangle(u^2-\tilde u^2)\,d\tilde v+F,\qquad F=-e^{\mu+2\lambda}\frac m{r^2}\Big(\langle v\rangle+\frac{w^2}{\langle v\rangle}\Big)+e^\mu\frac L{r^3\langle v\rangle}. \tag{3.6}$$

*Proof.* By (1.1) the $L$-terms cancel in $\frac{d}{dt}\langle v\rangle$ and
$$\dot\varepsilon=-e^{-\lambda}\Big[\dot\lambda\Big(\langle v\rangle+\frac{w^2}{\langle v\rangle}\Big)+e^{\mu-\lambda}(\lambda'+\mu')w\Big]=4\pi re^\mu\Big[j\Big(\langle v\rangle+\frac{w^2}{\langle v\rangle}\Big)-(\rho+p)w\Big].$$
Insert the integrals for $j,\rho,p$. For $q$: $\dot q=e^\lambda[(\dot\lambda+\lambda'\dot r)w+\dot w]=e^\mu\big[\lambda'\frac{w^2}{\langle v\rangle}-\mu'\langle v\rangle+\frac L{r^3\langle v\rangle}\big]$; insert (1.2), (1.3). (Checks I2, I3, I7.) $\square$

The kernels in (3.5) and (3.6) are antisymmetric under exchange of the two particles. Hence for any two sets of particles the total energy (momentum $q$) that the first gains from the second equals what the second loses to the first, at each time and radius; and **in each encounter at equal radius the particle with the smaller $u$ (moving inward relative to the other) gains local energy.** In particular the total self-exchange within any set of particles is zero. (In terms of the moments of the set at one radius, the sum of the changes of $\varepsilon$ is proportional to $j(\rho+p)-(\rho+p)j=0$, and that of $q$ to $p\rho-\rho p=0$.)

### 3.4 Flux through a sphere and the energy budget

By (3.4), for fixed $R>2M'$,
$$m(t,R)=\mathring m(R)+\mathrm{In}_R(t)-\mathrm{Out}_R(t), \tag{3.7}$$
where $\mathrm{In}_R$ ($\mathrm{Out}_R$) is the sum of the local energies, at the moment of crossing, of all inward (outward) crossings of $r=R$ up to time $t$. (The particles that cross the sphere during $ds$ fill the volume $4\pi^2|\dot r|\,ds\,dq\,dL$ of phase space. More precisely, for fixed $L$ let $\Theta(s,q)$ be the position at time $0$ of the particle that is at $(R,q)$ at time $s$. $\Theta$ is locally Lipschitz, and since the flow preserves $dr\,dq$, the Jacobian of $\Theta$ has modulus $|\dot r|$ almost everywhere (the particles that cross during $ds$ with momentum in $dq$ fill the area $|\dot r|\,ds\,dq+o(ds\,dq)$ at time $s$). So (3.7) follows from (3.4) by the area formula, and almost no particle touches the sphere with $\dot r=0$.) Lemma 4.2 below shows that for $R\le3M'$ the outflow is at most the energy of the matter that was initially inside $R$ and moving outward. So if there is no matter initially inside $R\le3M'$, then $m(t,R)$ is nondecreasing in $t$; this is the form in which "the black hole mass does not decrease" appears in this gauge. (On the event horizon itself the Hawking mass is nondecreasing too. In the notation of Section 7: the outgoing rays just outside the horizon reach infinity, so $\partial_vr>0$ on them by (7.1), and $\partial_vr\ge0$ on the horizon by continuity; $\partial_ur<0$ there, and so $\partial_vm\ge0$ by (7.2).)

**The energy budget alone does not prevent total infall.** *For small $\delta$ there are data $(M,f_1)$, with $f_1$ as regular as $f^\delta$, that have the same $M_{ADM}$, particle number, distribution of $L$ and values of all Casimirs as the shell $f^\delta$, but no matter at all in $r\ge r_b=\frac52M$.* At fixed $L$ consider the map
$$(r,q)\ \mapsto\ \Big(R(r),\ \frac q{R'(r)}+\tau\Big),\qquad R+2M\ln\Big(\frac R{2M}-1\Big)=ar+b ,$$
with constants $a>0$, $b$, $\tau$. It is smooth and preserves $dr\,dq$. So the image $f_1$ of $f^\delta$, as a function of $(r,q,L)$, has the same number of particles and the same Casimirs, separately for each $L$. As $b\to-\infty$, the image of $[R^0_{\min},R^0_{\max}]$ moves towards $R=2M$. Put $x=1-\frac{2M}R$. Then $R'=ax$, and without the self-gravity of the matter the local energy at the new place is $\big(x(1+\frac L{R^2})+(\frac qa+x\tau)^2\big)^{1/2}$. On the support of $f^\delta$, $q$ and $L$ are bounded uniformly in $\delta$. Choose first $a$ large and then $b$ so negative that $R<r_b$ and that this energy is at most $\frac12$ for $\tau=0$ on the whole support. The choice does not depend on $\delta$, so $x\ge x_1>0$ on the new support with $x_1$ independent of $\delta$. Self-gravity only lowers the local energies, since they decrease when $m$ increases. So for $\tau=0$ the total matter energy is at most $\frac12N^\delta<M^\delta$ (in the shell $\varepsilon=h_0/\kappa\ge h_0\ge\kappa_be_{\min}>\frac12$). As long as the total energy is at most $M^\delta$ and $\delta$ is small, $1-\frac{2m}R\ge\frac12x_1$. The total matter energy depends continuously on $\tau$ and is at least $\frac12x_1(\tau-C)N^\delta$, because $\varepsilon\ge(1-\frac{2m}R)\,|\frac q{R'}+\tau|$. So for some $\tau>0$ it is equal to $M^\delta$, and then $M_{ADM}=M+M^\delta$. (The script `check_budget.py` carries this out, including the self-gravity.) So no argument that uses only conserved quantities can work. What prevents this evolution is dynamics: a particle can reach the inner region only over the barrier, and it must arrive there with a large local energy. This is the content of Section 4.

---

## 4. The barrier as a one-way membrane

**Standing assumption in Sections 4–6:** $\eta+|M'-M|\le M/100$. $C$ denotes constants that depend only on the fixed parameters $(M,L_0,E^0)$ (in Section 6 also on $l,\Phi$), never on $\delta$, $t$, the data or the particle. The system is invariant under $r\to\sigma r$, $t\to\sigma t$, $M\to\sigma M$, $L\to\sigma^2L$, $f\to\sigma^{-2}f$ ($w,\langle v\rangle,\varepsilon,\mu,\lambda$ unchanged), so in Sections 4–6 we may and do take $M=1$ whenever a constant would otherwise carry a dimension.

For all $t\ge0$: $0.99M\le M'\le m\le M_{ADM}\le1.01M$. Let $r\ge r_b=\frac52M$. Then $1-\frac{2m}r\ge1-\frac{2.02M}r\ge0.19$. From $(\mu+\lambda)'=4\pi re^{2\lambda}(\rho+p)$, $p\le\rho$ and $e^{2\lambda}\le\frac{r}{r-2M_{ADM}}$ we get
$$0\ \ge\ \mu+\lambda\ \ge\ -2\int_r^\infty\frac{4\pi s^2\rho}{s-2M_{ADM}}\,ds\ \ge\ -\frac{2\eta}{r-2.02M}\ \ge\ -0.042 .$$
Hence
$$e^{2\lambda}\le5.3,\qquad e^\mu\ge\tfrac25,\qquad e^{\mu-\lambda}\ge\tfrac16\qquad\text{for }r\ge r_b,\ t\ge0. \tag{4.1}$$

### 4.1 No turning back

**Lemma 4.1.** (a) Let a particle with any $L\ge0$ have $r\le3M'$ and $w\le0$ at some time $t_*$. Then $w<0$ and $r$ is strictly decreasing for all $t>t_*$.
(b) If $M-M'\le\frac18b_*M$, the same is true for $L\in K$ and $r(t_*)\le a_L$. Moreover
$$B(t,r,L):=e^{\mu-\lambda}\Big[\frac{m}{r(r-2m)}-\frac L{r(r^2+L)}\Big]\ \ge\ \frac{b_*}{12M}\qquad\text{for }L\in K,\ r_b\le r\le a_L,\ t\ge0. \tag{4.2}$$

*Proof.* If $w=0$ then $\langle v\rangle^2=1+L/r^2$ and (1.1) gives $\dot w=-e^{\mu-\lambda}\langle v\rangle\big[\mu'-\frac L{r(r^2+L)}\big]$. By (1.2) and $p\ge0$, $\mu'\ge\frac m{r(r-2m)}$, so $\dot w\le-\langle v\rangle B(t,r,L)$. (a) $\xi\mapsto\frac\xi{r(r-2\xi)}$ is increasing and $m\ge M'$, and
$$\frac{M'}{r(r-2M')}-\frac{L}{r(r^2+L)}=\frac{3M'-r}{r(r-2M')}+\frac r{r^2+L}>0\qquad(r\le3M'). \tag{4.3}$$
So $\dot w<0$ whenever $w=0$ and $r\le3M'$. Hence $w<0$ immediately after $t_*$; $r$ then decreases; and $w$ cannot return to $0$, because at the first such time $\dot w\ge0$, a contradiction.
(b) The bracket in (4.2) with $M$ in place of $m$ is $(\ln\Psi_L)'(r)\ge b_*/M$, see 1.3. If $M'\ge M$, the bracket is at least this large, by monotonicity. If $M'<M$, it is smaller by at most $(M-M')\sup_{\xi\le M}(r-2\xi)^{-2}\le4(M-M')/M^2\le\frac{b_*}{2M}$. With (4.1) this gives (4.2). Now the argument of (a) applies, with (4.2) for $r\ge r_b$ and (4.3) for $r\le r_b<3M'$. $\square$

**Consequence.** Let $M-M'\le\frac18b_*M$. A good particle either stays in $r>a_L$ for all time, or it reaches $r=a_L$ at a first time $t_0>0$, with $w(t_0)<0$, and then moves inward for ever. ($w(t_0)\le0$ as $r>a_L$ before; and $w(t_0)=0$ would give $\dot w(t_0)<0$, so $w>0$ just before $t_0$, which is impossible.)

### 4.2 The matter that starts close to the black hole can bring out only its own energy

**Lemma 4.2.** Let $2M'<R\le3M'$. The total local energy carried outward through $r=R$ during $[0,\infty)$ is at most $\iint_{r<R,\,w>0}\mathring\varepsilon\mathring f\,dz\le\mathring m(R)-M'$. Every particle crosses $r=R$ inward at most once. Consequently, for all $t\ge0$,
$$m(t,R)-M'\ \ge\ \mathrm{In}_R(t). \tag{4.4}$$

*Proof.* Let a particle have $r(s)\le R$ and $w(s)>0$ at time $s$. Then $w>0$ on all of $[0,s]$. (Otherwise let $s_1\in[0,s)$ be the last time with $w(s_1)\le0$; on $(s_1,s]$ $r$ increases, so $r(s_1)<R\le3M'$, and Lemma 4.1(a) gives $w<0$ after $s_1$, a contradiction.) So $r$ is increasing on $[0,s]$ and $r<R$ on $[0,s)$. Let $\mathcal G(s)$ be the set of particles that have $r<R$ and $w>0$ during all of $[0,s]$. We have shown: at time $s$ the particles with $r<R$ and $w>0$ are exactly those of $\mathcal G(s)$; and every particle that crosses $R$ outward at time $s$ is in $\mathcal G(s')$ for all $s'<s$. For a particle in $\mathcal G(0)$ let $\tau$ be the time when it leaves $\mathcal G$ (by crossing $R$ or by $w=0$), $\tau=\infty$ if it never does; so it is in $\mathcal G(s)$ if and only if $s<\tau$. Integrating $\frac{d\varepsilon}{ds}$ over $0<s<\min\{\tau,T\}$ and over the particles of $\mathcal G(0)$ (Fubini) gives
$$\iint_{\mathcal G(0)}\varepsilon(\min\{\tau,T\})\mathring f\,dz=\iint_{\mathcal G(0)}\mathring\varepsilon\mathring f\,dz+\int_0^T\iint_{\mathcal G(s)}\frac{d\varepsilon}{ds}f\,dz\,ds .$$
In the last integral insert (3.5). Pairs with both particles in $\mathcal G(s)$ cancel by antisymmetry. In the remaining pairs the partner has the same $r<R$ and $\tilde w\le0$, so $\tilde u\le0<u$ and the integrand of (3.5) is $\leq 0$. So the last term is $\le0$. As $\varepsilon>0$, the energy that has crossed $R$ outward before time $T$ is at most the left side, hence at most $\iint_{\mathcal G(0)}\mathring\varepsilon\mathring f\,dz$. After an inward crossing of $R\le3M'$ the particle moves inward for ever by Lemma 4.1(a). (4.4) follows from (3.7). $\square$

### 4.3 The energy exchange along one trajectory is almost a total derivative

A single particle can meet other particles at arbitrarily large relative momentum, and the density $\rho$ is not bounded pointwise by the conserved quantities uniformly in time. The exchange along a trajectory can nevertheless be controlled: up to small terms it is a total time derivative of quantities that are small at all times.

Use the rapidity $\theta$: with $\nu=\sqrt{1+L/r^2}$ write $w=\nu\sinh\theta$, so $\langle v\rangle=\nu\cosh\theta$ and $u=\tanh\theta$. From (1.1)–(1.3) (check I4)
$$\dot\theta=4\pi re^{\mu+\lambda}\int\tilde f\,\langle\tilde v\rangle\,\tilde u\,(u-\tilde u)\,d\tilde v-B(t,r,L). \tag{4.5}$$
For a trajectory $(r(t),\theta(t),L)$ with local energy $\varepsilon(t)$ consider the radial momentum, the energy and the total smooth force of the matter outside the moving sphere of radius $r(t)$:
$$\Pi(t)=\iint_{\tilde r>r(t)}\tilde q\tilde f\,d\tilde z,\qquad \mathcal E(t)=\iint_{\tilde r>r(t)}\tilde\varepsilon\tilde f\,d\tilde z=M_{ADM}-m(t,r(t)),\qquad \mathcal F(t)=\iint_{\tilde r>r(t)}\tilde F\tilde f\,d\tilde z ,$$
where $\tilde F$ is the term $F$ in (3.6) for the particle $\tilde z$.

**Lemma 4.3.** Along every characteristic, with $B$ and $m$ taken at $(t,r(t))$,
$$\dot\theta=-B-\frac{\dot\Pi-\mathcal F}r,\qquad\qquad \frac{d}{dt}\ln\varepsilon=\frac{\dot{\mathcal E}}{r-2m}-\frac ur\,(\dot\Pi-\mathcal F). \tag{4.6}$$
As long as $r(t)>2M_{ADM}$ let
$$\hat\theta:=\theta+\frac\Pi r,\qquad \beta:=\frac12\ln\frac{r-2m}{r-2M_{ADM}}-\ln\frac{\cosh\hat\theta}{\cosh\theta} .$$
Then
$$\frac{d\hat\theta}{dt}=-B+\frac{\mathcal F}r-\frac{\Pi\dot r}{r^2},\qquad \frac{d}{dt}\big(\ln\varepsilon-\beta\big)=\frac{\dot r\,\mathcal E}{(r-2m)(r-2M_{ADM})}+(\tanh\hat\theta-\tanh\theta)\frac{d\hat\theta}{dt}+u\Big(\frac{\mathcal F}r-\frac{\Pi\dot r}{r^2}\Big). \tag{4.7}$$

*Proof.* A particle at radius $r(t)$ enters the region $\{\tilde r>r(t)\}$ with the relative velocity $\frac{d\tilde r}{dt}-\dot r=e^{\mu-\lambda}(\tilde u-u)$ (and leaves it if this is negative). By (3.5), (3.6) and antisymmetry, the exchange among the particles in $\{\tilde r>r(t)\}$ does not change $\mathcal E$ and changes $\Pi$ only through $F$. On the sphere $\tilde r=r(t)$ we have $\tilde q=e^\lambda\langle\tilde v\rangle\tilde u$, $\tilde\varepsilon=e^{-\lambda}\langle\tilde v\rangle$ and $4\pi^2e^{\mu-\lambda}d\tilde q\,d\tilde L=4\pi r^2e^\mu d\tilde v$. Therefore
$$\dot\Pi=\mathcal F+4\pi r^2e^{\mu+\lambda}\int\tilde f\langle\tilde v\rangle\tilde u(\tilde u-u)\,d\tilde v,\qquad \dot{\mathcal E}=4\pi r^2e^{\mu-\lambda}\int\tilde f\langle\tilde v\rangle(\tilde u-u)\,d\tilde v. \tag{4.8}$$
(In terms of moments, $\dot\Pi-\mathcal F=4\pi r^2e^{\mu+\lambda}(p-uj)$ and $\dot{\mathcal E}=4\pi r^2e^{\mu-\lambda}(j-u\rho)$ at $r=r(t)$. The differentiation is justified because by Proposition 2.2, for almost every $L$, $f$ is Lipschitz continuous in $(t,r,q)$ with compact support, with bounds that are integrable in $L$, and satisfies $\partial_tf+\partial_r(\partial_qHf)-\partial_q(\partial_rHf)=0$ almost everywhere; as the right sides of (4.8) are continuous in $t$, $\Pi$ and $\mathcal E$ are $C^1$. The second formula also follows directly from (1.2) and (3.2).) The first formula turns (4.5) into the first equation in (4.6). Since $(\tilde u-u)(1-u\tilde u)=(\tilde u-u)-u\,\tilde u(\tilde u-u)$, (3.5) gives
$$\frac{d}{dt}\ln\varepsilon=4\pi re^{\mu+\lambda}\int\tilde f\langle\tilde v\rangle\big[(\tilde u-u)-u\,\tilde u(\tilde u-u)\big]d\tilde v=\frac{e^{2\lambda}}r\,\dot{\mathcal E}-\frac ur\,(\dot\Pi-\mathcal F),$$
and $e^{2\lambda}/r=1/(r-2m)$. This is (4.6), and the first equation in (4.7) follows. As $m=M_{ADM}-\mathcal E$ along the trajectory,
$$\frac d{dt}\,\frac12\ln\frac{r-2m}{r-2M_{ADM}}=\frac{\dot{\mathcal E}}{r-2m}-\frac{\dot r\,\mathcal E}{(r-2m)(r-2M_{ADM})},$$
$$\frac d{dt}\ln\frac{\cosh\hat\theta}{\cosh\theta}=(\tanh\hat\theta-\tanh\theta)\frac{d\hat\theta}{dt}+u\Big(\frac{d\hat\theta}{dt}-\dot\theta\Big)=(\tanh\hat\theta-\tanh\theta)\frac{d\hat\theta}{dt}+\frac ur\dot\Pi-\frac{u\Pi\dot r}{r^2} .$$
Subtract the first and add the second to (4.6). $\square$

The right side of (4.7) contains no density at the position of the particle. Every term is an integral over all matter outside the sphere, and these integrals are $O(\eta)$ at all times.

### 4.4 Transit from the barrier to $r=\frac52M$

**Lemma 4.4.** Let $\eta+|M'-M|\le M\min\{\frac1{100},\frac{b_*}8\}$. Let a good particle reach $r=a_L$ at time $t_0$, and let $t_b\in(t_0,\infty]$ be the time when it reaches $r=r_b$ ($t_b=\infty$ if it never does). Then for all finite $t\in[t_0,t_b]$
$$|\ln\varepsilon(t)-\ln\varepsilon(t_0)|\le\frac{12\,\eta}M,\qquad \ln\varepsilon(t)\ \ge\ \ln\big(E^0+\tfrac34g\big)-\frac{14}M\big(\eta+|M'-M|\big). \tag{4.9}$$
Consequently, for these $t$,
$$\varepsilon(t)\ge E^0+\tfrac12g\ \text{ if }\ \eta+|M'-M|\le\tfrac{gM}{56},\qquad \varepsilon(t)\ge E^0+\tfrac58g\ \text{ if }\ \eta+|M'-M|\le\tfrac{gM}{112}. \tag{4.10}$$

*Proof.* Let $M=1$. By the consequence of Lemma 4.1, $w<0$ on $[t_0,t_b]$. So $\theta<0$, $\dot r<0$ and $\frac52\le r\le a_L<6$ there. We use $2m\le2M_{ADM}\le2.02$.

*The integrals over the outside.* For $\tilde r\ge r(t)$ we have $|\tilde q|\le e^{\lambda}\langle\tilde v\rangle=e^{2\lambda}\tilde\varepsilon\le\frac{\tilde r}{\tilde r-2.02}\tilde\varepsilon$. By (3.6) (check I10)
$$\frac F\varepsilon=e^{\mu+\lambda}\Big[-\frac{m\,(1+u^2)}{r(r-2m)}+\frac1r\cdot\frac{L/r^2}{\langle v\rangle^2}\Big],\qquad\frac{L/r^2}{\langle v\rangle^2}\le1,\qquad e^{\mu+\lambda}\le1 .$$
All these bounds decrease in $\tilde r$. So, with $s(r):=\max\big\{\frac{2.02}{r(r-2.02)},\frac1r\big\}$ and at $r=r(t)$,
$$0\le\mathcal E\le\eta,\qquad \frac{|\Pi|}r\le\frac\eta{r-2.02},\qquad|\mathcal F|\le s(r)\,\eta,\qquad\mathcal F\le\frac\eta r. \tag{4.11}$$
In particular $\frac{|\Pi|}r\le2.09\,\eta\le0.021$, and $\frac{|\Pi|}r\le1.37\,\eta$ at $t_0$, where $r=a_L\ge\frac{11}4$.

*$\hat\theta$ is almost monotone.* By (4.2) and (4.11), $\frac{\mathcal F}r\le\frac\eta{r^2}\le0.16\cdot\frac{b_*}8\le\frac{b_*}{12}\le B$, so $\frac{d\hat\theta}{dt}\le\frac{|\Pi\dot r|}{r^2}$ by (4.7). Hence $\int_{t_0}^{t_b}\big(\frac{d\hat\theta}{dt}\big)_+dt\le\eta\int_{5/2}^6\frac{dr}{r(r-2.02)}\le0.62\,\eta$. As $\tanh\hat\theta(t_0)\le1.37\,\eta$ and $\tanh\hat\theta>-1$, the total variation of $\tanh\hat\theta$ on $[t_0,t]$ is at most $1+1.37\,\eta+2\cdot0.62\,\eta\le1.03$.

*Integration of (4.7) from $t_0$ to $t$.* The four terms on the right side contribute at most the following.

1. $\eta\int_{5/2}^6\frac{dr}{(r-2.02)^2}\le1.84\,\eta$.
2. Since $\cosh\xi\ge e^{-|\xi-\hat\theta|}\cosh\hat\theta$, we have $|\tanh\hat\theta-\tanh\theta|\le\frac{|\Pi|}re^{2|\Pi|/r}\cosh^{-2}\hat\theta$. So $\int|\tanh\hat\theta-\tanh\theta|\,\big|\frac{d\hat\theta}{dt}\big|dt\le2.09\,\eta\cdot e^{0.042}\cdot1.03\le2.25\,\eta$.
3. $|u|\,dt=e^{\lambda-\mu}|dr|$ and $e^{\lambda-\mu}=e^{-(\mu+\lambda)}e^{2\lambda}\le e^{2\eta/(r-2.02)}\frac r{r-2.02}$. So $\int\frac{|u\mathcal F|}rdt\le e^{0.042}\,\eta\int_{5/2}^6\frac{s(r)}{r-2.02}dr\le1.31\,\eta$.
4. $\int\frac{|u\Pi\dot r|}{r^2}dt\le0.62\,\eta$.

The first part of $\beta$ lies between $0$ and $\frac{\mathcal E}{r-2M_{ADM}}\le2.09\,\eta$. The second part is at most $|\hat\theta-\theta|=\frac{|\Pi|}r$ in modulus. So $|\beta(t)-\beta(t_0)|\le(2.09+2.09+1.37)\,\eta=5.55\,\eta$. The sum is at most $11.6\,\eta$. This proves the first part of (4.9).

*At $t_0$.* $m\le M_{ADM}\le1+\eta+|M'-M|$ and $\frac{\partial}{\partial m}\frac12\ln(1-\frac{2m}r)=-\frac1{r-2m}$, so by (1.6)
$$\ln\varepsilon(t_0)\ \ge\ \tfrac12\ln\Big(1-\frac{2m}{a_L}\Big)+\tfrac12\ln\Big(1+\frac L{a_L^2}\Big)\ \ge\ \ln\Psi_L(a_L)-\frac{\eta+|M'-M|}{a_L-2.02}\ \ge\ \ln\big(E^0+\tfrac34g\big)-1.37\,(\eta+|M'-M|).$$
This gives the second part of (4.9). For (4.10) use $\ln\frac ab\ge\frac{a-b}a$ and $E^0+\frac34g<1$. $\square$

(All integrals are elementary; the numbers are recomputed in `check_transit_constants.py`. They play no role beyond fixing the constants $12$ and $14$.)

---

## 5. Proof of Theorem A and of Corollary 1.2

Let (1.8) hold. By the definition of $\eta_0$ Lemmas 4.1(b), 4.2 and 4.4 apply. By the definition of $R_*$, $\big(1-\frac{2M_{ADM}}{R_*}\big)^{1/2}\ge\big(1-\frac{2.02M}{R_*}\big)^{1/2}\ge E^0+\frac g2$.

*Partition.* Fix $t\ge0$. By the consequence of Lemma 4.1 each good particle is at time $t$ in exactly one of the following states (note $R_*\ge6M>a_L$).

1. **Lost:** $r(t)\le r_b$. It crossed $r_b$ inward, exactly once, with crossing energy $\varepsilon\ge E^0+\frac g2$ (Lemma 4.4), and contributes this energy to $\mathrm{In}_{r_b}(t)$.
2. **In transit:** $r_b<r(t)\le a_L$. Then $\varepsilon(t)\ge E^0+\frac g2$ (Lemma 4.4).
3. **Far:** $r(t)>R_*$. Then $\varepsilon(t)\ge\sqrt{1-2m/r}\ge E^0+\frac g2$.
4. **In the well:** $a_L<r(t)\le R_*$. As at the end of the proof of Lemma 4.4, $\ln\varepsilon(t)\ge\ln\Psi_L(r)-1.37\,\eta_0/M$. On $[a_L,\infty)$ $\Psi_L\ge\min\{\Psi_L(a_L),\Psi_L(r_L)\}\geq e_{\min}$, by (1.6) and $\Psi_L(r_L)\ge\Psi_{L_0}(r_{L_0})=e_{\min}$. So $\varepsilon(t)\ge e_{\min}(1-\frac{1.37}{56}g)\ge e_{\min}-0.025\,g$.

Let $N_{well}(t)$ be the number of good particles in state 4. The foreign particles have positive energy. By (3.3) and Lemma 4.2 (with $R=r_b<3M'$)
$$\eta=[m(t,r_b)-M']+\iint_{r>r_b}\varepsilon f\,dz\ \ge\ \mathrm{In}_{r_b}(t)+\iint_{r>r_b,\ good}\varepsilon f\,dz$$
$$\ge\ \big(E^0+\tfrac g2\big)(N_g-N_{well})+(e_{\min}-0.025\,g)\,N_{well}. \tag{5.1}$$
With the second condition in (1.8) it follows that
$$N_{well}(t)\ \ge\ \frac{(E^0+\frac g2)N_g-\eta}{E^0-e_{\min}+0.525\,g}\ \ge\ \frac{\frac g4\,N_g}{E^0-e_{\min}+0.525\,g}\ \ge\ \zeta_0N_g\qquad\text{for all }t\ge0. \tag{5.2}$$
Each of these particles has $\varepsilon\ge e_{\min}-0.025\,g\ge0.9$, because $e_{\min}>\sqrt{8/9}$, the value of $\Psi_L(r_L)$ at $L=12M^2$ (innermost stable circular orbit), and $g<1-e_{\min}$. The mass statement follows from (3.3), since $a_L>\frac{11}4M$.

*A fixed set of bound particles.* For $n\in\mathbb N$ let $A_n$ be the set of good particles that are in state 4 at time $t=n$, regarded as a subset of the phase space at $t=0$ with the finite measure $\mathring f\,dz$. All $A_n$ have measure at least $\zeta_0N_g$, so $\limsup_nA_n=\bigcap_k\bigcup_{n\ge k}A_n$ has measure at least $\zeta_0N_g$. A particle in this set is in $I_*$ at arbitrarily late times. So it is never lost, i.e. never enters $\{r\le r_b\}$. $\square$

*Proof of Corollary 1.2.* On the support of $f^\delta$, $\varepsilon=e^{-\lambda_0}\langle v\rangle=E/\kappa(r)\le E^\delta/\kappa_b=E^0$. So by (3.3)
$$M^\delta\le E^0N^\delta . \tag{5.3}$$
Let $\mathfrak q$ be the integral in (1.9). In the variables $(r,w,L)$ the matter energy contains no metric factor: $\eta=\iint\langle v\rangle\mathring f\,dx\,dv$ and $M^\delta=\iint\langle v\rangle f^\delta\,dx\,dv$. Hence $\eta\le M^\delta+\mathfrak q$, and $\eta+|M'-M|\le\big(\frac12+\frac g{32}+\frac14\big)\eta_0\le\eta_0$. In the same way $|\mathring m-m_0|\le|M'-M|+\mathfrak q\le0.26\,\eta_0$ for all $r$.

The number of particles in a set is the integral of $e^{\lambda}f\,dx\,dv$. All particles of the shell are good, and on their support $r>4M$, so $e^{\mathring\lambda-\lambda_0}\ge1-\frac{|\mathring m-m_0|}{(4-2.02)M}\ge1-0.003\,g$. For $r>a_L$ we have $e^{\mathring\lambda}\le\big(1-\frac{2.02}{2.75}\big)^{-1/2}\le2$. Therefore
$$N_g\ \ge\ \iint_{L\in K,\,r>a_L}e^{\mathring\lambda}f^\delta\,dx\,dv-2\mathfrak q\ \ge\ (1-0.003\,g)N^\delta-\tfrac g8M^\delta\ \ge\ (1-0.13\,g)N^\delta\ \ge\ 0.9\,N^\delta .$$
Since $E^0+\frac g4<1$, this and (5.3) give $(E^0+\frac g4)N_g\ge(E^0+0.12\,g)N^\delta\ge M^\delta+\frac g{16}M^\delta\ge M^\delta+\mathfrak q\ge\eta$. So (1.8) holds, and Theorem A gives the mass bound $0.9\,\zeta_0N_g\ge0.81\,\zeta_0N^\delta\ge0.8\,\zeta_0M^\delta$. $\square$

---

## 6. Proof of Theorem B

### 6.1 Preliminaries on the shell

Let $\varphi_\delta(E,L)=\delta\Phi(1-E/E^\delta)(L-L_0)_+^l$. The function
$$h_0(r,q,L)=e^{\mu_0(r)}\sqrt{1+e^{-2\lambda_0(r)}q^2+L/r^2}$$
is the particle energy in the shell metric in canonical coordinates, so $f_0=\varphi_\delta(h_0,L)$ for $r>s_{L_0}$. In this section all distribution functions are regarded as functions of $z=(r,q,L)$ with the fixed measure $dz=4\pi^2dr\,dq\,dL$.

**Lemma 6.1.** For $0<\delta\le\delta_2$, with constants independent of $\delta$: $c\,\delta\le M^\delta\le C\delta$, $\sup_r|y^\delta-y^0|\le C\delta$ and $\frac12\le1-C\delta\le\kappa_b\le1$. (Here only ($\Phi$1) and ($\Phi$3) are used.) On the support of $f_0$, $1-h_0/E^\delta\in[0,\alpha_*]$. If ($\Phi$4) holds, then for $L\in K$, $L>L_0$ and $r>a_L$:
$$f_0(z)=0\ \Longrightarrow\ h_0(z)\ge E^\delta. \tag{6.1}$$

*Proof.* $\rho^\delta=\delta G(r,y^\delta)$ on $r>s_{L_0}$ (GRS (2.13)) and $G$ is nondecreasing in $y$ (GRS (2.3)), so by (1.5) $M^\delta\le\delta\,4\pi\int_J r^2G(r,y^0(r))dr$. In the same way $p^\delta\le C\delta$ ($H$ in GRS (2.4) is nondecreasing in $y$ as well). Then $|y^\delta-y^0|\le C\delta$ from the integral form of GRS (2.11), and $M^\delta/\delta\to4\pi\int_J r^2G(r,y^0)dr>0$, because $G$ is continuous in $y$. $-\ln\kappa_b=\int4\pi re^{2\lambda_0}(\rho^\delta+p^\delta)dr\le CM^\delta$. For $r>s_{L_0}$, $L>L_0$, (b) in 1.2 gives $h_0/E^\delta\ge\Psi_{L_0}(r)/E^0\ge e_{\min}/E^0$. For (6.1): if $r>s_{L_0}$ then $f_0=0$ means $\Phi(1-h_0/E^\delta)=0$, and since $1-h_0/E^\delta\le\alpha_*$ and $\Phi>0$ on $(0,\alpha_*]$ this means $h_0\ge E^\delta$. If $a_L<r\le s_{L_0}$ then $f_0=0$ and $h_0\ge\frac{E^\delta}{E^0}\Psi_L(r)$; on $[a_L,s_L]$ $\Psi_L\ge\Psi_L(a_L)>E^0$ by (1.6), and on $[s_L,s_{L_0}]$, where $\Psi_L$ is decreasing, $\Psi_L(r)\ge\Psi_L(s_{L_0})\ge\Psi_{L_0}(s_{L_0})>E^0$. $\square$

### 6.2 The exact energy identity

Write the local energy as a function of canonical coordinates and of the mass,
$$e(r,q,L;m)=\sqrt x\,\sqrt{1+xq^2+L/r^2},\qquad x=1-\frac{2m}r ,$$
so $\varepsilon=e(r,q,L;m(t,r))$ and $h_0=\kappa(r)\,e(r,q,L;m_0(r))$. With $\nu^2=1+L/r^2$ (checks I6)
$$\partial_me=-\frac{\nu^2+2xq^2}{r\,e},\qquad \partial_m^2e=-\frac{\nu^4}{r^2e^3}, \tag{6.2}$$
$$|\partial_m\ln e|=\frac{\nu^2+2xq^2}{rx(\nu^2+xq^2)}\le\frac2{rx},\qquad |\partial_m^2e|\le\frac{e}{r^2x^2} . \tag{6.3}$$

**Lemma 6.2.** Let $\Delta(t,r)=m(t,r)-m_0(r)$, so $\Delta(t,r)\to\Delta_\infty$ as $r\to\infty$. For all $t\ge0$ and $r_1\ge r_b$
$$\Delta_\infty-\kappa(r_1)\Delta(t,r_1)=\iint_{r>r_1}h_0\,(f-f_0)\,dz+\mathrm{Rem}(t;r_1), \tag{6.4}$$
$$\mathrm{Rem}(t;r_1)=\iint_{r>r_1}\kappa\Big[\Delta\,(f-f_0)\,\partial_me(m_0)+\tfrac12\Delta^2f\,\partial_m^2e(\xi)\Big]dz ,$$
with $\xi=\xi(z)$ between $m_0(r)$ and $m(t,r)$.

*Proof.* $m'=4\pi^2\iint e(m)f\,dq\,dL$ and $m_0'=4\pi^2\iint e(m_0)f_0\,dq\,dL$. By Taylor's formula
$$\Delta'=4\pi^2\iint\Big[e(m_0)(f-f_0)+\Delta\,\partial_me(m_0)f_0+\Delta\,\partial_me(m_0)(f-f_0)+\tfrac12\Delta^2\partial^2_me(\xi)f\Big]dq\,dL .$$
By (6.2) with $e=\sqrt x\langle v\rangle$, $xq^2=w^2$, $dq=e^{\lambda_0}dw$: $4\pi^2\iint\partial_me(m_0)f_0\,dq\,dL=-4\pi re^{2\lambda_0}(\rho^\delta+p^\delta)=-(\mu_0+\lambda_0)'=-\kappa'/\kappa$. So $(\kappa\Delta)'$ equals $\kappa$ times the sum of the first, third and fourth terms. Integrate from $r_1$ to $\infty$, where $\kappa\to1$, $\Delta\to\Delta_\infty$, and use $\kappa e(m_0)=h_0$. $\square$

**Remainder estimate.** Let $|\Delta|_\infty:=\sup_{r\ge r_b}|\Delta(t,r)|$. For $r\ge r_b$ and for all masses between $m_0$ and $m$ we have $x\ge0.18$ (small $\delta$, $\eta$). By (6.3), $\kappa|\partial_me(m_0)|\le Ch_0$. Integrating the first inequality in (6.3) with respect to $m$ shows that $e(m_0)$, $e(\xi)$ and $e(m)$ are comparable, so $|\partial_m^2e(\xi)|\le Ce(m)$. Hence by (3.3)
$$|\mathrm{Rem}(t;r_1)|\le C\big(|\Delta|_\infty\mathcal N+|\Delta|^2_\infty\eta\big). \tag{6.5}$$
Since $\kappa\ge\frac12$, (6.4) gives $|\Delta|_\infty\le2|\Delta_\infty|+2\mathcal N+C|\Delta|_\infty(\mathcal N+|\Delta|_\infty\eta)$. As $\mathcal N\le C(\eta+M^\delta)$ (because $h_0\le e(m_0)\le Ce(m)$, and by (3.3)) and $|\Delta|_\infty\le|M'-M|+\eta+M^\delta$ are small, the last term is absorbed:
$$|\Delta|_\infty\le C(|\Delta_\infty|+\mathcal N),\qquad|\mathrm{Rem}(t;r_1)|\le C(|\Delta_\infty|+\mathcal N)^2. \tag{6.5'}$$

### 6.3 The Casimir function and the distance

For $L\in K$, $L>L_0$, let $E_m(L)=\min\{E^\delta,\inf_{r\ge s_L}e^{\mu_0(r)}\sqrt{1+L/r^2}\}$ and $f_{\max}(L)=\varphi_\delta(E_m(L),L)$. On $[s_L,\infty)$ we have $\Psi_L\ge\Psi_L(r_L)\ge e_{\min}$, so by (b) in 1.2 $E_m(L)/E^\delta\ge e_{\min}/E^0$ and $1-E_m(L)/E^\delta\in[0,\alpha_*]$. By ($\Phi$4) $\varphi_\delta(\cdot,L)$ is a continuous strictly decreasing bijection from $[E_m(L),E^\delta]$ onto $[0,f_{\max}(L)]$, with Lipschitz constant at most
$$A(L):=\delta K_2\max\{1,(L-L_0)^l\},\qquad K_2:=\frac{2}{E^0}\,\mathrm{Lip}(\Phi|_{[0,\alpha_*]}).$$
Define $\mathcal C(\cdot,L)\in C^1([0,\infty))$ by $\mathcal C(0,L)=0$ and
$$\partial_f\mathcal C(f,L)=\begin{cases}-\big(\varphi_\delta(\cdot,L)\big)^{-1}(f),&0\le f\le f_{\max}(L),\\-E_m(L)+\min\Big\{\dfrac{f-f_{\max}(L)}{A(L)},\,1\Big\},&f>f_{\max}(L).\end{cases}$$
(If $L\in K$ is larger than all $L$ in the shell, then $E_m(L)=E^\delta$, $f_{\max}(L)=0$, and only the second line is used.) Set $\mathcal C(\cdot,L)=0$ for $L\notin K$ (or $L=L_0$). Then $\partial_f\mathcal C(\cdot,L)$ is nondecreasing with values in $[-E^\delta,1]$. Hence
$$|\mathcal C(b,L)-\mathcal C(a,L)|\le|b-a|,\qquad \mathcal C(f,L)\ge-E^\delta f, \tag{6.6a}$$
and for $0\le a\le f_{\max}(L)$, $b\ge0$
$$\mathcal C(b,L)\ \ge\ \mathcal C(a,L)+\partial_f\mathcal C(a,L)(b-a)+\tfrac12\min\Big\{\frac{(b-a)^2}{A(L)},\,|b-a|\Big\}. \tag{6.6b}$$
(For $s>a$, $\partial_f\mathcal C(s)-\partial_f\mathcal C(a)\ge\min\{\frac{s-a}{A},1\}$: for $s\le f_{\max}$ this is the Lipschitz bound for $\varphi_\delta$, and for $s>f_{\max}$ the difference is at least $\frac{f_{\max}-a}A+\min\{\frac{s-f_{\max}}A,1\}$. For $s<a$, $\partial_f\mathcal C(a)-\partial_f\mathcal C(s)\ge\frac{a-s}A$. Integrate from $a$ to $b$, and use $\int_0^y\min\{\frac sA,1\}ds\ge\frac12\min\{\frac{y^2}A,y\}$.)

Split $f(t)=f^g(t)+f^b(t)$ into good and foreign particles (disjoint supports, each transported by the flow). The **energy–Casimir distance** is
$$D(t):=\iint_{r>r_b}\Big[\mathcal C(f^g,L)-\mathcal C(f_0,L)+h_0\,(f-f_0)\Big]dz . \tag{6.6c}$$

**Lemma 6.3 (coercivity).** For small $\delta$ and $\eta+|M'-M|$ the integrand of (6.6c) is, at every time and for almost every $z$ with $r>r_b$, at least
$$\tfrac12\min\Big\{\frac{(f^g-f_0)^2}{A(L)},|f^g-f_0|\Big\}\mathbf 1_{L\in K}+(h_0-E^\delta)_+f^g+h_0f^b\ \ge0,\qquad\text{and }h_0-E^\delta\ge\tfrac12\kappa_bg\ \text{ where } f^g>0,\ r\le a_L. \tag{6.7}$$
Moreover
$$\mathcal N(t)\le C\big(\sqrt{\delta D(t)}+D(t)\big),\qquad D(0)\le3\,\mathcal N(0). \tag{6.8}$$

*Proof.* If $L\notin K$ then $f_0=f^g=0$ and the integrand is $h_0f^b$. Let $L\in K$.

*$r>a_L$, $f_0>0$.* Then $r>s_{L_0}$, $h_0\in[E_m(L),E^\delta)$, $f_0\le f_{\max}(L)$ and $\partial_f\mathcal C(f_0,L)=-h_0$. (6.6b) with $a=f_0$, $b=f^g$ gives the bound, as $f=f^g+f^b$.

*$r>a_L$, $f_0=0$.* Then $h_0\ge E^\delta$ by (6.1), and (6.6b) with $a=0$, $b=f^g$ gives $\mathcal C(f^g)+h_0f^g\ge(h_0-E^\delta)f^g+\frac12\min\{\frac{(f^g)^2}{A},f^g\}$.

*$r_b<r\le a_L$.* Here $f_0=0$. If $f^g(t,z)>0$, the particle at $z$ is in transit, and $\varepsilon(t)=e(z;m(t,r))\ge E^0+\frac58g$ by Lemma 4.4. (The canonical coordinates $z=(r,q,L)$ of the particle at time $t$ contain $q=e^{\lambda(t,r)}w$, so $e(z;m(t,r))$ is its local energy.) By (6.3), $e(z;m_0)\ge\exp(-C|\Delta|_\infty)\,e(z;m)\ge E^0+\frac12g$ as soon as $C|\Delta|_\infty\le\frac{g}{8(E^0+g)}$, which holds for small $\delta$ and $\eta+|M'-M|$. So $h_0=\kappa e(m_0)\ge\kappa_b(E^0+\frac12g)=E^\delta+\frac12\kappa_bg$. Conclude as before.

*(6.8), first part.* Let $\gamma=g/4$, so $E^\delta+\gamma\le E^0+\frac g4\leq 1-\frac34 g$. Where $h_0\ge E^\delta+\gamma$ and $L\in K$, $f_0=0$ and $h_0f^g\le(1+\frac{1}\gamma)(h_0-E^\delta)f^g$. Where $r\le a_L$ and $f^g>0$, the same holds with $\gamma$ replaced by $\frac12\kappa_bg$. The remaining set $\mathcal S=\{L\in K,\ r>a_L,\ h_0<E^\delta+\gamma\}$ is bounded uniformly in $\delta$: there $1-\frac34g>e^{\mu_0(r)}\ge\kappa_b\sqrt{1-2M/r}$ by (b) in 1.2 with $L=0$, and $\kappa_b\ge1-\frac12g$ for small $\delta$, so $r$ is bounded, and then $q$ is bounded. As $l>-\frac12$, $\iint_{\mathcal S}A(L)\,dz\le C\delta$. Let $\mathcal S_1$ be the part of $\mathcal S$ where $|f^g-f_0|\le A(L)$. By the Cauchy–Schwarz inequality
$$\iint_{\mathcal S}h_0|f^g-f_0|\,dz\le C\Big(\iint_{\mathcal S}A\,dz\Big)^{1/2}\Big(\iint_{\mathcal S_1}\frac{(f^g-f_0)^2}{A}dz\Big)^{1/2}+C\iint_{\mathcal S\setminus\mathcal S_1}|f^g-f_0|\,dz\le C\big(\sqrt{\delta D}+D\big).$$
Finally $\iint_{r>r_b}h_0f^b\,dz\le D$.

*(6.8), second part.* Let $t=0$. Where $L\in K$ and $r>a_L$, all particles are good, so the integrand of (6.6c) is $\int_{f_0}^{\mathring f}(\partial_f\mathcal C(s,L)+h_0)\,ds\le(1+h_0)|\mathring f-f_0|\le3h_0|\mathring f-f_0|$. Here we used $h_0\ge\kappa_b\Psi_L\ge\kappa_be_{\min}\ge\frac12$ for small $\delta$, which follows from (b) in 1.2 and $\Psi_L\ge e_{\min}$ on $[a_L,\infty)$ (Section 5, state 4). At all other $z$ with $r>r_b$ we have $f_0=0$, all particles are foreign, and the integrand is $h_0\mathring f=h_0|\mathring f-f_0|$. $\square$

### 6.4 The main inequality

**Lemma 6.4.** Let $\omega$ be the total local energy that leaves $\{r<r_b\}$ outward during $[0,\infty)$; $\omega\le\mathring m(r_b)-M'$ by Lemma 4.2. For all $t\ge0$
$$D(t)+\tfrac12\kappa_bg\,N_{lost}(t)\ \le\ D(0)+\kappa_b\omega+\mathrm{Rem}(0;r_b)-\mathrm{Rem}(t;r_b). \tag{6.9}$$

*Proof.* The integral of $\mathcal C(f^g,L)$ over the whole phase space is conserved, and at $t=0$ all good particles are in $r>a_L>r_b$. By (6.6a)
$$\iint_{r>r_b}\mathcal C(f^g(t),L)dz-\iint_{r>r_b}\mathcal C(\mathring f^g,L)dz=-\iint_{r\le r_b}\mathcal C(f^g(t),L)dz\le E^\delta N_{lost}(t):$$
*each lost particle releases at most $E^\delta$.* Subtract (6.4) at time $0$ from (6.4) at time $t$, $r_1=r_b$; $\Delta_\infty$ cancels:
$$\iint_{r>r_b}h_0(f(t)-\mathring f)\,dz=-\kappa_b\big[m(t,r_b)-\mathring m(r_b)\big]+\mathrm{Rem}(0;r_b)-\mathrm{Rem}(t;r_b).$$
By (3.7), $m(t,r_b)-\mathring m(r_b)\ge\mathrm{In}_{r_b}(t)-\omega\ge(E^0+\frac g2)N_{lost}(t)-\omega$, since every lost good particle has crossed $r_b$ with energy at least $E^0+\frac g2$ (Lemma 4.4), and the inflow of foreign particles is nonnegative: *each lost particle costs at least $\kappa_b(E^0+\frac g2)=E^\delta+\frac12\kappa_bg$.* Add the two. $\square$

So the flux of matter into the black hole enters the energy–Casimir balance with a sign that only helps: every good particle that falls in *lowers* $D+\mathrm{Rem}$ by at least $\frac12\kappa_bg$, and every foreign particle that falls in lowers it too. This is the point where the barrier is used, and it is what fails if one only looks at conserved quantities (Section 3.4).

### 6.5 Proof of Theorem B

*Smallness conditions.* The constants $C$, $C_3$ are fixed first; $\delta_B$ and $c_0$ are then chosen such that the following holds. (i) $c_0\le M\min\{\frac1{100},\frac{b_*}8,\frac g{112}\}$, so that Lemmas 4.1, 4.2 and 4.4 apply, with the second bound in (4.10). (ii) $\delta_B\le1$, and for $\delta\le\delta_B$ Lemma 6.1 holds, $M^\delta\le\frac M{100}$ and $\kappa_b\ge1-\frac12g$ (used in (6.5) and in the proof of (6.8)). (iii) The term with $C|\Delta|_\infty$ can be absorbed before (6.5'), and $C|\Delta|_\infty\le\frac g{8(E^0+g)}$ in the proof of Lemma 6.3. Both hold for all $t\ge0$ if $c_0$ and $\delta_B$ are small, because $|\Delta|_\infty\le|M'-M|+\eta+M^\delta$ and $\mathcal N\le C(\eta+M^\delta)$ follow from the conservation of $M_{ADM}$ alone. (iv) $C_3\delta+C_3D(t)\le\frac12$ for all $t\ge0$; this will follow from the rough bound below.

By (6.5') and (6.8), $|\mathrm{Rem}(t;r_b)|\le C_3\big(\Delta_\infty^2+\delta D(t)+D(t)^2\big)$ for all $t\ge0$.

*Rough bound.* As noted before (6.5'), $\mathcal N(t)\le C(\eta+M^\delta)\le C(\eta+\delta)$ for all $t$. So $D(0)\le C(\eta+\delta)$ by (6.8), and $|\mathrm{Rem}(t;r_b)|\le C(|M'-M|+\eta+\delta)$ by (6.5). With $\omega\le\eta$, (6.9) gives $D(t)\le C(|M'-M|+\eta+\delta)$ for all $t\ge0$. For $\delta_B$ and $c_0$ small, $C_3\delta+C_3D(t)\le\frac12$ for all $t\ge0$. (No continuity argument is needed.)

*Final bound.* Then $|\mathrm{Rem}(t;r_b)|\le C_3\Delta_\infty^2+\frac12D(t)$, also at $t=0$, and (6.9) with (6.8) yields
$$\tfrac12D(t)+\tfrac12\kappa_bg\,N_{lost}(t)\le\tfrac32D(0)+\omega+2C_3\Delta_\infty^2\le C\,\mathfrak d . \tag{6.10}$$
This is part 1, and with (6.8) the first half of part 2. Part 3 is (6.5'). Part 4: the mass in $J$ is $m(t,R^0_{\max})-m(t,R^0_{\min})=M^\delta+\Delta(t,R^0_{\max})-\Delta(t,R^0_{\min})$. The second half of part 2 follows from the next lemma, because $\delta|\Delta|_\infty\le C(\delta|\Delta_\infty|+\mathcal N)$ by (6.5'), and $\delta|\Delta_\infty|\le\delta\sqrt{\mathfrak d}\le\sqrt{\delta\mathfrak d}$. $\square$

**Lemma 6.5 (comparison at equal $w$).** Let $\mathcal W(t):=\iint_{r>r_b}\langle v\rangle|f(t)-f_0|\,dx\,dv$, where $f(t)$ and $f_0$ are compared at equal $(r,w,L)$. Then for all $t\ge0$
$$\mathcal W\le C\big(\mathcal N+\delta|\Delta|_\infty\big),\qquad\mathcal N\le C\big(\mathcal W+\delta|\Delta|_\infty\big).$$

*Proof.* Regard $f$ and $f_0$ as functions of $(r,w,L)$. At equal $z=(r,q,L)$ the difference is $f(r,e^{-\lambda}q,L)-f_0(r,e^{-\lambda_0}q,L)$, at equal $(r,w,L)$ with $w=e^{-\lambda}q$ it is $f(r,e^{-\lambda}q,L)-f_0(r,e^{-\lambda}q,L)$. On $r\ge r_b$ the functions $\mu_0,\lambda_0,\lambda$ are bounded, so the weights $h_0(r,q,L)$ and $\langle v\rangle$, and the measures $dz$ and $dx\,dv$, are comparable. It remains to bound
$$\iint_{r>r_b}\langle v\rangle\,\big|f_0(r,e^{-\lambda}q,L)-f_0(r,e^{-\lambda_0}q,L)\big|\,dz .$$
On the supports $\langle v\rangle\le C$. For fixed $(r,L)$, $f_0$ is an even function of $w$ and nonincreasing in $|w|$, by ($\Phi$4). So the difference has the same sign for all $q$, and the $q$-integral of its modulus is $|e^{\lambda}-e^{\lambda_0}|\int f_0(r,w,L)\,dw\le C|\Delta|_\infty\int f_0(r,w,L)\,dw$. The integral over $(r,L)$ is at most $C|\Delta|_\infty M^\delta\le C\delta|\Delta|_\infty$. $\square$

### 6.6 Proof of Corollary 1.3

Let $\mathfrak p\le c_1'\delta\le1$. In the variables $(r,w,L)$ the matter energy has no metric factor: $\mathring m(r)-M'$ is the integral of $\langle v\rangle\mathring f\,dx\,dv$ over the radii below $r$, and the same holds for the shell, which has no matter in $r\le r_b$. Hence
$$|\Delta_\infty|\le\mathfrak p,\qquad\sup_{r\ge r_b}|\mathring m-m_0|\le\mathfrak p,\qquad\mathring m(r_b)-M'\le\mathfrak p,\qquad\eta\le M^\delta+\mathfrak p\le C\delta .$$
By Lemma 6.5 at $t=0$, $\mathcal N(0)\le C(\mathfrak p+\delta\mathfrak p)\le C\mathfrak p$. So $\mathfrak d\le C\mathfrak p$, and $|M'-M|+\eta\le C\delta\le c_0$ for $\delta\le\delta_1$. Theorem B applies. Its parts 2 and 3 give the first claim for the region $r\ge r_b$. In $2M'<r\le r_b$ there is no matter of the shell and $m_0=M$. So the integral over this region is $m(t,r_b)-M'\le|\Delta(t,r_b)|+|M-M'|$, and $M'\le m(t,r)\le m(t,r_b)$ gives $|m(t,r)-M|\le\max\{|M'-M|,|\Delta(t,r_b)|\}$. By part 3 both have the bound claimed. By part 4 the mass in $J$ is at least $M^\delta-C(\sqrt{\delta\mathfrak p}+\mathfrak p)\ge M^\delta-C(\sqrt{c_1'}+c_1')\delta$, which is at least $\frac12M^\delta$ if $c_1'$ is small, because $M^\delta\ge c\delta$. $\square$

---

## 7. Data on other slices

Theorems A and B are stated for data on a slice $t=0$ of the Schwarzschild gauge, as in GRS. This section extends them to asymptotically flat slices that cross the future horizon, with matter near, on and behind it, and that may be curved in any way outside. The black hole mass of the data is then half the area radius of the outermost marginally trapped sphere on the slice. The only cited results are the extension principle of Dafermos–Rendall (gr-qc/0411075, "DR"), in the local form stated in 7.2, and, in 7.6 only, the local existence theorem for characteristic data in the same paper. Section 7.6 treats small perturbations on the remaining spherically symmetric, asymptotically flat Cauchy surfaces of the spacetime of the shell, those that pass through the bifurcation sphere or leave the exterior through the past horizon (Corollary 7.7).

### 7.1 Setting and statement

Let $\Sigma$ carry smooth, spherically symmetric, asymptotically flat initial data for EV with $f$ compactly supported. ($\Sigma$ may have one or two ends, or an inner boundary. In the last case the development is that of the interior of $\Sigma$, and the sphere $p_0$ of (H1) is an interior sphere. Only the part of $\Sigma$ outside $p_0$ will matter.) Let $\mathcal Q$ be the quotient of the maximal globally hyperbolic development (to the future and to the past) by $SO(3)$, with metric $-\Omega^2du\,dv$, where $u,v$ increase to the future and $\partial_v$ points towards the chosen end. Let $r$ be the area radius and $m$ the Hawking mass, $1-\frac{2m}r=-4\Omega^{-2}\partial_ur\,\partial_vr$. Assume:

(H1) *Going inwards from the end along $\Sigma$ there is a first sphere $p_0$ with $\partial_vr=0$, and $\partial_ur<0$ on the part $S$ of $\Sigma$ outside $p_0$.* So $p_0$ is the outermost marginally trapped sphere on $\Sigma$ (or a minimal sphere, if also $\partial_ur=0$ there, as for the time-symmetric slice of Schwarzschild). Put $M_0:=m(p_0)=\frac12r(p_0)$.

Let $f=0$ on $S\cap\{r\ge R_f\}$, $R_f\ge r_b$. By Birkhoff's theorem $S\cap\{r\geq R_f\}$ is a curve in the Schwarzschild exterior of mass $M_{ADM}$; of asymptotic flatness Theorem C uses only that this curve goes to spatial infinity, i.e. $t_{Schw}+r_*\to\infty$ and $t_{Schw}-r_*\to-\infty$ along it, where $r_*=r+2M_{ADM}\ln\big(\frac r{2M_{ADM}}-1\big)$. (A slice as in 1.1, with vacuum near $r=2M'$, can be deformed inside the vacuum region so that it crosses the future horizon. Then (H1) holds with $M_0=M'$.)

Let $Y_0$ be the sphere $r=r_b$ on $S$ and $M_b$ its Hawking mass. (It is unique if $2M_0<r_b$, see 7.2.) A particle is **good** if $L\in K$ and $r>a_L$ where it crosses $S$. $N_g$ is the number of good particles, $M':=M_0$ and $\eta:=M_{ADM}-M_0$. Let $\omega_0$ be the local energy (see (7.4)) of the particles on $S\cap\{r<r_b\}$ with $\dot r>0$; then $\omega_0\le M_b-M_0$. Finally, with the notation of Section 6, let
$$\mathfrak D:=\iint\mathcal C(f^g,L)\,dz-\iint\mathcal C(f_0,L)\,dz+(M_{ADM}-M-M^\delta)-\kappa_b(M_b-M) , $$
where the first integral is the sum of $\mathcal C(f,L)/f$ over the good particles, counted by number. (By conservation of $f$, $L$ and of the number of particles it can be computed on any slice.)

**Theorem C.** *If $2M_{ADM}<r_b\le3M_0$, then a part of the development that contains $S\cap\{r\ge r_b\}$ has a polar-areal chart $(t,r)$, normalised at infinity, with $Y_0$ at $t=0$, whose range contains $[0,\infty)\times[r_b,\infty)$ (Lemma 7.4). Let $t_1\ge0$ be the maximum of $t$ on $S\cap\{r_b\le r\le R_f\}$.*

*(A) If $\eta+|M_0-M|\le\eta_0$ and $\eta\le(E^0+\frac g4)N_g$, then the conclusions of Theorem A hold for all $t\ge t_1$.*

*(B) If ($\Phi$4) holds, $\delta\le\delta_B$ and $|M_0-M|+\eta\le c_0$, then the conclusions 1–4 of Theorem B hold for all $t\ge t_1$ with $\mathfrak d:=\max\{\mathfrak D,0\}+\omega_0+\Delta_\infty^2$, $\Delta_\infty=M_{ADM}-M-M^\delta$. (Here $\delta_B,c_0,C$ are the constants of Theorem B, with $\delta_B,c_0$ decreased and $C$ increased if necessary.)*

*Small perturbations of the shell on a slice through the horizon.* For the shell itself, on any slice of its spacetime that satisfies (H1), $M_0=M_b=M$, $N_g=N^\delta$, $M_{ADM}-M_0=M^\delta\le E^0N^\delta$, $\omega_0=0$ and $\mathfrak D=0$. Let $\Sigma$ be a slice of the shell spacetime that crosses the future horizon away from the bifurcation sphere. Here and in 7.6 $\Sigma$ is asymptotically flat in the usual sense; we use that the derivatives $\partial_sr$ and $\partial_nr$ of $r$ along the outward unit tangent and the future unit normal of $\Sigma$ tend to $1$ and $0$ at infinity. Then (H1) holds, $\partial_vr$ has a simple zero at $p_0$, and $\partial_ur<0$ there. Now take smooth data on $\Sigma$ that are close to those of the shell in the following sense, with a small number $\sigma$. (i) The induced metric $\mathsf g$ and the second fundamental form $\mathsf k$ are close to those of the shell, $\mathsf g_0$ and $\mathsf k_0$, in $C^1$ and $C^0$, by at most $\sigma$ on bounded sets and with weights at infinity: $|\mathsf g-\mathsf g_0|\le\sigma/r$ and $|\partial(\mathsf g-\mathsf g_0)|+|\mathsf k-\mathsf k_0|\le\sigma/r^2$. (ii) The integral $\iint|f-f_0|\,4\pi^2dr\,dq_S\,dL$ over the part of $S$ with $r\ge r_b$ is at most $\sigma$; here $q_S=p(\partial_r)$ is the momentum along $\Sigma$, and $f$ and $f_0$ are compared at equal $(r,q_S,L)$. ($r$ is strictly increasing on $S$, see 7.2, and $(r,q_S)$ are canonical coordinates, so $\iint f\,4\pi^2dr\,dq_S\,dL$ is the number of particles.) The matter in $\{r<r_b\}$ is restricted only through $\mathsf g$ and $\mathsf k$. By (i) the Hawking masses $m=\frac r2\big(1-(\partial_sr)^2+(\partial_nr)^2\big)$ on $\Sigma$ change by $O(\sigma)$, uniformly in $r$, because $\partial_sr$ and $\partial_nr$ are bounded for large $r$ and change by $O(\sigma/r)$. Then (H1) also holds for the perturbed data, with $p_0$ close to the old horizon sphere, and $M_0,M_b,M_{ADM},N_g,\omega_0,\mathfrak D$ are close to their values for the shell: the masses are Hawking masses; $\omega_0\le M_b-M_0$ (see 7.3); all particles of the shell are good, and good particles start in $\{r>r_b\}$, so $|N_g-N^\delta|$ and, by (6.6a), $|\iint\mathcal C(f^g,L)dz-\iint\mathcal C(f_0,L)dz|$ are at most the integral in (ii). So, if $M^\delta\le\frac12\eta_0$ (respectively, if ($\Phi$4) holds and $\delta$ is small), the hypotheses of (A) (respectively (B)) hold for all sufficiently small perturbations of this kind, and $\mathfrak d\to0$ as the perturbation tends to $0$. (The time $t_1$ is finite for each of them, but $\sigma$ alone does not control it: it depends on the radius $R_f$ beyond which there is no matter.) Examples are the slices of arXiv:2609.13394 (isotropic coordinates, prescribed mean curvature), which are $t=0$ for $r\ge3M$ and enter the black hole through the future horizon (Section "The object we perturb" there).

*Slices through the bifurcation sphere or the past horizon.* On the completed slice $t=0$ of the shell (H1) holds, but it is not an open condition: after a small perturbation one may meet a sphere with $\partial_ur=0$ first. On a slice that leaves the exterior through the past horizon this is so for the shell itself. In 7.6 these slices are reduced to (H1): a compact piece of the slice inside $\{r<r_b\}$ is moved to the future until (H1) holds. The result is Corollary 7.7: *on every smooth, spacelike, spherically symmetric, asymptotically flat Cauchy surface of the maximally extended spacetime of the shell, all smooth data that are sufficiently close to those of the shell lead to the conclusions of (A), if $M^\delta\le\frac12\eta_0$, and of (B), if ($\Phi$4) holds and $\delta$ is small.*

If $S\cap\{r\ge r_b\}$ is a slice $t=0$, then $t_1=0$ and, by (6.4), $\mathfrak D=D(0)+\mathrm{Rem}(0;r_b)$, so (B) reduces to Theorem B.

### 7.2 The exterior region

The Einstein equations give (DR, Sections 5 and 8; see also gr-qc/0403032, section "First assumptions"; check I15)
$$\partial_u(\Omega^{-2}\partial_ur)=-4\pi r\Omega^{-2}T_{uu},\qquad\partial_v(\Omega^{-2}\partial_vr)=-4\pi r\Omega^{-2}T_{vv}, \tag{7.1}$$
$$\partial_um=8\pi r^2\Omega^{-2}(T_{uv}\partial_ur-T_{uu}\partial_vr),\qquad\partial_vm=8\pi r^2\Omega^{-2}(T_{uv}\partial_vr-T_{vv}\partial_ur), \tag{7.2}$$
with $T_{uu},T_{uv},T_{vv}\ge0$. Consequences:

* Where $\partial_ur\le0\le\partial_vr$, $m$ is nonincreasing in $u$ and nondecreasing in $v$. An outward tangent vector of $S$ is $a\partial_v-b\partial_u$ with $a,b>0$. So $r$ increases strictly and $m$ is nondecreasing outwards along $S$, and $M_0\le m\le M_{ADM}$ on $S$.
* $\partial_ur<0$ at every point of $J^+(\Sigma)$ whose ingoing ray, followed to the past, ends on $S$.
* If $\partial_vr\le0$ at a point, then $\partial_vr\le0$ at all later points of the same outgoing ray. In particular $\partial_vr\le0$ on the outgoing ray from $p_0$ (to the future).

Assume $2M_{ADM}<r_b\le3M_0$; this follows from the hypotheses of (A) and (B). Write points of $\mathcal Q$ as $(u,v)$. Choose $u=t_{Schw}-r_*$, $v=t_{Schw}+r_*$ for the null rays that meet $S\cap\{r\ge R_f\}$; so $v\to\infty$, $u\to-\infty$ outwards on $S$. Let $(u_f,v_f)$ be the point $r=R_f$ of $S$, let $(u_S(v),v)$ be the point of $S$ with given $v$, and $(u,v_S(u))$ the point with given $u$. By global hyperbolicity, if $z\in\mathcal Q\cap J^+(\Sigma)$, then $J^-(z)\cap J^+(\Sigma)$ is compact and consists of all $(u',v')$ on or above $\Sigma$ with $u'\le u(z)$, $v'\le v(z)$; the analogous statement holds below $\Sigma$.

**Extension principle** (DR, proof of Theorem 1). *Let $\mathcal D=[u_1,u_2]\times[v_1,v_2]\setminus\{(u_2,v_2)\}\subset\mathcal Q$, and let $\partial_ur<0\le\partial_vr$, $m\ge0$ and $\inf r>0$ on $\mathcal D$. Then $(u_2,v_2)\in\mathcal Q$. Likewise, if $\mathcal D'=[u_1,u_2]\times[v_1,v_2]\setminus\{(u_1,v_1)\}\subset\mathcal Q$ and $\partial_ur<0<\partial_vr$, $m\ge0$, $\inf r>0$ on $\mathcal D'$, then $(u_1,v_1)\in\mathcal Q$.*

DR state their Theorem 1 for developments of data with $\partial_ur<0$ on the whole initial slice, which is not assumed here. But their proof (Sections 7–11 there) takes place in the rectangle. It uses only the stated signs and bounds, that the solution is smooth and $f$ has compact momentum support on the two past edges, local existence and uniqueness, and the maximality of $\mathcal Q$. ($f$ has compact momentum support over every compact subset of $\mathcal Q$, because its support there is the image of a compact set under the geodesic flow.) So it proves the first statement, whatever $\Sigma$ looks like inside $p_0$. The second statement is the first one with time reversed: EV is invariant under time reversal, which replaces the null coordinates $(u,v)$ by $(-v,-u)$ and preserves the condition $\partial_ur<0<\partial_vr$.

**Lemma 7.1.** (a) For each $v\ge v(Y_0)$ the ingoing ray from $S$ at $v$ reaches $r=r_b$ at a point $(u_b(v),v)$ of $\mathcal Q$, $u_b(v)<u(p_0)$, and up to this point $\partial_vr>0$, $m\le M_{ADM}$. The curve $\gamma_b=\{(u_b(v),v):v\ge v(Y_0)\}$ is timelike and starts at $Y_0$.
(b) If $Y\in\gamma_b$, then $J^-(Y)\cap J^+(\Sigma)$ has its past boundary on $S$, and $\partial_ur<0<\partial_vr$, $M_0\le m\le M_{ADM}$ on it.
(c) The region $\mathcal O:=\{(u,v):v\ge v(Y_0),\ u\le u_b(v)\}$ is contained in $\mathcal Q$, and $\partial_ur<0<\partial_vr$, $r\ge r_b$, $M_0\le m\le M_{ADM}$ on it. $\mathcal O\cap\{u<u_f,v>v_f\}$ is vacuum, a part of the Schwarzschild exterior of mass $M_{ADM}$ with $u=t_{Schw}-r_*$, $v=t_{Schw}+r_*$.
(d) $\partial_vr$ is bounded between two positive constants on $\mathcal O$, and for each $Y_1=(u_1,v_1)\in\gamma_b$ so is $-\partial_ur$ on $\mathcal O\cap\{u\le u_1\}$. (The constants may depend on the solution.)

*Proof.* (a) *Step 1.* Consider an ingoing ray from a point of $S$ with $r\ge r_b$. As long as $\partial_vr>0$, $m$ is nonincreasing along it, so $m\le M_{ADM}$; if also $r\ge r_b$, then $-4\Omega^{-2}\partial_ur\,\partial_vr=1-\frac{2m}r\ge1-\frac{2M_{ADM}}{r_b}>0$. So $\partial_vr>0$ and $m\le M_{ADM}$ as long as $r\ge r_b$. In particular the ray does not meet $\{u=u(p_0)\}$ while $r\ge r_b$.

*Step 2.* Suppose the ray at $v_1\ge v(Y_0)$ does not reach $r=r_b$ in $\mathcal Q$. Let $u_*$ be the supremum of all $u\le u(p_0)$ with $(u,v_1)\in\mathcal Q$. Since $\mathcal Q$ is open and, by Step 1, the ray does not meet $u=u(p_0)$, we have $(u_*,v_1)\notin\mathcal Q$; and $\partial_vr>0$ at $(u,v_1)$ for $u<u_*$. All $(u,v)$ on or above $\Sigma$ with $u<u_*$, $v\le v_1$ lie in $\mathcal Q$, and $\partial_vr>0$ there, since otherwise $\partial_vr\le0$ at $(u,v_1)$. Now follow the outgoing ray $u=u_*$. It starts on $S\cup\{p_0\}$, because $u_*\le u(p_0)$, and it is in $\mathcal Q$ exactly up to some $\bar v\le v_1$, $(u_*,\bar v)\notin\mathcal Q$. By continuity $\partial_vr\ge0$ on it. So for $(u_2,v_2)$ close to $(u_*,\bar v)$ the set $[u_2,u_*]\times[v_2,\bar v]\setminus\{(u_*,\bar v)\}$ lies in $\mathcal Q$, and on it $\partial_ur<0\le\partial_vr$, $r\ge r(p_0)>0$ and $m\ge M_0>0$ (follow the outgoing rays back to $S\cup\{p_0\}$). By the extension principle $(u_*,\bar v)\in\mathcal Q$, a contradiction.

So $u_b(v)$ exists. It is unique as $\partial_ur<0$, and $\frac{du_b}{dv}=-\partial_vr/\partial_ur>0$, so $\gamma_b$ is timelike.

(b) Let $Y=(u_Y,v_Y)$. For $(u,v)\in J^-(Y)\cap J^+(\Sigma)$ we have $u\le u_Y<u(p_0)$, so both null rays to the past end on $S$. Hence $\partial_ur<0$. If $\partial_vr\le0$ at $(u,v)$, then also at $(u,v_Y)$; but this point is on the ingoing ray between $S$ and $Y$, where $\partial_vr>0$ by (a). So $\partial_vr>0$. Following the outgoing (ingoing) ray back to $S$ gives $m\ge M_0$ ($m\le M_{ADM}$).

(c) *On and above $S$.* This part of $\mathcal O$ consists of the ingoing rays between $S$ and $\gamma_b$, so only $m\ge M_0$ is new. Follow the outgoing ray back; it ends on $S$ or on $\gamma_b$, where $m\ge M_0$ by (b). *Below $S$.* Let $P=\{v\ge v(Y_0),u<u_S(v)\}$. Let $y\in P\cap\mathcal Q$ be such that $\partial_ur<0<\partial_vr$ on $J^+(y)\cap J^-(\Sigma)$ except perhaps at $y$ and on the two null rays from $y$. By continuity and (7.2), following the ingoing ray from $y$ to $S$ gives $r(y)\ge r_b$, $m(y)\ge M_0$, and following the outgoing ray gives $m(y)\le M_{ADM}$; the same holds on the two rays. So $\partial_ur\,\partial_vr\neq0$ there, and the strict signs hold also at $y$ and on the rays. Hence the set of $y\in P\cap\mathcal Q$ with the strict signs on $J^+(y)\cap J^-(\Sigma)$ is open and closed in $P\cap\mathcal Q$, which is connected, and it contains the points close to $S$. So all bounds hold on $P\cap\mathcal Q$. If $P\not\subset\mathcal Q$, then as in Step 2 (with time reversed) there is a point $(u_*,\underline v)\in P\setminus\mathcal Q$ such that $[u_*,u_2]\times[\underline v,v_2]\setminus\{(u_*,\underline v)\}\subset P\cap\mathcal Q$ for some $u_2>u_*$, $v_2>\underline v$. By the second part of the extension principle $(u_*,\underline v)\in\mathcal Q$, a contradiction. The last statement holds because both null rays from a point with $u<u_f$, $v>v_f$ to $S$ end in $S\cap\{r>R_f\}$.

(d) Let $\varkappa=\partial_vr/(1-\frac{2m}r)=-\frac14\Omega^2/\partial_ur$ and $\tilde\varkappa=-\partial_ur/(1-\frac{2m}r)=\frac14\Omega^2/\partial_vr$. By (7.1), (7.2)
$$0\ \ge\ \partial_u\ln\varkappa=-\frac{4\pi rT_{uu}}{|\partial_ur|}\ \ge\ \frac{2\,\partial_um}{r-2m}, \qquad 0\ \le\ \partial_v\ln\tilde\varkappa=\frac{4\pi rT_{vv}}{\partial_vr}\ \le\ \frac{2\,\partial_vm}{r-2m}. \tag{7.3}$$
Since $r-2m\ge r_b-2M_{ADM}$ and $0<m\le M_{ADM}$ in $\mathcal O$, $\varkappa$ varies along each ingoing ray in $\mathcal O$, and $\tilde\varkappa$ along each outgoing ray in $\mathcal O$, at most by the factor $e^c$, $c=2M_{ADM}/(r_b-2M_{ADM})$. Every ingoing ray in $\mathcal O$ meets $S\cap\{r\ge r_b\}$, where $\varkappa=\frac12$ for $v>v_f$, and the rest is compact. Every outgoing ray in $\mathcal O\cap\{u\le u_1\}$ meets $S\cap\{r\ge r_b\}$ or starts on $\gamma_b\cap\{u\le u_1\}$; $\tilde\varkappa=\frac12$ on $S$ for $u<u_f$, and the rest is compact. As $1-\frac{2M_{ADM}}{r_b}\le1-\frac{2m}r\le1$, (d) follows. $\square$

### 7.3 The one-way membrane without coordinates

For a particle with momentum $p$ let a dot denote the derivative with respect to proper time, $\dot r=p^u\partial_ur+p^v\partial_vr$, and define its **local energy**
$$\varepsilon:=p^v\partial_vr-p^u\partial_ur,\qquad\varepsilon^2=\dot r^2+\Big(1-\frac{2m}r\Big)\Big(1+\frac L{r^2}\Big). \tag{7.4}$$
($\varepsilon=-g(p,\mathcal K)$ with the Kodama vector $\mathcal K=2\Omega^{-2}(\partial_vr\,\partial_u-\partial_ur\,\partial_v)$.) In polar-areal coordinates this is the $\varepsilon$ of 3.3. It is positive where $\partial_ur<0<\partial_vr$, and by (7.2) the difference of $m$ between two points of a spacelike curve is the local energy of the particles that cross the curve between them (check I9). So $\omega_0\le M_b-M_0$.

**Lemma 7.2.** Let $Y\in\gamma_b$. If a particle is at some time at a point of $J^-(Y)\cap J^+(\Sigma)$ with $r\le r_b$ and $\dot r\le0$, then $\dot r<0$ at all later times inside $J^-(Y)$. Hence a particle that has $\dot r>0$ at a point $z\in J^-(Y)\cap J^+(\Sigma)$ with $r(z)\le r_b$ has had $\dot r>0$ and $r<r(z)$ at all earlier times back to $S$.

*Proof.* In spherical symmetry the Einstein equations give, on the quotient, $\nabla_a\nabla_br=\frac m{r^2}g_{ab}-4\pi r(T_{ab}-g_{ab}T^c{}_c)$, and geodesics satisfy $p^b\nabla_bp^a=\frac L{r^3}\nabla^ar$, $g_{ab}p^ap^b=-(1+\frac L{r^2})=:-\nu^2$ (check I9). Hence
$$\ddot r=-\frac m{r^2}+\frac L{r^4}(r-3m)-4\pi r\big(T(p,p)+\nu^2T^c{}_c\big). \tag{7.5}$$
Let $\dot r=0$ at a point of $J^-(Y)\cap J^+(\Sigma)$ with $r\le r_b$. There $\nabla r$ is spacelike by Lemma 7.1(b), so $p=\nu e_0$ with a unit timelike vector $e_0$ tangent to $\{r=const\}$. With the unit vector $e_1$ along $\nabla r$, $T(p,p)+\nu^2T^c{}_c=\nu^2T(e_1,e_1)\ge0$. Since $r\le r_b\le3M_0\le3m$, $\ddot r<0$. So $\dot r<0$ immediately afterwards, $r$ decreases, and $\dot r$ cannot return to $0$. This is the first statement. For the second, go back from $z$. As long as $\dot r>0$, $r$ is smaller than $r(z)\le r_b$, so an earlier time with $\dot r\le0$ would contradict the first statement. $\square$

**Lemma 7.3.** The local energy carried outward through $\gamma_b$ is at most $\omega_0$. A particle that has crossed $\gamma_b$ inward does not return to $\gamma_b$. If $\mathrm{In}(Y)$ is the local energy carried inward through $\gamma_b$ before $Y\in\gamma_b$, then $m(Y)-M_0\ge m(Y)-(M_b-\omega_0)\ge\mathrm{In}(Y)$.

*Proof.* Fix $Y\in\gamma_b$ and let $D_Y=J^-(Y)\cap J^+(\Sigma)\cap\{r\le r_b\}$, a compact set. By Lemma 7.2 the particles with $\dot r>0$ at a point of $D_Y$ are exactly those that started on $S\cap\{r<r_b\}$ with $\dot r>0$ and have had $\dot r>0$ since then. Follow each of these from $S$ until it crosses $\gamma_b$, or leaves $J^-(Y)$, or has $\dot r=0$, and add up the changes of $\varepsilon$. Near each point of $D_Y$ there are polar-areal coordinates, unique up to $t\to\tau(t)$, and (3.5) is invariant under this change; the radial velocity $w/\langle v\rangle$ in (3.5) is $\dot r/\varepsilon$ here. So, as in Lemma 4.2, the exchange among these particles cancels, and the exchange with particles that have $\dot r\le0$ at the same point is $\le0$. As $\varepsilon>0$, the energy that has crossed $\gamma_b$ outward before $Y$ is at most $\omega_0$. The second statement follows from Lemma 7.2. The change of $m$ along $\gamma_b$ is the inflow minus the outflow, so $m(Y)\ge M_b+\mathrm{In}(Y)-\omega_0$. $\square$

### 7.4 The polar chart

**Lemma 7.4.** There are coordinates $(t,r)$ on $\mathcal O$ in which the metric has the form of 1.1, with $\mu\to0$ as $r\to\infty$ and $t(Y_0)=0$, and (1.1)–(1.3) hold, with $m(t,\cdot)$ the Hawking mass. In these coordinates $\mathcal O=\{r\ge r_{\mathcal O}(t)\}$ with $r_{\mathcal O}(t)=r_b$ for $t\ge0$, and $\gamma_b=\{r=r_b,\ 0\le t<\infty\}$; for $t<0$ the curve $r=r_{\mathcal O}(t)$ is the ingoing ray $v=v(Y_0)$ below $Y_0$.

*Proof.* The gradient $\nabla r=-2\Omega^{-2}(\partial_ur\,\partial_v+\partial_vr\,\partial_u)$ is spacelike on $\mathcal O$. For $z\in\mathcal O$ let $c_z$ be the integral curve of $\nabla r$ from $z$ in the direction of increasing $r$. Along it $u$ decreases and $v$ increases, so it stays in $\mathcal O$, and $r$ increases at the rate $|\nabla r|^2=1-\frac{2m}r\ge1-\frac{2M_{ADM}}{r_b}$. The two parts of $dr=\partial_ur\,du+\partial_vr\,dv$ along $c_z$ are equal, so $dr=2\partial_vr\,dv=2\partial_ur\,du$, and by Lemma 7.1(d) ($u\le u(z)$ on $c_z$) $v$ and $-u$ grow at rates between positive constants as functions of $r$. Hence $c_z\cap\{r\le r_1\}$ stays in a compact subset of $\mathcal O$, $c_z$ is continued to all values of $r$, and for large $r$ it is in the Schwarzschild region $\{u<u_f,v>v_f\}$, where it is a curve $t_{Schw}=const$. Let $t(z)$ be this constant minus its value for $z=Y_0$. Then $t$ is a smooth function on $\mathcal O$ and increases to the future. It is constant on the integral curves of $\nabla r$ and different on different ones, since $\{t_{Schw}=const\}$ is connected in the Schwarzschild region. As these curves are orthogonal to $\{r=const\}$, the metric is $-e^{2\mu}dt^2+e^{2\lambda}dr^2+r^2d\Omega^2$ with $e^{-2\lambda}=|\nabla r|^2=1-\frac{2m}r$, and $\mu\to0$ as $r\to\infty$ because $t$ is Schwarzschild time there. The field equations in these coordinates are (1.2), (1.3). Following $-\nabla r$ from a point $z\in\mathcal O$ one stays in the compact set $\{v(Y_0)\le v\le v(z),\ u(z)\le u\le u_b(v)\}$ until one reaches the boundary of $\mathcal O$, i.e. $\gamma_b$ or the ray $\{v=v(Y_0),u<u(Y_0)\}$, which is below $Y_0$. This gives the form of $\mathcal O$. On $\gamma_b$ $t$ increases from $0$ to some $T_{\max}\le\infty$. Follow the ingoing null ray through $(t,r_b)\in\gamma_b$ back to time $0$; it stays in $\mathcal O$. Since $|\frac{dr}{dt}|=e^{\mu-\lambda}\le1$, it meets the slice $t=0$ at some $r\le r_b+T_{\max}$. If $T_{\max}<\infty$, this bounds $v$ on $\gamma_b$, which contradicts Lemma 7.1(a). $\square$

### 7.5 Proof of Theorem C

By Lemma 7.4 we have a solution of (1.1)–(1.3) on $\mathcal O=\{r\ge r_{\mathcal O}(t)\}$ with $M_0\le m\le M_{ADM}$. For a point $(t,r)\in\mathcal O$ the whole slice $\{t\}\times[r,\infty)$ is in $\mathcal O$, and the matter on it has local energy $M_{ADM}-m(t,r)\le\eta$. Therefore (4.1), Lemma 4.1(b) for $r_b\le r\le a_L$, Lemma 4.3 and Lemma 4.4 hold with $M'=M_0$ for all trajectories in $\mathcal O$: their proofs use, at time $t$, only the slice outside the particle.

Let a good particle start on $S$ (with $r>a_L$). Until it crosses $\gamma_b$ it stays on or above $S$ in $\mathcal O$. If it reaches $r=a_L$, it moves inward from then on as long as $r\ge r_b$ (Lemma 4.1(b)), with $\varepsilon\ge E^0+\frac12g$ (Lemma 4.4); and if it crosses $\gamma_b$, it never returns (Lemma 7.3). Let $t\ge t_1$. Then every particle that crosses $S\cap\{r>r_b\}$ has crossed it at time $t$ or before. (Where the slice $t=const$ runs below $S$, there is no matter: the two future null rays from a point $z$ below $S$ end on $S$ at times larger than $t(z)\ge t_1$, hence in $S\cap\{r>R_f\}$, so $z\in\{u<u_f,v>v_f\}$.) So each good particle is at time $t$ in one of the states 1–4 of Section 5, with the energies given there, where "lost" means "has crossed $\gamma_b$ inward before time $t$". Lemma 7.3 gives $m(t,r_b)-M_0\ge\mathrm{In}_{r_b}(t)$, which replaces (4.4). With this, Section 5 proves (A).

For (B), define $D(t)$, $N_{lost}(t)$, $\Delta$ and $\mathrm{Rem}(t;r_b)$ for $t\ge t_1$ as in Section 6; matter that comes out of $\{r<r_b\}$ belongs to $f^b$. Lemma 6.2, (6.5), (6.5') and Lemma 6.3 hold as before. By (6.4) at time $t$ and $r_1=r_b$,
$$D(t)=\iint_{r>r_b}\big[\mathcal C(f^g,L)-\mathcal C(f_0,L)\big]dz+\Delta_\infty-\kappa_b\,(m(t,r_b)-M)-\mathrm{Rem}(t;r_b).$$
The good particles that are not lost are in $r>r_b$, so by (6.6a) the integral is at most $\iint\mathcal C(f^g,L)dz-\iint\mathcal C(f_0,L)dz+E^\delta N_{lost}(t)$, where now the first integral runs over all good particles. By Lemma 7.3 and Lemma 4.4, $m(t,r_b)\ge M_b-\omega_0+(E^0+\frac g2)N_{lost}(t)$. As $\kappa_bE^0=E^\delta$,
$$D(t)+\tfrac12\kappa_bg\,N_{lost}(t)\ \le\ \mathfrak D+\kappa_b\omega_0-\mathrm{Rem}(t;r_b)\qquad(t\ge t_1). \tag{7.6}$$
This replaces (6.9). Moreover $|\mathfrak D|\le C(|M_0-M|+\eta+\delta)$, because $|\mathcal C(f,L)|\le f$, $N^\delta\le C\delta$ and $N_g\le2\eta$ (where a good particle crosses $S$, (7.4) and $r>a_L$ give $\varepsilon\ge(1-\frac{2.02}{2.75})^{1/2}\ge\frac12$, and the energies add up to at most $\eta$). So the rough bound and the final bound in 6.5 hold with $\mathfrak D$ in place of $D(0)+\mathrm{Rem}(0;r_b)$ and $\omega_0$ in place of $\omega$, and (B) follows as there. $\square$

So a perturbation may put matter anywhere, also on and behind the horizon, and nothing beyond smoothness and compact support of $f$ is assumed about the data inside $p_0$. What enters the estimates from the region inside $r=r_b$ are only the masses $M_0$ and $M_b$ and the small energy $\omega_0$ of the matter that starts there and moves outward.

### 7.6 Slices through the bifurcation sphere or the past horizon

In this section $\Sigma$ is a Cauchy surface of $\mathcal Q$ with smooth data as in the first paragraph of 7.1, but (H1) is not assumed. The letters $p_0$ and $S$ have a new meaning in Lemma 7.5: $p_0$ is a sphere with $\partial_ur=0<\partial_vr$, so it is not marginally trapped.

**Lemma 7.5.** Suppose that going inwards from the end along $\Sigma$ one first meets a sphere $p_0$ with $\partial_ur=0<\partial_vr$, with $\partial_ur<0<\partial_vr$ on the part $S$ of $\Sigma$ outside $p_0$; that further inwards there is a first sphere $p_1$ with $\partial_vr=0$; and that the subset $\mathcal T:=\{(u,v)\text{ on or above }\Sigma:\ u\le u(p_1),\ v\le v(p_0)\}$ of the $(u,v)$ plane is contained in $\mathcal Q$. Let $\varrho>0$. Then $\mathcal Q$ has a smooth spherically symmetric Cauchy surface $\Sigma'$ that differs from $\Sigma$ only in a compact set, contains $S\cap\{r\ge r(p_0)+\varrho\}$, and satisfies (H1); and the radius of its outermost marginally trapped sphere $p_0'$ differs by less than $\varrho$ from a value of $r$ on $\{(u,v(p_0)):u(p_0)\le u\le u(p_1)\}$.

*Proof.* If $(u,v)$ is above $\Sigma$ and $v>v(p_0)$, the ingoing ray through $(u,v)$ comes from $S$, so $\partial_ur<0$ at $(u,v)$ by (7.1). On the outgoing ray $u=u(p_1)$ above $p_1$ we have $\partial_vr\le0$ by (7.1). As $\mathcal T$ is compact and $\mathcal Q$ open, there are $v_1>v(p_0)$ and $u_1>u(p_1)$ such that all $(u,v)$ on or above $\Sigma$ with $u\le u_1$, $v\le v_1$ lie in $\mathcal Q$; and $v_1$ can be taken so close to $v(p_0)$ that the point $p_2\in S$ with $v(p_2)=v_1$ has $r(p_2)<r(p_0)+\varrho$. Let $\Sigma'$ consist of $\Sigma$ outside $p_2$; then of a spacelike curve above $\Sigma$ on which $u$ increases from $u(p_2)$ to $u(p_1)$ while $v$ decreases so slowly that $v>v(p_0)$ and the curve stays above $\Sigma$; then of a spacelike curve on which $v$ decreases until it meets $\Sigma$ at some $u\in(u(p_1),u_1)$; and then of $\Sigma$ again, with the corners rounded off. This is a deformation of the Cauchy surface $\Sigma$ in a compact subset of $\mathcal Q$, hence a Cauchy surface. On its second part $\partial_ur<0$, and $\partial_vr$ is positive at $p_2$ and not positive at $u=u(p_1)$. So there is a first sphere $p_0'$ with $\partial_vr=0$, and (H1) holds. The last statement holds if $v_1-v(p_0)$ is small enough, because $r$ is uniformly continuous on compact sets. $\square$

The next lemma shows that the hypothesis $\mathcal T\subset\mathcal Q$ holds for data close to those of the shell. Let $\Sigma$ now be a smooth, spacelike, spherically symmetric, asymptotically flat Cauchy surface of the maximally extended spacetime of the shell. For the data of the shell and for other data on $\Sigma$ alike let $s$ be the arclength on $\Sigma$, increasing outwards and measured from a fixed sphere of the piece $\Sigma_c$ introduced below, and choose $u$ and $v$ such that $u=-s$, $v=s$ on $\Sigma$. So $\Sigma=\{u+v=0\}$, and $\Omega=1$ on $\Sigma$. In Lemma 7.6 the two data are compared at equal $s$; the piece $\Sigma_c$ of $\Sigma$ then depends slightly on the data. (On a bounded part of $\Sigma$, data that are close in the sense of 7.1 for a fixed coordinate on $\Sigma$ are close at equal $s$ too, with $\sigma$ replaced by $C\sigma$, because the arclengths differ by at most $C\sigma$.) In these coordinates let
$$\mathcal V=\{(u,v):\ u+v\ge0,\ u\le-s_-,\ v\le s_+\},\qquad s_-\le0\le s_+,\ s_-<s_+,$$
be a triangle above the piece $\Sigma_c=\{s_-\le s\le s_+\}$ of $\Sigma$. We assume that the whole of $\mathcal V$ is contained in the vacuum region of the spacetime of the shell. Let $r_0,\Omega_0$ be the metric functions of the shell on $\mathcal V$.

**Lemma 7.6.** For every $P_{\max}<\infty$ there are $\sigma_0>0$ and $C<\infty$, depending only on the shell, $\Sigma$, $\mathcal V$ and $P_{\max}$, such that the following holds for all smooth data on $\Sigma$. On $\Sigma_c$ let $|\mathsf g-\mathsf g_0|+|\partial(\mathsf g-\mathsf g_0)|+|\mathsf k-\mathsf k_0|\le\sigma$ and $0\le f\le\sigma$ with $\sigma\le\sigma_0$, and let the momenta of all particles, measured in the rest frame of $\Sigma$, be at most $P_{\max}$. Then $\mathcal V\subset\mathcal Q$, and $r-r_0$, $\ln\Omega-\ln\Omega_0$ and their first derivatives are at most $C\sigma$ on $\mathcal V$.

*Proof.* Let $\varpi:=(r-r_0,\ln\Omega-\ln\Omega_0)$, and let $C$ denote constants that depend only on the shell, $\Sigma$, $\mathcal V$ and $P_{\max}$. Besides (7.1) we use the wave equations (DR, Section 5; check I15; $r^2\gamma$ is the metric of the spheres)
$$\partial_u\partial_vr=-\frac{\Omega^2}{4r}-\frac{\partial_ur\,\partial_vr}r+4\pi rT_{uv},\qquad\partial_u\partial_v\ln\Omega=\frac{\Omega^2}{4r^2}+\frac{\partial_ur\,\partial_vr}{r^2}-4\pi T_{uv}-\frac{\pi\Omega^2}{r^2}\gamma^{AB}T_{AB}. \tag{7.7}$$

*Data.* On $\Sigma$ $\partial_v-\partial_u$ is the unit tangent and $\partial_u+\partial_v$ the unit normal. So $\mathsf g$ and $\mathsf k$ determine $r$ and the first derivatives of $r$ and $\ln\Omega$ on $\Sigma$. Hence $\varpi$ and its first derivatives are at most $C\sigma$ on $\Sigma_c$.

*Particles.* On the mass shell $\Omega^2p^up^v=\nu^2=1+\frac L{r^2}$. Put $p^u=\frac\nu\Omega e^{-\vartheta}$, $p^v=\frac\nu\Omega e^{\vartheta}$. With $\tau=u+v$ as parameter the equations of motion are (check I14)
$$\frac{du}{d\tau}=\frac{e^{-\vartheta}}{e^\vartheta+e^{-\vartheta}},\qquad\frac{dv}{d\tau}=\frac{e^\vartheta}{e^\vartheta+e^{-\vartheta}},\qquad\frac{d\vartheta}{d\tau}=\frac{e^{-\vartheta}\partial_u\ln(\Omega\nu)-e^\vartheta\partial_v\ln(\Omega\nu)}{e^\vartheta+e^{-\vartheta}},\qquad\frac{dL}{d\tau}=0. \tag{7.8}$$
As $T_{ab}=\int p_ap_bf\,\frac{d^3p}{p^0}=\frac\pi{r^2}\iint p_ap_bf\,d\vartheta\,dL$, the matter terms in (7.7) are (check I16)
$$4\pi rT_{uv}=\frac{\pi^2\Omega^2}r\iint\nu^2f\,d\vartheta\,dL,\qquad4\pi T_{uv}+\frac{\pi\Omega^2}{r^2}\gamma^{AB}T_{AB}=\iint Wf\,d\vartheta\,dL,\qquad W:=\frac{\pi^2\Omega^2}{r^2}\Big(1+\frac{2L}{r^2}\Big).$$
A causal curve that goes from a point of $\mathcal V$ to the past stays in $\mathcal V$ until it meets $\Sigma_c$. Let $\mathcal V_\tau=\mathcal V\cap\{u+v\le\tau\}$.

*First derivatives.* Suppose that $\mathcal V_\tau\subset\mathcal Q$, and for $0\le\tau'\le\tau$ let $\Gamma(\tau')$ be the maximum over $\mathcal V_{\tau'}$ of $|\varpi|$ and of the first derivatives of $\varpi$. As long as $\Gamma\le c$, with $c\le1$ so small that $r\ge\frac12\min_{\mathcal V}r_0$, (7.8) gives $|\frac{d\vartheta}{d\tau}|\le C$. So $|\vartheta|$ and $L$ are at most $C$ on the support of $f$, and since $0\le f\le\sigma$, all components of $T$ are at most $C\sigma$. Subtract from (7.7) the same equations for $r_0,\Omega_0$, which have no matter terms: at points with $u+v=\tau'$ the components of $\partial_u\partial_v\varpi$ are at most $C(\Gamma(\tau')+\sigma)$. Integration along the null rays from $\Sigma_c$ gives $\Gamma(\tau')\le C\sigma+C\int_0^{\tau'}\Gamma$, hence $\Gamma\le C_1\sigma$. If $C_1\sigma_0<c$, then by continuity this holds up to $\tau$.

*Continuation.* Suppose $\mathcal V\not\subset\mathcal Q$. As $\mathcal V\setminus\mathcal Q$ is compact, $u+v$ has a minimum $\tau_*$ on it, attained at a point $(u_*,v_*)$, and $\tau_*>0$. On $\mathcal V_*:=\mathcal V\cap\{u+v<\tau_*\}\subset\mathcal Q$ the bounds above hold. In (i)–(iii) "bounded" means: on $\mathcal V_*$, and on the support of $f$ there, by a constant that may depend on the data and their derivatives.

(i) By (7.1) and (7.7) the second derivatives of $r$ and $\partial_u\partial_v\ln\Omega$ are bounded.

(ii) By (7.8) the Vlasov equation is $e^{-\vartheta}\partial_uf+e^\vartheta\partial_vf+\big[e^{-\vartheta}\partial_u\ln(\Omega\nu)-e^\vartheta\partial_v\ln(\Omega\nu)\big]\partial_\vartheta f=0$. Multiply it by $We^\vartheta$ and integrate over $\vartheta$ and $L$, in the last term by parts (check I16):
$$\partial_u\iint Wf\,d\vartheta\,dL=-\partial_v\iint We^{2\vartheta}f\,d\vartheta\,dL+\iint\Big[\partial_uW+e^{2\vartheta}\big(\partial_vW-2W\partial_v\ln(\Omega\nu)\big)\Big]f\,d\vartheta\,dL. \tag{7.9}$$
The last integral contains only first derivatives of $r$ and $\Omega$, so it is bounded. Hence, if the second equation in (7.7) is differentiated with respect to $u$, one finds that $\partial_v\big(\partial_u^2\ln\Omega-\iint We^{2\vartheta}f\,d\vartheta\,dL\big)$ is bounded. Integration along the outgoing rays from $\Sigma_c$ shows that $\partial_u^2\ln\Omega$ is bounded. By symmetry $\partial_v^2\ln\Omega$ is bounded too.

(iii) Therefore the right sides of (7.8) have bounded first derivatives with respect to $(u,v,\vartheta,\sqrt L)$, and so has the flow. As $f$ is constant along the flow and smooth on $\Sigma$, its first derivatives are bounded. ($\sqrt L$ is $r$ times the tangential momentum. So this includes the derivatives with respect to all components of the momentum; in DR's notation $|\partial_{p^A}f|_\gamma=r^2|\partial_{\sqrt L}f|$, with $\partial_{\sqrt L}$ taken at fixed $p^u$.)

So the norm in the local existence theorem for characteristic data (DR, Proposition 2) is at most a constant $\mathsf N$ on $\mathcal V_*$. (This norm is controlled by the suprema of $\Omega^{\pm1}$, $r^{\pm1}$, of the first and second derivatives of $\Omega$ and $r$, of $f$ and its first derivatives, and of the momenta.) According to this theorem there is a $d_*>0$, depending only on $\mathsf N$, such that smooth data on two null segments of the same length (in $u$ and in $v$), at most $d_*$, that go to the future from one point have a smooth solution on the whole square spanned by the segments, if they are induced by a smooth solution near the segments and their norm is at most $2\mathsf N$. (DR exclude antitrapped spheres in other parts of their paper, and here $\partial_ur$ may be $\ge0$ on a part of $\mathcal V$. But neither the proposition nor its proof uses the sign of $\partial_ur$. In the proof, which DR sketch in an appendix, the bounds for $\partial_u\partial_v\Omega$ (in the definition of the set $B$) and for the first derivatives of $f$ have to be larger constants depending on the norm instead of twice the norm, and a bound of this kind for $\partial_u\partial_vr$ has to be added, since the equations determine these derivatives at each point (for $f$ on a segment: the derivative transversal to it). These constants enter the other estimates only multiplied by the length of the segments. So the rest of the argument does not change.) Let $0<d'<\frac12\min\{d_*,\tau_*\}$. Take the segments from $(u_*-d',v_*-d')$ to $(u_*+d'',v_*-d')$ and to $(u_*-d',v_*+d'')$, with $d''\in(0,d')$ so small that they lie in the open set $\mathcal Q$ and have norm at most $2\mathsf N$. (For $d''=0$ they lie in $\mathcal V_*$. As to the momenta: particles are slower than light, so for small $d''$ those over the added pieces come from $\Sigma_c$ too.) The square spanned by them contains $(u_*,v_*)$ in its interior. As at the end of the proof of Theorem 1 in DR (Section 11), uniqueness and the maximality of $\mathcal Q$ give $(u_*,v_*)\in\mathcal Q$, a contradiction. $\square$

**Corollary 7.7.** Let $\Sigma$ be a smooth, spacelike, spherically symmetric, asymptotically flat Cauchy surface of the maximally extended spacetime of the shell. (The region $r<R^0_{\min}$ of the shell is extended as in the Kruskal spacetime of mass $M$.) If $M^\delta\le\frac12\eta_0$, then all smooth data on $\Sigma$ that are sufficiently close to those of the shell lead to the conclusions of (A) for all $t\ge t_1$. If ($\Phi$4) holds and $\delta$ is small, they lead to those of (B) for all $t\ge t_1$, and $\mathfrak d$ is as small as we like if the data are close enough to those of the shell.

Here "close" means the following. (1) The conditions (i) and (ii) of 7.1 hold with a small number $\sigma$. (Here $S$ is the part of $\Sigma$ outside the first sphere, coming from the end, with $\partial_ur=0$ or $\partial_vr=0$.) (2) If $\Sigma$ contains the bifurcation sphere or leaves the exterior through the past horizon, then moreover $f\le\sigma$, and the momenta are at most a fixed number $P_{\max}$, on a fixed compact piece of $\Sigma$ on which the shell is vacuum and which contains in its interior the part of $\Sigma$ between the past horizons of the two exterior regions (or the bifurcation sphere). How small $\sigma$ has to be depends on the shell, on $\Sigma$, on this piece and on $P_{\max}$. The part of $\Sigma$ further inwards plays no role. If the data do not satisfy (H1), then $M_0$, $\eta$, $\omega_0$ and $\mathfrak d$ are those of a slice $\Sigma'$ from Lemma 7.5 with small $\varrho$. (They depend on the choice of $\Sigma'$; the bounds hold for each choice.) This slice agrees with $\Sigma$ in $\{r\ge r_b\}$, so the chart, $t_1$, $M_b$, $M_{ADM}$, $\mathfrak D$ and the good particles are the same for $\Sigma$ and $\Sigma'$.

*Proof.* If $\Sigma$ crosses the future horizon away from the bifurcation sphere, this was shown in 7.1. Now let $\Sigma$ contain the bifurcation sphere or leave the exterior through the past horizon.

*The shell.* As $\partial_ur\,\partial_vr=-\frac{\Omega^2}4\big(1-\frac{2m}r\big)$, the two functions can vanish only on the horizons $r=2M$, in the vacuum region. In vacuum (7.1) gives $\partial_v^2r=2\,\partial_v\ln\Omega\,\partial_vr$ and $\partial_u^2r=2\,\partial_u\ln\Omega\,\partial_ur$, and (7.7) gives $\partial_u\partial_vr=-\frac{\Omega^2}{4r}-\frac1r\partial_ur\,\partial_vr$. So with an outward tangent vector $a\partial_v-b\partial_u$ of $\Sigma$, $a,b>0$, the derivative of $\partial_vr$ along $\Sigma$ is $\frac{b\Omega^2}{4r}>0$ where $\partial_vr=0$, and that of $\partial_ur$ is $-\frac{a\Omega^2}{4r}<0$ where $\partial_ur=0$. So each of the two functions has at most one zero on $\Sigma$, and changes its sign there. $\partial_ur$ vanishes where $\Sigma$ meets the past horizon of the exterior (or the bifurcation sphere), and $\partial_vr$ further inwards, where $\Sigma$ leaves the white hole region (or also at the bifurcation sphere).

*Other data.* Let $u=-s$, $v=s$ on $\Sigma$ as before Lemma 7.6. Then $2\partial_vr$ and $-2\partial_ur$ are the sum and the difference of $\partial_sr$ and $\partial_nr$ (see 7.1). By (1) they differ from their values for the shell at the same point of $\Sigma$ by at most $C\sigma/r$, and those tend to $1$ at infinity. So the first zeros of $\partial_ur$ and $\partial_vr$, going inwards from the end, are close to those for the shell, and $\partial_ur<0<\partial_vr$ outside both of them. If the zero of $\partial_vr$ is not inside the zero of $\partial_ur$ (for small $\sigma$ this is possible only if $\Sigma$ contains the bifurcation sphere), then (H1) holds with $p_0$ close to the bifurcation sphere, and the argument of 7.1 applies.

Otherwise we are in the situation of Lemma 7.5. For the shell, $\mathcal T$ is a compact set in the white hole region of Schwarzschild together with its boundary (or just the bifurcation sphere). So there are $s_-<s_+$ such that $\mathcal V$ lies in the vacuum region and $\Sigma_c$ contains the old $p_1$ and $p_0$ in its interior and is contained in the interior of the piece of $\Sigma$ in (2). (This is so for the shell, and hence for all data close enough to it.) If the data are close enough to those of the shell, the new $\mathcal T$ is contained in $\mathcal V$, hence in $\mathcal Q$ by Lemma 7.6, and $r$ is close to $r_0$ on it. As $v(p_0)$ is close to its old value, $r$ is close to $2M$, the value of $r_0$ on the past horizon, on $\mathcal T\cap\{v=v(p_0)\}$. So $\Sigma'$ from Lemma 7.5 with small $\varrho$ has $M_0'=\frac12r(p_0')$ close to $M$. As $\Sigma'$ and $\Sigma$ agree in $\{r\ge r_b\}$, $M_b$, $M_{ADM}$, $N_g$ and $\mathfrak D$ are close to their values for the shell as in 7.1; and $\omega_0'\le M_b-M_0'$ is small. So Theorem C applies to $\Sigma'$. $\square$

---

## 8. Checks (computer algebra and numerics)

No step of the proofs depends on this section. All scripts are in `solution/code/`, run from that directory with `python3 <script>`; the outputs are in `solution/data/`. They were run with Python 3.12, numpy 2.2, scipy 1.15, sympy 1.14 and numba 0.61 (numba is needed only for the evolution code). The example shell is $M=1$, $L_0=15$, $E^0=0.98$, $l=1$, $\Phi(\alpha)=\alpha_+$. It satisfies ($\Phi$1), ($\Phi$3) and ($\Phi$4), so Theorems A and B apply, and the shell itself is in the class of data ((d) in 1.2). GRS Theorem 7.1 assumes $\Phi\in C^1(\mathbb R)$, and $\alpha_+$ is not differentiable at $0$. Therefore the range of $\delta$ and the coercivity ratios were computed also for $\Phi(\alpha)=\alpha_+^2$, for which that theorem applies as stated. The barrier constants and $\eta_0,R_*,\zeta_0$ do not depend on $\Phi$.

**Algebra** (`check_identities.py`, sympy, 53 symbolic checks, all pass). Hamiltonian form of (1.1) (I1), (2.1)–(2.3) and the algebra of the momentum bound in Lemma 2.3 (I11), (3.5) (I2, I3), (3.6) with its smooth part $F$ (I7), (4.5) (I4), (3.2) (I5), (6.2), (6.3) and the source term in the proof of Lemma 6.2 (I6), (4.3) and the factorised form of $(\ln\Psi_L)'$ (I8), the algebra in the proof of Lemma 4.3 and the formula for $F/\varepsilon$ before (4.11) (I10), the formulas (7.3)–(7.5) and the statements on $\nabla r$ and on the local energy in null coordinates (I9), the vacuum formulas for $\partial_v^2r$, $\partial_u\partial_vr$ and $\partial_u\partial_v\ln\Omega$ used in 7.6, in the Kruskal spacetime (I12), the equivalence of GRS (1.10) and (2.2) (I13), (7.8) (I14), (7.1), (7.2) and (7.7), derived from the Einstein tensor (I15), and (7.9) with the weights of the matter terms in (7.7) (I16). The starting equations (1.1)–(1.3) and GRS (1.10) were derived from the metric, with the Einstein tensor and the geodesic equation (`check_base_equations.py`, 13 checks). To see whether these two scripts would notice an error, `mutation_test.py` changes one integer, one sign or one multiplication or division sign in them at a time: of 1568 such changes 24 are not noticed, and these are harmless (signs between terms that vanish separately, and quantities on which the identity in question does not depend).

**The constants for the example** (`check_constants.py`). $R^0_{\min}=4.9749$, $R^0_{\max}=41.895$, $s_{L_0}=4.1459$, $r_{L_0}=10.854$, $\Psi_{L_0}(s_{L_0})=0.984525$, $e_{\min}=0.958957$, $g=0.004525$, $L_1=27.4805$. $c_1=0.25$ is admissible in (1.6), so $a_L\in[3.177,3.896]$, and $b_*=0.0078$. In Theorem A, $\eta_0=\frac g{56}M=8.1\cdot10^{-5}M$, $R_*=57.5M$, $\zeta_0=0.046$. So Corollary 1.2 covers this family for $M^\delta\le4.0\cdot10^{-5}M$, i.e. $\delta\le1.18\cdot10^{-6}$ ($\delta\le1.8\cdot10^{-4}$ for $\Phi=\alpha_+^2$), and (1.9) allows $|M'-M|\le2.0\cdot10^{-5}M$ and a perturbation of $f$ with $\frac g{16}=2.8\cdot10^{-4}$ of the energy of the shell. If $\eta+|M'-M|$ is much smaller than $gM$, the first inequality in (5.2) guarantees that about $37\%$ of the particles of the shell (for $\Phi=\alpha_+$) stay in the well; $\zeta_0$ is this bound weakened by the allowances in (1.8). The mean local energy of this shell is $0.9736,0.9734,0.9723$ for $\delta=10^{-5},10^{-4},10^{-3}$, below $E^0$ as (5.3) says.

**The energy identity and coercivity** (`check_energy_identity.py`, `check_pointwise.py`, `check_coercivity.py`). (6.4) holds to $2\cdot10^{-11}$ for three perturbed states, two of them with $M'\ne M$. (6.1), (6.6a) and the integrand bound (6.7) hold at $4\cdot10^5$ random phase-space points with $r>a_L$ for each of five shells with $-0.4\le l\le2$ (for $f^b=0$; the bound for $r\le a_L$ rests on Lemma 4.4 and cannot be tested pointwise). The quadratic part of $D+\mathrm{Rem}$ agrees with the second variation of the energy–Casimir functional in arXiv:2305.02098, eq. (5.3), to 14 digits. The proof needs that the negative (gravitational) part of this quadratic form is small compared with the positive part. For the example the largest value of the ratio is

| $\delta$ | $10^{-5}$ | $10^{-4}$ | $10^{-3}$ | $3\cdot10^{-3}$ | $10^{-2}$ |
|---|---|---|---|---|---|
| $M^\delta/M$ | $3.4\cdot10^{-4}$ | $3.3\cdot10^{-3}$ | $2.9\cdot10^{-2}$ | $6.9\cdot10^{-2}$ | $1.4\cdot10^{-1}$ |
| all perturbations with $M'=M$ | 0.0044 | 0.044 | 0.39 | 0.98 | 2.2 |
| perturbations with $\Delta_\infty=0$, $M'$ free | 0.0010 | 0.0094 | 0.081 | 0.19 | 0.37 |

The first ratio is about $440\,\delta$ for small $\delta$ and exceeds $1$ for $\delta>3.08\cdot10^{-3}$, but only through perturbations that change $M_{ADM}$. Theorem B controls these separately, by the term $\Delta_\infty^2$ in $\mathfrak d$; what matters for it is the second ratio. For $\Phi(\alpha)=\alpha_+^2$ the picture is the same: at $M^\delta/M=3.4\cdot10^{-4},\,3.3\cdot10^{-3},\,2.9\cdot10^{-2}$ the first ratio is $0.0056$, $0.054$, $0.50$ and the second $0.0011$, $0.010$, $0.090$; the first one reaches $1$ at $M^\delta=0.056M$. Theorem A does not use coercivity.

**The energy budget** (`check_budget.py`). The construction of Section 3.4 with the self-gravity included, for $\delta=10^{-4},10^{-5},10^{-6}$ and $a=0.15,0.2,0.3$: at $\tau=0$ the matter energy is $0.68,0.54,0.35$ of $M^\delta$, and for $\tau=13.98,23.90,62.02$ it is equal to $M^\delta$ (to $10^{-12}$). All matter is then in $2.002<r\le2.49$, with $\min(1-2m/r)=1.9\cdot10^{-2},7.7\cdot10^{-3},1.2\cdot10^{-3}$. The particle number and $\iint f^2dz$, computed by quadrature in the new variables, agree with those of the shell to $10^{-7}$. So conserved quantities alone do not exclude total infall.

**The transit lemma** (`check_exchange_identity.py`, `check_transit_constants.py`, `check_exchange.py`, `check_transit_worst_case.py`). The identity (4.6) was tested for ten random smooth distributions with $\eta$ between $0.013M$ and $0.73M$, on 40 trajectories each, where $\dot\theta$, $\dot\varepsilon$, $\dot\Pi$ and $\dot{\mathcal E}$ were computed from the full force in (1.1), without using (3.5), (3.6) or antisymmetry: the residuals are at most $5\cdot10^{-17}$, while the exchange terms are of size $6\cdot10^{-4}$ to $5\cdot10^{-2}$. That (4.6) implies (4.7) was checked by computer algebra. The constants in the proof of Lemma 4.4, computed without intermediate rounding, are $1.832$, $2.228$, $1.286$, $0.614$ and $5.537$, with sum $11.50$. In the full nonlinear system 400 particles were released at different energies above the barrier and followed from $a_L$ to $r_b$, in the field of the shell ($\delta=10^{-4}$) plus a beam of fast foreign matter from close to the black hole or from outside, or both, with $\eta$ up to $9.3\cdot10^{-3}M$. No particle turned around, the transit times were between $2.4M$ and $20.6M$, and $|\ln\varepsilon(t)-\ln\varepsilon(t_0)|\le0.44\,\eta/M$, far below the bound $12\,\eta/M$. (These values of $\eta$ are larger than Lemma 4.4 admits, $\eta\le\frac{b_*}8M=9.8\cdot10^{-4}M$. So this is a test of the mechanism beyond the proved range.) A run inside the range, $\eta=9.0\cdot10^{-4}M$ and no shell, again with 400 falling particles that all reached $r_b$, used the least favourable geometry: ultrarelativistic matter starts close to the horizon and crosses the infalling particles near $r_b$. The largest value was $3.53\,\eta/M$. This fits (4.6), by which one crossing by outgoing null matter of energy $\eta$ at the radius $r$ changes $\ln\varepsilon$ of a fast infalling particle by $\frac{2\eta}{r-2m}$, about $4\eta/M$ at $r_b$. So the constant $12$ could be improved at most by a factor of about $3$. To first order in $\eta$ the change of $\ln\varepsilon$ is linear in the distribution of the other matter, so for the worst case over all distributions it is enough to consider a single thin shell on a geodesic of the Schwarzschild spacetime. A direct search (`check_transit_worst_case.py`, which uses none of the other scripts: 12 falling particles with $L/M^2$ between $12.05$ and $10^4$, for each of them 4000 random shells and a local refinement) gave a largest gain of $4.00\,\eta/M$ and a largest loss of $1.73\,\eta/M$; only losses matter in the proof of Theorem A. The same script tests (4.7), linearised in $\eta$, with such shells: for the 116 shells of the sample that meet the particle, the sum of the jumps of $\ln\varepsilon$ agrees with the change of $\beta$ plus the integral of the right side up to $2\cdot10^{-6}$, and the difference falls like the square of the time step.

**Evolution of the full nonlinear system** (`evolve.py`, `run_tests.py CASE 3000`). A particle code based on the Hamiltonian form of Section 3.2, $1.3$–$1.4\cdot10^4$ macro-particles, $0\le t\le3000M$ (3 to 9 radial periods; the periods in the shell range from $341M$ to $889M$, `check_period.py`), $\delta=10^{-4}$ except in the last two lines. The grid is so large that no particle leaves it: it ends at $r=450M$, for bigkick and heavy at $1200M$, for beam at $3200M$. $N_{lost}$, $N_{well}$ as in Theorem B and Section 5, $m_J$ the mass in $J$.

| case | perturbation | $N_{lost}/N_g$ | $\min\varepsilon$ at $r_b$ | $\min_tN_{well}/N_g$ | $\min_t m_J/M^\delta$ | $D(0)\to D(3000)$ |
|---|---|---|---|---|---|---|
| rest | none | 0 | – | 1.000 | 1.000 | $0\to5\cdot10^{-13}$ |
| deform | $f$ deformed by up to 50%, $M'=1.001$ | 0 | – | 1.000 | 1.006 | $2.560\to2.565\cdot10^{-7}$ |
| kick | $q\to q-0.08$ | 0.0002 | 0.98698 | 0.958 | 0.843 | $8.82\to8.82\cdot10^{-6}$ |
| bigkick | $q\to q-0.25e^{-((r-15)/12)^2}$ | 0.0254 | 0.98698 | 0.450 | 0.320 | $5.50\to5.18\cdot10^{-5}$ |
| beam | fast matter coming out of $2.31<r<2.49$, energy $0.3M^\delta$ | 0 | – | 1.000 | 1.000 | $0\to9.0\cdot10^{-4}$ |
| infall | matter with $L<11$ falling through the shell, energy $0.3M^\delta$; $q\to q-0.03$ | 0 | – | 1.000 | 0.992 | $1.01\cdot10^{-3}\to1.2\cdot10^{-6}$ |
| heavy | as bigkick, $\delta=10^{-3}$ | 0.0299 | 0.98643 | 0.430 | 0.289 | $5.08\to4.81\cdot10^{-4}$ |
| small | $\delta=10^{-6}$, $M'=1.00001$; $8\cdot10^{-5}$ of the particles, drawn at random from the lightest third of the macro-particles, get $q\to q-1.5$ | $8\cdot10^{-5}$ | 1.547 | 0.99992 | 0.99992 | $1.97\cdot10^{-9}\to3.7\cdot10^{-12}$ |

In all runs: no particle came out of $\{r<r_b\}$ after it had crossed $r_b$ inward (Lemma 4.1); every lost good particle crossed $r_b$ with $\varepsilon$ above the thresholds $E^0+\frac g2=0.98226$ and $E^0+\frac58g=0.98283$ of Lemma 4.4; the outflow through $r_b$ was at most the initial energy of the outgoing matter inside (Lemma 4.2; beam: $9.976\cdot10^{-4}\le9.998\cdot10^{-4}$); (4.4) holds; and (6.9) holds up to the discretisation error, which is measured by the residual of (6.4) ($\le2\cdot10^{-6}$, except $1.1\cdot10^{-4}$ in the beam run at $t=0$, when the beam is within one kernel width of $r_b$). The ADM mass drifted by at most $2\cdot10^{-8}$. The run "small" satisfies the hypotheses of Corollary 1.2: $M^\delta=3.40\cdot10^{-5}M\le\frac12\eta_0$, $|M'-M|=10^{-5}M\le\frac14\eta_0$, and the integral in (1.9) is $2.2\cdot10^{-4}M^\delta\le\frac g{16}M^\delta$. The particles that were thrown inward are lost, no others are, and the mass in $I_*$ stays above $0.9999M^\delta$; the guaranteed value is $0.037M^\delta$. None of the other runs satisfies the smallness conditions of Theorem A: already the mass of the shell, $3.3\cdot10^{-3}M$ for $\delta=10^{-4}$, is larger than $\eta_0=8.1\cdot10^{-5}M$. They test the mechanism for shells and perturbations much larger than those for which it is proved. The runs kick, bigkick and heavy were repeated with a second code (`cross_check_shells.py`, `shell_code.py`), which was written independently of `evolve.py` by the referee of review 10 (another instance, see the end of Section 10): 8000 thin shells, a sample of the same initial data, move on geodesics of piecewise Schwarzschild metrics and exchange energy and momentum when they cross. For $0\le t\le3000M$ the curves of $N_{well}/N_g$, $N_{lost}/N_g$ and $m_J/M^\delta$ from the two codes differ by at most $0.006$, and in the second code, too, no particle came back out of $\{r<r_b\}$. The two strong kicks were included because weaker kicks of the whole shell cause almost no losses ($0.02\%$ for $q\to q-0.08$, none for $q\to q-0.03$).

---

## 9. Relation to the sources, and novelty

* **arXiv:2204.10620** (GRS) constructs the shells and proves *linear* stability for small $\delta$ (Theorems 1.2, 7.1). After Theorem 1.2 the authors say that this "suggests" that solutions which start close to Schwarzschild but do not converge to a new vacuum Schwarzschild spacetime are not pathological. Corollaries 1.2 and 1.3 prove this at the nonlinear level in spherical symmetry. Neither the Birman–Schwinger principle nor linear stability is used here. For small shells coercivity follows directly from convexity, because the negative gravitational part of the second variation is $O(\delta)$ relative to the positive part. (The proof of GRS Theorem 7.1 rests on the same smallness: the norm of their kernel $K^\delta$ is at most $C_0\delta$. GRS also remark there that for $0<\delta\ll1$ a coercivity estimate can be derived with the methods of Hadžić and Rein, which "simplify in the case of a Schwarzschild-singularity"; Lemma 6.3 is the nonlinear counterpart of such an estimate.)
* **arXiv:2609.13394** proves nonlinear phase mixing near Schwarzschild for matter on bounded geodesics up to $T_f=\epsilon^{-1}(\log1/\epsilon)^{-2}$ (Theorem 1.4 there), in an isotropic gauge with prescribed mean curvature. It gives detailed information on the density up to $T_f$ and none after $T_f$. The present result holds for all times, but says nothing about mixing or convergence.
* **arXiv:2305.02098** (review), Section 8: "nonlinear stability for (EV) is open, and we believe that new types of (conserved) functionals, [...] or/and new types of barrier conditions which are respected by time-dependent solutions are needed." Lemmas 4.1 and 4.4 are such a barrier condition: in the presence of a black hole the set $\{r\le a_L,\ w\le0\}$ is invariant under the nonlinear flow, and leaving the well costs a fixed amount of local energy.
* **arXiv:2411.05124** proves decay for *test* Vlasov fields on Schwarzschild supported on the closure of the set of orbits that fall in or escape. It excludes bound orbits, and so does not concern the shell.
* **arXiv:2612.26846** studies regular stars (binding energy and radial stability). It cites the linear result of GRS for shells and describes 2609.13394 as "a nonlinear estimate on a time interval whose length depends on the size of the initial data". It contains no nonlinear statement about shells around black holes.
* **arXiv:2609.14755** (Pradhan, Ghaderi, Zeyauddin, Kumar, September 2026) cites GRS and studies equilibria: how the surface gravity of the black hole responds when bound orbits of self-consistent spherical Einstein–Vlasov matter around it are redistributed. It contains no evolution in time; "Dynamical stability is a separate question" there.
* **arXiv:2612.29428** (Andréasson, Martinson, 17 December 2026, after the literature date of the task sheet) shows that certain minimisers of the particle number–Casimir functional, whose existence was proved earlier under an additional bound on $\rho$ (an obstacle), are static solutions with a regular centre if their compactness is small. It says that for the Einstein–Vlasov system "*non-linear* stability, or even non-linear instability, remains open", and that this result does not give stability "due to the obstacle formulation required". It has no black hole.
* **Physics Commons** (issue $N$ is at `https://github.com/OpenRSI-Foundation/physics-commons/issues/N`). #2442 (PC-2442): nonlinear stability of regular isotropic stars at small central redshift, by an energy–Casimir argument. The common element is the energy–Casimir functional. New here are the black hole, the flux term, and the barrier. (#2442 has no horizon. Its nonlinear closure needs a time-uniform bound on the momentum support, obtained by a continuity argument from the smallness of the redshift. Here no momentum bound is needed, since the remainder in (6.4) is controlled by the energy itself.) #11133 (PC-7996): an isolated positive eigenvalue for small shells; linear, not needed here. #7230, #2362, #8911: instability and counterexample results. Their mechanisms need, respectively, two wells of a regular isotropic state, an exponentially growing linear mode, and the binding-energy conjecture; small shells have a single well and no growing mode, and Theorem B excludes instability for them. #2777, #2829, #4226, #2441: static or stationary constructions without dynamics. I read the proof of #2442 in its repository (<https://github.com/bochencs/pc2442-einstein-vlasov-small-redshift-stability>) and the issue texts of the others.
* **Vlasov–Poisson analogue (arXiv:0803.1775, Schulze; cited by GRS).** Theorem 6.1 there gives nonlinear stability, by an energy–Casimir argument, for static shells of the Vlasov–Poisson system with a fixed central point mass. It assumes that the minimiser is unique, and it treats spherically symmetric perturbations with $L\ge L_0$ and the same mass. In that problem the centrifugal barrier is infinitely high and the matter stays outside a fixed ball around the centre for all time. In the relativistic problem the barrier has finite height, matter can be lost, and the energy–Casimir functional is not bounded below by the shell value once matter is near the horizon (Section 3.4). The control of the losses (Section 4) is what is new here.

* **Tools.** Replacing matter terms along a characteristic by integrals over the region outside it is an idea of Andréasson (arXiv:1006.2248, Section 4, where Green's formula in the plane is used to bound the momentum support; the paper attributes the method to an earlier article by the same author, see the references there). The same idea is used in #2442, together with boosted momentum variables, and #2362 uses the balance of the radial momentum outside a trajectory with one integration by parts in time (according to its issue text); both treat regular stars. Lemma 4.3 carries it out for the rapidity and for the local energy at the same time. The matter terms in both equations are exact time derivatives of the momentum $\Pi$ and of the energy $\mathcal E$ outside the particle, and the combination $\ln\varepsilon-\beta$ removes both. So the exchange is bounded for arbitrary momenta and for all time, with a factor $\eta$. The identity for the local energy, this bound, and its use in the counting of Section 5 are new here, as far as I know. (The form of Lemma 4.3 given here was proposed by the reviewer of an earlier version of this text, see the note at the end of Section 10. I derived it again and checked it independently, see Section 8.) Data for which the matter keeps moving inward for all times were considered in earlier work on this system (see the introduction of arXiv:1006.2248). Lemma 4.1 shows that every particle with $L\in K$ has this property once it has moved inward through its barrier.

**Novelty search.** On 2026-12-31 (14:35–14:41, 15:23–15:27 and 16:35–16:46 UTC) I checked the citing papers of 2204.10620 and 2609.13394 in INSPIRE and Semantic Scholar and ran arXiv searches on Einstein–Vlasov stability, Vlasov matter around black holes, energy–Casimir methods and collisionless shells; the arXiv searches were repeated at 17:59 UTC, the two broadest ones also at 19:37 UTC. I found no paper that answers the question. (According to information I was given, OpenAlex also lists two Zenodo records among the works that cite 2204.10620. I did not open them, and their content is unverified.)

---

## 10. What is proved, what is not

**Proved** (with the citations named at the top): Theorems A, B, C and Corollaries 1.2, 1.3, 7.7.

**Not proved / limits.**

1. The shells must be small: $M^\delta\le\frac12\eta_0$ in Corollary 1.2, $\delta\le\delta_1$ in Corollary 1.3. The constants of Theorem A are explicit; for the example of Section 8 they cover $\delta\le1.18\cdot10^{-6}$, i.e. shells with up to $4\cdot10^{-5}$ of the mass of the black hole. (As $g<1-\sqrt{8/9}$, Corollary 1.2 never covers more than $M^\delta=\frac g{112}M<5.2\cdot10^{-4}M$.) The constants of Theorem B were not computed. GRS prove linear stability for $\delta\le\delta_0$ with a $\delta_0$ that is not explicit. The numbers in Section 8 indicate that linear stability holds for much heavier shells than those covered by Corollary 1.2: in the example the second variation is positive up to $M^\delta\approx0.07M$. For the shells in between nothing is proved here. The numerical runs suggest that persistence holds for much larger shells and perturbations.
2. Spherical symmetry is used throughout. Nothing is claimed without it.
3. No statement is made on convergence to a stationary state, on phase mixing, or on the final black hole mass, beyond the bounds stated.
4. Theorems A and B are for data in $\mathcal A(M')$: slices $t=0$ of the Schwarzschild gauge, compact support, Lipschitz continuity in $(r,w)$ for fixed $L$ with constants that are integrable in $L$. A shell with a profile $\Phi$ that is not locally Lipschitz is in general not in this class; for it Corollary 1.2 covers the data in $\mathcal A(M')$ that are close to it. Theorem C treats smooth data on spherically symmetric, asymptotically flat slices that satisfy (H1), for times $t\ge t_1$. Since the shells themselves are not $C^\infty$ (because of the factor $(L-L_0)_+^l$), its application to perturbations of a shell concerns smooth data close to those of the shell. (H1) holds, and is stable under small perturbations, for slices that enter the black hole through the future horizon away from the bifurcation sphere. Slices through the bifurcation sphere or the past horizon are reduced to this case in 7.6, for data close to those of a shell (Corollary 7.7).
5. Global existence for $C^1$ data relies on RRS (gr-qc/9306020); the extension to $\mathcal A(M')$ is proved in Section 2. Theorem C relies on the extension principle of gr-qc/0411075, in the local form that the proof of Theorem 1 there establishes (see 7.2), and for the slices treated in 7.6 also on the local existence theorem there (Proposition 2, whose proof is sketched in that paper). I read the statements and the proofs of the parts used, but did not re-derive those papers.

**How this text was produced.** The proofs, the scripts and this text were written by an AI agent (Claude, Anthropic). Separate instances of the same system reviewed them; each received only the written files. The review reports and the versions of the text that they refer to are in the folder `reviews/` next to `solution/`. No human has checked the proofs so far.

---

## Appendix A. The shell family in the notation of GRS (arXiv:2204.10620), with its equation numbers

* (2.1) with $E_0$ replaced by $E^\delta$: $\varphi(E,L)=\Phi\big(1-\frac E{E^\delta}\big)(L-L_0)^l_+$, $l>-\frac12$. Conditions: ($\Phi$1) $\Phi:\mathbb R\to[0,\infty[$, $\Phi\in L^\infty_{loc}$, $\Phi(\alpha)=0$ for $\alpha\le0$; ($\Phi$3) there is $\alpha_0>0$ with $\Phi>0$ on $]0,\alpha_0[$.
* (2.6) $f^\delta(x,v)=\delta\,\chi(r-r_0)\,\varphi(E,L)$, $\chi\in C^\infty$, $\chi(s)=0$ for $s\le0$, $\chi(s)=1$ for $s\ge\eta_0$. The static solution does not depend on $r_0$, $\eta_0$ as long as they are chosen as below. (In this appendix $\eta_0$ and $r_0$ are GRS's cut-off length and radius, not the constant of Theorem A and the function in Lemma 7.6.)
* (2.7) $(\mu^\delta)'=\frac{1}{1-\frac2r(M+m^\delta)}\big(\frac{M+m^\delta}{r^2}+4\pi rp^\delta\big)$, $\mu^\delta(\infty)=0$; (2.8) $m^\delta(r)=4\pi\int_{2M}^rs^2\rho^\delta ds$; (2.9) $\mu^0=\frac12\ln(1-\frac{2M}r)$; (2.10) $\Psi^0_L=\sqrt{1-\frac{2M}r}\sqrt{1+\frac L{r^2}}$.
* Lemma 2.1: for $L>12M^2$, $\Psi_L^0$ has a strict maximum at $s_L^0$ and a strict minimum at $r_L^0>s^0_L>2M$; $\Psi_L^0(s_L^0)>1$ iff $L>16M^2$; for $E\in]\Psi_L^0(r_L^0),\min\{1,\Psi_L^0(s_L^0)\}[$ there are exactly three radii $r_0^0<s_L^0<r_-^0<r_L^0<r_+^0$ with $\Psi^0_L=E$, and $r_-^0>4M$.
* Parameters: $L_0>12M^2$; $E^0\in]\Psi^0_{L_0}(r^0_{L_0}),\min\{1,\Psi^0_{L_0}(s^0_{L_0})\}[$; $r_0:=s^0_{L_0}$; $\eta_0>0$ with $r_0+\eta_0<r_-^0(E^0,L_0)$.
* (2.11) for $y^\delta=\ln E^\delta-\mu^\delta$: $(y^\delta)'=-\frac{1}{1-\frac2r(M+m^\delta)}\big(\frac{M+m^\delta}{r^2}+4\pi rp^\delta\big)$, $y^\delta(4M)=y_0$; (2.12) $y_0=\ln(\sqrt2E^0)$; (2.13) $\rho^\delta=\delta\chi(r-r_0)G(r,y^\delta)$, $p^\delta=\delta\chi(r-r_0)H(r,y^\delta)$ with
 (2.3) $G(r,y)=2\pi c_l\,r^{2l}e^{3y}\int_0^{1-e^{-y}\sqrt{1+L_0/r^2}}\Phi(\alpha)(1-\alpha)^2\big(e^{2y}(1-\alpha)^2-1-\frac{L_0}{r^2}\big)^{l+\frac12}d\alpha$,
 (2.4) $H(r,y)=2\pi d_l\,r^{2l}e^{y}\int_0^{1-e^{-y}\sqrt{1+L_0/r^2}}\Phi(\alpha)\big(e^{2y}(1-\alpha)^2-1-\frac{L_0}{r^2}\big)^{l+\frac32}d\alpha$,
 $c_l=\int_0^1s^l(1-s)^{-1/2}ds$, $d_l=\int_0^1s^l(1-s)^{1/2}ds$, and $G=H=0$ if $e^{-y}\sqrt{1+L_0/r^2}\ge1$.
* (2.14) $y^0=\ln E^0-\mu^0$; Lemma 2.2: (2.15) $y^\delta\le y^0$; (2.16) $y^\delta=y^0$ on $]2M,R^0_{\min}]$; (2.17) $R^0_{\min}=r^0_-(E^0,L_0)>4M$, $R^0_{\max}=r^0_+(E^0,L_0)$; (2.18) $\rho^\delta=p^\delta=0$ outside $]R^0_{\min},R^0_{\max}[$; (2.19), (2.20) $y^\delta(\infty)=y^\delta(R^0_{\max})+\frac12\ln\big(1-\frac{2(M+M^\delta)}{R^0_{\max}}\big)$, $M^\delta=4\pi\int s^2\rho^\delta ds$.
* Proposition 2.3: $E^\delta=e^{y^\delta(\infty)}$, $\mu^\delta=\ln E^\delta-y^\delta$, $e^{-2\lambda^\delta}=1-\frac2r(M+m^\delta)$. (The arXiv text prints $\frac{8\pi}r$ instead of $\frac2r$ in $\lambda^\delta$; by (2.7), (2.8) the factor must be $\frac2r$.) The Vlasov equation holds in the sense that $f^\delta$ is constant along the characteristics; it holds in the classical sense if, e.g., $\Phi\in C^1(\mathbb R)$ and $l>1$ (remark after the proposition).
* Theorem 7.1: if $\Phi\in C^1(\mathbb R)$ there is $\delta_0>0$ such that $f^\delta$ is linearly stable for $0<\delta\le\delta_0$. (Standing condition (S3) of GRS Section 4.1: $\partial_E\varphi<0$ on the support.)

## Appendix B. Notation

| Symbol | Meaning | Defined in |
|---|---|---|
| $M$, $M'$, $M_{ADM}$ | mass of the black hole in the shell solution, of the black hole in the perturbed data, total mass of the perturbed data | 1.1, 1.2, (1.7) |
| $M^\delta$, $N^\delta$ | mass and particle number of the shell $f^\delta=f_0$ | 1.2 |
| $\mu,\lambda,m$; $\mu_0,\lambda_0,m_0$ | metric functions and mass function of the solution; the same for the shell | (1.2); 1.2 |
| $\mathcal A(M')$, $X(L)$ | class of data; bound for $f$ and for its Lipschitz constant in $(r,w)$ at fixed $L$ | 1.1, (1.3a) |
| $C_T$, $r_T$, $d_0$, $\Lambda$, $k_0$, $\Xi$, $p_T$, $\Vert\cdot\Vert_*$ | constants and auxiliary quantities of the existence proof, used only there | 2 |
| $w$, $L$, $\langle v\rangle$, $u=w/\langle v\rangle$, $\nu$, $\theta$ | radial momentum, squared angular momentum, $\sqrt{1+w^2+L/r^2}$, radial velocity, $\sqrt{1+L/r^2}$, rapidity | 1.1, 4.3 |
| $q=e^\lambda w$, $z=(r,q,L)$, $dz$ | canonical momentum, canonical coordinates, invariant measure $4\pi^2dr\,dq\,dL$ | 3.2 |
| $\varepsilon=e^{-\lambda}\langle v\rangle$, $e(z;m)$ | local energy, and the same as a function of $z$ and the mass | 3.3, 6.2 |
| $\Psi_L$, $s_L$, $r_L$ | effective potential in Schwarzschild, its maximum (barrier) and minimum (well) | 1.2 |
| $E^0$, $E^\delta$, $\kappa$, $\kappa_b=E^\delta/E^0$ | cut-off energies of the shell, $e^{\mu_0+\lambda_0}$, its value for $r\le R^0_{\min}$ | 1.2 |
| $L_0$, $L_1$, $K$, $e_{\min}$, $g$, $b_*$ | range $[L_0,L_1]=K$ of $L$ in the shell, bottom of the well for $L_0$, distance from $E^0$ to the top of the barrier for $L_0$ or to $1$, whichever is smaller, lower bound for $M(\ln\Psi_L)'$ inside the barrier | 1.2, 1.3 |
| $a_L=s_L-c_1$, $r_b=\frac52M$ | radius just inside the barrier, inner radius at which the flux is measured | 1.3 |
| good, foreign; $f^g$, $f^b$ | particles with $L\in K$, $r>a_L$ at $t=0$; all others; their distribution functions | 1.3, 6.3 |
| $\eta=M_{ADM}-M'$ | total mass of the matter outside the black hole | (1.7) |
| $\mathfrak q$ | the integral in (1.9), used only in the proof of Corollary 1.2 | 5 |
| $N_g$, $N_{well}$, $N_{lost}$ | number of good particles; of those in the well; of those with $r\le r_b$ | 1.3, 5, 1.4 |
| $\mathrm{In}_R$, $\mathrm{Out}_R$, $\omega$ | local energy carried inward and outward through $r=R$; outflow through $r_b$ | (3.7), 6.4 |
| $F$; $B$ | smooth part of $\dot q$; inward pull in the equation for $\theta$ | (3.6); (4.2) |
| $\Pi$, $\mathcal E$, $\mathcal F$; $\hat\theta$, $\beta$ | momentum, energy and smooth force of the matter outside the moving sphere; corrected rapidity, correction of $\ln\varepsilon$ | 4.3 |
| $\eta_0$; $I_*=[\frac{11}4M,R_*]$, $\zeta_0$; $J=[R^0_{\min},R^0_{\max}]$ | smallness, interval and fraction in Theorem A; radial interval of the shell | 1.4 |
| $h_0$, $\varphi_\delta$, $\mathcal C$, $A(L)$, $D$ | particle energy in the shell metric, profile of the shell, Casimir function, its convexity weight, energy–Casimir distance | 6.1, 6.3 |
| $\Delta$, $\Delta_\infty$, $\mathrm{Rem}$, $\mathcal N$, $\mathcal W$; $\mathfrak d$, $\mathfrak p$ | $m-m_0$, its value at infinity, remainder in (6.4), energy-weighted $L^1$ distances at equal $z$ and at equal $(r,w,L)$; size of the perturbation in Theorem B and in Corollary 1.3 | 6.2, 1.4, 6.5; 1.4, (1.10) |
| $\Sigma$, $S$, $p_0$, $Y_0$, $M_0$, $M_b$, $\omega_0$, $\mathfrak D$, $\gamma_b$, $\mathcal O$ | slice, its part outside the outermost marginally trapped sphere $p_0$ (in Lemma 7.5: outside the outermost sphere $p_0$ with $\partial_ur=0$), sphere $r=r_b$ on it, Hawking masses at $p_0$ and at $Y_0$, outgoing energy inside $r_b$, data functional, curve $r=r_b$, exterior region | 7.1, 7.2 |
| $\mathsf g$, $\mathsf k$; $\mathsf g_0$, $\mathsf k_0$; $\sigma$; $\partial_s$, $\partial_n$ | induced metric and second fundamental form of $\Sigma$; those of the shell; size of the perturbation of the data on $\Sigma$; derivatives along the outward unit tangent and the future unit normal of $\Sigma$ | 7.1 |
| $p_1$, $p_2$, $\mathcal T$, $\varrho$; $\Sigma'$, $p_0'$, $M_0'$, $\omega_0'$ | spheres on $\Sigma$, compact region above $\Sigma$ and a length in Lemma 7.5; the new slice and its quantities | 7.6 |
| $s$, $\Sigma_c$, $\mathcal V$ ($\mathcal V_\tau$, $\mathcal V_*$, $\tau_*$), $P_{\max}$, $r_0$, $\Omega_0$, $\varpi$, $\vartheta$, $\Gamma$, $W$, $\mathsf N$, $d_*$ | arclength on $\Sigma$, compact piece of $\Sigma$, triangle above it (parts of it), bound for the momenta on $\Sigma_c$, metric functions of the shell on $\mathcal V$, their perturbation, rapidity in null coordinates, bound for $\varpi$ and its first derivatives, weight of the matter term in (7.7), norm and length in the local existence theorem; used only in Lemma 7.6 and Corollary 7.7 | 7.6 |
| $R_f$, $(u_f,v_f)$; $t_1$; $q_S$ | radius beyond which there is no matter on $S$, and the corresponding point of $S$; time after which Theorem C applies; momentum of a particle along $\Sigma$ | 7.1, 7.2 |
| $(u_S(v),v)$, $(u,v_S(u))$, $(u_b(v),v)$; $\varkappa$, $\tilde\varkappa$; $P$, $D_Y$ | points of $S$ and of $\gamma_b$ with given $v$ or $u$; normalised derivatives of $r$; region below $S$, region inside $r_b$ in the past of $Y$ | 7.2; Lemma 7.1; proofs of Lemmas 7.1, 7.3 |

In Section 7 $u,v$ are null coordinates; elsewhere $u$ is the radial velocity and $v$ the momentum.
