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

