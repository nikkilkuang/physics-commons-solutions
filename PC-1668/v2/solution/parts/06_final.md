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

