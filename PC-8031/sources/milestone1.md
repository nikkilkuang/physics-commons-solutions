> **Note added for this submission.** This is the run's literature note (milestone M1, written at 19:41 UTC on
> 2026-12-31, with one paragraph added at 19:52 UTC), unchanged. The downloaded papers, their extracted texts and TeX
> sources, the saved publisher pages and API responses and the sibling manuscript it mentions are not included. The
> paragraph "An exact failure" is the run's reading of Lemma 19 and Appendix B of the posing paper; it is context, not
> a step of the proof, and our reviewer did not check it line by line.

# M1. Source statements and the missing initialization

## Chen, Huang and Marwaha

These are transcriptions with mathematical typography normalized. The proceedings paper is *Local Algorithms and the Failure of Log-Depth Quantum Advantage on Sparse Random CSPs*. In the full arXiv paper the main result is Theorem 1.6 and state evolution is Theorem 4.3. The corresponding published results are Theorems 6 and 29. Equations (1.1), (1.3), (4.1) and (4.2) have the same numbers in both versions. [Proceedings PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol392-approx-random2026/LIPIcs.APPROX-RANDOM.2026.78/LIPIcs.APPROX-RANDOM.2026.78.pdf) · [Full paper](https://arxiv.org/pdf/2310.01563)

**Assumption 1, proceedings p. 78:4.** “For any polynomial $\xi$ with non-negative coefficients and where $\xi''(0)\ne0$, $\mathrm{ALG}_{\xi}$ is achieved by some $\mu_*\in\mathscr L_\xi$. That is, the minimizer of Equation (1.3) exists.” The full arXiv version, p. 5, reads “For any polynomial $\xi$ with non-negative coefficients, $\mathrm{ALG}_{\xi}$ is achieved by some $\mu_*\in\mathscr L_\xi$. That is, the minimizer of Equation (1.3) exists.” The inequality in the published qualification was checked visually against the typeset PDF. Published Remark 14 explains their perturbation when the quadratic coefficient vanishes.

In this zero-field statement (1.3) is $\mathrm{ALG}_\xi=\inf_{\mu\in\mathscr L_\xi}\mathsf P_\xi(\mu)$, where $\mathsf P_\xi(\mu)=\Phi^\mu(0,0)-\tfrac12\int_0^1 t\xi''(t)\mu(t)\,dt$. The Parisi PDE (1.1) has terminal data $|x|$. The space consists of nonnegative right-continuous functions with $\xi''\mu$ of bounded variation on each $[0,t]$, $t<1$, and integrable on $[0,1)$.

**Theorem 6, proceedings p. 78:4 (arXiv Theorem 1.6).** “Suppose Assumption 1 holds. Choose any predicate $f$ without linear-weight terms; i.e. $\|f^{=1}\|^2=0$. For all $\epsilon>0$ there is $\alpha_0>0$ such that the following is true: For all $\alpha\ge\alpha_0$, there exists a randomized algorithm $\mathcal A$ such that $\mathcal A$ is overlap-concentrated over $\mathrm{CSP}_f(\alpha)$, and with high probability over both instances $\mathcal I\sim\mathrm{CSP}_f(\alpha)$ and internal randomness of $\mathcal A$ as $n\to\infty$, $\mathcal A$ returns an assignment to $\mathcal I$ with satisfying fraction at least
$$
\mathbb E[f]+\frac{\mathrm{ALG}_\xi-\epsilon}{\sqrt\alpha},
$$
where $\xi(s)\mathrel{\mathop:}=\sum_{j=1}^r\|f^{=j}\|^2s^j$, and $\|f^{=j}\|^2$ is the Fourier weight of $f$ at degree $j$.” The displayed bound is unnumbered.

**Theorem 29, proceedings p. 78:15 (arXiv Theorem 4.3).** “Assume Property 2. Then for any pseudo-Lipschitz function $\psi:\mathbb R^\ell\to\mathbb R$, variable $i$, factor $a\in\partial i$, $1\le\ell\le L$, we have
$$
\mathbb E[\psi(u^1_{i\to a},\ldots,u^\ell_{i\to a})]=\mathbb E[\psi(U_1,\ldots,U_\ell)]+o_d(1),\tag{4.1}
$$
$$
\mathbb E[\psi(u^1_i,\ldots,u^\ell_i)]=\mathbb E[\psi(U_1,\ldots,U_\ell)]+o_d(1),\tag{4.2}
$$
where $U_s\sim\mathcal N(0,\nu_s)$ independently.” These are the node and directed messages of their algorithm on the locally index-regular hypertree, at fixed depth. Definition 28 (arXiv 4.2) uses $\nu_\ell=[\xi'(\ell\delta)-\xi'((\ell-1)\delta)]/r$. Property 2 requires $\mathbb E[(A_i^\ell)^2]=\mathbb E[(A_{i\to a}^\ell)^2]=\delta/\nu_{\ell+1}$. Their pseudo-Lipschitz bound is $C(1+\|x\|+\|y\|)\|x-y\|$.

**An exact failure.** Lemma 19 (arXiv Lemma 3.5) centers $u^1_{i\to a}=(d-1)^{-1/2}\sum_{b\ni i,b\ne a}D_{i;b}f_b(z^0_{\partial b\to b})$ conditional on $\mathcal G_i^0$. With signs fixed, the average over the independent mean-zero initializations gives $D_{i;b}f_b(0)=\epsilon_{b,j}\widehat f(\{j\})$ when $i$ occupies slot $j$. Their proof sets this to zero clause by clause. Its sum is now a persistent cavity field. Averaging over signs restores a zero mean but introduces the variance of that field. In arXiv Appendix B, immediately after (B.1), the base step identifies $[\xi'(\delta)-\xi'(0)]/r=\xi'(\delta)/r$, which drops the field variance when $b_1>0$. Their SDE and objective also start at zero. Section 6 names preprocessing for $k$-SAT as an open step.

## Sellke

Use $\eta$ here for the source's $\xi=\sum_{p\ge2}c_p^2s^p\ne0$. The external law $\mathcal L_h$ has finite second moment. The Parisi SDE and functional in (1.1) and (1.2) are
$$
dX_t=\eta''(t)\gamma(t)\partial_x\Phi_\gamma(t,X_t)\,dt+\sqrt{\eta''(t)}\,dB_t,\quad X_0\sim\mathcal L_h,\qquad
\mathsf P(\gamma)=\mathbb E_h\Phi_\gamma(0,h)-\tfrac12\int_0^1t\eta''(t)\gamma(t)\,dt .
$$
The extended space $\mathscr L$ is as above with $\eta$ replacing $\xi$. The support is the closure in $[0,1)$ of $\{t:\gamma(t)>0\}$. [Sellke, arXiv:2105.03506v6](https://arxiv.org/pdf/2105.03506)

**Definition 1.3, p. 5.** “For $\gamma_*\in\mathscr L$, let $\underline q=\inf(\mathrm{supp}(\gamma_*))$. We say $\gamma_*$ is $\underline q$-optimizable if, with $X_t$ given by (1.1):
$$
\mathbb E[\partial_x\Phi_{\gamma_*}(t,X_t)^2]=t,\quad t\in[\underline q,1).\tag{1.5}
$$
We say $\gamma_*\in\mathscr L$ is optimizable if it is $\underline q$-optimizable for $\underline q=\inf(\mathrm{supp}(\gamma_*))$. We say that $(\xi,\mathcal L_h)$ is optimizable, or equivalently that the no overlap gap property holds for $(\xi,\mathcal L_h)$, if the function $\gamma_*^{\mathscr U}$ is optimizable.” The notation $\gamma_*^{\mathscr U}$ denotes the minimizer restricted to nondecreasing order parameters. Our target concerns the extended minimizer. Lemma 1.4 equates optimizability of a given $\gamma_*$ with minimizing over $\mathscr L$, and also over $\mathscr L_{\underline q}$, the functions vanishing below its support edge.

**Theorem 3, p. 6.** “Suppose $\gamma_*\in\mathscr L$ is optimizable. Then for any $\varepsilon>0$ there exists an efficient AMP algorithm which outputs $\boldsymbol\sigma\in\Sigma_N$ such that
$$
H_N(\boldsymbol\sigma)/N\ \ge\ \mathsf P(\gamma_*)-\varepsilon
$$
with probability tending to 1 as $N\to\infty$.” The guarantee is unnumbered. The dense Hamiltonian is $h\cdot x+\widetilde H_N(x)$ with covariance $N\eta(\langle x,y\rangle/N)$ for the independent nonlinear part. In §3.1, (3.1) takes the gradient of this nonlinear part at $m^k=\partial_x\Phi(q,h+w^k)$ with an Onsager correction. The fixed marginal and off-diagonal overlaps are (3.2)–(3.9). Lemma 3.4 gives convergence of the consecutive covariance to $\eta'(q)$. In §3.2, (3.11) and (3.12) define the incremental AMP and its accumulated spin increments. Theorem 3 itself assumes no monotonicity of $\gamma_*$.

One convention matters in applying the diffusion formulas. Sellke's displayed (2.6) writes a stochastic integral starting at zero. For the random initial field the martingale starts at $\partial_x\Phi(0,H)$. Its increment is that stochastic integral, as follows by differentiating the PDE. Section 3.2 likewise starts the post-$q$ integral from the nonzero spin value at $q$.

## Other source checks

- El Alaoui, Montanari and Sellke, *Optimization of Mean-field Spin Glasses*, Theorem 3, (2.6)–(2.7), proves dense zero-field achievability under extended attainment. Proposition 3.1 gives the Gaussian history with covariance recursively computed by $\eta'$ of the overlaps. [arXiv:2001.00904](https://arxiv.org/pdf/2001.00904)
- The same authors' *Local algorithms for Maximum Cut and Minimum Bisection on locally treelike regular graphs of large degree*, Theorem 1.7 and §§2–4, uses directed tree messages, a large-degree central limit theorem, and a continuum control limit for graph cuts. [arXiv:2111.06813](https://arxiv.org/pdf/2111.06813)
- Jones, Marwaha, Sandhu and Shi give an interpolation for random Max-CSP ground states in Corollary 1.2, (3), and an obstruction for overlap-concentrated algorithms on even-predicate ensembles in Corollary 6.10. The transfer in the present task must produce an assignment. [arXiv:2210.03006](https://arxiv.org/pdf/2210.03006)
- Physics Commons #6648 proves a uniform finite-depth comparison of QAOA energies. Its proof treats each signed clause as one label, computes the Fourier-diagonal covariance before summing, identifies a Gaussian at fixed $n$, then justifies exchanging its limits by circuit-specific estimates. We use the whole-clause covariance calculation and need only the ordered tree and density limits for local message passing. [Issue](https://api.github.com/repos/OpenRSI-Foundation/physics-commons/issues/6648) · [Pinned proof](https://raw.githubusercontent.com/QingyunQian/OpenProblemHunter/d2b4a41ed95334cce71cd290de6ff60c0aad9317/problems/PC-008032-result/proof.md)

The search queries, candidate screening and citation-list coverage are recorded in [novelty.md](novelty.md).
