## 8. Data without continuous symmetry

Let $\mathsf U$ be the data of Section 6 for a given $\varepsilon<\varepsilon_0$. On $\{r\ge r_b\}$ they are the slice $t=0$ of the Kerr spacetime with parameters $(m_\varepsilon,a_\varepsilon)$. Let $\kappa\in C_c^\infty((r_b+1,r_b+2))$, $\kappa\ge0$, $\kappa\not\equiv0$, and
$$f=\kappa(r)(1-z^2)\cos2\phi ,$$
a smooth function on the slice. For small $\eta>0$ the graph $t=\eta f$ is a spacelike hypersurface of this Kerr spacetime. It agrees with $t=0$ outside $r_b+1<r<r_b+2$. Replace the data on $\{r>r_b\}$ by the data induced on the graph. The new data are smooth and complete, and they are vacuum, because the graph lies in a vacuum spacetime. They are unchanged for
$r\le r_b+1$ and $r\ge r_b+2=24$, so items 1 and 2 hold as stated in item 4. They differ from the old ones only on the compact set $r_b+1\le r\le r_b+2$, and there both depend smoothly on $(\eta,\varepsilon)$, also at $\varepsilon=0$. So they are $O_k(\eta)$-close to the old ones in every $C^k$, uniformly in $\varepsilon\in(0,\varepsilon_0)$. For small $\eta$ (7.3) persists, and 7.2 and 7.3 apply word for word. Take such an $\eta=\eta(\varepsilon)>0$ with $\eta(\varepsilon)\to0$ as $\varepsilon\to0$; then item 5 holds as well.

**Lemma 8.1.** If $\mathcal L_Xg=0$ and $\mathcal L_XK=0$ for the new data, then $X=0$.

*Proof.* $(0,X)$ is a KID, since $\mathcal D=-\mathcal L_Xg$ in (2.7) and $\mathcal A=\mathcal L_XP$ in (2.8) for $N=0$, $Y=X$. By Lemma 2.2, applied to the connected open piece $\{r>r_b\}$ of the graph in the Kerr exterior $(m_\varepsilon,a_\varepsilon)$, there are constants with $X=c_1\partial_t+c_2\partial_\phi$ along the graph over $\{r>r_b\}$. On $\{r>r_b+2\}$ the hypersurface is $t=0$, and the normal component of
$c_1\partial_t+c_2\partial_\phi$ is $c_1N$. It vanishes, so $c_1=0$. $X$ is tangent to the graph, so $0=c_2\partial_\phi(t-\eta f)=-\eta c_2\partial_\phi f=2\eta c_2\kappa(1-z^2)\sin2\phi$ for all points, and $c_2=0$. So the Killing field $X$ of $g$ vanishes on an open set of the connected manifold $M_K$, hence everywhere. $\square$

This proves item 4. In particular the data have no axial symmetry.

