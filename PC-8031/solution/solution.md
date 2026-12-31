# Local message passing with a clause-generated external field

## 1. Statement and Parisi input

Let $f:\{-1,1\}^r\to\{0,1\}$ be fixed, with its uniform-cube Fourier coefficients $c_S=\widehat f(S)$. Put
$$
 a=c_\varnothing,\qquad b_p=\sum_{|S|=p}c_S^2,\qquad
 \xi_f(t)=b_1t+\eta(t),\qquad \eta(t)=\sum_{p=2}^r b_pt^p,\qquad b_1>0.
 \tag{1}
$$
Take $m=\lfloor\alpha n\rfloor$ ordered clauses with independent uniform variable indices sampled with replacement and independent uniform literal signs. Write ${\rm val}(\sigma)$ for the fraction satisfied.

For $\eta\ne0$, let $\mathscr L$ consist of right-continuous $\gamma:[0,1)\to[0,\infty)$ such that $\eta''\gamma$ has bounded variation on each $[0,t]$, $t<1$, and $\int_0^1\eta''\gamma<\infty$. Define
$$
 \partial_t\Phi_\gamma=-\tfrac12\eta''(t)
       \big(\partial_{xx}\Phi_\gamma+\gamma(t)(\partial_x\Phi_\gamma)^2\big),
 \qquad \Phi_\gamma(1,x)=|x|.
$$
With $H\sim N(0,b_1)$, use the external-field functional
$$
 P(\gamma)=\mathbb E\Phi_\gamma(0,H)-\tfrac12\int_0^1t\eta''(t)\gamma(t)\,dt,\qquad
 {\rm ALG}_{\xi_f}=\inf_{\gamma\in\mathscr L}P(\gamma).
 \tag{2}
$$
**Hypothesis.** For this mixture and this Gaussian field law the infimum in (2) is attained in $\mathscr L$. For $\eta=0$ take ${\rm ALG}_{\xi_f}=\mathbb E|H|$, the value of (2) with zero evolution. *Added for this submission:* (2) is the functional the problem asks for. The posing paper's zero-field functional (1.3), $\Phi^\mu(0,0)-\frac12\int_0^1t\xi''(t)\mu(t)\,dt$, cannot be used verbatim with $\xi=\xi_f$: since $\xi_f''=\eta''$ does not see the linear term $b_1t$, it would drop it. In (2) the linear term enters only through the initial law $H\sim N(0,b_1)=N(0,\xi_f'(0))$ of the Parisi diffusion, the Gaussian field of variance $\|f^{=1}\|^2$ of the problem statement. As far as we know, the Hypothesis has not been proved for any $k$-SAT predicate, so for $k$-SAT the theorem is conditional.

**Theorem.** *(Edited for this submission: the definition of ${\rm ALG}_{\xi_f}$ and the hypothesis are restated in the theorem.)* Let ${\rm ALG}_{\xi_f}$ be the infimum (2) of Sellke's external-field extended Parisi functional, for the mixture $\eta=\xi_f-b_1t$ and the Gaussian field law $H\sim N(0,b_1)$, over the class $\mathscr L$ of non-monotone order parameters. If $\eta\ne0$, assume the Hypothesis: the infimum in (2) is attained in $\mathscr L$, equivalently (by Sellke's Lemma 1.4, recalled below) an optimizable $\gamma_*\in\mathscr L$ exists. Then for every $\epsilon>0$ there is $\alpha_0<\infty$ such that for every fixed $\alpha\ge\alpha_0$ there is a randomized finite-depth message-passing algorithm on the input clause hypergraph satisfying
$$
 \lim_{n\to\infty}\mathbb P\left\{ {\rm val}(\sigma)\ge
 a+\frac{{\rm ALG}_{\xi_f}-\epsilon}{\sqrt\alpha}\right\}=1. \tag{3}
$$
For two instances with any fixed fraction $t$ of shared clauses, write $R_n=n^{-1}\sum_i\sigma_i^{(1)}\sigma_i^{(2)}$. For every $\delta>0$, $\mathbb P(|R_n-\mathbb E R_n|>\delta)\to0$, including algorithmic randomness in probability and expectation. In the mixed case the depth can be chosen using only $f,\gamma_*,\epsilon$. For the $k$-SAT clause, $a=1-2^{-k}$ and $b_p=\binom{k}{p}4^{-k}$ for $1\le p\le k$, since all nonconstant coefficients have absolute value $2^{-k}$.

Here are the analytical inputs. Write $\Phi=\Phi_{\gamma_*}$, $F(t,x)=\partial_x\Phi(t,x)$, $s(t)=\eta'(t)$, and $q=\inf\overline{\{t:\gamma_*(t)>0\}}$, with closure in $[0,1)$. Let $W_{s(t)}$ be a Brownian motion in variance time, independent of $H$. Set
$$
 X_t=H+W_{s(t)}+\int_0^t\eta''(u)\gamma_*(u)F(u,X_u)\,du,\qquad M_t=F(t,X_t).
 \tag{4}
$$
Sellke's Lemma 1.4 identifies attainment with optimizability of this extended minimizer. Thus $\mathbb E M_t^2=t$ on $[q,1)$. Propositions 2.6–2.8 (which Sellke takes from Lemmas 6.2, 6.4 and 6.5 of El Alaoui, Montanari and Sellke, [arXiv:2001.00904](https://arxiv.org/abs/2001.00904); *reference added for this submission*) give the continuous convex PDE solution, $|F|\le1$, spatial derivative bounds of all fixed positive orders of $F$ before terminal time, and the diffusion. Differentiating the PDE and applying Itô gives $dM_t=\partial_xF(t,X_t)dW_{s(t)}$. In particular its initial value is $F(0,H)$ and $M$ is a bounded martingale. The PDE and Itô formulas on compact time intervals hold also for the locally bounded-variation time coefficients, by the time-absolutely-continuous form of Itô's formula. [Sellke, §§1.1, 2.3 and 7](https://arxiv.org/pdf/2105.03506)

For completeness $0<q<1$ in the nonlinear case here. The zero order parameter cannot minimize. At $\gamma=0$, $X_t=H+W_{s(t)}$, and $F(t,x)=2\Phi_{\rm N}(x/\rho_t)-1$ with $\rho_t^2=s(1)-s(t)$ and $\Phi_{\rm N}$ the standard normal CDF. The density of $X_t$ is bounded below on $[-1,1]$ for $t$ near 1. Integrating on $[-\rho_t,\rho_t]$ gives $1-\mathbb E M_t^2\ge c\rho_t$, with $\rho_t\asymp\sqrt{1-t}$ since $\eta''(1)>0$. The first variation in the direction $\mathbf1_{[u,v)}$, for $u<v<1$ sufficiently close to 1, is strictly negative by Sellke's Proposition 7.3, whose integrand is $\eta''(\mathbb E M_t^2-t)/2$ times the direction. Hence the support is nonempty. If $q=0$, optimizability at zero gives $F(0,H)=0$ almost surely. Continuity and full support of $H$ imply that $\Phi(0,\cdot)$ is constant. In fact $\Phi(0,x)\ge\mathbb E|x+W_{s(1)}|$. Apply Itô along the driftless path to time $T<1$, using the nonpositive PDE drift $-\eta''\gamma_*F^2/2$, then send $T$ to 1. Continuity of $\Phi$ at terminal time and $|\Phi(t,x)|\le\sup_{u\le1}|\Phi(u,0)|+|x|$ justify the limit. This proves $q>0$. We have $s(q)>0$, $\eta''>0$ on $[q,1]$, and $X_q=H+W_{s(q)}$. [Sellke, Proposition 7.3 and Definition 1.3](https://arxiv.org/pdf/2105.03506)

**Scope (added for this submission).** For $\eta\ne0$ the theorem is conditional on the Hypothesis. The unconditional case $\eta=0$ consists only of the dictator predicates $f(x)=(1\pm x_j)/2$: a $\{0,1\}$-valued $f$ that is affine on the cube has exactly one nonzero singleton coefficient when $b_1>0$, because flipping one input changes $f$ by $2|c_{\{j\}}|\in\{0,1\}$ and two nonzero coefficients would give $f$ three different values. No matching upper bound is known to us for predicates that are not even: the posing paper's upper bound for overlap-concentrated algorithms (its Theorem 5, from Corollary 6.10 of Jones, Marwaha, Sandhu and Shi, [arXiv:2210.03006](https://arxiv.org/abs/2210.03006)) is for even predicates. So for $k$-SAT the theorem does not show that ${\rm ALG}_{\xi_f}$ is optimal among overlap-concentrated algorithms, and the posing paper's Corollary 7 on circuits of logarithmic depth is not extended to $k$-SAT. The algorithm takes $\gamma_*$ and $F=\partial_x\Phi_{\gamma_*}$ as offline inputs (§6). No rates are given: (19) bounds the cost of the one-step delay by $\sqrt{2\Delta}$, so the proof takes $J$ of order $(s(T)-s(q))/\epsilon^2$, while $T$, $K$, $L$ and the density threshold $\alpha_0$ come from the limits (20), (9), (16) and (10) and are not explicit.

**Critical path (added for this submission).** The theorem uses: in §1, the analytical inputs from Sellke and the support edge $0<q<1$; in §2, the sparse operation (6), the tree limit and the state evolution (7) (the paragraph "Fixed-$n$ joint limit" is motivation only); in §3, the first phase (8)–(9); in §4, the one-clause score identity (10)–(12); in §5, the incremental phase (13)–(19), whose covariance at the handoff uses (9); in §6, the terminal identity (20), the order of choices, the finite tables, the finite-$n$ limit and overlap concentration. No step of the proof rests on a numerical computation; §7 tests a trial control. An expert may want to start with (10)–(12), and with (17)–(19) together with (9).

**Relation to other work (added for this submission).** The theorem extends Theorem 6 of the posing paper (Chen, Huang and Marwaha, published numbering; Theorem 1.6 of arXiv:2310.01563v1) from $\|f^{=1}\|^2=0$ to $\|f^{=1}\|^2>0$, under the analogous attainment hypothesis, by the kind of preprocessing step its authors expect ("a preprocessing step fixes this issue, similar to [Sellke]'s improvement to [El Alaoui, Montanari and Sellke]", arXiv:2310.01563, §6). The state evolution of §2 uses the whole-signed-clause covariance calculation of the accepted Physics Commons submission #6648 (PC-8032); see the end of §2. As far as we found, the statement for sparse random Max-CSPs with linear Fourier weight, including $k$-SAT, is new. Related Physics Commons submissions that the run did not use are #319 (PC-5975), a finite-step node AMP driven by an explicit Gaussian sign process on a fixed grid, for transposed Gallager MAX-$k$-XORSAT at high degree, and #16750 (PC-8028, by the same contributor), which treats the even-predicate case without the attainment hypothesis by a finite-grid dual; #16750 was created after the run's last request to GitHub.

**A dense analogue (added for this submission).** A dense analogue without minimizer hypotheses, which allows deterministic external fields, is announced in an unrefereed Zenodo record that appeared one day before the run that wrote this proof: Daniil Demin, *A Sharp Algorithmic and Prediction Threshold for Multispecies Ising Spin Glasses*, 2026-12-30, [doi:10.5281/zenodo.25771198](https://doi.org/10.5281/zenodo.25771198). We read its full text (46 pages, dated 30 December 2026), which the human contributor obtained because the record could not be opened from our network. It treats finite multispecies Gaussian Ising spin glasses (Gaussian couplings, fixed mixtures of interaction orders $2\le p\le d$, "including odd-order interactions, deterministic species external fields") "without assuming existence of variational minimizers"; its external fields are deterministic, one constant on each species (its (1.2)). Its threshold is given by "an operational discrete-path variational formula over Brownian-filtration sign martingales" with $0\le A_n-A\le Cn^{-1/2}$, and it coincides in the single-species case with the relaxed Ising Parisi infimum. It does not treat sparse random graphs, hypergraphs or Max-CSPs. The run did not see this record. The proof here is self-contained and does not use it. The record's attainment uses a "matching delayed-gradient construction without optimizer assumptions (Section 4)"; no priority is claimed for the one-step-delayed handoff of §5.

## 2. Fields, queries and their joint state evolution

Use the multilinear extension to real inputs. If a signed clause has signs $e=(e_1,\ldots,e_r)$, set $e_S=\prod_{k\in S}e_k$. At its slot $j$ the constant part of the derivative and the remaining derivative are
$$
 l_j(e)=c_{\{j\}}e_j,\qquad
 D_j(e,x)=\sum_{S\ni j,\ |S|\ge2}c_S e_S\prod_{k\in S\setminus\{j\}}x_k.
 \tag{5}
$$
In particular $D_j$ does not use $x_j$.

**Fixed-$n$ joint limit (motivation only; the proof does not use this paragraph; label added for this submission).** For a nonempty position set $S$ and an ordered variable tuple $i\in[n]^{|S|}$ in the increasing order of positions, the coefficient before collecting like monomials of the scaled centered Hamiltonian is
$$
 C_{S,i}=\alpha^{-1/2}\sum_{a'=1}^m c_S e_{a',S}\mathbf1_{\{I_{a',S}=i\}} .
$$
In this display $a'$ is a clause index. The independent summands by clause are centered vectors. Their sign expectations vanish between distinct position sets, including at repeated variable indices. For equal $S$ the two indicators intersect only for equal tuples, with probability $n^{-|S|}$. Thus the limiting covariance as $\alpha\to\infty$ is diagonal with entries $n^{1-|S|}c_S^2$. The finite-dimensional iid central limit theorem gives joint Gaussian coefficients, permitting zero entries. The designated singleton coefficients summed over slots at each variable give iid $N(0,b_1)$ fields independent of the degree-$\ge2$ polynomial. The latter has covariance $n\eta(\langle x,y\rangle/n)$, by summing the ordered tuples. This identifies the normalization in (2). The following argument takes $n$ large at fixed density and proves the adaptive limit in that order.

**Sparse operation.** For simplicity discard clauses containing a repeated variable from message updates, and score every original clause. For a variable $i$, its field $h_i$ is the sum of its $l_j(e_b)$ over retained incidences, divided by $\sqrt\alpha$. On $i\to a'$ form $h_{i\to a'}$ by excluding $a'$. Attach independent identically distributed marks $U_i$ to the vertices, independent of all clauses. Marks used below consist of finitely many independent Gaussian draws. Each input $A^d_{i\to a'}\in[-1,1]$ to query $d$ is a prescribed function of $U_i,h_{i\to a'}$ and earlier replies $z^e_{i\to a'}$, $e<d$, on that same incidence. Compute
$$
 z^d_{i\to a'}=\frac1{\sqrt\alpha}\sum_{b\ni i,\ b\ne a'}
 D_{j(i,b)}(e_b,A^d_{\partial b\to b}),\qquad
 z^d_i=\frac1{\sqrt\alpha}\sum_{b\ni i}D_{j(i,b)}(e_b,A^d_{\partial b\to b}). \tag{6}
$$
The sums range over retained clauses. Make the full node output from $(U_i,h_i,(z_i^d)_d)$ by the prescribed final scalar function. Sums for different excluded clauses can be implemented by subtracting the corresponding contribution from one total. In particular the field used by a variable sending back to a clause excludes that clause at every step.

**Tree limit.** At fixed $\alpha$ and any fixed radius, the neighborhood of a uniform variable converges to a rooted factor tree. Each variable has independent ${\rm Pois}(\alpha)$ forward clauses in each of the $r$ possible root slots. Each such clause has $r-1$ fresh child variables in the other slots. At a uniform root clause its $r$ variable branches have the same independent forward trees after deleting that clause. Two uniform roots have independent limiting neighborhoods. To see this, stop exploration at $B$ exposed vertices and clauses. Conditional on avoiding the already queried variables, unexposed tuples still have iid slot variables uniform on the remaining set. For finitely many frontier variables the counts of hits by variable and slot have the independent Poisson limit by the multinomial law of rare events. A tuple hitting two exposed variables, or identifying two newly drawn variables, has total collision probability $O_{\alpha,r,B}(1/n)$ in the stopped exploration. The finite-radius limiting exploration is a.s. finite, so $B$ can then tend to infinity. The same exploration with two roots proves the independence assertion. Marks and signs can be coupled exactly whenever the shapes agree. This also removes any effect of the discarded clauses on the limiting local observables. In particular bounded empirical vertex or clause observables of a fixed radius converge in probability to their tree expectations, by the two-root second moment.

**Vector state evolution for (6).** Number queries from 0. In the limit $\alpha\to\infty$ on that tree the directed histories and the full-node histories have the same one-site law. For any finite sequence of bounded continuous input maps $A^d=A^d(U,H,Z^0,\ldots,Z^{d-1})$, the limit has $H\sim N(0,b_1)$. The centered jointly Gaussian replies are independent of $(H,U)$, $H$ is independent of $U$, and
$$
 \mathbb E[Z^d Z^e]=\eta'(\mathbb E[A^d A^e]). \tag{7}
$$
The convergence is joint with the mark and includes an additional query on any bounded continuous final output. The input maps here take values in $[-1,1]$.

For the proof, at a rooted variable the whole vector of raw contributions $(l_j,D_j^0,\ldots,D_j^d)$ from one forward clause uses the independent cavity histories of its other $r-1$ variables. These histories exclude this clause and are independent of its signs. Contributions from different forward clauses are independent, and the whole incoming history is independent of the root mark. For each slot the vector is centered by its root sign. Orthogonality of the sign characters gives $\mathbb E[l_jD_j^e]=0$ even at finite $\alpha$, and
$$
 \mathbb E[D_j^dD_j^e]=
 \sum_{S\ni j,\ |S|\ge2}c_S^2
 \left(\mathbb E[A_\alpha^d A_\alpha^e]\right)^{|S|-1}.
$$
Here $A_\alpha$ denotes input under the one-branch tree law, which is independent of the slot through which its parent was reached. Each coordinate of a clause contribution is uniformly bounded. For any fixed test vector $\lambda$, the log characteristic function of the normalized sums is $\sum_j\alpha(\mathbb E\exp(i\langle\lambda,V_j\rangle/\sqrt\alpha)-1)$, where $V_j$ is the contribution in slot $j$. Its Taylor expansion is $-\sum_j\mathbb E\langle\lambda,V_j\rangle^2/2+O_\lambda(\alpha^{-1/2})$. Starting with the field alone, apply this calculation inductively. Joint weak convergence of previous histories and bounded continuity give convergence of the input products. Summing over $j$ supplies the multiplier $|S|$ in (7) and gives $b_1$ for the field variance. Block-diagonal Gaussian covariance gives the claimed field independence. This induction uses whole signed clauses as the independent samples. *Added for this submission:* treating each signed clause as one independent sample, with the Fourier-diagonal covariance computed before summing, is the calculation of the accepted Physics Commons submission #6648 (PC-8032), whose pinned proof the run read (`../sources/milestone1.md`). The induction follows the pattern of the posing paper's state evolution (its Theorem 29; Theorem 4.3 of arXiv:2310.01563) and of the large-degree tree state evolution of El Alaoui, Montanari and Sellke ([arXiv:2111.06813](https://arxiv.org/abs/2111.06813), Theorem 3.1); it is proved directly here, with the field carried as a separate coordinate. A root variable and a variable reached through a deleted parent both have the forward Poisson law. These facts prove the state evolution without any independence assumption on the Fourier terms within one clause.

## 3. Locating the support edge on the hypergraph

Let $s_0=s(q)$ and $F_q(x)=F(q,x)$. At each node and on each directed incidence use the same vertex mark to initialize $w^0=\sqrt{s_0}\,G_0$, $G_0\sim N(0,1)$. For $k=0,\ldots,K-1$ make query (6) on $m^k=F_q(h+w^k)$, calling the reply $w^{k+1}$. Here and in subsequent scalar recursions use the history belonging to the node or incidence at which they are evaluated. At a node, replies always use the cavity inputs in (6).

In this phase $W^{k+1}=Z^k$ and $W^0$ is the seed. Write the corresponding scalars as $W^k,M^k=F_q(H+W^k)$. The seed $W^0$ is independent of all the Gaussian replies and $H$. Every $W^k$ has variance $s_0$, and every $M^k$ has second moment $q$. This follows at $k=0$ from (4) and optimizability at $q$. It propagates since $s(q)=s_0$. For $0\le t\le s_0$ put
$$
 \phi(t)=\mathbb E[F_q(H+V)F_q(H+V')],\qquad
 \psi(t)=s(\phi(t)),
$$
where $(V,V')$ is centered Gaussian, independent of $H$, with both variances $s_0$ and covariance $t$. Set $a_0=0,\ a_{j+1}=\psi(a_j)$. For $0\le j<k$,
$$
 \mathbb E[W^j W^k]=a_j,\qquad \mathbb E[M^j M^k]=\phi(a_j). \tag{8}
$$
The base is the seed independence. The second equality follows from the first by the common independent $H$. Applying (7) to the two inputs gives the first equality one index later. Sellke's Lemma 3.2 concerns precisely this scalar $\psi$ for an optimizable parameter. It gives $\psi(s_0)=s_0,\ \psi(t)>t$ on $[0,s_0)$, with $\psi$ continuous and increasing. To see the tangency in these normalizations, $\phi(s_0)=q$ and Gaussian integration by parts gives $\phi'(s_0-)=\mathbb E[F_q'(H+W_{s_0})^2]=1/\eta''(q)$ by Sellke's Lemma 2.9. Since $H$ is Gaussian, the correlation of the two inputs to $F_q$ in $\phi(t)$ is $(b_1+t)/(b_1+s_0)>0$. Expanding $F_q$ in orthonormal Hermite polynomials of its Gaussian input gives a power series in that correlation with squared coefficients. The diagonal Hermite identity follows by taking the joint expectation of the two generating functions $e^{uZ-u^2/2},e^{vY-v^2/2}$, which gives $e^{\rho uv}$ for standard normals of correlation $\rho$. A bounded nonconstant $F_q$ has a nonzero coefficient of degree at least two, so $\phi$ is strictly convex. Nonconstancy also follows from the positive derivative second moment just given. Thus the increasing convex $s$ on nonnegative overlaps gives a strictly convex $\psi$ with tangent the identity at $s_0$. The recursion increases to its only fixed point $s_0$. [Sellke, (3.2)–(3.9) and Lemmas 3.1–3.4](https://arxiv.org/pdf/2105.03506)

In particular $(H,W^K,M^K)$ has the law of $(H,W_{s(q)},M_q)$ for each $K$ in state evolution. Moreover
$$
 \mathbb E|M^{K-1}-M^K|^2=2(q-\phi(a_{K-1}))\ \longrightarrow\ 0. \tag{9}
$$
The latter is needed because $W^K$ was queried on $M^{K-1}$. Just starting with an independent Gaussian of the right variance would give the right one-point norm but would miss (9). On the sparse graph the empirical moments converge first in $n$, then in $\alpha$, to (8) and (9). For the raw replies one may truncate before applying the local limit. At fixed $\alpha$ their absolute values are bounded by a constant times the incident slot count divided by $\sqrt\alpha$. This count for a uniform vertex before deletion is ${\rm Bin}(rm,1/n)$, with uniformly bounded fourth moment as $n$ varies. At the head of a uniform incidence before deletion the count is $1+{\rm Bin}(rm-1,1/n)$, and the sampled clause is retained with probability tending to one. On the limiting Poisson tree, a centered normalized sum with bounded slot contributions $V_j$ has fourth moment $3(\sum_j\mathbb EV_j^2)^2+\alpha^{-1}\sum_j\mathbb EV_j^4$, uniformly bounded for $\alpha\ge1$. The Gaussian seed also has bounded fourth moment. These estimates remove the truncations for second moments by Cauchy–Schwarz and Markov's inequality. For the joint law with the field this holds against bounded continuous tests. This is a first phase on the signed hypergraph itself.

## 4. Recovering the score of the original clauses

Consider finitely many queries (6) with the bounded continuous inputs of §2. Suppose the output mean $g=g(U,h,z^0,\ldots,z^{d-1})$ takes values in $[-1,1]$, is twice continuously differentiable in $(h,z)$, and has uniformly bounded first and second derivatives, with its first derivatives continuous also in the mark. Round independently at each vertex to a sign of conditional mean $g_i$. In state evolution append a query on $A^d=g$ and denote its reply by $Z^g$. It is needed only in the proof. Let $v_\alpha$ be the expected score at a root clause on the marked tree after rounding. Then
$$
 \lim_{\alpha\to\infty}\sqrt\alpha(v_\alpha-a)
   =\mathbb E[(H+Z^g)g]. \tag{10}
$$
Inside the expectation $g$ is evaluated at the limiting mark and history.

To prove (10), expose the $r$ independent variable branches of a root clause. Use subscript $j$ for the branch at position $j$, and evaluate $g_j,A_j^e$ and derivatives at the histories excluding that clause. Adding the clause back changes the vector of arguments $(h,z^0,\ldots,z^{d-1})$ at position $j$ by exactly
$$
 \alpha^{-1/2}\big(l_j,\ D_j(e_{\rm root},A^0),\ldots,D_j(e_{\rm root},A^{d-1})\big), \tag{11}
$$
where $A^e=(A_1^e,\ldots,A_r^e)$ and $l_j=l_j(e_{\rm root})$. Indeed each reply is a sum of the same directed incoming terms with one added summand. The histories in the other branches directed into the clause never used it. Relation (11) holds simultaneously at all query times. On the tree, independent rounding at the distinct variables makes the conditional score equal to the multilinear signed $f$ at their full means.

Taylor-expand the full means by (11), then the signed polynomial at the vector of cavity means. At fixed program length the total remainder is $O(\alpha^{-1})$, uniformly in the branches and signs. The query spins and the individual clause contributions in (11) are bounded, the derivatives of $g$ are uniformly bounded, and the first two derivatives of the signed polynomial are bounded on the cube. The constant-order term has sign average $a$. In the first-order term, multiply the $j$-th partial of the signed polynomial at the cavity means by the $j$-th mean perturbation. When it multiplies $l_j$, only its singleton coefficient survives the sign expectation. When it multiplies $D_j(e_{\rm root},A^e)$, the sign average is
$$
 \sum_{S\ni j,\ |S|\ge2}c_S^2\prod_{k\in S\setminus\{j\}}g_k A_k^e .
$$
This expression excludes branch $j$, which supplies the derivative of the output map. Using branch independence and summing over $j$ gives
$$
 \sqrt\alpha(v_\alpha-a)=b_1\mathbb E[\partial_hg_\alpha]+
 \sum_{e=0}^{d-1}\eta'(\mathbb E[g_\alpha A_\alpha^e])\,\mathbb E[\partial_{z^e}g_\alpha]
 +O(\alpha^{-1/2}). \tag{12}
$$
Here the expectations use the cavity law at density $\alpha$. Pass to the limit by §2 and bounded continuity. Gaussian integration by parts in $H$ gives the first term as $\mathbb E[Hg]$. Conditional on the independent mark and field, integration by parts in the Gaussian reply vector, augmented by $Z^g$, gives the sum as $\mathbb E[Z^g g]$ by (7). This integration by parts holds for singular covariance as well, by writing the vector as a linear image of independent normals. This proves (10).

## 5. Incremental phase and its finite implementation

The grid is uniform in the variance of a query reply. Fix $q<T<1$ and an integer $J\ge1$. Define
$$
 \Delta=\frac{s(T)-s(q)}{J},\qquad s_j=s(q)+j\Delta,\qquad
 t_j=\tau(s_j),\qquad \tau=(s|_{[q,T]})^{-1}.
$$
In variance time the scalar diffusion (4) after $q$ has unit noise and drift
$$
 \beta(v,x)=\gamma_*(\tau(v))F(\tau(v),x),\quad s_0\le v\le s_J. \tag{13}
$$
This drift is bounded and uniformly Lipschitz in $x$, with bounded first and second spatial derivatives. Indeed $\eta''>0$ on $[q,T]$ and $\eta''\gamma_*$ has bounded variation there. Also $\beta(v,x)$ is continuous in $(v,x)$ at every continuity time of $\gamma_*\circ\tau$, by the compact-time regularity of $F$. There are at most countably many remaining times.

Use phase 1 of length $K\ge1$. At each history set $B_0=w^K,\ x_0=h+B_0$. The letters $B_j$ in the algorithm denote scalar replies at the node or incidence, with their limiting Gaussian versions denoted by the same letters. Fix an integer $L\ge1$ for the internal time mesh. In addition to the phase-1 mark, each vertex has $D\sim N(0,\Delta)$ and independent $\zeta_{j,\ell}\sim N(0,\Delta/L)$, $1\le j\le J,\ 1\le\ell\le L$, all independent. Use the same vertex marks for its full and all its directed histories. For $j=1,\ldots,J$ do the following.

1. Let $d_1=D$. For $j\ge2$ let $d_j=B_{j-1}-B_{j-2}$. Set $y_0=x_{j-1}$, $h_L=\Delta/L$, and $\bar\zeta_j=L^{-1}\sum_\ell\zeta_{j,\ell}$.
2. For $\ell=1,\ldots,L$ set
   $$
   y_\ell=y_{\ell-1}+h_L\beta(s_{j-1}+(\ell-1)h_L,y_{\ell-1})
               +\zeta_{j,\ell}-\bar\zeta_j+d_j/L. \tag{14}
   $$
   Set $x_j=y_L$ and $N_j=F(t_j,x_j)$.
3. Query (6) on $N_j$ to get $B_j$ if $j<J$. At $j=J$ output $g=N_J$ and round as in §4. In the analysis use $B_J=Z^g$.

All query inputs are bounded by one. For fixed parameters (14) uses only scalar functions and a finite Gaussian mark. The final mean is smooth in $h$ and all prior replies, with bounded first and second derivatives uniformly in the marks. This follows by the chain rule in the finite recursion, using the spatial bounds after (13), the bounded derivatives of $F$ on the grid, and the linear dependence of the driving increments on the replies. All the derivatives in (12) are continuous. Thus (10) applies to this specific program.

### Passing from the internal mesh to a diffusion step

For the analysis only, let $\mathcal B_j(u)$, $0\le u\le\Delta$, be independent standard Brownian bridges of duration $\Delta$, from zero to zero, independent of the Gaussian replies, $H,D$, and the phase-1 seed. Replace (14) on one interval by the endpoint $Y(\Delta)$ of
$$
 Y(u)=x_{j-1}+\mathcal B_j(u)+(u/\Delta)d_j+
              \int_0^u\beta(s_{j-1}+v,Y(v))\,dv . \tag{15}
$$
For each continuous driving path this integral equation has a unique continuous solution by the spatial Lipschitz bound. It is continuous in the starting value and the endpoint increment for a fixed bridge, by Gronwall. The Gaussian replies of this ideal history obey the same Gram recursion (7) using its inputs.

Here is a proof that this is the $L\to\infty$ limit of the *finite program's* state evolution, at fixed $J,K,T$. At subdivision points, the partial sums of $\zeta_{j,\ell}-\bar\zeta_j$ have exactly the law of $\mathcal B_j$ there, by computing their covariance $\min(u,v)-uv/\Delta$. Use the same bridges for all $L$. For convergent starting values and $d_j$, the grid solution (14) converges to (15) at the endpoint. In cumulative form its error is controlled by the initial and driver differences, the integral of the spatial Lipschitz constant times the past error, and
$$
 \int_0^\Delta|\beta(s_{j-1}+[v]_L,Y([v]_L))-\beta(s_{j-1}+v,Y(v))|\,dv ,
$$
where $[v]_L$ is the preceding subdivision point. The last integral tends to zero by bounded convergence, continuity of $Y$, and the countable time discontinuities. Discrete Gronwall gives the claimed convergence.

Induct on the number of queries. Convergence of the previous Gaussian covariance matrices gives a coupling under which the corresponding finite vectors converge almost surely, using their nonnegative matrix square roots on the same standard normal vector, independent of the marks. The endpoint argument then gives convergence of each bounded input on those histories, so its products converge in expectation. Equation (7) extends covariance convergence to a further query. Phase 1 is independent of the internal mesh. This proves the induction including the last, analytical query. It constructs all the ideal Gaussian laws as limits, also when a covariance is singular. It gives
$$
 \lim_{L\to\infty}\mathbb E[(H+B_J)N_J]_{\text{finite mesh}}
       =\mathbb E[(H+B_J)N_J]_{\text{ideal steps}}, \tag{16}
$$
using bounded $N_J$ and uniformly bounded Gaussian second moments. At this point $B_0$ still arises from the finite first phase.

### Passing from the finite first phase to its fixed point

Keep $J,T$ fixed and use (15). We prove as $K\to\infty$ that $(B_0,\ldots,B_J)$ converges to a centered Gaussian vector with covariance $s_{\min(i,j)}$ at entries $i,j$, independent of the field and the second-phase marks. In that limit $N_j$ is the Parisi martingale at $t_j$, driven in interval $j$ by the bridge plus the endpoint $d_j$ of (15).

For $B_0$ this follows from §3. Assume the claimed Gaussian limit through $B_{j-1}$. That limiting vector is a Gaussian walk started at $B_0$ of variance $s_0$, with independent increments of variance $\Delta$. The endpoint drivers used to produce $N_1,\ldots,N_j$ are
$$
 D,\quad B_1-B_0,\quad\ldots,\quad B_{j-1}-B_{j-2}. \tag{17}
$$
They are independent $N(0,\Delta)$, independent of $H,B_0$ and the bridges. Including the linear bridge endpoints therefore produces independent standard Brownian paths on consecutive intervals. At $t_0=q$, the start $H+B_0$ has exactly the coupled initial law in (4). Thus $N_k$ has the joint martingale law $M_{t_k}$ for $1\le k\le j$, together with $N_0=F_q(H+B_0)=M_q$ in law. In particular
$$
 \mathbb E[N_jN_k]=t_k,\qquad 0\le k\le j, \tag{18}
$$
in this limiting construction. Compute these unconditional products in the natural filtration of (4), using its martingale property and optimizability at the grid points. The implementation may draw all bridge marks in advance. Convergence of the actual ideal-step inputs to this law follows by Gaussian square-root coupling and continuity of (15) with the same bridges. Boundedness gives convergence of all their products.

For $1\le k\le j$, the covariance of the new reply $B_j$ with $B_k$ is $s(\mathbb E[N_jN_k])$ by (7), yielding $s_k$ in the limit, including its variance at $k=j$. For $k=0$ the actual input that produced $B_0$ was $M^{K-1}$. By (9) we can replace it in $\mathbb E[N_j M^{K-1}]$ by $F_q(H+B_0)=M^K$ with error at most $\|M^{K-1}-M^K\|_2$. This gives covariance limit $s(t_0)=s_0$. These entries complete the induction. Independence of each finite reply vector from the field and root marks follows from §2. The increasing length of phase 1 introduces no growing-dimensional coupling here. Only the fixed marginal $(B_0,\ldots,B_j)$ and the bound (9) are used.

Consequently the expectation on the right of (16) converges as $K\to\infty$ to $\mathbb E[(H+B_J)M_T]$ in this coupling. Write $V_T$ for the Brownian noise accumulated in (4) through time $T$ on the simulated path, including the initial $B_0$ through $q$. The bridges end at zero, so (17) gives $V_T=B_{J-1}+D$, also for $J=1$. The difference $B_J-V_T$ has second moment $2\Delta$. Hence
$$
 \big|\mathbb E[(H+B_J)M_T]-\mathbb E[(H+W_{s(T)})M_T]\big|
 \le\sqrt{2\Delta}, \tag{19}
$$
where the last expectation is for (4). Sending $J$ to infinity at fixed $T$ makes this error vanish. The one-step delay lets every query use only previous replies while retaining the requisite noise correlation with the final spin.

## 6. Terminal time, quantifiers and concentration

Because $M$ is a martingale, (4) and conditional expectation give
$$
 \mathbb E[(H+W_{s(T)})M_T]
 =\mathbb E[X_TM_T]-\int_0^T\eta''(u)\gamma_*(u)\mathbb E M_u^2\,du .
$$
Itô's formula for $\Phi(T,X_T)$ instead has drift $+\eta''\gamma_*M^2/2$. Subtracting yields
$$
 \mathbb E[(H+W_{s(T)})M_T]
 =\mathbb E\Phi(0,H)-\tfrac12\int_0^T u\eta''(u)\gamma_*(u)\,du
   +\mathbb E[X_TF(T,X_T)-\Phi(T,X_T)]. \tag{20}
$$
The integral uses $\gamma_*=0$ below $q$ and optimizability above it. All exchanges on compact intervals are justified by $|M|\le1$ and the integrable drift.

As $T\uparrow1$, $X_T\to X_1$ almost surely with an integrable dominating bound $|H|+\sup_{s\le s(1)}|W_s|+\int_0^1\eta''\gamma_*$. The convex, 1-Lipschitz functions $\Phi(T,\cdot)$ tend locally uniformly to $|\cdot|$. If $X_1\ne0$, the derivative $F(T,X_T)$ tends to $\mathrm{sign}(X_1)$, by bounding it between secant slopes on either side of $X_T$ and then shrinking the intervals. If $X_1=0$, boundedness of $F$ suffices for the product $X_TF(T,X_T)\to0$. Thus the final expectation in (20) tends to zero by domination. Equations (2) and (20) give the desired limit $P(\gamma_*)={\rm ALG}_{\xi_f}$.

For the choices underlying (3), choose $T<1$ sufficiently near 1 by (20), then $J$ large by (19), $K$ large by the fixed-$J$ handoff, and $L$ large by (16). These four errors may each be made less than $\epsilon/8$. At these choices all local scalar functions are fixed independently of the instance. As in the dense algorithm they can be specified by the minimizer. Finite tables also suffice for the existence assertion. At the finitely many times used, approximate $F(t,\cdot)$ by bounded $C^2$ interpolants converging uniformly on compacts, and approximate the finitely many drift and noise multipliers by rational constants. For example on a rational mesh of $[-b,b]$ use rational heights in $[-1,1]$, interpolate successive heights using $10u^3-15u^4+6u^5$ on the unit interval, and extend constantly at the ends. The first two derivatives match at each knot. Let the mesh and height errors vanish and $b$ increase. The resulting fixed-length input and output maps converge on convergent finite arguments using the same standard normal marks. Induction in (7) by Gaussian square-root coupling gives convergence of all the bounded input products and, with the appended query, of $\mathbb E[(H+Z^g)g]$. Each individual approximating program satisfies the derivative conditions of (10). One can therefore fix finite tables at a further cost less than $\epsilon/8$. This is an existence construction with offline parameters.

For the fixed program, (10) makes the remaining density error less than $\epsilon/8$ for every $\alpha\ge\alpha_0$. For each such *fixed* density the two-root tree argument of §2 applied to the actual $0,1$ clause scores gives ${\rm val}(\sigma)\to v_\alpha$ in probability as $n\to\infty$. The strict remaining margin implies (3), including for $m=\lfloor\alpha n\rfloor$.

The initial field and the check for repeated slots need incidence-graph radius at most two. Each query adds at most two to the radius, and the substeps in (14) use only values already at the vertex. Thus $2(K+J+2)$ is a fixed radius bound for the output. For overlap concentration, color the clauses of two instances as shared, first-only, or second-only. A fraction $t$ of shared clauses produces, in each slot, three independent forward Poisson counts with means $t\alpha,(1-t)\alpha,(1-t)\alpha$, with shared signs on the shared clauses. This follows by the same stopped exploration, using independent clause pools of deterministic sizes with these limiting ratios. Vertex marks for the two runs may be shared or independent, with independent pairs across vertices, including the rounding uniforms. The product of the two output spins at a vertex is a bounded function of one fixed-radius marked neighborhood of this union graph. Its average has variance tending to zero by two-root convergence. This gives the overlap concentration in (3)'s model for every fixed $t\in[0,1]$. *Added for this submission:* for randomized algorithms the posing paper asks that the w.h.p. statement and the expectation in its overlap condition also vary over the internal randomness (published version, after Definition 4); its arXiv version says "both w.h.p. and in the expectation". This is what was just shown, with the rounding uniforms among the marks. The averaged form holds as well: averaged over the marks, the product of the two output spins at a vertex is still a bounded function of the fixed-radius neighborhood of the union graph, so the same two-root argument applies.

Finally, if $\eta=0$, sum the singleton terms over **all** slots, including repeated variables, to obtain the original linear coefficients $h_i=\alpha^{-1/2}\sum_{a',j:I_{a',j}=i}c_{\{j\}}e_{a',j}$. Take $\sigma_i=\mathrm{sign}(h_i)$, choosing either sign at zero. The score is exactly $a+(\sqrt\alpha/m)\sum_i |h_i|$. At fixed $\alpha$ the mean absolute field converges in probability to its Poisson-tree expectation, by truncating the incident counts as in §3. As $\alpha\to\infty$ the latter tends to $\mathbb E|H|=\sqrt{2b_1/\pi}$ by the one-dimensional central limit calculation in §2 and bounded second moments. Since $m/n\to\alpha$, this gives (3) and the same radius-one overlap argument applies. This completes the proof.

## 7. Numerical check on random 3-SAT

The test uses a specified trial function so that the state evolution has an independently computable answer. Set $\gamma=0$, giving the heat gradient $F(t,x)=\operatorname{erf}(x/\sqrt{2(s(1)-s(t))})$, and take the interior root $q\in(0,1/2)$ of $\mathbb EF(q,H+\sqrt{s(q)}G)^2=q$. This is a test of (7), (10) and the implementation of the handoff. The variational minimizer is used in the theorem. The numerical control here is the explicit heat gradient. Use $K=3,J=L=2,T=0.75$, $n=8192$, and 12 independent graphs and mark sets per density.

In this test $b_1=3/64,\ s(t)=(6t+3t^2)/64$. For centered jointly Gaussian $X,Y$,
$$
 \mathbb E[\operatorname{erf}(X/\sqrt{2u})\operatorname{erf}(Y/\sqrt{2v})]
 =\frac2\pi\arcsin\frac{\mathbb E[XY]}
 {\sqrt{(\mathbb EX^2+u)(\mathbb EY^2+v)}}.
$$
Indeed each factor is the conditional expected sign after adding independent normal noise of variance $u$ or $v$. For standard correlated Gaussian signs, rotational symmetry in the plane gives a sign disagreement angle $\arccos(\rho)$ out of $\pi$. This identity gives the trial root $q=0.2596946526$ and every overlap in the Gaussian recursion. The zero drift makes $x_1=H+D+B_0,\ x_2=H+D+B_1$ at the simulated endpoints. Equation (10) applied to each of the two bounded output means predicts the score coefficients.

The columns are empirical averages. Both score columns report $\sqrt\alpha({\rm val}-7/8)$. The soft score averages over rounding conditional on the graph and the computed means. Parentheses give one standard error of the replicate mean in the last digits.

| Density | Field second moment | First-phase spin second moment | Final soft score | Final rounded score |
| ---: | ---: | ---: | ---: | ---: |
| 8 | 0.04659(28) | 0.25550(87) | 0.15888(61) | 0.15960(68) |
| 32 | 0.04679(20) | 0.26082(106) | 0.17244(37) | 0.17318(73) |
| 128 | 0.04671(22) | 0.26004(136) | 0.17563(104) | 0.17717(103) |
| Gaussian prediction | 0.046875 | 0.259695 | 0.180267 | 0.180267 |

The soft score increases across these densities and retains a finite-density discrepancy at 128 *(added for this submission: 0.0046 below the prediction, that is 2.6% or 4.4 standard errors; the gaps at densities 8, 32 and 128 are 0.021, 0.008 and 0.005)*. The analytical proof takes ordered limits in §6. The data assess the finite-density behavior of this trial program. All 36 rows, the cross-time covariances, and the root-phase scores are saved. A second implementation recomputes every graph from its seeds by multiplying literal failure probabilities, and checks the Gaussian predictions by quadrature. A separate neighbor-by-neighbor calculation on a 5-vertex toy graph checks that the implementation computes the finite program (14) with nonzero drift as written (a code-consistency check, not a test of the state evolution), and exhaustive enumeration on the same toy graph checks the purely linear branch *(edited for this submission)*. *Added for this submission:* an end-to-end test with nonzero drift and the one-step-delayed driver on random signed instances (3-SAT, and the majority predicate on three literals, for which $\eta''(0)=0$; densities up to 256), written afterwards by our reviewer, is in `../independent_checks/`. The exact algebra check uses symbolic sign averaging for arbitrary three-slot coefficients and explicit tuple/sign enumeration with repeated indices. [Implementation](message_passing.py) · [Experiment](experiment.py) · [Raw data](experiment.csv) · [Full table](experiment.txt) · [Recomputation](verify_experiment.py) · [Symbolic checks](check_algebra.py)

The literature statements, equation numbers and comparison with the posing paper, the two El Alaoui–Montanari–Sellke papers, Jones et al., and Physics Commons #6648 are in the [source audit](../sources/milestone1.md). The [search record](../sources/novelty.md) gives the extent of the novelty check.
