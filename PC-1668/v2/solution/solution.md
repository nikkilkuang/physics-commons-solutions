# Theorem A, self-contained: a Kerr horizon collar with a lighter Kerr end of the same angular momentum

Problem PC-1668 (PC-001668). Claim type: negative result. Units $G=c=1$.

**Status: Theorem A is proved here unconditionally. The gluing step, which the earlier package took as a "standard extension" of a published theorem, is now proved. The proof rests on the textbook facts and the two exact computer calculations listed in Section 11. Reviewed in several rounds by AI reviewers with fresh context (`reviews/`). No human has checked it.**

How to read this document. Sections 1–9 and Appendices A and B contain the whole proof; no file of the earlier package is
needed. Section 4 quotes the gluing theorem of Chruściel and Delay literally and checks its hypotheses one by one
(table H1–H17 in Section 4.2). What that theorem does not state is proved in Section 4.4 and Appendix A; Appendix A is also
a direct proof of everything that is used from it. Section 10 (a strictly future cut) is an optional short corollary; Theorem A
does not use it. "Check $n$" refers to the scripts in `verify/` (Section 11); the proof does not rest on floating-point
computation. Remarks on how the document was produced and checked (the status line above, the evidence paragraphs of Section 11,
Sections 12 and 13) are not part of the proof.

| Step | Where | How it is established |
|---|---|---|
| Constraint map, Kerr slice, Green identity, charges | 2.1–2.3 | derived here; checks 1–3, 11 |
| Killing initial data (KIDs) of the annulus: exactly two | 2.4, App. B | proved here; the Weyl invariant is a computer-algebra identity (check 11) |
| Annulus, cut-off, supports | 3 | definitions |
| Projected solver for the constraints, with parameters | 4 | quoted theorem, hypothesis table, supplement; second, direct proof in App. A |
| The two charges detect the whole residual | 4.5 | proved here |
| Exact compact waves and formula (1), steps R1–R6 | 5 | proved here; checks 4, 5 |
| Two waves with negative total energy | 5.7 | exact rational arithmetic; check 6 |
| The lighter end: its charges are $(-1,0)$ per unit of $\varepsilon$ | 6.1 | proved here; check 7 |
| Final solve: expansion, Brouwer/degree; second proof by the implicit function theorem | 6.2–6.4 | proved here |
| Horizon: outermost, strictly area-minimizing | 7 | proved here; check 3 |
| No continuous symmetry | 8 | proved here |
| Corollary and exterior conditions | 9 | arithmetic; check 6 |

## 1. Statement

**Kerr reference.** $M=1$, $a=3/5$, $r_\pm=1\pm4/5$, so $r_+=9/5$, $r_-=1/5$. $(M_K,g_K,K_K)$ is the complete two-ended slice
$t_{\mathrm{BL}}=0$ of the maximal Kerr extension, $M_K\cong\mathbb R\times S^2$, and $S$ is its bifurcation sphere. $S$ cuts $M_K$ into the
*designated side* $M_+$, on which the Boyer–Lindquist radius $r$ runs over $(r_+,\infty)$, and the other side $M_-$. Sets that are
described by $r$ alone, such as $\{r\le r_a\}$ or $\{r>R\}$, are subsets of $M_+$, unless another space is named. The area of
$S$ is $A=4\pi(r_+^2+a^2)=72\pi/5$. The angular momentum is $|J|=Ma=3/5$.

**Theorem A.** Put $r_a=1801/1000>r_+$. There is $\varepsilon_0>0$ such that for every $\varepsilon\in(0,\varepsilon_0)$ there are smooth, complete,
asymptotically flat *vacuum* initial data $(M_K,g,K)$ with the following properties.

1. $(g,K)=(g_K,K_K)$ on $M_-\cup S\cup\{r_+<r\le r_a\}$. So all fields induced on $S$, and all jets of the data at $S$, are those of
   the Kerr bifurcation sphere.
2. On $\{r\ge22\}\subset M_+$, $(g,K)$ is the slice $t_{\mathrm{BL}}=0$ of the Kerr solution of mass $1-\varepsilon$ with the same signed angular
   momentum (Section 2.3), that is, with the same product $ma=3/5$ of mass and rotation parameter. So the designated end has $E=1-\varepsilon$, $P=0$ and ADM mass $m=1-\varepsilon$.
3. $S$ is a connected marginally outer trapped surface with $\theta_+=\theta_-=0$. It is outermost with respect to the designated
   end, and it has strictly less area than every other enclosure towards that end, including enclosures of finite perimeter.
4. The data can be chosen with no continuous symmetry: no non-trivial Killing field of $g$ preserves $K$. (Then item 2 holds on
   $\{r\ge24\}$.)
5. On the shell $\{r_a\le r\le22\}$ the data converge to the Kerr data in every $C^k$ as $\varepsilon\to0$, at the rate $O_k(\sqrt\varepsilon)$. On the end
   $\{r\ge22\}$ they converge in the weighted norms of Section 9.

*Terms in item 3.* The expansions $\theta_\pm$ are defined in Section 2.1. *Outermost* means: let $E\subset M_K$ be any open set with
smooth compact boundary ($\overline E$ is a smooth manifold with boundary $\partial E$) that is bounded towards the designated end, that is, $E\cap\{r>R\}=\emptyset$ for some $R$ ($E$ may contain
all, part or nothing of $M_-$ and $S$). If $\theta_+(\partial E)\le0$ with respect to the normal pointing out of $E$, then
$E\subset M_-\cup S$. So no weakly outer trapped surface encloses $S$ except $S$ itself, and none crosses $S$ into $M_+$ or lies in $M_+$
as the boundary of a bounded region. An *enclosure* of $S$ towards the designated end is a set $E\supset M_-$ of locally finite perimeter such that
$E\setminus M_-$ has finite volume; its area is $\mathrm{Per}(E)$. The enclosure $M_-$ has area $\mathrm{Area}(S)$. "Every other enclosure"
means that $E\setminus M_-$ has positive volume. A marginally outer trapped surface is *future* if $\theta_+=0\ge\theta_-$; $S$ satisfies this with $\theta_-=0$, and Section 10
gives a version with $\theta_-<0$.

**The proposed inequality.** Let $A$ be the area and $q$ the charge of $S$, let $m$ be the ADM mass of the designated end, and let $J\ge0$ be the angular momentum of $S$ that is to be defined. The inequality of the problem is
$$m^2\ \ge\ \frac A{16\pi}+\frac{q^2}2+\frac{\pi(q^4+4J^2)}A\qquad\text{whenever}\qquad A\ge4\pi\sqrt{q^4+4J^2} .\tag{1.1}$$
The second relation is the *branch condition*. (1.1) is to hold for all asymptotically flat data that satisfy the dominant energy condition and in which $S$ is a connected outermost future marginally outer trapped surface that minimizes area among
its enclosures towards the designated end. The data of Theorem A are of this kind, with $q=0$.

**Corollary.** Let $J(S)$ be any quantity determined by the fields induced on $S$ (the metric of $S$, the values of $g$ and $K$ along $S$, the electromagnetic field on $S$), or by any jet of the data at $S$, that equals
$|J_{\mathrm{KN}}|=m_0|a_0|$ on cross-sections of the horizon of the Kerr–Newman solution with mass $m_0$ and rotation parameter $a_0$, the bifurcation sphere included. For the data of Theorem A, $q=0$, $J(S)=3/5$,
$A\ge4\pi\sqrt{q^4+4J^2}$ holds strictly, and
$$\frac{A}{16\pi}+\frac{q^2}{2}+\frac{\pi(q^4+4J^2)}{A}=\frac9{10}+\frac1{10}=1>(1-\varepsilon)^2=m^2 .$$
So (1.1) fails for every such $J$, already for vacuum data, with or without continuity of $J$. (If $J$ is only required to take the Kerr–Newman value on cross-sections that do not meet the bifurcation sphere, use Corollary 10.1.)

*Idea of the proof.* On a fixed shell outside the horizon, interpolate between the Kerr slices of mass $1$ and $1-\varepsilon$ with the same $ma$.
The vacuum constraints can then be restored on the shell, except for two numbers: the charges that belong to the two Killing fields
$\partial_t,\partial_\phi$ of Kerr. The interpolation contributes $\varepsilon\,(-1,0)+O(\varepsilon^2)$ to them. Two compactly supported gravitational waves of
amplitude $O(\sqrt\varepsilon)$ with opposite angular momenta are added. One of them sits in the ergoregion, where $\partial_t$ is spacelike and a
wave can have negative Killing energy, and the total Killing energy of the two is negative. A wave enters the two charges with *minus* its Killing energy
and *minus* its angular momentum, the latter with the sign convention of Section 2.3 ((5.1) and (2)). So the waves contribute a positive multiple of $(1,0)$ to leading order, and suitable amplitudes cancel both charges exactly.
Nothing changes near the horizon, and the lighter end is paid for by the negative energy of the waves.

## 2. Conventions, the Kerr slice, and its Killing initial data

### 2.1 The constraint map in two forms

Initial data are a Riemannian metric $g$ and a symmetric tensor $K=\tfrac12\mathcal L_ng$, with $n$ the *future* unit normal. For a surface
with outward unit normal $\nu$, $H=\mathrm{div}\,\nu$ is its mean curvature and
$$\theta_\pm=\mathrm{tr}_S\,K\pm H \qquad(\text{expansions along } n\pm\nu).$$

*Form used by Chruściel–Delay* (their (2.1), p. 4). For $b=(K,g)$,
$$\Psi(b)=(J,\rho),\qquad J_i=2(-\nabla^jK_{ij}+\nabla_i\,\mathrm{tr}\,K),\qquad \rho=R(g)-|K|^2+(\mathrm{tr}\,K)^2 .\tag{2.1}$$

*Density form.* For $U=(g,P)$ with $P^{ij}=\sqrt g\,(K^{ij}-\mathrm{tr}\,K\,g^{ij})$ put
$$\Phi(U)=(\mathcal H,\mathcal M),\quad \mathcal H=\sqrt g\,R+\frac{\tfrac12(\mathrm{tr}\,P)^2-|P|^2}{\sqrt g},\quad
\mathcal M_j=\partial_i(P^{ik}g_{kj})-\tfrac12P^{ik}\partial_jg_{ik}.\tag{2.2}$$
Since $\mathrm{tr}\,P=-2\sqrt g\,\mathrm{tr}\,K$ and $|P|^2=g(|K|^2+(\mathrm{tr}\,K)^2)$, and $\mathcal M_j=\sqrt g\,\nabla^i(K_{ij}-\mathrm{tr}\,K\,g_{ij})$,
$$\mathcal H=\sqrt g\,\rho,\qquad \mathcal M_j=-\tfrac12\sqrt g\,J_j .\tag{2.3}$$
The passage $U\leftrightarrow b$ is an algebraic diffeomorphism; I write $b=\mathfrak b(U)$. Vacuum means $\Phi(U)=0$, equivalently $\Psi(b)=0$.
A prime or $D$ denotes a derivative with respect to the data; a star denotes the reference data ($g_*$, $K_*$, $U_*$, $b_*$ is the Kerr slice).

### 2.2 The Kerr slice

Coordinates $(r,z,\phi)$ with $z=\cos\theta$. For mass $m$ and rotation parameter $a$,
$$\Sigma=r^2+a^2z^2,\quad \Delta=r^2-2mr+a^2,\quad \mathsf D=(r^2+a^2)^2-a^2\Delta(1-z^2)=(r^2+a^2)\Sigma+2mra^2(1-z^2),$$
$$g_*=A_1dr^2+A_2dz^2+X^2d\phi^2,\qquad A_1=\frac\Sigma\Delta,\quad A_2=\frac{\Sigma}{1-z^2},\quad X^2=\frac{\mathsf D(1-z^2)}{\Sigma},\tag{2.4}$$
$$\partial_t=Nn+\beta\eta,\qquad \eta=\partial_\phi,\qquad N^2=\frac{\Sigma\Delta}{\mathsf D},\qquad \beta=-\frac{2mar}{\mathsf D}.\tag{2.5}$$
These are the data of the slice $t=0$ of the Kerr metric, which in Boyer–Lindquist coordinates is
$$\mathbf g=-N^2dt^2+A_1dr^2+A_2dz^2+X^2(d\phi+\beta\,dt)^2,\qquad \mathbf g_{tt}=-1+\frac{2mr}\Sigma,\quad \mathbf g_{t\phi}=-\frac{2mar(1-z^2)}\Sigma .$$
From $2NK_*=\mathcal L_{\partial_t-\beta\eta}g=-(d\beta\otimes\eta^\flat+\eta^\flat\otimes d\beta)$ on the slice, the only non-zero components of $K_*$ are
$$K_{r\phi}=-\frac{X^2\partial_r\beta}{2N},\qquad K_{z\phi}=-\frac{X^2\partial_z\beta}{2N},\qquad\text{so } \mathrm{tr}\,K_*=0 .\tag{2.6}$$
The slice is vacuum, $\Phi(U_*)=0$: $\mathrm{Ric}(\mathbf g)=0$ holds as an identity of rational functions in $(m,a,r,z)$ (check 11), and a spacelike hypersurface of a vacuum spacetime has vacuum data. (Check 1 confirms $\Phi(U_*)=0$ for the formulas (2.4)–(2.6) at random points with 60 digits.) All these fields are smooth on $\{r>r_+\}\times S^2$, including the axis: since
$\mathsf D-\Sigma^2=a^2(1-z^2)(r^2+2mr+a^2z^2)$, the angular part of $g_*$ is $\Sigma\,\mathring g+\frac{a^2(r^2+2mr+a^2z^2)}\Sigma\,\mathring\eta\otimes\mathring\eta$, where
$\mathring g$ is the round metric and $\mathring\eta=(1-z^2)d\phi$ is a smooth 1-form on $S^2$; and $K_*=-\frac{\mathsf D}{2N\Sigma}(d\beta\otimes\mathring\eta+\mathring\eta\otimes d\beta)$.

*Across $S$.* Near $S$ use $s\in(-s_0,s_0)$ with $r=r_++s^2$, $s>0$ on $M_+$. Then $A_1dr^2=4\Sigma\,ds^2/(r-r_-)$,
$N=s\sqrt{\Sigma(r-r_-)/\mathsf D}$, and $K_{s\phi}=2sK_{r\phi}=-X^2\partial_r\beta\sqrt{\mathsf D/(\Sigma(r-r_-))}$. Also $\partial_z\mathsf D=2a^2z\Delta$, so
$\partial_z\beta=O(s^2)$ and $K_{z\phi}=O(s)$. All of these are smooth in $s$; $g$ is even and $K$ is odd under the reflection $s\to-s$. So $S=\{s=0\}$ is
totally geodesic and the tangential part of $K$ vanishes on $S$: $H=\mathrm{tr}_S\,K=0$ and $\theta_+=\theta_-=0$ on $S$.

### 2.3 Green identity and charges

Let $(N,Y)$ be a function and a vector field, and $(h,p)$ a variation of $(g,P)$. Then
$$N\mathcal H'+2Y^j\mathcal M_j'=\mathcal A^{ij}h_{ij}+\mathcal D_{ij}p^{ij}+\partial_iB^i,\qquad \mathcal D_{ij}=-2NK_{ij}-(\mathcal L_Yg)_{ij},\tag{2.7}$$
$$\mathcal A^{ij}=\sqrt g(\nabla^i\nabla^jN-g^{ij}\Delta N)+NE^{ij}+(\mathcal L_YP)^{ij},\tag{2.8}$$
$$B^i=\sqrt g\big[N(\nabla_jh^{ij}-\nabla^i\,\mathrm{tr}\,h)-h^{ij}\nabla_jN+\mathrm{tr}\,h\,\nabla^iN\big]
+2Y^j(p^{ik}g_{kj}+P^{ik}h_{kj})-Y^iP^{kl}h_{kl}.\tag{2.9}$$
Here $\mathcal L_YP$ is the Lie derivative of a tensor density, and $E^{ij}$ comes from the undifferentiated $g$ in $\mathcal H$:
$$E^{ij}=-\sqrt g\big(R^{ij}-\tfrac12Rg^{ij}\big)+\frac{\mathrm{tr}\,P\,P^{ij}-2P^{ik}P_k{}^j}{\sqrt g}-\frac{g^{ij}}{2\sqrt g}\big(\tfrac12(\mathrm{tr}\,P)^2-|P|^2\big).$$

*Derivation.* $(\sqrt gR)'=\sqrt g(\nabla^i\nabla^jh_{ij}-\Delta\,\mathrm{tr}\,h)-\sqrt g(R^{ij}-\frac12Rg^{ij})h_{ij}$; two integrations by parts give the first bracket of (2.9). The
$p$-derivative of $\mathcal H$ is $(\mathrm{tr}\,P\,g_{ij}-2P_{ij})/\sqrt g=-2K_{ij}$. For the momentum part,
$2Y^j\mathcal M_j=2\partial_i(Y^jP^{ik}g_{kj})-P^{ik}(\mathcal L_Yg)_{ik}$; its variation contains $-P^{ik}(\mathcal L_Yh)_{ik}=(\mathcal L_YP)^{ik}h_{ik}-\partial_i(Y^iP^{kl}h_{kl})$. $\square$

*KIDs.* $(N,Y)$ is a **Killing initial data set (KID)** of vacuum data if $\mathcal A=0$ and $\mathcal D=0$. If $\xi=Nn+Y$ is a Killing field of a vacuum
development, then $(N,Y)$ is a KID, because the evolution equations with lapse $N$ and shift $Y$ are $\partial_tg=-\mathcal D$, $\partial_tP=\mathcal A$
(Hamilton's equations for $-\int(N\mathcal H+2Y^j\mathcal M_j)$, with $P^{ij}$ conjugate to $g_{ij}$, by (2.7)). For the Kerr slice
this gives the two KIDs
$$k_1=(N,\beta\eta)\ \ (\xi=\partial_t),\qquad k_2=(0,\eta)\ \ (\xi=\partial_\phi).\tag{2.10}$$
Check 2 confirms (2.7)–(2.9) at 60 digits for a random background, random $(N,Y)$ and random variations, and, on the Kerr slice, that $N\mathcal H'+2Y^j\mathcal M_j'=\partial_iB^i$ for both KIDs.

*Charges.* For a residual $F=(F_0,F_j)$ (densities, in the slots of $(\mathcal H,\mathcal M_j)$) put
$$\mathcal P(F)=\Big(\frac1{16\pi}\int(NF_0+2\beta F_\phi)\,,\ \frac1{8\pi}\int F_\phi\Big)\qquad(\text{measure }dr\,dz\,d\phi).\tag{2.11}$$
The two entries are $\frac1{16\pi}\int(N_aF_0+2Y_a^jF_j)$ for $k_a=(N_a,Y_a)$, $a=1,2$. The integral is over the region under consideration; in Sections 4.5 and 6 this is $\Omega$.

**Lemma 2.1.** If a smooth variation $V=(h,p)$ vanishes to infinite order at the boundary of the region of integration (for example, if it has
compact support), then $\mathcal P(D\Phi_*V)=0$.

*Proof.* (2.7) with $\mathcal A=\mathcal D=0$, and $\int\partial_iB^i=0$. $\square$

*Signed angular momentum.* $\mathsf j:=\frac1{8\pi}\oint_{r}P^r{}_\phi\,dz\,d\phi$ does not depend on $r$, by $\mathcal M_\phi=0$ and axial symmetry. By (2.6),
$P^r{}_\phi=-\mathsf D^2(1-z^2)\partial_r\beta/(2\Sigma^2)\to-3ma(1-z^2)$ as $r\to\infty$, so $\mathsf j=-ma$. (With this sign of $K$, $\mathsf j$ is minus the usual $J$. "Same signed angular
momentum" means the same $\mathsf j$, that is, the same $ma$.)

### 2.4 The KIDs of an open piece of the Kerr slice

**Lemma 2.2.** Let $0<|a|<m$, and let $U$ be a connected open subset of $\{r>r_+\}$ in a spacelike hypersurface of the Kerr exterior (for example the slice
$t_{\mathrm{BL}}=0$). The KIDs of the induced data on $U$ are exactly the restrictions of $c_1\partial_t+c_2\partial_\phi$, $c_1,c_2\in\mathbb R$. On the slice $t_{\mathrm{BL}}=0$ they are
$\mathrm{span}\{k_1,k_2\}$.

*Proof.* (i) *Extension.* By Appendix B, a KID $(N',Y')$ on $U$ is the restriction of a Killing field $\xi$ defined on a spacetime neighbourhood of $U$, $\xi=N'n+Y'$ on
$U$.

(ii) *$\xi^r=\xi^z=0$.* The two quadratic Weyl invariants of Kerr are the real part and, up to sign, the imaginary part of
$$W_1=\frac{48m^2}{(r+iaz)^6}\tag{2.12}$$
(Abdelqader–Lake, arXiv:1412.8757, Eq. (A.2); check 11 proves it as an identity of rational functions in $(m,a,r,z)$, together with $\mathrm{Ric}=0$). A Killing field annihilates both, because its local flow consists of isometries that preserve the orientation. $W_1$ is a holomorphic
function of $\zeta=r+iaz$ with $dW_1/d\zeta\ne0$, so $\xi^r+ia\,\xi^z=0$. The components are real and $a\ne0$, so $\xi^r=\xi^z=0$.

(iii) *$\xi^t,\xi^\phi$ are constant.* Work off the axis. Let $G_{AB}(r,z)$, $A,B\in\{t,\phi\}$, be the $(t,\phi)$ block of the Kerr metric; $\det G=-\Delta(1-z^2)\ne0$, and
$G_{aA}=0$ for $a\in\{r,z\}$. The $(a,B)$ Killing equations are $G_{AB}\partial_a\xi^A=0$, so $\partial_r\xi^A=\partial_z\xi^A=0$. The $(\phi,\phi)$ equation divided by $2G_{\phi\phi}$ is
$\beta\,\partial_\phi\xi^t+\partial_\phi\xi^\phi=0$, since $G_{t\phi}/G_{\phi\phi}=\beta$. The coefficients $\partial_\phi\xi^A$ do not depend on $r$, and $\partial_r\beta\not\equiv0$ on open sets, so
$\partial_\phi\xi^t=\partial_\phi\xi^\phi=0$. The $(t,\phi)$ equation is now $\beta\,\partial_t\xi^t+\partial_t\xi^\phi=0$, and $\partial_t\xi^A=0$ in the same way. So $\xi=c_1\partial_t+c_2\partial_\phi$ locally.
$U$ minus the axis is connected (the axis consists of curves, and $\dim U=3$), so the constants are global, and by continuity the formula holds on the axis. $\square$

Check 8 gives an independent confirmation for $m=1$, $a=3/5$ at $r=2$, $z=1/3$: in exact rational arithmetic, the linear conditions
$\mathcal L_\xi g=0$, $\mathcal L_\xi\mathrm{Riem}=0$, $\mathcal L_\xi\nabla\mathrm{Riem}=0$ on the 1-jet of $\xi$ have a solution space of dimension 2.

### 2.5 Notation used later (for reference)

| Symbol | Meaning | Where |
|---|---|---|
| $U=(g,P)$, $b=(K,g)$, $\mathfrak b$ | data in density form and in the form of the source; $b=\mathfrak b(U)$ | 2.1 |
| $\Phi$, $\Psi$ | constraint maps in these two forms | (2.2), (2.1) |
| $k_a=(N_a,Y_a)$ and $e_a=(-Y_a,N_a)$ | the two KIDs; the same in the order and sign of the source | (2.10); 4.2, H13 |
| $\mathcal P$, $\mathsf j$ | the two charges of a residual; signed angular momentum | (2.11); 2.3 |
| $x$, $\varphi=x^2$, $\psi=e^{-1/x}$, $\Phi_\varphi$ | defining function, weights, weight operator $(\varphi\,\cdot\,,\varphi^2\,\cdot\,)$ | Section 3; 4.1 |
| $\mathcal K_0$, $w(b)$ | span of $e_1,e_2$; the correction of the data $b$ | Lemma 4.1; Prop. 4.2 |
| $V_{\mathrm{raw}}$, $V_n$, $V_1$, $V_2$ | raw wave, exact wave, the two normalized waves | 5.1, (5.12), (5.18) |
| $q(\cdot)$, $q_i=(\hat\kappa_i,s_i)$, $c$ | quadratic charge, charge of $V_i$, normalization | (5.1), (5.18), (5.19) |
| $\mathsf A_{\varepsilon,\xi}$, $\mathsf W_{\varepsilon,\xi}$, $\varrho_\varepsilon(\xi)$ | approximate perturbation, correction, rescaled charges | (6.2), (6.4), (2) |
| $T_0$, $L_0$, $\mathfrak H$, $\mathcal X$, $\mathcal Y$, $\mathcal Z$ | operators and spaces of the linear theory | A.1, A.3, A.4 |

Symbols with a local meaning: $E$ is the energy of an end (Sections 1 and 6.3) and a region in $M_K$ (Sections 1, 7 and 10); with two indices, $E^{ij}$ is the tensor in (2.8) and (5.8), and $E_{ij}$ the symmetrized derivative in Section 5.2 (c). $J$ is the angular momentum that is to be defined; in Section 2.3 it is the usual angular momentum of Kerr, and in Sections 2.1 and 4 and in Appendix A the momentum constraint. $f$ has its own meaning in each section where it occurs. $\kappa_i,\hat\kappa_i$ are ring values (Section 5.7), $\kappa_p$ is a chart (A.3), $\kappa(r)$ is a cut-off (Section 8). $p$ is a variation of $P$ in Sections 2 and 5 and a point of $\Omega$ in Appendix A. $P$, $P^*$, $P_b^*$ without indices in Section 4 and Appendix A are the
linearized constraint operator of the source and its adjoint, not the momentum; only in the pairs $(g,P)$, $(g',P')$ and the variation $(h,p)$ in Lemmas 4.1 and 4.3 and their proofs are $P$, $P'$ and $p$ the momentum and its variation. $\phi$ is the angle; $\phi$ in quotations from the source is the weight $\varphi$. $s$ is the parameter of the weight in Section 4 (there $s=1$), the sign of a wave in Section 5, the coordinate with $r=r_++s^2$ in Sections 2.2, 7 and 10, and a Sobolev exponent in A.5 and A.6. $n$ is the future unit normal, the wave number in Section 5, and the dimension in
quotations from the source. $b$ is the pair $(K,g)$; in Section 5, $b$, $b_i$ are profiles of waves. $h$ is a variation of $g$; in Appendix B, $h=\mathcal L_\xi\mathbf g$; as an index of $D_h$ and $V_h$ in Appendix A it is the step of a difference quotient. $\eta$ is the field $\partial_\phi$ in Sections 2–6 and a small parameter in Sections 8–10 and Appendix B (in Section 8 it is $\eta(\varepsilon)$, in Section 10 an independent parameter). $t$ is the time coordinate in Sections 1, 2, 8, 10 and Appendix B, a parameter of the weights in Section 4, and a Sobolev exponent in A.5 and A.6. $c$ is the number (5.19); $c_1$, $c_2$, $c_a$ are constants; $c_q$ are coefficient functions in A.5.

## 3. The annulus and the approximate data

```text
r = 9/5     1801/1000                                                           22
  S ───────────┼───────────── shell Ω (the data are corrected here) ─────────────┼────────►
     Kerr,     │  tube T1       ergoregion      χ: 0 → 1            tube T2      │   Kerr,
     mass 1    │  r ≈ 1.8036    r ≤ 2           for 5 ≤ r ≤ 10      r ≈ 20.208   │   mass 1−ε
               │  wave, s = +1                  (interpolation)     wave, s = −1 │   same m·a
```

*Annulus.* $r_a=1801/1000$, $r_b=22$, $\Omega=\{r_a<r<r_b\}\subset M_+$, $\overline\Omega=[r_a,r_b]\times S^2$. The ergoregion $\{\Delta<a^2(1-z^2)\}$ reaches $r=2$ on the
equator, so $\overline\Omega$ meets it.

*Outer data.* For small $\varepsilon\ge0$ let $U_\varepsilon$ be the pair $(g,P)$ of the slice $t_{\mathrm{BL}}=0$ of Kerr with mass $m_\varepsilon=1-\varepsilon$ and $a_\varepsilon=\frac{3/5}{1-\varepsilon}$, written in the same
coordinates $(r,z,\phi)$. Then $m_\varepsilon a_\varepsilon=3/5$: the signed angular momentum is that of $U_0=U_*$. Its horizon radius
$m_\varepsilon+\sqrt{m_\varepsilon^2-a_\varepsilon^2}$ is decreasing in $\varepsilon$ and equals $9/5$ at $\varepsilon=0$. So $U_\varepsilon$ is smooth on $\{r\ge r_a\}$, and smooth in $\varepsilon$.

*Interpolation.* Fix $\chi\in C^\infty(\mathbb R)$, $\chi=0$ for $r\le5$, $\chi=1$ for $r\ge10$. The interpolation between the two slices is $U_*+\chi(r)(U_\varepsilon-U_*)$; it is used in (6.2).

*Tubes.* Section 5 uses two thin tubes around equatorial circles,
$$\mathcal T_i=\{|r-r_i|<\ell,\ |z|<\ell\},\qquad r_1=\tfrac{496}{275}=1.8036\ldots,\quad r_2=\tfrac{485}{24}=20.208\ldots,\quad 0<\ell\le10^{-3}.$$
$\mathcal T_1$ lies in $\{\chi=0\}$ and $\mathcal T_2$ in $\{\chi=1\}$.

*Compact set for all sources.* $\mathcal C=\{\tfrac{18015}{10000}\le r\le21\}\subset\Omega$. It contains both tubes and $\{5\le r\le10\}$. Every constraint residual to be corrected below is supported in $\mathcal C$.

*Defining function and weights.* $x\in C^\infty(\overline\Omega)$, a function of $r$ alone, $x=r-r_a$ for $r\le r_a+\frac14$, $x=r_b-r$ for $r\ge r_b-\frac14$, and $\frac14\le x\le\frac12$
in between. Put
$$\varphi=x^2,\qquad \psi=e^{-1/x}.\tag{3.1}$$

## 4. Correcting the constraints up to the KIDs

### 4.1 The theorem that is used, quoted

Source: P. T. Chruściel, E. Delay, *On mapping properties of the general relativistic constraints operator in weighted function spaces, with applications*,
arXiv:gr-qc/0301073v2 (87 pages; page and equation numbers below are those of this version). Notation there: $\overline M=M\cup\partial M$; $n=\dim M$; $x$ is a
defining function of $\partial M$; $P^*$ is the formal $L^2$ adjoint, their (2.4), of the linearization $P$, their (2.2), of $\Psi$; $\Phi(x,y)=(\phi x,\phi^2y)$, their
(2.9) (their $\phi$ is my $\varphi$; this $\Phi$ is not the density map (2.2), and outside descriptions of the source I write it $\Phi_\varphi$). Statements and equations of the source are cited with the prefix CD. Further, $\|u\|^2_{H^k_{\phi,\psi}}=\int\sum_{i\le k}\phi^{2i}|\nabla^{(i)}u|^2\psi^2d\mu$, their (A.1);
$W^{k,\infty}_\phi$ is the space with $\phi^i|\nabla^{(i)}u|\in L^\infty$, $i\le k$ (p. 58). The weighted Hölder space $C^{k,\alpha}_{\phi,\upsilon}$, with a second weight $\upsilon$, has the norm
$$\sup_x\sum_{i\le k}\Big(\upsilon\phi^i|\nabla^{(i)}u|(x)+\sup_{0<d(x,y)\le\phi(x)/2}\upsilon(x)\phi^{i+\alpha}(x)\frac{|\nabla^{(i)}u(x)-\nabla^{(i)}u(y)|}{d(x,y)^\alpha}\Big)$$
(p. 58), and $C^\infty_{\phi,\upsilon}$ consists of the $u$ that are in $C^{k,\alpha}_{\phi,\upsilon}$ for every $k$ (p. 27). These spaces occur only in the quotations below and in rows H5, H11, H12 and H17 of the table; the proof
does not use them.

> **CD Theorem 5.9** (p. 25). Let $\overline M$ be a compact manifold with boundary, let $s>0$, $k>n/2$ and suppose that $g_0$ is a metric on $M$ which has
> $(W^{k+4,\infty}_{x^2},k+4)$–behavior at $\partial M$, with
> $$x^4|\mathrm{Ric}(g_0)|_{g_0}\to_{x\to0}0,\tag{CD 5.10a}$$
> $$x|\nabla\nabla x|_{g_0}\to_{x\to0}0,\tag{CD 5.10b}$$
> $$K_0\in x^{-2}W^{k+3,\infty}_{x^2}(g_0),\qquad x^2|K_0|_{g_0}+x^4|\nabla K_0|_{g_0}\to_{x\to0}0.\tag{CD 5.10c}$$
> There exists $\epsilon>0$ such that for all $(K,g)$ in $x^{-2}W^{k+3,\infty}_{x^2}(g_0)\times W^{k+4,\infty}_{x^2}(g_0)$ for which
> $$\|(K-K_0,g-g_0)\|_{x^{-2}W^{k+3,\infty}_{x^2}(g_0)\times W^{k+4,\infty}_{x^2}(g_0)}<\epsilon,$$
> and for all pairs $(\delta J,\delta\rho)\in H^{k+1}_{x^2,e^{s/x}}(g)\times H^k_{x^2,e^{s/x}}(g)$ satisfying
> $$\|(\delta J,\delta\rho)\|_{H^{k+1}_{x^2,e^{s/x}}(g)\times H^k_{x^2,e^{s/x}}(g)}<\epsilon$$
> there exists a solution $(\delta K,\delta g)=e^{-2s/x}\Phi^2P^*(Y,N)\in x^2H^{k+2}_{x^2,e^{s/x}}(g)\times x^4H^{k+2}_{x^2,e^{s/x}}(g)$, close to zero, of the equation
> $$\pi_{\mathcal K_0^{\perp_g}}e^{2s/x}\left\{\binom J\rho(K+\delta K,g+\delta g)-\binom J\rho(K,g)\right\}=\pi_{\mathcal K_0^{\perp_g}}e^{2s/x}\binom{\delta J}{\delta\rho}.\tag{CD 5.11}$$

> **CD Corollary 5.11** (p. 27). Under the hypotheses of the preceding proposition [CD Proposition 5.10, p. 26], if $(\delta J,\delta\rho)\in
> C^\infty_{x^2,e^{s/x}}(g)\times C^\infty_{x^2,e^{s/x}}(g)$, and if $(K,g)\in C^\infty(\overline M)\times C^\infty(\overline M)$, then the solution given by CD Theorem 5.9 is in
> $x^2C^\infty_{x^2,e^{s/x}}(g)\times x^4C^\infty_{x^2,e^{s/x}}(g)\subset C^\infty(\overline M)\times C^\infty(\overline M)$. In fact $(\delta K,\delta g)$ can be smoothly extended by zero
> across $\partial M$.

CD Proposition 5.10 (pp. 26–27) assumes in addition $k\ge k_0:=\lfloor n/2\rfloor+1$, that $g_0$ has $(C^{k+4,\alpha}_{x^2,1},k+5)$–behavior at $\partial M$, that $(K,g)\in
x^{-2}C^{k+3,\alpha}_{x^2,1}(g_0)\times C^{k+4,\alpha}_{x^2,1}(g_0)$ is $\epsilon$-close to $(K_0,g_0)$ in the norm of CD Theorem 5.9 with $k=k_0$, and that the source is $\epsilon$-small in
$C^{k_0+1,\alpha}_{x^2,e^{t/x}}\times C^{k_0,\alpha}_{x^2,e^{t/x}}$ and in $H^{k_0+1}_{x^2,x^{-n}e^{t/x}}\times H^{k_0}_{x^2,x^{-n}e^{t/x}}$ for some $t>0$. Its conclusion, weighted Hölder regularity of the solution, is not used here. In all these statements $\mathcal K_0$ is the kernel of
$\Phi P_0^*:\mathring H^1_{\phi,\psi}(g_0)\times\mathring H^2_{\phi,\psi}(g_0)\to L^2_\psi(g_0)\times L^2_\psi(g_0)$ (CD Proposition 3.3, p. 11), $P_0^*$ is $P^*$ at $(K_0,g_0)$, and $\pi_{\mathcal K_0^{\perp_g}}$ is
the $L^2_\psi(g)$-orthogonal projection onto the complement of $\mathcal K_0$ (p. 11).

*The weight.* The text before CD Theorem 5.9 says "$\phi=x^2$ and $\psi=e^{s/x}$". The theorem is CD Theorem 3.9 (p. 14) with $\psi=e^{-s/x}$: CD Theorem 3.9 has the correction
$\Phi\psi^2\Phi P^*(Y,N)$ and the factor $\psi^{-2}$ in front of the braces, and in CD Theorem 5.9 these are $e^{-2s/x}\Phi^2P^*(Y,N)$ and $e^{2s/x}$; the source condition
$\psi^{-2}(\delta J,\delta\rho)\in H_{\phi,\psi}$ of CD Theorem 3.9 is then exactly the stated $(\delta J,\delta\rho)\in H_{x^2,e^{s/x}}$. So $\psi=e^{-s/x}$ in the definition of $\mathcal K_0$ and of the
projection. (The estimates in the proof on p. 26 hold for both signs, since they only need $s\ne0$.) I use $s=1$, which is (3.1).

*The Hölder statements.* CD Theorem 5.9 belongs to $\psi=e^{-s/x}$. CD Proposition 5.10 is printed for every $t>0$, with the Hölder weight $e^{t/x}$ and the Sobolev weight $x^{-n}e^{t/x}$, and does not say how $t$ is related to $s$. The text before it (p. 26) says that $e^{s/x}$ can be replaced
by $x^{2a}e^{s/x}$ in CD Theorem 5.9 for any $a\in\mathbb R$ ("we leave the details to the reader"), and that this is needed to pass to Hölder spaces. So I read CD Proposition 5.10 as a statement about $\psi=x^ne^{-t/x}$. For this weight the indicated argument closes: the scaled interior estimate (CD 5.13), p. 26, which is
(CD B.4), p. 61, is applied in CD Proposition 3.16 (p. 17) to potentials $(Y,N)\in L^2_\psi$ with the Hölder weight $\psi^2e^{t/x}$; it needs $\psi^2e^{t/x}x^{-n}\le C\psi$, and here the two sides are equal for $C=1$. For $\psi=e^{-s/x}$ the same condition says $t<s$, and the inclusion (CD 3.25), p. 17, needs
$\int_0x^8e^{(2s-4t)/x}dx<\infty$, that is $t\ge s/2$. I keep $\psi=e^{-1/x}$, for which $t=\frac12$ is admissible (row H17). The proof in Section 4.4 does not depend on this, because it does not use the Hölder statements: smoothness of the correction on $\overline\Omega$ and its extension by zero are proved in Section A.5.

### 4.2 Hypothesis table

Setting: $\overline M=\overline\Omega$, $n=3$, $s=1$, $t=\frac12$, $(K_0,g_0)=b_*=(K_*,g_*)$, $x$ as in Section 3, base data $b=(K,g)$ smooth on $\overline\Omega$ and close to $b_*$ in
$C^6(\overline\Omega)$, sources $(\delta J,\delta\rho)=-\Psi(b)$ smooth and supported in $\mathcal C$.

| # | Hypothesis | Where in gr-qc/0301073v2 | Our setting | Why it holds |
|---|---|---|---|---|
| H1 | $\overline M$ is a compact manifold with boundary | CD Thm 5.9, p. 25; also CD Prop. 5.10, p. 26 | $\overline\Omega=[r_a,r_b]\times S^2$ | Compact and smooth; $\partial\Omega$ is two spheres. Connectedness of $\partial M$ is not assumed there: the estimates are local at $\partial M$ (App. C.1, D.1, pp. 63–64, 67) and $\mathcal K$ is any compact set (CD Prop. 3.3) |
| H2 | $s>0$, $k>n/2$; $k\ge k_0=\lfloor n/2\rfloor+1$ | CD Thm 5.9; CD Prop. 5.10 | $s=1$, $n=3$, $k_0=2$ | $k=2$ is used; every $k\ge2$ is admissible |
| H3 | $(K_0,g_0)$ solves the constraints | CD §3, first sentence, p. 10; (CD 2.1), p. 4 | the Kerr slice | $\Psi(b_*)=0$ (Section 2.2; exact, by check 11); no cosmological constant in (CD 2.1) |
| H4 | $g_0$ has $(W^{k+4,\infty}_{x^2},k+4)$–behavior: there is a metric $g_{\overline M}$ of class $C^{k+4}(\overline M)$ with $g_0-g_{\overline M}\in W^{k+4,\infty}_{x^2}$ | CD Thm 5.9; CD Def. 5.3, p. 22 | $g_{\overline M}=g_*$ | $r_a>r_+$, so $g_*$ is smooth and positive definite up to $\partial\Omega$; the difference is $0$ |
| H5 | $(C^{k+4,\alpha}_{x^2,1},k+5)$–behavior | CD Prop. 5.10, p. 26; CD Def. 5.3 | the same choice | the same |
| H6 | $x^4\lvert\mathrm{Ric}(g_0)\rvert\to0$ | (CD 5.10a), p. 25 | $\mathrm{Ric}(g_*)$ bounded on $\overline\Omega$ | smooth up to $\partial\Omega$ |
| H7 | $x\lvert\nabla\nabla x\rvert\to0$ | (CD 5.10b), p. 25 | $\nabla\nabla x$ bounded | $x\in C^\infty(\overline\Omega)$, $dx\ne0$ on $\partial\Omega$ |
| H8 | $K_0\in x^{-2}W^{k+3,\infty}_{x^2}$; $x^2\lvert K_0\rvert+x^4\lvert\nabla K_0\rvert\to0$ | (CD 5.10c), p. 25 | $K_*\in C^\infty(\overline\Omega)$ | $x^{2i}\nabla^{(i)}(x^2K_*)$ is bounded for each $i$, and $K_*,\nabla K_*$ are bounded |
| H9 | $(K,g)$ close to $(K_0,g_0)$ in $x^{-2}W^{k+3,\infty}_{x^2}\times W^{k+4,\infty}_{x^2}$ with $k=k_0=2$ | CD Thm 5.9, p. 25; CD Prop. 5.10, p. 26 | $\lVert b-b_*\rVert_{C^6(\overline\Omega)}\le\delta$ | this weighted norm is $\le C\lVert b-b_*\rVert_{C^5\times C^6(\overline\Omega)}$, because $x\le\frac12$ is smooth. The data of Section 6 satisfy $\lVert b-b_*\rVert_{C^6}=O(\sqrt\varepsilon)$ |
| H10 | $(\delta J,\delta\rho)$ in, and small in, $H^{k+1}_{x^2,e^{1/x}}\times H^k_{x^2,e^{1/x}}$ | CD Thm 5.9, p. 25 | $-\Psi(b)$, supported in the fixed compact set $\mathcal C\subset\Omega$ | $x\ge x_{\mathcal C}>0$ on $\mathcal C$, so the norm is $\le C(\mathcal C)\lVert\Psi(b)\rVert_{C^3\times C^2}$. In Section 6 it is $O(\varepsilon)$ |
| H11 | the source small in $C^{k_0+1,\alpha}_{x^2,e^{t/x}}\times C^{k_0,\alpha}_{x^2,e^{t/x}}$ and $H^{k_0+1}_{x^2,x^{-n}e^{t/x}}\times H^{k_0}_{x^2,x^{-n}e^{t/x}}$ | CD Prop. 5.10, pp. 26–27 | the same source, $t=\frac12$ | the same: compact support, so this holds for every $t>0$; on the weight $\psi$ that belongs to $t$ see 4.1 |
| H12 | $(\delta J,\delta\rho)\in C^\infty_{x^2,e^{s/x}}$, $(K,g)\in C^\infty(\overline M)$ | CD Cor. 5.11, p. 27 | smooth compactly supported source; smooth base data | the same. The conclusion, that the correction extends smoothly by $0$ across $\partial\Omega$, is not taken from here; it is proved in Section A.5 |
| H13 | the kernel $\mathcal K_0$ | CD Prop. 3.3, p. 11; (CD 2.4), p. 5 | $\mathcal K_0=\mathrm{span}\{e_1,e_2\}$, $e_1=(-\beta\eta,N)$, $e_2=(-\eta,0)$ in the order $(Y,N)$ | Lemma 4.1 below |
| H14 | interior ellipticity, scaling property, inequality (CD 3.4), asymptotic condition; $\mathrm{Ric}(g_0)\in\phi^{-2}W^{k+2,\infty}_\phi$; differentiability of (CD 3.13) | CD Cor. 2.4, p. 6; CD Lemma B.1, p. 61 and the example $\upsilon=e^{-s/x}$ (their $\varphi$), $\phi=x^2$, pp. 61–62; CD Prop. 3.3, p. 11; CD Def. 4.1 b), CD Lemma 4.3, pp. 20–21; CD Thm 3.6, p. 13; CD Thm 3.9, p. 14 | – | consequences of H4–H8, not separate assumptions: ellipticity is CD Cor. 2.4; the scaling property is stated on p. 25 before CD Thm 5.9 and shown at the end of App. B; (CD 3.4) and the asymptotic condition are verified in the proof of CD Thm 5.9 (p. 26). CD Thm 3.6 (p. 13) also asks for $\mathrm{Ric}(g_0)\in\phi^{-2}W^{k+2,\infty}_\phi$; this holds because $g_*$ is smooth on $\overline\Omega$. CD Thm 3.9 (p. 14) also assumes that the map (CD 3.13) is differentiable near zero; this is (O2), proved in Lemma A.4 |
| H15 | anything about the causal character of the KIDs, or the ergoregion | none | $\overline\Omega$ meets the ergoregion | The theorem only involves the Riemannian metric $g$, the tensor $K$ and $P^*$. It has no hypothesis on $N^2-\lvert Y\rvert^2$. The ergoregion enters only through formula (1) |
| H16 | continuity of the solution in $(K,g)$ and in the source | **not stated** in CD Thm 5.9 or CD Prop. G.1 (pp. 77–78) | needed for the degree argument | proved in Section 4.4; a second time, with a Lipschitz bound, in Appendix A |
| H17 | conditions on the weights in the abstract theorems behind CD Thm 5.9 and CD Prop. 5.10 (used in the source, not repeated in these statements) | (CD A.2), p. 58; (CD B.1)–(CD B.3), pp. 60–61; (CD 3.15)–(CD 3.18), (CD 3.20), p. 15; CD Def. 3.12, p. 16; (CD 3.25), p. 17 | $\phi=x^2$, $\psi=e^{-1/x}$, Hölder weight $\psi^2e^{t/x}=e^{-3/(2x)}$ | (CD B.1) is the inclusion $\kappa_p(B_1)\subset\Omega$ of Section A.3; the factor $\lambda$ there is allowed (footnote 15 on p. 60); $x^2\partial_x$ multiplies $e^{c/x}$ by the constant $-c$, so the derivative conditions hold; (A.5) gives the comparison on balls of radius comparable to $\phi(p)$; (CD 3.20): $\psi^2\phi^2e^{3/(2x)}=x^4e^{-1/(2x)}$ is bounded; (CD 3.25): the integrand is $x^8$; CD Def. 3.12 follows from (CD B.4), because $x^{-3}e^{-1/(2x)}$ is bounded |

**Lemma 4.1 (H13).** $\mathcal K_0=\mathrm{span}\{e_1,e_2\}$.

*Proof.* By (2.3), $J=-2\mathcal M/\sqrt g$ and $\rho=\mathcal H/\sqrt g$. At vacuum data the factor $1/\sqrt g$ is not differentiated, so for compactly supported variations $V=(Q,h)$ of
$(K,g)$, with the corresponding variation $(h,p)$ of $(g,P)$,
$$\int\langle(Y,N),P(Q,h)\rangle d\mu=\int(Y^iJ'_i+N\rho')\,d\mu=\int\big(N\mathcal H'+2(-Y)^i\mathcal M'_i\big)\,dr\,dz\,d\phi .$$
$(Q,h)\leftrightarrow(h,p)$ is a pointwise linear isomorphism. So $P_0^*(Y,N)=0$ if and only if $(N,-Y)$ is a KID of $b_*$, by (2.7). An element of $\mathcal K_0$ is in $H^1_{\mathrm{loc}}\times
H^2_{\mathrm{loc}}$ and satisfies $\mathcal L_Yg_*=2NK_*$, $\nabla\nabla N=\Lambda(Y,\nabla Y,N)$ with $\Lambda$ linear with smooth coefficients (invert the trace reversal $\alpha(S)=S-(\mathrm{tr}\,S)g$). Since
$\nabla\nabla Y$ is a linear combination of $\nabla\mathcal L_Yg_*$ and $\mathrm{Riem}*Y$, bootstrapping these two equations shows that $(Y,N)$ is smooth in $\Omega$. By Lemma 2.2,
$(N,-Y)\in\mathrm{span}\{k_1,k_2\}$. Conversely, $e_1$ and $e_2$ are smooth on $\overline\Omega$. With cut-offs $\chi_j=\chi_0(jx)$, $\chi_0=0$ on $[0,1]$ and $\chi_0=1$ on $[2,\infty)$, one has
$x^{2i}|\nabla^{(i)}\chi_j|\le C$, and $\psi=e^{-1/x}$ is bounded, so $\chi_je_a\to e_a$ in $H^1_{x^2,\psi}\times H^2_{x^2,\psi}$. So $e_a\in\mathring H^1\times\mathring H^2$, and $e_a\in\mathcal K_0$. $\square$

### 4.3 What the quoted theorem gives, and what it leaves open

Apply the theorem to $b$ with source $-\Psi(b)$. Since $\Psi(b)+(\delta J,\delta\rho)=0$, (CD 5.11) reads $\pi_{\mathcal K_0^{\perp_g}}\psi^{-2}\Psi(b+w)=0$ with $w=(\delta K,\delta g)$. That is,
$$\Psi(b+w)=\psi^2\big(\hat g(Y',\cdot),N'\big),\qquad(Y',N')\in\mathcal K_0,\tag{4.1}$$
where $\hat g$ is the metric used to identify vector fields with covector fields in the pairing. Four points are not in the printed text, are left to its reader, or need a correction:

* (O1) continuity of $w$ in $b$ (H16). The source removes the projection with CD Lemma 3.18 (p. 19), which assumes that the finite-dimensional maps are continuous. Its applications (proof of CD Theorem 8.1, p. 37; CD Section 8.6, p. 50) and the similar arguments with one parameter (CD Section 8.6, p. 50; CD Section 8.9, pp. 55 and 57)
  check the limit or the sign of these maps and use their continuity without proof;
* (O2) the proof that the nonlinear map (CD 3.13) is differentiable: "Here one should use weighted Moser inequalities, which can be established by the methods of [26] together with the scaling
  arguments of Appendix B" (p. 26);
* (O3) the proof of CD Proposition 5.10: "the details are left to the reader" (p. 26). This concerns the weight $\psi$ (Section 4.1), and whether $\epsilon$ depends on $k$, which matters for CD Corollary 5.11. (The source also says that a bootstrap "does not appear to work for solutions in Sobolev
  spaces", p. 18. Section A.5 contains one, and a remark at its end on why it works here.)
* (O4) the weak equation (CD 3.7), p. 12, for $(K,g)\ne(K_0,g_0)$; see the first fact in Section 4.4.

(O1) is proved in Section 4.4 and (O2) in Lemma A.4, both in the present setting. (O4) is a harmless slip, corrected in Section 4.4. (O3) is not needed: Section A.5 proves without Hölder spaces that the correction is smooth on $\overline\Omega$ and extends by zero.

### 4.4 The solver with parameters

**Proposition 4.2.** Let $\mathcal C\subset\Omega$ be compact. There are $\delta>0$ and $C$ such that every $b=(K,g)$, smooth on $\overline\Omega$, with $\|b-b_*\|_{C^6(\overline\Omega)}\le\delta$ and
$\mathrm{supp}\,\Psi(b)\subset\mathcal C$, has a correction $w=w(b)$, smooth on $\overline\Omega$ and vanishing to infinite order on $\partial\Omega$, such that

1. (4.1) holds, with $\hat g$ a smooth Riemannian metric on $\overline\Omega$;
2. $\|w(b)\|_{C^2(\overline\Omega)}\le C\|\Psi(b)\|_{C^3(\mathcal C)}$;
3. $b\mapsto w(b)$ is continuous from the $C^6(\overline\Omega)$ topology to $C^2(\overline\Omega)$;
4. $\|w(b)\|_{C^m(\overline\Omega)}\le C_m$, with $C_m$ depending only on $m$, $\mathcal C$ and a bound for $\|b\|_{C^{m+6}(\overline\Omega)}$.

*First proof: from the quoted theorem.* Take $k=2$. Existence of a small solution and (4.1) (with $\hat g=g_b$, the metric of $b$) are CD Theorem 5.9, whose hypotheses were
checked in Section 4.2. That theorem gives no bound for $(Y,N)$, and it does not say whether the solution is unique or continuous in $b$. So I go through its proof once more, with $b$ as a parameter. Write
$$F_b(y)=\psi^{-2}\big\{\Psi(b+\psi^2\Phi_\varphi^2P_b^*y)-\Psi(b)\big\},\qquad f_b=\pi_bF_b,\qquad \pi_b=\pi_{\mathcal K_0^{\perp_{g_b}}},$$
for $y$ in $\mathcal Y_b=\mathcal K_0^{\perp_{g_b}}\cap(H^5_{x^2,\psi}\times H^6_{x^2,\psi})$, with values in $\mathcal Z_b=\mathcal K_0^{\perp_{g_b}}\cap(H^3_{x^2,\psi}\times H^2_{x^2,\psi})$ (the source has the closures $\mathring H$ of the compactly supported elements; here they are the same spaces, by the density shown in Section A.1). Here $P_b^*$ is $P^*$ at $b=(K,g)$, the adjoint with respect to $g_b=g$. The norms formed with $g_b$ and with $g_*$ are equivalent, uniformly for $b$ near $b_*$ in $C^6(\overline\Omega)$; I use those of $g_*$. If $f_b(y)=-\pi_b\psi^{-2}\Psi(b)$, then
$w=\psi^2\Phi_\varphi^2P^*_by$ satisfies (4.1). Two facts are used.

* CD Theorem 3.6 (p. 13): $Df_b(0)=\pi_bL_{\phi,\psi}:\mathcal Y_b\to\mathcal Z_b$ is an isomorphism and $\|Df_b(0)^{-1}\|\le C_1$ with $C_1$ independent of $b$ near $b_*$. (Its hypotheses are verified in the source in the proof of CD Theorem 5.9; see H14.)
  *A correction to the printed proof (O4).* For the proof the source refers to that of CD Theorem 3.4 (p. 12). There the weak equation (CD 3.7) is stated for all test elements. For $b\ne b_*$ the minimizer satisfies it, in general, only for test elements in $\mathcal K_0^{\perp_{g_b}}$, because $\mathcal K_0$ is the kernel of $P_0^*$ and not of $P_b^*$. So the minimizer $y$ for a right side $v\in\mathcal Z_b$ solves $L_{\phi,\psi}y=v+e'$ with
  $e'=\sum_a\langle\Phi_\varphi P_b^*y,\Phi_\varphi P_b^*e_a'\rangle\,e_a'\in\mathcal K_0$, where $e_1',e_2'$ is an orthonormal basis of $\mathcal K_0$ and all inner products are those of $L^2_\psi(g_b)$. So $|e'|\le C\|y\|$, and $\pi_bL_{\phi,\psi}y=v$. The elements of $\mathcal K_0$ are smooth on $\overline\Omega$, so the regularity argument is unchanged and the theorem holds as stated.
  It also follows from Lemma A.3: $\pi_b:\mathcal Y\to\mathcal Y_b$ and $\pi:\mathcal Z_b\to\mathcal Z$ are isomorphisms with inverses $\pi$ and $\pi_b$, and $\pi L_{\phi,\psi}\pi_b:\mathcal Y\to\mathcal Z$, with $L_{\phi,\psi}$ taken at $b$, depends continuously on $b\in C^6(\overline\Omega)$ in operator norm and equals $L_0$ at $b_*$. (Appendix A solves the linear equation only at $b_*$, where this question does not arise.)
* Lemma A.4: on a ball of radius $R$ independent of $b$, $f_b=\pi_bF_b$ is $C^1$ with $\|Df_b(y)-Df_b(y')\|\le C_2\|y-y'\|$ (the norm of $\pi_b$ on $H^3_{x^2,\psi}\times H^2_{x^2,\psi}$ is bounded uniformly in $b$), and $F_b(y)$ is continuous in $b$, uniformly for $y$ in the ball.

Put $R_1=\min\{R,1/(2C_1C_2)\}$. *Solution with a bound.* Note $f_b(0)=0$. By the two facts, for small $\delta$ the map $y\mapsto y-Df_b(0)^{-1}\big[f_b(y)+\pi_b\psi^{-2}\Psi(b)\big]$ is a contraction, with constant $\frac12$, of the ball $\{\|y\|\le R_1\}$ of $\mathcal Y_b$ into itself. Its fixed point $y(b)$ solves the equation, and
$$\|y(b)\|\le2C_1\|\pi_b\psi^{-2}\Psi(b)\|\le C\|\Psi(b)\|_{C^3(\mathcal C)},\qquad C\text{ independent of }b .$$
(At this point the source uses CD Proposition G.1, pp. 77–78, with $(\delta K,\delta g)$ as the unknown, p. 14; this gives the corresponding bound for $(\delta K,\delta g)$, but not for $(Y,N)$.) The same two facts give
$$\|f_b(y)-f_b(y')\|\ge\tfrac1{2C_1}\|y-y'\|\qquad\text{for }y,y'\in\mathcal Y_b,\ \|y\|,\|y'\|\le R_1.\tag{4.2}$$
So $y(b)$ is the only solution in this ball. Put $w(b)=\psi^2\Phi_\varphi^2P^*_by(b)$. Item 2 follows from the embedding (A.12), which holds with $\Phi_\varphi P_b^*$ in place of $T_0$ as well (the coefficients of the scaled operators are bounded in $C^4(B_1)$ for $b$ bounded in $C^6$). *Continuity.* Let $b_j\to b$ in $C^6$,
$y_j=y(b_j)$, $y_j'=\pi_by_j\in\mathcal Y_b$. Since $y_j\perp\mathcal K_0$ in $L^2_\psi(g_{b_j})$ and $g_{b_j}\to g_b$ uniformly, $|\langle y_j,e_a\rangle_{L^2_\psi(g_b)}|\le o(1)\|y_j\|$. So $\|y_j'-y_j\|\to0$. By the
second fact and $\pi_{b_j}\to\pi_b$ in operator norm,
$$f_b(y_j')=f_{b_j}(y_j)+o(1)=-\pi_{b_j}\psi^{-2}\Psi(b_j)+o(1)=-\pi_b\psi^{-2}\Psi(b)+o(1)=f_b(y(b))+o(1),$$
in the norm of $H^3_{x^2,\psi}\times H^2_{x^2,\psi}$. For small $\delta$ the bound above gives $\|y_j\|\le C\|\Psi(b_j)\|_{C^3(\mathcal C)}\le R_1/2$, so $\|y_j'\|\le R_1$ for large $j$ and (4.2) can be applied. It gives $y_j'\to y(b)$, so $y_j\to y(b)$ and $w(b_j)\to w(b)$ in $C^2$ by (A.12). *Smoothness and item 4.* The proof in Section A.5 applies to $y(b)$, which is small in $H^5_{x^2,\psi}\times H^6_{x^2,\psi}$, with $\Phi_\varphi P_b^*$ in place of $T_0$ and $g_b$ in place of $g_*$ in the definition of $\mathsf k$. It shows that $w(b)$ is smooth on $\overline\Omega$ and vanishes to infinite order on $\partial\Omega$, and it gives (A.14). The coefficients of $\Phi_\varphi P_b^*$ contain $\mathrm{Ric}(g)$ and $\nabla K$, which the $m+6$ derivatives of $b$ in item 4 cover.

*Second proof.* Appendix A proves the proposition directly, with $P^*_b$ replaced by the fixed operator $P_0^*$, $\hat g=g_*$, and a Lipschitz bound in item 3. It uses nothing from the source except
the idea. The first proof is not independent of it: it uses the density statement of A.1, Lemma A.4, (A.12) and Section A.5 (and with it (A.9), (A.10) and the rule in A.6). What it takes from the source is the linear isomorphism, CD Theorem 3.6, in place of Lemmas A.2 and A.3. $\square$

### 4.5 The two charges detect the whole residual

**Lemma 4.3.** Let $b$, $w$ be as in Proposition 4.2 and let $U=\mathfrak b^{-1}(b+w)$ be the corresponding pair $(g',P')$. If $\mathcal P(\Phi(U))=0$, then $\Phi(U)=0$.

*Proof.* By (2.3), for $k_a=(N_a,Y_a)$, $e_a=(-Y_a,N_a)$ and $(J,\rho)=\Psi(b+w)$,
$$N_a\mathcal H+2Y_a^j\mathcal M_j=\sqrt{g'}\,\big(N_a\rho-Y_a^jJ_j\big),$$
so $16\pi\,\mathcal P(\Phi(U))_a=\int\big(N_a\rho+(-Y_a)^jJ_j\big)d\mu_{g'}$. Insert (4.1) with $(Y',N')=\sum_ac_ae_a$, multiply by $c_a$ and sum:
$$0=\int_\Omega\psi^2\big(\hat g(Y',Y')+N'^2\big)\,d\mu_{g'} .$$
So $(Y',N')=0$. $\square$

This is an exact positivity statement for the actual, corrected data; no closeness of $g'$ to $g_*$ is used.

## 5. Exact compactly supported waves and formula (1)

Everything in this section takes place at the Kerr data $U_*$ in one tube $\mathcal T=\mathsf R\times S^1$, where $\mathsf R$ is a closed rectangle in the $(r,z)$ plane inside $\{r>r_+,|z|<1\}$.
$s\in\{1,-1\}$ is a sign, $b\in C_c^\infty(\mathrm{int}\,\mathsf R)$ a real function of $(r,z)$, $n$ a large integer. $a,b,\ldots$ as *indices* run over $r,z$. $\Phi_1,\Phi_2$ are the coefficients of $e$ and
$e^2$ in $\Phi(U_e)$, where $U_e=(g_e,P_e)$ is the path defined in Section 5.1; the components of $\Phi_k$ are written $(\mathcal H_k,\mathcal M_{j,k})$. $dV_*=\sqrt{g_*}\,dr\,dz\,d\phi$.

For compactly supported variations $V,W$ put
$$q(V,W)=-\tfrac12\mathcal P\big(D^2\Phi_*[V,W]\big),\qquad q(V)=q(V,V).\tag{5.1}$$

> **Proposition 5.1 (formula (1)).** There are $n_0$ and, for $n\ge n_0$, smooth variations $V_n$ supported in $\mathrm{supp}\,b\times S^1$ with $D\Phi_*V_n=0$ exactly, and
> $$q(V_n)=\int_{\mathcal T}\Big(\frac NX+s\beta,\ s\Big)\,d\mu_b+O(1/n),\qquad d\mu_b=\frac{b^2}{32\pi X}\,dV_* .\tag{1}$$

The proof is Sections 5.1–5.6. The plan: a raw wave solves the linearized constraints up to a bounded error (R1, R2); an exact algebraic right inverse removes the error at cost $O(1/n)$ (R5); the
quadratic charge of the raw wave is computed (R3, R4); it changes by $O(1/n)$ under the correction (R6).

### 5.1 The raw wave

For small real $e$ let
$$u=\frac{e\,b\cos n\phi}{n},\qquad g_e=\mathrm{diag}(e^uA_1,e^{-u}A_2,X^2),\qquad P_e=P_*+e\,v,$$
$$v=-\frac{s\,b\sqrt{g_*}}{2X}\sin n\phi\,\big(A_1^{-1}\partial_r\otimes\partial_r-A_2^{-1}\partial_z\otimes\partial_z\big).\tag{5.2}$$
The *raw wave* is $V_{\mathrm{raw}}=\frac d{de}(g_e,P_e)|_{e=0}=(h,v)$ with $h=\frac{b\cos n\phi}n\,\mathrm{diag}(A_1,-A_2,0)$.

**R1 (exact scalar curvature).** Let $\gamma=e^uA_1dr^2+e^{-u}A_2dz^2$ be the metric on the surfaces $\phi=\mathrm{const}$. Then, exactly,
$$R(g_e)=R_\gamma-\frac2X\Delta_\gamma X-\frac{(\partial_\phi u)^2}{2X^2}.\tag{5.3}$$
*Proof.* The unit normal of the foliation by $\{\phi=\mathrm{const}\}$ is $\nu=X^{-1}\partial_\phi$, its second fundamental form is $k=\frac1{2X}\partial_\phi\gamma$, and the Gauss equation for a foliation with lapse $X$ is
$R(g)=R_\gamma-|k|^2-(\mathrm{tr}\,k)^2-2\nu(\mathrm{tr}\,k)-2X^{-1}\Delta_\gamma X$. Now $\det\gamma=A_1A_2$ does not depend on $\phi$, so $\mathrm{tr}\,k=0$. And $\gamma^{-1}\partial_\phi\gamma=\mathrm{diag}(\partial_\phi u,-\partial_\phi u)$, so
$|k|^2=\frac1{4X^2}\cdot2(\partial_\phi u)^2$. $\square$ (Check 4 recomputes $R(g_e)$ from Christoffel symbols; the difference is $0$.)

Note $\det g_e=\det g_*$, so $\sqrt{g_e}=\sqrt{g_*}$ exactly.

**R2 (constraints of the raw wave to second order).** In the statements below, $O(n^{-k})$ stands for a finite sum $\sum_lF_l(r,z)e^{iln\phi}$ whose coefficients are supported in $\mathrm{supp}\,b$ and are
$O(n^{-k})$ in every $C^j$.
$$\mathcal H_1=O(1/n),\qquad\mathcal M_{r,1},\ \mathcal M_{z,1}=O(1),\qquad\mathcal M_{\phi,1}=0;\tag{5.4}$$
$$\mathcal H_2=-\frac{\sqrt{g_*}\,b^2}{X^2}\sin^2n\phi+O(n^{-2}),\qquad\mathcal M_{\phi,2}=-\frac{s\sqrt{g_*}\,b^2}{2X}\sin^2n\phi .\tag{5.5}$$
*Proof.* *Curvature.* $R_\gamma$ and $X^{-1}\Delta_\gamma X$ are smooth functions of $(r,z)$ and of $u,\partial_au,\partial_a\partial_bu$, which are $e\cdot O(1/n)$. So their coefficients of $e$ and $e^2$ are $O(1/n)$ and
$O(n^{-2})$. The last term of (5.3) is $-e^2b^2\sin^2(n\phi)/(2X^2)$.

*Trace.* $P_*$ has only $r\phi$ and $z\phi$ components and $g_e$ is diagonal, so $\mathrm{tr}_{g_e}\,P_*=0$. And $\mathrm{tr}_{g_e}\,v=-\frac{sb\sqrt{g_*}}{2X}\sin n\phi\,(e^u-e^{-u})$, so $\mathrm{tr}_{g_e}\,P_e=O(e^2)$ and $(\mathrm{tr}\,P_e)^2$
does not contribute at orders $e$, $e^2$.

*Square.* $|P_*|^2_{g_e}=2(P_*^{r\phi})^2e^uA_1X^2+2(P_*^{z\phi})^2e^{-u}A_2X^2$ has coefficients $O(1/n)$, $O(n^{-2})$. The cross term $P_*\cdot v$ vanishes, because $g_e$ is diagonal and $P_*$ and $v$ have no common
components. And $|e\,v|^2_{g_e}=e^2\frac{b^2g_*}{4X^2}\sin^2(n\phi)(e^{2u}+e^{-2u})$, with $e^2$-coefficient $\frac{b^2g_*}{2X^2}\sin^2n\phi$ (here $s^2=1$).

*Scalar row.* So $\mathcal H_1=O(1/n)$, and $\mathcal H_2=\sqrt{g_*}\big(-\frac{b^2\sin^2n\phi}{2X^2}-\frac{b^2\sin^2n\phi}{2X^2}\big)+O(n^{-2})$.

*Angular row.* $P_e^{ik}g_{k\phi}=P_*^{i\phi}X^2$, so the first term of $\mathcal M_\phi$ is that of $U_*$. Since $\partial_\phi g_*=0$, $\mathcal M_\phi(U_*)=\partial_a(P_*^{a\phi}X^2)=0$. The second term is
$$-\tfrac12P_e^{ik}\partial_\phi(g_e)_{ik}=-\tfrac e2\big(v^{rr}A_1e^u-v^{zz}A_2e^{-u}\big)\partial_\phi u=\frac{e\,s\,b\sqrt{g_*}}{2X}\sin(n\phi)\cosh(u)\,\partial_\phi u,\qquad\partial_\phi u=-e\,b\sin n\phi .$$
Its $e$-coefficient is $0$ and its $e^2$-coefficient is the one in (5.5), exactly.

*Meridional rows.* The $e$-coefficients of $\mathcal M_r,\mathcal M_z$ are linear in $v,\partial_av,h,\partial_ah,\partial_\phi h$ with smooth coefficients, and all of these are $O(1)$. $\square$ (Check 4 verifies (5.4) and (5.5)
symbolically for a general background of the form (2.4) with $P^{r\phi},P^{z\phi}\ne0$.)

By (5.4), with $L:=D(\mathcal H,2\mathcal M)_*$,
$$L\,V_{\mathrm{raw}}=\mathrm{Re}\big(S_n(r,z)e^{in\phi}\big),\qquad\mathrm{supp}\,S_n\subset\mathrm{supp}\,b,\qquad\|S_n\|_{C^j}\le C_j\ \text{ for all }n.\tag{5.6}$$
Only the frequencies $\pm n$ occur, since $\mathcal H_1,\mathcal M_{j,1}$ are linear in $\cos n\phi,\sin n\phi$ with $\phi$-independent coefficients.

### 5.2 An exact right inverse on a high angular mode

$L$ has $\phi$-independent coefficients, so $L\big[(h,p)e^{in\phi}\big]=\big(L_n(h,p)\big)e^{in\phi}$ for $(h,p)$ depending on $(r,z)$, with $L_n$ a differential operator on $\mathsf R$.

**Lemma 5.2.** There is $n_0$ such that for $n\ge n_0$ and every $S\in C_c^\infty(\mathrm{int}\,\mathsf R;\mathbb C^4)$ there is $(h,p)=\mathcal R_nS$ with
$$L_n\mathcal R_nS=S,\qquad\mathrm{supp}\,\mathcal R_nS\subset\mathrm{supp}\,S,$$
$$\|h\|_{C^j}\le C_jn^{-2}\|S\|_{C^j},\qquad\|p\|_{C^j}\le C_j\big(n^{-1}\|S\|_{C^j}+n^{-2}\|S\|_{C^{j+1}}\big).\tag{5.7}$$

*Proof.* *(a) The transpose.* For $F=(f,X^r,X^z,X^\phi)$, smooth functions of $(r,z)$, let ${}^tL_nF=(G,D)$ be the transpose in $\int_{\mathsf R}F\cdot L_n(h,p)\,dr\,dz=\int_{\mathsf R}(G\cdot h+D\cdot p)\,dr\,dz$ for compactly
supported $(h,p)$; $G$ and $D$ have six independent components each. By (2.7), (2.8) with $(N,Y)$ replaced by $(f,X)e^{-in\phi}$,
$$G^{ij}=\sqrt{g_*}(\nabla^i\nabla^jf-g_*^{ij}\Delta f)+fE_*^{ij}+(\mathcal L_XP_*)^{ij},\qquad D_{ij}=-2fK_{*ij}-(\mathcal L_Xg_*)_{ij},\tag{5.8}$$
where every $\partial_\phi$ acting on $f$ or $X$ is replaced by $-in$. $G$ contains at most two derivatives of $f$ and one of $X$; $D$ contains one derivative of $X$ and none of $f$.

*(b) Prolongation.* Let $\mathbf j_n(F)=\big(n^{-|\alpha|}\partial^\alpha F\big)_{|\alpha|\le2}$, $\alpha$ a multi-index in $(r,z)$: $4\times6=24$ components. Let $\mathbf o_n(F)=\big(n^{-2}G,\ n^{-1}D,\ n^{-2}\partial_rD,\ n^{-2}\partial_zD\big)$: $4\times6=24$ components. By (a),
$$\mathbf o_n(F)=\mathbf M_n(r,z)\,\mathbf j_n(F),\qquad\mathbf M_n=\mathbf M_\infty+n^{-1}\mathbf M'+n^{-2}\mathbf M'',$$
with $24\times24$ matrices $\mathbf M_\infty,\mathbf M',\mathbf M''$ that are smooth on $\mathsf R$ and independent of $n$.

*(c) $\mathbf M_\infty$ is injective at every point.* $\mathbf M_\infty$ is obtained by freezing the coefficients at the point and keeping the terms of top weight. Write $\mathbf D_a$ for the formal symbol of $n^{-1}\partial_a$ and
$\mathbf D_\phi=-i$; these commute. $\mathbf D^\alpha f$ stands for $f_\alpha$, and likewise for $X^k$; no product of more than two $\mathbf D_a$ occurs. An element of the kernel is a set of numbers $f_\alpha,X^k_\alpha$, $|\alpha|\le2$, such that, with indices moved by the frozen metric,
$$\mathbf D^i\mathbf D^jf-g_*^{ij}\mathbf D^k\mathbf D_kf=0,\qquad E_{ij}:=\mathbf D_iX_j+\mathbf D_jX_i=0,\qquad\mathbf D_aE_{ij}=0\ (a=r,z).$$
The trace of the first equation is $-2\,\mathbf D^k\mathbf D_kf=0$, so $\mathbf D_i\mathbf D_jf=0$ for all $i,j\in\{r,z,\phi\}$. For $(i,j)=(\phi,\phi),(a,\phi),(a,b)$ these are $-f$, $-i\,\mathbf D_af$, $\mathbf D_a\mathbf D_bf$. So all six $f_\alpha$ vanish. Also
$\mathbf D_\phi E_{ij}=-iE_{ij}=0$, so $\mathbf D_kE_{ij}=0$ for all $k$, and
$$2\,\mathbf D_i\mathbf D_jX_k=\mathbf D_iE_{jk}+\mathbf D_jE_{ik}-\mathbf D_kE_{ij}=0 .\tag{5.9}$$
Again $(i,j)=(\phi,\phi),(a,\phi),(a,b)$ gives $X_k$, $\mathbf D_aX_k$, $\mathbf D_a\mathbf D_bX_k=0$: all eighteen $X^k_\alpha$ vanish.

*(d) Inversion.* $\mathbf M_\infty$ is a square matrix, injective at each point of the compact set $\mathsf R$. So for $n\ge n_0$, $\mathbf M_n$ is invertible on $\mathsf R$, and $\mathbf M_n^{-1}$ is bounded in every $C^j(\mathsf R)$ uniformly in $n$. The four rows of
$\mathbf M_n^{-1}$ that return $F$ itself, cut into $4\times6$ blocks, give
$$F=n^{-2}B_0G+n^{-1}B_1D+n^{-2}\big(B_2\partial_rD+B_3\partial_zD\big),\tag{5.10}$$
with $B_0,\ldots,B_3$ bounded in every $C^j(\mathsf R)$ uniformly in $n$.

*(e) Transposition.* For $S\in C_c^\infty$ put
$$h=n^{-2}\,{}^tB_0S,\qquad p=n^{-1}\,{}^tB_1S-n^{-2}\big(\partial_r({}^tB_2S)+\partial_z({}^tB_3S)\big).\tag{5.11}$$
For every test field $F\in C_c^\infty$, integration by parts and (5.10) give $\int F\cdot L_n(h,p)=\int(G\cdot h+D\cdot p)=\int F\cdot S$. So $L_n(h,p)=S$. The support statement and (5.7) are read off from (5.11). $\square$

### 5.3 R5: the exact wave

Put
$$V_n=V_{\mathrm{raw}}-\mathrm{Re}\big((\mathcal R_nS_n)e^{in\phi}\big).\tag{5.12}$$
By (5.6) and Lemma 5.2, $LV_n=0$, that is $D\Phi_*V_n=0$, exactly; $V_n$ is smooth and supported in $\mathrm{supp}\,b\times S^1$. Let $(h_c,p_c)$ be the correction. By (5.7), $h_c=O(n^{-2})$ and $\partial_\phi h_c=O(n^{-1})$, $p_c=O(n^{-1})$, so
$$\|V_n-V_{\mathrm{raw}}\|_{H^1\times L^2}\le C/n,\qquad\|V_{\mathrm{raw}}\|_{H^1\times L^2}\le C,\tag{5.13}$$
where $H^1\times L^2$ refers to the metric and momentum parts.

### 5.4 R3: the quadratic charge from the path

The path $U_e=(g_e,P_e)$ satisfies $U_e=U_*+eV_{\mathrm{raw}}+\frac{e^2}2V^{(2)}+O(e^3)$ with $V^{(2)}=\big(\frac{b^2\cos^2n\phi}{n^2}\,\mathrm{diag}(A_1,A_2,0),0\big)$, which has compact support in the tube. So
$2\Phi_2=D^2\Phi_*[V_{\mathrm{raw}},V_{\mathrm{raw}}]+D\Phi_*V^{(2)}$, and by Lemma 2.1
$$q(V_{\mathrm{raw}})=-\mathcal P(\Phi_2).\tag{5.14}$$

### 5.5 R4: evaluation

By (5.14), (2.11) and (5.5),
$$q(V_{\mathrm{raw}})_1=-\frac1{16\pi}\int(N\mathcal H_2+2\beta\mathcal M_{\phi,2})=\frac1{16\pi}\int\Big(\frac NX+s\beta\Big)\frac{b^2}X\sin^2(n\phi)\,dV_*+O(n^{-2}),$$
$$q(V_{\mathrm{raw}})_2=-\frac1{8\pi}\int\mathcal M_{\phi,2}=\frac s{16\pi}\int\frac{b^2}X\sin^2(n\phi)\,dV_* .$$
All factors except $\sin^2n\phi$ are independent of $\phi$, and $\int_0^{2\pi}\sin^2n\phi\,d\phi=\pi$, so $\sin^2$ may be replaced by $\frac12$:
$$q(V_{\mathrm{raw}})=\int\Big(\frac NX+s\beta,\ s\Big)d\mu_b+O(n^{-2}).\tag{5.15}$$

### 5.6 R6: the charge form is bounded on $H^1\times L^2$

For $V=(h,p)$, $V'=(h',p')$ supported in $\mathcal T$, with $C$ depending only on the background on $\mathcal T$,
$$|q(V,V')|\le C\,\|V\|_{H^1\times L^2}\|V'\|_{H^1\times L^2}.\tag{5.16}$$
*Proof.* $D^2\mathcal H_*[V,V']$ is a sum of terms (smooth coefficient)$\times$ one of $h\,\partial\partial h'$, $h'\partial\partial h$, $\partial h\,\partial h'$, $h\,\partial h'$, $h'\partial h$, $h\,h'$, $h\,p'$, $h'p$, $p\,p'$. In $\int N\,D^2\mathcal H_*[V,V']$ the first two are
integrated by parts once. The map $\mathcal M$ is bilinear in $(P,g)$, so
$$D^2\mathcal M_{j*}[V,V']=\partial_i\big(p^{ik}h'_{kj}+p'^{ik}h_{kj}\big)-\tfrac12\big(p^{ik}\partial_jh'_{ik}+p'^{ik}\partial_jh_{ik}\big).$$
In $\int\beta\,D^2\mathcal M_{\phi*}$ the divergence is moved to $\beta$; in $\int D^2\mathcal M_{\phi*}$ it integrates to zero. All remaining terms are bounded by the right-hand side of (5.16). $\square$

By (5.13) and (5.16), $|q(V_n)-q(V_{\mathrm{raw}})|\le C/n$. With (5.15) this is (1), and Proposition 5.1 is proved. $\square$

*Remark (meaning; not used).* (1) is the Killing energy and angular momentum of a null packet moving in the direction $\pm\partial_\phi$: energy per unit angular momentum $N/X\pm\beta$, up to the sign convention of Section 2.3. It is
negative for one sign exactly where $\partial_t$ is spacelike on the equatorial plane. Check 5 evaluates $q(V_n)$ numerically for finite $n$ and finds agreement with (1), including a negative value in the ergoregion.

### 5.7 Two waves with negative total energy

On the equator $z=0$, for $m=1$: $\Sigma=r^2$, $\mathsf D=r(r^3+a^2r+2a^2)$, so
$$\frac NX+s\beta=\frac{r\sqrt\Delta-2as}{r^3+a^2r+2a^2}.\tag{5.17}$$
With $a=3/5$, $\Delta=(r-\frac95)(r-\frac15)$:

| tube | $r_i$ | $s_i$ | $\sqrt\Delta$ | $\kappa_i:=N/X+s_i\beta$ at $(r_i,0)$ |
|---|---|---|---|---|
| 1 | $496/275$ | $+1$ | $21/275$ | $-2475/16861=-0.14678\ldots$ |
| 2 | $485/24$ | $-1$ | $2303/120$ | $\phantom{-}2280/48413=\phantom{-}0.04709\ldots$ |

$\kappa_1+\kappa_2=-81379095/816291593<-\frac1{11}$ (check 6, exact arithmetic).

Choose $\ell\le10^{-3}$ so small that $|N/X+s_i\beta-\kappa_i|\le\frac1{100}$ on $\mathcal T_i$. Choose $b_i\in C_c^\infty$ supported in the $(r,z)$ rectangle of $\mathcal T_i$ with $\int d\mu_{b_i}=1$. Apply Proposition 5.1 with $(b_i,s_i)$ (here $\mathsf R$ is the closure of the $(r,z)$ rectangle of $\mathcal T_i$), and fix one $n$,
from now on, for which the error in (1) is at most $\frac1{1000}$ for both. The second entry of $q(V_n^{(i)})$ has the sign $s_i$ and modulus in $[1-\frac1{1000},1+\frac1{1000}]$. Dividing $V_n^{(i)}$ by the square root of this modulus gives smooth
variations $V_1,V_2$ with disjoint supports in $\mathcal T_1$, $\mathcal T_2$ and
$$D\Phi_*V_i=0,\qquad q(V_1)=q_1=(\hat\kappa_1,1),\qquad q(V_2)=q_2=(\hat\kappa_2,-1),\qquad \hat\kappa_1+\hat\kappa_2<0,\qquad q(V_1,V_2)=0.\tag{5.18}$$
(The first entry of $q(V_n^{(i)})$ is at most $\kappa_i+0.011$, and division by a number in $[0.999,1.001]$ changes it by less than $10^{-3}$, so $\hat\kappa_1+\hat\kappa_2<-\frac1{11}+0.024<0$.) The number $n$ and the functions $V_1,V_2$ do not depend on $\varepsilon$. Put
$$c=-\frac1{\hat\kappa_1+\hat\kappa_2}>0,\qquad\text{so that}\qquad c\,(q_1+q_2)=(-1,0),\qquad\det[q_1\,q_2]=-(\hat\kappa_1+\hat\kappa_2)\ne0.\tag{5.19}$$

## 6. The lighter end and the exact solution

### 6.1 The charge deficit of the interpolation

**Lemma 6.1.** Let $u'=\partial_\varepsilon U_\varepsilon|_{\varepsilon=0}$ on $\{r\ge r_a\}$. Then $\mathcal P(D\Phi_*[\chi u'])=(-1,0)$.

*Proof.* $\Phi(U_\varepsilon)=0$ for all $\varepsilon$, so $D\Phi_*u'=0$. By (2.7) with $k_a$, $\partial_iB^i[k_a;u']=0$ on $\{r\ge r_a\}$, where $B^i[k;V]$ is (2.9) with $(N,Y)=k$ and $(h,p)=V$; so the flux $\mathfrak F_a(R)=\oint_{r=R}B^r[k_a;u']\,dz\,d\phi$ does not depend on
$R\ge r_a$. $D\Phi_*[\chi u']$ is supported in $5\le r\le10$. Integrate (2.7) for $\chi u'$ over $\{r_a\le r\le r_b\}$: since $\chi u'$ vanishes near $r_a$ and equals $u'$ near $r_b$, (2.11) gives
$$\mathcal P(D\Phi_*[\chi u'])=\tfrac1{16\pi}\big(\mathfrak F_1,\mathfrak F_2\big).$$

*$\mathfrak F_2$.* For $k_2=(0,\partial_\phi)$, $Y^r=0$ and (2.9) is $B^r=2(P^r{}_\phi)'$. So $\mathfrak F_2=16\pi\,\partial_\varepsilon\mathsf j=0$, because $\mathsf j=-m_\varepsilon a_\varepsilon=-3/5$ for all $\varepsilon$ (Section 2.3).

*$\mathfrak F_1$.* For $k_1=(N,\beta\partial_\phi)$ let $R\to\infty$. The term $2\beta(P^r{}_\phi)'$ tends to $0$, since $\beta=O(r^{-3})$ and $(P^r{}_\phi)'=O(1)$. In Boyer–Lindquist coordinates, read as spherical coordinates of $\mathbb R^3$,
the slice is Euclidean up to $O(1/r)$, and in an orthonormal frame
$$g_{rr}=\frac\Sigma\Delta=1+\frac{2m}r+O(r^{-2}),\qquad\text{angular part}=\text{Euclidean}+O(r^{-2}).\tag{6.1}$$
So $h=\partial_\varepsilon g_\varepsilon=-\frac2r\,dr^2+O(r^{-2})$, with first derivatives one order better, because $\partial_\varepsilon m_\varepsilon=-1$. The terms with $\nabla N=O(r^{-2})$ contribute $O(r^{-3})$ to $B^r/\sqrt g$, that is, nothing in the limit. For
$h=f(r)dr^2$ on Euclidean space, $\nabla_jh^{rj}-\nabla^r\,\mathrm{tr}\,h=f'+\frac{2f}r-f'=\frac{2f}r$, here $-\frac4{r^2}$. So $\mathfrak F_1=\lim4\pi R^2\big(-\frac4{R^2}\big)=-16\pi$. $\square$

(This is the statement that the flux is $16\pi$ times the derivative of the ADM mass. Check 7 integrates the full flux at $r=1.81,3,20,1000$ and finds $-16\pi$ and $0$ at each radius.)

### 6.2 Base data and expansion of the charges

*Order of the choices.* The cut-off $\chi$, the function $x$ and the set $\mathcal C$ were fixed in Section 3; they do not depend on $\ell$. The half-width $\ell$, the profiles $b_1,b_2$ and the frequency $n$ were fixed in Section 5.7, in this order; they determine $V_1,V_2$, $\hat\kappa_1,\hat\kappa_2$ and $c$. The numbers $\delta$ and $C$ of Proposition 4.2 depend only on the Kerr reference, the
function $x$ and the set $\mathcal C$, which contains the tubes for every $\ell\le10^{-3}$. Only then is $\varepsilon$ taken small, depending on all of these. The $\varepsilon_0$ of Theorem A is the smallest of the finitely many bounds on $\varepsilon$ in Sections 3, 6 and 7. The number $\eta$ of Section 8 is chosen last and may depend on $\varepsilon$. (In Section 10, $s_c$, $f$, $\chi_1$ and $\eta_0$ depend only on the Kerr reference and on $r_a$, not on $\varepsilon$.)

Let $Q=[\frac12,\frac32]^2$. For $\xi=(\xi_1,\xi_2)\in Q$ and small $\varepsilon>0$ put
$$\mathsf A_{\varepsilon,\xi}=\chi(U_\varepsilon-U_*)+\sqrt{\varepsilon c}\,\big(\sqrt{\xi_1}\,V_1+\sqrt{\xi_2}\,V_2\big),\qquad b_{\varepsilon,\xi}=\mathfrak b(U_*+\mathsf A_{\varepsilon,\xi}).\tag{6.2}$$

*Size and support.* In every $C^k(\overline\Omega)$, uniformly for $\xi\in Q$: $\mathsf A_{\varepsilon,\xi}=O(\sqrt\varepsilon)$. By Taylor's formula, with $\Phi(U_*)=0$ and $D\Phi_*V_i=0$,
$$\Phi(U_*+\mathsf A_{\varepsilon,\xi})=D\Phi_*[\chi(U_\varepsilon-U_*)]+O(\|\mathsf A\|^2)=O(\varepsilon).\tag{6.3}$$
The support lies in $\mathcal C$: for $r\le5$ outside $\mathcal T_1$ the data are $U_*$; for $r\ge10$ outside $\mathcal T_2$ they are $U_\varepsilon$. So for small $\varepsilon$ Proposition 4.2 applies to $b_{\varepsilon,\xi}$. It gives $w_{\varepsilon,\xi}=O(\varepsilon)$ in $C^2$, uniformly in
$\xi$. Put
$$U_{\varepsilon,\xi}:=\mathfrak b^{-1}(b_{\varepsilon,\xi}+w_{\varepsilon,\xi})=U_*+\mathsf A_{\varepsilon,\xi}+\mathsf W_{\varepsilon,\xi},\qquad\|\mathsf W_{\varepsilon,\xi}\|_{C^2(\overline\Omega)}\le C\varepsilon .\tag{6.4}$$
$\mathsf W_{\varepsilon,\xi}$ is smooth and vanishes to infinite order on $\partial\Omega$.

*Charges.* Define $\varrho_\varepsilon(\xi)=\varepsilon^{-1}\mathcal P(\Phi(U_{\varepsilon,\xi}))$. Taylor's formula to third order (all maps involve at most two derivatives, so $C^2$ norms suffice) gives
$$\Phi(U_{\varepsilon,\xi})=D\Phi_*[\mathsf A+\mathsf W]+\tfrac12D^2\Phi_*[\mathsf A+\mathsf W,\mathsf A+\mathsf W]+O(\varepsilon^{3/2}).$$
* $\mathcal P(D\Phi_*\mathsf W)=0$ by Lemma 2.1, and $\mathcal P(D\Phi_*\mathsf A)=\varepsilon(-1,0)+O(\varepsilon^2)$ by Lemma 6.1.
* $D^2\Phi_*[\mathsf A,\mathsf W]$ and $D^2\Phi_*[\mathsf W,\mathsf W]$ are $O(\varepsilon^{3/2})$; so are the terms of $D^2\Phi_*[\mathsf A,\mathsf A]$ that contain $\chi(U_\varepsilon-U_*)=O(\varepsilon)$.
* $\frac12\mathcal P\big(D^2\Phi_*[\,\cdot\,,\cdot\,]\big)$ on $\sqrt{\varepsilon c}\sum\sqrt{\xi_i}V_i$ is $-\varepsilon c(\xi_1q_1+\xi_2q_2)$, by (5.1) and (5.18).

So, uniformly in $\xi\in Q$,
$$\varrho_\varepsilon(\xi)=(-1,0)-c\,(\xi_1q_1+\xi_2q_2)+O(\sqrt\varepsilon).\tag{2}$$
$\varrho_\varepsilon$ is continuous on $Q$: $\xi\mapsto b_{\varepsilon,\xi}\in C^6$ is continuous, hence so is $\xi\mapsto w_{\varepsilon,\xi}\in C^2$ (Proposition 4.2, item 3), and $\Phi$ uses two derivatives.

### 6.3 Solving for the amplitudes

Let $\mathfrak L$ be the inverse of the $2\times2$ matrix $c\,[q_1\,q_2]$ with the columns $c\,q_1$, $c\,q_2$, which exists by (5.19). By (5.19), $\mathfrak L(-1,0)=(1,1)$. So
$$\mathfrak L\,\varrho_\varepsilon(\xi)=(1,1)-\xi+O(\sqrt\varepsilon)\qquad\text{uniformly on }Q.\tag{6.5}$$

*Brouwer.* $G_\varepsilon(\xi)=\xi+\mathfrak L\varrho_\varepsilon(\xi)=(1,1)+O(\sqrt\varepsilon)$ is continuous and maps $Q$ into $Q$ for small $\varepsilon$. A fixed point $\xi(\varepsilon)$ satisfies $\varrho_\varepsilon(\xi(\varepsilon))=0$.

*The same in terms of degree.* On $\partial Q$, $|(1,1)-\xi|_\infty=\frac12$. So for small $\varepsilon$ the straight homotopy between $\mathfrak L\varrho_\varepsilon$ and $\xi\mapsto(1,1)-\xi$ has no zero on $\partial Q$, and
$\deg(\mathfrak L\varrho_\varepsilon,\mathrm{int}\,Q,0)=\det(-\mathrm{Id}_{2})=1\ne0$.

*Conclusion.* $\mathcal P(\Phi(U_{\varepsilon,\xi(\varepsilon)}))=0$, so $\Phi(U_{\varepsilon,\xi(\varepsilon)})=0$ on $\Omega$ by Lemma 4.3. Define the data of Theorem A as $U_*$ on $M_-\cup S\cup\{r\le r_a\}$, as $U_{\varepsilon,\xi(\varepsilon)}$ on $\overline\Omega$, and as $U_\varepsilon$ on $\{r\ge r_b\}$. Near
$\{r=r_a\}$ and $\{r=r_b\}$ inside $\overline\Omega$ they equal $U_*+\mathsf W$ and $U_\varepsilon+\mathsf W$ with $\mathsf W$ flat on $\partial\Omega$. So the data are smooth and vacuum on all of $M_K$. This proves items 1 and 2 of Theorem A: the end $\{r\ge r_b\}$ is the exact Kerr slice
with $m_\varepsilon=1-\varepsilon$ and $m_\varepsilon a_\varepsilon=3/5$. It has $E=1-\varepsilon$ and $P=0$, by (6.1) and because $K=O(r^{-3})$ in an orthonormal frame, by (2.6). The manifold is complete, because it is compact apart from two exact Kerr ends.

*Item 5.* $\mathsf A=O_k(\sqrt\varepsilon)$. For $w$ interpolate: $\|w\|_{C^2}=O(\varepsilon)$, and $\|w\|_{C^m}\le C_m$ for every $m$ by Proposition 4.2, item 4 ($b_{\varepsilon,\xi}$ is bounded in every $C^m$). The interpolation inequality
$\|w\|_{C^k}\le C\|w\|_{C^2}^{1/2}\|w\|_{C^{2k-2}}^{1/2}$, $k\ge2$, gives $\|w\|_{C^k}=O_k(\sqrt\varepsilon)$. $\varepsilon_0$ does not depend on $k$. On $\{r\ge r_b\}$ the data are explicit; see Section 9. $\square$

### 6.4 A second proof of the final step, without degree and without continuity in the base data

From the solver this version uses only Lemma A.3 (the linear isomorphism at the *fixed* Kerr data), Lemma A.4 (smoothness of the nonlinear map), (A.12) (size of the correction) and Section A.5 (smoothness up to the boundary); it also uses the charges computed in Lemma 6.1 and (5.18). Notation of Appendix A: $T_0=\Phi_\varphi P_0^*$ is the weighted adjoint at $b_*$, $L_0=T_0^*T_0$,
$\mathcal Y=\mathcal K_0^\perp\cap(H^5_{\varphi,\psi}\times H^6_{\varphi,\psi})$, and $\mathcal X=H^3_{\varphi,\psi}\times H^2_{\varphi,\psi}=\mathcal K_0\oplus\mathcal Z$.

Let $\tau=\sqrt\varepsilon\in(-\tau_0,\tau_0)$ be the parameter (the formulas make sense for $\tau$ of either sign), and take as unknowns $\xi\in\mathbb R^2$ near $(1,1)$ and $y\in\mathcal Y$. Put
$$\mathcal G(\tau,\xi,y)=\psi^{-2}\,\Psi\Big(\mathfrak b\big(U_*+\chi(U_{\tau^2}-U_*)+\tau\sqrt c\,(\sqrt{\xi_1}V_1+\sqrt{\xi_2}V_2)\big)+\tau^2\psi^2\Phi_\varphi T_0y\Big)\in\mathcal X .\tag{6.6}$$
By Lemma A.4 this is a $C^\infty$ function of $(\tau,\xi,y)$ for bounded $y$ and small $\tau$. (The part without $y$ is supported in $\mathcal C$, where $\psi^{-2}$ is bounded.) Moreover $\mathcal G=0$ and $\partial_\tau\mathcal G=0$ at $\tau=0$, because $\Psi(b_*)=0$ and
$D\Phi_*V_i=0$. So $\widetilde{\mathcal G}:=\tau^{-2}\mathcal G=\int_0^1(1-\sigma)\,(\partial_\tau^2\mathcal G)(\sigma\tau,\xi,y)\,d\sigma$ extends smoothly to $\tau=0$, with
$$\widetilde{\mathcal G}(0,\xi,y)=L_0y+\psi^{-2}\Theta(\xi),\qquad\Theta(\xi)=\Big(-\frac{2\mathcal M^{(2)}}{\sqrt{g_*}},\frac{\mathcal H^{(2)}}{\sqrt{g_*}}\Big),\tag{6.7}$$
$$(\mathcal H^{(2)},\mathcal M^{(2)})=D\Phi_*[\chi u']+\tfrac c2\sum_i\xi_i\,D^2\Phi_*[V_i,V_i].$$
(The factor $1/\sqrt g$ and the map $\mathfrak b$ contribute nothing more, since $\Phi(U_*)=0$ and $D\Phi_*$ annihilates the first-order term of the path.) As in the proof of Lemma 4.3, and then by Lemma 6.1 and (5.18),
$$\langle\psi^{-2}\Theta(\xi),e_a\rangle_{L^2_\psi(g_*)}=\int\big(N_a\mathcal H^{(2)}+2Y_a^j\mathcal M^{(2)}_j\big)dr\,dz\,d\phi=16\pi\big[(-1,0)-c(\xi_1q_1+\xi_2q_2)\big]_a .\tag{6.8}$$
This vanishes at $\xi=(1,1)$. Since $L_0:\mathcal Y\to\mathcal Z$ is an isomorphism, there is $y_0\in\mathcal Y$ with $\widetilde{\mathcal G}(0,(1,1),y_0)=0$. The derivative of $\widetilde{\mathcal G}$ in $(\xi,y)$ at this point is
$(\dot\xi,\dot y)\mapsto L_0\dot y+\psi^{-2}D\Theta\,\dot\xi$. Its $\mathcal K_0$-component is, by (6.8), $-16\pi c(\dot\xi_1q_1+\dot\xi_2q_2)$ in the dual basis, an isomorphism $\mathbb R^2\to\mathcal K_0$; its $\mathcal Z$-component is $L_0\dot y+(\ldots)\dot\xi$. So it is block triangular
with invertible diagonal, an isomorphism $\mathbb R^2\times\mathcal Y\to\mathcal X$. The implicit function theorem gives $\tau\mapsto(\xi(\tau),y(\tau))$ with $\widetilde{\mathcal G}=0$ for small $\tau$. For $\varepsilon=\tau^2>0$ this is an exact solution of $\Psi=0$,
with *no* projection left and with correction $w=\psi^2\Phi_\varphi T_0(\varepsilon\,y(\tau))$. Here $y(\tau)$ is bounded, so $\varepsilon\,y(\tau)$ is small, and $w$ is smooth and flat on $\partial\Omega$ by Section A.5, applied to $\varepsilon\,y(\tau)$. It has all the properties used in Section 6.3. $\square$

## 7. The horizon: outermost and strictly area-minimizing

Let $(g,K)$ be the data of Section 6 (or their modification in Section 8), and let $S_r$, $r>r_+$, be the coordinate spheres in $M_+$, with unit normal $\nu$ towards the designated end.

**7.1 The spheres $S_r$.** For a Kerr slice (2.4), $\nu=\sqrt{\Delta/\Sigma}\,\partial_r$ and the area element of $S_r$ is $\sqrt{A_2X^2}=\sqrt{\mathsf D}$, so
$$H(S_r)=\sqrt{\frac\Delta\Sigma}\,\frac{\partial_r\mathsf D}{2\mathsf D}>0,\qquad\partial_r\mathsf D=4r(r^2+a^2)-a^2(1-z^2)(2r-2m)\ge4r^3+2a^2r>0,\tag{7.1}$$
$$\mathrm{tr}_{S_r}\,K=A_2^{-1}K_{zz}+X^{-2}K_{\phi\phi}=0 .\tag{7.2}$$
(In (7.1), $\partial_r\mathsf D-(4r^3+2a^2r)=2a^2rz^2+2a^2m(1-z^2)\ge0$.)
On $\{r_+<r\le r_a\}$ the data are Kerr with $m=1$, and on $\{r\ge r_b\}$ Kerr with $m=1-\varepsilon$ (for the modified data see Section 8); there $H(S_r)>0$ and $\theta_+(S_r)=H(S_r)>0$. On $\overline\Omega$ the data are within $O(\sqrt\varepsilon)$ of $U_*$ in $C^2$, and the minimum of (7.1) over the compact set
$\overline\Omega$ is positive. So for small $\varepsilon$ also $H(S_r)>0$ and $\theta_+(S_r)=H(S_r)+\mathrm{tr}_{S_r}\,K>0$ for $r_a\le r\le r_b$. In short,
$$H(S_r)>0\quad\text{and}\quad\theta_+(S_r)>0\qquad\text{for all }r>r_+.\tag{7.3}$$
Near $S$ the data are exactly Kerr, so $S$ is totally geodesic with $\mathrm{tr}_S\,K=0$ and $\theta_\pm(S)=0$ (Section 2.2).

**7.2 Outermost.** Let $E\subset M_K$ be open with smooth compact boundary, as in Section 1, and $E\cap\{r>R\}=\emptyset$ for some $R$. If $E\cap M_+\ne\emptyset$, then $\theta_+(\partial E)>0$ at some point, with respect to the normal pointing out of $E$. This is the property "outermost" of Section 1.

*Proof.* Let $\bar r=\sup_{E\cap M_+}r$, so $r_+<\bar r\le R$. The closure of $E\cap M_+$ lies in the compact set $S\cup\{r_+<r\le R\}$, so $\bar r$ is attained at some $\bar p\in\overline E\cap M_+$. Since $E$ is open, $r<\bar r$ on $E\cap M_+$; so $\bar p\in\partial E$, and near $\bar p$ the set $E$ lies in $\{r<\bar r\}$. So $\partial E$ is tangent to $S_{\bar r}$ at $\bar p$, with the same outward normal, and it lies on the side $\{r\le\bar r\}$. Comparing second derivatives at $\bar p$, $H_{\partial E}(\bar p)\ge H_{S_{\bar r}}(\bar p)$. Also $\mathrm{tr}_{\partial E}\,K=\mathrm{tr}_{S_{\bar r}}\,K$ at $\bar p$, because the tangent planes agree. So $\theta_+(\partial E)(\bar p)\ge\theta_+(S_{\bar r})(\bar p)>0$ by (7.3). $\square$

In particular, if $\Sigma'=\partial E$ encloses $S$ (that is, $E\supset M_-$) and $\theta_+(\Sigma')\le0$, then $E=M_-$ and $\Sigma'=S$.

**7.3 Strict area minimization.** Let $E\supset M_-$ have locally finite perimeter, and let $E\setminus M_-$ have finite positive volume. Then
$$\mathrm{Per}(E)\ \ge\ \mathrm{Area}(S)+\int_{E\setminus M_-}H(S_r)\,dV\ >\ \mathrm{Area}(S).\tag{7.4}$$

*Proof.* If $\mathrm{Per}(E)=\infty$, there is nothing to prove. The unit field $\nu=\nabla r/|\nabla r|$ is smooth on $M_+$. Near $S$ it is $\partial_s/|\partial_s|$ in the coordinate $s$ of Section 2.2, so it is smooth across $S$. On $M_+$, $\mathrm{div}\,\nu=H(S_r)>0$.

Notation in this proof: $\partial^*E$ is the reduced boundary of $E$, $n_E$ its outward unit normal, and $\mathcal H^2$ is the two-dimensional Hausdorff measure (not the density $\mathcal H$ of (2.2)).

*Bounded enclosures.* Let $E\subset M_-\cup S\cup\{r\le R\}$ up to a null set. Let $\mathsf V$ be a smooth compactly supported vector field on $M_K$ with $|\mathsf V|\le1$ that equals $\nu$ on $S\cup\{r_+<r\le R\}$. By the Gauss–Green formula for the sets $E$ and $M_-$,
$$\mathrm{Per}(E)\ge\int_{\partial^*E}\langle\mathsf V,n_E\rangle=\int_E\,\mathrm{div}\,\mathsf V,\qquad\mathrm{Area}(S)=\int_S\langle\mathsf V,\nu\rangle=\int_{M_-}\,\mathrm{div}\,\mathsf V .$$
Subtraction gives (7.4), because $\mathrm{div}\,\mathsf V=\mathrm{div}\,\nu$ on $E\setminus M_-$.

*Unbounded enclosures.* Let $E_\varrho=E\cap(M_-\cup S\cup\{r<\varrho\})$. For almost every $\varrho$, $\mathrm{Per}(E_\varrho)\le\mathrm{Per}(E)+\mathcal H^2(E\cap S_\varrho)$. By the coarea formula $\int_{r_b}^\infty\mathcal H^2(E\cap S_\varrho)\,d\varrho=\int_{E\cap\{r>r_b\}}|\nabla r|\,dV\le C|E\setminus M_-|<\infty$, so $\mathcal H^2(E\cap S_{\varrho_j})\to0$ for some $\varrho_j\to\infty$ outside the exceptional null set. Apply the first case to $E_{\varrho_j}$ and let $j\to\infty$; since $H>0$, the integrals over $E_{\varrho_j}\setminus M_-$ increase to the integral over $E\setminus M_-$. $\square$

Smooth enclosures are a special case. This proves item 3 of Theorem A.

## 8. Data without continuous symmetry

Let $\mathsf U$ be the data of Section 6 for a given $\varepsilon<\varepsilon_0$. On $\{r\ge r_b\}$ they are the slice $t=0$ of the Kerr spacetime with parameters $(m_\varepsilon,a_\varepsilon)$. Let $\kappa\in C_c^\infty((r_b+1,r_b+2))$, $\kappa\ge0$, $\kappa\not\equiv0$, and
$$f=\kappa(r)(1-z^2)\cos2\phi ,$$
a smooth function on the slice. For small $\eta>0$ the graph $t=\eta f$ is a spacelike hypersurface of this Kerr spacetime. It agrees with $t=0$ outside $r_b+1<r<r_b+2$. Replace the data on $\{r>r_b\}$ by the data induced on the graph. The new data are smooth and complete, and they are vacuum, because the graph lies in a vacuum spacetime. They are unchanged for
$r\le r_b+1$ and $r\ge r_b+2=24$, so items 1 and 2 hold as stated in item 4. They differ from the old ones only on the compact set $r_b+1\le r\le r_b+2$, and there both depend smoothly on $(\eta,\varepsilon)$, also at $\varepsilon=0$. So they are $O_k(\eta)$-close to the old ones in every $C^k$, uniformly in $\varepsilon\in(0,\varepsilon_0)$. For small $\eta$ (7.3) persists, and 7.2 and 7.3 apply word for word. Take such an $\eta=\eta(\varepsilon)>0$ with $\eta(\varepsilon)\to0$ as $\varepsilon\to0$; then item 5 holds as well.

**Lemma 8.1.** If $\mathcal L_Xg=0$ and $\mathcal L_XK=0$ for the new data, then $X=0$.

*Proof.* $(0,X)$ is a KID, since $\mathcal D=-\mathcal L_Xg$ in (2.7) and $\mathcal A=\mathcal L_XP$ in (2.8) for $N=0$, $Y=X$. By Lemma 2.2, applied to the connected open piece $\{r>r_b\}$ of the graph in the Kerr exterior $(m_\varepsilon,a_\varepsilon)$, there are constants with $X=c_1\partial_t+c_2\partial_\phi$ along the graph over $\{r>r_b\}$. On $\{r>r_b+2\}$ the hypersurface is $t=0$, and the normal component of
$c_1\partial_t+c_2\partial_\phi$ is $c_1N$. It vanishes, so $c_1=0$. $X$ is tangent to the graph, so $0=c_2\partial_\phi(t-\eta f)=-\eta c_2\partial_\phi f=2\eta c_2\kappa(1-z^2)\sin2\phi$ for all points, and $c_2=0$. So the Killing field $X$ of $g$ vanishes on an open set of the connected manifold $M_K$, hence everywhere. $\square$

This proves item 4. In particular the data have no axial symmetry.

## 9. The Corollary and exterior conditions

*Corollary.* The fields on $S$, with all jets, are those of the Kerr bifurcation sphere with $M=1$, $a=3/5$, which is a cross-section of a Kerr horizon. So $J(S)=3/5$. With $q=0$ and $A=4\pi(\frac{81}{25}+\frac9{25})=\frac{72\pi}5$:
$\frac A{16\pi}=\frac9{10}$, $\frac{4\pi J^2}A=\frac{36}{25}\cdot\frac5{72}=\frac1{10}$, and $\frac A{4\pi}-2J=\frac{18}5-\frac65=\frac{12}5>0$, so the branch condition in (1.1) holds strictly. By Theorem A, $m=1-\varepsilon$. $\square$ (Check 6.)

These data do not violate the usual Penrose inequality: $m^2=(1-\varepsilon)^2\ge\frac A{16\pi}=\frac9{10}$ for small $\varepsilon$. What fails is the additional angular momentum term.

*Scope.* The Corollary excludes every $J$ that is determined by the data at $S$ and has the Kerr–Newman value on cross-sections of Kerr–Newman horizons. The first question of the problem is whether one can define a $J$ that has the Kerr–Newman value in the stationary case and makes (1.1) a sharp bound. So, if no further condition is put on the exterior, the answer is negative in the stricter version of the question, in which $J$ has to be computed only from the fields induced on $S$ (Physics Commons issue #6270, <https://github.com/OpenRSI-Foundation/physics-commons/issues/6270>; not opened in this run). According to the statement of the problem that I worked from, the issue asks "that J be a quasi-local angular momentum of S, computed only from the fields induced on S (its metric, the extrinsic curvature of the data along S, and the electromagnetic field on S), not from m or other exterior information, continuous in these fields, and equal to the Kerr-Newman |J| on every Kerr-Newman horizon cross-section". The Corollary does not use the continuity. The Corollary does not exclude a $J$ that also depends on the exterior of $S$. One quantity of that kind, the modulus of the angular momentum of the designated end, is $3/5$ for these data as well (item 2 of Theorem A), so (1.1) fails for it too, with the same numbers.

*Exterior conditions.* Let $k\ge2$, and use on the designated end the Cartesian coordinates that belong to the spherical coordinates $(r,\theta,\phi)$. Consider the class of vacuum data on $M_K$ that agree with $U_*$ on $M_-\cup S\cup\{r\le r_a\}$, for which
$$\|(g-g_*,K-K_*)\|:=\sup_{r\ge r_b}\Big(\sum_{j\le k}r^{1+j}|\partial^j(g-g_*)|+\sum_{j\le k-1}r^{2+j}|\partial^j(K-K_*)|\Big)$$
is finite, and for which $\frac1{8\pi}\oint_rP^r{}_\phi\,dz\,d\phi$ (Section 2.3) has a limit as $r\to\infty$ that equals the value $-3/5$ of $U_*$ (same signed angular momentum of the designated end). Give this class the topology of the norm above together with $C^k(\overline\Omega)$. The data constructed in Section 6 belong to it and converge to $U_*$ as $\varepsilon\to0$: on $\overline\Omega$ by item 5, and on the end because $(m_\varepsilon,a_\varepsilon)\to(1,a)$. The same is true for the data of item 4, since $\eta(\varepsilon)\to0$ (Section 8). So every condition on the exterior that holds on a neighbourhood of the Kerr slice in this class holds for the data of Theorem A with small $\varepsilon$, and does not restore the inequality. This is a negative statement only. No sufficient exterior condition is claimed.

## 10. Optional: a strictly future cut ($\theta_-<0$)

In Theorem A both expansions of $S$ vanish. If one insists on a *strictly* future trapped surface, $\theta_+=0>\theta_-$, the following corollary applies. It also covers a quantity $J$ that is only required to
take the Kerr–Newman value on cross-sections of the future event horizon that do not meet the bifurcation sphere. Theorem A does not depend on it.

**Corollary 10.1.** There is $\eta_0>0$ such that for $0<\eta<\eta_0$ and $0<\varepsilon<\varepsilon_0$ ($\varepsilon_0$ from Theorem A) there are smooth, complete vacuum data on $M_K$ and a sphere $S_\eta\subset\{r_+<r<r_a\}$ with the following properties (here $r$ is the function on $M_K$ of Section 1, a label of the points of $M_K$; it is not the Boyer–Lindquist radius along the hypersurface $\Sigma_\eta$ below). Items 2, 4 and 5 of Theorem A hold (for item 4 the change of Section 8 is made as well, with its own parameter $\eta(\varepsilon)$, which is not the $\eta$ here). On $M_-\cup S\cup\{r\le r_a\}$ the data are those of a spacelike hypersurface $\Sigma_\eta$ of the
maximal Kerr spacetime ($M=1$, $a=3/5$), and $S_\eta$ is a cross-section of the future event horizon of the designated side that does not meet the bifurcation sphere. $S_\eta$ has area $72\pi/5$, $\theta_+=0$ and $\theta_-<0$. It is outermost, and it has strictly less area than every other enclosure towards the designated end; here $M_-$, $S$, $M_+$ in the
definitions of Section 1 are replaced by $M_-^\eta$, $S_\eta$, $M_+^\eta$, where $M_\pm^\eta$ are the two components of $M_K\setminus S_\eta$ and $M_+^\eta$ contains the designated end. The Corollary of Section 1 holds with $S_\eta$ in place of $S$.

*Proof.* Let $\Sigma_0=\{t_{\mathrm{BL}}=0\}$, $s$ the coordinate of Section 2.2, and $s_c>0$ with $r_++s_c^2<r_a$.

*The hypersurfaces.* Let $v=\sqrt{\Sigma(r_+,z)}>0$ on $S$, and let $f$ be a smooth axisymmetric function on $\Sigma_0$, supported in $|s|<s_c$, that near $S$ is equal to $v$ and independent of $s$. Move $\Sigma_0$ along a timelike vector field that equals $n$ on $\Sigma_0$, for the parameter time $\eta f$. For small $\eta$ this is an embedding of $M_K=\Sigma_0$ onto a smooth spacelike hypersurface $\Sigma_\eta$, and it is the identity for
$|s|\ge s_c$. I identify $\Sigma_\eta$ with $M_K$ by this embedding; $r$ and $s$ remain functions on $M_K$. The future horizon $\mathcal H^+$ of the designated side, continued smoothly through $S$, is a null hypersurface with tangent direction $n+\nu$ at $S$. So $S_\eta=\Sigma_\eta\cap\mathcal H^+$ is a smooth graph over $S$, with initial velocity $v(n+\nu)$ in $\eta$; since $v>0$, for small $\eta>0$ it lies in the future half of $\mathcal H^+$ and in $\{r_+<r<r_a\}$, and it does not meet the bifurcation sphere. $\mathcal H^+$ is a Killing horizon: its null generators have zero expansion. So
$\theta_+(S_\eta)=0$ and $\mathrm{Area}(S_\eta)=\mathrm{Area}(S)$.

*The mean curvature of $S_\eta$ in $\Sigma_\eta$ is positive.* At $\eta=0$ it is $0$. Its $\eta$-derivative at $\eta=0$ is the sum of the effect of moving $S$ inside $\Sigma_0$ with speed $v$ along $\nu$ and the effect $\mathcal B f$ of moving the hypersurface with speed $f$ along $n$, with $\mathcal B$ linear. *First effect:* the spheres $S_{r_++s^2}$ have at $s=0$ the normal speed
$|\partial_s|=2\sqrt{\Sigma(r_+,z)/(r_+-r_-)}=2v/\sqrt{r_+-r_-}$, and by (7.1) $\partial_sH=\sqrt{\frac{r_+-r_-}{\Sigma}}\frac{\partial_r\mathsf D}{2\mathsf D}$ at $s=0$. The first variation of $H$ is linear in the speed, so the first effect is
$$\mathsf h:=\frac{r_+-r_-}{2\sqrt{\Sigma}}\,\frac{\partial_r\mathsf D}{2\mathsf D}\Big|_{r_+}>0 .$$
*Second effect:* the isometry $(t,\phi)\mapsto(-t,-\phi)$ of Kerr extends smoothly across $S$. It maps $\Sigma_0$, $S$ and $M_+$ to themselves, so it preserves $\nu$, and it reverses $n$. So $\mathcal B(f\circ\iota)=-(\mathcal Bf)\circ\iota$ with $\iota:\phi\mapsto-\phi$. $f$ is axisymmetric, hence so is $\mathcal Bf$, and $\mathcal Bf=-\mathcal Bf=0$. (Directly: $\mathcal Bf=-2K(\nu,\nabla_Sf)$, because $S$ is totally geodesic, $\mathrm{tr}_{S_r}\,K=0$ for all $r$, and by (2.6) $K(\nu,\cdot)$ has on $S$ only a $\phi$-component, which does not depend on $\phi$; this is $0$ for axisymmetric $f$.) So $H(S_\eta)=\eta\,\mathsf h+O(\eta^2)>0$ for small $\eta>0$, and
$\theta_-(S_\eta)=\theta_+(S_\eta)-2H(S_\eta)=-2H(S_\eta)<0$.

*A foliation.* Choose surfaces $S_{\eta,s}\subset\Sigma_\eta$, $0\le s\le s_c$, depending smoothly on $(\eta,s)$, that foliate the part of $\Sigma_\eta$ between $S_{\eta,0}=S_\eta$ and $S_{\eta,s_c}=S_{r_++s_c^2}$, with $S_{0,s}=S_{r_++s^2}$, and with $S_{\eta,s}=S_{r_++s^2}$ for $s$ near $s_c$, where $\Sigma_\eta=\Sigma_0$. For example, let $s'$ be the coordinate $s$ as a function on $M_K$, write $S_\eta=\{s'=\sigma_\eta\}$ with a function $\sigma_\eta$ on $S^2$, and take $S_{\eta,s}=\{s'=s+(1-\chi_1(s))\,\sigma_\eta\}$ with a cut-off $\chi_1$ that is $0$ near $0$ and $1$ near $s_c$; for small $\eta$ this is increasing in $s$. Their mean curvature $H(\eta,s)$ and expansion $\theta_+(\eta,s)$ are smooth functions on $[0,\eta_1]\times[0,s_c]\times S^2$. We know
$H(0,s)=\theta_+(0,s)>0$ for $s>0$; $H(0,0)=0$, $\partial_sH(0,0)>0$, $\partial_\eta H(0,0)=\mathsf h>0$; and $\theta_+(\eta,0)=0$, $\partial_s\theta_+(0,0)>0$. By Taylor's formula near $(\eta,s)=(0,0)$ and compactness elsewhere, for small $\eta>0$: $H(\eta,s)>0$ for $0\le s\le s_c$, and $\theta_+(\eta,s)>0$ for $0<s\le s_c$.

*Conclusion.* The data of Theorem A are those of $\Sigma_0$ on $M_-\cup S\cup\{r\le r_a\}$; replace them there by the data of $\Sigma_\eta$. The leaves $S_{\eta,s}$ and the spheres $S_r$, $r\ge r_++s_c^2$, foliate $S_\eta\cup M_+^\eta$ with $H>0$ and, outside $S_\eta$, $\theta_+>0$. Let $\hat s$ be the function on $S_\eta\cup M_+^\eta$ that is equal to $s$ on $S_{\eta,s}$ and to $\sqrt{r-r_+}$ on $S_r$, $r\ge r_++s_c^2$. It is smooth, and $d\hat s\ne0$.
The proofs in Sections 7.2 and 7.3 hold with $M_\pm^\eta$, $S_\eta$, $\hat s$ in place of $M_\pm$, $S$, $r$: in 7.2 take the supremum of $\hat s$ over $E\cap M_+^\eta$; in 7.3 take $\nu=\nabla\hat s/|\nabla\hat s|$, extended a little across $S_\eta$; for large $r$ nothing changes. $\varepsilon_0$ is not affected: the change is made in $M_-\cup S\cup\{r<r_a\}$, and no bound on $\varepsilon$ in Sections 3, 6 and 7 involves this set. The fields on $S_\eta$ are those of a cross-section of the Kerr horizon, so $J(S_\eta)=3/5$. $\square$

(Check 9 recomputes $\mathsf h$ in two independent ways: from the stability operator $-\Delta_S-\mathrm{Ric}(\nu,\nu)$ of $S$ applied to $v$, and from the 4-metric in ingoing Kerr coordinates, where $S_\eta$ is to first order a cut $\{r=r_+,\ \mathsf v=\mathrm{const}\}$ of the horizon ($\mathsf v$ is the advanced time). The values are $0.42$–$0.44$ at the latitudes tested.)

## Appendix A. A direct proof of Proposition 4.2

The weights are (3.1): $\varphi=x^2$, $\psi=e^{-1/x}$, on $\Omega$, $0<x\le\frac12$. All norms, adjoints and measures are those of $g_*$. $L^2_\psi$ has the squared norm $\int\psi^2|\cdot|^2d\mu_*$. Write $y=(Y,N)$. The first component of $\Psi$ is a covector field; vector and covector fields are identified by $g_*$ throughout this appendix, so that $y$, $\mathcal K_0$ and the values of $\Psi$ lie in the same spaces. $C$ denotes constants that depend only on $b_*$, $\Omega$, $x$ and $\mathcal C$, and on the charts, $\lambda$ and the cut-offs, which are fixed once.

*Plan.* A.1 defines the weighted adjoint $T_0$ of the linearized constraints and $L_0=T_0^*T_0$. A.2 shows that $T_0$ is bounded below modulo the KIDs: near $\partial\Omega$ by weighted integral inequalities, in the interior by compactness. A.3 turns this into an isomorphism of weighted Sobolev spaces.
A.4 solves the nonlinear projected equation by a contraction. A.5 shows that the correction is smooth and vanishes to infinite order at $\partial\Omega$. A.6 lists the textbook facts.

### A.1 The operators

Let $P_0=D\Psi(b_*)$ and let $P_0^*$ be its formal $L^2$ adjoint. Put $\Phi_\varphi(u_1,u_2)=(\varphi u_1,\varphi^2u_2)$ and
$$T_0=\Phi_\varphi P_0^*,\qquad L_0=T_0^*T_0=\psi^{-2}P_0\,\Phi_\varphi\,\psi^2\,T_0,$$
where $T_0^*$ is the adjoint in $L^2_\psi$: $\langle T_0y,u\rangle_{L^2_\psi}=\int\langle P_0^*y,\Phi_\varphi\psi^2u\rangle=\int\psi^2\langle y,\psi^{-2}P_0\Phi_\varphi\psi^2u\rangle$. By the computation in the proof of Lemma 4.1 (or by (CD 2.4)),
$$T_0y=\Big(\varphi\,\alpha(\mathcal L_Yg_*-2NK_*),\ \varphi^2\big[\alpha(\nabla\nabla N)+a_1*\nabla Y+a_2*Y+a_3N\big]\Big),\qquad\alpha(S)=S-(\mathrm{tr}\,S)g_*,\tag{A.1}$$
with tensors $a_1,a_2,a_3$ smooth on $\overline\Omega$. $\alpha$ is invertible on symmetric 2-tensors in dimension 3. Let
$$\|y\|_{\mathfrak H}^2=\int_\Omega\psi^2\big(|Y|^2+\varphi^2|\nabla Y|^2+N^2+\varphi^2|\nabla N|^2+\varphi^4|\nabla\nabla N|^2\big)d\mu_*,\qquad\mathfrak H=H^1_{\varphi,\psi}\times H^2_{\varphi,\psi}.$$
$C_c^\infty(\Omega)$ is dense in $\mathfrak H$ and in every $H^m_{\varphi,\psi}$: the cut-offs $\chi_j=\chi_0(jx)$ of Lemma 4.1 satisfy $\varphi^i|\nabla^{(i)}\chi_j|\le C_i$, so $\chi_jy\to y$; then mollify. The kernel of $T_0$ in $\mathfrak H$ is $\mathcal K_0=\mathrm{span}\{e_1,e_2\}$ (Lemma 4.1).
$\perp$ is orthogonality in $L^2_\psi$, and $\pi$ is the orthogonal projection onto $\mathcal K_0^\perp$.

### A.2 Coercivity

**Lemma A.1.** (a) For $j\in\{0,1,2\}$ there is $x_0>0$ such that for tensor fields $u$ with compact support in $\{0<x<x_0\}$, $\int\psi^2x^{2j}|u|^2\le C\int\psi^2x^{2j+4}|\nabla u|^2$.
(b) There is $x_0>0$ such that for vector fields $Y$ with compact support in $\{0<x<x_0\}$, $\int\psi^2|Y|^2\le C\int\psi^2x^4|\mathcal L_Yg_*|^2$.
(c) For vector fields $Y$ with compact support in $\Omega$, $\int\psi^2x^4|\nabla Y|^2\le C\int\psi^2\big(x^4|\mathcal L_Yg_*|^2+|Y|^2\big)$.

*Proof.* Note $\nabla(\psi^2)=2x^{-2}\psi^2\nabla x$, and $|\nabla x|\ge c_0>0$ near $\partial\Omega$.

(a) $\mathrm{div}(\psi^2x^{2j+2}\nabla x)=\psi^2\big[2x^{2j}|\nabla x|^2+(2j+2)x^{2j+1}|\nabla x|^2+x^{2j+2}\Delta x\big]\ge c\,\psi^2x^{2j}$ for small $x$. So
$c\int\psi^2x^{2j}|u|^2\le-\int\psi^2x^{2j+2}\langle\nabla x,\nabla|u|^2\rangle\le C\int\psi^2x^{2j+2}|u||\nabla u|$, and Cauchy–Schwarz gives (a).

(b) Let $S=\frac12\mathcal L_Yg_*$. For every smooth vector field $W$, the pointwise identity
$$2S(Y,W)=-\mathrm{div}\,Y\,\langle Y,W\rangle-Y^iY^j\nabla_iW_j-\tfrac12\,\mathrm{div}\,W\,|Y|^2+\mathrm{div}\big(\langle Y,W\rangle Y+\tfrac12|Y|^2W\big)\tag{A.2}$$
holds. Take $W=\psi^2x^2\nabla x$. Then $\nabla_iW_j=\psi^2\big(2\nabla_ix\nabla_jx+O(x)\big)$, and integration gives
$$\int\psi^2\big(2\langle Y,\nabla x\rangle^2+|\nabla x|^2|Y|^2+O(x)|Y|^2\big)=-\int\big(2S(Y,W)+\mathrm{div}\,Y\langle Y,W\rangle\big)\le C\int\psi^2x^2|S||Y| .$$
For small $x_0$ the left side is at least $c\int\psi^2|Y|^2$, and Cauchy–Schwarz gives (b).

(c) For compactly supported $Z$, $\nabla_iZ_j\nabla^jZ^i=(\mathrm{div}\,Z)^2-\mathrm{Ric}(Z,Z)+\nabla_i(Z^j\nabla_jZ^i-Z^i\,\mathrm{div}\,Z)$, so
$$\int\tfrac12|\mathcal L_Zg_*|^2=\int|\nabla Z|^2+(\mathrm{div}\,Z)^2-\mathrm{Ric}(Z,Z).\tag{A.3}$$
Apply this to $Z=\psi x^2Y$. Since $|\nabla(\psi x^2)|\le C\psi$, one has $\psi^2x^4|\nabla Y|^2\le2|\nabla Z|^2+C\psi^2|Y|^2$ and $|\mathcal L_Zg_*|^2\le2\psi^2x^4|\mathcal L_Yg_*|^2+C\psi^2|Y|^2$. $\square$

**Lemma A.2.** $\|y\|_{\mathfrak H}\le C\|T_0y\|_{L^2_\psi}$ for all $y\in\mathfrak H\cap\mathcal K_0^\perp$.

*Proof.* *Step 1: near the boundary.* Let $y\in C_c^\infty$ have support in $\{0<x<x_0\}$. By (A.1) and the invertibility of $\alpha$,
$$x^2|\mathcal L_Yg_*|\le C|(T_0y)_1|+Cx^2|N|,\qquad x^4|\nabla\nabla N|\le C|(T_0y)_2|+Cx^4(|\nabla Y|+|Y|+|N|).$$
Lemma A.1 (b), (c) bound $\int\psi^2(|Y|^2+x^4|\nabla Y|^2)$ by $C\|T_0y\|^2+Cx_0^4\int\psi^2N^2$. Lemma A.1 (a) with $(u,j)=(\nabla N,2)$ and $(N,0)$ bounds $\int\psi^2(N^2+x^4|\nabla N|^2+x^8|\nabla\nabla N|^2)$ by
$C\int\psi^2x^8|\nabla\nabla N|^2\le C\|T_0y\|^2+Cx_0^4\|y\|_{\mathfrak H}^2$. Fix $x_0$ so small that the terms with $x_0^4$ are absorbed (Lemma A.1 remains true with the same $C$ for smaller $x_0$): $\|y\|_{\mathfrak H}\le C\|T_0y\|$.

*Step 2: globally.* Let $\theta=\theta(x)$ be $1$ for $x\le x_0/2$ and $0$ for $x\ge x_0$. The commutator $[T_0,\theta]$ involves only $Y,N,\nabla N$ on $\mathrm{supp}\,d\theta$. On $\{x\ge x_0/2\}$ the weights are bounded above and below, and (c), (A.1) and interpolation ($\|\nabla N\|\le\epsilon\|\nabla\nabla N\|+C_\epsilon\|N\|$ for compactly
supported $N$) give for $(1-\theta)y$ the bound $\|(1-\theta)y\|_{\mathfrak H}\le C(\|T_0(1-\theta)y\|+\|(1-\theta)y\|_{L^2})$. Adding Step 1 for $\theta y$, there is a domain $\Omega'\Subset\Omega$ with smooth boundary such that, for all $y\in\mathfrak H$ by density,
$$\|y\|_{\mathfrak H}\le C\big(\|T_0y\|_{L^2_\psi}+\|Y\|_{L^2(\Omega')}+\|N\|_{H^1(\Omega')}\big).\tag{A.4}$$

*Step 3: compactness.* If the lemma fails there are $y_j\in\mathfrak H\cap\mathcal K_0^\perp$ with $\|y_j\|_{\mathfrak H}=1$, $\|T_0y_j\|\to0$. By Rellich's theorem a subsequence converges in $L^2(\Omega')\times H^1(\Omega')$. By (A.4) for $y_i-y_j$ it is Cauchy in $\mathfrak H$. The limit $y$ has
$\|y\|_{\mathfrak H}=1$, $T_0y=0$, $y\in\mathcal K_0^\perp$: a contradiction. $\square$

### A.3 The linear isomorphism

*Scaled charts.* Fix finitely many coordinate charts covering $\overline\Omega$ (the product of $r$ and charts of $S^2$). For $p\in\Omega$ let $\kappa_p(\zeta)=p+\lambda\varphi(p)\zeta$, $\zeta\in B_1\subset\mathbb R^3$, in a chart around $p$, with a fixed small $\lambda>0$. Since $\varphi(p)=x(p)^2$, $\kappa_p(B_1)\subset\Omega$, and
$x\circ\kappa_p=x(p)(1+O(\lambda x(p)))$. Moreover $\partial_\zeta^\alpha\big(\frac1{x\circ\kappa_p}-\frac1{x(p)}\big)=O(\varphi(p)^{|\alpha|}x(p)^{-1-|\alpha|})=O(x(p)^{|\alpha|-1})$ for $|\alpha|\ge1$, and the undifferentiated difference is $O(\lambda)$. So
$$\frac{\varphi\circ\kappa_p}{\varphi(p)},\ \ \frac{\psi\circ\kappa_p}{\psi(p)}\ \text{ and their reciprocals are bounded in every }C^m(B_1)\text{, uniformly in }p.\tag{A.5}$$
(This is where $\varphi=x^2$ matches $\psi=e^{-1/x}$.) Choose points $p_j$ such that the sets $\kappa_{p_j}(B_{1/2})$ cover $\Omega$ and no point lies in more than $C$ of the sets $\kappa_{p_j}(B_1)$; a maximal family with disjoint $\kappa_{p_j}(B_{\rho_0})$ does this if $\lambda$ and $\rho_0$ are small (depending on the charts), because $\varphi$ changes by a
factor close to 1 on each set and the transition maps between the charts have bounded distortion. For a tensor field $u$ on $\Omega$ let $\hat u_p=\psi(p)\varphi(p)^{3/2}\,u\circ\kappa_p$ (components). By (A.5) and the change of variables,
$$C_m^{-1}\|u\|^2_{H^m_{\varphi,\psi}}\le\sum_j\|\hat u_{p_j}\|^2_{H^m(B_{1/2})}\le\sum_j\|\hat u_{p_j}\|^2_{H^m(B_1)}\le C_m\|u\|^2_{H^m_{\varphi,\psi}} .\tag{A.6}$$

*$T_0$ in a chart.* $\widehat{(T_0y)}_p=T_p\hat y_p$, where by (A.1), with $g_*$ evaluated at $\kappa_p(\zeta)$ and $(\ldots)$ standing for coefficients bounded in every $C^m(B_1)$ uniformly in $p$,
$$(T_p\hat y)_1=\tfrac{\varphi\circ\kappa_p}{\lambda\varphi(p)}\,\alpha\big(2g_{*k(i}\partial_{\zeta_{j)}}\hat Y^k\big)+\varphi(p)\big[(\ldots)\hat Y+(\ldots)\hat N\big],$$
$$(T_p\hat y)_2=\tfrac{(\varphi\circ\kappa_p)^2}{\lambda^2\varphi(p)^2}\,\alpha(\partial_\zeta^2\hat N)+\varphi(p)\big[(\ldots)\partial_\zeta\hat N+(\ldots)\partial_\zeta\hat Y\big]+\varphi(p)^2\big[(\ldots)\hat Y+(\ldots)\hat N\big].\tag{A.7}$$
In particular $T_0:H^{m+1}_{\varphi,\psi}\times H^{m+2}_{\varphi,\psi}\to H^m_{\varphi,\psi}\times H^m_{\varphi,\psi}$ and, by transposition, $\psi^{-2}P_0\Phi_\varphi\psi^2:H^{m+2}_{\varphi,\psi}\times H^{m+2}_{\varphi,\psi}\to H^{m+1}_{\varphi,\psi}\times H^m_{\varphi,\psi}$ are bounded.

**Lemma A.3.** Let $\mathcal Y=\mathcal K_0^\perp\cap(H^5_{\varphi,\psi}\times H^6_{\varphi,\psi})$ and $\mathcal Z=\mathcal K_0^\perp\cap(H^3_{\varphi,\psi}\times H^2_{\varphi,\psi})$. Then $L_0:\mathcal Y\to\mathcal Z$ is an isomorphism of Banach spaces.

*Proof.* $L_0$ is bounded from $\mathcal Y$ into $H^3_{\varphi,\psi}\times H^2_{\varphi,\psi}$ by the mapping properties above, and $\langle L_0y,e_a\rangle_{L^2_\psi}=\langle T_0y,T_0e_a\rangle=0$. It is injective: $L_0y=0$ gives $\|T_0y\|^2=\langle L_0y,y\rangle=0$, so $y\in\mathcal K_0\cap\mathcal K_0^\perp=0$.

*Weak solutions.* Let $f\in\mathcal Z$. By Lemma A.2 the form $\langle T_0y,T_0v\rangle_{L^2_\psi}$ is an inner product on $\mathfrak H\cap\mathcal K_0^\perp$ equivalent to that of $\mathfrak H$. By the Riesz theorem there is a unique $y\in\mathfrak H\cap\mathcal K_0^\perp$ with $\langle T_0y,T_0v\rangle=\langle f,v\rangle$ for all
$v\in\mathfrak H\cap\mathcal K_0^\perp$, and then for all $v\in\mathfrak H$, since both sides vanish on $\mathcal K_0$. Moreover $\|y\|_{\mathfrak H}\le C\|f\|_{L^2_\psi}$.

*The equation in a chart.* It reads $\mathcal L_p\hat y=\varpi_p\hat f$ in the weak sense, where
$$\langle\mathcal L_pV,v\rangle=\int_{B_1}\varpi_p\langle T_pV,T_pv\rangle\,d\zeta,\qquad\varpi_p=\Big(\frac{\psi\circ\kappa_p}{\psi(p)}\Big)^2\sqrt{g_*}\circ\kappa_p .\tag{A.8}$$
Gårding's inequality holds with a constant independent of $p$:
$$\|v\|_{H^1\times H^2}\le C\big(\|T_pv\|_{L^2}+\|v\|_{L^2}\big),\qquad v\in H^1_0\times H^2_0(B_1).\tag{A.9}$$
Indeed (A.3) for the metric $g_*\circ\kappa_p$ on $B_1$ controls $\partial_\zeta v_Y$ by $(T_pv)_1$ and $v$; $\alpha$ is invertible, so (A.7) controls $\partial_\zeta^2v_N$ by $(T_pv)_2$, $\partial_\zeta v_Y$, $\partial_\zeta v_N$ and $v$; and $\partial_\zeta v_N$ is interpolated.

*Localized form.* Let $H^{-1}\times H^{-2}$ be the dual of $H^1_0\times H^2_0$. By (A.7) the entries of $\mathcal L_p$ have the orders $\begin{pmatrix}2&3\\3&4\end{pmatrix}$ in $(\hat Y,\hat N)$, so $\mathcal L_p$ is bounded from $H^1\times H^2$ to $H^{-1}\times H^{-2}$, and its commutator with a smooth function is bounded from $L^2\times H^1$ to $H^{-1}\times H^{-2}$. For a ball $B\subset B_1$, $\theta\in C_c^\infty(B)$ and $V\in H^1\times H^2(B)$ this gives
$$\|\theta V\|^2_{H^1\times H^2}\le C\big(|\langle\mathcal L_pV,\theta^2V\rangle|+\|V\|^2_{L^2\times H^1(B)}\big),\tag{A.10}$$
because $\langle\mathcal L_pV,\theta^2V\rangle=\langle\mathcal L_p(\theta V),\theta V\rangle+\langle[\theta,\mathcal L_p]V,\theta V\rangle$. The first term is $\int\varpi_p|T_p(\theta V)|^2$, which (A.9) bounds from below; the second is at most $C\|V\|_{L^2\times H^1(B)}\|\theta V\|_{H^1\times H^2}$.

*Interior regularity, uniformly in $p$.* Let $1\le j\le4$ and let $\hat y\in H^j\times H^{j+1}$ on a ball. For $|\gamma|=j-1$ and a difference quotient $D_h$ put $V_h=D_h\partial^\gamma\hat y$. On a smaller ball $V_h$ is in $H^1\times H^2$ for each $h$, it is bounded in $L^2\times H^1$ uniformly in $h$, and
$$\mathcal L_pV_h=D_h\partial^\gamma(\varpi_p\hat f)-[D_h\partial^\gamma,\mathcal L_p]\hat y$$
is bounded in $H^{-1}\times H^{-2}$ by $C\big(\|\hat f\|_{H^3\times H^2}+\|\hat y\|_{H^j\times H^{j+1}}\big)$, uniformly in $h$: $D_h\partial^\gamma$ has order $j\le4$, and the commutator has one order less than the product $D_h\partial^\gamma\mathcal L_p$. By (A.10), $\theta V_h$ is bounded in $H^1\times H^2$ uniformly in $h$. So $\hat y\in H^{j+1}\times H^{j+2}$ on a smaller ball. Four steps, starting from $\hat y\in H^1\times H^2(B_1)$, give
$$\|\hat y\|_{H^5\times H^6(B_{1/2})}\le C\big(\|\hat f\|_{H^3\times H^2(B_1)}+\|\hat y\|_{H^1\times H^2(B_1)}\big),\qquad C\text{ independent of }p.$$
Square, take $p=p_j$, sum, and use (A.6): $\|y\|_{H^5_{\varphi,\psi}\times H^6_{\varphi,\psi}}\le C(\|f\|_{H^3_{\varphi,\psi}\times H^2_{\varphi,\psi}}+\|y\|_{\mathfrak H})\le C\|f\|_{\mathcal Z}$. So $y\in\mathcal Y$, $L_0y=f$, and the inverse is bounded. $\square$

### A.4 The nonlinear map and the solution of the projected problem

**Lemma A.4.** Let $\mathcal X=H^3_{\varphi,\psi}\times H^2_{\varphi,\psi}$. There are $\delta,R>0$ such that
$$F(b,y)=\psi^{-2}\big[\Psi(b+\psi^2\Phi_\varphi T_0y)-\Psi(b)\big]$$
is a $C^\infty$ map from $\{b\in C^4(\overline\Omega):\|b-b_*\|_{C^4}<\delta\}\times\{y\in H^5_{\varphi,\psi}\times H^6_{\varphi,\psi}:\|y\|<R\}$ to $\mathcal X$, with bounded derivatives of every order, and $D_yF(b_*,0)=L_0$. The same is true of $F_b$ in Section 4.4 for $\|b-b_*\|_{C^6}<\delta$.

*Proof.* In coordinates $\Psi$ has the form $J=\mathsf J_1(g)\partial K+\mathsf J_2(g)\,\partial g\,K$, $\rho=\mathsf R_1(g)\partial^2g+\mathsf R_2(g)\,\partial g\,\partial g+\mathsf R_3(g)KK$ with coefficients smooth in $g$. So $\Psi$ is homogeneous under scaling: with $\hat b=(\lambda\varphi(p)K\circ\kappa_p,\ g\circ\kappa_p)$, and derivatives in $\zeta$ on the right,
$$(\lambda\varphi(p))^2\,\Psi(b)\circ\kappa_p=\Psi(\hat b).$$
Let $w=\psi^2\Phi_\varphi T_0y$ and $\mu_p=\psi(p)\varphi(p)^{1/2}\in(0,1]$. By the definition of $\hat{\ }$, the scaled perturbation $(\lambda\varphi(p)w_1\circ\kappa_p,\ w_2\circ\kappa_p)$ equals $\mu_p\,\omega_pT_p\hat y$, where
$\omega_p=\mathrm{diag}\big(\lambda\frac{(\psi\circ\kappa_p)^2}{\psi(p)^2}\frac{\varphi\circ\kappa_p}{\varphi(p)},\ \frac{(\psi\circ\kappa_p)^2}{\psi(p)^2}\frac{(\varphi\circ\kappa_p)^2}{\varphi(p)^2}\big)$ is bounded in every $C^m$ by (A.5). Since $\psi(p)\varphi(p)^{3/2}\cdot\psi(p)^{-2}\varphi(p)^{-2}=\mu_p^{-1}$,
$$\widehat{F(b,y)}_p=\frac{\psi(p)^2}{\lambda^2(\psi\circ\kappa_p)^2}\;\mu_p^{-1}\Big[\Psi\big(\hat b+\mu_p\,\omega_pT_p\hat y\big)-\Psi(\hat b)\Big]
=\frac{\psi(p)^2}{\lambda^2(\psi\circ\kappa_p)^2}\int_0^1D\Psi\big(\hat b+\sigma\mu_p\omega_pT_p\hat y\big)[\omega_pT_p\hat y]\,d\sigma .\tag{A.11}$$
In dimension 3, $H^2(B_1)$ and $H^3(B_1)$ are algebras, and $H^4(B_1)\subset C^{2}(\overline{B_1})$. So $\Psi$ is a smooth map from pairs in $C^4(\overline{B_1})+H^4(B_1)$ with metric part near $g_*\circ\kappa_p$ to $H^3\times H^2(B_1)$. Since $\|T_p\hat y\|_{H^4}\le C\|\hat y\|_{H^5\times H^6}$, (A.11) is a smooth function of $(\hat b,\hat y)$
that vanishes at $\hat y=0$, with bounds on all derivatives that are uniform in $p$ (here $\mu_p\le1$ is used). Now sum over $p_j$ with (A.6). A derivative of order $l\ge1$ in $y$ and any order in $b$ is bounded by
$C\prod_i\|\dot b_i\|_{C^4}\big(\sum_j\prod_{i\le l}\|\hat{\dot y}_{i,p_j}\|^2\big)^{1/2}\le C\prod_i\|\dot b_i\|_{C^4}\prod_{i\le l}\|\dot y_i\|$, because $\ell^2\subset\ell^\infty$; a derivative in $b$ alone is bounded by $C\prod\|\dot b_i\|_{C^4}\|y\|$, because (A.11) vanishes at $\hat y=0$. So $F$ is smooth with bounded derivatives.
$D_yF(b_*,0)\dot y=\psi^{-2}P_0\psi^2\Phi_\varphi T_0\dot y=L_0\dot y$. For $F_b$ replace $T_0$ by $\Phi_\varphi P_b^*$; its coefficients contain $\mathrm{Ric}(g)$ and $\nabla K$ and are controlled in $C^4$ by $b\in C^6$. $\square$

*Proof of Proposition 4.2, items 1–3.* $\pi$ is bounded on $\mathcal X$, because $1-\pi$ has the finite-dimensional range $\mathcal K_0\subset C^\infty(\overline\Omega)$. Consider
$$\mathsf G(b,y)=\pi\big[\psi^{-2}\Psi(b)+F(b,y)\big]=\pi\,\psi^{-2}\Psi(b+\psi^2\Phi_\varphi T_0y)\in\mathcal Z,\qquad y\in\mathcal Y .$$
Since $\mathrm{supp}\,\Psi(b)\subset\mathcal C$, $\|\psi^{-2}\Psi(b)\|_{\mathcal X}\le C\|\Psi(b)\|_{C^3\times C^2(\mathcal C)}\le C\|b-b_*\|_{C^4}$. By Lemma A.4, $\|D_y\mathsf G(b,y)-L_0\|\le\frac12\|L_0^{-1}\|^{-1}$ on $\mathcal Y$ if $\delta$ and $\|y\|\le R$ are small (after making $R$ smaller). So for $\delta$ small, $y\mapsto y-L_0^{-1}\mathsf G(b,y)$ is a contraction
with constant $\frac12$ of the ball $\{\|y\|\le R\}\subset\mathcal Y$. It has a unique fixed point $y(b)$, that is $\mathsf G(b,y(b))=0$, and
$$\|y(b)\|\le2\|L_0^{-1}\|\,\|\pi\psi^{-2}\Psi(b)\|_{\mathcal X}\le C\|\Psi(b)\|_{C^3(\mathcal C)},\qquad\|y(b)-y(b')\|\le2\|L_0^{-1}\|\,\|\mathsf G(b,y(b'))-\mathsf G(b',y(b'))\|\le C\|b-b'\|_{C^4}.$$
Put $w(b)=\psi^2\Phi_\varphi T_0y(b)$. $\mathsf G=0$ says $\psi^{-2}\Psi(b+w)\in\mathcal K_0$, which is (4.1) with $\hat g=g_*$. Finally, for every $y$ and $w=\psi^2\Phi_\varphi T_0y$,
$$|\partial^\alpha w|\le C\,\psi\,\varphi^{-|\alpha|-1/2}\,\|y\|_{H^5_{\varphi,\psi}\times H^6_{\varphi,\psi}},\qquad|\alpha|\le2,\tag{A.12}$$
because $\|T_p\hat y\|_{C^2}\le C\|T_p\hat y\|_{H^4}\le C\|y\|$ and $w_2\circ\kappa_p$, $\lambda\varphi(p)w_1\circ\kappa_p$ are $\mu_p\omega_pT_p\hat y$. The factor $\psi\varphi^{-5/2}$ is bounded on $\Omega$. This gives items 1–3, item 3 even with a Lipschitz bound in $C^4$. $\square$

### A.5 Smoothness up to and across the boundary

Let $b$ be smooth, $y=y(b)$, and $\psi^{-2}\Psi(b+w)=\mathsf k:=(g_*(Y',\cdot),N')$ with $(Y',N')\in\mathcal K_0$. In each chart put $u=\omega_pT_p\hat y$ and $\mathcal N_p(u)=\mu_p^{-1}\big[\Psi(\hat b+\mu_pu)-\Psi(\hat b)\big]$. By (A.11),
$$\mathcal N_p(u)=\hat f_p:=\frac{\lambda^2(\psi\circ\kappa_p)^2}{\psi(p)^2}\;\psi(p)\varphi(p)^{3/2}\big(\mathsf k-\psi^{-2}\Psi(b)\big)\circ\kappa_p .\tag{A.13}$$
$\hat f_p$ is bounded in every $C^m(B_1)$, uniformly in $p$: $\mathsf k$ lies in a bounded subset of a two-dimensional space of fields smooth on $\overline\Omega$ (by the bound for $y(b)$ and Lemma A.4, since $\mathsf k=(1-\pi)[\psi^{-2}\Psi(b)+F(b,y(b))]$), and $\Psi(b)$ is supported in $\mathcal C$, where $\psi^{-2}$ is bounded.

*Structure of $\mathcal N_p$.* By the form of $\Psi$ in the proof of Lemma A.4, $\mathcal N_p(u)$ is a sum of terms $c\,\partial u$, $c$ in the $J$ row and $c\,\partial^2u$, $c\,\partial u\,\partial u$, $c\,\partial u$, $c$ in the $\rho$ row. Each $c$ is a smooth function of $(\zeta,u)$ whose derivatives of every order are bounded for $|u|\le u_0$ with a small $u_0>0$, uniformly in $p$ (because $\mu_p\le1$, the metric part $g\circ\kappa_p+\mu_pu_2$ stays uniformly positive definite, and $\hat b$ is bounded in every $C^m$). Here $|u|\le CR\le u_0$ if $R$ is small. So the derivative $\mathcal N_p'(u)\dot u$ is a sum of terms
$$c_q\,\partial^i\dot u,\qquad q+i=1\ \text{ in the row }J,\qquad q+i=2\ \text{ in the row }\rho,\qquad q,i\ge0,\tag{A.13a}$$
where $c_q$ stands for smooth functions of $\zeta,u,\ldots,\partial^qu$.

*Energy inequality.* Let $\mathcal L_{p,u}V=\lambda^{-2}(\sqrt{g_*}\circ\kappa_p)\,\mathcal N_p'(u)[\omega_pT_pV]$. For $b=b_*$, $u=0$ this is $\mathcal L_p$, by (A.11) and $D_yF(b_*,0)=L_0$. In general $\|u\|_{C^2}\le C\|u\|_{H^4}\le CR$ and $\|\hat b-\hat b_*\|_{C^4}\le C\delta$, so each $c_q$ is within $O(\delta+R)$ of its value at $(b_*,0)$ in the norm of $C^{2-q}$. A term (A.13a) with $q+i=\sigma$ and $c_q\in C^{2-q}$ is bounded from $L^2$ to $H^{-\sigma}$, with norm at most $C\|c_q\|_{C^{2-q}}$. Hence $\mathcal L_{p,u}-\mathcal L_p$ has norm $O(\delta+R)$ from $H^1_0\times H^2_0$ to $H^{-1}\times H^{-2}$, and $[\theta,\mathcal L_{p,u}]$ is bounded from $L^2\times H^1$ to $H^{-1}\times H^{-2}$. So if $\delta$ and $R$ are small, (A.10) holds with $\mathcal L_{p,u}$ in place of $\mathcal L_p$. This condition involves only the norms $C^4$ and $H^5\times H^6$. It is imposed once.

*Bootstrap.* Let $m\ge4$ and suppose that on some ball $\hat y$ is bounded in $H^{m+1}\times H^{m+2}$, uniformly in $p$. For $m=4$ this is (A.6). Then $u$ is bounded in $H^m$, and $c_q$ is bounded in $H^{m-q}$, since $m-q\ge2$. Differentiate (A.13): $v=\partial_{\zeta_l}\hat y\in H^m\times H^{m+1}$ satisfies $\mathcal L_{p,u}v=f$ with
$$f=\lambda^{-2}(\sqrt{g_*}\circ\kappa_p)\Big(\partial_l\hat f_p-(\partial_l\mathcal N_p)(u)-\mathcal N_p'(u)\big[(\partial_l(\omega_pT_p))\hat y\big]\Big),$$
where $\partial_l\mathcal N_p$ and $\partial_l(\omega_pT_p)$ mean that the explicit dependence of the coefficients on $\zeta$ is differentiated. $f$ is bounded in $H^{m-1}\times H^{m-2}$. For $|\gamma|=m-1$ put $V_h=D_h\partial^\gamma v$. On a smaller ball $V_h$ is in $H^1\times H^2$ for each $h$, it is bounded in $L^2\times H^1$ uniformly in $h$, and $\mathcal L_{p,u}V_h=D_h\partial^\gamma f-[D_h\partial^\gamma,\mathcal L_{p,u}]v$. The first term is bounded in $H^{-1}\times H^{-2}$. So is the commutator. Its part with $[D_h\partial^\gamma,\omega_pT_p]v$, which is bounded in $L^2$, is estimated as in the previous paragraph. The rest consists of products
$$\partial^{\alpha}c_q\;\partial^{\beta}\partial^i\dot u,\qquad\dot u=\omega_pT_pv\in H^{m-1},\qquad|\alpha|+|\beta|=m,\ |\alpha|\ge1$$
(one of the $m$ derivatives being a difference quotient; the smooth factor $\lambda^{-2}\sqrt{g_*}\circ\kappa_p$ is absorbed in the $c_q$). With $\sigma=q+i$ the factors are bounded in $H^s$ and $H^t$, where $s=m-q-|\alpha|\ge-\sigma$, $t=|\alpha|-1-i\ge-\sigma$ and $s+t=m-1-\sigma\ge3-\sigma$. (For $m=4$ the pairs $(s,t)$ that occur are $(-1,3),(0,2),(1,1),(2,0),(3,-1)$ for $\sigma=1$ and $(-2,3),(-1,2),(0,1),(1,0),(2,-1),(3,-2)$ for $\sigma=2$.) In dimension 3 this implies that the product is bounded in $H^{-\sigma}$ (see A.6). Now (A.10) for $\mathcal L_{p,u}$ bounds $\theta V_h$ in $H^1\times H^2$, uniformly in $h$ and $p$. So $v$ is bounded in $H^{m+1}\times H^{m+2}$, and $\hat y$ in $H^{m+2}\times H^{m+3}$, on a smaller ball.

By induction $\hat y$ is bounded in every $C^m(B_{1/2})$, uniformly in $p$. As for (A.12),
$$|\partial^\alpha w|\le C_\alpha\,\psi\,\varphi^{-|\alpha|-1/2}\quad\text{on }\Omega\text{, for every }\alpha .\tag{A.14}$$
The right side tends to $0$ at $\partial\Omega$ faster than every power of $x$. So $w$, extended by $0$, is $C^\infty$ across $\partial\Omega$. $C_\alpha$ depends on $\alpha$, $\mathcal C$ and a bound for $b$ in $C^{|\alpha|+6}$. This is item 4 and completes the proof of Proposition 4.2. For the solution of Section 6.4 the same argument applies with $\mathsf k=0$ and with the element $\varepsilon\,y(\tau)$, which is small in $H^5_{\varphi,\psi}\times H^6_{\varphi,\psi}$ for small $\varepsilon$, in place of $y(b)$. $\square$

*Remark (a caveat in the source).* Chruściel and Delay write that in their set-up a bootstrap "does not work, because the coefficients of the equations do not have enough regularity for the bootstrap" (pp. 14–15; the point there is that the solutions are less regular than the starting data). On p. 18, on the case "when all the objects at hand are smooth",
they repeat that it "does not appear to work for solutions in Sobolev spaces", and they pass to weighted Hölder spaces. They give no further reason; their statements are for general $n$ and $k$. The argument above does not meet this difficulty. $b$ is smooth, so the only coefficients of limited regularity are the $c_q$. These are functions of $\hat y$ itself and improve
together with $\hat y$, and the products close because $m\ge4$, that is $k=m-2\ge2$, in dimension 3. The conclusion can also be seen in the classical way (not used here): $H^5\times H^6\subset C^{3,1/2}\times C^{4,1/2}$ in dimension 3, so every derivative that occurs in (A.13) is Hölder
continuous, and then the interior theory for elliptic systems of Douglis–Nirenberg type gives smoothness in each chart. The source argues in this way from $C^{3,\alpha}\times C^{4,\alpha}$ on (CD Proposition 3.17, p. 18).

### A.6 Textbook facts used in this appendix

Rellich's theorem; the Riesz representation theorem; the interpolation $\|\nabla N\|_{L^2}\le\epsilon\|\nabla\nabla N\|_{L^2}+C_\epsilon\|N\|_{L^2}$; density of smooth compactly supported functions (cut-off and mollification); the spaces $H^{-1}$, $H^{-2}$ as duals of $H^1_0$, $H^2_0$, and multiplication by $C^i$ functions on $H^{-i}$; the characterization of $H^1$ by difference quotients; difference quotients map $H^s$ to $H^{s-1}$ for every integer $s$, with a bound independent of the step $h$, they satisfy a Leibniz rule, and their commutators (and those of derivatives) with multiplication by a smooth function are of one order less, uniformly in $h$; a covering of Vitali type with bounded overlap (the argument is indicated in A.3); smoothness of a map between $\ell^2$-sums that follows from uniform bounds on the summands (Lemma A.4); a function on $\Omega$ all of whose derivatives are $O(x^N)$ for every $N$ extends by zero to a smooth function; Sobolev embedding in dimension 3, and its consequences that $H^m(B)$ is an algebra for $m\ge2$ and that composition with a smooth function maps bounded sets of $H^m(B)$, $m\ge2$, to bounded sets and is a smooth map; the contraction principle.

*The multiplication rule used in A.5.* In dimension 3, on a ball, let $\sigma\in\{1,2\}$ and let $s,t\ge-\sigma$ be integers with $s+t\ge3-\sigma$. Then $H^s\cdot H^t\subset H^{-\sigma}$, with a bound. *Proof.* Pair with $\chi\in H^\sigma_0$. If $s,t\ge0$: for $\sigma=2$, $\chi$ is bounded and the other two factors are in $L^2$; for $\sigma=1$, either $s=t=1$ and all three factors are in $L^6$, or one of $s,t$ is at least $2$, that factor is bounded, and the other two are in $L^2$. If one of them is negative, say $t<0$, then $(\sigma,t,s)$ is $(1,-1,\ge3)$, $(2,-1,\ge2)$ or $(2,-2,\ge3)$, and $H^s\cdot H^\sigma_0\subset H^{-t}_0$ in each case. $\square$

General elliptic regularity theory for systems (Douglis–Nirenberg, Morrey), on which the source relies, is not used in this appendix.

## Appendix B. KIDs of vacuum data extend to Killing fields

This is a known fact (Beig–Chruściel, arXiv:gr-qc/9604040, Section 2, "Case 2", where it is quoted from earlier work: "it is known (see [5] and references therein; cf. also [6]), that the KID extends to a Killing vector"). Here is a proof.

**Lemma B.1.** Let $(\mathcal V,\mathbf g)$ be a smooth vacuum spacetime, $U\subset\mathcal V$ a spacelike hypersurface with induced data $(g,K)$, and $(N,Y)$ a KID on $U$. Then there are a neighbourhood $\mathcal U$ of $U$ and a Killing field $\xi$ on $\mathcal U$ with $\xi=Nn+Y$ on $U$. $\xi$ is unique.

*Proof.* *Reduction to acausal $U$.* (Theorem A does not need this step. The slice $t_{\mathrm{BL}}=0$ and the graph $t=\eta f$ of Section 8 are level sets of $t_{\mathrm{BL}}$ and $t_{\mathrm{BL}}-\eta f$. These are time functions on $\{r>r_+\}$, the second for small $\eta$, because $\mathbf g^{-1}(dt-\eta\,df,dt-\eta\,df)=-N^{-2}+O(\eta)$, uniformly, since nothing depends on $t$ and $f$ is supported in a compact range of $r$. Level sets of a time function are acausal.) Take a locally finite cover of $U$ by open pieces $U_i$, each acausal in a small spacetime neighbourhood, and open sets $U_i'\Subset U_i$ that still cover $U$. If the lemma holds for each $U_i$, restrict the
extensions to the tubes over $U_i'$ that consist of short pieces of the normal geodesics of $U$, with lengths bounded by one small positive continuous function on $U$. Two such tubes meet in the tube over $U_i'\cap U_j'$, and every component of it meets $U$. So the extensions agree there by the uniqueness part.
From now on let $U$ be acausal, and let $\mathcal U$ be the interior of the domain of dependence of $U$ in $\mathcal V$, an open globally hyperbolic neighbourhood of $U$. Let $\xi$ solve $\Box\xi_\nu=0$ on $\mathcal U$ with $\xi=Nn+Y$ on $U$ and with $\nabla_n\xi$ on $U$ chosen so that $h:=\mathcal L_\xi\mathbf g$ satisfies $h(n,\cdot)=0$ on $U$. This choice is possible and unique, because
$h(n,n)=2\mathbf g(\nabla_n\xi,n)$ and $h(n,e)=\mathbf g(\nabla_n\xi,e)+\mathbf g(\nabla_e\xi,n)$ for $e\in TU$.

*Equations for $h$.* With $\mathrm{Ric}(\mathbf g)=0$ one has $\nabla^\mu h_{\mu\nu}-\frac12\nabla_\nu\,\mathrm{tr}\,h=\Box\xi_\nu=0$. The linearized Ricci tensor in the direction $h=\mathcal L_\xi\mathbf g$ vanishes, being $\mathcal L_\xi\mathrm{Ric}$. With the first identity it reduces to
$$\Box h_{\mu\nu}+2R_{\mu\alpha\nu\beta}h^{\alpha\beta}=0 .$$

*Initial data.* On tangential vectors, $h_{ij}=(\mathcal L_Yg)_{ij}+2NK_{ij}=-\mathcal D_{ij}=0$. So $h=0$ on $U$, and all tangential derivatives of $h$ vanish on $U$. *Tangential part of $\nabla_nh$:* let $\phi_\sigma$ be the local flow of $\xi$. The second fundamental form of $U$ in the metric $\phi_\sigma^*\mathbf g$ has $\sigma$-derivative
$\frac12(\nabla_nh)_{ij}$ at $\sigma=0$, since $h|_U=0$. It is also the second fundamental form of $\phi_\sigma(U)$ in $\mathbf g$, pulled back by $\phi_\sigma$, so its derivative is the right-hand side of the evolution equation of $K_{ij}$ with lapse $N$ and shift $Y$; call it $\mathcal E_{ij}$. By $\mathcal D=0$ the metric is stationary to first order, so
the evolution of $P^{ij}=\sqrt g(K^{ij}-\mathrm{tr}\,Kg^{ij})$ gives $\mathcal A^{ij}=\sqrt g(\mathcal E^{ij}-\mathrm{tr}\,\mathcal E\,g^{ij})$. Since $\mathcal A=0$, also $\mathcal E=0$. *Remaining components:* on $U$ the first identity reads, for $\nu=e$ tangential, $-(\nabla_nh)(n,e)=0$, and for $\nu=n$,
$-(\nabla_nh)(n,n)-\frac12\big(-(\nabla_nh)(n,n)+g^{ij}(\nabla_nh)_{ij}\big)=0$, so $(\nabla_nh)(n,n)=0$.

So $h$ solves a linear homogeneous wave equation with zero Cauchy data on $U$, and $h=0$ on $\mathcal U$. Uniqueness: a Killing field is determined by $\xi$ and $\nabla\xi$ on $U$, and both are determined by $(N,Y)$ as above. $\square$

## 11. Verification

`bash verify/run.sh` runs all checks (eleven processes in parallel, well under a minute) and writes `verify/check_output.txt`. Each script prints `True` or `False` behind every statement that it tests; `run.sh` returns an error if a script crashes or prints `False`.

| Check | Script | What it tests | Arithmetic | Result |
|---|---|---|---|---|
| 1 | `check_kerr.py` | the slice (2.4)–(2.6) is vacuum | 60 digits, random points | residual $<10^{-58}$ |
| 2 | `check_kerr.py` | (2.7)–(2.9) for a random background, random $(N,Y)$ and random variations; $N\mathcal H'+2Y^j\mathcal M'_j=\partial_iB^i$ for $k_1$, $k_2$ on the Kerr slice | 60 digits | $<10^{-58}$ |
| 3 | `check_kerr.py` | formula (7.1) for $H(S_r)$ | 60 digits | $<10^{-60}$ |
| 4 | `check_wave_symbolic.py` | R1 (5.3) and R2 (5.4), (5.5) for a general background (2.4) | computer algebra | differences $0$ |
| 5 | `check_wave_numeric.py` | Lemma 5.2 and (1) for finite $n$; three runs on two tubes (A, B: $2.2\le r\le3.8$, $s=\pm1$; C: $1.85\le r\le1.95$, in the ergoregion) | floating point; illustration only | charges within $0.4\%$ of (1) at the largest $n$ of each run ($128$, $128$, $512$) |
| 6 | `check_numbers.py` | ring values, $\kappa_1+\kappa_2<-1/11$, numbers of the Corollary | exact rationals | as stated |
| 7 | `check_flux.py` | Lemma 6.1: $\mathfrak F_1=-16\pi$, $\mathfrak F_2=0$ at four radii; $\mathsf j=-ma$ (called `p` in the output) | 30 digits | 18 digits |
| 8 | `check_kid.py` | (2.12) and the dimension bound $\le2$ for Killing fields at one point | exact rationals | dimensions 10, 4, 2 |
| 9 | `check_future_cut.py` | $\mathsf h$ in Section 10, from the stability operator of $S$ and, independently, from $\theta_-$ of a cut of the horizon computed with the 4-metric in ingoing Kerr coordinates; $\theta_-<0$ | 40 digits | 12 and 15 digits |
| 10 | `check_appendix.py` | the pointwise identities (A.2), (A.3); the scaling identity and (A.11); the adjoint formula (A.1) | 60 digits, random fields | $<10^{-45}$ |
| 11 | `check_weyl.py` | the Kerr metric of Section 2.2 in the coordinates $(t,r,z,\phi)$: its two forms agree; $\mathrm{Ric}=0$; the two quadratic curvature invariants are $\mathrm{Re}\,W_1$ and $\pm\mathrm{Im}\,W_1$, (2.12) | computer algebra over $\mathbb Q(m,a,r,z)$ | identities hold |

*Numerical evidence for Lemma A.2 (not part of the proof).* An AI reviewer wrote a Galerkin code for the smallest eigenvalues of $L_0$ on $\Omega$ with the weights (3.1); I compared it with (CD 2.4) and ran it again on finer meshes. The trial functions vanish for $x<x_{\min}$. For azimuthal number $0$ the two
smallest eigenvalues tend to $0$ when $x_{\min}$ decreases and the mesh is refined: from $1.9\cdot10^{-10}$ and $6.1\cdot10^{-10}$ at $x_{\min}=0.09$ to $1.2\cdot10^{-14}$ and $1.8\cdot10^{-11}$ at $x_{\min}=0.06$ on the finest mesh. The third stays near $5.9\cdot10^{-8}$ ($5.95\cdot10^{-8}$ and $5.85\cdot10^{-8}$). For azimuthal numbers $1,2,3$ the smallest ones
are $4.1\cdot10^{-9}$, $5.5\cdot10^{-7}$, $2.5\cdot10^{-6}$. A second AI reviewer recomputed the case $x_{\min}=0.06$ with an independent code: two values below $2\cdot10^{-13}$, then $5.846\cdot10^{-8}$; $4.059\cdot10^{-9}$ and $5.488\cdot10^{-7}$ for azimuthal numbers $1$ and $2$ (`reviews/round2_D_solver.md` in the package that contains this document). This agrees with $\mathcal K_0=\mathrm{span}\{e_1,e_2\}$. Galerkin values are upper bounds, so this supports the lemma but does not prove it. Code and
outputs: `verify/evidence_eigenvalues/`.

*Formula (1) in the two tubes of Section 5.7 (illustration, not part of the proof).* Check 5 uses thicker tubes and moderate $n$. An AI reviewer wrote an independent floating-point code for the exact wave $V_n$ of (5.12); I ran it again at the circles $r_1$, $r_2$ with half-width $10^{-3}$. (In this code the profile $b$ is only nine times differentiable, and because the tubes are thin the wave is resolved only for large $n$.) The charges $q(V_n)$ converge to (1): the largest relative deviation
is $2.7\cdot10^{-4}$ for tube 1 at $n=64000$ and $5.8\cdot10^{-5}$ for tube 2 at $n=6.4\cdot10^6$. The quotients (first entry)/(modulus of the second entry) are $-0.1468$ and $0.0471$, as in the table of Section 5.7. For the single value $n=1.6\cdot10^6$ in both tubes, the normalized charges (5.18) are $(-0.14680,1)$ and $(0.04714,-1)$, so $\hat\kappa_1+\hat\kappa_2\approx-0.0997$ and $c\approx10.03$. Code and outputs: `verify/evidence_waves/`.

*The projected solver in a model (illustration, not part of the proof).* An AI reviewer ran the solver of Appendix A from beginning to end, with an independent code, in a spherically symmetric model: data near the Painlevé–Gullstrand slice of Schwarzschild on the shell $3<r<6$, where $K\ne0$ and there is one KID. I ran it again. For base data that interpolate between the
masses $1$ and $1-\varepsilon$, $\varepsilon=10^{-3}$, the successive corrections of the iteration in A.4 have norms $3\cdot10^{-2}$, $5\cdot10^{-6}$, $10^{-9}$, $2\cdot10^{-13}$; (4.1) holds pointwise up to a numerical error, which at the printed points with $x>0.28$ is between $3\cdot10^{-3}$ and $0.16$ in the coarse run and between $10^{-5}$ and $5\cdot10^{-3}$ in the run with a finer mesh and a smaller $x_{\min}$ (near $x_{\min}$ it is not resolved); and the remaining charge is $-4\varepsilon(1+8\cdot10^{-5})$, the analogue of Lemma 6.1. Code and outputs: `verify/evidence_solver/`.

*The projected solver on the Kerr shell itself (numerical evidence for Proposition 4.2, not part of the proof).* I ran the solver of Appendix A on $\Omega$ for axisymmetric base data: those of Section 3 without the waves. Here $K_*\ne0$, both KIDs are present, and the fields depend on $r$ and $z$. The matrix of $L_0$ comes from the AI reviewer's code
for Lemma A.2. $\Psi$, $P_0^*$, the correction and the charges are computed by a second code, written by me; its routines for the Christoffel symbols and the Ricci tensor follow the reviewer's, so in this respect the two are not independent.

* *Solver.* For $\varepsilon=10^{-4}$ the successive corrections have norms $4\cdot10^{-1}$, $9\cdot10^{-6}$, $3\cdot10^{-11}$. (4.1) holds at all quadrature points with relative error at most $2.1\cdot10^{-4}$ for $1.95<r<21.4$ ($7.8\cdot10^{-5}$ on a finer mesh) and $1.7\cdot10^{-3}$ for $21.4<r<21.8$. Near the ends of the trial functions, at $x_{\min}=0.04$, it is not resolved.
* *Charges.* For the same $\varepsilon$, $\mathcal P(\Phi(U))/\varepsilon=(-0.9999965,\,0.0000000)$, and $(-0.9999966,\,0.6000000)$ if $a$ is kept fixed, so that the angular momentum of the end changes. Lemma 6.1 and its analogue say $(-1,0)$ and $(-1,\partial_\varepsilon\mathsf j)=(-1,\frac35)$ up to $O(\varepsilon)$. This tests Lemmas 2.1 and 6.1 and the normalization, not the solver: without any correction the first number is already $-0.9999911$.
* *Last step.* An axisymmetric perturbation of size $s=0.002$ is added in $5.5<r<9.5$, and the mass of the outer Kerr end is adjusted so that both charges vanish. The largest value of $|\Psi|$ on $\Omega$ is $2.8\cdot10^{-4}$ for the base data, $3.6\cdot10^{-8}$ after the solver (for $1.95<r<21.8$; this is the right side of (4.1)), and $1.5\cdot10^{-9}$ after the mass is adjusted ($6.9\cdot10^{-10}$ on a finer mesh). Two other programs, one of mine and one of another AI reviewer (Section 4 of the report `reviews/round5_H_evidence.md` in the package that contains this document), confirm the first and the third of these values from $g$ and $K$ at the nodes alone, with their own formulas for the constraints; both maxima lie in $5<r<10$. For $1.95<r<5$ and $10<r<21.8$ the reviewer's program finds at most $1.0\cdot10^{-9}$ and mine at most $2\cdot10^{-8}$, the size of their rounding errors. Closer to the ends of $\Omega$ the third value is not confirmed: mine does not compute $\Psi$ there, and the rounding errors of the other one reach $7\cdot10^{-7}$. The value on the finer mesh was confirmed by my program only (rounding errors up to $3\cdot10^{-8}$). The mass is $1+5.48\,s^2$. It goes up, the sign one expects for an axisymmetric perturbation (this is not proved here); Theorem A lowers the mass with waves that are not axisymmetric.
* *Components of $y$.* In the first two items the data are invariant under $(t,\phi)\mapsto(-t,-\phi)$, so only $N$ and $Y^\phi$ occur. In the last step all four components occur; there (4.1) holds, before the mass is adjusted, with relative error at most $6.2\cdot10^{-2}$ (median at most $4.3\cdot10^{-3}$) for $1.95<r<21.4$, and $2.9\cdot10^{-2}$ ($1.3\cdot10^{-4}$) on a finer mesh. A separate test shows that $P_0^*$ is the adjoint of the linearized constraint map also on backgrounds in which all components of $g$ and $K$ are perturbed (relative difference at most $3\cdot10^{-14}$), and that the matrix of $L_0$ gives the same $\|T_0y\|^2$ as my code.

Not tested: the waves and other non-axisymmetric data; sources outside $5<r<10$, in particular near tube 1 ($r_1=1.8036$; the trial functions vanish for $r<1.845$) and near tube 2 ($r_2=20.208$); items 2 and 4 of Proposition 4.2. In the runs above $x(r)$ is analytic and equals the distance to the boundary only to first order, and $\chi$ has only five continuous derivatives. With an analytic $x(r)$ close to the one of Section 3 the iteration contracts as well (first factor $1.9\cdot10^{-5}$, against $2.2\cdot10^{-5}$), but the mesh must be much finer: on a mesh that is five times finer than the first one, (4.1) holds with relative error at most $1.4\cdot10^{-3}$ for $1.95<r<21.4$ (median at most $5.7\cdot10^{-5}$). With a $C^\infty$ function that has the properties of Section 3 exactly, the first contraction factor and the error of the first charge get smaller with every refinement of the mesh (on the finest mesh, twelve times finer than the first one, the factor is $1.8\cdot10^{-5}$ and the charge $-0.9999957\,\varepsilon$), but (4.1) is resolved only away from the zones in which $x(r)$ bends (relative error at most $1.2\cdot10^{-4}$ for $5<r<10$), not inside them. Code and outputs: `verify/evidence_kerr_solver/`.

### What the proof rests on

*Textbook facts*, used without proof, by section:
* 2.2: the maximal Kerr extension, its two-ended slice $t_{\mathrm{BL}}=0$ and its bifurcation sphere.
* 2.2, 8, 10: the Gauss and Codazzi equations (a spacelike hypersurface of a vacuum spacetime has vacuum data).
* 2.3: the first variation of $\sqrt g\,R$; the vacuum evolution equations for arbitrary lapse and shift, in Hamiltonian form.
* 2.4: the flow of a Killing field preserves curvature invariants; a connected 3-manifold remains connected when curves are removed.
* 5.1: the Gauss equation for a foliation with lapse. (Its consequence (5.3) is also an exact computer-algebra identity, check 4.)
* 6: Taylor's formula and the implicit function theorem in Banach spaces (6.4); Brouwer's theorem, and for its second formulation the homotopy invariance of the degree (6.3); the interpolation inequality between $C^2$, $C^k$ and $C^{2k-2}$ (item 5 in 6.3); the flux integrals that define $E$ and $P$ of an asymptotically flat end (6.3).
* 7: comparison of the mean curvatures of two surfaces that touch from one side; for sets of finite perimeter, the Gauss–Green formula, the coarea formula, and cutting by almost every level set.
* 8 and Appendix B: a Killing field on a connected manifold is determined by its value and first derivative at one point.
* 10 only: the event horizon of Kerr is a Killing horizon and has zero expansion; the isometry $(t,\phi)\mapsto(-t,-\phi)$ extends smoothly across $S$; the first variation of the mean curvature is linear in the speed.
* Appendix A: the facts listed in A.6.
* Appendix B: existence, uniqueness and smoothness for linear wave equations with smooth coefficients and data on globally hyperbolic neighbourhoods, and the fact that the interior of the domain of dependence of an acausal hypersurface is such a neighbourhood; level sets of a time function are acausal; only for hypersurfaces that are not known to be acausal, which do not occur in Theorem A: every point of a spacelike hypersurface has a spacetime neighbourhood in which a piece of the hypersurface is acausal, and the normal exponential map is injective on a tube whose radius is a positive continuous function on the hypersurface; the identity $\nabla^\mu h_{\mu\nu}-\frac12\nabla_\nu\,\mathrm{tr}\,h=\Box\xi_\nu+R_{\nu\mu}\xi^\mu$
  for $h=\mathcal L_\xi\mathbf g$; the linearized Ricci tensor; the first variation of the second fundamental form of a hypersurface under a change of the ambient metric that vanishes on the hypersurface.

*Exact computation:* the ring values (check 6, rational numbers); $\mathrm{Ric}=0$ and the curvature invariants (2.12) for the Kerr metric (check 11, computer algebra).

*Not needed:* the quoted theorem of Chruściel and Delay (it is used only in the first of the two proofs of Proposition 4.2), regularity theory for elliptic systems, and floating-point computation. Check 5 is a numerical illustration. The high-precision checks (30 to 60 digits) confirm identities that are derived in the text.

With these inputs, everything in Sections 1–10 and Appendices A and B is proved. Nothing is conjectural. $\varepsilon_0$ and $n$ are not quantified.

## 12. Relation to the earlier package and to the literature

*To the earlier package of this project (submitted as Physics Commons issue #8757).* The theorem is the same. New here: (i) the gluing theorem is opened, quoted and its hypotheses are checked at the Kerr annulus (Section 4.2); the earlier package used the cokernel clause of Corvino–Schoen, Theorem 2, whose proof is written out near Minkowski data, with a remark on the changes for the general case; (ii) uniqueness and continuity in the base data are proved (Section 4.4), and the whole
projected solver is proved directly in this setting (Appendix A), including what is needed in place of the points that Chruściel and Delay leave to the reader; one step in the printed proof of their linear theorem, stated there for all test fields, is corrected for base data other than the reference data (Section 4.4); (iii) a second proof of the final step by the implicit function theorem, which needs neither a degree nor continuity in the base data (Section 6.4); (iv) proofs of the KID lemma including the extension step (Lemma 2.2, Appendix B), of Lemma 6.1 and of R1–R6 in one text; (v) the short
Corollary 10.1 on strictly future cuts. Corvino–Schoen is no longer used.

*Sources opened for this document.*
* P. T. Chruściel, E. Delay, arXiv:gr-qc/0301073v2, <https://arxiv.org/abs/gr-qc/0301073>. The quoted theorem. The arXiv page (opened 2026-12-27) gives v2 as the latest version, the journal reference Mem. Soc. Math. France 94 (2003) 1–103, and no erratum. The page numbers used here are those of v2; the printed version was not opened.
* J. Corvino, R. M. Schoen, arXiv:gr-qc/0301071v1, <https://arxiv.org/abs/gr-qc/0301071>. The method of correcting the constraints up to a finite-dimensional cokernel and removing the cokernel by a degree argument; not used as an input here.
* R. Beig, P. T. Chruściel, arXiv:gr-qc/9604040, <https://arxiv.org/abs/gr-qc/9604040>. KIDs; Section 2, equations (2.6), (2.13) and Case 2.
* M. Abdelqader, K. Lake, arXiv:1412.8757, <https://arxiv.org/abs/1412.8757>. The Weyl invariant (2.12), their (A.2); verified again by check 11.

*Related work* (full texts of the first four opened in the earlier run; in this run the sources of the first two and the abstracts of all five). A longer comparison is in the earlier package, Section I.9 of its `proof.md`.
* S. R. Green, S. Hollands, A. Ishibashi, R. M. Wald, arXiv:1512.02644, <https://arxiv.org/abs/1512.02644>. They construct perturbations with compactly supported initial data and negative canonical energy where the horizon Killing field is spacelike: a WKB approximation,
  corrected by the Corvino–Schoen technique. Their theorem is about asymptotically anti-de Sitter black holes. In the introduction they add that "by the same construction, we could obtain another perturbation" with negative energy for the stationary Killing field $T^a$, "whenever $T^a$ is spacelike".
  So a vacuum wave of negative energy in the ergoregion, as the inner wave of Section 5, is anticipated there. Section 5 differs in two points: the correction is an algebraic right inverse (Lemma 5.2), and both charges, energy and angular momentum, are computed.
* S. Hirsch, L.-H. Huang, arXiv:2510.10306, <https://arxiv.org/abs/2510.10306>. Theorem 7 and the paragraph after it: because of the ergoregion, data in a Kerr spacetime with $J\ne0$ whose boundary lies on the event horizon do not minimize the ADM mass among nearby data that satisfy the dominant energy condition (matter is allowed) and have the same Bartnik boundary data.
* S. Czimek, I. Rodnianski, arXiv:2210.09663, <https://arxiv.org/abs/2210.09663>. High-frequency perturbations and the nonlinearity of the constraints remove the obstructions to gluing in the asymptotically flat region. For example, asymptotically flat data can be glued to
  Schwarzschild data of every sufficiently large mass (abstract). Theorem A goes in the other direction: the mass of the end is lowered, and this uses a wave in the ergoregion.
* D. Xu, arXiv:2512.06918v4, <https://arxiv.org/abs/2512.06918>. The inequality for *axisymmetric* vacuum data. Theorem A does not contradict it: the two waves are not axisymmetric, and by item 4 the data can be chosen without any continuous symmetry.
* L.-H. Huang, R. Schoen, M.-T. Wang, arXiv:1008.4996, <https://arxiv.org/abs/1008.4996>. Asymptotically flat vacuum data can be perturbed to vacuum data with the same energy and linear momentum and any prescribed angular momentum
  and center of mass. So without symmetry the angular momentum of the end is not tied to the interior. Theorem A is a different statement: it keeps the angular momentum of the end equal to that of the horizon and lowers the mass.

## 13. Limitations

* $\varepsilon_0$ is not quantified, and $m$ is only slightly smaller than $1$. The proof as written would give an extremely small $\varepsilon_0$: at the inner edge of $\mathcal C$, $x=5\cdot10^{-4}$, so the weight $\psi^{-2}=e^{2/x}$ reaches $e^{4000}$ there.
* Only $M=1$, $a=3/5$ is treated.
* The Corollary excludes every $J$ that is determined by the fields or jets at $S$ and has the Kerr–Newman value on Kerr–Newman horizons. It does not exclude a $J$ that also depends on the exterior (Section 9, *Scope*).
* Only the negative half of the second question of the problem is addressed (Section 9). No sufficient condition is claimed.
* The proof was written and checked by AI agents (reviews in the folder `reviews/` of the package). No human has checked it.

