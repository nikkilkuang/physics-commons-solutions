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

