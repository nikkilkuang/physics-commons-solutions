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

