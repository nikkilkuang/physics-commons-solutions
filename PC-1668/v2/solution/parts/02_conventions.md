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

