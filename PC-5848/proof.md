# The $t_*^{-3}$ coefficients $\mathsf S_2,\mathsf V_2$ in Hintz's Theorem 13.5 vanish for every datum

**Physics Commons problem PC-5848.** This is the primary document of the submission. **[H]** is P. Hintz, *Nonlinear stability of subextremal Kerr black holes*, [arXiv:2606.28253v2](https://arxiv.org/abs/2606.28253), with its theorem numbers. The numbered sections (§§0–12.7) are copied verbatim from the write-up of the autonomous run, with its section, theorem and equation numbers, so that `log.md` and the reviews still match. Only the parts on which the claimed results depend are included; gaps in the numbering are parts that serve only results that are not claimed. Omissions and editorial changes are marked *[in italic square brackets]*. The unnumbered sections were written when this package was prepared. Checks named in the text ("check A4") are scripts in `verify/`; their output is `check_output.txt`.

**The question.** Take small vacuum data near a subextremal Kerr metric whose difference to the Kerr data has a partial expansion at spatial infinity with exponents in an index set $\mathcal E_0$, $\min\mathrm{Re}\,\mathcal E_0>1$. Theorem 13.5 of [H] says that the solution is $g=g_b+h$ with a final Kerr metric $g_b$ and
$$h=t_*^{-3}\big(h^{(-2)}_{b,\mathrm{s}2}(\mathsf S_2)+h^{(-2)}_{b,\mathrm{v}2}(\mathsf V_2)\big)+O(t_*^{-3-\epsilon_{\mathcal K}})\qquad\text{on compact subsets of space,}$$
and leaves open whether $(\mathsf S_2,\mathsf V_2)\neq0$ for generic data ([H, Remark 13.6]: "one can draw this conclusion only if $\mathsf S_2,\mathsf V_2\neq0$ generically; we do not attempt in this paper to determine whether or not this is so"). [H] gives only a sketch of the proof of Theorem 13.5, while its Theorem 13.1 (decay $t_*^{-2-\epsilon_{\mathcal K}}$ for a larger class of data) is fully proved there.

## What is claimed, and its status

| | Statement | Status |
|---|---|---|
| **Theorem A** (§§2, 4) | $\mathsf S_2=\mathsf V_2=0$ for every datum in the class of [H, Theorem 13.5]. So the combined leading tensor is never nonzero, and generic nonvanishing fails. | *Proved (pencil and paper), conditional on the conclusion of [H, Theorem 13.5]*, whose proof is only sketched in [H]. This cannot be avoided, because $\mathsf S_2,\mathsf V_2$ are defined by that theorem. The proof also uses the index sets at null infinity in [H, Definitions 5.3, 11.3], [H, Lemma 3.19], [H, Lemma 6.6] and [H, Proposition 8.14]. It uses only §§1, 3 and 4 below, and not [M]. |
| **Proposition 9.6** (§9.5) | The coefficient functions $\mathsf S_2(t_*),\mathsf V_2(t_*)$ in the description of the metric in the fully proved [H, Theorem 13.1] are $O(t_*^{-\min(2+z_0,4)+\delta})$, so their $t_*^{-3}$ coefficients vanish. | *Proved (pencil and paper)*, using [H, Theorem 13.1], the description of its solution in [H, Remark 13.4(1), (11.196b), (12.15)–(12.17)], [H, Propositions 6.15, 6.18, 8.9, 8.14] and [M, Proposition 7.1]. It uses Theorem B(a) and Lemma 9.2, which are proved in §§5–7 and §9.1 below. These proofs have been read only by AI agents. |
| **Theorem R** (section "Theorem R" below) | For data whose leading deviation from the Kerr data is $r^{-z_0}(\log r)^J$ with real $1<z_0<4$: for an open and dense set of data, the curvature scalar $\Psi$ and the metric modulo coordinate changes approach Kerr exactly like $t_*^{-(2+z_0)}(\log t_*)^J$ on compact sets. | *Proved (pencil and paper) in §§5–12.7 below.* The proof is long and has been read only by AI agents. It uses [H, Theorem 13.1], not Theorem 13.5, together with [H, §§6–8] and [M, Proposition 7.1]. For $z_0\ge3$ it also uses the index sets at null infinity in [H, Definitions 5.3, 11.3], and for $3<z_0<4$ also [H, Theorems 5.21, 5.23] and Steps 2 and 4 of the *proof* of [H, Theorem 13.1]. *Numerical evidence* in linear theory: see the section "Theorem R". |

"Proved in [H]" means proved there, with the companion papers and the mode stability results quoted in [H].

**Not determined:** the exact decay rate of $h$ itself in the generalized wave-map gauge of [H, Theorem 13.5], which is the gauge named in the problem. In that gauge only $h=O(t_*^{-3-\epsilon_{\mathcal K}})$ follows (Theorem A). Theorem R concerns $\Psi$ and $g$ modulo coordinate changes. It must not be read as a rate for $h$ in this gauge.

## Theorem R: the generic exact rate for $1<z_0<4$ (a summary of statements proved below)

*This section was written during preparation of this document. It summarises statements of the numbered sections and adds nothing to them.* Assume (S$_J$) of §0: the leading term of the data perturbation is $r^{-z_0}$ times a polynomial of degree $\le J$ in $\log r$ whose coefficients depend on the angles.

**Theorem R.** Let $1<z_0<4$ and assume (S$_J$). Let $N\ge3$ with $N+\epsilon_0>z_0$ ($N=3$ suffices for $z_0\le3$), and let $g$ be as in (H$_3$) for data in $\mathcal D_N$. Then there are five complex amplitudes $c_m$, $|m|\le2$. They are explicit functionals of the coefficient of $r^{-z_0}(\log r)^J$ in the data, and linear in it once it is expressed in the rest frame of the final black hole ((2.2), (8.6), (11.1)). For $z_0<3$ they are $c_m=\kappa_2(z_0)Q_{2m}$ as in (2.1). They have the following properties.

1. On compact subsets of $\{r\ge r_+-\epsilon_1\}$, for some $\eta>0$ and $c_m^j\in\mathbb C$ with $c_m^J=c_m$: $\ \Psi=t_*^{-2-z_0}\big(\sum_{j=0}^J(\log t_*)^j\sum_{|m|\le2}c_m^j\,\mathcal R_m(r)\,{}_2Y_{2m}(\theta,\varphi_*)+O(t_*^{-\eta})\big)$.
2. There is an open and dense set $\mathcal U\subset\mathcal D_N$, in the topology of the weighted spaces in (1.1) and defined by a condition on that coefficient only, such that $(c_m)\neq0$ for all data in $\mathcal U$.
3. For data in $\mathcal U$, $t_*^{-(2+z_0)}(\log t_*)^J$ is the exact rate of $\Psi$ on every shell $r_1\le r\le r_2$, $r_+<r_1<r_2$. It is also the exact rate at which $g$ approaches the Kerr family there:
   - There are a diffeomorphism $\Phi$ with $\Phi-\mathrm{id}=O(t_*^{-1-\nu})$ (any $\nu<\epsilon_{\mathcal K}$ can be prescribed) and stationary tensors $\mathfrak h_j$ with $\Phi^*g-g_b=t_*^{-2-z_0}\big(\sum_{j=0}^J(\log t_*)^j\mathfrak h_j+O(t_*^{-\eta})\big)$.
   - $\mathfrak h_J=h^{(-2)}_{b,\mathrm s2}(\mathsf S^\sharp)+h^{(-2)}_{b,\mathrm v2}(\mathsf V^\sharp)+\dot g_b(\beta^\sharp)$ is nonzero and not pure gauge. These are the tensors of the question, but with the power $t_*^{-(2+z_0)}$ instead of $t_*^{-3}$.
   - No coordinates and no other choice of the final Kerr metric give a faster approach (Corollary F(ii), (2.4), based on the curvature invariant $\mathcal I=\mathcal I_2^3-27\mathcal I_3^2$).

*Where this is stated and proved below:* for $z_0<3$ in Theorems B, C, Corollary D, Theorem E and Corollary F (§§2, 5–9; $J=0$) and Theorem G (§10; $J\ge0$); for $z_0=3$ in Theorem H(b),(c) (§11); for $3<z_0<4$ in Theorem L(b) (§12.7), which is stated for $z_0<5$, but only $z_0<4$ is claimed here (see "What is not claimed"). For $3<z_0<4$ the proof of Theorem L uses Lemma 12.1, the computation in the proof of Lemma 12.2 (for (12.21)), the identity in Step 1 of §12.3 (for (12.23)) and Step 3 of §12.3 (Kerr); these are included in §12. It does not use the case $z_0=4$ or the constancy of $\mathcal G_m$: the term $r^{-6}B_m(T)$ in Lemma 12.7(iii) is of lower order than $h_m$ when $w<6$. It does use the $\ell=2$ cancellation $A_{2m}=0$ in the proof of Lemma 12.7(ii), which is proved there.

*How the proof works, in brief.* Coefficients of $\Psi_0$ that are conserved along $\mathscr I^+$ carry the leading term of the data from spatial infinity to the light cone. Lemma 3.2 (for $z_0<3$) carries it to $r=0$, and the static Teukolsky operator of [M] carries it to the black hole. The metric statements use the zero energy states of [H, §§6–8].

The linear mechanism, conserved quantities at null infinity that fix the tail, is known from linear and scalar problems ([GK], [AAG16], [LO]). What the numbered sections add is its use for the full vacuum equations near subextremal Kerr in the class of [H].

*Numerical evidence (linear theory only; `verify/`, output in `check_output.txt`).* These runs evolve linear equations with no free parameter and compare the result with the predicted amplitude. They test the amplitude formula, not the nonlinear argument.
- `check_B5_rw_evolution.py`: the $\ell=2$ Regge–Wheeler equation on Schwarzschild ($\mathfrak m=1$) with data $\phi=A\,r^{1-z}$, $\phi_t=B\,r^{-z}$, against the prediction $\phi\to c_z r^3t^{-2-z}$, $c_z=\frac1{15}[(3-z)(z^2-1)A+z(z-2)B]$. The ratio to the prediction at $r=10$ is as follows.
  - $z=1.2$, $A=B=1$: $0.5131$, $0.8771$, $0.9518$ at $t=410$, $1610$, $4000$. The deviation decays like $1/t$: $t\,|\mathrm{ratio}-1|=199.68,\ 198.44,\ 197.90$ at $t=410,810,1610$.
  - $z=2$, $A=1$, $B=\frac12$: $1.0102$, $1.0025$, $1.0006$ at the same times.
  - $z=2.5$, $A=1$, $B=\frac12$: $0.9699$, $0.9926$ at $t=410$, $1610$. Later values are limited by round-off.
  - $z=3.5$, $A=1$, $B=0$: $1.0848$, $1.0431$, $1.0210$ at $t=410$, $810$, $1610$. Later values are dominated by round-off. For $z\ge3$ the run tests only the linear prediction.
- `check_C2_kerr_tail.py`: the $s=+2$ Teukolsky equation on Kerr with $\mathfrak a=0.9$, $m=2$, $\ell=2$ data, against $\kappa_2(z)Q\,\mathcal R_m\tau^{-2-z}$, at $r=4$.
  - $z=1.5$: ratio $0.98914-0.00978i$ at $\tau=400$ and $1.00067-0.00491i$ at $\tau=800$.
  - $z=2.5$: ratio $0.99354-0.00120i$ at $\tau=1600$ and $0.99871-0.00060i$ at $\tau=3200$.
  - At $r=1.25\,r_+$ and $r=10$ the same runs converge more slowly. At the last time the ratios there are $1.05258+0.03191i$ and $0.95452-0.00446i$ ($z=1.5$), and $1.01513+0.01075i$ and $0.98353-0.00055i$ ($z=2.5$).

---

## 0. Result in brief

*[Only the definition of (S$_J$) and (S) is copied from §0.]*

**The sharp rate.** Let $z_0:=\min\mathrm{Re}\,\mathcal E_0>1$. ($\mathcal E_0$ is taken to be invariant under complex conjugation. This is no restriction: the data are real, so only exponents in $\mathcal E_0\cap\overline{\mathcal E_0}$ occur.) Suppose that the leading exponent is real, that is,

> **(S$_J$)** the elements of $\mathcal E_0$ with real part $z_0$ are $(z_0,0),\dots,(z_0,J)$: the leading term of the data perturbation is $r^{-z_0}$ times a polynomial of degree $\le J$ in $\log r$ whose coefficients depend on the angles. The case $J=0$ (no logarithm) is called **(S)**. *[A pointer to a result that is not claimed is omitted here.]*

---

## 1. Setting and conventions

### 1.1 The source theorems

Fix subextremal $b_0=(\mathfrak m_0,\mathfrak a_0)$. Let $\mathcal E_0\subset\mathbb C\times\mathbb N_0$ be an index set with $\min\mathrm{Re}\,\mathcal E_0>1+\epsilon_0$, $\epsilon_0>0$, and $j\mathcal E_0\subset\mathcal E_0$ for $j\in\mathbb N$. For integers $N\ge3$ let $\mathcal D_N$ be the set of smooth vacuum data $(\gamma,k)$ on $\Sigma_{\rm IVP}=\{r\ge\mathfrak m_0\}$ with
$$\gamma-\gamma_{b_0}\in H_b^{\infty,(\mathcal E_0,N+\epsilon_0)},\qquad k-k_{b_0}\in H_b^{\infty,(\mathcal E_0+1,N+1+\epsilon_0)},\qquad\text{small in the corresponding } H_b^{d}\text{-norm.}\tag{1.1}$$
$\mathcal D_3$ is the class of [H, Theorem 13.1] and $\mathcal D_4\subset\mathcal D_3$ that of [H, Theorem 13.5]. (Theorem 13.1 applies to all $\mathcal D_N\subset\mathcal D_3$; for the additional information about $h$ at spatial infinity if $N\ge4$ see §12.7. Until then $N\in\{3,4\}$.) In both theorems the conclusion is: there are $b=(\mathfrak m,\mathfrak a)$ close to $b_0$ and a small boost parameter $\mathsf S$, and a metric
$$g=g_{b_0,b,-\mathsf S}+h,\quad g_{b_0,b,-\mathsf S}=(1-\chi_{\mathcal K})(\phi_{\mathsf S})_*g_{b_0}+\chi_{\mathcal K}g_b,\quad \mathrm{Ric}(g)=0,\tag{1.2}$$
attaining the data $(\phi_{\mathsf S})_*(\gamma,k)$ at $\phi_{\mathsf S}(\Sigma_{\rm IVP})$. Here $\chi_{\mathcal K}=1$ for $r\le t_*/4$ (large $t_*$), and $\phi_{\mathsf S}$ is an exact Lorentz boost near $I^0$. On the compactification $M$ with boundary faces $I^0$ (spacelike infinity), $\mathscr I^+$, $\iota^+$ (interior of the light cone at infinity, $0<r/t<1$) and $\mathcal K^+$ (spatially compact sets, $t_*\to\infty$), the tensor $h$ is partially polyhomogeneous, with the following orders.

**(H$_3$)**, the conclusion of [H, Theorem 13.1]:

1. at $I^0$: index set $\mathcal E_0$, remainder order $3+\epsilon_0$;
2. at $\mathscr I^+$: every component of $h$ in the frame of §1.3 has an index set with $\min\mathrm{Re}\ge1$, and remainder order $3+\epsilon_{\mathscr I}$;
3. at $\iota^+$: index set $\mathcal E_+$ with $(1,0),(1,1)\in\mathcal E_+$ and all other real parts $>1$; remainder order $3+\epsilon_+$;
4. at $\mathcal K^+$: order $\kappa:=2+\epsilon_{\mathcal K}>2$.

**(H$_4$)**, the conclusion of [H, Theorem 13.5]: the same with $4+\epsilon_\bullet$ in place of $3+\epsilon_\bullet$ in items 1–3, and at $\mathcal K^+$ the index set $(3,0)$ with remainder order $3+\epsilon_{\mathcal K}$; more precisely
$$h-t_*^{-3}\chi_{\mathcal K}\big(h^{(-2)}_{b,\mathrm s2}(\mathsf S_2)+h^{(-2)}_{b,\mathrm v2}(\mathsf V_2)\big)\ \text{ has order } 3+\epsilon_{\mathcal K}\text{ at }\mathcal K^+\text{ and unchanged orders elsewhere.}\tag{1.3}$$

As the data are real, only exponents in $\mathcal E_0\cap\overline{\mathcal E_0}$ occur, and we assume from now on that $\mathcal E_0=\overline{\mathcal E_0}$. We put $z_0:=\min\mathrm{Re}\,\mathcal E_0$. (If $z_0>N+\epsilon_0$ or $\mathcal E_0=\emptyset$, read $N+\epsilon_0$ instead of $z_0$ in the proofs, where (H$_N$) is the hypothesis in use: this is then the order of $h$ at $I^0$. The numbers $\min(2+z_0,5)=5$ for $N=3$ and $\min(2+z_0,6)=6$ for $N=4$ are not affected.)

(H$_4$) implies (H$_3$). *[Shortened during preparation; the original sentence lists which sections use which hypothesis.]* Theorem A uses (H$_4$) and the following finer form of item 2, which is part of the conclusion of both theorems ([H, Definitions 5.3 and 11.3]): $h_{00}$, $h_{0\bar b}$ and the spherical trace have an index set $\mathcal E_{\mathscr I}^{\mathcal C}$ with $\min\mathrm{Re}\,\mathcal E^{\mathcal C}_{\mathscr I}>1+2\gamma^\Upsilon>1$; the index sets of $h_{01}$ and $h_{1\bar b}$ also have real parts $>1$; the trace-free spherical part has the index set $\mathcal E_{\mathscr I}^{\mathcal C}\cup(1,0)$, i.e. *no logarithm at order 1*.

Theorem numbers are those of arXiv:2606.28253v2. The class of partially polyhomogeneous functions is [H, Definition 2.8].

### 1.2 How partial polyhomogeneity is used

By Sobolev embedding on b-spaces, all bounds below hold pointwise for the functions and all their b-derivatives.

* **(P1)** In the interior of a face $H$ with defining function $\rho_H$: $u=\sum\rho_H^z(\log\rho_H)^ju_{(z,j)}+O(\rho_H^{\alpha_H})$, the sum over $(z,j)\in\mathcal E_H$, $\mathrm{Re}\,z\le\alpha_H$, with smooth coefficients $u_{(z,j)}$ on $H$.
* **(P2)** The coefficients $u_{(z,j)}$ have expansions of the same type at $H\cap H'$, with the index set and remainder order belonging to $H'$; the iterated coefficients do not depend on the order in which the expansions are taken.
* **(P3)** "$u$ has order $\ge\beta$ at $H$" means that all coefficients at $H$ with $\mathrm{Re}\,z<\beta$ vanish and the remainder order is $\ge\beta$. If $u$ has order $\ge\beta$ at $H$ and order $\ge\beta'$ at $H'$, then near $H\cap H'$: $|u|\le C_\delta\,\rho_H^{\beta-\delta}\rho_{H'}^{\beta'-\delta}$ for every $\delta>0$. The loss $\delta$ at $H$ is not needed if the terms at $H$ with real part $\beta$ have no logarithm.

*Reason for (P3):* by [H, Definition 2.8] the remainder after subtraction of the terms at $H$ has order $\alpha_H$ at $H$ and still the index set and order of $u$ at $H'$, and each coefficient $u_{(z,j)}$ is a function on $H$ with the index set and order of $u$ at $H'$. By (P2) the vanishing of the coefficients of $u$ at $H'$ below $\beta'$ carries over to each $u_{(z,j)}$ and to the remainder.

*Order-$w$ part.* At $\iota^+$ (and at $I^0$) we expand under the scaling $(t,x)\mapsto\lambda(t,x)$, $\lambda\to\infty$. The order-$w$ part $u^{(w)}$ is the term of size $\lambda^{-w}$ times powers of $\log\lambda$; it is a function on the cone $\{0<r<t\}$ (on $\{r>|t|\}$ for $I^0$) which is *log-homogeneous*: $(S+w)^{J+1}u^{(w)}=0$ for some $J$, $S:=t\partial_t+r\partial_r$.

*Expansion at $\mathscr I^+$.* We write $u=\sum r^{-p}(\log r)^ju^{[p,j]}(t_*,\omega)+\dots$ as $r\to\infty$ with $t_*$ bounded, and $u\in\mathcal O[p]$ if $u$ has order $\ge p$ at $\mathscr I^+$.

### 1.3 Minkowski background, frames, curvature

For large $r$ let $t:=t_*+r$ and $\bar g:=-dt^2+dx^2=-dt_*^2-2dt_*dr+r^2\mathring g$, where $\mathring g$ is the metric of the unit sphere (and $\mathring{\mathrm{tr}}\,k:=\sum_ak(\underline e_a,\underline e_a)$ is the spherical trace, in the frame below). Null frame of $\bar g$:
$$\underline e_0=\tfrac12(\partial_t+\partial_r)=\tfrac12\partial_r|_{t_*},\quad \underline e_1=\tfrac12(\partial_t-\partial_r)=\partial_{t_*}-\tfrac12\partial_r|_{t_*},\quad \underline e_a=r^{-1}\hat e_a,\quad \bar g(\underline e_0,\underline e_1)=-\tfrac12 .$$
(Passing from the frame of [H], which is adapted to $x^0=t_*+2r_*$, to this one changes components by $O(r^{-1})$ multiples of one another and respects the index sets of §1.1.) In these coordinates Schwarzschild is $\bar g+\frac{2\mathfrak m}r dt_*^2$ for large $r$, and $g_b-(\bar g+\frac{2\mathfrak m}rdt_*^2)$ has order 2.

The Riemann tensor has the sign for which its linearisation at $\bar g$ is $D\mathrm{Riem}(h)_{\mu\nu\kappa\lambda}=\frac12(\partial_\nu\partial_\kappa h_{\mu\lambda}+\partial_\mu\partial_\lambda h_{\nu\kappa}-\partial_\mu\partial_\kappa h_{\nu\lambda}-\partial_\nu\partial_\lambda h_{\mu\kappa})$. For a null tetrad with $g(l,n)=-1$, $g(m,\bar m)=1$ and a vacuum metric:
$$\Psi_0=R(l,m,l,m),\ \Psi_1=R(l,n,l,m),\ \Psi_2=R(l,m,\bar m,n),\ \Psi_3=R(l,n,\bar m,n),\ \Psi_4=R(n,\bar m,n,\bar m).$$
For the flat tetrad $l=\partial_t+\partial_r=2\underline e_0$, $n=\underline e_1$, $m=(\hat e_\theta+i\hat e_\varphi)/(\sqrt2r)$ (here $\hat e_\theta,\hat e_\varphi$ orthonormal on $S^2$), and with $E_{ij}=R_{titj}$, $B_{ij}=\frac12\varepsilon_{jkl}R_{tikl}$ one has $\Psi_0=2(E-iB)_{ij}m^im^j$, where $m^i$ now denotes the unit vector $(\hat e_\theta+i\hat e_\varphi)/\sqrt2$. On functions of spin weight $s$, $\eth=\partial_\theta+\frac i{\sin\theta}\partial_\varphi-s\cot\theta$ and $\bar\eth=\partial_\theta-\frac i{\sin\theta}\partial_\varphi+s\cot\theta$.

A **flat Weyl field** is a tensor $F_{abcd}$ on a region of Minkowski space with the algebraic symmetries of a Weyl tensor and $\partial_{[e}F_{ab]cd}=0$ (hence $\partial^aF_{abcd}=0$ and $\Box F_{abcd}=0$ for Cartesian components). Always $\psi:=F(l,m,l,m)$.

I use the vacuum Newman–Penrose (NP) Bianchi equations in the form (standard definitions of the 12 spin coefficients; $D=\nabla_l$, $\Delta=\nabla_n$, $\delta=\nabla_m$)
$$\begin{aligned}
(5)\ &\Delta\Psi_0-\delta\Psi_1=(4\gamma-\mu)\Psi_0-2(2\tau+\beta)\Psi_1+3\sigma\Psi_2,\\
(6)\ &\Delta\Psi_1-\delta\Psi_2=\nu\Psi_0+2(\gamma-\mu)\Psi_1-3\tau\Psi_2+2\sigma\Psi_3,\\
(7)\ &\Delta\Psi_2-\delta\Psi_3=2\nu\Psi_1-3\mu\Psi_2+2(\beta-\tau)\Psi_3+\sigma\Psi_4,\\
(8)\ &\Delta\Psi_3-\delta\Psi_4=3\nu\Psi_2-2(\gamma+2\mu)\Psi_3+(4\beta-\tau)\Psi_4,
\end{aligned}\tag{1.4}$$
$$(1)\ D\Psi_1-\bar\delta\Psi_0=(\pi-4\alpha)\Psi_0+2(2\rho+\epsilon)\Psi_1-3\kappa\Psi_2$$
(the other equations along $l$ are listed in (1.7) and needed only in §§11, 12)
and the following **exact** consequence of the vacuum equations, valid for every vacuum metric and every null tetrad:
$$\begin{aligned}P_g\Psi_0:=\ &\big[(D-3\epsilon+\bar\epsilon-4\rho-\bar\rho)(\Delta-4\gamma+\mu)-(\delta+\bar\pi-\bar\alpha-3\beta-4\tau)(\bar\delta-4\alpha+\pi)-3\Psi_2+3(\sigma\lambda-\kappa\nu)\big]\Psi_0\\
=\ &4\sigma\bar\delta\Psi_1-4\kappa\Delta\Psi_1+\big[4\bar\delta\sigma-4\Delta\kappa+4\kappa(5\gamma+\bar\gamma-\bar\mu)-4\sigma(5\alpha-\bar\beta+\bar\tau)-10\Psi_1\big]\Psi_1 .\end{aligned}\tag{1.5}$$
(1.5) is the nonlinear version of Teukolsky's equation. (Campanelli and Lousto [CL] derive the corresponding equation for $\Psi_4$ to any order of perturbation theory.) It is obtained by applying the first bracket of the first product to (5) and the first bracket of the second product to (1), subtracting, and eliminating $D\sigma-\delta\kappa$ with the Ricci identities and $D\Psi_2,\delta\Psi_2$ with the Bianchi identities. *Every term on the right contains $\Psi_1$; so in a tetrad with $\Psi_1\equiv0$ the equation is exactly homogeneous, $P_g\Psi_0=0$.*

*Null rotations.* For $l=l'+\bar b\,m'+b\,\bar m'+|b|^2n'$, $m=m'+b\,n'$, $n=n'$:
$$\Psi_0=\Psi_0'+4b\Psi_1'+6b^2\Psi_2'+4b^3\Psi_3'+b^4\Psi_4',\qquad\Psi_1=\Psi_1'+3b\Psi_2'+3b^2\Psi_3'+b^3\Psi_4'.\tag{1.6}$$

*The other equations along $l$:*
$$\begin{aligned}
(2)\ &D\Psi_2-\bar\delta\Psi_1=-\lambda\Psi_0+2(\pi-\alpha)\Psi_1+3\rho\Psi_2-2\kappa\Psi_3,\\
(3)\ &D\Psi_3-\bar\delta\Psi_2=-2\lambda\Psi_1+3\pi\Psi_2+2(\rho-\epsilon)\Psi_3-\kappa\Psi_4,\\
(4)\ &D\Psi_4-\bar\delta\Psi_3=-3\lambda\Psi_2+2(2\pi+\alpha)\Psi_3+(\rho-4\epsilon)\Psi_4 .
\end{aligned}\tag{1.7}$$

All of (1.4), (1), (1.5), (1.6), (1.7) were verified numerically, with residuals below $10^{-43}$, on an algebraically general exact vacuum metric (Kasner) in a generic position-dependent null tetrad and in a tetrad with $\Psi_1=0$ (checks B1, B6), so the reader need not redo the algebra.

*[§1.4, a list of symbols with more than one meaning, is omitted.]*

---

## 2. Results

*[The first paragraph of §2, which lists where the theorems are stated, is omitted. Of the theorems of §2 only A–F are needed here.]*

**Theorem A.** Let $g$ be as in (H$_4$), the conclusion of [H, Theorem 13.5]. Then $\mathsf S_2=0$ and $\mathsf V_2=0$. Consequently $h$ has order $3+\epsilon_{\mathcal K}$ at $\mathcal K^+$: $h=O(t_*^{-3-\epsilon_{\mathcal K}})$ with all derivatives on spatially compact sets, for every datum in $\mathcal D_4$.

**The scalar $\Psi$.** Let $(l_b,n_b,m_b)$ be the principal null tetrad of the final Kerr metric $g_b$, normalised to be regular at the future event horizon: in ingoing Kerr coordinates $(v,r,\theta,\varphi_*)$, with $\Delta=r^2-2\mathfrak mr+\mathfrak a^2$, $\Sigma=r^2+\mathfrak a^2\cos^2\theta$ (write $\mathfrak a$ also for $|\mathfrak a|$),
$$l_b=2\partial_v+\frac{\Delta\partial_r+2\mathfrak a\,\partial_{\varphi_*}}{r^2+\mathfrak a^2},\quad n_b=-\frac{r^2+\mathfrak a^2}{2\Sigma}\partial_r,\quad m_b=\frac{i\mathfrak a\sin\theta\,\partial_v+\partial_\theta+\frac{i}{\sin\theta}\partial_{\varphi_*}}{\sqrt2\,(r+i\mathfrak a\cos\theta)} ,$$
where $\varphi_*$ is normalised by $\varphi_*-\varphi_{BL}\to0$ as $r\to\infty$. For a vacuum metric $g$ close to $g_b$ let $\mathbb T'[g]=(l',n',m')$ be the null tetrad of $g$ obtained from $(l_b,n_b,m_b)$ by the algebraic orthonormalisation of §5.1, and let $\mathbb T[g]=(l,n,m)$ be obtained from $\mathbb T'[g]$ by the small null rotation (1.6) for which
$$R_g(l,n,l,m)=0\qquad(\Psi_1=0;\text{ see §7.1}).$$
Put
$$\Psi=\Psi[g]:=R_g(l,m,l,m)\qquad(r\le ct_*,\ c>0\text{ small}).$$
At each point $\Psi$ is a smooth function of the 2-jet of $h=g-g_b$ which vanishes for $h=0$; its linearisation in $h$ is the (gauge-invariant) spin-2 Teukolsky scalar of $h$. The normalisation $\Psi_1=0$ makes the nonlinear Teukolsky equation for $\Psi$ homogeneous.

**Static profiles.** For $|m|\le2$ let $p_m$ be the polynomial of degree 4 with leading coefficient 1 given by $p_m=\Delta^2$ if $m\mathfrak a=0$ and $p_m\propto F\big(-4,1;-1+\tfrac{2i\mathfrak am}{r_+-r_-};\tfrac{r_+-r}{r_+-r_-}\big)$ otherwise, and $\mathcal R_m(r):=p_m(r)/(r^2+\mathfrak a^2)^2\to1$ $(r\to\infty)$. The functions $\mathcal R_m(r)\,{}_2Y_{2m}(\theta,\varphi_*)$ are the stationary solutions of the Teukolsky equation for $\Psi$ on $g_b$ which are smooth across the horizon and bounded at infinity (§7). They describe a Kerr black hole in a static quadrupolar tidal field.

**Theorem B.** Let $g$ be as in (H$_3$), the conclusion of [H, Theorem 13.1], and $z_0:=\min\mathrm{Re}\,\mathcal E_0$. There is $\epsilon_1>0$ such that on each compact subset of $\{r\geq r_+-\epsilon_1\}$:

(a) For every $\delta>0$, $|\Psi|\le C_\delta\,t_*^{-\min(2+z_0,5)+\delta}$, and the same holds for all $\partial_r,\partial_\omega,t_*\partial_{t_*}$-derivatives.

(b) Assume $z_0<3$ and (S). Then for some $\eta>0$
$$\Psi=t_*^{-2-z_0}\Big(\sum_{|m|\le2}c_m\,\mathcal R_m(r)\,{}_2Y_{2m}(\theta,\varphi_*)+O(t_*^{-\eta})\Big),\qquad c_m=\kappa_2(z_0)\,Q_{2m},\quad\kappa_2(z)=\tfrac{2^{2+z}(3-z)}{5}.\tag{2.1}$$
Here $Q_{2m}$ are the $\ell=2$ coefficients of the light-cone coefficient
$$Q(\omega)=\lim_{t\uparrow r}r^{2+z_0}\,F(l,m,l,m)(t,r\omega),$$
where $F$ is the flat Weyl field on $\{|x|>|t|\}$ generated by the leading ($r^{-z_0}$) coefficient of the initial data at spatial infinity, expressed in the rest frame of the final black hole (precisely: $F=\Lambda_*F_q$ in §8.1). Equivalently $\sum_mc_m\,{}_2Y_{2m}=2(E^0-iB^0)_{ij}m^im^j$ with the real symmetric trace-free matrices (angular brackets: mean over the unit sphere at $t=0$ in that frame)
$$E^0_{ij}=\big\langle\partial_tE_{ij}-(1+z_0)E_{ij}\big\rangle,\qquad B^0_{ij}=\big\langle\partial_tB_{ij}-(1+z_0)B_{ij}\big\rangle,\qquad (E,B)=\text{electric/magnetic parts of }F .\tag{2.2}$$

In terms of the leading coefficients of $\gamma$ and $k$ these matrices are given by the explicit formula (8.6). A third expression for the amplitudes is $c_m=\mathcal A_m[F]$ with the functional (11.1). It and (2.2) remain valid for $3\le z_0<5$ (§§11, 12). There is no degeneration at $z_0=3$, although $\kappa_2(3)=0$: for general data $Q$ diverges as $z_0\uparrow3$, while the product $\kappa_2(z_0)Q$ has a finite limit, which is generically nonzero.

Thus, at late times, the black hole sits in a tidal field $\mathcal E_{ij}(t)=E^0_{ij}t^{-2-z_0}$, $\mathcal B_{ij}(t)=B^0_{ij}t^{-2-z_0}$. For Schwarzschild ($\mathfrak a=0$): $\Psi\simeq2\,t_*^{-2-z_0}(1-\frac{2\mathfrak m}{r})^2(E^0-iB^0)_{ij}m^im^j$.

**Theorem C (genericity).** Let $N\ge3$, $1<z_0<3$, and assume (S). Give $\mathcal D_N$ the topology of the weighted spaces in (1.1) (the Fréchet topology of all $H_b^{s}$-norms, or that of a single $H^s_b$-norm with $s$ large). There is a subset $\mathcal U\subset\mathcal D_N$, defined by a condition on the leading coefficient of the data at spatial infinity only, which is open and dense, and such that $(c_m)_{|m|\le2}\ne0$ for all data in $\mathcal U$. Moreover, through every datum there is a 10-parameter family of data in which the complement of $\mathcal U$ is contained in the image of a 3-dimensional ball under a smooth map.

**Corollary D (sharp rate of $\Psi$; lower bound for $h$).** Under the assumptions of Theorem C, let the data lie in $\mathcal U$, and let $r_+<r_1<r_2$. There are $c,T>0$ with
$$c\,t_*^{-(2+z_0)}\le\sup_{r_1\le r\le r_2,\ \omega}|\Psi|\le c^{-1}t_*^{-(2+z_0)},\qquad \sup_{r_1\le r\le r_2,\ \omega}\ \sum_{|\alpha|\le2}|\partial^\alpha h|\ \ge\ c\,t_*^{-(2+z_0)}\qquad(t_*\ge T).$$

**Theorem E (the metric modulo gauge).** Let $g$ be as in (H$_3$), $z_0=\min\mathrm{Re}\,\mathcal E_0$, $R<\infty$. There is $\epsilon_1>0$ such that the following holds. All diffeomorphisms $\Phi$ below map $\{t_*\ge T,\ r_+-\epsilon_1\le r\le R\}$ (some $T$) onto its image and satisfy $\Phi-\mathrm{id}=O(t_*^{-1-\nu})$, where $\nu<\epsilon_{\mathcal K}$ can be prescribed; $O(\cdot)$ includes all derivatives along $t_*\partial_{t_*},\partial_r,\partial_\omega$.

(a) For every $\delta>0$ there is $\Phi$ with $\Phi^*g-g_b=O(t_*^{-\min(2+z_0,5)+\delta})$.

(b) Assume $z_0<3$ and (S). There are $\Phi$ and $\eta>0$ with
$$\Phi^*g-g_b=t_*^{-2-z_0}\big(\mathfrak h+O(t_*^{-\eta})\big),\qquad\mathfrak h=h^{(-2)}_{b,\mathrm s2}(\mathsf S^\sharp)+h^{(-2)}_{b,\mathrm v2}(\mathsf V^\sharp)+\dot g_b(\beta^\sharp).\tag{2.3}$$
Here $\dot g_b(\dot b)=\frac d{ds}g_{b+s\dot b}|_{s=0}$; $(\mathsf S^\sharp,\mathsf V^\sharp)\in\mathbf S_2\oplus\mathbf V_2\cong\mathbb R^{10}$ is the image of $(E^0,B^0)$ from (2.2) under a linear *isomorphism* depending only on $b$, and $\beta^\sharp\in\mathbb R^4$ depends linearly on $(E^0,B^0)$. The tensor $\mathfrak h$ is stationary, smooth across the event horizon, $D_{g_b}\mathrm{Ric}(\mathfrak h)=0$, its curvature tends to the constant tidal tensor $(E^0,B^0)$ as $r\to\infty$, its Teukolsky scalar is $\sum_mc_m\mathcal R_m\,{}_2Y_{2m}$, and its linearised mass and angular momentum (for $\mathfrak a\ne0$: the component along the axis) vanish, i.e. $\mathcal Q_\xi[\mathfrak h]=0$ in §9.2.

So for data in $\mathcal U$, $\mathfrak h\ne0$, and $\mathfrak h$ is not a pure gauge tensor. The combination of tensors in the question does occur in the asymptotics of $g$, and generically it is nonzero; but it comes with the rate $t_*^{-(2+z_0)}$, not $t_*^{-3}$.

**Corollary F (the rate is sharp in all coordinate systems and for all Kerr metrics).** For a vacuum metric let $\mathcal I:=\mathcal I_2^3-27\mathcal I_3^2$ with the scalar curvature invariants
$$\mathcal I_2=\Psi_0\Psi_4-4\Psi_1\Psi_3+3\Psi_2^2,\qquad\mathcal I_3=\Psi_0\Psi_2\Psi_4+2\Psi_1\Psi_2\Psi_3-\Psi_2^3-\Psi_0\Psi_3^2-\Psi_1^2\Psi_4 .$$
($\mathcal I$ does not depend on the null tetrad, up to complex conjugation if the orientation is reversed. It vanishes on every Kerr metric.) Let the assumptions of Theorem C hold, let the data lie in $\mathcal U$, and let $r_+<r_1<r_2$.

(i) With $\Phi$ as in Theorem E(b), $\mathcal I[g]\circ\Phi=t_*^{-2(2+z_0)}\big(\mathcal I^0(r,\omega)+O(t_*^{-\eta})\big)$ with a function $\mathcal I^0$ that does not vanish identically on $\{r_1\le r\le r_2\}$.

(ii) Let $\mathcal B$ be a compact set of subextremal Kerr parameters and $R'<\infty$. There are $c,T>0$ and for each $t\ge T$ a point $p(t)$ with $t_*=t$, $r_1\le r\le r_2$, such that
$$\sum_{|\alpha|\le2}\big|\partial^\alpha(\Phi'^*g-g_{b'})\big|(q)\ \ge\ c\,t^{-(2+z_0)}\tag{2.4}$$
for every $b'\in\mathcal B$, every point $q$ of the Kerr spacetime $(M_{b'},g_{b'})$ with $r_+(b')\le r(q)\le R'$ and every $C^3$-diffeomorphism $\Phi'$ from a neighbourhood of $q$ onto a neighbourhood of $p(t)$ with $\Phi'(q)=p(t)$. (Components and derivatives on $M_{b'}$ are taken in the Cartesian-type ingoing Kerr–Schild coordinates, which are regular at the horizon and on the axis.)

Hence, for $1<z_0<3$ and generic data, $t_*^{-(2+z_0)}$ is the exact rate at which $g$ approaches the family of Kerr metrics on compact sets: Theorem E(b) gives coordinates in which it is attained, and by (2.4) no coordinates and no other choice of the final Kerr metric give more.

*[The rest of §2 (a table of rates, including results that are not claimed) is omitted, except the following paragraph.]*

*Second proof of Theorem A.* (H$_4$) implies (H$_3$), so Theorem B(a) applies and gives $\Psi=o(t_*^{-3})$, since $\min(2+z_0,5)>3$. On the other hand (1.3) gives $\Psi=t_*^{-3}\,\mathsf T_0\big(h^{(-2)}_{b,\mathrm s2}(\mathsf S_2)+h^{(-2)}_{b,\mathrm v2}(\mathsf V_2)\big)+o(t_*^{-3})$, where $\mathsf T_0$, the linearised Teukolsky scalar on stationary tensors, is injective on the span of these tensors (Lemma 9.2). So $\mathsf S_2=\mathsf V_2=0$. The proof in §4 is independent of this: it uses the finer index sets of [H] at $\mathscr I^+$ (no logarithm at order 1), whereas §§5–7 use only the orders of $h$ and the Bianchi equations.

---

## 3. Flat Weyl fields on the forward cone

**Lemma 3.1.** Let $F$ be a flat Weyl field on a rotation-invariant open subset of $\{r>0\}$ and let $\psi_{\ell m}(t,r)$, $\ell\ge2$, be the coefficients of $\psi=F(l,m,l,m)$ in ${}_2Y_{\ell m}$. Then
$$\psi_{tt}-\psi_{rr}-\frac6r\psi_r+\frac4r\psi_t+\frac{(\ell-2)(\ell+3)}{r^2}\psi=0 .\tag{T$_\ell$}$$
*Proof.* In the flat tetrad $\rho=-\frac1r$, $\mu=-\frac1{2r}$, $\beta=-\alpha=\frac{\cot\theta}{2\sqrt2r}$ and all other spin coefficients vanish. (5) and (1) become $(\partial_t-\partial_r)(r\Psi_0)=\sqrt2\,\eth\Psi_1$ and $(\partial_t+\partial_r)(r^4\Psi_1)=\frac{1}{\sqrt2}r^3\bar\eth\Psi_0$ with $\eth$ normalised by $\eth\bar\eth\,{}_2Y_{\ell m}=-(\ell+2)(\ell-1)\,{}_2Y_{\ell m}$. Hence $(\partial_t+\partial_r)\big[r^4(\partial_t-\partial_r)(r\psi)\big]=-(\ell+2)(\ell-1)r^3\psi$, which is (T$_\ell$) after division by $r^5$. $\square$

**Lemma 3.2 (connection coefficient).** Let $\ell\ge2$, $\mathrm{Re}\,z<3$. Let $\psi$ solve (T$_\ell$) on $0<r<t$, be homogeneous of degree $-2-z$, and $\psi(1,x)=O(x^{-5+\eta})$ as $x\to0$ for some $\eta>0$. Then $\psi=K\,\Psi_{\ell,z}$ with a constant $K$ and
$$\Psi_{\ell,z}(t,r)=r^{\ell-2}(t+r)^{-\ell-z}\,{}_2F_1\Big(\ell-1,\ell+z;2\ell+2;\frac{2r}{t+r}\Big).$$
The limit $Q:=\lim_{r\uparrow t}r^{2+z}\psi$ exists, and
$$K=\kappa_\ell(z)\,Q,\qquad\kappa_\ell(z)=2^{\ell+z}\frac{\Gamma(\ell+3)\Gamma(\ell+2-z)}{\Gamma(2\ell+2)\Gamma(3-z)}\in\mathbb C\setminus\{0\},\qquad\kappa_2(z)=\frac{2^{2+z}(3-z)}5 .$$
In particular $Q=0$ implies $\psi=0$.

*Proof.* On homogeneous functions (T$_\ell$) is an ODE in $x=r/t$ with a regular singular point at $x=0$ and exponents $\ell-2$ and $-\ell-3\le-5$. The growth condition leaves a one-dimensional space. That $\Psi_{\ell,z}$ is a solution is a computation (check A4). As $r\uparrow t$ the argument of ${}_2F_1$ tends to 1, and $c-a-b=3-z$ has positive real part, so Gauss' formula gives $\lim r^{2+z}\Psi_{\ell,z}=2^{-\ell-z}\Gamma(2\ell+2)\Gamma(3-z)/(\Gamma(\ell+3)\Gamma(\ell+2-z))=1/\kappa_\ell(z)$. $\square$

No distinction for integer $z$ is needed, although for $z=1,2$ the solution contains logarithms of $t\pm r$.

**Lemma 3.3 (logarithms).** Let $\psi$ solve (T$_\ell$) on $0<r<t$, $\mathrm{Re}\,z<3$, be log-homogeneous, $(S+2+z)^{J+1}\psi=0$, satisfy the growth condition of Lemma 3.2 at $r=0$ (with its $S$-derivatives), and suppose $r^{2+z}\psi=\sum_j q_j(\log r)^j+o(1)$ at the light cone, with $S$-derivatives. If $q_j=0$ for all $j\ge1$, then $\psi=\kappa_\ell(z)q_0\Psi_{\ell,z}$.
*Proof.* Take $J$ minimal. If $J\ge1$, then $\psi_J:=(S+2+z)^J\psi\neq0$ is a homogeneous solution with light-cone limit $J!\,q_J=0$; so $\psi_J=0$ by Lemma 3.2, a contradiction. For $J=0$ use Lemma 3.2. $\square$

**Lemma 3.4 (summation).** Let $-1<z<3$ be real and let $\psi(t,r,\omega)$ be smooth on $0<r<t$, homogeneous of degree $-2-z$, with coefficients $\psi_{\ell m}=K_{\ell m}\Psi_{\ell,z}$ for all $\ell\geq2$. Then, with all b-derivatives, $\psi=t^{-2-z}\big(\sum_mK_{2m}\,{}_2Y_{2m}+O(r/t)\big)$ as $r/t\to0$.
*Proof.* Let $f_\ell(x)=\Psi_{\ell,z}(1,x)=x^{\ell-2}(1+x)^{-\ell-z}F_\ell(\frac{2x}{1+x})$. $F_\ell\ge1$ has nonnegative Taylor coefficients, so it is increasing, and for $0<x\le x_0/4$, $x_0=\frac14$:
$$0<\frac{f_\ell(x)}{f_\ell(x_0)}\le\Big(\frac x{x_0}\Big)^{\ell-2}\Big(\frac{1+x_0}{1+x}\Big)^{\ell+z}\le C\,\frac x{x_0}\,4^{-(\ell-3)}\Big(\frac54\Big)^{\ell}\qquad(\ell\ge3).$$
By Parseval, $\sum_{\ell\ge3,m}\ell^{2s}|K_{\ell m}f_\ell(x)|^2\le C_s\,x^2\,\|\psi(1,x_0,\cdot)\|^2_{L^2}$ for every $s$. This bounds the part $\ell\geq3$ and its angular derivatives; $x$-derivatives follow from interior elliptic estimates on dyadic shells, as (T) restricted to functions of a fixed homogeneity is elliptic for $0<x<1$. For $\ell=2$: $f_2(x)=1+O(x)$. $\square$

**Lemma 3.5 (removable singularity).** Let $F$ be a flat Weyl field on $0<r<t$, log-homogeneous, with $|F|\le C r^{-2+\eta}$ for some $\eta>0$, locally uniformly in $t$. Then $F$ extends smoothly across $r=0$.
*Proof.* $F$ is locally integrable. For a test function $\zeta$, $\langle\partial^aF_{abcd},\zeta\rangle=\lim_{\varepsilon\to0}\int_{r=\varepsilon}O(\varepsilon^{-2+\eta})\,\zeta\,\varepsilon^2d\omega\,dt=0$, and likewise for $\partial_{[e}F_{ab]cd}$. So both equations, and hence $\Box F_{abcd}=0$, hold as distributions on $\{|x|<t\}$. Together with $(S+w)^{J+1}F_{abcd}=0$, the wave front set of $F_{abcd}$ consists of null covectors annihilating the timelike vector $S$. There are none, so $F$ is smooth. $\square$

**Lemma 3.6 (rigidity).** A flat Weyl field $F$ on $\{|x|<t\}$, smooth across $r=0$, with $\psi=F(l,m,l,m)\equiv0$, vanishes.
*Proof.* The flat Bianchi equations along $l$ are $D(r^4\Psi_1)=\frac{r^3}{\sqrt2}\bar\eth\Psi_0$, $D(r^3\Psi_2)=\frac{r^2}{\sqrt2}\bar\eth\Psi_1$, $D(r^2\Psi_3)=\frac{r}{\sqrt2}\bar\eth\Psi_2$, $D(r\Psi_4)=\frac{1}{\sqrt2}\bar\eth\Psi_3$ (up to the normalisation of $\bar\eth$). Integrating from $r=0$ along $t-r=$ const gives successively $\Psi_1=\Psi_2=\Psi_3=\Psi_4=0$. $\square$

*[Added during preparation: Theorem A uses only Lemmas 3.1 and 3.2. Lemmas 3.3–3.6 are used for Theorem R.]*

---

## 4. Proof of Theorem A

### 4.1 Physical zero energy states have nonzero tidal curvature

For $\ell=2,3$ let $\underline h_{\mathrm s\ell}(\mathsf S)$, $\underline h_{\mathrm v\ell}(\mathsf V)$ ($\mathsf S\in\mathbf S_\ell$, $\mathsf V\in\mathbf V_\ell$: spherical harmonics of degree $\ell$ of scalar and vector type) be the leading terms at infinity of the states $h^{(-\ell)}_{b,\mathrm s\ell}(\mathsf S)$, $h^{(-\ell)}_{b,\mathrm v\ell}(\mathsf V)$ of [H, Proposition 8.14]. They are stationary, homogeneous of degree $\ell$ in $r$, depend injectively on $\mathsf S$, $\mathsf V$, and satisfy $D_{\bar g}\mathrm{Ric}(\underline h)=0$ and the linearised gauge condition of [H] on Minkowski space.

**Lemma 4.1.** Let $\ell\in\{2,3\}$, $\underline h=\underline h_{\mathrm s\ell}(\mathsf S)+\underline h_{\mathrm v\ell}(\mathsf V)$ and $R^0:=D\mathrm{Riem}(\underline h)$. The Cartesian components of $R^0$ are polynomials in $x$, homogeneous of degree $\ell-2$; so for $\ell=2$ they are constants. If $R^0(l,m,l,m)=0$ on $S^2$, then $\mathsf S=0$ and $\mathsf V=0$.

*Proof.* The Cartesian components of $R^0$ satisfy $\Box R^0=0$ and are stationary, so they are harmonic on $\mathbb R^3\setminus0$ and homogeneous of degree $\ell-2\ge0$. Such functions are polynomials. For a stationary flat Weyl field $\mathrm{curl}E=\mathrm{curl}B=0$, so $E_{ij}=\partial_i\partial_j\phi$, $B_{ij}=\partial_i\partial_j\tilde\phi$ with real harmonic polynomials $\phi,\tilde\phi$ of degree $\ell$. Now $R^0(l,m,l,m)=2m^im^j\partial_i\partial_j(\phi-i\tilde\phi)$ is a nonzero multiple of $\eth^2$ applied to the restriction of $\phi-i\tilde\phi$ to the sphere, and $\eth^2$ is injective on spherical harmonics of degree $\ell\ge2$. So if it vanishes, then $\phi=\tilde\phi=0$ and $R^0=0$.

*$R^0=0$ implies $\underline h=0$.* $\mathbb R_t\times(\mathbb R^3\setminus0)$ is simply connected, so $D\mathrm{Riem}(\underline h)=0$ gives $\underline h=\bar\delta^*\omega$ for a 1-form $\omega$, unique up to the 10-dimensional space of Killing 1-forms. $SO(3)$ acts on everything; $\underline h$ is of pure type $\ell$, and Killing 1-forms have only types $0$ and $1$. So the type-$\ell$ part of $\omega$ is the unique type-$\ell$ potential of $\underline h$, and it is stationary and homogeneous because $\underline h$ is, of degree $\ell+1$ in $r$, i.e. with $\rho$-exponent $-\ell-1$, $\rho=1/r$. By the gauge condition, $\omega$ is an indicial solution of the gauge potential wave operator $\Box^\Upsilon$. By [H, Lemma 6.6] the indicial roots of $\Box^\Upsilon$ of type $\mathrm s\ell$ are $-\lambda_{\ell,\ell+1},\,-\lambda_{\ell,\ell},\,-\ell+1$ and positive numbers, with $\lambda_{\ell,\ell+j}\in(\ell+j,\ell+j+\frac14)$, and those of type $\mathrm v\ell$ are $-\ell$ and $\ell+1$. The number $-\ell-1$ is not among them. So $\omega=0$ and $\underline h=0$, hence $\mathsf S=\mathsf V=0$. $\square$

(Check A3 confirms this explicitly for $\ell=2$ and sample gauge parameters: $\underline h_{\mathrm s2}$ has $E_{ij}=-\frac{21}{32}C_{ij}$, $B=0$, and $\underline h_{\mathrm v2}$ has $E=0$, $B_{ij}=-45C_{ij}$, with $C_{ij}$ the harmonic that defines the mode. Check F1 does the scalar case with symbolic gauge parameters.)

### 4.2 The proof

Let $g$ be as in (H$_4$), $k:=g-\bar g$ in Cartesian components.

**Step 1: the order-1 part of the metric at $\iota^+$.** By (1.2) and §1.1, $k$ has order $\ge1$ at $\iota^+$, and
$$k(\lambda\,\cdot)=\lambda^{-1}\big(\log\lambda\,A+B\big)+O(\lambda^{-1-\delta}),\qquad A(\mu\,\cdot)=\mu^{-1}A,\quad B(\mu\,\cdot)=\mu^{-1}(B+\log\mu\,A)$$
on the cone $0<r<t$. Since $\mathrm{Ric}(\bar g+k)=0$ and the terms of $\mathrm{Ric}$ that are at least quadratic in $k$ are $O(\lambda^{-4}\log^2\lambda)$, comparison of the coefficients of $\lambda^{-3}\log\lambda$ and $\lambda^{-3}$ gives $D_{\bar g}\mathrm{Ric}(A)=D_{\bar g}\mathrm{Ric}(B)=0$. Let $R^A,R^B$ be the linearised Riemann tensors of $A,B$; they are flat Weyl fields on $0<r<t$. Let $\psi^A,\psi^B$ be their $(l,m,l,m)$-components.

**Step 2: behaviour at $r\to0$.** For $r<t_*/4$, $k=(g_b-\bar g)+h$. By (1.3), and since $h^{(-2)}_{b,\bullet}=\underline h_\bullet+O(r^{2-\epsilon})$ with $\underline h_\bullet$ homogeneous of degree 2 in $r$ ([H, Proposition 8.14]), the order-1 parts are
$$B=\frac{2\mathfrak m}r\,dt_*^2+t_*^{-3}\,\underline h+O\big(t^{-1}(r/t)^{2+\epsilon}\big),\qquad A=O\big(t^{-1}(r/t)^{2+\epsilon}\big),\qquad\underline h:=\underline h_{\mathrm s2}(\mathsf S_2)+\underline h_{\mathrm v2}(\mathsf V_2),$$
with some $\epsilon>0$. The first term is the linearised Schwarzschild metric; its Weyl tensor has $l,n$ as principal null directions, so it does not contribute to $\psi^B$. Therefore
$$\psi^A=O\big(t^{-3}(r/t)^{\epsilon}\big),\qquad\psi^B=t^{-3}\Big(R^0(l,m,l,m)+O\big((r/t)^{\epsilon}\big)\Big),\qquad R^0:=D\mathrm{Riem}(\underline h),\tag{4.1}$$
and $R^0(l,m,l,m)$ is a function on $S^2$ by Lemma 4.1.

**Step 3: behaviour at the light cone.** By (P2), at $\iota^+\cap\mathscr I^+$ the coefficients $A,B$ inherit the $\mathscr I^+$-index sets of §1.1, in the finer form stated there. Set $v:=t_*/r\downarrow0$. The trace-free spherical part of the order-1 part of $k$ is $r^{-1}$ times a function of $\omega$ only — times $1$ or $\log t_*$ in the expansion at $\iota^+$ — plus $r^{-1}O(v^{2\gamma^\Upsilon})$, and $k_{00},k_{0a}$ and the spherical trace are $r^{-1}O(v^{2\gamma^\Upsilon})$, up to logarithms. (The boosted Kerr part of $g$ contributes order 2 at $\mathscr I^+$, except to $k_{11}$; [H, Lemma 3.19].) The linearised curvature in question is
$$\big[D\mathrm{Riem}(k)(\underline e_0,\underline e_a,\underline e_0,\underline e_b)\big]^{TF}=-\tfrac12r^{-1}\underline e_0^2\big(r\,k_{ab}^{TF}\big)+r^{-2}\,\mathcal L_{ab}(k_{00},k_{0c}),\tag{4.2}$$
$\mathcal L$ a differential operator in b-vector fields, and no other components of $k$ enter (check A1; e.g. for $k_{ab}^{TF}=c(t_*,\omega)r^{-p}$ the first term is $-\frac{p(p-1)}8c\,r^{-p-2}$). The leading term $r\,k_{ab}^{TF}=c(t_*,\omega)$ is annihilated by $\underline e_0=\frac12\partial_r|_{t_*}$. Hence
$$r^3\psi^A\to0,\qquad r^3\psi^B\to0\qquad(r\uparrow t).\tag{4.3}$$

**Step 4: conclusion.** By Lemma 3.1 the coefficients $\psi^A_{\ell m}$ solve (T$_\ell$). They are homogeneous of degree $-3$, i.e. $z=1$, bounded at $r=0$ by (4.1), and have light-cone limit 0. Lemma 3.2 gives $\psi^A=0$. Then $\psi^B(\mu\,\cdot)=\mu^{-3}(\psi^B+\log\mu\,\psi^A)=\mu^{-3}\psi^B$, and the same argument gives $\psi^B=0$. By (4.1), $R^0(l,m,l,m)=0$, and Lemma 4.1 gives $\mathsf S_2=\mathsf V_2=0$. $\square$

*Remarks.* (i) The proof is insensitive to logarithms at $\iota^+$. (ii) What excludes the tail is the absence of a term $\rho_{\mathscr I}\log\rho_{\mathscr I}$, or of any more slowly decaying term, in the trace-free spherical part of $h$ at $\mathscr I^+$: a homogeneous degree $-3$ field that is regular at $r=0$ with nonzero $\ell=2$ value there must have $\Psi_0\sim Qr^{-3}$ at the light cone with $Q\ne0$. (iii) The argument applies verbatim to the linear theory: in [H, Corollary 11.67] *[whose proof [H] only sketches; added during preparation]* the solution has the index set $(3,0)$ at $\mathcal K^+$, and its $t_*^{-3}$ term, which by the argument given there is of the form $h^{(-2)}_{b,\mathrm s2}+h^{(-2)}_{b,\mathrm v2}$, vanishes.

---

## 5. Null infinity: conservation of the leading coefficient of $\Psi_0$

From here on $g$ is as in (H$_3$). For the scalar $\Psi_0$ in this section and in §6 the tetrad adapted to the flat metric is used; §7 relates it to $\Psi$.

### 5.1 The algebraic null tetrad

Let $g'$ be a metric with a frame $(\underline e_0,\underline e_1,\underline e_2,\underline e_3)$ such that $g'(\underline e_0,\underline e_1)=-\frac12$, $\underline e_{2,3}$ are orthonormal, and the other products vanish; let $g=g'+k$ with $k$ small. In $\Pi=\mathrm{span}(\underline e_0,\underline e_1)$ let $\hat l=\underline e_0+\alpha\underline e_1$, $\hat n=\underline e_1+\beta\underline e_0$ be the $g$-null vectors with $\alpha,\beta$ small, and put $l=2c\,\hat l$, $n=c\,\hat n$ with $c$ near 1 such that $g(l,n)=-1$. Project $\underline e_2,\underline e_3$ $g$-orthogonally to $\Pi$ and orthonormalise with the inverse square root of the Gram matrix; $m=(e_2+ie_3)/\sqrt2$. All coefficients are analytic functions of the components $k_{\mu\nu}=k(\underline e_\mu,\underline e_\nu)$. This is the tetrad *adapted to $g'$*. In this section $g'=\bar g$ with the flat frame of §1.3. In §7, for $r\le ct_*$, $g'=g_b$ with the frame $(\frac12l_b,n_b,m_b)$; that is $\mathbb T'[g]$ in §2.

The construction is equivariant under $(\underline e_0,\underline e_1)\to(\lambda\underline e_0,\lambda^{-1}\underline e_1)$ and under rotations of $(\underline e_2,\underline e_3)$. *Boost weight:* a component with $a$ indices 0 and $b$ indices 1 has weight $a-b$.

### 5.2 A priori orders

**Lemma 5.1.** Let all $k_{\mu\nu}=(g-\bar g)_{\mu\nu}\in\mathcal O[1]$ with remainder order $3+\epsilon$. Then
$$\Psi_0,\Psi_1,\sigma\in\mathcal O[2]\ \ (\text{remainder order }\geq4+\epsilon),\qquad\Psi_2,\Psi_3,\Psi_4,\ \nu,\gamma,\mu,\tau,\beta\in\mathcal O[1]\ \ (\text{remainder order}\ \geq3+\epsilon),$$
and $n=(1+\mathcal O[1])\underline e_1+\mathcal O[1]\underline e_0$, $m=\underline m+\mathcal O[1](\underline e_0,\underline e_1,\underline e_2,\underline e_3)$.

*Proof.* The statement on $n,m$ is clear. A spin coefficient (curvature component) is a universal polynomial with one (two) "derivative slots" in the $k_{\mu\nu}$ and analytic functions of them. Each slot is either a frame derivative of a factor $k_{\mu\nu}$, or a structure function of the flat frame: $\theta_0=\underline e_0(r)/r=\frac1{2r}$, of weight 1, $\theta_1=\underline e_1(r)/r=-\frac1{2r}$, of weight $-1$, or $r^{-1}$ times a structure function of $S^2$ (weight 0). A slot gains a factor $r^{-1}$ unless it is $\underline e_1$ acting on a factor $k_{\mu\nu}$. Let $n_1$ be the number of slots of that exceptional kind. A term with $f$ factors $k_{\mu\nu}$ is then in $\mathcal O[f+\#\text{slots}-n_1]$, and terms with $f=0$ give the flat values. The weights add up: (sum of the weights of the $k$-factors) $+$ (weight of the slots) $=W$, where $W$ is the weight of the quantity, and each $k$-factor has weight $\le2$.

*$\Psi_0$ ($W=2$), $\Psi_1$ ($W=1$).* If $n_1=2$, the slots have weight $-2$, so the $k$-factors have total weight $W+2\ge3$ and there are $f\ge2$ of them: order $\ge2$. If $n_1=1$: $f\ge1$ and one gaining slot, order $\ge2$. If $n_1=0$: order $\ge1+2$.

*$\sigma$ ($W=1$, one slot).* If $n_1=0$: order $\ge1+1$. If $n_1=1$, the $k$-factors have total weight 2. A single factor would have to be $k_{00}$; but $\sigma$ has spin weight 2 under rotations of $(\underline e_2,\underline e_3)$ and $\underline e_1(k_{00})$ has spin weight 0, so this term cannot occur. Hence $f\ge2$.

All other quantities: $f\ge1$, order $\ge1$, or flat values $O(r^{-1})$. If one of the $k$-factors is replaced by its remainder, the same count gives the stated remainder orders. $\square$

(Only $k_{\mu\nu}\in\mathcal O[1]$ is used, not the finer index sets of the gauge. Check B2 measures these orders for a sample metric in the class of [H], check G1 for a metric with generic coefficients at order 1, with and without logarithms.)

### 5.3 Transport along $\mathscr I^+$

Let $g_K:=(\phi_{\mathsf S})_*g_{b_0}$, the exact boosted Kerr metric which equals $g-h$ near $I^0$ and $\mathscr I^+$. In the flat adapted tetrad
$$\Psi_0[g_K]\in\mathcal O[5],\qquad\Psi_1[g_K]\in\mathcal O[4].\tag{5.1}$$
*Proof of (5.1).* $g_K$ is of Petrov type D. Let $(l_K,n_K,m_K)$ be its principal tetrad and write $l=\varkappa\,(l_K+\bar b\,m_K+b\,\bar m_K+|b|^2n_K)$; then up to phases $\Psi_0[g_K]=6\varkappa^2b^2\Psi_2^K$ and $\Psi_1[g_K]=3\varkappa b\Psi_2^K$ by (1.6), with $\Psi_2^K\in\mathcal O[3]$. (The adapted tetrad is obtained from this one by a further null rotation about $l$ with parameter in $\mathcal O[1]$. It does not change $\Psi_0$, and it adds a multiple of $\Psi_0$, in $\mathcal O[6]$, to $\Psi_1$.) Moreover $b\in\mathcal O[1]$: at $x=t_*\partial_t+r(1,\omega)$, the vector $l_K$ is, up to $O(1/r)$, the image under the boost $\Lambda$ of $(1,\tilde x/|\tilde x|)$, $\tilde x$ being the spatial part of $\Lambda^{-1}x=r\Lambda^{-1}(1,\omega)+O(1)$; since $\Lambda^{-1}(1,\omega)$ is null, $(1,\tilde x/|\tilde x|)$ is proportional to it up to $O(1/r)$, so $l_K$ is proportional to $(1,\omega)=2\underline e_0$ up to $O(1/r)$, as is $l$. $\square$ (Checks B34 and G2 confirm the orders $5,4,3,3,3$ of $\Psi_0,\dots,\Psi_4$, G2 on an exact boosted Kerr metric.)

**Lemma 5.2.** Put $p_*:=\min(3+z_0,5)>4$. Near $\mathscr I^+$:

(i) $\Psi_3\in\mathcal O[2]$, $\Psi_2,\Psi_1,\Psi_0\in\mathcal O[3]$;

(ii) $\Psi_1^{[p,j]}$ and $\Psi_0^{[p,j]}$ are independent of $t_*$ for $\mathrm{Re}\,p<4$;

(iii) $\Psi_0,\Psi_1\in\mathcal O[\min(2+z_0,4)]$ and $\ \partial_{t_*}\Psi_0\in\mathcal O[p_*]$.

*Proof.* If $f\in\mathcal O[p_1]$, Lemma 5.1 gives $\Delta f=\partial_{t_*}f+\mathcal O[p_1+1]$ and $\delta f\in\mathcal O[p_1+1]$; so for $\mathrm{Re}\,p<p_1+1$ the $r^{-p}(\log r)^j$ coefficient of $\Delta f$ is $\partial_{t_*}f^{[p,j]}$. If $f$ has order $\ge q$ at $I^0$, then $f^{[p,j]}(t_*,\omega)=O(|t_*|^{\mathrm{Re}\,p-q+\delta})$ as $t_*\to-\infty$ by (P2) and (P3), because $r^{-p}=|t_*|^{-p}(|t_*|/r)^{p}$. *So a coefficient with $\mathrm{Re}\,p<q$ that is independent of $t_*$ vanishes.* $(*)$ The curvature components have order $q=3$ at $I^0$.

(i), (ii): Go through (1.4) from the bottom; $p_1$ denotes the smallest exponent of the unknown.

* (8): $\Delta\Psi_3=\delta\Psi_4+3\nu\Psi_2-2(\gamma+2\mu)\Psi_3+(4\beta-\tau)\Psi_4\in\mathcal O[2]$. If $p_1<2$, the leading coefficients are independent of $t_*$, so they vanish by $(*)$. Thus $\Psi_3\in\mathcal O[2]$.
* (7): $\Delta\Psi_2=\delta\Psi_3+2\nu\Psi_1-3\mu\Psi_2+2(\beta-\tau)\Psi_3+\sigma\Psi_4\in\mathcal O[\min(3,p_1+1)]$, using $\Psi_1,\sigma\in\mathcal O[2]$. As before $\Psi_2\in\mathcal O[3]$.
* (6): $\Delta\Psi_1=\delta\Psi_2+\nu\Psi_0+2(\gamma-\mu)\Psi_1-3\tau\Psi_2+2\sigma\Psi_3\in\mathcal O[\min(3,p_1+1)]$, using $\Psi_0\in\mathcal O[2]$. So $\Psi_1\in\mathcal O[3]$.
* (5): $\Delta\Psi_0=\delta\Psi_1+(4\gamma-\mu)\Psi_0-2(2\tau+\beta)\Psi_1+3\sigma\Psi_2\in\mathcal O[\min(4,p_1+1)]$. So $\Psi_0\in\mathcal O[3]$, which is (i), and then $p_1\ge3$ shows that the coefficients with $\mathrm{Re}\,p<4$ are independent of $t_*$.
* (6) again, now with $\Psi_0\in\mathcal O[3]$: $\Delta\Psi_1\in\mathcal O[4]$. This proves (ii).

(iii): For $i=0,1$ let $\tilde u_i:=\Psi_i[g]-\Psi_i[g_K]$, each computed in the tetrad adapted to $\bar g$ for its own metric. $\Psi_i$ is a universal expression in $k$ with two derivative slots, and $g-g_K=h$; so each term of $\tilde u_i$ contains a factor $h$, and $\tilde u_i$ has order $\ge2+z_0$ at $I^0$. By (5.1), $\tilde u_i^{[p,j]}=\Psi_i[g]^{[p,j]}$ for $\mathrm{Re}\,p<4$, which is independent of $t_*$ by (ii). By $(*)$ with $q=2+z_0$ it vanishes if also $\mathrm{Re}\,p<2+z_0$. This is the first claim. In (5) we now have $\delta\Psi_1,\ (4\gamma-\mu)\Psi_0,\ (2\tau+\beta)\Psi_1\in\mathcal O[\min(3+z_0,5)]$ and $\sigma\Psi_2\in\mathcal O[5]$, so $\Delta\Psi_0\in\mathcal O[p_*]$. As $\Delta\Psi_0=(1+\mathcal O[1])\partial_{t_*}\Psi_0+\mathcal O[p_*]$, the second claim follows.

The remainder orders in Lemma 5.1 suffice for all these comparisons: $\Psi_3$ is needed for $\mathrm{Re}\,p<2$, $\Psi_2$ for $\mathrm{Re}\,p\le3$, $\Psi_1$ and $\Psi_0$ for $\mathrm{Re}\,p\le4$, and each product or derivative in (5) then has remainder order $\ge5$. $\square$

*Remark.* So the nonlinear terms, and also the linear coupling to the lower components, can change $\Psi_0$ along $\mathscr I^+$ only at order $\min(3+z_0,5)$. This is sharp: in the nonlinear Bondi–Sachs expansion of check G3 ($z_0=\frac32$, with radiation) the coefficient of $r^{-7/2}$ in $\Psi_0$ is constant along $\mathscr I^+$ and equals the value computed by hand from the data, while the next one, of $r^{-9/2}$, is not constant.

### 5.4 The value at finite retarded time

**Lemma 5.3.** Let $t_*$ range over a compact set.

(a) For every $\delta>0$: $\Psi_0=O(r^{-\min(2+z_0,5)+\delta})$ as $r\to\infty$.

(b) If $z_0<3$ and (S) holds, then $\Psi_0=r^{-2-z_0}\big(Q(\omega)+O(r^{-\eta})\big)$ for some $\eta>0$, where
$$Q(\omega):=\lim_{t\uparrow r}r^{2+z_0}D\mathrm{Riem}_{\bar g}(h^{(z_0)})(\underline l,\underline m,\underline l,\underline m),\qquad h^{(z_0)}\text{ the order-}z_0\text{ part of }h\text{ at }I^0,$$
$(\underline l,\underline n,\underline m)$ the flat tetrad. The limit exists.

*Proof.* Let $\tilde u:=\Psi_0[g]-\Psi_0[g_K]$. By (5.1) it suffices to consider $\tilde u$. We work in the region $t_*\le-T$, $v:=|t_*|/r\le c$, with $\rho_0=|t_*|^{-1}$, $\rho_{\mathscr I}=v$. By Lemma 5.2(iii) and (5.1), $\partial_{t_*}\tilde u\in\mathcal O[p_*]$, and it has order $\ge3+z_0$ at $I^0$. By (P3)
$$|\partial_{t_*}\tilde u|\le C|t_*|^{-3-z_0+\delta}\,v^{\,p_*-\delta},\qquad|\tilde u|\le Cr^{-2-z_0+\delta}\ \text{ at }t_*=-cr .$$
Integrating from $t_*=-cr$ gives (a) for $t_*=-T$: the integral is $r^{-p_*+\delta}\int_T^{cr}s^{\,p_*-3-z_0}ds$ up to $\delta$'s, which is $O(r^{-2-z_0+2\delta})$ if $z_0<3$ and $O(r^{-5+2\delta})$ if $z_0\ge3$. To pass from $t_*=-T$ to other $t_*$ in a compact set use $\partial_{t_*}\Psi_0=O(r^{-p_*+\delta})$.

(b) The order-$(2+z_0)$ part of $\tilde u$ at $I^0$ is $\psi_F:=D\mathrm{Riem}_{\bar g}(h^{(z_0)})(\underline l,\underline m,\underline l,\underline m)$, because all other terms of $\tilde u$ contain a second factor $h$ (order $\ge2+2z_0$) or a factor $g_K-\bar g$ (order $\ge3+z_0$). By (S) it is homogeneous: $\psi_F=r^{-2-z_0}G(v,\omega)$. The bound for $\partial_{t_*}\tilde u$ holds for its order-$(3+z_0)$ part $\partial_{t_*}\psi_F$ without the loss at $I^0$, i.e. $|\partial_vG|\le Cv^{\,p_*-3-z_0-\delta}$. Since $p_*-2-z_0=\min(1,3-z_0)>0$, $G(v,\omega)=Q(\omega)+O(v^{\eta})$ for some $\eta>0$. The difference $\tilde u-\psi_F$ has order $\ge2+z_0+\eta'$ at $I^0$ for some $\eta'>0$ (here $2+z_0<5+\epsilon_0$ is used), and we may take $\eta'<p_*-2-z_0$. As before, now with
$$|\partial_{t_*}(\tilde u-\psi_F)|\le C|t_*|^{-3-z_0-\eta'}v^{\,p_*-\delta},\qquad|\tilde u-\psi_F|\le Cr^{-2-z_0-\eta'}\ \text{ at }t_*=-cr ,$$
integration gives $\tilde u-\psi_F=O(r^{-2-z_0-\eta'})$ for $-cr\le t_*\le-T$. At $t_*=-T$ this and $\psi_F=r^{-2-z_0}(Q+O(r^{-\eta}))$ prove (b), and again $\partial_{t_*}\Psi_0=O(r^{-p_*+\delta})$ extends it to compact sets of $t_*$. $\square$

---

## 6. Timelike infinity

Let $\Psi_0^{(w)}$ be the order-$w$ part of $\Psi_0$ at $\iota^+$. We shall need three facts about it.

**Lemma 6.1.** (i) For $\mathrm{Re}\,w<4$ the $\ell m$-coefficients of $\Psi_0^{(w)}$ solve (T$_\ell$) and satisfy the growth condition of Lemma 3.2 at $r=0$ (with $z=w-2$).

(ii) Suppose $\Psi_0^{(w)}=0$ for all $w$ with $\mathrm{Re}\,w<w_1$, where $w_1\le4$. Then $\mathrm{Riem}(g)-\mathrm{Riem}(g_b)$ has order $\ge w_1$ at $\iota^+$.

(iii) If the assumption of (ii) holds with $w_1=4$, then (i) holds for $4\le\mathrm{Re}\,w<5$ as well.

(iv) Under the assumption of (ii) let $w_1<w_1'\le\min(1+w_1,5)$. Then the parts $\Psi_0^{(w)}$ with $\mathrm{Re}\,w<w_1'$ are the same for the tetrads adapted to $\bar g$ and to $g_b$.

*Proof.* (i) Let $F_w$ be the order-$w$ part of $\mathrm{Riem}(g)$ in Cartesian components. $\nabla_{[e}R_{ab]cd}=0$ and $\mathrm{Ric}(g)=0$ hold exactly, the Christoffel symbols have order $\ge2$ and $\mathrm{Riem}(g)$ has order $\ge3$ at $\iota^+$. So $\partial_{[e}R_{ab]cd}$ has order $\ge5$, while derivatives of $F_w$ have order $w+1$, and the traces of $R$ with $\bar g$ have order $\ge4$. Hence $F_w$ is a flat Weyl field for $\mathrm{Re}\,w<4$. Null tetrads that differ by terms of order $\ge1$ at $\iota^+$ give the same $\Psi_0^{(w)}=F_w(\underline l,\underline m,\underline l,\underline m)$ for $\mathrm{Re}\,w<4$, since the curvature has order $\ge3$. This gives (T$_\ell$) by Lemma 3.1. For $r<t_*/4$ every term of $\mathrm{Riem}(g)-\mathrm{Riem}(g_b)$ contains a factor $h$, so by (P3) it is $O(r^{-3+\delta}(r/t_*)^{\kappa-\delta})$. Its order-$w$ part is therefore $O(r^{\kappa-\mathrm{Re}\,w-\delta})$ for fixed $t$. The order-$w$ part of $\mathrm{Riem}(g_b)$ for $\mathrm{Re}\,w<4$ is the linearised Schwarzschild field $F_{\rm S}$ at $w=3$, for which $\psi=0$. As $\kappa>2$,
$$F_w-\delta_{w,3}F_{\rm S}=O(r^{-2+\eta})\ \text{ as }r\to0,\quad\eta>0,\ \text{ for }\mathrm{Re}\,w<4,\tag{6.1}$$
which is more than the growth condition $O(r^{-5+\eta})$.

(ii) For $\mathrm{Re}\,w<w_1$ the field (6.1) is a flat Weyl field with $\psi=0$ which extends smoothly across $r=0$ by Lemma 3.5. By Lemma 3.6 it vanishes. As $\mathrm{Riem}(g_b)$ has only integer orders, there is nothing else to show.

(iii) Use the tetrad adapted to $g_b$; $g-g_b$ has order $\ge1$ at $\iota^+$. Then at $\iota^+$
$$\Psi_0,\Psi_1\ \text{have order}\ge4,\qquad\sigma,\kappa\ \text{have order}\ge2 .\tag{6.2}$$
Indeed these quantities vanish for $g_b$ in its principal tetrad, and the two tetrads differ at order 1; so the contribution of $\mathrm{Riem}(g_b)$ to $\Psi_1$ is (order 1)·$\Psi_2$ and to $\Psi_0$ it is (order 1)$^2$·$\Psi_2$, and $\mathrm{Riem}(g)-\mathrm{Riem}(g_b)$ has order $\ge4$ by (ii). In (1.5) every term on the right has a factor $\Psi_1$ and in addition either a second factor $\Psi_1$, or $\sigma$ or $\kappa$ together with one more derivative or spin coefficient. So the right-hand side has order $\ge2+1+4=7$. The operator $P_g$ is the flat one plus terms of order $\ge3$. Hence $P_{\bar g}\Psi_0$ has order $\ge7$, and $P_{\bar g}\psi=0$ is equivalent to (T$_\ell$) for all coefficients. So the $\Psi_0^{(w)}$ solve (T$_\ell$) for $\mathrm{Re}\,w<5$. Near $r=0$ every term of $\Psi_0$ contains a factor $h$, so $\Psi_0^{(w)}=O(r^{\kappa-\mathrm{Re}\,w-\delta})$, and $\kappa-5>-3$. By (iv), with $w_1=4$ and $w_1'=5$, the same is true for the tetrad adapted to $\bar g$.

(iv) The two tetrads differ at order $\ge1$ at $\iota^+$. In either of them $\Psi_1$ has order $\ge\min(w_1,4)$ by the argument for (6.2). By (1.6) the difference of the two $\Psi_0$ consists of (order 1)·$\Psi_1$, (order 1)$^2$·$\Psi_2$ and (order 1)·$\Psi_0$, with order $\ge\min(1+w_1,5)$. $\square$

**Proposition 6.2.** Put $w_*:=\min(2+z_0,5)$. For the tetrads adapted to $\bar g$ and to $g_b$:

(a) $\Psi_0$ has order $\ge w_*$ at $\iota^+$, and $\mathrm{Riem}(g)-\mathrm{Riem}(g_b)$ has order $\ge\min(w_*,4)$ there.

(b) If $z_0<3$ and (S) holds, then the only part of $\Psi_0$ at $\iota^+$ of order $w$ with $\mathrm{Re}\,w=2+z_0$ that can be nonzero is
$$\Psi_0^{(2+z_0)}=\sum_{\ell\ge2,m}\kappa_\ell(z_0)\,Q_{\ell m}\,\Psi_{\ell,z_0}(t,r)\,{}_2Y_{\ell m}=t^{-2-z_0}\Big(\kappa_2(z_0)\sum_mQ_{2m}\,{}_2Y_{2m}+O(r/t)\Big),$$
with $Q$ from Lemma 5.3.

*Proof.* Work first with the tetrad adapted to $\bar g$. Let $W<5$ be a real number such that $\Psi_0^{(w)}=0$ whenever $\mathrm{Re}\,w<W$, and let $\Psi_0^{[W]}$ be the sum of the $\Psi_0^{(w)}$ with $\mathrm{Re}\,w=W$ (possibly 0). Assume $W\le w_*$, and $W<5$; then $W<p_*$, because $p_*-w_*=\min(1,3-z_0)>0$ for $z_0<3$ and $p_*=5$ for $z_0\ge3$.

*Step 1: light-cone behaviour of $\Psi_0^{[W]}$.* It is a finite sum of terms $r^{-w}(\log r)^jG_{w,j}(v,\omega)$, $v=t_*/r$. By Lemma 5.2(iii), $\partial_{t_*}\Psi_0$, hence also $\partial_{t_*}\Psi_0^{[W]}$, has order $\ge p_*$ at $\mathscr I^+$; so $|\partial_vG_{w,j}|\le Cv^{\,p_*-W-1-\delta}$, which is integrable at $v=0$. Hence
$$\Psi_0^{[W]}=q(r,\omega)+O\big(r^{-W}(\log r)^{J}v^{\,\eta}\big),\qquad q(r,\omega)=\sum_{\mathrm{Re}\,w=W,\,j}q_{w,j}(\omega)\,r^{-w}(\log r)^j,\quad\eta>0.\tag{6.3}$$

*Step 2: $q$ is the value on a line $t_*=T$.* $f_1:=\Psi_0-\Psi_0^{[W]}$ has order $\ge W+\eta'$ at $\iota^+$ for some $\eta'>0$, and $\partial_{t_*}f_1$ has order $\ge p_*$ at $\mathscr I^+$: $|\partial_{t_*}f_1|\le Ct_*^{-W-1-\eta'}v^{\,p_*-\delta}$ for $t_*\ge T$, $v\le c$. Integrate from $t_*=T$ to $t_*=cr$:
$$f_1(cr,r,\omega)-f_1(T,r,\omega)=O\Big(r^{-p_*+\delta}\int_T^{cr}s^{\,p_*-W-1-\eta'-\delta}ds\Big)=O(r^{-W-\eta'})$$
($\eta'$ small). The first term on the left is $O(r^{-W-\eta'})$, too. So $\Psi_0(T,r,\omega)=\Psi_0^{[W]}(T,r,\omega)+O(r^{-W-\eta'})$, and with (6.3)
$$q(r,\omega)=\Psi_0(T,r,\omega)+O(r^{-W-\eta''}),\qquad\eta''>0 .\tag{6.4}$$

*Step 3: (a).* Suppose the claim about $\Psi_0$ is false, and let $W<w_*$ be the smallest real part of an order $w$ with $\Psi_0^{(w)}\neq0$. By Lemma 5.3(a) and (6.4), $q=o(r^{-W})$, so all $q_{w,j}$ vanish. If $W<4$, Lemma 6.1(i) applies, and Lemma 3.3 with $z=w-2$ gives $\Psi_0^{(w)}=0$ for all $w$ with $\mathrm{Re}\,w=W$, a contradiction. If $4\le W<5$, then the assumption of Lemma 6.1(ii) holds with $w_1=4$, and the same conclusion follows from Lemma 6.1(iii). The second claim in (a) is Lemma 6.1(ii).

*Step 4: (b).* By (a) we can take $W=2+z_0<5$. By Lemma 5.3(b) and (6.4), $q=r^{-2-z_0}Q(\omega)$: only $w=2+z_0$, $j=0$ occurs. (T$_\ell$) and the growth condition hold as in Step 3. Lemma 3.3 gives $\Psi_0^{(w)}=0$ for the other $w$ with real part $2+z_0$, and the first formula. The second one is Lemma 3.4.

*Other tetrad:* Lemma 6.1(iv) with $w_1=\min(w_*,4)$. In (a) it covers all orders $w$ with $\mathrm{Re}\,w<w_*$, and in (b) also $\mathrm{Re}\,w=2+z_0$, because $\min(1+w_1,5)>2+z_0$ for $z_0<3$. $\square$


---

## 7. The Kerr face: end of the proof of Theorem B

We work in $\mathcal V=\{t_*\ge T_0,\ r_+-\epsilon_1\le r\le ct_*\}$ with $c\leq\frac18$ small and $T_0$ large, where $g=g_b+h$. Write $|u|_b\le f$ if $u$ and all its derivatives along products of $t_*\partial_{t_*}$, $r\partial_r$, $\partial_\omega$ are bounded by constant multiples of $f$. Fix $\kappa'\in(2,3)$ with $\kappa'<\kappa$, let $\delta>0$ be small, and put $w_3:=\min(2+z_0,4)-\delta>3$. By (H$_3$), Proposition 6.2(a) and (P3)
$$|h|_b\le Cr^{-1+\delta}\Big(\frac r{t_*}\Big)^{\kappa'},\qquad|\mathrm{Riem}(g)-\mathrm{Riem}(g_b)|_b\le Cr^{-w_3}\Big(\frac r{t_*}\Big)^{\kappa'} .\tag{7.1}$$

### 7.1 The tetrad with $\Psi_1=0$ and the equation for $\Psi$

Let $\Psi_i'$ be the curvature components in the tetrad $\mathbb T'=(l',n',m')$ adapted to $g_b$, and $\Psi_2^b$ that of $g_b$; $|\Psi_2^b|\ge c_0r^{-3}$. The contribution of $\mathrm{Riem}(g_b)$ to $\Psi_i'$, $i\ne2$, is at least linear in $h$, i.e. $O(r^{-4+\delta}(r/t_*)^{\kappa'})$. So
$$|\Psi_i'|_b\le Cr^{-w_3}\Big(\frac r{t_*}\Big)^{\kappa'}\ (i\neq2),\qquad|\Psi_2'-\Psi_2^b|_b\le Cr^{-w_3}\Big(\frac r{t_*}\Big)^{\kappa'} .\tag{7.2}$$
Since $3-w_3+\kappa'>0$ and $w_3>3$, $r^{3-w_3}(r/t_*)^{\kappa'}\le C\,t_*^{3-w_3}$ on $\mathcal V$, which is small for large $T_0$. So $|\Psi_2'|\geq\frac12c_0r^{-3}$, and the equation $\Psi_1'+3b\Psi_2'+3b^2\Psi_3'+b^3\Psi_4'=0$ has a unique small root $b$, which is a smooth function of $\Psi_i'/\Psi_2'$ and satisfies
$$|b|_b\le Cr^{3-w_3}\Big(\frac r{t_*}\Big)^{\kappa'} .\tag{7.3}$$
The null rotation (1.6) with this $b$ gives the tetrad $\mathbb T[g]=(l,n,m)$ of §2 with $\Psi_1=0$. Eliminating $\Psi_1'$ from (1.6), $\Psi=\Psi_0'-6b^2\Psi_2'-8b^3\Psi_3'-3b^4\Psi_4'$, hence
$$|\Psi-\Psi_0'|_b\le Cr^{-(2w_3-3)}\Big(\frac r{t_*}\Big)^{2\kappa'},\qquad2w_3-3=\min(1+2z_0,5)-2\delta .\tag{7.4}$$
Here $2w_3-3>2+z_0$ if $1<z_0<3$ and $\delta$ is small, and $2w_3-3\ge\min(2+z_0,5)-2\delta$ always.

In part (a) of Theorem B put $w_0:=\min(2+z_0,5)-\delta_0$ with an arbitrarily small $\delta_0>0$, and take $\delta\le\delta_0/2$. In part (b) put $w_0:=2+z_0$. Then
$$|\Psi|_b\le Cr^{-w_0}\Big(\frac r{t_*}\Big)^{\kappa'} .\tag{7.5}$$
For $\Psi_0'$ this follows from Proposition 6.2 and (P3), as $\Psi_0'$ vanishes for $h=0$ and so has order $\ge\kappa$ at $\mathcal K^+$. In part (b) there is no loss at $\iota^+$, because the terms with real part $w_0$ consist of the single one in Proposition 6.2(b), without logarithm. With (7.4) it follows for $\Psi$.

**Equation.** Let $\mathcal P:=2\Sigma P_{g_b}$ in the tetrad $(l_b,n_b,m_b)$. Then
$$\mathcal P\psi=(r^2+\mathfrak a^2)^{-2}\,T_2\big((r^2+\mathfrak a^2)^2\psi\big),\tag{7.6}$$
where $T_2$ is the $s=+2$ Teukolsky operator in the form [M, eq. (3)]. (Check C1 verifies $2\Sigma P_{g_b}\psi=\Delta^{-2}T_2(\Delta^2\psi)$ to 50 digits for Kinnersley's tetrad. Ours is obtained from it by the boost $l_b=\frac{\Delta}{r^2+\mathfrak a^2}l^{\rm Kin}$, $n_b=\frac{r^2+\mathfrak a^2}\Delta n^{\rm Kin}$, and $P$ maps quantities of boost weight 2 to quantities of boost weight 2; this gives (7.6).) Since $\Psi_1=0$ in $\mathbb T[g]$, (1.5) says $P_g\Psi=0$, i.e.
$$\mathcal P\Psi=\mathcal N:=2\Sigma\,(P_{g_b}-P_g)\Psi .$$
The tetrads $\mathbb T[g]$ and $(l_b,n_b,m_b)$ differ by $O(|h|_b+|b|_b)$, their spin coefficients by $O(r^{-1}(|h|_b+|b|_b))$, and the two values of $\Psi_2$ by $O(r^{-w_3}(r/t_*)^{\kappa'})$. So $2\Sigma(P_{g_b}-P_g)$, written as an operator in the b-vector fields, has coefficients of size $|h|_b+|b|_b+r^{2-w_3}(r/t_*)^{\kappa'}$. With $\eta_0:=\min(1-\delta,w_3-3)>0$ this means
$$|\Psi|_b\le f\quad\Longrightarrow\quad|\mathcal N|_b\le C\,r^{-\eta_0}\Big(\frac r{t_*}\Big)^{\kappa'}f .\tag{7.7}$$

### 7.2 The static operator

Let $\mathcal P_0$ be the operator induced by $\mathcal P$ on stationary functions. By [M, eq. (3)] every term of $\mathcal P-\mathcal P_0$ is $O(r/t_*)$ as a b-operator (e.g. $r^2\partial_{t_*}\partial_r=\frac r{t_*}(t_*\partial_{t_*})(r\partial_r)$). ([M] uses the ingoing time coordinate; it differs from $t_*$ by a function of $r$ with bounded derivative, which does not affect this.) $\mathcal P_0$ commutes with $t_*\partial_{t_*}$.

**Lemma 7.1.** Let $0<\alpha<5$. If $\psi(r,\omega)$ is smooth on $r\ge r_+-\epsilon_1$, vanishes for large $r$, and $|\mathcal P_0\psi|_b\le A\,r^{-\alpha}$, then $|\psi|_b\le CA\,r^{-\alpha}$, with $C$ independent of $\psi$ and $A$ (and depending on finitely many of the constants implicit in $|\cdot|_b$ for each b-derivative estimated). If $\mathcal P_0\psi=0$ and $|\psi|_b\le Cr^{-\alpha}$, with $\psi$ smooth on $r\ge r_+-\epsilon_1$ but not necessarily vanishing for large $r$, then $\psi=0$.
*Proof.* [M, Prop. 7.1] for $\sigma=0$, $s=2$: $\hat T_2(0)$ is invertible from $\{u\in\bar H_b^{\tilde r,l}:\hat T_2(0)u\in\bar H_b^{\tilde r,l}\}$ to $\bar H_b^{\tilde r,l}$ if $-\frac{11}2<l<-\frac12$, $\tilde r>\frac52$, $\tilde r+l>-\frac92$; the spaces are b-Sobolev spaces on $r>r_+-\epsilon_1$ relative to $L^2(r^2drd\omega)$. For $u=(r^2+\mathfrak a^2)^2\psi$ the weight $r^{-\alpha}$ for $\psi$ corresponds to $l=\alpha-\frac{11}2$, up to an arbitrarily small loss. This gives the second statement. To avoid the loss in the first one, fix $0<\alpha_1<\alpha<\alpha_2<5$ and decompose $\mathcal P_0\psi=\sum_jf_j$ dyadically, $r\sim2^j$ on $\mathrm{supp}f_j$. The solutions $\psi_j=\mathcal P_0^{-1}f_j$ for the two weights agree (the inverse for the larger space restricts to the one for the smaller space) and satisfy, by Sobolev embedding, $|\psi_j|_b\le CA2^{-\alpha j}\min\{(r2^{-j})^{-\alpha_1},(r2^{-j})^{-\alpha_2}\}$. The sum over $j$ is $\le CAr^{-\alpha}$, and it equals $\psi$ by injectivity. $\square$

### 7.3 Proof of Theorem B(a)

For $a<w_0$ consider the statement
$$\mathsf{S}(a):\quad|\Psi|_b\le C_a\,r^{-w_0}\Big(\frac r{t_*}\Big)^a\ \text{ on }\{r\le c_at_*\},\ \ c_a>0 .$$
$\mathsf S(\kappa')$ is (7.5); note $\kappa'<3<w_0$. *Claim: $\mathsf S(a)$ with $a\ge\kappa'$ implies $\mathsf S(a')$ for all $a'<\min(a+1,w_0)$.* Let $\chi$ be a cutoff to $r\le c_{a}t_*$, equal to $1$ for $r\le\frac12c_{a}t_*$. Then
$$\mathcal P_0(\chi\Psi)=\chi\mathcal N-\chi(\mathcal P-\mathcal P_0)\Psi+[\mathcal P_0,\chi]\Psi,$$
and each term is bounded by $Cr^{-w_0}(r/t_*)^{a'}=Ct_*^{-a'}r^{-(w_0-a')}$: the first by (7.7), since $a+\kappa'>a+1$; the second because it is $O(r^{-w_0}(r/t_*)^{a+1})$; the third because it is supported in $r\sim t_*$ and is $O(t_*^{-w_0})$. As $0<w_0-a'<5$, Lemma 7.1 with $\alpha=w_0-a'$, and with $t_*$ as a parameter, gives $\mathsf S(a')$ for $a'\ge\kappa'$, and then for all smaller $a'$. After finitely many steps $\mathsf S(a)$ holds for all $a<w_0$, that is,
$$|\Psi|_b\le C_\alpha\,t_*^{-w_0+\alpha}\,r^{-\alpha}\quad\text{for all small }\alpha>0.\tag{7.8}$$
This is (a). $\square$

### 7.4 Proof of Theorem B(b)

Now $z_0<3$, (S) holds and $w_0=2+z_0<5$. The functions $\mathcal R_m{}_2Y_{2m}$ are annihilated by $\mathcal P_0$ and smooth across $r=r_+$ (from [M, Prop. 6.40]; check C1), $\mathcal R_m=1+O(1/r)$. Put $\mathcal R:=\sum_mc_m\mathcal R_m(r)\,{}_2Y_{2m}(\theta,\varphi_*)$ with $c_m=\kappa_2(z_0)Q_{2m}$. For small $\eta_1>0$ let $\varrho(t_*)=t_*^{1-\eta_1}$, $\chi_1=\chi_1(r/\varrho(t_*))$ a cutoff to $r\le2\varrho$, equal to 1 for $r\leq\varrho$, and
$$\psi_1:=\chi_1\big(\Psi-t_*^{-w_0}\mathcal R\big),\qquad \mathcal P_0\psi_1=\chi_1\mathcal N-\chi_1(\mathcal P-\mathcal P_0)\Psi+[\mathcal P_0,\chi_1]\big(\Psi-t_*^{-w_0}\mathcal R\big).$$
All terms are $O(t_*^{-w_0-\eta_2})$ for some $\eta_2>0$, with b-derivatives:

* By (7.8) with $\alpha=\frac12$: $(\mathcal P-\mathcal P_0)\Psi=O(\frac r{t_*}t_*^{-w_0+\frac12}r^{-\frac12})=t_*^{-w_0}O((r/t_*)^{\frac12})=O(t_*^{-w_0-\eta_1/2})$ on $r\le2\varrho$.
* By (7.7) and (7.8) with $\alpha=\frac12$: $\mathcal N=O\big((r/t_*)^{\kappa'}t_*^{-w_0+\frac12}r^{-\frac12}\big)=t_*^{-w_0}O\big((r/t_*)^{\kappa'-\frac12}\big)=O(t_*^{-w_0-\eta_1})$ on $r\le2\varrho$.
* The commutator is supported in $\varrho\le r\le2\varrho$. There
$$\Psi-t_*^{-w_0}\mathcal R=\big(\Psi-\Psi_0^{(w_0)}\big)+\big(\Psi_0^{(w_0)}-t_*^{-w_0}\textstyle\sum c_m\,{}_2Y_{2m}\big)+t_*^{-w_0}\big(\textstyle\sum c_m\,{}_2Y_{2m}-\mathcal R\big)$$
with $\Psi_0^{(w_0)}$ from Proposition 6.2(b). The third term is $t_*^{-w_0}O(1/r)$ and the second is $t_*^{-w_0}O(r/t_*)$ (recall $t=t_*+r$). In the first term, $\Psi_0'-\Psi_0^{(w_0)}$ has order $>w_0$ at $\iota^+$, so by (P3) and (7.4) it is $O(r^{-w_0-\eta'}(r/t_*)^{\kappa'})$ for some $\eta'>0$; at $r\sim t_*^{1-\eta_1}$ this equals $t_*^{-w_0}\cdot O\big(t_*^{-\eta'(1-\eta_1)+\eta_1(w_0-\kappa')}\big)$, which is $O(t_*^{-w_0-\eta'/2})$ if $\eta_1$ is small.

Since $\mathrm{supp}\,\psi_1\subset\{r\le2t_*\}$, these bounds imply $|\mathcal P_0\psi_1|_b\le Ct_*^{-w_0-\eta_2+\alpha}r^{-\alpha}$ for $0<\alpha<5$. Lemma 7.1 with $\alpha=\eta_2/2$ gives $|\psi_1|_b\le Ct_*^{-w_0-\eta_2/2}r^{-\alpha}$, which is (2.1). The description of $Q$ in terms of the data is Lemma 5.3 together with §8.1, and (2.2) is Lemma 8.2. $\square$



---

## 8. Genericity: proof of Theorem C

Let $1<z_0<3$ and assume (S), as in Theorem C.

### 8.1 The tail coefficient as a functional of the data at spatial infinity

Let $\mathcal Q$ be the Fréchet space of pairs $q=(\gamma',k')$ of smooth symmetric tensors on $\mathbb R^3\setminus0$, homogeneous of degree $-z_0$ and $-z_0-1$, which solve the linearised constraints at flat space, $\mathrm{div}\,\mathrm{div}\gamma'-\Delta\mathrm{tr}\gamma'=0$, $\mathrm{div}k'-d\,\mathrm{tr}k'=0$. For $D=(\gamma,k)\in\mathcal D_N$, $q(D)$ denotes the coefficient of $(r^{-z_0},r^{-z_0-1})$ in $(\gamma-\gamma_{b_0},k-k_{b_0})$. It lies in $\mathcal Q$, since the constraints linearise at leading order, and $D\mapsto q(D)$ is continuous, since norms of coefficients are part of the norms (1.1).

$q\in\mathcal Q$ determines the linearised electric and magnetic Weyl tensors at $t=0$ and, by finite propagation speed, a flat Weyl field $F_q$ on $\{|x|>|t|\}$, homogeneous of degree $-2-z_0$. If $D$ evolves to $g$ as in (H$_3$), then $\phi_{\mathsf S}^*g=g_{b_0}+\phi^*_{\mathsf S}h$ attains the data $D$ at $\Sigma_{\rm IVP}$, which is $\{t=\text{const}\}$ for large $r$, and $\phi_{\mathsf S}=\Lambda$ is an exact Lorentz boost near $I^0$. Hence $\Lambda^*D\mathrm{Riem}(h^{(z_0)})=F_{q(D)}$, i.e.
$$D\mathrm{Riem}_{\bar g}(h^{(z_0)})=\Lambda_*F_{q(D)}\qquad(\text{the field }F\text{ in Theorem B}).$$

**Lemma 8.1.** Let $q\in\mathcal Q$, $\psi_q=F_q(l,m,l,m)$. (i) $Q_q(\omega)=\lim_{t\uparrow r}r^{2+z_0}\psi_q(t,r\omega)$ exists in $C^\infty(S^2)$, and $\|Q_q\|_{L^2}\le C\|q\|_{H^{K}(S^2)}$ for some $K$. (ii) For a Lorentz boost $\Lambda$ write $\Lambda^{-1}(1,\omega)=A(\omega)(1,\tilde\omega)$. The light-cone coefficient of $\Lambda_*F_q$ is $Q_q^\Lambda(\omega)=A(\omega)^{-z_0}e^{2i\chi(\omega)}Q_q(\tilde\omega)$, with a phase $\chi$ depending smoothly on $\omega$ and $\Lambda$.

*Proof.* (i) Write $\psi_{\ell m}=r^{-2-z}f(\tau)$, $\tau=t/r$, $z=z_0$. (T$_\ell$) becomes
$$(1-\tau^2)f''+(4-2z\tau)f'+\Lambda_\ell f=0,\qquad\Lambda_\ell=(\ell-2)(\ell+3)+(2+z)(3-z)>0 .$$
For $\mathbf E=(1-\tau^2)|f'|^2+\Lambda_\ell|f|^2$ one finds $\mathbf E'=-2|f'|^2\,(4-(2z-1)\tau)\le2(2z-5)_+\,\mathbf E/(1-\tau^2)$. So $\mathbf E(\tau)\le\mathbf E(0)\big(\frac{1+\tau}{1-\tau}\big)^{(2z-5)_+}$ and $|f'|\le C\mathbf E(0)^{1/2}(1-\tau)^{-\max(\frac12,\,z-2)}$, which is integrable on $[0,1)$ because $z<3$. Thus $f(1)$ exists and $|f(1)|\le C(1+\ell)(|f(0)|+|f'(0)|)$ with $C$ independent of $\ell$. Since $f(0),f'(0)$ are the coefficients of $\psi_q,\partial_t\psi_q$ at $t=0,r=1$, which are differential expressions in $q$, (i) follows by summing over $\ell,m$, also with powers of $\ell$. (ii) On the cone, at $x=r(1,\omega)$: $\Lambda^{-1}x=rA(1,\tilde\omega)$, $\Lambda^{-1}l=A\tilde l$, $\Lambda^{-1}m=e^{i\chi}\tilde m+c\,\tilde l$, where $\tilde l,\tilde m$ belong to the flat tetrad at $\Lambda^{-1}x$; the term with $c$ drops out of $F(l,m,l,m)$ by antisymmetry. At a point at relative distance $s=|t-r|/r$ from the cone there is in addition a null rotation about $\tilde n$ with parameter $O(s)$. Its effect tends to 0: put $\mu_0:=\max(\frac12,z_0-2)<1$; by the bound for $f'$ in (i) and the ODE, $|f^{(i)}|\le Cs^{1-i-\mu_0}$ for $i\ge1$, and the flat equations (5)–(8), each of which costs one derivative, give $r^{2+z_0}|\Psi_i[F_q]|\le Cs^{1-i-\mu_0}$, $i=1,\dots,4$. (The modes of $\Psi_1,\Psi_2$ with $\ell\le1$, which these equations do not determine, are combinations of $r^{-4}|t-r|^{2-z_0}$ and, for $\Psi_2$ only, $r^{-3}|t-r|^{1-z_0}$, by the equations along $l$ in Lemma 3.6; they satisfy the same bounds.) So by (1.6) the null rotation changes $r^{2+z_0}\psi$ by $O(s^{1-\mu_0})$. In the limit, $(\Lambda_*F_q)(l,m,l,m)=A^2e^{2i\chi}(rA)^{-2-z_0}Q_q(\tilde\omega)$. $\square$ (Check F3 confirms (ii) numerically to $2\cdot10^{-12}$ with the complex phase.)

For $s\in\mathbb R^3$ let $\Lambda_s$ be the boost with parameter $s$ and
$$C_s:\mathcal Q\to\mathbb C^5,\qquad C_s(q)_m:=\int_{S^2}\overline{{}_2Y_{2m}}\;Q^{\Lambda_s}_q\,d\omega .$$
$C_s$ is real-linear, and $(s,q)\mapsto C_s(q)$ is continuous. By Theorem B(b), $(c_m)=\kappa_2(z_0)\,\mathsf D\,C_s(q(D))$, where $s$ is the parameter of $\phi_{\mathsf S}$ and $\mathsf D$ is a unitary $5\times5$ matrix: in Theorem B the spherical harmonics refer to the axis $\mathfrak a$ of the final black hole, here to a fixed axis. As $\kappa_2(z_0)\neq0$, $(c_m)\ne0$ if and only if $C_s(q(D))\ne0$.

**Explicit solutions.** For a real symmetric trace-free matrix $C$ and a function $f$ of one variable let $\chi=\frac{f(t+r)-f(t-r)}r$, and, with $L=\Delta_{\mathbb R^3}$,
$$h^{\rm el}_{ij}=C_{ij}L^2\chi-(C_{il}\partial_l\partial_j+C_{jl}\partial_l\partial_i)L\chi+\tfrac12\partial_i\partial_jC_{kl}\partial_k\partial_l\chi+\tfrac12\delta_{ij}L\,C_{kl}\partial_k\partial_l\chi,\quad h_{0\mu}=0 .\tag{8.1}$$
This is trace-free, divergence-free and solves $\Box h=0$, so $D\mathrm{Ric}(h)=0$ for $r>0$, $r\ne|t|$ (check A2). Take $f(y)=|y|^{5-z_0}$, or $f(y)=y^3\log|y|$ if $z_0=2$. Then $h^{\rm el}$ is homogeneous of degree $-z_0$; for $z_0=2$ this uses that (8.1) vanishes for $f=y^3$. Let $h^{\rm mag}:=\mathrm{curl}\,h^{\rm el}$, $(\mathrm{curl}\,h)_{ij}=\varepsilon_{ikl}\partial_kh_{lj}$, where now $f(y)=|y|^{6-z_0}$, or $y^4\log|y|$. For $t>r$ these fields are smooth across $r=0$, and at $r=0$
$$E[h^{\rm el}]=-\tfrac25f^{(7)}(t)\,C,\quad B[h^{\rm el}]=0;\qquad E[h^{\rm mag}]=0,\quad B[h^{\rm mag}]=\tfrac25f^{(8)}(t)\,C .\tag{8.2}$$
Here $f^{(7)}(t)=\prod_{j=0}^6(5-z_0-j)\,t^{-2-z_0}$ and $f^{(8)}(t)=\prod_{j=0}^7(6-z_0-j)\,t^{-2-z_0}$, resp. $-36t^{-4}$ and $-144t^{-4}$ for $z_0=2$. None of these vanishes for $1<z_0<3$. The part of $\chi$ containing $f(t-r)$ contributes $O(r^{-5}|t-r|^{3-z_0})$ to $\psi$, up to a logarithm if $z_0=2$, hence nothing to the light-cone coefficient. So the light-cone coefficients from the inside and from the outside agree, and by Lemma 3.2 their $\ell=2$ components are $\kappa_2(z_0)^{-1}$ times those of $2(E-iB)_{ij}m^im^j|_{r=0,t=1}$. Let $V\subset\mathcal Q$ be the 10-dimensional space of the data at $t=0$ of all $h^{\rm el}+h^{\rm mag}$. We have shown:
$$C_0|_V:V\to\mathbb C^5\ \text{is an isomorphism of real vector spaces}.\tag{8.3}$$

**Lemma 8.2 (formula (2.2)).** Let $F$ be a flat Weyl field on $\{|x|>|t|\}$, homogeneous of degree $-2-z$, $1<z<3$, with $\ell=2$ light-cone coefficients $Q_{2m}$, and define $E^0,B^0$ by $\sum_m\kappa_2(z)Q_{2m}\,{}_2Y_{2m}=2(E^0-iB^0)_{ij}m^im^j$. Then (2.2) holds.
*Proof.* Only the part of $F$ of total angular momentum 2 matters. It is determined by its $\psi$: if $\psi=0$, then (5)–(8) give successively $\eth\Psi_1=0$, $\eth\Psi_2=0$, $\eth\Psi_3=0$, $\eth\Psi_4=0$ in the $\ell=2$ sector, where $\eth$ is injective on spin weights $1,0,-1,-2$. As (T$_2$) has two independent homogeneous solutions, this part is a sum of fields (8.1), and curls of such fields, in which $f(t+r)$ and $f(t-r)$ have independent coefficients. (For $z=2$ the homogeneous solutions are spanned by those of $\chi=[f(t+r)-f(t-r)]/r$ and of $\chi=(t+r)^3/r$.) For a radial function $\chi$ the spherical means are $\langle\partial_i\partial_j\chi\rangle=\frac13\delta_{ij}L\chi$ and $\langle\partial_i\partial_j\partial_k\partial_l\chi\rangle=\frac1{15}(\delta_{ij}\delta_{kl}+\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk})L^2\chi$, so $\langle h^{\rm el}_{ij}\rangle=(1-\frac23+\frac1{15})C_{ij}L^2\chi=\frac25C_{ij}\partial_t^4\chi$ and $\langle E_{ij}\rangle=-\frac12\partial_t^2\langle h_{ij}\rangle$. Hence outside the light cone $\langle E_{ij}\rangle=r^{-1}\big[a_{ij}(t+r)^{-1-z}+a'_{ij}(r-t)^{-1-z}\big]$, where $a_{ij}$ comes from the ingoing part, which alone determines $Q_{2m}$. The field inside the cone which is regular at $r=0$ and has the same ingoing part has $\langle E_{ij}\rangle=r^{-1}a_{ij}\big[(t+r)^{-1-z}-(t-r)^{-1-z}\big]\to-2(1+z)a_{ij}t^{-2-z}$ as $r\to0$; so $E^0=-2(1+z)a$. At $t=0,r=1$: $\langle E\rangle=a+a'$, $\langle\partial_tE\rangle=(1+z)(a'-a)$, so $\langle\partial_tE\rangle-(1+z)\langle E\rangle=-2(1+z)a=E^0$. The argument for $B$ is the same, using that the dual of a flat Weyl field is a flat Weyl field. $\square$ (Check B3/B4 confirms (2.2) numerically to $10^{-11}$.)

*Remark.* (2.2) is Kirchhoff's formula $u(t,0)=\partial_t\big(t\langle u_0\rangle_{|x|=t}\big)+t\langle u_1\rangle_{|x|=t}$ for the Cartesian components of $E$ and $B$, which solve the flat wave equation: for data $u_0$, $u_1$ homogeneous of degree $-2-z$, $-3-z$ the right-hand side is $t^{-2-z}\langle u_1-(1+z)u_0\rangle_{|x|=1}$. This is an independent derivation, and it makes sense for all $z$.

**The amplitude in terms of $\gamma$ and $k$.** The means in (2.2) can be expressed through the leading coefficients $(\gamma',k')$ of the data themselves. Let $n=x/|x|$, $(n\times a)_{ij}:=\varepsilon_{ikl}n_ka_{lj}$ for a tensor and $(n\times v)_i:=\varepsilon_{ikl}n_kv_l$ for a vector, let angular brackets be means over the unit sphere, $[\,\cdot\,]$ the symmetric trace-free part, and let the sign of $k$ be that of $k=\frac12\mathcal L_\nu\gamma$, $\nu$ the future unit normal ([H, Definition 3.12]; in the proof of [H, Proposition 5.25] the opposite sign is used). *For $q=(\gamma',k')\in\mathcal Q$ and $F=F_q$, (2.2) reads*
$$\begin{aligned}E^0&=\Big[\tfrac{z_0^2-1}2\Big((3-z_0)\big\langle2\,n\otimes\gamma'n-(\mathrm{tr}\gamma')\,n\otimes n\big\rangle+(z_0-2)\langle\gamma'\rangle\Big)-z_0\big\langle(2-z_0)\,n\otimes k'n+z_0\,k'\big\rangle\Big],\\
B^0&=\Big[(1-z_0^2)\,\langle n\times k'\rangle+\tfrac{z_0(z_0-2)}2\big\langle(4-z_0)\,(n\times\gamma'n)\otimes n+z_0\,n\times\gamma'\big\rangle\Big].\end{aligned}\tag{8.6}$$
*Proof.* At $t=0$ the linearised equations give $E=\mathrm{Ric}'(\gamma')$ (the linearised Ricci tensor of the 3-metric), $B=-\mathrm{curl}\,k'$, $\partial_tE=-\mathrm{curl}\,B$, $\partial_tB=\mathrm{curl}\,E$. All derivatives can be removed with $\langle\partial_kf\rangle=(2-p)\langle n_kf\rangle$ for $f$ homogeneous of degree $-p$, which is Gauss' theorem on a shell. $\square$ (Check F5.)

If the final boost is zero, (8.6) gives the amplitudes directly: $\sum_mc_m\,{}_2Y_{2m}=2(E^0-iB^0)_{ij}m^im^j$; for a small boost they change by $O(|\mathsf S|)$. For example, for data with expansions in integer powers of $1/r$ and $z_0=2$ the $t_*^{-4}$ tail has the tidal tensors
$$E^0=\big[3\,\langle n\otimes\gamma'n\rangle-\tfrac32\langle(\mathrm{tr}\gamma')\,n\otimes n\rangle-4\,\langle k'\rangle\big],\qquad B^0=-3\,\big[\langle n\times k'\rangle\big].$$

### 8.2 Data with prescribed leading coefficient

**Lemma 8.3.** Let $D_0\in\mathcal D_N$. There are $\lambda_0>0$ and a map $\{v\in V:|v|<\lambda_0\}\to\mathcal D_N$, $v\mapsto D(v)$, with $D(0)=D_0$, $q(D(v))=q(D_0)+v$, and $D(v)\to D_0$ in all norms (1.1) as $v\to0$.

*Proof.* Let $\Phi(\gamma,k)=(R(\gamma)-|k|^2+(\mathrm{tr}k)^2,\ \mathrm{div}k-d\,\mathrm{tr}k)$ be the constraint map, $P=D_{D_0}\Phi$, and $\bar P(\gamma',k')=(\mathrm{div}\,\mathrm{div}\gamma'-\Delta\mathrm{tr}\gamma',\mathrm{div}k'-d\,\mathrm{tr}k')$ its flat model. Put $\alpha:=N+\epsilon_0$; note $\alpha-1>1$.

*Step 1: formal solution.* Let $D_1=D_0+\chi(r)v$ with a cutoff $\chi=1$ for large $r$. As $\bar Pv=0$, $\Phi(D_1)$ is $O(|v|)$, and its exponents are of the form $\zeta+2$ with $\zeta\in\mathcal E_0$, $\mathrm{Re}\,\zeta\ge z_0+1>2$ (products of $v$ with the $r^{-1}$ and faster terms of $D_0$, and of $v$ with itself), with remainder order $\geq\alpha+2$. We remove them successively by adding $\chi r^{-\zeta}(\log r)^j\gamma''(\omega)$ and $\chi r^{-\zeta-1}(\log r)^jk''(\omega)$. For this we need that the indicial operator $N(\bar P,\zeta)$ on $S^2$ is surjective. Its adjoint is the indicial operator of $\bar P^*(\mathsf N,X)=(\partial_i\partial_j\mathsf N-\delta_{ij}\Delta\mathsf N,\,-\partial_{(i}X_{j)}+\delta_{ij}\mathrm{div}X)$ on fields homogeneous of degree $\bar\zeta-1$. $\bar P^*(\mathsf N,X)=0$ forces $\partial_i\partial_j\mathsf N=0$ and $\partial_{(i}X_{j)}=0$: $\mathsf N$ is affine and $X$ is Killing, of degree 0 or 1. So the adjoint is injective for $\mathrm{Re}\,\zeta>2$, and as $\bar P\bar P^*$ is elliptic (in the sense of Douglis–Nirenberg), $N(\bar P,\zeta)$ is surjective. Powers of $\log r$ are handled from the highest one downwards. Each correction has exponent in $\mathcal E_0$ and creates only new errors with real parts larger by at least 1. After finitely many steps we obtain $D_2(v)$, polynomial in $v$, with $q(D_2(v))=q(D_0)+v$ and $\Phi(D_2(v))=O(|v|)$ in $H_b^{\infty,\alpha+2}$.

*Step 2: a right inverse.* Let $\mathcal X^s=\bar H_b^{s+2,\alpha}\times\bar H_b^{s+2,\alpha+1}$, $\mathcal Y^s=\bar H_b^{s,\alpha+2}\times\bar H_b^{s+1,\alpha+2}$ on $\Sigma_{\rm IVP}$ (extendible at $r=\mathfrak m_0$; relative to the b-density $\frac{dr}rd\omega$), so $P:\mathcal X^s\to\mathcal Y^s$. We claim that $P$ has a right inverse $\mathcal X^s\leftarrow\mathcal Y^s$, bounded for every $s\ge0$. Consider $u=(\mathsf N,X)$ in the closure $\mathcal H$ of $C_c^\infty(\{r>\mathfrak m_0\})$ in $H_b^{2,1-\alpha}\times H_b^{1,1-\alpha}$ (growth up to $r^{\alpha-1}$ allowed). The key estimate is
$$\|u\|_{\mathcal H}\le C\big(\|(P^*u)_1\|_{r^{\alpha-3}L^2_b}+\|(P^*u)_2\|_{r^{\alpha-2}L^2_b}\big).\tag{8.4}$$
(a) *Local estimate.* $(P^*u)_1$ determines $\nabla^2\mathsf N$ algebraically up to terms of lower order, and $(P^*u)_2$ determines $\nabla_{(i}X_{j)}$; so on bounded sets the $H^2\times H^1$ norm of $u$ is controlled by $P^*u$ and $\|u\|_{L^2}$, by Korn's inequality, in view of the zero boundary values. (b) *Near infinity.* For the flat operator and $u$ supported in $r>R$ the estimate without a lower order term follows by Mellin transform in $r$: the only homogeneous solutions of $\bar P^*u=0$ have degree 0 or 1, and $\alpha-1>1$. The coefficients of $P^*-\bar P^*$ decay, so it persists for $R$ large. (a) and (b) give (8.4) with an additional term $C\|u\|_{L^2(\text{compact})}$. (c) *Injectivity.* Let $u\in\mathcal H$, $P^*u=0$. This is a system of finite type: it expresses $\nabla^2\mathsf N$ and $\nabla\nabla X$ linearly in $(\mathsf N,\nabla\mathsf N,X,\nabla X)$, so $u$ is determined by its 1-jet at one point. At $r=\mathfrak m_0$ we have $\mathsf N=0$, $d\mathsf N=0$, $X=0$, and then $\nabla_{(i}X_{j)}=0$ from $P^*u=0$ gives $\nabla X=0$. So $u=0$. The extra term is removed by the usual compactness argument.

By (8.4) and Lax–Milgram, $PWP^*:\mathcal H\to\mathcal H^*$ is invertible, where $W=\mathrm{diag}(r^{3-2\alpha},r^{1-2\alpha})$ are the weights (relative to $r^2drd\omega$) that make $(W P^*u)$ a pair of weights $(\alpha,\alpha+1)$. $PWP^*$ is an elliptic system in the sense of Douglis–Nirenberg, of order 4 in $\mathsf N$ and 2 in $X$, with Dirichlet conditions; by elliptic regularity up to $r=\mathfrak m_0$ and scaling on dyadic annuli, $G:=WP^*(PWP^*)^{-1}:\mathcal Y^s\to\mathcal X^s$ is bounded for all $s\ge0$, and $PG=1$.

*Step 3: exact solution.* We seek $D(v)=D_2(v)+Gy$, that is $y=-\Phi(D_2(v))-\big[\Phi(D_2(v)+Gy)-\Phi(D_2(v))-PGy\big]$. For fixed large $s$ and small $v$ the right-hand side is a contraction on a small ball of $\mathcal Y^s$, and $\|y\|_{\mathcal Y^s}\le C_s|v|$. For $|v|<\lambda_0$, with $\lambda_0$ determined by one $s=s_1$, $Gy=WP^*u$ where $u$ solves a nonlinear elliptic system with smooth coefficients, whose linearisation is close to $PWP^*$; so $u$, and hence $Gy$, is smooth up to the boundary with b-regularity of every order. By uniqueness the bound $\|y\|_{\mathcal Y^s}\le C_s|v|$ holds for each $s$ as soon as $v$ is small depending on $s$, which gives the convergence in all norms. The correction $Gy$ has order $\alpha=N+\epsilon_0$, resp. $\alpha+1$, so $q$ is unchanged. For small $v$ the smallness condition in (1.1) continues to hold. $\square$

(Variational right inverses of this kind are due to Corvino and Schoen; see Chruściel–Delay [CD] for weighted versions. The proof above is self-contained because of the free inner boundary, at which no condition is imposed on the data.)

### 8.3 Conclusion

**$C_s|_V$ is an isomorphism for every boost.** First let $\Lambda_s$ be a boost along the $z$-axis. It preserves the half-planes $\varphi=\text{const}$, so $\tilde\omega=(\tilde\theta(\theta),\varphi)$, $A=A(\theta)>0$ and $\chi=0$. For $q\in V$ the function $Q_q=\sum_mq_m\,{}_2Y_{2m}$ has only $\ell=2$ components, and $q\mapsto(q_m)$ is an isomorphism $V\to\mathbb C^5$ by (8.3). Writing ${}_2Y_{2m}={}_2S_m(\theta)e^{im\varphi}$,
$$C_s(q)_m=\lambda_m(s)\,q_m,\qquad\lambda_m(s)=2\pi\int_0^\pi{}_2S_m(\theta)\,{}_2S_m(\tilde\theta(\theta))\,A(\theta)^{-z_0}\sin\theta\,d\theta>0,\tag{8.5}$$
because each ${}_2S_m$ is a multiple of one of $(1\pm\cos\theta)^2$, $\sin\theta(1\pm\cos\theta)$, $\sin^2\theta$ and has no zero in $(0,\pi)$. For a general direction write $\Lambda_s=\mathsf R\Lambda_{s'}\mathsf R^{-1}$ with a rotation $\mathsf R$ and a boost $\Lambda_{s'}$ along the $z$-axis. $V$ is invariant under rotations, and $C_s(q)=\mathsf D(\mathsf R)\,C_{s'}(\mathsf R^*q)$ with an invertible matrix $\mathsf D(\mathsf R)$. (Check F3 evaluates $\lambda_m(s)$.)

**The set $\mathcal U$.** Choose $s_0$ such that the parameter $s$ of $\phi_{\mathsf S}$ satisfies $|s|\le s_0$ for all data in $\mathcal D_N$ (in [H], $|\mathsf S|$ is small with the data). Define
$$\mathcal U:=\{D\in\mathcal D_N:\ C_s(q(D))\ne0\ \text{ for all }|s|\le s_0\}.$$
For $D\in\mathcal U$ we have $(c_m)\neq0$, whatever the value of the final boost.

*Open:* $(s,D)\mapsto C_s(q(D))$ is continuous and $\{|s|\le s_0\}$ is compact. By Lemma 8.1(i) finitely many derivatives suffice.

*Dense:* let $D_0\in\mathcal D_N$ and $D(v)$ as in Lemma 8.3. $D(v)\notin\mathcal U$ if and only if $C_s(q(D_0))+C_s(v)=0$ for some $|s|\le s_0$, i.e. $v=-(C_s|_V)^{-1}C_s(q(D_0))$. So the exceptional $v$ lie in the image of the ball $\{|s|\le s_0\}\subset\mathbb R^3$ under a smooth map to $V\cong\mathbb R^{10}$ (smooth in $s$ by Lemma 8.1(ii), as $Q_q$ is smooth). This is a closed set of measure zero. Hence there are $D(v)\in\mathcal U$ arbitrarily close to $D_0$. $\square$

### 8.4 Proof of Corollary D

The functions $\mathcal R_m(r)\,{}_2Y_{2m}$ are linearly independent on every shell $r_1\le r\le r_2$ (the $\mathcal R_m$ are nonzero rational functions), so $\sum c_m\mathcal R_m\,{}_2Y_{2m}\not\equiv0$ there if $(c_m)\neq0$, and (2.1) gives the two-sided bound for $\Psi$. $\Psi$ is a smooth function of $(h,\partial h,\partial^2h)$ and of $(r,\omega)$ that vanishes for $h=0$ (§7.1); hence $|\Psi|\le C\sum_{|\alpha|\le2}|\partial^\alpha h|$ on the shell. $\square$


---

## 9. The metric modulo gauge: proofs of Theorem E and Corollary F

So far the sharp rate was established for the curvature scalar $\Psi$. It is now transferred to the metric. The gauge part of $h$ decays more slowly than $\Psi$, and it has to be removed step by step; each step gains one power of $t_*^{-1}$.

**Notation.** $\mathsf Gu=u-\frac12(\mathrm{tr}_{g_b}u)g_b$; $\delta^*$ is the symmetric gradient of $g_b$, so $\delta^*\omega=\frac12\mathcal L_{\omega^\sharp}g_b$. As in [H], $\Upsilon(u):=\delta_{g_b,E^\Upsilon}\mathsf Gu$ is the linearised gauge 1-form, $\Box^\Upsilon\omega:=2\Upsilon(\delta^*\omega)$, and $L_b:=D_{g_b}\mathrm{Ric}+\delta^*_{E^{\mathcal C}}\Upsilon$ is the linearised gauge-fixed Einstein operator, with the parameters fixed in [H]. These operators have $t_*$-independent coefficients; a hat denotes the induced operator on stationary tensors. In a hatted operator we allow tensors depending on $t_*$ as a parameter. $L_b-\hat L_b$ and $\Box^\Upsilon-\hat\Box^\Upsilon$ consist of terms with $t_*$-derivatives and are of the form $r^{-2}O(r/t_*)$ as b-operators. The functions and tensors live on $r\ge\hat r$ with $\hat r\in(r_-,r_+)$ between the Cauchy horizon and the event horizon. [H] takes the boundary at $r=\mathfrak m_0$. The choice is inconsequential (cf. [H, Remark 13.2]): for $r_-<r<r_+$ the function $-r$ is a time function and the stationary operators are hyperbolic in $r$; so elements of kernels extend uniquely to smaller $r$, elements of the kernels of the adjoints (supported distributions) vanish for $r<r_+$, and kernels, cokernels and solvability do not depend on $\hat r$. (H$_3$), and with it (7.1), hold on $r\ge\hat r$ for any such $\hat r\geq\mathfrak m_0$. $\bar H_b^{s,-p}$ denotes the b-Sobolev space of order $s$ of tensors with growth at most $r^{p}$ in the $L^2$-sense with respect to $\frac{dr}rd\omega$. For $\ell=2,3$ let
$$\mathcal H_\ell:=\{h^{(-\ell)}_{b,\mathrm s\ell}(\mathsf S)+h^{(-\ell)}_{b,\mathrm v\ell}(\mathsf V)\}$$
be the space of physical states of [H, Proposition 8.14]: stationary, in $\ker D_{g_b}\mathrm{Ric}\cap\ker\Upsilon$, with leading term $\underline h_{\mathrm s\ell}(\mathsf S)+\underline h_{\mathrm v\ell}(\mathsf V)\sim r^\ell$ and an error $O(r^{\ell-\epsilon_*})$. Here $\epsilon_*>0$ is a small fixed number, the smallest gap in the expansions of [H] that are used below ($\epsilon_*\leq\epsilon_{\rm ind}$ in the notation of [H]). Let $\mathbf B\subset\mathbb R\oplus\mathbb R^3$ be the space of $\dot b=(\dot{\mathfrak m},\dot{\mathfrak a})$ with $\dot{\mathfrak a}\parallel\mathfrak a$ if $\mathfrak a\ne0$, and all of $\mathbb R\oplus\mathbb R^3$ if $\mathfrak a=0$.

### 9.1 Stationary solutions

What is used about the zero energy operators, for $s\ge3$ and for $p$ such that $-p$ is not the real part of an indicial root:

* **(Z1)** For $p>0$ the operator $\hat\Box^\Upsilon:\{\omega\in\bar H_b^{s,-p}:\hat\Box^\Upsilon\omega\in\bar H_b^{s-1,-p+2}\}\to\bar H_b^{s-1,-p+2}$ is onto. It has a right inverse $\mathsf R^\Upsilon_p$ which does not depend on $s$ and is bounded for each $s$.
* **(Z2)** For $0<p<4$ the operator $\hat L_b$ between the corresponding spaces is Fredholm. It has a linear right inverse $\mathsf R_p$ on its range, $\hat L_b\mathsf R_pf=f$, which does not depend on $s$ and is bounded for each $s$.

*Reason.* Both operators are Fredholm at every weight that is not the real part of an indicial root; this is how [H] argues in Step 0 of the proof of Proposition 8.14, and only the invertibility of the normal operator depends on the weight. The cokernel at the weight $-p<0$ is the space of those elements of the kernel of the adjoint operator which have the correspondingly stronger decay. So it is contained in the cokernel at small positive weights, which is $0$ for $\hat\Box^\Upsilon$ [H, Lemma 6.13], and for $\hat L_b$ it is finite-dimensional and independent of $s$ [H, Proposition 8.11]. The kernels are finite-dimensional and consist of smooth tensors. Hence the inverse which takes values in the complement $\{\langle\cdot,f_j\rangle=0\ \forall j\}$ of the kernel, for suitable $f_1,\dots,f_d\in C_c^\infty$, has the stated properties. $\square$

**Lemma 9.1 (stationary solutions with growth below $r^4$).** Let $u$ be stationary, smooth on $r\ge\hat r$, $\hat L_bu=0$ and $|u|_b\le Cr^p$ with $p<4$. Then
$$u=\delta^*(\omega_0+t_*\xi^\flat)+\dot g_b(\dot b)+h_2+h_3$$
with a stationary 1-form $\omega_0$, a Killing field $\xi$ of $g_b$, $\dot b\in\mathbf B$ and $h_\ell\in\mathcal H_\ell$. More precisely, the space of all these $u$ has a finite basis $(h_\sigma)$ of tensors
$$\begin{gathered}h_\sigma=\delta^*(\omega_\sigma+t_*\xi_\sigma^\flat)+\dot g_b(\beta_\sigma)+h_\sigma^{\rm phys},\\ h_\sigma=r^{p_\sigma}\big(v_\sigma(\omega)+O(r^{-\epsilon_*})\big)\ \text{ with }0\le p_\sigma<4,\quad\text{ or }\quad h_\sigma=O(r^{-1})\ \ (\text{put }p_\sigma:=-1),\end{gathered}\tag{9.1}$$
such that the $v_\sigma$ belonging to the same exponent $p_\sigma\ge0$ are linearly independent, $|\omega_\sigma|_b\le Cr^{q_\sigma}(1+\log r)$ with $q_\sigma\le\max(p_\sigma+1,1)$, $\beta_\sigma\in\mathbf B$ is nonzero only for $p_\sigma=-1$, and $h_\sigma^{\rm phys}\neq0$ only for elements of $\mathcal H_2$ ($p_\sigma=2$) and $\mathcal H_3$ ($p_\sigma=3$).

*Proof.* $u$ is polyhomogeneous [H, Lemma 2.13], and its leading term $r^{-\lambda}v(\omega)$ belongs to an indicial root $\lambda$ of $\hat L_b$ with $\lambda>-4$, or $u$ decays. By [H, Lemma 8.4] all indicial roots are simple, and those in $(-4,0]$ are, with $\lambda_{\ell,\ell+j}=\lambda^\Upsilon_{\mathrm s\ell,\ell+j}\in(\ell+j,\ell+j+\frac14)$:

| type | roots in $(-4,0]$ | type | roots in $(-4,0]$ |
|---|---|---|---|
| s0 | $1-\lambda_{0,1},\ 0$ | v1 | $\mathbf{-1}$ |
| s1 | $1-\lambda_{1,1},\ \mathbf{-1},\ 1-\lambda_{1,2}$ | v2 | $-1,\ -2^{*}$ |
| s2 | $0,\ 1-\lambda_{2,2},\ -2^{*},\ 1-\lambda_{2,3}$ | v3 | $-2,\ -3^{*}$ |
| s3 | $-1,\ 1-\lambda_{3,3},\ -3^{*},\ 1-\lambda_{3,4}$ | v4 | $-3$ |
| s4, s5 | $-2,\ 1-\lambda_{4,4}$; $\ -3$ | | |

(the roots of [H] with superscript $\mathcal C$ which are $\leq0$ have real part $<-100$). For each of these roots except the two in bold face, every indicial solution is the leading term of an element of $\ker\hat L_b$: for the starred ones an element of $\mathcal H_2$, $\mathcal H_3$ [H, Proposition 8.14]; for the others a pure gauge tensor $\delta^*\omega_\sigma$ with $\omega_\sigma\sim r^{p_\sigma+1}$, $p_\sigma=-\lambda$ ([H, Proposition 6.18(4)–(7)], and for $1-\lambda_{4,4}$ the paragraph after that proposition), or, for the s0 root $0$, $\delta^*(\omega_\sigma+t_*\partial_{t_*}^\flat)$ with $\omega_\sigma\sim r$ [H, Proposition 6.18(1)]. Subtracting such elements we remove the leading terms one after the other, starting with the largest growth.

*The s1 and v1 roots $-1$.* When all terms growing faster than $r$ and the other terms of order $r$ have been removed, the remainder $u'\in\ker\hat L_b$ has a leading term $r\,v(\omega)$ of types s1, v1. By [H, Proposition 6.18(2),(3)] there are $\mathsf S\in\mathbf S_1$, $\mathsf V\in\mathbf V_1$ such that $u'':=u'-\breve h^2_{b,\mathrm s1}(\mathsf S)-\breve h^1_{b,\mathrm v1}(\mathsf V)=O(r^{1-\epsilon_*})$ with the tensors $\breve h$ defined there; these need not lie in $\ker\hat L_b$. Pair $\hat L_bu''=-\hat L_b(\breve h^2_{b,\mathrm s1}(\mathsf S)+\breve h^1_{b,\mathrm v1}(\mathsf V))$ with the dual states $h^*=h^*_{b,\mathrm s1}(\mathsf S'),h^*_{b,\mathrm v1}(\mathsf V')$ of [H, Proposition 7.3], which are supported distributions in $\ker\hat L_b^*$ of size $O(r^{-2})$. The left-hand side gives 0: the boundary term at $r=\varrho\to\infty$ is $O(\varrho^{1-\epsilon_*}\,\varrho^{-2}\,\varrho^{-2}\,\varrho^{3})$. So by [H, Lemma 8.15] $\mathsf S=0$, and $\langle\mathbf a(\mathsf V),\mathfrak a\times\mathbf a(\mathsf V')\rangle=0$ for all $\mathsf V'$, where $\mathbf a(\mathsf V)\in\mathbb R^3$ is the axis of $\mathsf V$. Hence $\mathbf a(\mathsf V)\parallel\mathfrak a$ or $\mathfrak a=0$. Then $\mathsf V$ corresponds to a rotation $\xi$ which is a Killing field of $g_b$, and $\breve h^1_{b,\mathrm v1}(\mathsf V)=\delta^*(\omega_\sigma+t_*\xi^\flat)\in\ker\hat L_b$ with $\omega_\sigma\sim r^2$ [H, Remarks 6.17 and 6.19]. So this is again of the form (9.1), with $p_\sigma=1$, and $u''\in\ker\hat L_b$.

After the roots in $(-1,0]$ have been treated as before, the remainder decays. By [H, Proposition 8.11] it is a combination of $\dot g_b(\dot b)+\delta^*\dot\omega_b(\dot b)$, $\dot b\in\mathbb R^4$, with $|\dot\omega_b(\dot b)|_b\le C(1+\log r)$ [H, Proposition 8.9], and of $\delta^*\omega^{(0)}_{b,\mathrm s1}(\mathsf S)$ with $\omega^{(0)}_{b,\mathrm s1}(\mathsf S)=O(1)$. If $\mathfrak a\ne0$ and $\dot{\mathfrak a}\perp\mathfrak a$, then $\dot g_b(0,\dot{\mathfrak a})=-\mathcal L_{\mathsf v\times x}g_b$ with $\mathsf v\times\mathfrak a=\dot{\mathfrak a}$ [H, Remark 8.10], so this part is of the form $\delta^*\omega_\sigma$ with $\omega_\sigma=O(r)$. $\square$

**Lemma 9.2 (the Teukolsky scalar).** Let $\mathsf T$ be the linearisation of $h\mapsto\Psi[g_b+h]$ at $h=0$ and $\mathsf T_0$ its restriction to stationary tensors.

(i) $\mathsf T(\delta^*\omega)=0$ for every, also time-dependent, 1-form $\omega$, and $\mathsf T(\dot g_b(\dot b))=0$ for constant $\dot b$.

(ii) $\mathsf T_0$ is an isomorphism (of real vector spaces) from $\mathcal H_2$ onto $\{\sum_mc_m\mathcal R_m\,{}_2Y_{2m}:c\in\mathbb C^5\}$: if $(E,B)$ is the constant tidal tensor of the leading term of $h\in\mathcal H_2$ (Lemma 4.1) and $2(E-iB)_{ij}m^im^j=\sum_mc_m\,{}_2Y_{2m}$, then $\mathsf T_0h=\sum_mc_m\mathcal R_m\,{}_2Y_{2m}$.

(iii) If $h\in\mathcal H_2\oplus\mathcal H_3$ and $\mathsf T_0h=0$ on a shell $r_1\le r\le r_2$, $r_1>r_+$, then $h=0$.

*Proof.* By (7.4) $\Psi-\Psi_0'$ is quadratic in $h$, so $\mathsf T$ is the linearisation of $\Psi_0'$. (i) If a metric is obtained from $g_b$ by a diffeomorphism $\varepsilon$-close to the identity, or if it is $g_{b+\varepsilon\dot b}$, then it is of type D and its principal tetrad is $O(\varepsilon)$-close to that of $g_b$. By (1.6) its $\Psi_0$ in the tetrad adapted to $g_b$ is $O(\varepsilon^2)$.

(ii) Since the leading term of $h$ is homogeneous of degree 2, and by the error bounds in [H, Proposition 8.14], $\mathsf T_0h=2(E-iB)_{ij}m^im^j+O(r^{-\alpha})$ for some $\alpha>0$, with b-derivatives. Hence $\mathsf T_0h-\sum_mc_m\mathcal R_m\,{}_2Y_{2m}$ is $O(r^{-\alpha})$, smooth across the horizon, and annihilated by $\mathcal P_0$, since $D_{g_b}\mathrm{Ric}(h)=0$. It vanishes by Lemma 7.1. If $c=0$, then $h=0$ by Lemma 4.1. So the map is injective, and both spaces have real dimension 10.

(iii) $\mathcal P_0$ separates in the harmonics ${}_2Y_{\ell m}(\theta,\varphi_*)$ [M, eq. (3)], and each coefficient of $\mathsf T_0h$ solves a linear second order ODE in $r$ with coefficients regular for $r>r_+$. So $\mathsf T_0h=0$ for all $r>r_+$. Write $h=h_2+h_3$. As $r\to\infty$, $\mathsf T_0h=R^0(l,m,l,m)+O(r^{1-\alpha})$, where $R^0$ is the curvature of the leading term of $h_3$, homogeneous of degree 1. Lemma 4.1 with $\ell=3$ gives $h_3=0$, and then $h_2=0$ by (ii). $\square$

### 9.2 Conserved charges

Let $\mathsf E:=D_{g_b}\mathrm{Ein}$. It is formally self-adjoint, and $\mathsf E(\mathcal L_Xg_b)=0$ for all $X$. Let $\xi$ be a Killing field of $g_b$: $\partial_{t_*}$, $\partial_{\varphi_*}$, resp. $\partial_{t_*}$ and the three rotations if $\mathfrak a=0$. Let $\zeta=\zeta(r)$ with $\zeta=0$ for $r<r_1$, $\zeta=1$ for $r>r_2$, and $W_\xi:=d\zeta\otimes_s\xi^\flat=\delta^*(\zeta\xi^\flat)$, which has compact support in $r$. Then $\mathsf E(\theta(t_*)W_\xi)=\theta'\mathsf E_1W_\xi+\theta''\mathsf E_2W_\xi$ with stationary operators $\mathsf E_1,\mathsf E_2$. For a tensor $k$ put, with $dv_{g_b}=dt_*\,d\mu$,
$$\mathcal Q_\xi[k](t_*):=\int\langle k,\mathsf E_1W_\xi\rangle\,d\mu-\partial_{t_*}\int\langle k,\mathsf E_2W_\xi\rangle\,d\mu .\tag{9.2}$$
Pairing $\mathsf E(k)$ with $\theta W_\xi$, $\theta\in C_c^\infty$, gives
$$\partial_{t_*}\mathcal Q_\xi[k]=-\int\langle\mathsf E(k),W_\xi\rangle d\mu .\tag{9.3}$$
For $k=\mathcal L_Xg_b$ this shows that $\mathcal Q_\xi$ is constant in time, and since $\mathcal Q_\xi[k](t_*)$ depends only on $k$ near time $t_*$, cutting off $X$ at a later time shows $\mathcal Q_\xi[\mathcal L_Xg_b]=0$.

*Values on linearised Kerr metrics.* If $k$ is stationary and $\mathsf E(k)=0$, then $\mathcal Q_\xi[k]=\int\langle k,\mathsf E_1W_\xi\rangle d\mu=-\int\langle\mathsf E(t_*k),W_\xi\rangle d\mu=-\int\zeta'(r)\mathsf F_\xi(r)\,dr$, where $\mathsf F_\xi(r)$ is the flux through the sphere of radius $r$ of the current $\mathsf E(t_*k)^\mu{}_\nu\xi^\nu$. This current is stationary and divergence-free, so $\mathsf F_\xi$ is constant and $\mathcal Q_\xi[k]=-\mathsf F_\xi$. An exact computation (check E2) gives
$$\mathcal Q_{\partial_{t_*}}[\dot g_b(\dot{\mathfrak m},\dot{\mathfrak a})]=-8\pi\dot{\mathfrak m},\qquad\mathcal Q_{\partial_{\varphi_*}}[\dot g_b(\dot{\mathfrak m},\dot{\mathfrak a})]=8\pi(\mathfrak m\dot{\mathfrak a}+\mathfrak a\dot{\mathfrak m})\qquad(\dot{\mathfrak a}\parallel\mathfrak a);\tag{9.4}$$
for $\mathfrak a=0$ and the rotation $\xi$ about the unit vector $u$ one gets $8\pi\mathfrak m\,u\cdot\dot{\mathfrak a}$, by symmetry. So $\mathsf J:\beta\mapsto(\mathcal Q_\xi[\dot g_b(\beta)])_\xi$ is an isomorphism of $\mathbf B$ onto $\mathbb R^2$, resp. $\mathbb R^4$. (Up to normalisation and signs of the individual components these are the pairings in [H, Lemma 8.12]. Only the invertibility of $\mathsf J$ is used.)

### 9.3 One step of the iteration

Let $\mathcal V_c:=\{t_*\ge T,\ \hat r\le r\le ct_*\}$. In the iteration $c$, $T$ and $\hat r$ change finitely many times ($c$ decreases, $T$ and $\hat r$ increase; $\hat r$ stays below $r_+-\epsilon_1$). $\epsilon$ is an arbitrarily small positive number, which is fixed at the beginning of each step, and all exponents used as weights are non-indicial. For $2<a<5$ consider the statement

> $\mathsf M(a)$: for every $\epsilon>0$ there is a diffeomorphism $\Phi$ from some $\mathcal V_c$ onto its image, with $\Phi-\mathrm{id}=O(t_*^{1-\kappa'})$ on compact $r$-sets, such that $k:=\Phi^*g-g_b$ satisfies $|k|_b\le C\,t_*^{-a}\,r^{a-1+\epsilon}$ on $\mathcal V_c$.

$\mathsf M(\kappa')$ holds with $\Phi=\mathrm{id}$ by (7.1), which reads $|h|_b\le Ct_*^{-\kappa'}r^{\kappa'-1+\delta}$. Here $\kappa'\in(2,3)$, $\kappa'<\kappa$, is arbitrary; for the $\nu$ prescribed in Theorem E take $\kappa'\ge2+\nu$. Only $a\ge\kappa'$ occurs below.

**Proposition 9.3.** Let $\mathsf M(a)$ hold and $a<a'<\min(a+1,5)$. Then for every $\epsilon>0$ there is $\Phi$ as in $\mathsf M(a)$ such that
$$\Phi^*g-g_b=\dot g_b(\beta(t_*))+h_2(t_*)+h_3(t_*)+e,\qquad|e|_b\le C\,t_*^{-a'}r^{a'-1+\epsilon},\tag{9.5}$$
with $\beta(t_*)\in\mathbf B$ and $h_\ell(t_*)\in\mathcal H_\ell$. With norms on these finite-dimensional spaces, and also for all $t_*\partial_{t_*}$-derivatives,
$$|\beta|\le Ct_*^{-a},\qquad\|h_2\|\le C\min(t_*^{-a},t_*^{-3+\epsilon}),\qquad\|h_3\|\le C\min(t_*^{-a},t_*^{-4+\epsilon}).$$

*Proof.* Let $\Phi_0$, $k$ be as in $\mathsf M(a)$, for a small $\epsilon$; the final loss will be $12\epsilon$. (All inequalities between weights used below are verified in check E5.) Let $\chi$ be a cutoff to $r\le ct_*$ which is 1 for $r\le\frac12ct_*$. Pointwise bounds $|f|_b\le Ar^q$ for functions supported in $r\le ct_*$ imply bounds in $\bar H_b^{s,-q-\epsilon}$ for all $s$, and conversely bounds in $\bar H_b^{s,-q}$ for all $s$ imply $|f|_b\le CAr^q$. The operators $\mathsf R$ do not depend on $t_*$; so bounds for $t_*\partial_{t_*}$-derivatives carry over.

*Step 1: gauge.* $f_1:=\chi\Upsilon(k)$ satisfies $|f_1|_b\le Ct_*^{-a}r^{a-2+\epsilon}$. Let $\omega_1:=-\mathsf R^\Upsilon_{a+2\epsilon}f_1$ and $k_1:=k+2\delta^*\omega_1$. By (Z1)
$$|\omega_1|_b\le Ct_*^{-a}r^{a+2\epsilon},\qquad|k_1|_b\le Ct_*^{-a}r^{a-1+2\epsilon}.$$
As $\Upsilon(2\delta^*\omega_1)=\Box^\Upsilon\omega_1$ and $\hat\Box^\Upsilon\omega_1=-\chi\Upsilon(k)$, we get $\Upsilon(k_1)=(1-\chi)\Upsilon(k)+(\Box^\Upsilon-\hat\Box^\Upsilon)\omega_1=O(t_*^{-a-1}r^{a-1+2\epsilon})$ on $\mathcal V_c$, because $1-\chi$ is supported where $r\sim t_*$.

*Step 2: equation.* $\mathrm{Ric}(g_b+k)=0$ and gauge invariance give $D_{g_b}\mathrm{Ric}(k_1)=D_{g_b}\mathrm{Ric}(k)=O(r^{-2}|k|_b^2)=O(t_*^{-2a}r^{2a-4+2\epsilon})$, which is $O(t_*^{-a-1}r^{a-2+2\epsilon})$ because $a\ge2$ and $r\le t_*$. With Step 1, $L_bk_1=O(t_*^{-a-1}r^{a-2+2\epsilon})$ on $\mathcal V_c$. The same bound holds for $(L_b-\hat L_b)k_1$ and for $[\hat L_b,\chi]k_1$, which is supported where $r\sim t_*$; hence
$$f_2:=\hat L_b(\chi k_1)=O(t_*^{-a-1}r^{a-2+2\epsilon})=O(t_*^{-a'}r^{a'-3+2\epsilon}).$$
For each $t_*$ the tensor $\chi k_1$ vanishes for large $r$, so $f_2$ is in the range of $\hat L_b$ at every weight. Let $k_2:=\mathsf R_{a'-1+3\epsilon}f_2$; here $a'-1+3\epsilon<4$. By (Z2)
$$|k_2|_b\le Ct_*^{-a'}r^{a'-1+3\epsilon}.$$

*Step 3: stationary solutions.* $k_3:=\chi k_1-k_2$ satisfies $\hat L_bk_3=0$ for each $t_*$ and has growth below $r^4$. By Lemma 9.1 $k_3=\sum_\sigma c_\sigma(t_*)h_\sigma$. Then
$$|(t_*\partial_{t_*})^jc_\sigma|\le C_j\,t_*^{-a},\qquad\text{and}\qquad|(t_*\partial_{t_*})^jc_\sigma|\le C_j\,t_*^{-1-p_\sigma+3\epsilon}\ \text{ if }p_\sigma\ge0.\tag{9.6}$$
The first bound follows from $|k_3|_b\le Ct_*^{-a}$ on a compact set on which the $h_\sigma$ are linearly independent. For the second one consider the shell $\frac c4t_*\le r\le\frac c2t_*$, where $|k_3|_b\le Ct_*^{-1+3\epsilon}$. By the first bound the terms with $p_\sigma=-1$ are $O(t_*^{-a})$ there. So $\sum_{p_\sigma\ge0}c_\sigma t_*^{p_\sigma}\big(x^{p_\sigma}v_\sigma(\omega)+O(t_*^{-\epsilon_*})\big)=O(t_*^{-1+3\epsilon})$ with $x=r/t_*$, and the functions $x^{p_\sigma}v_\sigma(\omega)$ on $[\frac c4,\frac c2]\times S^2$ are linearly independent. The same applies to $(t_*\partial_{t_*})^jk_3$. Consequently
$$|c_\sigma\omega_\sigma|_b\le Ct_*^{-a}r^{a+4\epsilon},\tag{9.7}$$
because $q_\sigma\le1<a$, or $p_\sigma\ge0$ and $q_\sigma\le p_\sigma+1$; in the latter case use the first bound in (9.6) if $p_\sigma+1\le a+3\epsilon$, and the second one if $p_\sigma+1>a+3\epsilon$.

*Step 4: removing the gauge part.* Let $C_\sigma(t_*):=-\int_{t_*}^\infty c_\sigma$, which is $O(t_*^{1-a})$. Since $\delta^*\xi_\sigma^\flat=0$,
$$\delta^*\big(c_\sigma\omega_\sigma+C_\sigma\xi^\flat_\sigma\big)=c_\sigma\,\delta^*\big(\omega_\sigma+t_*\xi_\sigma^\flat\big)+c_\sigma'\,dt_*\otimes_s\omega_\sigma .$$
Put $\eta:=\sum_\sigma(c_\sigma\omega_\sigma+C_\sigma\xi_\sigma^\flat)-2\omega_1$, $\beta:=\sum c_\sigma\beta_\sigma$, $h_2+h_3:=\sum c_\sigma h_\sigma^{\rm phys}$. As $k=k_1-2\delta^*\omega_1$ and $\chi k_1=k_2+k_3$, we have where $\chi=1$
$$k=\delta^*\eta+\dot g_b(\beta)+h_2+h_3+e_1,\qquad e_1=k_2-\sum_\sigma c'_\sigma\,dt_*\otimes_s\omega_\sigma=O(t_*^{-a'}r^{a'-1+4\epsilon}).$$
Let $Y:=\frac12\eta^\sharp$, so that $\delta^*\eta=\mathcal L_Yg_b$. By (9.7)
$$Y=Y'+\tfrac12\sum_\sigma C_\sigma\xi_\sigma,\qquad|Y'|_b\le Ct_*^{-a}r^{a+4\epsilon},\quad|C_\sigma|\le Ct_*^{1-a},\ \ |C'_\sigma|\le Ct_*^{-a}.\tag{9.8}$$
In terms of $t_*\partial_{t_*},r\partial_r,\partial_\omega$ the coefficients of $Y$ are $O(t_*^{-1+4\epsilon})$ with all b-derivatives, so for large $T$ the flow $\varphi_s$ of $-Y$, $0\le s\le1$, is defined on a slightly smaller domain $\mathcal V_{c'}$ (with a larger $\hat r$). In the frame $(\partial_{t_*},\partial_x)$, to which $|\cdot|_b$ of tensors refers, the first derivatives of the components of $Y$ are $O(t_*^{-1+4\epsilon})$, too, with all b-derivatives: those of $Y'$ are $O(t_*^{-a}r^{a-1+4\epsilon})$, and $\partial_{t_*}(C_\sigma\xi_\sigma)$, $\partial_x(C_\sigma\xi_\sigma)$ are $O(t_*^{-a}r)$ and $O(t_*^{1-a})$. So the Jacobian of $\varphi_s$ in this frame is $1+O(t_*^{-1+4\epsilon})$, and pull-back by $\varphi_s$ preserves bounds of the form $|u|_b\le Ct_*^{-A}r^{B}$. By Taylor's formula
$$\varphi_1^*(g_b+k)=g_b+k-\mathcal L_Yg_b-\mathcal L_Yk+\int_0^1(1-s)\,\varphi_s^*\,\mathcal L_Y\big(\mathcal L_Yg_b+\mathcal L_Yk\big)\,ds .\tag{9.9}$$
*If $|u|_b\le Ct_*^{-a}r^{a-1+j\epsilon}$, $j\le8$, then $\mathcal L_Yu=O(t_*^{-a-1}r^{a+12\epsilon})$.* Indeed $\mathcal L_{Y'}u=O(r^{-1}|Y'|_b|u|_b)=O(t_*^{-2a}r^{2a-2+12\epsilon})$. If $\xi_\sigma=\partial_{t_*}$, then $C_\sigma\mathcal L_{\xi_\sigma}u=O(t_*^{1-a}t_*^{-1}|u|_b)$; if $\xi_\sigma$ is a rotation, then $C_\sigma\mathcal L_{\xi_\sigma}u=O(t_*^{1-a}|u|_b)=O(t_*^{1-2a}r^{a-1+8\epsilon})$; and $dC_\sigma\otimes_su(\xi_\sigma,\cdot)=O(t_*^{-a}\,r\,|u|_b)$. All these are $O(t_*^{-a-1}r^{a+12\epsilon})$, because $a\ge2$ and $1\lesssim r\le t_*$. The assumption is satisfied by $k$, by $\mathcal L_Yg_b$ (here $\mathcal L_{C_\sigma\xi_\sigma}g_b=2C'_\sigma dt_*\otimes_s\xi_\sigma^\flat=O(t_*^{-a}r)$ and $a\ge2$ are used), and then by $\mathcal L_Yk$. As $t_*^{-a-1}r^{a}\le t_*^{-a'}r^{a'-1}$, (9.9) gives (9.5) for $\Phi:=\Phi_0\circ\varphi_1$. The bounds for $\beta,h_2,h_3$ are (9.6). On compact $r$-sets $Y=O(t_*^{1-a})=O(t_*^{1-\kappa'})$, so the bound for $\Phi-\mathrm{id}$ is preserved. $\square$

### 9.4 The physical part is determined by $\Psi$, the parameters by the charges

**Lemma 9.4.** Let $\mathbb T_1,\mathbb T_2$ be null tetrads at a point of a vacuum spacetime, both with $\Psi_1=0$, and let $|\Psi_2|\ge c_0$, $|\Psi_i|\le C$. If $\mathbb T_2=L\mathbb T_1$ with $|L-1|\le\varepsilon$, $\varepsilon$ small, then $\Psi_0(\mathbb T_2)=(1+F)\Psi_0(\mathbb T_1)$ with $|F|\le C'\varepsilon$, where $F$ is a smooth function of $L$ and the $\Psi_i(\mathbb T_1)$.
*Proof.* $L$ is a composition of a null rotation about $l$ with parameter $a_1$, a null rotation (1.6) about $n$ with parameter $b_1$, a boost and a rotation of $m$, with $a_1,b_1=O(\varepsilon)$. The first one leaves $\Psi_0$ unchanged and turns $\Psi_1=0$ into $\bar a_1\Psi_0$. The last two only multiply $\Psi_0,\Psi_1$ by factors $1+O(\varepsilon)$. So $b_1$ is the small root of $\bar a_1\Psi_0+3b_1\Psi_2+3b_1^2\Psi_3+b_1^3\Psi_4=0$ with the components after the first rotation, that is, $b_1=\Psi_0\cdot O(\varepsilon)$. By (1.6), $\Psi_0$ changes under the second rotation by $4b_1\bar a_1\Psi_0+6b_1^2\Psi_2+\dots=\Psi_0\cdot O(\varepsilon^2)$. $\square$ (Check E4.)

**Proposition 9.5.** In the situation of Proposition 9.3, with $w_*=\min(2+z_0,5)$ and for every $\epsilon>0$,
$$|\beta(t_*)|+\|h_2(t_*)\|+\|h_3(t_*)\|\le C\big(t_*^{-w_*+\epsilon}+t_*^{-a'}\big).$$
If $z_0<3$, (S) holds and $a'>2+z_0$, then for some $\eta>0$
$$h_2(t_*)=t_*^{-2-z_0}\big(h_2^\sharp+O(t_*^{-\eta})\big),\quad h_3(t_*)=O(t_*^{-2-z_0-\eta}),\quad\beta(t_*)=t_*^{-2-z_0}\big(\beta^\sharp+O(t_*^{-\eta})\big),$$
where $h_2^\sharp\in\mathcal H_2$ is determined by $\mathsf T_0h_2^\sharp=\sum_mc_m\mathcal R_m\,{}_2Y_{2m}$, and $\beta^\sharp\in\mathbf B$ by $\mathcal Q_\xi[h_2^\sharp+\dot g_b(\beta^\sharp)]=0$ for all $\xi$. The same holds for $t_*\partial_{t_*}$-derivatives.

*Proof.* We work on compact $r$-sets. Put $\tilde k:=\Phi^*g-g_b$; by (9.5), $\tilde k=O(t_*^{-a})$ with all b-derivatives.

*Tidal part.* $\Psi[\Phi^*g]=\mathsf T\tilde k+O(t_*^{-2a})$. By Lemma 9.2(i) $\mathsf T(\dot g_b(\beta(t_*)))$ contains only derivatives of $\beta$, so it is $O(t_*^{-a-1})$. Similarly $\mathsf T(h_\ell(t_*))=\mathsf T_0(h_\ell(t_*))+O(t_*^{-a-1})$. Hence
$$\mathsf T_0\big(h_2(t_*)+h_3(t_*)\big)=\Psi[\Phi^*g]+O(t_*^{-a'}).\tag{9.10}$$
The tetrads $\mathbb T[\Phi^*g]$ and $\Phi^*(\mathbb T[g])$ are null tetrads of $\Phi^*g$ with $\Psi_1=0$, and both are $O(t_*^{-\eta})$-close to $(l_b,n_b,m_b)$ for some $\eta>0$. By Lemma 9.4, $\Psi[\Phi^*g]=(1+O(t_*^{-\eta}))\,\Psi[g]\circ\Phi$. So Theorem B(a) gives $\Psi[\Phi^*g]=O(t_*^{-w_*+\epsilon})$, and Theorem B(b) gives $\Psi[\Phi^*g]=t_*^{-2-z_0}\big(\sum_mc_m\mathcal R_m\,{}_2Y_{2m}+O(t_*^{-\eta})\big)$ under its assumptions. By Lemma 9.2(iii) the norm of an element of $\mathcal H_2\oplus\mathcal H_3$ is bounded by the supremum of $|\mathsf T_0(\cdot)|$ over a shell. Applying this to $h_2+h_3$, resp. to $h_2-t_*^{-2-z_0}h_2^\sharp+h_3$, we obtain the claims about $h_2,h_3$.

*Charges.* $\Phi^*g$ is Ricci flat, so $\mathsf E(\tilde k)=O(|\tilde k|^2_{C^2})=O(t_*^{-2a})$. As $\mathcal Q_\xi[\tilde k]\to0$ for $t_*\to\infty$, (9.3) gives $\mathcal Q_\xi[\tilde k]=O(t_*^{1-2a})=O(t_*^{-a-1})$. Insert (9.5); terms with a $t_*$-derivative are $O(t_*^{-a-1})$. This gives
$$\mathsf J\beta(t_*)=-\big(\mathcal Q_\xi[h_2+h_3]\big)_\xi\big|_{\text{stationary part}}+O(t_*^{-a'}),$$
where in the stationary part only the first integral in (9.2) is kept. The claims about $\beta$ follow. $\square$

**Proof of Theorem E.** *Claim: $\mathsf M(a)$, $2<a<w_*$, implies $\mathsf M(a'')$ for all $a''<\min(a+1,w_*)$.* For $a''\le a$ there is nothing to prove. Otherwise take $a'\in(a'',\min(a+1,5))$ and $\Phi$ as in Proposition 9.3. By Propositions 9.3 and 9.5, $|\beta|\le Ct_*^{-a''}$, $\|h_2\|\le C\min(t_*^{-a''},t_*^{-3+\epsilon})$ and $\|h_3\|\le C\min(t_*^{-a''},t_*^{-4+\epsilon})$. As $|h_\ell(t_*)|_b\le C\|h_\ell(t_*)\|r^\ell$, these terms are $O(t_*^{-a''}r^{a''-1+\epsilon})$: for $\ell\le a''-1+\epsilon$ use the first bound, and for $\ell>a''-1+\epsilon$ the second one, $t_*^{-\ell-1+\epsilon}r^\ell\le t_*^{-a''}r^{a''-1+\epsilon}$. So $\mathsf M(a'')$ holds. Starting with $\mathsf M(\kappa')$ we reach every $a<w_*$ after finitely many steps. On compact $r$-sets this is part (a).

(b) If $z_0<3$, then $w_*=2+z_0<5$, and we can choose $a<2+z_0$ and $a'$ with $2+z_0<a'<\min(a+1,5)$. By (9.5) and Proposition 9.5, on compact sets
$$\Phi^*g-g_b=t_*^{-2-z_0}\big(h_2^\sharp+\dot g_b(\beta^\sharp)+O(t_*^{-\eta})\big),$$
which is (2.3) with $h_2^\sharp=:h^{(-2)}_{b,\mathrm s2}(\mathsf S^\sharp)+h^{(-2)}_{b,\mathrm v2}(\mathsf V^\sharp)$. By Lemma 9.2(ii) and (2.2) the curvature of $\mathfrak h$ tends to $(E^0,B^0)$ (the part $\dot g_b(\beta^\sharp)$ decays), and $(E^0,B^0)\mapsto(\mathsf S^\sharp,\mathsf V^\sharp)$ is an isomorphism. The remaining properties of $\mathfrak h$ are clear from the construction. If $(c_m)\ne0$, then $\mathsf T_0\mathfrak h\ne0$, so $\mathfrak h$ is not of the form $\mathcal L_Xg_b$ by Lemma 9.2(i). $\square$

### 9.5 The coefficient functions in Hintz's description of $g$

In the proof of the fully proved Theorem 13.1, summarised in [H, Remark 13.4(1)], the metric near $\mathcal K^+$ is described more explicitly than in (H$_3$). The description contains the terms $h^{(-2)}_{b,\mathrm s2}(\mathsf S_2(t_*))$, $h^{(-2)}_{b,\mathrm v2}(\mathsf V_2(t_*))$ with *coefficient functions* $\mathsf S_2(t_*)\in\mathbf S_2$, $\mathsf V_2(t_*)\in\mathbf V_2$ (denoted $\dot{\mathsf S}_2^{(-2)},\dot{\mathsf V}_2^{(-2)}$ there). They are finite sums of terms $c\,t_*^{-\lambda}(\log t_*)^k$ with $\mathrm{Re}\,\lambda\ge3$. The constants $\mathsf S_2,\mathsf V_2$ in Theorem 13.5 are the coefficients of $t_*^{-3}$ in these functions ([H], sketch of the proof of Theorem 13.5: this class of terms "is precisely what appears in" (1.3)).

**Proposition 9.6.** Let $g$ be the metric constructed in the proof of [H, Theorem 13.1]. For every $\delta>0$, $\mathsf S_2(t_*),\mathsf V_2(t_*)=O(t_*^{-\min(2+z_0,4)+\delta})$. In particular their $t_*^{-3}$ coefficients vanish.

So for the solutions of Theorem 13.1, which are constructed in another gauge, the corresponding statement follows from the theorem that is fully proved in [H]. For the constants $\mathsf S_2,\mathsf V_2$ of Theorem 13.5 this theorem itself has to be used, because it defines them; [H] gives only a sketch of its proof.

*Proof.* By [H, Remark 13.4(1)], for large $t_*$
$$g=g^0+h_{\rm tot}(\vec p)+h_{b,\rm rem}(\vec q)+\tilde h,\qquad g^0=g_{b_0,b,-\mathsf S},$$
where $\tilde h$ has order $4+\epsilon_{\mathcal K}$ at $\mathcal K^+$. On $r\le t_*/4$, where $\chi_{\mathcal K}=1$, we have $g^0=g_b$, and $h_{\rm tot}(\vec p)=0$ because each of its terms contains a factor $d\chi_{\mathcal K}$ (display after [H, (12.16)]). The remaining term $h_{b,\rm rem}(\vec q)$ is a finite sum ([H, (12.17)], with coefficients as in [H, (12.15) and Definition 11.58]; the terms are listed in [H, (11.196b)], the notation is that of [H, Definition 9.10]) of

1. terms $h^{\le k}(a):=\sum_{j=0}^ka^{(j)}(t_*)\,\breve h^{j}$ belonging to pure gauge states, $a^{(j)}=\partial_{t_*}^ja$, with stationary tensors $\breve h^j$. Here $a=O(t_*^{-\nu})$, $\nu\ge2+\epsilon_{\mathcal K}$, and $\nu+k+1\geq4+\epsilon_{\mathcal K}$ in all cases;
2. $\dot g_b^\Upsilon(b_{\rm rem}(t_*))$ with $b_{\rm rem}=O(t_*^{-3-\epsilon_{\mathcal K}})$, where $\dot g_b^\Upsilon(\dot b)=\dot g_b(\dot b)+\delta^*\dot\omega_b(\dot b)$ for constant $\dot b$ [H, Proposition 8.9];
3. $h^{(-2)}_{b,\mathrm s2}(\mathsf S_2(t_*))$, $h^{(-2)}_{b,\mathrm v2}(\mathsf V_2(t_*))$, plus terms linear in $\mathsf S_2',\mathsf V_2'$, plus the analogous $\ell=3$ terms, whose coefficients are $O(t_*^{-4+\delta})$.

All bounds hold together with $t_*\partial_{t_*}$-derivatives. In (1), if $a$ is a polynomial in $t_*$ of degree $\le k$, then $h^{\le k}(a)=\delta^*\varpi(a)$ for a 1-form $\varpi(a)=\sum_ja^{(j)}\breve\omega^j$ with stationary $\breve\omega^j$ [H, Propositions 6.15, 6.18]. For general $a$ the difference $h^{\le k}(a)-\delta^*\varpi(a)$ is $a^{(k+1)}$ times a stationary tensor, as it vanishes for polynomials of degree $\le k$; so it is $O(t_*^{-4-\epsilon_{\mathcal K}})$. There is one exception: the state $h^{(0)}_{b,\mathrm s0}=\delta^*(t_*\partial_{t_*}^\flat+\breve\omega^1)$. For it the same argument applies with $\varpi=A\,\partial_{t_*}^\flat+A'\breve\omega^1+\dots$, where $A(t_*)=-\int_{t_*}^\infty a$, as in Step 4 of §9.3. Altogether, on compact $r$-sets,
$$h=g-g_b=\mathcal L_Yg_b+\dot g_b(b_{\rm rem}(t_*))+h^\natural(t_*)+O(t_*^{-4+\delta}),\qquad h^\natural(t_*):=h^{(-2)}_{b,\mathrm s2}(\mathsf S_2(t_*))+h^{(-2)}_{b,\mathrm v2}(\mathsf V_2(t_*)).\tag{9.11}$$
By Lemma 9.2(i) $\mathsf T(\mathcal L_Yg_b)=0$, and $\mathsf T(\dot g_b(b_{\rm rem}(t_*)))$ contains only derivatives of $b_{\rm rem}$, so it is $O(t_*^{-4-\epsilon_{\mathcal K}})$. As $\Psi=\mathsf T(h)+O(|h|^2_{C^2})=\mathsf T(h)+O(t_*^{-4-2\epsilon_{\mathcal K}})$ and $\mathsf S_2',\mathsf V_2'=O(t_*^{-4+\delta})$,
$$\Psi=\mathsf T_0\,h^\natural(t_*)+O(t_*^{-4+\delta}).\tag{9.12}$$
The left-hand side is $O(t_*^{-\min(2+z_0,5)+\delta})$ by Theorem B(a), and $\mathsf T_0$ is injective on $\mathcal H_2$ (Lemma 9.2). $\square$

*A remark in [H].* [H, Remark 11.60(4)] says that these terms "have sharp $t_*^{-3}$-decay". This does not contradict Theorem A and Proposition 9.6. The remark refers to [H, Theorem 11.59] on forward solutions of the linearised gauge-fixed equation (up to finitely many modification terms) with an arbitrary source $f$ from the spaces in [H, (11.195)]. For such $f$ the solution of the gauge-fixed equation is in general not a solution of the linearised Einstein vacuum equations. Its curvature then does not satisfy the homogeneous Bianchi identities used here, and terms of order $t_*^{-3}$ may occur. For the solutions of the Einstein equations their coefficient is zero. [H, Remark 13.6] leaves open whether it is nonzero for generic data.

### 9.6 Proof of Corollary F

*Expansion of $\mathcal I$ near type D.* Every monomial in $\mathcal I$ has boost weight 0. So no monomial is linear in $(\Psi_0,\Psi_1,\Psi_3,\Psi_4)$ with a power of $\Psi_2$ as the other factor, and the pure $\Psi_2^6$ terms cancel ($27-27$). Expanding (check E2),
$$\mathcal I=81\,\Psi_2^4\,\Psi_0\Psi_4+(\text{terms at least cubic in }\Psi_0,\Psi_1,\Psi_3,\Psi_4).\tag{9.13}$$

*(i)* Use for $\Phi^*g$ the tetrad adapted to $g_b$ (§5.1). As $\Psi_0,\Psi_1,\Psi_3,\Psi_4$ vanish for $g_b$, Theorem E(b) shows that they are $O(t_*^{-2-z_0})$ for $\Phi^*g$, and $\Psi_0=t_*^{-2-z_0}(\mathcal R+O(t_*^{-\eta}))$ with $\mathcal R=\mathsf T_0\mathfrak h=\sum_mc_m\mathcal R_m\,{}_2Y_{2m}$, and $\Psi_4=t_*^{-2-z_0}(\mathcal R'+O(t_*^{-\eta}))$ where $\mathcal R'$ is the linearisation of $R(n,\bar m,n,\bar m)$ on $\mathfrak h$. By (9.13), (i) holds with $\mathcal I^0=81(\Psi_2^b)^4\mathcal R\mathcal R'$, $\Psi_2^b$ the scalar of $g_b$, which has no zeros.

*$\mathcal I^0\not\equiv0$ on the shell.* Identity (1.5) holds for every null tetrad; applied to $(n,l,\bar m)$ it is an equation for $\Psi_4$, whose linearisation at $g_b$ annihilates $\mathcal R'$ (the right-hand side is quadratic). By the analogue of (7.6) for spin $-2$ (check C1), $(r-i\mathfrak a\cos\theta)^4\mathcal R'$ is, up to a factor depending only on $r$ and smooth and positive for $r>r_+$, a stationary solution of $T_{-2}u=0$, $T_{-2}$ given by [M, eq. (3)]. On stationary functions $T_{-2}$ separates in the harmonics ${}_{-2}Y_{\ell m}$, and each coefficient solves a linear second order ODE in $r$ whose coefficients are regular for $r>r_+$. As $r\to\infty$, $\mathcal R'\to\frac12(E^0-iB^0)_{ij}\bar m^i\bar m^j\not\equiv0$. So at least one coefficient is not identically zero on $(r_+,\infty)$, hence not on any subinterval. Therefore $\mathcal R'(r_0,\cdot)\not\equiv0$ for all $r_0$ in an open nonempty subset of $(r_1,r_2)$. For such $r_0$, avoiding the finitely many zeros of the $\mathcal R_m$, $\mathcal R(r_0,\cdot)$ is a nonzero finite combination of the ${}_2Y_{2m}$ and vanishes only on a set without interior points in $S^2$. So $\mathcal R\mathcal R'\neq0$ somewhere.

*(ii)* Choose $(r_0,\omega_0)$ with $r_1<r_0<r_2$, $\mathcal I^0(r_0,\omega_0)\ne0$. As $\Phi-\mathrm{id}\to0$, for large $t$ there is $s(t)$ with $t_*(\Phi(s(t),r_0,\omega_0))=t$, by the intermediate value theorem, and $s(t)/t\to1$. Put $p(t)=\Phi(s(t),r_0,\omega_0)$. By (i), $|\mathcal I[g](p(t))|\ge c_0t^{-2(2+z_0)}$. Let $q,b',\Phi'$ be as in the statement and let $\varepsilon$ be the left-hand side of (2.4). $\Phi'^*g=g_{b'}+h'$ is a vacuum metric near $q$. If $\varepsilon\le\varepsilon_0$, the tetrad of §5.1 adapted to $g_{b'}$ exists, $\Psi_0,\Psi_1,\Psi_3,\Psi_4$ of $g_{b'}+h'$ are $O(\varepsilon)$ at $q$, and by (9.13) $|\mathcal I[\Phi'^*g](q)|\le C\varepsilon^2$; $\varepsilon_0$ and $C$ are uniform for $b'\in\mathcal B$ and $r_+(b')\le r(q)\le R'$, since $g_{b'}$ is stationary. As $\mathcal I$ is a scalar, $|\mathcal I[\Phi'^*g](q)|=|\mathcal I[g](p(t))|$. So $\varepsilon\ge(c_0/C)^{1/2}t^{-(2+z_0)}$. If $\varepsilon>\varepsilon_0$ there is nothing to prove. $\square$

**Remark (Schwarzschild).** If $\mathfrak a=0$, put $f=1-\frac{2\mathfrak m}r$ and $\tau:=-\partial_{t_*}^\flat$ ($=f\,dt$ in Schwarzschild coordinates). The tensor
$$\mathfrak h_{\rm S}=-r^2E^0_{ij}\omega^i\omega^j\big[\tau^2+dr^2+(r^2-2\mathfrak m^2)\mathring g\big]-\tfrac43\,r^3\,\tau\otimes_s(\omega\times B^0\omega)\cdot d\omega$$
is a stationary solution of the linearised vacuum equations, smooth across the future horizon, with $\mathsf T\mathfrak h_{\rm S}=2f^2(E^0-iB^0)_{ij}m^im^j$ (check E2): the classical static quadrupole tide in Regge–Wheeler gauge. It has the same Teukolsky scalar as $\mathfrak h$ in (2.3). Hence it differs from $\mathfrak h$ only by a gauge term and a change of the Kerr parameters: by (Z1) it can be brought into the gauge $\Upsilon=0$ by adding some $\delta^*\omega$ without changing its growth, and then Lemmas 9.1 and 9.2 apply.


---

## 10. Logarithms at leading order

Theorems B(b), C, E(b) and Corollaries D, F were stated under hypothesis (S). The class of [H] allows logarithms, and I now remove (S) for all index sets whose leading exponent is real. *[A pointer to a result on complex exponents, which is not claimed, is omitted.]* Let $z_0<3$ and suppose

> **(S$_J$)** the elements of $\mathcal E_0$ with real part $z_0$ are $(z_0,0),(z_0,1),\dots,(z_0,J)$.

(S) is the case $J=0$. For $D\in\mathcal D_N$ let now $q(D)\in\mathcal Q$ be the coefficient of $\big(r^{-z_0}(\log r)^J,\ r^{-z_0-1}(\log r)^J\big)$ in $(\gamma-\gamma_{b_0},k-k_{b_0})$, let $F=\Lambda_*F_{q(D)}$ be the flat Weyl field generated by it as in §8.1, and define $Q$, $E^0,B^0$ and $c_m=\kappa_2(z_0)Q_{2m}$ by this $F$, as in Theorem B.

**Theorem G.** Let $z_0<3$ and assume (S$_J$).

(i) There are $c_m^j\in\mathbb C$ ($0\le j\le J$, $|m|\le2$) with $c_m^J=c_m$, and $\eta>0$, such that on compact subsets of $\{r\ge r_+-\epsilon_1\}$
$$\Psi=t_*^{-2-z_0}\Big(\sum_{j=0}^J(\log t_*)^j\sum_{|m|\le2}c_m^j\,\mathcal R_m(r)\,{}_2Y_{2m}(\theta,\varphi_*)+O(t_*^{-\eta})\Big).$$

(ii) There is an open and dense set $\mathcal U\subset\mathcal D_N$, defined by a condition on $q(D)$ only, such that $(c_m)\ne0$ for all data in $\mathcal U$.

(iii) There is $\Phi$ as in Theorem E with $\Phi^*g-g_b=t_*^{-2-z_0}\big(\sum_{j=0}^J(\log t_*)^j\,\mathfrak h_j+O(t_*^{-\eta})\big)$. Every $\mathfrak h_j$ is of the form given in (2.3), and $\mathfrak h_J$ has all the properties stated for $\mathfrak h$ in Theorem E(b).

(iv) For data in $\mathcal U$, Corollaries D and F hold with $t_*^{-(2+z_0)}$ replaced by $t_*^{-(2+z_0)}(\log t_*)^J$ (and with $\mathcal I[g]\circ\Phi=t_*^{-2(2+z_0)}(\log t_*)^{2J}\big(\mathcal I^0+O(1/\log t_*)\big)$ in F(i) if $J\ge1$).

*So for every index set with real leading exponent $z_0<3$ and highest power $J$ of $\log r$ at this exponent, the generic sharp rate is $t_*^{-(2+z_0)}(\log t_*)^J$.*

*Proof.* I go through the places where (S) was used.

*Lemma 3.3.* Put $\Phi_{\ell,z}:=\kappa_\ell(z)\Psi_{\ell,z}$. It is holomorphic in $z$ for $\mathrm{Re}\,z<3$, and $\Phi_{\ell,z}=r^{-2-z}(1+e(z,x))$ with $x=r/t$ and $e\to0$ as $x\uparrow1$, locally uniformly in $z$. (T$_\ell$) does not contain $z$. So $\partial_z^j\Phi_{\ell,z}$ solves (T$_\ell$); it is log-homogeneous, satisfies the growth condition, and by Cauchy's formula it is $r^{-2-z}$ times a polynomial in $\log r$ whose coefficients tend to those of $(-\log r)^j$ as $x\uparrow1$. Together with the uniqueness in Lemma 3.3 (applied to a difference): *the solution of (T$_\ell$) that satisfies the growth condition and behaves like $r^{-2-z}\sum_jq_j(\log r)^j$ at the light cone is*
$$\psi=\sum_{j=0}^J(-1)^jq_j\,\partial_z^j\Phi_{\ell,z}.\tag{10.1}$$
For $\ell=2$, $\Phi_{2,z}=\kappa_2(z)\,t^{-2-z}(1+O(r/t))$. Hence the coefficient of $t^{-2-z}(\log t)^J$ in (10.1) at $r=0$ is $\kappa_2(z)q_J$.

*Lemma 3.4.* Let $\psi$ be smooth on $0<r<t$, $(S+2+z_0)^{J+1}\psi=0$, let its coefficients solve (T$_\ell$), and $|\psi|_b\le C_tr^{-3+\eta}$ for $r\le t/2$, for some $\eta>0$. *Then*
$$\psi=t^{-2-z_0}\sum_{j=0}^J(\log t)^j\Big(\sum_mK^j_m\,{}_2Y_{2m}+O\big((r/t)^{1-\delta}\big)\Big)\quad\text{for all }\delta>0.$$
Write $\psi=t^{-2-z_0}\sum_j(\log t)^j\psi_j(x,\omega)$ and multiply (T) by $r^2$. The equation becomes $L\psi_j=-(j+1)M_1\psi_{j+1}-(j+1)(j+2)M_2\psi_{j+2}$, where $L$ is a b-differential operator on $[0,\frac12)_x\times S^2$, elliptic, and $M_1,M_2$ are $x$ times b-operators, because every $t$-derivative comes with a factor $r/t$ relative to the other terms. The normal operator of $L$ at $x=0$ is $-(x\partial_x)^2-5x\partial_x+(\ell-2)(\ell+3)$ on the $\ell$-components, with indicial roots $\ell-2$ and $-\ell-3$. By [H, Lemma 2.13], $\psi_J$ has an expansion at $x=0$ whose exponents are roots $>-3$, or such roots plus positive integers. The smallest one is $0$; it is a simple root, and its coefficient is a combination of the ${}_2Y_{2m}$. So $\psi_J$ is of the asserted form, and by downward induction so are the other $\psi_j$. The assumption on $\psi$ is satisfied by $\Psi_0^{(2+z_0)}$: it is $O(r^{\kappa-2-z_0-\delta})$ with b-derivatives by (6.1), resp. the proof of Lemma 6.1(iii), and $\kappa-2-z_0>-3$.

*Lemma 5.3(b).* Now $\psi_F=r^{-2-z_0}\sum_j(\log r)^jG_j(v,\omega)$. The bound for $\partial_{t_*}\psi_F$ holds with an additional factor $|\log|t_*||^J$, and gives as before $G_j=Q_j(\omega)+O(v^{\eta})$. The rest of the proof is unchanged, since logarithms are absorbed in the exponents $\eta,\eta'$. The conclusion is
$$\Psi_0=r^{-2-z_0}\Big(\sum_{j=0}^J(\log r)^jQ_j(\omega)+O(r^{-\eta})\Big),\qquad Q_J=Q.$$
For the last equality apply $\frac1{J!}(S+z_0)^J$ to the order-$z_0$ part $h^{(z_0)}$ of $h$ at $I^0$. As $S\log r=1$ and $Sv=0$, the result is the homogeneous field generated by the coefficient of $(\log r)^J$ in the data, i.e. by $q(D)$; $S$ commutes with $\Lambda_*$; and $\frac1{J!}(S+2+z_0)^J\psi_F=r^{-2-z_0}G_J$.

*Proposition 6.2(b).* By (6.4) $q(r,\omega)=r^{-2-z_0}\sum_j(\log r)^jQ_j(\omega)$. By (10.1) and the new version of Lemma 3.4
$$\Psi_0^{(2+z_0)}=t^{-2-z_0}\sum_{j=0}^J(\log t)^j\Big(\sum_mc_m^j\,{}_2Y_{2m}+O\big((r/t)^{1-\delta}\big)\Big),\qquad c_m^J=\kappa_2(z_0)\,(Q_J)_{2m}.$$

*§7.* In (7.5), (7.8) and in the statement $\mathsf S(a)$ insert a factor $(\log t_*)^J$ on the right. (In (7.5) it comes from the logarithms at $\iota^+$, because $\log r\le\log t_*$.) In Lemma 7.1 $t_*$ is a parameter, so nothing else changes in §7.3. In §7.4 replace $t_*^{-w_0}\mathcal R$ by $t_*^{-w_0}\sum_j(\log t_*)^j\sum_mc_m^j\mathcal R_m\,{}_2Y_{2m}$. All error terms there have a factor $t_*^{-\eta_2}$, which absorbs the logarithms. This proves (i).

*§8.* $D\mapsto q(D)$ is continuous with values in $\mathcal Q$. Let $v\in V$ be generated by $h^{\rm el}+h^{\rm mag}$ with matrices $C,C'$. In (8.1) replace $f(y)=|y|^{5-z_0}$ by $|y|^{5-z_0}(\log|y|)^J$, resp. for $z_0=2$ replace $y^3\log|y|$ by $\frac1{J+1}y^3(\log|y|)^{J+1}$, and similarly for $h^{\rm mag}$. Under $(t,x)\mapsto\lambda(t,x)$ the new field becomes $\lambda^{-z_0}$ times a polynomial in $\log\lambda$, whose coefficient of $(\log\lambda)^J$ is the old field; for $z_0=2$ this uses that (8.1) vanishes for $f=y^3$, and its curl for $f=y^4$. With $\lambda=r$: the data of the new field at $t=0$ have the form $v\,(\log r)^J+(\text{lower powers of }\log r)$, and they solve the linearised constraints. With $\chi(r)$ times these data in place of $\chi(r)v$ the proof of Lemma 8.3 gives $D(v)$ with $q(D(v))=q(D_0)+v$ and $D(v)\to D_0$ as $v\to0$; note $(z_0,j)\in\mathcal E_0$ for $j\le J$. Then §8.3 applies word for word and proves (ii). §8.4, with (i), proves the statement on Corollary D.

*§9.* By Lemma 9.4 and (i), $\Psi[\Phi^*g]=t_*^{-2-z_0}\big(\sum_j(\log t_*)^j\sum_mc_m^j\mathcal R_m\,{}_2Y_{2m}+O(t_*^{-\eta})\big)$ in Proposition 9.5, because $\log(t_*\circ\Phi)=\log t_*+O(t_*^{-2})$. So $h_2(t_*)$ and, by the charges, $\beta(t_*)$ have expansions of the same form, and (iii) follows as before. In §9.6 the leading terms of $\Psi_0$ and $\Psi_4$ of $\Phi^*g$ are $t_*^{-2-z_0}(\log t_*)^J\mathcal R$ and $t_*^{-2-z_0}(\log t_*)^J\mathcal R'$ with $\mathcal R,\mathcal R'$ formed with $\mathfrak h_J$, up to relative errors $O(1/\log t_*)$ if $J\geq1$. The rest of the proof is the same. $\square$

(Check B5 tests (i) for the linear equation on Schwarzschild with $J=1,2$, including the lower powers of $\log t_*$.) *[A pointer to the list of checks of the run is omitted; the runs are in `verify/`.]*

*[A sentence on complex leading exponents, which are not claimed, is omitted.]*



---


## 11. The range $3\le z_0<4$; data whose leading coefficient vanishes

For $z_0\ge3$ the method of §5 stops at order 5: from there on $\Psi_0$ is not conserved along $\mathscr I^+$, and the limit $Q$ does not exist. Three observations remove the obstruction. A fourth one, about the gauge at $\iota^+$, transfers the result to the metric (§11.6).

1. For $z_0\ge2$ the equations $\mathrm{Ric}(\underline e_0,\underline e_0)=0$ (Raychaudhuri's equation) and $\mathrm{Ric}(\underline e_0,\underline e_a)=0$ improve the decay of $k_{00}$ and $k_{0a}$ to order 2 (Lemma 11.2).
2. Therefore, among all coefficients of $\Psi_0$ on $\mathscr I^+$ of order less than 6, only one is not conserved: that of $r^{-5}$ without logarithm, which carries the outgoing radiation (Lemma 11.3).
3. For $\ell=2$ there is a first-order operator which annihilates exactly this term and is constant along ingoing rays (Lemma 11.1). It connects spatial infinity with the centre $r=0$ without the detour over a light-cone coefficient.

For a flat Weyl field $F$ on $\{|x|>|t|\}$, homogeneous of degree $-2-z_0$, with $\psi_F=F(l,m,l,m)$, put
$$\mathcal A_m[F]:=\frac15\int_{S^2}\overline{{}_2Y_{2m}}\;\big(\partial_t\psi_F+(3-z_0)\,\psi_F\big)\big|_{t=0,\,r=1}\;d\omega .\tag{11.1}$$

**Theorem H.** Let $z_0\ge3$, and let $g$ be as in (H$_4$).

(a) For every $\delta>0$, on compact subsets of $\{r\ge r_+-\epsilon_1\}$: $\Psi=O(t_*^{-\min(2+z_0,6)+\delta})$, with derivatives as in Theorem B(a), and there is $\Phi$ as in Theorem E with $\Phi^*g-g_b=O(t_*^{-\min(2+z_0,6)+\delta})$.

(b) Let $z_0<4$ and assume (S$_J$); let $F=\Lambda_*F_{q(D)}$ be as in §10. Then all statements of Theorem G hold with
$$c_m=\mathcal A_m[F],\qquad\text{equivalently}\quad\sum_mc_m\,{}_2Y_{2m}=2(E^0-iB^0)_{ij}m^im^j\ \text{ with }E^0,B^0\text{ from (2.2)}.$$
So for data in an open and dense set $\mathcal U\subset\mathcal D_4$, $t_*^{-(2+z_0)}(\log t_*)^J$ is the exact rate of $\Psi$, and the exact rate at which $g$ approaches the Kerr family in the sense of Corollaries D and F.

(c) If $z_0=3$, (b) also holds for $D\in\mathcal D_3$ under (H$_3$). If $z_0>3$ and $g$ is only as in (H$_3$), then $\Psi$ and, for some $\Phi$ as in Theorem E, $\Phi^*g-g_b$ are $O(t_*^{-5-\epsilon'})$ for some $\epsilon'>0$.

So for $z_0=3$, as for $z_0<3$, only the fully proved Theorem 13.1 of [H] is needed. *[A pointer to the case $z_0=4$, which is not claimed, is omitted.]* In §12.7 we shall see that (a) and (b) also hold under (H$_3$); that proof starts from the results of this section for (H$_3$), and it includes the range $4\le z_0<5$. *[Only $z_0<4$ of that range is claimed; see "What is not claimed".]* The proof of (a), (b) under (H$_4$) given here does not need §12.7.

By Lemma 11.1(iii), $c_m=\mathcal A_m[F]$ is also true for $1<z_0<3$. So (11.1) and (2.2) give the amplitude in the whole range $1<z_0<4$.

### 11.1 An invariant of the $\ell=2$ equation along ingoing rays

**Lemma 11.1.** Let $\mathsf X:=r(\partial_t+\partial_r)+5$.

(i) If $\psi(t,r)$ solves (T$_2$), then $(\partial_t-\partial_r)(\mathsf X\psi)=0$.

(ii) In the coordinates $(t_*,r)$ one has $\mathsf X=r\partial_r+5$, and for every function $a(t_*)$
$$\mathsf X\big[r^{-p}(\log r)^ja\big]=r^{-p}\big[(5-p)(\log r)^j+j(\log r)^{j-1}\big]a;\qquad\text{in particular }\ \mathsf X\big[r^{-5}a(t_*)\big]=0.\tag{11.2}$$

(iii) For $1<z_0<3$ and $F$ as in Theorem B, $\kappa_2(z_0)\,Q_{2m}=\mathcal A_m[F]$.

*Proof.* (i) $(\partial_t-\partial_r)\mathsf X\psi$ equals $r$ times the left-hand side of (T$_2$) (check H4). (ii) is clear. (iii) By (i), $\mathsf X\psi=C(t+r)^{-2-z_0}$ for a homogeneous solution on $\{r>|t|\}$ or on $\{0<r<t\}$. Take $\psi=(\psi_F)_{2m}$ on the first set and $\psi=\kappa_2(z_0)Q_{2m}\Psi_{2,z_0}$ on the second. Both have the light-cone coefficient $Q_{2m}$, so $r^{2+z_0}\mathsf X\psi\to(3-z_0)Q_{2m}$ at the light cone by (11.2), and the two constants $C$ agree. For $r\to0$ the second function gives $C=5\kappa_2(z_0)Q_{2m}$. At $t=0$ the first one gives $C=5\mathcal A_m[F]$, because $r\partial_r\psi_F=-(2+z_0)\psi_F$ there. $\square$

### 11.2 Two metric components near $\mathscr I^+$

Let $k=g-\bar g$, with components in the frame of §1.3. I use the finer form of item 2 in §1.1 ([H, Definitions 5.3 and 11.3]; it is part of the conclusion of both theorems of [H]): the exponents of $h_{00},h_{0a}$ at $\mathscr I^+$ have real part $>1$. By [H, (3.44)], $(g_K-\bar g)_{\mu\nu}\in\mathcal O[2]$ for $(\mu,\nu)\ne(1,1)$.

**Lemma 11.2.** Let $g$ be as in (H$_3$) or (H$_4$), with $z_0\ge2$. Then $k_{00},k_{0a}\in\mathcal O[2]$.

*Proof.* A direct computation (check H1) shows that the terms with $t_*$-derivatives in the linearised Ricci tensor at $\bar g$ are
$$D\mathrm{Ric}(k)_{00}\ni\frac1r\,\partial_{t_*}k_{00},\qquad D\mathrm{Ric}(k)_{0a}\ni\frac1{2r}\big[(r\partial_r+3)\,\partial_{t_*}k_{0a}-2\hat e_a\partial_{t_*}k_{00}\big].\tag{11.3}$$
All other linear terms have two slots that gain a factor $r^{-1}$ (in the terminology of the proof of Lemma 5.1), so they are in $\mathcal O[3]$. Let $p_0,p_1>1$ be the smallest real parts of the exponents of $k_{00},k_{0a}$. Consider the terms with $f\ge2$ factors $k_{\mu\nu}$ and $n_1$ slots of the kind $\underline e_1(k_{\mu\nu})$. If $n_1\le1$, their order is at least $f+(2-n_1)\ge3$. If $n_1=2$, the factors have total weight $W+2$. For $\mathrm{Ric}_{00}$ ($W=2$) this weight is 4: there are two factors $k_{00}$, or at least three factors, so the order is $\ge\min(2p_0,3)$. For $\mathrm{Ric}_{0a}$ ($W=1$) it is 3: there is a factor $k_{00}$ and another factor, or there are three factors, so the order is $\ge\min(p_0+1,3)$.

From $\mathrm{Ric}_{00}=0$ we get $\partial_{t_*}k_{00}\in\mathcal O[\min(2,2p_0-1)]$. Suppose $p_0<2$. As $p_0>1$, we have $p_0<\min(2,2p_0-1)$. So the coefficients of $k_{00}$ whose exponents have real part $p_0$ are independent of $t_*$. They are coefficients of $h_{00}$, and $h$ has order $z_0\ge2>p_0$ at $I^0$; by $(*)$ in §5.3 they vanish. This contradicts the definition of $p_0$. Hence $k_{00}\in\mathcal O[2]$.

Now $\mathrm{Ric}_{0a}=0$ gives $(r\partial_r+3)\partial_{t_*}k_{0a}\in\mathcal O[2]$. On the span of $r^{-p}(\log r)^j$, $j\ge0$, with fixed $p$, $\mathrm{Re}\,p<2$, the operator $r\partial_r+3$ is injective. So $\partial_{t_*}k_{0a}\in\mathcal O[2]$, and $k_{0a}\in\mathcal O[2]$ follows from $(*)$ as before. $\square$ (Check H1 confirms (11.3) for all ten components and the orders of the nonlinear terms on sample metrics.)

### 11.3 The coefficients of $\Psi_0$ up to order 6

In this subsection the tetrad is adapted to $\bar g$, $N\in\{3,4\}$ is the number in (H$_N$), and $p_\sharp:=\min(6,N+2+\epsilon)$ with a small $\epsilon>0$ (smaller than $\epsilon_0,\epsilon_{\mathscr I},\epsilon_+,\epsilon_{\mathcal K}$).

**Lemma 11.3.** Let $z_0\ge3$.

(i) $\Psi_0\in\mathcal O[5]$, and $\Psi_0^{[p,j]}$ is independent of $t_*$ for all $(p,j)\ne(5,0)$ with $\mathrm{Re}\,p<p_\sharp$.

(ii) $\Psi_i=r^{i-5}\,\Psi_i^0(t_*,\omega)+\mathcal O[p_\sharp-i]$ for $i=1,2,3,4$.

(iii) For $g_K$ all coefficients in (i) vanish: $\Psi_0[g_K]=r^{-5}\Psi_0^0[g_K]+\mathcal O[p_\sharp]$.

*Proof.* *Orders of the spin coefficients.* In the count in the proof of Lemma 5.1 a factor $k_{\mu\nu}$ of positive weight now has order $\ge2$. For a quantity with one slot and $W\ge1$ this gives: $\kappa\in\mathcal O[3]$, because at least two factors have positive weight if $n_1=1$, and at least one if $n_1=0$; and $\sigma,\epsilon,\rho+\frac1r\in\mathcal O[2]$. The other spin coefficients are flat values plus $\mathcal O[1]$, and
$$l=(1+\mathcal O[1])\,\partial_r+\mathcal O[2]\,\partial_{t_*},\qquad m=\underline m+\mathcal O[1](\underline e_0,\underline e_b)+\mathcal O[2]\,\partial_{t_*},$$
since a coefficient of $\underline e_1$ in $l$ or $m$ has positive weight. (Check H2.)

(i) By Lemma 5.2 with $p_*=5$: $\Psi_1\in\mathcal O[4]$, $\Psi_2\in\mathcal O[3]$, $\Psi_3\in\mathcal O[2]$, $\Psi_4\in\mathcal O[1]$, and $\Psi_0^{[p,j]}$ is independent of $t_*$ for $\mathrm{Re}\,p<5$. As $\Psi_0[g_K]\in\mathcal O[5]$, these are coefficients of $\tilde u:=\Psi_0[g]-\Psi_0[g_K]$, which has order $\ge2+z_0\ge5$ at $I^0$. By $(*)$ they vanish; so $\Psi_0\in\mathcal O[5]$. Now each term on the right of (1.5) is in $\mathcal O[7]$: $\sigma\bar\delta\Psi_1$ and $(\bar\delta\sigma)\Psi_1$ since $2+5=3+4=7$, $\kappa\Delta\Psi_1$ and $(\Delta\kappa)\Psi_1$ since $3+4=7$, $\sigma(5\alpha-\bar\beta+\bar\tau)\Psi_1$ since $2+1+4=7$, and $\kappa(5\gamma+\bar\gamma-\bar\mu)\Psi_1$, $\Psi_1^2$ are in $\mathcal O[8]$. Likewise $(P_g-P_{\bar g})\Psi_0\in\mathcal O[7]$: in the first product the operators $D-3\epsilon+\bar\epsilon-4\rho-\bar\rho$ of $g$ and $\bar g$ differ by $\mathcal O[1]\partial_r+\mathcal O[2]\partial_{t_*}+\mathcal O[2]$, which gains two orders, and the flat one gains one order; the terms of the second product gain at least two orders; and $\Psi_2,\sigma\lambda,\kappa\nu\in\mathcal O[3]$. Hence
$$P_{\bar g}\Psi_0\in\mathcal O[7],\qquad P_{\bar g}\psi=\tfrac12r^{-5}\partial_r\big[r^4(2\partial_{t_*}-\partial_r)(r\psi)\big]-\tfrac12r^{-2}\eth\bar\eth\psi ,\tag{11.4}$$
the formula for $P_{\bar g}$ from the proof of Lemma 3.1. In $P_{\bar g}\Psi_0$ the coefficient of $r^{-p-1}(\log r)^j$ receives from the terms without $\partial_{t_*}$ only contributions of $\Psi_0^{[p-1,\cdot]}$, which vanish for $\mathrm{Re}\,p<6$. So for $\mathrm{Re}\,p<p_\sharp$ and all $j\geq0$
$$(5-p)\,\partial_{t_*}\Psi_0^{[p,j]}+(j+1)\,\partial_{t_*}\Psi_0^{[p,j+1]}=0 .\tag{11.5}$$
If $p\ne5$, downward induction in $j$ gives $\partial_{t_*}\Psi_0^{[p,j]}=0$ for all $j$. If $p=5$, (11.5) gives this for all $j\ge1$.

(ii) In the Bianchi equation (1), resp. (1.7), for $D\Psi_i$, collect everything except the leading part of $D\Psi_i-(5-i)\rho\Psi_i$. With the orders just listed the result is
$$\big(\partial_r+\tfrac{5-i}r\big)\Psi_i\in\mathcal O[7-i],\qquad i=1,2,3,4 .$$
(For instance $\kappa\Psi_{i+1}$ has order $3+(4-i)$, $\bar\delta\Psi_{i-1}$ has order $1+(6-i)$, and $\mathcal O[2]\partial_{t_*}\Psi_i$ has order $2+(5-i)$.) The coefficient of $r^{-p-1}(\log r)^j$ on the left is $(5-i-p)\Psi_i^{[p,j]}+(j+1)\Psi_i^{[p,j+1]}$. For $\mathrm{Re}\,p<6-i$ all these vanish, so $\Psi_i^{[p,j]}=0$ unless $(p,j)=(5-i,0)$.

*Remainder orders.* If one factor $k_{\mu\nu}$ is replaced by its remainder, of order $N+\epsilon$, the count gives remainder orders $\ge N+2+\epsilon$ for $\Psi_0$, $\ge N+1+\epsilon$ for $\Psi_1,\kappa,\sigma$, and $\ge N+\epsilon$ for all other quantities. (For $\Psi_0$ and $\sigma$ one uses that they have spin weight 2: terms with a single factor $k_{00}$ and one slot $\underline e_1$, or with two factors $k_{00}$ and two slots $\underline e_1$, have spin weight 0 and do not occur.) So (11.4) holds with a remainder order $\ge N+3+\epsilon$, and the equations in (ii) hold up to orders $\geq p_\sharp-i+1$. This is what was used.

(iii) $g_K$ satisfies the assumptions with $h=0$; the first step of (i) is replaced by (5.1). So (i) and (ii) hold for $g_K$. Its curvature is in $\mathcal O[3]$ in every component, so $\Psi_3^0=\Psi_4^0=0$ in (ii). By the proof of (5.1) the null rotation (1.6) with a parameter $\varsigma\in\mathcal O[1]$ aligns $l$ with the principal direction $l_K$. After it $\Psi_0=\Psi_1=0$, that is
$$\Psi_1+3\varsigma\Psi_2+3\varsigma^2\Psi_3+\varsigma^3\Psi_4=0,\qquad\Psi_0+4\varsigma\Psi_1+6\varsigma^2\Psi_2+4\varsigma^3\Psi_3+\varsigma^4\Psi_4=0 .$$
As $\Psi_2^0\ne0$, the first equation and (ii) give $\varsigma=r^{-1}\varsigma_0+\mathcal O[p_\sharp-4]$, and then the second one gives (iii). $\square$

**Consequence.** Let $\tilde u=\Psi_0[g]-\Psi_0[g_K]$ as above, and put $c^{[p,j]}(\omega):=\Psi_0[g]^{[p,j]}=\tilde u^{[p,j]}$ for $(p,j)\ne(5,0)$, $\mathrm{Re}\,p<p_\sharp$. By (P2) the term $r^{-p}(\log r)^jc^{[p,j]}$ belongs to the order-$p$ part of $\tilde u$ at $I^0$. Since $\tilde u$ has order $\ge2+z_0$ there,
$$c^{[p,j]}=0\ \text{ for }\mathrm{Re}\,p<2+z_0;\qquad\text{and under (S$_J$) also for }\mathrm{Re}\,p=2+z_0,\ p\ne2+z_0.\tag{11.6}$$
Let $2+z_0<p_\sharp$, and let $\psi_I$ be the order-$(2+z_0)$ part of $\tilde u$ at $I^0$. As in the proof of Lemma 5.3(b), $\psi_I$ is the $(l,m,l,m)$-component of the linearised curvature of the order-$z_0$ part of $h$; under (S$_J$) $(S+2+z_0)^{J+1}\psi_I=0$. Near the light cone, with $v=|t_*|/r\to0$ and some $\eta>0$,
$$\psi_I=r^{-5}a_I(t_*,\omega)+r^{-2-z_0}\sum_{j}c^{[2+z_0,j]}(\omega)(\log r)^j+O(r^{-2-z_0}v^{\eta}),\qquad(2+z_0,j)\ne(5,0)\text{ in the sum}.\tag{11.7}$$

### 11.4 Timelike infinity

Let $\mathcal W=\{t_*\ge T,\ r\ge R_0\}$ with $T,R_0$ large, with the tetrad adapted to $\bar g$; from here on the polar axis of the spherical coordinates is the axis of the final black hole. For $g_b$ in this tetrad $\Psi_2=-\mathfrak mr^{-3}+O(r^{-4})$, and $\Psi_i=O(r^{-4})$ for $i=1,3,4$. By Proposition 6.2(a) $\mathrm{Riem}(g)-\mathrm{Riem}(g_b)$ has order $\ge4$ at $\iota^+$. (The tetrads built from $g$ and from $g_b$ differ there at order $\ge1$, which contributes order $1+3$ to the differences below.) With Lemma 11.3(ii), where no logarithms occur at the leading order, (P3) gives for $i=1,\dots,4$
$$|\Psi_i-\Psi_i[g_b]|\le Cr^{-4+\delta}(r/t_*)^{\kappa'}\ \ (r\le ct_*),\qquad|\Psi_i-\Psi_i[g_b]|\le Ct_*^{-4+\delta}(t_*/r)^{5-i}\ \ (r\ge ct_*).\tag{11.8}$$
So on $\mathcal W$ the equation $\Psi_1+3\varsigma\Psi_2+3\varsigma^2\Psi_3+\varsigma^3\Psi_4=0$ is dominated by its first two terms and has a unique root with $\varsigma=-\frac{\Psi_1}{3\Psi_2}(1+o(1))$; it satisfies $\varsigma=O(r^{-1+\delta})$ for $r\le ct_*$ and $\varsigma=O(t_*^{\delta}/r)$ for $r\ge ct_*$. The null rotation (1.6) with parameter $\varsigma$ yields a tetrad with $\Psi_1=0$. Its $\Psi_0$ is, as in (7.4),
$$\psi:=\Psi_0-6\varsigma^2\Psi_2-8\varsigma^3\Psi_3-3\varsigma^4\Psi_4 .$$
*$\psi$ is partially polyhomogeneous on $\mathcal W$.* In terms of $\mathsf s:=r\varsigma$ the cubic equation reads
$$\mathsf s=-\frac1{3r^3\Psi_2}\big(r^4\Psi_1+3\,\mathsf s^2\,r^2\Psi_3+\mathsf s^3\,r\Psi_4\big).$$
At every face of $\mathcal W$ the function $r^3\Psi_2$ has order 0 with a leading term without logarithms and without zeros: $-\mathfrak m$ at $\iota^+$; $\Psi_2^0(t_*,\omega)$ at $\mathscr I^+$, close to $-\mathfrak m$ by (11.8); $r^3\Psi_2[g_b]$ at $\mathcal K^+$. So $(r^3\Psi_2)^{-1}$ is partially polyhomogeneous. At $\iota^+$ $r^2\Psi_3$ and $r\Psi_4$ have orders $\ge2$ and $\geq3$; so every iteration of the equation gains two orders, up to logarithms, and yields the expansion of $\mathsf s$. At $\mathscr I^+$ and $\mathcal K^+$ the four coefficients are bounded, without logarithms at order 0 (Lemma 11.3(ii)), and $\mathsf s$ is a simple root, hence a smooth function of them. The same argument applies to $b$ in (7.3) and to $\Psi$.

$\psi$ has the following properties.

* *At $\mathscr I^+$:* by Lemma 11.3(ii) $\varsigma=r^{-1}\varsigma_0+\mathcal O[p_\sharp-4]$, so $\psi-\Psi_0=r^{-5}G(t_*,\omega)+\mathcal O[p_\sharp]$. Hence $\psi^{[p,j]}=c^{[p,j]}$ for $(p,j)\neq(5,0)$, $\mathrm{Re}\,p<p_\sharp$.
* *At $\mathcal K^+$:* $\psi=0$ for $h=0$, since $g_b$ is of type D. So for $r\le ct_*$ every term of $\psi$ contains a factor $h$, and $\psi$ has order $\ge\kappa$ at $\mathcal K^+$.
* *At $\iota^+$:* $\psi$ has order $\ge5$, because $\Psi_0$ does by Proposition 6.2(a), $\varsigma$ has order $\ge1$, $\Psi_2$ has order $\geq3$, and $\Psi_3,\Psi_4$ have order $\ge4$. The tetrad differs from the flat one by terms of order $\ge1$, so $P_g-P_{\bar g}$ has order $\ge3$, and $P_g\psi=0$ by (1.5). So if $\psi$ has order $\ge w_1$ at $\iota^+$, then $\psi^{(w)}$ solves (T$_\ell$) for all $w$ with $\mathrm{Re}\,w<\min(w_1+1,\,N+2+\epsilon)$.
* *Growth at $r\to0$:* by (P3) $\psi^{(w)}=O(r^{\kappa-\mathrm{Re}\,w-\delta})$ for fixed $t$, with b-derivatives. For $\mathrm{Re}\,w<N+2+\epsilon$ the exponent is $>-3$, since $\kappa=N-1+\epsilon_{\mathcal K}$: for $N=3$ this is (H$_3$), for $N=4$ it is Theorem A.
* *Light cone from the inside:* by (P2), for $\mathrm{Re}\,w<p_\sharp$,
$$\psi^{(w)}=r^{-5}a_w(t_*,\omega)+r^{-w}\sum_jc^{[w,j]}(\omega)(\log r)^j+O(r^{-\mathrm{Re}\,w}v^{\eta}),\qquad(w,j)\ne(5,0)\text{ in the sum}.\tag{11.9}$$

**Proposition 11.4.** (i) $\psi$ has order $\ge\min(2+z_0,p_\sharp)$ at $\iota^+$. (ii) If $2+z_0<p_\sharp$ and (S$_J$) holds, then the only part of $\psi$ at $\iota^+$ whose order has real part $2+z_0$ and which can be nonzero is
$$\psi^{(2+z_0)}=t^{-2-z_0}\sum_{j=0}^J(\log t)^j\Big(\sum_mc_m^j\,{}_2Y_{2m}+O\big((r/t)^{1-\delta}\big)\Big),\qquad c_m^J=\mathcal A_m[F].$$

*Proof.* *Step 1: a nonzero part at $\iota^+$ needs a conserved coefficient.* Let $5\le\mathrm{Re}\,w<p_\sharp$, let $\psi^{(w)}$ solve (T$_\ell$), and suppose $\psi^{(w)}_{\ell m}\ne0$. Let $J'$ be minimal with $(S+w)^{J'+1}\psi^{(w)}_{\ell m}=0$. Then $(S+w)^{J'}\psi^{(w)}_{\ell m}$ is a nonzero homogeneous solution of (T$_\ell$) satisfying the growth condition of Lemma 3.2. So it equals $K\Psi_{\ell,z}$ with $z=w-2$ and $K\ne0$; the formula for $\Psi_{\ell,z}$ makes sense for all $z$. By the connection formulas for ${}_2F_1$ (check H4), as $v=t_*/r\to0$,
$$r^{2+z}\Psi_{\ell,z}=\tfrac1{\kappa_\ell(z)}+O(v)+d_\ell v^{3-z}(1+O(v))\ \ (3\le\mathrm{Re}\,z<4,\ z\ne3),\qquad r^5\Psi_{\ell,3}=-A_\ell\log v+B_\ell+o(1),$$
with $\frac1{\kappa_\ell(z)}=\frac{2^{-\ell-z}\,\Gamma(2\ell+2)\,\Gamma(3-z)}{\Gamma(\ell+3)\Gamma(\ell+2-z)}\neq0$ and $A_\ell=\frac{2^{-\ell-3}\,\Gamma(2\ell+2)}{\Gamma(\ell-1)\Gamma(\ell+3)}>0$. Note $-\log v=\log r-\log t_*$. Apply $(S+w)^{J'}$ to (11.9); $S+w$ acts on $r^{-w}(\log r)^j$ like $\partial_{\log r}$ on $(\log r)^j$. Comparing the coefficients of $r^{-w}$, resp. of $r^{-5}\log r$ if $w=5$, we get
$$\frac K{\kappa_\ell(z)}=J'!\;c^{[w,J']}_{\ell m}\ \ (w\ne5),\qquad KA_\ell=(J'+1)!\;c^{[5,J'+1]}_{\ell m}\ \ (w=5).\tag{11.10}$$
So some $c^{[w,j]}$ with $(w,j)\ne(5,0)$ is nonzero.

*Step 2: vanishing.* Suppose (i) is false and let $w_1<\min(2+z_0,p_\sharp)$ be the smallest real part of an order $w$ with $\psi^{(w)}\ne0$. By the properties above $w_1\ge5$, and the $\psi^{(w)}$ with $\mathrm{Re}\,w=w_1$ solve (T$_\ell$). This contradicts Step 1 and (11.6). In the same way, in (ii) only $w=2+z_0$ is possible. Moreover $(S+2+z_0)^{J+1}\psi_I=0$ and (11.7) imply $c^{[2+z_0,j]}=0$ for $j>J$ if $z_0>3$, and for $j>J+1$ if $z_0=3$; so $J'\le J$ in (11.10).

*Step 3: amplitude.* The second version of Lemma 3.4 (in §10; its proof does not use $z_0<3$) gives the expansion in (ii) with some coefficients $c_m^j$. Fix $m$ and put $w=2+z_0$, $Y^+:=\mathsf X\psi^{(w)}_{2m}$ on $\{0<r<t\}$, $Y^-:=\mathsf X(\psi_I)_{2m}$ on $\{r>|t|\}$. By Lemma 11.1 both are functions of $t+r$. As they are log-homogeneous, $Y^\pm=\sum_jC_j^\pm\,(t+r)^{-w}(\log(t+r))^j$. By (11.7), (11.9) and (11.2) both have at the light cone the *same* leading behaviour
$$r^{-w}\sum_jc^{[w,j]}_{2m}\big[(5-w)(\log r)^j+j(\log r)^{j-1}\big],$$
because the terms $r^{-5}a_I$ and $r^{-5}a_w$ are annihilated. Since $t+r=2r+t_*$, this determines the coefficients, and $C_j^+=C_j^-$ for all $j$. Letting $r\to0$ in $Y^+$ we find $C_j^+=5c_m^j$. On the other side apply $\frac1{J!}(S+w)^J$, which commutes with $\mathsf X$: $C_J^-(t+r)^{-w}=\mathsf X(\psi_F)_{2m}$, where $\psi_F=\frac1{J!}(S+w)^J\psi_I$ is the homogeneous field generated by $q(D)$ (see the proof of Theorem G, Lemma 5.3(b)). At $t=0$, $r=1$ we have $r\partial_r\psi_F=-w\psi_F$, and $5-w=3-z_0$. So $C_J^-=5\mathcal A_m[F]$. $\square$

*Remark.* For $z_0=3$, $J=0$, (11.10) says: a $t_*^{-5}$ tail is present if and only if $\Psi_0$ has a term $r^{-5}\log r$ on $\mathscr I^+$ with nonzero $\ell=2$ part, that is, if peeling fails by a logarithm at this order.

### 11.5 The curvature scalar and genericity

**From $\psi$ to $\Psi$.** For $R_0\le r\le ct_*$ the tetrad $\mathbb T[g]$ and the tetrad of §11.4 both have $\Psi_1=0$ and are $O(r^{-1+\delta})$-close to the flat tetrad. Multiply all curvature components by $r^3$; then Lemma 9.4 applies and gives $\Psi=(1+O(r^{-1+\delta}))\psi$, with b-derivatives. So $\Psi$ has order $\ge\min(2+z_0,p_\sharp)$ at $\iota^+$, and under the assumptions of Proposition 11.4(ii) its part of order $2+z_0$ is $\psi^{(2+z_0)}$. Moreover $\Psi$ has order $\ge\kappa$ at $\mathcal K^+$. Hence (7.5) holds with $w_0=\min(2+z_0,p_\sharp)-\delta_0$ in general, and with $w_0=2+z_0$ and an additional factor $(\log t_*)^J$ in the situation of Proposition 11.4(ii).

**The Kerr face.** Sections 7.2–7.4 now apply, with the modifications of §10 for the logarithms. The only restriction on $w_0$ there was $0<w_0-a'<5$ for $\kappa'\le a'<w_0$; it holds because $w_0<6$ and $\kappa'>2$. In §7.4 $\Psi_0^{(w_0)}$ is replaced by $\psi^{(w_0)}$, and (7.4) is not needed. This proves the statements on $\Psi$ in (a) (where $p_\sharp=6$), Theorem G(i) in (b), and the corresponding statements in (c), where $p_\sharp=5+\epsilon$: for $z_0=3$ one has $2+z_0<p_\sharp$, and for $z_0>3$ one can take $w_0>5$.

**The amplitude in terms of $E^0,B^0$.** Let $F$ be homogeneous of degree $-2-z$, $z>1$ real, with $E^0,B^0$ defined by (2.2). *Then* $2(E^0-iB^0)_{ij}m^im^j=\sum_m\mathcal A_m[F]\,{}_2Y_{2m}$. In the proof of Lemma 8.2 the matrices $E^0,B^0$ depend only on the ingoing part of the $\ell=2$ part of $F$, and $E^0-iB^0$ is the value at $r=0$, $t=1$ of the field that is regular at $r=0$ and has the same ingoing part. By Lemma 11.1 the same is true of $\mathcal A_m$ and of the component $\psi$, because $\mathsf X$ annihilates the outgoing solutions $r^{-5}f(t-r)$ of (T$_2$). (For $z=3$ the solutions are spanned by those of $\chi=[f(t+r)-f(t-r)]/r$ with $f=y^2\log|y|$ and of $\chi=(t+r)^2/r$; for the latter $\psi$ is a multiple of $r^{-5}$ and $\langle h_{ij}\rangle=0$, so both sides vanish. For $z=4$ they are spanned by those of $\chi=f(t+r)/r$ and $\chi=f(t-r)/r$ with $f=y\log|y|$, because the fields of $\chi=(t\pm r)/r$ have no curvature. In general both sides are linear functionals of the Cauchy data of $F$ at $t=0$ that depend analytically on $z$, and every homogeneous solution for one $z$ belongs to a family of solutions which is analytic in $z$; so the identity holds for all $z>1$ once it is known for $1<z<3$.)

**Genericity.** Let now $C_s(q)_m:=\mathcal A_m[(\Lambda_s)_*F_q]$; then $(c_m)=\mathsf D\,C_s(q(D))$ with $s$ the parameter of $\phi_{\mathsf S}$ and the unitary matrix $\mathsf D$ of §8.1. This functional involves $F_q$ and its first derivatives only on the set $\Lambda_s^{-1}(\{0\}\times S^2)$, which for $|s|\le s_0$ stays in a compact subset of $\{|x|>|t|\}$. So $C_s$ is real-linear in $q$, continuous in $(s,q)$, and smooth in $s$. Let $V$ be defined as in §8.1 with $f=|y|^{5-z_0}$ and $f=|y|^{6-z_0}$, resp. $f=y^2\log|y|$ and $f=y^3\log|y|$ if $z_0=3$ (then the fields are homogeneous because (8.1) vanishes for $f=y^2$ and its curl for $f=y^3$).

*$C_s|_V$ is an isomorphism for every $s$.* It suffices to consider a boost along the $z$-axis (§8.3). Fix real symmetric trace-free matrices $C,C'$, and for $z>1$ let $F^z$ be the curvature of $h^{\rm el}+h^{\rm mag}$, formed with $C$, $|y|^{5-z}$ and with $C'$, $|y|^{6-z}$. By (8.2) its value at $r=0$, $t=1$ is $\sum_ma_m(z){}_2Y_{2m}:=-\frac45\big(f_z^{(7)}(1)C_{ij}+i\tilde f_z^{(8)}(1)C'_{ij}\big)m^im^j$ with $f_z^{(7)}(1)=\prod_{j=0}^6(5-z-j)$ and $\tilde f_z^{(8)}(1)=\prod_{j=0}^7(6-z-j)$. For $1<z<3$ Lemma 11.1(iii) and (8.5) give
$$\mathcal A_m[(\Lambda_s)_*F^z]=\lambda_m(s;z)\,a_m(z),\qquad\lambda_m(s;z)=2\pi\int_0^\pi{}_2S_m(\theta)\,{}_2S_m(\tilde\theta(\theta))\,A(\theta)^{-z}\sin\theta\,d\theta .\tag{11.11}$$
Off the light cone $F^z$ depends analytically on $z$, and so do both sides of (11.11). So (11.11) holds for all real $z>1$, and $\lambda_m(s;z)>0$ for all of them. For $3<z_0<4$ neither product vanishes, and $(C,C')\mapsto(a_m(z_0))$ is an isomorphism onto $\mathbb C^5$. For $z_0=3$ take $\tilde f=\mathrm{sgn}(y)|y|^{6-z}$ in the magnetic part instead of $|y|^{6-z}$. This changes only the outgoing part of the field and its sign for $y<0$, hence neither side of (11.11), since for $z<3$ outgoing parts do not contribute to the light-cone coefficient. Divide by $3-z$ and let $z\to3$. As $(|y|^{5-z}-y^2)/(3-z)\to y^2\log|y|$ and $(\mathrm{sgn}(y)|y|^{6-z}-y^3)/(3-z)\to y^3\log|y|$, and the fields belonging to $y^2$ and $y^3$ vanish, (11.11) holds for the fields in $V$, with $f^{(7)}(1)=48$ and $\tilde f^{(8)}(1)=144$. (Check H4 confirms $\mathcal A_m=2(E-iB)_m$ at $r=0$ for these fields for eight values of $z$.) $\square$

With this functional the set $\mathcal U$ is defined as in §8.3, and the proof that it is open and dense is the same. Lemma 8.3 is applicable since $z_0<N+\epsilon_0$; logarithms are treated as in §10 (for $z_0=3$ with $\frac1{J+1}y^2(\log|y|)^{J+1}$). This proves Theorem G(ii) and, with §8.4, Corollary D in (b) and (c).

### 11.6 From the curvature to the metric

In §9 the rate of $\Psi$ was transferred to the metric, but only for rates below 5: tensors of size $t_*^{-a}r^{a-1}$ grow like $r^4$ for $a=5$, and there the iteration of §9.3 has to stop. This is a defect of the gauge near $\iota^+$. If the curvature is known to be small there, the gauge can be improved, by one power of $r$ at a time, and the iteration can be continued. So the metric inherits the rate of $\Psi$ also beyond 5, and only (H$_3$) and the bound for $\Psi$ are needed.

**Proposition 11.5.** Let $g$ be as in (H$_3$) with $z_0\ge3$, and let $5\le w_0<8$ be such that for every $a<w_0$ there are $c_a,C_a>0$ with
$$|\Psi|_b\le C_a\,t_*^{-a}\qquad\text{on }\{r\le c_at_*\}.\tag{11.12}$$
(This is true if $\mathsf S(a)$ of §7.3 holds for all $a<w_0$, also with an additional factor $(\log t_*)^J$ on the right.)

(i) For every $a<w_0$ there is $\Phi$ as in Theorem E with $\Phi^*g-g_b=O(t_*^{-a})$ on compact $r$-sets.

(ii) If on compact $r$-sets $\Psi=t_*^{-w_0}\big(\sum_{j=0}^J(\log t_*)^j\sum_mc_m^j\,\mathcal R_m\,{}_2Y_{2m}+O(t_*^{-\eta})\big)$ for some $J\in\mathbb N_0$, $\eta>0$, then there are $\Phi$ as in Theorem E and $\eta'>0$ with
$$\Phi^*g-g_b=t_*^{-w_0}\Big(\sum_{j=0}^J(\log t_*)^j\,\mathfrak h_j+O(t_*^{-\eta'})\Big),$$
where every $\mathfrak h_j$ is of the form given in (2.3) and $\mathsf T_0\mathfrak h_j=\sum_mc_m^j\,\mathcal R_m\,{}_2Y_{2m}$. If $(c_m^J)_m\ne0$, Corollary F holds with $t_*^{-w_0}(\log t_*)^J$ in place of $t_*^{-(2+z_0)}$, as in Theorem G(iv).

For the proof let $\kappa'\in(2,3)$, $\kappa'<\kappa$, be as in §9.3. For $s\in\{1,2,3,4\}$ and $s+1\le a<s+4$ consider

> $\mathsf M_s(a)$: for every $\epsilon>0$ there is a diffeomorphism $\Phi$ from some $\mathcal V_c$ onto its image such that $k:=\Phi^*g-g_b$ satisfies $|k|_b\le C\,t_*^{-a}\,r^{a-s+\epsilon}$ on $\mathcal V_c$, and $\Phi$ is a composition of finitely many time-one flows of vector fields $-Y$ of the form
> $$Y=Y'+\sum_\sigma C_\sigma(t_*)\,\xi_\sigma,\qquad|Y'|_b\le Ct_*^{-a_1}r^{a_1+\epsilon},\quad|C_\sigma|\le Ct_*^{1-a_1},\quad|C'_\sigma|\le Ct_*^{-a_1},\qquad a_1\ge\kappa',\tag{11.13}$$
> with Killing fields $\xi_\sigma$ of $g_b$.

$\mathsf M_1(a)$ is $\mathsf M(a)$ of §9.3: by (9.8) the maps constructed there are of this form. By the proof of Theorem E $\mathsf M_1(a)$ holds for all $a<5$, because $\min(2+z_0,5)=5$. As in §9.3, a map $\Phi$ of this kind satisfies $\Phi-\mathrm{id}=O(t_*^{1-\kappa'})$ on compact $r$-sets, its Jacobian in the frame $(\partial_{t_*},\partial_x)$ is $1+O(t_*^{-1+\epsilon'})$, and pull-back by it preserves bounds of the form $|u|_b\le Ct_*^{-A}r^B$.

**Lemma 11.6 (improvement of the gauge).** Let $s\in\{1,2,3\}$, $s+3\le w_0$ and $s+2<a<w_0$, and let (11.12) hold. Then $\mathsf M_s(a)$ implies $\mathsf M_{s+1}(a)$.

*Proof.* Let $\Phi,k$ be as in $\mathsf M_s(a)$, $g_1:=\Phi^*g=g_b+k$ and $W:=\mathrm{Riem}(g_1)-\mathrm{Riem}(g_b)$. The number $\epsilon>0$ may increase from line to line, but can be made arbitrarily small. All bounds are for $r\le ct_*$ and include b-derivatives. Note $|k|_b\le Cr^{-1+\epsilon}(r/t_*)^{\kappa'}$. (All inequalities between weights are verified in check E5.)

*Step 1: two bounds for $W$.*
$$|W|_b\le Ct_*^{-a}r^{a-s-2+\epsilon},\qquad|W|_b\le Cr^{-4+\epsilon}\Big(\frac r{t_*}\Big)^{\kappa'}.\tag{11.14}$$
The first one is clear. For the second one write $W=\Phi^*\big(\mathrm{Riem}(g)-\mathrm{Riem}(g_b)\big)+\big(\Phi^*\mathrm{Riem}(g_b)-\mathrm{Riem}(g_b)\big)$. The first term is bounded by (7.1), where $w_3=4-\delta$. As $\mathrm{Riem}(g_b)=O(r^{-3})$ is invariant under the $\xi_\sigma$, (11.13) gives $\mathcal L_Y\mathrm{Riem}(g_b)=O(r^{-4}|Y'|_b+r^{-2}|C_\sigma'|)=O(r^{-4+\epsilon}(r/t_*)^{\kappa'})$, and the second term is bounded by integration along the flows.

*Step 2: the component of weight 2.* Let $\Psi_i'$ be the curvature components of $g_1$ in the tetrad $(l',n',m')$ adapted to $g_b$, and let $b$ be the parameter of the null rotation that leads to $\mathbb T[g_1]$ (§7.1). $\mathrm{Riem}(g_b)$ contributes $O(r^{-3}|k|_b)$ to $\Psi_i'$, $i\ne2$, and only $O(r^{-3}|k|_b^2)$ to $\Psi_0'$. So $|b|_b\le C(r^3|W|_b+|k|_b)$, and we may use either bound in (11.14): $|b|_b\le Ct_*^{-a}r^{a-s+1+\epsilon}$ and $|b|_b\le Cr^{-1+\epsilon}(r/t_*)^{\kappa'}$. Multiplying the two,
$$r^{-3}|b|_b^2\le Ct_*^{-a}r^{a-s-3+\epsilon}.$$
The tetrads $\mathbb T[g_1]$ and $\Phi^*(\mathbb T[g])$ both have $\Psi_1=0$ and are $O(t_*^{-\eta})$-close to $(l_b,n_b,m_b)$ (up to a phase of $m$). By Lemma 9.4, applied after multiplication of all curvature components by $r^3$, $\Psi[g_1]=(1+O(t_*^{-\eta}))\,\Psi[g]\circ\Phi$ on $\{r\le ct_*\}$. This is $O(t_*^{-a}r^{a-s-3+\epsilon})$: if $a-s-3+\epsilon\ge0$, by (11.12); otherwise by (11.12) with $s+3-\epsilon<w_0$ in place of $a$, since $r^{a-s-3+\epsilon}\ge(ct_*)^{a-s-3+\epsilon}$ for $r\le ct_*$. As in (7.4), $\Psi_0'=\Psi[g_1]+O(r^{-3}|b|_b^2)$. Finally $W(l',m',l',m')=\Psi_0'+O(r^{-3}|k|_b^2)$, and replacing $(l',m')$ by the flat vectors $(\underline l,\underline m)$ costs $O(r^{-1+\epsilon}|W|_b)$. Altogether
$$W(\underline l,\underline m,\underline l,\underline m)=O(t_*^{-a}r^{a-s-3+\epsilon}).$$

*Step 3: the other components.* For $r\ge R_0$ use the coordinates $(t,x)$. Subtract the Bianchi identities and the equations $\mathrm{Ric}=0$ for $g_1$ and $g_b$:
$$\partial_{[e}W_{ab]cd}=\Gamma(g_1)*W+\big(\Gamma(g_1)-\Gamma(g_b)\big)*\mathrm{Riem}(g_b),\qquad\bar g^{ac}W_{abcd}=(\bar g^{-1}-g_1^{-1})*W+(g_b^{-1}-g_1^{-1})*\mathrm{Riem}(g_b).$$
Here $\Gamma(g_1)=O(r^{-2+\epsilon})$, $\Gamma(g_1)-\Gamma(g_b)=O(r^{-1}|k|_b)$ and $\bar g^{-1}-g_1^{-1}=O(r^{-1+\epsilon})$. By (11.14) $r\,\partial_{[e}W_{ab]cd}$ and $\bar g^{ac}W_{abcd}$ are $O(t_*^{-a}r^{a-s-3+\epsilon})$. Let $W^\circ$ be the trace-free part of $W$ with respect to $\bar g$. It has the algebraic symmetries of a Weyl tensor, $W-W^\circ$ is a linear expression in the traces of $W$, and so $W-W^\circ$ and $r\,\partial_{[e}W^\circ_{ab]cd}$ are of the same size $O(t_*^{-a}r^{a-s-3+\epsilon})$. Therefore the components $\Psi_i^\circ$ of $W^\circ$ in the flat tetrad satisfy the flat Bianchi equations along $\underline l=\partial_r|_{t_*}$ (see the proof of Lemma 3.6) up to errors of this kind: for $i=1,2,3,4$
$$\partial_r\big(r^{5-i}\Psi_i^\circ\big)=\tfrac1{\sqrt2}\,r^{4-i}\,\bar\eth\Psi_{i-1}^\circ+O\big(t_*^{-a}r^{a-s+1-i+\epsilon}\big)\qquad\text{at fixed }(t_*,\omega).\tag{11.15}$$
(Check H6.) By Step 2 $\Psi_0^\circ=O(t_*^{-a}r^{a-s-3+\epsilon})$. At $r=R_0$ all components are $O(t_*^{-a})$. Since $a-s+1-i\ge a-s-3>-1$, integration from $R_0$ gives $\Psi_i^\circ=O(t_*^{-a}r^{a-s-3+\epsilon})$ for $i=1,2,3,4$ in turn. Hence
$$|W|_b\le Ct_*^{-a}r^{a-s-3+\epsilon}.\tag{11.16}$$

*Step 4: radial gauge.* Write $D:=r\partial_r$ at fixed $t=t_*+r$, for $r\ge R_0$. By (11.16)
$$D\mathrm{Riem}_{\bar g}(k)=W+O(r^{-3}|k|_b+r^{-2}|k|_b^2)=O(t_*^{-a}r^{a-s-3+\epsilon}).$$
Define a 1-form $\varpi$ by integration along the rays from $r=R_0$ at fixed $t$: with $\varpi_r=x^i\varpi_i/r$,
$$\varpi_r=\int_{R_0}^rk_{rr}\,d\rho,\qquad\varpi_0=\int_{R_0}^r(2k_{r0}-\partial_t\varpi_r)\,d\rho,\qquad\varpi_j=r\int_{R_0}^r\rho^{-2}\big(2\rho\,k_{rj}-\partial_j(\rho\,\varpi_r)\big)d\rho .$$
Then $|\varpi|_b\le Ct_*^{-a}r^{a-s+1+\epsilon}$, and $\hat k:=k-\bar\delta^*\varpi$ satisfies $x^i\hat k_{i\nu}=0$ (check H5). For such a tensor, with $P_i=1$ for spatial indices and $P_0=0$,
$$2x^ix^j\,D\mathrm{Riem}_{\bar g}(\hat k)_{\mu i\nu j}=-\big[D(D-1)+(P_\mu+P_\nu)(D-1)+2P_\mu P_\nu\big]\hat k_{\mu\nu},\tag{11.17}$$
i.e. $-D(D-1)\hat k_{00}$, $-(D+1)(D-1)\hat k_{0j}$, $-D(D+1)\hat k_{ij}$ (check H5). The left-hand side is that of $k$, hence $O(t_*^{-a}r^{a-s-1+\epsilon})$. These are ordinary differential equations along the rays with exponents $0,\pm1$, and with initial values $O(t_*^{-a})$ at $r=R_0$. Since $a-s-1>1$, integration gives $|\hat k|_b\le Ct_*^{-a}r^{a-s-1+\epsilon}$.

Let $\tilde\varpi=\chi\varpi$ with a cutoff $\chi=\chi(r)$, $\chi=0$ near $r\le R_0$ and $\chi=1$ for $r\ge2R_0$, extended by 0, and let $Y=\frac12\tilde\varpi^\sharp$, so that $\mathcal L_Yg_b=\delta^*\tilde\varpi$. $Y$ is of the form (11.13) with $C_\sigma=0$. Since $\delta^*-\bar\delta^*=O(r^{-2})$ as an algebraic operator, $k-\mathcal L_Yg_b=O(t_*^{-a}r^{a-s-1+\epsilon})$. With $\varphi_1$ the time-one flow of $-Y$ and (9.9), $(\Phi\circ\varphi_1)^*g-g_b$ differs from this by terms of size $r^{-1}|Y|_b(|k|_b+|\mathcal L_Yg_b|_b)=O(t_*^{-2a}r^{2a-2s+\epsilon})$, which is $O(t_*^{-a}r^{a-s-1+\epsilon})$ since $r\le t_*$ and $s\ge1$. So $\mathsf M_{s+1}(a)$ holds. $\square$

**The step.** *Proposition 9.3 holds for $s+1\le a<a'<\min(a+1,s+4)$ with $\mathsf M_s(a)$ in place of $\mathsf M(a)$ and*
$$|e|_b\le Ct_*^{-a'}r^{a'-s+\epsilon},\quad|\beta|\le Ct_*^{-a},\quad\|h_2\|\le C\min(t_*^{-a},t_*^{-2-s+\epsilon}),\quad\|h_3\|\le C\min(t_*^{-a},t_*^{-3-s+\epsilon}).$$
The proof is the same with every exponent of $r$ lowered by $s-1$: $f_1=O(t_*^{-a}r^{a-s-1+\epsilon})$, $\omega_1=O(t_*^{-a}r^{a-s+1+2\epsilon})$, $k_1=O(t_*^{-a}r^{a-s+2\epsilon})$, $f_2=O(t_*^{-a'}r^{a'-s-2+2\epsilon})$, and $k_2=\mathsf R_{a'-s+3\epsilon}f_2=O(t_*^{-a'}r^{a'-s+3\epsilon})$ with $0<a'-s+3\epsilon<4$. On the shell $r\sim t_*$ now $k_3=O(t_*^{-s+3\epsilon})$. So $|c_\sigma|\le C\min(t_*^{-a},t_*^{-s-p_\sigma+3\epsilon})$ for $p_\sigma\ge0$, and $c_\sigma\omega_\sigma=O(t_*^{-a}r^{a-s+1+4\epsilon})$. In Step 4 the condition $a\ge2$, needed for the Killing part $\mathcal L_{C_\sigma\xi_\sigma}g_b=O(t_*^{-a}r)$, becomes $a\ge s+1$. (Check E5 verifies all inequalities for $s=1,2,3,4$.)

*Proof of Proposition 11.5.* Proposition 9.5 and the proof of Theorem E apply with $\mathsf M_s$ in place of $\mathsf M$ and $w_0$ in place of $w_*$. So $\mathsf M_s(a)$ with $s+1\le a<w_0$ implies $\mathsf M_s(a'')$ for all $a''<\min(a+1,w_0,s+4)$. (For $h_\ell(t_*)$ use $t_*^{-a''}r^\ell\le t_*^{-a''}r^{a''-s+\epsilon}$ if $\ell\le a''-s+\epsilon$, and the second bound, $t_*^{-\ell-s+\epsilon}r^\ell$, otherwise.) Let $s_0\in\{2,3,4\}$ be the integer with $s_0+3\le w_0<s_0+4$. *For $1\le s\le s_0$, $\mathsf M_s(a)$ holds for all $s+1\le a<\min(w_0,s+4)$.* This is true for $s=1$. If it is true for some $s<s_0$, then Lemma 11.6, which applies because $s+3<w_0$, gives $\mathsf M_{s+1}(a)$ for $s+2<a<\min(w_0,s+4)$, and the iteration gives it for $s+2\le a<\min(w_0,s+5)$. For $s=s_0$ we obtain (i).

(ii) Take $s=s_0$, and choose $a<w_0<a'<\min(a+1,s_0+4)$. By Proposition 9.5, with the logarithms as in §10, $h_2(t_*)$ and $\beta(t_*)$ have expansions of the same form as $\Psi$, and $h_3(t_*),e=O(t_*^{-w_0-\eta'})$ on compact sets. This is the claimed expansion. The proof of Corollary F in §9.6, with the logarithms as in §10, uses nothing else. $\square$

**End of the proof of Theorem H.** By §11.5, $\mathsf S(a)$ of §7.3, and hence (11.12), holds for all $a<w_0$, with $w_0=\min(2+z_0,p_\sharp)-\delta_0$ for every small $\delta_0>0$, and with $w_0=2+z_0$ under the assumptions of (b), and of (c) if $z_0=3$. So the statements on the metric follow from Proposition 11.5. (If $z_0=3$, the one in (a) is contained in Theorem E(a).) $\square$


*[§11.7 (data whose leading coefficient vanishes; Propositions 11.7, 11.8) is omitted; it is not claimed.]*

## 12. Order $t_*^{-6}$: the Newman–Penrose constants

*[§12 concerns Theorem I (order $t_*^{-6}$), which is not claimed. Only the hypothesis (N), the notation $\mathcal O[p^+]$, the definition (12.1) from the statement of Theorem I, §§12.1, 12.2 and Steps 1 and 3 of §12.3 are copied, because the proof of Theorem L in §12.7 uses them.]*

Let $g$ be as in (H$_4$), $z_0\ge3$, and let $c^{[p,j]}$ be the conserved coefficients of §11.3. Consider the hypothesis

> **(N)** $c^{[p,j]}=0$ for all $(p,j)\neq(5,0)$ with $\mathrm{Re}\,p<6$; that is, $\Psi_0=r^{-5}\Psi_0^0+\mathcal O[6]$.

$\mathcal O[p^+]$ denotes the union of the $\mathcal O[p+\eta]$, $\eta>0$.

*[From the statement of Theorem I (not claimed), only the definition of the five complex numbers]*
$$\mathcal G_m:=\int_{S^2}\overline{{}_2Y_{2m}}\;\Psi_0^{[6,0]}\,d\omega\tag{12.1}$$

### 12.1 Coordinates near $\mathscr I^+$

**Lemma 12.1.** Let $g$ be as in (H$_4$), $z_0\ge3$. Near $\mathscr I^+$ there are coordinates $(t',r,\omega')$ with
$$t_*=t'+r^{-1}\sum_j\alpha_j(\omega')(\log r)^j,\qquad\omega=\omega'+r^{-2}\sum_jb_j(t',\omega')(\log r)^j\quad(\text{finite sums, in local coordinates of }S^2),$$
where $b_j$ for $j\ge1$ is independent of $t'$ and $b_0=O(|t'|^{1+\delta})$ with $t'\partial_{t'},\partial_\omega$-derivatives, such that with $\bar g':=-dt'^2-2dt'dr+r^2\mathring g(\omega')$ the components of $k'=g-\bar g'$ in the frame belonging to $\bar g'$ satisfy
$$k'_{00},k'_{0a}\in\mathcal O[2^+],\qquad k'_{01},\mathring{\mathrm{tr}}k'\in\mathcal O[1^+],\qquad k'^{TF}_{ab}=r^{-1}c_{ab}(t',\omega')+\mathcal O[1^+],\qquad k'_{1a},k'_{11}\in\mathcal O[1].\tag{12.3}$$

*Proof.* By §1.1 and [H, (3.44)] $k=g-\bar g$ has these properties, even with $k_{1a}\in\mathcal O[1^+]$, except that $k_{00},k_{0a}$ are only in $\mathcal O[2]$ (Lemma 11.2). We go through the proof of Lemma 11.2 one step further. *Nonlinear terms* in $\mathrm{Ric}_{00}$, $\mathrm{Ric}_{0a}$ are now in $\mathcal O[4]$: if $n_1=0$, this is clear; if $n_1=1$, the factors have total weight $\ge1$, so one of them has positive weight and order $\ge2$, and the order is $\ge2+1+1$; if $n_1=2$, at least two factors have positive weight. *Linear terms without $\partial_{t_*}$:* those with $k_{00},k_{0a}$ are in $\mathcal O[4]$, those with $k_{01},\mathring{\mathrm{tr}}k,k_{1a}$ in $\mathcal O[3^+]$, $k_{11}$ does not occur (by weight), and $k_{ab}^{TF}$ occurs only in $\mathrm{Ric}_{0a}$, in the form $r^{-2}(\mathrm{const}\cdot r\partial_r+\mathrm{const})\nabla^bk^{TF}_{ab}$ (by weight and spin). So by (11.3)
$$\partial_{t_*}k_{00}\in\mathcal O[2^+],\qquad(r\partial_r+3)\,\partial_{t_*}k_{0a}\in\mathrm{const}\cdot r^{-2}\nabla^bc_{ab}+\mathcal O[2^+] .$$
Hence $k_{00}^{[2,j]}$ and, for $j\ge1$, $k_{0a}^{[2,j]}$ do not depend on $t_*$, while $\partial_{t_*}k_{0a}^{[2,0]}$ is a multiple of $\nabla^bc_{ab}$. Coefficients with $\mathrm{Re}\,p=2$, $p\ne2$, do not depend on $t_*$ either. They are coefficients of $h$, because $g_K-\bar g$ has only integer exponents, so they vanish by $(*)$, as $z_0\ge3$. Since $k$ has order $\ge1$ at $I^0$ and at $\iota^+$, $k_{0a}^{[2,j]}=O(|t_*|^{1+\delta})$ by (P2), (P3).

Insert the change of coordinates into $\bar g$. With $\dot\alpha:=\partial_{\log r}\alpha$ etc.,
$$-dt_*^2-2dt_*dr=-dt'^2-2dt'dr+2r^{-2}(\alpha-\dot\alpha)\,(dr^2+dt'dr)-2r^{-1}\partial_a\alpha\,d\omega'^a(dr+dt')+\dots,$$
$$r^2\mathring g(\omega)=r^2\mathring g(\omega')-2r^{-1}(2b_a-\dot b_a)\,d\omega'^adr+2\,\partial_{t'}b_a\,d\omega'^adt'+2\nabla_{(a}b_{c)}d\omega'^ad\omega'^c+\dots,$$
where the dots contribute to $k'_{00}$, $k'_{0a}$ only at order $\ge3$ and to the other components at order $\geq2$. The terms change $k_{00}$ by $\frac12r^{-2}(\alpha-\dot\alpha)$ and $k_{0a}$ by $-\frac12r^{-2}\big(\hat e_a\alpha+2b_a-\dot b_a\big)$ at order 2. So we can choose $\alpha$ and then $b$, from the highest power of $\log r$ downwards, such that all coefficients of order 2 of $k'_{00}$ and $k'_{0a}$ vanish. $\alpha$ is independent of $t'$, because $k_{00}^{[2,j]}$ is, and $b$ has the stated properties. $k'_{1a}$ receives $r^{-1}\partial_{t'}b_a$, which is of order 1 because $\partial_{t'}b_0=\mathrm{const}\cdot\nabla^bc_{ab}$. All other changes respect (12.3). $\square$

*Remarks.* (i) At $I^0$, $\iota^+$ and $\mathscr I^+$ the change of coordinates is of relative order $\ge1$ (up to logarithms). So $k'$ satisfies the assumptions made on $k$ in §§5, 6 and 11, leading parts at $I^0$ and $\iota^+$ are not affected, and all results of these sections hold for the tetrad adapted to $\bar g'$. (For (5.1): the new $l$ differs from the old one by a null rotation with parameter in $\mathcal O[2]$.) The new coordinates and the new tetrad are used only for $r\ge ct_*$, because for $r\ll t_*$ the term $r^{-2}b_0$ is not small; for $R_0\le r\le ct_*$ we keep the old ones. On the overlap the two functions $\psi$ of §11.4 differ, by Lemma 9.4, only by a factor $1+(\text{order}\ge1\text{ at }\iota^+)$, so their leading parts at $\iota^+$ agree. (ii) The lemma applies to $g_K$ with its own functions $\alpha^K,b^K$. As $h$ has order $\ge z_0$ at $I^0$, $(*)$ in §5.3 gives $\alpha=\alpha^K$ and $b_j=b_j^K$ for $j\ge1$, and $b_0-b_0^K=O(|t'|^{2-z_0+\delta})$ for $t'\to-\infty$. As $g_K-\bar g$ contains no logarithms [H, (3.44)], in fact $\alpha_j=b_j=0$ for $j\ge1$. So the difference of $g$ and $g_K$, each in its own coordinates, still has order $\ge z_0$ at $I^0$; its leading part differs from that of $h$ by a pure gauge term $\mathcal L_V\bar g$, and the leading part $\psi_I$ of $\tilde u:=\Psi_0[g]-\Psi_0[g_K]$ is the same as in §11.3.

From now on we use these coordinates and omit the primes.

### 12.2 The conservation law

**Lemma 12.2.** Assume (N). Then $\Psi_1^0,\dots,\Psi_4^0$ from Lemma 11.3(ii) satisfy, with $\eth':=2^{-1/2}\bar\eth$,
$$\Psi_i=r^{i-5}\big(\Psi_i^0-r^{-1}\eth'\Psi_{i-1}^0\big)+\mathcal O[(6-i)^+]\qquad(i=1,\dots,4),\tag{12.4}$$
and there is a function $\sigma^0(t_*,\omega)$ with
$$\partial_{t_*}\Psi_0^{[p,j]}=0\ \ (\mathrm{Re}\,p=6,\ (p,j)\ne(6,0)),\qquad\partial_{t_*}\Psi_0^{[6,0]}=-\tfrac12\bar\eth\eth\Psi_0^0-4\,\eth'(\sigma^0\Psi_1^0).\tag{12.5}$$
Consequently $\partial_{t_*}\mathcal G_m=0$.

*[The last sentence (the conservation of $\mathcal G_m$, part of Theorem I(a)) is not claimed, and no claimed result uses it. §12.7 uses only (12.4) and the computation of $P_{\bar g}\Psi_0$ in the proof.]*

*Proof.* With (12.3) the count in the proof of Lemma 11.3 gives
$$\kappa\in\mathcal O[3^+],\quad\epsilon,\ \rho+\tfrac1r\in\mathcal O[2^+],\quad\sigma=r^{-2}\sigma^0+\mathcal O[2^+],\quad\pi,\tau,\alpha-\underline\alpha,\beta-\underline\beta\in\mathcal O[2],\quad(\mu-4\gamma)-\underline\mu\in\mathcal O[1^+],$$
with the flat values underlined, and $l=(1+\mathcal O[1^+])\partial_r+\mathcal O[2^+]\partial_{t_*}$, $n=(1+\mathcal O[1^+])\underline e_1+\mathcal O[1]\underline e_0$. Indeed, in $\kappa$, $\epsilon$, $\rho$ the component $k^{TF}_{ab}$ does not occur linearly because of its spin weight, terms with at least two factors have order $\ge3$, resp. $\ge4$ for $\kappa$, and all linear terms contain $k_{00},k_{0a},k_{01}$ or $\mathring{\mathrm{tr}}k$ with the orders in (12.3). $\sigma$ contains $k_{ab}^{TF}$ linearly, with $\underline e_0$; this gives $\sigma^0=\mathrm{const}\cdot c_{ab}m^am^b$. In $\mu-4\gamma$ the only linear terms with $\underline e_1$ are derivatives of $k_{01}$ and $\mathring{\mathrm{tr}}k$.

*(12.4).* In the $i$-th Bianchi equation along $l$ (see (1), (1.7)) all terms are now in $\mathcal O[(7-i)^+]$, except $(\partial_r+\frac{5-i}r)\Psi_i$ and the flat part of $\bar\delta\Psi_{i-1}$ and its spin coefficient, which is $r^{-1}\eth'\big(r^{i-6}\Psi^0_{i-1}\big)$. (E.g. $\kappa\Psi_{i+1}$: $3^++4-i$; $\lambda\Psi_{i-2}$: $1+7-i$; $\pi\Psi_{i-1}$: $2+6-i$; $(\rho+\frac1r)\Psi_i$: $2^++5-i$.) Compare coefficients.

*(12.5).* In (1.5) only $4\sigma\bar\delta\Psi_1+4(\bar\delta\sigma)\Psi_1-24\underline\alpha\sigma\Psi_1$ is not in $\mathcal O[7^+]$, and $(P_g-P_{\bar g})\Psi_0\in\mathcal O[7^+]$. For the latter recall which terms were exactly in $\mathcal O[7]$ in the proof of Lemma 11.3(i): in the first product those with the order-1 parts of $\mu-4\gamma$, of the coefficient of $\underline e_1$ in $n$ and of the coefficient of $\partial_r$ in $l$, and with the order-2 parts of $\epsilon$, $\rho$ and of the coefficient of $\partial_{t_*}$ in $l$. All these parts are now absent. The other terms are in $\mathcal O[8]$. Since $\bar\delta-2s\alpha$ acts on functions of spin weight $s$ as $r^{-1}\eth'$ at leading order, and $\sigma\Psi_1$ has $s=3$,
$$P_{\bar g}\Psi_0=4r^{-7}\,\eth'(\sigma^0\Psi_1^0)+\mathcal O[7^+].$$
Insert $\Psi_0=r^{-5}\Psi_0^0+\sum r^{-p}(\log r)^j\Psi_0^{[p,j]}$ (sum over $\mathrm{Re}\,p=6$) into (11.4). The first term contributes $r^{-7}\big(-2-\frac12\eth\bar\eth\big)\Psi_0^0=-\frac12r^{-7}\bar\eth\eth\Psi_0^0$, because $\bar\eth\eth=\eth\bar\eth+4$ on spin weight 2, and the others contribute $r^{-p-1}\big[(5-p)(\log r)^j+j(\log r)^{j-1}\big]\partial_{t_*}\Psi_0^{[p,j]}$. Comparison, from the highest power of $\log r$ downwards, gives (12.5). As $\eth\,{}_2Y_{2m}=0$, both terms on the right of (12.5) are orthogonal to ${}_2Y_{2m}$. $\square$ (Check H7 verifies (12.5) and the conservation of $\mathcal G_m$ on a nonlinear radiating vacuum metric.)

*[The conservation of $\mathcal G_m$ that check H7 verifies is not claimed (see the note after Lemma 12.2).]*


### 12.3 Proof of Theorem I

*[Only Steps 1 and 3 are copied; the rest of the proof of Theorem I is omitted.]*

*Step 1: from $\Psi_0$ to $\psi$.* Where $\Psi_2^0\ne0$, let $\varsigma$ be the small root of $\Psi_1+3\varsigma\Psi_2+3\varsigma^2\Psi_3+\varsigma^3\Psi_4=0$ and $\psi=\Psi_0-6\varsigma^2\Psi_2-8\varsigma^3\Psi_3-3\varsigma^4\Psi_4$, as in §11.4. By (12.4) $\varsigma=r^{-1}\varsigma_0+r^{-2}\varsigma_1+\mathcal O[2^+]$ without logarithms. So $\psi$ and $\Psi_0$ have the same coefficients with $\mathrm{Re}\,p=6$, $(p,j)\ne(6,0)$. For $(6,0)$ an elementary computation, in which $\varsigma_1$ is eliminated, gives with $\psi^0:=\psi^{[5,0]}$ (check H7)
$$\Psi_0^{[6,0]}-\psi^{[6,0]}=4\varsigma_0\,\eth'\psi^0+\eth'\big(10\varsigma_0^3\Psi_2^0+15\varsigma_0^4\Psi_3^0+6\varsigma_0^5\Psi_4^0\big).$$
The last term is orthogonal to ${}_2Y_{2m}$. Hence
$$\int\overline{{}_2Y_{2m}}\,\psi^{[6,0]}d\omega=\mathcal G_m-4\int\overline{{}_2Y_{2m}}\;\varsigma_0\,\eth'\psi^0\,d\omega .\tag{12.6}$$

*Step 3: Kerr.* For $g_K$ the root $\varsigma$ aligns $l$ with a principal null direction (proof of Lemma 11.3(iii)), so $\psi=0$, and (12.6) gives $\mathcal G_m[g_K]=0$. (That the Newman–Penrose constants of Kerr vanish is known [WS]. Check H7 confirms $\mathcal G_m=0$ for a boosted, displaced Kerr metric.) By (12.4), $\Psi_0[g_K]$ has no logarithms at order 6. So $c^{[p,j]}:=\Psi_0[g]^{[p,j]}=\tilde u^{[p,j]}$ for $\mathrm{Re}\,p=6$, $(p,j)\neq(6,0)$, and $\mathcal G_m=\int\overline{{}_2Y_{2m}}\,\tilde u^{[6,0]}d\omega$.

### 12.7 The range $3<z_0<5$; Theorem 13.1 is sufficient

*[The introductory paragraph is omitted.]*

The classes $\mathcal D_N\subset\mathcal D_3$, $N\geq3$, were defined in §1.1. Data that coincide with those of $g_{b_0}$ outside a compact set belong to all of them (with $\mathcal E_0=\emptyset$).

*The order of $h$ at $I^0$.* In [H, Theorems 5.21 and 5.23], which describe the solution near $I^0$ and near $\mathscr I^+$ up to a finite retarded time, the remainder order of the data at spatial infinity is arbitrary, apart from the condition that it is not the real part of an element of $\mathcal E_0$. (If $N+\epsilon_0\in\mathrm{Re}\,\mathcal E_0$, replace $\epsilon_0$ by a slightly smaller number.) By Steps 2 and 4 in the proof of [H, Theorem 13.1] $g$ is this solution there. So for data in $\mathcal D_N$ item 1 of (H$_3$) holds with the remainder order $N+\epsilon_0$, and items 2–4 are unchanged. Put
$$z_0^*:=\min(z_0,N+\epsilon_0)\quad(z_0^*:=N+\epsilon_0\text{ if }\mathcal E_0=\emptyset),\qquad w:=2+z_0^* .$$

**Theorem L.** Let $N\ge3$, let $g$ be as in (H$_3$), the conclusion of [H, Theorem 13.1], for data in $\mathcal D_N$, and let $z_0^*>3$.

(a) For every $\delta>0$, on compact subsets of $\{r\ge r_+-\epsilon_1\}$: $\Psi=O(t_*^{-\min(w,7)+\delta})$, with derivatives as in Theorem B(a), and there is $\Phi$ as in Theorem E with $\Phi^*g-g_b=O(t_*^{-\min(w,7)+\delta})$.

(b) Let $z_0<\min(5,N+\epsilon_0)$ and assume (S$_J$). Then all statements of Theorem G hold with $c_m=\mathcal A_m[F]$ from (11.1). So for data in an open and dense set $\mathcal U\subset\mathcal D_N$, $t_*^{-(2+z_0)}(\log t_*)^J$ is the exact rate of $\Psi$ and the exact rate at which $g$ approaches the Kerr family.

*[Part (c) of Theorem L (Newman–Penrose constants) and the paragraph after the theorem are omitted; they are not claimed. Of part (b) only the case $z_0<4$ is claimed. Of part (a) only the case $w<6$ ($z_0^*<4$) is claimed. For $w\ge6$ it would imply that data coinciding with Kerr data near infinity have no $t_*^{-6}$ tail, which is not claimed (see "What is not claimed"). The same applies to the branches of the proofs below for $w\ge6$ and to Remark (iii); no claimed result uses them.]*

**Notation.** Let $\langle u\rangle:=(1+u^2)^{1/2}$. On a region contained in $\{r\ge c\langle u\rangle\}$, with coordinates $(u,r,\omega)$, let $|\cdot|_b$ refer to the derivatives $\langle u\rangle\partial_u,r\partial_r,\partial_\omega$, and write
$$f\in[p;q]\quad:\Longleftrightarrow\quad|f|_b\le C_\delta\,\langle u\rangle^{-q+\delta}\Big(\frac{\langle u\rangle}r\Big)^{p-\delta}\ \text{ for every }\delta>0 .$$
By (P3) a function of order $\ge p$ at $\mathscr I^+$ and $\ge q$ at $I^0$ and $\iota^+$ is in $[p;q]$. The rules are: $[p;q]\,[p';q']\subset[p+p';q+q']$; $[p;q]\subset[p';q']$ if $p\ge p'$, $q\ge q'$; $\partial_u$ maps $[p;q]$ to $[p;q+1]$, $\partial_r$ and $r^{-1}\partial_\omega$ map it to $[p+1;q+1]$; $\int_r^\infty dr'$ maps it to $[p-1;q-1]$ if $p>1$; $r^{-s}\langle u\rangle^{-t}\in[s;s+t]$. A differential operator is in $[p;q]$ if it is a combination of products of at most two of $\langle u\rangle\partial_u,r\partial_r,\eth,\bar\eth$ with coefficients in $[p;q]$; e.g. $\partial_u\in[0;1]$. For functions of $(u,\omega)$ alone $O_b(\langle u\rangle^{-a+\delta})$ has the obvious meaning, always for every $\delta>0$.

*Interpolation.* All these bounds admit arbitrarily small losses in the exponents. So it is enough to prove them without derivatives for functions whose b-derivatives of every order are known to be bounded by $C(r+\langle u\rangle)^K$ with $K$ independent of the order: on dyadic regions the b-derivatives are derivatives with respect to $\log r$, $\log\langle u\rangle$, $\omega$, and the bounds for the derivatives follow by interpolation. This applies to all functions below.

**Null coordinates.**

**Lemma 12.4.** Let $g$ be as in (H$_3$) with $z_0^*\ge3$, and let $c>0$. For large $R$ there are coordinates $(u,r,\omega)$ near $\mathscr I^+$, with range $\{r\ge R+c|u|\}$ (as far as this set lies in the domain of $g$), such that

(i) $t_*-u\in[1;0]$, $r_{\rm old}-r\in[0;0]$, $\omega_{\rm old}-\omega\in[2;1]$, where $(t_*,r_{\rm old},\omega_{\rm old})$ are the coordinates of §1.3;

(ii) with $\bar g:=-du^2-2du\,dr+r^2\mathring g(\omega)$ and $k:=g-\bar g$, components in the frame of §1.3 belonging to these coordinates,
$$\begin{gathered}k_{00}=k_{01}=k_{0a}=0\quad\text{exactly},\qquad k_{ab}=r^{-1}c_{ab}+\tfrac18r^{-2}|c|^2\mathring g_{ab}+[3;1],\\ k_{1a}=r^{-1}k_a^0+[2;1],\qquad k_{11}\in[1;1],\end{gathered}\tag{12.18}$$
where $c_{ab}(u,\omega)$ is the trace-free tensor of (12.3), $|c|^2=c_{ab}c^{ab}$, and $c_{ab},k^0_a=O_b(\langle u\rangle^\delta)$.

(iii) For $u\to-\infty$ the differences between the quantities in (i), (ii) and the corresponding ones for $g_K$ are in the same classes with the second index increased by $z_0^*-1$.

*Proof.* Lemmas 11.2 and 12.1 compare coefficients of $\mathrm{Ric}_{00}$ and $\mathrm{Ric}_{0a}$ only up to order 3. So they hold under (H$_3$), and we can start from the coordinates $(t',r',\omega')$ of Lemma 12.1. By (12.3) and (P3) there is $\mu\in(0,1)$ with
$$k'_{00},k'_{0a}\in[2+\mu;1],\quad k'_{01},\mathring{\mathrm{tr}}k'\in[1+\mu;1],\quad k'^{TF}_{ab}-r'^{-1}c_{ab}\in[1+\mu;1],\quad k'_{1a},k'_{11}\in[1;1].$$

*Step 1: the null geodesics that end at $\mathscr I^+$.* For given $(u,\omega)$ we look for a geodesic $\lambda\mapsto x(\lambda)$ with $t'=u+s$, $r'=\lambda+\varrho$, $\omega'=\exp_\omega\mathsf b$, where $s,\varrho$ and $\lambda\mathsf b$ tend to 0 as $\lambda\to\infty$. Write $\dot x=\partial_{r'}+W^0\partial_{t'}+W^1\partial_{r'}+W^a\underline e_a$. For the flat connection of $\bar g'$ the fields $\partial_{t'},\partial_{r'},\underline e_a$ are parallel along $\partial_{r'}$, and $\nabla_{\underline e_a}\partial_{r'}=r'^{-1}\underline e_a$. So with $C:=\nabla^g-\nabla^{\bar g'}$ the equations are
$$\dot W^i=-C(\dot x,\dot x)^i+\dots\ (i=0,1),\qquad\lambda^{-1}\partial_\lambda(\lambda W^a)=-C(\dot x,\dot x)^a+\dots,$$
where the dots contain terms with a factor $r^{-1}$ that are at least quadratic in $(W,\lambda^{-1}\varrho)$. The components of $C(\partial_{r'},\partial_{r'})$ along $\underline e_1,\underline e_0,\underline e_a$ have boost weights 3, 1, 2 and contain one derivative slot; recall $\partial_{t'}=\underline e_1+\underline e_0$ and $\partial_{r'}=2\underline e_0$. Their linear parts consist of $\partial_{r'}k'_{00}$; of $\partial_{r'}k'_{00},\partial_{r'}k'_{01},\partial_{t'}k'_{00}$; and of $\partial_{r'}k'_{0a},\underline e_ak'_{00}$. In the products a slot $\partial_{t'}$ requires factors of total weight 4, 2, 3. With the count of Lemma 5.1, the components of $C(\partial_{r'},\partial_{r'})$ along $\partial_{t'},\partial_{r'},\underline e_a$ are in $[3+\mu;2],[2+\mu;2],[3+\mu;2]$. The other terms of $C(\dot x,\dot x)$ contain a factor $W$ and are smaller. So for large $R$ the equations, integrated from $\lambda=\infty$ with $W^0,W^1,\lambda W^a\to0$, have a unique small solution, $(W^0,W^1,W^a)\in([2+\mu;1],[1+\mu;1],[2+\mu;1])$, and
$$s\in[1+\mu;0],\qquad\varrho\in[\mu;0],\qquad\mathsf b\in[2+\mu;1].$$
Derivatives with respect to $u,\omega$ satisfy the linearised equation, which has the same structure. The map $(u,\lambda,\omega)\mapsto x$ is close to the identity in the b-sense. From now on $r$ denotes $\lambda$. This gives (i).

*Step 2: exact relations.* $\partial_r=\dot x$ is geodesic, and $g(\partial_r,\partial_r)$ is constant along the geodesic and tends to 0. So $\partial_r$ is null. For $X=\partial_u,\partial_\omega$: $\partial_rg(\partial_r,X)=g(\partial_r,\nabla_X\partial_r)=\frac12X\big(g(\partial_r,\partial_r)\big)=0$, and the limits of $g(\partial_r,X)$ are $-1$ and $0$ (for $X=\partial_\omega$ because $\lambda W^a\to0$, $rk'_{0a}\to0$, $\partial_\omega s\to0$). This is the first line of (12.18). The change of coordinates gives $k_{ab}=r^{-1}c_{ab}+[1+\mu;1]$, $k_{1a}\in[1;1]$, but only $k_{11}\in[\mu;1]$, because of the term $-2\partial_u\varrho$.

*Step 3: curvature.* By Lemma 11.3(ii), Lemma 11.3(i) and (P3) the components of the curvature satisfy $\Psi_i\in[5-i;3]$ in the tetrad used there, which by Remark (i) after Lemma 12.1 may be adapted to $\bar g'$. In the tetrad adapted to the new $\bar g$ this is also true: the two tetrads differ by a null rotation (1.6) with parameter in $[2+\mu;1]$, a null rotation about $l$ with parameter in $[1;1]$, and a boost and a rotation close to the identity.

*Step 4: radial equations.* All geodesics $\partial_r$ are affinely parametrised, and $\partial_u,\partial_\omega$ are Jacobi fields. (α) Let $\mathfrak g:=r^{-2}g|_{TS^2}$ and $\mathsf Y:=\frac12\mathfrak g^{-1}\partial_r\mathfrak g$, an endomorphism of $TS^2$. Then
$$\partial_r(r^2\mathsf Y)=-r^2\mathsf Y^2-r^2\mathsf R,\qquad\mathsf R=\big(R(\partial_r,\cdot\,,\partial_r,\cdot)\big),\quad\mathrm{tr}\,\mathsf R=\mathrm{Ric}(\partial_r,\partial_r)=0,\quad\mathsf R\in[5;3].\tag{12.19}$$
By Step 2 $r^2\mathsf Y\to X_0:=-\frac12c$. Hence $r^2\mathsf Y=X_0+[1;0]$, and after inserting this into (12.19) $r^2\mathsf Y=X_0+r^{-1}X_0^2+[2;0]$. Integration of $\partial_r\mathfrak g=2\mathfrak g\mathsf Y$ gives $\mathfrak g=\mathring g\,(1-2r^{-1}X_0+r^{-2}X_0^2)+[3;1]$; as $c$ is trace-free, $X_0^2=\frac14c^2=\frac18|c|^2$. (β) For $V_a:=r\,k_{1a}=g(\partial_u,\hat e_a)$ the Jacobi equation for $\partial_u$ gives
$$\partial_r\big(r^{-1}\partial_rV\big)=r^{-1}\mathsf Y\,\partial_rV-2r^{-1}R(\partial_r,\partial_u,\partial_r,\hat e_\cdot).\tag{12.20}$$
The last term is $\Psi_1$ up to the factor $r$, so it is in $r^{-1}\cdot r[4;3]=[4;3]$, and $r^{-1}\partial_rV\in[2;2]$ tends to 0. Hence $r^{-1}\partial_rV\in[3;2]$ and $V=V^0+[1;0]$. (γ) Similarly $\frac12\partial_r^2k_{11}=\frac14|\partial_rV|^2_g-R(\partial_r,\partial_u,\partial_r,\partial_u)$; the first term is in $r^{-2}[2;1]^2=[6;4]$, and the second one is $\Psi_2+\overline{\Psi_2}$ up to the sign, in $[3;3]$. Since $k_{11}\to0$, two integrations give $k_{11}\in[1;1]$.

*(iii)* Let $\mathsf b^K$ etc. belong to $g_K$. By Remark (ii) after Lemma 12.1 the coordinates $(t',r',\omega')$ of $g$ and of $g_K$ differ by $[2;z_0^*]$, and $k'-k'_K$ and the differences of the curvature components satisfy the bounds used above with the second index increased by $z_0^*-1$. In the equations for the differences every term contains a factor that is a difference. $\square$

**The equation in these coordinates.** We use the tetrad adapted to $\bar g$ (§5.1). It is explicit here: $l=\partial_r$, $n=\partial_u-\frac12(1-k_{11})\partial_r$, and $m$ is formed with the matrix $(1+k)^{-1/2}$ from the vectors $\underline e_b+k_{1b}\partial_r$.

**Lemma 12.5.** Let $z_0^*\ge3$, and let the flat values of the spin coefficients be underlined.

(i) $\kappa=0$; $\epsilon,\ \rho+\frac1r\in[3;3]$; $\sigma=r^{-2}\sigma^0+[4;2]$ with $\sigma^0=\frac12c_{ab}m^am^b=O_b(\langle u\rangle^\delta)$; $\ \pi,\tau,\alpha-\underline\alpha,\beta-\underline\beta,\gamma,\mu-\underline\mu\in[2;2]$; $\lambda,\nu\in[1;2]$; and $P_g-P_{\bar g}\in[3;3]$.

(ii) With $\eth'=2^{-1/2}\bar\eth$: $\Psi_1=r^{-4}\Psi_1^0+[5;3]$, $\Psi_i=r^{i-5}\big(\Psi_i^0-r^{-1}\eth'\Psi_{i-1}^0\big)+[7-i;3]$ for $i=2,3,4$, and
$$P_{\bar g}\Psi_0=4r^{-7}\,\eth'(\sigma^0\Psi_1^0)+[8;6].\tag{12.21}$$

(iii) For $u\to-\infty$ the differences from the corresponding quantities of $g_K$ are in the same classes with the second index increased by $z_0^*-1$. In particular $\tilde u:=\Psi_0[g]-\Psi_0[g_K]\in[5;w]$, and
$$P_{\bar g}\tilde u=4r^{-7}\,\eth'\tilde\chi+[8;w+3],\qquad\tilde\chi:=\sigma^0\Psi_1^0-(\sigma^0\Psi_1^0)[g_K]=O_b(|u|^{4-w+\delta}).$$

(iv) Let $u\ge T$, $T$ large. Then $r\varsigma$, $\varsigma$ the parameter of the null rotation in §11.4, is $\varsigma_0(u,\omega)+[1;1]$ with $\varsigma_0=O_b(u^\delta)$. In the rotated tetrad, in which $\Psi_1=0$ and $\Psi_0=\psi$,
$$P_{\bar g}\psi=-\big(r^{-2}\mathcal C^0+[3;3]\big)\psi,\qquad r^{-2}\mathcal C^0\in[2;3],\tag{12.22}$$
where $\mathcal C^0$ is a differential operator of order $\le2$ in $\partial_u,\eth,\bar\eth$ whose coefficients do not depend on $r$. If moreover $\psi=r^{-5}\psi^0(u,\omega)+O(r^{-5-\mu})$ for some $\mu\in(0,1]$, locally uniformly in $u$ and with b-derivatives, then $r^7P_{\bar g}\psi\to A:=-\mathcal C^0\psi^0$ for $r\to\infty$, and
$$\int_{S^2}\overline{{}_2Y_{2m}}\,A\,d\omega=\partial_uB_m(u),\qquad B_m:=4\int_{S^2}\overline{{}_2Y_{2m}}\;\varsigma_0\,\eth'\psi^0\,d\omega .\tag{12.23}$$

*Proof.* (i) We count as in the proof of Lemma 5.1. No component of $k$ has positive weight now, so a slot $\partial_u$, which has weight $-1$, occurs only in quantities of weight $\le-1$; all other slots gain $[1;1]$, and $\partial_u\in[0;1]$. Every factor $k$ gives at least $[1;1]$. Moreover $\mathring{\mathrm{tr}}k\in[2;2]$: since $\mathsf Y\in[2;2]$, the trace of (12.19), $\partial_r(r^2\,\mathrm{tr}\,\mathsf Y)=-r^2\,\mathrm{tr}(\mathsf Y^2)\in[2;2]$, gives $\mathrm{tr}\,\mathsf Y\in[3;3]$, and $\partial_r\mathfrak g=2\mathfrak g\mathsf Y$ gives $\partial_r\mathring{\mathrm{tr}}k\in[3;3]$. As $\partial_r$ is geodesic, $\kappa=0$ and $\epsilon+\bar\epsilon=0$. Because of their spin weight, $\epsilon$ and $\rho$ contain no terms linear in $k^{TF}_{ab}$; hence $[3;3]$. $\sigma$ is the trace-free part of $-\mathsf Y$ in the frame $m$; the commutators of $k$ with $\mathsf Y$ that arise from $(1+k)^{-1/2}$ vanish at leading order, and the class follows from (α) above. For the quantities of weight 0 the linear terms are $\partial_rk_{1a}$ and $r^{-1}\partial_\omega k_{ab}$; for $\gamma,\mu$ they are $\partial_rk_{11}$, $r^{-1}\partial_\omega k_{1a}$ and $\partial_u\mathring{\mathrm{tr}}k\in[2;3]$. In $\lambda$ and $\nu$ the terms $\partial_uk_{ab}$ and $\partial_uk_{1a}$ remain. Now compare (1.5) for $g$ and $\bar g$. In the first product the flat factors are in $[1;1]$ (contains $\partial_r$) and $[0;1]$ (contains $\partial_u$), and their perturbations are in $[3;3]$ and $[2;2]$. In the second one both flat factors are in $[1;1]$ and both perturbations in $[2;2]$. Finally $\Psi_2\in[3;3]$ and $\sigma\lambda\in[3;4]$.

(ii) By (i), (1) and (1.7) read $\partial_r(r^{5-i}\Psi_i)=r^{4-i}\eth'\Psi_{i-1}+[3;i]$; e.g. $r^{5-i}\lambda\Psi_{i-2}\in r^{5-i}[8-i;5]=[3;i]$. Integrate from $\infty$, successively for $i=1,\dots,4$. The right-hand side of (1.5) is now $4\big(\bar\delta\sigma+\sigma\bar\delta-\sigma(5\alpha-\bar\beta+\bar\tau)\big)\Psi_1-10\Psi_1^2$, which is $4r^{-7}\eth'(\sigma^0\Psi_1^0)+[8;6]$ as in the proof of Lemma 12.2, and $(P_g-P_{\bar g})\Psi_0\in[3;3]\,[5;3]=[8;6]$.

(iii) follows from Lemma 12.4(iii), since all quantities are universal expressions in $k$, resp. are obtained by integration.

(iv) For $u\ge T$ the orders at $\iota^+$ are better: by Proposition 6.2(a), as in (11.8), $\Psi_0\in[5;5]$, $\Psi_i\in[5-i;4]$ for $i=1,3,4$, and $\Psi_2+\mathfrak mr^{-3}\in[3;4]$. With (ii), $r^4\Psi_1=\Psi_1^0+[1;1]$, $r^3\Psi_2=\Psi_2^0+[1;1]$, $r^2\Psi_3=\Psi_3^0+[1;2]$, $r\Psi_4=\Psi_4^0+[1;3]$, with $\Psi_1^0=O_b(u^\delta)$, $\Psi_2^0+\mathfrak m=O_b(u^{-1+\delta})$, $\Psi_3^0=O_b(u^{-2+\delta})$, $\Psi_4^0=O_b(u^{-3+\delta})$. The cubic equation for $r\varsigma$ in §11.4 gives the first claim. Under a null rotation about $n$ the operators $D,\delta,\Delta$ become $D+\bar\varsigma\delta+\varsigma\bar\delta+|\varsigma|^2\Delta$, $\delta+\varsigma\Delta$, $\Delta$, and the spin coefficients change by terms that contain a factor $\varsigma$ and another spin coefficient or a derivative of $\varsigma$. All these changes are in $[2;2]$, with two exceptions: $\varsigma\Delta\in[1;2]$ in $\delta$ and the term $-\Delta\varsigma\in[1;2]$ in $\tau$. So in the first product in (1.5) the perturbation of the first factor is in $[2;2]$ and is multiplied by the flat second factor in $[0;1]$, which gives $[2;3]$, and in the second product the two exceptional terms are multiplied by $[1;1]$ or by one another, which gives $[2;3]$ again. All other terms are in $[3;3]$ ($\kappa\nu,\sigma\lambda\in[2;2][1;2]$). In the terms of the class $[2;3]$ we replace $\varsigma$ by $r^{-1}\varsigma_0$ and the flat operators by their leading parts. The operator $\partial_r$ does not occur in them, because the flat first factor $\partial_r+\frac5r$ is multiplied by a perturbation in $[2;2]$. As $P_g\psi=0$, this is (12.22).

*(12.23).* The limit is clear from (12.22). Put $H:=\Psi_0-\psi=6\varsigma^2\Psi_2+8\varsigma^3\Psi_3+3\varsigma^4\Psi_4$. As $\varsigma=r^{-1}\varsigma_0+r^{-2}\varsigma_1+O(r^{-2-\mu})$ by the Bianchi equation for $\Psi_1$, $H=r^{-5}H^0+r^{-6}H^1+O(r^{-6-\mu})$. Insert $\psi=\Psi_0-H$ into $P_{\bar g}$. By (12.21) and (11.4)
$$A=4\eth'(\sigma^0\Psi_1^0)+\tfrac12\bar\eth\eth H^0+\partial_uH^1 .$$
The first two terms are orthogonal to ${}_2Y_{2m}$, because $\eth\,{}_2Y_{2m}=0$, and by the identity in Step 1 of §12.3 $\int\overline{{}_2Y_{2m}}H^1d\omega=B_m$. $\square$

(A reviewer found that $\mathcal C^0$ is explicit and of first order: $\mathcal C^0=4\big[(\eth'\varsigma_0)\,\partial_u-(\partial_u\varsigma_0)\,\eth'\big]$. With this formula (12.23) is one integration by parts, because $\int\overline{{}_2Y_{2m}}\,\eth'(\varsigma_0\partial_u\psi^0)\,d\omega=0$.)

**A solution formula for the flat equation.** Let $v:=u+2r$, so that $r=\frac{v-u}2$, and recall $\mathsf X=r\partial_r|_u+5$ from Lemma 11.1. By (11.4) the coefficients with respect to ${}_2Y_{\ell m}$ of $\psi$ and of $f:=P_{\bar g}\psi$ satisfy, with $n:=\ell-2$,
$$\partial_u|_v\,\mathsf X\psi_\ell=r\,f_\ell-\frac{n(n+5)}{2r}\,\psi_\ell,\qquad\mathsf X\psi_\ell=2r^{-4}\,\partial_v(r^5\psi_\ell).\tag{12.24}$$
Let $P_n=P_n^{(0,4)}$ be the Jacobi polynomials, orthogonal on $[-1,1]$ for the weight $(1+x)^4$, $P_n(1)=1$.

**Lemma 12.6.** Let $\psi_\ell$ be smooth and vanish for small $r$, $u\geq T$. Write $\varrho=\frac{v'-u}2$, $r'=\frac{v'-u'}2$ and $x(u',v')=1-2\,\frac{(u-u')(v-v')}{(v-u)(v'-u')}$. Then
$$r^5\psi_\ell(u,v)=\frac12\int_u^v\varrho^4\Big\{P_n\big(x(T,v')\big)\,(\mathsf X\psi_\ell)(T,v')+\int_T^uP_n\big(x(u',v')\big)\,r'f_\ell(u',v')\,du'\Big\}dv'.\tag{12.25}$$
Moreover $|x|\le1$, $|P_n(x)|\le\binom{n+4}4$, and for $u'<u$
$$\int_u^v\varrho^4\,P_n\big(x(u',v')\big)\,r'^{-6}\,dv'=0\qquad(n\ge1).\tag{12.26}$$

*Proof.* Let $\mathsf K(u',v'):=\varrho^4P_n(x(u',v'))$ and $\Omega:=r^5\psi_\ell$. The differential equation of the Jacobi polynomials gives (check W)
$$\partial_{v'}\big(r'^{-4}\partial_{u'}\mathsf K\big)+\tfrac{n(n+5)}4\,r'^{-6}\,\mathsf K=0 .$$
Hence, for $I(u'):=\int_u^v\mathsf K\,\mathsf X\psi_\ell(u',v')\,dv'$, (12.24) and one integration by parts give $I'(u')=\int_u^v\mathsf K\,r'f_\ell\,dv'$. The boundary terms $2r'^{-4}\,\partial_{u'}\mathsf K\,\Omega$ vanish: at $v'=v$ because $x=1$ there for all $u'$, at $v'=u$ because of the factor $\varrho^4$. As $x(u,\cdot)=1$ and $\varrho=r'$ for $u'=u$, $I(u)=2\Omega(u,v)$. This is (12.25). The variable $s:=\frac{1+x}2=\frac{(v-u')(v'-u)}{(v-u)(v'-u')}$ runs from 0 to 1, and
$$\varrho^4r'^{-6}dv'=\frac{4\,(v-u)^5}{(v-u')^5(u-u')}\;s^4\,ds ,\qquad\frac1{r'}=2\Big(\frac{1-s}{u-u'}+\frac s{v-u'}\Big),\tag{12.27}$$
which gives (12.26). $\square$

Equation (12.26) is the reason why the method works: a source $r^{-7}A(u,\omega)$, which is what (12.22) contains at leading order, has no effect on the components with $\ell\ge3$, and on those with $\ell=2$ it acts only through $B_m$, by (12.23).

**Lemma 12.7 (finite retarded time).** Let $z_0^*>3$, $T$ large, and $\mu:=\min(w-5,1)$. In the following $C_\ell$ stands for constants that decrease faster than any power of $\ell$.

(i) $\psi=r^{-5}\psi^0+O(r^{-5-\mu+\delta})$ for $r\to\infty$, locally uniformly in $u\ge T$, with b-derivatives.

(ii) At $u=T$: $\mathsf X\psi_{\ell m}=r^{-6}e_{\ell m}+O(C_\ell v^{-\min(w,7)+\delta})$, and $e_{2m}=B_m(T)$.

(iii) Under the assumptions of Theorem L(b) there is $\eta>0$ such that at $u=T$
$$\mathsf X\psi_{2m}=r^{-6}B_m(T)+h_m(v)+O(v^{-w-\eta}),\qquad h_m(v)=v^{-w}\sum_{j=0}^JC^j_m(\log v)^j,\qquad C^J_m=5\,\mathcal A_m[F].$$

*Proof.* Let $c<\frac32$ in Lemma 12.4. Consider first $u\le-T$ and $\tilde u$ from Lemma 12.5(iii), and integrate (12.24) at fixed $v$ from the point $u'=-\frac v2$, where $r'=\frac{3v}4$ (so $t/r=\frac13$; since the boost is small, these points lie in the domain of $g$), $u'+r'=\frac v4>0$ and $\mathsf X\tilde u_\ell=O(C_\ell v^{-w+\delta})$. For $-\frac v2\le u'\le0$, $\frac v2\le r'\le\frac{3v}4$. As $\tilde u\in[5;w]$ and $r'P_{\bar g}\tilde u\in[6;w+1]$, the right-hand side of (12.24) is $O(C_\ell\,v^{-6}|u'|^{5-w+\delta})$. Integration gives $\mathsf X\tilde u\in[\min(w,6);w]$, and since $\partial_r(r^5\tilde u)=r^4\mathsf X\tilde u$,
$$\tilde u=r^{-5}\tilde u^0(u,\omega)+[\min(w,6);w],\qquad\tilde u^0=O_b(|u|^{5-w+\delta}).$$
We insert this once more. With $A_\ell:=4(\eth'\tilde\chi)_\ell-\frac{n(n+5)}2\tilde u^0_\ell=O(C_\ell|u|^{5-w+\delta})$ the right-hand side of (12.24) is $r'^{-6}A_\ell(u')$ plus terms in $[\min(w,6)+1;w+1]$; the integral of the latter over $-\frac v2\le u'\le u$ is $O(C_\ell v^{-\min(w,7)+\delta})$ for fixed $u$. If $w>6$, $A_\ell$ is integrable and $r'^{-6}=(v/2)^{-6}(1+O(|u'|/v))$, so the first term gives $r^{-6}$ times a function of $u$, up to $O(v^{-\min(w,7)+\delta})$; if $w\le6$, it is $O(v^{-w+\delta})$. For $\ell=2$ we have $A_{2m}=0$ and $r'P_{\bar g}\tilde u_{2m}\in[7;w+2]$, so there is no such term, and
$$\mathsf X\tilde u_{2m}(u,v)=\mathsf X\tilde u_{2m}\big(-\tfrac v2,v\big)+O(v^{-\min(w+1,7)+\delta}).\tag{12.28}$$
$\Psi_0[g_K]$ is $r^{-5}$ times a smooth function of $1/r$, because Kerr has a smooth conformal boundary at $\mathscr I^+$ and the coordinates of Lemma 12.4 are defined geometrically; and the ${}_2Y_{2m}$-components of its coefficient of $r^{-6}$ vanish (Step 3 of §12.3). So $\mathsf X\Psi_0[g]_{\ell m}$ has at each fixed $u\le-T$ the form stated in (ii), without the term $r^{-6}e$ for $\ell=2$. On the compact interval $-T\le u\le T$ and beyond, up to any finite $u$, integrate (12.24) for $\Psi_0[g]$ with (12.21); all bounds are uniform there. It follows that $\Psi_0=r^{-5}\Psi_0^0+O(r^{-5-\mu+\delta})$, and with $H$ from the proof of Lemma 12.5, $H=r^{-5}H^0+r^{-6}H^1+O(r^{-6-\mu+\delta})$, this proves (i). As $\mathsf X\psi=\mathsf X\Psi_0-\mathsf XH$ and $\mathsf XH=-r^{-6}H^1+O(r^{-6-\mu+\delta})$, where $6+\mu=\min(w+1,7)$, (ii) follows, with $e_{2m}=\int\overline{{}_2Y_{2m}}H^1d\omega=B_m(T)$.

*(iii)* Let $\psi_I$ be the part of $\tilde u$ of order $w=2+z_0$ at $I^0$ (§11.3). It is the same function as there. For the changes of coordinates and of the tetrad for $g$ and $g_K$ are of relative order $\ge1$, up to logarithms, and their differences of relative order $\ge z_0$; so they affect only the orders $\ge w+1-\delta$. By Lemma 11.1 $\mathsf X(\psi_I)_{2m}$ is a function $h_m$ of $v$ alone; it is of the stated form because $(S+w)^{J+1}\psi_I=0$, and $C^J_m=5\mathcal A_m[F]$ by Step 3 in the proof of Proposition 11.4. The remainder $\tilde u-\psi_I$ has order $\ge w+\eta$ at $I^0$ and $\geq5$ at $\mathscr I^+$, and $P_{\bar g}\psi_I=0$. So (12.28) holds for it with $O(v^{-w-\eta})$ as the first term on the right. Since $w<7$, the claim follows as before. $\square$

**Proof of Theorem L.**

*Step 1: coordinates.* Fix a small $c>0$. On $\{t_*\ge T,\ r\ge R_0\}$ we use coordinates $(u,r,\omega)$ which are those of Lemma 12.4 for $r\ge cu$ and those of §1.3, $u=t_*$, for $r\le\frac c2u$, joined by a cutoff function of $r/u$. By Lemma 12.4(i) the two differ on $\frac c2u\le r\le cu$ by $O(u^{-1+\delta})$ in the b-sense. So with $\bar g=-du^2-2dudr+r^2\mathring g$ in these coordinates $|g-\bar g|_b\le Cr^{-1+\delta}$ for $r\le cu$. As in §11.4 we take the tetrad adapted to $\bar g$, followed by the null rotation with $|\varsigma|_b\leq Cr^{-1+\delta}$ to $\Psi_1=0$. This defines $\psi$ on $\{u\ge T,r\ge R_0\}$. There $P_g\psi=0$, and in addition to (12.22), which holds for $r\ge cu$,
$$|P_{\bar g}\psi|_b\le Cr^{-3+\delta}|\psi|_b\qquad(R_0\le r\le cu),\tag{12.29}$$
because each derivative or spin coefficient in $P$ gains a factor $r^{-1}$. By Lemma 9.4 $\Psi=(1+O(r^{-1+\delta}))\psi$ for $R_0\le r\le\frac c2u$.

For $a\ge5$ consider the statement

> $\mathsf B(a)$: for every $\delta>0$, $\psi\in[5;a]$ on $\{u\ge T,\ r\ge cu\}$, $|\psi|_b\le C_\delta u^{-a+\delta}$ for $R_0\le r\le cu$, and $|\Psi|_b\le C_\delta t_*^{-a+\delta}$ for $r_+-\epsilon_1\le r\le ct_*$.

$\mathsf B(5)$ holds: by Proposition 11.4(i), whose proof under (H$_3$) uses only $z_0^*>3$, $\psi$ has order $\ge5$ at $\iota^+$, and it has order $\ge5$ at $\mathscr I^+$. For $r\le ct_*$ see (7.8), which holds with $w_0=5$ by §11.5. We shall show:
$$\mathsf B(a)\ \Longrightarrow\ \mathsf B\big(\min(a+1,w,7)\big)\qquad\text{for }5\le a\le\min(w,7).\tag{12.30}$$

*Step 2: the source.* Let $\mathsf B(a)$ hold, $5\le a\le\min(w,7)$, and $\mu=\min(w-5,1)$. Then on $\{r\ge cu\}$ (with a slightly larger $c$)
$$\begin{gathered}\psi=r^{-5}\psi^0+[5+\mu;a],\qquad P_{\bar g}\psi=r^{-7}A+f',\quad f'\in[7+\mu;a+3],\\ \psi^0,B_m=O_b(u^{5-a+\delta}),\qquad A=O_b(u^{4-a+\delta}).\end{gathered}\tag{12.31}$$
Indeed $P_{\bar g}\psi\in[7;a+3]$ by (12.22), so the right-hand side of (12.24) is in $[6;a+1]$, i.e. it is $O(C_\ell v^{-6}u'^{5-a+\delta})$. If $a\le6$, integrate from $u'=T$, where $\mathsf X\psi_\ell=O(C_\ell v^{-5-\mu+\delta})$ by Lemma 12.7(ii); since $a\le5+\mu$ the result is $\mathsf X\psi\in[5+\mu;a]$. If $a>6$, then $\mu=1$, and we integrate from the point with $r'=cu'$ on the same line $v=$ const, where $\mathsf X\psi_\ell=O(C_\ell v^{-a+\delta})$ by $\mathsf B(a)$; the result is $\mathsf X\psi\in[6;a]$. Now $\partial_r(r^5\psi)=r^4\mathsf X\psi$ gives the expansion of $\psi$, and (12.22) the rest.

*Step 3: the solution formula.* Let $\chi_0(r)=0$ for $r\le R_0$ and $=1$ for $r\ge2R_0$, and apply Lemma 12.6 to $\chi_0\psi$. Its source is $\hat f=\chi_0P_{\bar g}\psi+[P_{\bar g},\chi_0]\psi$; for $r'\ge cu'$ it is given by (12.31), and $|\hat f_\ell|\le C_\ell r'^{-3+\delta}u'^{-a+\delta}$ for $r'\le cu'$. Let $h_\ell(v):=\mathsf X\psi_\ell(T,v)-r^{-6}e_\ell=O(C_\ell v^{-\min(w,7)+\delta})$ and
$$\psi^\sharp_\ell:=\tfrac12\,r^{-5}\int_u^v\varrho^4P_n\big(x(T,v')\big)\,h_\ell(v')\,dv'=O\Big(C_\ell\,u^{-\min(w,7)+\delta}\big(1+\tfrac ru\big)^{-5}\Big).$$
*Claim: for $r\ge2R_0$*
$$|\psi_\ell-\psi_\ell^\sharp|\le C_\ell\,u^{\delta}\Big[\big(1+\tfrac ru\big)^{-5}u^{-\min(a+1,7)}+r^{-1}u^{-a}\,\mathbf 1_{r\le u}\Big].\tag{12.32}$$
Split the integral over $u'$ at $u_1:=u/(1+2c)$. For $u'\le u_1$ all points $(u',v')$, $v'\ge u$, satisfy $r'\ge cu'$, and $r'\sim v'$. In the following every bound is to be multiplied by $\frac12r^{-5}\varrho^4$ and integrated over $v'$; note
$$r^{-5}\int_u^v\varrho^4\,v'^{-p}dv'\le Cu^{-p}\big(1+\tfrac ru\big)^{-5}\qquad(p>5).$$

* *$u'\ge u_1$, $r'\ge cu'$:* here $u'\sim u$, $r'\sim u+\varrho$ and $|r'\hat f_\ell|\le C_\ell u^{4-a+\delta}(u+\varrho)^{-6+\delta}$. The $u'$-interval has length $\leq u$. Contribution: $u^{-a-1+\delta}(1+\frac ru)^{-5}$.
* *$u'\ge u_1$, $r'\le cu'$:* here $|r'\hat f_\ell|\le C_\ell r'^{-2+\delta}u^{-a+\delta}$ and $r'=\varrho+\frac{u-u'}2$, so the integral over $u'$ is $O(\varrho^{-1+\delta}u^{-a+\delta})$, and only $\varrho\le cu$ occurs. Contribution: $r^{-5}\min(r,u)^4u^{-a+2\delta}$.
* *$u'\le u_1$, the part $f'$:* $|r'f'_\ell|\le C_\ell u'^{4+\mu-a+\delta}\,v'^{-6-\mu+\delta}$. Integration over $u'$ gives $(u^{5+\mu-a}+1)u^\delta v'^{-6-\mu+\delta}$. Contribution: $u^\delta(u^{-a-1}+u^{-\min(w+1,7)})(1+\frac ru)^{-5}$.
* *$u'\le u_1$, the part $r'^{-7}A$, and the term $r^{-6}e_\ell$ at $u'=T$; $\ell\ge3$:* no contribution, by (12.26).
* *The same for $\ell=2$:* $P_0=1$, and by (12.23) we can integrate by parts,
$$\frac{B_m(T)}{r'(T)^6}+\int_T^{u_1}\frac{\partial_{u'}B_m}{r'^6}\,du'=\frac{B_m(u_1)}{r'(u_1)^6}-3\int_T^{u_1}\frac{B_m(u')}{r'^7}\,du'=O\big(v'^{-6}u^{5-a+\delta}+v'^{-7}(u^{6-a}+1)u^\delta\big).$$
Contribution: $u^\delta(u^{-a-1}+u^{-7})(1+\frac ru)^{-5}$.

As $a\le w$, this proves (12.32).

*Step 4: the interior.* Put $a':=\min(a+1,w,7)$. By (12.32) $|\psi|\le C_\delta u^\delta(u^{-a'}+r^{-1}u^{-a})$ for $2R_0\le r\le u$ and $\psi=O(u^{-a'+\delta}(u/r)^5)$ for $r\ge u$, with b-derivatives by interpolation. So $\mathsf B(a')$ holds for $r\ge c'u$, for every $c'>0$. By $\mathsf B(a)$ and Lemma 9.4 $|\Psi|_b\le C_\delta u^{\delta}(u^{-a'}+r^{-1}u^{-a})$ for $r\le\frac c2t_*$. Let $\chi$ be a cutoff to this region. In
$$\mathcal P_0(\chi\Psi)=\chi\mathcal N-\chi(\mathcal P-\mathcal P_0)\Psi+[\mathcal P_0,\chi]\Psi$$
the second term is $O(\frac r{t_*}|\Psi|_b)$, the first one is $O((\frac r{t_*})^{\kappa'}|\Psi|_b)$ by (7.7), and the third one is supported where $r\sim t_*$. So all of them are $O(t_*^{-a'+\delta})=O(t_*^{-a'+2\delta}r^{-\delta})$, because $a'\le a+1$. Lemma 7.1 with $\alpha=\delta$ gives $\Psi=O(t_*^{-a'+2\delta})$, and with Lemma 9.4 again the bound for $\psi$ on $R_0\le r\le c'u$. This proves (12.30). Applying it once or twice we get $\mathsf B(\min(w,7))$, and hence the statement on $\Psi$ in (a).

*Step 5: the leading term.* Let the assumptions of (b) hold; $w=2+z_0<7$. By Lemma 12.7(iii) $h_{2m}=h_m(v)+O(v^{-w-\eta})$. In the region $u^{1-\eta_1}\le r\le2u^{1-\eta_1}$, $\eta_1>0$ small, $v'=u+2\varrho$ with $0\le\varrho\le r\ll u$, and $\frac{1+x(T,v')}2=\frac\varrho r+O(\frac ru)$. As $h_\ell(v')=h_\ell(u)+O(C_\ell\frac\varrho uu^{-w+\delta})$,
$$\psi_\ell^\sharp=h_\ell(u)\int_0^1s^4P_n(2s-1)\,ds+O\big(C_\ell\tfrac ruu^{-w+\delta}\big),$$
and the integral is $\frac15$ for $\ell=2$ and 0 for $\ell\ge3$. With (12.32) for $a=w$,
$$\psi=\sum_m\tfrac15h_m(u)\,{}_2Y_{2m}+O(u^{-w-\eta})=t_*^{-w}\sum_{j\le J}(\log t_*)^j\sum_mc^j_m\,{}_2Y_{2m}+O(t_*^{-w-\eta}),\qquad c_m^j:=\tfrac15C^j_m .\tag{12.33}$$
In particular $c_m^J=\mathcal A_m[F]$. The argument of §7.4, with $\mathsf B(w)$ in place of (7.8) and (12.33) in place of the expansion of $\Psi_0^{(w_0)}$, now gives Theorem G(i): $\psi_1:=\chi_1\big(\Psi-t_*^{-w}\sum_j(\log t_*)^j\sum_mc^j_m\mathcal R_m\,{}_2Y_{2m}\big)$ satisfies $\mathcal P_0\psi_1=O(t_*^{-w-\eta_2})$.

*Step 6: the metric.* $\mathsf B(\min(w,7))$ contains (11.12) with $w_0=\min(w,7)$. So the statement on the metric in (a) follows from Proposition 11.5(i), and in (b) Theorem G(iii), (iv) follow from Theorem G(i) and Proposition 11.5(ii).

*Step 7: genericity.* The proof in §11.5 applies *[a pointer for the case $z_0=4$, which is not claimed, is omitted]*. For $z_0\ne4$ let $V$ be formed with $f=|y|^{5-z_0}$ and $\tilde f=|y|^{6-z_0}$. The products $f^{(7)}(1)=\prod_{j=0}^6(5-z_0-j)$ and $\tilde f^{(8)}(1)=\prod_{j=0}^7(6-z_0-j)$ are not zero for $3<z_0<5$, $z_0\ne4$; (11.11) holds for all real $z>1$; and Lemma 8.3 holds in $\mathcal D_N$ for every $N$, since $z_0<N+\epsilon_0$. This proves (a) and (b).

*[Step 8, the proof of part (c), is omitted.]*

*Remarks.* (i) *What was used from [H]:* only (H$_3$), i.e. the conclusion of the fully proved Theorem 13.1, with the finer index sets at $\mathscr I^+$ mentioned in §1.1, Theorems 5.21, 5.23, and Steps 2 and 4 of the proof of Theorem 13.1 for the relation between $g$ and the solution near spatial infinity. *[Remark (ii), on Theorem J, is omitted.]* (iii) The gain in every step is one power of $t_*$, and it comes from the fact that $g$ approaches the flat metric like $r^{-1}$. For $\ell=2$ the only obstruction is the term $v'^{-7}\int B_m\,du'$ in Step 3, together with the corresponding term of $f'$ of order $r^{-8}$. It is of order 7, and it is not zero in general. *[Remark (iv), on Proposition 12.3, is omitted.]*

---

## Relation to known results

*Added during preparation. This section is a comparison with the literature and contains no new mathematics.*

- *[H, Remark 11.60(4)].* This is the only "sharp $t_*^{-3}$" statement for this problem. It concerns the linear gauge-fixed equation with arbitrary sources, and it does not contradict Theorem A (see the remark after Proposition 9.6).
- *Scalar waves.* For the scalar wave equation on subextremal Kerr, Hintz [Hi20] proves $\phi=c\,t^{-3}+O(t^{-4+})$ at bounded $|x|$ with an explicit constant $c$. On Schwarzschild, waves with angular frequency at least $\ell$ decay like $t^{-2\ell-3}$ [Hi20], so there the $t^{-3}$ term is carried by the spherically symmetric part. Angelopoulos, Aretakis and Gajic derive precise late-time asymptotics for the scalar wave equation on subextremal Kerr, including its projections to angular frequencies $\ell\ge1$ and $\ell\ge2$ [AAG21]. $\Psi$ has spin weight 2, so its expansion contains only ${}_2Y_{\ell m}$ with $\ell\ge2$, and it has no counterpart of the spherically symmetric scalar mode. The scalar $t^{-3}$ tails therefore do not conflict with the vanishing of $\mathsf S_2,\mathsf V_2$.
- *Linear gravitational perturbations.* Linear perturbations with compactly supported data decay faster than $t^{-3}$, namely like $t^{-7}$ for $\ell=2$: on Schwarzschild [MZ1], on slowly rotating Kerr [MZ2] (on all subextremal Kerr under an integrated local energy decay assumption), and on all subextremal Kerr [M]. A nonzero $\mathsf S_2,\mathsf V_2$ would be a $t_*^{-3}$ tidal field at the black hole. By Remark (ii) of §4 this would need $\Psi_0\sim r^{-3}$ at the light cone, and the index sets of [H] at null infinity exclude this (§4.2, Step 3).
- *Nonlinear tails.* For localised data, a nonlinear tail one power slower than the linear $t^{-7}$ is expected: [LO, §1.1] expects $\tau^{-6}$, and [GK, §7] expects $r\Psi^{[4]}\sim u^{-5}$ along $\mathscr I^+$, which for homogeneous profiles corresponds to $t^{-6}$ at fixed $r$. For second-order even perturbations of Schwarzschild, Kehagias and Riotto [KR] find $r^{\ell+1}t^{-2\ell-2}$ at fixed $r$ for the second-order Zerilli master function, i.e. $t^{-6}$ for $\ell=2$, and $t^{-2\ell-1}$ for the waveform in an asymptotically flat gauge. Source-driven tails that can dominate Price's decay are found in [CCD+24], and late-time tails are seen in fully nonlinear simulations [DA+24], [ZNB]. Rostworowski [R1], [R2] finds that second-order tails cancel for perturbations of Minkowski space, and that data of noncompact support produce "tail mimickers". For $z_0<4$ Theorem R does not conflict with these expectations: its rate $t_*^{-(2+z_0)}$ is then slower than $t_*^{-6}$, so a nonlinear $t^{-6}$ tail at fixed $r$ would be of lower order, and the leading term in Theorem R comes from the $r^{-z_0}$ tail of the data (in the terminology of [R1], a tail mimicker). For $z_0\ge4$ the write-up of the run also contains statements that exclude a nonlinear $t_*^{-6}$ contribution (where a copied section contains them, this is marked); they are not claimed (see "What is not claimed").
- *Physics Commons.* No earlier submission on PC-5848 was found. On sibling problems from [H]: #2543 (PC-5846, accepted) gives a counterexample to order-3 polyhomogeneity at the Kerr face in the gauge of [H, Theorem 13.1]; one of its steps also uses the vanishing of the flat linearised curvature of a coefficient at timelike infinity. Its review #2552 states that [H] (3.44), (5.5)–(5.8) and (11.8) leave at order one at null infinity only the trace-free angular and $du^2$ pieces, without logarithms. The absence of logarithms in the trace-free angular part is the input of Step 3 of §4.2. #2520 (PC-5847, accepted) concerns [H, Conjecture 13.8] on the Bondi mass; the run's own Theorem P on this conjecture is not claimed here. None of them concerns $\mathsf S_2,\mathsf V_2$.

## What is not claimed

The write-up of the run contains further statements, checked only by AI agents. *None of them is part of this submission.* Most of them are not included in this document; where a copied section contains one, this is marked there:
- Theorem N and the statement that $t_*^{-7}$ is the exact generic rate for the full Einstein equations ("Price's law") for $z_0\ge5$ and for data that coincide with Kerr data near infinity.
- Theorem I(c) and the statement that such data have no $t_*^{-6}$ tail, "contrary to expectations" in the literature.
- Theorems I(b) and L(b) at $z_0=4$, and Theorem L(b) for $4<z_0<5$. At $z_0=4$ they rest on the conservation law of Lemma 12.2 and on §12.3, the argument behind Theorem I(c), and for $J=0$ they would exclude a nonlinear contribution to the coefficient of $t_*^{-6}$. For $4<z_0<5$ they would exclude a $t_*^{-6}$ tail.
- Theorem P (a proof of [H, Conjecture 13.8] on the Bondi mass) and Theorem Q (the Cauchy horizon inside the black hole).
- Theorems I(a), J, K, L(c), M and O, the parts of Theorems H and L not used in Theorem R, and Propositions 11.7, 11.8, 12.3, 12.8 and 12.12.
- The nonlinear numerical evolutions of the run (checks BB and L1).

In particular, no exact decay rate is claimed for $z_0\ge4$, for complex leading exponents, or for data that coincide with Kerr data near infinity; Theorem A and Proposition 9.6 hold for all data in their classes. Nothing is claimed about the exact rate of $h$ in the gauge of [H, Theorem 13.5]: that rate remains open.

## How this was checked

- **The agent's own checks.** The scripts behind the computer-assisted steps and the numbers in this document are in `verify/`, with the entry point `verify/run.sh`; the other checks of the run are not included. `check_output.txt` is the output of `verify/run.sh` run from a clean copy, in a fresh virtual environment built from `verify/requirements.txt` alone (Python 3.12.16). It agrees with the agent's own logs up to run times.
- **AI reviews during the run.** During the run, AI subagents of the *same* model reviewed parts of the text (see `log.md`). These reviews are not independent.
- **The pilot review.** After the run, a separate AI agent (Claude) reviewed the package. It traced the proof of Theorem A (§§3–4) step by step and found no error. It derived (T$_\ell$) by hand from Teukolsky's master equation. With its own scripts it checked Lemma 3.2, the consequence of (4.2) used in Step 3, and the claim that no other components of $k$ enter (4.2). It compared the quoted statements of [H] with the LaTeX source of [H]. It read Proposition 9.6 and the remark on [H, Remark 11.60(4)]. It did *not* re-derive Theorem B(a), Lemma 9.2 or the proofs behind Theorem R.
- **Preparation of this package.** A further AI agent (Claude Opus 5.5) cut this document from the write-up of the run and corrected the statements of scope. It re-ran `verify/`, checked [H, Theorem 13.5] and [H, Remark 13.6] in the LaTeX source of [H], opened the abstracts of [Hi20] and [AAG21], and re-read the stored copies of the papers on nonlinear tails and the Commons issues named above. It added no mathematics. A separate AI agent then audited the package in three rounds, and its corrections were made.
- **No human expert has read the proofs.**

## References

All were opened, by the autonomous run or, for [Hi20] and [AAG21], during preparation of this document (abstract pages). The stored copies of [M], [MZ2], [KR], [CCD+24], [DA+24], [ZNB], [R1], [R2] and the three Commons issues were read again during preparation.
- **[H]** P. Hintz, *Nonlinear stability of subextremal Kerr black holes*, [arXiv:2606.28253v2](https://arxiv.org/abs/2606.28253).
- **[M]** P. Millet, *Optimal decay for solutions of the Teukolsky equation on the Kerr metric for the full subextremal range $|a|<M$*, [arXiv:2302.06946](https://arxiv.org/abs/2302.06946).
- **[CL]** M. Campanelli, C. O. Lousto, *Second order gauge invariant gravitational perturbations of a Kerr black hole*, [arXiv:gr-qc/9811019](https://arxiv.org/abs/gr-qc/9811019).
- **[CD]** P. Chruściel, E. Delay, *On mapping properties of the general relativistic constraints operator in weighted function spaces, with applications*, [arXiv:gr-qc/0301073](https://arxiv.org/abs/gr-qc/0301073).
- **[WS]** X. Wu, Y. Shang, *On Newman–Penrose constants of stationary space-times*, [arXiv:gr-qc/0612109](https://arxiv.org/abs/gr-qc/0612109).
- **[GK]** D. Gajic, L. Kehrberger, *On the relation between asymptotic charges, the failure of peeling and late-time tails*, [arXiv:2202.04093](https://arxiv.org/abs/2202.04093).
- **[AAG16]** Y. Angelopoulos, S. Aretakis, D. Gajic, *Late-time asymptotics for the wave equation on spherically symmetric, stationary spacetimes*, [arXiv:1612.01566](https://arxiv.org/abs/1612.01566).
- **[LO]** J. Luk, S.-J. Oh, *Late time tail of waves on dynamic asymptotically flat spacetimes of odd space dimensions*, [arXiv:2404.02220](https://arxiv.org/abs/2404.02220).
- **[Hi20]** P. Hintz, *A sharp version of Price's law for wave decay on asymptotically flat spacetimes*, [arXiv:2004.01664](https://arxiv.org/abs/2004.01664).
- **[AAG21]** Y. Angelopoulos, S. Aretakis, D. Gajic, *Late-time tails and mode coupling of linear waves on Kerr spacetimes*, [arXiv:2102.11884](https://arxiv.org/abs/2102.11884).
- **[MZ1]** S. Ma, L. Zhang, [arXiv:2104.13809](https://arxiv.org/abs/2104.13809); **[MZ2]** S. Ma, L. Zhang, *Sharp decay for Teukolsky equation in Kerr spacetimes*, [arXiv:2111.04489](https://arxiv.org/abs/2111.04489).
- **[KR]** A. Kehagias, A. Riotto, *Nonlinear tails of gravitational waves in Schwarzschild black hole ringdown*, [arXiv:2504.06224](https://arxiv.org/abs/2504.06224).
- **[CCD+24]** V. Cardoso et al., *Hushing black holes: tails in dynamical spacetimes*, [arXiv:2405.12290](https://arxiv.org/abs/2405.12290).
- **[DA+24]** M. De Amicis et al., *Late-time tails in nonlinear evolutions of merging black holes*, [arXiv:2412.06887](https://arxiv.org/abs/2412.06887).
- **[ZNB]** A. Zenginoğlu, A. Nützi, S. Bernuzzi, *Hyperboloidal evolution of the Einstein equations at null infinity for gravitational-wave extraction and matching*, [arXiv:2611.41779](https://arxiv.org/abs/2611.41779).
- **[R1]** A. Rostworowski, *Nonlinear gravitational tails*, [arXiv:2612.00198](https://arxiv.org/abs/2612.00198); **[R2]** A. Rostworowski, *Nonlinear gravitational tails of Minkowski spacetime: mimickers, spacetime formulae, and the curvature origin of second-order black hole tails*, [arXiv:2612.11693](https://arxiv.org/abs/2612.11693).
- Physics Commons issues [#2520](https://github.com/OpenRSI-Foundation/physics-commons/issues/2520), [#2543](https://github.com/OpenRSI-Foundation/physics-commons/issues/2543) and [#2552](https://github.com/OpenRSI-Foundation/physics-commons/issues/2552).

