# Message passing at the extended Parisi value for even random Max-CSPs

## 1. Statement and notation

**Theorem.** Fix an even predicate $f:\{-1,1\}^r\to\{0,1\}$ and $\epsilon>0$. There is an $\alpha_0<\infty$ such that for each $\alpha\ge\alpha_0$ there is a randomized finite-depth message-passing algorithm for the signed random $\mathrm{CSP}_f(\alpha)$. With probability tending to one as $n\to\infty$, its output satisfies a fraction at least
$$
            \widehat f(\varnothing)+
            \frac{\mathrm{ALG}_\xi-\epsilon}{\sqrt\alpha}.
$$
The probability includes the instance and algorithm randomness. The algorithm is overlap-concentrated. Here clauses have independent uniform ordered variable indices sampled with replacement and independent uniform literal signs, and the clause count is $\lfloor\alpha n\rfloor$.

Evenness means $f(-x)=f(x)$, equivalently the Fourier support has even cardinalities. Use normalized uniform Fourier coefficients $\widehat f(S)$ and the multilinear extension of $f$. Put
$$
 \xi(t)=\sum_{S\ne\varnothing}\widehat f(S)^2t^{|S|},\qquad V(t)=\xi'(t).
$$
The discarded constant has no effect on the PDE or functional. For a nonconstant even predicate $V(0)=0$, $V$ is strictly increasing on $[0,1]$, and $V$ is convex there. These facts follow term by term, including when $V'(0)=0$. For a constant predicate $\xi=0$, the PDE gives $\mathrm{ALG}_\xi=0$ and every assignment suffices. Below $f$ is nonconstant.

Write $b(t)=\xi''(t)\mu(t)$ and $B(\mu)=\int_0^1 b(t)\,dt$. The extended class consists of right-continuous nonnegative $\mu$ with $b$ of finite variation on each $[0,t]$, $t<1$, and $B(\mu)<\infty$. The Parisi PDE and the benchmark are
$$
 \Phi_t=-\tfrac12\xi''(\Phi_{xx}+\mu\Phi_x^2),\quad \Phi(1,x)=|x|,
 \qquad P(\mu)=\Phi(0,0)-\tfrac12\int_0^1 t b(t)\,dt,
 \qquad \mathrm{ALG}_\xi=\inf_{\mu\in\mathscr L_\xi}P(\mu).
$$
These are the posing paper's (1.1) and (1.3). Its numbering and the hypotheses of its earlier lower bound are transcribed in [M1](../sources/M1.md). [Chen, Huang and Marwaha](https://doi.org/10.4230/LIPIcs.APPROX/RANDOM.2026.78)

The proof uses a bounded terminal random variable on a *finite Gaussian grid*. Its successive conditional expectations become the variable-to-clause messages. The grid optimization gives their prescribed second moments, and a direct calculation on the sparse tree gives the energy of these updates.

**Scope (added for this submission).** The theorem does not prove Assumption 1 of the posing paper (attainment of $\mathrm{ALG}_\xi$ when $\xi''(0)\ne0$); it reaches the target without it. The proof takes $K$ grid intervals ($K-1$ field updates) with $K$ of order $\xi''(1)/\epsilon^2$: (12) bounds the cost of delaying the incoming field by one step only by $\sqrt{\|\xi''\|_\infty/K}$, and §6 takes this below $\epsilon/5$ (here $\|\xi''\|_\infty=\xi''(1)$). The density threshold $\alpha_0$ comes from the limit (15) and is not explicit. Predicates with Fourier weight in degree one are not covered; the problem asks only for even predicates. The circuit statement at the end of §6 keeps the hypotheses of the posing paper's Corollary 7 and of the upper bound it uses.

**Critical path (added for this submission).** The theorem uses (1) only for bounded nonnegative step parameters (the pulses $\mu_\eta$ in (5)), then (5), the existence of the grid minimum (end of §2), (7), (8) and (6) in §3, (10)–(13) in §4, (15)–(21) in §5, and the order of choices in §6. The extension of (1) to the whole class $\mathscr L_\xi$ (the last sentences of the paragraph after (1)), the upper half of (9), the remark containing (14) with the paragraph after it, and the sentences of §6 that refer to (14) show that $D_K\to\mathrm{ALG}_\xi$, that is, that the construction is sharp; the theorem does not need them. The terminating offline search in the second paragraph of §6 makes the choice of the updates computable; an existence statement does not need it either.

**Relation to other work (added for this submission).** As far as we found, the theorem above, for the sparse random CSP and every even predicate, and its consequence for the circuits of the posing paper's Corollary 7 (end of §6) are new. A dense analogue without minimizer hypotheses is announced in an unrefereed Zenodo record that appeared one day before the run that wrote this proof: Daniil Demin, *A Sharp Algorithmic and Prediction Threshold for Multispecies Ising Spin Glasses*, 2026-12-30, [doi:10.5281/zenodo.25771198](https://doi.org/10.5281/zenodo.25771198). We read its full text (46 pages, dated 30 December 2026), which the human contributor obtained because the record could not be opened from our network. It treats finite multispecies Gaussian Ising spin glasses (Gaussian couplings, fixed mixtures of interaction orders 2 ≤ p ≤ d) "without assuming existence of variational minimizers"; its threshold is given by "an operational discrete-path variational formula over Brownian-filtration sign martingales" with 0 ≤ A_n − A ≤ C n^{−1/2}, coincides in the single-species case with the relaxed Ising Parisi infimum, and for "Euclidean B-Lipschitz cube maps" it gives a sharp B = o(N) obstruction versus O(1)-Lipschitz attainment. It does not treat sparse random graphs, hypergraphs or Max-CSPs. The run did not see this record. The proof here is self-contained and does not use it. That record's dual over second-moment constraints at finitely many times, with multipliers on vanishing pulses (its §2), and its delayed-gradient attainment without optimizer assumptions (its §4) are close in idea to §§2–4 here; no priority is claimed for them.

## 2. A representation and a finite-dimensional minimum

Let $W_t=\int_0^t\sqrt{\xi''(s)}\,dB_s^0$ on a standard Brownian space with its usual filtration $\mathcal F_t$, where $B^0$ is Brownian motion. Thus the independent increments of $W$ have variances given by $V$. For an $\mathcal F_1$-measurable $|Y|\le1$, put $M_t(Y)=\mathbb E[Y\mid\mathcal F_t]$. We use
$$
 P(\mu)=\sup_{|Y|\le1}\left\{\mathbb E[YW_1]
       +\tfrac12\int_0^1 b(t)\big(\mathbb E M_t(Y)^2-t\big)\,dt\right\}. \tag{1}
$$
For completeness, take a bounded nonnegative step $\mu$ and an adapted progressively measurable $|u_t|\le1$, and set $X_t=W_t+\int_0^t b(s)u_s\,ds$. Itô's formula on the intervals of constancy, with a terminal cutoff approaching one, gives
$$
 \mathbb E\left[|X_1|-\tfrac12\int_0^1 b u^2\right]
 =\Phi(0,0)-\tfrac12\mathbb E\int_0^1 b(t)(u_t-\Phi_x(t,X_t))^2\,dt.
$$
Indeed, on such an interval the Cole–Hopf formula is $\mu^{-1}\log\mathbb E\exp(\mu h(x+\sqrt{\Delta V}\,G))$ for final datum $h$, with the heat average at $\mu=0$. It preserves convexity and the spatial Lipschitz bound one, and on the last interval tends uniformly to $|x|$ as $\Delta V\to0$ by that Lipschitz bound and Gaussian exponential integrability. The stochastic integral has mean zero. The spatial derivatives needed on compact intervals below one, and weighted-$L^1$ continuity of the PDE, are given in El Alaoui–Montanari–Sellke, arXiv Proposition 6.1. Choosing feedback $u=\Phi_x(t,X_t)$ up to $1-\eta$ is possible there by spatial Lipschitz continuity of the drift, piecewise in time. Setting $u=0$ afterwards gives a loss bounded by $2\int_{1-\eta}^1 b$, tending to zero. Hence the supremum over $u$ equals $\Phi(0,0)$. Replace $|X_1|$ by the supremum of $YX_1$ over $|Y|\le1$ inside the expectation, attained by the measurable terminal sign. Interchanging the two suprema, maximize $2M_t(Y)u_t-u_t^2$ at $u_t=M_t(Y)$, using a progressive martingale version. Subtract the deterministic penalty to obtain (1). Bounded nonnegative step functions are dense in the weighted norm $\int\xi''|\mu-\tilde\mu|$ by truncation and simple interval approximation for this finite absolutely continuous weight. The PDE extends continuously in this norm by the cited proposition and its following construction. The right side of (1) changes by at most half the norm. This proves (1) on the stated class. The martingale representation of a Parisi functional has a positive-temperature counterpart in Mourrat, §2. [El Alaoui, Montanari and Sellke](https://arxiv.org/abs/2001.00904) · [Mourrat](https://arxiv.org/abs/2308.10715)

Take $K\ge2$, $t_j=j/K$, $v_j=V(t_j)-V(t_{j-1})>0$, and $G_j=(W_{t_j}-W_{t_{j-1}})/\sqrt{v_j}$, $1\le j\le K$. Let $S=\sum_j\sqrt{v_j}G_j=W_1$ and $\mathcal H_j=\sigma(G_1,\ldots,G_j)$, with $\mathcal H_0$ trivial. For $\lambda_i\ge0$, $1\le i<K$, define
$$
 D(\lambda)=\sup_{Y=Y(G_1,\ldots,G_K),\, |Y|\le1}
 \left\{\mathbb E[YS]+\tfrac12\sum_{i=1}^{K-1}\lambda_i
     \big(\|\mathbb E[Y\mid\mathcal H_i]\|_2^2-t_i\big)\right\}. \tag{2}
$$
The following facts about this *finite* multiplier problem will also justify first-order optimality at a face of the orthant.

**Dynamic program.** Put $U_K(x)=|x|$. In descending order $i=K-1,\ldots,1$ set
$$
 H_i(x)=\mathbb E\,U_{i+1}(x+\sqrt{v_{i+1}}G),\qquad
 U_i(x)=\max_{|a|\le1}\{H_i(x+\lambda_i a)-\lambda_i a^2/2\}. \tag{3}
$$
Then $D(\lambda)=\mathbb E U_1(\sqrt{v_1}G_1)-\tfrac12\sum_i\lambda_i t_i$. In fact, write each squared conditional mean in (2) as the supremum of $\mathbb E[2a_iY-a_i^2]$ over $\mathcal H_i$-measurable $|a_i|\le1$. Maximizing over $Y$ gives $\mathbb E|S+\sum_i\lambda_i a_i|$. Backward conditioning gives (3) with state $X_1=\sqrt{v_1}G_1$ and forward evolution
$$
 A_i=a_i(X_i),\qquad X_{i+1}=X_i+\lambda_i A_i+\sqrt{v_{i+1}}G_{i+1}. \tag{4}
$$
Here $a_i(x)$ is a maximizing selector. The stage objective is continuous and the action interval compact. For example the smallest maximizing action is Borel, as seen by comparing the maximum on closed rational subintervals with the full maximum. At $\lambda_i=0$ take $a_i=0$. The terminal $Y^\lambda=\operatorname{sgn}(X_K)$ attains (2), since this selector and sign jointly attain the two suprema. The same value results if the supremum in (2) permits arbitrary Brownian terminal $Y$ and uses $\mathcal F_{t_i}$ in its conditional means. The same square completion then allows $\mathcal F_{t_i}$-adapted actions. Given that information, each future noise increment is independent Gaussian, so backward conditioning bounds the value by (3), with equality for (4). This observation accounts for Brownian observations between mesh points.

**Comparison with the extended class.** For $0<\eta<1/K$, put a bounded step parameter equal to $\lambda_i/[V(t_i)-V(t_i-\eta)]$ on $[t_i-\eta,t_i)$, and zero elsewhere. These are disjoint intervals of positive variance and the weighted mass on each is $\lambda_i$. This parameter $\mu_\eta$ belongs to $\mathscr L_\xi$. For *every* $Y$ in (1), $\mathbb E M_s(Y)^2\le\mathbb E M_{t_i}(Y)^2$ on that interval by conditional Jensen. Equations (1)–(2), with the full-filtration observation above, give
$$
 \mathrm{ALG}_\xi\ \le P(\mu_\eta)\le D(\lambda)+\tfrac{\eta}{2}\sum_i\lambda_i .
 \tag{5}
$$
For fixed $K,\lambda$, in fact $P(\mu_\eta)\to D(\lambda)$. For the reverse limit inequality insert $Y^\lambda$ from (4) in (1). Its conditional square norms converge to their values at $t_i$ from the left. Indeed $\mathcal F_{t_i-}=\mathcal F_{t_i}$ on the Brownian space by continuity, and conditional projections converge in $L^2$. At $t_i$, for this function of grid increments, the projection on $\mathcal F_{t_i}$ equals the one on $\mathcal H_i$ by independence of the future increments. This proves the assertion. In particular $D(\lambda)\ge\mathrm{ALG}_\xi$.

Since $|Y|\le1$ and $\mathbb E|S|<\infty$, $D$ is finite everywhere on the orthant. As a supremum of affine functions with uniformly bounded slopes, it is convex and continuous. Choosing $Y=1$ gives $D(\lambda)\ge\tfrac12\sum_i(1-t_i)\lambda_i$. Thus the minimum $D_K=\min_{\lambda\ge0}D(\lambda)$ exists, since its finite sublevel sets are closed and bounded. No pulse occurs at time zero or one.

## 3. Exact moments at every grid point

Fix a minimizer $\lambda$ of (2). We prove that $Y=Y^\lambda$ can be taken odd under joint reflection of the increments, and that
$$
       q_j^*=\|\mathbb E[Y\mid\mathcal H_j]\|_2^2=t_j
       \quad(0\le j\le K),\qquad \mathbb E[YS]=D_K. \tag{6}
$$
All functions in (3) are even, convex and 1-Lipschitz by backward induction (evenness uses joint reflection of $x,a$). Each $H_i$ is differentiable everywhere by the Gaussian convolution with positive variance. Where $U_i$ is differentiable and $\lambda_i>0$, every maximizer $a$ satisfies
$$
 a=H_i'(x+\lambda_i a)=U_i'(x).
$$
For the first equality, the action derivative is $\lambda_i(H_i'-a)$. The one-sided optimality inequalities at $a=\pm1$, and $|H_i'|\le1$, give equality there too. For the second, the smooth function of $x$ for the fixed maximizing action touches $U_i$ from below. Convexity gives differentiability almost everywhere. Each $X_i$ has an absolutely continuous distribution, since its last summand is an independent Gaussian of strictly positive variance. Thus at positive masses the maximizing action is almost surely uniquely determined and odd under reflection, while at zero mass the shift vanishes. The final shift also precedes a fresh Gaussian, so $X_K=0$ has probability zero. Recursion (4) gives the asserted oddness almost surely, $q_0^*=0$, and $q_K^*=1$.

We justify differentiation in the multiplier, including right derivatives at zero. If $\lambda^{(m)}\to\lambda$ in the orthant, then the corresponding $U_i^{(m)}-U_i$ converge uniformly to zero, by backward induction. Changing a multiplier by $d$ in a maximand changes its value by at most $3|d|/2$ for a fixed 1-Lipschitz $H$, and all other changes cost at most the sup norm of the change in $H$. Couple the forward states by the same $G_j$. Inductively $X_i^{(m)}\to X_i$ almost surely. At $\lambda_i>0$, any subsequential limit of the bounded optimal actions must maximize the limiting continuous objective at $X_i$, by the uniform convergence just proved. Almost sure uniqueness gives convergence of the actions. At $\lambda_i=0$ the shifts $\lambda_i^{(m)}A_i^{(m)}$ converge to zero directly. This proves the induction and gives $Y^{\lambda^{(m)}}\to Y^\lambda$ in $L^2$ by the terminal no-tie property. Conditional projections are contractions, so each conditional square norm converges as well.

For a feasible single-coordinate change $d$, compare $D(\lambda+d e_i)-D(\lambda)$ by using the old optimizer in the new objective and the new optimizer in the old objective. The difference lies between $d(q_i^\lambda-t_i)/2$ and $d(q_i^{\lambda+d e_i}-t_i)/2$, where the superscript denotes the optimizer used. The preceding continuity gives derivative $(q_i^\lambda-t_i)/2$ in the interior and the same right derivative on the boundary. Minimum optimality implies
$$
  q_i^*\ge t_i,\qquad \lambda_i(q_i^*-t_i)=0. \tag{7}
$$

It remains essential to prove equality at inactive coordinates. Mark the indices 0, $K$, and every $i$ with $\lambda_i>0$. Let $l<r'$ be successive marked indices. Conditional on $\mathcal H_l$, put $x=X_l+\lambda_l A_l$ at $l>0$, and $x=0$ at $l=0$. Through $r'$ the next state just adds Gaussian noise of total variance $V(t_{r'})-V(t_l)$ to $x$. By the Markov policy, $\mathbb E[Y\mid\mathcal H_{r'}]$ is a bounded Borel function of $X_{r'}$ (at $K$ it is the terminal sign). For $l<j<r'$, calculate the square of the conditional projection at $j$ by taking two copies of the endpoint state with common increments through $j$, independent increments thereafter. Given $\mathcal H_l$, their standardized noises have correlation
$$
             \rho=\frac{V(t_j)-V(t_l)}{V(t_{r'})-V(t_l)}.
$$
Let $(G,G')$ be jointly Gaussian with standard normal marginals and correlation $0\le\rho\le1$. For any $h$ square-integrable under the standard normal law,
$$
 \mathbb E[h(G)h(G')]\le(1-\rho)(\mathbb E h(G))^2+\rho\,\mathbb E h(G)^2.
 \tag{8}
$$
Indeed, expansion in orthonormal Hermite polynomials gives $\sum_{m\ge0} c_m^2\rho^m$, with $c_0=\mathbb E h$. The cross-moment identity follows by expanding $\mathbb E[e^{uG-u^2/2}e^{vG'-v^2/2}]=e^{\rho uv}$, then by $L^2$ density. Apply (8) conditionally to the endpoint function of $x+\sqrt{V(t_{r'})-V(t_l)}G$ and integrate over $\mathcal H_l$. By the tower property,
$$
 q_j^*\le(1-\rho)q_l^*+\rho q_{r'}^*
       =t_l+\rho(t_{r'}-t_l)\le t_j.
$$
The marked endpoint identities come from (7) and the endpoint values. The last inequality is convexity of $V$. Together with (7) this proves the moment equalities in (6). Plug them into (2) to obtain the energy identity.

For any $t\in[t_j,t_{j+1}]$, monotonicity of the Brownian conditional square norm puts $\mathbb E M_t(Y)^2$ between $t_j$ and $t_{j+1}$. Inserting $Y$ into (1) and using (5) proves the grid bounds
$$
 \mathrm{ALG}_\xi\le D_K\le P(\mu)+\frac{B(\mu)}{2K}
       \qquad(\mu\in\mathscr L_\xi). \tag{9}
$$
There is no uniform bound on $B(\mu)$ assumed for near-minimizers. Fixing any near-minimizer first in the upper bound shows $D_K\to\mathrm{ALG}_\xi$. *Added for this submission:* the theorem uses only the lower half of (9), which is (5); the upper half, which needs (1) on the whole class, shows that the grid value is sharp.

## 4. Smoothing and the loss of one field update

Fix $K$ and the terminal sign $Y(G_1,\ldots,G_K)$ in (6). Take a smooth odd $g:\mathbb R^K\to[-1,1]$ close to $Y$ in Gaussian $L^2$, with bounded first and second derivatives. Such $g$ can have a finite specification. Approximate $Y$ first by a function bounded by one, piecewise constant with rational values on finitely many rational rectangles, zero outside a large box. These are dense for bounded targets in Gaussian $L^2$ by simple-function approximation on the generating algebra. Symmetrize by $(h(x)-h(-x))/2$. Smooth by $g(x)=\mathbb E h(\rho x+\sqrt{1-\rho^2}G')$ with $G'\sim N(0,I_K)$ and rational $0<\rho<1$ near one. The boundaries of the finitely many rectangles are Gaussian-null, so dominated convergence gives $L^2$ approximation to $h$. Gaussian convolution gives bounded derivatives at each fixed $\rho$ and preserves the range and oddness.

Use the conditional means and moments
$$
 g_j(x_{1:j})=\mathbb E\,g(x_{1:j},G_{j+1:K}),\qquad
 q_j=\mathbb E\,g_j(G_{1:j})^2,\quad q_0=0,\qquad
 d_j=V(q_j)-V(q_{j-1})\quad(1\le j<K). \tag{10}
$$
In particular $g_K=g$, and the corresponding mean at time zero vanishes. The $g_j$'s are smooth with bounded derivatives by differentiation under the integral. As the approximation improves, $q_j\to t_j$ for every $j$, by the contraction of conditional expectation and (6). Choose it fine enough that all $d_j>0$. For $j\le k$, the tower property gives $\mathbb E[g_jg_k]=q_j$ when evaluated on the nested coordinates of the same standard Gaussian vector.

Define the coefficient
$$
 C(g)=\sum_{j=1}^{K-1}\sqrt{d_j}\,\mathbb E[g(G)G_{j+1}]. \tag{11}
$$
The first Gaussian will be a seed at a variable. Its first incoming field is formed from the neighbors' first messages and supplies the *second* Gaussian at the variable. This explains the shift in (11), whose realization on the CSP is proved in §5.

At fixed $K$, (11) converges under smoothing to $\sum_{j=1}^{K-1}\sqrt{v_j}\mathbb E[YG_{j+1}]$. On the other hand, $D_K=\sum_{j=1}^{K}\sqrt{v_j}\mathbb E[YG_j]$. By Cauchy–Schwarz on the single Gaussian linear form representing their difference, its absolute value is at most
$$
 \|Y\|_2
 \left(v_1+\sum_{j=2}^K(\sqrt{v_j}-\sqrt{v_{j-1}})^2\right)^{1/2}
 \le \sqrt{v_K}\le\sqrt{\|\xi''\|_\infty/K}. \tag{12}
$$
The $v_j$ are nondecreasing by convexity of $V$ on the uniform grid, and $(\sqrt a-\sqrt b)^2\le a-b$ for $a\ge b\ge0$. The sum telescopes. Consequently for any $\tau>0$ a single choice of $g$ gives
$$
  |C(g)-D_K|\le\sqrt{\|\xi''\|_\infty/K}+\tau . \tag{13}
$$

**Remark (not needed for the theorem; it shows sharpness): near-minimizer estimate, including the pure quartic case.** For $\xi(t)=t^4$, any $\mu\in\mathscr L_\xi$, any $K\ge2$ and $\tau>0$, the construction satisfies
$$
 \left|C(g)-P(\mu)\right|\le
 \sqrt{12/K}+\tau+
 \max\left\{P(\mu)-\mathrm{ALG}_\xi,\ \frac{1}{2K}\int_0^1 12t^2\mu(t)\,dt\right\}.
 \tag{14}
$$
Indeed, (5) bounds $P(\mu)-D_K$ by $P(\mu)-\mathrm{ALG}_\xi$; (9) bounds $D_K-P(\mu)$ in the reverse direction. Equation (13) and $\xi''(t)=12t^2$ finish the proof. For the Boolean four-parity indicator $f(x)=(1+x_1x_2x_3x_4)/2$, the nonconstant covariance is $t^4/4$. For a positive multiple of $t^4$ replace $12t^2$ and $12$ by the corresponding $\xi''(t)$ and $\|\xi''\|_\infty$. These replacements yield the identical estimate for the full even mixture by (9) and (13).

In particular, given any minimizing sequence $\mu_k$, take $K_k\ge\max\{2,k(1+B(\mu_k))\}$ and $\tau_k=1/k$. The coefficients in (11) differ from $P(\mu_k)$ by $o(1)$. For each fixed $K_k$ one can also choose the bounded step regularization in (5) at the optimizing weights such that $|P(\mu_\eta)-D_{K_k}|<1/k$. The algorithm uses the grid weights via (3)–(4), or equivalently the masses of these disjoint regularizing intervals. This is a value approximation after optimization on a finite grid. The Hessians of an arbitrary minimizing sequence need not satisfy the pointwise normalization used in the posing paper.

## 5. Realization by message passing on the sparse instance

Fix $K$ and $g$ with all $d_j>0$. We show that the limiting mean satisfying fraction $p_\alpha$ of a local algorithm at fixed $\alpha$ obeys
$$
             \lim_{\alpha\to\infty}\sqrt\alpha\,[p_\alpha-\widehat f(\varnothing)]
                    = C(g). \tag{15}
$$
We work on the original independently sampled clauses. Independent signs at every position allow direct use of the local Poisson tree. The leave-one-clause calculation here adapts the finite-grid XOR calculation in §§3–4 of the accepted PC-5975 manuscript (*edited for this submission:* there, the conditional means of the sign of a Brownian endpoint on a fixed grid are run as messages on a Gallager XOR ensemble, and the first-order clause score pairs increments on adjacent grid intervals). The calculation below extends it to bounded smooth readouts of all grid increments, to every even predicate, and to the model with replacement and Poisson degrees. It follows the pattern of the posing paper's Gaussian state evolution (its Theorem 29; Theorem 4.3 of arXiv:2310.01563), which is not applied verbatim because the updates there have the form of a previsible coefficient times the latest field; (18) is proved directly. [Chen, Huang and Marwaha](https://arxiv.org/abs/2310.01563) · [Titov, PC-5975](https://github.com/DTitovAI/physics-commons-research/blob/c8415e9c12733cbe5a8b36a690ef9de824bc491d/pc-5975/proof.md)

**Updates.** Write $f_a(x)=f(e_{a,1}x_1,\ldots,e_{a,r}x_r)$ in its multilinear extension, with the signs $e_{a,i}$ carried by the ordered positions. In a clause with distinct vertices let $D_{v;a} f_a$ be the derivative with respect to the input at the position occupied by vertex $v$. Its argument in that position is irrelevant. Clauses with a repeated variable can be discarded by the updates and still counted in the output score. Such clauses have probability $O_r(1/n)$ at a uniform root and are absent in its limiting tree.

At each vertex $v$ draw $S_v\sim N(0,1)$, independently. For each incident factor $a$, initialize $H_{v\to a}^0=0$, $Z_{v\to a}^1=g_1(S_v)$. For $j=1,\ldots,K-1$, set
$$
 \begin{split}
 H_{v\to a}^j
 &=\alpha^{-1/2}\sum_{b\in\partial v\setminus\{a\}}
              D_{v;b} f_b(\boldsymbol Z_{\partial b\to b}^{\,j}),\\
 U_{v\to a}^{j+1}&=(H_{v\to a}^j-H_{v\to a}^{j-1})/\sqrt{d_j},\\
 Z_{v\to a}^{j+1}&=g_{j+1}(S_v,U_{v\to a}^{2},\ldots,U_{v\to a}^{j+1}).
 \end{split} \tag{16}
$$
The bold argument collects the directed messages in clause order. Form $H_v^j$ by including all incident clauses in the same sum, still using directed incoming messages, and set $H_v^0=0$. Define the readout on cumulative fields by
$$
 F(s,y_1,\ldots,y_{K-1})=
  g\!\left(s,\frac{y_1-y_0}{\sqrt{d_1}},\ldots,
            \frac{y_{K-1}-y_{K-2}}{\sqrt{d_{K-1}}}\right),
       \qquad y_0=0. \tag{17}
$$
At each vertex round $F(S_v,H_v^1,\ldots,H_v^{K-1})$ independently to a sign with this conditional mean. All magnetizations lie in $[-1,1]$. For fixed $K,g$, $F$ has globally bounded first and second derivatives.

**Local limit at fixed density.** At a uniform clause, in the limit its $r$ endpoints have independent descendant trees. At an endpoint reached along a parent clause, the counts of other incident factors in each of the $r$ positions are independent $\operatorname{Pois}(\alpha)$. Each such factor has $r-1$ fresh variable descendants with this same offspring rule. A uniform variable has this offspring rule at its root as well. All literal signs and vertex seeds are fresh and independent, except when the same factor or vertex is used again in the computation. To see the local limit, expose any fixed number of generations, stopping after $T$ exposed vertices and factors. Among unexposed ordered clauses the probabilities of specified single-position hits at a fixed finite set of vertices are $1/n+O_T(n^{-2})$ each, and multiple hits have probability $O_T(n^{-2})$ per clause. Counts of finitely many rare types in $\lfloor\alpha n\rfloor-O(T)$ independent tuples converge jointly to independent Poisson counts. Conditioning previously unexposed tuples to avoid a finite explored set replaces denominators by $n-O(T)$ with the same limits. Each newly exposed free index hits a discovered vertex with probability $O_{T,r}(1/n)$. This proves convergence up to the stopping rule by finite exploration. The limiting finite-depth tree has finitely many vertices almost surely, so letting $T$ increase removes the stopping rule. The argument with two uniform roots yields two independent limiting trees. Independent signs and vertex random marks can be coupled identically whenever finite neighborhood types match.

The algorithm has fixed radius, and a rounded clause score is bounded. Thus its expected fraction tends to the mean root score $p_\alpha$ on this tree. Applying the two-root result to the second moment gives convergence in probability to $p_\alpha$. For two instances sharing a fraction $t$ of clauses use the same exploration in their union, with shared and two private factor types of densities $t\alpha,(1-t)\alpha,(1-t)\alpha$. The two copies at a vertex may use the same or independent random marks, with the resulting pairs independent across distinct vertices. The product of the two output spins at a uniform vertex is a bounded function of this marked finite-radius neighborhood. The two-vertex second moment again factorizes in the limit. Hence their empirical overlap concentrates around its mean, for each $t\in[0,1]$, including over the algorithm randomness. *Added for this submission:* for randomized algorithms the posing paper asks that the w.h.p. statement and the expectation in its overlap condition also vary over the internal randomness (published version, after Definition 4), which is what was just shown; its arXiv version says "both w.h.p. and in the expectation". The averaged form holds as well: averaged over the random marks, the product of the two output spins at a vertex is still a bounded function of the finite-radius neighborhood, so the same two-vertex argument applies.

**Gaussian fields at high density.** On a variable subtree with the parent factor omitted, write $H^j,Z^j$ for its directed fields and messages. The law of this subtree does not depend on the position of the parent incidence. We prove by induction that as $\alpha\to\infty$,
$$
 (S_v,H^1,\ldots,H^k)\ \Longrightarrow\
 (G_1,L_1,\ldots,L_k),\quad L_j=\sum_{h=1}^j\sqrt{d_h}\,G_{h+1}
 \qquad(1\le k<K). \tag{18}
$$
Indeed, consider together the first $k$ fields at a variable. The contribution from position $i$ to this vector in (16) is a sum of a $\operatorname{Pois}(\alpha)$ number of independent identically distributed branch vectors, divided by $\sqrt\alpha$. The total is the sum of these contributions over the $r$ positions. Each component at time $j\le k$ is $D_i f_e(\boldsymbol Z^j)$ on a fresh child factor with independent literal signs $e$, using $r-1$ independent descendant variable histories. Only the histories through $Z^k$, formed from fields up to $k-1$, are required. The mean of the vector is zero by the sign at position $i$. Its components are uniformly bounded in $\alpha$ since $Z^j\in[-1,1]$. For $s,j\le k$, the sum of its unscaled second moments over the $r$ positions is exactly
$$
 \begin{aligned}
 \sum_i \mathbb E\,[D_i f_e(\boldsymbol Z^s)D_i f_e(\boldsymbol Z^j)]
 &=\sum_i\sum_{A\ni i}\widehat f(A)^2
                  \big(\mathbb E[Z^sZ^j]\big)^{|A|-1}\\
 &=V(\mathbb E[Z^sZ^j]). \tag{19}
 \end{aligned}
$$
Indeed for fixed inputs $x,z$,
$$
  \mathbb E_e[D_i f_e(x)D_i f_e(z)]
   =\sum_{A\ni i}\widehat f(A)^2\prod_{h\in A\setminus\{i\}}x_h z_h.
$$
The two derivatives share the literal signs. Their sign product has zero mean for unequal Fourier subsets and mean one for equal subsets. The remaining products factor across different descendant variables. For $k=1$, $\mathbb E[(Z^1)^2]=q_1$. At the induction step (16), the induction hypothesis and bounded continuity give $\mathbb E[Z^sZ^j]\to q_{\min(s,j)}$ from (10). The independent Poisson sums converge jointly to a centered Gaussian with covariance $V(q_{\min(s,j)})$. Explicitly, for any fixed vector $u$ the log characteristic exponent is $\sum_i\alpha(\mathbb E e^{\mathrm i u\cdot D_i/\sqrt\alpha}-1)$, with $D_i$ the branch vector. Its quadratic term is minus one half the quadratic form from (19), and the uniform boundedness gives an $O_{u,K,f}(\alpha^{-1/2})$ remainder. The covariance limit is exactly that of $(L_j)_{j\le k}$. The variable's own seed is independent of all its descendant branches. This proves (18).

**Response of one clause.** On the limiting tree root at a clause $a$. For brevity write its ordered endpoints as $i=1,\ldots,r$, and set $y_i=(H_{i\to a}^j)_{j<K,\,j\ge1}$, $x_i=F(S_i,y_i)$, and $z_i^j=Z_{i\to a}^j$. These $r$ complete histories are independent with the common cavity law, independent also of the root signs. The full field satisfies the exact identity
$$
 H_i^j=H_{i\to a}^j+\alpha^{-1/2}D_i f_a(\boldsymbol z^j).
$$
Conditional on the signed instance and the pre-rounding random marks, independent rounding makes the expected clause value equal to the multilinear $f_a$ on those readouts. Taylor-expand this function of the $r$ field vectors at the omitted-clause values. With $\partial_jF$ denoting differentiation in cumulative field $y_j$, the resulting conditional mean before averaging histories and signs is
$$
 f_a(\boldsymbol x)+\alpha^{-1/2}\sum_{i,j}
       D_i f_a(\boldsymbol x)\,\partial_j F(S_i,y_i)\,
       D_i f_a(\boldsymbol z^j)+O_{K,g,f}(\alpha^{-1}).
 \tag{20}
$$
All shifts are uniformly $O_f(\alpha^{-1/2})$. The second derivatives of the composition are uniformly bounded since $F$ has bounded derivatives and range in the cube, and $f_a$ is a fixed multilinear polynomial there.

Averaging over the root signs gives $\mathbb E f_a(\boldsymbol x)=\widehat f(\varnothing)$. For each summand in (20), $\partial_j F(S_i,y_i)$ is independent of the histories of all the other endpoints. Both clause derivatives omit endpoint $i$. Orthogonality in the root signs and independence of the other endpoints therefore give, after summing over $i$,
$$
       \mathbb E[\partial_j F(S_v,y_v)]\, V(\mathbb E[x_v z_v^j]).
 \tag{21}
$$
In (21), $v$ denotes one omitted-clause variable. By (18) and bounded continuity, $\mathbb E[x_v z_v^j]\to\mathbb E[g(G)g_j(G_{1:j})]=q_j$, and the derivative expectation tends to $\mathbb E[\partial_j F(G_1,L)]$ with $L=(L_1,\ldots,L_{K-1})$. Summing (21) over $j$ and using Gaussian integration by parts yields
$$
 \begin{aligned}
 \lim_{\alpha\to\infty}\sqrt\alpha\,(p_\alpha-\widehat f(\varnothing))
 &=\sum_{j=1}^{K-1}V(q_j)\mathbb E[\partial_j F(G_1,L)]\\
 &=\mathbb E[F(G_1,L)L_{K-1}]
 =\sum_{j=1}^{K-1}\sqrt{d_j}\,\mathbb E[g(G)G_{j+1}].
 \end{aligned}
$$
Indeed $\operatorname{Cov}(L_j,L_{K-1})=V(q_j)$, with $G_1$ independent of $L$. This proves (15) with the density normalization in the theorem.

## 6. Finite choices and the order of the limits

Choose $K$ large enough that $\sqrt{\|\xi''\|_\infty/K}<\epsilon/5$, then choose the fixed smooth readout so that the smoothing tolerance in (13) is $<\epsilon/5$. Equations (5) and (13) give $C(g)>\mathrm{ALG}_\xi-2\epsilon/5$. By (15), some $\alpha_0$ works for every real $\alpha\ge\alpha_0$ with $\sqrt\alpha(p_\alpha-\widehat f(\varnothing))>\mathrm{ALG}_\xi-3\epsilon/5$. For each such fixed $\alpha$, the finite-instance fraction converges in probability to $p_\alpha$. This leaves a strictly positive margin before the requested threshold. For the sequence in (14), (15) gives for each $k$ a density threshold $\alpha_k$ such that the limiting mean coefficient differs from $C(g_k)$ by less than $1/k$ at every $\alpha\ge\alpha_k$. This is the large-density uniformity needed after choosing the grid and smoothing.

The real-valued update maps admit finite algorithmic implementations if required. The rational rectangles and smoothing in §4 give $g$ and each $g_j$ by a finite linear combination of products of Gaussian interval probabilities. The $q_j$ are integrals of bounded computable functions against a fixed-dimensional Gaussian with explicit tails. They and the positive $d_j$ can be approximated to arbitrary precision. One can select the rule by a terminating offline search depending only on $f,\epsilon$. The preceding coercive lower bound confines the grid minimum to $0\le\lambda_i\le 2D(0)/(1-t_i)$, where $D(0)=\mathbb E|S|=\sqrt{2V(1)/\pi}$. Use any enclosing rational box. The slopes in (2) bound the variation of $D$ by half the $\ell^1$ distance between multipliers. Thus a rational mesh of the box approximates $D_K$. At each mesh point (3) uses Gaussian expectations of 1-Lipschitz functions of at most linear growth, and maxima of functions that are $2\lambda_i$-Lipschitz on the compact action interval. Truncate Gaussian tails, use a rational quadrature mesh and action mesh, and propagate sup norm errors through these nonexpansive operators. A linear growth bound follows inductively from $U_K(x)=|x|$ by adding at most $\lambda_i+\sqrt{v_{i+1}}\mathbb E|G|$ to the constant at each stage. Alternatively for the Gaussian tails one can freeze each integration variable at the truncation boundary, with error bounded by its expected excess times the Lipschitz constant, uniformly in the state. These bounds give approximations of $D_K$ with arbitrarily small certified error. Enumerate finite rational readouts as in §4 and dovetail accuracy levels for testing the strict inequalities $d_j>0$ and $|C(g)-D_K|<\sqrt{v_K}+\tau$. The expectations in (10) and (11) can likewise be bounded by truncation and quadrature, using the explicit smoothed rectangles. Equations (10)–(12) with smoothing tolerance $\tau/2$ guarantee that the search terminates. Choose $\tau<\epsilon/5$ for the theorem. The resulting finite description can be fixed for every instance.

At fixed $\alpha,K,g$, approximate the finitely many constants, seeds, functions, and comparisons by increasing precision, with outputs constrained to $[-1,1]$ before rounding. For example truncate and quantize seeds, approximate smooth functions on expanding boxes, clip their results, and use the vertex uniform for rounding. On each finite marked limiting tree the fields converge by continuity and finite induction, and the rounding uniforms hit their limiting thresholds with probability zero. The bounded clause scores then converge in expectation. Choose a fixed precision with loss $<\epsilon/(5\sqrt\alpha)$ before taking $n\to\infty$. The same locality and concentration proof applies. Each round can compute all outgoing cavity sums at a vertex by subtracting a single summand from the full sum for each incident factor. This proves the theorem.

Finally, the even-predicate upper bound of Chen–Huang–Marwaha, Theorem 5 (from Jones–Marwaha–Sandhu–Shi, Corollary 6.10), applies to the overlap-concentrated circuits in the posing paper's Corollary 7. Applying the present lower bound and their upper bound with tolerances adding to $\epsilon$ gives its $\epsilon/\sqrt\alpha$ comparison under the same depth and architecture hypotheses. [Conference paper](https://doi.org/10.4230/LIPIcs.APPROX/RANDOM.2026.78) · [Random Max-CSPs Inherit Algorithmic Hardness from Spin Glasses](https://arxiv.org/abs/2210.03006)
