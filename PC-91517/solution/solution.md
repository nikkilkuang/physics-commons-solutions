# A mode-count lower bound for adaptive Gaussian tomography

## Statement

Let $D(\rho,\sigma)=\frac12\|\rho-\sigma\|_1$. In each round a protocol may apply a joint Gaussian measurement to a fresh batch of ordinary copies of the input state, with the batch size and measurement chosen using earlier classical data and private randomness. Let $N_\epsilon(n,E)$ be its minimum worst-case copy budget for achieving trace distance at most $\epsilon$ with probability at least $2/3$ on every $n$-mode Gaussian state of energy at most $E$ for $H=\frac12\sum_j(q_j^2+p_j^2)$, with $[q_j,p_k]=i\delta_{jk}$. Write $B=\log\log E$ with natural logarithms. For every fixed $0<\epsilon\le 1/12$, along every sequence with $n\to\infty,\ B/n^2\to\infty,\ \log B=o(n)$,
$$
                    N_\epsilon(n,E)\ \ge\ \frac{nB}{12}
$$
eventually. The input family used below consists of centered, generally mixed Gaussian states.

**Scope (added for this submission).** The hard inputs are mixed (centred Gaussian states with a single squeezed quadrature); whether the factor $n$ is needed for pure inputs is not addressed. The proof uses only $n\ge6$, $0<\epsilon\le1/12$ and the inequality $2^{-j}\log\lambda\ge28\log K+\log20$ at $j=\lfloor nB/(12m)\rfloor$, with $\lambda$, $m$ and $K$ as in §§1 and 4 for the budget $S=\lfloor nB/12\rfloor$ (a smaller budget only makes $K$ and $j$ smaller); see (17) and the end of §6. The sequence conditions $B/n^2\to\infty$ and $\log B=o(n)$ serve only to make this inequality hold eventually and to compare with the upper bound. The proof does not use the single-mode theorem of Chen, Gong, Ye and Zhang; it is self-contained.

The earlier adaptive energy lower bound is of order $B$ and follows from a single-mode input. The Gaussian upper bound at fixed error is of order $n^3+(n+\log B)B$. In the specified regime $n^3=o(nB)$ and $(\log B)B=o(nB)$, so the displayed result matches that upper bound up to constants. [Earlier lower bound and multimode question, Theorem 1.1 and p. 15](https://arxiv.org/abs/2607.12983v1) · [Upper bound, Theorem 3](https://arxiv.org/abs/2508.14979v2)

There is one unknown shear $\theta$. A target mode has a momentum displacement $Xa$, where $X$ is a fresh row of classical Gaussian variables on each copy and $a$ is an unknown vector of $n-1$ coefficients shared by all copies. The remaining modes record $X$. With fewer than half as many recent samples as coefficients, a change in the shear can be absorbed *exactly* in the recent data by changing $a$. Older Gaussian readouts limit the admissible size of this change. The proof bounds that size even for a seed entangled over many copies.

## 1. States and the precision required by trace distance

Covariances in this proof are ordinary variances, with vacuum covariance $I/2$. Let $d=n-1$, $n\ge 6$, and $\lambda=E/[100(n+1)]$. We only need $\lambda\ge1$. On a copy draw a row $X\sim N(0,\lambda I_d)$. Conditional on $X$, prepare a product as follows.

* The target mode is a pure Gaussian with Wigner coordinates
  $$
                    Q\sim N(0,\lambda),\qquad
                    P=\theta Q+Xa+\xi,\qquad
                    \xi\sim N(0,1/(4\lambda)).
  $$
  Start with position variance $\lambda$, apply the shear $p\mapsto p+\theta q$, and displace momentum by $Xa$.
* Spectator $j$ has Wigner coordinates $q_j=X_j+e_j,\ p_j=f_j$, with $e_j\sim N(0,1/(4\lambda))$ and $f_j\sim N(0,\lambda)$. This is a position-displaced pure squeezed state.

Here $Q,\xi,X,(e_j),(f_j)$ are mutually independent before the displayed linear combinations. The mixture of the prepared products over $X$ is a physical state $\rho_{\theta,a}$. It is Gaussian because its Wigner function is the density of a linear image of joint normal variables. The variables $Q,P$ are used as jointly drawn classical variables only to calculate Gaussian readout laws. Independent copies use independent draws of every variable, with the same $\theta,a$.

Write $\mathcal A=\{|\theta|\le4,\ \|a\|_2\le4\}$. The energy is
$$
   \frac12\left[\lambda(1+\theta^2+\|a\|_2^2+2d)+\frac{d+1}{4\lambda}\right]\le E
                  \qquad ((\theta,a)\in\mathcal A).                         \tag{1}
$$
To compare $\rho_{\theta,a}$ with $\rho_{\theta',a'}$, read the quadrature
$p-\theta q-\sum_j a_j q_j$. Its centered normal distribution has variance
$$
   \sigma_0^2=\frac{1+\|a\|_2^2}{4\lambda}
   \quad\text{and}\quad
   \sigma_1^2=\sigma_0^2+\lambda\big((\theta'-\theta)^2+\|a'-a\|_2^2\big)       \tag{2}
$$
on the two respective states. If $(\theta,a)\in\mathcal A$ and $|\theta'-\theta|\ge20/\lambda$, then $\sigma_1/\sigma_0\ge40/\sqrt{17}>8$. The interval $[-2\sigma_0,2\sigma_0]$ has probability at least $3/4$ under the first law by Chebyshev. Its probability under the second is at most $4\sigma_0/(\sqrt{2\pi}\sigma_1)<1/4$. Hence the trace distance exceeds or equals $1/2$.

Use independent priors $\theta\sim N(0,1)$ and $a\sim N(0,I_d/d)$. Their joint mass on $\mathcal A$ is at least $7/8$ by Markov's inequality for the two squared norms. A successful tomography protocol therefore gives a shear estimator with
$$
                    \Pr\{|\widehat\theta-\theta|<20/\lambda\}\ \ge\ 7/12.       \tag{3}
$$
Indeed, in a countable dense subset of $\mathcal A$, take the first state within $2\epsilon$ of the output, with a fixed default if the search has no match. This defines a measurable output map. The state family is trace-norm continuous. At fixed $X$ the target wave function is a fixed Gaussian multiplied by $\exp(i\theta q^2/2+i(Xa)q)$, so continuity follows by dominated convergence, first in $L^2$ and then in the mixture. On a valid input and successful tomography, a match exists. Its distance from the true state is at most $3\epsilon\le1/4$, so (2) gives (3). A protocol with budget $S$ on valid states may be capped unconditionally at $S$ with a default output on overrun.

## 2. A more informative experiment on one target mode per copy

For a batch of $k$ copies in the more informative experiment, the protocol chooses a pure, finite $k$-mode Gaussian seed $W$ using its previous history and private randomness. It then receives the $k\times d$ matrix $X$ and
$$
              Y=\binom{Q}{P}+W^{1/2}\zeta,\qquad \zeta\sim N(0,I_{2k}),         \tag{4}
$$
where the target variables are stacked in position-then-momentum order, and the noise is independent. The current $X$ is disclosed after the choice. The protocol may process or discard any part of the data.

To see the comparison, first take a finite general-dyne seed $\mathcal W$ on all the modes of all $k$ copies. On a Gaussian state with ordinary covariance $V$ and mean $b$ the readout is $N(b,V+\mathcal W)$. Conditional on $X$ the target and spectator inputs are independent, and all spectator covariances equal a fixed block $V_s$, independent of the labels. In target and spectator blocks the conditional target readout, given the spectator readout, has the target input covariance plus
$$
         W_*=\mathcal W_{tt}
                -\mathcal W_{ts}(V_s+\mathcal W_{ss})^{-1}\mathcal W_{st}.
$$
This is a physical seed. Add $V_s-i\Omega_s/2\succeq0$ in the spectator block of $\mathcal W+i\Omega/2\succeq0$ and take the Schur complement. Williamson decomposition then gives a pure $W\preceq W_*$ by replacing each symplectic eigenvalue by $1/2$. These choices can be made measurably, for instance using the pure part $W=\tfrac12 W_*^{1/2}|iW_*^{1/2}\Omega_t W_*^{1/2}|^{-1}W_*^{1/2}$. To verify the formula, set $M=W_*^{1/2}\Omega_t W_*^{1/2}$. The matrix $|iM|$ commutes with $M$, has square $-M^2$, and has the symplectic eigenvalues of $W_*$ as its eigenvalues, all at least $1/2$. Thus the displayed $W$ satisfies $W\Omega_t W=\Omega_t/4$ and $W\preceq W_*$. The seed depends on the chosen measurement and $V_s$ alone. After (4), draw the spectator readout with its known law given $X$, add an independent normal of covariance $W_*-W$ to $Y$, and add the conditional mean shift $\mathcal W_{ts}(V_s+\mathcal W_{ss})^{-1}$ times the centered spectator readout. This reproduces the entire original joint readout. Fixed Gaussian ancillas can be included among the spectator modes. The measurement convention and the fresh-batch model are given in §§4.2–4.3 of [Chen, Gong, Ye and Zhang](https://arxiv.org/abs/2607.12983v1).

The comparison includes ideal homodynes. In a Gaussian dilation, replace each final homodyne by reading its quadrature with added variance $\tau>0$ using a squeezed general-dyne seed of conjugate variance $1/(4\tau)$, discarding the conjugate readout. Before discarding ports the finite seed pulls back through the Gaussian unitary to a finite seed on input and ancillas. Unused ports can be read with any finite seed and discarded. For each fixed history, parameter and branch, the linearly independent raw quadrature rows have positive definite covariance, since the input-plus-ancilla covariance is positive definite. As $\tau\downarrow0$ the Gaussian densities converge pointwise to that normalized Gaussian density and hence converge in total variation by integrating their pointwise minima. Redundant coordinates and other classical processing are applied afterwards. This also covers mixed sets of homodyne and finite-seed ports. For a protocol capped at $S$, the total variation error is at most the sum, over at most $S$ nonempty stages, of the conditional kernel errors averaged over the **exact** history law. This follows by replacing the kernels from last to first. Dominated convergence, also averaged over the prior, gives vanishing error regardless of discontinuous choices at later stages. *Added for this submission, the same in formulas:* let $K_i$ and $K_i^\tau$ be the exact and the approximating kernels of stage $i$ given the history $h_{<i}$ before it, and let $H_i$ be the law of the transcript when stages $1,\ldots,i$ use the exact kernels and stages $i+1,\ldots,S$ the approximating ones, so that $H_S$ is the exact law and $H_0$ the approximating one. Consecutive hybrids have the same exact law of the first $i-1$ stages and the same kernels after stage $i$, so
$$
\|H_S-H_0\|_{\rm TV}\le\sum_{i=1}^{S}\|H_i-H_{i-1}\|_{\rm TV}
\le\sum_{i=1}^{S}\mathbb E_{h\sim H_S}\big\|K_i(\cdot\mid h_{<i})-K_i^\tau(\cdot\mid h_{<i})\big\|_{\rm TV}
\ \longrightarrow\ 0\qquad(\tau\downarrow0),
$$
because each expectand is at most one and tends to zero at every fixed history. This is for fixed parameters; the same holds after averaging over the prior. Null stages can be absorbed into classical processing. Thus a uniform upper bound on shear-estimation success in experiment (4) transfers to the full measurement class, including singular readouts.

## 3. The precision of an older joint readout

Let $U_\theta=\binom{I_k}{\theta I_k}$, $J=\binom{0}{I_k}$. Given $X,\theta,a$, (4) has mean $JXa$ and covariance
$$
                 D_\theta=\lambda U_\theta U_\theta^T+
                               (4\lambda)^{-1}JJ^T+W.                         \tag{5}
$$
For each chosen $W$ there is a list of $k$ real numbers $c_1,\ldots,c_k$, determined before the readout, such that
$$
       \min_\ell|\theta-c_\ell|\ge h>0
       \quad\Longrightarrow\quad
       \|D_\theta^{-1/2}J\|_{\rm op}^2
       \ \le\ \operatorname{tr}(J^TD_\theta^{-1}J)\ \le\ k/h.                 \tag{6}
$$

To prove this, write the covariance of the pure seed in the form
$$
 W=\begin{pmatrix} Z&ZT\\TZ&TZT+Z^{-1}/4\end{pmatrix},
               \qquad Z>0,\quad T=T^T .
$$
This follows by block multiplication in $W\Omega W=\Omega/4$. *Added for this submission:* with $Z=W_{qq}$, which is positive definite, and $T=Z^{-1}W_{qp}$, the position–position block of $W\Omega W=\Omega/4$ reads $ZW_{pq}=W_{qp}Z$, so $T=T^T$, and the position–momentum block reads $ZW_{pp}-W_{qp}W_{qp}=I/4$, so $W_{pp}=TZT+Z^{-1}/4$. This is the covariance form of the Siegel upper half-plane parametrisation of pure centred Gaussian states; §4.4 of [Chen, Gong, Ye and Zhang](https://arxiv.org/abs/2607.12983v1) recalls this parametrisation in its equivalent Siegel disk form. In a classical draw from the seed its momentum is $T$ times its position plus independent noise of covariance $Z^{-1}/4$. Conditional on the observed position of target plus seed, the target position has covariance $G^{-1}$, where $G=\lambda^{-1}I+Z^{-1}$. In the momentum readout the coefficient of this unobserved target position is $\theta I-T$. The conditional momentum covariance is therefore
$$
    C_\theta=(\theta I-T)G^{-1}(\theta I-T)+G/4,\qquad
                       J^TD_\theta^{-1}J=C_\theta^{-1}.                       \tag{7}
$$
For $A=\theta I-T+iG/2$, multiply out $C_\theta=AG^{-1}A^*$. Consequently $C_\theta^{-1}=-2\operatorname{Im} A^{-1}$, with $\operatorname{Im}M=(M-M^*)/(2i)$. Each eigenvalue of $T-iG/2$ has the form $c_\ell-i b_\ell$ with $b_\ell>0$, as follows by testing on a right eigenvector. The trace of the resolvent counts these eigenvalues with algebraic multiplicity, including for a defective matrix. It follows that
$$
       \operatorname{tr}C_\theta^{-1}
           =\sum_{\ell=1}^k\frac{2b_\ell}{(\theta-c_\ell)^2+b_\ell^2}.
$$
Each summand is at most $1/|\theta-c_\ell|$ away from its center. This proves (6) for every joint seed. Also, (5) implies $\|\sqrt\lambda D_\theta^{-1/2}U_\theta\|_{\rm op}\le1$.

## 4. Recent copies and a simultaneous probability bound

Fix any protocol in (4) with worst-case budget $S$, including a terminal scalar estimate. All probabilities below use the Gaussian prior of §1. Let
$$
      m=\lfloor d/2\rfloor,\qquad K=100(S+n+1)^2.
$$
The epoch of a decision made after consuming $s$ copies is $j=\lfloor s/m\rfloor$. At that decision call the completed batches whose start counts are at least $jm$ recent. They are a contiguous suffix of all consumed copies, of length $r\le s-jm<m$. A batch started before $jm$ that extends into this epoch is old in its entirety. These definitions require no upper bound on the batch size other than $S$.

Use the Wigner realization (4) and pre-draw $S$ independent rows $X_i$ and target positions $Q_i$. For any nonempty contiguous interval $I$ of $r\le m$ rows define $v_I=-X_I^+Q_I$, with $+$ the Moore–Penrose inverse. Almost surely $X_Iv_I=-Q_I$. For the empty interval put $v=0$. For a deterministic such interval,
$$
                   \mathbb E\|v_I\|_2^2=\frac{r}{d-r-1}\le2.                  \tag{8}
$$
Indeed, conditional on $X_I=\sqrt\lambda H$, averaging $Q_I$ gives $\operatorname{tr}\big[(HH^T)^{-1}\big]$, where $H$ has independent standard normal entries. Diagonal entry $i$ of $(HH^T)^{-1}$ is the reciprocal squared length of row $i$ projected orthogonally to the span of the other $r-1$ rows, by the scalar Schur complement. This squared length has a chi-squared law with $d-r+1$ degrees of freedom. Integrating its density gives reciprocal mean $1/(d-r-1)$. This proves (8) with $d\ge5$.

For each actual finite-seed readout put $z_i=D_\theta^{-1/2}(Y_i-JX_i a)$, now using $i$ to index batches and $X_i$ for that batch's design matrix. Conditional on $\theta,a$, past history, chosen seed and new $X_i$, it is a standard normal vector in $2k_i$ dimensions. Hence $\mathbb E\sum_i\|z_i\|_2^2\le2S$, by conditioning just before each readout. With probability at least $1-1/100$ the same realization satisfies
$$
 \begin{split}
    &|\theta|,\ \|a\|_2\le K,\qquad \|X_{1:S}\|_F\le\sqrt\lambda K,\\
    &\|v_I\|_2\le K\ \text{for every interval of length at most }m,\qquad
                                  \sum_i\|z_i\|_2^2\le K^2 . 
 \end{split}\tag{9}
$$
The union and Markov bounds give failure probability at most
$(2+Sd+2S^2+2S)/K^2$. In particular the interval bound applies even if the epoch's first batch was chosen using earlier outcomes.

At a nonterminal decision, take the list of centers in (6) for the batch about to be measured. At the terminal decision take the singleton list $\{\widehat\theta\}$. For $j\ge0$ define widths
$$
 w_0=K^{-10},\quad h_0=K^{-4}w_0,\qquad
 w_j=K^{-10}\sqrt{h_{j-1}/\lambda},\quad h_j=K^{-4}w_j\quad(j\ge1).          \tag{10}
$$
The $h_j$ are at most one and nonincreasing. For example, $u_j=\lambda h_j$ obeys $u_0=\lambda K^{-14},\ u_j=K^{-14}\sqrt{u_{j-1}}$, starting above its positive fixed point $K^{-28}$.

*Added for this submission (the terms used in §§4–5).* A *decision* is a point of a run at which the protocol, having consumed $s$ copies in total (the *count* of the decision), either chooses the next batch, that is its size $k\ge1$ and its seed $W$ in (4), or stops and outputs $\widehat\theta$ (the terminal decision). After null stages are removed a run has at most one decision at each count. The *centre list* $L$ of a decision is the list $c_1,\ldots,c_k$ of (6) for the chosen seed at a nonterminal decision and the singleton $\{\widehat\theta\}$ at the terminal decision; it is a function of the data seen before the decision and of the private randomness. A decision of epoch $j$ *hits its width* if $\operatorname{dist}(\theta,L)\le h_j$ and *misses* it otherwise.

We will bound the probability of *any* decision having a listed number within $h_j$ of $\theta$ in its epoch. For a fixed decision count $s\in\{0,\ldots,S\}$, consider just the histories reaching a decision at exactly $s$. There is at most one per run after removing null stages. In the analysis at this $s$, augment the transcript as follows.

* Keep the ordinary $X_i,Y_i$ for old batches.
* For recent batches keep the full $X_i,Q_i,P_i$ and the standard seed noise in (4). This determines all the outcomes seen by the protocol, and is used only for this probability calculation.
* Include the private randomness used to choose the measurements and the output, or fix it throughout.

For fixed augmented data $D$, the list $L(D)$ at this decision is determined. The batch sizes, the boundary between old and recent copies, and the criterion that the path reaches $s$ are also determined. Let $g_D(\theta,a)$ denote the joint density of parameters and these data on paths reaching $s$. Take a disjoint union over the sequences of batch sizes, with Lebesgue measure for the normal variables and the parameter-independent law for coins. Write $\phi_C$ for a centered normal density of covariance $C$, and $\pi$ for the prior density. On each component the sequential sampling law gives
$$
 g_D(\theta,a)=b(D)\,\pi(\theta,a)
   \prod_{i\ {\rm old}}\phi_{D_{\theta,i}}(Y_i-JX_i a)
   \prod_{i\ {\rm recent}}\phi_{I_{k_i}/(4\lambda)}(P_i-\theta Q_i-X_i a).
$$
Here $D_{\theta,i}$ is (5) evaluated at the seed determined by the data before batch $i$. The factor $b(D)$ contains the design densities, the recent position and seed-noise densities, and the indicators of the decisions on this path. It is parameter independent. *Added for this submission, written out:* on the component with batch sizes $k_1,\ldots,k_N$, $k_1+\cdots+k_N=s$, and fixed coins,
$$
b(D)=\prod_{i=1}^{N}\mathbf 1\{\kappa_i(D_{<i})=k_i\}\ \prod_{i=1}^{N}\phi_{\lambda I_{k_id}}(X_i)\prod_{i\ {\rm recent}}\phi_{\lambda I_{k_i}}(Q_i)\,\phi_{I_{2k_i}}(\zeta_i),
$$
where $D_{<i}$ is the part of $D$ before batch $i$, $\kappa_i(D_{<i})$ is the size of batch $i$ chosen at the decision at count $k_1+\cdots+k_{i-1}$ (a function of the outcomes seen there, which are functions of $D_{<i}$), $X_i$ is read as the vector of its $k_id$ entries, and $\zeta_i$ is the standard seed noise of (4) of a recent batch. The seeds, chosen as functions of $D_{<i}$, enter $g_D$ only through $D_{\theta,i}$ for old batches and through the outcomes $Y_i$ that (4) computes from $Q_i,P_i,\zeta_i$ for recent ones. This is an unnormalized path density on the component. One can generate it by switching from ordinary data to augmented data the first time the start count reaches or exceeds $jm$.

For this fixed $D$ write $v=-X_{\rm rec}^+Q_{\rm rec}$. The parameter translation
$$
                    (\theta,a)\longmapsto(\theta+t,\ a+t v)                    \tag{11}
$$
preserves the conditional momentum density factors of *all* the recent batches, for every real $t$. Their residual vector $P_{\rm rec}-\theta Q_{\rm rec}-X_{\rm rec}a$ is invariant by $Q_{\rm rec}+X_{\rm rec}v=0$. Both the shear translation and its compensating change of $a$ use the same $v$ for the entire suffix.

## 5. Likelihood comparison for old data and the first successful placement

At a reference point $(\theta,a,D)$, assume $|\theta|,\|a\|,\|v\|\le K$, that the observed old covariate matrices have norm at most $\sqrt\lambda K$, and that the old standardized residuals have norm at most $K$. Suppose every old decision missed its width, meaning that all its listed centers were at distance greater than the corresponding $h$ from $\theta$. Then
$$
       g_D(\theta+t,a+t v)\ \ge\ e^{-1}g_D(\theta,a)
                              \qquad\text{for every } |t|\le w_j.              \tag{12}
$$
All assumptions here can be checked from the particular augmented transcript and parameters. In epoch zero there are no old batches.

For $j\ge1$, every old batch started in epoch at most $j-1$. Its centers are thus at least $h_{j-1}$ away from the reference $\theta$. Use (5) and (6) at this reference point and put $b=|t|\sqrt{\lambda k/h_{j-1}}$ for this batch. The relative covariance perturbation satisfies
$$
 \left\|D_\theta^{-1/2}(D_{\theta+t}-D_\theta)D_\theta^{-1/2}\right\|_{\rm op}
    \le 2b+b^2\le 3K^{-9}.                                                     \tag{13}
$$
This follows by expanding $U_{\theta+t}=U_\theta+tJ$ and using the two operator bounds at the end of §3. Here $b\le K^{-10}\sqrt{k}\le K^{-9}$. The norm of the standardized mean change is bounded by
$$
                \|tD_\theta^{-1/2}JX_i v\|
                   \le |t|\sqrt{k/h_{j-1}}\,\sqrt\lambda K^2
                   \le K^{-7}.                                                 \tag{14}
$$
These estimates use the distance to the centers only at the reference $\theta$.

For detail, let $H$ be the relative perturbation in (13), $r_H=\|H\|_{\rm op}\le 1/2$, $e$ the mean change in (14), and $z$ the old standardized residual. The absolute log density ratio for this readout is at most
$$
       2k r_H+r_H\|z\|^2+2\|z\|\|e\|+\|e\|^2 .
$$
Use $|\log\det(I+H)|\le 2(2k)r_H$, $\|(I+H)^{-1}-I\|\le2r_H$ and expand the new quadratic form in $z-e$. This bound is at most $12K^{-6}$ per old batch using $k\le K,\|z\|\le K$. The old $X_i$ densities do not change. The absolute change of the log prior is at most
$$
 |t|(|\theta|+d\|a\|\|v\|)+\tfrac12t^2(1+d\|v\|^2)\le 4K^{-7},
$$
since $d\le K$ and $w_j\le K^{-10}$. The total change in log density is at most $12S K^{-6}+4K^{-7}<1$ after using (11) for the recent factors. This proves (12), including the prior-only comparison when $j=0$.

Here is the probability implication of (12). For fixed $D$, integrate over reference parameters satisfying the local assumptions of (12) and $\operatorname{dist}(\theta,L(D))\le h_j$. Denote this set by $A_D$. Then
$$
 \begin{split}
 \int_{A_D}g_D(\theta,a)\,d\theta\,da
 &\le \frac{e}{2w_j}\int_{-w_j}^{w_j}\int_{A_D}
                         g_D(\theta+t,a+t v)\,d\theta\,da\,dt\\
 &\le \frac{e\,|L(D)|h_j}{w_j}\int g_D(\theta',a')\,d\theta'\,da'.
 \end{split}\tag{15}
$$
For fixed $D,t$, (11) is a translation of Jacobian one. For fixed $\theta',a'$ after this change of variables, the admissible $t$'s satisfy $\operatorname{dist}(\theta'-t,L(D))\le h_j$. They occupy length at most $2|L(D)|h_j$. No assumption on the translated parameters, apart from the prior having full support, is needed.

On (9), a *first* hit at count $s$ satisfies the assumptions at all old batches and the local size bounds, so its reference parameters belong to $A_D$. Although (9) was defined on a common full realization, (15) only uses these measurable local consequences in the transcript at $s$. Integrate over $D$, then sum over $s$. The total mass of paths reaching each fixed $s$ is at most one and $|L(D)|\le S+1$. By (9), (10) and (15),
$$
       \Pr\{\text{some decision hits its width}\}
                \le \frac1{100} + e(S+1)^2 K^{-4}<\frac1{20}.                 \tag{16}
$$
A large entangled batch creates at most $k$ centers at the time its design is fixed and contributes one old likelihood when it lies before the recent suffix. No subdivision of that measurement into adaptive single-copy measurements is involved.

## 6. End of the proof

Suppose $S\le nB/12$. Since $m\ge n/3$ for $n\ge6$, the terminal decision is at epoch $j\le B/4$. Iterating (10) gives
$$
          \log(\lambda h_j)
             =2^{-j}\log\lambda-14\log K\sum_{\ell=0}^j 2^{-\ell}
             \ \ge\ 2^{-j}\log\lambda-28\log K.                              \tag{17}
$$
Here $\log\lambda=e^B-\log(100(n+1))$, while $\log K=O(\log(n+1)+\log(B+1))$ for this budget. Under the stated sequence assumptions the positive term on the right of (17) grows at least as $\tfrac12\exp((1-(\log 2)/4)B)$ eventually, uniformly for $j\le B/4$, and dominates $\log K$. In particular $h_j\ge20/\lambda$ at every possible terminal decision eventually. A shear estimate within $20/\lambda$ then hits its listed width. Inequality (16) contradicts (3), also after the finite-seed approximation in §2. This proves the stated copy lower bound.

The mode factor enters through the number of rows that (11) can compensate. The energy dependence enters through (6) and (13), which permit a likelihood comparison at width proportional to the square root of the preceding width divided by $\sqrt\lambda$, up to powers of the polynomial $K$. The bound concerns the full, possibly mixed input problem. The argument uses mixing in the hard family.
