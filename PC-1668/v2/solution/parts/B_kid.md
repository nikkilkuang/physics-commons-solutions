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

